"""Teppichreinigung je Ort (Umbau 01.12.2026). Design: Textil-Dunkelblau mit Webmuster, Signatur = Fleckenkarte.
Rechenmodell wie standorte/rechner.js (teppich): Arbeitszeit = max(1, Fläche / 40 m² je Std. × Flecken 1 | 1,3),
Trocknung ca. 4–6 Std. Keine Preise, das Angebot richtet sich nach Fläche und Verschmutzung.
Texte: inhalte/teppichreinigung.py.
"""
import json

from seiten.gemeinsam import (ORTE, LEISTUNGEN, ORT_REIHENFOLGE, e, zahl, kopf, nav, fragen_html, kontakt, karte,
                              nachbar_links, weitere_leistungen, fuss, km_buero, pruefe_inhalt)
from seiten.gemeinsam import RECHEN_HINWEIS
from inhalte.teppichreinigung import INHALT

LK = "teppichreinigung"
pruefe_inhalt(LK, INHALT)

# Allgemein bekannte, vorsichtig formulierte Hinweise. Keine Wundermittel, keine Markennamen.
FLECKEN = {
    "laufstrassen": {
        "name": "Laufstraßen",
        "ursache": "Sohlen reiben Staub und Feinsand in die Fasern, am stärksten an Eingängen und Durchgängen.",
        "schritte": ["Gründlich absaugen, damit loser Sand nicht in die Reinigungslösung gerät.",
                     "Reiniger auftragen und kurz einwirken lassen.",
                     "Mit Sprühextraktion durchspülen und den Schmutz samt Wasser absaugen."],
        "grenze": "Die Bahn wird deutlich heller. Eine plattgetretene Faser richtet sich nicht in jedem Fall wieder auf.",
    },
    "kaffee": {
        "name": "Kaffee",
        "ursache": "Das Getränk zieht schnell in die Faser, bei Milch kann ein Geruch zurückbleiben.",
        "schritte": ["Frische Flüssigkeit abtupfen, nicht reiben.",
                     "Passenden Fleckenreiniger auf einer kleinen Stelle testen, dann auftragen.",
                     "Mit Sprühextraktion nachspülen, bis nichts mehr ausgewaschen wird."],
        "grenze": "Ein alter Fleck lässt sich manchmal nur aufhellen, ein heller Rand kann bleiben.",
    },
    "rotwein": {
        "name": "Rotwein",
        "ursache": "Farbstoffe sitzen tief, besonders in hellen Teppichböden aus Kunstfaser oder Wolle.",
        "schritte": ["Möglichst früh mit einem saugfähigen Tuch aufnehmen.",
                     "Reiniger je nach Fasermaterial wählen und erst an einer Probestelle prüfen.",
                     "Mehrfach mit Sprühextraktion behandeln und zwischendurch kontrollieren."],
        "grenze": "Wie viel Farbe herausgeht, hängt von Alter und Material ab. Wir sagen es nach der Probe.",
    },
    "kaugummi": {
        "name": "Kaugummi",
        "ursache": "Die Masse klebt an den Faserspitzen und zieht beim Entfernen Fasern mit.",
        "schritte": ["Mit Kälte aushärten, damit sich die Masse brechen lässt.",
                     "Vorsichtig abheben, ohne an der Faser zu ziehen.",
                     "Klebrige Reste mit geeignetem Mittel lösen, danach die Stelle nachreinigen."],
        "grenze": "Bei dicht gewebten Flächen geht es meist gut, bei langen Fasern kann eine Stelle sichtbar bleiben.",
    },
    "wasserraender": {
        "name": "Wasserränder",
        "ursache": "Beim Trocknen wandert Schmutz aus der Tiefe nach oben und sammelt sich am Rand der nassen Stelle.",
        "schritte": ["Die Stelle nicht nur punktuell behandeln, sondern bis zur nächsten Kante.",
                     "Gleichmäßig durchfeuchten und Schmutz mit Sprühextraktion absaugen.",
                     "Gut trocknen lassen, bei Bedarf lüften."],
        "grenze": "Nach einem Wasserschaden kann der Untergrund nass sein. Das klären wir vor der Reinigung.",
    },
    "fett": {
        "name": "Fett und Öl",
        "ursache": "Fett bindet Staub und lässt Stellen dunkel erscheinen, häufig dort, wo Schuhe Spuren hereintragen.",
        "schritte": ["Überschüssiges Fett mit saugfähigem Material aufnehmen.",
                     "Fettlösenden Reiniger an einer Probestelle testen, dann vorsichtig auftragen.",
                     "Mit Sprühextraktion ausspülen, damit kein Reinigerfilm bleibt."],
        "grenze": "Alte Fettflecken brauchen oft mehrere Durchgänge. Ein Restschatten ist möglich.",
    },
    "tinte": {
        "name": "Tinte und Stift",
        "ursache": "Farbstoffe verteilen sich beim Reiben leicht in die Umgebung des Flecks.",
        "schritte": ["Nicht reiben, sondern von außen nach innen tupfen.",
                     "Geeignetes Mittel punktuell an einer Probestelle prüfen.",
                     "Behandelte Stelle mit Sprühextraktion nachspülen."],
        "grenze": "Manche Farben lassen sich nur abschwächen. Das sagen wir vorher ehrlich.",
    },
}
FLECK_REIHE = list(FLECKEN)

