#!/usr/bin/env python3
"""Google-Ads-Suchkampagnen Clean Connect Köln: einzige Quelle für Kampagnen, Keywords,
Ausschlüsse und Anzeigentexte.

Aufruf:  python3 scripts/ads/kampagne.py
Prüft alle Zeichengrenzen (Überschrift 30, Beschreibung 90, Pfad 15) und Regeln
(kein „!“ in Überschriften, „gratis/kostenlos“ bei der Erstreinigung nur mit Bedingung)
und schreibt die Import-Dateien nach ads-export/ (Google Ads Editor bzw. Mehrfachupload).

Jede Aussage in den Anzeigen steht so auf der jeweiligen Landingpage (landingpages.py).
Neue Aussagen erst auf der Seite, dann hier. Stand: 06.12.2026.
"""
import csv
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(os.path.dirname(HIER))
EXPORT = os.path.join(WURZEL, "ads-export")
BASIS = "https://cleanconnect.de/lp/"

# ---------------------------------------------------------------- Kampagnen
# Budgets und Gebote: Vorschlag 06.12.2026, gilt erst mit Julians + Fynns OK.
KAMPAGNEN = [
    {"name": "CC Suche Praxis Koeln", "budget_tag": 5.00, "status": "Paused"},
    {"name": "CC Suche Buero Koeln", "budget_tag": 12.00, "status": "Paused"},
]

# Anzeigengruppen: Kampagne, Name, Start-Höchstgebot (€), Landingpage-Stamm, Pfad 1, Leistungsdaten
GRUPPEN = [
    {"kampagne": "CC Suche Praxis Koeln", "name": "Praxisreinigung", "cpc": 8.00,
     "seite": "praxisreinigung-koeln", "pfad1": "praxisreinigung", "leistung": "praxis"},
    {"kampagne": "CC Suche Buero Koeln", "name": "Bueroreinigung", "cpc": 6.00,
     "seite": "bueroreinigung-koeln", "pfad1": "bueroreinigung", "leistung": "buero"},
    {"kampagne": "CC Suche Buero Koeln", "name": "Unterhaltsreinigung", "cpc": 5.00,
     "seite": "bueroreinigung-koeln", "pfad1": "unterhalt", "leistung": "unterhalt"},
]

# Keywords nur Wortgruppe ("Phrase") oder genau ("Exact"), nie weitgehend.
KEYWORDS = {
    "Praxisreinigung": [
        ("praxisreinigung köln", "Exact"), ("praxisreinigung köln", "Phrase"), ("praxisreinigung", "Phrase"),
        ("arztpraxis reinigung", "Phrase"), ("reinigung arztpraxis", "Phrase"),
        ("zahnarztpraxis reinigung", "Phrase"), ("reinigung zahnarztpraxis", "Phrase"),
        ("physiotherapie praxis reinigung", "Phrase"), ("reinigung physiotherapie", "Phrase"),
        ("reinigungsfirma arztpraxis", "Phrase"), ("reinigungsfirma praxis", "Phrase"),
        ("reinigungsservice praxis", "Phrase"), ("reinigungsdienst praxis", "Phrase"),
        ("reinigung psychotherapie praxis", "Phrase"), ("praxis reinigen lassen", "Phrase"),
    ],
    "Bueroreinigung": [
        ("büroreinigung köln", "Exact"), ("büroreinigung köln", "Phrase"), ("büroreinigung", "Phrase"),
        ("reinigungsfirma büro", "Phrase"), ("büro reinigungsfirma", "Phrase"),
        ("reinigungsservice büro", "Phrase"), ("reinigungsdienst büro", "Phrase"),
        ("büroreinigung angebot", "Phrase"), ("büroreinigung kosten", "Phrase"),
        ("büro reinigen lassen", "Phrase"), ("kanzlei reinigung", "Phrase"),
    ],
    "Unterhaltsreinigung": [
        ("unterhaltsreinigung köln", "Exact"), ("unterhaltsreinigung köln", "Phrase"),
        ("unterhaltsreinigung", "Phrase"), ("unterhaltsreinigung büro", "Phrase"),
        ("unterhaltsreinigung firma", "Phrase"), ("gewerbereinigung köln", "Phrase"),
    ],
}

