"""Locate the existing CK3 launcher registration without renaming it."""

import ctypes
import re
from pathlib import Path


def launcher_directory():
    docs = ctypes.create_unicode_buffer(260)
    if ctypes.windll.shell32.SHGetFolderPathW(None, 5, None, 0, docs) != 0:
        raise OSError('Cannot locate Windows Documents')
    return Path(docs.value) / 'Paradox Interactive/Crusader Kings III/mod'


def targets_root(data, root):
    # Match just the path field: unrelated installers can use other encodings.
    targets = re.findall(rb'(?m)^[ \t]*path[ \t]*=[ \t]*"([^"\r\n]+)"', data.removeprefix(b'\xef\xbb\xbf'))
    return len(targets) == 1 and Path(targets[0].decode('utf-8', errors='replace')).resolve() == root


def registration(root, directory):
    root = root.resolve()
    default = directory / 'JoushaHissui.mod'
    matches = [p for p in directory.glob('*.mod') if p.is_file() and targets_root(p.read_bytes(), root)]
    if len(matches) > 1:
        raise ValueError(f'Multiple launcher descriptors point to {root}: {matches}')
    if matches:
        return matches[0]
    if default.exists():
        raise ValueError(f'Refusing to replace an unrelated descriptor: {default}')
    return default
