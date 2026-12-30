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

T('Von m/s zu km/h', """**Tom geht 1 m in jeder Sekunde. Wie weit kommt er in einer Stunde?** Schätze zuerst, dann lass ihn losgehen.

[[Animation kmh]]

[[Klick]]

**Schritt für Schritt:** Eine Minute hat 60 Sekunden, eine Stunde hat 60 Minuten. Also zweimal mal 60.

| Zeit | Weg bei 1 m/s |
| 1 s | 1 m |
| 1 min = 60 s | 60 · 1 m = 60 m |
| 1 h = 60 min | 60 · 60 m = 3600 m = **3,6 km** |

> **Umrechnung:**
> ~ 1 m/s = 3,6 km/h
> Wer in jeder Sekunde 1 m schafft, schafft in einer Stunde 3600 m, das sind 3,6 km.

[[Klick]]

**Und bei 10 m/s?** Zehnmal so schnell, also in einer Stunde zehnmal so weit: 10 · 3,6 km = 36 km. Das sind **36 km/h**.

**Umgekehrt:** Ein Auto fährt mit 72 km/h. In einer Stunde schafft es 72 km = 72 000 m. Eine Stunde hat 3600 s, also schafft es in jeder Sekunde 72 000 m : 3600 = 20 m. Das sind **20 m/s**. Kürzer: 72 : 3,6 = 20.

> | Umrechnung | Rechnung | Beispiel |
> | von m/s auf km/h | mal 3,6 | 10 m/s = 36 km/h |
> | von km/h auf m/s | durch 3,6 | 72 km/h = 20 m/s |
> **Kontrolle:** Die Zahl bei km/h ist immer die größere.""")

T('Messstation: Skalen ablesen', """**Wie lang ist der Stift genau? Kann man das überhaupt genau wissen?**

[[Animation messen]]

Lies ab, trag deine Ablesung ein und vergleiche. Probiere auch die Zeigerwaage. Wie oft liegst du innerhalb einer halben Skalenteilung?

[[Klick]]

> **Jede Messung hat eine Unsicherheit.** Man liest die Skala ab und schätzt noch eine halbe Teilung dazu: Lineal mit Millimetern, also auf 0,05 cm genau. Mehr Stellen anzuschreiben wäre eine Täuschung.
> **Mehrmals messen und mitteln:** Streuen die Werte (Handstoppuhr!), nimm den Mittelwert aus mehreren Messungen. Er ist verlässlicher als jede Einzelmessung.

> **Mini-Experiment, Reaktionszeit:** Dein Nachbar hält ein Lineal senkrecht, du hältst Daumen und Zeigefinger offen bei der Null. Er lässt ohne Vorwarnung los, du greifst zu. Aus der Fallstrecke folgt die Reaktionszeit: 10 cm sind etwa 0,14 s, 20 cm etwa 0,20 s (warum, zeigt der [[Lernpfad: Freier Fall und Würfe]]). Fünfmal messen, Mittelwert bilden. Wer im Kurs ist am schnellsten?""")

A('Übung 1: Einheiten und Messen', ['g-vorsilben', 'ph1-gl-umrechnen-tab', 'ph1-gl-kmh-tab', 'ph1-gl-kmh-mc', 'ph1-gl-messen-mc'])

T('Skalar und Vektor', """**Das Wiener Riesenrad dreht sich ganz gleichmäßig, jede Gondel ist mit 2,7 km/h unterwegs. Bleibt die Geschwindigkeit deiner Gondel gleich?** Entscheide dich zuerst allein, dann besprich es mit deinem Nachbarn.

[[Klick]]

Nein! Das **Tempo** bleibt zwar gleich, aber die **Richtung** ändert sich dauernd: Links geht es hinauf, oben waagrecht dahin, rechts hinunter. Geschwindigkeit ist mehr als eine Zahl: Sie hat eine Richtung.

[[Bild ph-vektor]]

| Skalar | Vektor |
| nur eine Zahl mit Einheit | Zahl mit Einheit **und Richtung**, als Pfeil gezeichnet |
| Masse 70 kg, Zeit 12 s, Energie | Geschwindigkeit 20 m/s nach Norden, Kraft |

> **Vektor:** Ein Pfeil. Seine Länge zeigt den Betrag, seine Richtung die Richtung der Größe. Ein Vektor ändert sich, wenn sich der Betrag **oder** die Richtung ändert.

Vektoren addiert man, indem man die Pfeile aneinanderhängt: Ein Boot fährt mit 3 m/s quer über einen Fluss, der mit 4 m/s strömt. Gegenüber dem Ufer bewegt es sich schräg mit 5 m/s (das Dreieck 3-4-5).

In der Physik heißt darum jede Änderung der Geschwindigkeit, auch nur der Richtung, **Beschleunigung**. Deine Gondel wird also dauernd beschleunigt, obwohl sie nie schneller wird. Mehr dazu im [[Lernpfad: Kreisbewegung und Drehimpuls]].""")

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
> | Tempo umrechnen | 1 m/s = 3,6 km/h: auf km/h mal 3,6, auf m/s durch 3,6 |
> | Messen | Skala ablesen, halbe Teilung schätzen; mehrmals messen und mitteln |
> | Skalar / Vektor | Skalar: Zahl mit Einheit (Masse, Zeit); Vektor: auch Richtung (Geschwindigkeit, Kraft) |
> | Bezugssystem | Ruhe und Bewegung sind relativ; meist beziehen wir uns auf den Boden |
> | Massenpunkt | Modell: ganze Masse in einem Punkt, nur der Ort zählt |

