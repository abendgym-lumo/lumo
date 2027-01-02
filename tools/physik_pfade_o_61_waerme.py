"""6. Klasse (bisheriger Lehrplan): Größenordnungen, Wärmelehre, Entropie. Lernpfade groessen, waerme, entropie."""
from physik_pfade_olib import BauO
B = BauO('6', 'Grundlagen', 1)
T, A, PF, PK, mc, tab, zu, lue, ein, re = B.T, B.A, B.PF, B.PK, B.mc, B.tab, B.zu, B.lue, B.ein, B.re
BAU = [B]

# ===================================================================================================================== groessen
B.neu('groessen')
T('Ein Haar voller Atome', """**Leg Atome nebeneinander, bis sie so breit sind wie ein Haar. Wie viele brauchst du ungefähr?** Was glaubst du?

| | Meine Vermutung |
| A | hundert |
| B | zehntausend |
| C | eine Million |
| D | eine Billion |

Notiere deine Schätzung. Am Ende rechnen wir nach.""")
T('Zahlen mit vielen Nullen', """**Die Erde ist 150 000 000 000 m von der Sonne entfernt. Wie schreibt man das so, dass man sich nicht verzählt?**

[[Klick]]

~ s = 150 000 000 000 m [[+]] = 1,5 · 10¹¹ m

Man verschiebt das Komma um 11 Stellen.

[[Klick]]

| Zahl | als Zehnerpotenz | Vorsilbe |
| 1 000 000 | 10⁶ | [[+]] Mega |
| 1000 | 10³ | [[+]] Kilo |
| 0,001 | [[+]] 10⁻³ | [[+]] Milli |
| 0,000 001 | [[+]] 10⁻⁶ | [[+]] Mikro |
| 0,000 000 001 | [[+]] 10⁻⁹ | [[+]] Nano |

[[Klick]]

> Die **Größenordnung** ist die nächstliegende Zehnerpotenz. Zwei Dinge unterscheiden sich um **eine** Größenordnung, wenn das eine rund **zehnmal** so groß ist.""")
T('Die Reise durch die Welt', """**Was liegt in der Mitte zwischen einem Atom und der Sonne?** Reise Schritt für Schritt, jeder Schritt ist zehnmal so groß.

[[Animation pozehner]]

[[Klick]]

| | Größe |
| Atomkern | [[+]] 10⁻¹⁵ bis 10⁻¹⁴ m |
| Atom | [[+]] 10⁻¹⁰ m |
| Haar (Dicke) | [[+]] 10⁻⁴ m |
| Mensch | [[+]] 10⁰ m |
| Erde | [[+]] 10⁷ m |
| Sonne | [[+]] 10⁹ m |
| Milchstraße | [[+]] 10²¹ m |

[[Klick]]

Was liegt in der Mitte zwischen 10⁻¹⁰ m und 10⁹ m? [[+]] Ungefähr 10⁰ m. Der Mensch liegt also etwa in der Mitte zwischen Atom und Sonne.""")
A('Übung 1', [
 zu('dinge', 'Wie groß ist das?', 'Ordne zu.', [['Virus', '10⁻⁷ m'], ['Ameise', '10⁻² m'], ['Traunstein (Höhe)', '10³ m'], ['Österreich (Länge)', '10⁶ m']], 'Ameise: rund 1 cm.', 'Virus 0,1 µm = 10⁻⁷ m, Ameise 1 cm = 10⁻² m, Berg rund 1000 m, Österreich knapp 600 km, also rund 10⁶ m.'),
 tab('unterschied', 'Um wie viel größer?', 'Wie oft passt das Kleine in das Große? Trag die Hochzahl ein.', [['klein', 'groß', '10 hoch …'], ['Atom, 10⁻¹⁰ m', 'Haar, 10⁻⁴ m', '?6'], ['Mensch, 10⁰ m', 'Erde, 10⁷ m', '?7'], ['Atomkern, 10⁻¹⁵ m', 'Atom, 10⁻¹⁰ m', '?5']], 'Hochzahlen abziehen: −4 − (−10).', '−4 + 10 = 6; 7 − 0 = 7; −10 + 15 = 5.', gen=[.01, .01, .01]),
])
T('Zeit in Zehnerschritten', """**Was ist länger: eine Million Sekunden oder eine Milliarde Sekunden? Um wie viel?** Schätz in Tagen und Jahren!

[[Klick]]

| Dauer | Beispiel |
| 10⁻³ s | [[+]] Flügelschlag einer Mücke |
| 1 s | [[+]] ein Herzschlag |
| 10⁶ s | [[+]] rund 12 Tage |
| 10⁹ s | [[+]] rund 32 Jahre |
| 10¹⁷ s | [[+]] Alter der Erde |

[[Klick]]

> Zwischen Million und Milliarde liegt der Faktor 1000. Das ist der Unterschied zwischen **zwei Wochen** und **deinem halben Arbeitsleben**.""")
T('Schätzen wie in der Physik', """**Wie viele Haare hat ein Mensch am Kopf?** Niemand zählt sie. Man zerlegt die Frage.

[[Klick]]

| Teilfrage | Schätzung |
| Wie groß ist die behaarte Fläche? | [[+]] rund 25 cm · 25 cm ≈ 600 cm² |
| Wie viele Haare sind auf 1 cm²? | [[+]] rund 200 |

~ N ≈ 600 · 200 [[+]] = 120 000 [[+]] ≈ 10⁵

[[Klick]]

Solche Fragen heißen **Fermi-Fragen**, nach dem Physiker Enrico Fermi. Es geht nicht um die genaue Zahl, sondern um die richtige Größenordnung.

**Jetzt ihr:** Wie viele Semmeln werden in Oberösterreich an einem Tag gegessen? [[+]] Zum Beispiel: 1,5 Millionen Menschen, jeder dritte isst eine, also rund 500 000. Andere Annahmen sind erlaubt, wenn du sie begründest.""")
A('Übung 2', [
 mc('fermi', 'Realistisch?', 'Jemand behauptet: „Alle Menschen der Erde passen nebeneinander auf die Fläche von Oberösterreich.“ Rund 8 Milliarden Menschen, 12 000 km², je Person 1 m². Stimmt das?', ['Ja, man braucht nur 8000 km².', 'Nein, man braucht 8 Millionen km².', 'Nein, das wären nur 8 km².', 'Das kann man nicht abschätzen.'], ['1 km² sind 1 Million m². 8 Milliarden durch 1 Million ist 8000.', '8 Milliarden : 1 Million = 8000.', 'Mit drei Zahlen geht es ganz gut.'], '1 km² = 10⁶ m².', '8 · 10⁹ m² : 10⁶ = 8 · 10³ km² = 8000 km². Sie hätten Platz, wenn auch ungemütlich.'),
 tab('modell', 'Sonnensystem im Maßstab', 'Die Sonne ist im Modell ein Ball mit 1,4 m Durchmesser. In Wirklichkeit sind es 1,4 Millionen km.', [['', 'wirklich in km', 'im Modell in m'], ['Erde, Durchmesser', '13 000', '?0,013'], ['Abstand Sonne bis Erde', '150 000 000', '?150'], ['Abstand Erde bis Mond', '380 000', '?0,38']], '1 Million km entspricht 1 m.', '13 000 km = 0,013 Mio. km: 1,3 cm. Abstand 150 m. Der Mond ist 38 cm von der Erde entfernt.', gen=[.001, 1, .02]),
])
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Größenordnung | die nächstliegende Zehnerpotenz |
> | Atom | 10⁻¹⁰ m |
> | Atomkern | rund 10⁻¹⁵ bis 10⁻¹⁴ m, zehntausendmal kleiner oder mehr |
> | Erde, Sonne | 10⁷ m, 10⁹ m |
> | Fermi-Frage | zerlegen, schätzen, multiplizieren |

