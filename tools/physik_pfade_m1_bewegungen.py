"""Physik Modul 1, Themengebiet Bewegungen: Lernpfade „Grundlagen: Größen, Einheiten und Vektoren“ (Vorspann), „Gleichförmig und beschleunigt“ und „Freier Fall und Würfe“ (30.12.2026).
Bewegungslehre, Kontext Sport und Straßenverkehr. Aufgaben: tools/physik_m1.js (ph1-bw-*, ph1-fa-*)."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# VORSPANN: Grundlagen (Johannes 30.12., 08:45: Einheiten, Skalar/Vektor, Bezugssystem gehören in ein eigenes Kapitel vor Lernpfad 1)
# =====================================================================================================================
T('Physik misst: Größen und Einheiten', """**„Das Auto fährt 80.“ Ist das eine physikalische Angabe?** Was glaubst du: Was fehlt da?

[[Klick]]

Die **Einheit**. 80 km/h ist etwas ganz anderes als 80 m/s (das wären 288 km/h). In der Physik besteht jede Größe aus **Zahlenwert und Einheit**: m = 70 kg, t = 12 s, v = 80 km/h.

> **Physikalische Größe = Zahlenwert · Einheit.** Das Formelzeichen steht für beides zusammen: m = 70 kg.

Sieben **Basiseinheiten** reichen für die ganze Physik (SI, das internationale Einheitensystem). Die wichtigsten für uns:

| Größe | Einheit |
| Länge l, Weg s | Meter (m) |
| Masse m | Kilogramm (kg) |
| Zeit t | Sekunde (s) |
| Stromstärke I | Ampere (A) |
| Temperatur T | Kelvin (K) |

Alle anderen Einheiten sind daraus zusammengesetzt: m/s, m/s², Newton (1 N = 1 kg·m/s²), Joule, Watt. Sie kommen dran, sobald wir sie brauchen.

**Vorsilben** ersparen Nullen:

| Vorsilbe | Faktor |
| k (Kilo) | 1000 = 10³ |
| M (Mega) | 10⁶ |
| G (Giga) | 10⁹ |
| m (Milli) | 10⁻³ |
| µ (Mikro) | 10⁻⁶ |
| n (Nano) | 10⁻⁹ |

**Umrechnen** heißt nur: die Vorsilbe durch ihren Faktor ersetzen. 2,5 km = 2,5 · 1000 m = 2500 m. 350 g = 350 · 0,001 kg = 0,35 kg. Bei der Zeit rechnen wir mit 60 und 3600: 3 h = 3 · 3600 s = 10 800 s.""")

T('Messstation: Skalen ablesen', """**Wie lang ist der Stift genau? Kann man das überhaupt genau wissen?**

[[Animation messen]]

Lies ab, trag deine Ablesung ein und vergleiche. Probiere auch die Zeigerwaage. Wie oft liegst du innerhalb einer halben Skalenteilung?

[[Klick]]

> **Jede Messung hat eine Unsicherheit.** Man liest die Skala ab und schätzt noch eine halbe Teilung dazu: Lineal mit Millimetern, also auf 0,05 cm genau. Mehr Stellen anzuschreiben wäre eine Täuschung.
> **Mehrmals messen und mitteln:** Streuen die Werte (Handstoppuhr!), nimm den Mittelwert aus mehreren Messungen. Er ist verlässlicher als jede Einzelmessung.

> **Mini-Experiment, Reaktionszeit:** Dein Nachbar hält ein Lineal senkrecht, du hältst Daumen und Zeigefinger offen bei der Null. Er lässt ohne Vorwarnung los, du greifst zu. Aus der Fallstrecke folgt die Reaktionszeit: 10 cm sind etwa 0,14 s, 20 cm etwa 0,20 s (warum, zeigt der Lernpfad [[Lernpfad: Freier Fall und Würfe]]). Fünfmal messen, Mittelwert bilden. Wer im Kurs ist am schnellsten?""")

A('Übung 1: Einheiten und Messen', ['g-vorsilben', 'ph1-gl-umrechnen-tab', 'ph1-gl-messen-mc'])

T('Skalar und Vektor', """**Das Wiener Riesenrad dreht sich ganz gleichmäßig, jede Gondel ist mit 2,7 km/h unterwegs. Bleibt die Geschwindigkeit deiner Gondel gleich?** Entscheide dich zuerst allein, dann besprich es mit deinem Nachbarn.

[[Klick]]

Nein! Das **Tempo** bleibt zwar gleich, aber die **Richtung** ändert sich dauernd: Links geht es hinauf, oben waagrecht dahin, rechts hinunter. Geschwindigkeit ist mehr als eine Zahl: Sie hat eine Richtung.

[[Bild ph-vektor]]

