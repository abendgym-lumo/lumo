"""Leichtere Fassungen, 2. Klasse (2.1 bis 2.10). Bauweise: physik_leicht_lib.py"""
from physik_leicht_lib import LL, W, mc, tb, lu, ei, zu

LL(2, 'sehen', 'se', {
 1: """**Es ist ganz dunkel. Kein Licht, kein Fenster. Vor dir sitzt eine weiße Katze. Was siehst du?**

| | Ich glaube |
| A | die Katze, weil sie weiß ist |
| B | nach einer Zeit die Umrisse |
| C | nur ihre Augen |
| D | gar nichts |

So kannst du beginnen: „Ich glaube …, weil …“

""" + W('der Sender', 'schickt Licht weg, zum Beispiel die Lampe', 'der Empfänger', 'bekommt das Licht, zum Beispiel das Auge', 'beleuchten', 'Licht auf etwas scheinen lassen'),
 2: """**Lampe, Buch, Auge. Wann sieht man das Buch?**

| | Tipp darauf |
| 1 | Schalte die Lampe ein und aus. |
| 2 | Stell ein Brett in den Weg. |
| 3 | Mach das Auge zu. |

[[Animation pusehen]]

[[Klick]]

> Wir sehen etwas nur, wenn **Licht von dort in unser Auge** kommt.""",
 3: """**Manche Dinge machen selbst Licht. Andere werfen Licht nur zurück.**

| | Macht es selbst Licht? |
| Sonne | [[+]] ja |
| Kerze | [[+]] ja |
| Handy | [[+]] ja |
| Mond | [[+]] nein |
| Spiegel | [[+]] nein |

[[Klick]]

> Was selbst Licht macht, heißt **Lichtquelle**.""",
 4: """**Ihr braucht einen Schuhkarton mit einem kleinen Loch vorne und einer Klappe oben.**

| | So geht es | Was sehe ich? |
| 1 | Legt ein Spielzeug hinein. Deckel zu! | |
| 2 | Klappe zu: Schaut durch das Loch. | |
| 3 | Klappe auf, Taschenlampe hinein: Schaut noch einmal. | |

[[Klick]]

**Bei der Katze war D richtig.** Ohne Licht sieht man gar nichts.""",
 6: """**Zum Sehen braucht man immer drei Teile.**

| Sender | Weg | Empfänger |
| Lampe | Luft | Auge |
| Ampel | Luft | [[+]] Auge |
| Fern­bedienung | Luft | [[+]] Fernseher |

[[Klick]]

Fehlt ein Teil, sieht man nichts.""",
 7: """**In der Nacht: Wer wird zuerst gesehen?** Wähle das Gewand und lass das Auto fahren.

[[Animation pureflektor]]

[[Klick]]

| | Das Auto sieht dich ab |
| dunkles Gewand | [[+]] 25 m |
| helles Gewand | [[+]] 40 m |
| Reflektor | [[+]] 140 m |

[[Klick]]

**Auftrag:** Zähl die Reflektoren auf deiner Schultasche.""",
 9: """> | Begriff | Merke |
> | Sehen | Licht kommt ins Auge. |
> | Licht­quelle | macht selbst Licht |
> | beleuchtet | wirft Licht zurück |
> | Reflektor | Man sieht dich schon aus 140 m. |

**Rückblick:** Zeichne eine Lampe, einen Apfel und ein Auge. Zeichne Pfeile: So läuft das Licht.""",
}, {
 'st-blick-mc': mc('Der Kasten', 'Der Kasten ist zu, innen ist es ganz dunkel. Im Kasten liegt ein roter Ball. Welche Farbe siehst du?', ['gar keine, ohne Licht sieht man nichts', 'Rot', 'Weiß'], ['Ohne Licht kommt nichts in dein Auge.', 'Auch Weiß braucht Licht.'], 'Kommt Licht vom Ball ins Auge?', 'Ohne Licht sieht man keine Farbe.'),
 'pk-tab': tb('Wer wird früher gesehen?', 'Ein Auto braucht 40 m zum Stehen. Wie viel Platz bleibt noch?', [['', 'sichtbar', 'Rest'], ['Reflektor', '140 m', '100 m'], ['helle Jacke', '60 m', '?20 m'], ['helles Gewand', '40 m', '?0 m']], 'sichtbar minus 40 m', '60 − 40 = 20 m; 40 − 40 = 0 m. Mit Reflektor bleibt am meisten Platz.'),
}, """**Darauf achten:** Viele denken, das Auge schickt etwas aus. Lassen Sie den Lichtweg immer mit dem Finger von der Lampe über das Buch zum Auge zeigen.""")

