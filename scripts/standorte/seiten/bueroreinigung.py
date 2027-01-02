"""Büroreinigung je Ort (Umbau 01.12.2026). Design: dunkles Petrol, Werkzeug sitzt direkt im Kopfbereich.
Signatur = Kurzrechner Arbeitsplätze → Fläche → Zeit. Rechenmodell wie beispiel_unterhalt() mit Leistung 120 m²/Std.:
Std je Einsatz = max(1, Viertel(0,5 + m² / 120 × Beanspruchung)); Monat = Std × Einsätze × 4,33 × 32 € als Spanne (×0,9 bis ×1,15,
auf 10 € gerundet, mindestens 280 € netto). Ab 600 m² kein Preis, sondern individuelles Angebot.
Fläche = Arbeitsplätze × m² je Arbeitsplatz. Der Wert je Arbeitsplatz ist eine einstellbare Annahme, kein Normwert.
Texte: inhalte/bueroreinigung.py. Köln hat eine eigene Hauptseite, dorthin verweist hauptseite_hinweis().
"""
import re

from seiten.gemeinsam import (gebiet_chips, ORTE, LEISTUNGEN, ORT_REIHENFOLGE, e, eur, kopf, nav, fragen_html, kontakt, karte,
                              nachbar_links, weitere_leistungen, vorher_nachher, fuss, km_buero, hauptseite_hinweis,
                              beispiel_unterhalt, pruefe_inhalt, STUNDE, RECHEN_HINWEIS, AB_600_TEXT, ZUSCHLAG_TEXT)
from inhalte.bueroreinigung import INHALT

LK = "bueroreinigung"
pruefe_inhalt(LK, INHALT)