**Rückblick:** Ein Haar hat 10⁻⁴ m, ein Atom 10⁻¹⁰ m.

~ Anzahl = 10⁻⁴ : 10⁻¹⁰ [[+]] = 10⁶

C ist richtig: rund eine Million Atome.""")
A('Selbsttest', [
 mc('st', 'Leeres Atom', 'Ein Atomkern wäre so groß wie eine Erbse (1 cm). Wie groß wäre das ganze Atom ungefähr?', ['rund 1 km', 'rund 10 cm', 'rund 1 m', 'so groß wie die Erde'], ['Der Unterschied sind rund 5 Größenordnungen.', '1 m wären nur 2 Größenordnungen.', 'Das wären 9 Größenordnungen.'], '1 cm · 10⁵.', '10⁻² m · 10⁵ = 10³ m. Ein Atom ist fast leer.'),
 ein('st', 'Größer oder kleiner als ein Meter?', 'Ordne zu.', ['positive Hochzahl', 'negative Hochzahl'], [['10 km', 'positive Hochzahl'], ['1 Nanometer', 'negative Hochzahl'], ['3 mm', 'negative Hochzahl'], ['1 Lichtjahr', 'positive Hochzahl'], ['Bakterium', 'negative Hochzahl']], 'In Metern angeben.', '10 km = 10⁴ m, 1 Lichtjahr rund 10¹⁶ m. Nanometer, Millimeter und Bakterium sind kleiner als 1 m.'),
])
PF('Größenordnungen: vom Atom zum Weltall', 'Mit Zehnerpotenzen durch die Welt reisen, in Größenordnungen denken und Fermi-Fragen lösen.')
PK([
 tab('pk-vor', 'Umrechnen', 'Gib die Hochzahl an.', [['', 'in m: 10 hoch …'], ['1 km', '?3'], ['1 mm', '?-3'], ['1 µm', '?-6'], ['1 nm', '?-9']], 'Kilo, Milli, Mikro, Nano.', '10³, 10⁻³, 10⁻⁶, 10⁻⁹.', gen=[.01, .01, .01, .01]),
 zu('pk-zeit', 'Wie lange?', 'Ordne zu.', [['10² s', 'ein halbes Lied, knapp 2 Minuten'], ['10⁵ s', 'rund ein Tag'], ['10⁷ s', 'rund vier Monate'], ['10⁹ s', 'rund 32 Jahre']], 'Ein Tag hat 86 400 s.', '100 s; 100 000 s sind 28 Stunden; 10⁷ s sind 116 Tage; 10⁹ s sind 32 Jahre.'),
 mc('pk-blatt', 'Papier falten', 'Ein Blatt ist 0,1 mm dick. Könnte man es 10-mal falten, wäre der Stapel 1024 Blätter hoch. Wie hoch ungefähr?', ['10 cm', '1 mm', '1 m', '10 m'], ['Das wären nur 10 Blätter.', '1000 · 0,1 mm = 100 mm.', 'Rechne in mm und dann um.'], '1000 · 0,1 mm.', 'Rund 100 mm = 10 cm. Jedes weitere Falten verdoppelt, nach 20-mal wären es 100 m.'),
 mc('pk-wasser', 'Wassertropfen', 'Ein Tropfen Wasser hat rund 10²¹ Moleküle. Auf der Erde leben rund 10¹⁰ Menschen. Wie viele Moleküle bekäme jeder Mensch von einem Tropfen?', ['rund 10¹¹', 'rund 2', 'rund 10³¹', 'rund 10²'], ['Man zieht die Hochzahlen ab, man dividiert sie nicht.', 'Aufteilen heißt dividieren, nicht multiplizieren.', '21 − 10 = 11.'], '10²¹ : 10¹⁰.', '100 Milliarden Moleküle für jeden. So winzig sind Moleküle.'),
 tab('pk-licht', 'So weit kommt das Licht', 'Licht legt rund 3 · 10⁸ m in einer Sekunde zurück.', [['Ziel', 'Entfernung', 'Zeit in s'], ['Mond', '3,9 · 10⁸ m', '?1,3'], ['Sonne', '1,5 · 10¹¹ m', '?500']], 'Weg durch Geschwindigkeit.', '3,9 : 3 = 1,3 s. 1,5 · 10¹¹ : 3 · 10⁸ = 500 s, gut 8 Minuten.'),
 mc('pk-genau', 'Zu genau', 'Im Museum sagt der Aufseher: „Der Knochen ist 2 000 003 Jahre alt. Als ich vor drei Jahren anfing, war er 2 Millionen Jahre alt.“ Was ist daran komisch?', ['„2 Millionen“ war gerundet. Drei Jahre ändern daran nichts.', 'Knochen werden nicht alt.', 'Er hätte 6 Jahre dazuzählen müssen.', 'Nichts, das ist richtig gerechnet.'], ['Fossilien gibt es sehr wohl.', 'Auch das wäre scheinbare Genauigkeit.', 'Die Unsicherheit beträgt viele Tausend Jahre.'], 'Wie genau ist die Angabe „2 Millionen“?', 'Messwerte haben eine Unsicherheit. Man gibt nur so viele Stellen an, wie man wirklich kennt.'),
])

# ===================================================================================================================== waerme
B.neu('waerme', 'Wärmelehre')
T('Die heiße Füllung', """**Die Käsekrainer außen ist schon essbar, der Käse innen verbrennt die Zunge. Beide kommen vom selben Grill. Warum?** Was glaubst du?