LL(2, 'lichtweg', 'li', {
 1: """**Im Nebel sieht man das Licht vom Auto als hellen Streifen. In sauberer Luft nicht. Warum?**

| | Ich glaube |
| A | Man sieht nur die Tröpfchen, auf die das Licht fällt. |
| B | In sauberer Luft gibt es kein Licht. |
| C | Das Licht ist zu schnell. |
| D | Die Scheinwerfer sind kaputt. |

So kannst du beginnen: „Ich glaube …, weil …“

""" + W('geradlinig', 'gerade wie eine Schnur', 'die Blende', 'eine Platte mit einem Loch', 'das Lichtbündel', 'das Licht, das durch das Loch kommt'),
 2: """**Was lässt die Blende durch?**

| | Probier aus |
| 1 | Mach das Loch kleiner. |
| 2 | Schieb die Blende weiter weg. |
| 3 | Wann ist der helle Fleck klein? |

[[Animation pubuendel]]

[[Klick]]

> Licht geht **geradlinig** und **in alle Richtungen**.
> Was durch das Loch kommt, heißt **Lichtbündel**.""",
 3: """**Ist Licht so gerade wie eine Schnur?** Ihr braucht drei Karten mit Loch, Knetmasse und eine Taschenlampe.

| | So geht es | Kommt Licht durch? |
| 1 | Alle Löcher in einer Linie. | [[+]] ja |
| 2 | Mittlere Karte zur Seite schieben. | [[+]] nein |
| 3 | Mit einer Schnur wieder gerade machen. | [[+]] ja |

[[Klick]]

Bei der Frage am Anfang war **A** richtig. Die Tröpfchen werfen das Licht in dein Auge.""",
 5: """**Wie lange braucht das Licht zum Mond? Und von der Sonne zu uns?** Schätz zuerst.

[[Animation pulichtzeit]]

[[Klick]]

| | Das Licht braucht |
| vom Mond | [[+]] gut 1 Sekunde |
| von der Sonne | [[+]] gut 8 Minuten |

[[Klick]]

> Licht schafft **300 000 km in einer Sekunde**. Schneller ist nichts.""",
 6: """**Leuchte mit der Taschenlampe auf vier Dinge.**

| Licht auf | Was passiert? |
| weißes Papier | [[+]] geht in alle Richtungen zurück |
| Spiegel | [[+]] geht in **eine** Richtung zurück |
| Fensterglas | [[+]] geht durch |
| schwarzer Stoff | [[+]] bleibt drinnen |

[[Klick]]

Halte ein weißes Blatt neben dein Gesicht und leuchte darauf. Was sehen die anderen? [[+]] Dein Gesicht wird heller.""",
 8: """> | Begriff | Merke |
> | Aus­breitung | geradlinig, in alle Richtungen |
> | Tempo | 300 000 km in 1 s |
> | Papier | Streuung: zurück in alle Richtungen |
> | Spiegel | Reflexion: zurück in eine Richtung |

**Rückblick:** Ergänze den Satz: „Im Nebel sieht man das Licht, weil …“""",
}, {
 'loch-mc': mc('Der helle Fleck', 'Der helle Fleck am Schirm soll kleiner werden. Was machst du?', ['das Loch kleiner machen', 'das Loch größer machen', 'eine hellere Lampe nehmen'], ['Dann wird der Fleck größer.', 'Dann wird er heller, aber nicht kleiner.'], 'Was lässt ein kleines Loch durch?', 'Ein kleineres Loch lässt ein dünneres Lichtbündel durch.'),
 'st-stern-mc': mc('Blitz und Donner', 'Was kommt zuerst bei dir an?', ['der Blitz', 'der Donner', 'beide gleichzeitig'], ['Schall ist viel langsamer als Licht.', 'Das gilt nur, wenn es direkt neben dir blitzt.'], 'Was ist schneller, Licht oder Schall?', 'Licht ist viel schneller als Schall.'),
}, """**Darauf achten:** „Licht ist unsichtbar“ klingt verrückt. Zeigen Sie es mit ausgeklopftem Kreidestaub, das überzeugt mehr als jede Erklärung.""")

LL(2, 'schatten', 'sc', {
 1: """**Du machst mit der Hand einen Schatten an der Wand. Wie wird der Schatten größer?**

| | Ich glaube |
| A | mit der Hand näher zur Wand |
| B | mit der Hand näher zur Lampe |
| C | mit einer stärkeren Lampe |
| D | Der Schatten ist immer gleich groß. |

Probiert es gleich aus!

""" + W('der Schatten', 'Hier kommt kein Licht hin.', 'der Kernschatten', 'ganz dunkel', 'der Halbschatten', 'nur halb dunkel'),
 2: """**Die Katze geht zur Lampe. Was macht ihr Schatten?** Schieb den Regler langsam.

[[Animation puschatten]]

[[Klick]]

| Die Katze ist | Der Schatten ist |
| bei der Wand | [[+]] klein |
| nahe bei der Lampe | [[+]] groß |

[[Klick]]

> Ein **Schatten** entsteht, wo etwas dem Licht im Weg ist.
> **Näher zur Lampe** heißt: größerer Schatten.""",
 3: """**Mia geht an der Wand entlang. Wann sieht sie die Lampe nicht?**

[[Animation puraum]]

[[Klick]]

> Hinter dem Gegenstand ist ein ganzer **Schattenraum** ohne Licht.

[[Klick]]

Mit zwei Lampen:

| Mia sieht | Hier ist |
| beide Lampen | [[+]] Licht |
| eine Lampe | [[+]] Halbschatten |
| keine Lampe | [[+]] Kernschatten |""",
 6: """**Ein Ding, zwei Schatten.** Zeig mit den Fingern 1, 2 oder 3.

[[Animation puwerwars]]

[[Klick]]

**Macht selbst ein Rätsel:** Haltet ein Ding hinter ein beleuchtetes Blatt. Wer errät es?""",
 7: """**Auch Erde und Mond haben Schatten.** Schau dir beide Finsternisse an.

[[Animation pufinster]]

[[Klick]]

| | In der Mitte steht |
| Sonnen­finsternis | [[+]] der Mond |
| Mond­finsternis | [[+]] die Erde |

[[Klick]]

**Achtung:** Schau nie ohne spezielle Brille in die Sonne!""",
 9: """> | Begriff | Merke |
> | Schatten | Hier kommt kein Licht hin. |
> | größer | näher zur Lampe |
> | Kern­schatten | von keiner Lampe beleuchtet |
> | Halb­schatten | nur von einer Lampe beleuchtet |

**Rückblick:** B war richtig. Ergänze: „Der Schatten wird größer, wenn …“""",
}, {
 'tab': tb('Doppelt so groß', 'Halber Abstand zur Lampe: Der Schatten ist doppelt so groß.', [['Abstand', 'Schatten'], ['100 cm', '10 cm'], ['50 cm', '?20 cm'], ['25 cm', '?40 cm']], 'Immer verdoppeln.', '20 cm, dann 40 cm.'),
 'st-mond-mc': mc('Der Schatten am Morgen', 'Am Abend steht die Sonne tief. Wie ist dein Schatten?', ['lang', 'kurz', 'weg'], ['Kurz ist er zu Mittag.', 'Solange die Sonne scheint, hast du einen Schatten.'], 'Denk an den Schulweg am Abend.', 'Tiefe Sonne: langer Schatten. Hohe Sonne: kurzer Schatten.'),
 'pk-luecke': lu('Schattentheater', 'Der Schatten wird groß, wenn die Figur nahe bei der {{Lampe|Wand}} ist. Er wird klein, wenn sie nahe beim {{Tuch|Licht}} ist. Ohne {{Licht|Ton}} gibt es keinen Schatten.', 'Denk an die Katze.', 'Lampe; Tuch; Licht.'),
}, """**Darauf achten:** Das Wort „Schattenraum“ mit einem Blatt Papier erlebbar machen: Wo wird das Blatt dunkel?""")

