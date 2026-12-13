# Options

> 中文：[options.zh-CN.md](options.zh-CN.md). Both files say the same thing; keep them in sync.

Use this document to interview the user when installing or changing the config. The answers go into the YAML block under "Collaboration config" in the target project's AGENTS.md, which is the single source for generating the rules. `scripts/collab.py` holds the same keys and defaults and validates every config.

## Presets

Start from a preset, then adjust single options. All presets use `relay: ask`, `log.granularity: merge`, `git.commit: auto`, and `test.dev_self_check: true`.

| Preset | Roles | Milestones | Fits |
| --- | --- | --- | --- |
| `solo` | Developer | off | One person working with an AI; the AI codes, tests if testing is on, and logs |
| `dev-test` | Developer, Tester | off | An AI that writes code and then verifies it as the Tester, or a developer plus QA |
| `team` | PM, Designer, Developer, Tester | on | A real team, or the full chain from requirements to test reports |

## How to interview

1. **Probe first, then ask**: look at what the repository already has (layout, `package.json` / `pyproject.toml` / `go.mod` / `Makefile`, test framework, lint config, commitlint, any existing AGENTS.md and `docs/`, `.claude/` and `.gemini/`, `git config user.name`) and use it to fill in defaults.
2. **Preset and document language first**: they select the defaults and the templates.
3. **Draft**: run `collab.py draft --preset <preset> --lang <lang>` into a temporary file outside the project, and fill in the probed values (edit the file, or pass `--set key=value`).
4. **Show one draft**: present the whole draft at once. Confirm each item marked **Ask** one by one; show the probed value for items marked Confirm; everything else keeps its default, listed for the user to review. Use a question tool if one is available; otherwise ask in plain text.
5. **Nothing probed and no default** (commands, for example): ask the user. If the user does not know either, leave the value empty and the corresponding content is dropped. Never make up commands.

## Config format

```yaml
roles: [develop, test]
test.unit_cmd: pnpm vitest related --run
doc.module_map:
  - packages/ui | component library | yes
check.build:
```

- One flat key per line, `key: value`. Lists are `[a, b]`, or one `- item` per line.
- An empty value means "none"; the related rules are dropped.
- Quote a value with `"..."` when it starts with `` ` ``, `*`, `&`, `!`, `|`, `>`, `'`, `"`, `%`, `@`, or `#`, or contains `: ` or ` #`.
- Chinese spellings are accepted for roles and languages (`产品`, `开发`, `简体中文`, `英文`, ...) and normalized.
- Regeneration rewrites the block from the template with the current values; notes belong under "Project notes".

## All options

