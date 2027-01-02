"""Physik Modul 1, Themengebiet Elektrizität: Lernpfade „Strom, Spannung, Widerstand“ und „Schaltungen und elektrische Energie“.
Fassung vom 31.12.2026: Animation → Zahlen → Formel, Werte und Rechnungen Zeile für Zeile, Zeichnungen, Übungen mit Diagrammen.
Aufgaben ph1-el-*. Animationen stromkreis, elektronengas, kennlinie, lichterkette, stromzaehler (ph500v.js)."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# ELEKTRIZITÄT 1: Strom, Spannung, Widerstand
# =====================================================================================================================
T('Wird der Strom verbraucht?', """**Eine Lampe hängt an einer Batterie, mit zwei Drähten: einer hin, einer zurück. Fließt im Rückleiter weniger Strom?** Was glaubst du?

[[Animation stromkreis]]

[[Klick]]

| | hin | zurück |
| Stromstärke | 0,5 A | [[+]] 0,5 A |
| Elektronen | alle | [[+]] alle |
| Energie | viel | [[+]] wenig |

[[Klick]]

Nein, es fließt genauso viel zurück. Die Lampe verbraucht keinen Strom. Sie gibt **Energie** als Licht und Wärme ab.

[[Klick]]

> **Stromkreis:** Strom ist fließende Ladung. Sie fließt nur, wenn der Kreis **geschlossen** ist, und sie geht nicht verloren.

[[Klick]]

**Mini-Experiment:** Eine Batterie, ein Lämpchen, **ein einziger** Draht. Bring das Lämpchen zum Leuchten.""")

T('Dasselbe mit Wasser', """**Strom sieht man nicht, Wasser schon. Welche Teile gehören zusammen?**

[[Klick]]

[[Bild ph-wassermodell]]

| Wasserkreislauf | Stromkreis |
| Pumpe | [[+]] Batterie |
| Druckunterschied | [[+]] Spannung U in Volt |
| Liter pro Sekunde | [[+]] Stromstärke I in Ampere |
| Engstelle | [[+]] Widerstand R in Ohm |
| Wasserrad | [[+]] Lampe |

[[Klick]]

Mehr Druck: mehr Wasser pro Sekunde. Engeres Rohr: weniger. Genauso ist es beim Strom.""")

T('Was fließt da eigentlich?', """**Wir schauen in einen Kupferdraht hinein.** Vergleiche: ohne Spannung, mit Spannung.

[[Animation elektronengas]]

[[Klick]]

| Teilchen | Was tun sie? |
| Atomrümpfe (+) | [[+]] bleiben an ihrem Platz, zappeln |
| freie Elektronen (−) | [[+]] wandern langsam zum Pluspol |

[[Klick]]

Langsam heißt: weniger als 1 mm pro Sekunde. Die Lampe leuchtet trotzdem sofort, weil **alle** Elektronen im Kreis gleichzeitig losgehen, wie bei einer Fahrradkette.

[[Klick]]

**Zahlenbeispiel:** In 10 s fließt durch die Lampe eine Ladung von 5 Coulomb.

~ Q = 5 C
~ t = 10 s
~ I = [[Q | t]] [[+]] = [[5 C | 10 s]] [[+]] = 0,5 A

[[Klick]]

> **Stromstärke:**
> ~ I = [[Q | t]]
> | Zeichen | Bedeutung | Einheit |
> | I | Stromstärke | [I] = 1 C/s = 1 A (Ampere) |
> | Q | Ladung | [Q] = 1 C (Coulomb) |
> | t | Zeit | [t] = 1 s |
> Bei 1 A fließen in jeder Sekunde rund 6 · 10¹⁸ Elektronen vorbei.
> **In Worten:** Je mehr Ladung in einer Sekunde vorbeifließt, desto größer die Stromstärke.

[[Klick]]

| | Richtung |
| Elektronen | [[+]] von Minus nach Plus |
| technische Stromrichtung | [[+]] von Plus nach Minus (früher so festgelegt) |
| Gleichstrom (Batterie) | [[+]] immer gleich |
| Wechselstrom (Steckdose, 230 V) | [[+]] schwingt hin und her, 50-mal pro Sekunde |""")

T('Spannung aufdrehen', """**Wir drehen die Spannung langsam auf. Doppelte Spannung, doppelter Strom?** Was glaubst du?

[[Animation kennlinie]]

[[Klick]]

