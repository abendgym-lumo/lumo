"""Physik 3. Klasse, Themengebiet Stromkreis, Lernpfad 3.8 „Der Stromkreis“ (Probekapitel, 01.01.2027). Aufgaben pu3-sk-* (physik_u3_strom.js)."""
from physik_pfade_ulib import BauU
B = BauU(3)
T, A, L, PF, PK = B.T, B.A, B.L, B.PF, B.PK

# ===================================================================================================================== 3.8
T('Was glaubst du?', """**Eine Lampe hängt mit zwei Kabeln an einer Batterie und leuchtet. Wie viel Strom fließt im zweiten Kabel zur Batterie zurück?**

| | Meine Vermutung |
| A | Keiner. Ein Kabel zur Lampe würde reichen. |
| B | Weniger. Die Lampe verbraucht einen Teil. |
| C | Gleich viel wie im ersten Kabel. |
| D | Mehr als im ersten Kabel. |

Überleg zuerst allein. Dann vergleicht ihr zu zweit und stimmt mit Handzeichen ab.

**Schreib deinen Buchstaben ins Heft.** Am Ende schauen wir nach.""")

T('Bring das Lämpchen zum Leuchten', """**Ihr habt eine Flachbatterie, ein Lämpchen und zwei Kabel.** Wie viele Arten findet ihr, das Lämpchen zum Leuchten zu bringen?

| Zu zweit | |
| 1 | Probiert verschiedene Anschlüsse aus. |
| 2 | Zeichnet jeden Versuch ins Heft, auch die, bei denen es dunkel bleibt. |
| 3 | Vergleicht: Was haben alle Versuche gemeinsam, bei denen es leuchtet? |

[[Klick]]

> **Vorsicht, Kurzschluss:** Verbinde nie die beiden Blechzungen der Batterie direkt mit einem Kabel. Kabel und Batterie werden heiß.
> Nimm für Versuche immer eine Batterie, **nie die Steckdose**.""")

T('Leuchtet es?', """**Sieben Schaltungen. Entscheide jedes Mal zuerst, dann drück.**

[[Animation puleuchtet]]

[[Klick]]

Was müssen alle Schaltungen haben, bei denen es leuchtet? Ergänze im Heft: „Das Lämpchen leuchtet nur, wenn …“""")

T('Der geschlossene Kreis', """**Wo geht der Strom in der Lampe?** Fahr den Weg mit dem Finger nach.

[[Bild pu-sk-lampe]]

[[Klick]]

Ein Lämpchen hat zwei Anschlüsse: den **Fußpunkt** unten und das **Gewinde** an der Seite. Dazwischen liegt der Glühdraht. Nur wenn der Strom durch ihn durchgeht, leuchtet er.

[[Klick]]

> **Stromkreis:** Strom fließt nur, wenn der Kreis **geschlossen** ist: von einem Pol der Batterie durch die Lampe zum anderen Pol.
> Ein **Schalter** öffnet und schließt den Kreis.""")

T('Schaltplan zeichnen', """**Kabel und Batterien genau zu zeichnen dauert lang.** Darum gibt es Zeichen, die auf der ganzen Welt verstanden werden.

[[Bild pu-sk-plan]]

[[Klick]]

| Bauteil | Zeichen |
| Batterie | [[+]] [[Skizze pu-sz-batterie]] |
| Lampe | [[+]] [[Skizze pu-sz-lampe]] |
| Schalter (offen) | [[+]] [[Skizze pu-sz-schalter]] |
| Kabel | [[+]] [[Skizze pu-sz-kabel]] |

[[Klick]]

**Im Heft:** Zeichne den Schaltplan deiner Schaltung von vorhin. Kabel zeichnet man mit dem Lineal, Ecken sind rechte Winkel.""")

A('Übung 1', ['pu3-sk-zeichen-zuord', 'pu3-sk-finger-mc', 'pu3-sk-haus-mc'])

T('Was fließt da eigentlich?', """**In Metallen gibt es winzige Teilchen, die sich bewegen können: die Elektronen.** Bleiben welche in der Lampe stecken? Schau auf die beiden Zähler.

[[Animation pukreis]]

[[Klick]]

| | vor der Lampe | nach der Lampe |
| Elektronen | [[+]] gleich viele | [[+]] gleich viele |

[[Klick]]

Die Elektronen sind **immer** im Draht, auch wenn kein Strom fließt. Die Batterie schiebt sie nur an. Weil alle gleichzeitig losgehen, leuchtet die Lampe sofort. Jedes einzelne Elektron wandert dabei ganz langsam, nur etwa 1 mm in der Sekunde oder weniger.

[[Klick]]

> **Elektrischer Strom** ist wandernde Ladung. In Metallen wandern **Elektronen**.
> Sie gehen in der Lampe **nicht** verloren.""")

T('Und was kommt dann bei der Lampe an?', """**Die Lampe wird hell und warm, und die Batterie ist irgendwann leer. Irgendetwas wird also abgegeben. Was?**

[[Animation pukette]]

[[Klick]]

| Fahrrad | Stromkreis |
| deine Beine | [[+]] Batterie |
| Kette | [[+]] Elektronen |
| Hinterrad | [[+]] Lampe |
| Die Kette kommt ganz zurück. | [[+]] Alle Elektronen kommen zurück. |

[[Klick]]

> Die Batterie gibt **Energie** ab, nicht Strom. Die Lampe wandelt die Energie in Licht und Wärme um.
> Der Strom ist vor und nach der Lampe **gleich groß**.

[[Klick]]

**Kein Modell stimmt ganz.** Was ist beim Stromkreis anders als bei der Fahrradkette? Findet zu zweit einen Unterschied.

| | [[?]] Zum Beispiel |
| Was sieht man? | [[?]] Die Kette sieht man, Elektronen nicht. |
| Was, wenn es abreißt? | [[?]] Die Kette fällt herunter. Die Elektronen bleiben im Draht, sie stehen nur still. |""")