| Key | Option | Values | Default | Interview |
| --- | --- | --- | --- | --- |
| `version` | Protocol version | written by collab | current version | — |
| `project.name` | Project name | text | repository directory name | Confirm |
| `project.summary` | One-line summary | text | taken from the README | Confirm |
| `project.stack` | Stack | text | probed from dependency manifests | Confirm |
| `project.coding_rules` | Where existing coding standards live | paths / empty | probe `.cursor/rules/`, `CONTRIBUTING.md`, etc. | Confirm |
| `lang.comm` | Language for talking to the user | any language | the language the user is using | Confirm |
| `lang.doc` | Language for documents and logs; also selects the templates | `zh-CN` / `en` / another language name | same as `lang.comm` | **Ask** |
| `lang.filename` | Language of document file names (only when `lang.doc` is `zh-CN`) | `zh` / `en` | `zh` | Confirm when `zh-CN` |
| `roles` | Participating roles | any of `product`, `design`, `develop`, `test`; at least one | per preset | **Ask** |
| `relay` | When one AI covers several roles: stop at each handoff, or continue in the next role | `ask` / `auto` | `ask` | Confirm when there is more than one role |
| `doc.scope` | Doc scope | `project` / `module` / `both` | `project` | **Ask** |
| `doc.root` | Project doc root | path | `docs/` | — |
| `doc.module_dir` | Module doc directory name | directory name | `__docs__` | Confirm when module or both |
| `doc.module_map` | Module map | lines of `<directory> \| <kind> \| yes/no` (has UI) | drafted from the layout | **Ask** when module or both |
| `milestones` | Use milestones | `true` / `false` | per preset | Confirm |
| `test.kind` | Testing | `none` / `unit` / `e2e` / `unit+e2e` | `unit` if a test framework is found, otherwise `none` | **Ask** |
| `test.dev_self_check` | With a Tester, the Developer may run the unit tests they wrote or changed as a self-check | `true` / `false` | `true` | Confirm when Developer, Tester, and unit tests are all on |
| `test.unit_location` | Unit test location and naming | e.g. next to the source `*.test.ts`; `__tests__/` in the module | probed from existing tests | Confirm when unit tests are on |
| `test.unit_cmd` | Incremental unit test command (only tests related to the change) | command / empty | inferred from the framework | Confirm when unit tests are on |
| `test.unit_full_cmd` | Full unit test command | command / empty | e.g. the `test` script in `package.json` | Confirm when unit tests are on |
| `test.e2e_location` | E2E location and naming | path | probed | Confirm when E2E is on |
| `test.e2e_tool` | E2E tool and target | e.g. Playwright against the dev server | probed | Confirm when E2E is on |
| `test.e2e_cmd` | E2E run command | command / empty | probed | Confirm when E2E is on |
| `test.exclude` | Directories without tests | paths / empty | empty | Confirm when testing is on |
| `check.lint` | Lint command for changed files | command / empty | probed | Confirm when there is a Developer |
| `check.type` | Type check command | command / empty | probed | Confirm when there is a Developer |
| `check.build` | Build command | command / empty | probed | Confirm when there is a Developer |
| `log.granularity` | Log granularity | `step` / `merge` | `merge` | **Ask** |
| `log.timezone` | Log time zone | time zone name | the machine's time zone | — |
| `git.commit` | Whether the AI commits on its own | `auto` / `manual` | `auto` | Confirm |
| `git.convention` | Commit message convention | text | follow commitlint config if present, otherwise Conventional Commits | Confirm |
| `comments` | Code comment standard | `none` / `jsdoc` / path to a project file | `none` | — |
| `agents_dir` | Protocol docs directory | path | `docs/agents/` | — |
| `shims` | Extra entry files that import AGENTS.md | any of `CLAUDE.md`, `GEMINI.md` / empty | empty; suggest the matching one when `.claude/` or `.gemini/` exists | Confirm |
| `vendor` | Directory for a copy of collab inside the project | path, e.g. `.agents/skills/` / empty | empty | Confirm for teams |

## Notes on each option

### Language `lang.*`

- `zh-CN` uses the zh-CN templates and `en` uses the en templates; both are complete built-in sets.
- Any other language (Japanese, for example) is generated from the en templates, translated by the AI, and then re-hashed with `collab.py stamp`; file names stay in English.
- The conversation language and the document language may differ, for example talking to the user in Chinese while writing documents in English.

### Roles `roles` and relay `relay`

- The chain is **PM → Designer → Developer → Tester**. The selected roles form the chain in this order; unselected steps are skipped.
- With a single role, handoff and boundary rules shrink, but write scopes and logging still apply.
- `relay` matters when one AI covers several roles in a session. `ask` (default): after a step in one role, stop and say who it goes to; continue in the next role only once the user agrees. `auto`: continue in the next role right away until the chain is done.

### Doc scope `doc.scope`

| Value | Meaning | Fits |
| --- | --- | --- |
| project | All documents live under `doc.root`; no module doc directories | Small projects, single apps, documentation for the project as a whole |
| module | Documents follow their module, in `<module>/<doc.module_dir>/` | Component libraries, large repos whose modules iterate independently |
| both | Project-wide and cross-module content at the project level; single-module content at the module level | Projects with both global planning and independent modules |

### Testing `test.*`

- `none`: no testing rules appear in the output. With a Tester, the Tester verifies changes manually against the acceptance criteria and writes reports.
- With a Tester, the Tester owns formal test runs, test reports, and re-tests, and writes and runs E2E tests. The Developer writes unit tests:
  - `test.dev_self_check: true` (default): the Developer may run the unit tests they wrote or changed with the incremental command, as a self-check. The results go into the developer log, not the test report.
  - `test.dev_self_check: false`: the Developer runs no tests at all.
- Without a Tester: the Developer writes and runs unit tests, and also writes and runs E2E tests if enabled.
- Tests run incrementally; the full command is used only when the user explicitly asks.

### Steps, logs, and commits

- A **step** is one user request completed, or one handoff point between roles reached, whichever comes first. Each step ends with a log and, with `git.commit: auto`, a commit.
- `log.granularity`:

  | Value | Meaning |
  | --- | --- |
  | step | Start a new log for every finished step |
  | merge | Work by the same role on the same topic (same task, defect, or feature) goes into one log, with a section appended per step; the AI first looks for an existing log with the same topic in the file name |

- `git.commit: auto`: the log goes into the same commit as the step's work, and logs record no commit hashes (`git log -- <log file>` finds them). `manual`: the AI does not commit; the user commits the work and the log together.

