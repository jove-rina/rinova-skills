# rinova-skills

> 中文：[README.zh-CN.md](README.zh-CN.md)

A collection of Agent Skills. Each skill lives in its own directory under `skills/`, with `SKILL.md` as its entry point.

## Skills

| Skill | What it does |
| --- | --- |
| [collab](skills/collab/) | Installs a generic "roles × docs × milestones" collaboration protocol into a project: interviews you for the roles (PM / Designer / Developer / Tester), doc scope, testing, logging, and language, then a bundled script renders a trimmed `AGENTS.md` and protocol docs that any AI can follow. For one developer having an AI work through the roles (presets `solo`, `dev-test`) or a small team (preset `team`). Chinese and English templates built in. |

## Quick start with an AI coding assistant

Open the project you want to configure in an AI coding assistant that can edit files and run commands. Copy the prompt that matches your starting point. Generation requires Python 3.8+. Online installation and upgrades also require Git and access to GitHub.

### First use: install Collab and create the project protocol

Use this if the skill is not installed yet. For a shared installation, replace “for this project only” with “in this tool’s global skills directory”.

```text
Install Collab for this project only and set up its collaboration protocol.
Get the latest stable collab/vX.Y.Z tag from https://github.com/jove-rina/rinova-skills.
Install only skills/collab into the project skills directory recognized by this AI tool and read SKILL.md.
If Collab already exists, check its version and local edits before replacing anything.
Inspect the project structure, existing rules and test commands. Recommend a preset and use English for chat and docs.
Ask me to confirm key choices together, including roles, testing, commit mode and how to handle any existing AGENTS.md.
Once confirmed, use Collab to generate AGENTS.md and the protocol docs, run check and report the files and results.
Do not commit or push.
```

### Already installed: set up a new project

Choose `solo` for a single developer, `dev-test` for separate development and testing roles, or `team` for product, design, development and testing. This example uses separate development and testing roles.

```text
Use the installed Collab skill to set up this project with the dev-test preset and English documentation.
Identify test commands from the repository and ask me about missing ones.
Hand off automatically from development to testing. Leave Git commits to me.
If AGENTS.md exists, explain how to preserve its rules. Confirm the config, then generate the protocol and run check.
```

After setup, the AI follows `AGENTS.md` directly. Detailed rules live in `docs/agents/` by default. Configure a `vendor` copy during setup if teammates also need to maintain the protocol.

### Existing project: upgrade Collab and the project protocol

```text
Upgrade the Collab skill used by this project and its collaboration protocol.
Identify the active skill path, installation method and installed protocol version.
Find the latest stable collab/vX.Y.Z tag at https://github.com/jove-rina/rinova-skills.
Preview version changes, affected files, new defaults and local edits. Wait for my approval before applying that exact tag.
Preserve existing settings and project notes. Flag manual edits, missing inventories or required retranslation before proceeding.
Run check afterward. Report the skill and protocol versions separately, along with any unresolved issues. Do not commit or push.
```

For an offline audit, ask “Check this project's Collab protocol without changing files.” To query remote tags only, ask “Check the latest stable Collab version without installing it.”

## Manual installation and upgrades

Run the following from the root of a downloaded stable release for a first-time global installation. For project scope, use the project's `.agents/skills/` directory. Adjust the path to match your tool.

```bash
mkdir -p "$HOME/.agents/skills"
cp -R skills/collab "$HOME/.agents/skills/"
```

To upgrade, start in the root of a project with an existing protocol. Preview the version and file changes first.

```bash
SKILL="$HOME/.agents/skills/collab"
python3 "$SKILL/scripts/update.py" --project .
```

Replace `collab/vX.Y.Z` below with the exact tag you approved, then run the upgrade.

```bash
TAG="collab/vX.Y.Z"
python3 "$SKILL/scripts/update.py" --project . --tag "$TAG" --apply
```

If the old copy lacks an updater, run from a trusted new skill directory with `--source . --target "$SKILL"` and an absolute project path. See the [upgrade guide](skills/collab/references/upgrade.md) for symlinks, vendored copies, offline upgrades and translated projects.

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
