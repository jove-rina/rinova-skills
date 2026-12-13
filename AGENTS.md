# AGENTS.md

This repository is a collection of Agent Skills. Reply to the user in the language they write in.

## Layout

- One skill per directory: `skills/<name>/`, with `SKILL.md` as the entry point. The directory name equals the `name` in the frontmatter (kebab-case).
- When adding or removing a skill, update the skill table in both `README.md` and `README.zh-CN.md`.

## Independent releases

- Each skill must work when installed on its own. Keep its version in a plain `VERSION` file (X.Y.Z) or the existing `VERSION` constant in `scripts/<name>.py`. Collab uses the latter. Do not rely on files outside the installed skill at runtime.
- Stable tags are `<name>/vX.Y.Z`. Query and install only that skill. Never switch or fast-forward a shared checkout for a single skill. Never overwrite a different skill.
- The repository's `scripts/skill_update.py` is the canonical updater library. To opt in, copy it to the skill's scripts directory. Review changes and refresh existing copies with `python3 scripts/verify.py --sync --skill <name>`. Keep project-specific migration logic inside the skill.
- Run `python3 scripts/verify.py` for all skills and isolation tests, or add `--skill <name>` for one. Preview with `python3 scripts/release.py <name>`. Only on explicit request use `--create-tag` to create a local annotated tag for the committed skill. Never move existing tags or push without consent.

## Bilingual docs

- Skill docs come in pairs with identical content: `SKILL.md` ↔ `SKILL.zh-CN.md`, `references/<x>.md` ↔ `references/<x>.zh-CN.md`. Only `SKILL.md` carries frontmatter; it is the entry point.
- Change both files of a pair in the same commit.
- **Never name a template or example `AGENTS.md`, `AGENT.md`, `CLAUDE.md`, or `SKILL.md`.** AI tools auto-load files with these names as rules or skills; use names like `AGENTS.template.md`.

## collab

- The two template sets `templates/zh-CN/` and `templates/en/` must stay in step: matching files (see `OUTPUTS` in `scripts/collab.py` and "Outputs" in `references/generate.md`) and the same sequence of `@if` / `@else` / `@end` markers in each pair. Any wording change goes into both sets in the same commit.
- `scripts/collab.py` is the renderer the installer runs; `references/generate.md` is its specification and the manual fallback. A change to generation rules updates both in the same commit.
- Conditions and placeholders are documented in `references/generate.md` (and its zh-CN counterpart). A new condition or placeholder used in a template is added there and in `context()` in `collab.py`.
- A new option is added in four places: `DEFAULTS` (and `ENUMS` / `BOOLS` / `LISTS` as needed) in `collab.py`, the "All options" table in `references/options*.md`, the YAML config block in both `AGENTS.template.md` files, and every template that uses it.
- For changes to released output, bump `VERSION` in `collab.py` and the protocol version in both `generate` docs together. Keep the planned version during work on an unpublished release.
- Changes to the "Non-configurable protocol core" in `references/options.md` need the user's approval first.

## Verification

After changing anything under `skills/collab/`, run:

```bash
python3 skills/collab/scripts/verify.py            # must end with "all checks passed"
python3 skills/collab/scripts/verify.py --keep /tmp/collab-out   # also keep the output to read it
```

It checks that the zh-CN / en template pairs match (files, `@if` / `@else` / `@end` sequence, placeholders, config keys); that every condition, placeholder, option, and file name mapping is documented in the references with the same protocol version as `collab.py`; renders the fixture configs through `collab.py` (both languages; full, lean, dev + test with relay, single-role, docs-only, and unconfigured-command cases); and runs end-to-end scenarios (idempotent regeneration, hand-edit conflicts, pruning, shims, vendoring, an existing AGENTS.md, a project-role upgrade, the downgrade guard, another document language, invalid configs, drafts).

- Add a fixture to `FIXTURES` or a scenario when a new option or behavior needs coverage.
- Passing the script is necessary but not sufficient: also read the rendered output for wording, since the script cannot judge prose. Never commit generated output.

## Git

- Commit messages follow Conventional Commits (`<type>: <description>`).
- Keep structural changes (moves, renames) and content changes in separate commits.
- Never push without the user's consent.
