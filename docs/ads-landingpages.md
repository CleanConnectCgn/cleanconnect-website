# Landingpages für Google Ads (Stand 06.12.2026)

Erzeugt mit `python3 scripts/ads/landingpages.py` (Texte, Preise, Bedingungen nur dort ändern, dann neu erzeugen).
Gestaltung in `scripts/ads/lp.css`, Verhalten und Formular in `scripts/ads/lp.js`.

Alle Seiten sind `noindex, nofollow`, stehen nicht in der Sitemap und werden nirgends verlinkt. Sie sind nur über Anzeigen erreichbar.

## Seiten

`https://cleanconnect.de/lp/<leistung>-<stadt>-<variante>.html`

| Variante | Ansatz | Hero |
|---|---|---|
| a | Erstreinigung gratis bei Auftrag | „… Die erste Reinigung gratis, wenn Sie bleiben“. Kostenlos nur, wenn danach die Unterhaltsreinigung beauftragt wird (ohne Stundengrenze, einmal je Objekt für Neukunden); sonst nur Arbeitszeit vor Ort 32 € netto/Std., Anfahrt und Material inklusive |
| b | Nur das Angebot | Leistung + Karte „Fester Monatspreis, Besichtigung und Angebot kostenlos“, Ablauf in 4 Schritten |
| c | Festes deutschsprachiges Team | „… Ihr Team spricht Deutsch, und Sie kennen es beim Namen.“ Echtes Teamfoto + wörtliche Google-Bewertung „Alle deutschsprachig …“ (Paul R.), darunter Vergleich „Oft erlebt / Bei Clean Connect“ inkl. „kleinere Firma statt Konzern“ |

| d | Glasreinigung zum Start | Startbonus: erste Glasreinigung vergünstigt oder kostenlos bei Beauftragung der Unterhaltsreinigung, je nach Objektgröße (bewusst keine feste Zahl) |

Leistungen: `praxisreinigung`, `bueroreinigung`, `treppenhausreinigung`. Städte: `koeln`, `aachen`. Zusammen 24 Seiten + 2 Wechsel-Seiten.

Kontakt auf allen Seiten (Julian 06.12.2026): Mobil 0157 92492755 und jm@cleanconnect.de, ohne Namen (Julian steht nicht namentlich auf CC-Seiten). Überschriften ohne Punkt; Handy zuerst: keine Silbentrennung in Überschriften, Vergleich am Handy als Karten. Prüfskript: kein Wort getrennt, kein Überlauf bei 360/390/1280 px.

Dazu je Stadt eine **Wechsel-Seite** `lp/wechsel-<stadt>.html` (Variante `w`) für Wettbewerber-Keywords und „Reinigungsfirma wechseln“: Erstreinigung kostenlos als Vergleich, Wechsel in 4 Schritten (Start nach Vertragsende), Vergleichstabelle, alle drei Leistungen mit Preis, Formular mit „Was wird gereinigt?“ und „Vertrag endet am“. **Auf der Seite und in den Anzeigen steht kein fremder Firmenname** (Markenrecht, § 6 UWG), auch keine automatische Keyword-Einfügung in den Anzeigentext.

Alle Varianten haben dieselben Bausteine darunter (Leistungsumfang, echte Vorher/Nachher-Fotos, 3 Google-Bewertungen, Formular, FAQ), damit der Test nur den Ansatz vergleicht.

**Keine Preisrechnungen auf den Seiten (Julian 06.12.2026: „wir wollen keinen abschrecken“).** Keine Mindestpreise, Preisbeispiele oder Richtwerte; nur „fester Monatspreis nach kostenloser Besichtigung“. Einzige Beträge: „0 €“ der Erstreinigung und die 32 € netto/Std. Arbeitszeit, falls nach der Erstreinigung kein Auftrag kommt (Variante a, Wechsel). Der Fußzeilen-Link „Preise“ ist entfernt.

## Bildtest im Hero

Jede Seite zeigt im Kopf der Karte zufällig eines von drei echten Fotos (Funktion `bildkopf()` in `landingpages.py`):

| bild | Foto |
|---|---|
| `team` | Mitarbeiter bei der Reinigung im Harley-Davidson-Store (schon auf der Website) |
| `kontakt` | Porträt Ansprechpartnerin Kundenbetreuung (Sarbjit, Fotograf; `images/ansprechpartnerin-kundenbetreuung-clean-connect-720.webp`) |
| `vorher` | Vorher/Nachher der jeweiligen Leistung (Treppenhaus/Wechsel: Granittreppe) |