CSS = """
/* Preis inkl. MwSt. (PAngV) */
.brutto{display:block;font-weight:800}
:root{--nacht:#082326;--tiefe:#0d2f33;--platte:#12393e;--linie:#25555a;--text:#e5f0ef;--leise:#a7c4c2;--teal:#00C5C4;--teal-d:#052b2a;--papier:#f4f1e8;--tinte:#10292b}
body{background:var(--nacht);color:var(--text)}
a{color:#7fe3e1}
.huelle{max-width:1120px;margin:0 auto;padding:0 22px}
.cc-nav img{background:#fff;border-radius:10px;padding:2px}
.kopf{padding:34px 0 44px}
.marke{font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--teal)}
h1{font-size:clamp(30px,5vw,54px);line-height:1.07;letter-spacing:-.025em;margin-top:14px;max-width:900px;color:#fff}
h1 span{display:block;margin-top:12px;font-size:.45em;line-height:1.3;letter-spacing:0;font-weight:500;color:var(--leise)}
.unter{margin-top:18px;font-size:18px;color:#cfe1e0;max-width:680px}
.cc-hauptseite{margin-top:22px;max-width:760px;font-size:14.5px;color:var(--leise);border-top:1px solid var(--linie);padding-top:14px}
.cc-hauptseite a{font-weight:600}
/* Kurzrechner */
.rechner-band{background:var(--tiefe);border-top:1px solid var(--linie);border-bottom:1px solid var(--linie);padding:40px 0 46px}
.rechner-band h2{font-size:clamp(22px,2.6vw,30px);line-height:1.2;color:#fff}
.stufen{display:grid;grid-template-columns:minmax(0,1fr) 34px minmax(0,1fr) 34px minmax(0,1.15fr);gap:0;margin-top:24px;align-items:stretch}
.stufe{background:var(--platte);border:1px solid var(--linie);border-radius:12px;padding:20px}
.stufe h3{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--teal);font-family:'Inter',sans-serif;font-weight:600;margin-bottom:12px}
.pfeil{display:flex;align-items:center;justify-content:center;color:var(--teal);font-size:22px}
.stufe label{display:flex;justify-content:space-between;gap:10px;font-size:14px;color:var(--leise);margin:12px 0 6px}
.stufe label:first-of-type{margin-top:0}
.stufe output{color:#fff;font-weight:600;font-variant-numeric:tabular-nums}
.stufe input[type=range]{width:100%;min-height:40px;accent-color:var(--teal)}
.stufe select,.stufe input[type=number]{width:100%;min-height:44px;border:1.5px solid var(--linie);border-radius:8px;padding:8px 12px;font:inherit;font-size:16px;background:var(--nacht);color:#fff}
.gross{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-size:42px;line-height:1.05;font-weight:700;color:#fff;font-variant-numeric:tabular-nums}
.gross-klein{display:block;font-size:13px;color:var(--leise);margin-top:6px}
.zeitreihe{display:grid;gap:8px;margin-top:14px}
.zeitreihe div{display:flex;justify-content:space-between;gap:12px;border-top:1px solid var(--linie);padding-top:8px;font-size:14.5px;color:var(--leise)}
.zeitreihe b{color:#fff;font-family:'Plus Jakarta Sans',sans-serif;font-variant-numeric:tabular-nums;text-align:right}
.rechner-fuss{margin-top:16px;font-size:13.5px;color:var(--leise);max-width:780px}
.rechner-fuss a{font-weight:600}
/* Inhalt */
.block{padding:60px 0;border-bottom:1px solid var(--linie)}
.block h2{font-size:clamp(24px,3vw,34px);line-height:1.15;letter-spacing:-.02em;color:#fff;max-width:760px}
.block p{color:#cfe1e0}
.text{columns:2;column-gap:44px;margin-top:24px}
.text p{break-inside:avoid;margin-bottom:14px}
.text p:last-child{margin-bottom:0}
.tabelle{margin-top:26px;border:1px solid var(--linie);border-radius:12px;overflow:hidden}
.zeilen{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.5fr) minmax(0,1fr);}
.zeilen>*{padding:15px 18px;border-top:1px solid var(--linie);font-size:15px}
.zeilen>.kopfz{border-top:0;background:var(--platte);font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--teal);font-weight:600}
.zeilen>.lage{font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;color:#fff;background:rgba(18,57,62,.55)}
.zeilen>.fenster{color:var(--leise)}
.zeitstrahl{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;margin-top:26px;border-radius:12px;overflow:hidden;border:1px solid var(--linie)}
.zeitstrahl div{padding:16px 16px 18px;background:var(--platte);border-right:1px solid var(--linie)}
.zeitstrahl div:last-child{border-right:0}
.zeitstrahl div:nth-child(2){background:#0f3236}
.zeitstrahl b{display:block;font-family:'Plus Jakarta Sans',sans-serif;color:#fff;font-size:15.5px;margin-bottom:4px}
.zeitstrahl span{font-size:14px;color:var(--leise)}
.bsp{margin-top:26px;display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px 26px;align-items:center;background:var(--platte);border:1px solid var(--linie);border-radius:12px;padding:22px 26px}
.bsp .zahl{font-family:'Plus Jakarta Sans',sans-serif;font-size:40px;font-weight:700;color:#fff;line-height:1.05;font-variant-numeric:tabular-nums}
.bsp .zahl small{display:block;font-family:'Inter',sans-serif;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--teal);font-weight:600;margin-bottom:4px}
.bsp p{margin:0}
.bsp .rechenhinweis{grid-column:1/-1;font-size:13px;color:var(--leise)}
.bsp .zahl{font-size:clamp(19px,4.6vw,26px);line-height:1.25}
.bsp .zahl .brutto{color:var(--teal)}
.zeitreihe .brutto{display:flex}
.zeitreihe .brutto span,.zeitreihe .brutto b{color:var(--teal);font-weight:700}
.cc-vn{margin-top:34px}
.cc-vn h3{font-size:16px;color:#fff}
.cc-vn-bilder{display:grid;grid-template-columns:1fr 1fr;gap:10px;max-width:560px;margin-top:10px}
.cc-vn figure{position:relative;border-radius:10px;overflow:hidden;aspect-ratio:3/4}
.cc-vn img{width:100%;height:100%;object-fit:cover}
.cc-vn figcaption{position:absolute;left:8px;top:8px;background:rgba(8,35,38,.88);color:#fff;font-size:12px;padding:3px 10px;border-radius:999px}
.fragen{margin-top:22px;max-width:840px}
.fragen details{border-top:1px solid var(--linie);padding:15px 0}
.fragen details:last-of-type{border-bottom:1px solid var(--linie)}
.fragen summary{cursor:pointer;font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;font-size:17px;color:#fff;list-style:none;display:flex;justify-content:space-between;gap:20px;min-height:32px}
.fragen summary::-webkit-details-marker{display:none}
.fragen summary::after{content:"+";color:var(--teal);font-size:22px;line-height:1}
.fragen details[open] summary::after{content:"–"}
.fragen p{margin-top:8px;color:var(--leise)}
.gebiet{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:32px;margin-top:24px;align-items:start}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips span{border:1px solid var(--linie);border-radius:999px;padding:5px 13px;font-size:13.5px;color:#d7e8e7}
.klein{font-size:14px;color:var(--leise);margin-top:14px}
.mehr{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.mehr a{font-size:13.5px;text-decoration:none;border:1px solid var(--linie);border-radius:999px;padding:8px 13px;color:#d7e8e7}
.mehr a:hover{border-color:var(--teal)}
.cc-map{border-radius:12px;overflow:hidden;border:1px solid var(--linie)}
.abschluss{padding:60px 0 70px}
.cc-kontakt{background:var(--papier);color:var(--tinte);border-radius:18px;padding:34px;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:28px;align-items:center}
.cc-kontakt p{color:#3a5254;margin:8px 0 18px}
.cc-kontakt ul{list-style:none;display:grid;gap:8px;font-size:15px;color:#2c4244}
.cc-kontakt a{color:#0a5b61}
.cc-kontakt h2{color:var(--tinte)}
.cc-knopf{display:inline-flex;align-items:center;min-height:44px;padding:0 22px;border-radius:999px;background:#0d2f33;color:#fff!important;font-weight:700;text-decoration:none}
@media (max-width:980px){.stufen{grid-template-columns:1fr;gap:0}.pfeil{transform:rotate(90deg);height:34px}}
@media (max-width:860px){.text{columns:1}.zeitstrahl{grid-template-columns:1fr 1fr}.zeitstrahl div:nth-child(2){border-right:0}.zeitstrahl div:nth-child(-n+2){border-bottom:1px solid var(--linie)}.gebiet,.cc-kontakt{grid-template-columns:1fr}}
@media (max-width:700px){.zeilen{grid-template-columns:1fr}.zeilen>.kopfz{display:none}.zeilen>*{padding:10px 16px;border-top:0}.zeilen>.lage{border-top:1px solid var(--linie);padding-top:14px}.zeilen>.fenster:last-child{padding-bottom:14px}.bsp{grid-template-columns:1fr}.cc-kontakt{padding:24px}}
@media (max-width:640px){.huelle{padding:0 16px}.zeitstrahl{grid-template-columns:1fr}.zeitstrahl div{border-right:0;border-bottom:1px solid var(--linie)}.zeitstrahl div:last-child{border-bottom:0}}
"""

