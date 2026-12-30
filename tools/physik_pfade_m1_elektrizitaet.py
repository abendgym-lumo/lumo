"""Physik Modul 1, Themengebiet Elektrizität: Lernpfade „Strom, Spannung, Widerstand“ und „Schaltungen und elektrische Energie“ (30.12.2026).
Themenpool 7 (7A Stromkreis und Ohm: Wassermodell, U-I-Diagramm, 100 Ω und 400 Ω parallel an 20 V, Vögel am Draht;
7B Leistung und Widerstand: Heizstrahler 1,5 kW 10 h, „Stromverbrauch“, R = ρl/A, Wolfram, Serie 100/400 Ω, Batterie 2100 mAh;
Reflexionsfragen: Leitungsmechanismus, Konstantan 0,2 mm / 18 Ω). Kein eigenes Skriptum vorhanden. Aufgaben ph1-el-*.
Animationen ohm, schaltung. Bilder ph-wassermodell, ph-messen."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

g_kennlinie = [
 {'x': 'U in V', 'y': 'I in A', 'xmax': 12, 'ymax': 1.2, 'xstep': 2, 'ystep': 0.2,
  'kurven': [{'p': [[0, 0], [12, 1.2]], 'name': '10 Ω', 'farbe': '#1f4e9e'}, {'p': [[0, 0], [12, 0.6]], 'name': '20 Ω', 'farbe': '#2e7d32'},
             {'p': [[0, 0], [2, 0.4], [4, 0.6], [6, 0.72], [8, 0.82], [10, 0.9], [12, 0.97]], 'name': 'Glühlampe', 'farbe': '#c0392b'}],
  'unter': 'Kennlinien: Ohmsche Widerstände geben Geraden durch den Ursprung (steiler = kleinerer Widerstand). Die Glühlampe biegt ab: Ihr Draht wird heiß, der Widerstand steigt.'},
]

# =====================================================================================================================
# ELEKTRIZITÄT 1: Strom, Spannung, Widerstand
# =====================================================================================================================
T('Wird der Strom verbraucht?', """**Eine Lampe hängt an einer Batterie. Zwei Drähte: einer hin, einer zurück.** Was glaubst du: Fließt im Rückleiter weniger Strom, weil die Lampe einen Teil „verbraucht“ hat?

> **Mini-Experiment:** Eine Batterie, ein Lämpchen, **ein einziger** Draht. Bring das Lämpchen zum Leuchten. (Es geht nur, wenn der Kreis geschlossen ist: Draht von einem Pol zum Lampenfuß, Lampengewinde direkt an den anderen Pol.)

[[Klick]]

Nein. Im Rückleiter fließt **genau so viel Strom** wie im Hinleiter. Strom ist fließende Ladung, und Ladung geht nicht verloren: Der Stromkreis ist ein geschlossener Kreislauf. Was die Lampe „verbraucht“, ist **Energie**: Sie wandelt elektrische Energie in Licht und Wärme um. Die Elektronen kommen alle zurück, nur mit weniger Energie.

[[Bild ph-wassermodell]]

> **Wassermodell des Stromkreises:**
> | Stromkreis | Wasserkreislauf |
> | Spannungsquelle (Batterie) | Pumpe |
> | Spannung U (Volt) | Druckunterschied |
> | Stromstärke I (Ampere) | Wassermenge pro Sekunde |
> | Widerstand R (Ohm) | Engstelle im Rohr |
> | Verbraucher (Lampe) | Wasserrad |
> | Leitungen | Rohre, Wasser geht nicht verloren |

**Was fließt da eigentlich?** In Metallen sind die äußeren Elektronen frei beweglich („Elektronengas“), die Atomrümpfe bleiben an ihrem Platz. Die Elektronen wandern vom Minuspol zum Pluspol, und zwar langsam (unter einem Millimeter pro Sekunde); der „Schubs“ breitet sich aber fast mit Lichtgeschwindigkeit aus, darum leuchtet die Lampe sofort. Die **technische Stromrichtung** ist (historisch) von Plus nach Minus.

> **Stromstärke:**
> ~ I = Q / t
> 1 Ampere = 1 Coulomb pro Sekunde; 1 C sind 6,24 · 10¹⁸ Elektronen. **Gleichstrom** (Batterie): immer dieselbe Richtung. **Wechselstrom** (Steckdose, 230 V): wechselt 50-mal pro Sekunde die Richtung.""")

T('Messstation: Ohmsches Gesetz', """**Wie hängen Spannung und Stromstärke zusammen?** Miss es.

