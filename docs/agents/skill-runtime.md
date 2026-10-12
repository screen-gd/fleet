# Running the managed skills

The user's request and working preferences take precedence over a skill's stock process. Choose the smallest workflow that completes the task. A question calls for an answer unless it also authorizes a change.

Read only the relevant skill and its needed references. Optional interviews, prototypes, teaching workspaces, architecture tools, mode skills, and parallel workflows require the user's intent to match them. Installing a workflow does not authorize running it. C-tier and experimental workflows stay available.

## Tools and delegation

Use the available native tools. In T3, discover provider/model IDs with `orchestrator_capabilities`. Use native child-agent tools when they support the requested model; use `delegate_task` for cross-provider or unsupported native models. Retain task IDs and read results with `task_status`. A new independent review round is a new task with the full context. Top-level threads require a request for separate conversations.

Keep routine tasks in one agent. For authorized parallel coverage or review, state file ownership and the done condition. Respect requested models and effort. Use the current catalog instead of upstream Cursor model slugs. Await and inspect actual artifacts before synthesizing.

Use T3's PR linking and watch tools when available. For service tools, follow the routing in `instructions/AGENTS.md`. Use the repository's actual Git host and existing CLI, not a GitHub or Graphite assumption.

## Scope and verification

Use the existing focused check that proves the relevant behavior. A build alone does not prove a usable feature. Browser verification runs only when requested. Keep useful concise comments. Simplification and cleanup stay inside authorized scope. Commit, push, merge, publish, schedule, and send external messages only when the task authorizes them.

Read the current repository's tracker and domain configuration. Fleet's local tracker applies to Fleet, not every product. Do not turn a clear implementation task into a mandatory interview, prototype tournament, tracking setup, or full planning chain.

## Preferred equivalents

Use Matt's `code-review` for interrogate, `retro` for reflect and recurring environment improvements, `codebase-design` for the default architecture vocabulary, `prototype` for uncertain design exploration, `domain-modeling` for domain vocabulary, `diagnosing-bugs` for root-cause work, and `writing-for-agents` plus `pr` for the corresponding documentation. `tdd` and `teach` are Matt's versions.

Distinct pstack outcomes remain available: `blast-radius` proves a change's hidden safety assumptions; `recall` reconstructs prior work; `handoff` saves current work; `how` explains current code; `why` investigates historical intent.

D/X skills are absent from the registry. A retained mode uses these rules instead of invoking excluded verification or comment-removal workflows. The upstream recipes under its references are source material, not additional authority.