**Rückblick:** Am Anfang hast du überlegt, ob „Das Auto fährt 80“ eine physikalische Angabe ist und ob die Gondel am Riesenrad beschleunigt wird. Was hast du vorher geglaubt, was weißt du jetzt? Schreib zwei Sätze ins Heft.

**Weiter geht es** mit der ersten richtigen Bewegung: [[Lernpfad: Gleichförmig und beschleunigt]].""")

A('Selbsttest', ['ph1-gl-st-einheit-luecke', 'ph1-gl-st-kurve-mc', 'ph1-gl-mittelwert-tab', 'g-runden'])

PF('grundlagen', 'Grundlagen: Größen, Einheiten und Vektoren',
   'Vorspann für Modul 1: physikalische Größen und SI-Einheiten, Vorsilben und Umrechnen, von m/s zu km/h, Skalen ablesen und Messunsicherheit, Skalar und Vektor, Bezugssystem und Massenpunkt. Etwa 40 Minuten.', 'Bewegungen')

PK('grundlagen', 'Grundlagen: Größen, Einheiten und Vektoren', ['g-basis', 'ph1-pk-gl-einheiten-zuord', 'ph1-pk-gl-vorsilben-luecke', 'ph1-pk-gl-umrechnen-tab', 'ph1-pk-gl-messung-mc', 'ph1-pk-gl-mittelwert-tab', 'ph1-pk-gl-skalar-mc'], 'Bewegungen')

# =====================================================================================================================
# BEWEGUNGEN 1: Gleichförmig und beschleunigt (Bezugssysteme, Skalar/Vektor, Massenpunkt, Translation, Diagramme)
# Kontext Sport (neuer Lehrplan 7. Klasse „Mechanik im Kontext Sport“): 100-m-Lauf, dazu Auto und Straßenverkehr.
# =====================================================================================================================
T('Wie schnell ist ein Sprinter?', """**Usain Bolt lief 2009 in Berlin die 100 m in 9,58 s, Weltrekord bis heute.** Wie schnell war er?

[[Klick]]

Dafür brauchen wir zwei Angaben: den zurückgelegten Weg **Δs** und die Zeit **Δt** dafür. Das Zeichen Δ („Delta“) steht für eine Differenz.

~ Weg: Δs = 100 m
~ Zeit: Δt = 9,58 s
~ Geschwindigkeit: v = [[Δs | Δt]] = [[100 m | 9,58 s]] ≈ 10,4 m/s
~ in km/h: v = 10,4 · 3,6 ≈ 37,4 km/h

Das ist seine **mittlere Geschwindigkeit** (Durchschnittsgeschwindigkeit): In jeder Sekunde kam er im Schnitt 10,4 m weiter. Warum man für km/h mal 3,6 rechnet, siehst du Schritt für Schritt im [[Lernpfad: Grundlagen: Größen, Einheiten und Vektoren]].

[[Klick]]

> **Mittlere Geschwindigkeit:** zurückgelegter Weg durch die dafür gebrauchte Zeit.
> ~ v = [[Δs | Δt]]
> | Zeichen | Bedeutung |
> | Δs | Weg zwischen zwei Zeitpunkten |
> | Δt | Zeit dazwischen |
> | v | mittlere Geschwindigkeit, in m/s oder km/h |
> ~ Umrechnung: 1 m/s = 3,6 km/h""")

T('War Bolt immer gleich schnell?', """**Im Durchschnitt lief Bolt 10,4 m/s. War er am Start, in der Mitte und am Ende gleich schnell?** Entscheide dich zuerst allein, dann besprich es mit deinem Nachbarn.

