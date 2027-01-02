"""Erzeugt tools/mathe_pfade.js (fertige Lernpfade für Mathematik) aus lesbaren Texten.

Aufruf: python3 tools/mathe_pfade_gen.py, danach python3 tools/build_mathe.py.
Textformat der Erklärschritte: Leerzeile = Absatz, **fett**, [[Zähler | Nenner]] = Bruch,
Zeilen mit | am Anfang = Tabelle, [[Grafik 1]] = Stelle für das erste Diagramm aus graphs,
Zeilen mit > am Anfang = farbige Merkbox. Wesentliche Ergebnisse (Definitionen, Regeln) immer in eine Merkbox (Johannes).
Am breiten Bildschirm stehen Diagramme rechts neben dem folgenden Text: [[Grafik N]] früh im Schritt platzieren.
Didaktik (Johannes): jeder Begriff beginnt mit einer Einstiegsfrage. Beim Überarbeiten 'v' erhöhen,
dann bieten übernommene Kopien „Neue Fassung verfügbar“ an.
"""
import json
schritte=[]
T=lambda titel,text,graphs=None: schritte.append({'typ':'text','titel':titel,'text':text,**({'graphs':graphs} if graphs else {})})
A=lambda titel,ids: schritte.append({'typ':'aufgaben','titel':titel,'aufgaben':ids})

T('Worum geht es?',"""Dein Monatsticket wird teurer, am Vormittag wird es wärmer, ein Auto wird schneller. Überall ändert sich etwas. **Aber wie beschreibt man, wie stark?**

[[Klick]]

In diesem Lernpfad lernst du vier Antworten auf diese Frage kennen:
1. Um wie viel hat sich etwas geändert? (absolute Änderung)
2. Um wie viel Prozent? (relative Änderung)
3. Wie stark im Durchschnitt, zum Beispiel pro Stunde? (mittlere Änderungsrate)
4. Wie stark genau jetzt, in diesem Augenblick? (momentane Änderungsrate)

Die momentane Änderungsrate ist die Grundidee der Differenzialrechnung.""")

T('Absolute und relative Änderung',"""Ein Monatsticket kostete bisher 40 €. Jetzt kostet es 50 €.

**Frage 1: Um wie viel Euro ist das Ticket teurer geworden?**

[[Klick]]

~ 50 € − 40 € = 10 €

Das ist die **absolute Änderung**. Sie hat dieselbe Einheit wie die Größe selbst, hier Euro.

**Frage 2: Um wie viel Prozent ist das Ticket teurer geworden?**

[[Klick]]

Dazu vergleichst du die 10 € mit dem alten Preis:

~ [[10 € | 40 €]] = 0,25 = 25 %

Das ist die **relative Änderung**. Sie hat keine Einheit, meist gibt man sie in Prozent an.

> **Absolute und relative Änderung**
> ~ absolute Änderung = neuer Wert − alter Wert
> Die absolute Änderung hat dieselbe Einheit wie die Größe.
> ~ relative Änderung = [[neuer Wert − alter Wert | alter Wert]]
> Die relative Änderung hat keine Einheit, meist gibt man sie in % an.

**Warum braucht man beide?**

[[Klick]]

10 € mehr sind bei einem Ticket um 40 € viel. Bei einer Jahreskarte um 400 € sind sie wenig:

~ [[10 € | 400 €]] = 2,5 %

Die relative Änderung macht Änderungen vergleichbar.

**Und umgekehrt?** Das Ticket wird wieder billiger, von 50 € auf 40 €.

[[Klick]]

| | vorher | nachher | [[+]] absolute Änderung | [[+]] relative Änderung |
| teurer | 40 € | 50 € | +10 € | [[10 | 40]] = +25 % |
| billiger | 50 € | 40 € | −10 € | [[−10 | 50]] = −20 % |

[[Klick]]

Das Minus zeigt die Abnahme. **Aber warum −20 % und nicht −25 %?**

[[Klick]]

Jetzt ist 50 € der Anfangswert. Geteilt wird immer durch den Anfangswert.""")

A('Übung 1: absolut und relativ',['m6-ae-relativ','m6-ae-luecke','m6-ae-buchst'])

g_temp={'x':'Uhrzeit','y':'T in °C','xmin':7,'xmax':13,'xstep':1,'ymin':8,'ymax':20,'ystep':2,
  'kurven':[{'p':[[8,10],[9,11],[10,12],[11,15],[12,18]],'punkte':True},{'name':'Sekante','p':[[7.5,9],[12.5,19]]},{'p':[[8,10],[12,10],[12,18]]}],
  'marken':[{'x':8,'y':10,'t':'(8 | 10)','pos':'ol'},{'x':12,'y':18,'t':'(12 | 18)','pos':'ol'},{'x':10,'y':10,'t':'4 h','pos':'u','punkt':False},{'x':12,'y':14,'t':'8 °C','pos':'r','punkt':False}],
  'neben':True,'unter':'Blau: gemessene Temperatur. Rot: Sekante. Grün: Steigungsdreieck.'}
T('Mittlere Änderungsrate',"""An einem Frühlingstag wird jede Stunde die Temperatur T gemessen:

| Uhrzeit | 8 Uhr | 9 Uhr | 10 Uhr | 11 Uhr | 12 Uhr |
| T in °C | 10 | 11 | 12 | 15 | 18 |

**Frage: Wie schnell ist es zwischen 8 und 12 Uhr wärmer geworden?**

[[Klick]]

[[Grafik 1]]

„8 °C wärmer“ ist die absolute Änderung. Sie sagt aber nicht, wie schnell das ging. Darum teilst du durch die vergangene Zeit:

~ [[T(12) − T(8) | 12 − 8]] = [[18 − 10 | 4]] = [[8 °C | 4 h]] = 2 °C/h

Es wird im Mittel um 2 °C pro Stunde wärmer. Das ist die **mittlere Änderungsrate** der Temperatur zwischen 8 und 12 Uhr.

**Was heißt „mittlere“?**

[[Klick]]

Bis 10 Uhr wurde es nur langsam wärmer, danach schnell. Die mittlere Änderungsrate tut so, als wäre es gleichmäßig gegangen. Das zeigt die rote Gerade durch die beiden Messpunkte, die **Sekante**: Sie steigt in jeder Stunde um 2 °C.""",[g_temp])

T('Allgemein: Der Differenzenquotient',"""Für eine Funktion f vergleicht man die Funktionswerte an zwei Stellen a und b.

[[Bild ae-sekante]]

Von a bis b geht es um b − a nach rechts. Der Funktionswert ändert sich dabei um f(b) − f(a). Wie bei jeder Geraden ist die Steigung der Sekante „Höhe durch Breite“.

> **Mittlere Änderungsrate (Differenzenquotient)** von f im Intervall [a; b]:
> ~ [[f(b) − f(a) | b − a]]
> Am Graphen: die **Steigung der Sekante** durch (a | f(a)) und (b | f(b)).
> Einheit: Einheit von f pro Einheit von x, zum Beispiel °C pro Stunde.""")

A('Übung 2: mittlere Änderungsrate',['m6-ae-abkuehlen','m6-ae-term','m6-ae-mittel-deuten','m6-ae-param'])

g_auto={'x':'t in s','y':'s in m','xmin':0,'xmax':6,'xstep':1,'ymin':0,'ymax':36,'ystep':4,
  'kurven':[{'name':'s','f':'x^2'}],
  'sekante':{'a':3,'b':5,'von':0,'bis':6,'schritt':0.1,'var':'t','fn':'s','ex':'s','ey':'m','er':'m/s','was':'Mittlere Geschwindigkeit im Zeitintervall'},
  'neben':True,'unter':'Blau: der Weg s(t) = t². Rot: die Sekante von A nach B. Zieh den violetten Punkt B nach links und rechts: Sekante, Steigungsdreieck und mittlere Geschwindigkeit ändern sich mit.'}
T('Wie schnell genau jetzt?',"""Ein Auto fährt an der Ampel los und wird dabei immer schneller. Gemessen wird der Weg s, den es nach t Sekunden zurückgelegt hat:

| t in s | 0 | 1 | 2 | 3 | 4 | 5 |
| s in m | 0 | 1 | 4 | 9 | 16 | 25 |

Der Weg ist also s(t) = t².

**Frage: Was zeigt der Tacho genau 3 Sekunden nach dem Start?**

[[Klick]]

[[Grafik 1]]

Der Tacho zeigt die Geschwindigkeit in einem Augenblick, die **momentane Geschwindigkeit**. Ein erster Versuch ist die mittlere Geschwindigkeit zwischen 3 s und 5 s:

~ [[s(5) − s(3) | 5 − 3]] = [[25 − 9 | 2]] = [[16 | 2]] = 8 m/s

Das ist ein Mittelwert über 2 Sekunden. Das Auto wird in dieser Zeit immer schneller, also fährt es bei t = 3 noch langsamer als 8 m/s.

**Wie kommt man näher an den Augenblick heran?**

[[Klick]]

Man macht das Zeitintervall immer kürzer: [3; 4], [3; 3,5], [3; 3,1] … Probier es in der Übung selbst aus.""",[g_auto])

A('Übung 3: Das Intervall wird immer kürzer',['m6-ae-sek-tab'])

g_grenz={'x':'t in s','y':'s in m','xmin':0,'xmax':6,'xstep':1,'ymin':0,'ymax':36,'ystep':4,
  'kurven':[{'name':'s','f':'x^2'}],
  'sekante':{'a':3,'b':4,'von':0,'bis':6,'schritt':0.1,'var':'t','fn':'s','ab':'v','ex':'s','ey':'m','er':'m/s','was':'Mittlere Geschwindigkeit im Zeitintervall','grenz':True},
  'neben':True,'unter':'Rückt B näher an A, dreht sich die Sekante und ihre Steigung nähert sich 6. Setzt du B genau auf A, zeigt Lumo die Tangente.'}
T('Der Grenzwert',"""Je kürzer das Zeitintervall, desto näher liegt die mittlere Geschwindigkeit bei 6 m/s:

| Zeitintervall | [3; 5] | [3; 4] | [3; 3,1] | [3; 3,01] | [3; 3,001] |
| mittlere Geschwindigkeit in m/s | [[+]] 8 | [[+]] 7 | [[+]] 6,1 | [[+]] 6,01 | [[+]] 6,001 |

[[Klick]]

Genau 3 Sekunden nach dem Start zeigt der Tacho also **6 m/s**, das sind 6 · 3,6 = 21,6 km/h.

**Frage: Warum setzt man nicht einfach b = 3 ein?**

[[Klick]]

Dann stünde da [[0 | 0]], und durch 0 kann man nicht dividieren. Darum lässt man b nur immer näher an 3 heranrücken. Man sagt: b **strebt gegen** 3, kurz b → 3. Die Zahl, der die Ergebnisse dabei beliebig nahe kommen, heißt **Grenzwert** oder **Limes**:

~ v(3) = [[lim b → 3]] [[s(b) − s(3) | b − 3]] = 6 m/s

Gelesen: „Limes für b gegen 3 von s(b) minus s(3) durch b minus 3“.

**Kann man das auch ohne Tabelle ausrechnen?**

[[Klick]]

Ja, mit der binomischen Formel b² − 9 = (b − 3) · (b + 3) kann man kürzen:

~ [[b² − 9 | b − 3]] = [[(b − 3) · (b + 3) | b − 3]] = b + 3

Rückt b an 3 heran, nähert sich b + 3 der Zahl 6.

**Und am Graphen?**

[[Klick]]

[[Grafik 1]]

Rückt B immer näher an A heran, dreht sich die Sekante. Ihre Grenzlage ist die **Tangente** im Punkt (3 | 9). Die momentane Geschwindigkeit ist die Steigung dieser Tangente.""",[g_grenz])

T('Allgemein: Der Differenzialquotient',"""Das geht genauso bei anderen Funktionen f und an jeder Stelle a, an der der Graph eine Tangente hat. Der Grenzwert heißt dann **momentane Änderungsrate** oder **Differenzialquotient**. Man schreibt f′(a), gesprochen „f Strich von a“, oder [[df | dx]] (a), gesprochen „df nach dx an der Stelle a“.

[[Bild ae-tangente]]

> **Momentane Änderungsrate (Differenzialquotient)** von f an der Stelle a:
> ~ f′⁠(a) = [[lim b → a]] [[f(b) − f(a) | b − a]]
> Am Graphen: die **Steigung der Tangente** im Punkt (a | f(a)).
> Einheit: wie bei der mittleren Änderungsrate.

In der Formelsammlung stehen andere Buchstaben: x₁ statt b, oder die Intervalllänge Δx:

~ f′(x) = [[lim x₁ → x]] [[f(x₁) − f(x) | x₁ − x]]
~ f′(x) = [[lim Δx → 0]] [[f(x + Δx) − f(x) | Δx]]

**Was bedeutet s′(3) = 6 beim Auto?**

[[Klick]]

Genau 3 Sekunden nach dem Start fährt das Auto mit 6 m/s.""")

A('Übung 4: momentane Änderungsrate',['m6-ae-tangente-ablesen','m6-ae-limes','m6-d-deuten'])

T('Das Wichtigste auf einen Blick',"""> | Begriff | Formel | Frage | Am Graphen |
> | absolute Änderung | f(b) − f(a) | Um wie viel? | Höhenunterschied |
> | relative Änderung | [[f(b) − f(a) | f(a)]] | Um wie viel Prozent? | |
> | mittlere Änderungsrate (Differenzenquotient) | [[f(b) − f(a) | b − a]] | Wie stark im Mittel, z. B. pro Stunde? | Steigung der Sekante |
> | momentane Änderungsrate (Differenzialquotient) | f′(a) = [[lim b → a]] [[f(b) − f(a) | b − a]] | Wie stark genau jetzt? | Steigung der Tangente |

Die absolute Änderung hat die Einheit von f, die relative Änderung hat keine Einheit (meist in %). Beide Änderungsraten haben die Einheit „f pro x“, zum Beispiel °C pro Stunde oder m pro s.

**Tipp für die Matura:** „Um wie viel“ heißt absolute Änderung, „um wie viel Prozent“ relative Änderung, „pro Stunde“ oder „pro Jahr“ Änderungsrate, „zum Zeitpunkt“ momentane Änderungsrate.

**Wie geht es weiter?** Wie man f′(a) schnell berechnet, zeigt der [[Lernpfad: Ableitungsregeln]].""")

A('Selbsttest',['m6-ae-zuord','m6-ae-2aus5','m6-ae-st-temperatur'])

aenderungsraten=schritte

# ================= Lernpfad 2: Ableitungsregeln (M6) =================
schritte=[]
T('Worum geht es?',"""Im [[Lernpfad: Änderungsraten]] hast du ausgerechnet, wie schnell das Auto an der Ampel 3 Sekunden nach dem Start fährt: 6 m/s.

**Frage: Und nach 4 Sekunden? Nach 10 Sekunden? Musst du jedes Mal von vorne anfangen?**

[[Klick]]

Zum Glück nicht. Die Ableitung ist selbst eine Funktion, und für sie gibt es einfache Regeln. Damit leitest du jede Polynomfunktion in einer Zeile ab, danach auch Brüche, Wurzeln, eˣ, sin(x) und cos(x).""")

g_tan_auto={'x':'t in s','y':'s in m','xmin':0,'xmax':6,'xstep':1,'ymin':0,'ymax':36,'ystep':4,
  'kurven':[{'name':'s','f':'x^2'}],
  'sekante':{'modus':'tangente','b':3,'von':0,'bis':5,'schritt':0.1,'var':'t','fn':'s','ab':'v','bn':'t','ex':'s','ey':'m','er':'m/s','was':'Momentane Geschwindigkeit',
    'weiter':'Würde das Auto ab t = {p} s mit dieser Geschwindigkeit weiterfahren, also nicht mehr schneller werden, verliefe sein Graph ab P entlang der Tangente: Es käme in jeder Sekunde {m} m weiter.'},
  'neben':True,'unter':'Blau: der Weg s(t) = t². Lila: die Tangente y im Punkt P. Grün: das Steigungsdreieck mit Δt und Δy. Zieh P entlang der Kurve.'}
T('Die Ableitungsfunktion',"""Das Auto fährt an der Ampel los, sein Weg ist s(t) = t² (s in Metern, t in Sekunden).

**Frage: Wie schnell ist es 1, 2, 3, 4 und 5 Sekunden nach dem Start?**

[[Grafik 1]]

Die momentane Geschwindigkeit ist die Steigung der Tangente. Zieh den Punkt P entlang der Kurve und lies sie am Steigungsdreieck ab.

[[Klick]]

| t in s | 1 | 2 | 3 | 4 | 5 |
| v(t) in m/s | [[+]] 2 | [[+]] 4 | [[+]] 6 | [[+]] 8 | [[+]] 10 |

**Welche Formel passt zur Tabelle?**

[[Klick]]

Die Geschwindigkeit ist immer das Doppelte der Zeit:

~ v(t) = 2 · t

Zu jedem Zeitpunkt gehört genau eine Geschwindigkeit. Die Geschwindigkeit ist also selbst eine Funktion. Nach 10 Sekunden sind es v(10) = 2 · 10 = 20 m/s.""",[g_tan_auto])

T('Allgemein: Die Ableitungsfunktion',"""**Warum ist die Ableitung von f(x) = x² genau 2x?**

[[Klick]]

Der Differenzenquotient im Intervall [x; b] lässt sich kürzen, wie im vorigen Lernpfad:

~ [[Δf | Δx]] = [[f(b) − f(x) | b − x]] = [[b² − x² | b − x]] = [[(b − x) · (b + x) | b − x]] = b + x

Rückt b an x heran, wird daraus x + x = 2x. Das gilt für jede Stelle x.

[[Bild ar-ableitung]]

> **Ableitungsfunktion** f′ (kurz: Ableitung)
> ~ f′⁠(x) = [[lim b → x]] [[f(b) − f(x) | b − x]] = [[df | dx]] (x)
> Das ist die momentane Änderungsrate von f an der Stelle x. Sie entspricht
> • geometrisch: der Steigung der Tangente an der Stelle x
> • bei Bewegungen: der Geschwindigkeit zum Zeitpunkt t, also s′⁠(t) = v(t)

Das Berechnen von f′ heißt **Ableiten** oder **Differenzieren**.""")

A('Übung 1: Die Ableitung von x³',['m6-ar-tan-x3','m6-ar-muster3'])

T('Die Potenzregel',"""Zwei Ableitungen kennst du schon:

| f(x) | x² | x³ |
| f′(x) | 2 · x | 3 · x² |

**Frage: Was ist dann wohl die Ableitung von x⁴?**

[[Klick]]

Die Hochzahl wandert als Faktor nach vorne, und die neue Hochzahl ist um 1 kleiner:

~ (x⁴)′ = 4 · x³

> **Potenzregel**
> ~ f(x) = xⁿ    → f′⁠(x) = n · xⁿ⁻¹
> Hochzahl als Faktor nach vorne, neue Hochzahl um 1 kleiner.

| f(x) | x⁵ | x¹⁰ | x |
| f′(x) | [[+]] 5x⁴ | [[+]] 10x⁹ | [[+]] 1 |

[[Klick]]

Bei x = x¹ ergibt die Regel 1 · x⁰ = 1. Das passt: Die Gerade y = x hat überall die Steigung 1.""")

A('Übung 2: Potenzregel',['m6-ar-potenz-luecke','m6-ar-x3-wert'])

g_stein={'x':'t in s','y':'s in m','xmin':0,'xmax':3.5,'xstep':0.5,'ymin':0,'ymax':60,'ystep':10,
  'kurven':[{'name':'s','f':'5*x^2','bis':3.4}],
  'sekante':{'modus':'tangente','b':2,'von':0,'bis':2.5,'schritt':0.1,'var':'t','fn':'s','ab':'v','bn':'t','ex':'s','ey':'m','er':'m/s','was':'Geschwindigkeit des Steins',
    'weiter':'Würde der Stein ab t = {p} s nicht mehr schneller werden, verliefe sein Graph ab P entlang der Tangente: Er fiele in jeder Sekunde {m} m weiter.'},
  'neben':True,'unter':'Blau: der Fallweg s(t) = 5 · t². Lila: die Tangente bei t = 2. Zieh P und vergleiche mit v(t) = 10t.'}
g_konst={'x':'t in s','y':'s in m','xmin':0,'xmax':5,'xstep':1,'ymin':0,'ymax':36,'ystep':4,
  'kurven':[{'name':'A','f':'x^2','farbe':'#1f4e9e','strich':''},{'name':'B','f':'x^2+10','bis':5,'farbe':'#c0392b','strich':''},
            {'f':'6*x-9','von':1.5,'bis':5,'farbe':'#7d3c98','strich':'7 5'},{'f':'6*x+1','von':0,'bis':5,'farbe':'#7d3c98','strich':'7 5'}],
  'marken':[{'x':3,'y':9,'t':'(3 | 9)','pos':'r'},{'x':3,'y':19,'t':'(3 | 19)','pos':'ol'}],
  'neben':True,'unter':'Blau: s(t) = t². Rot: s(t) = t² + 10. Die Tangenten bei t = 3 sind parallel.'}
T('Faktoren und Konstanten',"""**Frage: Wie schnell ist ein fallender Stein nach 2 Sekunden?**

[[Grafik 1]]

Nach t Sekunden ist er s(t) = 5 · t² Meter tief gefallen (mit g ≈ 10 m/s²).

[[Klick]]

Der Faktor 5 bleibt beim Ableiten stehen:

~ v(t) = s′(t) = 5 · 2t = 10t

Nach 2 Sekunden sind es also v(2) = 10 · 2 = 20 m/s.

> **Faktorregel**
> ~ g(x) = k · f(x)    → g′⁠(x) = k · f′⁠(x)
> Ein Faktor bleibt beim Ableiten stehen.

**Frage: Auto A startet an der Ampel, Auto B gleichzeitig 10 m weiter vorne. Ist B deshalb auch schneller?**

[[Klick]]

[[Grafik 2]]

Nein. Der Graph von B ist nur um 10 nach oben verschoben, die Tangenten sind parallel. Der Summand 10 fällt beim Ableiten weg:

~ (t² + 10)′ = 2t

> **Konstante**
> ~ f(x) = k    → f′⁠(x) = 0
> Eine Zahl ohne x fällt beim Ableiten weg. Am Graphen: Die waagrechte Gerade y = k hat überall die Steigung 0.""",[g_stein,g_konst])

g_summe={'x':'t in s','y':'s in m','xmin':0,'xmax':5,'xstep':1,'ymin':0,'ymax':50,'ystep':5,
  'kurven':[{'name':'s','f':'5*x+x^2'}],
  'sekante':{'modus':'tangente','b':1,'von':0,'bis':4,'schritt':0.1,'var':'t','fn':'s','ab':'v','bn':'t','ex':'s','ey':'m','er':'m/s','was':'Momentane Geschwindigkeit'},
  'neben':True,'unter':'Blau: s(t) = 5t + t². Zieh P auf t = 3 und vergleiche mit der Rechnung.'}
T('Die Summenregel',"""**Frage: Ein Auto fährt mit 5 m/s über die Haltelinie und gibt dann Gas. Wie schnell ist es nach 3 Sekunden?**

[[Grafik 1]]

Sein Weg setzt sich aus zwei Teilen zusammen, 5t vom gleichmäßigen Fahren und t² vom Gasgeben: s(t) = 5t + t².

[[Klick]]

Jeder Teil wird für sich abgeleitet:

~ v(t) = s′(t) = 5 + 2t

Nach 3 Sekunden sind es v(3) = 5 + 2 · 3 = 11 m/s.

> **Summenregel**
> ~ h(x) = f(x) ± g(x)    → h′⁠(x) = f′⁠(x) ± g′⁠(x)
> Jeder Teil wird für sich abgeleitet, auch bei Differenzen.

**Alle Regeln zusammen:** Leite f(x) = 2x³ − 4x² + 3x − 7 ab.

[[Klick]]

~ f′(x) = 2 · 3x² − 4 · 2x + 3 − 0
~ = 6x² − 8x + 3""",[g_summe])

T('Höhere Ableitungen: noch einmal ableiten',"""Das Auto von vorhin gibt Gas. Sein Weg ist s(t) = 5t + t², seine Geschwindigkeit v(t) = 5 + 2t.

**Um wie viel wird es in jeder Sekunde schneller?**

[[Klick]]

Auch v ist eine Funktion, man kann sie wieder ableiten:

~ v′(t) = 2

Das Auto wird in jeder Sekunde um 2 m/s schneller. In der Physik heißt das **Beschleunigung**: a = 2 m/s².

| Größe | [[+]] Funktion |
| Weg | s(t) = 5t + t² |
| Geschwindigkeit | v(t) = s′⁠(t) = 5 + 2t |
| Beschleunigung | a(t) = v′⁠(t) = s″⁠(t) = 2 |

[[Klick]]

Jede Zeile ist die Ableitung der Zeile darüber. Die Beschleunigung ist also die **zweite Ableitung** des Weges. Man schreibt s″(t) und sagt „s zwei Strich von t“.

**Genauso bei der Polynomfunktion von vorhin:** f(x) = 2x³ − 4x² + 3x − 7

[[Klick]]

~ f′(x) = 6x² − 8x + 3
~ f″(x) = 12x − 8
~ f‴(x) = 12

> **Höhere Ableitungen**
> Die Ableitung von f′ heißt **zweite Ableitung** f″, die Ableitung von f″ heißt dritte Ableitung f‴.
> In der Physik ist die Geschwindigkeit die erste und die Beschleunigung die zweite Ableitung des Weges:
> ~ v(t) = s′⁠(t)  a(t) = v′⁠(t) = s″⁠(t)""")

