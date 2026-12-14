#!/usr/bin/env python3
"""Google-Ads-Suchkampagnen Clean Connect Köln: einzige Quelle für Kampagnen, Keywords,
Ausschlüsse und Anzeigentexte.

Aufruf:  python3 scripts/ads/kampagne.py
Prüft alle Zeichengrenzen (Überschrift 30, Beschreibung 90, Pfad 15) und Regeln
(kein „!“ in Überschriften, „gratis/kostenlos“ bei der Erstreinigung nur mit Bedingung)
und schreibt die Import-Dateien nach ads-export/ (Google Ads Editor bzw. Mehrfachupload).

Jede Aussage in den Anzeigen steht so auf der jeweiligen Landingpage (landingpages.py).
Neue Aussagen erst auf der Seite, dann hier. Stand: 09.12.2026 (Änderungsliste aus der KI-Prüfung, Julian „Ja, freigeben“).
"""
import csv
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(os.path.dirname(HIER))
EXPORT = os.path.join(WURZEL, "ads-export")
BASIS = "https://cleanconnect.de/lp/"

# ---------------------------------------------------------------- Kampagnen
# Budget (Julian 09.12.2026): ein gemeinsames Budget für Praxis und Büro. Google darf bis 30,4 × Tagesbudget im Monat
# ausgeben, auch bei Mo–Fr. Dezember läuft nur 10.–18.12. (7 Werktage × bis 2 × 27 € ≤ 378 € < 400 €),
# ab 05.01.2027 19,70 €/Tag (30,4 × 19,70 = 598,88 € ≤ 600 €).
GEMEINSAMES_BUDGET = {"name": "CC Suche gesamt", "dezember": 27.00, "ab_0501": 19.70}
KAMPAGNEN = [
    {"name": "CC Suche Praxis Koeln", "budget": GEMEINSAMES_BUDGET["name"], "status": "Paused"},
    {"name": "CC Suche Buero Koeln", "budget": GEMEINSAMES_BUDGET["name"], "status": "Paused"},
    # Julian 06.12. aufgenommen; 09.12.: bleibt pausiert, startet nicht mit (eigenes Budget 10 €, bis auf Weiteres aus).
    {"name": "CC Suche Gebaeudereinigung Koeln", "budget_tag": 10.00, "status": "Paused", "start": False},
]

# Anzeigengruppen: Kampagne, Name, Start-Höchstgebot (€), Landingpage-Stamm, Pfad 1, Leistungsdaten
GRUPPEN = [
    {"kampagne": "CC Suche Praxis Koeln", "name": "Praxisreinigung", "cpc": 5.00, "anzeigen": ["d"],
     "seite": "praxisreinigung-koeln", "pfad1": "praxisreinigung", "leistung": "praxis"},
    {"kampagne": "CC Suche Buero Koeln", "name": "Bueroreinigung", "cpc": 4.50, "anzeigen": ["d", "t"],
     "seite": "bueroreinigung-koeln", "pfad1": "bueroreinigung", "leistung": "buero"},
    {"kampagne": "CC Suche Buero Koeln", "name": "Unterhaltsreinigung", "cpc": 4.00, "anzeigen": ["d"],
     "seite": "bueroreinigung-koeln", "pfad1": "unterhalt", "leistung": "unterhalt"},
    # Planer: gebäudereinigung köln 1.000–10.000/Monat, Gebot oben 2,14–6,93 € (06.12.2026)
    {"kampagne": "CC Suche Gebaeudereinigung Koeln", "name": "Gebaeudereinigung", "cpc": 4.50, "anzeigen": ["a", "c"],
     "seite": "bueroreinigung-koeln", "pfad1": "gebaeude", "leistung": "gebaeude",
     "pin2": ["Für Firmen und Büros", "Reinigung für Unternehmen"]},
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
    # Bewusst NICHT „reinigungsfirma köln“ / „putzfirma“ (viel Privat und Bewerber).
    "Gebaeudereinigung": [
        ("gebäudereinigung köln", "Exact"), ("gebäudereinigung köln", "Phrase"),
        ("gebäudereinigung firma köln", "Phrase"), ("gebäudereinigungsfirma köln", "Phrase"),
        ("gebäudereinigung gewerbe", "Phrase"), ("gebäudereinigung unternehmen", "Phrase"),
        ("gebäudereinigung angebot", "Phrase"), ("gebäudereinigung für büros", "Phrase"),
    ],
}

