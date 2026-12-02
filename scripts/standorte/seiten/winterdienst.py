"""Winterdienst je Ort (Umbau 01.12.2026, 10 Orte ohne Köln). Design: Winternacht (dunkel, Eisblau), Signatur =
Fristen-Zeitleiste nach der Satzung DIESER Stadt. Zusätzlich Flächenschätzer wie rechner.js (winter): Gehweg × Räumbreite
laut Satzung + Zugänge + Parkplatz, ohne Preis. KEINE Euro-Beträge außer Bußgeldern aus der Satzung.
Texte und Satzungsangaben: inhalte/winterdienst.py (Quelle je Ort als Link auf der Seite).
"""
from seiten.gemeinsam import (ORTE, LEISTUNGEN, ORT_REIHENFOLGE, e, kopf, nav, hauptseite_hinweis, fragen_html, kontakt, karte,
                              nachbar_links, weitere_leistungen, fuss, km_buero, pruefe_inhalt)
from inhalte.winterdienst import INHALT

LK = "winterdienst"
pruefe_inhalt(LK, INHALT)


def _zahl1(n):
    s = f"{n:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s[:-2] if s.endswith(",0") else s


CSS = """
:root{--nacht:#0e1722;--nacht2:#142230;--tafel:#1a2c3d;--linie:#2b4258;--text:#e8f0f5;--leise:#a3b7c5;--eis:#8fdcee;--eis-tief:#2f6f86;--teal:#00C5C4;--schnee:#f4f8fa}
body{background:var(--nacht);color:var(--text)}
a{color:var(--eis)}
.huelle{max-width:1100px;margin:0 auto;padding:0 22px}
.cc-nav a.zurueck{color:#cfe2ec!important}
.kopf-teil{padding:34px 0 46px;background:linear-gradient(180deg,#0e1722 0%,#13263a 100%)}
.kopf-gitter{display:grid;grid-template-columns:minmax(0,1.7fr) minmax(0,.9fr);gap:40px;align-items:start}
.marke{font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--eis)}
h1{font-size:clamp(30px,4.8vw,52px);line-height:1.07;letter-spacing:-.02em;margin-top:12px;color:#fff}
h1 span{display:block;margin-top:12px;font-size:.45em;line-height:1.35;font-weight:500;letter-spacing:0;color:var(--leise)}
.unter{margin-top:18px;font-size:17.5px;color:#cbd9e2;max-width:640px}
.stand{background:var(--tafel);border:1px solid var(--linie);border-radius:10px;padding:18px 20px;font-size:14px;color:var(--leise);display:grid;gap:8px}
.stand b{display:block;color:#fff;font-family:'Plus Jakarta Sans',sans-serif;font-size:16px;line-height:1.3}
.stand a{overflow-wrap:anywhere}
.cc-hauptseite{margin:24px 0 0;padding:12px 16px;border-left:4px solid var(--eis);background:var(--tafel);font-size:14.5px;color:#cbd9e2;max-width:780px}
.knoepfe{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}
.knopf{display:inline-flex;align-items:center;min-height:44px;padding:11px 22px;border-radius:999px;font-weight:600;font-size:15px;text-decoration:none;border:1.5px solid var(--eis);color:var(--eis)}
.knopf:hover{background:var(--eis);color:#06222c}
.knopf-haupt{background:var(--eis);color:#06222c}
h2{font-size:clamp(24px,3vw,34px);line-height:1.15;letter-spacing:-.015em;color:#fff;max-width:780px}
h3{font-size:18px;line-height:1.3;color:#fff}
.abschnitt{padding:64px 0;border-top:1px solid var(--linie)}
.abschnitt.tief{background:var(--nacht2)}
/* Satzung in vier Zahlen */
.vier{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1px;background:var(--linie);border:1px solid var(--linie);border-radius:10px;overflow:hidden;margin-top:26px}
.vier>div{background:var(--tafel);padding:20px}
.vier span{display:block;font-size:12.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--eis)}
.vier b{display:block;margin:8px 0 6px;font-family:'Plus Jakarta Sans',sans-serif;font-size:22px;line-height:1.2;color:#fff}
.vier p{font-size:14px;color:var(--leise)}
.vier small{display:block;margin-top:8px;font-size:12.5px;color:var(--eis)}
/* Zeitleiste */
.zeitwerk{margin-top:28px;background:var(--tafel);border:1px solid var(--linie);border-radius:12px;padding:26px 26px 28px}
.felder{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:26px;align-items:end}
.feld label{display:flex;justify-content:space-between;gap:10px;font-size:14px;color:var(--leise);margin-bottom:6px}
.feld output{font-weight:700;color:#fff;font-variant-numeric:tabular-nums}
.feld input[type=range]{width:100%;height:32px;accent-color:var(--eis)}
.feld select,.feld input[type=number]{width:100%;min-height:44px;border:1.5px solid var(--linie);border-radius:8px;padding:9px 11px;font:inherit;font-size:15px;background:var(--nacht);color:#fff}
.bahn{position:relative;display:flex;height:46px;margin-top:26px;border-radius:8px;overflow:hidden;border:1px solid var(--linie)}
.bahn .seg{display:flex;align-items:center;justify-content:center;font-size:12px;color:#dbe9f1;white-space:nowrap;overflow:hidden}
.seg.nacht{background:#1c3652}
.seg.tag{background:#2f6f86;color:#fff}
.seg.abend{background:#1c3652}
.marke-zeit{position:absolute;top:-6px;bottom:-6px;width:4px;margin-left:-2px;background:#fff;border-radius:2px;box-shadow:0 0 0 2px rgba(14,23,34,.8)}
.skala{position:relative;height:34px;margin-top:6px;font-size:12px;color:var(--leise)}
.skala span{position:absolute;transform:translateX(-50%);white-space:nowrap}
.skala span:first-child{transform:none}
.skala span:last-child{transform:translateX(-100%)}
.antwort{margin-top:14px;background:var(--nacht);border:1px solid var(--linie);border-left:4px solid var(--eis);border-radius:8px;padding:16px 18px}
.antwort b{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-size:24px;line-height:1.2;color:#fff}
.antwort p{margin-top:6px;font-size:14.5px;color:#cbd9e2}
.wortlaut{margin-top:16px;display:grid;grid-template-columns:1fr 1fr;gap:14px;font-size:14px;color:var(--leise)}
.wortlaut p b{color:#fff;display:block;font-size:12.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--eis);margin-bottom:3px}
/* Fläche */
.flaeche{margin-top:28px;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:0;border:1px solid var(--linie);border-radius:12px;overflow:hidden}
.flaeche form{padding:24px;display:grid;grid-template-columns:1fr 1fr;gap:16px;background:var(--tafel);align-content:start}
.flaeche .hinweis{grid-column:1/-1;font-size:13px;color:var(--leise)}
.flaeche .aus{padding:24px;background:var(--nacht);display:grid;gap:14px;align-content:start}
.aus div{border-bottom:1px solid var(--linie);padding-bottom:12px}
.aus div:last-child{border:0;padding:0}
.aus span{display:block;font-size:12.5px;color:var(--leise)}
.aus b{font-family:'Plus Jakarta Sans',sans-serif;font-size:30px;line-height:1.1;color:#fff;font-variant-numeric:tabular-nums}
.aus small{display:block;font-size:13px;color:var(--leise)}
.beispiel-text{margin-top:14px;max-width:760px;color:#cbd9e2}
.beispiel-text b{color:#fff}
/* Besonderheiten */
.zeitstrahl{list-style:none;margin-top:26px;border-left:2px solid var(--eis-tief);padding-left:0;display:grid;gap:0;max-width:860px}
.zeitstrahl li{position:relative;padding:0 0 22px 28px}
.zeitstrahl li::before{content:"";position:absolute;left:-7px;top:6px;width:12px;height:12px;border-radius:50%;background:var(--eis);border:2px solid var(--nacht)}
.zeitstrahl b{display:block;font-family:'Plus Jakarta Sans',sans-serif;color:#fff;font-size:17px}
.zeitstrahl span{color:#cbd9e2;font-size:15px}
.zwei{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,.9fr);gap:44px;align-items:start}
.zwei p{color:#cbd9e2}
.zwei p+p{margin-top:12px}
.wer{background:var(--tafel);border:1px solid var(--linie);border-top:4px solid var(--eis);border-radius:10px;padding:20px}
.wer p{font-size:14.5px;color:#cbd9e2}
.wer p+p{margin-top:10px}
.wer b{color:#fff}
.buss{margin-top:22px;padding:14px 18px;border:1px solid var(--linie);border-radius:8px;background:var(--nacht2);font-size:14.5px;color:#cbd9e2}
.buss b{color:#fff}
.fragen{margin-top:24px;max-width:840px}
.fragen details{border-top:1px solid var(--linie);padding:15px 0}
.fragen details:last-child{border-bottom:1px solid var(--linie)}
.fragen summary{cursor:pointer;min-height:40px;font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;font-size:17px;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:20px;color:#fff}
.fragen summary::-webkit-details-marker{display:none}
.fragen summary::after{content:"+";color:var(--eis);font-size:22px;line-height:1}
.fragen details[open] summary::after{content:"–"}
.fragen p{margin-top:8px;color:#cbd9e2;max-width:740px}
.gebiet{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:30px;margin-top:22px;align-items:start}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips span{background:var(--tafel);border:1px solid var(--linie);border-radius:999px;padding:5px 12px;font-size:13.5px;color:#dbe9f1}
.klein{font-size:14px;color:var(--leise);margin-top:14px}
.cc-map{border-radius:10px;overflow:hidden;border:1px solid var(--linie)}
.mehr{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.mehr a{font-size:13.5px;text-decoration:none;border:1px solid var(--linie);border-radius:999px;padding:9px 13px;min-height:40px;display:inline-flex;align-items:center;color:#dbe9f1;background:var(--tafel)}
.mehr a:hover{border-color:var(--eis)}
.cc-kontakt{background:var(--tafel);border:1px solid var(--linie);color:#fff;border-radius:14px;padding:32px;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:28px;align-items:center}
.cc-kontakt p{color:#cbd9e2;margin:8px 0 18px}
.cc-kontakt ul{list-style:none;display:grid;gap:8px;font-size:15px;color:#cbd9e2}
.cc-kontakt a{color:#fff}
.cc-knopf{display:inline-flex;align-items:center;min-height:44px;padding:11px 22px;border-radius:999px;background:var(--teal);color:#052b2a!important;font-weight:700;text-decoration:none}
@media (max-width:980px){.vier{grid-template-columns:repeat(2,minmax(0,1fr))}.kopf-gitter,.zwei{grid-template-columns:1fr}}
@media (max-width:760px){.felder,.flaeche,.gebiet,.cc-kontakt,.wortlaut{grid-template-columns:1fr}.zeitwerk{padding:18px}.cc-kontakt{padding:24px}}
@media (max-width:480px){.vier{grid-template-columns:1fr}.flaeche form{grid-template-columns:1fr}.bahn .seg{font-size:11px}}
"""

