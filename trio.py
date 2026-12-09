#!/usr/bin/env python3
"""Trio+ Karten-Werkzeug — Vorversion zum Testen mit einem echten Trio+.

Was es kann (und was nicht):

  KANN   eine Song-Datei des Trio+ (*.tlsd) öffnen, ihren Aufbau zeigen und
         die Tonspur als WAV ausgeben (16 Bit, 44,1 kHz, mono)
  KANN   eine Karte (TRIOPLUS.DAT) byte-genau sichern und die Kopie prüfen
  KANN NICHT  Songs umbenennen, löschen oder schreiben — dafür ist das
         Dateiformat nicht genug verstanden, und ein Fehler daran könnte die
         Karte unbrauchbar machen

Herkunft des Wissens: Die Offsets und die Blockgröße stammen aus dem
öffentlichen Projekt github.com/giveabit/Trio-Plus-Data (2016) und wurden an
drei Beispiel-Songs nachgemessen. Der Kopf beginnt mit der Kennung »TLFA«,
die Tonspur liegt in Blöcken von 32768 Bytes, 16 Bit, 44,1 kHz, mono.

Aufruf:
    python3 trio.py                      # Fenster
    python3 trio.py --probe DATEI        # nur den Aufbau zeigen
    python3 trio.py --wav DATEI ZIEL     # Tonspur ausgeben
    python3 trio.py --sichern DATEI ZIEL # byte-genaue Kopie mit Prüfsumme
"""
import hashlib
import math
import os
import shutil
import struct
import sys

BLOCK = 32768
RATE = 44100
KENNUNG = b"TLFA"
SUCHSTART = 128 * 1024      # Kopfbereich; davor steht kein Ton
SCHWELLE = 5.0              # RMS darunter gilt als Stille


