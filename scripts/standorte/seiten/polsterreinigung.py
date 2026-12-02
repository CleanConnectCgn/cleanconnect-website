"""Polsterreinigung je Ort (Umbau 01.12.2026). Design: Samtgrün auf Elfenbein, Signatur = Stückliste als Zettel im Kopf.
Rechenmodell wie standorte/rechner.js (polster): Minuten = Stühle × 12 + Sofas/Bänke × 45, Arbeitszeit = max(1 Std., Minuten / 60),
Trocknung ca. 2–4 Std. Keine Preise, das Angebot richtet sich nach Stückzahl und Material.
Texte: inhalte/polsterreinigung.py.
"""
from seiten.gemeinsam import (ORTE, LEISTUNGEN, ORT_REIHENFOLGE, e, zahl, kopf, nav, fragen_html, kontakt, karte,
                              nachbar_links, weitere_leistungen, fuss, km_buero, pruefe_inhalt)
from seiten.gemeinsam import RECHEN_HINWEIS
from inhalte.polsterreinigung import INHALT

LK = "polsterreinigung"
pruefe_inhalt(LK, INHALT)

MIN_STUHL, MIN_SOFA = 12, 45

CSS = """
:root{--samt:#1d4a3a;--samt-tief:#102f25;--samt-hell:#2d6a54;--elfen:#f5f2e9;--papier:#fffdf7;--tinte:#14231d;--leise:#55645c;--linie:#d8d4c4;--messing:#7d5f22;--messing-hell:#d9bd7a;--teal:#00C5C4}
body{background:var(--elfen);color:var(--tinte)}
a{color:var(--samt)}
.huelle{max-width:1120px;margin:0 auto;padding:0 22px}
h2{font-size:clamp(25px,3.2vw,36px);line-height:1.14;letter-spacing:-.02em;max-width:720px}
h3{font-size:18px;line-height:1.3}
/* Kopf mit Zettel */
.kopf{padding:20px 0 64px}
.kopf-raster{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.95fr);gap:44px;align-items:center}
.marke{font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--messing)}
h1{font-size:clamp(30px,4.6vw,50px);line-height:1.08;letter-spacing:-.025em;margin-top:14px;color:var(--samt-tief)}
h1 span{display:block;font-weight:500;color:var(--leise);font-size:.5em;line-height:1.3;letter-spacing:-.01em;margin-top:14px}
.unter{margin-top:18px;font-size:18px;color:#34443c;max-width:560px}
.knoepfe{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.knopf{display:inline-flex;align-items:center;min-height:46px;padding:12px 22px;border-radius:999px;font-weight:600;font-size:15px;text-decoration:none;border:1.5px solid var(--samt);color:var(--samt)}
.knopf-haupt{background:var(--samt);color:#fff}
.knopf:hover{background:var(--samt-tief);color:#fff}
.samt{background:radial-gradient(120% 90% at 20% 0%,var(--samt-hell),var(--samt) 45%,var(--samt-tief));border-radius:22px;padding:26px;box-shadow:0 24px 50px -28px rgba(16,47,37,.7)}
.zettel{background:var(--papier);border-radius:10px;padding:22px 22px 20px;color:var(--tinte);position:relative}
.zettel::after{content:"";position:absolute;left:0;right:0;bottom:-8px;height:9px;background:radial-gradient(circle at 7px 0,var(--papier) 6px,transparent 7px) 0 0/14px 9px repeat-x}
.zettel h2{font-size:22px;letter-spacing:-.01em}
.zettel .kopfzeile{display:flex;justify-content:space-between;gap:10px;font-size:12.5px;color:var(--leise);border-bottom:2px solid var(--tinte);padding-bottom:10px;margin-top:6px}
.posten{list-style:none}
.posten li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 12px;align-items:center;padding:11px 0;border-bottom:1px dotted #9aa59e}
.posten label{font-weight:600;font-size:15px;grid-column:1}
.posten .min{font-size:12.5px;color:var(--leise);grid-column:1;grid-row:2}
.zaehler{grid-column:2;grid-row:1 / span 2;display:flex;align-items:center;gap:4px}
.zaehler button{width:44px;height:44px;border-radius:50%;border:1.5px solid var(--samt);background:#fff;color:var(--samt);font-size:22px;line-height:1;cursor:pointer;font-family:'Inter',sans-serif}
.zaehler button:hover{background:var(--samt);color:#fff}
.zaehler input{width:56px;height:44px;text-align:center;border:1.5px solid var(--linie);border-radius:8px;font:inherit;font-size:17px;font-weight:600;background:#fff;color:var(--tinte)}
.summe{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:16px}
.summe div{background:var(--elfen);border-radius:8px;padding:10px 14px}
.summe span{display:block;font-size:12px;color:var(--leise)}
.summe b{font-family:'Plus Jakarta Sans',sans-serif;font-size:23px;line-height:1.2;font-variant-numeric:tabular-nums}
.zettel .fussnote{margin-top:12px;font-size:12.5px;color:var(--leise)}
.fakten{display:flex;flex-wrap:wrap;gap:10px 26px;margin-top:28px;list-style:none;font-size:14px;color:var(--leise)}
.fakten b{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-size:18px;color:var(--samt-tief)}
/* Material */
.material{background:var(--papier);border-top:1px solid var(--linie);border-bottom:1px solid var(--linie);padding:34px 0}
.muster{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.muster div{display:grid;grid-template-columns:54px minmax(0,1fr);gap:14px;align-items:start}
.muster i{display:block;width:54px;height:54px;border-radius:50%;background:var(--samt)}
.muster .s1{background-image:repeating-linear-gradient(45deg,rgba(255,255,255,.18) 0 2px,transparent 2px 5px),repeating-linear-gradient(-45deg,rgba(255,255,255,.14) 0 2px,transparent 2px 5px)}
.muster .s2{background-image:radial-gradient(rgba(255,255,255,.28) 1px,transparent 1.5px);background-size:5px 5px}
.muster .s3{background-image:linear-gradient(135deg,rgba(255,255,255,.3),transparent 40%,rgba(0,0,0,.18))}
.muster b{display:block;font-family:'Plus Jakarta Sans',sans-serif}
.muster span{font-size:14.5px;color:var(--leise)}
/* Ort */
.ort{padding:72px 0 30px}
.ort-kopf{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:46px;align-items:start}
.ort-kopf h2{position:sticky;top:20px}
.ort-kopf p{color:#34443c}
.ort-kopf p + p{margin-top:12px}
.weg{display:flex;gap:12px;align-items:baseline;margin-top:20px;font-size:14px;color:var(--leise)}
.weg b{font-family:'Plus Jakarta Sans',sans-serif;font-size:26px;color:var(--samt)}
.raeume{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:40px;list-style:none}
.raeume li{background:var(--papier);border:1px solid var(--linie);border-top:6px solid var(--samt);border-radius:12px;padding:18px 20px 20px}
.raeume b{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-size:18px;color:var(--samt-tief)}
.raeume span{display:block;margin-top:6px;font-size:15px;color:#3b4b43}
.raeume-titel{margin-top:44px;font-size:12.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--messing);font-weight:700}
/* Beleg */
.beleg-band{background:var(--samt-tief);color:#e8f1ec;padding:64px 0;margin-top:50px}
.beleg-band h2{color:#fff}
.beleg-raster{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:44px;align-items:start;margin-top:28px}
.beleg{background:var(--papier);color:var(--tinte);border-radius:10px;padding:24px 26px;list-style:none}
.beleg li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:12px;align-items:baseline;padding:9px 0;font-size:15px;border-bottom:1px dotted #9aa59e}
.beleg li::after{content:none}
.beleg .pos{min-width:0}
.beleg .punkte{display:none}
.beleg .wert{white-space:nowrap;font-variant-numeric:tabular-nums;font-weight:600}
.beleg .gesamt{border-top:2px solid var(--tinte);margin-top:6px;padding-top:14px;font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;font-size:18px}
.beleg-text{color:#cfe0d7}
.beleg-text p + p{margin-top:12px}
/* Ablauf und Fragen */
.unten{padding:70px 0 20px}
.unten-raster{display:grid;grid-template-columns:minmax(0,.62fr) minmax(0,1.38fr);gap:48px;align-items:start}
.schritte{list-style:none;margin-top:20px;counter-reset:s;border-left:2px solid var(--samt)}
.schritte li{counter-increment:s;position:relative;padding:0 0 18px 34px;font-size:15.5px}
.schritte li::before{content:counter(s);position:absolute;left:-15px;top:-3px;width:28px;height:28px;border-radius:50%;background:var(--samt);color:#fff;font-weight:700;font-size:13px;display:flex;align-items:center;justify-content:center}
.fragen details{border-top:1px solid var(--linie);padding:16px 0}
.fragen details:last-child{border-bottom:1px solid var(--linie)}
.fragen summary{cursor:pointer;font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;font-size:17px;list-style:none;display:flex;justify-content:space-between;gap:18px;min-height:40px;align-items:center}
.fragen summary::-webkit-details-marker{display:none}
.fragen summary::after{content:"+";font-size:24px;line-height:1;color:var(--samt)}
.fragen details[open] summary::after{content:"–"}
.fragen p{margin-top:8px;color:var(--leise)}
.fragen-kopf{margin-bottom:8px}
/* Gebiet */
.gebiet{padding:60px 0 50px}
.gebiet-raster{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:30px;margin-top:24px;align-items:start}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips span{background:var(--papier);border:1px solid var(--linie);border-radius:999px;padding:5px 12px;font-size:13.5px}
.klein{font-size:14px;color:var(--leise);margin-top:14px}
.mehr{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.mehr a{display:inline-flex;align-items:center;min-height:40px;font-size:13.5px;text-decoration:none;border:1px solid var(--linie);border-radius:999px;padding:6px 12px;color:var(--tinte);background:var(--papier)}
.mehr a:hover{border-color:var(--samt)}
.cc-map{border-radius:16px;overflow:hidden;border:1px solid var(--linie)}
.schluss{padding:0 0 70px}
.cc-kontakt{background:var(--samt);color:#fff;border-radius:22px;padding:34px;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:28px;align-items:center;background-image:radial-gradient(120% 120% at 100% 0%,var(--samt-hell),transparent 60%)}
.cc-kontakt p{color:#d3e4db;margin:8px 0 18px}
.cc-kontakt ul{list-style:none;display:grid;gap:8px;font-size:15px;color:#d3e4db}
.cc-kontakt a{color:#fff}
.cc-knopf{display:inline-flex;align-items:center;min-height:46px;padding:12px 22px;border-radius:999px;background:var(--messing-hell);color:#2a1f08!important;font-weight:700;text-decoration:none}
@media (max-width:900px){.kopf-raster,.ort-kopf,.beleg-raster,.unten-raster{grid-template-columns:1fr}.ort-kopf h2{position:static}.muster{grid-template-columns:1fr}}
@media (max-width:760px){.gebiet-raster,.cc-kontakt,.raeume{grid-template-columns:1fr}.cc-kontakt{padding:26px 20px}.samt{padding:14px}.zettel{padding:18px 16px 16px}}
"""

