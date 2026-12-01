/* Besucherstatistik ohne Cookies und ohne Browser-Speicher (Umami, eigener Server, 30.11.2026).
   Gemeldet werden nur Seite, Herkunftsseite und Seitentitel. Keine Bildschirmgröße, keine
   Sprache, kein localStorage. Von der Adresse bleibt nur der Parameter ?quelle= erhalten.
   Seit 01.12.2026 zusätzlich drei Ereignisse: Klick auf eine Telefonnummer („Anruf“), auf eine
   E-Mail-Adresse („E-Mail“) und erfolgreich abgeschicktes Kontaktformular („Formular“, wird von
   den Formularen über window.ccZaehle gemeldet). Formularinhalte werden nie übertragen. */
(function () {
  if (location.hostname !== 'cleanconnect.de') return;
  var q = new URLSearchParams(location.search).get('quelle');
  var url = location.pathname + (q ? '?quelle=' + encodeURIComponent(q) : '');
  var ref = document.referrer;
  if (ref && ref.indexOf('https://cleanconnect.de') === 0) ref = '';

  function senden(zusatz) {
    var payload = { website: '89ce3c4f-694e-457c-be6c-19c80c04d46b', hostname: location.hostname,
      url: url, referrer: ref, title: document.title };
    for (var k in zusatz) payload[k] = zusatz[k];
    try {
      fetch('https://statistik.cleanconnect.de/api/send', {
        method: 'POST', keepalive: true, credentials: 'omit',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ type: 'event', payload: payload })
      }).catch(function () {});
    } catch (e) {}
  }

  senden({});

  window.ccZaehle = function (name, daten) { senden({ name: name, data: daten || {} }); };

  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest && e.target.closest('a[href^="tel:"], a[href^="mailto:"]');
    if (!a) return;
    var h = a.getAttribute('href');
    if (h.indexOf('tel:') === 0) {
      window.ccZaehle('Anruf', { nummer: h.indexOf('1579') > -1 ? 'mobil' : 'festnetz' });
    } else {
      window.ccZaehle('E-Mail', { adresse: h.slice(7).split('?')[0] });
    }
  }, true);
})();