SKRIPT = r"""
(function () {
  var zf = document.getElementById('zform'), af = document.getElementById('aform');
  function t2s(h) { var hh = Math.floor(h), mm = Math.round((h - hh) * 60); return (hh < 10 ? '0' : '') + hh + ':' + (mm ? mm : '00') + ' Uhr'; }
  if (zf) {
    var d = zf.dataset, ENDE = +d.ende, SO = +d.so, WERK = +d.werk, FW = +d.fw, FS = +d.fs;
    var bahn = document.getElementById('z-bahn'), skala = document.getElementById('z-skala');
    function zeit() {
      var t = +zf.elements.zeit.value / 2, so = zf.elements.tag.value === 'so';
      var start = so ? SO : WERK;
      document.getElementById('o-zeit').textContent = t2s(t);
      var tagsueber = t >= start && t < ENDE;
      var frist = so ? FS : FW;
      var w = [start, ENDE - start, 24 - ENDE];
      bahn.innerHTML = '';
      var namen = ['Nacht', 'Tag', 'Abend'], klassen = ['nacht', 'tag', 'abend'];
      for (var i = 0; i < 3; i++) { var s = document.createElement('div'); s.className = 'seg ' + klassen[i]; s.style.width = (w[i] / 24 * 100) + '%'; s.textContent = namen[i]; bahn.appendChild(s); }
      var m = document.createElement('div'); m.className = 'marke-zeit'; m.style.left = (t / 24 * 100) + '%'; bahn.appendChild(m);
      var marken = [[0, '0'], [start, start + ' Uhr'], [ENDE, ENDE + ' Uhr'], [24, '24']];
      skala.innerHTML = '';
      marken.forEach(function (x) { var sp = document.createElement('span'); sp.style.left = (x[0] / 24 * 100) + '%'; sp.textContent = x[1]; skala.appendChild(sp); });
      var f = document.getElementById('z-frist'), tx = document.getElementById('z-text');
      if (tagsueber) {
        f.textContent = 'Unverzüglich nach Ende des Schneefalls';
        tx.textContent = 'Zwischen ' + start + ' und ' + ENDE + ' Uhr gilt: räumen und streuen, sobald der Schneefall aufgehört hat oder die Glätte entstanden ist.';
      } else {
        f.textContent = 'Bis spätestens ' + frist + ' Uhr am Morgen';
        tx.textContent = (t >= ENDE ? 'Was nach ' + ENDE + ' Uhr fällt, muss bis dahin am folgenden Morgen weg sein.' : 'Was vor ' + start + ' Uhr fällt, zählt als Nachtschnee und muss bis dahin weg sein.') + (so ? ' Für diesen Morgen als Sonn- oder Feiertag gelten ' + frist + ' Uhr.' : ' Für diesen Morgen als Werktag gelten ' + frist + ' Uhr.');
      }
      bahn.setAttribute('aria-label', 'Tagesleiste von 0 bis 24 Uhr, Markierung bei ' + t2s(t));
    }
    zf.addEventListener('input', zeit); zf.addEventListener('change', zeit); zeit();
  }
  if (af) {
    var fmt = function (n) { return n.toLocaleString('de-DE', {maximumFractionDigits: 1}); };
    function flaeche() {
      var g = Math.max(0, +af.elements.laenge.value || 0), b = Math.max(0, +af.elements.breite.value || 0), z = Math.max(0, +af.elements.zugaenge.value || 0), p = Math.max(0, +af.elements.parkplatz.value || 0);
      var gw = g * b, sum = gw + z + p;
      document.getElementById('a-gehweg').textContent = fmt(gw) + ' m²';
      document.getElementById('a-summe').textContent = fmt(sum) + ' m²';
      document.getElementById('a-art').textContent = p > 300 ? 'Handarbeit und Maschine' : 'Handarbeit';
    }
    af.addEventListener('input', flaeche); af.addEventListener('change', flaeche); flaeche();
  }
})();
"""