[[Animation sprint]]

[[Klick]]

Nein. Das zeigen auch die Zwischenzeiten von damals (gerundet):

| Marke in m | 0 | 20 | 40 | 60 | 80 | 100 |
| Zeit in s | 0 | [[+]] 2,9 | [[+]] 4,6 | [[+]] 6,3 | [[+]] 7,9 | [[+]] 9,6 |

[[Klick]]

**Wie schnell war er auf den ersten 20 m?**

~ Δs = 20 m − 0 m = 20 m
~ Δt = 2,9 s − 0 s = 2,9 s
~ v = [[Δs | Δt]] = [[20 m | 2,9 s]] ≈ 6,9 m/s

[[Klick]]

Zwischen 60 m und 80 m war er fast doppelt so schnell. Das rechnest du in Übung 1 selbst nach.

[[Klick]]

| Am Start | In der Mitte | Am Ende |
| [[+]] wird schneller (**beschleunigt**) | [[+]] läuft fast gleichmäßig | [[+]] wird ein wenig langsamer |

> **Mittlere Geschwindigkeit:** Durchschnitt über eine ganze Strecke.
> **Momentangeschwindigkeit:** Geschwindigkeit in einem bestimmten Zeitpunkt, so wie auf dem Tacho oder am Sportradar.""")

T('Gleichförmig: immer gleich schnell', """**Mia fährt mit dem E-Scooter, 5 m in jeder Sekunde.** Wie wird das Weg-Zeit-Diagramm ihrer Fahrt aussehen? Skizziere es zuerst ins Heft, dann lass Mia losfahren.

[[Animation gleichst]]

[[Klick]]

In gleichen Zeiten legt Mia gleiche Wege zurück. So eine Bewegung heißt **gleichförmig**. Im Diagramm entsteht eine **Gerade**.

[[Klick]]

**Was sagt die Steigung dieser Geraden?** Wir lesen zwei Punkte ab:

[[Bild ph-st-dreieck]]

| Zeit t | 5 s | 8 s |
| Weg s | [[+]] 25 m | [[+]] 40 m |

~ Δs = 40 m − 25 m = 15 m
~ Δt = 8 s − 5 s = 3 s
~ Steigung = [[Δs | Δt]] = [[15 m | 3 s]] = 5 m/s

[[Klick]]

Das ist genau Mias Geschwindigkeit.

> **Im Weg-Zeit-Diagramm ist die Steigung die Geschwindigkeit.**
> ~ v = [[Δs | Δt]]""")

T('Was zeigt Mias Tacho?', """**Mia fährt noch einmal, immer mit 5 m/s.** Wie sieht jetzt das Geschwindigkeit-Zeit-Diagramm aus? Achte auf die Fläche unter der blauen Linie.

[[Animation gleichvt]]

[[Klick]]

**Wie groß ist diese Fläche?** Sie ist ein Rechteck.

[[Bild ph-fl-rechteck]]

~ Breite: t = 10 s
~ Höhe: v = 5 m/s
~ Fläche: s = v · t
~ s = 5 · 10 = 50 m

[[Klick]]

So weit ist Mia in 10 s gefahren: Die Fläche unter der Linie ist der **Weg**.

[[Klick]]

> **Gleichförmige Bewegung (gleichförmige Translation):** Die Geschwindigkeit bleibt nach Betrag und Richtung gleich.
> ~ s = v · t
> | Weg-Zeit-Diagramm | Geschwindigkeit-Zeit-Diagramm |
> | [[Skizze ph-mb-st1]] | [[Skizze ph-mb-vt1]] |
> | Gerade durch den Ursprung, **Steigung = Geschwindigkeit** | waagrechte Linie, **Fläche = Weg** |""")

A('Übung 1: Geschwindigkeit', ['g-kmh', 'b-mittelv', 'ph1-bw-bolt-tab'])

T('Beschleunigen: Tom fährt an', """**Tom steht an der Ampel, sie wird grün.** Schau zuerst nur auf die Straße: Wie viele Meter schafft er in der 1. Sekunde, wie viele in der 2., in der 3.?

[[Animation anfahrtv]]

[[Klick]]

