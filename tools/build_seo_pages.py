"""Generates static destination and flight-route landing pages plus sitemaps.

Run from the repository root:  python tools/build_seo_pages.py
"""
import json
import os
import shutil
import sys
from datetime import date
from html import escape
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from local_routes import ORIGIN_LANG, ORIGIN_LANGS, HREFLANG, TEXT, city, local_path
from market_routes import MARKETS
from route_facts import facts_html
from things_i18n import T as TH, LANGS as TH_LANGS, HREFLANG as TH_HREFLANG, LOCALE as TH_LOCALE, ACT_QUERIES as TH_QUERIES, PAGES as TH_PAGES, FOOT_PAGES as TH_FOOT
SITE = 'https://www.govetrip.com'
TODAY = date.today().isoformat()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# code, name, slug, country, best time, highlights
DESTINATIONS = [
    ('PAR', 'Paris', 'France', 'April to June and September to October', 'the Louvre, Montmartre and the Seine riverbanks'),
    ('LON', 'London', 'United Kingdom', 'May to September', 'the British Museum, Borough Market and the West End'),
    ('BCN', 'Barcelona', 'Spain', 'May to June and September', 'Sagrada Familia, Park Guell and the beaches'),
    ('ROM', 'Rome', 'Italy', 'April to June and September to October', 'the Colosseum, the Vatican and Trastevere'),
    ('AMS', 'Amsterdam', 'Netherlands', 'April to May and September', 'the canals, Rijksmuseum and Vondelpark'),
    ('BER', 'Berlin', 'Germany', 'May to September', 'the Brandenburg Gate, Museum Island and street art'),
    ('MAD', 'Madrid', 'Spain', 'March to May and September to November', 'the Prado, Retiro Park and tapas bars'),
    ('LIS', 'Lisbon', 'Portugal', 'March to October', 'Alfama, tram 28 and Belem'),
    ('PRG', 'Prague', 'Czech Republic', 'May to September and December', 'Old Town Square, Prague Castle and Charles Bridge'),
    ('VIE', 'Vienna', 'Austria', 'April to October and December', 'Schonbrunn Palace, coffee houses and classical music'),
    ('CPH', 'Copenhagen', 'Denmark', 'May to September', 'Nyhavn, Tivoli Gardens and the food scene'),
    ('STO', 'Stockholm', 'Sweden', 'June to August', 'Gamla Stan, the archipelago and Vasa Museum'),
    ('TLL', 'Tallinn', 'Estonia', 'May to September and December', 'the medieval Old Town and Telliskivi district'),
    ('RIX', 'Riga', 'Latvia', 'May to September', 'Art Nouveau architecture and the Central Market'),
    ('WAW', 'Warsaw', 'Poland', 'May to September', 'the rebuilt Old Town and the Chopin Museum'),
    ('ATH', 'Athens', 'Greece', 'April to June and September to October', 'the Acropolis, Plaka and nearby islands'),
    ('IST', 'Istanbul', 'Turkey', 'April to May and September to October', 'Hagia Sophia, the Grand Bazaar and Bosphorus cruises'),
    ('DUB', 'Dublin', 'Ireland', 'May to September', 'Temple Bar, Trinity College and the Guinness Storehouse'),
    ('BUD', 'Budapest', 'Hungary', 'April to June and September', 'thermal baths, the Danube and ruin bars'),
    ('MIL', 'Milan', 'Italy', 'April to June and September to October', 'the Duomo, fashion districts and The Last Supper'),
    ('OSL', 'Oslo', 'Norway', 'June to August', 'the Opera House, Vigeland Park and fjord views'),
    ('BRU', 'Brussels', 'Belgium', 'April to October', 'Grand Place, chocolate and comic-strip art'),
    ('ZRH', 'Zurich', 'Switzerland', 'June to September', 'Lake Zurich, the old town and Alpine day trips'),
    ('MUC', 'Munich', 'Germany', 'May to October', 'Marienplatz, beer gardens and Bavarian Alps trips'),
    ('FRA', 'Frankfurt', 'Germany', 'May to September', 'the Romer, Main riverbank and museums'),
    ('HAM', 'Hamburg', 'Germany', 'May to September', 'the harbour, Elbphilharmonie and Speicherstadt'),
    ('KRK', 'Krakow', 'Poland', 'May to September and December', 'Wawel Castle, Kazimierz and the Main Square'),
    ('VNO', 'Vilnius', 'Lithuania', 'May to September', 'the Baroque Old Town and Uzupis district'),
    ('EDI', 'Edinburgh', 'United Kingdom', 'May to September and August festivals', 'Edinburgh Castle, the Royal Mile and Arthur\'s Seat'),
    ('MAN', 'Manchester', 'United Kingdom', 'May to September', 'football heritage, the Northern Quarter and live music'),
    ('NCE', 'Nice', 'France', 'May to June and September', 'the Promenade des Anglais and the French Riviera'),
    ('VCE', 'Venice', 'Italy', 'April to June and September to October', 'St Mark\'s Square, the canals and Murano'),
    ('FLR', 'Florence', 'Italy', 'April to June and September to October', 'the Uffizi, the Duomo and Tuscan day trips'),
    ('PMI', 'Palma', 'Spain', 'May to October', 'beaches, the cathedral and Mallorca\'s coves'),
    ('AGP', 'Malaga', 'Spain', 'March to June and September to November', 'the Alcazaba, Picasso Museum and Costa del Sol beaches'),
    ('TFS', 'Tenerife', 'Spain', 'year-round, warmest May to October', 'Mount Teide, black sand beaches and whale watching'),
    ('LPA', 'Gran Canaria', 'Spain', 'year-round, warmest May to October', 'Maspalomas dunes, Las Palmas and mountain villages'),
    ('DXB', 'Dubai', 'United Arab Emirates', 'November to March', 'the Burj Khalifa, Dubai Mall and desert safaris'),
    ('NYC', 'New York', 'United States', 'April to June and September to November', 'Central Park, Times Square and Brooklyn'),
    ('BKK', 'Bangkok', 'Thailand', 'November to February', 'the Grand Palace, street food and river temples'),
]

