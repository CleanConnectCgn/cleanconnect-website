"""Unterhaltsreinigung je Ort (Umbau 01.12.2026). Design: Papierweiß mit Petrol, Aufbau wie ein Dienstplan-Blatt
(Überschrift links, Inhalt rechts). Signatur = Wochenplan-Raster Mo–Fr.
Rechenmodell wie standorte/rechner.js (unterhalt): Std je Einsatz = max(1, Viertel(0,5 + m² / Leistung × Beanspruchung));
Monat = Std × Einsätze × 4,33 × 32 € als Spanne (×0,9 bis ×1,15, auf 10 € gerundet, mindestens 280 € netto). Ab 600 m² kein Preis.
Beispiele rechnet beispiel_unterhalt().
Texte: inhalte/unterhaltsreinigung.py. Köln hat eine eigene Hauptseite, dorthin verweist hauptseite_hinweis().
"""
import re

from seiten.gemeinsam import (gebiet_chips, ORTE, LEISTUNGEN, ORT_REIHENFOLGE, e, eur, kopf, nav, fragen_html, kontakt, karte,
                              nachbar_links, weitere_leistungen, vorher_nachher, fuss, km_buero, hauptseite_hinweis,
                              beispiel_unterhalt, pruefe_inhalt, LEISTUNG_M2, STUNDE, MINDEST_MONAT, TELEFON, TELEFON_LINK, RECHEN_HINWEIS, AB_600_TEXT)
from inhalte.unterhaltsreinigung import INHALT

LK = "unterhaltsreinigung"
pruefe_inhalt(LK, INHALT)

TAGE = ["Mo", "Di", "Mi", "Do", "Fr"]
TAGE_LANG = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag"]
BEREICHE = ["Arbeitsräume", "Sanitär", "Küche", "Eingang, Flure", "Müll"]
TAKT_TAGE = {1: [2], 2: [1, 3], 3: [0, 2, 4], 5: [0, 1, 2, 3, 4]}
NUTZUNG = [("buero", "Büro"), ("praxis", "Praxis"), ("kita", "Kita / Schule"), ("laden", "Laden / Showroom")]