CSS = """
:root{--nacht:#0c1830;--tief:#112347;--karte:#183060;--linie:#2c4678;--creme:#f2eee4;--tinte:#13203a;--leise:#53607a;--hell:#e8edf6;--blass:#a8b8d6;--garn:#e2c58a;--teal:#00C5C4;--cl:#d5d0c2}
body{background:var(--nacht);color:var(--hell)}
a{color:var(--garn)}
.huelle{max-width:1120px;margin:0 auto;padding:0 22px}
.gewebe{background-image:repeating-linear-gradient(0deg,rgba(255,255,255,.035) 0 2px,transparent 2px 7px),repeating-linear-gradient(90deg,rgba(255,255,255,.03) 0 2px,transparent 2px 7px)}
/* Kopf */
.kopf{padding:30px 0 56px}
.kopf-raster{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,.7fr);gap:48px;align-items:center}
.marke{font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--garn)}
h1{font-size:clamp(30px,4.8vw,52px);line-height:1.07;letter-spacing:-.025em;margin-top:14px;color:#fff}
h1 span{display:block;font-weight:500;color:var(--blass);font-size:.52em;line-height:1.3;letter-spacing:-.01em;margin-top:14px}
.unter{margin-top:18px;font-size:18px;color:#cdd7ea;max-width:640px}
.knoepfe{display:flex;flex-wrap:wrap;gap:12px;margin-top:26px}
.knopf{display:inline-flex;align-items:center;min-height:46px;padding:12px 22px;border-radius:8px;font-weight:600;font-size:15px;text-decoration:none;border:1.5px solid var(--garn);color:var(--garn)}
.knopf-haupt{background:var(--garn);color:#1b1608}
.knopf:hover{background:#fff;color:#0c1830;border-color:#fff}
.fakten{display:flex;flex-wrap:wrap;gap:10px 28px;margin-top:28px;font-size:14px;color:var(--blass);list-style:none}
.fakten b{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-size:19px;color:#fff;font-weight:700}
.foto{margin:0;border:1px solid var(--linie);border-radius:6px;padding:8px;background:var(--tief)}
.foto img{width:100%;height:360px;object-fit:cover;border-radius:3px}
.foto figcaption{font-size:12.5px;color:var(--blass);padding:8px 4px 2px}
/* Fleckenkarte */
.werk{background:var(--tief);border-top:1px solid var(--linie);border-bottom:1px solid var(--linie);padding:60px 0}
h2{font-size:clamp(25px,3.2vw,36px);line-height:1.14;letter-spacing:-.02em;max-width:760px;color:#fff}
h3{font-size:19px;line-height:1.3}
.lead{margin-top:10px;color:var(--blass);max-width:620px}
.karte-raster{display:grid;grid-template-columns:minmax(0,.42fr) minmax(0,1fr);gap:26px;margin-top:28px;align-items:stretch}
fieldset.arten{border:0;display:grid;gap:8px;align-content:start}
fieldset.arten legend{font-size:12.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--garn);margin-bottom:10px;font-weight:600}
.art{display:block;position:relative}
.art input{position:absolute;left:0;top:0;width:1px;height:1px;opacity:0;margin:0;-webkit-appearance:none;appearance:none}
.art span{display:flex;align-items:center;gap:12px;min-height:46px;padding:10px 14px;border:1px solid var(--linie);border-radius:6px;background:var(--nacht);font-weight:600;font-size:15.5px}
.art span::before{content:"";width:14px;height:14px;border-radius:50%;border:2px solid var(--blass);flex:none}
.art input:checked + span{background:var(--garn);color:#1b1608;border-color:var(--garn)}
.art input:checked + span::before{background:#1b1608;border-color:#1b1608}
.art input:focus-visible + span{outline:3px solid var(--teal);outline-offset:2px}
.fleckkarte{background:var(--creme);color:var(--tinte);border-radius:8px;padding:28px 30px;border-left:8px solid var(--garn)}
.fleckkarte h3{font-size:26px;color:var(--tinte)}
.fleckkarte .wb{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#6a5524;font-weight:700;margin-top:18px}
.fleckkarte p{margin-top:4px;color:#2a3752}
.fleckkarte ol{margin:6px 0 0 22px;display:grid;gap:6px;color:#2a3752}
.ortshinweis{margin-top:14px;font-size:14.5px;color:var(--blass);max-width:760px}
.zeit{margin-top:28px;display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.6fr);gap:0;border:1px solid var(--linie);border-radius:8px;overflow:hidden;background:var(--nacht)}
.zeit form{padding:20px 22px;display:grid;gap:14px;border-right:1px solid var(--linie);align-content:start}
.zeit label{display:block;font-size:13.5px;color:var(--blass);margin-bottom:6px}
.zeit input,.zeit select{width:100%;min-height:44px;border:1.5px solid var(--linie);border-radius:6px;padding:9px 12px;font:inherit;font-size:16px;background:var(--tief);color:#fff}
.zeit-aus{padding:20px 22px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;align-content:center}
.zeit-aus div{border-top:3px solid var(--garn);padding-top:10px}
.zeit-aus span{display:block;font-size:12.5px;color:var(--blass)}
.zeit-aus b{font-family:'Plus Jakarta Sans',sans-serif;font-size:26px;color:#fff;font-variant-numeric:tabular-nums;line-height:1.2}
.annahme{font-size:13px;color:var(--blass);margin-top:12px}
/* Helle Bänder */
.hell{background:var(--creme);color:var(--tinte);padding:64px 0}
.hell h2{color:var(--tinte)}
.hell a{color:#0f3c78}
.bestand{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;margin-top:28px;align-items:start}
.bestand p{color:#2a3752}
.bestand p + p{margin-top:12px}
.weg{display:flex;gap:12px;align-items:baseline;margin-top:20px;font-size:14px;color:var(--leise)}
.weg b{font-family:'Plus Jakarta Sans',sans-serif;font-size:26px;color:#0f3c78}
.liste{list-style:none;display:grid;gap:0;border-top:2px solid var(--tinte)}
.liste li{padding:16px 0 16px 46px;border-bottom:1px solid var(--cl);position:relative}
.liste li::before{content:"";position:absolute;left:0;top:19px;width:30px;height:30px;border-radius:3px;background:var(--nacht);background-image:repeating-linear-gradient(45deg,rgba(226,197,138,.7) 0 2px,transparent 2px 6px)}
.liste b{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-size:17px}
.liste span{font-size:15px;color:#3b4967}
/* Beispiel */
.beispiel{padding:60px 0;background:var(--nacht)}
.bahn{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;margin-top:28px;border:1px solid var(--linie);border-radius:8px;overflow:hidden}
.bahn div{padding:18px 20px;border-right:1px solid var(--linie);background:var(--tief)}
.bahn div:last-child{border-right:0}
.bahn span{display:block;font-size:12.5px;color:var(--blass)}
.bahn b{display:block;font-family:'Plus Jakarta Sans',sans-serif;font-size:24px;color:#fff;line-height:1.25;margin-top:2px}
.beispiel p.text{margin-top:18px;max-width:780px;color:#cdd7ea}
.ablauf{list-style:none;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:0;margin-top:36px;counter-reset:s}
.ablauf li{counter-increment:s;padding:16px 14px 0 0;border-top:3px solid var(--garn);font-size:14.5px;color:var(--hell)}
.ablauf li::before{content:counter(s);display:block;font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;font-size:22px;color:var(--garn)}
/* Fragen */
.fragen-raster{display:grid;grid-template-columns:minmax(0,.7fr) minmax(0,1.3fr);gap:44px;align-items:start}
.fragen details{border-top:1px solid var(--tinte);padding:16px 0}
.fragen details:last-child{border-bottom:1px solid var(--tinte)}
.fragen summary{cursor:pointer;font-family:'Plus Jakarta Sans',sans-serif;font-weight:600;font-size:17px;list-style:none;display:flex;justify-content:space-between;gap:18px;min-height:40px;align-items:center}
.fragen summary::-webkit-details-marker{display:none}
.fragen summary::after{content:"+";font-size:24px;line-height:1;color:#0f3c78}
.fragen details[open] summary::after{content:"–"}
.fragen p{margin-top:8px;color:#3b4967}
/* Gebiet */
.gebiet{padding:60px 0 20px}
.gebiet-raster{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:30px;margin-top:24px;align-items:start}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips span{background:var(--tief);border:1px solid var(--linie);border-radius:4px;padding:5px 12px;font-size:13.5px}
.klein{font-size:14px;color:var(--blass);margin-top:14px}
.mehr{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.mehr a{display:inline-flex;align-items:center;min-height:40px;font-size:13.5px;text-decoration:none;border:1px solid var(--linie);border-radius:4px;padding:6px 12px;color:var(--hell)}
.mehr a:hover{border-color:var(--garn)}
.cc-map{border-radius:8px;overflow:hidden;border:1px solid var(--linie)}
.schluss{padding:40px 0 70px}
.cc-kontakt{background:var(--creme);color:var(--tinte);border-radius:8px;padding:32px;display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:28px;align-items:center;border-top:8px solid var(--garn)}
.cc-kontakt p{color:#2a3752;margin:8px 0 18px}
.cc-kontakt h2{color:var(--tinte)}
.cc-kontakt ul{list-style:none;display:grid;gap:8px;font-size:15px}
.cc-kontakt a{color:#0f3c78}
.cc-knopf{display:inline-flex;align-items:center;min-height:46px;padding:12px 22px;border-radius:8px;background:var(--nacht);color:#fff!important;font-weight:700;text-decoration:none}
.cc-fuss{margin-top:0}
@media (max-width:900px){.kopf-raster{grid-template-columns:1fr}.foto img{height:240px}.ablauf{grid-template-columns:1fr 1fr}.bahn{grid-template-columns:1fr 1fr}.bahn div:nth-child(2){border-right:0}.bahn div:nth-child(-n+2){border-bottom:1px solid var(--linie)}}
@media (max-width:760px){.karte-raster,.bestand,.fragen-raster,.gebiet-raster,.cc-kontakt,.zeit{grid-template-columns:1fr}.zeit form{border-right:0;border-bottom:1px solid var(--linie)}.zeit-aus{grid-template-columns:1fr}.fleckkarte{padding:22px 20px}.cc-kontakt{padding:24px 20px}}
"""

