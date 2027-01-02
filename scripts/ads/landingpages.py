"""Landingpages für Google Ads (06.12.2026).

Erzeugt lp/<leistung>-<stadt>-<variante>.html für
  Leistungen: praxisreinigung, bueroreinigung, treppenhausreinigung
  Städte:     koeln, aachen
  Varianten:  a = kostenlose Erstreinigung (bis 2 Std., ohne Vertrag)
              b = nur das Angebot (Leistung, Preis, Ablauf)
              c = Warum Clean Connect (Vergleich: festes Team, Deutsch, Ansprechpartner …)

Die Seiten sind noindex und stehen nicht in der Sitemap. Jede Anzeige verlinkt genau eine Variante,
so lässt sich im Google-Ads-Bericht je Anzeige ablesen, welche Seite besser abschneidet.
Das Formular schickt lp_seite, variante, leistung und stadt mit; statistik.js zählt „Formular“ mit
variante = Seitenkennung.

Ausführen:  python3 scripts/ads/landingpages.py
Texte und Zahlen nur hier ändern, danach neu erzeugen. Preise wie auf den Leistungsseiten (Stand 06.12.2026).
"""
import html
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(os.path.dirname(HIER))
sys.path.insert(0, os.path.join(WURZEL, "scripts", "standorte"))
import bewertungen as BW  # noqa: E402
sys.path.insert(0, os.path.join(WURZEL, "scripts"))
from brutto import ergaenze as brutto_ergaenze  # noqa: E402

ZIEL = os.path.join(WURZEL, "lp")

# ---------------------------------------------------------------- feste Angaben
ANGEBOT_A = {
    "stunden": None,       # Julian 06.12.2026 nachts: keine Stundengrenze; kostenlos nur bei anschließendem Auftrag
    "stundensatz": 32,
}
TEL = "0157 92492768"   # eigene Ads-Nummer (Julian 06.12.2026), nur auf lp/, damit Anrufe eindeutig Ads zuzuordnen sind
TEL_LINK = "+4915792492768"
MAIL = "anfrage@cleanconnect.de"   # eigene Ads-Adresse, wird an jm@ weitergeleitet (Julian 06.12.2026)
WEB3FORMS_KEY = "a1baeef9-3b69-4ddf-b187-aab554abb5ea"

STAEDTE = {
    "koeln": {
        "name": "Köln",
        "gebiet": "Köln und Umgebung",
        "gebiet_lang": "in ganz Köln und im direkten Umland",
        "anfahrt_inkl": True,
    },
    "aachen": {
        "name": "Aachen",
        "gebiet": "Aachen und Umgebung",
        "gebiet_lang": "in Aachen, Würselen, Herzogenrath, Stolberg und Eschweiler",
        # Offen: gilt „Anfahrt inklusive“ auch für Aachen? Bis zur Bestätigung nicht behaupten.
        "anfahrt_inkl": False,
    },
}

STIMMEN = [  # wörtlich aus dem Google-Profil (wie auf der Startseite), keine Team-/Familienbewertungen
    ("Paul R.", "März 2025", 5, "Seit November 2024 haben die unsere Büroreinigung übernommen. Wir sind sehr zufrieden. "
     "Alle deutschsprachig und bislang sehr zuverlässig und ordentlich."),
    ("Louis S.", "November 2026", 5, "Sehr zuverlässige und professionelle Gebäudereinigungsfirma. Die Arbeit wird sauber und "
     "ordentlich erledigt, die Kommunikation ist freundlich und unkompliziert. Absolut empfehlenswert!"),
    ("Andre H.", "November 2026", 5, "Clean Connect reinigt seid vier Monaten bereits unser Tattoostudio und ist unseren "
     "Ansprüchen stets gerecht"),
]

# ---------------------------------------------------------------- Symbole (Linien, 24er Raster)
ICON = {
    "check": '<path d="M5 12.5l4.2 4.2L19 7"/>',
    "x": '<path d="M7 7l10 10M17 7L7 17"/>',
    "team": '<circle cx="9" cy="8" r="3.5"/><circle cx="17" cy="9" r="2.5"/><path d="M2 20a7 7 0 0 1 14 0M15 14.5a5 5 0 0 1 7 5.5"/>',
    "sprache": '<path d="M4 5h11v8H9l-4 3v-3H4z"/><path d="M15 9h5v8h-1v3l-3-3h-4v-2"/>',
    "schild": '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6l8-3z"/><path d="M9 12l2 2 4-4"/>',
    "uhr": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "euro": '<path d="M17 6.5A7 7 0 1 0 17 17.5"/><path d="M4 10h9M4 14h9"/>',
    "mond": '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
    "plan": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h4"/>',
    "haus": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "nachweis": '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M8 12l3 3 5-6"/>',
    "glocke": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 21h4"/>',
    "schnee": '<path d="M12 2v20M4.9 6l14.2 12M19.1 6L4.9 18"/>',
    "telefon": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "stern": '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
    "kalender": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "wechsel": '<path d="M4 8h13l-3-3M20 16H7l3 3"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "glas": '<rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M12 3v18M4 12h16M7 7l2-2M14 15l3-3"/>',
}


