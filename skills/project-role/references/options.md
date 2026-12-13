# Options

> 中文：[options.zh-CN.md](options.zh-CN.md). Both files say the same thing; keep them in sync.

Use this document to interview the user when installing or changing the config. The answers go into the "Collaboration config" block of the target project's AGENTS.md, which is the single source for generating the rules. The block is written in the document language; see "zh-CN / en values" at the end for how each value is spelled in either language.

## How to interview

1. **Probe first, then ask**: look at what the repository already has (layout, `package.json` / `pyproject.toml` / `go.mod` / `Makefile`, test framework, lint config, commitlint, any existing AGENTS.md and `docs/`, `git config user.name`) and use it to fill in defaults.
2. **Ask only the key items**: confirm each item marked **Ask** one by one; show the probed value for items marked Confirm; take the default for everything else and list it in the draft for the user to review.
3. **Show one draft**: present the whole draft config at once. The user can accept it as is or change individual items. Use a question tool if one is available; otherwise ask in plain text.
4. **Nothing probed and no default** (commands, for example): ask the user. If the user does not know either, write "none" and the corresponding content is dropped. Never make up commands.

## All options

| Key | Option | Values | Default | Interview |
| --- | --- | --- | --- | --- |
| `project.name` | Project name | text | repository directory name | Confirm |
| `project.summary` | One-line summary | text | taken from the README | Confirm |
| `project.stack` | Stack | text | probed from dependency manifests | Confirm |
| `project.coding_rules` | Where existing coding standards live | path list / none | probe `.cursor/rules/`, `CONTRIBUTING.md`, etc. | Confirm |
| `lang.comm` | Language for talking to the user | any language | the language the user is using | Confirm |
| `lang.doc` | Language for documents and logs; also selects the templates | Simplified Chinese / English / other | same as `lang.comm` | **Ask** |
| `lang.filename` | Language of document file names (only when `lang.doc` is Simplified Chinese) | Chinese / English | Chinese | — |
| `roles` | Participating roles | any of PM, Designer, Developer, Tester; at least one | all four | **Ask** |
| `doc.scope` | Doc scope | project / module / both | project | **Ask** |
| `doc.root` | Project doc root | path | `docs/` | — |
| `doc.module_dir` | Module doc directory name | directory name | `__docs__` | Confirm when module or both |
| `doc.module_map` | Module map: kind, directory, has UI | table | drafted from the layout | **Ask** when module or both |
| `milestones` | Use milestones | on / off | on | — |
| `test.kind` | Testing | off / unit / E2E / unit + E2E | "unit" if a test framework is found, otherwise "off" | **Ask** |
| `test.unit_location` | Unit test location and naming | e.g. next to the source `*.test.ts`; `__tests__/` in the module; `tests/` at the root | probed from existing tests | Confirm when unit tests are on |
| `test.unit_cmd` | Incremental unit test command (only tests related to the change) | command / none | inferred from the framework | Confirm when unit tests are on |
| `test.unit_full_cmd` | Full unit test command | command / none | e.g. the `test` script in `package.json` | Confirm when unit tests are on |
| `test.e2e_location` | E2E location and naming | path | probed | Confirm when E2E is on |
| `test.e2e_tool` | E2E tool and target | e.g. Playwright against the dev server | probed | Confirm when E2E is on |
| `test.e2e_cmd` | E2E run command | command / none | probed | Confirm when E2E is on |
| `test.exclude` | Directories without tests | path list / none | none | Confirm when testing is on |
| `check.lint` | Lint command for changed files | command / none | probed | Confirm when there is a Developer |
| `check.type` | Type check command | command / none | probed | Confirm when there is a Developer |
| `check.build` | Build command | command / none | probed | Confirm when there is a Developer |
| `log.granularity` | Log granularity | per step / merged | merged | **Ask** |
| `log.timezone` | Log time zone | time zone name | the machine's time zone | — |
| `git.commit` | Whether the AI commits on its own | auto commit / no commit | auto commit | — |
| `git.convention` | Commit message convention | text | follow commitlint config if present, otherwise Conventional Commits (`<type>: <description>`) | Confirm |
| `comments` | Code comment standard | none / JSDoc / path to a project file | none | — |
| `agents_dir` | Protocol docs directory | path | `docs/agents/` | — |