def rms(daten):
    if len(daten) < 2:
        return 0.0
    werte = struct.unpack("<%dh" % (len(daten) // 2), daten[:len(daten) // 2 * 2])
    if not werte:
        return 0.0
    return math.sqrt(sum(x * x for x in werte) / len(werte))


def audiobeginn(daten):
    """Erster Ton nach dem Kopf — an 32-KB-Blöcken gesucht, dann samplegenau."""
    i = SUCHSTART // BLOCK
    while (i + 1) * BLOCK <= len(daten):
        block = daten[i * BLOCK:(i + 1) * BLOCK]
        if rms(block) > SCHWELLE:
            for j in range(0, len(block) - 1, 2):
                if abs(struct.unpack_from("<h", block, j)[0]) > 8:
                    return i * BLOCK + j
            return i * BLOCK
        i += 1
    return None


def beschreibe(pfad):
    """Aufbau einer Datei als Wörterbuch — Grundlage für Anzeige und Ausgabe."""
    daten = open(pfad, "rb").read()
    beginn = audiobeginn(daten)
    info = {
        "pfad": pfad,
        "name": os.path.basename(pfad),
        "groesse": len(daten),
        "kennung": daten[:4].decode("ascii", "replace"),
        "bloecke": len(daten) // BLOCK,
        "beginn": beginn,
        "dauer": ((len(daten) - beginn) / 2.0 / RATE) if beginn is not None else 0.0,
        "karte": os.path.basename(pfad).upper() == "TRIOPLUS.DAT",
    }
    return info, daten


def als_wav(daten, beginn, ziel):
    """Tonspur ab `beginn` als WAV schreiben (16 Bit, 44,1 kHz, mono)."""
    import wave
    ton = daten[beginn:]
    if len(ton) % 2:
        ton = ton[:-1]
    with wave.open(ziel, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(ton)
    return len(ton) // 2 / float(RATE)


def sichern(pfad, ziel):
    """Byte-genaue Kopie mit Prüfsumme — gibt (ok, größe, summe) zurück."""
    summe = hashlib.sha256()
    with open(pfad, "rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            summe.update(block)
    os.makedirs(os.path.dirname(ziel) or ".", exist_ok=True)
    shutil.copy2(pfad, ziel)
    pruef = hashlib.sha256()
    with open(ziel, "rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            pruef.update(block)
    return (summe.hexdigest() == pruef.hexdigest(),
            os.path.getsize(ziel), summe.hexdigest())


def fenster(selbsttest=None):
    """Kleines Fenster — Deutsch und Englisch, sonst nichts.

    `selbsttest` ist ein Paar (Eingabedatei, Zieldatei): Dann drückt das
    Programm seine eigenen Knöpfe, ersetzt nur die Dateidialoge und prüft das
    Ergebnis. Damit läßt sich der Weg »Datei öffnen → WAV ausgeben« auf jedem
    System ohne Maus nachmessen.
    """
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk

    texte = {
        "de": {
            "titel": "Trio+ Karten-Werkzeug — Vorversion",
            "oeffnen": "Datei öffnen …",
            "wav": "Als WAV ausgeben …",
            "sichern": "Karte sichern …",
            "leer": ("Öffne eine Song-Datei (*.tlsd) oder die Karte "
                     "(TRIOPLUS.DAT).\n\nVorversion: Sie liest und sichert, "
                     "sie schreibt nichts auf die Karte."),
            "frage_wav": "Wohin die WAV-Datei legen?",
            "frage_sicher": "Wohin die Sicherung legen?",
            "fertig": "Fertig: %s",
            "fehler": "Fehler",
            "karte": "Karte (TRIOPLUS.DAT)",
            "song": "Song-Datei",
        },
        "en": {
            "titel": "Trio+ Card Tool — preview",
            "oeffnen": "Open file …",
            "wav": "Export as WAV …",
            "sichern": "Back up card …",
            "leer": ("Open a song file (*.tlsd) or the card (TRIOPLUS.DAT).\n\n"
                     "Preview: it reads and backs up, it writes nothing to the card."),
            "frage_wav": "Where should the WAV go?",
            "frage_sicher": "Where should the backup go?",
            "fertig": "Done: %s",
            "fehler": "Error",
            "karte": "Card (TRIOPLUS.DAT)",
            "song": "Song file",
        },
    }
    sprache = {"code": "de"}
    zustand = {"info": None, "daten": None}

    wurzel = tk.Tk()
    w = texte["de"]
    if selbsttest:
        # Nur die Dialoge werden ersetzt — die Rückrufe sind dieselben wie beim Klick.
        filedialog.askopenfilename = lambda **k: selbsttest[0]
        filedialog.asksaveasfilename = lambda **k: selbsttest[1]
        messagebox.showinfo = lambda *a, **k: None
        messagebox.showerror = lambda *a, **k: print("FEHLER:", a[-1])
    wurzel.title(w["titel"])
    wurzel.geometry("760x420")

    def t(schluessel):
        return texte[sprache["code"]][schluessel]

    oben = tk.Frame(wurzel)
    oben.pack(fill="x", padx=10, pady=8)
    anzeige = tk.Text(wurzel, height=14, wrap="word")
    anzeige.pack(fill="both", expand=True, padx=10)
    anzeige.insert("1.0", texte["de"]["leer"])
    anzeige.config(state="disabled")

    def zeige(text):
        anzeige.config(state="normal")
        anzeige.delete("1.0", "end")
        anzeige.insert("1.0", text)
        anzeige.config(state="disabled")

    def sprache_setzen(code):
        sprache["code"] = code
        knopf_oeffnen.config(text=t("oeffnen"))
        knopf_wav.config(text=t("wav"))
        knopf_sicher.config(text=t("sichern"))
        w = texte[code]
        wurzel.title(w["titel"])
        if zustand["info"] is None:
            zeige(w["leer"])

    def oeffnen():
        pfad = filedialog.askopenfilename(
            title=t("oeffnen"),
            filetypes=[(t("karte"), "TRIOPLUS.DAT"), (t("song"), "*.tlsd"),
                       ("alle Dateien", "*.*")])
        if not pfad:
            return
        try:
            info, daten = beschreibe(pfad)
        except OSError as fehler:
            messagebox.showerror(t("fehler"), str(fehler))
            return
        zustand["info"], zustand["daten"] = info, daten
        art = t("karte") if info["karte"] else t("song")
        zeige(
            "Art:        %s\n"
            "Datei:      %s\n"
            "Größe:      %.1f MB (%d Bytes)\n"
            "Kennung:    %s\n"
            "Blöcke:     %d × 32768 Bytes\n"
            "Ton ab:     %s\n"
            "Dauer:      %s\n\n"
            "Ton: 16 Bit · 44.100 Hz · mono\n"
            % (art, info["name"], info["groesse"] / 1048576.0, info["groesse"],
               info["kennung"], info["bloecke"],
               ("%d Bytes" % info["beginn"]) if info["beginn"] is not None else "nicht gefunden",
               ("%.1f s" % info["dauer"]) if info["dauer"] else "—"))
        knopf_wav.config(state="normal" if info["beginn"] is not None else "disabled")
        knopf_sicher.config(state="normal" if info["karte"] else "disabled")

    def wav_ausgeben():
        if not zustand["info"] or zustand["info"]["beginn"] is None:
            return
        ziel = filedialog.asksaveasfilename(
            title=t("frage_wav"), defaultextension=".wav",
            initialfile=os.path.splitext(zustand["info"]["name"])[0] + ".wav")
        if not ziel:
            return
        try:
            dauer = als_wav(zustand["daten"], zustand["info"]["beginn"], ziel)
        except OSError as fehler:
            messagebox.showerror(t("fehler"), str(fehler))
            return
        messagebox.showinfo(t("titel"), t("fertig") % ("%s (%.1f s)" % (ziel, dauer)))

    def karte_sichern():
        if not zustand["info"] or not zustand["info"]["karte"]:
            return
        ziel = filedialog.asksaveasfilename(
            title=t("frage_sicher"), defaultextension=".bin",
            initialfile="TRIOPLUS.DAT")
        if not ziel:
            return
        try:
            ok, groesse, summe = sichern(zustand["info"]["pfad"], ziel)
        except OSError as fehler:
            messagebox.showerror(t("fehler"), str(fehler))
            return
        messagebox.showinfo(t("titel"), t("fertig") % (
            "%s\n%.1f MB\nSHA-256 %s…\n%s" % (ziel, groesse / 1048576.0, summe[:16],
                                              "geprüft" if ok else "ABWEICHUNG")))

    knopf_oeffnen = ttk.Button(oben, text=texte["de"]["oeffnen"], command=oeffnen)
    knopf_oeffnen.pack(side="left")
    knopf_wav = ttk.Button(oben, text=texte["de"]["wav"], command=wav_ausgeben,
                           state="disabled")
    knopf_wav.pack(side="left", padx=6)
    knopf_sicher = ttk.Button(oben, text=texte["de"]["sichern"], command=karte_sichern,
                              state="disabled")
    knopf_sicher.pack(side="left")
    ttk.Button(oben, text="DE", width=4,
               command=lambda: sprache_setzen("de")).pack(side="right")
    ttk.Button(oben, text="EN", width=4,
               command=lambda: sprache_setzen("en")).pack(side="right", padx=4)
    if selbsttest:
        def lauf():
            knopf_oeffnen.invoke()          # derselbe Rückruf wie beim Klick
            inhalt = anzeige.get("1.0", "end")
            knopf_wav.invoke()
            da = os.path.exists(selbsttest[1])
            print("  Datei geöffnet:      %s" % ("ja" if "Ton ab" in inhalt else "NEIN"))
            print("  WAV geschrieben:     %s (%d Bytes)"
                  % ("ja" if da else "NEIN", os.path.getsize(selbsttest[1]) if da else 0))
            wurzel.destroy()
        wurzel.after(400, lauf)
    wurzel.mainloop()


def main(argv):
    if len(argv) > 1 and argv[1] == "--probe":
        info, _ = beschreibe(argv[2])
        for schluessel in ("name", "groesse", "kennung", "bloecke", "beginn", "dauer"):
            print("%-10s %s" % (schluessel, info[schluessel]))
        return 0
    if len(argv) > 1 and argv[1] == "--wav":
        info, daten = beschreibe(argv[2])
        if info["beginn"] is None:
            print("Kein Ton gefunden.")
            return 1
        dauer = als_wav(daten, info["beginn"], argv[3])
        print("geschrieben: %s (%.1f s)" % (argv[3], dauer))
        return 0
    if len(argv) > 1 and argv[1] == "--selbsttest":
        return fenster(selbsttest=(argv[2], argv[3])) or 0
    if len(argv) > 1 and argv[1] == "--sichern":
        ok, groesse, summe = sichern(argv[2], argv[3])
        print("%s · %.1f MB · SHA-256 %s" % ("geprüft" if ok else "ABWEICHUNG",
                                             groesse / 1048576.0, summe[:16]))
        return 0 if ok else 1
    fenster()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
