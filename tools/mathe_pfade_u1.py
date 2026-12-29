"""Lernpfade für die Unterstufe, 1. Klasse (sek 1). Wird von tools/mathe_pfade_gen.py importiert.

Auftrag von Johannes (29.12.2026, 18:05): „mache dich bitte an die Arbeit für die Unterstufe“, Beginn mit 1.1 bis 1.5 des Konzepts
(Lehrplan AHS-Unterstufe und Mittelschule 2023). 18:06: „die schüler sollen ja probieren, experimentieren. Vielleicht geht das da auch spielerisch“.
Regeln: In jedem Lernpfad ein Werkzeug zum Ausprobieren und ein Spiel. Alles geht auch am Beamer und auf Papier, ohne eigenes Gerät und
ohne Taschenrechner. Kurze Sätze, Alltag von Zehnjährigen, zuerst das Zahlenbeispiel, dann die Merkbox. Kein Hinweis auf Module oder Matura.
'm' ist hier die Klasse, 'sek': 1 die Unterstufe. Textformat wie in mathe_pfade_gen.py.
"""
import re
from mathe_pfade_m1 import _nb

PFADE = []
PAKETE = []
_s = []


def _tn(text):
    """Tausender-Abstand geschützt: 384 400"""
    return re.sub(r'(?<![\d.,])\d{1,3}(?: \d{3})+(?!\d)', lambda m: m[0].replace(' ', '\u00a0'), text)


def _rz(text):
    """Rechenzeichen im Fließtext und in Tabellen nicht vom Rechenausdruck trennen (Umbruch nur beim =)"""
    r = lambda z: z if z.startswith('~') or z.startswith('> ~') else re.sub(r'(?<=[\d)€?]) ([+−·:]) (?=[\d(?])', '\u00a0\\1\u00a0', z)
    return '\n'.join(r(z) for z in text.split('\n'))


def T(titel, text):
    _s.append({'typ': 'text', 'titel': titel, 'text': _nb(_rz(_tn(text)))})


def A(titel, ids):
    _s.append({'typ': 'aufgaben', 'titel': titel, 'aufgaben': ids})


def P(id_, titel, beschr):
    global _s
    PFADE.append({'id': id_, 'sek': 1, 'm': 1, 'v': 1, 'titel': titel, 'beschr': beschr, 'schritte': _s})
    _s = []


# ---------------------------------------------------------------------------
# 1.1  Daten sammeln und darstellen (Daten und Zufall): Urliste, Strichliste, absolute Häufigkeit, Säulen-, Balkendiagramm, Piktogramm
#      Animation usumfrage, Bilder us-strich, us-saeulen, us-balken, us-pikto, us-fehler (patch400).
# ---------------------------------------------------------------------------
T('Worum geht es?', """Die 1B plant ihre Station beim Sportfest. Jedes Kind schreibt **eine** Sportart auf einen Zettel. Das steht auf den Zetteln:

Fußball, Tanzen, Schwimmen, Fußball, Klettern, Radfahren, Fußball, Schwimmen, Klettern, Fußball, Schwimmen, Tanzen, Fußball, Klettern, Fußball, Schwimmen, Schwimmen, Klettern, Fußball, Radfahren, Klettern, Schwimmen, Tanzen, Fußball

**Welche Sportart ist am beliebtesten? Schätz, ohne zu zählen.**

[[Klick]]

So eine ungeordnete Sammlung heißt **Urliste**. Da sieht man nichts auf einen Blick. In diesem Lernpfad bringst du Ordnung hinein und machst ein Bild daraus.""")

T('Strichliste und Häufigkeit', """Geh die Urliste der Reihe nach durch. Für jeden Zettel machst du **einen Strich**. Der fünfte Strich geht quer. So entstehen Fünferpäckchen, und du zählst schneller.

[[Klick]]

[[Bild us-strich]]

Fußball kommt 8-mal vor. Man sagt: Die **absolute Häufigkeit** von Fußball ist 8.

[[Klick]]

**Summencheck:** Zähl alle Häufigkeiten zusammen.

~ 8 + 6 + 5 + 3 + 2 = 24

In der 1B sind 24 Kinder. Kein Zettel ist verloren gegangen.

[[Klick]]

> **Die absolute Häufigkeit** sagt, wie oft eine Antwort vorkommt.
> Die Summe aller Häufigkeiten ist die Anzahl aller Antworten.""")

T('Ein Bild sagt mehr', """Aus den Häufigkeiten kannst du ein Diagramm zeichnen. Dafür gibt es mehrere Möglichkeiten.

[[Spalten]]

**Säulendiagramm:** Die Säulen stehen.

[[Bild us-saeulen]]

[[Spalte]]

**Balkendiagramm:** Die Balken liegen.

[[Bild us-balken]]

[[/Spalten]]

**Lies ab:** Wie viele Stimmen hat Klettern? Um wie viele Stimmen ist Schwimmen beliebter als Tanzen?

[[Klick]]

Klettern hat 5 Stimmen: Die Säule endet zwischen 4 und 6. Schwimmen hat um 6 − 3 = 3 Stimmen mehr als Tanzen.""")

