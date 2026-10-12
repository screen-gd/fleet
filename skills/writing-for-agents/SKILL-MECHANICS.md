# Skill invocation and routing

Use the installed `skill-creator` documentation as the source of truth for Codex metadata.

Keep a concise name and description in SKILL.md. For explicit-only use, set `policy.allow_implicit_invocation: false` in `agents/openai.yaml`, preserving unrelated fields. Existing `disable-model-invocation` frontmatter may be retained for other clients, but it is not a substitute for Codex's supported policy.

An explicit-only skill is available when the user invokes it. Do not load unrelated optional skills merely because another document advertises them. Shared technical reference material can be linked directly with a clear condition for reading it.

Use automatic discovery for a narrow workflow that should be selected from task intent. Keep one small router for related workflows when separate descriptions mostly repeat one another. Invocation policy and the actual context supplied by the host are distinct; do not promise zero context cost from metadata alone.
