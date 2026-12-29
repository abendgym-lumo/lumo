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

Die momentane Änderungsrate ist die Grundidee der Differenzialrechnung. Am Ende prüfst du mit einem Selbsttest im Maturaformat, ob du alles verstanden hast.""")

T('Absolute und relative Änderung',"""Ein Monatsticket kostete bisher 40 €. Jetzt kostet es 50 €.

**Frage 1: Um wie viel Euro ist das Ticket teurer geworden?**

[[Klick]]

50 € − 40 € = 10 €
Das ist die **absolute Änderung**. Sie hat dieselbe Einheit wie die Größe selbst, hier Euro.

**Frage 2: Um wie viel Prozent ist das Ticket teurer geworden?**

[[Klick]]

Dazu vergleichst du die 10 € mit dem alten Preis: [[10 € | 40 €]] = 0,25 = 25 %
Das ist die **relative Änderung**. Sie hat keine Einheit, meist gibt man sie in Prozent an.

> **Absolute und relative Änderung**
> ~ absolute Änderung = neuer Wert − alter Wert
> Die absolute Änderung hat dieselbe Einheit wie die Größe, hier €.
> ~ relative Änderung = [[neuer Wert − alter Wert | alter Wert]]
> Die relative Änderung hat keine Einheit, meist gibt man sie in % an.

**Warum braucht man beide?**

[[Klick]]

10 € mehr sind bei einem Ticket um 40 € viel. Bei einer Jahreskarte um 400 € wären es nur [[10 € | 400 €]] = 2,5 %. Die relative Änderung macht Änderungen vergleichbar.

**Und umgekehrt?** Das Ticket wird wieder billiger, von 50 € auf 40 €.

[[Klick]]

| | vorher | nachher | [[+]] absolute Änderung | [[+]] relative Änderung |
| teurer | 40 € | 50 € | +10 € | [[10 | 40]] = +25 % |
| billiger | 50 € | 40 € | −10 € | [[−10 | 50]] = −20 % |

[[Klick]]

Das Minus zeigt die Abnahme. **Aber warum −20 % und nicht −25 %?**

[[Klick]]

Jetzt ist 50 € der Anfangswert. Geteilt wird immer durch den Anfangswert.""")

A('Übung 1: absolut und relativ',['m6-ae-absolut','m6-ae-relativ','m6-ae-luecke'])

g_temp={'x':'Uhrzeit','y':'T in °C','xmin':7,'xmax':13,'xstep':1,'ymin':8,'ymax':20,'ystep':2,
  'kurven':[{'p':[[8,10],[9,11],[10,12],[11,15],[12,18]],'punkte':True},{'name':'Sekante','p':[[7.5,9],[12.5,19]]},{'p':[[8,10],[12,10],[12,18]]}],
  'marken':[{'x':8,'y':10,'t':'(8 | 10)','pos':'ol'},{'x':12,'y':18,'t':'(12 | 18)','pos':'ol'},{'x':10,'y':10,'t':'4 h','pos':'u','punkt':False},{'x':12,'y':14,'t':'8 °C','pos':'r','punkt':False}],
  'unter':'Blau: gemessene Temperatur. Rot: Sekante durch (8 | 10) und (12 | 18). Grün: Steigungsdreieck, 4 h nach rechts und 8 °C nach oben. Die Sekante steigt gleichmäßig um 2 °C pro Stunde.'}
T('Mittlere Änderungsrate (Differenzenquotient)',"""An einem Frühlingstag wird jede Stunde die Temperatur gemessen:

| Uhrzeit | 8 Uhr | 9 Uhr | 10 Uhr | 11 Uhr | 12 Uhr |
| Temperatur in °C | 10 | 11 | 12 | 15 | 18 |

**Frage: Wie schnell ist es zwischen 8 und 12 Uhr wärmer geworden?**

[[Klick]]

„8 °C wärmer“ ist die absolute Änderung. Sie sagt aber nicht, wie schnell das ging: in 4 Stunden oder in 4 Tagen? Darum teilst du durch die vergangene Zeit:
[[18 °C − 10 °C | 12 h − 8 h]] = [[8 °C | 4 h]] = 2 °C pro Stunde

[[Grafik 1]]

**Was heißt „im Mittel“?**

[[Klick]]

In der Tabelle und im Graphen siehst du: Bis 10 Uhr wurde es nur langsam wärmer, danach schnell. Die mittlere Änderungsrate tut so, als wäre es gleichmäßig gegangen. Das zeigt die rote Gerade, die **Sekante**. Ihre Steigung liest du am grünen Steigungsdreieck ab: [[8 °C | 4 h]] = 2 °C pro Stunde.

**Allgemein:** Beschreibt eine Funktion f die Temperatur, dann ist a = 8 der Anfang und b = 12 das Ende des Zeitintervalls. In unserem Beispiel: [[f(12) − f(8) | 12 − 8]] = [[18 − 10 | 4]] = 2

> **Mittlere Änderungsrate (Differenzenquotient)** von f im Intervall [a; b]:
> ~ [[f(b) − f(a) | b − a]]
> Am Graphen: die **Steigung der Sekante** durch (a | f(a)) und (b | f(b)). Einheit: „Einheit von f pro Einheit von x“, hier °C pro Stunde.""",[g_temp])

A('Übung 2: mittlere Änderungsrate',['m6-ae-tabelle','m6-d-mittlere','m6-ae-sekante','m6-ae-abkuehlen','m6-ae-einheit','m6-ae-param'])

g_auto={'x':'t in s','y':'s in m','xmin':0,'xmax':6,'xstep':1,'ymin':0,'ymax':36,'ystep':4,
  'kurven':[{'name':'s','f':'x^2'}],
  'sekante':{'a':3,'b':5,'von':0,'bis':6,'schritt':0.1,'var':'t','fn':'s','ex':'s','ey':'m','er':'m/s','was':'Mittlere Geschwindigkeit im Zeitintervall'},
  'unter':'Blau: der Weg s(t) = t². Rot: die Sekante von A nach B. Zieh den orangen Punkt B nach links und rechts: Sekante, Steigungsdreieck und mittlere Geschwindigkeit ändern sich mit.'}
T('Momentane Änderungsrate: Wie schnell genau jetzt?',"""Ein Auto fährt auf der Autobahn in 2 Stunden 180 km. Im Mittel sind das [[180 km | 2 h]] = 90 km/h.

**Frage: Was zeigt der Tacho genau jetzt, in dem Moment, in dem du hinschaust?**

[[Klick]]

Vielleicht 130 km/h, vielleicht 60 km/h im Baustellenbereich. Die 90 km/h sind eine mittlere Geschwindigkeit für zwei Stunden. Der Tacho zeigt die Geschwindigkeit in einem Augenblick: die **momentane Geschwindigkeit**.

**Kann man die ausrechnen?**

[[Klick]]

Wir schauen uns ein Auto an, das an der Ampel losfährt und dabei immer schneller wird. Gemessen wird der Weg s, den es nach t Sekunden zurückgelegt hat:

| t in s | 0 | 1 | 2 | 3 | 4 | 5 |
| s in m | 0 | 1 | 4 | 9 | 16 | 25 |

Der Weg ist also s(t) = t².

[[Grafik 1]]

**Wie schnell ist das Auto genau 3 Sekunden nach dem Start?**

[[Klick]]

Ein erster Versuch ist die mittlere Geschwindigkeit zwischen 3 s und 5 s:
[[s(5) − s(3) | 5 − 3]] = [[25 m − 9 m | 5 s − 3 s]] = [[16 m | 2 s]] = 8 m/s
Das ist aber ein Durchschnitt über 2 Sekunden, und das Auto wird in dieser Zeit immer schneller. Genau bei 3 s ist es also langsamer als 8 m/s.

**Idee:** Mach das Zeitintervall immer kürzer, also [3; 4], [3; 3,5], [3; 3,1] … Dann wird die mittlere Geschwindigkeit der momentanen immer ähnlicher. Im nächsten Schritt probierst du das selbst aus.""",[g_auto])

A('Übung: Sekante verschieben',['m6-ae-sek-tab','m6-ae-tacho'])

g_tan={'x':'t in s','y':'s in m','xmin':0,'xmax':6,'xstep':1,'ymin':0,'ymax':30,'ystep':5,
  'kurven':[{'name':'s','f':'x^2','von':0,'bis':5.4},{'f':'8*x-15','von':2,'bis':5.5},{'f':'7*x-12','von':2,'bis':5.7},{'f':'6*x-9','von':1.5,'bis':6}],
  'marken':[{'x':3,'y':9,'t':'(3 | 9)','pos':'r'},{'x':5,'y':25,'punkt':True},{'x':4,'y':16,'punkt':True}],
  'unter':'Blau: s(t) = t². Rot gestrichelt: Sekante von 3 s bis 5 s (Steigung 8). Grün gepunktet: Sekante von 3 s bis 4 s (Steigung 7). Lila: Tangente bei t = 3 (Steigung 6). Je näher b an 3 rückt, desto mehr gleicht die Sekante der Tangente.'}
g_grenz={'x':'t in s','y':'s in m','xmin':0,'xmax':6,'xstep':1,'ymin':0,'ymax':36,'ystep':4,
  'kurven':[{'name':'s','f':'x^2'}],
  'sekante':{'a':3,'b':4,'von':0,'bis':6,'schritt':0.1,'var':'t','fn':'s','ab':'v','ex':'s','ey':'m','er':'m/s','was':'Mittlere Geschwindigkeit im Zeitintervall','grenz':True},
  'unter':'Zieh B immer näher an A: Die Sekante dreht sich und ihre Steigung nähert sich 6. Setzt du B genau auf A, zeigt Lumo die Grenzlage: die Tangente, mit dem Limes geschrieben.'}
T('Vom Mittelwert zum Augenblick: der Grenzwert',"""In der Tabelle hast du gesehen: Je kürzer das Zeitintervall, desto näher liegt die mittlere Geschwindigkeit bei 6 m/s.

| Zeitintervall | [3; 5] | [3; 4] | [3; 3,1] | [3; 3,01] | [3; 3,001] |
| mittlere Geschwindigkeit in m/s | [[+]] 8 | [[+]] 7 | [[+]] 6,1 | [[+]] 6,01 | [[+]] 6,001 |

[[Klick]]

Genau 3 Sekunden nach dem Start fährt das Auto also mit **6 m/s**. Das sind 6 · 3,6 = 21,6 km/h. Das zeigt der Tacho in diesem Augenblick.

**Frage: Warum setzt man nicht einfach b = 3 ein?**

[[Klick]]

Dann wäre das Zeitintervall 0 Sekunden lang: [[s(3) − s(3) | 3 − 3]] = [[0 | 0]]. Durch 0 kann man nicht dividieren. Darum lässt man b nur immer näher an 3 heranrücken, ohne dass b gleich 3 wird. Man sagt: b **strebt gegen** 3, kurz b → 3. Die Zahl, der die Ergebnisse dabei immer näher kommen, heißt **Grenzwert** oder **Limes** (lateinisch für Grenze):

v(3) = [[lim b → 3]] [[s(b) − s(3) | b − 3]] = 6 m/s

Gelesen: „Limes für b gegen 3 von s(b) minus s(3) durch b minus 3“.

**Und am Graphen?**

[[Klick]]

Rückt B immer näher an A heran, dreht sich die Sekante. Solange B ≠ A ist, bleibt sie eine Sekante. Ihre Grenzlage ist die **Tangente** im Punkt (3 | 9). Die momentane Geschwindigkeit ist die Steigung dieser Tangente.

[[Grafik 1]]

**Das geht bei jeder Funktion.** Für eine Funktion f an der Stelle a heißt dieser Grenzwert **Differenzialquotient** oder **momentane Änderungsrate**. Man schreibt f′(a), gesprochen „f Strich von a“.

> **Momentane Änderungsrate (Differenzialquotient)** von f an der Stelle a:
> ~ f′⁠(a) = [[lim b → a]] [[f(b) − f(a) | b − a]]
> Am Graphen: die **Steigung der Tangente** im Punkt (a | f(a)).

In der Formelsammlung zur Matura steht dasselbe mit anderen Buchstaben, einmal mit x₁ statt b und einmal mit der Intervalllänge Δx:
f′(x) = [[lim x₁ → x]] [[f(x₁) − f(x) | x₁ − x]]     oder     f′(x) = [[lim Δx → 0]] [[f(x + Δx) − f(x) | Δx]]
Manche Bücher schreiben „Differentialquotient“ mit t. Beides ist richtig.

**Was bedeutet f′(a) im Kontext?**

[[Klick]]

Beim Auto ist s′(3) = 6. Das heißt: Genau 3 Sekunden nach dem Start fährt das Auto mit 6 m/s. Die Einheit ist wie bei der mittleren Änderungsrate „Einheit von f pro Einheit von x“, hier Meter pro Sekunde.

**Geht das auch schneller?**

[[Klick]]

Jedes Mal mit immer kürzeren Intervallen zu rechnen, ist mühsam. Mit den **Ableitungsregeln** bekommst du f′(a) in einer Zeile. Die lernst du im [[Lernpfad: Ableitungsregeln]].""",[g_grenz])

A('Übung 3: momentane Änderungsrate',['m6-ae-tangente-ablesen','m6-ae-fall','m6-ae-limes','m6-ae-mittel-momentan','m6-d-deuten'])

T('Das Wichtigste auf einen Blick',"""> | Begriff | Formel | Frage | Am Graphen |
> | absolute Änderung | f(b) − f(a) | Um wie viel? | Höhenunterschied |
> | relative Änderung | [[f(b) − f(a) | f(a)]] | Um wie viel Prozent? | |
> | mittlere Änderungsrate (Differenzenquotient) | [[f(b) − f(a) | b − a]] | Wie stark im Mittel, z. B. pro Stunde? | Steigung der Sekante |
> | momentane Änderungsrate (Differenzialquotient) | f′(a) = [[lim b → a]] [[f(b) − f(a) | b − a]] | Wie stark genau jetzt? | Steigung der Tangente |

Die absolute Änderung hat die Einheit von f, die relative Änderung hat keine Einheit (meist in %). Beide Änderungsraten haben die Einheit „f pro x“, zum Beispiel °C pro Stunde oder m pro s.

**Tipp für die Matura:** Achte auf die Formulierung. „Um wie viel“ heißt absolute Änderung, „um wie viel Prozent“ heißt relative Änderung, „pro Stunde“ oder „pro Jahr“ heißt Änderungsrate, „zum Zeitpunkt“ heißt momentane Änderungsrate.

**Wie geht es weiter?** Wie man f′(a) schnell berechnet, zeigt der [[Lernpfad: Ableitungsregeln]].""")

A('Selbsttest',['m6-ae-zuord','m6-ae-2aus5','m6-ae-st-temperatur'])

aenderungsraten=schritte

# ================= Lernpfad 2: Ableitungsregeln (M6) =================
schritte=[]
T('Worum geht es?',"""Im [[Lernpfad: Änderungsraten]] hast du ausgerechnet, wie schnell das Auto an der Ampel 3 Sekunden nach dem Start fährt: 6 m/s. Dafür hast du die Sekante immer näher an die Tangente geschoben.

**Frage: Und wie schnell fährt es nach 4 Sekunden? Nach 10 Sekunden? Musst du jedes Mal von vorne anfangen?**

[[Klick]]

Zum Glück nicht. In diesem Lernpfad findest du heraus:
1. Die Ableitung ist selbst eine Funktion: die **Ableitungsfunktion** f′.
2. Für Potenzen wie x², x³ oder x⁵ gibt es eine einfache Regel.
3. Mit drei weiteren Regeln leitest du jede Polynomfunktion in einer Zeile ab.
4. Auch eˣ, sin(x) und cos(x) lassen sich ableiten, mit einer letzten Regel sogar e[[^2x]] oder sin(3x).

Am Ende weißt du zum Beispiel sofort, wie schnell ein fallender Stein nach 2 Sekunden ist.""")

g_tan_auto={'x':'t in s','y':'s in m','xmin':0,'xmax':6,'xstep':1,'ymin':0,'ymax':36,'ystep':4,
  'kurven':[{'name':'s','f':'x^2'}],
  'sekante':{'modus':'tangente','b':3,'von':0,'bis':5,'schritt':0.1,'var':'t','fn':'s','ab':'v','bn':'t','ex':'s','ey':'m','er':'m/s','was':'Momentane Geschwindigkeit',
    'weiter':'Würde das Auto ab t = {p} s mit dieser Geschwindigkeit weiterfahren, also nicht mehr schneller werden, verliefe sein Graph ab P entlang der Tangente: Es käme in jeder Sekunde {m} m weiter.'},
  'unter':'Blau: der Weg s(t) = t². Lila: die Tangente im Punkt P. Grün: das Steigungsdreieck mit Δt (nach rechts) und Δs (nach oben). Zieh P entlang der Kurve.'}
T('Die Ableitungsfunktion',"""**Frage: Wie schnell ist das Auto 1, 2, 3, 4 und 5 Sekunden nach dem Start?**

Das Auto fährt wieder an der Ampel los, sein Weg ist s(t) = t² (s in Metern, t in Sekunden). Die Geschwindigkeit in einem Augenblick ist die Steigung der Tangente. Zieh den Punkt P entlang der Kurve. Lumo zeichnet die Tangente und rechnet ihre Steigung aus.

[[Grafik 1]]

[[Klick]]

Die Steigung liest du am grünen Steigungsdreieck ab: Es geht Δt Sekunden nach rechts und Δs Meter nach oben. Die Geschwindigkeit ist [[Δs | Δt]], zum Beispiel bei t = 2: [[8 m | 2 s]] = 4 m/s.

**Was bedeutet die Tangente?**

[[Klick]]

Würde das Auto ab t = 2 s mit genau dieser Geschwindigkeit weiterfahren, also nicht mehr schneller werden, dann verliefe sein Weg-Zeit-Graph ab P entlang der Tangente: In 2 weiteren Sekunden käme es 8 m weiter, in jeder Sekunde also 4 m. Das sind 4 m/s.

**Achtung:** Die Tangente zeigt nicht, wohin das Auto fährt. Sie liegt im Weg-Zeit-Diagramm. Das Auto fährt die ganze Zeit auf derselben geraden Straße.

**Was fällt dir auf?**

[[Klick]]

Je später, desto steiler die Tangente und desto schneller das Auto. Zu jedem Zeitpunkt t gehört genau eine Geschwindigkeit. Die Geschwindigkeit ist also selbst eine Funktion von t: v(t) = s′(t)

> **Ableitungsfunktion:** f′ gibt für jede Stelle x die Steigung der Tangente an, also die momentane Änderungsrate von f.
> Ist s(t) ein Weg, dann ist die Ableitung die Geschwindigkeit:
> ~ s′⁠(t) = v(t)

Das Berechnen von f′ heißt **Ableiten** oder **Differenzieren**, f′ heißt kurz die **Ableitung**.

Im nächsten Schritt suchst du mit dem Werkzeug die Formel für v(t). Danach machst du dasselbe für x³.""",[g_tan_auto])

A('Übung 1: Muster entdecken',['m6-ar-tan-tab','m6-ar-muster','m6-ar-tan-x3','m6-ar-muster3'])

g_x3={'x':'x','y':'y','xmin':-2.5,'xmax':2.5,'xstep':0.5,'ymin':-16,'ymax':20,'ystep':4,
  'kurven':[{'name':'f','f':'x^3','von':-2.5,'bis':2.5,'at':170},{'name':'f′','f':'3*x^2','von':-2.55,'bis':2.55,'at':185},
            {'f':'3*x-2','von':-0.3,'bis':2.4,'farbe':'#7d3c98','strich':'7 5'}],
  'marken':[{'x':1,'y':1,'t':'','pos':'r'},{'x':1,'y':3,'t':'f′(1) = 3','pos':'ol'},{'x':2,'y':12,'t':'f′(2) = 12','pos':'l'}],
  'unter':'Blau: f(x) = x³. Rot gestrichelt: die Ableitung f′(x) = 3x². Lila: die Tangente an f bei x = 1, sie hat die Steigung 3 = f′(1). Wo f steil ist, ist f′ groß. Bei x = 0 ist die Tangente an f waagrecht, dort ist f′(0) = 0.'}
T('Die Potenzregel',"""In der Übung hast du zwei Muster gefunden:

| f(x) | x² | x³ |
| f′(x) | 2 · x | 3 · x² |

**Frage: Was ist dann wohl die Ableitung von x⁴?**

[[Klick]]

Schau genau hin: Die Hochzahl wandert als Faktor nach vorne, und die neue Hochzahl ist um 1 kleiner. Also ist (x⁴)′ = 4 · x³.

> **Potenzregel**
> ~ f(x) = xⁿ    → f′⁠(x) = n · xⁿ⁻¹
> Hochzahl als Faktor nach vorne, neue Hochzahl um 1 kleiner. Beispiel: (x⁴)′ = 4x³

[[Grafik 1]]

Im Bild siehst du f und f′ gemeinsam. Die rote Kurve zeigt an jeder Stelle, wie steil die blaue ist.

In der Formelsammlung zur Matura heißt die Hochzahl q statt n. Die Regel gilt dort auch für Hochzahlen wie −1 oder ½. Wie das geht, kommt nach Übung 3.

| f(x) | x⁵ | x¹⁰ | x² | x |
| f′(x) | [[+]] 5x⁴ | [[+]] 10x⁹ | [[+]] 2x | [[+]] 1 |

[[Klick]]

**Und warum ist (x)′ = 1?**

[[Klick]]

x ist x¹. Nach der Regel ergibt das 1 · x⁰ = 1. Das passt: Die Gerade y = x hat überall die Steigung 1.""",[g_x3])

A('Übung 2: Potenzregel',['m6-ar-potenz-luecke','m6-ar-x3-wert','m-d-steigung'])

g_stein={'x':'t in s','y':'s in m','xmin':0,'xmax':3.5,'xstep':0.5,'ymin':0,'ymax':60,'ystep':10,
  'kurven':[{'name':'s','f':'5*x^2','bis':3.4}],
  'sekante':{'modus':'tangente','b':2,'von':0,'bis':2.5,'schritt':0.1,'var':'t','fn':'s','ab':'v','bn':'t','ex':'s','ey':'m','er':'m/s','was':'Geschwindigkeit des Steins',
    'weiter':'Würde der Stein ab t = {p} s nicht mehr schneller werden, verliefe sein Graph ab P entlang der Tangente: Er fiele in jeder Sekunde {m} m weiter.'},
  'unter':'Blau: der Fallweg s(t) = 5 · t². Zieh P und vergleiche mit v(t) = 10t: bei t = 1 sind es 10 m/s, bei t = 2 sind es 20 m/s.'}
g_konst={'x':'t in s','y':'s in m','xmin':0,'xmax':5,'xstep':1,'ymin':0,'ymax':36,'ystep':4,
  'kurven':[{'name':'A','f':'x^2','farbe':'#1f4e9e','strich':''},{'name':'B','f':'x^2+10','bis':5,'farbe':'#c0392b','strich':''},
            {'f':'6*x-9','von':1.5,'bis':5,'farbe':'#7d3c98','strich':'7 5'},{'f':'6*x+1','von':0,'bis':5,'farbe':'#7d3c98','strich':'7 5'}],
  'marken':[{'x':3,'y':9,'t':'(3 | 9)','pos':'r'},{'x':3,'y':19,'t':'(3 | 19)','pos':'ol'}],
  'unter':'Blau: Auto A mit s(t) = t². Rot: Auto B mit s(t) = t² + 10, startet 10 m weiter vorne. Lila: die Tangenten bei t = 3. Sie sind parallel, beide haben die Steigung 6.'}
T('Faktoren und Konstanten',"""**Frage: Wie schnell ist ein fallender Stein nach 2 Sekunden?**
Ein Stein fällt von einer Brücke. Mit g ≈ 10 m/s² ist er nach t Sekunden s(t) = 5 · t² Meter tief gefallen.

