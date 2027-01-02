"""Grundreinigung je Ort (Umbau 01.12.2026). Design: Stein/Sand, Signatur = Belagskarte.
Rechenmodell wie standorte/rechner.js (grund): Std = Viertel(m² / Leistung je Belag × Faktor Verschmutzung), mindestens 1 Std.;
Leistung PVC/Linoleum 12, Fliesen 14, Naturstein 9, Teppich 18 m² je Std. (03.12.2026, vorher 25/30/20/35); normal ×1, stark ×1,4.
Preis 38 € netto/Std. als Spanne (×0,9 bis ×1,15, auf 10 € gerundet), mindestens 150 € je Auftrag (beispiel_stunden). Neue Einpflege mit Schutzfilm ist nicht enthalten.
Texte: inhalte/grundreinigung.py.
"""
from seiten.gemeinsam import (gebiet_chips, inkl, ORTE, LEISTUNGEN, ORT_REIHENFOLGE, e, eur, zahl, kopf, nav, fragen_html, kontakt, karte,
                              nachbar_links, weitere_leistungen, vorher_nachher, fuss, km_buero, STUNDE, MINDEST_AUFTRAG,
                              beispiel_stunden, pruefe_inhalt, spanne_txt, RECHEN_HINWEIS)
from inhalte.grundreinigung import INHALT

LK = "grundreinigung"
pruefe_inhalt(LK, INHALT)

# Schlüssel: (Leistung m²/Std., Name, Verfahren in Worten)
BELAG = {
    "pvc": (12, "PVC und Linoleum", "Alte Pflegefilme werden angelöst, die Einscheibenmaschine schrubbt die Fläche, der Nasssauger nimmt das Schmutzwasser auf. Ecken und Kanten folgen von Hand."),
    "fliesen": (14, "Fliesen", "Die Einscheibenmaschine reinigt die Fläche, Fugen, Ecken und Sockel arbeiten wir von Hand nach, das Schmutzwasser nimmt der Nasssauger auf."),
    "stein": (9, "Naturstein", "Wir nehmen ein Mittel, das zum Stein passt, und gehen maschinell und von Hand vor. Das braucht mehr Zeit je Quadratmeter, deshalb ist der Ansatz niedriger."),
    "teppich": (18, "Teppich", "Sprühextraktion: Reinigungsflüssigkeit wird in den Teppich gesprüht und samt Schmutz wieder abgesaugt. Der Boden braucht danach Zeit zum Trocknen."),
}
ZUSTAND = {"normal": 1, "stark": 1.4}


def grund_std(flaeche, belag, zustand):
    """Viertelstunden-Rundung wie rechner.js (Math.round auf positive Werte)."""
    h = flaeche / BELAG[belag][0] * ZUSTAND[zustand]
    return max(1, int(h * 4 + 0.5) / 4)


