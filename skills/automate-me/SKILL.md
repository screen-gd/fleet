---
name: automate-me
description: "Create or update a personal working-style skill from explicit preferences and relevant examples."
disable-model-invocation: true
---

# Capture working preferences

Use the installed `skill-creator` guidance to write a personal skill. Find its path in the available skill catalog rather than assuming a tool name or client-specific location.

1. Look for an existing matching `*-mode/SKILL.md` in the current project's `.agents/skills` and the user's `.agents/skills`. Preserve its location and existing preferences unless the user changes them.
2. Start with the current conversation and user-supplied examples. If the user requests history analysis, use only the available, authorized history for this workspace, limited to changes since the existing skill's last update when that timestamp is known. Do not search unrelated projects or invent transcript paths. When history is unavailable, proceed with the supplied evidence and state the limit.
3. Distinguish explicit preferences from repeated observations. Label weak observations instead of turning them into permanent rules. Ask only for missing preferences that materially affect the result, using the question tool available in this session or a concise direct question.
4. Draft or update the skill in the existing location; for a new personal skill, use the user's `.agents/skills/<handle>-mode` unless they request project scope. Use the name already provided or ask if it is required to choose the destination.
5. Keep only non-default working preferences. Use short triggers and the supported `agents/openai.yaml` invocation policy. A personal mode is explicit-only unless the user asks for it to apply automatically.
6. Apply the user's writing preferences, verify the files and references, and present the result. Create commits or PRs only when included in the requested workflow.

Completion: a valid, reviewable skill that reflects the user's stated style. Do not require an interview, transcript mining, a worktree, or a PR when the supplied request already settles the edit.
