"""5. Klasse Realgymnasium (neuer Lehrplan): Energie und Nachhaltigkeit. Lernpfade energie, kraftwerke (auch 7. Klasse), pv, mobil.
Zahlen (nachgesehen 02.01.2027): Strommix Österreich 2025 stromwende.at, 2024 Wiener Stadtwerke; energetischer Endverbrauch 2024 WKO/Statistik Austria;
Verkehrsmittel Umweltbundesamt, Emissionskennzahlen Datenbasis 2024 (Auto im Durchschnitt mit 1,13 Personen)."""
from physik_pfade_olib import BauO
B = BauO('5', 'Energie', 1)
T, A, PF, PK, mc, tab, zu, lue, ein, re = B.T, B.A, B.PF, B.PK, B.mc, B.tab, B.zu, B.lue, B.ein, B.re
BAU = [B]

# ===================================================================================================================== energie
B.neu('energie')
T('Kann man Energie sparen?', """**In der Physik heißt es: Energie bleibt immer erhalten. Warum sagen dann alle, wir sollen Energie sparen?** Was glaubst du?

| | Meine Vermutung |
| A | Die Physik meint etwas anderes als der Alltag. |
| B | Energie wird doch verbraucht, nur sehr langsam. |
| C | Die Energie ist noch da, aber man kann weniger damit anfangen. |
| D | Der Satz gilt nur im Weltall. |

Begründe deine Wahl in einem Satz. Am Ende kommen wir darauf zurück.""")
T('Wo steckt Energie?', """**Was haben ein Müsliriegel, ein gespannter Bogen und ein Stausee gemeinsam?**

[[Klick]]

In allen dreien ist Energie **gespeichert**. Man kann damit etwas bewegen, erwärmen oder zum Leuchten bringen.

[[Klick]]

| Energieform | Beispiel |
| Bewegungsenergie | [[+]] fahrender Zug |
| Lageenergie | [[+]] Wasser im Stausee |
| Spannenergie | [[+]] gespannter Bogen |
| chemische Energie | [[+]] Müsliriegel, Benzin, Akku |
| elektrische Energie | [[+]] kommt aus der Steckdose |
| innere Energie (Energie der Teilchen) | [[+]] heißer Tee |
| Strahlungsenergie | [[+]] Sonnenlicht |
| Kernenergie | [[+]] Uran, Sonne |

[[Klick]]

Die Einheit ist das **Joule**. Kurz schreibt man **[E] = 1 J**, die eckigen Klammern heißen „Einheit von“. 1 J braucht man ungefähr, um eine Tafel Schokolade 1 m hoch zu heben.""")
T('Kalorien und Kilowattstunden', """**Auf dem Müsliriegel stehen Kalorien, auf der Stromrechnung Kilowattstunden. Kann man beides vergleichen?** Was schafft ein Riegel, wenn man ihn verheizt oder in Strom verwandelt?

[[Animation pokal]]

[[Klick]]

| Einheit | So kann man sie sich vorstellen |
| 1 kcal (Kilokalorie) | [[+]] erwärmt 1 Liter Wasser um 1 °C |
| 1 kWh (Kilowattstunde) | [[+]] erwärmt 10 Liter Wasser von 10 °C bis fast zum Kochen |
| 1 J (Joule) | [[+]] sehr klein: 1 kcal sind rund 4200 J |

[[Klick]]

Du brauchst am Tag ungefähr 2400 kcal. Wie viele Kilowattstunden sind das? Eine kWh hat rund 860 kcal.

~ E = [[2400 | 860]] kWh [[+]] ≈ 2,8 kWh

Als Strom würde das nicht einmal 1 € kosten.

[[Klick]]

> **Joule, Kilokalorie und Kilowattstunde messen dasselbe:** Energie. So wie man einen Weg in Metern, Kilometern oder Meilen angeben kann.""")
T('Ein Ball verliert nichts', """**Ein Ball springt immer niedriger. Wohin geht seine Energie?** Beobachte die Balken.

[[Animation poball]]

[[Klick]]

| | Lageenergie oben | innere Energie | Summe |
| am Anfang | 10 J | 0 J | 10 J |
| nach dem 1. Aufprall | [[+]] 7 J | [[+]] 3 J | [[+]] 10 J |
| nach dem 2. Aufprall | [[+]] 4,9 J | [[+]] 5,1 J | [[+]] 10 J |
| am Ende | [[+]] 0 J | [[+]] 10 J | [[+]] 10 J |

[[Klick]]

> **Energieerhaltung:** Energie entsteht nicht und verschwindet nicht. Sie wird nur **umgewandelt** oder **weitergegeben**.""")
A('Übung 1', [
 tab('kcal', 'Auf der Packung', 'Auf Lebensmitteln stehen kcal und kJ. 1 kcal sind rund 4,2 kJ.', [['', 'kcal', 'kJ'], ['Joghurt', '100', '?420'], ['Käsesemmel', '300', '?1260'], ['Tafel Schokolade', '?500', '2100']], 'Mal 4,2 oder durch 4,2.', '100 · 4,2 = 420 kJ; 300 · 4,2 = 1260 kJ; 2100 : 4,2 = 500 kcal.'),
 zu('kette', 'Woher, wohin?', 'Welche Energie wird hier vor allem in welche umgewandelt?', [['Elektromotor', 'elektrisch → Bewegung'], ['Solarzelle', 'Strahlung → elektrisch'], ['Bremsen beim Fahrrad', 'Bewegung → innere Energie'], ['Akku laden', 'elektrisch → chemisch']], 'Was geht hinein, was kommt heraus?', 'Motor: elektrisch zu Bewegung. Solarzelle: Strahlung zu elektrisch. Bremse: Bewegung zu innerer Energie, Felge und Belag werden heiß. Laden: elektrisch zu chemisch.'),
 tab('schaukel', 'Auf der Schaukel', 'Lea schaukelt. Ganz oben hat sie 300 J Lageenergie. Unten hat sie 270 J Bewegungsenergie. Auf der anderen Seite kommt sie nur mehr auf 240 J Lageenergie.', [['Stelle', 'mechanisch', 'innere Energie'], ['links oben', '300 J', '?0'], ['unten', '270 J', '?30'], ['rechts oben', '240 J', '?60']], 'Die Summe ist immer 300 J.', '300 J − 270 J = 30 J und 300 J − 240 J = 60 J sind innere Energie geworden.', gen=[.1, .5, .5], fe={2: [['30', 'Zähle alles seit dem Start: 300 J − 240 J.']]}),
])
T('Warum man sie nicht zurückbekommt', """**Die 10 J des Balls stecken jetzt als innere Energie in Ball, Boden und Luft. Kann der Ball damit wieder hochspringen?**

[[Klick]]

Nein. Beim Ball haben sich alle Teilchen **gemeinsam** bewegt. Jetzt zappeln unzählige Teilchen von Ball, Boden und Luft **durcheinander**.

[[Klick]]

| hochwertig: fast alles ist damit möglich | entwertet: fast nichts mehr |
| elektrische Energie | [[+]] lauwarme Zimmerluft |
| Benzin | [[+]] Abgas und warmer Motor |
| Wasser im Stausee | [[+]] Wasser im Tal |

[[Klick]]

> **Energieentwertung:** Bei jeder Umwandlung wird ein Teil zu innerer Energie und verteilt sich in der Umgebung. Diese Energie ist noch da, aber kaum mehr nutzbar.

„Energie sparen“ heißt also genau genommen: **weniger Energie entwerten**.""")
T('Wie viel ist viel?', """**Mit 1 kWh kannst du …** Schätz zuerst, dann deck auf.

| | wie lange / wie weit |
| LED-Lampe (10 W) | [[+]] 100 Stunden leuchten |
| Handy | [[+]] rund 60-mal laden |
| warm duschen | [[+]] 3 bis 4 Minuten |
| E-Auto | [[+]] 5 bis 6 km fahren |
| Benzinauto | [[+]] rund 1,5 km fahren |

[[Klick]]

Die meisten verschätzen sich beim Licht und beim Wasser: **Erwärmen und Fahren brauchen viel, Licht und Elektronik wenig.**

[[Klick]]

**Woher kommt die Einheit?** 1 kWh ist die Energie, die ein Gerät mit 1000 W in einer Stunde umwandelt.

~ 1 kWh = 1000 W · 3600 s [[+]] = 3 600 000 J

> ~ E = P · t
> | Zeichen | Bedeutung | Einheit |
> | E | Energie | [E] = 1 J oder 1 kWh |
> | P | Leistung | [P] = 1 W oder 1 kW |
> | t | Zeit | [t] = 1 s oder 1 h |
> **In Worten:** Doppelte Leistung: doppelte Energie. Doppelte Zeit: auch doppelte Energie.""")
T('Wofür braucht Österreich Energie?', """**Kommt der größte Teil unserer Energie aus der Steckdose?** Was glaubst du?

[[Klick]]

[[Bild po-endverbrauch]]

| | Anteil 2024 |
| Erdölprodukte (Benzin, Diesel, Heizöl) | [[+]] 35 % |
| Strom | [[+]] 22 % |
| Holz, Umgebungswärme und andere Erneuerbare | [[+]] 20 % |
| Erdgas | [[+]] 15 % |
| Fernwärme | [[+]] 7 % |
| Kohle und Abfälle | [[+]] 2 % |

[[Klick]]

Nur gut ein Fünftel ist Strom. Wer über die Energiewende redet, muss also auch über **Autos** und **Heizungen** reden.

Quelle: Statistik Austria, energetischer Endverbrauch 2024, gerundet.""")
A('Übung 2', [
 tab('geraete', 'Ein Abend zu Hause', 'Berechne die Energie in kWh.', [['Gerät', 'Leistung', 'Zeit', 'E in kWh'], ['Backrohr', '2 kW', '1 h', '?2'], ['Fernseher', '0,1 kW', '3 h', '?0,3'], ['LED-Lampe', '0,01 kW', '5 h', '?0,05']], 'E = P · t, Leistung in kW, Zeit in h.', 'Backrohr 2 · 1 = 2 kWh, Fernseher 0,1 · 3 = 0,3 kWh, Lampe 0,01 · 5 = 0,05 kWh. Eine Stunde backen braucht so viel wie die Lampe in 200 Stunden.'),
 mc('wert', 'Gleich viel Energie, gleich viel wert?', 'Eine Badewanne mit lauwarmem Wasser enthält mehr Energie gegenüber kaltem Wasser als ein voller Laptopakku. Warum kann man damit trotzdem keinen Laptop betreiben?', ['Die Energie ist auf ungeordnete Bewegung vieler Teilchen verteilt und lässt sich nur zu einem winzigen Teil in elektrische umwandeln.', 'Wasser leitet den Strom zu schlecht.', 'Lauwarmes Wasser enthält in Wirklichkeit gar keine Energie.', 'Man müsste nur ein Ladekabel für Wasser erfinden.'], ['Um Leitfähigkeit geht es hier nicht, sondern um die Art der Energie.', 'Doch: Um es zu erwärmen, war sehr viel Energie nötig.', 'Die Grenze setzt die Physik, nicht die Technik: Innere Energie bei kleinem Temperaturunterschied ist entwertete Energie.'], 'Denk an geordnete und ungeordnete Bewegung.', 'Die Energie ist da, aber entwertet. Der Temperaturunterschied zur Umgebung ist klein, darum lässt sich fast nichts davon in elektrische Energie umwandeln.'),
])
T('Stellung nehmen', """**Drei Sätze aus dem Alltag. Was ist physikalisch falsch, und was ist trotzdem gemeint?**

| Aussage | Physikalisch genauer |
| „Das Handy hat keine Energie mehr.“ | [[+]] Die chemische Energie des Akkus wurde umgewandelt, am Ende in innere Energie der Umgebung. |
| „Die Heizung verbraucht 12 000 kWh.“ | [[+]] Sie wandelt 12 000 kWh um. Die Wärme geht durch Wände und Fenster ins Freie. |
| „Windräder erzeugen Energie.“ | [[+]] Sie wandeln Bewegungsenergie der Luft in elektrische Energie um. |

[[Klick]]

**Deine Meinung:** Soll man im Alltag „Energie verbrauchen“ sagen dürfen? Nenn ein Argument dafür und eines dagegen.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Energie | nötig, um etwas zu bewegen, zu erwärmen, zu beleuchten |
> | Erhaltung | Die Summe bleibt immer gleich. |
> | Entwertung | Am Ende ist alles innere Energie der Umgebung, kaum mehr nutzbar. |
> | Einheiten | 1 kWh = 3,6 Millionen J, rund 860 kcal |
> | sparen | weniger Energie entwerten |

**Rückblick:** Welche Antwort vom Anfang passt am besten? [[+]] C. Auch A hat einen wahren Kern: Im Alltag meint „verbrauchen“, was die Physik „entwerten“ nennt.""")
A('Selbsttest', [
 mc('st', 'Der Rest', 'Ein Mixer nimmt 300 J elektrische Energie auf und rührt damit Teig. Eine halbe Stunde später ist alles still. Wo sind die 300 J?', ['in der Umgebung, als etwas wärmerer Teig, Mixer und Luft', 'Sie sind verbraucht, es gibt sie nicht mehr.', 'im Stromnetz, sie fließen zurück', 'im Mixer, für das nächste Mal gespeichert'], ['Energie verschwindet nie.', 'Zurück fließt nur die Ladung, nicht die umgewandelte Energie.', 'Ein Mixer hat keinen Speicher.'], 'Was passiert durch das Reiben im Teig?', 'Alles ist durch Reibung innere Energie geworden und hat sich verteilt.'),
 lue('st', 'Kurz gesagt', 'Energie bleibt {{erhalten|nur kurz da|nie gleich}}. Bei jeder Umwandlung wird ein Teil {{entwertet|vernichtet|erzeugt}}: Er verteilt sich als {{innere Energie|Strom|Lageenergie}} in der Umgebung. Eine Kilowattstunde ist eine Einheit für {{Energie|Leistung|Zeit}}.', 'Erhaltung und Entwertung gelten gleichzeitig.', 'Energie bleibt erhalten, wird aber entwertet: Am Ende ist sie innere Energie der Umgebung. kWh ist eine Energieeinheit, kW eine Leistungseinheit.'),
])
PF('Energie im Alltag und in der Physik', 'Energieformen, Kalorien und Kilowattstunden, Erhaltung und Entwertung, und woher Österreichs Energie kommt.')
PK([
 ein('pk-formen', 'Gespeichert oder unterwegs?', 'Welche Energieform steckt dahinter?', ['chemische Energie', 'Lageenergie', 'Bewegungsenergie'], [['Holzscheit', 'chemische Energie'], ['Schnee oben am Hang', 'Lageenergie'], ['Wind', 'Bewegungsenergie'], ['voller Akku', 'chemische Energie'], ['Radfahrerin am Gipfel', 'Lageenergie'], ['rollende Kugel', 'Bewegungsenergie']], 'Was müsste passieren, damit die Energie frei wird?', 'Chemisch: Holz, Akku. Lage: Schnee, Radfahrerin am Gipfel. Bewegung: Wind, Kugel.'),
 tab('pk-trampolin', 'Flummi', 'Ein Flummi hat vor dem Fallen 2 J Lageenergie. Bei jedem Aufprall geht die Hälfte der mechanischen Energie in innere Energie über.', [['nach Aufprall Nr.', 'mechanisch in J', 'innere Energie in J'], ['1', '?1', '?1'], ['2', '?0,5', '?1,5'], ['3', '?0,25', '?1,75']], 'Immer halbieren. Die Summe bleibt 2 J.', 'Mechanisch 1 J; 0,5 J; 0,25 J. Innere Energie: der Rest auf 2 J.'),
 re('pk-kosten', 'Der alte Kühlschrank', 'Ein alter Kühlschrank braucht im Mittel {P} W, ein neuer 10 W. Wie viele kWh spart der neue in einem Jahr (rund 8800 Stunden)?', {'P': [30, 35, 40, 50]}, '(P-10)*8800*3600', 'J', 'Unterschied der Leistungen mal Zeit.', 'ΔP = {P} W − 10 W = {=P-10} W. {=P-10} W · 8800 h = {=(P-10)*8800} Wh = {=ERG} kWh.', [['P*8800*3600', 'Das ist der ganze Bedarf des alten. Gesucht ist der Unterschied.']], ziel='kWh'),
 mc('pk-waage', 'Wer braucht mehr?', 'Was entwertet in einer Woche am meisten Energie?', ['jeden Tag 10 Minuten heiß duschen', 'eine LED-Lampe (10 W), die die ganze Woche brennt', 'jeden Tag das Handy laden', 'jeden Tag 4 Stunden Laptop (30 W)'], ['10 W · 168 h sind nur 1,7 kWh.', 'Ein Handyakku fasst etwa 0,015 kWh.', '30 W · 28 h sind nicht einmal 1 kWh.'], 'Wasser erwärmen braucht sehr viel Energie.', '10 Minuten duschen sind rund 3 kWh, in der Woche rund 20 kWh. Lampe 1,7 kWh, Laptop 0,8 kWh, Handy 0,1 kWh.'),
 tab('pk-uh', 'Ein Haushalt im Jahr', 'Eine Familie braucht im Jahr 20 000 kWh. Ergänze.', [['wofür', 'kWh', 'Anteil in %'], ['Heizung und Warmwasser', '11000', '?55'], ['Auto', '?6000', '30'], ['Strom für Geräte und Licht', '?3000', '15']], '1 % sind 200 kWh.', '11 000 : 200 = 55 %. 30 % sind 6000 kWh, 15 % sind 3000 kWh. Am meisten bringt es, beim Heizen und Fahren anzusetzen.'),
 mc('pk-perpetuum', 'Das Rad, das nie stehen bleibt', 'Im Internet wird ein Rad verkauft, das angeblich ohne Antrieb ewig läuft und dabei noch eine Lampe betreibt. Was ist der beste Einwand?', ['Die Lampe gibt ständig Energie ab, und es kommt keine nach. Das widerspricht der Energieerhaltung.', 'Das Rad ist sicher zu teuer.', 'Lampen brauchen Gleichstrom.', 'So etwas darf man in Österreich nicht verkaufen.'], ['Der Preis sagt nichts darüber, ob es geht.', 'Die Stromart ist nicht das Problem.', 'Ein Verbot wäre kein physikalisches Argument.'], 'Was geht hinaus, was kommt herein?', 'Licht und Reibungswärme gehen dauernd hinaus. Ohne Zufuhr muss die Energie des Rades abnehmen, es bleibt stehen.'),
])