ROUTE_NOTES = {
    ('TLL', 'LIS'): (
        '<h2>Train or flight from Tallinn to Lisbon?</h2>'
        '<p>Searching for trains from Tallinn to Lisbon? There is no direct train between the two cities. The distance is over 3,000 km, '
        'so a train journey would mean several days and many changes. Flying is the practical option, usually with one connection. '
        'Compare dates here to find the lowest fare.</p>'
    ),
}

# code, city, airport name
ORIGINS = [
    ('HEL', 'Helsinki', 'Helsinki-Vantaa'),
    ('TKU', 'Turku', 'Turku Airport'),
    ('TMP', 'Tampere', 'Tampere-Pirkkala'),
    ('OUL', 'Oulu', 'Oulu Airport'),
    ('STO', 'Stockholm', 'Stockholm Arlanda'),
    ('CPH', 'Copenhagen', 'Copenhagen Airport'),
    ('OSL', 'Oslo', 'Oslo Gardermoen'),
    ('TLL', 'Tallinn', 'Tallinn Airport'),
    ('RIX', 'Riga', 'Riga Airport'),
]


def slug(name):
    return name.lower().replace(' ', '-')


def head(title, desc, path, extra_ld, robots='index,follow', lang='en', alts=None, locale_override=None):
    url = SITE + path
    if alts is None:
        alts = [('en', url), ('x-default', url)]
    alt_html = ''.join('<link rel="alternate" hreflang="%s" href="%s" />' % (h, u) for h, u in alts)
    locale = locale_override or {'en': 'en_US', 'fi': 'fi_FI', 'sv': 'sv_SE', 'da': 'da_DK', 'nb': 'nb_NO'}[lang]
    ld = ''.join('<script type="application/ld+json">%s</script>' % json.dumps(b, ensure_ascii=False, separators=(',', ':')) for b in extra_ld)
    return (
        '<!DOCTYPE html>\n<html lang="%(lang)s">\n<head>\n'
        '<meta charset="UTF-8" /><meta name="viewport" content="width=device-width, initial-scale=1.0" />\n'
        '<title>%(t)s</title>\n<meta name="description" content="%(d)s" />\n'
        '<meta name="robots" content="%(r)s, max-image-preview:large" />\n'
        '<link rel="canonical" href="%(u)s" />\n'
        '<link rel="icon" href="/favicon.ico?v=lang108-20261203" sizes="any" /><link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png?v=lang108-20261203" /><link rel="icon" type="image/png" sizes="192x192" href="/assets/favicon-192.png?v=lang108-20261203" /><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v=lang108-20261203" />\n'
        '%(alt)s\n'
        '<meta property="og:type" content="website" /><meta property="og:site_name" content="GoVeTrip" /><meta property="og:locale" content="%(loc)s" />\n'
        '<meta property="og:title" content="%(t)s" /><meta property="og:description" content="%(d)s" />\n'
        '<meta property="og:url" content="%(u)s" /><meta property="og:image" content="%(s)s/assets/bangkok-skyline.jpg" />\n'
        '<meta name="twitter:card" content="summary_large_image" /><meta name="twitter:title" content="%(t)s" />\n'
        '<meta name="twitter:description" content="%(d)s" />\n'
        '<link rel="stylesheet" href="/styles.css?v=lang108-20261203" />\n%(ld)s\n</head>\n'
    ) % {'t': escape(title), 'd': escape(desc), 'r': robots, 'u': url, 's': SITE, 'ld': ld, 'lang': lang, 'alt': alt_html, 'loc': locale}


NAV = (
    '<header class="site-header"><div class="container nav-shell"><a class="brand" href="/index.html">'
    '<img src="/assets/gvt-logo-2.png" alt="GoVeTrip" width="165" height="44" /></a>'
    '<nav class="main-nav" aria-label="Main navigation"><a href="/flights/">Flights</a><a href="/hotels.html">Hotels</a>'
    '<a href="/cars.html">Car Rentals</a><a href="/packages.html">Package trips</a><a href="/stays.html">Holiday homes</a>'
    '<a href="/destinations/">Destinations</a><a href="/deals.html">Deals</a><a href="/about.html">About</a></nav>'
    '<a class="btn btn-primary" href="/index.html#search">Start searching</a></div></header>\n'
)
FOOT = (
    '<footer class="container" style="padding:32px 0;text-align:center"><p>'
    '<a href="/about.html">About</a> · <a href="/privacy.html">Privacy</a> · <a href="/terms.html">Terms</a> · '
    '<a href="/affiliate-disclosure.html">Affiliate disclosure</a> · <a href="/contact.html">Contact</a></p>'
    '<p>GoVeTrip compares offers from third-party partners and may earn a commission on bookings. Prices shown on partner sites change often.</p></footer>\n</body>\n</html>\n'
)


def breadcrumbs(items):
    return {
        '@context': 'https://schema.org', '@type': 'BreadcrumbList',
        'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + p} for i, (n, p) in enumerate(items)],
    }


def faq_ld(faqs):
    return {
        '@context': 'https://schema.org', '@type': 'FAQPage',
        'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs],
    }


def faq_html(faqs):
    return '<h2>Frequently asked questions</h2>' + ''.join('<h3>%s</h3><p>%s</p>' % (escape(q), escape(a)) for q, a in faqs)


HOTEL_COUNTRY = {d[1]: d[2] for d in DESTINATIONS}
HOTEL_COUNTRY.update({'Helsinki': 'Finland', 'Turku': 'Finland', 'Tampere': 'Finland', 'Oulu': 'Finland'})


def booking(city):
    # Hotellook (Travelpayouts) forwards to the booking partner with our marker; "City, Country" makes it land on the city, not an airport.
    place = city + (', ' + HOTEL_COUNTRY[city] if city in HOTEL_COUNTRY else '')
    return 'https://search.hotellook.com/hotels?destination=' + quote(place) + '&amp;marker=293373.seo'


def write(path, content):
    full = os.path.join(ROOT, path.lstrip('/').replace('/', os.sep))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    if full.endswith('.html') and '</body>' in content:
        content = content.replace('</body>', '<script defer src="/assistant.js?v=lang108-20261203"></script>\n</body>')
    with open(full, 'w', encoding='utf-8', newline='\n') as f:
        f.write(content)


