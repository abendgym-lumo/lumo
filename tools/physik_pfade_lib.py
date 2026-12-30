"""Hilfen zum Schreiben der Physik-Lernpfade (physik_pfade_m1_*.py, physik_pfade_m2_*.py). Von physik_pfade_m1.py und physik_pfade_m2.py gesammelt.
Textformat wie physik_pfade_gen.py: **fett**, [[Klick]], [[Animation name]], [[Bild name]], [[Grafik N]], > Merkbox, > ~ Formel,
| a | b | Tabelle, [[Zähler | Nenner]], ~ Rechnung, [[Lernpfad: Titel]].
"""


def _nb(text):
    """> ~-Zeilen: geschützte Leerzeichen vor Operatoren und in Klammern (wie patch100)."""
    out = []
    for z in text.split('\n'):
        if not z.startswith('> ~ '):
            out.append(z)
            continue
        f = z[4:]
        r = ''
        tiefe = 0
        for i, c in enumerate(f):
            if c in '([':
                tiefe += 1
            elif c in ')]':
                tiefe -= 1
            if c != ' ':
                r += c
                continue
            vor = f[i - 1] if i else ''
            nach = f[i + 1] if i + 1 < len(f) else ''
            if vor == '|' or nach == '|':
                r += ' '
            elif nach in '=·−+±<>≤≥≈' or vor in '·' or tiefe > 0:
                r += '\u00a0'
            else:
                r += ' '
        out.append('> ~ ' + r)
    return '\n'.join(out)


class Bau:
    """B = Bau(1): B.T(titel, text, graphs), B.A(titel, ids), B.PF(kurz, titel, beschr, thema), B.PK(kurz, titel, ids, thema)."""

    def __init__(self, modul):
        self.m = modul
        self.PFADE = []
        self.PAKETE = []
        self._s = []

    def T(self, titel, text, graphs=None):
        self._s.append({'typ': 'text', 'titel': titel, 'text': _nb(text), **({'graphs': graphs} if graphs else {})})

    def A(self, titel, ids):
        self._s.append({'typ': 'aufgaben', 'titel': titel, 'aufgaben': ids})

    def PF(self, kurz, titel, beschr, thema):
        # Richtzeit wie bei den Kernphysik-Lernpfaden (7 Schritte etwa 35 Minuten, 13 Schritte etwa 60); die Kursansicht liest „Etwa N Minuten“ aus beschr
        n = len(self._s)
        if 'Minuten' not in beschr:
            beschr = beschr.rstrip() + ' Etwa %d Minuten.' % (5 * round((35 + (n - 7) * 4.2) / 5))
        self.PFADE.append({'id': 'v-ph%d-%s' % (self.m, kurz), 'm': self.m, 'v': 1,
                           'neu': 'Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.',
                           'titel': titel, 'beschr': beschr, 'thema': thema, 'schritte': self._s})
        self._s = []

    def PK(self, kurz, titel, ids, thema):
        self.PAKETE.append({'id': 'pk-ph%d-%s' % (self.m, kurz), 'm': self.m, 'v': 1,
                            'neu': 'Fassung 1: Hausübung für etwa eine Woche, zuerst leichte Aufgaben, dann Verstehen, Abschätzen, Anwenden und Stellung nehmen.',
                            'titel': 'Übung: ' + titel, 'thema': thema,
                            'beschr': 'Passt zum Lernpfad „' + titel + '“. Hausübung für etwa eine Woche: zuerst leichte Aufgaben zum Einstieg, dann Aufgaben zum Verstehen, Abschätzen, Anwenden und Stellung nehmen.',
                            'aufgaben': ids})