| U | I bei 10 Ω | I bei 20 Ω |
| 0 V | [[+]] 0 A | [[+]] 0 A |
| 4 V | [[+]] 0,4 A | [[+]] 0,2 A |
| 8 V | [[+]] 0,8 A | [[+]] 0,4 A |
| 12 V | [[+]] 1,2 A | [[+]] 0,6 A |

[[Klick]]

**Zahlenbeispiel:** Dividiere Spannung durch Stromstärke, einmal bei 4 V und einmal bei 12 V.

~ [[U | I]] = [[4 V | 0,4 A]] [[+]] = 10 Ω
~ [[U | I]] = [[12 V | 1,2 A]] [[+]] = 10 Ω

Es kommt immer dasselbe heraus: der **Widerstand**.

[[Klick]]

> **Ohmsches Gesetz:**
> ~ R = [[U | I]]
> ~ U = R · I
> | Zeichen | Bedeutung | Einheit |
> | R | Widerstand | [R] = 1 V/A = 1 Ω (Ohm) |
> | U | Spannung | [U] = 1 V (Volt) |
> | I | Stromstärke | [I] = 1 A |
> Es gilt für viele Leiter, solange sich die Temperatur nicht ändert.
> **In Worten:** Je größer die Spannung, desto mehr Strom fließt. Je größer der Widerstand, desto weniger.""")

T('Kennlinien', """**Drei Bauteile, drei Linien. Welches hat den größten Widerstand?**

[[Klick]]

[[Bild ph-kennlinien]]

| Bauteil | Kennlinie |
| 10 Ω | [[+]] Gerade, steil |
| 20 Ω | [[+]] Gerade, flach |
| Glühlampe | [[+]] Kurve, die abbiegt |

[[Klick]]

Flacher heißt: weniger Strom bei gleicher Spannung, also **mehr Widerstand**.

[[Klick]]

> | Leiter | Kennlinie | Beispiel |
> | **ohmsch** | Gerade durch den Ursprung | Metalldraht bei gleicher Temperatur |
> | **nicht ohmsch** | gekrümmt | Glühlampe, Diode |

[[Klick]]

**Warum biegt die Kurve der Glühlampe ab?** Ihr Draht wird heiß. Dann zappeln die Atomrümpfe stärker, und die Elektronen stoßen öfter an. In der Animation davor: „Draht glüht“.""")

A('Übung 1: Ohmsches Gesetz', ['ph1-el-kenn-tab', 'st-ohm'])

T('Strom und Spannung messen', """**Wo steckt man die Messgeräte an?**

[[Klick]]

[[Bild ph-messen]]

| | Amperemeter | Voltmeter |
| misst | [[+]] Stromstärke | [[+]] Spannung |
| kommt | [[+]] **in Reihe** | [[+]] **parallel** |
| Warum? | [[+]] Der Strom muss durch das Gerät. | [[+]] Es vergleicht zwei Punkte. |

[[Klick]]

**Vorsicht:** Ein Amperemeter hat fast keinen Widerstand. Parallel zur Lampe angesteckt, ist es ein Kurzschluss.""")

T('Der Widerstand eines Drahts', """**Der Heizdraht im Toaster glüht, das Kabel zur Steckdose bleibt kühl. Durch beide fließt derselbe Strom. Warum?**

[[Klick]]

[[Bild ph-draehte]]

| Draht | Widerstand |
| Draht 1 | R |
| doppelt so lang | [[+]] 2 · R |
| doppelter Querschnitt | [[+]] [[R | 2]] |

[[Klick]]

Langer Draht: mehr Stöße. Dicker Draht: mehr Platz für die Elektronen.

[[Klick]]

> **Widerstand eines Drahts:**
> ~ R = ρ · [[l | A]]
> | Zeichen | Bedeutung | Einheit |
> | R | Widerstand | [R] = 1 Ω |
> | l | Länge | [l] = 1 m |
> | A | Querschnitt | [A] = 1 mm² |
> | ρ („rho“) | spezifischer Widerstand, hängt vom Material ab | [ρ] = 1 Ω · mm²/m |
> **In Worten:** Je länger und je dünner der Draht, desto größer sein Widerstand.

[[Klick]]

| Material | ρ in Ω · mm²/m |
| Kupfer | 0,017 |
| Aluminium | 0,027 |
| Eisen | 0,10 |
| Konstantan | 0,50 |

