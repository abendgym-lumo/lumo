"""Physik 4. Klasse: 4.6 Energiehaushalt der Erde und Treibhauseffekt, 4.7 Klimawandel, 4.8 Klimaschutz (01.01.2027). Aufgaben pu4-tr-*, pu4-kw-*, pu4-ks-* (physik_u4_klima.js)."""
from physik_pfade_ulib import BauU
B = BauU(4)
T, A, L, PF, PK = B.T, B.A, B.L, B.PF, B.PK

# ===================================================================================================================== 4.6
T('Was glaubst du?', """**Mond und Erde sind gleich weit von der Sonne weg. Am Mond hat es im Mittel deutlich unter 0 °C, auf der Erde rund 15 °C. Warum?**

| | Meine Vermutung |
| A | Die Erde ist größer und heizt von innen. |
| B | Die Lufthülle der Erde hält Wärmestrahlung zurück. |
| C | Am Mond scheint die Sonne schwächer. |
| D | Auf der Erde gibt es mehr Heizungen. |

Begründe deine Wahl in einem Satz.""")

T('Forschen: Hell und dunkel', """**Ihr braucht eine Lampe, zwei Thermometer, schwarzes und weißes Papier.** Steckt je ein Thermometer in eine gefaltete Papiertasche und leuchtet aus 20 cm Abstand darauf.

| Zeit in min | 0 | 2 | 4 | 6 | 8 |
| schwarz | | | | | |
| weiß | | | | | |

[[Klick]]

Was muss bei beiden gleich sein, damit der Versuch fair ist? [[+]] Abstand zur Lampe, Größe der Taschen, Starttemperatur.""")

T('Was macht der Boden mit dem Licht?', """**Von zehn Portionen Sonnenlicht: Wie viele kommen zurück, wie viele bleiben?** Schätz, bevor du umschaltest.

[[Animation pualbedo]]

[[Klick]]

> Helle Flächen werfen Licht **zurück**, dunkle verschlucken es und werden **warm**.

[[Klick]]

In der Arktis schmilzt helles Eis, darunter ist dunkles Meer. Was folgt daraus? [[+]] Das Meer verschluckt mehr Licht, wird wärmer, und noch mehr Eis schmilzt. So etwas heißt Rückkopplung.""")

A('Übung 1', ['pu4-tr-hell-ein', 'pu4-tr-eis-mc', 'pu4-tr-auto-mc'])

T('Der Treibhauseffekt', """**Die Erde bekommt Licht von der Sonne und gibt Wärmestrahlung ab.** Nimm zuerst alle Treibhausgase weg. Gib dann immer mehr dazu.

[[Animation putreib]]

[[Klick]]

| | |
| 1 | [[+]] Sonnenlicht kommt durch die Luft und wärmt den Boden. |
| 2 | [[+]] Der Boden strahlt Infrarot ab. |
| 3 | [[+]] Treibhausgase fangen einen Teil ab und schicken ihn zurück. |
| 4 | [[+]] Die Erde wird wärmer, bis wieder gleich viel hinausgeht wie hereinkommt. |

[[Klick]]

> Treibhausgase sind zum Beispiel **Wasserdampf**, **CO₂** und **Methan**.
> Ohne sie hätte die Erde **−18 °C**. Mit mehr davon wird es **wärmer**.""")

T('Spielt es nach', """**Die Klasse wird zur Lufthülle.** Zehn Kinder sind Wärmestrahlung, drei sind CO₂, der Rest schaut zu.

| | Regeln |
| 1 | Die Strahlung geht vom Boden (Tafel) Richtung Weltall (Rückwand). |
| 2 | Wer von einem CO₂-Kind berührt wird, dreht sich einmal und geht in die neue Richtung weiter. |
| 3 | Zählt: Wie viele sind nach 20 Sekunden im Weltall? |
| 4 | Wiederholt es mit sechs CO₂-Kindern. |

[[Klick]]

Was ist am Spiel richtig, was ist falsch? [[+]] Richtig: Die Strahlung wird in alle Richtungen weitergeschickt, auch zurück. Falsch: In Wirklichkeit sind es unzählige Teilchen, und sie greifen nicht, sondern nehmen Energie auf.""")