SKRIPT = r"""
(function () {
  var FLECKEN = __DATA__;
  var form = document.getElementById('fk-form'), karte = document.getElementById('fk-karte'), z = document.getElementById('fk-zeit');
  if (!form || !z) return;
  function zeig(k) {
    var d = FLECKEN[k]; if (!d) return;
    while (karte.firstChild) karte.removeChild(karte.firstChild);
    function t(tag, txt, cls) { var x = document.createElement(tag); x.textContent = txt; if (cls) x.className = cls; karte.appendChild(x); return x; }
    t('h3', d.name); t('p', 'Woran es liegt', 'wb'); t('p', d.ursache);
    t('p', 'Verfahren in Worten', 'wb');
    var ol = document.createElement('ol');
    d.schritte.forEach(function (s) { var li = document.createElement('li'); li.textContent = s; ol.appendChild(li); });
    karte.appendChild(ol);
    t('p', 'Grenzen', 'wb'); t('p', d.grenze);
  }
  function fmt(n) { return n.toLocaleString('de-DE', { minimumFractionDigits: 1, maximumFractionDigits: 1 }); }
  function rechne() {
    var fl = parseFloat(z.elements.flaeche.value); if (!(fl >= 5)) fl = 5; if (fl > 10000) fl = 10000;
    var h = Math.max(1, fl / 40 * parseFloat(z.elements.flecken.value));
    document.getElementById('zt-arbeit').textContent = 'ca. ' + fmt(h) + ' Std.';
  }
  form.addEventListener('change', function (ev) { if (ev.target && ev.target.name === 'fleck') zeig(ev.target.value); });
  z.addEventListener('input', rechne); z.addEventListener('change', rechne); z.addEventListener('submit', function (ev) { ev.preventDefault(); });
  rechne();
})();
"""


