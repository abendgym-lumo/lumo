"""Physik Modul 1, Themengebiet Energie: Lernpfade „Arbeit und Energie“ und „Leistung und Wirkungsgrad“.
Fassung vom 31.12.2026: Animation → Zahlen → Formel, Werte und Rechnungen Zeile für Zeile, Zeichnungen, Übungen mit Diagrammen.
Kontext Sport und Nachhaltigkeit (neuer Lehrplan). Aufgaben: tools/physik_m1.js (ph1-en-*, ph1-le-*). Animationen halfpipe, halfpipereib, trampolinhupf, kistenzug (ph500v.js)."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# ENERGIE 1: Arbeit und Energie (Arbeit, Energieformen, Energiesatz, Reibung, Perpetuum mobile)
# Energie als Bilanzgröße (piko): Umwandlung, Erhaltung, Transport, Entwertung. Fehlvorstellung: Energie wird „verbraucht“.
# =====================================================================================================================
T('Was ist Arbeit?', """**Tom trägt einen schweren Koffer durch den Bahnhof, dann hebt er ihn in den Zug. Wann verrichtet er physikalische Arbeit am Koffer?** Was glaubst du?

[[Klick]]

[[Bild ph-koffer]]

| | Tragen | Heben |
| Kraft zeigt | [[+]] nach oben | [[+]] nach oben |
| Weg zeigt | [[+]] waagrecht | [[+]] nach oben |
| Arbeit? | [[+]] nein | [[+]] **ja** |

[[Klick]]

Tragen ist anstrengend, aber keine Arbeit am Koffer. Arbeit gibt es nur, wenn die Kraft **entlang des Weges** wirkt.

[[Klick]]

> **Arbeit = Kraft mal Weg:**
> ~ W = F · s
> | Zeichen | Bedeutung | Einheit |
> | W | Arbeit | [W] = 1 N · m = 1 J (Joule) |
> | F | Kraft in Wegrichtung | [F] = 1 N |
> | s | Weg | [s] = 1 m |
> **In Worten:** Doppelte Kraft oder doppelter Weg: doppelte Arbeit.

Ein Joule ist wenig: eine Tafel Schokolade (1 N) um 1 m heben.""")

T('Arbeit ist eine Fläche', """**Tom schiebt eine Kiste mit 200 N 5 m weit. Mia spannt eine Feder 0,4 m weit, am Ende braucht sie auch 200 N. Wer verrichtet mehr Arbeit?** Was glaubst du?

[[Animation arbeitflaeche]]

[[Klick]]

**Kiste:** Die Kraft ist immer gleich, das ergibt ein Rechteck.

~ W = F · s [[+]] = 200 · 5 [[+]] = 1000 J

[[Klick]]

**Feder:** Die Kraft wächst von 0 bis 200 N, das ergibt ein halbes Rechteck.

~ W = [[F · s | 2]] [[+]] = [[200 · 0,4 | 2]] [[+]] = 40 J

[[Klick]]

> **Arbeit = Fläche im F-s-Diagramm**

[[Klick]]

**Die wichtigsten Formen der Arbeit:**

| Arbeit | Formel | Beispiel |
| Heben | m · g · h | [[+]] 70 kg um 3 m, g ≈ 10 m/s²: 70 · 10 · 3 = 2100 J |
| Beschleunigen | [[m · v² | 2]] | [[+]] 80 kg auf 5 m/s: [[80 · 25 | 2]] = 1000 J |
| Feder spannen | [[k · x² | 2]] | [[+]] 500 N/m um 0,4 m: [[500 · 0,16 | 2]] = 40 J |
| gegen Reibung schieben | F_R · s | [[+]] 200 N über 5 m: 1000 J |""")

T('In der Halfpipe', """**Tom rollt in 3,2 m Höhe los. Wie hoch kommt er auf der anderen Seite?** Was glaubst du: höher, gleich hoch oder weniger hoch?

