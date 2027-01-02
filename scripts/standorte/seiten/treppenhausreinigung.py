"""Treppenhausreinigung je Ort (Umbau 01.12.2026, 10 Orte ohne Köln). Design: Altbau-Grau (Putz, Anthrazit, wenig Messing),
Signatur = Etagen-Leiste mit Umlage je Wohnung. Texte: inhalte/treppenhausreinigung.py.
Rechenmodell wie standorte/rechner.js (treppenhaus): Pauschale = clamp(150, 300, (95 + Etagen × 25) × Turnus + Keller 20), angezeigt als Spanne (×0,9 bis ×1,15, auf 10 € gerundet, unten mind. 150),
Turnus 1 (wöchentlich) oder 0,6 (alle zwei Wochen). Umlage je Wohnung = Pauschale × 1,19 / Wohnungen (brutto, 19 % MwSt.).
Umlagefähigkeit: § 2 Nr. 9 BetrKV, nur wenn der Mietvertrag es vorsieht.
"""
from seiten.gemeinsam import (gebiet_chips, ORTE, LEISTUNGEN, ORT_REIHENFOLGE, e, eur, zahl, kopf, nav, hauptseite_hinweis, fragen_html, kontakt,
                              karte, nachbar_links, weitere_leistungen, vorher_nachher, fuss, km_buero, TREPPENHAUS,
                              beispiel_treppenhaus, pruefe_inhalt, RECHEN_HINWEIS)
from inhalte.treppenhausreinigung import INHALT

LK = "treppenhausreinigung"
pruefe_inhalt(LK, INHALT)

