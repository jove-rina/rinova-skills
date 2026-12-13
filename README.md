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

## Upgrading

Ask “Upgrade collab” in the consuming project to preview changes to the active skill and project protocol. “Check the latest collab version” only queries stable official `collab/vX.Y.Z` tags. “Check collab” audits the project offline.

To preview manually, run from the project root with the actual installation path. Use the tag from the preview after review.

```bash
SKILL="$HOME/.agents/skills/collab"
python3 "$SKILL/scripts/update.py" --project .
python3 "$SKILL/scripts/update.py" --project . --tag collab/v3.0.0 --apply
```

- Select the installed global or project copy. If it lacks the updater, run from a trusted new release with `--source . --target "$SKILL"` and an absolute project path.
- Keep symlinks by default. With consent use `--relink` to point only the selected link at an isolated copy and preserve the shared checkout. External generation refreshes vendored copies.
- Publish stable releases with independent `<skill-name>/vX.Y.Z` Git tags. Offline or before publication use `--source /trusted/path/skills/collab` instead of remote discovery and tags. Only explicitly targeted projects receive protocol updates.

See the [upgrade guide](skills/collab/references/upgrade.md) for local edits, translations and older projects.

## Maintenance and releases

Each skill owns its version and must work when copied alone. Match the directory to the entry's `name`. Store the version in a `VERSION` file in the skill directory or keep the existing `VERSION` constant in `scripts/<name>.py`.

```bash
python3 scripts/verify.py
python3 scripts/verify.py --skill collab
python3 scripts/release.py collab
```

The first command checks the repository and skill isolation. The second checks one skill. The third previews its release tag. After committing the changes, add `--create-tag` to create a local annotated tag. The script never pushes. Check for a matching remote tag before release and push only the selected tag.

## License

[MIT](LICENSE)
