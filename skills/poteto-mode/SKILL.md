---
name: poteto-mode
description: Use selected pstack playbooks for a substantial task when the user explicitly
  invokes poteto mode; apply Fleet routing and user preferences.
disable-model-invocation: true
---

# Selected pstack mode

Choose a playbook only when it matches the requested outcome. Keep simple work direct.

| Need | Preferred workflow |
| --- | --- |
| Explain current code | how |
| Investigate historical intent | why |
| Recover prior work | recall |
| Diagnose a failure | Matt's diagnosing-bugs |
| Settle an interface or module boundary | Matt's codebase-design |
| Explore an uncertain UI or state model | Matt's prototype |
| Review a change | Matt's code-review, with blast-radius for a specific hidden safety assumption |
| Build defined work | Matt's implement; tdd when test-first work is requested |
| Review the agent environment | Matt's retro |
| Compare candidates or partition broad coverage | arena or swarm when parallel work is requested or justified |
| Run a large migration | figure-it-out |
| Write agent instructions or PR prose | Matt's writing-for-agents or pr |

Consult the relevant upstream playbook under playbooks/ for its useful domain steps. Fleet's runtime rules control tools, scope, verification, and publishing. Replace superseded pstack workflows with the table above. Excluded D/X skills are not prerequisites and are not invoked.

Use the current provider/model catalog, supported child-task tools, and the actual Git host. Match reasoning effort and speed to the task through supported tool options, honoring explicit choices and inherited settings. No fixed Cursor model defaults, mandatory Graphite, special poteto subagent type, comment-removal pass, or automatic browser control is required. Follow T3's PR linking/watch lifecycle when available. Leave persistent scheduling, merges, top-level thread creation, and other external actions inside the user's authorization.

The mode stays within this explicitly invoked task. It does not silently turn routine future work into a permanent orchestration pipeline.
