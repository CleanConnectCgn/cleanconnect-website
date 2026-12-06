/* Besucherstatistik ohne Cookies und ohne Browser-Speicher (Umami, eigener Server, seit 30.11.2026).
   Gemeldet werden Seite, Herkunftsseite und Seitentitel. Keine Bildschirmgröße, keine Sprache, kein
   localStorage. Von der Adresse bleiben nur ?quelle= und die Kampagnen-Angaben utm_* erhalten; ein
   Anzeigen-Klick (gclid/gbraid/wbraid, msclkid, fbclid) wird nur als „1“ vermerkt, die Kennung selbst
   wird nicht übertragen.

   Ereignisse (05.12.2026), jeweils ohne Formularinhalte. Ohne Einwilligung werden nur Seitenaufruf,
   Anruf, E-Mail, Formular, 404 und Einwilligung gesendet; alle übrigen erst, wenn im Banner
   „Erweiterte Statistik“ erlaubt ist (window.ccEinwilligung.statistik, geprüft beim Ereignis):
     Anruf / E-Mail      Klick auf Telefonnummer bzw. E-Mail-Adresse, mit Bereich der Seite
     Formular            erfolgreich abgeschickt (von den Formularen über window.ccZaehle gemeldet)
     Formular begonnen   erste Eingabe in ein Kontaktformular
     Rechner benutzt     erste Eingabe in einen Rechner oder ein anderes Werkzeug
     Knopf               Klick auf einen Knopf, der auf eine andere Seite unserer Website führt
     Link extern         Klick auf einen Link zu einer anderen Website (nur deren Domain)
     Download            Klick auf eine PDF-Datei
     Frage geöffnet      aufgeklappte Frage (FAQ), nur der Fragetext
     Video               Video gestartet
     Lesezeit            bei jedem Verlassen: sichtbare Sekunden seit dem letzten Senden, Scrolltiefe
     404                 Seite nicht gefunden
     Einwilligung        Auswahl im Cookie-Banner (alle / notwendig / auswahl), von einwilligung.js
   Nicht gezählt werden automatisierte Browser und Geräte, die mit ?intern=an markiert sind. */
