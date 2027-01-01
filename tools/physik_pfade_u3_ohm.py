"""Physik 3. Klasse, Themengebiet Stromkreis, Lernpfade 3.9 und 3.10 (01.01.2027). Aufgaben pu3-oh-*, pu3-em-* (physik_u3_strom.js)."""
from physik_pfade_ulib import BauU
B = BauU(3)
T, A, L, PF, PK = B.T, B.A, B.L, B.PF, B.PK

# ===================================================================================================================== 3.9
T('Was glaubst du?', """**Ein Lämpchen leuchtet an einer Batterie. Jetzt schaltest du eine zweite Batterie dazu, hintereinander wie in der Taschenlampe. Was passiert?**

| | Meine Vermutung |
| A | Nichts. Mehr als leuchten kann es nicht. |
| B | Es leuchtet heller, und im Kabel fließt mehr Strom. |
| C | Es leuchtet heller, aber im Kabel fließt gleich viel Strom. |
| D | Es leuchtet gleich hell, dafür doppelt so lang. |

Schreib deinen Buchstaben ins Heft und begründe ihn in einem Satz.""")

T('Spannung: Was die Elektronen antreibt', """**In jedem Kabel sind Elektronen. Warum wandern sie los, wenn eine Batterie dabei ist?** Vergleiche die linke und die rechte Seite.

[[Animation pudruck]]

[[Klick]]

Auf der Minusseite sind die Elektronen dicht gedrängt, auf der Plusseite ist viel Platz. Dieser **Unterschied** treibt sie an. Ähnlich ist es, wenn du einen Luftballon loslässt: Die Luft strömt von innen, wo es eng ist, nach außen.

[[Klick]]

> Die **Spannung** U gibt an, wie stark die Elektronen angetrieben werden.
> Man misst sie in **Volt** (V), immer **zwischen zwei Punkten**.""")

T('Wie viel Volt hat das?', """**Ordne die Werte zu, bevor du aufdeckst:** 1,5 V, 5 V, 12 V, 230 V, 380 000 V

| | [[?]] Spannung |
| AA-Batterie | [[?]] 1,5 V |
| USB-Ladegerät | [[?]] 5 V |
| Autobatterie | [[?]] 12 V |
| Steckdose | [[?]] 230 V |
| große Hochspan­nungsleitung | [[?]] 380 000 V |

[[Klick]]

> **Gefährlich** sind Steckdosen und alle Leitungen im Haus. Batterien bis 12 V spürst du mit trockenen Händen nicht.""")

T('Stromstärke: Wie viel fließt?', """**Wenn du Autos auf einer Straße zählst, zählst du: Wie viele fahren in einer Minute vorbei?** Beim Strom macht man es genauso, nur mit Elektronen.

[[Klick]]

> Die **Stromstärke** I gibt an, wie viele Elektronen in jeder Sekunde vorbeikommen.
> Man misst sie in **Ampere** (A). 1 A = 1000 mA (Milliampere).

[[Klick]]

| | [[?]] Stromstärke |
| LED | [[?]] 0,02 A |
| Glühlämpchen | [[?]] 0,2 A |
| Handy beim Laden | [[?]] 2 A |
| Wasserkocher | [[?]] 9 A |
| Blitz | [[?]] 20 000 A |

Welcher Wert überrascht dich am meisten?""")

T('Richtig angesteckt?', """**Ein Messgerät hilft nur, wenn es richtig angesteckt ist.** Sechs Schaltpläne. Entscheide jedes Mal zuerst, dann drück.

[[Animation pumess]]

[[Klick]]

[[Bild pu-oh-mess]]

[[Klick]]

> **Amperemeter:** Es kommt **in** den Kreis, der Strom muss durch.
> **Voltmeter:** Es kommt **neben** das Bauteil und vergleicht zwei Punkte.""")

A('Übung 1', ['pu3-oh-groesse-zuord', 'pu3-oh-falsch-mc', 'pu3-oh-druck-luecke'])

