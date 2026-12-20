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

Die momentane Änderungsrate ist die Grundidee der Differentialrechnung. Am Ende prüfst du mit einem Selbsttest im Maturaformat, ob du alles verstanden hast.""")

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
  'kurven':[{'p':[[8,10],[9,11],[10,12],[11,15],[12,18]],'punkte':True},{'name':'Sekante','p':[[7.5,9],[12.5,19]]}],
  'unter':'Blau: gemessene Temperatur. Rot: Sekante durch (8 | 10) und (12 | 18). Sie steigt gleichmäßig um 2 °C pro Stunde.'}
g_sek={'x':'x','y':'f(x)','xmin':0,'xmax':6,'xstep':1,'ymin':0,'ymax':10,'ystep':1,
  'kurven':[{'name':'f','f':'0.25*x^2+1'},{'name':'Sekante','f':'1.5*x-0.25','von':0.3,'bis':6},{'p':[[1,1.25],[5,1.25],[5,7.25]]}],
  'marken':[{'x':1,'y':1.25,'t':'(a | f(a))','pos':'ol'},{'x':5,'y':7.25,'t':'(b | f(b))','pos':'r'},{'x':3,'y':1.25,'t':'b − a','pos':'u','punkt':False},{'x':5,'y':4.25,'t':'f(b) − f(a)','pos':'r','punkt':False}],
  'unter':'Die rote Sekante verbindet die Punkte (a | f(a)) und (b | f(b)). Das grüne Steigungsdreieck zeigt den Nenner b − a und den Zähler f(b) − f(a).'}
T('Mittlere Änderungsrate (Differenzenquotient)',"""An einem Frühlingstag wird jede Stunde die Temperatur gemessen:

| Uhrzeit | 8 Uhr | 9 Uhr | 10 Uhr | 11 Uhr | 12 Uhr |
| Temperatur in °C | 10 | 11 | 12 | 15 | 18 |

**Frage: Wie schnell ist es zwischen 8 und 12 Uhr wärmer geworden?**
„8 °C wärmer“ ist die absolute Änderung. Sie sagt aber nicht, wie schnell das ging: in 4 Stunden oder in 4 Tagen? Darum teilst du durch die vergangene Zeit:
[[18 °C − 10 °C | 12 h − 8 h]] = [[8 °C | 4 h]] = 2 °C pro Stunde

[[Grafik 1]]

**Was heißt „im Mittel“?** In der Tabelle und im Graphen siehst du: Bis 10 Uhr wurde es nur langsam wärmer, danach schnell. Die mittlere Änderungsrate tut so, als wäre es gleichmäßig gegangen. Das zeigt die rote Gerade, die Sekante.

**Allgemein:** Die mittlere Änderungsrate einer Funktion f im Intervall [a; b] ist
[[f(b) − f(a) | b − a]]
Dieser Bruch heißt **Differenzenquotient**. Die Einheit ist immer „Einheit von f pro Einheit von x“, hier °C pro Stunde.

[[Grafik 2]]

Am Graphen ist die mittlere Änderungsrate die **Steigung der Sekante** durch die Punkte (a | f(a)) und (b | f(b)).""",[g_temp,g_sek])

A('Übung 2: mittlere Änderungsrate',['m6-ae-tabelle','m6-d-mittlere','m6-ae-sekante','m6-ae-einheit'])

g_tan={'x':'x','y':'f(x)','xmin':0,'xmax':6,'xstep':1,'ymin':0,'ymax':30,'ystep':5,
  'kurven':[{'name':'f','f':'x^2','von':0,'bis':5.4},{'f':'8*x-15','von':2,'bis':5.5},{'f':'7*x-12','von':2,'bis':5.7},{'f':'6*x-9','von':1.5,'bis':6}],
  'marken':[{'x':3,'y':9,'t':'(3 | 9)','pos':'r'},{'x':5,'y':25,'punkt':True},{'x':4,'y':16,'punkt':True}],
  'unter':'Blau: f(x) = x². Rot gestrichelt: Sekante durch (3 | 9) und (5 | 25). Grün gepunktet: Sekante durch (3 | 9) und (4 | 16). Lila: Tangente an der Stelle 3. Je näher b an 3 rückt, desto mehr gleicht die Sekante der Tangente.'}
T('Momentane Änderungsrate (Differentialquotient)',"""Ein Auto fährt auf der Autobahn in 2 Stunden 180 km. Im Mittel sind das [[180 km | 2 h]] = 90 km/h.

