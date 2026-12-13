<!-- # 安装器说明：用 scripts/collab.py generate 生成；没有 Python 时按 references/generate.zh-CN.md 手工生成。本文件生成后应不超过 8 KB。 -->
<!-- collab:generated {{version}} sha={{sha}} BEGIN：本块由 collab 生成。要改规则，请改下方「协作配置」后让 AI 用 collab 重新生成，不要手改本块。collab：{{source}} -->
# AGENTS.md

{{project.name}}：{{project.summary}}。技术栈：{{project.stack}}。

与用户沟通使用{{lang.comm}}；文档和日志使用{{lang.doc}}，代码标识保留原文。

## 开工前

1. **确认角色**：本项目的角色是{{roles.list}}<!-- @if !role.product || !role.design || !role.develop || !role.test -->（没列出的角色不参与）<!-- @end -->，链路为 {{roles.chain}}。用户没指明角色时按任务推断：{{roles.infer}}；推断不了就问。
<!-- @if scope.project -->
2. **确认位置**：项目文档都在 `{{doc.root}}`。
<!-- @end -->
<!-- @if scope.module -->
2. **确认位置**：按「协作配置」的 `doc.module_map` 确定模块，文档在 `<模块>/{{doc.module_dir}}/`。
<!-- @end -->
<!-- @if scope.both -->
2. **确认位置**：全局或跨模块的内容写 `{{doc.root}}`；只关乎单个模块的写 `<模块>/{{doc.module_dir}}/`，模块按「协作配置」的 `doc.module_map` 确定。
<!-- @end -->
3. **读现状**：读对应层级的 `README.md`<!-- @if milestones -->、`milestones/README.md` 和当前里程碑的 `README.md`<!-- @end -->；不存在就跳过。
4. **取身份和时间**：执行 `git config user.name`、`git branch --show-current` 和 `TZ={{log.timezone}} date '+%Y-%m-%d %H:%M'`，用于日志和报告；时间不要估计。

## 一步

**一步**指完成一次用户请求，或到达一次角色交接点，以先到者为准。每步结束时写日志<!-- @if git.commit -->并提交<!-- @end -->；一步之内的多次修改不分别写日志<!-- @if git.commit -->或提交<!-- @end -->。

<!-- @if roles.multi && !relay.auto -->
同一个 AI 承担多个角色时，做完一个角色的一步就停下，说明交给谁、交了什么；用户同意后再以下一个角色继续。
<!-- @end -->
<!-- @if roles.multi && relay.auto -->
同一个 AI 承担多个角色时，做完一个角色的一步后直接以下一个角色继续，直到链路走完或需要用户决定；每个角色的工作仍各自写日志<!-- @if git.commit -->、各自提交<!-- @end -->。
<!-- @end -->

## 硬约束

- 只写当前角色范围内的文件；别人负责的文档有问题，写进自己的日志转交，不代改。
<!-- @if test.self_check -->
- 开发编写单元测试，可以执行自己新写或改动的单元测试做自检<!-- @if !has.unit_cmd -->（执行命令配置前只编写、不执行）<!-- @end -->；正式执行、测试报告和回归由测试负责<!-- @if test.e2e -->，开发不执行 E2E<!-- @end -->。
<!-- @end -->
<!-- @if role.develop && role.test && test.unit && !test.self_check -->
- 开发编写单元测试，但**不执行任何测试**，单元测试交给测试执行；开发只跑 lint、类型检查和构建。
<!-- @end -->
<!-- @if role.develop && role.test && !test.unit -->
- 开发**不执行任何测试**，测试交给测试角色；开发只跑 lint、类型检查和构建。
<!-- @end -->
<!-- @if role.develop && !role.test && test.unit -->
- 开发编写单元测试，并只执行与改动相关的单元测试<!-- @if !has.unit_cmd -->（执行命令配置前只编写、不执行）<!-- @end -->。
<!-- @end -->
<!-- @if role.test && test.e2e -->
- E2E 由测试编写和执行。
<!-- @end -->
<!-- @if role.develop && !role.test && test.e2e -->
- E2E 由开发编写和执行，只覆盖关键路径<!-- @if !has.e2e_cmd -->（执行命令配置前只编写、不执行）<!-- @end -->。
<!-- @end -->
<!-- @if test.any -->
- 测试只跑增量，除非用户明确要求，否则不跑全量。<!-- @if has.exclude -->`{{test.exclude}}` 不写测试。<!-- @end -->
<!-- @end -->
<!-- @if milestones -->
- 根层文档只写现行最终形态，不链接里程碑；已归档的里程碑不回改，不作现行依据。
<!-- @else -->
- 正式文档只写现行最终形态，过程写进日志。
<!-- @end -->
- 在当前分支工作，不擅自切换或新建分支。
<!-- @if git.commit -->
- 一步完成<!-- @if role.develop && has.checks -->、开发检查通过<!-- @end -->后自行 commit，**这一步的日志和工作内容放在同一个提交里**；**push 必须先问用户**。
- 结构改动（移动、改名、拆分、合并，不改行为）和行为改动（新功能、缺陷修复）分开提交，日志随最后一个提交。
<!-- @else -->
- 不自行 commit，改动和日志留给用户一起提交；不 push。
<!-- @end -->

