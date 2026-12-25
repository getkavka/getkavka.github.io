import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
PRESS = ROOT / 'src/public/press'


def package(lang, copy):
    page = 'https://getkavka.github.io/' + ('pl/' if lang == 'pl' else '') + 'press.html'
    text = [copy['name'], copy['summary'], copy['body'],
            *(f'{term}: {detail}' for term, detail in copy['facts']),
            copy['demoTitle'], copy['demo'], copy['demoNote'], copy['credit'],
            '\n'.join(f'{name}.png: {caption}' for name, caption in copy['captions'].items()),
            f"{copy['contact']}: me@justsomebody.dev", page]
    (PRESS / lang / 'kavka.txt').write_text('\n\n'.join(text) + '\n', encoding='utf-8')
    with ZipFile(PRESS / f'kavka-{lang}.zip', 'w') as archive:
        # Stable metadata keeps identical releases byte-for-byte reproducible.
        def add(source, name):
            archive.writestr(ZipInfo(name), source.read_bytes())

        for ext in ('txt', 'pdf', 'mp4', 'png'):
            add(PRESS / lang / f'kavka.{ext}', f'Kavka-{lang}.{ext}')
        for name in copy['captions']:
            add(PRESS / lang / f'{name}.png', f'screenshots/{name}.png')
        for name in ('kavka-ios.png', 'kavka-mac.png'):
            add(PRESS / name, f'art/{name}')
        add(PRESS.parent / 'media/kavka.svg', 'art/kavka.svg')
        for name in ('invoice-pl.pdf', 'annex-pl.pdf', 'contract-en.pdf'):
            add(PRESS / name, f'demo/{name}')


for lang, copy in json.loads((ROOT / '.vitepress/theme/press.json').read_text(encoding='utf-8')).items():
    package(lang, copy)
