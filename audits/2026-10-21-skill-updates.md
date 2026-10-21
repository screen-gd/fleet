# Fleet skill update check, October 21, 2026

Follow-up: the user authorized applying updates. [The refresh report](2026-10-21-skill-refresh.md) records 35 updated directories, eight source migrations and two retained legacy workflows. The ten missing paths below were missing from the old Taste repository; eight have maintained destinations elsewhere. This document preserves the initial check.

Checked all 98 registry entries against the default branches of their six upstream repositories. Compared the pinned upstream skill directories with current directory trees, including supporting files. Found 35 changed skills, 10 missing upstream skill paths, and 53 unchanged skills. All six source checks completed successfully using Git.

Fleet's link check also passed: 98 skills at 236 discovery paths on LOQ. No installed skills, registry pins, adaptations, exclusions, or existing working-tree edits were changed.

## Available updates

- **pstack:** 26 of 27 managed skill directories changed; `bro` is unchanged. The changes include shorter prompts and revised workflow guidance. The current TypeScript guidance emphasizes schema validation, verifying branded types with type guards, and keeping array types simple while their operations remain total. Current upstream `unslop` is explicit-only and no longer says to always apply it, which conflicts with Screen's requirement. Preserve Fleet's activation policy and service, browser, model, and delegation adaptations when reviewing updates. [Pinned-to-current comparison](https://github.com/cursor/plugins/compare/195d9359bdc2890f83745df69927528ad4538406...190d28736eff128ec94f502a22c7fe0c4b56cd37).
- **Design-system library:** all eight managed directories changed. The upstream repository redirects from `arla6ka/skills` to `arla6ka/design.how`. The skills were rebuilt with shorter instructions, capture tooling and write guards; Quartz changed, and Lime's payment-done component was removed upstream. The capture requirements need adaptation to Screen's browser-testing rule. [Pinned-to-current comparison](https://github.com/arla6ka/design.how/compare/1aaaa1b47ba5a18b47b0ebcac684ade460c6823f...840a386938a616bff48342dc94a966ebe7d91a97).
- **Taste:** the retained default `taste-skill` directory changed. Upstream now covers app screens as well as websites, with app drawing and chart assets, layout checks, and browser-profile cleanup. It also expands scroll-scene and browser-verification requirements, which need review against Fleet's working preferences. [Pinned-to-current comparison](https://github.com/Leonxlnx/taste-skill/compare/a60a36dc2bb3bb77ccf17f2f62041f5ca8a458b9...6010f91a9935f1c167dfc500fb1a475681892e6b).

## Removed upstream paths

Taste consolidated its repository into one skill. These ten registered paths no longer contain upstream entrypoints: `brandkit`, `brutalist-skill`, `image-to-code-skill`, `imagegen-frontend-mobile`, `imagegen-frontend-web`, `minimalist-skill`, `output-skill`, `redesign-skill`, `soft-skill`, and `stitch-skill`. Fleet's pinned local copies remain available. An absent upstream path does not authorize removing its local copy.

## Unchanged and new candidates

All 31 Matt skills, all 21 Motion entries, and pstack's `bro` have unchanged upstream directories. Motion catalogue stubs were checked against their catalogue source, not the linked implementation packages. The already installed `motion-design` implementation was checked against its own LottieFiles source.

There are 13 new upstream entrypoints relative to Fleet's pins. These are candidates for later evaluation, not additions to the registry:

- Design-system library: `glaze`.
- pstack: `benchmark-checklist`, `correct`, `create-formal-verification-skill`, `in-your-own-words`, `ketchup`, `maintain-formal-verification-skill`, `make-bot-ui`, `poteto-help`, `principle-attack-the-premise`, `principle-explain-the-number`, `principle-test-behavior-not-implementation`, and `sharpen`.

## Weekly check

Created the enabled T3 task **Weekly Fleet skill update check**, bound to this conversation, at a seven-day interval. Its next run is October 28, 2026 at 03:12:45 Asia/Dubai, equivalent to October 27 at 23:12:45 UTC. It checks and reports; it does not apply updates or install candidates.

The reusable checker is [scripts/check-skill-updates.ps1](../scripts/check-skill-updates.ps1). It uses bare Git caches under the machine-local `.agents/fleet/upstream-cache` directory, fetches shallow trees without checking out or running upstream code, and emits JSON. Failed checks remain explicit and cause exit code 1. It does not depend on GitHub's API quota. Executor was unavailable in this session, so public upstream sources were read directly.

Run from Fleet:

```powershell
pwsh.exe -NoProfile -File ./scripts/check-skill-updates.ps1
pwsh.exe -NoProfile -File ./scripts/sync-skills.ps1 -Machine loq -Check
```

[Full results with source revisions and changed file paths](2026-10-21-skill-updates.json). Local adapted content fingerprints were not audited by this upstream comparison.
