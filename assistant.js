(function () {
  'use strict';
  if (window.__gvtAssistant) return;
  window.__gvtAssistant = true;

  var LANGS = ['fi', 'sv', 'da', 'no', 'de', 'es', 'fr', 'it', 'nl', 'pl', 'pt'];
  var raw = (document.documentElement.lang || 'en').toLowerCase().slice(0, 2);
  if (raw === 'nb' || raw === 'nn') raw = 'no';
  var lang = LANGS.indexOf(raw) >= 0 ? raw : 'en';
  var pre = lang === 'en' ? '' : '/' + lang;
  var DEFAULT_FROM = { fi: 'HEL', sv: 'STO', da: 'CPH', no: 'OSL' }[lang] || '';

  var TX = {
    en: { btn: 'Ask GoVeTrip', title: 'Travel assistant', hello: 'Hi! Tell me where you want to go and I will set up the right search. For example: "Flights from London to Barcelona in June".', ph: 'Type your question…', chips: ['Flights from London to Barcelona', 'Hotel in Rome', 'Things to do in Paris'], askFrom: 'Where are you flying from? Type a city or airport, e.g. London.', flText: 'Here is your search: {a} → {b}. Dates are estimated; you can change them on the results page.', flBtn: 'Search flights {a} → {b}', hoText: 'Here are hotels in {c}.', hoBtn: 'Hotels in {c}', caText: 'Compare rental cars:', caBtn: 'Rental cars', thText: 'Here are ideas for {c}.', thBtn: 'Things to do in {c}', alText: 'You can set a price alert in your account. We email you when the cheapest flight of the month drops.', alBtn: 'Create a price alert', dealBtn: 'See deals', hoAsk: 'Tell me the city and I will open the hotel search, or open the hotel page:', hoGen: 'Open hotels', thGen: 'Things to do', help: 'I did not quite get that. Tell me a destination, e.g. "flights to Stockholm", or pick one below.', disc: 'Prices are shown by our partners on the results page. I am a guide, not a booking agent.', send: 'Send', close: 'Close' },
    fi: { btn: 'Kysy GoVeTripiltä', title: 'Matka-avustaja', hello: 'Hei! Kerro, minne haluat matkustaa, niin avaan sopivan haun. Esimerkiksi: "Lennot Helsingistä Barcelonaan kesäkuussa".', ph: 'Kirjoita kysymyksesi…', chips: ['Lennot Helsingistä Barcelonaan', 'Hotelli Roomassa', 'Mitä tehdä Pariisissa'], askFrom: 'Mistä lähdet? Kirjoita kaupunki tai lentokenttä, esim. Helsinki.', flText: 'Tässä hakusi: {a} → {b}. Päivät on arvioitu, voit muuttaa ne tuloksissa.', flBtn: 'Hae lennot {a} → {b}', hoText: 'Tässä hotellit: {c}.', hoBtn: 'Hotellit: {c}', caText: 'Vertaa vuokra-autoja:', caBtn: 'Vuokra-autot', thText: 'Tässä vinkit: {c}.', thBtn: 'Tekemistä: {c}', alText: 'Voit asettaa hintahälytyksen tililläsi. Saat sähköpostia, kun kuun halvin lento halpenee.', alBtn: 'Luo hintahälytys', dealBtn: 'Katso tarjoukset', hoAsk: 'Kerro kaupunki, niin avaan hotellihaun. Tai avaa hotellisivu:', hoGen: 'Avaa hotellit', thGen: 'Tekemistä', help: 'En ihan ymmärtänyt. Kerro kohde, esim. "lennot Tukholmaan", tai valitse alta.', disc: 'Hinnat näkyvät kumppaneidemme hakutuloksissa. Olen opas, en varausvälittäjä.', send: 'Lähetä', close: 'Sulje' },
    sv: { btn: 'Fråga GoVeTrip', title: 'Reseassistent', hello: 'Hej! Berätta vart du vill resa så öppnar jag rätt sökning. Till exempel: "Flyg från Stockholm till Barcelona i juni".', ph: 'Skriv din fråga…', chips: ['Flyg från Stockholm till Barcelona', 'Hotell i Rom', 'Vad kan man göra i Paris'], askFrom: 'Varifrån flyger du? Skriv en stad eller flygplats, t.ex. Stockholm.', flText: 'Här är din sökning: {a} → {b}. Datumen är uppskattade och kan ändras i resultaten.', flBtn: 'Sök flyg {a} → {b}', hoText: 'Här är hotell i {c}.', hoBtn: 'Hotell i {c}', caText: 'Jämför hyrbilar:', caBtn: 'Hyrbilar', thText: 'Här är tips för {c}.', thBtn: 'Att göra i {c}', alText: 'Du kan skapa en prisbevakning i ditt konto. Vi mejlar när månadens billigaste flyg blir billigare.', alBtn: 'Skapa prisbevakning', dealBtn: 'Se erbjudanden', hoAsk: 'Berätta staden så öppnar jag hotellsökningen, eller öppna hotellsidan:', hoGen: 'Öppna hotell', thGen: 'Att göra', help: 'Jag förstod inte riktigt. Skriv en destination, t.ex. "flyg till Stockholm", eller välj nedan.', disc: 'Priserna visas av våra partners i sökresultaten. Jag är en guide, inte en bokningsförmedlare.', send: 'Skicka', close: 'Stäng' },
    da: { btn: 'Spørg GoVeTrip', title: 'Rejseassistent', hello: 'Hej! Fortæl, hvor du vil hen, så åbner jeg den rigtige søgning. For eksempel: "Fly fra København til Barcelona i juni".', ph: 'Skriv dit spørgsmål…', chips: ['Fly fra København til Barcelona', 'Hotel i Rom', 'Ting at lave i Paris'], askFrom: 'Hvor flyver du fra? Skriv en by eller lufthavn, f.eks. København.', flText: 'Her er din søgning: {a} → {b}. Datoerne er anslåede og kan ændres i resultaterne.', flBtn: 'Søg fly {a} → {b}', hoText: 'Her er hoteller i {c}.', hoBtn: 'Hoteller i {c}', caText: 'Sammenlign lejebiler:', caBtn: 'Lejebiler', thText: 'Her er tips til {c}.', thBtn: 'Ting at lave i {c}', alText: 'Du kan oprette en prisalarm på din konto. Vi sender en e-mail, når månedens billigste fly bliver billigere.', alBtn: 'Opret prisalarm', dealBtn: 'Se tilbud', hoAsk: 'Fortæl byen, så åbner jeg hotelsøgningen, eller åbn hotelsiden:', hoGen: 'Åbn hoteller', thGen: 'Ting at lave', help: 'Jeg forstod ikke helt. Skriv en destination, f.eks. "fly til Stockholm", eller vælg nedenfor.', disc: 'Priserne vises af vores partnere i søgeresultaterne. Jeg er en guide, ikke en bookingformidler.', send: 'Send', close: 'Luk' },
    no: { btn: 'Spør GoVeTrip', title: 'Reiseassistent', hello: 'Hei! Fortell hvor du vil reise, så åpner jeg riktig søk. For eksempel: "Fly fra Oslo til Barcelona i juni".', ph: 'Skriv spørsmålet ditt…', chips: ['Fly fra Oslo til Barcelona', 'Hotell i Roma', 'Ting å gjøre i Paris'], askFrom: 'Hvor flyr du fra? Skriv en by eller flyplass, f.eks. Oslo.', flText: 'Her er søket ditt: {a} → {b}. Datoene er anslått og kan endres i resultatene.', flBtn: 'Søk fly {a} → {b}', hoText: 'Her er hoteller i {c}.', hoBtn: 'Hoteller i {c}', caText: 'Sammenlign leiebiler:', caBtn: 'Leiebiler', thText: 'Her er tips for {c}.', thBtn: 'Ting å gjøre i {c}', alText: 'Du kan opprette et prisvarsel på kontoen din. Vi sender e-post når månedens billigste fly blir billigere.', alBtn: 'Opprett prisvarsel', dealBtn: 'Se tilbud', hoAsk: 'Fortell byen, så åpner jeg hotellsøket, eller åpne hotellsiden:', hoGen: 'Åpne hoteller', thGen: 'Ting å gjøre', help: 'Jeg forsto ikke helt. Skriv en destinasjon, f.eks. "fly til Stockholm", eller velg under.', disc: 'Prisene vises av partnerne våre i søkeresultatene. Jeg er en guide, ikke en bookingformidler.', send: 'Send', close: 'Lukk' },
    de: { btn: 'GoVeTrip fragen', title: 'Reiseassistent', hello: 'Hallo! Sag mir, wohin du reisen möchtest, und ich öffne die passende Suche. Zum Beispiel: "Flüge von Berlin nach Barcelona im Juni".', ph: 'Frage eingeben…', chips: ['Flüge von Berlin nach Barcelona', 'Hotel in Rom', 'Was kann man in Paris machen'], askFrom: 'Von wo fliegst du? Gib eine Stadt oder einen Flughafen ein, z. B. Berlin.', flText: 'Hier ist deine Suche: {a} → {b}. Die Daten sind geschätzt und lassen sich in den Ergebnissen ändern.', flBtn: 'Flüge suchen {a} → {b}', hoText: 'Hier sind Hotels in {c}.', hoBtn: 'Hotels in {c}', caText: 'Mietwagen vergleichen:', caBtn: 'Mietwagen', thText: 'Hier sind Ideen für {c}.', thBtn: 'Aktivitäten in {c}', alText: 'Du kannst in deinem Konto einen Preisalarm setzen. Wir mailen dir, wenn der günstigste Flug des Monats billiger wird.', alBtn: 'Preisalarm erstellen', dealBtn: 'Angebote ansehen', hoAsk: 'Nenne die Stadt, dann öffne ich die Hotelsuche, oder öffne die Hotelseite:', hoGen: 'Hotels öffnen', thGen: 'Aktivitäten', help: 'Das habe ich nicht ganz verstanden. Nenne ein Ziel, z. B. "Flüge nach Stockholm", oder wähle unten.', disc: 'Preise werden von unseren Partnern in den Ergebnissen angezeigt. Ich bin ein Wegweiser, kein Buchungsvermittler.', send: 'Senden', close: 'Schließen' },
    es: { btn: 'Pregunta a GoVeTrip', title: 'Asistente de viaje', hello: '¡Hola! Dime adónde quieres viajar y abro la búsqueda adecuada. Por ejemplo: "Vuelos de Madrid a Barcelona en junio".', ph: 'Escribe tu pregunta…', chips: ['Vuelos de Madrid a Barcelona', 'Hotel en Roma', 'Qué hacer en París'], askFrom: '¿Desde dónde vuelas? Escribe una ciudad o aeropuerto, p. ej. Madrid.', flText: 'Aquí tienes tu búsqueda: {a} → {b}. Las fechas son estimadas y puedes cambiarlas en los resultados.', flBtn: 'Buscar vuelos {a} → {b}', hoText: 'Aquí tienes hoteles en {c}.', hoBtn: 'Hoteles en {c}', caText: 'Compara coches de alquiler:', caBtn: 'Coches de alquiler', thText: 'Aquí tienes ideas para {c}.', thBtn: 'Qué hacer en {c}', alText: 'Puedes crear una alerta de precio en tu cuenta. Te escribimos cuando baje el vuelo más barato del mes.', alBtn: 'Crear alerta de precio', dealBtn: 'Ver ofertas', hoAsk: 'Dime la ciudad y abro la búsqueda de hoteles, o abre la página de hoteles:', hoGen: 'Abrir hoteles', thGen: 'Qué hacer', help: 'No lo he entendido del todo. Dime un destino, p. ej. "vuelos a Estocolmo", o elige abajo.', disc: 'Los precios los muestran nuestros socios en los resultados. Soy una guía, no un agente de reservas.', send: 'Enviar', close: 'Cerrar' },
    fr: { btn: 'Demander à GoVeTrip', title: 'Assistant voyage', hello: 'Bonjour ! Dites-moi où vous voulez aller et j\'ouvre la bonne recherche. Par exemple : "Vols de Paris à Barcelone en juin".', ph: 'Écrivez votre question…', chips: ['Vols de Paris à Barcelone', 'Hôtel à Rome', 'Que faire à Londres'], askFrom: 'D\'où partez-vous ? Écrivez une ville ou un aéroport, p. ex. Paris.', flText: 'Voici votre recherche : {a} → {b}. Les dates sont estimées et modifiables dans les résultats.', flBtn: 'Chercher des vols {a} → {b}', hoText: 'Voici des hôtels à {c}.', hoBtn: 'Hôtels à {c}', caText: 'Comparez les voitures de location :', caBtn: 'Voitures de location', thText: 'Voici des idées pour {c}.', thBtn: 'Que faire à {c}', alText: 'Vous pouvez créer une alerte de prix dans votre compte. Nous vous écrivons quand le vol le moins cher du mois baisse.', alBtn: 'Créer une alerte de prix', dealBtn: 'Voir les offres', hoAsk: 'Dites-moi la ville et j\'ouvre la recherche d\'hôtels, ou ouvrez la page des hôtels :', hoGen: 'Ouvrir les hôtels', thGen: 'Que faire', help: 'Je n\'ai pas bien compris. Indiquez une destination, p. ex. "vols pour Stockholm", ou choisissez ci-dessous.', disc: 'Les prix sont affichés par nos partenaires dans les résultats. Je suis un guide, pas un agent de réservation.', send: 'Envoyer', close: 'Fermer' },
    it: { btn: 'Chiedi a GoVeTrip', title: 'Assistente di viaggio', hello: 'Ciao! Dimmi dove vuoi andare e apro la ricerca giusta. Ad esempio: "Voli da Milano a Barcellona a giugno".', ph: 'Scrivi la tua domanda…', chips: ['Voli da Milano a Barcellona', 'Hotel a Roma', 'Cosa fare a Parigi'], askFrom: 'Da dove parti? Scrivi una città o un aeroporto, ad es. Milano.', flText: 'Ecco la tua ricerca: {a} → {b}. Le date sono stimate e puoi modificarle nei risultati.', flBtn: 'Cerca voli {a} → {b}', hoText: 'Ecco gli hotel a {c}.', hoBtn: 'Hotel a {c}', caText: 'Confronta le auto a noleggio:', caBtn: 'Auto a noleggio', thText: 'Ecco alcune idee per {c}.', thBtn: 'Cosa fare a {c}', alText: 'Puoi creare un avviso di prezzo nel tuo account. Ti scriviamo quando scende il volo più economico del mese.', alBtn: 'Crea avviso di prezzo', dealBtn: 'Vedi le offerte', hoAsk: 'Dimmi la città e apro la ricerca hotel, oppure apri la pagina degli hotel:', hoGen: 'Apri hotel', thGen: 'Cosa fare', help: 'Non ho capito bene. Dimmi una destinazione, ad es. "voli per Stoccolma", o scegli qui sotto.', disc: 'I prezzi sono mostrati dai nostri partner nei risultati. Sono una guida, non un agente di prenotazione.', send: 'Invia', close: 'Chiudi' },
    nl: { btn: 'Vraag GoVeTrip', title: 'Reisassistent', hello: 'Hoi! Vertel waar je heen wilt en ik open de juiste zoekopdracht. Bijvoorbeeld: "Vluchten van Amsterdam naar Barcelona in juni".', ph: 'Typ je vraag…', chips: ['Vluchten van Amsterdam naar Barcelona', 'Hotel in Rome', 'Wat te doen in Parijs'], askFrom: 'Waar vlieg je vandaan? Typ een stad of luchthaven, bijv. Amsterdam.', flText: 'Dit is je zoekopdracht: {a} → {b}. De data zijn geschat en kun je in de resultaten wijzigen.', flBtn: 'Zoek vluchten {a} → {b}', hoText: 'Hier zijn hotels in {c}.', hoBtn: 'Hotels in {c}', caText: 'Vergelijk huurauto\'s:', caBtn: 'Huurauto\'s', thText: 'Hier zijn ideeën voor {c}.', thBtn: 'Wat te doen in {c}', alText: 'Je kunt een prijsalert instellen in je account. We mailen je als de goedkoopste vlucht van de maand daalt.', alBtn: 'Prijsalert maken', dealBtn: 'Bekijk aanbiedingen', hoAsk: 'Noem de stad en ik open de hotelzoekopdracht, of open de hotelpagina:', hoGen: 'Hotels openen', thGen: 'Wat te doen', help: 'Dat snapte ik niet helemaal. Noem een bestemming, bijv. "vluchten naar Stockholm", of kies hieronder.', disc: 'Prijzen worden door onze partners getoond in de resultaten. Ik ben een gids, geen boekingsagent.', send: 'Verstuur', close: 'Sluiten' },
    pl: { btn: 'Zapytaj GoVeTrip', title: 'Asystent podróży', hello: 'Cześć! Powiedz, dokąd chcesz jechać, a otworzę odpowiednie wyszukiwanie. Na przykład: "Loty z Warszawy do Barcelony w czerwcu".', ph: 'Wpisz pytanie…', chips: ['Loty z Warszawy do Barcelony', 'Hotel w Rzymie', 'Co zobaczyć w Paryżu'], askFrom: 'Skąd lecisz? Wpisz miasto lub lotnisko, np. Warszawa.', flText: 'Oto Twoje wyszukiwanie: {a} → {b}. Daty są szacunkowe i możesz je zmienić w wynikach.', flBtn: 'Szukaj lotów {a} → {b}', hoText: 'Oto hotele: {c}.', hoBtn: 'Hotele: {c}', caText: 'Porównaj wynajem aut:', caBtn: 'Wynajem aut', thText: 'Oto pomysły: {c}.', thBtn: 'Co robić: {c}', alText: 'Możesz ustawić alert cenowy na koncie. Napiszemy, gdy najtańszy lot miesiąca stanieje.', alBtn: 'Utwórz alert cenowy', dealBtn: 'Zobacz oferty', hoAsk: 'Podaj miasto, a otworzę wyszukiwanie hoteli, albo otwórz stronę hoteli:', hoGen: 'Otwórz hotele', thGen: 'Co robić', help: 'Nie do końca zrozumiałem. Podaj cel, np. "loty do Sztokholmu", albo wybierz poniżej.', disc: 'Ceny pokazują nasi partnerzy w wynikach. Jestem przewodnikiem, nie pośrednikiem rezerwacji.', send: 'Wyślij', close: 'Zamknij' },
    pt: { btn: 'Pergunte ao GoVeTrip', title: 'Assistente de viagem', hello: 'Olá! Diga-me para onde quer viajar e abro a pesquisa certa. Por exemplo: "Voos de Lisboa para Barcelona em junho".', ph: 'Escreva a sua pergunta…', chips: ['Voos de Lisboa para Barcelona', 'Hotel em Roma', 'O que fazer em Paris'], askFrom: 'De onde parte? Escreva uma cidade ou aeroporto, p. ex. Lisboa.', flText: 'Aqui está a sua pesquisa: {a} → {b}. As datas são estimadas e pode alterá-las nos resultados.', flBtn: 'Pesquisar voos {a} → {b}', hoText: 'Aqui estão hotéis em {c}.', hoBtn: 'Hotéis em {c}', caText: 'Compare carros de aluguer:', caBtn: 'Carros de aluguer', thText: 'Aqui ficam ideias para {c}.', thBtn: 'O que fazer em {c}', alText: 'Pode criar um alerta de preço na sua conta. Enviamos e-mail quando o voo mais barato do mês baixar.', alBtn: 'Criar alerta de preço', dealBtn: 'Ver ofertas', hoAsk: 'Diga a cidade e abro a pesquisa de hotéis, ou abra a página de hotéis:', hoGen: 'Abrir hotéis', thGen: 'O que fazer', help: 'Não percebi bem. Diga um destino, p. ex. "voos para Estocolmo", ou escolha abaixo.', disc: 'Os preços são mostrados pelos nossos parceiros nos resultados. Sou um guia, não um agente de reservas.', send: 'Enviar', close: 'Fechar' }
  };
  var t = TX[lang];

  var PLACES = [
    ['PAR', 'Paris', 'paris|pariis|parigi|parijs|paryz', 1],
    ['LON', 'London', 'london|lontoo|londres|londra|londyn|londen', 1],
    ['BCN', 'Barcelona', 'barcelona|barca\\b', 1],
    ['ROM', 'Rome', 'rome\\b|rooma|roma\\b|rom\\b|rzym', 1],
    ['AMS', 'Amsterdam', 'amsterdam', 1],
    ['BER', 'Berlin', 'berlin|berliini', 1],
    ['MAD', 'Madrid', 'madrid', 1],
    ['LIS', 'Lisbon', 'lisbon|lissabon|lisboa|lisbonne|lisbona|lizbona', 1],
    ['PRG', 'Prague', 'prag|praha|prague|praga', 1],
    ['VIE', 'Vienna', 'vienna|wien|vienne|viena|wieden|wenen|wena', 1],
    ['CPH', 'Copenhagen', 'copenhag|kopenhag|koopenh|kobenhavn|kopenhavn|copenhague|copenaghen', 1],
    ['STO', 'Stockholm', 'stockholm|tukholma|estocolmo|stoccolma|stokholm|sztokholm', 1],
    ['TLL', 'Tallinn', 'tallinn|tallin', 1],
    ['RIX', 'Riga', 'riga\\b|riika|ryga', 1],
    ['WAW', 'Warsaw', 'warsaw|warschau|warszaw|varsova|varsovia|varsavia|varsovie', 1],
    ['ATH', 'Athens', 'athens|ateena|athen\\b|atenas|atene|athenes|ateny', 1],
    ['IST', 'Istanbul', 'istanbul|konstantin', 1],
    ['DUB', 'Dublin', 'dublin', 1],
    ['BUD', 'Budapest', 'budapest', 1],
    ['MIL', 'Milan', 'milan|milano|mailand|milao|mediolan|milaan', 1],
    ['OSL', 'Oslo', 'oslo', 1],
    ['BRU', 'Brussels', 'brussels|bryssel|bruxelles|brussel|brusel|bruselas|bruxelas', 1],
    ['ZRH', 'Zurich', 'zurich|zuerich|zurych|zurigo|zurique', 1],
    ['MUC', 'Munich', 'munich|munchen|muenchen|munique|monaco di|monachium', 1],
    ['FRA', 'Frankfurt', 'frankfurt', 1],
    ['HAM', 'Hamburg', 'hamburg', 1],
    ['KRK', 'Krakow', 'krakow|krakova|cracovia|cracovie|krakau|krakov', 1],
    ['VNO', 'Vilnius', 'vilnius|vilna|vilnia|wilno', 1],
    ['EDI', 'Edinburgh', 'edinburgh|edinburg', 1],
    ['MAN', 'Manchester', 'manchester', 1],
    ['NCE', 'Nice', 'nice\\b|nizza|nicea', 1],
    ['VCE', 'Venice', 'venice|venetsia|venedig|venecia|venezia|venise|wenecj|veneza|venetie', 1],
    ['FLR', 'Florence', 'florence|firenze|florenz|florencia|florencj|florenca', 1],
    ['PMI', 'Palma', 'palma|mallorca|majorca', 1],
    ['AGP', 'Malaga', 'malaga', 1],
    ['TFS', 'Tenerife', 'tenerife', 1],
    ['LPA', 'Gran Canaria', 'gran canaria|las palmas', 1],
    ['DXB', 'Dubai', 'dubai', 1],
    ['NYC', 'New York', 'new york|nyc|nueva york|nova iorque|nowy jork', 1],
    ['BKK', 'Bangkok', 'bangkok', 1],
    ['HEL', 'Helsinki', 'helsin|helsingf', 0],
    ['TKU', 'Turku', 'turku', 0],
    ['TMP', 'Tampere', 'tampere|tammerf', 0],
    ['OUL', 'Oulu', 'oulu', 0]
  ].map(function (p) {
    return { code: p[0], name: p[1], en: p[1], re: new RegExp('(^|[^a-z])(?:' + p[2] + ')'), page: !!p[3], slug: p[1].toLowerCase().replace(/ /g, '-') };
  });

  if (lang === 'fi') {
    var FI = { Paris: 'Pariisi', London: 'Lontoo', Rome: 'Rooma', Lisbon: 'Lissabon', Prague: 'Praha', Vienna: 'Wien', Copenhagen: 'Kööpenhamina', Stockholm: 'Tukholma', Riga: 'Riika', Warsaw: 'Varsova', Athens: 'Ateena', Milan: 'Milano', Brussels: 'Bryssel', Zurich: 'Zürich', Munich: 'München', Krakow: 'Krakova', Vilnius: 'Vilna', Venice: 'Venetsia', Florence: 'Firenze', Berlin: 'Berliini' };
    PLACES.forEach(function (p) { if (FI[p.name]) p.name = FI[p.name]; });
  }

  var MONTHS = [
    'jan|tammi', 'feb|helmi|febr', 'mar|maalis|marz|marzo|maart|marzec', 'apr|huhti|abril', 'may|mai|touko|mayo|maj|maio|mei|mag', 'jun|kesa|juin|giu|czerw', 'jul|heina|juil|lug|lip', 'aug|elo|ago|sierp|aout', 'sep|syys|wrzes|set', 'oct|okt|loka|ott|paz|out', 'nov|marras|lis\\b', 'dec|dez|dic|joulu|dez|gru|dicem|des'
  ].map(function (m) { return new RegExp('(^|[^a-z])(?:' + m + ')'); });
  var KW = {
    hotel: /hotel|hotell|majoit|hostel|bnb|airbnb|unterkunft|alojamiento|hebergement|alloggio|accommodatie|nocleg|alojamento|overnatt|overnat|sleep|accommodation/,
    car: /(^|[^a-z])(car|auto|autoa|autot|bil|coche|voiture|macchina|wagen)([^a-z]|$)|autonvuokr|car rental|rent a car|vuokra-auto|mietwagen|alquiler|location de voiture|noleggio|huurauto|wynajem|aluguer|hyrbil|leiebil|biludlejning|leihwagen/,
    things: /tekem|nahtavy|retk|aktiviteet|things to do|activities|tour|sights|attraction|what to do|mita tehda|gora|opplevelser|oplevelser|unternehm|sehenswert|actividades|que faire|activites|cosa fare|doen|atrakcje|co robic|co zobaczyc|o que fazer|atividades|excurs|ausflug|vad kan man/,
    alert: /halytys|alert|bevakning|prisvarsel|prisalarm|preisalarm|alerta|alertes|avvis|notific|prijsalert|powiadom|alarm/,
    deals: /tarjous|deals?\b|offers?\b|erbjud|tilbud|angebot|oferta|offre|offerta|aanbied|promoc|ofert/,
    weekend: /viikonlop|weekend|helg|wochenende|fin de semana|fin de semaine|fine settimana|weekeinde|wikend|fim de semana/
  };

  function norm(s) {
    return String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ø/g, 'o').replace(/ł/g, 'l').replace(/ß/g, 'ss').replace(/æ/g, 'ae');
  }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function iso(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function addDays(d, n) { var x = new Date(d.getTime()); x.setDate(x.getDate() + n); return x; }

  function findPlaces(original) {
    var n = norm(original);
    var hits = [];
    PLACES.forEach(function (p) {
      var m = p.re.exec(n);
      if (m) hits.push({ p: p, i: m.index });
    });
    var codeRe = /\b[A-Z]{3}\b/g, cm;
    while ((cm = codeRe.exec(original))) {
      for (var k = 0; k < PLACES.length; k++) {
        if (PLACES[k].code === cm[0] && !hits.some(function (h) { return h.p === PLACES[k]; })) hits.push({ p: PLACES[k], i: cm.index });
      }
    }
    hits.sort(function (a, b) { return a.i - b.i; });
    return hits.map(function (h) { return h.p; });
  }

  function findDates(n) {
    var today = new Date();
    today.setHours(12, 0, 0, 0);
    var m = /(\d{4})-(\d{2})-(\d{2})/.exec(n);
    if (m) {
      var d0 = new Date(+m[1], +m[2] - 1, +m[3], 12);
      if (d0 > today) return { dep: d0, ret: addDays(d0, 7) };
    }
    if (KW.weekend.test(n)) {
      var f = addDays(today, 3);
      while (f.getDay() !== 5) f = addDays(f, 1);
      return { dep: f, ret: addDays(f, 2) };
    }
    for (var i = 0; i < 12; i++) {
      if (MONTHS[i].test(n)) {
        var y = today.getFullYear();
        var d = new Date(y, i, 15, 12);
        if (d <= addDays(today, 7)) d = new Date(y + 1, i, 15, 12);
        return { dep: d, ret: addDays(d, 7) };
      }
    }
    var dd = addDays(today, 45);
    return { dep: dd, ret: addDays(dd, 7) };
  }

  var state = { pending: null };
  function savedFrom() {
    try { return localStorage.getItem('gvt-ai-from') || ''; } catch (e) { return ''; }
  }
  function saveFrom(c) {
    try { localStorage.setItem('gvt-ai-from', c); } catch (e) { /* ignore */ }
  }
  function fill(s, v) {
    return s.replace(/\{(\w)\}/g, function (_, k) { return v[k] || ''; });
  }

  function flightLink(from, to, dates) {
    var q = new URLSearchParams({ service: 'flights', from: from.code, to: to.code, departure: iso(dates.dep), return: iso(dates.ret), tripType: 'round', travelers: '2' });
    return pre + '/results.html?' + q.toString();
  }
  var COUNTRY = { PAR: 'France', LON: 'United Kingdom', BCN: 'Spain', ROM: 'Italy', AMS: 'Netherlands', BER: 'Germany', MAD: 'Spain', LIS: 'Portugal', PRG: 'Czech Republic', VIE: 'Austria', CPH: 'Denmark', STO: 'Sweden', TLL: 'Estonia', RIX: 'Latvia', WAW: 'Poland', ATH: 'Greece', IST: 'Turkey', DUB: 'Ireland', BUD: 'Hungary', MIL: 'Italy', OSL: 'Norway', BRU: 'Belgium', ZRH: 'Switzerland', MUC: 'Germany', FRA: 'Germany', HAM: 'Germany', KRK: 'Poland', VNO: 'Lithuania', EDI: 'United Kingdom', MAN: 'United Kingdom', NCE: 'France', VCE: 'Italy', FLR: 'Italy', PMI: 'Spain', AGP: 'Spain', TFS: 'Spain', LPA: 'Spain', DXB: 'United Arab Emirates', NYC: 'United States', BKK: 'Thailand', HEL: 'Finland', TKU: 'Finland', TMP: 'Finland', OUL: 'Finland' };
  function hotelLink(place, dates) {
    var city = place.en + (COUNTRY[place.code] ? ', ' + COUNTRY[place.code] : '');
    if (typeof window.gvtHotelUrl === 'function') return window.gvtHotelUrl({ place: city, checkIn: iso(dates.dep), checkOut: iso(dates.ret), adults: 2, sub: 'assistant' });
    return 'https://search.hotellook.com/hotels?destination=' + encodeURIComponent(city) + '&checkIn=' + iso(dates.dep) + '&checkOut=' + iso(dates.ret) + '&adults=2&marker=293373.assistant';
  }

  function respond(text) {
    var n = norm(text);
    var places = findPlaces(text);
    var intent = {
      hotel: KW.hotel.test(n),
      car: KW.car.test(n),
      things: KW.things.test(n),
      alert: KW.alert.test(n),
      deals: KW.deals.test(n)
    };
    var dates = findDates(n);
    var out = { text: '', links: [] };

    if (state.pending && !places.length) state.pending = null;
    if (state.pending && places.length) {
      var pd = state.pending;
      state.pending = null;
      saveFrom(places[0].code);
      out.text = fill(t.flText, { a: places[0].name, b: pd.to.name });
      out.links.push({ href: flightLink(places[0], pd.to, pd.dates), label: fill(t.flBtn, { a: places[0].name, b: pd.to.name }) });
      return out;
    }

    if (intent.alert) {
      out.text = t.alText;
      out.links.push({ href: pre + '/account.html', label: t.alBtn });
      return out;
    }
    if (intent.deals && !places.length) {
      out.text = t.dealBtn + ':';
      out.links.push({ href: pre + '/deals.html', label: t.dealBtn });
      return out;
    }

    var destPlaces = places.filter(function (p) { return p.page; });
    var dest = destPlaces.length ? destPlaces[destPlaces.length - 1] : places[places.length - 1];
    var origin = null;
    if (places.length > 1) {
      origin = places[0] === dest ? places[1] : places[0];
      if (lang === 'en' && /\bto\b.*\bfrom\b/.test(n) && places.length === 2) {
        origin = places[1];
        dest = places[0];
      }
    }

    if (dest && intent.hotel) {
      out.text = fill(t.hoText, { c: dest.name });
      out.links.push({ href: hotelLink(dest, dates), label: fill(t.hoBtn, { c: dest.name }) });
      return out;
    }
    if (intent.car) {
      out.text = t.caText;
      out.links.push({ href: pre + '/cars.html', label: t.caBtn });
      return out;
    }
    if (dest && intent.things && dest.page) {
      out.text = fill(t.thText, { c: dest.name });
      out.links.push({ href: pre + '/things-to-do/' + dest.slug + '.html', label: fill(t.thBtn, { c: dest.name }) });
      return out;
    }
    if (intent.things) {
      out.text = t.thGen + ':';
      out.links.push({ href: pre + '/things-to-do/', label: t.thGen });
      return out;
    }
    if (intent.hotel) {
      out.text = t.hoAsk;
      out.links.push({ href: pre + '/hotels.html', label: t.hoGen });
      return out;
    }
    if (dest) {
      var from = origin || (savedFrom() && PLACES.filter(function (p) { return p.code === savedFrom(); })[0]) || (DEFAULT_FROM && PLACES.filter(function (p) { return p.code === DEFAULT_FROM; })[0]) || null;
      if (from && from === dest) from = null;
      if (!from) {
        state.pending = { to: dest, dates: dates };
        out.text = t.askFrom;
        return out;
      }
      if (origin) saveFrom(origin.code);
      out.text = fill(t.flText, { a: from.name, b: dest.name });
      out.links.push({ href: flightLink(from, dest, dates), label: fill(t.flBtn, { a: from.name, b: dest.name }) });
      out.links.push({ href: hotelLink(dest, dates), label: fill(t.hoBtn, { c: dest.name }) });
      if (dest.page) out.links.push({ href: pre + '/things-to-do/' + dest.slug + '.html', label: fill(t.thBtn, { c: dest.name }) });
      return out;
    }
    out.text = t.help;
    return out;
  }

  var css = '.gvt-ai-fab{position:fixed;right:16px;bottom:18px;z-index:850;display:flex;align-items:center;gap:8px;padding:12px 18px;border:0;border-radius:999px;background:linear-gradient(135deg,#326ecf,#224c90);color:#fff;font:700 15px/1 inherit;font-family:inherit;box-shadow:0 8px 24px rgba(34,76,144,.4);cursor:pointer}' +
    '.gvt-ai-fab:hover{filter:brightness(1.1)}' +
    '.is-app .gvt-ai-fab{bottom:78px}' +
    '.gvt-ai-panel{position:fixed;right:16px;bottom:18px;z-index:1001;width:min(380px,calc(100vw - 24px));height:min(560px,calc(100vh - 36px));display:none;flex-direction:column;background:#fff;color:#152135;border-radius:16px;box-shadow:0 18px 50px rgba(9,21,39,.35);overflow:hidden;font-family:inherit}' +
    '.gvt-ai-panel.open{display:flex}' +
    '.gvt-ai-head{display:flex;align-items:center;justify-content:space-between;padding:14px 16px;background:linear-gradient(135deg,#326ecf,#224c90);color:#fff;font-weight:700}' +
    '.gvt-ai-x{border:0;background:transparent;color:#fff;font-size:22px;line-height:1;cursor:pointer;padding:0 4px}' +
    '.gvt-ai-log{flex:1;overflow-y:auto;padding:14px;display:flex;flex-direction:column;gap:10px;background:#f9fbfe}' +
    '.gvt-ai-msg{max-width:88%;padding:10px 13px;border-radius:14px;font-size:14.5px;line-height:1.45;word-wrap:break-word}' +
    '.gvt-ai-bot{align-self:flex-start;background:#fff;border:1px solid #e0e6f0}' +
    '.gvt-ai-me{align-self:flex-end;background:#ecf2fb;color:#1d417a}' +
    '.gvt-ai-links{display:flex;flex-direction:column;gap:8px;align-self:flex-start;width:88%}' +
    '.gvt-ai-link{display:block;padding:11px 14px;border-radius:10px;background:#326ecf;color:#fff!important;text-decoration:none;font-weight:700;font-size:14px;text-align:center}' +
    '.gvt-ai-link:hover{background:#295cae}' +
    '.gvt-ai-chips{display:flex;flex-wrap:wrap;gap:6px;padding:0 14px 10px;background:#f9fbfe}' +
    '.gvt-ai-chip{border:1px solid #ceddf4;background:#fff;color:#224c90;border-radius:999px;padding:7px 12px;font-size:13px;cursor:pointer;font-family:inherit}' +
    '.gvt-ai-form{display:flex;gap:8px;padding:10px 12px;border-top:1px solid #e0e6f0;background:#fff}' +
    '.gvt-ai-in{flex:1;min-width:0;border:1px solid #ceddf4;border-radius:10px;padding:10px 12px;font-size:15px;font-family:inherit}' +
    '.gvt-ai-send{border:0;border-radius:10px;background:#326ecf;color:#fff;font-weight:700;padding:0 14px;cursor:pointer;font-family:inherit}' +
    '.gvt-ai-note{padding:0 14px 10px;font-size:11.5px;color:#636e80;background:#fff}' +
    '@media(max-width:520px){.gvt-ai-panel{right:8px;bottom:8px;width:calc(100vw - 16px);height:min(80vh,600px)}.is-app .gvt-ai-panel{bottom:8px}.gvt-ai-fab{padding:11px 15px}}';

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text) e.textContent = text;
    return e;
  }

  function init() {
    var style = el('style');
    style.textContent = css;
    document.head.appendChild(style);

    var fab = el('button', 'gvt-ai-fab', '✦ ' + t.btn);
    fab.type = 'button';
    fab.setAttribute('aria-haspopup', 'dialog');

    var panel = el('div', 'gvt-ai-panel');
    panel.setAttribute('role', 'dialog');
    panel.setAttribute('aria-label', t.title);
    var head = el('div', 'gvt-ai-head');
    head.appendChild(el('span', '', '✦ ' + t.title));
    var x = el('button', 'gvt-ai-x', '×');
    x.type = 'button';
    x.setAttribute('aria-label', t.close);
    head.appendChild(x);
    var log = el('div', 'gvt-ai-log');
    log.setAttribute('aria-live', 'polite');
    var chips = el('div', 'gvt-ai-chips');
    var form = el('form', 'gvt-ai-form');
    var input = el('input', 'gvt-ai-in');
    input.type = 'text';
    input.placeholder = t.ph;
    input.setAttribute('aria-label', t.ph);
    input.autocomplete = 'off';
    var send = el('button', 'gvt-ai-send', t.send);
    send.type = 'submit';
    form.appendChild(input);
    form.appendChild(send);
    var note = el('div', 'gvt-ai-note', t.disc);
    panel.appendChild(head);
    panel.appendChild(log);
    panel.appendChild(chips);
    panel.appendChild(form);
    panel.appendChild(note);

    function say(text, cls) {
      var m = el('div', 'gvt-ai-msg ' + cls, text);
      log.appendChild(m);
      log.scrollTop = log.scrollHeight;
    }
    function ask(q) {
      q = q.trim();
      if (!q) return;
      say(q, 'gvt-ai-me');
      var r = respond(q);
      if (r.text) say(r.text, 'gvt-ai-bot');
      if (r.links.length) {
        var box = el('div', 'gvt-ai-links');
        r.links.forEach(function (l) {
          var a = el('a', 'gvt-ai-link', l.label);
          a.href = l.href;
          if (/^https?:/.test(l.href)) {
            a.target = '_blank';
            a.rel = 'noopener sponsored';
          }
          box.appendChild(a);
        });
        log.appendChild(box);
        log.scrollTop = log.scrollHeight;
      }
    }
    t.chips.forEach(function (c) {
      var b = el('button', 'gvt-ai-chip', c);
      b.type = 'button';
      b.addEventListener('click', function () { ask(c); });
      chips.appendChild(b);
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = input.value;
      input.value = '';
      ask(v);
    });

    var opened = false;
    function open() {
      panel.classList.add('open');
      fab.style.display = 'none';
      if (!opened) {
        opened = true;
        say(t.hello, 'gvt-ai-bot');
      }
      input.focus();
    }
    function close() {
      panel.classList.remove('open');
      fab.style.display = '';
      fab.focus();
    }
    fab.addEventListener('click', open);
    x.addEventListener('click', close);
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && panel.classList.contains('open')) close();
    });

    document.body.appendChild(fab);
    document.body.appendChild(panel);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
