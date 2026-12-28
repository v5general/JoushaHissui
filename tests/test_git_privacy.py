"""Exercise the installed Git hooks against a disposable local remote."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class PrivacyTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve() / 'test checkout'
        self.root.mkdir()
        self.env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
        self.env.update(GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL=os.devnull,
                        GIT_AUTHOR_NAME='Test', GIT_AUTHOR_EMAIL='test@example.invalid',
                        GIT_COMMITTER_NAME='Test', GIT_COMMITTER_EMAIL='test@example.invalid')
        self.git('init', '-q', '-b', 'main')
        self.git('init', '-q', '--bare', '../remote.git')
        self.git('remote', 'add', 'origin', '../remote.git')
        tool = Path('tools/git_privacy.py')
        (self.root / tool).parent.mkdir()
        shutil.copyfile(Path(__file__).resolve().parents[1] / tool, self.root / tool)
        subprocess.run([sys.executable, str(tool), 'install'], cwd=self.root, env=self.env, check=True)
        self.git('add', 'tools')
        self.git('commit', '-qm', 'Safe initial content')

    def git(self, *args, blocked=False):
        result = subprocess.run(['git', *args], env=self.env, cwd=self.root, capture_output=True)
        if blocked:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(b'Privacy check blocked', result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_staged_not_working_copy_and_forced_private_files(self):
        doc = self.root / 'notes.md'
        cfg = self.root / '.work/music-source.txt'
        cfg.parent.mkdir()
        cfg.write_text(str(self.root.parent / 'personal album'), 'utf-8')
        for text in [cfg.read_text('utf-8'), 'C:/Users/' + 'Example User/file',
                     'api_key=' + 'a' * 24, 'ghp_' + 'x' * 32]:
            doc.write_text(text, 'utf-8')
            self.git('add', 'notes.md')
            doc.write_text('safe', 'utf-8')
            self.git('commit', '-qm', 'Test', blocked=True)
        self.git('add', 'notes.md')
        doc.write_text(cfg.read_text('utf-8'), 'utf-8')
        self.git('commit', '-qm', 'Safe staged version')
        for name in ['.env', 'image.PNG', 'save.ck3', 'track.ogg', 'descriptor.mod', '.work/music-source.txt']:
            (self.root / name).touch()
            self.git('add', '-f', name)
            self.git('commit', '-qm', 'Test', blocked=True)
            self.git('restore', '--staged', name)

    def test_banner_exceptions_require_the_reviewed_bytes_and_path(self):
        source = Path(__file__).resolve().parents[1] / 'docs/banners'
        banners = self.root / 'docs/banners'
        banners.mkdir(parents=True)
        for name in ('checksums.json', 'spring.gif'):
            shutil.copyfile(source / name, banners / name)
        self.git('add', 'docs')
        (banners / 'checksums.json').write_text('{}', 'utf-8')
        self.git('commit', '-qm', 'Approved banner')
        self.git('push', '-q', 'origin', 'main')
        data = (banners / 'spring.gif').read_bytes()
        for name, payload in [('private.gif', data), ('autumn.gif', data), ('spring.gif', data + b'private')]:
            (banners / name).write_bytes(payload)
            self.git('add', '-f', 'docs/banners/' + name)
            self.git('commit', '-qm', 'Unapproved image', blocked=True)
            self.git('restore', '--staged', 'docs/banners/' + name)

    def test_new_branch_and_tag_do_not_hide_deleted_private_file(self):
        self.git('push', '-q', 'origin', 'main')
        (self.root / 'secret.pem').touch()
        self.git('add', 'secret.pem')
        self.git('commit', '--no-verify', '-qm', 'Accidental private file')
        self.git('rm', '-q', 'secret.pem')
        self.git('commit', '-qm', 'Remove it')
        self.git('tag', '-a', 'preview', '-m', 'Preview')
        for ref in ('main', 'HEAD:refs/heads/other', 'refs/tags/preview'):
            self.git('push', '-q', 'origin', ref, blocked=True)
        remote = self.git('ls-remote', '--refs', 'origin').splitlines()
        self.assertEqual(remote, [self.git('rev-parse', 'HEAD~2').strip() + b'\trefs/heads/main'])


if __name__ == '__main__':
    unittest.main()
