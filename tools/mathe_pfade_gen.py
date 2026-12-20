"""Erzeugt tools/mathe_pfade.js (fertige Lernpfade für Mathematik) aus lesbaren Texten.

Aufruf: python3 tools/mathe_pfade_gen.py, danach python3 tools/build_mathe.py.
Textformat der Erklärschritte: Leerzeile = Absatz, **fett**, [[Zähler | Nenner]] = Bruch,
Zeilen mit | am Anfang = Tabelle, [[Grafik 1]] = Stelle für das erste Diagramm aus graphs.
Didaktik (Johannes): jeder Begriff beginnt mit einer Einstiegsfrage. Beim Überarbeiten 'v' erhöhen,
dann bieten übernommene Kopien „Neue Fassung verfügbar“ an.
"""
import json
schritte=[]
T=lambda titel,text,graphs=None: schritte.append({'typ':'text','titel':titel,'text':text,**({'graphs':graphs} if graphs else {})})
A=lambda titel,ids: schritte.append({'typ':'aufgaben','titel':titel,'aufgaben':ids})

T('Worum geht es?',"""Dein Monatsticket wird teurer, am Vormittag wird es wärmer, ein Auto wird schneller. Überall ändert sich etwas. **Aber wie beschreibt man, wie stark?**

In diesem Lernpfad lernst du vier Antworten auf diese Frage kennen:
1. Um wie viel hat sich etwas geändert? (absolute Änderung)
2. Um wie viel Prozent? (relative Änderung)
3. Wie stark im Durchschnitt, zum Beispiel pro Stunde? (mittlere Änderungsrate)
4. Wie stark genau jetzt, in diesem Augenblick? (momentane Änderungsrate)

Die momentane Änderungsrate ist die Grundidee der Differenzialrechnung. Am Ende prüfst du mit einem Selbsttest im Maturaformat, ob du alles verstanden hast.""")

T('Absolute und relative Änderung',"""Ein Monatsticket kostete bisher 40 €. Jetzt kostet es 50 €.

**Frage 1: Um wie viel Euro ist das Ticket teurer geworden?**
50 € − 40 € = 10 €
Das ist die **absolute Änderung**: neuer Wert − alter Wert. Sie hat dieselbe Einheit wie die Größe selbst, hier Euro.

**Frage 2: Um wie viel Prozent ist das Ticket teurer geworden?**
Dazu vergleichst du die 10 € mit dem alten Preis: [[10 € | 40 €]] = 0,25 = 25 %
Das ist die **relative Änderung**: [[neuer Wert − alter Wert | alter Wert]]
Sie hat keine Einheit, meist gibt man sie in Prozent an.

**Warum braucht man beide?** 10 € mehr sind bei einem Ticket um 40 € viel. Bei einer Jahreskarte um 400 € wären es nur [[10 € | 400 €]] = 2,5 %. Die relative Änderung macht Änderungen vergleichbar.

**Und umgekehrt?** Das Ticket wird wieder billiger, von 50 € auf 40 €.

| | vorher | nachher | absolute Änderung | relative Änderung |
| teurer | 40 € | 50 € | +10 € | [[10 | 40]] = +25 % |
| billiger | 50 € | 40 € | −10 € | [[−10 | 50]] = −20 % |

Das Minus zeigt die Abnahme. **Aber warum −20 % und nicht −25 %?** Jetzt ist 50 € der Anfangswert. Geteilt wird immer durch den Anfangswert.""")

A('Übung 1: absolut und relativ',['m6-ae-absolut','m6-ae-relativ','m6-ae-luecke'])