SKRIPT = r"""
(function () {
  var f = document.getElementById('bform');
  if (!f) return;
  var SATZ = 32, MIN = 280, WOCHEN = 4.33, LEIST = 120, MAXQM = 600, BEANSPR = {normal: 1, hoch: 1.3, sehr_hoch: 1.6};
  var de = function (n, d) { return n.toLocaleString('de-DE', {minimumFractionDigits: d || 0, maximumFractionDigits: d || 0}); };
  var br = function (n) { return de(Math.round(n * 119 / 100)); };  // inkl. 19 % MwSt.
  function viertel(h) { return Math.max(1, Math.floor(h * 4 + 0.5) / 4); }
  function r10(x) { return Math.floor(x / 10 + 0.5) * 10; }
  function rechne() {
    var ap = Math.max(1, Math.min(300, Math.round(+f.elements.ap.value || 1))), je = +f.elements.je.value, takt = +f.elements.takt.value;
    var qm = ap * je, bf = BEANSPR[f.elements.bean.value] || 1;
    document.getElementById('b-ap-aus').textContent = ap;
    document.getElementById('b-je-aus').textContent = je + ' m²';
    document.getElementById('b-qm').textContent = de(qm) + ' m²';
    document.getElementById('b-qm-klein').textContent = ap + ' × ' + je + ' m² Arbeitsplatz, Flure, Küche und Sanitär eingerechnet';
    if (qm >= MAXQM) {
      ['b-std', 'b-einsatz', 'b-woche', 'b-monat', 'b-brutto'].forEach(function (id) { document.getElementById(id).textContent = '–'; });
      document.getElementById('b-mindest').textContent = 'Ab 600 m² erstellen wir ein individuelles Angebot nach Besichtigung.';
      return;
    }
    var std = viertel(0.5 + qm / LEIST * bf), roh = std * takt * WOCHEN * SATZ, u = r10(roh * 0.9), o = r10(roh * 1.15), nur = o < MIN;
    document.getElementById('b-std').textContent = de(std, 2) + ' Std.';
    document.getElementById('b-einsatz').textContent = de(std * SATZ, 0) + ' / ' + br(std * SATZ) + ' €';
    document.getElementById('b-woche').textContent = de(std * takt, 2) + ' Std.';
    document.getElementById('b-monat').textContent = nur ? '280 € (Mindestpreis)' : de(Math.max(MIN, u)) + '–' + de(o) + ' €';
    document.getElementById('b-brutto').textContent = nur ? '333,20 €' : br(Math.max(MIN, u)) + '–' + br(o) + ' €';
    document.getElementById('b-mindest').textContent = nur ? 'Hier gilt unser Mindestpreis im Monat.' : 'bei ' + takt + '× pro Woche';
  }
  f.addEventListener('input', rechne); f.addEventListener('change', rechne);
  rechne();
})();
"""