T('Das Piktogramm', """Ein **Piktogramm** ist ein Diagramm aus kleinen Bildern.

[[Bild us-pikto]]

Ein ganzer Kreis steht für 2 Stimmen. **Wofür steht ein halber Kreis?**

[[Klick]]

Ein halber Kreis steht für 1 Stimme. Klettern hat 2 ganze Kreise und einen halben:

~ 2 · 2 + 1 = 5

[[Klick]]

> **So wird ein Diagramm gut:**
> • Es hat eine Überschrift, und man sieht, was gezählt wurde.
> • Die Achse beginnt bei 0 und geht in gleich großen Schritten weiter.
> • Alle Säulen sind gleich breit. Bei einem Piktogramm steht dabei, was ein Bild bedeutet.""")

T('Probier es aus', """[[Animation usumfrage]]

**Zuerst ausprobieren:** Bau das Ergebnis der 1B nach: 8, 6, 5, 3 und 2 Stimmen. Was ändert sich, wenn du zwischen Säulen und Balken wechselst?

**Dann Detektiv spielen:** Starte das Rätsel. Du kennst nur die Hinweise. Wie viele Stimmen hat jede Sportart?

[[Klick]]

**Eure eigene Umfrage:** Überlegt euch eine Frage mit höchstens fünf Antworten, zum Beispiel: Welches Obst magst du am liebsten? Jedes Kind hat genau eine Stimme. Macht im Heft eine Strichliste und zeichnet ein Säulendiagramm. Nehmt für jedes Kind ein Kästchen.""")

A('Übung 1', ['u1-da-1-strich', 'u1-da-1-begriffe', 'u1-da-1-tiere', 'u1-da-1-eis'])

T('Finde den Fehler', """Emil hat 22 Kinder nach ihrem Haustier gefragt: Hund 6, Katze 9, Hamster 4, Fische 3. So sieht sein Diagramm aus:

[[Bild us-fehler]]

**Was hat Emil falsch gemacht? Such mindestens zwei Fehler.**

[[Klick]]

| Schau auf … | [[?]] Fehler |
| die Achse | Die Schritte sind verschieden: 0, 2, 4, 5, 10. So kann man die Höhen nicht vergleichen. |
| die Breite der Säulen | Eine Säule ist breiter. Hamster sieht wichtiger aus, als er ist. |
| die Überschrift | Sie fehlt. Niemand weiß, was gezählt wurde. |

[[Klick]]

**Im Heft:** Zeichne das Diagramm richtig. Welche Schritte nimmst du für die Achse?""")

A('Übung 2', ['u1-da-2-schulweg', 'u1-da-2-regen', 'u1-da-2-achse', 'u1-da-2-obst'])

T('Das Wichtigste auf einen Blick', """| Wort | Bedeutung |
| Urliste | alle Antworten, noch ungeordnet |
| Strichliste | ein Strich pro Antwort, in Fünferpäckchen |
| absolute Häufigkeit | wie oft eine Antwort vorkommt |
| Säulendiagramm | Säulen stehen |
| Balkendiagramm | Balken liegen |
| Piktogramm | kleine Bilder, jedes steht für eine bestimmte Anzahl |

**Typische Fehler:** auf den Summencheck vergessen; die Achse nicht in gleichen Schritten beschriften; beim Piktogramm nur die Bilder zählen und nicht schauen, wofür ein Bild steht.""")

A('Selbsttest', ['u1-da-st-liste', 'u1-da-st-buecher', 'u1-da-st-luecke', 'u1-da-st-faecher', 'u1-da-st-ausflug'])
P('v-u1-daten', 'Daten sammeln und darstellen',
  'Eine Umfrage auswerten: Urliste, Strichliste und absolute Häufigkeit, dann Säulendiagramm, Balkendiagramm und Piktogramm. '
  'Mit Umfrage-Baukasten und Rätsel „Diagramm-Detektiv“. Etwa 100 Minuten.')

# ---------------------------------------------------------------------------
# 1.2  Große Zahlen und Stellenwerte (Zahlen und Maße)
#      Animationen usstellen, ustreffer, usrunden; Bilder us-mond, us-strahlk (patch400).
# ---------------------------------------------------------------------------
A('Startcheck', ['u1-gz-0-start'])

T('Worum geht es?', """[[Bild us-mond]]

Der Mond ist etwa 384 400 km von der Erde entfernt. **Wie liest du diese Zahl? Und wie viel ist die Ziffer 8 hier wert?**

[[Klick]]

Man liest: **dreihundert­vierundachtzig­tausend­vierhundert**. Der Trick: Teil die Zahl von rechts in Dreierpäckchen.

| 384 | 400 |
| Tausender | Hunderter, Zehner, Einer |

[[Klick]]

Die 8 ist hier 80 000 wert. Die beiden Vierer sehen gleich aus. Der linke ist aber 4 000 wert, der rechte nur 400. **Es kommt darauf an, wo eine Ziffer steht.**""")

T('Die Stellenwerttafel', """[[Animation usstellen]]

**Forscherfragen:** Leg die Plättchen am Bildschirm oder zeichne die Tafel ins Heft.

| Frage | [[?]] Antwort |
| Wie viele Plättchen brauchst du für 304? | [[?]] 3 + 0 + 4 = 7 |
| Du nimmst ein Plättchen von den Hundertern und legst es zu den Zehnern. Was passiert? | [[?]] Die Zahl wird um 90 kleiner. |
| Du legst zehn Plättchen zu den Einern. Was kannst du tun? | [[?]] Bündeln: 10 Einer sind 1 Zehner. |

[[Klick]]

Dann löst du die **Aufträge** im Werkzeug.""")