- Auswahl per Zufall beim Aufruf, ohne Cookie und ohne Speicherung. Die Wahl wird als `?bild=…` in die Adresse geschrieben: Neuladen zeigt dasselbe Bild, und Umami zählt Seitenaufrufe je Bild (`bild` steht in der Liste der übernommenen Parameter in `statistik.js`).
- `?bild=team|kontakt|vorher` erzwingt ein Bild (Durchsicht, Screenshots).
- Jede Anfrage-Mail enthält `bild`; jedes Umami-Ereignis der Landingpages (Anruf, Formular, mit Einwilligung auch Formular begonnen, Lesezeit …) bekommt `variante` und `bild` angehängt (`lp.js`).
- Auswertung: Bild unabhängig vom Ansatz ausgelost → Bild und Ansatz (a/b/c) getrennt auswerten, jeweils über alle Seiten zusammen. Nur Köln, Aachen hat zu wenig Verkehr.

## Test-Aufbau in Google Ads

- Pro Leistung und Stadt eine Anzeigengruppe (z. B. „Praxisreinigung Aachen“), Keywords nur als Wortgruppe oder genau passend.
- Google erlaubt höchstens 3 aktive responsive Suchanzeigen je Anzeigengruppe. Runde 1: a, b, c; danach die schwächste gegen d tauschen. In jeder Anzeigengruppe drei responsive Suchanzeigen, je eine mit der finalen URL einer Variante. Texte der Anzeige passend zur Variante (a: „Erstreinigung kostenlos“, b: Preis, c: festes Team / keine Subunternehmer).
- Anzeigenrotation: „Nicht optimieren, unbegrenzt abwechseln“, sonst schiebt Google früh eine Variante nach vorn.
- Suffix der finalen URL (Kontoebene), siehe `docs/messkonzept.md`:
  `utm_source=google&utm_medium=cpc&utm_campaign={campaignid}&utm_content={creative}&utm_term={keyword}`
- Auswertung je Anzeige: Klickrate, Kosten pro Klick, Conversions (Formular, Anruf-Klick, Anrufe aus Anzeigen). Varianten erst vergleichen, wenn jede mindestens rund 100 Klicks hat; vorher nur Zwischensignale (Anruf-Klick, „Formular begonnen“, Scrolltiefe).

## Was jede Anfrage mitschickt

Die Anfrage-Mail (Web3Forms an jm@) enthält neben den Eingaben:
`lp_seite` (z. B. `praxisreinigung-aachen-a`), `variante`, `leistung`, `stadt`, `suchwort` (aus `utm_term`) und `anzeige` (Kampagne / Anzeige).
Mit Google-Einwilligung zusätzlich `google_klick_id` und `herkunft` (über `einwilligung.js`).

Umami zählt `Formular` mit `formular = ads-lp`, `objektart = Leistung`, `variante = Seitenkennung`. Mit Einwilligung zusätzlich Scrolltiefe, Lesezeit und Klicks; Clarity (Heatmaps, Aufzeichnungen), sobald die Clarity-ID in `einwilligung.js` steht.

## Klickpreise (Keyword-Planer, Konto Clean Connect, abgerufen 06.12.2026)

Spannen, weil das Konto inaktiv ist; nach dem Start zeigt der Planer genaue Werte. „Gebot oben“ = was Werbetreibende für die oberen Anzeigenplätze geboten haben (unterer bis oberer Bereich). Für Platz 1 muss man eher mit dem oberen Wert rechnen.

| Keyword | Suchanfragen/Monat | Gebot oben (unterer–oberer Bereich) |
|---|---|---|
| praxisreinigung köln | 10–100 | 3,80–41,19 € |
| praxisreinigung aachen | 10–100 | keine Daten |
| büroreinigung köln | 100–1.000 | 3,63–23,90 € |
| büroreinigung aachen | 10–100 | 0,83–4,27 € |
| treppenhausreinigung köln | 100–1.000 | 2,34–8,01 € |
| treppenhausreinigung aachen | 10–100 | 1,50–5,26 € |
| gebäudereinigung köln | 1.000–10.000 | 2,14–6,93 € |
| gebäudereinigung aachen | 100–1.000 | 2,00–5,02 € |
| reinigungsfirma köln | 100–1.000 | 2,96–7,25 € |
| reinigungsfirma aachen | 100–1.000 | 1,34–6,02 € |

