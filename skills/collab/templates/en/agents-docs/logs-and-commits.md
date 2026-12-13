# Logs and commits

Below, "doc root" means {{doc.base}}.

## Wrapping up a step

A "step" is defined in AGENTS.md: one user request completed, or one handoff point reached, whichever comes first.

<!-- @if role.develop && (has.checks || (test.self_check && has.unit_cmd) || (!role.test && test.any)) -->
1. **Check**: the Developer <!-- @if has.checks -->runs lint, type check, and build<!-- @end --><!-- @if has.checks && ((test.self_check && has.unit_cmd) || (!role.test && test.any)) --> and <!-- @end --><!-- @if test.self_check && has.unit_cmd -->runs their own unit tests as a self-check<!-- @end --><!-- @if !role.test && test.any -->runs the tests related to the change<!-- @end --><!-- @if role.test && !test.self_check -->, but no tests<!-- @end -->. Documentation-only work needs no checks.
<!-- @end -->
2. **Write the log**: create<!-- @if log.merge --> or append to<!-- @end --> the log; the format is below.
<!-- @if git.commit -->
3. **Commit**: the log goes in the same commit as the work. Commit structural and behavioral changes separately; the log goes with the last commit. Commit messages follow {{git.convention}}.
4. **Ask the user before pushing**; never push without consent.

Logs do not record commit hashes; to find the commits behind a log, run `git log --oneline -- <log file>`.
<!-- @else -->
3. **Do not commit**: leave the changes and the log for the user to commit together, and do not push.
<!-- @end -->

Other rules:

- Work on the current branch (`git branch --show-current`); do not switch or create branches unless the user asks.
- A structural change moves, renames, splits, or merges files without changing behavior; a behavioral change adds a feature, fixes a bug, and so on. The two never share a commit.
<!-- @if role.develop -->
- When the public contract changes, `api-contract.md` goes in the same commit as the code.
<!-- @end -->

## Where logs go

<!-- @if milestones -->
- Work belonging to a milestone: `<doc root>/milestones/<nn-topic>/logs/<role>/`.
- Other work (bug fixes, small tweaks): `<doc root>/logs/<role>/`.
<!-- @else -->
- `<doc root>/logs/<role>/`.
<!-- @end -->

`<role>` is one of {{roles.dirs}}.

## Granularity

<!-- @if log.step -->
**One log per step**: start a new log for every finished step.
<!-- @end -->
<!-- @if log.merge -->
**Merged**: work by the same role on the same topic (same task, same defect, or same feature) goes into one log; append a section after each step.

- Before appending, look in the matching `logs/<role>/` for a log whose file name has the same `<topic>`: append if found, create a new one only if not. Keep using the same `<topic>` for the same topic.
- Start a new log when the topic or the role changes<!-- @if milestones -->, or when crossing into another milestone<!-- @end -->.
- Never edit existing sections; only append.
<!-- @end -->

## File names

<!-- @if log.step -->
`YYYY-MM-DD-HHmm-<author>-<topic>.md`, e.g. `2026-12-08-1430-zhangsan-select-blur-fix.md`. `HHmm` is the 24-hour time the log was started.
<!-- @end -->
<!-- @if log.merge -->
`YYYY-MM-DD-<author>-<topic>.md`, dated the day the log was created, e.g. `2026-12-08-zhangsan-select-blur-fix.md`.
<!-- @end -->

- File names use **only lowercase letters, digits, and `-`**; `<topic>` is English kebab-case.
- `<author>` is `git config user.name`. If it contains non-ASCII characters, spaces, or capitals, use the part of `git config user.email` before `@`, lowercased. If neither is available, ask the user; never make one up. The "Author" field inside the log uses `user.name` verbatim.
- Get dates and times with `TZ={{log.timezone}} date '+%Y-%m-%d %H:%M'`; never guess them.

## Contents

Use the [log template](templates/log.md). Every log includes:

- Role, author, branch (on a detached HEAD, use `git rev-parse --short HEAD`), time<!-- @if has.module -->, module<!-- @end --><!-- @if milestones -->, milestone<!-- @end -->;
- Process, changed files<!-- @if role.develop --> (the downstream role uses them as the incremental scope)<!-- @end --><!-- @if has.checks -->, check results<!-- @end --><!-- @if test.self_check -->, self-check results<!-- @end --><!-- @if !role.test && test.any -->, test results<!-- @end -->;
<!-- @if role.product || role.design -->
- When the PM or Designer step was skipped: "Skipped PM / Designer: reason".
<!-- @end -->

Logs record the process and do not replace formal documents. Never edit someone else's log.
