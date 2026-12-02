"""Photovoltaikreinigung je Ort (Umbau 01.12.2026). Design: Himmelblau, Signatur = Modulfeld (Anzahl, Dach, Umgebung).
Rechenmodell wie standorte/rechner.js (pv): Modulfläche = Module × 1,8 m², Leistung = Module × 0,42 kWp,
Prüfempfehlung jährlich bei Flachdach oder Staubumgebung, sonst alle 2–3 Jahre. Keine Preise, keine Ertragsaussagen.
Texte: inhalte/photovoltaikreinigung.py.
"""
from seiten.gemeinsam import (ORTE, LEISTUNGEN, e, zahl, kopf, nav, fragen_html, kontakt, karte,
                              nachbar_links, weitere_leistungen, fuss, km_buero, pruefe_inhalt)
from seiten.gemeinsam import RECHEN_HINWEIS
from inhalte.photovoltaikreinigung import INHALT

LK = "photovoltaikreinigung"
pruefe_inhalt(LK, INHALT)


def pv_werte(module, dach, umgebung):
    flaeche = module * 1.8
    turnus = "jährlich prüfen" if (dach == "flach" or umgebung == "staub") else "alle 2–3 Jahre prüfen"
    return int(flaeche + 0.5), module * 0.42, turnus


def kwp_text(v):
    return f"{v:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")