# Abweichungen einzelner Keywords, Schlüssel (Gruppe, Keyword, Typ). Steht ein Keyword hier nicht,
# gilt: aktiv, Höchstgebot der Anzeigengruppe.
# 10.12.2026 (Julian „Ja, umsetzen“): „unterhaltsreinigung firma“ holte 47 von 58 Einblendungen der
# Büro-Kampagne mit fachfremden Suchen (fensterputzer dormagen, weidemann reinigung).
# 11.12.2026 (Julian „Ja“): „unterhaltsreinigung“ ohne Ort, 3 Klicks für 11,90 €, u. a. „firma klüh gebäudereinigung“.
KEYWORD_PAUSIERT = {("Unterhaltsreinigung", "unterhaltsreinigung firma", "Phrase"),
                    ("Unterhaltsreinigung", "unterhaltsreinigung", "Phrase")}
# 10.12.2026: 4,50 € lag unter Googles Gebot für die erste Seite (6,81 €), keine Einblendung.
# 11.12.2026 (Julian „Ja“): Googles Richtwert für die erste Seite 6,38 € bzw. 5,35 €, vorher 4,50 € / 4,00 €.
KEYWORD_GEBOT = {("Bueroreinigung", "büroreinigung köln", "Exact"): 7.00,
                 ("Bueroreinigung", "büroreinigung köln", "Phrase"): 6.50,
                 ("Unterhaltsreinigung", "unterhaltsreinigung köln", "Exact"): 5.50,
                 ("Unterhaltsreinigung", "unterhaltsreinigung köln", "Phrase"): 5.50}

# Ausschließende Keywords (eine gemeinsame Liste für alle Kampagnen), Grund in Klammern.
AUSSCHLUSS = [
    # Jobsuche
    ("job", "Jobsuche"), ("jobs", "Jobsuche"), ("stellenangebot", "Jobsuche"), ("stellenangebote", "Jobsuche"),
    ("minijob", "Jobsuche"), ("gehalt", "Jobsuche"),
    ("lohn", "Jobsuche"), ("stundenlohn", "Jobsuche"), ("teilzeit", "Jobsuche"), ("vollzeit", "Jobsuche"),
    ("aushilfe", "Jobsuche"), ("bewerbung", "Jobsuche"), ("bewerben", "Jobsuche"), ("ausbildung", "Jobsuche"),
    ("kununu", "Jobsuche"), ("indeed", "Jobsuche"), ("stepstone", "Jobsuche"),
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
    # Ergänzt 06.12. (Gebäudereinigung): Beruf und Jobsuche, gilt für alle
    ("quereinsteiger", "Jobsuche"),
    ("gebäudereiniger", "Beruf"), ("tarif", "Beruf"), ("tariflohn", "Beruf"),
    ("mindestlohn", "Beruf"), ("gewerkschaft", "Beruf"), ("ig bau", "Beruf"),
    # Ergänzt 09.12. (KI-Prüfung): Leistungen, die wir über Ads nicht wollen
    ("baureinigung", "andere Leistung"), ("bauendreinigung", "andere Leistung"), ("hotel", "andere Leistung"),
    ("airbnb", "andere Leistung"), ("ferienwohnung", "andere Leistung"), ("messie", "andere Leistung"),
    ("schimmel", "andere Leistung"), ("entrümpelung", "andere Leistung"), ("entruempelung", "andere Leistung"),
    ("winterdienst", "andere Leistung"), ("hausmeister", "andere Leistung"), ("garten", "andere Leistung"),
    # Ergänzt 10.12. (Suchbegriffe vom ersten Tag)
    ("fensterputzer", "andere Leistung"), ("treppenhaus", "andere Leistung"),
    ("treppenhausreinigung", "andere Leistung"), ("weidemann", "fremde Firma"),
    ("firma braun", "fremde Firma"), ("clean nrw", "fremde Firma"),
    # Ergänzt 11.12. (Suchbegriffe 10./11.12.)
    ("klüh", "fremde Firma"), ("nadafa", "fremde Firma"), ("wunderlich", "fremde Firma"),
    ("böhm", "fremde Firma"), ("jto", "fremde Firma"),
    # Ergänzt 14.12. (Suchbegriffe 10.–14.12.)
    ("arnold", "fremde Firma"), ("kramer", "fremde Firma"), ("wisag", "fremde Firma"),
    ("cologne clean", "fremde Firma"), ("industriereiniger", "andere Leistung"),
    # Ergänzt 14.12. vorbeugend (Julian: Punkt 3 „auf jeden Fall“): Kölner Mitbewerber + weitere Jobwörter.
    # Bewusst NICHT „gesucht“ (reinigungsfirma gesucht = Käufer) und „putzfrau“ (putzfrau für büro).
    ("piepenbrock", "fremde Firma"), ("dussmann", "fremde Firma"), ("gegenbauer", "fremde Firma"),
    ("apleona", "fremde Firma"), ("vebego", "fremde Firma"), ("can facility", "fremde Firma"),
    ("ferma", "fremde Firma"), ("wirtz", "fremde Firma"), ("gss", "fremde Firma"),
    ("freiraum24", "fremde Firma"), ("klöckner", "fremde Firma"), ("kölner gebäudedienste", "fremde Firma"),
    ("nebenjob", "Jobsuche"), ("karriere", "Jobsuche"), ("verdienst", "Jobsuche"), ("verdient", "Jobsuche"),
    ("lebenslauf", "Jobsuche"), ("stellenanzeige", "Jobsuche"), ("kleinanzeigen", "Jobsuche"),
    ("putzkraft", "Bewerber"), ("putzhilfe", "Bewerber"), ("reinigungshilfe", "Bewerber"),
]
# 09.12. aus der gemeinsamen Liste genommen (blockieren Käufer, z. B. „reinigungsarbeiten“, „mitarbeiter fest“,
# „stellen sie uns“, Zahlen in Flächenangaben): arbeiten, stelle, stellen, 450, 520, 538, 556, 603, mitarbeiter,
# meister, erfahrungen. mitarbeiter/meister/erfahrungen bleiben nur bei Gebäudereinigung (Bewerber).

