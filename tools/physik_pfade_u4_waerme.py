"""Physik 4. Klasse: 4.1 Temperatur und Teilchen, 4.2 Schmelzen und Verdampfen, 4.3 Wie Wärme übertragen wird (01.01.2027). Aufgaben pu4-tp-*, pu4-sm-*, pu4-wt-* (physik_u4_waerme.js)."""
from physik_pfade_ulib import BauU
B = BauU(4)
T, A, L, PF, PK = B.T, B.A, B.L, B.PF, B.PK

# ===================================================================================================================== 4.1
T('Was glaubst du?', """**Ein Metallstuhl und ein Holzstuhl stehen seit gestern im selben Zimmer. Der Metallstuhl fühlt sich kälter an. Was zeigt das Thermometer?**

| | Meine Vermutung |
| A | Der Metallstuhl ist wirklich kälter. |
| B | Beide haben dieselbe Temperatur. |
| C | Der Holzstuhl ist kälter. |
| D | Metall hat keine Temperatur. |

Greif zuerst selbst auf Metall und auf Holz. Stimmt dann ab.""")

T('Forschen: Drei Schüsseln', """**Wie gut ist deine Hand als Thermometer?** Füllt drei Schüsseln: kaltes, lauwarmes und gut warmes Wasser (höchstens 40 °C).

| | So geht es |
| 1 | Linke Hand ins kalte, rechte Hand ins warme Wasser, 1 Minute lang. |
| 2 | Dann beide Hände zugleich ins lauwarme Wasser. |
| 3 | Was meldet die linke Hand, was die rechte? |
| 4 | Messt alle drei Schüsseln mit dem Thermometer. |

[[Klick]]

| | Sie meldet |
| linke Hand | [[+]] warm! |
| rechte Hand | [[+]] kalt! |
| Thermometer | [[+]] überall im lauwarmen Wasser gleich viel |

[[Klick]]

> Die Haut ist kein Thermometer. Sie spürt, ob Energie **in die Hand hinein** oder **aus ihr heraus** geht.

[[Klick]]

Darum wirkt der Metallstuhl kalt: Metall leitet die Energie schnell aus der Hand weg.""")

T('Was ist Temperatur?', """**In jedem Stoff bewegen sich die Teilchen, immer.** Schieb den Regler ganz nach links. Gibt es eine tiefste Temperatur?

[[Animation puteilchen]]

[[Klick]]

> Die **Temperatur** sagt, wie heftig sich die Teilchen bewegen.
> Bei **−273 °C** stehen sie praktisch still. Kälter geht es nicht.

[[Klick]]

Gibt es auch eine höchste Temperatur? [[+]] Nein, schneller geht immer noch. Im Inneren der Sonne hat es 15 Millionen °C.""")

T('Temperatur oder Energie?', """**Alle Teilchen zusammen haben Energie. Sie heißt innere Energie.** Wo steckt mehr davon?

[[Animation puheiss]]

[[Klick]]

> | | hängt ab von |
> | Temperatur | wie schnell die Teilchen sind |
> | innere Energie | wie schnell sie sind **und wie viele** es sind |

[[Klick]]

**Wärme** ist Energie, die unterwegs ist. Sie geht von selbst immer vom Heißen zum Kalten.""")

A('Übung 1', ['pu4-tp-hand-mc', 'pu4-tp-luecke', 'pu4-tp-energie-mc'])

T('Warum Brücken Lücken haben', """**Wärmer heißt: Die Teilchen schwingen stärker und brauchen mehr Platz.** Was bedeutet das für eine 100 m lange Brücke?

[[Animation puausdehn]]

[[Klick]]

> Fast alle Stoffe **dehnen sich aus**, wenn sie wärmer werden.

[[Klick]]

| | Das nützt man aus |
| Flüssigkeits­thermometer | [[+]] Die Flüssigkeit steigt im Röhrchen. |
| fester Schraub­verschluss | [[+]] Heißes Wasser darüber, der Deckel wird weiter. |
| Eisen­bahn­schienen | [[+]] Man schweißt sie bei mittlerer Temperatur fest. |""")

