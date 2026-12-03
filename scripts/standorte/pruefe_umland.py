#!/usr/bin/env python3
"""Prüft die umgebauten Standortseiten gegen die Regeln aus docs/plan-umland-seiten.md (01.12.2026).

Aufruf:  python3 scripts/standorte/pruefe_umland.py [leistung ...]
Ohne Argument werden alle Leistungen geprüft. Exit-Code 1, wenn eine Regel verletzt ist.
"""
import glob
import html
import itertools
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.dirname(__file__))
from leistungen import LEISTUNG_REIHENFOLGE  # noqa: E402
from orte import ORTE  # noqa: E402

ZIEL_AEHNLICH_SCHNITT = 0.15
ZIEL_AEHNLICH_MAX = 0.20
MIN_WOERTER = 600
VERBOTEN = [r"\bgarantier", r"\b100 ?%", r"\b(?:der|die|das|den|dem|ihr|ihre|unsere?) beste\b", r"\b(?:die|unsere?|als) Nr\. ?1\b", r"\bJulian\b", r"Mühlhoff",
            r"\bimmer pünktlich\b", r"\bnie wieder\b", r"\bperfekt", r"\bunschlagbar"]
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")


def sichtbar(s):
    s = re.sub(r"(?is)<(script|style|head|footer|header)[^>]*>.*?</\1>", " ", s)
    s = re.sub(r"(?s)<[^>]+>", " ", s)
    return html.unescape(s)


HINWEIS = "Unverbindliche Annäherung. Den festen Preis nennen wir nach Besichtigung, Rücksprache oder anhand von Fotos."  # Pflichtsatz R4, zählt nicht für die Ähnlichkeit
from seiten.gemeinsam import ZEITEN  # Kontaktzeile, auf jeder Seite gleich wie der Footer, zählt nicht für die Ähnlichkeit


def woerter(t):
    return re.findall(r"\w+", t.lower())


def shingles(w, k=5):
    return {tuple(w[i:i + k]) for i in range(len(w) - k + 1)}


def pruefe(lk):
    fehler, info = [], []
    dateien = sorted(glob.glob(os.path.join(ROOT, "standorte", f"{lk}-*.html")))
    texte, sh = {}, {}
    for p in dateien:
        name = os.path.basename(p)[:-5]
        ort = name[len(lk) + 1:]
        s = open(p, encoding="utf-8").read()
        t = sichtbar(s)
        w = woerter(t)
        texte[name], sh[name] = t, shingles(woerter(t.replace(HINWEIS, " ").replace(ZEITEN, " ")))
        if len(w) < MIN_WOERTER:
            fehler.append(f"{name}: nur {len(w)} Wörter (mind. {MIN_WOERTER})")
        m = re.search(r"<title>(.*?)</title>", s, re.S)
        titel = html.unescape(m.group(1)) if m else ""
        if not titel or len(titel) > 60:
            fehler.append(f"{name}: Titel {len(titel)} Zeichen")
        m = re.search(r'<meta name="description" content="([^"]*)"', s)
        d = html.unescape(m.group(1)) if m else ""
        if not 110 <= len(d) <= 158:
            fehler.append(f"{name}: Beschreibung {len(d)} Zeichen")
        h1 = re.findall(r"<h1[^>]*>(.*?)</h1>", s, re.S)
        if len(h1) != 1:
            fehler.append(f"{name}: {len(h1)} H1")
        elif ORTE[ort]["name"] not in html.unescape(re.sub(r"<[^>]+>", "", h1[0])):
            fehler.append(f"{name}: Ort fehlt in H1")
        for v in VERBOTEN:
            for treffer in re.findall(r".{0,30}" + v + r".{0,30}", t, re.I)[:1]:
                fehler.append(f"{name}: verbotenes Wort → …{treffer.strip()}…")
        if EMOJI.search(t):
            fehler.append(f"{name}: Emoji im Text")
        if re.search(r"monospace|ui-monospace|SF Mono|Menlo", s):
            fehler.append(f"{name}: Mono-Schrift im CSS")
        # Preise
        for n in re.findall(r"(\d+)\s?€ netto (?:pro|je|die) Stunde", t):
            if int(n) not in (32, 38, 45):
                fehler.append(f"{name}: Stundensatz {n} €")
        for n in re.findall(r"mindestens (\d+)\s?€ netto (?:im|pro) Monat", t):
            if int(n) != 300:
                fehler.append(f"{name}: Mindestpreis {n} €")
        if lk == "winterdienst":
            for treffer in re.findall(r".{0,40}\d[\d.,]*\s?(?:€|Euro).{0,20}", t):
                if not re.search(r"Bu(ß|ss)geld|Geldbuße|Ordnungswidrig", treffer):
                    fehler.append(f"{name}: Euro-Betrag beim Winterdienst → …{treffer.strip()}…")
        # Schema
        ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
        try:
            graph = [json.loads(x) for x in ld]
        except Exception as ex:  # noqa: BLE001
            fehler.append(f"{name}: JSON-LD kaputt ({ex})")
            graph = []
        schema_fragen = [q["name"] for g in graph for k in g.get("@graph", [g]) if k.get("@type") == "FAQPage" for q in k["mainEntity"]]
        sicht_fragen = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<summary[^>]*>(.*?)</summary>", s, re.S)]
        if schema_fragen and [q.strip() for q in schema_fragen] != sicht_fragen:
            fehler.append(f"{name}: FAQ-Schema weicht von sichtbaren Fragen ab")
        # interne Links und Bilder
        for ref in re.findall(r'(?:href|src)="(\.\./[^"#?]+|[a-z0-9-]+\.html)', s):
            ziel = os.path.normpath(os.path.join(ROOT, "standorte", ref))
            if not os.path.exists(ziel):
                fehler.append(f"{name}: Link/Bild fehlt → {ref}")
    werte = [len(sh[a] & sh[b]) / max(1, len(sh[a] | sh[b])) for a, b in itertools.combinations(sh, 2)]
    if werte:
        schnitt, mx = sum(werte) / len(werte), max(werte)
        info.append(f"Ähnlichkeit Ø {schnitt:.0%}, max {mx:.0%}; Wörter {min(len(woerter(x)) for x in texte.values())}–{max(len(woerter(x)) for x in texte.values())}")
        if schnitt > ZIEL_AEHNLICH_SCHNITT or mx > ZIEL_AEHNLICH_MAX:
            paar = max(itertools.combinations(sh, 2), key=lambda ab: len(sh[ab[0]] & sh[ab[1]]) / max(1, len(sh[ab[0]] | sh[ab[1]])))
            fehler.append(f"Ähnlichkeit zu hoch (Ziel Ø ≤ {ZIEL_AEHNLICH_SCHNITT:.0%}, max ≤ {ZIEL_AEHNLICH_MAX:.0%}); ähnlichstes Paar {paar[0]} / {paar[1]}")
    return fehler, info


def main():
    leistungen = sys.argv[1:] or LEISTUNG_REIHENFOLGE
    gesamt = 0
    for lk in leistungen:
        fehler, info = pruefe(lk)
        gesamt += len(fehler)
        print(f"== {lk}: {'OK' if not fehler else str(len(fehler)) + ' Funde'}  ({'; '.join(info)})")
        for f in fehler[:40]:
            print("   " + f)
    sys.exit(1 if gesamt else 0)


if __name__ == "__main__":
    main()