CSS = """
:root{--papier:#f6f3ea;--blatt:#fffdf8;--tinte:#10292b;--leise:#4c6264;--linie:#d8d3c4;--petrol:#0f5c63;--petrol-d:#0a3f44;--petrol-h:#dcebea;--teal:#00C5C4}
body{background:var(--papier);color:var(--tinte)}
a{color:var(--petrol)}
.huelle{max-width:1120px;margin:0 auto;padding:0 22px}
.kopfband{border-top:6px solid var(--petrol);padding:34px 0 40px}
.kopfraster{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,.8fr);gap:48px;align-items:start}
.marke{font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--petrol)}
h1{font-size:clamp(30px,4.6vw,50px);line-height:1.08;letter-spacing:-.025em;margin-top:14px;padding-left:20px;border-left:5px solid var(--petrol)}
h1 span{display:block;margin-top:10px;font-size:.5em;line-height:1.3;letter-spacing:-.005em;font-weight:500;color:var(--leise)}
.unter{margin-top:18px;font-size:18px;color:#2c4244;max-width:640px}
.hinweis-zeile .cc-hauptseite{margin-top:22px;max-width:720px;background:var(--blatt);border:1px solid var(--linie);border-left:4px solid var(--petrol);border-radius:4px;padding:12px 16px;font-size:14.5px;color:var(--leise)}
.zettel{background:var(--blatt);border:1px solid var(--linie);border-radius:4px;padding:6px 20px;box-shadow:0 1px 0 var(--linie),0 6px 0 -3px var(--papier),0 7px 0 -3px var(--linie)}
.zettel dl{display:grid}
.zettel div{display:flex;justify-content:space-between;gap:14px;padding:11px 0;border-bottom:1px dashed var(--linie);font-size:14.5px;color:var(--leise)}
.zettel div:last-child{border-bottom:0}
.zettel dt{max-width:60%}
.zettel dd{font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;color:var(--tinte);text-align:right;font-variant-numeric:tabular-nums}
.zeile{display:grid;grid-template-columns:230px minmax(0,1fr);gap:44px;padding:56px 0;border-top:1px solid var(--linie)}
.zeile>h2{font-size:clamp(21px,2.4vw,27px);line-height:1.2;letter-spacing:-.015em;position:sticky;top:18px;align-self:start}
.zeile>h2 small{display:block;font-family:'Inter',sans-serif;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--petrol);margin-bottom:8px}
.zeile p{max-width:720px;color:#2c4244}
.zeile p+p{margin-top:13px}
/* Wochenplan */
.plan{background:var(--blatt);border:1px solid var(--linie);border-radius:6px;overflow:hidden}
.plan-kopf{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 22px;padding:18px 20px;background:var(--petrol-h);border-bottom:1px solid var(--linie)}
.feld label{display:block;font-size:13px;color:var(--petrol-d);font-weight:600;margin-bottom:5px}
.feld input,.feld select{width:100%;min-height:44px;border:1.5px solid #a9bcb9;border-radius:6px;padding:8px 12px;font:inherit;font-size:16px;background:#fff;color:var(--tinte)}
.raster{display:grid;grid-template-columns:minmax(0,1fr) repeat(5,44px);gap:0;padding:6px 14px 4px}
.raster>*{display:flex;align-items:center;justify-content:center;min-height:44px;border-bottom:1px solid var(--linie)}
.raster .bz{justify-content:flex-start;font-size:14px;color:var(--tinte);padding-right:6px;line-height:1.25}
.raster .tag{font:inherit;font-weight:700;font-size:14px;background:none;border:0;border-bottom:3px solid transparent;color:var(--leise);cursor:pointer;min-height:44px;width:44px;border-radius:0}
.raster .tag[aria-pressed=true]{color:var(--petrol-d);border-bottom-color:var(--petrol)}
.raster .tag:hover{background:var(--petrol-h)}
.raster label{cursor:pointer;width:44px;height:44px}
.raster input[type=checkbox]{width:22px;height:22px;accent-color:var(--petrol)}
.raster .kopfzelle{border-bottom:2px solid var(--tinte)}
.dauer{display:grid;grid-template-columns:minmax(0,1fr) repeat(5,44px);padding:6px 14px 14px;font-size:12px;color:var(--leise);align-items:center}
.dauer b{display:block;text-align:center;font-variant-numeric:tabular-nums;color:var(--petrol-d);font-size:12px;line-height:1.2}
.dauer span:first-child{font-size:13px}
.voreinst{display:flex;flex-wrap:wrap;gap:8px;padding:0 20px 16px}
.voreinst button{min-height:44px;padding:0 16px;border-radius:999px;border:1.5px solid var(--petrol);background:#fff;color:var(--petrol-d);font:inherit;font-weight:600;font-size:14px;cursor:pointer}
.voreinst button:hover{background:var(--petrol);color:#fff}
.erg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));background:var(--petrol-d);color:#fff}
.erg div{padding:18px 20px;border-right:1px solid rgba(255,255,255,.18)}
.erg div:last-child{border-right:0}
.erg span{display:block;font-size:12.5px;color:#b9d6d4}
.erg b{font-family:'Plus Jakarta Sans',sans-serif;font-size:26px;line-height:1.15;font-variant-numeric:tabular-nums}
.erg small{display:block;font-size:12.5px;color:#b9d6d4;margin-top:2px}
.plan-fuss{padding:14px 20px;font-size:13.5px;color:var(--leise)}
.plan-fuss a{font-weight:600}
/* Objekte */
.objekte{list-style:none;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.objekte li{background:var(--blatt);border:1px solid var(--linie);border-top:3px solid var(--petrol);border-radius:4px;padding:14px 16px}
.objekte b{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-size:16.5px;line-height:1.3}
.objekte em{display:inline-block;margin:6px 0 4px;font-style:normal;font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--petrol);font-weight:600}
.objekte span{display:block;font-size:14.5px;color:var(--leise)}
/* Beispiel */
.bsp{background:var(--blatt);border:1px solid var(--linie);border-radius:6px;padding:20px 22px;max-width:760px}
.bsp p{max-width:none}
.streifen{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:6px;margin:14px 0 4px}
.streifen span{text-align:center;padding:8px 0;border-radius:4px;font-size:13px;font-weight:600;background:var(--papier);color:#6a7b7c;border:1px solid var(--linie)}
.streifen span.an{background:var(--petrol);border-color:var(--petrol);color:#fff}
.cc-vn{margin-top:30px}
.cc-vn h3{font-size:16px}
.cc-vn-bilder{display:grid;grid-template-columns:1fr 1fr;gap:10px;max-width:560px;margin-top:10px}
.cc-vn figure{position:relative;border-radius:4px;overflow:hidden;aspect-ratio:3/4}
.cc-vn img{width:100%;height:100%;object-fit:cover}
.cc-vn figcaption{position:absolute;left:8px;top:8px;background:var(--petrol-d);color:#fff;font-size:12px;padding:2px 9px;border-radius:3px}
.fragen details{border-bottom:1px solid var(--linie);padding:15px 0}
.fragen details:first-child{border-top:1px solid var(--linie)}
.fragen summary{cursor:pointer;font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;font-size:16.5px;list-style:none;display:flex;justify-content:space-between;gap:18px;min-height:32px}
.fragen summary::-webkit-details-marker{display:none}
.fragen summary::after{content:"+";color:var(--petrol);font-size:22px;line-height:1}
.fragen details[open] summary::after{content:"–"}
.fragen p{margin-top:8px;color:var(--leise)}
.chips{display:flex;flex-wrap:wrap;gap:6px}
.chips span{border:1px solid var(--linie);background:var(--blatt);border-radius:4px;padding:4px 11px;font-size:13.5px}
.klein{font-size:14px;color:var(--leise);margin-top:14px}
.mehr{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.mehr a{font-size:13.5px;text-decoration:none;border:1px solid var(--linie);border-radius:4px;padding:7px 12px;color:var(--tinte);background:var(--blatt)}
.mehr a:hover{border-color:var(--petrol)}
.cc-map{border:1px solid var(--linie);border-radius:4px;overflow:hidden;margin-top:20px}
.abschluss{padding:10px 0 70px}
.cc-kontakt{background:var(--petrol-d);color:#fff;border-radius:6px;padding:32px;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:28px;align-items:center}
.cc-kontakt p{color:#c3dcda;margin:8px 0 18px}
.cc-kontakt ul{list-style:none;display:grid;gap:8px;font-size:15px;color:#d3e6e4}
.cc-kontakt a{color:#fff}
.cc-knopf{display:inline-flex;align-items:center;min-height:44px;padding:0 22px;border-radius:999px;background:var(--teal);color:#052b2a!important;font-weight:700;text-decoration:none}
@media (max-width:900px){.kopfraster{grid-template-columns:1fr;gap:28px}.zeile{grid-template-columns:1fr;gap:18px}.zeile>h2{position:static}}
@media (max-width:640px){.huelle{padding:0 16px}.plan-kopf{grid-template-columns:1fr}.erg{grid-template-columns:1fr}.erg div{border-right:0;border-bottom:1px solid rgba(255,255,255,.18)}.objekte{grid-template-columns:1fr}.cc-kontakt{grid-template-columns:1fr;padding:24px}.raster,.dauer{padding-left:8px;padding-right:8px}.voreinst{padding:0 12px 14px}.plan-kopf{padding:16px 12px}}
@media (max-width:340px){.raster{grid-template-columns:minmax(0,1fr) repeat(5,40px)}.dauer{grid-template-columns:minmax(0,1fr) repeat(5,40px)}.raster .tag,.raster label{width:40px}}
"""

