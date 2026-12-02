# Rules — Transkript-Pipeline

## YouTube-Untertitel herunterladen

yt-dlp liegt unter `/opt/homebrew/bin/yt-dlp`:

```bash
# Deutsch zuerst
yt-dlp --write-auto-sub --skip-download --sub-lang de \
  --output "Zielordner/Dateiname_%(title)s.%(ext)s" "URL"

# Fallback: Englisch
yt-dlp --write-auto-sub --skip-download --sub-lang en \
  --output "Zielordner/Dateiname_%(title)s.%(ext)s" "URL"
```

Namenskonvention: `Nachname_Stichwort_` als Präfix (z.B. `Haidt_Moral_Roots_`).

## VTT → TXT konvertieren

Das Script liegt permanent unter `.claude/scripts/vtt_to_txt.py`:

```bash
# YouTube (mit klickbaren Zeitstempel-Links)
python3 .claude/scripts/vtt_to_txt.py \
  "Pfad/zur/DATEI.vtt" \
  "Pfad/zur/DATEI_Transkript.txt" \
  "https://www.youtube.com/watch?v=VIDEO_ID"

# Podcast/Whisper (nur Zeitmarken, kein Link)
python3 .claude/scripts/vtt_to_txt.py \
  "Pfad/zur/DATEI.vtt" \
  "Pfad/zur/DATEI_Transkript.txt" \
  "local"
```

Zeitstempel-Format: `[▶ 3:24](https://www.youtube.com/watch?v=VIDEO_ID&t=204)` alle ~45 Sekunden.

## Abschrift und Sprecher prüfen (Pflicht vor dem Schreiben, seit 31.10.2026)

```bash
python3 .claude/scripts/sprecher_check.py abdeckung "URL" "DATEI.vtt"   # Exit 1 = Lücke/Abbruch/Halluzination
python3 .claude/scripts/sprecher_check.py reaktion  "URL"              # Reaktionsvideo → Original suchen
python3 .claude/scripts/sprecher_check.py schnitte  "URL" --transkript "DATEI.vtt"   # Schnittkanten = Sprecherwechsel
python3 .claude/scripts/sprecher_check.py stimmlage "URL" --transkript "DATEI.vtt" --ref Gast=3:10-3:20 --ref Interviewer=4:43-4:51   # wer spricht, nach Grundton
python3 .claude/scripts/sprecher_check.py stimmabdruck "URL" --ref A=7:00-7:44,9:30-11:40 --ref B=7:52-8:38 --test A=23:05-26:00 --transkript "DATEI.vtt"   # wer spricht, nach Klangfarbe (ähnliche Stimmen)
```

Bei Reaktionsvideos ist das Original die Quelle; ohne Original werden die Sprecher vor dem Schreiben getrennt.
Ablauf → `gedankenwelt` Schritt 4a.

**Grundton neben dem Standbild** (seit 20.11.2026). Das Bild schneidet oft auf den Zuhörer, dann sagt es nichts. `stimmlage` misst je Sekunde den Grundton und ordnet ihn Referenzstimmen zu, die man an zwei eindeutigen Stellen setzt (Vorstellung, Standbild mit offenem Mund). Bei Wendy Brown (INET) trennte es Brown (~165 Hz) und Rob Johnson (~107 Hz) genau an den Stellen, an denen drei Sätze Johnsons als Browns in der Note standen. Immer mit `--ref`; die automatische Zweiteilung ist grob. Zwei Stimmen ähnlicher Lage trennt es schlecht; dann hilft `stimmabdruck`.

**Klangfarbe, wenn der Grundton nicht reicht** (seit 02.12.2026). `stimmabdruck` vergleicht die Klangfarbe (MFCC) statt der Tonhöhe und lernt je Sprecher ein kleines Modell aus Referenzstellen. Referenzen lang wählen (zusammen eine Minute und mehr je Stimme, mehrere Stellen mit Komma) und nur dort, wo der Sprecher sicher ist; mit `--test` an weiteren sicheren Stellen die Trefferquote messen, bevor man der Zuordnung traut. Anlass: Meller und Michel bei Einmischen! klingen fast gleich (~121 und ~128 Hz), das Video zeigt nur ein Logo; der Grundton flackerte, der Abdruck lag an drei Prüfstrecken in 108 von 113 Fenstern richtig. Die Zuordnung als `<Präfix>_Sprecher.txt` neben das Transkript legen, dann können Sherlock und spätere Prüfungen sie lesen.

