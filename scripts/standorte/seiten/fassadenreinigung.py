"""Fassadenreinigung je Ort (Umbau 01.12.2026). Design: Klinkerrot, Signatur = Materialmuster (Breite × Höhe, Material).
Verfahren und Technik wie standorte/rechner.js (fassade): Fläche = Breite × Höhe, über 6 m Höhe Hebebühne, Putz = Niederdruck + Reiniger,
Klinker/Stein = Heißwasser / Niederdruck, Glas/Metall = Reinwasser; vor der ganzen Fläche eine Probefläche. Keine Preise.
Texte: inhalte/fassadenreinigung.py.
"""
from seiten.gemeinsam import (gebiet_chips, ORTE, LEISTUNGEN, e, zahl, kopf, nav, fragen_html, kontakt, karte,
                              nachbar_links, weitere_leistungen, fuss, km_buero, pruefe_inhalt, PRAXIS)
from seiten.gemeinsam import RECHEN_HINWEIS
from inhalte.fassadenreinigung import INHALT

LK = "fassadenreinigung"
pruefe_inhalt(LK, INHALT)

MATERIAL = {
    "putz": ("Putz", "Niederdruck + Reiniger"),
    "klinker": ("Klinker", "Heißwasser / Niederdruck"),
    "glas": ("Glas und Metall", "Reinwasser"),
}


def technik(h):
    return "gemietete Hebebühne oder Gerüst" if h > 6 else "vom Boden mit Teleskoplanze"


