"""Leichtere Fassungen, 3. Klasse (3.1 bis 3.14). Bauweise: physik_leicht_lib.py"""
from physik_leicht_lib import LL, W, mc, tb, lu, ei, zu

SATZ = 'So kannst du beginnen: „Ich glaube …, weil …“\n\n'

LL(3, 'tempo', 'te', {
 1: """**Auf dem Tacho steht 50 km/h. Das Auto fährt aber erst seit zwei Minuten. Kann das stimmen?**

| | Ich glaube |
| A | Nein. Man muss dafür eine ganze Stunde fahren. |
| B | Nein. In zwei Minuten kommt man nur 2 km weit. |
| C | Ja. In einer ganzen Stunde wären es 50 km. |
| D | Ja, aber nur, wenn es bergab geht. |

""" + SATZ + W('das Tempo', 'wie schnell etwas ist', 'der Weg', 'wie weit man kommt', 'steil', 'geht stark nach oben', 'waagrecht', 'liegt flach wie ein Tisch'),
 2: """**Mia sitzt im fahrenden Zug und liest. Bewegt sie sich?** Stimmt zuerst ab.

[[Animation zugblick]]

[[Klick]]

| Wer schaut? | Bewegt sich Mia? |
| ihr Sitz­nachbar | [[+]] nein |
| Tom am Bahnsteig | [[+]] ja |

[[Klick]]

> Ob sich etwas bewegt, hängt davon ab, **womit man vergleicht**. Meistens ist das der **Boden**.""",
 3: """**Mia, ein Rad, ein Auto und ein Gepard starten gleichzeitig.** Wer ist nach 3 Sekunden am weitesten?

[[Animation purennen]]

[[Klick]]

| | in 3 s | in 1 s |
| Mia | 3 m | [[+]] 1 m |
| Rad | 15 m | [[+]] 5 m |
| Auto | 42 m | [[+]] 14 m |
| Gepard | 90 m | [[+]] 30 m |

[[Klick]]

> Wer schneller ist, schafft **mehr Weg in derselben Zeit**.
> ~ Tempo = [[Weg | Zeit]]""",
 4: """**Wie schnell gehst du?** Ihr braucht ein Maßband, Kreide und eine Stoppuhr.

| | So geht es |
| 1 | Messt 10 m ab. Macht zwei Striche mit Kreide. |
| 2 | Eine Person geht. Eine stoppt. Eine schreibt. |
| 3 | Dann noch einmal: laufen statt gehen. |

[[Klick]]

| | Weg | Zeit |
| gehen | 10 m | |
| laufen | 10 m | |

[[Klick]]

**Beispiel:** Tom braucht 10 s.

~ Tempo = [[10 m | 10 s]] [[+]] = 1 m/s

[[Klick]]

Sprich so: „Ich schaffe … Meter in jeder Sekunde.“""",
 5: """**Mia geht 1 m in jeder Sekunde. Wie weit kommt sie in einer Stunde?** Schätz zuerst.

[[Animation kmh]]

[[Klick]]

> ~ 1 m/s = 3,6 km/h

[[Klick]]

| | m/s | km/h |
| gehen | 1 | [[+]] 3,6 |
| Rad fahren | 5 | [[+]] 18 |
| sehr schnell laufen | 10 | [[+]] 36 |""",
 7: """**Mia fährt immer gleich schnell. Wie sieht das im Diagramm aus?** Zeig es mit dem Finger in der Luft.

[[Animation gleichst]]

[[Klick]]

| Die Linie ist | Das heißt |
| gerade | [[+]] immer gleich schnell |
| steil | [[+]] schnell |
| flach | [[+]] langsam |
| waagrecht | [[+]] Es steht. |

[[Klick]]

> Im **Weg-Zeit-Diagramm** steht nach rechts die Zeit und nach oben der Weg.
> Je **steiler** die Linie, desto **schneller**.""",
 8: """**Jedes Diagramm erzählt eine Geschichte.** Entscheide zuerst, dann drück.

[[Animation pugesch]]

[[Klick]]

**Jetzt du:** Zeichne deinen Schulweg als Linie. Schreib dazu: „Hier gehe ich.“ „Hier warte ich.“ „Hier fahre ich.“""",
 10: """> | Begriff | Merke |
> | Bewegung | immer im Vergleich zu etwas |
> | Tempo | Weg durch Zeit |
> | Einheiten | 1 m/s = 3,6 km/h |
> | Diagramm | steil = schnell, waagrecht = steht |

**Rückblick:** Am Anfang war C richtig. Der Tacho zeigt, wie schnell das Auto **jetzt** ist. Ergänze: „10 m/s heißt: … Meter in jeder …“""",
}, {
 'st-tacho-mc': mc('Der Tacho', 'Der Tacho zeigt 30 km/h. Was heißt das?', ['Fährt das Auto so weiter, schafft es 30 km in einer Stunde.', 'Das Auto ist schon 30 km gefahren.', 'Das Auto fährt seit 30 Minuten.'], ['Das zeigt der Kilometerzähler, nicht der Tacho.', 'Der Tacho misst keine Zeit.'], 'km/h heißt: Kilometer in einer Stunde.', '30 km/h heißt 30 km in einer Stunde.'),
 'pk-schnecke-tab': tb('Die Schnecke', 'Eine Schnecke kriecht 6 cm in einer Minute.', [['Zeit', 'Weg in cm'], ['1 min', '6'], ['2 min', '?12'], ['10 min', '?60']], 'In 2 Minuten kommt sie doppelt so weit.', '2 · 6 = 12 und 10 · 6 = 60.'),
}, """**Darauf achten:** Mit dem Finger mitfahren: Steigt die Linie, bewegt sich jemand. Liegt sie flach, steht jemand. Das hilft mehr als jede Rechnung.""")

LL(3, 'darstellen', 'da', {
 1: """**Zwei Motorräder fahren aneinander vorbei. Beide Tachos zeigen 80 km/h. Haben sie dieselbe Geschwindigkeit?**

| | Ich glaube |
| A | Ja, beide Tachos zeigen dasselbe. |
| B | Nein, sie fahren in verschiedene Richtungen. |
| C | Das kommt auf die Farbe an. |
| D | Nein, das schwerere ist schneller. |

""" + SATZ + W('das Tempo', 'wie schnell', 'die Richtung', 'wohin', 'die Geschwindig­keit', 'wie schnell und wohin', 'die Spur', 'was hinten übrig bleibt, zum Beispiel Punkte'),
 2: """**Die Drohne bringt ein Paket zum roten Haus.** Wohin soll sie fliegen? Wie schnell?

[[Animation pudrohne]]

[[Klick]]

> **Tempo:** wie schnell
> **Geschwindigkeit:** wie schnell **und wohin**
> Man zeichnet einen **Pfeil**: Länge = Tempo, Spitze = Richtung.""",
 3: """**Die Drohne macht jede Sekunde einen Punkt.** Was verraten die Punkte?

[[Animation pustrobo]]

[[Klick]]

| Der Abstand | Die Drohne fliegt |
| bleibt gleich | [[+]] gleich schnell |
| wird größer | [[+]] immer schneller |
| wird kleiner | [[+]] immer langsamer |""",
 4: """**Wird ein Ball auf einer Rampe schneller?** Macht selbst eine Punktspur.

| | So geht es |
| 1 | Eine Person klatscht jede Sekunde. |
| 2 | Bei jedem Klatschen: Macht einen Strich, wo der Ball ist. |
| 3 | Messt die Abstände. |

[[Klick]]

| | 1. Sekunde | 2. Sekunde | 3. Sekunde |
| Weg in cm | | | |

[[Klick]]

Ergänzt: „Die Abstände werden immer … Der Ball wird immer …“

[[Klick]]

Die Abstände werden immer **größer**. Der Ball wird immer **schneller**.""",
 6: """**Ein Spielzeugzug fährt im Kreis. Der Tacho zeigt immer dasselbe.** Schau auf die Pfeile.

[[Bild pu-da-kreis]]

[[Klick]]

| Die Pfeile | |
| Länge | [[+]] immer gleich |
| Richtung | [[+]] ändert sich |

[[Klick]]

> In einer Kurve ändert sich die **Geschwindigkeit**, auch wenn das **Tempo** gleich bleibt.""",
 8: """> | Begriff | Merke |
> | Tempo | wie schnell |
> | Geschwindig­keit | wie schnell und wohin |
> | Pfeil | Länge = Tempo, Spitze = Richtung |
> | Punktspur | großer Abstand = schnell |

**Rückblick:** Bei den Motorrädern war B richtig. Zeichne zwei gleich lange Pfeile: einen nach links, einen nach rechts.""",
}, {
 'st-wind-mc': mc('Der Pfeil', 'Ein Pfeil zeigt die Geschwindigkeit einer Drohne. Jetzt fliegt sie doppelt so schnell in dieselbe Richtung. Wie zeichnest du den Pfeil?', ['doppelt so lang, gleiche Richtung', 'gleich lang, andere Richtung', 'halb so lang, gleiche Richtung'], ['Die Richtung hat sich nicht geändert.', 'Ein kurzer Pfeil heißt langsam.'], 'Die Länge zeigt das Tempo.', 'Doppeltes Tempo heißt doppelt so langer Pfeil.'),
 'weg-tab': tb('Die Drohne macht Punkte', 'Eine Drohne fliegt jede Sekunde 5 m weit.', [['Zeit', 'Weg in m'], ['1 s', '5'], ['2 s', '?10'], ['3 s', '?15'], ['4 s', '?20']], 'In jeder Sekunde kommen 5 m dazu.', '5, 10, 15, 20: immer 5 m mehr.'),
}, """**Darauf achten:** „Tempo“ und „Geschwindigkeit“ bedeuten im Alltag dasselbe. In der Physik gehört zur Geschwindigkeit die Richtung. Immer mit der Hand zeigen lassen.""")