A('Übung 2', ['pu4-tr-luecke', 'pu4-tr-reihe-mc', 'pu4-tr-tab'])

T('Das Wichtigste auf einen Blick', """> | | Merke |
> | herein | sichtbares Licht der Sonne |
> | hinaus | Infrarot der warmen Erde |
> | Treib­hausgase | fangen Infrarot ab |
> | ohne sie | −18 °C |
> | mehr davon | Es wird wärmer. |

**Rückblick:** B war richtig. Warum ist „Treibhaus“ kein ganz guter Vergleich? [[+]] Ein Glashaus bleibt vor allem warm, weil die warme Luft nicht hinausströmen kann. In der Lufthülle geht es um Strahlung.""")

A('Selbsttest', ['pu4-tr-st-mc', 'pu4-tr-st-gut-mc', 'pu4-tr-st-nacht-mc'])

L("""**Zeit:** 3 Stunden. Kernweg: Schritte 1, 3, 5 und 8.

| Ablauf | Minuten |
| Abstimmen | 5 |
| Hell und dunkel | 30 |
| Was macht der Boden? | 15 |
| Treibhauseffekt | 20 |
| Nachspielen | 15 |
| Üben | 45 |

**Material je Gruppe:** Lampe (Halogen oder Rotlicht, LED heizt zu wenig), zwei Thermometer, schwarzes und weißes Papier.

**Das glauben viele:** „Der Treibhauseffekt kommt vom Ozonloch.“ „Die Gase sind wie ein Spiegel oder ein Deckel.“ „Der Treibhauseffekt ist nur schlecht.“ Das Ozonloch ist ein anderes Problem (UV-Strahlung).

**Hintergrund:** Die Zahlen „10 hinein“ sind Portionen, nicht Watt. −18 °C ergibt sich, wenn die Erde gleich viel Sonnenlicht zurückwirft wie heute und keine Treibhausgase hätte. Bei verdoppeltem CO₂ nennt der Weltklimarat eine Erwärmung von 2,5 bis 4 °C (wahrscheinlichster Wert 3 °C). Das meiste trägt Wasserdampf bei, seine Menge richtet sich aber nach der Temperatur: Wird es durch CO₂ wärmer, kommt mehr Wasserdampf dazu.

**Modellkritik** ist im Lehrplan verlangt: Nach dem Rollenspiel unbedingt fragen, was daran nicht stimmt.

**Fächer verbinden:** Geografie (Arktis), Biologie (Kohlenstoffkreislauf).""")
PF('treibhaus', 'Energiehaushalt der Erde, Treibhauseffekt',
   'Warum die Erde warm ist und der Mond nicht: hinein, hinaus und was Treibhausgase dazwischen tun. Etwa 130 Minuten.',
   'Wetter und Klima')
PK('treibhaus', 'Energiehaushalt der Erde, Treibhauseffekt', ['pu4-tr-pk-zuord', 'pu4-tr-pk-luecke', 'pu4-tr-pk-tab', 'pu4-tr-pk-venus-mc', 'pu4-tr-pk-wolken-mc', 'pu4-tr-pk-ozon-mc'], 'Wetter und Klima')

# ===================================================================================================================== 4.7
T('Was glaubst du?', """**Wie viele Hitzetage (30 °C oder mehr) hatte Linz früher im Durchschnitt, und wie viele waren es 2024?**

| | früher (1961 bis 1990) | 2024 |
| A | 15 | 18 |
| B | 5 | 12 |
| C | 5 | 38 |
| D | 20 | 20 |

[[Klick]]

Schau erst jetzt nach:

[[Animation puhitze]]""")

T('Was sagen die Messungen?', """**Seit 1958 misst man auf Hawaii das CO₂ in der Luft.** Schieb den Regler Jahr für Jahr weiter.

[[Animation pudaten]]

[[Klick]]

| Lies ab | |
| CO₂ im Jahr 1960 | [[+]] 317 ppm |
| CO₂ im Jahr 2024 | [[+]] 424 ppm |
| wärmer seit den 1880er-Jahren | [[+]] 1,3 °C |

[[Klick]]

> **ppm** heißt „Teilchen je Million“. 424 ppm: Von einer Million Luftteilchen sind 424 CO₂.""")

