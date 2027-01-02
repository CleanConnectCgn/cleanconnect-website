"""Glasreinigung je Ort (Pilot des Umbaus, 01.12.2026). Design: hell, Glas-Blau, Signatur = Fensterfront-Rechner.
Texte: inhalte/glasreinigung.py. Rechenmodell wie standorte/rechner.js (glas), seit 03.12.2026: Std = Viertel(1 Std. Grundaufwand + Flügel × 12 Min, ab dem 11. Flügel 6 Min
(oder m² Glas × 8 Min, ab dem 16. m² 4 Min) × Seiten × Rahmen 1,4 × Höhe 1,25 / 60), mindestens 1 Std. (vorher ohne Grundaufwand, 3 Min je Flügel); Preis 45 € netto/Std. als Spanne (×0,9 bis ×1,15, auf 10 € gerundet),
mindestens 150 € je Auftrag.
"""
from seiten.gemeinsam import (gebiet_chips, inkl, ORTE, LEISTUNGEN, ORT_REIHENFOLGE, e, eur, zahl, kopf, nav, fragen_html, kontakt, karte,
                              nachbar_links, weitere_leistungen, vorher_nachher, fuss, km_buero, STUNDE, MINDEST_AUFTRAG,
                              pruefe_inhalt, beispiel_stunden, spanne_txt, viertel, RECHEN_HINWEIS)
from inhalte.glasreinigung import INHALT

LK = "glasreinigung"
pruefe_inhalt(LK, INHALT)


GRUND_STD = 1             # je Termin: Aufbau, Wasser, Abdecken
MIN_FLUEGEL = 12          # Minuten je Flügel und Seite
MIN_QM = 8                # Minuten je m² Glas und Seite
STAFFEL = {False: 10, True: 15}   # ab dieser Menge (Flügel | m²) nur noch die halben Minuten je Stück


def glas_preis(fluegel, seiten=2, rahmen=False, oben=False, qm=False):
    g = STAFFEL[qm]
    menge = min(fluegel, g) + max(0, fluegel - g) / 2
    std = max(1, viertel(GRUND_STD + menge * (MIN_QM if qm else MIN_FLUEGEL) * seiten * (1.4 if rahmen else 1) * (1.25 if oben else 1) / 60))
    unten, oben_, = beispiel_stunden(std, "glas")
    return std, unten, oben_