CSS = """
/* Preis inkl. MwSt. (PAngV) */
.brutto{display:block;font-weight:800}
:root{--sand:#efe7d8;--sand2:#e3d8c3;--papier:#faf6ee;--stein:#2b2723;--leise:#625848;--linie:#cfc2a8;--braun:#7a5f2e;--tief:#3a342d}
body{background:var(--sand);color:var(--stein)}
a{color:#6b4f1c}
.huelle{max-width:1120px;margin:0 auto;padding:0 22px}
.hero{padding:26px 0 54px}
.hero-raster{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,.8fr);gap:46px;align-items:end}
.marke{font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--braun)}
h1{font-size:clamp(30px,4.8vw,52px);line-height:1.08;letter-spacing:-.02em;margin-top:14px}
h1 span{display:block;color:var(--leise);font-weight:500;margin-top:8px;font-size:.62em;line-height:1.25;letter-spacing:0}
.unter{margin-top:18px;font-size:18px;max-width:640px;color:#3d362d}
.knoepfe{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.knopf{display:inline-flex;align-items:center;min-height:46px;padding:12px 22px;border-radius:6px;font-weight:600;font-size:15px;text-decoration:none;border:2px solid var(--stein);color:var(--stein)}
.knopf-haupt{background:var(--stein);color:var(--sand)}
.knopf:hover{background:var(--tief);color:#fff}
.kenn{background:var(--papier);border:1px solid var(--linie);border-top:6px solid var(--braun);padding:6px 22px}
.kenn dl{display:grid}
.kenn div{padding:14px 0;border-bottom:1px solid var(--linie)}
.kenn div:last-child{border-bottom:0}
.kenn dt{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--leise)}
.kenn dd{font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;font-size:20px;margin-top:2px}
/* Böden vor Ort */
.boeden{background:var(--papier);padding:68px 0;border-top:1px solid var(--linie);border-bottom:1px solid var(--linie)}
h2{font-size:clamp(25px,3.1vw,35px);line-height:1.15;letter-spacing:-.015em;max-width:760px}
h3{font-size:18px;line-height:1.3}
.boeden-raster{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;margin-top:28px;align-items:start}
.text p{color:#3d362d}
.text p + p{margin-top:14px}
.belaege{list-style:none;display:grid;gap:12px}
.belaege li{display:grid;grid-template-columns:64px minmax(0,1fr);gap:16px;align-items:start;background:var(--sand);border:1px solid var(--linie);padding:14px}
.belaege b{display:block;font-family:'Plus Jakarta Sans',sans-serif}
.belaege span.t{display:block;font-size:14.5px;color:var(--leise)}
.sw{display:block;width:64px;height:64px;border:1px solid #8c7f68}
.sw-pvc{background:#d3c9b6 repeating-linear-gradient(90deg,transparent 0 10px,rgba(70,58,40,.16) 10px 11px)}
.sw-fliesen{background-color:#ddd6c9;background-image:linear-gradient(#8f8677 2px,transparent 2px),linear-gradient(90deg,#8f8677 2px,transparent 2px);background-size:21px 21px}
.sw-stein{background-color:#cbc2b3;background-image:radial-gradient(#9a9080 1.4px,transparent 1.8px),radial-gradient(#ece5d8 1.1px,transparent 1.6px);background-size:9px 9px,14px 14px}
.sw-teppich{background-color:#a99f90;background-image:radial-gradient(#7d7364 1px,transparent 1.4px);background-size:5px 5px}
/* Belagskarte */
.karte-bereich{padding:70px 0}
.karte-raster{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:30px;margin-top:26px;align-items:start}
.eingabe{display:grid;gap:22px}
fieldset{border:0;min-width:0}
legend{font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--leise);margin-bottom:10px;font-weight:600}
.optionen{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.opt{position:relative;display:block}
.opt input{position:absolute;opacity:0;inset:0;width:100%;height:100%;margin:0;cursor:pointer}
.opt .in{display:grid;gap:8px;justify-items:start;padding:12px;background:var(--papier);border:2px solid var(--linie);min-height:44px;height:100%;font-size:14.5px;font-weight:600}
.opt .in .sw{width:100%;height:44px}
.opt input:checked + .in{border-color:var(--stein);background:#fff;box-shadow:inset 0 -5px 0 var(--braun)}
.opt input:focus-visible + .in{outline:3px solid #00C5C4;outline-offset:2px}
.zeile{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:22px;align-items:start}
.zeile label.k{display:block;font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--leise);margin-bottom:10px;font-weight:600}
.zahl{width:100%;min-height:48px;border:2px solid var(--linie);background:var(--papier);padding:10px 12px;font:inherit;font-size:18px;color:var(--stein)}
.zahl:focus-visible{outline:3px solid #00C5C4;outline-offset:2px}
.zustaende{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.zustaende .opt .in{min-height:48px;align-content:center;justify-items:center;text-align:center}
.ergebnis{background:var(--stein);color:#efe7d8;padding:26px;display:grid;gap:14px}
.ergebnis .l{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#cdbf9f}
.ergebnis .gross{font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;font-size:clamp(21px,2.6vw,28px);line-height:1.2;font-variant-numeric:tabular-nums;color:#fff}
.ergebnis .mitte{font-size:17px;font-variant-numeric:tabular-nums}
.ergebnis .verfahren{border-top:1px solid #5a5146;padding-top:14px;font-size:15px;color:#e3d9c4}
.ergebnis .klein{font-size:13px;color:#cdbf9f}
.ergebnis a{color:#fff}
/* Beispiel */
.beispiel{background:var(--tief);color:#efe7d8;padding:46px 0}
.beispiel .huelle{display:grid;grid-template-columns:auto minmax(0,1fr);gap:10px 40px;align-items:center}
.beispiel .l{display:block;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#cdbf9f}
.beispiel .rechenhinweis{font-size:13.5px;color:#cdbf9f;margin-top:8px}
.beispiel b{font-family:'Plus Jakarta Sans',sans-serif;font-size:clamp(20px,4vw,30px);line-height:1.3;color:#fff;font-variant-numeric:tabular-nums}
.beispiel p{max-width:720px}
.weg{margin-top:18px;font-size:14px;color:var(--leise)}
.weg b{font-family:'Plus Jakarta Sans',sans-serif;font-size:20px;color:var(--stein)}
/* Einsätze */
.einsaetze{padding:70px 0 20px}
.cc-vn{margin-top:26px}
.cc-vn p{color:var(--leise);margin:6px 0 12px;max-width:760px}
.cc-vn-bilder{display:flex;flex-wrap:wrap;gap:10px}
.cc-vn figure{position:relative;width:min(100%,250px);aspect-ratio:3/4;overflow:hidden;border:1px solid var(--linie)}
.cc-vn img{width:100%;height:100%;object-fit:cover}
.cc-vn figcaption{position:absolute;left:0;top:10px;background:var(--stein);color:var(--sand);font-size:12px;padding:3px 10px}
.vn-reihe{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:34px}
/* Fragen */
.fragen-bereich{padding:60px 0 70px}
.fragen-raster{display:grid;grid-template-columns:minmax(0,.7fr) minmax(0,1.3fr);gap:44px;align-items:start}
.fragen-raster h2{position:sticky;top:20px}
.fragen details{border-top:2px solid var(--stein);padding:16px 0}
.fragen details:last-child{border-bottom:2px solid var(--stein)}
.fragen summary{cursor:pointer;font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;font-size:17px;list-style:none;display:flex;justify-content:space-between;gap:20px;min-height:40px;align-items:center}
.fragen summary::-webkit-details-marker{display:none}
.fragen summary::after{content:"+";font-size:24px;line-height:1;color:var(--braun)}
.fragen details[open] summary::after{content:"–"}
.fragen p{margin-top:8px;color:#3d362d}
/* Gebiet */
.gebiet{background:var(--sand2);padding:60px 0;border-top:1px solid var(--linie)}
.gebiet-raster{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:30px;margin-top:22px;align-items:start}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips span{background:var(--papier);border:1px solid var(--linie);padding:5px 12px;font-size:13.5px}
.klein{font-size:14px;color:var(--leise);margin-top:14px}
.mehr{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.mehr a{display:inline-flex;align-items:center;min-height:40px;font-size:13.5px;text-decoration:none;border:1px solid var(--linie);padding:6px 12px;color:var(--stein);background:var(--papier)}
.mehr a:hover{border-color:var(--stein)}
.cc-map{border:1px solid var(--linie)}
.abschluss{padding:56px 0 64px}
.cc-kontakt{background:var(--stein);color:#fff;padding:34px;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:28px;align-items:center}
.cc-kontakt p{color:#d8ccb4;margin:8px 0 18px}
.cc-kontakt ul{list-style:none;display:grid;gap:8px;font-size:15px;color:#e3d9c4}
.cc-kontakt a{color:#fff}
.cc-knopf{display:inline-flex;align-items:center;min-height:46px;padding:12px 22px;background:var(--sand2);color:#2b2723!important;font-weight:700;text-decoration:none;border-radius:6px}
@media (max-width:900px){.optionen{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:820px){.hero-raster,.boeden-raster,.karte-raster,.fragen-raster,.gebiet-raster,.cc-kontakt,.beispiel .huelle,.vn-reihe{grid-template-columns:1fr}.fragen-raster h2{position:static}.cc-kontakt{padding:26px}.hero-raster{gap:28px}}
@media (max-width:460px){.zeile{grid-template-columns:1fr}.ergebnis .gross{font-size:22px}}
"""