[[Animation halfpipe]]

[[Klick]]

Ohne Reibung **genau gleich hoch**. Rechnen wir mit (Tom und Board: 50 kg):

| | oben | halbe Höhe | unten |
| Höhe h | 3,2 m | 1,6 m | 0 m |
| m · g · h | [[+]] 1600 J | [[+]] 800 J | [[+]] 0 J |
| Bewegung | [[+]] 0 J | [[+]] 800 J | [[+]] 1600 J |
| Summe | [[+]] **1600 J** | [[+]] **1600 J** | [[+]] **1600 J** |

[[Klick]]

> **Energie** ist gespeicherte Arbeit, darum dieselbe Einheit: [E] = 1 J
> | Energieform | Formel |
> | Lageenergie (potenzielle Energie) | E_pot = m · g · h |
> | Bewegungsenergie (kinetische Energie) | E_kin = [[m · v² | 2]] |
> | Spannenergie (elastische Energie) | E_el = [[k · x² | 2]] |
> **Ohne Reibung** und Luftwiderstand bleibt die Summe dieser drei gleich.
> **In Worten:** Doppelte Höhe: doppelte Lageenergie. Die Bewegungsenergie wächst mit dem **Quadrat** der Geschwindigkeit, die Spannenergie mit dem Quadrat der Dehnung.""")

T('Wie schnell ist Tom unten?', """**Oben ist alles Lageenergie, unten alles Bewegungsenergie. Daraus können wir die Geschwindigkeit berechnen.**

[[Bild ph-halfpipe-v]]

~ E_kin = E_pot
~ [[m · v² | 2]] = m · g · h | : m
~ [[v² | 2]] = g · h | · 2
~ v² = 2 · g · h
~ v = √(2 · g · h)

[[Klick]]

**Mit h = 3,2 m:**

~ v ≈ √(2 · 10 · 3,2) [[+]] = √64 [[+]] = 8 m/s

[[Klick]]

Die Masse hat sich weggekürzt. Ein schwerer Skater ist unten genauso schnell wie ein leichter, wie beim freien Fall.

[[Klick]]

> **Start aus der Ruhe in der Höhe h, ohne Reibung:**
> ~ v = √(2 · g · h)
> Das gilt für jede Form der Bahn: Halfpipe, Rutsche, freier Fall.
> **In Worten:** **Vierfache** Höhe: doppelte Geschwindigkeit. Die Masse ist egal.""")

T('Innere Energie', """**Mia radelt mit 25 km/h und bremst bis zum Stillstand. Wo ist ihre Bewegungsenergie hin?** Was glaubst du?

[[Klick]]

[[Bild ph-innere]]

Vor allem in den Bremsen: Sie sind wärmer geworden. Die Energie steckt jetzt bei den **Teilchen** im Metall, sie schwingen stärker.

[[Klick]]

> **Innere Energie** = Energie der Teilchen in einem Körper
> | Was gehört dazu? | Wann nimmt sie zu? |
> | ungeordnete Bewegung der Teilchen | Der Körper wird wärmer. |
> | Kräfte zwischen den Teilchen | Eis schmilzt, Blech verbiegt sich bleibend. |

[[Klick]]

**Gehört jede Verformung zur inneren Energie?**

| | elastisch | plastisch |
| Beispiel | Feder, Trampolin | Knautschzone, verbogener Löffel |
| Form danach | [[+]] wie vorher | [[+]] bleibt verbogen |
| Energie | [[+]] Spannenergie: Man bekommt sie zurück. | [[+]] wird innere Energie: Man bekommt sie nicht zurück. |

**Mini-Experiment:** Biege eine Büroklammer zehnmal schnell hin und her und greif sofort auf die Knickstelle. Was spürst du?

[[Klick]]

**Und „Wärme“?** Im Alltag meint man damit oft die innere Energie. In der Physik ist **Wärme** nur die Energie, die von einem heißeren auf einen kälteren Körper übergeht, zum Beispiel von der Bremse in die kühle Luft.

