# Fleet skill update check, November 11, 2026

Checked the current working-tree registry, including the uncommitted Emil collection and local merges. **116 managed skills: one available upstream folder update, 111 unchanged, two known retirements retained locally and two Fleet-authored local-only entries.** All nine primary repositories completed successfully; no failed source checks, missing pins or newly missing managed entrypoints were found.

The checker completed at **03:14:01 Asia/Dubai, November 11**. [Raw checker JSON](2026-11-11-skill-updates.json) preserves its output. [Supplementary source, adaptation and preservation details](2026-11-11-skill-updates-details.json) cover the copied sources omitted by the stock checker. [Summary chart](2026-11-11-skill-updates.html).

**LOQ link verification passed: 116 skills at 290 discovery paths.** No updates were applied, implementations installed, scripts/hooks activated, commits created, branches changed, pushes made or messages sent to others.

## Primary sources

| Repository | Entries | Changed | Unchanged | Retained retired | Checked head |
| --- | ---: | ---: | ---: | ---: | --- |
| arla6ka/design.how | 8 | 0 | 8 | 0 | `419fa5af1721` |
| cursor/plugins | 26 | 0 | 26 | 0 | `246bc508c139` |
| emilkowalski/skills | 16 | 0 | 16 | 0 | `715c1807e08c` |
| Leonxlnx/imagegen-skills | 4 | 0 | 4 | 0 | `beb16b0d0f4d` |
| Leonxlnx/taste-skill | 3 | 1 | 0 | 2 | `f6b76575f949` |
| Leonxlnx/taste-skill-classics | 1 | 0 | 1 | 0 | `5e08c9383dc4` |
| mattpocock/skills | 30 | 0 | 30 | 0 | `4ae2317ddb22` |
| podo/design-agent-skills | 18 | 0 | 18 | 0 | `e04dbc882cc8` |
| t3dotgg/tstack | 8 | 0 | 8 | 0 | `1085050f3bae` |

The two local-only entries are site-visibility and reel-edit. Local-only means no upstream exists for comparison, not a failed check.

Repository activity is distinct from managed-folder changes. Design.how, Cursor plugins and Emil have newer heads than at least some of Fleet's registered pins, but their managed skill folders have equal source trees. All 16 installed Emil folders, all 30 Matt folders, all 26 pstack folders, all eight design-system folders, all eight Tstack folders and all 18 catalogue entries are unchanged upstream. Brandkit, image-to-code, both frontend imagegen workflows and the remaining minimalist classic are unchanged too. New candidate folders do not make installed folders outdated.

The current registry has 116 entries following the user's November 6 installation/removal decisions. Impeccable, unslop-design and the older motion workflow are now excluded and were not checked as active skills or restored. Their historical reports remain unchanged. Matt's prototype remains selected over Emil's same-name alternative.

## The one update: Taste 2.1.5 to 2.5.1

This is a substantial replacement of the workflow, not another small patch. The creator describes 2.5.0 as a complete rebuild for company/marketing websites; 2.5.1 adds fixes based on further page evaluations. The pinned-to-current skill folder has **1,664 changed paths: 1,625 additions, six modifications and 33 deletions** with rename detection disabled. The line summary is 127,241 additions and 35,297 deletions. Those counts include many icons, demos and assets, so they are not a measure of feature count or quality.

### Useful additions

- **A shared website foundation:** starter HTML, system CSS/JavaScript, eleven hero layouts, more structured section recipes and a consistent token system. Routing distinguishes software, gaming, technical hardware, physical products, services and places. Palettes are selected by trade, with optional recent-choice history to reduce repeated results.
- **More visual material:** offline and searchable photograph libraries, local brand/file/interface icons, UI fragments, diagrams, component examples, backgrounds, effects, objects and scroll scenes. Nontechnical businesses primarily use photographs and typography; technical sites can use heavier effects with static phone/reduced-motion fallbacks. The latest guidance favors licensed photographic stand-ins when client images are missing and reserves product rendering for a requested render/3D direction.
- **Copy tooling:** voice/register references and a standalone copy-lint.mjs check for repetitive model-written phrases, invented claims, placeholder material and overused rhetorical devices. It can read HTML or draft text without opening a browser.
- **New verification pipeline:** consistency.mjs, layout checks, performance checks and screenshots replace the older inspector pipeline. The source includes checks for narrow-phone overflow, overlap, tap targets, accessible names, labels, heading order, visible keyboard focus, metadata, reduced motion, form confirmation and image/performance budgets.
- **A finish gate:** gate.mjs records build state and combines checks into PASS, FAIL, OPEN, SETUP, ERROR and OFF results. The entrypoint installs a Claude Stop hook; upstream describes other host hook integrations as well. Iteration and waiver counts are bounded. This check only read the source and did not activate any hook.
- **2.5.1 phone and content fixes:** sections can grow with content on phones, action bars avoid hiding controls, hero actions stay visible on short screens, and image/copy/assumed-fact handling is stricter. Upstream reports fixing false positives in its own demos; this run did not reproduce the creator's browser evaluations.