SKRIPT = r"""
(function () {
  var f = document.getElementById('bform');
  if (!f) return;
  var B = {pvc: [12, 'PVC und Linoleum'], fliesen: [14, 'Fliesen'], stein: [9, 'Naturstein'], teppich: [18, 'Teppich']};
  var V = __VERFAHREN__;
  var Z = {normal: 1, stark: 1.4}, SATZ = 38, MIN = 150;
  var fmt = function (n) { return n.toLocaleString('de-DE', {maximumFractionDigits: 2}); };
  function rechne() {
    var fl = parseFloat(f.elements.flaeche.value);
    if (!(fl >= 10)) fl = 10;
    if (fl > 5000) fl = 5000;
    var belag = f.elements.belag.value, zu = f.elements.zustand.value;
    var h = Math.max(1, Math.floor(fl / B[belag][0] * Z[zu] * 4 + 0.5) / 4);
    var kosten = h * SATZ, u = Math.floor(kosten * 0.9 / 10 + 0.5) * 10, o = Math.floor(kosten * 1.15 / 10 + 0.5) * 10;
    document.getElementById('b-zeit').textContent = 'rund ' + fmt(h) + ' Stunden';
    document.getElementById('b-preis').textContent = o < MIN ? MIN.toLocaleString('de-DE') + ' € netto (Mindestauftrag)' : 'ca. ' + Math.max(MIN, u).toLocaleString('de-DE') + '–' + o.toLocaleString('de-DE') + ' € netto';
    document.getElementById('b-hinweis').textContent = o < MIN ? 'Mindestauftrag, weil ' + fmt(h) + ' Stunden zu 38 € netto (45,22 € inkl. MwSt.) darunter liegen.' : fmt(fl) + ' m² ' + B[belag][1] + ', ' + zu + ' verschmutzt, zu 38 € netto (45,22 € inkl. MwSt.) je Stunde.';
    var br = function (x) { return Math.round(x * 119 / 100).toLocaleString('de-DE'); };
    document.getElementById('b-brutto').textContent = (o < MIN ? '178,50 €' : 'ca. ' + br(Math.max(MIN, u)) + '–' + br(o) + ' €') + ' inkl. MwSt.';
    document.getElementById('b-verfahren').textContent = V[belag];
  }
  f.addEventListener('input', rechne); f.addEventListener('change', rechne); rechne();
})();
"""