def _vn(ort):
    roh = vorher_nachher(LK, 2).split("\n")
    wahl = roh[(ORT_REIHENFOLGE.index(ort) + 1) % 2] if roh else ""
    return re.sub(r"<p>.*?</p>", "", wahl, flags=re.S)


def render(ort):
    i, o, l = INHALT[ort], ORTE[ort], LEISTUNGEN[LK]
    b = i["beispiel"]
    qm = b["ap"] * b["m2_je"]
    bsp = beispiel_unterhalt(qm, "buero", b["takt"], b.get("beanspruchung", "normal"))
    assert not bsp["zu_gross"], f"{ort}: Beispiel über 600 m²"
    om = i["ortsmodul"]
    d = km_buero(ort)
    bean_opt = "".join(f'<option value="{v}"{" selected" if v == b.get("beanspruchung", "normal") else ""}>{t}</option>' for v, t in (
        ("normal", "Normal"), ("hoch", "Hoch: Gastronomie, Bar, Fitness, viel Publikum"), ("sehr_hoch", "Sehr hoch: stark verschmutzt")))
    takt_opt = "".join(f'<option value="{v}"{" selected" if v == b["takt"] else ""}>{t}</option>'
                       for v, t in ((1, "1× pro Woche"), (2, "2× pro Woche"), (3, "3× pro Woche"), (5, "5× (werktäglich)")))
    teile = [
        kopf(LK, ort, i["titel"], i["meta"], CSS, i["fragen"], bild=None,
             extra_schema={"offers": {"@type": "Offer", "priceSpecification": {"@type": "UnitPriceSpecification", "price": STUNDE["unterhalt"],
                                                                              "priceCurrency": "EUR", "unitCode": "HUR", "valueAddedTaxIncluded": False}}}),
        nav("#a7c4c2"),
        '<main id="main">',
        f'<section class="kopf"><div class="huelle"><p class="marke">Büroreinigung · {e(o["name"])}</p><h1>{i["h1"]}</h1>'
        f'<p class="unter">{e(i["einstieg"])}</p>{hauptseite_hinweis(LK, ort)}</div></section>',
        # Kurzrechner
        '<section class="rechner-band" id="rechner"><div class="huelle"><h2>Vom Arbeitsplatz zur Reinigungszeit</h2>'
        '<form class="stufen" id="bform" onsubmit="return false" aria-label="Kurzrechner Büroreinigung">'
        '<div class="stufe"><h3>1 · Arbeitsplätze</h3>'
        f'<label for="b-ap">Anzahl <output id="b-ap-aus">{b["ap"]}</output></label>'
        f'<input id="b-ap" name="ap" type="range" min="1" max="120" value="{b["ap"]}">'
        '<label for="b-takt">Einsätze</label>'
        f'<select id="b-takt" name="takt">{takt_opt}</select>'
        '<label for="b-bean">Beanspruchung</label>'
        f'<select id="b-bean" name="bean">{bean_opt}</select></div>'
        '<div class="pfeil" aria-hidden="true">&rarr;</div>'
        '<div class="stufe"><h3>2 · Fläche</h3>'
        f'<label for="b-je">Je Arbeitsplatz <output id="b-je-aus">{b["m2_je"]} m²</output></label>'
        f'<input id="b-je" name="je" type="range" min="8" max="25" value="{b["m2_je"]}">'
        f'<span class="gross" id="b-qm">{qm} m²</span><span class="gross-klein" id="b-qm-klein"></span></div>'
        '<div class="pfeil" aria-hidden="true">&rarr;</div>'
        '<div class="stufe" aria-live="polite"><h3>3 · Zeit und Preis</h3>'
        '<span class="gross" id="b-std">–</span><span class="gross-klein">je Einsatz, inklusive Vorbereitung und Wege im Objekt</span>'
        '<div class="zeitreihe"><div><span>Pro Einsatz netto / inkl. MwSt.</span><b id="b-einsatz">–</b></div>'
        '<div><span>Pro Woche</span><b id="b-woche">–</b></div>'
        '<div><span>Pro Monat netto</span><b id="b-monat">–</b></div>'
        '<div class="brutto"><span>Pro Monat inkl. MwSt.</span><b id="b-brutto">–</b></div></div>'
        '<span class="gross-klein" id="b-mindest"></span></div></form>'
        '<p class="rechner-fuss">Der Wert je Arbeitsplatz ist Ihre Annahme, kein Normwert. Gerechnet wird mit 120 m² pro Stunde plus einer halben Stunde je Einsatz für Vorbereitung und Wege im Objekt, zu 32 € netto. '
        f'{e(RECHEN_HINWEIS)} '
        f'<a href="../?quelle={LK}-{ort}#kontakt">Verbindliches Angebot anfragen</a></p></div></section>',
        # Ort
        f'<section class="block"><div class="huelle"><h2>{e(i["lokal_titel"])}</h2><div class="text">'
        + "".join(f"<p>{e(x)}</p>" for x in i["lokal"]) + "</div></div></section>",
        # Bürolagen
        f'<section class="block"><div class="huelle"><h2>{e(om["titel"])}</h2><div class="tabelle zeilen">'
        '<span class="kopfz">Lage</span><span class="kopfz">Typisches Büro</span><span class="kopfz">Unser Vorschlag</span>'
        + "".join(f'<span class="lage">{e(n)}</span><span class="fenster">{e(t)}</span><span class="fenster">{e(z)}</span>' for n, t, z in om["lagen"])
        + "</div></div></section>",
        # Worauf es ankommt
        '<section class="block"><div class="huelle"><h2>Worauf es hier ankommt</h2><div class="text">'
        + "".join(f"<p>{e(x)}</p>" for x in i["achten"]) + "</div></div></section>",
        # Zeitfenster + Beispiel
        f'<section class="block"><div class="huelle"><h2>{e(i["beispiel_titel"])}</h2>'
        f'<div class="bsp"><div class="zahl"><small>Rechenbeispiel</small>{e(bsp["monat_txt"])}<span class="brutto">{bsp["monat_brutto"]} inkl. MwSt.</span></div>'
        + f'<p>{e(b["text"])} Das ergibt {e(bsp["satz"])}</p><p class="rechenhinweis">{e(RECHEN_HINWEIS)}</p></div>'
        '<div class="zeitstrahl">'
        '<div><b>Vor Arbeitsbeginn</b><span>Die Räume sind fertig, wenn das Team kommt.</span></div>'
        '<div><b>Am Abend</b><span>Nach Feierabend, ohne Zuschlag.</span></div>'
        '<div><b>Samstag</b><span>Ohne Zuschlag.</span></div>'
        '<div><b>Nachts, Sonn- und Feiertag</b><span>Mit Zuschlag, die Höhe nennen wir im Angebot.</span></div></div></div></section>',
        # Fragen
        f'<section class="block"><div class="huelle"><h2>{e(i["fragen_titel"])}</h2><div class="fragen">{fragen_html(i["fragen"])}</div>'
        + _vn(ort) + "</div></section>",
        # Gebiet
        f'<section class="block"><div class="huelle"><h2>{e(i["gebiet_titel"])}</h2><div class="gebiet"><div><div class="chips">'
        + gebiet_chips(ort, i["stadtteile"])
        + f'</div><p class="klein">{nachbar_links(LK, ort)}</p><div class="mehr">{weitere_leistungen(LK, ort)}</div>'
        f'<p class="klein">{d} km Luftlinie von unserem Büro in Köln-Rath/Heumar.</p></div>{karte(ort)}</div></div></section>',
        f'<section class="abschluss"><div class="huelle">{kontakt(LK, ort, i["kontakt_titel"], i.get("kontakt_text"))}</div></section>',
        "</main>",
        fuss(eigenes_skript=SKRIPT),
    ]
    return "\n".join(teile)
