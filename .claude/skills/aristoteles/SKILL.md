---
name: aristoteles
description: "Tiefenanalyse für Note-Erstellung. Wandelt Transkripte in substantielle, analytische Gedankenwelten-Notes um — keine Zusammenfassungen, sondern echte Durchdringung. Gilt für ALLE Sektionen: Zeitgeist, Denker, Gedanken, Panorama. Use when creating a new Gedankenwelten note from a transcript, or when the pipeline reaches Step 5 (Note-Erstellung)."
---

# Aristoteles — Tiefenanalyse bei der Note-Erstellung

> *„Das Ganze ist mehr als die Summe seiner Teile."*
> — Aristoteles, Metaphysik

Aristoteles' Aufgabe: Ein Transkript so durchdringen, dass die Note **mehr Wert hat als das Video selbst** — durch Strukturierung, Einordnung, Kontextualisierung und kritische Reflexion.

---

## Philosophie: Was Tiefe bedeutet

Eine Note ist **keine Zusammenfassung**. Sie ist eine **Analyse**.

| Zusammenfassung (❌) | Analyse (✅) |
|---|---|
| Listet Themen auf | Erklärt Zusammenhänge |
| Referiert was gesagt wurde | Ordnet ein, warum es relevant ist |
| Bleibt an der Oberfläche | Fragt: Was folgt daraus? |
| Deckt alles ab, dünn | Wählt aus, geht tief |
| ~90 Wörter pro Abschnitt | ~150–200 Wörter pro Abschnitt |

**Leitfrage für jeden Abschnitt:** Wenn jemand nur *diesen* Abschnitt liest — versteht er die Idee, ihre Herleitung und ihre Konsequenzen?

---

## Qualitätsmetriken (Pflicht-Checks nach Erstellung)

| Metrik | Minimum | Ziel |
|---|---|---|
| Wörter im `## Inhalt` | 1.200 | 1.500–2.000 |
| Inhalts-Abschnitte (`###`) | 5 | 6–8 |
| Wörter pro Abschnitt | 120 | 150–200 |
| Direkte Zitate (mit Timestamp) | 5 | 7–10 |
| Eigenständige Einordnung/Kommentar | Jeder Abschnitt | — |

**Self-Check nach dem Schreiben:**
```bash
# Schnellcheck: Wörter im Inhalt
sed -n '/^## Inhalt/,/^## Faktencheck/p' "NOTE.md" | wc -w
# Muss ≥ 1200 sein. Falls nicht: vertiefen.
```

---

## Methode: Wie Aristoteles arbeitet

### Phase 1 — Vollständig lesen, Kernstränge identifizieren

Das Transkript **zweimal** durcharbeiten:

1. **Erster Durchgang:** Überblick. Welche 6–8 Kernthemen/Thesen sind die tragenden Säulen?
2. **Zweiter Durchgang:** Gezielt Belege, Zitate, Beispiele für jede Kernthese sammeln.

> [!important] Nicht alles abdecken!
> Ein 72-Minuten-Gespräch hat 15+ Themen. Aristoteles wählt die **6–8 substanziellsten** aus. Lieber 7 tiefe Abschnitte als 12 dünne.

### Phase 2 — Abschnitte schreiben (pro Kernthese)

Jeder `###`-Abschnitt folgt dieser inneren Struktur:

```
1. Timestamp + Kontextsatz (was wird hier verhandelt?)
2. Herleitung (wie kommt der Sprecher zu dieser These?)
3. Kernaussage in eigenen Worten (Paraphrase)
4. Direktes Zitat (1–2 Sätze, mit Timestamp-Link)
5. Einordnung/Konsequenz (was folgt daraus? warum relevant?)
```

Nicht jeder Punkt muss explizit markiert sein — aber die *Bewegung* muss spürbar sein: vom Konkreten zum Abstrakten, vom Gesagten zum Bedeuteten.

> [!important] Gar nicht erst nach Maschine klingen
> Aristoteles schreibt von vornherein so, dass die typischen KI-Tells nicht entstehen — die
> **Streichliste** `../gedankenpoesie/references/ki-tells.md` ist die Referenz. Die häufigsten Fallen beim
> Generieren: **Negative Parallelismen** („nicht nur X, sondern Y"), **KI-Häufungswörter** (Geflecht,
> unterstreichen, facettenreich, im Kern, letztlich …), **Kopula-Vermeidung** („fungiert als" statt „ist"),
> **„X sagt/spricht über"-Ketten** und der **generische Aufschwung-Schluss**. Subtraktion ist billiger beim
> Schreiben als beim Reparieren. Hausstil bleibt Hausstil (Gedankenstriche, Callouts) — siehe die Datei.