T('Woher kommt das zusätzliche CO₂?', """**Vor 1850 waren es rund 280 ppm, über Jahrtausende fast gleich.** Was hat sich dann geändert?

[[Klick]]

| Quelle | Beispiele |
| Kohle, Öl, Gas verbrennen | [[+]] Heizen, Autos, Strom, Industrie |
| Wälder roden | [[+]] Bäume speichern dann kein CO₂ mehr. |
| Landwirtschaft | [[+]] Methan von Kühen und Reisfeldern |
| Zement brennen | [[+]] Beim Brennen von Kalk entsteht CO₂. |

[[Klick]]

> Das Klima hat sich seit 1850 vor allem durch den **Menschen** erwärmt.
> **Wetter** ist, was heute passiert. **Klima** ist der Durchschnitt über **30 Jahre**.""")

A('Übung 1', ['pu4-kw-graph-mc', 'pu4-kw-ein', 'pu4-kw-tab'])

T('Forschen: Steigt das Wasser?', """**Zwei gleiche Gläser, in beiden liegen Steine.** Gebt gleich viele Eiswürfel dazu und markiert sofort den Wasserstand.

| | Glas 1 | Glas 2 |
| Eis | schwimmt im Wasser | liegt auf den Steinen über dem Wasser |
| steht für | Nordpol | Gletscher, Grönland |
| Wasser­stand danach | | |

[[Klick]]

Was kommt heraus? [[+]] In Glas 1 bleibt der Stand gleich. In Glas 2 steigt er. Nur schmelzendes Eis **an Land** hebt den Meeresspiegel, dazu kommt die Ausdehnung des warmen Wassers.""")

T('Stimmt das?', """**Sechs Sätze, die man oft hört.** Steht auf, wenn ihr glaubt, dass der Satz stimmt.

[[Animation puklimafakt]]""")

T('Forschen: Zwei Schlagzeilen prüfen', """**Beide Schlagzeilen sind erfunden. Welche könnte in einer guten Zeitung stehen?**

| | |
| 1 | „Forscher: Kältester April seit Jahren, Erwärmung war ein Irrtum!“ |
| 2 | „GeoSphere Austria: Zehn der elf wärmsten Jahre liegen nach 2010“ |

[[Klick]]

| Prüf­frage | Nr. 1 | Nr. 2 |
| Wer sagt es? | [[+]] „Forscher“ | [[+]] ein Institut mit Namen |
| Wie lange? | [[+]] ein Monat | [[+]] viele Jahre |
| Kann ich es nachprüfen? | [[+]] nein | [[+]] ja, auf deren Seite |""")

A('Übung 2', ['pu4-kw-quelle-mc', 'pu4-kw-luecke', 'pu4-kw-folge-mc'])

T('Das Wichtigste auf einen Blick', """> | | Merke |
> | CO₂ | von 280 auf rund 424 ppm |
> | Erde | etwa 1,4 °C wärmer als um 1850 |
> | Öster­reich | etwa 3 °C wärmer |
> | Ursache | vor allem Kohle, Öl und Gas |
> | Folgen | mehr Hitze, Stark­regen, weniger Eis |

**Rückblick:** C war richtig. Warum erwärmt sich Österreich stärker als die ganze Erde? [[+]] Land wird schneller warm als das Meer, und in den Alpen geht heller Schnee verloren.""")

A('Selbsttest', ['pu4-kw-st-mc', 'pu4-kw-st-winter-mc', 'pu4-kw-st-linie-mc'])