def arbeitszeit(flaeche, viele):
    return max(1, flaeche / 40 * (1.3 if viele else 1))


def fmt1(x):
    return f"{x:.1f}".replace(".", ",")


def karte_html(key):
    d = FLECKEN[key]
    return (f'<h3>{e(d["name"])}</h3><p class="wb">Woran es liegt</p><p>{e(d["ursache"])}</p>'
            f'<p class="wb">Verfahren in Worten</p><ol>' + "".join(f"<li>{e(s)}</li>" for s in d["schritte"]) + "</ol>"
            f'<p class="wb">Grenzen</p><p>{e(d["grenze"])}</p>')


def render(ort):
    i, o, l = INHALT[ort], ORTE[ort], LEISTUNGEN[LK]
    b = i["beispiel"]
    viele = b["flecken"] == "viele"
    h = arbeitszeit(b["flaeche"], viele)
    d = km_buero(ort)
    start = b["fleck"]
    om = i["ortsmodul"]
    arten = "".join(
        f'<label class="art"><input type="radio" name="fleck" value="{k}"{" checked" if k == start else ""}><span>{e(FLECKEN[k]["name"])}</span></label>'
        for k in FLECK_REIHE)
    default_h = arbeitszeit(80, False)
    teile = [
        kopf(LK, ort, i["titel"], i["meta"], CSS, i["fragen"], bild="teppichreinigung-verkaufsraum-koeln"),
        nav("#e8edf6"),
        '<main id="main">',
        f'<section class="kopf gewebe"><div class="huelle kopf-raster"><div><p class="marke">Teppichreinigung · {e(o["name"])}</p>'
        f'<h1>{i["h1"]}</h1><p class="unter">{e(i["einstieg"])}</p>'
        '<div class="knoepfe"><a class="knopf knopf-haupt" href="#fleckenkarte">Zur Fleckenkarte</a>'
        '<a class="knopf" href="tel:+4922195490625">0221 95490625</a></div>'
        '<ul class="fakten"><li><b>Sprühextraktion</b>tiefenwirksam</li><li><b>4 bis 6 Std.</b>Trocknung</li><li><b>nach Besichtigung</b>Angebot nach Fläche</li></ul></div>'
        '<figure class="foto"><img src="../images/teppichreinigung-verkaufsraum-koeln.webp" width="520" height="808" loading="lazy" '
        'alt="Mitarbeiter von Clean Connect saugt einen Teppichläufer im Verkaufsraum ab">'
        '<figcaption>Teppichläufer in einem Verkaufsraum in Köln</figcaption></figure></div></section>',
        # Fleckenkarte
        '<section class="werk" id="fleckenkarte" aria-labelledby="fk-titel"><div class="huelle">'
        '<h2 id="fk-titel">Fleckenkarte</h2><p class="lead">Fleckart wählen, Vorgehen lesen.</p>'
        f'<div class="karte-raster"><form id="fk-form" onsubmit="return false" aria-label="Fleckart wählen"><fieldset class="arten"><legend>Fleckart</legend>{arten}</fieldset></form>'
        f'<article class="fleckkarte" id="fk-karte" aria-live="polite">{karte_html(start)}</article></div>'
        f'<p class="ortshinweis">{e(b["fleck_hinweis"])}</p>'
        '<div class="zeit"><form id="fk-zeit" aria-label="Fläche für die Zeitschätzung">'
        '<div><label for="zt-flaeche">Teppichfläche in m²</label><input id="zt-flaeche" name="flaeche" type="number" inputmode="numeric" min="5" max="10000" value="80"></div>'
        '<div><label for="zt-flecken">Flecken</label><select id="zt-flecken" name="flecken"><option value="1">wenige</option><option value="1.3">viele, Laufstraßen</option></select></div></form>'
        f'<div class="zeit-aus" aria-live="polite"><div><span>Arbeitszeit</span><b id="zt-arbeit">ca. {fmt1(default_h)} Std.</b></div>'
        '<div><span>Trocknung</span><b>ca. 4–6 Std.</b></div><div><span>Begehbar</span><b>am selben Tag</b></div></div></div>'
        '<p class="annahme">Annahme: Sprühextraktion mit etwa 40 m² je Stunde. Das Angebot richtet sich nach Fläche und Verschmutzung.</p>'
        '</div></section>',
        # Bestand
        f'<section class="hell"><div class="huelle"><h2>{e(i["lokal_titel"])}</h2><div class="bestand"><div>'
        + "".join(f"<p>{e(x)}</p>" for x in i["lokal"])
        + f'<p class="weg"><b>{"Köln" if ort == "koeln" else str(d) + " km"}</b><span>{"Heimatstandort in Rath/Heumar" if ort == "koeln" else "Luftlinie bis zu unserem Büro in Rath/Heumar"}</span></p></div>'
        f'<div><h3 style="margin-bottom:12px">{e(om["titel"])}</h3><ul class="liste">'
        + "".join(f"<li><b>{e(n)}</b><span>{e(t)}</span></li>" for n, t in om["zeilen"])
        + "</ul></div></div></div></section>",
        # Beispiel + Ablauf
        f'<section class="beispiel gewebe"><div class="huelle"><h2>{e(i["beispiel_titel"])}</h2>'
        f'<div class="bahn"><div><span>Fläche</span><b>{zahl(b["flaeche"])} m²</b></div><div><span>Arbeitszeit</span><b>ca. {fmt1(h)} Std.</b></div>'
        '<div><span>Trocknung</span><b>ca. 4–6 Std.</b></div><div><span>Begehbar</span><b>am selben Tag</b></div></div>'
        f'<p class="text">{e(b["text"].replace("{std}", fmt1(h)))} {e(RECHEN_HINWEIS)}</p>'
        '<ol class="ablauf">' + "".join(f"<li>{e(s)}</li>" for s in l["ablauf"]) + "</ol></div></section>",
        # Fragen
        f'<section class="hell"><div class="huelle fragen-raster"><h2>{e(i["fragen_titel"])}</h2><div class="fragen">{fragen_html(i["fragen"])}</div></div></section>',
        # Gebiet
        f'<section class="gebiet"><div class="huelle"><h2>Teppichreinigung in ganz {e(o["name"])}</h2><div class="gebiet-raster"><div><div class="chips">'
        + "".join(f"<span>{e(s)}</span>" for s in i["stadtteile"])
        + f'</div><p class="klein">{nachbar_links(LK, ort)}</p><div class="mehr">{weitere_leistungen(LK, ort)}</div></div>{karte(ort)}</div></div></section>',
        f'<section class="schluss"><div class="huelle">{kontakt(LK, ort, i["kontakt_titel"])}</div></section>',
        "</main>",
        fuss(eigenes_skript=SKRIPT.replace("__DATA__", json.dumps(FLECKEN, ensure_ascii=False))),
    ]
    return "\n".join(teile)