CSS = """
:root{--klinker:#9b3d2e;--tief:#4d1a12;--mauer:#f6efe9;--moertel:#e4d6ca;--tinte:#2b1d19;--leise:#6b5850;--linie:#dccdc0;--weiss:#fff;--creme:#fbf6f0}
body{background:var(--mauer);color:var(--tinte)}
a{color:var(--klinker)}
.huelle{max-width:1100px;margin:0 auto;padding:0 22px}
h1{font-size:clamp(30px,4.6vw,50px);line-height:1.08;letter-spacing:-.02em}
h1 span{display:block;margin-top:10px;font-size:clamp(17px,2.2vw,21px);line-height:1.4;font-weight:500;color:var(--leise);letter-spacing:0}
h2{font-size:clamp(24px,3vw,33px);line-height:1.18;letter-spacing:-.015em}
h3{font-size:17px;line-height:1.3}
/* Kopf: Klinkerwand mit Schild */
.wand{background-color:var(--klinker);background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='72' height='48'%3E%3Cg fill='none' stroke='%23f3dfcf' stroke-opacity='.38' stroke-width='3'%3E%3Cpath d='M0 1.5h72M0 25.5h72M36 1.5v24M0 25.5v23M72 25.5v23'/%3E%3C/g%3E%3C/svg%3E");padding:46px 0 58px;border-bottom:8px solid var(--tief)}
.schild{background:var(--creme);border-radius:6px;padding:30px 34px;max-width:780px;box-shadow:0 10px 0 rgba(77,26,18,.35)}
.marke{font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--klinker);margin-bottom:12px}
.unter{margin-top:16px;font-size:18px;color:#3e2d27;max-width:660px}
.knoepfe{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}
.knopf{display:inline-flex;align-items:center;min-height:46px;padding:11px 22px;border-radius:4px;font-weight:600;font-size:15px;text-decoration:none;border:2px solid var(--tief);color:var(--tief)}
.knopf.voll{background:var(--klinker);border-color:var(--klinker);color:#fff}
.knopf:hover{background:var(--tief);border-color:var(--tief);color:#fff}
/* Befund */
.befund{padding:60px 0 20px}
.befund h2{max-width:760px}
.tabelle{margin-top:24px;border-top:3px solid var(--klinker)}
.tabelle div{display:grid;grid-template-columns:minmax(0,200px) minmax(0,1fr);gap:24px;padding:16px 0;border-bottom:1px solid var(--linie)}
.tabelle dt{font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;color:var(--klinker)}
.tabelle dd{color:#3e2d27}
.faktum{margin-top:18px;font-size:15px;color:var(--leise);max-width:760px}
/* Materialmuster */
.muster-abschnitt{padding:56px 0 20px}
.muster{display:grid;grid-template-columns:minmax(0,.95fr) minmax(0,1.05fr);gap:0;margin-top:24px;background:var(--weiss);border:1px solid var(--linie);border-radius:6px;overflow:hidden}
.steuer{padding:26px;display:grid;gap:18px;align-content:start;border-right:1px solid var(--linie)}
.steuer legend{font-size:14px;color:var(--leise);margin-bottom:8px;padding:0}
.stoffe{border:0;padding:0;min-width:0}
.stoff-reihe{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.stoff{position:relative;display:block;cursor:pointer}
.stoff input{-webkit-appearance:none;appearance:none;position:absolute;inset:0;width:100%;height:100%;opacity:0;margin:0;cursor:pointer}
.stoff span{display:block;border:2px solid var(--linie);border-radius:6px;overflow:hidden;font-size:13.5px;font-weight:600;text-align:center;line-height:1.3}
.stoff i{display:block;height:46px;border-bottom:1px solid var(--linie)}
.stoff b{display:block;padding:8px 4px;font-weight:600}
.stoff input:checked+span{border-color:var(--klinker);box-shadow:0 0 0 2px var(--klinker)}
.stoff input:focus-visible+span{outline:3px solid #00C5C4;outline-offset:2px}
.t-putz{background:#e9dfd2;background-image:radial-gradient(#cdbfae 1px,transparent 1.4px);background-size:7px 7px}
.t-klinker{background-color:#9b3d2e;background-image:linear-gradient(rgba(243,223,207,.4) 2px,transparent 2px),linear-gradient(90deg,rgba(243,223,207,.4) 2px,transparent 2px);background-size:24px 12px,24px 12px}
.t-glas{background:linear-gradient(115deg,#cfe0e6 0 38%,#eaf3f6 38% 46%,#cfe0e6 46%);background-size:100% 100%}
.masse{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.masse label{display:block;font-size:14px;color:var(--leise);margin-bottom:6px}
.masse input{width:100%;min-height:46px;border:1.5px solid var(--tief);border-radius:4px;padding:8px 12px;font:inherit;font-size:18px;font-weight:600;background:#fff;color:var(--tinte)}
.probe{font-size:13.5px;color:var(--leise)}
.zeichnung{padding:22px;background:var(--creme);display:grid;gap:16px;align-content:start}
.zeichnung svg{width:100%;max-width:420px;height:auto;margin:0 auto;display:block}
.befunde{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.befunde div{background:#fff;border:1px solid var(--linie);border-top:3px solid var(--klinker);padding:10px 12px;border-radius:4px}
.befunde dt{font-size:12px;color:var(--leise)}
.befunde dd{font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;font-size:17px;line-height:1.25;margin-top:2px;overflow-wrap:anywhere}
.beispiel{margin-top:20px;border-left:6px solid var(--klinker);background:#fff;border-radius:0 6px 6px 0;padding:18px 22px;display:grid;grid-template-columns:auto minmax(0,1fr);gap:6px 22px;align-items:center;border-top:1px solid var(--linie);border-right:1px solid var(--linie);border-bottom:1px solid var(--linie)}
.beispiel small{display:block;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--klinker)}
.beispiel b{font-family:'Plus Jakarta Sans',sans-serif;font-size:28px;line-height:1.1}
/* Ruß */
.russ{margin-top:56px;background:var(--tief);color:#f3e6dc;padding:50px 0}
.russ h2{color:#fff;font-size:clamp(22px,2.6vw,29px)}
.russ p{margin-top:12px;max-width:640px;color:#e8d5c8}
.russ-bilder{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:24px;max-width:760px}
.russ figure{position:relative;border-radius:4px;overflow:hidden;aspect-ratio:4/3;background:#6d3226}
.russ img{width:100%;height:100%;object-fit:cover}
.russ figcaption{position:absolute;left:10px;top:10px;background:rgba(0,0,0,.7);color:#fff;font-size:12px;padding:3px 9px;border-radius:3px}
.russ small{display:block;margin-top:10px;font-size:13px;color:#d6bfb0}
/* Ort-Text */
.lokal{padding:60px 0 20px}
.lokal .huelle{display:grid;grid-template-columns:minmax(0,.7fr) minmax(0,1.3fr);gap:44px;align-items:start}
.lokal h2{position:sticky;top:20px}
.lokal p{color:#3e2d27}
.lokal p+p{margin-top:14px}
.fragen-abschnitt{padding:50px 0 20px}
.fragen{margin-top:22px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;align-items:start}
.fragen details{background:#fff;border:1px solid var(--linie);border-top:3px solid var(--klinker);padding:0 18px}
.fragen summary{cursor:pointer;min-height:52px;display:flex;align-items:center;justify-content:space-between;gap:14px;font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;font-size:16px;list-style:none;padding:10px 0}
.fragen summary::-webkit-details-marker{display:none}
.fragen summary::after{content:"+";color:var(--klinker);font-size:22px}
.fragen details[open] summary::after{content:"–"}
.fragen p{padding:0 0 16px;color:var(--leise)}
.gebiet-abschnitt{padding:50px 0 50px}
.gebiet{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;margin-top:22px;align-items:start}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips span{background:#fff;border:1px solid var(--linie);border-radius:3px;padding:5px 11px;font-size:13.5px}
.klein{font-size:14px;color:var(--leise);margin-top:14px}
.cc-map{border-radius:6px;overflow:hidden;border:1px solid var(--linie)}
.mehr{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.mehr a{font-size:13.5px;text-decoration:none;border:1px solid var(--linie);border-radius:3px;padding:7px 12px;color:var(--tinte);background:#fff;min-height:36px;display:inline-flex;align-items:center}
.mehr a:hover{border-color:var(--klinker)}
.schluss{padding:0 0 60px}
.cc-kontakt{background:var(--klinker);color:#fff;border-radius:6px;padding:34px;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:28px;align-items:center}
.cc-kontakt p{color:#f6e3d8;margin:8px 0 18px}
.cc-kontakt ul{list-style:none;display:grid;gap:8px;font-size:15px;color:#f6e3d8}
.cc-kontakt a{color:#fff}
.cc-knopf{display:inline-flex;align-items:center;min-height:46px;padding:11px 22px;border-radius:4px;background:var(--creme);color:var(--tief)!important;font-weight:700;text-decoration:none}
@media (max-width:980px){.muster{grid-template-columns:1fr}.steuer{border-right:0;border-bottom:1px solid var(--linie)}.lokal .huelle{grid-template-columns:1fr;gap:18px}.lokal h2{position:static}}
@media (max-width:760px){.gebiet,.cc-kontakt,.fragen,.beispiel{grid-template-columns:1fr}.tabelle div{grid-template-columns:1fr;gap:4px}.schild{padding:22px}.cc-kontakt{padding:26px}}
@media (max-width:520px){.befunde{grid-template-columns:1fr}.stoff-reihe{grid-template-columns:1fr}.stoff i{height:30px}}
"""

