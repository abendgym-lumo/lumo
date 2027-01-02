#!/usr/bin/env python3
"""Baut mathe.html aus physik.html (zuerst tools/build_physik.py ausführen).
Gleiche Werkzeuge (Pakete, Lernpfade, Testgenerator, Aufgabenbank, Diagnose), aber mit den
Mathe-Modulen aus config.js und der Mathe-Aufgabenbank tools/mathe_bank.js.
Aufruf (im Repo-Ordner): python3 tools/build_mathe.py"""
import sys, re, json, subprocess, pathlib

out = pathlib.Path("physik.html").read_text(encoding="utf-8")
# Animationen der Physik-Unterstufe (patch700) braucht Mathe nicht
_a, _b = out.find("/* ---------- Physik Unterstufe (patch700"), out.find("/* ---------- Ende Physik Unterstufe (patch700) ---------- */")
if 0 <= _a < _b: out = out[:_a] + out[_b:]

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
out, n = re.subn(r"const THEMEN=\{1:\[.*?\]\};", lambda m: themen, out, count=1)
if n != 1: sys.exit("THEMEN nicht gefunden")
# Zusatzthemen und alte Themennamen der Physik gelten in Mathe nicht
for name, leer in (("TH_EXTRA", "{}"), ("TH_ALT", "{}")):
    out, n = re.subn(r"const " + name + r"=[\[{].*?[\]}];\n", lambda m: "const " + name + "=" + leer + ";\n", out, count=1)
    if n != 1: sys.exit(name + " nicht gefunden")
# Themengebiete im Kurs: Überschriften am Abendgymnasium (Reihenfolge je Modul), erzeugt von tools/mathe_pfade_gen.py, ausgewertet in tools/kurs.js
_gr = pathlib.Path("tools/mathe_gruppen.js").read_text(encoding="utf-8")
rep("const TH_ALT={};\n", "const TH_ALT={};\nconst LZ_GRUPPEN=" + _gr[_gr.index("{"):].strip() + ";\n")

# M8 (Matura-Wiederholung): Lernstand nur nach den vier Bereichen des Grundkompetenzkatalogs.
# Aufgaben aus M1–M7 zählen nach ihrer Grundkompetenz (gk) zum Bereich, sonst nach ihrem Kapitel:
AG, FA, AN, WS = module["8"]
kapitel = {
    AG: ["Zahlen und Rechnen", "Prozentrechnen", "Termrechnen", "Einfache Gleichungen", "Textaufgaben", "Geometrische Figuren", "Potenzen", "Reelle und komplexe Zahlen", "Binomische Formeln", "Ungleichungen", "Satz des Pythagoras",
         "Formelumwandlungen", "Kreis", "Kugel", "Quadratische Gleichungen", "Trigonometrie", "Vektoren",
         "Geraden (Parameterform, Normalvektor)", "Einheitskreis", "Vektoren und Geraden in 3D"],
    FA: ["Lineare Funktionen", "Quadratische Funktionen", "Indirekte Proportionalität", "Potenzfunktionen", "Exponentialfunktionen", "Winkelfunktionen"],
    AN: ["Differentialrechnung", "Wirtschaftsanwendungen", "Integralrechnung"],
    WS: ["Beschreibende Statistik", "Elementare Wahrscheinlichkeitsrechnung", "Faktorielle und Binomialkoeffizient",
         "Diskrete Verteilungen", "Binomialverteilung", "Stetige Zufallsvariablen", "Normalverteilung"],
}
von = {th: b for b, ths in kapitel.items() for th in ths}
fehlt = [th for m, ths in module.items() if m != "8" for th in ths if th not in von]
if fehlt: sys.exit("Kapitel ohne Maturabereich (M8): " + ", ".join(fehlt))
rep("const BEREICHE={};", "const BEREICHE=" + json.dumps(
    {8: {"th": module["8"], "gk": {"AG": AG, "FA": FA, "AN": AN, "WS": WS}, "von": von}}, ensure_ascii=False) + ";")

# Aufgabenbank tauschen
a = out.index("const BANK=[")
b = out.index("\n];", a) + 3
bank = pathlib.Path("tools/mathe_bank.js").read_text(encoding="utf-8").strip()
# Erweiterungen je Modul (eigene Dateien), vor dem nächsten Modul einfügen
for datei, vor in [("tools/mathe_m1.js", "/* ===== M2 ===== */"), ("tools/mathe_m2.js", "/* ===== M3 ===== */"), ("tools/mathe_m3.js", "/* ===== M4 ===== */"), ("tools/mathe_m4.js", "/* ===== M5 ===== */"), ("tools/mathe_m5.js", "/* ===== M6 ===== */"), ("tools/mathe_m6.js", "/* ===== M7 ===== */")]:
    i = bank.index(vor)
    bank = bank[:i] + pathlib.Path(datei).read_text(encoding="utf-8").strip() + "\n" + bank[i:]
