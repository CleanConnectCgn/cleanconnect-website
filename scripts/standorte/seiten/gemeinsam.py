"""Gemeinsame Bausteine für die neuen Standortseiten (Umbau ab 01.12.2026, Plan: docs/plan-umland-seiten.md).

Jede Leistung hat ein eigenes Modul seiten/<leistung>.py mit eigenem CSS und eigener render(ort)-Funktion,
die Texte stehen je Ort in inhalte/<leistung>.py. Hier steht nur, was auf allen Seiten gleich sein MUSS:
Kopf mit Schema, Navigation, Fuß, Kontakt, Fragen, Karte, Nachbarorte, Rechenmodell, Fakten.

Agenten ändern diese Datei nicht. Wünsche bitte an die Hauptsitzung melden.
"""
import html
import json
import math
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HIER))
sys.path.insert(0, os.path.dirname(os.path.dirname(HIER)))
from orte import ORTE, ORT_REIHENFOLGE, BUERO  # noqa: E402
from leistungen import LEISTUNGEN, LEISTUNG_REIHENFOLGE  # noqa: E402
from indextest import TESTGRUPPE  # noqa: E402
from praxis import PRAXIS  # noqa: E402
import bewertungen as BEW  # noqa: E402
from brutto import einzel, spanne_txt as brutto_spanne  # noqa: E402

BASE = "https://cleanconnect.de"
e = html.escape

# ---------------------------------------------------------------- Fakten (nur hier pflegen)
TELEFON = "0221 95490625"
TELEFON_LINK = "tel:+4922195490625"
MAIL = "service@cleanconnect.de"
ZEITEN = "Mo–Do 8–17, Fr 8–16, Sa 9–12 Uhr"
ADRESSE = "Forststraße 35, 51107 Köln"
STUNDE = {"unterhalt": 32, "grund": 38, "glas": 45, "hausmeister": 45}
MINDEST_MONAT = 280          # laufende Unterhalts-/Büroreinigung je Objekt
MINDEST_AUFTRAG = 150        # Grund- und Glasreinigung je Auftrag
TREPPENHAUS = (150, 300)     # € netto im Monat je Treppenhaus
LEISTUNG_M2 = {"buero": 120, "praxis": 100, "kita": 110, "laden": 130}   # m² pro Stunde
VORBEREITUNG_STD = 0.5       # je Einsatz für Vorbereitung und Wege im Objekt
BEANSPRUCHUNG = {"normal": 1.0, "hoch": 1.3, "sehr_hoch": 1.6}   # Faktor auf die Reinigungszeit
MAX_QM = 600                 # darüber kein Preis, individuelles Angebot nach Besichtigung
SPANNE_UNTEN, SPANNE_OBEN = 0.9, 1.15
RECHEN_HINWEIS = "Unverbindliche Annäherung. Den festen Preis nennen wir nach Besichtigung, Rücksprache oder anhand von Fotos."
AB_600_TEXT = "Ab 600 m² erstellen wir ein individuelles Angebot nach Besichtigung."
ZUSCHLAG_TEXT = "Zuschlag nur nachts sowie an Sonn- und Feiertagen, samstags und abends ohne Zuschlag. Die Höhe nennen wir im Angebot."
KUENDIGUNG_TEXT = "üblich 3 Monate Kündigungsfrist, auf Wunsch auch ohne Mindestlaufzeit oder länger"
WOCHEN = 4.33

# Köln-Hauptseiten statt Standortseite
AUSNAHMEN = {("bueroreinigung", "koeln"): "../bueroreinigung-koeln.html",
             ("unterhaltsreinigung", "koeln"): "../unterhaltsreinigung-koeln.html",
             ("treppenhausreinigung", "koeln"): "../treppenhausreinigung-koeln.html",
             ("winterdienst", "koeln"): "../winterdienst-koeln.html"}
HAUPTSEITE_TEXT = {
    "unterhaltsreinigung": "Dort stellen Sie Ihr Leistungsverzeichnis Position für Position selbst zusammen.",
    "bueroreinigung": "Dort zeichnen Sie Ihr Büro als Grundriss und sehen Reinigungszeit und Kosten.",
    "treppenhausreinigung": "Dort rechnen Sie Pauschale und Umlage je Wohnung für Ihr Haus aus.",
    "winterdienst": "Dort finden Sie unseren Muster-Einsatznachweis und wie Bereitschaft und Einsätze aufgebaut sind.",
}