def destination_page(d):
    code, name, country, best, highlights = d
    path = '/destinations/%s.html' % slug(name)
    title = 'Cheap Flights, Hotels & Car Rental in %s | GoVeTrip' % name
    desc = 'Plan a trip to %s, %s: compare flights, hotels and car rentals, see the best time to visit and what to do.' % (name, country)
    faqs = [
        ('When is the best time to visit %s?' % name, 'The best time to visit %s is %s.' % (name, best)),
        ('How do I find cheap flights to %s?' % name, 'Use the GoVeTrip price calendar to compare nearby dates, be flexible by a few days and book early. Prices change constantly, so check several departure airports.'),
        ('What is there to see in %s?' % name, 'Popular highlights in %s include %s.' % (name, highlights)),
    ]
    routes = ''.join(
        '<li><a href="/flights/%s-to-%s.html">Flights from %s to %s</a></li>' % (slug(o[1]), slug(name), o[1], name)
        for o in ORIGINS if o[1] != name)
    others = ''.join('<li><a href="/destinations/%s.html">%s</a></li>' % (slug(x[1]), x[1]) for x in DESTINATIONS if x[0] != code and x[2] == country) 
    body = (
        '<body>\n' + NAV +
        '<main class="legal-shell"><div class="container legal-card">'
        '<nav aria-label="Breadcrumb"><a href="/index.html">Home</a> › <a href="/destinations/">Destinations</a> › %(n)s</nav>'
        '<span class="eyebrow">%(c)s</span><h1>Travel to %(n)s: flights, hotels and car rental</h1>'
        '<p>%(n)s is one of the most popular city destinations in %(c)s, known for %(h)s. GoVeTrip helps you compare flights, hotels and car rentals from trusted partners in one place.</p>'
        '<p><a class="btn btn-primary" href="/index.html#search">Search flights to %(n)s</a> '
        '<a class="btn" href="%(b)s" target="_blank" rel="sponsored noopener">Find hotels in %(n)s</a></p>'
        '<h2>Best time to visit %(n)s</h2><p>%(best)s is generally the best period for a trip to %(n)s, with the most pleasant conditions for sightseeing.</p>'
        '<h2>Cheap flights to %(n)s</h2><p>Flight prices to %(n)s (%(code)s) vary by season and weekday. Compare departure airports and travel dates with the <a href="/index.html#search">price calendar</a> to find the lowest fares.</p>'
        '<ul>%(r)s</ul>'
        '<h2>Things to do in %(n)s</h2><p>Browse <a href="/things-to-do/%(s)s.html">tours, tickets and day trips in %(n)s</a>.</p>'
        '<h2>Hotels and car rental in %(n)s</h2><p>Compare <a href="%(b)s" target="_blank" rel="sponsored noopener">hotels in %(n)s</a> by price and location, or browse <a href="/cars.html">car rental options</a> for day trips beyond the city.</p>'
        '%(faq)s%(o)s</div></main>\n'
    ) % {
        'n': escape(name), 'c': escape(country), 'h': escape(highlights), 'b': booking(name), 'best': escape(best[0].upper() + best[1:]),
        'code': code, 'r': routes, 'faq': faq_html(faqs), 's': slug(name),
        'o': ('<h2>More destinations in %s</h2><ul>%s</ul>' % (escape(country), others)) if others else '',
    }
    ld = [
        breadcrumbs([('Home', '/'), ('Destinations', '/destinations/'), (name, path)]),
        {'@context': 'https://schema.org', '@type': 'TouristDestination', 'name': name, 'description': desc, 'url': SITE + path,
         'containedInPlace': {'@type': 'Country', 'name': country}},
        faq_ld(faqs),
    ]
    write(path, head(title, desc, path, ld) + body + FOOT)
    return path


def gyg(city, query):
    return ('https://www.getyourguide.com/s/?q=%s&partner_id=DQZTOID&travel_agent=1&cmp=share_to_earn'
            % (city + ' ' + query).replace(' ', '+'))


ACTIVITY_TYPES = [
    ('Guided city tours', 'city tour', 'A local guide gives you the main sights and the stories behind them, ideal for a first visit.'),
    ('Skip-the-line tickets', 'skip the line tickets', 'Pre-booked entry saves time at the most popular attractions and museums.'),
    ('Food and drink tours', 'food tour', 'Taste local specialities with a guide and discover neighbourhoods off the beaten path.'),
    ('Day trips', 'day trip', 'Reach nearby castles, coasts, villages and nature without arranging your own transport.'),
    ('Boat trips and cruises', 'boat tour', 'See the destination from the water, from short sightseeing cruises to sunset trips.'),
]