[[Animation ohm]]

**So gehst du vor:** Stell beim 20-Ω-Widerstand nacheinander 2, 4, 6, 8, 10 V ein und trag I ein. Was fällt beim Quotienten U / I auf? Dann dasselbe mit 10 Ω. Zum Schluss die Glühlampe: Gilt es da auch?

[[Klick]]

> **Ohmsches Gesetz:** Bei vielen Leitern (Metalle bei gleicher Temperatur) ist die Stromstärke proportional zur Spannung. Der Quotient ist der **Widerstand**:
> ~ R = U / I    bzw.    U = R · I
> Einheit Ohm: 1 Ω = 1 V/A. Ein Widerstand von 1 Ω lässt bei 1 V genau 1 A durch.

[[Grafik 1]]

Im **U-I-Diagramm** ist ein ohmscher Widerstand eine Gerade durch den Ursprung. Je flacher die Gerade (weniger Strom bei gleicher Spannung), desto größer der Widerstand. Trägt man U über I auf, ist die Steigung direkt R.

**Nicht-ohmsch:** Bei der **Glühlampe** steigt der Widerstand mit der Temperatur, die Kennlinie krümmt sich. Auch Dioden und Halbleiter halten sich nicht an das Ohmsche Gesetz.

**Messen:** Stromstärke mit dem Amperemeter **in Reihe** (der Strom muss durch das Gerät), Spannung mit dem Voltmeter **parallel** zum Verbraucher (Spannung liegt zwischen zwei Punkten).

[[Bild ph-messen]]""", g_kennlinie)

A('Übung 1: Ohmsches Gesetz', ['st-ohm', 'ph1-el-wasser-zuord', 'st-kennlinie'])

T('Der Widerstand eines Drahts', """**Warum glüht der dünne Wolframdraht in der Glühlampe, die dicken Kupferleitungen zur Lampe aber nicht?**

[[Klick]]

Der Widerstand eines Drahts hängt von drei Dingen ab: Länge, Querschnitt und Material. Ein langer, dünner Draht aus schlecht leitendem Material hat viel Widerstand. Fließt derselbe Strom durch die dicke Kupferleitung und den dünnen Wolframdraht, wird fast die ganze Leistung im Wolfram frei.

> **Widerstand eines Leiters:**
> ~ R = ρ · l / A
> l Länge in m, A Querschnitt in mm², ρ („rho“) spezifischer Widerstand in Ω · mm²/m (Materialkonstante). **Doppelte Länge: doppelter Widerstand. Doppelter Querschnitt: halber Widerstand.**

| Material | ρ in Ω · mm²/m |
| Kupfer | 0,017 |
| Aluminium | 0,027 |
| Eisen | 0,10 |
| Konstantan | 0,50 |
| Wolfram (20 °C) | 0,055 |

**Reflexionsfrage:** Aus 0,2 mm dickem Konstantandraht soll ein 18-Ω-Widerstand werden. A = π · r² = π · 0,1² = 0,0314 mm². l = R · A / ρ = 18 · 0,0314 : 0,5 = **1,13 m**.

**Maturafrage:** Warum steigt in einem Wolframdraht der Widerstand mit der Temperatur? Die Atomrümpfe schwingen bei höherer Temperatur stärker, die Elektronen stoßen öfter an und kommen schlechter durch. Deshalb hat eine kalte Glühlampe (60 W) nur etwa 60 Ω, heiß etwa 880 Ω; der Einschaltstrom ist 15-mal so groß, darum brennen Glühlampen meist beim Einschalten durch. Konstantan heißt so, weil ρ fast nicht von der Temperatur abhängt: gut für Messwiderstände.""")

A('Übung 2: Draht und Messen', ['ph1-el-draht-tab', 'st-messen', 'ph1-el-temperatur-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Stromkreis | geschlossener Kreis; Ladung wird nicht verbraucht, Energie wird umgewandelt |
> | Stromstärke I | I = Q / t, in A; Elektronen wandern von − nach + |
> | Spannung U | „Antrieb“ (Druckunterschied im Wassermodell), in V |
> | Ohmsches Gesetz | R = U / I, in Ω; Kennlinie Gerade durch den Ursprung |
> | nicht-ohmsch | Glühlampe: R steigt mit der Temperatur; Diode |
> | Draht | R = ρ · l / A |
> | Messen | Amperemeter in Reihe, Voltmeter parallel |

**Rückblick:** Fließt im Rückleiter weniger Strom? Formuliere in einem Satz, was im Stromkreis gleich bleibt und was weniger wird.

**Weiter:** Was passiert, wenn mehrere Lampen am selben Kreis hängen, und wie viel kostet der Heizstrahler? Lernpfad [[Lernpfad: Schaltungen und elektrische Energie]].""")

