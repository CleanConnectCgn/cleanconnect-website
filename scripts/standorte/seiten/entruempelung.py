"""Entrümpelung je Ort (Umbau 01.12.2026). Design: warmes Grau, Signatur = Raumliste mit Container-Mengenkarte.
Rechenmodell wie standorte/rechner.js (entruempelung): Volumen = (Zimmer × 8 m³ + Kellerräume × 5 m³) × Füllgrad,
Container zu 7 m³, Dauer ab 40 m³ ein bis zwei Tage. Keine Preise: Festpreis nach Besichtigung.
Texte: inhalte/entruempelung.py.
"""
import math

from seiten.gemeinsam import (ORTE, LEISTUNGEN, e, zahl, kopf, nav, fragen_html, kontakt, karte,
                              nachbar_links, weitere_leistungen, vorher_nachher, fuss, km_buero, pruefe_inhalt,
                              ORT_REIHENFOLGE)
from inhalte.entruempelung import INHALT

LK = "entruempelung"
pruefe_inhalt(LK, INHALT)

NEUTRAL = {"bergisch-gladbach", "frechen", "huerth", "pulheim", "bruehl", "wesseling", "bergheim"}
NEUTRAL_TEXT = "Sperrmüll aus Haushalten wird kommunal abgeholt. Termin und Menge erfahren Sie bei Ihrem Entsorger."

FUELL = {0.4: "locker", 0.7: "normal möbliert", 1.0: "sehr voll"}


def menge(zimmer, keller, fuell):
    m3 = (zimmer * 8 + keller * 5) * fuell
    rund = int(m3 + 0.5)
    container = 1 if m3 <= 7 else math.ceil(m3 / 7)
    dauer = "1–2 Tage" if m3 > 40 else "meist 1 Tag"
    return m3, rund, container, dauer


