"""Shared CK3 metadata and machine-local launcher registration."""

import ctypes
import re
import tempfile
from pathlib import Path

TEMPLATE = 'distribution/descriptor.mod'
_FIELDS = re.compile(r'(?m)^[ \t]*(?P<key>version|tags|name|supported_version)[ \t]*=[ \t]*'
                     r'(?P<value>"[^"\r\n]*"|\{[^{}]*\})')


def public_fields(data):
    text = data.decode('utf-8-sig')
    matches = list(_FIELDS.finditer(text))
    fields = {m['key']: m['value'] for m in matches}
    if (len(matches) != 4 or _FIELDS.sub('', text).strip()
            or not re.fullmatch(r'"[0-9]+\.[0-9]+\.[0-9]+"', fields.get('version', ''))
            or not re.fullmatch(r'\{(?:\s*"[A-Za-z ]+")+\s*\}', fields.get('tags', ''))
            or not re.fullmatch(r'"[^"\\/\r\n]+"', fields.get('name', ''))
            or not re.fullmatch(r'"[0-9]+(?:\.[0-9]+)*(?:\.\*)?"', fields.get('supported_version', ''))):
        raise ValueError(f'Unsafe or invalid {TEMPLATE}: expected only version, tags, name and supported_version')
    return fields


def _refresh(data, fields):
    # Keep local settings, comments, encoding and the launcher's path in place.
    encoding = 'utf-8-sig' if data.startswith(b'\xef\xbb\xbf') else 'utf-8'
    text = data.decode(encoding)
    newline = '\r\n' if '\r\n' in text else '\n'
    remaining = {key: value.replace('\r\n', '\n').replace('\n', newline) for key, value in fields.items()}

    def substitute(match):
        key = match['key']
        if key not in remaining:
            raise ValueError(f'Duplicate descriptor field: {key}')
        return match[0][:match.start('value') - match.start()] + remaining.pop(key)

    text = _FIELDS.sub(substitute, text)
    prefix = ''.join(f'{key}={value}{newline}' for key, value in remaining.items())
    return (prefix + text).encode(encoding)


def local_edits(root, installed, template):
    fields = public_fields(template)
    project = root / 'descriptor.mod'
    old = project.read_bytes() if project.exists() else None
    current = _refresh(old, fields) if old is not None else template
    if current != old:
        yield project, old, current
    if installed is None:
        return
    previous = installed.read_bytes() if installed.exists() else None
    if previous is None:
        new = current.rstrip() + f'\npath="{root.as_posix()}"\n'.encode()
    else:
        if not targets_root(previous, root):
            raise ValueError(f'Refusing to edit an unrelated descriptor: {installed}')
        # Preserve launcher-only keys and the exact path recorded by CK3.
        new = _refresh(previous, fields)
        cover = re.compile(rb'(?m)^[ \t]*picture[ \t]*=[ \t]*"[^"\r\n]+"')
        picture = cover.search(current.removeprefix(b'\xef\xbb\xbf'))
        if picture:
            bom = b'\xef\xbb\xbf' if new.startswith(b'\xef\xbb\xbf') else b''
            body, count = cover.subn(lambda _: picture[0], new[len(bom):])
            if not count:
                body = picture[0] + (b'\r\n' if b'\r\n' in body else b'\n') + body
            new = bom + body
    if previous != new:
        yield installed, previous, new


def _replace(path, data):
    with tempfile.TemporaryDirectory(dir=path.parent) as folder:
        temp = Path(folder) / path.name
        temp.write_bytes(data)
        temp.replace(path)


def apply_edits(edits, undo):
    for path, old, new in edits:
        path.parent.mkdir(parents=True, exist_ok=True)
        _replace(path, new)
        if old is None:
            undo.callback(path.unlink)
        else:
            undo.callback(_replace, path, old)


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