LL(2, 'tagnacht', 'tn', {
 1: """**Warum ist es im Sommer warm und im Winter kalt?**

| | Ich glaube |
| A | Im Sommer ist die Erde näher bei der Sonne. |
| B | Im Sommer brennt die Sonne stärker. |
| C | Im Sommer steht die Sonne höher, und die Tage sind länger. |
| D | Im Winter sind immer Wolken da. |

So kannst du beginnen: „Ich glaube …, weil …“

""" + W('sich drehen', 'im Kreis bewegen wie ein Kreisel', 'die Erdachse', 'eine gedachte Stange durch die Erde', 'schief', 'nicht gerade'),
 2: """**Geht wirklich die Sonne auf?** Dreh die Erde langsam. Wo ist Linz?

[[Animation putag]]

[[Klick]]

| Linz ist | In Linz ist |
| auf der Seite zur Sonne | [[+]] Tag |
| auf der anderen Seite | [[+]] Nacht |

[[Klick]]

> Die **Erde dreht sich** in 24 Stunden einmal um sich selbst.""",
 3: """**Der Globus ist die Erde, die Lampe ist die Sonne.** Klebt einen Punkt auf Linz.

| | So geht es |
| 1 | Dreht den Globus langsam. |
| 2 | Wann ist in Linz Tag? Wann ist Nacht? |
| 3 | Kippt die Achse zur Lampe: In Linz ist jetzt länger Tag. |

[[Klick]]

Sagt laut mit: „Jetzt ist in Linz Tag. Jetzt ist in Linz Nacht.“""",
 5: """**Die Erde wandert in einem Jahr um die Sonne. Ihre Achse ist schief.**

[[Animation pujahr]]

[[Klick]]

| In Linz | Juni | Dezember |
| Die Sonne steht | [[+]] hoch | [[+]] tief |
| Es ist hell | [[+]] 16 Stunden | [[+]] 8 Stunden |

[[Klick]]

> Die Erde braucht **ein Jahr** für einen Weg um die Sonne.
> Weil ihre **Achse schief** ist, gibt es Sommer und Winter.""",
 6: """**Warum wärmt die Sonne im Dezember so wenig?** Vergleiche die hellen Flecken.

[[Animation pusommer]]

[[Klick]]

| | Sommer | Winter |
| Licht kommt | [[+]] steil | [[+]] flach |
| Der Fleck ist | [[+]] klein und warm | [[+]] groß und kühl |

[[Klick]]

> **Sommer:** Sonne hoch, lange Tage.
> **Winter:** Sonne tief, kurze Tage.

Am Anfang war **C** richtig.""",
 8: """> | | Merke |
> | Tag und Nacht | Die Erde dreht sich um sich selbst: 24 h. |
> | ein Jahr | Die Erde wandert um die Sonne. |
> | Sommer | Sonne hoch, Tage lang |
> | Winter | Sonne tief, Tage kurz |

**Rückblick:** Spielt es nach. Eine Person ist die Sonne. Eine ist die Erde, dreht sich und geht um die Sonne.""",
}, {
 'schatten-mc': mc('Die Taschenlampe', 'Du leuchtest schräg auf ein Blatt. Wie ist der helle Fleck?', ['größer und schwächer', 'kleiner und stärker', 'gleich wie gerade'], ['Das ist so, wenn du gerade leuchtest.', 'Probier es aus: Der Fleck wird länger.'], 'So ist es auch mit der Sonne im Winter.', 'Das gleiche Licht verteilt sich auf mehr Platz.'),
 'st-pol-mc': mc('In Linz ist Mittag', 'In Linz ist Mittag. Was ist gerade auf der anderen Seite der Erde?', ['Nacht', 'auch Mittag', 'Sommer'], ['Die Sonne scheint immer nur auf eine Hälfte.', 'Nach Tag und Nacht war gefragt.'], 'Die Sonne beleuchtet nur eine Hälfte.', 'Auf der anderen Seite ist es dunkel.'),
 'pk-gerade-mc': mc('Wie lange dauert es?', 'Wie lange braucht die Erde für einen Weg um die Sonne?', ['ein Jahr', 'einen Tag', 'einen Monat'], ['In einem Tag dreht sie sich um sich selbst.', 'Ungefähr so lange braucht der Mond um die Erde.'], 'Von Geburtstag zu Geburtstag.', 'Ein Jahr sind rund 365 Tage.'),
}, """**Darauf achten:** „Näher bei der Sonne“ ist die häufigste Vorstellung. Anfang Jänner ist die Erde der Sonne am nächsten, und trotzdem ist bei uns Winter.""")

