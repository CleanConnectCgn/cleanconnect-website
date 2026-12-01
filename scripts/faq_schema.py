"""Gleicht das FAQPage-Schema der Köln-Hauptseiten mit den sichtbaren Fragen ab.

Google und KI-Suchen erwarten, dass Frage und Antwort im JSON-LD wörtlich dem sichtbaren Text
entsprechen. Quelle sind die <details>-Blöcke im Abschnitt id="fragen". Nach jeder Textänderung
an einer FAQ einfach erneut ausführen:  python3 scripts/faq_schema.py
"""
import html, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEITEN = ['praxisreinigung-koeln.html', 'unterhaltsreinigung-koeln.html', 'bueroreinigung-koeln.html',
          'treppenhausreinigung-koeln.html', 'winterdienst-koeln.html', 'hausmeisterservice-koeln.html']
# Einsatzgebiet wie in llms.txt und standorte.html (Winterdienst bleibt bei Köln, Satzung gilt nur dort)
ORTE = ['Köln', 'Leverkusen', 'Bergisch Gladbach', 'Pulheim', 'Frechen', 'Hürth', 'Brühl', 'Wesseling',
        'Troisdorf', 'Bergheim']


def text(fragment):
    t = re.sub(r'<br\s*/?>', ' ', fragment)
    t = re.sub(r'</p>\s*<p[^>]*>', ' ', t)
    t = re.sub(r'<[^>]+>', '', t)
    return re.sub(r'\s+', ' ', html.unescape(t)).strip()


def fragen(seite):
    abschnitt = re.search(r'<section[^>]*id="fragen".*?</section>', seite, re.S).group(0)
    return [(text(q), text(a)) for q, a in
            re.findall(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>', abschnitt, re.S)]


def main():
    geaendert = 0
    for name in SEITEN:
        pfad = ROOT / name
        seite = pfad.read_text(encoding='utf-8')
        m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', seite, re.S)
        daten = json.loads(m.group(2))
        knoten = daten['@graph'] if '@graph' in daten else [daten]
        liste = fragen(seite)
        for k in knoten:
            if k.get('@type') == 'FAQPage':
                k['mainEntity'] = [{'@type': 'Question', 'name': q,
                                    'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in liste]
            if k.get('@type') == 'Service' and name != 'winterdienst-koeln.html':
                k['areaServed'] = [{'@type': 'City', 'name': o} for o in ORTE]
        neu = json.dumps(daten, ensure_ascii=False, indent=2)
        neu_seite = seite[:m.start(2)] + '\n' + neu + '\n' + seite[m.end(2):]
        if neu_seite != seite:
            pfad.write_text(neu_seite, encoding='utf-8'); geaendert += 1
        print(f'{name}: {len(liste)} Fragen im Schema')
    return geaendert


if __name__ == '__main__':
    main()