def things_page(d):
    code, name, country, best, highlights = d
    path = '/things-to-do/%s.html' % slug(name)
    title = 'Things to Do in %s: Tours, Tickets & Day Trips | GoVeTrip' % name
    desc = 'Find the best things to do in %s, %s: guided tours, skip-the-line tickets, day trips and food tours. Plan flights and hotels too.' % (name, country)
    faqs = [
        ('What are the best things to do in %s?' % name, 'Top highlights in %s include %s. Guided tours and pre-booked tickets make the most of your time.' % (name, highlights)),
        ('When is the best time to visit %s?' % name, 'The best time to visit %s is %s.' % (name, best)),
        ('Should I book tours and tickets in %s in advance?' % name, 'For popular attractions it is wise to book ahead, especially in high season, so you avoid queues and sold-out slots.'),
    ]
    cards = ''.join(
        '<li><strong><a href="%s" target="_blank" rel="sponsored noopener">%s in %s</a></strong><br>%s</li>'
        % (gyg(name, q), escape(t), escape(name), escape(txt)) for t, q, txt in ACTIVITY_TYPES)
    body = (
        '<body>\n' + NAV +
        '<main class="legal-shell"><div class="container legal-card">'
        '<nav aria-label="Breadcrumb"><a href="/index.html">Home</a> › <a href="/things-to-do/">Things to do</a> › %(n)s</nav>'
        '<span class="eyebrow">%(c)s</span><h1>Things to do in %(n)s</h1>'
        '<p>%(n)s is known for %(h)s. Here are the best ways to explore it, from guided tours to day trips, with trusted partner offers.</p>'
        '<p><a class="btn btn-primary" href="%(all)s" target="_blank" rel="sponsored noopener">See all activities in %(n)s</a></p>'
        '<h2>Popular activities in %(n)s</h2><ul>%(cards)s</ul>'
        '<h2>Plan your trip to %(n)s</h2><p>%(best)s is generally the best period to visit. '
        'Compare <a href="/flights/">flights</a>, <a href="%(b)s" target="_blank" rel="sponsored noopener">hotels in %(n)s</a> and '
        '<a href="/cars.html">car rental</a>, or read the <a href="/destinations/%(s)s.html">%(n)s travel guide</a>.</p>'
        '%(faq)s</div></main>\n'
    ) % {
        'n': escape(name), 'c': escape(country), 'h': escape(highlights), 'all': gyg(name, 'tours and activities'),
        'cards': cards, 'best': escape(best[0].upper() + best[1:]), 'b': booking(name), 's': slug(name), 'faq': faq_html(faqs),
    }
    ld = [
        breadcrumbs([('Home', '/'), ('Things to do', '/things-to-do/'), (name, path)]),
        {'@context': 'https://schema.org', '@type': 'TouristDestination', 'name': name, 'description': desc, 'url': SITE + path,
         'containedInPlace': {'@type': 'Country', 'name': country}},
        faq_ld(faqs),
    ]
    write(path, head(title, desc, path, ld, alts=things_alts(name)) + body + FOOT)
    return path


def things_alts(name):
    en = SITE + '/things-to-do/%s.html' % slug(name)
    return ([('en', en)] + [(TH_HREFLANG[l], SITE + '/%s/things-to-do/%s.html' % (l, slug(name))) for l in TH_LANGS] + [('x-default', en)])


def things_local_page(d, lang):
    code, name, country, best, highlights = d
    t = TH[lang]
    dn = city(name, lang) if lang in ('fi', 'sv', 'da', 'no') else name
    v = {'d': dn}
    path = '/%s/things-to-do/%s.html' % (lang, slug(name))
    title, desc = t['title'] % v, t['desc'] % v
    faqs = [(q % v, a % v) for q, a in t['faq']]
    idx = '/%s/index.html' % lang
    nav = ''.join('<a href="/%s/%s.html">%s</a>' % (lang, p, escape(n)) for p, n in zip(TH_PAGES, t['nav']))
    cards = ''.join(
        '<li><strong><a href="%s" target="_blank" rel="sponsored noopener">%s</a></strong><br>%s</li>'
        % (gyg(name, q), escape(t['link'] % {'a': a, 'd': dn}), escape(txt))
        for q, (a, txt) in zip(TH_QUERIES, t['acts']))
    body = (
        '<body>\n<header class="site-header"><div class="container nav-shell"><a class="brand" href="%(idx)s">'
        '<img src="/assets/gvt-logo-2.png" alt="GoVeTrip" width="165" height="44" /></a>'
        '<nav class="main-nav" aria-label="Main navigation">%(nav)s</nav>'
        '<a class="btn btn-primary" href="%(idx)s#search">%(start)s</a></div></header>\n'
        '<main class="legal-shell"><div class="container legal-card">'
        '<nav aria-label="Breadcrumb"><a href="%(idx)s">%(home)s</a> › <a href="/%(lang)s/things-to-do/">%(things)s</a> › %(n)s</nav>'
        '<h1>%(h1)s</h1><p>%(intro)s</p>'
        '<p><a class="btn btn-primary" href="%(all)s" target="_blank" rel="sponsored noopener">%(cta)s</a></p>'
        '<h2>%(acts_h)s</h2><ul>%(cards)s</ul>'
        '<h2>%(plan_h)s</h2><p><a href="/%(lang)s/flights.html">%(pf)s</a> · '
        '<a href="%(b)s" target="_blank" rel="sponsored noopener">%(ph)s</a> · <a href="/%(lang)s/cars.html">%(pc)s</a></p>'
        '<h2>%(faq_h)s</h2>%(faq)s</div></main>\n'
    ) % {
        'idx': idx, 'nav': nav, 'start': escape(t['start']), 'home': escape(t['home']), 'lang': lang, 'things': escape(t['things']),
        'n': escape(dn), 'h1': escape(t['h1'] % v), 'intro': escape(t['intro'] % v), 'all': gyg(name, 'tours and activities'),
        'cta': escape(t['cta'] % v), 'acts_h': escape(t['acts_h'] % v), 'cards': cards, 'plan_h': escape(t['plan_h'] % v),
        'pf': escape(t['plan_flights']), 'ph': escape(t['plan_hotels'] % v), 'pc': escape(t['plan_cars']), 'b': booking(name),
        'faq_h': escape(t['faq_h']), 'faq': ''.join('<h3>%s</h3><p>%s</p>' % (escape(q), escape(a)) for q, a in faqs),
    }
    foot = (
        '<footer class="container" style="padding:32px 0;text-align:center"><p>' +
        ' · '.join('<a href="/%s/%s.html">%s</a>' % (lang, p, escape(n)) for p, n in zip(TH_FOOT, t['foot'])) +
        '</p><p>%s</p></footer>\n</body>\n</html>\n' % escape(t['disclaimer'])
    )
    ld = [
        breadcrumbs([(t['home'], idx), (t['things'], '/%s/things-to-do/' % lang), (dn, path)]),
        {'@context': 'https://schema.org', '@type': 'TouristDestination', 'name': dn, 'description': desc, 'url': SITE + path,
         'containedInPlace': {'@type': 'Country', 'name': country}},
        faq_ld(faqs),
    ]
    write(path, head(title, desc, path, ld, lang=TH_HREFLANG[lang], alts=things_alts(name), locale_override=TH_LOCALE[lang]) + body + foot)
    return path


