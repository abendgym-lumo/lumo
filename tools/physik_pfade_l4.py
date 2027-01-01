"""Leichtere Fassungen, 4. Klasse (4.1 bis 4.13). Bauweise: physik_leicht_lib.py"""
from physik_leicht_lib import LL, W, mc, tb, lu, ei, zu

SATZ = 'So kannst du beginnen: „Ich glaube …, weil …“\n\n'

LL(4, 'temperatur', 'tp', {
 1: """**Ein Metallstuhl und ein Holzstuhl stehen seit gestern im selben Zimmer. Der Metallstuhl fühlt sich kälter an. Was zeigt das Thermometer?**

| | Ich glaube |
| A | Der Metallstuhl ist wirklich kälter. |
| B | Beide haben dieselbe Temperatur. |
| C | Der Holzstuhl ist kälter. |
| D | Metall hat keine Temperatur. |

Greif zuerst selbst auf Metall und auf Holz.

""" + W('das Teilchen', 'der winzige Baustein von jedem Stoff', 'schwingen', 'hin und her zittern', 'sich ausdehnen', 'größer werden', 'leiten', 'weitergeben'),
 2: """**Ist deine Hand ein gutes Thermometer?** Füllt drei Schüsseln: kalt, lauwarm und warm (höchstens 40 °C).

| | So geht es |
| 1 | Linke Hand ins kalte, rechte Hand ins warme Wasser. 1 Minute warten. |
| 2 | Dann beide Hände ins lauwarme Wasser. |
| 3 | Was spürt die linke Hand? Was spürt die rechte? |

[[Klick]]

| | Ich spüre |
| linke Hand | [[+]] warm! |
| rechte Hand | [[+]] kalt! |

[[Klick]]

> Die Haut ist kein Thermometer. Sie spürt, ob Energie **in die Hand hinein** oder **aus ihr heraus** geht.

[[Klick]]

Metall leitet die Energie schnell aus der Hand weg. Darum fühlt es sich kalt an.""",
 3: """**In jedem Stoff bewegen sich die Teilchen.** Schieb den Regler nach links und nach rechts. Was ändert sich?

[[Animation puteilchen]]

[[Klick]]

| Die Teilchen sind | Der Stoff ist |
| schnell | [[+]] heiß |
| langsam | [[+]] kalt |

[[Klick]]

> Die **Temperatur** sagt, wie heftig sich die Teilchen bewegen.
> Bei **−273 °C** stehen sie praktisch still. Kälter geht es nicht.""",
 4: """**Ein Funke ist viel heißer als eine volle Badewanne. Was hat mehr Energie?**

[[Animation puheiss]]

[[Klick]]

> **Temperatur:** Wie schnell sind die Teilchen?
> **Innere Energie:** Wie schnell sind sie **und wie viele** sind es?

[[Klick]]

**Wärme** geht von selbst immer vom Heißen zum Kalten.""",
 6: """**Wird etwas warm, brauchen die Teilchen mehr Platz.** Was macht dann eine lange Brücke?

[[Animation puausdehn]]

[[Klick]]

> Fast alle Stoffe **dehnen sich aus**, wenn sie wärmer werden.

[[Klick]]

**Trick für daheim:** Geht ein Schraubdeckel nicht auf? Lass heißes Wasser darüberrinnen. Der Deckel wird ein wenig größer.""",
 7: """**Welches Thermometer nimmst du?**

| Thermometer | Gut für |
| mit Flüssigkeit | [[+]] Zimmer und Wetter |
| digital | [[+]] Fieber und Küche |
| Infrarot | [[+]] heiße Pfanne, ohne sie zu berühren |

[[Klick]]

**Messt zu dritt:** Wand, Fenster, Heizkörper. Schätzt immer zuerst: „Ich schätze … Grad.“""",
 9: """> | Begriff | Merke |
> | Temperatur | Wie schnell sind die Teilchen? |
> | innere Energie | Energie aller Teilchen zusammen |
> | Wärme | geht vom Heißen zum Kalten |
> | tiefste Temperatur | −273 °C |
> | Ausdehnung | wärmer braucht mehr Platz |

**Rückblick:** B war richtig. Ergänze: „Metall fühlt sich kalt an, weil es die Energie …“""",
}, {
 'st-mische-mc': mc('Wasser mischen', 'Du mischst 1 Liter Wasser mit 20 °C und 1 Liter mit 40 °C. Wie warm wird es?', ['30 °C', '60 °C', '20 °C'], ['Temperaturen zählt man nicht zusammen.', 'Das warme Wasser gibt Energie ab.'], 'Genau in der Mitte.', 'Gleich viel von beiden: Die Mitte von 20 und 40 ist 30.'),
 'pk-tab': tb('Kalt oder heiß?', 'Ordne die Temperaturen zu: −273 °C, 0 °C, 37 °C, 100 °C.', [['', 'in °C'], ['Kälter geht es nicht.', '−273'], ['Eis schmilzt.', '?0'], ['dein Körper', '?37'], ['Wasser kocht.', '?100']], 'Was zeigt ein Fieberthermometer, wenn du gesund bist?', 'Eis schmilzt bei 0 °C, der Körper hat 37 °C, Wasser kocht bei 100 °C.'),
}, """**Darauf achten:** Beim Fühlen sagen alle „Das Metall ist kälter“. Erst das Thermometer überzeugt, darum wirklich beide Stühle messen.""")

LL(4, 'schmelzen', 'sm', {
 1: """**Nudelwasser kocht schon. Du drehst die Platte noch höher auf. Was passiert mit der Temperatur?**

| | Ich glaube |
| A | Sie steigt auf 120 °C. |
| B | Sie bleibt bei 100 °C. |
| C | Sie sinkt. |
| D | Sie steigt langsam immer weiter. |

""" + SATZ + W('fest', 'wie Eis', 'flüssig', 'wie Wasser', 'gasförmig', 'wie Dampf', 'sieden', 'kochen', 'verdunsten', 'langsam verdampfen, ohne zu kochen'),
 2: """**Eis, Wasser und Dampf: Es sind immer dieselben Teilchen.** Schalte um.

[[Animation puzustand]]

[[Klick]]

| Übergang | heißt |
| fest → flüssig | [[+]] schmelzen |
| flüssig → fest | [[+]] erstarren |
| flüssig → gasförmig | [[+]] verdampfen |
| gasförmig → flüssig | [[+]] kondensieren |""",
 3: """**Ihr braucht ein Glas mit viel Eis und wenig Wasser und ein Thermometer.** Stellt es in warmes Wasser. Rührt immer um.

| Zeit in min | 0 | 2 | 4 | 6 |
| Temperatur in °C | | | | |

[[Klick]]

Was fällt euch auf? Ergänzt: „Solange Eis im Glas ist, zeigt das Thermometer ungefähr … Grad.“

[[Klick]]

Es bleibt nahe bei **0 °C**. Erst wenn das Eis weg ist, wird es wärmer.""",
 4: """**1 kg Eis kommt auf die Herdplatte.** Zeig mit dem Finger: Wie verläuft die Temperatur?

[[Animation puschmelz]]

[[Klick]]

> Beim **Schmelzen** und beim **Sieden** bleibt die Temperatur stehen.
> Die Energie **trennt** dann die Teilchen voneinander.

[[Klick]]

| Wasser | bei |
| schmilzt | [[+]] 0 °C |
| siedet | [[+]] 100 °C |""",
 6: """**Fünf Bilder.** Zeigt mit den Fingern: 1 schmelzen, 2 erstarren, 3 verdampfen, 4 kondensieren.

[[Animation puphasen]]""",
 7: """**Gib einen Tropfen Wasser auf die Hand und blas darüber.** Was spürst du?

[[Klick]]

> Beim **Verdunsten** nimmt das Wasser Energie mit. Deine Haut wird kühler.

[[Klick]]

| | Darum |
| Schwitzen | [[+]] Der Schweiß verdunstet und kühlt dich. |
| nasser Bade­anzug im Wind | [[+]] Viel Wasser verdunstet, dir wird kalt. |
| Bäume in der Stadt | [[+]] Sie verdunsten Wasser und kühlen die Straße. |""",
 9: """> | | Merke |
> | fest | Teilchen am festen Platz |
> | flüssig | gleiten aneinander vorbei |
> | gasförmig | fliegen frei |
> | schmelzen, verdampfen | braucht Energie |
> | erstarren, kondensieren | gibt Energie ab |
> | währenddessen | Die Temperatur bleibt gleich. |

**Rückblick:** B war richtig. Tipp für daheim: Dreh die Platte zurück, sobald das Wasser kocht. Die Nudeln brauchen gleich lang.""",
}, {
 'tab': tb('Fest oder flüssig?', 'Eis schmilzt bei 0 °C, Wasser siedet bei 100 °C. Wie ist das Wasser? Schreib 1 für fest, 2 für flüssig, 3 für gasförmig.', [['Temperatur', 'Wasser ist'], ['−10 °C', '1'], ['20 °C', '?2'], ['60 °C', '?2'], ['120 °C', '?3']], 'Unter 0 °C fest, über 100 °C gasförmig.', 'Zwischen 0 °C und 100 °C ist Wasser flüssig.'),
 'st-brille-mc': mc('Der Spiegel im Bad', 'Nach dem Duschen ist der Spiegel nass. Woher kommt das Wasser?', ['Dampf wird am kalten Spiegel wieder flüssig.', 'Der Spiegel schwitzt.', 'Das Glas ist undicht.'], ['Aus Glas kommt kein Wasser.', 'Durch Glas geht kein Wasser.'], 'Wie heißt der Übergang von gasförmig zu flüssig?', 'Der Wasserdampf kondensiert am kalten Glas.'),
 'pk-tab': tb('Schmelzen und sieden', 'Ergänze die Temperaturen für Wasser.', [['Wasser', 'bei'], ['schmilzt', '0 °C'], ['gefriert', '?0 °C'], ['siedet', '?100 °C'], ['kondensiert', '?100 °C']], 'Hin und zurück geht es bei derselben Temperatur.', 'Schmelzen und gefrieren bei 0 °C, sieden und kondensieren bei 100 °C.'),
}, """**Darauf achten:** Der Dampf über dem Topf ist unsichtbar. Was man weiß sieht, sind schon wieder kleine Wassertropfen.""")