Auch die **chemische Energie** (Essen, Holz, Akku) gehört genau genommen zur inneren Energie. Wir schreiben sie wie üblich extra an.""")

T('Der Energieerhaltungssatz', """**Und woher hatte Mia die Bewegungsenergie?** Was glaubst du?

[[Klick]]

[[Bild ph-sonnenkette]]

Aus dem Frühstück, und das Getreide dafür ist in der Sonne gewachsen. Auch Mia selbst wird beim Radeln warm: Ein Teil wird unterwegs zu innerer Energie.

[[Klick]]

> **Energieerhaltungssatz:**
> Energie wird nur von einer Form in eine andere **umgewandelt**, nie erzeugt und nie vernichtet.
> In einem abgeschlossenen System bleibt die **Summe aller Energien gleich**.

Abgeschlossen heißt: Es kommt keine Energie herein und keine geht hinaus.

[[Klick]]

**Der Energiesatz ist überall.** Was wird da umgewandelt?

| | vorher | nachher |
| Wasserkraftwerk | [[+]] Lageenergie | [[+]] elektrische Energie |
| Wasserkocher | [[+]] elektrische Energie | [[+]] innere Energie |
| Handy | [[+]] chemische Energie (Akku) | [[+]] Licht, Schall, innere Energie |
| Lagerfeuer | [[+]] chemische Energie (Holz) | [[+]] Licht, innere Energie |
| E-Auto bremst | [[+]] Bewegungsenergie | [[+]] chemische Energie, innere Energie |
| Sternschnuppe | [[+]] Bewegungsenergie | [[+]] Licht, innere Energie |

Fast immer entsteht nebenbei auch innere Energie, sogar im Wasserkraftwerk.

[[Klick]]

**Rekuperation:** E-Autos, Hybridautos und viele Züge bremsen mit dem Motor. Er wird dabei zum Generator und liefert Strom zurück. In einem ADAC-Test bekamen E-Autos in der Stadt so rund ein Drittel der Energie zurück.""")

A('Übung 1: Arbeit und Energie', ['ph1-en-fs-tab', 'ph1-en-kette-zuord', 'ph1-en-turm-tab'])

T('Am Trampolin', """**Mia springt am Trampolin. Unten im Tuch steht sie kurz still. Wo ist ihre Energie geblieben?** Was glaubst du?

[[Animation trampolinhupf]]

[[Klick]]

| Wo ist Mia? | Welche Energie ist am größten? |
| ganz oben | [[+]] Lageenergie |
| kurz vor dem Tuch | [[+]] Bewegungsenergie |
| ganz unten im Tuch | [[+]] Spannenergie |
| wieder ganz oben | [[+]] Lageenergie |

[[Klick]]

**Bleibt Mia steif wie ein Brett, wird jeder Sprung ein bisschen niedriger.** Ein Teil der Energie wird in Tuch und Federn zu innerer Energie.

[[Klick]]

**Wie kommt sie höher?** Sie drückt unten die Beine kräftig durch. Ihre Muskeln verrichten Arbeit und stecken neue Energie hinein.""")

T('Box-Jump', """**Tom springt auf eine 1 m hohe Kiste. Muss er dafür 1 m hoch springen?** Was glaubst du?

[[Klick]]

[[Bild ph-boxjump]]

Nein. Für die Hubarbeit zählt der **Körperschwerpunkt** (roter Punkt).

| | Füße | Schwerpunkt |
| vorher | [[+]] 0 m | [[+]] 1 m |
| auf der Kiste | [[+]] 1 m | [[+]] 1,5 m |
| Unterschied | [[+]] 1 m | [[+]] **0,5 m** |

[[Klick]]

~ W = m · g · h
~ W ≈ 70 · 10 · 0,5 = 350 J

