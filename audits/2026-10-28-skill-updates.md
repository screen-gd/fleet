# Fleet skill update check, October 28, 2026

Checked the working-tree registry, including the uncommitted Impeccable and nine Tstack entries. **108 skills across 10 source repositories: 27 updates available, 79 unchanged, two known retired workflows retained locally.** No source checks failed, no pinned paths were missing, and no new managed entrypoints disappeared.

The 27 changed folders comprise seven implementation or workflow folders and 20 Motion catalogue folders. A catalogue change does not verify a change in its linked implementation.

The checker completed at **03:13:36 Asia/Dubai on October 28**. These results describe the recorded default-branch heads, not changes published after that snapshot. [Raw checker JSON](2026-10-28-skill-updates.json) includes full pins, resolved heads, changed paths and comparison links.

## Source results

| Repository | Managed | Changed | Unchanged | Retained retired | Checked head |
| --- | ---: | ---: | ---: | ---: | --- |
| arla6ka/design.how | 8 | 0 | 8 | 0 | `7ba4371768df` |
| cursor/plugins | 27 | 3 | 24 | 0 | `c742dd61706f` |
| Leonxlnx/imagegen-skills | 4 | 0 | 4 | 0 | `beb16b0d0f4d` |
| Leonxlnx/taste-skill | 3 | 1 | 0 | 2 | `12af471f627f` |
| Leonxlnx/taste-skill-classics | 4 | 0 | 4 | 0 | `5e08c9383dc4` |
| LottieFiles/motion-design-skill | 1 | 0 | 1 | 0 | `f9a8a041b851` |
| mattpocock/skills | 31 | 1 | 30 | 0 | `59db609eb1e1` |
| pbakaus/impeccable | 1 | 1 | 0 | 0 | `d34c87e1a009` |
| podo/design-agent-skills | 20 | 20 | 0 | 0 | `e04dbc882cc8` |
| t3dotgg/tstack | 9 | 1 | 8 | 0 | `92e38e2cf677` |

Repository activity is separate from managed-folder changes. In particular, design.how has a newer head and a new Sodium system, while all eight managed design-system folders are unchanged. Matt changed one of 31 managed folders, pstack three of 27, and Tstack one of nine. The four imagegen and four classic Taste workflows are unchanged. LottieFiles' installed motion-design implementation is also unchanged.

## Useful changes and Fleet conflicts

### Taste: 2.1.4 to 2.1.5

Eight paths changed. Chart labels and split-heading text are escaped or inserted as text, preventing user-supplied text from becoming HTML. Screenshot filenames now include widths when multiple viewports share a desktop/tablet/mobile class, preventing overwritten captures. Layout measurement respects clipped or ellipsised text; Boska, Erode and Sentient request real italic faces. Instructions strengthen keyboard access, accessible names, field constraints and content-appropriate section selection. The inspector warns about development servers and the final check targets production builds.

Fleet's SKILL.md is locally adapted; its changed support files otherwise match the old pin. An update must include the new scripts/lib/inspection-files.mjs dependency, preserve Fleet's browser-only-when-requested rule and restrained motion preferences, and keep authorization boundaries. Production inspection remains conditional on requested browser work. No browser inspection ran during this check.