def render(ort):
    i, o, l = INHALT[ort], ORTE[ort], LEISTUNGEN[LK]
    b = i["beispiel"]
    std = grund_std(b["flaeche"], b["belag"], b["zustand"])
    assert int(std * 4) % 2 == 0, f"{ort}: Beispiel auf halbe Stunden ausrichten (aktuell {std} Std.), sonst weichen Rundungen in Python und JS ab"
    unten, oben = beispiel_stunden(std, "grund")
    mindest = oben <= MINDEST_AUFTRAG and unten == oben
    std_txt = zahl(std, 2).rstrip("0").rstrip(",")
    d = km_buero(ort)
    verfahren = {k: v[2] for k, v in BELAG.items()}
    import json
    skript = SKRIPT.replace("__VERFAHREN__", json.dumps(verfahren, ensure_ascii=False))
    om = i["ortsmodul"]
    vn = vorher_nachher(LK, 6).split("\n")
    s = ORT_REIHENFOLGE.index(ort) % len(vn)
    vn_html = "".join(vn[(s + k) % len(vn)] for k in range(2)) if len(vn) > 1 else "".join(vn)
    weg = "Heimatstandort Rath/Heumar" if ort == "koeln" else f"{d} km Luftlinie ab Rath/Heumar"

    def optionen(name, werte, aktiv):
        out = []
        for key, label, sw in werte:
            chk = " checked" if key == aktiv else ""
            bild = f'<span class="sw sw-{sw}" aria-hidden="true"></span>' if sw else ""
            out.append(f'<label class="opt"><input type="radio" name="{name}" value="{key}"{chk}><span class="in">{bild}{e(label)}</span></label>')
        return "".join(out)

    belag_opts = optionen("belag", [(k, v[1], k) for k, v in BELAG.items()], b["belag"])
    zust_opts = optionen("zustand", [("normal", "normal", None), ("stark", "stark", None)], b["zustand"])
    kosten_txt = (f"{MINDEST_AUFTRAG} € netto (Mindestauftrag)" if mindest else f"ca. {spanne_txt(unten, oben)} netto")
    hinweis0 = (f"Mindestauftrag, weil {std_txt} Stunden zu 38 € netto darunter liegen." if mindest
                else f"{zahl(b['flaeche'])} m² {BELAG[b['belag']][1]}, {b['zustand']} verschmutzt, zu 38 € netto je Stunde.")
    teile = [
        kopf(LK, ort, i["titel"], i["meta"], CSS, i["fragen"], bild=None,
             extra_schema={"offers": {"@type": "Offer", "priceSpecification": {"@type": "UnitPriceSpecification", "price": STUNDE["grund"],
                                                                              "priceCurrency": "EUR", "unitCode": "HUR", "valueAddedTaxIncluded": False}}}),
        nav("#2b2723"),
        '<main id="main">',
        f'<section class="hero"><div class="huelle hero-raster"><div><p class="marke">Grundreinigung · {e(o["name"])}</p>'
        f'<h1>{i["h1"]}</h1><p class="unter">{e(i["einstieg"])}</p>'
        '<div class="knoepfe"><a class="knopf knopf-haupt" href="#belag">Belag wählen, Aufwand sehen</a>'
        '<a class="knopf" href="tel:+4922195490625">0221 95490625</a></div></div>'
        '<aside class="kenn" aria-label="Eckdaten"><dl>'
        '<div><dt>Stundensatz</dt><dd>38 € netto, Anfahrt inklusive</dd></div>'
        '<div><dt>Mindestauftrag</dt><dd>150 € netto</dd></div>'
        '<div><dt>Einpflege mit Schutzfilm</dt><dd>nicht im Preis</dd></div>'
        f'<div><dt>Weg zu Ihnen</dt><dd>{e(weg)}</dd></div></dl></aside></div></section>',
        # Böden im Bestand
        f'<section class="boeden"><div class="huelle"><h2>{e(i["lokal_titel"])}</h2><div class="boeden-raster"><div class="text">'
        + "".join(f"<p>{e(x)}</p>" for x in i["lokal"])
        + f'</div><ul class="belaege" aria-label="{e(om["titel"])}">'
        + "".join(f'<li><span class="sw sw-{k}" aria-hidden="true"></span><div><b>{e(n)}</b><span class="t">{e(t)}</span></div></li>' for n, k, t in om["boeden"])
        + "</ul></div></div></section>",
        # Belagskarte
        '<section class="karte-bereich" id="belag" aria-labelledby="bk-titel"><div class="huelle"><h2 id="bk-titel">Belagskarte</h2>'
        '<div class="karte-raster"><form class="eingabe" id="bform" onsubmit="return false" aria-label="Angaben zum Boden">'
        f'<fieldset><legend>Belag</legend><div class="optionen">{belag_opts}</div></fieldset>'
        f'<div class="zeile"><div><label class="k" for="b-flaeche">Fläche in m²</label><input class="zahl" id="b-flaeche" name="flaeche" type="number" min="10" max="5000" step="1" inputmode="numeric" value="{b["flaeche"]}"></div>'
        f'<fieldset><legend>Verschmutzung</legend><div class="zustaende">{zust_opts}</div></fieldset></div></form>'
        '<div class="ergebnis" aria-live="polite"><span class="l">Geschätzt</span>'
        f'<span class="gross" id="b-preis">{kosten_txt}</span><span class="gross brutto" id="b-brutto">{"" if mindest else "ca. "}{inkl(unten, oben)} inkl. MwSt.</span><span class="mitte" id="b-zeit">rund {std_txt} Stunden</span>'
        f'<span class="klein" id="b-hinweis">{e(hinweis0)}</span>'
        f'<p class="verfahren" id="b-verfahren">{e(BELAG[b["belag"]][2])}</p>'
        '<span class="klein">Eine neue Einpflege mit Schutzfilm ist nicht enthalten. '
        + e(RECHEN_HINWEIS) + '</span>'
        f'<a href="../?quelle=grund-{ort}#kontakt">Angebot anfragen</a></div></div></div></section>',
        # Rechenbeispiel
        f'<section class="beispiel"><div class="huelle"><div><span class="l">Rechenbeispiel</span><b>{kosten_txt.replace("ca. ", "")}</b><b class="brutto">{inkl(unten, oben)} inkl. MwSt.</b></div>'
        f'<div><p>{e(b["text"])} Das sind rund {std_txt} Stunden zu 38 € netto'
        + (", also der Mindestauftrag." if mindest else f", zusammen {spanne_txt(unten, oben)} netto.") + f'</p><p class="rechenhinweis">{e(RECHEN_HINWEIS)}</p></div></div></section>',
        # Einsätze
        f'<section class="einsaetze"><div class="huelle"><h2>Aus unseren Einsätzen</h2><div class="vn-reihe">{vn_html}</div></div></section>',
        # Fragen
        f'<section class="fragen-bereich"><div class="huelle fragen-raster"><h2>{e(i["fragen_titel"])}</h2><div class="fragen">{fragen_html(i["fragen"])}</div></div></section>',
        # Gebiet
        f'<section class="gebiet"><div class="huelle"><h2>Grundreinigung in ganz {e(o["name"])}</h2><div class="gebiet-raster"><div><div class="chips">'
        + gebiet_chips(ort, i["stadtteile"])
        + f'</div><p class="klein">{nachbar_links(LK, ort)}</p><div class="mehr">{weitere_leistungen(LK, ort)}</div></div>{karte(ort)}</div></div></section>',
        f'<section class="abschluss"><div class="huelle">{kontakt(LK, ort, i["kontakt_titel"])}</div></section>',
        "</main>",
        fuss(eigenes_skript=skript),
    ]
    return "\n".join(teile)