LL(4, 'waerme', 'wt', {
 1: """**Dein Eis soll im heißen Auto lange kalt bleiben. Worin wickelst du es ein?**

| | Ich glaube |
| A | in Alufolie |
| B | in einen dicken Wollpullover |
| C | in nichts |
| D | in ein nasses Papier |

""" + SATZ + W('die Leitung', 'Wärme geht von Teilchen zu Teilchen.', 'die Strömung', 'Warme Luft oder warmes Wasser wandert.', 'die Strahlung', 'Energie reist ohne Teilchen, wie von der Sonne.', 'dämmen', 'Wärme bremsen'),
 2: """**Wärme kommt auf drei Arten von einem Ort zum anderen.** Was bewegt sich?

[[Animation puwaerme]]

[[Klick]]

> | Weg | Was passiert? |
> | Leitung | Teilchen stoßen ihre Nachbarn an. |
> | Strömung | Warme Teilchen wandern mit. |
> | Strahlung | Energie reist ohne Teilchen. |""",
 3: """**Stellt einen Löffel aus Metall, einen aus Plastik und einen aus Holz in heißes Wasser (60 °C).** Klebt oben mit Butter eine Erbse an. Welche fällt zuerst?

[[Animation puwleiter]]

[[Klick]]

| | leitet Wärme |
| Metall | [[+]] gut |
| Holz | [[+]] schlecht |
| Plastik | [[+]] schlecht |
| Luft | [[+]] sehr schlecht |

[[Klick]]

Ergänzt: „Der Griff einer Pfanne ist aus Holz oder Plastik, weil …“""",
 5: """**Die Thermoskanne hält den Tee heiß.** Was bremst welchen Weg?

| Teil | bremst |
| leerer Raum zwischen zwei Wänden | [[+]] Leitung und Strömung |
| Wand wie ein Spiegel | [[+]] Strahlung |
| Deckel | [[+]] Strömung |

[[Klick]]

Hält sie auch Eistee kalt?

[[Klick]]

Ja. Sie bremst die Wärme in beide Richtungen.""",
 6: """**Ein altes Haus verliert viel Wärme.** Ihr habt nur Geld für zwei Dinge. Was wählt ihr?

[[Animation puhausw]]

[[Klick]]

> **Dämmen** heißt: Wärme bremsen. Die meisten Dämmstoffe halten **Luft** fest, denn ruhende Luft leitet sehr schlecht.

[[Klick]]

**Richtig lüften:** Fenster 5 Minuten ganz auf, dann zu. Die Luft ist neu, und die Wände bleiben warm.""",
 8: """> | Weg | Beispiel | Bremse |
> | Leitung | Löffel in der Suppe | Holz, Luft |
> | Strö­mung | Luft über dem Heiz­körper | Deckel |
> | Strah­lung | Sonne, Lager­feuer | Spiegel |

**Rückblick:** B war richtig. Ergänze: „Der Pullover macht nichts warm. Er … die Wärme.“""",
}, {
 'st-gitter-mc': mc('Die warme Luft', 'Warum schwebt ein Heißluftballon nach oben?', ['Warme Luft steigt auf.', 'Warme Luft sinkt.', 'Der Ballon ist magnetisch.'], ['Kalte Luft sinkt, warme steigt.', 'Mit Magneten hat das nichts zu tun.'], 'Wo ist es im Zimmer wärmer, oben oder unten?', 'Warme Luft ist leichter als kalte und steigt auf.'),
 'pk-topf-mc': mc('Der Kochlöffel', 'Welcher Löffel wird in der heißen Suppe am schnellsten heiß?', ['der Löffel aus Metall', 'der Löffel aus Holz', 'der Löffel aus Plastik'], ['Holz leitet schlecht.', 'Plastik leitet schlecht.'], 'Was leitet Wärme gut?', 'Metall leitet die Wärme gut.'),
 'pk-tab': tb('Gut oder schlecht?', 'Leitet der Stoff die Wärme gut? Schreib 1 für ja und 0 für nein.', [['Stoff', 'leitet gut'], ['Kupfer', '1'], ['Holz', '?0'], ['Aluminium', '?1'], ['Wolle', '?0']], 'Metalle leiten gut.', 'Kupfer und Aluminium sind Metalle, Holz und Wolle dämmen.'),
}, """**Darauf achten:** „Der Pullover wärmt“ steckt tief in der Sprache. Den Satz „Der Pullover bremst die Wärme“ oft laut sagen lassen.""")

LL(4, 'wind', 'wi', {
 1: """**Ein volles Glas Wasser, eine Postkarte darauf. Man dreht das Glas um und lässt die Karte los. Was passiert?**

| | Ich glaube |
| A | Das Wasser rinnt sofort aus. |
| B | Die Karte klebt am Glas. |
| C | Die Luft drückt die Karte von unten an das Glas. |
| D | Das Wasser wird leichter. |

Probiert es gleich aus, über einem Waschbecken!

""" + W('der Luftdruck', 'So stark drückt die Luft.', 'aufsteigen', 'nach oben gehen', 'strömen', 'fließen', 'sinken', 'weniger werden, nach unten gehen'),
 2: """**Was macht die Luft mit einer Flasche?**

| | So geht es |
| 1 | Etwas heißes Wasser (60 °C) in eine Plastikflasche geben und schwenken. |
| 2 | Ausleeren und gleich zuschrauben. |
| 3 | Kaltes Wasser darüberlaufen lassen. |

[[Klick]]

Die Flasche wird zerdrückt! Innen ist jetzt weniger Druck. Die Luft **außen** drückt stärker.

[[Klick]]

> Luft drückt von **allen Seiten**, auch von unten.""",
 3: """**Über dir ist sehr viel Luft.** Steig mit Mia auf den Berg. Was macht die Chipspackung?

[[Animation puluftdruck]]

[[Klick]]

| | Luftdruck |
| am Meer | [[+]] hoch, rund 1000 hPa |
| am Berg | [[+]] kleiner |

[[Klick]]

> Den **Luftdruck** misst man in Hektopascal (hPa).
> Je höher man steigt, desto weniger Luft ist darüber: Der Druck **sinkt**.""",
 5: """**Ein heißer Tag am Strand.** Von wo weht der Wind? Schätz zuerst, dann drück auf Los.

[[Animation puseewind]]

[[Klick]]

| | am Tag |
| 1 | [[+]] Das Land wird schnell heiß. |
| 2 | [[+]] Warme Luft steigt auf. |
| 3 | [[+]] Vom Meer strömt Luft nach: Wind! |

[[Klick]]

> **Wind** ist Luft, die vom **hohen** zum **niedrigen** Druck strömt.""",
 6: """**Fünf Bilder.** Zeigt mit dem Arm, wohin die Luft strömt.

[[Animation puwind]]""",
 8: """> | Begriff | Merke |
> | Luftdruck | Gewicht der Luft darüber |
> | am Meer | rund 1000 hPa |
> | am Berg | kleiner |
> | warme Luft | steigt auf |
> | Wind | strömt vom hohen zum niedrigen Druck |

**Rückblick:** C war richtig. Zeichne das Glas mit der Karte. Zeichne Pfeile: So drückt die Luft.""",
}, {
 'hoehe-tab': tb('Der Druck am Berg', 'Je 5500 m Höhe wird der Luftdruck halb so groß.', [['Höhe', 'Luftdruck'], ['0 m', '1000 hPa'], ['5500 m', '?500 hPa'], ['11 000 m', '?250 hPa']], 'Immer halbieren.', 'Die Hälfte von 1000 ist 500, die Hälfte von 500 ist 250.'),
 'st-saug-mc': mc('Der Saugnapf', 'Warum hält ein Saugnapf an der Fliese?', ['Die Luft außen drückt ihn an.', 'Er ist mit Kleber gefüllt.', 'Er ist ein Magnet.'], ['Man kann ihn immer wieder verwenden, ganz ohne Kleber.', 'Fliesen sind nicht aus Eisen.'], 'Innen ist fast keine Luft.', 'Außen ist der Luftdruck größer als innen.'),
 'pk-dose-mc': mc('Der Strohhalm', 'Du trinkst mit einem Strohhalm. Was drückt den Saft hinauf?', ['die Luft auf dem Saft', 'die Zunge', 'das Glas'], ['Die Zunge ist oben, sie kann nicht von unten drücken.', 'Das Glas steht nur da.'], 'Im Mund machst du den Druck kleiner.', 'Die Luft außen drückt jetzt stärker und schiebt den Saft hinauf.'),
}, """**Darauf achten:** „Saugen“ erklärt nichts. Immer fragen: „Wer drückt stärker, die Luft innen oder die Luft außen?“""")