CSS = """
/* Preis inkl. MwSt. (PAngV) */
.brutto{display:block;font-weight:800}
:root{--putz:#e7e5e0;--papier:#f5f4f1;--tinte:#25272a;--leise:#5b5e62;--linie:#c8c5be;--stein:#3b4249;--stein-hell:#d9d6cf;--messing:#7d6226;--teal:#00C5C4;--nacht:#2a2d30}
body{background:var(--putz);color:var(--tinte)}
a{color:var(--stein)}
.huelle{max-width:1100px;margin:0 auto;padding:0 22px}
.kopf-teil{padding:30px 0 34px;border-bottom:1px solid var(--linie)}
.kopf-gitter{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,.9fr);gap:40px;align-items:end}
.marke{font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--messing)}
h1{font-size:clamp(29px,4.6vw,50px);line-height:1.08;letter-spacing:-.02em;margin-top:12px}
h1 span{display:block;margin-top:10px;font-size:.5em;line-height:1.3;font-weight:500;letter-spacing:0;color:var(--leise)}
.unter{margin-top:18px;font-size:17.5px;color:#383b3f;max-width:640px}
.schild{background:var(--papier);border:2px solid var(--stein);border-radius:6px;padding:18px 20px;display:grid;gap:12px;box-shadow:inset 0 0 0 4px var(--papier),inset 0 0 0 5px var(--linie)}
.schild p{font-size:13px;color:var(--leise)}
.schild b{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-size:22px;line-height:1.15;color:var(--tinte)}
.cc-hauptseite{margin:20px 0 0;padding:12px 16px;border-left:4px solid var(--messing);background:var(--papier);font-size:14.5px;color:#383b3f;max-width:760px}
.knopf{display:inline-flex;align-items:center;min-height:44px;padding:11px 22px;border-radius:6px;font-weight:600;font-size:15px;text-decoration:none;border:2px solid var(--stein);color:var(--stein);background:transparent}
.knopf:hover{background:var(--stein);color:#fff}
.knopf-haupt{background:var(--stein);color:#fff}
.knoepfe{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}
/* Etagen-Leiste */
.leiste{padding:54px 0 60px;background:var(--nacht);color:#ecebe7}
.leiste h2{color:#fff;max-width:760px}
.leiste .vor{margin-top:10px;color:#c2c2bd;max-width:660px}
.werk{display:grid;grid-template-columns:230px minmax(0,1fr) minmax(0,.9fr);gap:0;margin-top:28px;background:var(--papier);color:var(--tinte);border-radius:8px;overflow:hidden}
.haus{background:var(--stein-hell);padding:16px 10px;display:flex;align-items:flex-end;justify-content:center;border-right:1px solid var(--linie)}
.haus svg{width:100%;max-width:210px;height:auto}
.eingabe{padding:22px 24px;display:grid;gap:16px;align-content:start}
.eingabe h3{font-size:17px}
.feld label{display:flex;justify-content:space-between;gap:10px;font-size:14px;color:var(--leise);margin-bottom:6px}
.feld output{font-weight:700;color:var(--tinte);font-variant-numeric:tabular-nums}
.feld input[type=range]{width:100%;height:30px;accent-color:var(--stein)}
.feld select{width:100%;min-height:44px;border:1.5px solid var(--linie);border-radius:6px;padding:9px 11px;font:inherit;font-size:15px;background:#fff;color:var(--tinte)}
.zwei-felder{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.ergebnis{padding:22px 24px;background:#fff;border-left:1px solid var(--linie);display:grid;gap:14px;align-content:start}
.zahl{border-bottom:1px solid var(--linie);padding-bottom:12px}
.zahl:last-of-type{border-bottom:0}
.zahl span{display:block;font-size:12.5px;color:var(--leise)}
.zahl b{font-family:'Plus Jakarta Sans',sans-serif;font-size:28px;line-height:1.1;font-variant-numeric:tabular-nums}
.zahl small{display:block;font-size:13px;color:var(--leise)}
.weg-rechnung{font-size:13px;color:var(--leise)}
/* Abschnitte */
.abschnitt{padding:64px 0}
.abschnitt.hell{background:var(--papier)}
h2{font-size:clamp(24px,3vw,34px);line-height:1.15;letter-spacing:-.015em;max-width:760px}
h3{font-size:18px;line-height:1.3}
.klingel{list-style:none;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:26px}
.klingel li{background:var(--papier);border:1px solid var(--linie);border-radius:6px;padding:0;display:grid;grid-template-columns:auto minmax(0,1fr);overflow:hidden}
.klingel b{display:flex;align-items:center;padding:14px 16px;background:var(--stein);color:#fff;font-family:'Plus Jakarta Sans',sans-serif;font-size:15px;max-width:150px;line-height:1.25}
.klingel span{padding:14px 16px;font-size:14.5px;color:#383b3f}
.text-spalte{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,.9fr);gap:44px;align-items:start}
.text-spalte p{color:#383b3f}
.text-spalte p+p{margin-top:12px}
.umlage{background:var(--papier);border:1px solid var(--linie);border-top:4px solid var(--messing);border-radius:6px;padding:18px 20px}
.umlage p{font-size:14.5px;color:#383b3f}
.umlage h3{margin-bottom:8px}
.weg{margin-top:18px;font-size:14px;color:var(--leise)}
.weg b{font-family:'Plus Jakarta Sans',sans-serif;color:var(--stein);font-size:20px}
.beleg{margin-top:24px;width:100%;border-collapse:collapse;background:var(--papier);font-size:14.5px}
.beleg caption{caption-side:top;text-align:left;font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;padding:0 0 10px;font-size:15px}
.beleg th,.beleg td{border:1px solid var(--linie);padding:10px 12px;text-align:left;vertical-align:top}
.beleg th{background:var(--stein-hell);font-weight:600;font-size:13px}
.beleg td b{font-family:'Plus Jakarta Sans',sans-serif}
.beispiel-text{margin-top:14px;max-width:760px;color:#383b3f}
.fragen-gitter{display:grid;grid-template-columns:minmax(0,.7fr) minmax(0,1.3fr);gap:40px;align-items:start}
.fragen details{border-top:1px solid var(--linie);padding:15px 0}
.fragen details:last-child{border-bottom:1px solid var(--linie)}
.fragen summary{cursor:pointer;min-height:40px;font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;font-size:16.5px;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:18px}
.fragen summary::-webkit-details-marker{display:none}
.fragen summary::after{content:"+";color:var(--messing);font-size:22px;line-height:1}
.fragen details[open] summary::after{content:"–"}
.fragen p{margin-top:8px;color:#4a4d51;max-width:700px}
.cc-vn{margin-top:30px}
.cc-vn h3{margin-bottom:4px}
.cc-vn p{color:var(--leise);margin:4px 0 12px;max-width:700px}
.cc-vn-bilder{display:grid;grid-template-columns:1fr 1fr;gap:10px;max-width:560px}
.cc-vn figure{position:relative;border-radius:6px;overflow:hidden;aspect-ratio:3/4}
.cc-vn img{width:100%;height:100%;object-fit:cover}
.cc-vn figcaption{position:absolute;left:8px;top:8px;background:rgba(37,39,42,.85);color:#fff;font-size:12px;padding:3px 9px;border-radius:3px}
.gebiet{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:30px;margin-top:22px;align-items:start}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips span{background:var(--putz);border:1px solid var(--linie);border-radius:4px;padding:5px 11px;font-size:13.5px}
.klein{font-size:14px;color:var(--leise);margin-top:14px}
.cc-map{border-radius:6px;overflow:hidden;border:1px solid var(--linie)}
.mehr{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.mehr a{font-size:13.5px;text-decoration:none;border:1px solid var(--linie);border-radius:4px;padding:9px 12px;min-height:40px;display:inline-flex;align-items:center;color:var(--tinte);background:var(--papier)}
.mehr a:hover{border-color:var(--stein)}
.cc-kontakt{background:var(--stein);color:#fff;border-radius:8px;padding:32px;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:28px;align-items:center}
.cc-kontakt h2{color:#fff}
.cc-kontakt p{color:#d3d4d0;margin:8px 0 18px}
.cc-kontakt ul{list-style:none;display:grid;gap:8px;font-size:15px;color:#d3d4d0}
.cc-kontakt a{color:#fff}
.cc-knopf{display:inline-flex;align-items:center;min-height:44px;padding:11px 22px;border-radius:6px;background:var(--teal);color:#06302f!important;font-weight:700;text-decoration:none}
@media (max-width:980px){.werk{grid-template-columns:1fr 1fr}.haus{grid-column:1/-1;border-right:0;border-bottom:1px solid var(--linie)}.haus svg{max-width:260px}.ergebnis{border-left:0}.kopf-gitter,.text-spalte,.fragen-gitter{grid-template-columns:1fr}}
@media (max-width:700px){.werk,.gebiet,.cc-kontakt,.klingel{grid-template-columns:1fr}.ergebnis{border-top:1px solid var(--linie)}.cc-kontakt{padding:24px}.klingel b{max-width:none}.beleg{font-size:13.5px}.beleg th,.beleg td{padding:8px}}
@media (max-width:700px){.beleg thead{position:absolute;left:-9999px}.beleg,.beleg tbody,.beleg tr,.beleg td{display:block;width:100%}.beleg td{display:flex;justify-content:space-between;gap:14px;border-top:0}.beleg td::before{content:attr(data-l);color:var(--leise);font-size:13px}.beleg tr{border:1px solid var(--linie)}}
@media (max-width:420px){.klingel li{grid-template-columns:1fr}.zwei-felder{grid-template-columns:1fr}}
"""