SKRIPT = r"""
(function () {
  var f = document.getElementById('fform'), svg = document.getElementById('f-bild');
  if (!f) return;
  var NS = 'http://www.w3.org/2000/svg';
  var V = {putz: 'Niederdruck + Reiniger', klinker: 'Heißwasser / Niederdruck', glas: 'Reinwasser'};
  var N = {putz: 'Putz', klinker: 'Klinker', glas: 'Glas und Metall'};
  function el(p, n, a) { var x = document.createElementNS(NS, n); for (var k in a) x.setAttribute(k, a[k]); p.appendChild(x); return x; }
  function wert(i) { var v = parseFloat(String(i.value).replace(',', '.')); if (isNaN(v)) v = +i.min; return Math.max(+i.min, Math.min(+i.max, v)); }
  function fmt(n) { return n.toLocaleString('de-DE', {maximumFractionDigits: 1}); }
  function rechne() {
    var b = wert(f.elements.breite), h = wert(f.elements.hoehe), m = f.elements.material.value;
    document.getElementById('f-flaeche').textContent = 'ca. ' + fmt(Math.round(b * h)) + ' m²';
    document.getElementById('f-technik').textContent = h > 6 ? 'gemietete Hebebühne oder Gerüst' : 'vom Boden mit Teleskoplanze';
    document.getElementById('f-verfahren').textContent = V[m];
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var W = 400, H = 280, ax = 44, ay = 16, aw = W - ax - 20, ah = H - ay - 50;
    var s = Math.min(aw / b, ah / h), w = Math.max(8, b * s), hh = Math.max(8, h * s), x = ax + (aw - w) / 2, y = ay + (ah - hh);
    var defs = el(svg, 'defs', {});
    var p1 = el(defs, 'pattern', {id: 'p-klinker', width: 24, height: 12, patternUnits: 'userSpaceOnUse'});
    el(p1, 'rect', {width: 24, height: 12, fill: '#9b3d2e'});
    el(p1, 'path', {d: 'M0 .5h24M12 .5v6M0 6.5h24M0 6.5v6M24 6.5v6', stroke: '#f3dfcf', 'stroke-opacity': .45, fill: 'none'});
    var p2 = el(defs, 'pattern', {id: 'p-putz', width: 7, height: 7, patternUnits: 'userSpaceOnUse'});
    el(p2, 'rect', {width: 7, height: 7, fill: '#e9dfd2'}); el(p2, 'circle', {cx: 3, cy: 3, r: 1, fill: '#cdbfae'});
    var p3 = el(defs, 'pattern', {id: 'p-glas', width: 40, height: 40, patternUnits: 'userSpaceOnUse'});
    el(p3, 'rect', {width: 40, height: 40, fill: '#cfe0e6'}); el(p3, 'path', {d: 'M0 40L40 0', stroke: '#fff', 'stroke-width': 6, 'stroke-opacity': .6});
    el(svg, 'rect', {x: x, y: y, width: w, height: hh, fill: 'url(#p-' + m + ')', stroke: '#4d1a12', 'stroke-width': 2});
    el(svg, 'line', {x1: 10, y1: y + hh, x2: W - 10, y2: y + hh, stroke: '#4d1a12', 'stroke-width': 2});
    if (h > 6) {
      var gy = y + hh - 6 * s;
      el(svg, 'line', {x1: x - 6, y1: gy, x2: x + w + 6, y2: gy, stroke: '#4d1a12', 'stroke-dasharray': '5 4', 'stroke-width': 1.6});
      var t6 = el(svg, 'text', {x: x - 10, y: gy + 4, 'text-anchor': 'end', 'font-size': 11, fill: '#4d1a12', 'font-family': 'Inter, sans-serif'}); t6.textContent = '6 m';
    }
    var tb = el(svg, 'text', {x: x + w / 2, y: y + hh + 22, 'text-anchor': 'middle', 'font-size': 13, fill: '#2b1d19', 'font-family': 'Inter, sans-serif'}); tb.textContent = fmt(b) + ' m breit';
    var th = el(svg, 'text', {x: x + w / 2, y: y + hh + 40, 'text-anchor': 'middle', 'font-size': 13, fill: '#6b5850', 'font-family': 'Inter, sans-serif'}); th.textContent = fmt(h) + ' m hoch · ' + N[m];
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
  }
  f.addEventListener('input', rechne); f.addEventListener('change', rechne); rechne();
})();
"""


