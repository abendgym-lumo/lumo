"""5. Klasse Realgymnasium (neuer Lehrplan), 7. Klasse: Strom im Alltag. Lernpfade haushalt, feldalltag.
Grenzwerte Körperstrom nach IEC 60479 gerundet (0,5 mA spürbar, 10 mA Loslassgrenze, ab rund 30 mA Lebensgefahr), FI 30 mA, 230 V / 50 Hz."""
from physik_pfade_olib import BauO
B = BauO('5', 'Strom im Alltag', 2)
T, A, PF, PK, mc, tab, zu, lue, ein, re = B.T, B.A, B.PF, B.PK, B.mc, B.tab, B.zu, B.lue, B.ein, B.re
BAU = [B]

# ===================================================================================================================== haushalt
B.neu('haushalt')
T('Was macht der dritte Kontakt?', """**Eine Lampe braucht nur zwei Drähte. Warum hat die Steckdose dann noch zwei Metallbügel?** Was glaubst du?

| | Meine Vermutung |
| A | Sie halten den Stecker fest, sonst nichts. |
| B | Sie bringen zusätzlichen Strom für starke Geräte. |
| C | Sie schützen mich, wenn das Gerät kaputt ist. |

Begründe in einem Satz. Am Ende kommen wir darauf zurück.""")
T('Drei Leiter in der Wand', """**Welcher Draht ist der gefährliche?**

[[Bild po-steckdose]]

[[Klick]]

| Leiter | Farbe | Aufgabe |
| Außenleiter L („Phase“) | braun, schwarz oder grau | [[+]] hat 230 V gegen die Erde |
| Neutralleiter N | blau | [[+]] führt den Strom zurück |
| Schutzleiter PE | grün-gelb | [[+]] mit dem Gehäuse und der Erde verbunden, normal ohne Strom |

[[Klick]]

Die Spannung wechselt 50-mal in der Sekunde hin und her: **Wechselspannung**, 230 V, 50 Hz.

[[Klick]]

> **Im Haushalt sind alle Steckdosen parallel geschaltet.** Jedes Gerät bekommt 230 V, und jedes kann man einzeln ausschalten.""")
T('Wie viel Strom verträgt der Mensch?', """**Warum spürt man eine Flachbatterie nicht, während eine Steckdose tötet?** Probiere es hier, und **nur** hier.

[[Animation pokoerper]]

[[Klick]]

Ein Mensch mit feuchten Händen hat rund 1000 Ω. Er berührt 230 V.

~ R = 1000 Ω
~ U = 230 V
~ I = [[U | R]] [[+]] = [[230 V | 1000 Ω]] [[+]] = 0,23 A = 230 mA

[[Klick]]

| Strom durch den Körper | Wirkung |
| ab 0,5 mA | [[+]] man spürt ein Kribbeln |
| ab 10 mA | [[+]] Muskeln verkrampfen, man kann nicht loslassen |
| ab rund 30 mA | [[+]] Lebensgefahr, das Herz kann flimmern |

[[Klick]]

> Gefährlich ist der **Strom** durch den Körper. Halber **Widerstand**: doppelter Strom. Doppelte **Spannung**: auch doppelter Strom. Nässe macht den Widerstand klein.""")
A('Übung 1', [
 tab('koerper', 'Trocken oder nass', 'Jemand berührt eine Spannungsquelle. Ergänze den Strom.', [['Spannung', 'Widerstand', 'Strom in mA'], ['5 V', '5000 Ω', '?1'], ['230 V', '10 000 Ω', '?23'], ['230 V', '1000 Ω', '?230']], 'I = U : R, dann mal 1000 für mA.', '5 : 5000 = 0,001 A = 1 mA. 230 : 10 000 = 23 mA. 230 : 1000 = 230 mA.'),
 mc('badezimmer', 'Im Badezimmer', 'Warum sind elektrische Geräte neben der Badewanne besonders gefährlich?', ['Nasse Haut hat einen kleinen Widerstand, und das Wasser verbindet den Körper gut mit der Erde.', 'Im Bad ist die Spannung höher.', 'Wasser lädt sich von selbst auf.', 'Warme Luft leitet den Strom.'], ['Auch im Bad sind es 230 V.', 'Wasser ist keine Spannungsquelle.', 'Luft ist ein sehr guter Isolator.'], 'Was ändert sich am Widerstand?', 'Kleiner Widerstand heißt großer Strom. Darum gibt es im Bad strenge Abstände für Steckdosen.'),
])
T('Drei Schutzengel', """**Was passiert, wenn in der Waschmaschine ein Draht das Gehäuse berührt?**

[[Animation pufi]]

[[Klick]]

| Schutz | reagiert auf | schützt |
| Schutzleiter | [[+]] Draht berührt das Gehäuse | [[+]] Strom fließt durch den Draht, nicht durch dich |
| FI-Schalter | [[+]] mehr als 30 mA fehlen beim Rückweg | [[+]] Menschen, schaltet blitzschnell ab |
| LS-Schalter | [[+]] mehr als 13 A oder 16 A | [[+]] die Leitung vor dem Überhitzen |

[[Klick]]

> Der **LS-Schalter** (Leitungsschutzschalter) schützt das **Haus**, der **FI** schützt den **Menschen**. Drück zweimal im Jahr die Prüftaste am FI.""")
T('Zu viel auf einmal', """**Wasserkocher, Heizstrahler und Föhn an einem Verteiler. Was passiert?**

[[Animation pusicher]]

[[Klick]]

Aus der Leistung kann man den Strom berechnen. Ein Wasserkocher hat 2300 W:

~ P = 2300 W
~ U = 230 V
~ I = [[P | U]] [[+]] = [[2300 W | 230 V]] [[+]] = 10 A

[[Klick]]

> ~ I = [[P | U]]
> | Zeichen | Bedeutung | Einheit |
> | I | Stromstärke | [I] = 1 A |
> | P | Leistung | [P] = 1 W |
> | U | Spannung | [U] = 1 V |
> **In Worten:** Bei gleicher Spannung gilt: doppelte Leistung, doppelter Strom.

[[Klick]]

Wie viele solche Geräte verträgt eine Leitung mit 16 A? [[+]] Nur eines. Zwei würden 20 A brauchen, und der Schalter löst aus.""")
T('Was kostet das?', """**Auf der Stromrechnung stehen Kilowattstunden. Was hast du bezahlt, wenn du 10 Stunden lang mit einer 100-W-Konsole spielst?**

[[Klick]]

~ P = 0,1 kW
~ t = 10 h
~ E = P · t [[+]] = 0,1 kW · 10 h [[+]] = 1 kWh

Bei 30 Cent je kWh sind das 30 Cent.

[[Klick]]

> ~ E = P · t
> | Zeichen | Bedeutung | Einheit |
> | E | elektrische Energie | [E] = 1 kWh |
> | P | Leistung | [P] = 1 kW |
> | t | Zeit | [t] = 1 h |
> **In Worten:** Ein Gerät mit doppelter Leistung braucht in derselben Zeit doppelt so viel Energie. Läuft es doppelt so lange, braucht es auch doppelt so viel.

[[Klick]]

Was kostet mehr: ein Föhn mit 2 kW, 6 Minuten am Tag, oder ein Router mit 10 W, der immer läuft? [[+]] Föhn: 2 kW · 0,1 h = 0,2 kWh am Tag. Router: 0,01 kW · 24 h = 0,24 kWh am Tag. Der Router!""")
A('Übung 2', [
 ein('wer', 'Wer schaltet ab?', 'Welcher Schutz greift zuerst?', ['FI-Schalter', 'Leitungsschutzschalter'], [['Ein Kind steckt einen Nagel in die Steckdose.', 'FI-Schalter'], ['Drei Heizgeräte laufen an einer Leitung.', 'Leitungsschutzschalter'], ['Zwei blanke Drähte L und N berühren einander.', 'Leitungsschutzschalter'], ['Strom fließt über den nassen Rasen in die Erde.', 'FI-Schalter']], 'Fehlt Strom beim Rückweg, oder fließt einfach zu viel?', 'Strom in die Erde: FI. Zu viel Strom auf L und N (Überlast, Kurzschluss): Leitungsschutzschalter.'),
 tab('kosten', 'Stromfresser suchen', 'Eine kWh kostet 30 Cent. Ergänze für ein Jahr.', [['Gerät', 'kWh im Jahr', 'Kosten in €'], ['Kühlschrank, alt', '300', '?90'], ['Kühlschrank, neu', '100', '?30'], ['Ersparnis', '?200', '?60']], '300 · 0,30 €.', '300 · 0,3 = 90 €, 100 · 0,3 = 30 €. Man spart 200 kWh und 60 € im Jahr.'),
])
T('Sicherheits-Check', """**Findest du alle sechs Gefahren?**

[[Animation pugefahr]]

[[Klick]]

**Was tun, wenn jemand am Strom hängt?**

| | Erste Hilfe |
| 1 | [[+]] Nicht anfassen! Zuerst Strom abschalten (Sicherung, Stecker). |
| 2 | [[+]] Rettung rufen: 144. |
| 3 | [[+]] Atmung prüfen, wenn nötig Herzdruckmassage und Defibrillator. |

[[Klick]]

**Stellung nehmen:** Ein Freund will den kaputten Toaster selbst aufschrauben, um Müll zu vermeiden. Reparieren ist gut für die Umwelt. Was rätst du ihm? Nenn ein Argument für das Reparieren und eine Bedingung.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Steckdose | 230 V Wechselspannung, 50 Hz |
> | L, N, PE | Außenleiter, Neutralleiter, Schutzleiter |
> | gefährlich | ab rund 30 mA durch den Körper |
> | FI | vergleicht hin und zurück, schützt Menschen |
> | Leitungsschutzschalter | schützt Leitungen vor zu viel Strom |
> | Energie | E = P · t: Leistung mal Zeit, in kWh |

**Rückblick:** C ist richtig. Die Bügel sind der Schutzleiter. Manche Geräte haben keinen dritten Kontakt. Wie sind sie geschützt? [[+]] Sie haben ein Gehäuse aus Kunststoff, das doppelt isoliert (Zeichen: zwei Quadrate ineinander).""")
A('Selbsttest', [
 zu('st', 'Aufgaben im Haus', 'Ordne zu.', [['Außenleiter', '230 V gegen die Erde'], ['Neutralleiter', 'führt den Strom zurück'], ['Schutzleiter', 'mit dem Gehäuse verbunden'], ['FI', 'schaltet ab, wenn Strom fehlt']], 'Braun, blau, grün-gelb.', 'L: 230 V. N: Rückweg. PE: Gehäuse. FI: vergleicht.'),
 mc('st', 'Sicherung fliegt', 'Die Sicherung löst immer wieder aus. Ein Bekannter sagt: „Bau einfach eine stärkere ein!“ Was sagst du?', ['Auf keinen Fall: Die Leitung könnte überhitzen und einen Brand auslösen.', 'Gute Idee, dann hat man mehr Strom.', 'Egal, die Sicherung schützt nur das Gerät.', 'Besser gar keine Sicherung.'], ['Mehr Strom macht die Leitung heiß.', 'Sie schützt vor allem die Leitung in der Wand.', 'Dann brennt es bei einem Kurzschluss.'], 'Was schützt der Schalter?', 'Die Sicherung passt zur Dicke der Leitung. Besser: Geräte auf mehrere Stromkreise verteilen oder den Fehler suchen lassen.'),
])
PF('Strom im Haushalt und Sicherheit', 'Was in der Steckdose steckt, wie viel Strom für Menschen gefährlich ist, und wie Schutzleiter, FI und Sicherung schützen.')
PK([
 re('pk-strom', 'Strom eines Geräts', 'Ein Gerät mit {p} W hängt an 230 V. Wie groß ist der Strom?', {'p': [460, 1150, 2300]}, 'p/230', 'A', 'I = P : U.', '{p} W : 230 V = {=ERG} A.', [['p*230', 'Dividieren, nicht multiplizieren.'], ['230/p', 'Leistung durch Spannung, nicht umgekehrt.']]),
 mc('pk-reihe', 'Alles in Serie?', 'Was wäre, wenn im Haus alle Geräte in Serie geschaltet wären?', ['Schaltet man ein Gerät aus, gehen alle aus.', 'Jedes Gerät hätte 230 V.', 'Man bräuchte keine Sicherung.', 'Der Strom wäre gratis.'], ['In Serie teilt sich die Spannung auf.', 'Ein Kurzschluss wäre weiterhin möglich.', 'Bezahlt wird die Energie.'], 'Denk an eine alte Lichterkette.', 'In Serie gibt es nur einen Weg. Ist er unterbrochen, fließt nirgends mehr Strom.'),
 lue('pk-fi', 'So arbeitet der FI', 'Der FI vergleicht den Strom im Außenleiter mit dem im {{Neutralleiter|Schutzleiter|Gartenschlauch}}. Sind beide {{gleich groß|verschieden}}, ist alles in Ordnung. Fehlen mehr als 30 {{mA|A|V}}, schaltet er ab.', 'Hin und zurück.', 'Neutralleiter; gleich groß; mA.'),
 tab('pk-kwh', 'Ein Abend zu Hause', 'Ergänze die Energie.', [['Gerät', 'Leistung', 'Zeit', 'Energie in kWh'], ['Backofen', '2 kW', '1 h', '?2'], ['Fernseher', '100 W', '3 h', '?0,3'], ['Ladegerät', '20 W', '2 h', '?0,04']], 'Zuerst in kW umrechnen.', '2 · 1 = 2 kWh; 0,1 · 3 = 0,3 kWh; 0,02 · 2 = 0,04 kWh. Heizen kostet am meisten.', gen=[.01, .005, .001]),
 mc('pk-gummi', 'Gummistiefel', 'Eine Elektrikerin trägt Schuhe mit dicker Gummisohle. Warum?', ['Der Widerstand zur Erde wird sehr groß, der Strom durch den Körper winzig.', 'Gummi erhöht die Spannung.', 'Damit der Strom schneller abfließt.', 'Damit sie sich elektrisch auflädt.'], ['Die Spannung im Netz bleibt 230 V.', 'Er soll gerade nicht durch den Körper fließen.', 'Aufladung ist hier eher unerwünscht.'], 'I = U : R.', 'Großes R, kleines I. Trotzdem gilt: zuerst abschalten, prüfen, dann arbeiten.'),
 mc('pk-laden', 'Warum 5 V?', 'Handys werden über USB mit 5 V bis rund 20 V geladen. Warum ist das sicherer als 230 V?', ['Bei kleiner Spannung fließt durch den Körper nur ein winziger Strom.', 'Weil USB keinen Strom führt.', 'Weil 5 V keine Spannung ist.', 'Weil das Kabel dünn ist.'], ['Zum Laden fließen sogar mehrere Ampere, aber nicht durch dich.', 'Doch, aber eine kleine.', 'Dünne Kabel sind nicht von selbst sicher.'], 'Rechne 5 V : 5000 Ω.', '5 V : 5000 Ω = 1 mA. Das Netzteil trennt das Handy vom 230-V-Netz. Billige Netzteile ohne Prüfzeichen können hier versagen.'),
])