| Sekunde | 1. | 2. | 3. | 4. |
| Weg in dieser Sekunde | [[+]] 1 m | [[+]] 3 m | [[+]] 5 m | [[+]] 7 m |

[[Klick]]

Jedes Wegstück ist länger als das vorige: Tom wird immer schneller.

[[Klick]]

**Wie stark ändert sich seine Geschwindigkeit?** Wir lesen im Diagramm zwei Punkte ab:

[[Bild ph-vt-dreieck]]

| Zeit t | 2 s | 5 s |
| Geschwindigkeit v | [[+]] 4 m/s | [[+]] 10 m/s |

~ Δv = 10 m/s − 4 m/s = 6 m/s
~ Δt = 5 s − 2 s = 3 s
~ a = [[Δv | Δt]] = [[6 m/s | 3 s]] = 2 m/s²

[[Klick]]

In jeder Sekunde wird Tom um 2 m/s schneller. Das ist seine **Beschleunigung a**.

[[Klick]]

> **Beschleunigung:** Änderung der Geschwindigkeit pro Zeit.
> ~ a = [[Δv | Δt]]
> Einheit: (m/s) pro s, geschrieben **m/s²**.
> Beim Bremsen ist Δv negativ, man spricht von Verzögerung.""")

T('Wie weit kommt Tom?', """**Tom fährt aus dem Stand an, a = 2 m/s². Wie weit kommt er in 6 s?** Der Weg ist wieder die Fläche unter der blauen Linie. Welche Form hat sie jetzt?

[[Klick]]

Zuerst die Geschwindigkeit nach 6 s:

~ v = a · t
~ v = 2 · 6 = 12 m/s

[[Klick]]

[[Bild ph-fl-dreieck]]

Die Fläche ist ein **Dreieck**, also Grundlinie mal Höhe halbe:

~ Grundlinie: t = 6 s
~ Höhe: v = 12 m/s
~ Fläche: s = [[t · v | 2]]
~ s = [[6 · 12 | 2]] = 36 m

[[Klick]]

**Das geht auch allgemein.** Die Höhe ist v = a · t, die setzen wir ein:

[[Bild ph-fl-dreieck-a]]

~ s = [[t · v | 2]]
~ s = [[t · a · t | 2]]
~ s = [[a · t² | 2]]

[[Klick]]

**Und das Weg-Zeit-Diagramm?** Wird es wieder eine Gerade? Was glaubst du?

[[Animation anfahrts]]

[[Klick]]

> **Gleichmäßig beschleunigte Bewegung aus dem Stand** (a bleibt gleich):
> ~ v = a · t
> ~ s = [[a · t² | 2]]
> | Weg-Zeit-Diagramm | Geschwindigkeit-Zeit-Diagramm |
> | [[Skizze ph-mb-st2]] | [[Skizze ph-mb-vt2]] |
> | **Parabel:** doppelte Zeit, vierfacher Weg | steigende Gerade, **Steigung = a, Fläche = Weg** |""")

A('Übung 2: Diagramme lesen', ['b-vt-lesen', 'b-beschl', 'b-st-klick'])

T('Bremsen: Warum Tempo so viel ausmacht', """**Landstraße, 90 km/h. Plötzlich steht 50 m vor dir ein Reh. Geht sich das aus?** Entscheide dich, dann schau zu.

[[Animation bremsen]]

[[Klick]]

Zuerst vergeht rund eine Sekunde, bis der Fuß auf der Bremse ist. In dieser Zeit fährt das Auto ungebremst weiter, das ist der **Reaktionsweg**. Erst dann beginnt der **Bremsweg**.

[[Klick]]

**Wie lang ist der Bremsweg?** Er ist wieder die Fläche unter der blauen Linie, ein Dreieck:

[[Bild ph-fl-brems]]

Die Bremszeit t kennen wir noch nicht:

~ v = a · t | : a
~ t = [[v | a]]

[[Klick]]

Das setzen wir für die Grundlinie ein:

~ s = [[v | 2]] · t
~ s = [[v | 2]] · [[v | a]]
~ s = [[v² | 2 · a]]

[[Klick]]

> **Zeitfreie Gleichung und Bremsweg:**
> ~ v² = 2 · a · s
> ~ s = [[v² | 2 · a]]
> Der Bremsweg wächst mit dem **Quadrat** der Geschwindigkeit: doppeltes Tempo, vierfacher Bremsweg.
> | [[Skizze ph-mb-brems]] |
> **Anhalteweg = Reaktionsweg + Bremsweg**""""")

T('Geht es sich mit dem Reh aus?', """**Bleibt Tom vor dem Reh stehen?** Berechne seinen Anhalteweg.

