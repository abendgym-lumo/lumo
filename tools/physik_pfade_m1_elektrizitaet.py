"""Physik Modul 1, Themengebiet Elektrizität: Lernpfade „Strom, Spannung, Widerstand“ und „Schaltungen und elektrische Energie“ (30.12.2026).
Aufgaben ph1-el-*.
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
> Einheit Ampere: 1 A = 1 Coulomb pro Sekunde. 1 C sind 6,24 · 10¹⁸ Elektronen.
> **Gleichstrom** (Batterie): immer dieselbe Richtung.
> **Wechselstrom** (Steckdose, 230 V): wechselt 50-mal pro Sekunde die Richtung.""")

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

T('Der Widerstand eines Drahts', """**Der Heizdraht im Toaster glüht, das Anschlusskabel bleibt kühl, obwohl durch beide derselbe Strom fließt.** Warum?

[[Klick]]

Der Widerstand eines Drahts hängt von drei Dingen ab: Länge, Querschnitt und Material. Ein langer, dünner Draht aus schlecht leitendem Material hat viel Widerstand. Fließt derselbe Strom durch das dicke Kupferkabel und den dünnen Heizdraht, wird fast die ganze Wärme im Heizdraht frei.

> **Widerstand eines Leiters:**
> ~ R = ρ · l / A
> l Länge in m, A Querschnitt in mm², ρ („rho“) spezifischer Widerstand in Ω · mm²/m (Materialkonstante). **Doppelte Länge: doppelter Widerstand. Doppelter Querschnitt: halber Widerstand.**

| Material | ρ in Ω · mm²/m |
| Kupfer | 0,017 |
| Aluminium | 0,027 |
| Eisen | 0,10 |
| Konstantan | 0,50 |
| Wolfram (20 °C) | 0,055 |

**Beispiel Styroporschneider:** Der Heizdraht aus Konstantan hat 0,2 mm² Querschnitt und soll 5 Ω haben. l = R · A / ρ = 5 · 0,2 : 0,5 = **2 m**.

**Glühlampen brennen fast immer genau beim Einschalten durch.** Der Grund: Je heißer ein Metall ist, desto stärker zappeln seine Atomrümpfe, und umso öfter stoßen die Elektronen an. Eine 60-W-Lampe hat kalt nur etwa 60 Ω, heiß etwa 880 Ω. Im ersten Moment fließt also 15-mal so viel Strom wie später. Konstantan heißt so, weil ρ fast nicht von der Temperatur abhängt: gut für Messwiderstände.""")

