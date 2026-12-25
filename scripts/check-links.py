from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


DIST = Path(__file__).resolve().parents[1] / 'docs'
ORIGIN = 'https://getkavka.github.io'
BASE = '/'
PAGES = ('', 'privacy.html', 'support.html', 'faq.html', 'accessibility.html', 'terms.html', 'press.html')


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.language = None
        self.ids = set()
        self.refs = []
        self.alternates = {}
        self.canonical = None
        self.switch = None
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == 'html':
            self.language = attrs.get('lang')
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        self.refs.extend(attrs[key] for key in ('href', 'src') if attrs.get(key))
        if tag == 'link' and attrs.get('rel') == 'alternate':
            self.alternates[attrs.get('hreflang')] = attrs.get('href')
        if tag == 'link' and attrs.get('rel') == 'canonical':
            self.canonical = attrs.get('href')
        if tag == 'a' and 'hreflang' in attrs:
            self.switch = (attrs['hreflang'], attrs.get('lang'), attrs.get('href'))


def as_file(route):
    return route + 'index.html' if not route or route.endswith('/') else route


def main():
    documents = {
        path.relative_to(DIST).as_posix(): Document(path)
        for path in DIST.rglob('*.html')
    }
    errors = []
    for suffix in PAGES:
        alternatives = {'en': f'{ORIGIN}{BASE}{suffix}', 'pl': f'{ORIGIN}{BASE}pl/{suffix}'}
        for lang, prefix, other in [('en', '', 'pl'), ('pl', 'pl/', 'en')]:
            filename = as_file(prefix + suffix)
            if filename not in documents:
                errors.append(f'{filename}: missing page')
                continue
            document = documents[filename]
            if document.language != lang:
                errors.append(f'{filename}: incorrect document language')
            if document.canonical != alternatives[lang] or document.alternates != alternatives:
                errors.append(f'{filename}: incorrect canonical or alternate URLs')
            if document.switch != (other, other, alternatives[other].removeprefix(ORIGIN)):
                errors.append(f'{filename}: incorrect language switch')

    checked = 0
    for filename, document in documents.items():
        for ref in document.refs:
            url = urlsplit(urljoin(f'{ORIGIN}{BASE}{filename}', ref))
            if f'{url.scheme}://{url.netloc}' != ORIGIN:
                continue
            checked += 1
            if not url.path.startswith(BASE):
                errors.append(f'{filename}: {ref} leaves the Pages project base')
                continue
            target = as_file(unquote(url.path.removeprefix(BASE)))
            if not (DIST / target).is_file():
                errors.append(f'{filename}: {ref} does not exist')
            elif target in documents and url.fragment and unquote(url.fragment) not in documents[target].ids:
                errors.append(f'{filename}: {ref} has no matching anchor')

    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'Validated {checked} local links, assets, and anchors across {len(documents)} HTML pages.')


if __name__ == '__main__':
    main()