A('Übung 3: Regeln anwenden',['m-d-ableitung','m6-ar-summe','m6-ar-zweite','m6-ar-param-abc','m6-ar-param-stelle'])

T('Brüche und Wurzeln ableiten',"""Die Potenzregel gilt auch für negative Hochzahlen und für Brüche als Hochzahl. Schreib die Funktion dafür zuerst als Potenz.

**Beispiel 1: f(x) = [[1 | x]]**

[[Klick]]

~ f(x) = [[1 | x]] = x⁻¹
~ f′(x) = −1 · x⁻² = −[[1 | x²]]

Die neue Hochzahl ist −1 − 1 = −2.

**Beispiel 2: g(x) = √x**

[[Klick]]

~ g(x) = √x = x[[^½]]
~ g′(x) = ½ · x[[^−½]] = [[1 | 2√x]]

Die neue Hochzahl ist ½ − 1 = −½.

**Beispiel 3: h(x) = ³√(x²)**

[[Klick]]

~ h(x) = ³√(x²) = x[[^2/3]]
~ h′(x) = [[2 | 3]] · x[[^−1/3]] = [[2 | 3 · ³√x]]

Die neue Hochzahl ist [[2 | 3]] − 1 = −[[1 | 3]].

> **Potenzregel für alle Hochzahlen**
> ~ (x[[^q]])′ = q · x[[^q − 1]]
> Zuerst als Potenz schreiben:
> ~ [[1 | xⁿ]] = x⁻ⁿ      ⁿ√x = x[[^1/n]]      ⁿ√(xᵐ) = x[[^m/n]]

In der Formelsammlung steht die Regel genau so, mit q statt n.""")

T('Ableiten mit Technologie',"""Bei der Matura darfst du Technologie verwenden. Die Regeln brauchst du trotzdem, zum Kontrollieren und um das Ergebnis zu verstehen.

**Beispiel:** Wie steil ist der Graph von f(x) = [[4 | x]] + √x an der Stelle x = 4?

| | GeoGebra (CAS) | TI-Nspire CAS | ClassPad II |
| Funktion | f(x) := 4/x + sqrt(x) | f(x):=4/x+√(x) | Define f(x)=4/x+√(x) |
| Ableitung | f'(x) | d(f(x),x) | diff(f(x),x) |
| Steigung bei 4 | f'(4) | d(f(x),x)∣x=4 | diff(f(x),x,1,4) |

[[Klick]]

~ f′(x) = −[[4 | x²]] + [[1 | 2√x]]

Jetzt 4 statt x einsetzen und erst danach ausrechnen:

~ f′(4) = −[[4 | 4²]] + [[1 | 2√4]]
~ = −[[4 | 16]] + [[1 | 4]] = 0

An der Stelle 4 ist die Tangente waagrecht. Schreib bei der Matura dazu, was du eingegeben hast, und das Ergebnis in der üblichen Schreibweise.""")

A('Übung 4: Brüche und Wurzeln',['m6-ar-bruch','m6-ar-wurzel'])

g_exp={'x':'x','y':'y','xmin':-2,'xmax':3,'xstep':0.5,'ymin':0,'ymax':10,'ystep':1,
  'kurven':[{'name':'f','f':'exp(x)'}],
  'sekante':{'modus':'tangente','b':1,'von':-1.5,'bis':1.5,'schritt':0.1,'var':'x','fn':'f','bn':'x','was':'Steigung','nk':2},
  'neben':True,'unter':'Blau: f(x) = eˣ. Bei x = 1 ist der Funktionswert 2,72 und die Steigung auch.'}
g_sin={'x':'x','y':'y','xmin':0,'xmax':6.5,'xstep':1,'ymin':-1.5,'ymax':1.5,'ystep':0.5,
  'kurven':[{'name':'sin','f':'sin(x)'},{'name':'cos','f':'cos(x)','farbe':'#c0392b','strich':'7 5'}],
  'sekante':{'modus':'tangente','b':0,'von':0,'bis':6.2,'schritt':0.1,'var':'x','fn':'sin','bn':'x','was':'Steigung von sin'},
  'neben':True,'unter':'Blau: sin(x). Rot gestrichelt: cos(x). Lila: die Tangente bei x = 0 mit der Steigung 1 = cos(0).'}
T('eˣ, sin und cos ableiten',"""**Frage: Gibt es eine Funktion, deren Steigung überall so groß ist wie ihr Funktionswert?**

[[Grafik 1]]

Zieh P an verschiedene Stellen und vergleiche die Steigung der Tangente mit dem Funktionswert.

[[Klick]]

Bei f(x) = eˣ sind beide immer gleich groß. Die Ableitung von eˣ ist wieder eˣ. Das macht die Zahl e ≈ 2,718 so besonders.

**Und beim Sinus?**

[[Grafik 2]]

Zieh P und vergleiche die Steigung von sin mit dem Wert der roten Kurve an derselben Stelle.

[[Klick]]

Die Steigung von sin(x) ist genau cos(x). Bei x = 0 ist sie 1, beim Hochpunkt ist sie 0.

> **Ableitungen aus der Formelsammlung** (x im Bogenmaß)
> | f(x) | eˣ | aˣ | sin(x) | cos(x) |
> | f′(x) | eˣ | ln(a) · aˣ | cos(x) | −sin(x) |

aˣ brauchst du selten, meistens schreibt man die Basis e. Beispiel: (2ˣ)′ = ln(2) · 2ˣ ≈ 0,69 · 2ˣ. Mit a = e bleibt wegen ln(e) = 1 nur eˣ übrig.""",[g_exp,g_sin])

T('Die Regel für f(k · x)',"""**Frage: Wie leitet man ab, wenn statt x ein Vielfaches von x dasteht, zum Beispiel e[[^2x]] oder sin(3x)?**

[[Klick]]

> **Regel für f(k · x)**
> ~ g(x) = f(k · x)    → g′⁠(x) = k · f′⁠(k · x)
> Ableiten wie gewohnt, k · x bleibt dabei stehen. Dann die Zahl k als Faktor davor schreiben.

| g(x) | e[[^2x]] | sin(3x) | cos(0,5x) |
| k | 2 | 3 | 0,5 |
| g′(x) | [[+]] 2 · e[[^2x]] | [[+]] 3 · cos(3x) | [[+]] −0,5 · sin(0,5x) |""")

g_video={'x':'t in s','y':'Weg in m','xmin':0,'xmax':6,'xstep':1,'ymin':0,'ymax':64,'ystep':8,
  'kurven':[{'name':'s','f':'x^2'},{'name':'g','f':'(2*x)^2','bis':4,'farbe':'#c0392b','strich':''}],
  'sekante':{'modus':'tangente','kurve':1,'b':3,'von':0.5,'bis':3,'schritt':0.1,'var':'t','fn':'g','bn':'t','ex':'s','ey':'m','er':'m/s','was':'Geschwindigkeit im Video'},
  'neben':True,'unter':'Blau: der Weg in Wirklichkeit, s(t) = t². Rot: der Weg im Video, g(t) = (2t)². Lila: die Tangente bei t = 3.'}
T('Für Interessierte: Warum kommt k nach vorne?',"""Dieser Schritt ist freiwillig. Für die Matura genügt die Regel aus dem Schritt davor.

**Ein Video vom Auto an der Ampel läuft doppelt so schnell ab. Wie schnell sieht das Auto im Video nach 3 Sekunden aus?**

[[Grafik 1]]

In Wirklichkeit gilt s(t) = t² und s′(t) = 2t.

[[Klick]]

Nach 3 Sekunden Video sieht man das Auto dort, wo es in Wirklichkeit nach 2 · 3 = 6 Sekunden ist. Dort fährt es s′(6) = 2 · 6 = 12 m/s. Im Video sieht alles doppelt so schnell aus:

~ g′(3) = 2 · s′(6) = 2 · 12 = 24 m/s

Die 2 kommt also zweimal vor: in der Klammer, weil das Video schon weiter ist, und davor, weil alles doppelt so schnell aussieht. Zu jeder Zeit t gilt:

~ g(t) = s(2t)
~ g′(t) = 2 · s′(2t)

**Probe:** Aus s(t) = t² wird g(t) = (2t)² = 4t². Also ist g′(t) = 8t und g′(3) = 8 · 3 = 24 ✓

Die Regel ist ein einfacher Fall der **Kettenregel**.""",[g_video])

A('Übung 5: eˣ, sin, cos und f(k · x)',['m6-ar-kx-exp','m6-ar-kx-exp-wert','m6-ar-kx-schwingung'])

T('Das Wichtigste auf einen Blick',"""> | Regel | Funktion | Ableitung | Beispiel |
> | Potenzregel | f(x) = xⁿ | f′(x) = n · xⁿ⁻¹ | (x⁵)′ = 5x⁴ |
> | Konstante | f(x) = k | f′(x) = 0 | (7)′ = 0 |
> | Faktorregel | g(x) = k · f(x) | g′(x) = k · f′(x) | (5t²)′ = 10t |
> | Summenregel | h(x) = f(x) ± g(x) | h′(x) = f′(x) ± g′(x) | (5t + t²)′ = 5 + 2t |
> | Zweite Ableitung | f′(x) | f″(x) | (5 + 2t)′ = 2 |
> | Brüche, Wurzeln | [[1 | x]] = x⁻¹, √x = x[[^½]], ⁿ√x = x[[^1/n]] | zuerst als Potenz schreiben | (√x)′ = [[1 | 2√x]] |
> | Exponentialfunktion | eˣ, aˣ | eˣ, ln(a) · aˣ | (2ˣ)′ = ln(2) · 2ˣ |
> | Sinus, Cosinus | sin(x), cos(x) | cos(x), −sin(x) | (sin x)′ = cos x |
> | Regel für f(k · x) | g(x) = f(k · x) | g′(x) = k · f′(k · x) | (e[[^2x]])′ = 2 · e[[^2x]] |

Die Ableitung f′ gibt an jeder Stelle die Steigung der Tangente an, also die momentane Änderungsrate. Ist s(t) ein Weg, dann ist s′(t) = v(t) die Geschwindigkeit und s″(t) = a(t) die Beschleunigung.

**Tipp für die Matura:** Die Regeln stehen in der Formelsammlung, die Potenzregel dort mit q statt n. Mit Technologie: [[GeoGebra: Ableitung(…) in GeoGebra.]] [[TI-Nspire: d(…, x) am TI-Nspire.]] [[ClassPad: diff(…, x) am ClassPad.]]

**Wie geht es weiter?** Im [[Lernpfad: Mit der Ableitung arbeiten]] berechnest du mit der Ableitung momentane Änderungsraten, Tangenten und Näherungswerte.""")

A('Selbsttest',['m6-ar-st-2aus5','m6-ar-st-wurf','m6-ar-st-drohne'])
ableitungsregeln=schritte

# ================= Lernpfad 3: Mit der Ableitung arbeiten (M6) =================
# Johannes 24.12.2026, 08:11 und 08:14: Umgang mit der Ableitungsfunktion üben, auch im Kontext (Stelle mit Steigung −2,
# „was wäre, wenn es ab hier konstant weiterwächst?“ = Tangente, Linearisierung des Wachstums), „lege Wert auf Veranschaulichung“.
# 08:19: Grundkonzept: im Lernpfad nur grundlegendes Üben (auch Maturaniveau), das reine Üben gehört in die Aufgabenpakete.
schritte=[]
T('Worum geht es?',"""[[Bild sonnenblume]]

Eine junge Sonnenblume wird jede Woche gemessen. In der 1. Woche wächst sie 8 cm, in der 2. Woche 20 cm.

**Wie schnell wächst sie genau 1 Woche nach dem Keimen?**

[[Klick]]

Das sagen die Messungen nicht genau, denn die Sonnenblume wird ständig schneller. Die Antwort liefert die Ableitung. In diesem Lernpfad beantwortest du damit drei Fragen:
1. Wie schnell ändert sich etwas genau jetzt?
2. Wann ändert es sich genau so schnell?
3. Wie ginge es weiter, wenn es ab jetzt gleichmäßig weiterginge?""")

g_sonne={'x':'t in Wochen','y':'h in cm','xmin':0,'xmax':3,'xstep':1,'ymin':0,'ymax':60,'ystep':10,
  'kurven':[{'name':'h','f':'9*x^2-x^3'}],
  'sekante':{'modus':'tangente','b':1,'von':0,'bis':2,'schritt':0.1,'var':'t','fn':'h','bn':'t','ex':'Woche','ey':'cm','er':'cm pro Woche','was':'Wachstumsgeschwindigkeit',
    'weiter':'Würde die Sonnenblume ab t = {p} gleichmäßig weiterwachsen, verliefe ihr Graph ab P entlang der Tangente: Sie wüchse {m} cm pro Woche.'},
  'neben':True,'unter':'Blau: die Höhe h(t) = 9t² − t³. Lila: die Tangente y im Punkt P. Grün: das Steigungsdreieck. Zieh P entlang der Kurve.'}
T('Wie schnell wächst sie genau jetzt?',"""Für die ersten 6 Wochen beschreibt diese Funktion die Höhe der Sonnenblume recht gut:

~ h(t) = 9t² − t³

Dabei ist h in cm und t in Wochen nach dem Keimen, 0 ≤ t ≤ 6.

[[Grafik 1]]

**Wie schnell wächst die Sonnenblume nach genau 1 Woche?**

[[Klick]]

~ h′(t) = 18t − 3t²
~ h′(1) = 18 · 1 − 3 · 1²
~ = 18 − 3 = 15 cm pro Woche

**Was bedeutet h′(1) = 15 im Zusammenhang?**

[[Klick]]

Eine Woche nach dem Keimen wächst die Sonnenblume momentan mit 15 cm pro Woche. Das heißt: Würde sie ab jetzt genau so schnell weiterwachsen, kämen jede Woche 15 cm dazu.

**Achtung:** Das heißt nicht, dass sie 15 cm hoch ist, denn h(1) = 9 · 1² − 1³ = 8 cm. Es heißt auch nicht, dass sie in der 2. Woche genau 15 cm wächst, denn sie wird ja schneller.

> **f′(x) im Zusammenhang deuten**
> • f′(x) ist die momentane Änderungsrate von f an der Stelle x.
> • Die Einheit von f′ ist „Einheit von f pro Einheit von x“.
> • f′(x) > 0: f nimmt an der Stelle x zu. f′(x) < 0: f nimmt ab.""",[g_sonne])

T('Wann wächst sie am schnellsten?',"""Zu jedem Zeitpunkt t gehört genau eine Wachstumsgeschwindigkeit h′(t). Auch h′ hat also einen Graphen.

[[Animation ableitungsgraph]]

Zieh den Regler langsam von links nach rechts oder drück „Abspielen“. Die grüne Strecke ist so lang, wie die Tangente in 1 Woche steigt. Genau so hoch liegt der Punkt Q. Q zeichnet den Graphen von h′.

**Wann wächst die Sonnenblume am schnellsten?**

[[Klick]]

Am höchsten Punkt des Graphen von h′. Das ist eine nach unten offene Parabel:

~ h′(t) = 18t − 3t² = 3t · (6 − t)

Ihre Nullstellen sind 0 und 6, der Scheitel liegt in der Mitte bei t = 3. Nach 3 Wochen wächst die Sonnenblume am schnellsten, mit

~ h′(3) = 18 · 3 − 3 · 3²
~ = 54 − 27 = 27 cm pro Woche

> **Graph von f und Graph von f′**
> Die Steigung von f an der Stelle x ist die Höhe des Graphen von f′ an derselben Stelle.""")

T('Was bedeutet f′ in anderen Zusammenhängen?',"""Die Ableitung ist immer eine momentane Änderungsrate. Was das genau heißt, hängt vom Zusammenhang ab:

| Funktion | [[+]] f′ bedeutet | [[++]] Einheit von f′ |
| Weg s(t) in m, t in s | Geschwindigkeit v(t) = s′(t) | m/s |
| Geschwindigkeit v(t) in m/s | Beschleunigung a(t) = v′(t) | m/s² |
| Wassermenge V(t) in Litern, t in Minuten | Zufluss (V′ < 0: Abfluss) | Liter pro Minute |
| Kosten K(x) in € für x Stück | Grenzkosten: etwa die Mehrkosten für ein weiteres Stück | € pro Stück |
| Höhe h(x) einer Straße, beides in m | Steigung, zum Beispiel 0,12 = 12 % | m pro m |

[[Klick]]

[[Bild strasse]]

**V(t) ist die Wassermenge in einem Becken in Litern, t in Minuten. Was bedeutet V′(10) = −8?**

[[Klick]]

Nach 10 Minuten nimmt die Wassermenge momentan um 8 Liter pro Minute ab.

**K(x) sind die Kosten in € für x Stück. Was bedeutet K′(100) = 7?**

[[Klick]]

Bei 100 Stück steigen die Kosten momentan um 7 € pro Stück. Das 101. Stück kostet also ungefähr 7 € zusätzlich.

**h(x) ist die Höhe einer Straße in m. Was bedeutet h′(60) = 0,12?**

[[Klick]]

An der Stelle x = 60 m hat die Straße eine Steigung von 0,12 = 12 %.""")

A('Übung 1: Ableitung berechnen und deuten',['m6-aa-deuten-sonne','m6-aa-kosten','m6-aa-param-bakterien'])

T('Stellen mit vorgegebener Steigung',"""Jetzt umgekehrt: Die Geschwindigkeit ist gegeben, gesucht ist der Zeitpunkt.

**Wann wächst die Sonnenblume momentan mit 15 cm pro Woche?**

[[Animation steigungsuche]]

Unten schneidet die grüne Gerade y = k den Graphen von h′. Genau darüber hat die Tangente an h die Steigung k. **Stell den Regler auf k = 15.**

[[Klick]]

Setze h′(t) = 15:

~ 18t − 3t² = 15 | − 15
~ −3t² + 18t − 15 = 0 | : (−3)
~ t² − 6t + 5 = 0
~ t = 3 ± √(9 − 5)
~ t = 3 ± 2

Es gibt zwei Zeitpunkte: t₁ = 1 und t₂ = 5. Beide liegen im Bereich 0 ≤ t ≤ 6 des Modells.

> **Stelle mit vorgegebener Steigung k**
> 1. Ableitung f′(x) bestimmen.
> 2. Gleichung f′(x) = k lösen.
> 3. Den Punkt mit f(x) berechnen, nicht mit f′(x).
> Sonderfall k = 0: Dort ist die Tangente waagrecht. Es kann ein Hochpunkt, ein Tiefpunkt oder ein Sattelpunkt sein, mehr dazu im [[Lernpfad: Kurvendiskussion]].

**Mit Technologie:** h(t) definieren, dann:
• **GeoGebra (CAS):** Löse(h'(t) = 15, t)
• **TI-Nspire CAS:** solve(d(h(t),t)=15,t)
• **ClassPad II:** solve(diff(h(t),t)=15,t)""")

A('Übung 2: Stellen mit vorgegebener Steigung',['m6-aa-steigung-minus2','m6-aa-strasse','m6-aa-param-stelle'])

g_tan1={'x':'t in Wochen','y':'h in cm','xmin':0,'xmax':3,'xstep':1,'ymin':0,'ymax':60,'ystep':10,
  'kurven':[{'name':'h','f':'9*x^2-x^3'},{'f':'15*x-7','von':0.4667,'farbe':'#7d3c98','strich':''}],
  'marken':[{'x':1,'y':8,'t':'P(1 | 8)','pos':'ol'},{'x':2,'y':23,'t':'(2 | 23)','pos':'ur'},{'x':2,'y':28,'t':'(2 | 28)','pos':'ol'},{'x':2.35,'y':24,'t':'Tangente y','pos':'r','punkt':False,'farbe':'#7d3c98'}],
  'neben':True,'unter':'Blau: h(t) = 9t² − t³. Lila: die Tangente in P(1 | 8). So ginge es mit gleichbleibend 15 cm pro Woche weiter.'}
T('Die Tangente: gleichmäßig weiter',"""Nach 1 Woche ist die Sonnenblume 8 cm hoch und wächst momentan mit 15 cm pro Woche.

**Wie hoch wäre sie nach 2 Wochen, wenn sie ab t = 1 gleichmäßig weiterwüchse?**

[[Klick]]

[[Grafik 1]]

Dann kämen in der 2. Woche 15 cm dazu, sie wäre 23 cm hoch. Ihr Graph verliefe ab P(1 | 8) entlang der **Tangente**. Laut Modell sind es h(2) = 9 · 2² − 2³ = 28 cm, denn in Wirklichkeit wird sie schneller.

**Welche Gleichung hat diese Tangente?**

[[Klick]]

Eine Gerade hat die Gleichung y = k · t + d. Die Steigung ist k = h′(1) = 15, und der Punkt P liegt auf der Geraden:

~ 8 = 15 · 1 + d | − 15
~ d = −7

Die Tangente hat also die Gleichung y = 15t − 7.""",[g_tan1])

T('Allgemein: Die Tangente',"""Die Tangente ist eine Gerade, von der man die Steigung und einen Punkt kennt. Solche Geraden stellst du schon seit M3 auf (siehe [[Lernpfad: Lineare Funktionen: k und d]]). Neu ist nur, dass die Steigung von der Ableitung kommt.

Die Stelle, an der die Tangente berührt, heißt hier a, denn x ist schon die Variable der Geraden.

> **Tangente an f an der Stelle a**
> ~ y = k · x + d
> 1. Steigung k = f′(a) berechnen.
> 2. Punkt P(a | f(a)) berechnen.
> 3. k und P in y = k · x + d einsetzen und d ausrechnen.

**Mit Technologie:** h(t) definieren, dann:
• **GeoGebra (CAS):** Tangente(1, h)
• **TI-Nspire CAS:** tangentLine(h(t),t,1)
• **ClassPad II:** tanLine(h(t),t,1)""")

T('Wie gut ist die lineare Näherung?',"""Mit der Tangente kann man Funktionswerte in der Nähe von P schätzen. **Wovon hängt es ab, wie gut die Schätzung ist?**

[[Klick]]

[[Animation linearisierung]]

Vergrößere den Schritt Δt und beobachte die rote Strecke. Schalte dann die Lupe ein.

[[Klick]]

| Schritt ab t = 1 | Δt = 0,5 | Δt = 1 | Δt = 2 |
| Tangente in cm | [[+]] 15,5 | [[+]] 23 | [[+]] 38 |
| Modell in cm | [[+]] 16,875 | [[+]] 28 | [[+]] 54 |
| Unterschied in cm | [[+]] 1,375 | [[+]] 5 | [[+]] 16 |

[[Klick]]

Je kleiner der Schritt, desto besser die Schätzung. Ganz nah bei P sieht der Graph fast aus wie eine Gerade, nämlich wie die Tangente.

> **Lineare Näherung** in der Nähe der Stelle a
> ~ Δf ≈ f′⁠(a) · Δx
> In Worten: Die Änderung ist ungefähr Steigung mal Schritt.""")

A('Übung 3: Tangente und lineare Näherung',['m6-aa-tangente-sonne1','m6-aa-param-tangente'])

T('Das Wichtigste auf einen Blick',"""> | Frage | So geht es | Beispiel Sonnenblume |
> | Wie schnell ändert sich f an der Stelle x? | f′(x) berechnen, Einheit: Einheit von f pro Einheit von x | h′(1) = 15 cm pro Woche |
> | Wo hat f die Steigung k? | Gleichung f′(x) = k lösen, Lösungen im Kontext prüfen | h′(t) = 15 bei t = 1 und t = 5 |
> | Wo ändert sich f am stärksten? | am höchsten Punkt des Graphen von f′ | h′(3) = 27 cm pro Woche |
> | Wie ginge es gleichmäßig weiter? | Tangente y = k · x + d mit k = f′(a), sie geht durch den Punkt von f an der Stelle a | y = 15t − 7 |
> | Wie groß ist die Änderung ungefähr? | Δf ≈ f′(a) · Δx, gut für kleine Δx | Δh ≈ 15 · 0,5 = 7,5 cm |

**Typische Fehler bei der Matura:**
• Den Funktionswert f(x) mit der Ableitung f′(x) verwechseln (Höhe statt Geschwindigkeit)
• Die momentane mit der mittleren Änderungsrate verwechseln
• Beim Punkt in f′ statt in f einsetzen
• Die Einheit vergessen

**Wie geht es weiter?** Mit der Ableitung findest du heraus, wo ein Graph steigt oder fällt und wo er seinen höchsten oder tiefsten Punkt hat.""")

A('Selbsttest',['m6-aa-st-2aus5','m6-aa-st-graph','m6-aa-st-pegel'])
ableitung_anwenden=schritte