CSS = """
:root{--grau:#e8e3dd;--papier:#f7f4f0;--tinte:#2a2520;--leise:#645c54;--linie:#d2cac1;--umber:#7a5a40;--dunkel:#352d27;--karton:#cdb08d;--sand:#efe7dc}
body{background:var(--grau);color:var(--tinte)}
a{color:var(--umber)}
.huelle{max-width:1100px;margin:0 auto;padding:0 22px}
h1{font-size:clamp(30px,4.6vw,50px);line-height:1.08;letter-spacing:-.02em}
h1 span{display:block;margin-top:10px;font-size:clamp(17px,2.2vw,21px);line-height:1.4;font-weight:500;color:var(--leise);letter-spacing:0}
h2{font-size:clamp(24px,3vw,33px);line-height:1.18;letter-spacing:-.015em}
h3{font-size:17px;line-height:1.3}
/* Kopf: Text links, Zettel rechts */
.e-kopf{padding:30px 0 44px}
.e-kopf .huelle{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,.9fr);gap:38px;align-items:end}
.e-marke{font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--umber);margin-bottom:12px}
.e-unter{margin-top:18px;font-size:18px;max-width:640px;color:#3d352e}
.e-knoepfe{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}
.e-knopf{display:inline-flex;align-items:center;min-height:46px;padding:11px 22px;border-radius:10px;font-weight:600;font-size:15px;text-decoration:none;border:2px solid var(--dunkel);color:var(--dunkel)}
.e-knopf.voll{background:var(--dunkel);color:#fff}
.e-knopf:hover{background:var(--dunkel);color:#fff}
.zettel{background:var(--papier);border:1px solid var(--linie);border-left:6px solid var(--karton);border-radius:6px;padding:20px 22px;list-style:none;display:grid;gap:12px;font-size:15px}
.zettel li{padding-bottom:12px;border-bottom:1px dashed var(--linie)}
.zettel li:last-child{border:0;padding:0}
.zettel b{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-size:16px}
/* Sperrmüll-Streifen */
.sperr{background:var(--dunkel);color:#efe8df;padding:52px 0}
.sperr h2{color:#fff;max-width:720px}
.sperr-lead{margin-top:14px;max-width:700px;color:#d9cfc3;font-size:17px}
.sperr-karten{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:28px}
.sperr-karten div{border-top:3px solid var(--karton);padding-top:12px}
.sperr-karten h3{color:#fff;font-size:16px}
.sperr-karten p{margin-top:6px;font-size:14.5px;color:#cfc4b7;line-height:1.55}
/* Raumliste */
.liste-abschnitt{padding:62px 0 30px}
.liste-raster{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:0;margin-top:26px;background:var(--papier);border:1px solid var(--linie);border-radius:10px;overflow:hidden}
.liste{padding:26px;display:grid;gap:18px;align-content:start;border-right:1px dashed var(--linie)}
.liste h3{font-size:20px}
.zeile>label,.fuell legend{display:block;font-size:14px;color:var(--leise);margin-bottom:6px;padding:0}
.step{display:flex;align-items:stretch;max-width:230px}
.step button{width:46px;min-height:46px;border:1.5px solid var(--dunkel);background:#fff;color:var(--dunkel);font-size:22px;line-height:1;cursor:pointer;font-family:inherit}
.step button:first-child{border-radius:10px 0 0 10px}
.step button:last-child{border-radius:0 10px 10px 0}
.step button:hover{background:var(--dunkel);color:#fff}
.step input{width:100%;min-width:0;text-align:center;border:1.5px solid var(--dunkel);border-left:0;border-right:0;font:inherit;font-size:19px;font-weight:600;background:#fff;color:var(--tinte);-moz-appearance:textfield}
.step input::-webkit-outer-spin-button,.step input::-webkit-inner-spin-button{-webkit-appearance:none;margin:0}
.fuell{border:0;padding:0;min-width:0}
.fuell .reihe{display:flex;flex-wrap:wrap;gap:8px}
.fuell label{position:relative;cursor:pointer}
.fuell input{-webkit-appearance:none;appearance:none;position:absolute;opacity:0;inset:0;width:100%;height:100%;margin:0;cursor:pointer}
.fuell span{display:inline-flex;align-items:center;min-height:42px;padding:8px 15px;border:1.5px solid var(--linie);border-radius:999px;background:#fff;font-size:14.5px}
.fuell input:checked+span{background:var(--dunkel);border-color:var(--dunkel);color:#fff}
.fuell input:focus-visible+span{outline:3px solid #00C5C4;outline-offset:2px}
.karte-mengen{padding:26px;display:grid;gap:18px;align-content:start;background:var(--sand)}
.karte-mengen svg{width:100%;max-width:440px;height:auto}
.werte{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.werte div{background:var(--papier);border:1px solid var(--linie);border-radius:8px;padding:11px 12px}
.werte dt{font-size:12px;color:var(--leise)}
.werte dd{font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;font-size:18px;line-height:1.25;margin-top:2px;overflow-wrap:anywhere}
.annahme{font-size:13px;color:var(--leise)}
.beispiel{margin-top:22px;display:grid;grid-template-columns:auto minmax(0,1fr);gap:6px 22px;align-items:center;background:var(--papier);border:1px solid var(--linie);border-radius:10px;padding:20px 24px}
.beispiel b{font-family:'Plus Jakarta Sans',sans-serif;font-size:30px;line-height:1.1}
.beispiel small{display:block;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--umber)}
.beispiel p{color:#3d352e}
/* Lokal */
.lokal{padding:60px 0 20px}
.spalten{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:30px;margin-top:24px}
.spalten p{color:#3d352e;font-size:16px;padding-top:14px;border-top:3px solid var(--karton)}
.vn-abschnitt{padding:44px 0 10px}
.cc-vn p{color:var(--leise);margin:6px 0 12px;max-width:760px}
.cc-vn-bilder{display:grid;grid-template-columns:1fr 1fr;gap:10px;max-width:660px}
.cc-vn figure{position:relative;border-radius:8px;overflow:hidden;aspect-ratio:3/4;background:var(--linie)}
.cc-vn img{width:100%;height:100%;object-fit:cover}
.cc-vn figcaption{position:absolute;left:10px;top:10px;background:rgba(42,37,32,.85);color:#fff;font-size:12px;padding:3px 9px;border-radius:4px}
.fragen-abschnitt{padding:54px 0 20px}
.fragen{margin-top:22px;max-width:860px}
.fragen details{background:var(--papier);border:1px solid var(--linie);border-radius:8px;padding:0 18px;margin-bottom:8px}
.fragen summary{cursor:pointer;min-height:48px;display:flex;align-items:center;justify-content:space-between;gap:16px;font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;font-size:16.5px;list-style:none;padding:10px 0}
.fragen summary::-webkit-details-marker{display:none}
.fragen summary::after{content:"+";color:var(--umber);font-size:22px}
.fragen details[open] summary::after{content:"–"}
.fragen p{padding:0 0 16px;color:var(--leise)}
.gebiet-abschnitt{padding:54px 0 70px}
.gebiet{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;margin-top:22px;align-items:start}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips span{background:var(--papier);border:1px solid var(--linie);border-radius:6px;padding:5px 11px;font-size:13.5px}
.klein{font-size:14px;color:var(--leise);margin-top:14px}
.cc-map{border-radius:10px;overflow:hidden;border:1px solid var(--linie)}
.mehr{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.mehr a{font-size:13.5px;text-decoration:none;border:1px solid var(--linie);border-radius:6px;padding:7px 12px;color:var(--tinte);background:var(--papier);min-height:36px;display:inline-flex;align-items:center}
.mehr a:hover{border-color:var(--umber)}
.schluss{padding:0 0 60px}
.cc-kontakt{background:var(--dunkel);color:#fff;border-radius:12px;padding:34px;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:28px;align-items:center}
.cc-kontakt p{color:#d3c8bb;margin:8px 0 18px}
.cc-kontakt ul{list-style:none;display:grid;gap:8px;font-size:15px;color:#d3c8bb}
.cc-kontakt a{color:#fff}
.cc-knopf{display:inline-flex;align-items:center;min-height:46px;padding:11px 22px;border-radius:10px;background:var(--karton);color:#2a1f14!important;font-weight:700;text-decoration:none}
@media (max-width:980px){.sperr-karten{grid-template-columns:repeat(2,minmax(0,1fr))}.spalten{grid-template-columns:1fr}.liste-raster{grid-template-columns:1fr}.liste{border-right:0;border-bottom:1px dashed var(--linie)}}
@media (max-width:760px){.e-kopf .huelle,.gebiet,.cc-kontakt,.beispiel{grid-template-columns:1fr}.cc-kontakt{padding:26px}}
@media (max-width:520px){.sperr-karten{grid-template-columns:1fr}.werte{grid-template-columns:1fr}}
"""

