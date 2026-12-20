# Landingpages und Kampagnen für Google Ads (Stand 06.12.2026)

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

Kontakt auf allen Seiten (Julian 06.12.2026): eigene Ads-Nummer 0157 92492768 (`tel:+4915792492768`) und anfrage@cleanconnect.de (Weiterleitung an jm@), ohne Namen (Julian steht nicht namentlich auf CC-Seiten). Die normale Handynummer und jm@ stehen auf den lp/-Seiten nirgends, damit Anrufe und Mails eindeutig aus Ads kommen. Quelle: `TEL`/`MAIL` in `scripts/ads/landingpages.py`; `kampagne.py` prüft, dass sie zum Anruf-Asset passen. Antworten auf anfrage@-Mails wie gewohnt über das Inbox-Tool aus jm@. Umami zählt Klicks auf diese Nummer als `Anruf` mit `nummer = ads` (`statistik.js`). Überschriften ohne Punkt; Handy zuerst: keine Silbentrennung in Überschriften, Vergleich am Handy als Karten. Prüfskript: kein Wort getrennt, kein Überlauf bei 360/390/1280 px.

Dazu je Stadt eine **Wechsel-Seite** `lp/wechsel-<stadt>.html` (Variante `w`) für Wettbewerber-Keywords und „Reinigungsfirma wechseln“: Erstreinigung kostenlos als Vergleich, Wechsel in 4 Schritten (Start nach Vertragsende), Vergleichstabelle, alle drei Leistungen mit Preis, Formular mit „Was wird gereinigt?“ und „Vertrag endet am“. **Auf der Seite und in den Anzeigen steht kein fremder Firmenname** (Markenrecht, § 6 UWG), auch keine automatische Keyword-Einfügung in den Anzeigentext.

Alle Varianten haben dieselben Bausteine darunter (Leistungsumfang, echte Vorher/Nachher-Fotos, 3 Google-Bewertungen, Formular, FAQ), damit der Test nur den Ansatz vergleicht.

**Keine Preisrechnungen auf den Seiten (Julian 06.12.2026: „wir wollen keinen abschrecken“).** Keine Mindestpreise, Preisbeispiele oder Richtwerte; nur „fester Monatspreis nach kostenloser Besichtigung“. Einzige Beträge: „0 €“ der Erstreinigung und die 32 € netto/Std. Arbeitszeit, falls nach der Erstreinigung kein Auftrag kommt (Variante a, Wechsel). Der Fußzeilen-Link „Preise“ ist entfernt.

## Bildtest im Hero

Jede Seite zeigt im Kopf der Karte seit 09.12.2026 fest das Foto `team` (vorher zufällig eines von dreien; abgeschaltet, weil bei wenigen Klicks nicht Bild und Anzeigentext gleichzeitig variieren sollen). Funktion `bildkopf()` in `landingpages.py`:

| bild | Foto |
|---|---|
| `team` | Mitarbeiter bei der Reinigung im Harley-Davidson-Store (schon auf der Website) |
| `kontakt` | Porträt Ansprechpartnerin Kundenbetreuung (Sarbjit, Fotograf; `images/ansprechpartnerin-kundenbetreuung-clean-connect-720.webp`) |
| `vorher` | Vorher/Nachher der jeweiligen Leistung (Treppenhaus/Wechsel: Granittreppe) |

- Ohne `?bild=` immer `team`, ohne Cookie und ohne Speicherung. Die Wahl wird als `?bild=…` in die Adresse geschrieben: Neuladen zeigt dasselbe Bild, und Umami zählt Seitenaufrufe je Bild (`bild` steht in der Liste der übernommenen Parameter in `statistik.js`).
- `?bild=team|kontakt|vorher` erzwingt ein Bild (Durchsicht, Screenshots).
- Jede Anfrage-Mail enthält `bild`; jedes Umami-Ereignis der Landingpages (Anruf, Formular, mit Einwilligung auch Formular begonnen, Lesezeit …) bekommt `variante` und `bild` angehängt (`lp.js`).
- Auswertung: Bild unabhängig vom Ansatz ausgelost → Bild und Ansatz (a/b/c) getrennt auswerten, jeweils über alle Seiten zusammen. Nur Köln, Aachen hat zu wenig Verkehr.

## Kampagnen, Keywords, Anzeigen (Stand 06.12.2026)

**Stand 09.12.2026 (Änderungsliste KI-Prüfung, Julian „Ja, freigeben“):** gemeinsames Budget „CC Suche gesamt“ für Praxis + Büro (Dezember 27 €/Tag, nur 10.–18.12.; ab 05.01.2027 19,70 €/Tag wegen 30,4-Regel), Gebäudereinigung bleibt pausiert, Gebote Praxis 5,00 / Büro 4,50 / Unterhalt 4,00 €. Anzeigen: Botschaftstest nur in Büro (d „Absprachen auf Deutsch“ vs. t „Immer dasselbe feste Team“ auf Position 2, sonst identisch, beide auf die c-Seite), Praxis und Unterhalt je d; alte a/c-Anzeigen pausiert. Sitelinks, Zusatzinfos, Anruf-Zeiten und URL-Suffix stehen ebenfalls in `kampagne.py` (Export `4-assets.csv`). Formularfeld Firma ist Pflicht, Kopfbild fest `team`.

