"""Physik 4. Klasse: 4.4 Luftdruck und Wind, 4.5 Wetter messen, Wetterextreme (01.01.2027). Aufgaben pu4-wi-*, pu4-wm-* (physik_u4_wetter.js)."""
from physik_pfade_ulib import BauU
B = BauU(4)
T, A, L, PF, PK = B.T, B.A, B.L, B.PF, B.PK

# ===================================================================================================================== 4.4
T('Was glaubst du?', """**Ein volles Glas Wasser, eine Postkarte darauf. Man hält die Karte fest, dreht alles um und lässt die Karte los. Was passiert?**

| | Meine Vermutung |
| A | Das Wasser rinnt sofort aus. |
| B | Die Karte klebt am Glas, weil Wasser klebrig ist. |
| C | Die Luft drückt die Karte von unten an das Glas. |
| D | Das Wasser wird leichter. |

Probiert es gleich aus, über einem Waschbecken!""")

T('Forschen: Karte und Flasche', """**Zwei Versuche, eine Erklärung.**

| | So geht es | Beobachtung |
| 1 | Glas randvoll füllen, Karte darauf, umdrehen, Hand weg. | |
| 2 | Plastikflasche mit etwas heißem Wasser (60 °C) ausschwenken, ausleeren, gleich zuschrauben. Kaltes Wasser darüber. | |

[[Klick]]

Warum wird die Flasche zerdrückt? [[+]] Innen kühlt die Luft ab, der Druck sinkt. Die Luft **außen** drückt jetzt stärker und quetscht die Flasche zusammen.

[[Klick]]

> Luft drückt von **allen Seiten**, auch von unten. Auf jeden Quadratzentimeter drückt sie so stark wie eine Masse von 1 kg.""")

T('Wie hoch liegt die Luft?', """**Über dir ist eine Säule aus Luft, viele Kilometer hoch.** Steig mit Mia hinauf. Was passiert mit dem Luftdruck und mit der Chipspackung?

[[Animation puluftdruck]]

[[Klick]]

> Den **Luftdruck** misst man in Hektopascal (hPa). Am Meer sind es rund **1000 hPa**.
> Je höher man steigt, desto weniger Luft ist darüber: Der Druck **sinkt**.""")

A('Übung 1', ['pu4-wi-karte-mc', 'pu4-wi-luecke', 'pu4-wi-hoehe-tab'])

T('Wie Wind entsteht', """**Ein heißer Tag am Strand.** Von wo weht der Wind? Schätz zuerst, dann drück auf Los. Was ist in der Nacht anders?

[[Animation puseewind]]

[[Klick]]

| am Tag | |
| 1 | [[+]] Das Land wird schneller heiß als das Meer. |
| 2 | [[+]] Warme Luft steigt auf, unten sinkt der Druck (T). |
| 3 | [[+]] Vom höheren Druck (H) strömt Luft nach: Wind! |

[[Klick]]

> **Wind** ist Luft, die vom **hohen** zum **niedrigen** Druck strömt.
> Der Antrieb ist die Sonne, weil sie nicht überall gleich stark heizt.""")

T('Wohin strömt die Luft?', """**Fünf Bilder.** Zeigt mit dem Arm in die Richtung, bevor ihr antwortet.

[[Animation puwind]]""")