A('Selbsttest', ['ph1-el-st-ladung', 'ph1-el-st-luecke', 'ph1-el-st-stellung-mc'])

PF('strom', 'Strom, Spannung, Widerstand',
   'Wird Strom verbraucht? Wassermodell, Leitung in Metallen, Ohmsches Gesetz an der Messstation, Kennlinien, Widerstand eines Drahts, Messgeräte.',
   'Elektrizität')
PK('strom', 'Strom, Spannung, Widerstand', ['st-kennlinie-r', 'ph1-pk-el-ohm', 'ph1-pk-el-ladung-tab', 'ph1-pk-el-draht', 'ph1-pk-el-zuord', 'ph1-pk-el-klick', 'ph1-pk-el-stellung-mc'], 'Elektrizität')

# =====================================================================================================================
# ELEKTRIZITÄT 2: Schaltungen und elektrische Energie
# =====================================================================================================================
T('Eine Lampe kaputt, alle dunkel?', """**Bei der alten Weihnachtslichterkette ging die ganze Kette aus, wenn ein Lämpchen kaputt war. Zu Hause bleibt der Fernseher an, wenn die Lampe daneben durchbrennt.** Was ist der Unterschied?

> **Mini-Experiment:** Zwei Lämpchen und eine Batterie. Einmal hintereinander (in Reihe), einmal nebeneinander (parallel) anschließen. Helligkeit vergleichen, dann je ein Lämpchen herausdrehen.

[[Klick]]

Die Lichterkette ist eine **Serienschaltung**: ein einziger Weg für den Strom, eine Unterbrechung stoppt alles. Zu Hause sind alle Geräte **parallel** geschaltet: Jedes hat seinen eigenen Weg und bekommt die volle Spannung.

> **Serienschaltung** (hintereinander): ein Weg.
> | Stromstärke | überall gleich: I = I₁ = I₂ |
> | Spannung | teilt sich auf: U = U₁ + U₂ |
> | Gesamtwiderstand | R = R₁ + R₂ (wird größer) |

> **Parallelschaltung** (nebeneinander): mehrere Wege.
> | Spannung | an allen gleich: U = U₁ = U₂ |
> | Stromstärke | teilt sich auf: I = I₁ + I₂ |
> | Gesamtwiderstand | 1/R = 1/R₁ + 1/R₂ (kleiner als der kleinste) |

Merkhilfe: In Serie teilt sich das, was „durch“ muss, nämlich die Spannung auf die Widerstände; parallel teilt sich der Strom auf die Wege. Mehr parallele Wege, weniger Gesamtwiderstand, wie mehr Kassen im Supermarkt.""")

T('Messstation: Serie oder parallel?', """**Zwei Widerstände, 100 Ω und 400 Ω, an 20 V.** Miss Ströme und Spannungen in beiden Schaltungen.

[[Animation schaltung]]

**So gehst du vor:** Parallel: Lies I₁, I₂ und den Gesamtstrom ab, rechne R = U / I. In Serie: Lies U₁ und U₂ ab. Welcher Widerstand bekommt mehr Spannung? Dann ändere R₂ und beobachte.

[[Klick]]

**Maturafrage, parallel:** I₁ = 20 : 100 = **0,2 A**, I₂ = 20 : 400 = **0,05 A**, I = 0,25 A, R = 20 : 0,25 = **80 Ω** (kleiner als 100 Ω). Der kleine Widerstand zieht den größten Strom.

**Maturafrage, Serie:** R = 500 Ω, I = 20 : 500 = **0,04 A**, U₁ = 100 · 0,04 = **4 V**, U₂ = 400 · 0,04 = **16 V**. Der große Widerstand bekommt den größten Teil der Spannung (Spannungsteiler).

**Vögel auf der Hochspannungsleitung** (Maturafrage): Der Vogel sitzt parallel zu einem 10 cm langen Drahtstück. Der Draht hat fast keinen Widerstand, also fällt an diesen 10 cm nur eine winzige Spannung ab, ein paar Millivolt. Zwischen den Vogelfüßen liegt nur diese winzige Spannung, der Vogel ist ein großer Widerstand parallel zu einem winzigen: Es fließt praktisch nichts durch ihn. Gefährlich wird es, wenn er gleichzeitig den Mast oder einen zweiten Draht berührt: Dann liegt die volle Spannung an ihm.""")