[Upstream comparison](https://github.com/Leonxlnx/taste-skill/compare/6010f91a9935f1c167dfc500fb1a475681892e6b...12af471f627f866411b4bd785b19646d3672784c) · [2.1.5 changelog](https://github.com/Leonxlnx/taste-skill/blob/12af471f627f866411b4bd785b19646d3672784c/CHANGELOG.md).

### Pstack: arena, swarm and poteto-mode

- **Arena:** more precise handling of unavailable models, runner dropouts and a judge from a different model family; explicitly reports when no independent judge can run. Useful reporting ideas, but the stock Cursor model substitutions and cross-family defaults conflict with Screen's permitted model and current runtime rules. Fleet's concise local entrypoint remains authoritative.
- **Swarm:** numbering and result-table wording corrections, without a substantive new workflow. Preserve Fleet's explicit-only selection, scoped ownership and native/T3 task handling.
- **Poteto-mode:** 20 paths changed. The PR watcher distinguishes fork heads from same-repository branches when ordering a stack, and caps sleeps to its remaining timeout. The plan checker handles multi-backtick inline code. Worktree auditing chooses GNU or BSD stat/date flags. New tests accompany those fixes. Orchestration drops its scripted state store in favor of harness tools, project state and PR/CI events; three orch source/test files are deleted upstream. Autopilot-stack becomes autopilot without merging, stacking only dependent PRs; verification guidance reduces repeated review for wording-only changes and distinguishes introduced defects from pre-existing ones.

All three active entrypoints are Fleet adapters. Preserve explicit invocation, the current provider/model catalog, Screen's model restriction, Matt's review and PR templates, the required stack structure, browser authorization and T3's owning-thread watcher. Stock Cursor Task arguments, model fallback, mandatory deslop/no-comments, independent-PR defaults and child-owned watch loops cannot be copied as instructions. The existing orch files were retained locally; upstream deletion does not authorize local removal. The upstream watcher changes were inspected as code, not executed against a live PR.

[Upstream comparison](https://github.com/cursor/plugins/compare/190d28736eff128ec94f502a22c7fe0c4b56cd37...c742dd61706fbacc1b95f1a20b7b988cf096ce6c).

### Matt: setup-matt-pocock-skills

Three files changed. Setup recognizes legacy CONTEXT files alongside GLOSSARY files and offers migration. Remote tracker setup checks that the selected repository is reachable. Tracker templates add native GitHub blocker handling, ensure explanatory comments are not lost when closing an already-closed issue, verify the issue destination, read PR bodies separately from comments, and correct GitLab JSON/linked-issue queries.

All three touched files have local content adaptations. Fleet uses its local tracker and existing domain conventions on Git.cafe; this update must not switch the tracker, rename documents, initialize Git or replace remotes without a matching task. Host-specific examples remain conditional on the actual project's configuration.

[Upstream comparison](https://github.com/mattpocock/skills/compare/49dd158d1076134a641b33efb035946536778336...59db609eb1e18aaf59b63284d0e52255aff0c63c).

### Impeccable: skill 4.7.1 to 4.8.0, engine 0.1.17 to 0.1.18

Only three managed paths changed: skill version, engine version and five platform checksums. The managed prompt rules and reference content are unchanged. Those local paths match the old pin after normalizing CRLF, so the raw-byte differences are line endings rather than competing local instructions. The wider repository has substantial activity, but it is not additional managed prompt-folder change. No engine binary was downloaded or run, so engine behavior is unverified. Preserve Fleet's optional-launcher path, runtime policies and source bytes.

[Upstream comparison](https://github.com/pbakaus/impeccable/compare/989c484c091d26f10fa102767eefc0da2e62ec67...d34c87e1a00989ae8dbdd7f6b30b70f23319e860).

### Tstack: full-stop trigger wording

The only Tstack change broadens full-stop's description to include a closing phrase that reads like emphasis. No workflow body changed. This overlaps Fleet's explicit-only metadata and could select a powerful workflow from an ambiguous phrase. Any later update must preserve deliberate task intent, the no-merge boundary, browser restrictions, Matt's PR structure and the local T3 lifecycle adapter. The other eight Tstack folders are unchanged.

[Upstream comparison](https://github.com/t3dotgg/tstack/compare/7de017b3fc9d50c03cf3ecb98fb71e0ca65a78bd...92e38e2cf677a84a142e8df296861c588542135c).

## Motion catalogue changes

The router and all 19 managed pointers in podo/design-agent-skills changed. The twentieth Motion-family entry, motion-design, is an installed implementation tracked separately against LottieFiles and is unchanged. No linked implementation packages were fetched for verification, installed or run.

The common update generates more exact installation recipes, actual installed skill names, prerequisites, license notes and name-collision warnings. The router adds or clarifies Motion, Magic UI and other animation choices. Several new router links point to skills outside Fleet's current registry, so copying it unchanged would create unavailable local destinations.

| Changed pointer | Useful catalogue correction |
| --- | --- |
| gsap-skills | Explicit eight-skill list and gsap-scrolltrigger collision with claudedesignskills. |
| framer-motion-skills | Five installable names; catalogue reports malformed YAML in core; distinguishes community publisher from Motion team. |
| animate-skill | Actual installed name animate; collision with Emil's animate. |
| animate-css-skill | Actual name animate-css, nested source path, bundled CSS. |
| css-animation-skill | Actual name css-animation and Claude-in-Chrome prerequisite. |
| wiggle-claude-skill | Actual name wiggle; Python/Cairo export prerequisites. |
| emilkowalski-skill | Catalogue points to plural emilkowalski/skills and enumerates 15 skills, including animate and prototype. |
| claudedesignskills | Explicit topic selection, collision handling, account prerequisites and Spline spelling fix. |
| hyperframes | Sparse installation recipe for four core skills, workflow loading on demand, narrower sign-in requirements. |
| algorithmic-art | Exact single-skill selection and license information. |
| p5js-hermes | Sparse recipe, actual name p5js, export prerequisites. |
| remotion | Twelve explicit skill names, newer multimedia/maps/studio entries and collision note. |
| shader-dev | Exact single-skill selection rather than an unrelated full bundle. |
| cloudai-threejs | Thirteen actual topic names rather than a nonexistent threejs skill. |
| webgpu-claude-skill | Actual webgpu-threejs-tsl name and source path. |
| threejs-ecs-ts | Topic Markdown/raw-URL recipe because the package lacks conventional SKILL.md entrypoints. |
| threejs-claude-skill-package | Catalogue records transfer to Impertio-Studio and enumerates 24 topic names. |
| fal-ai-skills | Sixteen explicit names, CLI/account requirements, collision notes and reported malformed seventeenth entry. |
| generative-media-skills | Thirteen discoverable muapi recipe names, CLI/account requirements and separate library recipes. |

These are verified catalogue edits, not independent verification of the publishers' installation claims, moved implementation repositories, licenses, YAML failures or paid-service behavior. Fleet's own tiers and invocation policies remain unchanged.

Every affected local entrypoint includes a Fleet adaptation. The generated npx/global installation blocks must not bypass Fleet's backup, pinning, registry and discovery-link process. Generic names could overwrite unrelated libraries: prototype already belongs to Matt in Fleet, and animate and gsap-scrolltrigger conflict across catalogue packages. Preserve the current pointers and install only a separately authorized, selected implementation. Browser-dependent recipes remain subject to Screen's current-task browser rule.

[Upstream comparison](https://github.com/podo/design-agent-skills/compare/c3fac4cb09ba2ac92ebf0b35572b9e85e06db4f8...e04dbc882cc85cc3c0f78cf3648cc69da3c241f6).

## Removed or moved paths

No newly missing managed skill path was found. The two retained-retired entries remain redesign-skill, superseded by the main Taste workflow, and output-skill, retired upstream. Their local files remain available. Catalogue destination/name changes above describe the catalogue author's migration guidance; Fleet's source references were not changed. Poteto's three deleted helper files are supporting-file deletions, not missing skill entrypoints, and were preserved locally.

## New upstream candidates

The checker found 16 new entrypoints relative to the repository pins it compares. These are discovery candidates, not evaluated or approved additions. A supplemental scan of Impeccable's .claude/skills root found no new entrypoints; the stock candidate scan covers skills/, systems/ and pstack/skills/.

| Source | Candidate | Advertised purpose |
| --- | --- | --- |
| design.how | sodium | Compact infrastructure/data design system with ruled layout and yellow action accent. |
| pstack | ketchup-video | Explicit video catch-up from work artifacts. |
| pstack | statechart | Explicit TLA+ model checking with Mermaid statecharts and failure paths. |
| Catalogue | anatomy | Interactive isometric technical explainers. |
| Catalogue | building-components | Accessible and composable components. |
| Catalogue | dimensional-drawing | Dimensioned component/product sheets and motion. |
| Catalogue | hallmark | Design audits and structural variety. |
| Catalogue | html-ppt | Static HTML presentations and presenter mode. |
| Catalogue | huashu-art-motion | Code-driven art/explainer video; Chinese documentation. |
| Catalogue | humanize-ppt | Presentation planning and review. |
| Catalogue | kami | Document typesetting and paper-like layouts. |
| Catalogue | magic-ui | Animated React components. |
| Catalogue | motion | Official Motion-team animation guidance and tools, according to its pointer. |
| Catalogue | oil-motion | Video/sprite-driven interactive web animation. |
| Catalogue | scroll-world | Generated scroll-driven world scenes. |
| Catalogue | wpds | WordPress design-system guidance through its MCP source. |

The raw JSON records each candidate's source path and checked repository head. Only their entrypoints were inspected for purpose; dependencies, installation compatibility and overlap need separate evaluation. Catalogue candidates outside the Motion domain do not expand Fleet's selected catalogue scope. No implementation behind a catalogue candidate was installed or verified.

## Verification, limitations and preservation

- Ran pwsh.exe -NoProfile -File ./scripts/check-skill-updates.ps1 against the current registry: exit 0, 108 results, ten successful sources. Used bare Git caches without checking out or executing upstream code.
- Ran pwsh.exe -NoProfile -File ./scripts/sync-skills.ps1 -Machine loq -Check: exit 0, **108 skills at 265 discovery paths verified**. This also checks generated instruction text. It does not prove future model compliance or validate every Markdown/web link.
- Inspected changed entrypoint/supporting-code diffs, catalogue metadata and candidate descriptions. Full folder trees, rather than repository head movement alone, determine update status. Unchanged means equal upstream folder trees at the pins and checked heads, not equal locally adapted bytes.
- Checked for another checker process before starting; none was present. No earlier October 28 report existed to archive. The reporting command preserves an existing same-day JSON under a timestamp suffix.
- No failed upstream or link checks remain. Initial supplementary diff reads hit Windows console encoding errors and succeeded after selecting UTF-8. An optional YAML parser was unavailable, so no new dependency was installed and YAML validity claims from the catalogue remain attributed and unverified.
- No upstream runtime, binary, test suite, live browser or PR watcher ran. Local content fingerprints were not comprehensively re-audited. Source checks are complete within the registry's source paths; linked Motion implementations and repositories outside those sources are outside this check.
- Executor was not exposed in this session. Public source checks used Git directly; no remote write or external message was sent.
- Only audit reports were written in Fleet. Managed files, registry pins, local adaptations, discovery paths, invocation policies, C-tier skills, exclusions, unrelated libraries and the existing uncommitted work were preserved. No update, installation, commit or push was performed.

Working-tree registry SHA-256: `4b5635ad88356a4da10911bc86269f9efa03e82a21fc53370c0ea6f963b1a39b`.