LL(4, 'wetter', 'wm', {
 1: """**Woraus ist eine Wolke?**

| | Ich glaube |
| A | aus Wasserdampf |
| B | aus Watte oder Rauch |
| C | aus winzigen Wassertropfen und Eis |
| D | aus kalter Luft |

""" + SATZ + W('der Wasserdampf', 'unsichtbares Wasser in der Luft', 'kondensieren', 'Dampf wird wieder zu Wasser.', 'der Nieder­schlag', 'Regen, Schnee, Hagel', 'extrem', 'viel stärker als normal'),
 2: """**Wir machen eine Wolke in der Flasche.** Das Streichholz nimmt nur die Lehrkraft.

| | So geht es |
| 1 | Warmes Wasser in eine große Plastikflasche geben und schütteln. |
| 2 | Ein wenig Rauch vom Streichholz hinein. Zuschrauben. |
| 3 | Fest drücken, dann plötzlich loslassen. |

[[Klick]]

Nebel! Beim Loslassen wird die Luft **kühler**. Aus Wasserdampf werden kleine **Tropfen**.""",
 3: """**Was passiert mit feuchter Luft, die aufsteigt?**

[[Animation puwolke]]

[[Klick]]

> Steigende Luft wird **kühler**, etwa **1 °C je 100 m**.
> Wird sie zu kühl für den Wasserdampf, **kondensiert** er: eine Wolke.

[[Klick]]

Warum fällt die Wolke nicht herunter?

[[Klick]]

Die Tropfen sind winzig. Die Luft, die aufsteigt, trägt sie. Werden sie größer, regnet es.""",
 5: """**Womit misst man was?** Wer es weiß, zeigt auf.

[[Animation puwstation]]

[[Klick]]

| Wir messen | Einheit |
| Temperatur | [[+]] °C |
| Luftdruck | [[+]] hPa |
| Regen | [[+]] mm |
| Wind | [[+]] km/h |""",
 6: """**Baut einen Regenmesser aus einer Plastikflasche.**

| | So geht es |
| 1 | Flasche oben abschneiden. Den Trichter verkehrt hineinstecken. |
| 2 | Steine hinein. Wasser bis zu einem Strich füllen: Das ist null. |
| 3 | Lineal außen ankleben. Ins Freie stellen. |

[[Klick]]

| | Mo | Di | Mi | Do | Fr |
| Regen in mm | | | | | |
| Himmel | | | | | |""",
 7: """**1 mm Regen klingt wenig.** Schieb den Regler bis 100 mm.

[[Animation puregen]]

[[Klick]]

| Gefahr | Was tun? |
| Gewitter | [[+]] ins Haus oder ins Auto, nie unter einen Baum |
| viel Regen | [[+]] weg vom Bach, nicht in den Keller |
| Sturm | [[+]] nicht in den Wald |
| Hitze | [[+]] trinken, in den Schatten |

[[Klick]]

**Warnfarben:** Gelb (aufpassen), Orange (gefährlich), Rot (sehr gefährlich).""",
 9: """> | Begriff | Merke |
> | Wolke | Tröpfchen und Eiskristalle |
> | aufsteigende Luft | wird kühler, 1 °C je 100 m |
> | Barometer | misst den Luftdruck |
> | Hygrometer | misst die Luft­feuchtigkeit |
> | 1 mm Regen | 1 Liter auf 1 m² |

**Rückblick:** C war richtig. Schau heute den Wetterbericht an. Schreib auf: Temperatur, Regen, Wind.""",
}, {
 'hoehe-tab': tb('Die Luft steigt auf', 'Luft wird beim Aufsteigen um 1 °C je 100 m kühler. Am Boden hat sie 20 °C.', [['Höhe', 'Temperatur'], ['0 m', '20 °C'], ['100 m', '?19 °C'], ['300 m', '?17 °C'], ['1000 m', '?10 °C']], 'Für je 100 m zieh 1 °C ab.', '20 − 1 = 19, 20 − 3 = 17, 20 − 10 = 10.'),
 'regen-tab': tb('Wie viel Wasser?', '1 mm Regen ist 1 Liter auf 1 m².', [['Regen', 'Wasser auf 1 m²'], ['1 mm', '1 Liter'], ['5 mm', '?5 Liter'], ['20 mm', '?20 Liter'], ['100 mm', '?100 Liter']], 'Gleich viele Liter wie Millimeter.', '100 mm sind 100 Liter auf jedem Quadratmeter. Das sind zehn Kübel.'),
 'st-karte-mc': mc('Die Warnung', 'Die Wetter-App zeigt für morgen Rot. Was heißt das?', ['sehr gefährlich, am besten daheimbleiben', 'es wird schön warm', 'ein wenig aufpassen'], ['Rot ist die höchste Warnstufe.', 'Das wäre Gelb.'], 'Gelb, Orange, Rot: Was ist am stärksten?', 'Rot heißt: sehr gefährlich.'),
 'pk-auto-mc': mc('Gewitter im Freien', 'Es blitzt, und du bist am Fußballplatz. Wohin gehst du?', ['ins Haus oder ins Auto', 'unter den großen Baum', 'in die Mitte vom Platz'], ['Der Blitz schlägt oft in Bäume ein.', 'Dort bist du der höchste Punkt.'], 'Nie unter einen Baum!', 'Im Haus und im Auto bist du sicher.'),
 'pk-tab': tb('Regen in der Woche', 'Zähl den Regen zusammen.', [['Tage', 'Regen', 'zusammen'], ['Montag', '2 mm', '2 mm'], ['Dienstag', '5 mm', '?7 mm'], ['Mittwoch', '3 mm', '?10 mm'], ['Donnerstag', '0 mm', '?10 mm']], 'Immer zum Ergebnis davor dazuzählen.', '2 + 5 = 7, 7 + 3 = 10, 10 + 0 = 10.'),
}, """**Darauf achten:** Wasserdampf ist unsichtbar. Alles, was man weiß sieht (Wolke, Nebel, Atem im Winter), sind schon Tropfen.""")

