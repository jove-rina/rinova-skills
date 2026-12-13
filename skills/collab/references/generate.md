# Generation rules

> 中文：[generate.zh-CN.md](generate.zh-CN.md). Both files say the same thing; keep them in sync.

This document explains how the "Collaboration config" becomes the target project's AGENTS.md and protocol docs. The principle is **trim by config**: generate only what the selected roles and options need, and leave no conditionals in the output, so every line the AI reads applies to this project.

Protocol version: **1.1.0**

## 1. Which template set

There are two built-in template sets, `templates/zh-CN/` and `templates/en/`. Their files correspond one to one and their conditional blocks are structured identically; only the wording differs.

| Document language `lang.doc` | Templates | File names |
| --- | --- | --- |
| Simplified Chinese | `zh-CN` | per `lang.filename`: Chinese (default) or English (via the mapping in section 5) |
| English | `en` | English |
| Any other language | `en`, then translate the text into that language | English |

All template paths below are relative to the selected set, written `<locale>/`.

## 2. Outputs

| Output | zh-CN template | en template | Generated when |
| --- | --- | --- | --- |
| `<project root>/AGENTS.md` | `AGENTS.template.md` | `AGENTS.template.md` | always |
| Roles | `agents-docs/角色与分工.md` | `agents-docs/roles.md` | always |
| Doc structure | `agents-docs/文档结构.md` | `agents-docs/doc-structure.md` | always |
| Workflow | `agents-docs/工作流程.md` | `agents-docs/workflow.md` | always |
| Logs and commits | `agents-docs/日志与提交.md` | `agents-docs/logs-and-commits.md` | always |
| Milestones | `agents-docs/里程碑.md` | `agents-docs/milestones.md` | `milestones` |
| Testing | `agents-docs/测试.md` | `agents-docs/testing.md` | `test.any \|\| role.test` |
| Comments | `agents-docs/注释.md` | `agents-docs/comments.md` | `comments.jsdoc` |
| Log template | `agents-docs/templates/日志模板.md` | `agents-docs/templates/log.md` | always |
| README template | `agents-docs/templates/README模板.md` | `agents-docs/templates/readme.md` | always |
| Milestone README template | `agents-docs/templates/里程碑README模板.md` | `agents-docs/templates/milestone-readme.md` | `milestones` |
| Test report template | `agents-docs/templates/测试报告模板.md` | `agents-docs/templates/test-report.md` | `role.test` |

Files under `agents-docs/` are generated into `<agents_dir>/`, keeping their relative paths.

The installer **generates only the files above**. It does not create project documents such as `README.md` or requirements, and it creates no empty directories; each role creates documents as real work needs them.

## 3. Conditional blocks

Templates express conditions as HTML comments. Blocks may nest and may sit inside a single line:

```markdown
<!-- @if role.test && test.unit -->
Kept only when there is a Tester and unit tests are on
<!-- @else -->
Kept otherwise
<!-- @end -->
```

Operators: `!` (not), `&&` (and), `||` (or); parentheses are allowed.

| Condition | True when |
| --- | --- |
| `role.product` / `role.design` / `role.develop` / `role.test` | PM / Designer / Developer / Tester is selected |
| `scope.project` / `scope.module` / `scope.both` | `doc.scope` is exactly project / module / both |
| `has.module` | `doc.scope` is module or both |
| `milestones` | milestones are on |
| `test.unit` / `test.e2e` | unit tests / E2E are on |
| `test.any` | `test.kind` is not "off" |
| `log.step` / `log.merge` | log granularity is per step / merged |
| `git.commit` | the AI commits on its own |
| `comments.jsdoc` / `comments.file` | the comment standard is JSDoc / a project file |
| `filename.en` | generated file names are English (always true for en; true for zh-CN when `lang.filename` is English) |
| `has.coding_rules` | `project.coding_rules` is not "none" |
| `has.exclude` | `test.exclude` is not "none" |
| `has.checks` | at least one of `check.lint`, `check.type`, `check.build` is not "none" |
| `has.unit_cmd` / `has.e2e_cmd` | `test.unit_cmd` / `test.e2e_cmd` is not "none" |

`<!-- # ... -->` comments are notes for the installer; remove them when generating.

