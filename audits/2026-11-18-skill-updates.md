# Fleet skill update check, November 18, 2026

**Verified results after supplemental source comparisons: 28 changed skills, 34 unchanged and two Fleet-authored local-only skills, across the current 64-entry registry.** No newly missing upstream entrypoints were found. Two copied secondary sources also changed, reported separately below rather than double-counted as primary skills.

**Both requested commands had failures.** The stock checker exited 1 because fetching an older Cursor plugins pin failed. Its latest raw report says 24 updates, 32 unchanged, six check-failed and two local-only. A bounded direct retry fetched the pin once, but rerunning the unchanged checker hit the same fetch error. Supplemental comparisons used the available pinned Git trees against a separately fetched current Cursor HEAD, resolving the six affected entries to four changed and two unchanged. Source texts for those changes were also inspected; a raw GitHub read was used when a shallow cache lacked the blob. The stock command is still reported as failed, not relabeled successful.

The link check exited 1 because **skills/build-design-system is missing**. A separate read-only link audit found **161 working paths out of 164 expected**, with three broken discovery junctions for that skill. All four generated client instruction files match the current source.

[Raw checker JSON](2026-11-18-skill-updates.json) · [Supplemental source and preservation details](2026-11-18-skill-updates-details.json) · [Link verification](2026-11-18-link-verification.json).

The report uses the current registry including uncommitted work. Registry membership changed since the November 11 report, so the older 116-entry totals are not directly comparable. The current registry has 64 entries, including the subsequently added hill-climb; the runtime guide's earlier 63-entry trim is historical. Removed or excluded workflows have not been restored.

## Sources

The latest stock run completed at 03:18:23 Asia/Dubai. Results apply to the recorded heads, not later changes.

| Repository | Primary entries | Folder results | Checked head |
| --- | ---: | --- | --- |
| arla6ka/design.how | 8 | 6 changed, 2 unchanged | `c0f7df5116fc` |
| Bil0000/Hill-Climb | 1 | 1 changed, 0 unchanged | `84b959093833` |
| cursor/plugins | 6 | Stock fetch failed; supplemental: 4 changed, 2 unchanged | `93b916d4a1e8` |
| emilkowalski/skills | 15 | 15 changed, 0 unchanged | `64eb3deb9a5f` |
| Leonxlnx/imagegen-skills | 4 | 0 changed, 4 unchanged | `beb16b0d0f4d` |
| Leonxlnx/taste-skill | 1 | 1 changed, 0 unchanged | `f6b76575f949` |
| mattpocock/skills | 19 | 0 changed, 19 unchanged | `5863806dd4e1` |
| t3dotgg/tstack | 8 | 1 changed, 7 unchanged | `11e37a74d0a6` |

The two local-only workflows are site-visibility and reel-edit. A newer repository head does not by itself mean a skill update: the 19 managed Matt folders, four image-generation folders, Quartz and Lime, and seven of eight Tstack folders are unchanged upstream. Each changed status here compares the whole skill folder with the pin, including supporting files.

## What the updates contain

### Emil collection: all 15 installed folders changed

The changes mainly correct examples, soften overbroad claims and make the rules agree across the collection. They are not a replacement of the overall UI workflow.

| Skill | Useful change |
| --- | --- |
| animate | Prefer existing motion tokens; clarify which CSS properties run on the compositor; document modal/drawer/sheet/toast timing exceptions; repair a reduced-motion example. |
| animate-expo | Cancel a running spring when a user grabs an item; correct haptics names and examples; distinguish press feedback from drag physics; improve reduced-motion navigation. |
| animation-performance | Restrict the reliable compositor-only advice to transform/opacity; qualify filter behavior across browsers; hide invisible controls from input after fading. |
| animation-vocabulary | Correct the definition of layout thrashing to repeated style writes followed by synchronous layout reads. |
| apple-design | Use bounce: 0 for Motion rather than confusing Apple's damping ratio with Motion's physics coefficient; correct snap-point advice and measure before using will-change. |
| ask-sonner | Correct defaults, APIs, toast IDs, multiple-Toaster targeting and dismiss callbacks; make styling escalation more precise. |
| break-ui | Use reserved example/test domains, clarify when fixes are authorized, add completion criteria and improve initials/truncation examples. |
| choreograph | Show non-uniform stagger delays, keep entrances at container level and make timelines account for each element; fix recipe timings. |
| emil-design-eng | Repair motion-value/spring examples, reduced-motion keyframes and timing advice; qualify acceleration claims and use existing easing tokens. |
| find-animation-opportunities | Align group entrances with choreograph and cap suggestions at four observed opportunities. |
| improve-animations | Clarify audit completion and the execute-plan branch; fix plan-directory handling and remove duplicate plan-index guidance. |
| mobile-native | Correct pointer/hover explanations, PWA status-bar guidance and phone CSS examples. |
| pick-ui-library | Add a drawer/bottom-sheet entry and correct library descriptions; shorten the upstream invocation description. |
| remove-animations | Keep the existing curve when simplifying motion; respect documented timing exceptions and record removal hazards. |
| review-animations | Require the standards reference before a verdict; recognize reduced-motion, accordion-height and toast exceptions instead of flagging them automatically. |

