"""Physik Modul 1, Themengebiet Energie: Lernpfade „Arbeit und Energie“ und „Leistung und Wirkungsgrad“ (30.12.2026).
Themenpool 3 (Arbeit, Leistung, Energie; Maturafragen 3A Stabhochsprung, Fosbury, Stufenlauftest; 3B Schokolade, Auto 72/144 km/h, Ätna).
Kontext Sport und Nachhaltigkeit (neuer Lehrplan). Aufgaben: tools/physik_m1.js (ph1-en-*, ph1-le-*). Animationen energiebahn, stufenlauf."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# ENERGIE 1: Arbeit und Energie (Arbeit, Energieformen, Energiesatz, Reibung, Perpetuum mobile)
# Energie als Bilanzgröße (piko): Umwandlung, Erhaltung, Transport, Entwertung. Fehlvorstellung: Energie wird „verbraucht“.
# =====================================================================================================================
T('Was ist Arbeit?', """**Du trägst einen schweren Koffer 10 Minuten lang durch den Bahnhof, auf ebenem Boden.** Verrichtest du dabei physikalische Arbeit am Koffer? Was glaubst du?

[[Klick]]

Anstrengend ist es, aber im physikalischen Sinn verrichtest du am Koffer **keine Arbeit**: Deine Haltekraft zeigt nach oben, der Weg geht waagrecht. Arbeit gibt es nur, wenn eine Kraft **entlang eines Weges** wirkt. Hebst du den Koffer in den Zug, verrichtest du Hubarbeit; beschleunigst du ihn, Beschleunigungsarbeit.

> **Arbeit:**
> ~ W = F · s
> Kraft (in Wegrichtung) mal Weg, Einheit **Joule**: 1 J = 1 N · 1 m. Ein Joule ist wenig: eine Tafel Schokolade (1 N) um 1 m heben.

| Arbeit | Formel | Beispiel |
| Hubarbeit | m · g · h | 70 kg um 3 m: 2100 J |
| Beschleunigung | m · v² / 2 | 1000 kg auf 20 m/s: 200 kJ |
| Feder spannen | k · x² / 2 | k = 500 N/m, 0,4 m: 40 J |
| Reibung | F_R · s | 200 N über 5 m: 1000 J Wärme |

Warum steht bei der Feder ein ½? Die Kraft wächst von 0 bis k · x an, im Mittel wirkt nur die halbe Endkraft. Bei der Beschleunigung genauso: Die Formel ist die Fläche unter der Kraft-Weg-Linie.""")

T('Messstation: Energie auf der Bahn', """**Eine Kugel rollt eine Bahn hinunter und auf der anderen Seite wieder hinauf. Wie hoch kommt sie?** Was glaubst du: höher, gleich hoch oder weniger hoch als der Start?

[[Animation energiebahn]]

**So gehst du vor:** Starthöhe 5 m, ohne Reibung. Lies am tiefsten Punkt die Geschwindigkeit ab und schau auf die Energiebalken. Dann Starthöhe 2 m und 8 m. Zum Schluss Reibung einschalten.

| Starthöhe | 2 m | 5 m | 8 m |
| Geschwindigkeit unten | 6,3 m/s | 10 m/s | 12,6 m/s |

[[Klick]]

Ohne Reibung kommt die Kugel **genau gleich hoch**, egal wie die Bahn geformt ist. Die Summe der beiden Balken bleibt immer gleich: Was an Höhe verloren geht, kommt als Geschwindigkeit dazu.

> **Energie** ist gespeicherte Arbeit, die Fähigkeit, Arbeit zu verrichten. Einheit Joule.
> | Energieform | Formel |
> | Lageenergie (potenzielle) | E_pot = m · g · h |
> | Bewegungsenergie (kinetische) | E_kin = m · v² / 2 |
> | Spannenergie (elastische) | E_el = k · x² / 2 |

> **Energieerhaltungssatz:** In einem abgeschlossenen System bleibt die Gesamtenergie gleich. Energie wird nur **umgewandelt**, nie erzeugt oder vernichtet.
> ~ E_pot + E_kin = konstant