def things_local_hub(lang):
    t = TH[lang]
    path = '/%s/things-to-do/index.html' % lang
    idx = '/%s/index.html' % lang
    nav = ''.join('<a href="/%s/%s.html">%s</a>' % (lang, p, escape(n)) for p, n in zip(TH_PAGES, t['nav']))
    items = ''.join('<li><a href="/%s/things-to-do/%s.html">%s</a></li>' % (
        lang, slug(d[1]), escape(t['hub_link'] % {'d': city(d[1], lang) if lang in ('fi', 'sv', 'da', 'no') else d[1]})) for d in DESTINATIONS)
    body = (
        '<body>\n<header class="site-header"><div class="container nav-shell"><a class="brand" href="%(idx)s">'
        '<img src="/assets/gvt-logo-2.png" alt="GoVeTrip" width="165" height="44" /></a>'
        '<nav class="main-nav" aria-label="Main navigation">%(nav)s</nav><a class="btn btn-primary" href="%(idx)s#search">%(start)s</a></div></header>\n'
        '<main class="legal-shell"><div class="container legal-card"><nav aria-label="Breadcrumb"><a href="%(idx)s">%(home)s</a> › %(things)s</nav>'
        '<h1>%(h1)s</h1><p>%(intro)s</p><ul>%(items)s</ul></div></main>\n'
    ) % {'idx': idx, 'nav': nav, 'start': escape(t['start']), 'home': escape(t['home']), 'things': escape(t['things']),
         'h1': escape(t['hub_h1']), 'intro': escape(t['hub_intro']), 'items': items}
    foot = (
        '<footer class="container" style="padding:32px 0;text-align:center"><p>' +
        ' · '.join('<a href="/%s/%s.html">%s</a>' % (lang, p, escape(n)) for p, n in zip(TH_FOOT, t['foot'])) +
        '</p><p>%s</p></footer>\n</body>\n</html>\n' % escape(t['disclaimer'])
    )
    ld = [breadcrumbs([(t['home'], idx), (t['things'], path)])]
    alts = ([('en', SITE + '/things-to-do/')] + [(TH_HREFLANG[l], SITE + '/%s/things-to-do/' % l) for l in TH_LANGS] +
            [('x-default', SITE + '/things-to-do/')])
    write(path, head(t['hub_title'], t['hub_desc'], path, ld, lang=TH_HREFLANG[lang], alts=alts, locale_override=TH_LOCALE[lang]) + body + foot)
    return path


def route_page(o, d):
    ocode, ocity, oairport = o
    code, name, country, best, highlights = d
    path = '/flights/%s-to-%s.html' % (slug(ocity), slug(name))
    title = 'Cheap Flights %s to %s (%s–%s) | Compare Prices | GoVeTrip' % (ocity, name, ocode, code)
    desc = 'Compare flights from %s to %s. Find the cheapest dates with a flexible price calendar and book with trusted partners.' % (ocity, name)
    faqs = [
        ('How can I find cheap flights from %s to %s?' % (ocity, name), 'Compare several dates with the GoVeTrip price calendar, travel midweek if you can, and book a few weeks ahead. Fares change often.'),
        ('When is the best time to fly to %s?' % name, 'Pleasant weather in %s is typically %s; flights are often cheaper just outside peak holiday weeks.' % (name, best)),
        ('Which airport do I fly from in %s?' % ocity, 'Flights on this route usually depart from %s (%s).' % (oairport, ocode)),
    ]
    sibling_dest = [x for x in DESTINATIONS if x[0] != code and x[1] != ocity][:8]
    sibling_orig = [x for x in ORIGINS if x[0] != ocode and x[1] != name][:6]
    more = ''.join('<li><a href="/flights/%s-to-%s.html">Flights from %s to %s</a></li>' % (slug(ocity), slug(x[1]), ocity, x[1]) for x in sibling_dest)
    more += ''.join('<li><a href="/flights/%s-to-%s.html">Flights from %s to %s</a></li>' % (slug(x[1]), slug(name), x[1], name) for x in sibling_orig)
    body = (
        '<body>\n' + NAV +
        '<main class="legal-shell"><div class="container legal-card">'
        '<nav aria-label="Breadcrumb"><a href="/index.html">Home</a> › <a href="/flights/">Flights</a> › %(oc)s to %(n)s</nav>'
        '<span class="eyebrow">%(oa)s → %(code)s</span><h1>Cheap flights from %(oc)s to %(n)s</h1>'
        '<p>Looking for flights from %(oc)s (%(ocode)s) to %(n)s (%(code)s)? Use GoVeTrip to compare dates and prices, then continue to a trusted partner to book.</p>'
        '<p><a class="btn btn-primary" href="/results.html?service=flights&amp;from=%(ocode)s&amp;to=%(code)s&amp;tripType=round&amp;travelers=1">Search %(ocode)s → %(code)s flights</a></p>'
        '<h2>About the route</h2><p>%(n)s, %(c)s is known for %(h)s. The best time to go is %(best)s.</p>'
        '%(note)s%(facts)s'
        '<h2>Tips for cheaper flights from %(oc)s to %(n)s</h2><ul>'
        '<li>Compare several departure dates with the <a href="/index.html#search">price calendar</a>; fares can differ a lot from one day to the next.</li>'
        '<li>Midweek departures are often cheaper than Friday and Sunday flights.</li>'
        '<li>Check baggage rules before booking, because a low fare may not include a checked bag.</li>'
        '<li>Set a price alert in your GoVeTrip account and book when the fare drops.</li></ul>'
        '<h2>Plan the rest of your trip</h2><p><a href="/destinations/%(ns)s.html">%(n)s travel guide</a> · '
        '<a href="%(b)s" target="_blank" rel="sponsored noopener">Hotels in %(n)s</a> · <a href="/cars.html">Car rental</a></p>'
        '%(faq)s<h2>Related routes</h2><ul>%(more)s</ul></div></main>\n'
    ) % {
        'oc': escape(ocity), 'oa': escape(oairport), 'ocode': ocode, 'n': escape(name), 'code': code, 'c': escape(country),
        'h': escape(highlights), 'best': escape(best), 'b': booking(name), 'ns': slug(name), 'faq': faq_html(faqs), 'more': more,
        'note': ROUTE_NOTES.get((ocode, code), ''),
        'facts': facts_html('en', ocode, code, ocity, name, '/results.html'),
    }
    ld = [
        breadcrumbs([('Home', '/'), ('Flights', '/flights/'), ('%s to %s' % (ocity, name), path)]),
        faq_ld(faqs),
    ]
    write(path, head(title, desc, path, ld, alts=route_alts(ocode, ocity, name, path)) + body + FOOT)
    return path


