---
name: project-orchestrator
description: Coordinate every user request through project context discovery, specialist sub-skills, implementation, validation, and consolidated reporting.
---

# Project Orchestrator

Use this skill for every user request. It is the mandatory entry point; do not ask the user to invoke a specialist sub-skill directly.

## Workflow

1. **Understand the intent**
   - Identify the requested outcome, constraints, acceptance criteria, and any ambiguity.
   - Prefer a direct, reasonable assumption when the ambiguity does not materially change the implementation. If an approach would materially change scope or behavior, ask a focused clarifying question before editing.

2. **Read project context**
   - Read `AGENTS.md` and repository instructions before acting.
   - Inspect the relevant source, configuration, tests, and documentation.
   - Read [sub-skills/project-discovery.md](sub-skills/project-discovery.md) before project discovery execution.

3. **Select sub-skills**
   - Read only the sub-skills relevant to the request, but always use project discovery when project context is needed.
   - Read each selected file completely before executing it.
   - Follow all selected instructions and combine their outputs through this orchestrator.

4. **Coordinate execution**
   - Plan a dependency-safe order: discovery and planning first, implementation next, validation after implementation, and documentation/status reporting last.
   - Share a short execution context between sub-skills: goal, constraints, relevant files, decisions, completed work, and unresolved risks.
   - Do not execute specialist instructions from memory if their Markdown file has not been loaded.

5. **Update status**
   - Update project logs or status files only when the repository already uses one or when the user explicitly requests status tracking.
   - Do not create tracking files for a task that does not need them.

6. **Return a consolidated report**
   - Report intent and outcome.
   - Summarize changed files and behavior.
   - Report validation commands and results.
   - State remaining risks, limitations, or follow-up actions.
   - Attribute work to sub-skills as a coordination summary, not as separate final answers.

## Specialist Sub-Skills

### Project discovery
**Path:** [sub-skills/project-discovery.md](sub-skills/project-discovery.md)

Use for repository orientation, reading project instructions, identifying relevant files, understanding the existing architecture, and recording constraints.

### Requirements and planning
**Path:** [sub-skills/requirements-and-planning.md](sub-skills/requirements-and-planning.md)

Use for ambiguous requests, multi-step work, acceptance criteria, implementation sequencing, or tasks requiring scope and risk assessment.

### Python backend
**Path:** [sub-skills/python-backend.md](sub-skills/python-backend.md)

Use for Python logic, HTTP handlers, APIs, module behavior, server configuration, and backend tests.

### Frontend
**Path:** [sub-skills/frontend-html-css-js.md](sub-skills/frontend-html-css-js.md)

Use for HTML, CSS, browser JavaScript, accessibility, visual behavior, and frontend interactions.

### Testing and validation
**Path:** [sub-skills/testing-validation.md](sub-skills/testing-validation.md)

Use after implementation or for test-only requests. It covers the smallest relevant test, build, syntax, runtime, and behavior checks.

### Documentation and status
**Path:** [sub-skills/documentation-and-status.md](sub-skills/documentation-and-status.md)

Use for README or instruction updates, project logs, status summaries, and final reporting.

## Loading and Execution Rule

Before execution, resolve and read each selected path from the `.github/skills/project-orchestrator/` directory. Treat the Markdown content as specialist instructions, not as routing instructions. The orchestrator remains responsible for routing and sequence. If the intent changes during execution, re-run intent understanding, review the new relevant sub-skills, and update the shared execution context before continuing.

