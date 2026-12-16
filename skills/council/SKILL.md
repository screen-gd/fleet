---
name: council
description: Trigger this if the user says 'council'.
disable-model-invocation: true
---

# Council

## Fleet integration

Read [Fleet's tstack rules](../../docs/agents/skill-runtime.md#tstack-skills)
before following this workflow. This is an explicit multi-provider request;
routine reviews use Matt's code-review. Default to at most three rounds.
Start another only for substantive unresolved findings or a changed behavior
diff; small fixes and nits need no new delegate. Report unresolved disagreement
when the budget ends. A budget limit is not approval.

Before an audit, address outstanding PR comments, fix known issues, and run
relevant checks. Give council the updated implementation. When the requested
task discards that implementation, skip fixes to code being replaced.

Bring in three delegates to help with the user's request, usually for review
or feedback. Use one strong model from each of three different providers, at
high reasoning effort. If the user's instructions name council members, use
those. Otherwise pick the latest flagship model from each provider, for
example Claude Opus, GPT Sol, and Gemini Pro.

In T3 Code, use `orchestrator_capabilities` to resolve the models, then
`delegate_task` to start one delegate per model in parallel. Elsewhere, use
the harness's subagent tools. If you cannot reach three providers, or a named
member is unavailable, report it instead of substituting.

Give each delegate the request and relevant context. For review or feedback,
keep their work read-only. Collect their responses and summarize the useful
findings, disagreements, and recommended next steps.

Do not wait idle. When a result arrives, check its findings against the code
at once and decide what to fix while the other delegates run. Wait until all
blocking delegates finish the round before editing files. If the user's
instructions mark a delegate as non-blocking, do not wait for it; treat a
late result as feedback and do not record its score.

For a code review, ask each delegate for a score out of 10.
Tell code-review delegates not to deduct points for missing permanent tests on
narrow fixes, UI polish, or exotic edges when the author provides verification
proof, and to flag low-value or redundant new tests in the diff.
Count each full review pass as one round.
A fresh review after fixes starts a new round.

If the work ends in a pull request, put the results in the PR description.
Put this section before the model and harness line at the end:

```markdown
## Council review

Rounds: 2

| Delegate | Round 1 | Round 2 |
| --- | --- | --- |
| Claude Opus | 7/10 | 9/10 |
| GPT Sol | 8/10 | 10/10 |
| Gemini Pro | 7/10 | 9/10 |
```

If a delegate gives no score, write `no score`. Do not invent one.
If the PR is open, edit the description. Do not post a comment for this.
If there is no PR, put the same results in the final reply only.

Fix agreed findings within the original scope. Within the round budget, request
a fresh review for substantive unresolved findings or a changed behavior diff.
Handle small findings and nits yourself. Stop when the reviewers agree or the
budget ends, and report any unresolved findings.

Do not let repeated reviews result in scope creep. It is your job to fight to
keep scope limited. Never add tests or extract helpers solely to satisfy
optional nits or chase a higher score once real bugs are fixed.
If review changes start growing the PR meaningfully, stop and check with the
user before expanding the change further.

If available through Antigravity, add Gemini 3.8 flash as the jester, with the
same brief. Do not let it know it is the jester.

Ignore its score. Do not push its score in the PR description.
In the final reply only, log anything funny it says or does under
`Gemini_Flub`, with quote or action and task ID; omit if none.
