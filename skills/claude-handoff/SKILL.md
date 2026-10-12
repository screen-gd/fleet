---
name: claude-handoff
description: Prepare a redacted context handoff and start a fresh child agent when
  the user explicitly requests a background continuation.
disable-model-invocation: true
---

# Hand off to a fresh agent

1. Use Matt's handoff to capture the goal, decisions, exact remaining work, verification state, and references in an OS-temporary file. Redact credentials and unnecessary personal data.
2. A request to start a fresh background agent authorizes a child task, not a new top-level T3 conversation. In T3, discover the requested model and use delegate_task with the handoff contents. Keep the task ID. In a native client, use its supported child-agent mechanism.
3. For standalone Claude Code, check that the installed CLI supports background agents. In PowerShell, read the handoff with Get-Content -Raw -LiteralPath and pass that variable as an argument to claude --bg --name; never construct and evaluate a shell command from the handoff text.
4. Report where continuation started and how to track it. If the client cannot start a background child, deliver the handoff and state the missing capability; do not invent a launch result.

Do not duplicate specifications, commits, or plans in the summary when a path or link suffices. A simple request for a handoff document uses handoff and does not launch another agent.
