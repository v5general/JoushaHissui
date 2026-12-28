"""Compile verified excerpts into the 151 stock CK3 1.21.2 loading-tip keys."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOKS = {'hogen': ('保元物語', 15), 'heiji': ('平治物語', 15), 'heike': ('平家物語', 30)}
LANGUAGES = {'japanese': 'ja', 'simp_chinese': 'zh', 'english': 'en'}
SLOTS = 151


def excerpts(root):
    result = []
    seen = set()
    for prefix, (book, count) in BOOKS.items():
        rows = json.loads((root / f'sources/{prefix}.json').read_text('utf-8-sig'))
        if len(rows) != count:
            raise ValueError(f'{book}: expected {count} verified entries')
        for index, row in enumerate(rows, 1):
            key = f'{prefix}_{index:02}'
            if (row['id'] != key or row['verified'] is not True or row['work'] != book
                    or '國文大觀' not in row['edition'] or not row['chapter'].strip()
                    or not re.fullmatch(r'https://dl.ndl.go.jp/pid/991360/[1-9]\d*', row['source'])
                    or row['ja'] in seen):
                raise ValueError(f'{key}: invalid or duplicate citation')
            for field in ('ja', 'zh', 'en', 'chapter'):
                text = row[field]
                if not text.strip() or any(ch in text for ch in '\n\r\\[]$#@'):
                    raise ValueError(f'{key}: invalid {field} text')
            seen.add(row['ja'])
            result.append(row)
    return result


def citation(item, lang):
    book, chapter = item['work'], item['chapter']
    if lang == 'ja':
        return f'——『{book}』{chapter}'
    if lang == 'zh':
        return f'——《{book.replace("語", "语")}》{chapter.replace("巻", "卷")}'
    name = {'保元物語': 'The Tale of Hōgen', '平治物語': 'The Tale of Heiji', '平家物語': 'The Tale of the Heike'}[book]
    # The Japanese chapter label is the locator in the printed edition, not a modern translation.
    return f'— {name} · {chapter}'


def main():
    rows = excerpts(ROOT)
    # Coprime stride keeps every excerpt within one occurrence of every other excerpt.
    for language, lang in LANGUAGES.items():
        lines = [f'l_{language}:']
        for slot in range(SLOTS):
            item = rows[slot * 17 % len(rows)]
            text = item[lang] + '\n#size:18;color:{0.87,0.81,0.74} ' + citation(item, lang) + '#!'
            lines.append(f' LOADING_TIP_{slot}: {json.dumps(text, ensure_ascii=False)} # {item["id"]}')
        path = ROOT / f'localization/{language}/replace/heike_tips_l_{language}.yml'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('\n'.join(lines) + '\n', encoding='utf-8-sig')
    print(f'{len(rows)} verified passages; {SLOTS} tips in each of {len(LANGUAGES)} languages')


if __name__ == '__main__':
    main()