SKRIPT = r"""
(function () {
  var f = document.getElementById('wp');
  if (!f) return;
  var SATZ = 32, MIN = 280, WOCHEN = 4.33, MAXQM = 600, BEANSPR = {normal: 1, hoch: 1.3, sehr_hoch: 1.6};
  var zellen = [].slice.call(f.querySelectorAll('input[data-tag]'));
  var knoepfe = [].slice.call(f.querySelectorAll('button.tag'));
  var dauer = [].slice.call(f.querySelectorAll('[data-dauer]'));
  var de = function (n, d) { return n.toLocaleString('de-DE', {minimumFractionDigits: d || 0, maximumFractionDigits: d || 0}); };
  function viertel(h) { return Math.max(1, Math.floor(h * 4 + 0.5) / 4); }
  function r10(x) { return Math.floor(x / 10 + 0.5) * 10; }
  function setzeSpalte(t, an) { zellen.forEach(function (c) { if (+c.getAttribute('data-tag') === t) c.checked = an; }); }
  function aktiv() {
    var a = [0, 0, 0, 0, 0];
    zellen.forEach(function (c) { if (c.checked) a[+c.getAttribute('data-tag')] = 1; });
    return a;
  }
  function rechne() {
    var qm = Math.max(10, +f.elements.qm.value || 10), leist = +f.elements.nutzung.value;
    var a = aktiv(), n = a[0] + a[1] + a[2] + a[3] + a[4];
    var bf = BEANSPR[f.elements.bean.value] || 1;
    var std = viertel(0.5 + qm / leist * bf);
    knoepfe.forEach(function (k, t) { k.setAttribute('aria-pressed', a[t] ? 'true' : 'false'); });
    dauer.forEach(function (d, t) { d.textContent = a[t] ? de(std, 2) : '–'; });
    var o1 = document.getElementById('w-einsatz'), o2 = document.getElementById('w-stunden'), o3 = document.getElementById('w-monat'), o4 = document.getElementById('w-brutto'), k3 = document.getElementById('w-hinweis');
    if (!n) {
      o1.textContent = '–'; o2.textContent = '–'; o3.textContent = '–'; o4.textContent = '–';
      k3.textContent = 'Wählen Sie mindestens einen Tag.';
      return;
    }
    if (qm >= MAXQM) {
      o1.textContent = '–'; o2.textContent = '–'; o3.textContent = '–'; o4.textContent = '–';
      k3.textContent = 'Ab 600 m² erstellen wir ein individuelles Angebot nach Besichtigung.';
      return;
    }
    var roh = std * n * WOCHEN * SATZ, u = r10(roh * 0.9), o = r10(roh * 1.15), nur = o < MIN;
    o1.textContent = de(std, 2) + ' Std.';
    o2.textContent = 'rund ' + de(std * n * WOCHEN, 0) + ' Std.';
    o3.textContent = nur ? '280 € (Mindestpreis)' : de(Math.max(MIN, u)) + '–' + de(o) + ' €';
    var br = function (x) { return de(Math.round(x * 119 / 100), 0); };
    o4.textContent = nur ? '333,20 €' : br(Math.max(MIN, u)) + '–' + br(o) + ' €';
    k3.textContent = n + '× pro Woche, je Einsatz ' + de(std * SATZ, 0) + ' € netto (' + br(std * SATZ) + ' € inkl. MwSt.)';
  }
  knoepfe.forEach(function (k, t) {
    k.addEventListener('click', function () { var a = aktiv(); setzeSpalte(t, !a[t]); rechne(); });
  });
  [].slice.call(f.querySelectorAll('button[data-takt]')).forEach(function (b) {
    b.addEventListener('click', function () {
      var tage = b.getAttribute('data-takt').split(',').map(Number);
      for (var t = 0; t < 5; t++) setzeSpalte(t, tage.indexOf(t) > -1);
      rechne();
    });
  });
  f.addEventListener('input', rechne); f.addEventListener('change', rechne);
  rechne();
})();
"""