# Ausschließende Keywords (eine gemeinsame Liste für alle Kampagnen), Grund in Klammern.
AUSSCHLUSS = [
    # Jobsuche
    ("job", "Jobsuche"), ("jobs", "Jobsuche"), ("stellenangebot", "Jobsuche"), ("stellenangebote", "Jobsuche"),
    ("stelle", "Jobsuche"), ("stellen", "Jobsuche"), ("minijob", "Jobsuche"), ("gehalt", "Jobsuche"),
    ("lohn", "Jobsuche"), ("stundenlohn", "Jobsuche"), ("teilzeit", "Jobsuche"), ("vollzeit", "Jobsuche"),
    ("aushilfe", "Jobsuche"), ("bewerbung", "Jobsuche"), ("bewerben", "Jobsuche"), ("ausbildung", "Jobsuche"),
    ("kununu", "Jobsuche"), ("indeed", "Jobsuche"), ("stepstone", "Jobsuche"), ("arbeiten", "Jobsuche"),
    ("450", "Jobsuche"), ("520", "Jobsuche"), ("538", "Jobsuche"), ("556", "Jobsuche"), ("603", "Jobsuche"),
    # Wissen, Vorlagen, Selbermachen
    ("hygieneplan vorlage", "Info"), ("vorlage", "Info"), ("muster", "Info"), ("checkliste", "Info"),
    ("pdf", "Info"), ("rki", "Info"), ("vorschriften", "Info"), ("anleitung", "Info"), ("wie oft", "Info"),
    ("schulung", "Info"), ("weiterbildung", "Info"), ("kurs", "Info"), ("franchise", "Gründer"),
    ("selbstständig", "Gründer"), ("gründen", "Gründer"),
    # Produkte statt Dienstleistung
    ("reinigungsmittel", "Produkt"), ("desinfektionsmittel", "Produkt"), ("kaufen", "Produkt"),
    ("reinigungswagen", "Produkt"), ("maschine", "Produkt"), ("staubsauger", "Produkt"),
    # Privat / andere Leistungen
    ("privat", "Privat"), ("wohnung", "Privat"), ("haushalt", "Privat"), ("haushaltshilfe", "Privat"),
    ("umzugsreinigung", "andere Leistung"), ("endreinigung", "andere Leistung"), ("auto", "andere Leistung"),
    ("polster", "andere Leistung"), ("teppich", "andere Leistung"),
]

# ---------------------------------------------------------------- Anzeigentexte
# Je Leistung: Wörter, die in die Textbausteine eingesetzt werden.
L = {
    "praxis": {"kw1": "Praxisreinigung in Köln", "kw2": "Praxisreinigung Köln",
               "zeit": "Nach der letzten Sprechstunde", "zuschlag": "Ohne Zuschlag für den Abend",
               "extra": "Nach Ihrem Hygieneplan", "extra2": "Abends gereinigt, früh bereit",
               "wer": "Wir reinigen Arzt-, Zahnarzt-, Physio- und Therapiepraxen in Köln.",
               "objekt": "Ihre Praxis"},
    "buero": {"kw1": "Büroreinigung in Köln", "kw2": "Büroreinigung Köln",
              "zeit": "Früh, abends oder samstags", "zuschlag": "Ohne Zuschlag am Abend",
              "extra": "Leistungsverzeichnis für Sie", "extra2": "Wechsel zum Fristende",
              "wer": "Wir reinigen Büros, Kanzleien und Agenturen in Köln, früh, abends oder samstags.",
              "objekt": "Ihr Büro"},
    "unterhalt": {"kw1": "Unterhaltsreinigung in Köln", "kw2": "Unterhaltsreinigung Köln",
                  "zeit": "Früh, abends oder samstags", "zuschlag": "Ohne Zuschlag am Abend",
                  "extra": "Leistungsverzeichnis für Sie", "extra2": "Wechsel zum Fristende",
                  "wer": "Laufende Reinigung für Büros, Kanzleien und Agenturen in Köln, mit festem Team.",
                  "objekt": "Ihr Büro"},
}

