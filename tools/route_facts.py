"""Route facts (distance, rough flight time) and month-by-month search links for the route landing pages."""
import datetime
import math
from html import escape

COORDS = {
    'PAR': (48.86, 2.35), 'LON': (51.51, -0.13), 'BCN': (41.39, 2.17), 'ROM': (41.90, 12.50), 'AMS': (52.37, 4.90),
    'BER': (52.52, 13.40), 'MAD': (40.42, -3.70), 'LIS': (38.72, -9.14), 'PRG': (50.08, 14.44), 'VIE': (48.21, 16.37),
    'CPH': (55.68, 12.57), 'STO': (59.33, 18.07), 'TLL': (59.44, 24.75), 'RIX': (56.95, 24.11), 'WAW': (52.23, 21.01),
    'ATH': (37.98, 23.73), 'IST': (41.01, 28.98), 'DUB': (53.35, -6.26), 'BUD': (47.50, 19.04), 'MIL': (45.46, 9.19),
    'OSL': (59.91, 10.75), 'BRU': (50.85, 4.35), 'ZRH': (47.38, 8.54), 'MUC': (48.14, 11.58), 'FRA': (50.11, 8.68),
    'HAM': (53.55, 9.99), 'KRK': (50.06, 19.94), 'VNO': (54.69, 25.28), 'EDI': (55.95, -3.19), 'MAN': (53.48, -2.24),
    'NCE': (43.70, 7.27), 'VCE': (45.44, 12.32), 'FLR': (43.77, 11.26), 'PMI': (39.57, 2.65), 'AGP': (36.72, -4.42),
    'TFS': (28.29, -16.63), 'LPA': (27.93, -15.39), 'DXB': (25.20, 55.27), 'NYC': (40.71, -74.01), 'BKK': (13.76, 100.50),
    'HEL': (60.17, 24.94), 'TKU': (60.45, 22.27), 'TMP': (61.50, 23.76), 'OUL': (65.01, 25.47),
    'LAX': (34.05, -118.24), 'CHI': (41.88, -87.63), 'MIA': (25.76, -80.19), 'BOS': (42.36, -71.06), 'SFO': (37.77, -122.42),
    'BHX': (52.48, -1.90), 'GLA': (55.86, -4.25), 'SYD': (-33.87, 151.21), 'MEL': (-37.81, 144.96), 'BNE': (-27.47, 153.03),
    'PER': (-31.95, 115.86),
}

MONTHS = {
    'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
    'fi': ['tammikuu', 'helmikuu', 'maaliskuu', 'huhtikuu', 'toukokuu', 'kesäkuu', 'heinäkuu', 'elokuu', 'syyskuu', 'lokakuu', 'marraskuu', 'joulukuu'],
    'sv': ['januari', 'februari', 'mars', 'april', 'maj', 'juni', 'juli', 'augusti', 'september', 'oktober', 'november', 'december'],
    'da': ['januar', 'februar', 'marts', 'april', 'maj', 'juni', 'juli', 'august', 'september', 'oktober', 'november', 'december'],
    'no': ['januar', 'februar', 'mars', 'april', 'mai', 'juni', 'juli', 'august', 'september', 'oktober', 'november', 'desember'],
}

