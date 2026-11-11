# Principles

Short essays of engineering advice. Read one when its line matches the task, when a skill links to it, or when Screen names it. Screen's `instructions/AGENTS.md` wins where an essay disagrees with it.

- [boundary-discipline](boundary-discipline.md): Apply when wiring validation, error handling, or framework adapters. Concentrate guards at system boundaries (CLI, config, network, external APIs); trust internal types and keep business logic in pure functions.
- [experience-first](experience-first.md): Apply when product, UX, or feature-scope tradeoffs come up. Choose user delight over implementation convenience; ship fewer polished features over more rough ones.
- [foundational-thinking](foundational-thinking.md): Apply before writing logic: choosing core types and data structures, sequencing scaffold-vs-feature work, asking what concurrent actors share. Get the data structures right so downstream code becomes obvious.
- [guard-the-context-window](guard-the-context-window.md): Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summaries in the main thread, not raw payloads.
- [laziness-protocol](laziness-protocol.md): Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. Bias toward deletion and the smallest change that solves the problem.
- [make-operations-idempotent](make-operations-idempotent.md): Apply when designing commands, lifecycle steps, or processing loops that run amid crashes, restarts, and retries. Converge to the same end state regardless of partial prior runs.
- [migrate-callers-then-delete-legacy-apis](migrate-callers-then-delete-legacy-apis.md): Apply when introducing a new internal API while old callers still exist. Migrate callers and delete the old API in the same wave instead of preserving compatibility layers.
- [never-block-on-the-human](never-block-on-the-human.md): Apply when tempted to ask 'should I do X?' on reversible work.
- [outcome-oriented-execution](outcome-oriented-execution.md): Apply during planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture; don't preserve smooth intermediate states with throwaway compatibility code.
- [prove-it-works](prove-it-works.md): Apply after completing a task, before declaring done. Verify against the real artifact (run the feature, read the actual value, inspect the diff), not a proxy, self-report, or 'it compiles.'
- [redesign-from-first-principles](redesign-from-first-principles.md): Apply when integrating a new requirement into an existing design.
- [separate-before-serializing-shared-state](separate-before-serializing-shared-state.md): Apply when concurrent actors might write to the same file, branch, key, or state object. Eliminate the sharing first; serialize structurally only when one shared writer is a real invariant.
- [sequence-verifiable-units](sequence-verifiable-units.md): Group dependent work into units that can be checked before building on them.
- [type-system-discipline](type-system-discipline.md): Apply when designing types, reviewing a function signature, or writing code in any statically-typed language. Make illegal states unrepresentable, brand semantic primitives, parse external data at boundaries, exhaust variants, derive from authoritative schemas.
