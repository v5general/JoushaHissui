"""Package the public CK3 mod and its sources, never the local installation."""
import re
import tempfile
from pathlib import Path
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
MOD = 'JoushaHissui'
TEMPLATE = 'distribution/descriptor.mod'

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
    'LICENSE.md', 'THIRD_PARTY_NOTICES.md', 'CONTRIBUTING.md', 'CHANGELOG.md',
    'docs/badges/ck3.svg', 'docs/badges/endings.svg',
    'docs/badges/passages.svg', 'docs/badges/version.svg',
    'build.py', 'build_descriptor.py', 'build_gui.py', 'build_release.py', 'build_screens.py', 'build_tips.py',
    'test_build.py', 'test_chronicle.py', 'test_gui.py', 'test_release.py', 'test_screens.py',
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
    try:
        text = data.decode('utf-8-sig')
    except UnicodeDecodeError as error:
        raise ValueError(f'Expected UTF-8 text: {name}') from error
    # Some media signatures are themselves printable ASCII.
    if (not text.strip() or re.search(r'[\x00-\x08\x0b-\x0c\x0e-\x1f\x7f]', text)
            or text.startswith(('DDS ', 'OggS', 'fLaC', 'ID3', 'RIFF', 'GIF87a', 'GIF89a', 'MZ', 'BM'))):
        raise ValueError(f'Expected a non-empty text file, not binary data: {name}')
    return data


def release_version(descriptor):
    # Accept only the public template shape, not extra launcher or override keys.
    match = re.fullmatch(
        r'\s*version\s*=\s*"([0-9]+\.[0-9]+\.[0-9]+)"\s*'
        r'tags\s*=\s*\{(?:\s*"[A-Za-z ]+")+\s*\}\s*'
        r'name\s*=\s*"[^"\\/\r\n]+"\s*'
        r'supported_version\s*=\s*"[0-9.]+\*?"\s*',
        descriptor.decode('utf-8-sig'))
    if not match:
        raise ValueError(f'Unsafe or invalid {TEMPLATE}: expected only version, tags, name and supported_version')
    return match[1]


def build(root):
    root = root.resolve()
    descriptor = read_source(root, TEMPLATE)
    version = release_version(descriptor)
    dist = checked_path(root, 'dist')
    dist.mkdir(exist_ok=True)
    target = checked_path(root, f'dist/{MOD}-{version}.zip')
    # Replace only a complete ZIP. ZipInfo fixes the time at the ZIP epoch; use
    # stored entries and explicit permissions so host metadata never leaks in.
    with tempfile.TemporaryDirectory(dir=dist) as stage:
        archive = Path(stage) / target.name
        with ZipFile(archive, 'w') as output:
            for name in sorted((*FILES, 'descriptor.mod')):
                data = descriptor if name in (TEMPLATE, 'descriptor.mod') else read_source(root, name)
                entry = ZipInfo(f'{MOD}/{name}')
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                output.writestr(entry, data)
        archive.replace(target)
    return target


if __name__ == '__main__':
    try:
        print(build(ROOT))
    except (OSError, ValueError) as error:
        raise SystemExit(f'Release not built: {error}') from error
