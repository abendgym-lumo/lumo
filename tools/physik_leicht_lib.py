"""Leichtere Fassungen der Physik-Lernpfade für die Mittelschule (Bestellung Johannes 01.01.2027, 01:49).
LL(klasse, kurz, kz, {Schritt: Text}, {Aufgabe: Ersatz}, hinweis): gleiche Nummer, gleicher Titel, gleiche Schritte und gleicher Merksatz wie
der normale Lernpfad, damit eine gemischte Klasse gemeinsam arbeiten kann. Leichter: weniger Text, Wörter für heute, Satzanfänge, kleinere Schritte,
Aufgaben mit Tipp, drei statt vier Antworten, erste Tabellenzeile als Beispiel. Schritte ohne eigenen Text übernehmen den normalen Text.
Aufgaben entstehen automatisch aus den normalen (id + „-l“); Knobelaufgaben fallen weg, wenn hier kein Ersatz steht.
Die Kennung „leicht“ sieht nur die Lehrkraft. Ausgabe der Aufgaben: physik_u8_leicht.js (python3 tools/physik_leicht_lib.py)."""
import copy, json, pathlib, re, subprocess, sys
SPEC = []


def LL(m, kurz, kz, texte, neu=None, hinweis=''):
    SPEC.append(dict(m=m, kurz=kurz, kz=kz, texte=texte, neu=neu or {}, hinweis=hinweis))


def W(*w):
    """Wörter für heute: W('Wort', 'Erklärung', …)"""
    return '**Wörter für heute**\n\n| Wort | Das heißt |\n' + '\n'.join(f'| {w[i]} | {w[i + 1]} |' for i in range(0, len(w), 2))


def mc(ti, text, opts, fb, hint, lsg, **k):
    return dict(typ='mc', ti=ti, text=text, opts=opts, fb=[''] + fb, hint=hint, lsg=lsg, **k)


def tb(ti, text, tab, hint, lsg, **k):
    return dict(typ='tabelle', ti=ti, text=text, tab=tab, gen=k.pop('gen', 0.0001), fol={}, hint=hint, lsg=lsg, **k)


def lu(ti, text, hint, lsg):
    return dict(typ='luecke', ti=ti, text=text, hint=hint, lsg=lsg)


def ei(ti, text, karten, hint, lsg):
    f = []
    for c in karten:
        if c[1] not in f:
            f.append(c[1])
    return dict(typ='einordnen', ti=ti, text=text, felder=[{'t': x} for x in f], karten=[list(c) for c in karten], hint=hint, lsg=lsg)


def zu(ti, text, paare, hint, lsg):
    return dict(typ='zuord', ti=ti, text=text, paare=[list(p) for p in paare], hint=hint, lsg=lsg)


def _bank():
    js = ("const fs=require('fs');let A=[];for(const f of fs.readdirSync('.').filter(f=>/^physik_u[2-4].*\\.js$/.test(f)))"
          "A=A.concat(eval('['+fs.readFileSync(f,'utf8')+']'));process.stdout.write(JSON.stringify(A.filter(Boolean)))")
    r = subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True, cwd=pathlib.Path(__file__).parent)
    return {t['id']: t for t in json.loads(r.stdout)}


def leichter(t):
    """aus einer normalen Aufgabe die leichtere machen"""
    t = copy.deepcopy(t)
    ty = t['typ']
    if ty == 'mc' and int(t.get('n', 1) or 1) == 1:
        t['opts'] = t['opts'][:3]
        if 'fb' in t:
            t['fb'] = t['fb'][:3]
    elif ty == 'luecke':
        t['text'] = re.sub(r'\{\{([^{}]*)\}\}', lambda m: '{{' + '|'.join(m[1].split('|')[:2]) + '}}', t['text'])
    elif ty == 'tabelle':
        zl = [i for i, z in enumerate(t['tab']) if any(c.startswith('?') for c in z)]
        if len(zl) > 1:
            n = sum(c.startswith('?') for c in t['tab'][zl[0]])
            t['tab'][zl[0]] = [__import__('re').sub(r'\d{5,}', lambda m: f'{int(m[0]):,}'.replace(',', ' '), c[1:]) if c.startswith('?') else c for c in t['tab'][zl[0]]]
            if t.get('fe'):
                t['fe'] = {str(int(k) - n): v for k, v in t['fe'].items() if int(k) >= n}
                if not t['fe']:
                    del t['fe']
            t['text'] = t['text'].rstrip() + ' Die erste Zeile ist ein Beispiel.' if zl[0] == 1 else t['text']
    elif ty == 'einordnen':
        je = 2 if len(t['felder']) < 4 else 1
        z = {}
        K = []
        for c in t['karten']:
            z[c[1]] = z.get(c[1], 0) + 1
            if z[c[1]] <= je:
                K.append(c)
        t['karten'] = K
    return t


