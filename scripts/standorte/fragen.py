"""Fragen-Seite /fragen.html (04.11.2026).

Die Fragen sind nicht ausgedacht, sondern gesammelt aus:
  mail  = Rückfragen von Interessenten und Kunden im Inbox-Tool (Clean-Connect-Kampagnen, 2026)
  suche = Suchanfragen aus der Search Console, für die cleanconnect.de angezeigt wurde
  ki    = lange Suchanfragen im Stil von KI-Assistenten (Search Console)
Jede Antwort beginnt mit dem Kern in ein bis zwei Sätzen (Regel aus dem GEO-Vortrag
vom 04.11.2026). Nur Fakten, die auch auf der Website oder in unseren Angeboten
stehen. Neue Fragen hier eintragen und build.py laufen lassen.
"""

STAND = ("2026-12-02", "Dezember 2026")

# (Gruppe, [(Frage, Antwort, (Link, Linktext) oder None, Quelle)])
import bewertungen as BEW  # noqa: E402
FRAGEN = [
    ("Kosten und Preise", [
        ("Was kostet eine Reinigungsfirma pro Stunde in Köln?",
         "Bei uns kostet die Unterhalts- und Büroreinigung 32 € netto pro Stunde, die Grundreinigung 38 € und die "
         "Glasreinigung 45 €. Die Anfahrt ist immer inklusive. Einen Zuschlag gibt es nur nachts sowie an Sonn- und "
         "Feiertagen, samstags und abends rechnen wir ohne Zuschlag. Die Höhe nennen wir im Angebot.",
         ("preise.html", "Alle Preise"), "suche"),
        ("Was kostet Unterhaltsreinigung im Monat?",
         "Bei einer Reinigung pro Woche lag die Hälfte unserer Angebote zwischen 303 und 694 € netto im Monat, der Median "
         "bei 404 €. Bei zwei Terminen pro Woche lag der Median bei 971 €. Unter 300 € netto im Monat je Objekt nehmen wir "
         "keine Unterhaltsreinigung an, weil Verwaltung und Material sonst nicht gedeckt sind.",
         ("preisspiegel.html", "Preisspiegel aus 113 Angeboten"), "mail"),
        ("Was kostet Treppenhausreinigung?",
         "Für ein Treppenhaus berechnen wir eine feste Monatspauschale von 150 bis 300 € netto. Ein Treppenhaus mit vier "
         "Etagen, wöchentlich gereinigt, liegt bei rund 180–220 € netto im Monat. Wo Ihr Haus in der Spanne liegt, hängt "
         "von Etagen, Parteien und Rhythmus ab.",
         ("treppenhausreinigung-koeln.html", "Treppenhausreinigung in Köln"), "suche"),
        ("Was kostet Gebäudereinigung pro Quadratmeter?",
         "Wir rechnen nicht pro Quadratmeter, sondern nach Zeit. Unser Rechner geht bei Büros von rund 120 m² pro Stunde aus, "
         "bei Praxen von rund 100 m², dazu kommt eine halbe Stunde je Einsatz für Vorbereitung und Wege im Objekt. Bei "
         "hoher Beanspruchung rechnen wir mit 30 %, bei sehr hoher mit 60 % mehr Zeit. Ein Büro mit 200 m² braucht also "
         "etwa 2,25 Stunden pro Einsatz, das sind rund 72 € netto. Ab 600 m² erstellen wir ein individuelles Angebot "
         "nach Besichtigung.",
         ("rechner.html", "Zum Rechner"), "suche"),
        ("Sind Reinigungsmittel und Anfahrt im Preis enthalten?",
         "Ja. Reinigungsmittel, Wasseraufbereitung und die Anfahrt sind im Preis enthalten. Verbrauchsmaterial wie "
         "Toilettenpapier, Seife und Handtücher stellen in der Regel Sie.",
         None, "mail"),
        ("Gibt es Zuschläge für Sonn- und Feiertage?",
         "Ja, für Einsätze nachts sowie an Sonn- und Feiertagen gibt es einen Zuschlag. Wie hoch er ist, steht vorher im "
         "Angebot, damit es auf der Rechnung keine Überraschung gibt.",
         None, "mail"),
        ("Was kosten Grundreinigung und Glasreinigung?",
         "Die Grundreinigung kostet 38 € netto pro Stunde, die Glasreinigung 45 €, jeweils mindestens 150 € netto pro Auftrag. "
         "Wie viele Stunden ein Einsatz braucht, klären wir vorher bei einer Besichtigung oder anhand von Fotos.",
         ("preise.html", "Alle Preise"), "suche"),
        ("Sind die Preise netto oder brutto?",
         "Alle Preise auf dieser Website sind Nettopreise. Dazu kommt die gesetzliche Umsatzsteuer, derzeit 19 %.",
         None, "suche"),
        ("Gibt es günstigere Preise für mehrere Objekte?",
         "Ja. Betreuen wir mehrere Häuser oder Standorte für Sie, zum Beispiel als Hausverwaltung, sprechen wir über "
         "Staffelpreise.",
         None, "mail"),
    ]),
    ("Angebot und Start", [
        ("Wie schnell bekomme ich ein Angebot?",
         "Innerhalb von 24 Stunden an Werktagen nach Ihrer Anfrage melden wir uns. Für größere Objekte vereinbaren wir eine kostenlose "
         "Besichtigung und schreiben danach ein Leistungsverzeichnis, in dem jede Leistung mit Rhythmus steht.",
         ("./#kontakt", "Angebot anfragen"), "mail"),
        ("Kann man die Reinigung erst einmal ausprobieren?",
         "Ja, mit einer einmaligen Erstreinigung zum regulären Stundensatz von 32 € netto, Anfahrt inklusive, ohne Mindestauftrag und ohne "
         "Vertrag. Danach wissen beide Seiten, wie viel Zeit Ihr Objekt wirklich braucht, und das Angebot wird genauer.",
         None, "mail"),
        ("Wie lange gilt ein Angebot?",
         "Das Datum steht im Angebot, meist sind es vier bis sechs Wochen.",
         None, "mail"),
        ("Gibt es eine Mindestlaufzeit?",
         "Nicht zwingend. Üblich sind drei Monate Kündigungsfrist zum Monatsende. Auf Wunsch geht es auch ohne "
         "Mindestlaufzeit oder mit längerer Laufzeit, das wirkt sich leicht auf den Preis aus.",
         None, "mail"),
        ("Kann man mit 14-täglich anfangen und später erhöhen?",
         "Ja. Viele Kunden starten mit einem Rhythmus und passen ihn nach den ersten Wochen an. Mehr oder weniger Termine "
         "lassen sich mit etwas Vorlauf umstellen, der Preis ändert sich entsprechend.",
         None, "mail"),
        ("Geht auch eine einmalige Reinigung ohne Vertrag?",
         "Ja, Glasreinigung, Grundreinigung und Bauendreinigung buchen Sie auch einmalig ohne Reinigungsvertrag. Der "
         "Mindestauftrag für einmalige Reinigungen liegt bei 150 € netto (gilt nicht für die Erstreinigung).",
         None, "mail"),
    ]),
    ("Ablauf im Alltag", [
        ("Muss jemand anwesend sein, wenn gereinigt wird?",
         "Nein. Die meisten Kunden geben uns einen Schlüssel oder einen Zugangscode, danach reinigen wir eigenständig. "
         "Die Schlüsselübergabe stimmen wir vorher mit Ihnen oder Ihrem Ansprechpartner vor Ort ab.",
         None, "mail"),
        ("Reinigen Sie abends oder am Wochenende?",
         "Ja, bei Büros ist das der Normalfall. Wir kommen vor Arbeitsbeginn, nach Feierabend oder am Wochenende, damit "
         "niemand gestört wird.",
         ("bueroreinigung-koeln.html", "Büroreinigung in Köln"), "mail"),
        ("Was passiert, wenn die Reinigungskraft krank oder im Urlaub ist?",
         "Dann übernimmt eine Vertretung aus unserem festen Team. Ihr Objekt ist bei uns dokumentiert, deshalb weiß auch "
         "die Vertretung, was zu tun ist. Fällt ein Termin auf einen Feiertag, holen wir ihn nach Absprache nach.",
         None, "mail"),
        ("Was gehört zur Unterhaltsreinigung?",
         "Die Unterhaltsreinigung ist die regelmäßige Pflege: Böden wischen oder saugen, Sanitärräume und Küchen reinigen, "
         "Oberflächen abwischen und Müll leeren. Was genau und wie oft, steht im Leistungsverzeichnis Ihres Angebots.",
         ("blog/was-ist-unterhaltsreinigung.html", "Was ist Unterhaltsreinigung?"), "suche"),
        ("Was ist der Unterschied zwischen Unterhaltsreinigung und Grundreinigung?",
         "Die Unterhaltsreinigung hält den Alltag sauber und läuft regelmäßig. Die Grundreinigung ist eine gründliche "
         "Tiefenreinigung, bei der Böden maschinell gereinigt und Ablagerungen entfernt werden, etwa vor einer Eröffnung, "
         "bei einem Mieterwechsel oder regelmäßig, je nach Objekt einmal im Jahr bis vierteljährlich.",
         ("blog/grundreinigung-wann-faellig.html", "Wann eine Grundreinigung fällig ist"), "suche"),
    ]),
    ("Leistungen", [
        ("Bieten Sie auch Hausmeisterservice an?",
         "Ja. Wir übernehmen Kontrollgänge, stellen die Mülltonnen zur Abholung raus und wieder zurück, tauschen "
         "Leuchtmittel und erledigen kleine Reparaturen, für 45 € netto pro Stunde. Grünpflege bieten wir nicht an. Sperrmüll-Entsorgung "
         "gehört nicht dazu, Entrümpelung bieten wir separat an.",
         ("hausmeisterservice-koeln.html", "Hausmeisterservice in Köln"), "mail"),
        ("Machen Sie auch reine Fenster- und Glasreinigung?",
         "Ja, auch ohne Reinigungsvertrag. Wir reinigen Fenster, Rahmen, Schaufenster und Glasfronten zu 45 € netto pro "
         "Stunde, mindestens 150 € pro Auftrag.",
         ("standorte/glasreinigung-koeln.html", "Glasreinigung in Köln"), "mail"),
        ("Reinigen Sie auch Arztpraxen und Therapieräume?",
         "Ja, Praxen gehören neben Büros, Kanzleien und Läden zu unseren regelmäßigen Objekten. Besondere Anforderungen an "
         "die Hygiene besprechen wir bei der Besichtigung und nehmen sie ins Leistungsverzeichnis auf.",
         None, "mail"),
        ("Was gehört zur Treppenhausreinigung?",
         "Üblich sind Stufen und Podeste kehren und feucht wischen, Handläufe abwischen, Eingangsbereich und Briefkästen "
         "reinigen sowie Fingerabdrücke an Türen und Glas entfernen. Fenster, Heizkörper, Keller oder Aufzug kommen oft "
         "zusätzlich dazu und sollten schriftlich festgehalten werden.",
         ("blog/treppenhausreinigung-leistungen.html", "Leistungen der Treppenhausreinigung"), "suche"),
        ("Wie oft sollte ein Treppenhaus gereinigt werden?",
         "In Mehrfamilienhäusern sind wöchentlich oder alle 14 Tage üblich. Wöchentlich lohnt sich bei vielen Parteien, "
         "Kindern, Haustieren oder Gewerbe im Haus, in kleinen, ruhigen Häusern reichen oft 14 Tage.",
         ("blog/treppenhausreinigung-wie-oft.html", "Wie oft das Treppenhaus reinigen?"), "suche"),
        ("Übernehmen Sie auch Mähen, Heckenschnitt oder Beetpflege?",
         "Nein, Grünpflege bieten wir nicht an. Zusätzlich zur Reinigung übernehmen wir Kontrollgänge, kleine Reparaturen "
         "und den Winterdienst. Sperrmüll-Entsorgung gehört nicht zum Hausmeisterservice, Entrümpelung bieten wir "
         "separat an.",
         ("broschuere.html", "Unsere Broschüre"), "mail"),
    ]),
    ("Hausverwaltung und Winterdienst", [
        ("Arbeiten Sie für Hausverwaltungen und Eigentümergemeinschaften?",
         "Ja, das ist unser Kerngeschäft. Wir übernehmen Treppenhausreinigung, Unterhaltsreinigung und Winterdienst für "
         "Mehrfamilienhäuser und Wohnanlagen, mit festem Ansprechpartner und dokumentierten Einsätzen.",
         None, "mail"),
        ("Bis wann muss in Köln Schnee geräumt sein?",
         "Laut Kölner Straßenreinigungssatzung sofort nach jedem Schneefall, auf 1,50 Metern Breite. Fällt Schnee nach "
         "20 Uhr oder entsteht danach Glätte, muss bis 7 Uhr am nächsten Morgen geräumt und gestreut sein, an Sonn- und "
         "Feiertagen bis 9 Uhr.",
         ("winterdienst-koeln.html#uhrzeit", "Uhrzeit-Check Winterdienst Köln"), "suche"),
        ("Wird der Winterdienst dokumentiert, etwa für die Versicherung?",
         "Ja, bei jedem Einsatz dokumentieren wir Datum, Uhrzeit und Leistung. Kommt es zu einem Unfall, können Sie oder Ihre "
         "Versicherung so nachweisen, dass geräumt und gestreut wurde.",
         ("winterdienst-koeln.html", "Winterdienst in Köln"), "mail"),
    ]),
    ("Team und Vertrauen", [
        ("Arbeiten Sie mit Subunternehmern?",
         "Nein. Alle Mitarbeitenden sind bei uns angestellt, keine Selbstständigen. Wir sind betriebshaftpflichtversichert.",
         None, "mail"),
        ("Laufen die Absprachen auf Deutsch?",
         "Ja. Absprachen vor Ort, Schlüsselübergaben und Rückmeldungen laufen auf Deutsch, und Sie haben einen festen "
         "Ansprechpartner.",
         None, "mail"),
        ("Wer steht hinter Clean Connect?",
         "Clean Connect wurde 2024 von Fynn Laubkermeier in Köln gegründet, er führt das Unternehmen bis heute. Ein fester "
         "Ansprechpartner im Büro betreut die Kunden und schreibt die Angebote. Dazu kommen mehr als 20 feste Mitarbeitende.",
         ("team.html", "Unser Team"), "mail"),
        ("Wie wird Clean Connect bewertet?",
         BEW.SATZ,
         (BEW.PROFIL, "Bewertungen bei Google"), "ki"),
        ("Woran erkenne ich eine gute Reinigungsfirma?",
         "Fragen Sie nach einem festen Ansprechpartner, festem Personal und angestellten Mitarbeitenden ohne "
         "Subunternehmer. Ein gutes Angebot hat ein Leistungsverzeichnis, und eine Probereinigung zeigt die Qualität, "
         "bevor Sie sich binden.",
         ("blog/reinigungsfirma-finden.html", "Reinigungsfirma finden: die richtigen Fragen"), "ki"),
    ]),
    ("Einsatzgebiet", [
        ("Ist Clean Connect eine Firma aus Köln?",
         "Ja. Unser Büro und Lager liegen in der Forststraße 33 in 51107 Köln (Rath/Heumar), Firmensitz laut Impressum ist "
         "die Berliner Straße 957 in Köln.",
         ("impressum.html", "Impressum"), "mail"),
        ("In welchen Städten reinigen Sie?",
         "In ganz Köln und im Umland: Leverkusen, Bergisch Gladbach, Troisdorf, Wesseling, Brühl, Hürth, Frechen, "
         "Pulheim und Bergheim. Größere Objekte darüber hinaus übernehmen wir auf Anfrage. Deutschlandweit arbeiten wir nicht.",
         ("standorte.html", "Alle Leistungen und Städte"), "mail"),
    ]),
]