| | Meine Vermutung |
| A | Der Käse wird heißer als der Grill. |
| B | Der Käse hat viel mehr Energie gespeichert und gibt sie an die Zunge ab. |
| C | Der Käse heizt sich selbst weiter auf. |

Begründe in einem Satz.""")
T('Temperatur ist Bewegung', """**Was ist in heißer Luft anders als in kalter?** Verstell die Temperatur und beobachte die Teilchen.

[[Animation puteilchen]]

[[Klick]]

| | kalt | heiß |
| Teilchen | [[+]] langsam | [[+]] schnell |
| Stöße an die Wand | [[+]] selten und schwach | [[+]] oft und stark: mehr Druck |

[[Klick]]

> **Temperatur** ist ein Maß für die mittlere Bewegungsenergie der Teilchen.
> **Innere Energie** U ist die gesamte Energie aller Teilchen eines Körpers.
> **Wärme** Q ist Energie, die von selbst vom heißeren zum kälteren Körper übergeht.

[[Klick]]

Was hat mehr innere Energie: eine Tasse Tee mit 80 °C oder ein Schwimmbecken mit 25 °C? [[+]] Das Becken. Es hat viel, viel mehr Teilchen.""")
T('Wasser ist träge', """**Im Juli am Strand: Der Sand ist glühend heiß, das Meer angenehm kühl. Beide bekommen gleich viel Sonne. Warum?**

[[Klick]]

Man misst, wie viel Energie 1 kg eines Stoffs braucht, um 1 °C wärmer zu werden:

| Stoff | Energie für 1 kg und 1 °C |
| Wasser | 4200 J |
| Öl | [[+]] rund 2000 J |
| Luft | [[+]] rund 1000 J |
| Sand | [[+]] rund 800 J |
| Kupfer | [[+]] rund 400 J |

[[Klick]]

Wie viel Energie braucht man, um 2 kg Wasser von 20 °C auf 70 °C zu erwärmen?

~ m = 2 kg
~ ΔT = 50 °C
~ Q = 4200 · 2 · 50 J [[+]] = 420 000 J

[[Klick]]