LL(3, 'aendern', 'ae', {
 1: """**Ein Ball rollt geradeaus. Du kickst ihn kurz genau von der Seite. Wie rollt er danach?**

| | Ich glaube |
| A | genau in die Richtung, in die ich kicke |
| B | schräg weiter |
| C | einen Bogen, dann wieder geradeaus wie vorher |
| D | gar nicht mehr |

Zeichne: den Ball, den Kick und die Spur danach.

""" + W('der Stoß', 'ein kurzer Schubs', 'die Kraft', 'zieht oder drückt', 'die Masse', 'wie viel Kilogramm etwas hat', 'die Zusatz­geschwindigkeit', 'das Tempo, das dazukommt'),
 2: """**Lasst eine Murmel über den Tisch rollen. Blast sie mit einem Strohhalm von der Seite an.**

| | So geht es |
| 1 | Eine Person rollt die Murmel. |
| 2 | Die andere bläst von der Seite. |
| 3 | Wohin rollt die Murmel? Fangt sie mit einer Schachtel. |

[[Klick]]

Was passiert, wenn ihr stärker blast?

[[Klick]]

Die Murmel wird stärker abgelenkt.""",
 3: """**Ein Stoß von der Seite, von hinten oder von vorne.** Zeig zuerst mit dem Finger, wie die Kugel weiterrollt.

[[Animation pustoss]]

[[Klick]]

| Der Stoß kommt | Die Kugel wird |
| von hinten | [[+]] schneller |
| von vorne | [[+]] langsamer |
| von der Seite | [[+]] abgelenkt |

[[Klick]]

> ~ alte Geschwindigkeit + Zusatzgeschwindigkeit = neue Geschwindigkeit
> Ohne Kraft bleibt alles **gleich**: gleiches Tempo, gleiche Richtung.""",
 5: """**Mia schiebt einen Einkaufswagen an.** Wann wird er schnell? Ändert immer nur einen Regler.

[[Animation puwagen]]

[[Klick]]

| Mia schiebt | Der Wagen wird |
| stärker | [[+]] schneller |
| länger | [[+]] schneller |
| einen vollen Wagen | [[+]] nicht so schnell |

[[Klick]]

> Stark und lang schieben bringt viel. Ein voller Wagen ist schwerer in Fahrt zu bringen und **schwerer zu bremsen**.""",
 6: """**Warum ist das so?** Überlegt zu zweit, dann deckt auf.

| | [[?]] Darum |
| Ein Lkw braucht lange zum Bremsen. | [[?]] Er hat viel Masse. |
| Beim Werfen holt man weit aus. | [[?]] Die Kraft wirkt länger. |
| Auf Eis kommt man nicht um die Kurve. | [[?]] Die Kraft von der Seite fehlt. |""",
 8: """> | Begriff | Merke |
> | ohne Kraft | nichts ändert sich |
> | mit Kraft | neue Geschwindigkeit = alte + Zusatz |
> | mehr Kraft, mehr Zeit | größere Änderung |
> | mehr Masse | kleinere Änderung |

**Rückblick:** Beim Kick war B richtig. Der Ball rollt noch geradeaus, und der Kick kommt dazu. Vergleiche mit deiner Zeichnung.""",
}, {
 'st-helm-mc': mc('Der volle Wagen', 'Du schiebst zwei Einkaufswagen gleich stark und gleich lang. Einer ist leer, einer ist voll. Was passiert?', ['Der leere Wagen wird schneller.', 'Der volle Wagen wird schneller.', 'Beide werden gleich schnell.'], ['Denk an den vollen Wagen im Geschäft: Er kommt schwer in Fahrt.', 'Die Masse spielt auch eine Rolle.'], 'Mehr Masse heißt kleinere Änderung.', 'Der volle Wagen hat mehr Masse und wird weniger schnell.'),
 'wagen-tab': tb('Der Schub', 'Ein leerer Wagen wird durch einen Schub 2 m/s schnell. Wie schnell wird er hier?', [['Was ist anders?', 'm/s'], ['gleicher Schub', '2'], ['doppelte Kraft', '?4'], ['dreimal so lang', '?6']], 'Doppelte Kraft, doppeltes Tempo.', '2 · 2 = 4 und 3 · 2 = 6.'),
 'pk-sonde-mc': mc('Gegenwind', 'Du fährst mit dem Rad. Der Wind kommt genau von vorne. Was macht diese Kraft?', ['Sie macht dich langsamer.', 'Sie macht dich schneller.', 'Sie dreht dich um die Kurve.'], ['Das macht der Wind von hinten.', 'Dafür müsste er von der Seite kommen.'], 'Eine Kraft von vorne bremst.', 'Von vorne heißt: langsamer.'),
}, """**Darauf achten:** Viele glauben, der Ball vergisst beim Kick seine alte Bewegung. Die Murmel zeigt das Gegenteil, darum zuerst probieren und erst dann reden.""")

LL(3, 'kraefte', 'kr', {
 1: """**Eine Astronautin hat auf der Erde 60 kg. Was ändert sich auf dem Mond?**

| | Ich glaube |
| A | Sie hat weniger Masse. |
| B | Ihre Masse bleibt gleich, aber sie wird schwächer angezogen. |
| C | Es ändert sich nichts. |
| D | Sie schwebt. |

""" + SATZ + W('die Masse', 'wie viel Stoff da ist, in Kilogramm', 'die Gewichts­kraft', 'wie stark man angezogen wird, in Newton', 'dehnen', 'lang ziehen', 'rau', 'nicht glatt, wie Sandpapier'),
 2: """**Kräfte sieht man nicht. Man sieht nur, was sie machen.** Sechs Bilder, rate mit.

[[Animation pukraftquiz]]

[[Klick]]

| Kraft | Beispiel |
| Gewichtskraft | [[+]] Der Apfel fällt. |
| Reibung | [[+]] Die Bremse bremst. |
| Federkraft | [[+]] Der Gummiring zieht. |
| Magnetkraft | [[+]] Der Magnet hält am Kühlschrank. |
| elektrische Kraft | [[+]] Der geriebene Ballon klebt an der Wand. |
| Auftrieb | [[+]] Der Ball schwimmt. |""",
 3: """**Häng Schokolade an die Feder.** Wie lang wird sie bei vier Tafeln? Schätz zuerst.

[[Animation pufeder]]

[[Klick]]

> Kräfte misst man in **Newton** (N).
> 100 g zieht die Erde mit **1 N** an, 1 kg mit **10 N**.

[[Klick]]

| 600 g Schokolade | Erde | Mond |
| Masse | 600 g | [[+]] 600 g |
| Gewichtskraft | 6 N | [[+]] 1 N |

[[Klick]]

> Die **Masse** ist überall gleich.
> Die **Gewichtskraft** ist auf dem Mond kleiner.""",
 4: """**Baut eine Waage aus einem Gummiring, einem Becher und einem Lineal.**

| | So geht es |
| 1 | Hängt den Becher mit einer Schnur an den Gummiring. |
| 2 | Haltet das Lineal daneben. Wo ist der Rand vom Becher? |
| 3 | Legt Münzen hinein. Wie weit geht der Becher nach unten? |

[[Klick]]

| Münzen | 1 | 2 | 3 |
| Dehnung in mm | | | |

[[Klick]]

Ergänzt: „Je mehr Münzen, desto … der Gummiring.“""",
 6: """**Tom zieht eine Kiste über Eis, Holz und Teppich. Wo muss er am stärksten ziehen?**

[[Animation pureib]]

[[Klick]]

> Die Reibung ist größer, wenn die Flächen **rauer** sind und **stärker aneinandergedrückt** werden.

[[Klick]]

| Hier brauche ich | Reibung |
| Schuhsohle | [[+]] viel |
| Fahrradbremse | [[+]] viel |
| Schi auf Schnee | [[+]] wenig |
| Rutsche | [[+]] wenig |""",
 7: """**Stell dir vor: Ab morgen gibt es keine Reibung mehr.** Was passiert in der Früh?

[[Klick]]

| | [[?]] Ohne Reibung |
| Aufstehen | [[?]] Die Füße rutschen weg. |
| Schuhe binden | [[?]] Der Knoten geht auf. |
| Essen | [[?]] Das Brot rutscht aus der Hand. |
| Schreiben | [[?]] Der Bleistift schreibt nicht. |

[[Klick]]

Erfinde noch einen Satz: „Ohne Reibung …“""",
 9: """> | Begriff | Merke |
> | Kraft | ändert die Bewegung oder die Form |
> | Einheit | Newton (N), 100 g ziehen mit 1 N |
> | Masse | überall gleich, in kg |
> | Gewichtskraft | am Mond nur ein Sechstel |
> | Reibung | rau und fest gedrückt: groß |

**Rückblick:** Bei der Astronautin war B richtig. Ergänze: „Auf dem Mond ist die Masse …, aber die Gewichtskraft ist …“""",
}, {
 'pk-fair-mc': mc('Glatt oder rau?', 'Du ziehst dieselbe Kiste über drei Böden. Wo geht es am leichtesten?', ['auf Eis', 'auf dem Teppich', 'auf Asphalt'], ['Der Teppich ist rau und bremst.', 'Asphalt ist sehr rau.'], 'Glatt heißt wenig Reibung.', 'Eis ist glatt, die Reibung ist klein.'),
}, """**Darauf achten:** Im Alltag sagt man „Ich wiege 60 Kilo“. Das ist die Masse. Beides nebeneinander hinschreiben: kg für die Masse, N für die Kraft.""")

