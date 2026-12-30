"""Physik Modul 1, Themengebiet Energie: Lernpfade „Arbeit und Energie“ und „Leistung und Wirkungsgrad“ (30.12.2026).
Arbeit, Leistung, Energie.
Kontext Sport und Nachhaltigkeit (neuer Lehrplan). Aufgaben: tools/physik_m1.js (ph1-en-*, ph1-le-*). Animationen energiebahn, kiste."""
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
> Kraft (in Wegrichtung) mal Weg, Einheit **Joule**:
> ~ 1 J = 1 N · 1 m
> Ein Joule ist wenig: eine Tafel Schokolade (1 N) um 1 m heben.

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

T('Energie im Sport: Trampolin und Box-Jump', """**Trampolin:** Mia ist am höchsten Punkt 1,8 m über dem Tuch. Wie schnell trifft sie auf? Und wieso kommt sie beim nächsten Mal wieder so hoch hinauf?

[[Bild ph-trampolin]]

[[Klick]]

Beim Fallen wird **potenzielle** Energie zu **kinetischer**. Das Tuch und die Federn bremsen Mia und speichern alles als **elastische** Energie, dann geht es rückwärts wieder hinauf.

~ m · g · h = m · v² / 2
~ v = √(2 · g · h) = √(2 · 10 · 1,8) = 6 m/s

**Bleibt Mia steif wie ein Brett, wird jeder Sprung ein bisschen niedriger**, weil Tuch und Federn einen Teil der Energie in Wärme umwandeln. Drückt sie im tiefsten Punkt die Beine kräftig durch, verrichtet sie **Muskelarbeit**: Chemische Energie kommt dazu, und sie springt höher als vorher.

**Box-Jump:** Im Fitnessstudio springt Tom auf eine 1 m hohe Kiste. Muss er dafür 1 m hoch springen? Was glaubst du?

[[Klick]]

Nein. Entscheidend für die Hubarbeit ist der **Körperschwerpunkt**, ein Punkt etwa hinter dem Nabel. Tom landet mit angezogenen Beinen in der Hocke. Sein Schwerpunkt steigt dabei nur etwa 0,5 m, die Füße aber 1 m. Er braucht also nur halb so viel Energie, wie man auf den ersten Blick meint.

**Doppelt so schnell, vierfache Energie:** Eine Radfahrerin (mit Rad 80 kg) hat bei 5 m/s (18 km/h) E = 80 · 25 / 2 = 1000 J. Bei 10 m/s (36 km/h) sind es 4000 J, das **Vierfache**, weil v im Quadrat steht. Darum ist auch der Bremsweg bei doppeltem Tempo viermal so lang.""")

A('Übung 2: Energie im Sport', ['ph1-en-trampolin-tab', 'ph1-en-ski-mc', 'ph1-en-seil-mc'])

T('Wohin verschwindet die Energie?', """**Eine Schaukel kommt irgendwann zur Ruhe, ein Ball springt immer niedriger.** Verschwindet da Energie? Was glaubst du?

[[Klick]]

Nein. Durch **Reibung** und Luftwiderstand wird mechanische Energie in **innere Energie** umgewandelt: Luft, Seil und Ball werden ein wenig wärmer. Die Gesamtenergie bleibt erhalten, aber diese Wärme lässt sich praktisch nicht mehr zurückholen. Man sagt „Energieverlust“ oder „Energieverbrauch“, gemeint ist immer: **Umwandlung in eine nicht mehr nutzbare Form** (Entwertung).

> **Vier Grundideen zur Energie:** Energie wird **umgewandelt** (Formen), **bleibt erhalten** (Summe), wird **transportiert** (Leitung, Strahlung, Transport von Brennstoff) und wird **entwertet** (am Ende immer Wärme bei Umgebungstemperatur).

**Perpetuum mobile:** Eine Maschine, die ohne Energiezufuhr ewig läuft und dabei Arbeit abgibt, würde Energie aus dem Nichts erzeugen. Das widerspricht dem Energiesatz. Seit 1775 prüft die Pariser Akademie keine solchen Vorschläge mehr. Auch ohne Arbeitsabgabe bleibt keine Maschine ewig in Bewegung, weil Reibung immer einen Teil in Wärme umwandelt.

**Wie viele Liegestütze stecken in einem Faschingskrapfen?** Ein Krapfen hat rund 1200 kJ. Bei einem Liegestütz hebst du etwa 40 kg um 30 cm: W = m · g · h = 40 · 10 · 0,3 = 120 J. Das wären **10 000 Liegestütze**. Zum Glück arbeiten Muskeln schlecht: Nur rund ein Viertel der Energie wird zu Bewegung, der Rest zu Wärme (darum schwitzt du). Bleiben 2500.

**Stellung nehmen:** „Nach einem Krapfen müsste ich 2500 Liegestütze machen, sonst nehme ich zu.“ Was fehlt in dieser Rechnung? Tipp: Auch wenn du nur dasitzt, wandelt dein Körper in jeder Sekunde rund 100 J um (Herz, Atmung, Gehirn, Körperwärme).

[[Klick]]

**Mögliche Antwort:** Der Körper braucht auch ohne Sport Energie, in Ruhe rund 100 J pro Sekunde. Ein Krapfen reicht dann für 1 200 000 : 100 = 12 000 s, gut 3 Stunden Dasitzen. Ob man zunimmt, hängt von der Bilanz über Tage ab: Was kommt hinein, was wird umgewandelt? Ein einzelner Krapfen entscheidet nichts.""")