# ===================================================================================================================== kraftarbeit
# Klassischer Weg zur Energie, zum Einblenden (Johannes 02.01.2027: „baue so einen klassischen Lernpfad auch“). Der neue Lehrplan verlangt ihn in der 5. Klasse nicht.
B.neu('kraftarbeit')
T('Schwer gearbeitet?', """**Mia drückt eine Minute lang mit aller Kraft gegen eine Hauswand. Tom schiebt ein Regal 2 m weit. Wer hat gearbeitet?** Was glaubst du?

| | Meine Vermutung |
| A | beide, denn beide kommen ins Schwitzen |
| B | im Sinn der Physik nur Tom |
| C | im Sinn der Physik nur Mia, weil sie fester drückt |

Begründe in einem Satz.""")
T('Zur Erinnerung: Was ist eine Kraft?', """**Woran erkennst du, dass eine Kraft wirkt?** Man sieht nie die Kraft selbst, nur ihre Wirkung.

[[Klick]]

| Eine Kraft kann … | Beispiel |
| einen Körper schneller oder langsamer machen | [[+]] Ball werfen, Ball fangen |
| seine Richtung ändern | [[+]] Ball mit dem Kopf ablenken |
| ihn verformen | [[+]] Schwamm drücken |

[[Klick]]

Die Einheit ist das **Newton** (N). Eine Tafel Schokolade (100 g) zieht mit rund 1 N nach unten.

| Masse | Gewichtskraft |
| 100 g | 1 N |
| 1 kg | [[+]] rund 10 N |
| 30 kg | [[+]] rund 300 N |

[[Klick]]

> ~ F_G = m · g
> | Zeichen | Bedeutung | Einheit |
> | F_G | Gewichtskraft | [F_G] = 1 N |
> | m | Masse | [m] = 1 kg |
> | g | Ortsfaktor, g ≈ 10 N/kg | [g] = 1 N/kg |
> **In Worten:** Doppelte Masse, doppelte Gewichtskraft. Am Mond ist g kleiner, dort ist alles leichter.""")
T('Über die Rampe', """**Ein Klavierhocker mit 30 kg muss 1 m hoch auf die Bühne. Heben oder über eine Rampe ziehen: Was kostet mehr Energie?** Verlängere die Rampe. Die Reibung lassen wir weg.

[[Animation porampe]]

[[Klick]]

| | Kraft | Weg | Kraft · Weg |
| senkrecht heben | 300 N | 1 m | [[+]] 300 J |
| Rampe 2 m | [[+]] 150 N | 2 m | [[+]] 300 J |
| Rampe 3 m | [[+]] 100 N | 3 m | [[+]] 300 J |

[[Klick]]

Was fällt dir auf? [[+]] Doppelter Weg, halbe Kraft. Dreifacher Weg, ein Drittel der Kraft. Das Produkt bleibt gleich.

[[Klick]]

> ~ W = F · s
> | Zeichen | Bedeutung | Einheit |
> | W | Arbeit: 1 J = 1 N · m | [W] = 1 J |
> | F | Kraft in Richtung des Weges | [F] = 1 N |
> | s | Weg | [s] = 1 m |
> **In Worten:** Doppelte Kraft: doppelte Arbeit. Doppelter Weg: auch doppelte Arbeit.

**Arbeit** heißt: Energie wird mit einer Kraft übertragen. Ohne Weg keine Arbeit.""")
A('Übung 1', [
 tab('arbeit', 'Kraft mal Weg', 'Ergänze die Tabelle.', [['', 'F in N', 's in m', 'W in J'], ['Regal schieben', '200', '2', '?400'], ['gegen die Wand drücken', '500', '0', '?0'], ['Schublade öffnen', '10', '?0,5', '5']], 'W = F · s', '200 · 2 = 400 J. Ohne Weg: 0 J. 5 : 10 = 0,5 m.', gen=[1, .01, .01]),
 mc('serpentine', 'Serpentinen', 'Warum führen Bergstraßen in Kehren hinauf und nicht gerade?', ['Der Weg ist länger, dafür braucht man weniger Kraft.', 'Man braucht insgesamt viel weniger Energie.', 'In den Kurven wird man schneller.', 'Kehren sind kürzer.'], ['Die Höhe ist dieselbe, also ist die Arbeit gegen die Schwerkraft gleich groß.', 'In Kurven muss man eher bremsen.', 'Sie sind viel länger.'], 'Denk an die Rampe.', 'Gleiche Höhe, gleiche Arbeit, aber kleinere Kraft auf längerem Weg.'),
])
T('Gespeicherte Arbeit', """**Der Hocker steht jetzt oben. Wo sind die 300 J geblieben?**

[[Klick]]

Sie stecken als **Lageenergie** im Hocker. Fällt er herunter, kommen sie wieder heraus.

[[Klick]]

~ m = 30 kg
~ h = 1 m
~ E = m · g · h [[+]] ≈ 30 · 10 · 1 J [[+]] = 300 J

[[Klick]]

> ~ E = m · g · h
> | Zeichen | Bedeutung | Einheit |
> | E | Lageenergie | [E] = 1 J |
> | m · g | Gewichtskraft | [F_G] = 1 N |
> | h | Höhe | [h] = 1 m |
> **In Worten:** Doppelte Masse: doppelte Lageenergie. Doppelte Höhe: auch doppelte Lageenergie.

**Energie ist gespeicherte Arbeit**, so sagt man beim klassischen Weg. Und mit Energie kann man wieder Arbeit verrichten.""")
T('Mit dem E-Bike auf den Pöstlingberg', """**Lea fährt mit dem E-Bike vom Linzer Hauptplatz auf den Pöstlingberg, rund 270 m hinauf. Wie viel vom vollen Akku (500 Wh) kostet das, wenn nur der Motor arbeitet?** Schätz zuerst!

[[Klick]]

~ m = 80 kg (Lea und Rad)
~ h = 270 m
~ E = m · g · h [[+]] ≈ 80 · 10 · 270 J [[+]] = 216 000 J

[[Klick]]

1 Wh sind 3600 J.

~ E = [[216 000 | 3600]] Wh [[+]] = 60 Wh

[[Klick]]

Motor und Akku werden dabei warm. Nur rund drei Viertel der Energie aus dem Akku heben Lea und das Rad.

~ E = [[60 Wh | 0,75]] [[+]] = 80 Wh

[[Klick]]

Das ist rund **ein Sechstel** des Akkus. [[+]] Dazu kommt noch ein wenig für das Rollen und die Luft.

[[Klick]]

Was kostet der Strom dafür? 80 Wh sind 0,08 kWh. [[+]] Bei 30 Cent je Kilowattstunde sind das nicht einmal 3 Cent.""")
A('Übung 2', [
 tab('hoch', 'Wie viel Lageenergie?', 'Rechne mit g ≈ 10 N/kg.', [['', 'm in kg', 'h in m', 'E in J'], ['Buch ins Regal', '1', '2', '?20'], ['Wasserkiste in den 2. Stock', '15', '6', '?900'], ['Tom auf den 3-m-Turm', '70', '3', '?2100']], 'E = m · g · h', '1 · 10 · 2 = 20 J; 15 · 10 · 6 = 900 J; 70 · 10 · 3 = 2100 J.'),
 mc('halten', 'Nur halten', 'Jonas hält eine volle Einkaufstasche fünf Minuten lang ruhig in der Hand. Was stimmt?', ['An der Tasche verrichtet er keine Arbeit, seine Muskeln brauchen trotzdem Energie.', 'Er verrichtet viel Arbeit an der Tasche.', 'Seine Muskeln brauchen keine Energie.', 'Die Tasche bekommt immer mehr Lageenergie.'], ['Ohne Weg keine Arbeit.', 'Er wird müde und warm: Die Muskelfasern ziehen sich dauernd neu zusammen.', 'Sie bleibt gleich hoch.'], 'W = F · s. Wie groß ist s?', 'Ein Haken an der Wand könnte die Tasche ohne jede Energie halten. Der Muskel nicht, er wandelt chemische Energie in innere Energie um.'),
])
T('Zwei Wege zur Energie', """**Energie kann man auf zwei Arten einführen.** Was passt besser zu welchem Beispiel?

| über Kalorien und Kilowattstunden | über Kraft und Arbeit |
| [[+]] Wie viel Wasser kann man damit erwärmen? | [[+]] Welche Kraft wirkt auf welchem Weg? |
| [[+]] gut für Heizung, Strom, Nahrung | [[+]] gut für Heben, Schieben, Klettern |
| [[+]] misst man mit Thermometer oder Stromzähler | [[+]] misst man mit Kraftmesser und Maßband |

[[Klick]]

Dass beides dieselbe Größe ist, zeigte James Joule um 1845: Er ließ ein Gewicht sinken, das im Wasser ein Rührrad drehte. [[+]] Das Wasser wurde wärmer, und zwar immer gleich viel für gleich viel Arbeit.

[[Klick]]

**Deine Meinung:** Welcher Weg hilft dir mehr, dir Energie vorzustellen? Begründe mit einem eigenen Beispiel.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Kraft | ändert Bewegung oder Form, Einheit N |
> | Gewichtskraft | F_G = m · g: doppelte Masse, doppelte Kraft; 1 kg rund 10 N |
> | Arbeit | W = F · s: Kraft mal Weg, ohne Weg keine Arbeit |
> | Rampe | weniger Kraft, mehr Weg, gleiche Arbeit |
> | Lageenergie | E = m · g · h: doppelte Höhe, doppelte Energie |
> | Einheit | [W] = 1 N · m = 1 J |

**Rückblick:** B ist richtig. Warum schwitzt Mia trotzdem? [[+]] Ihre Muskeln wandeln chemische Energie in innere Energie um, ihr wird heiß. Die Wand bekommt davon keine Energie.

Mehr dazu, auch mit Bewegungsenergie und Federn: [[Lernpfad: Arbeit und Energie]].""")
A('Selbsttest', [
 lue('st', 'Arbeit', 'Arbeit ist Kraft mal {{Weg|Zeit|Masse}}. Auf einer doppelt so langen Rampe braucht man {{halb so viel|doppelt so viel|gleich viel}} Kraft, aber {{gleich viel|halb so viel|doppelt so viel}} Arbeit. Oben steckt sie als {{Lageenergie|Schall|Strom}} im Körper.', 'Reibung weglassen.', 'Weg; halb so viel Kraft; gleich viel Arbeit; Lageenergie.'),
 tab('st', 'Kran', 'Ein Kran hebt 500 kg Ziegel 20 m hoch.', [['', 'Ergebnis'], ['Gewichtskraft in N', '?5000'], ['Arbeit in J', '?100000']], 'F_G = m · g, dann W = F · s.', '500 · 10 = 5000 N; 5000 · 20 = 100 000 J. Das sind nur rund 0,03 kWh.'),
])
PF('Kraft und Arbeit', 'Der klassische Weg zur Energie: Kraft mal Weg, die Rampe, m · g · h, und wie viel vom Akku der Pöstlingberg kostet.')
PK([
 re('pk-kiste', 'Kiste schieben', 'Um eine Kiste zu schieben, braucht man {f} N. Wie viel Arbeit ist das auf 4 m?', {'f': [50, 100, 200]}, 'f*4', 'J', 'W = F · s', '{f} N · 4 m = {=ERG} J.', [['f/4', 'Kraft mal Weg, nicht durch Weg.']]),
 tab('pk-rampe', 'Immer 600 J', 'Ein Fass soll auf einen Anhänger, dafür sind 600 J nötig (ohne Reibung).', [['Rampe in m', 'Kraft in N'], ['1', '600'], ['2', '?300'], ['3', '?200'], ['?6', '100']], 'Kraft mal Weg ist immer 600.', '600 : 2 = 300 N; 600 : 3 = 200 N; 600 : 100 = 6 m.'),
 ein('pk-weg', 'Arbeit oder keine Arbeit?', 'Wird physikalische Arbeit verrichtet?', ['Arbeit', 'keine Arbeit'], [['Koffer in das Gepäcksnetz heben', 'Arbeit'], ['Hantel ruhig über dem Kopf halten', 'keine Arbeit'], ['Schlitten einen Hang hinaufziehen', 'Arbeit'], ['an einem festgewachsenen Baum ziehen', 'keine Arbeit'], ['Bogen spannen', 'Arbeit']], 'Gibt es einen Weg in Richtung der Kraft?', 'Ohne Weg keine Arbeit: Hantel halten, am Baum ziehen.'),
 mc('pk-flasche', 'Der Flaschenzug', 'Mit einem Flaschenzug braucht man nur ein Viertel der Kraft. Was ist der Preis dafür?', ['Man muss viermal so viel Seil ziehen.', 'Die Last wird viermal so schwer.', 'Man braucht viermal so viel Energie.', 'Es gibt keinen Preis.'], ['Die Last ändert sich nicht.', 'Ohne Reibung bleibt die Arbeit gleich.', 'Energie bekommt man nie geschenkt.'], 'Kraft mal Weg bleibt gleich.', 'Ein Viertel der Kraft, vierfacher Weg: gleiche Arbeit.'),
 tab('pk-turm', 'Der Wasserturm', 'Eine Pumpe hebt 1000 Liter Wasser (1000 kg) 36 m hoch in einen Wasserturm. Rechne mit g ≈ 10 N/kg.', [['', 'Ergebnis'], ['Gewichtskraft in N', '?10000'], ['Lageenergie in J', '?360000'], ['Lageenergie in kWh (1 kWh = 3 600 000 J)', '?0,1']], 'F_G = m · g, dann mal 36 m.', '1000 · 10 = 10 000 N; 10 000 · 36 = 360 000 J; das ist ein Zehntel von 3 600 000 J, also 0,1 kWh.', gen=[1, 1, .001]),
 mc('pk-joule', 'Joules Rührrad', 'Ein Gewicht sinkt und dreht ein Rührrad im Wasser. Warum wird das Wasser wärmer?', ['Die Lageenergie des Gewichts wird durch Reibung zu innerer Energie des Wassers.', 'Das Gewicht ist heiß.', 'Die Luft im Raum heizt.', 'Wasser erwärmt sich von selbst.'], ['Es hat Zimmertemperatur.', 'Joule hat das Gefäß gut isoliert.', 'Ohne Energie wird nichts wärmer.'], 'Energieerhaltung.', 'Joule zeigte: Arbeit erwärmt das Wasser genauso wie eine Flamme. Darum trägt die Einheit der Energie seinen Namen.'),
])