# Nur für einzelne Kampagnen: Wörter, die bei Praxis/Büro auch Käufer nutzen
# („reinigungskraft für praxis gesucht“), bei Gebäudereinigung aber fast nur Bewerber/Privat.
# 10.12.: „reinigungskraft“ auch bei Büro aus (Julian „Ja, umsetzen“; Suche „reinigungskraft büro regensburg“),
# 11.12.: auch bei Praxis aus (Julian „Ja“; beide Praxis-Klicks, 9,63 €, kamen von „reinigungskraft …“).
AUSSCHLUSS_KAMPAGNE = {
    "CC Suche Praxis Koeln": [("reinigungskraft", "Bewerber")],
    "CC Suche Buero Koeln": [("reinigungskraft", "Bewerber")],
    "CC Suche Gebaeudereinigung Koeln": [
        ("reinigungskraft", "Bewerber/Privat"), ("putzfrau", "Bewerber/Privat"), ("putzhilfe", "Bewerber/Privat"),
        ("putzkraft", "Bewerber/Privat"), ("gesucht", "Bewerber"),
        ("mitarbeiter", "Jobsuche"), ("meister", "Beruf"), ("erfahrungen", "Jobsuche/Arbeitgeberbewertung"),
    ],
}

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
    "gebaeude": {"kw1": "Gebäudereinigung in Köln", "kw2": "Gebäudereinigung Köln",
                 "zeit": "Früh, abends oder samstags", "zuschlag": "Ohne Zuschlag am Abend",
                 "extra": "Leistungsverzeichnis für Sie", "extra2": "Wechsel zum Fristende",
                 "wer": "Wir reinigen Büros, Kanzleien und Agenturen in Köln, mit festem Team.",
                 "objekt": "Ihr Büro"},
}

# Überschriften, die bei Bewerbern/Privatleuten Klicks anziehen könnten: in Gruppen mit pin2 weglassen.
OHNE_BEI_PIN2 = {"Unzufrieden mit der Reinigung?", "Ständig neue Putzkräfte?", "Wechsel zum Fristende",
                 "Vertretung aus Ihrem Team"}