[[Klick]]

Im Lernpfad Änderungsraten hast du das mit immer kürzeren Intervallen bestimmt: 20 m/s. Jetzt geht es in einer Zeile:

v(t) = s′(t) = 5 · 2t = 10t, also v(2) = 10 · 2 = 20 m/s

[[Grafik 1]]

Der Faktor 5 bleibt beim Ableiten einfach stehen.

> **Faktorregel**
> ~ g(x) = k · f(x)    → g′⁠(x) = k · f′⁠(x)
> Ein Faktor bleibt beim Ableiten stehen. Beispiel: (5t²)′ = 5 · 2t = 10t

Aus der Physik kennst du das Ergebnis: v = g · t ≈ 10 · t.

**Frage: Was ändert sich, wenn ein Auto 10 m weiter vorne startet?**
Auto A fährt an der Ampel los: s(t) = t². Auto B startet zur gleichen Zeit 10 m weiter vorne: s(t) = t² + 10. Auto B ist immer 10 m voraus. Ist es deshalb auch schneller?

[[Klick]]

[[Grafik 2]]

Nein. Der Graph von B ist nur um 10 nach oben verschoben. Die Tangenten bei t = 3 sind parallel, beide Autos fahren gerade 6 m/s.

> **Konstante**
> ~ f(x) = k    → f′⁠(x) = 0
> Eine Zahl ohne x fällt beim Ableiten weg. Am Graphen: Die waagrechte Gerade y = k hat überall die Steigung 0.""",[g_stein,g_konst])

g_summe={'x':'t in s','y':'s in m','xmin':0,'xmax':5,'xstep':1,'ymin':0,'ymax':50,'ystep':5,
  'kurven':[{'name':'s','f':'5*x+x^2'}],
  'sekante':{'modus':'tangente','b':1,'von':0,'bis':4,'schritt':0.1,'var':'t','fn':'s','ab':'v','bn':'t','ex':'s','ey':'m','er':'m/s','was':'Momentane Geschwindigkeit'},
  'unter':'Blau: s(t) = 5t + t². Zieh P auf t = 3 und vergleiche mit der Rechnung: v(3) = 11 m/s.'}
T('Die Summenregel',"""**Frage: Ein Auto fährt mit 5 m/s über die Haltelinie, als die Ampel grün wird, und gibt dann Gas. Wie schnell ist es nach 3 Sekunden?**
Sein Weg setzt sich aus zwei Teilen zusammen: 5 · t vom gleichmäßigen Fahren und t² vom Gasgeben.
s(t) = 5t + t²

[[Grafik 1]]

[[Klick]]

Jeder Teil wird für sich abgeleitet, dann wird addiert:
v(t) = s′(t) = 5 + 2t, also v(3) = 5 + 6 = 11 m/s

> **Summenregel**
> ~ h(x) = f(x) ± g(x)    → h′⁠(x) = f′⁠(x) ± g′⁠(x)
> Jeder Teil wird für sich abgeleitet, auch bei Differenzen. Beispiel: (5t + t²)′ = 5 + 2t

**Alle Regeln zusammen.** Jetzt kannst du jede Polynomfunktion ableiten, Teil für Teil:
f(x) = 2x³ − 4x² + 3x − 7

| Teil | 2x³ | − 4x² | + 3x | − 7 |
| Ableitung | [[+]] 2 · 3x² = 6x² | [[+]] − 4 · 2x = − 8x | [[+]] + 3 | [[+]] 0 |

[[Klick]]

f′(x) = 6x² − 8x + 3

**Tipp:** Erst die Potenzregel anwenden, dann mit dem Faktor davor multiplizieren. Zahlen ohne x fallen weg.""",[g_summe])

A('Übung 3: Regeln anwenden',['m6-ar-faktor-fall','m6-ar-konstante','m6-ar-summe','m-d-ableitung','m6-d-zuord','m6-d-potenz'])

A('Übung 4: Mit Parametern',['m6-ar-param-fall','m6-ar-param-abc','m6-ar-param-wert','m6-ar-param-stelle'])

g_bruchwurzel={'x':'x','y':'y','xmin':0,'xmax':9,'xstep':1,'ymin':0,'ymax':4,'ystep':0.5,
  'kurven':[{'name':'f','f':'1/x','von':0.25,'bis':9},{'name':'g','f':'sqrt(x)','von':0,'bis':9,'strich':''}],
  'unter':'Blau: f(x) = 1/x fällt überall. Rot: Die Wurzelfunktion g steigt, wird aber immer flacher.'}
T('Brüche und Wurzeln ableiten',"""Die Potenzregel gilt auch für negative Hochzahlen und für Brüche als Hochzahl. Der Trick: Schreib die Funktion zuerst als Potenz.

| Funktion | [[1 | x]] | [[1 | x²]] | √x | ³√x | ⁿ√x |
| als Potenz | [[+]] x⁻¹ | [[+]] x⁻² | [[+]] x[[^½]] | [[+]] x[[^1/3]] | [[+]] x[[^1/n]] |

[[Klick]]

[[Grafik 1]]

**Was ist dann die Ableitung von f(x) = [[1 | x]]?**

[[Klick]]

f(x) = [[1 | x]] = x⁻¹
f′(x) = −1 · x⁻² = −[[1 | x²]]

Die neue Hochzahl ist −1 − 1 = −2. Das passt zum Graphen: f fällt überall, also ist f′(x) immer negativ.

**Und die Ableitung von g(x) = √x?**

[[Klick]]

g(x) = √x = x[[^½]]
g′(x) = ½ · x[[^−½]] = [[1 | 2√x]]

Die neue Hochzahl ist ½ − 1 = −½, und die negative Hochzahl wird wieder ein Bruch. g steigt, aber immer flacher: g′(x) wird kleiner, je größer x ist.

**Und bei der dritten Wurzel, h(x) = ³√x?**

[[Klick]]

h(x) = ³√x = x[[^1/3]]
h′(x) = [[1 | 3]] · x[[^−2/3]]

Die neue Hochzahl ist [[1 | 3]] − 1 = −[[2 | 3]]. Genauso geht jede Wurzel: ⁿ√x = x[[^1/n]] und ⁿ√(xᵐ) = x[[^m/n]].

> **Potenzregel für alle Hochzahlen**
> ~ (x[[^q]])′ = q · x[[^q − 1]]
> Sie gilt auch für q = −1, −2, ½ … Zuerst als Potenz schreiben: [[1 | xⁿ]] = x⁻ⁿ, √x = x[[^½]] und ⁿ√x = x[[^1/n]]. Damit: ([[1 | x]])′ = −[[1 | x²]] und (√x)′ = [[1 | 2√x]]

**Matura-Tipp:** Solche Ableitungen kommen selten vor, und mit Technologie geht es schneller. Merk dir vor allem den Trick: Bruch oder Wurzel zuerst als Potenz schreiben.""",[g_bruchwurzel])

T('Ableiten mit Technologie',"""Bei der Matura darfst du Technologie verwenden, dann ist eine Ableitung eine Zeile. Die Regeln brauchst du trotzdem: zum Kontrollieren und um das Ergebnis zu verstehen.

**GeoGebra** (Eingabezeile oder CAS, englisch Derivative): Hochzahlen mit ^, Wurzeln mit sqrt, Dezimalzahlen mit Punkt.

| Eingabe | Ergebnis |
| Ableitung(2x^3 - 5x + 7) | 6x² − 5 |
| f(x) = 2x^3 - 5x + 7, dann f'(x) | f′(x) = 6x² − 5 |
| f'(2) | 19, die Steigung an der Stelle 2 |
| Ableitung(1/x) | −[[1 | x²]] |
| Ableitung(sqrt(x)) | [[1 | 2√x]] |

**TI-Nspire CAS** (Calculator): Im Menü Analysis die Vorlage Ableitung wählen oder d(2x^3 - 5x + 7, x) tippen, das liefert 6x² − 5. Den Wert an einer Stelle bekommst du mit dem senkrechten Strich (gelesen „mit“): d(2x^3 - 5x + 7, x) | x = 2 ergibt 19.

**Probier es aus:** Leite f(x) = [[4 | x]] + √x mit Technologie ab. Wie steil ist der Graph an der Stelle x = 4?

[[Klick]]

GeoGebra: f(x) = 4/x + sqrt(x), dann f'(x) und f'(4)
f′(x) = −[[4 | x²]] + [[1 | 2√x]]
f′(4) = −[[4 | 16]] + [[1 | 4]] = 0

An der Stelle 4 ist die Tangente waagrecht. Händisch geht das auch: [[4 | x]] = 4x⁻¹ und √x = x[[^½]].

**Tipp:** Schreib zur Technologie-Lösung kurz dazu, was du eingegeben hast, und das Ergebnis in der üblichen Schreibweise, z. B. f′(4) = 0.""")

A('Übung 5: Brüche und Wurzeln',['m6-ar-bruch','m6-ar-wurzel','m6-ar-nwurzel'])

g_video={'x':'t in s','y':'Weg in m','xmin':0,'xmax':6,'xstep':1,'ymin':0,'ymax':64,'ystep':8,
  'kurven':[{'name':'s','f':'x^2'},{'name':'g','f':'(2*x)^2','bis':4,'farbe':'#c0392b','strich':''}],
  'sekante':{'modus':'tangente','kurve':1,'b':3,'von':0.5,'bis':3,'schritt':0.1,'var':'t','fn':'g','bn':'t','ex':'s','ey':'m','er':'m/s','was':'Geschwindigkeit im Video'},
  'unter':'Blau: der Weg in Wirklichkeit, s(t) = t². Rot: der Weg im Video, g(t) = (2t)². Zieh P auf dem roten Graphen: Bei t = 3 ist die Tangente 24 m/s steil.'}
T('Die Ableitung von f(k · x)',"""**Frage: Ein Video vom Auto an der Ampel läuft doppelt so schnell ab. Wie schnell sieht das Auto im Video nach 3 Sekunden aus?**
Das Auto fährt wieder s(t) = t². Im Video ist nach t Sekunden schon so viel passiert wie in Wirklichkeit nach 2 · t Sekunden. Der Weg im Video ist also g(t) = s(2t) = (2t)².

[[Klick]]

[[Grafik 1]]

**1. Weg: ausmultiplizieren.** g(t) = (2t)² = 4t², also g′(t) = 8t. Nach 3 Sekunden: g′(3) = 8 · 3 = 24 m/s.

**2. Weg: überlegen.** Nach 3 Sekunden Video sind in Wirklichkeit 2 · 3 = 6 Sekunden vergangen. Dann fährt das Auto s′(6) = 2 · 6 = 12 m/s. Im Video läuft alles doppelt so schnell ab, das Auto sieht also 2 · 12 = 24 m/s schnell aus.

Beide Wege geben dasselbe. Der 2. Weg ist eine Regel: zuerst die Ableitung an der Stelle 2t, dann mal 2.
g′(t) = 2 · s′(2t) = 2 · 2 · (2t) = 8t

> **Regel für f(k · x)**
> ~ g(x) = f(k · x)    → g′⁠(x) = k · f′⁠(k · x)
> Die Zahl k vor dem x kommt als Faktor nach vorne. Beispiel: [(3x)²]′ = 3 · 2 · (3x) = 18x
> Probe: (3x)² = 9x², und (9x²)′ = 18x.

**Wozu die Regel, wenn man auch ausmultiplizieren kann?**

[[Klick]]

Bei eˣ, sin(x) und cos(x) geht das nicht. Dort brauchst du sie, gleich im nächsten Schritt.""",[g_video])

g_exp={'x':'x','y':'y','xmin':-2,'xmax':2.5,'xstep':0.5,'ymin':0,'ymax':10,'ystep':1,
  'kurven':[{'name':'f','f':'exp(x)'}],
  'sekante':{'modus':'tangente','b':1,'von':-1.5,'bis':1.5,'schritt':0.1,'var':'x','fn':'f','bn':'x','was':'Steigung'},
  'unter':'Blau: f(x) = eˣ. Zieh P und vergleiche die Steigung der Tangente mit dem Funktionswert, der zweiten Koordinate von P.'}
g_sin={'x':'x','y':'y','xmin':0,'xmax':6.5,'xstep':1,'ymin':-1.5,'ymax':1.5,'ystep':0.5,
  'kurven':[{'name':'sin','f':'sin(x)'},{'name':'cos','f':'cos(x)','farbe':'#c0392b','strich':'7 5'}],
  'sekante':{'modus':'tangente','b':0,'von':0,'bis':6.2,'schritt':0.1,'var':'x','fn':'sin','bn':'x','was':'Steigung von sin'},
  'unter':'Blau: sin(x), rot gestrichelt: cos(x), x im Bogenmaß. Zieh P und vergleiche die Steigung von sin mit dem Wert der roten Kurve an derselben Stelle.'}
T('eˣ, sin und cos ableiten',"""**Frage: Gibt es eine Funktion, deren Steigung überall genau so groß ist wie ihr Funktionswert?**

[[Grafik 1]]

**Probier es aus:** Zieh P an verschiedene Stellen. Vergleiche die Steigung der Tangente mit dem Funktionswert f(x).

[[Klick]]

Bei f(x) = eˣ sind beide immer gleich groß: Die Ableitung von eˣ ist wieder eˣ. Das macht die Zahl e ≈ 2,718 so besonders. Den Buchstaben e für diese Zahl hat Leonhard Euler eingeführt.

[[Bild portraet-euler]]

**Und beim Sinus?** Zieh P und vergleiche die Steigung von sin mit dem Wert der roten Kurve an derselben Stelle.

[[Grafik 2]]

[[Klick]]

Die Steigung von sin(x) ist genau cos(x). Bei x = 0 steigt der Sinus am steilsten, mit der Steigung 1 = cos(0). Bei x = [[π | 2]] ≈ 1,57 liegt sein Hochpunkt, dort ist die Steigung 0 = cos([[π | 2]]).

> **Ableitungen aus der Formelsammlung:**
> | f(x) | f′(x) |
> | eˣ | eˣ |
> | sin(x) | cos(x) |
> | cos(x) | −sin(x) |
> x im Bogenmaß (am Taschenrechner RAD).

**Jetzt mit der Regel für f(k · x):**
• (e[[^2x]])′ = 2 · e[[^2x]]
• [sin(3x)]′ = 3 · cos(3x)
• [cos(0,5x)]′ = −0,5 · sin(0,5x)

**Aus der Physik:** Ein Körper an einer Feder schwingt auf und ab: y(t) = r · sin(ω · t). **Wie schnell ist er?**

[[Klick]]

v(t) = y′(t) = r · ω · cos(ω · t)
Der Faktor r bleibt stehen (Faktorregel), ω kommt durch die Regel für f(k · x) dazu. Am schnellsten ist der Körper in der Mitte, dort ist er r · ω schnell.""",[g_exp,g_sin])

A('Übung 6: f(k · x), eˣ, sin und cos',['m6-ar-kx-zwei-wege','m6-ar-kx-exp','m6-ar-kx-exp-wert','m6-ar-kx-cos-param','m6-ar-kx-schwingung'])

T('Das Wichtigste auf einen Blick',"""> | Regel | Funktion | Ableitung | Beispiel |
> | Potenzregel | f(x) = xⁿ | f′(x) = n · xⁿ⁻¹ | (x⁵)′ = 5x⁴ |
> | Konstante | f(x) = k | f′(x) = 0 | (7)′ = 0 |
> | Faktorregel | g(x) = k · f(x) | g′(x) = k · f′(x) | (5t²)′ = 10t |
> | Summenregel | h(x) = f(x) ± g(x) | h′(x) = f′(x) ± g′(x) | (5t + t²)′ = 5 + 2t |
> | Brüche, Wurzeln | [[1 | x]] = x⁻¹, √x = x[[^½]], ⁿ√x = x[[^1/n]] | zuerst als Potenz schreiben | (√x)′ = [[1 | 2√x]] |
> | e-Funktion | f(x) = eˣ | f′(x) = eˣ | (eˣ)′ = eˣ |
> | Sinus, Cosinus | sin(x), cos(x) | cos(x), −sin(x) | (sin x)′ = cos x |
> | Regel für f(k · x) | g(x) = f(k · x) | g′(x) = k · f′(k · x) | (e[[^2x]])′ = 2 · e[[^2x]] |

Die Ableitung f′ gibt an jeder Stelle die Steigung der Tangente an, also die momentane Änderungsrate. Ist s(t) ein Weg, dann ist s′(t) = v(t) die Geschwindigkeit.

**Tipp für die Matura:** Die Regeln stehen in der Formelsammlung, die Potenzregel mit q statt n. Wichtig ist, dass du sie sicher anwendest: Hochzahl nach vorne, Hochzahl um 1 kleiner, Faktoren bleiben stehen, Zahlen ohne x fallen weg. Mit Technologie: Ableitung(…) in GeoGebra, d(…, x) am TI-Nspire.

**Wie geht es weiter?** Mit der Ableitung findest du heraus, wo ein Graph steigt oder fällt und wo er seinen höchsten oder tiefsten Punkt hat.""")

A('Selbsttest',['m6-ar-st-2aus5','m6-ar-st-wurf','m6-ar-st-drohne'])
ableitungsregeln=schritte

# ================= Lernpfad 3: Mit der Ableitung arbeiten (M6) =================
# Johannes 24.12.2026, 08:11 und 08:14: Umgang mit der Ableitungsfunktion üben, auch im Kontext (Stelle mit Steigung −2,
# „was wäre, wenn es ab hier konstant weiterwächst?“ = Tangente, Linearisierung des Wachstums), „lege Wert auf Veranschaulichung“.
# 08:19: Grundkonzept: im Lernpfad nur grundlegendes Üben (auch Maturaniveau), das reine Üben gehört in die Aufgabenpakete.
schritte=[]
T('Worum geht es?',"""[[Bild sonnenblume]]

Eine junge Sonnenblume wird jede Woche gemessen. In der 2. Woche wächst sie 20 cm, in der 3. Woche 26 cm.

**Wie schnell wächst sie genau 2 Wochen nach dem Keimen? Mit 20 cm pro Woche, mit 26 cm pro Woche oder ganz anders?**

[[Klick]]

Die wöchentlichen Messungen sagen das nicht genau, denn die Sonnenblume wird ständig schneller. Die Antwort liefert die Ableitung. In diesem Lernpfad siehst du, was man mit der Ableitungsfunktion alles anfangen kann:
1. Wie schnell ändert sich etwas genau jetzt? Das ist f′(a), mit Einheit und im Satz gedeutet.
2. Wann ändert es sich genau so schnell? Das ist eine Stelle mit vorgegebener Steigung.
3. Wie ginge es weiter, wenn es ab jetzt gleichmäßig weiterginge? Das ist die Tangente, eine lineare Näherung.

Dazu siehst du, was die Ableitung bei Kosten, Wasser, Straßen und Bakterien bedeutet. Am Ende prüfst du dich mit einem Selbsttest im Maturaformat.""")

g_sonne={'x':'t in Wochen','y':'h in cm','xmin':0,'xmax':5,'xstep':1,'ymin':0,'ymax':120,'ystep':20,
  'kurven':[{'name':'h','f':'9*x^2-x^3'}],
  'sekante':{'modus':'tangente','b':1,'von':0,'bis':5,'schritt':0.1,'var':'t','fn':'h','bn':'t','ex':'Woche','ey':'cm','er':'cm pro Woche','was':'Wachstumsgeschwindigkeit',
    'weiter':'Würde die Sonnenblume ab t = {p} gleichmäßig weiterwachsen, verliefe ihr Graph ab P entlang der Tangente: Sie wüchse {m} cm pro Woche.'},
  'unter':'Blau: die Höhe h(t) = 9t² − t³. Lila: die Tangente im Punkt P. Grün: das Steigungsdreieck. Zieh P entlang der Kurve.'}
T('Wie schnell wächst sie genau jetzt?',"""Für die ersten 5 Wochen beschreibt diese Funktion die Höhe der Sonnenblume recht gut:
h(t) = 9t² − t³ (h in cm, t in Wochen nach dem Keimen, 0 ≤ t ≤ 5)

[[Grafik 1]]

**Zieh P auf t = 2. Wie steil ist die Tangente dort?**

[[Klick]]

Das Steigungsdreieck zeigt 24 cm pro Woche. Mit der Ableitung geht es schneller, und zwar für jeden Zeitpunkt:
h′(t) = 18t − 3t²
h′(2) = 18 · 2 − 3 · 2² = 36 − 12 = 24

**Was bedeutet h′(2) = 24 im Zusammenhang?**

[[Klick]]

Genau 2 Wochen nach dem Keimen wächst die Sonnenblume momentan mit 24 cm pro Woche. Das liegt zwischen den 20 cm der 2. Woche und den 26 cm der 3. Woche.

> **f′(a) deuten:** f′(a) ist die momentane Änderungsrate von f an der Stelle a.
> Die Einheit von f′ ist „Einheit von f pro Einheit von x“, hier cm pro Woche.
> Ist f′(a) > 0, nimmt f an der Stelle a zu. Ist f′(a) < 0, nimmt f ab.

**Achtung, zwei typische Fehler:** h′(2) = 24 heißt nicht, dass die Sonnenblume 24 cm hoch ist. Sie ist h(2) = 36 − 8 = 28 cm hoch. Es heißt auch nicht, dass sie in der 3. Woche genau 24 cm wächst. Sie wird ja schneller und wächst h(3) − h(2) = 54 − 28 = 26 cm.""",[g_sonne])

T('Der Graph der Ableitungsfunktion',"""Zu jedem Zeitpunkt t gehört genau eine Wachstumsgeschwindigkeit h′(t). Die Ableitung ist also selbst eine Funktion, und sie hat einen Graphen.

**Wie sieht der Graph der Wachstumsgeschwindigkeit aus?**

[[Klick]]

[[Animation ableitungsgraph]]

**Probier es aus:** Zieh den Regler langsam von links nach rechts oder drück „Abspielen“. Die grüne Strecke ist so lang, wie die Tangente in 1 Woche steigt. Genau so hoch liegt der Punkt Q. Q zeichnet den Graphen von h′.

**Wann wächst die Sonnenblume am schnellsten?**

[[Klick]]

Am höchsten Punkt des Graphen von h′: nach 3 Wochen, mit h′(3) = 54 − 27 = 27 cm pro Woche. Dort ist die Tangente an h am steilsten.
Das kannst du auch ohne Bild begründen: h′(t) = 3t · (6 − t) ist eine nach unten offene Parabel mit den Nullstellen 0 und 6. Ihr Scheitel liegt genau in der Mitte, bei t = 3.

> **Graph von f und Graph von f′:** Q(x | f′(x)) gehört zu P(x | f(x)): gleiche x-Koordinate, die y-Koordinate von Q ist die Steigung in P.
> Die Tangente steigt: f′(x) > 0, Q liegt über der x-Achse.
> Die Tangente fällt: f′(x) < 0, Q liegt unter der x-Achse.
> Die Tangente ist waagrecht: f′(x) = 0, Q liegt auf der x-Achse.