SKRIPT = r"""
(function () {
  var f = document.getElementById('eform'), svg = document.getElementById('e-bild');
  if (!f) return;
  var NS = 'http://www.w3.org/2000/svg';
  function el(p, n, a) { var x = document.createElementNS(NS, n); for (var k in a) x.setAttribute(k, a[k]); p.appendChild(x); return x; }
  function wert(i) { var v = parseInt(i.value, 10); if (isNaN(v)) v = 0; return Math.max(0, Math.min(+i.max, v)); }
  function fmt(n) { return n.toLocaleString('de-DE'); }
  function rechne() {
    var z = wert(f.elements.zimmer), k = wert(f.elements.keller), fu = parseFloat(f.elements.fuell.value);
    var m3 = (z * 8 + k * 5) * fu, rund = Math.round(m3), c = m3 <= 7 ? 1 : Math.ceil(m3 / 7);
    document.getElementById('e-vol').textContent = 'ca. ' + fmt(rund) + ' m³';
    document.getElementById('e-con').textContent = 'ca. ' + c + ' × 7 m³';
    document.getElementById('e-dauer').textContent = m3 > 40 ? '1–2 Tage' : 'meist 1 Tag';
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var zeigen = Math.min(c, 8), spalten = zeigen > 4 ? 4 : zeigen, reihen = Math.ceil(zeigen / 4);
    var W = 440, bw = 92, bh = 64, gap = 14, H = reihen * (bh + gap) + 34;
    for (var i = 0; i < zeigen; i++) {
      var col = i % 4, row = Math.floor(i / 4), x = 10 + col * (bw + gap), y = 10 + row * (bh + gap);
      var anteil = (m3 <= 0) ? 0 : Math.max(0, Math.min(1, (m3 - 7 * i) / 7));
      el(svg, 'rect', {x: x, y: y, width: bw, height: bh, rx: 4, fill: '#f7f4f0', stroke: '#352d27', 'stroke-width': 2});
      if (anteil > 0) el(svg, 'rect', {x: x + 3, y: y + bh - 3 - (bh - 6) * anteil, width: bw - 6, height: (bh - 6) * anteil, rx: 2, fill: '#cdb08d'});
      el(svg, 'path', {d: 'M' + (x + 8) + ' ' + (y + bh) + 'v8M' + (x + bw - 8) + ' ' + (y + bh) + 'v8', stroke: '#352d27', 'stroke-width': 3});
    }
    var t = el(svg, 'text', {x: 10, y: H - 8, 'font-size': 13, fill: '#645c54', 'font-family': 'Inter, sans-serif'});
    t.textContent = (rund === 0 ? 'nichts angegeben' : fmt(rund) + ' m³, etwa ' + c + ' × 7 m³') + (c > 8 ? ' · Bild zeigt 8' : '');
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
    svg.setAttribute('aria-label', 'Skizze: Volumen als ' + c + ' × 7 m³');
  }
  f.addEventListener('input', rechne); f.addEventListener('change', rechne);
  f.addEventListener('click', function (ev) {
    var b = ev.target.closest ? ev.target.closest('button[data-ziel]') : null;
    if (!b) return;
    var i = document.getElementById(b.getAttribute('data-ziel'));
    i.value = Math.max(+i.min, Math.min(+i.max, wert(i) + parseInt(b.getAttribute('data-d'), 10)));
    rechne();
  });
  rechne();
})();
"""


