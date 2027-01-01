"""Physik 2. Klasse: 2.8 Lochkamera und Spiegel, 2.9 Linsen, Auge und optische Geräte, 2.10 Farben und Spektrum (01.01.2027). Aufgaben pu2-bi-*, pu2-ln-*, pu2-fa-* (physik_u2_optik.js)."""
from physik_pfade_ulib import BauU
B = BauU(2)
T, A, L, PF, PK = B.T, B.A, B.L, B.PF, B.PK

# ===================================================================================================================== 2.8
T('Was glaubst du?', """**Ein stockfinsteres Zimmer mit einem winzigen Loch im Fensterladen. Draußen scheint die Sonne. Was sieht man innen an der Wand gegenüber?**

| | Meine Vermutung |
| A | nur einen hellen Punkt |
| B | die Straße und die Häuser, aber auf dem Kopf |
| C | die Straße und die Häuser, ganz normal |
| D | gar nichts |

Das hat man schon vor über tausend Jahren beobachtet.""")

T('Vom Leuchtpunkt zum Bildpunkt', """**Eine Schachtel mit einem Loch, das ist schon eine Kamera.** Verändere zuerst das Loch, dann den Abstand der Kerze.

[[Animation pulochkamera]]

[[Klick]]

> Jeder Punkt der Kerze schickt Licht durch das Loch. Aus einem **Leuchtpunkt** wird ein **Bildpunkt**.
> Weil das Licht geradeaus geht, steht das Bild **auf dem Kopf**.

[[Klick]]

| Loch | Bild |
| klein | [[+]] scharf, aber dunkel |
| groß | [[+]] hell, aber verschwommen |""")

T('Forschen: Baut eine Lochkamera', """**Ihr braucht eine Dose oder Kartonröhre, Alufolie, Butterpapier, Gummiringe und eine Nadel.**

| | So geht es |
| 1 | Eine Seite mit Alufolie schließen, mit der Nadel ein Loch in die Mitte stechen. |
| 2 | Die andere Seite mit Butterpapier bespannen, das ist der Schirm. |
| 3 | Schwarzes Papier um den Schirm wickeln, damit es dort dunkel ist. |
| 4 | Auf ein helles Fenster oder eine Kerze richten. |

[[Klick]]

Was passiert, wenn du das Fenster von links nach rechts anschaust? Und wenn du ein zweites Loch stichst? [[+]] Das Bild wandert verkehrt herum. Mit zwei Löchern siehst du zwei Bilder.""")

A('Übung 1', ['pu2-bi-kopf-mc', 'pu2-bi-loch-luecke', 'pu2-bi-groesse-mc'])

T('Der Spiegel: Triff das Ziel', """**Das Licht prallt vom Spiegel ab wie ein Ball vom Boden.** Stell den Winkel so ein, dass du das Ziel triffst. Schätz zuerst!

[[Animation puspiegel]]

[[Klick]]

> **Reflexionsgesetz:** Einfallswinkel = Reflexionswinkel.
> Man misst beide Winkel vom **Lot** aus.""")

T('Wo ist das Spiegelbild?', """**Mia steht 1,5 m vor dem Spiegel. Wo scheint ihr Spiegelbild zu stehen?**

[[Animation pubild]]

[[Klick]]

> Das Spiegelbild ist **gleich groß** und **gleich weit** hinter dem Spiegel wie du davor.

[[Klick]]

**Zum Ausprobieren:** Wie groß muss ein Spiegel sein, damit du dich ganz siehst? [[+]] Halb so groß wie du. Der blaue Teil in der Animation genügt, egal wie weit weg du stehst.""")

T('Der tote Winkel', """**Im Auto, im Bus und im Lkw sieht der Fahrer mit den Spiegeln nicht alles.** Was er nicht sieht, heißt toter Winkel.

[[Klick]]

Warum kann dich der Lkw-Fahrer nicht sehen, wenn du rechts neben ihm stehst? [[+]] Von dir kommt kein Licht über den Spiegel in sein Auge.

[[Klick]]

> **Merksatz für die Straße:** Siehst du im Spiegel die Augen des Fahrers **nicht**, dann sieht er dich auch nicht.

[[Klick]]

Warum stimmt das? [[+]] Der Lichtweg ist in beide Richtungen derselbe.""")