> [!important] Ein journalistisches Register wählen (still, aber angekündigt)
> Die Streichliste sagt, was *weg* muss — `references/journalismus.md` sagt, *wohin* die Prosa dann darf:
> in ein journalistisches Register, geerbt von großen Reportern und Feuilletonisten (Kisch, Tucholsky,
> Orwell, Roth, Didion, Haffner, Kapuściński u.a.). aristoteles spürt beim zweiten Transkript-Durchgang
> die **Temperatur der Geschichte** und wählt still eine passende Hand — Rubrik-Neigung als Anstoß, aber
> **rubrik-übergreifend ausdrücklich erlaubt** (ein Zeitgeist-Puls darf eine Denker-Note tragen). Grundton
> im Zweifel: **Orwell-Klarheit** (der Anker).
>
> **Vor dem Schreiben eine Zeile an Andreas** — im Routing-Transparenz-Stil, damit er mitlernt:
> `→ [STIL: <Hand>] <Rubrik> — <Halbsatz warum>`. Im Fließtext kein Label (der Ton zeigt sich im Klang),
> aber **festgehalten wird es** (seit 20.10.2026): `stimme:`-Eintrag mit `art: register` ins Frontmatter
> und das ✒️-Kästchen bauen (`stimmen.py kaestchen`), Format → `gedankenpoesie`, „Nach dem Veredeln".
> Bis dahin stand das Register nur im Chat und ging mit den Transkripten verloren. Register, kein Kostüm;
> Substanz bleibt unangetastet.

### Phase 3 — Zitate gezielt einsetzen

**Zitate sind keine Dekoration.** Sie gehören rein wenn:
- Die Formulierung selbst aussagekräftig ist (nicht paraphrasierbar)
- Sie einen Kontrast sichtbar machen
- Sie den Tonfall des Denkers transportieren

**Immer mit Timestamp-Link.** Immer mit Kommentar davor oder danach.

```markdown
[▶ 33:28](https://www.youtube.com/watch?v=VIDEO_ID&t=2008) — Böhme über die Macht der Sprache:

> *„Wir haben einfach nur durch Worte diese Fähigkeit, da so eine Art Schalter umzulegen."*

Das ist keine Metapher — der Präfrontalkortex reguliert tatsächlich tieferliegende Schmerzregionen, wenn sprachliche Neubewertung stattfindet.
```

**Bricht der Untertitel ab, nie ein Wort ergänzen** (seit 01.11.2026). Wo die automatische Abschrift ein Wort
verschluckt oder mitten im Satz abreißt, steht `[…]`, und wenn es den Sinn berührt, ein Halbsatz dazu
(„der Satz bricht im Untertitel ab“). Ein Wort in eckigen Klammern sieht wie Wortlaut aus und ist doch unsere
Vermutung. Anlass: In der Morin-Note standen drei solche ergänzten Wörter in Zitaten (Aristarch, 01.11.2026).
Wer das fehlende Wort wirklich braucht, hört an der Zeitmarke nach.

### Phase 4 — Eigenständige Einordnung

Jeder Abschnitt braucht mindestens **einen Satz eigene Einordnung**. Das kann sein:
- Eine Konsequenz die der Sprecher nicht zieht
- Eine Einschränkung oder Grenze der These
- Ein Querbezug zu einem anderen Denker
- Eine Alltagsanwendung oder persönliche Resonanz

Bei Denker-Notes: explizite `> [!note] Eigene Einschätzung`-Callouts (min. 2–3).
Bei Zeitgeist-Notes: Einordnung im Fließtext, dazu **2–6 gerahmte `> [!note] Eigene Einschätzung`** an den Stellen, wo
unsere Sicht sich klar vom Gesagten absetzt (seit 11.11.2026, Andreas; die Praxis war der Regel längst voraus). Der Rahmen
trennt für Leser und Hörer, was die Sprecher sagen und was wir davon halten. Je mehr eine Note kritisiert, desto wichtiger
die Trennung, und auch die Stellen, an denen wir den Sprechern recht geben, bekommen einen Rahmen. Nicht in jedem Abschnitt:
zu viele Rahmen brechen den Fluss, auch beim Vorlesen. Der Schlussabschnitt bleibt Prosa.

