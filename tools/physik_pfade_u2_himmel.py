"""Physik 2. Klasse: 2.4 Tag, Nacht und Jahreszeiten, 2.5 Mondphasen (01.01.2027). Aufgaben pu2-tn-*, pu2-mo-* (physik_u2_himmel.js)."""
from physik_pfade_ulib import BauU
B = BauU(2)
T, A, L, PF, PK = B.T, B.A, B.L, B.PF, B.PK

# ===================================================================================================================== 2.4
T('Was glaubst du?', """**Warum ist es im Sommer warm und im Winter kalt?**

| | Meine Vermutung |
| A | Im Sommer ist die Erde näher bei der Sonne. |
| B | Im Sommer brennt die Sonne stärker. |
| C | Im Sommer steht die Sonne höher, und die Tage sind länger. |
| D | Im Winter verdecken die Wolken die Sonne. |

Denk auch daran: Wenn bei uns Winter ist, ist in Australien Sommer.""")

T('Tag und Nacht', """**Geht wirklich die Sonne auf?** Dreh die Erde und schau rechts, was man in Linz sieht.

[[Animation putag]]

[[Klick]]

> Die **Erde dreht sich** in 24 Stunden einmal um sich selbst.
> Auf der Seite zur Sonne ist **Tag**, auf der anderen **Nacht**.

[[Klick]]

Wir sagen „Die Sonne geht auf“. In Wirklichkeit drehen wir uns ins Licht hinein.""")

T('Forschen: eure eigene Erde', """**Der Globus ist die Erde, die Lampe ist die Sonne.** Ohne Globus geht es auch mit einem Ball und einem Klebepunkt für Linz.

| | So geht es | Beobachtung |
| 1 | Dreht den Globus von Westen nach Osten. Wann ist in Linz Mittag? | |
| 2 | Wo ist gerade Nacht, wenn in Linz Mittag ist? | |
| 3 | Kippt die Achse zur Lampe. Wie lang ist Linz jetzt im Licht? | |
| 4 | Kippt die Achse von der Lampe weg. | |""")

A('Übung 1', ['pu2-tn-dreh-mc', 'pu2-tn-zeit-tab', 'pu2-tn-luecke'])

T('Ein Jahr um die Sonne', """**Die Erdachse ist schief.** Lass die Erde ein Jahr lang um die Sonne wandern. Was ändert sich in Linz?

[[Animation pujahr]]

[[Klick]]

| | Juni | Dezember |
| Sonne zu Mittag | [[+]] 65° hoch | [[+]] 18° hoch |
| so lange hell | [[+]] 16 h | [[+]] 8 h |

[[Klick]]

> Die Erde braucht **ein Jahr** für einen Weg um die Sonne.
> Weil ihre **Achse schief** ist, bekommt einmal die Nordhälfte und einmal die Südhälfte mehr Licht.""")

T('Steil oder flach?', """**Dieselbe Sonne, dasselbe Licht. Warum wärmt es im Dezember so wenig?**

[[Animation pusommer]]

[[Klick]]

**Zum Nachmachen:** Leuchte mit der Taschenlampe einmal gerade, einmal schräg auf ein kariertes Blatt. Zähl die beleuchteten Kästchen.

[[Klick]]

> **Sommer:** Sonne hoch, lange Tage, viel Licht auf jeden Quadratmeter.
> **Winter:** Sonne tief, kurze Tage, wenig Licht auf jeden Quadratmeter.

[[Klick]]

**Am Anfang war C richtig.** Und A? Anfang Jänner ist die Erde der Sonne sogar am **nächsten**.""")

A('Übung 2', ['pu2-tn-jahr-ein', 'pu2-tn-austral-mc', 'pu2-tn-schatten-mc'])

T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Tag und Nacht | Die Erde dreht sich in 24 h um sich selbst. |
> | Jahr | Die Erde wandert einmal um die Sonne. |
> | Jahres­zeiten | Die Achse ist schief. |
> | Sommer | Sonne hoch, Tage lang |
> | Winter | Sonne tief, Tage kurz |