[[Bild ph-reh]]

| Gegeben | Wert |
| Tempo | [[+]] 90 km/h |
| Abstand zum Reh | [[+]] 50 m |
| Reaktionszeit | [[+]] 1 s |
| Bremsverzögerung (trockener Asphalt) | [[+]] a = 10 m/s² |

[[Klick]]

~ Tempo: v = 90 : 3,6 = 25 m/s
~ Reaktionsweg: s₁ = v · t = 25 · 1 = 25 m
~ Bremsweg: s₂ = [[v² | 2 · a]] = [[25² | 2 · 10]] = [[625 | 20]] ≈ 31 m
~ Anhalteweg: s₁ + s₂ = 25 + 31 = 56 m

Das sind um 6 m zu viel.

[[Klick]]

**Und mit 72 km/h?**

~ Tempo: v = 72 : 3,6 = 20 m/s
~ Reaktionsweg: s₁ = 20 · 1 = 20 m
~ Bremsweg: s₂ = [[20² | 2 · 10]] = [[400 | 20]] = 20 m
~ Anhalteweg: s₁ + s₂ = 20 + 20 = 40 m

Das Reh lebt.

[[Klick]]

| Tempo | 30 km/h | 50 km/h | 100 km/h |
| v in m/s | [[+]] 8,3 | [[+]] 13,9 | [[+]] 27,8 |
| Reaktionsweg (1 s) | [[+]] 8,3 m | [[+]] 13,9 m | [[+]] 27,8 m |
| Bremsweg (a = 10 m/s²) | [[+]] 3,5 m | [[+]] 9,7 m | [[+]] 39 m |

[[Klick]]

**Stellung nehmen:** In vielen Städten gilt in Wohngebieten Tempo 30 statt 50. Eine Autofahrerin sagt: „Das bringt fast nichts, 20 km/h weniger.“ Nimm aus physikalischer Sicht Stellung. Nenne zwei Argumente mit Zahlen.

[[Klick]]

**Mögliche Antwort:** Nach wie vielen Metern steht das Auto?

| Tempo | Reaktionsweg | Bremsweg | Anhalteweg |
| 50 km/h | 13,9 m | 9,7 m | [[+]] 23,6 m |
| 30 km/h | 8,3 m | 3,5 m | [[+]] 11,8 m |

[[Klick]]

**1. Argument:** Der Bremsweg ist mit Tempo 30 nur gut ein Drittel so lang, weil er mit dem Quadrat der Geschwindigkeit wächst.

[[Klick]]

**2. Argument:** Läuft 15 m vor dem Auto ein Kind auf die Straße, steht das Auto mit Tempo 30 rechtzeitig. Mit Tempo 50 hat es gerade erst zu bremsen begonnen.""")

A('Übung 3: Bremsen', ['b-bremsweg', 'ph1-bw-anhalte-tab', 'b-st-luecke'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | gleichförmig | v bleibt gleich, s = v · t; s-t-Gerade, v-t waagrecht, Fläche = Weg |
> | beschleunigt | a = Δv/Δt in m/s², aus dem Stand v = a · t und s = a · t²/2; s-t-Parabel |
> | zeitfrei | v² = 2 · a · s, Bremsweg wächst mit dem Quadrat der Geschwindigkeit |
> | Diagramme | Steigung der s-t-Linie = Geschwindigkeit, Fläche unter der v-t-Linie = Weg |

**Rückblick:** Am Anfang hast du überlegt, ob ein Sprinter die ganze Zeit gleich schnell ist, und ob sich das Bremsen vor dem Reh ausgeht. Was hast du vorher geglaubt, was weißt du jetzt? Schreib zwei Sätze ins Heft.

**Zum Weiterdenken:** Warum braucht ein Auto zum Anfahren und zum Bremsen eine Kraft, zum Dahinrollen aber fast keine? Das klärt der [[Lernpfad: Newtons Gesetze]].""")

A('Selbsttest', ['ph1-bw-st-ueberholen', 'ph1-bw-st-diagramm', 'ph1-bw-st-tempo'])

PF('bewegung', 'Gleichförmig und beschleunigt',
   'Vom 100-m-Lauf zum Bremsweg: Geschwindigkeit, gleichförmige und beschleunigte Bewegung, s-t- und v-t-Diagramme, die während der Fahrt entstehen. Etwa 45 Minuten.', 'Bewegungen')

