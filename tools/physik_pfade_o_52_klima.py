"""5. Klasse Realgymnasium (neuer Lehrplan) und 7. Klasse: Klimaphysik. Lernpfade treibhaus, klima, klimahandeln.
Zahlen: WMO State of the Global Climate 2025 (1,43 °C über 1850–1900, 2024: 1,55 °C), NOAA (CO₂), IPCC AR6 (Klimasensitivität 2,5 bis 4 °C, Energiebilanz), Umweltbundesamt."""
from physik_pfade_olib import BauO
B = BauO('5', 'Klimaphysik', 1)
T, A, PF, PK, mc, tab, zu, lue, ein, re = B.T, B.A, B.PF, B.PK, B.mc, B.tab, B.zu, B.lue, B.ein, B.re
BAU = [B]

# ===================================================================================================================== treibhaus
B.neu('treibhaus')
T('Warum ist es nicht −18 °C?', """**Man kann berechnen, wie warm die Erde sein müsste. Ohne Luft käme −18 °C heraus. Gemessen werden im Mittel rund +15 °C. Woher kommen die 33 Grad?** Was glaubst du?

| | Meine Vermutung |
| A | vom heißen Erdkern |
| B | von Gasen in der Luft, die Wärmestrahlung zurückhalten |
| C | vom Ozonloch, durch das mehr Sonne kommt |
| D | von den Heizungen der Menschen |

Begründe in einem Satz.""")
T('Alles strahlt', """**Warum sieht eine Wärmebildkamera dich im Dunkeln?**

[[Klick]]

Jeder Körper sendet Strahlung aus, auch du. Ein heißer Körper strahlt **mehr** und **kurzwelliger** als ein kalter. Bei doppelter Temperatur (in Kelvin) ist es sogar 16-mal so viel Strahlung.

[[Klick]]

| | Temperatur | strahlt vor allem |
| Sonne | rund 5500 °C | [[+]] Licht und kurzwelliges Infrarot |
| Erde | rund 15 °C | [[+]] langwelliges Infrarot (Wärmestrahlung) |

[[Klick]]

> Die Strahlung der Sonne ist **kurzwellig**, am stärksten ist sie im sichtbaren Licht. Die Strahlung der Erde ist **langwelliges Infrarot**. Dieser Unterschied ist der Schlüssel zum Treibhauseffekt.""")
T('Gleich viel herein wie hinaus', """**Die Sonne heizt die Erde seit Milliarden Jahren. Warum wird es nicht immer heißer?** Nimm zuerst alle Treibhausgase weg.

[[Animation pobilanz]]

[[Klick]]

| Einstellung | Temperatur |
| ohne Treibhausgase | [[+]] −18 °C |
| wie heute | [[+]] rund 15 °C |
| mehr Treibhausgase | [[+]] höher |
| mehr helles Eis (mehr Licht zurück) | [[+]] niedriger |

[[Klick]]

Das ist wie bei einem Topf auf der Herdplatte: Je wärmer er wird, desto mehr gibt er ab. Irgendwann gibt er genauso viel ab, wie er bekommt.

> **Strahlungsgleichgewicht:** Ist die Zustrahlung größer als die Abstrahlung, wird die Erde wärmer. Sie strahlt dann mehr ab, bis beides wieder gleich groß ist.""")
A('Übung 1', [
 tab('bilanz', 'Was kommt an?', 'Von der Sonne kommen im Mittel 340 W auf jeden Quadratmeter der Erde. 30 % davon werfen Wolken, Eis und helle Flächen zurück.', [['', 'W je m²'], ['zurückgeworfen', '?102'], ['bleibt', '?238'], ['im Gleichgewicht ins Weltall abgestrahlt', '?238']], '30 % von 340. Im Gleichgewicht geht gleich viel hinaus, wie bleibt.', '0,3 · 340 = 102 W, es bleiben 238 W. Genau so viel muss als Infrarot hinaus.'),
 mc('mehr', 'Aus dem Gleichgewicht', 'Die Erde nimmt derzeit etwas mehr Energie auf, als sie abgibt. Was ist die Folge?', ['Sie erwärmt sich, vor allem die Meere, bis wieder ein Gleichgewicht erreicht ist.', 'Nichts, die Energie verschwindet.', 'Sie kühlt ab.', 'Die Sonne wird schwächer.'], ['Energie bleibt erhalten.', 'Es kommt mehr herein, als hinausgeht.', 'Die Sonne weiß davon nichts.'], 'Denk an den Topf auf der Herdplatte.', 'Der Überschuss wird gespeichert, zu rund 90 % im Meer. Darum steigt die Temperatur noch weiter.'),
])
T('Was machen die Treibhausgase?', """**Die Luft besteht zu 99 % aus Stickstoff und Sauerstoff. Warum kommt es dann auf das eine Prozent an?**

[[Klick]]

[[Bild po-co2schwing]]

| Gas | schwingt mit, wenn Infrarot kommt? |
| Stickstoff, Sauerstoff (je zwei gleiche Atome) | [[+]] nein, durchsichtig für Infrarot |
| Wasserdampf, CO₂, Methan | [[+]] ja, sie nehmen Infrarot auf |

[[Klick]]

Ein Treibhausgas-Teilchen nimmt Infrarot auf und gibt die Energie wieder ab, **in alle Richtungen**, auch zurück zum Boden.

[[Klick]]

> **Treibhauseffekt:** Sonnenlicht kommt fast ungehindert durch die Luft. Die Wärmestrahlung der Erde wird von Treibhausgasen teilweise aufgenommen und zum Teil zurückgestrahlt. Dadurch ist es am Boden wärmer.""")
T('Natürlich und verstärkt', """**Ist der Treibhauseffekt etwas Schlechtes?**

[[Klick]]

| | natürlich | vom Menschen verstärkt |
| Ursache | [[+]] Wasserdampf, CO₂ von Natur aus | [[+]] zusätzliches CO₂, Methan, Lachgas |
| Wirkung | [[+]] +33 °C, macht Leben möglich | [[+]] bisher rund +1,4 °C dazu |

[[Klick]]

[[Bild po-co2kurve]]

| Jahr | CO₂ in der Luft |
| vor 1850 | 280 ppm |
| 1960 | [[+]] 317 ppm |
| 2024 | [[+]] 424 ppm |

ppm heißt: Teilchen je Million Luftteilchen.

~ Verhältnis = [[424 | 280]] [[+]] ≈ 1,5

Es ist also rund die Hälfte mehr als früher.

Quellen: NOAA, WMO. Die Temperatur 2025 lag 1,43 °C über dem Mittel von 1850 bis 1900.""")
T('Woher weiß man, dass es der Mensch ist?', """**Könnte nicht die Sonne schuld sein?** So prüfen Forschende das:

| Wenn die Sonne stärker würde … | Gemessen wird … |
| müsste auch die hohe Atmosphäre wärmer werden | [[+]] Oben wird es kälter, unten wärmer. |
| müsste die Sonnenstrahlung zunehmen | [[+]] Sie ist seit 1980 etwa gleich geblieben. |
| wäre das zusätzliche CO₂ beliebig zusammengesetzt | [[+]] Es trägt den „Fingerabdruck“ von Kohle, Öl und Gas (wenig C-13, kein C-14). |

[[Klick]]

> **So arbeitet Naturwissenschaft:** Aus jeder Erklärung folgen Vorhersagen. Man misst nach und verwirft, was nicht passt.""")
A('Übung 2', [
 lue('effekt', 'Schritt für Schritt', '{{Sichtbares Licht|Röntgenstrahlung|Das Infrarot der Erde}} geht fast ungehindert durch klare Luft. Der Boden nimmt es auf und gibt {{Infrarot|ultraviolettes Licht|Radioaktivität}} ab. Treibhausgase {{nehmen einen Teil davon auf|lassen alles durch|erzeugen neue Energie}} und strahlen {{in alle Richtungen|nur ins Weltall|nur nach Osten}} weiter.', 'Herein kommt Licht, hinaus geht Wärmestrahlung.', 'Sichtbares Licht herein, Infrarot hinaus, Treibhausgase nehmen einen Teil auf und strahlen in alle Richtungen.'),
 mc('ozon', 'Zwei verschiedene Probleme', '„Der Klimawandel kommt vom Ozonloch.“ Was antwortest du?', ['Das sind zwei verschiedene Dinge: Ozon schützt vor UV-Strahlung, der Klimawandel kommt vor allem von CO₂ und Methan.', 'Stimmt, durch das Loch kommt Hitze herein.', 'Stimmt, das CO₂ hat das Loch gemacht.', 'Ozon gibt es gar nicht.'], ['Durch weniger Ozon kommt mehr UV, das erwärmt die Erde kaum.', 'Das Ozonloch haben FCKW verursacht.', 'In rund 20 km Höhe gibt es eine Ozonschicht.'], 'Welche Strahlung hält Ozon ab?', 'Ozonloch: mehr UV-Strahlung, verursacht durch FCKW. Klimawandel: mehr Treibhausgase, weniger Infrarot entkommt.'),
 mc('nacht', 'Klare Nacht', 'Warum kühlt es in klaren Nächten stärker ab als in bewölkten?', ['Wolken nehmen Infrarot auf und strahlen einen Teil zum Boden zurück.', 'Bei klarem Himmel ist der Mond kalt.', 'Wolken erzeugen Wärme durch Reibung.', 'In klaren Nächten weht immer Wind.'], ['Der Mond hat damit nichts zu tun.', 'Nein, sie halten Strahlung zurück.', 'Oft ist es gerade windstill.'], 'Wolken wirken ähnlich wie Treibhausgase.', 'Ohne Wolken entkommt mehr Wärmestrahlung ins Weltall.'),
])
T('Modellkritik', """**Der Name „Treibhaus“ kommt vom Glashaus. Passt der Vergleich?**

| | Glashaus | Atmosphäre |
| Licht kommt herein | ja | [[+]] ja |
| bleibt warm, weil … | warme Luft nicht hinauskann | [[+]] Infrarot zurückgehalten wird |
| es gibt einen Deckel | ja | [[+]] nein |

[[Klick]]

**Deine Meinung:** Soll man den Namen trotzdem verwenden? Nenn einen Vorteil und einen Nachteil des Bildes.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | herein | Sonnenlicht, kurzwellig |
> | hinaus | Infrarot der Erde, langwellig |
> | Gleichgewicht | herein = hinaus, dann bleibt die Temperatur gleich |
> | Treibhausgase | Wasserdampf, CO₂, Methan; nehmen Infrarot auf |
> | natürlich | rund +33 °C |
> | verstärkt | CO₂ um die Hälfte mehr, bisher rund +1,4 °C |

**Rückblick:** B ist richtig. Warum nicht A? [[+]] Aus dem Erdinneren kommen nur rund 0,1 W je m², von der Sonne bleiben 238 W je m².""")
A('Selbsttest', [
 mc('st', 'Der Schlüssel', 'Warum halten Treibhausgase das Sonnenlicht nicht genauso auf wie die Strahlung der Erde?', ['Sonnenlicht ist kurzwellig, dafür sind sie fast durchsichtig. Die Erde strahlt langwelliges Infrarot.', 'Das Sonnenlicht ist schneller.', 'Sie lassen nur Strahlung von oben nach unten durch.', 'Sonnenlicht enthält keine Energie.'], ['Licht und Infrarot sind gleich schnell.', 'Die Richtung spielt keine Rolle, nur die Wellenlänge.', 'Doch, es ist die Energiequelle der Erde.'], 'Was ist der Unterschied zwischen den beiden Strahlungen?', 'Es kommt auf die Wellenlänge an: Sichtbares Licht geht durch, langwelliges Infrarot wird teilweise aufgenommen.'),
 zu('st', 'Planeten', 'Ordne zu.', [['Venus, 96 % CO₂, sehr dicke Luft', 'rund 460 °C'], ['Erde', 'rund 15 °C'], ['Mars, sehr dünne Luft', 'rund −60 °C'], ['Erde ohne Treibhausgase', 'rund −18 °C']], 'Viel Treibhausgas: heiß.', 'Venus 460 °C, Erde 15 °C, ohne Treibhausgase −18 °C, Mars −60 °C.'),
])
PF('Strahlungshaushalt und Treibhauseffekt', 'Warum die Erde 15 °C hat, was Treibhausgase mit Infrarot machen und woran man den Einfluss des Menschen erkennt.')
PK([
 ein('pk-strahlung', 'Sichtbar oder Infrarot?', 'Wo strahlt der Körper am stärksten?', ['im sichtbaren Licht', 'im Infrarot'], [['Sonne (5500 °C)', 'im sichtbaren Licht'], ['Hauswand', 'im Infrarot'], ['deine Hand', 'im Infrarot'], ['ein Stern mit 6000 °C', 'im sichtbaren Licht'], ['Erdboden', 'im Infrarot']], 'Je heißer, desto kurzwelliger.', 'Sonne und Stern sind Tausende Grad heiß, ihr Maximum liegt im Sichtbaren. Wand, Hand und Boden: Infrarot.'),
 tab('pk-albedo', 'Weniger Eis', 'Zustrahlung 340 W je m². Wie viel bleibt?', [['zurückgeworfen', 'bleibt in W je m²'], ['30 %', '?238'], ['29 %', '?241,4'], ['40 %', '?204']], 'Bleibt: 70 %, 71 %, 60 % von 340.', '238 W; 241,4 W; 204 W. Schon 1 % weniger Rückstrahlung bringt 3,4 W je m² mehr, das ist viel.', gen=[1, .5, 1]),
 mc('pk-ausgleich', 'Nie wieder Ruhe?', 'Der CO₂-Gehalt wird erhöht und bleibt dann gleich. Was macht die Temperatur?', ['Sie steigt und nähert sich einem neuen, höheren Wert.', 'Sie steigt ohne Ende.', 'Sie springt sofort auf den neuen Wert.', 'Sie sinkt, weil mehr abgestrahlt wird.'], ['Eine wärmere Erde strahlt mehr ab, es stellt sich ein Gleichgewicht ein.', 'Die Meere brauchen Jahrzehnte, um warm zu werden.', 'Mehr abgestrahlt wird erst, weil es wärmer ist.'], 'Denk an den Topf.', 'Neues Gleichgewicht auf höherem Niveau, verzögert durch die Meere.'),
 mc('pk-kamera', 'Blick durch CO₂', 'Im Labor steht eine Kerze hinter einem Rohr. Eine Wärmebildkamera sieht sie. Dann füllt man CO₂ ins Rohr, und das Bild der Kerze wird dunkel. Mit dem Auge sieht man die Kerze weiterhin. Was zeigt der Versuch?', ['CO₂ ist für sichtbares Licht durchsichtig, nimmt aber Infrarot auf.', 'CO₂ hat die Kerze gelöscht.', 'CO₂ ist schwarz.', 'Die Kamera ist kaputt.'], ['Mit dem Auge sieht man sie ja noch brennen.', 'Dann würde auch das Auge nichts sehen.', 'Ohne CO₂ funktioniert sie wieder.'], 'Vergleiche, was Auge und Kamera sehen.', 'Genau diese Eigenschaft macht CO₂ zum Treibhausgas.'),
 mc('pk-wasser', 'Wasserdampf', '„Wasserdampf ist das stärkste Treibhausgas, also ist CO₂ egal.“ Was ist der Denkfehler?', ['Wie viel Wasserdampf in der Luft ist, hängt von der Temperatur ab. CO₂ gibt den Anstoß, der Wasserdampf verstärkt ihn.', 'Wasserdampf ist gar kein Treibhausgas.', 'Es gibt keinen Denkfehler.', 'Wasserdampf kühlt die Erde immer.'], ['Doch, er trägt sogar am meisten bei.', 'Der erste Teil stimmt, der Schluss nicht.', 'Wolken können kühlen, Dampf erwärmt.'], 'Was passiert mit warmer Luft über dem Meer?', 'Wärmere Luft kann mehr Wasserdampf enthalten. So verstärkt er die Erwärmung durch CO₂.'),
 re('pk-ppm', 'Teilchen je Million', 'In der Luft sind 424 ppm CO₂. Wie viele CO₂-Teilchen sind in {n} Millionen Luftteilchen?', {'n': [2, 5, 10]}, 'n*424', '', '424 in jeder Million.', '{n} · 424 = {=ERG}.', [['n*424/1000', 'ppm heißt je Million, nicht je Tausend.']]),
])

