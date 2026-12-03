"""Vorher/Nachher aus eigenen Einsätzen für vorher-nachher.html, /team.html und die Standortseiten (06.11.2026).

Nur eigene Fotos, von Julian freigegeben, ohne Kundennamen, Personen oder Firmenschilder.
Bilder als WebP ohne Metadaten (kein GPS) nach images/praxis/ legen, 800 px breit:
  cwebp -q 78 -metadata none -resize 800 0 <quelle> -o images/praxis/<name>.webp
Texte beschreiben nur, was auf den Fotos zu sehen ist. Ort und Zeitraum nur eintragen,
wenn sie belegt sind, sonst None lassen.

Felder je Fall:
  titel       kurze Überschrift
  objekt      Art des Objekts
  leistung    Leistung als Text
  leistungen  Schlüssel aus leistungen.py; dort erscheint das Paar auf allen Standortseiten
  ort, seit   Stadt bzw. Zeitpunkt oder None
  aufgabe     1-2 Sätze: Was war vorher?
  ergebnis    1-2 Sätze: Was ist nachher anders?
  vorher, nachher  Dateiname in images/praxis/
  bilder      optional statt vorher/nachher: [(datei, "vorher"|"nachher"|"einsatz"), ...], bis zu drei
  ergebnis_label  optional, Standard "Nachher" (z. B. "Im Einsatz", wenn kein Nachher-Foto da ist)
  format      "hoch" oder "quer" (Seitenverhältnis der Fotos)
  bildtext    ehrliche Beschreibung, was auf den Fotos zu sehen ist
"""

