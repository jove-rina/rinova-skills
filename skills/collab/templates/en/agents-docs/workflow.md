# Workflow

Chain: **{{roles.chain}}**. Below, "doc root" means {{doc.base}}.

<!-- @if role.product || role.design -->
## Upstream steps are not gates

Not every task has to go through the whole chain:

<!-- @if role.product -->
- When the requirement is already written in the task, issue, or user instruction, no requirements document is needed; downstream roles can start right away.
<!-- @end -->
<!-- @if role.design -->
- Changes without UI impact (logic fixes, refactors, API changes) skip design<!-- @if has.module -->; logic-only modules never go through design<!-- @end -->.
- For new UI or visible visual changes with a Designer assigned, the Designer delivers mockups first and the Developer implements them.
<!-- @end -->
- Whichever step is skipped, the downstream role writes one line in its log: "Skipped PM / Designer: reason".
<!-- @end -->

<!-- @if role.product -->
## PM

1. Read the doc root `README.md`<!-- @if milestones --> and the current milestone's `README.md`<!-- @end -->, plus the existing `requirements.md`.
2. Write requirements: business rules, interaction flows, acceptance criteria. <!-- @if milestones -->This milestone's requirements go in the milestone's `requirements.md`; <!-- @end -->itemized details go in `product/`.
3. Do not write code-level content (field types, API implementation, etc.).
4. Write the log, finish the step (see "Steps" in AGENTS.md), and hand off to {{next.product}}.
<!-- @end -->

<!-- @if role.design -->
## Designer

1. Read the requirements<!-- @if role.product --> (`requirements.md` and `product/`)<!-- @end --> and the existing `design-spec.md`.
2. **Mockups are mandatory**: SVG, or an HTML demo that opens directly, placed in `design/`.
3. Summarize visual and interaction rules in <!-- @if milestones -->this milestone's <!-- @end -->`design-spec.md`; put details in `design/`.
4. Write the log, finish the step, and hand off to {{next.design}}.
<!-- @end -->

<!-- @if role.develop -->
## Developer

1. Read the doc root `README.md`<!-- @if milestones --> and the current milestone's `README.md`<!-- @end --><!-- @if role.product -->, `requirements.md`<!-- @end --><!-- @if role.design -->, `design-spec.md`<!-- @end -->; look up details in the role folders via each main document's index.
<!-- @if milestones -->
2. Break the work down in the milestone's `tasks.md`: goal, scope, dependencies, order; no code. When a task's design is complex, put the details in this milestone's `develop/`.
<!-- @end -->
3. Implement.<!-- @if has.coding_rules --> Follow `{{project.coding_rules}}`.<!-- @end --><!-- @if comments.jsdoc --> Write comments per [Comments](comments.md).<!-- @end -->
<!-- @if test.unit -->
4. Write or extend unit tests for the changed logic; see [Testing](testing.md) for location and naming.
<!-- @end -->
<!-- @if role.test && !test.self_check -->
5. <!-- @if has.checks -->Run the developer checks only: lint, type check, build (commands in "Collaboration config" in AGENTS.md). <!-- @end -->**Do not run any tests**; testing belongs to the Tester.
<!-- @end -->
<!-- @if test.self_check -->
5. <!-- @if has.checks -->Run the developer checks: lint, type check, build (commands in "Collaboration config" in AGENTS.md). <!-- @end --><!-- @if has.unit_cmd -->Run the unit tests you wrote or changed as a self-check; see [Testing](testing.md)<!-- @else -->Write unit tests but do not run them (no command configured)<!-- @end -->. Formal testing belongs to the Tester.
<!-- @end -->
<!-- @if !role.test && (has.checks || test.any) -->
5. <!-- @if has.checks -->Run the developer checks: lint, type check, build (commands in "Collaboration config" in AGENTS.md). <!-- @end --><!-- @if test.any -->Run the tests related to the change; see [Testing](testing.md).<!-- @end -->
<!-- @end -->
6. If the public contract changes, update `api-contract.md` in the same commit.
7. Write the developer log: changed files<!-- @if has.checks -->, check results<!-- @end --><!-- @if test.self_check -->, self-check results<!-- @end --><!-- @if !role.test && test.any -->, test results<!-- @end -->. Finish the step<!-- @if git.commit --> (log and code in the same commit)<!-- @end --> and hand off to {{next.develop}}.
<!-- @end -->

<!-- @if role.test -->
## Tester

<!-- @if test.any -->
1. Define the incremental scope: the files changed, plus their direct callers (use an impact-analysis tool if available; otherwise search for references).
2. Run tests and record results as described in [Testing](testing.md).
<!-- @else -->
1. This project has no automated tests. Verify the change manually (run it, walk through it) against the acceptance criteria.
<!-- @end -->
3. Add to <!-- @if milestones -->this milestone's <!-- @end -->`test-cases.md`; when there are many cases, group them into files under `test/`.
4. Write a test report using the [test report template](templates/test-report.md): <!-- @if milestones -->changes inside a milestone go in that milestone's `test-report.md`; everything else goes in <!-- @end -->`test/reports/YYYY-MM-DD-topic.md`.
5. Log defects by severity<!-- @if role.develop --> and hand them back to the Developer; after the fix, re-test and append a new round to the report<!-- @end -->.
6. Write the test log and finish the step.
<!-- @end -->

## Parallel work

Tasks that do not conflict can run in parallel. A finished task can move to the next step without waiting for the rest.
