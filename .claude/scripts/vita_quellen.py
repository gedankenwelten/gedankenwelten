#!/usr/bin/env python3
"""vita_quellen.py — warnt, wenn ein Absatz der Biografie einer Vita keine Quelle nennt.

Seit 28.12.2026 (Andreas fragte bei der Vita Ardalan Ibrahim: „woher haben wir die angaben über seine
biographie? wir geben gar keine quellen an“). Für neue Viten ist der Beleg seit 25.10.2026 Pflicht
(→ agents/humboldt.md), beim Modernisieren fehlte die Regel. An dem Tag hatten 209 von 810 Viten in
der Biografie keinen Link auf eine Quelle, fast alle aus der Zeit davor.

Am selben Tag umgestellt auf jeden Absatz (Andreas: „gerne“). Vorher genügte eine Quelle irgendwo in der Biografie, und
die Vita Boese ging mit zwei von drei unbelegten Absätzen durch. Beim Nachlesen fanden sich in allen vier Viten der
ARD-Korrespondentinnen Fehler, vier Tage nach dem Anlegen.

Nicht mitgezählt werden Überschriften, Bilder, ganz kursive Zeilen (Herkunft, Hinweise) und reine Verweise auf eigene
Notes. Ein Zitatblock gehört zum Absatz davor, eine Liste ebenso, wenn der mit Doppelpunkt endet; sonst zählt jeder
Listenpunkt wie ein Absatz.

Als Quelle zählt ein Weblink oder eine Zeitmarke [▶ 12:34] im Abschnitt „Biografie“. Ein Wikilink auf
unsere eigene Note zählt nicht. Ob der Beleg die Aussage trägt, sieht das Skript nicht; das prüft, wer schreibt.

    python3 .claude/scripts/vita_quellen.py                  # neu oder modernisiert seit STICHTAG (läuft im Sync)
    python3 .claude/scripts/vita_quellen.py --note "<pfad>"  # eine Vita, vor dem Deploy
    python3 .claude/scripts/vita_quellen.py --bestand        # alle ganz ohne Quelle, für die Modernisierung

Nur Warnung: Exit 1 bei Funden, der Sync läuft weiter.
"""
import argparse
import re
import sys
from pathlib import Path

CORTEX = Path(__file__).resolve().parents[2]
VITEN = CORTEX / "content/DenkerVita"
STICHTAG = "2026-12-28"
PUNKT = r"(?:[-*+]|\d+\.) "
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


def absaetze(bio):
    """Die Absätze, die eine Quelle brauchen. Zitatblöcke und angekündigte Listen hängen am Absatz davor."""
    bio = re.sub(r"<!--.*?-->|<details>.*?</details>", "", bio, flags=re.S)
    bio = re.sub(r"^#+ .*$|^---+\s*$", "\n", bio, flags=re.M)  # auch, wenn die Leerzeile danach fehlt
    liste = []
    for block in (b.strip() for b in re.split(r"\n\s*\n", bio)):
        if not block or block.startswith(("![", "→")):
            continue
        ist_liste = re.match(PUNKT, block)
        if liste and (block.startswith(">") or ist_liste and liste[-1].rstrip("*_ ").endswith(":")):
            liste[-1] += "\n" + block
        elif re.fullmatch(r"\*(?!\*).*(?<!\*)\*|_.*_|\*\*[^*\n]+\*\*", block, re.S):
            continue  # Herkunftszeile, Hinweis oder fette Zwischenüberschrift
        elif ist_liste:
            liste += [x.strip() for x in re.split(r"^(?=" + PUNKT + ")", block, flags=re.M) if x.strip()]
        else:
            liste.append(block)
    return liste


def anfang(absatz, laenge=70):
    t = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", absatz)
    t = " ".join(re.sub(r"[*_>#]", "", t).split())
    return t if len(t) <= laenge else t[:laenge].rsplit(" ", 1)[0] + " …"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--note")
    ap.add_argument("--bestand", action="store_true")
    a = ap.parse_args()

    pfade = [Path(a.note)] if a.note else sorted(VITEN.glob("*.md"))
    funde = geprueft = luecken = 0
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
        alle = absaetze(bio)
        ohne = [x for x in alle if not QUELLE.search(x)]
        if not ohne:
            continue
        if a.bestand and QUELLE.search(bio):
            luecken += 1  # nur zählen, sonst wird die Liste unlesbar
            continue
        if not funde:
            print("VITEN — Biografie ohne Quelle (Regel → rules/gedankenwelten.md, DenkerVita):")
        funde += 1
        if a.bestand:
            print("  " + p.stem)
            continue
        print(f"  {p.stem}: {len(ohne)} von {len(alle)} Absätzen")
        for x in ohne:
            print(f"      „{anfang(x)}“")
    if a.note and not funde:
        print(f"Jeder Absatz der Biografie nennt eine Quelle ({len(alle)}).")
    if a.bestand:
        print(f"{funde} von {geprueft} Viten ohne Quelle in der Biografie, {luecken} weitere mit einzelnen Absätzen ohne Quelle")
    return 1 if funde else 0


if __name__ == "__main__":
    sys.exit(main())
