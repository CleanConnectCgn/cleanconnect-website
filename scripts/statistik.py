#!/usr/bin/env python3
"""Bindet die Einwilligungsverwaltung (einwilligung.js, 05.12.2026) und die Besucherstatistik
(statistik.js, Umami ohne Cookies, 30.11.2026) in alle HTML-Seiten ein. einwilligung.js muss vor
statistik.js stehen, weil statistik.js deren Ergebnis (window.ccEinwilligung) liest.

build.py und publish_blog.py rufen einbauen() selbst auf. Von Hand nur nötig, wenn neue statische
Seiten dazukommen:  python3 scripts/statistik.py
"""
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
MARKE = "statistik.js"
MARKE_EW = "einwilligung.js"


def tag(pfad_rel, datei="statistik.js"):
    """Script-Tag mit passendem relativen Pfad zur Datei im Hauptverzeichnis."""
    tiefe = pfad_rel.replace("\\", "/").count("/")
    return f'<script src="{"../" * tiefe}{datei}" defer></script>'


def einbauen(html, pfad_rel):
    if "</head>" not in html:
        return html
    if MARKE not in html:
        html = html.replace("</head>", tag(pfad_rel) + "\n</head>", 1)
    if MARKE_EW not in html:
        st = tag(pfad_rel)
        if st in html:
            html = html.replace(st, tag(pfad_rel, MARKE_EW) + "\n" + st, 1)
        else:  # statistik.js steht in anderer Schreibweise: Einwilligung direkt davor einsetzen
            i = html.find(MARKE)
            j = html.rfind("<script", 0, i)
            ew = tag(pfad_rel, MARKE_EW)
            if html[j:i].endswith('src="/'):  # absoluter Pfad (404.html)
                ew = f'<script src="/{MARKE_EW}" defer></script>'
            html = html[:j] + ew + "\n" + html[j:]
    return html


def alle():
    n = 0
    for ordner in ["", "standorte", "blog", "content/blog-drafts"]:
        basis = os.path.join(ROOT, ordner)
        for name in sorted(os.listdir(basis)):
            if not name.endswith(".html"):
                continue
            pfad = os.path.join(basis, name)
            alt = open(pfad, encoding="utf-8").read()
            # Entwürfe landen später in blog/, daher Pfad wie dort
            rel = os.path.join("blog" if ordner == "content/blog-drafts" else ordner, name)
            neu = einbauen(alt, rel)
            if neu != alt:
                open(pfad, "w", encoding="utf-8").write(neu)
                n += 1
    print(f"Statistik/Einwilligung eingebaut in {n} Dateien")


if __name__ == "__main__":
    alle()
