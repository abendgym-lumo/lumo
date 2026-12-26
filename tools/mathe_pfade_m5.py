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

Für die Augensumme 12 braucht man zwei Sechser. Die 7 entsteht auf viele Arten: 1 + 6, 2 + 5, 3 + 4 und so weiter. Tom irrt sich also. Wie man Wahrscheinlichkeiten richtig begründet, lernst du hier Schritt für Schritt: zuerst die Begriffe an einem Würfel, dann die Laplace-Wahrscheinlichkeit, dann Toms zwei Würfel und zum Schluss, was man tut, wenn man nicht abzählen kann.""")

T('Zufallsexperiment und Grundraum', """Du wirfst einen Würfel. **Kannst du vorhersagen, welche Augenzahl fällt? Was kann herauskommen?**

[[Klick]]

Vorhersagen kann man es nicht, aber man weiß, was möglich ist: 1, 2, 3, 4, 5 oder 6. So einen Versuch nennt man **Zufallsexperiment**: Der Ausgang ist nicht vorhersagbar, und man kann den Versuch unter gleichen Bedingungen beliebig oft wiederholen.

Alle möglichen Ausgänge fasst man zu einer Menge zusammen, dem **Grundraum**. Man schreibt ihn mit dem griechischen Buchstaben Ω („Omega“). Wie viele Elemente er hat, schreibt man mit zwei senkrechten Strichen: |Ω|, gelesen „Anzahl von Omega“.

> **Grundraum**
> Der Grundraum Ω ist die Menge aller möglichen Ausgänge eines Zufallsexperiments. Beim Würfel ist
> ~ Ω = {1, 2, 3, 4, 5, 6}
> ~ |Ω| = 6

Weitere Zufallsexperimente vom Spieleabend:

| Zufallsexperiment | Grundraum Ω | |Ω| |
| Münze werfen | {Kopf, Zahl} | 2 |
| Glücksrad mit den Feldern 1 bis 8 drehen | {1, 2, …, 8} | 8 |
| Spielstein aus einem Säckchen ziehen | {rot, blau, gelb} | 3 |""")

T('Ereignisse', """Bei einem Brettspiel darfst du nur starten, wenn du eine **gerade Zahl** würfelst. **Welche Ausgänge sind dafür günstig?**

[[Klick]]

Günstig sind 2, 4 und 6. Diese Ausgänge bilden das **Ereignis** E = {2, 4, 6}. Ein Ereignis ist also eine Teilmenge des Grundraums. Es **tritt ein**, wenn der Ausgang dazugehört: Bei einer 4 tritt E ein, bei einer 3 nicht. Die Anzahl der günstigen Ausgänge ist |E| = 3.

Ereignisse beschreibt man in Worten oder als Menge:

| Ereignis in Worten | als Menge | |E| |
| eine Sechs | {6} | 1 |
| eine gerade Zahl | {2, 4, 6} | 3 |
| mindestens 5 | {5, 6} | 2 |
| eine Primzahl | {2, 3, 5} | 3 |
| höchstens 6 | {1, 2, 3, 4, 5, 6} = Ω | 6 |
| eine 7 | { } | 0 |

> **Ereignis**
> Ein Ereignis E ist eine Teilmenge des Grundraums Ω. Es tritt ein, wenn der Ausgang des Zufallsexperiments in E liegt.
> Ω selbst tritt immer ein: das **sichere Ereignis**. Die leere Menge { } tritt nie ein: das **unmögliche Ereignis**.""")

T('Die Laplace-Wahrscheinlichkeit', """Bei einem fairen Würfel ist keine Augenzahl bevorzugt: Alle sechs Ausgänge sind **gleich wahrscheinlich**. **Wie wahrscheinlich ist dann eine gerade Zahl?**

[[Klick]]

3 der 6 gleich wahrscheinlichen Ausgänge sind günstig:

~ P(gerade Zahl) = [[3 | 6]] = 0,5 = 50 %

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

~ Ω = {(1, 1), (1, 2), …, (6, 6)}
~ |Ω| = 36

[[Bild augenpaare]]

