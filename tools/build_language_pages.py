"""Builds per-language copies of the site pages: /<lang>/<page>.html.

Static text is translated at build time from i18n/<lang>.json, so every language page is
delivered fully translated (no client-side flash) and can be indexed with hreflang.
Run after editing a root page:  python tools/build_language_pages.py
"""
import glob
import html
import json
import os
import re
from datetime import date

SITE = 'https://www.govetrip.com'
LANGS = ['fi', 'sv', 'no', 'da', 'de', 'fr', 'es', 'it', 'nl', 'pl', 'pt']
LOCALES = {'en': 'en_US', 'fi': 'fi_FI', 'sv': 'sv_SE', 'no': 'nb_NO', 'da': 'da_DK', 'de': 'de_DE', 'fr': 'fr_FR',
           'es': 'es_ES', 'it': 'it_IT', 'nl': 'nl_NL', 'pl': 'pl_PL', 'pt': 'pt_PT'}
SKIP = {'govetrip.html'}
FROM_PRICE = {'fi': 'Alkaen', 'sv': 'Från', 'no': 'Fra', 'da': 'Fra', 'de': 'Ab', 'fr': 'À partir de', 'es': 'Desde', 'it': 'Da', 'nl': 'Vanaf', 'pl': 'Od', 'pt': 'A partir de'}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = date.today().isoformat()

REDIRECT = ("<script>try{var R=/^(fi|sv|no|da|de|fr|es|it|nl|pl|pt)$/,"
"M={FI:'fi',SE:'sv',NO:'no',DK:'da',DE:'de',AT:'de',CH:'de',LI:'de',FR:'fr',ES:'es',IT:'it',NL:'nl',PL:'pl',PT:'pt'},"
"l=localStorage.getItem('govetrip.language'),loc=document.documentElement.hasAttribute('data-localized');"
"function go(x){location.replace('/'+x+'/'+(location.pathname.split('/').pop()||'index.html')+location.search+location.hash)}"
"if(!l){var ns=navigator.languages||[navigator.language||''];for(var i=0;i<ns.length;i++){var c=String(ns[i]).slice(0,2).toLowerCase();if(c==='nb'||c==='nn')c='no';if(c==='en'){break}if(R.test(c)){l=c;break}}}"
"if(l&&R.test(l)){if(!loc)go(l)}else if(!loc&&!localStorage.getItem('govetrip.language')&&!/bot|crawl|spider|lighthouse/i.test(navigator.userAgent)){"
"var g=localStorage.getItem('govetrip.geo');if(g){if(M[g])go(M[g])}else{fetch('https://get.geojs.io/v1/ip/country.json').then(function(r){return r.json()}).then(function(d){var k=String(d&&d.country||'').toUpperCase();localStorage.setItem('govetrip.geo',k||'XX');if(M[k]&&!localStorage.getItem('govetrip.language'))go(M[k])}).catch(function(){})}}"
"}catch(e){}</script>")


def norm(text):
    return re.sub(r'\s+', ' ', text).strip()


def load(lang):
    with open(os.path.join(ROOT, 'i18n', lang + '.json'), encoding='utf-8') as fh:
        return {norm(k): v for k, v in json.load(fh).items() if v}


TOKEN = re.compile(r'(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<[^>]+>)', re.S | re.I)
ATTR = re.compile(r'''(\s)([a-zA-Z:-]+)=(")(.*?)"''', re.S)
TRANSLATABLE = {'placeholder', 'title', 'aria-label', 'alt'}
URL_ATTR = {'href', 'src', 'poster', 'data-src'}


def fix_url(value):
    if re.match(r'^(https?:|//|#|mailto:|tel:|/|data:|javascript:)', value) or not value:
        return value
    path = re.split(r'[?#]', value)[0]
    if path.endswith('.html') and '/' not in path:
        return value
    return '/' + value


def translate_tag(tag, dictionary, stats):
    is_meta = tag[:5].lower() == '<meta'

    def repl(match):
        space, name, quote, value = match.groups()
        lname = name.lower()
        if lname in URL_ATTR:
            return f'{space}{name}={quote}{fix_url(value)}"'
        if lname in TRANSLATABLE or (is_meta and lname == 'content'):
            key = norm(html.unescape(value))
            if key in dictionary:
                stats['hit'] += 1
                return f'{space}{name}={quote}{html.escape(dictionary[key], quote=True)}"'
            if key and re.search(r'[A-Za-z]{3}', key):
                stats['miss'].add(key)
        return match.group(0)

    return ATTR.sub(repl, tag)


