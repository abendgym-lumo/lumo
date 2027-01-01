"""Physik 3. Klasse: 3.13 Energie bleibt erhalten, 3.14 Was steckt in meinem Gerät? (01.01.2027). Aufgaben pu3-en-*, pu3-ge-* (physik_u3_energie.js)."""
from physik_pfade_ulib import BauU
B = BauU(3)
T, A, L, PF, PK = B.T, B.A, B.L, B.PF, B.PK

# ===================================================================================================================== 3.13
T('Was glaubst du?', """**Eine schwere Kugel hängt an einer langen Schnur. Tom hält sie an seine Nase, lässt los und bleibt stehen. Die Kugel schwingt weg und kommt zurück. Was passiert?**

| | Meine Vermutung |
| A | Sie trifft seine Nase mit voller Wucht. |
| B | Sie kommt fast bis zur Nase und dreht wieder um. |
| C | Sie kommt höher zurück und fliegt über seinen Kopf. |
| D | Sie bleibt auf der anderen Seite oben. |

Hättest du den Mut, stehen zu bleiben?""")

T('Die Kugel vor der Nase', """**Schau auf die grüne Linie: Wie hoch kommt die Kugel?** Probier dann auch, was beim Anstoßen passiert.

[[Animation pupendel]]

[[Klick]]

| Wo ist die Kugel? | Was hat sie? |
| ganz oben | [[+]] viel Lageenergie, keine Bewegungsenergie |
| ganz unten | [[+]] viel Bewegungsenergie, wenig Lageenergie |
| wieder oben | [[+]] wieder Lageenergie, aber nie mehr als am Start |

[[Klick]]

> Energie wird **umgewandelt**: Lageenergie in Bewegungsenergie und zurück.
> Dazugewinnen kann man dabei nichts.""")

T('Energie hat viele Gesichter', """**Energie brauchst du immer, wenn sich etwas bewegen, warm werden oder leuchten soll.**

| Energieform | Hier steckt sie drin |
| Lageenergie | [[+]] Wasser im Stausee, Skater oben auf der Rampe |
| Bewegungs­energie | [[+]] fahrendes Rad, Wind |
| elektrische Energie | [[+]] kommt aus der Steckdose |
| chemische Energie | [[+]] Jause, Benzin, Akku |
| Wärme | [[+]] heiße Suppe, Heizkörper |
| Lichtenergie | [[+]] Sonnenstrahlen |

[[Klick]]

**Kette legen:** Sonne, Gras, Kuh, Milch, du, Fahrrad. Welche Energieform kommt wo vor?

[[Klick]]

Energie misst man in **Joule** (J). 1 J brauchst du, um eine Tafel Schokolade einen Meter hochzuheben.""")

A('Übung 1', ['pu3-en-form-ein', 'pu3-en-wo-mc', 'pu3-en-tramp-luecke'])

T('In der Halfpipe', """**Tom fährt in die Halfpipe. Reibung denken wir uns weg.** Was macht die Summe aus grün und blau?

[[Animation halfpipe]]

[[Klick]]

| | grün | blau | Summe |
| oben | 1600 J | 0 J | [[+]] 1600 J |
| halbe Höhe | 800 J | [[+]] 800 J | 1600 J |
| unten | 0 J | [[+]] 1600 J | 1600 J |

[[Klick]]

> **Energieerhaltung:** Energie geht nicht verloren und entsteht nicht neu. Die **Summe** bleibt gleich.""")

T('Und in Wirklichkeit?', """**In Wirklichkeit kommt Tom jedes Mal ein bisschen weniger hoch. Ist da Energie verschwunden?**

[[Animation halfpipereib]]

[[Klick]]

Räder, Luft und Boden werden ein klein wenig **warm**. Die Energie ist noch da, aber man kann mit ihr kaum mehr etwas anfangen.

[[Klick]]

> Durch Reibung wird ein Teil zu **Wärme**. Zählt man sie dazu, ist die Summe immer gleich.
> „Energie verbrauchen“ heißt also: Energie in Wärme umwandeln, die niemand mehr nutzt.""")

T('Wie viel kommt an?', """**Von 100 J, die man hineinsteckt: Wie viel wird zu dem, was man möchte?** Schätz bei allen fünf, bevor du aufdeckst.

[[Animation pufluss]]

[[Klick]]

> Der **Wirkungsgrad** sagt, welcher Teil der Energie so umgewandelt wird, wie man es möchte.
> LED: 40 von 100 J, also 40 %.""")

T('Forschen: der müde Ball', """**Lasst einen Gummiball aus 1 m Höhe fallen. Wie hoch kommt er zurück?** Schätzt zuerst. Filmt mit dem Handy oder schaut genau hin.

| | nach dem 1. Mal | nach dem 2. Mal |
| geschätzt | | |
| gemessen | | |

[[Klick]]

Testet auch einen anderen Ball und einen anderen Boden. Ändert immer nur **eines**.

[[Klick]]

**Wo ist die fehlende Energie?** [[+]] Ball und Boden sind ein wenig wärmer geworden, und man hat den Aufprall gehört.""")