CSS = """
/* Preis inkl. MwSt. (PAngV) */
.brutto{display:block;font-weight:800}
:root{--glas:#eef4f7;--weiss:#fff;--tinte:#13232b;--leise:#526670;--linie:#cfdde4;--blau:#276d8b;--blau-hell:#dcecf4;--teal:#00C5C4;--nacht:#10202a}
body{background:var(--glas);color:var(--tinte)}
a{color:var(--blau)}
.huelle{max-width:1120px;margin:0 auto;padding:0 22px}
.einstieg{padding:34px 0 30px}
.marke{font-size:11.5px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--blau)}
h1{font-size:clamp(30px,5vw,54px);line-height:1.06;letter-spacing:-.025em;margin-top:14px;max-width:880px}
h1 span{display:block;color:var(--leise);font-weight:500}
.unter{margin-top:16px;font-size:18px;color:#2f434d;max-width:690px}
.knoepfe{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}
.knopf{display:inline-flex;align-items:center;padding:13px 22px;border-radius:999px;font-weight:600;font-size:15px;text-decoration:none;border:1.5px solid var(--tinte);color:var(--tinte)}
.knopf-haupt{background:var(--tinte);color:#fff}
.knopf:hover{background:var(--tinte);color:#fff}
.eck{display:flex;flex-wrap:wrap;gap:8px 26px;margin-top:26px;font-size:14px;color:var(--leise)}
.eck b{color:var(--tinte);font-family:'Plus Jakarta Sans',sans-serif;font-size:16px}
/* Fensterfront */
.front{padding:10px 0 70px}
.front-raster{display:grid;grid-template-columns:260px minmax(0,1fr) 270px;background:var(--weiss);border:1px solid var(--linie);border-radius:18px;overflow:hidden}
.steuer{padding:22px;border-right:1px solid var(--linie);display:grid;gap:14px;align-content:start}
.steuer h2{font-size:18px;line-height:1.3}
.feld label{display:flex;justify-content:space-between;gap:10px;font-size:13.5px;color:var(--leise);margin-bottom:6px}
.feld output{color:var(--tinte);font-weight:600;font-variant-numeric:tabular-nums}
.feld input[type=range]{width:100%;accent-color:var(--blau)}
.feld select{width:100%;border:1.5px solid var(--linie);border-radius:10px;padding:9px 11px;font:inherit;font-size:14.5px;background:#fff;color:var(--tinte)}
.haken{display:flex;gap:9px;align-items:center;font-size:14.5px;cursor:pointer}
.haken input{width:18px;height:18px;accent-color:var(--blau)}
.bild{padding:18px;background:linear-gradient(180deg,#f7fbfd,#e8f1f6);display:flex;align-items:center;justify-content:center}
.bild svg{width:100%;max-width:460px;height:auto}
.aus{padding:22px;border-left:1px solid var(--linie);display:grid;gap:12px;align-content:start}
.gross{background:var(--blau-hell);border-radius:14px;padding:16px 18px}
.gross span{display:block;font-size:12.5px;color:var(--leise)}
.gross b{font-family:'Plus Jakarta Sans',sans-serif;font-size:30px;line-height:1.1;font-variant-numeric:tabular-nums}
.gross small{display:block;font-size:13px;color:var(--leise)}
.aus p{font-size:12.5px;color:var(--leise)}
/* Abschnitte */
.abschnitt{padding:70px 0;border-top:1px solid var(--linie)}
.abschnitt.weiss{background:var(--weiss)}
h2{font-size:clamp(25px,3.2vw,36px);line-height:1.15;letter-spacing:-.02em;max-width:780px}
h3{font-size:18px;line-height:1.3}
.zwei{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:44px;margin-top:26px;align-items:start}
.zwei p + p{margin-top:12px}
.zwei p{color:#2f434d}
.lagen{list-style:none;display:grid;gap:10px}
.lagen li{background:var(--glas);border:1px solid var(--linie);border-radius:14px;padding:14px 16px}
.abschnitt:not(.weiss) .lagen li{background:var(--weiss)}
.umfang{grid-template-columns:repeat(2,minmax(0,1fr));margin-top:22px}
@media (max-width:760px){.umfang{grid-template-columns:1fr}}
.lagen b{display:block;font-family:'Plus Jakarta Sans',sans-serif}
.lagen span{font-size:14.5px;color:var(--leise)}
.weg{display:flex;gap:12px;align-items:center;margin-top:18px;font-size:14px;color:var(--leise)}
.weg b{font-family:'Plus Jakarta Sans',sans-serif;font-size:26px;color:var(--blau)}
.beispiel{margin-top:30px;background:var(--nacht);color:#e7f1f5;border-radius:18px;padding:24px 26px;display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px 22px;align-items:center}
.beispiel b{font-family:'Plus Jakarta Sans',sans-serif;font-size:34px;color:#fff}
.beispiel span{display:block;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:#8fb9cc}
.beispiel p{color:#c6d8e0}
.beispiel .rechenhinweis{font-size:13.5px;margin-top:8px}
.beispiel b{font-size:clamp(19px,4.6vw,26px);line-height:1.3}
.cc-vn{margin-top:26px}
.cc-vn p{color:var(--leise);margin:6px 0 12px;max-width:760px}
.cc-vn-bilder{display:grid;grid-template-columns:1fr 1fr;gap:10px;max-width:640px}
.cc-vn figure{position:relative;border-radius:14px;overflow:hidden;aspect-ratio:3/4}
.cc-vn img{width:100%;height:100%;object-fit:cover}
.cc-vn figcaption{position:absolute;left:10px;top:10px;background:rgba(16,32,42,.8);color:#fff;font-size:12px;padding:3px 9px;border-radius:999px}
.fragen{margin-top:24px;max-width:840px}
.fragen details{border-top:1px solid var(--linie);padding:16px 0}
.fragen details:last-child{border-bottom:1px solid var(--linie)}
.fragen summary{cursor:pointer;font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;font-size:17px;list-style:none;display:flex;justify-content:space-between;gap:20px}
.fragen summary::-webkit-details-marker{display:none}
.fragen summary::after{content:"+";color:var(--blau);font-size:22px;line-height:1}
.fragen details[open] summary::after{content:"–"}
.fragen p{margin-top:8px;color:var(--leise);max-width:740px}
.gebiet{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:30px;margin-top:24px;align-items:start}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips span{background:var(--weiss);border:1px solid var(--linie);border-radius:999px;padding:5px 12px;font-size:13.5px}
.abschnitt.weiss .chips span{background:var(--glas)}
.klein{font-size:14px;color:var(--leise);margin-top:14px}
.cc-map{border-radius:16px;overflow:hidden;border:1px solid var(--linie)}
.mehr{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.mehr a{font-size:13.5px;text-decoration:none;border:1px solid var(--linie);border-radius:999px;padding:6px 12px;color:var(--tinte);background:var(--weiss)}
.mehr a:hover{border-color:var(--blau)}
.cc-kontakt{background:var(--nacht);color:#fff;border-radius:22px;padding:34px;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:28px;align-items:center}
.cc-kontakt p{color:#b8ccd4;margin:8px 0 18px}
.cc-kontakt ul{list-style:none;display:grid;gap:8px;font-size:15px;color:#c6d8e0}
.cc-kontakt a{color:#fff}
.cc-knopf{display:inline-flex;padding:13px 22px;border-radius:999px;background:var(--teal);color:#052b2a!important;font-weight:700;text-decoration:none}
@media (max-width:1000px){.front-raster{grid-template-columns:1fr 1fr}.bild{grid-column:1/-1;order:-1;border-bottom:1px solid var(--linie)}}
@media (max-width:760px){.front-raster,.zwei,.gebiet,.cc-kontakt,.beispiel{grid-template-columns:1fr}.steuer{border-right:0;border-bottom:1px solid var(--linie)}.aus{border-left:0}.cc-kontakt{padding:26px}}
"""

