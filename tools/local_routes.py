"""Localized (fi / sv / da / no) flight-route landing pages, built by build_seo_pages.py."""
from html import escape

# Origin airport code -> language of the local landing pages
ORIGIN_LANG = {'HEL': 'fi', 'TKU': 'fi', 'TMP': 'fi', 'OUL': 'fi', 'STO': 'sv', 'CPH': 'da', 'OSL': 'no'}
# Every language that has local pages for an origin (Copenhagen is also searched in Swedish, e.g. from Malmö)
ORIGIN_LANGS = {k: [v] for k, v in ORIGIN_LANG.items()}
ORIGIN_LANGS['CPH'] = ['da', 'sv']
HREFLANG = {'fi': 'fi', 'sv': 'sv', 'da': 'da', 'no': 'nb'}

# English city name -> local names (fi, sv, da, no)
CITY = {
    'Paris': ('Pariisi', 'Paris', 'Paris', 'Paris'),
    'London': ('Lontoo', 'London', 'London', 'London'),
    'Rome': ('Rooma', 'Rom', 'Rom', 'Roma'),
    'Lisbon': ('Lissabon', 'Lissabon', 'Lissabon', 'Lisboa'),
    'Prague': ('Praha', 'Prag', 'Prag', 'Praha'),
    'Copenhagen': ('Kööpenhamina', 'Köpenhamn', 'København', 'København'),
    'Stockholm': ('Tukholma', 'Stockholm', 'Stockholm', 'Stockholm'),
    'Tallinn': ('Tallinna', 'Tallinn', 'Tallinn', 'Tallinn'),
    'Riga': ('Riika', 'Riga', 'Riga', 'Riga'),
    'Warsaw': ('Varsova', 'Warszawa', 'Warszawa', 'Warszawa'),
    'Athens': ('Ateena', 'Aten', 'Athen', 'Athen'),
    'Milan': ('Milano', 'Milano', 'Milano', 'Milano'),
    'Brussels': ('Bryssel', 'Bryssel', 'Bruxelles', 'Brussel'),
    'Zurich': ('Zurich', 'Zürich', 'Zürich', 'Zürich'),
    'Krakow': ('Krakova', 'Kraków', 'Kraków', 'Kraków'),
    'Vilnius': ('Vilna', 'Vilnius', 'Vilnius', 'Vilnius'),
    'Nice': ('Nizza', 'Nice', 'Nice', 'Nice'),
    'Venice': ('Venetsia', 'Venedig', 'Venedig', 'Venezia'),
    'Florence': ('Firenze', 'Florens', 'Firenze', 'Firenze'),
    'Tenerife': ('Teneriffa', 'Teneriffa', 'Tenerife', 'Tenerife'),
    'Vienna': ('Wien', 'Wien', 'Wien', 'Wien'),
    'Berlin': ('Berliini', 'Berlin', 'Berlin', 'Berlin'),
}
LANG_INDEX = {'fi': 0, 'sv': 1, 'da': 2, 'no': 3}


def city(name, lang):
    entry = CITY.get(name)
    return entry[LANG_INDEX[lang]] if entry else name


