---
name: code-review
description: "Review a PR, branch, commit range, or working-tree changes for defects and requirement mismatches."
---

# Review changes

Review the requested changes without modifying them.

1. Establish the scope from the request. For a branch or PR, resolve the requested base and compare its merge-base to HEAD. For uncommitted work, inspect staged and unstaged diffs plus relevant untracked files. State the scope; ask only when several plausible targets remain.
2. Read the changed code and the relevant callers. Use repository standards where they add information beyond existing tooling.
3. Find the requirements in the request, linked issue, or nearby spec. If no spec exists, continue reviewing correctness and standards and state the coverage limit.
4. Prioritize concrete defects, regressions, missing requirements and scope changes. Distinguish a demonstrated bug from a design preference. Skip findings that tooling already reports unless they explain a real failure.
5. Use focused read-only checks or safe local reproductions when they resolve a material uncertainty. A second reviewer is optional for broad or high-risk changes, using available tools and permitted models. Small reviews run locally. Start each delegated reviewer with fresh context and a self-contained brief.
6. Report findings by severity with file references, the triggering case, and its consequence. State verification and remaining uncertainty. If there are no findings, say so without implying untested behavior was verified.

For working changes since a fixed point, use `git diff --merge-base <fixed-point>` and inspect untracked files from `git ls-files --others --exclude-standard`. Keep a committed PR review scoped to its PR diff unless working changes are requested.

Completion: the requested change set has been reviewed against the available requirements. Missing tracker setup, a missing spec, or an unavailable delegate does not block the rest of the review.
