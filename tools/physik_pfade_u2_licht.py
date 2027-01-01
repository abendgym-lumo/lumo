"""Physik 2. Klasse: 2.1 Warum sehen wir etwas?, 2.2 Wie Licht sich ausbreitet, 2.3 Schatten (01.01.2027). Aufgaben pu2-se-*, pu2-li-*, pu2-sc-* (physik_u2_licht.js)."""
from physik_pfade_ulib import BauU
B = BauU(2)
T, A, L, PF, PK = B.T, B.A, B.L, B.PF, B.PK

# ===================================================================================================================== 2.1
T('Was glaubst du?', """**Du sitzt in einem Keller ohne Fenster. Das Licht geht aus, es ist völlig dunkel. Vor dir sitzt eine weiße Katze. Was siehst du nach zehn Minuten?**

| | Meine Vermutung |
| A | die Katze, weil sie weiß ist |
| B | die Umrisse, weil sich die Augen an das Dunkel gewöhnen |
| C | nur ihre leuchtenden Augen |
| D | gar nichts |

Wie könnte man das ausprobieren?""")

T('Der Weg des Lichts', """**Lampe, Buch, Auge. Wann sieht man das Buch?** Tipp auf die Lampe, die Bretter und das Auge. Sag immer **vorher**, was passiert.

[[Animation pusehen]]

[[Klick]]

> Wir sehen etwas nur, wenn **Licht von dort in unser Auge** kommt.
> Das Auge sendet nichts aus, es **empfängt**.""")

T('Leuchtet es selbst?', """**Manche Dinge machen ihr Licht selbst, andere werfen nur Licht zurück.**

| | leuchtet selbst? |
| Sonne | [[+]] ja |
| Mond | [[+]] nein, er wirft Sonnenlicht zurück |
| Kerzen­flamme | [[+]] ja |
| Spiegel | [[+]] nein |
| Katzen­augen | [[+]] nein, sie werfen Licht besonders gut zurück |
| Handy­display | [[+]] ja |

[[Klick]]

> Was selbst Licht aussendet, heißt **Lichtquelle**.
> Alles andere sehen wir, weil es beleuchtet wird.""")

T('Forschen: die Schachtel mit dem Guckloch', """**Ein Schuhkarton, ein kleines Loch vorne, ein Loch mit Klappe oben.**

| | So geht es | Was sehe ich? |
| 1 | Legt ein Spielzeug hinein und macht den Deckel zu. | |
| 2 | Klappe oben zu: Schaut durch das Guckloch. | |
| 3 | Klappe öffnen und mit der Taschenlampe hineinleuchten. | |

[[Klick]]

Lasst jemanden raten, was in der Schachtel ist. Ab wann geht es?

[[Klick]]

**Bei der Katze im Keller war also D richtig.** Ganz ohne Licht sieht man nichts. In einem „dunklen“ Zimmer ist fast immer noch ein bisschen Licht.""")

A('Übung 1', ['pu2-se-quelle-ein', 'pu2-se-weg-mc', 'pu2-se-luecke'])

T('Sender, Weg, Empfänger', """**Beim Sehen gibt es immer drei Teile.** Fehlt einer, sieht man nichts.

| Sender | Weg | Empfänger |
| Lampe | Luft | Auge |
| Ampel | [[+]] Luft | [[+]] Auge des Fahrers |
| Fern­bedienung | [[+]] Luft | [[+]] Fernseher |
| Sonne | [[+]] Weltall, Luft | [[+]] Solarzelle |

[[Klick]]

Auch beim Reden ist es so: Mund, Luft, Ohr. Das kommt im Lernpfad „Wie wir hören“.""")

