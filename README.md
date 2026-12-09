# Trio+ Card Tool — preview 0.1

A small program for **DigiTech Trio+** cards. It is a **preview**: it reads and
backs up, it writes nothing to the card.

## What it does

- Open a **song file** (`*.tlsd`) and show its structure: header ID, size,
  block count, where the audio starts, how long it is.
- Export the audio track as **WAV** (16 bit, 44,100 Hz, mono).
- **Back up** a card (`TRIOPLUS.DAT`) byte for byte, with a checksum.

## What it does not do

- Rename, delete or write songs. The file format is only partly understood;
  a mistake there could ruin the card.
- Separate the tracks (drums, bass, guitar). They are interleaved, and we do not
  yet know which is which.

![Window on Ubuntu](docs/fenster-linux.png)

![Window on Windows](docs/fenster-windows.png)

## Self-test

The path "open file → export WAV" can be measured without a mouse — the program
presses its own buttons and only replaces the file dialog:

```
python3 trio.py --selbsttest SONG.tlsd /tmp/probe.wav
```

Expected: "Datei geöffnet: ja" and "WAV geschrieben: ja". Measured on macOS,
Windows 10 and Ubuntu 26.04 — the same WAV (7,701,544 bytes) every time.

## Tested on

| System | What was measured |
|---|---|
| macOS 27 | window seen, three sample songs read, WAV written |
| Windows 10, Python 3.12.10, Tk 8.6 | song read (audio at 170,804), WAV 87.3 s, window builds |
| Ubuntu 26.04, Tk 8.6 | song read (audio at 170,804), WAV 87.3 s, window runs (virtual display) |

Identical values everywhere — the file is read the same way on all three systems.

## Running it

| System | How |
|---|---|
| macOS | double-click `starte-mac.command` (first time: right-click → Open) |
| Windows | double-click `starte-windows.bat` |
| Linux | `./starte-linux.sh` or `python3 trio.py` |

Requires **Python 3.8+** with Tk (included on Windows and macOS; on Linux
install `python3-tk`).

## What we know about the format

All measured on three real songs:

- The header starts with the ID **`TLFA`**.
- The audio sits in blocks of **32,768 bytes**, 16 bit, 44,100 Hz, mono.
- Audio starts at byte **170,800** (no overdubs) or **138,032** (with
  overdubs) — the program searches for it and finds both cases.
- A whole card is **one** file `TRIOPLUS.DAT` (about 3 GB).

The findings come from the public project
[giveabit/Trio-Plus-Data](https://github.com/giveabit/Trio-Plus-Data) (2016)
and were verified against its sample files.

## Feedback — what we need

If you own a Trio+, you can help most with:

1. **Does the exported WAV sound right?** (tempo, start, end)
2. **How many parts does a song have** and what are they called on the device?
3. A **screenshot of the song list** in the old Trio Manager (if it still runs).
4. For a backup: the **file size** of `TRIOPLUS.DAT`.

Please do not write to the card while the preview is being tested.

## What the manual says (and what it does not)

The official manual (DigiTech, 2022) confirms:

- The card holds **loops, song information and settings**.
- At most **12 songs** per card, each with **up to 5 parts** with loops.

It does **not** describe a file format — which is why writing to the card is out
of scope. Manual: <https://digitech.com/wp-content/uploads/2022/09/DigiTech_TrioPlus_Manual.pdf>