**Rückblick:** Spielt es nach: Eine Person ist die Sonne, eine ist die Erde und dreht sich, während sie langsam um die Sonne geht.""")

A('Selbsttest', ['pu2-tn-st-mc', 'pu2-tn-st-jahr-mc', 'pu2-tn-st-pol-mc'])

L("""**Zeit:** 3 Stunden. Kernweg: Schritte 1, 2, 3, 5 und 6.

| Ablauf | Minuten |
| Abstimmen | 5 |
| Tag und Nacht | 15 |
| Globus und Lampe | 30 |
| Jahr und Jahreszeiten | 20 |
| Steil oder flach | 20 |
| Üben | 40 |

**Material je Gruppe:** Globus oder Ball, Klebepunkt, helle Lampe, Taschenlampe, kariertes Papier.

**Das glauben viele:** „Im Sommer sind wir näher bei der Sonne.“ Gegenbeweis: Im Jänner ist der Abstand mit rund 147 Millionen km am kleinsten, im Juli mit rund 152 Millionen km am größten. Auf der Südhalbkugel ist gleichzeitig Sommer.

**Hintergrund:** Achsneigung 23,4°. Höhe der Sonne in Linz (48,3° Nord) zu Mittag: 65° im Juni, 42° im März und September, 18° im Dezember. Die Animation von oben zeigt die Ellipse nur wegen der schrägen Ansicht, die Bahn ist fast ein Kreis.

**Fächer verbinden:** Geografie (Zeitzonen, Klimazonen).""")
PF('tagnacht', 'Tag, Nacht und Jahreszeiten',
   'Die Erde dreht sich und wandert mit schiefer Achse um die Sonne. Mit Globus und Lampe, und mit der Frage, warum es im Winter kalt ist. Etwa 130 Minuten.',
   'Tag, Nacht und Mondphasen')
PK('tagnacht', 'Tag, Nacht und Jahreszeiten', ['pu2-tn-pk-zuord', 'pu2-tn-pk-luecke', 'pu2-tn-pk-graph-mc', 'pu2-tn-pk-tab', 'pu2-tn-pk-balkon-mc', 'pu2-tn-pk-gerade-mc'], 'Tag, Nacht und Mondphasen')

# ===================================================================================================================== 2.5
T('Was glaubst du?', """**Heute ist Halbmond. Warum ist die andere Hälfte des Mondes dunkel?**

| | Meine Vermutung |
| A | Der Schatten der Erde fällt auf den Mond. |
| B | Dort bekommt der Mond gerade kein Sonnenlicht. |
| C | Wolken sind davor. |
| D | Die Hälfte des Mondes fehlt. |

Hast du heute schon den Mond gesehen? Wie sieht er gerade aus?""")

T('Der Mond wandert um die Erde', """**Links schaust du aus dem Weltall, rechts von Linz aus.** Lass den Mond einen Monat lang wandern.

[[Animation pumond]]

[[Klick]]

> Die Sonne beleuchtet **immer eine Hälfte** des Mondes.
> Von der Erde aus sehen wir davon einmal mehr, einmal weniger. Das sind die **Mondphasen**.""")

T('Forschen: Dein Kopf ist die Erde', """**Dunkelt das Zimmer ab. Eine Lampe ist die Sonne, eine Styroporkugel auf einem Stift ist der Mond.**

| | So geht es | Was siehst du auf der Kugel? |
| 1 | Halte die Kugel zur Lampe. | [[+]] dunkel: Neumond |
| 2 | Dreh dich eine Viertel­drehung nach links. | [[+]] rechts hell: Halbmond |
| 3 | Dreh dich, bis die Lampe hinter dir ist. Halte die Kugel über den Kopf. | [[+]] ganz hell: Vollmond |
| 4 | Noch eine Viertel­drehung nach links. | [[+]] links hell: Halbmond |

[[Klick]]

Was passiert bei Schritt 3, wenn du die Kugel **nicht** hoch hältst? [[+]] Dein Kopf wirft einen Schatten auf die Kugel: eine Mondfinsternis.""")

T('Neumond, Vollmond und zurück', """**Ein ganzer Durchgang dauert 29 bis 30 Tage, also ungefähr einen Monat.**