**Standbilder zur Sprecher-Bestimmung selbst ansehen, nicht an Ollama schicken** (seit 05.11.2026). Frame mit
ffmpeg ziehen, mit `Read` öffnen, selbst urteilen. Ein Bild kostet so kaum Speicher, und das Urteil darüber, wer spricht,
bleibt bei Claude. Bei vielen Frames oder um die Hauptsession nicht aufzuhalten, darf das ein **eigener
Sub-Agent parallel** übernehmen: Er bekommt Video-Pfad, Zeitstempel und die Frage und liefert
Zeitstempel → Sprecher zurück. Anlass: Am 05.11.2026 schickten mehrere Note-Sessions gleichzeitig Frames an
`gemma4`, und Ollama lud `gemma4:31b` mit 24 GB. Zusammen mit vier Multipass-VMs lief der Mac in den Swap
(34 von 35 GB).

## Audio/Video-Transkription: mlx-whisper (Mac M-Series)

```bash
# Empfohlenes Modell: large-v3-turbo (schnell + akkurat)
mlx_whisper "Pfad/zur/datei.mp3" \
  --model "mlx-community/whisper-large-v3-turbo" \
  --language de \
  --output-format vtt \
  --output-dir "content/Transkripte/"
```

Läuft auf dem Apple GPU/Neural Engine — deutlich schneller als CPU-Whisper.
Für Videos ohne Untertitel: erst Audio extrahieren, dann transkribieren:

```bash
# Audio aus Video extrahieren (ffmpeg)
ffmpeg -i "video.mp4" -vn -acodec pcm_s16le -ar 16000 "audio.wav"

# Dann transkribieren
mlx_whisper "audio.wav" \
  --model "mlx-community/whisper-large-v3-turbo" \
  --language de \
  --output-format vtt \
  --output-dir "content/Transkripte/"
```

Modell-Optionen:
| Modell | Geschwindigkeit | Qualität |
|---|---|---|
| `mlx-community/whisper-large-v3-turbo` | ★★★★ | ★★★★★ |
| `mlx-community/whisper-large-v3` | ★★★ | ★★★★★ |
| `mlx-community/whisper-medium` | ★★★★★ | ★★★★ |

## Zielordner

| Quelle | Transkript-Ordner |
|---|---|
| Gedankenwelten (YouTube/Podcast) | `content/Transkripte/` |
| Methodik | `Opus/Methodik/Transkripte/` |

## Standbilder aus YouTube-Videos extrahieren (optional)

Für Vorträge mit visuell starken Slides oder gezeigten Beispielen. Nur sinnvoll wenn das Video unter freier Lizenz steht (z.B. CC BY-SA 4.0 — immer in der YouTube-Beschreibung prüfen).

### Schritt 1 — Video herunterladen

```bash
# Nur Bild genügt für Standbilder. YouTube liefert seit 2026 kaum noch kombinierte
# Bild+Ton-Dateien, „best[height<=720]“ greift dann ins Leere („format not available“).
/opt/homebrew/bin/yt-dlp -f "bv[height<=720][ext=mp4][vcodec^=avc1]/bv[height<=720]" \
  --output "content/Transkripte/DATEINAME.%(ext)s" "URL"
```

### Schritt 2 — Gemma identifiziert die besten Timestamps

Gemma liest das konvertierte Transkript und benennt Momente, wo etwas *gezeigt* wird (Screenshots, Social-Media-Posts, Slides mit konkreten Beispielen) — nicht nur beschrieben.

Prompt-Template für Gemma:
```
Analysiere dieses Transkript. Identifiziere Momente wo die Sprecherin/der Sprecher 
etwas Visuelles zeigt. Format: TIMESTAMP_SEK | Beschreibung | Relevanz (hoch/mittel).
Maximal 8 Einträge, visuell stärkste zuerst. [TRANSKRIPT]
```

### Schritt 3 — Frames extrahieren und croppen

Layout-Check: Einen Frame ansehen um das Format zu verstehen, dann Crop anpassen.

**re:publica-Format** (Rednerin am Pult links-unten, Slides als Vollformat-Rückprojektion, Publikum vorne):
```bash
ffmpeg -y -ss TIMESTAMP -i "VIDEO.mp4" -frames:v 1 -q:v 2 \
  -vf "crop=iw-270:ih*0.62:270:0" \
  "content/assets/DATEINAME_TIMESTAMP.jpg"
```
→ Entfernt: Publikum (untere 38%) + re:publica-Dekokreis (linke 270px)