Die Augensumme 7 haben 6 Paare: (1, 6), (2, 5), (3, 4), (4, 3), (5, 2) und (6, 1). Die 12 hat nur das Paar (6, 6):

~ P(Augensumme 7) = [[6 | 36]] = [[1 | 6]] ≈ 16,7 %
~ P(Augensumme 12) = [[1 | 36]] ≈ 2,8 %

Tom liegt also falsch: Die 7 ist sechsmal so wahrscheinlich wie die 12. Wichtig: (3, 4) und (4, 3) sind verschiedene Paare, darum zählen beide.""")

A('Übung 2: Zwei Würfel', ['m5-gb-summe10', 'm5-gb-pasch', 'm5-gb-laplace'])

T('Wenn man nicht abzählen kann', """Mia wirft beim Spieleabend einen Klemmbaustein. **Wie wahrscheinlich landet er mit den Noppen nach oben?**

[[Bild baustein]]

[[Klick]]

Abzählen hilft hier nicht: Die vier Lagen sind nicht gleich wahrscheinlich, und nummerieren kann man sie auch nicht. Also probiert Mia es aus und wirft den Baustein 50-mal:

| Lage | Anzahl | relative Häufigkeit |
| Noppen oben | 19 | 0,38 |
| Noppen unten | 8 | 0,16 |
| lange Seite | 21 | 0,42 |
| kurze Seite | 2 | 0,04 |

Die **relative Häufigkeit** ist der Anteil der Würfe mit dieser Lage, zum Beispiel [[19 | 50]] = 0,38. Alle zusammen ergeben 1, weil jeder Wurf genau eine Lage hat.

> **Relative Häufigkeit**
> Kommt ein Ausgang bei n Versuchen k-mal vor, ist seine relative Häufigkeit
> ~ h = [[k | n]]

Mia wirft weiter. Nach 500 Würfen liegt der Anteil für „Noppen oben“ bei 0,40 und ändert sich kaum noch. Diesen Wert nimmt sie als Schätzwert: P(Noppen oben) ≈ 0,4. Mit einem anderen Baustein oder einer anderen Unterlage kann er etwas anders ausfallen.""")

T('Das Gesetz der großen Zahlen', """Beim Baustein kennt niemand die Wahrscheinlichkeiten. Bei Toms zwei Würfeln schon: P(Augensumme 7) = [[1 | 6]] ≈ 0,167. **Was erwartest du: Wie nahe kommt die relative Häufigkeit der Siebener an 0,167 heran?** Würfle 10-mal, dann 100-mal, dann 1 000-mal und beobachte die Kurve unten.

[[Animation augensumme]]

[[Klick]]

Nach 10 Würfen springt die relative Häufigkeit noch wild. Nach 1 000 Würfen liegt sie meist nahe bei 0,167, aber fast nie genau darauf.

> **Gesetz der großen Zahlen**
> Bei sehr vielen Versuchen pendelt sich die relative Häufigkeit h bei der Wahrscheinlichkeit P ein. Genau gleich ist sie fast nie. Darum gilt bei vielen Versuchen
> ~ P ≈ h
> und bei n Versuchen erwartet man ungefähr n · P Treffer.

Beim Baustein heißt das: Bei 1 000 Würfen landet er ungefähr 1 000 · 0,4 = 400-mal mit den Noppen nach oben.

**Denkfalle:** Kam lange keine 7, ist sie trotzdem nicht „fällig“. Die Würfel haben kein Gedächtnis.""")

A('Übung 3: Relative Häufigkeit', ['m5-gb-holzwuerfel', 'm5-gb-gesetz', 'm5-gb-erwartet'])

T('Das Wichtigste auf einen Blick', """| Begriff | Bedeutung und Beispiel |
| Zufallsexperiment | Ausgang nicht vorhersagbar, beliebig oft wiederholbar, z. B. einmal würfeln |
| Grundraum Ω | Menge aller möglichen Ausgänge, beim Würfel {1, 2, 3, 4, 5, 6} mit |Ω| = 6 |
| Ereignis E | Teilmenge von Ω, z. B. gerade Zahl: {2, 4, 6} |
| Laplace-Wahrscheinlichkeit | P(E) = [[|E| | |Ω|]], nur bei gleich wahrscheinlichen Ausgängen, z. B. P(gerade Zahl) = [[3 | 6]] = 0,5 |
| relative Häufigkeit | h = [[k | n]], Anteil der Versuche mit diesem Ausgang, z. B. 19 von 50: h = 0,38 |
| Gesetz der großen Zahlen | bei sehr vielen Versuchen P ≈ h, z. B. P(Noppen oben) ≈ 0,4 |