LL(4, 'treibhaus', 'tr', {
 1: """**Mond und Erde sind gleich weit von der Sonne weg. Am Mond ist es im Mittel viel kälter. Warum?**

| | Ich glaube |
| A | Die Erde heizt von innen. |
| B | Die Lufthülle der Erde hält Wärme zurück. |
| C | Am Mond scheint die Sonne schwächer. |
| D | Auf der Erde gibt es mehr Heizungen. |

""" + SATZ + W('die Lufthülle', 'die Luft rund um die Erde', 'das Infrarot', 'Strahlung, die man als Wärme spürt', 'das Treibhausgas', 'ein Gas, das Wärmestrahlung auffängt', 'verschlucken', 'aufnehmen, nicht zurückgeben'),
 2: """**Was wird wärmer: schwarzes oder weißes Papier?** Ihr braucht eine Lampe und zwei Thermometer.

| | So geht es |
| 1 | Steckt ein Thermometer in schwarzes, eines in weißes Papier. |
| 2 | Leuchtet auf beide, gleich weit weg. |
| 3 | Lest alle 2 Minuten ab. |

[[Klick]]

| Zeit in min | 0 | 2 | 4 | 6 |
| schwarz | | | | |
| weiß | | | | |

[[Klick]]

Ergänzt: „Das … Papier wird wärmer, weil es das Licht …“""",
 3: """**Zehn Portionen Sonnenlicht fallen auf den Boden. Wie viele kommen zurück?** Schätz zuerst.

[[Animation pualbedo]]

[[Klick]]

| | Das Licht wird |
| Schnee | [[+]] zurückgeworfen |
| dunkles Meer | [[+]] verschluckt |

[[Klick]]

> Helle Flächen werfen Licht **zurück**, dunkle verschlucken es und werden **warm**.""",
 5: """**Die Sonne wärmt die Erde. Die Erde strahlt Wärme wieder ab.** Nimm zuerst alle Treibhausgase weg. Gib dann immer mehr dazu.

[[Animation putreib]]

[[Klick]]

| | Das passiert |
| 1 | [[+]] Sonnenlicht wärmt den Boden. |
| 2 | [[+]] Der Boden strahlt Infrarot ab. |
| 3 | [[+]] Treibhausgase fangen einen Teil ab und schicken ihn zurück. |

[[Klick]]

> Treibhausgase sind zum Beispiel **Wasserdampf**, **CO₂** und **Methan**.
> Ohne sie hätte die Erde **−18 °C**. Mit mehr davon wird es **wärmer**.""",
 6: """**Wir spielen die Lufthülle.** Zehn Kinder sind Wärmestrahlung. Drei Kinder sind CO₂.

| | Regeln |
| 1 | Die Strahlung geht von der Tafel zur Rückwand (Weltall). |
| 2 | Berührt dich ein CO₂-Kind? Dreh dich einmal und geh in die neue Richtung weiter. |
| 3 | Nach 20 Sekunden: Wie viele sind im Weltall? |
| 4 | Noch einmal mit sechs CO₂-Kindern. |

[[Klick]]

Ergänzt: „Mit mehr CO₂ kommen … Kinder ins Weltall.“""",
 8: """> | | Merke |
> | herein | Licht der Sonne |
> | hinaus | Infrarot der warmen Erde |
> | Treibhausgase | fangen Infrarot ab |
> | ohne sie | −18 °C |
> | mehr davon | Es wird wärmer. |

**Rückblick:** B war richtig. Zeichne Sonne, Erde und zwei Pfeile: einen herein, einen hinaus.""",
}, {
 'tab': tb('Herein und hinaus', 'Was hereinkommt und nicht hinausgeht, macht die Erde wärmer.', [['herein', 'hinaus', 'bleibt'], ['10', '10', '0'], ['10', '8', '?2'], ['10', '7', '?3']], 'herein minus hinaus', '10 − 8 = 2 und 10 − 7 = 3.'),
 'st-nacht-mc': mc('Das schwarze Auto', 'Zwei Autos stehen in der Sonne, eines schwarz, eines weiß. Welches wird heißer?', ['das schwarze', 'das weiße', 'beide gleich'], ['Weiß wirft viel Licht zurück.', 'Die Farbe macht einen Unterschied.'], 'Denk an das Papier unter der Lampe.', 'Schwarz verschluckt das Licht und wird warm.'),
}, """**Darauf achten:** Der Treibhauseffekt ist nicht dasselbe wie das Ozonloch. Und: Ohne ihn gäbe es uns nicht, nur zu viel davon ist ein Problem.""")

LL(4, 'klimawandel', 'kw', {
 1: """**Ein Hitzetag hat 30 °C oder mehr. Wie viele gab es früher in Linz, und wie viele 2024?**

| | früher | 2024 |
| A | 15 | 18 |
| B | 5 | 12 |
| C | 5 | 38 |
| D | 20 | 20 |

[[Klick]]

Schau erst jetzt nach:

[[Animation puhitze]]

[[Klick]]

""" + W('das Wetter', 'wie es heute ist', 'das Klima', 'wie es im Durchschnitt über 30 Jahre ist', 'der Durch­schnitt', 'der mittlere Wert', 'die Ursache', 'der Grund'),
 2: """**CO₂ ist ein Treibhausgas. Wie viel davon ist in der Luft?** Schieb den Regler Jahr für Jahr weiter.

[[Animation pudaten]]

[[Klick]]

| Jahr | CO₂ in ppm |
| 1960 | [[+]] 317 |
| 2024 | [[+]] 424 |

[[Klick]]

> **ppm** heißt „Teilchen je Million“. 424 ppm: Von einer Million Luftteilchen sind 424 CO₂.""",
 3: """**Früher waren es immer rund 280 ppm. Woher kommt das zusätzliche CO₂?**

[[Klick]]

| Woher? | Beispiel |
| Kohle, Öl, Gas | [[+]] heizen, Auto fahren, Strom |
| Wald abholzen | [[+]] Die Bäume fehlen. |
| Landwirtschaft | [[+]] Kühe machen Methan. |

[[Klick]]

> Das Klima hat sich seit 1850 vor allem durch den **Menschen** erwärmt.
> **Wetter** ist, was heute passiert. **Klima** ist der Durchschnitt über **30 Jahre**.""",
 5: """**Eis schmilzt. Steigt dann das Wasser?** Ihr braucht zwei Gläser mit Steinen und Eiswürfel.

| | So geht es |
| Glas 1 | Das Eis schwimmt im Wasser. |
| Glas 2 | Das Eis liegt oben auf den Steinen. |

Macht in beiden Gläsern sofort einen Strich beim Wasser. Wartet, bis das Eis weg ist.

[[Klick]]

| | Das Wasser |
| Glas 1 (wie am Nordpol) | [[+]] bleibt gleich hoch |
| Glas 2 (wie in Grönland) | [[+]] steigt |

[[Klick]]

Nur schmelzendes Eis **an Land** lässt das Meer steigen. Dazu kommt: Warmes Wasser braucht mehr Platz.""",
 6: """**Sechs Sätze, die man oft hört.** Steht auf, wenn ihr glaubt: Das stimmt.

[[Animation puklimafakt]]""",
 7: """**Zwei erfundene Schlagzeilen. Welcher würdest du glauben?**

| | |
| 1 | „Kältester April seit Jahren, die Erwärmung war ein Irrtum!“ |
| 2 | „GeoSphere Austria: Zehn der elf wärmsten Jahre liegen nach 2010“ |

[[Klick]]

| Frage | Nr. 1 | Nr. 2 |
| Wer sagt es? | [[+]] steht nicht da | [[+]] ein Institut |
| Wie lange? | [[+]] ein Monat | [[+]] viele Jahre |

[[Klick]]

Nr. 2 kann man nachprüfen. Nr. 1 verwechselt **Wetter** und **Klima**.""",
 9: """> | | Merke |
> | CO₂ | von 280 auf rund 424 ppm |
> | Erde | etwa 1,4 °C wärmer als um 1850 |
> | Österreich | etwa 3 °C wärmer |
> | Ursache | vor allem Kohle, Öl und Gas |
> | Folgen | mehr Hitze, Starkregen, weniger Eis |

**Rückblick:** C war richtig. Ergänze: „Wetter ist heute. Klima ist …“""",
}, {
 'tab': tb('Mehr CO₂', 'CO₂ in der Luft, gerundet. Um wie viel ist es gestiegen?', [['von', 'bis', 'mehr'], ['300', '320', '20'], ['370', '390', '?20'], ['390', '420', '?30']], 'bis minus von', '390 − 370 = 20 und 420 − 390 = 30.'),
 'st-linie-mc': mc('Wetter oder Klima?', 'Welcher Satz ist über das Klima?', ['Die Sommer sind seit 30 Jahren immer heißer geworden.', 'Heute regnet es in Linz.', 'Morgen kommt ein Gewitter.'], ['Heute ist Wetter.', 'Morgen ist auch Wetter.'], 'Klima ist über viele Jahre.', '30 Jahre sind ein langer Zeitraum, das ist Klima.'),
 'pk-profil-mc': mc('Was macht CO₂?', 'Wobei entsteht CO₂?', ['wenn man Benzin verbrennt', 'wenn man mit dem Rad fährt', 'wenn sich ein Windrad dreht'], ['Ein Rad braucht kein Benzin.', 'Wind macht kein CO₂.'], 'Kohle, Öl und Gas.', 'Benzin wird aus Öl gemacht. Beim Verbrennen entsteht CO₂.'),
}, """**Darauf achten:** Manche Kinder machen sich Sorgen. Nach diesem Lernpfad gleich mit 4.8 weitermachen: Was kann man tun?""")