| Skalar | Vektor |
| nur eine Zahl mit Einheit | Zahl mit Einheit **und Richtung**, als Pfeil gezeichnet |
| Masse 70 kg, Zeit 12 s, Energie | Geschwindigkeit 20 m/s nach Norden, Kraft |

> **Vektor:** Ein Pfeil. Seine Länge zeigt den Betrag, seine Richtung die Richtung der Größe. Ein Vektor ändert sich, wenn sich der Betrag **oder** die Richtung ändert.

Vektoren addiert man, indem man die Pfeile aneinanderhängt: Ein Boot fährt mit 3 m/s quer über einen Fluss, der mit 4 m/s strömt. Gegenüber dem Ufer bewegt es sich schräg mit 5 m/s (das Dreieck 3-4-5).

In der Physik heißt darum jede Änderung der Geschwindigkeit, auch nur der Richtung, **Beschleunigung**. Deine Gondel wird also dauernd beschleunigt, obwohl sie nie schneller wird. Mehr dazu im Lernpfad [[Lernpfad: Kreisbewegung und Drehimpuls]].""")

T('Bezugssystem und Massenpunkt', """**Sitzt du gerade still?** Du sitzt auf deinem Sessel, der Sessel steht im Raum. Aber die Erde dreht sich, und sie fliegt mit rund 30 km/s um die Sonne. Also: ruhst du oder bewegst du dich?

[[Klick]]

Beides ist richtig, je nachdem, **worauf du die Bewegung beziehst**. Im Zug ruht der Kaffeebecher auf dem Tisch für den Fahrgast, für die Person am Bahnsteig saust er mit 100 km/h vorbei.

> **Bezugssystem:** Ruhe und Bewegung sind immer relativ zu einem gewählten Bezugssystem. Meist wählen wir die Erdoberfläche (den Boden, die Straße, den Bahnsteig).

Damit die Beschreibung nicht zu kompliziert wird, machen wir noch eine Vereinfachung:

> **Modell Massenpunkt:** Wir denken uns die ganze Masse eines Körpers in einem Punkt vereinigt und beschreiben nur die Bewegung dieses Punktes. Das passt, wenn es nur auf den Ort ankommt (Auto auf der Autobahn), nicht wenn sich der Körper dreht oder verformt (Pirouette, Salto).

**Stellung nehmen:** „Die Sonne geht im Osten auf und wandert über den Himmel.“ Ist dieser Satz falsch? Begründe mit dem Bezugssystem.

[[Klick]]

Nein. Im Bezugssystem Erdoberfläche bewegt sich die Sonne tatsächlich über den Himmel. Im Bezugssystem Sonne dreht sich die Erde. Beide Beschreibungen sind richtig, die zweite ist für die Planetenbahnen viel einfacher (siehe [[Lernpfad: Weltbilder und Kepler]]).""")

A('Übung 2: Vektoren und Bezugssysteme', ['ph1-gl-skalar-zuord', 'ph1-gl-bezug-mc', 'ph1-gl-massenpunkt-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Größe | Zahlenwert · Einheit, zum Beispiel m = 70 kg |
> | SI-Einheiten | m, kg, s, A, K; alle anderen daraus zusammengesetzt |
> | Vorsilben | k 10³, M 10⁶, G 10⁹, m 10⁻³, µ 10⁻⁶, n 10⁻⁹ |
> | Messen | Skala ablesen, halbe Teilung schätzen; mehrmals messen und mitteln |
> | Skalar / Vektor | Skalar: Zahl mit Einheit (Masse, Zeit); Vektor: auch Richtung (Geschwindigkeit, Kraft) |
> | Bezugssystem | Ruhe und Bewegung sind relativ; meist beziehen wir uns auf den Boden |
> | Massenpunkt | Modell: ganze Masse in einem Punkt, nur der Ort zählt |

**Rückblick:** Am Anfang hast du überlegt, ob „Das Auto fährt 80“ eine physikalische Angabe ist und ob die Gondel am Riesenrad beschleunigt wird. Was hast du vorher geglaubt, was weißt du jetzt? Schreib zwei Sätze ins Heft.

**Weiter geht es** mit der ersten richtigen Bewegung: [[Lernpfad: Gleichförmig und beschleunigt]].""")

A('Selbsttest', ['ph1-gl-st-einheit-luecke', 'ph1-gl-st-kurve-mc', 'ph1-gl-mittelwert-tab', 'g-runden'])

PF('grundlagen', 'Grundlagen: Größen, Einheiten und Vektoren',
   'Vorspann für Modul 1: physikalische Größen und SI-Einheiten, Vorsilben und Umrechnen, Skalen ablesen und Messunsicherheit, Skalar und Vektor, Bezugssystem und Massenpunkt. Etwa 35 Minuten.', 'Bewegungen')