g_temp={'x':'Uhrzeit','y':'T in °C','xmin':7,'xmax':13,'xstep':1,'ymin':8,'ymax':20,'ystep':2,
  'kurven':[{'p':[[8,10],[9,11],[10,12],[11,15],[12,18]],'punkte':True},{'name':'Sekante','p':[[7.5,9],[12.5,19]]},{'p':[[8,10],[12,10],[12,18]]}],
  'marken':[{'x':8,'y':10,'t':'(8 | 10)','pos':'ol'},{'x':12,'y':18,'t':'(12 | 18)','pos':'ol'},{'x':10,'y':10,'t':'4 h','pos':'u','punkt':False},{'x':12,'y':14,'t':'8 °C','pos':'r','punkt':False}],
  'unter':'Blau: gemessene Temperatur. Rot: Sekante durch (8 | 10) und (12 | 18). Grün: Steigungsdreieck, 4 h nach rechts und 8 °C nach oben. Die Sekante steigt gleichmäßig um 2 °C pro Stunde.'}
T('Mittlere Änderungsrate (Differenzenquotient)',"""An einem Frühlingstag wird jede Stunde die Temperatur gemessen:

| Uhrzeit | 8 Uhr | 9 Uhr | 10 Uhr | 11 Uhr | 12 Uhr |
| Temperatur in °C | 10 | 11 | 12 | 15 | 18 |

**Frage: Wie schnell ist es zwischen 8 und 12 Uhr wärmer geworden?**
„8 °C wärmer“ ist die absolute Änderung. Sie sagt aber nicht, wie schnell das ging: in 4 Stunden oder in 4 Tagen? Darum teilst du durch die vergangene Zeit:
[[18 °C − 10 °C | 12 h − 8 h]] = [[8 °C | 4 h]] = 2 °C pro Stunde

[[Grafik 1]]

**Was heißt „im Mittel“?** In der Tabelle und im Graphen siehst du: Bis 10 Uhr wurde es nur langsam wärmer, danach schnell. Die mittlere Änderungsrate tut so, als wäre es gleichmäßig gegangen. Das zeigt die rote Gerade, die **Sekante**. Ihre Steigung liest du am grünen Steigungsdreieck ab: [[8 °C | 4 h]] = 2 °C pro Stunde.

**Allgemein:** Beschreibt eine Funktion f die Temperatur, dann ist a = 8 der Anfang und b = 12 das Ende des Zeitintervalls. Die mittlere Änderungsrate von f im Intervall [a; b] ist
[[f(b) − f(a) | b − a]]
In unserem Beispiel: [[f(12) − f(8) | 12 − 8]] = [[18 − 10 | 4]] = 2

Dieser Bruch heißt **Differenzenquotient**. Am Graphen ist er die **Steigung der Sekante** durch die Punkte (a | f(a)) und (b | f(b)). Die Einheit ist immer „Einheit von f pro Einheit von x“, hier °C pro Stunde.""",[g_temp])

A('Übung 2: mittlere Änderungsrate',['m6-ae-tabelle','m6-d-mittlere','m6-ae-sekante','m6-ae-einheit'])

g_auto={'x':'t in s','y':'s in m','xmin':0,'xmax':6,'xstep':1,'ymin':0,'ymax':36,'ystep':4,
  'kurven':[{'name':'s','f':'x^2'}],
  'sekante':{'a':3,'b':5,'von':0,'bis':6,'schritt':0.1,'var':'t','fn':'s','ex':'s','ey':'m','er':'m/s','was':'Mittlere Geschwindigkeit im Zeitintervall'},
  'unter':'Blau: der Weg s(t) = t². Rot: die Sekante von A nach B. Zieh den orangen Punkt B nach links und rechts: Sekante, Steigungsdreieck und mittlere Geschwindigkeit ändern sich mit.'}