LL(4, 'klimaschutz', 'ks', {
 1: """**Womit spart ein Mensch am meisten CO₂?**

| | Ich glaube |
| A | nie mehr ein Plastiksackerl |
| B | das Ladegerät immer ausstecken |
| C | einmal nicht nach Mallorca fliegen |
| D | alle Lampen gegen LED tauschen |

""" + SATZ + W('sparen', 'weniger verbrauchen', 'der Ausstoß', 'was in die Luft geblasen wird', 'klima­neutral', 'nicht mehr CO₂ hinein, als wieder hinausgeht', 'die Gemeinde', 'dein Ort'),
 2: """**Die Luft ist wie eine Badewanne. CO₂ rinnt hinein, nur wenig rinnt ab.** Dreh am Hahn!

[[Animation puwanne]]

[[Klick]]

| Der Hahn | Das Wasser |
| bleibt gleich offen | [[+]] steigt immer weiter |
| ist halb zu | [[+]] steigt langsamer |
| ist zu | [[+]] steigt nicht mehr |

[[Klick]]

> **Klimaneutral** heißt: nicht mehr CO₂ ausstoßen, als Wälder und Technik wieder aufnehmen.
> Die EU will das bis **2050** schaffen, Österreich schon bis **2040**.""",
 3: """**Fünf Paare. Was spart mehr?** Zeigt links oder rechts.

[[Animation puspar]]

[[Klick]]

Viel sparen: **Heizen, Auto, Flüge, Fleisch**. Wenig sparen: Sackerl und Ladegerät.""",
 5: """**Wer kann etwas tun?** Findet zu jeder Zeile ein eigenes Beispiel.

| Wer? | Beispiel |
| ich und meine Familie | [[+]] mit dem Rad fahren, weniger Fleisch essen |
| die Gemeinde | [[+]] Radwege, mehr Busse, Solardach |
| alle Länder zusammen | [[+]] Vertrag von Paris: unter 2 °C bleiben |""",
 6: """**Wie viel CO₂ macht dein Schulweg?** So viel ist es für **1 km** und eine Person:

| Auto | Bus | Bahn | Rad |
| 140 g | 40 g | 3 g | 0 g |

[[Klick]]

| Weg | womit | CO₂ |
| 5 km | Auto | [[+]] 700 g |
| 5 km | Bus | [[+]] 200 g |
| mein Weg: | | |

[[Klick]]

Ergänze: „Ich komme mit … Das macht … Gramm CO₂.“""",
 7: """**Vier Meinungen, vier Ecken. Wo stellst du dich hin?**

| Ecke | Meinung |
| 1 | „Jeder Mensch soll selbst entscheiden.“ |
| 2 | „Der Staat soll Regeln machen.“ |
| 3 | „Wer viel CO₂ macht, soll viel zahlen.“ |
| 4 | „Zuerst sollen die reichen Länder sparen.“ |

[[Klick]]

Sag deinen Grund: „Ich stehe hier, weil …“ Du darfst danach die Ecke wechseln.""",
 9: """> | | Merke |
> | spart viel | Heizen, Auto, Flüge, Fleisch |
> | spart wenig | Sackerl, Ladegeräte |
> | klimaneutral | nicht mehr hinein, als wieder hinausgeht |
> | wer? | ich, Gemeinde, Welt |

**Rückblick:** C war richtig. Schreibt einen Satz an eure Gemeinde: „Wir wünschen uns …, weil …“""",
}, {
 'tab': tb('Nach Wien', 'Von Linz nach Wien sind es rund 200 km. Rechne für eine Person.', [['womit', 'je km', '200 km'], ['Bahn', '3 g', '600 g'], ['Bus', '40 g', '?8000 g'], ['Auto', '140 g', '?28000 g']], 'mal 200', '40 · 200 = 8000 und 140 · 200 = 28 000.'),
 'weg-tab': tb('Der Schulweg', 'Ein Auto macht 140 g CO₂ je km. Der Schulweg ist 1 km lang.', [['', 'CO₂'], ['1 km', '140 g'], ['hin und zurück', '?280 g'], ['10 km', '?1400 g']], 'Hin und zurück sind 2 km.', '2 · 140 = 280 und 10 · 140 = 1400.'),
 'st-halb-mc': mc('Die Badewanne', 'Das Wasser in der Badewanne steigt. Wann steigt es nicht mehr?', ['wenn nicht mehr hineinrinnt, als abrinnt', 'wenn man den Hahn halb zudreht', 'wenn man wartet'], ['Dann steigt es noch, nur langsamer.', 'Warten hilft nicht, der Hahn ist ja offen.'], 'hinein und hinaus vergleichen', 'Gleich viel hinein wie hinaus: Das ist klimaneutral.'),
 'st-ebene-mc': mc('Wer entscheidet?', 'Der Schulweg ist gefährlich, es gibt keinen Radweg. Wer kann einen bauen?', ['die Gemeinde', 'du allein', 'die Wetterstation'], ['Du kannst es aber vorschlagen.', 'Die misst nur das Wetter.'], 'ich, Gemeinde oder Welt?', 'Für Straßen und Radwege im Ort ist die Gemeinde zuständig.'),
}, """**Darauf achten:** Kinder entscheiden nicht, wie daheim geheizt oder Urlaub gemacht wird. Keine Schuldgefühle machen. Gut ist die Frage: Was können wir gemeinsam vorschlagen?""")