SKRIPT = r"""
(function () {
  var f = document.getElementById('gform'), svg = document.getElementById('g-front');
  if (!f) return;
  var NS = 'http://www.w3.org/2000/svg', SATZ = 45, MIN = 150;
  function el(n, a) { var x = document.createElementNS(NS, n); for (var k in a) x.setAttribute(k, a[k]); svg.appendChild(x); return x; }
  function rechne() {
    var qm = f.elements.einheit.value === 'qm', r = f.elements.fluegel;
    if (qm !== (r.max === '400')) { r.max = qm ? '400' : '120'; r.value = qm ? Math.min(400, Math.round(+r.value * 1.5)) : Math.max(1, Math.round(+r.value / 1.5)); }
    var menge = +r.value, seiten = +f.elements.seiten.value, rahmen = f.elements.rahmen.checked, oben = f.elements.hoehe.value === 'oben';
    var fl = qm ? Math.max(1, Math.ceil(menge / 1.5)) : menge;
    document.getElementById('o-fluegel').textContent = menge;
    document.getElementById('l-menge').textContent = qm ? 'Glasfläche in m² ' : 'Fensterflügel ';
    var g = qm ? 15 : 10, eff = Math.min(menge, g) + Math.max(0, menge - g) / 2;
    var std = Math.max(1, Math.floor((1 + eff * (qm ? 8 : 12) * seiten * (rahmen ? 1.4 : 1) * (oben ? 1.25 : 1) / 60) * 4 + 0.5) / 4);
    var roh = std * SATZ, u = Math.floor(roh * 0.9 / 10 + 0.5) * 10, o = Math.floor(roh * 1.15 / 10 + 0.5) * 10, nur = o < MIN;
    document.getElementById('g-preis').textContent = nur ? '150 € (Mindestauftrag)' : Math.max(MIN, u).toLocaleString('de-DE') + '–' + o.toLocaleString('de-DE') + ' €';
    var br = function (x) { return Math.round(x * 119 / 100).toLocaleString('de-DE'); };
    document.getElementById('g-brutto').textContent = nur ? '178,50 €' : br(Math.max(MIN, u)) + '–' + br(o) + ' €';
    document.getElementById('g-zeit').textContent = 'rund ' + std.toLocaleString('de-DE') + (std === 1 ? ' Stunde' : ' Stunden') + ' zu 45 € netto (53,55 € inkl. MwSt.)';
    // Fassade zeichnen: bis zu 48 Flügel sichtbar, Rest als Zahl
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var zeigen = Math.min(fl, 48), spalten = Math.min(8, Math.max(3, Math.ceil(Math.sqrt(zeigen * 1.6)))), reihen = Math.ceil(zeigen / spalten);
    var W = 440, H = 320, rand = 26, gw = (W - 2 * rand) / spalten, gh = Math.min(70, (H - 2 * rand - 30) / Math.max(1, reihen));
    el('rect', {x: 6, y: 6, width: W - 12, height: 30 + reihen * gh + 2 * rand - 10, rx: 14, fill: '#fff', stroke: '#cfdde4'});
    for (var i = 0; i < zeigen; i++) {
      var c = i % spalten, r = Math.floor(i / spalten), x = rand + c * gw + 4, y = rand + r * gh + 4;
      el('rect', {x: x, y: y, width: gw - 8, height: gh - 8, rx: 4, fill: oben && r < reihen / 2 ? '#cfe6f1' : '#dcecf4', stroke: '#2f7fa3', 'stroke-width': rahmen ? 2.4 : 1});
      el('line', {x1: x + 6, y1: y + gh - 16, x2: x + Math.min(22, gw / 3), y2: y + 6, stroke: '#ffffff', 'stroke-width': 3, 'stroke-linecap': 'round', opacity: .9});
    }
    var unten = rand + reihen * gh + 18;
    var t = document.createElementNS(NS, 'text'); t.setAttribute('x', W / 2); t.setAttribute('y', unten); t.setAttribute('text-anchor', 'middle');
    t.setAttribute('font-size', 13); t.setAttribute('fill', '#526670'); t.setAttribute('font-family', 'Inter, sans-serif');
    t.textContent = (qm ? menge + ' m² Glas · ' : fl + ' Flügel · ') + (seiten === 2 ? 'innen und außen' : 'nur außen') + (rahmen ? ' · mit Rahmen' : '') + (fl > 48 ? ' · Bild zeigt 48 Flügel' : '');
    svg.appendChild(t);
    svg.setAttribute('viewBox', '0 0 ' + W + ' ' + (unten + 16));
  }
  f.addEventListener('input', rechne); f.addEventListener('change', rechne); rechne();
})();
"""