PK('bewegung', 'Gleichförmig und beschleunigt', ['ph1-pk-bw-radweg', 'ph1-pk-bw-mondlaser', 'ph1-pk-bw-luecke', 'b-vt-klick', 'ph1-pk-bw-beschl', 'ph1-pk-bw-weg', 'ph1-pk-bw-diagramm'], 'Bewegungen')

# =====================================================================================================================
# BEWEGUNGEN 2: Freier Fall und Würfe (freier Fall, Unabhängigkeitsprinzip, waagrechter und schiefer Wurf)
# =====================================================================================================================
T('Was fällt schneller?', """**Du lässt eine Stahlkugel und eine gleich große Holzkugel gleichzeitig aus 2 m Höhe fallen. Welche ist zuerst unten?** Entscheide dich zuerst allein, dann besprich es mit deinem Nachbarn.

[[Klick]]

Die meisten Menschen sagen: die schwere. Das dachte auch Aristoteles vor 2300 Jahren. Galilei zeigte um 1600, dass es nicht stimmt: Die Kugeln kommen gleichzeitig an.

[[Klick]]

**Und Hammer und Feder?** Das probierte 1971 der Astronaut David Scott auf dem Mond aus. Vergleiche mit der Erde:

[[Animation hammerfeder]]

[[Klick]]

| | Erde | Mond |
| Luft | [[+]] ja | [[+]] nein |
| Hammer und Feder | [[+]] Hammer zuerst unten | [[+]] gleichzeitig unten |

[[Klick]]

Die Feder fällt bei uns nur deshalb langsamer, weil die Luft sie bremst.

> **Freier Fall:** Fall ohne Luftwiderstand.
> **Im freien Fall sind alle Körper gleich schnell,** egal wie schwer sie sind.""")

T('Die Erdbeschleunigung g', """**Ein Stein fällt in eine tiefe Schlucht. Wie schnell ist er nach 1 s, nach 2 s, nach 3 s?** Was glaubst du?

[[Klick]]

Messungen zeigen: **In jeder Sekunde wird der Stein um 10 m/s schneller.**

| Zeit t | 0 s | 1 s | 2 s | 3 s |
| Geschwindigkeit v | [[+]] 0 m/s | [[+]] 10 m/s | [[+]] 20 m/s | [[+]] 30 m/s |

[[Klick]]

[[Bild ph-fall-v]]

Daraus berechnen wir seine Beschleunigung:

~ Δv = 30 m/s − 0 m/s = 30 m/s
~ Δt = 3 s − 0 s = 3 s
~ a = [[Δv | Δt]] = [[30 m/s | 3 s]] = 10 m/s²

[[Klick]]

> **Erdbeschleunigung g:** Beschleunigung beim freien Fall auf der Erde.
> ~ g ≈ 9,81 m/s²
> Zum Kopfrechnen nehmen wir:
> ~ g ≈ 10 m/s²
> In jeder Sekunde wird ein frei fallender Körper um 10 m/s schneller.""")

T('Halbe Zeit, halber Weg?', """**Tom lässt von einer 20 m hohen Brücke eine Wasserbombe in den Fluss fallen. Nach 2 s klatscht sie auf. Wo ist sie nach 1 s?** Auf halber Höhe? Was glaubst du?

[[Animation fallen]]

[[Klick]]

| Zeit t | 0,5 s | 1 s | 1,5 s | 2 s |
| Fallweg s | [[+]] 1,25 m | [[+]] 5 m | [[+]] 11,25 m | [[+]] 20 m |
| v in m/s | [[+]] 5 | [[+]] 10 | [[+]] 15 | [[+]] 20 |

[[Klick]]

Nach der halben Zeit ist erst ein **Viertel** des Weges geschafft: 5 m von 20 m.

[[Klick]]

**Woher kommen diese Zahlen?** Der freie Fall ist eine gleichmäßig beschleunigte Bewegung aus dem Stand, so wie Toms Auto an der Ampel. Nur ist jetzt a = g:

~ s = [[a · t² | 2]]
~ s = [[g · t² | 2]]
~ s = [[10 · t² | 2]] = 5 · t²

[[Klick]]

**Wir prüfen es für t = 2 s:**

~ v = g · t = 10 · 2 = 20 m/s
~ s = 5 · t² = 5 · 2² = 20 m

[[Klick]]

> **Freier Fall aus der Ruhe:**
> ~ v = g · t
> ~ s = [[g · t² | 2]]
> | doppelte Zeit, vierfacher Fallweg |
> | [[Skizze ph-mb-fall]] |""")