# ---------------------------------------------------------------- kleine Helfer
def eur(n, nachkomma=False):
    if nachkomma:
        return f"{n:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") + " €"
    return f"{round(n):,}".replace(",", ".") + " €"


def zahl(n, stellen=0):
    s = f"{n:,.{stellen}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s


def url(lk, ort):
    """Relativer Link aus /standorte/ heraus."""
    return AUSNAHMEN.get((lk, ort), f"{lk}-{ort}.html")


def km(a, b):
    r = 6371
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dp, dl = p2 - p1, math.radians(b[1] - a[1])
    x = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(x))


def km_buero(ort):
    """Luftlinie Büro Köln-Rath/Heumar → Ortsmitte, gerundet."""
    return round(km(BUERO, ORTE[ort]["geo"]))


def nachbarn(ort, n=3):
    g = ORTE[ort]["geo"]
    return sorted([o for o in ORT_REIHENFOLGE if o != ort], key=lambda o: km(g, ORTE[o]["geo"]))[:n]


def r10(x):
    """Auf volle 10 € gerundet (kaufmännisch, wie Math.round im Browser)."""
    return int(x / 10 + 0.5) * 10


def viertel(x):
    """Auf Viertelstunden gerundet (kaufmännisch)."""
    return int(x * 4 + 0.5) / 4


def spanne(roh, mindest=MINDEST_MONAT):
    """Monatsbetrag als Spanne (unten ×0,9, oben ×1,15, je auf 10 € gerundet).
    Liefert (unten, oben, nur_mindest). Unten mindestens `mindest`; liegt oben darunter, gilt nur der Mindestpreis."""
    unten, oben = r10(roh * SPANNE_UNTEN), r10(roh * SPANNE_OBEN)
    if oben < mindest:
        return mindest, mindest, True
    return max(mindest, unten), oben, False


def spanne_txt(unten, oben):
    return f"{eur(unten).replace(' €', '')}–{eur(oben)}"


def inkl(unten, oben=None):
    """Derselbe Betrag mit 19 % MwSt. (Pflicht gegenüber Privatkunden und WEG): inkl(560, 720) -> „666–857 €“, inkl(150) -> „178,50 €“.
    Im Fließtext ergänzt scripts/brutto.py den Bruttopreis beim Schreiben von selbst."""
    return f"{einzel(unten)} €" if oben in (None, unten) else brutto_spanne(unten, oben)


def beispiel_unterhalt(qm, nutzung, takt, beanspruchung="normal"):
    """Rechenbeispiel Unterhalts-/Büroreinigung nach dem öffentlichen Modell (wie rechner.js), Regeln R1/R5.
    nutzung: buero | praxis | kita | laden; takt: Einsätze pro Woche; beanspruchung: normal | hoch | sehr_hoch.
    std = max(1, viertel(0,5 + qm / Leistung × Beanspruchung)); Monat = std × takt × 4,33 × 32 € als Spanne.
    Über 600 m² gibt es keinen Preis (zu_gross=True)."""
    if qm >= MAX_QM:
        return {"zu_gross": True, "satz": AB_600_TEXT, "monat": None, "unten": None, "oben": None, "mindest": False}
    std = max(1, viertel(VORBEREITUNG_STD + qm / LEISTUNG_M2[nutzung] * BEANSPRUCHUNG[beanspruchung]))
    roh = std * takt * WOCHEN * STUNDE["unterhalt"]
    unten, oben, mindest = spanne(roh)
    std_txt = zahl(std, 2).rstrip("0").rstrip(",")
    einsatz = round(std * STUNDE["unterhalt"])
    if mindest:
        monat_txt = (f"Bei {takt}× pro Woche ergäbe das weniger als unseren Mindestpreis, deshalb gelten "
                     f"{MINDEST_MONAT} € netto im Monat.")
    else:
        monat_txt = f"Bei {takt}× pro Woche sind das rund {spanne_txt(unten, oben)} netto im Monat."
    satz = (f"rund {std_txt} Stunden je Einsatz, also etwa {eur(einsatz)} netto pro Einsatz. "
            + monat_txt)
    return {"zu_gross": False, "std": std, "std_txt": std_txt, "einsatz": einsatz, "monat": roh, "unten": unten, "oben": oben,
            "mindest": mindest, "monat_txt": (f"{MINDEST_MONAT} € netto (Mindestpreis)" if mindest else f"{spanne_txt(unten, oben)} netto"),
            "monat_brutto": inkl(unten, oben), "satz": satz}