**Typische Fehler:** „günstige durch mögliche“ rechnen, obwohl die Ausgänge nicht gleich wahrscheinlich sind (Farben, Augensummen); (3, 4) und (4, 3) nur einmal zählen; die relative Häufigkeit aus wenigen Versuchen für die Wahrscheinlichkeit halten; glauben, ein Ergebnis sei „fällig“.""")

A('Selbsttest', ['m5-gb-st-2aus5', 'm5-gb-st-luecke', 'm5-gb-st-wuerfelspiel'])

PFADE.append({'id': 'v-m5-grundbegriffe', 'm': 5, 'v': 1, 'neu': 'Fassung 1: Spieleabend mit Würfel, Säckchen, zwei Würfeln und Klemmbaustein.',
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
T('Worum geht es?', """Beim Schulfest gibt es einen Stand mit einer Schüssel voller Gummibärli: 4 rote und 6 gelbe. Nora zieht blind eines, schaut es an und legt es zurück. Dann zieht sie noch eines. Sind **beide rot**, gewinnt sie einen Preis. **Wie wahrscheinlich ist das? Schätze zuerst.**

[[Bild schuessel]]

[[Klick]]

**Mit Hausverstand:** Stell dir 100 Spiele vor. Bei etwa 40 davon ist das erste Gummibärli rot. Von diesen 40 Spielen ist wieder bei etwa 40 % auch das zweite rot, das sind 16 Spiele. Also gewinnt Nora mit 40 % von 40 %, das ist 0,4 · 0,4 = 0,16 oder 16 %.

Solche Zufallsexperimente laufen in mehreren **Stufen** ab: erstes Gummibärli, zweites Gummibärli. In diesem Lernpfad rechnest du sie mit einem **Baumdiagramm**: zuerst mit Zurücklegen, dann ohne, zum Schluss mit drei Stufen.""")

T('Das Baumdiagramm und die Multiplikationsregel', """Nora hat bei jedem Zug zwei Möglichkeiten: rot (r) oder gelb (g). **Wie schreibt man alle Möglichkeiten übersichtlich auf?**

[[Klick]]

[[Animation baum-mit]]

Jede Stufe ist eine **Verzweigung**. An jeden Ast schreibt man seine Wahrscheinlichkeit. Weil Nora zurücklegt, steht auch auf der zweiten Stufe wieder 0,4 und 0,6. Ein Weg von links nach rechts heißt **Pfad**. Er steht für einen Ausgang, zum Beispiel (r, g): zuerst rot, dann gelb.

> **Multiplikationsregel**
> Die Wahrscheinlichkeit eines Pfades ist das Produkt der Wahrscheinlichkeiten entlang des Pfades.
> ~ P(r, r) = 0,4 · 0,4 = 0,16

**Probe:** An jeder Verzweigung ergeben die Äste zusammen 1. Auch alle Pfade zusammen ergeben 1: 0,16 + 0,24 + 0,24 + 0,36 = 1.

Spiel 100-mal und dann 1 000-mal: Die relative Häufigkeit h jedes Pfades kommt seiner Wahrscheinlichkeit P immer näher.""")

A('Übung 1: Multiplikationsregel', ['m5-mz-glueck', 'm5-mz-muenzwuerfel', 'm5-mz-param'])

T('Mehrere Pfade: die Additionsregel', """Nora fragt sich: **Wie wahrscheinlich ist genau ein rotes Gummibärli?**

[[Klick]]

