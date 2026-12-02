#!/usr/bin/env python3
"""Findet wortgleiche Sätze (ab 9 Wörtern) auf Standortseiten derselben Stadt mit unterschiedlicher Leistung,
und Sätze, die wörtlich aus orte.py übernommen sind (01.12.2026). Aufruf: python3 scripts/standorte/doppelte_saetze.py"""
import collections, glob, html, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.dirname(__file__))
from orte import ORTE  # noqa: E402

def saetze(p):
    s = open(p, encoding="utf-8").read()
    s = re.sub(r"(?is)<(script|style|head|footer|header)[^>]*>.*?</\1>", " ", s)
    s = html.unescape(re.sub(r"(?s)<[^>]+>", " ", s))
    s = re.sub(r"\s+", " ", s)
    # gemeinsame Bausteine aus seiten/gemeinsam.py (Kontaktblock) sind gewollt gleich
    return {x.strip() for x in re.split(r"(?<=[.!?])\s+", s) if len(x.split()) >= 9
            and "0221 95490625" not in x and "24 Stunden" not in x and "Köln-Seite" not in x and "Unverbindliche Annäherung" not in x and "Den festen Preis nennen wir nach Besichtigung" not in x and "Hauptseite zum Thema" not in x and "Mehr Details stehen auf der Seite" not in x}

orte_saetze = set()
for o in ORTE.values():
    for t in list(o["facetten"].values()) + [o.get("anfahrt", ""), o.get("sperrmuell", "")]:
        orte_saetze |= {x.strip() for x in re.split(r"(?<=[.!?])\s+", t) if len(x.split()) >= 9}

je_stadt = collections.defaultdict(dict)
for p in glob.glob(os.path.join(ROOT, "standorte", "*-*.html")):
    name = os.path.basename(p)[:-5]
    ort = next(o for o in sorted(ORTE, key=len, reverse=True) if name.endswith("-" + o))
    je_stadt[ort][name[: -len(ort) - 1]] = saetze(p)

funde = 0
for ort, seiten in sorted(je_stadt.items()):
    zaehler = collections.Counter(x for st in seiten.values() for x in st)
    doppelt = {x: [lk for lk, st in seiten.items() if x in st] for x, n in zaehler.items() if n > 1}
    for x, lks in sorted(doppelt.items()):
        funde += 1
        print(f"{ort}: {len(lks)}× [{', '.join(sorted(lks))}] {x[:110]}")
    for lk, st in seiten.items():
        for x in st & orte_saetze:
            funde += 1
            print(f"{ort}: orte.py wörtlich in {lk}: {x[:110]}")
print(f"\n{funde} Funde")