Mit 1 m wären es 700 J. Wer die Beine anzieht, spart die Hälfte.""")

T('Doppelt so schnell, vierfache Energie', """**Eine Radfahrerin (mit Rad 80 kg) fährt zuerst 5 m/s, dann 10 m/s, dann 15 m/s. Wie wächst ihre Bewegungsenergie?**

[[Bild ph-vquadrat]]

| v | E_kin |
| 5 m/s | [[+]] [[80 · 25 | 2]] = 1000 J |
| 10 m/s | [[+]] [[80 · 100 | 2]] = 4000 J |
| 15 m/s | [[+]] [[80 · 225 | 2]] = 9000 J |

[[Klick]]

> **Bewegungsenergie wächst mit v²:**
> Doppelte Geschwindigkeit, **vierfache** Energie. Dreifache Geschwindigkeit, **neunfache** Energie.
> Genauso wachsen der **Bremsweg** (bei gleicher Bremskraft) und die **Energie beim Autounfall**.""")

T('Energie beim Autounfall', """**Ein Auto prallt mit 36, 72 oder 108 km/h gegen eine Mauer. Aus welcher Höhe müsste es fallen, um gleich schnell aufzuschlagen?** Schätze zuerst.

[[Bild ph-unfall]]

~ E_pot = E_kin
~ m · g · h = [[m · v² | 2]] | : m
~ g · h = [[v² | 2]] | : g
~ h = [[v² | 2 · g]] ≈ [[v² | 20]]

[[Klick]]

**Ein Kleinwagen mit 1000 kg:**

| v | E_kin | Fallhöhe h | so hoch wie |
| 36 km/h = 10 m/s | [[+]] 50 000 J | [[+]] [[100 | 20]] = 5 m | [[+]] knapp 2. Stock |
| 72 km/h = 20 m/s | [[+]] 200 000 J | [[+]] [[400 | 20]] = 20 m | [[+]] knapp 7. Stock |
| 108 km/h = 30 m/s | [[+]] 450 000 J | [[+]] [[900 | 20]] = 45 m | [[+]] 15. Stock |

[[Klick]]

**Wo ist die Energie nach dem Unfall?** Sie ist innere Energie geworden: Die Knautschzone ist bleibend verformt, das Blech ist wärmer als vorher.

Schon **doppeltes** Tempo heißt **viermal** so viel Energie. Die soll die Knautschzone aufnehmen, nicht die Insassen.""")

T('Wohin verschwindet die Energie?', """**In Wirklichkeit kommt Tom in der Halfpipe jedes Mal weniger hoch. Verschwindet da Energie?** Was glaubst du?

[[Animation halfpipereib]]

[[Klick]]

Nein. Durch Reibung und Luftwiderstand wird sie zu **innerer Energie**: Rollen, Bahn und Luft werden ein wenig wärmer. Die Summe bleibt 1600 J.

[[Klick]]

Diese innere Energie bekommt man praktisch nicht mehr zurück. Im Alltag heißt das „Energie verbrauchen“, physikalisch wird sie **entwertet**.

[[Klick]]

> **Vier Grundideen zur Energie:**
> | Energie wird … | Beispiel |
> | umgewandelt | Lage wird Bewegung |
> | erhalten | die Summe bleibt gleich |
> | transportiert | Stromleitung, Sonnenlicht, Tankwagen |
> | entwertet | am Ende wird fast alles zu innerer Energie |

[[Klick]]

**Perpetuum mobile:** Eine Maschine, die ewig läuft und dabei Arbeit abgibt, müsste Energie aus dem Nichts erzeugen. Das geht nicht. Die Pariser Akademie prüft seit 1775 keine solchen Vorschläge mehr.""")

A('Übung 2: Energie im Sport', ['ph1-en-ski-mc', 'ph1-en-seil-mc'])

T('Wie viele Liegestütze hat ein Krapfen?', """**Ein Faschingskrapfen hat rund 1200 kJ. Wie viele Liegestütze sind das?** Schätze zuerst.

