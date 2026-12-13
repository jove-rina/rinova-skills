# Test report template

<!-- @if milestones -->
Changes inside a milestone go in that milestone's `test-report.md`, appending rounds; changes outside milestones go in `test/reports/YYYY-MM-DD-topic.md`.
<!-- @else -->
Write to `test/reports/YYYY-MM-DD-topic.md`.
<!-- @end -->

```markdown
# <topic> test report

- Tester: <git config user.name>
- Branch: <git branch --show-current>
<!-- @if milestones -->
- Milestone: <nn-topic> (write "none" if there is none)
<!-- @end -->
- Scope: incremental (list the changed files and affected callers) / full (state who asked for it)

## Round N (YYYY-MM-DD)

- Version under test: <git rev-parse --short HEAD at the time of the run>

| Type | Command / case | Result |
| --- | --- | --- |
<!-- @if test.unit -->
| Unit tests | `{{test.unit_cmd}} ...` | passed N / failed N |
<!-- @end -->
<!-- @if test.e2e -->
| E2E | Case ID | pass / fail / skipped: reason |
<!-- @end -->
<!-- @if !test.any -->
| Manual check | Acceptance item | pass / fail |
<!-- @end -->

### Defects

| Severity | Description | Status |
| --- | --- | --- |

## Verdict

pass / pass with conditions / fail
```

- Scope defaults to incremental; a full run must state who asked for it.
- Append a section per round; never edit earlier rounds.
