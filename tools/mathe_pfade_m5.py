"""Lernpfade für Mathematik M5 (Elementare Wahrscheinlichkeitsrechnung). Wird von tools/mathe_pfade_gen.py importiert.

Auftrag von Johannes (26.12.2026, 07:44): Lernpfad 1 Grundbegriffe, Grundraum, Laplace, Wahrscheinlichkeit und relative
Häufigkeit (WS 2.1–2.3), Lernpfad 2 mehrstufige Zufallsexperimente (Baumdiagramm, Multiplikationsregel, Additionsregel).
Quelle für den Aufbau: seine OneNote-Notizen M5 SS26 (Würfel → Urne nach Farben „kein Laplace-Experiment“ → nummerieren →
Augensumme zweier Würfel mit 36 Paaren). 07:47: überall „Multiplikationsregel“, keine Beispiele aus dem Schulbuch
(statt Reißnagel ein Klemmbaustein). 07:55: Gesetz der großen Zahlen schon in M5.
Textformat wie in mathe_pfade_gen.py: **fett**, [[Zähler | Nenner]], Zeilen mit | = Tabelle, > = Merkbox,
> ~ = zentrierte Formel, ~ = Rechnung, [[Klick]], [[Bild name]], [[Animation name]]. |Ω| und |E| gehen seit patch116 überall.
"""

PFADE = []
PAKETE = []
_s = []


def _nb(text):
    """> ~-Zeilen: geschützte Leerzeichen vor Operatoren und in Klammern (wie patch100)."""
    out = []
    for z in text.split('\n'):
        if not z.startswith('> ~ '):
            out.append(z)
            continue
        f = z[4:]
        r = ''
        tiefe = 0
        for i, c in enumerate(f):
            if c in '([{':
                tiefe += 1
            elif c in ')]}':
                tiefe -= 1
            if c != ' ':
                r += c
                continue
            vor = f[i - 1] if i else ''
            nach = f[i + 1] if i + 1 < len(f) else ''
            if vor == '|' or nach == '|':
                r += ' '
            elif nach in '=·−+±<>≤≥≈' or vor in '·' or tiefe > 0:
                r += '\u00a0'
            else:
                r += ' '
        out.append('> ~ ' + r)
    return '\n'.join(out)


def T(titel, text):
    _s.append({'typ': 'text', 'titel': titel, 'text': _nb(text)})


def A(titel, ids):
    _s.append({'typ': 'aufgaben', 'titel': titel, 'aufgaben': ids})


# ---------------------------------------------------------------------------
# 1  Grundbegriffe der Wahrscheinlichkeit (WS 2.1, WS 2.2, WS 2.3 Laplace)
#    Roter Faden: Spieleabend. Tom glaubt, die Augensumme 7 habe die Wahrscheinlichkeit 1/11.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Beim Spieleabend wirft Tom zwei Würfel. Wer die Augensumme 7 wirft, bekommt einen Bonus. Tom überlegt: „Die Augensumme kann 2, 3, … oder 12 sein, das sind 11 Möglichkeiten. Also ist die Wahrscheinlichkeit für die 7 genau [[1 | 11]].“

**Hat Tom recht?**

[[Klick]]

Für die Augensumme 12 braucht man zwei Sechser. Die 7 entsteht auf viele Arten: 1 + 6, 2 + 5, 3 + 4 und so weiter. Tom irrt sich also. Wie man es richtig rechnet, lernst du hier zuerst an einem Würfel, dann an Toms zwei Würfeln.""")

T('Zufallsexperiment und Grundraum', """Du wirfst einen Würfel. **Kannst du vorhersagen, welche Augenzahl fällt? Was kann herauskommen?**

[[Klick]]

Vorhersagen kann man es nicht, aber man weiß, was möglich ist: 1, 2, 3, 4, 5 oder 6. So einen Versuch nennt man **Zufallsexperiment**: Der Ausgang ist nicht vorhersagbar, und man kann den Versuch unter gleichen Bedingungen beliebig oft wiederholen.

Alle möglichen Ausgänge fasst man zu einer Menge zusammen, dem **Grundraum**. Man schreibt ihn mit dem griechischen Buchstaben Ω („Omega“). Wie viele Elemente er hat, schreibt man mit zwei senkrechten Strichen: |Ω|, gelesen „Anzahl von Omega“. Beim Würfel ist

~ Ω = {1, 2, 3, 4, 5, 6}
~ |Ω| = 6

> **Grundraum**
> Der Grundraum Ω ist die Menge aller möglichen Ausgänge eines Zufallsexperiments. |Ω| ist die Anzahl seiner Elemente.

[[Bild zufallsgeraete]]

Weitere Zufallsexperimente vom Spieleabend: eine Münze werfen, ein Glücksrad mit den Feldern 1 bis 8 drehen, einen Spielstein aus einem Säckchen ziehen.

| Experiment | [[+]] Ω | [[++]] |Ω| |
| Münze | {Kopf, Zahl} | 2 |
| Glücksrad | {1, 2, …, 8} | 8 |
| Säckchen | {rot, blau, gelb} | 3 |""")

T('Ereignisse', """Bei einem Brettspiel darfst du nur starten, wenn du eine **gerade Zahl** würfelst. **Welche Ausgänge sind dafür günstig?**

[[Klick]]

Günstig sind 2, 4 und 6. Diese Ausgänge bilden das **Ereignis** E = {2, 4, 6}. Ein Ereignis ist also eine Teilmenge des Grundraums. Es **tritt ein**, wenn der Ausgang dazugehört: Bei einer 4 tritt E ein, bei einer 3 nicht. Die Anzahl der günstigen Ausgänge ist |E| = 3.

Ereignisse beschreibt man in Worten oder als Menge:

| Ereignis in Worten | [[+]] als Menge | [[++]] |E| |
| eine Sechs | {6} | 1 |
| eine gerade Zahl | {2, 4, 6} | 3 |
| mindestens 5 | {5, 6} | 2 |
| eine Primzahl | {2, 3, 5} | 3 |
| höchstens 6 | {1, 2, 3, 4, 5, 6} = Ω | 6 |
| eine 7 | { } | 0 |

[[Klick]]

> **Ereignis**
> Ein Ereignis E ist eine Teilmenge des Grundraums Ω. Es tritt ein, wenn der Ausgang des Zufallsexperiments in E liegt.
> Ω selbst tritt immer ein: das **sichere Ereignis**. Die leere Menge { } tritt nie ein: das **unmögliche Ereignis**.""")

T('Die Laplace-Wahrscheinlichkeit', """Bei einem fairen Würfel ist keine Augenzahl bevorzugt: Alle sechs Ausgänge sind **gleich wahrscheinlich**. **Wie wahrscheinlich ist dann eine gerade Zahl?**

[[Klick]]

3 der 6 gleich wahrscheinlichen Ausgänge sind günstig:

~ P(gerade Zahl) = [[3 | 6]] = 0,5 = 50 %

[[Bild portraet-laplace]]

P steht für „probability“, englisch für Wahrscheinlichkeit. Man rechnet also „günstige durch mögliche“. Das darf man nur, wenn alle Ausgänge gleich wahrscheinlich sind. Solche Zufallsexperimente heißen nach dem französischen Mathematiker Pierre-Simon Laplace **Laplace-Experimente**.

> **Laplace-Wahrscheinlichkeit**
> Sind alle Ausgänge eines Zufallsexperiments gleich wahrscheinlich, dann gilt für jedes Ereignis E:
> ~ P(E) = [[|E| | |Ω|]] = [[Anzahl der günstigen Ausgänge | Anzahl der möglichen Ausgänge]]
> Jede Wahrscheinlichkeit liegt zwischen 0 und 1, also zwischen 0 % und 100 %. Das sichere Ereignis hat die Wahrscheinlichkeit 1, das unmögliche 0.

**Probier es aus:** Wie wahrscheinlich ist eine Primzahl? Und mindestens 5?

[[Klick]]

~ P(Primzahl) = [[3 | 6]] = 0,5
~ P(mindestens 5) = [[2 | 6]] = [[1 | 3]] ≈ 33,3 %""")

A('Übung 1: Grundraum, Ereignis, Laplace', ['m5-gb-gluecksrad', 'm5-gb-ereignis', 'm5-gb-param'])

T('Vorsicht: Sind alle Ausgänge gleich wahrscheinlich?', """Im Säckchen liegen 2 rote, 3 blaue und 5 gelbe Spielsteine. Du ziehst einen, ohne hinzuschauen. Tom sagt: „Ω = {rot, blau, gelb}, also ist die Wahrscheinlichkeit für Rot [[1 | 3]].“ **Was meinst du?**

[[Klick]]

Das stimmt nicht: Es gibt viel mehr gelbe als rote Steine. Die drei Farben sind **nicht gleich wahrscheinlich**. Das ist kein Laplace-Experiment, „günstige durch mögliche“ ist hier falsch.

**Der Trick:** Denk dir die Steine nummeriert, die roten haben die Nummern 1 und 2. Jeder einzelne Stein wird gleich wahrscheinlich gezogen. Jetzt ist Ω = {1, 2, …, 10} mit |Ω| = 10, und für Rot ist E = {1, 2} mit |E| = 2:

~ P(rot) = [[2 | 10]] = 0,2 = 20 %

> **Achtung**
> „Günstige durch mögliche“ gilt nur, wenn alle Ausgänge gleich wahrscheinlich sind. Sonst wählt man den Grundraum so, dass seine Ausgänge gleich wahrscheinlich sind, zum Beispiel durch Nummerieren.""")

T('Zurück zu Tom: zwei Würfel', """Jetzt kannst du Tom antworten. Die Augensummen 2 bis 12 sind **nicht** gleich wahrscheinlich. Gleich wahrscheinlich sind aber die **Paare**: Ein roter und ein blauer Würfel zeigen zum Beispiel (3, 4), also rot 3 und blau 4. **Wie viele solche Paare gibt es?**

[[Klick]]

Zu jeder der 6 Augenzahlen des roten Würfels gibt es 6 des blauen, also 6 · 6 = 36 Paare:

[[Bild augenpaare-n]]

