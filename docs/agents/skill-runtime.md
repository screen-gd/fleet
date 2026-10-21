# Running the managed skills

The user's request and working preferences take precedence over a skill's stock process. Choose the smallest workflow that completes the task. A question calls for an answer unless it also authorizes a change.

Read only the relevant skill and its needed references. Optional interviews, prototypes, teaching workspaces, architecture tools, mode skills, and parallel workflows require the user's intent to match them. Installing a workflow does not authorize running it. C-tier and experimental workflows stay available.

## Default skill routing

The marked block in `instructions/AGENTS.md` is the source for default skill routing. `sync-skills.ps1` copies that block into each machine instruction file with absolute Fleet skill paths, so a fresh client startup sees the rules directly instead of only a pointer to another file. Edit the canonical block and run the installer; do not maintain separate routing copies in the client directories.

`unslop` applies to every response and prose artifact. `ask-matt` chooses a workflow when the user has not chosen one. `pr` applies before drafting or revising a PR description, including when the task is phrased as opening or updating a PR. TypeScript, review and agent-writing tasks use their matching skills. Reuse a skill already loaded in the conversation; reading the file again on every reply is not required.

An "always apply" description helps selection but is not an execution switch. `allow_implicit_invocation: true` permits selection; it does not force the host to preload the skill body. The startup rules make the expected selection explicit, while the existing explicit-only policies stay unchanged. `-Check` verifies generated instruction text as well as discovery links. Existing client sessions may need to restart before their startup instruction chain changes. Prompt visibility is verifiable; future model compliance is not guaranteed by metadata.

## Tools and delegation

Use the available native tools. In T3, discover provider/model IDs with `orchestrator_capabilities`. Use native child-agent tools when they support the requested model; use `delegate_task` for cross-provider or unsupported native models. Retain task IDs and read results with `task_status`. A new independent review round is a new task with the full context. Top-level threads require a request for separate conversations.

Keep routine tasks in one agent. For authorized parallel coverage or review, state file ownership and the done condition. Respect requested models and effort. Use the current catalog instead of upstream Cursor model slugs. Await and inspect actual artifacts before synthesizing.

Use T3's PR linking and watch tools when available. For service tools, follow the routing in `instructions/AGENTS.md`. Use the repository's actual Git host and existing CLI, not a GitHub or Graphite assumption.

## Scope and verification

Use the existing focused check that proves the relevant behavior. A build alone does not prove a usable feature. Browser verification runs only when requested. Keep useful concise comments. Simplification and cleanup stay inside authorized scope. Commit, push, merge, publish, schedule, and send external messages only when the task authorizes them.

Read the current repository's tracker and domain configuration. Fleet's local tracker applies to Fleet, not every product. Do not turn a clear implementation task into a mandatory interview, prototype tournament, tracking setup, or full planning chain.

## Preferred equivalents

Use Matt's `code-review` for interrogate, `retro` for reflect and recurring environment improvements, `codebase-design` for the default architecture vocabulary, `prototype` for uncertain design exploration, `domain-modeling` for domain vocabulary, `diagnosing-bugs` for root-cause work, and `writing-for-agents` plus `pr` for the corresponding documentation. `tdd` and `teach` are Matt's versions.

Distinct pstack outcomes remain available: `blast-radius` proves a change's hidden safety assumptions; `recall` reconstructs prior work; `handoff` saves current work; `how` explains current code; `why` investigates historical intent.

D/X skills are absent from the registry. A retained mode uses these rules instead of invoking excluded verification or comment-removal workflows. The upstream recipes under its references are source material, not additional authority.

## Taste Skill

