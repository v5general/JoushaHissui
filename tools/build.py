# /// script
# requires-python = ">=3.11"
# dependencies = ["ffmpeg-binaries==1.1.0"]
# ///
"""Build the local CK3 music pack from a separate, read-only audio library."""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from contextlib import ExitStack
from pathlib import Path

from ffmpeg import FFMPEG_PATH, FFPROBE_PATH

from build_descriptor import TEMPLATE, apply_edits, launcher_directory, local_edits, registration as launcher_registration

ROOT = Path(__file__).resolve().parents[1]
ALBUM = 'heike2021_soundtrack'
# PCCG-02079: the local release restarts track numbering without DISCNUMBER.
DISC_TWO = {
    'Gion shoja (inst)', 'horsemen encounter the regent (inst)', 'Gio (inst)',
    'petitioning with sacred palanquins (inst)', 'the matter of Shunkan (inst)',
    'the battle at the bridge (inst)', 'Owada harbor', 'Fuji river (inst)',
    'the descent into Kurikara (inst)', 'the death of Atsumori (inst)',
    'the battle at Dan no ura (inst)', 'the drowning of the former emperor (inst)',
    'purple clouds',
}
NAMES = {
    'simp_chinese': '平家物语 — 盛者必衰',
    'japanese': '平家物語 — 盛者必衰',
    'english': 'Jōsha Hissui — The Impermanence of All Things',
}
AUDIO = 'flac mp3 wav wave ogg oga opus m4a m4b aac aif aiff wma ape wv alac mp4 webm mka ac3 dts'.split()


def digest(path):
    with path.open('rb') as src:
        return hashlib.file_digest(src, 'sha256').hexdigest()


def run(*cmd):
    result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if result.returncode:
        raise ValueError(result.stderr.strip()[-800:] or f'Exit {result.returncode}')
    return result


def probe(path):
    data = json.loads(run(FFPROBE_PATH, '-v', 'error', '-select_streams', 'a:0',
                          '-show_streams', '-show_format', '-of', 'json', path).stdout)
    if not data['streams']:
        raise ValueError('No audio stream')
    stream = data['streams'][0]
    fmt = data['format']
    tags = {k.lower(): v for item in (fmt, stream) for k, v in item.get('tags', {}).items()}
    duration = float(stream.get('duration', fmt.get('duration', 0)))
    if duration <= 0:
        raise ValueError('Missing or invalid duration')
    return {'codec': stream['codec_name'], 'container': fmt['format_name'],
            'rate': int(stream['sample_rate']), 'channels': stream['channels'],
            'seconds': duration, 'tags': tags}


def ffmpeg(path, *options):
    return run(FFMPEG_PATH, '-nostdin', '-hide_banner', '-nostats', '-xerror',
               '-err_detect', 'explode', '-i', path, '-map', '0:a:0', *options)


def verify(path, source):
    info = probe(path)
    if (info['container'], info['codec']) != ('ogg', 'vorbis'):
        raise ValueError('Expected Ogg Vorbis')
    if any(info[key] != source[key] for key in ('rate', 'channels')):
        raise ValueError('Sample rate or channel count changed')
    if abs(info['seconds'] - source['seconds']) > 0.25:
        raise ValueError('Output duration differs by more than 0.25 s')
    log = ffmpeg(path, '-af', 'volumedetect', '-f', 'null', '-').stderr
    levels = {key: float(value) for key, value in re.findall(r'(mean|max)_volume: ([-.0-9]+) dB', log)}
    if not levels or levels['max'] <= -91:
        raise ValueError('No audible samples')
    warnings = []
    if levels['mean'] < -45 or levels['max'] >= -0.1:
        warnings.append('Check volume: very quiet or close to clipping')
    if not 5 <= info['seconds'] <= 1200:
        warnings.append('Check unusually short/long duration')
    return dict(info, volume_db=levels, warnings=warnings)


def import_one(path, audio, stage, cache, seen):
    fingerprint = digest(path)
    old = cache.get(fingerprint)
    if old:
        target = audio / (old['id'] + '.ogg')
        if target.is_file() and digest(target) == old['output_hash']:
            if old['id'] in seen:
                raise ValueError('Duplicate audio: ' + seen[old['id']])
            return old, 'cached'

    source = probe(path)
    pcm = ffmpeg(path, '-c:a', 'pcm_s32le', '-f', 'hash', '-hash', 'sha256', '-').stdout
    key = f"heike2021_{source['rate']}_{source['channels']}_{pcm.strip().split('=')[1][:20]}"
    if key in seen:
        raise ValueError('Duplicate audio: ' + seen[key])
    temp = stage / (key + '.ogg')
    if (source['container'], source['codec']) == ('ogg', 'vorbis'):
        shutil.copyfile(path, temp)
        status = 'copied'
    else:
        # Remux Vorbis from other containers. FFmpeg maps global and stream tags to Vorbis comments.
        codec = ['-c:a', 'copy'] if source['codec'] == 'vorbis' else ['-c:a', 'libvorbis', '-q:a', '6']
        ffmpeg(path, '-map_metadata', '0', *codec, '-f', 'ogg', temp)
        status = 'remuxed' if source['codec'] == 'vorbis' else 'encoded'
    output = verify(temp, source)
    return {'id': key, 'source_hash': fingerprint, 'output_hash': digest(temp),
            'source': source, 'output': output}, status


def order(row):
    tags = row['source']['tags']
    def number(*keys):
        for key in keys:
            match = re.match(r'\s*(\d+)', tags.get(key, ''))
            if match:
                return int(match[1])
        return 0
    natural = tuple(part.zfill(12) if part.isdecimal() else part for part in re.split(r'(\d+)', row['file'].casefold()))
    disc = number('disc', 'discnumber')
    if not disc:
        disc = 2 if row['title'] in DISC_TWO else 1
    return disc, number('track', 'tracknumber') or sys.maxsize, natural


