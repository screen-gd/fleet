# The Fleet pattern used here

Theo's [skills video](https://www.youtube.com/watch?v=0oXOOlqVu5M&t=1316s) describes Fleet as a repository where he manages selected skill files and knows which machines should receive updates. Around 23:47, he describes taking the parts he wants and keeping them in Fleet instead of installing the whole library. Around 25:31, the newly selected skill is available across his machines.

The [accessible transcript](https://moderncreator.app/2026-08-19-theo-t3-gg-so-i-tried-matt-pocock-s-ai-agent-skills) supports those details. `github.com/t3dotgg/fleet` returned 404 during this setup, so this repo follows the demonstrated pattern; it is not a copy of an inspected public checkout.

For Screen, the pattern is:

- One canonical curated set with source references and preserved local adaptations.
- One machine profile for the actual LOQ.
- A repeatable install/check command and backups outside the repo.
- Personal preferences and runtime routing maintained here.
- A ranked audit to inform choices, with Matt selected for overlapping workflows.

Multi-machine SSH access, remote publishing, and a mandatory idea-to-ship pipeline are not configured. Add a real machine profile when another machine exists.

Discovery was checked against the official [Codex local-skill locations](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills), [Claude Code personal skills](https://code.claude.com/docs/en/skills), and [OpenCode skill locations](https://opencode.ai/docs/skills/). Codex and OpenCode use the shared `.agents/skills` set; Claude gets its personal `.claude/skills` links.