T('Siehst du mich?', """**In der Nacht ist das Licht der Scheinwerfer der Sender. Dein Gewand muss es zurückwerfen.** Aus welcher Entfernung sieht dich der Fahrer?

[[Animation pureflektor]]

[[Klick]]

| | sichtbar ab |
| dunkles Gewand | [[+]] 25 m |
| helles Gewand | [[+]] 40 m |
| Reflektor | [[+]] 140 m |

[[Klick]]

**Auftrag:** Wie viele Reflektoren sind auf deiner Schultasche, deiner Jacke, deinem Rad? Leuchte im dunklen Zimmer mit der Taschenlampe darauf.""")

A('Übung 2', ['pu2-se-sender-zuord', 'pu2-se-nacht-mc', 'pu2-se-mond-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Sehen | Licht kommt ins Auge |
> | Licht­quelle | leuchtet selbst |
> | beleuchtet | wirft Licht zurück |
> | Sender, Weg, Empfänger | Alle drei braucht man zum Sehen. |
> | Reflektor | 140 m statt 25 m |

**Rückblick:** Zeichne einen Apfel, eine Lampe und ein Auge. Zeichne mit Pfeilen ein, wie das Licht läuft.""")

A('Selbsttest', ['pu2-se-st-mc', 'pu2-se-st-apfel-mc', 'pu2-se-st-blick-mc'])

L("""**Zeit:** 3 Stunden. Kernweg: Schritte 1, 2, 4, 6 und 7.

| Ablauf | Minuten |
| Abstimmen | 5 |
| Der Weg des Lichts | 20 |
| Schachtel mit Guckloch | 30 |
| Lichtquellen, Sender und Empfänger | 20 |
| Sichtbar in der Nacht | 20 |
| Üben | 40 |

**Material je Gruppe:** Schuhkarton mit zwei Löchern, kleines Spielzeug, Taschenlampe. Dazu Reflektoren, ein heller und ein dunkler Stoff.

**Das glauben viele:** „Das Auge schickt einen Sehstrahl aus.“ „Im Dunkeln gewöhnen sich die Augen, dann sieht man alles.“ „Der Mond leuchtet selbst.“ Darum gehen die Pfeile in allen Zeichnungen **zum** Auge.

**Hintergrund:** Das Sender-Empfänger-Modell und die Sicherheit im Straßenverkehr stehen im Lehrplan. Die Entfernungen 25 m, 40 m und 140 m nennt der ÖAMTC. 40 m ist auch ungefähr der Anhalteweg bei 50 km/h nach der Faustformel.

**Fächer verbinden:** Biologie (Auge), Verkehrserziehung.""")
PF('sehen', 'Warum sehen wir etwas?',
   'Lampe, Buch, Auge: Licht muss ins Auge kommen. Mit Guckloch-Schachtel und der Frage, wer in der Nacht gesehen wird. Etwa 135 Minuten.',
   'Sehen und Licht')
PK('sehen', 'Warum sehen wir etwas?', ['pu2-se-pk-ein', 'pu2-se-pk-weg-luecke', 'pu2-se-pk-kino-mc', 'pu2-se-pk-tab', 'pu2-se-pk-rad-mc', 'pu2-se-pk-unsichtbar-mc'], 'Sehen und Licht')

# ===================================================================================================================== 2.2
T('Was glaubst du?', """**Im Kino sieht man manchmal einen hellen Streifen vom Projektor zur Leinwand. In sauberer Luft sieht man ihn nicht. Warum?**

| | Meine Vermutung |
| A | Licht ist unsichtbar. Man sieht nur den Staub, den es beleuchtet. |
| B | In sauberer Luft gibt es kein Licht. |
| C | Das Licht ist so schnell, dass man es nicht sieht. |
| D | Der Streifen ist ein Fehler im Projektor. |

Hast du so einen Streifen schon einmal gesehen, zum Beispiel im Wald oder im Nebel?""")

T('Ein Loch lässt Licht durch', """**Ein kleiner Punkt leuchtet in alle Richtungen. Was lässt die Blende durch?** Verändere das Loch und den Abstand.

[[Animation pubuendel]]

[[Klick]]

> Licht breitet sich **geradlinig** und **in alle Richtungen** aus.
> Was durch ein Loch kommt, heißt **Lichtbündel**.
> Ein ganz dünnes Bündel zeichnen wir als Linie: den **Lichtstrahl**.""")

T('Forschen: drei Karten mit Loch', """**Ist Licht wirklich so gerade wie eine Schnur?** Ihr braucht drei gleich große Karten mit einem Loch in der Mitte, Knetmasse und eine Taschenlampe.

| | So geht es | Kommt Licht durch? |
| 1 | Stellt die Karten hintereinander, alle Löcher in einer Linie. | [[+]] ja |
| 2 | Schiebt die mittlere Karte 2 cm zur Seite. | [[+]] nein |
| 3 | Zieht eine Schnur durch alle drei Löcher und spannt sie. Nehmt sie heraus und leuchtet wieder. | [[+]] ja |

[[Klick]]

**Und was macht den Lichtweg sichtbar?** Klopft über dem Lichtbündel zwei Tafelschwämme aus. [[+]] Der Staub wirft das Licht in euer Auge. Bei der Frage am Anfang war also A richtig.""")

A('Übung 1', ['pu2-li-gerade-mc', 'pu2-li-luecke', 'pu2-li-loch-mc'])

T('Wie schnell ist Licht?', """**Schätz zuerst: Wie lange braucht das Licht bis zum Mond? Und von der Sonne zu uns?**

[[Animation pulichtzeit]]

[[Klick]]

> Licht schafft **300 000 km in einer Sekunde**.
> Schneller ist nichts.

[[Klick]]

In einer Sekunde käme das Licht siebeneinhalb Mal um die Erde. Wenn du einen Blitz siehst, ist er also praktisch im selben Moment passiert.

[[Klick]]

**Zum Nachdenken:** Die Sonne, die du siehst, ist 8 Minuten alt. Was heißt das? [[+]] Das Licht ist vor gut 8 Minuten weggeflogen. Wir sehen sie so, wie sie damals war.""")

T('Was passiert, wenn Licht auftrifft?', """**Leuchte mit der Taschenlampe im dunklen Raum auf verschiedene Dinge.**

| Licht auf | Was passiert? | Name |
| weißes Papier | [[+]] geht in alle Rich­tungen zurück | [[+]] Streu­ung |
| Spiegel | [[+]] geht in **eine** Richtung zurück | [[+]] Refle­xion |
| Fenster­glas | [[+]] geht großteils durch | [[+]] durch­sichtig |
| schwarzen Stoff | [[+]] bleibt drinnen und macht ihn warm | [[+]] Ab­sorp­tion |

[[Klick]]

**Probier aus:** Halte ein weißes Blatt neben dein Gesicht und leuchte darauf. Dann nimm ein schwarzes. Was sieht dein Gegenüber? [[+]] Mit dem weißen Blatt wird dein Gesicht heller, weil das Papier Licht dorthin streut.""")

A('Übung 2', ['pu2-li-auftreff-zuord', 'pu2-li-zeit-tab', 'pu2-li-blitz-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Ausbreitung | geradlinig, in alle Richtungen |
> | Licht­bündel | Licht, das durch ein Loch kommt |
> | Licht­strahl | gedachte dünne Linie |
> | Tempo | 300 000 km in 1 s |
> | Streuung | zurück in alle Richtungen |
> | Reflexion | zurück in eine Richtung |

**Rückblick:** Erklär jemandem, warum man im Nebel die Lichtkegel der Autos sieht.""")

A('Selbsttest', ['pu2-li-st-mc', 'pu2-li-st-karten-mc', 'pu2-li-st-stern-mc'])

L("""**Zeit:** 3 Stunden. Kernweg: Schritte 1, 2, 3 und 5.

| Ablauf | Minuten |
| Abstimmen | 5 |
| Blende und Lichtbündel | 20 |
| Drei Karten | 25 |
| Wie schnell ist Licht? | 15 |
| Licht trifft auf Dinge | 25 |
| Üben | 40 |

**Material je Gruppe:** drei Karten mit Loch (alle gleich gelocht), Knetmasse, Schnur, Taschenlampe, kleiner Spiegel, weißes und schwarzes Papier.

**Das glauben viele:** „Licht bleibt bei der Lampe.“ „Lichtstrahlen kann man sehen.“ Sehen kann man nur, was Licht ins Auge streut.

**Hintergrund:** Geradlinig gilt, solange das Licht im selben Stoff bleibt. Beim Übergang in Wasser oder Glas knickt es, das kommt im Lernpfad „Linsen, Auge und optische Geräte“.

**Sicherheit:** Nie in die Sonne, in starke Lampen oder in Laser schauen. Laserpointer sind für diesen Versuch nicht nötig.""")
PF('lichtweg', 'Wie Licht sich ausbreitet',
   'Lichtbündel, drei Karten mit Loch und das Tempo des Lichts. Dazu: Was passiert, wenn Licht auf Papier, Spiegel, Glas oder schwarzen Stoff trifft? Etwa 130 Minuten.',
   'Sehen und Licht')
PK('lichtweg', 'Wie Licht sich ausbreitet', ['pu2-li-pk-ein', 'pu2-li-pk-luecke', 'pu2-li-pk-tab', 'pu2-li-pk-tunnel-mc', 'pu2-li-pk-kleid-mc', 'pu2-li-pk-galaxie-mc'], 'Sehen und Licht')

# ===================================================================================================================== 2.3
T('Was glaubst du?', """**Du machst mit der Hand ein Schattentier an der Wand. Wie wird der Schatten größer?**

| | Meine Vermutung |
| A | mit der Hand näher zur Wand |
| B | mit der Hand näher zur Lampe |
| C | mit einer stärkeren Lampe |
| D | Der Schatten ist immer so groß wie die Hand. |

Dunkelt den Raum ab und probiert es mit einer Taschenlampe.""")

T('Aus der Katze wird ein Monster', """**Die Katze geht auf die Lampe zu. Wie groß wird ihr Schatten?** Schätz bei 50 cm, dann schieb den Regler.

[[Animation puschatten]]

[[Klick]]

| Katze vor der Lampe | Schatten |
| 100 cm (an der Wand) | [[+]] 20 cm |
| 50 cm | [[+]] 40 cm |

[[Klick]]

> Ein **Schatten** entsteht, wo ein Gegenstand dem Licht im Weg ist.
> **Näher zur Lampe** heißt: größerer Schatten.""")

T('Schatten ist mehr als ein Bild', """**Hinter der Säule ist nicht nur an der Wand ein Schatten.** Schick Mia an der Wand entlang. Wann sieht sie die Lampe nicht?

[[Animation puraum]]

[[Klick]]

> Hinter dem Gegenstand ist ein ganzer **Schattenraum** ohne Licht.
> An der Wand sieht man nur das **Schattenbild**.

[[Klick]]

**Mit zwei Lampen:**

| Mia sieht | Hier ist |
| beide Lampen | [[+]] volles Licht |
| eine Lampe | [[+]] Halbschatten |
| keine Lampe | [[+]] Kern­schatten |""")

T('Forschen: Wo ist der Schattenraum?', """**Sucht den Schattenraum mit einem Blatt Papier ab.** Ihr braucht eine Lampe, einen Ball und ein weißes Blatt.

| | So geht es | Beobachtung |
| 1 | Haltet das Blatt knapp hinter den Ball. | |
| 2 | Geht mit dem Blatt langsam weiter weg. | |
| 3 | Schaltet eine zweite Lampe daneben ein. | |

[[Klick]]

Wie viele Schatten seht ihr bei zwei Lampen? Wo ist es am dunkelsten? [[+]] Zwei Schatten. Wo sie sich überdecken, ist der Kernschatten.""")

A('Übung 1', ['pu2-sc-gross-mc', 'pu2-sc-tab', 'pu2-sc-lampen-mc'])

T('Spiel: Wer war’s?', """**Ein Gegenstand, zwei Schatten.** Zeig mit den Fingern 1, 2 oder 3, bevor aufgelöst wird.

[[Animation puwerwars]]

[[Klick]]

**Selbst ein Rätsel bauen:** Halte einen Gegenstand hinter ein beleuchtetes Blatt Papier und dreh ihn. Wer errät ihn zuerst?""")

T('Schatten im Weltall', """**Auch Erde und Mond werfen Schatten, hunderttausende Kilometer lang.** Was sieht man von der Erde aus?

[[Animation pufinster]]

[[Klick]]

| | Wer steht in der Mitte? | Wann? |
| Sonnen­finsternis | [[+]] der Mond | [[+]] am Tag, bei Neumond |
| Mond­finsternis | [[+]] die Erde | [[+]] in der Nacht, bei Vollmond |

[[Klick]]

**Achtung:** Nie ohne spezielle Finsternisbrille in die Sonne schauen. Eine gewöhnliche Sonnenbrille genügt nicht.""")

A('Übung 2', ['pu2-sc-finster-ein', 'pu2-sc-uhr-luecke', 'pu2-sc-wolke-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Schatten­raum | der ganze Raum ohne Licht |
> | Schatten­bild | was man an der Wand sieht |
> | größer | näher zur Lampe |
> | Kern­schatten | von keiner Lampe beleuchtet |
> | Halb­schatten | nur von einer Lampe beleuchtet |

**Rückblick:** Im Stadion hat jeder Spieler vier Schatten. Warum? [[+]] Weil von vier Seiten Scheinwerfer leuchten.""")

A('Selbsttest', ['pu2-sc-st-mc', 'pu2-sc-st-baum-mc', 'pu2-sc-st-mond-mc'])

L("""**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 4 und 9.

| Ablauf | Minuten |
| Abstimmen, Schattentiere | 15 |
| Größe des Schattens | 20 |
| Schattenraum, zwei Lampen | 35 |
| Spiel „Wer war's?“ | 15 |
| Schatten im Weltall | 20 |
| Üben | 40 |

**Material je Gruppe:** zwei Taschenlampen, ein Ball, weißes Papier, verschiedene Gegenstände für das Rätsel.

**Das glauben viele:** „Der Schatten ist etwas, das aus dem Gegenstand herauskommt.“ „Der Schatten ist nur an der Wand.“ Das Absuchen mit dem Blatt hilft gegen beides.

**Hintergrund:** Schattenraum und Schattenbild stehen als Begriffe im Lehrplan. Echte Lampen sind nicht punktförmig, darum ist der Rand des Schattens verwaschen. Die Sonnenfinsternis vom 12. August 2026 war in Österreich nur teilweise zu sehen. Die nächste am 2. August 2027 ist in Nordafrika und Südspanien total, bei uns teilweise.

**Fächer verbinden:** Kunst (Schattentheater), Geografie (Sonnenuhr).""")
PF('schatten', 'Schatten',
   'Aus der Katze wird ein Monster: Schattenraum, Schattenbild, Kern- und Halbschatten, Finsternisse. Mit dem Spiel „Wer war’s?“. Etwa 150 Minuten.',
   'Sehen und Licht')
PK('schatten', 'Schatten', ['pu2-sc-pk-zuord', 'pu2-sc-pk-zeit-mc', 'pu2-sc-pk-luecke', 'pu2-sc-pk-tab', 'pu2-sc-pk-op-mc', 'pu2-sc-pk-mars-mc'], 'Sehen und Licht')