Der Heizdraht im Toaster ist **dünn** und aus einem schlechten Leiter, das Kabel ist **dick** und aus Kupfer. Darum wird nur der Heizdraht heiß.

[[Klick]]

**Rechenbeispiel:** 2 m Konstantandraht mit 0,2 mm² Querschnitt.

~ l = 2 m
~ A = 0,2 mm²
~ ρ = 0,5 Ω · mm²/m
~ R = ρ · [[l | A]] [[+]] = 0,5 · [[2 | 0,2]] [[+]] = 5 Ω""")

T('Warum brennt die Lampe beim Einschalten durch?', """**Glühlampen brennen fast immer genau beim Einschalten durch. Warum nicht, während sie leuchten?** Was glaubst du?

[[Klick]]

| 60-W-Lampe an 230 V | kalt | heiß |
| Widerstand | 60 Ω | 880 Ω |
| Stromstärke | [[+]] [[230 | 60]] = 3,8 A | [[+]] [[230 | 880]] = 0,26 A |

[[Klick]]

Im ersten Moment ist der Draht noch kalt. Dann fließt rund **15-mal** so viel Strom wie später. Das hält ein alter Draht oft nicht aus.

[[Klick]]

**Konstantan** heißt so, weil sein Widerstand fast nicht von der Temperatur abhängt. Es ist gut für Messwiderstände.""")

A('Übung 2: Drähte', ['ph1-el-draehte-tab', 'ph1-el-einschalten-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Stromkreis | geschlossen; Ladung bleibt gleich, Energie wird umgewandelt |
> | Stromstärke | I = [[Q | t]] in Ampere |
> | Spannung | Antrieb, wie der Druckunterschied beim Wasser, in Volt |
> | Ohmsches Gesetz | R = [[U | I]] in Ohm; Kennlinie ist eine Gerade |
> | nicht ohmsch | Glühlampe: R steigt mit der Temperatur; Diode |
> | Draht | R = ρ · [[l | A]] |
> | Messen | Amperemeter in Reihe, Voltmeter parallel |

**Rückblick:** Fließt im Rückleiter weniger Strom? Sag in einem Satz, was im Stromkreis gleich bleibt und was weniger wird.

**Weiter:** Was passiert, wenn mehrere Lampen am selben Kreis hängen, und was kosten zwei Stunden Kekse backen? [[Lernpfad: Schaltungen und elektrische Energie]].""")

A('Selbsttest', ['ph1-el-st-luecke', 'st-messen', 'ph1-el-st-oekostrom-mc'])

PF('strom', 'Strom, Spannung, Widerstand',
   'Wird Strom verbraucht? Wassermodell, Elektronen im Draht, Ohmsches Gesetz und Kennlinien, Messgeräte, Widerstand eines Drahts.',
   'Elektrizität')
PK('strom', 'Strom, Spannung, Widerstand', ['ph1-el-wasser-zuord', 'st-kennlinie', 'st-kennlinie-r', 'ph1-pk-el-ohm', 'ph1-el-st-ladung', 'ph1-pk-el-ladung-tab', 'ph1-pk-el-draht', 'ph1-el-draht-tab', 'ph1-pk-el-zuord', 'ph1-pk-el-klick', 'ph1-pk-el-stellung-mc'], 'Elektrizität')

# =====================================================================================================================
# ELEKTRIZITÄT 2: Schaltungen und elektrische Energie
# =====================================================================================================================
T('Eine Lampe kaputt, alle dunkel?', """**Bei alten Lichterketten geht die ganze Kette aus, wenn ein Lämpchen kaputt ist. Zu Hause bleibt der Fernseher an, wenn die Lampe daneben durchbrennt. Was ist der Unterschied?**

[[Animation lichterkette]]

[[Klick]]

| | Lichterkette | zu Hause |
| Name | [[+]] Serienschaltung | [[+]] Parallelschaltung |
| Wege | [[+]] ein einziger | [[+]] jede Lampe hat einen |
| Eine kaputt | [[+]] alle aus | [[+]] die anderen leuchten |

[[Klick]]

**Mini-Experiment:** Zwei Lämpchen und eine Batterie, einmal hintereinander, einmal nebeneinander. Wo leuchten sie heller?""")