def russ_html():
    fall = next(x for x in PRAXIS if LK in x["leistungen"])
    w, h = (800, 600) if fall["format"] == "quer" else (800, 1067)
    bilder = "".join(
        f'<figure><img src="../images/praxis/{e(d)}" srcset="../images/praxis/{e(d[:-5])}-400.webp 400w, ../images/praxis/{e(d)} 800w" sizes="(max-width: 700px) 45vw, 400px" alt="Fassadenreinigung, {"Vorher" if k == "vorher" else "Nachher"}: {e(fall["bildtext"])}" width="{w}" height="{h}" loading="lazy">'
        f'<figcaption>{"Vorher" if k == "vorher" else "Nachher"}</figcaption></figure>'
        for d, k in [(fall["vorher"], "vorher"), (fall["nachher"], "nachher")])
    return ('<section class="russ"><div class="huelle"><h2>Aus unseren Einsätzen: Klinker nach einem Brand</h2>'
            '<p>Schwarzer Ruß auf der Klinkerwand, danach wieder roter Stein.</p>'
            f'<div class="russ-bilder">{bilder}</div>'
            '<small>Das Nachher-Foto zeigt dieselbe Wand aus einem etwas anderen Winkel.</small></div></section>')


def render(ort):
    i, o, l = INHALT[ort], ORTE[ort], LEISTUNGEN[LK]
    b = i["beispiel"]
    flaeche = round(b["breite"] * b["hoehe"])
    mat_name, verfahren = MATERIAL[b["material"]]
    tech = technik(b["hoehe"])
    om = i["ortsmodul"]
    d = km_buero(ort)
    stoffe = "".join(
        f'<label class="stoff"><input type="radio" name="material" value="{k}"{" checked" if k == b["material"] else ""}><span><i class="t-{k}"></i><b>{e(n)}</b></span></label>'
        for k, (n, _) in MATERIAL.items())
    zeilen = "".join(f"<div><dt>{e(k)}</dt><dd>{e(t)}</dd></div>" for k, t in om["zeilen"])
    teile = [
        kopf(LK, ort, i["titel"], i["meta"], CSS, i["fragen"]),
        nav("#2b1d19"),
        '<main id="main">',
        f'<section class="wand"><div class="huelle"><div class="schild"><p class="marke">Fassadenreinigung · {e(o["name"])}</p>'
        f'<h1>{i["h1"]}</h1><p class="unter">{e(i["einstieg"])}</p>'
        '<div class="knoepfe"><a class="knopf voll" href="#muster">Material und Fläche prüfen</a><a class="knopf" href="tel:+4922195490625">0221 95490625</a></div></div></div></section>',
        # Befund
        f'<section class="befund"><div class="huelle"><h2>{e(om["titel"])}</h2><dl class="tabelle">{zeilen}</dl>'
        f'<p class="faktum">{e(om["fazit"])}</p></div></section>',
        # Materialmuster
        f'<section class="muster-abschnitt" id="muster"><div class="huelle"><h2>{e(i["werkzeug_titel"])}</h2><div class="muster">'
        '<form class="steuer" id="fform" onsubmit="return false" aria-label="Angaben zur Fassade">'
        f'<fieldset class="stoffe"><legend>Material</legend><div class="stoff-reihe">{stoffe}</div></fieldset>'
        f'<div class="masse"><div><label for="f-breite">Breite in m</label><input id="f-breite" name="breite" type="number" min="1" max="1000" step="any" value="{b["breite"]}" inputmode="decimal"></div>'
        f'<div><label for="f-hoehe">Höhe in m</label><input id="f-hoehe" name="hoehe" type="number" min="1" max="120" step="any" value="{b["hoehe"]}" inputmode="decimal"></div></div>'
        '<p class="probe">Vor der ganzen Fläche reinigen wir eine Probefläche. Klinker: Heißwasser oder Niederdruck. Naturstein nur nach Probefläche und mit niedrigem Druck. Auf Wunsch fangen wir das Waschwasser auf und entsorgen es, das ist deutlich aufwendiger und kostet mehr. Den Preis nennen wir nach der Besichtigung.</p>'
        f'<a class="knopf voll" href="../?quelle=fassadenreinigung-{ort}#kontakt" style="justify-self:start">Besichtigung anfragen</a></form>'
        '<div class="zeichnung"><svg id="f-bild" viewBox="0 0 400 280" role="img" aria-label="Skizze der Fassade mit Maßen"></svg>'
        '<dl class="befunde" aria-live="polite">'
        f'<div><dt>Fläche</dt><dd id="f-flaeche">ca. {zahl(flaeche)} m²</dd></div>'
        f'<div><dt>Technik</dt><dd id="f-technik">{tech}</dd></div>'
        f'<div><dt>Verfahren</dt><dd id="f-verfahren">{verfahren}</dd></div></dl></div></div>'
        f'<div class="beispiel"><div><small>Rechenbeispiel</small><b>{zahl(flaeche)} m²</b></div>'
        f'<p>{e(b["text"])} Bei {zahl(b["breite"], 0 if b["breite"] % 1 == 0 else 1)} m Breite und {zahl(b["hoehe"], 0 if b["hoehe"] % 1 == 0 else 1)} m Höhe sind das etwa {zahl(flaeche)} m² {mat_name}, Verfahren {verfahren}, Technik: {tech}. {e(RECHEN_HINWEIS)}</p></div>'
        "</div></section>",
        russ_html(),
        f'<section class="lokal"><div class="huelle"><h2>{e(i["lokal_titel"])}</h2><div>'
        + "".join(f"<p>{e(x)}</p>" for x in i["lokal"]) + "</div></div></section>",
        f'<section class="fragen-abschnitt"><div class="huelle"><h2>{e(i["fragen_titel"])}</h2><div class="fragen">{fragen_html(i["fragen"])}</div></div></section>',
        f'<section class="gebiet-abschnitt"><div class="huelle"><h2>Fassadenreinigung in ganz {e(o["name"])}</h2><div class="gebiet"><div><div class="chips">'
        + gebiet_chips(ort, i["stadtteile"])
        + f'</div><p class="klein">{nachbar_links(LK, ort)}</p><div class="mehr">{weitere_leistungen(LK, ort)}</div></div>{karte(ort)}</div></div></section>',
        f'<section class="schluss"><div class="huelle">{kontakt(LK, ort, i["kontakt_titel"], i["kontakt_text"])}</div></section>',
        "</main>",
        fuss(eigenes_skript=SKRIPT),
    ]
    return "\n".join(teile)
