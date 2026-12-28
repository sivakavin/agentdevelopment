# Testing and Validation

Validate the smallest relevant behavior before broader checks.

1. Identify existing test or runtime entry points before creating new tests.
2. Prefer focused tests that cover the requested behavior and meaningful edge cases.
3. Reuse existing test frameworks and fixtures.
4. Run syntax, build, unit, integration, and browser/runtime checks appropriate to the change.
5. When evidence is limited, distinguish successful checks from unverified behavior.
6. Surface failures explicitly with command, symptom, and probable scope.
7. Do not claim success until the requested outcome has a measurable or observable verification.
8. Return exact commands run, pass/fail status, and remaining gaps to the project orchestrator.

