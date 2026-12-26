import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
PRESS = ROOT / 'src/public/press'


def package(lang, copy):
    page = 'https://getkavka.github.io/' + ('pl/' if lang == 'pl' else '') + 'press.html'
    text = [copy['name'], copy['headline'], copy['summary'], copy['body'],
            *(f'{term}: {detail}' for term, detail in copy['facts']),
            copy['filmTitle'], copy['film'], copy['credit'],
            f"{copy['contact']}: me@justsomebody.dev", page]
    (PRESS / lang / 'kavka.txt').write_text('\n\n'.join(text) + '\n', encoding='utf-8')
    pl = lang == 'pl'
    root = f'Kavka-{lang.upper()}'
    screens = 'Zrzuty ekranu' if pl else 'Screenshots'
    art = 'Ikony i logo' if pl else 'Icons and logo'
    names = {
        'pdf': copy['sheet'],
        'txt': copy['text'],
        'png': 'Grafika do artykułu' if pl else 'Lead image',
        'mp4': 'Film',
    }
    with ZipFile(PRESS / f'kavka-{lang}.zip', 'w') as archive:
        # Stable metadata keeps identical releases byte-for-byte reproducible.
        def add(source, name):
            archive.writestr(ZipInfo(f'{root}/{name}'), source.read_bytes())

        for ext, label in names.items():
            add(PRESS / lang / f'kavka.{ext}', f'Kavka - {label}.{ext}')
        for i, (name, caption) in enumerate(copy['captions'].items(), 1):
            add(PRESS / lang / f'{name}.png', f'{screens}/{i:02} {caption.replace(" · ", " - ")}.png')
        for file, platform in (('kavka-ios.png', 'iOS'), ('kavka-mac.png', 'macOS')):
            add(PRESS / file, f'{art}/Kavka - {platform}.png')
        add(PRESS.parent / 'media/kavka.svg', f'{art}/Kavka - Logo.svg')


for lang, copy in json.loads((ROOT / '.vitepress/theme/press.json').read_text(encoding='utf-8')).items():
    package(lang, copy)