LL(2, 'mond', 'mo', {
 1: """**Heute sehen wir einen halben Mond. Warum ist die andere Hälfte dunkel?**

| | Ich glaube |
| A | Die Erde wirft einen Schatten darauf. |
| B | Dort scheint gerade keine Sonne hin. |
| C | Eine Wolke ist davor. |
| D | Die Hälfte vom Mond fehlt. |

So kannst du beginnen: „Ich glaube …, weil …“

""" + W('der Vollmond', 'Man sieht den ganzen Mond.', 'der Neumond', 'Man sieht den Mond nicht.', 'zunehmen', 'mehr werden', 'abnehmen', 'weniger werden'),
 2: """**Der Mond wandert um die Erde.** Links: Blick aus dem Weltall. Rechts: So sieht man ihn in Linz.

[[Animation pumond]]

[[Klick]]

> Die Sonne beleuchtet **immer eine Hälfte** vom Mond.
> Wir sehen davon einmal mehr, einmal weniger. Das sind die **Mondphasen**.""",
 3: """**Eine Lampe ist die Sonne. Eine Kugel ist der Mond. Dein Kopf ist die Erde.**

| | So geht es | Die Kugel ist |
| 1 | Halte die Kugel zur Lampe. | [[+]] dunkel: Neumond |
| 2 | Dreh dich ein Viertel nach links. | [[+]] halb hell: Halbmond |
| 3 | Dreh dich, bis die Lampe hinter dir ist. Kugel hoch! | [[+]] ganz hell: Vollmond |""",
 4: """**Von Neumond zu Neumond vergeht ungefähr ein Monat.**

| Tag | So heißt er | hell ist |
| 0 | Neumond | [[+]] nichts |
| 7 | Halbmond | [[+]] rechts |
| 15 | Vollmond | [[+]] alles |
| 22 | Halbmond | [[+]] links |

[[Klick]]

> **Rechts hell:** Der Mond **nimmt zu**.
> **Links hell:** Der Mond **nimmt ab**.""",
 6: """**Fünf Monde, fünf Fragen.** Hebt zuerst die Hand.

[[Animation puphase]]

[[Klick]]

**Auftrag:** Zeichne eine Woche lang jeden Abend den Mond. Schreib das Datum dazu.""",
 7: """**Die Erde ist ein Basketball. Dann ist der Mond ein Tennisball.** Wie weit ist er weg?

| | Ich glaube |
| A | 50 cm |
| B | 2 m |
| C | 7 m |

[[Klick]]

C ist richtig. Stellt es in der Klasse nach!

[[Klick]]

In echt ist der Mond **384 000 km** weit weg.""",
 9: """> | | Merke |
> | Mond | leuchtet nicht selbst |
> | immer | Eine Hälfte ist beleuchtet. |
> | Voll­mond | Wir sehen alles. |
> | Neu­mond | Wir sehen nichts. |
> | ein Durch­gang | etwa ein Monat |

**Rückblick:** B war richtig. Zeig es mit Lampe und Kugel.""",
}, {
 'finster-mc': mc('Mondfinsternis', 'Was passiert bei einer Mondfinsternis?', ['Der Mond ist im Schatten der Erde.', 'Der Mond ist hinter einer Wolke.', 'Die Sonne ist aus.'], ['Wolken machen keine Finsternis.', 'Die Sonne leuchtet immer.'], 'Wer steht in der Mitte?', 'Die Erde steht zwischen Sonne und Mond. Ihr Schatten fällt auf den Mond.'),
 'erde-mc': mc('Woher kommt das Licht?', 'Woher hat der Mond sein Licht?', ['von der Sonne', 'Er macht es selbst.', 'von der Erde'], ['Der Mond ist keine Lichtquelle.', 'Die Erde macht auch kein eigenes Licht.'], 'Der Mond wirft Licht nur zurück.', 'Die Sonne beleuchtet den Mond.'),
 'st-form-mc': mc('Rechts hell', 'Du siehst eine schmale Sichel, rechts hell. Was passiert in den nächsten Tagen?', ['Der Mond wird breiter.', 'Der Mond wird schmäler.', 'Der Mond bleibt gleich.'], ['Das wäre links hell.', 'Er ändert sich jeden Tag ein wenig.'], 'Rechts hell heißt zunehmend.', 'Der Mond nimmt zu, bis Vollmond ist.'),
 'st-vollmond-mc': mc('Wie lange?', 'Heute ist Vollmond. Wann ist wieder Vollmond?', ['in etwa einem Monat', 'morgen', 'in einem Jahr'], ['Morgen schaut er fast gleich aus, aber er nimmt schon ab.', 'So lange braucht die Erde um die Sonne.'], 'Ein ganzer Durchgang.', 'Nach 29 bis 30 Tagen.'),
 'pk-luecke': lu('Die Mondphasen', 'Bei Vollmond sehen wir {{alles|nichts}}. Bei Neumond sehen wir {{nichts|alles}}. Ist der Mond rechts hell, {{nimmt er zu|nimmt er ab}}. Ist er links hell, {{nimmt er ab|nimmt er zu}}.', 'Rechts hell: zunehmend.', 'Alles; nichts; nimmt er zu; nimmt er ab.'),
}, """**Darauf achten:** Mondphase und Mondfinsternis werden oft verwechselt. Beim Nachspielen mit der Kugel beides zeigen: Kugel hoch (Vollmond), Kugel im Kopfschatten (Finsternis).""")

