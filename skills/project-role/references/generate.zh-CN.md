# 生成规则

> English: [generate.md](generate.md)。两份内容等价，修改时同步。

本文说明怎样把「协作配置」变成目标项目里的 AGENTS.md 和协议细则。原则是**按配置裁剪**：只生成选中的角色和选项对应的内容，生成结果里不保留任何条件判断，AI 读到的每一条都对本项目生效。

协议版本：**1.1.0**

## 一、选用哪套模板

内置两套模板，文件一一对应，条件块结构完全一致，只有文字不同：`templates/zh-CN/` 和 `templates/en/`。

| 文档语言 `lang.doc` | 模板 | 文件名 |
| --- | --- | --- |
| 简体中文 | `zh-CN` | 按 `lang.filename`：中文（默认），或英文（用第五节映射表） |
| English | `en` | 英文 |
| 其他语言 | `en`，生成后把正文翻译成该语言 | 英文 |

下文所有模板路径都相对于选用的模板目录，记为 `<locale>/`。

## 二、产物清单

| 产物 | zh-CN 模板 | en 模板 | 生成条件 |
| --- | --- | --- | --- |
| `<项目根>/AGENTS.md` | `AGENTS.template.md` | `AGENTS.template.md` | 总是 |
| 角色与分工 | `agents-docs/角色与分工.md` | `agents-docs/roles.md` | 总是 |
| 文档结构 | `agents-docs/文档结构.md` | `agents-docs/doc-structure.md` | 总是 |
| 工作流程 | `agents-docs/工作流程.md` | `agents-docs/workflow.md` | 总是 |
| 日志与提交 | `agents-docs/日志与提交.md` | `agents-docs/logs-and-commits.md` | 总是 |
| 里程碑 | `agents-docs/里程碑.md` | `agents-docs/milestones.md` | `milestones` |
| 测试 | `agents-docs/测试.md` | `agents-docs/testing.md` | `test.any \|\| role.test` |
| 注释 | `agents-docs/注释.md` | `agents-docs/comments.md` | `comments.jsdoc` |
| 日志模板 | `agents-docs/templates/日志模板.md` | `agents-docs/templates/log.md` | 总是 |
| README 模板 | `agents-docs/templates/README模板.md` | `agents-docs/templates/readme.md` | 总是 |
| 里程碑 README 模板 | `agents-docs/templates/里程碑README模板.md` | `agents-docs/templates/milestone-readme.md` | `milestones` |
| 测试报告模板 | `agents-docs/templates/测试报告模板.md` | `agents-docs/templates/test-report.md` | `role.test` |

`agents-docs/` 下的文件生成到 `<agents_dir>/`，保持相对路径不变。

安装器**只生成上表的文件**，不替项目创建 `README.md`、需求文档等项目文档，也不建空目录。这些文档由各角色在实际工作中按需创建。

## 三、条件块

模板用 HTML 注释写条件，可以嵌套，也可以写在一行之内：

```markdown
<!-- @if role.test && test.unit -->
只在有测试角色且启用单元测试时保留的内容
<!-- @else -->
否则保留的内容
<!-- @end -->
```

运算符：`!`（非）、`&&`（且）、`||`（或），可以加括号。

| 条件 | 为真的情况 |
| --- | --- |
| `role.product` / `role.design` / `role.develop` / `role.test` | 选中了产品 / 设计 / 开发 / 测试 |
| `scope.project` / `scope.module` / `scope.both` | `doc.scope` 恰好是项目级 / 模块级 / 两者 |
| `has.module` | `doc.scope` 是模块级或两者 |
| `milestones` | 启用里程碑 |
| `test.unit` / `test.e2e` | 启用了单元测试 / E2E |
| `test.any` | `test.kind` 不是「不启用」 |
| `log.step` / `log.merge` | 日志粒度是每步一篇 / 同类合并 |
| `git.commit` | AI 自行提交 |
| `comments.jsdoc` / `comments.file` | 注释规范是 JSDoc / 指向项目文件 |
| `filename.en` | 生成的文件名用英文（en 模板总为真；zh-CN 模板在 `lang.filename` 为英文时为真） |
| `has.coding_rules` | `project.coding_rules` 不是「无」 |
| `has.exclude` | `test.exclude` 不是「无」 |
| `has.checks` | `check.lint`、`check.type`、`check.build` 中至少一个不是「无」 |
| `has.unit_cmd` / `has.e2e_cmd` | `test.unit_cmd` / `test.e2e_cmd` 不是「无」 |

`<!-- # ... -->` 是写给安装器看的说明，生成时删除。