CSS = """
:root{--himmel:#e3f1fb;--hell:#f5fafe;--blau:#1c6cb0;--tief:#0f2d4a;--panel:#17415f;--tinte:#10253a;--leise:#53687a;--linie:#cfe0ee;--weiss:#fff}
body{background:var(--hell);color:var(--tinte)}
a{color:var(--blau)}
.huelle{max-width:1100px;margin:0 auto;padding:0 22px}
h1{font-size:clamp(30px,4.8vw,52px);line-height:1.08;letter-spacing:-.02em}
h2{font-size:clamp(24px,3vw,33px);line-height:1.18;letter-spacing:-.015em}
h3{font-size:17px;line-height:1.3}
/* Kopf: zentriert, Himmel */
.himmel{background:linear-gradient(180deg,var(--himmel) 0%,var(--hell) 100%);padding:34px 0 40px;text-align:center}
.marke{font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--blau);margin-bottom:14px}
.himmel h1{max-width:840px;margin:0 auto}
.himmel h1 span{display:block;margin-top:12px;font-size:clamp(17px,2.2vw,21px);line-height:1.4;font-weight:500;color:var(--leise);letter-spacing:0}
.unter{margin:18px auto 0;max-width:640px;font-size:18px;color:#2b4357}
.knoepfe{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px;justify-content:center}
.knopf{display:inline-flex;align-items:center;min-height:46px;padding:11px 24px;border-radius:999px;font-weight:600;font-size:15px;text-decoration:none;border:2px solid var(--tief);color:var(--tief)}
.knopf.voll{background:var(--tief);color:#fff}
.knopf:hover{background:var(--blau);border-color:var(--blau);color:#fff}
/* Modulfeld */
.feld-abschnitt{padding:10px 0 30px}
.feld{background:var(--tief);color:#e6f1fa;border-radius:22px;overflow:hidden;display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr)}
.feld-steuer{padding:28px 26px;background:var(--panel);display:grid;gap:18px;align-content:start}
.feld-steuer h2{font-size:22px;color:#fff;line-height:1.25}
.fl label{display:flex;justify-content:space-between;font-size:14px;color:#bfd6e8;margin-bottom:6px}
.fl input[type=number],.fl select{width:100%;min-height:46px;border:0;border-radius:10px;padding:8px 10px;font:inherit;font-size:16px;font-weight:600;background:#fff;color:var(--tinte)}.fl select{font-size:15px}
.fl input[type=range]{width:100%;margin-top:10px;accent-color:#7cc0f0}
.feld-bild{padding:22px 22px 8px;display:grid;gap:14px;align-content:start}
.feld-bild svg{width:100%;height:auto;max-height:340px}
.ergebnis{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;padding:0 22px 22px}
.ergebnis div{border:1px solid #2c5a7c;border-radius:12px;padding:12px 14px;background:#12354f}
.ergebnis dt{font-size:12px;color:#9ec2dc}
.ergebnis dd{font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;font-size:19px;line-height:1.25;margin-top:3px;color:#fff;overflow-wrap:anywhere}
.annahme{padding:0 22px 22px;font-size:13px;color:#9ec2dc;grid-column:1/-1}
.beispiel{margin-top:20px;background:#fff;border:1px solid var(--linie);border-radius:16px;padding:18px 24px;display:grid;grid-template-columns:auto minmax(0,1fr);gap:6px 22px;align-items:center}
.beispiel small{display:block;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--blau)}
.beispiel b{font-family:'Plus Jakarta Sans',sans-serif;font-size:28px;line-height:1.1}
.beispiel p{color:#2b4357}
/* Staubquellen */
.quellen-abschnitt{padding:56px 0 20px}
.quellen-lead{margin-top:12px;max-width:720px;color:#2b4357;font-size:17px}
.quellen{list-style:none;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:26px}
.quellen li{background:#fff;border:1px solid var(--linie);border-radius:14px;padding:16px 18px 16px 22px;position:relative;overflow:hidden}
.quellen li::before{content:"";position:absolute;left:0;top:0;bottom:0;width:6px;background:linear-gradient(180deg,#7cc0f0,var(--blau))}
.quellen b{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-size:16.5px}
.quellen span{display:block;margin-top:4px;font-size:15px;color:var(--leise)}
/* Text */
.lokal{padding:50px 0 10px}
.lokal .huelle{max-width:780px}
.lokal p{margin-top:14px;color:#2b4357;font-size:17px}
.lokal h2{margin-bottom:4px}
.ablauf{list-style:none;display:flex;flex-wrap:wrap;gap:8px;margin-top:26px;counter-reset:s}
.ablauf li{counter-increment:s;background:#fff;border:1px solid var(--linie);border-radius:999px;padding:7px 14px 7px 12px;font-size:13.5px;display:flex;gap:8px;align-items:center}
.ablauf li::before{content:counter(s);width:22px;height:22px;border-radius:50%;background:var(--blau);color:#fff;font-size:12px;display:inline-flex;align-items:center;justify-content:center;flex:none}
.fragen-abschnitt{padding:50px 0 16px}
.fragen{margin-top:22px;max-width:860px}
.fragen details{border-top:1px solid var(--linie);padding:0}
.fragen details:last-child{border-bottom:1px solid var(--linie)}
.fragen summary{cursor:pointer;min-height:54px;display:flex;align-items:center;justify-content:space-between;gap:18px;font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;font-size:17px;list-style:none;padding:12px 0}
.fragen summary::-webkit-details-marker{display:none}
.fragen summary::after{content:"+";color:var(--blau);font-size:24px}
.fragen details[open] summary::after{content:"–"}
.fragen p{padding:0 0 18px;color:var(--leise);max-width:740px}
.gebiet-abschnitt{padding:50px 0 50px}
.gebiet{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;margin-top:22px;align-items:start}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips span{background:#fff;border:1px solid var(--linie);border-radius:999px;padding:5px 12px;font-size:13.5px}
.klein{font-size:14px;color:var(--leise);margin-top:14px}
.cc-map{border-radius:16px;overflow:hidden;border:1px solid var(--linie)}
.mehr{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.mehr a{font-size:13.5px;text-decoration:none;border:1px solid var(--linie);border-radius:999px;padding:7px 13px;color:var(--tinte);background:#fff;min-height:36px;display:inline-flex;align-items:center}
.mehr a:hover{border-color:var(--blau)}
.schluss{padding:0 0 60px}
.cc-kontakt{background:var(--himmel);border:1px solid var(--linie);border-radius:22px;padding:34px;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:28px;align-items:center}
.cc-kontakt p{color:#2b4357;margin:8px 0 18px}
.cc-kontakt ul{list-style:none;display:grid;gap:8px;font-size:15px;color:#2b4357}
.cc-kontakt a{color:var(--tief)}
.cc-knopf{display:inline-flex;align-items:center;min-height:46px;padding:11px 24px;border-radius:999px;background:var(--tief);color:#fff!important;font-weight:700;text-decoration:none}
@media (max-width:900px){.feld{grid-template-columns:1fr}.quellen{grid-template-columns:1fr}}
@media (max-width:760px){.gebiet,.cc-kontakt,.beispiel{grid-template-columns:1fr}.cc-kontakt{padding:26px}}
@media (max-width:520px){.ergebnis{grid-template-columns:1fr}}
"""