LL(2, 'hoeren', 'ho', {
 1: """**Jemand ruft dich. Was kommt vom Mund bis zu deinem Ohr?**

| | Ich glaube |
| A | Luft, wie ein Wind |
| B | ein Zittern der Luft |
| C | kleine Schallteilchen |
| D | nichts |

Leg die Hand auf deinen Hals und summ. Was spürst du?

""" + W('schwingen', 'schnell hin und her zittern', 'der Schall', 'das Zittern, das wir hören', 'die Frequenz', 'wie oft etwas in einer Sekunde zittert'),
 2: """**Schau nur auf das rote Teilchen.** Kommt es beim Ohr an?

[[Animation puschall]]

[[Klick]]

> **Schall** ist ein Zittern (eine **Schwingung**), das weiterwandert.
> Die Teilchen selbst bleiben fast am Platz.

[[Klick]]

| | Die Teilchen zittern |
| laut | [[+]] weit |
| leise | [[+]] nur wenig |
| hoher Ton | [[+]] sehr schnell |
| tiefer Ton | [[+]] langsam |""",
 5: """**Wie kommt der Schall ins Gehirn?** Tipp die Stationen der Reihe nach an.

[[Animation puohr]]

[[Klick]]

| | Station |
| 1 | [[+]] Gehörgang |
| 2 | [[+]] Trommelfell: zittert mit |
| 3 | [[+]] kleine Knochen |
| 4 | [[+]] Schnecke |
| 5 | [[+]] Gehirn: Jetzt hörst du! |""",
 6: """**Wie hohe Töne hörst du?** Alle heben die Hand. Wer nichts mehr hört, gibt sie herunter.

[[Animation puton]]

[[Klick]]

> Wie oft etwas in einer Sekunde schwingt, heißt **Frequenz**. Man misst sie in **Hertz** (Hz).
> Menschen hören bis etwa 20 000 Hz.

[[Klick]]

Ältere Menschen hören hohe Töne schlechter.""",
 7: """**Zähl die Sekunden zwischen Blitz und Donner.** 3 Sekunden heißt: 1 km weit weg.

| Zeit | So weit weg |
| 3 s | 1 km |
| 6 s | [[+]] 2 km |
| 9 s | [[+]] 3 km |

[[Klick]]

Im Weltall ist keine Luft. Hört man dort etwas? [[+]] Nein, dort ist es ganz still. Es gibt nichts, was zittern kann.""",
 9: """> | Begriff | Merke |
> | Schall | ein Zittern, das weiter­wandert |
> | laut | Es zittert weit. |
> | hoch | Es zittert schnell. |
> | Tempo | 1 km in 3 s |
> | ohne Luft | kein Schall |

**Rückblick:** B war richtig. Stellt euch in eine Reihe und gebt einen leichten Schubs weiter. Was wandert? Wer bleibt am Platz?""",
}, {
 'donner-tab': tb('Blitz und Donner', '3 Sekunden sind 1 km.', [['Zeit', 'Entfernung'], ['3 s', '1 km'], ['6 s', '?2 km'], ['12 s', '?4 km']], 'Teile die Sekunden durch 3.', '6 : 3 = 2 km; 12 : 3 = 4 km.'),
 'st-eisen-mc': mc('Am Mond', 'Zwei Astronautinnen stehen am Mond. Dort ist keine Luft. Eine klatscht. Was hört die andere?', ['nichts', 'ein lautes Klatschen', 'ein leises Klatschen'], ['Ohne Luft kommt nichts an.', 'Gar nichts, auch nicht leise.'], 'Was muss zittern, damit man etwas hört?', 'Ohne Luft gibt es keinen Schall. Sie reden über Funk.'),
 'pk-echo-mc': mc('Das Echo', 'Du rufst gegen einen Berg und hörst deinen Ruf noch einmal. Warum?', ['Der Schall kommt vom Berg zurück.', 'Jemand am Berg ruft zurück.', 'Der Berg hat einen Lautsprecher.'], ['Das kann sein, heißt aber nicht Echo.', 'Ein Berg braucht dafür keine Technik.'], 'Wie ein Ball, der zurückprallt.', 'Der Schall prallt ab und kommt zurück.'),
}, """**Darauf achten:** „Luft strömt zum Ohr“ ist eine hartnäckige Vorstellung. Die Schubs-Reihe im Rückblick hilft mehr als jeder Text, am besten schon nach Schritt 2 machen.""")

