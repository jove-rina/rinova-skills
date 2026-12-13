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

## 升级

在消费项目里说「升级 collab」，AI 会先预览当前 Skill 和项目协议的变化。说「查询 collab 最新版本」只查官方的 `collab/vX.Y.Z` 正式标签。「检查 collab」只做本地体检。

在项目根目录运行以下命令可手动预览。将路径改成实际安装位置。确认后使用预览中的标签。

```bash
SKILL="$HOME/.agents/skills/collab"
python3 "$SKILL/scripts/update.py" --project .
python3 "$SKILL/scripts/update.py" --project . --tag collab/v3.0.0 --apply
```

- 全局或项目副本使用对应的安装路径。旧版没有更新器时，从可信新版目录运行，指定 `--source . --target "$SKILL"` 和项目绝对路径。
- 软链接默认保留。经同意用 `--relink` 将指定链接指向独立副本，共享源码仓库保持原样。项目内置副本随外部新版生成时刷新。
- 正式发布使用独立的 `<skill-name>/vX.Y.Z` Git 标签。尚未发布或离线时，使用 `--source /可信路径/skills/collab` 代替远程查询和标签。只有更新指定项目时才会同步它的协议。

详见[升级指南](skills/collab/references/upgrade.zh-CN.md)，包括手改保护、翻译和旧项目处理。

## 维护和发布

每个 Skill 单独维护版本，目录名与入口的 `name` 一致。版本写入该目录的 `VERSION` 文件，已有 Python 版本常量的 Skill 可沿用 `scripts/<name>.py` 中的 `VERSION`。每个 Skill 都应能单独复制安装。

```bash
python3 scripts/verify.py
python3 scripts/verify.py --skill collab
python3 scripts/release.py collab
```

第一条检查整个仓库及多 Skill 隔离，第二条只验证指定 Skill。第三条预览该 Skill 的发布标签。确认改动已提交后，加 `--create-tag` 在本地创建附注标签。脚本不会推送。发布前核对远程同名标签，发布时只推送所选标签。

## 许可证

[MIT](LICENSE)
