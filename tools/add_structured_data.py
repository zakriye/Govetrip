"""Adds WebPage + BreadcrumbList JSON-LD to the static root pages (idempotent).

Run from the repository root:  python tools/add_structured_data.py
Then rebuild translated copies:  python tools/build_language_pages.py
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.govetrip.com'
PAGES = ['about', 'affiliate-disclosure', 'cars', 'contact', 'deals', 'explore', 'hotels', 'packages', 'privacy', 'stays', 'terms']
TYPES = {'about': 'AboutPage', 'contact': 'ContactPage'}


def main():
    for name in PAGES:
        path = os.path.join(ROOT, name + '.html')
        with open(path, encoding='utf-8', newline='') as f:
            src = f.read()
        if 'application/ld+json' in src:
            continue
        title = html.unescape(re.search(r'<title>(.*?)</title>', src, re.S).group(1)).strip()
        m = re.search(r'<meta name="description" content="(.*?)"', src, re.S)
        desc = html.unescape(m.group(1)).strip() if m else title
        url = '%s/%s.html' % (SITE, name)
        data = {
            '@context': 'https://schema.org',
            '@graph': [
                {'@type': TYPES.get(name, 'WebPage'), '@id': url + '#webpage', 'url': url, 'name': title, 'description': desc,
                 'isPartOf': {'@id': SITE + '/#website'}, 'publisher': {'@id': SITE + '/#organization'}},
                {'@type': 'BreadcrumbList', 'itemListElement': [
                    {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
                    {'@type': 'ListItem', 'position': 2, 'name': title.split('|')[0].strip(), 'item': url},
                ]},
            ],
        }
        tag = '<script type="application/ld+json">%s</script>\n' % json.dumps(data, ensure_ascii=False, separators=(',', ':'))
        src = src.replace('</head>', tag + '</head>', 1)
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(src)
        print('added', name)


if __name__ == '__main__':
    main()