**Das geht bei jeder Funktion.** Wähl in der Animation x² − 4x. Für welche x liegt der Graph von f′ unter der x-Achse?

[[Klick]]

Für x < 2, denn dort fällt die Tangente: f′(x) = 2x − 4 < 0. Bei x = 2 ist die Tangente waagrecht. Und bei sin(x) entsteht als Graph von f′ der Graph von cos(x), wie im [[Lernpfad: Ableitungsregeln]].""")

T('Was bedeutet f′ in anderen Zusammenhängen?',"""[[Bild strasse]]

Die Ableitung ist immer eine momentane Änderungsrate. Was das genau heißt, hängt vom Zusammenhang ab:

| Funktion | [[+]] f′ bedeutet | [[++]] Einheit von f′ |
| Weg s(t) in m, t in s | Geschwindigkeit v(t) = s′(t) | m/s |
| Geschwindigkeit v(t) in m/s | Beschleunigung a(t) = v′(t) | m/s² |
| Wassermenge V(t) in Litern, t in Minuten | Zufluss (bei V′ < 0: Abfluss) | Liter pro Minute |
| Kosten K(x) in € für x Stück | Grenzkosten: etwa die Mehrkosten für ein weiteres Stück | € pro Stück |
| Höhe h(x) einer Straße, x waagrecht, beides in m | Steigung der Straße, mal 100 in Prozent | m pro m |
| Anzahl N(t) von Bakterien, t in Stunden | Zunahme pro Stunde in diesem Moment | Bakterien pro Stunde |

[[Klick]]

**In einem Becken sind V(t) Liter Wasser, t in Minuten. Was bedeutet V′(10) = −8?**

[[Klick]]

10 Minuten nach Beobachtungsbeginn nimmt die Wassermenge momentan um 8 Liter pro Minute ab: Es fließt Wasser ab. Das Minus zeigt die Abnahme, die 8 die Stärke.

**K(x) sind die Kosten in € für x Stück. Was bedeutet K′(100) = 7?**

[[Klick]]

Bei 100 Stück steigen die Kosten momentan um 7 € pro Stück. Das 101. Stück kostet also ungefähr 7 € zusätzlich. Warum nur ungefähr, siehst du später bei der linearen Näherung.""")

A('Übung 1: Ableitung berechnen und deuten',['m6-aa-deuten-sonne','m6-aa-kosten','m6-aa-param-bakterien'])

T('Wann wächst sie mit 24 cm pro Woche?',"""Jetzt umgekehrt: Die Geschwindigkeit ist gegeben, gesucht ist der Zeitpunkt.

**Wann wächst die Sonnenblume momentan mit 24 cm pro Woche?**

[[Klick]]

[[Animation steigungsuche]]

Unten schneidet die grüne Gerade y = k den Graphen von h′. Genau darüber hat die Tangente an h die Steigung k. **Stell den Regler auf k = 24.**

[[Klick]]

Es gibt zwei Zeitpunkte: t = 2 und t = 4. Die beiden Tangenten sind parallel, beide steigen um 24 cm pro Woche. Vor t = 3 wird die Sonnenblume schneller, danach langsamer.

**Rechnerisch:** Setze h′(t) = 24 und löse die quadratische Gleichung.

~ 18t − 3t² = 24 | − 24
~ −3t² + 18t − 24 = 0 | : (−3)
~ t² − 6t + 8 = 0 | kleine Lösungsformel
~ t = 3 ± √(9 − 8)
~ t = 3 ± 1

Also t₁ = 2 und t₂ = 4. Beide liegen im Bereich 0 ≤ t ≤ 5 des Modells.

**Das geht bei jeder Funktion: Wo hat der Graph von f(x) = x² − 4x die Steigung −2?**

[[Klick]]

~ f′(x) = 2x − 4
~ 2x − 4 = −2 | + 4
~ 2x = 2 | : 2
~ x = 1

Den Punkt bekommst du mit f, nicht mit f′: f(1) = 1 − 4 = −3, also P(1 | −3). Wähl in der Animation x² − 4x und prüfe es.

> **Stelle mit vorgegebener Steigung k:**
> 1. Ableitung f′(x) bestimmen.
> 2. Gleichung f′(x) = k lösen. Es kann keine, eine oder mehrere Lösungen geben.
> 3. Den Punkt mit f(x) berechnen. Im Kontext prüfen, ob die Lösung im erlaubten Bereich liegt.
> Sonderfall k = 0: Dort ist die Tangente waagrecht.