T('Momentane Änderungsrate: Wie schnell genau jetzt?',"""Ein Auto fährt auf der Autobahn in 2 Stunden 180 km. Im Mittel sind das [[180 km | 2 h]] = 90 km/h.

**Frage: Was zeigt der Tacho genau jetzt, in dem Moment, in dem du hinschaust?**
Vielleicht 130 km/h, vielleicht 60 km/h im Baustellenbereich. Die 90 km/h sind eine mittlere Geschwindigkeit für zwei Stunden. Der Tacho zeigt die Geschwindigkeit in einem Augenblick: die **momentane Geschwindigkeit**.

**Kann man die ausrechnen?** Wir schauen uns ein Auto an, das an der Ampel losfährt und dabei immer schneller wird. Gemessen wird der Weg s, den es nach t Sekunden zurückgelegt hat:

| t in s | 0 | 1 | 2 | 3 | 4 | 5 |
| s in m | 0 | 1 | 4 | 9 | 16 | 25 |

Der Weg ist also s(t) = t².

**Wie schnell ist das Auto genau 3 Sekunden nach dem Start?**
Ein erster Versuch ist die mittlere Geschwindigkeit zwischen 3 s und 5 s:
[[s(5) − s(3) | 5 − 3]] = [[25 m − 9 m | 5 s − 3 s]] = [[16 m | 2 s]] = 8 m/s
Das ist aber ein Durchschnitt über 2 Sekunden, und das Auto wird in dieser Zeit immer schneller. Genau bei 3 s ist es also langsamer als 8 m/s.

[[Grafik 1]]

**Idee:** Mach das Zeitintervall immer kürzer, also [3; 4], [3; 3,5], [3; 3,1] … Dann wird die mittlere Geschwindigkeit der momentanen immer ähnlicher. Im nächsten Schritt probierst du das selbst aus.""",[g_auto])

A('Übung: Sekante verschieben',['m6-ae-sek-tab','m6-ae-tacho'])

g_tan={'x':'t in s','y':'s in m','xmin':0,'xmax':6,'xstep':1,'ymin':0,'ymax':30,'ystep':5,
  'kurven':[{'name':'s','f':'x^2','von':0,'bis':5.4},{'f':'8*x-15','von':2,'bis':5.5},{'f':'7*x-12','von':2,'bis':5.7},{'f':'6*x-9','von':1.5,'bis':6}],
  'marken':[{'x':3,'y':9,'t':'(3 | 9)','pos':'r'},{'x':5,'y':25,'punkt':True},{'x':4,'y':16,'punkt':True}],
  'unter':'Blau: s(t) = t². Rot gestrichelt: Sekante von 3 s bis 5 s (Steigung 8). Grün gepunktet: Sekante von 3 s bis 4 s (Steigung 7). Lila: Tangente bei t = 3 (Steigung 6). Je näher b an 3 rückt, desto mehr gleicht die Sekante der Tangente.'}
T('Vom Mittelwert zum Augenblick: der Grenzwert',"""In der Tabelle hast du gesehen: Je kürzer das Zeitintervall, desto näher liegt die mittlere Geschwindigkeit bei 6 m/s.

| Zeitintervall | [3; 5] | [3; 4] | [3; 3,1] | [3; 3,01] | [3; 3,001] |
| mittlere Geschwindigkeit in m/s | 8 | 7 | 6,1 | 6,01 | 6,001 |

Genau 3 Sekunden nach dem Start fährt das Auto also mit **6 m/s**. Das sind 6 · 3,6 = 21,6 km/h. Das zeigt der Tacho in diesem Augenblick.

**Frage: Warum setzt man nicht einfach b = 3 ein?**
Dann wäre das Zeitintervall 0 Sekunden lang: [[s(3) − s(3) | 3 − 3]] = [[0 | 0]]. Durch 0 kann man nicht dividieren. Darum lässt man b nur immer näher an 3 heranrücken, ohne dass b gleich 3 wird. Man sagt: b **strebt gegen** 3, kurz b → 3. Die Zahl, der die Ergebnisse dabei immer näher kommen, heißt **Grenzwert** oder **Limes** (lateinisch für Grenze):

v(3) = [[lim b → 3]] [[s(b) − s(3) | b − 3]] = 6 m/s

Gelesen: „Limes für b gegen 3 von s(b) minus s(3) durch b minus 3“.

**Und am Graphen?** Rückt B immer näher an A heran, dreht sich die Sekante und wird zur **Tangente** im Punkt (3 | 9). Die momentane Geschwindigkeit ist die Steigung dieser Tangente.

[[Grafik 1]]

**Das geht bei jeder Funktion.** Für eine Funktion f an der Stelle a heißt dieser Grenzwert **Differenzialquotient** oder **momentane Änderungsrate**. Man schreibt f′(a), gesprochen „f Strich von a“:

f′(a) = [[lim b → a]] [[f(b) − f(a) | b − a]]

In der Formelsammlung zur Matura steht dasselbe mit anderen Buchstaben, einmal mit x₁ statt b und einmal mit der Intervalllänge Δx:
f′(x) = [[lim x₁ → x]] [[f(x₁) − f(x) | x₁ − x]]     oder     f′(x) = [[lim Δx → 0]] [[f(x + Δx) − f(x) | Δx]]
Manche Bücher schreiben „Differentialquotient“ mit t. Beides ist richtig.

**Was bedeutet f′(a) im Kontext?** Beim Auto ist s′(3) = 6. Das heißt: Genau 3 Sekunden nach dem Start fährt das Auto mit 6 m/s. Die Einheit ist wie bei der mittleren Änderungsrate „Einheit von f pro Einheit von x“, hier Meter pro Sekunde.

**Geht das auch schneller?** Jedes Mal mit immer kürzeren Intervallen zu rechnen, ist mühsam. Mit den **Ableitungsregeln** bekommst du f′(a) in einer Zeile. Die lernst du im [[Lernpfad: Ableitungsregeln]].""",[g_tan])

