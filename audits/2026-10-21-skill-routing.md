# Default skill routing, October 21, 2026

Found a startup-routing weakness, not a missing-skill installation. Added direct default-skill rules to the generated client instructions and broadened the PR-writing trigger. The current T3 thread has already reloaded those rules. No invocation policies were changed.

## Findings

- All 98 managed skills pass the existing link check across 236 discovery paths. `pr`, `unslop`, `ask-matt`, `code-review`, `writing-for-agents` and `typescript-best-practices` are linked in the shared and Claude discovery roots. The three reported default skills permit implicit invocation. Their absence from `.codex/skills` is not a defect: Codex discovers the shared `.agents/skills` paths, and the actual prompt inspection includes them.
- A fresh `codex debug prompt-input` inspection on CLI 0.163.0 showed the `pr`, `unslop` and `ask-matt` descriptions and the Fleet instruction pointer, but not the contents of Fleet's preference file or the skills themselves. The generated global instruction files were only 252-byte pointers. The agent had to follow those pointers before seeing most routing preferences.
- `pr` said only "Use when writing a PR body." That allows semantic matching, but gives the selector little direct wording for requests to open, create, draft or update a PR. The runtime guide named PR writing as a preferred workflow without an upfront rule requiring it before drafting a description.
- `unslop` was already required by the canonical preference file. Skipping it after reading that rule is an instruction-following failure; changing metadata cannot guarantee it never happens. Its body may also remain in a conversation after a previous read, so absence of a new file read alone does not prove it was ignored.
- `ask-matt` described default use when the user supplied no workflow, but the canonical always-loaded pointers did not include that routing rule directly.
- 48 workflows, including the pstack principles, are explicitly restricted from automatic selection. Their descriptions sometimes say "Apply when...", but the invocation policy still controls whether they are eligible for automatic selection. Those policies were preserved rather than enabling every installed workflow.

[Official skill documentation](https://learn.chatgpt.com/docs/build-skills) explains progressive loading and description-based implicit selection: permitting implicit invocation does not force the full skill body into context. [Official instruction documentation](https://learn.chatgpt.com/docs/agent-configuration/agents-md) explains the startup instruction chain. No documented always-run skill metadata switch was established by these sources.

## Changes

`instructions/AGENTS.md` now owns one marked default-routing block. The installer exports that block, with absolute Fleet skill paths, into the four configured startup files for shared agents, Codex, Claude and OpenCode. The preferences remain canonical in Fleet; the exported copies are generated.

The block requires:

- `unslop` for every response and written artifact.
- `ask-matt` at task start when the user has not chosen a workflow.
- `pr` before drafting or revising a PR description, including opening or updating a PR.
- The existing matching skills for TypeScript, requested code reviews and agent documentation.

The rules allow reusing already loaded skill instructions and preserve existing task authorization. They do not start optional modes, browser testing, delegation or publishing automatically. Other skills retain their existing invocation policies.

Broadened `pr` and clarified `ask-matt` descriptions, then refreshed their full-folder content fingerprints. No PR template, skill body workflow or explicit-only metadata was replaced. Updated the runtime guide to explain the mechanism and its limits.

## Verification

- Before installation, `sync-skills.ps1 -Check` failed on all four stale generated instruction files. After installation it passes: 98 skills at 236 discovery paths, with the new instruction text.
- The fresh model-visible prompt now contains the PR, unslop and ask-matt startup rules plus absolute Fleet skill paths. The updated PR description is present too.
- The PR body remains unloaded at startup, as expected for progressive loading. The new instruction explicitly requires reading it when drafting a PR description; this audit did not run an independent model behavior test or create a real PR.
- Checked all registry entries against their actual policy sidecars: 50 intent-based and 48 explicit-only entries, unchanged. Checked the six exported skill links and refreshed the two modified fingerprints.
- T3 injected the regenerated AGENTS instructions into this conversation after installation. Other clients may need a fresh session if they cache their instruction chain.

The audit verifies discoverability and prompt visibility. It does not prove a particular earlier PR miss or guarantee future model compliance. The demonstrated local test is for Codex; generated instruction text was also verified for the other configured clients, without claiming their model behavior was tested.

Saved the pre-change Fleet files under the machine-local backup `C:/Users/Administrator/.agents/skill-backups/Fleet/20261021-033555-skill-routing`. The installer separately backed up the four previous startup files under `C:/Users/Administrator/.agents/skill-backups/Fleet/20261021-033652-584`. No raw chat history or credentials were copied into Fleet. Official documentation was accessed directly because Executor was unavailable.
