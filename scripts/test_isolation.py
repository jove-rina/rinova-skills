"""Exercise release and update isolation in a disposable local repository."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
import skill_update as shared  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


class ReleaseIsolation(unittest.TestCase):
    def test_two_skills(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            repo = root / 'origin'
            repo.mkdir()

            def git(*args):
                return shared.git('-C', repo, *args)

            def run(*args, expected=0):
                proc = subprocess.run([sys.executable, '-B', *args], cwd=repo, stdout=subprocess.PIPE,
                                      stderr=subprocess.STDOUT, text=True)
                self.assertEqual(proc.returncode, expected, proc.stdout)
                return proc.stdout

            shutil.copytree(ROOT / 'scripts', repo / 'scripts')
            collab = repo / 'skills/collab'
            shared.install('collab', ROOT / 'skills/collab', collab, '.collab-files.json')
            git('init', '-q')
            for key, value in [('user.name', 'Fixture'), ('user.email', 'test@example.invalid'),
                               ('tag.gpgsign', 'false'), ('commit.gpgsign', 'false'), ('core.hooksPath', '/dev/null')]:
                git('config', '--local', key, value)
            other = repo / 'skills/other'
            other.mkdir()
            (other / 'SKILL.md').write_text('---\nname: other\n---\n', encoding='utf-8')
            (other / 'SKILL.zh-CN.md').write_text('# other\n', encoding='utf-8')
            (other / 'VERSION').write_text('99.0.0\n', encoding='utf-8')
            for filename in ('README.md', 'README.zh-CN.md'):
                (repo / filename).write_text('| [collab](skills/collab/) |\n| [other](skills/other/) |\n',
                                             encoding='utf-8')
            git('add', '.')
            git('commit', '-qm', 'test: two independent skills')
            git('tag', 'v100.0.0')
            git('tag', 'collab/v100.0.0-rc1')
            pending = other / 'pending.md'
            pending.write_text('uncommitted', encoding='utf-8')
            run('scripts/release.py', 'other', '--create-tag', expected=2)
            self.assertNotIn('other/v99.0.0', git('tag'))
            pending.unlink()
            for name in ('other', 'collab'):
                tags = git('tag')
                run('scripts/release.py', name)
                self.assertEqual(git('tag'), tags)
                run('scripts/release.py', name, '--create-tag')
                run('scripts/release.py', name, '--create-tag', expected=2)

            url = repo.as_uri()
            self.assertEqual(shared.remote('other', url)[0], 'other/v99.0.0')
            self.assertEqual(shared.remote('collab', url)[0], 'collab/v' + shared.version(collab, 'collab'))
            with self.assertRaises(shared.UpdateError):
                shared.remote('collab', url, 'other/v99.0.0')
            fetched = shared.download('collab', url, root / 'download')
            self.assertFalse((fetched.parent / 'other').exists())
            skills = root / 'consumer/skills'
            shutil.copytree(other, skills / 'other')
            shutil.copytree(collab, skills / 'collab')
            sibling = skills / 'other'
            before = shared.inventory(sibling, '')
            installed = skills / 'collab'
            (installed / 'references/options.md').write_text('local edit', encoding='utf-8')
            cmd = [installed / 'scripts/update.py', '--source', fetched, '--apply', '--replace-copy']
            run(*cmd, '--target', sibling, expected=1)
            run(*cmd)
            self.assertEqual(shared.inventory(sibling, ''), before)
            self.assertEqual(shared.inventory(installed, ''), shared.inventory(fetched, ''))

            # A misidentified vendor must survive even an explicitly forced regeneration.
            project = root / 'project'
            vendor = project / '.agents/skills/collab'
            shutil.copytree(other, vendor)
            renderer = installed / 'scripts/collab.py'
            config = run(renderer, 'draft', '--preset', 'solo', '--lang', 'en',
                         '--set', 'project.name=demo', '--set', 'project.stack=Python',
                         '--set', 'project.summary=fixture', '--set', 'vendor=.agents/skills/')
            cfg = root / 'trial.yaml'
            cfg.write_text(config, encoding='utf-8')
            run(renderer, 'generate', '--project', project, '--config', cfg, '--force', expected=2)
            self.assertFalse((project / 'AGENTS.md').exists())
            self.assertEqual(shared.inventory(vendor, ''), before)


if __name__ == '__main__':
    unittest.main()