**Ein Liegestütz:** Tom hebt etwa 40 kg um 30 cm.

~ W = m · g · h
~ W ≈ 40 · 10 · 0,3 = 120 J

[[Klick]]

**Alle Liegestütze:**

~ 1200 kJ = 1 200 000 J
~ Anzahl = [[1 200 000 | 120]] = 10 000

[[Klick]]

Muskeln machen aber nur rund ein Viertel der Energie zu Bewegung. Der Rest wird innere Energie: Dir wird heiß, du schwitzt. Also „nur“ **2500 Liegestütze**.

[[Klick]]

**Stellung nehmen:** „Nach jedem Krapfen müsste ich 2500 Liegestütze machen, sonst nehme ich zu.“ Was fehlt in dieser Rechnung?

[[Klick]]

**Mögliche Antwort:** Dein Körper wandelt auch im Sitzen rund 100 J pro Sekunde um (Herz, Atmung, Gehirn, Körpertemperatur). Das ist etwas mehr als der **Grundumsatz**: So heißt der Bedarf in völliger Ruhe, liegend und nüchtern, rund 70 bis 80 J pro Sekunde.

~ t = [[1 200 000 | 100]] = 12 000 s

Das sind gut drei Stunden Dasitzen. Ob man zunimmt, entscheidet die Bilanz über viele Tage.""")

A('Übung 3: Erhaltung und Entwertung', ['ph1-en-ball-tab', 'ph1-en-perpetuum-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Arbeit | W = F · s, Kraft entlang des Weges, Fläche im F-s-Diagramm |
> | Lageenergie | E_pot = m · g · h |
> | Bewegungsenergie | E_kin = [[m · v² | 2]], doppeltes v, vierfache Energie |
> | Spannenergie | E_el = [[k · x² | 2]] |
> | innere Energie | Energie der Teilchen in einem Körper; nimmt beim Erwärmen und beim bleibenden Verformen zu |
> | Wärme | Energie, die vom heißeren auf den kälteren Körper übergeht |
> | Energiesatz | Energie wird nur umgewandelt, die Summe bleibt gleich |
> | ohne Reibung | Lage wird Bewegung: v = √(2 · g · h) |
> | Reibung | macht daraus innere Energie: entwertet, nicht vernichtet |
> | Perpetuum mobile | unmöglich, weil es den Energiesatz verletzt |

**Rückblick:** Hast du bisher „Energie verbrauchen“ gesagt? Was passiert wirklich?

**Weiter:** Wie schnell wird Energie umgewandelt, und wie viel davon kommt an? [[Lernpfad: Leistung und Wirkungsgrad]].""")

A('Selbsttest', ['ph1-en-arbeit-mc', 'ph1-en-st-springteufel-zuord', 'ph1-en-st-stellung-mc'])

PF('energie', 'Arbeit und Energie',
   'Arbeit als Fläche, Energieformen in der Halfpipe, Energieerhaltungssatz im Alltag, innere Energie, Trampolin und Box-Jump, Energie beim Autounfall, Krapfen und Liegestütze, Perpetuum mobile.',
   'Energie')
PK('energie', 'Arbeit und Energie', ['e-kin', 'e-achterbahn', 'e-pendel', 'ph1-en-trampolin-tab', 'ph1-en-riegel-tab', 'ph1-en-st-fontaene', 'e-energie-graph', 'ph1-pk-en-bogen', 'ph1-pk-en-rad', 'ph1-pk-en-luecke', 'ph1-pk-en-klick', 'ph1-pk-en-wurf', 'ph1-pk-en-stellung-mc'], 'Energie')