TEXT = {
    'en': {
        'h': 'Route facts: %(o)s to %(d)s',
        'p': 'The straight-line distance between %(o)s and %(d)s is about %(km)s km. A nonstop flight, where one is offered, usually takes roughly %(t)s. Flights with a connection take longer.',
        'mh': 'Check %(o)s to %(d)s prices by month',
        'mp': 'Pick a month to compare fares for a 7-day round trip:',
        'hm': '%(h)d h %(m)02d min', 'h_only': '%(h)d h', 'sep': ',',
    },
    'fi': {
        'h': 'Reitin tiedot: %(o)s–%(d)s',
        'p': 'Linnuntie-etäisyys kohteiden %(o)s ja %(d)s välillä on noin %(km)s km. Suora lento, jos sellainen on tarjolla, kestää yleensä noin %(t)s. Vaihdollinen lento kestää pidempään.',
        'mh': 'Tarkista reitin %(o)s–%(d)s hinnat kuukausittain',
        'mp': 'Valitse kuukausi ja vertaile hintoja 7 päivän edestakaiselle matkalle:',
        'hm': '%(h)d t %(m)02d min', 'h_only': '%(h)d t', 'sep': '\u00a0',
    },
    'sv': {
        'h': 'Fakta om rutten: %(o)s–%(d)s',
        'p': 'Fågelvägen mellan %(o)s och %(d)s är cirka %(km)s km. Ett direktflyg, om det finns, tar vanligtvis ungefär %(t)s. Flyg med mellanlandning tar längre tid.',
        'mh': 'Se priser %(o)s–%(d)s månad för månad',
        'mp': 'Välj en månad och jämför priser för en 7 dagars tur och retur:',
        'hm': '%(h)d tim %(m)02d min', 'h_only': '%(h)d tim', 'sep': '\u00a0',
    },
    'da': {
        'h': 'Fakta om ruten: %(o)s–%(d)s',
        'p': 'Luftlinjen mellem %(o)s og %(d)s er cirka %(km)s km. En direkte flyvning, hvis der findes en, varer som regel omkring %(t)s. Fly med mellemlanding tager længere tid.',
        'mh': 'Se priser %(o)s–%(d)s måned for måned',
        'mp': 'Vælg en måned og sammenlign priser for en 7 dages tur-retur:',
        'hm': '%(h)d t %(m)02d min', 'h_only': '%(h)d t', 'sep': '.',
    },
    'no': {
        'h': 'Fakta om ruten: %(o)s–%(d)s',
        'p': 'Luftlinjen mellom %(o)s og %(d)s er omtrent %(km)s km. Et direktefly, hvis det finnes, tar vanligvis omtrent %(t)s. Fly med mellomlanding tar lengre tid.',
        'mh': 'Se priser %(o)s–%(d)s måned for måned',
        'mp': 'Velg en måned og sammenlign priser for en 7 dagers tur-retur:',
        'hm': '%(h)d t %(m)02d min', 'h_only': '%(h)d t', 'sep': '\u00a0',
    },
}


def distance_km(a, b):
    la1, lo1 = map(math.radians, COORDS[a])
    la2, lo2 = map(math.radians, COORDS[b])
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def facts_html(lang, ocode, dcode, oname, dname, results_path, today=None):
    t = TEXT[lang]
    km = distance_km(ocode, dcode)
    minutes = int(round((km / 830.0 + 0.5) * 60 / 5.0)) * 5
    h, m = divmod(minutes, 60)
    dur = (t['hm'] if m else t['h_only']) % {'h': h, 'm': m}
    km_r = int(round(km / 10.0)) * 10 if km >= 100 else int(round(km))
    km_s = format(km_r, ',').replace(',', t['sep'])
    v = {'o': oname, 'd': dname, 'km': km_s, 't': dur}
    out = '<h2>%s</h2><p>%s</p>' % (escape(t['h'] % v), escape(t['p'] % v))
    today = today or datetime.date.today()
    items = []
    y, mo = today.year, today.month
    for _ in range(6):
        mo += 1
        if mo > 12:
            mo, y = 1, y + 1
        dep = datetime.date(y, mo, 15)
        ret = dep + datetime.timedelta(days=7)
        href = '%s?service=flights&amp;from=%s&amp;to=%s&amp;departure=%s&amp;return=%s&amp;tripType=round&amp;travelers=1' % (results_path, ocode, dcode, dep.isoformat(), ret.isoformat())
        label = '%s %d' % (MONTHS[lang][mo - 1], y)
        items.append('<li><a href="%s">%s</a></li>' % (href, escape(label[0].upper() + label[1:])))
    out += '<h2>%s</h2><p>%s</p><ul>%s</ul>' % (escape(t['mh'] % v), escape(t['mp']), ''.join(items))
    return out