T('Forschen: Was leitet den Strom?', """**Eine Lücke im Kreis, acht Gegenstände.** Bei welchen leuchtet die Lampe? Schreib zuerst deine Vermutung auf.

[[Animation puleiter]]

[[Klick]]

So sieht ein Protokoll aus. Übertrag es ins Heft und such dir selbst noch zwei Gegenstände aus.

| Gegenstand | Vermutung | Ergebnis |
| Eisennagel | | |
| Holzstab | | |
| Bleistiftmine | | |

[[Klick]]

> **Leiter** lassen den Strom durch: alle **Metalle**, auch Grafit (die Bleistiftmine) und dein Körper.
> **Nichtleiter** lassen ihn nicht durch: Kunststoff, Glas, trockenes Holz, Gummi. Darum sind Kabel mit Kunststoff überzogen.""")

T('Zwei Lampen, zwei Möglichkeiten', """**Bei einer alten Lichterkette sind alle Lämpchen dunkel, wenn eines kaputt ist. Zu Hause brennt das Licht in der Küche weiter, auch wenn die Lampe im Bad kaputt ist. Was ist anders?**

[[Animation lichterkette]]

[[Klick]]

| | Lichterkette | zu Hause |
| Name | [[+]] Serien­schaltung | [[+]] Parallel­schaltung |
| Wege für den Strom | [[+]] ein einziger | [[+]] jede Lampe hat ihren eigenen |
| Eine Lampe kaputt | [[+]] alle dunkel | [[+]] die anderen leuchten weiter |""")

A('Übung 2', ['pu3-sk-ampere-mc', 'pu3-sk-leiter-ein', 'pu3-sk-verbrauch-luecke'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Stromkreis | Er muss geschlossen sein: von einem Pol zum anderen. |
> | Strom | In Metallen wandern Elektronen. |
> | Vor und nach der Lampe | gleich viel Strom |
> | Die Lampe | wandelt Energie um, sie verbraucht keine Elektronen |
> | Leiter und Nichtleiter | Metalle leiten, Kunststoff und Glas nicht |
> | Serie und parallel | ein Weg für alle, oder jede Lampe mit eigenem Weg |

**Rückblick:** Welchen Buchstaben hast du am Anfang aufgeschrieben? Richtig ist C. Erklär in einem Satz, warum B nicht stimmt, obwohl es viele glauben.""")

A('Selbsttest', ['pu3-sk-st-mc', 'pu3-sk-st-plan-mc', 'pu3-sk-st-mia-mc'])

L("""**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 4, 7 und 8.

| Ablauf | Minuten |
| Abstimmen (Schritt 1) | 5 |
| Lämpchen zum Leuchten bringen | 15 |
| Spiel „Leuchtet es?“, Merksatz | 15 |
| Schaltplan | 10 |
| Elektronen und Fahrradkette | 20 |
| Leiter und Nichtleiter mit Protokoll | 25 |
| Zwei Lampen | 10 |

**Material je Gruppe:** Flachbatterie 4,5 V, Glühlämpchen 3,5 V ohne Fassung, zwei Kabel mit Krokodilklemmen, Büroklammer, Nagel, Alufolie, Holzstab, Plastiklineal, Bleistift (an beiden Enden gespitzt). Erst danach Fassungen austeilen, sonst sieht niemand die zwei Anschlüsse.

**Das glauben viele:** „Ein Kabel genügt.“ „Die Lampe verbraucht Strom.“ „Der Strom muss erst bis zur Lampe rinnen.“ Diese Sätze nicht gleich verbessern, sondern mit Schritt 7 prüfen lassen.

**Hintergrund:** „Stromverbrauch“ ist Alltagssprache und meint Energie. Messgeräte zeigen vor und nach der Lampe denselben Wert. Die technische Stromrichtung (Plus nach Minus) ist umgekehrt zur Bewegung der Elektronen. Das muss hier noch nicht vorkommen. Serien- und Parallelschaltung nur beschreiben, nicht rechnen.

**Sicherheit:** Kurzschluss vermeiden, keine Lithium-Akkus verwenden. Nie an der Steckdose.""")
PF('stromkreis', 'Der Stromkreis',
   'Ein Lämpchen zum Leuchten bringen, Schaltplan zeichnen, Elektronen zählen, Leiter und Nichtleiter erforschen. Mit dem Spiel „Leuchtet es?“. Etwa 150 Minuten.',
   'Stromkreis')
PK('stromkreis', 'Der Stromkreis', ['pu3-sk-pk-wo-mc', 'pu3-sk-pk-stoff-ein', 'pu3-sk-pk-klingel-luecke', 'pu3-sk-pk-weihnacht-mc', 'pu3-sk-pk-kette-zuord', 'pu3-sk-pk-taschenlampe-mc', 'pu3-sk-pk-messen-mc'], 'Stromkreis')