# ================= Lernpfad 4: Graphisch ableiten (M6) =================
# Johannes 24.12.2026, 09:10: Lernpfad mit graphischem Ableiten (AN 3.2), „da bieten sich natürlich wieder schöne Animationen an“.
# Aufbau nach dem Vorbild „Ableitungsregeln“: roter Faden Wanderung, entdecken mit Animationen, Merkboxen, kurze Übungen, Selbsttest.
schritte=[]
g_profil={'x':'x in km','y':'h in m','xmin':0,'xmax':8,'xstep':1,'ymin':750,'ymax':1000,'ystep':50,
  'kurven':[{'name':'h','f':'5*x^3-60*x^2+180*x+800','farbe':'#6d4c41'}],
  'marken':[{'x':2,'y':960,'t':'Gipfel','pos':'o'},{'x':6,'y':800,'t':'Tal','pos':'u'}],
  'neben':True,'unter':'Höhenprofil einer Wanderung: x ist der Weg in km, h(x) die Seehöhe in m. Die Hochachse beginnt bei 750 m.'}
T('Worum geht es?',"""[[Grafik 1]]

Die Wander-App zeigt das Höhenprofil einer Wanderung. Eine Freundin meint: „Am Gipfel ist es am steilsten, dort ist man ja am höchsten.“

**Stimmt das?**

[[Klick]]

Nein. Am Gipfel geht es weder bergauf noch bergab: Die Tangente ist waagrecht, die Steigung ist h′(2) = 0. Die Höhe h(x) und die Steigung h′(x) sind zwei verschiedene Dinge.

In diesem Lernpfad liest du nur aus Graphen ab, ganz ohne Funktionsterm: vom Graphen von f zum Graphen von f′ und wieder zurück.""",[g_profil])

T('Bergauf, bergab: Was zeigt h′?',"""**Wo ist die Steigung h′ positiv, wo negativ, wo null? Und wo geht es am steilsten bergab?**

[[Klick]]

[[Animation wanderung]]

Bis km 2 geht es bergauf: h′ > 0. Am Gipfel (km 2) und im Tal (km 6) ist die Tangente waagrecht: h′ = 0. Dazwischen geht es bergab: h′ < 0. Am steilsten bergab geht es bei km 4. Dort hat der Graph von h′ seinen Tiefpunkt: h′(4) = −60 m pro km, also 6 % Gefälle.

> **Vom Graphen von f zum Graphen von f′**
> • f steigt: f′ > 0, der Graph von f′ liegt über der x-Achse.
> • f fällt: f′ < 0, der Graph von f′ liegt unter der x-Achse.
> • Waagrechte Tangente, zum Beispiel im Hoch- oder Tiefpunkt: f′ = 0, der Graph von f′ hat dort eine Nullstelle.
> • Wo f am steilsten steigt oder fällt, hat der Graph von f′ einen Hoch- oder Tiefpunkt.""")

g_kub={'x':'x','y':'f(x)','xmin':-2.5,'xmax':2.5,'xstep':0.5,'ymin':-4,'ymax':4,'ystep':1,
  'kurven':[{'name':'f','f':'x^3-3*x'}],'marken':[{'x':-1,'y':2,'t':'H','pos':'o'},{'x':1,'y':-2,'t':'T','pos':'u'}],
  'neben':True,'unter':'Nur der Graph von f ist gegeben, kein Funktionsterm.'}
T('Den Graphen von f′ skizzieren: fünf Schritte',"""Das geht auch ohne Funktionsterm. Gegeben ist nur der Graph einer Polynomfunktion f vom Grad 3:

[[Grafik 1]]

**Wie sieht der Graph von f′ aus?**

[[Klick]]

1. **Grad überlegen:** f hat den Grad 3, also hat f′ den Grad 2. Der Graph von f′ ist eine Parabel.
2. **Waagrechte Tangenten suchen:** im Hochpunkt bei x = −1 und im Tiefpunkt bei x = 1. Dort hat f′ Nullstellen.
3. **Steigen und Fallen:** Links von −1 und rechts von 1 steigt f, dort ist f′ > 0. Dazwischen fällt f, dort ist f′ < 0.
4. **Steilste Stelle:** Zwischen −1 und 1 fällt f bei x = 0 am steilsten. Dort hat f′ einen Tiefpunkt. Ein Steigungsdreieck an der Tangente liefert f′(0) = −3.
5. **Verbinden:** eine nach oben offene Parabel durch (−1 | 0), (1 | 0) und den Tiefpunkt (0 | −3).

[[Bild fskizzefertig]]""",[g_kub])

T('Die graphische Ableitungstabelle',"""Aus Grad 3 wurde eine Parabel. **Wie geht es weiter, wenn man immer wieder ableitet?**

[[Klick]]

| | Zahl vor x³ positiv | Zahl vor x³ negativ |
| f: Grad 3 | [[Skizze ga-p3]] | [[Skizze ga-n3]] |
| [[+]] f′: Grad 2 | [[++]] [[Skizze ga-p2]] | [[++]] [[Skizze ga-n2]] |
| [[+]] f″: Grad 1 | [[++]] [[Skizze ga-p1]] | [[++]] [[Skizze ga-n1]] |
| [[+]] f‴: Grad 0 | [[++]] [[Skizze ga-p0]] | [[++]] [[Skizze ga-n0]] |""")

T('Besondere Stellen von f und f′',"""**Welche besonderen Stellen von f und f′ gehören zusammen?**

[[Klick]]

[[Bild newtrick]]

• In den Extremstellen von f ist die Tangente waagrecht, die Steigung ist 0. Dort hat f′ eine **Nullstelle**.
• Wo es am steilsten bergauf oder bergab geht, ist die Steigung extrem. Dort hat f′ eine **Extremstelle**. So eine Stelle von f nennen wir **Wendestelle**, mehr dazu im [[Lernpfad: Kurvendiskussion]].

> **Besondere Stellen**
> | Graph von f | Graph von f′ |
> | Extremstelle | Nullstelle |
> | extreme Steigung (Wendestelle) | Extremstelle |""")

g_x3={'x':'x','y':'y','xmin':-2,'xmax':2,'xstep':1,'ymin':-4,'ymax':4,'ystep':1,
  'kurven':[{'name':'f','f':'x^3'},{'name':'f′','f':'3*x^2','farbe':'#c0392b','strich':''}],'marken':[{'x':0,'y':0,'t':'Sattelpunkt','pos':'ur'}],
  'unter':'Blau: f(x) = x³. Rot: f′(x) = 3x².'}
T('Jetzt zeichnest du',"""Zeichne den Graphen von f′ selbst, mit Maus, Stift oder Finger: zuerst für f(x) = −x² + 4x, dann für x³ − 3x. Die Hilfen zeigen die waagrechten Tangenten und wo f steigt oder fällt. „Vergleichen“ zeigt den richtigen Graphen und eine Rückmeldung.

[[Animation fskizze]]

Probier auch f(x) = x³. **Wo liegt hier der Haken?**

[[Klick]]

Bei x = 0 ist die Tangente waagrecht: f′(0) = 0. Trotzdem steigt der Graph links und rechts von 0. Der Graph von f′(x) = 3x² berührt die x-Achse nur und bleibt sonst über ihr. Eine waagrechte Tangente bedeutet also nicht immer einen Hoch- oder Tiefpunkt. So ein Punkt heißt **Sattelpunkt** (auch Terrassenpunkt).

[[Grafik 1]]

**Kontrolle mit Technologie:** Zeichne den Graphen der Ableitung dazu.
• **GeoGebra:** Ableitung(f)
• **TI-Nspire:** f2(x) = d/dx(f1(x))
• **ClassPad II:** y2 = diff(y1(x),x)""",[g_x3])

A('Übung 1: Vom Graphen von f zum Graphen von f′',['m6-ga-ablesen','m6-ga-param','m6-ga-zuord-f','m6-ga-zuord-wurzel'])

g_hstrich={'x':'x in km','y':'h′ in m pro km','xmin':0,'xmax':6,'xstep':1,'ymin':-90,'ymax':90,'ystep':30,
  'kurven':[{'name':'h′','f':'-15*(x-1)*(x-5)','farbe':'#c0392b'}],
  'neben':True,'unter':'Graph der Steigung h′ einer zweiten Wanderung. Das Höhenprofil selbst zeigt die App nicht.'}
T('Vom Graphen von f′ zurück zu f',"""Für eine zweite Wanderung zeigt die App nur den Graphen der Steigung h′:

[[Grafik 1]]

**Wo ist der höchste Punkt der Wanderung? Und wie hoch liegt er?**

[[Klick]]

1. **Grad überlegen:** Der Graph von h′ ist eine Parabel (Grad 2), also hat h den Grad 3.
2. **Nullstellen von h′ suchen:** Bei km 1 wechselt h′ von − nach +, dort ist das Tal. Bei km 5 wechselt h′ von + nach −, dort ist der Gipfel.
3. **Steigen und Fallen:** Zwischen km 1 und km 5 ist h′ > 0, dort geht es bergauf. Davor und danach geht es bergab.
4. **Extreme Steigung:** Im Hochpunkt von h′ bei km 3 geht es am steilsten bergauf.

**Wie hoch** der Gipfel liegt, verrät h′ nicht: Die Steigung sagt nur, wie es weitergeht, nicht, wo man startet. Zieh den Regler für die Höhe am Start:

[[Animation fausfstrich]]

Bei jeder Starthöhe liegt der Gipfel 125 m über dem Start. Erst eine bekannte Höhe, zum Beispiel am Start, legt das Profil fest.

> **Vom Graphen von f′ zum Graphen von f**
> • Der Grad wird um 1 größer: Hat f′ den Grad n, dann hat f den Grad n + 1.
> • f′ > 0: f ist streng monoton steigend. f′ < 0: f ist streng monoton fallend.
> • Nullstelle von f′ mit Vorzeichenwechsel von + nach −: Hochpunkt (lokale Maximumstelle).
> • Nullstelle von f′ mit Vorzeichenwechsel von − nach +: Tiefpunkt (lokale Minimumstelle).
> • Nullstelle von f′ ohne Vorzeichenwechsel: waagrechte Tangente, aber kein Extremum (Sattelpunkt).
> • Hoch- oder Tiefpunkt von f′: extreme Steigung von f (Wendestelle).
> • Der Graph von f′ legt f nur bis auf eine Verschiebung nach oben oder unten fest.""",[g_hstrich])

A('Übung 2: Vom Graphen von f′ auf f schließen',['m6-ga-fstrich-2aus5','m6-ga-sattel','m6-ga-wer'])

T('Das Wichtigste auf einen Blick',"""| Graph von f | Graph von f′ |
| steigt | liegt über der x-Achse (f′ > 0) |
| fällt | liegt unter der x-Achse (f′ < 0) |
| Hochpunkt | Nullstelle mit Vorzeichenwechsel von + nach − |
| Tiefpunkt | Nullstelle mit Vorzeichenwechsel von − nach + |
| Sattelpunkt | Nullstelle ohne Vorzeichenwechsel (berührt die x-Achse) |
| extreme Steigung (Wendestelle) | Hoch- oder Tiefpunkt |
| Polynom vom Grad n | Polynom vom Grad n − 1 |
| nach oben oder unten verschoben | bleibt gleich |

**So gehst du vor:** zuerst den Grad überlegen, dann die waagrechten Tangenten (Nullstellen von f′), dann Steigen und Fallen (Vorzeichen von f′), dann die steilsten Stellen (Extremstellen von f′).

**Typische Fehler bei der Matura:**
• Den Hochpunkt von f′ für einen Hochpunkt von f halten
• Nullstellen von f für Nullstellen von f′ halten
• Werte von f′ als Funktionswerte von f lesen (f′(0) = −3 heißt nicht f(0) = −3)
• Den Vorzeichenwechsel nicht prüfen

**Wie geht es weiter?** In der Kurvendiskussion berechnest du Hoch-, Tief- und Wendepunkte mit f′ und f″.""")

A('Selbsttest',['m6-ga-st-zuord','m6-ga-st-freibad'])
graphisch_ableiten=schritte

# ================= Lernpfad 5: Kurvendiskussion (M6) =================
# Johannes 24.12.2026, 09:17: Lernpfad zur Kurvendiskussion (AN 3.3: Monotonie, lokale Extrema, Links- und Rechtskrümmung, Wendestellen),
# „schöne Bilder, Animationen, Aufgaben mit Zwischenergebnissen, wie gehabt“. Roter Faden: Grippewelle E(t) = −2t³ + 30t².
schritte=[]
g_grippe={'x':'t in Tagen','y':'E(t) Erkrankte','xmin':0,'xmax':15,'xstep':1,'ymin':0,'ymax':1100,'ystep':100,
  'kurven':[{'name':'E','f':'-2*x^3+30*x^2','von':0,'bis':15}],
  'neben':True,'unter':'Modell einer Grippewelle: E(t) ist die Zahl der Erkrankten t Tage nach dem Ausbruch.'}
T('Worum geht es?',"""[[Grafik 1]]

In einer Stadt bricht eine Grippewelle aus. Am Tag 6 schreibt die Zeitung: „Die Zahl der Erkrankten steigt zwar noch, aber die Welle ist schon gebrochen.“

**Widerspricht sich das?**

[[Klick]]

Nein. Die Zahl der Erkrankten steigt bis Tag 10, aber ab Tag 5 immer langsamer.

Solche Eigenschaften eines Graphen kannst du mit den Ableitungen berechnen: wo er steigt oder fällt, wo Hoch- und Tiefpunkte liegen und wo sich seine Krümmung ändert. Das heißt **Kurvendiskussion**.""",[g_grippe])

T('Steigt oder fällt? Die Monotonie',"""Das Modell der Grippewelle ist E(t) = −2t³ + 30t² mit 0 ≤ t ≤ 15 (t in Tagen).

**In welchem Zeitraum wächst die Zahl der Erkrankten, wann nimmt sie ab?**

[[Animation monotonie]]

Drück ▶ Abspielen: Ein Stück der Tangente läuft am Graphen entlang. Ist es grün, so ist die Steigung E′(t) positiv. Ist es rot, so ist sie negativ.

[[Klick]]

E ist **streng monoton steigend** in [0; 10] und **streng monoton fallend** in [10; 15]. Die Grenze 10 gehört zu beiden Intervallen.

An dieser Grenze liegt der Hochpunkt. Die Tangente ist dort waagrecht, also ist E′(10) = 0.

[[Klick]]

Davor ist E′ positiv, danach negativ: E′ fällt an dieser Stelle. Die Ableitung von E′, also die **zweite Ableitung** E″, ist dort negativ: E″(10) < 0.""")

T('Allgemein: Monotonie, Hoch- und Tiefpunkte',"""> **Monotonie:** Für alle x eines Intervalls gilt
> ~ f′⁠(x) > 0    ⇒ f ist dort streng monoton steigend
> ~ f′⁠(x) < 0    ⇒ f ist dort streng monoton fallend
> **Hoch- und Tiefpunkte:** Sie sind die Grenzen der Intervalle. Dort ist die Tangente waagrecht:
> ~ f′⁠(x) = 0
> Jede Lösung setzt man in f″(x) ein. **Smiley-Trick:** Bei f″ < 0 ist der Mund traurig, bei f″ > 0 lacht er.
> | [[=]] Hochpunkt | Tiefpunkt | Sattelpunkt |
> | [[Skizze mo-h]] | [[Skizze mo-t]] | [[Skizze mo-s]] |
> | f′⁠(x) = 0 | f′⁠(x) = 0 | f′⁠(x) = 0 |
> | f″⁠(x) < 0 [[Skizze smi-t]] | f″⁠(x) > 0 [[Skizze smi-l]] | f″⁠(x) = 0 |
> Bei f″(x) = 0 prüft man, ob f′ das Vorzeichen wechselt. Nur ohne Wechsel ist dort ein Sattelpunkt.
> Die y-Koordinate berechnet man mit f, nicht mit f′.""")

g_hoch={'x':'t in Tagen','y':'E(t) Erkrankte','xmin':0,'xmax':15,'xstep':1,'ymin':0,'ymax':1100,'ystep':100,
  'kurven':[{'name':'E','f':'-2*x^3+30*x^2','von':0,'bis':15},{'name':'Tangente','f':'1000','von':6.5,'bis':13.5,'farbe':'#8e44ad','strich':'7 5'}],
  'marken':[{'x':10,'y':1000,'t':'H(10 | 1000)','pos':'u'}],
  'neben':True,'unter':'Im Hochpunkt ist die Tangente waagrecht: E′(10) = 0.'}
T('Rechenbeispiel: der Höhepunkt der Grippewelle',"""**An welchem Tag sind die meisten Personen krank, und wie viele sind es?**

[[Klick]]

[[Grafik 1]]

Zuerst sucht man die Stellen mit E′(t) = 0:

~ E′(t) = −6t² + 60t
~~
~ −6t² + 60t = 0 | herausheben
~ 6t · (10 − t) = 0
~ t₁ = 0,  t₂ = 10

[[Klick]]

Welche Art von Punkt liegt dort? Das zeigt die zweite Ableitung E″(t) = −12t + 60:

~ E″(10) = −12 · 10 + 60
~ = −120 + 60 = −60 < 0

E″(10) ist negativ, also ist bei t = 10 ein **Hochpunkt**. Bei t = 0 beginnt das Modell, dort ist nur der Rand.

[[Klick]]

Die zweite Koordinate kommt aus E, nicht aus E′:

~ E(10) = −2 · 10³ + 30 · 10²
~ = −2000 + 3000 = 1000

Der Hochpunkt ist H(10 | 1000).

[[Klick]]

**Monotoniebereiche:**

| Bereich | [0; 10] | [10; 15] |
| E ist dort | [[+]] streng monoton steigend | [[+]] streng monoton fallend |
| E′ ist dort | [[+]] > 0 | [[+]] < 0 |

[[Klick]]

**Interpretation:** Bis zum Tag 10 steigt die Zahl der Erkrankten auf 1000, danach sinkt sie.""",[g_hoch])

A('Übung 1: Monotonie, Hoch- und Tiefpunkte',['m6-kd-extrem','m6-kd-monotonie','m6-kd-param-extrem'])

T('Linkskurve oder Rechtskurve? Die Krümmung',"""Stell dir vor, der Graph ist eine Straße, und du fährst sie von links nach rechts.

**Wohin musst du lenken?**

[[Animation kurvenfahrt]]

[[Klick]]

| | Rechts­kurve[[Skizze smi-t]] | Links­kurve[[Skizze smi-l]] |
| Lenkrad | [[+]] nach rechts | [[+]] nach links |
| Steigung f′ | [[+]] wird kleiner | [[+]] wird größer |
| f″ | [[+]] **f″⁠(x) < 0** | [[+]] **f″⁠(x) > 0** |

[[Klick]]

Die zweite Ableitung f″ sagt, wie sich die Steigung f′ ändert. Wird die Steigung kleiner, ist f″ negativ. Wird sie größer, ist f″ positiv.

Dazwischen steht das Lenkrad kurz gerade. Dort ist f″(x) = 0, und der Punkt heißt **Wendepunkt**.""")

T('Allgemein: Krümmung und Wendepunkte',"""> **Krümmung:** Für alle x eines Intervalls gilt
> ~ f″⁠(x) > 0    ⇒ f ist dort linksgekrümmt[[Skizze smi-l]]
> ~ f″⁠(x) < 0    ⇒ f ist dort rechtsgekrümmt[[Skizze smi-t]]
> **Wendepunkte:** Die Grenzen der Intervalle findet man mit
> ~ f″⁠(x) = 0
> Dort prüft man, ob f″ das Vorzeichen wechselt:
> | [[=]] Wendepunkt |
> | [[Skizze wp]] |
> Von rechts- zu linksgekrümmt geht es genauso. Ohne Wechsel ist dort kein Wendepunkt.
> Die y-Koordinate berechnet man mit f, die Steigung im Wendepunkt mit f′.

**Was verraten die Vorzeichen von f′ und f″ zusammen?**

| | f″ > 0 | f″ < 0 |
| f′ > 0 | [[+]] steigt immer schneller: **progressives Wachstum** [[Skizze kd-pp]] | [[+]] steigt immer langsamer: **degressives Wachstum** [[Skizze kd-pn]] |
| f′ < 0 | [[+]] fällt immer langsamer [[Skizze kd-np]] | [[+]] fällt immer schneller [[Skizze kd-nn]] |

[[Klick]]

**Zurück zur Zeitung vom Tag 6:**

~ E′(6) = 144 > 0
~ E″(6) = −12 · 6 + 60
~ = −72 + 60 = −12 < 0

Die Zahl der Erkrankten steigt noch (E′ > 0), aber immer langsamer (E″ < 0), also degressiv. Genau das heißt: „Die Welle ist gebrochen.“""")

g_wende={'x':'t in Tagen','y':'E(t) Erkrankte','xmin':0,'xmax':15,'xstep':1,'ymin':0,'ymax':1100,'ystep':100,
  'kurven':[{'name':'E','f':'-2*x^3+30*x^2','von':0,'bis':15},{'name':'Wendetangente','f':'150*x-250','von':2,'bis':8.3,'farbe':'#8e44ad','strich':'7 5'}],
  'marken':[{'x':5,'y':500,'t':'W(5 | 500)','pos':'r'}],
  'neben':True,'unter':'Im Wendepunkt W ist der Graph am steilsten. Violett: die Wendetangente mit der Steigung 150.'}
T('Rechenbeispiel: der Wendepunkt der Grippewelle',"""Bei der Grippewelle ist E(t) = −2t³ + 30t², E′(t) = −6t² + 60t und E″(t) = −12t + 60.

**An welchem Tag wächst die Zahl der Erkrankten am schnellsten, und wie schnell?**

[[Klick]]

[[Grafik 1]]

Gesucht ist der Wendepunkt. Dort ist E″(t) = 0:

~ −12t + 60 = 0 | + 12t
~ 60 = 12t | : 12
~ t = 5

[[Klick]]

Die y-Koordinate kommt aus E, die Steigung aus E′:

~ E(5) = −2 · 5³ + 30 · 5²
~ = −250 + 750 = 500
~~
~ E′(5) = −6 · 5² + 60 · 5
~ = −150 + 300 = 150

Der Wendepunkt ist W(5 | 500).

[[Klick]]

**Krümmungsbereiche:**

| Bereich | [0; 5] | [5; 15] |
| E ist dort | [[+]] links­gekrümmt[[Skizze smi-l]] | [[+]] rechts­gekrümmt[[Skizze smi-t]] |
| E″ ist dort | [[+]] > 0 | [[+]] < 0 |

[[Klick]]

**Interpretation:** Am Tag 5 wächst die Zahl der Erkrankten am schnellsten, momentan um 150 Personen pro Tag. Danach wächst sie langsamer: Die Welle ist gebrochen.

[[Animation kruemmung]]

Mit „E″ einblenden“ siehst du den Graphen von E″ in der Animation.

[[Klick]]

**Sonderfall Sattelpunkt**

[[Bild sattel]]

Bei f(x) = x³ ist f′(x) = 3x² und f″(x) = 6x. An der Stelle 0 gilt:

~ f′(0) = 3 · 0² = 0
~ f″(0) = 6 · 0 = 0

Die Tangente ist dort waagrecht, aber f steigt davor und danach. f ist also überall streng monoton steigend und hat keinen Hoch- oder Tiefpunkt.

Ein **Sattelpunkt** ist ein Wendepunkt mit waagrechter Tangente.""",[g_wende])

T('Der NEW-Trick',"""**Welche besonderen Stellen von f, f′ und f″ gehören zusammen?**

[[Klick]]

[[Bild newtrick3]]

Unter jeder Extremstelle von f liegt eine Nullstelle von f′, unter jeder Wendestelle von f eine Extremstelle von f′. Bei f′ und f″ geht es genauso weiter. Das merkt man sich mit einem Wort:

> **Der NEW-Trick**
> **N**ullstelle, **E**xtremstelle, **W**endestelle: Mit jedem Ableiten rückt das Wort **NEW** um einen Platz nach rechts.
> | f | **N** | **E** | **W** | | |
> | f′ | | **N** | **E** | **W** | |
> | f″ | | | **N** | **E** | **W** |
> Lies senkrecht und such das N:
> • Unter dem E von f steht ein N bei f′. Für die Extremstellen löst man also f′(x) = 0.
> • Unter dem W von f steht ein N bei f″. Für die Wendestellen löst man also f″(x) = 0.""")

A('Übung 2: Krümmung und Wendepunkte',['m6-kd-wende','m6-kd-kruemmung','m6-kd-param-wende'])

T('Mit Technologie',"""Mit CAS löst du dieselben Gleichungen, zum Beispiel für die Grippewelle:

| | GeoGebra (CAS) | TI-Nspire CAS | ClassPad II |
| Funktion | f(t) := -2t^3+30t^2 | f(t):=-2t^3+30t^2 | Define f(t)=-2t^3+30t^2 |
| Nullstellen | Löse(f(t)=0, t) | solve(f(t)=0,t) | solve(f(t)=0,t) |
| Extremstellen | Löse(f'(t)=0, t) | solve(d(f(t),t)=0,t) | solve(diff(f(t),t)=0,t) |
| Wendestellen | Löse(f''(t)=0, t) | solve(d(f(t),t,2)=0,t) | solve(diff(f(t),t,2)=0,t) |
| Koordinaten | f(10), f(5) | f(10), f(5) | f(10), f(5) |

Die Nullstellen 0 und 15 sind Anfang und Ende der Grippewelle. [[GeoGebra: Zum Kontrollieren zeigt GeoGebra die Punkte auch mit Extremum(f) und Wendepunkt(f).]] [[TI-Nspire: Zum Kontrollieren zeichnest du am TI-Nspire den Graphen und wählst Menü, Graph analysieren.]] [[ClassPad: Zum Kontrollieren zeichnest du am ClassPad den Graphen und wählst Analyse › Grafische Lösung.]]""")