Keine Daten: arztpraxis-, zahnarztpraxis-, kita- und gewerbereinigung in beiden Städten.

## Wettbewerber-Keywords (Keyword-Planer, Deutschland, abgerufen 06.12.2026)

Eigene Kampagne mit festem Budgetdeckel, Ziel `wechsel-<stadt>.html`, Standort Köln bzw. Aachen + Umland. Ausschließen: jobs, stellenangebote, gehalt, ausbildung, minijob, bewerbung, kununu, erfahrungen mitarbeiter, telefonnummer, kontakt, login. Volumen sind deutschlandweit; Namen wie „wirtz“, „schwarz weiss“, „ferma“ sind mehrdeutig, deshalb nur als Wortgruppe zusammen mit „gebäudereinigung“/„reinigung“.

| Suchwort | Stadt | Suchen/Monat | Gebot oben (unten–oben) |
|---|---|---|---|
| can facility services | Köln (+ Aachen) | 100–1.000 | 1,07–6,46 € |
| ferma gebäudereinigung | Köln | 100–1.000 | keine Daten |
| wirtz gebäudereinigung | Köln | 100–1.000 (mehrdeutig) | keine Daten |
| gebäudereinigung roland | Köln | 10–100 | 2,10–6,69 € |
| reinwerk gebäudereinigung | Köln | 10–100 | 1,01–3,27 € |
| holte gebäudereinigung | Köln | 10–100 | 0,89–4,31 € |
| vds gebäudereinigung, clean concept plus, services cologne, felijam | Köln | je 10–100 | keine Daten |
| büromeister köln, buchholz reinigungsservice, fubo gebäudereinigung | Köln | zu wenig | – |
| crysta reinigungsservice | Aachen | 10–100 | 1,96–6,66 € |
| adler gebäudeservice, cleanio, klenkes gebäudereinigung, el cleaning, nrg gebäudereinigung, hajo gebäudereinigung | Aachen | je 10–100 | keine Daten |
| rezvani services, gebäudemeister aachen, kirchberger gebäudereinigung, ruf gebäudereinigung | Aachen | zu wenig | – |
| schwarz weiss reinigung | Köln + Aachen | 1.000–10.000 (vermutlich mehrdeutig) | 0,51–1,87 € |
| piepenbrock / wisag / dussmann | groß | je 10.000–100.000 | 0,21–2,77 € (viel Jobsuche → eher nicht) |
| helpling / book a tiger | Plattform | 10.000–100.000 / 100–1.000 | 0,08–1,42 € / 0,97–4,66 € (überwiegend Haushalt) |
| reinigungsfirma gesucht | allgemein | 100–1.000 | 1,16–4,14 € |
| neue reinigungsfirma, reinigungsfirma kündigen | allgemein | je 10–100 | keine Daten |
| reinigungsfirma wechseln | allgemein | zu wenig | – |
| clean connect köln (eigener Name) | – | 10–100 | 1,78–5,17 € |

Wettbewerberliste mit Websites: Recherche 06.12.2026 (Suchtreffer, werkenntdenbesten, kennstdueinen, golocal); ob diese Firmen selbst Anzeigen schalten, ist nicht geprüft (Google-Anzeigenvorschau nutzen).

## Vor dem Start offen

- Fynns OK und Testbudget.
- Altes Google-Ads-Konto (cleanconnect.reinigungsdienst@gmail.com, aufgelöst) reaktivieren, Zahlungsart prüfen.
- Conversion-Aktionen anlegen, IDs in `einwilligung.js` eintragen; Clarity-Projekt anlegen.
- Variante c / Wechsel-Seite: „Ihr Team spricht Deutsch“ gilt für alle, die beim Kunden reinigen, auch für das künftige Aachen-Team (Julian 06.12.2026). Noch bestätigen: „Sie lernen Ihr Team bei der Erstreinigung kennen“ und „Start nach Vertragsende“. Teamfoto (Mitarbeiterin am Firmenwagen) stammt von der Startseite.
- Wettbewerber-Kampagne: Julian entscheidet bewusst (Restrisiko Markenrecht trotz Regeln oben).
- Erstreinigung (Variante a), Julian 06.12. abends: kostenlos nur bei anschließendem Auftrag, sonst 32 € netto/Std. nur Arbeitszeit vor Ort, Anfahrt inklusive. Keine Stundengrenze (Julian 06.12.). Offen: ist „Material inklusive“ richtig?