**Einzige Quelle: `scripts/ads/kampagne.py`.** Dort stehen Kampagnen, Budgets (Vorschlag), Anzeigengruppen, Keywords, Ausschlüsse und alle Anzeigentexte. `python3 scripts/ads/kampagne.py` prüft Zeichengrenzen (Überschrift 30, Beschreibung 90, Pfad 15), kein „!“ in Überschriften, „Erstreinigung gratis/kostenlos“ nur mit Bedingung, keine Ausschlüsse, die eigene Keywords blockieren. Danach schreibt es die Import-Dateien nach `ads-export/` (nicht im Repo):
`1-kampagnen-gruppen-keywords.csv`, `2-ausschluss-keywords.csv`, `3-anzeigen.csv` (Spalten wie Google Ads Editor / Mehrfachupload, alles pausiert).

**Live-Daten: Google Sheet „CC Google Ads – Steuerung“** (Julians Drive, `1kj8d67r28YPlXbArEA8O1FdZ0WHfWPZxoOkGT4_63g0`). Reiter: Start (Regeln), Regeln & Budget, Leads (Suchwort → Auftrag), Wochenwerte, Suchbegriffe-Log, Änderungen, Keywords, Ausschluss, Anzeigen, Kunden nach Branche, Praxis-Antworten, Checkliste Start. Jeder Wert dort mit Quelle und Datum; Texte nie nur im Konto oder nur im Sheet ändern, sondern erst in `kampagne.py`.

- Kampagnen Köln: `CC Suche Praxis Koeln` (Praxisreinigung), `CC Suche Buero Koeln` (Büroreinigung, Unterhaltsreinigung → Büro-Seiten) und `CC Suche Gebaeudereinigung Koeln` (Julian 06.12.: „Ja, aufnehmen“, für mehr Volumen; Büro-Seiten, Überschrift „Für Firmen und Büros“ / „Reinigung für Unternehmen“ auf Position 2 fixiert, zusätzliche Ausschlüsse gegen Bewerber und Privat, Suchbegriffe in den ersten 3 Wochen täglich prüfen). Treppenhaus, „reinigungsfirma köln“ und „putzfirma“ vorerst nicht (Treppenhaus-Aufträge klein, die anderen ziehen Bewerber und Privatleute). Wettbewerber und Aachen später.
- Keywords nur Wortgruppe oder genau passend, Ausschlussliste für alle Kampagnen, dazu kampagnenbezogene Ausschlüsse (`AUSSCHLUSS_KAMPAGNE`, z. B. „reinigungskraft“ bei Gebäudereinigung und seit 10.12. bei Büro, seit 11.12. auch bei Praxis).
- Je Anzeigengruppe zwei responsive Suchanzeigen: **a** (Erstreinigung, Beschreibung 1 mit Bedingung fixiert) und **c** (Team spricht Deutsch). b und d bleiben pausiert, bis a gegen c entschieden ist (Regel R5 im Sheet). Grund: Köln bringt realistisch nur 40–60 Klicks im Monat.
- Jede Aussage in den Anzeigen steht so auf der Landingpage. Wechselgründe aus den Antworten der Praxen auf Kaltmails (Reiter Praxis-Antworten).
- Anzeigenrotation „Nicht optimieren, unbegrenzt abwechseln“. Bildtest läuft mit, Auswertung frühestens nach 3 Monaten.
- Kontoeinstellungen: nur Suchnetzwerk, ohne Suchpartner und Display; AI Max (bei neuen Suchkampagnen standardmäßig an) mit Textanpassung und URL-Erweiterung aus, sonst kann Google „kostenlos“ ohne Bedingung in Anzeigen schreiben; automatisch übernommene Empfehlungen aus; Standortoption „Personen am Ort“.
- Suffix der finalen URL (Kontoebene), siehe `docs/messkonzept.md`:
  `utm_source=google&utm_medium=cpc&utm_campaign={campaignid}&utm_content={creative}&utm_term={keyword}`
- Anruf-Asset mit der Ads-Nummer 0157 92492768 (`ANRUF_ASSET` in `kampagne.py`) und Google-Weiterleitungsnummer, damit Anrufe aus Anzeigen einem Keyword zugeordnet werden; Standort-Asset (Google-Unternehmensprofil) für Sterne und Adresse.
- Kanäle im Sheet (Reiter Leads): „Anruf Ads-Nummer“ (Anzeige oder Landingpage), „Mail anfrage@“, „Formular“. Ein Anruf über die Weiterleitungsnummer ist zusätzlich in Google Ads gezählt, ein direkter Anruf von der Landingpage nur über Umami (`nummer = ads`) und die Eintragung im Sheet.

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

## Überarbeitung 20.12.2026 (Umami 30.11.–19.12.)

Büro-Köln-c: 49 Sitzungen, zwei Drittel Handy, 69 % Absprung, Ø 43 s, 0 echte Anfragen. Suchwörter vor allem „gewerbereinigung köln“ (15) und „unterhaltsreinigung köln“ (15), kaum „büroreinigung“.
- **Suchwort-Abgleich** (`lp.js`, `data-kw` aus `hero()`): Auf den Büro-Seiten steht in Label und H1 „Gewerbereinigung“, „Unterhaltsreinigung“ oder „Gebäudereinigung“, wenn `utm_term` das Wort enthält. Nur feste Wörter, nie das Suchwort selbst.
- **Variante c** zeigt unter den Knöpfen „Besichtigung und Angebot kostenlos · fester Monatspreis“ (vorher kein Angebot im ersten Bildschirm).
- **Einwilligungsbanner** (`einwilligung.js`, gilt für die ganze Website): erste Ebene kürzer, auf dem Handy „Nur notwendige“ und „Alle akzeptieren“ gleich groß nebeneinander; das Banner deckte vorher über die Hälfte des Handy-Bildschirms ab. Rechtsgrundlagen (§ 25 TDDDG, Art. 6 DSGVO) stehen jetzt unter „Einstellungen“.