T('Serienschaltung', """**20 Ω und 30 Ω hintereinander an 12 V. Welcher Widerstand bekommt mehr Spannung?** Was glaubst du?

[[Klick]]

[[Bild ph-reihe]]

Der Strom muss durch **beide** Widerstände.

~ R = 20 Ω + 30 Ω [[+]] = 50 Ω
~ I = [[U | R]] [[+]] = [[12 V | 50 Ω]] [[+]] = 0,24 A
~ U₁ = R₁ · I [[+]] = 20 · 0,24 [[+]] = 4,8 V
~ U₂ = R₂ · I [[+]] = 30 · 0,24 [[+]] = 7,2 V

[[Klick]]

Probe: 4,8 V + 7,2 V = 12 V. Der **größere** Widerstand bekommt mehr Spannung.

[[Klick]]

> **Serienschaltung:** ein Weg.
> | Größe | Regel |
> | Stromstärke | überall gleich |
> | Spannung | teilt sich auf: U = U₁ + U₂ |
> | Widerstand | R = R₁ + R₂ |
> **In Worten:** Jeder weitere Widerstand macht den Gesamtwiderstand größer.""")

T('Parallelschaltung', """**Dieselben Widerstände nebeneinander. Wird der Gesamtwiderstand größer oder kleiner?** Was glaubst du?

[[Klick]]

[[Bild ph-paral]]

An **beiden** liegen die vollen 12 V.

~ I₁ = [[12 V | 20 Ω]] [[+]] = 0,6 A
~ I₂ = [[12 V | 30 Ω]] [[+]] = 0,4 A
~ I = 0,6 A + 0,4 A [[+]] = 1 A
~ R = [[U | I]] [[+]] = [[12 V | 1 A]] [[+]] = 12 Ω

[[Klick]]

12 Ω ist **kleiner** als jeder einzelne. Das ist wie im Supermarkt: Mit einer zweiten Kassa kommen mehr Leute durch.

[[Klick]]

> **Parallelschaltung:** mehrere Wege.
> | Größe | Regel |
> | Spannung | überall gleich |
> | Stromstärke | teilt sich auf: I = I₁ + I₂ |
> | Widerstand | [[1 | R]] = [[1 | R₁]] + [[1 | R₂]] |
> **In Worten:** Jeder weitere Weg macht den Gesamtwiderstand kleiner.""")

A('Übung 1: Schaltungen', ['st-reihe', 'ph1-el-parallel-tab'])

T('Tom und die Büroklammer', """**Eine Lampe leuchtet an einer Batterie. Tom klemmt eine Büroklammer von Draht zu Draht, und die Lampe geht aus. Warum?**

[[Klick]]

[[Bild ph-kurz]]

| | Lampe | Büroklammer |
| Widerstand | groß | [[+]] fast null |
| Strom | [[+]] fast keiner | [[+]] riesig |

[[Klick]]

Die Klammer liegt **parallel** zur Lampe. Fast der ganze Strom nimmt den bequemen Weg.

[[Klick]]

> **Kurzschluss:** ein Weg fast ohne Widerstand. Der Strom wird riesig, Drähte und Batterie werden heiß.

Zu Hause schaltet in diesem Moment die **Sicherung** ab.""")

T('Was kosten zwei Stunden Kekse backen?', """**Das Backrohr hat 2,3 kW, das Handy-Ladegerät 0,02 kW. Was kosten zwei Stunden?** Schätze zuerst.

[[Animation stromzaehler]]

[[Klick]]

**Zahlenbeispiel:** das Backrohr.

~ P = 2,3 kW
~ t = 2 h
~ E = P · t [[+]] = 2,3 kW · 2 h [[+]] = 4,6 kWh

Bei 30 Cent pro kWh:

~ Kosten = 4,6 · 30 Cent [[+]] = 138 Cent [[+]] = 1,38 €

[[Klick]]

> **Elektrische Energie:**
> ~ E = P · t
> Im Diagramm ist sie die Fläche. Im Haushalt misst man sie in **Kilowattstunden**:
> ~ 1 kWh = 1000 W · 3600 s = 3 600 000 J
> **In Worten:** Je größer die Leistung und je länger das Gerät läuft, desto mehr Energie.

[[Klick]]

Bezahlt wird also Energie, nicht Strom. Die Elektronen fließen ja alle zurück.""")