T('Eine Bleistiftmine als Lichtregler', """**Die Batterie bleibt gleich, nur der Weg durch die Bleistiftmine wird länger. Was macht die Lampe?**

[[Animation pumine]]

[[Klick]]

**Zum Selbermachen:** Batterie 4,5 V, Lämpchen, drei Kabel und ein Bleistift, der längs gespalten ist.

[[Klick]]

Die Elektronen stoßen auf ihrem Weg immer wieder an die Atome der Mine. Je länger der Weg, desto stärker werden sie gebremst.

[[Klick]]

> Der **Widerstand** R gibt an, wie stark ein Bauteil den Strom behindert.
> Man misst ihn in **Ohm** (Ω).

[[Klick]]

| Der Widerstand ist größer, wenn der Draht | |
| länger ist | [[+]] Die Elektronen stoßen öfter an. |
| dünner ist | [[+]] Es ist weniger Platz für die Elektronen. |
| aus Eisen ist und nicht aus Kupfer | [[+]] Kupfer leitet besser. |""")

T('Forschen: Spannung und Stromstärke', """**Doppelt so viele Batterien: Fließt dann auch doppelt so viel Strom?** Sag zuerst voraus, wo der nächste Messpunkt liegt. Dann miss.

[[Animation puohm]]

[[Klick]]

Beim Widerstand mit 15 Ω:

| Spannung | 1,5 V | 3 V | 4,5 V | 6 V |
| Stromstärke | [[+]] 0,1 A | [[+]] 0,2 A | [[+]] 0,3 A | [[+]] 0,4 A |

[[Klick]]

> **Je größer die Spannung, desto größer die Stromstärke.**
> **Je größer der Widerstand, desto kleiner die Stromstärke.**""")

T('Kurz gerechnet', """**An einem Widerstand liegen 6 V an, es fließen 2 A. Wie groß ist er?**

> ~ Widerstand = [[Spannung | Stromstärke]]

[[Klick]]

~ R = [[6 V | 2 A]] [[+]] = 3 Ω

[[Klick]]

Das heißt: Für jedes Ampere braucht man hier 3 V.

[[Klick]]

**Jetzt du:** Derselbe Widerstand mit 3 Ω hängt an 12 V. Wie viel Strom fließt?

~ I = [[12 V | 3 Ω]] [[+]] = 4 A""")

A('Übung 2', ['pu3-oh-je-luecke', 'pu3-oh-diagramm-tab', 'pu3-oh-rechnen-tab'])

T('Das Wichtigste auf einen Blick', """> | Größe | sagt | Einheit |
> | Span­nung U | Wie stark ist der An­trieb? | Volt (V) |
> | Strom­stärke I | Wie viel fließt? | Am­pere (A) |
> | Wider­stand R | Wie stark wird ge­bremst? | Ohm (Ω) |
> Voltmeter **neben** das Bauteil, Amperemeter **in** den Kreis.

**Rückblick:** Am Anfang war B richtig. Zwei Batterien hintereinander haben die doppelte Spannung, darum fließt mehr Strom. Was stimmt bei D nicht?""")

A('Selbsttest', ['pu3-oh-st-modell-mc', 'pu3-oh-st-mine-mc', 'pu3-oh-st-mc'])

L("""**Zeit:** 4 Stunden. Kernweg: Schritte 1, 2, 4, 5, 7, 8. Die Rechnung (Schritt 9) ist Ausbau, sie ist im Lehrplan nicht verlangt.

| Ablauf | Minuten |
| Abstimmen, Spannung | 20 |
| Werte zuordnen | 10 |
| Stromstärke, Messgeräte | 25 |
| Bleistiftmine als Versuch | 25 |
| Messreihe mit Diagramm | 30 |
| Rechnen und üben | 40 |

**Material je Gruppe:** Flachbatterie 4,5 V, Lämpchen 3,5 V mit Fassung, drei Kabel mit Klemmen, längs gespaltener Bleistift (weich, 2B bis 6B), Multimeter.

**Das glauben viele:** „Spannung fließt.“ „Die Batterie liefert immer gleich viel Strom.“ Hilfreicher Satz: Spannung liegt **zwischen** zwei Punkten, Strom fließt **durch** ein Bauteil.

**Hintergrund:** Das Bild von Gedränge und freiem Platz ist das **Elektronengasmodell**, das im Lehrplan steht. Die Unterschiede in der Dichte sind in Wirklichkeit winzig. In der Animation ist das stark übertrieben. Ein Glühlämpchen ist kein konstanter Widerstand, darum wird in Schritt 8 mit einem Widerstand gemessen.

**Sicherheit:** Das Amperemeter nie direkt an die Batterie. Die Mine wird bei kurzem Weg heiß, nur kurz einschalten.""")
PF('ohm', 'Spannung, Stromstärke, Widerstand',
   'Was treibt die Elektronen an? Messgeräte richtig anstecken, mit einer Bleistiftmine das Licht regeln und Messpunkte sammeln. Mit dem Spiel „Richtig angesteckt?“. Etwa 200 Minuten.',
   'Stromkreis')
