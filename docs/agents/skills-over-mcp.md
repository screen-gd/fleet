# Fleet skills over MCP

The private Executor app `fleet` serves a snapshot of the skills registered in Fleet's `registry.json`. Its app ID is `app_d363bc12-a32a-4ce2-aba7-90b838b3caee`. It needs no service account. Access follows the app's Executor audience.

Ask an agent connected to Executor to read a Fleet skill:

```js
skills({ app: "fleet" })
skills({ app: "fleet", name: "code-review" })
```

Read references with the same app and skill name, passing `file` and the `version` and `revision` returned by the skill read. File paths are relative to the skill directory. Resolve links in nested documents against that document's directory. Cross-skill pointers state which skill and file to read. Shared documents are copied under `_fleet/` in each skill that links to them. Example project paths in templates remain examples.

The export preserves the registry's invocation policy in each skill's instructions. Executor serves instructions and reference text; reading a skill grants no tool permissions. Binary assets, executable environments and script dependencies remain in the local Fleet checkout.

## Refresh the snapshot

Run from Fleet's repository root. The exporter needs Python with PyYAML; the CLI runs through Bun. Authenticate with `bunx executor@beta apps login --host https://api.executor.sh` if needed.

```powershell
$release = bunx executor@beta apps framework | ConvertFrom-Json
python scripts/export-mcp-skills.py --out .scratch/fleet-mcp --framework $release.version
bunx executor@beta apps deploy --app app_d363bc12-a32a-4ce2-aba7-90b838b3caee --files .scratch/fleet-mcp-files.json --message 'chore: refresh fleet skill snapshot'
```

Exporting changes no managed skill, fingerprint or installed discovery path. It reads the current working files, including local edits. Review those before deploying. Generated files and the link report stay under the ignored `.scratch/` directory. The CLI uploads the explicit three-file manifest so dependencies and temporary files stay local.

The catalog contains Markdown, text and YAML documents plus text files reached through Markdown links. Linked shared documents are included recursively. Nested credit metadata is encoded as a string and overlong descriptions are shortened in the export to meet Executor's metadata contract; the source files keep their original content. The bundle is compressed to fit the deployment limit and loaded only for skill reads.

After deployment, list the skills over MCP and read a sibling reference, a shared principle and a cross-skill pointer. The snapshot does not update automatically when Fleet changes.