T('Alles zusammen: die Kurvendiskussion',"""Mit den Reglern änderst du die Funktion f(x) = a · x³ + b · x² + c · x + d. Darunter siehst du f′ und f″.

[[Animation kurvendiskussion]]

**Passt der NEW-Trick auch bei anderen Funktionen?**

[[Klick]]

Ja. Drück „NEW einblenden“ und verändere die Regler: Die Buchstaben liegen immer genau untereinander.

Bei Grad 3 liegt der Wendepunkt genau in der Mitte zwischen Hoch- und Tiefpunkt.

**Kann eine Polynomfunktion 3. Grades auch keine Extremstellen haben?**

[[Klick]]

[[Bild ohneextrem]]

Ja, zum Beispiel f(x) = x³ + x. Die Ableitung f′(x) = 3x² + 1 ist immer positiv, also hat die Gleichung f′(x) = 0 keine Lösung. Der Graph von f′ liegt ganz über der x-Achse.

Eine Wendestelle gibt es bei Grad 3 immer, hier bei x = 0.

> **Kurvendiskussion in Schritten**
> 1. f′ und f″ bestimmen.
> 2. **N**ullstellen: f(x) = 0 lösen.
> 3. **E**xtremstellen: f′(x) = 0 lösen, jede Lösung in f″(x) einsetzen:
> | [[=]] Hochpunkt | Tiefpunkt |
> | [[Skizze sm-h]] | [[Skizze sm-t]] |
> | f′⁠(x) = 0 | f′⁠(x) = 0 |
> | f″⁠(x) < 0 | f″⁠(x) > 0 |
> 4. **W**endestellen: f″(x) = 0 lösen, eventuell den Vorzeichenwechsel von f″ prüfen (bei Grad 3 nicht nötig).
> 5. Die y-Koordinaten mit f berechnen.
> 6. Monotonie und Krümmung angeben, Graphen skizzieren.""")

g_kosten_tan={'x':'x in t','y':'K(x) in €','xmin':0,'xmax':50,'xstep':10,'ymin':0,'ymax':1200,'ystep':200,
  'kurven':[{'name':'K','f':'0.02*x^3-1.2*x^2+30*x+200','von':0,'bis':50,'at':150}],
  'sekante':{'modus':'tangente','b':5,'von':0,'bis':40,'schritt':0.5,'dx':10,'tk':[5,4],'var':'x','fn':'K','bn':'x','ex':'t','ey':'€','er':'€ pro t','was':'Grenzkosten',
    'weiter':'Bei {p} t Kies pro Tag kostet eine weitere Tonne ungefähr {m} € zusätzlich.'},
  'neben':True,'unter':'Blau: die Kosten K(x). Violett: die Tangente in P, ihre Steigung sind die Grenzkosten K′(x). Zieh P entlang der Kurve.'}
g_kosten={'x':'x in t','y':'K(x) in €','xmin':0,'xmax':50,'xstep':10,'ymin':0,'ymax':1200,'ystep':200,
  'kurven':[{'name':'degressiv','f':'0.02*x^3-1.2*x^2+30*x+200','von':0,'bis':20,'farbe':'#d35400','strich':''},{'name':'progressiv','f':'0.02*x^3-1.2*x^2+30*x+200','von':20,'bis':50,'farbe':'#1f6fb2','strich':''}],
  'marken':[{'x':20,'y':480,'t':'Kostenkehre (20 | 480)','pos':'u'},{'x':0,'y':200,'t':'Fixkosten 200 €','pos':'r'}],
  'neben':True,'unter':'Orange: degressiv (Rechtskurve). Blau: progressiv (Linkskurve).'}
T('Kosten: degressiv oder progressiv?',"""Ein Kieswerk hat bei x Tonnen Kies pro Tag die Kosten K(x) = 0,02x³ − 1,2x² + 30x + 200 (in €, 0 ≤ x ≤ 50). Die 200 € sind **Fixkosten**, sie fallen auch ohne Produktion an.

**Kostet jede weitere Tonne gleich viel?**

[[Grafik 1]]

Zieh P entlang der Kurve. Die Steigung der Tangente ist K′(x). Sie heißt **Grenzkosten** und gibt ungefähr an, wie viel eine weitere Tonne zusätzlich kostet.

[[Klick]]

| x in t | 0 | 10 | 20 | 30 | 40 |
| K′(x) in € pro t | [[+]] 30 | [[+]] 12 | [[+]] 6 | [[+]] 12 | [[+]] 30 |

Nein. Bis 20 t kostet jede weitere Tonne weniger, danach kostet sie mehr.

**Wie berechnet man die Stelle, an der sich das ändert?**

[[Klick]]

[[Grafik 2]]

Dort sind die Grenzkosten am kleinsten, es ist also die Wendestelle von K:

~ K′(x) = 0,06x² − 2,4x + 30
~ K″(x) = 0,12x − 2,4

Nullsetzen der zweiten Ableitung ergibt

~ 0,12x − 2,4 = 0 | + 2,4
~ 0,12x = 2,4 | : 0,12
~ x = 20

Bei 20 t sind die Kosten K(20) = 480 €. Eine weitere Tonne kostet dort nur etwa K′(20) = 6 €.""",[g_kosten_tan,g_kosten])

T('Allgemein: Der Kostenverlauf',"""> **Kostenverlauf**
> • **degressiv:** Die Kosten steigen immer langsamer. Die Grenzkosten K′ fallen, also ist K″(x) < 0.
> • **progressiv:** Die Kosten steigen immer schneller. Die Grenzkosten K′ steigen, also ist K″(x) > 0.
> • **linear:** Die Kosten steigen gleichmäßig. Die Grenzkosten K′ sind konstant, also ist K″(x) = 0.
> • **Kostenkehre:** der Übergang von degressiv zu progressiv, also die Wendestelle von K.""")

A('Übung 3: Kosten und Bewegung',['m6-kd-kosten-deuten','m6-kd-kosten-begriffe','m6-kd-bim'])

T('Das Wichtigste auf einen Blick',"""| Eigenschaft | Bedingung |
| streng monoton steigend | f′(x) > 0 |
| streng monoton fallend | f′(x) < 0 |
| linksgekrümmt[[Skizze smi-l]] | f″(x) > 0 |
| rechtsgekrümmt[[Skizze smi-t]] | f″(x) < 0 |
| Hochpunkt [[Skizze kd-h]] | f′ = 0 und f″ < 0 (oder f′ wechselt von + nach −) |
| Tiefpunkt [[Skizze kd-t]] | f′ = 0 und f″ > 0 (oder f′ wechselt von − nach +) |
| Wendepunkt [[Skizze kd-w]] | f″ = 0, und f″ wechselt das Vorzeichen |
| Sattelpunkt [[Skizze kd-s]] | Wendepunkt mit f′ = 0 |

**Rechenplan NEW:** Nullstellen mit f(x) = 0, Extremstellen mit f′(x) = 0, Wendestellen mit f″(x) = 0.

| Bei Kosten | Bedeutung |
| degressiv | K″(x) < 0, die Grenzkosten fallen |
| progressiv | K″(x) > 0, die Grenzkosten steigen |
| Kostenkehre | Wendepunkt von K, dort sind die Grenzkosten am kleinsten |
| Grenzkosten | K′(x) |
| Fixkosten | K(0) |
| variable Kosten | K(x) − K(0) |
| Stückkosten | [[K(x) | x]] |
| Gewinn | Erlös − Kosten |

**Typische Fehler bei der Matura:**
• Die y-Koordinate mit f′ statt mit f berechnen
• Extremstelle und Wendestelle verwechseln
• Jede Stelle mit f′(x) = 0 für einen Hoch- oder Tiefpunkt halten (Sattelpunkt!)
• Links- und Rechtskrümmung vertauschen

**Smiley-Trick:** f″ > 0 ist positiv, der Mund lacht[[Skizze smi-l]]: Linkskurve, das Lenkrad zeigt nach links. f″ < 0 ist negativ, der Mund ist traurig[[Skizze smi-t]]: Rechtskurve, das Lenkrad zeigt nach rechts. Im Wendepunkt (f″ = 0) steht das Lenkrad gerade. Auch der Hochpunkt passt dazu: Er liegt oben im traurigen Mund[[Skizze smi-t]], also f″ < 0.""")

A('Selbsttest',['m6-kd-st-2aus5','m6-kd-st-zuord','m6-kd-st-becken'])
kurvendiskussion=schritte

# ================= Lernpfad 6: Aufsuchen von Funktionen (M6) =================
# Johannes 24.12.2026, 10:08: Parameter a, b, c, d bestimmen, nicht nur Polynomfunktionen (k · √x, c/x, Exponentialfunktion),
# ganz leichter Einstieg mit direkter Proportionalität (8 kg kosten 10 €), Symmetrie ausnutzen (c + a · x²).
# 10:16: Technologiekomponente: Gleichungssysteme effizient mit GeoGebra und TI-Nspire lösen.
schritte=[]
g_apfel={'x':'x in kg','y':'P(x) in €','xmin':0,'xmax':10,'xstep':1,'ymin':0,'ymax':14,'ystep':2,
  'kurven':[{'name':'P','f':'1.25*x','von':0,'bis':10}],
  'marken':[{'x':8,'y':10,'t':'(8 | 10)','pos':'ol'}],
  'neben':True,'unter':'P(x) = 1,25 · x'}
T('Worum geht es?',"""Am Bauernmarkt kosten 8 kg Äpfel 10 €. Der Preis ist direkt proportional zur Masse.

**Wie lautet die Funktion P, die zu x kg Äpfeln den Preis in Euro angibt?**

[[Klick]]

[[Grafik 1]]

Direkt proportional heißt P(x) = k · x. Unbekannt ist nur der **Parameter** k. Aus „8 kg kosten 10 €“ folgt P(8) = 10:

~ P(8) = k · 8 = 10 | : 8
~ k = 1,25

Also ist P(x) = 1,25 · x. Ein Kilogramm kostet 1,25 €.

Das ist schon das ganze Prinzip des **Aufsuchens von Funktionen**: Der Funktionstyp ist bekannt, die Parameter sind gesucht. Jede Information wird zu einer Gleichung.""",[g_apfel])

T('Allgemein: So viele Gleichungen wie Parameter',"""Jeder Wert von k gibt einen anderen Graphen. Nur einer davon geht durch den Punkt.

[[Animation parameterwahl]]

Stelle mit dem Regler k so ein, dass der Graph durch den Punkt (8 | 10) geht. Probiere dann die anderen Funktionstypen. Der Punkt wird grün, wenn die Gleichung unter dem Graphen stimmt.

[[Klick]]

Man muss aber nicht probieren: Man kann die Gleichung lösen.

> **Funktionen aufsuchen**
> 1. Den Funktionstyp mit Parametern aufschreiben.
> 2. Jede Information als Gleichung schreiben: Liegt P(x | y) auf dem Graphen, so ist f(x) = y.
> 3. Man braucht so viele Gleichungen wie Parameter.
> 4. Die Gleichungen lösen, die Funktion angeben und die Probe machen.""")

g_pendel={'x':'l in m','y':'T(l) in s','xmin':0,'xmax':3,'xstep':0.5,'ymin':0,'ymax':4,'ystep':1,
  'kurven':[{'name':'T','f':'2*sqrt(x)','von':0,'bis':3}],
  'marken':[{'x':2.25,'y':3,'t':'(2,25 | 3)','pos':'ol'},{'x':0.25,'y':1,'t':'(0,25 | 1)','pos':'r'}],
  'neben':True,'unter':'Dauer einer Schwingung in Abhängigkeit von der Länge des Pendels.'}
g_fahrt={'x':'v in km/h','y':'t(v) in h','xmin':0,'xmax':150,'xstep':30,'ymin':0,'ymax':6,'ystep':1,
  'kurven':[{'name':'t','f':'180/x','von':25,'bis':150}],
  'marken':[{'x':90,'y':2,'t':'(90 | 2)','pos':'o'},{'x':120,'y':1.5,'t':'(120 | 1,5)','pos':'o'}],
  'neben':True,'unter':'Doppelt so schnell heißt halb so lang.'}
T('Ein Parameter: Wurzelfunktion',"""Durch Experimente wurde entdeckt: Die Schwingungsdauer T eines Pendels ist direkt proportional zur Wurzel aus seiner Länge l (l in m, T in s). Das Funktionsmodell ist also:

~ T(l) = k · √l

Ein 2,25 m langes Pendel braucht für eine Schwingung 3 s. **Wie lang ist ein Pendel, das 1 s braucht?**

[[Klick]]

[[Grafik 1]]

Zuerst k aus T(2,25) = 3:

~ T(2,25) = k · √2,25 = 3
~ k · 1,5 = 3 | : 1,5
~ k = 2

Dann T(l) = 1 setzen:

~ 2 · √l = 1 | : 2
~ √l = 0,5 | quadrieren
~ l = 0,25

Das Pendel muss 25 cm lang sein.

[[Klick]]

**Dasselbe Modell in der Physik:** T = 2π · √([[l | g]]), also k = [[2π | √g]] ≈ 2 (mit g = 9,81 m/s²).""",[g_pendel])

A('Übung 1: Ein Parameter',['m6-fa-sicht','m6-fa-pumpen','m6-fa-param-k'])

g_taxi={'x':'x in km','y':'P(x) in €','xmin':0,'xmax':12,'xstep':1,'ymin':0,'ymax':25,'ystep':5,
  'kurven':[{'name':'P','f':'1.5*x+5','von':0,'bis':12}],
  'marken':[{'x':4,'y':11,'t':'(4 | 11)','pos':'ol'},{'x':10,'y':20,'t':'(10 | 20)','pos':'ol'},{'x':0,'y':5,'t':'Grundgebühr 5 €','pos':'r'}],
  'neben':True,'unter':'P(x) = 1,5 · x + 5'}
g_bakt={'x':'t in h','y':'N(t)','xmin':0,'xmax':4,'xstep':1,'ymin':0,'ymax':3000,'ystep':500,
  'kurven':[{'name':'N','f':'300*2^x','von':0,'bis':4}],
  'marken':[{'x':1,'y':600,'t':'(1 | 600)','pos':'ol'},{'x':3,'y':2400,'t':'(3 | 2400)','pos':'ol'},{'x':0,'y':300,'t':'Anfang: 300','pos':'r'}],
  'neben':True,'unter':'N(t) = 300 · 2ᵗ'}
T('Zwei Parameter: lineare Funktion',"""Eine Taxifahrt kostet eine Grundgebühr und einen festen Betrag pro km. 4 km kosten 11 €, 10 km kosten 20 €.

**Wie hoch sind die Grundgebühr und der Preis pro km?**

[[Klick]]

[[Grafik 1]]

Der Ansatz ist P(x) = k · x + d. Zwei Parameter brauchen zwei Gleichungen. 4 km kosten 11 €, also ist P(4) = 11. Ebenso ist P(10) = 20:

~ I: P(4) = k · 4 + d = 11
~ II: P(10) = k · 10 + d = 20

Zieht man I von II ab, fällt d weg:

~ II − I: 6k = 9 | : 6
~ k = 1,5

In I eingesetzt ergibt sich:

~ 4 · 1,5 + d = 11
~ 6 + d = 11 | − 6
~ d = 5

Die Grundgebühr ist 5 €, jeder Kilometer kostet 1,50 €.""",[g_taxi])

T('Zwei Parameter: Exponentialfunktion',"""Eine Bakterienkultur wächst exponentiell: N(t) = c · aᵗ (t in Stunden). Nach 1 Stunde sind es 600 Bakterien, nach 3 Stunden 2400.

**Wie viele waren es am Anfang, und wie groß ist der Wachstumsfaktor pro Stunde?**

[[Klick]]

[[Grafik 1]]

Nach 1 Stunde sind es 600, also ist N(1) = 600. Ebenso ist N(3) = 2400:

~ I: N(1) = c · a¹ = 600
~ II: N(3) = c · a³ = 2400

Dividiert man II durch I, fällt c weg:

~ II : I: a² = 4 | √
~ a = 2

In I eingesetzt ergibt sich:

~ c · 2 = 600 | : 2
~ c = 300

Am Anfang waren es 300 Bakterien, ihre Zahl verdoppelt sich jede Stunde.

> **Zwei Parameter: zwei Gleichungen**
> | Funktion | Gleichungen I und II |
> | k · x + d | subtrahieren, d fällt weg |
> | c · aˣ | dividieren, c fällt weg |""",[g_bakt])

g_tunnel={'x':'x in m','y':'f(x) in m','xmin':-5,'xmax':5,'xstep':1,'ymin':0,'ymax':4,'ystep':1,
  'kurven':[{'name':'f','f':'-0.2*x^2+3.2','von':-4,'bis':4},{'name':'','p':[[3,0],[3,1.4]],'farbe':'#8e24aa'}],
  'marken':[{'x':0,'y':3.2,'t':'S(0 | 3,2)','pos':'o'},{'x':4,'y':0,'t':'','pos':'or'},{'x':-4,'y':0,'t':'','pos':'ol'},{'x':3,'y':1.4,'t':'(3 | 1,4)','pos':'r'}],
  'neben':True,'unter':'f(x) = −0,2 · x² + 3,2'}
# Johannes 30.12., 10:15: Tor und Lkw kommen ähnlich in einem Schulbuch vor, darum ein eigener Zusammenhang mit eigener Frage.
T('Symmetrie ausnutzen',"""Ein Gewächshaus aus Folie (Folientunnel) hat im Querschnitt die Form einer Parabel: am Boden 8 m breit, in der Mitte 3,2 m hoch.

[[Bild folientunnel]]

**Kann man 1 m neben dem Rand noch aufrecht stehen?**

[[Klick]]

Man legt die y-Achse in die Symmetrieachse des Tunnels. Dann kommen nur gerade Hochzahlen vor, und statt drei Parametern bleiben zwei:

~ f(x) = a · x² + c

Der Scheitel S(0 | 3,2) liefert sofort c = 3,2.

[[Klick]]

[[Grafik 1]]

Der rechte Rand (4 | 0) liefert a:

~ f(4) = a · 4² + 3,2 = 0
~ 16a + 3,2 = 0 | − 3,2
~ 16a = −3,2 | : 16
~ a = −0,2

1 m neben dem Rand ist x = 3:

~ f(3) = −0,2 · 3² + 3,2
~ f(3) = −1,8 + 3,2
~ f(3) = 1,4

Dort ist der Tunnel nur 1,4 m hoch. Erwachsene können dort nicht aufrecht stehen.

> **Symmetrie ausnutzen**
> | [[=]] symmetrisch zur y-Achse | symmetrisch zum Ursprung |
> | [[Skizze sy-g]] | [[Skizze sy-u]] |
> | nur gerade Hochzahlen | nur ungerade Hochzahlen |
> | a · x⁴ + b · x² + c | a · x³ + c · x |""",[g_tunnel])

A('Übung 2: Zwei Parameter und Symmetrie',['m6-fa-algen','m6-fa-bruecke'])

T('Bedingungen mit der Ableitung',"""Eine Skaterampe soll 4 m lang und 2 m hoch werden. Unten soll sie ohne Knick aus dem Boden kommen und oben ohne Knick in die Plattform übergehen. Das Profil soll mit einer **Polynomfunktion 3. Grades** modelliert werden:

~ f(x) = a · x³ + b · x² + c · x + d

[[Bild skaterampe]]

Vier Parameter brauchen vier Gleichungen. **Welche stecken in der Beschreibung?**

[[Klick]]

Man legt den Start in den Ursprung. „Ohne Knick“ heißt: Die Tangente ist dort waagrecht, die Ableitung ist 0.

| Information | [[+]] Gleichung |
| Start am Boden | f(0) = 0 |
| unten waagrecht | f′(0) = 0 |
| oben 2 m hoch | f(4) = 2 |
| oben waagrecht | f′(4) = 0 |

[[Klick]]

Aus f(0) = 0 folgt d = 0. Aus f′(x) = 3a · x² + 2b · x + c und f′(0) = 0 folgt c = 0. Es bleiben nur zwei Gleichungen für a und b:

~ I: f(4) = a · 4³ + b · 4² = 2
~ II: f′(4) = 3a · 4² + 2b · 4 = 0""")

# Johannes 30.12., 10:30: „Nicht durchrechnen -> Mit Technologie lösen in M6!“ 10:37: „hybride Version“ (c = 0, d = 0 nutzen, nur I und II eintippen), der direkte CAS-Weg als Bemerkung.
T('Gleichungssystem mit Technologie lösen',"""Die Gleichungen I und II der Skaterampe tippt man ein, das Lösen übernimmt die Technologie:

• **GeoGebra (CAS):** Löse({a*4^3+b*4^2=2, 3*a*4^2+2*b*4=0}, {a, b})
• **TI-Nspire CAS:** solve({a*4^3+b*4^2=2, 3*a*4^2+2*b*4=0},{a,b})
• **ClassPad II:** solve({a*4^3+b*4^2=2, 3*a*4^2+2*b*4=0},{a,b})

[[TI-Nspire: Am TI-Nspire vorher alte Werte löschen (Menü Aktionen, „Lösche a–z“).]] [[ClassPad: Am ClassPad vorher alte Werte löschen (Menü Edit, alle Variablen löschen).]]

[[Klick]]

Beide liefern a = −[[1 | 16]] und b = [[3 | 8]]. Das Profil der Rampe ist also:

~ f(x) = −[[1 | 16]] · x³ + [[3 | 8]] · x²

[[Klick]]

**Bemerkung:** Man kann auch alle vier Bedingungen direkt eintippen, ohne vorher zu vereinfachen. Zuerst definiert man f(x):=a*x^3+b*x^2+c*x+d[[TI-Nspire: , am TI-Nspire auch f1(x):=d(f(x),x) für f′]][[ClassPad: , am ClassPad mit Define f(x)=a*x^3+b*x^2+c*x+d und Define g(x)=diff(f(x),x) für f′]]. Dann löst man:
• **GeoGebra (CAS):** Löse({f(0)=0, f'(0)=0, f(4)=2, f'(4)=0}, {a, b, c, d})
• **TI-Nspire CAS:** solve({f(0)=0, f1(0)=0, f(4)=2, f1(4)=0},{a,b,c,d})
• **ClassPad II:** solve({f(0)=0, g(0)=0, f(4)=2, g(4)=0},{a,b,c,d})""")

T('Allgemein: Eigenschaften als Gleichungen',"""> **Eigenschaften in Gleichungen übersetzen**
> | Eigenschaft des Graphen | Gleichung |
> | Punkt P(x | y) | f(x) = y |
> | Steigung k an der Stelle x | f′(x) = k |
> | Nullstelle x | f(x) = 0 |
> | Extremstelle x (waagrechte Tangente) | f′(x) = 0 |
> | Wendestelle x | f″(x) = 0 |

Nullstelle, Extremstelle, Wendestelle: Das ist der **NEW-Trick** aus dem [[Lernpfad: Kurvendiskussion]].

Ein Hochpunkt, Tiefpunkt oder Wendepunkt liefert immer **zwei** Gleichungen: eine für den Punkt und eine für die Ableitung.

**Beispiel:** Welche Polynomfunktion 3. Grades hat den Hochpunkt H(−1 | 4) und den Tiefpunkt T(1 | 0)?

[[Klick]]

| Punkt | [[+]] liegt auf dem Graphen | [[+]] waagrechte Tangente |
| H(−1 | 4) | f(−1) = 4 | f′(−1) = 0 |
| T(1 | 0) | f(1) = 0 | f′(1) = 0 |

[[Klick]]

Mit Technologie erhält man f(x) = x³ − 3x + 2.

[[Klick]]

**Wie viele Graphen passen noch, wenn man die Bedingungen der Skaterampe nacheinander einschaltet?**

[[Klick]]

[[Animation bedingungen]]

Mit jeder Bedingung bleibt ein Parameter weniger frei. Erst mit vier Bedingungen gibt es genau eine Funktion.""")

A('Übung 3: Bedingungen und Technologie',['m6-fa-symm3','m6-fa-tech'])

T('Das Wichtigste auf einen Blick',"""| Funktion | so findest du die Parameter |
| k · x, k · √x, [[c | x]] | einen Punkt einsetzen |
| k · x + d (linear) | zwei Punkte, Gleichungen subtrahieren |
| c · aˣ (exponentiell) | zwei Punkte, Gleichungen dividieren |
| a · x² + c (symmetrisch) | Scheitel und ein weiterer Punkt |
| a · x³ + b · x² + c · x + d | vier Gleichungen, auch mit f′ und f″, mit Technologie lösen |

| Information | Gleichung |
| Punkt P(2 | 5) liegt auf dem Graphen | f(2) = 5 |
| schneidet die y-Achse bei 3 | f(0) = 3 |
| Nullstelle bei 4 | f(4) = 0 |
| Extremstelle (waagrechte Tangente) bei 1 | f′(1) = 0 |
| Steigung 3 an der Stelle 5 | f′(5) = 3 |
| Wendestelle bei 2 | f″(2) = 0 |

**Typische Fehler:**
• Beim Hochpunkt nur f′(1) = 0 aufschreiben und f(1) = 4 vergessen
• x und y vertauschen (f(5) = 2 statt f(2) = 5)
• Weniger Gleichungen als Parameter
• Bei Exponentialfunktionen subtrahieren statt dividieren
• Am Rechner „ax“ ohne Mal-Zeichen""")