PK('ohm', 'Spannung, Stromstärke, Widerstand', ['pu3-oh-pk-werte-zuord', 'pu3-oh-pk-voltmeter-mc', 'pu3-oh-pk-kabel-mc', 'pu3-oh-pk-dimmer-luecke', 'pu3-oh-pk-tab', 'pu3-oh-pk-tom-mc', 'pu3-oh-pk-fair-mc'], 'Stromkreis')

# ===================================================================================================================== 3.10
T('Was glaubst du?', """**Auf dem Schrottplatz hebt ein Kran ein ganzes Auto, ohne Haken und ohne Zange. Dann lässt er es einfach fallen. Wie geht das?**

| | Meine Vermutung |
| A | In der Scheibe ist ein starker Dauermagnet. |
| B | In der Scheibe fließt Strom, darum ist sie ein Magnet. |
| C | Die Scheibe saugt das Auto mit Luft an. |
| D | Die Scheibe ist elektrisch geladen wie ein geriebener Luftballon. |

Überleg: Welche Vermutungen erklären auch, dass das Auto wieder herunterfällt?""")

T('Welche Wirkung ist das?', """**Strom sieht man nicht. Man erkennt ihn nur an dem, was er bewirkt.** Sieben Geräte, vier Wirkungen.

[[Animation puwirkung]]

[[Klick]]

| Wirkung | Beispiele |
| Wärme | [[+]] Toaster, Föhn, Herdplatte |
| Licht | [[+]] LED, Bildschirm |
| Magnet | [[+]] Lautsprecher, Motor, Klingel |
| chemisch | [[+]] Akku laden, versilbern |

[[Klick]]

**Suchauftrag:** Finde zu Hause oder in der Klasse zu jeder Wirkung ein weiteres Gerät.""")

T('Eine Entdeckung im Hörsaal', """**Kopenhagen, 1820.** Hans Christian Ørsted schaltet bei einer Vorlesung einen Strom ein. Zufällig liegt ein Kompass unter dem Draht. Was macht die Nadel?

[[Animation puoersted]]

[[Klick]]

Bis dahin dachte man: Strom und Magnete haben nichts miteinander zu tun.

[[Klick]]

> **Jeder elektrische Strom hat ein Magnetfeld.** Schaltet man den Strom aus, ist das Magnetfeld weg.

[[Klick]]

**Nachmachen:** Halte ein Kabel über einen Kompass und tippe damit **ganz kurz** an die zweite Zunge der Flachbatterie. Das ist ein Kurzschluss, also höchstens eine Sekunde.""")

T('Forschen: Bau dir einen Elektromagneten', """**Wickelt man den Draht oft um einen Nagel, wird aus dem schwachen Magnetfeld ein starkes.** Wovon hängt es ab, wie stark er ist?

[[Animation puspule]]

[[Klick]]

Ändert immer **nur eine** Sache. Alles andere bleibt gleich.

| Ich ändere | Gleich bleibt | Magnet |
| die Windungen | [[+]] Strom und Nagel | [[+]] mehr: stärker |
| die Stromstärke | [[+]] Windungen und Nagel | [[+]] mehr: stärker |
| den Kern | [[+]] Windungen und Strom | [[+]] mit Eisen viel stärker |

[[Klick]]

> Ein **Elektromagnet** ist eine Spule mit Eisenkern.
> Er wird stärker durch **mehr Windungen**, **mehr Strom** und einen **Kern aus Eisen**.
> Man kann ihn **ein- und ausschalten**.

[[Klick]]

**Mit echtem Material:** Eisennagel, 2 m isolierter Draht, Flachbatterie, Büroklammern. Zähle nach 10, 20 und 30 Windungen. Nur kurz einschalten, der Draht wird warm.""")

A('Übung 1', ['pu3-em-wirkung-ein', 'pu3-em-stark-mc', 'pu3-em-oersted-luecke'])