# M7-Erweiterung (eigene Datei) ans Ende des M7-Teils, also vor M8
_m7 = pathlib.Path("tools/mathe_m7.js").read_text(encoding="utf-8").strip()
bank = bank[:bank.rindex("\n];")] + ",\n" + _m7.rstrip(",") + "\n];"
# Matura-Wiederholung M8 (eigene Datei) ans Ende der Bank
_m8 = pathlib.Path("tools/mathe_m8.js").read_text(encoding="utf-8").strip()
bank = bank[:bank.rindex("\n];")] + ",\n" + _m8.rstrip(",") + "\n];"
out = out[:a] + bank + out[b:]

# Eigener Speicherbereich, damit sich Physik- und Mathe-Daten nicht mischen
rep("'phys:", "'mathe:", 0)
# Kurse: Mathematik statt Physik
rep("window.LZFACH='Physik';", "window.LZFACH='Mathematik';")
rep("Physik-Kurs", "Mathe-Kurs", 0)
rep("#neu=Physik", "#neu=Mathematik", 0)
# Texte
rep("<title>Physik – Lumo</title>", "<title>Mathematik – Lumo</title>")
rep('<p class="lzfach" id="lzFach">Physik</p><h1 id="lzName">Physik</h1>', '<p class="lzfach" id="lzFach">Mathematik</p><h1 id="lzName">Mathematik</h1>')
rep("In Physik gehört zu jedem Ergebnis eine Einheit.", "Zu diesem Ergebnis gehört eine Einheit.")
rep("für Physik am Abendgymnasium", "für Mathematik am Abendgymnasium", 0)
rep("(Physik Modul ", "(Mathematik Modul ", 0)
# Kopfgrafik ohne Kraftpfeile (bleibt eine Parabel)
out = re.sub(r'<path d="M440 120 [^>]*/>\n?', '', out)
out = re.sub(r'<text x="486"[^\n]*</text>\n?', '', out, count=1)
# Kein Wurf-Labor in Mathe
rep('<button data-act="role" data-v="labor" id="nla">Labor</button>', '<button data-act="role" data-v="labor" id="nla" hidden>Labor</button>')

# In Mathe heißt der Test „Schularbeit“
rep("['test','Tests']", "['test','Schularbeiten']")
rep('<h2 style="margin:0">Testgenerator</h2>', '<h2 style="margin:0">Schularbeiten</h2>')
rep("Stell einen Test aus der Aufgabenbank zusammen.", "Stell eine Schularbeit aus der Aufgabenbank zusammen.")
rep("Noch keine Tests gespeichert.", "Noch keine Schularbeiten gespeichert.")
rep("Ersten Test erstellen", "Erste Schularbeit erstellen")
rep("Neuer Test", "Neue Schularbeit", 0)
rep("← Alle Tests", "← Alle Schularbeiten")
rep("Test gespeichert.", "Schularbeit gespeichert.")
rep("titel:'1. Test'", "titel:'1. Schularbeit'")
rep("x.titel||'Test'", "x.titel||'Schularbeit'", 0)
rep("nur im Test auf Papier", "nur in der Schularbeit auf Papier")
rep("Vorschau des Testblatts.", "Vorschau der Schularbeit.")
rep("TW={e:'Test'", "TW={e:'Schularbeit'")
rep("passen nur in einen Test.'", "passen nur in eine Schularbeit.'")
# Fertige Lernpfade (Vorlagen)
# Physik-Vorlagen (zwischen /*VORLAGEN*/) durch die Mathe-Vorlagen ersetzen
_v = pathlib.Path("tools/mathe_pfade.js").read_text(encoding="utf-8").strip()
out, _n = re.subn(r"const PF_VORLAGEN=/\*VORLAGEN\*/.*?/\*VORLAGEN\*/;", lambda m: "const PF_VORLAGEN=" + _v + ";", out, count=1, flags=re.S)
if _n != 1: sys.exit("PF_VORLAGEN nicht gefunden")
# Fertige Aufgabenpakete (Übungen zu den Lernpfaden), erzeugt von tools/mathe_pfade_gen.py
_pk = pathlib.Path("tools/mathe_pakete.js").read_text(encoding="utf-8").strip()
# Physik-Pakete (zwischen /*PAKETE*/) durch die Mathe-Pakete ersetzen
out, _n = re.subn(r"const PK_VORLAGEN=/\*PAKETE\*/.*?/\*PAKETE\*/;", lambda m: "const PK_VORLAGEN=" + _pk + ";", out, count=1, flags=re.S)
if _n != 1: sys.exit("PK_VORLAGEN nicht gefunden")
rep("Sie erscheinen nur im Testgenerator.", "Sie erscheinen nur bei den Schularbeiten.")

pathlib.Path("mathe.html").write_text(out, encoding="utf-8")
print("mathe.html geschrieben,", len(out), "Zeichen")
# Druck: Passen die Kürzungen fürs Skriptum noch zu den Lernpfaden? (nur Meldung, bricht nicht ab)
subprocess.run(["node", "tools/skript_pruef.js"])
