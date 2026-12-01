# Plan: Umbau der 128 Standortseiten (Stand 01.12.2026)

Auftrag (01.12.2026): Die Seiten unter `/standorte/` (12 Leistungen × 11 Orte) sehen alle gleich aus.
Alle sofort umbauen: eigenes Design je Leistung, eigene Texte je Seite. Erst Plan, dann bauen lassen.

## 1. Ausgangslage

- 128 Seiten, erzeugt von **einer** Funktion `seite()` in `scripts/standorte/build.py`. Gleiche Abschnitte, gleiche Reihenfolge, gleiches CSS.
- Text kommt aus `leistungen.py` (je Leistung), `orte.py` (Ortsfakten), `fokus.py`, `extras.py` (Bausteine).
- Ähnlichkeit (`aehnlichkeit.py`, 5-Wort-Shingles): gleiche Leistung, andere Stadt **Ø 28–36 %, max 43 %**. Wortzahl 581–984.
- Index-Test seit 25.11.: 68 Seiten `noindex` (`indextest.py`). **Wird mit diesem Umbau beendet** (Entscheidung 01.12.).
- Köln-Hauptseiten (Büro, Unterhalt, Treppenhaus, Winterdienst) sind Ausnahmen und bleiben, wie sie sind. Die übrigen 8 Köln-Seiten (Glas, Grund, Bauend, PV, Entrümpelung, Fassade, Teppich, Polster) werden mit umgebaut.

## 2. Zielbild

| Ebene | Was individuell ist |
|---|---|
| Leistung (12) | eigenes Design: Farbwelt, Aufbau, Abschnittsfolge, ein eigenes Signatur-Element bzw. Werkzeug |
| Seite (128) | eigener Titel, eigene Beschreibung, eigener Einstieg, eigener Ortsteil mit nachprüfbaren Fakten, eigenes Rechenbeispiel mit einem für den Ort typischen Objekt, 4–6 eigene Fragen |

Messbare Ziele je Leistung (Prüfskript `pruefe_umland.py`):
- Ähnlichkeit gleiche Leistung/andere Stadt **Ø ≤ 15 %, max ≤ 20 %**
- mindestens **600 Wörter** sichtbarer Text je Seite, davon die Hälfte seiten-eigen
- Titel ≤ 60 Zeichen, Beschreibung 120–156 Zeichen, genau eine H1 mit Leistung + Ort
- FAQPage-Schema wortgleich zu den sichtbaren Fragen
- kein seitliches Scrollen 320–1440 px, keine JS-Fehler, Lighthouse Performance ≥ 95

## 3. Feste Regeln für alle Inhalte

**Fakten (nicht abweichen):**
- Unterhalts-/Büroreinigung 32 € netto/Std., Anfahrt eingerechnet, **mind. 300 € netto im Monat** je Objekt
- Grundreinigung 38 €, Glasreinigung 45 €, Hausmeisterservice 45 € netto/Std.; Grund/Glas mind. 150 € je Auftrag; Anfahrt ist in allen Angeboten inklusive (wird einkalkuliert, keine eigene Position) – bestätigt 01.12.
- Fassade: Waschwasser wird standardmäßig nicht aufgefangen; auf Wunsch möglich, deutlich teurer – bestätigt 01.12.
- Treppenhaus 120–300 € netto im Monat je Treppenhaus
- **Winterdienst: keine Preise**, auch keine Beispiele in Euro (nur Bußgelder aus Satzungen)
- Bauend, PV, Entrümpelung, Fassade, Teppich, Polster: Angebot nach Besichtigung/Fotos, **keine erfundenen Preise**
- Rechenmodell Unterhalt/Büro: Stunden je Einsatz = Viertelstunde-gerundet (0,5 + m² / Leistung), Leistung Büro 120, Praxis 100, Kita 110, Laden 130 m²/Std.; Monat = Std. × Einsätze/Woche × 4,33 × 32 €. Beispiele **mit der Funktion `beispiel_unterhalt()`** berechnen, nie von Hand
- Kündigungsfrist üblich 3 Monate, auf Wunsch ohne Mindestlaufzeit; Rückmeldung in 24 Std.; Besichtigung kostenlos
- Google 4,9 von 5 aus 31 Bewertungen; Tel. 0221 95490625; jm@cleanconnect.de; Mo–Fr 8–18, Sa 8–16 Uhr
- Zuschlag nur nachts sowie an Sonn- und Feiertagen; abends und samstags keiner