A('Übung 3: Erhaltung und Entwertung', ['e-pendel', 'ph1-en-riegel-tab', 'ph1-en-perpetuum-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Arbeit | W = F · s, Kraft entlang des Weges, in Joule; Halten und waagrecht Tragen ist keine Arbeit |
> | Energieformen | E_pot = m · g · h, E_kin = m · v² / 2, E_el = k · x² / 2 |
> | Energiesatz | Summe bleibt gleich, nur Umwandlung; m kürzt sich: v = √(2 · g · h) |
> | v im Quadrat | doppelte Geschwindigkeit, vierfache Energie und vierfacher Bremsweg |
> | Reibung | mechanische Energie wird zu innerer Energie (Wärme), entwertet, nicht vernichtet |
> | Perpetuum mobile | unmöglich, weil es den Energiesatz verletzt |

**Rückblick:** Am Anfang stand der Koffer. Würdest du jetzt sagen, dass Tragen Arbeit ist? Und: Hast du bisher „Energie verbrauchen“ gesagt? Was passiert physikalisch wirklich?

**Weiter:** Wie schnell wird Energie umgewandelt, und wie viel davon kommt an? [[Lernpfad: Leistung und Wirkungsgrad]].""")

A('Selbsttest', ['ph1-en-st-fontaene', 'ph1-en-st-springteufel-zuord', 'ph1-en-st-stellung-mc'])

PF('energie', 'Arbeit und Energie',
   'Arbeit, Energieformen und Energiesatz an der Kugelbahn, Trampolin und Box-Jump, Krapfen und Liegestütze, Perpetuum mobile.',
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
> Arbeit (oder umgewandelte Energie) pro Zeit, Einheit **Watt**: 1 W = 1 J/s. Alte Einheit: 1 PS = 735 W.
> Umgekehrt ist Energie gleich Leistung mal Zeit:
> ~ W = P · t

| | Leistung |
| Mensch auf Dauer | rund 100 W |
| Mensch im Sprint, kurz | rund 1000 W |
| Pferd (1 PS) | 735 W |
| Haarföhn | 2000 W |
| Auto | 100 000 W = 100 kW |
| Donaukraftwerk Freudenau | 170 MW |
| Kernkraftwerk | 1000 MW = 1 GW |

> **Mini-Experiment, deine eigene Leistung:** Mach zehn Kniebeugen so schnell du kannst, jemand stoppt die Zeit. Bei jeder hebst du deinen Schwerpunkt um rund 0,5 m. P = 10 · m · g · 0,5 m / t. Mit 70 kg und 15 s sind das 3500 J : 15 s ≈ 230 W. Wer schafft mehr?""")

T('Messstation: Toms Leistung beim Umzug', """**Tom zieht Kisten mit einem Seil in den ersten Stock. Bringt er bei der schweren Kiste mehr Leistung als bei der leichten?** Du bedienst die Stoppuhr selbst: Start, wenn die Kiste abhebt, Stopp, wenn sie beim Fenster ist.

[[Animation kiste]]

**So gehst du vor:** Stopp Kisten mit 10, 20, 30 und 40 kg. Rechne jeweils W = m · g · h (h = 3 m) und P = W / t und vergleiche.

[[Klick]]

Beispiel 20 kg in 2,5 s: W = 20 · 10 · 3 = 600 J, P = 600 : 2,5 = **240 W**. Bei der doppelten Masse ist die Arbeit doppelt so groß, Tom braucht aber auch etwa doppelt so lang. Seine **Leistung bleibt ungefähr gleich**, sie ist durch seine Muskeln begrenzt.

**Messunsicherheit:** Deine Reaktionszeit beim Starten und Stoppen liegt bei je 0,2 s, zum Teil hebt sich das auf. Bei der leichten Kiste (rund 1,2 s) macht das viel aus, bei der schweren (rund 5 s) wenig. Längere Zeiten lassen sich also genauer messen. Außerdem: mehrmals messen und mitteln.

**Energie aus Leistung mal Zeit:** Die praktische Einheit im Haushalt ist die **Kilowattstunde**: 1 kWh = 1000 W · 3600 s = 3 600 000 J = 3,6 MJ. Ein Föhn (2 kW) läuft 15 Minuten: 2 kW · 0,25 h = 0,5 kWh, kostet rund 15 Cent.""")

A('Übung 1: Leistung', ['e-leistung', 'ph1-le-kniebeugen-tab', 'ph1-le-kwh'])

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

**Rückblick:** Getränkekiste: Hättest du am Anfang Arbeit und Leistung auseinandergehalten? Erkläre den Unterschied in einem Satz mit Toms Umzugskisten.""")

A('Selbsttest', ['ph1-le-st-auto', 'ph1-le-st-luecke', 'ph1-le-st-stellung-mc'])

PF('leistung', 'Leistung und Wirkungsgrad',
   'Leistung beim Kistenziehen mit eigener Stoppuhr, Kilowattstunde, Wirkungsgrad von Lampe bis Kraftwerk, Wärmepumpe, Energieversorgung und Nachhaltigkeit.',
   'Energie')
PK('leistung', 'Leistung und Wirkungsgrad', ['ph1-pk-le-berg', 'ph1-pk-le-auto', 'ph1-pk-le-lampe', 'ph1-pk-le-eta', 'ph1-pk-le-zuord', 'ph1-pk-le-pv-tab', 'ph1-pk-le-stellung-mc'], 'Energie')

PFADE, PAKETE = B.PFADE, B.PAKETE
