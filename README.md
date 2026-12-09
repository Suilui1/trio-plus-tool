# Trio+ Card Tool — backup

Two things, kept apart:

**Read, listen to and export songs** → **[TrioTool](https://github.com/wolfgang071wo/TrioTool)**.
It does this better: all twelve songs straight from `TRIOPLUS.DAT`, every part
as its own WAV, chords and tempo decoded from the file, MIDI, a DAW package,
renaming — with a window, in English and German, and an EXE for Windows.

**Back up the card** → **this tool**. Byte for byte, with a checksum, without
writing. That is the one thing TrioTool does not cover, and it is what counts
before writing to a card with any third-party tool.

## What it does

- **Backs up a card** (`TRIOPLUS.DAT`) byte for byte: a copy plus SHA-256, so it
  can be shown later that the backup is the card.
- Opens a **song file** (`*.tlsd`), shows its structure and exports the audio as
  **WAV** (16 bit, 44.1 kHz, mono) — a small extra.
- **Self-test**: `python3 trio.py --selbsttest SONG.tlsd OUT.wav` presses its own
  buttons (only the file dialog is replaced) and reports whether both worked.

## What it does not do

- Writes nothing to the card, renames nothing.
- No parts, chords, MIDI or DAW packages — that is TrioTool's job.

## Tested on

| System | What was measured |
|---|---|
| macOS 27 | window seen, three sample songs read, WAV written |
| Windows 10, Python 3.12.10, Tk 8.6 | song read (audio at 170,804), WAV 87.3 s, window seen |
| Ubuntu 26.04, Tk 8.6 | song read (audio at 170,804), WAV 87.3 s, window seen |

Self-test on all three: "opened: yes · WAV written: yes", always the same WAV
(7,701,544 bytes).

## Running it

| System | How |
|---|---|
| macOS | double-click `starte-mac.command` (first time: right-click → Open) |
| Windows | double-click `starte-windows.bat` |
| Linux | `./starte-linux.sh` or `python3 trio.py` |

Requires **Python 3.8+** with Tk (included on Windows and macOS; on Linux
install `python3-tk`).

## What is known about the format

Measured on three real songs: the header starts with **`TLFA`**, the audio sits
in blocks of **32,768 bytes**, 16 bit, 44.1 kHz, mono, starting at byte
**170,800** (no overdubs) or **138,032** (with overdubs). A card is **one** file
`TRIOPLUS.DAT`; the manual says **12 songs**, up to **5 parts** each.

For anything beyond that, see TrioTool's documentation (`docs/reference.md`,
`docs/block_a.md`) — the layout is described there.