**Rechnen mit dem Energiesatz:** Starthöhe 5 m: m · g · h = m · v² / 2, die Masse kürzt sich weg: v = √(2 · g · h) = √(2 · 10 · 5) = 10 m/s. Darum ist die schwere Kugel unten genau so schnell wie die leichte, wie beim freien Fall.""")

A('Übung 1: Arbeit und Energie', ['ph1-en-arbeit-mc', 'e-kin', 'e-achterbahn'])

T('Energie im Sport: Stabhochsprung und Fosbury-Flop', """**Maturafrage:** Ein Stabhochspringer läuft mit 9,5 m/s an. Wie hoch kann er springen, wenn der Stab die ganze Bewegungsenergie in Höhe umwandelt?

[[Bild ph-stabhoch]]

[[Klick]]

Energiekette: chemische Energie (Muskeln) → **kinetische** Energie beim Anlauf → **elastische** Energie im gebogenen Stab → **potenzielle** Energie über der Latte → kinetische beim Fallen → Verformung der Matte (Wärme).

~ m · v² / 2 = m · g · h
~ h = v² / (2 · g) = 9,5² / 20 ≈ 4,5 m

**Warum liegt der Weltrekord dann bei 6,30 m?** Erstens: Die 4,5 m sind der **Höhengewinn des Körperschwerpunkts**, und der liegt beim Absprung schon rund 1 m über dem Boden. Zweitens verrichtet der Springer am Stab zusätzlich **Muskelarbeit** (Hochdrücken). Drittens windet er sich so über die Latte, dass sein Schwerpunkt nur knapp über ihr liegt.

**Fosbury-Flop:** Beim Hochsprung muss der **Körperschwerpunkt** gehoben werden, nicht der Körper. Beim Flop ist der Körper über der Latte so gebogen, dass der Schwerpunkt **unter** der Latte durchgeht. Für dieselbe Lattenhöhe braucht man weniger Hubarbeit als beim alten Straddle. Der Trainer, der Fosbury zum Zirkus schicken wollte, hatte den Schwerpunkt nicht bedacht.

**Doppelt so schnell, vierfache Energie:** Ein Auto (1500 kg) braucht für 72 km/h (20 m/s) E = 1500 · 400 / 2 = 300 000 J = 300 kJ. Für 144 km/h (40 m/s) das **Vierfache**, 1200 kJ, weil v im Quadrat steht. Darum ist auch der Bremsweg bei doppeltem Tempo viermal so lang.""")

A('Übung 2: Energie im Sport', ['ph1-en-stab-tab', 'e-doppelt', 'ph1-en-fosbury-mc'])

T('Wohin verschwindet die Energie?', """**Eine Schaukel kommt irgendwann zur Ruhe, ein Ball springt immer niedriger.** Verschwindet da Energie? Was glaubst du?

[[Klick]]

Nein. Durch **Reibung** und Luftwiderstand wird mechanische Energie in **innere Energie** umgewandelt: Luft, Seil und Ball werden ein wenig wärmer. Die Gesamtenergie bleibt erhalten, aber diese Wärme lässt sich praktisch nicht mehr zurückholen. Man sagt „Energieverlust“ oder „Energieverbrauch“, gemeint ist immer: **Umwandlung in eine nicht mehr nutzbare Form** (Entwertung).

> **Vier Grundideen zur Energie:** Energie wird **umgewandelt** (Formen), **bleibt erhalten** (Summe), wird **transportiert** (Leitung, Strahlung, Transport von Brennstoff) und wird **entwertet** (am Ende immer Wärme bei Umgebungstemperatur).

**Perpetuum mobile:** Eine Maschine, die ohne Energiezufuhr ewig läuft und dabei Arbeit abgibt, würde Energie aus dem Nichts erzeugen. Das widerspricht dem Energiesatz. Seit 1775 prüft die Pariser Akademie keine solchen Vorschläge mehr. Auch ohne Arbeitsabgabe bleibt keine Maschine ewig in Bewegung, weil Reibung immer einen Teil in Wärme umwandelt.