## Notes on each option

### Language `lang.*`

- Simplified Chinese uses the zh-CN templates and English uses the en templates; both are complete built-in sets.
- Any other language (Japanese, for example) is generated from the en templates and then translated; file names stay in English.
- The conversation language and the document language may differ, for example talking to the user in Chinese while writing documents in English.

### Roles `roles`

- The default chain is **PM → Designer → Developer → Tester**. The selected roles form the chain in this order; unselected steps are skipped.
- Common combinations: all four; Developer + Tester; Developer only.
- With a single role, handoff and boundary rules shrink, but write scopes and logging still apply.

### Doc scope `doc.scope`

| Value | Meaning | Fits |
| --- | --- | --- |
| project | All documents live under `doc.root`; no module doc directories | Small projects, single apps, documentation for the project as a whole |
| module | Documents follow their module, in `<module>/<doc.module_dir>/` | Component libraries, large repos whose modules iterate independently |
| both | Project-wide and cross-module content at the project level; single-module content at the module level | Projects with both global planning and independent modules |

### Testing `test.kind`

- "off": no testing rules appear in the output. With a Tester, the Tester verifies changes manually against the acceptance criteria and writes reports.
- With a Tester: **the Developer writes unit tests but does not run them**; the Tester runs them. The Tester writes and runs E2E tests.
- Without a Tester: the Developer writes and runs unit tests, and also writes and runs E2E tests if enabled.
- Tests run incrementally; the full command is used only when the user explicitly asks.

### Log granularity `log.granularity`

| Value | Meaning |
| --- | --- |
| per step | Start a new log for every finished step |
| merged | Work by the same role on the same topic (same task, defect, or feature) goes into one log, with a section appended per step |

With either granularity, each step's log records the commit hashes of its work, and the log itself is committed separately.

## Non-configurable protocol core

These rules are what the protocol rests on; there is no switch for them:

- Each role writes only within its own scope. If a document owned by someone else has a problem, record it in your own log and hand it over; do not fix it yourself.
- With a Tester, the Developer runs no tests at all; the Developer may run lint, type checks, and builds.
- Testing is incremental only, unless the user explicitly asks for a full run.
- Pushing always requires the user's consent. Work on the current branch; never switch or create branches on your own.
- Structural changes (move, rename, split, merge; no behavior change) and behavioral changes (features, bug fixes) are committed separately.
- With milestones on: root-level documents describe only the current final state and never link to milestones; archived milestones are never edited and are not a current source of truth.
- Every step is logged. When the AI commits on its own, it commits the work first, then writes the log (with commit hashes) and commits it separately; when it does not commit, the log's Commits field says "not committed".
- Folder names are in English; log file names use only lowercase letters, digits, and `-`.

## zh-CN / en values

The config block is written in the document language. When reading a config, both spellings mean the same thing:

| Option | zh-CN | en |
| --- | --- | --- |
| Roles | 产品、设计、开发、测试 | PM, Designer, Developer, Tester |
| Doc scope | 项目级 / 模块级 / 两者 | project / module / both |
| Milestones | 启用 / 不启用 | on / off |
| Testing | 不启用 / 单元测试 / E2E / 单元测试 + E2E | off / unit / E2E / unit + E2E |
| Log granularity | 每步一篇 / 同类合并 | per step / merged |
| Git | 自行提交 / 不提交 | auto commit / no commit |
| Comments | 不约定 / JSDoc / 文件路径 | none / JSDoc / file path |
| File names | 中文 / 英文 | — (always English) |
| Empty value | 无 | none |