LL(2, 'schutz', 'sz', {
 1: """**Du stehst im Konzert ganz nahe bei der Box. Wie lange ist das sicher?**

| | Ich glaube |
| A | so lange ich will |
| B | 4 Stunden |
| C | 15 Minuten |
| D | nur eine Sekunde |

Hat es nach lauter Musik schon einmal in deinem Ohr gepfiffen?

""" + W('die Lautstärke', 'wie laut etwas ist', 'das Dezibel (dB)', 'damit misst man die Lautstärke', 'UV-Licht', 'unsichtbares Licht von der Sonne, macht Sonnenbrand'),
 2: """**Geh mit Mia weiter weg von der Box.** Was passiert mit der sicheren Zeit?

[[Animation pulaut]]

[[Klick]]

| Abstand | sicher |
| 1 m | [[+]] 15 Minuten |
| 2 m | [[+]] 1 Stunde |
| 4 m | [[+]] 4 Stunden |

[[Klick]]

> **Lautstärke** misst man in **Dezibel** (dB).
> Ab **85 dB** wird es auf Dauer gefährlich.""",
 3: """**Tief im Ohr sitzen feine Härchen. Sie melden dem Gehirn den Ton.**

Denk an eine Wiese:

| Was passiert? | Das Gras |
| Du gehst einmal darüber. | [[+]] steht wieder auf |
| Hundert Leute trampeln darauf. | [[+]] bleibt liegen |

[[Klick]]

> Kaputte Härchen **wachsen nicht nach**.

[[Klick]]

Pfeift es im Ohr? Dann brauchen deine Ohren **Ruhe**. Ist es am nächsten Tag nicht weg, geh zum Arzt.""",
 6: """**Auch Augen brauchen Schutz.**

| Gefahr | So schützt du dich |
| Sonne am Schnee | [[+]] Sonnenbrille mit „UV 400“ |
| in die Sonne schauen | [[+]] nie! |
| Laserpointer | [[+]] nie auf Menschen richten |
| lange am Bildschirm | [[+]] oft in die Ferne schauen |

[[Klick]]

> Kauf nur Sonnenbrillen mit **UV 400**.""",
 8: """> | | Merke |
> | Laut­stärke | misst man in dB |
> | ab 85 dB | auf Dauer gefährlich |
> | Ohren | leiser, weiter weg, kürzer |
> | Augen | UV 400, nie in die Sonne schauen |

**Rückblick:** C war richtig. Macht ein Plakat: drei Tipps für das nächste Konzert.""",
}, {
 'halb-tab': tb('Immer halb so lang', 'Je 3 dB mehr darfst du nur halb so lang zuhören.', [['Lautstärke', 'sichere Zeit'], ['85 dB', '8 h'], ['88 dB', '4 h'], ['91 dB', '?2 h'], ['94 dB', '?1 h']], 'Immer halbieren: 8, 4, …', '2 Stunden, dann 1 Stunde.'),
 'st-ski-mc': mc('Am Schnee', 'Warum brauchst du beim Skifahren eine Sonnenbrille?', ['Der Schnee wirft viel Licht zurück.', 'Der Schnee ist kalt.', 'Die Skier glänzen.'], ['Die Kälte schadet den Augen nicht so.', 'Das ist nur ein kleiner Teil.'], 'Von wo kommt das Licht noch, außer von oben?', 'Das Licht kommt von oben und vom Schnee.'),
}, """**Darauf achten:** Keine Angst machen, sondern Regeln üben: leiser, weiter weg, kürzer. Ohrstöpsel zum Ausprobieren mitbringen.""")

LL(2, 'bilder', 'bi', {
 1: """**Ein dunkles Zimmer mit einem winzigen Loch im Fensterladen. Was sieht man innen an der Wand?**

| | Ich glaube |
| A | nur einen hellen Punkt |
| B | die Straße, aber auf dem Kopf |
| C | die Straße, ganz normal |
| D | gar nichts |

So kannst du beginnen: „Ich glaube …, weil …“

""" + W('der Schirm', 'Hier sieht man das Bild, zum Beispiel auf Papier.', 'scharf', 'gut zu sehen, nicht verschwommen', 'der Winkel', 'sagt, wie schräg etwas ist'),
 2: """**Eine Schachtel mit einem Loch ist schon eine Kamera.**

| | Probier aus |
| 1 | Mach das Loch größer und kleiner. |
| 2 | Schieb die Kerze näher. |

[[Animation pulochkamera]]

[[Klick]]

> Licht geht geradeaus durch das Loch. Darum steht das Bild **auf dem Kopf**.

[[Klick]]

| Loch | Bild |
| klein | [[+]] scharf, aber dunkel |
| groß | [[+]] hell, aber verschwommen |""",
 5: """**Das Licht prallt vom Spiegel ab wie ein Ball.** Stell den Winkel ein und triff das Ziel.

[[Animation puspiegel]]

[[Klick]]

> **Reflexionsgesetz:** Einfallswinkel = Reflexionswinkel.
> So schräg, wie das Licht kommt, geht es auch wieder weg.""",
 6: """**Mia steht vor dem Spiegel. Wo ist ihr Spiegelbild?** Schieb Mia vor und zurück.

[[Animation pubild]]

[[Klick]]

| Mia steht | Das Bild ist hinter dem Spiegel |
| 1 m davor | [[+]] 1 m |
| 2 m davor | [[+]] 2 m |

[[Klick]]

> Das Spiegelbild ist **gleich groß** und **gleich weit** hinter dem Spiegel.""",
 7: """**Der Fahrer im Lkw sieht im Spiegel nicht alles.** Was er nicht sieht, heißt **toter Winkel**.

[[Klick]]

> Siehst du im Spiegel die Augen vom Fahrer **nicht**, dann sieht er dich auch nicht.

[[Klick]]

| Was tust du neben einem Lkw? | |
| rechts daneben stehen | [[+]] gefährlich! |
| dahinter warten | [[+]] richtig |
| Augen im Spiegel suchen | [[+]] richtig |""",
 9: """> | Begriff | Merke |
> | Loch­kamera | Das Bild steht auf dem Kopf. |
> | kleines Loch | scharf, aber dunkel |
> | Spiegel | Winkel hinein = Winkel hinaus |
> | Spiegel­bild | gleich groß, gleich weit dahinter |
> | toter Winkel | Augen im Spiegel suchen |

**Rückblick:** B war richtig. Ergänze: „Das Bild steht auf dem Kopf, weil …“""",
}, {
 'winkel-tab': tb('Gleiche Winkel', 'So schräg hinein, so schräg hinaus.', [['hinein', 'hinaus'], ['40°', '40°'], ['25°', '?25°'], ['?60°', '60°']], 'Beide Winkel sind gleich.', '25° und 60°.'),
 'st-dist-mc': mc('Vor dem Spiegel', 'Du stehst 2 m vor dem Spiegel. Wie weit hinter dem Spiegel ist dein Bild?', ['2 m', '1 m', '4 m'], ['Es ist gleich weit wie du.', '4 m ist der Abstand von dir zum Bild.'], 'Gleich weit wie du davor.', 'Das Bild ist 2 m hinter dem Spiegel.'),
 'st-ecke-mc': mc('Der Ball und der Spiegel', 'Das Licht kommt sehr schräg auf den Spiegel. Wie geht es weg?', ['genauso schräg', 'gerade zurück', 'gar nicht'], ['Gerade zurück geht es nur, wenn es gerade kommt.', 'Ein Spiegel schluckt kaum Licht.'], 'Wie ein Ball vom Boden.', 'Winkel hinein = Winkel hinaus.'),
 'pk-tab': tb('Spiegelbild', 'Wie weit ist das Bild hinter dem Spiegel?', [['Du stehst davor', 'Bild dahinter'], ['1 m', '1 m'], ['3 m', '?3 m'], ['?5 m', '5 m']], 'Immer gleich weit.', '3 m und 5 m.'),
}, """**Darauf achten:** Beim toten Winkel in den Hof gehen: ein Auto der Lehrkraft, ein Kind am Steuer (Motor aus, Schlüssel weg), die anderen stellen sich rundherum auf. Wen sieht es im Spiegel?""")