def render(ort):
    i, o, l = INHALT[ort], ORTE[ort], LEISTUNGEN[LK]
    b = i["beispiel"]
    m3, rund, cont, dauer = menge(b["zimmer"], b["keller"], b["fuell"])
    om = i["ortsmodul"]
    d = km_buero(ort)
    paar = ORT_REIHENFOLGE.index(ort) % 2
    vn = vorher_nachher(LK, 2).split("\n")
    vn_html = vn[paar] if len(vn) > paar else ""
    fuell_radios = "".join(
        f'<label><input type="radio" name="fuell" value="{k}"{" checked" if k == b["fuell"] else ""}><span>{e(t)}</span></label>'
        for k, t in FUELL.items())
    karten = "".join(f"<div><h3>{e(k)}</h3><p>{e(t)}</p></div>" for k, t in om["karten"])
    teile = [
        kopf(LK, ort, i["titel"], i["meta"], CSS, i["fragen"]),
        nav("#2a2520"),
        '<main id="main">',
        f'<section class="e-kopf"><div class="huelle"><div><p class="e-marke">Entrümpelung · {e(o["name"])}</p>'
        f'<h1>{i["h1"]}</h1><p class="e-unter">{e(i["einstieg"])}</p>'
        '<div class="e-knoepfe"><a class="e-knopf voll" href="#raumliste">Menge einschätzen</a>'
        '<a class="e-knopf" href="tel:+4922195490625">0221 95490625</a></div></div>'
        '<ul class="zettel"><li><b>Festpreis</b>nach der Besichtigung</li>'
        f'<li><b>Besenrein</b>auf Wunsch grundgereinigt</li><li><b>{"Heimatstandort" if ort == "koeln" else str(d) + " km"}</b>{"Büro in Rath/Heumar" if ort == "koeln" else "Luftlinie bis zu unserem Büro"}</li></ul></div></section>',
        # Sperrmüll-Streifen
        f'<section class="sperr"><div class="huelle"><h2>{e(om["titel"])}</h2><p class="sperr-lead">{e(NEUTRAL_TEXT if ort in NEUTRAL else o["sperrmuell"])} {e(om["lead"])}</p>'
        f'<div class="sperr-karten">{karten}</div></div></section>',
        # Raumliste
        f'<section class="liste-abschnitt" id="raumliste"><div class="huelle"><h2>{e(i["werkzeug_titel"])}</h2>'
        '<div class="liste-raster">'
        '<form class="liste" id="eform" onsubmit="return false" aria-label="Raumliste"><h3>Raumliste</h3>'
        f'<div class="zeile"><label for="e-zimmer">Zimmer und Büroräume</label><div class="step"><button type="button" data-ziel="e-zimmer" data-d="-1" aria-label="Ein Zimmer weniger">−</button>'
        f'<input id="e-zimmer" name="zimmer" type="number" min="0" max="100" value="{b["zimmer"]}" inputmode="numeric"><button type="button" data-ziel="e-zimmer" data-d="1" aria-label="Ein Zimmer mehr">+</button></div></div>'
        f'<div class="zeile"><label for="e-keller">Keller- und Dachbodenräume</label><div class="step"><button type="button" data-ziel="e-keller" data-d="-1" aria-label="Einen Raum weniger">−</button>'
        f'<input id="e-keller" name="keller" type="number" min="0" max="50" value="{b["keller"]}" inputmode="numeric"><button type="button" data-ziel="e-keller" data-d="1" aria-label="Einen Raum mehr">+</button></div></div>'
        f'<fieldset class="fuell"><legend>Füllgrad</legend><div class="reihe">{fuell_radios}</div></fieldset></form>'
        '<div class="karte-mengen"><svg id="e-bild" viewBox="0 0 440 120" role="img" aria-label="Skizze der Container"></svg>'
        '<dl class="werte" aria-live="polite">'
        f'<div><dt>Volumen</dt><dd id="e-vol">ca. {zahl(rund)} m³</dd></div>'
        f'<div><dt>Entspricht</dt><dd id="e-con">ca. {cont} × 7 m³</dd></div>'
        f'<div><dt>Dauer</dt><dd id="e-dauer">{dauer}</dd></div></dl>'
        '<p class="annahme">Gerechnet mit 8 m³ je Zimmer und 5 m³ je Kellerraum, mal Füllgrad. Das ist eine grobe Schätzung, den Festpreis nennen wir nach der Besichtigung.</p>'
        f'<a class="e-knopf voll" href="../?quelle=entruempelung-{ort}#kontakt" style="justify-self:start">Besichtigung anfragen</a></div></div>'
        f'<div class="beispiel"><div><small>Rechenbeispiel</small><b>{zahl(rund)} m³</b></div>'
        f'<p>{e(b["text"])} Bei „{FUELL[b["fuell"]]}“ ergibt das etwa {zahl(rund)} m³, also etwa {cont} Container à 7 m³ Volumen. Dauer: {dauer}.</p></div>'
        "</div></section>",
        # Ort
        f'<section class="lokal"><div class="huelle"><h2>{e(i["lokal_titel"])}</h2><div class="spalten">'
        + "".join(f"<p>{e(x)}</p>" for x in i["lokal"]) + "</div></div></section>",
        (f'<section class="vn-abschnitt"><div class="huelle"><h2 style="font-size:22px">Aus unseren Einsätzen</h2>{vn_html}</div></section>' if vn_html else ""),
        f'<section class="fragen-abschnitt"><div class="huelle"><h2>{e(i["fragen_titel"])}</h2><div class="fragen">{fragen_html(i["fragen"])}</div></div></section>',
        f'<section class="gebiet-abschnitt"><div class="huelle"><h2>Entrümpelung in ganz {e(o["name"])}</h2><div class="gebiet"><div><div class="chips">'
        + "".join(f"<span>{e(s)}</span>" for s in i["stadtteile"])
        + f'</div><p class="klein">{nachbar_links(LK, ort)}</p><div class="mehr">{weitere_leistungen(LK, ort)}</div></div>{karte(ort)}</div></div></section>',
        f'<section class="schluss"><div class="huelle">{kontakt(LK, ort, i["kontakt_titel"], i["kontakt_text"])}</div></section>',
        "</main>",
        fuss(eigenes_skript=SKRIPT),
    ]
    return "\n".join(teile)
