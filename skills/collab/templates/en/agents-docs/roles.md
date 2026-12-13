# Roles

Roles in this project: {{roles.list}}. Chain: {{roles.chain}}.

Below, "doc root" means {{doc.base}}.

## Responsibilities and write scope

Each role writes only within its own scope. Paths are relative to the doc root.

| Role | Responsibilities | Write scope |
| --- | --- | --- |
<!-- @if role.product -->
| PM | Gathers requirements; writes business rules, interaction flows, and acceptance criteria; nothing at the code level | `requirements.md`, `product/`<!-- @if milestones --> (root and milestones)<!-- @end -->, `logs/product/` |
<!-- @end -->
<!-- @if role.design -->
| Designer | Designs the UI and interactions and **must deliver mockups** (SVG, or an HTML demo that opens directly) | `design-spec.md`, `design/`<!-- @if milestones --> (root and milestones)<!-- @end -->, `logs/design/` |
<!-- @end -->
<!-- @if role.develop -->
| Developer | Breaks down tasks and implements features<!-- @if test.unit -->; writes unit tests<!-- @end --><!-- @if !role.test && test.e2e -->; writes E2E tests<!-- @end --><!-- @if role.test && !test.self_check -->; **does not run tests or do test acceptance**<!-- @end --><!-- @if test.self_check -->; may run their own unit tests as a self-check, but does no test acceptance<!-- @end --> | Code, `README.md`, `api-contract.md`, `architecture.md`, `develop/`<!-- @if milestones --> (root and milestones), `milestones/README.md`, milestone `README.md`, `tasks.md`, `decisions.md`<!-- @end --><!-- @if test.unit -->, unit test files<!-- @end --><!-- @if !role.test && test.e2e -->, E2E scripts<!-- @end -->, `logs/develop/` |
<!-- @end -->
<!-- @if role.test -->
| Tester | <!-- @if test.unit -->Runs the unit tests written by the Developer; <!-- @end --><!-- @if test.e2e -->writes and runs E2E tests; <!-- @end --><!-- @if !test.any -->verifies changes manually against the acceptance criteria; <!-- @end -->writes test cases and test reports; logs defects | `test-cases.md`, `test/`<!-- @if milestones --> (root and milestones), milestone `test-report.md`<!-- @end --><!-- @if test.e2e -->, E2E scripts<!-- @end -->, `logs/test/` |
<!-- @end -->

<!-- @if !role.develop -->
The {{owner.readme}} maintains `README.md`<!-- @if milestones --> and `milestones/README.md`<!-- @end -->.
<!-- @end -->
<!-- @if role.develop && role.test && test.unit && !test.self_check -->
The split for unit tests is fixed: **the Developer writes them, the Tester runs them**. The Developer only runs lint, type checks, and builds, never tests.
<!-- @end -->
<!-- @if test.self_check -->
The split for unit tests: **the Developer writes them and may run the ones they wrote or changed as a self-check**, recording the results under "Self-check results" in the developer log. The Tester owns formal runs, reports, and re-tests; test reports count only the Tester's own runs.
<!-- @end -->

## Handoffs

<!-- # One row per pair of adjacent roles in the chain; defects found by the Tester go back to the Developer. -->
| From | To | What is handed over |
| --- | --- | --- |
<!-- @if role.product -->
| PM | {{next.product}} | `requirements.md` (with acceptance criteria) |
<!-- @end -->
<!-- @if role.design -->
| Designer | {{next.design}} | Mockups and `design-spec.md` |
<!-- @end -->
<!-- @if role.develop -->
| Developer | {{next.develop}} | Developer log: changed files<!-- @if has.checks -->, developer check results<!-- @end --><!-- @if test.self_check -->, self-check results<!-- @end --><!-- @if !role.test && test.any -->, test results<!-- @end --> |
<!-- @end -->
<!-- @if role.test && role.develop -->
| Tester | Developer | Defects in the test report; after the Developer fixes them, the Tester re-tests |
<!-- @end -->
<!-- @if role.test && !role.develop -->
| Tester | the user | Test report |
<!-- @end -->

<!-- @if !role.product || !role.design || !role.develop || !role.test -->
## Missing roles

<!-- @if !role.product -->
- **No PM**: requirements come from user instructions or issues; no requirements document is written.<!-- @if role.develop --> The Developer records a requirements summary in <!-- @if milestones -->`tasks.md`<!-- @else -->the developer log<!-- @end -->.<!-- @end -->
<!-- @end -->
<!-- @if !role.design -->
- **No Designer**: there is no mockup step. UI changes follow the existing look and feel; note this in the log.
<!-- @end -->
<!-- @if !role.test && test.any -->
- **No Tester**: the Developer runs the tests related to the change and records the results under "Test results" in the developer log; no test report is produced.
<!-- @end -->
<!-- @if !role.test && !test.any -->
- **No Tester**: delivery is <!-- @if has.checks -->judged by the developer checks (lint, type check, build) and <!-- @end -->accepted by the user.
<!-- @end -->
<!-- @if !role.develop -->
- **No Developer**: this protocol covers document collaboration only; code changes are out of scope.
<!-- @end -->
<!-- @end -->

## General rules

- Everyone writes their own logs. Do not edit other people's logs or documents they own.
- If a document owned by someone else has a problem, record it in your own log (which document, what the problem is, how you suggest fixing it) and hand it to the owner. Do not copy content you need from them into your own documents; wait for them to add it.
- Logs record the process; they do not replace formal documents.
<!-- @if roles.multi -->
- One AI may cover several roles in turn within a session (see "Steps" in AGENTS.md for when to switch), but each piece of work still follows the write scope and log directory of the role it was done under.
<!-- @end -->