# Bedingung der Erstreinigung (Variante a), wie auf der Landingpage (erst_bedingung).
BEDINGUNG = "Erstreinigung kostenlos, wenn Sie uns danach beauftragen. Sonst nur Arbeitszeit vor Ort."

# Anruf-Asset (Julian 06.12.2026): eigene Ads-Nummer, im Konto mit Google-Weiterleitungsnummer.
# Dieselbe Nummer und anfrage@ stehen auf allen Landingpages (landingpages.py TEL/MAIL); pruefen() gleicht ab.
ANRUF_ASSET = "0157 92492768"
ADS_MAIL = "anfrage@cleanconnect.de"   # wird an jm@ weitergeleitet; Antworten über das Inbox-Tool aus jm@
# Anruf-Asset nur zu den Bürozeiten (wie auf den Landingpages), Anruf zählt als Conversion ab 60 Sekunden.
ANRUF_ZEITEN = [("Mo–Do", "08:00", "17:00"), ("Fr", "08:00", "16:00")]
ANRUF_MIN_SEKUNDEN = 60

# Suffix der finalen URL (Kontoebene), siehe docs/messkonzept.md
URL_SUFFIX = "utm_source=google&utm_medium=cpc&utm_campaign={campaignid}&utm_content={creative}&utm_term={keyword}"

# Sitelinks (Kontoebene): Text ≤ 25, Beschreibungszeilen ≤ 35. Jede Aussage steht auf der Zielseite.
SITELINKS = [
    ("Büroreinigung", f"{BASIS}bueroreinigung-koeln-c.html", "Büros, Kanzleien und Agenturen", "Früh, abends oder samstags"),
    ("Praxisreinigung", f"{BASIS}praxisreinigung-koeln-c.html", "Arzt-, Zahnarzt- und Physiopraxen", "Nach der letzten Sprechstunde"),
    ("Ablauf & Besichtigung", f"{BASIS}wechsel-koeln.html#ablauf", "In vier Schritten zum Start", "Besichtigung kostenlos"),
    ("Kontakt", f"{BASIS}bueroreinigung-koeln-c.html#anfrage", "Antwort in 24 Std. werktags", "Telefon oder Formular"),
]
# Zusatzinformationen (Kontoebene), je ≤ 25 Zeichen
CALLOUTS = ["Festes Team", "Absprachen auf Deutsch", "Haftpflichtversichert", "Über 20 Kräfte im Einsatz",
            "Fester Monatspreis", "Kostenlose Besichtigung"]


# Botschaftstest ab 09.12.2026 (KI-Prüfung): d und t sind bis auf die Überschrift auf Position 2 gleich und führen
# auf dieselbe c-Seite. Nur Büro testet beide, Praxis und Unterhalt laufen mit d. Die übrigen Überschriften
# nennen weder Deutsch noch festes Team, damit nur Position 2 den Unterschied macht.
BOTSCHAFT = {"d": "Absprachen auf Deutsch", "t": "Immer dasselbe feste Team"}


