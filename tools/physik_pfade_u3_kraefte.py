"""Physik 3. Klasse, Themengebiet Kräfte, Lernpfade 3.4 bis 3.6 (01.01.2027). Aufgaben pu3-kr-*, pu3-gk-*, pu3-vk-* (physik_u3_kraefte.js)."""
from physik_pfade_ulib import BauU
B = BauU(3)
T, A, L, PF, PK = B.T, B.A, B.L, B.PF, B.PK

# ===================================================================================================================== 3.4
T('Was glaubst du?', """**Eine Astronautin wiegt auf der Erde 60 kg. Was ändert sich, wenn sie auf dem Mond steht?**

| | Meine Vermutung |
| A | Sie hat weniger Masse und wird leichter angezogen. |
| B | Ihre Masse bleibt gleich, aber sie wird schwächer angezogen. |
| C | Es ändert sich nichts. |
| D | Sie schwebt, denn auf dem Mond gibt es keine Schwerkraft. |

Schreib deinen Buchstaben ins Heft.""")

T('Welche Kraft ist das?', """**Kräfte sieht man nicht. Man erkennt sie an ihrer Wirkung:** Etwas wird schneller, langsamer, ändert die Richtung oder wird verformt. Sechs Bilder, rate mit.

[[Animation pukraftquiz]]

[[Klick]]

| Kraft | Woher kommt sie? |
| Gewichtskraft | [[+]] Die Erde zieht alles an. |
| Reibung | [[+]] Zwei Oberflächen berühren einander. |
| Federkraft | [[+]] Etwas Gespanntes will in seine alte Form zurück. |
| Magnetkraft | [[+]] Magnete ziehen Eisen an. |
| elektrische Kraft | [[+]] Geladene Dinge ziehen an oder stoßen ab. |
| Auftrieb | [[+]] Wasser oder Luft drückt von unten. |""")

T('Gewicht: eine Feder misst mit', """**Häng eine Tafel Schokolade nach der anderen an die Feder.** Wie weit wird sie bei vier Tafeln gedehnt? Schätz, bevor du schiebst.

[[Animation pufeder]]

[[Klick]]

> Kräfte misst man in **Newton** (N), mit einem **Kraftmesser**.
> 100 g werden auf der Erde mit ungefähr **1 N** angezogen, 1 kg mit **10 N**.

[[Klick]]

| | Erde | Mond |
| Masse der Schokolade | 600 g | [[+]] 600 g |
| Gewichtskraft | 6 N | [[+]] 1 N |

[[Klick]]

> **Masse** (in kg): wie viel Stoff da ist. Sie ist überall gleich.
> **Gewichtskraft** (in N): wie stark man angezogen wird. Sie hängt vom Ort ab.""")

T('Bau eine Gummiringwaage', """**Aus einem Gummiring, einem Becher und einem Lineal wird eine Waage.**

| | So geht es |
| 1 | Hängt den Becher mit einer Schnur an den Gummiring. |
| 2 | Haltet das Lineal daneben und merkt euch, wo der Rand des leeren Bechers steht. |
| 3 | Legt Münzen hinein: eine, zwei, drei … und notiert die Dehnung. |

[[Klick]]

| Münzen | 1 | 2 | 3 | 4 |
| Dehnung in mm | | | | |

[[Klick]]

**Jetzt misst die Waage:** Legt einen Radiergummi hinein. Wie viele Münzen wiegt er?""")

A('Übung 1', ['pu3-kr-kraft-ein', 'pu3-kr-gewicht-tab', 'pu3-kr-masse-luecke'])

T('Reibung: manchmal lästig, manchmal lebenswichtig', """**Tom zieht eine Kiste über Eis, Holz und Teppich. Wo muss er am stärksten ziehen?** Und was ändert sich, wenn Bücher darauf liegen?

[[Animation pureib]]

[[Klick]]

> Die Reibung ist größer, wenn die Flächen **rauer** sind und **stärker aneinandergedrückt** werden.

[[Klick]]

| Hier will man viel Reibung | Hier will man wenig Reibung |
| [[+]] Schuhsohle | [[+]] Schi auf Schnee |
| [[+]] Fahrradbremse | [[+]] Radlager |
| [[+]] Autoreifen | [[+]] Rutsche |""")