def render(ort):
    i, o = INHALT[ort], ORTE[ort]
    s = i["satzung"]
    b = i["beispiel"]
    d = km_buero(ort)
    om = i["ortsmodul"]
    gehweg_m2 = b["gehweg"] * s["breite"]
    summe = gehweg_m2 + b["zugaenge"] + b["parkplatz"]
    so = s["tag_so"]
    tag_big = "7–20 Uhr" if so == 7 else "7–20 Uhr, sonntags 9–20"
    if s["buss"]:
        buss = f'<p class="buss"><b>Bußgeld laut Satzung.</b> {e(s["buss"])} ({e(s["p_buss"])}).</p>'
    else:
        v = {"bergisch-gladbach": "Eine Summe steht in der Satzung nicht. Sie beschreibt nur, wann eine Ordnungswidrigkeit vorliegt",
             "frechen": "Einen Betrag nennt die Satzung nicht, dafür die Ersatzvornahme auf Kosten des Pflichtigen in § 6",
             "pulheim": "Ein fester Betrag steht dort nicht, nur die Einordnung als Ordnungswidrigkeit",
             "bergheim": "Eine Summe nennt die Satzung nicht, sie ordnet den Verstoß nur als Ordnungswidrigkeit ein"}[ort]
        buss = f'<p class="buss"><b>Verstoß.</b> {e(v)} ({e(s["p_buss"])}). Das Verfahren folgt dem Gesetz über Ordnungswidrigkeiten.</p>'
    teile = [
        kopf(LK, ort, i["titel"], i["meta"], CSS, i["fragen"], bild=None),
        nav("#cfe2ec"),
        '<main id="main">',
        f'<section class="kopf-teil"><div class="huelle"><div class="kopf-gitter"><div>'
        f'<p class="marke">Winterdienst · {e(o["name"])} · Satzung im Wortlaut gelesen</p>'
        f'<h1>{i["h1"]}</h1><p class="unter">{e(i["einstieg"])}</p>'
        '<div class="knoepfe"><a class="knopf knopf-haupt" href="#zeit">Fristen ansehen</a><a class="knopf" href="#flaeche">Fläche schätzen</a></div></div>'
        f'<aside class="stand" aria-label="Quelle"><span>Grundlage</span><b>{e(s["name"])}</b><span>{e(s["stand"])}. Wortlaut gelesen am 01.12.2026.</span>'
        f'<a href="{e(s["quelle"])}" rel="noopener" target="_blank">Satzung im Wortlaut (PDF)</a></aside></div>'
        + hauptseite_hinweis(LK, ort) + "</div></section>",
        # Satzung in vier Zahlen
        f'<section class="abschnitt"><div class="huelle"><h2>Die Satzung {e(o["in"])} in vier Angaben</h2><div class="vier">'
        f'<div><span>Räumbreite</span><b>{e(s["breite_zahl"])}</b><small>{e(s["p_breite"])}</small></div>'
        f'<div><span>Tagsüber</span><b>{e(tag_big)}</b><small>{e(s["p_frist"])}</small></div>'
        f'<div><span>Nachts</span><b>bis 7 Uhr, sonntags 9 Uhr</b><small>{e(s["p_frist"])}</small></div>'
        f'<div><span>Streumittel</span><b>Salz nur in Ausnahmen</b><p>{e(s["streu"])}</p><small>{e(s["p_streu"])}</small></div>'
        "</div></div></section>",
        # Zeitleiste
        f'<section class="abschnitt tief" id="zeit" aria-labelledby="zeit-titel"><div class="huelle"><h2 id="zeit-titel">Bis wann muss {e(o["in"])} geräumt sein?</h2>'
        '<div class="zeitwerk"><form id="zform" onsubmit="return false" aria-label="Zeitpunkt des Schneefalls" '
        f'data-ende="20" data-so="{so}" data-werk="7" data-fw="7" data-fs="9">'
        '<div class="felder"><div class="feld"><label for="z-zeit">Schnee fällt oder Glätte entsteht um <output id="o-zeit">14:00 Uhr</output></label>'
        '<input id="z-zeit" name="zeit" type="range" min="0" max="47" step="1" value="28"></div>'
        '<div class="feld"><label for="z-tag">Fällig an einem</label><select id="z-tag" name="tag"><option value="werk">Werktag</option><option value="so">Sonn- oder Feiertag</option></select></div></div></form>'
        '<div class="bahn" id="z-bahn" role="img" aria-label="Tagesleiste"></div><div class="skala" id="z-skala" aria-hidden="true"></div>'
        '<div class="antwort" aria-live="polite"><b id="z-frist">Unverzüglich nach Ende des Schneefalls</b><p id="z-text"></p></div>'
        f'<div class="wortlaut"><p><b>Tagsüber, {e(s["p_frist"])}</b>{e(s["tag"])}</p><p><b>Nachts, {e(s["p_frist"])}</b>{e(s["nacht"])}</p></div></div></div></section>',
        # Fläche
        f'<section class="abschnitt" id="flaeche" aria-labelledby="fl-titel"><div class="huelle"><h2 id="fl-titel">Wie groß ist Ihre Vertragsfläche {e(o["in"])}?</h2>'
        '<div class="flaeche"><form id="aform" onsubmit="return false" aria-label="Maße der Fläche">'
        f'<div class="feld"><label for="a-laenge">Gehweg am Grundstück in m</label><input id="a-laenge" name="laenge" type="number" min="0" max="2000" step="1" value="{b["gehweg"]}"></div>'
        f'<div class="feld"><label for="a-breite">Räumbreite in m</label><input id="a-breite" name="breite" type="number" min="0.5" max="3" step="0.1" value="{s["breite"]}"></div>'
        f'<div class="feld"><label for="a-zugaenge">Zugänge und Wege in m²</label><input id="a-zugaenge" name="zugaenge" type="number" min="0" max="5000" step="1" value="{b["zugaenge"]}"></div>'
        f'<div class="feld"><label for="a-park">Parkplatz und Zufahrt in m²</label><input id="a-park" name="parkplatz" type="number" min="0" max="20000" step="10" value="{b["parkplatz"]}"></div>'
        f'<p class="hinweis">Breite vorbelegt: {e(s["breite_label"])}.</p></form>'
        '<div class="aus" aria-live="polite">'
        f'<div><span>Gehweg mit Räumbreite</span><b id="a-gehweg">{_zahl1(gehweg_m2)} m²</b></div>'
        f'<div><span>Vertragsfläche gesamt</span><b id="a-summe">{_zahl1(summe)} m²</b><small>Gehweg, Zugänge und Parkplatz zusammen</small></div>'
        f'<div><span>Einsatzart</span><b id="a-art">{"Handarbeit und Maschine" if b["parkplatz"] > 300 else "Handarbeit"}</b><small>Maschine ab 300 m² Parkplatz</small></div></div></div>'
        f'<p class="beispiel-text"><b>Annahme.</b> {e(b["text"])} Zusammen sind das rund {_zahl1(summe)} Quadratmeter. Den Preis nennen wir nach der Besichtigung.</p></div></section>',
        # Besonderheiten
        f'<section class="abschnitt tief"><div class="huelle"><h2>{e(om["titel"])}</h2><ul class="zeitstrahl">'
        + "".join(f"<li><b>{e(n)}</b><span>{e(t)}</span></li>" for n, t in om["items"])
        + "</ul></div></section>",
        # Ort + wer räumt
        f'<section class="abschnitt"><div class="huelle"><div class="zwei"><div><h2>{e(i["lokal_titel"])}</h2>'
        + "".join(f"<p>{e(x)}</p>" for x in i["lokal"])
        + f'<p class="klein">Von Köln-Rath/Heumar bis zur Ortsmitte sind es {d} km Luftlinie, das ist der Anfahrtsweg bei einem Räumeinsatz.</p></div>'
        '<aside class="wer"><h3>Wer räumt?</h3><p><b>Die Pflicht liegt bei den Eigentümern.</b> Wir übernehmen Durchführung und Haftung laut Vertrag; als Eigentümer behalten Sie eine Kontrollpflicht. Die Pflicht selbst geht nur auf einen Dritten über, wenn die Stadt zustimmt.</p>'
        f'<p>{e(s["dritte"])} ({e(s["p_dritte"])})</p></aside></div>'
        + buss + "</div></section>",
        # Fragen
        f'<section class="abschnitt tief"><div class="huelle"><h2>{e(i["fragen_titel"])}</h2><div class="fragen">{fragen_html(i["fragen"])}</div></div></section>',
        # Gebiet
        f'<section class="abschnitt"><div class="huelle"><h2>Winterdienst in ganz {e(o["name"])}</h2><div class="gebiet"><div><div class="chips">'
        + "".join(f"<span>{e(x)}</span>" for x in i["stadtteile"])
        + f'</div><p class="klein">{nachbar_links(LK, ort)}</p><div class="mehr">{weitere_leistungen(LK, ort)}</div></div>{karte(ort)}</div></div></section>',
        f'<section class="abschnitt tief"><div class="huelle">{kontakt(LK, ort, i["kontakt_titel"], i.get("kontakt_text"))}</div></section>',
        "</main>",
        fuss(eigenes_skript=SKRIPT),
    ]
    return "\n".join(teile)
