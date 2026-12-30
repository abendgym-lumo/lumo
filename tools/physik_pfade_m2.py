"""Lernpfade und Aufgabenpakete für Physik Modul 2 (außer Kernphysik, die in physik_pfade_gen.py steht).
Wird von tools/physik_pfade_gen.py importiert. Aufgaben: tools/physik_m2.js. Je Themengebiet eine Datei
physik_pfade_m2_<thema>.py (Builder physik_pfade_lib.Bau(2)); hier werden sie nur zusammengesetzt (30.12.2026).
"""
import physik_pfade_m2_elektrostatik as _es
import physik_pfade_m2_elektromagnetismus as _em
import physik_pfade_m2_emwellen as _ew
import physik_pfade_m2_quanten as _qu
import physik_pfade_m2_relativitaet as _rt
import physik_pfade_m2_astrophysik as _as
_teile = [_es, _em, _ew, _qu, _rt, _as]
PFADE = [p for t in _teile for p in t.PFADE]
PAKETE = [p for t in _teile for p in t.PAKETE]