T('Spannung mal Strom', """**Wie viel Strom zieht das Backrohr?**

[[Klick]]

Jedes Coulomb, das durch 230 V getrieben wird, liefert 230 J. Das führt zur Leistung:

> **Elektrische Leistung:**
> ~ P = U · I
> | Zeichen | Bedeutung | Einheit |
> | P | Leistung | [P] = 1 V · A = 1 W (Watt) |
> | U | Spannung | [U] = 1 V |
> | I | Stromstärke | [I] = 1 A |
> **In Worten:** Je größer Spannung und Stromstärke, desto größer die Leistung.

[[Klick]]

~ P = 2300 W
~ U = 230 V
~ I = [[P | U]] [[+]] = [[2300 | 230]] [[+]] = 10 A
~ R = [[U | I]] [[+]] = [[230 | 10]] [[+]] = 23 Ω

[[Klick]]

**Mit dem Widerstand** geht es auch:

~ P = ⟦U⟧ · I [[+]] = ⟦R · I⟧ · I [[+]] = R · I²

Doppelter Strom heißt also **vierfache** Leistung, der Draht heizt viermal so stark.""")

T('Mit dem Wasserkocher in die USA', """**Dein Wasserkocher hat zu Hause 2300 W. In den USA liefert die Steckdose nur halb so viel Spannung. Kocht das Wasser dann halb so schnell?** Was glaubst du?

[[Klick]]

| | Österreich | USA |
| Spannung | 230 V | 115 V |
| Heizdraht | 23 Ω | [[+]] 23 Ω |
| Stromstärke | 10 A | [[+]] [[115 | 23]] = 5 A |
| Leistung | 2300 W | [[+]] 115 · 5 = 575 W |

[[Klick]]

Halbe Spannung, halber Strom: Das ist nur **ein Viertel** der Leistung. Der Tee braucht viermal so lang.""")

T('Akku und Sicherung', """**Auf deinem Akku steht 4500 mAh. Wie lange kannst du damit Videos schauen?**

[[Klick]]

mAh heißt Milliampere mal Stunden. Das ist eine **Ladung**: Q = I · t. Beim Videoschauen fließen 0,5 A.

~ Q = 4500 mAh = 4,5 Ah
~ I = 0,5 A
~ t = [[Q | I]] [[+]] = [[4,5 | 0,5]] [[+]] = 9 Stunden

[[Klick]]

**Wann fällt die Sicherung?** Eine Haushaltssicherung schaltet bei 16 A ab.

~ P = U · I [[+]] = 230 · 16 [[+]] ≈ 3700 W

[[Klick]]

| Geräte an einer Leiste | zusammen | Sicherung |
| Wasserkocher (2300 W) | 2300 W | [[+]] hält |
| + Raclette-Grill (1150 W) | [[+]] 3450 W | [[+]] hält gerade noch |
| + Föhn (2000 W) | [[+]] 5450 W | [[+]] fällt |

Dünne Verlängerungskabel werden schon vorher heiß, denn P = R · I².""")

A('Übung 2: Leistung und Energie', ['ph1-el-abend-tab', 'ph1-el-kurz-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Serie | ein Weg; I gleich, U teilt sich; R = R₁ + R₂ |
> | parallel | mehrere Wege; U gleich, I teilt sich; [[1 | R]] = [[1 | R₁]] + [[1 | R₂]] |
> | Kurzschluss | Weg fast ohne Widerstand, riesiger Strom |
> | Leistung | P = U · I = R · I² |
> | Energie | E = P · t; 1 kWh = 3,6 Millionen J |
> | Ladung | Q = I · t; 4500 mAh heißt 4,5 A für 1 Stunde |
> | Sicherung | 16 A bei 230 V, also rund 3700 W |

**Rückblick:** Lichterkette und Fernseher: Welche Schaltung ist welche, und woran erkennst du es?""")

A('Selbsttest', ['ph1-pk-el-luecke', 'st-parallel', 'ph1-el-st-stellung2-mc'])

PF('schaltung', 'Schaltungen und elektrische Energie',
   'Lichterkette und Fernseher: Serien- und Parallelschaltung, Kurzschluss mit der Büroklammer, Kilowattstunden, Leistung, Wasserkocher in den USA, Akku und Sicherung.',
   'Elektrizität')
PK('schaltung', 'Schaltungen und elektrische Energie', ['ph1-el-serie-tab', 'ph1-pk-el-serie', 'ph1-pk-el-parallel', 'st-kocher', 'st-kwh', 'ph1-el-raclette-tab', 'ph1-pk-el-leistung-tab', 'ph1-el-st-akku', 'ph1-pk-el-akku', 'ph1-pk-el-stellung2-mc'], 'Elektrizität')

PFADE, PAKETE = B.PFADE, B.PAKETE