def bauen(PF, PK):
    """normale Lernpfade und Pakete → leichtere Fassungen und deren Aufgaben"""
    from physik_pfade_ulib import BauU
    bank, aufg, pf2, pk2 = _bank(), {}, [], []
    P = {p['id']: p for p in PF}
    Q = {p['id']: p for p in PK}

    def auf(i, S, neu):
        k = i.split('-', 2)[2]
        alt = bank[i]
        e = neu.pop(k, None)
        if e and 'typ' in e:
            t = {**e}
        else:
            if alt['stufe'] == 'knobeln' and not e:
                return None
            t = {**leichter(alt), **(e or {})}
        for f in ('id', 'stufe'):
            t.pop(f, None)
        tipp = t.pop('tipp', t.get('hint', ''))
        if tipp:
            t['text'] = re.sub(r'(?<![.?!…:])$', '.', t['text'].rstrip()) + ' Tipp: ' + tipp
            # der Tipp steht schon in der Angabe: der Knopf zeigt nur noch weitere Hilfen
            t.pop('hint', None)
            if t.get('hilf'):
                t['hint'], *r = t.pop('hilf')
                if r:
                    t['hilf'] = r
        j = i + '-l'
        aufg[j] = {'id': j, 'typ': t.pop('typ'), 'sek': 1, 'm': alt['m'], 'th': alt['th'], 'stufe': 'basis', **{a: b for a, b in t.items() if a not in ('sek', 'm', 'th')}}
        return j
    for S in SPEC:
        p, q = P[f"v-pu{S['m']}-{S['kurz']}"], Q[f"pk-pu{S['m']}-{S['kurz']}"]
        neu, tx, B = dict(S['neu']), dict(S['texte']), BauU(S['m'])
        for n, x in enumerate(p['schritte'], 1):
            if x['typ'] == 'aufgaben':
                ids = [j for j in (auf(i, S, neu) for i in x['aufgaben']) if j]
                assert len(ids) == len(x['aufgaben']), (S['kurz'], x['titel'], 'Knobelaufgabe ohne Ersatz', x['aufgaben'])
                B.A(x['titel'], ids)
            elif n in tx:
                B.T(x['titel'], tx.pop(n))
            else:
                B._s.append(copy.deepcopy(x))
        # gleiche Buchstaben wie im normalen Lernpfad, damit die Klasse gemeinsam abstimmen kann
        for a, b in zip(p['schritte'], B._s):
            if a['typ'] == 'text':
                u, v = (re.findall(r'^\| ([A-D]) \|', x['text'], re.M) for x in (a, b))
                assert u == v, (S['kurz'], a['titel'], 'andere Antworten', u, v)
        f = lambda L: set(re.findall(r'\b([A-D])\b(?=[^.]{0,12} richtig)|(?<=also )([A-D])\b', ' '.join(x['text'].replace('*', '') for x in L if x['typ'] == 'text')))
        u, v = ({x or y for x, y in f(L)} for L in (p['schritte'], B._s))
        if u != v:
            print('Buchstaben prüfen:', S['m'], S['kurz'], 'normal', sorted(u), 'leichter', sorted(v))
        ids = [j for j in (auf(i, S, neu) for i in q['aufgaben']) if j]
        assert not tx and not neu, (S['kurz'], 'nicht verwendet', list(tx), list(neu))
        assert len(ids) >= 4, (S['kurz'], 'Paket zu kurz', ids)
        B.L('**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, '
            'forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. '
            'Wechseln geht jederzeit.\n\n' + (S['hinweis'].strip() + '\n\n' if S['hinweis'] else '') + '**Aus dem normalen Lernpfad:**\n\n' + p.get('lehr', ''))
        B.PF(S['kurz'] + '-l', p['titel'], p['beschr'], p['thema'], leicht=S['kurz'])
        B.PK(S['kurz'] + '-l', q['titel'].replace('Übung: ', '', 1), ids, q['thema'], leicht=S['kurz'])
        B.PAKETE[-1]['beschr'] = 'Passt zum Lernpfad „' + p['titel'] + '“. Kurze Aufgaben, jede mit einem Tipp.'
        pf2 += B.PFADE
        pk2 += B.PAKETE
    return pf2, pk2, aufg


if __name__ == '__main__':
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    import physik_pfade_u as U
    z = ['/* erzeugt von physik_leicht_lib.py aus physik_u2 bis u4 und physik_pfade_l*.py, nicht von Hand ändern */']
    for t in U.LEICHT.values():
        z.append(json.dumps(t, ensure_ascii=False, separators=(',', ':')) + ',')
    pathlib.Path(__file__).with_name('physik_u8_leicht.js').write_text('\n'.join(z) + '\n', encoding='utf-8')
    print(len(U.LEICHT), 'leichtere Aufgaben')
