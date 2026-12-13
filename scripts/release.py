#!/usr/bin/env python3
"""Verify one skill and preview its release. Never push."""
import argparse
from pathlib import Path
import subprocess
import sys

sys.dont_write_bytecode = True
import skill_update as shared  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    return shared.git('-C', ROOT, *args)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('skill', help='directory name under skills/')
    parser.add_argument('--create-tag', action='store_true', help='create the local annotated tag on HEAD')
    args = parser.parse_args()
    name = args.skill
    subprocess.run([sys.executable, '-B', str(ROOT / 'scripts/verify.py'), '--skill', name], check=True)
    version = shared.version(ROOT / 'skills' / name, name)
    tag = f'{name}/v{version}'
    head = git('rev-parse', 'HEAD')
    print(f'{tag} at {head}', flush=True)
    for existing in git('tag', '--list', name + '/v*').splitlines():
        try:
            previous = shared.tag_version(name, existing)
        except shared.UpdateError:
            continue
        if shared.vt(previous) >= shared.vt(version):
            parser.error(f'local tag {existing} already exists at this or a newer version')
    dirty = git('status', '--porcelain', '--untracked-files=all', '--', 'skills/' + name)
    if not args.create_tag:
        if dirty:
            print('Pending skill changes must be committed before tagging.')
        print('Preview only. No tag created.')
        return
    if dirty:
        parser.error('commit the selected skill changes before tagging')
    git('tag', '-a', tag, '-m', tag, head)
    print(f'Created local tag {tag}. No push performed.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