T('Dauermagnet oder Elektromagnet?', """**Beide ziehen Eisen an. Wozu braucht man dann zwei Arten?**

| | Dauermagnet | Elektromagnet |
| braucht Strom | [[+]] nein | [[+]] ja |
| aus­schaltbar | [[+]] nein | [[+]] ja |
| Stärke ver­änderbar | [[+]] nein | [[+]] ja |
| Pole ver­tauschen | [[+]] nur durch Umdrehen | [[+]] Strom­richtung ändern |
| gut für | [[+]] Kompass, Kühl­schrank | [[+]] Kran, Türöffner |""")

T('Die Klingel, die sich selbst ausschaltet', """**Du drückst einmal und es läutet viele Male. Warum bleibt der Klöppel nicht einfach an der Glocke kleben?** Schau auf den roten Kontakt.

[[Animation puklingel]]

[[Klick]]

Bring die Sätze in die richtige Reihenfolge, dann deck auf.

| | |
| 1 | [[+]] Der Kreis ist geschlossen, die Spule wird zum Magneten. |
| 2 | [[+]] Sie zieht den Klöppel an, er schlägt auf die Glocke. |
| 3 | [[+]] Dabei reißt der Kontakt ab, der Strom ist weg. |
| 4 | [[+]] Die Feder holt den Klöppel zurück, der Kontakt schließt wieder. |""")

A('Übung 2', ['pu3-em-tuer-mc', 'pu3-em-vergleich-ein', 'pu3-em-messung-tab'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Wirkungen des Stroms | Wärme, Licht, Magnet, chemisch |
> | Ørsted 1820 | Jeder Strom hat ein Magnetfeld. |
> | Elektromagnet | Spule mit Eisenkern, ein- und ausschaltbar |
> | stärker wird er durch | mehr Windungen, mehr Strom, Eisenkern |

**Rückblick:** Beim Kran war B richtig. Was müsste der Kranführer tun, wenn A stimmen würde und er das Auto wieder loswerden will?""")

A('Selbsttest', ['pu3-em-st-mc', 'pu3-em-st-fair-mc', 'pu3-em-st-klingel-mc'])

L("""**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 4. Klingel und Vergleich sind Ausbau.

| Ablauf | Minuten |
| Abstimmen, Spiel zu den Wirkungen | 20 |
| Ørsted, mit echtem Kompass | 15 |
| Elektromagnet bauen und zählen | 40 |
| Dauermagnet oder Elektromagnet | 10 |
| Klingel | 15 |
| Üben | 30 |

**Material je Gruppe:** Eisennagel (etwa 10 cm), 2 m isolierter Kupferdraht, Flachbatterie, zehn Büroklammern, Kompass.

**Das glauben viele:** „Der Strom fließt durch den Nagel.“ Der Draht ist isoliert, der Nagel wird nur magnetisch. „Kupfer wird von Magneten angezogen.“ Mit einem Kühlschrankmagneten prüfen lassen.

**Hintergrund:** Der Eisenkern verstärkt das Feld der Spule, weil sich im Eisen viele kleine Magnete ausrichten (Lernpfad „Magnete“). Nach dem Ausschalten bleibt der Nagel oft ein wenig magnetisch. Die Zahlen in der Animation sind vereinfacht. Im echten Versuch wächst die Zahl der Klammern nicht so gleichmäßig.

**Berufe:** Elektrotechnik, Mechatronik, Schrottwirtschaft, Medizintechnik (MRT).

**Sicherheit:** Spule mit wenig Windungen ist fast ein Kurzschluss. Immer nur einige Sekunden einschalten.""")
PF('emagnet', 'Wirkungen des Stroms und Elektromagnet',
   'Vier Wirkungen erkennen, Ørsteds Entdeckung nachmachen, einen Elektromagneten bauen und eine Klingel verstehen. Mit dem Spiel „Welche Wirkung?“. Etwa 150 Minuten.',
   'Stromkreis')
PK('emagnet', 'Wirkungen des Stroms und Elektromagnet', ['pu3-em-pk-wirkung-zuord', 'pu3-em-pk-kern-mc', 'pu3-em-pk-pole-mc', 'pu3-em-pk-luecke', 'pu3-em-pk-tab', 'pu3-em-pk-kupfer-mc', 'pu3-em-pk-stromausfall-mc'], 'Stromkreis')