# ===================================================================================================================== feldalltag
B.neu('feldalltag')
T('Heiß, aber nicht die Platte', """**Auf dem Induktionsherd kocht Wasser. Legt man ein Blatt Papier unter den Topf, brennt es nicht. Was wird heiß?** Was glaubst du?

| | Meine Vermutung |
| A | in der Glasplatte |
| B | direkt im Boden des Topfs |
| C | im Wasser, wie in der Mikrowelle |

Begründe in einem Satz.""")
T('Ohne Berührung', """**Zur Erinnerung: Bewegt man einen Magneten in eine Spule, entsteht eine Spannung.** Das nennt man Induktion. Geht es auch ohne Bewegung?

[[Klick]]

| | Schritt für Schritt |
| 1 | [[+]] Strom in einer Spule macht ein Magnetfeld. |
| 2 | [[+]] Wechselstrom macht ein Magnetfeld, das sich dauernd **ändert**. |
| 3 | [[+]] Ein sich änderndes Magnetfeld erzeugt in einem Leiter daneben eine Spannung. |

[[Klick]]

> **Induktion:** Ändert sich das Magnetfeld in einer Leiterschleife, entsteht dort eine Spannung. Je **schneller** die Änderung, desto größer die Spannung.""")
T('Der Induktionsherd', """**Warum funktioniert nicht jeder Topf?** Probiere drei Töpfe.

[[Animation poherd]]

[[Klick]]

| Topf | wird heiß? | Warum? |
| Eisen, Stahl (magnetisch) | [[+]] ja | [[+]] starkes Feld, Wirbelströme im Boden |
| Glas | [[+]] nein | [[+]] kein Leiter, kein Strom |
| Aluminium | [[+]] kaum | [[+]] leitet sehr gut, erwärmt sich also wenig |

[[Klick]]

> **Wirbelströme** sind im Kreis fließende Ströme, die ein wechselndes Magnetfeld in einem Stück Metall erzeugt. Sie machen den Topfboden heiß.

[[Klick]]

Wie findest du heraus, ob dein Topf geeignet ist? [[+]] Mit einem Kühlschrankmagneten: Hält er am Boden, passt der Topf.""")
A('Übung 1', [
 lue('herd', 'Vom Strom zum heißen Topf', 'In der Spule fließt {{Wechselstrom|Gleichstrom|kein Strom}}. Er erzeugt ein {{sich änderndes|gleichbleibendes|elektrisches}} Magnetfeld. Im Topfboden entstehen dadurch {{Wirbelströme|Lichtblitze|Röntgenstrahlen}}, und der Boden wird {{heiß|kalt|durchsichtig}}.', 'Nur ein sich änderndes Feld erzeugt Spannung.', 'Wechselstrom, sich änderndes Magnetfeld, Wirbelströme, heiß.'),
 mc('platte', 'Trotzdem warm', 'Nach dem Kochen ist die Glasplatte des Induktionsherds doch heiß. Warum?', ['Der heiße Topf hat sie erwärmt.', 'Im Glas fließen Wirbelströme.', 'Die Spule glüht.', 'Das Glas speichert das Magnetfeld.'], ['Glas ist ein Isolator.', 'Die Spule wird gekühlt und glüht nicht.', 'Nach dem Ausschalten ist das Feld sofort weg.'], 'In welche Richtung fließt Wärme?', 'Wärme geht vom heißen Topf ins Glas. Darum gibt es auch hier eine Restwärme-Anzeige.'),
])
T('Laden ohne Kabel', """**Handy auf die Ladeschale, und es lädt. Worauf muss man achten?** Verändere Abstand und Lage.

[[Animation poladen]]

[[Klick]]

| | kommt im Handy an |
| genau in der Mitte, dünne Hülle | [[+]] rund 80 % |
| dicke Hülle | [[+]] deutlich weniger |
| 2 cm daneben | [[+]] fast nichts |

[[Klick]]

Zwei Spulen, eine in der Schale, eine im Handy: So funktioniert auch ein **Transformator**, nur mit Eisenkern dazwischen.

[[Klick]]

**Stellung nehmen:** Mit Kabel kommen rund 90 % an, ohne Kabel rund 70 bis 80 %. Was spricht für das kabellose Laden, was dagegen?""")
T('Die Karte ohne Batterie', """**In deiner Bankomatkarte steckt ein Chip, aber keine Batterie. Woher nimmt er die Energie?**

[[Bild po-rfid]]

[[Klick]]

| | So antwortet der Chip |
| 1 | [[+]] Das Lesegerät sendet ein wechselndes Magnetfeld (13,56 MHz). |
| 2 | [[+]] In der Spule der Karte entsteht eine Spannung. Der Chip startet. |
| 3 | [[+]] Der Chip antwortet: Er belastet das Feld im Takt seiner Nachricht. |

[[Klick]]

> **RFID** heißt „Erkennen mit Radiowellen“. **NFC** am Handy ist eine Variante davon mit wenigen Zentimetern Reichweite.

| Anwendung | Besonderheit |
| bezahlen | [[+]] Reichweite nur rund 4 cm, das ist Absicht |
| Haustier-Chip | [[+]] Nummer unter der Haut, ohne Batterie |
| Buch in der Bibliothek, Kleidung | [[+]] Diebstahlschutz und Inventur |
| Schikarte | [[+]] Drehkreuz erkennt die Karte in der Tasche |""")
A('Übung 2', [
 zu('wo', 'Wer ist was?', 'Überall sind zwei Partner beteiligt. Was spielt die Rolle der zweiten Spule?', [['Induktionsherd', 'Topfboden'], ['Ladeschale', 'Spule im Handy'], ['Lesegerät an der Kassa', 'Spule in der Karte'], ['Transformator', 'Sekundärspule']], 'Wo kommt die Energie an?', 'Herd: Topfboden. Ladeschale: Handyspule. Kassa: Kartenspule. Trafo: Sekundärspule.'),
 mc('alu', 'Karte in Alufolie', 'Jemand wickelt die Bankomatkarte in Alufolie. Warum kann man sie dann nicht mehr auslesen?', ['In der Folie entstehen Ströme, die das Feld abschirmen. Die Karte bekommt keine Energie.', 'Alufolie löscht den Chip.', 'Alufolie ist magnetisch.', 'Die Folie macht die Karte zu schwer.'], ['Ohne Folie geht die Karte wieder.', 'Aluminium wird von Magneten nicht angezogen.', 'Das Gewicht spielt keine Rolle.'], 'Was passiert in einem Leiter im Wechselfeld?', 'Die Wirbelströme in der Folie erzeugen ein Gegenfeld. Genauso wirken Schutzhüllen.'),
])
T('Bequem oder bedenklich?', """**Ein Geschäft will RFID-Etiketten in alle Kleidungsstücke einnähen.** Sammelt Argumente.

| | Argumente |
| für das Geschäft | [[+]] schnelle Kassa, genaue Lagerliste, weniger Diebstahl |
| für die Kundschaft | [[+]] kürzeres Anstellen, Umtausch ohne Rechnung |
| dagegen | [[+]] Etikett könnte nach dem Kauf weiter auslesbar sein, Datenschutz, Elektronik im Müll |

[[Klick]]

Formuliere eine Regel, mit der du einverstanden wärst.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Induktion | sich änderndes Magnetfeld erzeugt Spannung |
> | Induktionsherd | Wirbelströme heizen den Topfboden |
> | kabelloses Laden | zwei Spulen, kleiner Abstand |
> | RFID, NFC | Chip bekommt Energie aus dem Feld des Lesegeräts |
> | allen gemeinsam | Energie geht durch ein Feld, ohne Draht |

**Rückblick:** B ist richtig. Warum brennt das Papier unter dem Topf nicht? [[+]] Im Papier fließt kein Strom, und kochendes Wasser hält den Topfboden nahe bei 100 °C. Papier brennt erst ab rund 230 °C.""")
A('Selbsttest', [
 mc('st', 'Gleichstrom', 'Was würde geschehen, wenn man die Spule im Herd mit Gleichstrom betreibt?', ['Das Magnetfeld bliebe gleich, im Topf entstünde kein Strom, er bliebe kalt.', 'Der Topf würde doppelt so heiß.', 'Der Topf würde schweben.', 'Die Glasplatte würde magnetisch.'], ['Ohne Änderung keine Induktion.', 'Ein Eisentopf würde höchstens angezogen.', 'Glas wird nicht magnetisch.'], 'Was braucht man für Induktion?', 'Nur ein sich änderndes Feld erzeugt eine Spannung.'),
 ein('st', 'Mit Induktion?', 'Was arbeitet mit Induktion?', ['mit Induktion', 'anders'], [['elektrische Zahnbürste auf der Ladestation', 'mit Induktion'], ['Toaster', 'anders'], ['Trafo am Strommast', 'mit Induktion'], ['Taschenlampe mit Batterie', 'anders'], ['Zugangskarte an der Tür', 'mit Induktion']], 'Wo geht Energie ohne Draht durch ein Magnetfeld?', 'Zahnbürste, Trafo und Karte: Induktion. Der Toaster heizt mit Strom durch Draht, die Taschenlampe braucht nur Gleichstrom.'),
])
PF('Induktionsherd, kabelloses Laden und RFID', 'Wie Energie ohne Draht durch ein Magnetfeld geht: im Topfboden, im Handy und in der Bankomatkarte.')
PK([
 mc('pk-magnet', 'Test im Geschäft', 'Wie prüfst du im Geschäft am schnellsten, ob ein Topf für Induktion geeignet ist?', ['Ich halte einen kleinen Magneten an den Boden.', 'Ich schaue, ob er glänzt.', 'Ich klopfe darauf.', 'Ich wiege ihn.'], ['Auch Aluminium glänzt.', 'Der Klang verrät das nicht zuverlässig.', 'Das Gewicht sagt nichts über Magnetismus.'], 'Eisen ist magnetisch.', 'Hält der Magnet, ist genug Eisen im Boden.'),
 tab('pk-kochen', 'Ein Liter Wasser', 'Zum Kochen braucht 1 Liter Wasser rund 0,1 kWh im Wasser. Ergänze, was der Herd aufnimmt.', [['Herd', 'Wirkungsgrad', 'braucht in kWh'], ['Gasherd', '40 %', '?0,25'], ['Induktionsherd', '80 %', '?0,125']], '0,1 : 0,4 und 0,1 : 0,8.', '0,25 kWh und 0,125 kWh. Induktion braucht hier nur halb so viel.', gen=[.005, .003]),
 mc('pk-dreh', 'Schneller wechseln', 'Ein Induktionsherd arbeitet mit rund 20 000 bis 50 000 Hz statt mit 50 Hz. Welchen Vorteil hat das?', ['Das Feld ändert sich viel schneller, die induzierte Spannung im Topf wird größer.', 'Man spart die Spule.', 'Der Topf wird leichter.', 'Man hört dann Musik.'], ['Ohne Spule kein Feld.', 'Die Masse ändert sich nicht.', 'Über 20 000 Hz hört man nichts, das ist ein weiterer Vorteil.'], 'Je schneller die Änderung …', 'Schnellere Änderung, größere Spannung, stärkere Wirbelströme. Außerdem hört man das Brummen nicht.'),
 lue('pk-rfid', 'Die Karte an der Kassa', 'Das Lesegerät erzeugt ein {{wechselndes Magnetfeld|gleichbleibendes Magnetfeld}}. In der Spule der Karte entsteht eine {{Spannung|Batterie|Bremskraft}}. Damit arbeitet der {{Chip|Magnetstreifen|Kassazettel}}. Eine Batterie braucht die Karte {{nicht|dringend|nur im Winter}}.', 'Induktion.', 'Magnetfeld, Spannung, Chip, keine Batterie.'),
 mc('pk-reich', 'Absichtlich kurz', 'Warum ist es gut, dass NFC nur wenige Zentimeter weit reicht?', ['So kann kaum jemand unbemerkt aus der Ferne meine Karte auslesen.', 'Weil das Feld sonst giftig wäre.', 'Weil die Karte sonst schmilzt.', 'Weil Funk weiter als 4 cm unmöglich ist.'], ['Die Felder sind sehr schwach.', 'Dafür ist die Energie viel zu klein.', 'WLAN reicht viel weiter.'], 'Denk an Sicherheit beim Bezahlen.', 'Die kurze Reichweite ist ein einfacher Schutz. Zusätzlich sind die Daten verschlüsselt.'),
 mc('pk-auto', 'Laden während der Fahrt', 'Forschende testen Straßen mit eingebauten Spulen, die E-Autos beim Fahren laden. Welche Frage ist für eine faire Bewertung am wichtigsten?', ['Wie viel Energie geht durch den Abstand verloren, und was kostet der Bau je Kilometer?', 'Welche Farbe haben die Autos?', 'Wie heißt die Firma?', 'Ist die Idee neu?'], ['Das ändert nichts an Nutzen und Kosten.', 'Der Name ist kein Argument.', 'Neu heißt nicht automatisch gut.'], 'Was passiert bei größerem Abstand der Spulen?', 'Wirkungsgrad, Kosten, Rohstoffe und Nutzen (kleinere Akkus) muss man abwägen.'),
])