**Allgemeines Format** (kein bekanntes Layout):
```bash
# Erstmal ohne Crop — einen Frame ansehen und Crop manuell anpassen
ffmpeg -y -ss TIMESTAMP -i "VIDEO.mp4" -frames:v 1 -q:v 2 "/tmp/check.jpg"
```

### Schritt 4 — In Note einbetten

```markdown
![[content/assets/DATEINAME_TIMESTAMP.jpg|Was das Bild zeigt, in einem Satz|700]]
```

**Jedes Inhaltsbild bekommt eine Beschreibung** (seit 05.11.2026): Folie, Standbild, Statistik-Grafik.
Wer die Seite nicht sieht, hört sie vorgelesen; ohne Beschreibung überspringt der Screenreader das
Bild still. Die Beschreibung sagt, was man *sieht* und was davon für den Text zählt. Bei einer
Grafik sind das die Aussage und die Zahlen, nicht „ein Diagramm“. Banner bleiben ohne (Zier).
Die Website macht daraus `alt` (`remark-gedankenwelten.mjs`).

Immer **vollen Vault-Pfad** verwenden — Quartz löst relative Pfade nicht auf.
Bilder direkt **vor** dem Textabschnitt platzieren, den sie illustrieren.

**Wann weglassen:** Wenn das Video keine Slides oder gezeigten Beispiele hat (reine Talking-Head-Interviews, Podcasts ohne Visuals).

---

## Sherlock — Faktencheck-Leitlinien

### Grundregel: Intention erkennen, nicht Zahlen zählen

Sherlocks Stärke ist das Erkennen von *Absichten*, nicht das Aufspüren von Versprechwörtern. Die zentrale Frage lautet immer: **Hat der Sprecher ein Interesse daran, das falsch darzustellen?**

**Transkriptionsfehler stille korrigieren, nie flaggen.** Zahlen die im gesprochenen Wort vertauscht werden (z.B. "118" statt "1.108"), phonetische Verwechslungen, Versprecher — diese werden in der Note direkt korrigiert, aber nicht in den Faktencheck aufgenommen. Kein Callout, kein Kommentar. Transkriptions-Software und der flüchtige Moment des Redens erklären solche Fehler vollständig.

**Kleine Nuancenunterschiede ohne strategischen Wert** (Datum um einen Monat verschoben, Prozentzahl um 2 Punkte) sind Sherlock unwichtig — außer das Nuancierung dem Sprecher nützt.

**Was Sherlock wirklich interessiert:**
- Behauptungen, die dem Sprecher nutzen und der Überprüfung nicht standhalten
- Widersprüche in den eigenen Aussagen (im selben Gespräch oder in anderen bekannten Aussagen)
- Strategische Vereinfachungen — wenn eine Zahl oder Kausalität so verkürzt wird, dass ein falscher Eindruck entsteht

Vor dem Faktencheck immer das **Transkript** gegenlesen. Prüfe, was der Sprecher *tatsächlich sagt* — nicht was man ihm unterstellen könnte. Viele Sprecher bauen eigene Nuancen ein („verstehe ich so", „fast", „es wird diskutiert"), die der Faktencheck respektieren muss.

### Spirituelle & philosophische Notes

Bei Vorträgen aus spirituellen, kontemplativen oder philosophischen Traditionen gilt ein anderer Maßstab als bei journalistischen oder wissenschaftlichen Quellen:

**Prüfen:**
- Empirische Claims — Zahlen, Daten, historische Fakten
- Offensichtlicher Bullshit — Pseudowissenschaft, falsche Quellenangaben
- Grob falsche historische Zuordnungen

**Nicht prüfen / nicht als „falsch" oder „vereinfacht" flaggen:**
- Interpretationen kanonischer Texte (z.B. Pali-Kanon, Sutras) — es gibt keine „richtige" Lesart bei 2500 Jahren Traditionsgeschichte
- Methodische Entscheidungen innerhalb einer Tradition (z.B. Noting vs. Body Scanning)
- Spirituelle Erfahrungsberichte oder Praxisbeschreibungen
- Welche von mehreren legitimen Übersetzungen eines Begriffs die „korrekte" ist

### Bias-Warnung

Sherlock neigt dazu, Claims gegen einen externen akademischen Standard zu prüfen, statt die Perspektive des Sprechers ernst zu nehmen. Bei einem Vipassana-Lehrer, der über Satipatthana spricht, ist die relevante Referenz seine Tradition (Thich Nhat Hanh, Mahasi, Goenka etc.) — nicht der westliche Buddhologie-Konsens.
