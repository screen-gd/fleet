# Fleet

Screen's editable home for agent skills and working preferences on Lenovo-LOQ.

- [Skills audit, October 12, 2026](audits/2026-10-12-skills.md): usage evidence and the original 82-entry audit.
- [Interactive ranking](audits/skills-ranking.html): the original 58 managed skills on a 1-10 scale, with Dither Kit charts. All 14 originally marginal skills are kept; D/X entries are excluded from the active list.
- [Ranking data](audits/skills-ranking.json): current scores, overlap decisions, pinned sources, and the preserved original catalog.
- [Design workflow guide](docs/design-workflows.html): interactive Dither Kit guide to brand kits, generated frontend references, image-to-code and Taste workflows.
- [Skill refresh, October 21, 2026](audits/2026-10-21-skill-refresh.md): 35 updated skills, eight relocated sources, and two retained legacy workflows. Weekly update checks report in the T3 conversation.
- [Tstack installation, October 26, 2026](audits/2026-10-26-tstack.md): Theo's nine PR workflows, with Fleet routing and invocation policies.
- [Skill merges, October 28, 2026](audits/2026-10-28-skill-merges.md): three classic style skills removed; motion, pr, bro and explain merged from overlapping skills.
- [Skill overlaps, October 28, 2026](audits/2026-10-28-skill-overlaps.html): 19 groups of conflicting or duplicate skills, rule clashes and proposed merges, with Dither Kit charts.

## Managed setup

- [registry.json](registry.json): 63 selected skills, their source references, invocation policy, and content fingerprints. Screen trimmed the list from 115 on November 11, 2026; the removed folders are in `.agents/skill-backups/Fleet/20261111-trim-57`.
- [skills/](skills/): the canonical editable files. The [runtime guide](docs/agents/skill-runtime.md#which-skill-for-which-job) lists which skill fits which job.
- [Tstack workflows](docs/agents/skill-runtime.md#tstack-skills): eight skills for reviewing, updating, monitoring and shipping PRs. Full-send, full-stop, council and sol-loop require explicit invocation. Filing now lives in Matt's `pr` skill.
- [instructions/AGENTS.md](instructions/AGENTS.md): your existing preferences and service routing, now maintained here.
- [machines/loq.json](machines/loq.json): the single machine in this setup.
- [Runtime guide](docs/agents/skill-runtime.md): T3/Windows integration and workflow boundaries.
- [Theo's demonstrated Fleet pattern](docs/theo-fleet.md): source and what this setup borrows.

Codex and OpenCode use the shared personal `.agents/skills` set. Claude Code's personal `.claude/skills` paths also point to the canonical Fleet files. Edit a managed skill here and the installed paths see the same content.

The Taste, design-system, tstack and Emil skills are also linked into `.codex/skills` through `librarySkillRoots` in the machine profile. Other libraries in that directory remain outside Fleet.

## Install or verify on LOQ

Check upstream changes without applying them:

```powershell
pwsh.exe -NoProfile -File .\scripts\check-skill-updates.ps1
```

The checker compares each pinned upstream skill folder with its current source, including supporting files. It reports known retired workflows separately and leaves local adaptations untouched.

Run from this repository:

```powershell
pwsh -NoProfile -File .\scripts\sync-skills.ps1 -Machine loq
pwsh -NoProfile -File .\scripts\sync-skills.ps1 -Machine loq -Check
```

The installer validates the registry, links only selected skills, and moves replaced or excluded paths into `.agents/skill-backups/Fleet/` before changing discovery. It exports the canonical default-skill routing block into each client's startup instructions; `-Check` verifies that text as well as the links. See the [routing diagnosis](audits/2026-10-21-skill-routing.md). Unrelated installed libraries are left alone. Installation state is recorded in `.agents/fleet/installed.json` outside the repository.

The skills are available on the next turn. Start a fresh client session if its skill catalog is cached. Explicit-only skills remain explicit-only; installation does not run them.

## Restore after a Windows reset

Install Git, PowerShell 7, Bun, and the agent apps you use. In PowerShell 7, sign in to Git.cafe and clone the private repository over HTTPS, which does not need your old SSH key:

```powershell
bun install -g @gitcafe/cli
cafe auth login
cafe auth http setup
New-Item -ItemType Directory -Force "$env:USERPROFILE\Documents\Github" | Out-Null
Set-Location "$env:USERPROFILE\Documents\Github"
git clone https://git.cafe/screen/fleet Fleet
Set-Location Fleet
pwsh -NoProfile -ExecutionPolicy Bypass -File .\scripts\sync-skills.ps1 -Machine loq
pwsh -NoProfile -ExecutionPolicy Bypass -File .\scripts\sync-skills.ps1 -Machine loq -Check
```

If Windows gives the laptop a different name, first set `hostname` in `machines/loq.json` to the value printed by `$env:COMPUTERNAME`. The installer derives your user directory and Fleet location automatically.

The installer restores all 63 managed skills and instruction pointers for Codex, Claude Code, OpenCode, and the shared `.agents` directory. Keep the Fleet checkout in place because the installed links point to it. Open fresh agent sessions after installation. Codex's global instruction and personal skill paths are documented in [OpenAI Docs](https://learn.chatgpt.com/docs/customization/overview).

Sign back into your agent providers and reconnect service tools separately. Fleet does not contain credentials, SSH private keys, chat history, agent app settings, or other installed skill libraries.

Fleet uses a local Markdown issue tracker. Product repositories keep their own tracker and domain configuration. The private repository is [screen/fleet on Git.cafe](https://git.cafe/screen/fleet), with `origin` using HTTPS and `main` as the default branch.

Raw chat history, credentials, and machine-local backups are not included. The original 82-entry audit is retained as historical evidence, separate from the active skill list.