def route_alts(ocode, ocity, name, path):
    url = SITE + path
    alts = [('en', url)]
    for lang in ORIGIN_LANGS.get(ocode, []):
        alts.append((HREFLANG[lang], SITE + local_path(lang, ocity, name, slug)))
    alts.append(('x-default', url))
    return alts


def local_route_page(o, d, lang):
    ocode, ocity, oairport = o
    code, name, country, best, highlights = d
    t = TEXT[lang]
    path = local_path(lang, ocity, name, slug)
    en_path = '/flights/%s-to-%s.html' % (slug(ocity), slug(name))
    v = {'o': city(ocity, lang), 'd': city(name, lang), 'oc': ocode, 'dc': code, 'oa': oairport, 'idx': t['index']}
    title, desc = t['title'] % v, t['desc'] % v
    faqs = [(q % v, a % v) for q, a in t['faq']]
    sib = [x for x in DESTINATIONS if x[0] != code and x[1] != ocity][:8]
    more = ''.join('<li><a href="%s">%s</a></li>' % (local_path(lang, ocity, x[1], slug), escape(t['rel_link'] % {'o': v['o'], 'x': city(x[1], lang)})) for x in sib)
    tips = ''.join('<li>%s</li>' % (s % v) for s in t['tip_list'])
    nav = ''.join('<a href="%s">%s</a>' % (h, escape(n)) for n, h in t['nav'])
    body = (
        '<body>\n<header class="site-header"><div class="container nav-shell"><a class="brand" href="%(idx)s">'
        '<img src="/assets/gvt-logo-2.png" alt="GoVeTrip" width="165" height="44" /></a>'
        '<nav class="main-nav" aria-label="Main navigation">%(nav)s</nav>'
        '<a class="btn btn-primary" href="%(idx)s#search">%(start)s</a></div></header>\n'
        '<main class="legal-shell"><div class="container legal-card">'
        '<nav aria-label="Breadcrumb"><a href="%(idx)s">%(home)s</a> › <a href="/%(lang)s/flights/">%(fl)s</a> › %(o)s–%(d)s</nav>'
        '<span class="eyebrow">%(oa)s → %(dc)s</span><h1>%(h1)s</h1><p>%(intro)s</p>'
        '<p><a class="btn btn-primary" href="/%(lang)s/results.html?service=flights&amp;from=%(oc)s&amp;to=%(dc)s&amp;tripType=round&amp;travelers=1">%(cta)s</a></p>'
        '%(facts)s<h2>%(tips_h)s</h2><ul>%(tips)s</ul>'
        '<h2>%(plan)s</h2><p><a href="%(b)s" target="_blank" rel="sponsored noopener">%(hotels)s</a> · <a href="/%(lang)s/cars.html">%(cars)s</a></p>'
        '<h2>%(faq_h)s</h2>%(faq)s<h2>%(rel_h)s</h2><ul>%(more)s</ul></div></main>\n'
    ) % {
        'idx': t['index'], 'oc': ocode, 'nav': nav, 'start': escape(t['start']), 'home': escape(t['home']), 'lang': lang, 'fl': escape(t['flights']),
        'o': escape(v['o']), 'd': escape(v['d']), 'oa': escape(oairport), 'dc': code, 'h1': escape(t['h1'] % v), 'intro': escape(t['intro'] % v),
        'facts': facts_html(lang, ocode, code, v['o'], v['d'], '/%s/results.html' % lang),
        'cta': escape(t['cta'] % v), 'tips_h': escape(t['tips'] % v), 'tips': tips, 'plan': escape(t['plan']),
        'b': booking(name), 'hotels': escape(t['hotels'] % v), 'cars': escape(t['cars']), 'faq_h': escape(t['faq_h']),
        'faq': ''.join('<h3>%s</h3><p>%s</p>' % (escape(q), escape(a)) for q, a in faqs), 'rel_h': escape(t['related']), 'more': more,
    }
    foot = (
        '<footer class="container" style="padding:32px 0;text-align:center"><p>' + ' · '.join('<a href="%s">%s</a>' % (h, escape(n)) for n, h in t['foot']) +
        '</p><p>%s</p></footer>\n</body>\n</html>\n' % escape(t['disclaimer'])
    )
    ld = [breadcrumbs([(t['home'], t['index']), (t['flights'], '/%s/flights/' % lang), ('%s–%s' % (v['o'], v['d']), path)]), faq_ld(faqs)]
    alts = [('en', SITE + en_path)] + [(HREFLANG[l], SITE + local_path(l, ocity, name, slug)) for l in ORIGIN_LANGS[ocode]] + [('x-default', SITE + en_path)]
    write(path, head(title, desc, path, ld, lang=HREFLANG[lang], alts=alts) + body + foot)
    return path


