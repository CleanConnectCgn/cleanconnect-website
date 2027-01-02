#!/usr/bin/env python3
"""Setzt zu jedem Nettopreis den Preis inkl. 19 % MwSt. dazu (Preisangabenverordnung, 02.01.2027).

Privatkunden und Eigentümergemeinschaften müssen den Gesamtpreis sehen. Aus
    32 € netto pro Stunde, mindestens 280 € netto im Monat
wird
    32 € netto (38,08 € inkl. MwSt.) pro Stunde, mindestens 280 € netto (333,20 €) im Monat

- Preise aus der Preisliste (FEST) auf den Cent, Schätzungen und Spannen auf ganze Euro.
- Ein Betrag ohne das Wort „netto“ gilt ebenfalls als Nettopreis. Ausnahmen: Bußgelder, Mindestlohn, fremde Angebote.
- Ein zweiter Lauf ändert nichts, vorhandene Bruttopreise bleiben.
- Steht der Bruttopreis daneben in einem eigenen Feld (Rechner, Tabelle), bekommt das Element data-brutto und wird übersprungen.
- Bearbeitet werden sichtbarer Text und die Antworten im FAQ-Schema. Titel, Beschreibungen und Skripte (Rechner)
  bleiben unberührt, dort steht der Bruttopreis von Hand.

Die Generatoren (standorte/build.py, ads/landingpages.py) rufen ergaenze() beim Schreiben auf.
Von Hand gepflegte Seiten und Ratgeber:  python3 scripts/brutto.py <dateien>
Nur prüfen (Ausgang 1, wenn irgendwo ein Nettopreis allein steht):  python3 scripts/brutto.py --pruefe [dateien]
"""
import html
import pathlib
import re
import sys

MWST = 19
# Preise aus der Preisliste: auf den Cent genau. Alles andere sind Schätzungen, auf ganze Euro.
FEST = {20, 25, 32, 38, 45, 150, 280, 300}

_NUM = r"(?:\d{1,3}(?:\.\d{3})+|\d+)(?:,\d{2})?"
_L = r"(?:\s|&nbsp;|\u00a0|\u202f)*"
_EURO = r"(?:€|&euro;|Euro\b)"
_BIS = r"(?:\s*(?:–|&ndash;|-)\s*|\s+bis(?:\s+zu)?\s+)"
BETRAG = re.compile(
    rf"(?<![\d.,])(?:(?P<a>{_NUM})(?:{_L}{_EURO})?{_BIS}(?P<b>{_NUM})"
    rf"|(?<=zwischen )(?P<a2>{_NUM})(?:{_L}{_EURO})?\s+und\s+(?P<b2>{_NUM})"
    rf"|(?P<c>{_NUM})){_L}(?P<w>{_EURO})(?P<n>(?:\s|</?(?:strong|b|em|small)\b[^>]*>)*netto\b)?")

# Kein eigener Preis: in diesen Sätzen nichts ergänzen
AUSNAHME = re.compile(
    r"Bußgeld|Geldbuße|[Mm]indestlohn|Vergleichsangebot|Ein Angebot über|÷|Umsatz|Budget|Gerüst kostet")
_BLOCK = re.compile(
    r"(</?(?:p|li|ul|ol|td|th|tr|table|thead|tbody|h[1-6]|div|dl|dd|dt|summary|details|section|figure|figcaption|button|"
    r"label|option|select|aside|header|footer|main|nav|form|blockquote|br|title|head|body|html|meta|link|svg|text|g)\b[^>]*>)", re.I)
_TAG = re.compile(r"<[^>]+>")
_SATZENDE = re.compile(r"[.!?]\s+[A-ZÄÖÜ„]")
_SKRIPT = re.compile(r"(<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>|<!--.*?-->)", re.S | re.I)


def _wert(s):
    return float(s.replace(".", "").replace(",", "."))


def cent(n):
    """Bruttobetrag auf den Cent, glatte Beträge ohne Nachkommastellen: 32 -> 38,08 | 300 -> 357"""
    c = (round(n * 100) * (100 + MWST) + 50) // 100
    s = f"{c // 100:,}".replace(",", ".")
    return s if c % 100 == 0 else f"{s},{c % 100:02d}"


def ganz(n):
    """Bruttobetrag auf ganze Euro (kaufmännisch, wie Math.round im Browser): 560 -> 666"""
    return f"{(round(n * 100) * (100 + MWST) + 5000) // 10000:,}".replace(",", ".")


def einzel(n):
    return cent(n) if n in FEST else ganz(n)


def spanne(a, b):
    """(unten, oben) brutto. Nur wenn beide Werte in der Preisliste stehen, auf den Cent."""
    return (cent(a), cent(b)) if a in FEST and b in FEST else (ganz(a), ganz(b))


def spanne_txt(a, b, euro="€"):
    u, o = spanne(a, b)
    return f"{u}–{o} {euro}"


