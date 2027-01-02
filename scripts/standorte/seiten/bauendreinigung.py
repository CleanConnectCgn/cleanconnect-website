"""Bauendreinigung je Ort (Umbau 01.12.2026). Design: Beton-Grau, Signalgelb nur als schmaler Akzent,
Signatur = Übergabe-Checkliste je Gewerk plus Aufwandsschätzung.
Rechenmodell wie standorte/rechner.js (bauend): h = m² / Leistung (16 Feinstaub | 11 normal nach Ausbau | 7 stark, seit 03.12.2026; vorher 14 | 9 | 6), Spanne
floor(h × 0,85) bis ceil(h × 1,15) Arbeitsstunden; über 40 h mehrere Personen, 1–2 Tage, sonst kleines Team, 1 Tag.
Richtpreis seit 03.12.2026: h × 38 € netto als Spanne (×0,9 bis ×1,15, mind. 150 €); fester Preis nach Besichtigung oder Fotos. Texte: inhalte/bauendreinigung.py.
"""
import json
import math

from seiten.gemeinsam import (gebiet_chips, inkl, ORTE, LEISTUNGEN, ORT_REIHENFOLGE, e, zahl, kopf, nav, fragen_html, kontakt, karte,
                              nachbar_links, weitere_leistungen, vorher_nachher, fuss, km_buero, pruefe_inhalt)
from seiten.gemeinsam import RECHEN_HINWEIS, MINDEST_AUFTRAG, spanne, spanne_txt
from inhalte.bauendreinigung import INHALT

LK = "bauendreinigung"
pruefe_inhalt(LK, INHALT)

ZUSTAND = [("16", "nur Feinstaub"), ("11", "normal nach Ausbau"), ("7", "stark: Farbe, Mörtel, Folien")]
SATZ = 38   # € netto je Stunde, Richtpreis im Rechner
# Gewerk: (Schlüssel, Name, was bei der Übergabe geprüft und gereinigt wird)
GEWERKE = [
    ("maler", "Maler und Lackierer", "Farbspritzer auf Glas, Fliesen und Rahmen materialgerecht lösen, Lackflächen nur nach Absprache"),
    ("putz", "Trockenbau und Putz", "Baustaub und Mörtelreste von Wänden, Sockeln und Fensterbänken nehmen"),
    ("boden", "Bodenleger", "Folienreste und Klebeband aufnehmen, den Boden nach Belag reinigen"),
    ("fliese", "Fliesenleger", "Mörtelreste von Fliesen, Fugen und Sockeln lösen"),
    ("sanitaer", "Sanitär und Küche", "Sanitärobjekte und Küchen reinigen, Etiketten und Aufkleber abziehen"),
    ("fenster", "Fenster und Türen", "Fenster, Rahmen und Falze reinigen, Markierungen und Folien entfernen"),
    ("elektro", "Elektro und Heizung", "Steckdosen, Rahmen und Heizkörper abwischen"),
]
BASIS = "Baustaub von allen Flächen aufnehmen"


def aufwand(flaeche, zustand):
    h = flaeche / int(zustand)
    von, bis = math.floor(h * 0.85), math.ceil(h * 1.15)
    team = "mehrere Personen, 1–2 Tage" if h > 40 else "kleines Team, 1 Tag"
    return h, von, bis, team


def richtpreis(h):
    """Wie das Skript: h × 38 € als Spanne, mindestens 150 € je Auftrag."""
    unten, oben, mindest = spanne(h * SATZ, MINDEST_AUFTRAG)
    return f"{MINDEST_AUFTRAG} € netto (Mindestauftrag)" if mindest else f"ca. {spanne_txt(unten, oben)} netto"


def brutto_preis(h):
    unten, oben, mindest = spanne(h * SATZ, MINDEST_AUFTRAG)
    return ("" if mindest else "ca. ") + inkl(unten, oben) + " inkl. MwSt."