SKRIPT = r"""
(function () {
  var f = document.getElementById('pform'), svg = document.getElementById('p-bild');
  if (!f) return;
  var NS = 'http://www.w3.org/2000/svg';
  function el(p, n, a) { var x = document.createElementNS(NS, n); for (var k in a) x.setAttribute(k, a[k]); p.appendChild(x); return x; }
  function wert() { var v = parseInt(f.elements.module.value, 10); if (isNaN(v)) v = 1; return Math.max(1, Math.min(20000, v)); }
  function fmt(n, d) { return n.toLocaleString('de-DE', {minimumFractionDigits: d || 0, maximumFractionDigits: d || 0}); }
  var syncing = false;
  function rechne() {
    var m = wert(), dach = f.elements.dach.value, umg = f.elements.umgebung.value;
    document.getElementById('p-flaeche').textContent = 'ca. ' + fmt(m * 1.8) + ' m²';
    document.getElementById('p-kwp').textContent = 'ca. ' + fmt(m * 0.42, 1) + ' kWp';
    document.getElementById('p-turnus').textContent = (dach === 'flach' || umg === 'staub') ? 'jährlich prüfen' : 'alle 2–3 Jahre prüfen';
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var zeigen = Math.min(m, 60), spalten = Math.min(12, Math.max(3, Math.ceil(Math.sqrt(zeigen * 1.9)))), reihen = Math.ceil(zeigen / spalten);
    var W = 560, H = 300, cw = Math.min(40, 470 / spalten), ch = Math.min(26, 200 / reihen), gap = dach === 'flach' ? 14 : 3;
    var gw = spalten * cw, gh = reihen * (ch + (dach === 'flach' ? gap : 3));
    var x0 = (W - gw) / 2, y0 = 40 + (200 - gh) / 2;
    if (dach === 'schraeg') {
      el(svg, 'polygon', {points: (x0 - 20) + ',' + (y0 + gh + 14) + ' ' + (x0 + 10) + ',' + (y0 - 14) + ' ' + (x0 + gw - 10) + ',' + (y0 - 14) + ' ' + (x0 + gw + 20) + ',' + (y0 + gh + 14), fill: '#2a5b7f', stroke: '#7cc0f0', 'stroke-width': 1.5});
    } else {
      el(svg, 'rect', {x: x0 - 16, y: y0 - 12, width: gw + 32, height: gh + 26, rx: 4, fill: '#2a5b7f', stroke: '#7cc0f0', 'stroke-width': 1.5});
    }
    for (var i = 0; i < zeigen; i++) {
      var c = i % spalten, r = Math.floor(i / spalten);
      var x = x0 + c * cw, y = y0 + r * (ch + (dach === 'flach' ? gap : 3));
      el(svg, 'rect', {x: x + 1, y: y, width: cw - 2, height: ch, rx: 2, fill: '#0b2a47', stroke: '#9fd0f3', 'stroke-width': 1});
      el(svg, 'line', {x1: x + cw / 2, y1: y, x2: x + cw / 2, y2: y + ch, stroke: '#4d86b0', 'stroke-width': .7});
    }
    if (umg === 'staub') {
      for (var d = 0; d < 26; d++) { el(svg, 'circle', {cx: 20 + ((d * 97) % 520), cy: 22 + ((d * 53) % 240), r: 1.6 + (d % 3) * .6, fill: '#e6c98f', opacity: .75}); }
    }
    var t = el(svg, 'text', {x: W / 2, y: H - 14, 'text-anchor': 'middle', 'font-size': 14, fill: '#bfd6e8', 'font-family': 'Inter, sans-serif'});
    t.textContent = fmt(m) + ' Module · ' + (dach === 'flach' ? 'Flachdach' : 'Schrägdach') + (umg === 'staub' ? ' · staubige Umgebung' : '') + (m > 60 ? ' · Bild zeigt 60' : '');
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
  }
  f.elements.module.addEventListener('input', function () { if (+f.elements.module.value <= 300) f.elements.regler.value = f.elements.module.value; });
  f.elements.regler.addEventListener('input', function () { f.elements.module.value = f.elements.regler.value; rechne(); });
  f.addEventListener('input', rechne); f.addEventListener('change', rechne); rechne();
})();
"""