PK('grundlagen', 'Grundlagen: Größen, Einheiten und Vektoren', ['g-basis', 'ph1-pk-gl-einheiten-zuord', 'ph1-pk-gl-vorsilben-luecke', 'ph1-pk-gl-umrechnen-tab', 'ph1-pk-gl-messung-mc', 'ph1-pk-gl-mittelwert-tab', 'ph1-pk-gl-skalar-mc'], 'Bewegungen')

# =====================================================================================================================
# BEWEGUNGEN 1: Gleichförmig und beschleunigt (Bezugssysteme, Skalar/Vektor, Massenpunkt, Translation, Diagramme)
# Kontext Sport (neuer Lehrplan 7. Klasse „Mechanik im Kontext Sport“): 100-m-Lauf, dazu Auto und Straßenverkehr.
# =====================================================================================================================
g_gleich = [
 {'x': 't in s', 'y': 's in m', 'xmax': 12, 'ymax': 100, 'xstep': 2, 'ystep': 20,
  'kurven': [{'f': '8*x', 'von': 0, 'bis': 12.5, 'name': 's = 8 · t'}],
  'marken': [{'x': 5, 'y': 40, 't': '(5 s | 40 m)', 'pos': 'ol'}],
  'unter': 'Weg-Zeit-Diagramm der gleichförmigen Bewegung: eine Gerade durch den Ursprung. Die Steigung ist die Geschwindigkeit.'},
 {'x': 't in s', 'y': 'v in m/s', 'xmax': 12, 'ymax': 12, 'xstep': 2, 'ystep': 2,
  'kurven': [{'f': '8', 'von': 0, 'bis': 12.5, 'name': 'v = 8 m/s', 'fuell': {'von': 0, 'bis': 5, 'deck': 0.25}}],
  'unter': 'Geschwindigkeit-Zeit-Diagramm: eine waagrechte Linie. Die gefärbte Fläche bis 5 s ist 8 m/s · 5 s = 40 m, der zurückgelegte Weg.'},
]
g_beschl = [
 {'x': 't in s', 'y': 'v in m/s', 'xmax': 10, 'ymax': 20, 'xstep': 2, 'ystep': 5,
  'kurven': [{'f': '2*x', 'von': 0, 'bis': 10, 'name': 'v = 2 · t', 'fuell': {'von': 0, 'bis': 6, 'deck': 0.25}}],
  'marken': [{'x': 6, 'y': 12, 't': '(6 s | 12 m/s)', 'pos': 'ol'}],
  'unter': 'v-t-Diagramm beim Anfahren mit a = 2 m/s²: eine steigende Gerade. Die Dreiecksfläche bis 6 s ist der Weg: 6 s · 12 m/s : 2 = 36 m.'},
 {'x': 't in s', 'y': 's in m', 'xmax': 10, 'ymax': 100, 'xstep': 2, 'ystep': 20,
  'kurven': [{'f': 'x^2', 'von': 0, 'bis': 10, 'name': 's = 1 · t²'}],
  'marken': [{'x': 6, 'y': 36, 't': '(6 s | 36 m)', 'pos': 'ol'}],
  'unter': 's-t-Diagramm beim Anfahren: eine Parabel, die immer steiler wird. In der doppelten Zeit der vierfache Weg.'},
]

T('Wie schnell ist ein Sprinter?', """**Usain Bolt lief 2009 in Berlin die 100 m in 9,58 s, Weltrekord bis heute.** Wie schnell war er? Und war er die ganze Zeit gleich schnell?

[[Klick]]

Zuerst die einfache Rechnung: 100 m in 9,58 s, das sind **rund 10,4 m/s**, also 10,4 m in jeder Sekunde. Das ist seine **mittlere Geschwindigkeit** (Durchschnittsgeschwindigkeit).

**Und in km/h?** Eine Stunde hat 3600 s. In einer Stunde käme er mit diesem Tempo 10,4 · 3600 m = 37 440 m weit, das sind rund **37,4 km/h**. Weil 1 m/s in einer Stunde 3600 m = 3,6 km ergibt, gilt allgemein: **1 m/s = 3,6 km/h.** Von m/s auf km/h also mal 3,6, zurück durch 3,6.

> **Mittlere Geschwindigkeit:** zurückgelegter Weg durch die dafür gebrauchte Zeit.
> ~ v = [[Δs | Δt]]
> Das Zeichen Δ („Delta“) steht für eine Differenz: Δs = Weg zwischen zwei Zeitpunkten, Δt = die Zeit dazwischen. Einheit: m/s oder km/h, Umrechnung: 1 m/s = 3,6 km/h.

**Was glaubst du: War Bolt am Start, in der Mitte und am Ende gleich schnell?** Entscheide dich zuerst allein, dann besprich es mit deinem Nachbarn.

[[Klick]]

Die Zwischenzeiten (gerundet) verraten es:

| Marke in m | 20 | 40 | 60 | 80 | 100 |
| Zeit in s | 2,9 | 4,6 | 6,3 | 7,9 | 9,6 |

Für die ersten 20 m brauchte er 2,9 s (rund 7 m/s), für die 20 m zwischen 60 m und 80 m nur 1,6 s (12,5 m/s, das sind 45 km/h!). Ein Sprinter ist also **nicht** die ganze Zeit gleich schnell: Zuerst wird er schneller (er **beschleunigt**), dann läuft er fast gleichmäßig, am Ende wird er sogar ein wenig langsamer.

Die Zahl auf dem Tacho oder auf dem Sportradar zu einem bestimmten Zeitpunkt heißt **Momentangeschwindigkeit**. Die mittlere Geschwindigkeit über die ganze Strecke verrät nichts über sie.""")

