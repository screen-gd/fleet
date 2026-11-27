"""Build an Executor skill app from Fleet's registry without changing source skills."""

import argparse
import base64
import gzip
import json
import posixpath
import re
from pathlib import Path
from urllib.parse import unquote
import yaml

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"(?<!!)\[([^\]\n]+)\]\(([^\s)]+)\)")
EXTRA_RESOURCES = {}


# Return UTF-8 resources only; Executor serves scripts as text and cannot serve fonts here.
def read_text(path):
    if not path.is_file() or any(p in {'.git', '__pycache__', 'node_modules'} for p in path.parts):
        return None
    try:
        text = path.read_text(encoding='utf-8-sig')
        return None if '\0' in text else text
    except UnicodeError:
        return None


# Keep Markdown resources self-contained and route cross-skill reads through MCP.
def build_skill(entry, entries, report):
    folder = (ROOT / entry['path']).resolve()
    pending = {
        p.resolve(): p.relative_to(folder).as_posix()
        for p in folder.rglob('*')
        if (p.suffix.lower() in {'.md', '.txt', '.yaml', '.yml'} or p.name.startswith(('LICENSE', 'NOTICE')))
        and read_text(p) is not None
    }
    pending.update(EXTRA_RESOURCES.get(entry['name'], {}))
    exported = {}
    while pending:
        source, destination = pending.popitem()
        if destination in exported:
            continue
        text = read_text(source)
        if source.suffix.lower() == '.md':
            def replace(match):
                label, href = match.groups()
                if re.match(r'^(https?:|mailto:|data:|#)', href):
                    return match.group(0)
                raw, _, anchor = href.partition('#')
                target = (source.parent / unquote(raw).replace('\\', '/')).resolve()
                if not target.is_relative_to(ROOT):
                    report['externalLocalReferences'].append(str(source.relative_to(ROOT)) + ': ' + href)
                    return match.group(0)
                for other in entries:
                    other_folder = (ROOT / other['path']).resolve()
                    if target.is_relative_to(other_folder) and other['name'] != entry['name']:
                        file = target.relative_to(other_folder).as_posix()
                        if read_text(target) is not None:
                            report['crossSkillLinks'] += 1
                            return label + ' (read Fleet skill `' + other['name'] + '`, file `' + file + '` over MCP)'
                if read_text(target) is None:
                    report['unavailableReferences'].append(str(source.relative_to(ROOT)) + ': ' + href)
                    return match.group(0)
                resource = target.relative_to(folder).as_posix() if target.is_relative_to(folder) else '_fleet/' + target.relative_to(ROOT).as_posix()
                if resource not in exported:
                    pending[target] = resource
                relative = posixpath.relpath(resource, posixpath.dirname(destination) or '.')
                report['resolvedLinks'] += 1
                return '[' + label + '](' + relative + ('#' + anchor if anchor else '') + ')'
            text = LINK.sub(replace, text)
        if destination == 'SKILL.md':
            _, frontmatter, body = text.split('---', 2)
            metadata = yaml.safe_load(frontmatter)
            metadata['name'] = entry['name']
            if len(metadata['description']) > 1024:
                metadata['description'] = metadata['description'][:990] + '…'
            if 'metadata' in metadata:
                metadata['metadata'] = {k: v if isinstance(v, str) else json.dumps(v) for k, v in metadata['metadata'].items()}
            text = '---\n' + yaml.safe_dump(metadata, allow_unicode=True, sort_keys=False) + '---' + body
            end = text.find('\n---', 4) + 4
            note = '\n\n## Reading this skill over MCP\n\nRead resources with Executor `skills({app: "fleet", name: "' + entry['name'] + '", file: "<path>"})`. Use the version and revision from this read. Resolve relative links against the current resource path. Cross-skill pointers name the skill and file to read. Scripts are text; running them requires a local copy and its dependencies. Binary assets remain in local Fleet.\n\nInvocation policy: ' + entry.get('invocation', 'intent-based') + '. Explicit skills run only when the user names them.\n'
            text = text[:end] + note + text[end:]
        exported[destination] = text
    return {'files': [{'path': p, 'content': c} for p, c in sorted(exported.items())]}


# Write one compressed data file so Fleet's text resources fit Executor's source limit.
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--framework', required=True)
    args = parser.parse_args()
    entries = json.loads((ROOT / 'registry.json').read_text(encoding='utf-8-sig'))['skills']
    # Cross-skill links may target code or data rather than a default document.
    documents = [p for entry in entries for p in (ROOT / entry['path']).rglob('*.md')]
    documents.extend((ROOT / 'docs').rglob('*.md'))
    for document in documents:
        for match in LINK.finditer(read_text(document) or ''):
            href = match.group(2).split('#')[0]
            if not href or re.match(r'^[a-z]+:', href):
                continue
            target = (document.parent / unquote(href)).resolve()
            for entry in entries:
                folder = (ROOT / entry['path']).resolve()
                if target.is_relative_to(folder) and read_text(target) is not None:
                    EXTRA_RESOURCES.setdefault(entry['name'], {})[target] = target.relative_to(folder).as_posix()
    report = {'skills': len(entries), 'resolvedLinks': 0, 'crossSkillLinks': 0, 'unavailableReferences': [], 'externalLocalReferences': []}
    skills = [build_skill(entry, entries, report) for entry in entries]
    data = json.dumps({'skills': skills}, ensure_ascii=False, separators=(',', ':')).encode()
    packed = base64.b64encode(gzip.compress(data, mtime=0)).decode()
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / 'bundle.json').write_text(json.dumps({'gzip': packed}), encoding='utf-8')
    (args.out / 'package.json').write_text(json.dumps({'name': '@screen-dev.executor.community/fleet', 'private': True, 'type': 'module', 'dependencies': {'apps': args.framework}}), encoding='utf-8')
    (args.out / 'index.ts').write_text('''import { array, decodeJson, defineApp, dynamicSkills, object, string } from "apps";
import { fileSkill } from "apps/skills";
import bundle from "./bundle.json" with { type: "json" };

// Inflate the exported snapshot and validate its resources before exposing skills.
async function loadSkills() {
  const bytes = Uint8Array.from(atob(bundle.gzip), character => character.charCodeAt(0));
  const stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip"));
  const catalog = await decodeJson(new Response(stream, { headers: { "content-type": "application/json" } }), object({
    skills: array(object({ files: array(object({ path: string(), content: string() })) })),
  }));
  return Promise.all(catalog.skills.map(skill => fileSkill(skill.files)));
}

// Serve Fleet instructions without requiring a service account.
export default defineApp({}, { dynamicSkills: dynamicSkills({ list: loadSkills }) });
''', encoding='utf-8')
    files = [{'path': name, 'content': (args.out / name).read_text(encoding='utf-8')} for name in ['index.ts', 'package.json', 'bundle.json']]
    (args.out.parent / (args.out.name + '-files.json')).write_text(json.dumps(files), encoding='utf-8')
    report.update({'textBytes': len(data), 'bundleBytes': len(packed), 'resources': sum(len(s['files']) for s in skills)})
    (args.out.parent / (args.out.name + '-report.json')).write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps({k: len(v) if isinstance(v, list) else v for k, v in report.items()}))


if __name__ == '__main__':
    main()