**Mit Technologie:** In GeoGebra h(t) = 9t^2 − t^3 eingeben, dann Löse(h'(t) = 24, t). Am TI-Nspire: solve(d(9t^2 − t^3, t) = 24, t). Beide liefern t = 2 und t = 4.""")

A('Übung 2: Stellen mit vorgegebener Steigung',['m6-aa-steigung-minus2','m6-aa-strasse','m6-aa-param-stelle'])

g_tan24={'x':'t in Wochen','y':'h in cm','xmin':0,'xmax':5,'xstep':1,'ymin':0,'ymax':120,'ystep':20,
  'kurven':[{'name':'h','f':'9*x^2-x^3'},{'f':'24*x-20','von':0.83,'farbe':'#7d3c98','strich':''}],
  'marken':[{'x':2,'y':28,'t':'P(2 | 28)','pos':'ol'},{'x':3,'y':52,'t':'(3 | 52)','pos':'ur'},{'x':4.2,'y':66,'t':'Tangente','pos':'r','punkt':False}],
  'unter':'Blau: das Modell h(t) = 9t² − t³. Lila: die Tangente in P(2 | 28). So würde es weitergehen, wenn die Sonnenblume ab t = 2 gleichmäßig mit 24 cm pro Woche wüchse.'}
T('Was wäre, wenn sie gleichmäßig weiterwächst?',"""Nach 2 Wochen ist die Sonnenblume 28 cm hoch und wächst momentan mit 24 cm pro Woche.

**Wie hoch wäre sie nach 3 Wochen, wenn sie ab t = 2 gleichmäßig mit 24 cm pro Woche weiterwüchse?**

[[Klick]]

[[Grafik 1]]

Dann käme sie in der 3. Woche 24 cm dazu: 28 + 24 = 52 cm. Ihr Graph verliefe ab P(2 | 28) entlang der Tangente. Die Tangente ist eine Gerade y = k · t + d, ihre Gleichung stellst du so auf:

~ k = h′(2) = 24
~ 28 = 24 · 2 + d | − 48
~ d = −20

Tangente: y = 24t − 20. Probe für t = 3: y = 24 · 3 − 20 = 52 ✓

> **Tangente an f an der Stelle a**
> ~ y = k · x + d
> Dabei ist k = f′(a) die Steigung von f an der Stelle a. d bekommst du aus dem Punkt P(a | f(a)): f(a) = k · a + d.
> Kurz geschrieben:
> ~ y = f(a) + f′⁠(a) · (x − a)

**Achtung:** Die Tangente zeigt nicht, wie die Sonnenblume wirklich wächst. Sie zeigt, wie es wäre, wenn sie ab P gleichmäßig weiterwüchse. Ein Auto mit Tempomat macht genau das: Ab dem Einschalten fährt es gleich schnell weiter, sein Weg-Zeit-Graph verläuft dann wirklich entlang der Tangente.

**Mit Technologie:** Tangente(2, h) in GeoGebra, tangentLine(9t^2 − t^3, t, 2) am TI-Nspire.""",[g_tan24])

T('Wie gut ist die lineare Näherung?',"""Laut Modell ist die Sonnenblume nach 3 Wochen h(3) = 81 − 27 = 54 cm hoch, die Tangente sagt 52 cm.

**Ist die Tangente eine gute Schätzung? Und wovon hängt das ab?**

[[Klick]]

[[Animation linearisierung]]

Vergrößere den Schritt Δt und beobachte die rote Strecke. Schalte dann die Lupe ein.

[[Klick]]

| ab t = 2 | [[+]] Tangente | [[++]] Modell | [[+]] Unterschied |
| Δt = 0,5 | 40 cm | 40,625 cm | 0,625 cm |
| Δt = 1 | 52 cm | 54 cm | 2 cm |
| Δt = 2 | 76 cm | 80 cm | 4 cm |

[[Klick]]

Die Tangente rechnet 28 + 24 · Δt, das Modell h(2 + Δt).

Je kleiner der Schritt, desto besser die Schätzung. Die Lupe zeigt den Grund: Ganz nah bei P sieht jeder glatte Graph fast aus wie eine Gerade, nämlich wie die Tangente.

> **Lineare Näherung:** In der Nähe der Stelle a gilt
> ~ f(a + Δx) ≈ f(a) + f′⁠(a) · Δx
> Die Änderung ist also ungefähr
> ~ Δf ≈ f′⁠(a) · Δx
> Je kleiner Δx, desto besser stimmt die Näherung.

**Um wie viel wächst die Sonnenblume ungefähr in der halben Woche nach t = 2?**

[[Klick]]

Δh ≈ h′(2) · Δt = 24 · 0,5 = 12 cm. Genau sind es h(2,5) − h(2) = 40,625 − 28 = 12,625 cm.
Genauso bei den Kosten: K′(100) = 7 heißt, das 101. Stück kostet ungefähr 7 € · 1 = 7 € mehr.""")

A('Übung 3: Tangente und lineare Näherung',['m6-aa-tangente-sonne1','m6-aa-bakterien','m6-aa-param-tangente'])

T('Das Wichtigste auf einen Blick',"""> | Frage | So geht es | Beispiel Sonnenblume |
> | Wie schnell ändert sich f an der Stelle a? | f′(a) berechnen, Einheit: Einheit von f pro Einheit von x | h′(2) = 24 cm pro Woche |
> | Wo hat f die Steigung k? | Gleichung f′(x) = k lösen, Lösungen im Kontext prüfen | h′(t) = 24 bei t = 2 und t = 4 |
> | Wo ändert sich f am stärksten? | am höchsten Punkt des Graphen von f′ | h′(3) = 27 cm pro Woche |
> | Wie ginge es gleichmäßig weiter? | Tangente y = k · x + d mit k = f′(a), sie geht durch den Punkt von f an der Stelle a | y = 24t − 20 |
> | Wie groß ist die Änderung ungefähr? | Δf ≈ f′(a) · Δx, gut für kleine Δx | Δh ≈ 24 · 0,5 = 12 cm |

**Typische Fehler bei der Matura:** f(a) und f′(a) verwechseln (Höhe statt Geschwindigkeit), die momentane mit der mittleren Änderungsrate verwechseln, beim Punkt in f′ statt in f einsetzen, die Einheit vergessen.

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
  'unter':'Höhenprofil einer Wanderung: x ist der Weg in km, h(x) die Seehöhe in m. Die Hochachse beginnt bei 750 m.'}
T('Worum geht es?',"""[[Grafik 1]]

Die Wander-App zeigt das Höhenprofil einer Wanderung. Eine Freundin meint: „Am Gipfel ist es am steilsten, dort ist man ja am höchsten.“

**Stimmt das?**

[[Klick]]

Nein. Am Gipfel geht es weder bergauf noch bergab: Die Tangente ist waagrecht, die Steigung ist h′(2) = 0. Die Höhe h(x) und die Steigung h′(x) sind zwei verschiedene Dinge.

In diesem Lernpfad liest du nur aus Graphen ab, ganz ohne Funktionsterm:
1. Aus dem Graphen von f den Graphen von f′ skizzieren.
2. Aus dem Graphen von f′ auf den Graphen von f schließen.
3. Die Graphen von f und f′ einander zuordnen, wie bei der Matura.

Am Ende prüfst du dich mit einem Selbsttest im Maturaformat.""",[g_profil])

T('Bergauf, bergab: Was zeigt h′?',"""Geh in Gedanken das Profil von vorhin entlang.

**Wo ist die Steigung h′ positiv, wo negativ, wo null? Und wo geht es am steilsten bergab?**

[[Klick]]

[[Animation wanderung]]

Bis km 2 geht es bergauf: h′ > 0. Am Gipfel (km 2) und im Tal (km 6) ist die Tangente waagrecht: h′ = 0. Dazwischen geht es bergab: h′ < 0. Am steilsten bergab geht es bei km 4. Dort hat der Graph von h′ seinen Tiefpunkt: h′(4) = −60 m pro km, also 6 % Gefälle.

> **Vom Graphen von f zum Graphen von f′**
> f steigt: f′ > 0, der Graph von f′ liegt über der x-Achse.
> f fällt: f′ < 0, der Graph von f′ liegt unter der x-Achse.
> Waagrechte Tangente, zum Beispiel im Hoch- oder Tiefpunkt: f′ = 0, der Graph von f′ hat dort eine Nullstelle.
> Wo f am steilsten steigt oder fällt, hat der Graph von f′ einen Hoch- oder Tiefpunkt.""")

g_kub={'x':'x','y':'f(x)','xmin':-2.5,'xmax':2.5,'xstep':0.5,'ymin':-4,'ymax':4,'ystep':1,
  'kurven':[{'name':'f','f':'x^3-3*x'}],'marken':[{'x':-1,'y':2,'t':'H','pos':'o'},{'x':1,'y':-2,'t':'T','pos':'u'}],
  'unter':'Nur der Graph von f ist gegeben, kein Funktionsterm.'}
g_kub2={'x':'x','y':'y','xmin':-2.5,'xmax':2.5,'xstep':0.5,'ymin':-4,'ymax':4,'ystep':1,
  'kurven':[{'name':'f','f':'x^3-3*x','farbe':'#9aa9c7'},{'name':'t','f':'-3*x','farbe':'#7d3c98','strich':'6 5','von':-1.2,'bis':1.2},{'name':'f′','f':'3*x^2-3','farbe':'#c0392b','strich':''}],
  'marken':[{'x':-1,'y':0,'t':'(−1 | 0)','pos':'ol'},{'x':1,'y':0,'t':'(1 | 0)','pos':'or'},{'x':0,'y':-3,'t':'Tiefpunkt von f′','pos':'ur'}],
  'unter':'Hellblau: f. Lila: die Tangente t an der Stelle 0 mit der Steigung −3. Rot: der skizzierte Graph von f′.'}
T('Den Graphen von f′ skizzieren: vier Schritte',"""Das geht bei jeder Funktion, auch ohne Funktionsterm. Gegeben ist nur der Graph von f:

[[Grafik 1]]

**Wie sieht der Graph von f′ aus?**

[[Klick]]

**1. Waagrechte Tangenten suchen:** im Hochpunkt bei x = −1 und im Tiefpunkt bei x = 1. Dort hat f′ Nullstellen.

**2. Steigen und Fallen:** Links von −1 und rechts von 1 steigt f, dort ist f′ > 0. Dazwischen fällt f, dort ist f′ < 0.

**3. Steilste Stelle:** Zwischen −1 und 1 fällt f bei x = 0 am steilsten. Dort hat f′ einen Tiefpunkt. Ein Steigungsdreieck an der Tangente liefert f′(0) = −3.

**4. Verbinden:** eine nach oben offene Parabel durch (−1 | 0) und (1 | 0) mit dem Tiefpunkt (0 | −3).

[[Grafik 2]]

> **Grad um 1 kleiner:** Ist f eine Polynomfunktion vom Grad n, dann ist f′ eine Polynomfunktion vom Grad n − 1.
> Grad 3 → Parabel, Parabel → Gerade, Gerade → waagrechte Gerade (die Steigung ist konstant).

Bei x = 0 wechselt der Graph von f von einer Rechtskurve in eine Linkskurve. So eine Stelle heißt **Wendestelle**: Dort hat f′ einen Hoch- oder Tiefpunkt. Mehr dazu in der Kurvendiskussion.""",[g_kub,g_kub2])

T('Jetzt zeichnest du',"""Zeichne den Graphen von f′ selbst, mit Maus, Stift oder Finger: zuerst für f(x) = −x² + 4x, dann für x³ − 3x. Die Hilfen zeigen die waagrechten Tangenten und wo f steigt oder fällt. „Vergleichen“ zeigt den richtigen Graphen und eine Rückmeldung.

[[Animation fskizze]]

Probier auch f(x) = x³. **Wo liegt hier der Haken?**

[[Klick]]

Bei x = 0 ist die Tangente waagrecht: f′(0) = 0. Trotzdem steigt der Graph links und rechts von 0. Der Graph von f′(x) = 3x² berührt die x-Achse nur und bleibt sonst über ihr. Eine waagrechte Tangente bedeutet also nicht immer einen Hoch- oder Tiefpunkt. So eine Stelle heißt **Sattelpunkt** (auch Terrassenpunkt).""")

A('Übung 1: Vom Graphen von f zum Graphen von f′',['m6-ga-ablesen','m6-ga-zuord-f','m6-ga-param'])

g_hstrich={'x':'x in km','y':'h′ in m pro km','xmin':0,'xmax':6,'xstep':1,'ymin':-90,'ymax':90,'ystep':30,
  'kurven':[{'name':'h′','f':'-15*(x-1)*(x-5)','farbe':'#c0392b'}],
  'unter':'Graph der Steigung h′ einer zweiten Wanderung. Das Höhenprofil selbst zeigt die App nicht.'}
T('Vom Graphen von f′ zurück zu f',"""Für eine zweite Wanderung zeigt die App nur den Graphen der Steigung h′:

[[Grafik 1]]

**Wo ist der höchste Punkt der Wanderung? Und wie hoch liegt er?**

[[Klick]]

Bis km 1 ist h′ < 0: Es geht bergab. Bei km 1 wechselt h′ von − nach +: Dort ist das Tal. Dann geht es bergauf, bei km 5 wechselt h′ von + nach −: Dort ist der Gipfel. Am steilsten bergauf geht es bei km 3, im Hochpunkt von h′.

**Wie hoch** der Gipfel liegt, verrät h′ nicht: Die Steigung sagt nur, wie es weitergeht, nicht, wo man startet. Zieh den Regler für die Höhe am Start:

[[Animation fausfstrich]]

Bei jeder Starthöhe liegt der Gipfel 125 m über dem Start. Erst eine bekannte Höhe, zum Beispiel am Start, legt das Profil fest.

> **Vom Graphen von f′ zum Graphen von f**
> f′ > 0: f ist streng monoton steigend. f′ < 0: f ist streng monoton fallend.
> Nullstelle von f′ mit Vorzeichenwechsel von + nach −: Hochpunkt (lokale Maximumstelle).
> Nullstelle von f′ mit Vorzeichenwechsel von − nach +: Tiefpunkt (lokale Minimumstelle).
> Nullstelle von f′ ohne Vorzeichenwechsel: waagrechte Tangente, aber kein Extremum (Sattelpunkt).
> Hoch- oder Tiefpunkt von f′: Wendestelle von f.
> Der Graph von f′ legt f nur bis auf eine Verschiebung nach oben oder unten fest.

**Typische Fehler bei der Matura:** den Hochpunkt von f′ für einen Hochpunkt von f halten, Werte von f′ als Funktionswerte von f lesen (f′(0) = −3 heißt nicht f(0) = −3), den Vorzeichenwechsel nicht prüfen.""",[g_hstrich])

A('Übung 2: Vom Graphen von f′ auf f schließen',['m6-ga-fstrich-2aus5','m6-ga-sattel','m6-ga-param-linear'])

g_wer={'x':'x','y':'y','xmin':-1,'xmax':3.5,'xstep':0.5,'ymin':-2,'ymax':3,'ystep':1,
  'kurven':[{'name':'A','f':'-x^2+2*x','farbe':'#1f4e9e'},{'name':'B','f':'-x^3/3+x^2+1','farbe':'#7d3c98','strich':'7 5'}],
  'unter':'Einer der beiden Graphen ist f, der andere f′.'}
T('Wer ist f, wer ist f′?',"""Bei der Matura stehen manchmal beide Graphen in einem Bild, ohne zu sagen, welcher welcher ist.

[[Grafik 1]]

**Welcher Graph gehört zu f, welcher zu f′?**

[[Klick]]

Prüfe die waagrechten Tangenten: B hat bei x = 0 einen Tiefpunkt und bei x = 2 einen Hochpunkt. Genau dort hat A Nullstellen. Zwischen 0 und 2 steigt B, dort liegt A über der x-Achse. Also ist A der Graph von f′ und B der Graph von f.

Umgekehrt passt es nicht: A hat bei x = 1 einen Hochpunkt, B ist dort aber nicht null.

**Mit Technologie kontrollieren:** In GeoGebra zeichnet nach der Eingabe f(x) = −x^3/3 + x^2 + 1 der Befehl Ableitung(f) den Graphen von f′ (englisch Derivative(f)). Am TI-Nspire gibst du im Graphs-Fenster f1(x) = −x^3/3 + x^2 + 1 ein und f2(x) mit der Vorlage für die Ableitung als d/dx(f1(x)).""",[g_wer])

T('Das Wichtigste auf einen Blick',"""| Graph von f | Graph von f′ |
| steigt | liegt über der x-Achse (f′ > 0) |
| fällt | liegt unter der x-Achse (f′ < 0) |
| Hochpunkt | Nullstelle mit Vorzeichenwechsel von + nach − |
| Tiefpunkt | Nullstelle mit Vorzeichenwechsel von − nach + |
| Sattelpunkt | Nullstelle ohne Vorzeichenwechsel (berührt die x-Achse) |
| Wendestelle | Hoch- oder Tiefpunkt |
| Polynom vom Grad n | Polynom vom Grad n − 1 |
| nach oben oder unten verschoben | bleibt gleich |

**So gehst du vor:** zuerst die waagrechten Tangenten (Nullstellen von f′), dann Steigen und Fallen (Vorzeichen von f′), dann die steilsten Stellen (Extremstellen von f′).

**Wie geht es weiter?** In der Kurvendiskussion berechnest du Hoch-, Tief- und Wendepunkte mit f′ und f″.""")

A('Selbsttest',['m6-ga-st-zuord','m6-ga-st-wer','m6-ga-st-freibad'])
graphisch_ableiten=schritte

# ================= Lernpfad 5: Kurvendiskussion (M6) =================
# Johannes 24.12.2026, 09:17: Lernpfad zur Kurvendiskussion (AN 3.3: Monotonie, lokale Extrema, Links- und Rechtskrümmung, Wendestellen),
# „schöne Bilder, Animationen, Aufgaben mit Zwischenergebnissen, wie gehabt“. Roter Faden: Grippewelle E(t) = −2t³ + 30t².
schritte=[]
g_grippe={'x':'t in Tagen','y':'E(t) Erkrankte','xmin':0,'xmax':15,'xstep':1,'ymin':0,'ymax':1100,'ystep':100,
  'kurven':[{'name':'E','f':'-2*x^3+30*x^2','von':0,'bis':15}],
  'unter':'Modell einer Grippewelle: E(t) = −2t³ + 30t² ist die Zahl der Erkrankten, t die Zeit in Tagen nach dem Ausbruch (0 ≤ t ≤ 15).'}
T('Worum geht es?',"""[[Grafik 1]]

In einer Stadt bricht eine Grippewelle aus. Am Tag 6 schreibt die Zeitung: „Die Zahl der Erkrankten steigt zwar noch, aber die Welle ist schon gebrochen.“

**Widerspricht sich das?**

[[Klick]]

Nein. Die Zahl der Erkrankten steigt bis Tag 10, aber ab Tag 5 immer langsamer. Am Graphen sieht man das an der Krümmung: Bis Tag 5 ist er eine Linkskurve, danach eine Rechtskurve. Bei t = 5 liegt ein **Wendepunkt**.

Solche Eigenschaften kannst du mit den Ableitungen berechnen, nicht nur ablesen. Das heißt **Kurvendiskussion**:
1. Wo steigt der Graph, wo fällt er? (Monotonie, mit f′)
2. Wo liegen Hoch- und Tiefpunkte? (lokale Extrema, mit f′)
3. Wo ist er eine Links-, wo eine Rechtskurve? (Krümmung, mit f″)
4. Wo liegen Wendepunkte? (mit f″)
5. Wann wird jede weitere Tonne billiger, wann teurer? (Kosten, mit K″)

Das Ablesen aus Graphen kennst du schon aus dem [[Lernpfad: Graphisch ableiten]]. Am Ende prüfst du dich mit einem Selbsttest im Maturaformat.""",[g_grippe])

g_mono={'x':'t in Tagen','y':'E(t) Erkrankte','xmin':0,'xmax':15,'xstep':1,'ymin':0,'ymax':1100,'ystep':100,
  'kurven':[{'name':'E steigt','f':'-2*x^3+30*x^2','von':0,'bis':10,'farbe':'#1e8449','strich':'','at':120},{'name':'E fällt','f':'-2*x^3+30*x^2','von':10,'bis':15,'farbe':'#c0392b','strich':''}],
  'marken':[{'x':10,'y':1000,'t':'H(10 | 1000)','pos':'o'}],
  'unter':'Grün: E steigt, E′(t) > 0. Rot: E fällt, E′(t) < 0. Dazwischen der Hochpunkt.'}
T('Steigt oder fällt? Die Monotonie',"""Die Zahl der Erkrankten E(t) = −2t³ + 30t² wächst, solange ihre Änderungsrate E′(t) positiv ist.

**In welchem Zeitraum wächst die Zahl der Erkrankten, wann nimmt sie ab?**

[[Klick]]

[[Animation monotonie]]

Drück ▶ Abspielen: Ein Stück der Tangente läuft am Graphen entlang. Solange es grün ist, steigt es, die Steigung E′(t) ist positiv. Bei t = 10 liegt es waagrecht, danach fällt es (rot).

[[Klick]]

E′(t) = −6t² + 60t = 6t · (10 − t). Das ist eine nach unten offene Parabel mit den Nullstellen 0 und 10, dazwischen ist E′(t) > 0. Die Zahl der Erkrankten wächst also bis Tag 10 und nimmt danach ab. Mathematisch geschrieben:

**E ist streng monoton steigend in [0; 10] und streng monoton fallend in [10; 15].**

**Gehört 10 zu beiden Intervallen?** Ja. Monotonie vergleicht immer zwei Stellen eines Intervalls: Für t₁ < t₂ aus [0; 10] gilt E(t₁) < E(t₂), auch für t₂ = 10. An der einzelnen Stelle 10 steigt oder fällt nichts. Auch (0; 10) ist richtig, aber nicht das größte Intervall. Die Matura-Lösungen schreiben die Grenzen mit, etwa „im Intervall [−1; 1] streng monoton steigend“.

**Probier es aus:** Drück in der Animation „E′ einblenden“. Wo der Graph von E′ die t-Achse schneidet, liegt eine waagrechte Tangente von E.

> **Monotonie:** Für alle x eines Intervalls gilt
> ~ f′⁠(x) > 0    ⇒ f ist dort streng monoton steigend
> ~ f′⁠(x) < 0    ⇒ f ist dort streng monoton fallend
> Die Grenzen der Intervalle findest du mit f′(x) = 0 (und an den Rändern des Definitionsbereichs). Eine Grenze gehört zu beiden Nachbarintervallen.

**Achtung:** f(x) = x³ ist überall streng monoton steigend, obwohl f′(0) = 0 ist. Eine einzelne Stelle mit waagrechter Tangente stört nicht. Probier es in der Animation mit dem Knopf x³ aus.""")

g_hoch={'x':'t in Tagen','y':'E(t) Erkrankte','xmin':0,'xmax':15,'xstep':1,'ymin':0,'ymax':1100,'ystep':100,
  'kurven':[{'name':'E','f':'-2*x^3+30*x^2','von':0,'bis':15},{'name':'Tangente','f':'1000','von':6.5,'bis':13.5,'farbe':'#c0392b','strich':'7 5'}],
  'marken':[{'x':10,'y':1000,'t':'H(10 | 1000)','pos':'u'}],
  'unter':'Im Hochpunkt ist die Tangente waagrecht: E′(10) = 0.'}
T('Hoch- und Tiefpunkte berechnen',"""Bei der Grippewelle ist E(t) = −2t³ + 30t² die Zahl der Erkrankten am Tag t (0 ≤ t ≤ 15). **An welchem Tag sind die meisten Personen krank, und wie viele sind es?**

[[Klick]]

[[Grafik 1]]

Im Hochpunkt ist die Tangente waagrecht. Mit E′(t) = −6t² + 60t heißt das E′(t) = 0:

~ −6t² + 60t = 0 | herausheben
~ 6t · (10 − t) = 0 | Produkt-Null-Satz
~ t₁ = 0 oder t₂ = 10

Bei t = 10 wechselt E′ von + nach −: Die Zahl steigt zuerst und fällt dann, das ist ein Hochpunkt. Die y-Koordinate kommt aus E, nicht aus E′:

~ E(10) = −2 · 1000 + 30 · 100 = 1000

Am Tag 10 sind die meisten Personen krank, nämlich 1000: H(10 | 1000).

Und t₁ = 0? Dort beginnt die Welle mit E(0) = 0. Das ist der Rand des Modells (0 ≤ t ≤ 15), also kein Tiefpunkt im Inneren. Auf ganz ℝ hätte die Polynomfunktion dort einen Tiefpunkt.

> **Lokale Extremstellen berechnen**
> 1. f′(x) = 0 lösen: Dort ist die Tangente waagrecht.
> 2. Vorzeichenwechsel von f′ prüfen: von + nach − ist ein Hochpunkt, von − nach + ein Tiefpunkt, ohne Wechsel ein Sattelpunkt.
> 3. Die y-Koordinate mit f berechnen, nicht mit f′.

**Mit Technologie: GeoGebra CAS.** Im CAS-Fenster die Funktion E als f eingeben: f(t) := -2t^3 + 30t^2. Dann Löse(f'(t) = 0, t). Das liefert {t = 0, t = 10}. Mit f(10) = 1000 bekommst du die y-Koordinate. Den Vorzeichenwechsel prüfst du mit f'(9) = 54 > 0 und f'(11) = −66 < 0.

**Am TI-Nspire CAS:** Define f(t) = -2t^3 + 30t^2, dann solve(d(f(t), t) = 0, t).

**Schnelltrick nur zum Kontrollieren:** Der GeoGebra-Befehl Extremum(f) zeigt die Hoch- und Tiefpunkte sofort an, hier auch (0 | 0), obwohl das im Modell nur der Rand ist. Er ersetzt nicht den Weg über f′(t) = 0.""",[g_hoch])

A('Übung 1: Monotonie, Hoch- und Tiefpunkte',['m6-kd-extrem','m6-kd-monotonie','m6-kd-param-extrem'])

T('Linkskurve oder Rechtskurve? Die Krümmung',"""Stell dir vor, du fährst mit dem Auto auf einer Straße, die genau wie der Graph verläuft, von links nach rechts.

**Wohin musst du am Anfang der Grippewelle lenken, wohin am Tag 8?**

[[Klick]]

[[Animation kruemmung]]

Bis Tag 5 lenkst du nach links: Der Graph ist **linksgekrümmt** (eine Linkskurve). Danach lenkst du nach rechts: Er ist **rechtsgekrümmt**. In einer Linkskurve wird die Tangente immer steiler, die Steigung f′ nimmt zu. In einer Rechtskurve nimmt f′ ab.

Ob f′ zu- oder abnimmt, sagt wieder eine Ableitung, die Ableitung von f′. Sie heißt **zweite Ableitung** f″.

~ E′(t) = −6t² + 60t
~ E″(t) = −12t + 60

E″(t) > 0 für t < 5: linksgekrümmt, die Zahl der Erkrankten wächst immer schneller. E″(t) < 0 für t > 5: rechtsgekrümmt. Kurz: **E ist linksgekrümmt in [0; 5] und rechtsgekrümmt in [5; 15].** Die Wendestelle 5 gehört wie bei der Monotonie zu beiden Intervallen. Mit „E″ einblenden“ siehst du den Graphen von E″ in der Animation: blau über, orange unter der t-Achse.

> **Krümmung:** Für alle x eines Intervalls gilt
> ~ f″⁠(x) > 0    ⇒ f ist dort linksgekrümmt, f′ steigt
> ~ f″⁠(x) < 0    ⇒ f ist dort rechtsgekrümmt, f′ fällt
> Im Tiefpunkt ist der Graph eine Linkskurve, im Hochpunkt eine Rechtskurve.""")

T('Mit dem Auto durch die Kurven',"""Eine Straße verläuft wie der Graph von f(x) = x³ − 3x: zuerst eine Rechtskurve, dann eine Linkskurve.

**Wie dreht die Fahrerin das Lenkrad? Gibt es eine Stelle, an der es gerade steht?**

[[Klick]]

[[Bild kurvenauto]]

In der Rechtskurve ist f″(x) < 0, das Lenkrad ist nach rechts gedreht. In der Linkskurve ist f″(x) > 0, das Lenkrad ist nach links gedreht. Dazwischen gibt es eine Stelle ohne Kurve: Das Lenkrad steht kurz gerade, weil die Krümmung wechselt. Dort ist f″(x) = 0. Diese Stelle heißt **Wendestelle**, der Punkt auf dem Graphen **Wendepunkt**.

> **Smiley-Trick**
> f″ > 0 ist positiv, der Mund lacht ∪: Der Graph ist eine Linkskurve.
> f″ < 0 ist negativ, der Mund ist traurig ∩: Der Graph ist eine Rechtskurve.

**Hochpunkt oder Tiefpunkt: Wie erkennst du das mit f″, ohne den Graphen zu sehen?**

[[Klick]]

Mit f′(x) = 3x² − 3 = 0 liegen die Extremstellen bei x = −1 und x = 1. Setze sie in f″(x) = 6x ein:

~ f″(−1) = 6 · (−1) = −6 < 0
~ f″(1) = 6 · 1 = 6 > 0

Bei x = −1 ist eine Rechtskurve, der Mund ist traurig ∩: Oben auf dem ∩ liegt der **Hochpunkt** H(−1 | 2). Bei x = 1 ist eine Linkskurve, der Mund lacht ∪: Unten im ∪ liegt der **Tiefpunkt** T(1 | −2).

> **Hoch- oder Tiefpunkt? Die zweite Ableitung entscheidet**
> ~ f′⁠(x₀) = 0 und f″⁠(x₀) < 0    ⇒ Hochpunkt (Rechtskurve ∩)
> ~ f′⁠(x₀) = 0 und f″⁠(x₀) > 0    ⇒ Tiefpunkt (Linkskurve ∪)
> f′(x₀) = 0 und f″(x₀) = 0: Das entscheidet nichts. Prüfe den Vorzeichenwechsel von f′ (bei x³ ist an der Stelle 0 ein Sattelpunkt, bei x⁴ ein Tiefpunkt).

Probier es in der Animation auf der vorigen Folie aus: Mit „x³ − 3x“ fährt das Auto genau diese Straße.""")

g_wende={'x':'t in Tagen','y':'E(t) Erkrankte','xmin':0,'xmax':15,'xstep':1,'ymin':0,'ymax':1100,'ystep':100,
  'kurven':[{'name':'E','f':'-2*x^3+30*x^2','von':0,'bis':15},{'name':'Wendetangente','f':'150*x-250','von':2,'bis':8.3,'farbe':'#8e44ad','strich':'7 5'}],
  'marken':[{'x':5,'y':500,'t':'W(5 | 500)','pos':'r'}],
  'unter':'Im Wendepunkt W steigt der Graph am steilsten: Die Wendetangente hat die Steigung E′(5) = 150.'}
g_sattel={'x':'x','y':'f(x)','xmin':-2,'xmax':2,'xstep':0.5,'ymin':-6,'ymax':6,'ystep':2,
  'kurven':[{'name':'f','f':'x^3','von':-1.82,'bis':1.82},{'name':'Tangente','f':'0','von':-1.3,'bis':1.3,'farbe':'#8e44ad','strich':'7 5'}],
  'marken':[{'x':0,'y':0,'t':'S(0 | 0)','pos':'o'}],
  'unter':'Sattelpunkt von f(x) = x³: Die Tangente in S ist waagrecht, aber f steigt davor und danach.'}
T('Wendepunkte',"""Im Wendepunkt wechselt die Krümmung, und die Steigung f′ hat dort einen Hoch- oder Tiefpunkt. Bei der Grippewelle wächst die Zahl der Erkrankten im Wendepunkt am schnellsten.

**An welchem Tag wächst die Zahl der Erkrankten am schnellsten, und wie schnell?**

[[Klick]]

Gesucht ist der Hochpunkt von E′, also eine Nullstelle von E″(t) = −12t + 60:

~ −12t + 60 = 0 | + 12t
~ 60 = 12t | : 12
~ t = 5

E″ wechselt bei t = 5 das Vorzeichen, also ist dort eine Wendestelle.

~ E(5) = −250 + 750 = 500
~ E′(5) = −150 + 300 = 150

[[Grafik 1]]

Wendepunkt W(5 | 500): Am Tag 5 wächst die Zahl der Erkrankten am schnellsten, um 150 Personen pro Tag. Danach wird die Zunahme langsamer: Die Welle ist gebrochen.

> **Wendestellen berechnen**
> 1. f″(x) = 0 lösen.
> 2. Prüfen, ob f″ dort das Vorzeichen wechselt (bei Polynomfunktionen 3. Grades immer).
> 3. Die y-Koordinate mit f berechnen. Die Steigung im Wendepunkt liefert f′.

[[Grafik 2]]

**Sonderfall Sattelpunkt:** ein Wendepunkt mit waagrechter Tangente, zum Beispiel bei f(x) = x³ an der Stelle 0. Dort ist f′(0) = 0, aber kein Extremum: f steigt davor und danach. Links von 0 ist der Graph rechtsgekrümmt, rechts davon linksgekrümmt, und f″(0) = 0.

**Mit Technologie: GeoGebra CAS.** Mit dem f(t) von vorhin: Löse(f''(t) = 0, t) liefert {t = 5}. Dann f(5) = 500 für die y-Koordinate und f'(5) = 150 für die Steigung im Wendepunkt.

**Am TI-Nspire CAS:** solve(d(f(t), t, 2) = 0, t), die 2 steht für die zweite Ableitung.

**Schnelltrick nur zum Kontrollieren:** Wendepunkt(f) (englisch InflectionPoint(f)) zeigt den Wendepunkt sofort an. Er ersetzt nicht die Rechnung mit f″(t) = 0.""",[g_wende,g_sattel])

A('Übung 2: Krümmung und Wendepunkte',['m6-kd-wende','m6-kd-kruemmung','m6-kd-param-wende'])

T('Alles zusammen: die Kurvendiskussion',"""Mit den Reglern änderst du die Funktion f(x) = a · x³ + b · x² + c · x + d. Darunter siehst du f′ und f″.

[[Animation kurvendiskussion]]

**Probier es aus:** Stelle b und c so ein, dass f gar keine Extremstellen hat. Und was fällt dir am Wendepunkt auf, wenn es einen Hoch- und einen Tiefpunkt gibt?

[[Klick]]

Keine Extremstellen gibt es, wenn f′(x) = 0 keine Lösung hat: Der Graph von f′ liegt dann ganz über oder ganz unter der x-Achse. Gibt es einen Hoch- und einen Tiefpunkt, liegt der Wendepunkt genau in der Mitte dazwischen. Der Graph einer Polynomfunktion 3. Grades ist punktsymmetrisch zu seinem Wendepunkt.

**Die Art einer Extremstelle** prüfst du mit f″ wie beim Auto: Bei der Grippewelle ist E″(10) = −60 < 0, eine Rechtskurve, also ein Hochpunkt.

> **Kurvendiskussion in Schritten**
> 1. f′ und f″ bestimmen.
> 2. Extremstellen: f′(x) = 0 lösen, die Art mit f″ oder dem Vorzeichenwechsel von f′ prüfen.
> 3. Wendestellen: f″(x) = 0 lösen, den Vorzeichenwechsel von f″ prüfen.
> 4. Die y-Koordinaten mit f berechnen.
> 5. Monotonie und Krümmung in Intervallen angeben, den Graphen skizzieren.""")

g_kosten_tan={'x':'x in t','y':'K(x) in €','xmin':0,'xmax':50,'xstep':10,'ymin':0,'ymax':1200,'ystep':200,
  'kurven':[{'name':'K','f':'0.02*x^3-1.2*x^2+30*x+200','von':0,'bis':50}],
  'sekante':{'modus':'tangente','b':5,'von':0,'bis':40,'schritt':0.5,'dx':10,'var':'x','fn':'K','bn':'x','ex':'t','ey':'€','er':'€ pro t','was':'Grenzkosten',
    'weiter':'Bei {p} t Kies pro Tag kostet eine weitere Tonne ungefähr {m} € zusätzlich.'},
  'unter':'Blau: die Kosten K(x) für x Tonnen Kies pro Tag. Lila: die Tangente in P, ihre Steigung sind die Grenzkosten K′(x). Zieh P entlang der Kurve.'}
g_kosten={'x':'x in t','y':'K(x) in €','xmin':0,'xmax':50,'xstep':10,'ymin':0,'ymax':1200,'ystep':200,
  'kurven':[{'name':'degressiv','f':'0.02*x^3-1.2*x^2+30*x+200','von':0,'bis':20,'farbe':'#d35400','strich':''},{'name':'progressiv','f':'0.02*x^3-1.2*x^2+30*x+200','von':20,'bis':50,'farbe':'#1f6fb2','strich':''}],
  'marken':[{'x':20,'y':480,'t':'Kostenkehre (20 | 480)','pos':'u'},{'x':0,'y':200,'t':'Fixkosten 200 €','pos':'r'}],
  'unter':'Orange: degressiv, die Kosten steigen immer langsamer (Rechtskurve). Blau: progressiv, sie steigen immer schneller (Linkskurve). Dazwischen liegt die Kostenkehre.'}
T('Kosten: degressiv oder progressiv?',"""Ein kleines Kieswerk baggert Kies ab und wäscht ihn. Die Kosten in Euro für x Tonnen Kies pro Tag sind K(x) = 0,02x³ − 1,2x² + 30x + 200 (0 ≤ x ≤ 50). Die Menge x kann jeden Wert annehmen, zum Beispiel 12,5 t, darum passt eine Funktion ohne Lücken. Die 200 € sind **Fixkosten** wie Pacht und Bagger: Sie fallen auch an, wenn an einem Tag gar kein Kies abgebaut wird.

**Kostet jede weitere Tonne gleich viel?**

[[Grafik 1]]

Zieh P entlang der Kurve. Die Steigung der Tangente ist K′(x). Sie heißt **Grenzkosten** und gibt ungefähr an, wie viel eine weitere Tonne zusätzlich kostet.

[[Klick]]

| Kies pro Tag x in t | 0 | 10 | 20 | 30 | 40 |
| Grenzkosten K′(x) in € pro t | 30 | 12 | 6 | 12 | 30 |

Nein. Die Kosten steigen immer, aber bis 20 t kostet jede weitere Tonne weniger: Bagger und Waschanlage laufen sowieso, sie werden immer besser ausgelastet. Danach kostet jede weitere Tonne mehr: Es braucht Überstunden, und die Anlage läuft an ihrer Grenze.

[[Grafik 2]]

> **Kostenverlauf**
> **degressiv:** Die Kosten steigen immer langsamer. Die Grenzkosten K′ fallen, K″(x) < 0, der Graph ist rechtsgekrümmt.
> **progressiv:** Die Kosten steigen immer schneller. Die Grenzkosten K′ steigen, K″(x) > 0, der Graph ist linksgekrümmt.
> **Kostenkehre:** der Wendepunkt von K, also K″(x) = 0. Dort sind die Grenzkosten am kleinsten.

**Wo liegt die Kostenkehre des Kieswerks, und wie viel kostet dort eine weitere Tonne?**

[[Klick]]

~ K′(x) = 0,06x² − 2,4x + 30
~ K″(x) = 0,12x − 2,4

Die Kostenkehre ist die Nullstelle von K″:

~ 0,12x − 2,4 = 0 | + 2,4
~ 0,12x = 2,4 | : 0,12
~ x = 20

K″ wechselt bei x = 20 das Vorzeichen. Jetzt noch die Kosten und die Grenzkosten an dieser Stelle:

~ K(20) = 160 − 480 + 600 + 200 = 480
~ K′(20) = 24 − 48 + 30 = 6

Die Kostenkehre liegt bei (20 | 480): 20 t Kies kosten zusammen 480 €. Eine weitere Tonne kostet dort nur ungefähr 6 €, so wenig wie bei keiner anderen Menge.

**Mit dem Auto:** Auf der Kostenstraße fährst du zuerst eine Rechtskurve (degressiv). In der Kostenkehre steht das Lenkrad kurz gerade, danach kommt eine Linkskurve (progressiv).

Steigen die Kosten gleichmäßig, etwa bei K(x) = 10x + 200, kostet jede weitere Tonne gleich viel, nämlich 10 €. Dann ist K″(x) = 0, der Kostenverlauf ist **linear**: weder degressiv noch progressiv.""",[g_kosten_tan,g_kosten])

A('Übung 3: Kosten',['m6-kd-kosten-deuten','m6-kd-kosten-begriffe','m6-kd-kosten-kehre','m6-kd-kosten-graph'])

T('Das Wichtigste auf einen Blick',"""| Eigenschaft | Bedingung | Grippewelle |
| streng monoton steigend | f′(x) > 0 | im Intervall [0; 10] |
| streng monoton fallend | f′(x) < 0 | im Intervall [10; 15] |
| Hochpunkt | f′ = 0, Wechsel von + nach − (oder f″ < 0) | Tag 10, 1000 Erkrankte |
| Tiefpunkt | f′ = 0, Wechsel von − nach + (oder f″ > 0) | keiner im Inneren, E(0) = 0 am Rand |
| linksgekrümmt | f″(x) > 0 | im Intervall [0; 5] |
| rechtsgekrümmt | f″(x) < 0 | im Intervall [5; 15] |
| Wendepunkt | f″ = 0 mit Vorzeichenwechsel | Tag 5, 500 Erkrankte, Zunahme 150 pro Tag |

**Bei Kosten:** degressiv heißt K″(x) < 0, die Grenzkosten fallen. Progressiv heißt K″(x) > 0, die Grenzkosten steigen. Die Kostenkehre ist der Wendepunkt von K, dort sind die Grenzkosten am kleinsten. Fixkosten K(0), variable Kosten K(x) − K(0), Stückkosten [[K(x) | x]], Grenzkosten K′(x), Gewinn = Erlös − Kosten.

**Typische Fehler bei der Matura:** die y-Koordinate mit f′ statt mit f berechnen, Extremstelle und Wendestelle verwechseln, jede Stelle mit f′(x) = 0 für einen Hoch- oder Tiefpunkt halten (Sattelpunkt!), Links- und Rechtskrümmung vertauschen.

**Smiley-Trick:** f″ > 0 ist positiv, der Mund lacht ∪: Linkskurve, das Lenkrad zeigt nach links. f″ < 0 ist negativ, der Mund ist traurig ∩: Rechtskurve, das Lenkrad zeigt nach rechts. Im Wendepunkt (f″ = 0) steht das Lenkrad gerade. Auch der Hochpunkt passt dazu: Er liegt oben im traurigen Mund ∩, also f″ < 0.""")

A('Selbsttest',['m6-kd-st-2aus5','m6-kd-st-zuord','m6-kd-st-kosten'])
kurvendiskussion=schritte

# ================= Lernpfad 6: Aufsuchen von Funktionen (M6) =================
# Johannes 24.12.2026, 10:08: Parameter a, b, c, d bestimmen, nicht nur Polynomfunktionen (k · √x, c/x, Exponentialfunktion),
# ganz leichter Einstieg mit direkter Proportionalität (8 kg kosten 10 €), Symmetrie ausnutzen (c + a · x²).
# 10:16: Technologiekomponente: Gleichungssysteme effizient mit GeoGebra und TI-Nspire lösen.
schritte=[]
g_apfel={'x':'x in kg','y':'P(x) in €','xmin':0,'xmax':10,'xstep':1,'ymin':0,'ymax':14,'ystep':2,
  'kurven':[{'name':'P','f':'1.25*x','von':0,'bis':10}],
  'marken':[{'x':8,'y':10,'t':'(8 | 10)','pos':'ol'}],
  'unter':'P(x) = 1,25 · x: eine Gerade durch den Ursprung und durch den Punkt (8 | 10).'}
T('Worum geht es?',"""Am Bauernmarkt kosten 8 kg Äpfel 10 €. Der Preis ist direkt proportional zur Masse.

**Wie lautet die Funktion P, die zu x kg Äpfeln den Preis in Euro angibt?**

[[Klick]]

[[Grafik 1]]

Direkt proportional heißt P(x) = k · x. Unbekannt ist nur der **Parameter** k. Die Information „8 kg kosten 10 €“ ist der Punkt (8 | 10), also P(8) = 10:

~ k · 8 = 10 | : 8
~ k = 1,25

Also P(x) = 1,25 · x: Ein Kilogramm kostet 1,25 €, 3 kg kosten P(3) = 3,75 €.

Das ist schon das ganze Prinzip des **Aufsuchens von Funktionen**: Der Funktionstyp ist bekannt, die Parameter nicht. Jede Information wird zu einer Gleichung für die Parameter. In diesem Lernpfad:
1. ein Parameter: k · x, k · √x und [[c | x]]
2. zwei Parameter: lineare Funktionen und Exponentialfunktionen
3. Symmetrie ausnutzen: a · x² + c
4. Bedingungen mit der Ableitung, zum Beispiel eine waagrechte Tangente
5. Gleichungssysteme mit GeoGebra und TI-Nspire lösen

Wie man Hoch- und Wendepunkte berechnet, kennst du aus dem [[Lernpfad: Kurvendiskussion]]. Hier geht es umgekehrt: Aus den Eigenschaften wird die Funktion.""",[g_apfel])

T('Ein Parameter verändert den Graphen',"""Jeder Wert von k gibt einen anderen Graphen. Nur einer davon geht durch den Punkt.

**Probier es aus:** Stelle mit dem Regler k so ein, dass der Graph durch den Punkt (8 | 10) geht. Probiere dann die anderen Funktionstypen. Bei c · aˣ und a · x² + c gibt es zwei Regler.

[[Klick]]

[[Animation parameterwahl]]

Unter dem Graphen steht die Gleichung mit den eingestellten Zahlen. Der Punkt wird **genau dann** grün, wenn die Gleichung stimmt. Darum muss man nicht probieren: Man kann die Gleichung lösen.

> **Grundprinzip: Funktionen aufsuchen**
> 1. Den Funktionstyp mit Parametern aufschreiben, zum Beispiel f(x) = k · √x.
> 2. Jede Information als Gleichung schreiben: Punkt (x | y) einsetzen heißt f(x) = y.
> 3. Man braucht so viele Gleichungen wie Parameter.
> 4. Die Gleichungen lösen, die Funktion angeben und die Probe machen.""")

g_pendel={'x':'l in m','y':'T(l) in s','xmin':0,'xmax':3,'xstep':0.5,'ymin':0,'ymax':4,'ystep':1,
  'kurven':[{'name':'T','f':'2*sqrt(x)','von':0,'bis':3}],
  'marken':[{'x':2.25,'y':3,'t':'(2,25 | 3)','pos':'ol'},{'x':0.25,'y':1,'t':'(0,25 | 1)','pos':'r'}],
  'unter':'T(l) = 2 · √l: Ein 2,25 m langes Pendel braucht 3 s, ein 25 cm langes Pendel 1 s.'}
g_fahrt={'x':'v in km/h','y':'t(v) in h','xmin':0,'xmax':150,'xstep':30,'ymin':0,'ymax':6,'ystep':1,
  'kurven':[{'name':'t','f':'180/x','von':25,'bis':150}],
  'marken':[{'x':90,'y':2,'t':'(90 | 2)','pos':'o'},{'x':120,'y':1.5,'t':'(120 | 1,5)','pos':'o'}],
  'unter':'t(v) = [[180 | v]]: doppelt so schnell heißt halb so lang (indirekt proportional).'}
T('Ein Parameter: Wurzel und Hyperbel',"""Ein Pendel braucht für eine Hin- und Herschwingung die Zeit T. Sie hängt von der Länge l ab: T(l) = k · √l (l in m, T in s). Ein 2,25 m langes Pendel braucht 3 s.

**Wie lang muss ein Pendel sein, das für eine Schwingung genau 1 s braucht?**

[[Klick]]

[[Grafik 1]]

Zuerst k aus dem Punkt (2,25 | 3):

~ k · √2,25 = 3 | √2,25 = 1,5
~ k · 1,5 = 3 | : 1,5
~ k = 2

Also T(l) = 2 · √l. Jetzt wird T(l) = 1 gesetzt:

~ 2 · √l = 1 | : 2
~ √l = 0,5 | quadrieren
~ l = 0,25

Ein 25 cm langes Pendel schwingt in 1 s hin und her. Das passt zur Physik: Dort gilt T = 2π · √(l : g) ≈ 2,0 · √l.

Ein Bus braucht für eine Strecke bei durchschnittlich 90 km/h genau 2 Stunden. Die Fahrzeit hängt von der Geschwindigkeit ab: t(v) = [[c | v]].

**Wie lange dauert die Fahrt mit 120 km/h?**

[[Klick]]

[[Grafik 2]]

~ [[c | 90]] = 2 | · 90
~ c = 180

c = 180 ist die Länge der Strecke in km. t(120) = [[180 | 120]] = 1,5: Die Fahrt dauert 1,5 Stunden.

> **Ein Parameter: Ein Punkt genügt**
> k · x: direkt proportional zu x. k · √x: direkt proportional zu √x.
> [[c | x]]: indirekt proportional (doppelt so groß, halb so viel).
> Punkt einsetzen und die Gleichung nach dem Parameter lösen.""",[g_pendel,g_fahrt])

A('Übung 1: Ein Parameter',['m6-fa-sicht','m6-fa-pumpen','m6-fa-param-k'])

g_taxi={'x':'x in km','y':'P(x) in €','xmin':0,'xmax':12,'xstep':1,'ymin':0,'ymax':25,'ystep':5,
  'kurven':[{'name':'P','f':'1.5*x+5','von':0,'bis':12}],
  'marken':[{'x':4,'y':11,'t':'(4 | 11)','pos':'ol'},{'x':10,'y':20,'t':'(10 | 20)','pos':'ol'},{'x':0,'y':5,'t':'Grundgebühr 5 €','pos':'r'}],
  'unter':'P(x) = 1,5 · x + 5: 5 € Grundgebühr und 1,50 € pro km.'}
g_bakt={'x':'t in h','y':'N(t)','xmin':0,'xmax':4,'xstep':1,'ymin':0,'ymax':3000,'ystep':500,
  'kurven':[{'name':'N','f':'300*2^x','von':0,'bis':4}],
  'marken':[{'x':1,'y':600,'t':'(1 | 600)','pos':'ol'},{'x':3,'y':2400,'t':'(3 | 2400)','pos':'ol'},{'x':0,'y':300,'t':'Anfang: 300','pos':'r'}],
  'unter':'N(t) = 300 · 2ᵗ: Die Zahl der Bakterien verdoppelt sich jede Stunde.'}
T('Zwei Parameter: zwei Informationen',"""Eine Taxifahrt kostet eine Grundgebühr und einen festen Betrag pro km. 4 km kosten 11 €, 10 km kosten 20 €.

**Wie hoch sind die Grundgebühr und der Preis pro km?**

[[Klick]]

[[Grafik 1]]

Der Ansatz ist eine lineare Funktion P(x) = k · x + d. Zwei Parameter brauchen zwei Gleichungen:

~ 4k + d = 11 | (I)
~ 10k + d = 20 | (II)

Subtrahierst du (I) von (II), fällt d weg:

~ 6k = 9 | : 6
~ k = 1,5

In (I) eingesetzt: 6 + d = 11, also d = 5. Die Grundgebühr ist 5 €, jeder km kostet 1,50 €: P(x) = 1,5 · x + 5.

Eine Bakterienkultur wächst exponentiell: N(t) = c · aᵗ (t in Stunden). Nach 1 Stunde sind es 600 Bakterien, nach 3 Stunden 2400.

**Wie viele waren es am Anfang, und mit welchem Faktor wächst die Kultur pro Stunde?**

[[Klick]]

[[Grafik 2]]

~ c · a = 600 | (I)
~ c · a³ = 2400 | (II)

Hier hilft **Dividieren**: (II) : (I), dann fällt c weg.

~ a² = 4 | √ (a > 0)
~ a = 2

In (I) eingesetzt: c · 2 = 600, also c = 300. Am Anfang waren es 300 Bakterien, ihre Zahl verdoppelt sich jede Stunde: N(t) = 300 · 2ᵗ.

> **Zwei Parameter: zwei Gleichungen**
> Lineare Funktion k · x + d: die Gleichungen subtrahieren, d fällt weg.
> Exponentialfunktion c · aˣ: die Gleichungen dividieren, c fällt weg.""",[g_taxi,g_bakt])

g_tor={'x':'x in m','y':'f(x) in m','xmin':-4,'xmax':4,'xstep':1,'ymin':0,'ymax':5,'ystep':1,
  'kurven':[{'name':'f','f':'-0.5*x^2+4.5','von':-3,'bis':3},{'name':'Lkw','p':[[-1.25,0],[-1.25,4],[1.25,4],[1.25,0]],'farbe':'#c0392b'}],
  'marken':[{'x':0,'y':4.5,'t':'S(0 | 4,5)','pos':'o'},{'x':3,'y':0,'t':'(3 | 0)','pos':'or'},{'x':-3,'y':0,'t':'(−3 | 0)','pos':'ol'},{'x':1.25,'y':3.72,'t':'f(1,25) ≈ 3,72','pos':'r'}],
  'unter':'Die y-Achse liegt in der Symmetrieachse des Tores: f(x) = −0,5 · x² + 4,5. Am Rand des Lkw ist das Tor nur 3,72 m hoch.'}
T('Symmetrie ausnutzen',"""[[Bild torbogen]]

Ein Tor hat die Form einer Parabel: unten 6 m breit, in der Mitte 4,5 m hoch.

**Passt ein Lkw durch, der 4 m hoch und 2,5 m breit ist, wenn er genau in der Mitte fährt?**

[[Klick]]

Zuerst brauchst du die Funktion. Lege die y-Achse in die Symmetrieachse des Tores. Dann ist die Parabel symmetrisch zur y-Achse, es kommen nur gerade Hochzahlen vor: f(x) = a · x² + c. Statt drei Parametern (a · x² + b · x + c) bleiben nur zwei.

[[Grafik 1]]

Der Scheitel S(0 | 4,5) liefert sofort c = 4,5. Der rechte Fuß (3 | 0) liefert a:

~ a · 9 + 4,5 = 0 | − 4,5
~ 9a = −4,5 | : 9
~ a = −0,5

Also f(x) = −0,5 · x² + 4,5. Der Lkw reicht von x = −1,25 bis x = 1,25. Dort ist das Tor nur f(1,25) = −0,5 · 1,5625 + 4,5 ≈ 3,72 m hoch. **Der 4 m hohe Lkw passt nicht durch**, obwohl das Tor 4,5 m hoch ist.

> **Symmetrie ausnutzen**
> Das Koordinatensystem geschickt legen: die y-Achse in die Symmetrieachse.
> Symmetrisch zur y-Achse: nur gerade Hochzahlen, zum Beispiel f(x) = a · x² + c oder a · x⁴ + b · x² + c.
> Symmetrisch zum Ursprung: nur ungerade Hochzahlen, zum Beispiel f(x) = a · x³ + c · x.""",[g_tor])

A('Übung 2: Zwei Parameter und Symmetrie',['m6-fa-wasser','m6-fa-algen','m6-fa-bruecke'])

T('Bedingungen mit der Ableitung',"""[[Bild skaterampe]]

Eine Skaterampe soll 4 m lang und 2 m hoch werden. Unten soll sie ohne Knick aus dem Boden kommen und oben ohne Knick in die Plattform übergehen.

**Welche Informationen stecken in dieser Beschreibung? Schreibe sie als Gleichungen.**

[[Klick]]

Für das Profil nimmt man eine Polynomfunktion 3. Grades mit dem Start bei x = 0:

~ f(x) = a · x³ + b · x² + c · x + d
~ f′(x) = 3a · x² + 2b · x + c

„Ohne Knick“ heißt: Die Tangente ist dort waagrecht, die Ableitung ist 0.

| Information | [[+]] Gleichung | [[++]] eingesetzt |
| Start am Boden | f(0) = 0 | d = 0 |
| unten waagrecht | f′(0) = 0 | c = 0 |
| oben 2 m hoch | f(4) = 2 | 64a + 16b + 4c + d = 2 |
| oben waagrecht | f′(4) = 0 | 48a + 8b + c = 0 |

[[Klick]]

Vier Parameter, vier Gleichungen: Das passt.

> **Eigenschaften in Gleichungen übersetzen**
> Der Graph geht durch P(2 | 5): f(2) = 5.
> Hoch- oder Tiefpunkt, waagrechte Tangente bei x = 1: f′(1) = 0.
> Steigung 3 an der Stelle 1: f′(1) = 3.
> Wendestelle bei x = 2: f″(2) = 0.
> Ein Hochpunkt H(1 | 4) liefert zwei Gleichungen: f(1) = 4 und f′(1) = 0.""")

T('Jede Bedingung schränkt ein',"""**Probier es aus:** Schalte die Bedingungen der Skaterampe nacheinander ein. Wie viele Graphen passen nach jeder Bedingung noch?

[[Klick]]

[[Animation bedingungen]]

Mit jeder Bedingung bleibt ein Parameter weniger frei. Erst mit vier Bedingungen gibt es genau eine Funktion. Beim Torbogen (drei Parameter) genügen drei Bedingungen, und b = 0 ergibt sich von selbst.

**Berechne die Funktion der Skaterampe.**

[[Klick]]

Mit c = 0 und d = 0 bleiben zwei Gleichungen:

~ 64a + 16b = 2 | (I)
~ 48a + 8b = 0 | (II)

Aus (II) folgt b = −6a. In (I) eingesetzt:

~ 64a − 96a = 2
~ −32a = 2 | : (−32)
~ a = −0,0625

und b = −6 · (−0,0625) = 0,375. Das Profil der Rampe ist f(x) = −0,0625 · x³ + 0,375 · x².

**Probe:** f(4) = −4 + 6 = 2 ✓ und f′(4) = −3 + 3 = 0 ✓""")

T('Gleichungssysteme mit Technologie',"""Bei vier Gleichungen wird das Lösen per Hand mühsam. Die Arbeitsteilung ist klar: **Das Übersetzen machst du, das Lösen darf die Technologie übernehmen.** Bei der Matura schreibst du die Gleichungen als Ansatz auf, das Ergebnis darf der Rechner liefern.

**GeoGebra** (CAS-Ansicht)
1. Funktion mit Parametern festlegen: f(x) := a*x^3 + b*x^2 + c*x + d
2. Jede Bedingung in eine eigene Zeile: f(0) = 0, f'(0) = 0, f(4) = 2, f'(4) = 0 (die Ableitung schreibst du mit Strich: f').
3. Die vier Zeilen markieren und auf „Löse“ (x =) klicken. Oder alles in einer Zeile: Löse({f(0) = 0, f'(0) = 0, f(4) = 2, f'(4) = 0}, {a, b, c, d})

Ergebnis: a = −[[1 | 16]], b = [[3 | 8]], c = 0, d = 0, also a = −0,0625 und b = 0,375.

**TI-Nspire CAS** (Calculator)
1. Define f(x)=a*x^3+b*x^2+c*x+d
2. Die Ableitung als eigene Funktion: Define f1(x)=derivative(f(x),x) (f1 steht für f′)
3. solve(f(0)=0 and f1(0)=0 and f(4)=2 and f1(4)=0,{a,b,c,d})

Statt „and“ geht auch die Vorlage für Gleichungssysteme (Menü Algebra, „Gleichungssystem lösen“): Dort trägst du jede Bedingung in eine eigene Zeile ein.

> **Technologie-Tipps**
> Das Mal-Zeichen nie weglassen: a*x, nicht ax. Sonst ist „ax“ eine neue Variable.
> Am TI-Nspire vorher alte Werte löschen (Menü Aktionen, „Lösche a–z“), sonst rechnet er mit gespeicherten Zahlen.
> So viele Bedingungen eingeben, wie es Parameter gibt.
> Bei Exponentialfunktionen liefert der Rechner auch a = −2. Nur a > 0 ist sinnvoll: Am TI-Nspire hilft der Zusatz „| a>0“ hinter solve(…).

**Probier es aus:** Gesucht ist eine Polynomfunktion 3. Grades mit dem Hochpunkt H(−1 | 4) und dem Tiefpunkt T(1 | 0). Gib die Gleichungen in GeoGebra oder am TI-Nspire ein.

[[Klick]]

Die vier Bedingungen sind f(−1) = 4, f′(−1) = 0, f(1) = 0 und f′(1) = 0. Löse({f(−1) = 4, f'(−1) = 0, f(1) = 0, f'(1) = 0}, {a, b, c, d}) liefert a = 1, b = 0, c = −3 und d = 2, also f(x) = x³ − 3x + 2.""")

A('Übung 3: Bedingungen und Technologie',['m6-fa-zuord','m6-fa-hochpunkt','m6-fa-symm3','m6-fa-tech'])

T('Das Wichtigste auf einen Blick',"""| Funktionstyp | Parameter | so findest du sie |
| k · x, k · √x, [[c | x]] | 1 | einen Punkt einsetzen |
| k · x + d (linear) | 2 | zwei Punkte, Gleichungen subtrahieren |
| c · aˣ (exponentiell) | 2 | zwei Punkte, Gleichungen dividieren |
| a · x² + c (symmetrisch) | 2 | Scheitel und ein weiterer Punkt |
| a · x³ + b · x² + c · x + d | 4 | vier Bedingungen, auch mit f′ und f″ |

| Information | Gleichung |
| Punkt P(2 | 5) liegt auf dem Graphen | f(2) = 5 |
| schneidet die y-Achse bei 3 | f(0) = 3 |
| Nullstelle bei 4 | f(4) = 0 |
| Extremstelle (waagrechte Tangente) bei 1 | f′(1) = 0 |
| Steigung 3 an der Stelle 1 | f′(1) = 3 |
| Wendestelle bei 2 | f″(2) = 0 |

**Typische Fehler:** beim Hochpunkt nur f′(1) = 0 aufschreiben und f(1) = 4 vergessen, x und y vertauschen (f(5) = 2 statt f(2) = 5), weniger Gleichungen als Parameter, bei Exponentialfunktionen subtrahieren statt dividieren, am Rechner „ax“ ohne Mal-Zeichen.""")

A('Selbsttest',['m6-fa-st-param','m6-fa-st-wende','m6-fa-st-temperatur'])
funktionen_aufsuchen=schritte

# ================= Lernpfad: Zufallsvariable und Wahrscheinlichkeitsverteilung (M6, WS 3.1, WS 2.2) =================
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

Fast sicher nicht (die Wahrscheinlichkeit dafür ist kleiner als 0,01 %), denn der Zufall schwankt. Was bedeutet dann „die Wahrscheinlichkeit für eine Sechs ist [[1 | 6]]“? Das zeigt dir eine Simulation, die tausendmal in Sekunden würfelt. Danach lernst du Schritt für Schritt Zufallsvariablen und ihre Verteilungen kennen: zuerst mit einem Würfel und einem Glücksrad, dann mit zwei Würfeln.""")

T('Würfeln im Zeitraffer',"""**Was erwartest du: Wie viele Sechser kommen bei 1000 Würfen ungefähr?** Würfle 10-mal, dann 100-mal, dann 1000-mal.

[[Animation wuerfeln]]

[[Klick]]

Nach 10 Würfen springen die Säulen und die Kurve noch wild. Nach 1000 Würfen liegen alle Säulen nahe bei [[1 | 6]] ≈ 0,167, es kommen also etwa 167 Sechser.

> **Gesetz der großen Zahlen**
> Die relative Häufigkeit
> ~ h = [[Anzahl der Treffer | Anzahl n der Versuche]]
> pendelt sich bei sehr vielen Versuchen bei der Wahrscheinlichkeit P ein. Genau gleich ist sie fast nie. Darum gilt bei vielen Versuchen
> ~ P ≈ h
> und bei n Versuchen erwartet man ungefähr n · P Treffer.

**So schätzt man Wahrscheinlichkeiten:** Ein Klemmbaustein landet bei 500 Würfen 175-mal auf den Noppen, also ist P(Noppen unten) ≈ [[175 | 500]] = 0,35. Ausrechnen wie beim Würfel kann man das nicht. Das kennst du schon aus dem M5-[[Lernpfad: Grundbegriffe der Wahrscheinlichkeit]].

**Denkfalle:** Kam lange keine Sechs, ist sie trotzdem nicht „fällig“. Der Würfel hat kein Gedächtnis.""")

A('Übung 1: Häufigkeit und Wahrscheinlichkeit',['m6-zv-gdgz','m6-zv-kronkorken'])

T('Ein Würfel: die Zufallsvariable',"""Du würfelst einmal mit einem fairen Würfel. Die Augenzahl nennen wir kurz **X**. **Welche Werte kann X annehmen? Und wie wahrscheinlich ist jeder Wert?**

[[Klick]]

X kann 1, 2, 3, 4, 5 oder 6 sein. Diese Werte bilden die **Wertemenge** W = {1, 2, 3, 4, 5, 6}. Jeder Wert hat die Wahrscheinlichkeit [[1 | 6]]. Übersichtlich in einer Tabelle:

| k | 1 | 2 | 3 | 4 | 5 | 6 | Σ |
| P(X = k) | [[1 | 6]] | [[1 | 6]] | [[1 | 6]] | [[1 | 6]] | [[1 | 6]] | [[1 | 6]] | 1 |

P(X = 3) liest man „die Wahrscheinlichkeit, dass X den Wert 3 annimmt“, also dass eine Drei fällt. In der Spalte Σ (großes griechisches Sigma) steht die Summe: Alle Wahrscheinlichkeiten zusammen ergeben 1, denn irgendeine Augenzahl fällt sicher.

**Summencheck:** Irgendeine Augenzahl fällt sicher. Darum ergeben alle Wahrscheinlichkeiten zusammen 1:

~ [[1 | 6]] + [[1 | 6]] + [[1 | 6]] + [[1 | 6]] + [[1 | 6]] + [[1 | 6]] = [[6 | 6]] = 1

> **Zufallsvariable und Wertemenge**
> Eine Zufallsvariable X ordnet jedem Ergebnis eines Zufallsversuchs eine Zahl zu, hier die Augenzahl.
> Die Wertemenge W enthält alle Werte, die X annehmen kann.""")

T('Das Glücksrad: die Verteilung',"""Beim Glücksrad am Schulfest ist X die Auszahlung in Euro. Hier sind die Werte nicht gleich wahrscheinlich.

[[Bild gluecksrad]]

**Welche Werte kann X annehmen, und wie wahrscheinlich ist jeder?**

[[Klick]]

Die Wertemenge ist W = {0, 3, 6}. Die Wahrscheinlichkeit eines Feldes ist sein Anteil am Kreis, also Winkel : 360°:

~ P(X = 0) = [[180° | 360°]] = [[1 | 2]]
~ P(X = 3) = [[120° | 360°]] = [[1 | 3]]
~ P(X = 6) = [[60° | 360°]] = [[1 | 6]]

Wieder in einer Tabelle:

| k | 0 | 3 | 6 | Σ |
| P(X = k) | [[1 | 2]] | [[1 | 3]] | [[1 | 6]] | 1 |

**Summencheck:** Der Zeiger bleibt sicher auf einem Feld stehen.

~ [[1 | 2]] + [[1 | 3]] + [[1 | 6]] = [[3 | 6]] + [[2 | 6]] + [[1 | 6]] = 1

> **Wahrscheinlichkeitsverteilung**
> Die Tabelle mit allen Werten k von X und ihren Wahrscheinlichkeiten P(X = k) heißt Wahrscheinlichkeitsverteilung von X. Man zeichnet sie auch als Stabdiagramm (Höhe des Stabs = Wahrscheinlichkeit).
> **Summencheck:**
> ~ Summe aller Wahrscheinlichkeiten = 1
> Beim Würfel sind alle Werte gleich wahrscheinlich (Gleichverteilung), beim Glücksrad nicht.

Ob sich das Spiel bei 2,50 € Einsatz lohnt, erfährst du hier: [[Lernpfad: Erwartungswert, Varianz und Standardabweichung]]""")

A('Übung 2: Wertemenge und Verteilung',['m6-zv-wertemenge','m6-zv-rad','m6-v-fehlend'])

T('Zwei Würfel: 36 Paare',"""Jetzt wirfst du zwei Würfel und addierst die Augen. X ist die Augensumme. **Welche Werte kann X annehmen? Sind alle gleich wahrscheinlich?**

[[Klick]]

Die Wertemenge ist W = {2, 3, …, 12}. Gleich wahrscheinlich sind diese 11 Werte aber nicht. Gleich wahrscheinlich sind die **Paare**: Damit man sie unterscheiden kann, denken wir uns einen roten und einen blauen Würfel. „Rot 1, blau 2“ ist ein anderes Paar als „rot 2, blau 1“. Das ergibt 6 · 6 = 36 Paare, jedes mit der Wahrscheinlichkeit [[1 | 36]].

[[Bild augenpaare]]

Die Summe 7 entsteht aus 6 Paaren, die Summe 2 nur aus einem (rot 1, blau 1):

~ P(X = 7) = [[6 | 36]] = [[1 | 6]]
~ P(X = 2) = [[1 | 36]]

**Denkfalle:** Mit [[1 | 11]] für jede Augensumme zu rechnen, ist falsch.""")

g_summe={'x':'k','y':'P(X = k)','xmin':1,'xmax':13,'xstep':1,'ymin':0,'ymax':0.2,'ystep':0.05,
  'kurven':[{'stab':True,'p':[[2,1/36],[3,2/36],[4,3/36],[5,4/36],[6,5/36],[7,6/36],[8,5/36],[9,4/36],[10,3/36],[11,2/36],[12,1/36]]}],
  'unter':'Stabdiagramm der Augensumme X zweier Würfel: ein Dach mit der Spitze bei 7'}
T('Die Verteilung der Augensumme',"""**Wie viele Paare gehören zur Augensumme 4, wie viele zur Augensumme 10?**

[[Klick]]

Je 3 Paare (rot, blau): Die Augensumme 4 entsteht aus (1, 3), (2, 2) und (3, 1), die Augensumme 10 aus (4, 6), (5, 5) und (6, 4). So zählst du im Raster für jede Augensumme die Paare ab und teilst durch 36. Das ergibt die Wahrscheinlichkeitsverteilung von X:

| k | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | Σ |
| Anzahl der Paare | 1 | 2 | 3 | 4 | 5 | 6 | 5 | 4 | 3 | 2 | 1 | 36 |
| P(X = k) | [[1 | 36]] | [[2 | 36]] | [[3 | 36]] | [[4 | 36]] | [[5 | 36]] | [[6 | 36]] | [[5 | 36]] | [[4 | 36]] | [[3 | 36]] | [[2 | 36]] | [[1 | 36]] | 1 |

**Summencheck:**

~ [[1 + 2 + 3 + 4 + 5 + 6 + 5 + 4 + 3 + 2 + 1 | 36]] = [[36 | 36]] = 1

Im Stabdiagramm bilden die Stäbe ein Dach mit der Spitze bei 7.

[[Grafik 1]]

**Probier es aus:** Würfle 1000-mal mit zwei Würfeln. Bilden die Säulen der relativen Häufigkeiten auch das Dach?

[[Animation augensumme]]""",[g_summe])

T('Mehrere Werte: addieren',"""**Wie wahrscheinlich ist eine Augensumme von höchstens 4?**

[[Klick]]

„Höchstens 4“ heißt X ≤ 4, also X = 2, 3 oder 4. Die Wahrscheinlichkeiten aus der Tabelle werden addiert:

~ P(X ≤ 4) = P(X = 2) + P(X = 3) + P(X = 4)
~  = [[1 | 36]] + [[2 | 36]] + [[3 | 36]] = [[6 | 36]] = [[1 | 6]]

Genauso bei „zwischen 5 und 7“: Beide Grenzen gehören dazu.

~ P(5 ≤ X ≤ 7) = [[4 + 5 + 6 | 36]] = [[15 | 36]] = [[5 | 12]]

> **Mehrere Werte zusammenfassen**
> Gehören zu einem Ereignis mehrere Werte, addiert man ihre Wahrscheinlichkeiten. Achte darauf, ob die Grenze dazugehört:
> | in Worten | kurz | Werte bei zwei Würfeln |
> | höchstens 4 | X ≤ 4 | 2, 3, 4 |
> | weniger als 4 | X < 4 | 2, 3 |
> | mindestens 10 | X ≥ 10 | 10, 11, 12 |
> | mehr als 10 | X > 10 | 11, 12 |
> | zwischen 5 und 7 | 5 ≤ X ≤ 7 | 5, 6, 7 |""")

A('Übung 3: Mehrere Werte',['m6-zv-summe','m6-zv-mindestens','m6-zv-param'])

T('Zum Schluss: das Gegenereignis',"""**Wie wahrscheinlich ist eine Augensumme von mindestens 4?**

[[Klick]]

Addieren geht, aber dazu brauchst du 9 Wahrscheinlichkeiten (4, 5, …, 12). Kürzer geht es mit dem Gegenteil: „Nicht mindestens 4“ heißt „höchstens 3“, das sind nur die Werte 2 und 3.

~ P(X ≤ 3) = [[1 + 2 | 36]] = [[3 | 36]]
~ P(X ≥ 4) = 1 − [[3 | 36]] = [[33 | 36]] = [[11 | 12]]

Warum 1 minus? Wegen des Summenchecks: Alle Wahrscheinlichkeiten zusammen ergeben 1. Was nicht zu „höchstens 3“ gehört, gehört zu „mindestens 4“.

> **Gegenereignis**
> Das Gegenereignis enthält alle Ergebnisse, die nicht zum Ereignis gehören. Es gilt:
> ~ P(Ereignis) = 1 − P(Gegenereignis)
> | Ereignis | Gegenereignis |
> | X ≥ 4 | X ≤ 3 |
> | X ≠ 7 | X = 7 |
> | mindestens eine Sechs | keine Sechs |""")

A('Übung 4: Gegenereignis',['m6-zv-gegen'])

T('Das Wichtigste auf einen Blick',"""| Begriff | Bedeutung |
| relative Häufigkeit h | Anzahl der Treffer : Anzahl der Versuche |
| Gesetz der großen Zahlen | Bei sehr vielen Versuchen pendelt sich h bei P ein, darum P ≈ h. |
| Zufallsvariable X | ordnet jedem Ergebnis eine Zahl zu |
| Wertemenge W | alle Werte, die X annehmen kann |
| Wahrscheinlichkeitsverteilung | Tabelle (oder Stabdiagramm) mit allen Werten k und P(X = k) |
| Summencheck | Alle Wahrscheinlichkeiten zusammen ergeben 1. |
| Gleichverteilung | Alle Werte sind gleich wahrscheinlich, wie beim Würfel. |
| mehrere Werte | Wahrscheinlichkeiten addieren |
| Gegenereignis | P(Ereignis) = 1 − P(Gegenereignis) |

**Typische Fehler:** an ein „fälliges“ Ergebnis glauben, die Augensummen für gleich wahrscheinlich halten ([[1 | 11]]), bei „höchstens 4“ die 4 vergessen, beim Gegenereignis die Grenze falsch setzen (das Gegenteil von X ≥ 4 ist X ≤ 3).""")

A('Selbsttest',['m6-zv-st-2aus5','m6-zv-st-zuord','m6-zv-st-tetraeder'])
zufallsvariable=schritte

# ================= Lernpfad: Erwartungswert, Varianz und Standardabweichung (M6, WS 3.1) =================
schritte=[]
T('Worum geht es?',"""Am Schulfest kostet eine Drehung 2,50 €. Dein Freund meint: „Auf der halben Scheibe gibt es Geld, und 6 € sind mehr als das Doppelte vom Einsatz.“

[[Bild gluecksrad]]

**Lohnt sich das Spiel auf lange Sicht?**

[[Klick]]

Nein: Wer oft spielt, verliert im Mittel 0,50 € pro Drehung. Hier lernst du, wie man das ohne tausend Drehungen berechnet und wie stark die Ergebnisse schwanken. Die Verteilung der Auszahlung X kennst du schon:

| k | 0 | 3 | 6 | Σ |
| P(X = k) | [[1 | 2]] | [[1 | 3]] | [[1 | 6]] | 1 |""")

T('Der Erwartungswert',"""**Wie viel Geld bekommt man bei 600 Drehungen ungefähr zurück?**

[[Klick]]

Jeder Wert kommt ungefähr 600 · P(X = k)-mal:

| k | 0 | 3 | 6 | Σ |
| P(X = k) | [[1 | 2]] | [[1 | 3]] | [[1 | 6]] | 1 |
| Anzahl bei 600 Drehungen | 300 | 200 | 100 | 600 |

Die gesamte Auszahlung, geteilt durch die 600 Drehungen, ergibt den Mittelwert pro Drehung:

~ Mittelwert = [[0 · 300 + 3 · 200 + 6 · 100 | 600]] = [[1200 | 600]] = 2

**Geht das auch ohne die 600?**

[[Klick]]

Ja. Teile jeden Summanden einzeln durch 600 und kürze. Aus [[300 | 600]] wird [[1 | 2]], also genau die Wahrscheinlichkeit:

~ Mittelwert = 0 · [[300 | 600]] + 3 · [[200 | 600]] + 6 · [[100 | 600]]
~  = 0 · [[1 | 2]] + 3 · [[1 | 3]] + 6 · [[1 | 6]] = 2

Die 600 hat sich weggekürzt. Übrig bleibt: jeden Wert mit seiner Wahrscheinlichkeit multiplizieren und alles addieren. Das gilt für jede Anzahl von Drehungen.

> **Erwartungswert**
> ~ E(X) = x₁ · P(X = x₁) + x₂ · P(X = x₂) + … + xₙ · P(X = xₙ)
> Dabei sind x₁, x₂, …, xₙ die Werte von X. E(X) ist der Mittelwert auf lange Sicht. Statt E(X) schreibt man auch μ (griechischer Buchstabe „mü“).
> Beim Mittelwert einer Liste gewichtet man mit den relativen Häufigkeiten, beim Erwartungswert mit den Wahrscheinlichkeiten.

**Probier es aus:** Drehe 1000-mal. Wo pendelt sich der Mittelwert ein?

[[Animation mittelwert]]

[[Klick]]

Bei 2 €. **Achtung:** E(X) ist nicht der häufigste Wert (das ist 0 €) und muss gar kein möglicher Wert sein: Beim Würfel ist E(X) = 3,5.""")

T('Faire Spiele',"""Der Gewinn ist Auszahlung minus Einsatz:

~ E(Gewinn) = E(X) − 2,50 = 2 − 2,50 = −0,50

Im Mittel verliert man 0,50 € pro Drehung, der Veranstalter verdient sie.

> **Faires Spiel**
> Ein Spiel ist fair, wenn der erwartete Gewinn 0 ist:
> ~ E(Gewinn) = 0
> Dann ist die erwartete Auszahlung gleich dem Einsatz.

**Mit Parameter:** Welcher Betrag a muss auf dem 60°-Feld stehen, damit das Spiel bei 2,50 € Einsatz fair ist?

[[Klick]]

~ 0 · [[1 | 2]] + 3 · [[1 | 3]] + a · [[1 | 6]] = 2,5
~ 1 + [[a | 6]] = 2,5 | − 1
~ [[a | 6]] = 1,5 | · 6
~ a = 9""")

A('Übung 1: Erwartungswert',['m6-ew-kirtag','m6-v-spiel','m6-ew-fair-param'])

T('Streuung: Glücksrad A gegen B',"""Glücksrad B zahlt mit der Wahrscheinlichkeit [[1 | 6]] 12 € aus, sonst nichts. Auch hier ist E(X) = 0 · [[5 | 6]] + 12 · [[1 | 6]] = 2 €. **Ist B also gleich gut wie A?** Drehe beide je 100-mal und vergleiche die Kurven ganz unten.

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

Auf lange Sicht zahlen beide 2 € pro Drehung. Aber bei A pendelt sich der Mittelwert schnell ein, bei B springt er bei jedem 12-€-Gewinn nach oben und sinkt dann wieder langsam ab. Der Grund: Bei A liegt jede Auszahlung höchstens 4 € vom Erwartungswert 2 € entfernt, bei B sind es bis zu 10 €.

> **Streuung**
> Zwei Zufallsvariablen können denselben Erwartungswert haben und trotzdem verschieden stark um ihn **streuen**. Bei B streuen die Auszahlungen stärker als bei A. Wie stark, misst man im nächsten Schritt mit einer Zahl.""")

T('Varianz und Standardabweichung',"""**Wie kann man mit einer Zahl angeben, wie stark die Auszahlungen streuen?**

[[Klick]]

Man nimmt für jeden Wert k den Abstand k − μ zum Erwartungswert μ = 2, quadriert ihn (damit sich plus und minus nicht aufheben) und gewichtet mit den Wahrscheinlichkeiten. Das ergibt die **Varianz** V(X).

[[Spalten]]

**Glücksrad A**

| k | 0 | 3 | 6 | Σ |
| k − μ | [[+]] −2 | [[++]] 1 | [[++]] 4 | |
| (k − μ)² | [[+]] 4 | [[++]] 1 | [[++]] 16 | |
| P(X = k) | [[1 | 2]] | [[1 | 3]] | [[1 | 6]] | 1 |

[[Klick]]

~ V(A) = 4 · [[1 | 2]] + 1 · [[1 | 3]] + 16 · [[1 | 6]] = 5

[[Spalte]]

**Glücksrad B**

| k | 0 | 12 | Σ |
| k − μ | [[+]] −2 | [[++]] 10 | |
| (k − μ)² | [[+]] 4 | [[++]] 100 | |
| P(X = k) | [[5 | 6]] | [[1 | 6]] | 1 |

[[Klick]]

~ V(B) = 4 · [[5 | 6]] + 100 · [[1 | 6]] = 20

[[/Spalten]]

[[Klick]]

Weil quadriert wurde, hat die Varianz die Einheit €². Darum zieht man noch die Wurzel. Das Ergebnis heißt **Standardabweichung** und wird mit dem griechischen Buchstaben σ („sigma“) geschrieben:

~ σ(A) = √5 ≈ 2,24 €
~~
~ σ(B) = √20 ≈ 4,47 €

Die Auszahlungen von A liegen typischerweise etwa 2,24 € vom Erwartungswert 2 € entfernt, die von B etwa 4,47 €, also doppelt so weit.

> **Varianz und Standardabweichung**
> ~ V(X) = (x₁ − μ)² · P(X = x₁) + … + (xₙ − μ)² · P(X = xₙ)
> ~ σ = √(V(X))
> Die Standardabweichung σ („sigma“) hat dieselbe Einheit wie X. Sie gibt an, wie weit die Werte typischerweise vom Erwartungswert μ entfernt liegen.

**Mit Technologie** (Listen in geschwungenen Klammern, Dezimalzahlen mit Punkt): In GeoGebra CAS werte := {0, 3, 6} und wk := {1/2, 1/3, 1/6}, dann liefert Skalarprodukt(werte, wk) den Erwartungswert 2 und Skalarprodukt((werte - 2)^2, wk) die Varianz 5. Am TI-Nspire genauso mit werte:={0,3,6}, wk:={1/2,1/3,1/6}, dotP(werte,wk) und dotP((werte-2)^2,wk).""")


A('Übung 2: Streuung',['m6-ew-rubbellos','m6-v-varianz','m6-ew-vergleich'])

T('Das Wichtigste auf einen Blick',"""| Begriff | Bedeutung |
| Erwartungswert E(X) | Summe aus Wert mal Wahrscheinlichkeit, Mittelwert auf lange Sicht |
| faires Spiel | E(Gewinn) = 0, die erwartete Auszahlung ist gleich dem Einsatz |
| Varianz V(X) | Summe aus (Wert − μ)² mal Wahrscheinlichkeit |
| Standardabweichung σ | √(V(X)), die typische Abweichung von μ, in der Einheit von X |

**Typische Fehler:** die Werte ohne Wahrscheinlichkeiten mitteln ((0 + 3 + 6) : 3 = 3 ist falsch), E(X) für den häufigsten Wert halten, beim Gewinn den Einsatz vergessen, Varianz und Standardabweichung verwechseln.""")

A('Selbsttest',['m6-ew-st-luecke','m6-ew-st-param','m6-ew-st-versicherung'])
erwartungswert=schritte

# --- M6 Kombinatorik: Fakultät und Binomialkoeffizient (Johannes 24.12., 12:48: „Ziel ist eigentlich nur der Binomialkoeffizient“,
#     Technologie dezent, kleinen Binomialkoeffizienten simulieren) ---
schritte=[]
T('Worum geht es?',"""Beim Lotto „6 aus 45“ kreuzt man 6 der 45 Zahlen an. **Wie viele verschiedene Tipps gibt es? Schätze: eher tausend, eine Million oder eine Milliarde?**

[[Bild lottoschein]]

[[Klick]]

Es sind über 8 Millionen. Alle aufzuschreiben ist aussichtslos. Hier lernst du, Möglichkeiten zu **zählen, ohne sie aufzulisten**: zuerst Reihenfolgen (Fakultät), dann Auswahlen (Binomialkoeffizient). Die Frage im Bild klärst du am Ende auch.""")

T('Reihenfolgen: die Fakultät',"""Anna, Ben, Cem und Dora stellen sich für ein Foto in eine Reihe. **Auf wie viele Arten geht das?**

[[Klick]]

Für den 1. Platz gibt es 4 Möglichkeiten, für den 2. Platz bleiben 3, dann 2, dann 1:

~ 4 · 3 · 2 · 1 = 24

> **Fakultät**
> ~ n! = n · (n − 1) · … · 2 · 1
> gelesen „n Fakultät“ (in Österreich auch „n Faktorielle“)
> So viele Arten gibt es, n verschiedene Dinge in eine Reihe zu ordnen. Außerdem ist 0! = 1.

Die Fakultät wächst sehr schnell: 5! = 120, aber 10! = 3 628 800. In GeoGebra und am TI-Nspire tippst du einfach 10! ein.

**Nur die ersten Plätze:** Laufen 8 Personen um Gold, Silber und Bronze, gibt es 8 · 7 · 6 = 336 Möglichkeiten. Man hört nach 3 Faktoren auf, weil nur 3 Plätze vergeben werden.""")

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

**Mit Technologie:** In GeoGebra nCr(5, 3) oder BinomialKoeffizient(5, 3), am TI-Nspire nCr(5,3).""")

T('Auswählen heißt auch weglassen',"""**Gibt es aus den 5 Personen mehr 3er-Teams oder mehr 2er-Teams?** Stell in der Simulation k = 2 ein.

[[Animation weglassen]]

[[Klick]]

Gleich viele: Jedes 3er-Team legt genau die 2 Personen fest, die nicht dabei sind, und umgekehrt.

~ [[5 über 3]] = [[5 über 2]] = 10

> **Rechenregeln**
> ~ [[n über k]] = [[n über n − k]]
> k auswählen ist dasselbe wie n − k weglassen. Außerdem gilt:
> ~ [[n über 0]] = [[n über n]] = 1
> ~ [[n über 1]] = n

Das spart Arbeit: [[20 über 18]] = [[20 über 2]] = [[20 · 19 | 2]] = 190.""")

A('Übung 1',['m6-kb-verein','m6-kb-turnier','m6-f-2aus5'])

T('Zurück zum Lotto',"""Ein Tipp ist eine Auswahl von 6 aus 45 Zahlen, die Reihenfolge der Ziehung spielt keine Rolle:

~ [[45 über 6]] = [[45 · 44 · 43 · 42 · 41 · 40 | 6!]] = 8 145 060

Mit Technologie geht es schneller: nCr(45, 6) liefert 8 145 060.

**Und die Frage vom Anfang: Hat der Tipp 1, 2, 3, 4, 5, 6 schlechtere Chancen?**

[[Klick]]

Nein. Jede der 8 145 060 Auswahlen wird gleich wahrscheinlich gezogen, also hat jeder Tipp dieselbe Chance auf einen Sechser:

~ P(Sechser) = [[1 | 8 145 060]] ≈ 0,000 000 12

Das ist etwa 1 zu 8 Millionen.

**Probier es im Kleinen aus:** Beim Mini-Lotto „3 aus 6“ gibt es [[6 über 3]] = 20 Tipps. Ziehe 1000-mal.

[[Animation minilotto]]

[[Klick]]

Der Tipp 1, 2, 3 kommt etwa gleich oft wie jeder andere, ungefähr 50-mal. Er wirkt nur besonders, weil er auffällt.""")

T('Plätze auswählen',"""Der Binomialkoeffizient zählt nicht nur Teams. **Eine Münze wird 4-mal geworfen. Wie viele Wurffolgen haben genau 2-mal Kopf?**

[[Klick]]

[[Bild wurffolgen]]

Eine Folge steht fest, sobald man weiß, auf welchen 2 der 4 Plätze Kopf liegt. Man wählt also 2 Plätze aus 4 aus: [[4 über 2]] = 6.

> **Plätze auswählen**
> Bei n Versuchen gibt es [[n über k]] Folgen mit genau k Treffern: Man wählt die k Plätze der Treffer aus den n Plätzen aus.

Das brauchst du später bei der Binomialverteilung: Bei 10 Würfen mit einem Würfel gibt es [[10 über 2]] = 45 Folgen mit genau 2 Sechsern.""")

A('Übung 2',['m6-kb-quiz','m6-kb-49','m6-kb-muenze'])

T('Das Wichtigste auf einen Blick',"""| Was wird gezählt? | Anzahl |
| n Dinge in eine Reihe ordnen | n! = n · (n − 1) · … · 2 · 1 |
| nur die ersten k Plätze besetzen | n · (n − 1) · … mit k Faktoren |
| k aus n auswählen, Reihenfolge egal | [[n über k]] |
| Folgen mit genau k Treffern bei n Versuchen | [[n über k]] |

Rechenregeln: [[n über k]] = [[n über n − k]], [[n über 0]] = [[n über n]] = 1. Technologie: n! und nCr(n, k).

**Typische Fehler:** bei einer Auswahl die Reihenfolge mitzählen (nicht durch k! dividiert), bei einer Reihenfolge wie dem Siegerpodest durch k! dividieren, [[n über k]] mit dem Bruch [[n | k]] verwechseln.""")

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

Mal 5, mal 7, selten 9 oder 10. Die Anzahl der Treffer X ist eine Zufallsvariable mit der Wertemenge {0, 1, 2, …, 10}. Hier lernst du, wie wahrscheinlich jeder dieser Werte ist, zum Beispiel **genau 9 Treffer**, und wie viele Treffer Ben im Mittel schafft.""")

TB('Lauter Treffer: die Multiplikationsregel',"""Jeder Freiwurf hat nur zwei Ausgänge: **Treffer T** mit der Wahrscheinlichkeit 0,6 oder **Fehlwurf F** mit der Wahrscheinlichkeit 1 − 0,6 = 0,4. Wir nehmen an, dass Ben bei jedem Wurf gleich gut trifft, egal wie der Wurf davor ausgegangen ist.

**Wie wahrscheinlich ist eine perfekte Serie mit 10 Treffern?**

[[Bild baum10a]]

Der vollständige Baum hätte 2[[^10]] = 1024 Pfade. Gezeichnet sind nur zwei. Zur Erinnerung:

> **Multiplikationsregel**
> Die Wahrscheinlichkeit eines Pfades ist das Produkt der Wahrscheinlichkeiten entlang des Pfades.

[[Klick]]

~ P(X = 10) = 0,6 · 0,6 · … · 0,6 = 0,6[[^10]] ≈ 0,006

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
> Ein Versuch mit zwei Ausgängen (Erfolg mit der Wahrscheinlichkeit p, Misserfolg mit 1 − p) wird n-mal unabhängig wiederholt. X ist die Anzahl der Erfolge. Dann gilt:
> ~ P(X = k) = [[n über k]] · p[[^k]] · (1 − p)[[^n − k]]
> | Faktor | Bedeutung |
> | p[[^k]] | k Erfolge |
> | (1 − p)[[^n − k]] | n − k Misserfolge |
> | [[n über k]] | Anzahl der Möglichkeiten, k Erfolge auf n Versuche zu verteilen |
> X heißt dann **binomialverteilt** mit n und p, kurz X ~ Bin(n, p).

Bens Trefferzahl ist binomialverteilt: X ~ Bin(n = 10, p = 0,6). Die Formel ist nach Jakob Bernoulli benannt.

[[Bild portraet-bernoulli]]""")

A('Übung 1',['m6-b-begriffe','m6-bv-einsetzen','m6-bv-param'])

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

**Summencheck:**

~ 0,0001 + 0,0016 + … + 0,0060 = 1

[[Klick]]

Am wahrscheinlichsten sind 6 Treffer, aber auch das nur mit rund 25 %: In drei von vier Serien trifft Ben eben nicht genau 6-mal.

**Probier es aus:** Lass Ben 1000 Serien werfen. Passen die blauen Säulen zu den schwarzen Strichen? Stell danach p = 0,5 ein. Was fällt dir auf?

[[Animation basketball-verteilung]]

[[Klick]]

Bei p = 0,5 ist die Verteilung symmetrisch um 5. Bei kleinem p liegen die hohen Stäbe links, bei großem p rechts.""",[g_ben])

TB('Höchstens und mindestens',"""**Wie wahrscheinlich trifft Ben höchstens 8-mal?**

[[Klick]]

„Höchstens 8“ heißt X ≤ 8, das sind die 9 Werte 0 bis 8. Schneller geht es mit dem Gegenereignis X ≥ 9, also 9 oder 10 Treffer:

~ P(X ≤ 8) = 1 − P(X = 9) − P(X = 10)
~  ≈ 1 − 0,0403 − 0,0060 ≈ 0,954

| in Worten | kurz | Werte |
| höchstens 8 | X ≤ 8 | 0, 1, …, 8 |
| mindestens 8 | X ≥ 8 | 8, 9, 10 |
| weniger als 8 | X < 8 | 0, 1, …, 7 |
| mehr als 8 | X > 8 | 9, 10 |

> **Mindestens ein Erfolg**
> ~ P(X ≥ 1) = 1 − P(X = 0) = 1 − (1 − p)[[^n]]
> Bei Ben: P(X ≥ 1) = 1 − 0,4[[^10]] ≈ 0,9999

**Mit Technologie** musst du nichts addieren:

| gesucht | GeoGebra | TI-Nspire |
| P(X = 9) | Binomial(10, 0.6, 9, false) | binomPdf(10, 0.6, 9) |
| P(X ≤ 8) | Binomial(10, 0.6, 8, true) | binomCdf(10, 0.6, 0, 8) |
| P(X ≥ 9) | 1 − Binomial(10, 0.6, 8, true) | binomCdf(10, 0.6, 9, 10) |

„true“ heißt in GeoGebra: alle Werte bis k zusammen. Binomial(10, 0.6) zeichnet das Stabdiagramm, der Wahrscheinlichkeitsrechner zeigt die Werte auch direkt an. Achtung: Dezimalpunkt statt Komma.""")

TB('Wie oft muss Ben werfen?',"""Jetzt ist die Anzahl n der Würfe gesucht. **Wie oft muss Ben mindestens werfen, damit er mit einer Wahrscheinlichkeit von mindestens 99 % wenigstens einmal trifft?**

[[Klick]]

„Wenigstens einmal treffen“ heißt X ≥ 1. Mit dem Gegenereignis „kein Treffer“ ist P(X ≥ 1) = 1 − 0,4[[^n]]. Das soll mindestens 0,99 sein:

~ 1 − 0,4[[^n]] ≥ 0,99 | − 1
~ −0,4[[^n]] ≥ −0,01 | · (−1)
~ 0,4[[^n]] ≤ 0,01 | ln
~ n · ln 0,4 ≤ ln 0,01 | : ln 0,4
~ n ≥ [[ln 0,01 | ln 0,4]] ≈ 5,03

Achtung: ln 0,4 ist negativ. Beim Multiplizieren oder Dividieren mit einer negativen Zahl dreht sich das Ungleichheitszeichen um.

Die Anzahl der Würfe ist eine ganze Zahl, also wird **aufgerundet: Ben braucht mindestens 6 Würfe.** Die Kontrolle zeigt, warum 5 nicht reicht:

| n | P(X ≥ 1) = 1 − 0,4[[^n]] |
| 5 | 0,9898, also zu wenig |
| 6 | 0,9959, das reicht |

> **„Wie oft“-Aufgaben**
> Wie oft muss man einen Versuch mindestens wiederholen, damit mit einer Wahrscheinlichkeit von mindestens q wenigstens ein Erfolg eintritt?
> ~ 1 − (1 − p)[[^n]] ≥ q
> Nach n auflösen (mit dem Logarithmus, Ungleichheitszeichen beachten) und auf die nächste ganze Zahl **aufrunden**.

**Mit Technologie:** Löse die Gleichung und runde auf: in GeoGebra CAS Löse(1 - 0.4^n = 0.99, n), am TI-Nspire solve(1-0.4^n=0.99,n). Beide liefern n ≈ 5,03, also 6 Würfe.""")

A('Übung 2',['m6-bv-worte','m6-bv-marie','m6-bv-wieoft','m6-bv-wieoft-param'])

TB('Erwartungswert und Standardabweichung',"""**Wie viele Treffer schafft Ben im Mittel pro Serie?**

[[Klick]]

Eigentlich logisch: Er trifft 60 % seiner Würfe, also im Mittel 60 % von 10 Würfen:

~ E(X) = n · p = 10 · 0,6 = 6

Mit der Formel aus dem [[Lernpfad: Erwartungswert, Varianz und Standardabweichung]] und der Tabelle kommt genau dasselbe heraus, nur viel mühsamer. Auch für die Varianz gibt es bei der Binomialverteilung eine kurze Formel:

> **Erwartungswert und Standardabweichung der Binomialverteilung**
> ~ E(X) = μ = n · p
> ~ V(X) = n · p · (1 − p)
> ~ σ = √(n · p · (1 − p))

Bei Ben ist σ = √(10 · 0,6 · 0,4) = √2,4 ≈ 1,55. Die Standardabweichung σ („sigma“) misst, wie stark die Trefferzahlen um den Erwartungswert μ („mü“) streuen.

**Probier es aus:** Lass Ben 1000 Serien werfen. In wie vielen Serien liegt X im orangen Band zwischen μ − σ ≈ 4,45 und μ + σ ≈ 7,55?

[[Animation basketball-sigma]]

[[Klick]]

In rund zwei Dritteln der Serien trifft Ben 5-, 6- oder 7-mal: P(5 ≤ X ≤ 7) ≈ 0,67.

**Und wenn Ben trainiert und 80 % trifft?** Dann ist E(X) = 8 und σ = √1,6 ≈ 1,26: Er trifft öfter, und die Trefferzahlen streuen weniger. Stell es in der Simulation ein.""")

TB('Wann ist X binomialverteilt?',"""**Darf man die Bernoulli-Formel immer verwenden, wenn etwas gezählt wird?** Nur, wenn die Situation so aufgebaut ist wie Bens Serie:

> **X ist binomialverteilt, wenn …**
> | Bedingung | bei Ben |
> | ein Versuch n-mal wiederholt wird, n steht fest | 10 Würfe |
> | jeder Versuch nur zwei Ausgänge hat | Treffer oder Fehlwurf |
> | die Erfolgswahrscheinlichkeit p immer gleich bleibt | immer 0,6 |
> | sich die Versuche nicht beeinflussen (unabhängig) | Ben bleibt gleich gut |
> X ist dabei die Anzahl der Erfolge.

Bei Ben ist das ein **Modell**: Wird er nervös oder müde, stimmt es nicht mehr ganz.

Typisch ist das Ziehen aus einer Urne. Sie enthält 6 rote und 4 weiße Kugeln, also wieder p = 0,6 für Rot. Es wird 3-mal gezogen, X ist die Anzahl der roten Kugeln.

[[Bild urnen]]

[[Spalten]]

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

Technologie: GeoGebra Binomial(n, p, k, false) für P(X = k) und Binomial(n, p, k, true) für P(X ≤ k), am TI-Nspire binomPdf und binomCdf.

**Typische Fehler:** den Binomialkoeffizienten vergessen (das ist nur ein einzelner Pfad), „höchstens“ und „weniger als“ verwechseln, bei „mindestens einer“ Wahrscheinlichkeiten addieren statt mit dem Gegenereignis zu rechnen, bei „Wie oft“ abrunden oder das Ungleichheitszeichen nicht umdrehen, Varianz und Standardabweichung verwechseln, ohne Zurücklegen trotzdem mit der Binomialverteilung rechnen.""")

A('Selbsttest',['m6-bv-st-2aus5','m6-bv-st-luecke','m6-bv-st-kugeln','m6-bv-st-wuerfel'])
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

So geht es jeden Tag weiter: **die Hälfte vom Vortag plus 100 mg.**

| Tag n | Wirkstoff direkt nach der Einnahme in mg |
| 0 | 100 |
| 1 | 0,5 · 100 + 100 = 150 |
| 2 | 0,5 · 150 + 100 = 175 |
| 3 | 0,5 · 175 + 100 = 187,5 |
| 4 | 0,5 · 187,5 + 100 = 193,75 |

Kurz schreibt man xₙ für die Menge am Tag n. Dann ist xₙ₊₁ (gelesen „x n plus 1“) die Menge am nächsten Tag. x₀ = 100 ist der Startwert.

> **Differenzengleichung**
> Eine Differenzengleichung sagt, wie man aus einem Wert xₙ den nächsten Wert xₙ₊₁ berechnet:
> ~ xₙ₊₁ = 0,5 · xₙ + 100
> Mit dem Startwert, hier x₀ = 100, rechnet man Schritt für Schritt weiter.

**Warum heißt sie Differenzengleichung?** Man kann sie auch so umschreiben, dass sie die Änderung von einem Tag zum nächsten angibt, also die Differenz xₙ₊₁ − xₙ:

~ xₙ₊₁ − xₙ = 100 − 0,5 · xₙ

Von Tag 0 auf Tag 1 kommen 100 − 50 = 50 mg dazu, von Tag 1 auf Tag 2 nur mehr 100 − 75 = 25 mg.""")

TB('Wohin führt das? Das Gleichgewicht',"""Die Zunahme wird jeden Tag kleiner: 50 mg, 25 mg, 12,5 mg, … **Gibt es eine Menge, bei der sich gar nichts mehr ändert?**

[[Klick]]

Dann wäre die Menge am nächsten Tag gleich groß wie heute: xₙ₊₁ = xₙ. Nenne diesen Wert x und setze ihn ein:

~ x = 0,5 · x + 100 | − 0,5 · x
~ 0,5 · x = 100 | : 0,5
~ x = 200

Bei 200 mg baut der Körper über Nacht genau 100 mg ab, und die neue Tablette bringt genau 100 mg. **Der Wirkstoff sammelt sich also nicht immer weiter an: Die Menge nähert sich 200 mg**, erreicht den Wert aber nie ganz. So soll es bei einem Medikament auch sein.

> **Gleichgewicht**
> Ändert sich der Wert nicht mehr, ist xₙ₊₁ = xₙ = x:
> ~ x = 0,5 · x + 100 ⇒ x = 200
> Liegt der Faktor vor xₙ zwischen 0 und 1, nähern sich die Werte dem Gleichgewicht.

**Probier es aus:** Was passiert, wenn die Patientin 150 mg pro Tag nimmt (b = 150)? Und wenn ihr Körper über Nacht nur 40 % abbaut (a = 0,6)? Stell es mit den Reglern ein.

[[Animation differenzen]]

[[Klick]]

Mit 150 mg pro Tag pendelt sich die Menge bei 300 mg ein. Baut der Körper nur 40 % ab, liegt das Gleichgewicht bei 250 mg: Aus x = 0,6 · x + 100 folgt 0,4 · x = 100.""")

A('Übung 1',['m6-dg-chlor','m6-dg-rehe','m6-dg-dosis'])

TB('Linear, exponentiell und dazwischen',"""Lineares und exponentielles Wachstum kennst du schon. Auch sie lassen sich als Differenzengleichung schreiben. Der Unterschied steckt in der absoluten und der relativen Änderung (siehe [[Lernpfad: Änderungsraten]]):

| Modell | Gleichung | Was bleibt gleich? |
| linear | xₙ₊₁ = xₙ + d | Änderung d |
| exponentiell | xₙ₊₁ = a · xₙ | Faktor a |
| gemischt | xₙ₊₁ = a · xₙ + b | nichts |

Linear bleibt die absolute Änderung gleich, exponentiell die relative. Beim gemischten Modell hängt die Änderung von xₙ ab.

**Beispiele:** Ins Sparschwein kommen jede Woche 5 €: xₙ₊₁ = xₙ + 5. Bakterien vermehren sich um 10 % pro Stunde: xₙ₊₁ = 1,1 · xₙ. Beim Medikament wird halbiert, und 100 mg kommen dazu: xₙ₊₁ = 0,5 · xₙ + 100.

**Probier es aus:** Wähle in der Animation „linear“, „exponentiell“ und „Abnahme“. Woran erkennst du die Modelle an den Punkten?

[[Animation differenzen]]

[[Klick]]

Linear: Die Punkte liegen auf einer Geraden, die Abstände sind immer gleich. Exponentiell: Die Abstände wachsen oder schrumpfen bei jedem Schritt mit demselben Faktor. Gemischt mit 0 < a < 1: Die Punkte nähern sich dem Gleichgewicht.

Bei linearen und exponentiellen Modellen geht es auch ohne Schritt für Schritt: xₙ = x₀ + n · d bzw. xₙ = x₀ · aⁿ.""")

TB('Aus dem Text aufstellen',"""In einem Teich leben 1\u00a0000 Fische. Ohne Fischen würde der Bestand pro Jahr um 10 % wachsen. Jedes Jahr werden nach dem Zuwachs 150 Fische gefangen. **Stelle eine Differenzengleichung für die Anzahl xₙ nach n Jahren auf.**

[[Klick]]

Zuerst der Zuwachs um 10 %, also Faktor 1,1, dann der Fang:

~ xₙ₊₁ = 1,1 · xₙ − 150

Der Startwert ist x₀ = 1\u00a0000. Die Reihenfolge zählt: Würde zuerst gefangen, wäre es xₙ₊₁ = 1,1 · (xₙ − 150).

**Kann man auf Dauer jedes Jahr 150 Fische fangen?**

[[Klick]]

| n | 0 | 1 | 2 | 3 |
| xₙ | 1\u00a0000 | 950 | 895 | 834,5 |

Der Bestand sinkt, und zwar immer schneller. Das Gleichgewicht liegt bei 1\u00a0500 Fischen (aus x = 1,1 · x − 150 folgt 0,1 · x = 150). Weil der Faktor 1,1 größer als 1 ist, entfernen sich die Werte davon: Unter 1\u00a0500 Fischen ist der Zuwachs kleiner als der Fang. Im 12. Jahr wäre der Teich leer.

> **Differenzengleichung aufstellen**
> Um 10 % mehr: Faktor 1,1. Um 10 % weniger: Faktor 0,9.
> Feste Mengen dazu oder weg: + b oder − b.
> Zuerst multiplizieren, dann addieren heißt a · xₙ + b. Auf die Reihenfolge im Text achten.

**Wie viele Fische darf man höchstens fangen, damit der Bestand nicht sinkt?**

[[Klick]]

Höchstens so viele, wie dazukommen: 10 % von 1\u00a0000, also 100 Fische pro Jahr.

**Mit Technologie:** In GeoGebra liefert Iterationsliste(1.1x - 150, 1000, 12) die Werte x₀ bis x₁₂. Am TI-Nspire tippst du 1000 und Enter, dann 1.1·ans − 150 und drückst mehrmals Enter. In einer Tabellenkalkulation ziehst du die Formel =1,1*A1-150 nach unten.""")

A('Übung 2',['m6-dg-kredit','m6-dg-aenderung','m6-dg-param'])

TB('Das Wichtigste auf einen Blick',"""| Was? | So geht es |
| Differenzen\u00adgleichung | sagt, wie man aus xₙ den nächsten Wert xₙ₊₁ berechnet, z. B. xₙ₊₁ = 0,5 · xₙ + 100 |
| Startwert | x₀, damit rechnet man Schritt für Schritt weiter |
| Änderung pro Schritt | xₙ₊₁ − xₙ |
| linear | xₙ₊₁ = xₙ + d: absolute Änderung konstant |
| exponentiell | xₙ₊₁ = a · xₙ: relative Änderung konstant |
| Gleichgewicht | xₙ₊₁ = xₙ = x setzen und nach x lösen |
| Verhalten | 0 < a < 1: Die Werte nähern sich dem Gleichgewicht. a > 1: Sie entfernen sich davon. |
| aufstellen | um 10 % mehr: Faktor 1,1, um 10 % weniger: Faktor 0,9, Reihenfolge beachten |

Technologie: GeoGebra Iterationsliste(Funktion, Startwert, Anzahl), am TI-Nspire mit ans, oder eine Tabellenkalkulation.

**Typische Fehler:** mit dem Prozentsatz statt mit dem Faktor rechnen (0,2 statt 0,8), die Reihenfolge vertauschen (a · (xₙ + b) statt a · xₙ + b), den festen Summanden vergessen, beim zweiten Schritt wieder mit x₀ rechnen.""")

A('Selbsttest',['m6-dg-st-2aus5','m6-dg-st-luecke','m6-dg-st-see'])
differenzengleichungen=schritte


v=[{'id':'v-m6-aenderungsraten','m':6,'v':11,'neu':'Fassung 11: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 10: Formeln in den Merkboxen zentriert in eigener Zeile. Fassung 9: Übung 2 mit einer kurzen Aufgabe mit Parametern (mittlere Änderungsrate von x² zwischen a und b). Fassung 8: Die Sekante bleibt eine Sekante, solange B nicht auf A liegt. Tangente und Limes-Schreibweise kommen erst beim Grenzwert, dort mit verschiebbarem Punkt B. Fassung 7: Präsentation: Die Lösung kommt erst per Klick, die Schreibfläche steht zwischen Frage und Lösung. Fassung 6: Selbsttest mit einer Aufgabe auf Kompensationsprüfungsniveau (Temperatur an einem Sommertag, Teile a bis d). Rechnungen wie 3*4^2 zählen als Antwort. Davor (Fassung 5): Wichtige Ergebnisse stehen in farbigen Merkboxen, Diagramme am PC neben dem Text. Übungen fragen Zwischenschritte ab (f(a), f(b), Δx, Δf), neue Aufgabe mit negativer Änderungsrate.',
   'titel':'Änderungsraten','beschr':'Von der absoluten und relativen Änderung über die mittlere Änderungsrate (Sekante) zur momentanen Änderungsrate (Tangente, Grenzwert). Etwa 75 Minuten.','schritte':aenderungsraten},
  {'id':'v-m6-differenzengleichungen','m':6,'v':1,'neu':'Fassung 1: Medikament mit täglicher Einnahme als roter Faden, Gleichgewicht, lineare und exponentielle Modelle, Aufstellen aus dem Text (Fischteich), Animation mit Reglern.',
   'titel':'Differenzengleichungen','beschr':'Schritt für Schritt rechnen (AN 1.4): Eine Patientin nimmt täglich 100 mg, über Nacht wird die Hälfte abgebaut. Differenzengleichung xₙ₊₁ = a · xₙ + b, Änderung pro Schritt, Gleichgewicht („sammelt sich der Wirkstoff an?“), lineare und exponentielle Modelle, Aufstellen aus dem Text (Fischteich, Kredit), mit Technologie. Eine Animation mit Reglern. Etwa 40 Minuten.','schritte':differenzengleichungen},
  {'id':'v-m6-ableitungsregeln','m':6,'v':11,'neu':'Fassung 11: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 10: Porträt von Leonhard Euler bei eˣ. Fassung 9: Die Regeln stehen in den Merkboxen zentriert in eigener Zeile. Fassung 8: Neue Folien „Die Ableitung von f(k · x)“ (Video vom Auto, doppelt so schnell) und „eˣ, sin und cos ableiten“ (mit Tangenten-Werkzeug), Übung 6 mit 5 Aufgaben (auch mit Parametern, Schwingung); Merkbox ergänzt. Damit ist AN 2.1 vollständig. Fassung 7: Neue Übung 4 mit Parametern (freier Fall mit g, a · x² + b · x + c, Steigung 0 bei x² − k · x), Potenzregel auch für die n-te Wurzel, Tangente genauer erklärt (der Graph verläuft entlang der Tangente, nicht das Auto), g ≈ 10 m/s². Fassung 6: Kurz dazu: Potenzregel für Brüche und Wurzeln (negative und gebrochene Hochzahlen) und Ableiten mit Technologie (GeoGebra, TI-Nspire), Übung 4 mit zwei Aufgaben. Fassung 5: Präsentation: Die Lösung kommt erst per Klick, die Schreibfläche steht zwischen Frage und Lösung. Fassung 4: Ableitungen werden als ganzer Term eingetippt (z. B. 3x^2), Rechnungen wie 3*4^2 zählen als Antwort, Selbsttest auf Kompensationsprüfungsniveau (Drohne). Fassung 3: Die Tangente wird als „Weiterfahren mit gleicher Geschwindigkeit“ erklärt, auch live im Werkzeug beim Ziehen von P. Davor (Fassung 2): Merkboxen, gut lesbares Steigungsdreieck, Zwischenschritte in den Übungen.',
   'titel':'Ableitungsregeln','beschr':'Von der Ableitungsfunktion zu den Regeln für Potenzen, Faktoren, Konstanten und Summen, dazu f(k · x), eˣ, sin und cos, kurz auch Brüche, Wurzeln und Ableiten mit Technologie. Mit Auto, fallendem Stein und senkrechtem Wurf. Etwa 80 Minuten.','schritte':ableitungsregeln},
  {'id':'v-m6-ableitung-anwenden','m':6,'v':3,'neu':'Fassung 3: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 2: Tangente und lineare Näherung stehen in den Merkboxen zentriert in eigener Zeile.',
   'titel':'Mit der Ableitung arbeiten','beschr':'Die Ableitungsfunktion im Einsatz: momentane Änderungsraten berechnen und deuten, Stellen mit vorgegebener Steigung finden, Tangente und lineare Näherung („was wäre, wenn es gleichmäßig weiterginge?“). Mit Sonnenblume, Kosten, Wasser, Straße und Bakterien, drei Animationen. Etwa 60 Minuten.','schritte':ableitung_anwenden},
  {'id':'v-m6-graphisch-ableiten','m':6,'v':1,
   'titel':'Graphisch ableiten','beschr':'Den Graphen von f′ aus dem Graphen von f skizzieren und umgekehrt vom Graphen von f′ auf f schließen: Monotonie, Hoch-, Tief- und Sattelpunkte, Wendestellen. Graphen zuordnen wie bei der Matura. Mit zwei Wanderungen und einem Freibad, drei Animationen (eine zum Selbstzeichnen). Etwa 60 Minuten.','schritte':graphisch_ableiten},
  {'id':'v-m6-kurvendiskussion','m':6,'v':9,'neu':'Fassung 9: Bedingungen für Monotonie, Krümmung und Hoch- oder Tiefpunkt in den Merkboxen zentriert in eigener Zeile. Fassung 8: Hoch- oder Tiefpunkt mit der zweiten Ableitung jetzt auf der Auto-Folie (Beispiel x³ − 3x, Merkbox). Fassung 7: Monotonie- und Krümmungsbereiche in Intervallschreibweise, nach dem Abspielen auch in den Animationen; Randstellen gehören zu beiden Intervallen. Fassung 6: Übung 3 nebenbei mit weiteren Kostenbegriffen: Fixkosten, variable Kosten, Stückkosten und Gewinn = Erlös − Kosten (neue Aufgabe Mosterei, Stückkosten auch bei der Kostenkehre). Fassung 5: Die Funktionsterme E(t), E′(t) und E″(t) stehen auf den Rechenfolien. Auf der Folie „Wendepunkte“ zeigt ein Graph den Sattelpunkt von x³. Die Monotonie-Animation kann den Graphen von E′ einblenden (Nullstellen von E′ bei den Extremstellen), die Krümmungs-Animation den Graphen von E″ (Nullstelle bei der Wendestelle). Fassung 4: Kosten mit einer Menge ohne Lücken (Kieswerk, x in Tonnen; Übungen in Litern bzw. ME und GE, Selbsttest Farbmanufaktur), weil Stückzahlen keine durchgehende Funktion ergeben. Fassung 3: Neue Folie „Kosten: degressiv oder progressiv?“ (Kieswerk, x in Tonnen: Grenzkosten mit dem Tangenten-Werkzeug, Kostenkehre = Wendepunkt, Auto auf der Kostenstraße) und „Übung 3: Kosten“ mit drei leichten Aufgaben. Davor Fassung 2: Monotonie mit Animation: Ein Tangentenstück läuft am Graphen entlang (grün steigt, rot fällt), darunter entsteht die Vorzeichenleiste von E′. Knopf „Losfahren“ und Regler der Auto-Animation stehen jetzt gleich unter dem Bild, das Auto lässt sich auch ziehen. Technologie zuerst im CAS-Fenster (GeoGebra Löse(f\'(t) = 0, t) und Löse(f\'\'(t) = 0, t), TI-Nspire solve), Extremum(f) und Wendepunkt(f) nur als Schnelltrick zum Kontrollieren. Beschriftungen in den Grafiken weichen dem Graphen aus.',
   'titel':'Kurvendiskussion','beschr':'Monotonie, Hoch- und Tiefpunkte, Links- und Rechtskrümmung und Wendepunkte mit f′ und f″ berechnen und deuten. Roter Faden Grippewelle („die Welle ist gebrochen“), degressive und progressive Kosten mit Kostenkehre, zwei Animationen (Auto auf der Straße mit Lenkrad und Smiley-Trick, Kurvendiskussion mit Reglern). Etwa 70 Minuten.','schritte':kurvendiskussion},
  {'id':'v-m6-funktionen-aufsuchen','m':6,'v':2,
   'neu':'Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken.',
   'titel':'Aufsuchen von Funktionen','beschr':'Parameter aus Informationen bestimmen: vom leichten Einstieg mit direkter Proportionalität (8 kg Äpfel kosten 10 €) über k · √x, c : x, lineare und Exponentialfunktionen bis zu Symmetrie (Torbogen) und Bedingungen mit der Ableitung (Skaterampe). Gleichungssysteme mit GeoGebra CAS und TI-Nspire CAS, zwei Animationen (Parameter einstellen, Bedingungen einschalten). Etwa 70 Minuten.','schritte':funktionen_aufsuchen},
  {'id':'v-m6-zufallsvariable','m':6,'v':4,'neu':'Fassung 4: Verteilungstabellen mit Summenspalte (immer 1), Klemmbaustein landet am häufigsten auf den Noppen. Fassung 3: Klemmbaustein statt Reißnagel, Gesetz der großen Zahlen wie im M5-Lernpfad „Grundbegriffe der Wahrscheinlichkeit“. Fassung 2: Schritt für Schritt neu aufgebaut. Zufallsvariable und Wertemenge zuerst an einem Würfel, die Verteilung am Glücksrad, immer mit Tabelle und Summencheck. Dann zwei Würfel (Raster mit rotem und blauem Würfel, Verteilungstabelle), mehrere Werte addieren und erst zum Schluss das Gegenereignis. Neue Übungen.',
   'titel':'Zufallsvariable und Wahrscheinlichkeitsverteilung','beschr':'Vom Würfeln zur Verteilung, Schritt für Schritt: relative Häufigkeit und Gesetz der großen Zahlen (Simulation im Zeitraffer), Zufallsvariable und Wertemenge an einem Würfel, Wahrscheinlichkeitsverteilung am Glücksrad, immer mit Tabelle und Summencheck. Dann die Augensumme zweier Würfel, mehrere Werte addieren und zuletzt das Gegenereignis. Etwa 60 Minuten.','schritte':zufallsvariable},
  {'id':'v-m6-erwartungswert','m':6,'v':4,'neu':'Fassung 4: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 3: Verteilungstabellen mit Summenspalte (immer 1). Fassung 2: Verteilungen als Tabelle, beim Erwartungswert die Rechnung mit 600 Drehungen und wie sie sich zur Formel kürzt. Streuung zweispaltig (Glücksrad A links, B rechts, je eigene Simulation), danach Varianz und Standardabweichung mit Tabelle der Abstände; μ und σ werden in Worten eingeführt. Formeln in den Merkboxen zentriert.',
   'titel':'Erwartungswert, Varianz und Standardabweichung','beschr':'Glücksrad am Schulfest: Erwartungswert als Mittelwert auf lange Sicht (Simulation), faire Spiele auch mit Parameter, Varianz und Standardabweichung als Maß der Streuung (Glücksrad A gegen B), Berechnung mit Skalarprodukt in GeoGebra CAS und dotP am TI-Nspire. Etwa 45 Minuten.','schritte':erwartungswert},
  {'id':'v-m6-kombinatorik','m':6,'v':2,'neu':'Fassung 2: Formeln in den Merkboxen zentriert in eigener Zeile.',
   'titel':'Kombinatorik: Fakultät und Binomialkoeffizient','beschr':'Zählen, ohne aufzulisten: Reihenfolgen mit der Fakultät, Auswahlen mit dem Binomialkoeffizienten (Simulation: jedes Team kommt k!-mal vor), Symmetrie (auswählen heißt weglassen), Lotto 6 aus 45 mit Mini-Lotto-Simulation, Plätze auswählen als Vorbereitung auf die Binomialverteilung. Mit n! und nCr in GeoGebra und am TI-Nspire. Etwa 40 Minuten.','schritte':kombinatorik},
  {'id':'v-m6-binomialverteilung','m':6,'v':4,'neu':'Fassung 4: Porträt von Jakob Bernoulli. Fassung 3: Verteilungstabellen mit Summenzeile (immer 1). Fassung 2: „Produktsatz“ heißt jetzt wie im Grundkompetenzkatalog „Multiplikationsregel“. Fassung 1: Ben wirft Freiwürfe mit 60 % Trefferquote. Simulation, unvollständiger Baum mit Multiplikationsregel, Bernoulli-Formel Schritt für Schritt, Verteilung, Gegenereignis, „Wie oft“-Aufgaben, Erwartungswert und Standardabweichung, mit und ohne Zurücklegen.',
   'titel':'Binomialverteilung','beschr':'Ben wirft Serien von 10 Freiwürfen mit Trefferquote 60 % (Basketball-Simulation): unvollständiger Baum und Multiplikationsregel (10 Treffer, 9 Treffer, 8 Treffer), Bernoulli-Formel, ganze Verteilung als Tabelle und Stabdiagramm mit Simulation vieler Serien, höchstens und mindestens mit dem Gegenereignis, „Wie oft muss Ben werfen?“ (Mindestanzahl mit Logarithmus), Erwartungswert n · p und Standardabweichung, wann X binomialverteilt ist (mit und ohne Zurücklegen). Mit Binomial in GeoGebra und binomPdf/binomCdf am TI-Nspire. Etwa 50 Minuten.','schritte':binomialverteilung}]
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
import mathe_pfade_u1  # Unterstufe, 1. Klasse (29.12.2026)
v += mathe_pfade_u1.PFADE
# M6: Aufgabenpakete (Hausübung für etwa eine Woche) zu jedem Lernpfad, Johannes 25.12.2026, 17:05
PKV_M6 = 1
PKNEU_M6 = 'Fassung 1: Hausübung für etwa eine Woche, ein, zwei leichte Aufgaben, dann viele auf Maturaniveau.'
PAKETE_M6 = []
for _kurz, _titel, _ids in [
  ('aenderungsraten', 'Änderungsraten', ['m6-pk-ae-tank', 'm6-ae-bevoelkerung', 'm6-pk-ae-ballon', 'm6-pk-ae-zuord', 'm6-pk-ae-graph', 'm6-pk-ae-luecke', 'm6-pk-ae-param', 'm6-pk-ae-woelfe', 'm6-pk-ae-param-t2']),
  ('differenzengleichungen', 'Differenzengleichungen', ['m6-pk-dg-werte', 'm6-pk-dg-messwerte', 'm6-pk-dg-2aus5', 'm6-pk-dg-zuord', 'm6-pk-dg-tee', 'm6-pk-dg-hirsche', 'm6-pk-dg-kredit']),
  ('ableitungsregeln', 'Ableitungsregeln', ['m6-pk-ar-ableiten', 'm6-pk-ar-wert', 'm6-pk-ar-2aus5', 'm6-pk-ar-zuord', 'm6-pk-ar-sin', 'm6-pk-ar-luecke', 'm6-pk-ar-bruch', 'm6-pk-ar-ski', 'm6-pk-ar-efkt']),
  ('ableitung-anwenden', 'Mit der Ableitung arbeiten', ['m6-d-tangente', 'm6-w-deuten', 'm6-pk-aa-teich', 'm6-pk-aa-stelle', 'm6-pk-aa-tangente', 'm6-pk-aa-naeherung', 'm6-pk-aa-k', 'm6-pk-aa-getraenk', 'm6-pk-aa-param']),
  ('graphisch-ableiten', 'Graphisch ableiten', ['m6-pk-ga-luecke', 'm6-pk-ga-ablesen', 'm6-d-fstrich-graph', 'm6-pk-ga-zuord', 'm6-pk-ga-2aus5', 'm6-pk-ga-wende', 'm6-pk-ga-gleich', 'm6-pk-ga-stausee']),
  ('kurvendiskussion', 'Kurvendiskussion', ['m6-d-kruemmung', 'm6-d-hochpunkt', 'm6-pk-kd-2aus5', 'm6-pk-kd-zuord', 'm6-pk-kd-param', 'm6-pk-kd-x4', 'm6-pk-kd-blutzucker', 'm6-pk-kd-kosten', 'm6-pk-kd-skipiste', 'm6-pk-kd-param-t2']),
  ('funktionen-aufsuchen', 'Aufsuchen von Funktionen', ['m6-pk-af-prop', 'm6-pk-af-handwerker', 'm6-pk-af-gewitter', 'm6-pk-af-bakterien', 'm6-pk-af-symm', 'm6-pk-af-zuord', 'm6-pk-af-erloes', 'm6-pk-af-radweg', 'm6-pk-af-t2']),
  ('zufallsvariable', 'Zufallsvariable und Wahrscheinlichkeitsverteilung', ['m6-pk-zv-muenzen', 'm6-v-stab', 'm6-pk-zv-wuerfel123', 'm6-pk-zv-2aus5', 'm6-pk-zv-zuord', 'm6-pk-zv-luecke', 'm6-pk-zv-werte', 'm6-pk-zv-wuerfeln', 'm6-pk-zv-rad']),
  ('erwartungswert', 'Erwartungswert, Varianz und Standardabweichung', ['m6-v-fair', 'm6-v-erwartung', 'm6-v-wuerfel-2aus5', 'm6-pk-ew-spielwuerfel', 'm6-pk-ew-transform', 'm6-pk-ew-sigma', 'm6-pk-ew-fair', 'm6-pk-ew-quiz', 'm6-pk-ew-lotterie']),
  ('kombinatorik', 'Kombinatorik: Fakultät und Binomialkoeffizient', ['m6-f-kuerzen', 'm6-f-auswahl', 'm6-f-team', 'm6-pk-kb-zuord', 'm6-pk-kb-2aus5', 'm6-pk-kb-lotto', 'm6-pk-kb-fuenf', 'm6-pk-kb-antwort', 'm6-pk-kb-pizza']),
  ('binomialverteilung', 'Binomialverteilung', ['m6-b-genau', 'm6-b-mindestens', 'm6-pk-bv-1aus5', 'm6-pk-bv-2aus5', 'm6-pk-bv-zuord', 'm6-pk-bv-luecke', 'm6-pk-bv-retour', 'm6-pk-bv-kino', 'm6-pk-bv-param'])]:
    PAKETE_M6.append({'id': 'pk-m6-' + _kurz, 'm': 6, 'v': PKV_M6, 'neu': PKNEU_M6, 'titel': 'Übung: ' + _titel,
                      'beschr': 'Passt zum Lernpfad „' + _titel + '“. Hausübung für etwa eine Woche: ein, zwei leichte Aufgaben zum Einstieg, '
                                'dann Typ 1 und Typ 2 auf Maturaniveau, auch nach Kompensationsprüfungen und mit reduziertem Kontext.', 'aufgaben': _ids})
# M7: Aufgabenpakete zu jedem Lernpfad, Johannes 25.12.2026, 23:03 („jeder von uns erstellte Lernpfad ein passendes Übungspaket“),
# 23:04: zu „Stetige Zufallsvariablen“ kürzer, zu „Normalverteilung“ größer
PKV_M7 = 1
PKNEU_M7 = 'Fassung 1: Hausübung für etwa eine Woche, ein, zwei leichte Aufgaben, dann Typ 1 und Typ 2 auf Maturaniveau.'
_STD = 'Hausübung für etwa eine Woche: ein, zwei leichte Aufgaben zum Einstieg, dann Typ 1 und Typ 2 auf Maturaniveau'
PAKETE_M7 = []
for _kurz, _titel, _zus, _ids in [
  ('stammfunktion', 'Stammfunktion und unbestimmtes Integral', _STD + ', auch mit Anfangsbedingung und reduziertem Kontext.',
   ['m7-pk-sf-finden', 'm7-pk-sf-1aus5', 'm7-pk-sf-2aus5', 'm7-pk-sf-zuord', 'm7-pk-sf-luecke', 'm7-pk-sf-bedingung', 'm7-sf-st-speicher', 'm7-pk-sf-param']),
  ('integrationsregeln', 'Integrationsregeln', _STD + ', auch nach einer Kompensationsprüfung und mit reduziertem Kontext.',
   ['m7-pk-ir-finden', 'm7-pk-ir-1aus5', 'm7-pk-ir-2aus5', 'm7-pk-ir-zuord', 'm7-pk-ir-luecke', 'm7-pk-ir-umformen', 'm7-pk-ir-tunnel', 'm7-pk-ir-param']),
  ('bestimmtes-integral', 'Bestimmtes Integral', _STD + ', auch nach einer Kompensationsprüfung und mit reduziertem Kontext.',
   ['m-i-berechnen', 'm7-pk-bi-rechnen', 'm7-pk-bi-1aus5', 'm7-pk-bi-2aus5', 'm7-pk-bi-zuord', 'm7-pk-bi-luecke', 'm7-pk-bi-param', 'm7-pk-bi-keller', 'm7-pk-bi-param-t2']),
  ('flaechenberechnung', 'Flächenberechnung', _STD + ', auch nach einer Kompensationsprüfung und mit reduziertem Kontext.',
   ['m7-pk-fb-leicht', 'm7-pk-fb-1aus5', 'm7-pk-fb-2aus5', 'm7-pk-fb-zuord', 'm7-pk-fb-luecke', 'm7-pk-fb-zwei', 'm7-pk-fb-logo', 'm7-pk-fb-param']),
  ('wegintegrale', 'Wegintegrale', _STD + ', auch nach einer Kompensationsprüfung und mit reduziertem Kontext.',
   ['m7-pk-wi-leicht', 'm7-pk-wi-1aus5', 'm7-pk-wi-2aus5', 'm7-pk-wi-zuord', 'm7-pk-wi-luecke', 'm7-pk-wi-anfahren', 'm7-pk-wi-skikurs', 'm7-pk-wi-param']),
  ('volumsintegrale', 'Volumsintegrale', _STD + ', auch nach einer Kompensationsprüfung und mit reduziertem Kontext.',
   ['m7-pk-vi-leicht', 'm7-pk-vi-1aus5', 'm7-pk-vi-2aus5', 'm7-pk-vi-zuord', 'm7-pk-vi-luecke', 'm7-pk-vi-param', 'm7-pk-vi-vase', 'm7-pk-vi-param-t2']),
  ('aenderungsraten', 'Integrale über Änderungsraten', _STD + ', auch nach einer Kompensationsprüfung und mit reduziertem Kontext.',
   ['m7-pk-ra-leicht', 'm7-pk-ra-1aus5', 'm7-pk-ra-2aus5', 'm7-pk-ra-zuord', 'm7-pk-ra-luecke', 'm7-pk-ra-seilzug', 'm7-pk-ra-herz', 'm7-pk-ra-param']),
  ('numerisch', 'Numerisches Integrieren', _STD + ', mit Messwerten und reduziertem Kontext.',
   ['m7-pk-ni-leicht', 'm7-pk-ni-1aus5', 'm7-pk-ni-2aus5', 'm7-pk-ni-zuord', 'm7-pk-ni-luecke', 'm7-pk-ni-zisterne', 'm7-pk-ni-regen', 'm7-pk-ni-param']),
  ('stetige-zv', 'Stetige Zufallsvariablen', 'Kurze Hausübung: eine leichte Aufgabe zum Einstieg, dann Typ 1 und eine Typ-2-Aufgabe mit reduziertem Kontext.',
   ['m-sz-luecke', 'm7-pk-sz-bus', 'm7-pk-sz-1aus5', 'm7-pk-sz-2aus5', 'm7-pk-sz-param', 'm7-pk-sz-t2']),
  ('normalverteilung', 'Normalverteilung', 'Größere Hausübung für etwa eine Woche: zwei leichte Aufgaben zum Einstieg (Glockenkurven, σ-Regeln), dann Typ 1 und Typ 2 auf Maturaniveau mit Technologie, Quantilen, symmetrischen Bereichen und gesuchtem μ oder σ.',
   ['m-nv-graph', 'm7-pk-nv-naegel', 'm7-pk-nv-1aus5', 'm7-pk-nv-2aus5', 'm7-pk-nv-zuord', 'm7-pk-nv-luecke', 'm7-pk-nv-technik', 'm7-pk-nv-quantil', 'm7-pk-nv-reaktion', 'm7-pk-nv-param'])]:
    PAKETE_M7.append({'id': 'pk-m7-' + _kurz, 'm': 7, 'v': PKV_M7, 'neu': PKNEU_M7, 'titel': 'Übung: ' + _titel,
                      'beschr': 'Passt zum Lernpfad „' + _titel + '“. ' + _zus, 'aufgaben': _ids})
pathlib.Path(__file__).with_name('mathe_pakete.js').write_text(json.dumps(mathe_pfade_m8.PAKETE + mathe_pfade_m1.PAKETE + mathe_pfade_m2.PAKETE + mathe_pfade_m3.PAKETE + mathe_pfade_m4.PAKETE + mathe_pfade_m5.PAKETE + PAKETE_M6 + PAKETE_M7 + mathe_pfade_u1.PAKETE, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
ziel = pathlib.Path(__file__).with_name('mathe_pfade.js')
ziel.write_text('/* Fertige Lernpfade (Vorlagen) für Mathematik. Nicht von Hand ändern: erzeugt von tools/mathe_pfade_gen.py */\n'+json.dumps(v,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
print('ok', len(aenderungsraten), len(ableitungsregeln), len(ableitung_anwenden))
