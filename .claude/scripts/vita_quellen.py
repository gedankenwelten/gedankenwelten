#!/usr/bin/env python3
"""vita_quellen.py — warnt, wenn die Biografie einer Vita keine Quelle nennt.

Seit 28.12.2026 (Andreas fragte bei der Vita Ardalan Ibrahim: „woher haben wir die angaben über seine
biographie? wir geben gar keine quellen an“). Für neue Viten ist der Beleg seit 25.10.2026 Pflicht
(→ agents/humboldt.md), beim Modernisieren fehlte die Regel. An dem Tag hatten 209 von 810 Viten in
der Biografie keinen Link auf eine Quelle, fast alle aus der Zeit davor.

Als Quelle zählt ein Weblink oder eine Zeitmarke [▶ 12:34] im Abschnitt „Biografie“. Ein Wikilink auf
unsere eigene Note zählt nicht. Ob der Beleg die Aussage trägt, sieht das Skript nicht; das prüft, wer schreibt.

    python3 .claude/scripts/vita_quellen.py                  # neu oder modernisiert seit STICHTAG (läuft im Sync)
    python3 .claude/scripts/vita_quellen.py --note "<pfad>"  # eine Vita, vor dem Deploy
    python3 .claude/scripts/vita_quellen.py --bestand        # alle ohne Quelle, für die Modernisierung

Nur Warnung: Exit 1 bei Funden, der Sync läuft weiter.
"""
import argparse
import re
import sys
from pathlib import Path

CORTEX = Path(__file__).resolve().parents[2]
VITEN = CORTEX / "content/DenkerVita"
STICHTAG = "2026-12-28"
QUELLE = re.compile(r"\]\(<?https?://|\[▶\s*\d")


def iso(wert):
    wert = wert.strip().strip("\"'")
    m = re.match(r"(\d{2})\.(\d{2})\.(\d{4})", wert)
    return f"{m[3]}-{m[2]}-{m[1]}" if m else wert[:10]


def stand(text):
    """Jüngstes Datum aus date/erstellt/created/modernisiert. Nicht aktualisiert: das gilt auch für kleine Nachträge."""
    kopf = re.match(r"---\n(.*?)\n---", text, re.S)
    if not kopf:
        return ""
    return max((iso(w) for w in re.findall(r"^(?:date|erstellt|created|modernisiert):\s*(\S+)", kopf[1], re.M)), default="")


def biografie(text):
    m = re.search(r"^## Biogra(?:f|ph)ie[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m[1] if m else None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--note")
    ap.add_argument("--bestand", action="store_true")
    a = ap.parse_args()

    pfade = [Path(a.note)] if a.note else sorted(VITEN.glob("*.md"))
    funde = geprueft = 0
    for p in pfade:
        text = p.read_text(encoding="utf-8")
        bio = biografie(text)
        if bio is None:
            if a.note:
                print(f"Kein Abschnitt „## Biografie“: {p.stem}")
                return 1
            continue
        if not (a.note or a.bestand) and stand(text) < STICHTAG:
            continue
        geprueft += 1
        if not QUELLE.search(bio):
            if not funde:
                print("VITEN — Biografie ohne Quelle (Regel → rules/gedankenwelten.md, DenkerVita):")
            funde += 1
            print("  " + p.stem)
    if a.note and not funde:
        print("Biografie nennt Quellen.")
    if a.bestand:
        print(f"{funde} von {geprueft} Viten ohne Quelle in der Biografie")
    return 1 if funde else 0


if __name__ == "__main__":
    sys.exit(main())