| Tag | Phase | hell ist |
| 0 | Neumond | [[+]] nichts |
| 7 | zunehmender Halbmond | [[+]] die rechte Hälfte |
| 15 | Vollmond | [[+]] alles |
| 22 | abnehmender Halbmond | [[+]] die linke Hälfte |

[[Klick]]

> **Rechts hell:** Der Mond **nimmt zu**.
> **Links hell:** Der Mond **nimmt ab**.""")

A('Übung 1', ['pu2-mo-phase-zuord', 'pu2-mo-tage-tab', 'pu2-mo-halb-mc'])

T('Mondquiz', """**Fünf Monde, fünf Fragen.** Alle heben zuerst die Hand, dann wird aufgelöst.

[[Animation puphase]]

[[Klick]]

**Auftrag für einen Monat:** Zeichne jeden zweiten Abend den Mond in eine kleine Tabelle. Schreib Datum und Uhrzeit dazu. Manchmal musst du ihn am Vormittag suchen.""")

T('Wie weit, wie groß?', """**Ist die Erde ein Basketball, dann ist der Mond ein Tennisball.** Wie weit muss man den Tennisball weghalten?

| | Meine Vermutung |
| A | 50 cm |
| B | 2 m |
| C | 7 m |

[[Klick]]

C ist richtig: 7 m, das ist fast quer durch die Klasse. Stellt es nach!

[[Klick]]

In Wirklichkeit ist der Mond 384 000 km entfernt. Ein Raumschiff braucht dafür etwa drei Tage.""")

A('Übung 2', ['pu2-mo-finster-mc', 'pu2-mo-luecke', 'pu2-mo-erde-mc'])

T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Mond | leuchtet nicht selbst, immer zur Hälfte beleuchtet |
> | Phasen | Wir sehen verschieden viel von der hellen Hälfte. |
> | ein Durchgang | 29 bis 30 Tage |
> | zunehmend | rechts hell |
> | abnehmend | links hell |

**Rückblick:** B war richtig. Erklär mit Lampe und Kugel, warum A nicht stimmt.""")

A('Selbsttest', ['pu2-mo-st-mc', 'pu2-mo-st-form-mc', 'pu2-mo-st-vollmond-mc'])

L("""**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 5 und 9.

| Ablauf | Minuten |
| Abstimmen | 5 |
| Mond von oben und von Linz | 20 |
| Kopf als Erde | 30 |
| Phasen benennen, Quiz | 25 |
| Wie weit, wie groß? | 10 |
| Üben | 40 |

**Material:** eine helle Lampe ohne Schirm in der Mitte des abgedunkelten Raums, je Person eine Styroporkugel (5 bis 8 cm) auf einem Stift. Basketball, Tennisball, Maßband.

**Das glauben viele:** „Der Schatten der Erde macht die Mondphasen.“ Das ist die hartnäckigste falsche Vorstellung. Der Versuch mit der Kugel widerlegt sie, weil man den Schatten des eigenen Kopfes nur bei Vollmond sieht.

**Hintergrund:** Der Mond braucht 27,3 Tage für einen Umlauf und 29,5 Tage von Neumond zu Neumond, weil die Erde inzwischen weiterwandert. Nicht jeder Vollmond ist eine Finsternis, weil die Mondbahn um 5° geneigt ist. Rechts und links gelten für die Nordhalbkugel, am Äquator liegt die Sichel wie ein Boot.

**Fächer verbinden:** Religion (Ostern, Ramadan und der Mondkalender), Geografie (Gezeiten).""")
PF('mond', 'Mondphasen',
   'Warum sieht der Mond jeden Tag anders aus? Mit Kugel und Lampe nachspielen und im Mondquiz bestehen. Etwa 130 Minuten.',
   'Tag, Nacht und Mondphasen')
PK('mond', 'Mondphasen', ['pu2-mo-pk-ein', 'pu2-mo-pk-tab', 'pu2-mo-pk-luecke', 'pu2-mo-pk-tag-mc', 'pu2-mo-pk-krimi-mc', 'pu2-mo-pk-mann-mc'], 'Tag, Nacht und Mondphasen')