CSS = """
/* Preis inkl. MwSt. (PAngV) */
.brutto{display:block;font-weight:800}
:root{--beton:#e3e3e0;--beton2:#d3d4d1;--weiss:#f7f7f5;--dunkel:#25282a;--mitte:#575c60;--linie:#bdbfbc;--gelb:#f2c300;--hell:#c9ccce}
body{background:var(--beton);color:var(--dunkel)}
a{color:#25282a}
.huelle{max-width:1120px;margin:0 auto;padding:0 22px}
.streifen{height:10px;background:repeating-linear-gradient(-45deg,var(--gelb) 0 14px,var(--dunkel) 14px 28px)}
.hero{background:var(--dunkel);color:#fff;padding:54px 0 58px}
.hero-raster{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,.7fr);gap:50px;align-items:start}
.marke{font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--hell)}
h1{font-size:clamp(30px,4.8vw,54px);line-height:1.06;letter-spacing:-.02em;margin-top:14px;font-weight:800}
h1 span{display:block;color:var(--hell);font-weight:500;margin-top:10px;font-size:.58em;line-height:1.25;letter-spacing:0}
.unter{margin-top:18px;font-size:18px;max-width:650px;color:#dcdfe0}
.knoepfe{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.knopf{display:inline-flex;align-items:center;min-height:46px;padding:12px 22px;font-weight:700;font-size:15px;text-decoration:none;border:2px solid #fff;color:#fff}
.knopf-haupt{background:var(--gelb);border-color:var(--gelb);color:var(--dunkel)}
.knopf:hover{background:#fff;color:var(--dunkel)}
.tafel{background:var(--beton);color:var(--dunkel);border-left:8px solid var(--gelb);padding:20px 22px}
.tafel h2{font-size:15px;letter-spacing:.1em;text-transform:uppercase;line-height:1.3}
.tafel dl{margin-top:10px}
.tafel div{padding:11px 0;border-top:1px solid var(--linie)}
.tafel dt{font-size:12px;color:var(--mitte);letter-spacing:.06em;text-transform:uppercase}
.tafel dd{font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;font-size:17px;margin-top:2px}
/* Baulagen */
.lage{padding:68px 0 40px}
h2{font-size:clamp(25px,3.1vw,36px);line-height:1.12;letter-spacing:-.015em;max-width:780px;font-weight:800}
h3{font-size:18px;line-height:1.3}
.stationen{list-style:none;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:2px;margin-top:28px;background:var(--linie);border:2px solid var(--linie)}
.stationen li{background:var(--weiss);padding:18px 18px 20px;counter-increment:st}
.stationen li::before{content:counter(st,decimal-leading-zero);display:block;font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;font-size:30px;line-height:1;color:var(--mitte);border-bottom:4px solid var(--gelb);width:max-content;padding-bottom:6px;margin-bottom:12px}
.stationen b{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-size:16.5px;line-height:1.3}
.stationen span{display:block;font-size:14.5px;color:var(--mitte);margin-top:6px}
.stationen{counter-reset:st}
.spalten{columns:2;column-gap:44px;margin-top:34px}
.spalten p{break-inside:avoid;margin-bottom:14px;color:#33383b}
/* Werkzeug */
.werkzeug{padding:40px 0 70px}
.wz-raster{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:0;margin-top:26px;border:2px solid var(--dunkel);background:var(--weiss)}
.wz-links{padding:26px;display:grid;gap:24px;align-content:start}
fieldset{border:0;min-width:0}
legend{font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--mitte);margin-bottom:10px;font-weight:700}
.gewerke{display:grid;gap:8px}
.haken{display:flex;align-items:center;gap:12px;min-height:46px;padding:8px 14px;border:2px solid var(--linie);background:#fff;cursor:pointer;font-weight:600;font-size:15px}
.haken input{width:22px;height:22px;accent-color:var(--dunkel);flex:none}
.haken:has(input:checked){border-color:var(--dunkel);background:var(--beton)}
.haken:has(input:focus-visible){outline:3px solid #00C5C4;outline-offset:2px}
.eingabe-zeile{display:grid;gap:10px}
.eingabe-zeile label.k{font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--mitte);font-weight:700}
.zahl{width:100%;min-height:48px;border:2px solid var(--linie);background:#fff;padding:10px 12px;font:inherit;font-size:18px;color:var(--dunkel)}
.zahl:focus-visible{outline:3px solid #00C5C4;outline-offset:2px}
.zustand{display:grid;gap:8px}
.zustand label{display:flex;align-items:center;gap:12px;min-height:46px;padding:8px 14px;border:2px solid var(--linie);background:#fff;cursor:pointer;font-size:15px;font-weight:600}
.zustand input{width:20px;height:20px;accent-color:var(--dunkel);flex:none}
.zustand label:has(input:checked){border-color:var(--dunkel);background:var(--beton)}
.zustand label:has(input:focus-visible){outline:3px solid #00C5C4;outline-offset:2px}
.wz-links,.wz-rechts,.wz-rechts li,.wz-rechts span{min-width:0;overflow-wrap:anywhere}
.wz-rechts{background:var(--dunkel);color:#fff;padding:26px;display:grid;gap:16px;align-content:start}
.wz-rechts .l{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--hell)}
.wz-rechts .gross{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;font-size:clamp(26px,3vw,36px);line-height:1.1;font-variant-numeric:tabular-nums;border-bottom:4px solid var(--gelb);max-width:100%;overflow-wrap:anywhere;padding-bottom:6px;margin-top:4px}
.wz-rechts .preis{display:block;font-size:19px;font-weight:700;color:#fff;font-variant-numeric:tabular-nums}
.wz-rechts .team{font-size:16px;color:#e8eaeb}
.wz-rechts .liste{list-style:none;display:grid;gap:8px;border-top:1px solid #4a4f53;padding-top:14px}
.wz-rechts .liste li{display:grid;grid-template-columns:18px minmax(0,1fr);gap:10px;font-size:14.5px;color:#e8eaeb}
.wz-rechts .liste li::before{content:"";width:12px;height:12px;border:2px solid var(--hell);margin-top:6px}
.wz-rechts .liste b{color:#fff}
.wz-rechts .klein{font-size:13px;color:var(--hell)}
.wz-rechts a{color:#fff}
/* Beispiel */
.beispiel{background:var(--beton2);border-top:1px solid var(--linie);border-bottom:1px solid var(--linie);padding:44px 0}
.beispiel .huelle{display:grid;grid-template-columns:auto minmax(0,1fr);gap:10px 40px;align-items:center}
.beispiel .l{display:block;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--mitte);font-weight:700}
.beispiel b{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-size:40px;line-height:1.1;font-weight:800;font-variant-numeric:tabular-nums}
.beispiel p{max-width:720px;color:#33383b}
/* Einsätze */
.einsaetze{padding:70px 0 10px}
.vn-reihe{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:34px;margin-top:6px}
.cc-vn{margin-top:20px}
.cc-vn p{color:var(--mitte);margin:6px 0 12px;max-width:760px}
.cc-vn-bilder{display:flex;flex-wrap:wrap;gap:8px}
.cc-vn figure{position:relative;width:min(100%,250px);aspect-ratio:3/4;overflow:hidden;border:2px solid var(--dunkel)}
.cc-vn img{width:100%;height:100%;object-fit:cover}
.cc-vn figcaption{position:absolute;left:0;bottom:0;background:var(--dunkel);color:#fff;font-size:12px;padding:4px 10px;letter-spacing:.06em;text-transform:uppercase}
/* Fragen */
.fragen-bereich{padding:60px 0 66px}
.fragen{margin-top:22px;max-width:880px;display:grid;gap:8px}
.fragen details{background:var(--weiss);border:2px solid var(--linie);padding:0 18px}
.fragen details[open]{border-color:var(--dunkel);border-left:8px solid var(--gelb)}
.fragen summary{cursor:pointer;font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;font-size:16.5px;list-style:none;display:flex;justify-content:space-between;gap:20px;min-height:52px;align-items:center}
.fragen summary::-webkit-details-marker{display:none}
.fragen summary::after{content:"+";font-size:24px;line-height:1}
.fragen details[open] summary::after{content:"–"}
.fragen p{padding:0 0 16px;color:#33383b}
/* Gebiet */
.gebiet{background:var(--beton2);padding:58px 0;border-top:1px solid var(--linie)}
.gebiet-raster{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:30px;margin-top:22px;align-items:start}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips span{background:var(--weiss);border:1px solid var(--linie);padding:5px 12px;font-size:13.5px}
.klein{font-size:14px;color:var(--mitte);margin-top:14px}
.mehr{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.mehr a{display:inline-flex;align-items:center;min-height:40px;font-size:13.5px;text-decoration:none;border:1px solid var(--linie);padding:6px 12px;background:var(--weiss)}
.mehr a:hover{border-color:var(--dunkel)}
.cc-map{border:2px solid var(--dunkel)}
.abschluss{padding:56px 0 64px}
.cc-kontakt{background:var(--dunkel);color:#fff;padding:34px;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:28px;align-items:center;border-top:10px solid var(--gelb)}
.cc-kontakt p{color:#d3d6d8;margin:8px 0 18px}
.cc-kontakt ul{list-style:none;display:grid;gap:8px;font-size:15px;color:#e8eaeb}
.cc-kontakt a{color:#fff}
.cc-knopf{display:inline-flex;align-items:center;min-height:46px;padding:12px 22px;background:var(--gelb);color:#25282a!important;font-weight:700;text-decoration:none}
@media (max-width:1000px){.stationen{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:820px){.hero-raster,.wz-raster,.gebiet-raster,.cc-kontakt,.beispiel .huelle,.vn-reihe{grid-template-columns:1fr}.spalten{columns:1}.cc-kontakt{padding:26px}.hero-raster{gap:30px}.hero{padding:40px 0 44px}}
@media (max-width:480px){.stationen{grid-template-columns:1fr}.wz-links,.wz-rechts{padding:20px}.wz-rechts .gross{font-size:30px}}
"""