[Creator's changelog](https://github.com/Leonxlnx/taste-skill/blob/f6b76575f949707b4e3c37cd86cb44b0b98643e8/CHANGELOG.md) · [source comparison](https://github.com/Leonxlnx/taste-skill/compare/12af471f627f866411b4bd785b19646d3672784c...f6b76575f949707b4e3c37cd86cb44b0b98643e8) · [new entrypoint](https://github.com/Leonxlnx/taste-skill/blob/f6b76575f949707b4e3c37cd86cb44b0b98643e8/skills/taste-skill/SKILL.md).

### Important workflow changes and Fleet conflicts

1. **The old app-screen route is removed upstream.** app-screens.md, library/app.json, app.css and charts.js disappear, along with draw.mjs, assets.mjs, inspect.mjs, lint.mjs and the old scenes.mjs. Software marketing pages now show an app window assembled from UI fragments; that does not preserve the old dedicated dashboard/settings/inbox workflow. Fleet currently advertises both websites and app screens, so a future import must decide how to retain that capability instead of silently changing its scope.
2. **Automatic browser work and Stop hooks conflict with Fleet's request-only browser rule.** The new entrypoint's hook can launch checking on completion. Its run also insists on the skill's headless Chrome scripts instead of browser tools, conflicting with the active runtime's tool routing when browser work is requested. An import needs a deliberate adapter before any hook is enabled; the copied text itself must not become authorization.
3. **Required motion conflicts with restrained defaults.** Every page is expected to have a hero entrance and one or two visual moments, with looping cards and pulsing diagrams on technical sites. The gate holds some missing-motion warnings as failures. Fleet uses static loading skeletons and requires a request for continuous motion and animated blur. The new checker and instructions would need to accept those choices rather than forcing effects to pass.
4. **The shared kit imposes design/stack choices.** Exact full-screen section sizing, prescribed hero/layout classes, category-specific light/dark decisions and static Next.js export guidance may conflict with a shipped app's structure, established design system or actual Next.js requirements. Screen's product constraints and existing stack must take precedence. Existing permitted focus styling also needs to be reconciled with the new kit's focus-ring checks.
5. **Copy and business-data rules need adaptation.** Upstream enforces its own writing devices and uses .example contacts, restricted address/phone formats and marked assumed prices/hours. Fleet's unslop writing preference and real supplied client facts remain authoritative. An import must not silently replace working contact details or publication data with demonstration values.
6. **Local adapters must be preserved.** The current Taste entrypoint has a locally adapted name/description and runtime guidance. Touched upstream paths that already differ locally are recorded in the supplementary JSON. Thirty-three supporting files retired upstream still exist locally; this check deleted none. Source movement does not authorize deleting Fleet's old files or importing a new install script.

A future update would therefore be a workflow migration. The current installed Taste stays at 2.1.5 and its source pin, invocation policy, app-screen files and local adapter remain intact.

## Copied secondary sources

The checker explicitly excludes mergedFrom comparisons. Four additional read-only comparisons completed:

| Fleet skill | Copied source | Result |
| --- | --- | --- |
| pr | tstack file-pr | Unchanged |
| bro | Matt wait-what | Unchanged |
| explain | pstack why | Unchanged |
| emil-design-eng | LottieFiles motion-design | Unchanged |

This confirms source-tree equality at the checked heads; it does not mean local adapters equal upstream. PR templates, filing/comment rules, explicit workflows and current working preferences were not modified.

## Newly discovered candidates

Only two new entrypoints were found relative to the current primary repository pins:

- **gestures**, in Emil's collection: guidance for drag/swipe/sheet interactions, direct pointer tracking, velocity-aware release, interruption, reduced motion and touch behavior. It favors an existing drawer solution where appropriate. Its scope overlaps apple-design, animate and animation-performance; no install or runtime evaluation was performed. Upstream phone testing instructions would remain conditional on authorized browser work. [Candidate source](https://github.com/emilkowalski/skills/blob/715c1807e08c497cfd1dc4feb450a2a3300ef2a9/skills/gestures/SKILL.md).
- **sodium**, in design.how: an infrastructure/data design system using compact ruled layouts, square corners and a yellow action accent. It was already reported earlier and remains uninstalled; it is still new relative to the unchanged design.how pin. It would need explicit system selection and reconciliation with Screen's control/focus styling preferences. [Candidate source](https://github.com/arla6ka/design.how/blob/419fa5af1721eebfab9e0062a630de36ffd0b342/systems/sodium/SKILL.md).

The stock candidate scan covers skills/, systems/ and pstack/skills/ in registered primary repositories. It finds paths newly absent/present relative to the pins, not all uninstalled skills, excluded alternatives or globally available packages. Changes in registry pins explain why older candidates no longer appear in this list. No full implementation behind a Motion catalogue pointer was checked or installed.

## Missing or moved paths

There are no newly missing managed skill entrypoints and no missing pinned paths. Redesign-skill is still the known superseded workflow and output-skill the known retired workflow, both retained locally. Taste's 33 deleted upstream support files are a separate category and are listed in the supplementary JSON. Its managed entrypoint keeps the same path and name.

## Verification and limits

- Requested checker: exit 0; 116 results, including 114 upstream-backed and two local-only entries. All nine primary source repositories succeeded.
- Copied secondary sources: four verified, all unchanged; the LottieFiles repository was fetched separately from the primary checker.
- sync-skills.ps1 -Machine loq -Check: exit 0; 116 skills at 290 discovery paths, including generated instruction text. This proves link/configuration consistency, not future model compliance or every Markdown/website link.
- Inspected the creator's changelog, current entrypoint, removed-file list, key new helper headers/logic and local adaptation overlap. This is source review for update reporting, not a full review of every new asset, security audit or reproduction of the creator's tests. No upstream helper, browser check, gate, hook or installer was executed.
- Motion catalogue pointers were compared with the catalogue source only. The installed Emil collection is a full implementation and was compared with its own registered source; its copied LottieFiles material was checked separately.
- No separate checker process was running at startup. No earlier same-day report existed. Timestamp-preserving output handling was used so a later same-day check will archive the earlier JSON.
- Registry membership, source pins, invocation policies, C-tier skills, exclusions, existing edits and unrelated libraries were preserved. Only dated audit outputs were written. No branch/commit/push or external message was created.

Registry SHA-256: `febc439f599472894b499efe0982e8d44b76e50a5fc8ad6cc833f237172ca14f`.