# =====================================================================================================================
# ENERGIE 2: Leistung und Wirkungsgrad (Leistung, Einheiten, Wirkungsgrad, Energieversorgung und Nachhaltigkeit)
# =====================================================================================================================
T('Wer leistet mehr?', """**Tom und Mia ziehen beim Umzug gleich schwere Kisten in den zweiten Stock. Tom braucht halb so lang. Wer verrichtet mehr Arbeit?** Was glaubst du?

[[Animation kistenzug]]

[[Klick]]

| | Tom | Mia |
| Masse | [[+]] 20 kg | [[+]] 20 kg |
| Höhe | [[+]] 6 m | [[+]] 6 m |
| Arbeit m · g · h (mit g ≈ 10) | [[+]] 1200 J | [[+]] 1200 J |
| Zeit | [[+]] 4 s | [[+]] 8 s |

Beide verrichten **gleich viel** Arbeit. Tom schafft sie aber in der halben Zeit.

[[Klick]]

**Arbeit pro Sekunde:**

~ Tom: [[1200 | 4]] = 300 J/s = 300 W
~ Mia: [[1200 | 8]] = 150 J/s = 150 W

Im Diagramm ist das die **Steigung** der Linie.

[[Klick]]

> **Leistung = Arbeit durch Zeit:**
> ~ P = [[W | t]]
> | Zeichen | Bedeutung | Einheit |
> | P | Leistung | [P] = 1 J/s = 1 W (Watt) |
> | W | Arbeit oder umgewandelte Energie | [W] = 1 J |
> | t | Zeit | [t] = 1 s |
> **In Worten:** Gleiche Arbeit in der halben Zeit: doppelte Leistung.""")

T('Wie viel ist ein Watt?', """**Ordne zuerst selbst: Mensch, Auto, Föhn, Donaukraftwerk, Pferd. Wer leistet am wenigsten?**

[[Klick]]

| | Leistung |
| Mensch beim gemütlichen Radeln | [[+]] 100 W |
| Pferd (1 PS) | [[+]] 735 W |
| Mensch im Sprint, ganz kurz | [[+]] 1000 W |
| Föhn | [[+]] 2000 W = 2 kW |
| Auto | [[+]] 100 000 W = 100 kW |
| Donaukraftwerk Freudenau | [[+]] 170 000 000 W = 170 MW |

[[Klick]]

**Mini-Experiment:** Wie groß ist deine Leistung? Mach zehn Kniebeugen so schnell du kannst, jemand stoppt die Zeit. Bei jeder hebst du dich um rund 0,5 m.

[[Klick]]

**Beispiel mit 70 kg und 15 s:**

~ W ≈ 10 · 70 · 10 · 0,5 = 3500 J
~ P = [[3500 | 15]] ≈ 230 W

Wer von euch schafft mehr?""")

T('Die Kilowattstunde', """**Was braucht mehr Energie: eine halbe Stunde föhnen oder zehn Stunden am Laptop arbeiten?** Was glaubst du?

[[Klick]]

[[Bild ph-kwh]]

| | Föhn | Laptop |
| Leistung | [[+]] 2 kW | [[+]] 0,1 kW |
| Zeit | [[+]] 0,5 h | [[+]] 10 h |
| Energie P · t | [[+]] 1 kWh | [[+]] 1 kWh |

Gleich viel! Die Energie ist die **Fläche** unter der P-t-Linie.

[[Klick]]

> **Energie = Leistung mal Zeit:**
> ~ E = P · t
> | Zeichen | Bedeutung | Einheit |
> | E | Energie | [E] = 1 W · s = 1 J, im Haushalt 1 kWh |
> | P | Leistung | [P] = 1 W oder 1 kW |
> | t | Zeit | [t] = 1 s oder 1 h |
> **1 Kilowattstunde (kWh)** ist die Energie, die ein Gerät mit 1 kW in einer Stunde umwandelt.
> ~ 1 kWh = 1000 W · 3600 s = 3 600 000 J
> **In Worten:** Doppelte Leistung oder doppelte Zeit: doppelte Energie.

Auf der Stromrechnung kostet eine Kilowattstunde rund 30 Cent.""")

A('Übung 1: Leistung', ['ph1-le-wt-tab', 'ph1-le-kniebeugen-tab'])

