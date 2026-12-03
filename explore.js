(function () {
  var dests = 'PAR:Paris,LON:London,BCN:Barcelona,ROM:Rome,AMS:Amsterdam,BER:Berlin,MAD:Madrid,LIS:Lisbon,PRG:Prague,VIE:Vienna,CPH:Copenhagen,STO:Stockholm,TLL:Tallinn,RIX:Riga,WAW:Warsaw,ATH:Athens,IST:Istanbul,DUB:Dublin,BUD:Budapest,MIL:Milan,OSL:Oslo,BRU:Brussels,ZRH:Zurich,MUC:Munich,FRA:Frankfurt,HAM:Hamburg,KRK:Krakow,VNO:Vilnius,EDI:Edinburgh,MAN:Manchester,NCE:Nice,VCE:Venice,FLR:Florence,PMI:Palma,AGP:Malaga,TFS:Tenerife,LPA:Gran Canaria,DXB:Dubai,NYC:New York,BKK:Bangkok'.split(',').map(function (s) { return s.split(':'); });
  var fi = { Paris: 'Pariisi', London: 'Lontoo', Rome: 'Rooma', Berlin: 'Berliini', Lisbon: 'Lissabon', Prague: 'Praha', Vienna: 'Wien', Copenhagen: 'Kööpenhamina', Stockholm: 'Tukholma', Riga: 'Riika', Warsaw: 'Varsova', Athens: 'Ateena', Budapest: 'Budapest', Milan: 'Milano', Brussels: 'Bryssel', Zurich: 'Zürich', Munich: 'München', Krakow: 'Krakova', Vilnius: 'Vilna', Edinburgh: 'Edinburgh', Venice: 'Venetsia', Florence: 'Firenze', Malaga: 'Malaga', 'New York': 'New York' };
  var fallbackDests = [['PAR', 'Paris'], ['STO', 'Stockholm'], ['RIX', 'Riga'], ['WAW', 'Warsaw'], ['VIE', 'Vienna'], ['TLL', 'Tallinn'], ['CPH', 'Copenhagen'], ['LIS', 'Lisbon']];
  var $ = function (s) { return document.querySelector(s); };
  var grid = $('#exGrid'), status = $('#exStatus'), max = $('#exMax'), len = $('#exLen'), from = $('#exFrom'), sug = $('#exSug');
  var origin = '', run = 0, results = [], loadError = '';
  var geo = { PAR: [48.86, 2.35], LON: [51.51, -0.13], BCN: [41.39, 2.17], ROM: [41.9, 12.5], AMS: [52.37, 4.9], BER: [52.52, 13.4], MAD: [40.42, -3.7], LIS: [38.72, -9.14], PRG: [50.08, 14.44], VIE: [48.21, 16.37], CPH: [55.68, 12.57], STO: [59.33, 18.07], TLL: [59.44, 24.75], RIX: [56.95, 24.11], WAW: [52.23, 21.01], ATH: [37.98, 23.73], IST: [41.01, 28.98], DUB: [53.35, -6.26], BUD: [47.5, 19.04], MIL: [45.46, 9.19], OSL: [59.91, 10.75], BRU: [50.85, 4.35], ZRH: [47.38, 8.54], MUC: [48.14, 11.58], FRA: [50.11, 8.68], HAM: [53.55, 9.99], KRK: [50.06, 19.94], VNO: [54.69, 25.28], EDI: [55.95, -3.19], MAN: [53.48, -2.24], NCE: [43.7, 7.27], VCE: [45.44, 12.32], FLR: [43.77, 11.26], PMI: [39.57, 2.65], AGP: [36.72, -4.42], TFS: [28.05, -16.57], LPA: [28.12, -15.43], DXB: [25.2, 55.27], NYC: [40.71, -74.01], BKK: [13.76, 100.5], HEL: [60.17, 24.94] };
  var map = null, pins = {}, layer = null, originMarker = null, originPos = null, fitPending = false;
  function setOriginPos(c) { originPos = c && c.lat != null ? [c.lat, c.lon] : (geo[origin] || null); }
  function initMap() {
    var el = $('#exMap');
    if (!el || typeof L === 'undefined') return;
    map = L.map(el, { center: [52, 15], zoom: 4, minZoom: 2, worldCopyJump: true, scrollWheelZoom: false, attributionControl: false });
    L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 12, attribution: '&copy; <a href="https://www.openstreetmap.org/copyright" rel="noopener">OpenStreetMap</a>' }).addTo(map);
    layer = L.layerGroup().addTo(map);
    L.control.attribution({ prefix: false }).addTo(map);
    map.on('click', function () { map.scrollWheelZoom.enable(); });
    map.on('mouseout', function () { map.scrollWheelZoom.disable(); });
    el.setAttribute('aria-label', tr('Map of cheap flight destinations', 'Kartta edullisista lentokohteista'));
  }
  function updateMap(list) {
    if (!map) return;
    layer.clearLayers(); pins = {};
    var pts = [];
    if (!originPos && geo[origin]) originPos = geo[origin];
    if (originPos) {
      L.marker(originPos, { icon: L.divIcon({ className: 'ex-pin-wrap', html: '<span class="ex-pin ex-pin-origin">&#9733; ' + origin + '</span>', iconSize: null }), zIndexOffset: 500, keyboard: false }).addTo(layer);
    }
    list.forEach(function (r) {
      var pos = geo[r.code]; if (!pos) return;
      var dep = new Date(r.date + 'T00:00:00'), ret = new Date(dep.getTime() + (+len.value) * 864e5), dm = function (x) { return pad(x.getDate()) + pad(x.getMonth() + 1); };
      var target = 'https://www.aviasales.com/search/' + origin + dm(dep) + r.code + dm(ret) + '1?currency=' + cur().toLowerCase();
      var href = 'https://aviasales.tpm.lv/kG8FZBWw?u=' + encodeURIComponent(target);
      var name = lang() === 'fi' ? (fi[r.name] || r.name) : r.name;
      var price = Math.round(r.price) + ' ' + sym(cur());
      var m = L.marker(pos, { icon: L.divIcon({ className: 'ex-pin-wrap', html: '<span class="ex-pin">' + price + '</span>', iconSize: null }), title: name + ' ' + price });
      var box = document.createElement('div'); box.className = 'ex-pop';
      var h = document.createElement('strong'); h.textContent = name;
      var p = document.createElement('span'); p.textContent = fmt(dep) + ' \u25B8 ' + fmt(ret);
      var a = document.createElement('a'); a.href = resUrl(origin, r.code, dep, ret); a.textContent = tr('from ', 'alk. ') + price + ' \u2192';
      box.appendChild(h); box.appendChild(p); box.appendChild(a);
      m.bindPopup(box, { closeButton: false, offset: [0, -6] }).addTo(layer);
      pins[r.code] = m; pts.push(pos);
    });
    if (fitPending && pts.length) {
      fitPending = false;
      var base = originPos ? L.latLng(originPos) : null;
      var near = base ? pts.filter(function (q) { return base.distanceTo(L.latLng(q)) < 4500000; }) : pts;
      var use = (near.length >= 3 ? near : pts).slice();
      if (base) use.push(originPos);
      map.fitBounds(L.latLngBounds(use), { paddingTopLeft: [window.innerWidth > 860 ? 390 : 40, 40], paddingBottomRight: [40, 40], maxZoom: 6 });
    }
  }
  function hoverPin(code, on) { var m = pins[code]; if (m && m._icon) m._icon.classList.toggle('ex-hot', on); }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function iso(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function resUrl(o, d, dep, ret) { return 'results.html?service=flights&from=' + o + '&to=' + d + '&departure=' + iso(dep) + '&return=' + iso(ret) + '&tripType=round&travelers=1&currency=' + cur(); }
  function lang() { return document.documentElement.lang || 'en'; }
  function tr(en, fi) {
    if (lang() === 'fi') return fi;
    if (typeof gvtT !== 'function') return en;
    var core = en.trim();
    var out = gvtT(core);
    return out === core ? en : en.replace(core, out);
  }
  function cur() { return (typeof currentProfile !== 'undefined' && currentProfile.currency) || 'EUR'; }
  function sym(c) { return { EUR: '€', USD: '$', GBP: '£', SEK: 'kr', NOK: 'kr', DKK: 'kr', PLN: 'zł', CHF: 'CHF' }[c] || c; }
  function fmt(d) { return d.toLocaleDateString(lang(), { weekday: 'short', day: 'numeric', month: 'numeric' }); }
  function mk(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1); }
  function best(o, d, m) {
    return fetch('/prices.php?origin=' + o + '&destination=' + d + '&month=' + m + '&currency=' + cur().toLowerCase())
      .then(function (r) {
        return r.json().then(function (j) {
          if (!r.ok || !j.success) {
            if (j.error === 'configuration_missing') loadError = 'configuration';
            else loadError = 'upstream';
            return null;
          }
          var today = new Date().toISOString().slice(0, 10), b = null;
          Object.keys(j.days).forEach(function (k) { if (k > today && (b === null || j.days[k] < j.days[b])) b = k; });
          return b ? { date: b, price: j.days[b] } : null;
        });
      }).catch(function () { loadError = 'upstream'; return null; });
  }
  function renderFallback() {
    var current = fallbackDests.filter(function (d) { return d[0] !== origin; }).slice(0, 6);
    var departure = new Date();
    departure.setDate(departure.getDate() + 30);
    var returnDate = new Date(departure);
    returnDate.setDate(returnDate.getDate() + (+len.value));
    current.forEach(function (d) {
      var a = document.createElement('a');
      a.className = 'ex-card ex-card-fallback';
      var datePart = function (date) { return pad(date.getDate()) + pad(date.getMonth() + 1); };
      var searchUrl = 'https://www.aviasales.com/search/' + origin + datePart(departure) + d[0] + datePart(returnDate) + '1?currency=' + cur().toLowerCase();
      a.href = resUrl(origin, d[0], departure, returnDate);
      var image = document.createElement('img');
      image.src = 'https://photo.hotellook.com/static/cities/480x320/' + d[0] + '.auto';
      image.alt = '';
      image.loading = 'lazy';
      image.addEventListener('error', function () { image.remove(); }, { once: true });
      var body = document.createElement('div');
      var title = document.createElement('h3');
      var description = document.createElement('p');
      var link = document.createElement('strong');
      title.textContent = lang() === 'fi' ? (fi[d[1]] || d[1]) : d[1];
      description.textContent = tr('Explore dates and flights', 'Katso päivät ja lennot');
      link.textContent = tr('Search flights →', 'Hae lentoja →');
      body.appendChild(title);
      body.appendChild(description);
      body.appendChild(link);
      a.appendChild(image);
      a.appendChild(body);
      grid.appendChild(a);
    });
  }
  function render() {
    var lim = +max.value; $('#exMaxVal').textContent = lim >= 600 ? (tr('no limit', 'ei rajaa')) : '≤ ' + lim + ' ' + sym(cur());
    grid.innerHTML = '';
    var filtered = results.filter(function (r) { return lim >= 600 || r.price <= lim; }).sort(function (a, b) { return a.price - b.price; });
    updateMap(filtered);
    filtered.forEach(function (r) {
      var dep = new Date(r.date + 'T00:00:00'), ret = new Date(dep.getTime() + (+len.value) * 864e5), dm = function (x) { return pad(x.getDate()) + pad(x.getMonth() + 1); };
      var target = 'https://www.aviasales.com/search/' + origin + dm(dep) + r.code + dm(ret) + '1?currency=' + cur().toLowerCase();
      var a = document.createElement('a'); a.className = 'ex-card';
      a.href = resUrl(origin, r.code, dep, ret);
      a.innerHTML = '<img loading="lazy" alt="" src="https://photo.hotellook.com/static/cities/480x320/' + r.code + '.auto"><div><h3></h3><p></p><strong></strong></div>';
      a.querySelector('h3').textContent = lang() === 'fi' ? (fi[r.name] || r.name) : r.name;
      a.querySelector('p').textContent = fmt(dep) + ' ▸ ' + fmt(ret);
      a.querySelector('strong').textContent = (tr('from ', 'alk. ')) + Math.round(r.price) + ' ' + sym(cur());
      a.addEventListener('mouseenter', function () { hoverPin(r.code, true); });
      a.addEventListener('mouseleave', function () { hoverPin(r.code, false); });
      grid.appendChild(a);
    });
    if (origin && !results.length) renderFallback();
    if (results.length && !filtered.length) {
      status.textContent = tr('No flights were found within this budget. Increase the maximum price to see more options.', 'Valitulla hintarajalla ei löytynyt lentoja. Nosta enimmäishintaa nähdäksesi lisää vaihtoehtoja.');
    }
  }
  function load() {
    if (!origin) return; var my = ++run; results = []; fitPending = false; loadError = ''; grid.innerHTML = ''; var n = new Date(), m = [mk(n), mk(new Date(n.getFullYear(), n.getMonth() + 1, 1))], queue = dests.filter(function (d) { return d[0] !== origin; }), left = queue.length, cursor = 0;
    status.textContent = tr('Loading prices…', 'Haetaan hintoja…');
    function worker() {
      var d = queue[cursor++];
      if (!d) return Promise.resolve();
      return best(origin, d[0], m[0]).then(function (h) { return h || best(origin, d[0], m[1]); }).then(function (h) {
        if (my !== run) return;
        if (h) { results.push({ code: d[0], name: d[1], price: h.price, date: h.date }); render(); }
        if (--left === 0) {
          fitPending = true;
          status.textContent = results.length
            ? (tr('Estimated lowest fares. The final price is shown in the search results.', 'Arvioidut halvimmat hinnat. Lopullinen hinta näkyy hakutuloksissa.'))
            : loadError === 'configuration'
              ? (tr('Live prices are not configured yet. You can still browse destinations and check fares with our booking partner.', 'Reaaliaikaisia hintoja ei ole vielä määritetty. Voit silti selata kohteita ja tarkistaa hinnat hakukumppanilta.'))
              : loadError === 'upstream'
                ? (tr('The fare service is unavailable right now. You can still browse destinations and check fares with our booking partner.', 'Hintapalvelu ei vastaa juuri nyt. Voit silti selata kohteita ja tarkistaa hinnat hakukumppanilta.'))
                : (tr('No prices were found right now. Please try again later.', 'Hintoja ei löytynyt juuri nyt. Kokeile myöhemmin uudelleen.'));
          render();
        }
        return worker();
      });
    }
    Promise.all(Array.from({ length: Math.min(6, queue.length) }, worker));
  }
  window.addEventListener('gvt-lang', function () { load(); });
  window.addEventListener('gvt-currency', function () { load(); });
  max.addEventListener('input', render); len.addEventListener('change', render);
  var t;
  from.addEventListener('input', function () {
    clearTimeout(t); if (from.value.trim().length < 2) { sug.hidden = true; return; }
    t = setTimeout(function () {
      fetch('https://autocomplete.travelpayouts.com/places2?term=' + encodeURIComponent(from.value.trim()) + '&locale=en&types[]=city&types[]=airport').then(function (r) { return r.json(); }).then(function (items) {
        sug.innerHTML = ''; items.slice(0, 8).forEach(function (it) {
          var li = document.createElement('li'); li.textContent = it.name + ' (' + it.code + '), ' + (it.country_name || '');
          li.addEventListener('mousedown', function (e) { e.preventDefault(); from.value = it.name + ' (' + it.code + ')'; origin = it.code; setOriginPos(it.coordinates); sug.hidden = true; load(); }); sug.appendChild(li);
        }); sug.hidden = !items.length;
      }).catch(function () {});
    }, 200);
  });
  from.addEventListener('blur', function () { setTimeout(function () { sug.hidden = true; }, 150); });
  // app.js (loaded after this file) provides the shared lookup, so wait until all scripts have run.
  function geoOrigin() {
    (window.gvtGeoLookup ? window.gvtGeoLookup() : Promise.reject(new Error('Location lookup unavailable'))).then(function (g) {
      if (origin || !g.city) return;
      return fetch('https://autocomplete.travelpayouts.com/places2?term=' + encodeURIComponent(g.city) + '&locale=en&types[]=city').then(function (r) { return r.json(); }).then(function (it) {
        if (origin || !it.length) return; origin = it[0].code; setOriginPos(it[0].coordinates); from.value = it[0].name + ' (' + origin + ')'; load();
      });
    }).catch(function () {}).then(function () { if (!origin) { origin = 'HEL'; from.value = 'Helsinki (HEL)'; load(); } });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', geoOrigin); else geoOrigin();
  initMap();
  render();
})();