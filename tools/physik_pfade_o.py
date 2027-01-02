"""Sammelt die eigenen Physik-Lernpfade der AHS-Oberstufe (physik_pfade_o_*.py) und schreibt ihre Aufgaben nach tools/physik_o_aufgaben.js."""
import importlib, json, pathlib, re
_d = pathlib.Path(__file__).parent
_B = [b for f in sorted(_d.glob('physik_pfade_o_*.py')) for b in importlib.import_module(f.stem).BAU]
PFADE = [p for b in _B for p in b.PFADE]
PAKETE = [p for b in _B for p in b.PAKETE]
AUFG = [a for b in _B for a in b.AUFG]
_i = [a['id'] for a in AUFG]
assert len(_i) == len(set(_i)), ('doppelt', [x for x in _i if _i.count(x) > 1])
_v = {x for p in PFADE for s in p['schritte'] for x in s.get('aufgaben', [])} | {x for p in PAKETE for x in p['aufgaben']}
assert set(_i) == _v, (set(_i) ^ _v)
(_d / 'physik_o_aufgaben.js').write_text('/* Aufgaben zu den Lernpfaden v-po-…, erzeugt von tools/physik_pfade_o.py, nicht von Hand ändern */\n' + ',\n'.join(json.dumps(a, ensure_ascii=False) for a in AUFG) + '\n', encoding='utf-8')
# Passt der Plan je Klasse (oberstufe.js) zu den vorhandenen Lernpfaden?
_plan = set(re.findall(r'\b(po-[a-z]+|ph[12]-[a-z]+)\b', (_d / 'oberstufe.js').read_text(encoding='utf-8').split('const P = {')[1].split('}, o = {}')[0]))


def pruefen(alle):
    f = sorted(_plan - {i[2:] for i in alle})
    if f:
        print('Plan der Oberstufe: noch nicht gebaut:', ' '.join(f))
    u = {p['id'][2:] for p in PFADE} - _plan
    assert not u, ('nicht im Plan', u)