SKRIPT = r"""
(function () {
  var f = document.getElementById('sl-form'); if (!f) return;
  function fmt(n) { return n.toLocaleString('de-DE', { minimumFractionDigits: 1, maximumFractionDigits: 1 }); }
  function wert(n) { var v = parseInt(f.elements[n].value, 10); if (!(v >= 0)) v = 0; return Math.min(v, 1000); }
  function rechne() {
    var stuehle = wert('buero') + wert('warte'), sofas = wert('sofas') + wert('baenke');
    var min = stuehle * 12 + sofas * 45;
    document.getElementById('sl-zeit').textContent = 'ca. ' + fmt(Math.max(1, min / 60)) + ' Std.';
    document.getElementById('sl-stueck').textContent = (stuehle + sofas) + ' Stück';
  }
  f.addEventListener('input', rechne); f.addEventListener('change', rechne);
  f.addEventListener('click', function (ev) {
    var b = ev.target.closest ? ev.target.closest('button[data-d]') : null; if (!b) return;
    var inp = f.elements[b.getAttribute('data-n')]; inp.value = Math.max(0, Math.min(1000, (parseInt(inp.value, 10) || 0) + parseInt(b.getAttribute('data-d'), 10)));
    rechne();
  });
  f.addEventListener('submit', function (ev) { ev.preventDefault(); });
  rechne();
})();
"""