LL(4, 'kraftwerke', 'kr', {
 1: """**Woher kommt in Österreich der meiste Strom?**

| | Ich glaube |
| A | aus Atomkraft |
| B | aus Wind |
| C | aus Wasserkraft |
| D | aus Kohle |

[[Klick]]

| Von 100 Lampen brennen | mit |
| [[+]] 51 | Wasser |
| [[+]] 13 | Sonne |
| [[+]] 13 | Gas |
| [[+]] 12 | Wind |
| [[+]] 11 | Holz und anderem |

[[Klick]]

""" + W('der Generator', 'macht aus Bewegung Strom', 'erneuerbar', 'geht nie aus: Wasser, Wind, Sonne', 'der Speicher', 'hebt Energie für später auf', 'der Haushalt', 'alle, die in einer Wohnung leben'),
 2: """**Baut ein Windrad, das Büroklammern hebt.** Ihr braucht Papier, einen Holzspieß, einen Trinkhalm und einen Faden.

| | So geht es |
| 1 | Papierrad falten und auf den Spieß stecken. |
| 2 | Spieß durch den Halm schieben. Halm am Tisch ankleben. |
| 3 | Faden mit Klammern an den Spieß binden. Mit dem Föhn (kalt) blasen. |

[[Klick]]

| | Wie viele Klammern? |
| 2 Flügel | |
| 4 Flügel | |

[[Klick]]

Ergänzt: „Der Wind bewegt das …, das Rad hebt die …“""",
 3: """**Sechs Kraftwerke. Welcher Teil kommt fast überall vor?**

[[Animation pukwkette]]

[[Klick]]

> Fast jedes Kraftwerk dreht einen **Generator**. Er macht aus Bewegung Strom.
> Nur die **Solarzelle** macht aus Licht direkt Strom.""",
 5: """**Du bist für den Strom in einer kleinen Stadt zuständig.** Was baust du? Schaffst du es auch am trüben Tag?

[[Animation pudorf]]

[[Klick]]

Ergänzt: „In der Nacht macht die … keinen Strom. Dann brauchen wir …“

[[Klick]]

> Strom muss genau dann gemacht werden, **wenn er gebraucht wird**.
> Sonne und Wind brauchen darum **Speicher** und **Leitungen**.""",
 6: """**Jedes Kraftwerk hat Vorteile und Nachteile.** Jede Gruppe stellt eines vor.

| | gut | schlecht |
| Wasser | [[+]] Tag und Nacht | [[+]] stört die Fische |
| Wind | [[+]] stark im Winter | [[+]] weht nicht immer |
| Sonne | [[+]] Platz am Dach | [[+]] in der Nacht nichts |
| Gas | [[+]] läuft sofort an | [[+]] viel CO₂ |
| Atom | [[+]] wenig CO₂ | [[+]] gefährlicher Abfall |""",
 7: """**Neben dem Dorf sollen zwei Windräder stehen.** Zieht eine Rolle. Was ist dir wichtig?

| Rolle | Mir ist wichtig |
| Bürger­meisterin | Geld für das Dorf |
| Nachbar | Ruhe, schöne Aussicht |
| Firma | viel Wind |
| Vogel­schützer | Vögel |
| Jugend­liche | gutes Klima |

[[Klick]]

Sag: „Ich bin … Ich bin dafür (dagegen), weil …“ Am Ende stimmt ihr ab.""",
 9: """> | | Merke |
> | Generator | macht aus Bewegung Strom |
> | erneuerbar | Wasser, Wind, Sonne, Holz |
> | fossil | Kohle, Öl, Gas: viel CO₂ |
> | Problem | Strom wird nicht immer dann gemacht, wenn man ihn braucht |
> | Lösung | Speicher, Leitungen, Sparen |

**Rückblick:** C war richtig. Wo ist das nächste Kraftwerk bei euch? Frag jemanden zu Hause.""",
}, {
 'tab': tb('Für wie viele reicht das?', 'Ein Haushalt braucht im Jahr rund 3000 kWh.', [['Anlage', 'kWh im Jahr', 'Haus­halte'], ['kleines Solardach', '3000', '1'], ['Solardach', '6000', '?2'], ['zehn kleine Dächer', '30 000', '?10']], 'durch 3000', '6000 : 3000 = 2 und 30 000 : 3000 = 10.'),
 'st-plan-mc': mc('Nur Sonne?', 'Ein Dorf hat nur Solardächer. Wann fehlt der Strom?', ['in der Nacht', 'zu Mittag im Sommer', 'nie'], ['Da gibt es am meisten.', 'Die Sonne scheint nicht immer.'], 'Was braucht eine Solarzelle?', 'Ohne Licht macht die Solarzelle keinen Strom.'),
 'pk-atom-mc': mc('Ohne Generator', 'Welches Kraftwerk braucht keinen Generator?', ['die Solarzelle', 'das Windrad', 'das Wasserkraftwerk'], ['Der Wind dreht einen Generator.', 'Das Wasser dreht einen Generator.'], 'Welches macht Strom direkt aus Licht?', 'Die Solarzelle macht aus Licht direkt Strom.'),
 'pk-tab': tb('CO₂ beim Strom', 'Gaskraftwerk: 500 g CO₂ für 1 kWh. Solardach: 50 g für 1 kWh.', [['Strom', 'Gas', 'Solar'], ['1 kWh', '500 g', '50 g'], ['2 kWh', '?1000 g', '?100 g'], ['10 kWh', '?5000 g', '?500 g']], 'mal 2 und mal 10', '2 · 500 = 1000, 10 · 50 = 500.'),
}, """**Darauf achten:** Beim Rollenspiel geben die Satzanfänge Sicherheit. Wer nicht spielen will, zählt die Stimmen oder schreibt die Gründe auf.""")

LL(4, 'strahlung', 'sr', {
 1: """**Was davon ist Strahlung?** Steht bei jedem auf, bei dem ihr Ja sagt.

| | |
| A | das Signal vom WLAN |
| B | die Wärme vom Lagerfeuer |
| C | das Licht einer Lampe |
| D | das Röntgenbild beim Arzt |

""" + W('unsichtbar', 'Man kann es nicht sehen.', 'das Infrarot', 'Wärmestrahlung', 'UV', 'macht Sonnenbrand', 'das Röntgen', 'zeigt Knochen', 'schädigen', 'krank oder kaputt machen'),
 2: """**Haltet eine Fernbedienung vor die Handykamera und drückt eine Taste.** Was seht ihr am Handy?

[[Klick]]

Ein Licht blinkt! Die Fernbedienung sendet **Infrarot**. Unser Auge sieht es nicht, manche Kameras schon.

[[Klick]]

**Zweiter Versuch: UV-Perlen.** Sie werden in der Sonne bunt. Deckt sie ab und wartet eine Minute.

| Schutz | Wird die Perle bunt? |
| ohne | |
| Sonnencreme | |
| T-Shirt | |""",
 3: """**Radio, Licht und Röntgen sind Verwandte.** Tipp sie der Reihe nach an.

[[Animation pustrahlen]]

[[Klick]]

| Strahlung | Das kenne ich |
| Radiowellen | [[+]] Radio, WLAN, Handy |
| Infrarot | [[+]] Wärme vom Feuer |
| Licht | [[+]] alles, was ich sehe |
| UV | [[+]] Sonnenbrand |
| Röntgen | [[+]] Bild von Knochen |

[[Klick]]

> Alle sind gleich schnell wie Licht.
> **UV**, **Röntgen** und **Gamma** können Zellen schädigen.""",
 5: """**Zehn Strahlen fliegen auf eine Wand. Wie viele kommen durch?** Schätzt zuerst.

[[Animation pudurch]]

[[Klick]]

| | Glas | Hand | Blei |
| Licht | [[+]] ja | [[+]] kaum | [[+]] nein |
| UV | [[+]] kaum | [[+]] nein | [[+]] nein |
| Röntgen | [[+]] ja | [[+]] Haut ja, Knochen kaum | [[+]] nein |""",
 6: """**Du schaust ein Video. Welche Strahlung bringt es zu dir?**

| Weg | Strahlung |
| WLAN im Zimmer | [[+]] Radiowellen |
| Glasfaser unter der Straße | [[+]] Infrarot |
| Bildschirm zum Auge | [[+]] Licht |

[[Klick]]

**Sucht im Internet:** „Ist Handystrahlung gefährlich?“ Fragt bei jeder Seite:

| Frage | ja oder nein? |
| Steht da, wer es geschrieben hat? | |
| Gibt es Messungen? | |
| Will jemand etwas verkaufen? | |""",
 8: """> | | Merke |
> | Radio, Mikrowellen | Nachrichten, Kochen |
> | Infrarot | Wärme, Fernbedienung |
> | Licht | das Einzige, was wir sehen |
> | UV | Sonnenbrand: Schatten, T-Shirt, Creme |
> | Röntgen, Gamma | Medizin, nur so viel wie nötig |

**Rückblick:** Alle vier sind Strahlung. Nicht jede Strahlung ist gefährlich. Nenne eine harmlose und eine gefährliche.""",
}, {
 'tab': tb('Sonnencreme', 'Ohne Creme bekommt Lena nach 10 Minuten einen Sonnenbrand. Faktor 5 heißt: höchstens fünfmal so lang.', [['Faktor', 'Zeit'], ['ohne', '10 min'], ['5', '?50 min'], ['10', '?100 min'], ['30', '?300 min']], '10 mal den Faktor', '5 · 10 = 50, 10 · 10 = 100, 30 · 10 = 300.'),
 'st-schnell-mc': mc('Schutz vor UV', 'Die Sonne brennt zu Mittag vom Himmel. Was schützt dich am besten?', ['im Schatten bleiben', 'dunkle Haare', 'viel trinken'], ['Die Haut braucht auch Schutz.', 'Trinken ist gut, aber es hält kein UV auf.'], 'Schatten, T-Shirt, Creme.', 'Im Schatten trifft dich viel weniger UV.'),
 'pk-wolke-mc': mc('Am Schnee', 'Warum bekommt man beim Schifahren leicht einen Sonnenbrand?', ['Der Schnee wirft das UV zurück.', 'Der Schnee ist kalt.', 'Die Schi reiben am Schnee.'], ['Von Kälte kommt kein Sonnenbrand.', 'Das macht kein UV.'], 'Was machen helle Flächen mit Licht?', 'UV kommt von oben und vom Schnee zurück.'),
 'pk-tab': tb('So schnell wie Licht', 'Radiowellen schaffen in 1 Sekunde 300 000 km.', [['Zeit', 'Weg'], ['1 s', '300 000 km'], ['2 s', '?600000 km'], ['10 s', '?3000000 km']], 'mal 2 und mal 10', '2 · 300 000 = 600 000 und 10 · 300 000 = 3 000 000.'),
}, """**Darauf achten:** Beim Wort „Strahlung“ denken viele sofort an Gefahr. Darum zuerst die Lampe und das Lagerfeuer nennen lassen. Zum Abdecken der Perlen nur Creme und Stoff verwenden.""")