# ===================================================================================================================== kraftwerke
B.neu('kraftwerke', 'Energie und Nachhaltigkeit')
T('Reicht das Wasser?', """**Österreich ist ein Wasserkraftland. Woher kam 2025 der Strom, als die Flüsse wenig Wasser führten?** Was glaubst du?

| | Meine Vermutung |
| A | Aus noch mehr Wasserkraft, man öffnet einfach die Schleusen. |
| B | Mehr aus Sonne und Gas, und aus dem Ausland. |
| C | Alle mussten Strom sparen. |
| D | Der Wind hat immer genug geliefert. |

[[Klick]]

[[Bild po-strommix]]

| | 2024 | 2025 |
| Wasserkraft | 60 % | [[+]] 51 % |
| Photovoltaik | 10 % | [[+]] 13 % |
| Windkraft | 15 % | [[+]] 12 % |

2025 kamen dazu 13 % aus Erdgas, 6 % aus Biomasse und rund 5 % aus anderen Quellen.

[[Klick]]

**B** passt. Die Anteile hängen vom **Wetter** ab. Das macht die Planung spannend.""")
T('Fast überall dreht sich etwas', """**Was haben Kohlekraftwerk, Kernkraftwerk, Windrad und Donaukraftwerk gemeinsam?** Probiere alle durch.

[[Animation pukwkette]]

[[Klick]]

| Kraftwerk | treibt die Turbine an | CO₂ beim Betrieb |
| Laufkraftwerk an der Donau | [[+]] fließendes Wasser | [[+]] keines |
| Windrad | [[+]] bewegte Luft | [[+]] keines |
| Kohle, Gas, Biomasse | [[+]] heißer Dampf oder heißes Gas | [[+]] viel (bei Holz wächst es wieder nach) |
| Kernkraftwerk | [[+]] Dampf, erhitzt durch Kernspaltung | [[+]] keines |
| Photovoltaik | [[+]] nichts, es gibt keine Turbine | [[+]] keines |

[[Klick]]

> Eine **Turbine** dreht einen **Generator**. Der wandelt Bewegungsenergie in elektrische Energie um. Nur die Solarzelle macht es ohne Drehen.""")
T('Wie gut ist ein Kraftwerk?', """**Ein Gaskraftwerk bekommt 100 J aus dem Gas. Wie viel kommt als Strom heraus?**

[[Klick]]

| Kraftwerk | von 100 J werden zu Strom |
| altes Kohlekraftwerk | [[+]] rund 40 J |
| modernes Gas- und Dampfkraftwerk | [[+]] rund 60 J |
| Wasserkraftwerk | [[+]] rund 90 J |
| neues Solarmodul | [[+]] rund 23 J |

[[Klick]]

> **Wirkungsgrad:**
> ~ η = [[E_nutz | E_zu]]
> | Zeichen | Bedeutung | Einheit |
> | η | Wirkungsgrad (Eta) | ohne Einheit, oft in % |
> | E_nutz | genutzte Energie | [E] = 1 J |
> | E_zu | zugeführte Energie | [E] = 1 J |
> **In Worten:** Der Wirkungsgrad sagt, welcher Teil der zugeführten Energie genutzt wird.

[[Klick]]

Ist die Solarzelle also schlecht? [[+]] Sonnenlicht kostet nichts und wird nicht weniger. Ein kleiner Wirkungsgrad heißt hier nur: Man braucht mehr Fläche. Beim Gas heißt er: mehr Brennstoff, mehr CO₂.""")
A('Übung 1', [
 tab('eta', 'Kraftwerke vergleichen', 'Ergänze die Tabelle.', [['Kraftwerk', 'hinein (MJ)', 'heraus (MJ)', 'η in %'], ['Gas', '500', '300', '?60'], ['Wasser', '200', '180', '?90'], ['Kohle', '1000', '?400', '40']], 'Wirkungsgrad = heraus : hinein.', '300 : 500 = 60 %, 180 : 200 = 90 %, 40 % von 1000 MJ sind 400 MJ.'),
 mc('dreh', 'Der Außenseiter', 'Welches Kraftwerk kommt ohne Generator aus?', ['Photovoltaikanlage', 'Windpark', 'Gaskraftwerk', 'Gezeitenkraftwerk'], ['Im Windrad sitzt der Generator in der Gondel.', 'Dort treibt heißes Gas eine Turbine mit Generator.', 'Dort dreht strömendes Meerwasser eine Turbine.'], 'Wo dreht sich nichts?', 'In der Solarzelle setzt Licht direkt Elektronen in Bewegung.'),
])
T('Ein Tag im Netz', """**Strom muss genau dann erzeugt werden, wenn ihn jemand braucht.** Deine Aufgabe: ein Sommertag ohne Gas. Stell Solarfläche, Wind und Pumpspeicher ein.

[[Animation ponetz]]

[[Klick]]

| | Was passiert? |
| viel Sonne, kein Speicher | [[+]] Mittags zu viel, abends muss Gas einspringen. |
| viel Sonne, großer Speicher | [[+]] Der Überschuss vom Mittag reicht in den Abend. |
| wenig Wind, wenig Sonne | [[+]] Gas läuft fast den ganzen Tag. |

[[Klick]]

> In jedem Augenblick gilt: **Erzeugung = Bedarf**. Was zu viel ist, muss in Speicher, ins Ausland, oder die Anlagen werden gedrosselt.""")
T('Strom auf Vorrat', """**Wie speichert man Strom für ein ganzes Dorf?**

[[Klick]]

[[Bild po-pumpspeicher]]

**Pumpspeicherkraftwerk:** Bei Überschuss pumpt man Wasser hinauf. Bei Bedarf lässt man es durch die Turbine hinunter.

[[Klick]]

**Zahlenbeispiel:** 100 kWh gehen in die Pumpe.

| | kWh |
| hinein | 100 |
| Wasser oben (Lageenergie) | [[+]] 90 |
| zurück ins Netz | [[+]] 80 |

~ η = [[80 kWh | 100 kWh]] [[+]] = 80 %

[[Klick]]

| Speicher | gut für |
| Akku | [[+]] Sekunden bis Stunden |
| Pumpspeicher | [[+]] Stunden bis Tage |
| Speichersee in den Alpen | [[+]] Monate (Schmelzwasser für den Winter) |
| Wasserstoff | [[+]] Monate, aber nur etwa ein Drittel kommt zurück |""")
T('Fünf Fragen an jedes Kraftwerk', """**Welches Kraftwerk ist das beste?** So einfach geht es nicht. Man muss Kriterien abwägen.

| | Klima | planbar? | Eingriff |
| Laufwasser | [[+]] gut | [[+]] fast | [[+]] Fluss, Fische |
| Wind | [[+]] gut | [[+]] nein | [[+]] Aussicht, Vögel |
| Photovoltaik | [[+]] gut | [[+]] nein | [[+]] gering am Dach |
| Erdgas | [[+]] schlecht | [[+]] ja | [[+]] Bohren, Lecks |
| Kernkraft | [[+]] gut | [[+]] ja | [[+]] Atommüll, Unfälle |

[[Klick]]

Dazu kommen **Kosten** und **Abhängigkeit**: Woher kommt der Brennstoff?

[[Klick]]

**CO₂ je kWh, mit Bau und Brennstoff** (Weltklimarat, mittlere Werte): Kohle 820 g, Gas 490 g, Photovoltaik rund 45 g, Wasser 24 g, Kernkraft 12 g, Wind 11 g.""")
A('Übung 2', [
 tab('netz', 'Mittag und Abend', 'In einer Gemeinde wird gemessen. Was muss der Speicher leisten? Laden positiv, Entladen negativ.', [['Zeit', 'erzeugt (MW)', 'Bedarf (MW)', 'Speicher (MW)'], ['12 Uhr', '9', '5', '?4'], ['16 Uhr', '6', '6', '?0'], ['20 Uhr', '2', '7', '?-5']], 'Speicher = Erzeugung − Bedarf.', '9 − 5 = 4 MW laden, um 16 Uhr nichts, 2 − 7 = −5 MW: entladen.', gen=[.1, .1, .1], fe={2: [['5', 'Der Betrag stimmt, aber der Speicher gibt ab: Vorzeichen minus.']]}),
 ein('krit', 'Pro oder kontra Windpark?', 'In deiner Gemeinde ist ein Windpark geplant. Sortiere die Sätze.', ['spricht dafür', 'spricht dagegen', 'kein Sachargument'], [['Er liefert Strom ohne CO₂ im Betrieb.', 'spricht dafür'], ['Er liefert auch im Winter, wenn die Sonne schwach ist.', 'spricht dafür'], ['Die Räder stören seltene Vögel.', 'spricht dagegen'], ['Bei Flaute braucht es Ersatz.', 'spricht dagegen'], ['Mein Onkel mag den Bürgermeister nicht.', 'kein Sachargument'], ['Alle vernünftigen Leute sind dafür.', 'kein Sachargument']], 'Ein Sachargument kann man überprüfen.', 'Dafür: kein CO₂, Winterstrom. Dagegen: Vögel, Flaute. Die anderen zwei sagen nichts über den Windpark.'),
])
T('Stellung nehmen', """**Gemeinderatssitzung:** Am Fluss soll ein neues Kraftwerk gebaut werden. Es würde 3000 Haushalte versorgen. Dafür verschwindet ein Stück freie Fließstrecke.

| Rolle | denkt zuerst an |
| Energieversorger | sicheren, planbaren Strom |
| Fischereiverein | Fischwanderung, Kiesbänke |
| Klimabündnis | weniger Gas im Winter |
| Gemeinde | Kosten, Einnahmen, Badeplatz |

[[Klick]]

Schreib aus einer Rolle drei Sätze: **Behauptung, Begründung mit Zahl oder Fakt, Antwort auf ein Gegenargument.**""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Kraftwerk | wandelt Energie in elektrische um, meist mit Turbine und Generator |
> | Wirkungsgrad | nutzbarer Anteil der zugeführten Energie |
> | Netz | Erzeugung und Bedarf müssen immer gleich groß sein |
> | Speicher | Akku für Stunden, Pumpspeicher für Tage, Speichersee für Monate |
> | bewerten | Klima, Planbarkeit, Natur, Kosten, Abhängigkeit |

**Rückblick:** Warum kann man bei Trockenheit nicht „einfach die Schleusen öffnen“? [[+]] Ein Laufkraftwerk hat fast keinen Vorrat. Es nutzt nur, was der Fluss gerade bringt.""")
A('Selbsttest', [
 mc('st', 'Zu viel Sonne', 'An einem Sonntag im Mai liefern die Solaranlagen mittags mehr, als gebraucht wird. Was ist sinnvoll?', ['Wasser in die Speicherseen hinaufpumpen', 'Gaskraftwerke zusätzlich einschalten', 'nichts, das Netz speichert den Überschuss in den Leitungen', 'die Spannung in den Haushalten verdoppeln'], ['Dann wird der Überschuss noch größer.', 'Leitungen können keine Energie speichern.', 'Das würde alle Geräte zerstören.'], 'Wohin mit Energie, die man am Abend braucht?', 'Pumpspeicher nehmen den Überschuss auf und geben rund 80 % später zurück.'),
 zu('st', 'Was passt?', 'Ordne zu.', [['Pumpspeicher', 'Lageenergie von Wasser'], ['Akku', 'chemische Energie'], ['Gaskraftwerk', 'springt schnell ein, stößt CO₂ aus'], ['Photovoltaik', 'ohne Turbine']], 'Wo steckt die Energie?', 'Pumpspeicher: Lageenergie. Akku: chemisch. Gas: schnell regelbar, aber CO₂. Photovoltaik: keine Turbine.'),
])
PF('Kraftwerke und Stromversorgung', 'Woher Österreichs Strom kommt, warum Erzeugung und Bedarf immer gleich groß sein müssen, Speicher und faire Kriterien zum Bewerten.')
PK([
 zu('pk-kraft', 'Was treibt an?', 'Ordne jedem Kraftwerk seinen Antrieb zu.', [['Laufkraftwerk', 'Fluss'], ['Speicherkraftwerk', 'Wasser aus großer Höhe'], ['Biomassekraftwerk', 'Dampf aus der Holzfeuerung'], ['Geothermiekraftwerk', 'Dampf oder heißes Wasser aus der Erde']], 'Lies die Namen genau.', 'Laufkraftwerk: Fluss. Speicher: großer Höhenunterschied. Biomasse: Holzfeuer. Geothermie: Erdwärme.'),
 mc('pk-wind', 'Doppelter Wind', 'Die Leistung des Windes wächst mit der dritten Potenz der Geschwindigkeit. Wie viel mehr Leistung steckt in Wind mit 10 m/s als in Wind mit 5 m/s?', ['8-mal so viel', '2-mal so viel', '4-mal so viel', 'gleich viel'], ['So wäre es, wenn die Leistung mit v wachsen würde.', 'So wäre es bei v².', 'Mehr Wind bringt immer mehr Leistung, bis das Rad abschaltet.'], 'Zweimal so schnell: 2 · 2 · 2.', '2³ = 8. Darum sucht man windige Standorte und baut hohe Türme.'),
 tab('pk-dorf', 'Versorgung eines Dorfs', 'Ein Haushalt braucht im Jahr 4000 kWh.', [['', 'kWh im Jahr', 'Haushalte'], ['Kleinwasserkraftwerk', '2 Mio.', '?500'], ['Windrad', '12 Mio.', '?3000'], ['PV-Anlage am Dach', '8000', '?2']], 'Durch 4000 kWh teilen.', '500, 3000 und 2 Haushalte. Beim Dach kommt der Strom aber vor allem im Sommer.'),
 re('pk-pump', 'Pumpspeicher', 'Ein Pumpspeicher hat einen Wirkungsgrad von 80 %. Mittags werden {E} kWh hineingesteckt. Wie viel kommt abends zurück?', {'E': [500, 2000, 5000]}, 'E*0.8*3.6e6', 'J', '80 % von {E} kWh.', '0,8 · {E} kWh = {=ERG} kWh. Der Rest erwärmt Pumpe, Rohr und Turbine.', [['E*0.2*3.6e6', 'Das ist der Anteil, der verloren geht.'], ['E/0.8*3.6e6', 'Es kann nicht mehr herauskommen, als man hineinsteckt.']], ziel='kWh'),
 mc('pk-dunkel', 'Dunkelflaute', 'Im Jänner scheint eine Woche lang keine Sonne, und es ist windstill. Welche Lösung hilft am ehesten die ganze Woche?', ['Wasser aus großen Speicherseen, Gas oder Strom aus Nachbarländern', 'die Akkus der Haushalte', 'zusätzliche Solaranlagen', 'den Strom in den Hochspannungsleitungen verwenden'], ['Hausakkus reichen für einen Tag, nicht für eine Woche.', 'Ohne Sonne helfen auch viele Anlagen wenig.', 'Leitungen speichern keine Energie.'], 'Wie viele Stunden hat eine Woche, und welcher Speicher reicht so lang?', 'Große Speicherseen, regelbare Kraftwerke und der europäische Verbund überbrücken längere Flauten.'),
 mc('pk-kriterien', 'Was sagt die Zahl?', '„Solarzellen haben nur 23 % Wirkungsgrad, Kohlekraftwerke 40 %. Also ist Kohle besser.“ Was ist an dem Argument faul?', ['Wirkungsgrade sagen nichts über CO₂ und Brennstoff: Sonnenlicht ist gratis und geht nicht aus.', 'Die Zahlen stimmen nicht, Solarzellen schaffen 90 %.', 'Wirkungsgrade darf man nie vergleichen.', 'Nichts, das Argument ist vollständig.'], ['23 % ist ein realistischer Wert für heutige Module.', 'Man darf schon, aber man muss wissen, was verglichen wird.', 'Es lässt Klima, Brennstoff und Kosten weg.'], 'Was kostet das, was nicht genutzt wird?', 'Bei der Kohle bedeutet jeder ungenutzte Teil verbrannte Kohle und CO₂. Ungenutztes Sonnenlicht schadet niemandem.'),
])

