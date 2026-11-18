# Applied skill updates, November 18, 2026

Applied 28 primary skill-folder updates and two copied-source updates after
Screen authorized the update and a PR. All 64 registry entries, tiers,
invocation choices, exclusions and existing skill files remain present.

## What changed

| Collection | Applied change |
| --- | --- |
| Emil, 15 skills | Correct motion and reduced-motion examples, compositor guidance, Sonner APIs/defaults, native gestures/haptics, timing exceptions, stagger recipes and audit completion. |
| Design.how, six skills | Add upstream metadata summaries. Their workflow bodies are unchanged. |
| Taste | Upgrade the website toolkit from the pinned 2.1.5 source to 2.5.1, correcting the registry's older 2.1.4 label. Add the shared starter/system, layouts, photos, icons, effects, UI fragments, copy lint and optional finish checks. |
| Hill-Climb | Recover the original branch and commit when a measurement or guard moves HEAD. Keep Fleet's Windows locking, command timeout, encoding and checkout-ownership rules. |
| Council | Inspect reviews as they arrive, avoid editing a checkout still under review, and respect explicitly non-blocking members. Keep bounded rounds, model selection and Screen's existing local customization. |
| Pstack, four skills | Keep blast-radius proof beside its claims; recover relevant shared history in recall; simplify how/why around source evidence; refresh the optional writing-pattern reference. |
| Explain's copied why source | Prefer the authors' recorded reasons in commits and PR discussions, with inferences and gaps labeled. |
| Emil's copied LottieFiles source | Add an export reference for explicitly requested rendered files. Existing connected tools come first; installation or account connection needs its own authorization. |

Primary source pins and both changed `mergedFrom` references now record the
reviewed revisions. The earlier [source analysis](2026-11-18-skill-updates.md)
describes the individual corrections and upstream comparisons.

## Fleet adaptations kept

- PR creation, review and fix-comment skills are byte-identical to their
  pre-update copies. Their merged sources have no pending folder changes.
- Automatic writing and intent-based skills keep their selection rules.
  Every explicit skill keeps its Codex policy and existing short description.
- Taste's entrypoint routes websites to the new workflow and apps to the
  retained app-screen workflow. All older app libraries, CSS, charts,
  drawing/inspection helpers and other upstream-deleted files remain present.
- No Stop hook was imported. Browser checks run manually only when requested.
  The website dealer's local gate marker does not activate a hook.
- Taste keeps the project stack, Screen's design preferences, purposeful motion
  and real production contact details. Documented waivers handle conflicting
  kit checks. A Next.js request alone does not require static export.
- Routine audit and execution work stays in one agent. Optional upstream
  workflows do not grant delegation, browser, publishing or installation rights.
- The existing `build-design-system` folder was moved from the repository root
  back to its canonical `skills/` location. Its existing discovery junctions
  now resolve. A machine-local backup retains the previous layout and files.

Twelve other entries had pre-existing fingerprints that did not match the
documented path/content algorithm. Their source pins and files are unchanged;
their fingerprints now use the documented format. All 64 match their files.

## Verification

- Merged the latest `origin/main` before the final checks; already up to date.
- `pwsh.exe -NoProfile -File scripts/check-skill-updates.ps1`: exit 0,
  **62 unchanged upstream folders, two local-only skills, no failed checks**.
  See [the post-update JSON](2026-11-18-skill-updates-after.json).
- `pwsh.exe -NoProfile -File scripts/sync-skills.ps1 -Machine loq -Check`:
  **64 skills at 164 discovery paths verified**, including generated startup
  instructions. The earlier 161/164 result remains a historical report.
- Validated all entrypoints and invocation metadata, all 64 content fingerprints,
  preservation of existing files and byte-identical PR/default skill adapters.
- Parsed **166 Taste JavaScript modules and 138 JSON files**. Ran the website
  palette/type deal, hero dealer and retained app dealer in a temporary folder.
  Copy lint accepted clean copy and rejected an intentionally bad fixture.
- Ran Hill-Climb's actual scoring helper in isolated throwaway Git repositories.
  Before the update, both a measurement and a guard could leave HEAD moved.
  After the update, both restored the original branch/commit and rejected the
  step. Fleet's checkout was never used for these recovery tests.
- Whitespace validation passed with CRLF recognized as line endings. The
  repository has no application build manifest. No browser checks were requested
  or run; imported visual assets have not been visually verified here.

Focused test scripts and throwaway repositories stay outside Fleet. Recorded
results are in [the validation JSON](2026-11-18-skill-update-validation.json).

The checker now reads complete cached pinned trees before attempting a network
fetch of an old revision. It still fetches current upstream HEAD on every run,
fetches missing pins, and reports fetch/tree failures rather than hiding them.
This resolves the repeated old Cursor-pin fetch failure seen in the earlier
check. Original failed reports remain unchanged.

## Repository activity and candidates

The final check saw newer Design.how and Cursor repository heads than the
initial report. Their managed primary folders have no further changes; Cursor's
copied why folder is also unchanged. LottieFiles' head still matches its new
copied-source pin. Newer repository activity did not cause extra imports.

The final scan also found Design.how's `make-logo` entrypoint, which advertises
logo/wordmark directions from references. It joins the eight uninstalled
candidates in the initial report. Candidate entrypoints are relative to the
registered pins, so advancing those pins can remove earlier candidates from
the checker's "new" list. None was installed. Removed motion catalogue stubs,
excluded workflows, C-tier membership and unrelated libraries are unchanged.

Bundled icon licenses and photo attribution notes are recorded in
[the Taste asset notice](../docs/third-party/taste-assets-NOTICE.md).

Existing edits to `instructions/AGENTS.md`, `docs/agents/skill-runtime.md` and
`scripts/sync-skills.ps1` were preserved and are excluded from this update PR.