def render(ort):
    i, o, l = INHALT[ort], ORTE[ort], LEISTUNGEN[LK]
    b = i["beispiel"]
    flaeche, kwp, turnus = pv_werte(b["module"], b["dach"], b["umgebung"])
    om = i["ortsmodul"]
    d = km_buero(ort)
    quellen = "".join(f"<li><b>{e(k)}</b><span>{e(t)}</span></li>" for k, t in om["quellen"])
    sel = lambda a, v: " selected" if a == v else ""
    teile = [
        kopf(LK, ort, i["titel"], i["meta"], CSS, i["fragen"]),
        nav("#10253a"),
        '<main id="main">',
        f'<section class="himmel"><div class="huelle"><p class="marke">Photovoltaikreinigung · {e(o["name"])}</p>'
        f'<h1>{i["h1"]}</h1><p class="unter">{e(i["einstieg"])}</p>'
        '<div class="knoepfe"><a class="knopf voll" href="#modulfeld">Modulfeld berechnen</a><a class="knopf" href="tel:+4922195490625">0221 95490625</a></div></div></section>',
        # Modulfeld
        f'<section class="feld-abschnitt" id="modulfeld"><div class="huelle"><div class="feld">'
        f'<form class="feld-steuer" id="pform" onsubmit="return false" aria-label="Angaben zur Solaranlage"><h2>{e(i["werkzeug_titel"])}</h2>'
        f'<div class="fl"><label for="p-module">Anzahl Module</label><input id="p-module" name="module" type="number" min="1" max="20000" value="{b["module"]}" inputmode="numeric">'
        f'<input id="p-regler" name="regler" type="range" min="1" max="300" value="{min(b["module"], 300)}" aria-label="Anzahl Module, Regler"></div>'
        f'<div class="fl"><label for="p-dach">Dach</label><select id="p-dach" name="dach"><option value="flach"{sel(b["dach"], "flach")}>Flachdach</option><option value="schraeg"{sel(b["dach"], "schraeg")}>Schrägdach</option></select></div>'
        f'<div class="fl"><label for="p-umg">Umgebung</label><select id="p-umg" name="umgebung"><option value="normal"{sel(b["umgebung"], "normal")}>Wohngebiet</option><option value="staub"{sel(b["umgebung"], "staub")}>Feld, Straße oder Industrie</option></select></div></form>'
        '<div class="feld-bild"><svg id="p-bild" viewBox="0 0 560 300" role="img" aria-label="Skizze des Modulfelds"></svg></div>'
        '<div style="grid-column:1/-1"><dl class="ergebnis" aria-live="polite" style="padding-top:8px">'
        f'<div><dt>Modulfläche</dt><dd id="p-flaeche">ca. {zahl(flaeche)} m²</dd></div>'
        f'<div><dt>Leistung</dt><dd id="p-kwp">ca. {kwp_text(kwp)} kWp</dd></div>'
        f'<div><dt>Empfehlung</dt><dd id="p-turnus">{turnus}</dd></div></dl></div>'
        '<p class="annahme">Annahme: ca. 1,8 m² und 420 W je Modul. Das Angebot richtet sich nach Modulanzahl, Neigung und Zugang.</p></div>'
        f'<div class="beispiel"><div><small>Rechenbeispiel</small><b>{b["module"]} Module</b></div>'
        f'<p>{e(b["text"])} Das sind etwa {zahl(flaeche)} m² Modulfläche und {kwp_text(kwp)} kWp, Empfehlung: {turnus}. {e(RECHEN_HINWEIS)}</p></div>'
        "</div></section>",
        # Staubquellen
        f'<section class="quellen-abschnitt"><div class="huelle"><h2>{e(om["titel"])}</h2><p class="quellen-lead">{e(om["lead"])}</p><ul class="quellen">{quellen}</ul></div></section>',
        f'<section class="lokal"><div class="huelle"><h2>{e(i["lokal_titel"])}</h2>'
        + "".join(f"<p>{e(x)}</p>" for x in i["lokal"])
        + '<ol class="ablauf"><li>Fotos und Modulanzahl</li><li>Zugang und Sicherung</li><li>Angebot</li><li>Reinigung bei passendem Wetter</li><li>Fotobericht</li></ol></div></section>',
        f'<section class="fragen-abschnitt"><div class="huelle"><h2>{e(i["fragen_titel"])}</h2><div class="fragen">{fragen_html(i["fragen"])}</div></div></section>',
        f'<section class="gebiet-abschnitt"><div class="huelle"><h2>Photovoltaikreinigung in ganz {e(o["name"])}</h2><div class="gebiet"><div><div class="chips">'
        + "".join(f"<span>{e(s)}</span>" for s in i["stadtteile"])
        + f'</div><p class="klein">{nachbar_links(LK, ort)}</p><div class="mehr">{weitere_leistungen(LK, ort)}</div></div>{karte(ort)}</div></div></section>',
        f'<section class="schluss"><div class="huelle">{kontakt(LK, ort, i["kontakt_titel"], i["kontakt_text"])}</div></section>',
        "</main>",
        fuss(eigenes_skript=SKRIPT),
    ]
    return "\n".join(teile)
