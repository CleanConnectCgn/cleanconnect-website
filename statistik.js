/* Besucherstatistik ohne Cookies und ohne Browser-Speicher (Umami, eigener Server, 30.11.2026).
   Gemeldet werden nur Seite, Herkunftsseite und Seitentitel. Keine Bildschirmgröße, keine
   Sprache, kein localStorage. Von der Adresse bleibt nur der Parameter ?quelle= erhalten. */
(function () {
  if (location.hostname !== 'cleanconnect.de') return;
  var q = new URLSearchParams(location.search).get('quelle');
  var url = location.pathname + (q ? '?quelle=' + encodeURIComponent(q) : '');
  var ref = document.referrer;
  if (ref && ref.indexOf('https://cleanconnect.de') === 0) ref = '';
  try {
    fetch('https://statistik.cleanconnect.de/api/send', {
      method: 'POST', keepalive: true, credentials: 'omit',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ type: 'event', payload: {
        website: '89ce3c4f-694e-457c-be6c-19c80c04d46b', hostname: location.hostname,
        url: url, referrer: ref, title: document.title } })
    }).catch(function () {});
  } catch (e) {}
})();
