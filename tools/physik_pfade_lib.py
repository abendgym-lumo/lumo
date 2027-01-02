"""Hilfen zum Schreiben der Physik-Lernpfade (physik_pfade_m1_*.py, physik_pfade_m2_*.py). Von physik_pfade_m1.py und physik_pfade_m2.py gesammelt.
Textformat wie physik_pfade_gen.py: **fett**, [[Klick]], [[Animation name]], [[Bild name]], [[Grafik N]], > Merkbox, > ~ Formel,
| a | b | Tabelle, [[Zähler | Nenner]], ~ Rechnung, [[Lernpfad: Titel]].
"""
import re

# Weiche Trennstellen für lange Wörter in Tabellen (sonst sind die Tabellen am Handy breiter als der Bildschirm)
_TRENN = """
Fall|beschleu|nigung Stern|schnuppe Knautsch|zone Dreh|moment Strom|stärke Träg|heits|moment Gegen|über Schwingungs|dauer Impuls|änderung Feder|konstante Bogen|sekunden Gravita|tions|konstante Ablenk|magnete Alltags|kräfte Alpha|zerfall Anfangs|masse Anregungs|frequenz Astro|nomische Auslen|kungen Bahn|geschwin|digkeit Beleuch|tungs|stärke
Anziehungs|kraft Beschleu|niger Beschleu|nigung Bewegungs|energie Bezugs|system Blitz|ableiter Coulomb|kraft Dauer|magneten Dielek|trikum Donau|kraftwerk Doppel|sterne
Dreh|impuls|erhaltung Druck|unterschied Dämme|rungs|schalter Eigen|frequenz Elektro|motor Elektron|volt Elementar|ladung Elementar|magnete
End|geschwin|digkeit Energie|differenz Energie|erhaltung Energie|formen Energie|lücke Energie|niveau Ereignis|horizont Fern|bedienung Finger|abdruck
Gang|unterschied Gas|entladung Gegen|richtung Gegen|spieler Gesamt|impuls Gesamt|widerstand Geschwin|digkeit Gewichts|kraft Glas|schüssel
Gleich|gewicht Gleich|gewichts|lage Gleich|schritt Gravita|tions|feld Gravita|tions|gesetz Gravita|tions|wellen Grenz|frequenz Grund|schwin|gung
Grund|zustand Halbwerts|zeiten Hand|stoppuhr Helium|brennen Herzkammer|flimmern Himmels|körper Hoch|spannung Holz|stäbchen Höhen|unterschied
Impuls|erhaltung Induktions|herd Induktions|strom Inertial|system Interferenz|muster Isolier|schicht Jahres|zeiten Jupiter|monde Kern|kraftwerk
Knautsch|zone Knoten|abstand Kreis|bewegung Kühlschrank|magnet Ladungs|erhaltung Ladungs|verschie|bung Leitungs|sicherung Leucht|schicht
Leuchtstoff|lampe Licht|ablenkung Licht|geschwin|digkeit Licht|schranke Licht|schranken Longitu|dinal|welle Lorentz|kraft Luft|widerstand
Längen|kontrak|tion Magnet|felder Magnet|resonanz Massen|spektro|meter Meeres|schildkröten Metall|gehäuse Metall|löffel Metall|scheibe Mikro|sekunden
Mikrowellen|herd Milli|sekunden Muskel|krampf Natrium|lampe Neutronen|stern Nullpunkts|energie Photo|synthese Photo|voltaik Photo|voltaik|modul
Plane|tarischer Planeten|schleife Platten|konden|sator Polari|sation Polarisa|tions|filter Polari|siertes Pressluft|hammer Quanten|sprung
Quanten|sprünge Quecksilber|dampf Rastertunnel|mikroskop Reaktions|weg Relativi|täts|prinzip Resonanz|kasten Resonanz|kurve Rest|magnetis|mus
Rot|verschie|bung Röntgen|licht Satelliten|uhr Schall|quelle Schmerz|grenze Schnell|formel Schutz|leiter Schwere|losigkeit Schwing|kreis Schwin|gungen
Schwingungs|dauer Schwingungs|richtung Signal|spannung Sonnen|brille Sonnen|massen Sonnen|oberfläche Sonnen|system Spann|energie Spannungs|quelle
Spektral|klasse Spektral|linien Spiege|lungen Stern|atmosphäre Stern|temperatur Strahlungs|art Streifen|muster Strom|erzeugung Strom|rechnung
Teilchen|bewegung Teilchen|verhalten Transversal|welle Transversal|wellen Trägheits|moment Tunnel|effekt Umgebungs|wärme Unabhängig|keits|prinzip
Verlän|gerung Verschie|bung Wahrschein|lichkeit Wasch|maschine Wasser|kraftwerk Wasser|kreislauf Wasser|modell Wasserstoff|brennen Wechsel|strom
Wechsel|wirkung Wellen|gleichung Wellen|länge Ausbrei|tungs|geschwin|digkeit Verstär|kung Auslö|schungn Wellen|modell Wellen|verhalten Winkel|geschwin|digkeit Wirbelstrom|bremse Wirbel|ströme Wirkungs|grad
Wärmebild|kamera Wärme|kraftwerke Zeit|dilata|tion Zucker|gehalt Zucker|lösung Zusammen|halt beschleu|nigen beschleu|nigt elektro|magnetisch
elektro|magnetische entgegen|gesetzt ferro|magnetisch geo|stationär geo|zentrisch gleich|berechtigt gleich|förmig gleich|namiger helio|zentrisch
hinter|einander kontinu|ierlich lebens|gefährlich leucht|kräftig leucht|kräftiger longitu|dinal photo|chemisch proportio|nal ungleich|namig
un|magnetisch zusammen|gesetzt Äquipotential|flächen Äquivalenz|prinzip Überhol|effekt über|einander
Formel|zeichen Basis|einheit Serien|schaltung Parallel|schaltung Billard|kugeln Curling|steine elasti|scher unelasti|scher Voll|zylinder
Hohl|zylinder Hangab|triebs|kraft Normal|kraft Haft|reibung Gleit|reibung Roll|reibung Kohlen|stoff Sauer|stoff Wasser|stoff
Super|novae Radio|wellen Mikro|wellen Entste|hung ionisie|rend Wasser|kocher Bezeich|nung konstruk|tiv destruk|tiv
Interfe|renz Wellen|länge
"""
_TW = {w.replace('|', ''): w.replace('|', '\u00ad') for w in _TRENN.split()}


def _trenn(text):
    """Trennstellen nur in Tabellenzeilen, nie in [[…]] (Verweise, Bilder)."""
    def zeile(z):
        if not re.match(r'(> )?\|', z):
            return z
        return ''.join(t if t.startswith('[[') else re.sub(r'[A-Za-zÄÖÜäöüß\u00ad]{10,}', lambda m: _TW.get(m.group(0), m.group(0)), t)
                       for t in re.split(r'(\[\[.*?\]\])', z))
    return '\n'.join(zeile(z) for z in text.split('\n'))


def _nb(text):
    """> ~-Zeilen: geschützte Leerzeichen vor Operatoren und in Klammern (wie patch100)."""
    out = []
    for z in text.split('\n'):
        if not z.startswith('> ~ '):
            out.append(z)
            continue
        f = re.sub(r' {3,}', '\u2003 \u2003', z[4:])  # mehrere Formeln in einer Zeile sichtbar trennen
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
        self._s.append({'typ': 'text', 'titel': titel, 'text': _trenn(_nb(text)), **({'graphs': graphs} if graphs else {})})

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