A('Übung 2: Draht und Messen', ['ph1-el-draht-tab', 'st-messen', 'ph1-el-einschalten-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Stromkreis | geschlossener Kreis; Ladung wird nicht verbraucht, Energie wird umgewandelt |
> | Stromstärke I | I = Q / t, in A; Elektronen wandern von − nach + |
> | Spannung U | „Antrieb“ (Druckunterschied im Wassermodell), in V |
> | Ohmsches Gesetz | R = U / I, in Ω; Kennlinie Gerade durch den Ursprung |
> | nicht-ohmsch | Glühlampe: R steigt mit der Temperatur; Diode |
> | Draht | R = ρ · l / A |
> | Messen | Amperemeter in Reihe, Voltmeter parallel |

**Rückblick:** Fließt im Rückleiter weniger Strom? Formuliere in einem Satz, was im Stromkreis gleich bleibt und was weniger wird.

**Weiter:** Was passiert, wenn mehrere Lampen am selben Kreis hängen, und was kostet ein Abend Raclette? [[Lernpfad: Schaltungen und elektrische Energie]].""")

A('Selbsttest', ['ph1-el-st-ladung', 'ph1-el-st-luecke', 'ph1-el-st-oekostrom-mc'])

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

T('Messstation: Serie oder parallel?', """**Zwei Widerstände, 20 Ω und 30 Ω, an einer 12-V-Autobatterie.** Miss Ströme und Spannungen in beiden Schaltungen.

[[Animation schaltung]]

**So gehst du vor:** Parallel: Lies I₁, I₂ und den Gesamtstrom ab, rechne R = U / I. In Serie: Lies U₁ und U₂ ab. Welcher Widerstand bekommt mehr Spannung? Dann ändere R₂ und beobachte.

[[Klick]]

**Rechnung, parallel:** I₁ = 12 : 20 = **0,6 A**, I₂ = 12 : 30 = **0,4 A**, I = 1 A, R = 12 : 1 = **12 Ω** (kleiner als 20 Ω). Der kleine Widerstand zieht den größeren Strom.

**Rechnung, Serie:** R = 50 Ω, I = 12 : 50 = **0,24 A**, U₁ = 20 · 0,24 = **4,8 V**, U₂ = 30 · 0,24 = **7,2 V**. Der große Widerstand bekommt den größeren Teil der Spannung (Spannungsteiler).

**Tom und die Büroklammer:** Eine Lampe leuchtet an einer Batterie. Tom klemmt eine Büroklammer neben der Lampe von Draht zu Draht, und die Lampe geht aus. Die Klammer liegt **parallel** zur Lampe und hat fast keinen Widerstand. Fast der ganze Strom nimmt diesen bequemen Weg, und zwischen den Enden der Klammer liegt kaum noch Spannung, also auch an der Lampe nicht. Das ist ein **Kurzschluss**: Der Gesamtwiderstand ist winzig, der Strom riesig, Klammer und Batterie werden heiß. Zu Hause schaltet in diesem Moment die Sicherung ab.""")

A('Übung 1: Schaltungen', ['st-reihe', 'ph1-el-parallel-tab', 'ph1-el-serie-tab'])

T('Elektrische Leistung und Energie', """**Das Backrohr hat 2,3 kW, die Handy-Ladestation 0,02 kW.** Was kostet zwei Stunden Kekse backen, und wie groß ist der Widerstand im Backrohr?

[[Klick]]

> **Elektrische Leistung und Arbeit:**
> ~ P = U · I    W = U · I · t = P · t
> Mit U = R · I eingesetzt:
> ~ P = R · I² = U² / R
> Einheit der Energie: Joule, im Haushalt **Kilowattstunde**:
> ~ 1 kWh = 1000 W · 3600 s = 3,6 MJ

**Beispiel Backrohr:** E = 2,3 kW · 2 h = **4,6 kWh**, bei 30 Cent pro kWh rund 1,40 €. Es zieht I = P / U = 2300 : 230 = **10 A**, sein Heizdraht hat R = U / I = 230 : 10 = **23 Ω**. Bezahlt wird immer Energie (kWh), nie Strom: Die Elektronen fließen ja alle zurück.

**Mit dem Wasserkocher in die USA:** Auch er hat 23 Ω und zu Hause 2300 W. In Amerika liefert die Steckdose nur rund 115 V, und der Heizdraht bleibt derselbe. Halbe Spannung heißt halber Strom (5 A), und P = U · I ist nur noch **ein Viertel**: 115 · 5 = 575 W. Der Tee braucht viermal so lange.

**Was heißt 4500 mAh am Handy-Akku?** Das ist eine **Ladung** (Q = I · t): 4500 Milliamperestunden = 4,5 Ah, also 4,5 A für eine Stunde oder 0,5 A für 9 Stunden. Beim Videoschauen (0,5 A) hält der Akku 4,5 : 0,5 = **9 Stunden**, im Ruhezustand (0,03 A) etwa 6 Tage.

> **Sicherung:** Eine Haushaltssicherung schaltet bei 16 A ab, also bei 230 · 16 ≈ 3,7 kW. Wasserkocher (2,3 kW) und Raclette-Grill (1,15 kW) an derselben Leiste sind schon 3,45 kW: knapp. Dünne Verlängerungskabel werden bei 16 A heiß (P = R · I²).""")

A('Übung 2: Leistung und Energie', ['st-kocher', 'ph1-el-raclette-tab', 'ph1-el-kurz-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Serie | ein Weg; I gleich, U teilt sich, R = R₁ + R₂ |
> | parallel | mehrere Wege; U gleich, I teilt sich, 1/R = 1/R₁ + 1/R₂; Haushalt |
> | Leistung | P = U · I = R · I² = U²/R, in W |
> | Energie | W = P · t; 1 kWh = 3,6 MJ |
> | Ladung | Q = I · t; 4500 mAh = 4,5 A für 1 h |
> | Kurzschluss | parallel liegt fast kein Widerstand: riesiger Strom, Sicherung schaltet ab |

**Rückblick:** Lichterkette und Fernseher: Welche Schaltung ist welche, und woran erkennst du es?""")

A('Selbsttest', ['ph1-el-st-akku', 'st-parallel', 'ph1-el-st-stellung2-mc'])

PF('schaltung', 'Schaltungen und elektrische Energie',
   'Lichterkette und Fernseher: Serien- und Parallelschaltung an der Messstation, Kurzschluss mit der Büroklammer, Leistung, Kilowattstunde, Wasserkocher in den USA, Handy-Akku in mAh, Sicherung.',
   'Elektrizität')
PK('schaltung', 'Schaltungen und elektrische Energie', ['st-kwh', 'ph1-pk-el-serie', 'ph1-pk-el-parallel', 'ph1-pk-el-leistung-tab', 'ph1-pk-el-luecke', 'ph1-pk-el-akku', 'ph1-pk-el-stellung2-mc'], 'Elektrizität')

PFADE, PAKETE = B.PFADE, B.PAKETE