L("""**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3, 5, 6 und 9.

| Ablauf | Minuten |
| Hitzetage schätzen | 10 |
| Messungen lesen | 20 |
| Woher kommt es? | 15 |
| Eis im Glas | 20 (dann 40 warten) |
| Stimmt das? | 20 |
| Schlagzeilen | 20 |
| Üben | 45 |

**Material je Gruppe:** zwei gleiche Gläser, Steine, Eiswürfel, wasserfester Stift.

**Quellen (nachgesehen am 1. Jänner 2027):** CO₂: NOAA, Mauna Loa (1960 bis 2020), Weltmittel 2024: 423,9 ppm (WMO). Temperatur je Jahrzehnt: NASA GISTEMP, hier als Unterschied zu den 1880er-Jahren. 2025 war es laut WMO 1,43 °C wärmer als 1850 bis 1900. Österreich: rund 3,1 °C seit 1900 (Zweiter Österreichischer Sachstandsbericht Klimawandel, 2025). Hitzetage Linz: 5 im Mittel 1961 bis 1990, 38 im Jahr 2024 (Klimarückblick Oberösterreich 2024).

**Das glauben viele:** siehe Schritt 7. Nicht beschämen: Wer so einen Satz sagt, hat ihn meist gehört. Immer die Prüffragen stellen lassen.

**Gefühle ernst nehmen:** Das Thema macht manchen Angst. Darum folgt gleich der Lernpfad [[Lernpfad: Klimaschutz: Was bringt wie viel?]].

**Schlagzeile 2** ist erfunden, damit sie nicht veraltet. Den echten Stand gemeinsam auf geosphere.at nachschauen.

**Fächer verbinden:** Geografie, Politische Bildung, Digitale Grundbildung (Quellen prüfen).""")
PF('klimawandel', 'Klimawandel: Daten und Ursachen',
   'Hitzetage in Linz, Messreihen selbst lesen, Eis im Glas und sechs Behauptungen prüfen. Etwa 150 Minuten.',
   'Wetter und Klima')
PK('klimawandel', 'Klimawandel: Daten und Ursachen', ['pu4-kw-pk-zuord', 'pu4-kw-pk-luecke', 'pu4-kw-pk-tab', 'pu4-kw-pk-graph-mc', 'pu4-kw-pk-eis-mc', 'pu4-kw-pk-profil-mc'], 'Wetter und Klima')

# ===================================================================================================================== 4.8
T('Was glaubst du?', """**Ein Mensch möchte sein CO₂ verringern. Was bringt am meisten?**

| | Meine Vermutung |
| A | nie mehr ein Plastiksackerl |
| B | das Ladegerät immer ausstecken |
| C | ein Flug nach Mallorca weniger |
| D | alle Lampen gegen LED tauschen |

Reiht alle vier: Was bringt am meisten, was am wenigsten?""")

T('Die Badewanne', """**Die Luft ist wie eine Badewanne: CO₂ rinnt hinein, nur ein Teil rinnt wieder ab.** Schaffst du es, bis 2100 unter 2 °C zu bleiben?

[[Animation puwanne]]

[[Klick]]

| Ausstoß der Welt | Der Pegel |
| bleibt gleich | [[+]] steigt immer weiter |
| halbiert sich | [[+]] steigt langsamer |
| sinkt auf null | [[+]] bleibt stehen |

[[Klick]]

> **Klimaneutral** heißt: nicht mehr CO₂ ausstoßen, als Wälder und Technik wieder aufnehmen.
> Die EU will das bis **2050** schaffen, Österreich schon bis **2040**.""")

T('Was bringt wie viel?', """**Fünf Paare. Was spart mehr?** Schätzt zuerst, dann abstimmen.

[[Animation puspar]]""")

A('Übung 1', ['pu4-ks-wanne-mc', 'pu4-ks-tab', 'pu4-ks-gross-ein'])

T('Wer kann was tun?', """**Klimaschutz passiert auf drei Ebenen.** Findet zu jeder Ebene ein eigenes Beispiel.

| Ebene | Beispiel | Wer ent­scheidet? |
| Familie | [[+]] Rad statt Auto, weniger Fleisch | [[+]] wir |
| Gemeinde, Land | [[+]] Radwege, mehr Busse, Schule mit Solar­dach | [[+]] Gemeinde­rat, Landtag |
| Welt | [[+]] Pariser Abkommen: deutlich unter 2 °C bleiben | [[+]] die Staaten |""")

T('Forschen: Mein Tag in CO₂', """**Schreib einen ganz normalen Tag auf.** Ein Auto verursacht rund 140 g je Kilometer und Person, die Bahn 3 g, ein Linienbus 40 g, das Rad 0 g.

| Weg | Kilometer | womit | CO₂ |
| zur Schule | 5 km | Auto | [[+]] 700 g |
| zur Schule | 5 km | Bus | [[+]] 200 g |
| mein Weg: | | | |
| mein Weg: | | | |

[[Klick]]

Rechnet für die ganze Klasse zusammen. Was könnte sich leicht ändern, was nicht, und warum?""")

