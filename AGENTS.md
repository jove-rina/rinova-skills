# AGENTS.md

This repository is a collection of Agent Skills. Reply to the user in the language they write in.

## Layout

- One skill per directory: `skills/<name>/`, with `SKILL.md` as the entry point. The directory name equals the `name` in the frontmatter (kebab-case).
- When adding or removing a skill, update the skill table in both `README.md` and `README.zh-CN.md`.

## Bilingual docs

- Skill docs come in pairs with identical content: `SKILL.md` ↔ `SKILL.zh-CN.md`, `references/<x>.md` ↔ `references/<x>.zh-CN.md`. Only `SKILL.md` carries frontmatter; it is the entry point.
- Change both files of a pair in the same commit.
- **Never name a template or example `AGENTS.md`, `AGENT.md`, `CLAUDE.md`, or `SKILL.md`.** AI tools auto-load files with these names as rules or skills; use names like `AGENTS.template.md`.

## project-role

- The two template sets `templates/zh-CN/` and `templates/en/` must stay in step: matching files (see "Outputs" in `references/generate.md`) and the same sequence of `@if` / `@else` / `@end` markers in each pair. Any wording change goes into both sets in the same commit.
- Conditions and placeholders are defined only in `references/generate.md` (and its zh-CN counterpart). A new condition or placeholder used in a template is added there too.
- A new option is added in three places: `references/options*.md`, the config block in both `AGENTS.template.md` files, and every template that uses it.
- Bump the protocol version in both `generate` docs whenever a change affects generated output.
- Changes to the "Non-configurable protocol core" in `references/options.md` need the user's approval first.

## Verification

After changing anything under `skills/project-role/templates/` or `references/`, run:

```bash
python3 skills/project-role/scripts/verify.py            # must end with "all checks passed"
python3 skills/project-role/scripts/verify.py --keep /tmp/project-role-out   # also keep the output to read it
```

It checks that the zh-CN / en template pairs match (files, `@if` / `@else` / `@end` sequence, placeholders), that every condition and placeholder is documented in both `generate` references with the same protocol version, and it renders six fixture configs (both languages; full, lean, single-role, docs-only, and unconfigured-command cases) against the self-check in `references/generate.md`.

- The script is a reference renderer for checking only; the installer is the AI following `references/generate.md`. When generation rules change, update the script in the same commit.
- Add a fixture to `FIXTURES` when a new option or combination needs coverage.
- Passing the script is necessary but not sufficient: also read the rendered output for wording, since the script cannot judge prose. Never commit generated output.

## Git

- Commit messages follow Conventional Commits (`<type>: <description>`).
- Keep structural changes (moves, renames) and content changes in separate commits.
- Never push without the user's consent.