UMFANG = [
    ("Glasflächen", "Fenster, Schaufenster, Glastüren, Trennwände und Vordächer, innen und außen"),
    ("Rahmen und Bänke", "auf Wunsch mit, gerade an Straßen mit viel Verkehr sinnvoll"),
    ("Erreichbarkeit", "vom Boden, mit Teleskopstange oder Leiter; gemietete Hebebühne nur nach Absprache"),
    ("Rhythmus", "einmalig, im festen Turnus oder zusammen mit der Unterhaltsreinigung"),
]

def render(ort):
    i, o, l = INHALT[ort], ORTE[ort], LEISTUNGEN[LK]
    b = i["beispiel"]
    std, unten, oben_p = glas_preis(b["fluegel"], b.get("seiten", 2), b.get("rahmen", False), b.get("oben", False))
    std_txt = zahl(std, 2).rstrip("0").rstrip(",")
    nur_min = unten == oben_p
    preis_txt = "150 € (Mindestauftrag)" if nur_min else spanne_txt(unten, oben_p) + " netto"
    om = i["ortsmodul"]
    paar_index = ORT_REIHENFOLGE.index(ort) % 2
    vn = vorher_nachher(LK, 2).split("\n")
    vn_html = vn[paar_index] if len(vn) > paar_index else ""
    d = km_buero(ort)
    weg = ("Heimatstandort, Büro in Köln-Rath/Heumar" if ort == "koeln"
           else f"Luftlinie von unserem Büro in Köln-Rath/Heumar")
    teile = [
        kopf(LK, ort, i["titel"], i["meta"], CSS, i["fragen"], bild=None,
             extra_schema={"offers": {"@type": "Offer", "priceSpecification": {"@type": "UnitPriceSpecification", "price": STUNDE["glas"],
                                                                              "priceCurrency": "EUR", "unitCode": "HUR", "valueAddedTaxIncluded": False}}}),
        nav("#13232b"),
        '<main id="main">',
        f'<section class="einstieg"><div class="huelle"><p class="marke">Glasreinigung · {e(o["name"])} · Fenster, Schaufenster, Glasfronten</p>'
        f'<h1>{i["h1"]}</h1><p class="unter">{e(i["einstieg"])}</p>'
        '<div class="knoepfe"><a class="knopf knopf-haupt" href="#front">Zeit und Preis für Ihre Fenster</a>'
        '<a class="knopf" href="tel:+4922195490625">0221 95490625</a></div>'
        f'<p class="eck"><span><b>45 €</b> netto, <b>53,55 €</b> inkl. MwSt. pro Stunde, Anfahrt inklusive</span><span>Mindestauftrag <b>150 €</b> netto, <b>178,50 €</b> inkl. MwSt.</span><span><b>auch einmalig</b> ohne Vertrag</span>'
        f'<span><b>{"0" if ort == "koeln" else d} km</b> {"bis zu uns" if ort != "koeln" else "Heimatstandort"}</span></p></div></section>',
        # Fensterfront
        f'<section class="front" id="front" aria-labelledby="front-titel"><div class="huelle"><div class="front-raster">'
        f'<form class="steuer" id="gform" onsubmit="return false" aria-label="Angaben zu den Fenstern"><h2 id="front-titel">Ihre Fensterfront {e(o["in"])}</h2>'
        '<div class="feld"><label for="g-einheit">Zählen nach</label><select id="g-einheit" name="einheit"><option value="fluegel" selected>Fensterflügel</option><option value="qm">Glasfläche in m²</option></select></div>'
        f'<div class="feld"><label for="g-fluegel"><span id="l-menge">Fensterflügel </span><output id="o-fluegel">{b["fluegel"]}</output></label><input id="g-fluegel" name="fluegel" type="range" min="1" max="120" value="{b["fluegel"]}"></div>'
        f'<div class="feld"><label for="g-seiten">Seiten</label><select id="g-seiten" name="seiten"><option value="2"{" selected" if b.get("seiten", 2) == 2 else ""}>innen und außen</option><option value="1"{" selected" if b.get("seiten", 2) == 1 else ""}>nur außen</option></select></div>'
        f'<div class="feld"><label for="g-hoehe">Lage</label><select id="g-hoehe" name="hoehe"><option value="unten"{"" if b.get("oben") else " selected"}>Erdgeschoss, mit Stange erreichbar</option><option value="oben"{" selected" if b.get("oben") else ""}>Obergeschosse</option></select></div>'
        f'<label class="haken"><input type="checkbox" name="rahmen"{" checked" if b.get("rahmen") else ""}> Rahmen und Fensterbänke mit</label></form>'
        '<div class="bild"><svg id="g-front" viewBox="0 0 440 320" role="img" aria-label="Skizze der Fensterfront"></svg></div>'
        f'<div class="aus" aria-live="polite"><div class="gross" data-brutto><span>geschätzt, netto</span><b id="g-preis">{preis_txt.replace(" netto", "")}</b><span>geschätzt, inkl. MwSt.</span><b id="g-brutto">{inkl(unten, oben_p)}</b><small id="g-zeit">rund {std_txt} {"Stunde" if std == 1 else "Stunden"} zu 45 € netto</small></div>'
        '<p>Gerechnet mit einer Stunde Grundaufwand je Termin für Aufbau, Wasser und Abdecken, dazu rund 12 Minuten je Flügel und Seite, ab dem elften Flügel die Hälfte. Bei Glasflächen sind es 8 Minuten je m² und Seite, ab dem 16. m² die Hälfte. Jede einzeln geputzte Scheibe zählt als Flügel. Rahmen und Obergeschosse brauchen länger. Sehr große Scheiben oder eine gemietete Hebebühne kalkulieren wir gesondert. ' + e(RECHEN_HINWEIS) + '</p>'
        f'<a class="knopf knopf-haupt" href="../?quelle=glas-{ort}#kontakt">Angebot anfragen</a></div></div></div></section>',
        # Ort
        f'<section class="abschnitt weiss"><div class="huelle"><h2>{e(i["lokal_titel"])}</h2><div class="zwei"><div>'
        + "".join(f"<p>{e(x)}</p>" for x in i["lokal"])
        + f'<p class="weg"><b>{"Köln" if ort == "koeln" else str(d) + " km"}</b><span>{e(weg)}</span></p></div>'
        f'<ul class="lagen" aria-label="{e(om["titel"])}">'
        + "".join(f"<li><b>{e(n)}</b><span>{e(t)}</span></li>" for n, t in om["lagen"])
        + "</ul></div>"
        f'<div class="beispiel"><div><span>Rechenbeispiel</span><b>{preis_txt if " netto" in preis_txt else preis_txt.replace(" €", " € netto")}</b><b class="brutto">{inkl(unten, oben_p)} inkl. MwSt.</b></div><div><p>{e(b["text"])} Das sind rund {std_txt} {"Stunde" if std == 1 else "Stunden"} zu 45 € netto'
        + (f", also der Mindestauftrag von 150 €." if nur_min else f", zusammen {spanne_txt(unten, oben_p)} netto.") + f'</p><p class="rechenhinweis">{e(RECHEN_HINWEIS)}</p></div></div></div></section>',
        # Vorher/Nachher + Fragen
        f'<section class="abschnitt weiss"><div class="huelle"><h2>{e(i["fragen_titel"])}</h2><div class="fragen">{fragen_html(i["fragen"])}</div>'
        + (f'<h3 style="margin-top:44px">Aus unseren Einsätzen</h3>{vn_html}' if vn_html else "")
        + "</div></section>",
        # Gebiet
        f'<section class="abschnitt weiss"><div class="huelle"><h2>Glasreinigung in ganz {e(o["name"])}</h2><div class="gebiet"><div><div class="chips">'
        + gebiet_chips(ort, i["stadtteile"])
        + f'</div><p class="klein">{nachbar_links(LK, ort)}</p><div class="mehr">{weitere_leistungen(LK, ort)}</div></div>{karte(ort)}</div></div></section>',
        f'<section class="abschnitt"><div class="huelle">{kontakt(LK, ort, i["kontakt_titel"])}</div></section>',
        "</main>",
        fuss(eigenes_skript=SKRIPT),
    ]
    return "\n".join(teile)