T('Wirkungsgrad: Was kommt an?', """**Eine Glühlampe mit 60 W und eine LED mit 8 W leuchten gleich hell. Wo bleiben die restlichen 52 W?** Was glaubst du?

[[Bild ph-wirkungsgrad]]

[[Klick]]

Die Lampe wird heiß und gibt sie als **Wärme** an das Zimmer ab. Die Glühlampe ist eigentlich ein Heizgerät, das nebenbei ein wenig leuchtet.

[[Klick]]

| | Glühlampe | LED |
| hinein | [[+]] 60 W | [[+]] 8 W |
| Licht | [[+]] 3 W | [[+]] 3 W |
| Anteil | [[+]] [[3 | 60]] = 5 % | [[+]] [[3 | 8]] ≈ 38 % |

[[Klick]]

> **Wirkungsgrad = Nutzen durch Aufwand:**
> ~ η = [[E_nutz | E_zu]] = [[P_nutz | P_zu]]
> η („eta“) gibt man meist in Prozent an. Wegen des Energiesatzes ist er **nie größer als 100 %**.
> **In Worten:** So viel von der zugeführten Energie kommt an. 80 % Wirkungsgrad: 80 % Nutzen, 20 % gehen ungenutzt weg.""")

T('Rechenbeispiel: der Kran', """**Ein Kran hebt 500 kg in 20 s um 12 m. Sein Motor nimmt 4 kW auf. Wie gut ist er?**

[[Bild ph-kran]]

~ W = m · g · h ≈ 500 · 10 · 12 = 60 000 J
~ P_nutz = [[60 000 | 20]] = 3000 W
~ η = [[P_nutz | P_zu]] = [[3000 | 4000]] = 75 %

Die übrigen 1000 W erwärmen Motor und Getriebe.

[[Klick]]

**Typische Wirkungsgrade:**

| Gerät | Wirkungsgrad |
| Photovoltaik, neues Dachmodul | [[+]] rund 23 % |
| Muskel | [[+]] rund 25 % |
| Benzinmotor im Auto | [[+]] 20 bis 30 % |
| Wasserkraftwerk | [[+]] rund 90 % |
| Elektromotor | [[+]] rund 90 % |

**Photovoltaik wird besser:** Im Labor schaffen Solarmodule aus mehreren Materialien schon 34 % (2026). Silizium allein kommt nie über rund 29 %.""")

A('Übung 2: Wirkungsgrad', ['ph1-le-eta-tab', 'ph1-le-eta-mc'])

T('E-Auto oder Benzinauto?', """**„Ein E-Auto ist sinnlos, solange der Strom aus Gaskraftwerken kommt.“** Stimmt das?

Beide Autos bekommen **gleich viel Energie**, 100 kWh: das eine als Erdgas fürs Kraftwerk, das andere als Benzin in den Tank. Bei wem kommt mehr am Rad an?

[[Bild ph-ekette]]

**E-Auto mit Strom aus Erdgas:**

~ Gaskraftwerk 50 %: 100 · 0,5 = 50 kWh
~ Leitung und Laden 90 %: 50 · 0,9 = 45 kWh
~ Motor 90 %: 45 · 0,9 ≈ 40 kWh

**Benzinauto:**

~ Motor 28 %: 100 · 0,28 = 28 kWh

[[Klick]]

Selbst mit Gasstrom kommt beim E-Auto mehr am Rad an. Ein Auto, das direkt mit Erdgas fährt, hat ebenfalls einen Verbrennungsmotor und schafft kaum mehr als der Benziner.

Förderung und Transport von Gas und Benzin haben wir bei beiden weggelassen.

[[Klick]]

> **Mehrere Stufen hintereinander:** Die Wirkungsgrade werden **multipliziert**.

[[Klick]]

**Und mit dem österreichischen Strom?**

| Stromerzeugung in Österreich 2025 | rund |
| Wasserkraft | [[+]] 50 % |
| Wind und Sonne | [[+]] 25 % |
| Erdgas, Kohle und Öl | [[+]] 17 % |
| Biomasse und Sonstiges | [[+]] 8 % |

2025 führten die Flüsse wenig Wasser. In guten Jahren ist der Anteil der Wasserkraft größer.

**Stellung nehmen:** Wie verändert das die Bilanz? Nenne auch ein Argument, das nicht in der Rechnung steckt (Herstellung, Rohstoffe, Lärm).""")