[[Bild baum-genau1]]

Zu „genau ein rotes“ gehören zwei Pfade: (r, g) und (g, r). Sie können nicht beide gleichzeitig eintreten. Darum addiert man:

> **Additionsregel**
> Gehören zu einem Ereignis mehrere Pfade, addiert man ihre Wahrscheinlichkeiten.
> ~ P(genau ein rotes) = 0,24 + 0,24 = 0,48

| Ereignis | Pfade | P |
| beide rot | (r, r) | 0,16 |
| genau ein rotes | (r, g), (g, r) | 0,24 + 0,24 = 0,48 |
| mindestens ein rotes | (r, r), (r, g), (g, r) | 0,16 + 0,48 = 0,64 |
| kein rotes | (g, g) | 0,36 |""")

T('Ohne Zurücklegen', """Tom spielt auch. Er isst das erste Gummibärli aber gleich auf, bevor er das zweite zieht. **Ändert das etwas an seiner Chance auf zwei rote?**

[[Klick]]

[[Bild baum-ohne]]

Nach dem ersten Zug liegen nur noch 9 Gummibärli in der Schüssel. War das erste rot, sind noch 3 rote da: [[3 | 9]]. War es gelb, sind noch 4 rote da: [[4 | 9]]. Die Regeln bleiben gleich:

~ P(r, r) = [[4 | 10]] · [[3 | 9]] = [[12 | 90]] ≈ 0,133

Tom gewinnt also seltener als Nora mit ihren 0,16.

> **Ziehen ohne Zurücklegen**
> Auf der zweiten Stufe hängen die Wahrscheinlichkeiten vom ersten Zug ab: Insgesamt ist ein Stück weniger da, von der gezogenen Farbe auch.

**Tipp bei mehr als zwei Farben:** Interessiert nur eine Farbe, fasst man die anderen zusammen, zum Beispiel zu „blau“ und „nicht blau“. Dann hat jede Stufe nur zwei Äste.""")

A('Übung 2: Additionsregel und ohne Zurücklegen', ['m5-mz-genau1', 'm5-mz-ohne', 'm5-mz-luecke'])

T('Drei Stufen: der unvollständige Baum', """Nora spielt noch an drei Ständen. Beim Dosenwerfen gewinnt sie mit der Wahrscheinlichkeit 0,5, an der Torwand mit 0,4 und beim Ringwerfen mit 0,2. Die Stände hängen nicht voneinander ab. **Wie wahrscheinlich gewinnt sie an allen drei Ständen? Und wie wahrscheinlich an genau zwei?**

[[Klick]]

**Alle drei** ist ein einziger Pfad: P = 0,5 · 0,4 · 0,2 = 0,04.

Ein vollständiger Baum hätte 2 · 2 · 2 = 8 Pfade. Für **genau zwei** braucht man nur drei davon. Man zeichnet einen **unvollständigen Baum**:

[[Bild baum-fest]]

~ P(genau zwei Gewinne) = 0,16 + 0,06 + 0,04 = 0,26

> **Unvollständiger Baum**
> Zeichne nur die Pfade, die zum Ereignis gehören. Jeden Pfad rechnest du mit der Multiplikationsregel, die Pfade addierst du mit der Additionsregel.""")

T('Das Gegenereignis', """**Wie wahrscheinlich gewinnt Nora an den drei Ständen mindestens einen Preis?**

[[Klick]]

„Mindestens einen“ heißt 1, 2 oder 3 Gewinne, das sind 7 der 8 Pfade. Viel kürzer ist das Gegenteil: Nora gewinnt **keinen** Preis. Das ist ein einziger Pfad:

~ P(kein Gewinn) = 0,5 · 0,6 · 0,8 = 0,24

Alle Pfade zusammen ergeben 1. Also gilt P(mindestens ein Gewinn) = 1 − 0,24 = 0,76.

> **Gegenereignis**
> Das Gegenereignis von E tritt genau dann ein, wenn E nicht eintritt. Es gilt
> ~ P(Gegenereignis von E) = 1 − P(E)

