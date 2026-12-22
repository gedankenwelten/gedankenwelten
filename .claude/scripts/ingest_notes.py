#!/usr/bin/env python3
"""Notes in die Suche einlesen (Qdrant, Collection gedankenwelten): der eine Weg für alle.

    python3 .claude/scripts/ingest_notes.py "content/Denker/X.md" ["…" …]
    python3 .claude/scripts/ingest_notes.py --liste dateien.txt        # ein Pfad je Zeile

Wartet, bis kein anderer Ingest läuft (ingest_sperre.py), liest eine Datei nach der anderen ein, wiederholt
Fehlschläge am Ende einmal und nennt, was übrig bleibt. Exit 1 = mindestens eine Datei ist NICHT drin.
Bei mehr als einer Handvoll Dateien im Hintergrund starten: eine große Note braucht Minuten, das Warten kommt dazu.
"""
import json
import os
import pathlib
import sys
import unicodedata
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ingest_sperre import nur_einer  # noqa: E402

URL = os.environ.get("CORTEX_INGEST_URL", "<dein-rag-server>/webhook/ingest-gedankenwelten")
WURZEL = pathlib.Path(__file__).resolve().parents[2]
ZEIT = 420   # Sekunden je Datei; große Notes brauchen Minuten


def pfad(roh: str):
    """→ (Pfad im Vault, Datei) oder Fehlertext. Nur Notes unter Gedankenwelten/, keine Transkripte."""
    for basis in (pathlib.Path.cwd(), WURZEL, WURZEL / "Gedankenwelten"):
        p = pathlib.Path(os.path.abspath(basis / roh))
        if p.is_file():
            break
    else:
        return None, "nicht gefunden"
    try:
        rel = p.relative_to(WURZEL).as_posix()
    except ValueError:
        return None, "liegt nicht im Cortex"
    if not rel.startswith("Gedankenwelten/") or rel.startswith("content/Transkripte/") or p.suffix != ".md":
        return None, "keine Note unter Gedankenwelten/"
    return unicodedata.normalize("NFC", rel), p


def einlesen(rel: str, p: pathlib.Path):
    daten = json.dumps({"path": rel, "content": p.read_text(encoding="utf-8"), "media_type": "text"}).encode()
    req = urllib.request.Request(URL, data=daten, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=ZEIT) as r:
            roh = r.read().decode("utf-8", "replace")
        d = json.loads(roh) if roh.strip() else {}
        d = d[0] if isinstance(d, list) and d else d
        n = d.get("chunks_ingested") if isinstance(d, dict) else None
        if isinstance(d, dict) and d.get("status", "ok") == "ok" and n:
            return True, f"{n} Abschnitte"
        return False, roh[:160] or "leere Antwort"
    except Exception as e:  # noqa: BLE001
        return False, f"{type(e).__name__}: {e}"[:160]


def main() -> int:
    args = sys.argv[1:]
    if args[:1] == ["--liste"] and len(args) == 2:
        args = [z.strip() for z in open(args[1], encoding="utf-8") if z.strip()]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if args else 2
    arbeit, schlecht = {}, []
    for a in args:
        rel, p = pfad(a)
        if rel:
            arbeit[rel] = p
        else:
            schlecht.append((a, p))
    if arbeit:
        nur_einer(f"{len(arbeit)} Notes ({next(iter(arbeit))})")
    offen = list(arbeit)
    for runde in (1, 2):
        rest = []
        for i, rel in enumerate(offen, 1):
            ok, text = einlesen(rel, arbeit[rel])
            print(f"  {'✓' if ok else '✗'} {i}/{len(offen)} {rel} → {text}", flush=True)
            if not ok:
                rest.append((rel, text))
        offen = [r for r, _ in rest]
        if not rest:
            break
        if runde == 1:
            print(f"↻ {len(rest)} noch einmal", flush=True)
    schlecht += rest if arbeit else []
    if schlecht:
        print(f"\n✗ NICHT eingelesen ({len(schlecht)}):", *(f"  {a}: {t}" for a, t in schlecht), sep="\n")
        return 1
    print(f"✓ alle {len(arbeit)} eingelesen")
    return 0


if __name__ == "__main__":
    sys.exit(main())
