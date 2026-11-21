# Fleet managed-skill check, November 4, 2026

**The stock checker failed before checking any sources.** It rejects site-visibility because that Fleet-authored entry has no upstreamReference. Reel-edit is also Fleet-authored and has no upstream URL. The script exited 1 and emitted no JSON. It was left unchanged because this task authorizes checking and reporting only.

A separately labeled read-only Git comparison completed for all **101 upstream-backed entries**, using the current working-tree registry: **35 changed folders, 64 unchanged, two known retirements retained locally**. The other two of Fleet's 103 entries are local-only. All **four copied mergedFrom sources are unchanged**. All 12 source-repository checks succeeded. The linked-only animate-skill source was not treated as copied implementation content.

[JSON findings](2026-11-04-skill-updates.json) record the stock failure, supplemental method, full source pins and heads, changed paths, adaptation overlaps and link-check result. This file is a failure record plus supplemental findings, not JSON emitted by the stock checker. [Chart](2026-11-04-skill-updates.html).

## What is new since the previous report

Of the 35 pending updates, **24 have exactly the same upstream skill-folder tree as on October 28**. Nine previously tracked folders changed further: code-review, research, codebase-design, improve-codebase-architecture, grilling, wayfinder, implement-spec, impeccable and council. Motion and unslop-design were not entries in that report's registry; their updates are compared with their own current registry pins.

The registry now has 103 entries instead of the previous report's 108 following intervening user changes and mergers. This run neither performed nor reversed those changes. Do not read the count difference as newly published updates.

Repository activity is distinct from skill changes. Cursor's repository has a newer head, but arena, swarm and poteto-mode have the same source-folder trees reported last week. All eight managed design.how folders are unchanged despite repository activity and the Sodium candidate. Brandkit, both frontend imagegen workflows, image-to-code and the remaining classic minimalist skill are unchanged.

## Sources

Primary counts cover the registry's base source. Copied secondary sources are separate and all unchanged. Fleet-authored entries are outside this table.

| Repository | Primary entries | Changed | Unchanged | Retained retired | Copied secondary sources | Checked head |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Leonxlnx/imagegen-skills | 4 | 0 | 4 | 0 | 0 | `beb16b0d0f4d` |
| Leonxlnx/taste-skill | 3 | 1 | 0 | 2 | 0 | `12af471f627f` |
| Leonxlnx/taste-skill-classics | 1 | 0 | 1 | 0 | 0 | `5e08c9383dc4` |
| LottieFiles/motion-design-skill | 0 | 0 | 0 | 0 | 1 | `f9a8a041b851` |
| arla6ka/design.how | 8 | 0 | 8 | 0 | 0 | `c122e2ec4209` |
| cursor/plugins | 26 | 3 | 23 | 0 | 1 | `6ea74587e384` |
| emilkowalski/skill | 1 | 1 | 0 | 0 | 0 | `f1090bec2771` |
| heydamir/unslop | 1 | 1 | 0 | 0 | 0 | `a6f121eee5f2` |
| mattpocock/skills | 30 | 8 | 22 | 0 | 1 | `4ae2317ddb22` |
| pbakaus/impeccable | 1 | 1 | 0 | 0 | 0 | `9fadc41729c3` |
| podo/design-agent-skills | 18 | 18 | 0 | 0 | 0 | `e04dbc882cc8` |
| t3dotgg/tstack | 8 | 2 | 6 | 0 | 1 | `1085050f3bae` |

## Changed workflows and local conflicts

### Matt: eight folders

Seven updates add a requirement to start child agents with fresh context: **code-review, research, codebase-design's DESIGN-IT-TWICE.md, improve-codebase-architecture, grilling, wayfinder and implement-spec**. Implement-spec also explicitly uses a fresh worker per ticket and a fresh worker for final review fixes. These changes clarify agent isolation, rather than introducing seven new capabilities.

Each touched local file has substantive Fleet adaptations. Preserve direct single-agent handling for routine work, authorized delegation, active runtime/model selection, existing tracker choices and publication limits. A new fresh-context sentence does not authorize extra agents, worktrees or pushes. The codebase-design entrypoint itself is unchanged; its supporting design exercise changed.

**Setup-matt-pocock-skills** has the same three-file update reported last week: recognize legacy CONTEXT files beside GLOSSARY, verify remote tracker destinations, correct native GitHub blocker queries and issue-closing comments, and correct GitLab linked-issue/JSON queries. All three touched local files are adapted. Fleet's local tracker, current domain convention and actual Git host must remain intact; no automatic document rename, tracker migration or remote replacement is authorized.