LL(2, 'linsen', 'ln', {
 1: """**Eine Münze liegt im Häferl. Du siehst sie gerade nicht mehr. Jetzt gießt jemand Wasser hinein. Was passiert?**

| | Ich glaube |
| A | Nichts. |
| B | Man sieht die Münze plötzlich. |
| C | Die Münze schwimmt. |
| D | Das Wasser wird zum Spiegel. |

Probiert es aus: Eine Person schaut, eine gießt langsam.

""" + W('die Linse', 'ein rundes, gewölbtes Stück Glas', 'die Brechung', 'Das Licht knickt.', 'die Netzhaut', 'der „Schirm“ hinten im Auge'),
 2: """**Gieß Wasser hinein. Schau auf den Weg vom Licht.**

[[Animation pumuenze]]

[[Klick]]

> Geht Licht **schräg** aus dem Wasser in die Luft, dann **knickt** es. Das heißt **Brechung**.

[[Klick]]

Steck einen Trinkhalm ins Wasser. Was siehst du? [[+]] Er schaut geknickt aus.""",
 3: """**Eine Lupe ist eine Sammellinse.** Schieb den Schirm, bis das Bild scharf ist.

[[Animation pulinse]]

[[Klick]]

> Eine **Sammellinse** sammelt das Licht von einem Punkt wieder in **einem Punkt**.
> Dann ist das Bild **hell und scharf**.""",
 4: """**Ihr braucht eine Lupe und ein weißes Blatt.** Stellt euch weit weg vom Fenster.

| | So geht es |
| 1 | Haltet das Blatt an die Wand gegenüber vom Fenster. |
| 2 | Haltet die Lupe davor und bewegt sie langsam. |
| 3 | Stopp, wenn das Bild scharf ist! |

[[Klick]]

Was seht ihr? [[+]] das Fenster, klein und auf dem Kopf

[[Klick]]

**Achtung:** Nie mit der Lupe in die Sonne schauen! Papier kann brennen.""",
 6: """**Dein Auge ist wie eine Kamera.** Setz den Augen die richtige Brille auf.

[[Animation puauge]]

[[Klick]]

| Kamera | Auge |
| Linse | [[+]] Augenlinse |
| Loch | [[+]] Pupille |
| Chip | [[+]] Netzhaut |

[[Klick]]

> **Kurzsichtig:** Man sieht Nahes gut, Fernes schlecht.
> **Weitsichtig:** Man sieht Fernes gut, Nahes schlecht.
> Eine **Brille** hilft beiden.""",
 7: """**Wofür braucht man das?**

| Gerät | Es hilft |
| Mikroskop | [[+]] ganz Kleines sehen |
| Fernrohr | [[+]] ganz Fernes sehen |
| Handy­kamera | [[+]] Fotos machen |
| Überwachungs­kamera | [[+]] Diebe finden |

[[Klick]]

**Redet darüber:** Soll am Schulhof eine Kamera hängen? „Ich bin dafür, weil …“ „Ich bin dagegen, weil …“""",
 9: """> | Begriff | Merke |
> | Brechung | Das Licht knickt. |
> | Sammel­linse | sammelt Licht in einem Punkt |
> | Auge | Pupille, Linse, Netz­haut |
> | kurz­sichtig | sieht Nahes gut |
> | weit­sichtig | sieht Fernes gut |

**Rückblick:** B war richtig. Ergänze: „Man sieht die Münze, weil das Licht …“""",
}, {
 'bild-mc': mc('Scharf stellen', 'Das Bild auf dem Blatt ist verschwommen. Was machst du?', ['die Lupe langsam vor und zurück bewegen', 'das Licht ausschalten', 'ein größeres Blatt nehmen'], ['Dann siehst du gar nichts mehr.', 'Die Größe vom Blatt ist egal.'], 'So war es beim Forschen.', 'Der Abstand zwischen Lupe und Blatt muss passen.'),
 'st-fisch-mc': mc('Im Schwimmbad', 'Das Wasser im Schwimmbad schaut seicht aus. Wie tief ist es wirklich?', ['tiefer, als es ausschaut', 'seichter, als es ausschaut', 'genau so tief'], ['Umgekehrt! Spring nie in Wasser, das du nicht kennst.', 'Das Licht knickt, darum täuscht man sich.'], 'Das Licht knickt am Wasser.', 'Wegen der Brechung wirkt Wasser seichter, als es ist.'),
 'pk-tab': tb('Unter dem Mikroskop', '100-fach heißt: 100-mal so groß.', [['in echt', 'Vergrößerung', 'sieht aus wie'], ['1 mm', '10-fach', '10 mm'], ['2 mm', '10-fach', '?20 mm'], ['1 mm', '50-fach', '?50 mm']], 'Malnehmen.', '2 · 10 = 20 mm; 1 · 50 = 50 mm.'),
}, """**Darauf achten:** Die Wörter kurzsichtig und weitsichtig mit Brillen aus der Klasse erklären (freiwillig): Durch welche Brille schaut die Schrift kleiner aus? Das ist die für Kurzsichtige.""")