T('Und auf dem Mond?', """**Auf dem Mond fällt ein Stein in der 1. Sekunde nur 0,8 m. Wie weit ist er nach 2 s gefallen?** Schätze ohne Formel.

[[Klick]]

Doppelte Zeit, vierfacher Fallweg. Das gilt auch auf dem Mond:

| Zeit t | 1 s | 2 s |
| Fallweg auf dem Mond | 0,8 m | [[+]] 4 · 0,8 m = 3,2 m |
| Fallweg auf der Erde | 5 m | [[+]] 4 · 5 m = 20 m |""")

T('Mit Luftwiderstand: der Fallschirmsprung', """**Tom springt mit dem Fallschirm aus dem Flugzeug. Wird er bis zum Öffnen des Schirms immer schneller?** Was glaubst du? Achte auf den roten Pfeil.

[[Animation fallschirm]]

[[Klick]]

Nein. Nach etwa 10 s bleibt seine Geschwindigkeit gleich. Er hat seine **Endgeschwindigkeit** erreicht.

[[Klick]]

**Warum?** Je schneller er fällt, desto größer wird der **Luftwiderstand**. Irgendwann ist er genau so groß wie die Gewichtskraft.

[[Klick]]

[[Bild ph-luftkraft]]

| Phase | Geschwindigkeit |
| 1. nach dem Absprung | [[+]] wird größer |
| 2. nach etwa 10 s | [[+]] bleibt 50 m/s (180 km/h) |
| 3. Schirm geht auf | [[+]] wird kleiner |
| 4. vor der Landung | [[+]] bleibt 5 m/s (18 km/h) |

[[Klick]]

> **Endgeschwindigkeit:** Ein fallender Körper wird so lange schneller, bis der Luftwiderstand genauso groß ist wie die Gewichtskraft.
> ~ F_Luft = F_G
> Ab dann fällt er gleichförmig.

[[Klick]]

**Und die Feder?** Ihre Gewichtskraft ist winzig. Der Luftwiderstand gleicht sie schon bei kleiner Geschwindigkeit aus.""")

A('Übung 1: Freier Fall', ['ph1-fa-tab', 'ph1-fa-turm', 'ph1-fa-luft-luecke'])

T('Der waagrechte Wurf: zwei Münzen, ein Klimpern', """**Zwei Münzen liegen am Tischrand. Die eine schnippst du kräftig weg, die andere schubst du im selben Moment nur ganz leicht über die Kante. Welche klimpert zuerst am Boden?** Was glaubst du? Probiere es aus und **hör** genau hin.

[[Animation wurfpaar]]

[[Klick]]

Man hört nur **ein** Klimpern. In Zeitlupe und aus 5 m Höhe siehst du, warum.

[[Klick]]

Beide Bälle sind in jedem Moment **gleich hoch** und landen gleichzeitig.

[[Klick]]

**Wie weit fliegt der geworfene Ball?** Probiere die drei Geschwindigkeiten aus:

| Abwurf mit v₀ | 2 m/s | 4 m/s | 6 m/s |
| Fallzeit aus 5 m Höhe | [[+]] 1 s | [[+]] 1 s | [[+]] 1 s |
| Wurfweite | [[+]] 2 m | [[+]] 4 m | [[+]] 6 m |

[[Klick]]

Die Fallzeit ist immer gleich. Doppelt so schnell geworfen heißt nur: doppelt so weit.

[[Klick]]

[[Bild ph-wurf-waag]]

> **Unabhängigkeitsprinzip:** Die waagrechte und die senkrechte Bewegung beeinflussen einander nicht.
> **Waagrecht** gleichförmig:
> ~ s = v₀ · t
> **Senkrecht** freier Fall:
> ~ h = [[g · t² | 2]]
> Die Bahn ist eine **Wurfparabel**.""")

