# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow==12.2.0"]
# ///
"""Exercise the screenshot importer in temporary directories only."""

import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import build_screens as screens


class ScreenTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.base = Path(directory.name).resolve()
        self.root = self.base / 'pack'
        self.source = self.root / 'assets/loading'
        self.source.mkdir(parents=True)
        self.pool = self.root / 'gfx/interface/illustrations/loading_screens'
        self.descriptor = self.root / 'descriptor.mod'
        self.installed = self.base / 'JoushaHissui.mod'
        self.project = 'name="盛者必衰"\r\nreplace_path="some/other/path"'.encode('utf-8-sig')
        self.external = f'name="Local name"\npath="{self.root.as_posix()}"\n'.encode()
        self.descriptor.write_bytes(self.project)
        self.installed.write_bytes(self.external)

    def test_textures_and_rotation(self):
        album = self.source / '平家'
        album.mkdir()
        Image.new('RGB', (48, 27), 'red').save(album / '一.JPG')
        Image.new('RGBA', (32, 32), 'blue').save(self.source / '二.png')
        self.assertEqual(screens.build(self.root, self.installed), 0)
        settings = (self.pool / 'heike_loadscreens.txt').read_bytes()
        self.assertTrue(settings.startswith(b'\xef\xbb\xbf'))
        lines = settings.decode('utf-8-sig').splitlines()
        self.assertEqual(len(lines), 2)
        textures = {path.stem for path in self.pool.glob('*.dds')}
        self.assertEqual({line.split()[0] for line in lines}, textures)
        for line in lines:
            self.assertRegex(line, r'^heike_\w+ = \{ priority = 1 \}$')
        colors = set()
        for path in self.pool.glob('*.dds'):
            with path.open('rb') as stream:
                header = stream.read(128)
            self.assertEqual(header[84:88], b'DXT1')
            self.assertEqual(int.from_bytes(header[20:24], 'little'), 4147200)
            self.assertEqual(path.stat().st_size, 4147200 + 128)
            with Image.open(path) as image:
                self.assertEqual(image.size, (3840, 2160))
                center = image.getpixel((1920, 1080))
                colors.add(center)
                edge = image.getpixel((0, 1080))
                if center[2] == 255:
                    self.assertEqual(edge, (0, 0, 0, 255))
                    self.assertEqual(image.getpixel((839, 1080)), edge)
                    self.assertEqual(image.getpixel((840, 1080)), center)
                    self.assertEqual(image.getpixel((2999, 1080)), center)
                    self.assertEqual(image.getpixel((3000, 1080)), edge)
                else:
                    self.assertEqual(edge, center)
        self.assertEqual(colors, {(255, 0, 0, 255), (0, 0, 255, 255)})

    def test_enable_and_remove(self):
        source = self.source / '第一.png'
        Image.new('RGB', (8, 8), 'green').save(source)
        before = source.read_bytes()
        self.assertEqual(screens.build(self.root, self.installed), 0)
        directive = b'replace_path="gfx/interface/illustrations/loading_screens"'
        self.assertEqual(self.descriptor.read_bytes().replace(directive + b'\r\n', b'', 1), self.project)
        self.assertEqual(self.installed.read_bytes().replace(directive + b'\n', b'', 1), self.external)
        self.assertIn(directive, self.descriptor.read_bytes())
        self.assertIn(directive, self.installed.read_bytes())
        self.assertEqual(screens.build(self.root, self.installed, remove=True), 0)
        self.assertFalse(self.pool.exists())
        self.assertEqual(source.read_bytes(), before)
        self.assertEqual(self.descriptor.read_bytes(), self.project)
        self.assertEqual(self.installed.read_bytes(), self.external)

    @patch.object(screens, 'SIZE', (64, 36))
    def test_existing_registration_keeps_its_name_and_loses_override_on_removal(self):
        previous = self.installed.rename(self.base / 'previous-name.mod')
        Image.new('RGB', (16, 9), 'green').save(self.source / 'scene.png')
        with patch.object(screens, 'ROOT', self.root), patch.object(screens, 'launcher_directory', return_value=self.base), \
                patch.object(screens.sys, 'platform', 'win32'):
            screens.build(self.root, screens._installed())
            self.assertIn(screens.SCREENS, previous.read_text('utf-8'))
            screens.build(self.root, screens._installed(), remove=True)
        self.assertEqual(previous.read_bytes(), self.external)
        self.assertFalse(self.installed.exists())

    def test_empty_invalid_and_repeated_import(self):
        self.assertEqual(screens.build(self.root, self.installed), 2)
        (self.source / 'broken.png').write_bytes(b'not a png')
        self.assertEqual(screens.build(self.root, self.installed), 2)
        self.assertFalse(self.pool.exists())
        self.assertEqual(self.descriptor.read_bytes(), self.project)
        self.assertEqual(self.installed.read_bytes(), self.external)

        photo = self.source / 'a.png'
        copy = self.source / 'copy.bmp'
        Image.new('RGB', (16, 9), 'yellow').save(photo)
        Image.new('RGB', (16, 9), 'yellow').save(copy)
        self.assertEqual(screens.build(self.root, self.installed), 0)
        self.assertEqual(len(list(self.pool.glob('*.dds'))), 1)
        self.assertEqual(len((self.pool / screens.SETTINGS).read_text('utf-8-sig').splitlines()), 1)
        saved = {p: (p.stat().st_mtime_ns, p.read_bytes())
                 for p in [self.descriptor, self.installed, *self.pool.iterdir()]}
        copy.unlink()
        self.assertEqual(screens.build(self.root, self.installed), 0)
        photo.unlink()
        self.assertEqual(screens.build(self.root, self.installed), 2)
        for path, expected in saved.items():
            self.assertEqual((path.stat().st_mtime_ns, path.read_bytes()), expected)

    def test_revisions_exclude_originals_even_when_emptied(self):
        revised = self.root / 'assets/revise'
        revised.mkdir()
        Image.new('RGB', (16, 9), 'red').save(self.source / 'scene.png')
        Image.new('RGB', (16, 9), 'green').save(self.source / 'other.png')
        Image.new('RGB', (16, 9), 'blue').save(revised / 'scene.png')
        self.assertEqual(screens.build(self.root, self.installed), 0)
        texture, = self.pool.glob('*.dds')
        with Image.open(texture) as image:
            self.assertEqual(image.getpixel((1920, 1080)), (0, 0, 255, 255))
        (revised / 'scene.png').unlink()
        self.assertEqual(screens.build(self.root, self.installed), 2)
        self.assertEqual(list(self.pool.glob('*.dds')), [texture])

    @patch.object(screens, 'SIZE', (64, 36))
    def test_startup_is_excluded_even_when_duplicated(self):
        first = self.source / screens.DEFAULT_FIRST
        copy = self.source / '00-copy.png'
        other = self.source / 'other.png'
        Image.new('RGB', (16, 9), 'red').save(first)
        copy.write_bytes(first.read_bytes())
        Image.new('RGB', (16, 9), 'blue').save(other)

        startup = self.root / screens.STARTUP_TEXTURE
        startup_gui = self.root / screens.STARTUP_GUI
        with self.assertRaisesRegex(ValueError, 'build_gui.py'):
            screens.build(self.root, self.installed)
        self.assertFalse(self.pool.exists())
        self.assertEqual(self.installed.read_bytes(), self.external)
        template = self.root / screens.STARTUP_TEMPLATE
        template.parent.mkdir(parents=True)
        template.write_bytes(screens.GENERATED + b'\nwidget = { name = "load_screen" }\n')
        self.assertEqual(screens.build(self.root, self.installed), 0)
        self.assertTrue(startup_gui.is_file())
        self.assert_colors(startup, (255, 0, 0), (0, 0, 255))

        self.assertEqual(screens.build(self.root, self.installed, first='other.png'), 0)
        self.assert_colors(startup, (0, 0, 255), (255, 0, 0))
        before = {p: p.read_bytes() for p in (startup, startup_gui, *self.pool.iterdir())}
        with self.assertRaisesRegex(ValueError, 'Startup image not found'):
            screens.build(self.root, self.installed, first='missing.png')
        other.write_bytes(b'not a png')
        self.assertEqual(screens.build(self.root, self.installed), 2)
        self.assertEqual({p: p.read_bytes() for p in before}, before)

        first.unlink()
        self.assertEqual(screens.build(self.root, self.installed), 0)
        self.assertFalse(startup.exists())
        self.assertFalse(startup_gui.exists())
        self.assertEqual(screens.build(self.root, self.installed, first='00-copy.png'), 2)

        Image.new('RGB', (16, 9), 'blue').save(other)
        self.assertEqual(screens.build(self.root, self.installed, first='other.png'), 0)
        self.assertEqual(screens.build(self.root, self.installed, remove=True), 0)
        self.assertFalse(startup.exists())
        self.assertFalse(startup_gui.exists())
        self.assertFalse(self.pool.exists())

    def assert_colors(self, startup, first, random):
        texture, = self.pool.glob('*.dds')
        with Image.open(startup) as image:
            self.assertEqual(image.getpixel((32, 18))[:3], first)
        with Image.open(texture) as image:
            self.assertEqual(image.getpixel((32, 18))[:3], random)

    @patch.object(screens, 'SIZE', (64, 36))
    def test_first_import_from_checkout_does_not_edit_public_template(self):
        self.installed.unlink()
        template = self.root / 'distribution/descriptor.mod'
        template.parent.mkdir()
        self.descriptor.rename(template)
        Image.new('RGB', (16, 9), 'blue').save(self.source / 'first.png')
        self.assertEqual(screens.build(self.root, self.installed), 0)
        self.assertIn(screens.SCREENS, self.descriptor.read_text('utf-8-sig'))
        self.assertEqual(template.read_bytes(), self.project)
        self.assertFalse(self.installed.exists())

    def test_refresh_without_launcher(self):
        self.installed.unlink()
        photo = self.source / 'photo.png'
        Image.new('RGB', (8, 8), 'white').save(photo)
        self.assertEqual(screens.build(self.root, self.installed), 0)
        original, = self.pool.glob('*.dds')
        Image.new('RGB', (8, 8), 'red').save(photo)
        self.assertEqual(screens.build(self.root, self.installed), 0)
        self.assertFalse(original.exists())
        replacement, = self.pool.glob('*.dds')
        self.assertIn(replacement.stem, (self.pool / screens.SETTINGS).read_text('utf-8-sig'))
        replacement.unlink()
        self.assertEqual(screens.build(self.root, self.installed, remove=True), 0)
        self.assertFalse(self.installed.exists())
        self.assertEqual(self.descriptor.read_bytes(), self.project)

    @unittest.skipUnless(os.name == 'nt', 'Windows enforces the read-only attribute on replacement')
    def test_read_only_launcher_rolls_back_import(self):
        Image.new('RGB', (8, 8), 'white').save(self.source / 'first.png')
        self.assertEqual(screens.build(self.root, self.installed), 0)
        previous, = self.pool.glob('*.dds')
        old_settings = (self.pool / screens.SETTINGS).read_bytes()
        Image.new('RGB', (8, 8), 'red').save(self.source / 'second.png')
        # The launcher has been re-created and cannot be updated.
        self.installed.write_bytes(self.external)
        self.installed.chmod(stat.S_IREAD)
        self.addCleanup(self.installed.chmod, stat.S_IWRITE)
        with self.assertRaises(PermissionError):
            screens.build(self.root, self.installed)
        self.assertEqual(list(self.pool.glob('*.dds')), [previous])
        self.assertEqual((self.pool / screens.SETTINGS).read_bytes(), old_settings)
        self.assertEqual(self.installed.read_bytes(), self.external)
        self.assertIn(b'replace_path="gfx/interface/illustrations/loading_screens"', self.descriptor.read_bytes())

    def test_refuse_wrong_mod_or_foreign_files(self):
        Image.new('RGB', (8, 8), 'red').save(self.source / 'shot.png')
        other = b'path="D:/some/other/mod"\n'
        self.installed.write_bytes(other)
        with self.assertRaises(ValueError):
            screens.build(self.root, self.installed)
        self.assertEqual(self.installed.read_bytes(), other)
        self.assertEqual(self.descriptor.read_bytes(), self.project)
        self.assertFalse(self.pool.exists())
        self.installed.write_bytes(self.external)
        self.pool.mkdir(parents=True)
        local = self.pool / 'local.dds'
        local.write_bytes(b'unmanaged')
        for remove in (True, False):
            with self.assertRaises(ValueError):
                screens.build(self.root, self.installed, remove=remove)
            self.assertEqual(local.read_bytes(), b'unmanaged')
            self.assertEqual(self.installed.read_bytes(), self.external)
            self.assertEqual(self.descriptor.read_bytes(), self.project)


if __name__ == '__main__':
    unittest.main()