def ic(name, cls="ic"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>')


def e(s):
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- Leistungen
def leistungen(stadt):
    S = STAEDTE[stadt]
    anf = " Anfahrt inklusive." if S["anfahrt_inkl"] else ""
    sz = ANGEBOT_A["stundensatz"]
    return {
        "praxisreinigung": {
            "name": "Praxisreinigung",
            "objekt": "Praxis",
            "ihre": "Ihre Praxis",
            "zielgruppe": "Arzt-, Zahnarzt-, Physio- und Therapiepraxen",
            "b_zusatz": "Abends gereinigt, morgens sprechstundenbereit",
            "b_lead": (f"Wir reinigen Arzt-, Zahnarzt-, Physio- und Therapiepraxen nach der letzten Sprechstunde, "
                       f"ohne Zuschlag für den Abend. Nach Ihrem Hygieneplan, mit festem Team und klarer Regelung, "
                       f"was wir übernehmen und was bei Ihrem Team bleibt."),
            "c_lead": ("Wir sind eine kleinere Firma, kein Konzern. Ihre Praxis reinigt immer dasselbe feste Team nach der "
                       "Sprechstunde. Absprachen laufen auf Deutsch, und Ihr Ansprechpartner kennt Ihre Praxis."),
            "a_lead": ("Wir reinigen Ihre Praxis zur Probe, nach Ihrer letzten Sprechstunde. Beauftragen Sie uns danach mit der "
                       "laufenden Reinigung, ist die Erstreinigung kostenlos. So sehen Sie am nächsten Morgen selbst, wie wir arbeiten."),
            "angebot_zeilen": ["Gereinigt wird nach der Sprechstunde, ohne Abendzuschlag.",
                               "Leistungsverzeichnis nach Ihrem Hygieneplan."],
            "umfang_titel": "Was wir in Ihrer Praxis übernehmen",
            "umfang": [
                ("Böden in allen Räumen", "auch in Behandlungsräumen, nach Vorgabe Ihres Hygieneplans"),
                ("Kontaktflächen", "Türgriffe, Lichtschalter, Handläufe und Empfangstheke"),
                ("Patienten- und Personal-WCs", "Waschbecken, Spiegel, Spender auffüllen"),
                ("Wartezimmer, Flure, Personalraum", "inklusive Teeküche"),
                ("Abfälle", "Leeren der normalen Abfälle und Tausch der Beutel"),
            ],
            "umfang_hinweis": ("Desinfektion von Liegen und Geräten zwischen Patienten und die Aufbereitung von "
                               "Medizinprodukten bleiben bei Ihrem Praxisteam. Was genau wir übernehmen, steht im "
                               "Leistungsverzeichnis Ihrer Praxis."),
            "bild_vorher": ("images/praxis/sanitaerreinigung-wc-buero-vorher-400.webp", "images/praxis/sanitaerreinigung-wc-buero-vorher.webp"),
            "bild_nachher": ("images/praxis/sanitaerreinigung-wc-buero-nachher-400.webp", "images/praxis/sanitaerreinigung-wc-buero-nachher.webp"),
            "bild_alt": "WC",
            "bild_text": "Sanitärbereich vor und nach unserer Reinigung",
            # Unten ein anderes Paar als im Kopfbild (Julian 06.12.: nicht zweimal dieselben Fotos)
            "bild2_vorher": ("images/praxis/sanitaerreinigung-waschbecken-vorher-400.webp", "images/praxis/sanitaerreinigung-waschbecken-vorher.webp"),
            "bild2_nachher": ("images/praxis/sanitaerreinigung-waschbecken-nachher-400.webp", "images/praxis/sanitaerreinigung-waschbecken-nachher.webp"),
            "bild2_alt": "Waschbecken",
            "bild2_text": "Waschbecken vor und nach unserer Reinigung",
            "c_vergleich": [
                ("Großer Dienstleister, ständig neue Zuständige", "Kleinere Firma: Sie kennen Ihr Team und Ihren Ansprechpartner", "telefon"),
                ("Jede Woche andere Reinigungskräfte", "Ein festes Team, Vertretung aus demselben Team", "team"),
                ("Absprachen, die nicht ankommen", "Absprachen auf Deutsch, ein fester Ansprechpartner", "sprache"),
                ("Unklar, wer bei Schäden haftet", "Betriebshaftpflicht, ein Ansprechpartner", "schild"),
                ("Unklar, wer was macht", "Leistungsverzeichnis nach Ihrem Hygieneplan", "plan"),
                ("Preis erst nach langem Hin und Her", "Fester Monatspreis, schriftlich mit Leistungsverzeichnis", "euro"),
            ],
            "faq": [
                ("Reinigen Sie nach unserem Hygieneplan?",
                 "Ja. Grundlage ist immer der Hygieneplan Ihrer Praxis. Er legt fest, welche Flächen wie gereinigt oder "
                 "desinfiziert werden. Daraus schreiben wir das Leistungsverzeichnis für Ihre Praxis."),
                ("Wann wird gereinigt?",
                 "Nach der letzten Sprechstunde. Wann genau, richtet sich nach Ihren Sprechzeiten. Für den Abend berechnen "
                 "wir keinen Zuschlag. Eine Grundreinigung legen wir auf das Wochenende."),
                ("Was kostet die Praxisreinigung?",
                 "Das hängt von Fläche, Räumen und Häufigkeit ab. Nach einer kostenlosen Besichtigung oder anhand von Fotos "
                 "bekommen Sie einen festen Monatspreis, schriftlich und ohne versteckte Kosten. Für den Abend berechnen wir keinen Zuschlag."),
                ("Wer desinfiziert Liegen und Geräte?",
                 "Ihr Praxisteam, zwischen den Patienten. Auch Medizinprodukte und Instrumente bleiben bei Ihnen. Wir "
                 "übernehmen Böden, Kontaktflächen, WCs, Wartezimmer und Personalräume."),
            ],
        },
        "bueroreinigung": {
            "name": "Büroreinigung",
            "objekt": "Büro",
            "ihre": "Ihr Büro",
            "zielgruppe": "Büros, Kanzleien und Agenturen",
            "b_zusatz": "Fester Preis, festes Team",
            "b_lead": (f"Wir reinigen Büros, Kanzleien und Agenturen früh morgens, abends oder am Wochenende, "
                       f"außerhalb Ihrer Arbeitszeiten. Mit festem Monatspreis und einem festen Team."),
            "c_lead": ("Wir sind eine kleinere Firma, kein Konzern. Ihr Büro reinigt immer dasselbe feste Team. Absprachen "
                       "laufen auf Deutsch, und Sie haben einen Ansprechpartner, den Sie direkt erreichen."),
            "a_lead": ("Wir reinigen Ihr Büro zur Probe. Beauftragen Sie uns danach mit der laufenden Reinigung, ist die "
                       "Erstreinigung kostenlos. Haben Sie schon eine Reinigungsfirma, sehen Sie den Unterschied direkt im Vergleich."),
            "angebot_zeilen": ["Früh morgens, abends oder samstags, ohne Zuschlag.",
                               "Leistungsverzeichnis für Ihr Büro."],
            "umfang_titel": "Was zur Büroreinigung gehört",
            "umfang": [
                ("Arbeitsplätze", "freie Schreibtischflächen, Türgriffe, Lichtschalter, Papierkörbe"),
                ("Böden", "saugen und wischen in allen Räumen"),
                ("Besprechung und Empfang", "Tische, Stühle, Glastüren, Empfangstheke, Eingang"),
                ("Teeküche", "Arbeitsflächen, Spüle, Kühlschrank außen"),
                ("Sanitär", "WC, Waschbecken, Spiegel, Seife und Papier auffüllen"),
            ],
            "umfang_hinweis": ("Bei Bedarf dazu: Fenster innen und außen, Grundreinigung der Böden, Teppichreinigung. "
                               "Was genau und wie oft, legen wir im Leistungsverzeichnis fest."),
            "bild_vorher": ("images/praxis/bueroreinigung-teekueche-spuele-vorher-400.webp", "images/praxis/bueroreinigung-teekueche-spuele-vorher.webp"),
            "bild_nachher": ("images/praxis/bueroreinigung-teekueche-spuele-nachher-400.webp", "images/praxis/bueroreinigung-teekueche-spuele-nachher.webp"),
            "bild_alt": "Teeküche mit Spüle",
            "bild_text": "Teeküche vor und nach unserer Reinigung",
            "bild2_vorher": ("images/praxis/fensterreinigung-buerofenster-vorher-400.webp", "images/praxis/fensterreinigung-buerofenster-vorher.webp"),
            "bild2_nachher": ("images/praxis/fensterreinigung-buerofenster-nachher-400.webp", "images/praxis/fensterreinigung-buerofenster-nachher.webp"),
            "bild2_alt": "Bürofenster",
            "bild2_text": "Bürofenster vor und nach unserer Reinigung",
            "c_vergleich": [
                ("Großer Dienstleister, ständig neue Zuständige", "Kleinere Firma: Sie kennen Ihr Team und Ihren Ansprechpartner", "telefon"),
                ("Jede Woche andere Reinigungskräfte", "Ein festes Team, Vertretung aus demselben Team", "team"),
                ("Absprachen, die nicht ankommen", "Absprachen auf Deutsch, ein fester Ansprechpartner", "sprache"),
                ("Unklar, wer bei Schäden haftet", "Betriebshaftpflicht, ein Ansprechpartner", "schild"),
                ("Niemand erreichbar, wenn etwas fehlt", "Antwort innerhalb von 24 Stunden an Werktagen", "uhr"),
                ("Preis erst nach langem Hin und Her", "Fester Monatspreis, schriftlich mit Leistungsverzeichnis", "euro"),
            ],
            "faq": [
                ("Wann reinigen Sie?",
                 "Früh morgens, abends oder am Wochenende, außerhalb Ihrer Arbeitszeiten. Abends und samstags berechnen "
                 "wir keinen Zuschlag, nur Einsätze nachts sowie an Sonn- und Feiertagen kosten mehr."),
                ("Was kostet die Büroreinigung?",
                 "Das hängt von Fläche, Arbeitsplätzen und Häufigkeit ab. Nach einer kostenlosen Besichtigung oder anhand von Fotos "
                 "bekommen Sie einen festen Monatspreis, schriftlich und ohne versteckte Kosten."),
                ("Wir haben schon eine Reinigungsfirma. Wie klappt der Wechsel?",
                 "Wir richten den Start nach Ihrer Kündigungsfrist und schreiben das Leistungsverzeichnis, gern auf Basis "
                 "des alten. Noch während der alten Laufzeit reinigen wir einmal zur Probe. Der erste reguläre Einsatz liegt "
                 "direkt nach dem letzten Tag der alten Firma."),
                ("Wer reinigt bei uns?",
                 "Ein festes Team für Ihr Objekt. Fällt jemand aus, übernimmt eine "
                 "Vertretung aus demselben Team. Absprachen laufen auf Deutsch."),
            ],
        },
        "treppenhausreinigung": {
            "name": "Treppenhausreinigung",
            "objekt": "Treppenhaus",
            "ihre": "Ihr Treppenhaus",
            "zielgruppe": "Hausverwaltungen, Eigentümergemeinschaften und Vermieter",
            "b_zusatz": "Feste Pauschale, Nachweis je Einsatz",
            "b_lead": ("Wir reinigen Treppenhäuser für Hausverwaltungen, Eigentümergemeinschaften und Vermieter. "
                       "Sie zahlen eine feste Pauschale pro Monat, sehen jeden Einsatz und bekommen Mängel direkt gemeldet."),
            "c_lead": ("Wir sind eine kleinere Firma, kein Konzern. Ihr Haus reinigt immer dasselbe feste Team, das Mieter "
                       "und Verwaltung ansprechen können. Absprachen auf Deutsch, Nachweis für jeden Einsatz."),
            "a_lead": ("Wir reinigen Ihr Treppenhaus zur Probe. Beauftragen Sie uns danach mit der laufenden Reinigung, ist die "
                       "Erstreinigung kostenlos. So sehen Sie und Ihre Mieter, wie wir arbeiten, bevor Sie sich entscheiden."),
            "angebot_zeilen": ["Feste Pauschale, keine Abrechnung nach Minuten.",
                               "Mehrere Häuser einer Verwaltung: Staffelpreise."],
            "umfang_titel": "Was zur Treppenhausreinigung gehört",
            "umfang": [
                ("Stufen und Podeste", "kehren und feucht wischen"),
                ("Handläufe und Geländer", "abwischen"),
                ("Eingangsbereich und Hausflur", "Fußmatten absaugen, Briefkastenanlage und Klingel"),
                ("Eingangstür", "Glas innen, Lichtschalter"),
                ("Auf Wunsch", "Fensterbänke, Treppenhausfenster, Keller- und Dachbodengänge, Aufzugskabine"),
            ],
            "umfang_hinweis": ("Was im Einzelnen vereinbart ist, steht im Leistungsverzeichnis für jedes Haus. Die Reinigung "
                               "gemeinsam genutzter Flächen gehört zu den umlagefähigen Betriebskosten (§ 2 Nr. 9 BetrKV), "
                               "wenn der Mietvertrag das vorsieht."),
            "bild_einzeln": ("images/treppenhausreinigung-wohnanlage-koeln-560.webp", "images/treppenhausreinigung-wohnanlage-koeln.webp"),
            "bild_alt": "Gereinigtes Treppenhaus einer Wohnanlage",
            "bild_text": "Treppenhaus einer Wohnanlage, die wir betreuen",
            "c_vergleich": [
                ("Großer Dienstleister, ständig neue Zuständige", "Kleinere Firma: Sie kennen Ihr Team und Ihren Ansprechpartner", "telefon"),
                ("Abrechnung nach Minuten", "Feste Pauschale pro Monat und Treppenhaus", "euro"),
                ("Keiner weiß, ob wirklich geputzt wurde", "Nachweis für jeden Einsatz", "nachweis"),
                ("Defekte Lampen bleiben wochenlang", "Wir melden Mängel direkt an die Verwaltung", "glocke"),
                ("Jede Woche andere Leute im Haus", "Festes Team, Absprachen auf Deutsch", "team"),
                ("Unklar, wer bei Schäden haftet", "Betriebshaftpflicht, ein Ansprechpartner", "schild"),
            ],
            "faq": [
                ("Was kostet die Treppenhausreinigung?",
                 "Sie zahlen eine feste Pauschale pro Monat und Treppenhaus, keine Abrechnung nach Minuten. Wie hoch sie ist, hängt von "
                 "Etagen und Häufigkeit ab. Das klären wir bei der kostenlosen Besichtigung. Für mehrere Häuser einer Verwaltung gibt es Staffelpreise."),
                ("Kann ich die Kosten auf die Mieter umlegen?",
                 "Ja, wenn der Mietvertrag das vorsieht. Die Reinigung gemeinsam genutzter Flächen gehört zu den "
                 "Betriebskosten (§ 2 Nr. 9 BetrKV). Unsere Rechnungen weisen die Leistung so aus, dass Sie sie direkt "
                 "übernehmen können."),
                ("Wie sehe ich, dass gereinigt wurde?",
                 "Sie bekommen einen Nachweis für jeden Einsatz. Das hilft bei Rückfragen von Mietern und bei der "
                 "Nebenkostenabrechnung."),
                ("Übernehmen Sie auch den Winterdienst?",
                 "Ja, Gehweg und Hauseingang im Winter übernehmen wir auf Wunsch mit, separat vereinbart."),
            ],
        },
    }


# ---------------------------------------------------------------- Varianten
VARIANTEN = {
    "a": {"name": "Erstreinigung gratis bei Auftrag", "cta": "Erstreinigung anfragen", "cta_kurz": "Erstreinigung anfragen"},
    "b": {"name": "Angebot", "cta": "Angebot anfordern", "cta_kurz": "Angebot anfordern"},
    "c": {"name": "Festes deutschsprachiges Team", "cta": "Angebot anfordern", "cta_kurz": "Angebot anfordern"},
    "d": {"name": "Glasreinigung zum Start", "cta": "Angebot mit Startbonus anfordern", "cta_kurz": "Angebot anfordern"},
}


def erst_bedingung(S):
    sz = ANGEBOT_A["stundensatz"]
    return (f"Die Erstreinigung ist kostenlos, wenn Sie uns danach mit der laufenden Reinigung beauftragen, egal wie "
            f"lange sie dauert. Das gilt einmal je Objekt für Neukunden {S['gebiet_lang']}. Kommt kein Auftrag "
            f"zustande, berechnen wir nur die Arbeitszeit vor Ort mit {sz}&nbsp;€ netto pro Stunde. Anfahrt und Material "
            f"sind inklusive.")


GLAS_BEDINGUNG = ("Der Startbonus gilt für Neukunden, die uns mit der laufenden Reinigung beauftragen. Ob die erste "
                  "Glasreinigung vergünstigt oder kostenlos ist, hängt von der Größe des Objekts und der Glasfläche ab. "
                  "Das steht vorher schriftlich in Ihrem Angebot.")


def hero(v, L, S, lid):
    st = ANGEBOT_A["stunden"]
    if v == "a":
        h1 = f"{L['name']} in&nbsp;{S['name']}<br><em>Die erste Reinigung gratis, wenn Sie bleiben</em>"
        lead = L["a_lead"]
        karte = f"""
      <div class="karte karte-angebot rv d2">@@BILD@@
        <div class="k-label">Für Neukunden</div>
        <div class="k-gross">0&nbsp;€</div>
        <div class="k-unter">für Ihre Erstreinigung, wenn Sie uns danach mit der laufenden Reinigung beauftragen</div>
        <ul class="k-liste">
          <li>{ic('check')}Kein Auftrag? Dann nur die Arbeitszeit vor Ort, {ANGEBOT_A['stundensatz']}&nbsp;€ netto pro Stunde</li>
          <li>{ic('check')}Anfahrt und Material inklusive</li>
          <li>{ic('check')}Danach ein Angebot mit festem Monatspreis</li>
        </ul>
      </div>"""
    elif v == "b":
        h1 = f"{L['name']} in&nbsp;{S['name']}<br><em>{L['b_zusatz']}</em>"
        lead = L["b_lead"]
        zeilen = "".join(f"<li>{ic('check')}{z}</li>" for z in L["angebot_zeilen"] + ["Antwort innerhalb von 24 Stunden an Werktagen"])
        karte = f"""
      <div class="karte karte-preis rv d2">@@BILD@@
        <div class="k-label">{L['name']} · Ihr Angebot</div>
        <div class="k-titel">Fester Monatspreis</div>
        <div class="k-unter">Besichtigung und Angebot kostenlos und unverbindlich</div>
        <ul class="k-liste">{zeilen}</ul>
      </div>"""
    elif v == "d":
        h1 = f"{L['name']} in&nbsp;{S['name']}<br><em>mit Glasreinigung zum Start</em>"
        lead = ("Beauftragen Sie uns mit der laufenden Reinigung, bekommen Sie die erste Glasreinigung vergünstigt oder "
                "sogar kostenlos. Wie viel genau, hängt von der Größe Ihres Objekts ab und steht schwarz auf weiß in Ihrem Angebot.")
        karte = f"""
      <div class="karte karte-preis rv d2">@@BILD@@
        <div class="k-label">Startbonus für Neukunden</div>
        <div class="k-titel">Glasreinigung zum Start</div>
        <div class="k-unter">vergünstigt oder kostenlos, je nach Objektgröße</div>
        <ul class="k-liste">
          <li>{ic('check')}Wenn Sie uns mit der laufenden Reinigung beauftragen</li>
          <li>{ic('check')}Fenster und Glasflächen, abgestimmt auf Ihr Objekt</li>
          <li>{ic('check')}Der genaue Bonus steht in Ihrem Angebot</li>
        </ul>
      </div>"""
    else:
        h1 = f"{L['name']} in&nbsp;{S['name']}<br>Ihr Team spricht Deutsch, <em>und Sie kennen es beim Namen</em>"
        lead = L["c_lead"]
        name, datum, _, _ = STIMMEN[0]
        karte = f"""
      <figure class="karte karte-team rv d2">
@@BILD@@
        <figcaption class="kt-zitat">
          <div class="st-sterne" role="img" aria-label="5 von 5 Sternen">{''.join(ic('stern', 'ic st') for _ in range(5))}</div>
          <blockquote>„Alle deutschsprachig und bislang sehr zuverlässig und ordentlich.“</blockquote>
          <span>{e(name)} · Büroreinigung seit 2024 · Google-Bewertung</span>
        </figcaption>
      </figure>"""
    karte = karte.replace("@@BILD@@", bildkopf(L))
    cta = VARIANTEN[v]["cta"]
    # Suchwort-Abgleich (20.12.2026): Büro-Anzeigen laufen auch auf „gewerbereinigung köln“ und
    # „unterhaltsreinigung köln“. lp.js tauscht den Leistungsnamen in Label und H1 passend zum utm_term.
    if L["name"] == "Büroreinigung":
        kw = f'<span data-kw>{L["name"]}</span>'
        h1 = h1.replace(L["name"], kw, 1)
        label_name = kw
    else:
        label_name = L["name"]
    # Variante c hatte im ersten Bildschirm kein Angebot (Umami 30.11.–19.12.: 69 % Absprung, 0 Anfragen)
    zusage = (f'<p class="hzusage rv d3">{ic("check")}Besichtigung und Angebot kostenlos · fester Monatspreis</p>'
              if v == "c" else "")
    return ohne_einblenden(f"""
<section class="hero" aria-labelledby="h1">
  <div class="wrap hero-grid">
    <div>
      <div class="hlabel rv"><span class="hldot"></span>{label_name} · {S['gebiet']}</div>
      <h1 id="h1" class="rv d1">{h1}</h1>
      <p class="lead rv d2">{lead}</p>
      <div class="hbtns rv d3">
        <a href="#anfrage" class="btn btn-p">{cta} &rarr;</a>
        <a href="tel:{TEL_LINK}" class="btn btn-g">{ic('telefon')}{TEL}</a>
      </div>{zusage}
      <a class="hmail" href="mailto:{MAIL}">{ic('mail')}Oder direkt an <b>{MAIL}</b></a>
      <a class="hsterne rv d3" href="#stimmen">{''.join(ic('stern', 'ic st') for _ in range(5))}<span><b>{BW.SCHNITT}</b> von 5 · {BW.ANZAHL} Google-Bewertungen</span></a>
    </div>{karte}
  </div>
</section>""")


# ---------------------------------------------------------------- Bildtest im Hero
# Seit 09.12.2026 fest das Teamfoto (KI-Prüfung: bei wenig Klicks nicht Bild und Text gleichzeitig variieren); vorher Zufall.
# Die Wahl wird als ?bild=… in die
# Adresse geschrieben (Umami zählt Aufrufe je Bild, Neuladen zeigt dasselbe Bild) und geht mit jeder Anfrage und jedem
# Ereignis mit. ?bild=team|kontakt|vorher erzwingt ein Bild (Durchsicht, Screenshots).
VN_TREPPE = ("images/praxis/bauendreinigung-granittreppe-vorher-400.webp", "images/praxis/bauendreinigung-granittreppe-nachher-400.webp", "Treppe")


def bildkopf(L):
    if L and "bild_vorher" in L:
        vorher, nachher, was = L["bild_vorher"][0], L["bild_nachher"][0], L["bild_alt"]
    else:
        vorher, nachher, was = VN_TREPPE
    varianten = {
        "team": f"""<img src="../images/reinigung-verkaufsraum-harley-davidson-koeln-560.webp" width="560" height="871" fetchpriority="high" style="object-position:50% 42%" alt="Mitarbeiter von Clean Connect bei der Reinigung eines Verkaufsraums"><span class="kb-tag">Unser Team im Einsatz</span>""",
        "kontakt": f"""<img src="../images/ansprechpartnerin-kundenbetreuung-clean-connect-720.webp" width="720" height="720" fetchpriority="high" style="object-position:50% 28%" alt="Ansprechpartnerin der Kundenbetreuung von Clean Connect"><span class="kb-tag">Ihre feste Ansprechpartnerin</span>""",
        "vorher": f"""<div class="kb-vn"><div><img src="../{vorher}" width="400" height="400" fetchpriority="high" alt="{e(was)} vorher"><span class="kb-tag">Vorher</span></div><div><img src="../{nachher}" width="400" height="400" alt="{e(was)} nachher"><span class="kb-tag kb-tag-n">Nachher</span></div></div>""",
    }
    tpl = "".join(f'<template data-bild="{k}">{h}</template>' for k, h in varianten.items())
    return (f'\n        <div class="kbild" id="kbild"></div>{tpl}'
            "<script>(function(){var t=[].slice.call(document.querySelectorAll('template[data-bild]')),"
            "u=new URL(location.href),q=u.searchParams.get('bild'),w=t.filter(function(x){return x.dataset.bild===q})[0]"
            "||t.filter(function(x){return x.dataset.bild==='team'})[0];document.getElementById('kbild').appendChild(w.content.cloneNode(true));"
            "window.LP_BILD=w.dataset.bild;document.body.setAttribute('data-bild',w.dataset.bild);"
            "if(q!==w.dataset.bild){u.searchParams.set('bild',w.dataset.bild);try{history.replaceState(null,'',u)}catch(e){}}})();</script>")


def ohne_einblenden(s):
    """Oberhalb der Falz nichts animieren: Inhalt sofort sichtbar (LCP, Anzeigenqualität)."""
    import re
    s = re.sub(r'class="rv(?: d\d)?"', '', s)
    return re.sub(r' rv(?: d\d)?(?=")', '', s)


def leiste(v, L):
    if L["objekt"] == "Treppenhaus":
        punkte = [("euro", "Feste Pauschale"), ("nachweis", "Nachweis je Einsatz"), ("team", "Festes Team"), ("schild", "Haftpflichtversichert")]
    elif L["objekt"] == "Praxis":
        punkte = [("mond", "Nach der Sprechstunde"), ("plan", "Nach Ihrem Hygieneplan"), ("team", "Festes Team"), ("sprache", "Absprachen auf Deutsch")]
    else:
        punkte = [("uhr", "Außerhalb Ihrer Arbeitszeit"), ("team", "Festes Team"), ("sprache", "Absprachen auf Deutsch"), ("schild", "Haftpflichtversichert")]
    li = "".join(f"<li>{ic(i)}<span>{t}</span></li>" for i, t in punkte)
    return f'<div class="leiste"><ul class="wrap">{li}</ul></div>'


def abschnitt_variante(v, L, S):
    st, sz = ANGEBOT_A["stunden"], ANGEBOT_A["stundensatz"]
    if v == "a":
        return f"""
<section class="sec" id="ablauf" aria-labelledby="h-ablauf">
  <div class="wrap">
    <div class="snum rv">So läuft es</div>
    <h2 class="sh rv d1" id="h-ablauf">Erstreinigung in drei Schritten</h2>
    <ol class="schritte">
      <li class="rv"><span class="nr">1</span><h3>Anfrage</h3><p>Formular ausfüllen oder anrufen. Wir melden uns innerhalb von 24 Stunden an Werktagen und vereinbaren einen Termin.</p></li>
      <li class="rv d1"><span class="nr">2</span><h3>Erstreinigung</h3><p>Wir reinigen {L['ihre']} zur Probe. Dabei sehen wir, was Ihr Objekt braucht, und Sie sehen, wie wir arbeiten.</p></li>
      <li class="rv d2"><span class="nr">3</span><h3>Angebot</h3><p>Sie bekommen ein Angebot mit festem Monatspreis. Beauftragen Sie uns, ist die Erstreinigung kostenlos.</p></li>
    </ol>
    <div class="bedingung rv">
      {ic('plan')}
      <p><b>Die Bedingungen, kurz und ehrlich:</b> {erst_bedingung(S)}</p>
    </div>
  </div>
</section>"""
    if v == "d":
        return f"""
<section class="sec" id="ablauf" aria-labelledby="h-ablauf">
  <div class="wrap">
    <div class="snum rv">So läuft es</div>
    <h2 class="sh rv d1" id="h-ablauf">In vier Schritten zum Start mit Glasreinigung</h2>
    <ol class="schritte schritte-4">
      <li class="rv"><span class="nr">1</span><h3>Anfrage</h3><p>Formular oder Anruf. Wir melden uns innerhalb von 24 Stunden an Werktagen.</p></li>
      <li class="rv d1"><span class="nr">2</span><h3>Besichtigung</h3><p>Kostenlos vor Ort oder anhand von Fotos. Dabei schauen wir uns auch die Glasflächen an.</p></li>
      <li class="rv d2"><span class="nr">3</span><h3>Angebot mit Startbonus</h3><p>Fester Monatspreis für die laufende Reinigung, dazu Ihr Bonus für die erste Glasreinigung, schriftlich.</p></li>
      <li class="rv d3"><span class="nr">4</span><h3>Start</h3><p>Ihr festes Team legt los, und die erste Glasreinigung kommt zum Start dazu.</p></li>
    </ol>
    <div class="bedingung rv">
      {ic('glas')}
      <p><b>Die Bedingungen, kurz und ehrlich:</b> {GLAS_BEDINGUNG}</p>
    </div>
  </div>
</section>"""
    if v == "b":
        return f"""
<section class="sec" id="angebot" aria-labelledby="h-angebot">
  <div class="wrap preis-grid">
    <div>
      <div class="snum rv">Ihr Angebot</div>
      <h2 class="sh rv d1" id="h-angebot">In vier Schritten zum festen Preis</h2>
      <p class="sp rv d2">Jedes Objekt ist anders. Deshalb bekommen Sie keinen Preis aus der Ferne, sondern einen festen Monatspreis für {L['ihre']}, schriftlich und mit Leistungsverzeichnis. Ohne versteckte Kosten.</p>
    </div>
    <ol class="schritte schritte-eng rv d1">
      <li><span class="nr">1</span><h3>Anfrage</h3><p>Formular oder Anruf. Antwort innerhalb von 24 Stunden an Werktagen.</p></li>
      <li><span class="nr">2</span><h3>Besichtigung</h3><p>Kostenlos vor Ort, oder anhand von Fotos und Grundriss.</p></li>
      <li><span class="nr">3</span><h3>Fester Preis</h3><p>Angebot mit festem Monatspreis und Leistungsverzeichnis.</p></li>
      <li><span class="nr">4</span><h3>Start</h3><p>Ihr festes Team legt los, Ihr Ansprechpartner fragt nach den ersten Einsätzen nach.</p></li>
    </ol>
  </div>
</section>"""
    zeilen = "".join(
        f'<tr><td><span class="t-alt">{ic("x", "ic ic-x")}{alt}</span></td><td><span class="t-neu">{ic(i)}{neu}</span></td></tr>'
        for alt, neu, i in L["c_vergleich"])
    return f"""
<section class="sec" id="warum" aria-labelledby="h-warum">
  <div class="wrap">
    <div class="snum rv">Warum Clean Connect</div>
    <h2 class="sh rv d1" id="h-warum">Persönlich statt anonym</h2>
    <p class="sp rv d2">Die meisten, die uns anfragen, hatten schon eine Reinigungsfirma. Gewechselt haben sie fast immer aus denselben Gründen: ständig neue Leute, niemand erreichbar, Absprachen, die nicht ankommen. So machen wir es.</p>
    <div class="tabelle-wrap rv">
      <table class="vergleich">
        <thead><tr><th scope="col">Oft erlebt</th><th scope="col">Bei Clean Connect</th></tr></thead>
        <tbody>{zeilen}</tbody>
      </table>
    </div>
    <div class="kpis rv">
      <div class="kpi"><strong>20+</strong><span>Reinigungskräfte im Einsatz</span></div>
      <div class="kpi"><strong>24&nbsp;h</strong><span>bis zur Antwort an Werktagen</span></div>
      <div class="kpi"><strong>{BW.SCHNITT}</strong><span>von 5 bei {BW.ANZAHL} Google-Bewertungen</span></div>
    </div>
  </div>
</section>"""


def umfang(L):
    li = "".join(f"<li>{ic('check')}<div><b>{t}</b><span>{d}</span></div></li>" for t, d in L["umfang"])
    return f"""
<section class="sec" id="leistung" aria-labelledby="h-leistung">
  <div class="wrap umfang-grid">
    <div>
      <div class="snum rv">Leistung</div>
      <h2 class="sh rv d1" id="h-leistung">{L['umfang_titel']}</h2>
      <p class="sp rv d2">Für {L['zielgruppe']}.</p>
      <ul class="umfang rv d1">{li}</ul>
      <p class="klein rv">{L['umfang_hinweis']}</p>
    </div>
    {bilder(L)}
  </div>
</section>"""


def bilder(L):
    if "bild_einzeln" in L:
        k, g = L["bild_einzeln"]
        return f"""<figure class="foto rv d2"><img src="../{g}" srcset="../{k} 560w, ../{g} 1000w" sizes="(min-width:900px) 40vw, 100vw" loading="lazy" alt="{e(L['bild_alt'])}"><figcaption>{L['bild_text']}</figcaption></figure>"""
    # bild2_* = anderes Paar als im Kopfbild (bildkopf nutzt bild_*), damit dieselben Fotos nicht zweimal erscheinen
    k = "bild2_" if "bild2_vorher" in L else "bild_"
    vk, vg = L[k + "vorher"]
    nk, ng = L[k + "nachher"]
    alt, text = L[k + "alt"], L[k + "text"]
    return f"""<figure class="vn rv d2">
      <div class="vn-paar">
        <div><img src="../{vg}" srcset="../{vk} 400w, ../{vg} 900w" sizes="(min-width:900px) 20vw, 50vw" loading="lazy" alt="{e(alt)} vorher"><span class="vn-tag">Vorher</span></div>
        <div><img src="../{ng}" srcset="../{nk} 400w, ../{ng} 900w" sizes="(min-width:900px) 20vw, 50vw" loading="lazy" alt="{e(alt)} nachher"><span class="vn-tag vn-tag-n">Nachher</span></div>
      </div>
      <figcaption>{text}. Echte Fotos aus unseren Einsätzen.</figcaption>
    </figure>"""


def stimmen():
    karten = "".join(
        f'<figure class="stimme rv{" d" + str(i) if i else ""}"><div class="st-sterne" role="img" aria-label="{n} von 5 Sternen">'
        f'{"".join(ic("stern", "ic st") for _ in range(n))}</div><blockquote>„{e(t)}“</blockquote>'
        f'<figcaption>{e(name)} · {datum} · Google</figcaption></figure>'
        for i, (name, datum, n, t) in enumerate(STIMMEN))
    return f"""
<section class="sec" id="stimmen" aria-labelledby="h-stimmen">
  <div class="wrap">
    <div class="snum rv">Bewertungen</div>
    <h2 class="sh rv d1" id="h-stimmen">{BW.SCHNITT} von 5 bei {BW.ANZAHL} Google-Bewertungen</h2>
    <div class="stimmen">{karten}</div>
    <p class="klein rv">{BW.SATZ} Die Auswahl ist wörtlich aus dem Profil übernommen, Namen sind abgekürzt. Wir prüfen nicht selbst, ob jede Bewertung von einem Kunden stammt. Google prüft Bewertungen nach seinen eigenen Richtlinien. <a href="{BW.PROFIL}" rel="noopener" target="_blank">Alle Bewertungen auf Google</a></p>
  </div>
</section>"""


def formular(v, L, S, lid):
    st = ANGEBOT_A["stunden"]
    titel = {"a": "Erstreinigung anfragen", "b": "Angebot anfordern", "c": "Angebot anfordern", "d": "Angebot mit Startbonus anfordern"}[v]
    box = {
        "a": f"<b>Ihr Angebot:</b> Erstreinigung kostenlos, wenn Sie uns danach beauftragen. Sonst nur die Arbeitszeit vor Ort, {ANGEBOT_A['stundensatz']}&nbsp;€ netto pro Stunde, Anfahrt inklusive.",
        "d": "<b>Ihr Startbonus:</b> erste Glasreinigung vergünstigt oder kostenlos, wenn Sie uns mit der laufenden Reinigung beauftragen. Je nach Objektgröße.",
        "b": f"<b>Kostenlos und unverbindlich:</b> Besichtigung vor Ort oder Angebot anhand von Fotos.",
        "c": f"<b>Kostenlos und unverbindlich:</b> Besichtigung vor Ort oder Angebot anhand von Fotos.",
    }[v]
    nachricht = {"a": "Ich möchte eine Erstreinigung anfragen.", "b": "", "c": "", "d": ""}[v]
    feld_firma = {"Praxis": "Praxis", "Büro": "Firma", "Treppenhaus": "Hausverwaltung oder Eigentümer"}[L["objekt"]]
    platz = {"Praxis": "z. B. Zahnarztpraxis, 120 m², 3 Behandlungsräume, Sprechstunde bis 18 Uhr",
             "Büro": "z. B. 200 m², 12 Arbeitsplätze, 2-mal pro Woche",
             "Treppenhaus": "z. B. 3 Häuser, je 4 Etagen, wöchentlich"}[L["objekt"]]
    betreff = f"Ads-Anfrage {L['name']} {S['name']} ({VARIANTEN[v]['name']})"
    return f"""
<section class="sec" id="anfrage" aria-labelledby="h-anf">
  <div class="wrap kgrid">
    <div>
      <div class="snum rv">Anfrage</div>
      <h2 class="sh rv d1" id="h-anf">{titel}</h2>
      <p class="sp rv d2">Ein paar Angaben genügen. Wir melden uns innerhalb von 24 Stunden an Werktagen.</p>
      <div class="person rv">
        <img src="../images/ansprechpartnerin-kundenbetreuung-clean-connect.webp" width="72" height="72" loading="lazy" alt="Ansprechpartnerin der Kundenbetreuung von Clean Connect">
        <div><b>Persönliche Kundenbetreuung</b><small>Ein Ansprechpartner für Angebot, Start und alles danach</small></div>
      </div>
      <ul class="kontakt rv">
        <li>{ic('telefon')}<a href="tel:{TEL_LINK}">{TEL}</a></li>
        <li>{ic('mail')}<a href="mailto:{MAIL}">{MAIL}</a></li>
        <li>{ic('uhr')}Mo–Do 8–17, Fr 8–16, Sa 9–12 Uhr</li>
      </ul>
      <div class="offerbox rv">{box}</div>
    </div>
    <form id="form" class="rv d1" novalidate data-lp="{lid}">
      <div class="frow">
        <div class="ff"><label for="f-name">Name *</label><input id="f-name" name="name" type="text" autocomplete="name" required aria-describedby="e-name"><span class="ferr" id="e-name" aria-live="polite"></span></div>
        <div class="ff"><label for="f-firma">{feld_firma} *</label><input id="f-firma" name="firma" type="text" autocomplete="organization" required aria-describedby="e-firma"><span class="ferr" id="e-firma" aria-live="polite"></span></div>
      </div>
      <div class="frow">
        <div class="ff"><label for="f-tel">Telefon *</label><input id="f-tel" name="telefon" type="tel" autocomplete="tel" inputmode="tel" required aria-describedby="e-tel"><span class="ferr" id="e-tel" aria-live="polite"></span></div>
        <div class="ff"><label for="f-mail">E-Mail</label><input id="f-mail" name="email" type="email" autocomplete="email" aria-describedby="e-mail"><span class="ferr" id="e-mail" aria-live="polite"></span></div>
      </div>
      <div class="ff"><label for="f-ort">Ort oder PLZ des Objekts</label><input id="f-ort" name="ort" type="text" autocomplete="postal-code" placeholder="{S['name']}"></div>
      <div class="ff"><label for="f-msg">Kurz zu Ihrem Objekt</label><textarea id="f-msg" name="nachricht" placeholder="{e(platz)}">{nachricht}</textarea></div>
      <input type="hidden" name="subject" value="{e(betreff)}">
      <input type="hidden" name="from_name" value="cleanconnect.de/lp">
      <input type="hidden" name="lp_seite" value="{lid}">
      <input type="hidden" name="variante" value="{v}">
      <input type="hidden" name="leistung" value="{L['name']}">
      <input type="hidden" name="stadt" value="{S['name']}">
      <input type="hidden" name="suchwort" id="f-suchwort" value="">
      <input type="hidden" name="anzeige" id="f-anzeige" value="">
      <input type="hidden" name="bild" id="f-bild" value="">
      <div class="hp" aria-hidden="true"><label for="f-bot">Nicht ausfüllen</label><input type="checkbox" name="botcheck" id="f-bot" tabindex="-1"></div>
      <button type="submit" class="btn btn-p" id="f-btn">{VARIANTEN[v]['cta']} &rarr;</button>
      <div class="fmsg" id="f-msg-box" role="status" aria-live="polite" tabindex="-1" hidden></div>
      <p class="fnote">* Pflichtfeld. Wie wir Ihre Daten verarbeiten, steht in unserer <a href="../datenschutz.html">Datenschutzerklärung</a>.</p>
    </form>
  </div>
</section>"""


def faq(v, L, S):
    st, sz = ANGEBOT_A["stunden"], ANGEBOT_A["stundensatz"]
    fragen = list(L["faq"])
    if v in ("a", "c"):  # c: Anzeigen ab 09.12.2026 nennen die Erstreinigung bei Auftrag
        fragen.insert(0, ("Wann ist die Erstreinigung kostenlos?", erst_bedingung(S)))
    if v == "d":
        fragen.insert(0, ("Was genau ist der Startbonus?", GLAS_BEDINGUNG))
    items = "".join(f"""
      <div class="fq">
        <h3><button class="fq-btn" type="button" aria-expanded="false" aria-controls="q{i}" id="qb{i}"><span>{q}</span><span class="plus" aria-hidden="true"></span></button></h3>
        <div class="panel" id="q{i}" role="region" aria-labelledby="qb{i}"><div><p>{a}</p></div></div>
      </div>""" for i, (q, a) in enumerate(fragen, 1))
    return f"""
<section class="sec" id="faq" aria-labelledby="h-faq">
  <div class="wrap">
    <div class="snum rv">Fragen</div>
    <h2 class="sh rv d1" id="h-faq">Häufige Fragen zur {L['name']}</h2>
    <div class="faq rv d2">{items}
    </div>
  </div>
</section>"""


CSS = open(os.path.join(HIER, "lp.css"), encoding="utf-8").read()
JS = open(os.path.join(HIER, "lp.js"), encoding="utf-8").read()


def seite(leistung, stadt, v):
    S = STAEDTE[stadt]
    L = leistungen(stadt)[leistung]
    lid = f"{leistung}-{stadt}-{v}"
    titel = {
        "a": f"{L['name']} {S['name']}: erste Reinigung gratis bei Auftrag | Clean Connect",
        "d": f"{L['name']} {S['name']}: Glasreinigung zum Start | Clean Connect",
        "b": f"{L['name']} {S['name']}: fester Monatspreis, kostenloses Angebot | Clean Connect",
        "c": f"{L['name']} {S['name']}: festes, deutschsprachiges Team | Clean Connect",
    }[v]
    beschr = {
        "a": f"{L['name']} in {S['name']}: Erstreinigung kostenlos, wenn Sie uns danach beauftragen. Festes Team, Absprachen auf Deutsch.",
        "d": f"{L['name']} in {S['name']}: erste Glasreinigung vergünstigt oder kostenlos, wenn Sie uns mit der laufenden Reinigung beauftragen.",
        "b": f"{L['name']} in {S['name']}: fester Monatspreis, Besichtigung und Angebot kostenlos. Festes Team, Antwort in 24 Stunden.",
        "c": f"{L['name']} in {S['name']}: festes, deutschsprachiges Team und ein fester Ansprechpartner. {BW.SCHNITT} von 5 bei Google.",
    }[v]
    cta_kurz = VARIANTEN[v]["cta_kurz"]
    inhalt = (hero(v, L, S, lid) + leiste(v, L) + abschnitt_variante(v, L, S) + umfang(L) + stimmen()
              + formular(v, L, S, lid) + faq(v, L, S))
    return geruest(titel, beschr, lid, v, L["name"], S["name"], cta_kurz, inhalt)


def geruest(titel, beschr, lid, v, leistung_name, stadt_name, cta_kurz, inhalt):
    return f"""<!DOCTYPE html>
<html lang="de-DE">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>{e(titel)}</title>
<meta name="description" content="{e(beschr)}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#0D0D0D">
<link rel="icon" type="image/x-icon" href="../favicon.ico">
<link rel="icon" type="image/png" sizes="32x32" href="../favicon-32x32.png">
<link rel="apple-touch-icon" sizes="180x180" href="../apple-touch-icon.png">
<link rel="preload" href="../fonts/inter-400-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../fonts/plus-jakarta-sans-400-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../fonts.css">
<style>{CSS}</style>
<script src="../einwilligung.js" defer></script>
<script src="../statistik.js" defer></script>
</head>
<body data-lp="{lid}" data-variante="{v}">
<script>document.body.classList.add('js');</script>
<a href="#main" class="skip-link">Zum Hauptinhalt springen</a>
<header class="kopf" id="kopf">
  <img src="../images/clean-connect-logo-96.webp" width="96" height="96" alt="Clean Connect Logo" class="logo">
  <div class="kopf-r">
    <a href="tel:{TEL_LINK}" class="kopf-tel">{ic('telefon')}<span>{TEL}</span></a>
    <a href="#anfrage" class="btn btn-p btn-s">{cta_kurz}</a>
  </div>
</header>
<main id="main">
{inhalt}
</main>
<footer class="fuss">
  <img src="../images/clean-connect-logo.webp" width="500" height="500" loading="lazy" alt="Clean Connect Logo" class="fuss-logo">
  <p>Clean Connect Gebäudereinigung UG (haftungsbeschränkt) · Forststraße 35, 51107 Köln · <a href="tel:{TEL_LINK}">{TEL}</a> · <a href="mailto:{MAIL}">{MAIL}</a></p>
  <p class="flinks"><a href="../">Startseite</a><a href="../impressum.html">Impressum</a><a href="../datenschutz.html">Datenschutz</a><a href="../agb.html">AGB</a></p>
</footer>
<div class="leiste-mobil" id="leiste-mobil">
  <a href="tel:{TEL_LINK}" class="btn btn-g">{ic('telefon')}Anrufen</a>
  <a href="mailto:{MAIL}" class="btn btn-g btn-ic" aria-label="E-Mail an {MAIL}">{ic('mail')}</a>
  <a href="#anfrage" class="btn btn-p">Jetzt anfragen</a>
</div>
<script>
var LP = {{ seite: '{lid}', variante: '{v}', leistung: '{leistung_name}', stadt: '{stadt_name}', key: '{WEB3FORMS_KEY}', tel: '{TEL}', telLink: '{TEL_LINK}', mail: '{MAIL}' }};
{JS}
</script>
</body>
</html>
"""

# ---------------------------------------------------------------- Wechsel-Seite (für Wettbewerber- und „Firma wechseln“-Suchen)
# Bewusst KEIN fremder Firmenname auf der Seite oder in der Anzeige (Markenrecht, § 6 UWG).
WECHSEL_VERGLEICH = [
    ("Ständig neue Reinigungskräfte", "Ein festes Team, Vertretung aus demselben Team", "team"),
    ("Absprachen, die nicht ankommen", "Absprachen auf Deutsch, ein fester Ansprechpartner", "sprache"),
    ("Niemand erreichbar, wenn etwas fehlt", "Antwort innerhalb von 24 Stunden an Werktagen", "uhr"),
    ("Unklar, wer bei Schäden haftet", "Betriebshaftpflicht, ein Ansprechpartner", "schild"),
    ("Unklar, was eigentlich gereinigt wird", "Leistungsverzeichnis für Ihr Objekt, Nachweis je Einsatz", "plan"),
]


def wechsel_seite(stadt):
    S = STAEDTE[stadt]
    st, sz = ANGEBOT_A["stunden"], ANGEBOT_A["stundensatz"]
    anf = " Anfahrt inklusive." if S["anfahrt_inkl"] else ""
    lid = f"wechsel-{stadt}"
    v = "w"
    hero_html = ohne_einblenden(f"""
<section class="hero" aria-labelledby="h1">
  <div class="wrap hero-grid">
    <div>
      <div class="hlabel"><span class="hldot"></span>Reinigungsfirma wechseln · {S['gebiet']}</div>
      <h1 id="h1">Unzufrieden mit Ihrer Reinigungsfirma?<br><em>Wechseln Sie ohne Lücke</em></h1>
      <p class="lead">Wir sind eine kleinere Firma, kein Konzern. Bei uns reinigt immer dasselbe feste Team, Absprachen laufen auf Deutsch, und Sie haben einen Ansprechpartner, den Sie direkt erreichen. Wir starten, wenn Ihr alter Vertrag endet.</p>
      <div class="hbtns">
        <a href="#anfrage" class="btn btn-p">Erstreinigung anfragen &rarr;</a>
        <a href="tel:{TEL_LINK}" class="btn btn-g">{ic('telefon')}{TEL}</a>
      </div>
      <a class="hmail" href="mailto:{MAIL}">{ic('mail')}Oder direkt an <b>{MAIL}</b></a>
      <a class="hsterne" href="#stimmen">{''.join(ic('stern', 'ic st') for _ in range(5))}<span><b>{BW.SCHNITT}</b> von 5 · {BW.ANZAHL} Google-Bewertungen</span></a>
    </div>
      <div class="karte karte-angebot">@@BILD@@
        <div class="k-label">Vergleichen Sie selbst</div>
        <div class="k-gross">0&nbsp;€</div>
        <div class="k-unter">für Ihre Erstreinigung, wenn Sie danach zu uns wechseln</div>
        <ul class="k-liste">
          <li>{ic('check')}Sie sehen den Unterschied, bevor Sie kündigen</li>
          <li>{ic('check')}Kein Wechsel? Nur die Arbeitszeit vor Ort, {sz}&nbsp;€ netto pro Stunde</li>
          <li>{ic('check')}Danach ein Angebot mit festem Monatspreis</li>
        </ul>
      </div>
  </div>
</section>""").replace("@@BILD@@", bildkopf(None))
    leiste_html = ('<div class="leiste"><ul class="wrap">' + "".join(
        f"<li>{ic(i)}<span>{t}</span></li>" for i, t in
        [("team", "Festes Team"), ("sprache", "Absprachen auf Deutsch"), ("schild", "Haftpflichtversichert"), ("kalender", "Start nach Ihrem Vertragsende")])
        + "</ul></div>")
    ablauf = f"""
<section class="sec" id="ablauf" aria-labelledby="h-ablauf">
  <div class="wrap">
    <div class="snum rv">So läuft der Wechsel</div>
    <h2 class="sh rv d1" id="h-ablauf">In vier Schritten zur neuen Reinigungsfirma</h2>
    <ol class="schritte schritte-4">
      <li class="rv"><span class="nr">1</span><h3>Anfrage</h3><p>Formular oder Anruf. Sagen Sie uns, was gereinigt wird und wann Ihr jetziger Vertrag endet.</p></li>
      <li class="rv d1"><span class="nr">2</span><h3>Besichtigung</h3><p>Kostenlos vor Ort oder anhand von Fotos. Danach ein Angebot mit festem Monatspreis.</p></li>
      <li class="rv d2"><span class="nr">3</span><h3>Erstreinigung</h3><p>Zur Probe, kostenlos, wenn Sie danach wechseln. Sie sehen, wie wir arbeiten, und lernen Ihr Team kennen.</p></li>
      <li class="rv d3"><span class="nr">4</span><h3>Start ohne Lücke</h3><p>Wir legen den Start auf das Ende Ihres alten Vertrags. Ihr Ansprechpartner fragt nach den ersten Einsätzen nach.</p></li>
    </ol>
    <div class="bedingung rv">
      {ic('plan')}
      <p><b>Die Bedingungen, kurz und ehrlich:</b> {erst_bedingung(S)} Ihren bisherigen Vertrag kündigen Sie selbst.</p>
    </div>
  </div>
</section>"""
    zeilen = "".join(
        f'<tr><td><span class="t-alt">{ic("x", "ic ic-x")}{alt}</span></td><td><span class="t-neu">{ic(i)}{neu}</span></td></tr>'
        for alt, neu, i in WECHSEL_VERGLEICH)
    warum = f"""
<section class="sec" id="warum" aria-labelledby="h-warum">
  <div class="wrap">
    <div class="snum rv">Warum Kunden zu uns wechseln</div>
    <h2 class="sh rv d1" id="h-warum">Persönlich statt anonym</h2>
    <p class="sp rv d2">Die meisten, die uns anfragen, hatten schon eine Reinigungsfirma. Gewechselt haben sie fast immer aus denselben Gründen. So machen wir es.</p>
    <div class="tabelle-wrap rv">
      <table class="vergleich">
        <thead><tr><th scope="col">Oft erlebt</th><th scope="col">Bei Clean Connect</th></tr></thead>
        <tbody>{zeilen}</tbody>
      </table>
    </div>
    <div class="kpis rv">
      <div class="kpi"><strong>20+</strong><span>Reinigungskräfte im Einsatz</span></div>
      <div class="kpi"><strong>24&nbsp;h</strong><span>bis zur Antwort an Werktagen</span></div>
      <div class="kpi"><strong>{BW.SCHNITT}</strong><span>von 5 bei {BW.ANZAHL} Google-Bewertungen</span></div>
    </div>
  </div>
</section>"""
    karten = [
        ("plan", "Praxisreinigung", "Nach der Sprechstunde", "Arzt-, Zahnarzt-, Physio- und Therapiepraxen, nach Ihrem Hygieneplan, ohne Abendzuschlag."),
        ("uhr", "Büroreinigung", "Außerhalb Ihrer Arbeitszeit", "Büros, Kanzleien und Agenturen, früh morgens, abends oder samstags."),
        ("haus", "Treppenhausreinigung", "Feste Pauschale", "Für Hausverwaltungen und Eigentümer, Nachweis für jeden Einsatz, Mängel melden wir der Verwaltung."),
    ]
    lk = "".join(f'<div class="lk rv{" d" + str(i) if i else ""}">{ic(icn)}<h3>{t}</h3><div class="lk-preis">{pr}</div><p>{d}</p></div>'
                 for i, (icn, t, pr, d) in enumerate(karten))
    leistungen_html = f"""
<section class="sec" id="leistung" aria-labelledby="h-leistung">
  <div class="wrap">
    <div class="snum rv">Leistungen</div>
    <h2 class="sh rv d1" id="h-leistung">Was wir übernehmen</h2>
    <p class="sp rv d2">Für jedes Objekt ein fester Monatspreis, schriftlich und mit Leistungsverzeichnis. Besichtigung und Angebot sind kostenlos.</p>
    <div class="lk-grid">{lk}</div>
  </div>
</section>"""
    formular_html = f"""
<section class="sec" id="anfrage" aria-labelledby="h-anf">
  <div class="wrap kgrid">
    <div>
      <div class="snum rv">Anfrage</div>
      <h2 class="sh rv d1" id="h-anf">Wechsel anfragen</h2>
      <p class="sp rv d2">Ein paar Angaben genügen. Wir melden uns innerhalb von 24 Stunden an Werktagen.</p>
      <div class="person rv">
        <img src="../images/ansprechpartnerin-kundenbetreuung-clean-connect.webp" width="72" height="72" loading="lazy" alt="Ansprechpartnerin der Kundenbetreuung von Clean Connect">
        <div><b>Persönliche Kundenbetreuung</b><small>Ein Ansprechpartner für Angebot, Start und alles danach</small></div>
      </div>
      <ul class="kontakt rv">
        <li>{ic('telefon')}<a href="tel:{TEL_LINK}">{TEL}</a></li>
        <li>{ic('mail')}<a href="mailto:{MAIL}">{MAIL}</a></li>
        <li>{ic('uhr')}Mo–Do 8–17, Fr 8–16, Sa 9–12 Uhr</li>
      </ul>
      <div class="offerbox rv"><b>Ihr Angebot:</b> Erstreinigung kostenlos, wenn Sie danach zu uns wechseln. Sonst nur die Arbeitszeit vor Ort, {sz}&nbsp;€ netto pro Stunde, Anfahrt inklusive.</div>
    </div>
    <form id="form" class="rv d1" novalidate data-lp="{lid}">
      <div class="frow">
        <div class="ff"><label for="f-name">Name *</label><input id="f-name" name="name" type="text" autocomplete="name" required aria-describedby="e-name"><span class="ferr" id="e-name" aria-live="polite"></span></div>
        <div class="ff"><label for="f-firma">Firma oder Praxis *</label><input id="f-firma" name="firma" type="text" autocomplete="organization" required aria-describedby="e-firma"><span class="ferr" id="e-firma" aria-live="polite"></span></div>
      </div>
      <div class="frow">
        <div class="ff"><label for="f-tel">Telefon *</label><input id="f-tel" name="telefon" type="tel" autocomplete="tel" inputmode="tel" required aria-describedby="e-tel"><span class="ferr" id="e-tel" aria-live="polite"></span></div>
        <div class="ff"><label for="f-mail">E-Mail</label><input id="f-mail" name="email" type="email" autocomplete="email" aria-describedby="e-mail"><span class="ferr" id="e-mail" aria-live="polite"></span></div>
      </div>
      <div class="frow">
        <div class="ff"><label for="f-objekt">Was wird gereinigt?</label><select id="f-objekt" name="objektart"><option value="">Bitte wählen</option><option>Praxis</option><option>Büro</option><option>Treppenhaus</option><option>Anderes Objekt</option></select></div>
        <div class="ff"><label for="f-ende">Vertrag endet am (ungefähr)</label><input id="f-ende" name="vertragsende" type="text" placeholder="z. B. 31.03."></div>
      </div>
      <div class="ff"><label for="f-ort">Ort oder PLZ des Objekts</label><input id="f-ort" name="ort" type="text" autocomplete="postal-code" placeholder="{S['name']}"></div>
      <div class="ff"><label for="f-msg">Was soll besser werden?</label><textarea id="f-msg" name="nachricht" placeholder="z. B. Reinigungskräfte wechseln ständig, Absprachen kommen nicht an"></textarea></div>
      <input type="hidden" name="subject" value="{e(f'Ads-Anfrage Wechsel {S["name"]}')}">
      <input type="hidden" name="from_name" value="cleanconnect.de/lp">
      <input type="hidden" name="lp_seite" value="{lid}">
      <input type="hidden" name="variante" value="{v}">
      <input type="hidden" name="leistung" value="Wechsel">
      <input type="hidden" name="stadt" value="{S['name']}">
      <input type="hidden" name="suchwort" id="f-suchwort" value="">
      <input type="hidden" name="anzeige" id="f-anzeige" value="">
      <input type="hidden" name="bild" id="f-bild" value="">
      <div class="hp" aria-hidden="true"><label for="f-bot">Nicht ausfüllen</label><input type="checkbox" name="botcheck" id="f-bot" tabindex="-1"></div>
      <button type="submit" class="btn btn-p" id="f-btn">Wechsel anfragen &rarr;</button>
      <div class="fmsg" id="f-msg-box" role="status" aria-live="polite" tabindex="-1" hidden></div>
      <p class="fnote">* Pflichtfeld. Wie wir Ihre Daten verarbeiten, steht in unserer <a href="../datenschutz.html">Datenschutzerklärung</a>.</p>
    </form>
  </div>
</section>"""
    fragen = [
        ("Muss ich meinen alten Vertrag selbst kündigen?",
         "Ja, die Kündigung liegt bei Ihnen. Sagen Sie uns, wann Ihr Vertrag endet. Wir legen den Start so, dass keine Reinigung ausfällt."),
        ("Wann ist die Erstreinigung kostenlos?", erst_bedingung(S)),
        ("Kann die Erstreinigung schon laufen, solange mein alter Vertrag noch gilt?",
         "Ja. Die Erstreinigung ist unabhängig von Ihrem jetzigen Vertrag. So sehen Sie den Unterschied, bevor Sie kündigen."),
        ("Was kostet die Reinigung bei Ihnen?",
         "Das hängt von Objekt, Fläche und Häufigkeit ab. Nach einer kostenlosen Besichtigung oder anhand von Fotos bekommen Sie "
         "einen festen Monatspreis, schriftlich und ohne versteckte Kosten."),
        ("Wer reinigt bei uns?",
         "Ein festes Team für Ihr Objekt. Fällt jemand aus, kommt die Vertretung aus demselben Team. "
         "Absprachen laufen auf Deutsch, über einen festen Ansprechpartner."),
    ]
    items = "".join(f"""
      <div class="fq">
        <h3><button class="fq-btn" type="button" aria-expanded="false" aria-controls="q{i}" id="qb{i}"><span>{q}</span><span class="plus" aria-hidden="true"></span></button></h3>
        <div class="panel" id="q{i}" role="region" aria-labelledby="qb{i}"><div><p>{a}</p></div></div>
      </div>""" for i, (q, a) in enumerate(fragen, 1))
    faq_html = f"""
<section class="sec" id="faq" aria-labelledby="h-faq">
  <div class="wrap">
    <div class="snum rv">Fragen</div>
    <h2 class="sh rv d1" id="h-faq">Häufige Fragen zum Wechsel</h2>
    <div class="faq rv d2">{items}
    </div>
  </div>
</section>"""
    titel = f"Reinigungsfirma wechseln in {S['name']}: ohne Lücke, festes Team | Clean Connect"
    beschr = (f"Unzufrieden mit Ihrer Reinigungsfirma in {S['name']}? Erstreinigung kostenlos, wenn Sie wechseln, "
              f"festes deutschsprachiges Team, Start nach Ihrem Vertragsende.")
    return geruest(titel, beschr, lid, v, "Wechsel", S["name"], "Erstreinigung anfragen",
                   hero_html + leiste_html + ablauf + warum + leistungen_html + stimmen() + formular_html + faq_html)


def main():
    os.makedirs(ZIEL, exist_ok=True)
    liste = []
    for leistung in ("praxisreinigung", "bueroreinigung", "treppenhausreinigung"):
        for stadt in STAEDTE:
            for v in VARIANTEN:
                name = f"{leistung}-{stadt}-{v}.html"
                with open(os.path.join(ZIEL, name), "w", encoding="utf-8") as f:
                    f.write(brutto_ergaenze(seite(leistung, stadt, v)))
                liste.append(name)
    for stadt in STAEDTE:
        name = f"wechsel-{stadt}.html"
        with open(os.path.join(ZIEL, name), "w", encoding="utf-8") as f:
            f.write(brutto_ergaenze(wechsel_seite(stadt)))
        liste.append(name)
    print(f"{len(liste)} Seiten in lp/ geschrieben")


if __name__ == "__main__":
    main()