LL(3, 'gegenkraft', 'gk', {
 1: """**Zwei gleiche Boote, dazwischen ein Seil. Tom hält sein Ende nur fest. Mia zieht. Was passiert?**

| | Ich glaube |
| A | Nur Toms Boot bewegt sich. |
| B | Nur Mias Boot bewegt sich. |
| C | Beide Boote bewegen sich aufeinander zu. |
| D | Kein Boot bewegt sich. |

Spielt es zuerst mit den Händen nach.

""" + W('die Gegenkraft', 'die Kraft, die zurückwirkt', 'entgegen­gesetzt', 'genau in die andere Richtung', 'sich abstoßen', 'sich wegdrücken'),
 2: """**Jetzt ziehen sie wirklich.** Sag jedes Mal zuerst, was passiert.

[[Animation puboote]]

[[Klick]]

| Wer zieht? | Was passiert? |
| nur Mia | [[+]] Beide Boote bewegen sich. |
| nur Tom | [[+]] Beide Boote bewegen sich. |

[[Klick]]

> **Kräfte treten immer zu zweit auf.**
> Kraft und Gegenkraft sind **gleich groß** und zeigen in **entgegengesetzte Richtungen**.""",
 3: """**Hängt zwei Kraftmesser ineinander und zieht.** Zeigt einer mehr als der andere?

| Wer zieht? | linker Kraftmesser | rechter Kraftmesser |
| nur links | | |
| nur rechts | | |
| beide | | |

[[Klick]]

**Ergebnis:** Beide zeigen immer **dasselbe**.

[[Klick]]

**Ohne Kraftmesser:** Nehmt zwei gleiche Gummiringe. Beide werden gleich lang.""",
 5: """**Beim Schwimmen drückst du das Wasser nach hinten. Was macht das Wasser?** Fünf Bilder.

[[Animation pugegen]]

[[Klick]]

| | Das wird nach hinten gedrückt |
| gehen | [[+]] der Boden |
| schwimmen | [[+]] das Wasser |
| Rakete | [[+]] das Gas |

[[Klick]]

> Man drückt etwas **nach hinten**. Die Gegenkraft schiebt uns **nach vorne**.""",
 6: """**Ein Luftballon fährt an einer Schnur durch die Klasse.**

| | So geht es |
| 1 | Fädelt eine lange Schnur durch einen Strohhalm. Spannt die Schnur. |
| 2 | Blast einen Ballon auf und haltet ihn zu. |
| 3 | Klebt ihn an den Strohhalm. Loslassen! |

[[Klick]]

Ergänzt: „Der Ballon drückt die Luft nach … Die Luft drückt den Ballon nach …“

[[Klick]]

Der Ballon drückt die Luft nach **hinten**. Die Luft drückt den Ballon nach **vorne**.""",
 7: """**Mia zieht an Tom. Tom zieht gleich stark an Mia. Warum bleibt nicht alles stehen?**

[[Klick]]

| | Wer spürt die Kraft? |
| Mia zieht an Tom | [[+]] Tom |
| Tom zieht an Mia | [[+]] Mia |

[[Klick]]

> Kraft und Gegenkraft wirken auf **zwei verschiedene Körper**. Darum heben sie sich nicht auf.""",
 9: """> | Begriff | Merke |
> | Kraft und Gegenkraft | immer gleich groß, entgegengesetzt |
> | Sie wirken auf | zwei verschiedene Körper |
> | Antrieb | nach hinten drücken, nach vorne kommen |

**Rückblick:** Bei den Booten war C richtig. Zeig es mit einem Partner: Drückt die Handflächen gegeneinander. Wer spürt etwas?""",
}, {
 'st-lkw-mc': mc('Am Eis', 'Zwei gleich schwere Kinder stehen am Eis. Lea stößt Ben weg. Was passiert?', ['Beide gleiten weg.', 'Nur Ben gleitet weg.', 'Nur Lea gleitet weg.'], ['Ben drückt auch auf Lea zurück.', 'Lea drückt auch auf Ben.'], 'Kräfte treten immer zu zweit auf.', 'Auf beide wirkt gleich viel Kraft, darum gleiten beide weg.'),
 'pk-segel-mc': mc('Der Hund an der Leine', 'Ein Hund zieht mit 20 N an der Leine. Wie stark zieht die Leine am Hund?', ['mit 20 N', 'gar nicht', 'mit 10 N'], ['Der Hund spürt die Leine am Hals.', 'Kraft und Gegenkraft sind gleich groß.'], 'Kraft und Gegenkraft sind gleich groß.', 'Auch die Leine zieht mit 20 N.'),
}, """**Darauf achten:** „Wer zieht, der bewegt den anderen“ ist die häufigste Vorstellung. Mit zwei Rollbrettern und einem Seil sieht man sofort, dass sich beide bewegen.""")

LL(3, 'verkehr', 'vk', {
 1: """**Mit 30 km/h braucht ein Auto etwa 18 m, bis es steht. Wie viel braucht es mit 60 km/h?**

| | Ich glaube |
| A | auch ungefähr 18 m |
| B | ungefähr 25 m |
| C | ungefähr 36 m, das Doppelte |
| D | ungefähr 54 m, das Dreifache |

Geht eure Länge am Gang ab.

""" + W('reagieren', 'etwas sehen und dann handeln', 'der Reaktions­weg', 'So weit fährt man, bevor man bremst.', 'der Bremsweg', 'So weit fährt man beim Bremsen.', 'abgelenkt', 'Man denkt an etwas anderes.'),
 2: """**Ein Lineal fällt, du fängst es.** Je weniger Zentimeter, desto schneller bist du.

| | So geht es |
| 1 | Eine Person hält das Lineal oben. Deine Finger sind unten bei 0 cm. |
| 2 | Das Lineal fällt. Du fängst es. Lies ab! |
| 3 | Noch einmal: Zähl dabei laut 7, 14, 21, 28 … |

[[Klick]]

[[Animation pulineal]]

[[Klick]]

> Die **Reaktionszeit** ist die Zeit vom Sehen bis zum Handeln. Wer abgelenkt ist, reagiert **viel später**.""",
 3: """**Ein Ball rollt auf die Straße. Kann das Auto noch anhalten?** Sag zuerst, was passiert.

[[Animation puanhalt]]

[[Klick]]

> ~ Anhalteweg = Reaktionsweg + Bremsweg

[[Klick]]

| km/h | Reaktion | Bremsen | Summe |
| 30 | 9 m | 9 m | [[+]] 18 m |
| 60 | 18 m | 36 m | [[+]] 54 m |

[[Klick]]

> **Doppeltes Tempo:** doppelter Reaktionsweg, aber **vierfacher** Bremsweg.""",
 5: """**Was wird länger: der Reaktionsweg oder der Bremsweg?** Überleg zuerst.

| | [[?]] Länger wird |
| Blick aufs Handy | [[?]] der Reaktionsweg |
| sehr müde sein | [[?]] der Reaktionsweg |
| nasse Straße | [[?]] der Bremsweg |
| schneller fahren | [[?]] beide |

[[Klick]]

**Ausprobieren:** Ein Rad fährt 5 m in jeder Sekunde. Du schaust eine Sekunde aufs Handy. Geht die 5 m ab: So weit fährst du blind.""",
 6: """**Helm, Gurt und Knautschzone machen dasselbe: Das Bremsen dauert länger.** Warum hilft das?

[[Klick]]

Dauert das Bremsen länger, ist die **Kraft kleiner**.

[[Klick]]

**Versuch:** Lasst ein rohes Ei aus 1 m Höhe fallen.

| | Das Ei |
| auf den Boden (in einem Sackerl) | [[+]] zerbricht |
| in eine Schachtel mit Zeitungspapier | [[+]] bleibt meistens ganz |

[[Klick]]

> Ein Helm hilft nur, wenn er **fest sitzt** und der Riemen **zu** ist. Nach einem Sturz braucht man einen neuen.""",
 8: """> | Begriff | Merke |
> | Reaktionsweg | Gefahr gesehen, noch nicht gebremst |
> | Bremsweg | von der Bremse bis zum Stehen |
> | doppeltes Tempo | Bremsweg viermal so lang |
> | Ablenkung | Man reagiert viel später. |
> | Helm, Gurt | längeres Bremsen, kleinere Kraft |

**Rückblick:** Richtig war D. Erzähl es jemandem zu Hause: „Mit 60 km/h braucht ein Auto …“""",
}, {
 'st-zone-mc': mc('Der Helm', 'Warum ist in einem Helm weicher Schaumstoff?', ['Der Kopf bremst langsamer ab, die Kraft ist kleiner.', 'Der Kopf wird leichter.', 'Der Helm hält im Winter warm.'], ['Der Kopf bleibt gleich schwer.', 'Das ist nicht der Grund.'], 'Denk an das Ei in der Schachtel.', 'Der Schaumstoff drückt sich zusammen, das Bremsen dauert länger.'),
 'pk-dreissig-mc': mc('Tempo 30', 'Vor der Schule darf man nur 30 km/h fahren. Warum?', ['Das Auto kann viel früher anhalten.', 'Das Auto braucht dann keinen Strom.', 'Die Kinder gehen dann schneller.'], ['Es geht um die Sicherheit.', 'Die Kinder gehen gleich schnell.'], 'Vergleiche: 18 m und 54 m.', 'Mit weniger Tempo ist der Anhalteweg viel kürzer.'),
 'pk-tab': tb('Der Anhalteweg', 'Anhalteweg = Reaktionsweg + Bremsweg', [['km/h', 'Reaktion', 'Bremsen', 'Summe'], ['10', '3 m', '1 m', '4 m'], ['20', '6 m', '4 m', '?10 m'], ['40', '12 m', '16 m', '?28 m']], 'Zähl die beiden Wege zusammen.', '6 + 4 = 10 und 12 + 16 = 28.'),
}, """**Darauf achten:** Die Strecken wirklich abgehen lassen. 18 m und 54 m am Gang oder im Hof sagen mehr als jede Zahl. Wer selbst einen Unfall erlebt hat, muss nicht erzählen.""")