SKRIPT = r"""
(function () {
  var f = document.getElementById('wform');
  if (!f) return;
  var G = __GEWERKE__, BASIS = __BASIS__;
  function rechne() {
    var fl = parseFloat(f.elements.flaeche.value);
    if (!(fl >= 10)) fl = 10;
    if (fl > 20000) fl = 20000;
    var z = parseInt(f.elements.zustand.value, 10), h = fl / z;
    var von = Math.floor(h * 0.85), bis = Math.ceil(h * 1.15);
    document.getElementById('w-stunden').textContent = 'ca. ' + von.toLocaleString('de-DE') + '–' + bis.toLocaleString('de-DE') + ' Arbeitsstunden';
    document.getElementById('w-team').textContent = h > 40 ? 'mehrere Personen, 1–2 Tage' : 'kleines Team, 1 Tag';
    var k = h * 38, u = Math.floor(k * 0.9 / 10 + 0.5) * 10, o = Math.floor(k * 1.15 / 10 + 0.5) * 10;
    document.getElementById('w-preis').textContent = 'Richtpreis: ' + (o < 150 ? '150 € netto (Mindestauftrag)' : 'ca. ' + Math.max(150, u).toLocaleString('de-DE') + '–' + o.toLocaleString('de-DE') + ' € netto');
    var br = function (x) { return Math.round(x * 119 / 100).toLocaleString('de-DE'); };
    document.getElementById('w-brutto').textContent = (o < 150 ? '178,50 €' : 'ca. ' + br(Math.max(150, u)) + '–' + br(o) + ' €') + ' inkl. MwSt.';
    var ul = document.getElementById('w-liste');
    while (ul.firstChild) ul.removeChild(ul.firstChild);
    function punkt(kopf, text) {
      var li = document.createElement('li'), s = document.createElement('span');
      if (kopf) { var b = document.createElement('b'); b.textContent = kopf + ': '; s.appendChild(b); }
      s.appendChild(document.createTextNode(text)); li.appendChild(s); ul.appendChild(li);
    }
    punkt('', BASIS);
    var n = 1;
    G.forEach(function (g) { if (f.elements['g_' + g[0]].checked) { punkt(g[1], g[2]); n++; } });
    document.getElementById('w-anzahl').textContent = 'Übergabeliste: ' + n + (n === 1 ? ' Punkt' : ' Punkte');
  }
  f.addEventListener('input', rechne); f.addEventListener('change', rechne); rechne();
})();
"""