T('Messstation: gleichförmige Bewegung', """**Fahr mit dem Auto an den Lichtschranken vorbei** (Einstellung „gleichförmig“). Lies die fünf Zeiten ab, schreib sie ins Heft und berechne für jeden Abschnitt die Geschwindigkeit v = Δs/Δt. Was fällt auf?

[[Animation fahrt]]

[[Klick]]

Alle 20 m dauern gleich lang (2,5 s), die Geschwindigkeit ist immer 8 m/s. So eine Bewegung heißt **gleichförmig**: in gleichen Zeiten gleiche Wege.

**Zeichne zuerst selbst**, wie das Weg-Zeit-Diagramm aussehen wird. Dann blende es in der Messstation ein.

[[Grafik 1]]

[[Klick]]

[[Grafik 2]]

> **Gleichförmige Bewegung (gleichförmige Translation):** Die Geschwindigkeit bleibt nach Betrag und Richtung gleich.
> ~ s = v · t
> Das **Weg-Zeit-Diagramm** ist eine Gerade durch den Ursprung, ihre **Steigung** ist die Geschwindigkeit. Das **Geschwindigkeit-Zeit-Diagramm** ist eine waagrechte Linie, die **Fläche** unter ihr ist der zurückgelegte Weg.

**Messunsicherheit:** Eine Stoppuhr mit der Hand löst man rund 0,2 s zu früh oder zu spät aus. Bei 2,5 s pro Abschnitt sind das fast 10 % Unsicherheit. Deshalb misst man im Labor mit Lichtschranken oder misst längere Strecken.""", g_gleich)

A('Übung 1: Geschwindigkeit', ['g-kmh', 'b-mittelv', 'ph1-bw-bolt-tab'])

T('Messstation: Anfahren und beschleunigen', """**Jetzt die Einstellung „anfahren“:** Das Auto startet aus dem Stand. Lies wieder die fünf Zeiten ab. Dauern die 20-m-Abschnitte gleich lang?

[[Animation fahrt]]

[[Klick]]

Nein: Für die ersten 20 m braucht das Auto 4,5 s, für die letzten 20 m nur noch 1,1 s. Das Auto wird immer schneller, seine Geschwindigkeit **ändert** sich. Wie schnell sie sich ändert, sagt die **Beschleunigung**:

> **Beschleunigung** = Geschwindigkeitsänderung pro Zeit.
> ~ a = [[Δv | Δt]]
> Einheit: (m/s) pro s, geschrieben **m/s²**. „a = 2 m/s²“ heißt: In jeder Sekunde wird die Geschwindigkeit um 2 m/s größer. Beim Bremsen ist Δv negativ, man spricht von Verzögerung.

Schalte den Tacho ein: Nach 1 s zeigt er 2 m/s, nach 2 s 4 m/s, nach 5 s 10 m/s. Die Geschwindigkeit wächst gleichmäßig.

[[Grafik 1]]

[[Klick]]

Der zurückgelegte Weg ist wieder die Fläche unter dem v-t-Diagramm, hier ein **Dreieck**: Weg = Zeit · Endgeschwindigkeit : 2. Mit v = a · t wird daraus s = t · a · t : 2:

[[Grafik 2]]

> **Gleichmäßig beschleunigte Bewegung aus dem Stand** (a bleibt gleich):
> ~ v = a · t
> ~ s = [[a · t² | 2]]
> Das v-t-Diagramm ist eine steigende Gerade, das s-t-Diagramm eine **Parabel**: In der doppelten Zeit wird der vierfache Weg zurückgelegt.

**Probe mit der Messstation:** Nach 4,5 s ist s = 2 · 4,5² : 2 = 20,25 m, das stimmt mit der ersten Lichtschranke bei 20 m überein (die kleine Abweichung kommt vom Runden der Zeit).""", g_beschl)

A('Übung 2: Diagramme lesen', ['b-vt-lesen', 'b-beschl', 'b-st-klick'])