[Pinned-to-current source diff](https://github.com/mattpocock/skills/compare/49dd158d1076134a641b33efb035946536778336...4ae2317ddb22b046e26455e4f9c9b3aaaf62212d) · [Implement-spec diff](https://github.com/mattpocock/skills/compare/49dd158d1076134a641b33efb035946536778336...4ae2317ddb22b046e26455e4f9c9b3aaaf62212d) · [Setup diff](https://github.com/mattpocock/skills/compare/49dd158d1076134a641b33efb035946536778336...4ae2317ddb22b046e26455e4f9c9b3aaaf62212d).

### Impeccable: thirteen paths

The source still advertises skill 4.8.0 and engine 0.1.18, but the folder has changed further since last week's version/checksum-only update. The source diffs show:

- Live editor removal can stage a whole element, with Undo/Discard and an Apply step, rather than only editing its text. The browser keeps the staged element hidden in the DOM to avoid confusing a framework, and source-application guidance removes the exact element or data item. Vue files receive compiled-template handling alongside JSX.
- Launchers skip a bundled sibling engine whose reported version disagrees with VERSION. Cached verification stamps now include manifest digest and binary size and are checked against modification time. The Windows launcher receives the corresponding checks; the shell launcher handles executable permissions lost during plugin synchronization.
- Document generation explicitly requires the user's refresh/overwrite/merge choice before rewriting an existing DESIGN.md. Degraded role reports clarify their output contracts. Hooks documentation adds Hermes integration, and direction payloads recognize the grounded option kind.

The touched local files match the old source after CRLF normalization, so no substantive competing local edit was found in those paths. Fleet runtime rules still govern the optional launcher, browsers, delegation and deletion. These live-editor capabilities require a matching requested task; no binary, hook, browser session, removal operation or document rewrite ran here. Static source inspection does not verify engine behavior.

[Pinned-to-current source diff](https://github.com/pbakaus/impeccable/compare/989c484c091d26f10fa102767eefc0da2e62ec67...9fadc41729c38fd47d7ae622b501558653f9d2e9).

### Motion: Emil's primary source

One file changes performance guidance to distinguish newer Motion shorthand acceleration from older versions and from cases still running on the main thread, such as layout animations and per-frame callbacks. This is upstream's version-aware guidance, not a performance measurement made by this check.

The local skill is a renamed, merged workflow. Preserve the motion name, Screen's static-loading/restrained-motion rules and the copied LottieFiles choreography files. The LottieFiles secondary source is unchanged. Git verified the primary source through its registered emilkowalski/skill URL; the broader catalogue separately points at the plural emilkowalski/skills name. No registry source migration was made.

[Pinned-to-current source diff](https://github.com/emilkowalski/skill/compare/2d228630ba1446365f614a108cb8252f1feda202...f1090bec277140d02ed202440185ad9d02ac1490).

### Unslop Design: four paths

Snapshot capture freezes each image's selected currentSrc before stripping responsive markup, preserving the image the browser actually chose. Dependency messages distinguish installing Playwright from installing Chromium. The workflow prefers a structured question tool for its direction decision. New Codex interface metadata supplies a display name and default prompt.

That metadata invokes **$unslop**, which is Fleet's plain-writing skill. A later import must adapt it to **$unslop-design**, preserving the existing name, CC BY attribution, runtime guard and task authorization. The changed local SKILL.md is adapted; the new agents/openai.yaml does not yet exist locally. Browser/snapshot helpers and the video renderer remain conditional on requested work. Existing user authorization takes precedence over an unnecessary repeated confirmation.

[Pinned-to-current source diff](https://github.com/heydamir/unslop/compare/4652254daff586ff4739849395a127b56f7f8cc7...a6f121eee5f29c2f74976b75456feae8b66afb3a).

### Tstack: council and full-stop

**Council** adds a useful preflight: fix known issues, address outstanding comments and run relevant checks before asking delegates to audit, unless that implementation is being discarded. Preserve its explicit-only selection, Fleet's bounded review process and the active runtime's delegation rules. Installing this update would not authorize running council.

**Full-stop** has the same broader trigger description reported last week, including a closing phrase used as emphasis. No workflow body changed. Preserve deliberate explicit invocation, no-merge behavior and Fleet's local adapter instead of treating an ambiguous phrase as permission to ship work.

The other six primary Tstack folders are unchanged. The file-pr source copied into Matt's pr is also unchanged.

[Pinned-to-current source diff](https://github.com/t3dotgg/tstack/compare/7de017b3fc9d50c03cf3ecb98fb71e0ca65a78bd...1085050f3baed1ac724caa4a8166145fb2ac88af) · [Full-stop diff](https://github.com/t3dotgg/tstack/compare/7de017b3fc9d50c03cf3ecb98fb71e0ca65a78bd...1085050f3baed1ac724caa4a8166145fb2ac88af).

### Pstack: arena, swarm and poteto-mode

All three upstream folders are unchanged since the previous check, and still differ from Fleet's pins.

Arena improves model-rejection/dropout handling and independent-judge reporting. Swarm corrects numbering and result wording. Poteto-mode fixes fork-versus-same-repository PR stack detection, bounds watcher sleeps by the remaining timeout, handles multi-backtick inline code in the plan checker and chooses GNU/BSD stat/date flags. Its orchestration playbook replaces scripted state tracking with harness tools and events; upstream deletes three scripts/orch source/test files. Autopilot instructions distinguish a no-merge handoff, dependent stacks and introduced defects from unrelated pre-existing findings.

Fleet adapters retain explicit invocation, current tools/models, Matt's review and PR behavior, browser permission and owning-thread PR watches. Do not restore Cursor-only arguments, fixed model fallbacks, excluded no-comments passes, mandatory orchestration or unasked PR stacks. SKILL.md is adapted in all three folders, and poteto-mode's multi-phase-plan.md also has local changes. The three upstream-deleted helpers remain preserved locally. The why source copied into explain is unchanged, as are explain's primary how source and bro's copied wait-what source.

[Pinned-to-current source diff](https://github.com/cursor/plugins/compare/190d28736eff128ec94f502a22c7fe0c4b56cd37...6ea74587e384e1a8035c09ae33a46fe3f881eb9b).

### Taste: same 2.1.5 update as last week

Eight paths differ from the installed 2.1.4 pin. Useful fixes escape chart/split-heading text, avoid screenshot filename collisions, measure clipped text correctly, request real italic faces, strengthen keyboard/naming requirements and warn when inspecting a development server instead of the production build.

Preserve Fleet's adapted SKILL.md, browser-only-when-requested policy and runtime boundaries. A later import must also bring the new scripts/lib/inspection-files.mjs dependency. No build, inspector or browser test ran here.

[Pinned-to-current source diff](https://github.com/Leonxlnx/taste-skill/compare/6010f91a9935f1c167dfc500fb1a475681892e6b...12af471f627f866411b4bd785b19646d3672784c).

## Motion catalogue: eighteen changed folders

The router and 17 remaining pointers differ from Fleet's catalogue pin, with exactly the same catalogue source trees as last week's check. Motion is a full merged skill now and was checked against its actual Emil/Lottie sources above. Excluded animate-skill, emilkowalski-skill and motion-design entries were not restored.

The shared catalogue update corrects installed names, narrowly selected installation recipes, prerequisites, licenses and collision notes. GSAP lists eight topic skills; Framer Motion distinguishes the community package and its reportedly malformed core entry. Animate.css, CSS animation and Wiggle record their real names. Hyperframes and Hermes describe sparse installation for large repositories. Remotion, CloudAI, WebGPU and ECS pointers enumerate actual topic names/paths. The Three.js package pointer records its publisher transfer to Impertio-Studio. Fal and muapi pointers clarify discoverable recipes and account/CLI requirements. Algorithmic-art and shader-dev specify single-skill selection; claudedesignskills records bundle conflicts and prerequisites.

These are verified edits in the **catalogue**, not independent verification of linked implementation changes, installation recipes, licenses or malformed YAML claims. No full implementation behind a pointer was installed or run.

Preserve Fleet's canonical installation process and backup/pinning rules. Every affected local catalogue entrypoint is adapted. Keep Devin's **triggers: [user, model]** or explicit **[user]**, and retain the keyword phrases under **x-trigger-phrases**. Stock keyword triggers would undo the current discovery adaptation. Do not copy generated global npx installation steps over Fleet's process or add router links to absent local skills.

Name conflicts need separate selection: the catalogue's Motion-team **motion** points at a different source than Fleet's existing Emil-based **motion**; broad packages can also overwrite Matt's **prototype** or collide on **gsap-scrolltrigger** and other generic names. No tiers, invocation policies, exclusions or unrelated libraries were changed.

[Pinned-to-current source diff](https://github.com/podo/design-agent-skills/compare/c3fac4cb09ba2ac92ebf0b35572b9e85e06db4f8...e04dbc882cc85cc3c0f78cf3648cc69da3c241f6).

## Missing, retired and moved paths

There are **no newly missing managed upstream entrypoints** and no missing pinned paths. Redesign-skill remains superseded upstream by Taste; output-skill remains retired. Both local workflows stay available.

Catalogue destination/name corrections, including the Three.js package transfer, are the catalogue author's recorded guidance; linked implementation moves were not independently verified. Supporting-file deletions under poteto-mode are distinct from missing skills. Existing local deletions/mergers in the working tree were preserved as found.

## Candidate entrypoints

Found **18 entrypoints absent from the relevant registered pins**, including the .claude/skills scan. Sixteen already appeared in the previous report. Remove-animations and software-factory are newly surfaced by this report; the former's source was not part of the previous registry check. This is candidate discovery, not an installation recommendation or a claim that all 18 were published this week.

| Source | Candidate | Purpose and qualification |
| --- | --- | --- |
| Emil | remove-animations | Subtract unnecessary motion; inspect behavior/dependencies before removal. No implementation imported. |
| Matt | software-factory | Shared agent-factory terminology; located under skills/in-progress and explicit-only. |
| design.how | sodium | Compact infrastructure/data design system. |
| pstack | ketchup-video | Explicit video catch-up from work artifacts. |
| pstack | statechart | Explicit TLA+ checks and failure-path statecharts. |
| Catalogue | anatomy | Interactive isometric technical illustrations. |
| Catalogue | building-components | Accessible, composable components. |
| Catalogue | dimensional-drawing | Dimensioned component/product sheets. |
| Catalogue | hallmark | Design audits and structural variety. |
| Catalogue | html-ppt | Static HTML presentations and presenter mode. |
| Catalogue | huashu-art-motion | Code-driven art/explainer video; Chinese docs. |
| Catalogue | humanize-ppt | Presentation planning and review. |
| Catalogue | kami | Document typesetting. |
| Catalogue | magic-ui | Animated React components. |
| Catalogue | motion | Motion-team source; collides with Fleet's existing motion name. |
| Catalogue | oil-motion | Video/sprite-driven web animation. |
| Catalogue | scroll-world | Generated scroll-driven scenes. |
| Catalogue | wpds | WordPress design-system guidance via MCP. |

Candidate entrypoints were read for purpose; full dependency/install/overlap reviews were not performed. Catalogue candidates outside the selected Motion scope do not expand Fleet's registry.

## Verification and limits

- Ran the requested checker unchanged: exit 1, no JSON, unsupported empty upstreamReference. It stopped before source fetching. The reporting-only workaround did not edit the script, remove registry entries or silently substitute a filtered registry file.
- Supplemental Git tree comparisons succeeded for 101 primary upstream entries and four copied merged sources across 12 repositories. No fetched source code was executed. The stock checker also does not inspect mergedFrom; the supplemental run explicitly covered the four copied sources and recorded the linked-only omission.
- Ran sync-skills.ps1 -Machine loq -Check: exit 0, **103 skills at 250 discovery paths verified**, including generated instruction text. This is discovery-link verification, not an audit of every web link, future model compliance or a fresh Devin invocation test.
- Inspected source diffs and local overlap, ignoring CRLF when distinguishing real local changes from source byte differences. The JSON lists local touched-path adaptations and upstream supporting-file deletions. Full local fingerprints were not re-audited.
- No runtime, binary, upstream tests, live browser session, installation or external message ran. The summary chart was checked with html_preview and is separate from live product/browser testing.
- No other checker process was running when this run started. There was no earlier November 4 report to archive. Existing same-day reports are preserved with timestamp suffixes before replacement.
- Only dated audit artifacts were written inside Fleet. Existing skills, local edits, registry metadata, C-tier entries, policies, exclusions and unrelated libraries were preserved. No commit or push was performed.

The stock checker remains incompatible with the two local-only entries until a separately authorized maintenance change. Its failure is not a failed upstream fetch, and the supplemental success does not claim the stock command passed.

Registry SHA-256: `1c6f46d97b03a232acd96325dfc61e6cb70cce53bbcc96fe37655bc7a178b015`.