def anzeigen(g):
    """Responsive Suchanzeigen je Anzeigengruppe, Varianten laut g["anzeigen"]:
    d/t = Botschaftstest (c-Seite), a/c = Fassung vom 06.12. (nur noch Gebäudereinigung, pausiert).
    Rückgabe: Liste von Dicts mit headlines [(text, pin)], descriptions [(text, pin)], url, pfad."""
    x = L[g["leistung"]]
    test = []
    for v in ("d", "t"):
        test.append({
            "variante": v, "url": f"{BASIS}{g['seite']}-c.html",
            "headlines": [
                (x["kw1"], 1), (x["kw2"], 1), (BOTSCHAFT[v], 2),
                ("Kleinere Firma, kein Konzern", None), ("Ein fester Ansprechpartner", None),
                ("Über 20 Kräfte im Einsatz", None), ("Persönlich statt anonym", None),
                (x["zeit"], None), (x["zuschlag"], None), (x["extra"], None),
                ("Erstreinigung frei bei Auftrag", None), ("Haftpflichtversichert", None),
                ("Fester Monatspreis", None), ("Besichtigung kostenlos", None), ("Antwort in 24 Std. werktags", None),
            ],
            "descriptions": [
                (x["wer"], None),
                ("Kleinere Firma statt Konzern. Über 20 Reinigungskräfte und ein fester Ansprechpartner.", None),
                (BEDINGUNG, None),
                ("Fester Monatspreis nach kostenloser Besichtigung. Antwort innerhalb von 24 Std. werktags.", None),
            ],
        })
    gemeinsam_ende = [
        ("Immer dasselbe feste Team", None), ("Haftpflichtversichert", None), ("Fester Monatspreis", None),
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
            ("Über 20 Kräfte im Einsatz", None), (x["zeit"], None), (x["extra"], None),
            ("Ständig neue Putzkräfte?", None),
        ] + gemeinsam_ende,
        "descriptions": [
            (f"Ein festes Team reinigt {x['objekt']}. Absprachen auf Deutsch, ein fester Ansprechpartner.", None),
            ("Kleinere Firma statt Konzern. Über 20 Reinigungskräfte und ein fester Ansprechpartner.", None),
            (x["wer"], None),
            ("Fester Monatspreis nach kostenloser Besichtigung. Antwort innerhalb von 24 Std. werktags.", None),
        ],
    }
    alle = {ad["variante"]: ad for ad in [a, c] + test}
    gewaehlt = [alle[v] for v in g["anzeigen"]]
    for ad in gewaehlt:
        ad["pfad1"], ad["pfad2"] = g["pfad1"], "koeln"
        if g.get("pin2"):
            # Zielgruppe fest auf Position 2, damit Bewerber und Privatleute nicht klicken; andere Fixierungen auf 2 lösen.
            rest = [(t, None if p == 2 else p) for t, p in ad["headlines"][2:] if t not in OHNE_BEI_PIN2]
            ad["headlines"] = ad["headlines"][:2] + [(t, 2) for t in g["pin2"]] + rest
            ad["headlines"] = ad["headlines"][:15]
    return gewaehlt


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
    for g in GRUPPEN:
        ads = {ad["variante"]: ad for ad in anzeigen(g)}
        if "d" in ads and "t" in ads:
            d, t = ads["d"], ads["t"]
            ohne2 = lambda ad: [(h, p) for h, p in ad["headlines"] if p != 2]
            if ohne2(d) != ohne2(t) or d["descriptions"] != t["descriptions"] or d["url"] != t["url"]:
                fehler.append(f"{g['name']}: d und t unterscheiden sich nicht nur auf Position 2")
        for ad in ads.values():
            if ad["variante"] in BOTSCHAFT:
                andere = [b for v, b in BOTSCHAFT.items() if v != ad["variante"]]
                if any(h in andere for h, _ in ad["headlines"]):
                    fehler.append(f"{g['name']}/{ad['variante']}: Botschaft der anderen Variante im Überschriften-Pool")
    for t, url, z1, z2 in SITELINKS:
        if len(t) > 25 or len(z1) > 35 or len(z2) > 35:
            fehler.append(f"Sitelink zu lang: {t}")
        if not url.startswith(BASIS):
            fehler.append(f"Sitelink {t} führt nicht auf eine Ads-Seite: {url}")
    for c in CALLOUTS:
        if len(c) > 25:
            fehler.append(f"Zusatzinformation {len(c)} Zeichen: {c}")
    for gruppe in KEYWORDS:
        if gruppe not in [g["name"] for g in GRUPPEN]:
            fehler.append(f"Keywords für unbekannte Gruppe {gruppe}")
    for gruppe, kw, typ in KEYWORD_PAUSIERT | set(KEYWORD_GEBOT):
        if (kw, typ) not in KEYWORDS.get(gruppe, []):
            fehler.append(f"Pausiertes Keyword oder Gebot ohne Keyword: {gruppe} / {kw} / {typ}")
    def blockiert(neg, kw):
        return f" {neg} " in f" {kw} "
    kw_von = {k["name"]: {kw for g in GRUPPEN if g["kampagne"] == k["name"] for kw, _ in KEYWORDS[g["name"]]}
              for k in KAMPAGNEN}
    for kamp, kws in kw_von.items():
        for a, _ in AUSSCHLUSS + AUSSCHLUSS_KAMPAGNE.get(kamp, []):
            for k in kws:
                if blockiert(a, k):
                    fehler.append(f"Ausschluss „{a}“ blockiert eigenes Keyword „{k}“ ({kamp})")
    for kamp in AUSSCHLUSS_KAMPAGNE:
        if kamp not in kw_von:
            fehler.append(f"Ausschlüsse für unbekannte Kampagne {kamp}")
    for g in GRUPPEN:
        for ad in anzeigen(g):
            if g.get("pin2") and [t for t, p in ad["headlines"] if p == 2] != g["pin2"]:
                fehler.append(f"{g['name']}/{ad['variante']}: Zielgruppe nicht auf Position 2 fixiert")
    sys.path.insert(0, HIER)
    import landingpages
    if landingpages.TEL != ANRUF_ASSET or landingpages.TEL_LINK != "+49" + ANRUF_ASSET.replace(" ", "")[1:]:
        fehler.append(f"Landingpage-Nummer {landingpages.TEL} / {landingpages.TEL_LINK} passt nicht zum Anruf-Asset {ANRUF_ASSET}")
    if landingpages.MAIL != ADS_MAIL:
        fehler.append(f"Landingpage-Mail {landingpages.MAIL} ist nicht {ADS_MAIL}")
    return fehler