def beispiel_treppenhaus(etagen, takt_woechentlich=True, keller=False, wohnungen=None):
    """Pauschale (R3): min(300, max(150, (95 + Etagen × 25) × Turnus + Keller 20)); Turnus wöchentlich 1, zweiwöchentlich 0,6."""
    p = min(TREPPENHAUS[1], max(TREPPENHAUS[0], (95 + etagen * 25) * (1 if takt_woechentlich else 0.6) + (20 if keller else 0)))
    out = {"netto": round(p), "unten": max(TREPPENHAUS[0], r10(p * SPANNE_UNTEN)), "oben": min(TREPPENHAUS[1], r10(p * SPANNE_OBEN))}
    out["txt"] = spanne_txt(out["unten"], out["oben"])
    out["brutto_txt"] = inkl(out["unten"], out["oben"])
    if wohnungen:
        out["je_wohnung_brutto"] = round(p * 1.19 / wohnungen, 2)
    return out


def beispiel_stunden(stunden, art):
    """Grund- oder Glasreinigung (R2): Stunden × Satz als Spanne (×0,9 bis ×1,15, auf 10 € gerundet), mindestens 150 € je Auftrag.
    Gibt (unten, oben) zurück; sind beide gleich, gilt der Mindestauftrag."""
    roh = stunden * STUNDE[art]
    unten, oben, _ = spanne(roh, MINDEST_AUFTRAG)
    return unten, oben