T('Unser Zahlensystem', """> **Stellenwertsystem:** Zehn Stück von einer Stelle ergeben ein Stück von der nächsten Stelle links.
> Eine Ziffer ist umso mehr wert, je weiter links sie steht. Leere Stellen bekommen eine 0.

[[Klick]]

| Stelle | Wert |
| E: Einer | 1 |
| Z: Zehner | 10 |
| H: Hunderter | 100 |
| T: Tausender | 1 000 |
| ZT: Zehntausender | 10 000 |
| HT: Hunderttausender | 100 000 |
| M: Million | 1 000 000 |

[[Klick]]

**Und noch größer?** 1 000 Millionen sind eine **Milliarde**: 1 000 000 000. Auf der Erde leben etwa 8 Milliarden Menschen.

[[Klick]]

Zerleg eine Zahl nach ihren Stellen. So siehst du, wie viel jede Ziffer wert ist:

~ 30 407 = 30 000 + 400 + 7""")

A('Übung 1', ['u1-gz-1-schreiben', 'u1-gz-1-stelle', 'u1-gz-1-zerlegen', 'u1-gz-1-plaettchen'])

T('Der Zahlenstrahl', """Auf dem Zahlenstrahl hat jede Zahl ihren Platz. **Weiter rechts heißt größer.**

[[Bild us-strahlk]]

Für „ist kleiner als“ schreibt man **<**, für „ist größer als“ schreibt man **>**. Die Spitze zeigt immer zur kleineren Zahl.

~ 300 < 800
~ 800 > 300

[[Klick]]

**Welche Zahl ist größer: 9 080 oder 8 900?**

[[Klick]]

Vergleich zuerst die Stelle ganz links: 9 Tausender sind mehr als 8 Tausender. Also ist 9 080 > 8 900. Sind die Ziffern gleich, gehst du eine Stelle weiter nach rechts.""")

T('Spiel: Triff die Zahl', """[[Animation ustreffer]]

Hier hat der Strahl fast keine Striche. Du musst **schätzen**. Fünf Runden, jede bringt höchstens 10 Punkte.

**Zu zweit:** Eine Person sagt, wo der Zeiger hin soll, die andere bewegt ihn. Danach tauscht ihr. Wer schafft mehr als 40 Punkte?

[[Klick]]

**Ohne Bildschirm:** Zeichnet einen 10 cm langen Strahl von 0 bis 1 000. Eine Person nennt eine Zahl, die andere zeigt darauf. Dann messt ihr nach: 1 cm ist 100 wert.""")

T('Runden', """Du erzählst: „Beim Lauf waren 3 467 Leute dabei.“ Oft genügt es ungefähr. **Welcher Hunderter liegt näher bei 3 467?**

[[Klick]]

[[Animation usrunden]]

Die Kugel rollt zu 3 500. Das ist der nähere Hunderter. Man schreibt **≈** und liest „ungefähr gleich“:

~ 3 467 ≈ 3 500

[[Klick]]

> **Runden:** Schau auf die Ziffer **rechts neben** der Stelle, auf die du rundest.
> 0, 1, 2, 3, 4: abrunden
> 5, 6, 7, 8, 9: aufrunden

[[Klick]]

| 3 467 gerundet auf | [[+]] schau auf | [[+]] Ergebnis |
| Zehner | [[+]] 7 Einer | [[+]] 3 470 |
| Hunderter | [[+]] 6 Zehner | [[+]] 3 500 |
| Tausender | [[+]] 4 Hunderter | [[+]] 3 000 |""")

T('Römische Zahlen', """An alten Häusern und auf manchen Uhren stehen römische Zahlen. Die Römer hatten keine Stellen und keine Null. Sie hatten **Zeichen**:

| I | V | X | L | C | D | M |
| 1 | 5 | 10 | 50 | 100 | 500 | 1 000 |

[[Klick]]

Steht ein kleineres Zeichen **rechts**, wird es dazugezählt. Steht es **links**, wird es abgezogen.

| Zahl | [[+]] Rechnung | [[+]] Wert |
| XII | [[+]] 10 + 1 + 1 | [[+]] 12 |
| IX | [[+]] 10 − 1 | [[+]] 9 |
| XLVI | [[+]] 40 + 5 + 1 | [[+]] 46 |

[[Klick]]

**Warum schreiben wir heute nicht mehr so?** Versuch einmal, XLVI + XIV untereinander zu addieren. Mit Stellen und der Null geht das Rechnen viel leichter: 46 + 14 = 60.

[[Klick]]

**Für Interessierte:** Schreib dein Geburtsjahr mit römischen Zahlen. 2015 = 2000 + 10 + 5 wird zu MMXV.""")

A('Übung 2', ['u1-gz-2-strahl', 'u1-gz-2-ordnen', 'u1-gz-2-runden', 'u1-gz-2-schranken', 'u1-gz-2-sinnvoll', 'u1-gz-2-rom'])