def _raster(takt):
    tage = TAKT_TAGE.get(takt, [0, 2, 4])
    kopfzeile = '<span class="kopfzelle"></span>' + "".join(
        f'<span class="kopfzelle"><button type="button" class="tag" aria-pressed="{"true" if t in tage else "false"}" aria-label="{TAGE_LANG[t]} ein- oder ausschalten">{TAGE[t]}</button></span>'
        for t in range(5))
    zeilen = []
    for bi, bz in enumerate(BEREICHE):
        zeilen.append(f'<span class="bz">{e(bz)}</span>' + "".join(
            f'<label><input type="checkbox" data-tag="{t}" data-bereich="{bi}" aria-label="{e(bz)}, {TAGE_LANG[t]}"{" checked" if t in tage else ""}></label>'
            for t in range(5)))
    return f'<div class="raster" role="group" aria-label="Wochenplan">{kopfzeile}{"".join(zeilen)}</div>'


def _streifen(takt):
    tage = TAKT_TAGE.get(takt, [0, 2, 4])
    return '<div class="streifen" aria-hidden="true">' + "".join(
        f'<span class="{"an" if t in tage else ""}">{TAGE[t]}</span>' for t in range(5)) + "</div>"


def _vn(ort):
    roh = vorher_nachher(LK, 2).split("\n")
    wahl = roh[ORT_REIHENFOLGE.index(ort) % 2] if roh else ""
    return re.sub(r"<p>.*?</p>", "", wahl, flags=re.S)