# ---------------------------------------------------------------- Export
def schreiben():
    os.makedirs(EXPORT, exist_ok=True)
    gruppe_von = {g["name"]: g for g in GRUPPEN}

    with open(os.path.join(EXPORT, "1-kampagnen-gruppen-keywords.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Campaign", "Campaign Status", "Budget", "Ad Group", "Ad Group Status", "Max CPC",
                    "Keyword", "Criterion Type", "Final URL", "Status"])
        for k in KAMPAGNEN:
            budget = k.get("budget") or f"{k['budget_tag']:.2f}"
            w.writerow([k["name"], k["status"], budget, "", "", "", "", "", "", ""])
        for g in GRUPPEN:
            w.writerow([g["kampagne"], "", "", g["name"], "Enabled", f"{g['cpc']:.2f}", "", "", "", ""])
            for kw, typ in KEYWORDS[g["name"]]:
                schluessel = (g["name"], kw, typ)
                gebot = KEYWORD_GEBOT.get(schluessel)
                w.writerow([g["kampagne"], "", "", g["name"], "", f"{gebot:.2f}" if gebot else "", kw, typ, "",
                            "Paused" if schluessel in KEYWORD_PAUSIERT else "Enabled"])

    with open(os.path.join(EXPORT, "2-ausschluss-keywords.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Campaign", "Keyword", "Criterion Type", "Grund"])
        for k in KAMPAGNEN:
            for a, grund in AUSSCHLUSS + AUSSCHLUSS_KAMPAGNE.get(k["name"], []):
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

    with open(os.path.join(EXPORT, "4-assets.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Art", "Text", "URL", "Zeile 1", "Zeile 2"])
        for t, url, z1, z2 in SITELINKS:
            w.writerow(["Sitelink", t, url, z1, z2])
        for c in CALLOUTS:
            w.writerow(["Zusatzinformation", c, "", "", ""])
        w.writerow(["Anruf", ANRUF_ASSET, "", "; ".join(f"{t} {a}–{b}" for t, a, b in ANRUF_ZEITEN),
                    f"Conversion ab {ANRUF_MIN_SEKUNDEN} s"])
        w.writerow(["URL-Suffix", URL_SUFFIX, "", "", ""])
        w.writerow(["Budget", GEMEINSAMES_BUDGET["name"], "", f"Dezember {GEMEINSAMES_BUDGET['dezember']:.2f} €/Tag",
                    f"ab 05.01. {GEMEINSAMES_BUDGET['ab_0501']:.2f} €/Tag"])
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
          f"{len(AUSSCHLUSS)} Ausschlüsse + {sum(len(v) for v in AUSSCHLUSS_KAMPAGNE.values())} kampagnenbezogen, {sum(len(anzeigen(g)) for g in GRUPPEN)} Anzeigen, {len(SITELINKS)} Sitelinks, {len(CALLOUTS)} Zusatzinfos → {EXPORT}")