def render(ort):
    i, o, l = INHALT[ort], ORTE[ort], LEISTUNGEN[LK]
    b = i["beispiel"]
    assert str(b["zustand"]) in {z for z, _ in ZUSTAND}, f"{ort}: Zustand 16, 11 oder 7"
    h, von, bis, team = aufwand(b["flaeche"], str(b["zustand"]))
    d = km_buero(ort)
    om = i["ortsmodul"]
    vn = vorher_nachher(LK, 6).split("\n")
    s = ORT_REIHENFOLGE.index(ort) % len(vn)
    vn_html = "".join(vn[(s + k) % len(vn)] for k in range(2)) if len(vn) > 1 else "".join(vn)
    weg = "Heimatstandort Rath/Heumar" if ort == "koeln" else f"{d} km Luftlinie ab Rath/Heumar"
    skript = (SKRIPT.replace("__GEWERKE__", json.dumps([list(g) for g in GEWERKE], ensure_ascii=False))
              .replace("__BASIS__", json.dumps(BASIS, ensure_ascii=False)))
    aktiv = set(b["gewerke"])
    for g in aktiv:
        assert g in {k for k, _, _ in GEWERKE}, f"{ort}: unbekanntes Gewerk {g}"
    haken = "".join(f'<label class="haken"><input type="checkbox" name="g_{k}"{" checked" if k in aktiv else ""}> {e(n)}</label>' for k, n, _ in GEWERKE)
    zust = "".join(f'<label><input type="radio" name="zustand" value="{z}"{" checked" if z == str(b["zustand"]) else ""}> {e(t)}</label>' for z, t in ZUSTAND)
    liste = ''
    anzahl = 1 + len(aktiv)
    teile = [
        kopf(LK, ort, i["titel"], i["meta"], CSS, i["fragen"], bild=None),
        nav("#25282a"),
        '<main id="main">',
        '<div class="streifen" aria-hidden="true"></div>',
        f'<section class="hero"><div class="huelle hero-raster"><div><p class="marke">Bauendreinigung · {e(o["name"])}</p>'
        f'<h1>{i["h1"]}</h1><p class="unter">{e(i["einstieg"])}</p>'
        '<div class="knoepfe"><a class="knopf knopf-haupt" href="#uebergabe">Übergabeliste und Aufwand</a>'
        '<a class="knopf" href="tel:+4922195490625">0221 95490625</a></div></div>'
        '<aside class="tafel" aria-label="Eckdaten"><h2>Baustellentafel</h2><dl>'
        '<div><dt>Richtpreis</dt><dd>38 € netto je Stunde, fester Preis nach Besichtigung</dd></div>'
        '<div><dt>Besichtigung</dt><dd>kostenlos</dd></div>'
        '<div><dt>Rückmeldung</dt><dd>innerhalb von 24 Stunden an Werktagen</dd></div>'
        f'<div><dt>Weg zu Ihnen</dt><dd>{e(weg)}</dd></div></dl></aside></div></section>',
        # Baulagen
        f'<section class="lage"><div class="huelle"><h2>{e(i["lokal_titel"])}</h2>'
        f'<ol class="stationen" aria-label="{e(om["titel"])}">'
        + "".join(f"<li><b>{e(n)}</b><span>{e(t)}</span></li>" for n, t in om["lagen"])
        + '</ol><div class="spalten">' + "".join(f"<p>{e(x)}</p>" for x in i["lokal"]) + "</div></div></section>",
        # Übergabe-Checkliste
        '<section class="werkzeug" id="uebergabe" aria-labelledby="ue-titel"><div class="huelle"><h2 id="ue-titel">Übergabe-Checkliste je Gewerk</h2>'
        '<div class="wz-raster"><form class="wz-links" id="wform" onsubmit="return false" aria-label="Angaben zur Baustelle">'
        f'<fieldset><legend>Welche Gewerke waren da?</legend><div class="gewerke">{haken}</div></fieldset>'
        f'<div class="eingabe-zeile"><label class="k" for="w-flaeche">Fläche in m²</label><input class="zahl" id="w-flaeche" name="flaeche" type="number" min="10" max="20000" step="1" inputmode="numeric" value="{b["flaeche"]}"></div>'
        f'<fieldset><legend>Zustand</legend><div class="zustand">{zust}</div></fieldset></form>'
        '<div class="wz-rechts" aria-live="polite"><div><span class="l">Aufwand, geschätzt</span>'
        f'<span class="gross" id="w-stunden">ca. {zahl(von)}–{zahl(bis)} Arbeitsstunden</span></div>'
        f'<span class="preis" id="w-preis">Richtpreis: {richtpreis(h)}</span><span class="preis brutto" id="w-brutto">{brutto_preis(h)}</span>'
        f'<span class="team" id="w-team">{team}</span>'
        f'<span class="l" id="w-anzahl"></span>'
        f'<ul class="liste" id="w-liste">{liste}</ul>'
        '<span class="klein">Richtpreis zu 38 € netto je Stunde. Den festen Preis nennen wir nach Besichtigung oder anhand von Fotos.</span>'
        f'<a href="../?quelle=bauend-{ort}#kontakt">Angebot anfragen</a></div></div></div></section>',
        # Rechenbeispiel Aufwand
        f'<section class="beispiel"><div class="huelle"><div><span class="l">Beispiel zur Planung</span><b>{zahl(von)}–{zahl(bis)} Std.</b></div>'
        f'<p>{e(b["text"])} Bei {zahl(b["flaeche"])} m² ({e(dict(ZUSTAND)[str(b["zustand"])])}) sind es rund {zahl(h, 1)} Stunden, {e(team)}. Zu 38 € netto je Stunde ergibt das {e(richtpreis(h))}. {e(RECHEN_HINWEIS)}</p></div></section>',
        # Einsätze
        f'<section class="einsaetze"><div class="huelle"><h2>Aus unseren Einsätzen</h2><div class="vn-reihe">{vn_html}</div></div></section>',
        # Fragen
        f'<section class="fragen-bereich"><div class="huelle"><h2>{e(i["fragen_titel"])}</h2><div class="fragen">{fragen_html(i["fragen"])}</div></div></section>',
        # Gebiet
        f'<section class="gebiet"><div class="huelle"><h2>Bauendreinigung in ganz {e(o["name"])}</h2><div class="gebiet-raster"><div><div class="chips">'
        + gebiet_chips(ort, i["stadtteile"])
        + f'</div><p class="klein">{nachbar_links(LK, ort)}</p><div class="mehr">{weitere_leistungen(LK, ort)}</div></div>{karte(ort)}</div></div></section>',
        f'<section class="abschluss"><div class="huelle">{kontakt(LK, ort, i["kontakt_titel"])}</div></section>',
        "</main>",
        fuss(eigenes_skript=skript),
    ]
    return "\n".join(teile)