def translate_html(source, dictionary, stats):
    out = []
    in_title = False
    for part in TOKEN.split(source):
        if not part:
            continue
        if part.startswith('<!--') or part[:7].lower() == '<script' or part[:6].lower() == '<style':
            out.append(fix_script_tag(part))
        elif part.startswith('<'):
            out.append(translate_tag(part, dictionary, stats))
        else:
            key = norm(html.unescape(part))
            if key in dictionary:
                stats['hit'] += 1
                lead = re.match(r'\s*', part).group(0)
                trail = re.search(r'\s*$', part).group(0)
                out.append(lead + html.escape(dictionary[key], quote=False) + trail)
            else:
                if key and re.search(r'[A-Za-z]{4}', key) and not key.startswith(('{', '"')):
                    stats['miss'].add(key)
                out.append(part)
    return ''.join(out)


def fix_script_tag(part):
    if part.lower().startswith('<script'):
        return re.sub(r'(<script\b[^>]*?\bsrc=")([^"]+)(")', lambda m: m.group(1) + fix_url(m.group(2)) + m.group(3), part, count=1, flags=re.I)
    return part


def page_url(lang, page):
    prefix = '' if lang == 'en' else '/' + lang
    if page == 'index.html':
        return SITE + (prefix + '/' if prefix else '/')
    return SITE + prefix + '/' + page


def hreflang_block(page):
    lines = ['<!-- hreflang -->']
    for lang in ['en'] + LANGS:
        lines.append('<link rel="alternate" hreflang="%s" href="%s" />' % ('nb' if lang == 'no' else lang, page_url(lang, page)))
    lines.append('<link rel="alternate" hreflang="x-default" href="%s" />' % page_url('en', page))
    lines.append('<!-- /hreflang -->')
    return '\n    '.join(lines)


STRIP = re.compile(r'\s*<!-- hreflang -->.*?<!-- /hreflang -->', re.S)
STRIP_REDIRECT = re.compile(r'\s*<!-- lang-redirect -->.*?<!-- /lang-redirect -->', re.S)


def clean_source(source):
    return STRIP_REDIRECT.sub('', STRIP.sub('', source))


def update_root(path, page, source):
    source = clean_source(source)
    block = '\n    ' + hreflang_block(page) + '\n    <!-- lang-redirect -->' + REDIRECT + '<!-- /lang-redirect -->'
    new = source.replace('</head>', block.rstrip('\n') + '\n  </head>', 1)
    with open(path, 'w', encoding='utf-8', newline='') as fh:
        fh.write(new)


def build():
    dictionaries = {lang: load(lang) for lang in LANGS}
    pages = sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, '*.html')))
    pages = [p for p in pages if p not in SKIP]
    report = {}
    sitemap_rows = []
    for page in pages:
        path = os.path.join(ROOT, page)
        with open(path, encoding='utf-8') as fh:
            source = clean_source(fh.read())
        indexable = 'noindex' not in source
        if indexable:
            update_root(path, page, source)
        for lang in LANGS:
            stats = {'hit': 0, 'miss': set()}
            body = translate_html(source, dictionaries[lang], stats)
            body = re.sub(r'<html lang="[^"]*"', '<html lang="%s" data-localized' % lang, body, count=1)
            url = page_url(lang, page)
            body = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + url + m.group(2), body, count=1)
            body = re.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m: m.group(1) + url + m.group(2), body, count=1)
            if page != 'index.html':
                en_url = page_url('en', page)
                body = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)',
                              lambda m: m.group(1) + m.group(2).replace(en_url, url) + m.group(3), body, flags=re.S)
            extra = '\n    <meta property="og:locale" content="%s" />' % LOCALES[lang]
            if indexable:
                extra += '\n    ' + hreflang_block(page)
            body = body.replace('</head>', extra + '\n  </head>', 1)
            directory = os.path.join(ROOT, lang)
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, page), 'w', encoding='utf-8', newline='') as fh:
                fh.write(body)
            report[(lang, page)] = stats
        if indexable:
            links = ''.join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % ('nb' if l == 'no' else l, page_url(l, page)) for l in ['en'] + LANGS)
            for lang in LANGS:
                sitemap_rows.append('  <url><loc>%s</loc>%s<lastmod>%s</lastmod></url>' % (page_url(lang, page), links, TODAY))
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(sitemap_rows) + '\n</urlset>\n')
    with open(os.path.join(ROOT, 'sitemap-languages.xml'), 'w', encoding='utf-8', newline='') as fh:
        fh.write(xml)
    print('pages:', len(pages), 'languages:', len(LANGS))
    for lang in LANGS:
        hits = sum(report[(lang, p)]['hit'] for p in pages)
        miss = set().union(*[report[(lang, p)]['miss'] for p in pages])
        print(lang, 'translated', hits, 'untranslated distinct strings', len(miss))
    sample = set().union(*[report[('de', p)]['miss'] for p in pages])
    with open(os.path.join(ROOT, 'i18n', '_untranslated_de.txt'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(sorted(sample)))


if __name__ == '__main__':
    build()