| Ereignis | Gegenereignis |
| mindestens einmal | keinmal |
| höchstens zweimal (bei drei Stufen) | dreimal |
| mindestens zweimal | höchstens einmal |

**Probe mit Nora:** Mindestens ein rotes Gummibärli ist das Gegenereignis von zwei gelben: 1 − 0,36 = 0,64. Das stimmt mit der Additionsregel überein.""")

A('Übung 3: Drei Stufen und Gegenereignis', ['m5-mz-sechser', 'm5-mz-muenze3', 'm5-mz-rueckwaerts'])

T('Das Wichtigste auf einen Blick', """| Begriff | Bedeutung und Beispiel |
| Baumdiagramm | jede Stufe eine Verzweigung, an jedem Ast seine Wahrscheinlichkeit; an jeder Verzweigung ergeben die Äste zusammen 1 |
| Multiplikations\u00adregel | Wahrscheinlichkeit eines Pfades = Produkt entlang des Pfades, z. B. P(r, r) = 0,4 · 0,4 = 0,16 |
| Additionsregel | mehrere Pfade: Wahrscheinlichkeiten addieren, z. B. P(genau ein rotes) = 0,24 + 0,24 = 0,48 |
| ohne Zurücklegen | Wahrscheinlichkeiten auf der zweiten Stufe ändern sich, z. B. [[4 | 10]] · [[3 | 9]] |
| unvollständiger Baum | nur die Pfade zeichnen, die zum Ereignis gehören |
| Gegenereignis | P(Gegenereignis von E) = 1 − P(E), z. B. P(mindestens einmal) = 1 − P(keinmal) |

**Typische Fehler:** entlang eines Pfades addieren statt multiplizieren; bei „genau einmal“ nur einen Pfad rechnen; ohne Zurücklegen auf der zweiten Stufe dieselben Wahrscheinlichkeiten nehmen; „mindestens einmal“ als Summe der Einzelwahrscheinlichkeiten rechnen (0,2 + 0,2 + 0,2).""")

A('Selbsttest', ['m5-mz-st-2aus5', 'm5-mz-st-luecke', 'm5-mz-st-ampel'])

PFADE.append({'id': 'v-m5-mehrstufig', 'm': 5, 'v': 1, 'neu': 'Fassung 1: Schulfest mit Gummibärli (mit und ohne Zurücklegen) und drei Ständen.',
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

Genau darum geht es in der **beschreibenden Statistik**. Eine solche ungeordnete Liste heißt **Urliste**. Danach geht es in drei Schritten weiter:

| Aufgabe | bei Lea |
| Daten erheben | 20 Studierende befragen |
| Daten auswerten | zählen und Anteile berechnen |
| Daten darstellen | Tabellen und Diagramme |""")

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

| Verkehrsmittel | absolute Häufigkeit H | relative Häufigkeit h |
| Bus | 7 | [[7 | 20]] = 0,35 = 35 % |
| Auto | 5 | [[5 | 20]] = 0,25 = 25 % |
| Rad | 4 | [[4 | 20]] = 0,2 = 20 % |
| Zug | 3 | [[3 | 20]] = 0,15 = 15 % |
| zu Fuß | 1 | [[1 | 20]] = 0,05 = 5 % |
| zusammen | n = 20 | 1 = 100 % |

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

Im Kreisdiagramm gehört zu jeder Ausprägung ein Winkel, der ganze Kreis hat 360°:

> **Winkel im Kreisdiagramm**
> ~ Winkel = h · 360°
> Beim Bus: 0,35 · 360° = 126°.

