"""Local Git privacy checks. Run with `install` in a trusted source checkout."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shlex
import subprocess
import sys


PRIVATE_SUFFIXES = frozenset('''
    .ck3 .sqlite .sqlite3 .db .log .bundle .pem .key .p12 .pfx .kdbx .ppk
    .ogg .oga .flac .mp3 .wav .wave .aac .m4a .m4b .opus .wma .aif .aiff .ape .wv .alac .ncm
    .mp4 .webm .mka .ac3 .dts .mkv .mov .avi .dds .png .jpg .jpeg .webp .bmp .gif .tif .tiff
    .zip .7z .rar .tar .gz .exe .dll .gui .pyc
'''.split())
PRIVATE_FOLDERS = {'.work', '.venv', '__pycache__', 'assets', 'music', 'gfx', 'gui', 'dist', 'save games'}
SECRET = re.compile(
    rb'-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----|(?:gh[pousr]_|github_pat_)[a-zA-Z0-9_]{20,}'
    rb'|(?:AKIA|ASIA)[A-Z0-9]{16}|\bsk-[A-Za-z0-9_-]{24,}'
    rb'|(?im:^\s*["\']?(?:password|api[_-]?key|access[_-]?token|client[_-]?secret)["\']?\s*[:=]\s*["\']?[\w+./=-]{8,})')
HOME = re.compile(rb'(?i)(?:\b[a-z]:/users/|/(?:home|users)/)[a-z0-9_.\x80-\xff-][^/\r\n"<>|]*?/')


def git(*args, data=None):
    return subprocess.run(['git', *args], input=data, stdout=subprocess.PIPE, check=True).stdout


def private_name(name):
    path = PurePosixPath(name.replace('\\', '/').lower())
    return (path.suffix in PRIVATE_SUFFIXES or path.name in {'.env', 'id_rsa', 'id_ed25519', 'music-source.txt'}
            or path.name.startswith(('.env.', 'heike2021_l_')) or path.suffix.startswith('.sqlite')
            or (path.suffix == '.mod' and str(path) != 'distribution/descriptor.mod')
            or bool(PRIVATE_FOLDERS.intersection(path.parts)))


def normalized(text):
    return text.replace(b'\\', b'/').replace(b'//', b'/').lower()


def local_paths():
    # Compare against this checkout's paths without embedding them in the repository.
    paths = [Path.cwd()]
    config = Path('.work/music-source.txt')
    if config.is_file():
        paths.append(Path(config.read_text('utf-8-sig').strip()).expanduser())
    return [normalized(p.as_posix().encode()) for p in paths if p.is_absolute() and p.parent != p]


def check_text(data, paths, location):
    if b'\0' in data or data.startswith((b'OggS', b'DDS ', b'\x89PNG', b'fLaC', b'RIFF', b'ID3')):
        raise ValueError(f'{location}: binary content')
    if SECRET.search(data):
        raise ValueError(f'{location}: possible credential or private key')
    text = normalized(data)
    if HOME.search(text) or any(path in text for path in paths):
        raise ValueError(f'{location}: local filesystem path')


def entries(snapshot):
    if snapshot == 'index':
        raw = git('diff', '--cached', '--raw', '--no-abbrev', '--no-renames', '--diff-filter=ACMT', '-z')
        parts = iter(raw.split(b'\0')[:-1])
        for info, name in zip(parts, parts):
            _, mode, _, oid, _ = info.split()
            yield mode, oid, name
    else:
        for line in git('ls-tree', '-r', '-z', snapshot).split(b'\0'):
            if line:
                info, name = line.split(b'\t', 1)
                mode, _, oid = info.split()
                yield mode, oid, name


def check_snapshots(snapshots, paths):
    seen = set()
    approved = {}
    with subprocess.Popen(['git', 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE) as reader:
        try:
            for snapshot in snapshots:
                files = list(entries(snapshot))
                sums = next((oid for _, oid, path in files if path == b'docs/banners/checksums.json'), None)
                if snapshot == 'index' and not sums:
                    # The staged diff omits unchanged files, unlike a full commit tree.
                    sums = b':docs/banners/checksums.json'
                # Before the packaging split, descriptor.mod was the only public
                # descriptor. Still inspect its contents like any other blob.
                legacy = snapshot != 'index' and not any(name == b'distribution/descriptor.mod' for _, _, name in files)
                for mode, oid, raw_name in files:
                    name = os.fsdecode(raw_name)
                    location = f'{snapshot[:10]}: {name!r}'
                    banner = re.fullmatch(r'docs/banners/(spring|autumn)(-still)?\.gif', name)
                    if not mode.startswith(b'100') or (private_name(name) and not banner and not (legacy and name == 'descriptor.mod')):
                        raise ValueError(f'{location}: private path or unsupported file type')
                    # Do not reuse a text verdict for an image or a different banner slot.
                    key = (oid, name, sums) if banner else oid
                    if key in seen:
                        continue
                    seen.add(key)
                    reader.stdin.write(oid + b'\n')
                    reader.stdin.flush()
                    header = reader.stdout.readline().split()
                    if len(header) != 3 or header[1] != b'blob':
                        raise ValueError(f'{location}: cannot inspect Git object')
                    data = reader.stdout.read(int(header[2]))
                    if reader.stdout.read(1) != b'\n':
                        raise ValueError(f'{location}: incomplete Git object')
                    if banner:
                        if not sums:
                            raise ValueError(f'{location}: missing banner checksums')
                        if sums not in approved:
                            approved[sums] = json.loads(git('cat-file', 'blob', sums.decode()))
                        if hashlib.sha256(data).hexdigest() != approved[sums].get(Path(name).name):
                            raise ValueError(f'{location}: unapproved README banner')
                    else:
                        check_text(data, paths, location)
        finally:
            reader.stdin.close()


def outgoing(lines, paths):
    tips = set()
    for line in lines:
        local_ref, oid, remote_ref, _ = line.split()
        if not oid.strip('0'):
            continue  # deletion
        check_text((local_ref + ' ' + remote_ref).encode(), paths, 'ref name')
        while git('cat-file', '-t', oid).strip() == b'tag':
            tag = git('cat-file', 'tag', oid)
            check_text(tag, paths, 'tag')
            oid = tag.splitlines()[0].split()[1].decode()
        tips.add(git('rev-parse', '--verify', oid + '^{commit}').strip().decode())
    if not tips:
        return
    # Scan the entire small history, even on a new branch or force push.
    revs = git('rev-list', '--stdin', data=('\n'.join(tips) + '\n').encode())
    for oid in revs.decode().splitlines():
        check_text(git('cat-file', 'commit', oid).partition(b'\n\n')[2], paths, oid[:10] + ' message')
        yield oid


def install():
    if subprocess.run(['git', 'config', '--get', 'core.hooksPath'], stdout=subprocess.DEVNULL).returncode == 0:
        raise ValueError('Existing core.hooksPath: integrate the checks there instead of replacing it')
    directory = Path(os.fsdecode(git('rev-parse', '--git-path', 'hooks').strip()))
    directory.mkdir(parents=True, exist_ok=True)
    prefix = '#!/bin/sh\n# JoushaHissui local privacy guard\n'
    python = shlex.quote(Path(sys.executable).as_posix())
    hooks = [directory / kind for kind in ('pre-commit', 'pre-push')]
    for hook in hooks:
        if hook.is_symlink() or (hook.exists() and not hook.read_bytes().startswith(prefix.encode())):
            raise ValueError(f'Refusing to replace existing {hook.name} hook')
    for hook in hooks:
        command = f'exec {python} -I -B tools/git_privacy.py {hook.name}'
        hook.write_text(prefix + command + '\n', encoding='utf-8', newline='\n')
        hook.chmod(0o755)
    print('Installed local pre-commit and pre-push privacy checks.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('install', 'pre-commit', 'pre-push'))
    args = parser.parse_args()
    if args.action == 'install':
        install()
        return
    paths = local_paths()
    snapshots = ['index'] if args.action == 'pre-commit' else outgoing(sys.stdin, paths)
    check_snapshots(snapshots, paths)


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f'Privacy check blocked the operation: {error}')