T('Das Wichtigste auf einen Blick', """| Thema | Merke |
| Große Zahlen lesen | von rechts in Dreierpäckchen teilen |
| Stellenwert | 10 Einer = 1 Zehner, 10 Zehner = 1 Hunderter, … |
| Million, Milliarde | 1 000 000 und 1 000 000 000 |
| < und > | Die Spitze zeigt zur kleineren Zahl. |
| Runden | Ziffer rechts daneben: 0 bis 4 ab, 5 bis 9 auf |
| Römische Zahlen | rechts dazuzählen, links abziehen |

**Typische Fehler:** leere Stellen vergessen (siebentausend­fünfzehn ist 7 015, nicht 715); in mehreren Schritten runden; beim Zahlenstrahl nicht schauen, wie viel ein Strich wert ist.""")

A('Selbsttest', ['u1-gz-st-schreiben', 'u1-gz-st-strahl', 'u1-gz-st-luecke', 'u1-gz-st-ziffern', 'u1-gz-st-gerundet'])
P('v-u1-zahlen', 'Große Zahlen und Stellenwerte',
  'Zahlen bis zur Milliarde lesen und schreiben, Stellenwerttafel, Zahlenstrahl, vergleichen, runden und römische Zahlen. '
  'Mit Plättchen-Tafel, Rundungsberg und dem Spiel „Triff die Zahl“. Etwa 150 Minuten.')

# ---------------------------------------------------------------------------
# 1.3  Addieren und Subtrahieren (Zahlen und Maße)
#      Animationen ussprung, usplus, usziel; Bilder us-sticker, us-diff (patch400).
# ---------------------------------------------------------------------------
A('Startcheck', ['u1-pm-0-start'])

T('Worum geht es?', """Sara und Luka sammeln Sticker. Sara hat 47, Luka hat 85.

[[Bild us-sticker]]

**Wie viele Sticker fehlen Sara, damit sie gleich viele hat wie Luka? Wie rechnest du?**

[[Klick]]

Die Antwort ist 38. Es gibt mehrere Wege, sich das vorzustellen:

| So denkst du | So schreibst du |
| **Ergänzen:** Was fehlt von 47 auf 85? | 47 + 38 = 85 |
| **Unterschied:** Wie weit liegen 47 und 85 auseinander? | 85 − 47 = 38 |
| **Abziehen:** Luka verschenkt 47. Was bleibt? | 85 − 47 = 38 |

[[Klick]]

Minus heißt also nicht immer „weg“. Such dir den Weg aus, der gerade am besten passt.""")

T('Sprünge am Zahlenstrahl', """[[Animation ussprung]]

**Mit möglichst wenigen Sprüngen ans Ziel:** Du darfst um 1 oder um 10 springen, vorwärts und rückwärts. Wie viele Sprünge brauchst du von 47 bis 85?

[[Klick]]

Es geht mit 6 Sprüngen: viermal 10 vor und zweimal 1 zurück.

~ 47 + 10 + 10 + 10 + 10 − 1 − 1 = 85

[[Klick]]

Das hilft beim **Kopfrechnen**: zuerst ein großer Sprung, dann verbessern.

~ 47 + 38 = 47 + 40 − 2 = 87 − 2 = 85""")

T('Fachwörter und Umkehrung', """| Rechnung | Fachwörter |
| 47 + 38 = 85 | Summand + Summand = **Summe** |
| 85 − 47 = 38 | Minuend − Subtrahend = **Differenz** |

[[Klick]]

Addieren und Subtrahieren sind **Umkehrungen**. Was das eine tut, macht das andere rückgängig. So kannst du jede Rechnung kontrollieren. Das heißt **Probe**.

~ 85 − 47 = 38
~ Probe: 38 + 47 = 85

[[Klick]]

**Ich denke mir eine Zahl. Wenn ich 40 abziehe, bleibt 43. Welche Zahl ist es?**

[[Klick]]

Umkehren: 43 + 40 = 83. Die Zahl ist 83.

[[Klick]]

> **Probe beim Subtrahieren:** Differenz + Subtrahend = Minuend""")

A('Übung 1', ['u1-pm-1-kopf', 'u1-pm-1-begriffe', 'u1-pm-1-deuten', 'u1-pm-1-umkehr'])

T('Schriftlich rechnen', """Große Zahlen rechnest du schriftlich. Schreib die Zahlen stellengerecht untereinander: Einer unter Einer, Zehner unter Zehner.

[[Animation usplus]]

Mach **zuerst einen Überschlag**. Dann weißt du ungefähr, was herauskommen muss.

[[Klick]]

**Beim Subtrahieren** fragst du in jeder Spalte: Wie viel fehlt von unten nach oben? Geht das nicht, hol dir oben 10 dazu und merk dir 1 für die nächste Spalte.

[[Klick]]

Hast du das Subtrahieren in der Volksschule anders gelernt? Dein Weg ist auch richtig. Wichtig ist, dass du ihn sicher kannst.

[[Klick]]

> **In dieser Reihenfolge:** Überschlag, genau rechnen, Probe oder Vergleich mit dem Überschlag.""")

T('Plus und Minus mit Coach', """Jetzt bist du dran. Weißt du nicht weiter? Drück auf **Hilfe**. Dann kommt dein Engerl und sagt dir den nächsten Schritt.

[[Animation uspmcoach]]""")