条件块和占位符在代码块（` ``` ` 围起来的部分）里同样要处理，模板里的目录树、日志模板都依赖这一点。

## 四、占位符

`{{键}}` 替换为配置值，键名同 `options.zh-CN.md`，例如 `{{doc.root}}`、`{{test.unit_cmd}}`。另有以下派生值，取值随模板语言变化：

| 占位符 | zh-CN | en |
| --- | --- | --- |
| `{{version}}` | 协议版本 | 同左 |
| `{{roles.list}}` | 选中的角色按链路顺序用「、」连接，角色名：产品、设计、开发、测试 | 用 `, ` 连接，角色名：PM、Designer、Developer、Tester |
| `{{roles.chain}}` | 选中的角色用 ` → ` 连接；只有一个时就是它本身 | 同左 |
| `{{roles.infer}}` | 只列选中的角色，用「；」连接：写需求 → 产品；出视觉稿 → 设计；改代码、写单测 → 开发；执行测试、写 E2E、出报告 → 测试 | 用 `; ` 连接：writing requirements → PM; producing mockups → Designer; changing code or writing unit tests → Developer; running tests, writing E2E or test reports → Tester |
| `{{next.product}}` / `{{next.design}}` / `{{next.develop}}` | 链路中该角色的下一位；没有下一位时为「用户」 | 下一位角色名前加 `the`，例如 `the Designer`；没有下一位时为 `the user` |
| `{{owner.readme}}` | 选了开发时为「开发」，否则为链路中的第一个角色 | 同左（用英文角色名） |
| `{{roles.dirs}}` | 选中角色的日志目录，用「、」连接，例如「`develop`（开发）、`test`（测试）」 | 用 `, ` 连接，例如 `` `develop` (Developer), `test` (Tester) `` |
| `{{doc.base}}` | 项目级：`` `{{doc.root}}` ``；模块级：`` `<模块>/{{doc.module_dir}}/` ``；两者：「`{{doc.root}}`（项目层）或 `<模块>/{{doc.module_dir}}/`（模块层）」 | 项目级、模块级同左（`<模块>` 写作 `<module>`）；两者：`` `{{doc.root}}` (project level) or `<module>/{{doc.module_dir}}/` (module level) `` |
| `{{link.X}}` | 从当前文件指向细则 X 的相对路径，X 用 zh-CN 细则名，例如 AGENTS.md 中的 `{{link.日志与提交}}` 是 `docs/agents/日志与提交.md` | X 用 en 细则名，例如 `{{link.logs-and-commits}}` 是 `docs/agents/logs-and-commits.md` |

日志目录名固定为 `product`、`design`、`develop`、`test`，不随语言变化。

命令和路径类配置值（`*_cmd`、`check.*`、`test.exclude`、`project.coding_rules`、`doc.root`、`doc.module_dir`、`agents_dir`）在配置块里存原文，不带反引号，反引号由模板加；描述类配置值（`*_location`、`test.e2e_tool`、`doc.module_map`）可以自带 Markdown 格式。

配置值是「无」（en 为 `none`）时，在规则正文和细则里删除这一项（协作配置块里照写，不加反引号）：独占一行或一个表格行的，整行删除；和其他项写在同一行的（例如「开发检查」一行里的三条命令），只删这一项，其余保留。

## 五、文件名映射

只在 zh-CN 模板、`lang.filename` 为英文时使用：生成的文件名、以及正文中出现的文件名都按下表替换。en 模板本身就是英文文件名，不需要映射。

| 中文名 | 英文名 |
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

替换时先替换较长的名字：`README模板.md` 是 `里程碑README模板.md` 的一部分，要先替换后者。

入口文档始终叫 `README.md`，文件夹名始终用英文。en 模板里的项目文档名就是右列。

## 六、语言

- `lang.doc` 决定模板（见第一节）。选「其他语言」时，用 en 模板生成后，把正文翻译成该语言；结构、规则、代码标识、文件名、标记注释保持不变。
- `lang.comm` 写进 AGENTS.md 的第一条要求。
- 协作配置块用文档语言书写，开始标记写明模板语言：`<!-- project-role:config BEGIN lang=zh-CN ... -->` 或 `lang=en`。升级和改配置时据此选模板，并按 `options.zh-CN.md` 的中英对照读取配置值。

## 七、生成步骤

1. 读取配置（安装时来自访谈，升级或改配置时来自现有 AGENTS.md 的协作配置块）。
2. 按第一节选定模板，按「产物清单」逐个处理满足条件的模板：
   1. 求值条件块，保留为真的分支，删除所有 `@if` / `@else` / `@end` 和 `<!-- # -->` 注释；
   2. 替换占位符，删除值为「无」的项；
   3. 需要时按第五节替换文件名；
   4. 整理格式：删除因裁剪而变空的小节和表格（模板里本来就是空的、留给使用者填写的小节和表格保留，例如日志模板的「过程」、测试报告的「缺陷」表）；有序列表重新编号；连续空行压成一行；
   5. 文档语言是「其他语言」时翻译正文。
3. `agents_dir` 下每个生成文件的第一行写生成标记，用文档语言：
   - zh-CN：`<!-- 由 project-role {{version}} 生成。要改规则，请改 AGENTS.md 的「协作配置」后让 AI 重新生成，不要手改本文件。 -->`
   - en：`<!-- Generated by project-role {{version}}. To change the rules, edit "Collaboration config" in AGENTS.md and ask the AI to regenerate. Do not edit this file by hand. -->`
4. AGENTS.md 由三段组成，顺序固定：
   1. `project-role:generated` 标记块：生成的规则正文；
   2. `project-role:config` 标记块：协作配置；
   3. 「项目补充」（en：Project notes）：项目自己维护，安装器永远不改。

## 八、自检

生成后逐条检查，不通过就修正后再交付：

- [ ] 生成文件中没有残留的 `{{`、`@if`、`@else`、`@end`、`<!-- #`。
- [ ] `AGENTS.md` 不超过 **8 KB**（`wc -c AGENTS.md`），每份细则不超过 **12 KB**。AGENTS.md 超出时，把说明性内容移进细则，AGENTS.md 只留硬约束和路由。
- [ ] 没选的角色在生成结果中没有职责、写入范围、流程步骤或交接行。
- [ ] 没启用的选项（里程碑、单元测试、E2E、注释规范）没有对应规则残留。
- [ ] 全部生成文件使用同一种语言（代码标识除外），没有混入另一套模板的文字。
- [ ] AGENTS.md 和细则里的相对链接都能打开。
- [ ] 生成内容中的命令、路径与协作配置块一致。