# ===================================================================================================================== klima
B.neu('klima')
T('Der Mikrofon-Effekt', """**Hält man ein Mikrofon vor den Lautsprecher, pfeift es immer lauter. Kann so etwas auch beim Klima passieren?** Was glaubst du?

[[Klick]]

Das Mikrofon nimmt einen Ton auf, der Lautsprecher verstärkt ihn, das Mikrofon nimmt ihn wieder auf: Die Wirkung verstärkt ihre eigene Ursache. Das nennt man **Rückkopplung**.

[[Klick]]

| | Was meinst du? |
| A | Nein, das Klima gleicht alles von selbst aus. |
| B | Ja, und dann wird es unendlich heiß. |
| C | Ja, manche Vorgänge verstärken die Erwärmung, andere bremsen sie. |""")
T('Kreise, die verstärken', """**Das Eis am Meer schmilzt. Was folgt daraus, und was folgt daraus wieder?**

[[Klick]]

[[Bild po-eiskreis]]

| | Der Kreis |
| 1 | Es wird wärmer. |
| 2 | [[+]] Helles Eis schmilzt. |
| 3 | [[+]] Dunkles Meer nimmt mehr Sonnenlicht auf. |
| 4 | [[+]] Es wird noch wärmer. |

[[Klick]]

| Rückkopplung | verstärkt oder bremst? |
| wärmere Luft enthält mehr Wasserdampf | [[+]] verstärkt |
| Eis schmilzt, Meer wird dunkel | [[+]] verstärkt |
| Permafrost taut, Methan entweicht | [[+]] verstärkt |
| wärmere Erde strahlt mehr ab | [[+]] bremst (sehr stark) |
| Pflanzen wachsen mit mehr CO₂ schneller | [[+]] bremst ein wenig |

[[Klick]]

> **Positive Rückkopplung** verstärkt eine Änderung, **negative** bremst sie. „Positiv“ heißt hier nicht „gut“.""")
T('Wie stark verstärkt es?', """**Doppelt so viel CO₂ würde allein rund 1,2 °C bringen. Was machen die Rückkopplungen daraus?** Schalte sie einzeln ein.

[[Animation porueck]]

[[Klick]]

| eingeschaltet | Erwärmung bei doppeltem CO₂ |
| keine | 1,2 °C |
| Wasserdampf | [[+]] rund 2 °C |
| Wasserdampf und Eis | [[+]] rund 2,5 °C |
| alle drei | [[+]] rund 3 °C |

[[Klick]]

Warum wird es nicht unendlich heiß? [[+]] Jede Runde bringt weniger als die vorige. Die Summe nähert sich einem festen Wert.

[[Klick]]

Der Weltklimarat gibt für doppeltes CO₂ **2,5 bis 4 °C** an, am ehesten 3 °C. Am unsichersten sind die **Wolken**: Niedrige kühlen, hohe wärmen.""")
A('Übung 1', [
 ein('art', 'Verstärkt oder bremst?', 'Was für eine Rückkopplung ist das?', ['verstärkt', 'bremst'], [['Ein Thermostat schaltet die Heizung ab, wenn es warm ist.', 'bremst'], ['Ein Gerücht wird weitererzählt, immer mehr Leute erzählen es.', 'verstärkt'], ['Schnee schmilzt, der dunkle Boden wird wärmer.', 'verstärkt'], ['Wer schwitzt, kühlt ab.', 'bremst'], ['Ein Waldbrand trocknet das Holz daneben.', 'verstärkt']], 'Wird die Ursache durch die Folge größer oder kleiner?', 'Verstärkt: Gerücht, Schnee, Waldbrand. Bremst: Thermostat, Schwitzen.'),
 tab('runden', 'Runde für Runde', 'Eine Erwärmung von 1,2 °C wird durch eine Rückkopplung in jeder Runde um die Hälfte der letzten Runde ergänzt.', [['Runde', 'kommt dazu in °C', 'Summe in °C'], ['Anfang', '1,2', '1,2'], ['1', '?0,6', '?1,8'], ['2', '?0,3', '?2,1'], ['3', '?0,15', '?2,25']], 'Immer halbieren und dazuzählen.', '0,6; 0,3; 0,15. Summen 1,8; 2,1; 2,25. Am Ende nähert sie sich 2,4 °C.'),
])
T('Was ist ein Klimamodell?', """**Niemand kann die Zukunft messen. Wie kommt man dann auf Zahlen für 2100?**

[[Klick]]

[[Bild po-gitter]]

| | So rechnet man |
| 1 | [[+]] Man teilt Luft und Meer in Millionen Kästchen. |
| 2 | [[+]] In jedem gelten die Gesetze der Physik: Energieerhaltung, Strömung, Strahlung. |
| 3 | [[+]] Der Computer rechnet Schritt für Schritt weiter, für jedes Kästchen. |
| 4 | [[+]] Man prüft das Modell an der Vergangenheit. |

[[Klick]]

**Wetter oder Klima?** Das Wetter in drei Wochen kann niemand vorhersagen. Warum dann das Klima in 50 Jahren? [[+]] Ein Würfelwurf ist Zufall. Der Mittelwert von 1000 Würfen ist gut vorhersagbar. Klima ist das Mittel über mindestens 30 Jahre.""")
T('Vier Wege in die Zukunft', """**Welche Temperatur wir 2100 haben, hängt vor allem davon ab, was wir tun.** Darum rechnet man mit **Szenarien**.

[[Klick]]

[[Bild po-szenarien]]

| Szenario | Erwärmung bis 2100 |
| Emissionen rasch auf null | [[+]] rund 1,4 bis 1,8 °C |
| langsam sinkend | [[+]] rund 2,7 °C |
| weiter steigend | [[+]] rund 3,6 °C |
| stark steigend | [[+]] rund 4,4 °C |

Quelle: Weltklimarat (IPCC, 2021), beste Schätzwerte gegenüber 1850 bis 1900.

[[Klick]]

> Ein **Szenario** ist keine Vorhersage, sondern eine „Wenn-dann“-Aussage: **Wenn** so viel ausgestoßen wird, **dann** wird es ungefähr so warm.""")
T('Selbst Modell spielen', """**Ihr braucht:** einen Becher mit Loch im Boden und einen Wasserhahn.

| Becher | bedeutet |
| Wasser, das hineinrinnt | [[+]] Strahlung der Sonne |
| Wasser, das unten hinausrinnt | [[+]] Abstrahlung der Erde |
| Wasserstand | [[+]] Temperatur |
| Loch teilweise zuhalten | [[+]] mehr Treibhausgase |

[[Klick]]

Beobachtet: Bei halb zugehaltenem Loch steigt das Wasser. Läuft der Becher über? [[+]] Nicht unbedingt: Steht das Wasser höher, drückt es stärker, und unten rinnt wieder mehr hinaus. Ein neues Gleichgewicht stellt sich ein.

Was kann dieses Modell **nicht** zeigen? [[+]] Zum Beispiel Rückkopplungen, Jahreszeiten, Unterschiede zwischen Land und Meer.""")
A('Übung 2', [
 mc('wetter', 'Kalter Winter', '„Heuer war es im Jänner eiskalt. Also gibt es keinen Klimawandel.“ Was stimmt daran nicht?', ['Ein einzelner Monat ist Wetter. Klima ist das Mittel über Jahrzehnte.', 'Im Jänner misst man nie.', 'Klimawandel gibt es nur im Sommer.', 'Nichts, das ist ein Beweis.'], ['Gemessen wird immer.', 'Auch die Winter werden im Mittel wärmer.', 'Ein Einzelfall beweist nichts.'], 'Ein Wurf oder tausend Würfe?', 'Kalte Wochen gibt es weiterhin, sie werden nur seltener.'),
 mc('test', 'Modell prüfen', 'Wie prüft man am besten, ob ein Klimamodell brauchbar ist?', ['Man lässt es 1900 starten und vergleicht die Rechnung mit den Messungen bis heute.', 'Man wartet bis 2100.', 'Man stimmt darüber ab.', 'Man nimmt das Modell mit dem schlimmsten Ergebnis.'], ['Dann ist es zum Handeln zu spät.', 'Über Messwerte kann man nicht abstimmen.', 'Ob ein Ergebnis schlimm ist, sagt nichts über seine Güte.'], 'Für welche Zeit kennt man die Messwerte schon?', 'Passt die Rechnung für 1900 bis heute, vertraut man ihr auch für die nächsten Jahrzehnte eher.'),
])
T('Stellung nehmen', """**„Solange die Modelle unsicher sind, brauchen wir nichts zu tun.“** Was hältst du davon?

Zwei Gedanken zum Abwägen:

| | Gedanke |
| 1 | Die Unsicherheit geht in beide Richtungen: Es kann auch schlimmer kommen. |
| 2 | Im Alltag handeln wir ständig unter Unsicherheit: Gurt, Versicherung, Impfung. |

[[Klick]]

Schreib eine Antwort in drei Sätzen. Verwende die Wörter **Szenario**, **Unsicherheit** und **Folgen**.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | positive Rückkopplung | verstärkt: Wasserdampf, schmelzendes Eis |
> | negative Rückkopplung | bremst: wärmere Erde strahlt mehr ab |
> | doppeltes CO₂ | rund 3 °C, möglich sind 2,5 bis 4 °C |
> | Klimamodell | Physik in Millionen Kästchen, an der Vergangenheit geprüft |
> | Szenario | Wenn-dann-Aussage, keine Vorhersage |

**Rückblick:** C ist richtig. Die Abstrahlung ist die stärkste Bremse, darum wird es nicht unendlich heiß.""")
A('Selbsttest', [
 lue('st', 'Rückkopplung', 'Schmilzt helles Eis, wird {{mehr|weniger|gleich viel}} Sonnenlicht aufgenommen. Das ist eine {{positive|negative}} Rückkopplung, sie {{verstärkt|bremst}} die Erwärmung. Dass eine wärmere Erde mehr abstrahlt, {{bremst|verstärkt}} die Erwärmung.', 'Positiv heißt verstärkend.', 'Mehr Licht aufgenommen, positiv, verstärkt. Die stärkere Abstrahlung bremst.'),
 mc('st', 'Was heißt das?', 'Ein Bericht sagt: „Im mittleren Szenario 2,7 °C bis 2100.“ Was bedeutet das?', ['Wenn die Emissionen so verlaufen wie angenommen, sind rund 2,7 °C zu erwarten.', 'Es wird sicher genau 2,7 °C wärmer.', 'Jeder Tag wird um 2,7 °C wärmer als heute.', 'Es ist geraten.'], ['Ein Szenario hat eine Bedingung und eine Bandbreite.', 'Es geht um das Mittel der ganzen Erde, verglichen mit 1850 bis 1900.', 'Dahinter stecken physikalische Modelle.'], 'Wenn … dann …', 'Ein Szenario beschreibt die Folgen einer Annahme.'),
])
PF('Rückkopplungen und Klimamodelle', 'Was das Klima verstärkt und was es bremst, wie man mit Modellen rechnet und was ein Szenario aussagt.')
PK([
 zu('pk-kreise', 'Ursache und Folge', 'Was folgt direkt?', [['Permafrost taut', 'Methan entweicht'], ['Luft wird wärmer', 'mehr Wasserdampf in der Luft'], ['Schnee schmilzt', 'Boden wird dunkler'], ['Wald brennt', 'CO₂ wird frei']], 'Nur der nächste Schritt.', 'Permafrost: Methan. Warme Luft: Wasserdampf. Schnee weg: dunkler. Brand: CO₂.'),
 tab('pk-mittel', 'Ein Jahrzehnt', 'Mitteltemperaturen eines Orts: früher im Schnitt 9,0 °C. Die letzten fünf Jahre: 10,2 °C, 9,8 °C, 11,0 °C, 10,6 °C, 10,9 °C.', [['', '°C'], ['Mittel der fünf Jahre', '?10,5'], ['wärmer als früher um', '?1,5'], ['Unterschied zwischen wärmstem und kühlstem Jahr', '?1,2']], 'Summe 52,5.', '52,5 : 5 = 10,5 °C, also 1,5 °C mehr. Die Jahre schwanken um 1,2 °C: Ein Jahr allein sagt wenig.', gen=[.1, .1, .1]),
 mc('pk-vulkan', 'Der Ausbruch', '1991 brach der Pinatubo aus. Modelle sagten eine Abkühlung um etwa 0,5 °C für ein bis zwei Jahre voraus, weil feine Tröpfchen Sonnenlicht abhalten. Genau das wurde danach gemessen. Was zeigt das?', ['Die Modelle haben eine Vorhersage bestanden, das stärkt das Vertrauen in sie.', 'Vulkane lösen das Klimaproblem.', 'Modelle stimmen immer.', 'Der Klimawandel kommt von Vulkanen.'], ['Nach zwei Jahren war der Effekt vorbei.', 'Eine bestandene Prüfung heißt nicht „immer richtig“.', 'Der Ausbruch hat gekühlt, nicht gewärmt.'], 'Was macht eine gute Vorhersage aus?', 'Sie wurde vor der Messung gemacht und hätte auch scheitern können.'),
 mc('pk-kaestchen', 'Kleinere Kästchen', 'Warum rechnet man Klimamodelle nicht einfach mit Kästchen von 1 m Größe?', ['Die Zahl der Kästchen wäre so groß, dass kein Computer fertig würde.', 'Kleine Kästchen sind ungenauer.', 'Die Physik gilt nur für große Kästchen.', 'Weil man dann das Wetter vorhersagen könnte.'], ['Feinere Gitter sind genauer, aber teurer.', 'Die Gesetze gelten in jeder Größe.', 'Das wäre kein Nachteil.'], 'Wie viele Kubikmeter Luft gibt es?', 'Halb so große Kästchen heißt schon achtmal so viele und dazu kürzere Zeitschritte.'),
 mc('pk-kipp', 'Kipppunkt', 'Ein Sessel kippt langsam zurück. Bis zu einem Punkt kommt er von selbst wieder nach vorne, danach fällt er. Was ist ein Kipppunkt im Klima?', ['eine Schwelle, ab der eine Veränderung von selbst weiterläuft, etwa beim Schmelzen großer Eisschilde', 'der Tag, an dem die Welt untergeht', 'die höchste je gemessene Temperatur', 'der Zeitpunkt, an dem die Sonne untergeht'], ['Es geht um einzelne Teile des Klimasystems.', 'Ein Rekord ist noch keine Schwelle.', 'Mit dem Tageslauf hat das nichts zu tun.'], 'Was passiert nach der Schwelle?', 'Jenseits der Schwelle lässt sich die Änderung auch mit Abkühlung kaum mehr rückgängig machen.'),
 mc('pk-sicher', 'Was ist sicher?', 'Welche Aussage ist am besten abgesichert?', ['Mehr CO₂ führt zu einer wärmeren Erde.', 'Im Jahr 2063 gibt es in Linz genau 41 Hitzetage.', 'Der nächste Sommer wird der heißeste aller Zeiten.', 'Wolken kühlen die Erde in Zukunft immer stärker.'], ['So genau kann kein Modell rechnen.', 'Das ist Wetter eines Jahres.', 'Gerade die Wolken sind besonders unsicher.'], 'Was folgt direkt aus der Physik?', 'Der Zusammenhang CO₂ und Temperatur ist durch Labor, Messung und Modell belegt. Einzelheiten sind unsicherer.'),
])

