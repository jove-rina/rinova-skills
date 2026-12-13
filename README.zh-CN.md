# rinova-skills

> English: [README.md](README.md)

一组 Agent Skill。每个 skill 是 `skills/` 下的一个独立目录，入口是 `SKILL.md`。

## Skill 列表

| Skill | 用途 |
| --- | --- |
| [collab](skills/collab/) | 为项目安装「角色 × 文档 × 里程碑」通用协作协议：访谈确定角色（产品 / 设计 / 开发 / 测试）、文档范围、测试、日志和语言，再由自带脚本生成裁剪过的 `AGENTS.md` 和协议细则，任何 AI 都能照着执行。适合一个人让 AI 按角色推进（预设 `solo`、`dev-test`），也适合小团队（预设 `team`）。内置中英文两套模板。 |

## 安装

把 skill 目录复制（或软链接）到你的 AI 工具会读取的 skills 目录，例如：

```bash
# 所有项目可用
cp -R skills/collab ~/.agents/skills/

# 只在某个项目可用
cp -R skills/collab <你的项目>/.agents/skills/
```

不同工具读取 skill 的目录不一样；如果你的工具不读 `.agents/skills/`，请查阅它的文档。

## 使用

在项目里对 AI 说「给这个项目装协作协议」或 "set up the collaboration protocol for this project"。skill 会先探测仓库、访谈你，然后用 `scripts/collab.py`（Python 3.8+，只用标准库）生成文件。之后 AI 直接按 `AGENTS.md` 工作；只有改配置、升级或体检时才需要再用这个 skill。没装 skill 的队友，可以用 `vendor` 配置项放进项目里的副本。

## 许可证

[MIT](LICENSE)