T('Was passiert, wenn …?', """**Sind 603 − 298 und 605 − 300 gleich viel?** Überleg, bevor du rechnest.

[[Klick]]

[[Bild us-diff]]

Ja. Beide Zahlen werden um 2 größer. Der **Unterschied** bleibt gleich. Und 605 − 300 kannst du im Kopf:

~ 603 − 298 = 605 − 300 = 305

[[Klick]]

**Und beim Addieren?** Hier soll 398 zu einer runden Zahl werden:

~ 398 + 257 = 400 + 255 = 655

398 wird um 2 größer. Damit die Summe gleich bleibt, muss 257 um 2 **kleiner** werden.

[[Klick]]

> **Das Ergebnis bleibt gleich,**
> • beim Addieren: wenn eine Zahl größer und die andere um gleich viel kleiner wird.
> • beim Subtrahieren: wenn beide Zahlen um gleich viel größer oder kleiner werden.""")

A('Übung 2', ['u1-pm-2-schriftlich', 'u1-pm-2-fehler', 'u1-pm-2-geschickt', 'u1-pm-2-wirkung', 'u1-pm-2-zug'])

T('Spiel: Triff 1 000', """[[Animation usziel]]

Aus sechs Ziffern werden zwei dreistellige Zahlen. Ihre Summe soll möglichst nahe bei 1 000 liegen. Wer kommt näher heran?

[[Klick]]

**Überleg:** Welche Ziffern gehören zu den Hundertern? Warum ist die Reihenfolge der beiden Zahlen egal?

[[Klick]]

**Auf Papier:** Schreibt die Ziffern 1 bis 9 auf Zettel und zieht sechs davon. Alle rechnen mit denselben Ziffern. Dann vergleicht ihr. Danach spielt ihr mit Minus: Die Differenz soll möglichst nahe bei 100 liegen.""")

T('Das Wichtigste auf einen Blick', """| Thema | Merke |
| Summe | Summand + Summand |
| Differenz | Minuend − Subtrahend |
| Probe | Differenz + Subtrahend = Minuend |
| Schriftlich | Überschlag, genau rechnen, Probe |
| Geschickt addieren | 398 + 257 = 400 + 255 |
| Geschickt subtrahieren | 603 − 298 = 605 − 300 |

**Typische Fehler:** den Übertrag vergessen; in einer Spalte einfach die kleinere von der größeren Ziffer abziehen; die Zahlen nicht stellengerecht untereinander schreiben.""")

A('Selbsttest', ['u1-pm-st-kopf', 'u1-pm-st-schriftlich', 'u1-pm-st-begriff', 'u1-pm-st-buch', 'u1-pm-st-mauer'])
P('v-u1-plusminus', 'Addieren und Subtrahieren',
  'Bedeutungen von plus und minus, Kopfrechnen in Sprüngen, Fachwörter und Probe, schriftlich rechnen mit Überschlag, geschickt verändern. '
  'Mit Sprüngen am Zahlenstrahl, Rechnen mit Coach und dem Spiel „Triff 1 000“. Etwa 150 Minuten.'.replace('1 000', '1\u00a0000'))

# ---------------------------------------------------------------------------
# 1.4  Multiplizieren und Dividieren (Zahlen und Maße)
#      Animationen uspunkte, usjagd, usteilen, usmal, usdurch; Bilder us-sessel, us-rechteck (patch400).
# ---------------------------------------------------------------------------
A('Startcheck', ['u1-md-0-start'])

T('Worum geht es?', """Für die Schulaufführung stehen 7 Reihen mit je 8 Sesseln im Turnsaal.

[[Bild us-sessel]]

**Wie viele Sessel sind es? Wie findest du das schnell heraus?**

[[Klick]]

Man könnte siebenmal 8 zusammenzählen. Kürzer ist **mal**:

~ 8 + 8 + 8 + 8 + 8 + 8 + 8 = 7 · 8 = 56

[[Klick]]

Mal hilft auch beim **Vervielfachen**: Lena ist 6 Jahre alt. Ihre Oma ist zehnmal so alt.

~ 10 · 6 = 60

Als Malzeichen schreibt man einen Punkt in die Mitte: 7 · 8""")

T('Punktmuster', """[[Animation uspunkte]]

**Forscherfragen:**

| Frage | [[?]] Antwort |
| Stell 4 Reihen mit je 7 Punkten ein und dreh das Muster. Was ändert sich? | [[?]] Die Anzahl bleibt 28: 4 · 7 = 7 · 4 |
| Stell 7 Reihen mit je 8 Punkten ein. Setz den Strich nach 5. Welche zwei Rechnungen siehst du? | [[?]] 7 · 5 + 7 · 3 = 35 + 21 = 56 |

[[Klick]]

Schwierige Malrechnungen kannst du also in zwei leichte zerlegen. **Probier es mit 6 · 14.**

[[Klick]]

~ 6 · 14 = 6 · 10 + 6 · 4 = 60 + 24 = 84""")

T('Spiel: Rechteck-Jagd', """[[Animation usjagd]]

Such **alle** Rechtecke mit der gesuchten Anzahl von Punkten. Gedrehte Rechtecke zählen nur einmal.

[[Klick]]

**Zum Nachdenken:** Bei 17 Punkten geht nur eine einzige Reihe. Bei 16 Punkten gibt es ein besonderes Rechteck. Welches?

[[Klick]]

Bei 16 geht auch 4 · 4. Das ist ein Quadrat. Zahlen wie 17, die sich nur zu einer Reihe legen lassen, lernst du nächstes Jahr genauer kennen.

[[Klick]]

**Auf Papier:** Zeichne die Rechtecke ins Karoheft. Ein Punkt ist ein Kästchen.""")