~ Ω = {(1, 1), (1, 2), (1, 3), …, (1, 6),
~ [[leer {]](2, 1), (2, 2), (2, 3), …, (2, 6),
~ [[leer {]]…
~ [[leer {]](6, 1), (6, 2), (6, 3), …, (6, 6)}
~ |Ω| = 36

Die Ereignisse „Augensumme 7“ und „Augensumme 12“ nennen wir A₇ und A₁₂. Als Mengen angeschrieben:

| Ereignis als Menge | Anzahl |
| A₇\u00a0=\u00a0{(1,\u00a06), (2,\u00a05), (3,\u00a04), (4,\u00a03), (5,\u00a02), (6,\u00a01)} | 6 |
| A₁₂\u00a0=\u00a0{(6,\u00a06)} | 1 |

Damit gilt:

~ P(A₇) = [[6 | 36]] = [[1 | 6]] ≈ 16,7 %
~ P(A₁₂) = [[1 | 36]] ≈ 2,8 %

Tom liegt also falsch: Die 7 ist sechsmal so wahrscheinlich wie die 12. Wichtig: (3, 4) und (4, 3) sind verschiedene Paare, darum zählen beide.""")

A('Übung 2: Zwei Würfel', ['m5-gb-summe10', 'm5-gb-pasch'])

T('Wenn man nicht abzählen kann', """Mia wirft beim Spieleabend einen Klemmbaustein. **Wie wahrscheinlich landet er auf den Noppen, also mit den Noppen nach unten?**

[[Bild baustein]]

[[Klick]]

Abzählen hilft hier nicht: Die vier Lagen sind nicht gleich wahrscheinlich, und nummerieren kann man sie auch nicht. Also probiert Mia es aus und wirft den Baustein 50-mal:

| Lage | Anzahl | [[+]] relative Häufigkeit |
| Noppen oben | 14 | 0,28 |
| Noppen unten | 17 | 0,34 |
| lange Seite | 15 | 0,30 |
| kurze Seite | 4 | 0,08 |
| Summe | 50 | 1 |

[[Klick]]

Die **relative Häufigkeit** ist der Anteil der Würfe mit dieser Lage, zum Beispiel [[17 | 50]] = 0,34. Alle zusammen ergeben 1, weil jeder Wurf genau eine Lage hat.

Mia wirft weiter. Nach 500 Würfen liegt der Anteil für „Noppen unten“ bei 0,35 und ändert sich kaum noch. Diesen Wert nimmt sie als Schätzwert: P(Noppen unten) ≈ 0,35.

> **Relative Häufigkeit**
> Kommt ein Ausgang bei n Versuchen k-mal vor, ist seine relative Häufigkeit
> ~ h = [[k | n]]
> Bei vielen Versuchen ist h ein guter Schätzwert für die Wahrscheinlichkeit P dieses Ausgangs.""")

T('Das Gesetz der großen Zahlen', """Bei Toms zwei Würfeln kennt man die Wahrscheinlichkeit: P(A₇) = [[1 | 6]] ≈ 0,167. **Wie nahe kommt die relative Häufigkeit der Siebener an 0,167 heran?** Würfle 10-mal, dann 100-mal, dann 1 000-mal und beobachte die Kurve unten.

[[Animation augensumme]]

[[Klick]]

Nach 10 Würfen springt die relative Häufigkeit noch wild. Nach 1 000 Würfen liegt sie meist nahe bei 0,167, aber fast nie genau darauf.

> **Gesetz der großen Zahlen**
> Bei sehr vielen Versuchen pendelt sich die relative Häufigkeit h bei der Wahrscheinlichkeit P ein. Genau gleich ist sie fast nie. Darum gilt bei vielen Versuchen
> ~ P ≈ h
> und bei n Versuchen erwartet man ungefähr n · P Treffer.

Beim Baustein heißt das: Bei 1 000 Würfen landet er ungefähr 1 000 · 0,35 = 350-mal auf den Noppen.

**Denkfalle:** Kam lange keine 7, ist sie trotzdem nicht „fällig“. Die Würfel haben kein Gedächtnis.""")

A('Übung 3: Relative Häufigkeit', ['m5-gb-holzwuerfel', 'm5-gb-gesetz', 'm5-gb-erwartet'])

T('Das Wichtigste auf einen Blick', """| Begriff | Bedeutung und Beispiel |
| Zufallsexperiment | Ausgang nicht vorhersagbar, beliebig oft wiederholbar, z. B. einmal würfeln |
| Grundraum Ω | Menge aller möglichen Ausgänge, beim Würfel {1, 2, 3, 4, 5, 6} mit |Ω| = 6 |
| Ereignis E | Teilmenge von Ω, z. B. gerade Zahl: {2, 4, 6} |
| Laplace-Wahrscheinlichkeit | P(E) = [[|E| | |Ω|]], nur bei gleich wahrscheinlichen Ausgängen, z. B. P(gerade Zahl) = [[3 | 6]] = 0,5 |
| relative Häufigkeit | h = [[k | n]], Anteil der Versuche mit diesem Ausgang, z. B. 17 von 50: h = 0,34 |
| Gesetz der großen Zahlen | bei sehr vielen Versuchen P ≈ h, z. B. P(Noppen unten) ≈ 0,35 |

**Typische Fehler:** „günstige durch mögliche“ rechnen, obwohl die Ausgänge nicht gleich wahrscheinlich sind (Farben, Augensummen); (3, 4) und (4, 3) nur einmal zählen; die relative Häufigkeit aus wenigen Versuchen für die Wahrscheinlichkeit halten; glauben, ein Ergebnis sei „fällig“.""")

A('Selbsttest', ['m5-gb-st-2aus5', 'm5-gb-st-steine', 'm5-gb-st-wuerfelspiel'])

PFADE.append({'id': 'v-m5-grundbegriffe', 'm': 5, 'v': 5, 'neu': 'Fassung 5: Bilder neben dem Text, kürzere Texte, weniger Aufgaben, neue Aufgabe im Selbsttest (Anzahl der Steine gesucht). Fassung 4: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 3: Merkkästen allgemein, das Beispiel steht davor; Porträt von Laplace. Fassung 2: Bild von Münze, Glücksrad und Säckchen, bei zwei Würfeln die Ereignisse als Menge (A₇ und A₁₂), Glücksrad in Aufgabe 1 gezeichnet, Tabellen mit Summenzeile, Klemmbaustein mit realistischen Häufigkeiten (auf den Noppen am häufigsten). Fassung 1: Spieleabend mit Würfel, Säckchen, zwei Würfeln und Klemmbaustein.',
              'titel': 'Grundbegriffe der Wahrscheinlichkeit',
              'beschr': 'Spieleabend: Zufallsexperiment, Grundraum Ω und Ereignisse an einem Würfel, Laplace-Wahrscheinlichkeit „günstige durch mögliche“, '
                        'Vorsicht bei nicht gleich wahrscheinlichen Ausgängen (Spielsteine nummerieren), zwei Würfel mit 36 Paaren (Toms Irrtum bei der Augensumme 7), '
                        'relative Häufigkeit am Klemmbaustein und Gesetz der großen Zahlen mit Würfel-Simulation. Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 2  Mehrstufige Zufallsexperimente (WS 2.3: Multiplikationsregel, Additionsregel)
#    Roter Faden: Schulfest. Nora zieht Gummibärli (4 rote, 6 gelbe), Tom isst sie (ohne Zurücklegen),
#    Nora spielt an drei Ständen. Aufbau nach Johannes' OneNote-Notizen: Hausverstand „40 % von 40 %“ → Baum →
#    Multiplikationsregel → alle Pfade ergeben 1 → mehrere Pfade (Additionsregel) → ohne Zurücklegen →
#    unvollständiger Baum mit drei Stufen → Gegenereignis zuletzt.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """[[Bild schuessel]]

Beim Schulfest gibt es einen Stand mit einer Schüssel voller Gummibärli: 4 rote und 6 gelbe. Nora zieht blind eines, schaut es an und legt es zurück. Dann zieht sie noch eines. Sind **beide rot**, gewinnt sie einen Preis. **Wie wahrscheinlich ist das? Schätze zuerst.**

[[Klick]]

**Mit Hausverstand:** Stell dir 100 Spiele vor. Bei etwa 40 davon ist das erste Gummibärli rot. Von diesen 40 Spielen ist wieder bei etwa 40 % auch das zweite rot, das sind 16 Spiele. Also gewinnt Nora mit 40 % von 40 %, das ist 0,4 · 0,4 = 0,16 oder 16 %.

**Probier es aus:** Klick dich zuerst Zug für Zug durch ein Spiel und schau Nora zu. Dann spiel 100-mal: Kommst du auch auf etwa 40 Spiele mit rotem erstem Gummibärli und etwa 16 mit Preis?

[[Animation gummiziehen]]

Solche Zufallsexperimente laufen in mehreren **Stufen** ab: erstes Gummibärli, zweites Gummibärli. Man rechnet sie mit einem **Baumdiagramm**.""")

T('Das Baumdiagramm und die Multiplikationsregel', """Nora hat bei jedem Zug zwei Möglichkeiten: rot (r) oder gelb (g). **Wie schreibt man alle Möglichkeiten übersichtlich auf?**

[[Klick]]

[[Animation baum-mit]]

Jede Stufe ist eine **Verzweigung**. An jeden Ast schreibt man seine Wahrscheinlichkeit. Weil Nora zurücklegt, steht auch auf der zweiten Stufe wieder 0,4 und 0,6. Ein Weg von oben nach unten heißt **Pfad**. Er steht für einen Spielverlauf, zum Beispiel (r, g): zuerst rot, dann gelb.

**Klick dich Zug für Zug durch ein Spiel:** Bei jedem Zug geht der Punkt im Baum eine Stufe hinunter. Am Ende ist er am Pfad dieses Spiels angekommen.

**Wie wahrscheinlich sind zwei rote?** Das ist der Pfad (r, r). Auf seinen Ästen stehen 0,4 und 0,4. Wie beim Hausverstand („40 % von 40 %“) multipliziert man:

~ P(r, r) = 0,4 · 0,4 = 0,16

> **Multiplikationsregel**
> Die Wahrscheinlichkeit eines Pfades ist das Produkt der Wahrscheinlichkeiten p₁, p₂, … an seinen Ästen:
> ~ P(Pfad) = p₁ · p₂ · …

**Probe:** An jeder Verzweigung ergeben die Äste zusammen 1. Auch alle Pfade zusammen ergeben 1: 0,16 + 0,24 + 0,24 + 0,36 = 1.""")

A('Übung 1: Multiplikationsregel', ['m5-mz-glueck', 'm5-mz-muenzwuerfel', 'm5-mz-param'])

T('Mehrere Pfade: die Additionsregel', """Nora fragt sich: **Wie wahrscheinlich ist genau ein rotes Gummibärli?**

[[Klick]]

[[Bild baum-genau1]]

Zu „genau ein rotes“ gehören zwei Pfade, als Menge geschrieben {(r, g), (g, r)}. Die beiden Pfade können nicht gleichzeitig eintreten. Darum addiert man ihre Wahrscheinlichkeiten:

~ P(genau ein rotes) = P(r, g) + P(g, r)
~ = 0,4 · 0,6 + 0,6 · 0,4
~ = 0,24 + 0,24 = 0,48

> **Additionsregel**
> Gehören zu einem Ereignis E mehrere Pfade, addiert man ihre Wahrscheinlichkeiten:
> ~ P(E) = P(Pfad 1) + P(Pfad 2) + …

| Ereignis | [[+]] Pfade als Menge | [[++]] P |
| beide rot | {(r, r)} | 0,16 |
| genau ein rotes | {(r, g), (g, r)} | 0,48 |
| mindestens ein rotes | {(r, r), (r, g), (g, r)} | 0,64 |
| kein rotes | {(g, g)} | 0,36 |

[[Klick]]

Bei „mindestens ein rotes“ addiert man drei Pfade: P(r, r) + P(r, g) + P(g, r) = 0,16 + 0,24 + 0,24 = 0,64.""")

T('Ohne Zurücklegen', """Tom spielt auch. Er isst das erste Gummibärli aber gleich auf, bevor er das zweite zieht. **Ändert das etwas an seiner Chance auf zwei rote?**

[[Klick]]

**Klick dich Zug für Zug durch Toms Spiel:** Schau, was nach dem ersten Zug in der Schüssel fehlt.

[[Animation baum-ohne]]

Nach dem ersten Zug liegen nur noch 9 Gummibärli in der Schüssel. War das erste rot, sind noch 3 rote da: [[3 | 9]]. War es gelb, sind noch 4 rote da: [[4 | 9]]. Die Regeln bleiben gleich:

~ P(r, r) = [[4 | 10]] · [[3 | 9]] = [[12 | 90]] ≈ 0,133

Tom gewinnt also seltener als Nora mit ihren 0,16. **Probe:** Alle Pfade zusammen ergeben 1.

~ [[12 | 90]] + [[24 | 90]] + [[24 | 90]] + [[30 | 90]] = [[90 | 90]] = 1

> **Ziehen ohne Zurücklegen**
> Auf der zweiten Stufe hängen die Wahrscheinlichkeiten vom ersten Zug ab: Insgesamt ist ein Stück weniger da, von der gezogenen Farbe auch.""")

T('Mehr als zwei Farben', """In einem Säckchen sind 2 rote, 5 blaue und 3 grüne Murmeln. Lisa zieht zweimal mit Zurücklegen. **Wie wahrscheinlich sind zwei rote?**

[[Klick]]

[[Bild baum-3farben]]

Mit allen drei Farben hat der Baum schon 9 Pfade. Für „zwei rote“ braucht man nur einen davon:

~ P(r, r) = 0,2 · 0,2 = 0,04

**Und genau eine rote?** Dafür wären es im großen Baum vier Pfade.

[[Klick]]

[[Bild baum-rot-nichtrot]]

Hier zählt nur, ob eine Murmel rot ist oder nicht. Blau und Grün fasst man zu „nicht rot“ (n) zusammen: 0,5 + 0,3 = 0,8. Der Baum hat dann nur noch 4 Pfade, zwei davon gehören zu „genau eine rote“:

~ P(genau eine rote) = P(r, n) + P(n, r)
~ = 0,2 · 0,8 + 0,8 · 0,2 = 0,32

> **Tipp bei mehr als zwei Farben**
> Interessiert nur eine Farbe, fasst man alle anderen zu „nicht …“ zusammen. Dann hat jede Stufe nur zwei Äste.""")

A('Übung 2: Additionsregel und ohne Zurücklegen', ['m5-mz-genau1', 'm5-mz-ohne'])

T('Drei Stufen: der unvollständige Baum', """Nora spielt noch an drei Ständen. Beim Dosenwerfen gewinnt sie mit der Wahrscheinlichkeit 0,5, an der Torwand mit 0,4 und beim Ringwerfen mit 0,2. Die Stände hängen nicht voneinander ab. **Wie wahrscheinlich gewinnt sie an allen drei Ständen? Und wie wahrscheinlich an genau zwei?**

[[Klick]]

**Alle drei** ist ein einziger Pfad: P = 0,5 · 0,4 · 0,2 = 0,04.

[[Bild baum-fest]]

Ein vollständiger Baum hätte 2 · 2 · 2 = 8 Pfade. Für **genau zwei** braucht man nur drei davon. Man zeichnet einen **unvollständigen Baum**:

~ P(genau zwei Gewinne) = P(G, G, N) + P(G, N, G) + P(N, G, G)
~ = 0,16 + 0,06 + 0,04 = 0,26

> **Unvollständiger Baum**
> Zeichne nur die Pfade, die zum Ereignis gehören. Jeden Pfad rechnest du mit der Multiplikationsregel, die Pfade addierst du mit der Additionsregel.""")

T('Das Gegenereignis', """**Wie wahrscheinlich gewinnt Nora an den drei Ständen mindestens einen Preis?**

[[Klick]]

„Mindestens einen“ heißt 1, 2 oder 3 Gewinne. Im vollständigen Baum sind das 7 der 8 Pfade:

[[Bild baum-fest-voll]]

Viel kürzer ist das Gegenteil: Nora gewinnt **keinen** Preis. Das ist ein einziger Pfad, als Menge {(N, N, N)}:

~ P(kein Gewinn) = 0,5 · 0,6 · 0,8 = 0,24

Alle 8 Pfade zusammen ergeben 1. Also gilt:

~ P(mindestens ein Gewinn) = 1 − P(kein Gewinn) = 1 − 0,24 = 0,76

> **Gegenereignis**
> Das Gegenereignis von E tritt genau dann ein, wenn E nicht eintritt. Es gilt
> ~ P(Gegenereignis von E) = 1 − P(E)

| Ereignis | [[+]] Gegenereignis |
| mindestens einmal | keinmal |
| höchstens zweimal (bei drei Stufen) | dreimal |
| mindestens zweimal | höchstens einmal |

[[Klick]]

**Probe mit Nora:** Mindestens ein rotes Gummibärli ist das Gegenereignis von zwei gelben: P(mindestens ein rotes) = 1 − P(g, g) = 1 − 0,36 = 0,64. Das stimmt mit der Additionsregel überein.""")

A('Übung 3: Drei Stufen und Gegenereignis', ['m5-mz-sechser', 'm5-mz-muenze3', 'm5-mz-gegen-p', 'm5-mz-rueckwaerts'])

T('Das Wichtigste auf einen Blick', """| Begriff | Bedeutung und Beispiel |
| Baumdiagramm | jede Stufe eine Verzweigung, an jedem Ast seine Wahrscheinlichkeit; an jeder Verzweigung ergeben die Äste zusammen 1 |
| Multiplikations\u00adregel | Wahrscheinlichkeit eines Pfades = Produkt entlang des Pfades, z. B. P(r, r) = 0,4 · 0,4 = 0,16 |
| Additionsregel | mehrere Pfade: Wahrscheinlichkeiten addieren, z. B. P(genau ein rotes) = P(r, g) + P(g, r) = 0,24 + 0,24 = 0,48 |
| ohne Zurücklegen | Wahrscheinlichkeiten auf der zweiten Stufe ändern sich, z. B. [[4 | 10]] · [[3 | 9]] |
| unvollständiger Baum | nur die Pfade zeichnen, die zum Ereignis gehören |
| Gegenereignis | P(Gegenereignis von E) = 1 − P(E), z. B. P(mindestens einmal) = 1 − P(keinmal) |

**Typische Fehler:** entlang eines Pfades addieren statt multiplizieren; bei „genau einmal“ nur einen Pfad rechnen; ohne Zurücklegen auf der zweiten Stufe dieselben Wahrscheinlichkeiten nehmen; „mindestens einmal“ als Summe der Einzelwahrscheinlichkeiten rechnen (0,2 + 0,2 + 0,2).""")

A('Selbsttest', ['m5-mz-st-2aus5', 'm5-mz-st-ampel'])

PFADE.append({'id': 'v-m5-mehrstufig', 'm': 5, 'v': 7, 'neu': 'Fassung 7: Bilder neben dem Text, „Mehr als zwei Farben“ ist ein eigener Schritt mit „genau eine rote“, weniger Aufgaben, neue Aufgabe „Von Zahlen zu Buchstaben“ zum Gegenereignis. Fassung 6: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 5: Unter dem Baum steht bei jedem Pfad die Rechnung (zum Beispiel 0,4 · 0,4 = 0,16), nach jedem Spiel auch als Satz unter der Animation. Die Glücksrad-Aufgabe zeigt das Glücksrad. Fassung 4: In beiden Gummibärli-Animationen kommt jeder Zug erst auf Knopfdruck (▶ 1. Zug, ▶ zurücklegen, ▶ 2. Zug), das zurückgelegte Gummibärli bleibt nur als blasses Abbild im Feld. Beim Baumdiagramm nur noch ein Spiel, ohne 10-, 100- und 1 000-mal. Tom isst sein Gummibärli jetzt in einer eigenen Animation. Die ersten Aufgaben zu Glücksrad und Keksen haben einen Baum zum Ausfüllen. Beim Gegenereignis ein vollständiger Baum mit allen 8 Pfaden. Beispiel mit drei Farben: blau und grün zu „nicht rot“ zusammenfassen. Fassung 3: Baumdiagramme von oben nach unten, Nora zieht Zug für Zug und der Punkt fährt im Baum mit. Merkkästen allgemein, Rechnungen davor vollständig (P(genau ein rotes) = P(r, g) + P(g, r) = …), Ereignisse als Menge. Fassung 2: Animation zum Einstieg: Nora zieht (1 Spiel oder 100 Spiele). Fassung 1: Schulfest mit Gummibärli (mit und ohne Zurücklegen) und drei Ständen.',
              'titel': 'Mehrstufige Zufallsexperimente',
              'beschr': 'Schulfest: zweimal Gummibärli ziehen, Baumdiagramm mit Simulation, Multiplikationsregel, Additionsregel, '
                        'Ziehen ohne Zurücklegen, unvollständiger Baum mit drei Stufen und zum Schluss das Gegenereignis („mindestens einmal“). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 3  Daten darstellen (Beschreibende Statistik, WS 1.1, WS 1.2), Johannes 26.12.2026, 08:05
#    Aufbau nach seinem OneNote-Skriptum „Beschreibende Statistik“ (Kapitel 1), eigene Daten: Umfrage der
#    Studierendenvertretung, 20 Studierende, Verkehrsmittel (Bus 7, Auto 5, Rad 4, Zug 3, zu Fuß 1) und
#    Anfahrtszeit in Minuten (ST_ZEIT im Master: Mittel 25, Median 24,5, q1 15, q3 31 für die nächsten Lernpfade).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Lea ist in der Studierendenvertretung. Sie fragt 20 Studierende: **Wie kommst du zur Abendschule?** Heraus kommt diese Liste:

Bus, Auto, Bus, Rad, Zug, Bus, Auto, Rad, Bus, zu Fuß, Auto, Bus, Zug, Rad, Bus, Auto, Zug, Bus, Rad, Auto

**Wie macht man daraus etwas, das man auf einen Blick versteht?**

[[Klick]]

Genau darum geht es in der **beschreibenden Statistik**. Eine solche ungeordnete Liste heißt **Urliste**. Lea wertet sie aus, indem sie zählt und Anteile berechnet. Dann stellt sie die Ergebnisse in Tabellen und Diagrammen dar.""")

T('Merkmale und Ausprägungen', """Lea fragt noch mehr: nach der Zufriedenheit mit dem Stundenplan und nach der Anfahrtszeit in Minuten. **Kann man mit allen Antworten gleich gut rechnen?**

[[Klick]]

Wonach gefragt wird, heißt **Merkmal**. Die möglichen Antworten sind seine **Ausprägungen**. Je nach Art der Ausprägungen unterscheidet man drei Typen:

| Merkmal (Ausprägungen) | Typ | Was geht? |
| Verkehrsmittel (Bus, Auto, Rad, …) | nominal | zählen |
| Zufriedenheit (sehr zufrieden, zufrieden, wenig, gar nicht) | ordinal | auch ordnen |
| Anfahrtszeit (5 min, 8 min, …) | metrisch | auch rechnen |

Bei ordinalen Merkmalen sind die Abstände nicht gleich: „zufrieden“ minus „wenig zufrieden“ kann man nicht ausrechnen.

**Vorsicht:** Auch Zahlen können nominal sein, zum Beispiel Postleitzahlen. Sie dienen nur zur Unterscheidung, mit ihnen zu rechnen ergibt keinen Sinn.""")

T('Die Häufigkeitstabelle', """Lea zählt die Antworten aus der Urliste. **Wie viele kommen mit dem Bus, und welcher Anteil ist das?**

[[Klick]]

7 von 20 kommen mit dem Bus, das ist ein Anteil von [[7 | 20]] = 0,35 = 35 %. Ebenso rechnet Lea bei den anderen Verkehrsmitteln:

| Verkehrsmittel | absolute Häufigkeit H | [[+]] relative Häufigkeit h |
| Bus | 7 | 0,35 = 35 % |
| Auto | 5 | 0,25 = 25 % |
| Rad | 4 | 0,2 = 20 % |
| Zug | 3 | 0,15 = 15 % |
| zu Fuß | 1 | 0,05 = 5 % |
| Summe | n = 20 | 1 = 100 % |

[[Klick]]

> **Absolute und relative Häufigkeit**
> Die absolute Häufigkeit H gibt an, wie oft eine Ausprägung vorkommt. Die relative Häufigkeit h ist ihr Anteil an allen n Daten:
> ~ h = [[H | n]]
> n heißt Stichprobenumfang. Alle relativen Häufigkeiten zusammen ergeben 1.""")

T('Diagramme für Kategorien', """**Wie zeigt man Leas Tabelle als Diagramm?**

[[Klick]]

[[Bild umfrage-diagramme]]

| Diagramm | zeigt besonders gut |
| Säulen- oder Balkendiagramm | die Häufigkeiten, gut zum Vergleichen |
| Kreisdiagramm | die Anteile am Ganzen |
| Prozentstreifen | die Anteile am Ganzen, platzsparend |

Im Kreisdiagramm gehört zu jeder Ausprägung ein Winkel, der ganze Kreis hat 360°. Den Bus nehmen 35 % der Befragten, also h = 0,35. Sein Winkel ist 35 % des ganzen Kreises:

~ 0,35 · 360° = 126°

> **Winkel im Kreisdiagramm**
> Gehört zu einer Ausprägung die relative Häufigkeit h, dann ist ihr Winkel
> ~ Winkel = h · 360°

Im Prozentstreifen ist es genauso mit der Länge: Bei einem 10 cm langen Streifen ist der Abschnitt für den Bus 0,35 · 10 cm = 3,5 cm lang.""")

A('Übung 1: Häufigkeiten und Diagramme', ['m5-st-tabelle', 'm5-st-ordinal', 'm5-st-buchst'])

T('Metrische Daten: das Stängel-Blatt-Diagramm', """Jetzt zur Anfahrtszeit. Leas Urliste in Minuten:

25, 12, 42, 8, 30, 15, 24, 55, 20, 28, 15, 35, 5, 22, 48, 27, 14, 32, 25, 18

**Wie bekommt man hier schnell einen Überblick?**

[[Klick]]

Im **Stängel-Blatt-Diagramm** bildet die Zehnerziffer den Stängel, die Einerziffern sind die Blätter. Stängel 2 mit Blatt 4 bedeutet also 24 Minuten.

| Stängel (Zehner) | Blätter (Einer) |
| 0 | 5 8 |
| 1 | 2 4 5 5 8 |
| 2 | 0 2 4 5 5 7 8 |
| 3 | 0 2 5 |
| 4 | 2 8 |
| 5 | 5 |

Von oben nach unten gelesen ist das schon die geordnete Liste: 5, 8, 12, 14, … Und wie bei einem liegenden Säulendiagramm sieht man, wo sich die Werte häufen: zwischen 20 und 29 Minuten.""")

T('Klassen und Histogramm', """Bei metrischen Daten fasst man die Werte oft zu **Klassen** zusammen. [10; 20[ heißt: von 10 bis unter 20 Minuten. **Wie zeichnet man ein Diagramm, wenn die Klassen verschieden breit sind?**

[[Klick]]

[[Animation histogramm]]

| Klasse | H | Breite | Höhe = H : Breite |
| [0; 10[ | 2 | 10 | [[+]] 0,2 |
| [10; 20[ | 5 | 10 | [[+]] 0,5 |
| [20; 30[ | 7 | 10 | [[+]] 0,7 |
| [30; 40[ | 3 | 10 | [[+]] 0,3 |
| [40; 60[ | 3 | 20 | [[+]] 0,15 |
| Summe | 20 | | |

[[Klick]]

> **Histogramm**
> Die Rechtecke stehen ohne Lücke nebeneinander. Die Fläche jedes Rechtecks ist die absolute Häufigkeit H der Klasse:
> ~ Höhe = [[H | Klassenbreite]]

Die Klasse [40; 60[ hat gleich viele Werte wie [30; 40[, ist aber doppelt so breit. Darum ist ihr Rechteck nur halb so hoch.

Manchmal steht in der Angabe, dass die Fläche die **relative** Häufigkeit h ist. Dann rechnet man genauso mit h statt H, und alle Flächen zusammen ergeben 1.""")

T('Vorsicht: Diagramme können täuschen', """Eine Grafik zeigt: 2025 waren 82 % der Studierenden mit dem Stundenplan zufrieden, 2026 sind es 86 %. Die Säule für 2026 ist dreimal so hoch. **Hat sich die Zufriedenheit verdreifacht?**

[[Klick]]

[[Bild taeuschung]]

Nein. Links beginnt die Achse erst bei 80 %. Darum ragt die Säule für 2026 um 6 Prozentpunkte über 80 % hinaus, die für 2025 nur um 2. Tatsächlich sind es nur 4 Prozentpunkte mehr.

> **Diagramme kritisch lesen**
> Beginnt die Achse bei 0? Sind die Abstände auf der Achse gleich? Wird bei Bildern nur die Höhe größer oder auch die Breite?

Wird ein Bild doppelt so hoch **und** doppelt so breit gezeichnet, hat es die vierfache Fläche und wirkt viel größer, als es der Wert rechtfertigt.""")

A('Übung 2: Stängel-Blatt, Histogramm, Täuschung', ['m5-st-stengel', 'm5-st-histo', 'm5-st-taeuschung'])

T('Das Wichtigste auf einen Blick', """| Begriff | Bedeutung und Beispiel |
| Urliste | die erhobenen Daten in der Reihenfolge der Erhebung |
| Merkmal, Ausprägung | wonach gefragt wird (Verkehrsmittel) und die möglichen Antworten (Bus, Auto, …) |
| nominal, ordinal, metrisch | nur unterscheiden, zusätzlich ordnen, zusätzlich sinnvoll rechnen |
| absolute Häufigkeit H | wie oft eine Ausprägung vorkommt, z. B. Bus 7 |
| relative Häufigkeit h | h = [[H | n]], z. B. Bus [[7 | 20]] = 0,35 |
| Kreisdiagramm | Winkel = h · 360°, z. B. 0,35 · 360° = 126° |
| Stängel-Blatt-Diagramm | Zehner als Stängel, Einer als Blätter, ergibt die geordnete Liste |
| Histogramm | Fläche = absolute Häufigkeit, Höhe = [[H | Klassenbreite]] |

**Typische Fehler:** absolute und relative Häufigkeit verwechseln; beim Kreisdiagramm Prozent statt Grad nehmen; im Histogramm die Höhe als Anzahl lesen, obwohl die Klassen verschieden breit sind; eine abgeschnittene Achse übersehen.""")

A('Selbsttest', ['m5-st-st-2aus5', 'm5-st-st-handy'])

PFADE.append({'id': 'v-m5-daten', 'm': 5, 'v': 5, 'neu': 'Fassung 5: Bilder neben dem Text, kürzere Tabellen, weniger Aufgaben, neue Aufgabe „Von Zahlen zu Buchstaben“ zum Kreisdiagramm. Fassung 4: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 3: Merkkasten zum Kreisdiagramm allgemein, das Beispiel steht davor. Fassung 2: Tabellen mit Summenzeile. Fassung 1: Umfrage der Studierendenvertretung mit Verkehrsmittel und Anfahrtszeit.',
              'titel': 'Daten darstellen',
              'beschr': 'Umfrage am Abendgymnasium: Urliste, Merkmal und Ausprägungen (nominal, ordinal, metrisch), Häufigkeitstabelle mit absoluter und relativer Häufigkeit, '
                        'Säulen-, Balken-, Kreisdiagramm und Prozentstreifen, Stängel-Blatt-Diagramm, Klassen und Histogramm mit Werkzeug, täuschende Diagramme (WS 1.1, WS 1.2). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 4  Mittelwert, Median und Modus (Beschreibende Statistik, WS 1.3, WS 1.4), Johannes 26.12.2026 (zurückgestellt bis M4 fertig)
#    Aufbau nach seinem OneNote-Skriptum, Kapitel 2 Zentralmaße. Leas Umfrage weiter: Anfahrtszeiten ST_ZEIT (Summe 500,
#    Mittel 25, Median 24,5, Modi 15 und 25), Tippfehler 155 statt 55 (Mittel 30), Buffet ordinal (7, 4, 6, 3: Median
#    zufrieden, Modus sehr zufrieden), Abende pro Woche (2: 2, 3: 4, 4: 10, 5: 4, Mittel 3,8), Stadt 8 mit 17,5 und Land 12 mit 30.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Lea will der Schulleitung in einem Satz sagen, wie lange die Anfahrt zur Abendschule typischerweise dauert. Das sind ihre 20 Anfahrtszeiten aus dem [[Lernpfad: Daten darstellen]] in Minuten:

25, 12, 42, 8, 30, 15, 24, 55, 20, 28, 15, 35, 5, 22, 48, 27, 14, 32, 25, 18

**Welche eine Zahl beschreibt diese Liste am besten?**

[[Klick]]

[[Bild zentral]]

Es gibt mehrere vernünftige Antworten. Sie heißen **Zentralmaße**, weil sie die Mitte der Daten beschreiben:

| Zentralmaß | bei Lea | Idee |
| arithmetisches Mittel | 25 min | gerecht aufteilen |
| Median | 24,5 min | Mitte der geordneten Liste |
| Modus | 15 min und 25 min | häufigster Wert |""")

T('Das arithmetische Mittel', """Leas 20 Anfahrtszeiten in Minuten: 25, 12, 42, 8, 30, 15, 24, 55, 20, 28, 15, 35, 5, 22, 48, 27, 14, 32, 25, 18.

**Wie lange bräuchte jede und jeder, wenn alle 20 gleich lang unterwegs wären und die Gesamtzeit gleich bliebe?**

[[Klick]]

Alle Zeiten zusammen ergeben 500 Minuten. Gerecht auf 20 Personen aufgeteilt:

~ 500 : 20 = 25

Das ist das **arithmetische Mittel**, kurz Mittelwert. Man schreibt dafür x̄ (gesprochen „x quer“).

> **Arithmetisches Mittel** von n Werten x₁, x₂, …, xₙ
> ~ x̄ = [[x₁ + x₂ + … + xₙ | n]]
> Umgekehrt gilt: Summe aller Werte = n · x̄.

Alle Werte gehen in das Mittel ein. Kennt man das Mittel, kennt man auch die Summe: 20 Studierende mit durchschnittlich 25 min sind zusammen 500 min unterwegs.""")

T('Der Median', """Leas 20 Anfahrtszeiten in Minuten: 25, 12, 42, 8, 30, 15, 24, 55, 20, 28, 15, 35, 5, 22, 48, 27, 14, 32, 25, 18.

**Welche Zeit liegt genau in der Mitte, wenn man die Werte der Größe nach ordnet?**

[[Klick]]

[[Bild medianliste]]

Bei 20 Werten gibt es nicht einen mittleren Wert, sondern zwei: den 10. und den 11. Der **Median** ist ihr Mittel, (24 + 25) : 2 = 24,5. Mindestens die Hälfte der Studierenden braucht höchstens 24,5 min, mindestens die Hälfte mindestens 24,5 min.

**Und bei einer ungeraden Anzahl?** Sieben Lehrkräfte brauchen 18, 5, 25, 12, 40, 10 und 20 Minuten.

[[Klick]]

[[Bild median-ungerade]]

Zuerst ordnen: 5, 10, 12, 18, 20, 25, 40. Jetzt gibt es genau einen mittleren Wert, den 4. Der Median ist 18 min.

> **Median** x̃: die Werte der Größe nach ordnen. Bei ungerader Anzahl ist der Median der mittlere Wert, bei gerader Anzahl das Mittel der beiden mittleren Werte.

In der Formelsammlung heißt der Median x̃. Weil er die geordnete Liste in zwei Hälften teilt, nennt man ihn auch **2. Quartil q₂**. Mehr zu den Quartilen q₁ und q₃ im Lernpfad „Streuung und Boxplot“.""")

A('Übung 1: Mittel und Median berechnen', ['m5-zm-mittel', 'm5-zm-median', 'm5-zm-summe', 'm5-zm-buchst'])

T('Ausreißer', """Leas 20 Anfahrtszeiten haben das Mittel 25 min und den Median 24,5 min. Beim Abtippen vertippt sich Lea: Statt 55 min schreibt sie 155 min. **Wie ändern sich Mittel und Median?**

[[Klick]]

[[Animation ausreisser]]

Die Summe steigt um 100 min auf 600 min. Das Mittel steigt also auf 600 : 20 = 30 min. Der Median bleibt 24,5 min, denn die beiden mittleren Werte 24 und 25 ändern sich nicht.

Ein Wert, der weit entfernt von den anderen liegt, heißt **Ausreißer**.

> **Ausreißer:** Das arithmetische Mittel reagiert stark auf Ausreißer, der Median kaum.""")

T('Der Modus und die Wahl des Zentralmaßes', """Lea hat auch nach dem Verkehrsmittel gefragt (Bus 7, Auto 5, Rad 4, Zug 3, zu Fuß 1) und nach der Zufriedenheit mit dem Buffet. **Welches Zentralmaß passt zu welchem Merkmal?**

[[Klick]]

Der **Modus** ist die Ausprägung, die am häufigsten vorkommt. Bei den Verkehrsmitteln ist es der Bus. Mittel oder Median gibt es hier nicht, denn Verkehrsmittel kann man weder addieren noch ordnen. Der Modus muss nicht eindeutig sein: Bei den Anfahrtszeiten kommen 15 und 25 je zweimal vor.

| Zufriedenheit mit dem Buffet | Anzahl |
| sehr zufrieden | 7 |
| zufrieden | 4 |
| wenig zufrieden | 6 |
| gar nicht zufrieden | 3 |
| Summe | 20 |

Geordnet liegen die 10. und die 11. Antwort bei „zufrieden“: Das ist der Median. Der Modus ist „sehr zufrieden“. Ein Mittel kann man hier nicht berechnen.

> **Welches Zentralmaß passt?**
> | Merkmal | sinnvoll |
> | nominal | Modus |
> | ordinal | Median, Modus |
> | metrisch | Mittel, Median, Modus; bei Ausreißern eher der Median |""")

T('Das gewichtete Mittel', """Lea fragt auch, an wie vielen Abenden pro Woche die Studierenden in die Schule kommen: 2 Personen an 2 Abenden, 4 Personen an 3 Abenden, 10 Personen an 4 Abenden und 4 Personen an 5 Abenden. **Wie berechnet man daraus das Mittel?**

[[Klick]]

Jeder Wert zählt so oft, wie er vorkommt:

| Abende a | Anzahl H | [[+]] a · H |
| 2 | 2 | 4 |
| 3 | 4 | 12 |
| 4 | 10 | 40 |
| 5 | 4 | 20 |
| Summe | 20 | 76 |

[[Klick]]

~ x̄ = [[2 · 2 + 3 · 4 + 4 · 10 + 5 · 4 | 20]]
~ = 2 · [[2 | 20]] + 3 · [[4 | 20]] + 4 · [[10 | 20]] + 5 · [[4 | 20]]
~ = 2 · 0,1 + 3 · 0,2 + 4 · 0,5 + 5 · 0,2
~ = 0,2 + 0,6 + 2 + 1
~ = 3,8

[[Klick]]

Die Studierenden kommen also im Mittel an 3,8 Abenden. Mit den Summen aus der Tabelle erhält man dasselbe: 76 : 20 = 3,8.

Die Zahlen 0,1; 0,2; 0,5 und 0,2 sind die **relativen Häufigkeiten**. Jeder Wert wird mit seinem Anteil gewichtet. Darum heißt x̄ **gewichtetes arithmetisches Mittel** (auch gewogenes Mittel).

> **Gewichtetes Mittel** der Werte a₁, a₂, … mit den absoluten Häufigkeiten H₁, H₂, …
> ~ x̄ = [[a₁ · H₁ + a₂ · H₂ + … | n]]
> ~ = a₁ · [[H₁ | n]] + a₂ · [[H₂ | n]] + …
> ~ = a₁ · h₁ + a₂ · h₂ + …
> Dabei ist h₁ = [[H₁ | n]] die relative Häufigkeit von a₁, h₂ = [[H₂ | n]] die von a₂ usw.

**Vorsicht:** (2 + 3 + 4 + 5) : 4 = 3,5 ist falsch, weil dabei jeder Wert nur einmal zählt.

[[Klick]]

**Genauso rechnet man mit Gruppen.** In einer Firma arbeiten 150 Angestellte im Büro mit einem mittleren Monatsgehalt von 3000 €, 340 Beschäftigte in der Produktion mit 2000 € und 10 Führungskräfte mit 7000 €. **Ist das mittlere Gehalt aller 500 Beschäftigten (3000 + 2000 + 7000) : 3 = 4000 €?**

[[Klick]]

Nein. Die Produktion hat die meisten Beschäftigten und zählt darum am meisten. Man addiert alle Gehälter und dividiert durch 500:

~ x̄ = [[3000 · 150 + 2000 · 340 + 7000 · 10 | 500]]
~ = 3000 · [[150 | 500]] + 2000 · [[340 | 500]] + 7000 · [[10 | 500]]
~ = 3000 · 0,3 + 2000 · 0,68 + 7000 · 0,02
~ = 900 + 1360 + 140
~ = 2400

[[Klick]]

Das mittlere Gehalt ist 2400 €, nicht 4000 €. Die Führungskräfte sind nur 2 % der Beschäftigten, ihre hohen Gehälter fallen kaum ins Gewicht.

Die Werte sind hier die Mittel der Gruppen, die Häufigkeiten sind die Gruppengrößen. Nur bei gleich großen Gruppen darf man die Gruppenmittel einfach mitteln.""")

A('Übung 2: Ausreißer und gewichtetes Mittel', ['m5-zm-ausreisser', 'm5-zm-gewichtet', 'm5-zm-teil'])

T('Das Wichtigste auf einen Blick', """| Begriff | Bedeutung und Beispiel |
| arithmetisches Mittel x̄ | Summe : n, z. B. 500 : 20 = 25 |
| Median | Mitte der geordneten Liste, z. B. (24 + 25) : 2 = 24,5 |
| Modus | häufigste Ausprägung, z. B. Bus |
| Ausreißer | verändern das Mittel stark, den Median kaum |
| Merkmalstyp | nominal: Modus; ordinal: auch Median; metrisch: auch Mittel |
| gewichtetes Mittel | jeder Wert zählt so oft, wie er vorkommt; jede Gruppe zählt nach ihrer Größe |

Gewichtetes Mittel:

~ x̄ = [[a₁ · H₁ + a₂ · H₂ + … | n]]
~ = a₁ · h₁ + a₂ · h₂ + …

**Typische Fehler:** den Median aus der ungeordneten Liste ablesen; bei gerader Anzahl nur einen mittleren Wert nehmen; in einer Häufigkeitstabelle jeden Wert nur einmal zählen; beim gewichteten Mittel die Gruppenmittel einfach mitteln, obwohl die Gruppen verschieden groß sind.""")

A('Selbsttest', ['m5-zm-st-zuord', 'm5-zm-st-gewichtet', 'm5-zm-st-pizza'])

PFADE.append({'id': 'v-m5-zentral', 'm': 5, 'v': 5, 'neu': 'Fassung 5: Bilder neben dem Text, neue Aufgabe „Von Zahlen zu Buchstaben“, weniger Aufgaben im Selbsttest. Fassung 4: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 3: Gewichtetes Mittel mit Gehältern in einer Firma, Zwischenschritt H : n = h, Median heißt auch q₂, neue Selbsttest-Aufgabe zum gewichteten Mittel. Fassung 2: Tabellen mit Summenzeile. Fassung 1: Leas Umfrage mit Anfahrtszeiten, Ausreißer, Buffet, Abenden pro Woche und Teilgruppen.',
              'titel': 'Mittelwert, Median und Modus',
              'beschr': 'Umfrage am Abendgymnasium: arithmetisches Mittel, Median und Modus berechnen, Ausreißer mit Werkzeug, passendes Zentralmaß je Merkmalstyp, '
                        'gewichtetes Mittel aus einer Häufigkeitstabelle und aus Gruppenmitteln (WS 1.3, WS 1.4). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 5  Streuung und Boxplot (Beschreibende Statistik, WS 1.1, WS 1.3, WS 1.4), Johannes 26.12.2026 (zurückgestellt bis M4 fertig)
#    Aufbau nach seinem OneNote-Skriptum, Kapitel 3 Streuungsmaße und 4 Quartile/Boxplot (ohne Verschiebungssatz, Abendgym-Extra).
#    Max (Bus) 23, 17, 21, 19, 20 und Sara (Auto) 32, 8, 24, 16, 20: Mittel je 20 min, s = 2 bzw. 8 min.
#    Leas Anfahrtszeiten ST_ZEIT: 5 | 15 | 24,5 | 31 | 55, Winter 10 | 20 | 30 | 40 | 70.
#    Quartile als Mediane der Hälften (bei ungeradem n ohne Median); Aufgaben ohne n = 5, 9, 13, 17, 21.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Lea befragt zwei Studierende genauer: Max kommt mit dem Bus, Sara mit dem Auto. Beide haben an fünf Abenden ihre Anfahrtszeit in Minuten notiert:

| | Mo | Di | Mi | Do | Fr |
| Max | 23 | 17 | 21 | 19 | 20 |
| Sara | 32 | 8 | 24 | 16 | 20 |

Beide sagen: „Ich brauche im Mittel 20 Minuten.“ Das stimmt, denn 100 : 5 = 20. **Wer kann sich besser darauf verlassen, nach 20 Minuten da zu sein?**

[[Klick]]

[[Bild zweistreuung]]

Max' Zeiten liegen dicht beim Mittel, Saras Zeiten **streuen** stark. Das Mittel allein zeigt diesen Unterschied nicht. Dafür gibt es **Streuungsmaße**:

| Streuungsmaß | misst |
| Spannweite | Abstand vom kleinsten zum größten Wert |
| Quartilsabstand | Breite der mittleren Hälfte der Werte |
| Standardabweichung | typische Abweichung vom Mittel |""")

T('Die Spannweite', """Max braucht mit dem Bus 23, 17, 21, 19 und 20 min, Sara mit dem Auto 32, 8, 24, 16 und 20 min. **Wie weit liegen die schnellste und die langsamste Fahrt auseinander?**

[[Klick]]

| | [[+]] kleinster Wert | [[++]] größter Wert | [[+]] Spannweite |
| Max | 17 min | 23 min | 6 min |
| Sara | 8 min | 32 min | 24 min |

[[Klick]]

> **Spannweite**
> ~ Spannweite = größter Wert − kleinster Wert

Bei Leas 20 Anfahrtszeiten ist die Spannweite 55 − 5 = 50 min.

Die Spannweite ist schnell berechnet, hängt aber nur von zwei Werten ab. Mit Leas Tippfehler 155 statt 55 aus dem [[Lernpfad: Mittelwert, Median und Modus]] wäre sie 150 min, obwohl sich sonst nichts geändert hat.""")

T('Die Quartile', """Leas 20 Anfahrtszeiten, geordnet, in Minuten: 5, 8, 12, 14, 15, 15, 18, 20, 22, 24, 25, 25, 27, 28, 30, 32, 35, 42, 48, 55.

**Bis zu welcher Zeit ist das schnellste Viertel von Leas 20 Befragten in der Schule?**

[[Klick]]

[[Bild quartile]]

Der Median teilt die geordnete Liste in eine untere und eine obere Hälfte mit je 10 Werten. Teilt man jede Hälfte noch einmal bei ihrem Median, entstehen vier Teile mit je 5 Werten:

| Kennzahl | Berechnung | [[+]] bei Lea |
| unteres Quartil q₁ | Median der unteren Hälfte | 15 min |
| Median | Mitte der ganzen Liste | 24,5 min |
| oberes Quartil q₃ | Median der oberen Hälfte | 31 min |

[[Klick]]

Mindestens ein Viertel der Befragten ist also nach höchstens 15 min in der Schule. Zwischen q₁ und q₃ liegt die mittlere Hälfte der Werte. Dieser Bereich heißt **Quartilsabstand**, bei Lea ist er

~ 31 − 15 = 16 min

Bei einer ungeraden Anzahl gehört der Median zu keiner Hälfte. Beispiel mit 7 Werten: 3, 5, 6, **8**, 10, 11, 15. Der Median ist 8. Die untere Hälfte 3, 5, 6 hat den Median q₁ = 5, die obere Hälfte 10, 11, 15 den Median q₃ = 11.

> **Quartile:** q₁ ist der Median der unteren Hälfte, q₃ der Median der oberen Hälfte der geordneten Liste. Bei ungerader Anzahl gehört der Median zu keiner Hälfte.
> ~ Quartilsabstand = q₃ − q₁
> Im Bereich von q₁ bis q₃ liegt die mittlere Hälfte der Werte.""")

T('Der Boxplot', """Leas 20 Anfahrtszeiten: kleinster Wert 5 min, q₁ = 15 min, Median 24,5 min, q₃ = 31 min, größter Wert 55 min. **Wie kann Lea ihre 20 Anfahrtszeiten mit nur diesen fünf Zahlen zeichnen?**

[[Klick]]

[[Animation boxplot]]

Über einer Zahlengeraden zeichnet sie eine **Box** von q₁ bis q₃ mit einem Strich beim Median. Zwei **Antennen** (auch Whisker) führen zum kleinsten und zum größten Wert. Das ist ein **Boxplot**, auf Deutsch Kastenschaubild.

> **Boxplot lesen**
> | Teil | Bedeutung |
> | Box | mittlere Hälfte der Werte |
> | Strich in der Box | Median |
> | Länge der Box | Quartilsabstand |
> | ganze Länge | Spannweite |
> | jeder der vier Teile | etwa ein Viertel der Werte |""")

A('Übung 1: Quartile und Boxplot', ['m5-sb-quartile', 'm5-sb-ungerade', 'm5-sb-boxlesen'])

T('Boxplots vergleichen', """Im Jänner fragt Lea dieselben 20 Studierenden noch einmal. Es liegt Schnee. **Was hat sich bei der Anfahrt verändert?**

[[Klick]]

[[Bild boxvergleich]]

| Kennzahl | [[+]] Herbst | [[++]] Winter |
| Median | 24,5 min | 30 min |
| Quartilsabstand | 16 min | 20 min |
| Spannweite | 50 min | 60 min |

[[Klick]]

Im Winter dauert die Anfahrt typischerweise länger, und die Zeiten streuen stärker. Im Herbst war etwa ein Viertel nach höchstens 15 min da, im Winter erst nach 20 min.

> **Was man am Boxplot ablesen kann**
> | ablesbar | nicht ablesbar |
> | Median, Quartile, kleinster und größter Wert | die einzelnen Werte |
> | Quartilsabstand und Spannweite | die Anzahl der Werte |
> | Bereiche mit je etwa einem Viertel der Werte | das arithmetische Mittel |

**Vorsicht:** Ein längerer Teil des Boxplots enthält nicht mehr Werte. Die Werte liegen dort nur weiter auseinander.""")

T('Varianz und Standardabweichung', """Max braucht mit dem Bus 23, 17, 21, 19 und 20 min, im Mittel 20 min. **Wie weit liegen seine Zeiten im Mittel von den 20 Minuten entfernt?**

[[Klick]]

| Zeit xᵢ | [[+]] Abweichung xᵢ − x̄ | [[++]] Quadrat (xᵢ − x̄)² |
| 23 | 3 | 9 |
| 17 | −3 | 9 |
| 21 | 1 | 1 |
| 19 | −1 | 1 |
| 20 | 0 | 0 |
| Summe | 0 | 20 |

[[Klick]]

Die Abweichungen vom Mittel ergeben zusammen immer 0. Darum quadriert man sie zuerst. Das Mittel dieser **Abweichungsquadrate** heißt **empirische Varianz** s²:

~ s² = [[3² + (−3)² + 1² + (−1)² + 0² | 5]]
~ = [[20 | 5]] = 4

Durch das Quadrieren hat s² die Einheit min². Die Wurzel daraus ist die **empirische Standardabweichung** s = √4 = 2 min, wieder in Minuten. Bei Sara ist s² = 320 : 5 = 64 und s = 8 min, viermal so viel wie bei Max.

> **Empirische Varianz und empirische Standardabweichung** von n Werten x₁, …, xₙ mit dem Mittel x̄
> ~ s² = [[(x₁ − x̄)² + … + (xₙ − x̄)² | n]]
> ~ s = √(s²)

In der Formelsammlung steht die Summe kurz mit dem Summenzeichen: s² = [[1 | n]] · Σ (xᵢ − x̄)².

**Mit Technologie:** Rechner zeigen zwei Standardabweichungen. Wir verwenden die mit Division durch n. Die andere dividiert durch n − 1 (Formelsammlung: sₙ₋₁). Man nimmt sie, wenn man aus einer Stichprobe auf eine größere Gruppe schließen will.

| Programm | Division durch n | Division durch n − 1 |
| GeoGebra | Standardabweichung | Stichproben­standard­abweichung |
| TI-Nspire | σx | sx |
| ClassPad II | σx | sx |""")

T('Werte verschieben und strecken', """Max' Bus fährt eine Umleitung. Jede Fahrt dauert genau 5 min länger: 28, 22, 26, 24, 25. **Was passiert mit dem Mittel und mit der Standardabweichung?**

[[Klick]]

[[Bild verschieben]]

Das Mittel steigt um 5 auf 25 min. Die Abweichungen vom Mittel bleiben 3, −3, 1, −1 und 0, also bleibt s = 2 min. Alle Werte rücken gemeinsam, die Streuung ändert sich nicht.

Bei Glatteis braucht Sara für jede Fahrt doppelt so lang: 64, 16, 48, 32, 40. Jetzt verdoppeln sich das Mittel (40 min) und alle Abweichungen, also auch s = 16 min. Die Varianz wird viermal so groß: 256 = 4 · 64.

> **Alle Werte verändern** (k > 0)
> | Änderung | x̄ | s | s² |
> | alle Werte + c | + c | gleich | gleich |
> | alle Werte · k | · k | · k | · k² |""")

A('Übung 2: Streuung berechnen und vergleichen', ['m5-sb-varianz', 'm5-sb-buchst', 'm5-sb-vergleich'])

T('Das Wichtigste auf einen Blick', """| Begriff | Bedeutung und Beispiel |
| Spannweite | größter − kleinster Wert, z. B. 55 − 5 = 50 |
| Quartile q₁, q₃ | Mediane der unteren und oberen Hälfte, z. B. 15 und 31 |
| Quartilsabstand | q₃ − q₁, Breite der mittleren Hälfte, z. B. 16 |
| Boxplot | Box von q₁ bis q₃, Strich beim Median, Antennen bis zum kleinsten und größten Wert |
| empirische Varianz s² | Mittel der Abweichungs­quadrate, z. B. Max: 20 : 5 = 4 |
| empirische Standard­abweichung s | √(s²), in der Einheit der Daten, z. B. Max: 2 min |
| alle Werte + c | s bleibt gleich |
| alle Werte · k | s wird k-mal so groß |

Die Formeln aus der Formelsammlung:

~ s² = [[(x₁ − x̄)² + … + (xₙ − x̄)² | n]]
~ s = √(s²)

**Typische Fehler:** Quartile aus der ungeordneten Liste bestimmen; bei ungerader Anzahl den Median in die Hälften nehmen; aus einer langen Antenne auf viele Werte schließen; die Abweichungen nicht quadrieren; bei der Standardabweichung die Wurzel vergessen.""")

A('Selbsttest', ['m5-sb-st-zuord', 'm5-sb-st-fehlt', 'm5-sb-st-kassen'])

PFADE.append({'id': 'v-m5-streuung', 'm': 5, 'v': 6, 'neu': 'Fassung 6: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 5: Bilder neben dem Text, n und n − 1 am Rechner kürzer erklärt, neue Aufgabe „Von Zahlen zu Buchstaben“ und neue Aufgabe zum Boxplot im Selbsttest. Fassung 4: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 3: Namen und Formeln wie in der Formelsammlung (empirische Varianz und Standardabweichung, sₙ₋₁), Bild zum Verschieben und Strecken. Fassung 2: Merkkasten zu den Quartilen allgemein, Leas Quartilsabstand und das Beispiel mit 7 Werten stehen davor. Fassung 1: Max mit dem Bus, Sara mit dem Auto, Leas Anfahrtszeiten im Herbst und im Winter.',
              'titel': 'Streuung und Boxplot',
              'beschr': 'Umfrage am Abendgymnasium: Spannweite, Quartile und Quartilsabstand, Boxplot zeichnen (Werkzeug) und vergleichen, '
                        'empirische Varianz und Standardabweichung, alle Werte verschieben oder strecken (WS 1.1, WS 1.3, WS 1.4). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 6  Vektoren im Raum (AG 3.1–3.3 im R³), Auftrag Johannes 26.12.2026, 16:02
#    Roter Faden: Spinne Lotti in der Ecke O ihres Zimmers (6 m × 5 m × 3 m), Fliege F = (4 | 4 | 2), Lampe L = (3 | 2 | 3).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Die Spinne Lotti wohnt in der hinteren linken Ecke ihres Zimmers, ganz unten am Boden. Mitten im Zimmer schwirrt eine Fliege. **Wie kann Lotti mit Zahlen genau angeben, wo die Fliege ist?**

[[Klick]]

[[Bild zimmer]]

In der Ebene genügen zwei Koordinaten. Im Raum braucht man eine dritte für die Höhe: Die Fliege ist 4 m vor Lottis Ecke, 4 m rechts davon und 2 m über dem Boden. Kurz geschrieben:

~ F = (4 | 4 | 2)

Alles, was du über Vektoren in der Ebene weißt, gilt auch im Raum, nur mit einer Koordinate mehr.""")

T('Punkte im Raum', """Lotti sitzt im **Ursprung** O = (0 | 0 | 0). Von dort gehen drei Achsen aus, jede steht normal auf die beiden anderen. **Welche Koordinate von F = (4 | 4 | 2) gehört zu welcher Richtung?**

[[Klick]]

[[Animation raum3d]]

| Achse | Richtung | [[+]] Koordinate von F |
| x-Achse | nach vorne | 4 |
| y-Achse | nach rechts | 4 |
| z-Achse | nach oben | 2 |

[[Klick]]

Direkt unter der Fliege liegt am Boden der Punkt G = (4 | 4 | 0). Am Boden ist die dritte Koordinate immer 0.

**Probier es aus:** Schick die Fliege mit den Schiebereglern zur Lampe L = (3 | 2 | 3) und in die Ecke (6 | 5 | 0). Dreh dann die Ansicht und schau, wo die drei Teilwege liegen.

> **Punkte im Raum**
> [[Bild mb3-punkt]]
> ~ P = (p₁ | p₂ | p₃)
> p₁ gehört zur x-Achse, p₂ zur y-Achse, p₃ zur z-Achse.""")

T('Vom Punkt zum Vektor', """Die Fliege fliegt von F = (4 | 4 | 2) geradlinig zur Lampe L = (3 | 2 | 3). **Welcher Vektor beschreibt diesen Flug?**

[[Klick]]

[[Bild zimmer-flug]]

Wie in der Ebene gilt Spitze minus Schaft:

~ [[→FL]] = L − F = [[vek 3 − 4; 2 − 4; 3 − 2]] = [[vek −1; −2; 1]]

Die Fliege fliegt also 1 m nach hinten, 2 m nach links und 1 m hinauf.

Umgekehrt kommt man vom Punkt F mit dem Vektor zum Punkt L:

~ F + [[→FL]] = [[vek 4 − 1; 4 − 2; 2 + 1]] = [[vek 3; 2; 3]]

> **Vektor zwischen zwei Punkten**
> [[Bild mb3-vektor]]
> ~ [[→AB]] = B − A (Spitze minus Schaft)
> ~ B = A + [[→AB]] (Punkt plus Vektor)""")

T('Wie lang ist der Faden?', """Bei der Lampe schwirren am Abend die meisten Fliegen. Lotti spannt darum einen Faden von ihrer Ecke O direkt zur Lampe L = (3 | 2 | 3). **Wie lang muss der Faden sein?**

[[Klick]]

[[Animation betrag3d]]

Zwei rechtwinkelige Dreiecke helfen: zuerst am Boden von O zum Punkt G = (3 | 2 | 0) unter der Lampe, dann von G senkrecht hinauf zu L. Der Knopf in der Animation zeigt die beiden Dreiecke nacheinander.

~ |[[→OG]]| = √(3² + 2²) = √13
~ |[[→OL]]| = √(13 + 3²) = √22 ≈ 4,69

[[Klick]]

In einem Schritt gerechnet:

~ |[[→OL]]| = √(3² + 2² + 3²) = √22 ≈ 4,69

Der Faden ist rund 4,7 m lang. Genauso erhält man, wie weit die Fliege von F zur Lampe fliegt:

~ |[[→FL]]| = √((−1)² + (−2)² + 1²) = √6 ≈ 2,45

> **Länge (Betrag) eines Vektors im Raum**
> [[Bild mb3-laenge]]
> ~ |[[→a]]| = √(a₁² + a₂² + a₃²)
> Der Abstand zweier Punkte A und B ist die Länge von [[→AB]].""")

A('Übung 1: Punkte, Vektoren, Länge', ['m5-v3-ecken', 'm5-v3-pfeil', 'm5-v3-laenge'])

T('Rechnen mit Vektoren', """Die Fliege kam in drei Teilwegen zur Stelle F: 4 m nach vorne, 4 m nach rechts, 2 m hinauf. **Was ergibt sich, wenn man die drei Vektoren aneinanderhängt?**

[[Klick]]

~ [[vek 4; 0; 0]] + [[vek 0; 4; 0]] + [[vek 0; 0; 2]] = [[vek 4; 4; 2]] = [[→OF]]

Man addiert Koordinate für Koordinate, wie in der Ebene. Der Umweg ist 4 + 4 + 2 = 10 m lang, der direkte Weg nur √(4² + 4² + 2²) = 6 m: **Vektoren darf man addieren, ihre Längen im Allgemeinen nicht.**

**Wo ist die Fliege, wenn sie den halben Weg von F = (4 | 4 | 2) zur Lampe L = (3 | 2 | 3) geschafft hat?**

[[Klick]]

Sie ist um die Hälfte von [[→FL]] weitergekommen:

~ M = F + [[1 | 2]] · [[→FL]]
~ = [[vek 4; 4; 2]] + [[1 | 2]] · [[vek −1; −2; 1]] = [[vek 3,5; 3; 2,5]]

Kürzer geht es mit dem Mittelwert der Koordinaten:

~ M = [[F + L | 2]] = [[1 | 2]] · (F + L)
~ = [[1 | 2]] · [[vek 7; 6; 5]] = [[vek 3,5; 3; 2,5]]

> **Rechnen mit Vektoren im Raum**
> Man rechnet Koordinate für Koordinate:
> ~ [[vek a₁; a₂; a₃]] + [[vek b₁; b₂; b₃]] = [[vek a₁ + b₁; a₂ + b₂; a₃ + b₃]]
> ~ r · [[vek a₁; a₂; a₃]] = [[vek r · a₁; r · a₂; r · a₃]]
> Mittelpunkt der Strecke AB:
> ~ M = [[A + B | 2]] = [[1 | 2]] · (A + B)""")

T('Der Spat', """Ein schiefer Quader, bei dem alle sechs Seitenflächen Parallelogramme sind, heißt **Spat** oder **Parallelepiped**. Er ist durch die drei Kanten [[→a]], [[→b]] und [[→c]] an einer Ecke A festgelegt. **Wie kommt man mit diesen Kanten von A zur gegenüberliegenden Ecke G?**

[[Klick]]

[[Animation spat]]

Gegenüberliegende Kanten sind gleich lang und parallel, sie gehören also zum selben Vektor, zum Beispiel [[→DC]] = [[→EF]] = [[→HG]] = [[→a]]. Geht man eine Kante gegen die Richtung ihres Vektors, zählt sie mit Minus.

| Weg | [[+]] Vektor |
| A nach C | [[→AC]] = [[→a]] + [[→b]] |
| A nach G | [[→AG]] = [[→a]] + [[→b]] + [[→c]] |
| H nach F | [[→HF]] = [[→a]] − [[→b]] |
| E nach C | [[→EC]] = [[→a]] + [[→b]] − [[→c]] |

[[Klick]]

**Mit Koordinaten:** Für A = (3 | 0 | 0), [[→a]] = [[vek 0; 5; 0]], [[→b]] = [[vek −3; 1; 0]] und [[→c]] = [[vek −1; 1; 3]] ist

~ G = A + [[→a]] + [[→b]] + [[→c]]
~ = [[vek 3 + 0 − 3 − 1; 0 + 5 + 1 + 1; 0 + 0 + 0 + 3]] = [[vek −1; 7; 3]]

> **Spat (Parallelepiped)**
> [[Bild mb3-spat]]
> Gegenüberliegende Kanten gehören zum selben Vektor. Den Vektor zwischen zwei Ecken erhält man über einen Weg entlang der Kanten: in Richtung des Vektors mit Plus, gegen seine Richtung mit Minus.""")

T('Parallel oder normal?', """Gegeben sind [[→a]] = [[vek 2; −1; 2]], [[→b]] = [[vek −4; 2; −4]] und [[→c]] = [[vek 1; 4; 1]]. **Welcher Vektor ist parallel zu [[→a]], welcher steht normal auf [[→a]]?**

[[Klick]]

~ [[→b]] = [[vek −4; 2; −4]] = −2 · [[vek 2; −1; 2]] = −2 · [[→a]]

[[→b]] ist ein Vielfaches von [[→a]], also parallel: doppelt so lang, in die Gegenrichtung. Mit dem Parallelzeichen schreibt man kurz [[→b]] ∥ [[→a]].

~ [[→a]] · [[→c]] = [[vek 2; −1; 2]] · [[vek 1; 4; 1]] = 2 · 1 + (−1) · 4 + 2 · 1 = 0

Das Skalarprodukt ist 0, also steht [[→c]] normal auf [[→a]], kurz [[→c]] ⊥ [[→a]].

[[Klick]]

**Neu im Raum:** Auch [[vek 1; 2; 0]] und [[vek 0; 2; 1]] stehen normal auf [[→a]], denn 2 − 2 + 0 = 0 und 0 − 2 + 2 = 0. Sie sind aber nicht parallel zueinander. Zu einem Vektor gibt es im Raum unendlich viele Richtungen, die normal darauf stehen.

> **Parallel und normal im Raum**
> [[Bild mb3-parnormal]]
> [[→a]] und [[→b]] sind parallel, wenn [[→b]] ein Vielfaches von [[→a]] ist:
> ~ [[→b]] = r · [[→a]]
> [[→a]] und [[→b]] stehen normal aufeinander, wenn ihr Skalarprodukt 0 ist:
> ~ [[→a]] · [[→b]] = a₁ · b₁ + a₂ · b₂ + a₃ · b₃ = 0""")

A('Übung 2: Rechnen, Spat, Mittelpunkt, normal', ['m5-v3-rechnen', 'm5-v3-wege', 'm5-v3-mitte', 'm5-v3-normal', 'm5-v3-buchst'])

T('Das Wichtigste auf einen Blick', """| Begriff | Bedeutung und Beispiel |
| Punkt | drei Koordinaten, z. B. F = (4 | 4 | 2) |
| Vektor zwischen zwei Punkten | [[→AB]] = B − A, z. B. [[→FL]] = [[vek −1; −2; 1]] |
| Länge | |[[→a]]| = √(a₁² + a₂² + a₃²), z. B. √(4² + 4² + 2²) = 6 |
| Rechnen | Koordinate für Koordinate |
| Mittelpunkt | M = [[A + B | 2]] = [[1 | 2]] · (A + B) |
| Spat | Weg über Kanten, gegen die Richtung mit Minus |
| parallel | [[→b]] = r · [[→a]] |
| normal | [[→a]] · [[→b]] = 0 |

**Typische Fehler:** bei der Länge die Koordinaten addieren (4 + 4 + 2 = 10 statt 6); (−1)² = −1 rechnen; Spitze und Schaft vertauschen; beim Spat das Minus gegen die Richtung des Vektors vergessen; beim Skalarprodukt die dritte Koordinate vergessen.""")

A('Selbsttest', ['m5-v3-st-2aus5', 'm5-v3-st-param', 'm5-v3-st-maibaum'])

_V3_FERTIG = True  # 26.12., 20 Uhr freigeschaltet (nach M3, Reihenfolge laut Johannes „passt alles“)
if _V3_FERTIG:
  PFADE.append({'id': 'v-m5-vektoren3d', 'm': 5, 'v': 7, 'neu': 'Fassung 7: In den Bildern vom Zimmer sind Punkte und Achsenzahlen deutlich zu sehen, der Mittelpunkt steht als Bruch da. Fassung 6: Punkte und Vektoren gibst du in mathematischer Schreibweise ein. Bilder neben dem Text, kürzere Texte, Parallelzeichen ∥, neue Aufgaben „Wege im Spat“, „Von Zahlen zu Buchstaben“ und „Länge gegeben“. Fassung 5: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 4: Merkboxen mit allgemeiner Skizze, „Vektor“ statt „Pfeil“, ohne „Ortsvektor“, Selbsttest-Tabelle am Handy schmäler. Fassung 3: Verweis auf den umbenannten M4-Lernpfad „Punkte und Vektoren“, Eingaben als Spaltenvektor bzw. Punkt. Fassung 2: Punkte in Rechnungen als Spaltenvektor. Fassung 1: Spinne Lotti in ihrem Zimmer mit Fliege und Lampe, schiefes Regal als Spat, drehbare 3D-Animationen.',
              'titel': 'Vektoren im Raum',
              'beschr': 'Lottis Zimmer: Punkte mit drei Koordinaten, Spitze minus Schaft, Länge eines Vektors, Rechnen und Mittelpunkt, '
                        'Spat (Parallelepiped), parallel und normal im Raum (AG 3.1, AG 3.2, AG 3.3). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 7  Geraden im Raum (AG 3.4 im R³), Auftrag Johannes 26.12.2026, 16:02
#    Roter Faden: Paketdrohnen über einem Ort am Land. Drohne A: X = (10 | 0 | 0) + t · (2; 6; 3), t in s, Angaben in m.
#    Kran K = (28 | 54 | 27) liegt auf der Bahn (t = 9), Storchennest N = (20 | 30 | 12) nicht (3 m darunter).
#    B: X = (5 | 45 | 20) + t · (3; −3; 0) windschief zu A (5 m darüber), C: X = (50 | 24 | 0) + t · (−3; 3; 3) trifft A nach 8 s in S = (26 | 48 | 24).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """In einem Ort am Land werden Pakete mit Drohnen zugestellt. Die Drohne A startet im Punkt P = (10 | 0 | 0) und fliegt geradlinig: Jede Sekunde kommt sie 2 m nach vorne, 6 m nach rechts und 3 m höher. **Wo ist sie nach 5 Sekunden?**

[[Klick]]

In 5 Sekunden kommt sie 5-mal so weit:

~ X = [[vek 10; 0; 0]] + 5 · [[vek 2; 6; 3]] = [[vek 20; 30; 15]]

In diesem Lernpfad prüfst du, ob die Drohne in einen Baukran fliegt und ob zwei Drohnen zusammenstoßen können.""")

T('Die Parameterdarstellung im Raum', """Wie in der Ebene beschreibt man die Bahn mit einem Punkt und einem Richtungsvektor. Die Drohne A startet in P = (10 | 0 | 0) und kommt jede Sekunde um [[vek 2; 6; 3]] weiter (in m). **Wo ist die Drohne nach t Sekunden?**

[[Klick]]

[[Animation drohne3d]]

Für jedes t gilt:

~ g: X = [[vek 10; 0; 0]] + t · [[vek 2; 6; 3]]

| t in s | [[+]] Ort X der Drohne |
| 0 | (10 | 0 | 0) |
| 1 | (12 | 6 | 3) |
| 5 | (20 | 30 | 15) |
| 10 | (30 | 60 | 30) |

[[Klick]]

Setzt man für t alle reellen Zahlen ein, auch negative und Kommazahlen, erhält man alle Punkte der Geraden g.

> **Parameterdarstellung einer Geraden im Raum**
> [[Bild mb3-param]]
> ~ g: X = P + t · [[→r]] mit t ∈ ℝ
> P ist ein Punkt der Geraden, [[→r]] ein Richtungsvektor, t heißt Parameter.""")

T('Gerade durch zwei Punkte', """Eine Drohne soll von der Startrampe P = (10 | 0 | 0) geradlinig zu einem Balkon in Q = (16 | 18 | 9) fliegen. **Wie lautet eine Gleichung der Geraden durch P und Q?**

[[Klick]]

Als Richtungsvektor nimmt man [[→PQ]]. Hier geht es nur um die Gerade, darum darf man ihn kürzen (bei Bewegungsaufgaben nicht):

~ [[→PQ]] = Q − P = [[vek 6; 18; 9]] ∥ [[vek 2; 6; 3]]
~ g: X = [[vek 10; 0; 0]] + t · [[vek 2; 6; 3]]

Das ist genau die Bahn der Drohne A. Auch der Punkt Q oder ein anderes Vielfaches des Richtungsvektors passt, zum Beispiel:

~ g: X = [[vek 16; 18; 9]] + t · [[vek −4; −12; −6]]

**Neu im Raum:** Eine Gleichung ohne Parameter wie a · x + b · y = c gibt es für Geraden im Raum nicht.

> **Gerade durch zwei Punkte A und B**
> [[Bild mb3-zweipunkte]]
> ~ g: X = A + t · [[→AB]]
> Für 0 ≤ t ≤ 1 erhält man die Strecke AB.""")

T('Bewegungen im Raum', """Die Drohne A fliegt auf g: X = [[vek 10; 0; 0]] + t · [[vek 2; 6; 3]], t in Sekunden, Angaben in m. **Wie schnell fliegt sie, und wann ist sie 30 m hoch?**

[[Klick]]

Der Richtungsvektor sagt, wie weit die Drohne in einer Sekunde kommt. Er heißt darum **Geschwindigkeitsvektor**, seine Länge entspricht der Geschwindigkeit:

~ √(2² + 6² + 3²) = √49 = 7

Die Drohne fliegt mit 7 m/s.

[[Klick]]

Die Höhe steht in der 3. Koordinate: 0 + 3t.

~ 3t = 30 | : 3
~ t = 10

Nach 10 Sekunden ist die Drohne 30 m hoch. Ist die 3. Koordinate des Geschwindigkeitsvektors positiv, steigt sie, ist sie negativ, sinkt sie, und bei 0 fliegt sie waagrecht.

> **Bewegung auf einer Geraden**
> Wird t in Zeiteinheiten gemessen, dann ist P der Ort zur Zeit t = 0 und der Richtungsvektor der **Geschwindigkeitsvektor** [[→v]]:
> ~ X = P + t · [[→v]]
> ~ Geschwindigkeit = |[[→v]]|
> Den Geschwindigkeitsvektor nicht kürzen, sonst stimmen Zeit und Geschwindigkeit nicht mehr.""")

A('Übung 1: Punkte, Geraden und Bewegungen', ['m5-g3-punkte', 'm5-g3-zwei', 'm5-g3-landung', 'm5-g3-buchst'])

T('Liegt der Punkt auf der Geraden?', """Auf einer Baustelle steht ein Kran, seine Spitze ist in K = (28 | 54 | 27). Auf dem Kirchturm ist ein Storchennest in N = (20 | 30 | 12). Die Drohne A fliegt auf g: X = [[vek 10; 0; 0]] + t · [[vek 2; 6; 3]]. **Fliegt sie in den Kran oder ins Nest?**

[[Klick]]

[[Bild drohnekran]]

Man setzt den Punkt für X ein. Das ergibt drei Gleichungen, eine für jede Koordinate.

**Kran K:**

~ I: 28 = 10 + 2t, also t = 9
~ II: 54 = 6t, also t = 9
~ III: 27 = 3t, also t = 9

Dreimal dasselbe t: K liegt auf der Bahn. Nach 9 Sekunden fliegt die Drohne genau in die Kranspitze!

[[Klick]]

**Nest N:**

~ I: 20 = 10 + 2t, also t = 5
~ II: 30 = 6t, also t = 5
~ III: 12 = 3t, also t = 4

Verschiedene t: N liegt nicht auf der Bahn. Nach 5 Sekunden ist die Drohne in (20 | 30 | 15), also 3 m über dem Nest.

> **Liegt ein Punkt auf einer Geraden?**
> Den Punkt für X einsetzen und t aus jeder der drei Gleichungen berechnen. Ergibt sich dreimal dasselbe t, liegt der Punkt auf der Geraden, sonst nicht.""")

T('Wie können zwei Geraden liegen?', """In der Ebene schneiden zwei Geraden einander, oder sie sind parallel und verschieden, oder sie sind ident. **Gibt es im Raum noch eine weitere Möglichkeit?**

[[Klick]]

[[Bild lagen3d]]

Ja: Zwei Geraden können aneinander vorbeigehen, ohne parallel zu sein, wie eine Straße und eine Brücke, die darüber führt. Solche Geraden heißen **windschief**.

**Beispiel:** Gegeben sind g: X = [[vek 1; 2; 0]] + t · [[vek 2; 1; 3]] und h: X = [[vek 5; 4; 6]] + s · [[vek −4; −2; −6]]. **Wie liegen g und h zueinander?**

[[Klick]]

Die Richtungsvektoren sind parallel:

~ [[vek −4; −2; −6]] ∥ [[vek 2; 1; 3]]

[[Bild lage-pq]]

Liegt der bekannte Punkt Q = (5 | 4 | 6) von h auch auf g, so sind die Geraden **ident**, andernfalls **parallel und verschieden**. Man setzt ihn in g ein:

~ I: 5 = 1 + 2t, also t = 2
~ II: 4 = 2 + t, also t = 2
~ III: 6 = 3t, also t = 2

Dreimal dasselbe t: Q liegt auf g, die Geraden sind **ident**.

> **Lage zweier Geraden im Raum**
> | Lage | Richtungen | gemeinsam |
> | ident | parallel | alle Punkte |
> | parallel und verschieden | parallel | kein Punkt |
> | schneidend | nicht parallel | ein Punkt |
> | windschief | nicht parallel | kein Punkt |""")

T('Schneiden oder windschief?', """Drohne A fliegt auf der Geraden g. Gleichzeitig starten zwei weitere Drohnen, B vom Dach einer Lagerhalle (Gerade h), C von einem Feld (Gerade i):

~ g: X = [[vek 10; 0; 0]] + t · [[vek 2; 6; 3]]
~ h: X = [[vek 5; 45; 20]] + t · [[vek 3; −3; 0]]
~ i: X = [[vek 50; 24; 0]] + t · [[vek −3; 3; 3]]

Keine zwei Richtungsvektoren sind parallel. **Schneiden h und i die Gerade g?**

[[Klick]]

[[Animation zweidrohnen]]

**g und h:** Man setzt die beiden Geraden gleich. Dabei bekommt die zweite einen eigenen Parameter s:

~ I: 10 + 2t = 5 + 3s
~ II: 6t = 45 − 3s
~ III: 3t = 20

Drei Gleichungen, aber nur zwei Unbekannte: Aus I und II berechnet man t und s, III dient zur Kontrolle.

~ I: 10 + 2t = 5 + 3s
~ II: 6t = 45 − 3s
~ I + II: 10 + 8t = 50 | − 10
~ 8t = 40 | : 8
~ t = 5

t = 5 in II einsetzen:

~ 6 · 5 = 45 − 3s | − 45
~ −15 = −3s | : (−3)
~ 5 = s

Kontrolle, t = 5 und s = 5 in III einsetzen:

~ III: 3 · 5 = 15 ≠ 20

Die dritte Gleichung stimmt nicht. g und h haben keinen gemeinsamen Punkt, sie sind **windschief**. Aus der **Vogelperspektive** (genau von oben) sieht es aus, als würden sie sich kreuzen: Dort ist g aber 15 m hoch und h 20 m.

[[Klick]]

**g und i:**

~ I: 10 + 2t = 50 − 3s
~ II: 6t = 24 + 3s
~ III: 3t = 3s

Wieder berechnet man t und s aus I und II:

~ I + II: 10 + 8t = 74, also t = 8
~ II: 6 · 8 = 24 + 3s, also s = 8

Kontrolle in III: 3 · 8 = 3 · 8 ✓. Alle drei Gleichungen stimmen, g und i schneiden einander:

~ S = [[vek 10; 0; 0]] + 8 · [[vek 2; 6; 3]] = [[vek 26; 48; 24]]

Hier messen t und s dieselbe Zeit, und es ist t = s: Beide Drohnen sind nach 8 Sekunden in S und stoßen zusammen! Bei t ≠ s kämen sie zu verschiedenen Zeiten an diese Stelle.

**Mit Technologie** bekommst du t = 8 und s = 8:
• **GeoGebra (CAS):** Löse({10 + 2t = 50 − 3s, 6t = 24 + 3s, 3t = 3s}, {t, s})
• **TI-Nspire CAS:** solve({10 + 2t = 50 − 3s, 6t = 24 + 3s, 3t = 3s}, {t, s})
• **ClassPad II:** solve({10 + 2t = 50 − 3s, 6t = 24 + 3s}, {t, s}), dann die dritte Gleichung prüfen

Bei windschiefen Geraden gibt es keine Lösung: [[GeoGebra: GeoGebra zeigt { }.]] [[TI-Nspire: Der TI-Nspire zeigt „false“.]] [[ClassPad: Am ClassPad passt die Lösung nicht in die dritte Gleichung.]]

> **Schnittpunkt zweier Geraden im Raum**
> Die Geraden mit verschiedenen Parametern t und s gleichsetzen. Aus zwei Gleichungen t und s berechnen, dann beide in die dritte einsetzen (Kontrolle).
> Stimmt die dritte Gleichung, setzt man t in die erste Gerade ein und erhält den Schnittpunkt. Stimmt sie nicht, sind die Geraden windschief.""")

T('Parameter bestimmen', """Bei der Matura ist in den Gleichungen oft eine Zahl gesucht. Gegeben sind

~ g: X = [[vek 1; 0; 3]] + t · [[vek 1; 2; −1]]
~ h: X = [[vek 2; 2; c]] + s · [[vek 3; b; −3]]

**Für welches b sind g und h parallel? Und für welches c sind sie dann ident?**

[[Klick]]

**Parallel:** Nach dem Parallelitätskriterium ist ein Richtungsvektor ein Vielfaches des anderen:

~ [[vek 3; b; −3]] = r · [[vek 1; 2; −1]]

~ I: 3 = r · 1, also r = 3
~ II: b = r · 2 = 3 · 2 = 6
~ III: −3 = r · (−1) = 3 · (−1) ✓

Mit r = 3 passt auch die dritte Gleichung. Für b = 6 sind g und h parallel.

[[Klick]]

**Ident:** Zusätzlich muss der Punkt (2 | 2 | c) auf g liegen.

~ I: 2 = 1 + t, also t = 1
~ II: 2 = 2t, also t = 1
~ III: c = 3 − t = 3 − 1 = 2

Für b = 6 und c = 2 sind die Geraden ident, für b = 6 und jedes andere c parallel und verschieden.

**Für welches b stehen die Richtungsvektoren normal aufeinander?**

[[Klick]]

Das Skalarprodukt muss 0 sein:

~ [[vek 1; 2; −1]] · [[vek 3; b; −3]] = 0
~ 1 · 3 + 2 · b + (−1) · (−3) = 0
~ 2b + 6 = 0 | − 6
~ 2b = −6 | : 2
~ b = −3""")

A('Übung 2: Punkt und Gerade, Schnittpunkt, Parameter', ['m5-g3-liegt', 'm5-g3-schnitt', 'm5-g3-windschief', 'm5-g3-ident'])

T('Das Wichtigste auf einen Blick', """| Begriff | Bedeutung |
| Parameter­darstellung | X = P + t · [[→r]] |
| Gerade durch A und B | X = A + t · [[→AB]] |
| Strecke AB | dazu 0 ≤ t ≤ 1 |
| Bewegung | t Zeit, |[[→v]]| Geschwindigkeit |
| Punkt auf der Geraden? | einsetzen, dreimal dasselbe t |
| ident oder verschieden? | Punkt einsetzen |
| schneidend oder windschief? | gleichsetzen (t und s), mit der 3. Gleichung prüfen |
| Zusammenstoß | selber Ort, selbe Zeit (t = s) |

**Typische Fehler:** bei beiden Geraden denselben Parameter verwenden; nur zwei der drei Gleichungen prüfen; den Geschwindigkeitsvektor kürzen; Schnittpunkt und Zusammenstoß verwechseln; bei parallelen Richtungsvektoren vergessen zu prüfen, ob die Geraden ident sind.""")

A('Selbsttest', ['m5-g3-st-2aus5', 'm5-g3-st-param', 'm5-g3-st-berg'])

PFADE.append({'id': 'v-m5-geraden3d', 'm': 5, 'v': 8, 'neu': 'Fassung 8: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 7: Der TI-Nspire-Befehl für das Gleichungssystem steht mit geschwungenen Klammern. Fassung 6: Punkte und Vektoren gibst du in mathematischer Schreibweise ein. Gleichungen genau untereinander, neuer Schritt „Parameter bestimmen“ mit Aufgaben dazu, Bilder neben dem Text, „Von Zahlen zu Buchstaben“. Fassung 5: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 4: Geschwindigkeit in eigener Zeile, bei „Liegt der Punkt auf g?“ und „Schneiden sie einander?“ beantwortest du zum Schluss die Frage. Fassung 3: Merkboxen mit allgemeiner Skizze. Fassung 2: Punkte in Rechnungen als Spaltenvektor, Merkbox zum Geschwindigkeitsvektor mit der Bedingung „t in Zeiteinheiten“. Fassung 1: Paketdrohnen über einem Ort, Kran und Storchennest, windschiefe Bahnen und ein Zusammenstoß als Animation.',
              'titel': 'Geraden im Raum',
              'beschr': 'Paketdrohnen: Parameterdarstellung, Gerade durch zwei Punkte, Bewegungen mit Geschwindigkeitsvektor, Punkt auf der Geraden, '
                        'Lage zweier Geraden (ident, parallel und verschieden, schneidend, windschief), Schnittpunkt und Parameter bestimmen (AG 3.4). Etwa 50 Minuten.',
              'schritte': _s})

# Aufgabenpakete (Hausübung für etwa eine Woche), Regel vom 25.12.: jeder Lernpfad bekommt ein Paket
PKV_M5 = 2
PKNEU_M5 = 'Fassung 2: drei klassische Trainingsaufgaben wie im Schulbuch dazu (Serien und Textaufgaben, Johannes 26.12.: bis M5 klassische Schularbeiten). Fassung 1: Hausübung für etwa eine Woche, ein, zwei leichte Aufgaben, dann Typ 1 und Typ 2 auf Maturaniveau.'
# eigene Fassung einzelner Pakete (Kurzname: (Fassung, Text))
PKV_EIGEN = {'daten': (4, 'Fassung 4: Die Textaufgabe „Notenspiegel“ hat einen neuen Zusammenhang (Bibliothek), weil es schon eine zweite Aufgabe mit fast denselben Zahlen gibt. „Winkel mit Parametern“ steht nur mehr in der Aufgabenbank. Fassung 3: Aufgabe „Vom Winkel zur Anzahl“ dazu. ' + PKNEU_M5), 'vektoren3d': (5, 'Fassung 5: Mittelpunkt als Bruch geschrieben. Fassung 4: Punkte und Vektoren gibst du in mathematischer Schreibweise ein. Fassung 3: „Vektor“ statt „Pfeil“ in der ersten Aufgabe. ' + PKNEU_M5), 'mehrstufig': (4, 'Fassung 4: „Bus und Zug“ hat neue Zahlen. Fassung 3: drei klassische Trainingsaufgaben dazu (Baum mit Zurücklegen, ohne Zurücklegen, Bus und Zug). Fassung 2: Urnen-Aufgabe mit drei Farben (blau und grün zu „nicht rot“ zusammenfassen). ' + PKNEU_M5),
             'geraden3d': (3, 'Fassung 3: Vektoren gibst du in mathematischer Schreibweise ein. Fassung 2: Bei „Liegt R auf g?“ beantwortest du zum Schluss die Frage. Fassung 1: Hausübung für etwa eine Woche mit leichten Aufgaben, klassischen Trainingsaufgaben, Typ 1 und Typ 2.'),
             'grundbegriffe': (4, 'Fassung 4: Flaschendeckel statt Reißnagel. Fassung 3: drei klassische Trainingsaufgaben dazu (Würfel, Karten, Wurfversuch). Fassung 2: In den Lösungswegen stehen die Ereignisse als Menge, z. B. A₅ = {(1, 4), (2, 3), (3, 2), (4, 1)}. ' + PKNEU_M5)}
_PK_LISTE = [
  ('grundbegriffe', 'Grundbegriffe der Wahrscheinlichkeit',
   'Hausübung für etwa eine Woche: zwei leichte Aufgaben zum Einstieg, drei klassische Trainingsaufgaben (Serien und Textaufgabe), dann Typ 1 und eine Typ-2-Aufgabe auf Maturaniveau, auch mit Parameter und relativer Häufigkeit.',
   ['m5-pk-gb-grundraum', 'm5-pk-gb-tombola', 'm5-pk-gb-k1', 'm5-pk-gb-k2', 'm5-pk-gb-k3', 'm5-pk-gb-2aus5', 'm5-pk-gb-zuord', 'm5-pk-gb-luecke', 'm5-pk-gb-becher', 'm5-pk-gb-param', 'm5-pk-gb-t2']),
  ('mehrstufig', 'Mehrstufige Zufallsexperimente',
   'Hausübung für etwa eine Woche: zwei leichte Aufgaben zum Einstieg, drei klassische Trainingsaufgaben (Serien und Textaufgabe), dann Typ 1 mit Parametern, Gegenereignis und ohne Zurücklegen und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m5-pk-mz-muenze', 'm5-pk-mz-urne', 'm5-pk-mz-k1', 'm5-pk-mz-k2', 'm5-pk-mz-k3b', 'm5-pk-mz-zuord', 'm5-pk-mz-2aus5', 'm5-pk-mz-luecke', 'm5-pk-mz-quiz', 'm5-pk-mz-param', 'm5-pk-mz-t2']),
  ('daten', 'Daten darstellen',
   'Hausübung für etwa eine Woche: drei leichte Aufgaben zum Einstieg, drei klassische Trainingsaufgaben (Serien und Textaufgabe), dann Typ 1 zu Merkmalstypen, Diagrammen und Histogramm und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m5-pk-st-urliste', 'm5-pk-st-prozent', 'm5-st-kreis', 'm5-pk-st-k1', 'm5-pk-st-k2', 'm5-pk-st-k3b', 'm5-pk-st-zuord', 'm5-pk-st-2aus5', 'm5-pk-st-luecke', 'm5-pk-st-hoehe', 'm5-pk-st-t2']),
  ('zentral', 'Mittelwert, Median und Modus',
   'Hausübung für etwa eine Woche: zwei leichte Rechenaufgaben zum Einstieg, drei klassische Trainingsaufgaben (Serien und Textaufgabe), dann Typ 1 zu Eigenschaften des Medians und zum gewichteten Mittel und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m5-pk-zm-mittel', 'm5-pk-zm-median', 'm5-pk-zm-k1', 'm5-pk-zm-k2', 'm5-pk-zm-k3', 'm5-pk-zm-2aus5', 'm5-pk-zm-luecke', 'm5-pk-zm-gewichtet', 'm5-pk-zm-zuord', 'm5-pk-zm-teil', 'm5-pk-zm-t2']),
  ('streuung', 'Streuung und Boxplot',
   'Hausübung für etwa eine Woche: zwei leichte Aufgaben zu Spannweite und Quartilen, drei klassische Trainingsaufgaben (Serien und Textaufgabe), dann Typ 1 zu Boxplots, Varianz und Standardabweichung und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m5-pk-sb-spannweite', 'm5-pk-sb-quartile', 'm5-pk-sb-k1', 'm5-pk-sb-k2', 'm5-pk-sb-k3', 'm5-pk-sb-2aus5', 'm5-pk-sb-luecke', 'm5-pk-sb-boxplot', 'm5-pk-sb-zuord', 'm5-pk-sb-varianz', 'm5-pk-sb-t2'])]
if _V3_FERTIG:
  _PK_LISTE.append(('vektoren3d', 'Vektoren im Raum',
   'Hausübung für etwa eine Woche: zwei leichte Aufgaben zu Punkten und Abständen im Raum, drei klassische Trainingsaufgaben (Längen, Spat, Seile am Mast), dann Typ 1 zu Spat, parallel und normal und eine Typ-2-Aufgabe auf Maturaniveau (Glaspyramide).',
   ['m5-pk-v3-punkt', 'm5-pk-v3-abstand', 'm5-pk-v3-k1', 'm5-pk-v3-k2', 'm5-pk-v3-k3', 'm5-pk-v3-2aus5', 'm5-pk-v3-zuord', 'm5-pk-v3-luecke', 'm5-pk-v3-karton', 'm5-pk-v3-param', 'm5-pk-v3-t2']))
  _PK_LISTE.append(('geraden3d', 'Geraden im Raum',
   'Hausübung für etwa eine Woche: zwei leichte Aufgaben zu Punkten auf Geraden, drei klassische Trainingsaufgaben (Richtungsvektoren, Lage untersuchen, zwei Kleinflugzeuge), dann Typ 1 zu Lage, Bewegung und fehlenden Koordinaten, ein Schnittpunkt und eine Typ-2-Aufgabe auf Maturaniveau (Flugsicherung).',
   ['m5-pk-g3-punkte', 'm5-pk-g3-liegt', 'm5-pk-g3-k1', 'm5-pk-g3-k2', 'm5-pk-g3-k3', 'm5-pk-g3-2aus5', 'm5-pk-g3-zuord', 'm5-pk-g3-luecke', 'm5-pk-g3-param', 'm5-pk-g3-schnitt', 'm5-pk-g3-t2']))
for _kurz, _titel, _zus, _ids in _PK_LISTE:
    _pv, _pn = PKV_EIGEN.get(_kurz, (PKV_M5, PKNEU_M5))
    PAKETE.append({'id': 'pk-m5-' + _kurz, 'm': 5, 'v': _pv, 'neu': _pn, 'titel': 'Übung: ' + _titel,
                   'beschr': 'Passt zum Lernpfad „' + _titel + '“. ' + _zus, 'aufgaben': _ids})