def _schon_da(vor, nach):
    """Steht der Bruttopreis schon dabei, oder ist der Betrag selbst brutto?"""
    n = html.unescape(_TAG.sub(" ", nach[:260]))
    n = re.sub(r"\s+", " ", n).strip()
    v = html.unescape(_TAG.sub(" ", vor[-60:])).rstrip()
    if re.match(r"(?:/ ?\w+\.? |netto |pro \w+ |je \w+ |im Monat |und Monat )*(?:brutto|inkl\.? (?:\d+ % )?MwSt|inklusive (?:\d+ % )?MwSt)", n):
        return True                                            # „29,75 € brutto“, „38,08 € inkl. MwSt.“
    if re.search(r"(?:inkl\.? (?:\d+ % )?MwSt\.?|brutto):?$", v) and not re.match(r"netto", n):
        return True                                            # Feld „inkl. MwSt.“, darunter der Betrag
    if v.endswith("(") and n.startswith(")"):
        return True                                            # „(333,20 €)“ hinter einem Nettopreis
    # Bruttopreis folgt direkt, in Klammern oder in einer eigenen Zeile
    return bool(re.match(rf"(?:[^\d€]{{0,40}})?\(?{_NUM}(?: ?(?:€|Euro))?(?:(?:–| bis ){_NUM})? ?(?:€|Euro)(?: inkl\.? (?:\d+ % )?MwSt|\))", n))


def _segment(s, funde=None):
    """Ein Textblock (auch mit <strong>, <a> …)."""
    aus, pos, letzter = [], 0, None
    for m in BETRAG.finditer(s):
        g = m.groupdict()
        werte = [_wert(g[k]) for k in ("a", "b", "a2", "b2", "c") if g[k]]
        if not any(werte):
            continue                                           # „0 €“
        von = max((x.end() - 1 for x in _SATZENDE.finditer(s, 0, m.start())), default=0)
        ende = _SATZENDE.search(s, m.end())
        satz = s[von:ende.start() + 1 if ende else len(s)]
        if AUSNAHME.search(satz):
            continue
        if _schon_da(s[:m.start()], s[m.end():]):
            letzter = m.end()
            continue
        if funde is not None:
            funde.append(re.sub(r"\s+", " ", html.unescape(_TAG.sub("", satz))).strip())
        if len(werte) == 2:
            strich = "–" if re.search(r"–|&ndash;|\d-\d", m.group(0)) else " bis "
            betrag = strich.join(spanne(*werte))
        else:
            betrag = einzel(werte[0])
        # „inkl. MwSt.“ einmal je Satz, danach genügt der Betrag in der Klammer
        neuer_satz = letzter is None or _SATZENDE.search(_TAG.sub("", s[letzter:m.start()]))
        aus.append(s[pos:m.end()] + f" ({betrag} {m.group('w')}{' inkl. MwSt.' if neuer_satz else ''})")
        pos = letzter = m.end()
    aus.append(s[pos:])
    return "".join(aus)


def text(s):
    """Ein einzelner Satz oder Absatz ohne HTML-Gerüst."""
    return _segment(s)


def ergaenze(seite, funde=None):
    """Ganze HTML-Seite (oder Markdown-Entwurf): Bruttopreise ergänzen, Kopf und Skripte bleiben."""
    teile = _SKRIPT.split(seite)
    for i, t in enumerate(teile):
        if _SKRIPT.fullmatch(t):
            if re.match(r'<script[^>]*application/ld\+json', t, re.I):
                teile[i] = re.sub(r'("text"\s*:\s*")((?:[^"\\]|\\.)*)(")',
                                  lambda m: m.group(1) + _segment(m.group(2), funde) + m.group(3), t)
            continue
        stuecke = _BLOCK.split(t)
        aus = False                                            # Titel oder Element mit data-brutto
        for k, st in enumerate(stuecke):
            if _BLOCK.fullmatch(st):
                aus = bool(re.match(r"<title|<[a-z0-9]+\b[^>]*\sdata-brutto\b", st, re.I))
            elif not aus:
                stuecke[k] = _segment(st, funde)
        teile[i] = "".join(stuecke)
    return "".join(teile)


def main(argv):
    pruefen = "--pruefe" in argv
    wurzel = pathlib.Path(__file__).resolve().parent.parent
    dateien = [pathlib.Path(a) for a in argv if not a.startswith("--")] or sorted(
        p for p in wurzel.rglob("*.html") if not p.relative_to(wurzel).parts[0].startswith((".", "node_modules", "scripts")))
    offen = 0
    for p in dateien:
        alt = p.read_text(encoding="utf-8")
        funde = []
        neu = ergaenze(alt, funde)
        if pruefen:
            offen += len(funde)
            for f in funde:
                print(f"{p}: {f[:200]}")
        elif neu != alt:
            p.write_text(neu, encoding="utf-8")
            print(f"{p}: {len(funde)} Preise ergänzt")
    if pruefen:
        print(f"Nettopreise ohne Bruttopreis: {offen}")
    return 1 if pruefen and offen else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
