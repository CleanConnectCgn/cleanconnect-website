"""Seiten-eigene Texte Teppichreinigung (Umbau 01.12.2026). Ortsfakten nur aus orte.py (facetten, stadtteile, anfahrt), keine Preise.
Zeitangaben rechnet seiten/teppichreinigung.py nach dem Modell aus standorte/rechner.js; im Beispieltext steht {std} für die Arbeitszeit.
Alle Beispiele sind Annahmen zur Veranschaulichung, keine Kundenprojekte.
"""

INHALT = {'koeln': {'titel': 'Teppichreinigung Köln: Flecken und Laufstraßen',
           'meta': 'Teppichreinigung in Köln für Büros, Praxen und Gästebereiche: Sprühextraktion vor Ort, Flecken gezielt behandelt. '
                   'Fleckenkarte und Zeitschätzung.',
           'h1': 'Teppichreinigung in Köln<span>für Büroetagen am Mediapark, Flure in Deutz und Empfangsbereiche in der Innenstadt.</span>',
           'einstieg': 'Wir reinigen Teppichböden in Köln direkt vor Ort mit Sprühextraktion. Unser Büro und Lager liegen in Rath/Heumar, '
                       'rechtsrheinisch sind wir schnell bei Ihnen. Wie lange eine Fläche dauert, zeigt die Zeitschätzung unter der '
                       'Fleckenkarte.',
           'lokal_titel': 'Teppichböden in Kölner Büros und Empfangsbereichen',
           'lokal': ['In den dichten Bürolagen der Stadt liegt Teppichboden auf Fluren, in Besprechungsräumen und auf offenen Flächen. '
                     'Rund um Mediapark und Innenstadt gehen täglich viele Menschen darüber, und die Laufwege zeichnen sich nach einiger '
                     'Zeit als dunkle Bahnen ab.',
                     'In Deutz stehen rund um die Messe neue Bürohäuser mit großen, offenen Etagen. Dort lohnt es sich, eine Fläche in '
                     'einem Zug zu reinigen, statt Bahn für Bahn nachzuarbeiten. Am Wochenende ist eine solche Etage meist leer, dann kann '
                     'der Boden in Ruhe trocknen.',
                     'Weil wir rechts des Rheins sitzen, legen wir Termine in Kalk, Mülheim und Deutz eng zusammen. Nach Braunsfeld und '
                     'Ossendorf, wo Gewerbehöfe mit Büros liegen, fahren wir über die Rheinbrücken.'],
           'ortsmodul': {'titel': 'Teppichbestand in Köln',
                         'zeilen': [('Bürohäuser und Etagen',
                                     'Mediapark, Innenstadt und die Neubauten in Deutz. Große Flächen, auf denen sich Laufwege als Bahnen '
                                     'zeigen.'),
                                    ('Gästebereiche',
                                     'Wo Besucher kommen, etwa rund um die Messe in Deutz, fällt ein fleckiger Teppich am ersten Tag auf.'),
                                    ('Praxen und Kanzleien',
                                     'Kleinere Flächen mit Empfang und Wartebereich, in Wohn- und Geschäftslagen wie Ehrenfeld, Nippes '
                                     'oder Lindenthal.')]},
           'beispiel_titel': 'Beispiel einer Kölner Büroetage',
           'beispiel': {'flaeche': 240,
                        'flecken': 'viele',
                        'fleck': 'laufstrassen',
                        'fleck_hinweis': 'Auf den Fluren großer Bürohäuser fallen zuerst die Laufstraßen auf. Für Köln steht diese Karte '
                                         'deshalb vorn.',
                        'text': 'Angenommen, eine Etage in Deutz hat 240 m² Teppichboden mit deutlichen Laufwegen. Dafür rechnen wir mit '
                                'etwa {std} Stunden Arbeitszeit. Reinigen wir am Freitagabend oder am Samstag, ist der Boden bis Montag '
                                'trocken.'},
           'fragen_titel': 'Fragen zur Teppichreinigung in Köln',
           'fragen': [('Reinigen Sie Teppichböden in Köln auch abends oder am Wochenende?',
                       'Ja, in Büros arbeiten wir am liebsten außerhalb der Nutzungszeit. Abends und samstags berechnen wir keinen '
                       'Zuschlag, nachts sowie sonn- und feiertags schon.'),
                      ('Wie schnell können Sie in Deutz oder Mülheim sein?',
                       'Unser Büro liegt in Rath/Heumar im Stadtbezirk Kalk. Rechtsrheinisch sind wir in wenigen Minuten vor Ort, den Weg '
                       'planen wir bei der Terminvergabe gleich mit.'),
                      ('Wie lange ist der Teppich nach der Reinigung feucht?',
                       'Meist vier bis sechs Stunden, je nach Teppich, Lüftung und Temperatur. Gutes Lüften verkürzt die Zeit.'),
                      ('Können Sie auch einen einzelnen Läufer im Laden reinigen?',
                       'Ja, einzelne Teppiche reinigen wir auf Wunsch vor Ort. Sehr wertvolle Orientteppiche reinigen wir nicht vor Ort. '
                       'Dafür empfehlen wir einen Spezialbetrieb.'),
                      ('Lässt sich die Teppichreinigung an die Unterhaltsreinigung hängen?',
                       'Ja, als Zusatzleistung im laufenden Vertrag. Wir stimmen den Termin dann mit Ihrem Reinigungsplan ab.')],
           'stadtteile': ['Innenstadt',
                          'Deutz',
                          'Ehrenfeld',
                          'Nippes',
                          'Lindenthal',
                          'Kalk',
                          'Mülheim',
                          'Braunsfeld',
                          'Porz',
                          'Chorweiler'],
           'kontakt_titel': 'Teppichreinigung in Köln anfragen'},
 'leverkusen': {'titel': 'Teppichreinigung Leverkusen: Büros und Flure',
                'meta': 'Teppichreinigung in Leverkusen für Büros, Praxen und Verwaltungsflächen: Sprühextraktion vor Ort, Fleckenkarte '
                        'und Zeitschätzung. Angebot nach Fläche.',
                'h1': 'Teppichreinigung in Leverkusen<span>für Büros in Wiesdorf und Opladen und für Dienstleister im Umfeld des '
                      'Chempark.</span>',
                'einstieg': 'In Leverkusen reinigen wir Teppichböden vor Ort mit Sprühextraktion und behandeln Flecken gezielt. Die Stadt '
                            'grenzt im Norden an Köln, wir kommen über die A3. Preis und Aufwand hängen von Fläche und Verschmutzung ab. '
                            'Unter der Fleckenkarte schätzen Sie die Arbeitszeit für Ihre Fläche in Wiesdorf, Opladen oder Schlebusch.',
                'lokal_titel': 'Wo in Leverkusen Teppichboden liegt',
                'lokal': ['Neben dem Chempark prägen Verwaltungs- und Bürogebäude in Wiesdorf und Opladen das Bild. Dazu kommen viele '
                          'Dienstleister, die für die Industrie arbeiten. In solchen Häusern liegt Teppichboden meist auf den Fluren und '
                          'in den Besprechungsräumen.',
                          'Wer täglich Besuch aus Werken und Baustellen empfängt, trägt einiges an Staub in den Eingangsbereich. Dort '
                          'lohnt sich ein kürzerer Rhythmus als in einem ruhigen Büro, und die Laufwege lassen sich gezielt nachreinigen.',
                          'Von Rath/Heumar aus sind Schlebusch und Steinbüchel über die A3 gut zu erreichen, Wiesdorf und Opladen über A3 '
                          'und A1. Liegen zwei Objekte in einem Stadtteil, legen wir sie auf denselben Tag.'],
                'ortsmodul': {'titel': 'Teppichbestand in Leverkusen',
                              'zeilen': [('Verwaltung und Büros',
                                          'Wiesdorf und Opladen mit Bürogebäuden, in denen mehrere Etagen Teppichboden haben.'),
                                         ('Dienstleister für die Industrie',
                                          'Kleinere Büros im Umfeld des Chempark, mit Empfang und Besprechungsraum für Gäste von '
                                          'außerhalb.'),
                                         ('Praxen und Kanzleien',
                                          'Wartebereiche in den Stadtteilen wie Schlebusch oder Manfort, in denen Eingang und Flur am '
                                          'schnellsten Spuren zeigen.')]},
                'beispiel_titel': 'Beispiel eines Verwaltungsbüros in Leverkusen',
                'beispiel': {'flaeche': 160,
                             'flecken': 'wenige',
                             'fleck': 'kaffee',
                             'fleck_hinweis': 'In Büros mit viel Besuch landen am häufigsten Kaffeeflecken auf dem Boden. Deshalb beginnt '
                                              'die Karte für Leverkusen damit.',
                             'text': 'Stellen Sie sich ein Verwaltungsbüro in Wiesdorf mit 160 m² Teppichboden und nur wenigen Flecken '
                                     'vor. Das dauert etwa {std} Stunden. Nach vier bis sechs Stunden Trocknung ist der Boden begehbar.'},
                'fragen_titel': 'Fragen zur Teppichreinigung in Leverkusen',
                'fragen': [('Kommen Sie auch nach Opladen und Schlebusch?',
                            'Ja, in alle Leverkusener Stadtteile. Schlebusch erreichen wir über die A3, Opladen über A3 und A1.'),
                           ('Reinigen Sie Büros im Umfeld des Chempark?',
                            'Wir reinigen Büros und Verwaltungsflächen in ganz Leverkusen. Wie eine Fläche zugänglich ist, klären wir '
                            'vorab bei der Besichtigung.'),
                           ('Wie schnell trocknet ein Büroteppich nach der Reinigung?',
                            'In der Regel nach vier bis sechs Stunden. Wer am Freitag reinigen lässt, hat am Montag wieder einen trockenen '
                            'Boden.'),
                           ('Hilft eine Probe, bevor Sie die ganze Fläche reinigen?',
                            'Ja, wir testen vorab an einer unauffälligen Stelle, wie der Teppich auf Reiniger und Wasser reagiert.'),
                           ('Was passiert mit Teppichfliesen im Flur?',
                            'Bei Teppichfliesen prüfen wir vorher, ob der Unterboden Feuchtigkeit verträgt.')],
                'stadtteile': ['Wiesdorf',
                               'Opladen',
                               'Schlebusch',
                               'Manfort',
                               'Rheindorf',
                               'Hitdorf',
                               'Küppersteg',
                               'Bürrig',
                               'Steinbüchel'],
                'kontakt_titel': 'Teppichreinigung in Leverkusen anfragen'},
 'bergisch-gladbach': {'titel': 'Teppichreinigung Bergisch Gladbach: Kanzleien, Praxen',
                       'meta': 'Teppichreinigung in Bergisch Gladbach für Kanzleien, Praxen und Treppenhäuser: Sprühextraktion vor Ort, '
                               'Flecken gezielt. Fleckenkarte und Zeitschätzung.',
                       'h1': 'Teppichreinigung in Bergisch Gladbach<span>für Kanzleien in der Stadtmitte, Praxen in Bensberg und '
                             'Treppenteppiche in Wohnhäusern.</span>',
                       'einstieg': 'Bergisch Gladbach liegt gleich hinter dem Königsforst, an dessen Rand unser Büro steht. Wir reinigen '
                                   'Teppichböden vor Ort mit Sprühextraktion. Die Zeitschätzung unter der Fleckenkarte zeigt, wie lange '
                                   'Ihre Kanzlei oder Praxis dauert.',
                       'lokal_titel': 'Teppiche in Häusern mit mehreren Etagen',
                       'lokal': ['In der Stadtmitte und in Bensberg sitzen viele kleinere Büros, Kanzleien und Praxen, oft in umgebauten '
                                 'Wohnhäusern mit mehreren Etagen. Dort liegt Teppich nicht nur im Büro, sondern auch auf der Treppe und '
                                 'im Flur davor.',
                                 'Treppenteppiche verschmutzen an der Stufenkante am stärksten. Wir reinigen sie abschnittsweise, damit '
                                 'das Haus während der Arbeit begehbar bleibt. Das gilt auch für Praxen, die ihren Betrieb nicht '
                                 'unterbrechen können.',
                                 'In der nassen Jahreszeit tragen Schuhe mehr Schmutz und Feuchtigkeit herein. Am Eingang lohnt sich '
                                 'danach eine Tiefenreinigung. Von Refrath und Bensberg sind wir nur wenige Minuten entfernt.'],
                       'ortsmodul': {'titel': 'Teppichbestand in Bergisch Gladbach',
                                     'zeilen': [('Kanzleien und Büros',
                                                 'Umgebaute Wohnhäuser in der Stadtmitte und in Bensberg, mit Teppich auf mehreren Etagen '
                                                 'und auf der Treppe.'),
                                                ('Praxen',
                                                 'Wartebereiche und Flure, die sich während des Betriebs nur abschnittsweise sperren '
                                                 'lassen.'),
                                                ('Gästebereiche und Läden',
                                                 'Inhabergeführte Geschäfte in der Fußgängerzone und im Zentrum von Bensberg, in denen '
                                                 'Läufer und Teppiche im Eingang liegen.')]},
                       'beispiel_titel': 'Beispiel einer Kanzlei in Bensberg',
                       'beispiel': {'flaeche': 80,
                                    'flecken': 'viele',
                                    'fleck': 'wasserraender',
                                    'fleck_hinweis': 'Nasse Schuhe hinterlassen am Eingang Wasserränder. Für Bergisch Gladbach öffnet '
                                                     'deshalb diese Karte.',
                                    'text': 'Eine Kanzlei in einem umgebauten Haus hat 80 m² Teppichboden auf zwei Etagen, mit Laufwegen '
                                            'und einigen Flecken am Eingang. Dafür kalkulieren wir etwa {std} Stunden Arbeitszeit. Am '
                                            'nächsten Morgen ist alles wieder nutzbar.'},
                       'fragen_titel': 'Fragen zur Teppichreinigung in Bergisch Gladbach',
                       'fragen': [('Reinigen Sie auch Treppenteppiche in Wohnhäusern und Kanzleien?',
                                   'Ja, Treppenteppiche gehören zu unserem Umfang. Wir arbeiten abschnittsweise, damit Mitarbeiter und '
                                   'Besucher das Haus weiter nutzen können.'),
                                  ('Wie weit ist es von Ihrem Büro nach Refrath und Bensberg?',
                                   'Nur wenige Minuten. Unser Büro in Rath/Heumar liegt am Rand des Königsforsts, auf der anderen Seite '
                                   'beginnt Refrath.'),
                                  ('Können Sie während des Praxisbetriebs reinigen?',
                                   'Das hängt vom Bereich ab. Meist reinigen wir Wartebereich und Flur vor oder nach den Sprechzeiten, '
                                   'damit der Boden bis zur nächsten Nutzung trocken ist.'),
                                  ('Wie oft sollte ich den Teppich im Eingangsbereich reinigen lassen?',
                                   'In Büros reicht oft ein- bis zweimal im Jahr, Eingang und Laufbereiche brauchen häufiger '
                                   'Aufmerksamkeit. Nach der nassen Jahreszeit ist ein guter Zeitpunkt.'),
                                  ('Reinigen Sie auch Schmutzfangmatten?',
                                   'Ja, Schmutzfangmatten gehören zum Umfang der Teppichreinigung und können im selben Termin mitlaufen.')],
                       'stadtteile': ['Stadtmitte',
                                      'Bensberg',
                                      'Refrath',
                                      'Paffrath',
                                      'Schildgen',
                                      'Hand',
                                      'Moitzfeld',
                                      'Frankenforst',
                                      'Gronau'],
                       'kontakt_titel': 'Teppichreinigung in Bergisch Gladbach anfragen'},
 'frechen': {'titel': 'Teppichreinigung Frechen: Büros und Läden',
             'meta': 'Teppichreinigung in Frechen für Büros, Läden und Empfangsbereiche: Sprühextraktion vor Ort, Staub und Flecken '
                     'gezielt entfernt. Zeitschätzung online.',
             'h1': 'Teppichreinigung in Frechen<span>für Büros am Kölner Rand, Läden an der Hauptstraße und Eingangsbereiche mit viel '
                   'Staub.</span>',
             'einstieg': 'Frechen grenzt im Westen an Köln-Lindenthal, über die A4 sind wir schnell dort. Wir reinigen Teppichböden vor '
                         'Ort mit Sprühextraktion. Wie viel Zeit Ihre Fläche in Frechen braucht, sehen Sie unter der Fleckenkarte.',
             'lokal_titel': 'Staub am Rand des Reviers, Teppiche im Eingang',
             'lokal': ['Frechen liegt am Rand des Rheinischen Braunkohlereviers. Staub aus der Umgebung setzt sich nicht nur an Fenstern '
                       'fest, er wird auch an den Schuhen hereingetragen und bleibt im Teppichboden hängen.',
                       'In den Gewerbegebieten am Kölner Rand haben viele Firmen ihre Büros und Verwaltungen. Dort liegen Teppichböden in '
                       'Fluren und Besprechungsräumen, und der Eingang ist der Bereich, der zuerst grau wird.',
                       'An der Hauptstraße in Frechen-Mitte, der Einkaufsmeile der Stadt, sitzen viele inhabergeführte Läden. Ein Läufer '
                       'im Eingang oder ein Teppich in der Beratungsecke zeigt Laufstraßen besonders früh. Die reinigen wir gezielt nach.'],
             'ortsmodul': {'titel': 'Teppichbestand in Frechen',
                           'zeilen': [('Büros und Verwaltungen',
                                       'Gewerbegebiete am Kölner Rand, mit Teppich auf Fluren, in Besprechungsräumen und im Empfang.'),
                                      ('Läden und Beratungsflächen',
                                       'Die Hauptstraße in Frechen-Mitte mit ihren inhabergeführten Läden, in denen Läufer und Teppiche im '
                                       'Blick der Kunden liegen.'),
                                      ('Wohnanlagen',
                                       'In Königsdorf, Bachem und Frechen-Mitte betreuen Verwaltungen Anlagen, in deren Fluren und '
                                       'Treppenhäusern Teppich liegen kann.')]},
             'beispiel_titel': 'Beispiel eines Büros in Frechen',
             'beispiel': {'flaeche': 120,
                          'flecken': 'wenige',
                          'fleck': 'fett',
                          'fleck_hinweis': 'In Gewerbenähe tragen Schuhe oft Öl und Fett herein. Deshalb zeigt die Karte für Frechen '
                                           'zuerst diesen Fall.',
                          'text': 'Ein Büro am Rand von Frechen hat 120 m² Teppichboden, dazu nur wenige Flecken. Dafür sind etwa {std} '
                                  'Stunden Arbeitszeit nötig. Danach braucht der Boden vier bis sechs Stunden zum Trocknen.'},
             'fragen_titel': 'Fragen zur Teppichreinigung in Frechen',
             'fragen': [('Wie kommen Sie nach Frechen?',
                         'Frechen grenzt an Köln-Lindenthal, wir fahren über die A4. Auch Königsdorf, Bachem und Buschbell liegen in '
                         'unserem Einsatzgebiet.'),
                        ('Lässt sich Staub aus dem Eingangsbereich entfernen?',
                         'Ja, mit Absaugen und Sprühextraktion. Bei sehr trockenem Staub saugen wir zuerst gründlich, damit der Schmutz '
                         'nicht in die Reinigungslösung gerät.'),
                        ('Reinigen Sie auch Teppiche in kleinen Läden an der Hauptstraße?',
                         'Ja, die Fläche muss nicht groß sein. Läufer und Teppichböden in Läden reinigen wir vor Ort, auf Wunsch vor '
                         'Ladenöffnung.'),
                        ('Wie lange dauert es, bis man wieder darauf gehen kann?',
                         'Trocken ist der Boden nach vier bis sechs Stunden, begehbar am selben Tag. Wer am Nachmittag reinigen lässt, '
                         'kann am nächsten Morgen wieder öffnen.'),
                        ('Kann ich vorher Fotos schicken?',
                         'Ja, Fotos helfen bei der ersten Einschätzung. Eine kostenlose Besichtigung bleibt der sichere Weg, wenn Material '
                         'oder Flecken unklar sind.')],
             'stadtteile': ['Frechen-Mitte', 'Königsdorf', 'Bachem', 'Buschbell', 'Habbelrath', 'Grefrath', 'Hücheln', 'Benzelrath'],
             'kontakt_titel': 'Teppichreinigung in Frechen anfragen'},
 'huerth': {'titel': 'Teppichreinigung Hürth: Büros und Empfang',
            'meta': 'Teppichreinigung in Hürth für Büros, Medienstandorte und Läden: Sprühextraktion vor Ort, Flecken gezielt behandelt. '
                    'Fleckenkarte und Zeitschätzung.',
            'h1': 'Teppichreinigung in Hürth<span>für Büros rund um den Hürth Park, Medienstandorte in Kalscheuren und Läden in '
                  'Hermülheim.</span>',
            'einstieg': 'Hürth grenzt im Südwesten an Köln, über Kölner Ring und A4 sind wir von Rath/Heumar aus gut dort. Wir reinigen '
                        'Teppichböden vor Ort mit Sprühextraktion. Ob Studio oder Büro in Hürth, die Zeitschätzung unter der Fleckenkarte '
                        'gibt eine erste Orientierung.',
            'lokal_titel': 'Teppichböden in Hürther Büros und Empfangsbereichen',
            'lokal': ['Hürth ist eine der Medienstädte der Region. In Kalscheuren werden Fernsehsendungen produziert, und rund um den '
                      'Hürth Park sitzen Dienstleister und Verwaltungen. Wo viele Menschen ein- und ausgehen, zeigen Teppichböden die '
                      'Laufwege schnell.',
                      'Empfang, Gästebereich und Besprechungsraum sind in solchen Häusern der Teil, den Besucher zuerst sehen. Dort fällt '
                      'ein fleckiger Teppich eher auf als im hinteren Büro, und dort setzen wir bei Bedarf einen kürzeren Rhythmus an.',
                      'Efferen und Kalscheuren liegen direkt an der Stadtgrenze zu Köln, Hermülheim und Fischenich sind ebenfalls schnell '
                      'zu erreichen. Der Hürth Park und die kleineren Läden in Hermülheim und Efferen haben eigene Anforderungen, weil '
                      'dort Kunden direkt über den Boden gehen.'],
            'ortsmodul': {'titel': 'Teppichbestand in Hürth',
                          'zeilen': [('Büros und Verwaltungen',
                                      'Der Umkreis des Hürth Park mit Dienstleistern, deren Empfang und Flur Teppichboden haben.'),
                                     ('Medien und Gästebereiche',
                                      'Standorte wie Kalscheuren, an denen Gäste in Foyers, Fluren und Besprechungsräumen empfangen '
                                      'werden.'),
                                     ('Läden und Praxen',
                                      'Kleinere Flächen in Hermülheim und Efferen, bei denen Eingang und Wartebereich den Eindruck '
                                      'prägen.')]},
            'beispiel_titel': 'Beispiel eines Bürostandorts in Hürth',
            'beispiel': {'flaeche': 200,
                         'flecken': 'viele',
                         'fleck': 'rotwein',
                         'fleck_hinweis': 'Nach Empfängen und Feiern sind Getränke der Klassiker. Für Hürth beginnt die Karte deshalb mit '
                                          'Rotwein.',
                         'text': 'Ein Büro mit Empfang, Flur und zwei Besprechungsräumen hat zusammen 200 m² Teppichboden, mit Laufstraßen '
                                 'und einigen Flecken. Insgesamt sind es etwa {std} Stunden Arbeitszeit, verteilt auf einen Abend und '
                                 'einen Vormittag.'},
            'fragen_titel': 'Fragen zur Teppichreinigung in Hürth',
            'fragen': [('Reinigen Sie auch an Standorten, die tagsüber voll belegt sind?',
                        'Ja, dann arbeiten wir in Abschnitten oder außerhalb der Zeiten, in denen gearbeitet oder empfangen wird. Den '
                        'Ablauf klären wir bei der Besichtigung.'),
                       ('Wie kommen Sie nach Efferen und Kalscheuren?',
                        'Beide Stadtteile liegen direkt an der Grenze zu Köln. Über Kölner Ring und A4 sind wir in kurzer Zeit dort.'),
                       ('Kann ein Rotweinfleck vollständig entfernt werden?',
                        'Nicht in jedem Fall. Wie viel Farbe herausgeht, hängt von Alter und Teppichmaterial ab. Nach einer Probe sagen '
                        'wir Ihnen, womit Sie rechnen können.'),
                       ('Reinigen Sie auch in Gewerbegebieten und Läden in Hermülheim?',
                        'Ja. Läden und Praxen in Hermülheim und Efferen reinigen wir vor Ort, die Fläche darf klein sein.'),
                       ('Muss ich Möbel vorher ausräumen?',
                        'Leichte Stühle und Kleinteile sollten weg sein. Schwere Möbel verschieben wir nach Absprache oder reinigen um sie '
                        'herum.')],
            'stadtteile': ['Hermülheim',
                           'Efferen',
                           'Fischenich',
                           'Gleuel',
                           'Kendenich',
                           'Alt-Hürth',
                           'Kalscheuren',
                           'Stotzheim',
                           'Sielsdorf'],
            'kontakt_titel': 'Teppichreinigung in Hürth anfragen'},
 'pulheim': {'titel': 'Teppichreinigung Pulheim: Praxen und Büros',
             'meta': 'Teppichreinigung in Pulheim für Praxen, Büros und Läden in den Ortsteilen: Sprühextraktion vor Ort, Fleckenkarte und '
                     'Zeitschätzung. Angebot nach Fläche.',
             'h1': 'Teppichreinigung in Pulheim<span>für Praxen und Büros in den Ortsteilen und Eingangsbereiche, in die Wind und Laub '
                   'hineingetragen werden.</span>',
             'einstieg': 'Pulheim liegt nordwestlich von Köln an der A57 und der A1. Wir reinigen Teppichböden vor Ort mit '
                         'Sprühextraktion. Auch kleine Flächen in Brauweiler oder Stommeln lassen sich mit der Zeitschätzung unter der '
                         'Fleckenkarte einordnen.',
             'lokal_titel': 'Teppichböden in einer Stadt der kurzen Wege',
             'lokal': ['Pulheim ist eher ruhig gelegen. Büros, Praxen und Kanzleien verteilen sich über die Ortsteile, das Gewerbe sitzt '
                       'vor allem am Rand von Pulheim-Mitte und Brauweiler.',
                       'Der Ort liegt flach in der Kölner Bucht zwischen Feldern. Wind treibt Staub heran, und im Herbst kommen Blätter an '
                       'den Schuhen in den Eingang. Beides landet im Teppichboden, bevor es jemand bemerkt.',
                       'Für Einsätze in Brauweiler oder Stommeln planen wir die Route über den Kölner Norden. Mehrere kleine Flächen in '
                       'demselben Ortsteil verbinden wir auf einen Termin, dann lohnt sich auch eine kleine Praxis.'],
             'ortsmodul': {'titel': 'Teppichbestand in Pulheim',
                           'zeilen': [('Praxen und Kanzleien',
                                       'Verteilt über Pulheim-Mitte, Brauweiler und Sinnersdorf, meist mit Teppich im Wartebereich und '
                                       'Flur.'),
                                      ('Läden und Ortskerne',
                                       'Die Venloer Straße in Pulheim-Mitte und der Ortskern von Brauweiler mit vielen kleinen '
                                       'Geschäften.'),
                                      ('Büros im Gewerbegebiet',
                                       'Handwerksbetriebe und Händler am Ortsrand, deren Büroteil und Empfang Teppichboden haben.')]},
             'beispiel_titel': 'Beispiel einer Praxis in Pulheim',
             'beispiel': {'flaeche': 60,
                          'flecken': 'wenige',
                          'fleck': 'kaugummi',
                          'fleck_hinweis': 'In Eingängen mit viel Publikumsverkehr landet gelegentlich Kaugummi am Boden. Die Karte für '
                                           'Pulheim startet mit diesem Fall.',
                          'text': 'Eine Praxis in Brauweiler hat 60 m² Teppichboden in Wartebereich und Flur, nur wenige Flecken. Das ist '
                                  'eine kleine Fläche, die Arbeitszeit liegt bei etwa {std} Stunden, denn kürzer als eine Stunde rechnen '
                                  'wir nicht.'},
             'fragen_titel': 'Fragen zur Teppichreinigung in Pulheim',
             'fragen': [('Lohnt sich die Teppichreinigung für eine kleine Praxis in Pulheim?',
                         'Ja. Auch kleine Flächen reinigen wir vor Ort. Die Arbeitszeit rechnen wir mit mindestens einer Stunde, in der '
                         'Schätzung sehen Sie das gleich.'),
                        ('Kommen Sie nach Brauweiler und Stommeln?',
                         'Ja, in alle Pulheimer Ortsteile. Für diese Einsätze planen wir die Route über den Kölner Norden und die A57.'),
                        ('Wie wird Laub und Staub aus dem Eingangsbereich entfernt?',
                         'Wir saugen zuerst gründlich ab und reinigen dann mit Sprühextraktion. So bleibt weniger Sand in den Fasern '
                         'zurück.'),
                        ('Kann ich mehrere Räume an einem Tag reinigen lassen?',
                         'Ja. Wartebereich, Flur und Büro lassen sich in einem Einsatz machen. Wir beginnen im hintersten Bereich, damit '
                         'wir nicht über nasse Flächen laufen.'),
                        ('Wann ist ein guter Zeitpunkt für die Reinigung?',
                         'Planen Sie den Termin am Nachmittag oder vor einem freien Tag. Vier bis sechs Stunden Trocknung sind die '
                         'Regel.')],
             'stadtteile': ['Pulheim-Mitte',
                            'Brauweiler',
                            'Stommeln',
                            'Sinnersdorf',
                            'Dansweiler',
                            'Geyen',
                            'Sinthern',
                            'Manstedten',
                            'Ingendorf'],
             'kontakt_titel': 'Teppichreinigung in Pulheim anfragen'},
 'bruehl': {'titel': 'Teppichreinigung Brühl: Gästebereiche und Büros',
            'meta': 'Teppichreinigung in Brühl für Büros, Praxen und Gästebereiche rund um Schloss und Markt: Sprühextraktion vor Ort, '
                    'Fleckenkarte und Zeitschätzung.',
            'h1': 'Teppichreinigung in Brühl<span>für Kanzleien im Zentrum, Verwaltungsflächen und Empfangsbereiche in Laufnähe zum '
                  'Schloss.</span>',
            'einstieg': 'Brühl liegt südwestlich von Köln an der A553, wir kommen über die A4 oder über die Bonner Straße. Wir reinigen '
                        'Teppichböden vor Ort mit Sprühextraktion. Die Zeitschätzung unter der Fleckenkarte zeigt, wie lange Ihr Haus in '
                        'Brühl dauert.',
            'lokal_titel': 'Teppichböden zwischen Rathaus, Markt und Schloss',
            'lokal': ['Neben dem Rathausumfeld gibt es in Brühl viele Kanzleien, Praxen und Verwaltungsstandorte, darunter '
                      'Bildungseinrichtungen des Bundes. In diesen Häusern liegt Teppich meist auf Fluren und in Seminar- oder '
                      'Besprechungsräumen.',
                      'Die Uhlstraße und die Fußgängerzone rund um den Markt ziehen viele Besucher an, auch Touristen auf dem Weg zum '
                      'Schloss. Wer dort Gäste empfängt, hat Eingang und Empfang oft im Blick der Straße. Ein gepflegter Teppich fällt in '
                      'dieser Lage positiv auf.',
                      'Brühl liegt am Rand der Ville, viele Grundstücke grenzen an Parks. Laub und feuchter Boden gelangen im Herbst an '
                      'den Schuhen ins Haus. Danach lohnt sich eine Reinigung der Eingangsbereiche.'],
            'ortsmodul': {'titel': 'Teppichbestand in Brühl',
                          'zeilen': [('Verwaltung und Bildung',
                                      'Rathausumfeld und Standorte mit Seminarräumen, in denen viele Teilnehmer über Flur und Teppich '
                                      'gehen.'),
                                     ('Gästebereiche',
                                      'Häuser nahe Markt und Schloss, in denen Besucher empfangen werden. Der Boden gehört dort zum ersten '
                                      'Eindruck.'),
                                     ('Kanzleien und Praxen',
                                      'Pingsdorf, Badorf und Vochem mit kleineren Objekten und Wartebereichen mit Teppich.')]},
            'beispiel_titel': 'Beispiel eines Empfangsbereichs in Brühl',
            'beispiel': {'flaeche': 140,
                         'flecken': 'wenige',
                         'fleck': 'laufstrassen',
                         'fleck_hinweis': 'Im Zentrum fallen Laufstraßen von Eingang zu Empfang zuerst auf. Die Karte für Brühl öffnet '
                                          'deshalb mit diesem Fall.',
                         'text': 'Ein Haus mit Empfang, Flur und zwei Seminarräumen hat 140 m² Teppichboden, mit nur wenigen Flecken. '
                                 'Rechnen Sie mit etwa {std} Stunden Arbeitszeit. Wer abends reinigen lässt, kann am nächsten Morgen '
                                 'wieder öffnen.'},
            'fragen_titel': 'Fragen zur Teppichreinigung in Brühl',
            'fragen': [('Können Sie in der Fußgängerzone vor dem Öffnen reinigen?',
                        'Ja, für Läden und Empfangsbereiche an Markt und Uhlstraße planen wir gern früh oder abends. Teppich und Läufer '
                        'sind dann rechtzeitig wieder trocken.'),
                       ('Reinigen Sie auch Seminar- und Besprechungsräume?',
                        'Ja. In Räumen mit vielen Teilnehmern sind Laufwege und Flecken die Regel. Wir reinigen sie gesammelt an einem '
                        'Termin.'),
                       ('Wie kommen Sie von Köln nach Brühl?',
                        'Über die A4 und die A553 oder die Bonner Straße. Die Anfahrt planen wir beim Terminieren gleich mit.'),
                       ('Wird der Teppich bei der Reinigung zu nass?',
                        'Wir dosieren das Wasser so, dass die Faser feucht, aber nicht durchnässt ist, und saugen Schmutz und Wasser '
                        'direkt wieder ab.'),
                       ('Reinigen Sie auch in Pingsdorf, Badorf und Vochem?',
                        'Ja, in allen Brühler Ortsteilen. Liegen mehrere kleine Objekte nah beieinander, legen wir sie auf einen Tag.')],
            'stadtteile': ['Brühl-Mitte', 'Badorf', 'Pingsdorf', 'Vochem', 'Kierberg', 'Heide', 'Schwadorf', 'Brühl-Ost', 'Brühl-West'],
            'kontakt_titel': 'Teppichreinigung in Brühl anfragen'},
 'wesseling': {'titel': 'Teppichreinigung Wesseling: Büros und Praxen',
               'meta': 'Teppichreinigung in Wesseling für Büros, Praxen und Verwaltungen: Sprühextraktion vor Ort, Flecken gezielt '
                       'behandelt. Fleckenkarte und Zeitschätzung.',
               'h1': 'Teppichreinigung in Wesseling<span>für Büros im Umfeld der Chemie- und Energieunternehmen und für Praxen im '
                     'Zentrum.</span>',
               'einstieg': 'Wesseling liegt südlich von Köln direkt am Rhein, über die A555 sind wir schnell dort. Wir reinigen '
                           'Teppichböden vor Ort mit Sprühextraktion. Unter der Fleckenkarte rechnen Sie aus, wie viel Zeit Ihre Fläche in '
                           'Wesseling braucht.',
               'lokal_titel': 'Teppichböden in einer kleinen Stadt am Rhein',
               'lokal': ['In Wesseling arbeiten viele Menschen in Verwaltung, Technik und Dienstleistung rund um die großen Chemie- und '
                         'Energieunternehmen. Hinzu kommen Praxen und kleinere Büros im Zentrum. Teppichboden liegt dort in Fluren, '
                         'Besprechungsräumen und Wartebereichen.',
                         'Die Trocknung hängt von Raumtemperatur und Lüftung ab, meist vier bis sechs Stunden. Wir planen den Termin so, '
                         'dass der Raum bis zur nächsten Nutzung trocken ist.',
                         'Wesseling ist klein genug, dass wir mehrere Objekte an einem Tag verbinden. Wer in Keldenich, Berzdorf und '
                         'Wesseling-Mitte mehrere Flächen hat, bekommt sie in einem Einsatz gereinigt.'],
               'ortsmodul': {'titel': 'Teppichbestand in Wesseling',
                             'zeilen': [('Verwaltung und Technik',
                                         'Büros im Umfeld der Industrie, mit Teppich auf Fluren und in Besprechungsräumen.'),
                                        ('Praxen im Zentrum',
                                         'Kleine Wartebereiche und Behandlungsflure, bei denen Eingang und Empfang zuerst Spuren zeigen.'),
                                        ('Wohnanlagen',
                                         'In Keldenich, Berzdorf und Wesseling-Mitte betreuen Verwaltungen Häuser aus den 60er- und '
                                         '70er-Jahren, in denen teils Teppich im Flur liegt.')]},
               'beispiel_titel': 'Beispiel eines Büros in Wesseling',
               'beispiel': {'flaeche': 100,
                            'flecken': 'wenige',
                            'fleck': 'tinte',
                            'fleck_hinweis': 'Wo viel geschrieben, markiert und unterschrieben wird, bleiben Stiftspuren nicht aus. Die '
                                             'Karte für Wesseling beginnt damit.',
                            'text': 'Ein Büro in Wesseling-Mitte hat 100 m² Teppichboden und nur wenige Flecken. Wir rechnen mit etwa '
                                    '{std} Stunden Arbeitszeit. Weil die Stadt klein ist, lässt sich der Termin gut mit einer weiteren '
                                    'Fläche am selben Tag verbinden.'},
               'fragen_titel': 'Fragen zur Teppichreinigung in Wesseling',
               'fragen': [('Wie kommen Sie nach Wesseling?',
                           'Über die A555 am Rhein entlang. Wesseling liegt südlich von Köln, mehrere Objekte in der Stadt verbinden wir '
                           'auf einen Tag.'),
                          ('Ab wann ist der Teppich wieder trocken?',
                           'Meist nach vier bis sechs Stunden, je nach Raumtemperatur und Lüftung. Mit gutem Lüften geht es schneller.'),
                          ('Können Sie auch Teppiche in Wohnanlagen reinigen?',
                           'Ja, in Fluren und Treppenhäusern von Wohnanlagen arbeiten wir abschnittsweise, damit die Bewohner '
                           'durchkommen.'),
                          ('Bekomme ich einen Tintenfleck wieder heraus?',
                           'Manche Farben lassen sich nur abschwächen. Wir prüfen an einer Stelle und sagen es vorher, damit Sie nicht mit '
                           'zu hohen Erwartungen starten.'),
                          ('Was brauchen Sie für ein Angebot?',
                           'Die ungefähre Fläche und ein paar Fotos genügen für die erste Einschätzung. Auf Wunsch kommen wir kostenlos '
                           'vorbei.')],
               'stadtteile': ['Wesseling-Mitte', 'Berzdorf', 'Keldenich', 'Urfeld'],
               'kontakt_titel': 'Teppichreinigung in Wesseling anfragen'},
 'bergheim': {'titel': 'Teppichreinigung Bergheim: Verwaltung und Praxen',
              'meta': 'Teppichreinigung in Bergheim für Verwaltungen, Praxen und Büros: Sprühextraktion vor Ort, Staub und Flecken gezielt '
                      'entfernt. Fleckenkarte und Zeitschätzung.',
              'h1': 'Teppichreinigung in Bergheim<span>für Verwaltungsstandorte der Kreisstadt, Praxen und Büros in '
                    'Quadrath-Ichendorf.</span>',
              'einstieg': 'Bergheim liegt westlich von Köln an der Erft, über die A61 und die A4 gut zu erreichen. Wir reinigen '
                          'Teppichböden vor Ort mit Sprühextraktion. Die Zeitschätzung unter der Fleckenkarte gibt Ihnen für Bergheim eine '
                          'erste Orientierung.',
              'lokal_titel': 'Teppichböden in der Kreisstadt',
              'lokal': ['Als Kreisstadt hat Bergheim viele Verwaltungsstandorte, dazu Praxen, Kanzleien und Büros im Zentrum und in '
                        'Quadrath-Ichendorf. Dort laufen täglich viele Besucher über Flure und durch Wartebereiche, und Teppichboden zeigt '
                        'das nach einiger Zeit.',
                        'Bergheim liegt an der Erft mitten im Rheinischen Revier. Staub aus dem Revier lässt sich auf Fenstern, Fassaden '
                        'und Solarmodulen sehen, und er gelangt auch an Schuhen in die Eingänge. Ein Teppich, der nur gesaugt wird, hält '
                        'ihn in den Fasern fest.',
                        'Für regelmäßige Aufgaben legen wir feste Tage fest. So wissen Hausmeister und Verwaltung, wann der Teppich nass '
                        'ist, und können Besucher rechtzeitig umleiten.'],
              'ortsmodul': {'titel': 'Teppichbestand in Bergheim',
                            'zeilen': [('Verwaltung',
                                        'Standorte der Kreisstadt im Zentrum von Bergheim, mit vielen Besuchern auf Fluren und im '
                                        'Wartebereich.'),
                                       ('Praxen und Kanzleien',
                                        'Bergheim-Mitte und Quadrath-Ichendorf, mit kleinen bis mittleren Flächen und Teppich im Empfang.'),
                                       ('Neue Gewerbeflächen',
                                        'Im Strukturwandel entstehen Handwerks-, Logistik- und Energiebetriebe, deren Büroteile '
                                        'Teppichboden haben können.')]},
              'beispiel_titel': 'Beispiel eines Verwaltungsbüros in Bergheim',
              'beispiel': {'flaeche': 120,
                           'flecken': 'viele',
                           'fleck': 'kaffee',
                           'fleck_hinweis': 'In Verwaltungen mit viel Parteiverkehr gehört Kaffee zum Alltag. Die Karte für Bergheim '
                                            'beginnt deshalb damit.',
                           'text': 'Eine Verwaltungseinheit mit Flur, Wartebereich und drei Büros hat 120 m² Teppichboden, dazu sichtbare '
                                   'Laufstraßen und einige Flecken. Das ergibt etwa {std} Stunden Arbeitszeit.'},
              'fragen_titel': 'Fragen zur Teppichreinigung in Bergheim',
              'fragen': [('Gibt es feste Reinigungstage für Bergheim?',
                          'Für regelmäßige Aufträge legen wir feste Tage fest. Einmalige Reinigungen planen wir nach Ihrem Wunschtermin.'),
                         ('Wie kommen Sie von Köln nach Bergheim?',
                          'Über die A61 und die A4. Die Anfahrt planen wir beim Terminieren gleich mit ein.'),
                         ('Hilft die Reinigung gegen den Staub aus dem Revier?',
                          'Sie holt ihn aus den Fasern, sofern er dort festsitzt. Gegen neuen Staub hilft eine Schmutzfangmatte am '
                          'Eingang.'),
                         ('Reinigen Sie auch Teppichböden in Praxen mit Publikumsverkehr?',
                          'Ja, am liebsten außerhalb der Sprechzeiten. Wo das nicht geht, reinigen wir in Abschnitten und sperren nur den '
                          'jeweiligen Bereich.'),
                         ('Bleibt bei Kaffeeflecken ein Rand zurück?',
                          'Bei frischen Flecken meist nicht, bei älteren kann ein heller Rand bleiben. Wir testen vorher an einer '
                          'Stelle.')],
              'stadtteile': ['Bergheim-Mitte',
                             'Quadrath-Ichendorf',
                             'Kenten',
                             'Zieverich',
                             'Niederaußem',
                             'Oberaußem',
                             'Glessen',
                             'Fliesteden',
                             'Paffendorf'],
              'kontakt_titel': 'Teppichreinigung in Bergheim anfragen'},
 'troisdorf': {'titel': 'Teppichreinigung Troisdorf: Büros und Läden',
               'meta': 'Teppichreinigung in Troisdorf für Büros, Läden und Dienstleister im Umfeld des Flughafens: Sprühextraktion vor '
                       'Ort, Fleckenkarte und Zeitschätzung.',
               'h1': 'Teppichreinigung in Troisdorf<span>für Büros in den Gewerbegebieten rund um Spich und Läden in der Kölner '
                     'Straße.</span>',
               'einstieg': 'Troisdorf liegt südöstlich von Köln an der A59, über die A3 sind wir ohne Umweg über die Rheinbrücken dort. '
                           'Wir reinigen Teppichböden vor Ort mit Sprühextraktion. Auch große Etagen lassen sich mit der Zeitschätzung '
                           'unter der Fleckenkarte einordnen.',
               'lokal_titel': 'Teppichböden zwischen Gewerbegebiet und Fußgängerzone',
               'lokal': ['In Troisdorf-Mitte und in den Gewerbegebieten rund um Spich haben sich viele Dienstleister angesiedelt, auch '
                         'wegen der Nähe zum Flughafen Köln/Bonn. Teppich liegt dort in Büroetagen, Empfangsbereichen und '
                         'Besprechungsräumen.',
                         'Die Stadt ist ein Industriestandort für Kunststoff und Chemie. Wer aus der Halle ins Büro geht, trägt anderen '
                         'Schmutz herein als jemand, der vom Schreibtisch kommt. Auf dem Weg dazwischen bilden sich Laufstraßen, die wir '
                         'gezielt nachreinigen.',
                         'In der Kölner Straße, der Fußgängerzone in Troisdorf-Mitte, sind gepflegte Eingänge für viele Läden wichtig. Ein '
                         'Läufer oder ein Teppich in der Beratungsecke sollte dort frisch aussehen. Das lässt sich auch in kleinem Umfang '
                         'vor Ladenöffnung erledigen.'],
               'ortsmodul': {'titel': 'Teppichbestand in Troisdorf',
                             'zeilen': [('Büros an den Gewerbegebieten',
                                         'Spich und Troisdorf-Mitte, mit Dienstleistern in Etagen mit Teppichboden auf Fluren und im '
                                         'Empfang.'),
                                        ('Industrienahe Büros',
                                         'Verwaltungsteile von Produktionsbetrieben, bei denen Schuhe Staub und Fett aus der Halle '
                                         'hereintragen.'),
                                        ('Läden und Beratung',
                                         'Geschäfte in der Kölner Straße mit Läufern und Teppichbereichen im Eingang.')]},
               'beispiel_titel': 'Beispiel eines Bürogebäudes in Troisdorf',
               'beispiel': {'flaeche': 300,
                            'flecken': 'wenige',
                            'fleck': 'fett',
                            'fleck_hinweis': 'Bei Wegen zwischen Halle und Büro kommen Fett und Öl auf den Teppich. Deshalb beginnt die '
                                             'Karte für Troisdorf damit.',
                            'text': 'Ein Bürogebäude in einem Gewerbegebiet hat auf zwei Etagen zusammen 300 m² Teppichboden, mit nur '
                                    'wenigen Flecken. Wir rechnen mit etwa {std} Stunden Arbeitszeit. Bei dieser Größe teilen wir die '
                                    'Reinigung gern auf zwei Abende.'},
               'fragen_titel': 'Fragen zur Teppichreinigung in Troisdorf',
               'fragen': [('Sind Sie auch für große Büroetagen in Troisdorf zuständig?',
                           'Ja. Bei größeren Flächen teilen wir die Reinigung auf mehrere Abschnitte, damit der Betrieb weiterläuft.'),
                          ('Reinigen Sie in Spich und in der Troisdorfer Fußgängerzone?',
                           'Ja, in beiden Lagen. Liegen mehrere Objekte in Spich und Troisdorf-Mitte, verbinden wir sie auf einen Tag.'),
                          ('Wie kommen Sie nach Troisdorf?',
                           'Über die A3 und die A59. Wir fahren von Rath/Heumar aus ohne Umweg über die Rheinbrücken.'),
                          ('Können Fettflecken aus Betriebsnähe entfernt werden?',
                           'Oft ja, aber alte Fettflecken brauchen mehrere Durchgänge. Ein Restschatten ist möglich, das sagen wir '
                           'vorher.'),
                          ('Lässt sich die Reinigung vor Ladenöffnung legen?',
                           'Ja, für Läden planen wir gern früh. Der Teppich ist nach vier bis sechs Stunden trocken, deshalb beginnen wir '
                           'dann am besten am Vorabend.')],
               'stadtteile': ['Troisdorf-Mitte',
                              'Sieglar',
                              'Spich',
                              'Oberlar',
                              'Friedrich-Wilhelms-Hütte',
                              'Altenrath',
                              'Müllekoven',
                              'Eschmar',
                              'Kriegsdorf'],
               'kontakt_titel': 'Teppichreinigung in Troisdorf anfragen'},
 'wuppertal': {'titel': 'Teppichreinigung Wuppertal: Büros und Treppen',
               'meta': 'Teppichreinigung in Wuppertal für Büros in Elberfeld und Barmen: Sprühextraktion vor Ort, Flecken gezielt '
                       'behandelt. Fleckenkarte und Zeitschätzung.',
               'h1': 'Teppichreinigung in Wuppertal<span>für Büros in den Geschäftshäusern von Elberfeld und Barmen und für Treppen und '
                     'Flure im Altbau.</span>',
               'einstieg': 'Wuppertal erreichen wir aus Köln über die A1. Wir reinigen Teppichböden vor Ort mit Sprühextraktion und '
                           'bündeln Termine, damit die Anfahrt nicht ins Gewicht fällt. Mit der Zeitschätzung unter der Fleckenkarte '
                           'planen Sie Ihre Etagen in Wuppertal vorab.',
               'lokal_titel': 'Teppichböden in den Häusern der Talachse',
               'lokal': ['In Elberfeld und Barmen liegen die meisten Büros, häufig in historischen Geschäftshäusern entlang der Talachse '
                         'und auf mehrere Etagen verteilt. Teppich liegt in Fluren, auf Treppenabsätzen und in Besprechungsräumen.',
                         'Viele der alten Häuser werden Stück für Stück saniert, vom Dachausbau bis zur Kernsanierung. Nach solchen '
                         'Arbeiten setzt sich Staub tief in neue Teppichböden. Eine Sprühextraktion nach dem Umbau holt ihn aus den '
                         'Fasern, bevor er sich festtritt.',
                         'Wuppertal liegt etwas weiter von Köln entfernt, deshalb planen wir hier vor allem regelmäßige und gebündelte '
                         'Einsätze. Haben Sie mehrere Etagen oder mehrere Büros, lohnt sich ein gemeinsamer Termin. Die Wege dazwischen '
                         'sind kurz.'],
               'ortsmodul': {'titel': 'Teppichbestand in Wuppertal',
                             'zeilen': [('Geschäftshäuser in Elberfeld und Barmen',
                                         'Büros über mehrere Etagen, mit Teppich in Fluren, auf Absätzen und in Besprechungsräumen.'),
                                        ('Sanierte Altbauten',
                                         'Nach Dachausbau oder Kernsanierung liegt Bauschmutz im neuen Belag. Eine Nachreinigung ist vor '
                                         'dem Einzug sinnvoll.'),
                                        ('Gästebereiche und Praxen',
                                         'Wartebereiche und Empfänge in Stadtteilen wie Vohwinkel, Ronsdorf oder Cronenberg.')]},
               'beispiel_titel': 'Beispiel einer Bürogruppe in Wuppertal',
               'beispiel': {'flaeche': 160,
                            'flecken': 'viele',
                            'fleck': 'wasserraender',
                            'fleck_hinweis': 'Wasserränder entstehen, wo ein Fleck beim Trocknen Schmutz nach außen zieht. Die Karte für '
                                             'Wuppertal beginnt damit.',
                            'text': 'Ein Geschäftshaus in Elberfeld hat auf drei Etagen zusammen 160 m² Teppichboden, mit Laufstraßen und '
                                    'einigen Flecken. Dafür rechnen wir mit etwa {std} Stunden Arbeitszeit. Weil mehrere Etagen '
                                    'zusammenhängen, ist es ein Termin, nicht drei.'},
               'fragen_titel': 'Fragen zur Teppichreinigung in Wuppertal',
               'fragen': [('Lohnt sich die Anfahrt nach Wuppertal für eine kleine Fläche?',
                           'Besonders bei einzelnen kleinen Flächen bündeln wir Termine, damit die Fahrt nicht den Aufwand bestimmt. Ein '
                           'Anruf klärt, ob ein Sammeltermin in Ihrer Nähe möglich ist.'),
                          ('Reinigen Sie auch Teppich auf Treppen und Absätzen in Altbauten?',
                           'Ja, Treppenteppiche gehören zu unserem Umfang. Wir arbeiten abschnittsweise, damit das Haus begehbar bleibt.'),
                          ('Kommen Sie nach Barmen, Vohwinkel und Ronsdorf?',
                           'Ja, in alle Wuppertaler Stadtteile. Die Fahrt über die A1 planen wir beim Termin gleich mit.'),
                          ('Kann ein Wasserrand wieder verschwinden?',
                           'Oft ja, wenn man den gesamten Bereich bis zur Kante gleichmäßig durchreinigt. Nach einem Wasserschaden sollte '
                           'der Untergrund aber vorher trocken sein.'),
                          ('Reinigen Sie nach einer Sanierung?',
                           'Ja, Teppichböden nach Umbau und Sanierung reinigen wir mit Sprühextraktion. Für Bauschmutz auf Böden und '
                           'Flächen allgemein bieten wir auch eine Bauendreinigung an.')],
               'stadtteile': ['Elberfeld',
                              'Barmen',
                              'Vohwinkel',
                              'Oberbarmen',
                              'Ronsdorf',
                              'Cronenberg',
                              'Langerfeld',
                              'Heckinghausen',
                              'Uellendahl'],
               'kontakt_titel': 'Teppichreinigung in Wuppertal anfragen'}}