# ===================================================================================================================== pv
B.neu('pv')
T('Wohin mit den Modulen?', """**Familie Huber will Solarmodule. Dach nach Süden, Dach nach Osten oder senkrecht am Balkon?** Was glaubst du, was im ganzen Jahr am meisten bringt?

| | Meine Vermutung |
| A | flach aufs Garagendach |
| B | schräg nach Süden |
| C | senkrecht nach Süden |
| D | schräg nach Osten |

[[Klick]]

Wir finden es mit einem **Modell** und mit **Messungen** heraus.""")
T('Was das Modul macht', """**Licht hinein, Strom heraus. Was geschieht dazwischen?**

[[Klick]]

[[Bild po-solarzelle]]

| | In der Solarzelle |
| 1 | [[+]] Licht trifft auf Silizium und macht Elektronen frei. |
| 2 | [[+]] An der Grenze zweier verschieden behandelter Schichten werden sie nach einer Seite getrieben. |
| 3 | [[+]] Verbindet man beide Seiten, fließt Gleichstrom. |
| 4 | [[+]] Ein Wechselrichter macht daraus 230 V Wechselspannung. |

[[Klick]]

Eine Zelle liefert nur etwa **0,6 V**. Darum schaltet man viele hintereinander.""")
T('Ein Modell für den Winkel', """**Du drehst das Modul von der Sonne weg. Wird die Leistung kleiner? Und wie stark?** Drück bei jedem Winkel mehrmals auf „Messen“.

[[Animation popv]]

[[Klick]]

| Winkel zur Sonne | Leistung (Mittel) |
| 0° | [[+]] rund 200 W |
| 30° | [[+]] rund 175 W |
| 60° | [[+]] rund 100 W |
| 90° | [[+]] rund 0 W |

[[Klick]]

**Warum?** Schräg fängt das Modul weniger Licht ein. Bei 60° ist sein „Schatten“ nur mehr halb so breit.

[[Klick]]

> **Modell:** Die Leistung ist am größten, wenn das Licht **senkrecht** auf das Modul trifft. Bei 60° ist es nur mehr die Hälfte.""")
T('Keine zwei Messungen sind gleich', """**Du misst fünfmal bei 30°. Warum kommt nicht fünfmal dasselbe heraus?**

| Messung | 1 | 2 | 3 | 4 | 5 |
| P in W | 172 | 179 | 175 | 170 | 174 |

[[Klick]]

Dunst, kleine Wolken, ungenauer Winkel, Messgerät: Jede Messung streut.

[[Klick]]

~ Mittelwert = [[172 + 179 + 175 + 170 + 174 | 5]] W [[+]] = [[870 | 5]] W [[+]] = 174 W

Größte Abweichung vom Mittelwert: [[+]] 179 W − 174 W = 5 W

[[Klick]]

> **Messergebnis:** P = (174 ± 5) W
> Der wahre Wert liegt vermutlich zwischen 169 W und 179 W.

[[Klick]]

Das Modell sagt 173 W. Passt das? [[+]] Ja, 173 W liegt im Bereich. Bei (174 ± 0,5) W würde es nicht passen: Dann wäre das Modell oder die Messung falsch.""")
A('Übung 1', [
 tab('mittel', 'Messreihe am Balkon', 'Fünf Messungen in W: 98, 104, 101, 95, 102. Werte sie aus.', [['', 'Wert in W'], ['Mittelwert', '?100'], ['größte Abweichung', '?5'], ['kleinster vermuteter Wert', '?95'], ['größter vermuteter Wert', '?105']], 'Summe durch 5. Dann den Wert suchen, der am weitesten weg ist.', 'Summe 500, Mittelwert 100 W. Am weitesten weg ist 95 W, also ± 5 W: 95 W bis 105 W.', gen=[.5, .3, .5, .5]),
 mc('modell', 'Passt das Modell?', 'Das Modell sagt 120 W voraus. Welche Messung widerspricht dem Modell?', ['(108 ± 4) W', '(117 ± 5) W', '(122 ± 3) W', '(126 ± 8) W'], ['Der Bereich geht bis 122 W, 120 W liegt drin.', 'Der Bereich beginnt bei 119 W.', 'Der Bereich beginnt bei 118 W.'], 'Liegt 120 W im Bereich?', '108 + 4 = 112 W, da ist 120 W nicht dabei. Messung und Modell passen nicht zusammen.'),
 mc('genauer', 'Genauer messen', 'Was macht das Ergebnis bei einer streuenden Messung verlässlicher?', ['öfter messen und den Mittelwert nehmen', 'nur den größten Wert nehmen', 'mehr Kommastellen aufschreiben', 'unpassende Werte stillschweigend weglassen'], ['Der größte Wert ist meist ein Ausreißer.', 'Kommastellen machen eine Messung nicht genauer.', 'Das verfälscht das Ergebnis. Ausreißer muss man begründen.'], 'Zufällige Abweichungen gehen nach oben und unten.', 'Beim Mitteln heben sich zufällige Abweichungen zum Teil auf.'),
])
T('Vom Modell zum Dach', """**Die Sonne wandert. Welches Dach gewinnt über das ganze Jahr?**

[[Klick]]

[[Bild po-pvtag]]

| Ausrichtung | Ertrag im Jahr, verglichen mit dem besten Dach |
| Süden, 30° geneigt | [[+]] 100 % |
| flach | [[+]] rund 87 % |
| Osten oder Westen, 30° geneigt | [[+]] rund 80 % |
| Süden, senkrecht | [[+]] rund 70 % |
| Norden, 30° geneigt | [[+]] rund 60 % |

[[Klick]]

**Daumenregel in Österreich:** 1 kW Modulleistung (etwa 5 m²) liefert im Jahr rund **1000 kWh**.

~ E = 8 kW · 1000 h [[+]] = 8000 kWh

Das ist mehr, als eine Familie an Haushaltsstrom braucht. Trotzdem ist sie nicht unabhängig. Warum? [[+]] Im Juli kommt etwa fünfmal so viel wie im Dezember, und in der Nacht nichts.""")
T('Wo das Modell aufhört', """**Unser Modell kennt nur den Winkel. Was fehlt?**

| Effekt | Folge |
| Wolken | [[+]] weniger direktes Licht, aber Streulicht bleibt |
| Hitze | [[+]] je 10 °C mehr rund 3 bis 4 % weniger Leistung |
| Schatten vom Kamin | [[+]] ein Modul kann die ganze Reihe bremsen |
| Schmutz und Schnee | [[+]] weniger Licht |

[[Klick]]

> Ein **Modell** lässt Dinge weg, damit man rechnen kann. Ein gutes Modell sagt Messwerte im Rahmen der Unsicherheit voraus. Passt es nicht mehr, wird es verbessert.

[[Klick]]

Deshalb liefert ein kühler, klarer Apriltag oft mehr als ein heißer Julitag zur selben Uhrzeit.""")
A('Übung 2', [
 tab('ertrag', 'Was bringt das Dach?', 'Rechne mit 1000 kWh je kW im Jahr bei bester Ausrichtung.', [['Dach', 'Leistung', 'Ertrag im Jahr in kWh'], ['Süden', '6 kW', '?6000'], ['Osten (80 %)', '5 kW', '?4000'], ['senkrecht nach Süden (70 %)', '1 kW', '?700']], 'Zuerst mal 1000, dann den Prozentsatz nehmen.', '6000 kWh, 0,8 · 5000 = 4000 kWh, 0,7 · 1000 = 700 kWh.'),
 mc('osten', 'Ost und West', 'Auf einem Büro liegen die Module zur Hälfte nach Osten und zur Hälfte nach Westen. Im Jahr bringt das weniger als Süden. Warum kann es trotzdem klug sein?', ['Der Strom kommt gleichmäßiger über den Tag verteilt, auch am Morgen und am Nachmittag.', 'Im Osten ist die Sonne stärker.', 'Die Module werden dort nicht schmutzig.', 'Es ist nie klug.'], ['Die Sonne ist überall gleich stark, nur der Winkel ist anders.', 'Schmutz trifft alle Dächer.', 'Entscheidend ist auch, wann man den Strom braucht.'], 'Wann arbeitet das Büro?', 'Man verbraucht mehr Strom selbst, statt mittags einen hohen Überschuss ins Netz zu schicken.'),
])
T('Selbst messen', """**Ihr braucht:** ein kleines Solarmodul, ein Multimeter, eine Lampe oder die Sonne, ein Geodreieck.

| | So geht ihr vor |
| 1 | Modul an das Multimeter anschließen, Kurzschlussstrom messen (Bereich A oder mA). |
| 2 | Winkel 0°, 30°, 60°, 90° einstellen, jeweils **fünfmal** messen. |
| 3 | Mittelwert und größte Abweichung berechnen. |
| 4 | Mit dem Modell vergleichen: bei 60° die Hälfte von 0°. |

[[Klick]]

Warum darf die Lampe dabei nicht näher rücken? [[+]] Sonst ändern sich zwei Dinge gleichzeitig: Winkel und Helligkeit. Dann weiß man nicht, woran es liegt.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Solarzelle | Licht macht Elektronen frei, Gleichstrom |
> | bester Winkel | Licht trifft senkrecht auf |
> | messen | mehrmals, Mittelwert ± größte Abweichung |
> | Modell | vereinfacht, wird an Messungen geprüft |
> | Daumenregel | 1 kW bringt rund 1000 kWh im Jahr |

**Rückblick:** B gewinnt im ganzen Jahr. Wann wäre C besser? [[+]] Im Winter: Die Sonne steht tief, und Schnee bleibt nicht liegen.""")
A('Selbsttest', [
 mc('st', 'Abends', 'Warum liefert ein flaches Modul am Abend fast nichts, obwohl die Sonne noch scheint?', ['Das Licht trifft sehr schräg auf, und es hat einen langen Weg durch die Luft hinter sich.', 'Das Modul ist müde und muss abkühlen.', 'Abends ist das Licht kein richtiges Licht mehr.', 'Abends ist die Erde weiter von der Sonne weg.'], ['Kühle Module arbeiten sogar besser.', 'Rotes Licht ist auch Licht und macht Elektronen frei.', 'Der Abstand ändert sich an einem Tag praktisch nicht.'], 'Denk an den Winkel.', 'Schräger Einfall: weniger Licht je Quadratmeter. Dazu schluckt und streut die Luft mehr.'),
 mc('st-mess', 'Zwei Gruppen', 'Gruppe 1 misst (50 ± 2) mA, Gruppe 2 misst (53 ± 3) mA. Was kann man sagen?', ['Die Ergebnisse sind vereinbar, die Bereiche überlappen.', 'Gruppe 2 hat falsch gemessen.', 'Der wahre Wert ist sicher 51,5 mA.', 'Man kann gar nichts sagen.'], ['Dafür gibt es keinen Hinweis.', 'Sicher ist das nicht, es gibt nur einen wahrscheinlichen Bereich.', 'Doch: Man kann die Bereiche vergleichen.'], 'Schreib beide Bereiche auf.', '48 bis 52 mA und 50 bis 56 mA überlappen zwischen 50 und 52 mA.'),
])
PF('Photovoltaik: messen und modellieren', 'Wie ein Solarmodul arbeitet, welcher Winkel am meisten bringt, Messwerte mit Unsicherheit angeben und ein Modell prüfen.')
PK([
 lue('pk-zelle', 'So arbeitet die Solarzelle', 'Trifft {{Licht|Wärme|Wind}} auf das Silizium, werden {{Elektronen|Protonen|Neutronen}} frei. Es entsteht {{Gleichspannung|Wechselspannung}}, die der {{Wechselrichter|Generator|Transformator}} für das Hausnetz umwandelt.', 'Wärme allein reicht nicht.', 'Licht macht Elektronen frei, es entsteht Gleichspannung, der Wechselrichter macht Wechselspannung daraus.'),
 tab('pk-reihe', 'Zellen hintereinander', 'Jede Zelle liefert 0,6 V.', [['Zellen in Serie', 'Spannung in V'], ['1', '0,6'], ['10', '?6'], ['60', '?36'], ['?100', '60']], 'In Serie addieren sich die Spannungen.', '10 · 0,6 = 6 V, 60 · 0,6 = 36 V, 60 : 0,6 = 100 Zellen.'),
 tab('pk-auswertung', 'Messung bei 60°', 'Vier Messwerte in mA: 41, 39, 43, 37. Bei 0° waren es 82 mA.', [['', 'Wert in mA'], ['Mittelwert', '?40'], ['größte Abweichung', '?3'], ['Vorhersage des Modells (halb so viel wie bei 0°)', '?41']], 'Mittelwert: Summe 160 durch 4.', 'Mittel 40 mA, größte Abweichung 3 mA. Das Modell sagt 41 mA, das liegt im Bereich 37 bis 43 mA: Es passt.', gen=[.4, .2, .4]),
 mc('pk-hitze', 'Hitzetag', 'Ein Modul liefert bei 25 °C 400 W. In der Julihitze wird es 65 °C heiß. Je 10 °C mehr fällt die Leistung um rund 4 %. Was ist zu erwarten?', ['rund 340 W', 'rund 400 W', 'rund 460 W', 'rund 240 W'], ['40 °C mehr machen etwas aus.', 'Wärmer heißt hier weniger, nicht mehr.', 'Das wären 40 % weniger. Gerechnet sind es viermal 4 %.'], '40 °C mehr: viermal 4 %.', '16 % von 400 W sind 64 W, es bleiben rund 336 W, also etwa 340 W.'),
 mc('pk-fehlerart', 'Immer zu wenig', 'Das Messgerät zeigt bei jeder Messung 3 W zu wenig. Hilft öfter messen?', ['Nein, alle Werte sind gleich verschoben, auch der Mittelwert. Man muss das Gerät prüfen.', 'Ja, nach 100 Messungen ist der Fehler weg.', 'Ja, wenn man den größten Wert nimmt.', 'Nein, aber das ist egal, weil 3 W immer wenig sind.'], ['Nur zufällige Abweichungen mitteln sich heraus.', 'Auch der größte Wert ist um 3 W zu klein.', 'Bei einem kleinen Modul mit 10 W wären 3 W sehr viel.'], 'Gehen die Abweichungen in beide Richtungen?', 'Das ist ein systematischer Fehler. Er bleibt beim Mitteln erhalten.'),
 mc('pk-balkon', 'Balkonkraftwerk', 'Ein Balkonmodul (0,8 kW) kostet 400 € und bringt 560 kWh im Jahr. Lea braucht davon die Hälfte selbst und spart je kWh 0,25 €. Nach wie vielen Jahren hat es sich ungefähr bezahlt gemacht?', ['nach knapp 6 Jahren', 'nach knapp 3 Jahren', 'nach 1 Jahr', 'nie'], ['Dann müsste sie alles selbst verbrauchen.', 'Im Jahr spart sie nur rund 70 €.', '400 € : 70 € im Jahr ist endlich.'], 'Zuerst: Wie viel spart sie in einem Jahr?', '280 kWh · 0,25 € = 70 € im Jahr. 400 : 70 ergibt rund 5,7 Jahre. Mehr Eigenverbrauch verkürzt die Zeit.'),
])

