---
name: pr
description: "Write a pull request description and file the PR. Use when drafting, creating, opening, filing or updating a PR, even when the user does not mention the PR body."
metadata:
  credits:
    skill: show-me
    author: Dex Horthy
    organisation: Humanlayer
    url: "https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md"
---

# Pull requests

This skill writes the PR description and files the PR, in that order. When the user only wants a description drafted or revised, do steps 3 and 4 and stop.

## Steps

1. **Check the branch.** Check whether a PR for this branch already exists; if it does, update it instead of opening another. Review the diff locally against the base branch (usually `origin/main`) to make sure its contents match the goal.
2. **Write the title.** Use a Conventional Commit title: `type(scope): plain-language outcome`, with scope optional. Follow the repository's allowed types and scopes. Look at recently merged PRs and Git history for examples. Keep the subject lowercase and under 72 characters, and explain why the change matters:

   BAD

   > ❌ perf(server): negotiate permessage-deflate on the websocket

   GOOD

   > ✅ perf(server): cut websocket frame size by 70%+ with gzipping

3. **Write the description** with [the template](#template). If the repository has its own PR template, follow that instead. Start the Summary with a short explanation of the problem from the user's prompt and the resulting behavior, then the smallest useful visual. Avoid an implementation inventory:

   BAD

   > ❌ Removed implicit workspace carry-over from every "new thread" entry point (cmd+n / cmd+shift+o, sidebar v1/v2 buttons, command palette). New threads inherit only the project from context; branch, worktree, and env mode always come from the configured defaults. Deleted buildContextualThreadOptions, startNewThreadInProjectFromContext, and the v1 sidebar's seed-context machinery.

   GOOD

   > ✅ My "new worktree" default was ignored when starting new threads on existing worktrees. Super unintuitive. Now your preferences always apply.

4. **Show verification, credit and check it.** Include a brief Verification note with the observed proof: repro output, a temporary check, a scenario or authorized before/after captures. Write `Tests kept: none` when no permanent test meets the repository's testing bar. End the description with the public model name and harness that made the changes, for example `Created with <model> in <harness>.` Include subagent models that wrote part of the change. Use the human-readable model name reported by the harness, runtime info or model catalog. Keep a known name even when it is unfamiliar; never guess or substitute another model. If model identity is unavailable, name the harness without guessing a model. Then check the title, description, quotes, and attachments for secrets and private details.
5. **Open the PR.** Open a real PR rather than a draft so review bots run. Use the host's CLI from `git remote -v` (or PR tool if available): `cafe pr create` on `git.cafe` (see `cafe-pr`), or `gh pr create` on GitHub. On GitHub, if `gh pr create` fails because the GraphQL rate limit is used up, open it through REST with `gh api repos/<owner>/<repo>/pulls -f title=... -f head=... -f base=... -F body=@<file>`. If the user also asked to babysit it, continue with the `babysit-pr` skill. When you update an existing PR by pushing fixes, post the fix update from the `leaving-pr-comments` skill. Post other follow-up comments only when they serve the user's request, using the same skill.

## Template

```markdown
## Summary

<diagram, diff-sketch, or tree>

## Evidence

- **Before:** <screenshot/output/failing test run>
  **After:** <screenshot/output/passing test run>

## Merge Danger

**Door:** <one-way or two-way>

<optional: description>

**Blast Radius:** <one-word description>

<optional: potential ramifications of merge>
```

## Template sections

Skip all preambles and keep prose brief. Use the repository's domain terms (from `CONTEXT.md` or `docs/agents/domain.md` if present).

### Summary

Pick the smallest view that makes the key point clear.

- Show logic or an algorithm as pseudocode:

```text
on(save)
  if content is unchanged
    return cached result
  write new content
  return fresh result
```

- Show runtime control flow as a call tree:

```text
submitForm
  createSession
    persistPrompt
    launchAgent
  navigateToSession
```

- Show UI structure as a component tree, including state and module boundaries that matter:

```text
<SessionPage> (apps/example/src/routes/session.tsx)
  useSessionEvents()
  <SessionToolbar>
    <RunSkillButton> (packages/ui)
```

- Show file responsibility or a broad refactor as a shallow file tree:

```text
src/
├── commands/       # parses user actions
├── sessions/       # owns session state
└── transport/      # sends API requests
```

- Show component interaction, control flow, or data flow with Mermaid:

```mermaid
sequenceDiagram
    participant User
    participant UI
    participant Daemon
    User->>UI: choose command
    UI->>Daemon: send expanded prompt
    Daemon-->>UI: stream result
```

- Use `diff` when the point is what changes and the surrounding shape already exists. Match the diff shape to the topic.

For a component change:

```diff
 <SessionPage>
   useSessionEvents()
   <SessionToolbar>
+    <RunSkillButton />
   <SessionTimeline>
+    <SkillResultCard />
```

For a file-layout change:

```diff
 src/
 ├── commands/
+│   └── show-me.ts       # expands the slash command
 ├── sessions/
-└── transport.ts
+└── transport/
+    ├── client.ts
+    └── stream.ts
```

For a call-tree or call-stack change:

```diff
 submitForm
   createSession
     persistPrompt
+    expandSkillMention
     launchAgent
-  navigateToSession
+  navigateToSession
+    subscribeToEvents
```

For a state or control-flow change:

```diff
 on(save)
-  write content
+  if content is unchanged
+    return cached result
+  write new content
+  invalidate cache
```

- Show the whole block when most of it is new, when omitted context would hide ownership or order, or when the user needs a copyable target shape:

```ts
function expandSkill(command: string): string {
  const skillName = command.slice(1);
  return `use the ${skillName} skill`;
}
```

#### Guidance

Place each visual next to the short text it supports. Keep only the calls, files, props, states, and boundaries needed to answer the user's current question or the options to resolve the current discussion point.

You may use one of these, you may use several, it is unlikely you will use all of them. Use your judgement and don't overwhelm the user.

### Evidence

Concrete evidence that the change works. Show a before and after.

UI changes require before and after images. Changes to motion or timing also require a short video showing the behavior. Browser work still requires an explicit request; if required evidence cannot be captured within the authorized scope or available tools, report what is missing before opening the PR.

On GitCafe, attach images with `cafe pr create --attach <path#alt>` (see `cafe-pr`). On GitHub, upload PR evidence and embed or link the uploaded images and videos in the description. Keep PR-only screenshots, recordings, and other evidence outside the repository; never commit them, including under `.github/pr-assets/`. If uploading is unavailable, report the limitation rather than committing the evidence as a workaround.

Every evidence link must open in the browser when clicked. Never host evidence as GitHub release assets: GitHub serves them as downloads. Use `github.com/user-attachments` uploads, or the `screen-gd/pr-assets` repository (outside the project repo) through its Pages URL, `https://screen-gd.github.io/pr-assets/<folder>/<file>`, which serves images and video inline. Raw URLs serve video as a download. Before posting, check each link with `curl -sI`: it needs an `image/*` or `video/*` content type and no `Content-Disposition: attachment`.

Prefer real test or command output showing the failure before and the pass after.

### Merge Danger

Describe whether it's a one-way or two-way door. You can walk back through two-way doors, but not one-way doors. A PR that is cheap to roll back is lower risk. Changes that involve destructive actions or hard-to-reverse decisions are one-way doors.

The blast radius is the potential impact or scope of the changes introduced by this PR. Consider all possibilities. Examples are layout shift, breakages for consumers, mobile responsiveness, etc.
