# Emil skill installation, November 21, 2026

Installed `ask-emil`, `learn-taste` and `gestures` from
`emilkowalski/skills` at `64eb3deb9a5fbfa041faf783e0bc3fd635872e9c`,
the current upstream HEAD checked during installation.

- `ask-emil` recommends one installed UI or motion workflow. It uses Fleet's
  existing Matt prototype and does not recommend the excluded Swift skill.
- `learn-taste` proposes rules from the user's design corrections and writes
  only approved rules. It uses authorized history tools rather than assuming
  another client's transcript paths.
- `gestures` covers drag tracking, release physics, interruptible sheets and
  swipe interactions. Browser and real-device testing remain request-based.

All three keep short descriptions and explicit invocation in both their
entrypoints and Codex policy files. The upstream MIT license is in
`docs/third-party/emil-skills-LICENSE`. Registry pins and path/content
fingerprints record the adapted installed copies.

Verification:

- Native Codex `skills/list`, with `forceReload: true`, returns all three by
  their exact names, with `enabled: true` and no discovery errors.
- All 74 skills in the current working registry are discovered. Existing
  registry entries, exclusions, skill files and unrelated configuration were
  checked against a machine-local snapshot and are unchanged by this task.
- `sync-skills.ps1 -Machine loq` and `-Check` both pass: 74 managed skills at
  187 discovery paths. No prior discovery path needed replacing.
- Frontmatter, invocation policy and content fingerprints validate for all
  three additions. The actual live picker was not opened.

The update PR contains 67 skills: its earlier 64 plus these three. Seven other
in-progress local additions remain unstaged, so the installed machine has 74.
Other existing instruction and sync-script edits also remain outside this
commit. Focused verification scripts and the pre-install snapshot stay outside
the repository.

The new skills are available to Codex on the next turn. If T3's picker keeps
an older list, reopen the thread or restart T3 Code and search for the exact
names: `$ask-emil`, `$learn-taste` and `$gestures`.