LL(3, 'magnete', 'mg', {
 1: """**Du brichst einen Stabmagneten in der Mitte auseinander. Was bekommst du?**

| | Ich glaube |
| A | ein Stück nur mit Nordpol, ein Stück nur mit Südpol |
| B | zwei kleinere Magnete, jeder mit Nordpol und Südpol |
| C | zwei Stücke Eisen, nicht mehr magnetisch |
| D | einen starken und einen schwachen Magneten |

""" + SATZ + W('der Pol', 'das Ende von einem Magneten', 'anziehen', 'Sie gehen zusammen.', 'abstoßen', 'Sie drücken sich weg.', 'der Kompass', 'eine Nadel, die nach Norden zeigt'),
 2: """**Was zieht ein Magnet an?** Schreib zuerst auf, was du glaubst.

[[Animation pumagnet]]

[[Klick]]

**Mit echten Sachen:** Testet zehn Dinge aus der Klasse. Macht zwei Haufen: „ja“ und „nein“.

[[Klick]]

> Magnete ziehen **Eisen** an (auch Nickel und Kobalt).
> Aluminium, Kupfer, Gold und Silber werden **nicht** angezogen.

[[Klick]]

**Achtung:** Starke Magnete nie zu Handys oder Bankomatkarten legen. Kleine Magnete nie in den Mund nehmen.""",
 3: """**Ein Magnet hat zwei Pole: Nord und Süd.** Was passiert, wenn zwei Magnete nahe zusammenkommen?

[[Animation pupole]]

[[Klick]]

| Pole | Was passiert? |
| Nord zu Süd | [[+]] anziehen |
| Nord zu Nord | [[+]] abstoßen |
| Süd zu Süd | [[+]] abstoßen |

[[Klick]]

> **Gleiche** Pole stoßen einander ab, **verschiedene** ziehen einander an.""",
 5: """**Ein Magnet wirkt, ohne etwas zu berühren.** Tipp ins Bild: Die Kompasse zeigen es.

[[Animation pufeld]]

[[Klick]]

**Zum Nachmachen:** Legt ein Blatt auf den Magneten. Streut Eisenspäne darauf. Klopft leicht.

[[Klick]]

> Rund um einen Magneten ist ein **Magnetfeld**. Es zeigt vom Nordpol zum Südpol.
> An den **Polen** ist es am stärksten.""",
 6: """**Warum zeigt eine Kompassnadel nach Norden?**

[[Bild pu-mg-erde]]

[[Klick]]

Auch die **Erde ist ein Magnet**. Die Nadel dreht sich so, wie es das Magnetfeld der Erde will.

[[Klick]]

Zeigt alle mit dem Arm: Wo ist bei uns Norden? Prüft es mit einem Kompass.""",
 7: """**Ein Nagel ist kein Magnet. Streichst du mit einem Magneten darüber, wird er einer.** Warum?

[[Animation nagelmagnet]]

[[Klick]]

Im Eisen sind sehr viele winzige Magnete.

| Die kleinen Magnete | Der Nagel ist |
| zeigen durcheinander | [[+]] kein Magnet |
| sind geordnet | [[+]] ein Magnet |

[[Klick]]

> **Eisen-Magnet-Modell:** Magnetisches Eisen besteht aus vielen kleinen, geordneten Magneten.
> Einen einzelnen Pol gibt es nicht.""",
 8: """**Macht selbst einen Magneten.** Ihr braucht ein Stück Eisendraht, einen Magneten, eine Zange und einen Kompass.

| | So geht es | Was sehe ich? |
| 1 | Streicht zwanzigmal in **dieselbe** Richtung über den Draht. | |
| 2 | Haltet den Draht an den Kompass. | |
| 3 | Zwickt den Draht durch. Prüft beide Stücke. | |

[[Klick]]

Ergänzt: „Nach dem Teilen haben wir … Magnete.“""",
 10: """> | Begriff | Merke |
> | angezogen wird | Eisen, Nickel, Kobalt |
> | Pole | gleiche stoßen ab, verschiedene ziehen an |
> | Magnetfeld | vom Nordpol zum Südpol |
> | Modell | viele kleine geordnete Magnete |
> | Teilen | ergibt immer zwei ganze Magnete |

**Rückblick:** B war richtig. Zeichne einen Magneten und viele kleine Magnete darin. Schneide ihn in der Mitte durch.""",
}, {
 'hitze-mc': mc('Der Nagel fällt herunter', 'Ein magnetischer Nagel fällt oft auf den harten Boden. Danach ist er kein Magnet mehr. Warum?', ['Die kleinen Magnete sind durcheinander.', 'Die kleinen Magnete sind herausgefallen.', 'Der Nagel ist jetzt aus Holz.'], ['Sie bleiben im Eisen.', 'Er ist noch immer aus Eisen.'], 'Nur geordnete Magnete machen den Nagel magnetisch.', 'Durch die Stöße geht die Ordnung verloren.'),
 'st-stab-mc': mc('Zwei Magnete', 'Zwei Magnete stoßen einander ab. Was weißt du dann?', ['Zwei gleiche Pole zeigen zueinander.', 'Zwei verschiedene Pole zeigen zueinander.', 'Einer ist kaputt.'], ['Verschiedene Pole ziehen einander an.', 'Abstoßen können nur zwei echte Magnete.'], 'Gleiche Pole stoßen einander ab.', 'Nord und Nord oder Süd und Süd.'),
}, """**Darauf achten:** „Magnete ziehen Metall an“ stimmt nicht. Eine Aludose, ein Stück Kupferdraht und einen Silberring zum Testen mitnehmen. Vorsicht bei Münzen: 1, 2 und 5 Cent sind innen aus Stahl und werden angezogen.""")

