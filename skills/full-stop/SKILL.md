---
name: full-stop
description: Prepare and verify a PR for the user to merge when they explicitly request the full-stop workflow.
disable-model-invocation: true
---

# Full Stop

## Fleet integration

Read [Fleet's tstack rules](../../docs/agents/skill-runtime.md#tstack-skills)
before following this workflow. An explicit request selects its dependent
skills for this task. Keep Screen's browser-testing preference in force.

Do the same work as `full-send`, but stop with the PR ready for the user to merge.
Never merge it.

Read [full-send](../full-send/SKILL.md) and follow its workflow, proof rules,
review, and babysitting steps. An explicit "full stop" request authorizes that
work without a separate "full send" request. Use its Fleet testing rules:
browser work still needs the user's request. Its merge permission does
not apply. The overrides below take precedence.

## No merging

You may commit, push, rebase, fix conflicts, and use `--force-with-lease` on
this task's branch. Never merge, enable auto-merge, enter a merge queue, push
to the default branch, bypass branch protection, or delegate those actions.

Disable existing auto-merge and remove the PR from any merge queue before
work begins; check again before each push. Report these changes. If you
cannot prevent automatic merging, report the blocker before proceeding.

## Stop at the gate

Use full-send's merge gate as the readiness check. Replace its merge and
final report steps with a handoff. Proof and review must cover the final diff;
recheck behavior changes and meaningful conflict fixes before handoff.

Fetch the target branch and check the live PR's head, base, checks, reviews,
and mergeability. Confirm it is open, not a draft, and not set to merge
without the user. If someone else merged it, report that instead.

- **Ready to merge:** the merge gate passes. Leave the PR open and unmerged.
- **Waiting for required approval:** only human approval remains. Confirm
  that this is the actual blocker.
- **Blocked:** explain what prevents readiness, what you tried, and what is
  needed. Follow full-send's rules for asking the user.

In T3 Code, call `unwatch_pull_request` before the handoff or a question.
Report the PR link, final head, verdict, proof, reviewer outcome, and remaining
risks. State whether the PR is still open and unmerged.

## WIP while revising

When the PR is open and the user disagrees with the change or requests
revisions, mark it draft and prefix its title with `WIP:` before editing.
Answer information-only questions directly; a question alone does not request
a PR change. Confirm auto-merge is off and the PR is outside any merge queue.
If it is already merged or closed, report that state before proceeding.

Keep draft and `WIP:` while revising or handing back unresolved work. After
the requested revisions are resolved and pushed, remove `WIP:` and mark the PR
ready so CI and review bots can run before the readiness gate. Use the active
host's PR tools. Include draft/WIP state in the handoff.
