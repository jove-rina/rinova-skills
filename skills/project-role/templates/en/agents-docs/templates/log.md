# Log template

<!-- @if log.step -->
One log per step. File name `YYYY-MM-DD-HHmm-<author>-<topic>.md`.

```markdown
# <topic>

- Role: <role>
- Author: <git config user.name>
- Branch: <git branch --show-current>
- Time: YYYY-MM-DD HH:mm
<!-- @if has.module -->
- Module: `<module path>`
<!-- @end -->
<!-- @if milestones -->
- Milestone: <nn-topic> (write "none" if there is none)
<!-- @end -->
- Related: <issue / task number; delete this line if none>
- Commits: <short commit hashes, comma-separated>

## Process

## Changed files

<!-- @if has.checks -->

## Check results
<!-- @end -->
<!-- @if !role.test && test.any -->

## Test results
<!-- @end -->
```
<!-- @end -->
<!-- @if log.merge -->
Merged. File name `YYYY-MM-DD-<author>-<topic>.md`. Write the header once, append a section per step, and never edit earlier sections.

```markdown
# <topic>

- Role: <role>
- Author: <git config user.name>
<!-- @if has.module -->
- Module: `<module path>`
<!-- @end -->
<!-- @if milestones -->
- Milestone: <nn-topic> (write "none" if there is none)
<!-- @end -->
- Related: <issue / task number; delete this line if none>

## YYYY-MM-DD HH:mm <step summary>

- Branch: <git branch --show-current>
- Commits: <short commit hashes, comma-separated>

### Process

### Changed files

<!-- @if has.checks -->

### Check results
<!-- @end -->
<!-- @if !role.test && test.any -->

### Test results
<!-- @end -->
```
<!-- @end -->

- "Commits" lists the hashes of the step's work; the log itself is committed afterwards and its own hash is not recorded.
<!-- @if role.develop -->
- "Changed files" lists the files changed in the step; the downstream role uses it as the incremental scope.
<!-- @end -->
<!-- @if role.product || role.design -->
- When the PM or Designer step was skipped, add a header line: `- Skipped: Designer (reason)`.
<!-- @end -->
