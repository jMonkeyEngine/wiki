#!/usr/bin/env python3
"""Check local links and images in a built MkDocs site."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get('id'):
            self.ids.add(values['id'])
        if tag in ('a', 'img', 'source', 'script', 'link'):
            value = values.get('href') if tag in ('a', 'link') else values.get('src')
            if value:
                self.links.append(value)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('site', type=Path)
    parser.add_argument('--prefix', default='/docs/3.10/')
    args = parser.parse_args()
    root = args.site.resolve()
    documents = {}
    missing = set()
    def parse(path):
        if path not in documents:
            parsed = Links()
            parsed.feed(path.read_text(encoding='utf-8', errors='replace'))
            documents[path] = parsed
        return documents[path]
    pages = list(root.rglob('*.html'))
    for page in pages:
        page_url = args.prefix + page.relative_to(root).as_posix()
        for link in parse(page).links:
            url = urlsplit(urljoin('https://site.invalid' + page_url, link))
            if url.netloc != 'site.invalid' or not url.path.startswith(args.prefix):
                continue
            target = (root / unquote(url.path[len(args.prefix):])).resolve()
            if not target.is_relative_to(root):
                missing.add((str(page.relative_to(root)), link))
                continue
            if target.is_dir():
                target = target / 'index.html'
            if not target.is_file():
                missing.add((str(page.relative_to(root)), link))
            elif url.fragment and target.suffix == '.html' and unquote(url.fragment) not in parse(target).ids:
                missing.add((str(page.relative_to(root)), link))
    print(f'Checked {len(pages)} HTML pages; {len(missing)} unresolved local links or anchors')
    for page, link in sorted(missing):
        print(f'{page}: {link}')
    if missing:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
