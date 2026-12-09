# Trio+ Karten-Werkzeug — Sicherung

Zwei Dinge, klar getrennt:

**Songs lesen, anhören, exportieren** → **[TrioTool](https://github.com/wolfgang071wo/TrioTool)**.
Das kann es besser: alle zwölf Songs direkt aus `TRIOPLUS.DAT`, jeden Part
einzeln als WAV, Akkorde und Tempo aus der Datei, MIDI, ein Paket für die DAW,
Umbenennen — mit Fenster, auf Deutsch und Englisch, für Windows als EXE.

**Die Karte sichern** → **dieses Werkzeug**. Byte-genau, mit Prüfsumme, ohne
Schreiben. Das ist der eine Punkt, den TrioTool nicht abdeckt, und der vor dem
ersten Schreiben mit einem fremden Werkzeug zählt.

## Was es kann

- Eine **Karte** (`TRIOPLUS.DAT`) byte-genau **sichern**: Kopie plus SHA-256,
  damit sich später nachweisen läßt, daß die Sicherung die Karte ist.
- Eine **Song-Datei** (`*.tlsd`) öffnen und ihren Aufbau zeigen; die Tonspur als
  **WAV** ausgeben (16 Bit, 44,1 kHz, mono) — als kleine Zugabe.
- **Selbsttest**: `python3 trio.py --selbsttest SONG.tlsd ZIEL.wav` drückt die
  eigenen Knöpfe (nur der Dateidialog wird ersetzt) und meldet, ob beides ging.

## Was es nicht kann

- Nichts auf die Karte schreiben, nichts umbenennen.
- Parts, Akkorde, MIDI, DAW-Pakete — dafür ist TrioTool da.

## Geprüft auf

| System | Was gemessen wurde |
|---|---|
| macOS 27 | Fenster gesehen, drei Beispielsongs gelesen, WAV ausgegeben |
| Windows 10, Python 3.12.10, Tk 8.6 | Song gelesen (Ton ab 170.804), WAV 87,3 s, Fenster gesehen |
| Ubuntu 26.04, Tk 8.6 | Song gelesen (Ton ab 170.804), WAV 87,3 s, Fenster gesehen |

Selbsttest auf allen drei: »Datei geöffnet: ja · WAV geschrieben: ja« und jedes
Mal dieselbe WAV (7.701.544 Bytes).

## Starten

| System | Aufruf |
|---|---|
| macOS | Doppelklick auf `starte-mac.command` (beim ersten Mal: Rechtsklick → Öffnen) |
| Windows | Doppelklick auf `starte-windows.bat` |
| Linux | `./starte-linux.sh` oder `python3 trio.py` |

Voraussetzung: **Python 3.8 oder neuer** mit Tk (bei Windows und macOS dabei,
unter Linux `python3-tk`).

## Was wir über das Format wissen

An drei echten Songs nachgemessen: Der Kopf beginnt mit **`TLFA`**, die Tonspur
liegt in Blöcken von **32.768 Bytes**, 16 Bit, 44,1 kHz, mono; sie beginnt bei
**170.800** Bytes (ohne Overdubs) oder **138.032** Bytes (mit Overdubs). Eine
Karte ist **eine** Datei `TRIOPLUS.DAT`; das Handbuch nennt **12 Songs** mit je
bis zu **5 Parts**.

Für alles darüber hinaus lohnt der Blick in TrioTools Dokumentation
(`docs/reference.md`, `docs/block_a.md`) — dort ist der Aufbau beschrieben.
