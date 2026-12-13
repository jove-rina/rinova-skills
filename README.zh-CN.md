# rinova-skills

> English: [README.md](README.md)

一组 Agent Skill。每个 skill 是 `skills/` 下的一个独立目录，入口是 `SKILL.md`。

## Skill 列表

| Skill | 用途 |
| --- | --- |
| [collab](skills/collab/) | 为项目安装「角色 × 文档 × 里程碑」通用协作协议：访谈确定角色（产品 / 设计 / 开发 / 测试）、文档范围、测试、日志和语言，再由自带脚本生成裁剪过的 `AGENTS.md` 和协议细则，任何 AI 都能照着执行。适合一个人让 AI 按角色推进（预设 `solo`、`dev-test`），也适合小团队（预设 `team`）。内置中英文两套模板。 |

## 用 AI 快速开始

在你要配置的项目根目录打开能读写文件、执行命令的 AI 编程助手。选择下面一段直接发送。生成协议需要 Python 3.8+，在线安装和升级还需要 Git 和 GitHub 访问权限。

### 首次使用：安装 Collab 并创建项目协作协议

适合还没有安装 Skill 的用户。默认只安装到当前项目。想让所有项目共用，可以把提示词里的「仅为当前项目安装」改成「安装到此工具的全局 Skill 目录」。

```text
请仅为当前项目安装 Collab，并创建协作协议。
从 https://github.com/jove-rina/rinova-skills 获取最新的 collab/vX.Y.Z 正式标签，
只安装其中的 skills/collab 到当前 AI 工具能识别的项目级 Skill 目录，并读取 SKILL.md。
如果已有 Collab，先检查版本和本地修改，不要直接覆盖。
请检查项目结构、现有规则和测试命令，推荐适合的预设，用简体中文沟通和生成文档。
一次列出需要我确认的关键选择，包括角色、测试、提交方式和已有 AGENTS.md 的处理方式。
确认后用 Collab 生成 AGENTS.md 和协议细则，运行 check，告诉我生成了哪些文件及检查结果。
不要提交或推送。
```

### 已安装：为新项目创建协议

预设可选 `solo`（单人开发）、`dev-test`（开发与测试分工）或 `team`（产品、设计、开发和测试）。下面以开发与测试分工为例。

```text
请用已安装的 Collab 为当前项目创建协作协议，采用 dev-test 预设，文档使用简体中文。
请从仓库识别测试命令，缺失时询问我。开发完成后自动交给测试，Git 由我手动提交。
如已有 AGENTS.md，先说明如何保留原有规则。确认配置后生成协议并运行 check。
```

生成后，AI 日常工作直接遵循 `AGENTS.md`。协议细则默认在 `docs/agents/`。如需让队友也能维护协议，可以在安装时配置 `vendor` 内置副本。

### 已有项目：升级 Collab 和项目协议

```text
请升级当前项目使用的 Collab 和项目协作协议。
先确认实际使用的 Skill 路径、安装方式和项目协议版本。
从 https://github.com/jove-rina/rinova-skills 查询最新的 collab/vX.Y.Z 正式标签。
先预览并列出版本变化、受影响的文件、新配置默认值及本地修改，等我确认后再应用同一标签。
保留现有配置和项目补充；遇到手改冲突、缺少副本清单或需要重新翻译时，先说明再处理。
完成后运行 check，分别报告 Skill 和项目协议的版本及未解决的问题。不要提交或推送。
```

只想了解当前状态时，发送「检查当前项目的 Collab 协议，不修改文件」可离线体检。发送「查询 Collab 最新正式版本，不安装」只查询远程标签。

## 手动安装与升级

从已下载的正式版本仓库根目录运行。以下示例将 Collab 首次安装到全局目录，项目级安装可将目标换成项目内的 `.agents/skills/`。请按工具实际读取的路径调整。

```bash
mkdir -p "$HOME/.agents/skills"
cp -R skills/collab "$HOME/.agents/skills/"
```

升级时，在已配置协议的项目根目录运行。先预览版本和文件变化。

```bash
SKILL="$HOME/.agents/skills/collab"
python3 "$SKILL/scripts/update.py" --project .
```

将下方的 `collab/vX.Y.Z` 换成刚才确认的完整标签，再执行升级。

```bash
TAG="collab/vX.Y.Z"
python3 "$SKILL/scripts/update.py" --project . --tag "$TAG" --apply
```

旧版本没有更新器时，从可信新版的 Skill 目录运行，指定 `--source . --target "$SKILL"` 和项目绝对路径。软链接、内置副本、离线升级和翻译项目见[升级指南](skills/collab/references/upgrade.zh-CN.md)。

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
