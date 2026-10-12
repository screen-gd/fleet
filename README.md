# Fleet

Screen's editable home for agent skills and working preferences on Lenovo-LOQ.

- [Skills audit, October 12, 2026](audits/2026-10-12-skills.md): usage evidence and the original 82-entry audit.
- [Interactive ranking](audits/skills-ranking.html): 58 installed skills on a 1-10 scale, with Dither Kit charts. All 14 marginal skills are kept; D/X entries are excluded from the active list.
- [Ranking data](audits/skills-ranking.json): current scores, overlap decisions, pinned sources, and the preserved original catalog.

## Managed setup

- [registry.json](registry.json): 58 selected skills, their source references, invocation policy, and content fingerprints. Matt wins overlapping workflows.
- [skills/](skills/): the canonical editable files. 44 existing adapted copies were preserved; 14 new skills were installed from the audited commits.
- [instructions/AGENTS.md](instructions/AGENTS.md): your existing preferences and service routing, now maintained here.
- [Original Codex AGENTS.md](instructions/original-codex-AGENTS.md): an unchanged copy recovered from the pre-Fleet backup. Keep this as a reference; the installer uses the current instructions above.
- [machines/loq.json](machines/loq.json): the single machine in this setup.
- [Runtime guide](docs/agents/skill-runtime.md): T3/Windows integration and workflow boundaries.
- [Theo's demonstrated Fleet pattern](docs/theo-fleet.md): source and what this setup borrows.

Codex and OpenCode use the shared personal `.agents/skills` set. Claude Code's personal `.claude/skills` paths also point to the canonical Fleet files. Edit a managed skill here and the installed paths see the same content.

## Install or verify on LOQ

Run from this repository:

```powershell
pwsh -NoProfile -File .\scripts\sync-skills.ps1 -Machine loq
pwsh -NoProfile -File .\scripts\sync-skills.ps1 -Machine loq -Check
```

The installer validates the registry, links only selected skills, and moves replaced or excluded paths into `.agents/skill-backups/Fleet/` before changing discovery. Unrelated installed libraries are left alone. Installation state is recorded in `.agents/fleet/installed.json` outside the repository.

The skills are available on the next turn. Start a fresh client session if its skill catalog is cached. Explicit-only skills remain explicit-only. Marginal and experimental workflows stay available; installation does not run them.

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

The installer restores all 58 managed skills and instruction pointers for Codex, Claude Code, OpenCode, and the shared `.agents` directory. Keep the Fleet checkout in place because the installed links point to it. Open fresh agent sessions after installation. Codex's global instruction and personal skill paths are documented in [OpenAI Docs](https://learn.chatgpt.com/docs/customization/overview).

Sign back into your agent providers and reconnect service tools separately. Fleet does not contain credentials, SSH private keys, chat history, agent app settings, or other installed skill libraries.

Fleet uses a local Markdown issue tracker. Product repositories keep their own tracker and domain configuration. The private repository is [screen/fleet on Git.cafe](https://git.cafe/screen/fleet), with `origin` using `git@git.cafe:screen/fleet` and `main` as the default branch.

Raw chat history, credentials, and machine-local backups are not included. The original 82-entry audit is retained as historical evidence, separate from the active skill list.
