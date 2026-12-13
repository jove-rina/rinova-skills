<!-- # 安装器说明：按 references/generate.zh-CN.md 生成。本文件生成后应不超过 8 KB。 -->
<!-- project-role:generated {{version}} BEGIN：本块由 project-role 生成。要改规则，请改下方「协作配置」后让 AI 重新生成，不要手改本块。 -->
# AGENTS.md

{{project.name}}：{{project.summary}}。技术栈：{{project.stack}}。

与用户沟通使用{{lang.comm}}；文档和日志使用{{lang.doc}}，代码标识保留原文。

## 开工前

1. **确认角色**：本项目的角色是{{roles.list}}<!-- @if !role.product || !role.design || !role.develop || !role.test -->（没列出的角色不参与）<!-- @end -->，链路为 {{roles.chain}}。用户没指明角色时按任务推断：{{roles.infer}}；推断不了就问。
<!-- @if scope.project -->
2. **确认位置**：项目文档都在 `{{doc.root}}`。
<!-- @end -->
<!-- @if scope.module -->
2. **确认位置**：按「协作配置 · 模块对应表」确定模块，文档在 `<模块>/{{doc.module_dir}}/`。
<!-- @end -->
<!-- @if scope.both -->
2. **确认位置**：全局或跨模块的内容写 `{{doc.root}}`；只关乎单个模块的写 `<模块>/{{doc.module_dir}}/`，模块按「协作配置 · 模块对应表」确定。
<!-- @end -->
3. **读现状**：读对应层级的 `README.md`<!-- @if milestones -->、`milestones/README.md` 和当前里程碑的 `README.md`<!-- @end -->；不存在就跳过。
4. **取身份**：执行 `git config user.name` 和 `git branch --show-current`，用于日志和报告。

## 硬约束

- 只写当前角色范围内的文件；别人负责的文档有问题，写进自己的日志转交，不代改。
<!-- @if role.develop && role.test && test.unit -->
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
- 一步工作完成<!-- @if role.develop && has.checks -->、开发检查通过<!-- @end -->后自行 commit；**push 必须先问用户**。
- 结构改动（移动、改名、拆分、合并，不改行为）和行为改动（新功能、缺陷修复）分开提交。
- 每步工作都要记日志并附 commit 哈希：先提交工作内容，再写日志、单独提交。
<!-- @else -->
- 不自行 commit，改动交给用户提交；不 push。
- 每步工作都要记日志；「提交」一栏写「未提交」，用户提交后下次记录时补上哈希。
<!-- @end -->

## 动手前先读

| 当你要…… | 先读 |
| --- | --- |
| 判断写入范围、交接给下一个角色 | [角色与分工]({{link.角色与分工}}) |
| 新建或修改文档 | [文档结构]({{link.文档结构}}) |
| 开始一项任务、决定跳过哪个环节 | [工作流程]({{link.工作流程}}) |
<!-- @if milestones -->
| 开里程碑、收尾、归档 | [里程碑]({{link.里程碑}}) |
<!-- @end -->
<!-- @if test.any || role.test -->
| <!-- @if test.any -->写测试、执行测试<!-- @end --><!-- @if test.any && role.test -->、<!-- @end --><!-- @if role.test -->出测试报告<!-- @end --> | [测试]({{link.测试}}) |
<!-- @end -->
| 提交、写日志 | [日志与提交]({{link.日志与提交}}) |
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
<!-- @if role.develop && role.test -->
- [ ] 开发没有执行测试<!-- @if has.checks -->；开发检查已通过<!-- @end -->。
<!-- @end -->
<!-- @if role.develop -->
- [ ] 对外契约有变化时，`接口契约.md` 在同一次提交里更新。
<!-- @end -->
<!-- @if git.commit -->
- [ ] 工作内容已 commit，没有 push。
- [ ] 日志已写，附 commit 哈希，并单独提交。
<!-- @else -->
- [ ] 日志已写；没有 commit，也没有 push。
<!-- @end -->
<!-- project-role:generated END -->

<!-- project-role:config BEGIN lang=zh-CN：协作配置。修改后让 AI 按 project-role 重新生成上方规则。 -->
## 协作配置

- 协议版本：{{version}}
- 项目：{{project.name}}｜{{project.summary}}｜{{project.stack}}
- 语言：沟通 {{lang.comm}}；文档 {{lang.doc}}；文件名 {{lang.filename}}
- 角色：{{roles.list}}
- 文档范围：{{doc.scope}}；项目文档根 `{{doc.root}}`<!-- @if has.module -->；模块文档目录 `{{doc.module_dir}}`<!-- @end -->
<!-- @if has.module -->
- 模块对应表：

  {{doc.module_map}}
<!-- @end -->
- 里程碑：{{milestones}}
- 测试：{{test.kind}}
<!-- @if test.unit -->
  - 单元测试：{{test.unit_location}}；增量 `{{test.unit_cmd}}`；全量 `{{test.unit_full_cmd}}`（仅在明确要求时）
<!-- @end -->
<!-- @if test.e2e -->
  - E2E：{{test.e2e_location}}；{{test.e2e_tool}}；执行 `{{test.e2e_cmd}}`
<!-- @end -->
<!-- @if test.any -->
  - 不写测试的目录：`{{test.exclude}}`
<!-- @end -->
<!-- @if role.develop -->
- 开发检查：lint `{{check.lint}}`；类型检查 `{{check.type}}`；构建 `{{check.build}}`
<!-- @end -->
- 日志：{{log.granularity}}；时区 {{log.timezone}}
- Git：{{git.commit}}；push 先问用户；提交规范 {{git.convention}}
- 注释规范：{{comments}}
- 编码规范：{{project.coding_rules}}
- 协议细则：`{{agents_dir}}`
<!-- project-role:config END -->

## 项目补充

<!-- 本节由项目自己维护，project-role 安装器不会改动。 -->