LL(2, 'farben', 'fa', {
 1: """**Im Zimmer leuchtet nur eine rote Lampe. Welche Farbe hat dort ein grünes Blatt?**

| | Ich glaube |
| A | grün |
| B | rot |
| C | fast schwarz |
| D | gelb |

So kannst du beginnen: „Ich glaube …, weil …“

""" + W('der Scheinwerfer', 'eine starke Lampe auf der Bühne', 'verschlucken', 'behalten, nicht zurückwerfen', 'das Spektrum', 'die Farben vom Regenbogen nebeneinander'),
 2: """**Schalte nur das rote Licht ein.** Welche Farbe haben jetzt die Dinge?

[[Animation pufarbe]]

[[Klick]]

| Im roten Licht | |
| weißes T-Shirt | [[+]] rot |
| rote Tomate | [[+]] rot |
| grünes Blatt | [[+]] fast schwarz |

[[Klick]]

> Ein **rotes** Ding wirft nur **rotes** Licht zurück.
> Fehlt diese Farbe im Licht, schaut es schwarz aus.""",
 3: """**Was passiert, wenn zwei Lampen zusammen leuchten?** Schau auf das weiße T-Shirt.

| Licht | ergibt |
| Rot + Grün | [[+]] Gelb |
| Rot + Blau | [[+]] Magenta (Pink) |
| Grün + Blau | [[+]] Cyan (Türkis) |
| Rot + Grün + Blau | [[+]] Weiß |

[[Klick]]

**Versuch:** Setz einen winzigen Wassertropfen auf ein weißes Handydisplay. Was siehst du? [[+]] kleine rote, grüne und blaue Punkte""",
 5: """**Ein Prisma ist ein Stück Glas mit drei Ecken. Was macht es mit weißem Licht?**

[[Animation puprisma]]

[[Klick]]

> In weißem Licht stecken **alle Farben**:
> Rot, Orange, Gelb, Grün, Blau, Violett.

[[Klick]]

| Daneben liegt | |
| bei Rot | [[+]] Infrarot: Das spürst du als Wärme. |
| bei Violett | [[+]] Ultraviolett: Das macht Sonnenbrand. |""",
 6: """**Nehmt eine alte CD und leuchtet darauf.** Welche Farben seht ihr?

| Licht | Farben |
| vom Fenster | |
| Handylampe | |
| Kerze | |

[[Klick]]

Wer macht beim Regenbogen die Farben? [[+]] Die Regentropfen. Jeder Tropfen ist wie ein kleines Prisma.""",
 8: """> | | Merke |
> | weißes Licht | Darin stecken alle Farben. |
> | rotes Ding | wirft nur Rot zurück |
> | schwarz | verschluckt alles |
> | weiß | wirft alles zurück |
> | Handy | mischt Rot, Grün und Blau |

**Rückblick:** C war richtig. Ergänze: „Das Blatt ist schwarz, weil im Licht kein …“""",
}, {
 'bogen-mc': mc('Der Regenbogen', 'Wann siehst du einen Regenbogen?', ['wenn die Sonne scheint und es regnet', 'wenn es nur regnet', 'in der Nacht'], ['Man braucht auch Sonnenlicht.', 'Da fehlt die Sonne.'], 'Was braucht man: Licht und …?', 'Sonne im Rücken, Regen vor dir.'),
 'st-tv-mc': mc('Die Farben am Display', 'Welche drei Farben haben die kleinen Punkte am Handydisplay?', ['Rot, Grün, Blau', 'Rot, Gelb, Blau', 'Schwarz, Weiß, Grau'], ['Das sind die Farben im Malkasten.', 'Damit kann man kein Gelb machen.'], 'Denk an den Wassertropfen.', 'Aus Rot, Grün und Blau macht das Display alle Farben.'),
 'pk-folie-mc': mc('Rote Folie', 'Du schaust durch eine rote Folie. Was lässt die Folie durch?', ['nur rotes Licht', 'nur grünes Licht', 'alle Farben'], ['Dann wäre es eine grüne Folie.', 'Dann wäre die Folie durchsichtig.'], 'Welche Farbe hat die Folie?', 'Die rote Folie verschluckt alle anderen Farben.'),
}, """**Darauf achten:** Farbmischen mit Licht und mit Malfarben ist verschieden. Beim Malen werden Mischungen dunkler, beim Licht heller.""")