def render(ort):
    i, o, l = INHALT[ort], ORTE[ort], LEISTUNGEN[LK]
    b = i["beispiel"]
    bsp = beispiel_unterhalt(b["qm"], b["nutzung"], b["takt"], b.get("beanspruchung", "normal"))
    assert not bsp["zu_gross"], f"{ort}: Beispiel über 600 m²"
    om = i["ortsmodul"]
    d = km_buero(ort)
    opt = "".join(f'<option value="{LEISTUNG_M2[k]}"{" selected" if k == b["nutzung"] else ""}>{n}</option>' for k, n in NUTZUNG)
    voreinst = "".join(f'<button type="button" data-takt="{",".join(map(str, TAKT_TAGE[t]))}">{n}</button>'
                       for t, n in ((1, "1× Woche"), (2, "2× Woche"), (3, "3× Woche"), (5, "Täglich")))
    bean_opt = "".join(f'<option value="{v}"{" selected" if v == b.get("beanspruchung", "normal") else ""}>{t}</option>' for v, t in (
        ("normal", "Normal"), ("hoch", "Hoch: Gastronomie, Bar, Fitness, viel Publikum"), ("sehr_hoch", "Sehr hoch: stark verschmutzt")))
    dauer = '<span>Std. je Einsatz</span>' + "".join(f'<b data-dauer>–</b>' for _ in range(5))
    takt_txt = {1: "einmal", 2: "zweimal", 3: "dreimal", 5: "an allen fünf Werktagen"}[b["takt"]]
    teile = [
        kopf(LK, ort, i["titel"], i["meta"], CSS, i["fragen"], bild=None,
             extra_schema={"offers": {"@type": "Offer", "priceSpecification": {"@type": "UnitPriceSpecification", "price": STUNDE["unterhalt"],
                                                                              "priceCurrency": "EUR", "unitCode": "HUR", "valueAddedTaxIncluded": False}}}),
        nav("#10292b"),
        '<main id="main">',
        '<section class="kopfband"><div class="huelle"><div class="kopfraster"><div>'
        f'<p class="marke">Unterhaltsreinigung · {e(o["name"])}</p><h1>{i["h1"]}</h1><p class="unter">{e(i["einstieg"])}</p></div>'
        '<div class="zettel"><dl>'
        '<div><dt>Stundensatz</dt><dd>32 € netto</dd></div>'
        '<div><dt>Mindestpreis je Objekt</dt><dd>280 € netto im Monat</dd></div>'
        '<div><dt>Kündigung</dt><dd>üblich 3 Monate, auf Wunsch ohne Mindestlaufzeit oder länger</dd></div>'
        f'<div><dt>Luftlinie zu unserem Büro</dt><dd>{d} km</dd></div>'
        '</dl></div></div>'
        f'<div class="hinweis-zeile">{hauptseite_hinweis(LK, ort)}</div></div></section>',
        # Wochenplan
        '<div class="huelle"><section class="zeile" id="wochenplan"><h2><small>Werkzeug</small>Ihr Wochenplan</h2><div>'
        '<form class="plan" id="wp" onsubmit="return false" aria-label="Wochenplan der Reinigung">'
        '<div class="plan-kopf">'
        f'<div class="feld"><label for="w-qm">Fläche in m²</label><input id="w-qm" name="qm" type="number" inputmode="numeric" min="10" max="10000" value="{b["qm"]}"></div>'
        f'<div class="feld"><label for="w-nutzung">Nutzung</label><select id="w-nutzung" name="nutzung">{opt}</select></div>'
        f'<div class="feld" style="grid-column:1/-1"><label for="w-bean">Beanspruchung</label><select id="w-bean" name="bean">{bean_opt}</select></div></div>'
        + _raster(b["takt"])
        + f'<div class="dauer" aria-hidden="true">{dauer}</div>'
        f'<div class="voreinst" role="group" aria-label="Vorlagen">{voreinst}</div>'
        '<div class="erg" aria-live="polite">'
        '<div><span>Zeit je Einsatz</span><b id="w-einsatz">–</b></div>'
        '<div><span>Stunden im Monat</span><b id="w-stunden">–</b></div>'
        '<div><span>Monat, netto</span><b id="w-monat">–</b><span>Monat, inkl. MwSt.</span><b id="w-brutto">–</b><small id="w-hinweis"></small></div></div>'
        '<p class="plan-fuss">Der Plan legt die Einsatztage fest, die Zeit je Einsatz folgt aus Fläche und Nutzung, plus eine halbe Stunde für Vorbereitung und Wege im Objekt. '
        f'{e(RECHEN_HINWEIS)} <a href="../?quelle={LK}-{ort}#kontakt">Verbindliches Angebot anfragen</a></p></form></div></section>',
        # Ort
        f'<section class="zeile"><h2><small>{e(o["name"])}</small>{e(i["lokal_titel"])}</h2><div>'
        + "".join(f"<p>{e(x)}</p>" for x in i["lokal"]) + "</div></section>",
        # Objekte
        f'<section class="zeile"><h2><small>Objekte</small>{e(om["titel"])}</h2><ul class="objekte">'
        + "".join(f'<li><b>{e(n)}</b><em>{e(art)}</em><span>{e(t)}</span></li>' for n, art, t in om["objekte"])
        + "</ul></section>",
        # Beispiel
        f'<section class="zeile"><h2><small>Rechenbeispiel</small>{e(i["beispiel_titel"])}</h2><div class="bsp">'
        f'<p>{e(b["text"])} Der Plan sieht {takt_txt} pro Woche einen Einsatz vor.</p>{_streifen(b["takt"])}'
        f'<p>Das ergibt {e(bsp["satz"])}</p><p class="klein">{e(RECHEN_HINWEIS)}</p></div></section>',
        # Fragen
        f'<section class="zeile"><h2><small>Fragen</small>{e(i["fragen_titel"])}</h2><div class="fragen">{fragen_html(i["fragen"])}'
        + _vn(ort) + "</div></section>",
        # Gebiet
        f'<section class="zeile"><h2><small>Gebiet</small>{e(i["gebiet_titel"])}</h2><div><div class="chips">'
        + gebiet_chips(ort, i["stadtteile"])
        + f'</div><p class="klein">{nachbar_links(LK, ort)}</p><div class="mehr">{weitere_leistungen(LK, ort)}</div>{karte(ort, 240)}</div></section></div>',
        f'<section class="abschluss"><div class="huelle">{kontakt(LK, ort, i["kontakt_titel"], i.get("kontakt_text"))}</div></section>',
        "</main>",
        fuss(eigenes_skript=SKRIPT),
    ]
    return "\n".join(teile)