> ~ Q = c · m · ΔT
> | Zeichen | Bedeutung | Einheit |
> | Q | Wärme | [Q] = 1 J |
> | c | spezifische Wärmekapazität | [c] = 1 J/(kg · °C) |
> | m | Masse | [m] = 1 kg |
> | ΔT | Temperaturänderung | [ΔT] = 1 °C oder 1 K |
> **In Worten:** Doppelte Masse: doppelt so viel Wärme. Doppelte Temperaturänderung: auch doppelt so viel. Die Zahl c sagt, wie viel 1 kg für 1 °C braucht.""")
A('Übung 1', [
 tab('waermen', 'Wie viel Energie?', 'Wasser: c ≈ 4000 J/(kg · °C), gerundet zum Kopfrechnen.', [['', 'm in kg', 'ΔT in °C', 'Q in kJ'], ['Teewasser', '1', '80', '?320'], ['Babybad', '20', '25', '?2000'], ['Wärmflasche', '2', '?40', '320']], 'Q = c · m · ΔT', '4000 · 1 · 80 = 320 000 J = 320 kJ; 4000 · 20 · 25 = 2 000 000 J = 2000 kJ; 320 000 : 8000 = 40 °C.'),
 mc('see', 'Milder Herbst', 'Am Attersee ist der Herbst milder als im Umland. Warum?', ['Der See hat im Sommer viel Energie gespeichert und gibt sie langsam ab.', 'Im See ist es immer 20 °C.', 'Wasser erzeugt Wärme, wenn es kalt wird.', 'Am See scheint die Sonne länger.'], ['Er kühlt auch ab, nur sehr langsam.', 'Energie entsteht nicht, sie war gespeichert.', 'Die Sonnenscheindauer ist fast gleich.'], 'Wasser hat eine große Wärmekapazität.', 'Große Masse, große Wärmekapazität: ein riesiger Wärmespeicher.'),
])
T('Wenn Wärme nicht wärmer macht', """**Der Herd läuft auf voller Stufe, das Eiswasser bleibt bei 0 °C. Wohin geht die Energie?**

[[Animation puschmelz]]

[[Klick]]

| 1 kg Wasser | Energie |
| Eis schmelzen (0 °C bleibt 0 °C) | [[+]] 334 kJ |
| von 0 °C auf 100 °C erwärmen | [[+]] 420 kJ |
| verdampfen (100 °C bleibt 100 °C) | [[+]] 2260 kJ |

[[Klick]]

Beim Schmelzen und Verdampfen löst die Energie die **Bindungen** zwischen den Teilchen. Die Temperatur steigt dabei nicht.

[[Klick]]

Warum kühlt Schwitzen so gut? [[+]] Jedes Gramm Schweiß nimmt beim Verdunsten rund 2400 J von der Haut mit.""")
T('Zwei Wege, ein Gas zu erwärmen', """**Beim Aufpumpen wird die Fahrradpumpe heiß, obwohl niemand sie heizt. Warum?**

[[Animation poersth]]

[[Klick]]

| | Wärme | Arbeit | innere Energie |
| heizen, Kolben fest | [[+]] +100 J | [[+]] 0 J | [[+]] +100 J |
| schnell zusammendrücken | [[+]] 0 J | [[+]] +100 J | [[+]] +100 J |
| heizen, Kolben beweglich | [[+]] +100 J | [[+]] −40 J | [[+]] +60 J |
| schnell ausdehnen lassen | [[+]] 0 J | [[+]] −100 J | [[+]] −100 J |

[[Klick]]

> **Erster Hauptsatz:** Innere Energie ändert sich durch **Wärme** und **Arbeit**.
> ~ ΔU = Q + W
> | Zeichen | Bedeutung | Einheit |
> | ΔU | Änderung der inneren Energie | [U] = 1 J |
> | Q | zugeführte Wärme | [Q] = 1 J |
> | W | zugeführte Arbeit | [W] = 1 J |
> **In Worten:** Was als Wärme oder Arbeit hineingeht, steckt danach als innere Energie im Körper. Gibt er etwas ab, zählt es negativ.

