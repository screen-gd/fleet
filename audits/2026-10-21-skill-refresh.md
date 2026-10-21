# Fleet skill refresh, October 21, 2026

Updated 35 existing skill directories, migrated eight existing skills to their maintained upstream repositories, and retained two legacy workflows. Fleet still manages the same 98 entries, with the same tiers, invocation policies, discovery paths and exclusions. No new catalogue candidates were installed.

The follow-up source check reports 96 unchanged upstream skill directories and two explicitly retained retirements, with no failed checks or outstanding source updates. [Full results](2026-10-21-skill-updates-after.json).

## What changed

- Updated 26 pstack skill directories to [190d287](https://github.com/cursor/plugins/tree/190d28736eff128ec94f502a22c7fe0c4b56cd37/pstack/skills). Kept Fleet's concise adapters for service routing, native/T3 model selection, Windows usage, scope and authorization. Merged current TypeScript schema and branded-type guidance, clearer worker evidence requirements, and append-only decision-log corrections. Refreshed optional upstream source references and supporting scripts. `unslop` remains always active.
- Updated all eight design-system skills to [840a386](https://github.com/arla6ka/design.how/tree/840a386938a616bff48342dc94a966ebe7d91a97). Registry URLs now use the canonical `arla6ka/design.how` repository. Included the revised capture guards, check tooling, component documentation guidance and system resources, with Fleet's browser and delegation rules stated before the workflow. Lime and Quartz remain explicit-only.
- Updated the default Taste workflow to [2.1.4 at 6010f91](https://github.com/Leonxlnx/taste-skill/tree/6010f91a9935f1c167dfc500fb1a475681892e6b). Included app-screen directions, chart assets, layout checks, scroll-stage groundwork and browser-profile ownership fixes. Kept `skills/taste-skill` as the local folder and `design-taste-frontend` as its actual skill name. Browser inspection still requires the user's request.
- Refreshed full-folder fingerprints for the 43 updated or migrated entries. The 26 refreshed pstack entries now use the documented `sha256-path-content-v1` format, including their Fleet metadata.

## The ten paths that disappeared from Taste

The initial check correctly found ten missing paths in `Leonxlnx/taste-skill`. Further inspection of its changelog and current repositories established these maintained destinations:

- **Moved to [imagegen-skills](https://github.com/Leonxlnx/imagegen-skills/tree/beb16b0d0f4dae9a6f5cb04ea41e97b93a54ab8e):** `brandkit`, `image-to-code-skill`, `imagegen-frontend-mobile`, `imagegen-frontend-web`. Fleet's image-to-code folder remains stable while its upstream path becomes `skills/image-to-code`.
- **Moved to [taste-skill-classics](https://github.com/Leonxlnx/taste-skill-classics/tree/5e08c9383dc4ad7fc0df70e1ac8cfa09ec356305):** `brutalist-skill`, `minimalist-skill`, `soft-skill`, `stitch-skill`. Preserved Fleet's existing invocation policies, including Stitch's intent-based selection, rather than silently making it explicit-only.
- **Superseded:** `redesign-skill`, whose upstream functionality is now part of the default Taste workflow. Its local files remain unchanged and available; the registry records `replacement: taste-skill`.
- **Retired:** `output-skill`. Its local files remain unchanged and available. No different workflow was installed as a substitute.

The moved repositories' MIT licenses are included under `docs/third-party/`. No excluded classic variants were installed. The upstream checker now distinguishes the two known `retained-retired` entries from newly missing paths, and weekly checks follow the relocated sources through the registry.

## Preservation

Before applying updates, copied the entire existing skills tree, registry, README, runtime guide and machine profile to the machine-local backup:

`C:/Users/Administrator/.agents/skill-backups/Fleet/20261021-031702-upstream-update`

Preserved existing working-tree changes. Kept all 973 supporting files that upstream removed, including older fixtures and references, because their deletion was not requested. The runtime guide identifies unreferenced older material as historical, not additional workflow authority. No skill or resource was deleted.

## Verification

- Verified downloaded source bytes against pinned Git objects before merging; verified the relocated sources against their new Git objects too.
- Parsed and validated all 43 changed skill entrypoints. The stock validator predates Fleet's cross-client `disable-model-invocation` field, so validated its supported metadata and body through temporary projections, and separately checked the retained field and actual invocation policies.
- Verified all 98 invocation policies against the backup, all 66 full-folder fingerprints, and byte-for-byte preservation of the 55 unaffected skill folders. Registry membership, tiers and exclusions are unchanged.
- Syntax-checked 21 changed JavaScript helpers and parsed changed JSON resources.
- The design-system checker's self-test passed all 38 planted cases and 17 CLI checks.
- Taste's website and app direction generators both produced usable direction sheets in the ignored verification directory. No browser testing ran.
- Ran the imported pstack helper suite in an isolated copy: **62 passed, 6 failed**. Strict TypeScript checking passed. The failures are native Windows fixture limitations: the tests invoke POSIX `true` and create shell-based fake forge executables. The backed-up version also fails on that fixture design, with 49 passing and 3 failing tests out of its earlier 52-test suite. No production helper changes were made to hide the failures; real forge-chain behavior remains unverified on this host.
- Ran `sync-skills.ps1 -Machine loq`, then `-Check`: **98 skills at 236 discovery paths verified**.

The weekly T3 task remains enabled and checks rather than applying future updates. No commit, push or publication was made. Public upstream Git and source downloads were used directly because Executor was unavailable.