LL(4, 'zerfall', 'ze', {
 1: """**100 Atome. Nach einer Stunde sind noch 50 da, die anderen sind zerfallen. Wie viele sind es nach zwei Stunden?**

| | Ich glaube |
| A | 0 |
| B | 25 |
| C | 50 |
| D | 100 |

""" + SATZ + W('der Kern', 'die Mitte von einem Atom', 'zerfallen', 'auseinandergehen, zu etwas anderem werden', 'der Zufall', 'Man kann es nicht vorhersagen, wie beim Würfeln.', 'die Hälfte', 'einer von zwei gleichen Teilen'),
 2: """**Jede Gruppe hat 50 Münzen.** Werft alle. Wer „Zahl“ zeigt, ist zerfallen und kommt weg. Zählt, was übrig ist.

| Wurf | 0 | 1 | 2 | 3 | 4 |
| übrig | 50 | | | | |

[[Klick]]

Ergänzt: „Bei jedem Wurf kommt ungefähr die … weg.“

[[Klick]]

Ungefähr die **Hälfte**. Ganz genau kann man es nie vorhersagen.""",
 3: """**60 Würfel. Weißt du, welcher als Nächster wegkommt?**

[[Animation puwuerfel]]

[[Klick]]

> Wann **ein** Kern zerfällt, ist **Zufall**.
> Von **sehr vielen** zerfällt in gleicher Zeit immer der gleiche **Anteil**.""",
 4: """**In einer Halbwertszeit zerfällt die Hälfte der Kerne.** Und dann?

| Halbwerts­zeiten | übrig |
| 0 | 800 |
| 1 | [[+]] 400 |
| 2 | [[+]] 200 |
| 3 | [[+]] 100 |

[[Klick]]

Jeder Stoff hat seine eigene Halbwertszeit:

| Stoff | Halbwerts­zeit |
| Technetium (Medizin) | 6 Stunden |
| Radon (Luft im Keller) | 4 Tage |
| Plutonium (Atommüll) | 24 000 Jahre |""",
 6: """**Beim Zerfall fliegt etwas heraus.** Es gibt drei Arten von Strahlung.

[[Animation pustrahler]]

[[Klick]]

| | Was hält es auf? |
| α (Alpha) | [[+]] ein Blatt Papier |
| β (Beta) | [[+]] ein paar mm Aluminium |
| γ (Gamma) | [[+]] dickes Blei schwächt es |

[[Klick]]

> **Radioaktiv** ist ein Stoff, dessen Kerne von selbst zerfallen und dabei Strahlung aussenden.""",
 7: """**In jedem Lebewesen ist ein wenig Kohlenstoff-14. Nach dem Tod zerfällt es.** So findet man heraus, wie alt etwas ist.

| übrig | Jahre vergangen |
| alles | 0 |
| die Hälfte | [[+]] 5700 |
| ein Viertel | [[+]] 11 400 |

[[Klick]]

Bei Ötzi war noch etwas mehr als die Hälfte da. Ist er älter oder jünger als 5700 Jahre?

[[Klick]]

Jünger: Er ist rund **5300 Jahre** alt.""",
 9: """> | | Merke |
> | radioaktiv | Der Kern zerfällt von selbst. |
> | ein Kern | Zufall |
> | viele Kerne | In der Halbwertszeit zerfällt die Hälfte. |
> | α, β, γ | Papier, Aluminium, dickes Blei |

**Rückblick:** B war richtig. Ergänze: „Es zerfällt immer die Hälfte von dem, was …“""",
}, {
 'hz-tab': tb('Immer die Hälfte', 'Die Halbwertszeit ist 6 Stunden. Am Anfang sind es 800 Kerne.', [['Stunden', 'übrig'], ['0', '800'], ['6', '?400'], ['12', '?200'], ['18', '?100']], 'Immer halbieren.', '800, 400, 200, 100.'),
 'st-drei-mc': mc('Zwei Halbwertszeiten', 'Am Anfang sind es 400 Kerne. Wie viele sind es nach zwei Halbwertszeiten?', ['100', '200', '0'], ['So viele sind es nach einer Halbwertszeit.', 'Es bleibt immer die Hälfte übrig.'], 'Zweimal halbieren.', '400, 200, 100.'),
 'st-muenze-mc': mc('Nur ein Kern', 'Wann zerfällt ein einzelner Kern?', ['Das weiß niemand, es ist Zufall.', 'genau nach einer Halbwertszeit', 'immer zu Mittag'], ['Die Halbwertszeit gilt nur für sehr viele Kerne.', 'Kerne kennen keine Uhrzeit.'], 'Denk an die Würfel.', 'Bei einem einzelnen Kern entscheidet der Zufall.'),
 'pk-gedaecht-mc': mc('Der Würfel', 'Du hast gerade eine Sechs gewürfelt. Wie ist es beim nächsten Wurf?', ['Eine Sechs ist genauso wahrscheinlich wie vorher.', 'Es kommt sicher keine Sechs.', 'Es kommt sicher wieder eine Sechs.'], ['Der Würfel merkt sich nichts.', 'Sicher ist beim Würfeln nichts.'], 'Kann sich ein Würfel etwas merken?', 'Jeder Wurf ist neu, der Würfel hat kein Gedächtnis.'),
 'pk-tab': tb('Radon im Keller', 'Radon hat eine Halbwertszeit von rund 4 Tagen. In einer Flasche sind 200 Kerne.', [['Tage', 'übrig'], ['0', '200'], ['4', '?100'], ['8', '?50']], 'Immer halbieren.', '200, 100, 50.'),
}, """**Darauf achten:** Hier mit Münzen statt mit Würfeln arbeiten: Bei jedem Wurf kommt die Hälfte weg, ein Wurf ist also genau eine Halbwertszeit.""")

LL(4, 'schutz', 'is', {
 1: """**Woher bekommen Menschen in Österreich die meiste ionisierende Strahlung?**

| | Ich glaube |
| A | aus Atomkraftwerken |
| B | vom Handy |
| C | aus dem Boden und aus der Medizin |
| D | aus dem Mikrowellenherd |

""" + SATZ + W('ionisierend', 'so stark, dass sie Zellen schaden kann', 'die Dosis', 'wie viel man abbekommt', 'Radon', 'ein Gas aus dem Boden', 'der Aufenthalt', 'wie lange man dort ist', 'die Abschirmung', 'eine Wand, die Strahlung aufhält'),
 2: """**In einem Jahr bekommt jeder Mensch etwas ab, im Durchschnitt rund 6 mSv.** Woher kommt das meiste?

| Woher? | mSv im Jahr |
| Radon aus dem Boden | [[+]] 3 |
| Medizin (Röntgen, CT) | [[+]] 1,7 |
| Weltall, Gestein, Essen | [[+]] 1,3 |
| Atomkraftwerke | [[+]] unter 0,1 |

[[Klick]]

> **Ionisierende** Strahlung reißt Elektronen aus Atomen. Das kann Zellen beschädigen.
> Die **Dosis** misst man in **Millisievert** (mSv).

[[Klick]]

**Gegen Radon hilft:** den Keller lüften.""",
 3: """**Wo bekommt man mehr ab?** Zeigt links oder rechts.

[[Animation pudosen]]""",
 5: """**Abstand, Aufenthalt, Abschirmung: So schützt man sich.** Probier alle drei aus. Wird es leiser?

[[Animation pugeiger]]

[[Klick]]

| | Das hilft |
| Abstand | [[+]] weit weg bleiben |
| Aufenthalt | [[+]] nur kurz bleiben |
| Abschirmung | [[+]] Blei oder dicker Beton |

[[Klick]]

> Doppelt so weit weg: nur mehr ein Viertel.
> Halb so lang: nur mehr die Hälfte.""",
 6: """**Papier, Aluminium, Blei: Was hält welche Strahlung auf?**

[[Animation abschirmung]]

[[Klick]]

| Strahlung | Das genügt |
| α | [[+]] Papier |
| β | [[+]] Aluminium |
| γ | [[+]] dickes Blei (schwächt sie) |

[[Klick]]

Achtung: Atmet man einen α-Strahler ein, trifft er die Zellen direkt. Darum ist Radon ein Problem.""",
 7: """**Strahlung kann schaden. Strahlung kann auch helfen.** Dafür oder dagegen? Daumen hoch oder runter.

| Fall | Warum? |
| Röntgen nach einem Sturz | [[+]] gut: Man sieht den Bruch. |
| CT bei Schnupfen | [[+]] nicht gut: Es nützt nichts. |
| Strahlen gegen Krebs | [[+]] gut: Sie töten kranke Zellen. |

[[Klick]]

> Ist der **Nutzen größer** als das **Risiko**?
> So wenig **wie möglich**, so viel **wie nötig**.""",
 9: """> | | Merke |
> | ionisierend | α, β, γ und Röntgen |
> | 6 mSv | im Jahr, Durchschnitt in Österreich |
> | größte Quelle | Radon: lüften! |
> | Schutz | Abstand, Aufenthalt, Abschirmung |
> | Medizin | Nutzen größer als Risiko |

**Rückblick:** C war richtig. Sag die drei A auf, ohne hinzuschauen.""",
}, {
 'dosis-tab': tb('Wie viel Dosis?', 'Ein Flug nach New York bringt ungefähr 0,05 mSv.', [['Flüge', 'Dosis'], ['1', '0,05 mSv'], ['2', '?0,1 mSv'], ['10', '?0,5 mSv']], 'mal 2 und mal 10', '2 · 0,05 = 0,1 und 10 · 0,05 = 0,5.'),
 'abstand-tab': tb('Weiter weg', 'In 1 m Abstand zählt das Gerät 400 Treffer. Doppelt so weit heißt: nur ein Viertel.', [['Abstand', 'Treffer'], ['1 m', '400'], ['2 m', '?100'], ['4 m', '?25']], 'durch 4', '400 : 4 = 100 und 100 : 4 = 25.'),
 'st-zelle-mc': mc('Nach dem Röntgen', 'Ben war beim Röntgen. Strahlt er jetzt?', ['Nein, nach dem Ausschalten ist die Strahlung weg.', 'Ja, einen Tag lang.', 'Ja, aber nur im Dunkeln.'], ['Es ist wie bei einer Lampe: aus ist aus.', 'Ben leuchtet nicht.'], 'Was passiert, wenn man eine Lampe ausschaltet?', 'Das Röntgengerät ist wie eine Lampe. Ist es aus, kommt nichts mehr.'),
 'pk-lebens-mc': mc('Der Keller', 'Im Keller hat man viel Radon gemessen. Was hilft?', ['oft lüften', 'das Licht ausschalten', 'das Handy weglegen'], ['Radon ist ein Gas, Licht ist ihm egal.', 'Mit dem Handy hat Radon nichts zu tun.'], 'Radon ist ein Gas.', 'Beim Lüften zieht das Gas hinaus.'),
 'pk-tab': tb('Kürzer bleiben', 'In 1 Stunde bekommt man an einem Ort 8 Teile Strahlung.', [['Zeit', 'Teile'], ['60 min', '8'], ['30 min', '?4'], ['15 min', '?2']], 'Halbe Zeit, halbe Dosis.', 'Die Hälfte von 8 ist 4, die Hälfte von 4 ist 2.'),
}, """**Darauf achten:** Krebs kann in der Familie ein Thema sein. Das Beispiel „Strahlen gegen Krebs“ ruhig und sachlich halten, niemand muss etwas erzählen.""")