All affected local entrypoints are adapted. A future import must keep Fleet's explicit-only selection, short descriptions, runtime/tool rules, removed fixed greetings, static loading skeleton preference, existing design choices and reduced-motion requirements. The upstream pick-ui-library description no longer promises explicit-only use; Fleet's registry and client metadata must remain explicit. Cross-skill references are guidance, not permission to run another explicit workflow. Improve-animations' standard/deep fan-out and isolated-worktree execution must follow task authorization and T3's actual delegation support. Browser/device checks run only for requested browser work. These are source guidance corrections, not performance measurements made by this task.

[Emil source comparison](https://github.com/emilkowalski/skills/compare/c8a79627b59d72d764d6ab6f2c87c09a48169833...64eb3deb9a5fbfa041faf783e0bc3fd635872e9c).

### Design-system workflows: six metadata-only changes

Build-design-system, component-docs, design-system-boss, migrate-design-system, token-mapping and ui-review only add metadata.summary, such as "Documents a component" or "Reviews a screen". Their workflow bodies are unchanged. Preserve Fleet's short descriptions, explicit policies and runtime notes. This upstream update does not repair the missing local build-design-system folder.

Quartz and Lime are unchanged. Design.how's other activity includes candidate workflows below; it is not additional change inside the eight managed folders.

[Design-system source comparison](https://github.com/arla6ka/design.how/compare/840a386938a616bff48342dc94a966ebe7d91a97...c0f7df5116fc91de6dc258157003c6440249f25e).

### Hill-Climb: recovery when checks move Git HEAD

One Python helper changes. It records branch and commit identity, restores them if a measurement or guard moves HEAD, and treats that as a failed step. Recovery now covers ordinary measurements and guards as well as paired checks. The source uses forced checkout/branch restoration, so a future merge must retain Fleet's isolated-checkout/discard authorization and its Windows locking, timeout and encoding port. The locally adapted climb.py cannot be overwritten blindly. No climb, measurement, guard or recovery operation ran here.

[Hill-Climb source comparison](https://github.com/Bil0000/Hill-Climb/compare/12b207d360a9a87a0a021810009cc777f8caa113...84b95909383379d4a84ad02ecadf928aba6b3b9b).

### Council: use arriving reviews without modifying a checkout still being reviewed

The upstream entrypoint adds guidance to inspect results as they arrive, avoid editing files another delegate is still reviewing, and not wait on a delegate the user explicitly marked non-blocking. Late non-blocking results are feedback and do not get a score in the completed round. Preserve Fleet's explicit invocation, bounded review rounds, model selection, PR description format, user choice of members and runtime completion protocol. Existing local Council edits were left intact. No reviewer was launched.

[Council source comparison](https://github.com/t3dotgg/tstack/compare/1085050f3baed1ac724caa4a8166145fb2ac88af...11e37a74d0a6868c121cd0910ab2b3bd9873b92a).

### Taste: the same pending 2.1.5 to 2.5.1 migration

The checked Taste head is the same as on November 11. Its 1,664 changed paths still represent the rebuild around company/marketing websites: a shared starter/system, expanded assets, copy lint, responsive/accessibility checks and a browser finish gate. The old dedicated app-screen route and earlier drawing/inspection helpers are retired upstream. This is backlog already reported, not another release this week.

A future import must preserve Fleet's explicit invocation and existing app-screen capability, condition browser work and hooks on the user's request, and reconcile required entrances/moments, full-screen sections, stack/export assumptions, example contact data and kit styling with Screen's actual brief. It cannot silently install Stop hooks, run headless Chrome, impose Next static export or remove the existing app-screen files. Only the entrypoint has a substantive local overlap among the previously reviewed affected source paths. The [November 11 report](2026-11-11-skill-updates.md) has the full migration analysis and 33 upstream-deleted support paths.

[Taste source comparison](https://github.com/Leonxlnx/taste-skill/compare/12af471f627f866411b4bd785b19646d3672784c...f6b76575f949707b4e3c37cd86cb44b0b98643e8).

### Pstack: four updates resolved by supplemental comparison

The stock checker could not finish this source group. Supplemental cached-tree comparisons against separately fetched head 93b916d4a1e806507e22f4716b352fa91f2b227e prove:

- **blast-radius:** more direct emphasis on proving the one or two facts safety depends on by running the actual code, rather than returning only plausible analysis. Preserve scoped, safe checks and Fleet's permission rules; its wide-change arena suggestion does not automatically authorize delegation or browser work.
- **recall:** revises recovery of recent working context and shared evidence. Preserve Fleet's T3 thread tools, authorized project/time scope and narrow single-agent lookup; do not restore Cursor transcript assumptions or mandatory source-by-source agents.
- **unslop:** updates plain-writing patterns and tightens its stock editor instructions. Upstream remains explicit-only while Fleet intentionally applies unslop to every response. Preserve Fleet's always-on adapter and its optional editing reference.
- **explain**, whose base is upstream how: simplifies the explanation workflow and removes two older explorer/explainer prompt references. Keep Fleet's single combined how/why workflow, existing scope and citations; do not restore a mandatory Cursor Task delegate or delete retained local references solely because upstream removed them.

TypeScript best practices and bro have unchanged folder trees. Every local pstack entrypoint differs from its pinned stock source, so applying these updates needs an adapter merge. The supplemental comparisons and entrypoint-diff reads are recorded separately from the two failed stock attempts; the raw checker output remains untouched.

## Copied sources

The stock checker does not compare mergedFrom. The supplemental source checks found:

| Fleet skill | Copied source | Result |
| --- | --- | --- |
| pr | tstack file-pr | Unchanged |
| bro | Matt wait-what | Unchanged |
| explain | pstack why | Changed: short history-and-PR-evidence guidance replaces a mandatory multi-agent investigation and removes 12 reference files upstream. |
| emil-design-eng | LottieFiles motion-design | Changed: export-specific Creator MCP handoff guidance and one new reference. |

The explain secondary update aligns with Fleet's narrower evidence-first adapter; preserve local merged references and do not delete them. LottieFiles' export suggestion applies only when a rendered file is explicitly requested and would need adaptation to available tools and Fleet's existing media workflow. It is not authority to install/connect a new service, send media or broaden a code-only animation task. Source entrypoints and supporting-file change lists were inspected; no exported media or live service call was made.

## Missing and moved paths

No primary managed upstream entrypoint disappeared in a successful comparison, including the supplemental pstack trees. Taste's support-file removals, how's two retired prompt references and why's 12 retired references are supporting-file changes, not permission to remove Fleet workflows.

Locally, skills/build-design-system is absent while build-design-system/SKILL.md exists at the repo root. Its content retains a Fleet adapter, but relocation intent was not inferred. Three personal discovery paths still point to the absent canonical location:

- C:/Users/Administrator/.agents/skills/build-design-system
- C:/Users/Administrator/.codex/skills/build-design-system
- C:/Users/Administrator/.claude/skills/build-design-system

No folder or junction was moved or repaired. The standard installer stops before checking the remaining links; the separate audit reports 161 working paths and checks all four startup instruction copies. This limitation should be addressed in a separate authorized repair.

## Eight candidate entrypoints

Candidates are newly present relative to registered pins, not necessarily released this week and not approved installations.

| Source | Candidate | Advertised purpose |
| --- | --- | --- |
| design.how | make-font | Derive proportions/spacing from references and fit an open-license base into a renamed font package. |
| design.how | make-motion | Product motion-graphics video in Remotion, with scripting, generated music and an MP4 output. |
| design.how | sodium | Compact ruled design system for infrastructure/data tools; previously reported and still uninstalled. |
| Emil | ask-emil | Explicit router recommending a skill or short sequence. |
| Emil | gestures | Drag/swipe/sheet tracking, release physics and interruption; previously reported. |
| Emil | learn-taste | Explicitly capture user-approved design corrections in project guidance or checks. |
| pstack, supplemental scan | ketchup-video | Video catch-up from recent work artifacts; previously discovered. |
| pstack, supplemental scan | statechart | TLA+ checks and statechart failure paths; previously discovered. |

Ask-emil overlaps Fleet's existing ask-matt and points to Emil's prototype; Matt's prototype remains selected locally. Learn-taste overlaps preference capture and agent writing. Make-motion overlaps existing launch/video workflows. Sodium's visual rules would need explicit system selection. Candidate descriptions/entrypoints were read for purpose only; full installation, dependency, licensing and runtime compatibility reviews were not performed. The last two were inventoried with cached Git trees because the stock scan failed for pstack.

No active Motion catalogue pointers remain in the current registry. Removed pointer packages and unrelated libraries were not fetched for implementation checks or reinstalled. The active Emil implementation and copied LottieFiles source were checked against their own registered origins.

## Verification and preservation

- Both stock checker attempts exited 1 on the same old Cursor pin fetch; the earlier raw JSON was archived under a timestamp suffix. No checker/configuration repair was attempted. Supplemental read-only Git-tree and source-text checks resolve that group's results and are labeled separately.
- Seven primary repository groups completed in the stock command; the eighth was resolved supplementally. No source is being called current merely from repository activity.
- The requested link check failed on missing build-design-system. Supplemental link checks: 164 expected paths, 161 working, three broken; all four generated instruction files match.
- Inspected changed entrypoints/supporting diffs enough to identify useful changes and adapter conflicts. Did not run upstream helpers, test suites, browser checks, hooks, installs, Hill-Climb or Council. Source corrections are attributed to upstream; they are not independent performance or API behavior validations.
- Existing local edits, removed paths, registry entries, source pins, explicit policies, C-tier skills, exclusions and unrelated libraries were preserved. Only dated reports were written inside Fleet. No commit, branch, push, PR or external message was created.

Registry SHA-256: `17c68e9d41ff1541229d2c10cbf996f040172e47ea7a43c3cc2595f99ec08244`.