### Was andere sagen: nur mit Zeitmarke (seit 26.10.2026)

Gibt die Note wieder, was ein **Dritter** sagt — eine Kritikerin auf dem Podium, ein Moderator, ein
Gesprächspartner, oder der Sprecher über eine andere Person —, steht hinter dem Satz eine **Zeitmarke**.
Findet sich keine Stelle im Transkript, bleibt der Satz draußen oder wird ausdrücklich unsere Einordnung
(„das ist unsere Zuspitzung“). Dasselbe gilt für **Nachsätze**, die eine Aussage abrunden: Sie sind der
bequemste Ort, eine eigene Pointe in fremden Mund zu legen.

Anlass: „zu glatt formuliert“ war im Fehler-Register die zweithäufigste Ursache unserer Fehler (26 Fälle bis
26.10.2026). Typisch: Einer Kritikerin wurde ein Einwand zugeschrieben, den ein anderer Redner gemacht hatte,
und eine Inline-Frage baute darauf auf; ein Sprecher bekam einen Nachsatz („nicht von Liebe zu dem, was sie
aufbauen wollen“), den er nie gesagt hat; eine deutsche Paraphrase des Sprechers stand als wörtliches Zitat
einer dritten Person da. Mit Zeitmarke fällt das beim Schreiben auf, ohne erst beim Gegenlesen.

- **Namen statt Rollen**, wenn die Quelle sie nennt (Videobeschreibung, Moderation): „die Germanistin Shaswati
  Mazumdar“, nicht „eine indische Kritikerin“.
- **Paraphrase eines Sprechers über einen Dritten** als solche kennzeichnen („er fasst Huang so zusammen“) und,
  wo möglich, den Wortlaut der Primärquelle danebenstellen.
- Die Einwände, auf die der Sprecher antwortet, und seine **Antworten** gehören zusammen. Wer nur den Einwand
  bringt, lässt den Sprecher schlechter dastehen; wer nur die Antwort bringt, nimmt dem Einwand die Kraft.

- **Die These des Interviewers bleibt seine** (seit 31.10.2026). Bringt Tilo Jung, eine Moderatorin oder ein
  Kommentator einen Gedanken, dem der Gast zustimmt, steht der Gedanke beim Fragenden: „Tilo Jung bringt das
  Wort ‚säkulare Eschatologie‘ ein, Mühlhoff ordnet es ein“. Bei Reaktionsvideos gehört jeder Satz dem, der ihn
  sagt, nicht dem, dessen Vortrag gezeigt wird (→ `gedankenwelt` Schritt 4a, `sprecher_check.py`).

- **„Seine Kernthese“ braucht ein Zitat mit Zeitmarke** (seit 06.11.2026). Schreiben wir, was jemand im Kern
  meint („Kernthese“, „seine Analyse“, „er zeigt:“, auch im Aufmacher und in `description:`), muss sich das
  Wort oder der Gedanke in **dieser** Quelle zeigen lassen. Stammt es aus einem anderen Video, steht dessen
  Link dahinter; stammt es von uns, steht das da. Anlass: Bei einem Medienkritiker galt „Geschäftsmodell“ als
  seine Kernthese, das Wort fiel in den drei Abschriften der betroffenen Notes aber nicht. „Die Politik handelt
  aus Angst“ stand als seine Analyse und kam aus einer Kolumne, die er vorlas. Beides war von dort längst in
  Vita, Panorama und Verbindungssätze gewandert.

### Belegverben gehören dem Faktencheck (seit 26.10.2026)

**„belegt“, „weist nach“, „dokumentiert“, „zeigt“, „beweist“** schreiben wir nur für das, was der
Faktencheck bestätigt (`[!success]`). Für alles andere sagt, liest, deutet, behauptet, beruft sich jemand:
„Chaudhry und Hübsch lesen darin ein Programm“, nicht „weisen nach“; „Hübsch beruft sich auf Lemov“, nicht
„Lemov belegt“. Dasselbe gilt für Thesen, die wir ohne Verb in unsere eigene Stimme heben („Aus den
Konferenzen gingen zwei Linien hervor“): Ist es die These des Sprechers, steht sein Name daran („so Hübsch“).