A('Selbsttest',['m6-fa-st-param','m6-fa-st-wende','m6-fa-st-temperatur'])
funktionen_aufsuchen=schritte

# ================= Lernpfad: Zufallsvariable und Wahrscheinlichkeitsfunktion (M6, WS 3.1, WS 2.2) =================
# Johannes 24.12.2026, 11:38: diskrete Wahrscheinlichkeitsrechnung, zuerst Zufallsvariable, dann Erwartungswert und Varianz.
# 11:38 kurze Pseudo-Simulationen, 11:42 auch eine Verteilung, die keine Gleichverteilung ist, 11:43 Würfeln als Einstieg,
# Gesetz der großen Zahlen intuitiv, nebenbei kurz Wahrscheinlichkeit und relative Häufigkeit verbinden.
# 12:16 Ideen aus seinem Skriptum „Diskrete Verteilungen“ (Wertemenge, roter und blauer Würfel, Gegenereignis, Kirtag-Spiel,
# Skalarprodukt/dotP). 12:20: Pfad kompakt halten (Übersicht für Studierende, effizienter Vortrag).
# Fassung 2 (25.12., 16:19): „zuerst mit einem Würfel oder einem Glücksrad anfangen und daran die Begriffe klären - immer auch
# mit Tabelle und zum Schluss Summencheck … Erst dann das Beispiel mit den zwei Würfeln … Dann mehrere Ausgänge (summen) üben
# und erst im letzten Schritt das Gegenereignis“. Grundregel: nicht zu viele Begriffe auf einmal. 16:22: Verteilungen als Tabelle.
schritte=[]
T('Worum geht es?',"""Du würfelst 60-mal mit einem fairen Würfel. **Kommt dann jede Augenzahl genau 10-mal?**

[[Klick]]

Fast sicher nicht (die Wahrscheinlichkeit dafür ist kleiner als 0,01 %), denn der Zufall schwankt. In diesem Lernpfad beschreibst du Zufallsversuche mit **Zufallsvariablen** und ihren **Wahrscheinlichkeitsfunktionen**: zuerst mit einem Würfel und einem Glücksrad, dann mit zwei Würfeln.""")

T('Würfeln im Zeitraffer',"""**Was erwartest du: Wie viele Sechser kommen bei 1000 Würfen ungefähr?** Würfle 10-mal, dann 100-mal, dann 1000-mal.

[[Animation wuerfeln]]

[[Klick]]

Nach 10 Würfen springen die Säulen und die Kurve noch wild. Nach 1000 Würfen liegen alle Säulen nahe bei [[1 | 6]] ≈ 0,167, es kommen also etwa 167 Sechser. Das kennst du schon aus dem M5-[[Lernpfad: Grundbegriffe der Wahrscheinlichkeit]].

**Denkfalle:** Kam lange keine Sechs, ist sie trotzdem nicht „fällig“. Der Würfel hat kein Gedächtnis.

> **Gesetz der großen Zahlen**
> Die relative Häufigkeit
> ~ h = [[Anzahl der Treffer | Anzahl n der Versuche]]
> pendelt sich bei sehr vielen Versuchen bei der Wahrscheinlichkeit P ein. Bei n Versuchen erwartet man ungefähr n · P Treffer.

""")

A('Übung 1: Häufigkeit und Wahrscheinlichkeit',['m6-zv-gdgz'])

T('Ein Würfel: die Zufallsvariable',"""Du würfelst einmal mit einem fairen Würfel. Die Augenzahl nennen wir kurz **X**. **Welche Werte kann X annehmen? Und wie wahrscheinlich ist jeder Wert?**

[[Klick]]

X kann 1, 2, 3, 4, 5 oder 6 sein. Diese Werte bilden die **Wertemenge** W = {1, 2, 3, 4, 5, 6}. Jeder Wert hat die Wahrscheinlichkeit [[1 | 6]]. Übersichtlich in einer Tabelle:

| k | 1 | 2 | 3 | 4 | 5 | 6 | Σ |
| P(X = k) | [[+]] [[1 | 6]] | [[++]] [[1 | 6]] | [[++]] [[1 | 6]] | [[++]] [[1 | 6]] | [[++]] [[1 | 6]] | [[++]] [[1 | 6]] | [[+]] 1 |

[[Klick]]

P(X = 3) liest man „die Wahrscheinlichkeit, dass X den Wert 3 annimmt“, also dass eine Drei fällt. In der Spalte Σ (großes griechisches Sigma) steht die Summe.

**Summencheck:** Irgendeine Augenzahl fällt sicher. Darum ergeben alle Wahrscheinlichkeiten zusammen 1:

~ [[1 | 6]] + [[1 | 6]] + … + [[1 | 6]] = 6 · [[1 | 6]] = 1

> **Zufallsvariable und Wahrscheinlichkeitsfunktion**
> Eine Zufallsvariable X ordnet jedem Ergebnis eines Zufallsversuchs eine Zahl zu.
> Die Wertemenge W = {x₁, x₂, …, xₙ} enthält alle Werte, die X annehmen kann.
> Das Verhalten von X beschreibt die **Wahrscheinlichkeitsfunktion**: Sie ordnet jedem Wert seine Wahrscheinlichkeit zu.
> Man stellt sie als Tabelle oder als Stabdiagramm dar:
> ~~
> | k | x₁ | x₂ | … | xₙ | Σ |
> | P(X = k) | p₁ | p₂ | … | pₙ | 1 |
> **Summencheck:**
> ~ p₁ + p₂ + … + pₙ = 1
> ~~
> [[Skizze st-allg]]""")

T('Das Glücksrad: ungleiche Wahrscheinlichkeiten',"""Beim Glücksrad am Schulfest ist X die Auszahlung in Euro. Hier sind die Werte nicht gleich wahrscheinlich.

[[Bild gluecksrad]]

**Welche Werte kann X annehmen, und wie wahrscheinlich ist jeder?**

[[Klick]]

Die Wertemenge ist W = {0, 3, 6}. Die Wahrscheinlichkeit eines Feldes ist sein Anteil am Kreis:

~ P(X = 0) = [[180° | 360°]] = [[1 | 2]]
~ P(X = 3) = [[120° | 360°]] = [[1 | 3]]
~ P(X = 6) = [[60° | 360°]] = [[1 | 6]]

Wieder in einer Tabelle:

| k | 0 | 3 | 6 | Σ |
| P(X = k) | [[+]] [[1 | 2]] | [[++]] [[1 | 3]] | [[++]] [[1 | 6]] | [[+]] 1 |

[[Klick]]

**Summencheck:** Der Zeiger bleibt sicher auf einem Feld stehen.

~ [[1 | 2]] + [[1 | 3]] + [[1 | 6]] = [[3 | 6]] + [[2 | 6]] + [[1 | 6]] = 1

Beim Würfel sind alle Werte gleich wahrscheinlich. Das nennt man **Gleichverteilung**.""")

A('Übung 2: Wertemenge und Wahrscheinlichkeitsfunktion',['m6-zv-wertemenge','m6-zv-rad','m6-v-fehlend'])

T('Zwei Würfel: 36 Paare',"""Jetzt wirfst du zwei Würfel und addierst die Augen. X ist die Augensumme. **Welche Werte kann X annehmen? Sind alle gleich wahrscheinlich?**

[[Klick]]

Die Wertemenge ist W = {2, 3, …, 12}. Gleich wahrscheinlich sind diese 11 Werte aber nicht. Gleich wahrscheinlich sind die **Paare**: Damit man sie unterscheiden kann, denken wir uns einen roten und einen blauen Würfel. „Rot 1, blau 2“ ist ein anderes Paar als „rot 2, blau 1“. Das ergibt 6 · 6 = 36 Paare, jedes mit der Wahrscheinlichkeit [[1 | 36]].

[[Bild augenpaare-n]]

Die Summe 7 entsteht aus 6 Paaren, die Summe 2 nur aus einem (rot 1, blau 1):

~ P(X = 7) = [[6 | 36]] = [[1 | 6]]
~ P(X = 2) = [[1 | 36]]

**Denkfalle:** Mit [[1 | 11]] für jede Augensumme zu rechnen, ist falsch.""")

g_summe={'x':'k','y':'P(X = k)','xmin':1,'xmax':13,'xstep':1,'ymin':0,'ymax':7/36,'yticks':[i/36 for i in range(8)],'ylab':['0','1/36','','','','','6/36',''],
  'kurven':[{'stab':True,'p':[[2,1/36],[3,2/36],[4,3/36],[5,4/36],[6,5/36],[7,6/36],[8,5/36],[9,4/36],[10,3/36],[11,2/36],[12,1/36]]}],
  'neben':True,'unter':'Stabdiagramm der Augensumme X zweier Würfel'}
T('Die Augensumme zweier Würfel',"""**Wie viele Paare gehören zur Augensumme 4, wie viele zur Augensumme 10?**

[[Klick]]

Je 3 Paare: Die Augensumme 4 entsteht aus (1, 3), (2, 2) und (3, 1), die Augensumme 10 aus (4, 6), (5, 5) und (6, 4). So zählt man für jede Augensumme die Paare ab und dividiert durch 36:

| k | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | Σ |
| Anzahl der Paare | [[+]] 1 | [[++]] 2 | [[++]] 3 | [[++]] 4 | [[++]] 5 | [[++]] 6 | [[++]] 5 | [[++]] 4 | [[++]] 3 | [[++]] 2 | [[++]] 1 | [[++]] 36 |
| P(X = k) | [[+]] [[1 | 36]] | [[++]] [[2 | 36]] | [[++]] [[3 | 36]] | [[++]] [[4 | 36]] | [[++]] [[5 | 36]] | [[++]] [[6 | 36]] | [[++]] [[5 | 36]] | [[++]] [[4 | 36]] | [[++]] [[3 | 36]] | [[++]] [[2 | 36]] | [[++]] [[1 | 36]] | [[++]] 1 |

[[Klick]]

[[Grafik 1]]

**Summencheck:** Es sind zusammen 36 Paare, und [[36 | 36]] = 1.

Im Stabdiagramm bilden die Stäbe ein Dach mit der Spitze bei 7. Kleine und große Augensummen sind selten.

**Probier es aus:** Würfle 1000-mal mit zwei Würfeln. Bilden die Säulen der relativen Häufigkeiten auch das Dach?

[[Animation augensumme]]""",[g_summe])

T('Mehrere Werte und Gegenereignis',"""**Wie wahrscheinlich ist eine Augensumme von höchstens 4? Und eine von 5 bis 7?**

[[Klick]]

Man addiert die Wahrscheinlichkeiten aller Werte, die zum Ereignis gehören:

[[Spalten]]

„Höchstens 4“ heißt 2, 3 oder 4:

~ P(X ≤ 4) = P(X = 2) + P(X = 3) + P(X = 4)
~  = [[1 | 36]] + [[2 | 36]] + [[3 | 36]]
~  = [[6 | 36]] = [[1 | 6]]

[[Spalte]]

„Von 5 bis 7“ heißt 5, 6 oder 7:

~ P(5 ≤ X ≤ 7) = [[4 | 36]] + [[5 | 36]] + [[6 | 36]]
~  = [[15 | 36]] = [[5 | 12]]

[[/Spalten]]

[[Klick]]

**Und wie wahrscheinlich ist eine Augensumme von mindestens 5?**

[[Klick]]

[[Bild zv-gegen5]]

Addieren geht, das sind aber 8 Summanden:

~ P(X ≥ 5) = P(X = 5) + … + P(X = 12)

Kürzer: „Nicht mindestens 5“ heißt „höchstens 4“. Beide Wahrscheinlichkeiten zusammen ergeben 1:

~ P(X ≥ 5) = 1 − P(X ≤ 4)
~  = 1 − [[6 | 36]]
~  = [[30 | 36]] = [[5 | 6]]

[[Klick]]

**Wie heißt das Gegenereignis in Worten?** Du wirfst 5-mal auf einen Korb:

[[Spalten]]

| Ereignis | Gegenereignis |
| mindestens 3 Treffer | [[+]] höchstens 2 Treffer |
| höchstens 3 Treffer | [[+]] mindestens 4 Treffer |
| kein Treffer | [[+]] mindestens ein Treffer |
| mindestens ein Fehlwurf | [[+]] lauter Treffer |
| lauter Treffer | [[+]] mindestens ein Fehlwurf |

[[Spalte]]

**Denkfalle:** Das Gegenereignis von „kein Treffer“ ist nicht „lauter Treffer“: Es gibt ja auch 1 bis 4 Treffer.

[[/Spalten]]

> **Mehrere Werte und Gegenereignis**
> Gehören zu einem Ereignis mehrere Werte, addiert man ihre Wahrscheinlichkeiten. Das **Gegenereignis** enthält alle Werte, die nicht zum Ereignis gehören:
> | in Worten | kurz | blau: gehört dazu | Gegen­ereignis |
> | höchstens a | X ≤ a | [[Skizze zv-le]] | X > a |
> | weniger als a | X < a | [[Skizze zv-lt]] | X ≥ a |
> | mindestens a | X ≥ a | [[Skizze zv-ge]] | X < a |
> | mehr als a | X > a | [[Skizze zv-gt]] | X ≤ a |
> | von a bis b | a ≤ X ≤ b | [[Skizze zv-von]] | X < a oder X > b |
> ~ P(Ereignis) = 1 − P(Gegenereignis)
> Das Gegenteil von „kein“ ist „mindestens ein“, nicht „alle“.""")

A('Übung 3: Mehrere Werte und Gegenereignis',['m6-zv-summe','m6-zv-gegen-worte','m6-zv-gegen','m6-zv-param'])

T('Das Wichtigste auf einen Blick',"""| Begriff | Bedeutung |
| relative Häufigkeit h | [[Anzahl der Treffer | Anzahl der Versuche]] |
| Gesetz der großen Zahlen | Bei sehr vielen Versuchen pendelt sich h bei P ein, darum P ≈ h. |
| Zufallsvariable X | ordnet jedem Ergebnis eine Zahl zu |
| Wertemenge W | alle Werte, die X annehmen kann |
| Wahrscheinlich­keits­funktion | ordnet jedem Wert k die Wahrscheinlich­keit P(X = k) zu (Tabelle oder Stabdiagramm) |
| Summencheck | Alle Wahrscheinlichkeiten zusammen ergeben 1. |
| Gleichverteilung | Alle Werte sind gleich wahrscheinlich, wie beim Würfel. |
| mehrere Werte | Wahrscheinlichkeiten addieren |
| Gegenereignis | P(Ereignis) = 1 − P(Gegenereignis) |

**Typische Fehler:**
• An ein „fälliges“ Ergebnis glauben
• Die Augensummen für gleich wahrscheinlich halten ([[1 | 11]])
• Bei „höchstens 4“ die 4 vergessen
• Beim Gegenereignis die Grenze falsch setzen (das Gegenteil von X ≥ 5 ist X ≤ 4)""")

A('Selbsttest',['m6-zv-st-2aus5','m6-zv-st-zuord','m6-zv-st-tetraeder'])
zufallsvariable=schritte

# ================= Lernpfad: Erwartungswert, Varianz und Standardabweichung (M6, WS 3.1) =================
schritte=[]
T('Worum geht es?',"""Am Schulfest kostet eine Drehung 2,50 €. Dein Freund meint: „Auf der halben Scheibe gibt es Geld, und 6 € sind mehr als das Doppelte vom Einsatz.“

[[Bild gluecksrad]]

**Lohnt sich das Spiel auf lange Sicht?**

[[Klick]]

Nein: Wer oft spielt, verliert durchschnittlich etwa 0,50 € pro Drehung. Hier lernst du, wie man das berechnet und wie stark die Ergebnisse schwanken. Die Wahrscheinlichkeitsfunktion der Auszahlung X kennst du schon:

| k | 0 | 3 | 6 | Σ |
| P(X = k) | [[1 | 2]] | [[1 | 3]] | [[1 | 6]] | 1 |""")

T('Der Erwartungswert',"""**Wie viel Geld bekommt man bei 600 Drehungen ungefähr zurück?**

[[Klick]]

Jeder Wert kommt ungefähr 600 · P(X = k)-mal. Das ist die **erwartete Anzahl**:

| k | 0 | 3 | 6 | Σ |
| erwartete Anzahl | [[+]] 300 | [[+]] 200 | [[+]] 100 | 600 |
| in einer Simulation | [[+]] 289 | [[+]] 207 | [[+]] 104 | 600 |

**Achtung:** Die tatsächlichen Anzahlen schwanken zufällig. Genau 300, 200 und 100 sind es fast nie.

Die erwartete gesamte Auszahlung, geteilt durch die 600 Drehungen, heißt **Erwartungswert E(X)**:

~ E(X) = [[0 · 300 + 3 · 200 + 6 · 100 | 600]]
~  = [[1200 | 600]] = 2

**Geht das auch ohne die 600?**

[[Klick]]

Ja. Dividiert man jeden Summanden einzeln durch 600, so bleiben nach dem Kürzen genau die Wahrscheinlichkeiten übrig:

~ E(X) = 0 · [[300 | 600]] + 3 · [[200 | 600]] + 6 · [[100 | 600]]
~  = 0 · [[1 | 2]] + 3 · [[1 | 3]] + 6 · [[1 | 6]] = 2

Man multipliziert also jeden Wert mit seiner Wahrscheinlichkeit und addiert.

> **Erwartungswert**
> ~ E(X) = x₁ · P(X = x₁) + x₂ · P(X = x₂) + … + xₙ · P(X = xₙ)
> Dabei sind x₁, x₂, …, xₙ die Werte von X. Statt E(X) schreibt man auch μ („mü“).
> **Bedeutung:** Auf lange Sicht pendelt sich der Durchschnitt der Werte von X bei E(X) ein.

**Probier es aus:** Drehe 1000-mal. Wo pendelt sich der Durchschnitt (Mittelwert) der Auszahlungen ein? Und beim Würfel?

[[Animation mittelwert]]

[[Klick]]

Beim Glücksrad pendelt sich der Durchschnitt der Auszahlungen bei 2 € ein, beim Würfeln der Durchschnitt der Augenzahlen bei 3,5.

**Achtung:** E(X) muss weder ein möglicher Wert von X sein (Würfel) noch der häufigste (Glücksrad).""")

T('Faire Spiele',"""Der **Reingewinn** (manchmal nur „Gewinn“) ist Auszahlung minus Einsatz:

~ E(Reingewinn) = E(X) − 2,50
~  = 2 − 2,50 = −0,50

Auf lange Sicht verliert man durchschnittlich etwa 0,50 € pro Drehung, der Veranstalter verdient sie.

> **Faires Spiel**
> Ein Spiel ist fair, wenn der erwartete Reingewinn 0 ist:
> ~ E(Reingewinn) = 0
> Dann ist die erwartete Auszahlung gleich dem Einsatz.

**Mit Parameter:** Bei welchem Betrag a auf dem 60°-Feld ist das Spiel fair (Einsatz 2,50 €)?

[[Klick]]

| k | 0 | 3 | a | Σ |
| P(X = k) | [[1 | 2]] | [[1 | 3]] | [[1 | 6]] | 1 |

Beim fairen Spiel ist E(X) gleich dem Einsatz 2,50 €:

~ 0 · [[1 | 2]] + 3 · [[1 | 3]] + a · [[1 | 6]] = 2,5
~ 1 + [[a | 6]] = 2,5 | − 1
~ [[a | 6]] = 1,5 | · 6
~ a = 9""")

A('Übung 1: Erwartungswert',['m6-v-spiel','m6-ew-kirtag','m6-ew-fair-param'])

T('Streuung: Glücksrad A gegen B',"""Glücksrad B zahlt mit der Wahrscheinlichkeit [[1 | 6]] 12 € aus, sonst nichts. Der Erwartungswert ist derselbe:

~ E(X) = 0 · [[5 | 6]] + 12 · [[1 | 6]] = 2 €

**Ist B also gleich gut wie A?** Drehe beide je 100-mal und vergleiche die Kurven ganz unten.

[[Spalten]]

**Glücksrad A**

| k | 0 | 3 | 6 | Σ |
| P(X = k) | [[1 | 2]] | [[1 | 3]] | [[1 | 6]] | 1 |

[[Animation streuung-a]]

[[Spalte]]

**Glücksrad B**

| k | 0 | 12 | Σ |
| P(X = k) | [[5 | 6]] | [[1 | 6]] | 1 |

[[Animation streuung-b]]

[[/Spalten]]

[[Klick]]

Auf lange Sicht zahlen beide durchschnittlich etwa 2 € pro Drehung. Bei A pendelt sich der Durchschnitt aber schnell ein, bei B springt er mit jeder 12-€-Auszahlung und sinkt dann langsam. Grund: Bei A liegt jede Auszahlung höchstens 4 € vom Erwartungswert 2 € entfernt, bei B bis zu 10 €.

> **Streuung**
> Zwei Zufallsvariablen können denselben Erwartungswert haben und trotzdem verschieden stark um ihn **streuen**. Wie stark, misst man mit einer Zahl.
> | [[=]] kleine Streuung | große Streuung |
> | [[Skizze st-k]] | [[Skizze st-g]] |""")

T('Varianz und Standardabweichung',"""**Wie kann man mit einer Zahl angeben, wie stark die Auszahlungen streuen?**

[[Klick]]

Man nimmt für jeden Wert k den Abstand k − μ, quadriert ihn (damit sich plus und minus nicht aufheben) und gewichtet mit den Wahrscheinlichkeiten. Das ergibt die **Varianz** V(X). Sie hat die Einheit €², darum zieht man noch die Wurzel und erhält die **Standardabweichung** σ („sigma“).

[[Klick]]

[[Spalten Linie]]

**Glücksrad A**

| k | 0 | 3 | 6 | Σ |
| P(X = k) | [[1 | 2]] | [[1 | 3]] | [[1 | 6]] | 1 |

~ μ = 0 · [[1 | 2]] + 3 · [[1 | 3]] + 6 · [[1 | 6]] = 2

~ V(A) = (0 − 2)² · [[1 | 2]] + (3 − 2)² · [[1 | 3]]
~  + (6 − 2)² · [[1 | 6]]
~  = 4 · [[1 | 2]] + 1 · [[1 | 3]] + 16 · [[1 | 6]] = 5

~ σ(A) = √5 ≈ 2,24 €

[[Spalte]]

**Glücksrad B**

| k | 0 | 12 | Σ |
| P(X = k) | [[5 | 6]] | [[1 | 6]] | 1 |

~ μ = 0 · [[5 | 6]] + 12 · [[1 | 6]] = 2

~ V(B) = (0 − 2)² · [[5 | 6]] + (12 − 2)² · [[1 | 6]]
~  = 4 · [[5 | 6]] + 100 · [[1 | 6]] = 20

~ σ(B) = √20 ≈ 4,47 €

[[/Spalten]]

[[Klick]]

Die Auszahlungen von A liegen typischerweise etwa 2,24 € vom Erwartungswert 2 € entfernt, die von B etwa 4,47 €, also doppelt so weit.

> **Varianz und Standardabweichung**
> ~ V(X) = (x₁ − μ)² · P(X = x₁) + … + (xₙ − μ)² · P(X = xₙ)
> ~ σ = √(V(X))
> Die Standardabweichung σ („sigma“) hat dieselbe Einheit wie X. Sie gibt an, wie weit die Werte typischerweise vom Erwartungswert μ entfernt liegen.""")

T('Mit Technologie',"""Erwartungswert und Varianz sind Skalarprodukte aus der Liste der Werte und der Liste der Wahrscheinlichkeiten, hier für Glücksrad A:

| | GeoGebra (CAS) | TI-Nspire CAS | ClassPad II |
| Werte | w := {0, 3, 6} | w:={0,3,6} | {0,3,6}⇒w |
| Wahrschein­lich­keiten | p := {1/2, 1/3, 1/6} | p:={1/2,1/3,1/6} | {1/2,1/3,1/6}⇒p |
| Erwartungs­wert m | m := Skalarprodukt(w, p) | m:=dotP(w,p) | sum(w*p)⇒m |
| Varianz | Skalarprodukt((w-m)^2, p) | dotP((w-m)^2,p) | sum((w-m)^2*p) |

Man erhält E(X) = m = 2 und V(X) = 5.""")


A('Übung 2: Streuung',['m6-ew-rubbellos','m6-ew-vergleich'])

