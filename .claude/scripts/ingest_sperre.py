"""Sperre für alles, was den Embed-Server für die Gedankenwelten belegt: immer nur ein Ingest zur Zeit.

Seit 22.12.2026. Vorher sahen die Worker per `ps` nach, ob gerade jemand ingestiert. Zwischen zwei Dateien sieht
die Leitung aber frei aus, und dann liefen zwei gleichzeitig. Die Sperre hält über den ganzen Lauf und löst sich
von selbst, wenn der Prozess endet, auch bei Absturz oder Strg-C.

    from ingest_sperre import nur_einer
    nur_einer("was ich tue")        # wartet, bis frei ist; gilt bis zum Ende des Prozesses
"""
import fcntl
import os
import sys
import time

DATEI = os.environ.get("CORTEX_INGEST_SPERRE_DATEI", os.path.expanduser("~/.cache/cortex-ingest.lock"))
_griff = None


def nur_einer(was: str) -> None:
    global _griff
    if _griff or os.environ.get("CORTEX_INGEST_SPERRE") == "gehalten":   # schon unsere (oder die des Elternprozesses)
        return
    os.makedirs(os.path.dirname(DATEI), exist_ok=True)
    f = open(DATEI, "a+", encoding="utf-8")
    start = time.time()
    gemeldet = 0.0
    while True:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
            break
        except BlockingIOError:
            if time.time() - gemeldet > 60:
                f.seek(0)
                print(f"⏳ Ingest belegt durch: {f.read().strip() or 'unbekannt'}. Warte …", flush=True)
                gemeldet = time.time()
            time.sleep(1)
    f.seek(0)
    f.truncate()
    f.write(f"{was} · PID {os.getpid()} · seit {time.strftime('%H:%M:%S')}\n")
    f.flush()
    _griff = f
    os.environ["CORTEX_INGEST_SPERRE"] = "gehalten"
    if gemeldet:
        print(f"✓ frei nach {time.time() - start:.0f} s", flush=True)


if __name__ == "__main__":
    sys.exit(__doc__)