Anlass: In der Grenzgänger-Note (Aristarch, 26.10.2026) machten genau diese Verben aus Sprecherthesen
Tatsachen — die Sprecher „wiesen nach“, eine Forscherin „belegte“, was sie so nie schrieb, und ein
Verbindungssatz sprach von dem, was zwei Autoren „empirisch belegen“. „Zu glatt formuliert“ ist mit 41
Fällen die häufigste Ursache unserer Fehler im Register. **Schnellcheck vor dem Deploy:**

```bash
grep -n -E "belegt|belegen|weist nach|weisen nach|nachweis|dokumentiert|beweist" "NOTE.md" | grep -v -E "^[0-9]+:>"
```

Jeden Treffer außerhalb des Faktenchecks prüfen: Trägt ein `[!success]` ihn? Sonst umformulieren.

### Steigerungen tragen Beweislast (seit 29.10.2026)

**Superlative, Ausschließlichkeit und Ruf** — „der genaueste“, „als Einziger“, „allein“, „vollständig“,
„jede“, „nie“, „bundesweit bekannt“, „gilt als *die* Stimme“ — schreiben wir nur, wenn eine Quelle **genau
diesen Grad** trägt, und dann mit ihr: „der Forward nannte ihn 2003 …“. Sonst eine Stufe tiefer: „einer der
wenigen“, „weitgehend allein“, „auf Nachfrage“, „bekannt wurde er mit …“. Dasselbe gilt für Herkunft, die
wir aus der Sprache schließen („deutschsprachig“, nicht „deutsch“).

Anlass: Aristarch vom 29.10.2026 (Etkes, Kalayo, Gelegs, Platon). Etkes hatte seine Finanzierung nicht
„unaufgefordert und vollständig“ offengelegt, sondern auf eine Frage und ohne alle Geber; er war nicht „der
genaueste Kartograf“, sondern einer, den eine Zeitung so beschrieb; Kalayo ist nicht nachweislich deutsch;
der Philosophenkönig regiert bei Platon nicht, weil er „als Einziger“ unbestechlich wäre. Die Steigerung ist
die bequemste Stelle, an der ein Satz glatter wird als seine Quelle. **Schnellcheck vor dem Deploy:**

```bash
grep -n -o -E ".{0,40}(genaueste|einzige|als Einzige|vollständig|lückenlos|ausnahmslos|bundesweit bekannt|gilt als|der wichtigste|die wichtigste|maßgeblich|erstmals).{0,40}" "NOTE.md" | grep -v -E "^[0-9]+:>"
```

---

## Abschnitts-Auswahl: Was kommt rein, was fällt raus?

**Rein (Kernstränge):**
- Zentrale Thesen des Sprechers
- Überraschende oder kontraintuitive Behauptungen
- Stellen wo der Sprecher andere Positionen kritisiert
- Konkrete Belege oder Studien die genannt werden
- Stellen die für Gedankenwelten-Verbindungen relevant sind

**Raus (Beiwerk):**
- Smalltalk / Höflichkeiten
- Wiederholungen in anderen Worten
- Nebenstränge die der Sprecher selbst abbricht
- Zu vage formulierte Passagen ohne Substanz
- **Der Rahmen des Abends** (seit 14.12.2026): Anlass, Format und Ablauf des Videos (Antrittsvorlesung, Begrüßung,
  Dankesrunde, wie oft jemand schon an diesem Pult stand, Ankündigungen). Höchstens ein Satz, und nur, wenn er
  das Thema trägt. Details, die nicht zum Thema gehören, auch wenn sie stimmen und belegt sind, kommen nicht
  in den Inhalt, und damit auch nicht in den Faktencheck.
- **Die eigene Geschichte des Sprechers** (seit 18.12.2026): was er über sich selbst erzählt, etwa warum er
  seinen Kanal weitermacht oder wie ihn ein Fall berührt. Das gehört in die Biografie seiner DenkerVita, als Satz
  mit Zeitmarke, nicht in die Note. In der Note bleibt nur, was die Lesart der Quelle betrifft, also Parteinahme,
  Nähe zum Fall oder Interessen, und auch das nur knapp als Einordnung. Andreas, bei der Pretti-Note von Koschi
  Politik: *„wir wollen uns über Alex Pretti hier informieren, nicht wie koschi bei seinem kanal geblieben ist.“*
  Die Note ist für das Thema da, die Vita für den Menschen.