def local_hub(lang, links):
    t = TEXT[lang]
    path = '/%s/flights/index.html' % lang
    items = ''.join('<li><a href="%s">%s</a></li>' % (p, escape(n)) for p, n in links)
    nav = ''.join('<a href="%s">%s</a>' % (h, escape(n)) for n, h in t['nav'])
    body = (
        '<body>\n<header class="site-header"><div class="container nav-shell"><a class="brand" href="%(idx)s">'
        '<img src="/assets/gvt-logo-2.png" alt="GoVeTrip" width="165" height="44" /></a>'
        '<nav class="main-nav" aria-label="Main navigation">%(nav)s</nav><a class="btn btn-primary" href="%(idx)s#search">%(start)s</a></div></header>\n'
        '<main class="legal-shell"><div class="container legal-card"><nav aria-label="Breadcrumb"><a href="%(idx)s">%(home)s</a> › %(fl)s</nav>'
        '<h1>%(h1)s</h1><p>%(intro)s</p><ul>%(items)s</ul></div></main>\n'
    ) % {'idx': t['index'], 'nav': nav, 'start': escape(t['start']), 'home': escape(t['home']), 'fl': escape(t['flights']),
         'h1': escape(t['hub_h1']), 'intro': escape(t['hub_intro']), 'items': items}
    foot = (
        '<footer class="container" style="padding:32px 0;text-align:center"><p>' + ' · '.join('<a href="%s">%s</a>' % (h, escape(n)) for n, h in t['foot']) +
        '</p><p>%s</p></footer>\n</body>\n</html>\n' % escape(t['disclaimer'])
    )
    ld = [breadcrumbs([(t['home'], t['index']), (t['flights'], path)])]
    alts = [('en', SITE + '/flights/'), (HREFLANG[lang], SITE + path), ('x-default', SITE + '/flights/')]
    write(path, head(t['hub_title'], t['hub_desc'], path, ld, lang=HREFLANG[lang], alts=alts) + body + foot)
    return path
    items = ''.join('<li><a href="%s">%s</a></li>' % (p, escape(t)) for p, t in links)
    body = (
        '<body>\n' + NAV + '<main class="legal-shell"><div class="container legal-card">'
        '<nav aria-label="Breadcrumb"><a href="/index.html">Home</a> › %s</nav><h1>%s</h1><p>%s</p><ul>%s</ul></div></main>\n' % (crumb, escape(h1), escape(intro), items))
    ld = [breadcrumbs([('Home', '/'), (crumb, path)])]
    write(path, head(title, desc, path, ld) + body + FOOT)


def hub(path, title, desc, h1, intro, links, crumb, alts=None):
    items = ''.join('<li><a href="%s">%s</a></li>' % (p, escape(t)) for p, t in links)
    body = (
        '<body>\n' + NAV + '<main class="legal-shell"><div class="container legal-card">'
        '<nav aria-label="Breadcrumb"><a href="/index.html">Home</a> › %s</nav><h1>%s</h1><p>%s</p><ul>%s</ul></div></main>\n' % (crumb, escape(h1), escape(intro), items))
    ld = [breadcrumbs([('Home', '/'), (crumb, path)])]
    write(path, head(title, desc, path, ld, alts=alts) + body + FOOT)


def market_route_page(mk, o, d):
    m = MARKETS[mk]
    ocode, ocity, oairport = o
    code, name, country, best, highlights = d
    path = '/%s/flights/%s-to-%s.html' % (mk, slug(ocity), slug(name))
    v = {'o': ocity, 'n': name, 'trip': m['trip']}
    title = 'Cheap Flights from %s to %s (%s–%s) | GoVeTrip' % (ocity, name, ocode, code)
    desc = 'Compare flights from %s to %s in %s. Find the cheapest dates with a flexible price calendar and book with trusted partners.' % (ocity, name, m['currency'])
    faqs = [
        (m['faq'] % v, m['faq_a'] % v),
        ('When is the best time to visit %s?' % name, 'The best time to visit %s is %s.' % (name, best)),
        ('Which airport do I fly from in %s?' % ocity, 'Flights on this route usually depart from %s (%s).' % (oairport, ocode)),
    ]
    tips = ''.join('<li>%s</li>' % (t % v) for t in m['tips'])
    sib = [x for x in DESTINATIONS if x[0] != code and x[2] != m['country']][:8]
    more = ''.join('<li><a href="/%s/flights/%s-to-%s.html">Flights from %s to %s</a></li>' % (mk, slug(ocity), slug(x[1]), ocity, x[1]) for x in sib)
    more += ''.join('<li><a href="/%s/flights/%s-to-%s.html">Flights from %s to %s</a></li>' % (mk, slug(x[1]), slug(name), x[1], name)
                    for x in m['origins'] if x[0] != ocode)
    body = (
        '<body>\n' + NAV +
        '<main class="legal-shell"><div class="container legal-card">'
        '<nav aria-label="Breadcrumb"><a href="/index.html">Home</a> › <a href="/%(mk)s/flights/">Flights from the %(lab)s</a> › %(oc)s to %(n)s</nav>'
        '<span class="eyebrow">%(oa)s → %(code)s</span><h1>Cheap flights from %(oc)s to %(n)s</h1>'
        '<p>%(intro)s</p>'
        '<p><a class="btn btn-primary" href="/results.html?service=flights&amp;from=%(ocode)s&amp;to=%(code)s&amp;tripType=round&amp;travelers=1">Search %(ocode)s → %(code)s flights</a></p>'
        '<h2>Why visit %(n)s</h2><p>%(n)s, %(c)s is known for %(h)s. The best time to go is %(best)s.</p>'
        '%(facts)s<h2>Tips for cheaper flights from %(oc)s to %(n)s</h2><ul>%(tips)s</ul>'
        '<h2>Plan the rest of your trip</h2><p><a href="/destinations/%(ns)s.html">%(n)s travel guide</a> · '
        '<a href="%(b)s" target="_blank" rel="sponsored noopener">Hotels in %(n)s</a> · <a href="/cars.html">Car rental</a></p>'
        '%(faq)s<h2>Related routes</h2><ul>%(more)s</ul></div></main>\n'
    ) % {
        'mk': mk, 'lab': escape(m['label']) if m['label'] != 'United Kingdom' else 'UK', 'oc': escape(ocity), 'oa': escape(oairport), 'ocode': ocode,
        'n': escape(name), 'code': code, 'c': escape(country), 'h': escape(highlights), 'best': escape(best),
        'intro': escape(m['intro'] % v), 'tips': tips, 'ns': slug(name), 'b': booking(name), 'faq': faq_html(faqs), 'more': more,
        'facts': facts_html('en', ocode, code, ocity, name, '/results.html'),
    }
    ld = [breadcrumbs([('Home', '/'), ('Flights from the %s' % m['label'], '/%s/flights/' % mk), ('%s to %s' % (ocity, name), path)]), faq_ld(faqs)]
    write(path, head(title, desc, path, ld, lang=m['hreflang'], alts=[(m['hreflang'], SITE + path)], locale_override=m['locale']) + body + FOOT)
    return path