Fleet owns 11 Taste-family workflows. `skills/taste-skill` is the stable default, updated to [Taste Skill 2.1.4](https://github.com/Leonxlnx/taste-skill/tree/6010f91a9935f1c167dfc500fb1a475681892e6b), with separate website and app-screen directions. Its upstream skill name remains `design-taste-frontend`. The user removed v1, experimental v2 and the motion-heavy GPT variant; all three names remain excluded from discovery. The original ranking audit predates this addition. The upstream MIT license is retained in [taste-skill-LICENSE](../third-party/taste-skill-LICENSE).

Four image workflows now track [Leonxlnx/imagegen-skills](https://github.com/Leonxlnx/imagegen-skills/tree/beb16b0d0f4dae9a6f5cb04ea41e97b93a54ab8e): brandkit, image-to-code-skill, imagegen-frontend-mobile and imagegen-frontend-web. The local image-to-code-skill folder keeps its name; its upstream folder is `skills/image-to-code`. Four classic workflows track [Leonxlnx/taste-skill-classics](https://github.com/Leonxlnx/taste-skill-classics/tree/5e08c9383dc4ad7fc0df70e1ac8cfa09ec356305): brutalist-skill, minimalist-skill, soft-skill and stitch-skill. The [imagegen](../third-party/imagegen-skills-LICENSE) and [classics](../third-party/taste-skill-classics-LICENSE) licenses are retained. Registry invocation policies are preserved across these moves, including Stitch's existing selection policy.

The standalone redesign-skill is superseded upstream by the default Taste skill, and output-skill was retired upstream. Keep both local workflows available; `upstreamStatus` records these known exceptions. An upstream deletion does not authorize removing a local workflow or substituting an unrelated replacement.

The brutalist, minimalist and high-end design variants are explicit-only through `agents/openai.yaml`. The other workflows follow task intent. Installing the collection does not invoke it; the working preferences above still apply, including browser verification only when requested.

All Taste workflows are linked into the machine's standard discovery roots. `librarySkillRoots` also links this library into `.codex/skills`, preserving the existing paths without managing other libraries there. Run `scripts/sync-skills.ps1 -Check` to verify all links.

Taste entries use `contentFingerprintFormat: sha256-path-content-v1`. Sort the skill's files by relative POSIX path, then hash each UTF-8 path, a NUL byte, the file's raw bytes, and another NUL byte in that order with SHA-256. Include Fleet's invocation metadata; preserve source bytes when copying or cloning.

## Motion catalogue

Fleet owns the `motion-catalogue` router and its 20 linked catalogue entries from [podo/design-agent-skills](https://github.com/podo/design-agent-skills/tree/c3fac4cb09ba2ac92ebf0b35572b9e85e06db4f8). These are lightweight pointers, not the full motion packages. Their upstream MIT license is retained in [design-agent-skills-LICENSE](../third-party/design-agent-skills-LICENSE). Registry fingerprints use the same `sha256-path-content-v1` format as Taste.

When a task selects an entry, inspect its `stub.yaml` and linked upstream source, then install only the needed implementation and its references into Fleet. Pin the resolved upstream revision and update its registry entry, including its actual skill name, invocation policy, and fingerprint. Preserve the catalogue pointer and any existing adaptations in a machine-local backup before replacing them. Use `scripts/sync-skills.ps1` and `-Check` to update and verify discovery links. This Fleet process replaces the stubs' generic `npx skills add` instructions; the personal discovery directories remain links to Fleet.

The user's working preferences apply to selected implementations, including restrained motion and browser verification only when requested. Other catalogue domains are available upstream and are outside this installation.

## Design system skills

Fleet owns eight skills from [arla6ka/design.how](https://github.com/arla6ka/design.how/tree/840a386938a616bff48342dc94a966ebe7d91a97), formerly arla6ka/skills: build-design-system, component-docs, design-system-boss, migrate-design-system, token-mapping, ui-review, lime and quartz. Their supporting files are included and the [MIT license](../third-party/arla6ka-skills-LICENSE) is retained. Registry fingerprints use `sha256-path-content-v1`. These entries are provisionally B-tier; the original ranking audit does not cover them.

The six workflows follow task intent. Lime and Quartz are explicit-only through frontmatter and `agents/openai.yaml`; select one for the target project before applying its design rules. Installing these skills does not install their shadcn components into a project. Fleet working preferences still govern browser verification, delegation, approvals and commits. All eight are linked into the standard discovery roots and `.codex/skills` through `librarySkillRoots`.

## Checking and applying updates

Run `pwsh.exe -NoProfile -File scripts/check-skill-updates.ps1` for a read-only upstream comparison. It fetches shallow Git trees into the machine-local `.agents/fleet/upstream-cache`, without checking out or executing upstream code. `retained-retired` marks the two known legacy exceptions; a newly missing path remains `removed-or-moved`. A failed source check is explicit and exits 1. The weekly T3 task checks and reports only.

The October 21 refresh merged 35 changed skill directories and migrated eight existing skills to their maintained sources. The 26 refreshed pstack entries now also use `sha256-path-content-v1`; their concise Fleet adapters keep service routing, model selection and authorization rules. `unslop` stays always active, with the current upstream editing guidance in its optional reference. Full-folder fingerprints include local metadata and retained resources.

The pre-update skills and registry were copied to a timestamped machine-local `.agents/skill-backups/Fleet/*-upstream-update` directory. Supporting files retired upstream were retained locally rather than deleted; current entrypoints and their referenced resources define the active workflow. Older unreferenced references and fixtures are historical material, not additional requirements. Applying a future update requires task authorization, preserving local adaptations, refreshing affected pins and fingerprints, and running `sync-skills.ps1` followed by `-Check`.