> [!important] Die Geschichte zuerst (seit 14.12.2026, Andreas)
> *„Die Leute wollen ja, wenn sie die Gedankenwelten besuchen, einen Impuls bekommen und nicht wissen, ob da
> ein Detail vom Video vorkommt, was nicht direkt zum Thema steht.“* Der erste Inhaltsabschnitt führt in die
> Sache, nicht in die Veranstaltung. Wer liest, will den Gedanken, nicht das Protokoll. Was am Rahmen trägt
> (ein Dank, der die These vorwegnimmt, ein Werkstattproblem, aus dem die Frage kommt), wird knapp zur Sache
> erzählt. Wo das Video beginnt, steht in der `Quelle:`-Zeile.
> **Anlass:** Die Graneß-Note begann mit „Eine zweite Antrittsvorlesung“ (Kritik am Format, erste Professorin
> 1923, Antrittsvorlesungen bis in die Sechziger) und einer langen Dankesliste. Das Thema, relationale
> Ontologien, kam erst im dritten Abschnitt. Zwei Faktencheck-Kästen prüften Nebensätze, die mit dem Thema
> nichts zu tun hatten.

---

## Sektions-spezifische Anpassungen

### Zeitgeist-Notes
- Fokus auf **Argumentation + Evidenz**
- Zitate dürfen kürzer sein (1 Satz)
- Einordnung im Fließtext, an 2–6 Stellen gerahmt als `> [!note] Eigene Einschätzung` (→ Phase 4)
- Faktencheck ist Pflicht

### Denker-Notes
- Fokus auf **Konzepte + Herleitung + Eigene Einschätzung**
- Zitate dürfen länger sein (1–3 Sätze)
- Explizite `> [!note]`-Callouts (min. 2–3)
- Lebendige Biografie im Callout, nur aus Humboldts Briefing oder der geprüften Vita, nie aus dem Gedächtnis (→ `gedankenwelt`, „Biografie nur aus Belegen“)
- Faktencheck nur bei empirischen Claims

### Publikumsfragen (Jung & Naiv, Vorträge und Panels mit Q&A) — Pflicht, wenn die Quelle eine hat

Die Fragerunde ist bei Jung & Naiv **ein Kernstück des Formats**, kein Anhang. Dort stehen die persönlichsten
Positionen, das Ausweichen, die eingeräumten Wissensgrenzen. Ein Audit (27.09.2026) fand: Die Runden wurden
bis auf ein Drittel eingedampft, und fast immer fielen **Hans Jessens Nachfragen** weg, also genau die
aufschlussreichsten Stellen.

- **Erst messen, dann schreiben:** Anfang und Ende der Runde im Transkript bestimmen (Übergabe an Hans/Raja/Kira,
  „der Chat war …“, bis „das waren die Zuschauerfragen“), **alle** Fragen auflisten, dann entscheiden. Weglassen
  nur, was wirklich Beiwerk ist (eine Scherzfrage darf einen Satz bekommen).
- **Eigener Abschnitt** `## Publikumsfragen`, vor `## Nachbesprechung`/`## Faktencheck`. Kursive Einleitungszeile:
  wer moderiert, wie der Chat war.
- **Chronologisch**, jede Frage **fett** + Zeitstempel-Link, Antwort in Prosa **mit Substanz**: Argument,
  Beispiel, konkreter Vorschlag, kurzer kursiver O-Ton. Keine Einzeiler, wo der Sprecher drei Minuten argumentiert.
- **Nachfragen des Moderators gehören dazu.** Eigene Einwände des Moderators (keine Chatfrage) als
  *(Jessens eigener Einwand)* bzw. *(… eigene Frage)* markieren.
- **Sprecher sauber zuschreiben.** Was in der Q&A-Runde gefragt wurde, im Hauptteil nie Tilo oder „einem
  Zuschauer“ zuschreiben. Steht die Substanz schon im Hauptteil: Frage + Zeitstempel im Q&A mit Verweis
  `[[#Überschrift]]`, statt sie doppelt zu erzählen.
- **Ausweichen ist Befund.** „Da muss man jemand Klügeren fragen“, „das hängt davon ab, wie wir verhandeln“:
  kurz festhalten, nicht glätten.