T('Rechenbeispiel: der Klippensprung', """**Eine Klippenspringerin springt ins Meer. Am Fuß der Klippe ragen Felsen ins Wasser. Wie schnell muss sie mindestens waagrecht abspringen?**

[[Bild ph-klippe]]

[[Klick]]

**1. Wie lange fällt sie?** Dafür zählt nur die Höhe, h = 20 m:

~ h = 5 · t²
~ 20 = 5 · t² | : 5
~ 4 = t² | √
~ t = 2 s

[[Klick]]

**2. Wie schnell muss sie sein?** Waagrecht ist die Bewegung gleichförmig:

~ s = 6 m
~ t = 2 s
~ v₀ = [[s | t]] = [[6 m | 2 s]] = 3 m/s

[[Klick]]

Sie muss mit mehr als 3 m/s wegspringen, das sind rund 11 km/h: ein paar flotte Laufschritte Anlauf.""")

T('Der schiefe Wurf: Welcher Winkel ist der beste?', """**Fußball, Kugelstoßen, Weitsprung: Alle „werfen“ schräg nach oben. Bei welchem Winkel fliegt ein Körper am weitesten?** Was glaubst du?

[[Animation wurfdrei]]

[[Klick]]

| Winkel | 30° | 45° | 60° |
| Wurfweite | [[+]] 8,7 m | [[+]] 10 m | [[+]] 8,7 m |
| Flugzeit | [[+]] 1,0 s | [[+]] 1,4 s | [[+]] 1,7 s |

[[Klick]]

Am weitesten fliegt der Ball bei **45°**. Mit 30° und 60° fliegt er gleich weit, der steile Wurf geht aber höher und dauert länger.

[[Klick]]

[[Bild ph-wurf-schief]]

> **Schiefer Wurf:** Der Körper fliegt gleichförmig in Abwurfrichtung und fällt gleichzeitig frei.
> Die Bahn ist eine **Parabel**.
> Ohne Luftwiderstand ist die Wurfweite bei **45°** am größten.

[[Klick]]

**Im Sport ist der beste Winkel meistens kleiner. Warum?**

| Sportart | Winkel | Grund |
| Kugelstoßen | etwa 40° | [[+]] Die Kugel fliegt schon in 2 m Höhe los. |
| Weitsprung | etwa 20° | [[+]] Das Tempo kommt aus dem Anlauf. Wer steiler abspringt, bremst sich ab. |""")

T('Der Affenschuss', """**Tom zielt mit der Bananenkanone genau auf den Affen. Der Affe sieht den Schuss und lässt sich fallen. Trifft die Banane trotzdem?** Entscheide dich, dann probiere es aus, auch mit ausgeschalteter Schwerkraft.

[[Animation affenschuss]]

[[Klick]]

Sie trifft immer, wenn sie schnell genug ist.

[[Klick]]

| | Banane | Affe |
| ohne Schwerkraft | [[+]] fliegt gerade zum Affen | [[+]] bleibt am Ast |
| mit Schwerkraft | [[+]] fällt um g · t²/2 unter die Ziellinie | [[+]] fällt um g · t²/2 unter den Ast |

[[Klick]]

Beide fallen in derselben Zeit um dasselbe Stück. Das ist wieder das **Unabhängigkeitsprinzip**.

Wie hoch und wie schnell etwas fliegt, kann man auch ohne Zeiten ausrechnen, nur mit der Energie: [[Lernpfad: Arbeit und Energie]].""")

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

Ja, das stimmt.

**1. Flugzeit:** Am Mond ist die Fallbeschleunigung nur ein Sechstel. Der Ball ist sechsmal so lang in der Luft und kommt in dieser Zeit sechsmal so weit.

**2. Luft:** Auf der Erde bremst zusätzlich der Luftwiderstand, am Mond gibt es keine Luft. Darum „mindestens“.

(Shepard selbst kam nicht so weit: Im steifen Raumanzug konnte er nur mit einer Hand schlagen.)""")

A('Selbsttest', ['ph1-fa-st-paket', 'ph1-fa-st-mond', 'ph1-fa-st-stellung'])

PF('fall', 'Freier Fall und Würfe',
   'Was fällt schneller? Erdbeschleunigung, Fallformeln, Luftwiderstand und Fallschirm, Unabhängigkeitsprinzip, waagrechter und schiefer Wurf im Sport. Mit Animationen in Zeitlupe. Etwa 45 Minuten.', 'Bewegungen')

PK('fall', 'Freier Fall und Würfe', ['b-fallzeit', 'ph1-pk-fa-brunnen', 'ph1-pk-fa-hoch', 'ph1-pk-fa-fallschirm', 'ph1-pk-fa-klick', 'ph1-pk-fa-wurf-tab', 'ph1-pk-fa-weitsprung'], 'Bewegungen')

PFADE, PAKETE = B.PFADE, B.PAKETE
