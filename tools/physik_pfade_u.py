"""Sammelt die Physik-Lernpfade der Unterstufe (Dateien physik_pfade_u2_*.py bis physik_pfade_u4_*.py, Aufgaben physik_u*.js).
Reihenfolge nach REIHE; was dort fehlt, ist ein Fehler. Die leichteren Fassungen (-l) stehen gleich nach ihrem Lernpfad."""
import importlib, pathlib
REIHE = {
    2: ['sehen', 'lichtweg', 'schatten', 'tagnacht', 'mond', 'hoeren', 'schutz', 'bilder', 'linsen', 'farben'],
    3: ['tempo', 'darstellen', 'aendern', 'kraefte', 'gegenkraft', 'verkehr', 'magnete', 'stromkreis', 'ohm', 'emagnet', 'gefahren', 'motor', 'energie', 'geraet'],
    4: ['temperatur', 'schmelzen', 'waerme', 'wind', 'wetter', 'treibhaus', 'klimawandel', 'klimaschutz', 'kraftwerke', 'strahlung', 'zerfall', 'schutz', 'forschung'],
}
_rang = {f'{m}-{k}{l}': (m, i, l) for m, L in REIHE.items() for i, k in enumerate(L) for l in ('', '-l')}
_mod = [importlib.import_module(f.stem) for f in sorted(pathlib.Path(__file__).parent.glob('physik_pfade_u[234]_*.py'))]
_key = lambda x: _rang[x['id'].split('-pu', 1)[1]]
PFADE = [p for t in _mod for p in t.B.PFADE]
PAKETE = [p for t in _mod for p in t.B.PAKETE]
# leichtere Fassungen für die Mittelschule: physik_pfade_l2.py bis l4.py, Bauweise in physik_leicht_lib.py
import physik_leicht_lib as _L
for f in sorted(pathlib.Path(__file__).parent.glob('physik_pfade_l[234].py')):
    importlib.import_module(f.stem)
_p, _k, LEICHT = _L.bauen(PFADE, PAKETE) if _L.SPEC else ([], [], {})
PFADE = sorted(PFADE + _p, key=_key)
PAKETE = sorted(PAKETE + _k, key=_key)