**Maturafrage Schokolade:** Eine Rippe Schokolade (20 g) hat 440 kJ Nährwert. Wie hoch könnte ein Wanderer (100 kg) damit steigen? W = m · g · h, also h = 440 000 : 1000 = **440 m**.

**Stellung nehmen:** „Um eine Rippe Schokolade abzubauen, muss man also eine extreme Bergtour machen.“ Stimmt das? Bedenke: Der Muskel hat einen Wirkungsgrad von nur 20 bis 25 %, der Rest wird direkt zu Körperwärme. Außerdem verbraucht der Körper rund 100 W auch in Ruhe (Grundumsatz: Herz, Atmung, Gehirn, Wärme), das sind 8,6 MJ am Tag. Formuliere eine Antwort mit zwei Argumenten.""")

A('Übung 3: Erhaltung und Entwertung', ['e-pendel', 'ph1-en-schoko-tab', 'ph1-en-perpetuum-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Arbeit | W = F · s, Kraft entlang des Weges, in Joule; Halten und waagrecht Tragen ist keine Arbeit |
> | Energieformen | E_pot = m · g · h, E_kin = m · v² / 2, E_el = k · x² / 2 |
> | Energiesatz | Summe bleibt gleich, nur Umwandlung; m kürzt sich: v = √(2 · g · h) |
> | v im Quadrat | doppelte Geschwindigkeit, vierfache Energie und vierfacher Bremsweg |
> | Reibung | mechanische Energie wird zu innerer Energie (Wärme), entwertet, nicht vernichtet |
> | Perpetuum mobile | unmöglich, weil es den Energiesatz verletzt |

**Rückblick:** Am Anfang stand der Koffer. Würdest du jetzt sagen, dass Tragen Arbeit ist? Und: Hast du bisher „Energie verbrauchen“ gesagt? Was passiert physikalisch wirklich?

**Weiter:** Wie schnell wird Energie umgewandelt, und wie viel davon kommt an? Lernpfad [[Lernpfad: Leistung und Wirkungsgrad]].""")

A('Selbsttest', ['ph1-en-st-aetna', 'ph1-en-st-trampolin-zuord', 'ph1-en-st-stellung-mc'])

PF('energie', 'Arbeit und Energie',
   'Arbeit, Energieformen und Energiesatz an der Kugelbahn, Stabhochsprung und Fosbury-Flop, Schokolade und Bergtour, Perpetuum mobile.',
   'Energie')
PK('energie', 'Arbeit und Energie', ['e-energie-graph', 'ph1-pk-en-bogen', 'ph1-pk-en-rad', 'ph1-pk-en-luecke', 'ph1-pk-en-klick', 'ph1-pk-en-wurf', 'ph1-pk-en-stellung-mc'], 'Energie')

# =====================================================================================================================
# ENERGIE 2: Leistung und Wirkungsgrad (Leistung, Einheiten, Wirkungsgrad, Energieversorgung und Nachhaltigkeit)
# =====================================================================================================================
T('Wer leistet mehr?', """**Tom und Mia tragen je eine Getränkekiste in den dritten Stock. Tom braucht 30 s, Mia 60 s.** Wer verrichtet mehr Arbeit? Wer leistet mehr? Was glaubst du?

[[Klick]]

Beide verrichten **dieselbe Hubarbeit** (gleiche Kiste, gleiche Höhe). Aber Tom schafft sie in der halben Zeit: Er hat die **doppelte Leistung**.

> **Leistung:**
> ~ P = W / t
> Arbeit (oder umgewandelte Energie) pro Zeit, Einheit **Watt**: 1 W = 1 J/s. Umgekehrt ist Energie = Leistung mal Zeit: W = P · t. Alte Einheit: 1 PS = 735 W.

| | Leistung |
| Mensch auf Dauer | rund 100 W |
| Mensch im Sprint, kurz | rund 1000 W |
| Pferd (1 PS) | 735 W |
| Haarföhn | 2000 W |
| Auto | 100 000 W = 100 kW |
| Donaukraftwerk Freudenau | 170 MW |
| Kernkraftwerk | 1000 MW = 1 GW |

> **Mini-Experiment, Stufenlauftest (Maturafrage):** Stiegenhaus, Stoppuhr, Maßband. Zähle die Stufen und miss eine Stufenhöhe. Sprinte mit Anlauf hinauf, jemand stoppt die Zeit. P = m · g · h / t. Wer schafft 1 kW?""")

