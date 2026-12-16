---
name: leaving-pr-comments
description: Format agent-authored PR comments and review replies, and post the fix update after pushing fixes to an existing PR.
---

# Leaving PR Comments

## Fleet integration

Apply this workflow when the user's request authorizes a comment or reply, and
after every push of fixes to an existing PR. Formatting guidance alone does not
authorize other posts.

## Fix update

After you push commits to an existing PR, post a fix update once the push has
landed and the remote head matches your commit. The pushed fixes include
review findings, CI failures, conflict resolution, a rebase or merge of the
base branch, and changes the user asked for. One push gets one update; a
batch of fixes pushed together shares it.

- **Placement:** reply in the thread of each finding the push resolves, when
  the host supports threaded replies. Cover changes that answer no thread in
  one top-level comment. Use the host's own CLI (`gh pr comment`, `cafe pr
  comment --reply-to <id>`).
- **Content:** for each fix, the commit SHA, the file and the behavior that
  changed, and how it answers the finding. Then the checks you ran on the
  pushed head with their results, and anything still open.
- **Description:** update the PR description too when the push makes it
  inaccurate, such as changed counts, test results, or scope.

Skip the update only for a push that changes nothing a reviewer would read,
such as a retry of the same head. Report each posted comment URL to the user.

Prefix every agent-authored comment left on the user's behalf with this note
callout:

```md
> [!NOTE]
> 🤖 **<model> responding on behalf of <user>**

Actual comment starts here.
```

Use the human-readable name of the model that wrote the comment, as reported by
the harness, runtime info, or model catalog, and the user's name or PR host
login. Treat models reported by the harness as public by default; do not omit or
replace a known model name because it is newer than your training cutoff or
unfamiliar.

Use the harness name alone only when the harness does not expose a model name.
Do not guess or substitute another model's name.

Before posting, check the entire comment, including quoted text and
attachments, for secrets and private details.

Keep the attribution inside the note and the actual reply outside it. The
context line must start with the robot emoji. Do not add a horizontal rule,
Setext underline, heading, signature footer, or a second attribution.

Apply this format to top-level PR comments, inline review comments, replies to
bots or reviewers, and written explanations used before resolving or
dismissing feedback. Do not add it to PR descriptions, commit messages, or text
the user explicitly asked to post verbatim without attribution.

Write the comment itself in a direct style:

- Lead with the conclusion.
- Cite the relevant code, behavior, check, or reproduction.
- Keep it concise and avoid filler, canned thanks, or status narration.
- Distinguish verified facts from judgment.

Preview the final Markdown before posting so quoting and blank lines render as
shown. After posting, verify that the PR host returned the comment or review
URL. Resolve a review thread only after its response was posted successfully.
