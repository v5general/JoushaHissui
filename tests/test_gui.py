"""Exercise local layout generation with small synthetic CK3-style inputs."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import build_gui as gui


class LayoutTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        base = Path(folder.name)
        self.root, self.game = base / 'mod', base / 'game'
        self.root.mkdir()
        self.start, self.save = self.game / gui.START, self.game / gui.SAVE
        self.start.parent.mkdir(parents=True)
        self.start.write_text('widget = {\n\twidget_loading_screen = {}\n}\n'
                              'types Demo {\n\tbackground = { texture = "[GetCurrentLoadingScreen]" }\n'
                              '\tprogressbar = { size = { 30 30 } }\n}\n', encoding='utf-8-sig')
        self.save.write_text('widget = {\n\ttext_multi = {\n\t\tname = "load_tip_text"\n'
                             '\t\ttext = "[GetLoadTip]"\n\t\tbackground = { color = { 1 1 1 } }\n'
                             '\t}\n\ticon = { name = "keep_me" }\n}\n', encoding='utf-8')

    def test_private_template_and_optional_startup(self):
        original = [p.read_bytes() for p in (self.start, self.save)]
        gui.build(self.root, self.game)
        actual = self.root / gui.START
        self.assertFalse(actual.exists())
        template = (self.root / gui.TEMPLATE).read_bytes()
        self.assertEqual(template.count(b'[GetCurrentLoadingScreen]'), 1)
        self.assertEqual(template.count(b'heike_startup.dds'), 1)
        self.assertIn(b'progressbar', template)
        layout = (self.root / gui.SAVE).read_bytes()
        self.assertIn(b'heike_load_tip_shade', layout)
        self.assertIn(b'keep_me', layout)
        self.assertEqual(layout.count(b'[GetLoadTip]'), 1)
        self.assertEqual(layout.count(b'{'), layout.count(b'}'))
        actual.parent.mkdir(parents=True)
        actual.write_bytes(gui.START_MARK + b'\nold')
        image = self.root / 'gfx/interface/illustrations/heike_startup.dds'
        image.parent.mkdir(parents=True)
        image.touch()
        gui.build(self.root, self.game)
        self.assertEqual(actual.read_bytes(), template)
        self.assertEqual([p.read_bytes() for p in (self.start, self.save)], original)

    def test_unknown_layout_preserves_installed_files(self):
        gui.build(self.root, self.game)
        local = self.root / gui.SAVE
        old = local.read_bytes()
        self.save.write_bytes(self.save.read_bytes() * 2)
        with self.assertRaisesRegex(ValueError, 'loading tip'):
            gui.build(self.root, self.game)
        self.assertEqual(local.read_bytes(), old)

    def test_custom_tip_rolls_back_changed_template(self):
        gui.build(self.root, self.game)
        template, local = self.root / gui.TEMPLATE, self.root / gui.SAVE
        old = template.read_bytes()
        local.write_bytes(b'custom layout')
        self.start.write_bytes(self.start.read_bytes() + b'\n# new revision')
        with self.assertRaisesRegex(ValueError, 'custom GUI'):
            gui.build(self.root, self.game)
        self.assertEqual(template.read_bytes(), old)
        self.assertEqual(local.read_bytes(), b'custom layout')


if __name__ == '__main__':
    unittest.main()
