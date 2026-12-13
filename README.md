# rinova-skills

> 中文：[README.zh-CN.md](README.zh-CN.md)

A collection of Agent Skills. Each skill lives in its own directory under `skills/`, with `SKILL.md` as its entry point.

## Skills

| Skill | What it does |
| --- | --- |
| [collab](skills/collab/) | Installs a generic "roles × docs × milestones" collaboration protocol into a project: interviews you for the roles (PM / Designer / Developer / Tester), doc scope, testing, logging, and language, then a bundled script renders a trimmed `AGENTS.md` and protocol docs that any AI can follow. For one developer having an AI work through the roles (presets `solo`, `dev-test`) or a small team (preset `team`). Chinese and English templates built in. |

## Installation

Copy (or symlink) a skill directory into a skills directory your AI tool reads, for example:

```bash
# Available in every project
cp -R skills/collab ~/.agents/skills/

# Available in a single project
cp -R skills/collab <your-project>/.agents/skills/
```

Tools differ in where they look for skills; check your tool's documentation if it does not use `.agents/skills/`.

## Usage

Ask the AI in your project, for example "set up the collaboration protocol for this project" or "给这个项目装协作协议". The skill probes the repository, interviews you, and generates the files with `scripts/collab.py` (Python 3.8+, standard library only). After that, the AI follows `AGENTS.md` directly; you only come back to the skill to change the config, upgrade, or audit. Teammates without the skill can use the copy that the `vendor` option keeps inside the project.

## License

[MIT](LICENSE)