SKRIPT = r"""
(function () {
  var f = document.getElementById('tform'), svg = document.getElementById('t-haus');
  if (!f) return;
  var NS = 'http://www.w3.org/2000/svg';
  var fmt = function (n, d) { return n.toLocaleString('de-DE', {minimumFractionDigits: d, maximumFractionDigits: d}); };
  function el(n, a, txt) { var x = document.createElementNS(NS, n); for (var k in a) x.setAttribute(k, a[k]); if (txt) x.textContent = txt; svg.appendChild(x); return x; }
  function rechne() {
    var etagen = +f.elements.etagen.value, je = +f.elements.je.value, turnus = +f.elements.turnus.value, keller = +f.elements.keller.value;
    var wohnungen = etagen * je;
    document.getElementById('o-etagen').textContent = etagen;
    var roh = (95 + etagen * 25) * turnus + keller;
    var p = Math.min(300, Math.max(150, roh));
    var u = p * 1.19 / wohnungen;
    var pu = Math.max(150, Math.floor(p * 0.9 / 10 + 0.5) * 10), po = Math.min(300, Math.floor(p * 1.15 / 10 + 0.5) * 10);
    document.getElementById('t-pauschale').textContent = fmt(pu, 0) + '–' + fmt(po, 0) + ' €';
    document.getElementById('t-brutto').textContent = fmt(Math.round(pu * 119 / 100), 0) + '–' + fmt(Math.round(po * 119 / 100), 0) + ' €';
    document.getElementById('t-umlage').textContent = 'ca. ' + fmt(u, 2) + ' €';
    document.getElementById('t-wohn').textContent = wohnungen + ' Wohnungen, brutto mit 19 % MwSt.';
    var weg = '(95 + ' + etagen + ' × 25) × ' + (turnus === 1 ? '1' : '0,6') + (keller ? ' + 20' : '') + ' = ' + fmt(roh, 0) + ' €';
    var rand = roh < 150 ? ', auf die Untergrenze von 150 € gesetzt' : (roh > 300 ? ', auf die Obergrenze von 300 € begrenzt' : '');
    document.getElementById('t-weg').textContent = 'Rechenweg, netto: ' + weg + rand + '.';
    // Haus zeichnen
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var W = 220, links = 34, breite = 160, fh = Math.min(34, 330 / etagen), oben = 40, hoehe = etagen * fh;
    var kh = keller ? 22 : 0, boden = oben + hoehe;
    el('polygon', {points: (links - 8) + ',' + oben + ' ' + (links + breite / 2) + ',' + (oben - 26) + ' ' + (links + breite + 8) + ',' + oben, fill: '#3b4249'});
    for (var i = 0; i < etagen; i++) {
      var y = boden - (i + 1) * fh;
      el('rect', {x: links, y: y, width: breite, height: fh, fill: i % 2 ? '#e9e7e2' : '#f5f4f1', stroke: '#9d9a93', 'stroke-width': 1});
      var fw = Math.min(18, (breite - 20) / je - 8);
      for (var k = 0; k < je; k++) {
        var cx = links + 10 + (breite - 20) * (k + 0.5) / je;
        el('rect', {x: cx - fw / 2, y: y + fh * 0.22, width: fw, height: fh * 0.5, fill: '#b9cbd3', stroke: '#6f7f86', 'stroke-width': 0.8});
      }
      el('text', {x: 4, y: y + fh * 0.62, 'font-size': 10, fill: '#5b5e62', 'font-family': 'Inter, sans-serif'}, i === 0 ? 'EG' : String(i));
    }
    // Treppenlauf
    var pts = [];
    for (var j = 0; j <= etagen; j++) { pts.push((j % 2 === 0 ? links + 22 : links + breite - 22) + ',' + (boden - j * fh)); }
    el('polyline', {points: pts.join(' '), fill: 'none', stroke: '#7d6226', 'stroke-width': 3, 'stroke-linejoin': 'round', 'stroke-linecap': 'round', opacity: 0.9});
    if (keller) {
      el('rect', {x: links, y: boden, width: breite, height: kh, fill: '#5b5e62'});
      el('text', {x: links + breite / 2, y: boden + 15, 'text-anchor': 'middle', 'font-size': 11, fill: '#fff', 'font-family': 'Inter, sans-serif'}, 'Kellerflur');
    }
    el('line', {x1: 6, y1: boden + kh, x2: W - 6, y2: boden + kh, stroke: '#3b4249', 'stroke-width': 2});
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + (boden + kh + 8));
    svg.setAttribute('aria-label', 'Skizze: Haus mit ' + etagen + ' Etagen und ' + wohnungen + ' Wohnungen' + (keller ? ', mit Kellerflur' : ''));
  }
  f.addEventListener('input', rechne); f.addEventListener('change', rechne); rechne();
})();
"""


