# Project Discovery

Inspect the repository without changing it.

1. Read `AGENTS.md`, the nearest nested instruction files, and any package or build configuration.
2. Identify the entry points, source directories, tests, documentation, and existing conventions relevant to the request.
3. Inspect enough implementation context to understand behavior and avoid assumptions about interfaces or state.
4. Check whether the worktree already contains unrelated or conflicting changes.
5. Record:
   - Request-relevant files and symbols.
   - Existing behavior and constraints.
   - Project conventions.
   - Test or validation entry points.
   - Known risks or blockers.
6. Return the discovery summary to the project orchestrator without claiming changes were made.