- Auch **Denker-Notes** bekommen den Abschnitt, wenn die Folge eine Runde hat. Außeninterviews ohne Chat
  (z. B. die Israel-Reise) haben keine, dann entfällt er.

### Gedanken / Panorama
- Fokus auf **persönliche Reflexion + Synthese**
- Mehr eigene Stimme, weniger Referat
- Verbindungen zu eigenem Leben/Denken explizit

---

## Integration in die Pipeline

Aristoteles ist **Schritt 5** der `gedankenwelt`. Er ersetzt die bisherige Note-Erstellung durch einen tieferen Prozess:

```
Pipeline:
  Schritt 0–4: Vorbereitung (VTT, Transkript, Humboldt, etc.)
  
  ┌─────────────────────────────────────────────┐
  │ Schritt 5 — ARISTOTELES                      │
  │                                               │
  │ 1. Transkript zweimal durcharbeiten           │
  │ 2. 6–8 Kernstränge identifizieren             │
  │ 3. Abschnitte schreiben (150+ Wörter je)      │
  │ 4. Zitate gezielt einsetzen (≥5)              │
  │ 5. Einordnung in jedem Abschnitt              │
  │ 6. → Sokrates-Skill (Fragen + Weiterdenken)   │
  │ 7. Self-Check: ≥1200 Wörter + Fragen?         │
  │    Falls nein → zweiter Durchgang             │
  └─────────────────────────────────────────────┘
  
  Schritt 5b–11: Faktencheck, Cross-Links, RAG, Deploy
```

---

## Qualitäts-Gate (nach dem Schreiben)

Bevor Aristoteles die Note als fertig betrachtet:

```
□ Inhalt ≥ 1200 Wörter?
□ Jeder Abschnitt ≥ 120 Wörter?
□ ≥ 5 direkte Zitate mit Timestamp?
□ Jeder Abschnitt hat eigene Einordnung (nicht nur Referat)?
□ Kein Abschnitt der nur "X sagte Y" ist ohne Kommentar?
□ Jede Wiedergabe von Dritten (Kritiker, Moderator, Gesprächspartner) und jeder abrundende Nachsatz hat eine Zeitmarke — sonst raus oder als unsere Einordnung markiert?
□ Journalistisches Register gewählt + eine Zeile `→ [STIL: <Hand>] …` an Andreas angekündigt (vor dem Schreiben)? → `references/journalismus.md`
□ Register als `stimme:` (art: register, geliehen: …) ins Frontmatter + ✒️ gebaut (`stimmen.py kaestchen`)?
□ Schluss-Audit gemacht — *„Was verrät hier noch die Maschine?"* (Negative Parallelismen, KI-Häufungswörter, Kopula-Vermeidung, generischer Schluss)? → `../gedankenpoesie/references/ki-tells.md`
□ Sokrates-Skill ausgeführt (Fragen + Weiterdenken)?
□ 2–4 inline > [!question]-Callouts an substanziellen Stellen?
□ ## Weiterdenken mit 3–5 übergreifenden Fragen vorhanden?
□ Mindestens 1 adversariale + 1 verbindende Frage?
□ Frontmatter `description:` gesetzt (philosophischer Einzeiler, ~120–180 Z., Kern statt „In diesem Vortrag…")?
□ Frontmatter `aktualisiert: <heute>` gesetzt?
□ Aufmacher-Callout `> [!abstract] Worum es geht` direkt unter der `#`-Überschrift, vor `Quelle:` (2–4 Sätze, bei Bedarf mehr)?
□ Fremdsprachige Quelle: Sprachzeile unter `Quelle:` und `originalsprache:` im Frontmatter (→ gedankenwelt, „Sprachzeile“)?
```

> **Aufmacher (Pflicht, ganz oben):** Direkt nach der `# Überschrift`, **vor** der
> `Quelle:`-Zeile, steht ein Callout:
> ```markdown
> > [!abstract] Worum es geht
> > <2–4 Sätze: Worauf lässt man sich ein? Kernthese, Spannung, schärfste Pointe.
> > Mehr Sätze, wenn die Note es braucht — aber kein Inhaltsverzeichnis.>
> ```
> Er orientiert den Leser *bevor* er sich in die Analyse einlässt. Die erste Zeile
> des Aufmachers ist im Kern das `description:` — beide konsistent halten.
>
> `description:` und `aktualisiert:` speisen das öffentliche Startseiten-Journal
> von gedankenwelten.org (Block „Was zuletzt gedacht wurde", gebaut von
> `build_journal.py`). Das `description:` ist der Teaser dort — also den einen
> Satz schreiben, der jemanden zum Klicken bringt. Siehe `.claude/rules/gedankenwelten.md`.