T('Teilen und Messen', """[[Animation usteilen]]

20 : 4 kann zwei verschiedene Fragen beantworten:

| | Teilen | Messen |
| Geschichte | 20 Kekse für 4 Kinder | 20 Kekse, je 4 in ein Sackerl |
| Frage | Wie viele bekommt jedes Kind? | Wie viele Sackerl werden es? |
| Rechnung | 20 : 4 = 5 | 20 : 4 = 5 |

[[Klick]]

**Und wenn es nicht aufgeht?** Verteil 23 Kekse an 4 Kinder.

[[Klick]]

Jedes Kind bekommt 5 Kekse, 3 bleiben übrig. Der Rest ist immer kleiner als die Zahl, durch die du dividierst.

~ 23 : 4 = 5, Rest 3
~ Probe: 5 · 4 + 3 = 23""")

T('Fachwörter, 0 und 1', """| Rechnung | Fachwörter |
| 7 · 8 = 56 | Faktor · Faktor = **Produkt** |
| 56 : 8 = 7 | Dividend : Divisor = **Quotient** |

[[Klick]]

Multiplizieren und Dividieren sind **Umkehrungen**: 56 : 8 = 7, denn 7 · 8 = 56.

[[Klick]]

**Was ist 0 : 5? Und was ist 5 : 0?** Mach jeweils die Probe.

[[Klick]]

| Rechnung | Probe |
| 0 : 5 = 0 | 0 · 5 = 0 stimmt. |
| 5 : 0 = ? | Welche Zahl mal 0 ist 5? Keine. |

> **Durch 0 kann man nicht dividieren.**""")

A('Übung 1', ['u1-md-1-zehner', 'u1-md-1-begriffe', 'u1-md-1-teilen', 'u1-md-1-rest', 'u1-md-1-bus'])

T('Schriftlich multiplizieren', """**Wie viel ist 347 · 26?** Zerleg die 26 in 20 und 6. Dann rechnest du zweimal und zählst zusammen.

~ 347 · 26 = 347 · 20 + 347 · 6

[[Klick]]

[[Animation usmal]]

Die erste Zeile gehört zu den **Zehnern**. Darum endet sie auf 0. Viele lassen diese Null weg und rücken dafür ein. Beides ist richtig.

[[Klick]]

**Überschlag:** Runde beide Zahlen: 300 · 30 = 9 000. Das genaue Ergebnis 9 022 passt dazu.""")

T('Multiplizieren mit Coach', """Jetzt bist du dran. Weißt du nicht weiter? Drück auf **Hilfe**. Dann kommt dein Engerl und sagt dir den nächsten Schritt.

[[Animation usmalcoach]]""")

T('Schriftlich dividieren', """Beim Dividieren beginnst du **links**, bei der größten Stelle. **Bestimme zuerst den Stellenwert:** 7 geht in 8 Hunderter. Das Ergebnis beginnt also bei den Hundertern und hat 3 Stellen.

[[Animation usdurch]]

[[Klick]]

> **Immer dieselben drei Schritte:**
> 1. Wie oft geht der Divisor hinein?
> 2. Rest anschreiben.
> 3. Nächste Ziffer herunterholen.

[[Klick]]

**Vorsicht bei der Null:** Geht der Divisor nicht hinein, schreibst du im Ergebnis eine 0. Schau dir das bei 1 256 : 6 an.

[[Klick]]

Mach immer die **Probe**: Ergebnis mal Divisor plus Rest.

~ 209 · 6 + 2 = 1 254 + 2 = 1 256""")

T('Dividieren mit Coach', """Jetzt bist du dran. Weißt du nicht weiter? Drück auf **Hilfe**. Dann kommt dein Engerl und sagt dir den nächsten Schritt.

[[Animation usdivcoach]]""")

T('Was passiert, wenn …?', """**5 · 18 oder 10 · 9: Was ist mehr?** Überleg, bevor du rechnest.

[[Klick]]

Beides ist 90. Die 5 wird verdoppelt, die 18 wird halbiert. Das Produkt bleibt gleich:

~ 5 · 18 = 10 · 9 = 90

[[Klick]]

**Und beim Dividieren?** 12 Kekse für 4 Kinder oder 24 Kekse für 8 Kinder: Wo bekommt jedes Kind mehr?

[[Klick]]

Jedes Kind bekommt gleich viel. Hier werden beide Zahlen verdoppelt:

~ 12 : 4 = 24 : 8 = 3

[[Klick]]

> **Das Ergebnis bleibt gleich,**
> • beim Multiplizieren: wenn eine Zahl verdoppelt und die andere halbiert wird.
> • beim Dividieren: wenn beide Zahlen verdoppelt oder beide halbiert werden.""")

A('Übung 2', ['u1-md-2-mal', 'u1-md-2-durch', 'u1-md-2-null', 'u1-md-2-wirkung', 'u1-md-2-museum'])