T('Bremsen: Warum Tempo so viel ausmacht', """**Landstraße, 90 km/h. Plötzlich steht 50 m vor dir ein Reh. Geht sich das aus?** Was glaubst du?

[[Klick]]

Zuerst vergeht rund eine Sekunde, bis der Fuß auf der Bremse ist. In dieser Sekunde fährt das Auto ungebremst weiter, das ist der **Reaktionsweg**: 90 km/h sind 25 m/s, also **25 m**. Erst dann beginnt das Bremsen.

Bremsen ist eine beschleunigte Bewegung rückwärts gedacht: Am Ende steht das Auto, davor war es schnell. Aus v = a · t und s = a · t² / 2 kann man die Zeit herausrechnen und bekommt die **zeitfreie Gleichung**:

> ~ v² = 2 · a · s
> Umgeformt: Bremsweg s = [[v² | 2 · a]]. Der Bremsweg wächst mit dem **Quadrat** der Geschwindigkeit: doppeltes Tempo, vierfacher Bremsweg.

Für das Reh: Auf trockenem Asphalt schafft ein Auto etwa a = 10 m/s² (gute Reifen, ABS). Der Bremsweg ist s = 25² : 20 ≈ **31 m**. Zusammen mit dem Reaktionsweg sind das 56 m, um 6 m zu viel. Mit 72 km/h (20 m/s) wären es 20 m + 20 m = 40 m: Das Reh lebt.

| Tempo | 30 km/h | 50 km/h | 100 km/h |
| in m/s | 8,3 | 13,9 | 27,8 |
| Bremsweg (a = 10 m/s²) | 3,5 m | 9,7 m | 39 m |
| Reaktionsweg (1 s) | 8,3 m | 13,9 m | 27,8 m |

> **Anhalteweg = Reaktionsweg + Bremsweg.** Der Reaktionsweg wächst nur proportional zum Tempo, der Bremsweg mit dem Quadrat.

**Stellung nehmen:** In vielen Städten gilt in Wohngebieten Tempo 30 statt 50. Eine Autofahrerin sagt: „Das bringt fast nichts, 20 km/h weniger.“ Nimm aus physikalischer Sicht Stellung. Nenne zwei Argumente mit Zahlen.

[[Klick]]

**Mögliche Antwort:** Erstens: Der Bremsweg sinkt von 9,7 m auf 3,5 m, weil er mit dem Quadrat der Geschwindigkeit wächst, (30/50)² = 0,36, also auf rund ein Drittel. Zweitens: Wo ein Auto mit 50 km/h nach 13,9 m Reaktionsweg und 9,7 m Bremsweg, also nach 23,6 m, steht, ist das Auto mit Tempo 30 nach 11,8 m schon gestanden. Taucht ein Kind nach 15 m auf, wird es bei Tempo 50 noch mit fast voller Geschwindigkeit erfasst, bei Tempo 30 gar nicht. Die 20 km/h weniger machen also einen großen Unterschied.""")

