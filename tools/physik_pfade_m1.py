"""Lernpfade und Aufgabenpakete für Physik Modul 1 (Abendgymnasium, Themenpools 2026). Wird von tools/physik_pfade_gen.py importiert.
Aufgaben zu diesen Lernpfaden: tools/physik_m1.js (build_physik.py hängt sie an die Aufgabenbank an).

Auftrag Johannes 30.12.2026: „Baue mir über Nacht die Abendgymnasium Physik“, Themen nach dem alten Schema (Themenpools 2026),
Arbeitsweise nach den didaktischen Grundsätzen des neuen Lehrplans (BGBl. II 323/2026): Alltagsvorstellungen aufgreifen,
Kontexte, Simulationen zum Messen („Messstationen“), erklären und begründen, Stellung nehmen; Basis-Rechenaufgaben bleiben
(Stoff für Tests). Die Themenpools 1 bis 16 sollen mit den Lernpfaden abgedeckt sein; Pool-Fragen nur sinngemäß und nie als „Maturafrage“ markiert (Regel 30.12.).
Bausteine je Lernpfad: Einstieg mit Konzeptfrage („Was glaubst du?“), Messstation, Merkboxen, Übungen, „Stellung nehmen“,
Rückblick „Das Wichtigste auf einen Blick“, Selbsttest.
Textformat wie physik_pfade_gen.py: **fett**, [[Klick]], [[Animation name]], [[Bild name]], [[Grafik N]], > Merkbox, > ~ Formel,
| a | b | Tabelle, [[Zähler | Nenner]], ~ Rechnung, [[Lernpfad: Titel]].
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
# Themengebiete in eigenen Dateien, Reihenfolge wie die Modulthemen in config.js
import physik_pfade_m1_bewegungen as _bew
import physik_pfade_m1_kraefte as _kr
import physik_pfade_m1_energie as _en
import physik_pfade_m1_impuls as _im
import physik_pfade_m1_schwingungen as _sw
import physik_pfade_m1_wellen as _wl
import physik_pfade_m1_elektrizitaet as _el
import physik_pfade_m1_himmelsmechanik as _hm
_teile = [_bew, _kr, _en, _im, _sw, _wl, _el, _hm]
PFADE = [p for t in _teile for p in t.PFADE]
PAKETE = [p for t in _teile for p in t.PAKETE]
