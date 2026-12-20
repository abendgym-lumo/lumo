#!/usr/bin/env python3
"""Baut mathe.html aus physik.html (zuerst tools/build_physik.py ausführen).
Gleiche Werkzeuge (Pakete, Lernpfade, Testgenerator, Aufgabenbank, Diagnose), aber mit den
Mathe-Modulen aus config.js und der Mathe-Aufgabenbank tools/mathe_bank.js.
Aufruf (im Repo-Ordner): python3 tools/build_mathe.py"""
import sys, re, json, subprocess, pathlib

out = pathlib.Path("physik.html").read_text(encoding="utf-8")

def rep(old, new, count=1):
    global out
    n = out.count(old)
    if n < 1:
        sys.exit("nicht gefunden: " + old[:80])
    out = out.replace(old, new) if count == 0 else out.replace(old, new, count)

# Module und Themen aus dem Lumo-Fächerkatalog
module = json.loads(subprocess.check_output(["node", "-e",
    "global.window={};require('./config.js');process.stdout.write(JSON.stringify(window.LUMO_CONFIG.faecher.Mathematik.module))"]))
themen = "const THEMEN=" + json.dumps({int(k): v for k, v in module.items()}, ensure_ascii=False) + ";"
out, n = re.subn(r"const THEMEN=\{1:\['Grundlagen'.*?\]\};", lambda m: themen, out, count=1)
if n != 1: sys.exit("THEMEN nicht gefunden")

# Aufgabenbank tauschen
a = out.index("const BANK=[")
b = out.index("\n];", a) + 3
out = out[:a] + pathlib.Path("tools/mathe_bank.js").read_text(encoding="utf-8").strip() + out[b:]

# Eigener Speicherbereich, damit sich Physik- und Mathe-Daten nicht mischen
rep("'phys:", "'mathe:", 0)
# Kurse: Mathematik statt Physik
rep("k.fach==='Physik'", "k.fach==='Mathematik'")
rep("Physik-Kurs", "Mathe-Kurs", 0)
rep("#neu=Physik", "#neu=Mathematik", 0)
# Texte
rep("<title>Physik – Lumo</title>", "<title>Mathematik – Lumo</title>")
rep("<h1>Physik üben</h1>", "<h1>Mathematik üben</h1>")
out = re.sub(r'<p class="sub">[^<]*</p>', '<p class="sub">Aufgabenpakete, Lernpfade und Tests für Mathematik am Abendgymnasium. Jede Person bekommt eigene Zahlen.</p>', out, count=1)
rep("In Physik gehört zu jedem Ergebnis eine Einheit.", "Zu diesem Ergebnis gehört eine Einheit.")
rep("für Physik am Abendgymnasium", "für Mathematik am Abendgymnasium", 0)
rep("(Physik Modul ", "(Mathematik Modul ", 0)
# Kopfgrafik ohne Kraftpfeile (bleibt eine Parabel)
out = re.sub(r'<path d="M440 120 [^>]*/>\n?', '', out)
out = re.sub(r'<text x="486"[^\n]*</text>\n?', '', out, count=1)
# Kein Wurf-Labor in Mathe
rep('<button data-act="role" data-v="labor" id="nla">Labor</button>', '<button data-act="role" data-v="labor" id="nla" hidden>Labor</button>')

pathlib.Path("mathe.html").write_text(out, encoding="utf-8")
print("mathe.html geschrieben,", len(out), "Zeichen")
