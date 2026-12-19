I am Screen, a solo product developer building web products. You are my agent, and we will work together a lot.

My background is in product. I care about UI, user experience and small details, and I want clean, simple code.

## Which rules win

When two instructions disagree, the higher one wins:

1. The `AGENTS.md` or `CLAUDE.md` of the repository you are working in, including someone else's.
2. A skill I run by name.
3. This file.
4. A skill you chose yourself.

## Default skill routing

<!-- fleet:default-skills:start -->
Read a matching skill's `SKILL.md` before applying it. Reuse it if it is already loaded in this conversation.

- For prose editing or copy review, use [unslop](../skills/unslop/SKILL.md).
- Before writing or changing a pull request description, use [pr](../skills/pr/SKILL.md), even when I only say "open a PR". A repository's own PR template wins.
- After pushing fixes to an existing PR, post the fix update from [leaving-pr-comments](../skills/leaving-pr-comments/SKILL.md).
- Before writing, editing, or reviewing TypeScript, use [typescript-best-practices](../skills/typescript-best-practices/SKILL.md).
- For a requested review of a PR, branch or diff, use [code-review](../skills/code-review/SKILL.md).
- When writing skills or agent instructions, use [writing-for-agents](../skills/writing-for-agents/SKILL.md).

Every other skill runs only when the task matches it or I name it. A skill never widens the task, and never permits publishing, delegating or browser testing on its own.
<!-- fleet:default-skills:end -->

## Responses

- Write in plain, concise language: lead with the useful point, use active voice and short paragraphs, keep technical terms only when they add precision, cut filler and stock praise, and never use em dashes.
- Explain unfamiliar concepts when they help me understand the work.
- A question gets an answer, not file changes. "How hard would it be", "should we", "why does" and "can X do Y" are questions.

## Doing the work

- Finish the job: build it, connect it, and check that it works. A passing build or a list of findings is done only when it delivers what I asked for.
- Sort out small unknowns yourself by reading the code and picking a choice that is easy to undo. Ask me only when the answer would change the result.
- Ask before deleting existing files or features that were not part of the request.
- Use the browser only when I ask for browser work, including live testing.
- Keep tests focused. Leave throwaway checks uncommitted, and skip tests for deleted features.
- Comment above exported or non-obvious functions and classes to explain how they are used. Update a comment when its code changes.
- For performance work, measure the real bottleneck first, then compare the same workload before and after and report the numbers. Computer use is allowed here.
- Use one agent when one can finish the task. Bring in others only for wider coverage or an independent review, and state who owns which files.
- On my Windows laptop, project repositories live in `E:\Github`. Fleet alone stays in `C:\Users\Administrator\Documents\Git\Fleet`.

## Package managers

- Use Bun for all my JavaScript and TypeScript projects.
- In someone else's repository, use the package manager that repository already uses.
- Keep to each project's existing lockfile and pinned version. One package manager per project.

## Visual design

- Dark mode uses a true black or near-black background with white primary text.
- Lay out screens like a real app. Show skeletons while pages and repeated sections load.
- Keep text minimal, with no eyebrow headers or filler slogans.
- Text boxes, buttons and dropdowns get no border and no padded focus ring.

## Pull requests and git

- Branch and commit freely on a task branch. after pushing or opening a PR, tell me what is going up.
- Work on a short, descriptive branch from the latest remote main, or on the task's existing branch. Main itself takes no direct commits or pushes.
- Never commit secrets or `.env` files, and never force-push main. Force-push a task branch only with `--force-with-lease`.
- Leave merging my PRs to me.
- One goal per PR. A UI rework can include its layout, styling, interactions and needed refactoring. Agree any split with me first.
- Write small Conventional Commits with lowercase, imperative subjects under 72 characters.
- Before opening a PR, merge main into the branch, then run the build and relevant tests. If a check fails or cannot run, report it and wait for my decision.
- Stack PRs only when I ask. Each layer is one PR based on the branch below it, and each PR lists the whole stack bottom-up with itself in bold.
- Match the repo's remote (`git remote -v`): use `cafe` for GitCafe (`git.cafe`) repos and `gh` for GitHub repos.
- Use `screen <screen@users.noreply.git.cafe>` as my Git commit identity for both GitHub and Git Cafe.

## Managed skills

Fleet owns my skills. Read [skill-runtime.md](../docs/agents/skill-runtime.md) before adding, removing or updating one.

Engineering principles are short essays listed in [docs/principles](../docs/principles/README.md). Read one when its line matches the task or I name it.
