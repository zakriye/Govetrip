(function () {
  'use strict';
  if (window.gvtTripUI) return;

  var TX = {
    en: { xsH: 'Complete your trip to {c}', xsHotel: 'Hotels in {c}', xsCar: 'Rental car in {c}', xsTour: 'Things to do in {c}', xsTourS: 'Tours, tickets and day trips', share: 'Share', copied: 'Link copied', adult1: 'adult', adultN: 'adults', child1: 'child', childN: 'children', adults: 'Adults', children: 'Children', childAge: 'Age of child {n}', under1: 'Under 1', done: 'Done', night1: '{n} night', nightN: '{n} nights', prefill: 'Filled in from your flight search to {c}', clear: 'Clear' },
    fi: { xsH: 'Täydennä matkasi: {c}', xsHotel: 'Hotellit: {c}', xsCar: 'Vuokra-auto: {c}', xsTour: 'Tekemistä: {c}', xsTourS: 'Retket, liput ja päiväretket', share: 'Jaa', copied: 'Linkki kopioitu', adult1: 'aikuinen', adultN: 'aikuista', child1: 'lapsi', childN: 'lasta', adults: 'Aikuiset', children: 'Lapset', childAge: 'Lapsen {n} ikä', under1: 'Alle 1 v', done: 'Valmis', night1: '{n} yö', nightN: '{n} yötä', prefill: 'Täytetty lentohausta: {c}', clear: 'Tyhjennä' },
    sv: { xsH: 'Komplettera din resa till {c}', xsHotel: 'Hotell i {c}', xsCar: 'Hyrbil i {c}', xsTour: 'Att göra i {c}', xsTourS: 'Utflykter, biljetter och dagsturer', share: 'Dela', copied: 'Länk kopierad', adult1: 'vuxen', adultN: 'vuxna', child1: 'barn', childN: 'barn', adults: 'Vuxna', children: 'Barn', childAge: 'Barn {n}: ålder', under1: 'Under 1 år', done: 'Klar', night1: '{n} natt', nightN: '{n} nätter', prefill: 'Ifyllt från din flygsökning till {c}', clear: 'Rensa' },
    no: { xsH: 'Fullfør reisen til {c}', xsHotel: 'Hoteller i {c}', xsCar: 'Leiebil i {c}', xsTour: 'Ting å gjøre i {c}', xsTourS: 'Turer, billetter og dagsturer', share: 'Del', copied: 'Lenke kopiert', adult1: 'voksen', adultN: 'voksne', child1: 'barn', childN: 'barn', adults: 'Voksne', children: 'Barn', childAge: 'Alder på barn {n}', under1: 'Under 1 år', done: 'Ferdig', night1: '{n} natt', nightN: '{n} netter', prefill: 'Fylt ut fra flysøket ditt til {c}', clear: 'Tøm' },
    da: { xsH: 'Fuldend din rejse til {c}', xsHotel: 'Hoteller i {c}', xsCar: 'Lejebil i {c}', xsTour: 'Ting at lave i {c}', xsTourS: 'Ture, billetter og dagture', share: 'Del', copied: 'Link kopieret', adult1: 'voksen', adultN: 'voksne', child1: 'barn', childN: 'børn', adults: 'Voksne', children: 'Børn', childAge: 'Barn {n}s alder', under1: 'Under 1 år', done: 'Færdig', night1: '{n} nat', nightN: '{n} nætter', prefill: 'Udfyldt fra din flysøgning til {c}', clear: 'Ryd' },
    de: { xsH: 'Vervollständige deine Reise nach {c}', xsHotel: 'Hotels in {c}', xsCar: 'Mietwagen in {c}', xsTour: 'Aktivitäten in {c}', xsTourS: 'Touren, Tickets und Tagesausflüge', share: 'Teilen', copied: 'Link kopiert', adult1: 'Erwachsener', adultN: 'Erwachsene', child1: 'Kind', childN: 'Kinder', adults: 'Erwachsene', children: 'Kinder', childAge: 'Alter von Kind {n}', under1: 'Unter 1 Jahr', done: 'Fertig', night1: '{n} Nacht', nightN: '{n} Nächte', prefill: 'Aus deiner Flugsuche nach {c} übernommen', clear: 'Zurücksetzen' },
    fr: { xsH: 'Complétez votre voyage à {c}', xsHotel: 'Hôtels à {c}', xsCar: 'Voiture de location à {c}', xsTour: 'Que faire à {c}', xsTourS: 'Visites, billets et excursions', share: 'Partager', copied: 'Lien copié', adult1: 'adulte', adultN: 'adultes', child1: 'enfant', childN: 'enfants', adults: 'Adultes', children: 'Enfants', childAge: 'Âge de l’enfant {n}', under1: 'Moins de 1 an', done: 'Terminé', night1: '{n} nuit', nightN: '{n} nuits', prefill: 'Rempli d’après votre recherche de vol vers {c}', clear: 'Effacer' },
    es: { xsH: 'Completa tu viaje a {c}', xsHotel: 'Hoteles en {c}', xsCar: 'Coche de alquiler en {c}', xsTour: 'Qué hacer en {c}', xsTourS: 'Tours, entradas y excursiones', share: 'Compartir', copied: 'Enlace copiado', adult1: 'adulto', adultN: 'adultos', child1: 'niño', childN: 'niños', adults: 'Adultos', children: 'Niños', childAge: 'Edad del niño {n}', under1: 'Menos de 1 año', done: 'Listo', night1: '{n} noche', nightN: '{n} noches', prefill: 'Rellenado desde tu búsqueda de vuelos a {c}', clear: 'Borrar' },
    it: { xsH: 'Completa il tuo viaggio a {c}', xsHotel: 'Hotel a {c}', xsCar: 'Auto a noleggio a {c}', xsTour: 'Cosa fare a {c}', xsTourS: 'Tour, biglietti e gite di un giorno', share: 'Condividi', copied: 'Link copiato', adult1: 'adulto', adultN: 'adulti', child1: 'bambino', childN: 'bambini', adults: 'Adulti', children: 'Bambini', childAge: 'Età del bambino {n}', under1: 'Meno di 1 anno', done: 'Fatto', night1: '{n} notte', nightN: '{n} notti', prefill: 'Compilato dalla tua ricerca voli per {c}', clear: 'Cancella' },
    nl: { xsH: 'Maak je reis naar {c} compleet', xsHotel: 'Hotels in {c}', xsCar: 'Huurauto in {c}', xsTour: 'Wat te doen in {c}', xsTourS: 'Tours, tickets en dagtrips', share: 'Delen', copied: 'Link gekopieerd', adult1: 'volwassene', adultN: 'volwassenen', child1: 'kind', childN: 'kinderen', adults: 'Volwassenen', children: 'Kinderen', childAge: 'Leeftijd van kind {n}', under1: 'Jonger dan 1', done: 'Klaar', night1: '{n} nacht', nightN: '{n} nachten', prefill: 'Ingevuld vanuit je vluchtzoekopdracht naar {c}', clear: 'Wissen' },
    pl: { xsH: 'Dopełnij swoją podróż do: {c}', xsHotel: 'Hotele: {c}', xsCar: 'Wynajem auta: {c}', xsTour: 'Co robić: {c}', xsTourS: 'Wycieczki, bilety i wypady jednodniowe', share: 'Udostępnij', copied: 'Link skopiowany', adult1: 'dorosły', adultN: 'dorosłych', child1: 'dziecko', childN: 'dzieci', adults: 'Dorośli', children: 'Dzieci', childAge: 'Wiek dziecka {n}', under1: 'Poniżej 1 roku', done: 'Gotowe', night1: '{n} noc', nightN: '{n} nocy', nightF: '{n} noce', prefill: 'Uzupełniono na podstawie wyszukiwania lotów: {c}', clear: 'Wyczyść' },
    pt: { xsH: 'Complete a sua viagem a {c}', xsHotel: 'Hotéis em {c}', xsCar: 'Carro de aluguer em {c}', xsTour: 'O que fazer em {c}', xsTourS: 'Tours, bilhetes e excursões', share: 'Partilhar', copied: 'Ligação copiada', adult1: 'adulto', adultN: 'adultos', child1: 'criança', childN: 'crianças', adults: 'Adultos', children: 'Crianças', childAge: 'Idade da criança {n}', under1: 'Menos de 1 ano', done: 'Concluído', night1: '{n} noite', nightN: '{n} noites', prefill: 'Preenchido a partir da sua pesquisa de voos para {c}', clear: 'Limpar' }
  };

  var TX2 = {
    en: { liveQ: 'Need exactly {d}?', liveNone: 'No saved fares for exactly {d} \u2013 check live prices for your dates.', liveBtn: 'Check live prices', otherDates: 'Other dates' },
    fi: { liveQ: 'Tarvitsetko juuri ajan {d}?', liveNone: 'Tallennettuja hintoja ei l\u00f6ytynyt juuri p\u00e4iville {d} \u2013 katso live-hinnat valitsemillesi p\u00e4iville.', liveBtn: 'Katso live-hinnat', otherDates: 'Eri p\u00e4iv\u00e4t' },
    sv: { liveQ: 'Vill du ha exakt {d}?', liveNone: 'Inga sparade priser f\u00f6r exakt {d} \u2013 se live-priser f\u00f6r dina datum.', liveBtn: 'Se live-priser', otherDates: 'Andra datum' },
    no: { liveQ: 'Trenger du n\u00f8yaktig {d}?', liveNone: 'Ingen lagrede priser for n\u00f8yaktig {d} \u2013 se live-priser for datoene dine.', liveBtn: 'Se live-priser', otherDates: 'Andre datoer' },
    da: { liveQ: 'Skal det v\u00e6re pr\u00e6cis {d}?', liveNone: 'Ingen gemte priser for pr\u00e6cis {d} \u2013 se live-priser for dine datoer.', liveBtn: 'Se live-priser', otherDates: 'Andre datoer' },
    de: { liveQ: 'Genau {d} gew\u00fcnscht?', liveNone: 'Keine gespeicherten Preise f\u00fcr genau {d} \u2013 pr\u00fcfe die Live-Preise f\u00fcr deine Daten.', liveBtn: 'Live-Preise pr\u00fcfen', otherDates: 'Andere Daten' },
    fr: { liveQ: 'Vous voulez exactement {d} ?', liveNone: 'Aucun tarif enregistr\u00e9 pour exactement {d} \u2013 consultez les prix en direct pour vos dates.', liveBtn: 'Voir les prix en direct', otherDates: 'Autres dates' },
    es: { liveQ: '\u00bfQuieres exactamente {d}?', liveNone: 'No hay tarifas guardadas para exactamente {d}: consulta los precios en directo para tus fechas.', liveBtn: 'Ver precios en directo', otherDates: 'Otras fechas' },
    it: { liveQ: 'Vuoi esattamente {d}?', liveNone: 'Nessuna tariffa salvata per esattamente {d}: controlla i prezzi in tempo reale per le tue date.', liveBtn: 'Vedi prezzi in tempo reale', otherDates: 'Altre date' },
    nl: { liveQ: 'Precies {d} nodig?', liveNone: 'Geen opgeslagen prijzen voor precies {d} \u2013 bekijk de live prijzen voor jouw data.', liveBtn: 'Bekijk live prijzen', otherDates: 'Andere data' },
    pl: { liveQ: 'Potrzebujesz dok\u0142adnie {d}?', liveNone: 'Brak zapisanych cen na dok\u0142adnie {d} \u2013 sprawd\u017a ceny na \u017cywo dla swoich dat.', liveBtn: 'Sprawd\u017a ceny na \u017cywo', otherDates: 'Inne daty' },
    pt: { liveQ: 'Precisa exatamente de {d}?', liveNone: 'Sem tarifas guardadas para exatamente {d} \u2013 veja os pre\u00e7os em direto para as suas datas.', liveBtn: 'Ver pre\u00e7os em direto', otherDates: 'Outras datas' }
  };
  Object.keys(TX2).forEach(function (k) { Object.keys(TX2[k]).forEach(function (s) { TX[k][s] = TX2[k][s]; }); });

  var rawLang = (document.documentElement.lang || 'en').toLowerCase().slice(0, 2);
  var lang = rawLang === 'nb' || rawLang === 'nn' ? 'no' : rawLang;
  var L = TX[lang] || TX.en;
  var pm = location.pathname.match(/^\/(fi|sv|no|da|de|fr|es|it|nl|pl|pt)\//);
  var base = pm ? '/' + pm[1] + '/' : '/';
  var KEY = 'gvtTrip';
  var PLACES_URL = 'https://autocomplete.travelpayouts.com/places2?locale=en&types[]=city&term=';
  var CARS_URL = 'https://suggest.apistp.com/uaca/v1/search_terms_forward?locale=en&service=economybookings_v4&limit=12&term=';

  function t(key, vars) {
    var s = L[key] || TX.en[key] || key;
    if (vars) Object.keys(vars).forEach(function (k) { s = s.split('{' + k + '}').join(vars[k]); });
    return s;
  }
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function iso(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function today() { return iso(new Date()); }
  function addDays(k, n) { var x = new Date(k + 'T12:00:00'); x.setDate(x.getDate() + n); return iso(x); }
  function diffDays(a, b) { return Math.round((Date.parse(b + 'T12:00:00Z') - Date.parse(a + 'T12:00:00Z')) / 864e5); }
  function shortDate(k) { try { return new Date(k + 'T12:00:00').toLocaleDateString(lang, { day: 'numeric', month: 'short' }); } catch (e) { return k; } }
  function dateRange(a, b) { return b ? shortDate(a) + ' – ' + shortDate(b) : shortDate(a); }
  function nightsText(n) {
    var few = lang === 'pl' && n % 10 >= 2 && n % 10 <= 4 && (n % 100 < 12 || n % 100 > 14);
    return t(n === 1 ? 'night1' : few ? 'nightF' : 'nightN', { n: n });
  }
  function guestsText(adults, kids) {
    var s = adults + ' ' + t(adults === 1 ? 'adult1' : 'adultN');
    if (kids) s += ' · ' + kids + ' ' + t(kids === 1 ? 'child1' : 'childN');
    return s;
  }
  function childAges(children, infants) {
    var out = [], i;
    for (i = 0; i < (children || 0); i++) out.push(8);
    for (i = 0; i < (infants || 0); i++) out.push(1);
    return out;
  }

  // The latest flight search, remembered so hotels, holiday homes and car rental can start prefilled.
  function readTrip() {
    try {
      var o = JSON.parse(localStorage.getItem(KEY));
      if (!o || !o.to || !o.depart) return null;
      if (Date.now() - (o.ts || 0) > 30 * 864e5) return null;
      if ((o.ret || o.depart) < today()) return null;
      return o;
    } catch (e) { return null; }
  }
  function clearTrip() { try { localStorage.removeItem(KEY); } catch (e) { /* ignore */ } }

  var placeCache = {};
  function resolvePlace(code, name) {
    var key = code + '|' + (name || '');
    if (placeCache[key]) return placeCache[key];
    var fallback = { code: code, name: name || code, country: '', label: name || code };
    placeCache[key] = fetch(PLACES_URL + encodeURIComponent(name && name !== code ? name : code))
      .then(function (r) { return r.json(); })
      .then(function (items) {
        var it = (items || []).filter(function (x) { return x.code === code; })[0] || (items || [])[0];
        return it ? { code: it.code, name: it.name, country: it.country_name || '', label: it.name + (it.country_name ? ', ' + it.country_name : '') } : fallback;
      })
      .catch(function () { return fallback; });
    return placeCache[key];
  }

  var carCache = {};
  function resolveCar(place) {
    if (carCache[place.label]) return carCache[place.label];
    carCache[place.label] = fetch(CARS_URL + encodeURIComponent(place.name))
      .then(function (r) { return r.json(); })
      .then(function (items) {
        items = items || [];
        var want = (place.name + ', ' + place.country).toLowerCase();
        var here = items.filter(function (x) { return String(x.slug || '').toLowerCase().indexOf(want) === 0; });
        var pool = here.length ? here : items;
        var hit = pool.filter(function (x) { return /airport/i.test(x.title); })[0] || pool[0];
        return hit ? { id: hit.value, title: hit.title, slug: hit.slug } : null;
      })
      .catch(function () { return null; });
    return carCache[place.label];
  }
  function carUrl(id, dep, ret) {
    var p = dep.split('-'), r = ret.split('-');
    var target = 'https://www.economybookings.com/en/cars/results?plc=' + id + '&py=' + p[0] + '&pm=' + p[1] + '&pd=' + p[2] + '&pt=1200&dy=' + r[0] + '&dm=' + r[1] + '&dd=' + r[2] + '&dt=1200&lang=' + (['en', 'de', 'es', 'fr', 'it', 'pl', 'nl', 'pt'].indexOf(lang) > -1 ? lang : 'en') + '&a=1&dlc=' + id + '&age=35';
    return 'https://tpwdgt.com/r?trs=573176&marker=293373.293373&p=4480&source_type=customlink&type=click&campaign_id=10&locale=en&u=' + encodeURIComponent(target);
  }
  function hotelUrl(o) {
    if (typeof window.gvtHotelUrl === 'function') return window.gvtHotelUrl(o);
    var q = new URLSearchParams({ destination: o.place || '', checkIn: o.checkIn, checkOut: o.checkOut, adults: String(o.adults || 2), currency: String(o.currency || 'EUR').toLowerCase(), language: lang, marker: '293373.' + (o.sub || 'trip') });
    if (o.childAges && o.childAges.length) q.set('children', o.childAges.join(','));
    return 'https://search.hotellook.com/hotels?' + q.toString();
  }
  function tourUrl(city) {
    return 'https://www.getyourguide.com/s/?q=' + encodeURIComponent(city + ' tours and activities').replace(/%20/g, '+') + '&partner_id=DQZTOID&travel_agent=1&cmp=share_to_earn';
  }

  // "Complete your trip" card shown between flight results.
  function xsell(o) {
    if (!o || !o.to || !o.depart) return null;
    var dep = o.depart, ret = o.ret || '', hotelOut = ret || addDays(dep, 3), carOut = ret || addDays(dep, 7), kids = childAges(o.children, o.infants);
    var city = o.name && o.name !== o.to ? o.name : o.to;
    var box = el('aside', 'gvt-xsell');
    var head = el('h3', 'gvt-xsell-h', t('xsH', { c: city }));
    var row = el('div', 'gvt-xsell-row');
    box.appendChild(head); box.appendChild(row);
    function hotelHref(label) { return hotelUrl({ place: label, checkIn: dep, checkOut: hotelOut, adults: o.adults || 2, childAges: kids, currency: o.currency, sub: 'results' }); }
    function card(icon, title, sub, href, external) {
      var a = el('a', 'gvt-xsell-card'), tx = el('span', 'gvt-xsell-tx');
      a.href = href;
      if (external) { a.target = '_blank'; a.rel = 'sponsored noopener'; }
      tx.appendChild(el('strong', '', title)); tx.appendChild(el('small', '', sub));
      a.appendChild(el('span', 'gvt-xsell-ico', icon)); a.appendChild(tx);
      row.appendChild(a);
      return a;
    }
    function retitle(a, text) { a.querySelector('strong').textContent = text; }
    var cHotel = card('\uD83C\uDFE8', t('xsHotel', { c: city }), dateRange(dep, ret), hotelHref(city), true);
    var cCar = card('\uD83D\uDE97', t('xsCar', { c: city }), dateRange(dep, ret), base + 'cars.html', false);
    var cTour = card('\uD83C\uDF9F\uFE0F', t('xsTour', { c: city }), t('xsTourS'), tourUrl(city), true);
    resolvePlace(o.to, o.name).then(function (p) {
      head.textContent = t('xsH', { c: p.name });
      retitle(cHotel, t('xsHotel', { c: p.name })); cHotel.href = hotelHref(p.label);
      retitle(cCar, t('xsCar', { c: p.name }));
      retitle(cTour, t('xsTour', { c: p.name })); cTour.href = tourUrl(p.name);
      return resolveCar(p).then(function (car) {
        if (!car) return;
        cCar.href = carUrl(car.id, dep, carOut); cCar.target = '_blank'; cCar.rel = 'sponsored noopener';
      });
    });
    return box;
  }

  function whenAccount(cb) {
    var tries = 0;
    (function wait() {
      if (window.gvtAccount) return cb(window.gvtAccount);
      if (++tries < 40) setTimeout(wait, 150);
    })();
  }
  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text);
    return new Promise(function (resolve, reject) {
      var ta = document.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy') ? resolve() : reject(); } catch (e) { reject(e); }
      document.body.removeChild(ta);
    });
  }

  // Price alert + share buttons for the flight results page.
  function actions(host, o) {
    var bell = el('button', 'gvt-act'), share = el('button', 'gvt-act', '\u2197 ' + t('share')), msg = el('p', 'gvt-act-msg');
    bell.type = share.type = 'button'; bell.hidden = true; msg.hidden = true; msg.setAttribute('role', 'status');
    host.appendChild(bell); host.appendChild(share); host.appendChild(msg);
    whenAccount(function (acc) { bell.textContent = '\uD83D\uDD14 ' + acc.t('alSet'); bell.hidden = false; });
    bell.addEventListener('click', function () {
      var acc = window.gvtAccount;
      if (!acc || !o.origin || !o.dest) return;
      acc.addAlert(o.origin, o.dest, o.month, o.currency).then(function (d) {
        msg.textContent = d && d.error === 'login' ? acc.t('alSetLogin') : d && d.error ? acc.msg(d) : acc.t('alSetDone');
        msg.hidden = false;
      });
    });
    share.addEventListener('click', function () {
      var url = location.href;
      if (navigator.share) { navigator.share({ title: o.title || document.title, url: url }).catch(function () { /* cancelled */ }); return; }
      copyText(url).then(function () {
        msg.textContent = t('copied'); msg.hidden = false;
        setTimeout(function () { msg.hidden = true; }, 2500);
      }).catch(function () { /* ignore */ });
    });
  }

  function showHint(form, city, onClear) {
    var old = form.parentNode.querySelector('.gvt-prefill');
    if (old) old.remove();
    var p = el('p', 'gvt-prefill'), clear = el('button', 'gvt-link', t('clear'));
    clear.type = 'button';
    p.appendChild(el('span', '', '\u2713 ' + t('prefill', { c: city }) + ' · ')); p.appendChild(clear);
    form.insertAdjacentElement('beforebegin', p);
    clear.addEventListener('click', function () { clearTrip(); p.remove(); if (onClear) onClear(); });
  }

  function bindAutocomplete(input) {
    var host = input.closest('label') || input.parentNode;
    host.classList.add('gvt-ac-host');
    input.setAttribute('autocomplete', 'off');
    var ul = el('ul', 'gvt-ac');
    ul.hidden = true; ul.setAttribute('role', 'listbox');
    host.appendChild(ul);
    var timer = 0, seq = 0, items = [], active = -1;
    function close() { ul.hidden = true; active = -1; }
    function choose(it) {
      var label = it.name + (it.country_name ? ', ' + it.country_name : '');
      input.value = label; input.dataset.place = label; close();
    }
    function paint() {
      ul.textContent = '';
      items.forEach(function (it, i) {
        var li = el('li', i === active ? 'on' : '');
        li.setAttribute('role', 'option');
        li.appendChild(document.createTextNode(it.name));
        if (it.country_name) li.appendChild(el('small', '', it.country_name));
        li.addEventListener('mousedown', function (e) { e.preventDefault(); choose(it); });
        ul.appendChild(li);
      });
      ul.hidden = !items.length;
    }
    input.addEventListener('input', function () {
      delete input.dataset.place;
      clearTimeout(timer);
      var v = input.value.trim();
      if (v.length < 2) { items = []; close(); return; }
      timer = setTimeout(function () {
        var my = ++seq;
        fetch(PLACES_URL + encodeURIComponent(v)).then(function (r) { return r.json(); }).then(function (res) {
          if (my !== seq) return;
          items = (res || []).slice(0, 6); active = -1; paint();
        }).catch(close);
      }, 200);
    });
    input.addEventListener('keydown', function (e) {
      if (ul.hidden || !items.length) return;
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault();
        active = e.key === 'ArrowDown' ? (active + 1) % items.length : (active <= 0 ? items.length - 1 : active - 1);
        paint();
      } else if (e.key === 'Enter' && active >= 0) { e.preventDefault(); choose(items[active]); }
      else if (e.key === 'Escape') close();
    });
    input.addEventListener('blur', function () { setTimeout(close, 150); });
  }

  // Adults and children (with ages) in one popover; the original <select> stays as the adults value.
  function guestPicker(form, sel) {
    var label = sel.closest('label');
    if (!label) return null;
    var adults = Math.min(9, Math.max(1, parseInt(sel.value, 10) || 2)), ages = [];
    var btn = el('button', 'gvt-guest-btn'), pop = el('div', 'gvt-guest-pop');
    btn.type = 'button'; btn.setAttribute('aria-haspopup', 'dialog'); btn.setAttribute('aria-expanded', 'false');
    if (sel.offsetHeight) btn.style.minHeight = sel.offsetHeight + 'px';
    pop.hidden = true; pop.setAttribute('role', 'dialog');
    sel.classList.add('gvt-sel-hidden'); sel.setAttribute('aria-hidden', 'true'); sel.tabIndex = -1;
    label.insertBefore(btn, sel);
    form.style.position = 'relative';
    form.appendChild(pop);

    function commit(redraw) {
      if (!sel.querySelector('option[value="' + adults + '"]')) {
        var o = document.createElement('option');
        o.value = String(adults); o.textContent = String(adults);
        sel.appendChild(o);
      }
      sel.value = String(adults);
      form.dataset.childAges = ages.join(',');
      btn.textContent = guestsText(adults, ages.length);
      if (redraw !== false) draw();
      form.dispatchEvent(new CustomEvent('gvt-guests'));
    }
    function stepper(title, value, min, max, onSet) {
      var r = el('div', 'gvt-guest-row'), ctl = el('div', 'gvt-guest-step');
      var minus = el('button', '', '\u2212'), plus = el('button', '', '+');
      minus.type = plus.type = 'button';
      minus.disabled = value <= min; plus.disabled = value >= max;
      minus.setAttribute('aria-label', title + ' \u2212'); plus.setAttribute('aria-label', title + ' +');
      minus.addEventListener('click', function () { onSet(value - 1); });
      plus.addEventListener('click', function () { onSet(value + 1); });
      ctl.appendChild(minus); ctl.appendChild(el('b', '', String(value))); ctl.appendChild(plus);
      r.appendChild(el('span', '', title)); r.appendChild(ctl);
      return r;
    }
    function draw() {
      pop.textContent = '';
      pop.appendChild(stepper(t('adults'), adults, 1, 9, function (v) { adults = v; commit(); }));
      pop.appendChild(stepper(t('children'), ages.length, 0, 6, function (v) {
        while (ages.length < v) ages.push(8);
        ages.length = v;
        commit();
      }));
      ages.forEach(function (age, i) {
        var r = el('label', 'gvt-guest-age'), s = document.createElement('select'), a;
        r.appendChild(el('span', '', t('childAge', { n: i + 1 })));
        for (a = 0; a <= 17; a++) { var o = el('option', '', a === 0 ? t('under1') : String(a)); o.value = String(a); s.appendChild(o); }
        s.value = String(age);
        s.addEventListener('change', function () { ages[i] = parseInt(s.value, 10); commit(false); });
        r.appendChild(s); pop.appendChild(r);
      });
      var done = el('button', 'btn btn-primary gvt-guest-done', t('done'));
      done.type = 'button'; done.addEventListener('click', close);
      pop.appendChild(done);
    }
    function place() {
      var fr = form.getBoundingClientRect(), br = btn.getBoundingClientRect();
      pop.style.top = (br.bottom - fr.top + 6) + 'px';
      pop.style.left = Math.max(0, Math.min(br.left - fr.left, form.clientWidth - pop.offsetWidth)) + 'px';
    }
    function open() { draw(); pop.hidden = false; btn.setAttribute('aria-expanded', 'true'); place(); }
    function close() { pop.hidden = true; btn.setAttribute('aria-expanded', 'false'); }
    btn.addEventListener('click', function (e) { e.preventDefault(); if (pop.hidden) open(); else close(); });
    document.addEventListener('click', function (e) {
      // The +/- buttons are re-created on redraw, so a detached target is still a click inside the popover.
      if (!pop.hidden && e.target.isConnected && !pop.contains(e.target) && !btn.contains(e.target)) close();
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !pop.hidden) { close(); btn.focus(); } });
    window.addEventListener('resize', function () { if (!pop.hidden) place(); });
    commit(false);
    return { set: function (a, kidAges) { adults = Math.min(9, Math.max(1, a || 2)); ages = (kidAges || []).slice(0, 6); commit(false); } };
  }

  function nightsLabel(inDate, outDate) {
    var cap = outDate.parentNode && outDate.parentNode.querySelector('span');
    if (!cap) return { refresh: function () {} };
    var tag = el('em', 'gvt-nights'), prev = inDate.value;
    cap.appendChild(tag);
    function update() {
      var n = inDate.value && outDate.value ? diffDays(inDate.value, outDate.value) : 0;
      tag.textContent = n > 0 ? ' · ' + nightsText(n) : '';
    }
    function limits() { if (inDate.value) outDate.min = addDays(inDate.value, 1); }
    inDate.addEventListener('change', function () {
      if (inDate.value) {
        var len = prev && outDate.value ? diffDays(prev, outDate.value) : 3;
        outDate.value = addDays(inDate.value, len < 1 ? 1 : len);
        limits();
      }
      prev = inDate.value; update();
    });
    outDate.addEventListener('change', update);
    limits(); update();
    return { refresh: function () { prev = inDate.value; limits(); update(); } };
  }

  function enhanceStayForm(form) {
    var dest = form.querySelector('[name="destination"]'), inDate = form.querySelector('[name="checkIn"]'), outDate = form.querySelector('[name="checkOut"]'), sel = form.querySelector('select[name="guests"]');
    if (!dest || !inDate || !outDate) return;
    bindAutocomplete(dest);
    var nights = nightsLabel(inDate, outDate), guests = sel ? guestPicker(form, sel) : null;
    var trip = readTrip();
    if (!trip || dest.value.trim()) return;
    resolvePlace(trip.to, trip.name).then(function (p) {
      if (dest.value.trim()) return;
      dest.value = p.label; dest.dataset.place = p.label;
      if (trip.depart >= today()) {
        inDate.value = trip.depart;
        outDate.value = trip.ret && trip.ret > trip.depart ? trip.ret : addDays(trip.depart, 3);
      }
      if (guests) guests.set(trip.adults, childAges(trip.children, trip.infants));
      nights.refresh();
      form.dispatchEvent(new Event('change', { bubbles: true }));
      showHint(form, p.name, function () { dest.value = ''; delete dest.dataset.place; });
    });
  }

  function prefillCars() {
    var form = document.getElementById('carSearch'), api = window.gvtCarForm, trip = readTrip();
    if (!form || !api || !trip) return;
    resolvePlace(trip.to, trip.name).then(function (p) {
      if (api.touched()) return null;
      return resolveCar(p).then(function (car) {
        if (!car || api.touched()) return;
        var dep = trip.depart >= today() ? trip.depart : '';
        api.fill(car.title + ', ' + car.slug, car.id, dep, dep ? (trip.ret && trip.ret > dep ? trip.ret : addDays(dep, 7)) : '');
        showHint(form, p.name, function () { api.clear(); });
      });
    });
  }

  function live(url, dep, ret, hasExact) {
    var p = el('p', 'gvt-live' + (hasExact ? '' : ' is-none')), a = el('a', 'btn btn-primary', t('liveBtn') + ' \u2192');
    p.appendChild(el('span', '', t(hasExact ? 'liveQ' : 'liveNone', { d: dateRange(dep, ret) })));
    a.href = url; a.target = '_blank'; a.rel = 'sponsored noopener';
    p.appendChild(a);
    return p;
  }

  var api = { t: t, xsell: xsell, live: live, actions: actions, readTrip: readTrip, clearTrip: clearTrip };
  window.gvtTripUI = api;

  function init() {
    Array.prototype.forEach.call(document.querySelectorAll('form[data-service-search="hotels"],form[data-service-search="stays"]'), enhanceStayForm);
    prefillCars();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();

  var queued = window.gvtTripQ;
  window.gvtTripQ = { push: function (fn) { fn(api); } };
  if (Array.isArray(queued)) queued.forEach(function (fn) { try { fn(api); } catch (e) { /* ignore */ } });
})();