T('Die Wärmepumpe', """**Eine Wärmepumpe liefert mit 1 kWh Strom 4 kWh Wärme. Verstößt das gegen den Energiesatz?** Was glaubst du?

[[Klick]]

[[Bild ph-waermepumpe]]

| | Energie |
| Strom | [[+]] 1 kWh |
| Wärme aus der kalten Außenluft | [[+]] 3 kWh |
| Wärme im Haus | [[+]] 4 kWh |

Nein. Sie **pumpt** Wärme von draußen herein, so wie ein Kühlschrank Wärme von innen nach außen schafft.

[[Klick]]

**Wirkungsgrad 400 %?** So liest man es oft. Da wird nur der Strom gezählt:

~ [[Wärme im Haus | Strom]] = [[4 kWh | 1 kWh]] = 4

Diese Zahl heißt **Leistungszahl**. Ein Wirkungsgrad ist sie nicht, denn auch die 3 kWh aus der Luft gehen hinein. Zusammen sind es 4 kWh hinein und 4 kWh heraus, nie mehr als 100 %.

[[Klick]]

**Energie sparen, obwohl sie erhalten bleibt?** Es heißt: weniger wertvolle Energie in lauwarme Umgebung verwandeln.

| Was hilft? | Beispiel |
| weniger brauchen | [[+]] Dämmung, kurze Wege, Licht aus |
| besserer Wirkungsgrad | [[+]] LED, Elektromotor, Wärmepumpe |""")

A('Übung 3: Energie im Alltag', ['ph1-le-tag-tab', 'ph1-le-pumpe-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Leistung | P = [[W | t]] in Watt, 1 W = 1 J/s, Steigung im W-t-Diagramm |
> | Energie aus Leistung | E = P · t, Fläche im P-t-Diagramm |
> | Kilowattstunde | 1 kWh = 3 600 000 J |
> | Wirkungsgrad | η = [[E_nutz | E_zu]], nie über 100 %, der Rest erwärmt Gerät und Umgebung |
> | mehrere Stufen | Wirkungsgrade multiplizieren |
> | Wärmepumpe | Leistungszahl 3 bis 4: 1 kWh Strom bringt 3 bis 4 kWh Wärme, weil sie Wärme aus der Umgebung holt |

**Rückblick:** Arbeit und Leistung: Erkläre den Unterschied in einem Satz mit Toms und Mias Kisten.""")

A('Selbsttest', ['ph1-le-st-luecke', 'ph1-le-stellung-mc', 'ph1-le-st-stellung-mc'])

PF('leistung', 'Leistung und Wirkungsgrad',
   'Leistung beim Kistenziehen, Kilowattstunde als Fläche, Wirkungsgrad von der Glühlampe bis zum Kran, E-Auto und Wärmepumpe.',
   'Energie')
PK('leistung', 'Leistung und Wirkungsgrad', ['e-leistung', 'ph1-le-kwh', 'ph1-le-kran-tab', 'ph1-le-lampe', 'ph1-le-haushalt-tab', 'ph1-le-st-auto', 'ph1-pk-le-berg', 'ph1-pk-le-auto', 'ph1-pk-le-lampe', 'ph1-pk-le-eta', 'ph1-pk-le-zuord', 'ph1-pk-le-pv-tab', 'ph1-pk-le-stellung-mc'], 'Energie')

PFADE, PAKETE = B.PFADE, B.PAKETE
