"""Hilfen für die eigenen Physik-Lernpfade der AHS-Oberstufe (Tagesschule, ab 02.01.2027): physik_pfade_o_*.py.
B = BauO('5', 'Energie und Nachhaltigkeit', 1): Klasse, Thema, Modul der Aufgabenbank (1 oder 2).
Aufgaben stehen direkt beim Schritt: A('Übung 1', [mc(…), tab(…)]). Ihre id ist po-<Lernpfad>-<Kürzel>; B.neu('pv') setzt den Lernpfad.
Welche Klasse was bekommt, steht in tools/oberstufe.js. Animationen po… und Bilder 'po-…': tools/physik_patch700/5*.js."""
import re
from physik_pfade_lib import _trenn, _nb, _TW
from physik_pfade_ulib import _einh, _trennU, _trennO

_TR = """Energie|form Energie|fluss Wirkungs|grad Wärme|strahlung Wasser|kraft Wind|kraft Pump|speicher Spitzen|last Grund|last Speicher|see Haushalts|strom Treib|haus|gase Treib|hausgas
Kohlen|stoff|dioxid Strahlungs|bilanz Rück|kopplung Wolken|decke Wasser|dampf Gesamt|wirkungs|grad Energie|träger Brenn|stoffzelle Roll|widerstand Perso|nen|kilo|meter Mess|unsicher|heit Mittel|wert
Schein|experten Logik|fehler Verschwörungs|mythen Unerfüll|bare Rosinen|picken Anpas|sung Klima|schutz Klima|modell Leitungs|schutz|schalter Fehler|strom Schutz|erdung Induk|tion Wirbel|strom Spulen Konden|sator Transis|tor
Halb|leiter Durch|lass|richtung Sperr|richtung Basis|strom Kollek|torstrom Mikro|controller Beleuch|tung Bewegungs|melder Feuchtig|keits|sensor Größen|ordnung Milch|straße Atom|kern Sonnen|system Wärme|kapazität Volumens|arbeit
Kühl|schrank Wärme|pumpe Wärme|kraft|maschine Total|reflexion Brech|zahl Brechungs|winkel Einfalls|winkel Glas|faser Schwer|punkt Hebel|arm Dreh|achse Kraft|arm Last|arm
Röntgen|bild Compu|ter|tomo|grafie Szinti|gramm Strahlen|therapie Ultra|schall Magnet|resonanz Kontrast|mittel Halbwerts|zeit Teil|chen Anti|teilchen Neu|trino Elektro|magne|tische Gravi|tation Wechsel|wirkung Hinter|grund|strahlung Galaxien|flucht
Entfer|nung Flucht|geschwin|dig|keit Gravitations|welle Quanten|computer Exo|planet Supra|leitung Ionen|strahlen Linear|beschleu|niger
Lage|energie Auf|prall Stark|regen Foto|voltaik Photo|voltaik Einfluss Landschaft Austausch|teilchen Wechsel|wirkung Quanten|krypto|grafie Quanten|sensoren Kleinwasser|kraftwerk Erzeu|gung Licht|geschwin|dig|keit Arbeits|weise Wirkungs|grad
Leitungs|schutz|schalter Schutz|leiter Temperatur|änderung Auto|batterie Schwanger|schaft Magnet|feld elektro|magne|tisch Elektron-Neutrino zusammen|drücken ausdehnen Durch|messer Induktions|herd Batterie Wider|stand Gleich|strom Ein|schalten Schwell|spannung Gleich|richter Vor|wider|stand ge|trennten Über|hitzen Lauf|wasser"""
for w in _TR.split():
    _TW.setdefault(w.replace('|', ''), w.replace('|', '\u00ad'))


