"""Check the actual public package and dirty-installation boundaries in temporary trees."""
import os
import re
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import build_release as release


class ReleaseTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.base = Path(directory.name).resolve()
        self.root = self.base / 'checkout'
        for name in release.FILES:
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(release.ROOT / name, path)
        self.template = self.root / 'distribution/descriptor.mod'

    def test_clean_install_and_rebuild(self):
        archive = release.build(self.root)
        version = re.search(rb'version="([^"]+)"', self.template.read_bytes())[1].decode()
        self.assertEqual(archive, self.root / f'dist/JoushaHissui-{version}.zip')
        self.assertFalse((self.root / 'descriptor.mod').exists())
        with ZipFile(archive) as package:
            self.assertCountEqual(package.namelist(), [f'JoushaHissui/{name}' for name in
                                                       (*release.FILES, 'descriptor.mod')])
            for entry in package.infolist():
                self.assertEqual(entry.external_attr >> 16, 0o100644)
            package.extractall(self.base)
        installed = self.base / 'JoushaHissui'
        self.assertEqual((installed / 'descriptor.mod').read_bytes(), self.template.read_bytes())
        for name in release.FILES:
            self.assertEqual((installed / name).read_bytes(), (self.root / name).read_bytes(), name)
        os.utime(installed / 'README.md', (1000000000, 1000000000))
        self.assertEqual(release.build(installed).read_bytes(), archive.read_bytes())

    def test_local_installation_never_changes_public_zip(self):
        original = release.build(self.root).read_bytes()
        local = {
            'descriptor.mod': b'path="C:/local"\nreplace_path="screens"\npicture="thumbnail.png"',
            'thumbnail.png': b'\x89PNG',
            'music/heike2021/local.ogg': b'OggS',
            'music/in_game/heike2021_tracks.txt': b'private titles',
            'localization/english/heike2021_l_english.yml': b'private titles',
            'gfx/interface/illustrations/loading_screens/local.dds': b'DDS ',
            'assets/templates/heike_startup.gui': b'local startup',
            'gui/frontend_loadingscreen_savegame.gui': b'local GUI',
            'common/decisions/local.txt': b'private decision',
            'sources/local.json': b'{}',
            'README.private.md': b'private notes',
            'build_local.py': b'private script',
            '.work/tracks.json': b'private paths',
            'dist/ffmpeg.exe': b'MZ',
        }
        for name, data in local.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        self.assertEqual(release.build(self.root).read_bytes(), original)
        for name, data in local.items():
            self.assertEqual((self.root / name).read_bytes(), data)

    def sync(self):
        with patch.object(release.sys, 'platform', 'win32'), patch.object(release, 'launcher_directory', return_value=self.base):
            return release.build(self.root, sync_local=True)

    def test_one_edit_updates_installed_mod_and_package_without_leaking_local_settings(self):
        project = self.root / 'descriptor.mod'
        launcher = self.base / 'previous-name.mod'
        original = self.template.read_bytes()
        override = b'replace_path="gfx/interface/illustrations/loading_screens"\n'
        project.write_bytes(override + original + b'picture="thumbnail.png"\n')
        path = f'path = "{self.root.as_posix()}"'.encode()
        launcher.write_bytes(b'\xef\xbb\xbf' + (override + original).replace(b'\n', b'\r\n') + b'remote_file_id="123"\r\n' + path)
        self.template.write_bytes(b'version="8.3.2"\ntags={ "Events" }\nname="New name"\nsupported_version="1.42.*"\n')
        archive = self.sync()
        self.assertEqual(archive.name, 'JoushaHissui-8.3.2.zip')
        with ZipFile(archive) as package:
            self.assertEqual(package.read('JoushaHissui/descriptor.mod'), self.template.read_bytes())
            for badge, label in [('version', b'v8.3.2'), ('ck3', b'1.42.x')]:
                self.assertEqual(package.read(f'JoushaHissui/docs/badges/{badge}.svg').count(label), 3)
        for local in (project, launcher):
            data = local.read_bytes()
            for field in self.template.read_bytes().splitlines():
                self.assertIn(field, data)
            self.assertIn(override.rstrip(), data)
            self.assertEqual(data.count(b'picture="thumbnail.png"'), 1)
        self.assertTrue(launcher.read_bytes().endswith(b'remote_file_id="123"\r\n' + path))
        self.assertTrue(launcher.read_bytes().startswith(b'\xef\xbb\xbf'))
        self.assertFalse((self.base / 'JoushaHissui.mod').exists())
        snapshot = {p: (p.stat().st_mtime_ns, p.read_bytes()) for p in (project, launcher)}
        self.assertEqual(archive.read_bytes(), self.sync().read_bytes())
        self.assertEqual(snapshot, {p: (p.stat().st_mtime_ns, p.read_bytes()) for p in snapshot})

    def test_sync_rolls_back_existing_files_and_new_registration_if_packaging_fails(self):
        project = self.root / 'descriptor.mod'
        project.write_bytes(b'name="Before"\n')
        badge = self.root / 'docs/badges/version.svg'
        previous = badge.read_bytes()
        self.template.write_bytes(re.sub(rb'^version="[^"]+"', b'version="8.3.2"', self.template.read_bytes()))
        (self.root / 'sources/heike.json').unlink()
        with self.assertRaisesRegex(ValueError, 'Missing regular'):
            self.sync()
        self.assertEqual(project.read_bytes(), b'name="Before"\n')
        self.assertEqual(badge.read_bytes(), previous)
        self.assertFalse((self.base / 'JoushaHissui.mod').exists())

    def test_private_replacement_for_banner_is_not_packaged(self):
        target = self.root / 'docs/banners/spring.gif'
        target.write_bytes(target.read_bytes() + b'private note')
        with self.assertRaisesRegex(ValueError, 'Unapproved README banner'):
            release.build(self.root)

    def test_private_or_malformed_descriptor(self):
        public = self.template.read_bytes()
        for field in (b'path = "C:/local"', b'replace_path="gfx"', b'picture="thumbnail.png"',
                      b'remote_file_id="123"', b'version="9.0.0"'):
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.template.write_bytes(public + b'\n' + field)
                release.build(self.root)
        self.template.write_bytes(re.sub(rb'^version="[^"]+"', b'version="../../local"', public))
        with self.assertRaises(ValueError):
            release.build(self.root)

    def test_bad_source_never_replaces_existing_zip(self):
        archive = release.build(self.root)
        original = archive.read_bytes()
        source = self.root / 'sources/heike.json'
        source.unlink()
        with self.assertRaises(ValueError):
            release.build(self.root)
        for data in (b'', b'OggSprivate', b'DDS texture', b'MZstub', b'\x89PNG', b'text\x00more'):
            with self.subTest(data=data), self.assertRaises(ValueError):
                source.write_bytes(data)
                release.build(self.root)
        self.assertEqual(archive.read_bytes(), original)

    def link(self, path, target):
        try:
            path.symlink_to(target, target_is_directory=target.is_dir())
        except OSError as error:
            if getattr(error, 'winerror', None) == 1314:
                self.skipTest('Windows symlink creation privilege unavailable')
            raise

    def test_linked_file_and_parent_directory(self):
        outside = self.base / 'private'
        outside.mkdir()
        source = self.root / 'README.md'
        private = outside / source.name
        source.rename(private)
        self.link(source, private)
        with self.assertRaises(ValueError):
            release.build(self.root)
        source.unlink()
        private.rename(source)
        sources = self.root / 'sources'
        sources.rename(outside / 'sources')
        self.link(sources, outside / 'sources')
        with self.assertRaises(ValueError):
            release.build(self.root)

    def test_linked_output_directory(self):
        outside = self.base / 'private'
        outside.mkdir()
        self.link(self.root / 'dist', outside)
        with self.assertRaises(ValueError):
            release.build(self.root)
        self.assertEqual(list(outside.iterdir()), [])


if __name__ == '__main__':
    unittest.main()