A('Übung 1: Schaltungen', ['st-reihe', 'ph1-el-parallel-tab', 'ph1-el-serie-tab'])

T('Elektrische Leistung und Energie', """**Ein Heizstrahler mit 1,5 kW läuft 10 Stunden.** Was kostet das, und warum hat er einen kleinen Widerstand?

[[Klick]]

> **Elektrische Leistung und Arbeit:**
> ~ P = U · I    W = U · I · t = P · t
> Mit U = R · I auch P = R · I² = U² / R. Einheit der Energie: Joule, im Haushalt **Kilowattstunde**: 1 kWh = 1000 W · 3600 s = **3,6 MJ**.

**Maturafrage:** E = 1,5 kW · 10 h = **15 kWh** = 15 · 3,6 MJ = **54 MJ**. Bei 30 Cent pro kWh: 4,50 €. Der Strahler zieht I = P / U = 1500 : 230 = 6,5 A, sein Widerstand ist R = U / I = 230 : 6,5 ≈ 35 Ω.

**Weniger Leistung** bei gleicher Spannung (230 V aus der Steckdose) heißt weniger Strom (P = U · I), und weniger Strom heißt **größerer Widerstand** (R = U / I). Die Stufe „1000 W“ am Heizstrahler schaltet also einen größeren Widerstand ein, zum Beispiel einen längeren oder dünneren Heizdraht.

**„Stromverbrauch“** ist eigentlich ein falsches Wort: Der Strom fließt zurück, verbraucht wird **Energie**, genauer gesagt umgewandelt (Heizstrahler: elektrisch zu Wärme). Was wir bezahlen, sind Kilowattstunden Energie.

**Batterie 2100 mAh:** Das ist eine **Ladung**: 2100 Milliamperestunden heißt 2,1 A für eine Stunde oder 0,21 A für 10 Stunden (Q = I · t). Ein Motor mit 0,55 A läuft damit 2,1 : 0,55 = **3,8 Stunden**. In Coulomb: 2,1 A · 3600 s = 7560 C.

> **Sicherung:** Eine Haushaltssicherung schaltet bei 16 A ab, also bei 230 · 16 ≈ 3,7 kW. Wasserkocher (2 kW) und Heizstrahler (1,5 kW) an derselben Leiste sind schon 3,5 kW: knapp. Dünne Verlängerungskabel werden bei 16 A heiß (P = R · I²).""")

A('Übung 2: Leistung und Energie', ['st-kocher', 'ph1-el-heizstrahler-tab', 'ph1-el-vogel-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Serie | ein Weg; I gleich, U teilt sich, R = R₁ + R₂ |
> | parallel | mehrere Wege; U gleich, I teilt sich, 1/R = 1/R₁ + 1/R₂; Haushalt |
> | Leistung | P = U · I = R · I² = U²/R, in W |
> | Energie | W = P · t; 1 kWh = 3,6 MJ |
> | Ladung | Q = I · t; 2100 mAh = 2,1 A für 1 h |
> | Vogel am Draht | parallel zu einem winzigen Widerstand: fast keine Spannung zwischen den Füßen |

**Rückblick:** Lichterkette und Fernseher: Welche Schaltung ist welche, und woran erkennst du es?""")

A('Selbsttest', ['ph1-el-st-akku', 'st-parallel', 'ph1-el-st-stellung2-mc'])

PF('schaltung', 'Schaltungen und elektrische Energie',
   'Lichterkette und Fernseher: Serien- und Parallelschaltung an der Messstation, Vögel am Draht, Leistung, Kilowattstunde, Heizstrahler, Batterie in mAh, Sicherung.',
   'Elektrizität')
PK('schaltung', 'Schaltungen und elektrische Energie', ['st-kwh', 'ph1-pk-el-serie', 'ph1-pk-el-parallel', 'ph1-pk-el-leistung-tab', 'ph1-pk-el-luecke', 'ph1-pk-el-akku', 'ph1-pk-el-stellung2-mc'], 'Elektrizität')

PFADE, PAKETE = B.PFADE, B.PAKETE