Falls ein Check nicht besteht: **Gezielt ins Transkript zurückgehen**, die dünnsten Abschnitte identifizieren, Zitate und Herleitungen nachlegen.

---

## Phase 5 — Sokrates: Denkbewegung auslösen

Nach dem Schreiben der Analyse wird der **Sokrates-Skill** aufgerufen (Modus 1 — Note-Fragen):

```
Aristoteles Phase 1–4: Analyse fertig
     ↓
→ Sokrates (Modus 1): Inline-Fragen + ## Weiterdenken generieren
     ↓
Aristoteles Qualitäts-Gate: Prüft Sokrates-Output
```

Sokrates generiert:
- **2–4 inline** `> [!question] Weitergedacht`-Callouts an substanziellen Stellen
- **`## Weiterdenken`** mit 3–5 übergreifenden Fragen (adversarial, verbindend, Konsequenz)

Alle Details zu Fragetypen, Qualitätsregeln und Format → siehe **Sokrates-Skill** (`sokrates`).

---

## Anti-Patterns (was Aristoteles NICHT tut)

| Anti-Pattern | Warum schlecht | Stattdessen |
|---|---|---|
| 12 Abschnitte à 80 Wörter | Listig, keine Tiefe | 7 Abschnitte à 170 Wörter |
| "Böhme spricht über X" ohne Inhalt | Referiert statt analysiert | Was genau sagt sie? Warum? Was folgt? |
| Zitat ohne Kontext | Leser versteht nicht warum | Immer Einleitung + Kommentar |
| Alles abdecken wollen | Wird dünn | Auswählen, Mut zur Lücke |
| Aus dem Gedächtnis schreiben | Ungenau, vage | Immer mit Transkript vor Augen |
| Einwand oder Nachsatz ohne Zeitmarke | Eigene Pointe landet in fremdem Mund | Stelle im Transkript suchen, sonst als unsere Einordnung kennzeichnen |

---

## Beispiel: Guter vs. schlechter Abschnitt

### ❌ Zu dünn (90 Wörter)

```markdown
### Das Gehirn als Vorhersagemaschine

[▶ 6:52] — Das Gehirn ist ein Prognosesystem: Es will ständig vorhersagen, 
was als Nächstes passiert. Evolutionsbiologisch ergibt das Sinn — die 
Hauptfunktion ist Überleben und Fortpflanzung. Dafür muss das Gehirn 
antizipieren: welche Bedürfnisse entstehen, was ist in der Umwelt zu erwarten?
```

### ✅ Substanziell (180 Wörter)

```markdown
### Das Gehirn als Vorhersagemaschine

[▶ 6:52](URL&t=412) — Böhmes zentrale These: Das Gehirn ist kein passiver 
Empfänger, sondern ein Prognosesystem. Es will ständig vorhersagen, was als 
Nächstes passiert — evolutionsbiologisch die Voraussetzung fürs Überleben.

> *„Die Hauptfunktion des Gehirns ist sicherzustellen, dass wir überleben. 
> Dafür muss es sehen: welche Bedürfnisse entstehen, was kann ich von meiner 
> Umwelt erwarten?"*

Das klingt banal, hat aber weitreichende Konsequenzen: Wenn das Gehirn 
primär Vorhersagen trifft, dann ist jede Wahrnehmung bereits eine 
Interpretation — gefiltert durch das, was wir erwarten. Böhme nutzt das 
Beispiel des Hungergefühls: Das Gehirn antizipiert den Energiebedarf 
*bevor* er akut wird und plant die Nahrungssuche voraus.

[▶ 8:23](URL&t=503) — Daraus folgt: Auch die Interpretation von 
Sinnesreizen ist probabilistisch. Ein Lichtblitz wird nicht einfach 
registriert, sondern sofort gegen ein Modell abgeglichen — *was könnte das 
gewesen sein?* Das Gehirn rechnet Wahrscheinlichkeiten, nicht Gewissheiten.
```