# ===================================================================================================================== klimahandeln
B.neu('klimahandeln')
T('Löschen oder ausweichen?', """**Im Haus brennt es in der Küche. Löscht du zuerst, oder bringst du alle in Sicherheit?** Beim Klima stellt sich dieselbe Frage.

[[Klick]]

| | Englisch | heißt |
| Klimaschutz | Mitigation | [[+]] Die Ursache bekämpfen: weniger Treibhausgase. |
| Anpassung | Adaptation | [[+]] Mit den Folgen umgehen: Hitze, Starkregen, Trockenheit. |

[[Klick]]

Was brauchen wir? [[+]] Beides. Ohne Klimaschutz wird die Anpassung immer teurer. Ohne Anpassung leiden wir unter dem, was schon da ist.""")
T('Die Badewanne', """**Die Welt stößt gleich viel CO₂ aus wie letztes Jahr. Bleibt die Menge in der Luft gleich?** Was glaubst du?

[[Animation puwanne]]

[[Klick]]

| Zulauf | Wasserstand (CO₂ in der Luft) |
| wie heute | [[+]] steigt weiter |
| halb so viel | [[+]] steigt kaum mehr |
| null | [[+]] sinkt langsam |

[[Klick]]

> Solange mehr CO₂ dazukommt, als Meer und Wälder aufnehmen, steigt der CO₂-Gehalt. Damit es nicht weiter wärmer wird, müssen die Emissionen auf **netto null**.""")
T('Wo ansetzen?', """**Was verursacht in Österreich die Emissionen, und was kann man tun?**

| Bereich | Maßnahme |
| Verkehr | [[+]] Bahn, Rad, Bus, E-Antrieb, kürzere Wege |
| Industrie | [[+]] Strom und Wasserstoff statt Kohle im Stahlwerk |
| Gebäude | [[+]] dämmen, Wärmepumpe, Fernwärme |
| Landwirtschaft | [[+]] weniger Rinder, weniger Dünger, Moore schützen |
| Energie | [[+]] Wind, Sonne, Wasser, Speicher |

[[Klick]]

Österreich hat 2024 rund **66,6 Millionen Tonnen** Treibhausgase ausgestoßen. Wie viel ist das je Person bei 9,2 Millionen Menschen?

~ m = [[66,6 | 9,2]] t [[+]] ≈ 7,2 t

Dazu kommt, was in eingeführten Waren steckt.

[[Klick]]

**Wo spart man selbst am meisten?** Schätz zuerst!

[[Animation puspar]]""")
A('Übung 1', [
 ein('zwei', 'Klimaschutz oder Anpassung?', 'Ordne die Maßnahmen zu.', ['Klimaschutz', 'Anpassung'], [['Windräder bauen', 'Klimaschutz'], ['Bäume als Schatten in der Stadt', 'Anpassung'], ['größere Kanäle für Starkregen', 'Anpassung'], ['Öl- durch Wärmepumpenheizung ersetzen', 'Klimaschutz'], ['Trinkwasser für Hitzewellen sichern', 'Anpassung'], ['mit der Bahn statt mit dem Flugzeug reisen', 'Klimaschutz']], 'Ursache oder Folge?', 'Klimaschutz: Windräder, Wärmepumpe, Bahn. Anpassung: Bäume, Kanäle, Trinkwasser.'),
 mc('wanne', 'Ein bisschen weniger', 'Ein Land senkt seinen jährlichen CO₂-Ausstoß um 10 %. Was geschieht mit dem CO₂ in der Luft, wenn alle es so machen?', ['Es nimmt weiter zu, nur etwas langsamer.', 'Es nimmt sofort ab.', 'Es bleibt gleich.', 'Es verschwindet in einem Jahr.'], ['Dafür müsste weniger dazukommen, als aufgenommen wird.', 'Dafür müssten Zulauf und Abfluss gleich sein.', 'CO₂ bleibt zu einem großen Teil sehr lange in der Luft.'], 'Denk an die Badewanne mit etwas weniger aufgedrehtem Hahn.', 'Der Zulauf ist noch immer größer als der Abfluss.'),
])
T('Fünf Tricks', """**Manche Leute bestreiten Ergebnisse der Forschung mit immer denselben Tricks.** Man merkt sie sich mit **PLURV**.

| | Trick | So klingt es |
| P | Pseudo-Experten | [[+]] „Ein Professor für Kunst sagt …“ |
| L | Logikfehler | [[+]] „Klima hat sich immer geändert, also sind wir nicht schuld.“ |
| U | unerfüllbare Erwartungen | [[+]] „Erst wenn die Modelle 100 % sicher sind …“ |
| R | Rosinenpicken | [[+]] „1998 war heißer als 2008, es kühlt ab!“ |
| V | Verschwörungsmythen | [[+]] „Alle Forscher stecken unter einer Decke.“ |

[[Klick]]

[[Bild po-rosine]]

Wer nur die roten Punkte zeigt, sieht eine Abkühlung. [[+]] Erst alle Punkte zusammen zeigen, was wirklich geschieht.""")
T('Erkennst du den Trick?', """**Sechs erfundene Kommentare.** Stimmt in der Klasse ab, bevor ihr antwortet.

[[Animation potrick]]

[[Klick]]

> **Vor dem Teilen fragen:** Wer sagt das, und was weiß die Person davon? Woher kommen die Zahlen? Was sagen andere, unabhängige Quellen? Was soll ich fühlen oder kaufen?""")
T('Was Wissenschaft kann und was nicht', """**„Die Wissenschaft war sich schon oft uneinig.“ Ist das ein Argument gegen sie?**

[[Klick]]

| Naturwissenschaft … | Was heißt das? |
| prüft Aussagen an Messungen | [[+]] Darum ändern sich Ergebnisse, wenn bessere Daten kommen. |
| lässt andere kontrollieren | [[+]] Fachleute begutachten jede Arbeit vor der Veröffentlichung. |
| gibt Unsicherheiten an | [[+]] Das ist eine Stärke, keine Schwäche. |
| entscheidet nicht, was wir tun sollen | [[+]] Das müssen wir politisch und persönlich aushandeln. |

[[Klick]]

Beispiel: Physik kann sagen, wie viel CO₂ ein Tempolimit spart. Ob es kommen **soll**, ist eine Frage von Werten.""")
A('Übung 2', [
 zu('plurv', 'Welcher Trick?', 'Ordne zu.', [['„Mein Nachbar ist Pilot, der kennt sich beim Klima aus.“', 'Pseudo-Experten'], ['„Heuer hat es im Mai geschneit!“', 'Rosinenpicken'], ['„Beweist es zu 100 %, sonst ist alles falsch.“', 'unerfüllbare Erwartungen'], ['„Die Messstationen werden heimlich gesteuert.“', 'Verschwörungsmythos']], 'PLURV.', 'Pilot: kein Klimafachmann. Ein Schneetag: Rosine. 100 %: gibt es nie. Heimliche Steuerung: Mythos ohne Beleg.'),
 mc('logik', 'Immer schon', '„Das Klima hat sich immer schon geändert, also ist der Mensch nicht schuld.“ Welcher Vergleich zeigt den Denkfehler am besten?', ['„Es hat immer schon Waldbrände durch Blitze gegeben, also kann dieser nicht gelegt worden sein.“', '„Im Winter ist es kälter als im Sommer.“', '„Alle Vögel können fliegen.“', '„Wer viel lernt, schreibt bessere Noten.“'], ['Das ist einfach richtig.', 'Das ist eine falsche Tatsache, aber ein anderer Fehler.', 'Das ist eine Vermutung über einen Zusammenhang.'], 'Kann dieselbe Wirkung verschiedene Ursachen haben?', 'Aus früheren natürlichen Ursachen folgt nicht, dass es heute dieselben sind.'),
])
T('Euer Plan', """**Eure Schule bekommt 20 000 € für Klima-Maßnahmen.** Plant in Gruppen.

| Idee | Klimaschutz oder Anpassung? |
| Bäume im Schulhof | |
| Solarmodule am Dach | |
| Trinkbrunnen | |
| Außenjalousien | |
| LED statt Leuchtstoffröhren | |

[[Klick]]

Wählt zwei bis drei Ideen. Schreibt zu jeder:

| Frage | Das gehört dazu |
| Wirkung | Was wird besser, und wie könnte man es messen? |
| Kosten | geschätzt, mit Quelle |
| Gegenargument | und eure Antwort darauf |

Stellt euren Plan in zwei Minuten vor.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Klimaschutz (Mitigation) | Ursachen verringern, bis netto null |
> | Anpassung (Adaptation) | mit den Folgen leben lernen |
> | Österreich | rund 7 t je Person und Jahr im Inland |
> | PLURV | fünf Tricks, mit denen Forschung bestritten wird |
> | Wissenschaft | beantwortet, was ist, nicht, was sein soll |

**Rückblick:** Löschen oder ausweichen? [[+]] Beides gleichzeitig, aber ohne Löschen hilft das Ausweichen nicht lange.""")
A('Selbsttest', [
 mc('st', 'Netto null', 'Was bedeutet „netto null“?', ['Es wird nur noch so viel Treibhausgas ausgestoßen, wie auch wieder gebunden wird.', 'In der Luft gibt es kein CO₂ mehr.', 'Niemand darf mehr ausatmen.', 'Der CO₂-Gehalt steigt jedes Jahr gleich viel.'], ['Ganz ohne CO₂ könnten Pflanzen nicht leben.', 'Das CO₂ der Atmung haben Pflanzen kurz vorher gebunden.', 'Dann wäre man weit weg von null.'], 'Zulauf und Abfluss der Badewanne.', 'Was noch entsteht, muss durch Wälder, Böden oder Technik wieder gebunden werden.'),
 mc('st-rosine', 'Rosinen', 'Jemand zeigt eine Grafik, auf der die Temperatur sieben Jahre lang fällt. Was verlangst du als Erstes?', ['die Daten davor und danach', 'eine schönere Farbe', 'die Unterschrift eines Ministers', 'nichts, sieben Jahre reichen'], ['Farben ändern die Aussage nicht.', 'Ämter ersetzen keine Daten.', 'Für Klima braucht man Jahrzehnte.'], 'Was könnte weggelassen worden sein?', 'Erst im längeren Zeitraum sieht man den Trend.'),
])
PF('Handeln: Klimaschutz, Anpassung und faire Argumente', 'Klimaschutz und Anpassung, warum „ein bisschen weniger“ nicht reicht, und fünf Tricks, mit denen Forschung bestritten wird.')
PK([
 tab('pk-weg', 'Bis 2040', 'Ein Betrieb stößt jetzt 1000 t CO₂ im Jahr aus. Jedes Jahr sollen es 50 t weniger sein.', [['nach … Jahren', 'Ausstoß in t'], ['1', '?950'], ['10', '?500'], ['?20', '0']], '50 t je Jahr abziehen.', '950 t, 1000 − 500 = 500 t, nach 1000 : 50 = 20 Jahren null.'),
 re('pk-baum', 'Bäume pflanzen', 'Ein Baum bindet rund 10 kg CO₂ im Jahr. Wie viele Bäume braucht man, um {m} t CO₂ im Jahr zu binden?', {'m': [1, 2, 7]}, 'm*1000/10', '', '1 t = 1000 kg.', '{m} t = {=m*1000} kg, geteilt durch 10 kg: {=ERG} Bäume.', [['m*10', 'Zuerst Tonnen in Kilogramm umrechnen.']]),
 mc('pk-hitze', 'Kühle Stadt', 'Welche Maßnahme ist zugleich Klimaschutz und Anpassung?', ['ein Haus gut dämmen: weniger Heizen im Winter, kühler im Sommer', 'eine Klimaanlage mit Strom aus Kohle', 'den Parkplatz schwarz asphaltieren', 'im Sommer wegfliegen, wo es kühler ist'], ['Sie kühlt den Raum, verursacht aber CO₂.', 'Dunkle Flächen heizen sich auf.', 'Der Flug verursacht viel CO₂.'], 'Zwei Fliegen mit einer Klappe.', 'Dämmung spart Heizenergie und hält die Hitze draußen.'),
 mc('pk-klein', 'Österreich ist so klein', '„Österreich verursacht nur 0,2 % der weltweiten Emissionen. Unser Beitrag ist egal.“ Was ist ein gutes Gegenargument?', ['Viele Länder verursachen jeweils wenig, zusammen aber einen großen Teil. Wenn alle so denken, tut niemand etwas.', 'Die Zahl ist erfunden.', 'Österreich ist das größte Land der Welt.', 'Emissionen schaden nur dort, wo sie entstehen.'], ['Die Größenordnung stimmt.', 'Das ist offensichtlich falsch.', 'CO₂ verteilt sich in der ganzen Atmosphäre.'], 'Wie ist es beim Wählen oder Steuerzahlen?', 'Je Person liegt Österreich über dem Weltdurchschnitt, und kleine Beiträge summieren sich.'),
 mc('pk-frage', 'Messen oder werten?', 'Welche Frage kann die Physik allein beantworten?', ['Wie viel CO₂ spart eine Wärmepumpe gegenüber einer Gasheizung?', 'Ist es gerecht, dass alle gleich viel CO₂-Steuer zahlen?', 'Sollen Inlandsflüge verboten werden?', 'Wie viel ist uns eine schöne Landschaft wert?'], ['Gerechtigkeit ist eine Wertfrage.', 'Ein Verbot muss politisch entschieden werden.', 'Das ist eine Wertfrage.'], 'Was kann man messen oder berechnen?', 'CO₂-Mengen kann man berechnen. Die anderen Fragen brauchen Werte, dabei helfen Fakten.'),
 lue('pk-tricks', 'Tricks erkennen', 'Wer nur passende Daten zeigt, betreibt {{Rosinenpicken|Klimaschutz|Modellbildung}}. Wer einen Schauspieler als Fachmann auftreten lässt, nutzt {{Pseudo-Experten|Messreihen|Szenarien}}. Wer absolute Sicherheit verlangt, stellt {{unerfüllbare Erwartungen|faire Fragen|Messgeräte}} auf.', 'PLURV.', 'Rosinenpicken, Pseudo-Experten, unerfüllbare Erwartungen.'),
])
