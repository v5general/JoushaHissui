"""Integration checks on disposable non-musical signals, never on the installed pack."""
import json
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import build


class ImportTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        base = Path(directory.name)
        self.pack, self.src = base / 'pack', base / 'input'
        self.src.mkdir()
        self.pack.mkdir()
        (self.pack / 'distribution').mkdir()
        shutil.copyfile(build.ROOT / build.TEMPLATE, self.pack / build.TEMPLATE)
        shutil.copyfile(self.pack / build.TEMPLATE, self.pack / 'descriptor.mod')

    def signal(self, name, frequency, rate=44100, channels=2, title='曲名', number=1, disc=1):
        path = self.src / name
        path.parent.mkdir(exist_ok=True)
        build.run(build.FFMPEG_PATH, '-v', 'error', '-f', 'lavfi', '-i',
                  f'sine=frequency={frequency}:sample_rate={rate}:duration=1.2', '-ac', str(channels),
                  '-metadata', f'title={title}', '-metadata', 'artist=音楽家', '-metadata', 'album=測定用',
                  '-metadata', 'composer=作曲者', '-metadata', f'track={number}/9', '-metadata', f'disc={disc}', path)
        return path

    def scan(self):
        return build.build(self.pack, self.src)

    def check_pack(self, rows):
        keys = [row['id'] for row in rows]
        self.assertEqual(len(set(keys)), len(rows))
        audio = self.pack / 'music/heike2021'
        self.assertEqual({p.stem for p in audio.glob('*.ogg')}, set(keys))
        defs = (self.pack / 'music/in_game/heike2021_tracks.txt').read_text('utf-8-sig')
        category = (self.pack / 'music/music_player_categories/heike2021_categories.txt').read_text('utf-8-sig')
        self.assertEqual(re.findall(r'^(\w+) = \{', defs, re.M), keys)
        self.assertEqual(re.findall(r'music = "file:/music/heike2021/([a-z0-9_]+)\.ogg"', defs), keys)
        self.assertEqual(re.findall(r'name = "(\w+)"', defs), keys)
        self.assertEqual(defs.count('mood = yes'), len(rows))
        self.assertEqual(re.findall(r'^\s*"(\w+)"$', category, re.M), keys)
        self.assertEqual(category.count('category = {'), int(bool(rows)))
        for lang, album in build.NAMES.items():
            data = (self.pack / f'localization/{lang}/heike2021_l_{lang}.yml').read_bytes()
            self.assertTrue(data.startswith(b'\xef\xbb\xbf'))
            header, *lines = data.decode('utf-8-sig').splitlines()
            self.assertEqual(header, 'l_' + lang + ':')
            parsed = [line.strip().split(': ', 1) for line in lines]
            self.assertEqual([k for k, _ in parsed], ['heike2021_soundtrack_list', *keys])
            self.assertEqual([json.loads(value) for _, value in parsed], [album, *(row['title'] for row in rows)])

    def test_mixed_and_incremental(self):
        original = self.signal('日本語.flac', 501, rate=48000, title='雪 "Snow"', number=2)
        self.signal('disc/09.mp3', 922, channels=1, number=1, title='First')
        vorbis = self.signal('sample.ogg', 200, disc=2, title='Final')
        shutil.copyfile(original, self.src / '複製.flac')
        (self.src / 'error.mp3').write_bytes(b'not audio')
        (self.src / 'skip.NCM').touch()
        (self.src / 'broken.flac').write_bytes(original.read_bytes()[:original.stat().st_size // 2])
        before = {p: build.digest(p) for p in self.src.rglob('*') if p.is_file()}
        report = self.scan()
        rows = report['tracks']
        self.assertEqual([r['title'] for r in rows], ['First', '雪 "Snow"', 'Final'], report)
        self.assertEqual([(r['output']['rate'], r['output']['channels']) for r in rows], [(44100, 1), (48000, 2), (44100, 2)])
        for row in rows:
            self.assertEqual(row['output']['codec'], 'vorbis')
            for tag in ('title', 'album', 'artist', 'composer', 'track', 'disc'):
                self.assertEqual(row['output']['tags'][tag], row['source']['tags'][tag])
            self.assertTrue(row['warnings'])
        self.assertEqual(rows[-1]['output_hash'], build.digest(vorbis))
        self.assertEqual(len(report['skipped']), 4)
        self.assertTrue(any('Duplicate audio' in r['reason'] for r in report['skipped']))
        self.assertEqual({p: build.digest(p) for p in before}, before)
        self.check_pack(rows)
        files = {p: p.stat().st_mtime_ns for p in self.pack.rglob('*') if p.is_file() and p.name != 'report.json'}
        self.assertEqual([r['status'] for r in self.scan()['tracks']], ['cached'] * 3)
        self.assertEqual({p: p.stat().st_mtime_ns for p in files}, files)
        self.signal('new.flac', 600, number=3, title='Final')
        more = self.scan()['tracks']
        self.assertEqual([r['status'] for r in more], ['cached', 'cached', 'encoded', 'cached'])
        self.assertTrue(any('Same title' in warning for r in more for warning in r['warnings']))
        self.check_pack(more)
        (self.pack / 'music/heike2021' / (rows[0]['id'] + '.ogg')).write_bytes(b'corrupt')
        self.assertEqual(self.scan()['tracks'][0]['status'], 'encoded')
        empty = self.src.parent / 'empty'
        empty.mkdir()
        self.assertTrue(build.build(self.pack, empty)['preserved_previous'])
        self.check_pack(more)

    def test_two_discs_without_disc_tags(self):
        self.signal('a.flac', 440, title='Gion shoja (inst)', number=1, disc='')
        self.signal('b.flac', 550, title='requiem phases', number=30, disc='')
        self.signal('c.flac', 660, title='the beginning', number=1, disc='')
        rows = self.scan()['tracks']
        self.assertEqual([row['title'] for row in rows],
                         ['the beginning', 'requiem phases', 'Gion shoja (inst)'])
        self.check_pack(rows)

    def test_source_is_local_and_explicit_album_takes_priority(self):
        config = self.pack / '.work/music-source.txt'
        with self.assertRaisesRegex(ValueError, 'album directory'):
            build.music_source(self.pack, None)
        config.parent.mkdir()
        for invalid in ('', 'relative-folder'):
            config.write_text(invalid, 'utf-8')
            with self.assertRaisesRegex(ValueError, 'absolute'):
                build.music_source(self.pack, None)
        album = self.src / '平家 OST'
        album.mkdir()
        config.write_text(str(album) + '\n', 'utf-8-sig')
        self.assertEqual(build.music_source(self.pack, None), album.resolve())
        self.assertEqual(build.music_source(self.pack, self.src), self.src.resolve())

    def test_source_checkout_keeps_local_cover_on_upgrade(self):
        descriptor = self.pack / 'descriptor.mod'
        template = self.pack / build.TEMPLATE
        descriptor.unlink()
        public = template.read_bytes().replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')
        template.write_bytes(public)
        directory = self.pack.parent / 'mod'
        installed = build.install(self.pack, directory)
        self.assertEqual(descriptor.read_bytes(), public)
        self.assertNotIn('replace_path', installed.read_text('utf-8'))
        descriptor.write_bytes(b'picture="thumbnail.png"\n' + public)
        build.install(self.pack, directory)
        self.assertIn('picture="thumbnail.png"', installed.read_text('utf-8'))
        self.assertEqual(template.read_bytes(), public)

    def test_reinstall_reuses_existing_registration_and_rejects_duplicates(self):
        directory = self.pack.parent / 'mod'
        directory.mkdir()
        previous = directory / 'previous-name.mod'
        previous.write_text(f'path = "{self.pack.as_posix()}"', 'utf-8-sig')
        current = directory / 'JoushaHissui.mod'
        alias = self.pack / '..' / self.pack.name
        self.assertEqual(build.install(alias, directory), previous)
        self.assertFalse(current.exists())
        self.assertIn((self.pack / build.TEMPLATE).read_text('utf-8').strip(), previous.read_text('utf-8'))
        shutil.copyfile(previous, current)
        with self.assertRaisesRegex(ValueError, 'Multiple launcher'):
            build.install(self.pack, directory)

    def test_no_audio_and_install(self):
        (self.src / '会员.ncm').touch()
        self.signal('silent.flac', 0)
        report = self.scan()
        self.assertEqual(len(report['skipped']), 2)
        self.assertEqual(report['tracks'], [])
        self.check_pack([])
        directory = self.pack.parent / 'mod'
        launcher = build.install(self.pack, directory)
        self.assertEqual(launcher, directory / 'JoushaHissui.mod')
        registered = launcher.read_text('utf-8')
        self.assertIn(f'path="{self.pack.resolve().as_posix()}"', registered)
        build.install(self.pack, directory)
        launcher.write_text(registered.rstrip('\n'), 'utf-8')
        build.install(self.pack, directory)
        self.assertEqual(launcher.read_text('utf-8'), registered.rstrip('\n'))
        launcher.write_text('path="other"', 'utf-8')
        with self.assertRaises(ValueError):
            build.install(self.pack, directory)
        self.assertEqual(launcher.read_text('utf-8'), 'path="other"')
        with self.assertRaises(ValueError):
            build.build(self.pack, self.pack / 'music')


if __name__ == '__main__':
    unittest.main()
