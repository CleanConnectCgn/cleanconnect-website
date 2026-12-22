"""Google-Bewertungen an einer Stelle (Stand 22.12.2026, aus dem Google-Unternehmensprofil gezählt).

Bei neuen Bewertungen hier ANZAHL, FUENF, VIER, SCHNITT und STAND nachziehen, außerdem den Block
#bewertungen in index.html und llms.txt. Danach build.py laufen lassen.
"""
PROFIL = "https://www.google.com/maps?cid=6656574569178855580"
SCHREIBEN = "https://search.google.com/local/writereview?placeid=ChIJJanTFNEpv0cRnPjNeE3nYFw"
ANZAHL = 43
FUENF = 41
VIER = 2
SCHNITT = "5,0"
STAND = "Dezember 2026"
SATZ = (f"Bei Google haben wir {ANZAHL} Bewertungen, {FUENF} mit fünf Sternen und {VIER} mit vier, "
        f"im Schnitt gerundet {SCHNITT} von 5 (Stand {STAND}).")