**Frage: Was zeigt der Tacho genau jetzt, in dem Moment, in dem du hinschaust?**
Vielleicht 130 km/h, vielleicht 60 km/h im Baustellenbereich. Die mittlere Änderungsrate beschreibt einen ganzen Zeitraum. Der Tacho zeigt die Änderungsrate in einem Augenblick: die **momentane Änderungsrate**.

**Wie rechnet man sie aus?** Mach das Intervall [a; b] immer kleiner, b rückt also immer näher an a heran. Die Sekante dreht sich dabei und wird am Ende zur **Tangente** an der Stelle a.

[[Grafik 1]]

Für f(x) = x² und a = 3 ergeben sich diese Sekantensteigungen [[f(b) − f(3) | b − 3]]:

| b | 5 | 4 | 3,1 | 3,01 |
| Steigung der Sekante | 8 | 7 | 6,1 | 6,01 |

Die Werte nähern sich 6. Die Tangente an der Stelle 3 hat also die Steigung 6.

Die Steigung der Tangente heißt momentane Änderungsrate oder **Differentialquotient**. Man schreibt f′(a), gesprochen „f Strich von a“. Hier ist f′(3) = 6.

Mit der Ableitungsregel geht es schneller: f′(x) = 2x, also f′(3) = 2 · 3 = 6.""",[g_tan])

A('Übung 3: momentane Änderungsrate',['m-d-steigung','m6-d-geschw','m6-ae-mittel-momentan','m6-d-deuten'])

T('Das Wichtigste auf einen Blick',"""| Begriff | Formel | Frage | Am Graphen |
| absolute Änderung | f(b) − f(a) | Um wie viel? | Höhenunterschied |
| relative Änderung | [[f(b) − f(a) | f(a)]] | Um wie viel Prozent? | |
| mittlere Änderungsrate (Differenzenquotient) | [[f(b) − f(a) | b − a]] | Wie stark im Mittel, z. B. pro Stunde? | Steigung der Sekante |
| momentane Änderungsrate (Differentialquotient) | f′(a) | Wie stark genau jetzt? | Steigung der Tangente |

Die absolute Änderung hat die Einheit von f, die relative Änderung hat keine Einheit (meist in %). Beide Änderungsraten haben die Einheit „f pro x“, zum Beispiel °C pro Stunde.

**Tipp für die Matura:** Achte auf die Formulierung. „Um wie viel“ heißt absolute Änderung, „um wie viel Prozent“ heißt relative Änderung, „pro Stunde“ oder „pro Jahr“ heißt Änderungsrate, „zum Zeitpunkt“ heißt momentane Änderungsrate.""")

A('Selbsttest',['m6-ae-zuord','m6-ae-2aus5','m6-ae-bevoelkerung'])

v=[{'id':'v-m6-aenderungsraten','m':6,'v':3,'neu':'Fassung 3: Einstiegsfragen, Formeln als echte Brüche, Tabellen und Graphen zu Sekante und Tangente.',
   'titel':'Änderungsraten','beschr':'Von der absoluten und relativen Änderung über die mittlere Änderungsrate (Sekante) zur momentanen Änderungsrate (Tangente). Etwa 60 Minuten.','schritte':schritte}]
import pathlib
ziel = pathlib.Path(__file__).with_name('mathe_pfade.js')
ziel.write_text('/* Fertige Lernpfade (Vorlagen) für Mathematik. Nicht von Hand ändern: erzeugt von tools/mathe_pfade_gen.py */\n'+json.dumps(v,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
print('ok', len(schritte))