T('Messstation: der Stufenlauftest', """**Miss Toms Kurzzeitleistung.** Du bedienst die Stoppuhr selbst: Start, wenn er die erste Stufe berührt, Stopp auf der obersten.

[[Animation stufenlauf]]

**So gehst du vor:** Drei Läufe stoppen und die Zeiten vergleichen. Dann rechnen: h = 12 Stufen · 0,15 m = 1,8 m. W = m · g · h = 65 · 10 · 1,8 = 1170 J. P = W / t.

[[Klick]]

Mit t = 1,2 s: P = 1170 : 1,2 ≈ **1000 W**. Ein trainierter Mensch schafft kurz etwa 1 kW, ein Pferd dauerhaft 735 W.

**Messunsicherheit:** Deine Reaktionszeit beim Starten und Stoppen liegt bei je 0,2 s, zum Teil hebt sich das auf. Bei 1,2 s Laufzeit kann die Leistung trotzdem um 10 bis 20 % danebenliegen. Besser: mehrmals messen und mitteln, oder Lichtschranken. Die Masse und die Stufenhöhe sind dagegen genau bekannt.

**Energie aus Leistung mal Zeit:** Die praktische Einheit im Haushalt ist die **Kilowattstunde**: 1 kWh = 1000 W · 3600 s = 3 600 000 J = 3,6 MJ. Ein Föhn (2 kW) läuft 15 Minuten: 2 kW · 0,25 h = 0,5 kWh, kostet rund 15 Cent.""")

A('Übung 1: Leistung', ['e-leistung', 'ph1-le-stufen-tab', 'ph1-le-kwh'])

T('Wirkungsgrad: Was kommt an?', """**Eine Glühlampe mit 60 W und eine LED mit 8 W leuchten gleich hell.** Wo bleiben die restlichen 52 W? Was glaubst du?

[[Bild ph-wirkungsgrad]]

[[Klick]]

Keine Maschine wandelt die zugeführte Energie vollständig in die gewünschte Form um. Der Rest wird fast immer zu **Wärme**. Die Glühlampe ist eigentlich ein Heizgerät, das nebenbei ein wenig leuchtet.

> **Wirkungsgrad:**
> ~ η = E_nutz / E_zu = P_nutz / P_zu
> η („eta“) ist eine Zahl zwischen 0 und 1, oft in Prozent. Wegen des Energiesatzes gilt immer η < 100 %.

| Gerät | Wirkungsgrad |
| Glühlampe (Licht) | 5 % |
| LED-Lampe (Licht) | 30 bis 40 % |
| Muskel | 20 bis 25 % |
| Benzinmotor | 25 bis 35 % |
| Elektromotor | 90 bis 95 % |
| Wasserkraftwerk | rund 90 % |
| Photovoltaikmodul | rund 20 % |

**Beispiel Kranmotor:** Er hebt 500 kg in 20 s um 12 m und nimmt dabei 4 kW auf. Nutzleistung: P = m · g · h / t = 500 · 10 · 12 : 20 = 3000 W. Wirkungsgrad: η = 3000 : 4000 = **75 %**. Die fehlenden 1000 W erwärmen Motor und Getriebe.

**Hintereinander geschaltet** multiplizieren sich die Wirkungsgrade: Kraftwerk 40 % · Leitung 95 % · Elektromotor 90 % ≈ 34 %.""")

A('Übung 2: Wirkungsgrad', ['ph1-le-kran-tab', 'ph1-le-eta-mc', 'ph1-le-lampe'])