T('Das Wichtigste auf einen Blick',"""| Begriff | Bedeutung |
| Erwartungs­wert E(X) | Summe aus Wert mal Wahrscheinlichkeit: Auf lange Sicht pendelt sich der Durchschnitt der Werte von X bei E(X) ein. |
| faires Spiel | E(Reingewinn) = 0, die erwartete Auszahlung ist gleich dem Einsatz |
| Varianz V(X) | Summe aus (Wert − μ)² mal Wahrscheinlichkeit |
| Standard­abweichung σ | √(V(X)), die typische Abweichung von μ, in der Einheit von X |

**Typische Fehler:**
• Die Werte ohne Wahrscheinlichkeiten mitteln ((0 + 3 + 6) : 3 = 3 ist falsch)
• E(X) für den häufigsten Wert halten
• Beim Reingewinn den Einsatz nicht abziehen
• Varianz und Standardabweichung verwechseln""")

A('Selbsttest',['m6-ew-st-luecke','m6-ew-st-param','m6-ew-st-versicherung'])
erwartungswert=schritte

# --- M6 Kombinatorik: Fakultät und Binomialkoeffizient (Johannes 24.12., 12:48: „Ziel ist eigentlich nur der Binomialkoeffizient“,
#     Technologie dezent, kleinen Binomialkoeffizienten simulieren) ---
schritte=[]
T('Worum geht es?',"""Beim Lotto „6 aus 45“ kreuzt man 6 der 45 Zahlen an. **Wie viele verschiedene Tipps gibt es? Schätze: eher tausend, eine Million oder eine Milliarde?**

[[Bild lottoschein]]

[[Klick]]

Es sind über 8 Millionen. Alle aufzuschreiben ist aussichtslos. Hier lernst du, Möglichkeiten zu **zählen, ohne sie aufzulisten**: zuerst Reihenfolgen, dann Auswahlen.""")

T('Reihenfolgen: die Fakultät',"""Anna, Ben, Cem und Dora stellen sich für ein Foto in eine Reihe. **Auf wie viele Arten geht das?**

[[Klick]]

Für den 1. Platz gibt es 4 Möglichkeiten, für den 2. Platz bleiben 3, dann 2, dann 1:

~ 4 · 3 · 2 · 1 = 24

> **Fakultät**
> ~ n! = n · (n − 1) · … · 2 · 1
> gelesen „n Fakultät“ (in Österreich auch „n Faktorielle“)
> So viele Arten gibt es, n verschiedene Dinge in eine Reihe zu ordnen. Außerdem ist 0! = 1.

Die Fakultät wächst sehr schnell: 5! = 120, aber 10! = 3 628 800. Mit Technologie tippst du einfach 10! ein.

**Nur die ersten Plätze:** 8 Personen laufen um Gold, Silber und Bronze. Weil nur 3 Plätze vergeben werden, hört man nach 3 Faktoren auf:

~ 8 · 7 · 6 = 336""")

T('Auswählen: der Binomialkoeffizient',"""Aus Anna, Ben, Cem, Dora und Emil wird ein Team aus 3 Personen gebildet. **Wie viele Teams gibt es?**

Zieht man die 3 nacheinander, gibt es 5 · 4 · 3 = 60 Reihenfolgen. Aber Cem, Anna, Emil ist dasselbe Team wie Anna, Cem, Emil.

**Probier es aus:** Lass dir die Reihenfolgen zeigen. Wie oft kommt jedes Team vor?

[[Animation auswahl]]

[[Klick]]

Jedes Team kommt 3! = 6-mal vor, so oft lassen sich 3 Personen anordnen. Also gibt es 60 : 6 = 10 Teams.

~ [[5 über 3]] = [[5 · 4 · 3 | 3!]] = [[60 | 6]] = 10

Weil 5 · 4 · 3 = [[5! | 2!]] ist, kann man auch [[5! | 3! · 2!]] schreiben. So steht es in der Formelsammlung:

> **Binomialkoeffizient**
> ~ [[n über k]] = [[n! | k! · (n − k)!]]
> gelesen „n über k“
> So viele Arten gibt es, k von n verschiedenen Dingen auszuwählen, wenn die Reihenfolge keine Rolle spielt.

**Mit Technologie:** nCr(5, 3)[[GeoGebra: , in GeoGebra auch BinomialKoeffizient(5, 3)]].""")

T('Auswählen heißt auch weglassen',"""**Gibt es aus den 5 Personen mehr 3er-Teams oder mehr 2er-Teams?** Stell in der Simulation k = 2 ein.

[[Animation weglassen]]

[[Klick]]

Gleich viele: Jedes 3er-Team legt genau die 2 Personen fest, die nicht dabei sind, und umgekehrt.

~ [[5 über 3]] = [[5 über 2]] = 10

> **Rechenregeln**
> ~ [[n über k]] = [[n über n − k]]
> k auswählen ist dasselbe wie n − k weglassen. Außerdem gilt:
> ~ [[n über 0]] = [[n über n]] = 1 und [[n über 1]] = n

Das spart Arbeit: [[20 über 18]] = [[20 über 2]] = [[20 · 19 | 2]] = 190.""")

A('Übung 1',['m6-kb-verein','m6-kb-turnier','m6-f-2aus5'])

T('Zurück zum Lotto',"""Ein Tipp ist eine Auswahl von 6 aus 45 Zahlen, die Reihenfolge der Ziehung spielt keine Rolle:

~ [[45 über 6]] = [[45 · 44 · 43 · 42 · 41 · 40 | 6!]]
~  = 8 145 060

Mit Technologie geht es schneller: nCr(45, 6) liefert 8 145 060.

**Und die Frage vom Anfang: Hat der Tipp 1, 2, 3, 4, 5, 6 schlechtere Chancen?**

[[Klick]]

Nein. Jede der 8 145 060 Auswahlen wird gleich wahrscheinlich gezogen, also hat jeder Tipp dieselbe Chance auf einen Sechser:

~ P(Sechser) = [[1 | 8 145 060]]
~  ≈ 0,000 000 12

**Probier es im Kleinen aus:** Beim Mini-Lotto „3 aus 6“ gibt es [[6 über 3]] = 20 Tipps. Ziehe 1000-mal.

[[Animation minilotto]]

[[Klick]]

Der Tipp 1, 2, 3 kommt etwa gleich oft wie jeder andere, ungefähr 50-mal.""")

T('Plätze auswählen',"""Der Binomialkoeffizient zählt nicht nur Teams. **Eine Münze wird 4-mal geworfen. Wie viele Wurffolgen haben genau 2-mal Kopf?**

[[Klick]]

[[Bild wurffolgen]]

Eine Folge steht fest, sobald man weiß, auf welchen 2 der 4 Plätze Kopf liegt. Man wählt also 2 Plätze aus 4 aus: [[4 über 2]] = 6.

> **Plätze auswählen**
> Bei n Versuchen gibt es [[n über k]] Folgen mit genau k Treffern: Man wählt die k Plätze der Treffer aus den n Plätzen aus.

Das brauchst du bei der Binomialverteilung: Bei 10 Würfen mit einem Würfel gibt es [[10 über 2]] = 45 Folgen mit genau 2 Sechsern.""")

A('Übung 2',['m6-kb-quiz','m6-kb-muenze'])

T('Das Wichtigste auf einen Blick',"""| Was wird gezählt? | Anzahl |
| n Dinge in eine Reihe ordnen | n! = n · (n − 1) · … · 2 · 1 |
| nur die ersten k Plätze besetzen | n · (n − 1) · … mit k Faktoren |
| k aus n auswählen, Reihenfolge egal | [[n über k]] |
| Folgen mit genau k Treffern bei n Versuchen | [[n über k]] |

Rechenregeln: [[n über k]] = [[n über n − k]], [[n über 0]] = [[n über n]] = 1. Technologie: n! und nCr(n, k).

**Typische Fehler:**
• Bei einer Auswahl die Reihenfolge mitzählen (nicht durch k! dividiert)
• Bei einer Reihenfolge wie dem Siegerpodest durch k! dividieren
• [[n über k]] mit dem Bruch [[n | k]] verwechseln""")

A('Selbsttest',['m6-kb-st-folgen','m6-kb-st-zuord','m6-kb-st-pruefung'])
kombinatorik=schritte

# --- M6 Binomialverteilung (Johannes 25.12., 20:23: Unterrichtsnotizen Basketballspieler p = 0,6, n = 10, „lustig simulieren“;
#     20:29: unvollständiger Baum von links nach rechts, Produktsatz erwähnen; 20:31: kein vollständiger Baum für 3 Würfe nötig;
#     Nebenbemerkung: mit Zurücklegen binomial, ohne Zurücklegen nicht) ---
def _nb(text):
    """> ~-Zeilen: geschützte Leerzeichen vor Operatoren und in Klammern (wie patch100)."""
    out=[]
    for z in text.split('\n'):
        if not z.startswith('> ~ '):
            out.append(z);continue
        f=z[4:];r='';tiefe=0;ecke=0
        for i,c in enumerate(f):
            if c in '([':
                tiefe+=1
            elif c in ')]':
                tiefe-=1
            if c!=' ':
                r+=c;continue
            vor=f[i-1] if i else '';nach=f[i+1] if i+1<len(f) else ''
            if vor=='|' or nach=='|' or f[i+1:i+5]=='über' or f[i-4:i]=='über':
                r+=' '
            elif nach in '=·−+<>≤≥' or vor=='·' or tiefe>0:
                r+='\u00a0'
            else:
                r+=' '
        out.append('> ~ '+r)
    return '\n'.join(out)
TB=lambda titel,text,graphs=None: T(titel,_nb(text),graphs)
g_ben={'x':'k','y':'P(X = k)','xmin':-1,'xmax':11,'xstep':1,'xticks':[0,1,2,3,4,5,6,7,8,9,10],'ymin':0,'ymax':0.3,'ystep':0.05,
  'kurven':[{'stab':True,'p':[[0,0.0001],[1,0.0016],[2,0.0106],[3,0.0425],[4,0.1115],[5,0.2007],[6,0.2508],[7,0.2150],[8,0.1209],[9,0.0403],[10,0.0060]]}],
  'unter':'Stabdiagramm von X ~ Bin(n = 10, p = 0,6): Anzahl der Treffer bei Bens 10 Freiwürfen'}
schritte=[]
TB('Worum geht es?',"""Ben spielt Basketball. Bei Freiwürfen trifft er 60 % seiner Würfe. Im Training wirft er Serien zu je 10 Freiwürfen. **Wie viele Treffer schafft Ben in einer Serie? Probier ein paar Serien aus.**

[[Animation basketball]]

[[Klick]]

Mal 5, mal 7, selten 9 oder 10. Die Anzahl der Treffer X ist eine Zufallsvariable mit der Wertemenge {0, 1, 2, …, 10}. Hier lernst du, wie wahrscheinlich jeder dieser Werte ist, zum Beispiel **genau 9 Treffer**, und wie viele Treffer man von Ben erwarten kann.""")

TB('Lauter Treffer: die Multiplikationsregel',"""Jeder Freiwurf hat nur zwei Ausgänge: **Treffer T** mit der Wahrscheinlichkeit 0,6 oder **Fehlwurf F** mit der Wahrscheinlichkeit 1 − 0,6 = 0,4. Wir nehmen an, dass Ben bei jedem Wurf gleich gut trifft, egal wie der Wurf davor ausgegangen ist.

**Wie wahrscheinlich ist eine perfekte Serie mit 10 Treffern?**

[[Klick]]

[[Bild baum10a]]

Der vollständige Baum hätte 2[[^10]] = 1024 Pfade. Gezeichnet sind nur zwei. Die Wahrscheinlichkeiten entlang eines Pfades werden multipliziert:

~ P(X = 10) = 0,6[[^10]] ≈ 0,006

Nur in etwa 6 von 1000 Serien trifft Ben alle 10 Würfe. Auch zu 10 Fehlwürfen gehört nur ein Pfad:

~ P(X = 0) = 0,4[[^10]] ≈ 0,0001""")

TB('Genau 9 Treffer',"""**Wie wahrscheinlich sind genau 9 Treffer?**

Bei 9 Treffern geht genau ein Wurf daneben. Das kann der 1., der 2., … oder der 10. Wurf sein. Im Baum sind das 10 Pfade:

[[Bild baum10b]]

[[Klick]]

Auf jedem dieser Pfade steht 9-mal 0,6 und einmal 0,4. Beim Multiplizieren spielt die Reihenfolge der Faktoren keine Rolle, also hat jeder dieser Pfade dieselbe Wahrscheinlichkeit 0,6[[^9]] · 0,4. Die Wahrscheinlichkeiten der 10 Pfade werden addiert:

~ P(X = 9) = 10 · 0,6[[^9]] · 0,4 ≈ 0,040

Die 10 ist die Anzahl der Möglichkeiten, den einen Fehlwurf auf die 10 Würfe zu verteilen.""")

TB('Genau 8 Treffer',"""**Und genau 8 Treffer?** Jetzt gehen 2 der 10 Würfe daneben. Wie viele Pfade gibt es?

[[Klick]]

So viele, wie es Möglichkeiten gibt, die 8 Treffer auf die 10 Würfe zu verteilen. Das zählt der Binomialkoeffizient (wie bei „Plätze auswählen“ im [[Lernpfad: Kombinatorik: Fakultät und Binomialkoeffizient]]):

~ [[10 über 8]] = [[10 über 2]] = [[10 · 9 | 2]] = 45

Jeder dieser 45 Pfade hat die Wahrscheinlichkeit 0,6[[^8]] · 0,4[[^2]]:

~ P(X = 8) = [[10 über 8]] · 0,6[[^8]] · 0,4[[^2]] ≈ 0,121

**Probier es aus:** Wirf eine Serie. Unter jedem Wurf steht sein Faktor, unten die Wahrscheinlichkeit genau deiner Folge. Wie viele Folgen mit derselben Trefferzahl gibt es?

[[Animation basketball-pfad]]""")

TB('Die Bernoulli-Formel',"""Genauso geht es für jede Trefferzahl k:

| k | P(X = k) |
| 10 | [[10 über 10]] · 0,6[[^10]] · 0,4[[^0]] = 0,6[[^10]] |
| 9 | [[10 über 9]] · 0,6[[^9]] · 0,4[[^1]] |
| 8 | [[10 über 8]] · 0,6[[^8]] · 0,4[[^2]] |
| 7 | [[10 über 7]] · 0,6[[^7]] · 0,4[[^3]] |
| … | … |
| 1 | [[10 über 1]] · 0,6[[^1]] · 0,4[[^9]] |
| 0 | [[10 über 0]] · 0,6[[^0]] · 0,4[[^10]] = 0,4[[^10]] |
| Summe | 1 |

Die beiden Hochzahlen ergeben zusammen immer 10. Das gilt für jede solche Serie:

> **Bernoulli-Formel**
> Ein Versuch mit der Erfolgswahrscheinlichkeit p wird n-mal unabhängig wiederholt. X ist die Anzahl der Erfolge. Dann gilt:
> ~ P(X = k) = [[n über k]] · p[[^k]] · (1 − p)[[^n − k]]
> | Faktor | Bedeutung |
> | p[[^k]] | k Erfolge |
> | (1 − p)[[^n − k]] | n − k Misserfolge |
> | [[n über k]] | Anzahl der Möglichkeiten, k Erfolge auf n Versuche zu verteilen |
> X heißt dann **binomialverteilt** mit n und p, kurz X ~ Bin(n, p).

Bens Trefferzahl ist binomialverteilt: X ~ Bin(n = 10, p = 0,6). Die Formel ist nach Jakob Bernoulli benannt.

[[Bild portraet-bernoulli]]""")

A('Übung 1',['m6-bv-einsetzen','m6-bv-param'])

TB('Bens ganze Verteilung',"""Mit der Bernoulli-Formel bekommst du die ganze Verteilung von X ~ Bin(n = 10, p = 0,6). **Welche Trefferzahl ist am wahrscheinlichsten?**

[[Spalten]]

| k | P(X = k) |
| 0 | 0,0001 |
| 1 | 0,0016 |
| 2 | 0,0106 |
| 3 | 0,0425 |
| 4 | 0,1115 |
| 5 | 0,2007 |
| 6 | 0,2508 |
| 7 | 0,2150 |
| 8 | 0,1209 |
| 9 | 0,0403 |
| 10 | 0,0060 |
| Summe | 1 |

[[Spalte]]

[[Grafik 1]]

[[/Spalten]]

[[Klick]]

Am wahrscheinlichsten sind 6 Treffer, aber auch das nur mit rund 25 %: In drei von vier Serien trifft Ben eben nicht genau 6-mal.

**Probier es aus:** Lass Ben 1000 Serien werfen. Passen die blauen Säulen zu den schwarzen Strichen? Stell danach p = 0,5 ein. Was fällt dir auf?

[[Animation basketball-verteilung]]

[[Klick]]

Bei p = 0,5 ist die Verteilung symmetrisch um 5. Bei kleinem p liegen die hohen Stäbe links, bei großem p rechts.""",[g_ben])

TB('Höchstens und mindestens',"""**Wie wahrscheinlich trifft Ben höchstens 8-mal?**

[[Klick]]

„Höchstens 8“ heißt X ≤ 8, das sind die 9 Werte 0 bis 8. Schneller geht es mit dem Gegenereignis X ≥ 9, also 9 oder 10 Treffer:

~ P(X ≤ 8) = 1 − P(X ≥ 9)
~  = 1 − (P(X = 9) + P(X = 10))
~  ≈ 1 − (0,0403 + 0,0060)
~  ≈ 0,954

**Und wie wahrscheinlich trifft er mindestens einmal?**

[[Klick]]

~ P(X ≥ 1) = 1 − P(X = 0)
~ = 1 − 0,4[[^10]] ≈ 0,9999

> **Mindestens ein Erfolg**
> ~ P(X ≥ 1) = 1 − P(X = 0)
> ~ = 1 − (1 − p)[[^n]]

**Mit Technologie** musst du nichts addieren. [[GeoGebra: Am einfachsten geht es mit dem **Wahrscheinlichkeitsrechner** von GeoGebra: „Binomial“ wählen, n = 10 und p = 0.6 eintippen, dann einstellen, was gesucht ist, zum Beispiel P(X ≤ 8). Du siehst dabei auch das Stabdiagramm.]]

[[GeoGebra: Oder mit Befehlen:]]

| gesucht | GeoGebra | TI-Nspire | ClassPad II |
| P(X = 9) | Binomial(10, 0.6, 9, false) | binomPdf(10, 0.6, 9) | binomialPDf(9, 10, 0.6) |
| P(X ≤ 8) | Binomial(10, 0.6, 8, true) | binomCdf(10, 0.6, 0, 8) | binomialCDf(0, 8, 10, 0.6) |
| P(X ≥ 9) | 1 − Binomial(10, 0.6, 8, true) | binomCdf(10, 0.6, 9, 10) | binomialCDf(9, 10, 10, 0.6) |

[[GeoGebra: „true“ heißt in GeoGebra: alle Werte bis k zusammen.]] Achtung: Dezimalpunkt statt Komma.

[[TI-Nspire: Beim TI-Nspire steht **P** für „probability“ (Wahrscheinlichkeit für genau einen Wert) und **C** für „cumulative“ (aufsummiert, vom ersten bis zum letzten Wert).]] [[ClassPad: Am ClassPad kommen zuerst die Anzahlen, dann n und p. **P** steht für genau einen Wert, **C** für aufsummiert von der kleinsten bis zur größten Anzahl.]]""")

TB('Wie oft muss Ben werfen?',"""Jetzt ist die Anzahl n der Würfe gesucht. **Wie oft muss Ben mindestens werfen, damit er mit einer Wahrscheinlichkeit von mindestens 99 % wenigstens einmal trifft?**

[[Klick]]

„Wenigstens einmal treffen“ heißt X ≥ 1. Das Gegenereignis ist „kein Treffer“, also X = 0:

~ P(X ≥ 1) = 1 − P(X = 0)
~ = 1 − 0,4[[^n]]

Diese Wahrscheinlichkeit soll mindestens 0,99 sein:

[[Spalten Linie]]

**Von Hand**

~ 1 − 0,4[[^n]] ≥ 0,99 | − 1
~ −0,4[[^n]] ≥ −0,01 | · (−1)
~ 0,4[[^n]] ≤ 0,01 | ln
~ n · ln 0,4 ≤ ln 0,01 | : ln 0,4
~ n ≥ [[ln 0,01 | ln 0,4]] ≈ 5,03

[[Spalte]]

**Mit Technologie**

Gleichung statt Ungleichung lösen:

GeoGebra CAS: Löse(1 - 0.4^n = 0.99, n)

TI-Nspire: solve(1-0.4^n=0.99,n)

ClassPad II: solve(1-0.4^n=0.99,n)

~ n ≈ 5,03

[[/Spalten]]

Achtung: ln 0,4 ist negativ. Beim Multiplizieren oder Dividieren mit einer negativen Zahl dreht sich das Ungleichheitszeichen um.

Die Anzahl der Würfe ist eine ganze Zahl, also wird **aufgerundet: Ben braucht mindestens 6 Würfe.** Die Kontrolle zeigt, warum 5 nicht reicht:

| n | P(X ≥ 1) = 1 − 0,4[[^n]] |
| 5 | 0,9898, also zu wenig |
| 6 | 0,9959, das reicht |

> **„Wie oft“-Aufgaben**
> Wie oft muss man einen Versuch mindestens wiederholen, damit mit einer Wahrscheinlichkeit von mindestens q wenigstens ein Erfolg eintritt?
> ~ 1 − (1 − p)[[^n]] ≥ q
> Nach n auflösen (mit dem Logarithmus oder mit Technologie) und auf die nächste ganze Zahl **aufrunden**.""")

A('Übung 2',['m6-bv-worte','m6-bv-marie','m6-bv-wieoft','m6-bv-wieoft-param'])

TB('Erwartungswert und Standardabweichung',"""**Wie viele Treffer kann man von Ben pro Serie erwarten?**

[[Klick]]

Eigentlich logisch: Er trifft mit der Wahrscheinlichkeit 60 %. Auf lange Sicht pendelt sich der Durchschnitt bei 60 % von 10 Würfen ein:

~ E(X) = 10 · 0,6 = 6

Mit der Formel aus dem [[Lernpfad: Erwartungswert, Varianz und Standardabweichung]] und der Tabelle kommt genau dasselbe heraus, nur viel mühsamer. Auch für die Varianz gibt es bei der Binomialverteilung eine kurze Formel:

> **Erwartungswert und Standardabweichung der Binomialverteilung**
> ~ E(X) = μ = n · p
> ~ V(X) = n · p · (1 − p)
> ~ σ = √(n · p · (1 − p))

Bei Ben:

~ V(X) = 10 · 0,6 · 0,4 = 2,4
~ σ = √2,4 ≈ 1,55

Die Standardabweichung σ („sigma“) misst, wie stark die Trefferzahlen um den Erwartungswert μ („mü“) streuen.

**Probier es aus:** Lass Ben 1000 Serien werfen. In wie vielen Serien liegt X im violetten Band zwischen μ − σ ≈ 4,45 und μ + σ ≈ 7,55?

[[Animation basketball-sigma]]

[[Klick]]

In rund zwei Dritteln der Serien trifft Ben 5-, 6- oder 7-mal: P(5 ≤ X ≤ 7) ≈ 0,67.

**Und wenn Ben trainiert und 80 % trifft?** Dann ist E(X) = 8 und σ = √1,6 ≈ 1,26: Er trifft öfter, und die Trefferzahlen streuen weniger.""")

TB('Wann ist X binomialverteilt?',"""**Darf man die Bernoulli-Formel immer verwenden, wenn etwas gezählt wird?** Nur, wenn die Situation so aufgebaut ist wie Bens Serie:

> **Die Anzahl X der Erfolge ist binomialverteilt, wenn**
> • ein Versuch n-mal wiederholt wird (n steht fest),
> • jeder Versuch nur zwei Ausgänge hat,
> • die Erfolgswahrscheinlichkeit p immer gleich bleibt,
> • sich die Versuche nicht beeinflussen (unabhängig).

Bei Ben ist das ein **Modell**: Wird er nervös oder müde, stimmt es nicht mehr ganz.

Typisch ist das Ziehen aus einer Urne. Sie enthält 6 rote und 4 weiße Kugeln, also wieder p = 0,6 für Rot. Es wird 3-mal gezogen, X ist die Anzahl der roten Kugeln.

[[Bild urnen]]

[[Spalten Linie]]

**Mit Zurücklegen**

Die Kugel kommt zurück, P(rot) ist bei jedem Zug 0,6. X ist binomialverteilt:

~ P(X = 3) = 0,6[[^3]] = 0,216

[[Spalte]]

**Ohne Zurücklegen**

Nach jedem roten Zug sind weniger rote Kugeln in der Urne, p ändert sich. X ist **nicht** binomialverteilt. Die Multiplikationsregel gilt aber weiter:

~ P(X = 3) = [[6 | 10]] · [[5 | 9]] · [[4 | 8]] = [[1 | 6]] ≈ 0,167

[[/Spalten]]

**Sehr große Mengen:** Werden 10 Mädchen aus allen Neugeborenen eines Jahres ausgewählt, ist das zwar ohne Zurücklegen, aber p ändert sich dabei praktisch nicht. Dann nimmt man X **modellhaft** als binomialverteilt an. So steht es auch in Matura-Aufgaben.""")

A('Übung 3',['m6-bv-training','m6-b-modell','m6-bv-tennis'])