LL(3, 'stromkreis', 'sk', {
 1: """**Eine Lampe hängt mit zwei Kabeln an einer Batterie und leuchtet. Wie viel Strom fließt im zweiten Kabel zurück?**

| | Ich glaube |
| A | Keiner. Ein Kabel würde reichen. |
| B | Weniger. Die Lampe verbraucht etwas davon. |
| C | Gleich viel wie im ersten Kabel. |
| D | Mehr als im ersten Kabel. |

""" + SATZ + W('der Stromkreis', 'der ganze Weg vom Strom, einmal rundherum', 'geschlossen', 'ohne Lücke', 'der Pol', 'Anschluss der Batterie (+ oder −)', 'der Leiter', 'lässt Strom durch'),
 2: """**Ihr habt eine Flachbatterie, ein Lämpchen und zwei Kabel. Bringt das Lämpchen zum Leuchten!**

| | So geht es |
| 1 | Probiert aus. |
| 2 | Zeichnet, was ihr gemacht habt. |
| 3 | Schreibt dazu: „leuchtet“ oder „leuchtet nicht“. |

[[Klick]]

> **Vorsicht, Kurzschluss:** Nie die zwei Blechzungen der Batterie direkt mit einem Kabel verbinden. Es wird heiß.
> Nimm immer eine Batterie, **nie die Steckdose**.""",
 3: """**Sieben Schaltungen. Entscheide zuerst, dann drück.** Daumen hoch: Es leuchtet. Daumen runter: Es leuchtet nicht.

[[Animation puleuchtet]]

[[Klick]]

Ergänzt: „Das Lämpchen leuchtet nur, wenn der Kreis …“""",
 4: """**Wo geht der Strom in der Lampe?** Fahr den Weg mit dem Finger nach.

[[Bild pu-sk-lampe]]

[[Klick]]

Der Strom muss durch den dünnen **Glühdraht**. Dann leuchtet er.

[[Klick]]

> **Stromkreis:** Strom fließt nur, wenn der Kreis **geschlossen** ist.
> Ein **Schalter** öffnet und schließt den Kreis.""",
 5: """**Statt Bildern zeichnet man Zeichen.** Jeder auf der Welt versteht sie.

[[Bild pu-sk-plan]]

[[Klick]]

| Bauteil | Zeichen |
| Batterie | [[+]] [[Skizze pu-sz-batterie]] |
| Lampe | [[+]] [[Skizze pu-sz-lampe]] |
| Schalter (offen) | [[+]] [[Skizze pu-sz-schalter]] |
| Kabel | [[+]] [[Skizze pu-sz-kabel]] |

[[Klick]]

**Jetzt du:** Zeichne eine Batterie, einen Schalter und eine Lampe. Verbinde sie mit dem Lineal zu einem Rechteck.""",
 7: """**Im Draht sind winzige Teilchen: die Elektronen.** Bleiben welche in der Lampe stecken? Schau auf die zwei Zähler.

[[Animation pukreis]]

[[Klick]]

| | vor der Lampe | nach der Lampe |
| Elektronen | [[+]] gleich viele | [[+]] gleich viele |

[[Klick]]

> **Strom** heißt: Elektronen wandern durch den Draht.
> Sie gehen in der Lampe **nicht** verloren.""",
 8: """**Kein Elektron geht verloren. Warum ist die Batterie trotzdem irgendwann leer?** Vergleiche mit dem Fahrrad.

[[Animation pukette]]

[[Klick]]

| Fahrrad | Stromkreis |
| deine Beine | [[+]] Batterie |
| Kette | [[+]] Elektronen |
| Hinterrad | [[+]] Lampe |

[[Klick]]

> Die Batterie gibt **Energie** ab, nicht Strom. Die Lampe macht daraus Licht und Wärme.
> Der Strom ist vor und nach der Lampe **gleich groß**.""",
 9: """**Im Kreis ist eine Lücke. Was kannst du hineinlegen, damit die Lampe leuchtet?** Schreib zuerst auf, was du glaubst.

[[Animation puleiter]]

[[Klick]]

| | Ich glaube | Ergebnis |
| Eisennagel | | |
| Holzstab | | |
| Bleistift­mine | | |

[[Klick]]

> **Leiter** lassen Strom durch: alle **Metalle**, die Bleistiftmine und dein Körper.
> **Nichtleiter** lassen ihn nicht durch: Kunststoff, Glas, trockenes Holz, Gummi.""",
 10: """**In der alten Lichterkette sind alle Lämpchen dunkel, wenn eines kaputt ist. Zu Hause nicht. Warum?**

[[Animation lichterkette]]

[[Klick]]

| | Lichter­kette | zu Hause |
| Name | [[+]] Serien­schaltung | [[+]] Parallel­schaltung |
| Weg | [[+]] ein Weg für alle | [[+]] jede Lampe hat einen eigenen |
| eine kaputt | [[+]] alle dunkel | [[+]] andere leuchten |""",
 12: """> | Begriff | Merke |
> | Stromkreis | Er muss geschlossen sein. |
> | Strom | Elektronen wandern. |
> | vor und nach der Lampe | gleich viel Strom |
> | Leiter und Nichtleiter | Metalle leiten, Kunststoff und Glas nicht |
> | Serie und parallel | ein Weg für alle, oder jede Lampe mit eigenem Weg |

**Rückblick:** Richtig ist C. Ergänze: „Die Lampe verbraucht keinen Strom. Sie macht aus Energie …“""",
}, {
 'st-mia-mc': mc('Der Zähler', 'Vor der Lampe wandern in einer Sekunde 100 Elektronen vorbei. Wie viele sind es nach der Lampe?', ['100', '50', 'keines'], ['In der Lampe geht kein Elektron verloren.', 'Dann würde die Lampe gar nicht leuchten.'], 'Denk an die Fahrradkette.', 'Es kommen gleich viele Elektronen heraus, wie hineingehen.'),
 'pk-messen-mc': mc('Welcher Löffel?', 'Du hast drei Löffel. Welcher leitet den Strom nicht?', ['der trockene Holzlöffel', 'der Löffel aus Stahl', 'der Löffel aus Silber'], ['Stahl ist ein Metall und leitet.', 'Silber leitet sogar besonders gut.'], 'Metalle leiten.', 'Trockenes Holz leitet nicht.'),
 'pk-taschenlampe-mc': mc('Die Taschenlampe', 'Die Taschenlampe leuchtet nicht. Batterie und Lämpchen sind in Ordnung. Was kann es sein?', ['Irgendwo ist eine Lücke im Kreis.', 'Es gibt keine Elektronen mehr.', 'Es ist zu dunkel.'], ['Elektronen sind immer im Draht.', 'Das macht der Lampe nichts.'], 'Wann fließt kein Strom?', 'Ohne geschlossenen Kreis fließt kein Strom.'),
}, """**Darauf achten:** „Die Lampe verbraucht Strom“ sagt fast jeder, auch im Fernsehen. Besser immer sagen: „Die Lampe braucht Energie.“ Echtes Material zuerst, der Schaltplan danach.""")

LL(3, 'ohm', 'oh', {
 1: """**Ein Lämpchen leuchtet an einer Batterie. Jetzt kommt eine zweite Batterie dazu, hintereinander. Was passiert?**

| | Ich glaube |
| A | Nichts. |
| B | Es leuchtet heller, und es fließt mehr Strom. |
| C | Es leuchtet heller, aber es fließt gleich viel Strom. |
| D | Es leuchtet gleich hell, aber doppelt so lang. |

""" + SATZ + W('die Spannung', 'Wie stark ist der Antrieb? In Volt (V)', 'die Stromstärke', 'Wie viel fließt? In Ampere (A)', 'der Widerstand', 'Wie stark wird gebremst? In Ohm (Ω)'),
 2: """**Warum wandern die Elektronen los?** Vergleiche links und rechts.

[[Animation pudruck]]

[[Klick]]

| Seite | Elektronen |
| Minus | [[+]] Es ist eng, viele Elektronen. |
| Plus | [[+]] Es ist viel Platz. |

Darum wandern sie von Minus nach Plus.

[[Klick]]

> Die **Spannung** U gibt an, wie stark die Elektronen angetrieben werden.
> Man misst sie in **Volt** (V).""",
 3: """**Wie viel Volt hat das?** Ordne zu: 1,5 V, 5 V, 12 V, 230 V

| | [[?]] Spannung |
| kleine Batterie (AA) | [[?]] 1,5 V |
| USB-Ladegerät | [[?]] 5 V |
| Autobatterie | [[?]] 12 V |
| Steckdose | [[?]] 230 V |

[[Klick]]

> Die **Steckdose** ist lebensgefährlich. Batterien bis 12 V spürst du mit trockenen Händen nicht.""",
 4: """**Auf einer Straße zählst du Autos: Wie viele fahren in einer Minute vorbei?** Beim Strom zählt man Elektronen.

[[Klick]]

> Die **Stromstärke** I gibt an, wie viele Elektronen in jeder Sekunde vorbeikommen.
> Man misst sie in **Ampere** (A).

[[Klick]]

| | [[?]] Stromstärke |
| LED | [[?]] 0,02 A |
| Handy beim Laden | [[?]] 2 A |
| Wasserkocher | [[?]] 9 A |
| Blitz | [[?]] 20 000 A |""",
 5: """**Zwei Messgeräte, zwei Plätze.** Entscheide zuerst, dann drück.

[[Animation pumess]]

[[Klick]]

[[Bild pu-oh-mess]]

[[Klick]]

> **Amperemeter:** Es kommt **in** den Kreis.
> **Voltmeter:** Es kommt **neben** das Bauteil.""",
 7: """**Der Weg durch die Bleistiftmine wird länger. Was macht die Lampe?**

[[Animation pumine]]

[[Klick]]

| Der Weg | Die Lampe |
| kurz | [[+]] hell |
| lang | [[+]] dunkel |

[[Klick]]

Die Elektronen stoßen in der Mine an. Ein langer Weg bremst sie mehr.

[[Klick]]

> Der **Widerstand** R gibt an, wie stark ein Bauteil den Strom behindert.
> Man misst ihn in **Ohm** (Ω).""",
 8: """**Mehr Batterien: Fließt dann mehr Strom?** Zeig zuerst, wo der nächste Punkt liegt. Dann miss.

[[Animation puohm]]

[[Klick]]

| Spannung | 1,5 V | 3 V | 4,5 V |
| Strom | [[+]] 0,1 A | [[+]] 0,2 A | [[+]] 0,3 A |

[[Klick]]

> **Je größer die Spannung, desto größer die Stromstärke.**
> **Je größer der Widerstand, desto kleiner die Stromstärke.**""",
 9: """**An einem Widerstand liegen 6 V an. Es fließen 2 A. Wie groß ist er?**

> ~ Widerstand = [[Spannung | Stromstärke]]

[[Klick]]

~ R = [[6 V | 2 A]] [[+]] = 3 Ω

[[Klick]]

**Jetzt du:** 10 V und 2 A.

~ R = [[10 V | 2 A]] [[+]] = 5 Ω""",
 11: """> | Größe | sagt | Einheit |
> | Span­nung U | Wie stark ist der Antrieb? | Volt (V) |
> | Strom­stärke I | Wie viel fließt? | Am­pere (A) |
> | Wider­stand R | Wie stark wird gebremst? | Ohm (Ω) |

**Rückblick:** Am Anfang war B richtig. Ergänze: „Zwei Batterien haben mehr … Darum fließt mehr …“""",
}, {
 'rechnen-tab': tb('Widerstand ausrechnen', 'Widerstand = Spannung durch Stromstärke', [['U', 'I', 'R'], ['6 V', '2 A', '3 Ω'], ['8 V', '2 A', '?4 Ω'], ['12 V', '4 A', '?3 Ω']], '8 : 2 und 12 : 4', '8 V : 2 A = 4 Ω und 12 V : 4 A = 3 Ω.'),
 'pk-fair-mc': mc('Dünn oder dick?', 'Zwei Drähte aus Eisen sind gleich lang. Einer ist dick, einer ist dünn. Welcher hat mehr Widerstand?', ['der dünne', 'der dicke', 'beide gleich viel'], ['Im dicken ist viel Platz für die Elektronen.', 'Die Dicke ist wichtig.'], 'Wo ist es für die Elektronen enger?', 'Im dünnen Draht ist weniger Platz, er bremst mehr.'),
 'pk-tom-mc': mc('Eine Batterie weniger', 'Ein Lämpchen leuchtet an zwei Batterien. Jetzt nimmst du eine weg. Was passiert?', ['Es leuchtet schwächer.', 'Es leuchtet heller.', 'Es ändert sich nichts.'], ['Weniger Spannung treibt weniger an.', 'Der Antrieb ist jetzt kleiner.'], 'Weniger Batterien, weniger Spannung.', 'Weniger Spannung heißt weniger Strom und weniger Licht.'),
}, """**Darauf achten:** Immer mit der Frage reden, nicht mit dem Buchstaben: „Wie stark ist der Antrieb?“, „Wie viel fließt?“, „Wie stark wird gebremst?“ Eine Rechnung genügt, die Je-desto-Sätze sind wichtiger.""")

