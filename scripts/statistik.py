#!/usr/bin/env python3
"""Bindet die Besucherstatistik (statistik.js, Umami ohne Cookies) in alle HTML-Seiten ein (30.11.2026).

build.py und publish_blog.py rufen einbauen() selbst auf. Von Hand nur nötig, wenn neue statische
Seiten dazukommen:  python3 scripts/statistik.py
"""
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
MARKE = "statistik.js"


def tag(pfad_rel):
    """Script-Tag mit passendem relativen Pfad zur Datei im Hauptverzeichnis."""
    tiefe = pfad_rel.replace("\\", "/").count("/")
    return f'<script src="{"../" * tiefe}statistik.js" defer></script>'


def einbauen(html, pfad_rel):
    if MARKE in html or "</head>" not in html:
        return html
    return html.replace("</head>", tag(pfad_rel) + "\n</head>", 1)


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
    print(f"Statistik eingebaut in {n} Dateien")


if __name__ == "__main__":
    alle()