def display(text):
    # CK3 parses inline formatting and scripted expressions even inside quoted strings.
    return ' '.join(text.split()).translate(str.maketrans('[]$#@\\', '［］＄＃＠＼')).replace('"', '\\"')


def registration(rows):
    tracks, ids = [], []
    for row in rows:
        key = row['id']
        tracks.append(f'{key} = {{\n\tmusic = "file:/music/heike2021/{key}.ogg"\n'
                      f'\tname = "{key}"\n\tmood = yes\n\tcan_be_interrupted = yes\n}}\n')
        ids.append(f'\t\t"{key}"\n')
    header = '# Generated by build.py; edit the source tags, not this file.\n'
    category = (f'category = {{\n\tid = "{ALBUM}"\n\tname = "{ALBUM}_list"\n\ttracks = {{\n'
                + ''.join(ids) + '\t}\n}\n') if rows else ''
    yield 'music/in_game/heike2021_tracks.txt', header + '\n'.join(tracks)
    yield 'music/music_player_categories/heike2021_categories.txt', header + category
    titles = ''.join(f' {row["id"]}: "{display(row["title"])}"\n' for row in rows)
    for lang, name in NAMES.items():
        yield f'localization/{lang}/heike2021_l_{lang}.yml', f'l_{lang}:\n {ALBUM}_list: "{name}"\n' + titles


def save(path, text, encoding='utf-8'):
    data = text.encode(encoding)
    if path.is_file() and path.read_bytes() == data:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(data)
    Path(tmp.name).replace(path)


def build(root, source):
    if not source.is_dir() or source == root or source in root.parents or root in source.parents:
        raise ValueError('Choose an existing OST directory separate from the mod')
    work = root / '.work'
    manifest = work / 'tracks.json'
    previous = json.loads(manifest.read_text('utf-8')) if manifest.exists() else []
    cache = {row['source_hash']: row for row in previous}
    audio = root / 'music/heike2021'
    audio.mkdir(parents=True, exist_ok=True)
    rows, skipped, seen, titles = [], [], {}, {}
    with tempfile.TemporaryDirectory(prefix='.heike-stage-', dir=root.parent) as folder:
        stage = Path(folder)
        for path in sorted(source.rglob('*')):
            if not path.is_file():
                continue
            rel = path.relative_to(source).as_posix()
            ext = path.suffix.lower()[1:]
            if ext == 'ncm':
                skipped.append({'file': rel, 'reason': 'NCM: 会员专属格式，不能直接解码。请提供可独立播放的音频。'})
                continue
            if ext not in AUDIO:
                continue
            try:
                track, status = import_one(path, audio, stage, cache, seen)
            except (OSError, ValueError, KeyError) as error:
                skipped.append({'file': rel, 'reason': str(error)})
                continue
            title = track['source']['tags'].get('title', '').strip() or path.stem.partition(' - ')[2] or path.stem
            seen[track['id']] = rel
            warnings = list(track['output']['warnings'])
            if title.casefold() in titles:
                warnings.append('Same title as ' + titles[title.casefold()])
            titles[title.casefold()] = rel
            rows.append(dict(track, file=rel, title=title, warnings=warnings, status=status))
        rows.sort(key=order)
        if rows or not previous:
            for row in rows:
                if row['status'] != 'cached':
                    name = row['id'] + '.ogg'
                    (stage / name).replace(audio / name)
            for name, text in registration(rows):
                save(root / name, text, 'utf-8-sig')
            for old in previous:
                if old['id'] not in seen:
                    (audio / (old['id'] + '.ogg')).unlink(missing_ok=True)
            current = [{k: v for k, v in row.items() if k != 'status'} for row in rows]
            save(manifest, json.dumps(current, ensure_ascii=False, indent=2))
    report = {'source': str(source), 'tracks': rows, 'skipped': skipped,
              'preserved_previous': bool(previous and not rows)}
    save(work / 'report.json', json.dumps(report, ensure_ascii=False, indent=2))
    return report


def install(root, directory):
    root = root.resolve()
    path = launcher_registration(root, directory)
    with ExitStack() as undo:
        apply_edits(local_edits(root, path, (root / TEMPLATE).read_bytes()), undo)
        undo.pop_all()
    return path


def music_source(root, explicit):
    if explicit is not None:
        return explicit.expanduser().resolve()
    config = root / '.work/music-source.txt'
    if not config.is_file():
        raise ValueError('Pass an album directory or put its absolute path in .work/music-source.txt')
    source = Path(config.read_text('utf-8-sig').strip()).expanduser()
    if not source.is_absolute():
        raise ValueError('Expected one absolute album directory in .work/music-source.txt')
    return source.resolve()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', nargs='?', type=Path, help='Album directory (default: .work/music-source.txt)')
    parser.add_argument('--install', action='store_true', help='Register this folder with Paradox Launcher on Windows')
    args = parser.parse_args()
    try:
        source = music_source(ROOT, args.source)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    report = build(ROOT, source)
    if args.install:
        print(install(ROOT, launcher_directory()))
    rows = report['tracks']
    print(f"Valid: {len(rows)}; reused: {sum(r['status'] == 'cached' for r in rows)}; "
          f"skipped: {len(report['skipped'])}; warnings: {sum(bool(r['warnings']) for r in rows)}. See .work/report.json")
    if not rows:
        print('Previous pack preserved.' if report['preserved_previous'] else 'No playable tracks. Category not registered.')
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