LL(3, 'emagnet', 'em', {
 1: """**Ein Kran hebt ein ganzes Auto, ohne Haken. Dann lässt er es fallen. Wie geht das?**

| | Ich glaube |
| A | In der Scheibe ist ein starker Dauermagnet. |
| B | In der Scheibe fließt Strom, darum ist sie ein Magnet. |
| C | Die Scheibe saugt das Auto mit Luft an. |
| D | Die Scheibe ist geladen wie ein geriebener Luftballon. |

""" + SATZ + W('die Spule', 'ein Draht, der oft im Kreis gewickelt ist', 'die Windung', 'einmal herum', 'der Eisenkern', 'das Eisen in der Mitte', 'der Dauer­magnet', 'ein Magnet, der immer wirkt'),
 2: """**Strom sieht man nicht. Man merkt nur, was er macht.** Sieben Geräte, vier Wirkungen.

[[Animation puwirkung]]

[[Klick]]

| Wirkung | Beispiele |
| Wärme | [[+]] Toaster, Föhn |
| Licht | [[+]] LED, Bildschirm |
| Magnet | [[+]] Motor, Klingel |
| chemisch | [[+]] Akku laden |""",
 3: """**1820: Hans Christian Ørsted schaltet einen Strom ein. Daneben liegt ein Kompass.** Was macht die Nadel?

[[Animation puoersted]]

[[Klick]]

Die Nadel dreht sich. Der Strom wirkt also wie ein Magnet.

[[Klick]]

> **Jeder elektrische Strom hat ein Magnetfeld.** Schaltet man den Strom aus, ist das Magnetfeld weg.""",
 4: """**Ein Draht um einen Nagel, dazu Strom: Fertig ist der Elektromagnet.** Wie wird er stärker?

[[Animation puspule]]

[[Klick]]

| Ich nehme | Der Magnet ist |
| mehr Windungen | [[+]] stärker |
| mehr Strom | [[+]] stärker |
| keinen Eisenkern | [[+]] viel schwächer |

[[Klick]]

> Ein **Elektromagnet** ist eine Spule mit Eisenkern.
> Man kann ihn **ein- und ausschalten**.

[[Klick]]

**Baut selbst einen:** Eisennagel, 2 m isolierter Draht, Flachbatterie. Wie viele Büroklammern hält er bei 10, 20 und 30 Windungen? Nur kurz einschalten, der Draht wird warm.""",
 6: """**Beide ziehen Eisen an. Was ist der Unterschied?**

| | Dauer­magnet | Elektro­magnet |
| braucht Strom | [[+]] nein | [[+]] ja |
| kann man ausschalten | [[+]] nein | [[+]] ja |
| gut für | [[+]] Kompass | [[+]] Kran |""",
 7: """**Du drückst einmal, und es läutet viele Male. Warum?** Schau auf den roten Kontakt.

[[Animation puklingel]]

[[Klick]]

| | Das passiert |
| 1 | [[+]] Strom fließt, die Spule ist ein Magnet. |
| 2 | [[+]] Sie zieht den Klöppel an: Ding! |
| 3 | [[+]] Dabei geht der Kreis auf, der Strom ist weg. |
| 4 | [[+]] Die Feder holt den Klöppel zurück. Der Kreis ist wieder zu. |

Dann geht es wieder bei 1 los.""",
 9: """> | Begriff | Merke |
> | Wirkungen des Stroms | Wärme, Licht, Magnet, chemisch |
> | Ørsted 1820 | Jeder Strom hat ein Magnetfeld. |
> | Elektro­magnet | Spule mit Eisenkern, ein- und ausschaltbar |
> | stärker wird er durch | mehr Windungen, mehr Strom, Eisenkern |

**Rückblick:** Beim Kran war B richtig. Ergänze: „Schaltet man den Strom aus, dann …“""",
}, {
 'st-klingel-mc': mc('Der Schrottkran', 'Der Kran hat ein Auto gehoben. Jetzt soll es herunter. Was macht der Kranführer?', ['Er schaltet den Strom aus.', 'Er schaltet mehr Strom ein.', 'Er dreht den Magneten um.'], ['Dann hält der Magnet noch stärker.', 'Auch umgedreht zieht er Eisen an.'], 'Ohne Strom ist der Elektromagnet kein Magnet.', 'Ohne Strom ist die Kraft weg, das Auto fällt.'),
 'pk-kupfer-mc': mc('Der beste Kern', 'Was muss in die Mitte der Spule, damit der Magnet stark wird?', ['ein Nagel aus Eisen', 'ein Bleistift', 'ein Strohhalm'], ['Holz hilft dem Magneten nicht.', 'Kunststoff hilft dem Magneten nicht.'], 'Was zieht ein Magnet an?', 'Eisen macht den Elektromagneten viel stärker.'),
 'st-fair-mc': mc('Stärker machen', 'Dein Elektromagnet hält 5 Büroklammern. Er soll mehr halten. Was machst du?', ['mehr Windungen wickeln', 'Windungen abwickeln', 'den Nagel herausnehmen'], ['Dann wird er schwächer.', 'Ohne Eisenkern wird er viel schwächer.'], 'Mehr Windungen, mehr Kraft.', 'Mehr Windungen machen ihn stärker.'),
}, """**Darauf achten:** Immer nur eine Sache ändern. Das am besten laut sagen lassen: „Ich ändere … Alles andere bleibt gleich.“""")