TB('Das Wichtigste auf einen Blick',"""| Was? | Formel oder Regel |
| Multiplikations\u00adregel | Wahrscheinlich\u00adkeiten entlang eines Pfades multiplizieren |
| genau k Erfolge | P(X = k) = [[n über k]] · p[[^k]] · (1\u00a0−\u00a0p)[[^n − k]] |
| kein Erfolg, lauter Erfolge | P(X = 0) = (1\u00a0−\u00a0p)[[^n]], P(X = n) = p[[^n]] |
| mindestens ein Erfolg | P(X ≥ 1) = 1 − (1\u00a0−\u00a0p)[[^n]] |
| Wie oft? | 1 − (1\u00a0−\u00a0p)[[^n]] ≥ q nach n lösen, aufrunden |
| Erwartungswert | E(X) = n · p |
| Standard\u00adabweichung | σ = √(n · p · (1\u00a0−\u00a0p)) |
| binomial\u00adverteilt? | n fest, zwei Ausgänge, p gleich, unabhängig |
| Urne | mit Zurücklegen binomialverteilt, ohne Zurücklegen nicht (außer bei sehr großen Mengen, modellhaft) |

Technologie: [[GeoGebra: GeoGebra Binomial(n, p, k, false) für P(X = k) und Binomial(n, p, k, true) für P(X ≤ k).]] [[TI-Nspire: TI-Nspire binomPdf(n, p, k) und binomCdf(n, p, 0, k).]] [[ClassPad: ClassPad binomialPDf(k, n, p) und binomialCDf(0, k, n, p).]]

**Typische Fehler:**
• Den Binomialkoeffizienten vergessen (das ist nur ein einzelner Pfad)
• „Höchstens“ und „weniger als“ verwechseln
• Bei „mindestens einer“ Wahrscheinlichkeiten addieren statt mit dem Gegenereignis zu rechnen
• Bei „Wie oft“ abrunden oder das Ungleichheitszeichen nicht umdrehen
• Varianz und Standardabweichung verwechseln
• Ohne Zurücklegen trotzdem mit der Binomialverteilung rechnen""")

A('Selbsttest',['m6-bv-st-2aus5','m6-bv-st-kugeln','m6-bv-st-wuerfel'])
binomialverteilung=schritte

# --- M6 Differenzengleichungen (AN 1.4), Johannes 26.12.2026, 07:38 (Karte: kurzer Lernpfad in M6 nach den Änderungsraten) ---
schritte=[]
TB('Worum geht es?',"""Eine Patientin bekommt ein Medikament: Jeden Morgen nimmt sie eine Tablette mit 100 mg Wirkstoff. Bis zum nächsten Morgen baut ihr Körper die Hälfte des Wirkstoffs ab.

**Sie nimmt die Tablette jeden Tag. Sammelt sich der Wirkstoff in ihrem Körper immer weiter an?**

[[Klick]]

Viele tippen auf Ja, schließlich kommen jeden Tag 100 mg dazu. Ob das stimmt, findest du in diesem Lernpfad heraus. Dazu beschreibst du die Entwicklung Schritt für Schritt mit einer **Differenzengleichung**, rechnest damit und deutest sie im Zusammenhang.""")

TB('Schritt für Schritt',"""Am ersten Morgen (Tag 0) nimmt die Patientin die erste Tablette: Im Körper sind 100 mg. **Wie viel Wirkstoff ist am nächsten Morgen direkt nach der Einnahme im Körper?**

[[Klick]]

Über Nacht wird die Hälfte abgebaut, es bleiben 50 mg. Dazu kommt die neue Tablette: 50 mg + 100 mg = 150 mg.

So geht es jeden Tag weiter: **die Hälfte vom Vortag plus 100 mg.** Kurz schreibt man xₙ für die Menge am Tag n:

~ x₀ = 100 mg
~ x₁ = 0,5 · x₀ + 100 = 0,5 · 100 + 100 = 150 mg
~ x₂ = 0,5 · x₁ + 100 = 0,5 · 150 + 100 = 175 mg
~ x₃ = 0,5 · x₂ + 100 = 0,5 · 175 + 100 = 187,5 mg

[[Klick]]

Das Muster gilt für jeden Tag n. Der nächste Tag ist n + 1 (xₙ₊₁ liest man „x n plus 1“):

~ xₙ₊₁ = 0,5 · xₙ + 100

> **Differenzengleichung**
> Eine Differenzengleichung gibt an, wie man aus einem Wert xₙ den nächsten Wert xₙ₊₁ berechnet, zum Beispiel in der Form
> ~ xₙ₊₁ = a · xₙ + b
> Dazu gehört ein Startwert x₀. Damit rechnet man Schritt für Schritt weiter.

**Warum heißt sie Differenzengleichung?** Man kann sie auch so umschreiben, dass links die Änderung von einem Tag zum nächsten steht, also die Differenz xₙ₊₁ − xₙ:

~ xₙ₊₁ − xₙ = 100 − 0,5 · xₙ

Jeden Tag kommen 100 mg dazu, und die Hälfte von xₙ wird abgebaut.""")

TB('Wohin führt das? Das Gleichgewicht',"""Die Zunahme wird jeden Tag kleiner: 50 mg, 25 mg, 12,5 mg, … **Gibt es eine Menge, bei der sich gar nichts mehr ändert?**

[[Klick]]

[[Animation differenzen]]

Dann wäre die Menge am nächsten Tag gleich groß wie heute: xₙ₊₁ = xₙ. Diesen Wert nennt man x und setzt ihn ein:

~ x = 0,5 · x + 100 | − 0,5 · x
~ 0,5 · x = 100 | : 0,5
~ x = 200 mg

Bei 200 mg baut der Körper über Nacht genau 100 mg ab, und die neue Tablette bringt genau 100 mg. **Der Wirkstoff sammelt sich also nicht immer weiter an: Die Menge nähert sich 200 mg**, erreicht den Wert aber nie ganz.

> **Gleichgewicht**
> Im Gleichgewicht ändert sich der Wert nicht mehr: xₙ₊₁ = xₙ = x. Man löst die Gleichung
> ~ x = a · x + b
> nach x. Für 0 < a < 1 nähern sich die Werte dem Gleichgewicht.

**Probier es aus:** Was passiert, wenn die Patientin 150 mg pro Tag nimmt (b = 150)? Und wenn ihr Körper über Nacht nur 40 % abbaut (a = 0,6)? Stell es mit den Reglern ein.

[[Klick]]

Mit 150 mg pro Tag pendelt sich die Menge bei 300 mg ein. Baut der Körper nur 40 % ab, liegt das Gleichgewicht bei 250 mg: Aus x = 0,6 · x + 100 folgt 0,4 · x = 100.""")

A('Übung 1',['m6-dg-chlor','m6-dg-rehe','m6-dg-dosis'])

TB('Linear, exponentiell und dazwischen',"""Auch lineares und exponentielles Wachstum lassen sich als Differenzengleichung schreiben. **Woran erkennst du die Modelle an den Punkten?**

[[Bild dg-modelle]]

[[Klick]]

| Modell | Gleichung | Merkmal |
| linear | xₙ₊₁ = xₙ + d | absolute Änderung immer gleich |
| exponentiell | xₙ₊₁ = a · xₙ | relative Änderung immer gleich |
| gemischt | xₙ₊₁ = a · xₙ + b | Änderung hängt von xₙ ab |

[[Klick]]

Bei linearen und exponentiellen Modellen geht es auch ohne Schritt für Schritt: xₙ = x₀ + n · d bzw. xₙ = x₀ · aⁿ.""")

TB('Aus dem Text aufstellen',"""In einem Teich leben 1\u00a0000 Fische. Ohne Fischen würde der Bestand pro Jahr um 10 % wachsen. Jedes Jahr werden nach dem Zuwachs 150 Fische gefangen. **Stelle eine Differenzengleichung für die Anzahl xₙ nach n Jahren auf.**

[[Klick]]

Zuerst der Zuwachs um 10 %, also Faktor 1,1, dann der Fang:

~ xₙ₊₁ = 1,1 · xₙ − 150

Der Startwert ist x₀ = 1\u00a0000.

**Kann man auf Dauer jedes Jahr 150 Fische fangen?**

[[Klick]]

| n | 0 | 1 | 2 | 3 |
| xₙ | 1\u00a0000 | 950 | 895 | 834,5 |

Der Bestand sinkt, und zwar immer schneller. Das Gleichgewicht liegt bei 1\u00a0500 Fischen (aus x = 1,1 · x − 150 folgt 0,1 · x = 150). Weil der Faktor 1,1 größer als 1 ist, entfernen sich die Werte davon: Unter 1\u00a0500 Fischen ist der Zuwachs kleiner als der Fang. Im 12. Jahr wäre der Teich leer.

> **Differenzengleichung aufstellen**
> Zunahme um p %: Faktor a = 1 + [[p | 100]]. Abnahme um p %: Faktor a = 1 − [[p | 100]].
> Feste Mengen kommen als + b oder − b dazu. Dabei auf die Reihenfolge im Text achten.

**Wie viele Fische darf man höchstens fangen, damit der Bestand nicht sinkt?**

[[Klick]]

Höchstens so viele, wie dazukommen: 10 % von 1\u00a0000, also 100 Fische pro Jahr.

**Mit Technologie** bekommst du die Werte x₀ bis x₁₂ so:
• **GeoGebra:** Iterationsliste(1.1x - 150, 1000, 12)
• **TI-Nspire:** 1000 und Enter tippen, dann 1.1·ans − 150 und mehrmals Enter drücken
• **ClassPad II:** im Menü Zahlenfolgen rekursiv aₙ₊₁ = 1.1aₙ − 150 und a₀ = 1000 eingeben, dann die Tabelle anzeigen
• **Tabellenkalkulation:** die Formel =1,1*A1-150 nach unten ziehen""")

A('Übung 2',['m6-dg-kredit','m6-dg-aenderung','m6-dg-param'])

TB('Das Wichtigste auf einen Blick',"""| Begriff | Bedeutung |
| Differenzen\u00adgleichung | sagt, wie man aus xₙ den nächsten Wert xₙ₊₁ berechnet, z. B. xₙ₊₁ = 0,5 · xₙ + 100 |
| Startwert | x₀, damit rechnet man Schritt für Schritt weiter |
| Änderung pro Schritt | xₙ₊₁ − xₙ |
| linear | xₙ₊₁ = xₙ + d: absolute Änderung konstant |
| exponentiell | xₙ₊₁ = a · xₙ: relative Änderung konstant |
| Gleichgewicht | xₙ₊₁ = xₙ = x setzen und nach x lösen |
| Verhalten | 0 < a < 1: Die Werte nähern sich dem Gleichgewicht. a > 1: Sie entfernen sich davon. |
| aufstellen | um 10 % mehr: Faktor 1,1, um 10 % weniger: Faktor 0,9, Reihenfolge beachten |

Technologie: [[GeoGebra: GeoGebra Iterationsliste(Funktion, Startwert, Anzahl).]] [[TI-Nspire: TI-Nspire mit ans.]] [[ClassPad: ClassPad im Menü Zahlenfolgen.]] Oder eine Tabellenkalkulation.

**Typische Fehler:**
• Mit dem Prozentsatz statt mit dem Faktor rechnen (0,2 statt 0,8)
• Die Reihenfolge vertauschen (a · (xₙ + b) statt a · xₙ + b)
• Den festen Summanden vergessen
• Beim zweiten Schritt wieder mit x₀ rechnen""")

A('Selbsttest',['m6-dg-st-2aus5','m6-dg-st-see'])
differenzengleichungen=schritte


v=[{'id':'v-m6-aenderungsraten','m':6,'v':13,'neu':'Fassung 13: Der Tipp für die Matura am Ende ist kürzer. Fassung 12: Zuerst das Zahlenbeispiel, dann ein eigener Schritt „Allgemein“ mit Skizze. Bilder neben dem Text, kürzere Texte, weniger Aufgaben, neue Aufgabe „Von Zahlen zu Buchstaben“, Grenzwert auch durch Kürzen berechnet. Fassung 11: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 10: Formeln in den Merkboxen zentriert in eigener Zeile. Fassung 9: Übung 2 mit einer kurzen Aufgabe mit Parametern (mittlere Änderungsrate von x² zwischen a und b). Fassung 8: Die Sekante bleibt eine Sekante, solange B nicht auf A liegt. Tangente und Limes-Schreibweise kommen erst beim Grenzwert, dort mit verschiebbarem Punkt B. Fassung 7: Präsentation: Die Lösung kommt erst per Klick, die Schreibfläche steht zwischen Frage und Lösung. Fassung 6: Selbsttest mit einer Aufgabe auf Kompensationsprüfungsniveau (Temperatur an einem Sommertag, Teile a bis d). Rechnungen wie 3*4^2 zählen als Antwort. Davor (Fassung 5): Wichtige Ergebnisse stehen in farbigen Merkboxen, Diagramme am PC neben dem Text. Übungen fragen Zwischenschritte ab (f(a), f(b), Δx, Δf), neue Aufgabe mit negativer Änderungsrate.',
   'titel':'Änderungsraten','beschr':'Von der absoluten und relativen Änderung über die mittlere Änderungsrate (Sekante) zur momentanen Änderungsrate (Tangente, Grenzwert). Etwa 60 Minuten.','schritte':aenderungsraten},
  {'id':'v-m6-differenzengleichungen','m':6,'v':3,'neu':'Fassung 3: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 2: Werte als Rechnung x₁, x₂, x₃ angeschrieben, Merkboxen allgemein, Bild zu linear, exponentiell und gemischt, kürzere Texte. Fassung 1: Medikament mit täglicher Einnahme als roter Faden, Gleichgewicht, lineare und exponentielle Modelle, Aufstellen aus dem Text (Fischteich), Animation mit Reglern.',
   'titel':'Differenzengleichungen','beschr':'Schritt für Schritt rechnen (AN 1.4): Eine Patientin nimmt täglich 100 mg, über Nacht wird die Hälfte abgebaut. Differenzengleichung xₙ₊₁ = a · xₙ + b, Änderung pro Schritt, Gleichgewicht („sammelt sich der Wirkstoff an?“), lineare und exponentielle Modelle, Aufstellen aus dem Text (Fischteich, Kredit), mit Technologie. Eine Animation mit Reglern. Etwa 40 Minuten.','schritte':differenzengleichungen},
  {'id':'v-m6-ableitungsregeln','m':6,'v':14,'neu':'Fassung 14: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 13: Der Ausblick am Ende zeigt auf den nächsten Lernpfad „Mit der Ableitung arbeiten“. Der Tipp für die Matura am Ende ist kürzer. Fassung 12: Kürzer und klarer gegliedert, zuerst das Zahlenbeispiel, dann die allgemeine Regel, Bilder neben dem Text, weniger Aufgaben. Die Regel für f(k · x) steht kurz nach eˣ, sin und cos, die Begründung mit dem Video ist für Interessierte. Neuer Schritt zu höheren Ableitungen mit der Beschleunigung. Fassung 11: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 10: Porträt von Leonhard Euler bei eˣ. Fassung 9: Die Regeln stehen in den Merkboxen zentriert in eigener Zeile. Fassung 8: Neue Folien „Die Ableitung von f(k · x)“ (Video vom Auto, doppelt so schnell) und „eˣ, sin und cos ableiten“ (mit Tangenten-Werkzeug), Übung 6 mit 5 Aufgaben (auch mit Parametern, Schwingung); Merkbox ergänzt. Damit ist AN 2.1 vollständig. Fassung 7: Neue Übung 4 mit Parametern (freier Fall mit g, a · x² + b · x + c, Steigung 0 bei x² − k · x), Potenzregel auch für die n-te Wurzel, Tangente genauer erklärt (der Graph verläuft entlang der Tangente, nicht das Auto), g ≈ 10 m/s². Fassung 6: Kurz dazu: Potenzregel für Brüche und Wurzeln (negative und gebrochene Hochzahlen) und Ableiten mit Technologie (GeoGebra, TI-Nspire), Übung 4 mit zwei Aufgaben. Fassung 5: Präsentation: Die Lösung kommt erst per Klick, die Schreibfläche steht zwischen Frage und Lösung. Fassung 4: Ableitungen werden als ganzer Term eingetippt (z. B. 3x^2), Rechnungen wie 3*4^2 zählen als Antwort, Selbsttest auf Kompensationsprüfungsniveau (Drohne). Fassung 3: Die Tangente wird als „Weiterfahren mit gleicher Geschwindigkeit“ erklärt, auch live im Werkzeug beim Ziehen von P. Davor (Fassung 2): Merkboxen, gut lesbares Steigungsdreieck, Zwischenschritte in den Übungen.',
   'titel':'Ableitungsregeln','beschr':'Von der Ableitungsfunktion zu den Regeln für Potenzen, Faktoren, Konstanten und Summen, dazu f(k · x), eˣ, sin und cos, kurz auch Brüche, Wurzeln und Ableiten mit Technologie. Mit Auto, fallendem Stein und senkrechtem Wurf. Etwa 70 Minuten.','schritte':ableitungsregeln},
  {'id':'v-m6-ableitung-anwenden','m':6,'v':5,'neu':'Fassung 5: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 4: Kürzer und klarer gegliedert, Tangente zuerst als Zahlenbeispiel, dann allgemein, Bilder neben dem Text, weniger Aufgaben. Fassung 3: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 2: Tangente und lineare Näherung stehen in den Merkboxen zentriert in eigener Zeile.',
   'titel':'Mit der Ableitung arbeiten','beschr':'Die Ableitungsfunktion im Einsatz: momentane Änderungsraten berechnen und deuten, Stellen mit vorgegebener Steigung finden, Tangente und lineare Näherung („was wäre, wenn es gleichmäßig weiterginge?“). Mit Sonnenblume, Kosten, Wasser, Straße und Bakterien, drei Animationen. Etwa 60 Minuten.','schritte':ableitung_anwenden},
  {'id':'v-m6-graphisch-ableiten','m':6,'v':4,'neu':'Fassung 4: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 3: Die typischen Fehler stehen jetzt in der Zusammenfassung. Fassung 2: Skizzieren von f′ in fünf Schritten (zuerst den Grad überlegen), neue Schritte mit der graphischen Ableitungstabelle und den besonderen Stellen von f und f′, Bilder neben dem Text, neue Aufgaben zum Zuordnen von Graphen.',
   'titel':'Graphisch ableiten','beschr':'Den Graphen von f′ aus dem Graphen von f skizzieren und umgekehrt vom Graphen von f′ auf f schließen: Monotonie, Hoch-, Tief- und Sattelpunkte, Wendestellen. Graphen zuordnen wie bei der Matura. Mit zwei Wanderungen und einem Freibad, drei Animationen (eine zum Selbstzeichnen). Etwa 60 Minuten.','schritte':graphisch_ableiten},
  {'id':'v-m6-kurvendiskussion','m':6,'v':12,'neu':'Fassung 12: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 11: Klarer gegliedert: Monotonie mit Hoch- und Tiefpunkten und Krümmung mit Wendepunkten jeweils in einer Merkbox, danach das Rechenbeispiel, Hoch- und Tiefpunkte gleich mit f″ und Smiley-Trick, Krümmung nur mit dem Bild der Straße, Bildtabelle zu den Vorzeichen von f′ und f″ mit progressivem und degressivem Wachstum, NEW-Trick mit f, f′ und f″ in einem eigenen Schritt und in der Animation, neue Aufgaben Straßenbahn und Rückhaltebecken statt zweier Kostenaufgaben, Technologie in einer Tabelle, Bilder neben dem Text, kürzer. Fassung 10: Bilder und Animationen neben dem Text, kürzere Texte. Fassung 9: Bedingungen für Monotonie, Krümmung und Hoch- oder Tiefpunkt in den Merkboxen zentriert in eigener Zeile. Fassung 8: Hoch- oder Tiefpunkt mit der zweiten Ableitung jetzt auf der Auto-Folie (Beispiel x³ − 3x, Merkbox). Fassung 7: Monotonie- und Krümmungsbereiche in Intervallschreibweise, nach dem Abspielen auch in den Animationen; Randstellen gehören zu beiden Intervallen. Fassung 6: Übung 3 nebenbei mit weiteren Kostenbegriffen: Fixkosten, variable Kosten, Stückkosten und Gewinn = Erlös − Kosten (neue Aufgabe Mosterei, Stückkosten auch bei der Kostenkehre). Fassung 5: Die Funktionsterme E(t), E′(t) und E″(t) stehen auf den Rechenfolien. Auf der Folie „Wendepunkte“ zeigt ein Graph den Sattelpunkt von x³. Die Monotonie-Animation kann den Graphen von E′ einblenden (Nullstellen von E′ bei den Extremstellen), die Krümmungs-Animation den Graphen von E″ (Nullstelle bei der Wendestelle). Fassung 4: Kosten mit einer Menge ohne Lücken (Kieswerk, x in Tonnen; Übungen in Litern bzw. ME und GE, Selbsttest Farbmanufaktur), weil Stückzahlen keine durchgehende Funktion ergeben. Fassung 3: Neue Folie „Kosten: degressiv oder progressiv?“ (Kieswerk, x in Tonnen: Grenzkosten mit dem Tangenten-Werkzeug, Kostenkehre = Wendepunkt, Auto auf der Kostenstraße) und „Übung 3: Kosten“ mit drei leichten Aufgaben. Davor Fassung 2: Monotonie mit Animation: Ein Tangentenstück läuft am Graphen entlang (grün steigt, rot fällt), darunter entsteht die Vorzeichenleiste von E′. Knopf „Losfahren“ und Regler der Auto-Animation stehen jetzt gleich unter dem Bild, das Auto lässt sich auch ziehen. Technologie zuerst im CAS-Fenster (GeoGebra Löse(f\'(t) = 0, t) und Löse(f\'\'(t) = 0, t), TI-Nspire solve), Extremum(f) und Wendepunkt(f) nur als Schnelltrick zum Kontrollieren. Beschriftungen in den Grafiken weichen dem Graphen aus.',
   'titel':'Kurvendiskussion','beschr':'Monotonie, Hoch- und Tiefpunkte, Links- und Rechtskrümmung und Wendepunkte mit f′ und f″ berechnen und deuten. Roter Faden Grippewelle („die Welle ist gebrochen“), degressive und progressive Kosten mit Kostenkehre, zwei Animationen (Auto auf der Straße mit Lenkrad und Smiley-Trick, Kurvendiskussion mit Reglern). Etwa 70 Minuten.','schritte':kurvendiskussion},
  {'id':'v-m6-funktionen-aufsuchen','m':6,'v':5,'neu':'Fassung 5: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 4: Beim Einsetzen von Punkten steht jetzt überall dieselbe Gleichungskette, zum Beispiel I: K(6) = k · 6 + d = 2,5. Das Beispiel mit dem Bus (indirekt proportional) ist jetzt eine Aufgabe im Übungspaket, der Lernpfad hat 14 Schritte. TI-Nspire-Befehle mit geschwungenen Klammern. Fassung 3: Klarer gegliedert, jedes Beispiel in einem eigenen Schritt, Einsetzen und Ausrechnen in getrennten Schritten, Bildtabelle zur Symmetrie, Bilder neben dem Text, weniger Aufgaben.',
   'neu':'Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken.',
   'titel':'Aufsuchen von Funktionen','beschr':'Parameter aus Informationen bestimmen: vom leichten Einstieg mit direkter Proportionalität (8 kg Äpfel kosten 10 €) über k · √x, c : x, lineare und Exponentialfunktionen bis zu Symmetrie (Folientunnel) und Bedingungen mit der Ableitung (Skaterampe). Gleichungssysteme mit Technologie, zwei Animationen (Parameter einstellen, Bedingungen einschalten). Etwa 70 Minuten.','schritte':funktionen_aufsuchen},
  {'id':'v-m6-zufallsvariable','m':6,'v':6,'neu':'Fassung 6: Wahrscheinlichkeitsfunktion als allgemeine Tabelle und Stabdiagramm in der Merkbox, Glücksrad als Bild, Bilder neben dem Text, kürzer. Fassung 5: Allgemeine Regeln in eigenen Schritten, Gleichungssysteme genau untereinander, Bilder neben dem Text, kürzer. Fassung 4: Verteilungstabellen mit Summenspalte (immer 1), Klemmbaustein landet am häufigsten auf den Noppen. Fassung 3: Klemmbaustein statt Reißnagel, Gesetz der großen Zahlen wie im M5-Lernpfad „Grundbegriffe der Wahrscheinlichkeit“. Fassung 2: Schritt für Schritt neu aufgebaut. Zufallsvariable und Wertemenge zuerst an einem Würfel, die Verteilung am Glücksrad, immer mit Tabelle und Summencheck. Dann zwei Würfel (Raster mit rotem und blauem Würfel, Verteilungstabelle), mehrere Werte addieren und erst zum Schluss das Gegenereignis. Neue Übungen.',
   'titel':'Zufallsvariable und Wahrscheinlichkeitsfunktion','beschr':'Vom Würfeln zur Wahrscheinlichkeitsfunktion, Schritt für Schritt: relative Häufigkeit und Gesetz der großen Zahlen (Simulation im Zeitraffer), Zufallsvariable und Wertemenge an einem Würfel, Wahrscheinlichkeitsfunktion am Glücksrad mit Tabelle und Stabdiagramm. Dann die Augensumme zweier Würfel, mehrere Werte addieren und das Gegenereignis, auch in Worten. Etwa 60 Minuten.','schritte':zufallsvariable},
  {'id':'v-m6-erwartungswert','m':6,'v':6,'neu':'Fassung 6: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 5: Erwartungswert und Mittelwert klar getrennt, erwartete Anzahlen neben einer echten Simulation, Reingewinn = Auszahlung minus Einsatz, Varianz direkt mit der Formel, Glücksrad A und B in zwei Spalten, Technologie in einem eigenen Schritt, kürzer. Fassung 4: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 3: Verteilungstabellen mit Summenspalte (immer 1). Fassung 2: Verteilungen als Tabelle, beim Erwartungswert die Rechnung mit 600 Drehungen und wie sie sich zur Formel kürzt. Streuung zweispaltig (Glücksrad A links, B rechts, je eigene Simulation), danach Varianz und Standardabweichung mit Tabelle der Abstände; μ und σ werden in Worten eingeführt. Formeln in den Merkboxen zentriert.',
   'titel':'Erwartungswert, Varianz und Standardabweichung','beschr':'Glücksrad am Schulfest: Erwartungswert aus den erwarteten Anzahlen bei 600 Drehungen, seine Bedeutung auf lange Sicht (Simulation), faire Spiele auch mit Parameter, Varianz und Standardabweichung als Maß der Streuung (Glücksrad A gegen B), Berechnung mit Technologie. Etwa 45 Minuten.','schritte':erwartungswert},
  {'id':'v-m6-kombinatorik','m':6,'v':4,'neu':'Fassung 4: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 3: Kürzere Texte, Bilder und Simulationen neben dem Text. Fassung 2: Formeln in den Merkboxen zentriert in eigener Zeile.',
   'titel':'Kombinatorik: Fakultät und Binomialkoeffizient','beschr':'Zählen, ohne aufzulisten: Reihenfolgen mit der Fakultät, Auswahlen mit dem Binomialkoeffizienten (Simulation: jedes Team kommt k!-mal vor), Symmetrie (auswählen heißt weglassen), Lotto 6 aus 45 mit Mini-Lotto-Simulation, Plätze auswählen als Vorbereitung auf die Binomialverteilung. Mit n! und nCr am Rechner. Etwa 40 Minuten.','schritte':kombinatorik},
  {'id':'v-m6-binomialverteilung','m':6,'v':6,'neu':'Fassung 6: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 5: Baumdiagramme mit grünen und roten Ästen, Wahrscheinlichkeitsrechner von GeoGebra, bei „Wie oft“-Aufgaben die Rechnung von Hand und mit Technologie nebeneinander, Merkboxen allgemein ohne Beispielzahlen, Bilder und Simulationen neben dem Text, kürzer. Fassung 4: Porträt von Jakob Bernoulli. Fassung 3: Verteilungstabellen mit Summenzeile (immer 1). Fassung 2: „Produktsatz“ heißt jetzt wie im Grundkompetenzkatalog „Multiplikationsregel“. Fassung 1: Ben wirft Freiwürfe mit 60 % Trefferquote. Simulation, unvollständiger Baum mit Multiplikationsregel, Bernoulli-Formel Schritt für Schritt, Verteilung, Gegenereignis, „Wie oft“-Aufgaben, Erwartungswert und Standardabweichung, mit und ohne Zurücklegen.',
   'titel':'Binomialverteilung','beschr':'Ben wirft Serien von 10 Freiwürfen mit Trefferquote 60 % (Basketball-Simulation): unvollständiger Baum und Multiplikationsregel (10 Treffer, 9 Treffer, 8 Treffer), Bernoulli-Formel, ganze Verteilung als Tabelle und Stabdiagramm mit Simulation vieler Serien, höchstens und mindestens mit dem Gegenereignis, „Wie oft muss Ben werfen?“ (Mindestanzahl mit Logarithmus), Erwartungswert n · p und Standardabweichung, wann X binomialverteilt ist (mit und ohne Zurücklegen). Mit den Befehlen für GeoGebra, TI-Nspire und ClassPad. Etwa 50 Minuten.','schritte':binomialverteilung}]
