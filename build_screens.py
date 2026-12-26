# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow==12.2.0"]
# ///
"""Build CK3 loading screens from assets/revise, or assets/loading if revise is absent."""

import argparse
import ctypes
import hashlib
import re
import sys
import tempfile
from contextlib import ExitStack
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent
SCREENS = 'gfx/interface/illustrations/loading_screens'
SETTINGS = 'heike_loadscreens.txt'
SIZE = (3840, 2160)
FORMATS = ('PNG', 'JPEG', 'WEBP', 'BMP', 'TIFF')


def _frame(path):
    with Image.open(path, formats=FORMATS) as image:
        if getattr(image, 'is_animated', False):
            raise ValueError('Expected a still image')
        ImageOps.exif_transpose(image, in_place=True)
        if image.has_transparency_data:
            rgba = image.convert('RGBA') if image.mode != 'RGBA' else image
            rgb = Image.new('RGB', image.size)
            rgb.paste(rgba, mask=rgba)
        else:
            rgb = image if image.mode == 'RGB' else image.convert('RGB')
    if rgb.size == SIZE:
        return rgb
    return ImageOps.pad(rgb, SIZE, Image.Resampling.LANCZOS, color='black')


def _encode(frame, path):
    with path.open('w+b') as out:
        frame.save(out, format='DDS', pixel_format='DXT1')
        # Pillow writes a row pitch here. CK3's DDSD_LINEARSIZE is the full BC1 payload.
        length = out.tell() - 128
        if length != SIZE[0] * SIZE[1] // 2:
            raise OSError('Incomplete DXT1 output')
        out.seek(20)
        out.write(length.to_bytes(4, 'little'))
        out.seek(88)
        out.write(bytes(4))  # dwRGBBitCount is unused for compressed textures.


def _key(path):
    with path.open('rb') as stream:
        return 'heike_loading_' + hashlib.file_digest(stream, 'sha256').hexdigest()[:24]


def _settings(keys):
    return ''.join(f'{key} = {{ priority = 1 }}\n' for key in sorted(keys)).encode('utf-8-sig')


def _stage(source, stage):
    keys = set()
    temp = stage / 'frame.dds'
    for path in sorted(source.rglob('*')):
        if not path.is_file():
            continue
        try:
            frame = _frame(path)
        except (OSError, ValueError, SyntaxError, Image.DecompressionBombError) as error:
            print(f'Skipped {path.relative_to(source)}: {error}')
            continue
        _encode(frame, temp)
        frame.close()
        key = _key(temp)
        if key in keys:
            print(f'Duplicate: {path.relative_to(source)}')
            temp.unlink()
            continue
        keys.add(key)
        temp.rename(stage / f'{key}.dds')
    if keys:
        (stage / SETTINGS).write_bytes(_settings(keys))
    return keys


def _installed():
    if sys.platform != 'win32':
        return None
    docs = ctypes.create_unicode_buffer(260)
    if ctypes.windll.shell32.SHGetFolderPathW(None, 5, None, 0, docs) != 0:
        raise OSError('Cannot locate Windows Documents')
    return Path(docs.value) / 'Paradox Interactive/Crusader Kings III/mod/heike_music.mod'


def _descriptor_edits(root, installed, enable):
    project = root / 'descriptor.mod'
    paths = [project]
    if installed is not None and installed.exists():
        paths.append(installed)
    for path in paths:
        old = path.read_bytes()
        text = old.decode('utf-8-sig')
        if path == installed:
            targets = re.findall(r'(?m)^[ \t]*path[ \t]*=[ \t]*"([^"\r\n]+)"', text)
            if len(targets) != 1 or Path(targets[0]).resolve() != root:
                raise ValueError(f'Refusing to edit an unrelated descriptor: {path}')
        newline = '\r\n' if '\r\n' in text else '\n'
        text = re.sub(r'(?m)^[ \t]*replace_path[ \t]*=[ \t]*"' + re.escape(SCREENS)
                      + r'"[ \t]*(?:\r?\n|$|(?=#))', '', text)
        if enable:
            text = f'replace_path="{SCREENS}"{newline}' + text
        new = text.encode('utf-8-sig' if old.startswith(b'\xef\xbb\xbf') else 'utf-8')
        if new != old:
            yield path, old, new


def _replace(path, data):
    with tempfile.TemporaryDirectory(dir=path.parent) as folder:
        temp = Path(folder) / path.name
        temp.write_bytes(data)
        temp.replace(path)


def _current(pool):
    if pool.resolve() != pool:
        raise ValueError(f'Refusing to replace a linked directory: {pool}')
    if not pool.exists():
        return set()
    keys = set()
    for path in pool.iterdir():
        if path.name == SETTINGS and path.is_file():
            continue
        if not (path.is_file() and path.suffix == '.dds' and path.stem == _key(path)):
            raise ValueError(f'Unexpected or edited file; move it outside the pool first: {path}')
        keys.add(path.stem)
    settings = pool / SETTINGS
    if settings.exists():
        data = settings.read_bytes()
        listed = set(re.findall(r'heike_loading_[0-9a-f]{24}', data.decode('utf-8-sig')))
        if not listed or data != _settings(listed):
            raise ValueError(f'Unexpected loading settings; move them outside the pool first: {settings}')
        if listed != keys:
            return None  # Rebuild incomplete output even when the source set did not change.
    return keys


def build(root, installed, remove=False):
    pool = root / SCREENS
    with tempfile.TemporaryDirectory(prefix='.heike-screens-', dir=root.parent) as folder:
        stage = Path(folder) / 'new'
        stage.mkdir()
        keys = set()
        if not remove:
            source = root / 'assets/revise'
            if not source.exists():
                source = root / 'assets/loading'
                source.mkdir(parents=True, exist_ok=True)
            print(f'Loading screens from {source.relative_to(root)}')
            keys = _stage(source, stage)
            if not keys:
                print('No usable images. Previous settings preserved.')
                return 2
        edits = list(_descriptor_edits(root, installed, not remove))
        previous = _current(pool)
        change = keys != previous or not (pool / SETTINGS).exists()
        # Make the textures available before enabling the override; disable it before removal.
        with ExitStack() as undo:
            if change and not remove:
                pool.parent.mkdir(parents=True, exist_ok=True)
                if pool.exists():
                    backup = pool.rename(Path(folder) / 'old')
                    undo.callback(backup.rename, pool)
                stage.rename(pool)
                undo.callback(pool.rename, stage)
            for path, old, new in edits:
                _replace(path, new)
                undo.callback(_replace, path, old)
            if remove and pool.exists():
                pool.rename(Path(folder) / 'old')
            undo.pop_all()
    print('Custom loading screens removed.' if remove else f'Valid unique loading screens: {len(keys)}')
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--remove', action='store_true', help='Remove generated screens, keeping original images')
    args = parser.parse_args()
    try:
        return build(ROOT, _installed(), args.remove)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