LL(3, 'gefahren', 'gf', {
 1: """**Auf einer Hochspannungsleitung sitzt ein Vogel. Warum passiert ihm nichts?**

| | Ich glaube |
| A | Seine Füße leiten nicht. |
| B | Die Leitung ist mit Kunststoff überzogen. |
| C | Er berührt nur einen Draht. |
| D | In der Leitung fließt gerade kein Strom. |

""" + SATZ + W('die Sicherung', 'schaltet ab, wenn zu viel Strom fließt', 'der FI', 'schützt Menschen', 'das Gehäuse', 'die Hülle von einem Gerät', 'verkrampfen', 'Die Muskeln werden hart, man kann nicht loslassen.'),
 2: """**In dieser Wohnung sind sechs Dinge gefährlich. Findest du alle?**

[[Animation pugefahr]]

[[Klick]]

Sag bei jedem Bild: „Das ist gefährlich, weil …“""",
 3: """**Auch dein Körper leitet Strom.** Kommt ein Strom von außen, verkrampfen die Muskeln.

[[Klick]]

| Strom | Was passiert? |
| 1 mA | [[+]] Es kribbelt. |
| 10 mA | [[+]] Man kann nicht mehr loslassen. |
| 50 mA | [[+]] Lebensgefahr für das Herz |

Zum Vergleich: Durch ein kleines Lämpchen fließen etwa 200 mA.

[[Klick]]

> Mit der **Steckdose** (230 V) darf man nie Versuche machen.
> Nasse Haut leitet viel besser als trockene.""",
 4: """**Vier Geräte, eine Leitung. Welche zwei dürfen nicht gleichzeitig laufen?** Zähl zusammen, dann schalte ein.

[[Animation pusicher]]

[[Klick]]

> Die **Sicherung** schaltet ab, wenn **zu viel Strom** fließt.
> Sie schützt die **Leitung**, damit es nicht brennt.""",
 6: """**Die Sicherung schützt nur die Leitung. Wer schützt dich?**

[[Animation pufi]]

[[Klick]]

> Der **FI** vergleicht den Strom **hin** und **zurück**.
> Fehlt etwas, schaltet er sofort ab. Er schützt **Menschen**.

[[Klick]]

**Daheim nachschauen:** Der FI hat eine Taste mit „T“. Ein Erwachsener soll sie zweimal im Jahr drücken.""",
 7: """**Ein Schukostecker hat zwei Stifte und zwei Metallstreifen. Wozu?**

[[Klick]]

| Teil | Wozu? |
| zwei Stifte | [[+]] Strom hin und zurück |
| Metallstreifen | [[+]] leitet gefährlichen Strom in die Erde |
| Hülle aus Kunststoff | [[+]] Man berührt nichts Gefährliches. |

[[Klick]]

Die Metallstreifen gehören zum **Schutzleiter**. Ist ein Gerät kaputt, fließt der Strom dort weg und nicht durch dich.""",
 8: """**Was tun bei einem Stromunfall?** Bringt es in die richtige Reihenfolge:

144 anrufen, Strom abschalten, Erste Hilfe, nicht berühren!

[[Klick]]

| | Was tun? |
| 1 | [[+]] **Nicht berühren!** |
| 2 | [[+]] **Strom abschalten:** FI oder Sicherung aus |
| 3 | [[+]] **144** anrufen |
| 4 | [[+]] **Erste Hilfe** leisten |

[[Klick]]

> Nach jedem Stromschlag zur Ärztin oder zum Arzt, auch wenn man sich gut fühlt.""",
 10: """> | Schutz | schützt vor |
> | Sicherung | zu viel Strom, Brand |
> | FI | Strom durch den Menschen |
> | Schutzleiter | Spannung am Gehäuse |
> | du selbst | Strom und Wasser trennen, nichts Kaputtes verwenden |

**Rückblick:** Beim Vogel war C richtig. Sag die vier Schritte bei einem Stromunfall ohne hinzuschauen auf.""",
}, {
 'st-bad-mc': mc('Im Badezimmer', 'Darfst du das Handy am Ladekabel in die Badewanne mitnehmen?', ['Nein, das ist lebensgefährlich.', 'Ja, wenn das Wasser warm ist.', 'Ja, wenn das Handy neu ist.'], ['Auch warmes Wasser leitet Strom.', 'Das Kabel hängt an der Steckdose mit 230 V.'], 'Strom und Wasser immer trennen.', 'Am Ladekabel hängt die Steckdose, und Wasser leitet.'),
 'pk-baustelle-mc': mc('Das kaputte Kabel', 'Das Kabel vom Föhn ist aufgerissen, man sieht den Draht. Was machst du?', ['Ich verwende ihn nicht und sage es einem Erwachsenen.', 'Ich halte ihn nur am Griff.', 'Ich klebe ein Papier darüber.'], ['Du könntest trotzdem den Draht berühren.', 'Papier schützt nicht, und es kann brennen.'], 'Nichts Kaputtes verwenden.', 'Ein kaputtes Kabel ist lebensgefährlich.'),
 'fi-mc': mc('Der FI schaltet ab', 'Hin fließen 2 A, zurück kommen weniger als 2 A. Was macht der FI?', ['Er schaltet sofort ab.', 'Er macht nichts.', 'Er schickt mehr Strom.'], ['Es fehlt etwas. Der Strom kann durch einen Menschen fließen.', 'Der FI kann nur abschalten.'], 'Der FI vergleicht hin und zurück.', 'Fehlt etwas, schaltet er ab.'),
}, """**Darauf achten:** Die vier Schritte beim Stromunfall nachspielen, mit verteilten Rollen. Kinder mit eigenen schlimmen Erlebnissen nicht drängen.""")

LL(3, 'motor', 'mo', {
 1: """**Im E-Scooter ist ein Elektromotor. Beim Bremsen wird der Akku ein wenig geladen. Wie geht das?**

| | Ich glaube |
| A | Im Scooter ist noch ein zweites Gerät. |
| B | Der Motor arbeitet beim Bremsen umgekehrt und macht Strom. |
| C | Die Bremse wird warm, und die Wärme macht Strom. |
| D | Das stimmt nicht. Ein Motor braucht immer nur Strom. |

""" + SATZ + W('der Motor', 'macht aus Strom Bewegung', 'der Generator', 'macht aus Bewegung Strom', 'umpolen', 'den Strom in die andere Richtung schicken', 'der Akku', 'eine Batterie zum Aufladen'),
 2: """**In einem Motor ist eine Spule zwischen zwei Magneten.** Fließt Strom, ist auch die Spule ein Magnet. Was passiert?

[[Animation pumotor]]

[[Klick]]

| | Die Spule |
| ohne Umpolen | [[+]] bleibt bald stehen |
| mit Umpolen | [[+]] dreht sich weiter |

[[Klick]]

> Ein **Elektromotor** dreht sich, weil sich Pole anziehen und abstoßen.
> Nach jeder halben Drehung wird der Strom **umgepolt**.""",
 3: """**Baut einen Motor aus einer Batterie, einem Magneten, zwei Büroklammern und Kupferlackdraht.**

| | So geht es |
| 1 | Wickelt den Draht zehnmal um die Batterie. Zieht den Ring ab. Zwei Enden stehen weg. |
| 2 | Kratzt ein Ende ganz blank. Das andere **nur oben**. |
| 3 | Biegt zwei Büroklammern zu Haltern. Gummiring darum! |
| 4 | Magnet auf die Batterie, Ring einlegen, leicht anstoßen. |

[[Klick]]

Er dreht sich nicht? Prüft: Ist der Ring rund? Sind die Enden wirklich blank? Habt ihr angestoßen?""",
 5: """**Ein Motor macht aus Strom Bewegung. Geht es auch umgekehrt?** Dreh den Magneten und schau auf den Zeiger.

[[Animation pugen]]

[[Klick]]

| Der Magnet | Die Lampe |
| steht | [[+]] dunkel |
| dreht sich | [[+]] leuchtet |
| dreht sich schnell | [[+]] leuchtet heller |

[[Klick]]

> Ein **Generator** macht aus Bewegung Strom.
> **Bewegt** sich ein Magnet bei einer Spule, entsteht in ihr eine Spannung.""",
 6: """**Motor und Generator sind gleich gebaut.** Nur die Richtung ist anders.

[[Bild pu-mo-paar]]

[[Klick]]

| | Motor oder Generator? |
| Ventilator | [[+]] Motor |
| Windrad | [[+]] Generator |
| Waschmaschine | [[+]] Motor |
| Fahrraddynamo | [[+]] Generator |

[[Klick]]

**Versuch:** Verbindet zwei kleine Motoren mit zwei Kabeln. Dreht einen mit der Hand. Der andere dreht sich auch!""",
 8: """> | Begriff | Merke |
> | Motor | Strom hinein, Bewegung heraus |
> | Generator | Bewegung hinein, Strom heraus |
> | Umpolen | damit der Motor nicht stehen bleibt |
> | mehr Spannung | schneller drehen, stärkerer Magnet, mehr Windungen |

**Rückblick:** Beim E-Scooter war B richtig. Ergänze: „Beim Anfahren ist er ein …, beim Bremsen ist er ein …“""",
}, {
 'st-hand-mc': mc('Der Fahrraddynamo', 'Du bleibst mit dem Rad an der Ampel stehen. Die Lampe hängt am Dynamo, es gibt keinen Akku. Was passiert?', ['Die Lampe geht aus.', 'Die Lampe wird heller.', 'Die Lampe leuchtet gleich weiter.'], ['Heller wird sie beim schnellen Fahren.', 'Ohne Drehen gibt es keinen Strom.'], 'Ein Generator braucht Bewegung.', 'Der Magnet dreht sich nicht mehr, also gibt es keinen Strom.'),
 'pk-perpetuum-mc': mc('Motor oder Generator?', 'Ein Windrad macht Strom. Was steckt oben im Windrad?', ['ein Generator', 'ein Motor mit Benzin', 'eine große Batterie'], ['Der Wind treibt es an, kein Benzin.', 'Die Batterie macht keinen Strom aus Wind.'], 'Aus Bewegung wird Strom.', 'Ein Generator macht aus Bewegung Strom.'),
}, """**Darauf achten:** Die zwei verbundenen Spielzeugmotoren sind der beste Beweis: Dieselbe Maschine kann beides. Beim Motorbau helfen vorbereitete Drahtringe.""")