import pathlib
import mathe_pfade_m5  # M5: Elementare Wahrscheinlichkeitsrechnung (26.12.2026)
v = mathe_pfade_m5.PFADE + v
import mathe_pfade_m4  # M4: Vektoren und Geraden in 2D (26.12.2026)
v = mathe_pfade_m4.PFADE + v
import mathe_pfade_m3  # M3: Quadratische Gleichungen (26.12.2026)
v = mathe_pfade_m3.PFADE + v
import mathe_pfade_m2  # M2: Potenzen bis Kreis und Körper (28.12.2026)
v = mathe_pfade_m2.PFADE + v
import mathe_pfade_m1  # M1: Aufwärmen, Rechnen mit ganzen Zahlen (27.12.2026)
v = mathe_pfade_m1.PFADE + v
import mathe_pfade_m7  # M7: Integralrechnung (Stammfunktion, …)
v += mathe_pfade_m7.PFADE
import mathe_pfade_m8  # M8: 14 kompakte Matura-Lernpfade und die passenden Hausübungen (Übungspakete)
v += mathe_pfade_m8.PFADE
# M6: Aufgabenpakete (Hausübung für etwa eine Woche) zu jedem Lernpfad, Johannes 25.12.2026, 17:05
PKV_M6 = 1
PKNEU_M6 = 'Fassung 1: Hausübung für etwa eine Woche, ein, zwei leichte Aufgaben, dann viele auf Maturaniveau.'
PAKETE_M6 = []
for _kurz, _titel, _ids in [
  ('aenderungsraten', 'Änderungsraten', ['m6-pk-ae-tank', 'm6-ae-bevoelkerung', 'm6-pk-ae-ballon', 'm6-pk-ae-zuord', 'm6-pk-ae-graph', 'm6-pk-ae-luecke', 'm6-pk-ae-param', 'm6-pk-ae-woelfe', 'm6-pk-ae-param-t2']),
  ('differenzengleichungen', 'Differenzengleichungen', ['m6-pk-dg-werte', 'm6-pk-dg-messwerte', 'm6-pk-dg-2aus5', 'm6-pk-dg-zuord', 'm6-pk-dg-tee', 'm6-pk-dg-hirsche', 'm6-pk-dg-kredit']),
  ('ableitungsregeln', 'Ableitungsregeln', ['m6-pk-ar-ableiten', 'm6-pk-ar-wert', 'm6-pk-ar-2aus5', 'm6-pk-ar-zuord', 'm6-pk-ar-sin', 'm6-pk-ar-luecke', 'm6-pk-ar-bruch', 'm6-pk-ar-ski', 'm6-pk-ar-efkt']),
  ('ableitung-anwenden', 'Mit der Ableitung arbeiten', ['m6-d-tangente', 'm6-w-deuten', 'm6-pk-aa-teich', 'm6-pk-aa-stelle', 'm6-pk-aa-tangente', 'm6-pk-aa-naeherung', 'm6-pk-aa-k', 'm6-pk-aa-getraenk', 'm6-pk-aa-param']),
  ('graphisch-ableiten', 'Graphisch ableiten', ['m6-pk-ga-luecke', 'm6-pk-ga-ablesen', 'm6-d-fstrich-graph', 'm6-pk-ga-zuord', 'm6-pk-ga-zuord-exp', 'm6-pk-ga-2aus5', 'm6-pk-ga-wende', 'm6-pk-ga-gleich', 'm6-pk-ga-stausee']),
  ('kurvendiskussion', 'Kurvendiskussion', ['m6-d-kruemmung', 'm6-d-hochpunkt', 'm6-pk-kd-2aus5', 'm6-pk-kd-zuord', 'm6-pk-kd-param', 'm6-pk-kd-x4', 'm6-pk-kd-blutzucker', 'm6-pk-kd-kosten', 'm6-pk-kd-skipiste', 'm6-pk-kd-param-t2']),
  ('funktionen-aufsuchen', 'Aufsuchen von Funktionen', ['m6-pk-af-prop', 'm6-pk-af-bus', 'm6-pk-af-handwerker', 'm6-pk-af-gewitter', 'm6-pk-af-bakterien', 'm6-pk-af-symm', 'm6-pk-af-zuord', 'm6-pk-af-erloes', 'm6-pk-af-radweg', 'm6-pk-af-t2']),
  ('zufallsvariable', 'Zufallsvariable und Wahrscheinlichkeitsfunktion', ['m6-pk-zv-muenzen', 'm6-v-stab', 'm6-pk-zv-wuerfel123', 'm6-pk-zv-2aus5', 'm6-pk-zv-zuord', 'm6-pk-zv-luecke', 'm6-pk-zv-werte', 'm6-pk-zv-wuerfeln', 'm6-pk-zv-rad']),
  ('erwartungswert', 'Erwartungswert, Varianz und Standardabweichung', ['m6-v-fair', 'm6-v-erwartung', 'm6-v-wuerfel-2aus5', 'm6-pk-ew-spielwuerfel', 'm6-pk-ew-transform', 'm6-pk-ew-sigma', 'm6-pk-ew-fair', 'm6-pk-ew-quiz', 'm6-pk-ew-lotterie']),
  ('kombinatorik', 'Kombinatorik: Fakultät und Binomialkoeffizient', ['m6-f-kuerzen', 'm6-f-auswahl', 'm6-f-team', 'm6-pk-kb-zuord', 'm6-pk-kb-2aus5', 'm6-pk-kb-lotto', 'm6-pk-kb-fuenf', 'm6-pk-kb-antwort', 'm6-pk-kb-pizza']),
  ('binomialverteilung', 'Binomialverteilung', ['m6-b-genau', 'm6-b-mindestens', 'm6-pk-bv-1aus5', 'm6-pk-bv-2aus5', 'm6-pk-bv-zuord', 'm6-pk-bv-luecke', 'm6-pk-bv-retour', 'm6-pk-bv-kino2', 'm6-pk-bv-param'])]:
    PAKETE_M6.append({'id': 'pk-m6-' + _kurz, 'm': 6, 'v': PKV_M6 + (_kurz in ('graphisch-ableiten', 'funktionen-aufsuchen', 'binomialverteilung')) + (_kurz == 'funktionen-aufsuchen'), 'neu': {'graphisch-ableiten': 'Fassung 2: Neue Zuordnungsaufgabe zu Exponentialfunktionen. ', 'funktionen-aufsuchen': 'Fassung 3: Neue Aufgabe „Busfahrt“ (bisher eine Folie im Lernpfad). Fassung 2: Gleichungssysteme werden mit Technologie gelöst. ', 'binomialverteilung': 'Fassung 2: „Kinogutscheine“ fragt im letzten Teil nach 90 % statt 95 %, damit die Zahlen nicht dieselben sind wie im Lernpfad. '}.get(_kurz, '') + PKNEU_M6, 'titel': 'Übung: ' + _titel,
                      'beschr': 'Passt zum Lernpfad „' + _titel + '“. Hausübung für etwa eine Woche: ein, zwei leichte Aufgaben zum Einstieg, '
                                'dann Typ 1 und Typ 2 auf Maturaniveau, auch nach Kompensationsprüfungen und mit reduziertem Kontext.', 'aufgaben': _ids})
# M7: Aufgabenpakete zu jedem Lernpfad, Johannes 25.12.2026, 23:03 („jeder von uns erstellte Lernpfad ein passendes Übungspaket“),
# 23:04: zu „Stetige Zufallsvariablen“ kürzer, zu „Normalverteilung“ größer
PKV_M7 = 1
PKNEU_M7 = 'Fassung 1: Hausübung für etwa eine Woche, ein, zwei leichte Aufgaben, dann Typ 1 und Typ 2 auf Maturaniveau.'
_STD = 'Hausübung für etwa eine Woche: ein, zwei leichte Aufgaben zum Einstieg, dann Typ 1 und Typ 2 auf Maturaniveau'
# Aufgaben, die aus dem Lernpfad ins Paket gewandert sind (Johannes 30.12.2026, 21:28: „Wähle die wichtigsten aus … und gib die anderen in Übung/Schularbeit“)
PKNEU2_M7 = {'aenderungsraten': 'Fassung 2: Neuer Name, vier Aufgaben aus dem Lernpfad kommen dazu. ',
              **{k: 'Fassung 2: Zwei Aufgaben aus dem Lernpfad kommen dazu. ' for k in ('bestimmtes-integral', 'numerisch', 'stetige-zv', 'normalverteilung')},
              **{k: 'Fassung 2: Drei Aufgaben aus dem Lernpfad kommen dazu. ' for k in ('stammfunktion', 'wegintegrale')},
              **{k: 'Fassung 2: Vier Aufgaben aus dem Lernpfad kommen dazu. ' for k in ('integrationsregeln', 'flaechenberechnung', 'volumsintegrale')}}
# Johannes 2.1.2027: gesuchte Parameter einer Dichtefunktion und gesuchtes μ oder σ stehen nicht im Katalog, die Aufgaben bleiben nur in der Aufgabenbank
PKNEU3_M7 = {'stetige-zv': 'Fassung 3: Ohne die Aufgaben mit gesuchtem Parameter, dafür eine Typ-2-Aufgabe mit gegebener Dichtefunktion. ',
              'normalverteilung': 'Fassung 3: Ohne die Aufgabe mit gesuchtem μ oder σ. '}
# Kleine Punkte aus der Durchsicht vom 2.1.2027
PKNEU4_M7 = {'integrationsregeln': 'Fassung 3: „Richtig integriert?“ hat neue falsche Antworten. Die zwei Typ-2-Aufgaben mit bestimmtem Integral stehen jetzt in den Paketen „Bestimmtes Integral“ und „Wegintegrale“, dafür gibt es eine Typ-2-Aufgabe nur mit Stammfunktionen. ',
              'bestimmtes-integral': 'Fassung 3: „Parabel mit Parameter“ fragt im zweiten Teil nach einem Wert, den man nicht aus der Symmetrie abliest. Neu dabei ist „Exponentialfunktion mit Parameter“. ',
              'wegintegrale': 'Fassung 3: Neu dabei ist die Typ-2-Aufgabe „Tunnelbohrmaschine“. '}
PAKETE_M7 = []
for _kurz, _titel, _zus, _ids in [
  ('stammfunktion', 'Stammfunktion und unbestimmtes Integral', _STD + ', auch mit Anfangsbedingung und reduziertem Kontext.',
   ['m7-pk-sf-finden', 'm7-sf-erkennen', 'm7-sf-param2', 'm7-sf-st-zuord', 'm7-pk-sf-1aus5', 'm7-pk-sf-2aus5', 'm7-pk-sf-zuord', 'm7-pk-sf-luecke', 'm7-pk-sf-bedingung', 'm7-sf-st-speicher', 'm7-pk-sf-param']),
  ('integrationsregeln', 'Integrationsregeln', _STD + ', auch mit reduziertem Kontext.',
   ['m7-pk-ir-finden', 'm7-ir-summen', 'm7-ir-2aus5', 'm7-ir-sinpunkt', 'm7-ir-kx-param', 'm7-pk-ir-1aus5', 'm7-pk-ir-2aus5', 'm7-pk-ir-zuord', 'm7-pk-ir-luecke', 'm7-pk-ir-umformen', 'm7-pk-ir-param2']),
  ('bestimmtes-integral', 'Bestimmtes Integral', _STD + ', auch nach einer Kompensationsprüfung und mit reduziertem Kontext.',
   ['m-i-berechnen', 'm7-bi-regeln', 'm7-bi-st-param', 'm7-pk-bi-rechnen', 'm7-pk-bi-2aus5', 'm7-pk-bi-zuord', 'm7-pk-bi-luecke', 'm7-pk-bi-param', 'm7-pk-bi-keller', 'm7-pk-ir-param', 'm7-pk-bi-param-t2b']),
  ('flaechenberechnung', 'Flächenberechnung', _STD + ', auch nach einer Kompensationsprüfung und mit reduziertem Kontext.',
   ['m7-pk-fb-leicht', 'm7-bi-negativ', 'm7-bi-st-2aus5', 'm7-bi-param2', 'm7-fb-drei', 'm7-pk-bi-1aus5', 'm7-pk-fb-1aus5', 'm7-pk-fb-2aus5', 'm7-pk-fb-zuord', 'm7-pk-fb-luecke', 'm7-pk-fb-zwei', 'm7-pk-fb-logo', 'm7-pk-fb-param']),
  ('wegintegrale', 'Wegintegrale', _STD + ', auch nach einer Kompensationsprüfung und mit reduziertem Kontext.',
   ['m7-pk-wi-leicht', 'm7-wi-ausdruck', 'm7-wi-bedeutung', 'm7-wi-aufzug', 'm7-pk-wi-1aus5', 'm7-pk-wi-2aus5', 'm7-pk-wi-zuord', 'm7-pk-wi-luecke', 'm7-pk-wi-anfahren', 'm7-pk-wi-skikurs', 'm7-pk-ir-tunnel', 'm7-pk-wi-param']),
  ('volumsintegrale', 'Volumsintegrale', _STD + ', auch nach einer Kompensationsprüfung und mit reduziertem Kontext.',
   ['m7-pk-vi-leicht', 'm7-vi-trog', 'm7-vi-ausdruck', 'm7-vi-nullst', 'm7-vi-fass', 'm7-pk-vi-1aus5', 'm7-pk-vi-2aus5', 'm7-pk-vi-zuord', 'm7-pk-vi-luecke', 'm7-pk-vi-param', 'm7-pk-vi-vase', 'm7-pk-vi-param-t2']),
  ('aenderungsraten', 'Weitere Anwendungen des Integrals', _STD + ', auch nach einer Kompensationsprüfung und mit reduziertem Kontext.',
   ['m7-pk-ra-leicht', 'm7-ra-laden', 'm7-ra-feder', 'm7-ra-baum', 'm7-ra-speicher', 'm7-pk-ra-1aus5', 'm7-pk-ra-2aus5', 'm7-pk-ra-zuord', 'm7-pk-ra-luecke', 'm7-pk-ra-seilzug', 'm7-pk-ra-herz', 'm7-pk-ra-param']),
  ('numerisch', 'Numerisches Integrieren', _STD + ', mit Messwerten und reduziertem Kontext.',
   ['m7-pk-ni-leicht', 'm7-ni-aussage', 'm7-ni-schreibweise', 'm7-pk-ni-1aus5', 'm7-pk-ni-2aus5', 'm7-ni-st-zuord', 'm7-pk-ni-luecke', 'm7-pk-ni-zisterne', 'm7-pk-ni-regen', 'm7-pk-ni-param']),
  ('stetige-zv', 'Stetige Zufallsvariablen', 'Kurze Hausübung: eine leichte Aufgabe zum Einstieg, dann Typ 1 und eine Typ-2-Aufgabe mit reduziertem Kontext.',
   ['m-sz-luecke', 'm7-sz-stetig', 'm7-sz-dichte', 'm7-pk-sz-bus', 'm7-pk-sz-1aus5', 'm7-pk-sz-2aus5', 'm7-pk-sz-dichte-t2']),
  ('normalverteilung', 'Normalverteilung', 'Größere Hausübung für etwa eine Woche: zwei leichte Aufgaben zum Einstieg (Glockenkurven, σ-Regeln), dann Typ 1 und Typ 2 auf Maturaniveau mit Technologie, Quantilen und symmetrischen Bereichen.',
   ['m-nv-graph', 'm7-nv-eigenschaft', 'm7-pk-nv-naegel', 'm7-pk-nv-1aus5', 'm7-pk-nv-2aus5', 'm7-pk-nv-zuord', 'm7-pk-nv-luecke', 'm7-pk-nv-technik', 'm7-pk-nv-quantil', 'm7-nv-intervall', 'm7-pk-nv-reaktion'])]:
    PAKETE_M7.append({'id': 'pk-m7-' + _kurz, 'm': 7, 'v': PKV_M7 + (_kurz in PKNEU2_M7) + (_kurz in PKNEU3_M7) + (_kurz in PKNEU4_M7), 'neu': PKNEU4_M7.get(_kurz, '') + PKNEU3_M7.get(_kurz, '') + PKNEU2_M7.get(_kurz, '') + PKNEU_M7, 'titel': 'Übung: ' + _titel,
                      'beschr': 'Passt zum Lernpfad „' + _titel + '“. ' + _zus, 'aufgaben': _ids})
# ---------------------------------------------------------------------------
# Themengebiete im Kurs (Johannes, 2.1.2027): Am Abendgymnasium stehen Lernpfade und Aufgabenpakete unter wenigen gemeinsamen
# Überschriften, in der Reihenfolge des Unterrichts („müssen nicht immer drei sein ... aber inhaltlich sinnvoll zusammengefasst“).
# M7: Integralrechnung hintereinander (Grundlagen, dann Anwendungen), die Normalverteilung zuletzt (Johannes 13:54).
# Die feinen Themen (th) der Aufgaben bleiben für Aufgabenbank, Schularbeit, Lernstand und die Themenwahl beim Anlegen eines Kurses.
# Module ohne Eintrag (M4, M5, M8) zeigen wie bisher die Kursthemen. Neue Lernpfade hier eintragen; ohne Eintrag gilt die
# Gruppe, in der die anderen Lernpfade mit demselben Thema stehen. Ausgewertet in tools/kurs.js (lzGr), eingebaut von tools/build_mathe.py.
# ---------------------------------------------------------------------------
GRUPPEN = {
    1: [('Zahlen und Rechnen', ['ganz', 'bruch', 'mengen', 'prozent']),
        ('Terme und Gleichungen', ['terme', 'gleichungen', 'textaufgaben']),
        ('Geometrische Figuren', ['winkel', 'flaechen'])],
    2: [('Potenzen, Wurzeln und Zahlen', ['potenzen', 'zehner', 'wurzeln', 'reell']),
        ('Formeln und Ungleichungen', ['binome', 'formeln', 'ungleichungen']),
        ('Pythagoras, Kreis und Körper', ['pythagoras', 'kreis'])],
    3: [('Quadratische Gleichungen', ['qg-sonder', 'qg-formel', 'qg-faelle', 'qg-beweis', 'qg-extra']),
        ('Lineare Funktionen', ['fkt-grund', 'lf-kd', 'lf-modelle']),
        ('Quadratische Funktionen und Potenzfunktionen', ['qf-graph', 'qf-null', 'ip', 'pot']),
        ('Trigonometrie', ['tr-grund', 'tr-anw', 'tr-ek', 'tr-extra'])],
    6: [('Differentialrechnung, Grundlagen', ['aenderungsraten', 'differenzengleichungen', 'ableitungsregeln', 'ableitung-anwenden', 'graphisch-ableiten']),
        ('Differentialrechnung, Anwendungen', ['kurvendiskussion', 'funktionen-aufsuchen']),
        ('Zufallsvariablen und Binomialverteilung', ['zufallsvariable', 'erwartungswert', 'kombinatorik', 'binomialverteilung'])],
    7: [('Integralrechnung, Grundlagen', ['stammfunktion', 'integrationsregeln', 'bestimmtes-integral']),
        ('Integralrechnung, Anwendungen', ['flaechenberechnung', 'wegintegrale', 'volumsintegrale', 'aenderungsraten', 'numerisch']),
        ('Stetige Zufallsvariablen und Normalverteilung', ['stetige-zv', 'normalverteilung'])],
}
_PK_ALLE = mathe_pfade_m8.PAKETE + mathe_pfade_m1.PAKETE + mathe_pfade_m2.PAKETE + mathe_pfade_m3.PAKETE + mathe_pfade_m4.PAKETE + mathe_pfade_m5.PAKETE + PAKETE_M6 + PAKETE_M7
_gr = {'m%d-%s' % (_m, _k): _name for _m, _L in GRUPPEN.items() for _name, _ks in _L for _k in _ks}
for _x in v + _PK_ALLE:
    _key = _x['id'].split('-', 1)[1]
    if _key in _gr: _x['gruppe'] = _gr[_key]
    elif _x['m'] in GRUPPEN and _x['id'].startswith('v-'): print('Hinweis: ohne Themengebiet in GRUPPEN:', _x['id'])
_fehlt = set(_gr) - {_x['id'].split('-', 1)[1] for _x in v}
assert not _fehlt, _fehlt
pathlib.Path(__file__).with_name('mathe_gruppen.js').write_text('/* Themengebiete im Kurs je Modul, in der Reihenfolge der Anzeige. Nicht von Hand ändern: erzeugt von tools/mathe_pfade_gen.py */\n' + json.dumps({str(_m): [_n for _n, _ in _L] for _m, _L in GRUPPEN.items()}, ensure_ascii=False) + '\n', encoding='utf-8')
pathlib.Path(__file__).with_name('mathe_pakete.js').write_text(json.dumps(_PK_ALLE, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
ziel = pathlib.Path(__file__).with_name('mathe_pfade.js')
ziel.write_text('/* Fertige Lernpfade (Vorlagen) für Mathematik. Nicht von Hand ändern: erzeugt von tools/mathe_pfade_gen.py */\n'+json.dumps(v,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
print('ok', len(aenderungsraten), len(ableitungsregeln), len(ableitung_anwenden))