def _opt(werte, aktuell):
    return "".join(f'<option value="{v}"{" selected" if v == aktuell else ""}>{e(t)}</option>' for v, t in werte)


def render(ort):
    i, o, l = INHALT[ort], ORTE[ort], LEISTUNGEN[LK]
    b = i["beispiel"]
    wohnungen = b["etagen"] * b["je"]
    rechnung = beispiel_treppenhaus(b["etagen"], b["woechentlich"], b["keller"], wohnungen)
    umlage = rechnung["je_wohnung_brutto"]
    d = km_buero(ort)
    om = i["ortsmodul"]
    idx = ORT_REIHENFOLGE.index(ort)
    vn_html = vorher_nachher(LK, 1) if idx % 4 == 0 else ""
    hinweis = hauptseite_hinweis(LK, ort)
    teile = [
        kopf(LK, ort, i["titel"], i["meta"], CSS, i["fragen"], bild=None,
             extra_schema={"offers": {"@type": "AggregateOffer", "lowPrice": TREPPENHAUS[0], "highPrice": TREPPENHAUS[1],
                                      "priceCurrency": "EUR", "offerCount": 1}}),
        nav("#25272a"),
        '<main id="main">',
        f'<section class="kopf-teil"><div class="huelle"><div class="kopf-gitter"><div>'
        f'<p class="marke">Treppenhausreinigung · {e(o["name"])} · Hausverwaltungen und WEG</p>'
        f'<h1>{i["h1"]}</h1><p class="unter">{e(i["einstieg"])}</p>'
        '<div class="knoepfe"><a class="knopf knopf-haupt" href="#leiste">Pauschale und Umlage berechnen</a>'
        f'<a class="knopf" href="tel:+4922195490625">0221 95490625</a></div></div>'
        f'<aside class="schild" aria-label="Eckdaten"><p>Pauschale je Treppenhaus</p><b>150 bis 300 € netto im Monat</b><b class="brutto">178,50 bis 357 € inkl. MwSt.</b>'
        f'<p>Luftlinie bis zu unserem Büro</p><b>{d} km</b></aside></div>'
        + hinweis + "</div></section>",
        # Etagen-Leiste
        f'<section class="leiste" id="leiste" aria-labelledby="leiste-titel"><div class="huelle">'
        f'<h2 id="leiste-titel">Ihr Treppenhaus {e(o["in"])}: Pauschale und Umlage je Wohnung</h2>'
        '<p class="vor">Stellen Sie Etagen, Wohnungen und Turnus ein. Die Leiste zeigt das Haus und rechnet mit.</p>'
        '<div class="werk"><div class="haus"><svg id="t-haus" viewBox="0 0 220 420" role="img" aria-label="Skizze des Hauses"></svg></div>'
        '<form class="eingabe" id="tform" onsubmit="return false" aria-label="Angaben zum Haus"><h3>Das Haus</h3>'
        f'<div class="feld"><label for="t-etagen">Etagen <output id="o-etagen">{b["etagen"]}</output></label>'
        f'<input id="t-etagen" name="etagen" type="range" min="1" max="15" value="{b["etagen"]}"></div>'
        '<div class="zwei-felder"><div class="feld"><label for="t-je">Wohnungen je Etage</label>'
        f'<select id="t-je" name="je">{_opt([(n, str(n)) for n in range(1, 7)], b["je"])}</select></div>'
        '<div class="feld"><label for="t-turnus">Turnus</label>'
        f'<select id="t-turnus" name="turnus">{_opt([("1", "wöchentlich"), ("0.6", "alle zwei Wochen")], "1" if b["woechentlich"] else "0.6")}</select></div></div>'
        '<div class="feld"><label for="t-keller">Kellerflur</label>'
        f'<select id="t-keller" name="keller">{_opt([("0", "nicht mitreinigen"), ("20", "mitreinigen")], "20" if b["keller"] else "0")}</select></div></form>'
        '<div class="ergebnis" aria-live="polite">'
        f'<div class="zahl" data-brutto><span>Pauschale, netto</span><b id="t-pauschale">{rechnung["txt"]}</b><span>Pauschale, inkl. MwSt.</span><b id="t-brutto">{rechnung["brutto_txt"]}</b><small>pro Monat für das ganze Treppenhaus</small></div>'
        f'<div class="zahl" data-brutto><span>Umlage je Wohnung</span><b id="t-umlage">{zahl(umlage, 2)} €</b><small id="t-wohn">{wohnungen} Wohnungen, brutto mit 19 % MwSt.</small></div>'
        '<p class="weg-rechnung" id="t-weg"></p>'
        f'<p class="weg-rechnung">{e(RECHEN_HINWEIS)}</p></div></div></div></section>',
        # Bestand (Klingelbrett)
        f'<section class="abschnitt"><div class="huelle"><h2>{e(om["titel"])}</h2><ul class="klingel">'
        + "".join(f"<li><b>{e(n)}</b><span>{e(t)}</span></li>" for n, t in om["items"])
        + "</ul></div></section>",
        # Text + Umlage
        f'<section class="abschnitt hell"><div class="huelle"><div class="text-spalte"><div><h2>{e(i["lokal_titel"])}</h2>'
        + "".join(f"<p>{e(x)}</p>" for x in i["lokal"])
        + f'<p class="weg">Von unserem Büro in Köln-Rath/Heumar sind es <b>{d} km</b> Luftlinie bis zur Ortsmitte, so weit ist es für unser Team bis zu Ihrem Haus.</p></div>'
        '<aside class="umlage"><h3>Umlage auf die Mieter</h3>'
        '<p>Die Reinigung gemeinsam genutzter Treppen und Flure gehört zu den Kosten der Gebäudereinigung nach § 2 Nr. 9 BetrKV. Umlegen dürfen Sie sie nur, wenn der Mietvertrag es vorsieht.</p><p>Die Zahl je Wohnung geht von gleichen Anteilen aus. Üblich ist die Verteilung nach Wohnfläche oder dem im Mietvertrag vereinbarten Schlüssel.</p></aside>'
        "</div></div></section>",
        # Rechenbeispiel als Tabelle
        '<section class="abschnitt"><div class="huelle"><h2>Rechenbeispiel</h2>'
        f'<p class="beispiel-text"><b>Annahme.</b> {e(b["text"])}</p>'
        '<table class="beleg"><caption>Die Rechnung</caption><thead><tr><th scope="col">Etagen</th><th scope="col">Wohnungen</th>'
        '<th scope="col">Turnus</th><th scope="col">Keller</th><th scope="col">Pauschale netto</th><th scope="col">Pauschale inkl. MwSt.</th><th scope="col">Umlage je Wohnung</th></tr></thead><tbody><tr>'
        f'<td data-l="Etagen">{b["etagen"]}</td><td data-l="Wohnungen">{wohnungen}</td><td data-l="Turnus">{"wöchentlich" if b["woechentlich"] else "alle zwei Wochen"}</td><td data-l="Keller">{"ja" if b["keller"] else "nein"}</td>'
        f'<td data-brutto data-l="Pauschale netto">{rechnung["txt"]} im Monat</td><td data-brutto data-l="Pauschale inkl. MwSt."><b>{rechnung["brutto_txt"]}</b> im Monat</td><td data-l="Umlage je Wohnung"><b>{zahl(umlage, 2)} €</b> brutto im Monat</td></tr></tbody></table>'
        f'<p class="beispiel-text">{e(RECHEN_HINWEIS)}</p></div></section>',
        # Fragen
        f'<section class="abschnitt hell"><div class="huelle"><div class="fragen-gitter"><h2>{e(i["fragen_titel"])}</h2>'
        f'<div class="fragen">{fragen_html(i["fragen"])}</div></div>'
        + (f'<h3 style="margin-top:44px">Ein Treppenhaus nach dem Umbau</h3>{vn_html}' if vn_html else "")
        + "</div></section>",
        # Gebiet
        f'<section class="abschnitt"><div class="huelle"><h2>Treppenhäuser in ganz {e(o["name"])}</h2><div class="gebiet"><div><div class="chips">'
        + gebiet_chips(ort, i["stadtteile"])
        + f'</div><p class="klein">{nachbar_links(LK, ort)}</p><div class="mehr">{weitere_leistungen(LK, ort)}</div></div>{karte(ort)}</div></div></section>',
        f'<section class="abschnitt hell"><div class="huelle">{kontakt(LK, ort, i["kontakt_titel"], i.get("kontakt_text"))}</div></section>',
        "</main>",
        fuss(eigenes_skript=SKRIPT),
    ]
    return "\n".join(teile)
