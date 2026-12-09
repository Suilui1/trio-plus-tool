# Trio+ Karten-Werkzeug — Vorversion 0.1

Ein kleines Programm für **DigiTech Trio+**-Karten. Es ist eine **Vorversion**:
Sie liest und sichert, sie schreibt nichts auf die Karte.

## Was es kann

- Eine **Song-Datei** (`*.tlsd`) öffnen und ihren Aufbau zeigen: Kennung, Größe,
  Blockzahl, wo der Ton beginnt, wie lang er ist.
- Die Tonspur als **WAV** ausgeben (16 Bit, 44.100 Hz, mono).
- Eine **Karte** (`TRIOPLUS.DAT`) byte-genau **sichern**, mit Prüfsumme.

## Was es nicht kann

- Songs umbenennen, löschen, auf die Karte schreiben. Das Dateiformat ist nur
  teilweise verstanden; ein Fehler daran könnte die Karte unbrauchbar machen.
- Die Spuren einzeln ausgeben (Schlagzeug, Baß, Gitarre). Sie liegen
  verschachtelt; welche Spur welche ist, wissen wir noch nicht.

![Fenster unter Ubuntu](docs/fenster-linux.png)

![Fenster unter Windows](docs/fenster-windows.png)

## Selbsttest

Der Weg »Datei öffnen → WAV ausgeben« läßt sich ohne Maus nachmessen — das
Programm drückt dabei seine eigenen Knöpfe und ersetzt nur den Dateidialog:

```
python3 trio.py --selbsttest SONG.tlsd /tmp/probe.wav
```

Erwartet: »Datei geöffnet: ja« und »WAV geschrieben: ja«. Gemessen auf macOS,
Windows 10 und Ubuntu 26.04 — jedes Mal dieselbe WAV (7.701.544 Bytes).

## Geprüft auf

| System | Was gemessen wurde |
|---|---|
| macOS 27 | Fenster gesehen, drei Beispielsongs gelesen, WAV ausgegeben |
| Windows 10, Python 3.12.10, Tk 8.6 | Song gelesen (Ton ab 170.804), WAV 87,3 s, Fenster baut auf |
| Ubuntu 26.04, Tk 8.6 | Song gelesen (Ton ab 170.804), WAV 87,3 s, Fenster läuft (virtueller Bildschirm) |

Überall dieselben Werte — die Datei wird auf allen drei Systemen gleich gelesen.

## Starten

| System | Aufruf |
|---|---|
| macOS | Doppelklick auf `starte-mac.command` (beim ersten Mal: Rechtsklick → Öffnen) |
| Windows | Doppelklick auf `starte-windows.bat` |
| Linux | `./starte-linux.sh` oder `python3 trio.py` |

Voraussetzung: **Python 3.8 oder neuer** mit Tk (bei Windows und macOS dabei,
unter Linux `python3-tk`).

## Was wir über das Format wissen

Alles an drei echten Songs nachgemessen:

- Der Kopf beginnt mit der Kennung **`TLFA`**.
- Die Tonspur liegt in Blöcken von **32.768 Bytes**, 16 Bit, 44.100 Hz, mono.
- Der Ton beginnt bei **170.800** Bytes (ohne Overdubs) oder **138.032** Bytes
  (mit Overdubs) — das Programm sucht ihn selbst und findet beide Fälle.
- Bei einer ganzen Karte liegt alles in **einer** Datei `TRIOPLUS.DAT` (rund 3 GB).

Die Angaben stammen aus dem öffentlichen Projekt
[giveabit/Trio-Plus-Data](https://github.com/giveabit/Trio-Plus-Data) (2016)
und wurden an seinen Beispieldateien nachgeprüft.

## Rückmeldung — das brauchen wir

Wer einen Trio+ hat, kann uns am meisten helfen mit:

1. **Klingt die ausgegebene WAV-Datei richtig?** (Tempo, Anfang, Ende)
2. **Wie viele Parts hat ein Song** und wie heißen sie im Gerät?
3. Ein **Screenshot der Song-Liste** im alten Trio Manager (falls er noch läuft).
4. Bei einer Sicherung: die **Dateigröße** von `TRIOPLUS.DAT`.

Bitte nichts auf die Karte schreiben, solange die Vorversion getestet wird.

## Was das Handbuch sagt (und was es nicht sagt)

Das offizielle Handbuch (DigiTech, 2022) bestätigt:

- Auf der Karte liegen **Loops, Song-Informationen und Einstellungen**.
- Höchstens **12 Songs** je Karte, jeder mit **bis zu 5 Parts** mit Loops.

Es beschreibt **kein Dateiformat** — deshalb bleibt das Schreiben auf die Karte
außen vor. Handbuch: <https://digitech.com/wp-content/uploads/2022/09/DigiTech_TrioPlus_Manual.pdf>