**Verboten:**
- erfundene Kunden, Referenzen, Projekte, Zahlen, Zertifikate, Zitate, Bewertungen
- „garantiert“, „immer“, „100 %“, „bester“, „Nr. 1“ und ähnliche Versprechen
- Personennamen außer Geschäftsführer Fynn Laubkermeier
- Emojis, Mono-Schrift (kein Schriftmix), bunte Farbwechsel je Karte
- Ortsfakten ohne Quelle: Jede neue Ortsangabe (Gewerbegebiet, Satzung, Entsorger, Stadtteil) muss in `orte.py` stehen oder mit Quelle (URL im Kommentar `# Quelle:`) in der Inhaltsdatei belegt sein
- Kopien von Absätzen zwischen Seiten (auch umformuliert mit getauschtem Ortsnamen)

**Ton:** Sie-Form, ruhig, sachlich, kurze Sätze, keine Doppelpunkt-Aufzählungen im Fließtext, kein Marketing-Sprech.

## 4. Technik

```
scripts/standorte/
  build.py              seite(lk, ort) ruft seiten/<lk>.py auf, falls vorhanden; neu: --nur <leistung>
  seiten/gemeinsam.py   Kopf, Navigation, Fuß, Schema, FAQ, Kontakt, Hauptseiten-Hinweis, Karte,
                        Nachbarorte, weitere Leistungen, Rechner-Box, beispiel_unterhalt(), Prüfwerte
  seiten/<leistung>.py  CSS (eigenes Design) + render(ort) -> HTML
  inhalte/<leistung>.py INHALT = {ort: {...}} – alle seiten-eigenen Texte
  pruefe_umland.py      Ähnlichkeit, Wortzahl, Meta-Längen, verbotene Wörter, Preise, Schema
```

Pflichtfelder je Ort in `inhalte/<leistung>.py`:
`titel`, `meta`, `h1` (enthält Leistung und Ort), `einstieg` (2–3 Sätze), `lokal` (3–4 Absätze, ortsspezifisch, mit Bezug zur Leistung), `ortsmodul` (leistungsspezifisch, siehe Abschnitt 5), `beispiel` (Objekt typisch für den Ort; bei Unterhalt/Büro m² + Takt, Preis rechnet der Code), `fragen` (4–6, davon mind. 3 nur für diesen Ort sinnvoll), `stadtteile` (Auswahl passend zur Leistung).

Gemeinsam bleiben (bewusst gleich, kurz): Navigation, Fuß, Kontaktzeile, Google-Bewertung, Link auf Köln-Hauptseite.

## 5. Design je Leistung

| Leistung | Farbwelt | Signatur-Element / Werkzeug | Ortsmodul |
|---|---|---|---|
| Glasreinigung (Pilot) | hell, Glas-Blau | Fensterfront-Raster: Flügel antippen, Zeit und Preis zu 45 € | Lagen mit Schaufenstern, Verkehrsfilm |
| Unterhaltsreinigung | Papierweiß, Petrol | Wochenplan-Raster Mo–Fr mit Einsätzen | Gewerbegebiete und typische Objekte |
| Büroreinigung | dunkles Petrol | Arbeitsplätze → Fläche → Zeit (Kurzrechner) | Bürolagen, Pendler-/Arbeitszeiten |
| Grundreinigung | Stein/Sand | Belagskarte: Belag wählen → Verfahren + Zeit | Bodenbeläge im Bestand |
| Treppenhausreinigung | Altbau-Grau | Etagen-Leiste mit Umlage je Wohnung | Wohnungsbestand, Baujahre |
| Bauendreinigung | Beton-Grau, Signalgelb sparsam | Übergabe-Checkliste je Gewerk | Bautätigkeit, Neubaugebiete |
| Winterdienst | Winternacht | Fristen-Zeitleiste **nach der Satzung dieser Stadt** | Satzung: Breite, Uhrzeiten, Streumittel, Quelle |
| Photovoltaikreinigung | Himmelblau | Modulfeld: Anzahl × Neigung → Aufwand | Lage, Landwirtschaft/Industrie (Staubquellen) |
| Entrümpelung | warmes Grau | Raum-Liste → grobe Menge (ohne Preis) | Sperrmüll-Regeln des örtlichen Entsorgers |
| Fassadenreinigung | Klinkerrot | Materialmuster: Klinker, Putz, Naturstein → Verfahren | Bauweise, Verkehrsbelastung |
| Teppichreinigung | Textil-Dunkelblau | Fleckenkarte: Fleckart → Verfahren | Büro-/Hotelbestand |
| Polsterreinigung | Samtgrün | Stückliste (Stühle, Sofas) → Zeit | Praxen, Gastronomie, Wartebereiche |

## 6. Ablauf

