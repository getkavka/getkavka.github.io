import json
from pathlib import Path
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
PRESS = ROOT / 'src/public/press'


def package(lang, copy):
    page = 'https://getkavka.github.io/' + ('pl/' if lang == 'pl' else '') + 'press.html'
    text = [copy['name'], copy['summary'], copy['body'],
            *(f'{term}: {detail}' for term, detail in copy['facts']),
            copy['demoTitle'], copy['demo'], copy['demoNote'], copy['credit'],
            '\n'.join(f'{name}.png: {caption}' for name, caption in copy['captions'].items()),
            f"{copy['contact']}: me@justsomebody.dev", page]
    with ZipFile(PRESS / f'kavka-{lang}.zip', 'w') as archive:
        archive.writestr(f'Kavka-{lang}.txt', '\n\n'.join(text) + '\n')
        archive.write(PRESS / lang / 'kavka.pdf', f'Kavka-{lang}.pdf')
        archive.write(PRESS / lang / 'kavka.mp4', f'Kavka-{lang}.mp4')
        for name in copy['captions']:
            archive.write(PRESS / lang / f'{name}.png', f'screenshots/{name}.png')
        for name in ('kavka-ios.png', 'kavka-mac.png'):
            archive.write(PRESS / name, f'art/{name}')
        archive.write(PRESS.parent / 'media/kavka.svg', 'art/kavka.svg')
        for name in ('invoice-pl.pdf', 'annex-pl.pdf', 'contract-en.pdf'):
            archive.write(PRESS / name, f'demo/{name}')


for lang, copy in json.loads((ROOT / '.vitepress/theme/press.json').read_text(encoding='utf-8')).items():
    package(lang, copy)
