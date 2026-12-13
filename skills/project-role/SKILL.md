---
name: project-role
description: Installs, upgrades, reconfigures, or audits a generic "roles × docs × milestones" collaboration protocol for a project, producing a root AGENTS.md plus protocol docs (default docs/agents/), in Chinese or English templates or any language the user names. Use when the user wants to set up collaboration rules, generate or initialize AGENTS.md, choose participating roles (PM / Designer / Developer / Tester), switch doc scope (project / module), toggle testing or milestones, change log granularity or document language, or upgrade or check an AGENTS.md. 为项目安装、升级、修改或体检通用协作协议，生成 AGENTS.md 和协议细则；用户提到装协作规范、生成或初始化 AGENTS.md、调整角色（产品 / 设计 / 开发 / 测试）、切换文档范围、开关测试或里程碑、修改日志粒度或文档语言、升级或检查 AGENTS.md 时使用。Not needed for day-to-day work under an existing AGENTS.md.
---

# project-role

> 中文：[SKILL.zh-CN.md](SKILL.zh-CN.md). Both files say the same thing; read whichever matches the conversation language, and keep them in sync when editing.

This skill is an **installer**: it interviews the user for the project's collaboration config, then generates a generic collaboration protocol trimmed to that config.

- **Output**: `AGENTS.md` at the project root (rules + collaboration config + project notes) and a protocol docs directory (default `docs/agents/`).
- **Languages**: built-in Simplified Chinese (`zh-CN`) and English (`en`) templates; any other document language is generated from `en` and translated.
- **No tool-specific features**: the output is plain Markdown that any AI able to read AGENTS.md can follow. After generation, day-to-day work no longer needs this skill.

## Files

| File | Purpose |
| --- | --- |
| `references/options.md` | Every option, defaults, how to interview, the non-configurable protocol core |
| `references/generate.md` | Template selection, outputs, conditional blocks and placeholders, file name mapping, steps, self-check |
| `templates/zh-CN/`, `templates/en/` | The two template sets: `AGENTS.template.md` plus `agents-docs/` for the protocol docs |
| `scripts/verify.py` | For maintainers only, not used during installation: checks that the two template sets match and renders sample configs |

Each reference has a Chinese counterpart named `*.zh-CN.md` with identical content.

## Decide what to do

Read `AGENTS.md` at the target project root:

| Current state | Action |
| --- | --- |
| No AGENTS.md | **Install** |
| AGENTS.md without a `project-role:generated` marker | **Install**, asking first how to handle the existing content |
| Marker present, and the user wants to change roles, scope, testing, language, etc. | **Reconfigure** |
| Marker present, with a protocol version lower than the one in `references/generate.md` | **Upgrade** |
| The user asks for a check | **Audit** |

## Install

1. **Confirm the target**: the project root defaults to the current working directory; confirm with the user if it is not a repository root.
2. **Probe**: scan the repository per "How to interview" in `references/options.md` to derive defaults. Also note:
   - the content of any existing AGENTS.md;
   - other AI tools' rule files (e.g. `.cursor/rules/`), read only, never modified;
   - whether existing docs follow this protocol's structure.
3. **Existing AGENTS.md** (if any): ask whether to merge it into "Project notes" (default) or overwrite it. When merging, list where the existing content conflicts with the protocol and let the user decide each one.
4. **Interview**: present the whole draft config at once per `references/options.md`. Confirm each **Ask** item; the rest may be accepted as defaults in one go. The document language is an **Ask** item because it selects the templates.
5. **Generate** per `references/generate.md`.
6. **Self-check** per "Self-check" in `references/generate.md`; fix anything that fails.
7. **Deliver**: tell the user which files were generated, the key config, and that changing the config and asking the AI to regenerate with project-role is how rules change. Ask before committing; never push.

## Reconfigure

1. Edit the `project-role:config` block as the user asks. If the user already edited the block by hand, the block wins.
2. Validate: at least one role; a non-empty module map for module or both scope; at least a Developer or Tester when testing is on.
3. Regenerate the `project-role:generated` block and the protocol docs; leave "Project notes" untouched. If the document language changed, regenerate everything from the other template set, including the config block.
4. List protocol doc files the new config no longer produces (e.g. the milestones doc after turning milestones off, or the old-language files after a language switch) and delete them only with the user's consent.
5. Explain how the change affects **existing project documents** (e.g. turning milestones off does not move an existing `milestones/`). Explain only; never migrate on your own.
6. Self-check and deliver.

## Upgrade

1. Read the existing config from the config block. A config block without `lang=` in its marker (protocol 1.0.x) is zh-CN.
2. Compare with `references/options.md`; fill options new in this version with their defaults and show them to the user for confirmation.
3. Regenerate the rules and protocol docs, update the protocol version, and leave "Project notes" untouched.
4. A protocol doc whose first line lacks the generated marker has been edited by hand: show the diff and overwrite only with the user's consent.
5. Explain the rule changes the upgrade brings, then self-check and deliver.

## Audit

Report only; fix through Reconfigure or Upgrade once the user agrees.

- [ ] `AGENTS.md` is at most 8 KB, all three marked parts are intact, and the protocol version is current.
- [ ] The config block is complete and consistent (same rules as Reconfigure step 2).
- [ ] The protocol docs match the config: nothing missing, nothing extra, all in one language.
- [ ] Generated content matches the config block; every link resolves.
- [ ] "Project notes" and other rule files contain nothing that conflicts with the protocol.

## Installer constraints

- Write only `AGENTS.md` and the protocol docs directory. Do not create project documents such as requirements or `README.md`, and create no empty directories.
- Never modify "Project notes" or other AI tools' rule files.
- Talk to the user in the configured conversation language; before a config exists, use the language the user is writing in.
- Never push.