Conditional blocks and placeholders inside code fences (` ``` `) are processed too; the directory trees and log templates rely on this.

## 4. Placeholders

`{{key}}` is replaced by the config value; keys are the same as in `options.md`, e.g. `{{doc.root}}`, `{{test.unit_cmd}}`. These derived values depend on the template language:

| Placeholder | zh-CN | en |
| --- | --- | --- |
| `{{version}}` | protocol version | same |
| `{{roles.list}}` | selected roles in chain order joined by 「、」; role names 产品、设计、开发、测试 | joined by `, `; role names PM, Designer, Developer, Tester |
| `{{roles.chain}}` | selected roles joined by ` → `; a single role is just its name | same |
| `{{roles.infer}}` | only the selected roles, joined by 「；」: 写需求 → 产品；出视觉稿 → 设计；改代码、写单测 → 开发；执行测试、写 E2E、出报告 → 测试 | joined by `; `: writing requirements → PM; producing mockups → Designer; changing code or writing unit tests → Developer; running tests, writing E2E or test reports → Tester |
| `{{next.product}}` / `{{next.design}}` / `{{next.develop}}` | the next role in the chain; 「用户」 if there is none | the next role's name prefixed with `the`, e.g. `the Designer`; `the user` if there is none |
| `{{owner.readme}}` | 「开发」 if the Developer is selected, otherwise the first role in the chain | same, with English role names |
| `{{roles.dirs}}` | log directories of the selected roles joined by 「、」, e.g. 「`develop`（开发）、`test`（测试）」 | joined by `, `, e.g. `` `develop` (Developer), `test` (Tester) `` |
| `{{doc.base}}` | project: `` `{{doc.root}}` ``; module: `` `<模块>/{{doc.module_dir}}/` ``; both: 「`{{doc.root}}`（项目层）或 `<模块>/{{doc.module_dir}}/`（模块层）」 | project and module as on the left (with `<module>`); both: `` `{{doc.root}}` (project level) or `<module>/{{doc.module_dir}}/` (module level) `` |
| `{{link.X}}` | relative path from the current file to protocol doc X, with X the zh-CN name; e.g. in AGENTS.md `{{link.日志与提交}}` is `docs/agents/日志与提交.md` | X is the en name; e.g. `{{link.logs-and-commits}}` is `docs/agents/logs-and-commits.md` |

Log directory names are always `product`, `design`, `develop`, `test`, in every language.

Command and path values (`*_cmd`, `check.*`, `test.exclude`, `project.coding_rules`, `doc.root`, `doc.module_dir`, `agents_dir`) are stored raw in the config block, without backticks; the templates add them. Descriptive values (`*_location`, `test.e2e_tool`, `doc.module_map`) may carry their own Markdown.

When a value is "none" (zh-CN: 「无」), drop that item from the rules and protocol docs (the config block still records it, without backticks): if it fills a whole line or table row, delete the line; if it shares a line with other items (like the three commands on the developer checks line), delete only that item.

## 5. File name mapping

Used only with the zh-CN templates when `lang.filename` is English: replace generated file names, and file names mentioned in the text, according to this table. The en templates already use English names.

| Chinese | English |
| --- | --- |
| 需求文档.md | requirements.md |
| 设计规范.md | design-spec.md |
| 接口契约.md | api-contract.md |
| 架构设计.md | architecture.md |
| 测试用例.md | test-cases.md |
| 开发任务.md | tasks.md |
| 决策记录.md | decisions.md |
| 测试报告.md | test-report.md |
| 角色与分工.md | roles.md |
| 文档结构.md | doc-structure.md |
| 工作流程.md | workflow.md |
| 日志与提交.md | logs-and-commits.md |
| 里程碑.md | milestones.md |
| 测试.md | testing.md |
| 注释.md | comments.md |
| 日志模板.md | log.md |
| README模板.md | readme.md |
| 里程碑README模板.md | milestone-readme.md |
| 测试报告模板.md | test-report.md |

Replace longer names first: `README模板.md` is part of `里程碑README模板.md`, so the latter must be replaced first.

The entry document is always `README.md` and folder names are always English. Project document names in the en templates are the right-hand column.

## 6. Language

- `lang.doc` selects the template set (section 1). For any other language, generate from the en templates, then translate the text into that language; keep the structure, rules, code identifiers, file names, and marker comments unchanged.
- `lang.comm` becomes the first instruction in AGENTS.md.
- The config block is written in the document language, and its opening marker records the template language: `<!-- project-role:config BEGIN lang=zh-CN ... -->` or `lang=en`. Upgrades and config changes use it to pick the templates and read values using the zh-CN / en table in `options.md`.

## 7. Steps

1. Read the config (from the interview when installing; from the existing config block when upgrading or changing it).
2. Pick the template set per section 1, then process every template in "Outputs" whose condition holds:
   1. Evaluate conditional blocks, keep the true branches, and remove every `@if` / `@else` / `@end` and `<!-- # -->` comment;
   2. Replace placeholders and drop "none" items;
   3. Map file names per section 5 when needed;
   4. Tidy up: remove sections and tables emptied by trimming (keep sections and tables that are empty by design for users to fill in, such as "Process" in the log template or the "Defects" table in the test report); renumber ordered lists; collapse runs of blank lines;
   5. Translate the text if the document language is "other".
3. The first line of every file generated in `agents_dir` is a generated marker in the document language:
   - zh-CN: `<!-- 由 project-role {{version}} 生成。要改规则，请改 AGENTS.md 的「协作配置」后让 AI 重新生成，不要手改本文件。 -->`
   - en: `<!-- Generated by project-role {{version}}. To change the rules, edit "Collaboration config" in AGENTS.md and ask the AI to regenerate. Do not edit this file by hand. -->`
4. AGENTS.md has three parts in a fixed order:
   1. The `project-role:generated` block: the generated rules;
   2. The `project-role:config` block: the collaboration config;
   3. "Project notes" (zh-CN: 项目补充): maintained by the project; the installer never touches it.

## 8. Self-check

Check each item after generating; fix anything that fails before delivering:

- [ ] No leftover `{{`, `@if`, `@else`, `@end`, or `<!-- #` in the generated files.
- [ ] `AGENTS.md` is at most **8 KB** (`wc -c AGENTS.md`) and each protocol doc at most **12 KB**. If AGENTS.md is too large, move explanations into the protocol docs and keep only hard rules and routing in AGENTS.md.
- [ ] Unselected roles have no responsibilities, write scope, workflow steps, or handoff rows in the output.
- [ ] Disabled options (milestones, unit tests, E2E, comment standard) leave no rules behind.
- [ ] All generated files are in one language (apart from code identifiers), with no wording from the other template set.
- [ ] Relative links in AGENTS.md and the protocol docs all resolve.
- [ ] Commands and paths in the generated text match the config block.