def market_hub(mk, links):
    m = MARKETS[mk]
    path = '/%s/flights/index.html' % mk
    title = 'Cheap Flights from the %s to Europe and Beyond | GoVeTrip' % m['label']
    desc = 'Compare flights from %s to popular city destinations in %s. Choose your departure city and find the cheapest dates.' % (
        ', '.join(o[1] for o in m['origins'][:3]), m['currency'])
    items = ''.join('<li><a href="%s">%s</a></li>' % (p, escape(t)) for p, t in links)
    body = (
        '<body>\n' + NAV + '<main class="legal-shell"><div class="container legal-card">'
        '<nav aria-label="Breadcrumb"><a href="/index.html">Home</a> › Flights from the %s</nav>'
        '<h1>Flights from the %s</h1><p>Pick a route to compare prices in %s and find the cheapest dates for your next %s.</p><ul>%s</ul></div></main>\n'
        % (escape(m['label']), escape(m['label']), escape(m['currency']), m['trip'], items))
    ld = [breadcrumbs([('Home', '/'), ('Flights from the %s' % m['label'], path)])]
    alts = [(x['hreflang'], SITE + '/%s/flights/index.html' % k) for k, x in MARKETS.items()] + [('x-default', SITE + '/flights/')]
    write(path, head(title, desc, path, ld, lang=m['hreflang'], alts=alts, locale_override=m['locale']) + body + FOOT)
    return path


def sitemap(name, urls):
    rows = ''.join('  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>\n' % (SITE, u, TODAY) for u in urls)
    write('/' + name, '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + rows + '</urlset>\n')


def main():
    for sub in ('destinations', 'flights', 'things-to-do') + tuple(l + '/things-to-do' for l in TH_LANGS) + tuple(l + '/flights' for l in TEXT) + tuple(k + '/flights' for k in MARKETS):
        shutil.rmtree(os.path.join(ROOT, sub.replace('/', os.sep)), ignore_errors=True)
    dest_paths = [destination_page(d) for d in DESTINATIONS]
    things_paths = [things_page(d) for d in DESTINATIONS]
    things_local = [things_local_hub(l) for l in TH_LANGS] + [things_local_page(d, l) for l in TH_LANGS for d in DESTINATIONS]
    route_paths = [route_page(o, d) for o in ORIGINS for d in DESTINATIONS if d[1] != o[1]]
    local_paths = {lang: [] for lang in TEXT}
    local_links = {lang: [] for lang in TEXT}
    for o in ORIGINS:
        for lang in ORIGIN_LANGS.get(o[0], []):
            for d in DESTINATIONS:
                if d[1] != o[1]:
                    p = local_route_page(o, d, lang)
                    local_paths[lang].append(p)
                    local_links[lang].append((p, TEXT[lang]['rel_link'] % {'o': city(o[1], lang), 'x': city(d[1], lang)}))
    hub_paths = [local_hub(lang, local_links[lang]) for lang in TEXT]
    market_paths = []
    for mk, m in MARKETS.items():
        links = []
        for o in m['origins']:
            for d in DESTINATIONS:
                if d[2] != m['country']:
                    p = market_route_page(mk, o, d)
                    market_paths.append(p)
                    links.append((p, 'Flights from %s to %s' % (o[1], d[1])))
        market_paths.append(market_hub(mk, links))
    hub('/destinations/index.html', 'Travel Destinations: Guides, Flights & Hotels | GoVeTrip',
        'Browse popular city break destinations in Europe and beyond with travel tips, flights and hotel links.',
        'Travel destinations', 'Explore popular city destinations and compare flights, hotels and car rentals.',
        [(p, 'Travel to ' + d[1]) for p, d in zip(dest_paths, DESTINATIONS)], 'Destinations')
    hub('/things-to-do/index.html', 'Things to Do: Tours, Tickets & Day Trips | GoVeTrip',
        'Find tours, skip-the-line tickets, food tours and day trips in popular city break destinations.',
        'Things to do', 'Pick a destination to see popular tours, tickets and day trips.',
        [(p, 'Things to do in ' + d[1]) for p, d in zip(things_paths, DESTINATIONS)], 'Things to do',
        alts=[('en', SITE + '/things-to-do/')] + [(TH_HREFLANG[l], SITE + '/%s/things-to-do/' % l) for l in TH_LANGS] + [('x-default', SITE + '/things-to-do/')])
    hub_alts = [('en', SITE + '/flights/')] + [(HREFLANG[l], SITE + '/%s/flights/index.html' % l) for l in TEXT] + [('x-default', SITE + '/flights/')]
    hub('/flights/index.html', 'Cheap Flights by Route | GoVeTrip',
        'Compare cheap flights from Helsinki, Stockholm, Copenhagen, Oslo and more to popular European destinations.',
        'Flights by route', 'Pick your departure city to see popular routes.',
        [(p, 'Flights ' + p.split('/')[-1][:-5].replace('-to-', ' to ').title()) for p in route_paths] +
        [('/%s/flights/' % k, 'Flights from the ' + MARKETS[k]['label']) for k in MARKETS], 'Flights', alts=hub_alts)
    static = ['/', '/hotels.html', '/cars.html', '/packages.html', '/stays.html', '/deals.html', '/explore.html', '/about.html',
              '/contact.html', '/privacy.html', '/terms.html', '/affiliate-disclosure.html']
    sitemap('sitemap-pages.xml', static + ['/destinations/', '/flights/', '/things-to-do/'])
    sitemap('sitemap-destinations.xml', dest_paths)
    sitemap('sitemap-things-to-do.xml', things_paths + things_local)
    sitemap('sitemap-flights.xml', route_paths)
    sitemap('sitemap-local-flights.xml', hub_paths + [p for l in TEXT for p in local_paths[l]])
    sitemap('sitemap-markets.xml', market_paths)
    idx = ''.join('  <sitemap><loc>%s/%s</loc><lastmod>%s</lastmod></sitemap>\n' % (SITE, n, TODAY)
                  for n in ('sitemap-pages.xml', 'sitemap-destinations.xml', 'sitemap-things-to-do.xml', 'sitemap-flights.xml', 'sitemap-local-flights.xml', 'sitemap-markets.xml', 'sitemap-languages.xml'))
    write('/sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + idx + '</sitemapindex>\n')
    print('destinations: %d, routes: %d, local routes: %d' % (len(dest_paths), len(route_paths), sum(len(v) for v in local_paths.values())))


if __name__ == '__main__':
    main()