### Shims `shims` and vendoring `vendor`

- Some tools read `CLAUDE.md` or `GEMINI.md` instead of AGENTS.md. A shim is a two-line file whose content imports AGENTS.md (`@AGENTS.md`). Shims are created only when the file does not exist; an existing file is never modified, and the AI asks the user to add the import line instead.
- `vendor` copies this skill (without `scripts/verify.py`) to `<vendor>collab/`, so teammates without the skill can still regenerate. Every `generate` refreshes the copy. Clearing `vendor` does not delete an existing copy.

## Non-configurable protocol core

These rules are what the protocol rests on; there is no switch for them:

- Each role writes only within its own scope. If a document owned by someone else has a problem, record it in your own log and hand it over; do not fix it yourself.
- With a Tester, formal test runs, test reports, and re-tests belong to the Tester; the Developer runs at most the self-check that `test.dev_self_check` allows, plus lint, type checks, and builds.
- Testing is incremental only, unless the user explicitly asks for a full run.
- Pushing always requires the user's consent. Work on the current branch; never switch or create branches on your own.
- Structural changes (move, rename, split, merge; no behavior change) and behavioral changes (features, bug fixes) are committed separately.
- With milestones on: root-level documents describe only the current final state and never link to milestones; archived milestones are never edited and are not a current source of truth.
- Every step is logged. When the AI commits on its own, the log goes into the same commit as the work.
- Folder names are in English; log file names use only lowercase letters, digits, and `-`.

## Upgrading from project-role

project-role 1.x wrote the config as a bulleted list in the document language. Map each line to the YAML keys; "无" / "none" becomes an empty value.

| project-role line (zh-CN / en) | collab keys and values |
| --- | --- |
| 协议版本 / Protocol version | `version`: the old version, e.g. `1.1.0` |
| 项目 / Project: name, summary, stack | `project.name`, `project.summary`, `project.stack` |
| 语言 / Language: conversation, documents, file names | `lang.comm`; `lang.doc`: 简体中文 → `zh-CN`, English → `en`, others as named; `lang.filename`: 中文 → `zh`, 英文 → `en` |
| 角色 / Roles | `roles`: 产品 / PM → `product`, 设计 / Designer → `design`, 开发 / Developer → `develop`, 测试 / Tester → `test` |
| 文档范围 / Doc scope, doc root, module doc dir | `doc.scope`: 项目级 / project → `project`, 模块级 / module → `module`, 两者 / both → `both`; `doc.root`; `doc.module_dir` |
| 模块对应表 / Module map | `doc.module_map`: one `<directory> \| <kind> \| yes/no` line per table row |
| 里程碑 / Milestones | `milestones`: 启用 / on → `true`, 不启用 / off → `false` |
| 测试 / Tests | `test.kind`: 不启用 / off → `none`, 单元测试 / unit → `unit`, E2E → `e2e`, 单元测试 + E2E / unit + E2E → `unit+e2e` |
| 单元测试 / Unit tests: location, incremental, full | `test.unit_location`, `test.unit_cmd`, `test.unit_full_cmd` |
| E2E: location, tool, run | `test.e2e_location`, `test.e2e_tool`, `test.e2e_cmd` |
| 不写测试的目录 / Directories without tests | `test.exclude` |
| 开发检查 / Developer checks | `check.lint`, `check.type`, `check.build` |
| 日志 / Logs: granularity, time zone | `log.granularity`: 每步一篇 / per step → `step`, 同类合并 / merged → `merge`; `log.timezone` |
| Git: commit mode, convention | `git.commit`: 自行提交 / auto commit → `auto`, 不提交 / no commit → `manual`; `git.convention` |
| 注释规范 / Comments | `comments`: 不约定 / none → `none`, JSDoc → `jsdoc`, otherwise the path |
| 编码规范 / Coding standards | `project.coding_rules` |
| 协议细则 / Protocol docs | `agents_dir` |

New in 2.0, to confirm with the user: `relay` (default `ask`), `test.dev_self_check` (default `true`), `shims`, `vendor`.

Behavior changes in 2.0 to tell the user about:

- A "step" is defined as one user request or one handoff, whichever comes first.
- The log goes into the same commit as the work; logs no longer record commit hashes, and there are no separate log commits.
- With a Tester and unit tests, the Developer may now self-check their own unit tests unless `test.dev_self_check` is `false`.
- The AI gets the time from `date` instead of estimating it, and looks for an existing log on the same topic before creating one.
- Generated files carry a content hash, so edits by hand are detected instead of being overwritten.
