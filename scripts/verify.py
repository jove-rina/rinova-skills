#!/usr/bin/env python3
"""Check repository conventions and run each selected skill's own checks."""
import argparse
from pathlib import Path
import re
import subprocess
import sys

sys.dont_write_bytecode = True
import skill_update as shared  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / 'skills'


def check_skill(root, sync=False):
    name = root.name
    if root.is_symlink() or not root.is_dir() or shared.identity(root) != name:
        raise ValueError(f'{root}: expected a skill with matching kebab-case frontmatter name')
    zh = root / 'SKILL.zh-CN.md'
    if not zh.is_file() or zh.read_text(encoding='utf-8').startswith('---\n'):
        raise ValueError(f'{zh}: expected Chinese entry without frontmatter')
    for path in (root / 'references').rglob('*.md'):
        pair = (path.with_name(path.name[:-9] + '.md') if path.name.endswith('.zh-CN.md')
                else path.with_name(path.stem + '.zh-CN.md'))
        if not pair.is_file():
            raise ValueError(f'missing translation: {pair}')
    for path in root.rglob('*.md'):
        if path != root / 'SKILL.md' and path.name in ('AGENTS.md', 'AGENT.md', 'CLAUDE.md', 'SKILL.md'):
            raise ValueError(f'unexpected auto-loaded file: {path}')
    bundled = root / 'scripts/skill_update.py'
    if bundled.is_symlink() or (root / 'scripts').is_symlink():
        raise ValueError(f'expected local scripts in {root}')
    if bundled.exists():
        source = (ROOT / 'scripts/skill_update.py').read_bytes()
        if sync:
            bundled.write_bytes(source)
        if bundled.read_bytes() != source:
            raise ValueError(f'{bundled} differs, review and run scripts/verify.py --sync --skill {name}')
    if not shared.version(root, name):
        raise ValueError(f'{name}: expected VERSION file or scripts/{name}.py version constant')
    verifier = root / 'scripts/verify.py'
    if verifier.exists():
        subprocess.run([sys.executable, '-B', str(verifier)], cwd=root, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--skill', help='verify one skill')
    parser.add_argument('--sync', action='store_true', help='refresh bundled updater modules before checking')
    args = parser.parse_args()
    skills = {p.name: p for p in SKILLS.iterdir() if p.is_dir() and not p.name.startswith('.')}
    if not skills or (args.skill and args.skill not in skills):
        parser.error('no matching skill')
    selected = [args.skill] if args.skill else sorted(skills)
    for filename in ('README.md', 'README.zh-CN.md'):
        text = (ROOT / filename).read_text(encoding='utf-8')
        listed = re.findall(r'^\|\s*\[[^\]]+\]\((?:\./)?skills/([^/]+)/\)', text, re.M)
        if any(listed.count(name) != 1 for name in selected) or (not args.skill and set(listed) != set(skills)):
            raise ValueError(f'{filename}: expected one table link per skill, found {listed}')
    for name in selected:
        print(f'Checking {name}', flush=True)
        check_skill(skills[name], args.sync)
    if not args.skill and 'collab' in skills:
        subprocess.run([sys.executable, '-B', str(ROOT / 'scripts/test_isolation.py')], check=True)
    print('repository checks passed')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