A('Übung 2', ['pu2-bi-winkel-tab', 'pu2-bi-spiegel-mc', 'pu2-bi-lkw-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Loch­kamera | Bild steht auf dem Kopf |
> | kleines Loch | scharf, aber dunkel |
> | Reflexions­gesetz | Einfallswinkel = Reflexionswinkel |
> | Spiegel­bild | gleich groß, gleich weit dahinter |
> | toter Winkel | Augen im Spiegel suchen |

**Rückblick:** B war richtig. Zeichne das Zimmer mit dem Loch und zwei Lichtstrahlen: einen vom Dach eines Hauses, einen von der Straße.""")

A('Selbsttest', ['pu2-bi-st-mc', 'pu2-bi-st-dist-mc', 'pu2-bi-st-ecke-mc'])

L("""**Zeit:** 4 Stunden. Kernweg: Schritte 1 bis 3, 5, 6 und 7.

| Ablauf | Minuten |
| Abstimmen, Lochkamera am Beamer | 20 |
| Lochkamera bauen | 45 |
| Spiegel, Ziel treffen | 20 |
| Spiegelbild | 20 |
| Toter Winkel | 15 |
| Üben | 45 |

**Material je Gruppe:** Kartonröhre oder Dose ohne Boden, Alufolie, Butterpapier, Gummiringe, Nadel, schwarzes Papier. Kleiner Spiegel, Taschenlampe, Geodreieck.

**Das glauben viele:** „Der Spiegel vertauscht links und rechts.“ Er vertauscht vorne und hinten: Was von dir wegzeigt, zeigt im Spiegel zu dir. „Aus größerer Entfernung sehe ich im Spiegel mehr von mir.“ Der Ausschnitt bleibt gleich.

**Hintergrund:** Leuchtpunkt und Bildpunkt sind Lehrplanbegriffe. Der schiefe Winkel wird immer vom Lot aus gemessen, das ist der häufigste Fehler.

**Sicherheit:** Mit dem Spiegel nie jemandem Sonnenlicht ins Gesicht lenken.""")
PF('bilder', 'Lochkamera und Spiegel',
   'Eine Kamera aus einer Dose bauen, mit Licht ein Ziel treffen und verstehen, was ein toter Winkel ist. Etwa 165 Minuten.',
   'Spiegel und Linsen')
PK('bilder', 'Lochkamera und Spiegel', ['pu2-bi-pk-ein', 'pu2-bi-pk-luecke', 'pu2-bi-pk-tab', 'pu2-bi-pk-rettung-mc', 'pu2-bi-pk-peri-mc', 'pu2-bi-pk-see-mc'], 'Spiegel und Linsen')

# ===================================================================================================================== 2.9
T('Was glaubst du?', """**Eine Münze liegt am Boden eines Häferls. Du schaust so, dass der Rand sie gerade verdeckt. Jetzt gießt jemand Wasser hinein. Was passiert?**

| | Meine Vermutung |
| A | Nichts, der Rand ist ja noch immer im Weg. |
| B | Die Münze wird sichtbar, obwohl sich nichts bewegt hat. |
| C | Die Münze schwimmt nach oben. |
| D | Das Wasser wird zum Spiegel, man sieht sich selbst. |

Probiert es zu dritt aus: eine schaut, eine hält die Münze fest, einer gießt.""")

T('Licht knickt', """**Gieß langsam Wasser hinein und verfolge den Weg des Lichts.**

[[Animation pumuenze]]

[[Klick]]

> Geht Licht **schräg** von Wasser oder Glas in Luft, ändert es an der Grenze seine Richtung. Das heißt **Brechung**.

[[Klick]]

Darum schaut ein Trinkhalm im Glas geknickt aus. Und darum ist das Wasser im Schwimmbad tiefer, als es wirkt.""")

T('Die Sammellinse', """**Eine Linse aus Glas bricht das Licht so, dass es wieder zusammenkommt.** Schieb den Schirm, bis das Bild scharf ist.

[[Animation pulinse]]

[[Klick]]

| Kerze | scharfes Bild |
| weit weg | [[+]] nahe bei der Linse, klein |
| nahe | [[+]] weit weg von der Linse, groß |

[[Klick]]

> Eine **Sammellinse** sammelt das Licht eines Leuchtpunkts wieder in **einem Bildpunkt**.
> Anders als das kleine Loch lässt sie viel Licht durch: Das Bild ist **hell und scharf**.""")

T('Forschen: Fenster auf Papier', """**Ihr braucht nur eine Lupe und ein weißes Blatt.** Stellt euch weit weg vom Fenster.

| | So geht es | Beobachtung |
| 1 | Haltet das Blatt an die Wand gegenüber vom Fenster und die Lupe davor. | |
| 2 | Bewegt die Lupe langsam vor und zurück, bis etwas scharf wird. | |
| 3 | Messt den Abstand zwischen Lupe und Blatt. | |
| 4 | Haltet die Lupe halb mit der Hand zu. Was ändert sich am Bild? | |

[[Klick]]

Bei 4 glauben viele, dass das halbe Bild fehlt. [[+]] Es bleibt ganz, es wird nur dunkler. Jeder Teil der Linse macht das ganze Bild.

[[Klick]]

**Achtung:** Nie mit der Lupe in die Sonne schauen, und nie Sonnenlicht damit sammeln. Papier kann brennen.""")

A('Übung 1', ['pu2-ln-brech-mc', 'pu2-ln-luecke', 'pu2-ln-bild-mc'])

T('Dein Auge ist eine Kamera', """**Vorne eine Linse, hinten die Netzhaut als Schirm.** Was ist bei Kurzsichtigen anders? Setz ihnen die Brille auf.

[[Animation puauge]]

[[Klick]]

| Kamera | Auge |
| Linse | [[+]] Augenlinse und Hornhaut |
| Blende | [[+]] Pupille |
| Chip | [[+]] Netzhaut |

[[Klick]]

> Wer **kurzsichtig** ist, sieht Nahes gut und braucht eine **Zerstreuungslinse**.
> Wer **weitsichtig** ist, braucht eine **Sammellinse**.

[[Klick]]

Auch auf der Netzhaut steht das Bild auf dem Kopf. Dein Gehirn dreht es um.""")

T('Optische Geräte', """**Was bringen sie, und was muss man bedenken?**

| Gerät | Nutzen | Risiko |
| Mikro­skop | [[+]] zeigt Bakterien | [[+]] kaum eines |
| Glas­faser | [[+]] schnelles Inter­net, Blick in den Magen | [[+]] kaum eines |
| Handy­kamera | [[+]] Erin­nerungen, Video­anruf | [[+]] Bilder ohne Erlaub­nis |
| Über­wa­chungs­kamera | [[+]] klärt Straf­taten auf | [[+]] Man wird beob­achtet. |

[[Klick]]

**Redet darüber:** Soll am Schulhof eine Kamera hängen? Jede Gruppe sammelt zwei Gründe dafür und zwei dagegen.""")

A('Übung 2', ['pu2-ln-auge-zuord', 'pu2-ln-brille-ein', 'pu2-ln-foto-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Brechung | Licht knickt beim Übergang in einen anderen Stoff |
> | Sammel­linse | sammelt Licht in einem Bildpunkt |
> | Auge | Linse, Pupille, Netzhaut |
> | kurz­sichtig | Zerstreu­ungs­linse |
> | weit­sichtig | Sammel­linse |

**Rückblick:** B war richtig. Zeichne das Häferl mit Wasser und den geknickten Lichtweg.""")

A('Selbsttest', ['pu2-ln-st-mc', 'pu2-ln-st-auge-mc', 'pu2-ln-st-fisch-mc'])

L("""**Zeit:** 4 Stunden. Kernweg: Schritte 1 bis 4, 6 und 9.

| Ablauf | Minuten |
| Münze im Häferl | 20 |
| Licht knickt | 10 |
| Sammellinse am Beamer | 20 |
| Fenster auf Papier | 30 |
| Auge und Brille | 20 |
| Optische Geräte, Diskussion | 25 |
| Üben | 45 |

**Material je Gruppe:** Häferl (nicht durchsichtig), Münze, Wasserkrug, Lupe (Brennweite 10 bis 20 cm), weißes Papier, Lineal.

**Das glauben viele:** „Halbe Linse, halbes Bild.“ „Das Auge sendet etwas aus.“ „Die Brille macht alles größer.“

**Hintergrund:** In der Animation hat die Linse 20 cm Brennweite. Beim Auge bricht die Hornhaut das Licht stärker als die Linse. Die Linse stellt auf nah und fern scharf. Weitsichtige junge Menschen können das oft ausgleichen und merken es nur an müden Augen.

**Berufe:** Augenoptik, Fotografie, Feinoptik.

**Fächer verbinden:** Biologie (Auge), Digitale Grundbildung (Recht am eigenen Bild).""")
PF('linsen', 'Linsen, Auge und optische Geräte',
   'Die Münze, die plötzlich auftaucht, ein Fenster auf Papier und die Frage, was eine Brille macht. Etwa 170 Minuten.',
   'Spiegel und Linsen')
PK('linsen', 'Linsen, Auge und optische Geräte', ['pu2-ln-pk-zuord', 'pu2-ln-pk-luecke', 'pu2-ln-pk-tab', 'pu2-ln-pk-tropfen-mc', 'pu2-ln-pk-beamer-mc', 'pu2-ln-pk-halb-mc'], 'Spiegel und Linsen')

# ===================================================================================================================== 2.10
T('Was glaubst du?', """**In einem finsteren Raum leuchtet nur eine rote Lampe. Welche Farbe hat dort ein grünes Blatt?**

| | Meine Vermutung |
| A | grün, denn Blätter sind immer grün |
| B | rot |
| C | fast schwarz |
| D | gelb |

Schreib deinen Buchstaben auf. Gleich kannst du es testen.""")

T('Bühne frei', """**Drei Scheinwerfer, fünf Dinge.** Sag vorher an, welche Farbe jedes Ding haben wird.

[[Animation pufarbe]]

[[Klick]]

| | im weißen Licht | nur rotes Licht |
| weißes T-Shirt | weiß | [[+]] rot |
| Tomate | rot | [[+]] rot |
| Blatt | grün | [[+]] fast schwarz |

[[Klick]]

> Ein **rotes** Ding wirft nur **rotes** Licht zurück und verschluckt den Rest.
> Eine Farbe sieht man nur, wenn sie im Licht auch **enthalten** ist.""")

T('Aus Rot und Grün wird Gelb', """**Mischt man farbiges Licht, wird es immer heller.** Probier es auf der Bühne aus, schau dabei auf das weiße T-Shirt.

| Licht | ergibt |
| Rot + Grün | [[+]] Gelb |
| Rot + Blau | [[+]] Magenta (Pink) |
| Grün + Blau | [[+]] Cyan (Türkis) |
| Rot + Grün + Blau | [[+]] Weiß |

[[Klick]]

**Versuch:** Setz mit dem Finger einen winzigen Wassertropfen auf ein weißes Handydisplay. Er wirkt wie eine Lupe. Was siehst du? [[+]] Lauter kleine rote, grüne und blaue Punkte. Daraus macht das Display alle Farben.""")

A('Übung 1', ['pu2-fa-rot-mc', 'pu2-fa-misch-zuord', 'pu2-fa-tab'])

T('Was steckt im weißen Licht?', """**Ein Prisma ist ein dreieckiges Stück Glas. Was macht es mit weißem Licht?** Teste danach rotes und blaues Licht.

[[Animation puprisma]]

[[Klick]]

> Weißes Licht besteht aus **allen Farben**. Zerlegt man es, entsteht das **Spektrum**:
> Rot, Orange, Gelb, Grün, Blau, Violett.

[[Klick]]

Neben Rot liegt **Infrarot** (spürt man als Wärme), neben Violett **Ultraviolett** (macht Sonnenbrand). Beides können wir nicht sehen. Drück auf „Was ist daneben?“.""")

T('Forschen: Regenbogen von der CD', """**Nehmt eine alte CD und leuchtet darauf.** Vergleicht verschiedene Lampen.

| Licht | Welche Farben sehe ich? |
| Tageslicht vom Fenster | |
| LED-Lampe | |
| Handylampe | |
| Kerze | |

[[Klick]]

**Regenbogen:** Stell dich mit dem Rücken zur Sonne und sprüh Wasser in die Luft. Was übernimmt die Arbeit des Prismas? [[+]] Die Wassertropfen. Sie brechen das Sonnenlicht und werfen es zu dir zurück.""")

A('Übung 2', ['pu2-fa-prisma-mc', 'pu2-fa-spek-luecke', 'pu2-fa-bogen-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | weißes Licht | enthält alle Farben |
> | Spektrum | Rot, Orange, Gelb, Grün, Blau, Violett |
> | Körper­farbe | Was nicht verschluckt wird, kommt zurück. |
> | schwarz | verschluckt alles |
> | weiß | wirft alles zurück |
> | Display | mischt Rot, Grün und Blau |

**Rückblick:** C war richtig. Warum soll man Gewand vor dem Kauf bei Tageslicht anschauen?""")

A('Selbsttest', ['pu2-fa-st-mc', 'pu2-fa-st-banane-mc', 'pu2-fa-st-tv-mc'])

L("""**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1, 2, 3, 5 und 8.

| Ablauf | Minuten |
| Abstimmen, Bühne | 25 |
| Farben mischen, Wassertropfen | 20 |
| Prisma | 15 |
| CD und Lampen | 30 |
| Üben | 45 |

**Material je Gruppe:** alte CD, verschiedene Lampen, rotes und grünes Transparentpapier, farbige Gegenstände, Pipette oder Trinkhalm für den Wassertropfen. Ein Prisma für die Klasse.

**Das glauben viele:** „Das Prisma färbt das Licht.“ „Farbe steckt im Gegenstand.“ „Rot und Grün gibt Braun.“ Das gilt für Malfarben, die Licht verschlucken, nicht für Licht.

**Hintergrund:** Die Animation rechnet nur mit drei Farben (Rot, Grün, Blau), so wie ein Display und wie die drei Sorten Zapfen im Auge. Die Banane wird im grünen Licht darum grün. Echte Farben hängen vom ganzen Spektrum ab.

**Fächer verbinden:** Kunst (Mischen von Malfarben dagegenhalten), Biologie (Zapfen im Auge, Rot-Grün-Schwäche).

**Rücksicht:** Rund 8 von 100 Buben und weniger als 1 von 100 Mädchen unterscheiden Rot und Grün schlecht. Farben immer auch benennen.""")
PF('farben', 'Farben und Spektrum',
   'Im roten Licht ist das Blatt schwarz. Farben mischen auf der Bühne, weißes Licht zerlegen mit Prisma und CD. Etwa 135 Minuten.',
   'Farben und Spektrum')
PK('farben', 'Farben und Spektrum', ['pu2-fa-pk-ein', 'pu2-fa-pk-luecke', 'pu2-fa-pk-tab', 'pu2-fa-pk-fleisch-mc', 'pu2-fa-pk-folie-mc', 'pu2-fa-pk-uv-mc'], 'Farben und Spektrum')