T('Diskussion: Was ist fair?', """**Vier Meinungen. Wo stellst du dich hin?** Jede Ecke des Zimmers ist eine Meinung. Erklärt euch gegenseitig eure Gründe.

| Ecke | Meinung |
| 1 | „Jeder Mensch soll selbst entscheiden.“ |
| 2 | „Der Staat soll klare Regeln machen.“ |
| 3 | „Wer viel ausstößt, soll viel zahlen.“ |
| 4 | „Zuerst sollen die reichen Länder sparen.“ |

[[Klick]]

Wer wechselt nach der Diskussion die Ecke? Welcher Grund hat dich überzeugt?""")

A('Übung 2', ['pu4-ks-ebene-ein', 'pu4-ks-weg-tab', 'pu4-ks-werbung-mc'])

T('Das Wichtigste auf einen Blick', """> | | Merke |
> | große Brocken | Heizen, Auto, Flüge, Fleisch |
> | kleine Brocken | Sackerl, Lade­geräte |
> | klima­neutral | nicht mehr hinein, als wieder hinaus­geht |
> | drei Ebenen | ich, Gemeinde, Welt |

**Rückblick:** C war richtig, dann D, A und B. Schreib einen Vorschlag an eure Gemeinde: Was würde vielen gleichzeitig helfen?""")

A('Selbsttest', ['pu4-ks-st-mc', 'pu4-ks-st-halb-mc', 'pu4-ks-st-ebene-mc'])

L("""**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3, 5, 7 und 9.

| Ablauf | Minuten |
| Abstimmen und reihen | 10 |
| Badewanne | 20 |
| Was bringt wie viel? | 15 |
| Drei Ebenen | 15 |
| Mein Tag | 25 |
| Vier-Ecken-Diskussion | 25 |
| Üben | 45 |

**Material:** vier Zettel für die Ecken.

**Zahlen (gerundet, je Person und Jahr):** Verkehr: Umweltbundesamt, Emissionskennzahlen für das Jahr 2024 (Pkw 137 g, Bahn 3 g, Linienbus 40 g, Flugzeug bis 4000 km 248 g je Personenkilometer, mit Zusatzwirkung in großer Höhe). Flug Wien–Mallorca und zurück: 2600 km, also rund 650 kg. Fleisch halbieren: 410 kg (BOKU). Heizung: altes Einfamilienhaus mit vier Personen, Ölkessel gegen Wärmepumpe. Die kleinen Werte (Sackerl, Ladegerät, LED) sind eigene Schätzungen.

**Badewanne:** Die Erwärmung wächst mit der gesamten ausgestoßenen Menge (0,45 °C je 1000 Milliarden Tonnen CO₂, Weltklimarat). Andere Gase sind nicht berücksichtigt. Dass es bei null Ausstoß kaum mehr wärmer wird, ist Stand der Forschung und eine gute Nachricht.

**Ohne Zeigefinger:** Nicht nach dem Lebensstil der Familien fragen. Wer mit dem Auto gebracht wird, hat oft keinen Bus. Darum ist die zweite Ebene so wichtig.

**Berufe:** Energieberatung, Raumplanung, Photovoltaik- und Installationstechnik.

**Fächer verbinden:** Politische Bildung, Geografie, Deutsch (Brief an die Gemeinde).""")
PF('klimaschutz', 'Klimaschutz: Was bringt wie viel?',
   'Die CO₂-Badewanne steuern, große und kleine Brocken unterscheiden, den eigenen Tag auswerten und diskutieren. Etwa 155 Minuten.',
   'Wetter und Klima')
PK('klimaschutz', 'Klimaschutz: Was bringt wie viel?', ['pu4-ks-pk-zuord', 'pu4-ks-pk-luecke', 'pu4-ks-pk-tab', 'pu4-ks-pk-graph-mc', 'pu4-ks-pk-regional-mc', 'pu4-ks-pk-baum-mc'], 'Wetter und Klima')
