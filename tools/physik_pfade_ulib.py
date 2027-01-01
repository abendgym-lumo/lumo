"""Hilfen zum Schreiben der Physik-Lernpfade für die Unterstufe (2. bis 4. Klasse, AHS und Mittelschule), ab 01.01.2027.
B = BauU(3): B.T(titel, text, graphs), B.A(titel, ids), B.L(text) = Seite für die Lehrkraft, B.PF(kurz, titel, beschr, thema), B.PK(kurz, titel, ids).
Regeln (Johannes, Konzept vom 01.01.2027): Staunen → Was glaubst du? → Ausprobieren → Verstehen → Üben → Rückblick; wenig rechnen, Kopfrechen-Zahlen;
alles muss am Beamer und auf Papier ohne eigenes Gerät gehen; Anrede „du“. 'm' ist die Klasse, 'sek': 1 die Unterstufe.
"""
import re
from physik_pfade_lib import _nb, _trenn as _trennO

_TRENN = """
Ampere|meter Anhalte|weg Aufprall|energie Augen|linse Batterie|anschlüsse Beleuch|tung Beobach|tung Bewegungs|energie Brems|weg Brenn|weite Büro|klammern
Dauer|magnet Elektro|magnet Elektronen|gas Elektronen|mangel Elektronen|überschuss Energie|form Energie|umwandlung Erklä|rung Ergeb|nis Experi|ment
Fahrrad|dynamo Fahrrad|helm Fehler|strom|schalter Flach|batterie Geschwin|digkeit Gewichts|kraft Glüh|lämpchen Glüh|lampe Gummi|ringe Halb|schatten
Kern|schatten Klima|wandel Kohlen|dioxid Kraft|messer Leitungs|schutz|schalter Licht|geschwin|digkeit Licht|quelle Loch|kamera Luft|druck Luft|feuchtig|keit
Luft|teilchen Magnet|feld Mess|gerät Mond|finsternis Mond|phasen Nacht|schicht Netz|haut Nieder|schlag Nord|halb|kugel Photo|voltaik Radio|aktivität
Reaktions|weg Reaktions|zeit Reflexions|gesetz Schall|geschwin|digkeit Schall|quelle Schalt|plan Schutz|leiter Sicher|heits|gurt Sonnen|finsternis
Sonnen|strahlung Spiegel|bild Strahlungs|art Stromkreis|e Strom|kreis Strom|stärke Teilchen|modell Treibhaus|effekt Treibhaus|gase Trommel|fell
Verdamp|fungs|wärme Vermu|tung Verzö|gerung Volt|meter Wärme|dämmung Wärme|leitung Wärme|strahlung Wärme|strömung Wechsel|wirkung Wider|stand
Wind|kraft|werk Wasser|kraft|werk Zentral|heizung Zer|streuungs|linse Sammel|linse Zeit|umstellung Zusammen|hang
Kühlschrank|magnet Lautstärke|regler Bewegungs|melder Temperatur|sensor Helligkeits|sensor Beschleu|nigungs|sensor Touch|screen Haus|haltsgeräte
Alumi|nium|folie Plastik|lineal Holz|löffel Metall|löffel Kunst|stoff Stahl|nagel Knopf|zelle Taschen|lampe Taschen|rechner Wasser|kocher Kopf|hörer
"""
_TW = {w.replace('|', ''): w.replace('|', '\u00ad') for w in _TRENN.split()}


def _trennU(text):
    def zeile(z):
        if not re.match(r'(> )?\|', z):
            return z
        return ''.join(t if t.startswith('[[') else re.sub(r'[A-Za-zÄÖÜäöüß]{9,}', lambda m: _TW.get(m.group(0), m.group(0)), t)
                       for t in re.split(r'(\[\[.*?\]\])', z))
    return '\n'.join(zeile(z) for z in text.split('\n'))


_EINH = r'(?:km/h|m/s|km|cm|mm|nm|µm|m|kg|g|kN|N|kWh|kW|MW|GW|W|kJ|J|mA|A|kV|mV|V|Ω|°C|K|hPa|dB|Hz|kHz|s|min|h|%|€|ml|l|mSv|µSv|Bq|ppm|Uhr|Cent|Lichtjahre|Jahre)'


def _einh(text):
    """geschütztes Leerzeichen zwischen Zahl und Einheit und in großen Zahlen (300 000)"""
    text = re.sub(r'(?<![\d.,])\d{1,3}(?: \d{3})+(?!\d)', lambda m: m[0].replace(' ', '\u00a0'), text)
    return re.sub(r'(?<=\d) (?=' + _EINH + r'(?![A-Za-zäöüÄÖÜß]))', '\u00a0', text)


class BauU:
    def __init__(self, klasse):
        self.m = klasse
        self.PFADE = []
        self.PAKETE = []
        self._s = []
        self._l = None

    def T(self, titel, text, graphs=None):
        # „Frage? [[+]] Antwort“ im Fließtext: [[+]] geht nur in Tabellen und Rechenzeilen, darum eigener Klick-Absatz
        text = '\n'.join(z if z[:1] in '|~>' or ' [[+]] ' not in z else z.replace(' [[+]] ', '\n\n[[Klick]]\n\n') for z in text.split('\n'))
        self._s.append({'typ': 'text', 'titel': titel, 'text': _trennU(_trennO(_nb(_einh(text)))), **({'graphs': graphs} if graphs else {})})

    def A(self, titel, ids):
        self._s.append({'typ': 'aufgaben', 'titel': titel, 'aufgaben': ids})

    def L(self, text):
        """„So unterrichtest du das“: nur für die Lehrkraft"""
        self._l = _trennU(_trennO(_nb(_einh(text))))

    def PF(self, kurz, titel, beschr, thema, leicht=None):
        """leicht = Kürzel des normalen Lernpfads, zu dem dieser die leichtere Fassung ist (gleicher Titel, Kennzeichen nur für die Lehrkraft)"""
        d = {'id': 'v-pu%d-%s' % (self.m, kurz), 'sek': 1, 'm': self.m, 'v': 1, 'titel': titel, 'beschr': beschr, 'thema': thema}
        if leicht:
            d['leicht'] = 'v-pu%d-%s' % (self.m, leicht)
        if self._l:
            d['lehr'] = self._l
        d['schritte'] = self._s
        self.PFADE.append(d)
        self._s = []
        self._l = None

    def PK(self, kurz, titel, ids, thema, leicht=None):
        d = {'id': 'pk-pu%d-%s' % (self.m, kurz), 'sek': 1, 'm': self.m, 'v': 1, 'titel': 'Übung: ' + titel, 'thema': thema,
             'beschr': 'Passt zum Lernpfad „' + titel + '“. Zuerst leichte Aufgaben, dann Training, am Schluss etwas zum Knobeln.', 'aufgaben': ids}
        if leicht:
            d['leicht'] = 'pk-pu%d-%s' % (self.m, leicht)
        self.PAKETE.append(d)