Das ist der Satz von der Energieerhaltung, angewendet auf Wärme.""")
A('Übung 2', [
 tab('haupt', 'Bilanz ziehen', 'ΔU = Q + W. Was hineingeht, ist positiv.', [['', 'Q in J', 'W in J', 'ΔU in J'], ['Gas heizen und drücken', '50', '30', '?80'], ['Gas arbeitet, ohne Heizung', '0', '−20', '?-20'], ['Motor: heizen und arbeiten', '100', '?-35', '65']], 'Vorzeichen beachten.', '50 + 30 = 80; 0 − 20 = −20; 65 − 100 = −35.'),
 mc('spray', 'Kalte Spraydose', 'Nach langem Sprühen wird die Spraydose eiskalt. Warum?', ['Der flüssige Inhalt verdampft und dehnt sich aus. Die Energie dafür kommt aus der Dose.', 'In der Dose ist ein Kühlschrank.', 'Kälte strömt aus der Umgebung hinein.', 'Das Gas war schon vorher eiskalt.'], ['Ohne Technik geht es auch.', 'Kälte ist kein Stoff, es fließt immer Wärme.', 'Die Dose hatte Zimmertemperatur.'], 'Verdampfen und Ausdehnen brauchen Energie.', 'Die innere Energie sinkt. Darum wird die Dose kalt und beschlägt.'),
])
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Temperatur | mittlere Bewegungsenergie der Teilchen |
> | innere Energie U | Energie aller Teilchen zusammen |
> | Wärme Q | geht von selbst von heiß nach kalt |
> | erwärmen | Q = c · m · ΔT: doppelte Masse, doppelte Wärme |
> | Wasser | speichert besonders viel: 4200 J für 1 kg und 1 °C |
> | schmelzen, verdampfen | viel Energie, gleiche Temperatur |
> | erster Hauptsatz | ΔU = Q + W: Wärme und Arbeit ändern die innere Energie |

**Rückblick:** B ist richtig. Käse enthält viel Wasser und Fett, also viel gespeicherte Energie. Er klebt außerdem an der Zunge und leitet die Wärme gut weiter. Heißer als der Grill kann er nicht werden.""")
A('Selbsttest', [
 ein('st', 'Wärme oder Arbeit?', 'Wodurch steigt hier die innere Energie?', ['durch Wärme', 'durch Arbeit'], [['Hände reiben', 'durch Arbeit'], ['Suppe auf dem Herd', 'durch Wärme'], ['Nagel mit dem Hammer schlagen', 'durch Arbeit'], ['Stein in der Sonne', 'durch Wärme'], ['Luft in der Pumpe zusammendrücken', 'durch Arbeit']], 'Wirkt eine Kraft entlang eines Wegs?', 'Reiben, Hämmern, Drücken: Arbeit. Herd und Sonne: Wärme.'),
 mc('st', 'Nudeln', 'Das Nudelwasser kocht. Werden die Nudeln schneller fertig, wenn man den Herd ganz aufdreht?', ['Nein, das Wasser bleibt bei 100 °C, es verdampft nur schneller.', 'Ja, das Wasser wird 120 °C heiß.', 'Ja, weil es lauter blubbert.', 'Nein, weil Nudeln keine Wärme aufnehmen.'], ['In einem offenen Topf nicht.', 'Blubbern ändert die Temperatur nicht.', 'Doch, sonst würden sie nicht weich.'], 'Was macht die Temperatur beim Sieden?', 'Zurückdrehen spart Energie. Im Druckkochtopf werden es wirklich bis zu 120 °C.'),
])
PF('Wärme, Temperatur und der erste Hauptsatz', 'Teilchenbewegung, Wärmekapazität, Schmelzen und Verdampfen, und warum die Fahrradpumpe heiß wird.')
PK([
 re('pk-tee', 'Wasser erwärmen', '{m} kg Wasser werden um 10 °C wärmer. Wie viel Energie ist das? (c ≈ 4200 J je kg und °C)', {'m': [1, 2, 5]}, 'm*42000', 'J', 'c · m · ΔT', '4200 · {m} · 10 = {=ERG} J.', [['m*4200', 'Die 10 °C fehlen.']]),
 mc('pk-metall', 'Löffel aus Metall, Löffel aus Holz', 'Beide Löffel liegen seit Stunden in der Lade. Der aus Metall fühlt sich kälter an. Welche Temperatur haben sie?', ['beide dieselbe', 'der Metalllöffel ist kälter', 'der Holzlöffel ist kälter', 'das hängt von der Farbe ab'], ['Er leitet nur die Wärme der Hand schneller ab.', 'Er fühlt sich wärmer an, hat aber Zimmertemperatur.', 'Die Farbe spielt hier keine Rolle.'], 'Was spürt die Haut eigentlich?', 'Nach Stunden haben beide Zimmertemperatur. Metall leitet die Wärme schnell weg, darum fühlt es sich kalt an.'),
 tab('pk-misch', 'Mischen', '1 kg Wasser mit 80 °C wird mit kaltem Wasser von 20 °C gemischt.', [['kaltes Wasser', 'Mischtemperatur in °C'], ['1 kg', '?50'], ['2 kg', '?40'], ['5 kg', '?30']], 'Das warme Wasser gibt so viel ab, wie das kalte aufnimmt.', '(80 + 20) : 2 = 50 °C; (80 + 40) : 3 = 40 °C; (80 + 100) : 6 = 30 °C.'),
 mc('pk-foehn', 'Föhnwind', 'Luft sinkt auf der Alpennordseite schnell ins Tal und wird dabei zusammengedrückt. Was passiert mit ihrer Temperatur?', ['Sie steigt, weil Arbeit am Gas verrichtet wird.', 'Sie sinkt, weil oben Schnee liegt.', 'Sie bleibt gleich, weil niemand heizt.', 'Sie steigt, weil die Sonne näher ist.'], ['Die Luft kommt zwar kalt an den Gipfel, erwärmt sich aber beim Sinken.', 'Auch ohne Wärme kann U steigen.', 'Im Tal ist man sogar weiter weg.'], 'Fahrradpumpe!', 'Rund 1 °C je 100 m. Darum ist Föhn warm und trocken.'),
 lue('pk-teilchen', 'Teilchenbild', 'Beim Erwärmen werden die Teilchen {{schneller|größer|schwerer}}. Beim Schmelzen lösen sich {{Bindungen|Atomkerne|Elektronen}}, die Temperatur {{bleibt gleich|steigt|sinkt}}. Verdunstet Schweiß, verlassen die {{schnellsten|langsamsten}} Teilchen die Haut, und zurück bleibt es {{kühler|wärmer}}.', 'Denk an die Bewegung.', 'Schneller; Bindungen; bleibt gleich; schnellste; kühler.'),
 mc('pk-eis', 'Der Eiswürfel', 'Was kühlt ein Getränk besser: 50 g Eis mit 0 °C oder 50 g Wasser mit 0 °C?', ['Das Eis, weil es zum Schmelzen zusätzlich viel Energie aufnimmt.', 'Beide gleich, sie haben dieselbe Temperatur.', 'Das Wasser, weil es sich besser mischt.', 'Keines, beide sind zu klein.'], ['Die Temperatur allein entscheidet nicht.', 'Mischen geht schnell, aber es nimmt weniger Energie auf.', 'Man merkt es deutlich.'], 'Schmelzen braucht 334 J je Gramm.', '50 g Eis nehmen beim Schmelzen rund 17 000 J auf, das Wasser hat diesen Vorteil nicht.'),
])