T('Ohne Reibung: eine verrückte Welt', """**Stell dir vor, ab morgen gibt es keine Reibung mehr.** Was würde in der Früh passieren? Schreibt zu zweit fünf Sätze.

[[Klick]]

| | [[?]] Ohne Reibung … |
| Aufstehen | [[?]] Die Füße rutschen am Boden weg. |
| Anziehen | [[?]] Jeder Knoten geht von selbst auf. |
| Frühstück | [[?]] Das Brot rutscht aus der Hand. |
| Schulweg | [[?]] Der Bus fährt nicht an und kann nicht bremsen. |
| Schreiben | [[?]] Der Bleistift hinterlässt keine Spur. |""")

A('Übung 2', ['pu3-kr-reib-mc', 'pu3-kr-zug-tab', 'pu3-kr-rad-ein'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Kraft | ändert die Bewegung oder die Form |
> | Einheit | Newton (N), 100 g ziehen mit 1 N |
> | Masse | überall gleich, in kg |
> | Gewichts­kraft | am Mond nur ein Sechstel |
> | Reibung | rau und fest gedrückt: groß |

**Rückblick:** Bei der Astronautin war B richtig. Auf einer Federwaage würde auf dem Mond weniger stehen. Was zeigt eine Balkenwaage mit Gewichtsstücken?""")

A('Selbsttest', ['pu3-kr-st-mond-mc', 'pu3-kr-st-mc', 'pu3-kr-st-feder-tab'])

L("""**Zeit:** 4 Stunden. Kernweg: Schritte 1 bis 3 und 6.

| Ablauf | Minuten |
| Abstimmen, Kräfte-Quiz | 20 |
| Feder und Newton | 20 |
| Gummiringwaage | 40 |
| Reibung | 20 |
| Welt ohne Reibung | 15 |
| Üben | 40 |

**Material je Gruppe:** Gummiring, Plastikbecher, Schnur, Lineal, zehn gleiche Münzen, Radiergummi. Für die ganze Klasse: Kraftmesser, Holzklotz, verschiedene Unterlagen.

**Das glauben viele:** „Am Mond gibt es keine Schwerkraft.“ „Masse und Gewicht sind dasselbe.“ „Kraft steckt in einem Körper.“ Besser: Eine Kraft wirkt immer **zwischen** zwei Dingen. Das kommt im nächsten Lernpfad.

**Hintergrund:** Im Alltag sagen wir „Gewicht“ und meinen Kilogramm. Eine Balkenwaage vergleicht Massen und zeigt am Mond dasselbe wie auf der Erde. Ein Gummiring dehnt sich nicht so gleichmäßig wie eine Feder. Das darf beim Diagramm auffallen.

**Berufe:** Orthopädietechnik, Schitechnik, Reifenentwicklung.""")
PF('kraefte', 'Kräfte im Alltag',
   'Sechs Kräfte erkennen, mit der Feder messen, eine Gummiringwaage bauen und Kisten über Eis und Teppich ziehen. Mit dem Spiel „Welche Kraft?“. Etwa 200 Minuten.',
   'Kräfte')
PK('kraefte', 'Kräfte im Alltag', ['pu3-kr-pk-zuord', 'pu3-kr-pk-planet-tab', 'pu3-kr-pk-sand-mc', 'pu3-kr-pk-luecke', 'pu3-kr-pk-expander-tab', 'pu3-kr-pk-fair-mc'], 'Kräfte')

# ===================================================================================================================== 3.5
T('Was glaubst du?', """**Zwei gleiche Boote, dazwischen ein Seil. Tom hält sein Ende nur fest, Mia zieht. Was passiert?**

| | Meine Vermutung |
| A | Nur Toms Boot bewegt sich zu Mia. |
| B | Nur Mias Boot bewegt sich zu Tom. |
| C | Beide Boote bewegen sich aufeinander zu. |
| D | Kein Boot bewegt sich, denn Mia sitzt selbst im Boot. |

Spielt es mit den Händen nach, bevor ihr abstimmt.""")

T('Zwei Boote, ein Seil', """**Jetzt ziehen sie wirklich.** Probiert alle vier Fälle aus und sagt jedes Mal zuerst, was passiert.

[[Animation puboote]]

[[Klick]]

| Wer zieht? | Welches Boot bewegt sich? |
| nur Mia | [[+]] beide, gleich weit |
| nur Tom | [[+]] beide, gleich weit |
| Tom hat Steine im Boot | [[+]] beide, aber Toms Boot weniger weit |

[[Klick]]

> **Kräfte treten immer zu zweit auf.** Zieht Mia an Tom, dann zieht Tom gleich stark an Mia.
> Kraft und Gegenkraft sind **gleich groß** und zeigen in **entgegengesetzte Richtungen**.""")

T('Forschen: Zwei Federwaagen', """**Hängt zwei Kraftmesser ineinander und zieht.** Zeigt einer mehr als der andere, wenn nur eine Person zieht?

| | linker Kraftmesser | rechter Kraftmesser |
| nur links ziehen | | |
| nur rechts ziehen | | |
| beide ziehen | | |

[[Klick]]

**Ergebnis:** Beide zeigen immer **dasselbe**, egal wer zieht.

[[Klick]]

**Ohne Kraftmesser:** Zwei gleiche Gummiringe ineinanderhängen und ziehen. Beide werden immer gleich lang.""")

A('Übung 1', ['pu3-gk-tauzieh-mc', 'pu3-gk-paar-zuord', 'pu3-gk-luecke'])

T('Such die Gegenkraft', """**Schwimmen, Gehen, Fliegen: Ohne Gegenkraft kommt man nicht vom Fleck.** Fünf Bilder.

[[Animation pugegen]]

[[Klick]]

> Um voranzukommen, drückt man etwas **nach hinten**: den Boden, das Wasser oder Gas.
> Die Gegenkraft schiebt uns **nach vorne**.""")

T('Versuch: Die Ballonrakete', """**Ein Luftballon fährt an einer Schnur quer durch die Klasse.**

| | So geht es |
| 1 | Fädelt eine lange Schnur durch einen Strohhalm und spannt sie quer durch den Raum. |
| 2 | Blast einen Luftballon auf und haltet ihn zu. |
| 3 | Klebt ihn mit Klebeband an den Strohhalm und lasst los. |

[[Klick]]

**Wettbewerb:** Welche Gruppe kommt am weitesten? Ändert immer nur eine Sache: wie viel Luft, wie lang der Ballon, wie straff die Schnur.

[[Klick]]

Erklärt den Flug mit den Wörtern **Kraft** und **Gegenkraft**: [[+]] Der Ballon drückt die Luft nach hinten. Die Luft drückt den Ballon gleich stark nach vorne.""")

T('Warum heben sie sich nicht auf?', """**Wenn beide Kräfte gleich groß sind, müsste dann nicht alles stehen bleiben?** Diskutiert zu zweit.

[[Klick]]

| | wirkt auf |
| Mia zieht an Tom | [[+]] Tom |
| Tom zieht an Mia | [[+]] Mia |

[[Klick]]

> Kraft und Gegenkraft wirken auf **zwei verschiedene Körper**. Darum heben sie sich nicht auf.

[[Klick]]

**Und die Erde?** Springst du hoch, zieht dich die Erde herunter. Ziehst du auch die Erde an? [[+]] Ja, gleich stark. Aber sie hat so viel Masse, dass man nichts davon merkt.""")

A('Übung 2', ['pu3-gk-apfel-mc', 'pu3-gk-eis-mc', 'pu3-gk-wer-ein'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Kraft und Gegenkraft | immer gleich groß, entgegengesetzt |
> | Sie wirken auf | zwei verschiedene Körper |
> | Antrieb | nach hinten drücken, nach vorne kommen |
> | verschiedene Massen | Der leichtere Körper wird schneller. |

**Rückblick:** Bei den Booten war C richtig. Findest du heute auf dem Heimweg drei Beispiele für Kraft und Gegenkraft?""")

A('Selbsttest', ['pu3-gk-st-mc', 'pu3-gk-st-rakete-mc', 'pu3-gk-st-lkw-mc'])

L("""**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3 und 5.

| Ablauf | Minuten |
| Abstimmen | 10 |
| Zwei Boote, Merksatz | 20 |
| Zwei Federwaagen | 20 |
| Such die Gegenkraft | 15 |
| Ballonrakete | 40 |
| Warum heben sie sich nicht auf? | 15 |
| Üben | 30 |

**Material je Gruppe:** zwei Kraftmesser, lange Schnur, Strohhalm, Luftballon, Klebeband. Schön für die ganze Klasse: zwei Rollbretter oder Drehsessel mit Rollen und ein Seil.

**Das glauben viele:** „Der Stärkere zieht stärker.“ „Bei einem Zusammenstoß drückt der Lkw stärker auf das Auto als das Auto auf den Lkw.“ Die Kräfte sind gleich groß, die Folgen sind verschieden, weil die Massen verschieden sind.

**Hintergrund:** Das ist das Wechselwirkungsgesetz, das im Lehrplan ausdrücklich steht. Gewichtskraft und die Kraft des Bodens auf ein liegendes Buch sind **kein** solches Paar, denn beide wirken auf das Buch.

**Sicherheit:** Auf Rollbrettern sitzen, nicht stehen. Helm empfohlen.

**Berufe:** Raumfahrttechnik, Schiffbau, Sportwissenschaft.""")
PF('gegenkraft', 'Kraft und Gegenkraft',
   'Zwei Boote mit einem Seil, zwei Federwaagen, eine Ballonrakete: Kräfte treten immer zu zweit auf. Mit dem Spiel „Such die Gegenkraft“. Etwa 170 Minuten.',
   'Kräfte')
PK('gegenkraft', 'Kraft und Gegenkraft', ['pu3-gk-pk-zuord', 'pu3-gk-pk-sprung-mc', 'pu3-gk-pk-luecke', 'pu3-gk-pk-tab', 'pu3-gk-pk-magnet-mc', 'pu3-gk-pk-segel-mc'], 'Kräfte')

# ===================================================================================================================== 3.6
T('Was glaubst du?', """**Mit 30 km/h braucht ein Auto etwa 18 m, bis es steht. Wie viel braucht es mit 60 km/h?**

| | Meine Vermutung |
| A | auch ungefähr 18 m |
| B | ungefähr 25 m |
| C | ungefähr 36 m, also das Doppelte |
| D | ungefähr 54 m, also das Dreifache |

Schreitet die Länge, die ihr gewählt habt, auf dem Gang ab.""")

T('Wie schnell reagierst du?', """**Ein Lineal fällt, du fängst es.** Je weniger Zentimeter, desto schneller warst du.

| | So geht es |
| 1 | Jemand hält das Lineal oben. Du hältst Daumen und Zeigefinger bei 0 cm offen. |
| 2 | Es fällt ohne Vorwarnung. Du fängst es und liest ab. |
| 3 | Macht fünf Versuche. |
| 4 | Jetzt noch einmal: Dabei zählst du laut in Siebenerschritten. |

[[Klick]]

[[Animation pulineal]]

[[Klick]]

| gefangen bei | Zeit |
| 5 cm | 0,1 s |
| 11 cm | 0,15 s |
| 20 cm | 0,2 s |
| 31 cm | 0,25 s |

[[Klick]]

> Die **Reaktionszeit** ist die Zeit vom Sehen bis zum Handeln. Wer abgelenkt ist, reagiert **viel später**.""")

T('Der Ball auf der Straße', """**Ein Ball rollt auf die Straße. Kann das Auto noch anhalten?** Wählt Tempo und Situation, sagt zuerst, was passiert.

[[Animation puanhalt]]

[[Klick]]

> ~ Anhalteweg = Reaktionsweg + Bremsweg
> **Reaktionsweg:** Man hat die Gefahr gesehen, aber noch nicht gebremst.
> **Bremsweg:** Die Bremse wirkt.

[[Klick]]

| km/h | Reaktion | Bremsen | Summe |
| 30 | 9 m | 9 m | [[+]] 18 m |
| 60 | 18 m | 36 m | [[+]] 54 m |

[[Klick]]

> **Doppeltes Tempo:** doppelter Reaktionsweg, aber **vierfacher** Bremsweg.""")

A('Übung 1', ['pu3-vk-was-ein', 'pu3-vk-anhalt-tab', 'pu3-vk-ablenk-mc'])

T('Was macht den Weg länger?', """**Reaktionsweg oder Bremsweg?** Was wird jeweils länger? Überleg zuerst.

| | [[?]] Länger wird |
| Blick aufs Handy | [[?]] der Reaktionsweg |
| Müdigkeit, Alkohol | [[?]] der Reaktionsweg |
| nasse oder eisige Straße | [[?]] der Bremsweg |
| abgefahrene Reifen | [[?]] der Bremsweg |
| höheres Tempo | [[?]] beide |

[[Klick]]

**Ausprobieren:** Eine Sekunde aufs Handy schauen, und das Rad fährt mit 18 km/h weiter. Wie weit kommst du blind? [[+]] 18 km/h sind 5 m/s. Du fährst 5 m, ohne hinzuschauen. Schreitet es ab.""")

T('Helm, Gurt und Knautschzone', """**Alle drei machen dasselbe: Sie verlängern die Zeit beim Abbremsen.** Warum hilft das?

[[Klick]]

Der Kopf muss von seinem Tempo auf null kommen. Dauert das länger, ist die **Kraft kleiner**.

[[Klick]]

**Versuch:** Lasst ein rohes Ei aus 1 m Höhe fallen, einmal auf den Boden (in einem Sackerl) und einmal in eine Schachtel mit Zeitungspapier.

[[Klick]]

| | ohne Schutz | mit Helm |
| Der Kopf bremst auf | [[+]] wenigen Millimetern | [[+]] zwei bis drei Zentimetern |
| Die Kraft ist | [[+]] sehr groß | [[+]] viel kleiner |

[[Klick]]

> Ein Helm wirkt nur, wenn er **fest sitzt** und der Riemen **geschlossen** ist. Nach einem Sturz braucht man einen neuen.""")

A('Übung 2', ['pu3-vk-helm-luecke', 'pu3-vk-nass-mc', 'pu3-vk-handy-tab'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Reaktions­weg | Gefahr gesehen, noch nicht gebremst |
> | Bremsweg | von der Bremse bis zum Stehen |
> | doppeltes Tempo | Bremsweg viermal so lang |
> | Ablenkung | Reaktionsweg doppelt oder mehr |
> | Helm, Gurt | längeres Abbremsen, kleinere Kraft |

**Rückblick:** Richtig war D. Das überrascht fast alle. Erklär es jemandem zu Hause mit dem Auto deiner Familie als Beispiel.""")

A('Selbsttest', ['pu3-vk-st-mc', 'pu3-vk-st-weg-mc', 'pu3-vk-st-zone-mc'])

L("""**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3, 5 und 6.

| Ablauf | Minuten |
| Abstimmen und abschreiten | 10 |
| Reaktionszeit messen | 30 |
| Anhalteweg | 25 |
| Was macht den Weg länger? | 15 |
| Helm und Gurt, Eierversuch | 30 |
| Üben | 40 |

**Material:** je Zweiergruppe ein 30-cm-Lineal. Für den Eierversuch: Eier, Sackerl, Schachtel, Zeitungspapier.

**Das glauben viele:** „Doppelt so schnell heißt doppelt so langer Weg.“ „Mit dem Gurt kann man sich auch mit den Händen abstützen.“ Bei 50 km/h müsste man mehr als das Zwanzigfache seines Gewichts halten.

**Hintergrund:** Die Faustformeln aus der Fahrschule: Reaktionsweg = Tempo durch 10 mal 3, Bremsweg = Tempo durch 10 mal Tempo durch 10. Bei einer Notbremsung ist der Bremsweg ungefähr halb so lang.

**Fächer verbinden:** Verkehrs- und Mobilitätsbildung (fächerübergreifendes Thema), Mathematik, Bewegung und Sport.

**Achtung:** In manchen Klassen gibt es Kinder mit Unfällen in der Familie. Keine Unfallbilder zeigen.""")
PF('verkehr', 'Sicher unterwegs',
   'Die eigene Reaktionszeit messen, den Anhalteweg mit und ohne Ablenkung vergleichen, Helm und Gurt verstehen. Mit dem fallenden Lineal. Etwa 180 Minuten.',
   'Kräfte')
PK('verkehr', 'Sicher unterwegs', ['pu3-vk-pk-zuord', 'pu3-vk-pk-tab', 'pu3-vk-pk-kopfhoerer-mc', 'pu3-vk-pk-luecke', 'pu3-vk-pk-licht-mc', 'pu3-vk-pk-dreissig-mc'], 'Kräfte')