A('Übung 3: momentane Änderungsrate',['m6-ae-tangente-ablesen','m6-ae-fall','m6-ae-limes','m6-ae-mittel-momentan','m6-d-deuten'])

T('Das Wichtigste auf einen Blick',"""| Begriff | Formel | Frage | Am Graphen |
| absolute Änderung | f(b) − f(a) | Um wie viel? | Höhenunterschied |
| relative Änderung | [[f(b) − f(a) | f(a)]] | Um wie viel Prozent? | |
| mittlere Änderungsrate (Differenzenquotient) | [[f(b) − f(a) | b − a]] | Wie stark im Mittel, z. B. pro Stunde? | Steigung der Sekante |
| momentane Änderungsrate (Differenzialquotient) | f′(a) = [[lim b → a]] [[f(b) − f(a) | b − a]] | Wie stark genau jetzt? | Steigung der Tangente |

Die absolute Änderung hat die Einheit von f, die relative Änderung hat keine Einheit (meist in %). Beide Änderungsraten haben die Einheit „f pro x“, zum Beispiel °C pro Stunde oder m pro s.

**Tipp für die Matura:** Achte auf die Formulierung. „Um wie viel“ heißt absolute Änderung, „um wie viel Prozent“ heißt relative Änderung, „pro Stunde“ oder „pro Jahr“ heißt Änderungsrate, „zum Zeitpunkt“ heißt momentane Änderungsrate.

**Wie geht es weiter?** Wie man f′(a) schnell berechnet, zeigt der [[Lernpfad: Ableitungsregeln]].""")

A('Selbsttest',['m6-ae-zuord','m6-ae-2aus5','m6-ae-bevoelkerung'])

v=[{'id':'v-m6-aenderungsraten','m':6,'v':4,'neu':'Fassung 4: Momentane Änderungsrate durchgehend am Beispiel des Autos, Sekante zum Verschieben (springt in die Tangente), Tabelle zum Ausfüllen, Grenzwert mit lim, Verweis auf die Ableitungsregeln.',
   'titel':'Änderungsraten','beschr':'Von der absoluten und relativen Änderung über die mittlere Änderungsrate (Sekante) zur momentanen Änderungsrate (Tangente, Grenzwert). Etwa 75 Minuten.','schritte':schritte}]
import pathlib
ziel = pathlib.Path(__file__).with_name('mathe_pfade.js')
ziel.write_text('/* Fertige Lernpfade (Vorlagen) für Mathematik. Nicht von Hand ändern: erzeugt von tools/mathe_pfade_gen.py */\n'+json.dumps(v,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
print('ok', len(schritte))