# ===================================================================================================================== entropie
B.neu('entropie', 'Wärmelehre')
T('Der Film läuft rückwärts', """**Ein Ei fällt zu Boden und zerbricht. Spielt man den Film rückwärts ab, merkt es jeder sofort. Woran eigentlich?** Was glaubst du?

| | Meine Vermutung |
| A | Rückwärts würde die Energieerhaltung verletzt. |
| B | Rückwärts wäre nicht verboten, aber unvorstellbar unwahrscheinlich. |
| C | Eier können grundsätzlich nicht fliegen. |

Begründe in einem Satz.""")
T('Warum mischt sich alles?', """**Links blaues Gas, rechts nichts. Man zieht die Wand heraus. Kommen alle Teilchen wieder von selbst nach links?** Probiere es mit wenigen und mit vielen.

[[Animation pomisch]]

[[Klick]]

| Anzahl der Teilchen | Wie wahrscheinlich sind alle links? |
| 1 | 1 von 2 |
| 2 | [[+]] 1 von 4 |
| 4 | [[+]] 1 von 16 |
| 10 | [[+]] 1 von 1024 |
| 100 | [[+]] 1 zu einer Zahl mit 30 Nullen |

[[Klick]]

In einem Zimmer sind rund 10²⁷ Teilchen. [[+]] Dass alle Luft in eine Ecke wandert, ist nicht verboten, aber es geschieht nie.""")
T('Entropie', """**Wie nennt man das, was dabei immer zunimmt?**

[[Klick]]

> **Entropie** ist ein Maß dafür, auf wie viele Arten die Teilchen angeordnet sein können. Viele Möglichkeiten heißt hohe Entropie.
> **Zweiter Hauptsatz:** In einem abgeschlossenen System nimmt die Entropie von selbst nie ab.

[[Klick]]

| niedrige Entropie | hohe Entropie |
| heiß und kalt getrennt | [[+]] alles lauwarm |
| Milch und Kaffee getrennt | [[+]] Milchkaffee |
| Energie im Benzin | [[+]] innere Energie von Straße und Luft |

[[Klick]]

Daraus folgt: **Wärme geht von selbst nur von heiß nach kalt.** Und wir wissen, in welche Richtung die Zeit läuft.

[[Klick]]

Aber ein Kühlschrank macht doch etwas kälter? [[+]] Ja, er ist nicht abgeschlossen: Er braucht Strom und heizt die Küche stärker, als er innen kühlt.""")
A('Übung 1', [
 ein('richtung', 'Von selbst?', 'Was geschieht von selbst, was nur mit Antrieb?', ['von selbst', 'nur mit Antrieb'], [['Parfum verteilt sich im Zimmer.', 'von selbst'], ['Salz und Wasser trennen sich wieder.', 'nur mit Antrieb'], ['Kaffee kühlt auf Zimmertemperatur ab.', 'von selbst'], ['Wärme geht vom kalten Keller in die warme Stube.', 'nur mit Antrieb'], ['Ein rollender Ball bleibt liegen.', 'von selbst']], 'Nimmt die Entropie zu?', 'Verteilen, Abkühlen, Liegenbleiben: von selbst. Trennen und Wärme hinaufpumpen: nur mit Antrieb.'),
 tab('wurf', 'Alle Kopf', 'Wie viele Möglichkeiten gibt es beim Werfen von Münzen?', [['Münzen', 'Möglichkeiten', 'davon „alle Kopf“'], ['2', '?4', '1'], ['3', '?8', '1'], ['5', '?32', '1']], 'Jede Münze verdoppelt.', '2 · 2 = 4; 2 · 2 · 2 = 8; 2⁵ = 32. „Alle Kopf“ wird schnell sehr selten, genau wie „alle links“.'),
])
T('Motoren brauchen Kälte', """**Ein Motor macht aus Wärme Bewegung. Warum geht das nie zu 100 %?** Verändere die Temperaturen.

[[Animation pomotor]]

[[Klick]]

| heiß | kalt | höchstens nutzbar |
| 300 K (27 °C) | 300 K | [[+]] 0 % |
| 600 K | 300 K | [[+]] 50 % |
| 900 K | 300 K | [[+]] 67 % |

[[Klick]]

Ohne Temperaturunterschied geht gar nichts. Ein Teil der Wärme muss immer an die kalte Seite abgegeben werden.

[[Klick]]

> ~ η = 1 − [[T_kalt | T_heiß]]
> | Zeichen | Bedeutung | Einheit |
> | η | Wirkungsgrad im besten Fall | ohne Einheit |
> | T_kalt | Temperatur der kalten Seite | [T] = 1 K |
> | T_heiß | Temperatur der heißen Seite | [T] = 1 K |
> **In Worten:** Es zählt das Verhältnis der Temperaturen in Kelvin. Hat die kalte Seite die halbe Temperatur der heißen, kann man höchstens die Hälfte der Wärme nutzen. Hat sie ein Drittel, sind es höchstens zwei Drittel.

Beispiel Dampfkraftwerk mit 900 K und 300 K:

~ η = 1 − [[300 | 900]] [[+]] ≈ 0,67

Wirklich erreicht werden rund 45 %, weil es noch Reibung und andere Verluste gibt.""")
T('Andersherum: Wärme hinaufpumpen', """**Ein Kühlschrank und eine Wärmepumpe sind dasselbe Gerät. Was ist der Unterschied?**

[[Bild ph-waermepumpe]]

[[Klick]]

| | pumpt Wärme von … | nach … |
| Kühlschrank | [[+]] innen | [[+]] in die Küche |
| Wärmepumpe | [[+]] Luft oder Boden draußen | [[+]] ins Haus |

[[Klick]]

Aus 1 kWh Strom macht eine gute Wärmepumpe 3 bis 4 kWh Wärme. Verletzt das die Energieerhaltung? [[+]] Nein, 2 bis 3 kWh kommen aus der Umgebung. Man sagt: Die **Leistungszahl** (Wärme : Strom) ist 3 bis 4. Ein Wirkungsgrad ist das nicht, der ist nie größer als 100 %.""")
A('Übung 2', [
 tab('carnot', 'Was ist höchstens möglich?', 'Die kalte Seite hat immer 300 K.', [['heiße Seite', 'höchster Wirkungsgrad in %'], ['400 K', '?25'], ['600 K', '?50'], ['1200 K', '?75']], '1 − 300 : 400.', '1 − 0,75 = 25 %; 1 − 0,5 = 50 %; 1 − 0,25 = 75 %.'),
 mc('meer', 'Das Schiff ohne Treibstoff', 'Ein Erfinder will Wärme aus dem Meer (15 °C) nehmen und damit ein Schiff antreiben. Übrig bliebe etwas kälteres Wasser. Was spricht dagegen?', ['der zweite Hauptsatz: Ohne kältere Seite kann man aus Wärme keine Arbeit gewinnen', 'der erste Hauptsatz: Im Meer steckt keine Energie', 'Salzwasser ist ungeeignet', 'Schiffe sind zu schwer'], ['Doch, sehr viel sogar. Die Energie wäre da.', 'Mit Süßwasser ginge es auch nicht.', 'Auch ein Modellboot würde nicht fahren.'], 'Gibt es einen Temperaturunterschied?', 'So eine Maschine heißt Perpetuum mobile zweiter Art. Es verletzt nicht die Energieerhaltung, sondern den zweiten Hauptsatz.'),
])
T('Stellung nehmen', """**„Das Leben widerspricht dem zweiten Hauptsatz. Aus Chaos entsteht Ordnung: Pflanzen wachsen, Menschen bauen Städte.“** Was sagst du?

Hilfen:

| | Frage |
| 1 | [[+]] Ist die Erde ein abgeschlossenes System? |
| 2 | [[+]] Was kommt von der Sonne, was strahlt die Erde ab? |
| 3 | [[+]] Was passiert mit der Entropie der Umgebung, wenn du isst und atmest? |

[[Klick]]

Schreib drei Sätze. [[+]] Ein Gedanke: Lebewesen schaffen Ordnung, indem sie geordnete Energie (Licht, Nahrung) aufnehmen und ungeordnete (Wärme) an die Umgebung abgeben. Die Gesamtentropie wächst trotzdem.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Entropie | Maß für die Zahl der möglichen Anordnungen |
> | zweiter Hauptsatz | Entropie nimmt von selbst nie ab |
> | Wärme | geht von selbst nur von heiß nach kalt |
> | Wärmekraftmaschine | braucht heiß und kalt, nie 100 % |
> | höchster Wirkungsgrad | η = 1 − T_kalt : T_heiß, in Kelvin |
> | Wärmepumpe | pumpt Wärme mit Strom von kalt nach warm |

**Rückblick:** B ist richtig. Die Energie würde auch rückwärts stimmen. Aber alle Teilchen des Bodens müssten sich im selben Moment genau passend bewegen.""")
A('Selbsttest', [
 lue('st', 'Zwei Hauptsätze', 'Der erste Hauptsatz sagt: Energie bleibt {{erhalten|nicht erhalten}}. Der zweite sagt: Bei allem, was von selbst geschieht, {{wächst|sinkt}} die gesamte {{Entropie|Energie|Masse}}. Darum geht Wärme von selbst nur von {{heiß nach kalt|kalt nach heiß}}.', 'Erhaltung und Richtung.', 'Erhalten; wächst; Entropie; heiß nach kalt.'),
 mc('st', 'Kühlschranktür offen', 'Es ist heiß. Kann man die Küche kühlen, indem man den Kühlschrank offen lässt?', ['Nein, sie wird insgesamt sogar wärmer, weil hinten mehr Wärme herauskommt, als vorne aufgenommen wird.', 'Ja, kalte Luft strömt heraus.', 'Ja, aber nur nachts.', 'Nein, weil der Kühlschrank dann abschaltet.'], ['Vorne kühl, aber hinten heizt er.', 'Die Tageszeit ändert nichts.', 'Er läuft dann sogar dauernd.'], 'Wohin geht der Strom?', 'Die elektrische Energie kommt als Wärme dazu. Eine Klimaanlage muss die Wärme ins Freie bringen.'),
])
PF('Entropie und der zweite Hauptsatz', 'Warum sich Kaffee und Milch nie wieder trennen, warum Motoren nie 100 % schaffen und wie eine Wärmepumpe arbeitet.')
PK([
 zu('pk-teil', 'Was passt zusammen?', 'Ordne zu.', [['Wärmekraftmaschine', 'heiß nach kalt, gibt Arbeit ab'], ['Wärmepumpe', 'kalt nach heiß, braucht Arbeit'], ['Entropie', 'Zahl der Möglichkeiten'], ['Gleichgewicht', 'überall gleiche Temperatur']], 'In welche Richtung geht die Wärme?', 'Maschine: von heiß nach kalt. Pumpe: umgekehrt.'),
 tab('pk-pumpe', 'Heizen mit Umgebungswärme', 'Eine Wärmepumpe macht aus 1 kWh Strom 4 kWh Wärme.', [['Wärme für das Haus', 'Strom in kWh', 'aus der Umgebung in kWh'], ['4 kWh', '1', '?3'], ['12 000 kWh', '?3000', '?9000']], 'Durch 4.', '4 − 1 = 3 kWh. 12 000 : 4 = 3000 kWh Strom, 9000 kWh aus der Umgebung.'),
 mc('pk-kelvin', 'Falsch gerechnet', 'Jemand rechnet für eine Maschine mit 100 °C und 20 °C: η = 1 − 20 : 100 = 80 %. Was ist der Fehler?', ['Man muss in Kelvin rechnen: 1 − 293 : 373, das sind nur rund 21 %.', 'Man muss 100 : 20 rechnen.', 'Es gibt keinen Fehler.', 'Man muss die Temperaturen addieren.'], ['Ein Wirkungsgrad von 5 ist unmöglich.', '80 % wären bei so kleinem Unterschied viel zu schön.', 'Der Unterschied zählt, nicht die Summe.'], 'Wo liegt der absolute Nullpunkt?', 'Die Formel gilt nur für Temperaturen ab dem absoluten Nullpunkt, also in Kelvin.'),
 mc('pk-abwaerme', 'Fernwärme', 'Ein Kraftwerk mit 40 % Wirkungsgrad gibt 60 % als Abwärme ab. Was ist sinnvoll?', ['mit der Abwärme Häuser heizen', 'das Kraftwerk kälter betreiben, damit weniger Abwärme entsteht', 'die Abwärme noch einmal in denselben Ofen leiten', 'nichts, Abwärme ist wertlos'], ['Eine kältere heiße Seite senkt den Wirkungsgrad.', 'Sie ist nicht heiß genug, um den Dampf zu erzeugen.', 'Für 70 °C warmes Heizwasser reicht sie gut.'], 'Wofür reichen 80 bis 100 °C?', 'Mit Fernwärme nutzt man bis zu 90 % der Energie des Brennstoffs.'),
 mc('pk-zimmer', 'Das Zimmer', '„Mein Zimmer wird von selbst immer unordentlicher, das ist der zweite Hauptsatz.“ Was passt an diesem Vergleich?', ['Es gibt viel mehr unordentliche als ordentliche Möglichkeiten, die Dinge zu verteilen.', 'Die Möbel bewegen sich von selbst.', 'Das Zimmer verliert Energie.', 'Aufräumen ist physikalisch verboten.'], ['Anders als Gasteilchen bewegen sie sich nicht von selbst, da hinkt der Vergleich.', 'Mit Energieverlust hat das nichts zu tun.', 'Mit Arbeit (und Essen) kann man Ordnung schaffen.'], 'Zähl die Möglichkeiten.', 'Ein Bild für die Statistik. Aufräumen geht, kostet aber Arbeit und erhöht die Entropie anderswo.'),
 ein('pk-umkehr', 'Umkehrbar oder nicht?', 'Würde man im rückwärts laufenden Film etwas merken?', ['fällt auf', 'fällt kaum auf'], [['Feuerwerk', 'fällt auf'], ['Pendel, das ohne Reibung schwingt', 'fällt kaum auf'], ['Milch im Kaffee verrühren', 'fällt auf'], ['Mond umkreist die Erde', 'fällt kaum auf'], ['Glas zerbricht', 'fällt auf']], 'Nimmt die Entropie deutlich zu?', 'Ohne Reibung sieht ein Film vorwärts wie rückwärts richtig aus. Sobald sich Energie verteilt, nicht mehr.'),
])