T('Energieversorgung und Nachhaltigkeit', """Ein österreichischer Haushalt braucht rund **3500 kWh Strom im Jahr**, dazu meist das Drei- bis Vierfache an Energie für Heizung und Warmwasser und noch einmal so viel für das Auto.

| Stromerzeugung in Österreich (etwa) | Anteil |
| Wasserkraft | 60 % |
| Wind und Photovoltaik | 20 % |
| Erdgas und andere Wärmekraftwerke | 15 % |
| Biomasse und Sonstiges | 5 % |

Was heißt „Energie sparen“, wenn Energie doch erhalten bleibt? Es heißt: **weniger Energie entwerten**, also hochwertige Energie (Strom, Treibstoff) nicht unnötig in Wärme bei Zimmertemperatur verwandeln. Zwei Hebel: weniger verbrauchen (Dämmung, kurze Wege) und bessere Wirkungsgrade (LED, Elektromotor, Wärmepumpe).

| Antrieb | Energie vom Tank oder Akku bis zum Rad |
| Benzinauto | 25 bis 30 % |
| Elektroauto | 75 bis 85 % |

**Die Wärmepumpe:** Ein Heizstrahler macht aus 1 kWh Strom 1 kWh Wärme (η = 100 %). Eine Wärmepumpe liefert aus 1 kWh Strom 3 bis 4 kWh Wärme. Verstößt das gegen den Energiesatz? Nein: Sie **pumpt** zusätzlich 2 bis 3 kWh Wärme aus der kalten Außenluft ins Haus, so wie ein Kühlschrank Wärme von innen nach außen schafft. Man spricht nicht von Wirkungsgrad, sondern von der Leistungszahl.

**Stellung nehmen:** „Ein E-Auto ist sinnlos, solange der Strom aus Gaskraftwerken kommt.“ Rechne mit den Tabellen: Gaskraftwerk 50 %, Leitung und Laden 90 %, E-Motor 90 % gegenüber Benzinmotor 28 %. Was ergibt sich, und was ändert sich mit dem österreichischen Strommix? Nenne auch ein Argument, das nicht in der Rechnung steckt (Herstellung, Rohstoffe, Lärm).""")

A('Übung 3: Energie im Alltag', ['ph1-le-haushalt-tab', 'ph1-le-pumpe-mc', 'ph1-le-stellung-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Leistung | P = W / t in Watt; 1 W = 1 J/s; 1 PS = 735 W; Mensch dauerhaft 100 W, kurz 1 kW |
> | Energie aus Leistung | W = P · t; 1 kWh = 3,6 MJ; Stromrechnung zählt kWh |
> | Wirkungsgrad | η = E_nutz / E_zu < 100 %; Rest wird Wärme; hintereinander multiplizieren |
> | Typische Werte | Glühlampe 5 %, Muskel 20 %, Benzinmotor 30 %, Elektromotor 90 %, Wasserkraft 90 % |
> | Wärmepumpe | 1 kWh Strom bringt 3 bis 4 kWh Wärme, weil Umgebungswärme mitgenutzt wird |
> | Energie sparen | heißt weniger hochwertige Energie entwerten |

**Rückblick:** Getränkekiste: Hättest du am Anfang Arbeit und Leistung auseinandergehalten? Erkläre den Unterschied in einem Satz mit dem Stufenlauftest.""")

A('Selbsttest', ['ph1-le-st-auto', 'ph1-le-st-luecke', 'ph1-le-st-stellung-mc'])

PF('leistung', 'Leistung und Wirkungsgrad',
   'Leistung am Stufenlauftest mit eigener Stoppuhr, Kilowattstunde, Wirkungsgrad von Lampe bis Kraftwerk, Wärmepumpe, Energieversorgung und Nachhaltigkeit.',
   'Energie')
PK('leistung', 'Leistung und Wirkungsgrad', ['ph1-pk-le-berg', 'ph1-pk-le-auto', 'ph1-pk-le-lampe', 'ph1-pk-le-eta', 'ph1-pk-le-zuord', 'ph1-pk-le-pv-tab', 'ph1-pk-le-stellung-mc'], 'Energie')

PFADE, PAKETE = B.PFADE, B.PAKETE
