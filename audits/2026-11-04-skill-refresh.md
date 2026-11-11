# Fleet upstream refresh, November 4, 2026

Applied all **35 pending skill-folder updates**: 17 workflow folders and 18 catalogue folders. The post-update source check reports **99 unchanged upstream folders, two known retirements retained locally, and two Fleet-authored local-only skills**, with no available updates or failed checks. Fleet still manages **103 skills**.

[Applied revisions and verification details](2026-11-04-skill-refresh.json) · [Post-update source check](2026-11-04-skill-updates-after.json) · [Original findings](2026-11-04-skill-updates.md).

## What changed in daily use

- **Taste 2.1.5:** chart labels and split headings treat incoming values as text, reducing markup-injection risk. Screenshot files keep both images when widths share a viewport class. Clipped text measures correctly; real italic faces load; keyboard access and accessible names receive clearer guidance. The inspector warns about development servers and recommends checking the production build when browser work is requested.
- **Impeccable 4.8.0:** the refreshed folder includes live-editor whole-element removal with Undo/Discard/Apply, better Vue template handling, version checks for bundled engines and stronger cache-verification stamps. Documentation generation checks the user's choice before rewriting an existing design document. The engine pin is 0.1.18; it was not downloaded or executed by this update.
- **Unslop Design:** snapshots retain the responsive image actually selected by the browser, helper setup messages are corrected, and direction questions use the available structured tool. The recently fixed Codex shortcut remains **$unslop-design**, with the distinct Unslop Design display name. Fleet's writing skill keeps its separate identity.
- **Motion:** performance guidance distinguishes newer Motion versions from older shorthand-animation behavior and identifies cases still running on the main thread. Fleet keeps its merged Emil/Lottie identity and restrained-motion rules.
- **Matt workflows:** seven workflows specify fresh context for delegated work; small reviews and research still run directly. Setup templates improve tracker destination checks, blocker handling, issue-closing comments and GitLab queries. Existing tracker and domain-document choices are preserved.
- **PR helpers and orchestration:** fork heads no longer get mistaken for same-repository stack parents; watcher sleeps respect their remaining timeout; the plan checker handles multi-backtick code spans; worktree auditing handles GNU/BSD utilities. Large-program guidance uses supported harness tools and events. Council fixes known issues and checks the implementation before asking delegates to review it. Full-stop remains explicitly requested and never gains merge permission from an ambiguous phrase.
- **Catalogue pointers:** real installed names, prerequisites, license notes, source moves and collision information are refreshed. Fleet's controlled installation process and Devin invocation modes remain in place. These are catalogue updates, not installation or independent verification of the full packages behind them.

Ordinary prompts and skill names remain the same. These changes improve the guidance and helpers available when a relevant skill is used; installing them does not run a workflow, enable browser testing or authorize publishing.

## Updated folders

| Family | Count | Skills |
| --- | ---: | --- |
| Taste | 1 | `taste-skill` |
| Motion | 1 | `motion` |
| Unslop Design | 1 | `unslop-design` |
| Impeccable | 1 | `impeccable` |
| Matt | 8 | `code-review`, `research`, `codebase-design`, `improve-codebase-architecture`, `setup-matt-pocock-skills`, `grilling`, `wayfinder`, `implement-spec` |
| Pstack | 3 | `arena`, `swarm`, `poteto-mode` |
| Tstack | 2 | `full-stop`, `council` |
| Motion catalogue | 18 | `motion-catalogue`, `gsap-skills`, `framer-motion-skills`, `animate-css-skill`, `css-animation-skill`, `wiggle-claude-skill`, `claudedesignskills`, `hyperframes`, `algorithmic-art`, `p5js-hermes`, `remotion`, `shader-dev`, `cloudai-threejs`, `webgpu-claude-skill`, `threejs-ecs-ts`, `threejs-claude-skill-package`, `fal-ai-skills`, `generative-media-skills` |

## Local adaptations preserved

Preserved registry membership, names, tiers, invocation policies, exclusions, local startup preferences and machine routing. In particular:

- Matt remains the ordinary review/PR workflow. Fresh-context guidance applies when delegation is justified, without restoring mandatory agent panels or fixed Cursor model defaults.
- Catalogue entrypoints keep Devin's user/model modes and keyword phrases. Global installation blocks are replaced with Fleet's backup/pin/sync process. Links to uninstalled or excluded entries were not added. The Motion-team candidate was not substituted for Fleet's existing motion skill.
- The Unslop Design interface file is byte-for-byte unchanged from the recent namespace fix. Its attribution was retained and its source revision updated.
- Full-stop remains explicit-only with the no-merge boundary. Browser work still needs the user's request.
- Three upstream-deleted orch helper files remain locally as historical material. The current package test command excludes the retired orch suite. Nothing was deleted.

A full backup of the pre-update skills, registry and relevant configuration is available at:

`C:/Users/Administrator/.agents/skill-backups/Fleet/20261104-034727-546058-upstream-refresh`

## Two compatibility repairs

The checker previously aborted on Fleet-authored skills with no upstream URL. It now reports them as local-only and includes them in the total, while malformed non-local references still fail explicitly. It continues to compare primary sources; its output states that copied mergedFrom sources require a separate comparison. All four copied sources were checked separately and are unchanged.

Devin discovery exposed a pre-existing mismatch for minimalist-skill: its registry policy was explicit, but Devin allowed model selection. Added client metadata to enforce that existing explicit-only choice and refreshed its fingerprint. This is a metadata repair, not a new upstream update or a change in the intended policy. The other 67 unrefreshed managed folders are byte-for-byte unchanged.

## Verification

- Post-update checker: exit 0, 103 total entries, 101 primary upstream entries, no available updates, failed sources or missing pins.
- Sync and link check: 103 skills at 250 discovery paths verified.
- Devin skills list: all 103 managed entries have valid modes; explicit-only entries are user-only.
- All 103 skill entrypoints and invocation metadata checked; all 36 affected full-folder fingerprints match. The extra fingerprint is minimalist-skill's metadata repair.
- Focused helper tests: **52 passed, zero failed**, compared with 42 passing baseline tests before the new cases. A new Unix-only fake-CLI fixture was adapted to use a Windows .cmd shim and the platform PATH delimiter; the production watcher code remains upstream's version.
- Strict TypeScript check passed. Ten changed JavaScript helpers passed Node syntax checks. Screenshot collision/naming and cleanup selection checks passed without opening a browser.
- Verified existing names, tiers, policies, exclusions, startup preferences, machine routing and the corrected Unslop Design metadata against the backup.

No live browser session, Impeccable engine execution, new candidate installation, commit, push or external message was performed. The eighteen discovered candidate entrypoints remain candidates. Browser-dependent behavior was inspected as code and was not tested live.
