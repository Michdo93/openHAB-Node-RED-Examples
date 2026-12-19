#!/usr/bin/env python3
"""Kapitel 5: Regeln des virtuellen Hauses auskommentieren, die Node-RED übernimmt.

Aufruf:  python3 regeln_auskommentieren.py /etc/openhab/rules/virtuelles_haus.rules
Legt vorher eine Sicherung *.rules.bak an. Startwerte und Uhrzeit bleiben in openHAB.
Erneut aufgerufen, ändert das Skript nichts mehr (bereits auskommentierte Regeln bleiben).
"""
import re
import shutil
import sys

BLEIBEN = {"Virtuelles Haus: Startwerte", "Virtuelles Haus: Uhrzeit"}

pfad = sys.argv[1]
text = open(pfad, encoding="utf-8").read()
shutil.copy(pfad, pfad + ".bak")

zeilen = text.split("\n")
neu, i, anzahl = [], 0, 0
while i < len(zeilen):
    m = re.match(r'^rule "(.*)"\s*$', zeilen[i])
    if m and m.group(1) not in BLEIBEN:
        j = i
        while zeilen[j].strip() != "end":
            j += 1
        neu.append(f"/* in Node-RED: {m.group(1)}")
        neu.extend(zeilen[i:j + 1])
        neu.append("*/")
        anzahl += 1
        i = j + 1
    else:
        neu.append(zeilen[i])
        i += 1
open(pfad, "w", encoding="utf-8").write("\n".join(neu))
print(f"{anzahl} Regeln auskommentiert, Sicherung: {pfad}.bak")