# ---------------------------------------------------------------- Seitenteile
GRUND_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important;animation:none!important}}
body{font-family:'Inter',system-ui,sans-serif;line-height:1.65;-webkit-font-smoothing:antialiased;overflow-x:hidden}
img{max-width:100%;height:auto;display:block}
h1,h2,h3{font-family:'Plus Jakarta Sans',system-ui,sans-serif;overflow-wrap:break-word;-webkit-hyphens:auto;hyphens:auto}
.skip-link{position:absolute;left:-999px;top:8px;padding:10px 16px;border-radius:8px;font-weight:700;z-index:999;background:#00C5C4;color:#04201f}
.skip-link:focus{left:12px}
:focus-visible{outline:3px solid #00C5C4;outline-offset:3px;border-radius:3px}
.cc-nav{display:flex;align-items:center;justify-content:space-between;gap:16px;max-width:1140px;margin:0 auto;padding:16px 22px}
.cc-nav img{width:42px;height:42px}
.cc-nav a.zurueck{font-size:14px;text-decoration:none;opacity:.8}
.cc-nav a.zurueck:hover{opacity:1}
.cc-fuss{background:#151b1a;color:#9aa6a3;border-top:1px solid #29302f;padding:28px 22px 40px;text-align:center;font-size:13px}
.cc-fuss a{color:#9aa6a3}
.cc-fuss div{margin-top:8px}
.cc-map iframe{width:100%;height:280px;border:0;display:block}
"""


def kopf(lk, ort, titel, meta, css, fragen, bild=None, extra_schema=None):
    """Vollständiger <head> bis einschließlich <body>-Start. css = eigenes CSS der Leistung."""
    o, l = ORTE[ort], LEISTUNGEN[lk]
    canonical = f"{BASE}/standorte/{lk}-{ort}.html"
    robots = "noindex, follow" if (lk, ort) in TESTGRUPPE else "index, follow, max-image-preview:large, max-snippet:-1"
    og_bild = f"{BASE}/images/{bild}.jpg" if bild else f"{BASE}/og-image.jpg"
    graph = [
        {"@type": "Service", "@id": canonical + "#service", "serviceType": l["name"], "name": f"{l['name']} {o['name']}",
         "provider": {"@id": f"{BASE}/#business"}, "areaServed": {"@type": "City", "name": o["name"]},
         "description": meta, "url": canonical},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Start", "item": f"{BASE}/"},
            {"@type": "ListItem", "position": 2, "name": "Leistungen & Standorte", "item": f"{BASE}/standorte.html"},
            {"@type": "ListItem", "position": 3, "name": f"{l['name']} {o['name']}", "item": canonical}]},
    ]
    if fragen:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in fragen]})
    if extra_schema:
        graph[0].update(extra_schema)
    schema = {"@context": "https://schema.org", "@graph": graph}
    return "\n".join([
        '<!DOCTYPE html>\n<html lang="de-DE">\n<head>\n<meta charset="UTF-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">',
        f"<title>{e(titel)}</title>",
        f'<meta name="description" content="{e(meta)}">',
        f'<meta name="robots" content="{robots}">',
        f'<link rel="canonical" href="{canonical}">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:url" content="{canonical}">',
        f'<meta property="og:title" content="{e(titel)}">',
        f'<meta property="og:description" content="{e(meta)}">',
        '<meta property="og:locale" content="de_DE">\n<meta property="og:site_name" content="Clean Connect Gebäudereinigung">',
        f'<meta property="og:image" content="{og_bild}">\n<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="geo.region" content="DE-NW">\n<meta name="geo.placename" content="{e(o["name"])}">',
        '<link rel="icon" type="image/x-icon" href="../favicon.ico">\n<link rel="icon" type="image/png" sizes="32x32" href="../favicon-32x32.png">\n<link rel="apple-touch-icon" sizes="180x180" href="../apple-touch-icon.png">',
        '<script type="application/ld+json">\n' + json.dumps(schema, ensure_ascii=False, indent=1) + "\n</script>",
        '<link rel="preload" href="../fonts/inter-400-latin.woff2" as="font" type="font/woff2" crossorigin>\n'
        '<link rel="preload" href="../fonts/plus-jakarta-sans-400-latin.woff2" as="font" type="font/woff2" crossorigin>\n'
        '<link rel="stylesheet" href="../fonts.css">',
        "<style>" + GRUND_CSS + css + "</style>",
        "</head>\n<body>",
        '<a href="#main" class="skip-link">Zum Inhalt springen</a>',
    ])


def nav(farbe="#1a2321"):
    """Kopfzeile mit Logo und Rücklink; farbe = Textfarbe des Rücklinks (passend zum Design)."""
    return (f'<header class="cc-nav"><a href="../"><img src="../images/clean-connect-logo-96.webp" alt="Clean Connect Logo" width="96" height="96"></a>'
            f'<a class="zurueck" href="../standorte.html" style="color:{farbe}">&larr; Alle Leistungen und Orte</a></header>')


def hauptseite_hinweis(lk, ort):
    """Leerer String oder (für Unterhalt, Büro, Treppenhaus, Winterdienst außerhalb Kölns) ein Satz mit Link
    zur Köln-Hauptseite. Gestaltung übernimmt die Leistung über die Klasse .cc-hauptseite."""
    if ort == "koeln" or (lk, "koeln") not in AUSNAHMEN:
        return ""
    l = LEISTUNGEN[lk]
    link = f'<a href="{AUSNAHMEN[(lk, "koeln")]}">{e(l["name"])} Köln</a>'
    o = ORTE[ort]
    varianten = [
        f'Ausführlich auf unserer Köln-Seite: {link}. {e(HAUPTSEITE_TEXT[lk])} Preise und Ablauf gelten {e(o["in"])} genauso.',
        f'Mehr Details stehen auf der Seite {link}. {e(HAUPTSEITE_TEXT[lk])} {e(o["name"])} rechnen wir genauso ab.',
        f'Unsere Hauptseite zum Thema ist {link}. {e(HAUPTSEITE_TEXT[lk])} Für {e(o["name"])} gelten dieselben Preise.',
    ]
    if lk == "winterdienst":
        ab = "Abrechnung wie in Köln: Bereitschaft plus Einsätze, Preis nach Besichtigung."
        varianten = [
            f'Ausführlich auf unserer Köln-Seite: {link}. {e(HAUPTSEITE_TEXT[lk])} {ab}',
            f'Mehr Details stehen auf der Seite {link}. {e(HAUPTSEITE_TEXT[lk])} {ab}',
            f'Unsere Hauptseite zum Thema ist {link}. {e(HAUPTSEITE_TEXT[lk])} {ab}',
        ]
    return f'<p class="cc-hauptseite">{varianten[ORT_REIHENFOLGE.index(ort) % len(varianten)]}</p>'


def fragen_html(fragen):
    """Sichtbare Fragen als <details>; derselbe Text steht im FAQPage-Schema (kopf())."""
    return "\n".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in fragen)


def kontakt(lk, ort, ueberschrift=None, text=None):
    """Abschluss mit Anfrage-Link (?quelle= für die Statistik), Telefon, Mail, Zeiten und Google-Bewertung."""
    l, o = LEISTUNGEN[lk], ORTE[ort]
    ueberschrift = ueberschrift or f"{l['name']} {o['in']} anfragen"
    if not text:
        varianten = [
            "Schreiben Sie uns kurz, um welches Objekt es geht. Sie bekommen innerhalb von 24 Stunden an Werktagen eine Rückmeldung, die Besichtigung ist kostenlos.",
            "Eine kurze Nachricht zu Objekt und Anliegen genügt. Wir antworten innerhalb von 24 Stunden an Werktagen und kommen auf Wunsch kostenlos vorbei.",
            "Nennen Sie uns Adresse und Art des Objekts. Innerhalb von 24 Stunden an Werktagen hören Sie von uns, eine Besichtigung kostet nichts.",
            "Beschreiben Sie in zwei, drei Sätzen, was ansteht. Wir melden uns binnen 24 Stunden an Werktagen, ein Termin vor Ort ist kostenlos.",
        ]
        text = varianten[(LEISTUNG_REIHENFOLGE.index(lk) + ORT_REIHENFOLGE.index(ort)) % len(varianten)]
    return (f'<div class="cc-kontakt"><div><h2>{e(ueberschrift)}</h2><p>{e(text)}</p>'
            f'<a class="cc-knopf" href="../?quelle={lk}-{ort}#kontakt">Kostenloses Angebot anfragen</a></div>'
            f'<ul><li><a href="{TELEFON_LINK}">{TELEFON}</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li>'
            f'<li>{ZEITEN}</li><li>{BEW.SCHNITT} von 5 aus <a href="{BEW.PROFIL}" rel="noopener" target="_blank">{BEW.ANZAHL} Google-Bewertungen</a></li></ul></div>')


def karte(ort, hoehe=280):
    """Google-Karte erst nach Einwilligung (maps-consent.js)."""
    n = ORTE[ort]["name"]
    return (f'<div class="cc-map" style="min-height:{hoehe}px"><iframe data-src="https://maps.google.com/maps?q={e(n).replace(" ", "+")}%2C+Deutschland&z=12&output=embed" '
            f'title="Kartenausschnitt {e(n)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" style="height:{hoehe}px"></iframe></div>')


def nachbar_links(lk, ort):
    l = LEISTUNGEN[lk]
    return (f'{e(l["name"])} auch in der Nähe: ' + ", ".join(
        f'<a href="{url(lk, n)}">{e(ORTE[n]["name"])}</a>' for n in nachbarn(ort)))


def weitere_leistungen(lk, ort):
    """Liste <a> zu den anderen Leistungen am selben Ort (Klassen setzt die Leistung selbst)."""
    links = [f'<a href="{url(x, ort)}">{e(LEISTUNGEN[x]["name"])}</a>' for x in LEISTUNG_REIHENFOLGE if x != lk]
    if ort == "koeln":  # Leistungen, die es nur als Köln-Hauptseite gibt (21.12.2026)
        links += ['<a href="../praxisreinigung-koeln.html">Praxisreinigung</a>',
                  '<a href="../hausmeisterservice-koeln.html">Hausmeisterservice</a>']
    return "\n".join(links)


def vorher_nachher(lk, n=2):
    """Bis zu n Vorher/Nachher-Fälle aus praxis.py als einfache Bildpaare (Klassen .cc-vn ...)."""
    # Nur echte Paare: Fälle ohne Nachher-Foto (reine Einsatzfotos) bleiben auf vorher-nachher.html,
    # und Einsatzfotos fallen hier weg, damit jede Karte genau ein Vorher und ein Nachher zeigt (03.12.2026).
    def paar(f):
        bilder = f.get("bilder") or [(f["vorher"], "vorher"), (f["nachher"], "nachher")]
        return [(d, k) for d, k in bilder if k in ("vorher", "nachher")]
    faelle = [f for f in PRAXIS if lk in f["leistungen"] and [k for _, k in paar(f)] == ["vorher", "nachher"]][:n]
    teile = []
    for f in faelle:
        bilder = paar(f)
        w, h = (800, 600) if f["format"] == "quer" else (800, 1067)
        imgs = "".join(
            f'<figure><img src="../images/praxis/{e(d)}" srcset="../images/praxis/{e(d[:-5])}-400.webp 400w, ../images/praxis/{e(d)} 800w" sizes="(max-width: 700px) 70vw, 250px" alt="{e(f["leistung"])}, {"Vorher" if k == "vorher" else ("Nachher" if k == "nachher" else "Im Einsatz")}: {e(f["bildtext"])}" '
            f'width="{w}" height="{h}" loading="lazy"><figcaption>{"Vorher" if k == "vorher" else ("Nachher" if k == "nachher" else "Im Einsatz")}</figcaption></figure>'
            for d, k in bilder)
        teile.append(f'<div class="cc-vn"><h3>{e(f["titel"])}</h3><p>{e(f["aufgabe"])} {e(f["ergebnis"])}</p><div class="cc-vn-bilder">{imgs}</div></div>')
    return "\n".join(teile)


def rechner_box(art):
    """Allgemeiner Rechner aus standorte/rechner.js (Klassen .rechner, .rechner-form, .rechner-out)."""
    return f'<div class="rechner" data-rechner="{art}"></div>'


def fuss(mit_rechner=False, eigenes_skript=""):
    return ('<footer class="cc-fuss"><a href="../">Clean Connect Gebäudereinigung UG (haftungsbeschränkt)</a> &middot; <a href="../standorte.html">Leistungen &amp; Orte</a> &middot; '
            '<a href="../preise.html">Preise</a> &middot; <a href="../impressum.html">Impressum</a> &middot; <a href="../datenschutz.html">Datenschutz</a> &middot; '
            '<a href="../agb.html">AGB</a>'
            f'<div>&copy; 2026 Clean Connect Gebäudereinigung UG (haftungsbeschränkt)</div><div>{ADRESSE} &middot; <a href="{TELEFON_LINK}">{TELEFON}</a> &middot; {ZEITEN}</div></footer>\n'
            '<script src="../maps-consent.js" defer></script>\n'
            + ('<script src="rechner.js" defer></script>\n' if mit_rechner else "")
            + (f"<script>\n{eigenes_skript}\n</script>\n" if eigenes_skript else "")
            + "</body>\n</html>\n")


def gebiet_chips(ort, liste, ziel=12):
    """Stadtteil-Chips einer Seite (03.12.2026): Liste der Seite, aufgefüllt mit weiteren Stadtteilen aus orte.py bis `ziel`,
    danach die angrenzenden Orte aus orte.py (gestrichelt), damit kleine Orte nicht mit vier Chips dastehen."""
    o = ORTE[ort]
    alle = list(liste) + [s for s in o["stadtteile"] if s not in liste]
    alle = alle[:max(ziel, len(liste))]
    html_ = "".join(f"<span>{e(s)}</span>" for s in alle)
    nah = o.get("angrenzend", [])
    if nah:
        html_ += "".join(f'<span style="border-style:dashed" title="angrenzend, wir kommen auch dorthin">{e(s)}</span>' for s in nah)
    return html_


PFLICHTFELDER = ["titel", "meta", "h1", "einstieg", "lokal", "ortsmodul", "beispiel", "fragen", "stadtteile"]


def pruefe_inhalt(lk, inhalt):
    """Grobe Pflichtfeld-Prüfung je Ort; wirft AssertionError mit klarer Meldung."""
    for ort in ORT_REIHENFOLGE:
        if (lk, ort) in AUSNAHMEN:
            continue
        assert ort in inhalt, f"{lk}: Inhalt für {ort} fehlt"
        for f in PFLICHTFELDER:
            assert inhalt[ort].get(f), f"{lk}-{ort}: Feld {f} fehlt"
        assert len(inhalt[ort]["titel"]) <= 60, f"{lk}-{ort}: Titel zu lang ({len(inhalt[ort]['titel'])})"
        assert 110 <= len(inhalt[ort]["meta"]) <= 158, f"{lk}-{ort}: Beschreibung {len(inhalt[ort]['meta'])} Zeichen"
        assert 4 <= len(inhalt[ort]["fragen"]) <= 7, f"{lk}-{ort}: 4–7 Fragen erwartet"
