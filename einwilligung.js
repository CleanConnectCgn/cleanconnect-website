/* Einwilligungsverwaltung (05.12.2026), Kategorien:
     statistik    erweiterte Besucherstatistik auf eigenem Server (Lesezeit, Scrolltiefe, Klicks …)
     google       Google Ads Erfolgsmessung (Conversions, Klick-ID im Kontaktformular)
     remarketing  Google Ads Remarketing (ad_personalization)
     clarity      Microsoft Clarity (Heatmaps, Aufzeichnungen)
     karten       Google Maps ohne weiteren Klick
   Alles außer „notwendig“ erst nach Einwilligung (Art. 6 Abs. 1 lit. a DSGVO, § 25 Abs. 1 TDDDG).
   Vorher keine Verbindung zu Google oder Microsoft. Die Grundzählung in statistik.js (Seitenaufrufe,
   Anruf, E-Mail, Formular) läuft ohne Einwilligung und ohne Cookies.

   Google Ads und Clarity aktivieren: IDs unten eintragen. Kommt ein Dienst neu dazu, wird neu gefragt.
   Eigene Geräte von der Statistik ausnehmen: einmal https://cleanconnect.de/?intern=an aufrufen
   (zurück mit ?intern=aus). */
(function () {
  var KONFIG = {
    googleAds: 'AW-16918606651',   // Google-Tag-ID des Ads-Kontos 695-843-6589 (08.12.2026)
    konversionen: {                // Conversion-Labels aus Google Ads (Teil nach dem Schrägstrich)
      'Formular': '_NoiCNjyjMgdELvmtYM_',   // „Anfrage Formular“, primär, 50 €
      'Anruf': 'Rdf4CNvyjMgdELvmtYM_',      // „Anruf-Klick Website“, sekundär
      'E-Mail': 'bxK6CN7yjMgdELvmtYM_'      // „E-Mail-Klick Website“, sekundär
    },
    clarity: ''                    // Clarity-Projekt-ID, z. B. 'abcd1234ef'
  };

  var SCHLUESSEL = 'cc_einwilligung';
  var VERSION = 1;
  var TEAL = '#00C5C4';

  function lesen() {
    try { return JSON.parse(localStorage.getItem(SCHLUESSEL) || 'null') || {}; } catch (e) { return {}; }
  }
  function schreiben(w) {
    try { localStorage.setItem(SCHLUESSEL, JSON.stringify(w)); } catch (e) {}
  }

  var wahl = lesen();

  // Eigene Geräte markieren (nur auf dem Gerät, auf dem man ?intern=an aufruft)
  try {
    var iv = new URLSearchParams(location.search).get('intern');
    if (iv === 'an' || iv === 'aus') {
      if (iv === 'an') wahl.intern = 1; else delete wahl.intern;
      schreiben(wahl);
    }
  } catch (e) {}

  var KATEGORIEN = ['statistik'].concat(KONFIG.googleAds ? ['google', 'remarketing'] : [],
    KONFIG.clarity ? ['clarity'] : [], ['karten']);
  function angebot(k) { return KATEGORIEN.indexOf(k) > -1; }
  var aktiv = true;
  // Eine Auswahl gilt nur für die Kategorien, die beim Speichern angeboten wurden. Kommt eine
  // Kategorie dazu (ID neu eingetragen), wird neu gefragt.
  var angeboten = wahl.angeboten || [];
  var gueltig = wahl.v === VERSION && KATEGORIEN.every(function (k) { return angeboten.indexOf(k) > -1; });

  var E = window.ccEinwilligung = { intern: !!wahl.intern, entschieden: gueltig, oeffnen: function () { zeigen(true); } };
  KATEGORIEN.forEach(function (k) { E[k] = gueltig && !!wahl[k]; });
  ['statistik', 'google', 'remarketing', 'clarity', 'karten'].forEach(function (k) { if (!(k in E)) E[k] = false; });

  /* ---------- Dienste laden ---------- */

  function skript(src) {
    var s = document.createElement('script');
    s.async = true;
    s.src = src;
    document.head.appendChild(s);
  }

  var googleGeladen = false, clarityGeladen = false;

  function googleZustimmung() {
    return {
      ad_storage: (E.google || E.remarketing) ? 'granted' : 'denied',
      ad_user_data: E.google ? 'granted' : 'denied',
      ad_personalization: E.remarketing ? 'granted' : 'denied',
      analytics_storage: 'denied'
    };
  }

  function googleLaden() {
    if (!(E.google || E.remarketing)) return;
    if (googleGeladen) { window.gtag('consent', 'update', googleZustimmung()); return; }
    googleGeladen = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('consent', 'default', googleZustimmung());
    window.gtag('js', new Date());
    window.gtag('config', KONFIG.googleAds);
    skript('https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(KONFIG.googleAds));
  }

  function clarityLaden() {
    if (clarityGeladen || !E.clarity) return;
    clarityGeladen = true;
    // Formulare in Aufzeichnungen immer ausblenden, unabhängig von der Einstellung im Clarity-Konto
    Array.prototype.forEach.call(document.querySelectorAll('form'), function (f) {
      f.setAttribute('data-clarity-mask', 'True');
    });
    window.clarity = window.clarity || function () { (window.clarity.q = window.clarity.q || []).push(arguments); };
    window.clarity('consentv2', { ad_Storage: 'denied', analytics_Storage: 'granted' });
    skript('https://www.clarity.ms/tag/' + encodeURIComponent(KONFIG.clarity));
  }

  /* ---------- Herkunft für das Kontaktformular (nur mit Google-Einwilligung) ---------- */

  function herkunftMerken() {
    if (!E.google) return;
    try {
      var p = new URLSearchParams(location.search);
      var klick = p.get('gclid') || p.get('gbraid') || p.get('wbraid');
      if (klick) sessionStorage.setItem('cc_gclid', klick.slice(0, 200));
      if (!sessionStorage.getItem('cc_herkunft')) {
        var h = [];
        ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content'].forEach(function (k) {
          var v = p.get(k);
          if (v) h.push(k.slice(4) + '=' + v.slice(0, 80));
        });
        if (!h.length && document.referrer && document.referrer.indexOf(location.origin) !== 0) {
          try { h.push('von=' + new URL(document.referrer).hostname); } catch (e) {}
        }
        h.push('einstieg=' + location.pathname);
        sessionStorage.setItem('cc_herkunft', h.join(' | '));
      }
    } catch (e) {}
  }

  function gclidAusCookie() {
    var m = document.cookie.match(/(?:^|;\s*)_gcl_aw=([^;]+)/);
    if (!m) return '';
    var t = decodeURIComponent(m[1]).split('.');
    return t.length >= 3 ? t.slice(2).join('.') : '';
  }

  function versteckt(form, name, wert) {
    var el = form.querySelector('input[type=hidden][name="' + name + '"][data-cc]');
    if (!wert) { if (el) el.parentNode.removeChild(el); return; }
    if (!el) {
      el = document.createElement('input');
      el.type = 'hidden';
      el.name = name;
      el.setAttribute('data-cc', '1');
      form.appendChild(el);
    }
    el.value = wert;
  }

  // Läuft vor den Absende-Routinen der Formulare (Capture-Phase), die FormData(form) erst danach bilden
  document.addEventListener('submit', function (e) {
    var form = e.target;
    if (!form || !form.querySelector || !form.querySelector('[name=telefon], [name=email]')) return;
    if (!E.google) { versteckt(form, 'google_klick_id', ''); versteckt(form, 'herkunft', ''); return; }
    var g = '', h = '';
    try { g = sessionStorage.getItem('cc_gclid') || ''; h = sessionStorage.getItem('cc_herkunft') || ''; } catch (x) {}
    versteckt(form, 'google_klick_id', g || gclidAusCookie());
    versteckt(form, 'herkunft', h);
  }, true);

  /* ---------- Ereignisse aus statistik.js an Google und Clarity weitergeben ---------- */

  document.addEventListener('cc:ereignis', function (e) {
    var name = e.detail && e.detail.name;
    if (!name) return;
    if (E.google && googleGeladen && KONFIG.konversionen[name]) {
      window.gtag('event', 'conversion', { send_to: KONFIG.googleAds + '/' + KONFIG.konversionen[name] });
    }
    if (E.clarity && window.clarity) window.clarity('event', name);
  });

  /* ---------- Widerruf ---------- */

  function cookiesLoeschen(muster) {
    var teile = location.hostname.split('.');
    var domains = ['', location.hostname, '.' + location.hostname];
    if (teile.length > 1) domains.push('.' + teile.slice(-2).join('.'));
    document.cookie.split(';').forEach(function (c) {
      var n = c.split('=')[0].trim();
      if (!muster.test(n)) return;
      domains.forEach(function (d) {
        document.cookie = n + '=; Max-Age=0; path=/' + (d ? '; domain=' + d : '');
      });
    });
  }

  /* ---------- Banner ---------- */

  var CSS = [
    '#cc-ew{position:fixed;left:0;right:0;bottom:0;z-index:10000;background:#0d1520;color:#ddd;',
    'border-top:1px solid rgba(0,197,196,.35);box-shadow:0 -6px 30px rgba(0,0,0,.35);',
    'font:14px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;padding:18px 20px;max-height:88vh;overflow-y:auto;overscroll-behavior:contain}',
    '#cc-ew,#cc-ew *{box-sizing:border-box}',
    '#cc-ew .cc-in{max-width:1080px;margin:0 auto;display:flex;gap:18px 28px;align-items:flex-end;flex-wrap:wrap}',
    '#cc-ew .cc-tx{flex:1 1 420px;min-width:0}',
    '#cc-ew h2:focus{outline:none}',
    '#cc-ew h2{margin:0 0 6px;font-size:15px;font-weight:700;color:#fff;letter-spacing:0}',
    '#cc-ew p{margin:0;font-size:13px;color:#bbb}',
    '#cc-ew a{color:' + TEAL + ';text-decoration:underline}',
    '#cc-ew .cc-kn{display:flex;gap:10px;flex-wrap:wrap;flex:0 0 auto}',
    '#cc-ew button{appearance:none;cursor:pointer;font:600 13px/1 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;border-radius:8px;padding:12px 18px;',
    'min-width:150px;border:1px solid ' + TEAL + '}',
    '#cc-ew .cc-ja,#cc-ew .cc-nein{background:' + TEAL + ';color:#06121a}',
    '#cc-ew .cc-mehr,#cc-ew .cc-speichern,#cc-ew .cc-zu{background:transparent;color:' + TEAL + '}',
    '#cc-ew button:focus-visible{outline:2px solid #fff;outline-offset:2px}',
    '#cc-ew .cc-wahl{flex-basis:100%;display:grid;gap:10px;margin-top:4px}',
    '#cc-ew label{display:flex;gap:10px;align-items:flex-start;font-size:13px;color:#ccc;cursor:pointer}',
    '#cc-ew label b{color:#fff;font-weight:600}',
    '#cc-ew input{margin-top:3px;accent-color:' + TEAL + ';width:16px;height:16px;flex:0 0 auto}',
    '#cc-ew button{text-align:center}',
    '@media(max-width:600px){#cc-ew{padding:12px 14px}#cc-ew .cc-in{gap:10px}#cc-ew .cc-tx{flex-basis:100%}#cc-ew .cc-kn{flex:1 1 100%;width:100%;gap:8px}',
    '#cc-ew h2{font-size:14px;margin-bottom:4px}#cc-ew p{font-size:12px;line-height:1.45}',
    // „Nur notwendige“ und „Alle akzeptieren“ gleich groß nebeneinander, „Einstellungen“ darunter
    '#cc-ew button{flex:1 1 40%;min-width:0;padding:11px 10px}#cc-ew .cc-mehr{order:3;flex-basis:100%;padding:8px 10px;border-color:transparent;text-decoration:underline}',
    '#cc-ew .cc-wahl ~ .cc-kn button{flex-basis:40%}}'
  ].join('');

  function datenschutzLink() {
    var a = document.querySelector('a[href$="datenschutz.html"]');
    return a ? a.getAttribute('href') : '/datenschutz.html';
  }

  var box = null, fokusVorher = null;

  function schliessen() {
    if (box) { box.parentNode.removeChild(box); box = null; }
    if (fokusVorher && fokusVorher.focus && document.contains(fokusVorher)) fokusVorher.focus();
    fokusVorher = null;
  }

  function speichern(w, auswahl) {
    var vorher = { google: E.google, remarketing: E.remarketing, clarity: E.clarity, karten: E.karten };
    wahl.v = VERSION;
    wahl.zeit = new Date().toISOString().slice(0, 10);
    ['statistik', 'google', 'remarketing', 'clarity', 'karten'].forEach(function (k) {
      wahl[k] = angebot(k) && !!w[k];
      E[k] = wahl[k];
    });
    wahl.angeboten = KATEGORIEN.slice();
    schreiben(wahl);
    E.entschieden = true;
    schliessen();
    if (window.ccZaehle) window.ccZaehle('Einwilligung', { auswahl: auswahl });

    var kartenOffen = false;
    try { kartenOffen = sessionStorage.getItem('cc-maps-ok') === '1'; } catch (e) {}
    if (!E.karten) { try { sessionStorage.removeItem('cc-maps-ok'); } catch (e) {} }
    var kartenGeladen = !!document.querySelector('.cc-map iframe[src]');
    var googleWeg = (vorher.google && !E.google) || (vorher.remarketing && !E.remarketing);
    var widerruf = googleWeg || (vorher.clarity && !E.clarity) ||
      (!E.karten && (vorher.karten || kartenOffen) && kartenGeladen);
    // Reste früherer Einwilligungen auch dann entfernen, wenn neu gefragt wurde (E war zurückgesetzt)
    if (!E.google && !E.remarketing) cookiesLoeschen(/^(_gcl_|_gac_|_ga)/);
    if (!E.google) { try { sessionStorage.removeItem('cc_gclid'); sessionStorage.removeItem('cc_herkunft'); } catch (e) {} }
    if (!E.clarity) cookiesLoeschen(/^(_clck|_clsk)$/);
    if (widerruf) {
      if (googleWeg && window.gtag) window.gtag('consent', 'update', googleZustimmung());
      if (vorher.clarity && !E.clarity) {
        if (window.clarity) window.clarity('consentv2', { ad_Storage: 'denied', analytics_Storage: 'denied' });
      }
      // Bereits geladene Skripte lassen sich nicht entladen: Seite neu laden
      setTimeout(function () { location.reload(); }, 50);
      return;
    }
    starten();
    document.dispatchEvent(new CustomEvent('cc:einwilligung', { detail: { karten: E.karten } }));
  }

  function zeigen(einstellungen) {
    if (!box) fokusVorher = document.activeElement;
    if (box) box.parentNode.removeChild(box);
    if (!document.getElementById('cc-ew-css')) {
      var st = document.createElement('style');
      st.id = 'cc-ew-css';
      st.textContent = CSS;
      document.head.appendChild(st);
    }
    box = document.createElement('div');
    box.id = 'cc-ew';
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-labelledby', 'cc-ew-t');
    box.setAttribute('aria-describedby', 'cc-ew-d');

    // Erste Ebene kurz (20.12.2026): Auf dem Handy verdeckte der lange Text über die Hälfte der Landingpage.
    // Zwecke, Empfänger samt USA, Freiwilligkeit, Widerruf und Link bleiben vorn; Rechtsgrundlagen in den Einstellungen.
    var zweck = ['eine erweiterte Statistik auf unserem eigenen Server'];
    if (angebot('google')) zweck.push('Google Ads (Erfolgsmessung und Remarketing)');
    if (angebot('clarity')) zweck.push('Microsoft Clarity (Heatmaps, Aufzeichnungen)');
    zweck.push('Google Maps ohne weiteren Klick');
    var dritte = ['Google'];
    if (angebot('clarity')) dritte.push('Microsoft');
    var liste = zweck.slice(0, -1).join(', ') + ' und ' + zweck[zweck.length - 1];

    var html = '<div class="cc-in"><div class="cc-tx">' +
      '<h2 id="cc-ew-t" tabindex="-1">Ihre Datenschutz-Einstellungen</h2>' +
      '<p id="cc-ew-d">Mit Ihrer Einwilligung nutzen wir ' + liste + '. ' +
      'Dabei gehen Daten an ' + dritte.join(' bzw. ') + ', auch in die USA. ' +
      'Freiwillig, die Seite funktioniert auch ohne; Widerruf jederzeit über „Cookie-Einstellungen“ am Seitenende. ' +
      (einstellungen ? 'Die Einwilligung umfasst den Zugriff auf Ihr Gerät (§ 25 TDDDG) und die anschließende Verarbeitung (Art. 6 Abs. 1 lit. a DSGVO). ' : '') +
      '<a href="' + datenschutzLink() + '">Datenschutzerklärung</a></p></div>';

    var kartenSitzung = false;
    try { kartenSitzung = sessionStorage.getItem('cc-maps-ok') === '1'; } catch (e) {}
    function feld(k, titel, text) {
      if (!angebot(k)) return '';
      var an = E[k] || (k === 'karten' && kartenSitzung);
      return '<label><input type="checkbox" name="' + k + '"' + (an ? ' checked' : '') + '><span><b>' + titel + '</b> – ' + text + '</span></label>';
    }

    if (einstellungen) {
      html += '<div class="cc-wahl">' +
        '<label><input type="checkbox" checked disabled><span><b>Notwendig</b> – speichert Ihre Auswahl; Grundzählung der Seitenaufrufe sowie von Anruf-, E-Mail- und Formular-Klicks ohne Cookies. Immer aktiv.</span></label>' +
        feld('statistik', 'Erweiterte Statistik', 'Lesezeit, Scrolltiefe, angeklickte Knöpfe und Links, Nutzung von Rechnern und Formularen (ohne Ihre Eingaben). Nur auf unserem eigenen Server, ohne Cookies, keine Weitergabe.') +
        feld('google', 'Google Ads: Erfolgsmessung', 'Cookie _gcl_aw (90 Tage). Meldet Anfragen sowie Anruf- und E-Mail-Klicks an Google. Die Google-Klick-ID wird mit Ihrer Anfrage gespeichert, damit wir Google melden können, ob daraus ein Auftrag wurde. Anbieter: Google Ireland Ltd.') +
        feld('remarketing', 'Google Ads: Remarketing', 'Google darf Ihren Besuch nutzen, um Ihnen später bei Google und auf Partnerseiten Anzeigen von uns zu zeigen; dafür setzt Google Cookies (bis zu 90 Tage auf unserer Domain). Anbieter: Google Ireland Ltd.') +
        feld('clarity', 'Microsoft Clarity', 'Heatmaps und Sitzungsaufzeichnungen, Eingaben werden ausgeblendet. Cookies bis zu ein Jahr. Microsoft nutzt die Daten auch für eigene Zwecke. Anbieter: Microsoft Ireland Operations Ltd.') +
        feld('karten', 'Google Maps', 'Karten ohne weiteren Klick anzeigen. Anbieter: Google Ireland Ltd.') +
        '</div><div class="cc-kn">' + (E.entschieden ? '<button type="button" class="cc-zu">Abbrechen</button>' : '') +
        '<button type="button" class="cc-nein">Alle ablehnen</button>' +
        '<button type="button" class="cc-speichern">Auswahl speichern</button>' +
        '<button type="button" class="cc-ja">Alle akzeptieren</button></div></div>';
    } else {
      html += '<div class="cc-kn"><button type="button" class="cc-mehr">Einstellungen</button>' +
        '<button type="button" class="cc-nein">Nur notwendige</button>' +
        '<button type="button" class="cc-ja">Alle akzeptieren</button></div></div>';
    }
    box.innerHTML = html;
    // Als erstes Element im <body>, damit Tastatur und Screenreader das Banner zuerst erreichen
    document.body.insertBefore(box, document.body.firstChild);
    var zu = box.querySelector('.cc-zu');
    if (zu) zu.addEventListener('click', schliessen);
    box.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && E.entschieden) schliessen();
    });

    box.querySelector('.cc-ja').addEventListener('click', function () {
      speichern({ statistik: true, google: true, remarketing: true, clarity: true, karten: true }, 'alle');
    });
    box.querySelector('.cc-nein').addEventListener('click', function () {
      speichern({}, 'notwendig');
    });
    var mehr = box.querySelector('.cc-mehr');
    if (mehr) mehr.addEventListener('click', function () { zeigen(true); });
    var sp = box.querySelector('.cc-speichern');
    if (sp) sp.addEventListener('click', function () {
      var w = {};
      KATEGORIEN.forEach(function (k) {
        var el = box.querySelector('input[name=' + k + ']');
        w[k] = !!(el && el.checked);
      });
      speichern(w, 'auswahl');
    });
    if (einstellungen) { var f = box.querySelector('input[name]'); if (f) f.focus(); }
    else if (fokusVorher && fokusVorher !== document.body) box.querySelector('#cc-ew-t').focus();
  }

  function fussLink() {
    if (!aktiv) return;
    var fuesse = document.querySelectorAll('footer');
    var ziel = fuesse.length ? fuesse[fuesse.length - 1] : null;
    var a = document.createElement('a');
    a.href = '#cookie-einstellungen';
    a.textContent = 'Cookie-Einstellungen';
    a.setAttribute('data-cc-einwilligung', '1');
    if (ziel) {
      var ds = ziel.querySelector('a[href$="datenschutz.html"]');
      if (ds && ds.parentNode) {
        var abstand = document.createTextNode(' ');
        a.className = ds.className;
        ds.parentNode.insertBefore(a, ds.nextSibling);
        ds.parentNode.insertBefore(abstand, a);
      } else {
        var d = document.createElement('div');
        d.style.marginTop = '8px';
        d.appendChild(a);
        ziel.appendChild(d);
      }
    } else {
      // Seiten ohne <footer> (404, Broschüre): kleiner Link am Seitenende
      var p = document.createElement('p');
      p.style.cssText = 'text-align:center;font-size:12px;margin:24px 0;opacity:.75';
      a.style.color = 'inherit';
      p.appendChild(a);
      document.body.appendChild(p);
    }
  }

  document.addEventListener('click', function (e) {
    var t = e.target && e.target.closest && e.target.closest('[data-cc-einwilligung], a[href="#cookie-einstellungen"]');
    if (!t || !aktiv) return;
    e.preventDefault();
    zeigen(true);
  });

  function starten() {
    googleLaden();
    clarityLaden();
    herkunftMerken();
  }

  function init() {
    fussLink();
    starten();
    if (aktiv && !E.entschieden) zeigen(false);
    if (aktiv && location.hash === '#cookie-einstellungen') zeigen(true);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