LL(4, 'forschung', 'fo', {
 1: """**Was davon gibt es wirklich in Österreich?** Steht bei jedem auf, das ihr glaubt.

| | |
| A | einen Computer, der mit einzelnen Atomen rechnet |
| B | eine Uhr, die mit Atomkernen tickt |
| C | eine Anlage, die Krebs mit schnellen Teilchen bestrahlt |
| D | einen Motor, der ohne Energie ewig läuft |

""" + W('forschen', 'etwas herausfinden, das noch niemand weiß', 'der Beschleuniger', 'eine Maschine, die Teilchen sehr schnell macht', 'der Tumor', 'kranke Zellen, die wachsen', 'die Quelle', 'Woher hast du das?'),
 2: """**Physik erforscht das Größte und das Kleinste.** Rate vor jedem Schritt: Was kommt jetzt?

[[Animation pugroesse]]

[[Klick]]

Was möchtest du wissen? Schreib eine Frage auf: „Ich möchte wissen, warum …“""",
 3: """**Winzige Teilchen stoßen zusammen, fast so schnell wie Licht.** Was kommt heraus?

[[Animation puring]]

[[Klick]]

> Ein **Teilchenbeschleuniger** macht Teilchen sehr schnell.
> Beim Zusammenstoß wird aus **Energie** neue **Materie**.

[[Klick]]

Der große Ring am CERN wird gerade umgebaut. Um **2030** soll er wieder laufen. Wie alt bist du dann?""",
 4: """**In Wiener Neustadt hilft ein Beschleuniger kranken Menschen.** Wo geben die Strahlen ihre Energie ab?

[[Animation puprot]]

[[Klick]]

| | Röntgen | schnelle Teilchen |
| vor dem Tumor | [[+]] viel | [[+]] wenig |
| im Tumor | [[+]] mittel | [[+]] am meisten |
| hinter dem Tumor | [[+]] noch etwas | [[+]] fast nichts |

[[Klick]]

Ergänzt: „Die schnellen Teilchen sind besser für das gesunde Gewebe, weil …“""",
 6: """**Drei Nachrichten aus Österreich.** Jede Gruppe erklärt eine in zwei Sätzen.

| Wo? | Was? |
| Wien | Eine Uhr tickt mit Atomkernen. Sie geht in 30 Millionen Jahren eine Sekunde falsch. |
| Innsbruck | Ein Computer rechnet mit einzelnen Atomen. |
| Wiener Neustadt | 3700 Menschen wurden schon mit schnellen Teilchen bestrahlt. |

[[Klick]]

Sag: „In … gibt es … Das ist gut für …“""",
 7: """**Stimmt das, was im Internet steht?** Stell immer drei Fragen:

| | |
| 1 | Wer sagt es? |
| 2 | Hat es jemand nachgeprüft? |
| 3 | Will mir jemand etwas verkaufen? |

[[Animation pumeldung]]""",
 8: """**Sucht eine Nachricht aus der Physik.** Macht ein Plakat.

| Frage | Unsere Antwort |
| Was ist neu? | |
| Wer hat es herausgefunden? | |
| Wozu ist es gut? | |

[[Klick]]

**Zum Vorstellen:** „Unsere Nachricht kommt aus … Neu ist, dass …“""",
 10: """> | | Merke |
> | Forschung | fragt, misst, und andere prüfen nach |
> | CERN | neue Teilchen aus Energie |
> | schnelle Teilchen | treffen den Tumor, schonen den Rest |
> | Quanten­computer | rechnet mit Atomen |
> | gute Quelle | Name, Messung, zweite Gruppe |

**Rückblick:** A, B und C gibt es. D kann es nicht geben, denn Energie entsteht nicht aus nichts.""",
}, {
 'gross-tab': tb('Immer zehnmal kleiner', 'Jeder Schritt ist zehnmal kleiner.', [['', 'Größe in mm'], ['Apfel', '100'], ['Erbse', '?10'], ['Sandkorn', '?1'], ['Haar', '?0,1']], 'durch 10', '100 : 10 = 10, 10 : 10 = 1, 1 : 10 = 0,1.'),
 'st-motor-mc': mc('Der Wundermotor', 'Im Internet verkauft jemand einen Motor, der ohne Energie ewig läuft. Was denkst du?', ['Das kann nicht stimmen, Energie kommt nicht aus nichts.', 'Super, den kaufe ich.', 'Das stimmt, wenn es viele Leute gesehen haben.'], ['Frag zuerst: Will mir jemand etwas verkaufen?', 'Viele Klicks machen es nicht wahr.'], 'Was weißt du über Energie?', 'Jeder Motor braucht Energie, sonst bremst ihn die Reibung.'),
 'pk-meldung-mc': mc('Gute Quelle', 'Welcher Nachricht kannst du am ehesten trauen?', ['„Universität Wien: Zwei Gruppen haben es gemessen.“', '„Mein Cousin hat gehört, dass …“', '„Nur heute! Wundermittel um 99 €!“'], ['Wer hat es nachgeprüft?', 'Hier will jemand etwas verkaufen.'], 'Name, Messung, zweite Gruppe.', 'Hier weiß man, wer es sagt und dass es nachgeprüft wurde.'),
 'pk-tab': tb('Runden am CERN', 'Eine Runde im großen Ring sind rund 27 km.', [['Runden', 'Weg'], ['1', '27 km'], ['2', '?54 km'], ['10', '?270 km'], ['100', '?2700 km']], 'mal 2, mal 10, mal 100', '2 · 27 = 54 und 10 · 27 = 270.'),
}, """**Darauf achten:** Beim Plakat genügen drei Antworten. Gute Seiten zum Suchen: science.ORF.at und die Seiten der Universitäten.""")
