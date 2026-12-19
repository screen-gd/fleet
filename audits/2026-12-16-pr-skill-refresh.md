# Managed skill refresh, December 16, 2026

This publication updates the skills already registered on main and retires setup-pre-commit. Main had 66 managed skills; this branch has 65 after that removal. The separately configured local additions are outside this PR, including the creative workflows in the existing Legion PR and Cinetic's own PR. The source laptop's 78-skill setup and unrelated working files were not changed while preparing publication.

## Source updates

Thirty-six primary source pins advance to reviewed revisions, and the copied file-pr and motion-design sources are refreshed. These changes combine the approved December 10 and December 16 updates that were still uncommitted. The refresh includes Emil documentation links and drawer guidance, working-tree review coverage, mock-drift checks, verified lesson citations, tracker heading fixes, PR verification notes and bounded review work.

The latest upstream checker run for this branch exits 0: 63 selected upstream folders are unchanged at their current heads and two Fleet-authored skills are local-only. No update or missing registered source path remains. The removed hook workflow is excluded from future syncs. No candidate was installed.

## Preserved adaptations

The branch starts from main at fc0c4f1 and includes main's pruned instructions, removed grill-me alias and obsolete TypeScript reference removal. Three overlaps were reconciled: full-send keeps host-neutral merge checks plus the explicit BEHIND/DIRTY gate; pr keeps current forge routing plus verification/model credit; leaving-pr-comments keeps PR-host language plus the harness-reported model name.

Metadata and agents/ client policy files match main for every retained skill. Tier and invocation fields are unchanged; all seven C-tier entries on main remain. Specific checks cover PR templates and attribution, post-push fix comments, older unresolved feedback, Sol review stages, Council budgets and its Gemini customization, provider availability, requested-only browser work, never-merge full-stop behavior and safe rebasing.

## Validation

- PowerShell parsing and whitespace checks pass. This repository has no application build step.
- All 65 registry fingerprints match the exact published files. JSON, skill frontmatter and client metadata parse and retain their policies.
- The actual installer was exercised against an isolated Windows user profile, with only its user-profile lookup redirected for the fixture. Install and subsequent check both pass: `Verified 65 skills at 169 discovery paths on loq.`
- Seeded setup-pre-commit copies disappear from discovery and remain in installer backups. A replaced full-send copy is also backed up, and an unrelated installed library remains untouched. Generated startup files match across clients.
- No creative provider, browser/device workflow or upstream helper was executed. Throwaway validation stays outside the repository. Tests kept: none.