T('Das Wichtigste auf einen Blick', """| Thema | Merke |
| Produkt | Faktor · Faktor |
| Quotient | Dividend : Divisor |
| Teilen | Wie viel bekommt jeder Teil? |
| Messen | Wie oft passt es hinein? |
| Probe mit Rest | Ergebnis · Divisor + Rest = Dividend |
| Durch 0 | geht nicht |

**Typische Fehler:** beim schriftlichen Multiplizieren die Zehnerzeile nicht einrücken; beim Dividieren die 0 im Ergebnis vergessen; den Rest in der Geschichte nicht beachten, zum Beispiel beim letzten Bus.""")

A('Selbsttest', ['u1-md-st-kopf', 'u1-md-st-schriftlich', 'u1-md-st-lift', 'u1-md-st-null', 'u1-md-st-denk'])
P('v-u1-maldurch', 'Multiplizieren und Dividieren',
  'Punktmuster, Teilen und Messen, Rest, schriftlich multiplizieren und dividieren, geschickt verändern. '
  'Mit Keks-Verteiler, Rechnen mit Coach und dem Spiel „Rechteck-Jagd“. Etwa 200 Minuten.')

# ---------------------------------------------------------------------------
# 1.5  Vorrang, Klammern und Rechengesetze (Zahlen und Maße)
#      Animationen usklammer, uszielzahl; Bilder us-kino, mb-us-verteil (patch400).
# ---------------------------------------------------------------------------
A('Startcheck', ['u1-vr-0-start'])

T('Worum geht es?', """Du gehst ins Kino. Der Eintritt kostet 8 €. Dazu kaufst du 3 Sackerl Popcorn um je 4 €.

[[Bild us-kino]]

~ 8 + 3 · 4 = ?

Zwei Kinder rechnen. Anna sagt **20**, Bruno sagt **44**. **Wer hat recht?**

[[Klick]]

Anna hat recht. Das Popcorn kostet 3 · 4 = 12 €, dazu kommt der Eintritt.

~ 8 + 3 · 4 = 8 + 12 = 20

Bruno hat zuerst 8 + 3 gerechnet. Aber 11-mal Popcorn hast du nicht gekauft.""")

T('Punkt vor Strich', """Damit alle dasselbe Ergebnis bekommen, haben die Menschen eine **Reihenfolge** vereinbart.

[[Klick]]

> **Reihenfolge beim Rechnen**
> 1. Was in der Klammer steht
> 2. Mal und Durch (Punktrechnung)
> 3. Plus und Minus (Strichrechnung)
> Bei gleichem Rang rechnest du von links nach rechts.

[[Klick]]

Schreib jeden Schritt in eine neue Zeile. Was noch nicht dran ist, schreibst du unverändert ab:

~ 50 − (8 + 4) · 3
~ = 50 − 12 · 3
~ = 50 − 36
~ = 14

[[Klick]]

**Zwei Klammern?** Beginn mit der **inneren**:

~ 2 · (20 − (4 + 3))
~ = 2 · (20 − 7)
~ = 2 · 13
~ = 26""")

T('Spiel: Klammern setzen', """[[Animation usklammer]]

Eine Rechnung, viele Ergebnisse. **Setz Klammern und triff alle Ziele.**

[[Klick]]

**Zum Nachdenken:** Manche Klammern ändern nichts. Findest du eine?

[[Klick]]

8 − (2 · 3) + 1 ist dasselbe wie 8 − 2 · 3 + 1. Mal kommt ohnehin vor Minus. So eine Klammer kannst du weglassen.""")

A('Übung 1', ['u1-vr-1-kette', 'u1-vr-1-zuerst', 'u1-vr-1-serie', 'u1-vr-1-klammer'])

T('Mit Worten rechnen', """**Wie schreibst du das als Rechnung?** Multipliziere die Summe von 6 und 4 mit 3.

[[Klick]]

Zuerst brauchst du die Summe. Darum bekommt sie eine Klammer:

~ (6 + 4) · 3 = 10 · 3 = 30

[[Klick]]

| In Worten | [[+]] Als Rechnung |
| Addiere zu 6 das Produkt von 4 und 3. | [[+]] 6 + 4 · 3 = 18 |
| Subtrahiere von 20 die Summe von 5 und 8. | [[+]] 20 − (5 + 8) = 7 |
| Dividiere die Differenz von 30 und 6 durch 4. | [[+]] (30 − 6) : 4 = 6 |

[[Klick]]

**Zu zweit:** Eine Person sagt eine Rechnung in Worten, die andere schreibt sie auf. Kommt ihr auf dasselbe Ergebnis?""")

T('Geschickt rechnen', """**Rechne im Kopf: 27 + 58 + 73**

[[Klick]]

Mit einem Trick geht es schnell. Such Zahlen, die gut zusammenpassen:

~ 27 + 58 + 73 = 27 + 73 + 58
~ = 100 + 58
~ = 158

[[Klick]]

Beim Multiplizieren geht das auch:

~ 4 · 17 · 25 = 4 · 25 · 17 = 100 · 17 = 1 700

[[Klick]]

> **Vertauschungsgesetz:** Beim Addieren und beim Multiplizieren darfst du die Reihenfolge tauschen.
> ~ a + b = b + a
> ~ a · b = b · a
> **Verbindungsgesetz:** Du darfst auch frei wählen, was du zuerst zusammenfasst.
> ~ (a + b) + c = a + (b + c)
> ~ (a · b) · c = a · (b · c)

Die Buchstaben a, b und c stehen für irgendwelche Zahlen.

[[Klick]]

**Vorsicht:** Bei minus und durch gilt das nicht. 8 − 5 ist nicht dasselbe wie 5 − 8.""")