# Bedingung der Erstreinigung (Variante a), wie auf der Landingpage (erst_bedingung).
BEDINGUNG = "Erstreinigung kostenlos, wenn Sie uns danach beauftragen. Sonst nur Arbeitszeit vor Ort."


def anzeigen(g):
    """Zwei responsive Suchanzeigen je Anzeigengruppe: a (Erstreinigung) und c (Team spricht Deutsch).
    Rückgabe: Liste von Dicts mit headlines [(text, pin)], descriptions [(text, pin)], url, pfad."""
    x = L[g["leistung"]]
    gemeinsam_ende = [
        ("Immer dasselbe feste Team", None), ("Keine Subunternehmer", None), ("Fester Monatspreis", None),
        ("Besichtigung kostenlos", None), ("Antwort in 24 Std. werktags", None),
    ]
    a = {
        "variante": "a", "url": f"{BASIS}{g['seite']}-a.html",
        "headlines": [
            (x["kw1"], 1), (x["kw2"], 1),
            ("Erstreinigung frei bei Auftrag", 2),
            ("Erste Reinigung zur Probe", None), (x["zeit"], None), (x["zuschlag"], None),
            (x["extra"], None), (x["extra2"], None), ("Absprachen auf Deutsch", None),
            ("Unzufrieden mit der Reinigung?", None),
        ] + gemeinsam_ende,
        "descriptions": [
            (BEDINGUNG, 1),
            (x["wer"], None),
            ("Festes Team statt ständig neuer Gesichter. Absprachen auf Deutsch, ein Ansprechpartner.", None),
            ("Fester Monatspreis nach kostenloser Besichtigung. Antwort innerhalb von 24 Std. werktags.", None),
        ],
    }
    c = {
        "variante": "c", "url": f"{BASIS}{g['seite']}-c.html",
        "headlines": [
            (x["kw1"], 1), (x["kw2"], 1),
            ("Ihr Team spricht Deutsch", 2), ("Sie kennen Ihr Team beim Namen", 2),
            ("Kleinere Firma, kein Konzern", None), ("Vertretung aus Ihrem Team", None),
            ("Alle bei uns angestellt", None), (x["zeit"], None), (x["extra"], None),
            ("Ständig neue Putzkräfte?", None),
        ] + gemeinsam_ende,
        "descriptions": [
            (f"Ein festes Team reinigt {x['objekt']}. Absprachen auf Deutsch, ein fester Ansprechpartner.", None),
            ("Kleinere Firma statt Konzern. Keine Subunternehmer, alle Kräfte bei uns angestellt.", None),
            (x["wer"], None),
            ("Fester Monatspreis nach kostenloser Besichtigung. Antwort innerhalb von 24 Std. werktags.", None),
        ],
    }
    for ad in (a, c):
        ad["pfad1"], ad["pfad2"] = g["pfad1"], "koeln"
    return [a, c]


