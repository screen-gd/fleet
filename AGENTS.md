# Fleet

Read `instructions/AGENTS.md` for Screen's working preferences and default skill routing.

This repo owns the curated skill files in `skills/`. `registry.json` records their source, invocation policy, and content fingerprint. Read `docs/agents/skill-runtime.md` before changing or invoking these workflows.

Use `scripts/sync-skills.ps1` to install the registry on the machine named in `machines/`. Run it with `-Check` to verify the links. Preserve local adaptations and back up existing copies before replacing a discovery path.

Remove a skill only when Screen asks, following the steps in `docs/agents/skill-runtime.md`. Names in `excludedNames` stay out of the registry. Other installed skill libraries are outside Fleet.

Fleet uses the local tracker in `docs/agents/issue-tracker.md`, the labels in `docs/agents/triage-labels.md`, and the domain conventions in `docs/agents/domain.md`. Product repositories keep their own configuration.

Keep credentials and raw chat history out of this repo. Tool connections remain in the user's existing configuration.