class BauO:
    def __init__(self, klasse, thema, modul):
        self.m, self.th, self.tm = int(klasse), thema, modul
        self.PFADE, self.PAKETE, self.AUFG = [], [], []
        self._s, self.k = [], ''

    def neu(self, kurz, thema=None):
        assert not self._s, self.k
        self.k = kurz
        if thema:
            self.th = thema

    def T(self, titel, text, graphs=None):
        text = '\n'.join(z if z[:1] in '|~>' or ' [[+]] ' not in z else z.replace(' [[+]] ', '\n\n[[Klick]]\n\n') for z in text.split('\n'))
        self._s.append({'typ': 'text', 'titel': titel, 'text': _trenn(_trennU(_trennO(_nb(_einh(text))))), **({'graphs': graphs} if graphs else {})})

    def A(self, titel, ids):
        self._s.append({'typ': 'aufgaben', 'titel': titel, 'aufgaben': ids})

    def PF(self, titel, beschr):
        n = len(self._s)
        beschr += ' Etwa %d Minuten.' % (5 * round((35 + (n - 7) * 4.2) / 5))
        self.PFADE.append({'id': 'v-po-' + self.k, 'm': self.m, 'v': 1, 'titel': titel, 'beschr': beschr, 'thema': self.th, 'schritte': self._s})
        self._s, self._t = [], titel

    def PK(self, ids):
        self.PAKETE.append({'id': 'pk-po-' + self.k, 'm': self.m, 'v': 1, 'titel': 'Übung: ' + self._t, 'thema': self.th,
                            'beschr': 'Passt zum Lernpfad „' + self._t + '“. Hausübung für etwa eine Woche: zuerst leichte Aufgaben zum Einstieg, dann Aufgaben zum Verstehen, Abschätzen, Anwenden und Stellung nehmen.', 'aufgaben': ids})

    # ---- Aufgaben
    def _a(self, k, ti, text, hint, lsg, **d):
        i = 'po-%s-%s' % (self.k, k)
        d = {'id': i, 'm': self.tm, 'th': self.th, 'ti': ti, 'text': _einh(text), 'hint': _einh(hint), 'lsg': _einh(lsg), **d}
        self.AUFG.append(d)
        return i

    def mc(self, k, ti, text, opts, fb, hint, lsg, **d):
        """erste Antwort ist richtig; fb = Rückmeldungen zu den drei falschen"""
        assert len(opts) == 4 and len(fb) == 3, k
        return self._a(k + '-mc', ti, text, hint, lsg, typ='mc', opts=[_einh(o) for o in opts], fb=[''] + [_einh(f) for f in fb], **d)

    def tab(self, k, ti, text, rows, hint, lsg, gen=None, fe=None, **d):
        """rows wie tab; '?5' = Feld. gen: Toleranzen, sonst 2 % des Werts"""
        z = [float(c[1:].replace(',', '.').replace('−', '-')) for r in rows for c in r if str(c).startswith('?')]
        return self._a(k + '-tab', ti, text, hint, lsg, typ='tabelle', tab=[[c if str(c).startswith('?') else re.sub(r'[A-Za-zÄÖÜäöüß]{9,}', lambda m: _TW.get(m.group(0), m.group(0)), _einh(str(c))) for c in r] for r in rows],
                       gen=gen or [max(round(abs(x) * .02, 6), 1e-6) for x in z], fol={}, fe={str(a): b for a, b in (fe or {}).items()}, **d)

    def zu(self, k, ti, text, paare, hint, lsg, **d):
        return self._a(k + '-zuord', ti, text, hint, lsg, typ='zuord', paare=[[_einh(a), _einh(b)] for a, b in paare], **d)

    def lue(self, k, ti, text, hint, lsg, **d):
        return self._a(k + '-luecke', ti, text, hint, lsg, typ='luecke', **d)

    def ein(self, k, ti, text, felder, karten, hint, lsg, **d):
        return self._a(k + '-ein', ti, text, hint, lsg, typ='einordnen', felder=[{'t': f} for f in felder], karten=[[_einh(a), b] for a, b in karten], **d)

    def re(self, k, ti, text, vars, f, u, hint, lsg, err=None, **d):
        return self._a(k, ti, text, hint, lsg, vars={a: {'w': w} for a, w in vars.items()}, f=f, u=u, err=err or [], **d)
