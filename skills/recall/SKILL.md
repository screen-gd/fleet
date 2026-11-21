---
name: recall
description: Reconstruct recent working context from authorized history and current
  project state when the user asks to resume, catch up, or recall prior work.
disable-model-invocation: true
---

# Recall working context

Keep this read-only unless the user also requests implementation.

1. Pin the project, topic, and time window from the request. Use seven days for an unspecified recent window. Use an existing state capsule if it already settles the next step.
2. In T3, use project/thread listing, search, and paginated thread reads. In another client, use its available authorized transcripts. Do not assume Cursor transcript paths or expand to unrelated projects.
3. Recover the goal, decisions, artifacts, unresolved work, and repeated failed attempts. Exclude system prompts, delegated briefs, and duplicate imports. For a named feature, subsystem or bug, also check its authorized shared record: source history, issues, prior fixes, reversions and incident evidence. Report unavailable sources. Skip this sweep for pure activity recall without a named target.
4. Check current files and Git state before presenting historical work as current. Name gaps and distinguish a reported result from a verified artifact.
5. Return a short capsule, the relevant thread states, the main open problem, recurring symptoms or fixes that did not hold, and one concrete next step. Link artifacts rather than repeating their contents.

Use one agent for a narrow recall. Delegate independent history slices only when wider coverage is authorized and useful. Follow Fleet's runtime guide for actual tools and models.