# ===================================================================================================================== mobil
B.neu('mobil')
T('Was bewegt uns?', """**Ein Auto wiegt 1500 kg, der Mensch darin 75 kg. Welcher Teil der Energie im Benzin bewegt wirklich den Menschen?** Was glaubst du?

| | Meine Schätzung |
| A | rund 90 % |
| B | rund 50 % |
| C | rund 10 % |
| D | rund 1 % |

[[Klick]]

Von 100 J im Benzin kommen rund 25 J an den Rädern an. Davon entfällt auf den Menschen nur ein Zwanzigstel: **rund 1 J**. Antwort D.""")
T('Wogegen man anfährt', """**Warum braucht ein Auto überhaupt Energie, wenn es mit gleichem Tempo dahinfährt?** Dreh am Tempo.

[[Animation pofahr]]

[[Klick]]

| Tempo | Rollen | Luft | zusammen je 100 km |
| 50 km/h | 5 kWh | [[+]] 2 kWh | [[+]] 7 kWh |
| 100 km/h | 5 kWh | [[+]] 8 kWh | [[+]] 13 kWh |
| 130 km/h | 5 kWh | [[+]] 14 kWh | [[+]] 19 kWh |

[[Klick]]

> **Luftwiderstand:** doppeltes Tempo, **vierfache** Kraft. Ab etwa 80 km/h bremst die Luft mehr als die Reifen.

Was hilft also? [[+]] Langsamer fahren, windschnittig bauen, kleinere Stirnfläche. Die Masse zählt vor allem beim Anfahren und bergauf.""")
T('Zwei Motoren im Vergleich', """**Gleich viel Energie an den Rädern. Wie viel muss man tanken oder laden?**

[[Klick]]

[[Bild po-motoren]]

| | Benzinmotor | Elektromotor |
| von 100 J an die Räder | [[+]] rund 25 J | [[+]] rund 80 J |
| Rest | [[+]] heißes Abgas, heißer Kühler | [[+]] Laden, Akku, Motor |
| beim Bremsen | [[+]] Bremsen werden heiß | [[+]] Motor lädt den Akku |

[[Klick]]

**Zahlenbeispiel:** An die Räder sollen 15 kWh.

~ E_Benzin = [[15 kWh | 0,25]] [[+]] = 60 kWh
~ E_Strom = [[15 kWh | 0,8]] [[+]] ≈ 19 kWh

60 kWh stecken in rund 7 Litern Benzin.""")
A('Übung 1', [
 tab('luft', 'Auf der Autobahn', 'Die Luft kostet bei 50 km/h rund 2 kWh auf 100 km.', [['Tempo', 'Faktor', 'Luft in kWh je 100 km'], ['50 km/h', '1', '2'], ['100 km/h', '?4', '?8'], ['150 km/h', '?9', '?18']], 'Doppeltes Tempo: 2 · 2. Dreifaches: 3 · 3.', 'Faktor 4 und 9, also 8 kWh und 18 kWh.', fe={0: [['2', 'Das Tempo verdoppelt sich, die Kraft vervierfacht sich.']], 2: [['3', 'Quadratisch: 3 · 3.']]}),
 mc('stau', 'Stop and go', 'In der Stadt braucht ein Benzinauto oft mehr als am Land bei 80 km/h, ein E-Auto weniger. Warum?', ['Das E-Auto gewinnt beim Bremsen einen Teil der Bewegungsenergie zurück, beim Benzinauto werden nur die Bremsen heiß.', 'E-Autos sind leichter.', 'In der Stadt ist die Luft dicker.', 'Benzin verbrennt in der Stadt schlechter.'], ['Sie sind durch den Akku meist schwerer.', 'Die Luftdichte ist praktisch gleich.', 'Entscheidend ist, was beim Bremsen geschieht.'], 'Was passiert bei jeder roten Ampel?', 'Rückgewinnung (Rekuperation): Der Motor arbeitet beim Bremsen als Generator.'),
])
T('Was kommt hinten heraus?', """**Wie viel Treibhausgas verursacht eine Person auf 1 km?** Schätz die Reihenfolge.

[[Klick]]

| Verkehrsmittel | g CO₂ je Person und km |
| Flugzeug, Kurzstrecke | [[+]] 236 |
| Auto im Durchschnitt | [[+]] 137 |
| Linienbus | [[+]] 40 |
| Elektroauto (Strommix) | [[+]] rund 25 |
| Bahn in Österreich | [[+]] 3 |
| Rad, zu Fuß | [[+]] fast 0 |

Quelle: Umweltbundesamt, Daten für 2024, mit Herstellung von Treibstoff und Strom, **ohne Bau der Fahrzeuge**.

[[Klick]]

Im Durchschnitt sitzen in einem Auto nur **1,1 Personen**. Was passiert mit dem Wert, wenn vier mitfahren? [[+]] Er sinkt auf rund ein Viertel.""")
T('Und der Akku?', """**„Die Herstellung der Batterie ist so schmutzig, dass E-Autos schlechter sind.“ Stimmt das?** Rechnen wir nach.

| g CO₂ je km | Benzinauto | E-Auto |
| Herstellung des Autos | 62 | 79 |
| Fahren samt Treibstoff oder Strom | 190 | 29 |
| zusammen | [[+]] 252 | [[+]] 108 |

Quelle: Umweltbundesamt, Österreich 2024, je gefahrenem Kilometer über die Lebensdauer.

[[Klick]]

Der Satz hat einen wahren Kern: [[+]] Die Herstellung verursacht beim E-Auto mehr CO₂.

Die Folgerung ist trotzdem falsch: [[+]] Über die Lebensdauer ist es weniger als die Hälfte.

[[Klick]]

> **Ein Argument prüfen:**
> | | Frage |
> | 1 | Stimmt die Tatsache? |
> | 2 | Woher kommt die Zahl, und was ist mitgerechnet? |
> | 3 | Folgt der Schluss wirklich daraus? |
> | 4 | Was wurde weggelassen? |""")
A('Übung 2', [
 ein('argu', 'Gut begründet?', 'Jemand ist gegen Tempo 100 auf der Autobahn, jemand anderer dafür. Sortiere die Sätze.', ['überprüfbare Tatsache', 'Wertung oder Meinung', 'falsche Tatsache'], [['Bei 130 km/h ist der Luftwiderstand fast 1,7-mal so groß wie bei 100 km/h.', 'überprüfbare Tatsache'], ['Zeit ist wichtiger als Klimaschutz.', 'Wertung oder Meinung'], ['Für 50 km braucht man bei 100 km/h rund 7 Minuten länger.', 'überprüfbare Tatsache'], ['Schnell fahren gehört zur Freiheit.', 'Wertung oder Meinung'], ['Ab 100 km/h spielt das Tempo beim Verbrauch keine Rolle mehr.', 'falsche Tatsache'], ['Langsamer fahren braucht mehr Energie, weil man länger unterwegs ist.', 'falsche Tatsache']], 'Kann man es messen oder nachrechnen?', 'Messbar: Luftwiderstand, Zeitunterschied. Wertungen: Zeit wichtiger, Freiheit. Falsch: Der Verbrauch steigt mit dem Tempo stark an.'),
 tab('reise', 'Linz nach Wien', 'Die Strecke ist rund 190 km lang, rechne mit 200 km. Nimm die Werte je Person und km aus der Tabelle.', [['', 'g je km', 'kg CO₂ je Person'], ['Auto allein', '137', '?27,4'], ['Linienbus', '40', '?8'], ['Bahn', '3', '?0,6']], 'Mal 200, dann durch 1000.', '27 400 g = 27,4 kg, 8 kg, 0,6 kg. Die Bahn verursacht rund ein Fünfundvierzigstel.'),
])
T('Stellung nehmen', """**Deine Gemeinde hat 100 000 € für bessere Mobilität.** Was bringt am meisten?

| | Vorschlag |
| A | fünf Ladestationen für E-Autos |
| B | ein Abendbus zum Bahnhof, ein Jahr lang |
| C | ein sicherer Radweg zur Schule |
| D | Zuschuss für neue, sparsame Autos |

[[Klick]]

Reihe die Vorschläge. Begründe Platz 1 mit einer **Zahl** aus diesem Lernpfad und antworte auf das stärkste **Gegenargument**. Bedenke auch: Wer kann sich was leisten, wer hat kein Auto?""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Energie beim Fahren | gegen Rollwiderstand und Luftwiderstand |
> | Luftwiderstand | doppeltes Tempo, vierfache Kraft |
> | Motor | Benzin rund 25 %, Elektro rund 80 % an die Räder |
> | je Person | Bahn und Rad weit vorne, Besetzung zählt |
> | Argument prüfen | Tatsache, Quelle, Schluss, Weggelassenes |

**Rückblick:** Warum bewegt ein Auto vor allem sich selbst? [[+]] Es ist zwanzigmal so schwer wie der Mensch darin.""")
A('Selbsttest', [
 mc('st', 'Dachbox', 'Eine Dachbox bleibt das ganze Jahr leer am Auto. Wann schadet das am meisten?', ['bei schnellen Autobahnfahrten, weil die Stirnfläche größer ist', 'im Stau', 'beim Parken', 'bei Fahrten mit 30 km/h im Ort'], ['Im Stau ist der Luftwiderstand klein.', 'Da wirkt gar kein Luftwiderstand.', 'Bei 30 km/h spielt die Luft kaum eine Rolle.'], 'Womit wächst der Luftwiderstand?', 'Der Luftwiderstand wächst mit der Stirnfläche und mit dem Quadrat des Tempos.'),
 mc('st-schluss', 'Logik', '„Ein E-Auto braucht bei der Herstellung mehr CO₂, also ist es schlechter fürs Klima.“ Was fehlt?', ['der Vergleich über die ganze Lebensdauer, samt Fahren', 'die Farbe des Autos', 'nichts, der Schluss stimmt', 'der Preis der Batterie'], ['Sie hat mit dem Klima nichts zu tun.', 'Die Tatsache stimmt, der Schluss folgt aber nicht daraus.', 'Der Preis sagt nichts über CO₂.'], 'Was kommt nach der Herstellung?', 'Beim Fahren spart das E-Auto viel mehr ein, als die Herstellung zusätzlich kostet.'),
])
PF('Nachhaltige Mobilität', 'Wohin die Energie beim Fahren geht, Benzin und Strom im Vergleich, CO₂ je Person und Kilometer und wie man Argumente prüft.')
PK([
 zu('pk-hilft', 'Was hilft wogegen?', 'Ordne zu.', [['Stromlinienform', 'Luftwiderstand'], ['richtiger Reifendruck', 'Rollwiderstand'], ['weniger Gepäck', 'Energie beim Anfahren und bergauf'], ['Rückgewinnung', 'Energieverlust beim Bremsen']], 'Was wird dadurch kleiner?', 'Form: Luft. Reifendruck: Rollen. Masse: Beschleunigen und Bergfahren. Rückgewinnung: Bremsen.'),
 re('pk-laden', 'Wie weit?', 'Ein E-Auto hat {E} kWh im Akku und braucht 16 kWh auf 100 km. Wie weit kommt es?', {'E': [32, 48, 64, 80]}, 'E/16*100000', 'm', 'Wie oft passen 16 kWh in {E} kWh?', '{E} : 16 = {=E/16}, also {=E/16} · 100 km = {=ERG} km.', [['E*16*1000', 'Teilen, nicht malnehmen.']], ziel='km'),
 tab('pk-mitfahren', 'Fahrgemeinschaft', 'Ein Auto verursacht 150 g CO₂ je km. Wie viel ist das je Person?', [['Personen im Auto', 'g je Person und km'], ['1', '?150'], ['2', '?75'], ['5', '?30']], 'Durch die Zahl der Personen teilen.', '150, 75 und 30 g. Zu fünft ist das Auto besser als ein schwach besetzter Bus.'),
 mc('pk-wasserstoff', 'Wasserstoff im Auto', 'Aus 100 kWh Ökostrom kommen über Wasserstoff und Brennstoffzelle rund 30 kWh an die Räder, über einen Akku rund 75 kWh. Was folgt daraus?', ['Für dieselbe Strecke braucht man mit Wasserstoff mehr als doppelt so viel Strom.', 'Wasserstoff ist eine unerschöpfliche Energiequelle.', 'Beide Wege sind gleich gut.', 'Wasserstoff ist nirgends sinnvoll.'], ['Wasserstoff muss man erst mit Energie herstellen, er ist ein Speicher.', '30 und 75 sind nicht gleich.', 'Für Stahlwerke, Schiffe oder lange Speicherung kann er sinnvoll sein.'], 'Vergleiche 75 und 30.', '75 : 30 = 2,5. Darum setzt man Wasserstoff dort ein, wo Akkus nicht gehen.'),
 mc('pk-quelle', 'Zahl ohne Quelle', 'Auf einem Plakat steht: „Dieses Auto fährt mit 0 g CO₂!“ Was fragst du zuerst?', ['Was ist mitgerechnet: nur der Auspuff oder auch Strom und Herstellung?', 'Welche Farben gibt es?', 'Wer hat das Plakat gedruckt?', 'Ob CO₂ giftig ist.'], ['Das hilft beim Prüfen nicht.', 'Der Absender ist wichtig, aber die Druckerei nicht.', 'Für die Zahl spielt das keine Rolle.'], 'Wo endet die Rechnung?', 'Am Auspuff stimmt 0 g. Mit Strom und Herstellung sind es in Österreich rund 108 g je km.'),
 mc('pk-rebound', 'Sparsam und trotzdem mehr', 'Motoren wurden in 30 Jahren viel sparsamer, der Verbrauch des Autoverkehrs sank aber kaum. Welche Erklärung ist plausibel?', ['Autos wurden größer und schwerer, und es wird mehr gefahren.', 'Benzin enthält heute weniger Energie.', 'Die Erdanziehung ist gestiegen.', 'Sparsame Motoren gibt es nur im Labor.'], ['Der Energiegehalt ist fast gleich geblieben.', 'Die ist konstant.', 'Sie fahren überall auf den Straßen.'], 'Was hat sich außer dem Motor geändert?', 'So ein Effekt heißt Rebound: Die Ersparnis wird durch mehr Nutzung oder größere Geräte aufgefressen.'),
])