PRAXIS = [
    # Entrümpelung einer stark vermüllten Wohnung, Fotos vom 28.11.2026 (WhatsApp). Zugeschnitten, damit keine Personen
    # und kein Spiegelbild zu sehen sind; Ort bleibt leer, damit die Wohnung nicht zuzuordnen ist.
    # 03.12.2026: Vorher wieder unverzerrt (Ausschnitt des Originals), Nachher aus dem hochaufgelösten Original nur
    # skaliert und leicht gedreht auf denselben Ausschnitt gelegt (Startseiten-Regler), keine Perspektivverzerrung.
    {"titel": "Bad in einer vermüllten Wohnung", "objekt": "Badezimmer in einer Wohnung", "leistung": "Entrümpelung",
     "leistungen": ["entruempelung"], "ort": None, "seit": None,
     "aufgabe": "Kleidung, Müll und Flaschen auf dem Boden, Toilette und Fliesen stark verschmutzt.",
     "ergebnis": "Bad geräumt, Abfall entsorgt, Toilette, Waschbecken und Boden gründlich gereinigt.",
     "vorher": "entruempelung-wohnung-bad-vorher.webp", "nachher": "entruempelung-wohnung-bad-nachher.webp", "format": "hoch",
     "bildtext": "Badezimmer mit Waschbecken und Wand-WC, vorher Boden voller Kleidung, Müll und Verschmutzungen, nachher leer und sauber"},
    {"titel": "Wohnzimmer voller Flaschen und Müll", "objekt": "Wohnbereich in derselben Wohnung", "leistung": "Entrümpelung",
     "leistungen": ["entruempelung"], "ort": None, "seit": None,
     "aufgabe": "Leere Flaschen, Müllsäcke und Verpackungen auf Boden, Sofa und Tisch.",
     "ergebnis": "Flaschen und Müll geräumt und entsorgt, Laminat gereinigt.",
     "vorher": "entruempelung-wohnung-wohnzimmer-vorher.webp", "nachher": "entruempelung-wohnung-wohnzimmer-nachher.webp",
     "format": "hoch",
     "bildtext": "Wohnung mit Laminatboden, vorher voller Flaschen und Müll, nachher geräumt und gereinigt"},
    {"titel": "Bürofläche nach dem Umbau", "objekt": "Bürofläche mit Teppichboden", "leistung": "Bauendreinigung",
     "leistungen": ["bauendreinigung"], "ort": None, "seit": None,
     "aufgabe": "Nach den Malerarbeiten lagen Abdeckvlies, Bauschutt, Werkzeug und Putzreste auf dem Teppich.",
     "ergebnis": "Fläche geräumt, Reste entsorgt, Teppich gründlich gesaugt. Die Räume waren danach bezugsfertig.",
     "vorher": "bauendreinigung-bueroflur-vorher.webp", "nachher": "bauendreinigung-bueroflur-nachher.webp", "format": "hoch",
     "bildtext": "Büroflur mit Glaswänden, vorher mit Abdeckvlies und Bauresten, nachher leer und gesaugt"},
    {"titel": "Granittreppe nach den Bauarbeiten", "objekt": "Treppenhaus in einem Bürogebäude", "leistung": "Bauendreinigung",
     "leistungen": ["bauendreinigung", "treppenhausreinigung"], "ort": None, "seit": None,
     "aufgabe": "Baustaub, Bauabfall und Schmutzstreifen auf Stufen und Setzstufen.",
     "ergebnis": "Stufen nass gereinigt, Setzstufen abgewischt. Der Granit glänzt wieder.",
     "vorher": "bauendreinigung-granittreppe-vorher.webp", "nachher": "bauendreinigung-granittreppe-nachher.webp", "format": "hoch",
     "bildtext": "Granittreppe mit grauen Setzstufen, vorher staubig mit Abfall, nachher sauber und glänzend"},
    {"titel": "Atrium vor der Übergabe", "objekt": "Atrium eines Bürogebäudes mit grünem Bodenbelag", "leistung": "Bauendreinigung",
     "leistungen": ["bauendreinigung"], "ort": None, "seit": None,
     "aufgabe": "Folienreste, Klebeband, Papier und Kleinteile verteilt über die ganze Fläche.",
     "ergebnis": "Alles aufgesammelt und entsorgt, Belag gesaugt. Die Fotos sind zu unterschiedlichen Tageszeiten entstanden.",
     "vorher": "bauendreinigung-atrium-buerogebaeude-vorher.webp", "nachher": "bauendreinigung-atrium-buerogebaeude-nachher.webp", "format": "hoch",
     "bildtext": "Großes Atrium mit grünem Belag, vorher mit Abfall, nachher leer"},
    # 03.12.2026: Nachher-Foto war um 90° gedreht. Jetzt 90° gegen den Uhrzeigersinn gedreht, beide im Querformat
    # (Vorher als 4:3-Ausschnitt), damit Regale und dunkler Streifen auf beiden Fotos gleich liegen.
    {"titel": "Fliesenboden in einer Gewerbeküche", "objekt": "Spülküche eines Gastronomiebetriebs", "leistung": "Grundreinigung",
     "leistungen": ["grundreinigung"], "ort": None, "seit": None,
     "aufgabe": "Grauer Schmutzfilm auf den Fliesen, dunkle Fugen, Essensreste unter den Regalen.",
     "ergebnis": "Boden gründlich gereinigt, auch unter den Regalen. Die Fugen sind wieder hell.",
     "vorher": "grundreinigung-gewerbekueche-fliesenboden-vorher.webp", "nachher": "grundreinigung-gewerbekueche-fliesenboden-nachher.webp", "format": "quer",
     "bildtext": "Rutschhemmender Fliesenboden einer Küche, vorher verschmutzt, nachher frisch gereinigt"},
    # WhatsApp-Fotos vom 01.12.2026, von Julian am 02.12. geschickt. Nachher-Foto per Bildabgleich auf den
    # Ausschnitt des Vorher-Fotos gedreht, damit beide gleich ausgerichtet sind. Kein Ort, keine Personen.
    {"titel": "Ecke hinter dem Badschrank", "objekt": "Badezimmer mit Holzschrank", "leistung": "Grundreinigung",
     "leistungen": ["grundreinigung"], "ort": None, "seit": None,
     "aufgabe": "Staub, Haare und dunkle Ablagerungen in der schmalen Ecke zwischen Schrank und gefliester Wand.",
     "ergebnis": "Ecke, Bodenfliesen und Sockel gründlich gereinigt, auch dort, wo man im Alltag nicht hinkommt.",
     "vorher": "grundreinigung-bad-ecke-schrank-vorher.webp", "nachher": "grundreinigung-bad-ecke-schrank-nachher.webp", "format": "hoch",
     "bildtext": "Schmale Ecke zwischen Holzschrank und gefliester Wand, vorher mit Staub und Haaren, nachher sauber"},
    {"titel": "WC mit Ablagerungen", "objekt": "Sanitärraum in einem Büro", "leistung": "Sanitärreinigung",
     "leistungen": ["grundreinigung", "unterhaltsreinigung", "bueroreinigung"], "ort": None, "seit": None,
     "aufgabe": "Dunkle Ablagerungen in der Spülrinne unter dem Rand.",
     "ergebnis": "Ablagerungen entfernt, die Keramik ist wieder durchgehend weiß.",
     "vorher": "sanitaerreinigung-wc-buero-vorher.webp", "nachher": "sanitaerreinigung-wc-buero-nachher.webp", "format": "hoch",
     "bildtext": "Wand-WC von oben, vorher mit dunklen Streifen in der Spülrinne, nachher sauber"},
    # Fotos vom 07.04.2026, von Julian am 03.12. geschickt (PHOTO-2026-04-07-13-04-28 und "… 2"). Kein Ort.
    {"titel": "Waschbecken mit Ablagerungen", "objekt": "Waschbecken in einem Sanitärraum", "leistung": "Sanitärreinigung",
     "leistungen": ["unterhaltsreinigung"], "ort": None, "seit": None,
     "aufgabe": "Grünliche Reste und ein grauer Belag im Becken rund um den Abfluss.",
     "ergebnis": "Becken und Abfluss gereinigt, die Keramik ist wieder durchgehend weiß.",
     "vorher": "sanitaerreinigung-waschbecken-vorher.webp", "nachher": "sanitaerreinigung-waschbecken-nachher.webp", "format": "hoch",
     "bildtext": "Weißes Waschbecken mit Abfluss, vorher mit grünlichen Resten und Belag, nachher sauber"},
    {"titel": "Spüle in der Teeküche", "objekt": "Teeküche in einem Büro", "leistung": "Büroreinigung",
     "leistungen": ["unterhaltsreinigung", "bueroreinigung"], "ort": None, "seit": None,
     "aufgabe": "Kalk- und Rostränder um den Abfluss, Ablagerungen im Becken.",
     "ergebnis": "Becken und Sieb von Kalk und Rost befreit, Edelstahl trocken gewischt.",
     "vorher": "bueroreinigung-teekueche-spuele-vorher.webp", "nachher": "bueroreinigung-teekueche-spuele-nachher.webp", "format": "hoch",
     "bildtext": "Edelstahlspüle mit Mischbatterie, vorher mit Kalk- und Rosträndern, nachher sauber"},
    {"titel": "Glasdach mit Belag", "objekt": "Glasdach über einem Eingang", "leistung": "Glasreinigung",
     "leistungen": ["glasreinigung"], "ort": None, "seit": None,
     "aufgabe": "Schmutzbelag und Wasserflecken auf allen Scheiben, kaum noch durchsichtig.",
     "ergebnis": "Scheiben und Profile gereinigt. Das Glas ist wieder klar und spiegelt.",
     "vorher": "glasdachreinigung-eingang-vorher.webp", "nachher": "glasdachreinigung-eingang-nachher.webp", "format": "hoch",
     "bildtext": "Glasdach mit Aluminiumprofilen, vorher trüb und fleckig, nachher klar"},
    {"titel": "Fenster mit Schlieren", "objekt": "Fenster in einem Bürogebäude", "leistung": "Glasreinigung",
     "leistungen": ["glasreinigung"], "ort": None, "seit": None,
     "aufgabe": "Schlieren und Schmutz auf der Scheibe, gegen die Sonne deutlich sichtbar.",
     "ergebnis": "Scheibe streifenfrei gereinigt, der Blick nach draußen ist wieder klar.",
     "vorher": "fensterreinigung-buerofenster-vorher.webp", "nachher": "fensterreinigung-buerofenster-nachher.webp", "format": "hoch",
     "bildtext": "Blick durch ein Bürofenster in einen Innenhof, vorher mit Schlieren, nachher klar"},
    {"titel": "Klinkerfassade nach einem Brand", "objekt": "Wohnhaus mit Klinkerfassade", "leistung": "Fassadenreinigung",
     "leistungen": ["fassadenreinigung"], "ort": None, "seit": None,
     "aufgabe": "Nach einem Brand großflächig schwarzer Ruß auf dem Klinker.",
     "ergebnis": "Ruß entfernt, der rote Klinker ist wieder sichtbar. Das Nachher-Foto zeigt dieselbe Wand aus einem etwas anderen Winkel.",
     "vorher": "fassadenreinigung-klinkerfassade-vorher.webp", "nachher": "fassadenreinigung-klinkerfassade-nachher.webp", "format": "hoch",
     "bildtext": "Klinkerwand neben einem Tor, vorher schwarz vom Ruß nach einem Brand, nachher rot"},
    # Mitarbeitende auf den Fotos haben eingewilligt (laut Julian 06.11.2026, AV und Datenschutzerklärung unterschrieben).
    # Nachher-Foto vom 01.09.2026 (PHOTO-2026-09-01-10-03-20), von Julian am 03.12. geschickt.
    {"titel": "Grundreinigung im Café", "objekt": "Gastraum eines Cafés mit Boden in Betonoptik", "leistung": "Grundreinigung",
     "leistungen": ["grundreinigung"], "ort": None, "seit": None,
     "aufgabe": "Flecken, Laufspuren und ein grauer Schmutzfilm auf dem ganzen Boden im Gastraum.",
     "ergebnis": "Boden mit der Einscheibenmaschine geschrubbt und Schmutzwasser aufgenommen. Der Boden ist wieder gleichmäßig und glänzt.",
     "bilder": [("grundreinigung-cafe-boden-vorher.webp", "vorher"), ("grundreinigung-cafe-boden-einscheibenmaschine.webp", "einsatz"),
                ("grundreinigung-cafe-boden-nachher.webp", "nachher")],
     "format": "hoch",
     "bildtext": "Café-Boden in Betonoptik, vorher mit Flecken und Laufspuren, bei der Reinigung mit der Einscheibenmaschine und nachher glänzend"},
    # Foto vom 09.04.2026 (PHOTO-2026-04-09-08-59-24), von Julian am 03.12. geschickt; Mitarbeiter mit Einwilligung, Ort leer.
    {"titel": "Terrazzoboden im Sozialraum", "objekt": "Sozialraum mit Spinden und Terrazzoboden", "leistung": "Grundreinigung",
     "leistungen": ["grundreinigung"], "ort": None, "seit": None,
     "aufgabe": "Grauschleier und eingetretener Schmutz auf dem ganzen Terrazzoboden.",
     "ergebnis_label": "Im Einsatz",
     "ergebnis": "Boden mit Reinigungslösung eingeweicht und mit der Einscheibenmaschine geschrubbt, auch entlang der Spinde.",
     "bilder": [("grundreinigung-terrazzo-sozialraum-einscheibenmaschine.webp", "einsatz")],
     "format": "hoch",
     "bildtext": "Mitarbeiter reinigt einen Terrazzoboden im Sozialraum mit der Einscheibenmaschine"},
]