START = {"buero": 10, "warte": 0, "sofas": 1, "baenke": 0}
ZEILEN = [("buero", "Bürostühle", MIN_STUHL), ("warte", "Wartezimmer- und Besprechungsstühle", MIN_STUHL),
          ("sofas", "Sofas", MIN_SOFA), ("baenke", "Sitzbänke und Eckbänke", MIN_SOFA)]


def fmt1(x):
    return f"{x:.1f}".replace(".", ",")


def minuten_text(m):
    h, r = divmod(m, 60)
    return f"{h} Std. {r} Min." if h and r else (f"{h} Std." if h else f"{r} Min.")


def render(ort):
    i, o, l = INHALT[ort], ORTE[ort], LEISTUNGEN[LK]
    b = i["beispiel"]
    anz = {k: b.get(k, 0) for k, _, _ in ZEILEN}
    stuehle, sofas = anz["buero"] + anz["warte"], anz["sofas"] + anz["baenke"]
    minuten = stuehle * MIN_STUHL + sofas * MIN_SOFA
    zeit = max(1, minuten / 60)
    d = km_buero(ort)
    om = i["ortsmodul"]
    zeilen_html = ""
    for k, name, mi in ZEILEN:
        zeilen_html += (f'<li><label for="p-{k}">{name}</label><span class="min">je Stück {mi} Min.</span><div class="zaehler">'
                        f'<button type="button" data-n="{k}" data-d="-1" aria-label="{name} weniger">&minus;</button>'
                        f'<input id="p-{k}" name="{k}" type="number" inputmode="numeric" min="0" max="1000" value="{START[k]}">'
                        f'<button type="button" data-n="{k}" data-d="1" aria-label="{name} mehr">+</button></div></li>')
    start_min = 10 * MIN_STUHL + 1 * MIN_SOFA
    beleg = ""
    for k, name, mi in ZEILEN:
        if anz[k]:
            beleg += (f'<li><span class="pos">{anz[k]} × {e(b.get("beispiel_namen", {}).get(k, name))}, je {mi} Min.</span><span class="punkte"></span>'
                      f'<span class="wert">{minuten_text(anz[k] * mi)}</span></li>')
    teile = [
        kopf(LK, ort, i["titel"], i["meta"], CSS, i["fragen"], bild=None),
        nav("#14231d"),
        '<main id="main">',
        f'<section class="kopf"><div class="huelle kopf-raster"><div><p class="marke">Polsterreinigung · {e(o["name"])}</p>'
        f'<h1>{i["h1"]}</h1><p class="unter">{e(i["einstieg"])}</p>'
        '<div class="knoepfe"><a class="knopf knopf-haupt" href="#stueckliste">Stückliste ausfüllen</a>'
        '<a class="knopf" href="tel:+4922195490625">0221 95490625</a></div>'
        '<ul class="fakten"><li><b>vor Ort</b>ohne Abholung</li><li><b>2 bis 4 Std.</b>Trocknung</li><li><b>nach Stück</b>Angebot</li></ul></div>'
        '<div class="samt" id="stueckliste"><form class="zettel" id="sl-form" aria-labelledby="sl-titel">'
        '<h2 id="sl-titel">Stückliste</h2><div class="kopfzeile"><span>Position</span><span>Min. je Stück</span></div>'
        f'<ul class="posten">{zeilen_html}</ul>'
        f'<div class="summe" aria-live="polite"><div><span>Arbeitszeit</span><b id="sl-zeit">ca. {fmt1(max(1, start_min / 60))} Std.</b></div>'
        f'<div><span>Umfang</span><b id="sl-stueck">11 Stück</b></div></div>'
        '<p class="fussnote">Trocknung ca. 2–4 Std.</p></form></div></div></section>',
        # Material
        '<section class="material" aria-label="Materialien"><div class="huelle muster">'
        '<div><i class="s1" aria-hidden="true"></i><p><b>Stoff</b><span>vorab geprüft</span></p></div>'
        '<div><i class="s2" aria-hidden="true"></i><p><b>Mikrofaser</b><span>milde Mittel</span></p></div>'
        '<div><i class="s3" aria-hidden="true"></i><p><b>Leder</b><span>mit Pflege</span></p></div></div></section>',
        # Ort
        f'<section class="ort"><div class="huelle"><div class="ort-kopf"><h2>{e(i["lokal_titel"])}</h2><div>'
        + "".join(f"<p>{e(x)}</p>" for x in i["lokal"])
        + f'<p class="weg"><b>{"Köln" if ort == "koeln" else str(d) + " km"}</b><span>{"Heimatstandort in Rath/Heumar" if ort == "koeln" else "Luftlinie bis zu unserem Büro in Rath/Heumar"}</span></p></div></div>'
        f'<p class="raeume-titel">{e(om["titel"])}</p><ul class="raeume">'
        + "".join(f"<li><b>{e(n)}</b><span>{e(t)}</span></li>" for n, t in om["raeume"])
        + "</ul></div></section>",
        # Beleg
        f'<section class="beleg-band"><div class="huelle"><h2>{e(i["beispiel_titel"])}</h2><div class="beleg-raster">'
        f'<ul class="beleg" aria-label="Beispiel Stückliste">{beleg}'
        f'<li class="gesamt"><span class="pos">Arbeitszeit</span><span class="punkte"></span><span class="wert">ca. {fmt1(zeit)} Std.</span></li>'
        '<li><span class="pos">Trocknung danach</span><span class="punkte"></span><span class="wert">ca. 2–4 Std.</span></li></ul>'
        f'<div class="beleg-text"><p>{e(b["text"].replace("{std}", fmt1(zeit)))} {e(RECHEN_HINWEIS)}</p></div></div></div></section>',
        # Ablauf + Fragen
        '<section class="unten"><div class="huelle unten-raster"><div><h2 style="font-size:24px">So läuft es ab</h2><ol class="schritte">'
        + "".join(f"<li>{e(s)}</li>" for s in l["ablauf"])
        + f'</ol></div><div><h2 class="fragen-kopf">{e(i["fragen_titel"])}</h2><div class="fragen">{fragen_html(i["fragen"])}</div></div></div></section>',
        # Gebiet
        f'<section class="gebiet"><div class="huelle"><h2>Polsterreinigung in ganz {e(o["name"])}</h2><div class="gebiet-raster"><div><div class="chips">'
        + "".join(f"<span>{e(s)}</span>" for s in i["stadtteile"])
        + f'</div><p class="klein">{nachbar_links(LK, ort)}</p><div class="mehr">{weitere_leistungen(LK, ort)}</div></div>{karte(ort)}</div></div></section>',
        f'<section class="schluss"><div class="huelle">{kontakt(LK, ort, i["kontakt_titel"])}</div></section>',
        "</main>",
        fuss(eigenes_skript=SKRIPT),
    ]
    return "\n".join(teile)