A('Übung 3: Bremsen', ['b-bremsweg', 'ph1-bw-anhalte-tab', 'b-st-luecke'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | gleichförmig | v bleibt gleich, s = v · t; s-t-Gerade, v-t waagrecht, Fläche = Weg |
> | beschleunigt | a = Δv/Δt in m/s², aus dem Stand v = a · t und s = a · t²/2; s-t-Parabel |
> | zeitfrei | v² = 2 · a · s, Bremsweg wächst mit dem Quadrat der Geschwindigkeit |
> | Messen | Handstoppuhr etwa ±0,2 s; längere Strecken oder Lichtschranken machen die Messung genauer |

**Rückblick:** Am Anfang hast du überlegt, ob ein Sprinter die ganze Zeit gleich schnell ist, und ob sich das Bremsen vor dem Reh ausgeht. Was hast du vorher geglaubt, was weißt du jetzt? Schreib zwei Sätze ins Heft.

**Zum Weiterdenken:** Warum braucht ein Auto zum Anfahren und zum Bremsen eine Kraft, zum Dahinrollen aber fast keine? Das klärt der Lernpfad [[Lernpfad: Newtons Gesetze]].""")

A('Selbsttest', ['ph1-bw-st-ueberholen', 'ph1-bw-st-diagramm', 'ph1-bw-st-tempo'])

PF('bewegung', 'Gleichförmig und beschleunigt',
   'Vom 100-m-Lauf zum Bremsweg: Geschwindigkeit, gleichförmige und beschleunigte Bewegung, s-t- und v-t-Diagramme. Mit Messstation zum Mitmessen. Etwa 45 Minuten.', 'Bewegungen')

PK('bewegung', 'Gleichförmig und beschleunigt', ['ph1-pk-bw-radweg', 'ph1-pk-bw-mondlaser', 'ph1-pk-bw-luecke', 'b-vt-klick', 'ph1-pk-bw-beschl', 'ph1-pk-bw-weg', 'ph1-pk-bw-diagramm'], 'Bewegungen')

# =====================================================================================================================
# BEWEGUNGEN 2: Freier Fall und Würfe (freier Fall, Unabhängigkeitsprinzip, waagrechter und schiefer Wurf)
# =====================================================================================================================
g_fall = [
 {'x': 't in s', 'y': 'v in m/s', 'xmax': 12, 'ymax': 60, 'xstep': 2, 'ystep': 10,
  'kurven': [{'f': '10*x', 'von': 0, 'bis': 6, 'name': 'ohne Luftwiderstand', 'strich': '7 5', 'farbe': '#888888'},
             {'f': '50*(1-exp(-x/3))', 'von': 0, 'bis': 12, 'name': 'Fallschirmspringer vor dem Öffnen'}],
  'unter': 'Mit Luftwiderstand wird die Beschleunigung immer kleiner. Die Geschwindigkeit nähert sich einer Endgeschwindigkeit (hier rund 50 m/s = 180 km/h).'},
]

T('Was fällt schneller?', """**Du lässt eine Stahlkugel und eine gleich große Holzkugel gleichzeitig aus 2 m Höhe fallen. Welche ist zuerst unten?** Entscheide dich zuerst allein, dann besprich es mit deinem Nachbarn.

[[Klick]]

Die meisten Menschen sagen: die schwere. Aristoteles dachte das vor 2300 Jahren auch. Galilei zeigte um 1600, dass es nicht stimmt: **Ohne Luftwiderstand fallen alle Körper gleich schnell.** Die Kugeln kommen gleichzeitig an.

Das berühmteste Experiment dazu machte 1971 der Astronaut David Scott auf dem Mond: Hammer und Feder fielen gleich schnell, weil es dort keine Luft gibt. Auf der Erde fällt die Feder nur deshalb langsamer, weil die Luft sie bremst.

> **Freier Fall:** Fall ohne Luftwiderstand. Alle Körper fallen mit derselben Beschleunigung, der **Erdbeschleunigung** g.
> ~ g ≈ 9,81 m/s² ≈ 10 m/s²
> Zum Kopfrechnen verwenden wir g = 10 m/s²: In jeder Sekunde wird ein fallender Körper um 10 m/s schneller.

**Warum heißt die Einheit m/s²?** Die Beschleunigung ist Geschwindigkeitsänderung pro Zeit: (m/s) pro s = m/s². Die „10“ sagt: 10 m/s mehr in jeder Sekunde.""")

T('Messstation: Fallwege messen', """**Lass die Stahlkugel fallen.** Die Blitzlampe markiert alle 0,5 s die Lage. Lies ab: Wie tief ist die Kugel nach 1 s, nach 1,5 s, nach 2 s gefallen? Was fällt bei den Abständen der Blitzbilder auf?

[[Animation fall]]

[[Klick]]

| Zeit t | 0,5 s | 1 s | 1,5 s | 2 s |
| Fallweg s | 1,25 m | 5 m | 11,25 m | 20 m |
| Geschwindigkeit v | 5 m/s | 10 m/s | 15 m/s | 20 m/s |

Die Abstände der Blitzbilder werden immer größer: Die Kugel wird schneller. In der doppelten Zeit fällt sie den **vierfachen** Weg (1 s: 5 m, 2 s: 20 m). Das ist genau die gleichmäßig beschleunigte Bewegung aus dem Stand mit a = g:

> **Freier Fall aus der Ruhe** (g = 10 m/s²):
> ~ v = g · t
> ~ s = [[g · t² | 2]] = 5 · t²
> Nach 1 s: 5 m und 10 m/s. Nach 2 s: 20 m und 20 m/s. Nach 3 s: 45 m und 30 m/s (108 km/h).

**Und auf dem Mond?** Dort ist die Fallbeschleunigung viel kleiner: In der ersten Sekunde fällt ein Stein nur 0,8 m. Schätze ohne Formel: Wie weit ist er in der doppelten Zeit gefallen?

[[Klick]]

Viermal so weit, also 3,2 m, denn auch am Mond wächst der Fallweg mit dem Quadrat der Zeit. Auf der Erde wären es schon 20 m.

**Messunsicherheit:** Die Blitzbilder liegen genau auf den Marken, weil die Simulation perfekt misst. Im echten Versuch liest man am Maßstab auf etwa ±5 cm genau ab, und die Blitzlampe hat eine kleine Zeitunsicherheit. Deshalb wiederholt man Messungen und bildet den Mittelwert.""")

T('Mit Luftwiderstand: der Fallschirmsprung', """**Jetzt der Federball in der Messstation.** Lass ihn fallen und vergleiche mit der Stahlkugel. Wird er immer schneller?

[[Animation fall]]

[[Klick]]

Nein. Der Federball wird am Anfang schneller, aber nach kurzer Zeit bleibt seine Geschwindigkeit gleich: Er hat seine **Endgeschwindigkeit** erreicht.

Der Grund: Der **Luftwiderstand** wächst mit der Geschwindigkeit (bei doppelter Geschwindigkeit etwa auf das Vierfache). Irgendwann ist die Luftwiderstandskraft nach oben genau so groß wie die Gewichtskraft nach unten. Dann heben sich die Kräfte auf, die Beschleunigung ist null, die Geschwindigkeit bleibt konstant.

[[Grafik 1]]

Ein Fallschirmspringer erreicht ohne offenen Schirm nach etwa 12 s rund **180 km/h** (50 m/s). Beim Öffnen des Schirms wird der Luftwiderstand plötzlich viel größer als die Gewichtskraft: Er wird stark abgebremst, bis sich bei etwa 5 m/s ein neues Gleichgewicht einstellt. Mit dieser Geschwindigkeit landet er, so wie bei einem Sprung aus gut 1 m Höhe.

| Phase | Kräfte | a |
| kurz nach dem Absprung | F_G viel größer als F_Luft | fast g, abwärts |
| Endgeschwindigkeit (50 m/s) | F_Luft = F_G | null |
| Schirm geöffnet | F_Luft größer als F_G | aufwärts, bremst |
| Landung (5 m/s) | F_Luft = F_G | null |

(F_G Gewichtskraft, F_Luft Luftwiderstand)

> **Endgeschwindigkeit:** Ein fallender Körper wird so lange schneller, bis der Luftwiderstand genauso groß ist wie die Gewichtskraft. Ab dann fällt er gleichförmig.

Darum fällt eine Feder langsamer als ein Hammer: Ihre Gewichtskraft ist winzig, der Luftwiderstand gleicht sie schon bei kleiner Geschwindigkeit aus.""", g_fall)

A('Übung 1: Freier Fall', ['ph1-fa-tab', 'ph1-fa-turm', 'ph1-fa-luft-luecke'])

T('Messstation: der waagrechte Wurf', """**Zwei Münzen liegen am Tischrand. Die eine schnippst du kräftig weg, die andere schubst du im selben Moment nur ganz leicht über die Kante. Welche klimpert zuerst am Boden?** Was glaubst du? Probiere es aus und **hör** genau hin.

[[Animation wurf]]

[[Klick]]

Man hört nur **ein** Klimpern. In der Messstation siehst du warum: Stell verschiedene Abwurfgeschwindigkeiten ein und vergleiche die Blitzbilder der beiden Kugeln. Sie sind immer **gleich hoch** und landen gleichzeitig, egal wie schnell die eine geworfen wird.

> **Unabhängigkeitsprinzip:** Die waagrechte und die senkrechte Bewegung beeinflussen einander nicht.
> Waagrecht: gleichförmig mit s = v₀ · t. Senkrecht: freier Fall mit h = g · t²/2.
> Die Bahn ist eine **Wurfparabel**.

**Miss:** Aus 4 m Höhe dauert der Fall immer 0,89 s (h = 5 · t², also t = √(4/5) s). Mit v₀ = 5 m/s landet die Kugel 5 · 0,89 ≈ 4,5 m weit, mit 10 m/s doppelt so weit. Die **Wurfweite** ist proportional zur Abwurfgeschwindigkeit.

**So rechnet man beim waagrechten Wurf:** Eine Klippenspringerin springt von einer 20 m hohen Klippe ins Meer. Am Fuß der Klippe ragen Felsen 6 m weit ins Wasser. Wie schnell muss sie mindestens waagrecht abspringen?

[[Klick]]

~ Fallzeit aus der Höhe: 20 = 5 · t², also t² = 4, t = 2 s
~ Waagrecht gleichförmig: v₀ = [[s | t]] = [[6 m | 2 s]] = 3 m/s

Mehr als 3 m/s (11 km/h), also ein paar flotte Laufschritte Anlauf. Einfach fallen lassen wäre keine gute Idee.""")

T('Der schiefe Wurf: Weitsprung und Kugelstoß', """**Weitspringer, Kugelstoßerinnen, Fußballer: Alle werfen schräg nach oben. Bei welchem Winkel fliegt ein Körper am weitesten?** Was glaubst du?

[[Animation wurf]]

[[Klick]]

**Miss nach:** Stell „schiefer Wurf“ ein, v₀ = 10 m/s, und wirf mit 30°, 45° und 60°. Trag Weite und Flugzeit in die Tabelle im Heft ein.

| Winkel | 30° | 45° | 60° |
| Wurfweite | 8,7 m | 10 m | 8,7 m |
| Flugzeit | 1,0 s | 1,4 s | 1,7 s |

Am weitesten fliegt der Körper bei **45°**. Zwei Winkel, die gleich weit von 45° entfernt sind (30° und 60°), geben dieselbe Weite, aber der steile Wurf dauert länger und geht höher.

> **Schiefer Wurf:** Zusammensetzung aus gleichförmiger Bewegung in Abwurfrichtung und freiem Fall. Die Bahn ist eine Parabel, der höchste Punkt liegt genau in der Mitte. Ohne Luftwiderstand ist die Wurfweite bei 45° am größten.

**Warum springen Weitspringer dann nur mit etwa 20° ab?** Beim Weitsprung kommt die Geschwindigkeit aus dem Anlauf (rund 10 m/s waagrecht). Beim Absprung kann man nur wenig Geschwindigkeit nach oben dazubekommen. Würde man steiler abspringen, müsste man den Anlauf abbremsen und verlöre mehr, als man gewinnt. Kugelstoßer stoßen mit etwa 40°, weil die Kugel schon in 2 m Höhe losfliegt.

**Der Affenschuss:** Ein Klassiker. Tom zielt mit der Bananenkanone genau auf den Affen. Der Affe sieht den Schuss und lässt sich fallen. Trifft die Banane trotzdem? Probiere es aus, auch mit ausgeschalteter Schwerkraft.

[[Animation affenschuss]]

[[Klick]]

Sie trifft immer (wenn sie schnell genug ist): Ohne Schwerkraft flöge die Banane geradlinig auf den hängenden Affen zu. Mit Schwerkraft fallen **beide** in derselben Zeit um dasselbe Stück g · t²/2 nach unten, die Banane also genau so weit unter die Ziellinie, wie der Affe unter den Ast fällt. Das ist das Unabhängigkeitsprinzip: Die Fallbewegung ist für beide gleich.

Wie hoch und wie schnell etwas fliegt, kann man auch ohne Zeiten ausrechnen, nur mit der Energie: Lernpfad [[Lernpfad: Arbeit und Energie]].""")

A('Übung 2: Würfe', ['ph1-fa-unabh-mc', 'b-waagrecht', 'ph1-fa-schief-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | freier Fall | Fall ohne Luftwiderstand, alle Körper gleich schnell, a = g ≈ 10 m/s² |
> | Fallformeln | v = g · t, s = g · t²/2 = 5 · t²; nach 1, 2, 3 s: 5, 20, 45 m und 10, 20, 30 m/s |
> | Luftwiderstand | wächst mit v; Endgeschwindigkeit, wenn Luftwiderstand = Gewichtskraft (Fallschirm) |
> | Unabhängigkeitsprinzip | waagrechte und senkrechte Bewegung stören einander nicht; Wurfbahn = Parabel |
> | waagrechter Wurf | Fallzeit aus der Höhe, Weite = v₀ · t |
> | schiefer Wurf | größte Weite bei 45°; 30° und 60° gleich weit; Sport: Winkel kleiner wegen Anlauf |

**Rückblick:** Was hast du am Anfang bei „schwer und leicht“ und bei den zwei Münzen geglaubt? Formuliere in einem Satz, was dich überzeugt hat.

**Stellung nehmen:** Der Astronaut Alan Shepard schlug 1971 auf dem Mond zwei Golfbälle. „Mit demselben Schlag fliegt der Ball dort mindestens sechsmal so weit wie bei uns.“ Stimmt das? Denk an die Flugzeit und an die Luft.

[[Klick]]

Ja. Am Mond ist die Fallbeschleunigung nur ein Sechstel, der Ball ist also sechsmal so lang in der Luft und kommt in dieser Zeit sechsmal so weit. „Mindestens“ stimmt auch: Auf der Erde bremst zusätzlich der Luftwiderstand, am Mond gibt es keine Luft. (Shepard selbst kam nicht so weit: Im steifen Raumanzug konnte er nur mit einer Hand schlagen.)""")

A('Selbsttest', ['ph1-fa-st-paket', 'ph1-fa-st-mond', 'ph1-fa-st-stellung'])

PF('fall', 'Freier Fall und Würfe',
   'Was fällt schneller? Erdbeschleunigung, Fallformeln, Luftwiderstand und Fallschirm, Unabhängigkeitsprinzip, waagrechter und schiefer Wurf im Sport. Mit zwei Messstationen. Etwa 45 Minuten.', 'Bewegungen')

PK('fall', 'Freier Fall und Würfe', ['b-fallzeit', 'ph1-pk-fa-brunnen', 'ph1-pk-fa-hoch', 'ph1-pk-fa-fallschirm', 'ph1-pk-fa-klick', 'ph1-pk-fa-wurf-tab', 'ph1-pk-fa-weitsprung'], 'Bewegungen')

PFADE, PAKETE = B.PFADE, B.PAKETE