T('Temperatur messen', """**Wähle das richtige Messgerät.**

| Gerät | So misst es | Gut für |
| mit Flüssig­keit | [[+]] Flüssig­keit dehnt sich aus. | [[+]] Zimmer, Wetter |
| digital | [[+]] Wider­stand ändert sich. | [[+]] Fieber, Küche |
| Infra­rot | [[+]] fängt Wärme­strahlung auf. | [[+]] heiße Pfanne, ohne Be­rühren |

[[Klick]]

**Messt zu dritt:** Wand, Fenster, Heizkörper, Handfläche, Boden. Schätzt immer zuerst.""")

A('Übung 2', ['pu4-tp-bruecke-tab', 'pu4-tp-geraet-zuord', 'pu4-tp-null-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Temperatur | Wie schnell sind die Teilchen? |
> | innere Energie | Energie aller Teilchen zusammen |
> | Wärme | geht vom Heißen zum Kalten |
> | tiefste Tempe­ratur | −273 °C |
> | Aus­dehnung | wärmer braucht mehr Platz |

**Rückblick:** B war richtig, beide Stühle haben Zimmertemperatur. Und was ist mit einer Mütze: Wärmt sie einen Schneemann? [[+]] Nein. Eine Mütze macht nichts warm, sie bremst nur die Wärme. Der Schneemann schmilzt damit sogar langsamer.""")

A('Selbsttest', ['pu4-tp-st-mc', 'pu4-tp-st-fliese-mc', 'pu4-tp-st-mische-mc'])

L("""**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 4, 6 und 9.

| Ablauf | Minuten |
| Abstimmen, Stühle angreifen | 10 |
| Drei Schüsseln | 25 |
| Teilchen | 15 |
| Spiel Temperatur oder Energie | 15 |
| Brücke, Messgeräte | 30 |
| Üben | 45 |

**Material je Gruppe:** drei Schüsseln, Thermometer, warmes und kaltes Wasser. Dazu ein Infrarot- und ein Fieberthermometer zum Herzeigen.

**Das glauben viele:** „Metall ist von Natur aus kalt.“ „Die Kälte kommt herein.“ „Wolle wärmt.“ „Mehr Wärme heißt höhere Temperatur.“ Die Begriffe Temperatur, innere Energie und Wärme sauber trennen, das verlangt der Lehrplan.

**Hintergrund:** Die Geschwindigkeiten in der Animation stehen im richtigen Verhältnis (Wurzel aus der absoluten Temperatur). Die Brücke: Stahl dehnt sich je Meter und °C um 0,012 mm aus, also 100 m bei 10 °C um 1,2 cm. Der tiefste Punkt liegt genau bei −273,15 °C.

**Sicherheit:** Warmes Wasser höchstens 40 °C. Infrarotthermometer haben oft einen Zielpunkt-Laser, nicht in Augen richten.

**Fächer verbinden:** Chemie (Teilchenmodell), Biologie (Temperatursinn).""")
PF('temperatur', 'Temperatur und Teilchen',
   'Drei Schüsseln täuschen die Hand, Teilchen rasen, eine Brücke wird länger. Was Temperatur wirklich ist. Etwa 140 Minuten.',
   'Wärmelehre')
PK('temperatur', 'Temperatur und Teilchen', ['pu4-tp-pk-ein', 'pu4-tp-pk-luecke', 'pu4-tp-pk-tab', 'pu4-tp-pk-glas-mc', 'pu4-tp-pk-schlafsack-mc', 'pu4-tp-pk-kueche-mc'], 'Wärmelehre')

# ===================================================================================================================== 4.2
T('Was glaubst du?', """**Nudelwasser kocht schon. Du drehst die Platte noch höher auf. Was passiert mit der Temperatur des Wassers?**

| | Meine Vermutung |
| A | Sie steigt auf 120 °C. |
| B | Sie bleibt bei 100 °C. |
| C | Sie sinkt, weil Dampf entweicht. |
| D | Sie steigt langsam immer weiter. |

Werden die Nudeln dadurch schneller fertig?""")

T('Fest, flüssig, gasförmig', """**Es sind immer dieselben Teilchen.** Schalte um und lies den Namen des Übergangs.

[[Animation puzustand]]

[[Klick]]

| Übergang | heißt |
| fest → flüssig | [[+]] schmelzen |
| flüssig → fest | [[+]] erstarren |
| flüssig → gasförmig | [[+]] verdampfen |
| gasförmig → flüssig | [[+]] kondensieren |""")

T('Forschen: Eis erwärmen', """**Ihr braucht ein Glas mit viel Eis und wenig Wasser, ein Thermometer und eine Uhr.** Stellt das Glas in warmes Wasser und rührt ständig um.

| Zeit in min | 0 | 2 | 4 | 6 | 8 | 10 |
| Temperatur in °C | | | | | | |

[[Klick]]

Zeichnet die Werte in ein Diagramm. Was fällt auf? [[+]] Solange Eis da ist, bleibt das Thermometer nahe bei 0 °C. Erst danach steigt es.""")

T('Die Temperatur macht Pause', """**1 kg Eis kommt auf die Herdplatte.** Zeichne zuerst mit dem Finger in die Luft, wie die Temperaturkurve verläuft.

[[Animation puschmelz]]

[[Klick]]

> Beim **Schmelzen** und beim **Sieden** bleibt die Temperatur stehen.
> Die Energie macht die Teilchen dann nicht schneller, sie **trennt** sie voneinander.

[[Klick]]

| Wasser | bei |
| schmilzt und gefriert | [[+]] 0 °C |
| siedet und kondensiert | [[+]] 100 °C |""")

A('Übung 1', ['pu4-sm-teilchen-zuord', 'pu4-sm-kurve-mc', 'pu4-sm-luecke'])

T('Was passiert hier?', """**Fünf Bilder aus dem Alltag.** Stimmt mit den Fingern ab: 1 schmelzen, 2 erstarren, 3 verdampfen, 4 kondensieren.

[[Animation puphasen]]""")

T('Schwitzen kühlt', """**Gib einen Tropfen Wasser auf den Handrücken und blas darüber.** Was spürst du?

[[Klick]]

> Beim **Verdunsten** nimmt das Wasser Energie mit. Deine Haut wird kühler.

[[Klick]]

| | Was steckt dahinter? |
| Schwitzen | [[+]] Der Schweiß verdunstet und kühlt dich. |
| nasser Badeanzug im Wind | [[+]] Viel Wasser verdunstet, dir wird kalt. |
| Brandblase durch Dampf | [[+]] Dampf kondensiert auf der Haut und gibt die ganze Energie ab. |
| Bäume in der Stadt | [[+]] Sie verdunsten Wasser und kühlen die Straße. |""")

A('Übung 2', ['pu4-sm-ein', 'pu4-sm-dampf-mc', 'pu4-sm-tab'])

T('Das Wichtigste auf einen Blick', """> | | Merke |
> | fest | Teilchen am festen Platz |
> | flüssig | gleiten aneinander vorbei |
> | gas­förmig | fliegen frei |
> | schmelzen, verdampfen | braucht Energie |
> | erstarren, konden­sieren | gibt Energie ab |
> | während­dessen | Die Temperatur bleibt gleich. |

**Rückblick:** B war richtig. Was spart also beim Nudelkochen Strom? [[+]] Zurückdrehen, sobald das Wasser kocht, und Deckel drauf.""")

A('Selbsttest', ['pu4-sm-st-mc', 'pu4-sm-st-eis-mc', 'pu4-sm-st-brille-mc'])

L("""**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 4, 6, 7 und 9.

| Ablauf | Minuten |
| Abstimmen | 5 |
| Zustände | 15 |
| Eis erwärmen, Diagramm | 40 |
| Temperatur macht Pause | 15 |
| Spiel und Verdunsten | 25 |
| Üben | 45 |

**Material je Gruppe:** Glas, zerkleinertes Eis, Schüssel mit warmem Wasser (40 °C), Thermometer, Uhr. Rühren ist wichtig, sonst misst man an einer Stelle mehr als 0 °C.

**Das glauben viele:** „Der weiße Nebel über dem Topf ist Dampf.“ Nebel sind schon wieder Tröpfchen, Dampf ist unsichtbar. „In den Blasen ist Luft.“ Beim Sieden ist es Wasserdampf. „Mehr Hitze, höhere Siedetemperatur.“

**Hintergrund:** In der Animation heizt die Platte mit 1000 W und ohne Verluste. Eis erwärmen (20 °C) 42 kJ, schmelzen 334 kJ, auf 100 °C erwärmen 419 kJ, verdampfen 2257 kJ. 100 °C gilt auf Meereshöhe, am Großglockner (3798 m) siedet Wasser schon bei etwa 88 °C.

**Sicherheit:** Kein Versuch mit siedendem Wasser in Schülerhand.

**Fächer verbinden:** Chemie (Aggregatzustände), Geografie (Stadtklima).""")
PF('schmelzen', 'Schmelzen und Verdampfen',
   'Die Platte heizt, aber die Temperatur bleibt stehen. Warum? Mit Eisversuch, Teilchen und Alltagsspiel. Etwa 145 Minuten.',
   'Wärmelehre')
PK('schmelzen', 'Schmelzen und Verdampfen', ['pu4-sm-pk-zuord', 'pu4-sm-pk-luecke', 'pu4-sm-pk-graph-mc', 'pu4-sm-pk-tab', 'pu4-sm-pk-berg-mc', 'pu4-sm-pk-frost-mc'], 'Wärmelehre')

# ===================================================================================================================== 4.3
T('Was glaubst du?', """**Du willst ein Eis am Stiel im heißen Auto möglichst lange kalt halten. Worin wickelst du es ein?**

| | Meine Vermutung |
| A | in Alufolie, die ist kühl |
| B | in einen dicken Wollpullover |
| C | in nichts, sonst wird es warm |
| D | in ein nasses Papier |

Wollpullover wärmen doch. Oder?""")

T('Drei Wege der Wärme', """**Wärme kommt auf drei Arten von einem Ort zum anderen.** Was bewegt sich jeweils?

[[Animation puwaerme]]

[[Klick]]

> | Weg | Was passiert? |
> | Leitung | Teilchen stoßen ihre Nachbarn an. |
> | Strömung | Warme Teilchen wandern mit. |
> | Strahlung | Energie reist ohne Teilchen. |""")

T('Forschen: Drei Löffel', """**Stellt einen Metall-, einen Plastik- und einen Holzlöffel in heißes Wasser (60 °C).** Klebt oben mit Butter je eine Erbse an.

[[Klick]]

Ihr wollt wissen, welcher Stoff besser leitet. Was muss bei allen drei Löffeln **gleich** sein? [[+]] Länge, Dicke, Menge der Butter, Tiefe im Wasser. Nur der Stoff darf verschieden sein, sonst ist der Versuch nicht fair.

[[Klick]]

Vergleicht mit dem Versuch im Labor:

[[Animation puwleiter]]

[[Klick]]

| leitet gut | leitet schlecht (dämmt) |
| [[+]] Kupfer, Aluminium, Eisen | [[+]] Holz, Plastik, Styropor, Wolle, Luft |""")

A('Übung 1', ['pu4-wt-weg-ein', 'pu4-wt-luecke', 'pu4-wt-fair-mc'])

T('Die Thermoskanne', """**Sie muss alle drei Wege versperren.** Überlege mit deinem Nachbarn: Was hilft gegen welchen Weg?

| Bauteil | bremst |
| leerer Raum (Vakuum) zwischen zwei Wänden | [[+]] Leitung und Strömung: keine Teilchen |
| spiegelnde Wand | [[+]] Strahlung: Sie wird zurückgeworfen. |
| Deckel | [[+]] Strömung und Verdunsten |

[[Klick]]

Hält eine Thermoskanne auch Eistee kalt? [[+]] Ja. Sie bremst die Wärme in beide Richtungen.""")

T('Das Haus dämmen', """**Ein altes Haus verliert im Winter viel Wärme.** Ihr habt nur Geld für zwei Maßnahmen. Welche wählt ihr?

[[Animation puhausw]]

[[Klick]]

> **Dämmen** heißt: Wärme bremsen. Die meisten Dämmstoffe halten **Luft** fest, denn ruhende Luft leitet sehr schlecht.

[[Klick]]

**Stoßlüften:** Warum 5 Minuten ganz auf und nicht den halben Tag gekippt? [[+]] Die Luft ist schnell getauscht, aber die Wände bleiben warm.""")

A('Übung 2', ['pu4-wt-haus-tab', 'pu4-wt-pullover-mc', 'pu4-wt-heiz-mc'])

T('Das Wichtigste auf einen Blick', """> | Weg | Beispiel | Bremse |
> | Leitung | Löffel in der Suppe | Holz, Luft |
> | Strö­mung | Luft über dem Heiz­körper | Deckel, Fenster zu |
> | Strah­lung | Sonne, Lager­feuer | spie­gelnde Fläche |

**Rückblick:** B war richtig. Der Pullover wärmt nicht, er **bremst** die Wärme, hier auf dem Weg zum Eis. Erklär das jemandem zu Hause.""")

A('Selbsttest', ['pu4-wt-st-mc', 'pu4-wt-st-sonne-mc', 'pu4-wt-st-gitter-mc'])

L("""**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3, 5, 6 und 8.

| Ablauf | Minuten |
| Abstimmen | 5 |
| Drei Wege | 20 |
| Drei Löffel | 35 |
| Thermoskanne | 15 |
| Haus dämmen | 20 |
| Üben | 45 |

**Material je Gruppe:** hohes Glas, heißes Wasser (höchstens 60 °C, die Lehrkraft gießt ein), drei Löffel aus verschiedenen Stoffen, Butter, drei Erbsen, Uhr. Der Versuch zum Rückblick geht auch wirklich: zwei Eiswürfel, einer in Alufolie, einer in Wolle.

**Variablen kontrollieren** ist eine Grundfertigkeit im Lehrplan: nur eine Größe ändern, alles andere gleich lassen. In Schritt 3 die Klasse selbst darauf kommen lassen.

**Hintergrund:** Die Stäbe der Animation sind 15 cm hoch und dick, die Abkühlung an der Luft ist nicht berücksichtigt. Zahlen: Kupfer leitet etwa 9-mal so gut wie Stahl und etwa 700-mal so gut wie Wasser. Das Beispielhaus ist mit gerundeten Werten erfunden, die Größenordnung passt für unsanierte Einfamilienhäuser. Lüften ist weggelassen.

**Klima (fächerübergreifend):** Heizen ist ein großer Teil des Energieverbrauchs im Haushalt, siehe [[Lernpfad: Klimaschutz: Was bringt wie viel?]].

**Berufe:** Energieberatung, Installations- und Gebäudetechnik, Bauphysik.""")
PF('waerme', 'Wie Wärme übertragen wird',
   'Warum ein Wollpullover Eis kalt hält: Leitung, Strömung, Strahlung und ein Haus, das ihr selbst dämmt. Etwa 140 Minuten.',
   'Wärmelehre')
PK('waerme', 'Wie Wärme übertragen wird', ['pu4-wt-pk-zuord', 'pu4-wt-pk-luecke', 'pu4-wt-pk-tab', 'pu4-wt-pk-rettung-mc', 'pu4-wt-pk-fell-mc', 'pu4-wt-pk-topf-mc'], 'Wärmelehre')