(function () {
  if (location.hostname !== 'cleanconnect.de') return;
  if (navigator.webdriver) return;
  if (window.ccEinwilligung && window.ccEinwilligung.intern) return;

  var p = new URLSearchParams(location.search);
  var teile = [];
  ['quelle', 'utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'bild'].forEach(function (k) {
    var v = p.get(k);
    if (v) teile.push(k + '=' + encodeURIComponent(v.slice(0, 100)));
  });
  if (p.get('gclid') || p.get('gbraid') || p.get('wbraid')) teile.push('gclid=1');
  if (p.get('msclkid')) teile.push('msclkid=1');
  if (p.get('fbclid')) teile.push('fbclid=1');
  var url = location.pathname + (teile.length ? '?' + teile.join('&') : '');
  var ref = document.referrer;
  try { if (ref && new URL(ref).hostname === location.hostname) ref = ''; } catch (e) { ref = ''; }

  var ZIEL = 'https://statistik.cleanconnect.de/api/send';

  function senden(zusatz, beimVerlassen) {
    var payload = { website: '89ce3c4f-694e-457c-be6c-19c80c04d46b', hostname: location.hostname,
      url: url, referrer: ref, title: document.title };
    for (var k in zusatz) payload[k] = zusatz[k];
    var body = JSON.stringify({ type: 'event', payload: payload });
    // Beim Verlassen der Seite sendBeacon (ohne Preflight, zuverlässiger auf iOS)
    if (beimVerlassen && navigator.sendBeacon) {
      try { if (navigator.sendBeacon(ZIEL, new Blob([body], { type: 'text/plain' }))) return; } catch (e) {}
    }
    try {
      fetch(ZIEL, {
        method: 'POST', keepalive: true, credentials: 'omit',
        headers: { 'Content-Type': 'application/json' },
        body: body
      }).catch(function () {});
    } catch (e) {}
  }

  senden({});

  // Ohne Einwilligung nur die Grundzählung; alles Weitere erst mit „Erweiterte Statistik“ im Banner
  var GRUND = { 'Anruf': 1, 'E-Mail': 1, 'Formular': 1, '404': 1, 'Einwilligung': 1 };
  window.ccZaehle = function (name, daten, beimVerlassen) {
    var E = window.ccEinwilligung;
    if (GRUND[name] || (E && E.statistik)) senden({ name: name, data: daten || {} }, beimVerlassen);
    try { document.dispatchEvent(new CustomEvent('cc:ereignis', { detail: { name: name, daten: daten || {} } })); } catch (e) {}
  };

  function kurz(t, n) { return (t || '').replace(/\s+/g, ' ').trim().slice(0, n || 60); }

  // Wo auf der Seite geklickt wurde: Kopf, Fuß, schwebender Knopf oder Abschnitt (id)
  function bereich(el) {
    if (el.matches && el.matches('.fcta, #fct, [class*="float"], [class*="sticky"]')) return 'schwebend';
    el = el.parentElement || el;
    if (el.closest('header, nav')) return 'kopf';
    if (el.closest('footer')) return 'fuss';
    if (el.closest('.fcta, #fct, [class*="float"], [class*="sticky"]')) return 'schwebend';
    if (el.closest('#cc-ew')) return 'banner';
    if (el.closest('.hero, [class*="hero"]')) return 'hero';
    var s = el.closest('section[id]') || el.closest('[id]:not(main):not(body):not(html)');
    return s ? kurz(s.id, 40) : 'inhalt';
  }

  function kontaktformular(f) { return !!(f && f.querySelector('[name=telefon], [name=email]')); }

  /* Klicks */
  function klick(e) {
    if (e.type === 'auxclick' && e.button !== 1) return;
    var a = e.target && e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    var h = a.getAttribute('href');
    if (h.indexOf('tel:') === 0) {
      window.ccZaehle('Anruf', { nummer: h.indexOf('92492768') > -1 ? 'ads' : (h.indexOf('1579') > -1 ? 'mobil' : 'festnetz'), bereich: bereich(a) });
      return;
    }
    if (h.indexOf('mailto:') === 0) {
      window.ccZaehle('E-Mail', { adresse: h.slice(7).split('?')[0], bereich: bereich(a) });
      return;
    }
    if (h.charAt(0) === '#') return;
    var ziel;
    try { ziel = new URL(a.href, location.href); } catch (x) { return; }
    if (/\.pdf$/i.test(ziel.pathname)) {
      window.ccZaehle('Download', { datei: ziel.pathname.split('/').pop() });
      return;
    }
    if (ziel.hostname !== location.hostname) {
      if (/^https?:$/.test(ziel.protocol)) window.ccZaehle('Link extern', { ziel: ziel.hostname.replace(/^www\./, ''), bereich: bereich(a) });
      return;
    }
    if (/(^|\s)(btn|cta|fcta|knopf|button)/i.test(a.className) || a.getAttribute('role') === 'button') {
      window.ccZaehle('Knopf', { text: kurz(a.textContent, 50), ziel: ziel.pathname + ziel.hash, bereich: bereich(a) });
    }
  }
  document.addEventListener('click', klick, true);
  document.addEventListener('auxclick', klick, true);

  /* Erste Eingabe in Formular oder Rechner */
  var schonGemeldet = {};
  function eingabe(e) {
    var el = e.target;
    if (!el || !el.closest || el.closest('#cc-ew')) return;
    if (!/^(INPUT|SELECT|TEXTAREA)$/.test(el.tagName) && !el.isContentEditable) return;
    var f = el.closest('form');
    if (kontaktformular(f)) {
      var fid = 'f:' + (f.id || f.getAttribute('name') || 'formular');
      if (schonGemeldet[fid]) return;
      schonGemeldet[fid] = 1;
      window.ccZaehle('Formular begonnen', { formular: kurz(f.id || f.getAttribute('name') || 'formular', 40) });
    } else {
      var aussen = (el.parentElement || el).closest('[data-werkzeug], [id]:not(main):not(body):not(html)');
      var w = (f && (f.id || f.getAttribute('name'))) ||
        (aussen ? (aussen.getAttribute('data-werkzeug') || aussen.id) : 'werkzeug');
      if (schonGemeldet['r:' + w]) return;
      schonGemeldet['r:' + w] = 1;
      window.ccZaehle('Rechner benutzt', { werkzeug: kurz(w, 40) });
    }
  }
  document.addEventListener('input', eingabe, true);
  document.addEventListener('change', eingabe, true);

  /* Aufgeklappte Fragen und Videos */
  document.addEventListener('toggle', function (e) {
    var d = e.target;
    if (!d || d.tagName !== 'DETAILS' || !d.open) return;
    var s = d.querySelector('summary');
    window.ccZaehle('Frage geöffnet', { frage: kurz(s ? s.textContent : '', 80) });
  }, true);
  document.addEventListener('play', function (e) {
    var v = e.target;
    if (!v || v.tagName !== 'VIDEO' || v.ccGezaehlt) return;
    v.ccGezaehlt = 1;
    var src = v.currentSrc || v.src || '';
    window.ccZaehle('Video', { datei: src.split('/').pop().split('?')[0] || 'video' });
  }, true);

  /* Lesezeit und Scrolltiefe: bei jedem Verlassen (Tab-/App-Wechsel, Schließen) die sichtbare Zeit
     seit dem letzten Senden. Durchschnittliche Lesezeit einer Seite = Summe „sekunden“ / Seitenaufrufe. */
  var aktiv = 0, seit = document.visibilityState === 'visible' ? Date.now() : 0, tiefe = 0;
  function messen() {
    var h = document.documentElement, b = document.body;
    var gesamt = Math.max(h.scrollHeight, b ? b.scrollHeight : 0) - window.innerHeight;
    var pct = gesamt > 0 ? Math.min(100, Math.round((window.scrollY || h.scrollTop) / gesamt * 100)) : 100;
    if (pct > tiefe) tiefe = pct;
  }
  window.addEventListener('scroll', messen, { passive: true });
  function verlassen() {
    if (seit) { aktiv += Date.now() - seit; seit = 0; }
    var sek = Math.min(1800, Math.round(aktiv / 1000));
    aktiv = 0;
    if (sek < 1) return;
    messen();
    window.ccZaehle('Lesezeit', { sekunden: sek, tiefe: Math.round(tiefe / 25) * 25 }, true);
  }
  document.addEventListener('visibilitychange', function () {
    if (document.visibilityState === 'hidden') verlassen();
    else if (!seit) seit = Date.now();
  });
  window.addEventListener('pagehide', verlassen);
  window.addEventListener('pageshow', function (e) { if (e.persisted && !seit) seit = Date.now(); });

  if (/nicht gefunden/i.test(document.title)) window.ccZaehle('404', { pfad: kurz(location.pathname, 120) });
})();
