# Messkonzept cleanconnect.de (Stand 05.12.2026)

Ziel: wissen, welche Kanäle, Anzeigen, Suchwörter, Flyer und Seiten zu Anrufen und Anfragen führen, bevor mehr Geld in Google Ads fließt.

## Zwei Ebenen

| Kategorie im Banner | Was | Einwilligung | Wo ansehen |
|---|---|---|---|
| Notwendig / Grundzählung | Umami: Seitenaufrufe, Herkunft, Anruf, E-Mail, Formular, 404 | nein (berechtigtes Interesse, keine Cookies) | https://statistik.cleanconnect.de |
| Erweiterte Statistik | Umami: Lesezeit, Scrolltiefe, Knöpfe, Links, Rechner, Formular begonnen, FAQ, Video | ja | Umami |
| Google Ads: Erfolgsmessung | Conversions, Klick-ID + Herkunft im Formular | ja | Google Ads → Ziele |
| Google Ads: Remarketing | Remarketing-Listen (ad_personalization) | ja | Google Ads → Zielgruppen |
| Microsoft Clarity | Heatmaps, Sitzungsaufzeichnungen | ja | clarity.microsoft.com |
| Google Maps | Karten ohne Klick | ja | |

Warum die erweiterte Statistik eine Einwilligung braucht: Nach DSK-Orientierungshilfe Digitale Dienste (Rn. 87–90) und EDSA-Leitlinien 2/2023 ist auch das Auslesen per JavaScript an den eigenen Server ein Zugriff nach § 25 TDDDG; ausgenommen ist höchstens eine einfache Reichweitenzählung. Lesezeit, Scrolltiefe und Klickverhalten gehen darüber hinaus (Rechtsprüfung 05.12.2026).

Die Grundzählung erfasst alle Besucher, alles andere nur die, die zustimmen. Die Zustimmungsquote steht in Umami unter dem Ereignis „Einwilligung“. Das Banner erscheint sofort (Kategorien Erweiterte Statistik und Google Maps); Google Ads und Clarity kommen dazu, sobald ihre IDs eingetragen sind, und dann wird jeder Besucher neu gefragt.

## Ereignisse in Umami

Grundzählung (immer): Seitenaufruf, Anruf, E-Mail, Formular, 404, Einwilligung. Alle anderen nur mit „Erweiterte Statistik“.

| Ereignis | Daten | Wozu |
|---|---|---|
| Anruf | nummer (festnetz/mobil/ads), bereich | welcher Telefon-Knopf zieht; `ads` = eigene Ads-Nummer 0157 92492768, steht nur auf den Landingpages (lp/) |
| E-Mail | adresse, bereich | |
| Formular begonnen | formular | Abbruchquote = begonnen − abgeschickt |
| Formular | formular, objektart, gefunden / variante / art, einsaetze | echte Anfragen, nach Objektart |
| Rechner benutzt | werkzeug | Kaufinteresse |
| Knopf | text, ziel, bereich | welche Knöpfe auf andere Seiten klicken |
| Link extern | ziel (Domain), bereich | z. B. Google-Bewertungen |
| Download | datei | Broschüre |
| Frage geöffnet | frage | welche Fragen Kunden haben (Inhalte, Ads-Texte) |
| Video | datei | |
| Lesezeit | sekunden, tiefe (0/25/50/75/100) | bei jedem Verlassen/Tabwechsel die sichtbaren Sekunden seit dem letzten Senden; Ø Lesezeit = Summe sekunden / Seitenaufrufe |
| 404 | pfad | kaputte Links finden |
| Einwilligung | auswahl (alle/notwendig/auswahl) | Zustimmungsquote |

`bereich` = kopf, fuss, hero, schwebend, banner oder die id des Abschnitts.

Herkunft je Besuch: `?quelle=`, `utm_source/medium/campaign/term/content` und `gclid=1` (Anzeigenklick; die echte Kennung geht nicht an Umami). Umami erkennt dieselbe Kombination aus IP und Browser einen Monat lang als dieselbe Sitzung wieder; mehr Wiedererkennung geht ohne Einwilligung nicht.

Nicht gezählt: automatisierte Browser (Tests, Bots mit `navigator.webdriver`) und Geräte mit `?intern=an`.

## Eigene Geräte ausnehmen

Auf jedem eigenen Handy/Rechner und in jedem Browser einmal aufrufen:
https://cleanconnect.de/?intern=an
(rückgängig: `?intern=aus`). Wird gelöscht, wenn man die Website-Daten im Browser löscht.

## QR-Codes, Flyer, Briefe

Immer mit `?quelle=` auf die passende Seite verlinken, Schema `kanal-ort-datum`:

- `https://cleanconnect.de/?quelle=flyer-ehrenfeld-2701`
- `https://cleanconnect.de/praxisreinigung-koeln.html?quelle=brief-praxen-2701`
- `https://cleanconnect.de/?quelle=fahrzeug` (Beschriftung Transporter)
- `https://cleanconnect.de/?quelle=google-profil` (schon im Unternehmensprofil)

Nur Kleinbuchstaben, Ziffern, Bindestrich. Das Kontaktformular der Startseite schickt `quelle` mit, die Anfrage-Mail zeigt also den Flyer.

## Google Ads einrichten (wenn Fynn freigibt)

1. **Konto**: automatische Tag-Kennzeichnung (Auto-Tagging) an lassen.
2. **Tracking-Vorlage / Suffix der finalen URL** (Kontoebene):
   `utm_source=google&utm_medium=cpc&utm_campaign={campaignid}&utm_content={creative}&utm_term={keyword}`
   Damit sieht Umami Kampagne, Anzeige und Suchwort, auch für Besucher ohne Einwilligung.
3. **Conversions anlegen** (Ziele → Conversions → Website, manuell per Code):
   - „Anfrage Formular“ (Kategorie Lead-Formular senden, Wert z. B. 50 €, Zählung „Eine“) → primär
   - „Anruf-Klick Website“ (Kategorie Kontakt, Zählung „Eine“) → sekundär oder primär
   - „E-Mail-Klick“ → sekundär
   Aus dem Event-Snippet `send_to: 'AW-XXXXXXXXX/YYYYYYYY'` die ID `AW-XXXXXXXXX` und je Conversion das Label `YYYYYYYY` in `einwilligung.js` → `KONFIG` eintragen.
4. **Anrufe aus Anzeigen**: Anruf-Asset mit der Ads-Nummer 0157 92492768 (Julian 06.12.2026) und Google-Weiterleitungsnummer, Conversion „Anrufe aus Anzeigen“ ab 60 Sekunden. Das läuft ganz ohne Website und ohne Banner. Dieselbe Nummer und anfrage@cleanconnect.de (Weiterleitung an jm@) stehen auf allen Landingpages, die normale Handynummer und jm@ dort nicht; so ist jeder Anruf auf dieser Nummer und jede Mail an anfrage@ einer Ads-Anfrage zuzuordnen.
5. **Offline-Conversions** (später): Jede Formularanfrage mit Einwilligung enthält `google_klick_id` und `herkunft`. Wird daraus ein Auftrag, die Klick-ID mit Datum in Google Ads hochladen (Ziele → Uploads, Vorlage „Conversions aus Klicks“). Klick-IDs sind 90 Tage gültig.
6. **Remarketing** ist mit der Einwilligung abgedeckt; Zielgruppen erst anlegen, wenn genug Besucher da sind.
7. Search Console mit Google Ads verknüpfen.

## Microsoft Clarity einrichten

1. Projekt auf clarity.microsoft.com anlegen (Microsoft-Konto nötig), Website cleanconnect.de.
2. Projekt-ID (Einstellungen → Setup, Teil nach `/tag/`) in `einwilligung.js` → `KONFIG.clarity`.
3. Einstellungen → Maskierung: **Strict** wählen. Formulare blendet `einwilligung.js` zusätzlich immer aus.
4. Einstellungen → Setup: „Cookies“ an lassen (wir laden Clarity nur nach Einwilligung), IP-Blocking für eigene IPs optional.
5. Clarity bekommt dieselben Ereignisse (Formular, Anruf …) als „Smart Events“, damit kann man Aufzeichnungen nach Anfragen filtern.

## Aktivieren

`einwilligung.js` → `KONFIG` ausfüllen, committen, deployen. Mit der ersten ID erscheinen die neuen Kategorien im Banner, und alle Besucher werden neu gefragt. Danach in Google Ads „Tag-Diagnose“ und in Clarity „Live“ prüfen.

## Technik

- `scripts/statistik.py` setzt `einwilligung.js` und `statistik.js` (in dieser Reihenfolge, beide `defer`) in jede Seite; `build.py` und `publish_blog.py` rufen es auf.
- `einwilligung.js` stellt `window.ccEinwilligung` bereit (statistik, google, remarketing, clarity, karten, intern, entschieden, oeffnen()). Eine gespeicherte Auswahl gilt nur für die Kategorien, die damals angeboten wurden (`angeboten`). `statistik.js` meldet jedes Ereignis zusätzlich als DOM-Event `cc:ereignis`; `einwilligung.js` leitet es an Google (nur konfigurierte Conversions) und Clarity weiter.
- Link `#cookie-einstellungen` oder Attribut `data-cc-einwilligung` öffnet die Einstellungen; der Link im Fuß wird automatisch eingefügt.
- Google Maps lädt automatisch, wenn „Google Maps“ im Banner erlaubt ist (`maps-consent.js`).
- Test ohne echte Daten: Puppeteer-Skript fängt Anfragen an Umami, Google, Clarity und Web3Forms ab (siehe PR).