T('Das Verteilungsgesetz', """**Wie viel ist 7 · 23?** Zerleg 23 in 20 + 3 und multiplizier **beide** Teile mit 7:

~ 7 · 23 = 7 · (20 + 3)
~ = 7 · 20 + 7 · 3
~ = 140 + 21
~ = 161

[[Klick]]

Das Rechteck zeigt, warum das stimmt. Die ganze Fläche ist so groß wie beide Teile zusammen.

> [[Bild mb-us-verteil]]
> **Verteilungsgesetz**
> ~ a · (b + c) = a · b + a · c

[[Klick]]

**Es geht auch umgekehrt.** 6 Dreizehner und 4 Dreizehner sind zusammen 10 Dreizehner:

~ 6 · 13 + 4 · 13 = (6 + 4) · 13
~ = 10 · 13
~ = 130

[[Klick]]

**Und mit minus:** 99 ist um 1 weniger als 100.

~ 7 · 99 = 7 · 100 − 7 · 1 = 700 − 7 = 693""")

A('Übung 2', ['u1-vr-2-worte', 'u1-vr-2-gesetz', 'u1-vr-2-geschickt', 'u1-vr-2-tauschen', 'u1-vr-2-papier'])

T('Spiel: Zielzahl', """[[Animation uszielzahl]]

Du hast vier Zahlen und ein Ziel. Jede Zahl wird **genau einmal** verwendet. Erlaubt sind +, −, · und :.

[[Klick]]

Schreib deinen Weg als **eine einzige Rechnung** auf. Brauchst du Klammern? Dann vergleicht: Gibt es verschiedene Wege zum selben Ziel?

[[Klick]]

**Auf Papier:** Würfelt viermal. Wer findet mit den vier Zahlen eine Rechnung, deren Ergebnis möglichst nahe bei 50 liegt?""")

T('Das Wichtigste auf einen Blick', """| Thema | Merke |
| Reihenfolge | Klammer, dann mal und durch, dann plus und minus |
| Gleicher Rang | von links nach rechts |
| Vertauschen | nur bei plus und bei mal |
| Verbinden | nur bei plus und bei mal |
| Verteilen | 7 · (20 + 3) = 7 · 20 + 7 · 3 |

**Typische Fehler:** einfach von links nach rechts rechnen, obwohl ein Mal dabei ist; beim Verteilen nur die erste Zahl in der Klammer multiplizieren; eine Kette wie 3 · 4 = 12 + 8 = 20 schreiben (3 · 4 ist nicht 20).""")

A('Selbsttest', ['u1-vr-st-serie', 'u1-vr-st-fehler', 'u1-vr-st-worte', 'u1-vr-st-kino', 'u1-vr-st-ziel'])
P('v-u1-vorrang', 'Vorrang, Klammern und Rechengesetze',
  'Punkt vor Strich, Klammern, Rechnungen in Worten, Vertauschungs-, Verbindungs- und Verteilungsgesetz. '
  'Mit den Spielen „Klammern setzen“ und „Zielzahl“. Etwa 150 Minuten.')

# ---------------------------------------------------------------------------
# Übungspakete: je Lernpfad eines, 3 × Basis, 4 × Training, 2 × Knobeln
# ---------------------------------------------------------------------------
for _kurz, _pfad, _ids in [
    ('daten', 'Daten sammeln und darstellen', ['wuerfel', 'zuord', 'tore', 'jause', 'schnee', 'hoehe', 'saft', 'getraenke', 'geschwister']),
    ('zahlen', 'Große Zahlen und Stellenwerte', ['lesen', 'nachbar', 'rom', 'strahl', 'stadion', 'milliarde', 'zweimal', 'schloss', 'zwei']),
    ('plusminus', 'Addieren und Subtrahieren', ['kopf', 'probe', 'ueberschlag', 'schriftlich', 'geschickt', 'gleich', 'rad', 'quadrat', 'ziffern']),
    ('maldurch', 'Multiplizieren und Dividieren', ['reihen', 'nullen', 'woerter', 'schriftlich', 'stellen', 'gleich', 'eier', 'reste', 'rechtecke']),
    ('vorrang', 'Vorrang, Klammern und Rechengesetze', ['serie', 'worte', 'gesetze', 'lang', 'ida', 'verteilen', 'kuchen', 'kaestchen', 'gross']),
]:
    _k = {'daten': 'da', 'zahlen': 'gz', 'plusminus': 'pm', 'maldurch': 'md', 'vorrang': 'vr'}[_kurz]
    PAKETE.append({'id': 'pk-u1-' + _kurz, 'sek': 1, 'm': 1, 'v': 1, 'titel': 'Übung: ' + _pfad,
                   'beschr': 'Passt zum Lernpfad „' + _pfad + '“. Die ersten drei Aufgaben sind Basis, dann kommen vier zum Trainieren und zwei zum Knobeln. '
                             'Hausübung für etwa eine Woche, ohne Taschenrechner.',
                   'aufgaben': ['u1-pk-' + _k + '-' + x for x in _ids]})
