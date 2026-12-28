"""Package the public CK3 mod and its sources, never the local installation."""
import argparse
import hashlib
import json
import re
import sys
import tempfile
from contextlib import ExitStack
from pathlib import Path
from zipfile import ZipFile, ZipInfo

from build_descriptor import TEMPLATE, apply_edits, launcher_directory, local_edits, public_fields, registration

ROOT = Path(__file__).resolve().parents[1]
MOD = 'JoushaHissui'
BANNER_SUMS = 'docs/banners/checksums.json'
BANNERS = ('docs/banners/spring.gif', 'docs/banners/autumn.gif',
           'docs/banners/spring-still.gif', 'docs/banners/autumn-still.gif')

# Never glob a working installation, even under common/ or localization/.
FILES = (
    TEMPLATE,
    'common/decisions/heike_decisions.txt',
    'common/on_action/heike_chronicle.txt',
    'common/script_values/heike_values.txt',
    'common/scripted_effects/heike_census.txt',
    'common/scripted_effects/heike_chronicle.txt',
    'common/scripted_effects/heike_wars.txt',
    'common/scripted_triggers/heike_outcomes.txt',
    'events/heike_chronicle.txt',
    *(f'localization/{lang}/{prefix}_l_{lang}.yml'
      for lang in ('english', 'japanese', 'simp_chinese')
      for prefix in ('heike_chronicle', 'replace/heike_tips')),
    'sources/heiji.json', 'sources/heike.json', 'sources/hogen.json',
    'README.md', 'README.ja.md', 'README.zh-CN.md',
    BANNER_SUMS, *BANNERS,
    'LICENSE.md', 'LICENSES/MIT.txt', 'LICENSES/CC-BY-4.0.txt',
    'THIRD_PARTY_NOTICES.md', 'CONTRIBUTING.md', 'CHANGELOG.md',
    'docs/badges/ck3.svg', 'docs/badges/endings.svg',
    'docs/badges/passages.svg', 'docs/badges/version.svg',
    'tools/build.py', 'tools/build_descriptor.py', 'tools/build_gui.py',
    'tools/build_release.py', 'tools/build_screens.py', 'tools/build_tips.py',
    'tests/test_build.py', 'tests/test_chronicle.py', 'tests/test_gui.py',
    'tests/test_release.py', 'tests/test_screens.py',
)


def checked_path(root, name):
    path = root / name
    # Resolve parent links too, including Windows junctions and a redirected dist/.
    if path.is_symlink() or path.resolve() != path:
        raise ValueError(f'Refusing linked path: {name}')
    return path


def read_source(root, name):
    path = checked_path(root, name)
    if not path.is_file():
        raise ValueError(f'Missing regular release file: {name}')
    data = path.read_bytes()
    if name in BANNERS:
        approved = json.loads(read_source(root, BANNER_SUMS))
        if hashlib.sha256(data).hexdigest() != approved.get(path.name):
            raise ValueError(f'Unapproved README banner: {name}')
        return data
    try:
        text = data.decode('utf-8-sig')
    except UnicodeDecodeError as error:
        raise ValueError(f'Expected UTF-8 text: {name}') from error
    # Some media signatures are themselves printable ASCII.
    if (not text.strip() or re.search(r'[\x00-\x08\x0b-\x0c\x0e-\x1f\x7f]', text)
            or text.startswith(('DDS ', 'OggS', 'fLaC', 'ID3', 'RIFF', 'GIF87a', 'GIF89a', 'MZ', 'BM'))):
        raise ValueError(f'Expected a non-empty text file, not binary data: {name}')
    return data


def _badge_edits(root, version, supported):
    for name, pattern, label in (
        ('version', rb'v\d+\.\d+\.\d+', 'v' + version),
        ('ck3', rb'(?<=CK3: )\d+(?:\.(?:x|\d+))*|(?<=>)\d+(?:\.(?:x|\d+))*(?=</text>)', supported.replace('*', 'x')),
    ):
        filename = f'docs/badges/{name}.svg'
        old = read_source(root, filename)
        new, count = re.subn(pattern, label.encode(), old)
        if count != 3:
            raise ValueError(f'Expected a title, label and visible version in {filename}')
        if old != new:
            yield root / filename, old, new


def build(root, *, sync_local=False):
    root = root.resolve()
    descriptor = read_source(root, TEMPLATE)
    fields = public_fields(descriptor)
    version = fields['version'].strip('"')
    edits = []
    if sync_local:
        installed = registration(root, launcher_directory()) if sys.platform == 'win32' else None
        edits.extend(local_edits(root, installed, descriptor))
        edits.extend(_badge_edits(root, version, fields['supported_version'].strip('"')))
    dist = checked_path(root, 'dist')
    dist.mkdir(exist_ok=True)
    target = checked_path(root, f'dist/{MOD}-{version}.zip')
    # Replace only a complete ZIP. ZipInfo fixes the time at the ZIP epoch; use
    # stored entries and explicit permissions so host metadata never leaks in.
    with tempfile.TemporaryDirectory(dir=dist) as stage, ExitStack() as undo:
        apply_edits(edits, undo)
        archive = Path(stage) / target.name
        with ZipFile(archive, 'w') as output:
            for name in sorted((*FILES, 'descriptor.mod')):
                data = descriptor if name in (TEMPLATE, 'descriptor.mod') else read_source(root, name)
                entry = ZipInfo(f'{MOD}/{name}')
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                output.writestr(entry, data)
        archive.replace(target)
        undo.pop_all()
    return target


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sync-local', action='store_true',
                        help='Also refresh the local descriptor, Windows registration and README badges')
    args = parser.parse_args()
    try:
        print(build(ROOT, sync_local=args.sync_local))
    except (OSError, ValueError) as error:
        raise SystemExit(f'Release not built: {error}') from error