TEXT = {
    'fi': {
        'home': 'Etusivu', 'flights': 'Lennot',
        'nav': [('Lennot', '/fi/flights/'), ('Hotellit', '/fi/hotels.html'), ('Autonvuokraus', '/fi/cars.html'),
                ('Pakettimatkat', '/fi/packages.html'), ('Loma-asunnot', '/fi/stays.html'), ('Tarjoukset', '/fi/deals.html'),
                ('Tietoa meistä', '/fi/about.html')],
        'start': 'Aloita haku', 'index': '/fi/index.html',
        'title': 'Halvat lennot %(o)s–%(d)s (%(oc)s–%(dc)s) | Vertaa hintoja | GoVeTrip',
        'desc': 'Vertaa lentoja reitillä %(o)s–%(d)s. Löydä halvimmat päivät joustavalla hintakalenterilla ja varaa luotettavan kumppanin kautta.',
        'h1': 'Halvat lennot %(o)s–%(d)s',
        'intro': 'Etsitkö lentoja reitillä %(o)s (%(oc)s) – %(d)s (%(dc)s)? GoVeTrip vertailee päivät ja hinnat, ja varaus tehdään luotettavan kumppanin kautta.',
        'cta': 'Hae lennot %(oc)s–%(dc)s',
        'tips': 'Vinkit halvempiin lentoihin reitille %(o)s–%(d)s',
        'tip_list': [
            'Vertaile eri lähtöpäiviä <a href="%(idx)s#search">hintakalenterilla</a>; hinnat voivat vaihdella paljon päivästä toiseen.',
            'Viikon keskipäivien lennot ovat usein edullisempia kuin perjantain ja sunnuntain lennot.',
            'Tarkista matkatavarasäännöt ennen varausta, sillä edullisessa hinnassa ei aina ole ruumaan menevää laukkua.',
            'Aseta hintahälytys GoVeTrip-tilillesi ja varaa, kun hinta laskee.'],
        'plan': 'Suunnittele loppumatka', 'hotels': 'Hotellit: %(d)s', 'cars': 'Autonvuokraus',
        'faq_h': 'Usein kysytyt kysymykset',
        'faq': [
            ('Miten löydän halvat lennot reitille %(o)s–%(d)s?', 'Vertaile useita päiviä GoVeTrip-hintakalenterilla, matkusta mahdollisuuksien mukaan viikon keskellä ja varaa muutama viikko etukäteen. Hinnat vaihtelevat usein.'),
            ('Miltä lentoasemalta lennot reitillä %(o)s–%(d)s lähtevät?', 'Lennot lähtevät yleensä lentoasemalta %(oa)s (%(oc)s).'),
            ('Voinko vertailla myös hotelleja ja vuokra-autoja kohteessa %(d)s?', 'Kyllä. GoVeTrip vertailee lentojen lisäksi hotelleja, autonvuokrausta ja pakettimatkoja yhdessä paikassa.')],
        'related': 'Muita reittejä', 'rel_link': 'Lennot %(o)s–%(x)s',
        'hub_title': 'Halvat lennot Suomesta: reitit ja hinnat | GoVeTrip',
        'hub_desc': 'Vertaa halpoja lentoja Helsingistä, Turusta, Tampereelta ja Oulusta suosittuihin kohteisiin Euroopassa ja sen ulkopuolella.',
        'hub_h1': 'Halvat lennot Suomesta', 'hub_intro': 'Valitse reitti ja vertaa lentojen hintoja.',
        'foot': [('Tietoa meistä', '/fi/about.html'), ('Tietosuoja', '/fi/privacy.html'), ('Käyttöehdot', '/fi/terms.html'),
                 ('Kumppanuusilmoitus', '/fi/affiliate-disclosure.html'), ('Yhteystiedot', '/fi/contact.html')],
        'disclaimer': 'GoVeTrip vertailee kolmansien osapuolten tarjouksia ja voi saada palkkion varauksista. Hinnat vaihtelevat usein kumppanien sivuilla.',
    },
    'sv': {
        'home': 'Startsida', 'flights': 'Flyg',
        'nav': [('Flyg', '/sv/flights/'), ('Hotell', '/sv/hotels.html'), ('Hyrbil', '/sv/cars.html'),
                ('Paketresor', '/sv/packages.html'), ('Semesterboende', '/sv/stays.html'), ('Erbjudanden', '/sv/deals.html'),
                ('Om oss', '/sv/about.html')],
        'start': 'Börja söka', 'index': '/sv/index.html',
        'title': 'Billiga flyg %(o)s–%(d)s (%(oc)s–%(dc)s) | Jämför priser | GoVeTrip',
        'desc': 'Jämför flyg %(o)s–%(d)s. Hitta de billigaste datumen med en flexibel priskalender och boka via en pålitlig partner.',
        'h1': 'Billiga flyg %(o)s–%(d)s',
        'intro': 'Letar du efter flyg mellan %(o)s (%(oc)s) och %(d)s (%(dc)s)? GoVeTrip jämför datum och priser, och du bokar hos en pålitlig partner.',
        'cta': 'Sök flyg %(oc)s–%(dc)s',
        'tips': 'Tips för billigare flyg %(o)s–%(d)s',
        'tip_list': [
            'Jämför flera avresedatum i <a href="%(idx)s#search">priskalendern</a>; priserna kan skilja sig mycket från dag till dag.',
            'Flyg mitt i veckan är ofta billigare än flyg på fredagar och söndagar.',
            'Kontrollera bagagereglerna innan du bokar, eftersom ett lågt pris inte alltid inkluderar incheckat bagage.',
            'Skapa ett prislarm i ditt GoVeTrip-konto och boka när priset sjunker.'],
        'plan': 'Planera resten av resan', 'hotels': 'Hotell i %(d)s', 'cars': 'Hyrbil',
        'faq_h': 'Vanliga frågor',
        'faq': [
            ('Hur hittar jag billiga flyg %(o)s–%(d)s?', 'Jämför flera datum med GoVeTrips priskalender, res gärna mitt i veckan och boka några veckor i förväg. Priserna ändras ofta.'),
            ('Från vilken flygplats avgår flygen %(o)s–%(d)s?', 'Flygen avgår vanligtvis från %(oa)s (%(oc)s).'),
            ('Kan jag jämföra hotell och hyrbilar i %(d)s också?', 'Ja. GoVeTrip jämför förutom flyg även hotell, hyrbil och paketresor på ett ställe.')],
        'related': 'Fler rutter', 'rel_link': 'Flyg %(o)s–%(x)s',
        'hub_title': 'Billiga flyg från Stockholm: rutter och priser | GoVeTrip',
        'hub_desc': 'Jämför billiga flyg från Stockholm till populära resmål i Europa och resten av världen.',
        'hub_h1': 'Billiga flyg från Stockholm', 'hub_intro': 'Välj rutt och jämför flygpriser.',
        'foot': [('Om oss', '/sv/about.html'), ('Integritet', '/sv/privacy.html'), ('Villkor', '/sv/terms.html'),
                 ('Affiliateinformation', '/sv/affiliate-disclosure.html'), ('Kontakt', '/sv/contact.html')],
        'disclaimer': 'GoVeTrip jämför erbjudanden från tredje parter och kan få provision på bokningar. Priserna ändras ofta hos partnerna.',
    },
    'da': {
        'home': 'Forside', 'flights': 'Fly',
        'nav': [('Fly', '/da/flights/'), ('Hoteller', '/da/hotels.html'), ('Billeje', '/da/cars.html'),
                ('Pakkerejser', '/da/packages.html'), ('Feriebolig', '/da/stays.html'), ('Tilbud', '/da/deals.html'),
                ('Om os', '/da/about.html')],
        'start': 'Start søgning', 'index': '/da/index.html',
        'title': 'Billige fly %(o)s–%(d)s (%(oc)s–%(dc)s) | Sammenlign priser | GoVeTrip',
        'desc': 'Sammenlign fly %(o)s–%(d)s. Find de billigste datoer med en fleksibel priskalender og book hos en pålidelig partner.',
        'h1': 'Billige fly %(o)s–%(d)s',
        'intro': 'Leder du efter fly fra %(o)s (%(oc)s) til %(d)s (%(dc)s)? GoVeTrip sammenligner datoer og priser, og du booker hos en pålidelig partner.',
        'cta': 'Søg fly %(oc)s–%(dc)s',
        'tips': 'Tips til billigere fly %(o)s–%(d)s',
        'tip_list': [
            'Sammenlign flere afrejsedatoer i <a href="%(idx)s#search">priskalenderen</a>; priserne kan variere meget fra dag til dag.',
            'Fly midt på ugen er ofte billigere end fly fredag og søndag.',
            'Tjek bagagereglerne, før du booker, da en lav pris ikke altid inkluderer indchecket bagage.',
            'Opret en prisalarm på din GoVeTrip-konto, og book, når prisen falder.'],
        'plan': 'Planlæg resten af rejsen', 'hotels': 'Hoteller i %(d)s', 'cars': 'Billeje',
        'faq_h': 'Ofte stillede spørgsmål',
        'faq': [
            ('Hvordan finder jeg billige fly %(o)s–%(d)s?', 'Sammenlign flere datoer med GoVeTrips priskalender, rejs gerne midt på ugen, og book et par uger i forvejen. Priserne ændrer sig ofte.'),
            ('Fra hvilken lufthavn afgår flyene %(o)s–%(d)s?', 'Flyene afgår normalt fra %(oa)s (%(oc)s).'),
            ('Kan jeg også sammenligne hoteller og lejebiler i %(d)s?', 'Ja. GoVeTrip sammenligner ud over fly også hoteller, billeje og pakkerejser ét sted.')],
        'related': 'Flere ruter', 'rel_link': 'Fly %(o)s–%(x)s',
        'hub_title': 'Billige fly fra København: ruter og priser | GoVeTrip',
        'hub_desc': 'Sammenlign billige fly fra København til populære destinationer i Europa og resten af verden.',
        'hub_h1': 'Billige fly fra København', 'hub_intro': 'Vælg rute og sammenlign flypriser.',
        'foot': [('Om os', '/da/about.html'), ('Privatliv', '/da/privacy.html'), ('Vilkår', '/da/terms.html'),
                 ('Affiliate-oplysning', '/da/affiliate-disclosure.html'), ('Kontakt', '/da/contact.html')],
        'disclaimer': 'GoVeTrip sammenligner tilbud fra tredjeparter og kan modtage provision på bookinger. Priserne ændrer sig ofte hos partnerne.',
    },
    'no': {
        'home': 'Forside', 'flights': 'Fly',
        'nav': [('Fly', '/no/flights/'), ('Hoteller', '/no/hotels.html'), ('Leiebil', '/no/cars.html'),
                ('Pakkereiser', '/no/packages.html'), ('Feriebolig', '/no/stays.html'), ('Tilbud', '/no/deals.html'),
                ('Om oss', '/no/about.html')],
        'start': 'Start søket', 'index': '/no/index.html',
        'title': 'Billige fly %(o)s–%(d)s (%(oc)s–%(dc)s) | Sammenlign priser | GoVeTrip',
        'desc': 'Sammenlign fly %(o)s–%(d)s. Finn de billigste datoene med en fleksibel priskalender og bestill hos en pålitelig partner.',
        'h1': 'Billige fly %(o)s–%(d)s',
        'intro': 'Leter du etter fly fra %(o)s (%(oc)s) til %(d)s (%(dc)s)? GoVeTrip sammenligner datoer og priser, og du bestiller hos en pålitelig partner.',
        'cta': 'Søk fly %(oc)s–%(dc)s',
        'tips': 'Tips for billigere fly %(o)s–%(d)s',
        'tip_list': [
            'Sammenlign flere avreisedatoer i <a href="%(idx)s#search">priskalenderen</a>; prisene kan variere mye fra dag til dag.',
            'Fly midt i uken er ofte billigere enn fly på fredager og søndager.',
            'Sjekk bagasjereglene før du bestiller, siden en lav pris ikke alltid inkluderer innsjekket bagasje.',
            'Opprett en prisvarsling på GoVeTrip-kontoen din, og bestill når prisen faller.'],
        'plan': 'Planlegg resten av reisen', 'hotels': 'Hoteller i %(d)s', 'cars': 'Leiebil',
        'faq_h': 'Vanlige spørsmål',
        'faq': [
            ('Hvordan finner jeg billige fly %(o)s–%(d)s?', 'Sammenlign flere datoer med GoVeTrips priskalender, reis gjerne midt i uken, og bestill noen uker i forveien. Prisene endrer seg ofte.'),
            ('Fra hvilken flyplass går flyene %(o)s–%(d)s?', 'Flyene går vanligvis fra %(oa)s (%(oc)s).'),
            ('Kan jeg også sammenligne hoteller og leiebiler i %(d)s?', 'Ja. GoVeTrip sammenligner i tillegg til fly også hoteller, leiebil og pakkereiser på ett sted.')],
        'related': 'Flere ruter', 'rel_link': 'Fly %(o)s–%(x)s',
        'hub_title': 'Billige fly fra Oslo: ruter og priser | GoVeTrip',
        'hub_desc': 'Sammenlign billige fly fra Oslo til populære reisemål i Europa og resten av verden.',
        'hub_h1': 'Billige fly fra Oslo', 'hub_intro': 'Velg rute og sammenlign flyprisene.',
        'foot': [('Om oss', '/no/about.html'), ('Personvern', '/no/privacy.html'), ('Vilkår', '/no/terms.html'),
                 ('Affiliate-opplysning', '/no/affiliate-disclosure.html'), ('Kontakt', '/no/contact.html')],
        'disclaimer': 'GoVeTrip sammenligner tilbud fra tredjeparter og kan motta provisjon på bestillinger. Prisene endrer seg ofte hos partnerne.',
    },
}


def local_path(lang, oname, dname, slug):
    return '/%s/flights/%s-to-%s.html' % (lang, slug(oname), slug(dname))
