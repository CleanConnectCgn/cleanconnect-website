"""Seiten-eigene Texte Polsterreinigung (Umbau 01.12.2026). Ortsfakten nur aus orte.py (facetten, stadtteile, anfahrt), keine Preise.
Arbeitszeit rechnet seiten/polsterreinigung.py nach rechner.js (Stühle 12 Min., Sofas/Bänke 45 Min.); im Beispieltext steht {std}.
Alle Beispiele sind Annahmen zur Veranschaulichung, keine Kundenprojekte.
"""

INHALT = {'koeln': {'titel': 'Polsterreinigung Köln: Stühle und Sofas vor Ort',
           'meta': 'Polsterreinigung in Köln für Praxen, Gastronomie und Büros: Stühle, Sofas und Bänke vor Ort gereinigt. Stückliste '
                   'ausfüllen und Zeit schätzen.',
           'h1': 'Polsterreinigung in Köln<span>für Wartezimmer in Ehrenfeld, Cafés in der Innenstadt und Bürostühle am Mediapark.</span>',
           'einstieg': 'Wir reinigen Stühle, Sofas und Sitzbänke in Köln direkt vor Ort, nichts muss abgeholt werden. Unser Büro und Lager '
                       'liegen in Rath/Heumar. Ob Praxis in Nippes, Café in Ehrenfeld oder Büro in Deutz, die Stückliste unten zeigt in '
                       'Sekunden, wie viel Zeit Ihre Möbel brauchen.',
           'lokal_titel': 'Polster, die in Köln täglich benutzt werden',
           'lokal': ['In einer Stadt mit so vielen Büros, Praxen und Gastronomiebetrieben sitzen jeden Tag sehr viele Menschen auf '
                     'denselben Polstern. Spuren zeigen sich zuerst an Sitzflächen und Armlehnen.',
                     'In den Bürohäusern der Innenstadt und am Mediapark fallen Bürostühle meist gruppenweise an. Wir reinigen sie '
                     'gesammelt an einem Termin, oft zusammen mit dem Teppich der Etage.',
                     'Wir sitzen selbst in Rath/Heumar und sind rechtsrheinisch in wenigen Minuten bei Ihnen. Über die Rheinbrücken '
                     'erreichen wir auch Ehrenfeld, Lindenthal und die Innenstadt zügig.',
                     'Wer mehrere Standorte in der Stadt betreut, etwa ein Büro in Deutz und eine Filiale in Nippes, bekommt von uns einen '
                     'gemeinsamen Terminplan. So fahren wir die Stadtbezirke nacheinander ab und Sie bekommen eine Rückmeldung, wann '
                     'welches Haus an der Reihe ist.'],
           'ortsmodul': {'titel': 'Wo in Köln Polster gereinigt werden',
                         'raeume': [('Wartebereiche',
                                     'Stühle in Praxen und Empfängen, auf denen Besucher nacheinander sitzen. Der Turnus richtet sich nach '
                                     'der Zahl der Patienten oder Gäste.'),
                                    ('Praxen',
                                     'Wartezimmer- und Besucherstühle in Ehrenfeld, Nippes oder Lindenthal. Behandlungsmöbel reinigen wir '
                                     'nur nach Absprache. Eine Desinfektion nach den Hygienevorgaben der Praxis gehört nicht dazu.'),
                                    ('Gastronomie',
                                     'Bänke und gepolsterte Stühle in Gaststätten rund um die Veedel-Einkaufsstraßen, in denen Getränke '
                                     'und Essen Spuren hinterlassen.'),
                                    ('Büros',
                                     'Bürostühle und Besprechungsmöbel in den dichten Bürolagen, von der Innenstadt bis Deutz und '
                                     'Braunsfeld.')]},
           'beispiel_titel': 'Beispiel einer Kölner Bürogemeinschaft',
           'beispiel': {'buero': 20,
                        'warte': 0,
                        'sofas': 2,
                        'baenke': 0,
                        'text': 'Angenommen, eine Büroetage hat zwanzig Bürostühle und zwei Sofas im Empfang. Wir rechnen mit etwa {std} '
                                'Stunden Arbeitszeit. Danach trocknen die Polster zwei bis vier Stunden, am nächsten Morgen ist alles '
                                'wieder nutzbar.'},
           'fragen_titel': 'Fragen zur Polsterreinigung in Köln',
           'fragen': [('Können Sie Bürostühle auf einer ganzen Etage an einem Abend reinigen?',
                       'Ja, bei zwanzig Stühlen planen wir rund vier Stunden ein. Größere Mengen teilen wir auf mehrere Termine auf.'),
                      ('Reinigen Sie in Köln auch Gaststätten vor der Öffnung?',
                       'Ja, Bänke und Polsterstühle lassen sich vor dem Öffnen reinigen. Nach zwei bis vier Stunden Trocknung sind sie '
                       'wieder nutzbar.'),
                      ('Wie schnell sind Sie rechts des Rheins vor Ort?',
                       'In wenigen Minuten, denn unser Büro liegt in Rath/Heumar im Stadtbezirk Kalk. Die Anfahrt planen wir beim Termin '
                       'gleich mit.'),
                      ('Welche Materialien reinigen Sie?',
                       'Stoff, Mikrofaser und Leder. Das Material prüfen wir vorab, damit Reiniger und Verfahren passen.'),
                      ('Lässt sich die Polsterreinigung mit der Unterhaltsreinigung verbinden?',
                       'Ja, wir nehmen sie als Zusatzleistung in den laufenden Vertrag auf. Den Termin stimmen wir mit dem Reinigungsplan '
                       'ab.')],
           'stadtteile': ['Innenstadt',
                          'Deutz',
                          'Ehrenfeld',
                          'Nippes',
                          'Lindenthal',
                          'Kalk',
                          'Mülheim',
                          'Braunsfeld',
                          'Porz',
                          'Rodenkirchen'],
           'kontakt_titel': 'Polsterreinigung in Köln anfragen'},
 'leverkusen': {'titel': 'Polsterreinigung Leverkusen: Büros und Wartezimmer',
                'meta': 'Polsterreinigung in Leverkusen für Büros, Praxen und Wartebereiche: Stühle, Sofas und Bänke vor Ort gereinigt. '
                        'Stückliste ausfüllen und Zeit schätzen.',
                'h1': 'Polsterreinigung in Leverkusen<span>für Bürostühle in Wiesdorf, Wartezimmer in Schlebusch und Sitzbänke in '
                      'Opladen.</span>',
                'einstieg': 'In Leverkusen reinigen wir Polstermöbel direkt im Raum, ohne Abholung. Von Köln aus fahren wir nach Norden '
                            'über die A3. Ob Büro in Wiesdorf, Praxis in Schlebusch oder Laden in Opladen, mit der Stückliste unten sehen '
                            'Sie sofort, wie viel Zeit Ihre Möbel brauchen.',
                'lokal_titel': 'Sitzmöbel zwischen Chempark und Innenstadt',
                'lokal': ['Wiesdorf und Opladen haben Bürogebäude und Verwaltungen, und rund um den Chempark arbeiten Dienstleister für '
                          'die Industrie. Bürostühle stehen dort in größerer Zahl und werden über Jahre täglich genutzt.',
                          'In der Wiesdorfer Fußgängerzone und in der Opladener Innenstadt kommen Ladenlokale hinzu, in denen Kunden auf '
                          'Sitzbänken oder Stühlen Platz nehmen. Dort sieht man Polster aus nächster Nähe.',
                          'Von Rath/Heumar aus erreichen wir Schlebusch und Steinbüchel über die A3, Wiesdorf und Opladen über A3 und A1. '
                          'Mehrere Kleinobjekte im selben Stadtteil legen wir auf einen Tag.',
                          'Auch neue Polster nehmen schon nach kurzer Zeit Flecken an. Eine frühe Reinigung verhindert, dass sie sich '
                          'festsetzen.'],
                'ortsmodul': {'titel': 'Wo in Leverkusen Polster gereinigt werden',
                              'raeume': [('Wartebereiche',
                                          'Praxen und Kanzleien in Schlebusch, Manfort und Opladen mit Stuhlreihen, auf denen täglich '
                                          'viele Gäste sitzen.'),
                                         ('Praxen',
                                          'Wartezimmer- und Besucherstühle in Schlebusch, Manfort oder Opladen. Behandlungsmöbel nur nach '
                                          'Absprache. Eine Desinfektion nach Hygienevorgaben der Praxis ist nicht Teil der Reinigung.'),
                                         ('Gastronomie',
                                          'Cafés und Gaststätten an den Fußgängerzonen in Wiesdorf und Opladen mit Bänken und '
                                          'Polsterstühlen.'),
                                         ('Büros',
                                          'Verwaltung und Industriedienstleister im Umfeld des Chempark, mit Bürostühlen und '
                                          'Besprechungsmöbeln.')]},
                'beispiel_titel': 'Beispiel eines Büros in Wiesdorf',
                'beispiel': {'buero': 12,
                             'warte': 0,
                             'sofas': 2,
                             'baenke': 0,
                             'text': 'Ein Büro in Wiesdorf hat zwölf Bürostühle und zwei Sofas im Empfang. Das ergibt etwa {std} Stunden '
                                     'Arbeitszeit. Die Trocknung dauert zwei bis vier Stunden, danach ist alles wieder nutzbar.'},
                'fragen_titel': 'Fragen zur Polsterreinigung in Leverkusen',
                'fragen': [('Kommen Sie auch nach Opladen und Hitdorf?',
                            'Ja, in alle Leverkusener Stadtteile. Von Köln aus fahren wir über A3 und A1.'),
                           ('Reinigen Sie Bürostühle auch im Umfeld des Chempark?',
                            'Wir reinigen in ganz Leverkusen. Wie wir zu Ihrem Objekt kommen, klären wir bei der Terminvergabe.'),
                           ('Wie lange dauert ein einzelner Bürostuhl?',
                            'Etwa 12 Minuten je Stuhl, dazu kommt die Trockenzeit. Bei vielen Stühlen am selben Ort rechnet sich das gut.'),
                           ('Können Sie Wartezimmerstühle aus Kunstleder reinigen?',
                            'Ja, mit einem Reiniger, der zum Material passt. Wir testen ihn vorab an einer verdeckten Stelle.'),
                           ('Muss ich die Möbel vorher bereitstellen?',
                            'Wir arbeiten vor Ort im Raum. Es hilft, wenn Sie Taschen und Kleinteile vorher von den Sitzflächen nehmen.')],
                'stadtteile': ['Wiesdorf',
                               'Opladen',
                               'Schlebusch',
                               'Manfort',
                               'Rheindorf',
                               'Hitdorf',
                               'Küppersteg',
                               'Bürrig',
                               'Steinbüchel'],
                'kontakt_titel': 'Polsterreinigung in Leverkusen anfragen'},
 'bergisch-gladbach': {'titel': 'Polsterreinigung Bergisch Gladbach: Praxen, Büros',
                       'meta': 'Polsterreinigung in Bergisch Gladbach für Praxen, Kanzleien und Gaststätten: Stühle, Sofas und Bänke vor '
                               'Ort gereinigt. Stückliste und Zeitschätzung.',
                       'h1': 'Polsterreinigung in Bergisch Gladbach<span>für Wartezimmer in Bensberg, Kanzleien in der Stadtmitte und '
                             'Cafés in der Fußgängerzone.</span>',
                       'einstieg': 'Unser Büro am Rand des Königsforsts liegt direkt neben der Stadtgrenze. Wir reinigen Polstermöbel vor '
                                   'Ort, ohne Abholung. Ob Wartezimmer in Bensberg oder Kanzlei in der Stadtmitte, die Stückliste unten '
                                   'zeigt Ihnen schnell, wie lange wir für Ihre Stücke brauchen.',
                       'lokal_titel': 'Polster in kleinen Büros und Praxen',
                       'lokal': ['Kleine Kanzleien und Praxen in Stadtmitte und Bensberg haben selten große Etagen. Meist stehen in '
                                 'mehreren Räumen eines umgebauten Wohnhauses wenige Stühle und eine Sitzgruppe.',
                                 'Die Fußgängerzone und das Zentrum von Bensberg leben von inhabergeführten Geschäften. Wer dort Kunden '
                                 'berät oder bewirtet, merkt an den Sitzmöbeln schnell, wie viel Betrieb im Haus ist.',
                                 'Refrath und Bensberg sind von unserem Büro nur wenige Minuten entfernt, die Stadtmitte und Paffrath '
                                 'erreichen wir über die A4. Für kleine Stückzahlen lohnt sich ein Termin deshalb schon.',
                                 'Auf dem früheren Zanders-Gelände entsteht in den nächsten Jahren ein neues Stadtquartier, und viele '
                                 'ältere Häuser werden saniert. Nach einem Umbau stehen Polster oft im Staub der Baustelle. Eine Reinigung '
                                 'vor dem Wiedereinzug lohnt sich dann besonders.'],
                       'ortsmodul': {'titel': 'Wo in Bergisch Gladbach Polster gereinigt werden',
                                     'raeume': [('Wartebereiche',
                                                 'Praxen in Bensberg und der Stadtmitte, in denen eine Stuhlreihe im Flur steht und ein '
                                                 'einzelnes Sofa im Empfang.'),
                                                ('Praxen',
                                                 'Stühle im Wartezimmer und im Flur. Behandlungsmöbel reinigen wir nur nach Absprache, '
                                                 'eine Desinfektion nach den Hygienevorgaben der Praxis gehört nicht dazu.'),
                                                ('Gastronomie',
                                                 'Gaststätten und Cafés im Zentrum von Bensberg und in der Stadtmitte, wo Bänke und '
                                                 'gepolsterte Stühle viel genutzt werden.'),
                                                ('Büros',
                                                 'Kanzleien in umgebauten Wohnhäusern mit mehreren Etagen und Besprechungsmöbeln in jedem '
                                                 'Stockwerk.')]},
                       'beispiel_titel': 'Beispiel einer Praxis in Bensberg',
                       'beispiel': {'buero': 0,
                                    'warte': 16,
                                    'sofas': 0,
                                    'baenke': 2,
                                    'text': 'Eine Praxis hat sechzehn Wartezimmerstühle und zwei Sitzbänke im Flur. Wir rechnen mit etwa '
                                            '{std} Stunden Arbeitszeit. Am nächsten Morgen ist alles trocken und wieder nutzbar.'},
                       'fragen_titel': 'Fragen zur Polsterreinigung in Bergisch Gladbach',
                       'fragen': [('Lohnt sich die Reinigung für wenige Stühle?',
                                   'Ja, auch kleine Stückzahlen reinigen wir vor Ort. Bei mehreren Möbeln an einem Ort wird es pro Stück '
                                   'günstiger.'),
                                  ('Wie weit ist es von Ihrem Büro nach Refrath?',
                                   'Refrath und Bensberg erreichen wir in wenigen Minuten. Für Stadtmitte und Paffrath fahren wir über die '
                                   'A4.'),
                                  ('Reinigen Sie in Wartezimmern außerhalb der Sprechzeiten?',
                                   'Ja, am liebsten vor oder nach den Sprechzeiten. Die Polster sind nach zwei bis vier Stunden trocken.'),
                                  ('Können Sie Leder reinigen?',
                                   'Ja, mit speziellen Lederreinigern und anschließender Pflege. Ob das für Ihr Möbel passt, prüfen wir am '
                                   'Material.'),
                                  ('Reinigen Sie auch Sitzbänke in Gaststätten?',
                                   'Ja, Bänke und Eckbänke gehören zu den Möbeln, die wir vor Ort reinigen. Wir planen sie vor der Öffnung '
                                   'ein.')],
                       'stadtteile': ['Stadtmitte',
                                      'Bensberg',
                                      'Refrath',
                                      'Paffrath',
                                      'Schildgen',
                                      'Hand',
                                      'Herkenrath',
                                      'Moitzfeld',
                                      'Frankenforst'],
                       'kontakt_titel': 'Polsterreinigung in Bergisch Gladbach anfragen'},
 'frechen': {'titel': 'Polsterreinigung Frechen: Bürostühle und Sitzecken',
             'meta': 'Polsterreinigung in Frechen für Büros, Läden und Praxen: Bürostühle, Sofas und Sitzbänke vor Ort gereinigt. '
                     'Stückliste ausfüllen und Zeit schätzen.',
             'h1': 'Polsterreinigung in Frechen<span>für Bürostühle in den Gewerbegebieten und Sitzmöbel an der Hauptstraße.</span>',
             'einstieg': 'Von Köln-Lindenthal ist es über die A4 nicht weit nach Frechen. Wir reinigen Polstermöbel vor Ort, ohne '
                         'Abholung. Tragen Sie unten ein, wie viele Stühle und Sofas Sie in Frechen haben, und lesen Sie die Arbeitszeit '
                         'direkt ab.',
             'lokal_titel': 'Polster in Büros und Läden am Kölner Rand',
             'lokal': ['Aus dem früheren Industriestandort ist ein Dienstleistungsort geworden. In den Gewerbegebieten am Kölner Rand '
                       'haben Firmen ihre Büros und Verwaltungen, mit Bürostühlen und Besprechungsmöbeln in größerer Zahl.',
                       'Am Rand des Rheinischen Braunkohlereviers gelangt Staub auch auf Sitzmöbel, besonders nahe dem Eingang, und der '
                       'Staubsauger holt ihn nicht aus dem Gewebe.',
                       'An der Hauptstraße in Frechen-Mitte liegen viele inhabergeführte Läden. Wer dort eine Sitzecke für Kunden bietet, '
                       'sollte die Polster im Blick haben. Gerade Beratungsmöbel brauchen ab und zu eine Auffrischung.',
                       'Frechen grenzt an Köln-Lindenthal. Auch kleine Termine passen deshalb gut in unsere Touren. Über die A4 sind wir '
                       'von Rath/Heumar aus in wenigen Minuten dort, auch für zwei oder drei Stühle.'],
             'ortsmodul': {'titel': 'Wo in Frechen Polster gereinigt werden',
                           'raeume': [('Wartebereiche',
                                       'Praxen und Dienstleister in Frechen-Mitte und Königsdorf, mit Stuhlreihen und kleinen Sofas im '
                                       'Empfang.'),
                                      ('Praxen',
                                       'Wartezimmer- und Besucherstühle in Frechen-Mitte oder Königsdorf. Behandlungsmöbel nur nach '
                                       'Absprache, eine Desinfektion nach Hygienevorgaben gehört nicht zur Leistung.'),
                                      ('Gastronomie',
                                       'Cafés und Gaststätten an der Hauptstraße, mit Polsterbänken, die nach der Schließzeit gereinigt '
                                       'werden können.'),
                                      ('Büros',
                                       'Verwaltungen am Kölner Rand mit Bürostühlen, deren Bezüge nach Jahren der Nutzung Flecken und '
                                       'Glanzstellen zeigen.')]},
             'beispiel_titel': 'Beispiel eines Büros in Frechen',
             'beispiel': {'buero': 8,
                          'warte': 0,
                          'sofas': 2,
                          'baenke': 0,
                          'text': 'Ein Büro hat acht Bürostühle und zwei Sofas in der Sitzecke. Wir rechnen mit etwa {std} Stunden '
                                  'Arbeitszeit, gerechnet mit 12 Minuten je Stuhl und 45 Minuten je Sofa.'},
             'fragen_titel': 'Fragen zur Polsterreinigung in Frechen',
             'fragen': [('Kommen Sie nach Königsdorf und Bachem?', 'Ja, in alle Frechener Ortsteile. Wir fahren über die A4 von Köln aus.'),
                        ('Hilft die Reinigung gegen Staub aus dem Revier?',
                         'Sie holt den Schmutz aus den Fasern, den der Staubsauger nicht erreicht. Gegen neuen Staub hilft regelmäßiges '
                         'Absaugen.'),
                        ('Wann sollte ich Bürostühle reinigen lassen?',
                         'Wenn die Sitzflächen Flecken, Glanzstellen oder einen Geruch zeigen. Wie oft das nötig ist, richtet sich nach '
                         'Nutzung und Material.'),
                        ('Riecht es nach der Reinigung nach Chemie?',
                         'Kaum, denn wir arbeiten mit milden Mitteln und saugen die Feuchtigkeit wieder ab.'),
                        ('Können Sie die Sitzecke eines Ladens reinigen?',
                         'Ja, am besten vor Ladenöffnung oder nach Feierabend. Die Möbel sind nach zwei bis vier Stunden wieder nutzbar.')],
             'stadtteile': ['Frechen-Mitte', 'Königsdorf', 'Bachem', 'Buschbell', 'Habbelrath', 'Grefrath', 'Hücheln', 'Benzelrath'],
             'kontakt_titel': 'Polsterreinigung in Frechen anfragen'},
 'huerth': {'titel': 'Polsterreinigung Hürth: Büros und Sitzmöbel',
            'meta': 'Polsterreinigung in Hürth für Büros, Medienstandorte und Gastronomie: Stühle, Sofas und Bänke vor Ort gereinigt. '
                    'Stückliste ausfüllen und Zeit schätzen.',
            'h1': 'Polsterreinigung in Hürth<span>für Bürostühle am Hürth Park, Sofas an Medienstandorten und Bänke in Gaststätten.</span>',
            'einstieg': 'Über Kölner Ring und A4 sind wir in Hürth schnell vor Ort. Wir reinigen Polstermöbel vor Ort, ohne Abholung. Ob '
                        'Empfang in Kalscheuren oder Büro in Hermülheim, die Stückliste unten rechnet Ihnen die Arbeitszeit für Ihre Möbel '
                        'aus.',
            'lokal_titel': 'Sitzmöbel an Medienstandorten und im Büro',
            'lokal': ['Rund um den Hürth Park sitzen Dienstleister und Verwaltungen, und in Kalscheuren entstehen Fernsehproduktionen. '
                      'Sofas im Empfang und Sitzgruppen für Gäste gehören dort zum ersten Eindruck.',
                      'Der Hürth Park ist eines der großen Einkaufszentren der Region, dazu kommen kleinere Läden in Hermülheim und '
                      'Efferen. Wo Kunden verweilen, wird auch gesessen, und Polster sammeln Gebrauchsspuren schneller als Böden.',
                      'Efferen und Kalscheuren liegen direkt an der Stadtgrenze zu Köln, die übrigen Ortsteile sind über Ring und A4 '
                      'schnell zu erreichen. Das macht auch kleine Aufträge möglich.',
                      'Die Nähe zu Köln sorgt dafür, dass in Hürth laufend neue Wohnungen und Gewerbeflächen entstehen. Wer neue Räume mit '
                      'Sofas und Stühlen bezieht, kann vor der Eröffnung eine Reinigung einplanen, damit alles zum Start gepflegt '
                      'aussieht.'],
            'ortsmodul': {'titel': 'Wo in Hürth Polster gereinigt werden',
                          'raeume': [('Wartebereiche',
                                      'Empfangsbereiche an Standorten wie Kalscheuren, in denen Gäste auf Sofas und Stühlen warten.'),
                                     ('Praxen',
                                      'Wartezimmer- und Besucherstühle in Hermülheim, Efferen und Fischenich. Behandlungsmöbel reinigen '
                                      'wir nur nach Absprache, eine Desinfektion der Praxis gehört nicht dazu.'),
                                     ('Gastronomie',
                                      'Cafés und Gaststätten rund um die Einkaufsstandorte, mit Bänken und Polsterstühlen im Gastraum.'),
                                     ('Büros',
                                      'Dienstleister und Verwaltungen im Umfeld des Hürth Park mit Bürostühlen und Besprechungsmöbeln.')]},
            'beispiel_titel': 'Beispiel eines Medienbüros in Hürth',
            'beispiel': {'buero': 18,
                         'warte': 6,
                         'sofas': 4,
                         'baenke': 0,
                         'text': 'Ein Büro hat achtzehn Bürostühle, sechs Besprechungsstühle und vier Sofas im Empfang. Das sind etwa '
                                 '{std} Stunden Arbeitszeit, die wir auf zwei Termine verteilen können. Die Trocknung dauert jeweils zwei '
                                 'bis vier Stunden.'},
            'fragen_titel': 'Fragen zur Polsterreinigung in Hürth',
            'fragen': [('Reinigen Sie Sofas an Standorten, die tagsüber genutzt werden?',
                        'Ja, dann außerhalb der Nutzungszeit oder abschnittsweise. Beim Termin besprechen wir, wann Möbel frei sind.'),
                       ('Wie lange dauert die Reinigung von vier Sofas?',
                        'Wir rechnen mit etwa 45 Minuten je Sofa, also drei Stunden. Die Trocknung kommt danach dazu.'),
                       ('Kommen Sie nach Kalscheuren und Efferen?',
                        'Ja, beide Stadtteile liegen direkt an der Kölner Grenze. Über Kölner Ring und A4 sind wir schnell dort.'),
                       ('Kann ich Stühle teilweise reinigen lassen?',
                        'Ja, Sie wählen aus, welche Stühle Sie reinigen lassen. Auf der Stückliste sehen Sie, wie sich die Zeit mit jedem '
                        'Stück ändert.'),
                       ('Ist Mikrofaser empfindlich?',
                        'Mikrofaser verträgt milde Mittel gut. Wir saugen die Feuchtigkeit wieder ab, damit der Stoff schnell trocknet.')],
            'stadtteile': ['Hermülheim',
                           'Efferen',
                           'Fischenich',
                           'Gleuel',
                           'Kendenich',
                           'Alt-Hürth',
                           'Kalscheuren',
                           'Stotzheim',
                           'Sielsdorf'],
            'kontakt_titel': 'Polsterreinigung in Hürth anfragen'},
 'pulheim': {'titel': 'Polsterreinigung Pulheim: Praxen und Läden',
             'meta': 'Polsterreinigung in Pulheim für Praxen, Büros und Läden in den Ortsteilen: Stühle, Sofas und Bänke vor Ort '
                     'gereinigt. Stückliste und Zeitschätzung.',
             'h1': 'Polsterreinigung in Pulheim<span>für Wartezimmer und Büros in den Ortsteilen und Sitzbereiche in kleinen '
                   'Geschäften.</span>',
             'einstieg': 'Aus Köln kommen wir über A57 und A1 nach Pulheim. Wir reinigen Stühle, Sofas und Bänke vor Ort, ohne Abholung. '
                         'Auch für wenige Stücke in Brauweiler, Stommeln oder Pulheim-Mitte zeigt die Stückliste unten, wie viel Zeit wir '
                         'einplanen.',
             'lokal_titel': 'Polster in vielen kleinen Objekten',
             'lokal': ['Büros, Praxen und Kanzleien liegen in Pulheim über die Ortsteile verteilt, das Gewerbe am Rand von Pulheim-Mitte '
                       'und Brauweiler. Entsprechend wenige Sitzmöbel hat jedes Objekt.',
                       'Die Venloer Straße in Pulheim-Mitte und der Ortskern von Brauweiler haben viele kleine Geschäfte. Dort steht oft '
                       'eine Sitzecke oder ein Sofa für Kunden, das in einem Termin gemeinsam mit anderen Objekten im Ortsteil gereinigt '
                       'werden kann.',
                       'Für Einsätze in Brauweiler und Stommeln planen wir die Route über den Kölner Norden. Wer mehrere Stücke hat, '
                       'bekommt sie in einem Einsatz gereinigt.',
                       'Im Winter tragen Besucher mehr Schmutz und Nässe herein. Danach ist ein guter Zeitpunkt für die Sitzmöbel am '
                       'Eingang.'],
             'ortsmodul': {'titel': 'Wo in Pulheim Polster gereinigt werden',
                           'raeume': [('Wartebereiche',
                                       'Praxen und Kanzleien in Pulheim-Mitte, Brauweiler und Sinnersdorf, mit Stuhlreihen im Flur.'),
                                      ('Praxen',
                                       'Stühle im Wartezimmer in Pulheim-Mitte oder Brauweiler. Behandlungsmöbel nur nach Absprache. Die '
                                       'Desinfektion nach den Hygienevorgaben der Praxis ist nicht Teil unserer Arbeit.'),
                                      ('Gastronomie',
                                       'Gaststätten und Cafés in den Ortskernen, mit Bänken und Polsterstühlen im Gastraum.'),
                                      ('Büros',
                                       'Handwerks- und Händlerbüros in den Gewerbegebieten, mit Bürostühlen und einer Sitzecke für '
                                       'Besucher.')]},
             'beispiel_titel': 'Beispiel einer Praxis in Pulheim',
             'beispiel': {'buero': 0,
                          'warte': 10,
                          'sofas': 2,
                          'baenke': 0,
                          'text': 'Eine Praxis hat zehn Wartezimmerstühle und zwei Sofas. Wir rechnen mit etwa {std} Stunden Arbeitszeit. '
                                  'Reinigen wir vor den Sprechzeiten, ist die Praxis bis zum Nachmittag wieder voll nutzbar.'},
             'fragen_titel': 'Fragen zur Polsterreinigung in Pulheim',
             'fragen': [('Kommen Sie auch für zwei oder drei Stühle?',
                         'Ja, die Stückzahl darf klein sein. Wir verbinden kleine Aufträge im selben Ortsteil auf einen Tag.'),
                        ('Wie kommen Sie nach Brauweiler und Stommeln?',
                         'Über den Kölner Norden und die A57. Die Route planen wir bei der Terminvergabe.'),
                        ('Wann ist der Wartebereich wieder nutzbar?',
                         'Nach zwei bis vier Stunden Trocknung. Planen Sie die Reinigung deshalb vor einem freien Tag oder am Nachmittag.'),
                        ('Entfernen Sie auch Gerüche aus Polstern?',
                         'Oft ja, weil die Reinigung bis in die Fasern wirkt. Tief sitzende Gerüche, etwa von Rauch, lassen sich nicht in '
                         'jedem Fall vollständig entfernen.'),
                        ('Muss ich vorher etwas vorbereiten?',
                         'Bitte nehmen Sie Decken, Kissen und Taschen von den Möbeln. Mehr braucht es nicht.')],
             'stadtteile': ['Pulheim-Mitte',
                            'Brauweiler',
                            'Stommeln',
                            'Sinnersdorf',
                            'Dansweiler',
                            'Geyen',
                            'Sinthern',
                            'Manstedten',
                            'Ingendorf'],
             'kontakt_titel': 'Polsterreinigung in Pulheim anfragen'},
 'bruehl': {'titel': 'Polsterreinigung Brühl: Cafés, Praxen, Büros',
            'meta': 'Polsterreinigung in Brühl für Gastronomie, Praxen und Kanzleien rund um Markt und Schloss: Stühle, Sofas und Bänke '
                    'vor Ort. Stückliste und Zeitschätzung.',
            'h1': 'Polsterreinigung in Brühl<span>für Polsterbänke an der Uhlstraße, Wartezimmer in Pingsdorf und Bürostühle im '
                  'Rathausumfeld.</span>',
            'einstieg': 'Nach Brühl fahren wir über die A4 und die A553 oder über die Bonner Straße. Wir reinigen Polstermöbel vor Ort, '
                        'ohne Abholung. Ob Café an der Uhlstraße oder Kanzlei in Pingsdorf, die Stückliste unten zeigt, wie viel Zeit Ihre '
                        'Polster brauchen.',
            'lokal_titel': 'Sitzmöbel für Gäste zwischen Markt und Schloss',
            'lokal': ['Zwischen Uhlstraße und Markt kommen viele Besucher vorbei, darunter Touristen auf dem Weg zum Schloss. Wer dort '
                      'Gäste bewirtet oder berät, sieht an den Polstern, wie viel Betrieb im Haus ist.',
                      'Kanzleien, Praxen und Verwaltungen, darunter Bildungseinrichtungen des Bundes, prägen das Umfeld des Rathauses. Wo '
                      'Seminare und Besprechungen stattfinden, kommen schnell viele Stühle zusammen.',
                      'Aus Köln sind wir über die A4 und die A553 oder über die Bonner Straße schnell in Brühl. Mehrere Stücke in einem '
                      'Haus reinigen wir in einem Einsatz, auch in Pingsdorf, Badorf und Vochem.',
                      'Viele Grundstücke in Brühl grenzen an Parks und Grünflächen. Im Herbst bringen Gäste Laub und Feuchtigkeit mit '
                      'hinein, und die setzen sich auch in Polstern nahe dem Eingang fest. Danach ist ein guter Zeitpunkt für eine '
                      'Reinigung.'],
            'ortsmodul': {'titel': 'Wo in Brühl Polster gereinigt werden',
                          'raeume': [('Wartebereiche',
                                      'Praxen und Kanzleien in Brühl-Mitte, Pingsdorf und Vochem, mit Stuhlreihen und Sofas im Empfang.'),
                                     ('Praxen',
                                      'Wartezimmer- und Besucherstühle in Pingsdorf und Badorf. Behandlungsmöbel reinigen wir nur nach '
                                      'Absprache, Desinfektion nach Hygienevorgaben gehört nicht dazu.'),
                                     ('Gastronomie',
                                      'Gäste, die zwischen Uhlstraße und Markt einkehren, sitzen auf Bänken und Polsterstühlen, die viel '
                                      'beansprucht werden.'),
                                     ('Büros',
                                      'Verwaltungen und Seminarhäuser mit vielen Stühlen, die wir gesammelt an einem Termin reinigen.')]},
            'beispiel_titel': 'Beispiel eines Cafés in Brühl',
            'beispiel': {'buero': 0,
                         'warte': 20,
                         'sofas': 0,
                         'baenke': 2,
                         'beispiel_namen': {'warte': 'gepolsterte Stühle', 'baenke': 'Polsterbänke'},
                         'text': 'Ein Café im Zentrum hat zwanzig gepolsterte Stühle und zwei Polsterbänke. Das ergibt etwa {std} Stunden '
                                 'Arbeitszeit. Reinigen wir vor der Öffnung oder nach Feierabend, sind die Polster am nächsten Tag wieder '
                                 'nutzbar.'},
            'fragen_titel': 'Fragen zur Polsterreinigung in Brühl',
            'fragen': [('Können Sie vor Öffnung eines Cafés an der Uhlstraße reinigen?',
                        'Ja, dann planen wir früh oder nach Feierabend. Nach zwei bis vier Stunden sind die Polster wieder trocken.'),
                       ('Reinigen Sie Seminar- und Konferenzstühle?',
                        'Ja. Wir reinigen Stühle in Reihen gesammelt, mit etwa 12 Minuten je Stück.'),
                       ('Kommen Sie nach Pingsdorf und Badorf?',
                        'Ja, in alle Brühler Ortsteile. Von Köln aus fahren wir über die A4 und die A553.'),
                       ('Bleiben nach einem Kaffeefleck Ränder?',
                        'Bei frischen Flecken meist nicht, bei älteren kann ein hellerer Rand bleiben. Das sagen wir vorher ehrlich.'),
                       ('Wie werden Polsterbänke gereinigt?', 'Mit demselben Verfahren wie Stühle. Wir rechnen etwa 45 Minuten je Bank.')],
            'stadtteile': ['Brühl-Mitte', 'Badorf', 'Pingsdorf', 'Vochem', 'Kierberg', 'Heide', 'Schwadorf', 'Brühl-Ost', 'Brühl-West'],
            'kontakt_titel': 'Polsterreinigung in Brühl anfragen'},
 'wesseling': {'titel': 'Polsterreinigung Wesseling: Büros und Praxen',
               'meta': 'Polsterreinigung in Wesseling für Büros, Praxen und Wartebereiche: Stühle, Sofas und Bänke vor Ort gereinigt. '
                       'Stückliste ausfüllen und Zeit schätzen.',
               'h1': 'Polsterreinigung in Wesseling<span>für Bürostühle im Umfeld der Industrie und Wartezimmer im Zentrum.</span>',
               'einstieg': 'Über die A555 erreichen wir Wesseling am Rhein schnell. Wir reinigen Polstermöbel vor Ort, ohne Abholung. '
                           'Zählen Sie unten Ihre Stühle und Sofas in Wesseling zusammen, die Arbeitszeit sehen Sie sofort.',
               'lokal_titel': 'Polster in einer überschaubaren Stadt',
               'lokal': ['Verwaltung, Technik und Dienstleistung rund um die Chemie- und Energieunternehmen bestimmen die Arbeitswelt in '
                         'Wesseling. Dort stehen Bürostühle und Besprechungsmöbel, die täglich genutzt werden.',
                         'Dazu kommen Praxen und kleinere Büros im Zentrum. In Wartebereichen sitzen Menschen nacheinander auf denselben '
                         'Stühlen, und der Bezug nimmt es mit der Zeit sichtbar auf. Auch dort sollten Sitzmöbel nach Feierabend nicht '
                         'lange feucht bleiben.',
                         'Die Stadt ist klein genug, dass wir mehrere Objekte an einem Tag verbinden können. Wer in Wesseling-Mitte, '
                         'Keldenich oder Berzdorf einige Stücke hat, bekommt sie im gleichen Einsatz gereinigt. Die Stückliste oben hilft '
                         'Ihnen, die Zahlen vorab zu sammeln.',
                         'Wer mehrere Räume hat, kann die Stühle aus allen zusammenzählen. Wir planen daraus einen gemeinsamen Termin und '
                         'verbinden ihn mit anderen Objekten in der Stadt.'],
               'ortsmodul': {'titel': 'Wo in Wesseling Polster gereinigt werden',
                             'raeume': [('Wartebereiche', 'Praxen im Zentrum mit Stuhlreihen und Sofas im Empfang.'),
                                        ('Praxen',
                                         'Wartezimmer- und Besucherstühle in Praxen im Zentrum. Behandlungsmöbel nur nach Absprache. Eine '
                                         'Desinfektion nach den Hygienevorgaben der Praxis gehört nicht zur Leistung.'),
                                        ('Gastronomie', 'Gaststätten und Cafés in Wesseling-Mitte mit Bänken und Polsterstühlen.'),
                                        ('Büros',
                                         'Verwaltungen und Dienstleister im Umfeld der Industrie, mit Bürostühlen und Sitzgruppen.')]},
               'beispiel_titel': 'Beispiel eines Büros in Wesseling',
               'beispiel': {'buero': 6,
                            'warte': 6,
                            'sofas': 2,
                            'baenke': 0,
                            'text': 'Ein Büro hat sechs Bürostühle, sechs Besprechungsstühle und zwei Sofas. Das sind etwa {std} Stunden '
                                    'Arbeitszeit. Weil Wesseling klein ist, lässt sich der Termin gut mit einem weiteren am selben Tag '
                                    'verbinden.'},
               'fragen_titel': 'Fragen zur Polsterreinigung in Wesseling',
               'fragen': [('Wie kommen Sie nach Wesseling?',
                           'Von Köln aus über die A555. Mehrere Objekte in der Stadt verbinden wir auf einen Tag.'),
                          ('Reinigen Sie auch Bürostühle in größeren Verwaltungen?',
                           'Ja, wir reinigen die Stühle gesammelt an einem Termin. Bei großer Zahl teilen wir die Arbeit auf mehrere Tage '
                           'auf.'),
                          ('Wie lange sind die Polster feucht?',
                           'Meist zwei bis vier Stunden, je nach Raumklima. Lüften beschleunigt die Trocknung.'),
                          ('Können Sie Wartezimmerstühle in Praxen reinigen?',
                           'Ja, am besten vor oder nach den Sprechzeiten. Die Stühle sind danach wieder nutzbar.'),
                          ('Was brauche ich für ein Angebot?',
                           'Die ungefähre Stückzahl, das Material und ein paar Fotos. Die Stückliste oben hilft Ihnen, die Zahlen zu '
                           'sammeln.')],
               'stadtteile': ['Wesseling-Mitte', 'Berzdorf', 'Keldenich', 'Urfeld'],
               'kontakt_titel': 'Polsterreinigung in Wesseling anfragen'},
 'bergheim': {'titel': 'Polsterreinigung Bergheim: Wartebereiche und Büros',
              'meta': 'Polsterreinigung in Bergheim für Verwaltungen, Praxen und Büros: Stühle, Sofas und Bänke vor Ort gereinigt. '
                      'Stückliste ausfüllen und Zeit schätzen.',
              'h1': 'Polsterreinigung in Bergheim<span>für Wartebereiche in der Kreisstadt, Bürostühle in Quadrath-Ichendorf und Sitzecken '
                    'im Zentrum.</span>',
              'einstieg': 'Aus Köln erreichen wir Bergheim über A61 und A4. Wir reinigen Polstermöbel vor Ort, ohne Abholung. Ob '
                          'Wartebereich im Zentrum oder Büro in Quadrath-Ichendorf, die Stückliste unten rechnet die Arbeitszeit für Ihre '
                          'Möbel aus.',
              'lokal_titel': 'Sitzmöbel in der Kreisstadt',
              'lokal': ['Kreisstadt heißt viel Verwaltung. In Bergheim kommen Praxen, Kanzleien und Büros im Zentrum und in '
                        'Quadrath-Ichendorf hinzu, und in Wartebereichen sitzen Menschen nacheinander oft lange.',
                        'Die Hauptstraße in Bergheim-Mitte und die Einkaufsstraßen in Quadrath-Ichendorf leben von gepflegten '
                        'Ladenlokalen. Eine Sitzecke für Kunden gehört dazu und sollte sauber wirken. Gerade im Ladenlokal sieht der Kunde '
                        'zuerst, wie gepflegt die Sitzmöbel sind.',
                        'Bei regelmäßigen Einsätzen vereinbaren wir feste Wochentage. So wissen Sie, wann die Polster nass sind, und '
                        'können Möbel bis zum nächsten Morgen freihalten. Auch das lässt sich über die Stückliste oben vorab abschätzen.',
                        'Der Strukturwandel bringt neue Gewerbe- und Wohnprojekte nach Bergheim. Neue Büros und Empfänge erhalten oft neue '
                        'Möbel. Wie oft gereinigt werden sollte, richtet sich nach Nutzung und Material.'],
              'ortsmodul': {'titel': 'Wo in Bergheim Polster gereinigt werden',
                            'raeume': [('Wartebereiche', 'Verwaltungsstandorte und Praxen, in denen Besucher längere Zeit sitzen.'),
                                       ('Praxen',
                                        'Wartezimmer- und Besucherstühle in Praxen der Kreisstadt. Behandlungsmöbel reinigen wir nur nach '
                                        'Absprache, die Desinfektion nach Hygienevorgaben ist nicht enthalten.'),
                                       ('Gastronomie',
                                        'Gaststätten und Cafés im Zentrum und in Quadrath-Ichendorf, mit Bänken und gepolsterten Stühlen.'),
                                       ('Büros',
                                        'Büros im Zentrum mit Bürostühlen und Besprechungsmöbeln, die über viele Jahre genutzt werden.')]},
              'beispiel_titel': 'Beispiel eines Wartebereichs in Bergheim',
              'beispiel': {'buero': 14,
                           'warte': 8,
                           'sofas': 0,
                           'baenke': 0,
                           'text': 'Eine Verwaltung hat vierzehn Bürostühle und acht Stühle im Wartebereich. Wir rechnen mit etwa {std} '
                                   'Stunden Arbeitszeit. Die Trocknung dauert danach zwei bis vier Stunden.'},
              'fragen_titel': 'Fragen zur Polsterreinigung in Bergheim',
              'fragen': [('Gibt es feste Termine in Bergheim?',
                          'Bei wiederkehrenden Aufträgen vereinbaren wir feste Wochentage. Einmalige Aufträge planen wir nach Ihrem '
                          'Wunschtermin.'),
                         ('Ist Bergheim für Sie gut erreichbar?',
                          'Ja, die A61 und die A4 bringen uns von Köln aus schnell dorthin. Die Anfahrt planen wir beim Terminieren mit '
                          'ein.'),
                         ('Können Sie Stühle in Ämtern außerhalb der Öffnungszeiten reinigen?',
                          'Ja, wir reinigen nach Absprache vor oder nach den Öffnungszeiten, damit die Möbel bis zum nächsten Tag trocken '
                          'sind.'),
                         ('Kann ich Stühle von verschiedenen Räumen zusammen reinigen lassen?',
                          'Ja, dafür ist die Stückliste gedacht. Sie addieren die Stühle aller Räume, wir planen einen gemeinsamen '
                          'Termin.'),
                         ('Welche Reiniger setzen Sie ein?',
                          'Milde Mittel, die zum Material passen. Bei Leder kommen spezielle Lederreiniger mit Pflege zum Einsatz.')],
              'stadtteile': ['Bergheim-Mitte',
                             'Quadrath-Ichendorf',
                             'Kenten',
                             'Zieverich',
                             'Niederaußem',
                             'Oberaußem',
                             'Glessen',
                             'Fliesteden',
                             'Paffendorf'],
              'kontakt_titel': 'Polsterreinigung in Bergheim anfragen'},
 'troisdorf': {'titel': 'Polsterreinigung Troisdorf: Büros und Sitzmöbel',
               'meta': 'Polsterreinigung in Troisdorf für Büros, Läden und Dienstleister: Bürostühle, Sofas und Bänke vor Ort gereinigt. '
                       'Stückliste ausfüllen und Zeit schätzen.',
               'h1': 'Polsterreinigung in Troisdorf<span>für Bürostühle in den Gewerbegebieten und Sitzmöbel in der Kölner Straße.</span>',
               'einstieg': 'Aus Köln kommen wir über die A3 und die A59 ohne Rheinbrücken nach Troisdorf. Wir reinigen Polstermöbel vor '
                           'Ort, ohne Abholung. Zählen Sie unten Ihre Stühle und Sofas in Troisdorf, die Arbeitszeit sehen Sie direkt, '
                           'auch bei größeren Mengen.',
               'lokal_titel': 'Sitzmöbel zwischen Industrie und Fußgängerzone',
               'lokal': ['Dienstleister sitzen in Troisdorf-Mitte und rund um Spich, auch wegen des nahen Flughafens Köln/Bonn. Bürostühle '
                         'stehen dort in größerer Zahl.',
                         'Troisdorf ist traditionell ein Industriestandort für Kunststoff und Chemie. Wer aus der Produktion ins Büro '
                         'geht, bringt anderen Schmutz an Kleidung und Händen mit. Der setzt sich in Sitzflächen und Armlehnen fest.',
                         'Die Kölner Straße ist die Fußgängerzone in Troisdorf-Mitte. Für viele Läden dort sind gepflegte Eingänge '
                         'wichtig, und Sitzbereiche für Kunden gehören dazu. Aus Köln kommen wir über die A3 und die A59.',
                         'Durch die gute Verkehrslage wird in Troisdorf viel gebaut, von Wohngebieten bis zu Hallen und Bürogebäuden. Wer '
                         'neue Räume bezieht, kann Polster vor dem Einzug reinigen lassen, falls sie auf der Baustelle gelagert wurden.'],
               'ortsmodul': {'titel': 'Wo in Troisdorf Polster gereinigt werden',
                             'raeume': [('Wartebereiche',
                                         'Praxen und Dienstleister in Troisdorf-Mitte, Sieglar und Spich mit Stuhlreihen und Sofas.'),
                                        ('Praxen',
                                         'Wartezimmer- und Besucherstühle in Troisdorf-Mitte und Sieglar. Behandlungsmöbel nur nach '
                                         'Absprache, eine Desinfektion nach Hygienevorgaben gehört nicht dazu.'),
                                        ('Gastronomie', 'Cafés und Gaststätten an der Kölner Straße mit gepolsterten Bänken und Stühlen.'),
                                        ('Büros',
                                         'Bürogebäude in den Gewerbegebieten und industrienahe Verwaltungen mit vielen Bürostühlen.')]},
               'beispiel_titel': 'Beispiel eines Bürogebäudes in Troisdorf',
               'beispiel': {'buero': 30,
                            'warte': 0,
                            'sofas': 4,
                            'baenke': 0,
                            'text': 'Ein Bürogebäude hat dreißig Bürostühle und vier Sofas. Das sind etwa {std} Stunden Arbeitszeit, die '
                                    'wir auf zwei Abende verteilen können. Danach trocknen die Polster jeweils zwei bis vier Stunden.'},
               'fragen_titel': 'Fragen zur Polsterreinigung in Troisdorf',
               'fragen': [('Können Sie auch dreißig Bürostühle in einem Gebäude reinigen?',
                           'Ja. Wir verteilen große Mengen auf mehrere Abschnitte, damit der Betrieb weiterläuft.'),
                          ('Kommen Sie nach Spich und Sieglar?',
                           'Ja, in alle Troisdorfer Stadtteile. Liegen mehrere Objekte im selben Gewerbegebiet, verbinden wir sie auf '
                           'einen Tag.'),
                          ('Wie fahren Sie nach Troisdorf?', 'Über die A3 und die A59, ohne Umweg über die Rheinbrücken.'),
                          ('Bekommen Sie Fett von Armlehnen heraus?',
                           'Oft ja, mit geeignetem Reiniger. Ältere Flecken brauchen manchmal mehrere Durchgänge, das sagen wir vorab.'),
                          ('Reinigen Sie Sitzmöbel in Läden der Kölner Straße vor Öffnung?',
                           'Ja, wir planen früh oder nach Feierabend. Die Möbel sind nach zwei bis vier Stunden wieder nutzbar.')],
               'stadtteile': ['Troisdorf-Mitte',
                              'Sieglar',
                              'Spich',
                              'Oberlar',
                              'Friedrich-Wilhelms-Hütte',
                              'Altenrath',
                              'Müllekoven',
                              'Eschmar',
                              'Kriegsdorf'],
               'kontakt_titel': 'Polsterreinigung in Troisdorf anfragen'},
 'wuppertal': {'titel': 'Polsterreinigung Wuppertal: Büros in Elberfeld',
               'meta': 'Polsterreinigung in Wuppertal für Büros in Elberfeld und Barmen, Praxen und Gastronomie: Stühle, Sofas und Bänke '
                       'vor Ort. Stückliste und Zeitschätzung.',
               'h1': 'Polsterreinigung in Wuppertal<span>für Bürostühle in den Geschäftshäusern von Elberfeld und Barmen und Sitzmöbel in '
                     'Praxen und Cafés.</span>',
               'einstieg': 'Nach Wuppertal fahren wir von Köln aus über die A1. Wir reinigen Polstermöbel vor Ort, ohne Abholung, und '
                           'bündeln Termine, damit die Anfahrt nicht ins Gewicht fällt. Ob Büro in Elberfeld oder Praxis in Barmen, die '
                           'Stückliste unten zeigt, wie viel Zeit Ihre Möbel brauchen.',
               'lokal_titel': 'Polster in den Häusern der Talachse',
               'lokal': ['Geschäftshäuser aus früherer Zeit prägen die Bürolagen in Elberfeld und Barmen. In jeder Etage stehen eigene '
                         'Bürostühle und Besprechungsmöbel.',
                         'Die Einkaufsstraßen in Elberfeld und Barmen ziehen täglich viele Menschen an. Wer dort Gäste bewirtet oder '
                         'berät, hat Sitzmöbel, die oft benutzt werden und nach einiger Zeit gepflegt werden müssen.',
                         'Wuppertal liegt weiter von Köln entfernt, deshalb planen wir hier regelmäßige und gebündelte Einsätze. Haben Sie '
                         'mehrere Stücke in einem Haus oder mehrere Objekte in einem Stadtteil, legen wir sie auf einen Termin.',
                         'Viele alte Häuser werden Stück für Stück saniert, vom Dachausbau bis zur Kernsanierung. Möbel, die währenddessen '
                         'im Haus bleiben, nehmen Staub auf. Nach Abschluss der Arbeiten reinigen wir sie vor Ort, bevor der Betrieb '
                         'wieder voll läuft.'],
               'ortsmodul': {'titel': 'Wo in Wuppertal Polster gereinigt werden',
                             'raeume': [('Wartebereiche',
                                         'Praxen in Elberfeld, Barmen und Vohwinkel, mit Stuhlreihen und Sofas im Empfang.'),
                                        ('Praxen',
                                         'Wartezimmer- und Besucherstühle in Praxen der Stadtteile. Behandlungsmöbel reinigen wir nur nach '
                                         'Absprache. Eine Desinfektion der Praxis gehört nicht zu unserer Leistung.'),
                                        ('Gastronomie',
                                         'Cafés und Gaststätten an den Einkaufsstraßen in Elberfeld und Barmen, mit Bänken und '
                                         'Polsterstühlen.'),
                                        ('Büros',
                                         'Geschäftshäuser mit Büros über mehrere Etagen, deren Stühle wir gesammelt etagenweise '
                                         'reinigen.')]},
               'beispiel_titel': 'Beispiel eines Geschäftshauses in Elberfeld',
               'beispiel': {'buero': 10,
                            'warte': 8,
                            'sofas': 2,
                            'baenke': 0,
                            'text': 'In einem Geschäftshaus stehen zehn Bürostühle, acht Besprechungsstühle und zwei Sofas. Das sind etwa '
                                    '{std} Stunden Arbeitszeit in einem Termin. Weil alles im selben Haus steht, entfällt die mehrfache '
                                    'Anfahrt.'},
               'fragen_titel': 'Fragen zur Polsterreinigung in Wuppertal',
               'fragen': [('Kommen Sie auch für wenige Stühle nach Wuppertal?',
                           'Ja, bei kleineren Mengen bündeln wir Termine mit anderen Objekten in der Nähe. Ein Anruf klärt, ob das bei '
                           'Ihnen möglich ist.'),
                          ('Reinigen Sie Polster auf mehreren Etagen eines Altbaus?',
                           'Ja. Wir reinigen etagenweise und stellen die Möbel danach wieder an ihren Platz.'),
                          ('Fahren Sie auch nach Oberbarmen und Langerfeld?',
                           'Ja, in alle Wuppertaler Stadtteile. Die Fahrt über die A1 planen wir beim Termin mit ein.'),
                          ('Wie schnell trocknen Polster nach der Reinigung?',
                           'In der Regel nach zwei bis vier Stunden. Gutes Lüften verkürzt die Zeit.'),
                          ('Kann ich die Reinigung regelmäßig buchen?',
                           'Ja, für Wuppertal planen wir vor allem regelmäßige Einsätze. Den Turnus legen wir nach Nutzung und Material '
                           'fest.')],
               'stadtteile': ['Elberfeld',
                              'Barmen',
                              'Vohwinkel',
                              'Oberbarmen',
                              'Ronsdorf',
                              'Cronenberg',
                              'Langerfeld',
                              'Heckinghausen',
                              'Uellendahl'],
               'kontakt_titel': 'Polsterreinigung in Wuppertal anfragen'}}