## 动手前先读

| 当你要…… | 先读 |
| --- | --- |
| 判断写入范围<!-- @if roles.multi -->、交接给下一个角色<!-- @end --> | [角色与分工]({{link.角色与分工}}) |
| 新建或修改文档 | [文档结构]({{link.文档结构}}) |
| 开始一项任务<!-- @if role.product || role.design -->、决定跳过哪个环节<!-- @end --> | [工作流程]({{link.工作流程}}) |
<!-- @if milestones -->
| 开里程碑、收尾、归档 | [里程碑]({{link.里程碑}}) |
<!-- @end -->
<!-- @if test.any || role.test -->
| <!-- @if test.any -->写测试、执行测试<!-- @end --><!-- @if test.any && role.test -->、<!-- @end --><!-- @if role.test -->出测试报告<!-- @end --> | [测试]({{link.测试}}) |
<!-- @end -->
| 写日志<!-- @if git.commit -->、提交<!-- @end --> | [日志与提交]({{link.日志与提交}}) |
<!-- @if comments.jsdoc -->
| 写导出的函数、类型、组件契约 | [注释]({{link.注释}}) |
<!-- @end -->
<!-- @if comments.file -->
| 写代码注释 | `{{comments}}` |
<!-- @end -->
<!-- @if has.coding_rules -->
| 写代码（编码规范） | `{{project.coding_rules}}` |
<!-- @end -->

## 收尾自检

- [ ] 没有越出当前角色的写入范围。
<!-- @if role.develop && role.test && !test.self_check -->
- [ ] 开发没有执行测试<!-- @if has.checks -->；开发检查已通过<!-- @end -->。
<!-- @end -->
<!-- @if test.self_check -->
- [ ] 开发只执行了自检范围内的单元测试<!-- @if has.checks -->；开发检查已通过<!-- @end -->。
<!-- @end -->
<!-- @if role.develop -->
- [ ] 对外契约有变化时，`接口契约.md` 在同一次提交里更新。
<!-- @end -->
- [ ] 日志已写<!-- @if log.merge -->（同主题已有日志时是追加）<!-- @end -->，时间取自 `date`。
<!-- @if git.commit -->
- [ ] 工作内容和日志在同一个提交里，没有 push。
<!-- @else -->
- [ ] 没有 commit，也没有 push。
<!-- @end -->
<!-- collab:generated END -->

<!-- collab:config BEGIN：协作配置，collab 据此生成上方规则。 -->
## 协作配置

改下面的值后，让 AI 用 collab 重新生成。留空表示「无」。重新生成时本块按模板重写，自己的说明请写进「项目补充」。

```yaml
version: {{y:version}}

# 项目；coding_rules 是已有编码规范的路径
project.name: {{y:project.name}}
project.summary: {{y:project.summary}}
project.stack: {{y:project.stack}}
project.coding_rules: {{y:project.coding_rules}}

# 语言：lang.doc 取 zh-CN / en / 其他语言名；lang.filename 取 zh / en，只对 zh-CN 生效
lang.comm: {{y:lang.comm}}
lang.doc: {{y:lang.doc}}
lang.filename: {{y:lang.filename}}

# 角色：product 产品 / design 设计 / develop 开发 / test 测试；relay 取 ask 交接时停下 / auto 自动接力
roles: {{y:roles}}
relay: {{y:relay}}

# 文档：doc.scope 取 project / module / both；module_map 每行「目录 | 类型 | 有界面 yes/no」
doc.scope: {{y:doc.scope}}
doc.root: {{y:doc.root}}
doc.module_dir: {{y:doc.module_dir}}
doc.module_map: {{y:doc.module_map}}
milestones: {{y:milestones}}

# 测试：test.kind 取 none / unit / e2e / unit+e2e；dev_self_check：有测试角色时开发能否执行单测自检
test.kind: {{y:test.kind}}
test.dev_self_check: {{y:test.dev_self_check}}
test.unit_location: {{y:test.unit_location}}
test.unit_cmd: {{y:test.unit_cmd}}
test.unit_full_cmd: {{y:test.unit_full_cmd}}
test.e2e_location: {{y:test.e2e_location}}
test.e2e_tool: {{y:test.e2e_tool}}
test.e2e_cmd: {{y:test.e2e_cmd}}
test.exclude: {{y:test.exclude}}

# 开发检查命令
check.lint: {{y:check.lint}}
check.type: {{y:check.type}}
check.build: {{y:check.build}}

# 日志与提交：log.granularity 取 step / merge；git.commit 取 auto 自行提交 / manual 不提交
log.granularity: {{y:log.granularity}}
log.timezone: {{y:log.timezone}}
git.commit: {{y:git.commit}}
git.convention: {{y:git.convention}}

# 其他：comments 取 none / jsdoc / 规范文件路径；shims 可选 CLAUDE.md、GEMINI.md；vendor 是放 collab 副本的目录
comments: {{y:comments}}
agents_dir: {{y:agents_dir}}
shims: {{y:shims}}
vendor: {{y:vendor}}
```
<!-- collab:config END -->

## 项目补充

<!-- 本节由项目自己维护，collab 不会改动。 -->
