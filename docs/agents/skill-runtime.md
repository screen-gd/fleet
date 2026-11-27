# Running the managed skills

When instructions disagree, the order is: the current repository's own `AGENTS.md`, then a skill Screen runs by name, then `instructions/AGENTS.md`, then a skill the agent chose itself. Pick the smallest skill that finishes the task, and read only that skill and the references it needs. A clear task goes straight to the work, with no forced interview, prototype or planning step.

Installing a skill does not run it. Skills marked explicit in `registry.json` run only when Screen names them. That covers the visual direction, image, UI, motion and design-system skills below, so suggest one when it fits and let Screen call it. Keep descriptions short: one sentence on what the skill does, one on when to use it.

## Default skill routing

The marked block in `instructions/AGENTS.md` is the one place to edit the default routing. `sync-skills.ps1` copies the whole of `instructions/AGENTS.md` into each client's startup file, with links made absolute, and `-Check` confirms the copies match. Restart a client session to pick up a change.

## Which skill for which job

- Writing: `unslop` on everything. `writing-for-agents` for skills and agent instructions.
- Code: `typescript-best-practices`, `diagnosing-bugs`, `tdd`, `codebase-design`, `domain-modeling`, `research`, `blast-radius`, `explain`.
- Review: `code-review`. `council` and `sol-loop` add extra model reviews on request.
- Visual direction: `taste-skill` (upstream name `design-taste-frontend`). Image references: `brandkit`, `imagegen-frontend-web`, `imagegen-frontend-mobile`, `image-to-code-skill`.
- Static artwork: `canvas-design` for posters and PNG or PDF designs, with bundled fonts. Agent Sprite Forge: `generate2dsprite` for sprites, `generate2dmap` for maps, `generate2dmedia` for generation routes, `video2dsprite` for animation, and `codeart2d` for code-drawn art. All six are explicit-only. `hires-image` (explicit) makes print-resolution, highly detailed images: drawn from data at full size, or a tiled detail pass over a generated master. Sprite Forge needs Python with NumPy, Pillow and SciPy; video processing also needs FFmpeg. Generation uses available host tools or configured providers.

For Sprite Forge on Windows, set `$env:PYTHONUTF8='1'` in PowerShell before running Python commands. Canvas Design can use ReportLab for PDFs; codeart2d's SVG renderer uses `resvg-py>=0.5,<0.6`.
- Emil workflow selection: `ask-emil` recommends one installed UI or motion skill; `learn-taste` proposes design rules for approval. Both are explicit-only.
- UI build and polish: `emil-design-eng`, `ui-review`, `break-ui`, `mobile-native`, `apple-design`, `ask-sonner`, `pick-ui-library`.
- Motion: `gestures` for drag, swipe and sheets, `animate` for web, `animate-expo` for native, `choreograph` for grouped motion, `review-animations` to critique, `improve-animations` to audit, `find-animation-opportunities` and `remove-animations` to add or cut, `animation-performance` for dropped frames.
- Design systems: `design-system-boss` for vague whole-app asks, then `build-design-system`, `migrate-design-system`, `component-docs`, `token-mapping`. `lime` and `quartz` are explicit rule sets; choose one per project.
- Thinking a decision through: `grilling`, `grill-me`, `prototype`, `ask-matt`.
- Long work: `to-spec` writes the plan down, `to-tickets` splits it, `wayfinder` tracks work across sessions. `setup-matt-pocock-skills` sets up the tracker they need.
- Explaining: `bro` for a plain-talk recap, `teach` for a lesson.
- Sessions: `handoff` saves current work, `recall` rebuilds earlier work.
- Screen's own: `site-visibility`, `reel-edit`.
- Principles: the 14 essays in `docs/principles/` are plain files, not skills. Skills link to the ones they need.

Screen's design preferences apply to every imported example: skeletons for loading, and motion with a purpose and reduced-motion support.

## Tools and delegation

- Keep ordinary work in one agent. For approved parallel work, state file ownership and the done condition.
- In T3, find providers and models with `orchestrator_capabilities`. Use native child agents when they support the requested model, and `delegate_task` otherwise. Honor requested models and report unavailable ones without substituting.
- Each new review round is a new delegated task with full context. Follow its returned `next` instead of polling, and stop it with `task_cancel`.
- Read a supplied T3 thread with `t3_thread_read`. Create top-level threads only on request.
- Use the repository's real Git host and CLI. GitHub commands apply to GitHub work only.

## Tstack skills

`takeover`, `babysit-pr`, `modernize` and `leaving-pr-comments` run when the task matches. `full-send`, `full-stop`, `council` and `sol-loop` are explicit. `pr` writes the description and files or updates the PR. `code-review` is the ordinary review.

- `full-send` permits pushing and merging its own task branch after its merge gate. `full-stop` permits preparing and pushing, and leaves the PR unmerged. A plain implementation request selects neither.
- Browser testing needs a browser request in the current task. No skill grants it.
- Link every PR you create, take over or push with `link_pull_request` as the next call. Use `watch_pull_request` when asked to monitor or when work waits on checks or reviews: push first, then watch and end the turn. Unwatch before handing back. Child agents never watch.
- Post comments only within Screen's authorization. One standing exception: after an authorized push of fixes to an existing PR, post the fix update from `leaving-pr-comments`.
- The `babysit-pr/scripts/pr-wait` fallback needs Python 3, authenticated `gh` and POSIX `fcntl`, so it cannot run on native Windows. Outside T3 on Windows, report that no watcher is available instead of writing a loop.

## Adding, removing and updating skills

- Add: copy the skill and its references into `skills/`, pin the upstream revision in `registry.json`, keep its license under `docs/third-party/`, then run `scripts/sync-skills.ps1` and `-Check`.
- Remove, only when Screen asks: move the folder to `.agents/skill-backups/Fleet/`, delete its registry entry, add its name to `excludedNames`, then sync. An upstream deletion is not a reason to remove a local skill.
- Update check: `pwsh.exe -NoProfile -File scripts/check-skill-updates.ps1` compares each pinned skill with its source and changes nothing. Applying an update needs Screen's OK and must keep Fleet's local edits.
- Fingerprints use `sha256-path-content-v1`: sort a skill's files by relative POSIX path, then SHA-256 each UTF-8 path, a NUL byte, the file's raw bytes and another NUL byte, in order. Refresh `contentSha256` after editing a skill.

On November 11, 2026 Screen trimmed the registry from 115 to 63 skills, removing unused planning and mode skills and the 18 motion-catalogue pointers, and moving the 14 principle essays to `docs/principles/`. The removed folders are in `.agents/skill-backups/Fleet/20261111-trim-57`, which also holds seven skills that were restored the same day. Earlier changes are recorded in `audits/`.