LL(3, 'energie', 'en', {
 1: """**Eine schwere Kugel hängt an einer Schnur. Tom hält sie an seine Nase und lässt los. Die Kugel schwingt weg und kommt zurück. Was passiert?**

| | Ich glaube |
| A | Sie trifft fest auf seine Nase. |
| B | Sie kommt fast bis zur Nase und dreht um. |
| C | Sie fliegt über seinen Kopf. |
| D | Sie bleibt auf der anderen Seite oben. |

""" + SATZ + W('die Energie', 'Man braucht sie zum Bewegen, Wärmen und Leuchten.', 'die Lage­energie', 'hat etwas, das oben ist', 'die Bewegungs­energie', 'hat etwas, das sich bewegt', 'umwandeln', 'aus einer Form eine andere machen'),
 2: """**Schau auf die grüne Linie: Wie hoch kommt die Kugel zurück?**

[[Animation pupendel]]

[[Klick]]

| Die Kugel ist | Sie hat viel |
| oben | [[+]] Lageenergie |
| unten | [[+]] Bewegungsenergie |
| wieder oben | [[+]] Lageenergie, aber nie mehr als am Anfang |

[[Klick]]

> Energie wird **umgewandelt**: Lageenergie in Bewegungsenergie und zurück.
> Dazugewinnen kann man dabei nichts.""",
 3: """**Energie steckt in vielen Dingen.**

| Energieform | Beispiel |
| Lage­energie | [[+]] Wasser im Stausee |
| Bewegungs­energie | [[+]] fahrendes Rad |
| elektrische Energie | [[+]] aus der Steckdose |
| chemische Energie | [[+]] Jause, Benzin, Akku |
| Wärme | [[+]] heiße Suppe |
| Licht | [[+]] Sonnenstrahlen |

[[Klick]]

Energie misst man in **Joule** (J). Mit 1 J hebst du eine Tafel Schokolade einen Meter hoch.""",
 5: """**Tom fährt in die Halfpipe.** Grün ist die Lageenergie, blau ist die Bewegungsenergie. Zähl beide zusammen.

[[Animation halfpipe]]

[[Klick]]

| | grün | blau | Summe |
| oben | 1600 J | 0 J | [[+]] 1600 J |
| halb | 800 J | 800 J | [[+]] 1600 J |
| unten | 0 J | 1600 J | [[+]] 1600 J |

[[Klick]]

> **Energieerhaltung:** Energie geht nicht verloren und entsteht nicht neu. Die **Summe** bleibt gleich.""",
 6: """**In Wirklichkeit kommt Tom jedes Mal etwas weniger hoch. Ist Energie verschwunden?**

[[Animation halfpipereib]]

[[Klick]]

Nein. Räder, Luft und Boden werden ein wenig **warm**. Reib deine Hände fest aneinander: Du spürst es.

[[Klick]]

> Durch Reibung wird ein Teil zu **Wärme**. Zählt man sie dazu, ist die Summe immer gleich.""",
 7: """**Du steckst 100 J in ein Gerät. Wie viel wird zu dem, was du willst?** Schätz zuerst.

[[Animation pufluss]]

[[Klick]]

> Der **Wirkungsgrad** sagt, welchen Teil der Energie man nutzen kann.
> LED: 40 von 100 J werden Licht, also 40 %. Der Rest wird Wärme.""",
 8: """**Lasst einen Gummiball aus 1 m Höhe fallen. Wie hoch springt er zurück?**

| | 1. Mal | 2. Mal |
| geschätzt | | |
| gemessen | | |

[[Klick]]

**Wo ist die fehlende Energie?**

[[Klick]]

Ball und Boden sind ein wenig **wärmer**, und man hat den Ball gehört.""",
 10: """> | Begriff | Merke |
> | Energie | braucht man zum Bewegen, Wärmen und Leuchten |
> | Umwandlung | aus einer Form wird eine andere |
> | Erhaltung | Die Summe bleibt immer gleich. |
> | Reibung | macht aus Bewegung Wärme |
> | Wirkungsgrad | der Teil, den man nutzen kann |

**Rückblick:** B war richtig. Ergänze: „Die Kugel kommt nicht höher zurück, weil sie nicht mehr … bekommt.“""",
}, {
 'st-kuehl-mc': mc('Die Rutsche', 'Mia sitzt oben auf der Rutsche und rutscht hinunter. Was wird aus ihrer Lageenergie?', ['Bewegungsenergie und ein wenig Wärme', 'gar nichts, sie ist weg', 'Strom'], ['Energie verschwindet nie.', 'Auf einer Rutsche entsteht kein Strom.'], 'Was hat Mia unten? Und was spürt sie an der Hose?', 'Mia wird schnell, und durch die Reibung wird es ein wenig warm.'),
 'pk-ewig-mc': mc('Ohne Antrieb', 'Ein Skateboard rollt am ebenen Boden. Niemand schiebt. Was passiert?', ['Es wird langsamer und bleibt stehen.', 'Es rollt für immer weiter.', 'Es wird schneller.'], ['Durch die Reibung wird Energie zu Wärme.', 'Dafür müsste es neue Energie bekommen.'], 'Denk an die Reibung.', 'Die Bewegungsenergie wird nach und nach zu Wärme.'),
 'grad-tab': tb('Genutzt oder Wärme?', 'Alles, was man nicht nutzt, wird Wärme.', [['', 'rein', 'genutzt', 'Wärme'], ['LED', '100 J', '40 J', '60 J'], ['Mixer', '100 J', '70 J', '?30 J'], ['E-Rad', '100 J', '80 J', '?20 J']], 'Genutzt und Wärme sind zusammen 100 J.', '100 − 70 = 30 und 100 − 80 = 20.'),
}, """**Darauf achten:** „Energie verbrauchen“ sagt man im Alltag. Hier heißt es: Sie wird zu Wärme, die niemand mehr nutzt. Beim Versuch mit der Kugel nie anstoßen und stehen bleiben.""")

LL(3, 'geraet', 'ge', {
 1: """**Ein Sensor misst etwas, zum Beispiel Licht oder Schall. Wie viele Sensoren sind in einem Handy?**

| | Ich glaube |
| A | gar keiner |
| B | einer oder zwei |
| C | etwa fünf |
| D | mehr als zehn |

Schreib drei Dinge auf, die dein Handy „merkt“.

""" + W('der Sensor', 'ein Bauteil, das etwas misst', 'der Chip', 'das Gehirn im Gerät, es entscheidet', 'das Energielabel', 'zeigt, wie viel Strom ein Gerät braucht', 'reparieren', 'etwas Kaputtes wieder ganz machen'),
 2: """**Lies die Frage und tipp auf das richtige Teil.**

[[Animation puhandy]]

[[Klick]]

> Ein **Sensor** macht aus Licht, Schall, Bewegung oder Wärme ein elektrisches Signal.""",
 3: """**Viele Geräte machen dasselbe: messen, entscheiden, handeln.**

| Gerät | misst | macht |
| Tür im Geschäft | [[+]] Bewegung | [[+]] geht auf |
| Heizung | [[+]] Temperatur | [[+]] heizt |
| Straßen­lampe | [[+]] Helligkeit | [[+]] leuchtet |

[[Klick]]

> **Sensor** misst → **Chip** entscheidet → **Motor** oder **Lampe** macht etwas.

[[Klick]]

**Spiel:** Drei Personen sind ein Gerät: Sensor, Chip und Motor. Die anderen raten.""",
 5: """**Kühlschrank A kostet 200 €, B kostet 320 €. Welchen würdest du kaufen?** Entscheide, dann schieb den Regler.

[[Animation pukauf]]

[[Klick]]

| | A | B |
| Kaufpreis | 200 € | 320 € |
| Strom im Jahr | 50 € | 20 € |
| nach 10 Jahren | [[+]] 700 € | [[+]] 520 € |

[[Klick]]

> Ein Gerät kostet beim Kaufen **und** beim Verwenden.
> **Energielabel:** **A** (grün) braucht wenig Strom, **G** (rot) viel.""",
 6: """**Das Display ist kaputt. Reparatur 120 €, neues Handy 400 €.** Was spricht wofür?

| | Reparieren | Neu kaufen |
| Geld | [[+]] 120 € | [[+]] 400 € |
| Müll | [[+]] fast keiner | [[+]] ein Gerät mehr |
| danach | [[+]] so gut wie vorher | [[+]] neuer, oft schneller |

[[Klick]]

Die meiste Energie braucht das **Herstellen**, nicht das Laden. Verwende ein Handy also möglichst lange.

[[Klick]]

**Kaputte Geräte und Akkus nie in den Restmüll.** Akkus können brennen. Geschäfte nehmen sie zurück.""",
 7: """**Sucht zwei gleiche Arten von Geräten**, zum Beispiel zwei Föhne im Prospekt.

| | Gerät 1 | Gerät 2 |
| Preis | | |
| Leistung in W | | |
| Energielabel | | |

[[Klick]]

**Stellt es vor:** „Wir würden Gerät … kaufen, weil …“""",
 9: """> | Begriff | Merke |
> | Sensor | misst und macht ein elektrisches Signal |
> | Chip | entscheidet, was geschieht |
> | Kosten | Kaufpreis und Strom zusammen |
> | Energielabel | A wenig Strom, G viel Strom |
> | reparieren | spart Rohstoffe, Müll und meist Geld |

**Rückblick:** D war richtig. Nenne drei Sensoren in deinem Handy.""",
}, {
 'pk-app-mc': mc('Die Lampen-App', 'Eine Taschenlampen-App will dein Mikrofon verwenden. Was machst du?', ['Ich erlaube es nicht.', 'Ich erlaube es, sonst leuchtet sie nicht.', 'Ich werfe das Handy weg.'], ['Zum Leuchten braucht sie kein Mikrofon.', 'Nein sagen genügt.'], 'Braucht eine Lampe ein Mikrofon?', 'Zum Leuchten braucht die App das Mikrofon nicht.'),
 'st-kauf-mc': mc('Zwei Lampen', 'Lampe A kostet 2 € und im Jahr 10 € Strom. Lampe B kostet 5 € und im Jahr 1 € Strom. Welche ist nach einem Jahr günstiger?', ['Lampe B, zusammen 6 €', 'Lampe A, zusammen 2 €', 'beide gleich'], ['Den Strom muss man auch zahlen.', 'A kostet 12 €, B kostet 6 €.'], 'Zähl Kaufpreis und Strom zusammen.', 'A: 2 + 10 = 12 €. B: 5 + 1 = 6 €.'),
}, """**Darauf achten:** Nicht alle Kinder haben ein eigenes Handy oder ein neues. Mit einem alten Gerät aus der Schule arbeiten, nicht vergleichen, wer welches hat.""")