# ---------------------------------------------------------------- Prüfung
def pruefen():
    fehler = []
    for g in GRUPPEN:
        for ad in anzeigen(g):
            wo = f"{g['name']}/{ad['variante']}"
            hs, ds = ad["headlines"], ad["descriptions"]
            if len(hs) != 15:
                fehler.append(f"{wo}: {len(hs)} Überschriften statt 15")
            if len(ds) != 4:
                fehler.append(f"{wo}: {len(ds)} Beschreibungen statt 4")
            texte = [h for h, _ in hs]
            if len(set(t.lower() for t in texte)) != len(texte):
                fehler.append(f"{wo}: doppelte Überschrift")
            for t, _ in hs:
                if len(t) > 30:
                    fehler.append(f"{wo}: Überschrift {len(t)} Zeichen: {t}")
                if "!" in t:
                    fehler.append(f"{wo}: „!“ in Überschrift: {t}")
                if t.endswith("."):
                    fehler.append(f"{wo}: Punkt am Ende der Überschrift: {t}")
                low = t.lower()
                if ("gratis" in low or "kostenlos" in low) and "erstreinigung" in low and "auftrag" not in low:
                    fehler.append(f"{wo}: Erstreinigung gratis ohne Bedingung: {t}")
            for t, _ in ds:
                if len(t) > 90:
                    fehler.append(f"{wo}: Beschreibung {len(t)} Zeichen: {t}")
                low = t.lower()
                if "erstreinigung" in low and ("kostenlos" in low or "gratis" in low) and "beauftragen" not in low:
                    fehler.append(f"{wo}: Erstreinigung kostenlos ohne Bedingung: {t}")
            for p in (ad["pfad1"], ad["pfad2"]):
                if len(p) > 15:
                    fehler.append(f"{wo}: Pfad {len(p)} Zeichen: {p}")
            if ad["variante"] == "a" and not any(p == 1 and t == BEDINGUNG for t, p in ds):
                fehler.append(f"{wo}: Bedingung nicht als Beschreibung 1 fixiert")
    for gruppe in KEYWORDS:
        if gruppe not in [g["name"] for g in GRUPPEN]:
            fehler.append(f"Keywords für unbekannte Gruppe {gruppe}")
    kw = {k for liste in KEYWORDS.values() for k, _ in liste}
    for a, _ in AUSSCHLUSS:
        for k in kw:
            if a in k.split():
                fehler.append(f"Ausschluss „{a}“ blockiert eigenes Keyword „{k}“")
    return fehler


# ---------------------------------------------------------------- Export
def schreiben():
    os.makedirs(EXPORT, exist_ok=True)
    gruppe_von = {g["name"]: g for g in GRUPPEN}

    with open(os.path.join(EXPORT, "1-kampagnen-gruppen-keywords.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Campaign", "Campaign Status", "Budget", "Ad Group", "Ad Group Status", "Max CPC",
                    "Keyword", "Criterion Type", "Final URL"])
        for k in KAMPAGNEN:
            w.writerow([k["name"], k["status"], f"{k['budget_tag']:.2f}", "", "", "", "", "", ""])
        for g in GRUPPEN:
            w.writerow([g["kampagne"], "", "", g["name"], "Enabled", f"{g['cpc']:.2f}", "", "", ""])
            for kw, typ in KEYWORDS[g["name"]]:
                w.writerow([g["kampagne"], "", "", g["name"], "", "", kw, typ, ""])

    with open(os.path.join(EXPORT, "2-ausschluss-keywords.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Campaign", "Keyword", "Criterion Type", "Grund"])
        for k in KAMPAGNEN:
            for a, grund in AUSSCHLUSS:
                w.writerow([k["name"], a, "Campaign Negative Phrase", grund])

    with open(os.path.join(EXPORT, "3-anzeigen.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        kopf = ["Campaign", "Ad Group", "Ad type", "Status", "Final URL", "Path 1", "Path 2"]
        kopf += sum([[f"Headline {i}", f"Headline {i} position"] for i in range(1, 16)], [])
        kopf += sum([[f"Description {i}", f"Description {i} position"] for i in range(1, 5)], [])
        kopf += ["Label"]
        w.writerow(kopf)
        for g in GRUPPEN:
            for ad in anzeigen(g):
                zeile = [g["kampagne"], g["name"], "Responsive search ad", "Enabled", ad["url"], ad["pfad1"], ad["pfad2"]]
                for t, p in ad["headlines"]:
                    zeile += [t, p or ""]
                for t, p in ad["descriptions"]:
                    zeile += [t, p or ""]
                zeile += [f"Variante {ad['variante']}"]
                w.writerow(zeile)
    return gruppe_von


if __name__ == "__main__":
    f = pruefen()
    if f:
        print("FEHLER:")
        for x in f:
            print(" -", x)
        sys.exit(1)
    schreiben()
    n_kw = sum(len(v) for v in KEYWORDS.values())
    print(f"OK: {len(KAMPAGNEN)} Kampagnen, {len(GRUPPEN)} Anzeigengruppen, {n_kw} Keywords, "
          f"{len(AUSSCHLUSS)} Ausschlüsse, {len(GRUPPEN) * 2} Anzeigen → {EXPORT}")