Im Prozentstreifen ist es genauso mit der Länge: Bei einem 10 cm langen Streifen ist der Abschnitt für den Bus 0,35 · 10 cm = 3,5 cm lang.""")

A('Übung 1: Häufigkeiten und Diagramme', ['m5-st-tabelle', 'm5-st-ordinal', 'm5-st-kreis'])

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

| Klasse | H | Breite | Höhe = H : Breite |
| [0; 10[ | 2 | 10 | 0,2 |
| [10; 20[ | 5 | 10 | 0,5 |
| [20; 30[ | 7 | 10 | 0,7 |
| [30; 40[ | 3 | 10 | 0,3 |
| [40; 60[ | 3 | 20 | 0,15 |

[[Animation histogramm]]

> **Histogramm**
> Die Rechtecke stehen ohne Lücke nebeneinander. Die Fläche jedes Rechtecks ist die absolute Häufigkeit, darum gilt
> ~ Höhe = [[H | Klassenbreite]]

Die Klasse [40; 60[ hat gleich viele Werte wie [30; 40[, ist aber doppelt so breit. Darum ist ihr Rechteck nur halb so hoch. Manchmal nimmt man statt H die relative Häufigkeit h. Dann ergeben alle Flächen zusammen 1.""")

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

A('Selbsttest', ['m5-st-st-2aus5', 'm5-st-st-luecke', 'm5-st-st-handy'])

PFADE.append({'id': 'v-m5-daten', 'm': 5, 'v': 1, 'neu': 'Fassung 1: Umfrage der Studierendenvertretung mit Verkehrsmittel und Anfahrtszeit.',
              'titel': 'Daten darstellen',
              'beschr': 'Umfrage am Abendgymnasium: Urliste, Merkmal und Ausprägungen (nominal, ordinal, metrisch), Häufigkeitstabelle mit absoluter und relativer Häufigkeit, '
                        'Säulen-, Balken-, Kreisdiagramm und Prozentstreifen, Stängel-Blatt-Diagramm, Klassen und Histogramm mit Werkzeug, täuschende Diagramme (WS 1.1, WS 1.2). Etwa 45 Minuten.',
              'schritte': _s})

# Aufgabenpakete (Hausübung für etwa eine Woche), Regel vom 25.12.: jeder Lernpfad bekommt ein Paket
PKV_M5 = 1
PKNEU_M5 = 'Fassung 1: Hausübung für etwa eine Woche, ein, zwei leichte Aufgaben, dann Typ 1 und Typ 2 auf Maturaniveau.'
for _kurz, _titel, _zus, _ids in [
  ('grundbegriffe', 'Grundbegriffe der Wahrscheinlichkeit',
   'Hausübung für etwa eine Woche: zwei leichte Aufgaben zum Einstieg, dann Typ 1 und eine Typ-2-Aufgabe auf Maturaniveau, auch mit Parameter und relativer Häufigkeit.',
   ['m5-pk-gb-grundraum', 'm5-pk-gb-tombola', 'm5-pk-gb-2aus5', 'm5-pk-gb-zuord', 'm5-pk-gb-luecke', 'm5-pk-gb-becher', 'm5-pk-gb-param', 'm5-pk-gb-t2']),
  ('mehrstufig', 'Mehrstufige Zufallsexperimente',
   'Hausübung für etwa eine Woche: zwei leichte Aufgaben zum Einstieg, dann Typ 1 mit Parametern, Gegenereignis und ohne Zurücklegen und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m5-pk-mz-muenze', 'm5-pk-mz-urne', 'm5-pk-mz-zuord', 'm5-pk-mz-2aus5', 'm5-pk-mz-luecke', 'm5-pk-mz-quiz', 'm5-pk-mz-param', 'm5-pk-mz-t2']),
  ('daten', 'Daten darstellen',
   'Hausübung für etwa eine Woche: zwei leichte Aufgaben zum Einstieg, dann Typ 1 zu Merkmalstypen, Diagrammen und Histogramm und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m5-pk-st-urliste', 'm5-pk-st-prozent', 'm5-pk-st-zuord', 'm5-pk-st-2aus5', 'm5-pk-st-luecke', 'm5-pk-st-hoehe', 'm5-pk-st-param', 'm5-pk-st-t2'])]:
    PAKETE.append({'id': 'pk-m5-' + _kurz, 'm': 5, 'v': PKV_M5, 'neu': PKNEU_M5, 'titel': 'Übung: ' + _titel,
                   'beschr': 'Passt zum Lernpfad „' + _titel + '“. ' + _zus, 'aufgaben': _ids})