| Phase | Wer | Inhalt | Ergebnis |
|---|---|---|---|
| 0 | Hauptsitzung | Gerüst `seiten/gemeinsam.py`, Umbau `build.py` (`--nur`), Prüfskript | Gerüst steht, alte Seiten unverändert |
| 1 | Hauptsitzung | Pilot Glasreinigung (11 Seiten) komplett, Prüfskript grün | Vorlage für die Agenten |
| 2 | 5 Agenten parallel (Sonnet), je eigene Dateien | A: Unterhalt + Büro · B: Treppenhaus + Winterdienst · C: Grund + Bauend · D: Entrümpelung + Fassade + PV · E: Teppich + Polster | je Leistung `seiten/` + `inhalte/`, Prüfskript grün |
| 3 | unabhängige Prüfagenten | Fakten, Sprache, Design, Ähnlichkeit je Gruppe | Fundliste, Nachbesserung |
| 4 | Hauptsitzung | Gesamtbuild, Index-Test beenden (alle indexierbar, Sitemap), Layout-/Funktionstest, Lighthouse, PR | PR zur Durchsicht |
| 5 | nach Freigabe | live, IndexNow, Search Console, geplante Auswertung 06.01. auf „Umbau“ umstellen | live |

Regeln für die Agenten: nur die eigenen Dateien anfassen (`seiten/<lk>.py`, `inhalte/<lk>.py`), zum Testen `build.py --nur <lk>`, nichts committen, keine Änderungen an `gemeinsam.py` (Wünsche an die Hauptsitzung melden).

## 7. Risiken

- **Doorway-Pages:** Viele Ortsseiten derselben Leistung bleiben ein Risiko, auch wenn sie individuell sind. Entscheidend ist echter Ortsnutzen (Satzung, Entsorger, Bestand, Wege). Deshalb Ortsmodul Pflicht.
- **Fakten:** Agenten neigen zum Erfinden. Gegenmittel: Quellenpflicht, Prüfskript, unabhängige Prüfagenten.
- **Index-Test:** endet ohne Ergebnis. Ausgangswerte vom 25.11. bleiben in `indextest.py`, Auswertung am 06.01. vergleicht dann vorher/nachher Umbau.

## 8. Stand 01.12.2026 (umgesetzt)

| Leistung | Ähnlichkeit Ø / max (vorher) | Wörter |
|---|---|---|
| Unterhaltsreinigung | 13 % / 16 % (36 % / 43 %) | 609–659 |
| Büroreinigung | 13 % / 14 % (35 % / 42 %) | 603–685 |
| Glasreinigung | 11 % / 16 % (34 % / 43 %) | 600–681 |
| Grundreinigung | 10 % / 17 % (34 % / 41 %) | 644–715 |
| Treppenhausreinigung | 14 % / 19 % (34 % / 41 %) | 759–844 |
| Bauendreinigung | 12 % / 15 % (35 % / 41 %) | 617–685 |
| Winterdienst | 12 % / 17 % (28 % / 33 %) | 828–965 |
| Photovoltaikreinigung | 8 % / 10 % (29 % / 37 %) | 605–675 |
| Entrümpelung | 11 % / 16 % (35 % / 42 %) | 617–690 |
| Fassadenreinigung | 11 % / 12 % (33 % / 39 %) | 609–675 |
| Teppichreinigung | 12 % / 20 % (29 % / 37 %) | 642–700 |
| Polsterreinigung | 13 % / 17 % (29 % / 36 %) | 606–657 |

Gleiche Stadt, andere Leistung: Ø 5 % (vorher 19 %). Wortgleiche Sätze je Stadt: 0 (`doppelte_saetze.py`).
Prüfrunde: Satzungen aller 10 Winterdienst-Städte im Wortlaut gegengelesen (alle Zahlen korrekt, Formulierungen zur
Pflichtübertragung, städtisch geräumte Abschnitte in Pulheim/Brühl und Leverkusen-Gehwege korrigiert); zwei Faktenprüfer
über alle Leistungen (unbelegte Orts-/Belagsangaben, Termin-/Anfahrtszusagen, fachlich riskante Sätze entfernt).
Index-Test beendet, alle 128 Seiten indexierbar.

Geklärt 01.12.: Anfahrt bei allen Leistungen inklusive (eingerechnet); Waschwasser Fassade auf Wunsch, deutlich teurer;
Sperrmüll-Entsorger aller 11 Städte recherchiert und mit Quelle in orte.py (sperrmuell_quelle). Offen: Satzungen Frechen (2014),
Bergheim (2025), Troisdorf (2025) gelegentlich auf neuere Fassung prüfen.