A('Übung 2', ['pu4-wi-ein', 'pu4-wi-wind-mc', 'pu4-wi-graph-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Luftdruck | Gewicht der Luft darüber |
> | am Meer | rund 1000 hPa |
> | in 5500 m | nur mehr die Hälfte |
> | warme Luft | steigt auf, unten entsteht ein T |
> | Wind | strömt von H nach T |

**Rückblick:** C war richtig. Warum trinkt man mit dem Strohhalm eigentlich mit Hilfe der Luft? [[+]] Du machst im Mund den Druck kleiner. Die Luft außen drückt das Getränk hinauf.""")

A('Selbsttest', ['pu4-wi-st-mc', 'pu4-wi-st-ohr-mc', 'pu4-wi-st-saug-mc'])

L("""**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 3, 5, 6 und 8.

| Ablauf | Minuten |
| Abstimmen, Karte und Flasche | 35 |
| Luftsäule | 15 |
| Wie Wind entsteht | 20 |
| Spiel | 15 |
| Üben | 45 |

**Material je Gruppe:** Glas mit glattem Rand, Postkarte, Plastikflasche mit Schraubverschluss. Die Lehrkraft gießt das heiße Wasser ein (höchstens 60 °C).

**Das glauben viele:** „Ein Vakuum saugt.“ Es drückt immer die andere Seite. „Wind kommt von den Bäumen.“ „Warme Luft will nach oben.“ Sie wird von der kälteren, dichteren Luft hinaufgedrückt.

**Hintergrund:** Die Druckwerte sind Mittelwerte. In 5500 m Höhe ist etwa die Hälfte erreicht. Auf den Wetterkarten im Fernsehen sind die Werte auf Meereshöhe umgerechnet, darum hat Linz dort auch rund 1013 hPa. Wegen der Erddrehung weht der Wind großräumig nicht direkt von H nach T, sondern wird nach rechts abgelenkt.

**Sicherheit:** Versuch 1 über dem Becken, Glas nicht aus dünnem Material.

**Fächer verbinden:** Geografie (Föhn, Monsun, Passat), Sport (Segeln).""")
PF('wind', 'Luftdruck und Wind',
   'Die Karte, die Wasser hält, die zerdrückte Flasche und die Frage, warum am Strand mittags Wind aufkommt. Etwa 130 Minuten.',
   'Wetter und Klima')
PK('wind', 'Luftdruck und Wind', ['pu4-wi-pk-zuord', 'pu4-wi-pk-luecke', 'pu4-wi-pk-tab', 'pu4-wi-pk-hut-mc', 'pu4-wi-pk-nacht-mc', 'pu4-wi-pk-dose-mc'], 'Wetter und Klima')

# ===================================================================================================================== 4.5
T('Was glaubst du?', """**Woraus besteht eine Wolke?**

| | Meine Vermutung |
| A | aus Wasserdampf |
| B | aus Watte oder Rauch |
| C | aus winzigen Wassertröpfchen und Eiskristallen |
| D | aus kalter Luft |

Und warum fällt sie nicht herunter?""")

T('Forschen: Wolke in der Flasche', """**Ihr braucht eine große Plastikflasche, etwas warmes Wasser und ein Streichholz (das zündet die Lehrkraft an).**

| | So geht es |
| 1 | Ein wenig warmes Wasser einfüllen und schütteln. |
| 2 | Streichholz ausblasen und den Rauch in die Flasche ziehen lassen. Zuschrauben. |
| 3 | Fest zusammendrücken, ein paar Sekunden halten, dann plötzlich loslassen. |

[[Klick]]

Was seht ihr beim Loslassen? [[+]] Nebel! Die Luft dehnt sich aus, wird dabei kühler, und der Wasserdampf kondensiert an den Rauchteilchen.""")

T('Eine Wolke entsteht', """**In der Natur geht es ohne Zusammendrücken.** Was passiert mit feuchter Luft, die aufsteigt?

[[Animation puwolke]]

[[Klick]]

> Steigende Luft wird **kühler**, etwa **1 °C je 100 m**.
> Wird sie zu kühl für den Wasserdampf, **kondensiert** er: eine Wolke.

[[Klick]]

Und warum fällt sie nicht herunter? [[+]] Die Tröpfchen sind so winzig, dass der Aufwind sie trägt. Erst wenn sie zusammenstoßen und größer werden, regnet es.""")

A('Übung 1', ['pu4-wm-wolke-mc', 'pu4-wm-luecke', 'pu4-wm-hoehe-tab'])

T('Sechs Messgeräte', """**Womit misst man was?** Wer es weiß, zeigt auf. Dann tippt jemand.

[[Animation puwstation]]

[[Klick]]

| gemessen wird | Einheit |
| Temperatur | [[+]] °C |
| Luftdruck | [[+]] hPa |
| Luftfeuchtigkeit | [[+]] % |
| Niederschlag | [[+]] mm oder Liter je m² |
| Windgeschwindigkeit | [[+]] km/h |""")

T('Baut einen Regenmesser', """**Eine Flasche, eine Schere, ein Lineal.** Messt eine Woche lang, immer zur selben Zeit.

| | So geht es |
| 1 | Flasche oben abschneiden, den Trichter umgekehrt hineinstecken. |
| 2 | Unten gerade auffüllen (Steine und Wasser bis zur Nullmarke). |
| 3 | Lineal außen ankleben und im Freien aufstellen. |

[[Klick]]

| | Mo | Di | Mi | Do | Fr |
| Regen in mm | | | | | |
| Temperatur | | | | | |
| Himmel | | | | | |""")

T('Wenn das Wetter extrem wird', """**1 mm Regen klingt wenig. Was bedeutet er?** Schieb den Regler bis 100 mm.

[[Animation puregen]]

[[Klick]]

| Extrem | So schützt du dich |
| Gewitter | [[+]] ins Haus oder Auto, nie unter einen Baum |
| Starkregen | [[+]] weg von Bächen, nie in Keller oder Unterführungen |
| Sturm | [[+]] nicht in den Wald, Fenster zu |
| Hitze | [[+]] trinken, Schatten, auf Ältere schauen |

[[Klick]]

**Warnfarben** von GeoSphere Austria: Gelb (aufpassen), Orange (gefährlich), Rot (sehr gefährlich).""")

A('Übung 2', ['pu4-wm-geraet-zuord', 'pu4-wm-regen-tab', 'pu4-wm-blitz-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Wolke | Tröpfchen und Eiskristalle |
> | aufstei­gende Luft | wird kühler, 1 °C je 100 m |
> | Baro­meter | misst den Luftdruck |
> | Hygro­meter | misst die Luftfeuchtigkeit |
> | 1 mm Regen | 1 Liter auf 1 m² |

**Rückblick:** C war richtig. Schaut euch heute Abend den Wetterbericht an: Welche der sechs Messgrößen kommen vor?""")

A('Selbsttest', ['pu4-wm-st-mc', 'pu4-wm-st-berg-mc', 'pu4-wm-st-karte-mc'])

L("""**Zeit:** 3 bis 4 Stunden, dazu eine Woche Messen (je 5 Minuten). Kernweg: Schritte 1 bis 3, 5, 7 und 9.

| Ablauf | Minuten |
| Abstimmen | 5 |
| Wolke in der Flasche | 25 |
| Eine Wolke entsteht | 15 |
| Messgeräte | 15 |
| Regenmesser bauen | 25 |
| Wetterextreme | 20 |
| Üben | 45 |

**Material je Gruppe:** 1,5-Liter-Flasche, warmes Wasser, Streichhölzer (nur Lehrkraft). Für den Regenmesser: gerade Flasche, Schere, Lineal, Klebeband.

**Das glauben viele:** „Wolken sind Dampf.“ „Regen kommt, wenn Wolken zusammenstoßen.“ „Donner macht Regen.“

**Hintergrund:** Trockene Luft kühlt beim Aufsteigen um 1 °C je 100 m ab, in der Wolke nur um etwa 0,6 °C, weil beim Kondensieren Energie frei wird. In der Animation ist das berücksichtigt. Jede Wolke braucht Kondensationskerne (Staub, Salz, Ruß), darum der Rauch. Starkregen: Im September 2024 fielen in Teilen Niederösterreichs über 300 mm in fünf Tagen.

**Aktuell bleiben:** Warnkarte auf warnungen.geosphere.at, am besten an einem Tag mit Warnung öffnen.

**Berufe:** Meteorologie, Flugsicherung, Lawinenwarndienst.

**Fächer verbinden:** Geografie (Wetterkarte), Mathematik (Mittelwert der Woche).""")
PF('wetter', 'Wetter messen, Wetterextreme',
   'Eine Wolke in der Flasche, sechs Messgeräte, ein eigener Regenmesser und was 100 mm Regen bedeuten. Etwa 150 Minuten.',
   'Wetter und Klima')
PK('wetter', 'Wetter messen, Wetterextreme', ['pu4-wm-pk-ein', 'pu4-wm-pk-luecke', 'pu4-wm-pk-tab', 'pu4-wm-pk-foehn-mc', 'pu4-wm-pk-graph-mc', 'pu4-wm-pk-auto-mc'], 'Wetter und Klima')