A('Übung 2', ['pu3-en-ramp-tab', 'pu3-en-ball-mc', 'pu3-en-grad-tab'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Energie | braucht man zum Bewegen, Wärmen und Leuchten |
> | Umwandlung | aus einer Form wird eine andere |
> | Erhaltung | Die Summe bleibt immer gleich. |
> | Reibung | macht aus Bewegung Wärme |
> | Wirkungsgrad | der Teil, den man nutzen kann |

**Rückblick:** B war richtig. Erklär mit dem Wort „Lageenergie“, warum Toms Nase sicher ist.""")

A('Selbsttest', ['pu3-en-st-mc', 'pu3-en-st-schaukel-mc', 'pu3-en-st-kuehl-mc'])

L("""**Zeit:** 4 bis 5 Stunden. Kernweg: Schritte 1, 2, 3, 5, 6 und 10.

| Ablauf | Minuten |
| Abstimmen, Pendel vor der Nase | 25 |
| Energieformen, Kette | 25 |
| Halfpipe ohne und mit Reibung | 30 |
| Wie viel kommt an? | 20 |
| Forschen mit Bällen | 40 |
| Üben | 50 |

**Material:** Pendel mit festem Haken in der Decke oder im Turnsaal (zum Beispiel volle Wasserflasche an der Kletterstange), Maßband, verschiedene Bälle.

**Pendel vor der Nase:** Kopf an die Wand lehnen, damit er sich nicht bewegt. Nur loslassen, nie anstoßen. Zuerst die Aufhängung prüfen. Am besten zeigt es die Lehrkraft.

**Das glauben viele:** „Energie wird verbraucht.“ „Oben in der Schaukel hat man keine Energie, weil man stillsteht.“ Kraft und Energie werden oft verwechselt.

**Hintergrund:** Die Zahlen beim Wirkungsgrad sind Richtwerte: Glühlampe rund 5 %, LED 30 bis 50 %, Benzinmotor im Alltag 20 bis 30 %, Elektroauto rund 80 %, Muskeln 20 bis 25 %.

**Fächer verbinden:** Biologie (Nahrungskette), Turnen, Geografie (Kraftwerke).""")
PF('energie', 'Energie bleibt erhalten',
   'Vom Pendel vor der Nase über die Halfpipe zur wichtigsten Regel der Physik. Dazu: Wie viel Licht kommt aus einer Lampe? Etwa 210 Minuten.',
   'Energie und Energieerhaltung')
PK('energie', 'Energie bleibt erhalten', ['pu3-en-pk-zuord', 'pu3-en-pk-kette-luecke', 'pu3-en-pk-ski-mc', 'pu3-en-pk-tab', 'pu3-en-pk-graph-mc', 'pu3-en-pk-lampe-mc', 'pu3-en-pk-ewig-mc'], 'Energie und Energieerhaltung')

# ===================================================================================================================== 3.14
T('Was glaubst du?', """**Ein Sensor ist ein Bauteil, das etwas misst, zum Beispiel Licht, Schall oder Bewegung. Wie viele Sensoren stecken in einem Handy?**

| | Meine Vermutung |
| A | gar keiner |
| B | einer oder zwei |
| C | etwa fünf |
| D | mehr als zehn |

Schreib auf, was dein Handy alles „merkt“.""")

T('Was steckt im Handy?', """**Lies die Frage und tipp auf das richtige Bauteil.** Am Beamer: Zeigt mit dem Finger, bevor jemand tippt.

[[Animation puhandy]]

[[Klick]]

> Ein **Sensor** macht aus Licht, Schall, Bewegung oder Wärme ein elektrisches Signal.

[[Klick]]

Was du schon kennst: Lautsprecher und Vibrationsmotor arbeiten mit **Elektromagneten**, der Kompass spürt das **Magnetfeld** der Erde.""")

T('Messen, entscheiden, handeln', """**Viele Geräte arbeiten nach demselben Muster.** Deck auf und such den Sensor.

| Gerät | misst | macht |
| auto­matische Tür | [[+]] Bewegung | [[+]] Motor öffnet die Tür |
| Heizung | [[+]] Temperatur | [[+]] heizt oder schaltet ab |
| Straßen­lampe | [[+]] Helligkeit | [[+]] geht am Abend an |
| Airbag | [[+]] starkes Bremsen | [[+]] bläst sich auf |

[[Klick]]

> **Sensor** misst → **Chip** entscheidet → ein **Motor**, eine **Lampe** oder ein **Lautsprecher** macht etwas.

[[Klick]]

**Spiel:** Drei Personen spielen ein Gerät: eine ist Sensor, eine ist Chip, eine ist Motor. Die Klasse errät, welches Gerät das ist.""")

A('Übung 1', ['pu3-ge-sensor-zuord', 'pu3-ge-eva-ein', 'pu3-ge-kuehl-luecke'])

T('Billig gekauft, teuer bezahlt?', """**Kühlschrank A kostet 200 €, B kostet 320 €. Welchen würdest du kaufen?** Entscheide dich, dann schieb den Regler.

[[Animation pukauf]]

[[Klick]]

| | A | B |
| Kaufpreis | 200 € | 320 € |
| Strom im Jahr | 50 € | 20 € |
| nach 4 Jahren | [[+]] 400 € | [[+]] 400 € |
| nach 10 Jahren | [[+]] 700 € | [[+]] 520 € |

[[Klick]]

> Ein Gerät kostet beim Kaufen **und** beim Verwenden.
> Das **Energielabel** zeigt es: **A** (grün) braucht wenig Strom, **G** (rot) viel.""")

T('Reparieren oder neu kaufen?', """**Das Display ist kaputt. Reparatur 120 €, neues Handy 400 €.** Was spricht wofür?

| | Reparieren | Neu kaufen |
| Geld | [[+]] 120 € | [[+]] 400 € |
| Müll | [[+]] fast keiner | [[+]] ein Gerät mehr |
| Rohstoffe | [[+]] ein neues Display | [[+]] Gold, Kupfer, Kobalt, Lithium und viel Energie |
| Gerät danach | [[+]] so gut wie vorher | [[+]] neuer und meist schneller |

[[Klick]]

Der größte Teil der Energie für ein Handy wird schon bei der **Herstellung** gebraucht, nicht beim Laden. Je länger du es verwendest, desto besser.

[[Klick]]

**Kaputte Geräte und Akkus gehören nie in den Restmüll.** Akkus können brennen. Geschäfte und Altstoffzentren nehmen sie zurück.""")

T('Forschen: zwei Geräte vergleichen', """**Sucht zwei Geräte derselben Art**, zum Beispiel zwei Föhne oder zwei Kopfhörer. Im Prospekt, im Geschäft oder daheim.

| | Gerät 1 | Gerät 2 |
| Preis | | |
| Leistung in W | | |
| Energielabel | | |
| Akku tauschbar? | | |
| Ersatzteile? Garantie? | | |

[[Klick]]

**Stellt eure Empfehlung in einer Minute vor.** Sagt dazu, was euch am wichtigsten war und warum.""")

A('Übung 2', ['pu3-ge-kosten-tab', 'pu3-ge-label-mc', 'pu3-ge-akku-ein'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Sensor | misst und macht ein elektrisches Signal |
> | Chip | entscheidet, was geschieht |
> | Kosten | Kaufpreis und Strom zusammen |
> | Energielabel | A wenig Strom, G viel Strom |
> | reparieren | spart Rohstoffe, Müll und meist Geld |

**Rückblick:** D war richtig, moderne Handys haben mehr als zehn Sensoren. Welche davon verwenden Apps, ohne dass du es merkst?""")

A('Selbsttest', ['pu3-ge-st-mc', 'pu3-ge-st-kauf-mc', 'pu3-ge-st-muell-mc'])

L("""**Zeit:** 4 Stunden. Kernweg: Schritte 1, 2, 3, 5 und 6.

| Ablauf | Minuten |
| Abstimmen, Was steckt im Handy? | 25 |
| Messen, entscheiden, handeln, Spiel | 30 |
| Kosten vergleichen | 20 |
| Reparieren oder neu? | 20 |
| Zwei Geräte vergleichen, vorstellen | 60 |
| Üben | 40 |

**Material:** Prospekte oder Ausdrucke mit Energielabel, ein altes Handy oder ein anderes Elektrogerät zum Zerlegen. **Vorher den Akku entfernen.** Keine Geräte mit Netzteil und keine Bildschirme öffnen, Kondensatoren können geladen sein.

**Ohne eigene Geräte:** Der Vergleich geht auch mit zwei Prospektseiten an der Tafel.

**Hintergrund:** Der Lehrplan verlangt hier auch Verbraucherbildung: Aufbau und Funktion elektronischer Geräte, Kosten, Nachhaltigkeit. Strompreis im Beispiel: 30 Cent je kWh. Beim Handy entfallen je nach Studie rund drei Viertel der Emissionen auf die Herstellung.

**Reparaturen:** Der Bund hat sie mit der Geräte-Retter-Prämie bis Ende 2026 gefördert (50 %, höchstens 130 €). Ob es eine Fortsetzung gibt, bitte auf oesterreich.gv.at nachsehen.

**Fächer verbinden:** Technik und Design, Digitale Grundbildung, Mathematik (Kosten als Funktion der Zeit).""")
PF('geraet', 'Was steckt in meinem Gerät?',
   'Acht Bauteile im Handy finden, Sensoren verstehen und ausrechnen, welches Gerät auf Dauer günstiger ist. Mit Suchspiel und Kaufentscheidung. Etwa 190 Minuten.',
   'Energie und Energieerhaltung')
PK('geraet', 'Was steckt in meinem Gerät?', ['pu3-ge-pk-zuord', 'pu3-ge-pk-tab', 'pu3-ge-pk-lampe-mc', 'pu3-ge-pk-graph-mc', 'pu3-ge-pk-luecke', 'pu3-ge-pk-app-mc'], 'Energie und Energieerhaltung')
