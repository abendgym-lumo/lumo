"""Lernpfade für Mathematik M4 (Vektoren und Geraden in 2D). Wird von tools/mathe_pfade_gen.py importiert.

Auftrag von Johannes (26.12.2026, 08:44): Vektorrechnung nur in 2D (3D erst in M5), angeregt von seinen OneNote-Mitschriften
(nur der Aufbau, eigene Beispiele). Pfad 1 Vektoren als Tupel (Addieren, Subtrahieren, Skalarprodukt), Pfad 2 Punkte und Pfeile,
Pfad 3 Rechnen mit Pfeilen, Pfad 4 Länge, Parallelität und Orthogonalität. 09:01: nur der gesamtösterreichische Maturakatalog,
Extras vom Abendgymnasium in eigenen Lernpfaden. 09:03: Teilungspunkte einer Strecke als Schritt (Pfad 2, Brücke zur Parameterform).
Schreibweise seit patch119: [[vek 3; −1]] = Spaltenvektor, [[→a]] = Vektorpfeil.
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
# 1  Vektoren als Zahlentupel (AG 3.1, AG 3.3)
#    Roter Faden: Pausenbar am Abendgymnasium, Montag M, Dienstag D, Preise P.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Die Pausenbar am Abendgymnasium verkauft Kaffee, Tee und Kuchen. Am Montag sind es 40 Kaffee, 15 Tee und 12 Stück Kuchen, am Dienstag 35 Kaffee, 20 Tee und 10 Stück Kuchen. **Wie kann man solche Zahlen kurz aufschreiben und mit ihnen rechnen?**

[[Klick]]

Man schreibt die Zahlen in einer festen Reihenfolge untereinander in eine Klammer. Für den Montag ist das [[→M]] = [[vek 40; 15; 12]], für den Dienstag [[→D]] = [[vek 35; 20; 10]].

So eine Zahlenliste heißt **Vektor**. Der Pfeil über dem Buchstaben zeigt, dass ein Vektor gemeint ist und keine einzelne Zahl. [[→M]] liest man „Vektor M“.

In diesem Lernpfad rechnest du mit solchen Vektoren: addieren, subtrahieren, vervielfachen und das Skalarprodukt bilden.""")

T('Vektoren und Koordinaten', """**Ist [[vek 40; 15; 12]] dasselbe wie [[vek 15; 40; 12]]?**

[[Klick]]

Nein. Bei der Pausenbar ist die erste Zahl immer Kaffee, die zweite Tee, die dritte Kuchen. [[vek 15; 40; 12]] hieße 15 Kaffee und 40 Tee.

> **Vektor**
> Ein Vektor ist eine Liste von Zahlen in fester Reihenfolge. Die Zahlen heißen **Koordinaten** des Vektors. Bei zwei Koordinaten:
> ~ [[→a]] = [[vek a₁; a₂]]
> a₁ ist die erste Koordinate, a₂ die zweite. Zwei Vektoren sind gleich, wenn alle Koordinaten der Reihe nach übereinstimmen.

| Koordinaten | Name und Beispiel |
| 2 | Zahlenpaar, zum Beispiel [[vek 3; −1]] |
| 3 | Zahlentripel, zum Beispiel Verkauf am Montag [[vek 40; 15; 12]] |
| n | n-Tupel, zum Beispiel Stückzahlen von n Produkten |

Zahlenpaare kann man später auch als Punkte oder Vektoren in der Ebene zeichnen.""")

T('Addieren und Subtrahieren', """**Wie viel wurde an beiden Tagen zusammen verkauft? Und wie hat sich der Verkauf vom Montag zum Dienstag verändert?**

[[Klick]]

Man rechnet Sorte für Sorte:

~ [[→M]] + [[→D]] = [[vek 40 + 35; 15 + 20; 12 + 10]] = [[vek 75; 35; 22]]
~ [[→D]] − [[→M]] = [[vek 35 − 40; 20 − 15; 10 − 12]] = [[vek −5; 5; −2]]

Am Dienstag wurden also 5 Kaffee weniger, 5 Tee mehr und 2 Stück Kuchen weniger verkauft. Ein Minus bedeutet hier „weniger als am Montag“.

> **Addieren und Subtrahieren**
> Man rechnet koordinatenweise: erste Koordinate mit erster, zweite mit zweiter.
> ~ [[vek a₁; a₂]] + [[vek b₁; b₂]] = [[vek a₁ + b₁; a₂ + b₂]]
> ~ [[vek a₁; a₂]] − [[vek b₁; b₂]] = [[vek a₁ − b₁; a₂ − b₂]]
> Das geht nur bei Vektoren mit gleich vielen Koordinaten.""")

T('Vielfache eines Vektors', """Im Dezember hat die Pausenbar an 4 Montagen offen. Angenommen, jeden Montag wird gleich viel verkauft. **Wie viel ist das an allen 4 Montagen zusammen?**

[[Klick]]

~ 4 · [[→M]] = [[vek 4 · 40; 4 · 15; 4 · 12]] = [[vek 160; 60; 48]]

> **Vielfaches eines Vektors**
> Jede Koordinate wird mit derselben Zahl r multipliziert:
> ~ r · [[vek a₁; a₂]] = [[vek r · a₁; r · a₂]]
> Eine Zahl wie r heißt in der Vektorrechnung **Skalar**. Das Ergebnis ist wieder ein Vektor.

Durch eine Zahl dividieren heißt mit ihrem Kehrwert multiplizieren. Wurden an 4 Montagen zusammen [[vek 160; 60; 48]] verkauft, sind das pro Montag im Durchschnitt [[1 | 4]] · [[vek 160; 60; 48]] = [[vek 40; 15; 12]].""")

A('Übung 1: Addieren, Subtrahieren, Vielfache', ['m4-vt-summe', 'm4-vt-vielfach', 'm4-vt-deuten'])

T('Das Skalarprodukt', """Ein Kaffee kostet 2 €, ein Tee 1 €, ein Stück Kuchen 3 €. Als Vektor in derselben Reihenfolge: [[→P]] = [[vek 2; 1; 3]]. **Wie viel nimmt die Pausenbar am Montag ein?**

[[Klick]]

[[Bild kassabon]]

Für jede Sorte Menge mal Preis, dann alles addieren:

~ [[→M]] · [[→P]] = 40 · 2 + 15 · 1 + 12 · 3
~ = 80 + 15 + 36 = 131

Die Einnahmen am Montag betragen 131 €. Diese Rechnung heißt **Skalarprodukt**, weil eine einzige Zahl herauskommt, ein Skalar.

> **Skalarprodukt**
> Man multipliziert die Koordinaten der Reihe nach und addiert die Produkte:
> ~ [[vek a₁; a₂]] · [[vek b₁; b₂]] = a₁ · b₁ + a₂ · b₂
> Das Ergebnis ist eine Zahl. Bei drei Koordinaten kommt a₃ · b₃ dazu.

**Nicht verwechseln:** Zahl mal Vektor ergibt einen Vektor (Vielfaches), Vektor mal Vektor ergibt eine Zahl (Skalarprodukt). Manche Bücher nennen das Skalarprodukt auch **Skalarmultiplikation**.""")

T('Was bedeutet welche Rechnung?', """Mit [[→M]], [[→D]] und [[→P]] kann man vieles rechnen. **Welche Rechnungen haben eine Bedeutung, und kommt ein Vektor oder eine Zahl heraus?**

[[Klick]]

| Rechnung | [[+]] Ergebnis | [[++]] Bedeutung |
| [[→M]] + [[→D]] | Vektor | Stück je Sorte an beiden Tagen |
| [[→D]] − [[→M]] | Vektor | Änderung je Sorte vom Montag zum Dienstag |
| [[→M]] · [[→P]] | Zahl: 131 | Einnahmen am Montag in € |
| ([[→M]] + [[→D]]) · [[→P]] | Zahl: 251 | Einnahmen an beiden Tagen in € |
| 1,1 · [[→P]] | Vektor | Preise nach einer Erhöhung um 10 % |
| [[→M]] · [[→D]] | Zahl | keine sinnvolle Bedeutung (Stück mal Stück) |
| [[→M]] + 5 | nicht definiert | Zu einem Vektor kann man keine Zahl addieren. |

[[Klick]]

> **Vektor oder Zahl?**
> | Rechnung | Ergebnis |
> | Vektor + Vektor | ein Vektor |
> | Vektor − Vektor | ein Vektor |
> | Zahl · Vektor | ein Vektor |
> | Vektor · Vektor (Skalarprodukt) | eine Zahl |""")

A('Übung 2: Skalarprodukt und Deuten', ['m4-vt-skalar', 'm4-vt-param'])

T('Das Wichtigste auf einen Blick', """| Begriff | Bedeutung und Beispiel |
| Vektor | Zahlenliste in fester Reihenfolge, z. B. [[→M]] = [[vek 40; 15; 12]] |
| Koordinaten | die Zahlen im Vektor, a₁, a₂, … |
| Addieren | koordinatenweise: [[vek a₁; a₂; a₃]] + [[vek b₁; b₂; b₃]] = [[vek a₁ + b₁; a₂ + b₂; a₃ + b₃]] |
| Subtrahieren | koordinatenweise: [[vek a₁; a₂; a₃]] − [[vek b₁; b₂; b₃]] = [[vek a₁ − b₁; a₂ − b₂; a₃ − b₃]] |
| Vielfaches | jede Koordinate mal r: r · [[vek a₁; a₂; a₃]] = [[vek r · a₁; r · a₂; r · a₃]], das Ergebnis ist ein Vektor |
| Skalar­produkt | [[vek a₁; a₂; a₃]] · [[vek b₁; b₂; b₃]] = a₁ · b₁ + a₂ · b₂ + a₃ · b₃, das Ergebnis ist eine Zahl |
| im Kontext | Menge mal Preis ergibt Einnahmen, eine Differenz ergibt die Änderung |

**Typische Fehler:** die Reihenfolge der Koordinaten vertauschen; bei [[→D]] − [[→M]] Montag minus Dienstag rechnen; beim Skalarprodukt einen Vektor statt einer Zahl angeben; zu einem Vektor eine Zahl addieren.""")

A('Selbsttest', ['m4-vt-st-2aus5', 'm4-vt-st-theater'])

PFADE.append({'id': 'v-m4-tupel', 'm': 4, 'v': 7, 'neu': 'Fassung 7: Punkte, Vektoren und Gleichungen gibst du in mathematischer Schreibweise ein. Fassung 6: Kassabon neben dem Text, weniger Aufgaben, neue Aufgabe „Von Zahlen zu Buchstaben“, bei den Theaterkarten zuerst die Rechnung mit Vektoren anschreiben. Fassung 5: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 4: Skalarprodukt im Bild sofort als Summe in einer Zeile, Merkbox „Vektor oder Zahl?“ als Tabelle, Rechenregeln im „Wichtigsten“ allgemein angeschrieben. Fassung 3: Tabelle „Vektoren und Koordinaten“ am Handy schmäler (zwei Spalten). Satz am Ende ohne „Pfeile“.',
              'titel': 'Vektoren als Zahlentupel',
              'beschr': 'Pausenbar am Abendgymnasium: Vektor als Zahlenliste in fester Reihenfolge, Koordinaten, Addieren und Subtrahieren, Vielfache, '
                        'Skalarprodukt als Menge mal Preis (Kassabon), welche Rechnung was bedeutet und ob ein Vektor oder eine Zahl herauskommt (AG 3.1, AG 3.3). Etwa 40 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 2  Punkte und Vektoren (AG 3.2, AG 3.3), bis Fassung 4 „Punkte und Pfeile“
#    Roter Faden: Orientierungslauf im Park, A = (1 | 2), B = (5 | 4), C = (4 | 7), D = (0 | 5), 1 Kästchen = 100 m.
#    Johannes 27.12., 15:20–15:30: nicht zwischen Pfeil und Vektor unterscheiden, kein Ortsvektor, nur Zeilen- und Spaltenform,
#    Vektoren verschieben (Animation), Gegenvektor als Bild, Parallelogramm selbst verschieben (patch162).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Beim Orientierungslauf im Park bekommt jede Gruppe einen Plan mit Koordinatengitter. Ein Kästchen entspricht 100 m. Der Eingang O liegt im Ursprung, Posten A bei (1 | 2), Posten B bei (5 | 4). **Wie beschreibt man mit Zahlen, wie man von A nach B kommt?**

[[Klick]]

[[Bild olauf]]

Von A nach B geht es 4 Kästchen nach rechts und 2 nach oben. Diese Verschiebung ist der Vektor [[vek 4; 2]]. Weil er von A nach B führt, schreibt man [[→AB]] = [[vek 4; 2]].

In diesem Lernpfad rechnest du mit Punkten und Vektoren im Koordinatensystem.""")

T('Punkte und Vektoren', """**Was ist der Unterschied zwischen dem Punkt (4 | 2) und dem Vektor [[vek 4; 2]]?**

[[Klick]]

| | Bedeutung |
| Punkt A = (1 | 2) | ein Ort im Plan |
| Vektor [[→AB]] = [[vek 4; 2]] | eine Verschiebung: 4 nach rechts, 2 nach oben |

Zum Rechnen schreibt man auch Punkte meist untereinander, in Spaltenform: A = (1 | 2) = [[vek 1; 2]].

[[Klick]]

[[Bild mb-verschieben]]

Ein Vektor beginnt im **Schaft** und endet in der **Spitze**. Wo man ihn einzeichnet, spielt keine Rolle: Man darf einen Vektor beliebig verschieben, es bleibt derselbe Vektor.

Im Bild ist dreimal derselbe Vektor [[→a]] eingezeichnet: gleich lang, parallel und gleich gerichtet.""")

T('Spitze minus Schaft', """Posten C liegt bei (4 | 7). **Mit welchem Vektor kommt man von B = (5 | 4) nach C, ohne Kästchen zu zählen?**

[[Klick]]

[[Animation spitzeschaft]]

Man subtrahiert die Koordinaten des Anfangspunkts von denen des Endpunkts:

~ [[→BC]] = C − B = [[vek 4; 7]] − [[vek 5; 4]]
~ = [[vek 4 − 5; 7 − 4]] = [[vek −1; 3]]

Also 1 Kästchen nach links und 3 nach oben. Ein Minus bedeutet nach links oder nach unten.

In die Gegenrichtung, von C nach B, ist es [[→CB]] = B − C = [[vek 1; −3]]. Das ist der **Gegenvektor** von [[→BC]]: gleich lang und parallel, aber entgegengesetzt gerichtet. Man schreibt [[→CB]] = −[[→BC]].

> **Spitze minus Schaft und Gegenvektor**
> [[Bild vek-allg]]
> ~ [[→AB]] = B − A
> Der Vektor von A nach B ist der Endpunkt B minus den Anfangspunkt A.
> ~ [[→BA]] = −[[→AB]]
> Der Gegenvektor [[→BA]] führt von B zurück nach A. Er ist gleich lang und parallel wie [[→AB]], zeigt aber in die Gegenrichtung.""")

A('Übung 1: Vektoren ablesen und berechnen', ['m4-pp-ablesen', 'm4-pp-spitze', 'm4-pp-param'])

T('Punkt plus Vektor', """Beim Posten C = (4 | 7) steht auf einem Zettel: „Geh [[vek 2; −4]] weiter, dort ist das Ziel Z.“ **Wo liegt das Ziel?**

[[Klick]]

Man hängt den Vektor an den Punkt C an und addiert die Koordinaten:

~ Z = C + [[vek 2; −4]] = [[vek 4; 7]] + [[vek 2; −4]]
~ = [[vek 4 + 2; 7 − 4]] = [[vek 6; 3]]

Das Ziel liegt in Z = (6 | 3).

> **Punkt plus Vektor**
> [[Bild mb-punktplus]]
> ~ B = A + [[→AB]]
> Wer vom Punkt A aus den Vektor [[→AB]] geht, landet im Punkt B. Kurz: Spitze = Schaft + Vektor.""")

T('Vektoren aneinanderhängen', """Zwei Gruppen starten beim Posten A = (1 | 2). Gruppe 1 läuft zuerst [[vek 4; 2]], also 4 Kästchen nach rechts und 2 nach oben. Dann wechselt sie die Richtung und läuft [[vek −1; 3]] weiter. Gruppe 2 läuft von A aus geradlinig [[vek 3; 5]]. **Kommen beide am selben Punkt an?**

[[Klick]]

[[Animation pfeilkette]]

Gruppe 1 kommt nach dem ersten Stück zum Posten B, dann zum Posten C:

~ B = [[vek 1; 2]] + [[vek 4; 2]] = [[vek 5; 4]]
~ C = [[vek 5; 4]] + [[vek −1; 3]] = [[vek 4; 7]]

Gruppe 2:

~ [[vek 1; 2]] + [[vek 3; 5]] = [[vek 1 + 3; 2 + 5]] = [[vek 4; 7]]

Ja, beide kommen in C = (4 | 7) an. Die zwei Teilstücke zusammen ergeben genau den direkten Weg:

~ [[vek 4; 2]] + [[vek −1; 3]] = [[vek 3; 5]]
~ [[→AB]] + [[→BC]] = [[→AC]]

> **Addieren heißt Vektoren aneinanderhängen**
> [[Bild mb-addieren]]
> Der zweite Vektor beginnt an der Spitze des ersten. Die Summe führt vom Schaft des ersten zur Spitze des zweiten Vektors:
> ~ [[→AB]] + [[→BC]] = [[→AC]]

Wer von A nach B und wieder zurück läuft, steht am Ende wieder in A: [[→AB]] + [[→BA]] = [[vek 0; 0]]. Dieser Vektor heißt **Nullvektor**.""")

T('Parallelogramm ergänzen', """Die Posten A = (1 | 2), B = (5 | 4) und C = (4 | 7) sollen mit einem vierten Posten D ein Parallelogramm ABCD bilden. **Wo liegt D?** Probier es zuerst selbst: Kopiere einen Vektor und verschiebe die Kopie.

[[Animation parallelogramm]]

[[Klick]]

Im Parallelogramm sind gegenüberliegende Seiten gleich lang und parallel, sie sind also derselbe Vektor: [[→AD]] = [[→BC]] = [[vek −1; 3]]. Verschiebt man [[→BC]] so, dass er in A beginnt, endet er in D:

~ D = A + [[→BC]] = [[vek 1; 2]] + [[vek −1; 3]] = [[vek 0; 5]]

Probe: [[→DC]] = C − D = [[vek 4 − 0; 7 − 5]] = [[vek 4; 2]] = [[→AB]].

> **Parallelogramm ABCD ergänzen**
> [[Bild mb-parallelogramm]]
> Die Eckpunkte A, B, C, D liegen der Reihe nach rundherum, meist gegen den Uhrzeigersinn. Gegenüberliegende Seiten sind derselbe Vektor:
> ~ [[→AB]] = [[→DC]]
> ~ [[→AD]] = [[→BC]]
> Einen fehlenden Eckpunkt erhält man mit „Punkt plus Vektor“, zum Beispiel:
> ~ D = A + [[→BC]]""")

T('Ein Fliesenmuster', """Ein Fliesenboden besteht aus lauter gleichen Sechsecken. Bekannt sind die Ecken A = (1 | 2), B = (3 | 1), C = (5 | 2) und F = (1 | 4). **Wie berechnet man D, E und G, ohne abzulesen?**

[[Bild parkett]]

[[Klick]]

Alle Fliesen sind gleich und nur verschoben. Darum gehören gleich lange, parallele und gleich gerichtete Seiten zum selben Vektor. Drei Vektoren genügen:

| Seite | [[+]] Vektor |
| von A nach B | [[→u]] = B − A = [[vek 2; −1]] |
| von B nach C | [[→v]] = C − B = [[vek 2; 1]] |
| von A nach F | [[→w]] = F − A = [[vek 0; 2]] |

[[Klick]]

Jetzt hängt man die passenden Vektoren an bekannte Punkte:

~ D = C + [[→w]] = [[vek 5 + 0; 2 + 2]] = [[vek 5; 4]]
~ E = F + [[→v]] = [[vek 1 + 2; 4 + 1]] = [[vek 3; 5]]
~ G = C + [[→u]] = [[vek 5 + 2; 2 − 1]] = [[vek 7; 1]]

Probe: [[→ED]] = D − E = [[vek 2; −1]] = [[→u]]. Die Seite von E nach D ist parallel zur Seite von A nach B.

> **Punkte in Mustern berechnen**
> Gleich lange, parallele und gleich gerichtete Seiten gehören zum selben Vektor. Neue Punkte erhält man mit Punkt plus Vektor.""")

A('Übung 2: Punkt plus Vektor, Vektoren aneinanderhängen, Parallelogramm, Muster', ['m4-pp-punkt', 'm4-pp-kette', 'm4-pp-parallelogramm', 'm4-pp-parkett'])

T('Das Wichtigste auf einen Blick', """[[Bild pp-ueberblick]]

| Begriff | Bedeutung und Beispiel |
| Punkt | ein Ort, z. B. A = (1 | 2) |
| Vektor | eine Verschiebung, z. B. [[→AB]] = [[vek 4; 2]]: 4 nach rechts, 2 nach oben |
| Verschieben | Ein verschobener Vektor bleibt derselbe Vektor. |
| Spitze minus Schaft | [[→AB]] = B − A |
| Gegenvektor | [[→BA]] = −[[→AB]], beide Vorzeichen wechseln |
| Punkt plus Vektor | B = A + [[→AB]] |
| Vektoren aneinanderhängen | [[→AB]] + [[→BC]] = [[→AC]] |
| Parallelogramm ABCD | D = A + [[→BC]] |
| Muster | gleiche Seiten in gleicher Richtung sind derselbe Vektor |

**Typische Fehler:** A − B statt B − A rechnen; die Koordinaten der Spitze statt Spitze minus Schaft angeben; beim Ablesen das Minus für „nach links“ oder „nach unten“ vergessen; beim Parallelogramm den Gegenvektor erwischen.""")

A('Selbsttest', ['m4-pp-st-luecke', 'm4-pp-st-olauf'])

PFADE.append({'id': 'v-m4-pfeile', 'm': 4, 'v': 12, 'neu': 'Fassung 12: Punkte, Vektoren und Gleichungen gibst du in mathematischer Schreibweise ein. Fassung 11: Bilder neben dem Text, Zeilen- und Spaltenform nur noch in einem Satz, Verschieben gleich bei „Punkte und Vektoren“, die Summe ist überall grün, weniger Aufgaben, neue Aufgabe „Von Zahlen zu Buchstaben“. Fassung 10: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 9: Merkbox Parallelogramm mit AB = DC und AD = BC (gegenüberliegende Seiten), Skizze mit allen vier Vektoren. Fassung 8: Merkboxen mit allgemeiner Skizze. Fassung 7: „Spitze minus Schaft“ Schritt für Schritt (Animation: Punkte, dann BC, dann Gegenvektor), Merkbox mit allgemeiner Skizze. Vektoren in den Animationen direkt ziehen. Fassung 6: „Gerechnet wird meist in Spaltenform“. Fassung 5: neuer Titel „Punkte und Vektoren“ (vorher „Punkte und Pfeile“), überall „Vektor“ statt „Pfeil“, Zeilen- und Spaltenform statt Ortsvektor, „Vektoren verschieben“ mit Animation, Bild zum Gegenvektor, Parallelogramm zum Selbst-Verschieben, Eingaben als Spaltenvektor bzw. Punkt, „Parallelogramm ergänzen“ mit Skizze. Fassung 4: Punkte werden beim Rechnen wie Vektoren untereinander geschrieben. Fassung 3: Pfeilkette und Parallelogramm als Schritt-Animation, neues Fliesenmuster aus Sechsecken, Übersichtsbild im Wichtigsten. Fassung 2: Jede Folie nennt ihre Angabe selbst. Fassung 1: Orientierungslauf im Park mit den Posten A, B, C und D.',
              'titel': 'Punkte und Vektoren',
              'beschr': 'Orientierungslauf im Park: Punkt und Vektor, Vektoren verschieben, Spitze minus Schaft, '
                        'Gegenvektor, Punkt plus Vektor, Vektoren aneinanderhängen und Nullvektor, Parallelogramm ergänzen (Kopien selbst verschieben), Fliesenmuster (AG 3.2, AG 3.3). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 3  Rechnen mit Vektoren (AG 3.3), bis Fassung 5 „Rechnen mit Pfeilen“: Parallelogrammregel, Vielfache, Subtraktion, mehrere Vektoren,
#    Parkettmuster, Mittelpunkt, Teilungspunkte, Zahl t zu einem Punkt.
#    Roter Faden: Fähre auf dem Fluss, b = (0; 3), s = (2; 0), v = (2; 3) m/s, A = (20 | 0), B = (100 | 120) in m.
#    Johannes 26.12., 09:03: Teilungspunkte als Verständnisübung und Brücke zur Parameterform.
#    Johannes 27.12., 15:25–15:43: „Vektor“ statt „Pfeil“, drei Vektoren und a − 2b + c zeichnerisch und rechnerisch, Mittelpunktsformel
#    zuerst allgemein, dann zwei Varianten, Umkehraufgabe (t gesucht, auch negativ), Parkettmuster (patch162).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Eine Fähre legt am Anleger A ab. Ihr Motor bringt sie in jeder Sekunde 3 m quer über den Fluss. Gleichzeitig treibt die Strömung sie in jeder Sekunde 2 m flussabwärts. **In welche Richtung bewegt sich die Fähre wirklich?**

[[Klick]]

[[Bild faehre]]

[[→b]] ist die eigene Geschwindigkeit der Fähre, [[→s]] die Geschwindigkeit der Strömung, beide in m/s. Im Bild ist 1 Kästchen 1 m/s. In jeder Sekunde kommen beide Verschiebungen zusammen. Hängt man die beiden Vektoren aneinander, erhält man die tatsächliche Geschwindigkeit [[→v]]:

~ [[→v]] = [[→b]] + [[→s]] = [[vek 0; 3]] + [[vek 2; 0]] = [[vek 2; 3]]

Geschwindigkeiten addiert man also wie Vektoren. In diesem Lernpfad rechnest du mit Vektoren: addieren, vervielfachen, subtrahieren und kombinieren. Am Ende bestimmst du Punkte auf einer Strecke.""")

T('Vielfache von Vektoren', """Die Fähre kommt in jeder Sekunde um [[→v]] = [[vek 2; 3]] weiter. **Wo ist sie nach 10 Sekunden, vom Anleger aus gesehen?**

[[Klick]]

~ 10 · [[→v]] = [[vek 10 · 2; 10 · 3]] = [[vek 20; 30]]

Die Fähre ist 20 m flussabwärts und 30 m weit über den Fluss gekommen. Der Vektor 10 · [[→v]] zeigt in dieselbe Richtung wie [[→v]], ist aber 10-mal so lang.

> **Vielfaches r · [[→a]]**
> [[Bild mb-vielfach]]
> r · [[→a]] ist immer parallel zu [[→a]] und |r|-mal so lang. Ein negatives r dreht die Richtung um. Für r = 0 entsteht der Nullvektor.

[[Animation vielfach]]

| r > 0: gleiche Richtung | r < 0: Gegenrichtung |
| r > 1: länger als [[→a]] | r < −1: länger als [[→a]] |
| r = 1: derselbe Vektor [[→a]] | r = −1: Gegenvektor −[[→a]] |
| 0 < r < 1: kürzer als [[→a]] | −1 < r < 0: kürzer als [[→a]] |""")

T('Subtrahieren', """Jetzt soll die Fähre genau quer über den Fluss fahren, und zwar mit [[→v]] = [[vek 0; 4]]. Die Strömung [[→s]] = [[vek 2; 0]] bleibt gleich. **Wie muss die Fähre steuern?**

[[Klick]]

[[Bild quer]]

Es muss [[→b]] + [[→s]] = [[→v]] gelten. Also:

~ [[→b]] = [[→v]] − [[→s]] = [[vek 0 − 2; 4 − 0]] = [[vek −2; 4]]

Die Fähre steuert schräg gegen die Strömung: in jeder Sekunde 2 m flussaufwärts und 4 m quer. Die Strömung gleicht das flussaufwärts genau aus.

> **Subtrahieren**
> [[Bild mb-subtrahieren]]
> ~ [[→a]] − [[→b]] = [[→a]] + (−[[→b]])
> Beginnen beide Vektoren im selben Punkt, so führt [[→a]] − [[→b]] von der Spitze von [[→b]] zur Spitze von [[→a]].

[[Bild diff-gegen]]

**So zeichnet man [[→a]] − [[→b]] mit dem Gegenvektor:** Man dreht [[→b]] um und hängt −[[→b]] an die Spitze von [[→a]]. Das Ergebnis führt vom Schaft von [[→a]] zur Spitze von −[[→b]]. Es ist derselbe Vektor wie von der Spitze von [[→b]] zur Spitze von [[→a]] (gestrichelt), nur verschoben.""")

A('Übung 1: Vielfache und Subtrahieren', ['m4-rp-gitter', 'm4-rp-zeichnen', 'm4-rp-param'])

T('Die Parallelogrammregel', """Ein Tanker wird von zwei Schleppbooten aus dem Hafen gezogen. Beide Seile ziehen am Bug P, mit den Kräften [[→F₁]] = [[vek 300; 200]] und [[→F₂]] = [[vek 400; −100]] (in kN). **In welche Richtung zieht die Gesamtkraft den Tanker, und wie groß sind ihre Koordinaten?**

[[Klick]]

[[Bild tanker]]

Beide Kräfte greifen im selben Punkt an, darum zeichnet man beide Vektoren von P aus. Man ergänzt sie zu einem Parallelogramm. Gegenüberliegende Seiten sind derselbe Vektor, also hängt die gestrichelte Kopie von [[→F₂]] genau an der Spitze von [[→F₁]]. Die Gesamtkraft ist darum die Diagonale von P aus:

~ [[→F]] = [[→F₁]] + [[→F₂]] = [[vek 300; 200]] + [[vek 400; −100]] = [[vek 700; 100]]

Der Tanker wird also fast genau nach rechts gezogen, nur leicht nach oben.

> **Parallelogrammregel**
> [[Bild mb-pgregel]]
> Beginnen [[→a]] und [[→b]] im selben Punkt, so ist [[→a]] + [[→b]] die Diagonale des Parallelogramms, die in diesem Punkt beginnt.

[[Klick]]

**Und was ist die zweite Diagonale?**

[[Klick]]

[[Bild diff-diag]]

Im Parallelogramm ABCD mit [[→a]] = [[→AB]] und [[→b]] = [[→AD]] sind beide Rechnungen Diagonalen:

~ [[→AC]] = [[→a]] + [[→b]]
~ [[→DB]] = [[→a]] − [[→b]]""")

T('Drei Kräfte', """Drei Kräfte greifen im selben Punkt P an. Im Bild ist ein Kästchen 100 N, also [[→F₁]] = [[vek 100; 300]], [[→F₂]] = [[vek 400; 100]] und [[→F₃]] = [[vek 100; −300]] (in N). **Wie bestimmt man die Gesamtkraft zeichnerisch und rechnerisch?**

[[Klick]]

[[Bild kraefte3]]

**Zeichnerisch:** Man hängt alle drei Vektoren aneinander. Die Gesamtkraft führt vom Schaft des ersten zur Spitze des letzten Vektors.

**Rechnerisch:** Man addiert Koordinate für Koordinate:

~ [[→F]] = [[→F₁]] + [[→F₂]] + [[→F₃]]
~ = [[vek 100 + 400 + 100; 300 + 100 − 300]] = [[vek 600; 100]]

Beides passt zusammen: In der Zeichnung führt die Gesamtkraft 6 Kästchen nach rechts und 1 Kästchen nach oben.""")

T('Mehrere Rechenarten kombinieren', """Gegeben sind [[→a]] = [[vek 4; 1]], [[→b]] = [[vek 1; −2]] und [[→c]] = [[vek −2; −1]]. **Wie bestimmt man [[→a]] − 2 · [[→b]] + [[→c]] zeichnerisch und rechnerisch?**

[[Klick]]

[[Animation kombi]]

**Zeichnerisch:** Man hängt die Vektoren der Reihe nach aneinander: zuerst [[→a]], dann zweimal den Gegenvektor −[[→b]], zum Schluss [[→c]]. Das Ergebnis führt vom Schaft des ersten zur Spitze des letzten Vektors.

**Rechnerisch:** zuerst das Vielfache, dann Koordinate für Koordinate:

~ [[→a]] − 2 · [[→b]] + [[→c]]
~ = [[vek 4; 1]] − [[vek 2; −4]] + [[vek −2; −1]]
~ = [[vek 4 − 2 − 2; 1 + 4 − 1]] = [[vek 0; 4]]

Achtung beim Vorzeichen: 1 − (−4) = 1 + 4. Beide Wege ergeben [[vek 0; 4]], also 4 nach oben.

> **Vektoren kombinieren**
> Zeichnerisch: alle Vektoren mit Vorzeichen und Vielfachen aneinanderhängen. −2 · [[→b]] heißt zweimal den Gegenvektor −[[→b]]. Rechnerisch: zuerst die Vielfachen, dann Koordinate für Koordinate addieren und subtrahieren.""")

T('Ein Parkettmuster', """Ein Parkettboden besteht aus lauter gleichen Sechsecken. Seine Seiten sind die Vektoren [[→u]] = [[vek 2; −1]], [[→v]] = [[vek 2; 1]] und [[→w]] = [[vek 0; 2]] und ihre Gegenvektoren. **Wie drückt man [[→AH]] durch [[→u]], [[→v]] und [[→w]] aus? Welche Koordinaten hat [[→AH]]?**

[[Bild parkett-weg]]

[[Klick]]

Man sucht einen Weg entlang der Seiten von A nach H, zum Beispiel A → B → C → G → H. Dabei geht man zweimal [[→u]] und zweimal [[→v]]:

~ [[→AH]] = [[→u]] + [[→v]] + [[→u]] + [[→v]] = 2 · [[→u]] + 2 · [[→v]]
~ = 2 · [[vek 2; −1]] + 2 · [[vek 2; 1]]
~ = [[vek 4 + 4; −2 + 2]] = [[vek 8; 0]]

Probe mit Spitze minus Schaft: H − A = [[vek 9 − 1; 2 − 2]] = [[vek 8; 0]].

Ein anderer Weg führt zum selben Ergebnis. Von A über F, E, D und C nach G und H geht man einmal von D nach C, also gegen [[→w]]:

~ [[→w]] + [[→v]] + [[→u]] − [[→w]] + [[→u]] + [[→v]]
~ = 2 · [[→u]] + 2 · [[→v]]

> **Vektoren im Parkettmuster**
> Man geht entlang der Seiten und zählt, wie oft man [[→u]], [[→v]] und [[→w]] geht. Eine Seite gegen ihre Richtung zählt mit Minus. Jeder Weg zwischen denselben zwei Punkten ergibt denselben Vektor.""")

A('Übung 2: Wege im Muster, Kräfte, Kombinieren', ['m4-rp-wege', 'm4-rp-kraefte', 'm4-rp-kombi', 'm4-rp-sechseck'])

T('Der Mittelpunkt einer Strecke', """Zurück zur ersten Fahrt mit [[vek 2; 3]] m/s: Die Fähre startet am Anleger A = (20 | 0) und legt nach 40 Sekunden am anderen Ufer in B = (100 | 120) an (Angaben in m). **Wo ist sie nach der halben Fahrzeit?**

[[Klick]]

Nach der halben Zeit hat sie den halben Weg geschafft: Sie ist im Mittelpunkt M der Strecke AB. Von A aus geht man den halben Vektor [[→AB]]:

~ [[→AB]] = B − A = [[vek 100 − 20; 120 − 0]] = [[vek 80; 120]]
~ M = A + [[1 | 2]] · [[→AB]]
~ = [[vek 20; 0]] + [[vek 40; 60]] = [[vek 60; 60]]

Nach 20 Sekunden ist die Fähre in M = (60 | 60).

[[Klick]]

**Allgemein** gilt für jede Strecke AB:

~ M = A + [[1 | 2]] · [[→AB]] = A + [[1 | 2]] · (B − A)
~ = A + [[1 | 2]] · B − [[1 | 2]] · A
~ = [[1 | 2]] · A + [[1 | 2]] · B
~ = [[1 | 2]] · (A + B)

> **Mittelpunktsformel**
> [[Bild mb-mitte]]
> ~ M = A + [[1 | 2]] · [[→AB]] = [[1 | 2]] · (A + B)
> In Worten: Man addiert die beiden Punkte und halbiert. Jede Koordinate von M ist der Mittelwert der Koordinaten von A und B.

**Probe mit der Mittelpunktsformel:**

~ M = [[1 | 2]] · (A + B) = [[1 | 2]] · [[vek 20 + 100; 0 + 120]]
~ = [[1 | 2]] · [[vek 120; 120]] = [[vek 60; 60]] ✓""")

T('Teilungspunkte', """Die Fähre fährt in 40 Sekunden vom Anleger A = (20 | 0) nach B = (100 | 120). **Wo ist die Fähre nach 10 Sekunden, also nach einem Viertel der Fahrzeit? Und wo nach einem beliebigen Bruchteil t des Weges?**

[[Klick]]

[[Animation teilung]]

Nach einem Viertel der Zeit hat die Fähre ein Viertel des Weges geschafft:

~ T = A + 0,25 · [[→AB]] = [[vek 20; 0]] + [[vek 20; 30]] = [[vek 40; 30]]

Der Punkt T teilt die Strecke AB im Verhältnis 1 : 3. Genauso kommt man zu jedem anderen Bruchteil des Weges:

> **Punkte der Strecke AB**
> [[Bild mb-teilung]]
> ~ X = A + t · [[→AB]] mit 0 ≤ t ≤ 1
> t = 0 ergibt A, t = 1 ergibt B, t = 0,5 den Mittelpunkt. Jedes t zwischen 0 und 1 ergibt einen Punkt der Strecke.

**Ausblick:** Lässt man für t alle reellen Zahlen zu, also auch negative und größere als 1, entsteht nicht nur die Strecke, sondern die ganze Gerade durch A und B. Das ist die Parameterform einer Geraden.""")

A('Übung 3: Mittelpunkt und Teilungspunkte', ['m4-rp-mitte', 'm4-rp-teilung'])

T('Das Wichtigste auf einen Blick', """[[Bild rp-ueberblick]]

| Begriff | Bedeutung und Beispiel |
| Parallelogramm­regel | [[→a]] + [[→b]] ist die Diagonale vom gemeinsamen Schaft aus |
| Mehrere Vektoren | aneinander­hängen; rechnerisch Koordinate für Koordinate |
| Vielfaches r · [[→a]] | parallel zu [[→a]], |r|-mal so lang, für negatives r in die Gegenrichtung |
| Subtrahieren | [[→a]] − [[→b]] = [[→a]] + (−[[→b]]), von der Spitze von [[→b]] zur Spitze von [[→a]] |
| Kombinieren | z. B. [[→a]] − 2 · [[→b]] + [[→c]]: zweimal −[[→b]] anhängen, rechnerisch zuerst die Vielfachen |
| Parkettmuster | Weg entlang der Seiten, gegen die Richtung mit Minus, z. B. [[→AH]] = 2 · [[→u]] + 2 · [[→v]] |
| Mittelpunkt | M = A + [[1 | 2]] · [[→AB]] = [[1 | 2]] · (A + B) |
| Teilungspunkt | X = A + t · [[→AB]] mit 0 ≤ t ≤ 1, z. B. t = 0,25 nach einem Viertel |
| im Kontext | Geschwindig­keiten und Kräfte addiert man wie Vektoren |

**Typische Fehler:** [[→a]] − [[→b]] in die falsche Richtung zeichnen; bei −2 · [[→b]] nur einmal −[[→b]] anhängen; beim Mittelpunkt nur die Hälfte von [[→AB]] angeben und A vergessen; den Teilungspunkt von B statt von A aus berechnen.""")

A('Selbsttest', ['m4-rp-st-2aus5', 'm4-rp-st-faehre'])

PFADE.append({'id': 'v-m4-rechnen', 'm': 4, 'v': 11, 'neu': 'Fassung 11: Beim Mittelpunkt steht zuerst das Beispiel mit der Fähre, dann die allgemeine Formel. Die Merkbox „Mehrere Vektoren addieren“ ist in der Merkbox „Vektoren kombinieren“ aufgegangen. Fassung 10: Mittelpunkt im Überblicksbild als ½ · (A + B). Fassung 9: Punkte, Vektoren und Gleichungen gibst du in mathematischer Schreibweise ein. Fassung 8: Neue Reihenfolge (zuerst alles zur Fähre, dann Tanker und Kräfte), neue Aufgabe zu Wegen im Parkettmuster mit Gegenvektoren, ohne „Punkt gegeben, Zahl gesucht“ (kommt bei den Geraden), Bilder neben dem Text, Summe überall grün und Differenz rot, weniger Aufgaben, neue Aufgabe „Von Zahlen zu Buchstaben“. Fassung 7: Merkboxen mit allgemeiner Skizze. Fassung 6: neuer Titel „Rechnen mit Vektoren“ (vorher „Rechnen mit Pfeilen“), überall „Vektor“ statt „Pfeil“, drei Kräfte zeichnerisch und rechnerisch, neuer Schritt „Mehrere Rechenarten kombinieren“ mit Animation a − 2b + c, neues Parkettmuster, Mittelpunktsformel zuerst allgemein und dann auf zwei Arten, neuer Schritt „Punkt gegeben, Zahl gesucht“ (auch negativ), neue Aufgaben dazu, Eingaben als Spaltenvektor bzw. Punkt. Fassung 5: neue Aufgaben „Kräfte aus dem Gitter“ und „Diagonalen im Sechseck“. Fassung 4: Punkte in Rechnungen als Spaltenvektor, neue Zeichenaufgabe „Summe und Differenz zeichnen“. Fassung 3: Übersichtsbild im Wichtigsten. Fassung 2: Parallelogrammregel mit einem Tanker und zwei Schleppbooten, Vielfache mit Tabelle aller Fälle, Subtrahieren mit Gegenvektor und zweiter Diagonale.',
              'titel': 'Rechnen mit Vektoren',
              'beschr': 'Fähre auf dem Fluss: Geschwindigkeiten addieren, Parallelogrammregel am Tanker, drei Kräfte zeichnerisch und rechnerisch, Vielfache mit Animation, Subtrahieren als zweite Diagonale, '
                        'a − 2b + c zeichnerisch und rechnerisch (Animation), Parkettmuster, Mittelpunktsformel, Teilungspunkte X = A + t · AB mit Animation (AG 3.3). Etwa 50 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 4  Länge, Parallelität und Orthogonalität (AG 3.2, AG 3.3, AG 3.5)
#    Roter Faden: Spielfeld 15 m × 10 m auf einer Wiese abstecken, A = (8 | 2), B = (20 | 11), Weg w = (4; 3),
#    AD = (−6; 8), D = (2 | 10), C = (14 | 19). Maturakatalog (Stand Nov. 2024): Skalarprodukt geometrisch nur a · b = 0;
#    Länge und Einheitsvektor stehen nicht im Katalog, Länge bleibt (Pythagoras, Bewegungsaufgaben), Einheitsvektor entfällt.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Auf einer Wiese soll ein Spielfeld abgesteckt werden: ein Rechteck, 15 m lang und 10 m breit. Die lange Seite soll entlang des schrägen Weges verlaufen. Zwei Pflöcke stehen schon, A = (8 | 2) und B = (20 | 11), Angaben in m. **Ist AB wirklich 15 m lang? Ist AB parallel zum Weg? Und wo kommen die anderen zwei Pflöcke hin?**

[[Klick]]

[[Bild spielfeld]]

Der Vektor von A nach B ist

~ [[→AB]] = B − A = [[vek 12; 9]]

Alle drei Fragen lassen sich mit Vektoren beantworten. In diesem Lernpfad berechnest du die Länge eines Vektors und prüfst, ob zwei Vektoren parallel sind oder einen rechten Winkel bilden.""")

T('Die Länge eines Vektors', """Die Pflöcke stehen in A = (8 | 2) und B = (20 | 11), Angaben in m. **Wie lang ist die Strecke von A nach B?**

[[Klick]]

[[Bild laenge]]

Der Vektor [[→AB]] = [[vek 12; 9]] geht 12 m nach rechts und 9 m nach oben. Mit diesen beiden Strecken bildet er ein rechtwinkeliges Dreieck. Nach dem Satz des Pythagoras gilt:

~ |[[→AB]]| = √(12² + 9²) = √(144 + 81)
~ = √225 = 15

Die Seite ist also wirklich 15 m lang. Die senkrechten Striche bedeuten „Länge von“, man sagt auch Betrag.

> **Länge (Betrag) eines Vektors**
> [[Bild mb-laenge]]
> ~ |[[→a]]| = √(a₁² + a₂²)
> a₁ und a₂ sind die Koordinaten von [[→a]]. Die Länge von [[→AB]] ist der Abstand der Punkte A und B.""")

T('Parallele Vektoren', """Der Weg verläuft in Richtung [[→w]] = [[vek 4; 3]]. Die Pflöcke stehen in A = (8 | 2) und B = (20 | 11). **Ist die Seite AB parallel zum Weg?**

[[Klick]]

Parallele Vektoren entstehen durch Vielfache, wie im [[Lernpfad: Rechnen mit Vektoren]]. Gibt es also eine Zahl r mit [[→AB]] = r · [[→w]]?

~ [[vek 12; 9]] = 3 · [[vek 4; 3]]

Beide Koordinaten haben denselben Faktor 3, denn 12 : 4 = 3 und 9 : 3 = 3. Die Seite AB ist parallel zum Weg. Dafür gibt es das Zeichen ∥:

~ [[vek 12; 9]] ∥ [[vek 4; 3]]

So schreibt man es auch an, wenn man einen Vektor kürzt: Hier wurden beide Koordinaten durch 3 dividiert. Der Vektor wird kürzer, seine Richtung bleibt gleich.

> **Parallelitätskriterium**
> [[Bild mb-parallel]]
> ~ [[→a]] ∥ [[→b]] genau dann, wenn [[→b]] = r · [[→a]]
> r ist eine Zahl ungleich 0. Das gilt für Vektoren, die nicht der Nullvektor sind. Das Zeichen ∥ bedeutet „ist parallel zu“.

| Vektor | [[+]] Vergleich mit [[→w]] | [[+]] parallel? |
| [[vek 12; 9]] | 3 · [[→w]] | ja |
| [[vek −8; −6]] | −2 · [[→w]] | ja, Gegenrichtung |
| [[vek 12; 8]] | 12 : 4 = 3, aber 8 : 3 ≈ 2,67 | nein |""")

A('Übung 1: Länge und Parallelität', ['m4-ln-laenge', 'm4-ln-abstand', 'm4-ln-parallel'])

T('Der rechte Winkel', """Die lange Seite des Spielfelds ist [[→AB]] = [[vek 12; 9]] mit A = (8 | 2). Für die kurze Seite schlägt jemand vor, von A aus um [[→AD]] = [[vek −6; 8]] weiterzugehen. **Entsteht bei A ein rechter Winkel?**

[[Klick]]

Auf der Wiese kann man den Winkel nur ungenau messen. Mit Vektoren geht es exakt: Man berechnet das Skalarprodukt aus dem [[Lernpfad: Vektoren als Zahlentupel]].

~ [[→AB]] · [[→AD]] = 12 · (−6) + 9 · 8 = −72 + 72 = 0

Das Skalarprodukt ist 0. Genau dann stehen die beiden Vektoren normal aufeinander, bei A ist also ein rechter Winkel. Die Seite AD ist außerdem √(36 + 64) = 10 m lang, wie geplant.

> **Orthogonalitätskriterium**
> [[Bild mb-normal]]
> ~ [[→a]] ⊥ [[→b]] genau dann, wenn [[→a]] · [[→b]] = 0
> Das gilt für Vektoren, die nicht der Nullvektor sind. Das Zeichen ⊥ bedeutet „steht normal auf“. Statt normal sagt man auch orthogonal.

[[Animation normal]]""")

T('Für Interessierte: Warum gerade das Skalarprodukt?', """Dieser Schritt ist freiwillig. Für die Matura genügt die Regel aus dem Schritt davor: [[→a]] und [[→b]] stehen genau dann normal aufeinander, wenn [[→a]] · [[→b]] = 0 ist.

**Warum ist das Skalarprodukt genau bei einem rechten Winkel 0?**

[[Klick]]

[[Bild normdreieck]]

[[→a]] und [[→b]] beginnen im selben Punkt. Der Vektor [[→b]] − [[→a]] verbindet ihre Spitzen, so entsteht ein Dreieck. Nach dem Satz des Pythagoras und seiner Umkehrung ist der Winkel zwischen [[→a]] und [[→b]] genau dann ein rechter, wenn gilt:

~ |[[→b]] − [[→a]]|² = |[[→a]]|² + |[[→b]]|²

In Koordinaten heißt das:

~ (b₁ − a₁)² + (b₂ − a₂)²
~ = a₁² + a₂² + b₁² + b₂²

Mit der binomischen Formel ist (b₁ − a₁)² = b₁² − 2a₁b₁ + a₁², bei der zweiten Klammer genauso. Dann fallen auf beiden Seiten alle Quadrate weg:

~ −2a₁b₁ − 2a₂b₂ = 0 | : (−2)
~ a₁b₁ + a₂b₂ = 0

Links steht genau das Skalarprodukt [[→a]] · [[→b]]. Im Bild ist [[→a]] = [[vek 4; 2]] und [[→b]] = [[vek −1; 2]]. Dann ist |[[→a]]|² = 20, |[[→b]]|² = 5 und |[[→b]] − [[→a]]|² = 25, also gilt 20 + 5 = 25. Das Skalarprodukt ist 4 · (−1) + 2 · 2 = 0.""")

T('Die Kippregel', """**Wie findet man einen Vektor, der normal auf [[→w]] = [[vek 4; 3]] steht, ohne zu probieren?**

[[Klick]]

[[Bild kipp]]

Man vertauscht die beiden Koordinaten und ändert bei einer davon das Vorzeichen. Aus [[vek 4; 3]] wird so [[vek −3; 4]] oder [[vek 3; −4]].

~ [[vek 4; 3]] · [[vek −3; 4]] = −12 + 12 = 0

Der Vektor [[vek −3; 4]] ist um 90° nach links gekippt, [[vek 3; −4]] nach rechts. Das klappt bei jedem Vektor, denn a₁ · (−a₂) + a₂ · a₁ = 0.

> **Kippregel**
> [[Bild mb-kipp]]
> Man vertauscht die beiden Koordinaten und ändert bei einer davon das Vorzeichen. Der neue Vektor steht normal auf dem alten.
> ~ [[vek a₁; a₂]] ⊥ [[vek −a₂; a₁]] (nach links gekippt)
> ~ [[vek a₁; a₂]] ⊥ [[vek a₂; −a₁]] (nach rechts gekippt)
> Einen Vektor, der normal auf [[→a]] steht, nennt man Normalvektor von [[→a]]. Jedes Vielfache davon ist auch ein Normalvektor.""")

T('Das Spielfeld abstecken', """Die Pflöcke A = (8 | 2) und B = (20 | 11) stehen, [[→AB]] = [[vek 12; 9]] ist 15 m lang. Die kurze Seite soll 10 m lang sein und von A aus nach links zeigen, also vom Weg weg. **Wo kommen die Pflöcke D und C hin?**

[[Klick]]

| Schritt | [[+]] Rechnung |
| Richtung kürzen | [[→AB]] = [[vek 12; 9]] ∥ [[vek 4; 3]] |
| nach links kippen | [[vek −3; 4]] steht normal auf [[vek 4; 3]] |
| Länge berechnen | √(9 + 16) = √25 = 5, also 5 m |
| auf 10 m bringen | [[→AD]] = 2 · [[vek −3; 4]] = [[vek −6; 8]] |
| Pflock D | D = A + [[→AD]] = [[vek 8 − 6; 2 + 8]] = [[vek 2; 10]] |
| Pflock C | C = B + [[→AD]] = [[vek 20 − 6; 11 + 8]] = [[vek 14; 19]] |

[[Klick]]

[[Bild spielfeld2]]

Das ist genau der Vorschlag [[→AD]] = [[vek −6; 8]] von vorhin. Zur Kontrolle: C = D + [[→AB]] = [[vek 2 + 12; 10 + 9]] = [[vek 14; 19]].""")

A('Übung 2: Rechte Winkel und Kippregel', ['m4-ln-normal', 'm4-ln-kipp', 'm4-ln-param'])

T('Das Wichtigste auf einen Blick', """[[Bild ln-ueberblick]]

| Begriff | Bedeutung und Beispiel |
| Länge (Betrag) | |[[→a]]| = √(a₁² + a₂²), z. B. |[[→AB]]| = √(12² + 9²) = 15 |
| parallel | [[→b]] = r · [[→a]], z. B. [[vek 12; 9]] = 3 · [[vek 4; 3]], kurz [[vek 12; 9]] ∥ [[vek 4; 3]] |
| normal (orthogonal) | [[→a]] · [[→b]] = 0, z. B. [[vek 12; 9]] · [[vek −6; 8]] = 0 |
| Kippregel | Koordinaten tauschen, bei einer das Vorzeichen ändern, z. B. [[vek 4; 3]] ⊥ [[vek −3; 4]] und [[vek 4; 3]] ⊥ [[vek 3; −4]] |
| Normalvektor | ein Vektor, der normal auf [[→a]] steht |

**Typische Fehler:** bei der Länge die Koordinaten addieren (12 + 9 statt √(12² + 9²)); (−8)² = −64 rechnen; beim Kippen nur das Vorzeichen ändern, ohne die Koordinaten zu vertauschen; parallel und normal verwechseln: Ein Vielfaches ist parallel, ein Skalarprodukt 0 bedeutet normal.""")

A('Selbsttest', ['m4-ln-st-zuord', 'm4-ln-buchst', 'm4-ln-st-robot'])

PFADE.append({'id': 'v-m4-normal', 'm': 4, 'v': 11, 'neu': 'Fassung 11: Punkte, Vektoren und Gleichungen gibst du in mathematischer Schreibweise ein. Fassung 10: Bilder neben dem Text, Farben wie in den Merkboxen, neue Aufgabe „Von Zahlen zu Buchstaben“. Fassung 9: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 8: Merkboxen mit allgemeiner Skizze. Fassung 7: Verweis auf den umbenannten Lernpfad „Rechnen mit Vektoren“, „Vektoren“ statt „Pfeile“. Fassung 6: Die Kipprichtung bleibt offen: Beim Kippen zählen beide Richtungen, im Wichtigsten stehen beide Normalvektoren. Fassung 5: Punkte in Rechnungen als Spaltenvektor. Fassung 4: Übersichtsbild im Wichtigsten (Länge, parallel, normal). Fassung 3: Die Begründung des Skalarprodukts ist als „Für Interessierte“ gekennzeichnet, die Merkbox zur Kippregel sagt die Regel auch in Worten, die Länge wird nur als Endergebnis abgefragt. Fassung 2: Jede Folie nennt ihre Angabe selbst (Punkte, Gleichungen), damit man sie gut präsentieren kann. Fassung 1: Spielfeld auf der Wiese abstecken mit Länge, Parallelität, rechtem Winkel und Kippregel.',
              'titel': 'Länge, Parallelität und Orthogonalität',
              'beschr': 'Spielfeld auf der Wiese abstecken: Länge eines Vektors mit Pythagoras, Parallelitätskriterium b = r · a, Orthogonalitätskriterium a · b = 0 '
                        'mit Animation und Begründung, Kippregel und Normalvektor, Rechteck ergänzen (AG 3.2, AG 3.3, AG 3.5). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 5  Geraden in Parameterform (AG 3.4): Parameterdarstellung, nicht eindeutig, Punkt auf der Geraden, Bewegungsaufgaben
#    Roter Faden: Segelboot auf dem See, um 10 Uhr in P = (2 | 1), r = (3; 4) km pro Stunde (5 km/h), Boje B = (11 | 13) um 13 Uhr,
#    Insel I = (5 | 7) nicht auf dem Kurs. Lage zweier Geraden kommt in einen eigenen Lernpfad (kompakt halten).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein Segelboot fährt mit festem Kurs über einen See. Um 10 Uhr ist es im Punkt P = (2 | 1), in jeder Stunde kommt es um [[→r]] = [[vek 3; 4]] weiter (Angaben in km). **Wo ist das Boot um 12 Uhr? Und wo war es um 9 Uhr?**

[[Klick]]

[[Bild see]]

Um 12 Uhr, also 2 Stunden nach 10 Uhr, ist es um 2 · [[→r]] weitergekommen. Um 9 Uhr war es eine Stunde zurück, also um (−1) · [[→r]]:

~ [[vek 2; 1]] + 2 · [[vek 3; 4]] = [[vek 8; 9]]
~ [[vek 2; 1]] + (−1) · [[vek 3; 4]] = [[vek −1; −3]]

Alle diese Orte liegen auf einer Geraden, dem Kurs des Bootes. In diesem Lernpfad beschreibst du Geraden mit Vektoren, prüfst, ob ein Punkt auf einer Geraden liegt, und löst Bewegungsaufgaben.""")

T('Die Parameterdarstellung', """Statt 2 oder −1 kann man jede Zahl t einsetzen: t Stunden nach 10 Uhr ist das Boot im Punkt X = P + t · [[→r]]. **Welche Punkte erhält man, wenn t alle reellen Zahlen durchläuft?**

[[Klick]]

| t | [[+]] Uhrzeit | [[++]] Punkt X |
| −1 | 9 Uhr | (−1 | −3) |
| 0 | 10 Uhr | (2 | 1) = P |
| 1,5 | 11:30 Uhr | (6,5 | 7) |
| 2 | 12 Uhr | (8 | 9) |

[[Klick]]

[[Animation gerade]]

Zu jedem t gehört genau ein Punkt X. Durchläuft t alle reellen Zahlen, auch negative Zahlen und Kommazahlen, so erhält man alle Punkte der Geraden g durch P in Richtung [[→r]].

> **Parameterdarstellung einer Geraden**
> [[Bild mb-param]]
> ~ g: X = P + t · [[→r]] mit t ∈ ℝ
> P ist ein Punkt der Geraden, [[→r]] ein Richtungsvektor, t heißt Parameter. ℝ steht für die reellen Zahlen.""")

T('Viele Darstellungen derselben Geraden', """Das Segelboot fährt auf g: X = [[vek 2; 1]] + t · [[vek 3; 4]]. **Kann man den Kurs des Bootes auch anders beschreiben?**

[[Klick]]

Ja. Als Punkt eignet sich jeder Punkt der Geraden, zum Beispiel Q = (8 | 9). Als Richtungsvektor eignet sich jedes Vielfache von [[→r]] außer dem Nullvektor, zum Beispiel [[vek −3; −4]].

| Parameterdarstellung | [[+]] verwendet |
| X = [[vek 2; 1]] + t · [[vek 3; 4]] | P und [[→r]] |
| X = [[vek 8; 9]] + t · [[vek 3; 4]] | Q und [[→r]] |
| X = [[vek 2; 1]] + t · [[vek −3; −4]] | P und −[[→r]] |

[[Klick]]

Alle drei beschreiben dieselbe Gerade. Nur passt t dann nicht mehr zur Uhrzeit.

Kennt man nur die Punkte P und Q, nimmt man [[→PQ]] als Richtungsvektor. Geht es nur um die Gerade, darf man ihn kürzen: [[→PQ]] = [[vek 6; 8]] ∥ [[vek 3; 4]]. Bei Bewegungsaufgaben darf man das nicht.

> **Gerade durch zwei Punkte A und B**
> [[Bild mb-zweipunkte]]
> ~ g: X = A + t · [[→AB]]
> Für 0 ≤ t ≤ 1 erhält man nur die Strecke AB, wie bei den Teilungspunkten im [[Lernpfad: Rechnen mit Vektoren]].""")

A('Übung 1: Parameterdarstellung', ['m4-gp-punkte', 'm4-gp-ablesen', 'm4-gp-zwei', 'm4-gp-gleich'])

T('Liegt ein Punkt auf der Geraden?', """Das Segelboot fährt auf g: X = [[vek 2; 1]] + t · [[vek 3; 4]] (t in Stunden nach 10 Uhr). **Liegt die Insel I = (5 | 7) genau auf dem Kurs des Boots? Und die Boje B = (11 | 13)?**

[[Klick]]

[[Bild boje]]

Man setzt den Punkt für X ein und berechnet t aus jeder Koordinate.

**Insel I = (5 | 7):**

~ [[vek 5; 7]] = [[vek 2; 1]] + t · [[vek 3; 4]]
~ 5 = 2 + 3t, also t = 1
~ 7 = 1 + 4t, also t = 1,5

Die beiden Koordinaten ergeben verschiedene Werte für t. Die Insel liegt nicht auf g, kurz: I ∉ g. Das Boot fährt an der Insel vorbei.

[[Klick]]

**Boje B = (11 | 13):**

~ [[vek 11; 13]] = [[vek 2; 1]] + t · [[vek 3; 4]]
~ 11 = 2 + 3t, also t = 3
~ 13 = 1 + 4t, also t = 3

Beide Koordinaten ergeben t = 3. Die Boje liegt auf g, kurz: B ∈ g. Das Boot erreicht sie 3 Stunden nach 10 Uhr, also um 13 Uhr.

> **Punkt auf der Geraden**
> Ein Punkt liegt auf g, wenn beide Koordinaten dasselbe t ergeben.
> | Schreibweise | Bedeutung |
> | B ∈ g | B liegt auf g. |
> | I ∉ g | I liegt nicht auf g. |

Mit diesem t kann man auch eine fehlende Koordinate berechnen. Der Steg S = (x | 7) liegt am Kurs: Aus 7 = 1 + 4t folgt t = 1,5, also ist x = 2 + 3 · 1,5 = 6,5.""")

T('Bewegungsaufgaben', """Das Segelboot fährt auf g: X = [[vek 2; 1]] + t · [[vek 3; 4]], t in Stunden, Angaben in km. **Wie schnell fährt das Boot? Und worauf muss man bei Bewegungsaufgaben achten?**

[[Klick]]

In jeder Stunde kommt das Boot um den Vektor [[→r]] weiter. Die Länge dieses Vektors entspricht der Geschwindigkeit:

~ |[[→r]]| = √(3² + 4²) = √25 = 5

Das Boot legt in jeder Stunde 5 km zurück, es fährt also 5 km/h.

> **Richtungsvektor = Geschwindigkeitsvektor [[→v]]**
> Wird t in Zeiteinheiten gemessen (Sekunden, Minuten, Stunden), dann gibt der Richtungsvektor an, wie weit sich das Objekt in einer Zeiteinheit bewegt. Er heißt dann **Geschwindigkeitsvektor** [[→v]], seine Länge entspricht der Geschwindigkeit:
> ~ X = P + t · [[→v]]
> ~ Geschwindigkeit = |[[→v]]|

| Frage | Rechnung |
| Wo ist das Objekt nach t Stunden? | t in X = P + t · [[→r]] einsetzen |
| Wann ist es im Punkt Q? | Q für X einsetzen, t berechnen |
| Kommt es durch den Punkt R? | R einsetzen: dasselbe t aus beiden Koordinaten? |
| Wie schnell ist es? | Länge des Richtungsvektors |

**Achtung:** Bei Bewegungsaufgaben darf man den Richtungsvektor nicht kürzen oder vervielfachen. Mit [[vek 6; 8]] statt [[vek 3; 4]] wäre das Boot doppelt so schnell, und t würde nicht mehr zur Uhrzeit passen.""")

A('Übung 2: Punkte und Bewegungen', ['m4-gp-liegt', 'm4-gp-fehlt'])

T('Das Wichtigste auf einen Blick', """| Begriff | Bedeutung und Beispiel |
| Parameter­darstellung | g: X = P + t · [[→r]] mit t ∈ ℝ, P Punkt, [[→r]] Richtungs­vektor [[Skizze wk-param]] |
| Gerade durch A und B | X = A + t · [[→AB]], für 0 ≤ t ≤ 1 nur die Strecke AB [[Skizze wk-strecke]] |
| nicht eindeutig | jeder Punkt von g und jedes Vielfache von [[→r]] außer dem Nullvektor passen [[Skizze wk-eindeutig]] |
| Punkt auf g? | einsetzen: beide Koordinaten ergeben dasselbe t, dann Q ∈ g; verschiedene t, dann R ∉ g [[Skizze wk-punkt]] |
| Bewegung | t in Zeiteinheiten: Richtungs­vektor = Geschwindigkeits­vektor [[→v]], Geschwindigkeit |[[→v]]| [[Skizze wk-bewegung]] |

**Typische Fehler:** Punkt und Richtungsvektor verwechseln; beim Prüfen nur aus einer Koordinate t ausrechnen; bei Bewegungsaufgaben den Richtungsvektor kürzen; vergessen, dass negative t Zeiten vor dem Start bedeuten.""")

A('Selbsttest', ['m4-gp-buchst', 'm4-gp-st-2aus5', 'm4-gp-st-drohne'])

PFADE.append({'id': 'v-m4-param', 'm': 4, 'v': 10, 'neu': 'Fassung 10: Punkte, Vektoren und Gleichungen gibst du in mathematischer Schreibweise ein. Fassung 9: Hinweis, dass man den Richtungsvektor bei Bewegungsaufgaben nicht kürzen darf. Fassung 8: Bilder neben dem Text, neue Aufgabe „Von Zahlen zu Buchstaben“, weniger Aufgaben. Fassung 7: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 6: Parameterwerte t in der Skizze, Insel und Boje getrennt gerechnet (I ∉ g, B ∈ g), Geschwindigkeit in eigener Zeile, kleine Skizzen im „Wichtigsten“, Aufgabe „Liegt der Punkt auf g?“ mit Antwortsatz. Fassung 5: Merkboxen mit allgemeiner Skizze. Fassung 4: Verweis auf den umbenannten Lernpfad „Rechnen mit Vektoren“. Fassung 3: Punkte in Rechnungen als Spaltenvektor, Merkbox „Richtungsvektor = Geschwindigkeitsvektor“, neue Aufgabe „Parameterwerte finden“. Fassung 2: Jede Folie nennt ihre Angabe selbst (Punkte, Gleichungen), damit man sie gut präsentieren kann. Fassung 1: Segelboot auf dem See mit Parameterdarstellung, Punkt auf der Geraden und Bewegungsaufgaben.',
              'titel': 'Geraden in Parameterform',
              'beschr': 'Segelboot auf dem See: Parameterdarstellung X = P + t · r mit Animation, viele Darstellungen derselben Geraden, Gerade durch zwei Punkte, '
                        'liegt ein Punkt auf der Geraden, fehlende Koordinate, Bewegungsaufgaben mit Geschwindigkeit (AG 3.4). Etwa 40 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 6  Lage zweier Geraden (AG 3.4, AG 3.3): schneidend, parallel, ident, Schnittpunkt, Treffen bei Bewegungen, rechter Winkel
#    Roter Faden: Segelboot g: X = (2 | 1) + t · (3; 4) und Motorboot h: X = (6 | 13) + s · (2; −4), Stunden nach 10 Uhr,
#    Schnittpunkt S = (8 | 9) mit t = 2 (12 Uhr) und s = 1 (11 Uhr): kein Zusammenstoß. Kajak k parallel, Ruderboot m ident.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Auf dem See aus dem [[Lernpfad: Geraden in Parameterform]] ist um 10 Uhr auch ein Motorboot unterwegs. Das Segelboot fährt auf g: X = [[vek 2; 1]] + t · [[vek 3; 4]], das Motorboot auf h: X = [[vek 6; 13]] + s · [[vek 2; −4]], t und s jeweils in Stunden nach 10 Uhr. **Kreuzen sich die Kurse? Und stoßen die Boote zusammen?**

[[Klick]]

[[Bild zweiboote]]

Die Kurse sind zwei Geraden. Ein gemeinsamer Punkt kann auf g zu einem anderen Parameterwert gehören als auf h. Darum verwendet man für die zweite Gerade einen anderen Buchstaben, hier s statt t.

In diesem Lernpfad bestimmst du, wie zwei Geraden zueinander liegen, berechnest Schnittpunkte und prüfst, ob sich zwei Bewegungen wirklich treffen.""")

T('Drei mögliche Lagen', """**Wie können zwei Geraden in der Ebene zueinander liegen?**

[[Klick]]

[[Bild lagen]]

Ob zwei Geraden g: X = P + t · [[→a]] und h: X = Q + s · [[→b]] einander schneiden, erkennt man an den Richtungsvektoren:

> **Lage zweier Geraden**
> | Lage | gemein­same Punkte | Richtungs­vektoren |
> | schnei­dend | genau einer: Schnitt­punkt S | nicht parallel |
> | parallel und ver­schie­den | keiner | parallel, Q ∉ g |
> | ident | unend­lich viele | parallel, Q ∈ g |
> Auch idente Geraden sind zueinander parallel. Haben zwei parallele Geraden keinen gemeinsamen Punkt, sagt man darum „parallel und verschieden“.

Ob die Richtungsvektoren parallel sind, prüft man mit dem **Parallelitätskriterium** aus dem [[Lernpfad: Länge, Parallelität und Orthogonalität]]: Gibt es eine Zahl r mit [[→b]] = r · [[→a]]?

Beim Segelboot und beim Motorboot müsste [[vek 2; −4]] = r · [[vek 3; 4]] gelten. Aus der 1. Koordinate folgt r = [[2 | 3]], aus der 2. Koordinate r = −1. Es gibt kein solches r, die Richtungsvektoren sind nicht parallel. Die Kurse schneiden einander.""")

T('Parallel: verschieden oder ident?', """Das Segelboot fährt auf g: X = [[vek 2; 1]] + t · [[vek 3; 4]], ein Kajak auf k: X = [[vek 2; 5]] + u · [[vek 6; 8]], ein Ruderboot auf m: X = [[vek 5; 5]] + u · [[vek −3; −4]]. Die Startpunkte sind K = (2 | 5) und R = (5 | 5). **Wie liegen diese beiden Kurse zum Kurs des Segelboots?**

[[Klick]]

Nach dem Parallelitätskriterium sind beide Richtungsvektoren Vielfache von [[vek 3; 4]], denn [[vek 6; 8]] = 2 · [[vek 3; 4]] und [[vek −3; −4]] = −1 · [[vek 3; 4]]. Die Kurse sind also parallel. Sind sie verschieden oder sogar ident? Dazu prüft man: Liegt der bekannte Punkt der anderen Geraden auch auf g?

[[Bild lage-pi]]

**Kajak:** K = (2 | 5) in g einsetzen.

~ [[vek 2; 5]] = [[vek 2; 1]] + t · [[vek 3; 4]]
~ 2 = 2 + 3t, also t = 0
~ 5 = 1 + 4t, also t = 1

Verschiedene t: K ∉ g. Die Kurse k und g sind parallel und verschieden. Das Kajak kreuzt den Kurs des Segelboots nie.

[[Klick]]

**Ruderboot:** R = (5 | 5) in g einsetzen.

~ [[vek 5; 5]] = [[vek 2; 1]] + t · [[vek 3; 4]]
~ 5 = 2 + 3t, also t = 1
~ 5 = 1 + 4t, also t = 1

Gleiches t: R ∈ g. Die Kurse m und g sind ident, sie haben unendlich viele gemeinsame Punkte. Das Ruderboot fährt auf demselben Kurs wie das Segelboot, nur in die Gegenrichtung.""")

A('Übung 1: Lage erkennen', ['m4-lg-pruef', 'm4-lg-parallel'])

T('Den Schnittpunkt berechnen', """Das Segelboot fährt auf g: X = [[vek 2; 1]] + t · [[vek 3; 4]], das Motorboot auf h: X = [[vek 6; 13]] + s · [[vek 2; −4]]. **Wo kreuzen sich die Kurse von Segelboot und Motorboot?**

[[Klick]]

Im Schnittpunkt gelten beide Gleichungen. Man setzt sie gleich:

~ [[vek 2; 1]] + t · [[vek 3; 4]] = [[vek 6; 13]] + s · [[vek 2; −4]]

Jede Koordinate liefert eine Gleichung. Man schreibt beide so untereinander, wie sie dastehen:

~ I: 2 + 3t = 6 + 2s | · 2
~ II: 1 + 4t = 13 − 4s

Nach · 2 steht in I +4s und in II −4s. Addiert man die beiden Gleichungen, fällt s weg:

~ I: 4 + [[leer 1]]6t = 12 + 4s
~ II: 1 + [[leer 1]]4t = 13 − 4s
~ I + II: 5 + 10t = 25 | − 5
~ 10t = 20 | : 10
~ t = 2

t = 2 in g einsetzen:

~ S = [[vek 2; 1]] + 2 · [[vek 3; 4]] = [[vek 8; 9]]

Probe: s aus I berechnen. 2 + 3 · 2 = 6 + 2s ergibt 8 = 6 + 2s, also s = 1. Eingesetzt in h: [[vek 6; 13]] + 1 · [[vek 2; −4]] = [[vek 8; 9]] ✓

> **Schnittpunkt zweier Geraden**
> Man setzt die Parameterdarstellungen gleich. Jede Koordinate liefert eine Gleichung, I und II. Man multipliziert so, dass beim Addieren ein Parameter wegfällt, und berechnet den anderen. Diesen setzt man in seine Gerade ein: t in g, s in h.

**Mit Technologie** bekommst du t = 2 und s = 1:
• **GeoGebra (CAS):** Löse({2 + 3t = 6 + 2s, 1 + 4t = 13 - 4s}, {t, s})
• **TI-Nspire CAS:** solve({2+3t=6+2s, 1+4t=13-4s},{t,s})
• **ClassPad II:** solve({2+3t=6+2s, 1+4t=13-4s},{t,s})

Gibt es keinen Schnittpunkt, hat das System keine Lösung: [[GeoGebra: GeoGebra zeigt { }.]] [[TI-Nspire: Der TI-Nspire zeigt „false“.]] [[ClassPad: Der ClassPad zeigt „No Solution“.]]""")

T('Kreuzen oder zusammenstoßen?', """Die Kurse kreuzen sich in S = (8 | 9). **Stoßen die Boote dort zusammen?**

[[Klick]]

[[Animation zweiboote]]

t und s geben hier beide die Zeit nach 10 Uhr an. Das Segelboot ist für t = 2 in S, also um 12 Uhr. Das Motorboot ist für s = 1 in S, also schon um 11 Uhr. Die Boote sind zu verschiedenen Zeiten in S und stoßen nicht zusammen.

> **Treffen sich zwei bewegte Objekte?**
> Messen t und s dieselbe Zeit, so treffen sich die Objekte nur, wenn sie zur selben Zeit im Schnittpunkt sind, also wenn t = s ist.""")

T('Schneiden im rechten Winkel', """Ein Rettungsboot fährt vom Kreuzungspunkt S = (8 | 9) aus auf n: X = [[vek 8; 9]] + u · [[vek 4; −3]]. **Kreuzt es den Kurs des Segelboots, g: X = [[vek 2; 1]] + t · [[vek 3; 4]], im rechten Winkel?**

[[Klick]]

Man prüft mit dem **Orthogonalitätskriterium** aus dem [[Lernpfad: Länge, Parallelität und Orthogonalität]]: Zwei Vektoren stehen normal aufeinander, wenn ihr Skalarprodukt 0 ist. Hier sind es die Richtungsvektoren:

~ [[vek 3; 4]] · [[vek 4; −3]] = 3 · 4 + 4 · (−3)
~ = 12 − 12 = 0

Die Geraden g und n stehen normal aufeinander. Beim Motorboot ist

~ [[vek 3; 4]] · [[vek 2; −4]] = 3 · 2 + 4 · (−4)
~ = 6 − 16 = −10

Das Skalarprodukt ist nicht 0. Der Kurs des Motorboots kreuzt g also nicht im rechten Winkel.""")

A('Übung 2: Schnittpunkt und Bewegungen', ['m4-lg-schnitt', 'm4-lg-treffen', 'm4-lg-normal'])

T('Das Wichtigste auf einen Blick', """| Frage | Vorgehen |
| Wie liegen g und h? | Richtungsvektoren parallel (Parallelitäts­kriterium)? Wenn ja: Liegt ein Punkt von h auf g? |
| schneidend | Richtungsvektoren nicht parallel, genau ein Schnittpunkt [[Skizze wk-schneidend]] |
| parallel und ver­schie­den | Richtungsvektoren parallel, kein gemeinsamer Punkt [[Skizze wk-parallel]] |
| ident | Richtungsvektoren parallel, ein Punkt von h und damit jeder liegt auf g [[Skizze wk-ident]] |
| Schnittpunkt | gleichsetzen, I und II addieren, sodass ein Parameter wegfällt, t in g einsetzen |
| rechter Winkel | Orthogonalitäts­kriterium: Skalar­produkt der Richtungsvektoren ist 0 [[Skizze wk-normal]] |
| Treffen bei Bewegungen | zur selben Zeit im Schnittpunkt [[Skizze wk-treffen]] |

**Typische Fehler:** für beide Geraden denselben Parameter verwenden; aus parallelen Richtungsvektoren sofort auf ident schließen; beim Schnittpunkt t in h statt in g einsetzen; Kreuzen der Bahnen mit Zusammenstoßen verwechseln.""")

A('Selbsttest', ['m4-lg-buchst', 'm4-lg-st-schiffe'])

PFADE.append({'id': 'v-m4-lage', 'm': 4, 'v': 9, 'neu': 'Fassung 9: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 8: Der TI-Nspire-Befehl für das Gleichungssystem steht mit geschwungenen Klammern. Fassung 7: Punkte, Vektoren und Gleichungen gibst du in mathematischer Schreibweise ein. Fassung 6: Bilder neben dem Text, zweite Gerade violett statt orange, neue Aufgabe „Von Zahlen zu Buchstaben“, weniger Aufgaben. Fassung 5: Parallelitäts- und Orthogonalitätskriterium beim Namen genannt, Kajak und Ruderboot getrennt gerechnet, Skalarprodukt ausgeschrieben, kleine Skizzen im „Wichtigsten“. Fassung 4: Tabelle „Drei mögliche Lagen“ am Handy schmäler (zwei Spalten).',
              'titel': 'Lage zweier Geraden',
              'beschr': 'Segelboot und Motorboot auf dem See: schneidend, parallel und verschieden oder ident, Schnittpunkt durch Gleichsetzen und Additionsverfahren, '
                        'kreuzen oder zusammenstoßen mit Animation, Schneiden im rechten Winkel (AG 3.4, AG 3.3). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 7  Normalvektorform und Geradengleichung (AG 3.4, AG 3.5): Normalvektor einer Geraden, n · X = n · P, a · x + b · y = c,
#    Punkt auf der Geraden, Gerade zeichnen (Achsenschnittpunkte), zwei Geraden parallel oder normal.
#    Badesee nur als Einstieg und kurz im Beispiel (Johannes 26.12., 23:40/23:47: Theorie „ganz trocken“, Kontext zur Motivation): g: x + 2y = 10 durch P = (4 | 3),
#    n = (1; 2), h: 2x + 4y = 12 (parallel), s: 2x − y = 5 (normal). Schnittpunkte mit Gleichungen kommen in Geraden-Pfad 5.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Am Badesee verläuft das Ufer schnurgerade. Der Kiosk steht am Ufer im Punkt P = (4 | 3). Alle Badestege stehen im rechten Winkel zum Ufer, in Richtung [[→n]] = [[vek 1; 2]]. **Legen der Kiosk und die Richtung der Stege das Ufer schon fest?**

[[Klick]]

[[Bild ufer]]

Ja. Durch P gibt es nur eine Gerade, die normal auf [[→n]] steht. Ein Vektor, der normal auf eine Gerade steht, heißt **Normalvektor** der Geraden.

Bisher hast du Geraden mit einem Punkt und einem Richtungsvektor beschrieben. In diesem Lernpfad beschreibst du sie mit einem Punkt und einem Normalvektor.""")

T('Ein Punkt und ein Normalvektor', """Die Gerade g geht durch P = (4 | 3), der Vektor [[→n]] = [[vek 1; 2]] steht normal auf g. **Probier es aus: Für welche Punkte X ist das Skalarprodukt [[→n]] · [[→PX]] gleich 0?**

[[Animation nvform]]

[[Klick]]

Genau für die Punkte X auf g. Dann verläuft [[→PX]] entlang der Geraden und steht normal auf [[→n]]. Liegt X neben g, ist das Skalarprodukt nicht 0:

| Punkt X | [[+]] [[→PX]] = X − P | [[+]] [[→n]] · [[→PX]] | [[++]] auf g? |
| (8 | 1) | [[vek 4; −2]] | 4 − 4 = 0 | ja |
| (6 | 4) | [[vek 2; 1]] | 2 + 2 = 4 | nein |""")

T('Die Normalvektorform', """Von einer Geraden g kennt man einen Punkt P und einen Normalvektor [[→n]]. X ist ein beliebiger Punkt auf g. **Welche Gleichung erfüllt X?**

[[Klick]]

[[Bild nv-herleitung]]

[[→PX]] steht normal auf [[→n]]. Nach dem Orthogonalitätskriterium aus dem [[Lernpfad: Länge, Parallelität und Orthogonalität]] ist das Skalarprodukt 0:

~ [[→PX]] · [[→n]] = 0
~ (X − P) · [[→n]] = 0
~ X · [[→n]] − P · [[→n]] = 0 | + P · [[→n]]
~ X · [[→n]] = P · [[→n]]

> **Normalvektorform** der Geraden g durch den Punkt P mit dem Normalvektor [[→n]]
> ~ [[→n]] · X = [[→n]] · P
> In Worten: Normalvektor mal beliebiger Punkt ist gleich Normalvektor mal bekannter Punkt.""")

T('Vom Punkt und Normalvektor zur Gleichung', """**Wie lautet eine Gleichung der Geraden g durch P = (4 | 3) mit dem Normalvektor [[→n]] = [[vek 1; 2]]?**

[[Klick]]

~ [[vek 1; 2]] · [[vek x; y]] = [[vek 1; 2]] · [[vek 4; 3]]
~ 1 · x + 2 · y = 1 · 4 + 2 · 3
~ x + 2y = 10

Ein Punkt liegt genau dann auf g, wenn seine Koordinaten die Gleichung erfüllen:

| Punkt | [[+]] einsetzen | [[++]] auf g? |
| (8 | 1) | 8 + 2 · 1 = 10 | ja |
| (6 | 4) | 6 + 2 · 4 = 14 | nein |

[[Klick]]

Zurück zum Badesee: Kiosk und Stegrichtung waren genau P = (4 | 3) und [[→n]] = [[vek 1; 2]]. Das Ufer hat also die Gleichung x + 2y = 10.""")

T('Allgemein: Die Geradengleichung', """Dieselbe Rechnung mit Buchstaben: Die Normalvektorform [[→n]] · X = [[→n]] · P lautet mit [[→n]] = [[vek a; b]], P = (p₁ | p₂) und X = (x | y) ausgeschrieben [[vek a; b]] · [[vek x; y]] = [[vek a; b]] · [[vek p₁; p₂]]. **Was ergibt sich, wenn man die Skalarprodukte ausrechnet?**

[[Klick]]

~ a · x + b · y = a · p₁ + b · p₂

Rechts steht eine Zahl. Man nennt sie c:

> **Geradengleichung** einer Geraden in der Ebene
> ~ a · x + b · y = c
> Die Zahlen vor x und y bilden einen Normalvektor [[→n]] = [[vek a; b]].

Umgekehrt verrät jede Geradengleichung einen Normalvektor. Bei 3x − 4y = 7 ist [[vek 3; −4]] ein Normalvektor. Kippt man ihn, erhält man einen Richtungsvektor, zum Beispiel [[vek 4; 3]].""")

A('Übung 1: Normalvektorform und Gleichung', ['m4-nv-aufstellen', 'm4-nv-ablesen', 'm4-nv-richtung', 'm4-nv-fehlt'])

T('Eine Gerade zeichnen', """Die Gerade g: x + 2y = 10 soll gezeichnet werden. **Welche zwei Punkte findet man am schnellsten?**

[[Klick]]

Die Schnittpunkte mit den Achsen. Auf der x-Achse ist y = 0, auf der y-Achse ist x = 0:

| Achse | [[+]] einsetzen | [[++]] Punkt |
| x-Achse | y = 0: x = 10 | (10 | 0) |
| y-Achse | x = 0: 2y = 10, also y = 5 | (0 | 5) |

[[Klick]]

[[Bild achsen]]

Fehlt x oder y in der Gleichung, ist die Gerade parallel zu einer Achse: y = 3 ist parallel zur x-Achse, x = 4 ist parallel zur y-Achse. Ist c = 0, geht die Gerade durch den Ursprung. Dann berechnet man einen zweiten Punkt, zum Beispiel mit x = 2.

> **Gerade zeichnen:** zwei Punkte berechnen und verbinden. Am einfachsten sind die Schnittpunkte mit den Achsen: y = 0 bzw. x = 0 einsetzen.""")

T('Parallel oder normal?', """Gegeben sind die Geraden g: x + 2y = 10, h: 2x + 4y = 12 und s: 2x − y = 5. **Wie liegen h und s zu g?**

[[Klick]]

[[Bild nv-lage]]

Man vergleicht die Normalvektoren mit dem Normalvektor [[vek 1; 2]] von g:

| Gerade | [[+]] Vergleich der Normalvektoren | [[++]] Lage zu g |
| h | [[vek 2; 4]] = 2 · [[vek 1; 2]] | parallel |
| s | [[vek 2; −1]] · [[vek 1; 2]] = 2 − 2 = 0 | normal |

[[Klick]]

h und g sind parallel und verschieden, nicht ident: Die Hälfte der Gleichung von h ist x + 2y = 6, nicht x + 2y = 10.

> **Zwei Geraden in Gleichungsform**
> [[Bild mb-zweigl]]
> Parallele Normalvektoren: Die Geraden sind parallel. Ist die ganze Gleichung ein Vielfaches der anderen, sind sie ident, sonst verschieden.
> Skalarprodukt der Normalvektoren gleich 0: Die Geraden stehen normal aufeinander.""")

A('Übung 2: Zeichnen und vergleichen', ['m4-nv-achsen', 'm4-nv-lage'])

T('Das Wichtigste auf einen Blick', """[[Bild nv-herleitung]]

| Frage | Vorgehen |
| Normal­vektorform | [[→n]] · X = [[→n]] · P |
| Geraden­gleichung | a · x + b · y = c mit [[→n]] = [[vek a; b]] |
| Richtungs­vektor | [[→n]] kippen |
| Punkt auf g? | einsetzen, die Gleichung muss stimmen |
| Gerade zeichnen | Achsen­schnittpunkte: y = 0 bzw. x = 0 |
| parallel | Normalvektoren parallel |
| ident | Gleichungen sind Vielfache |
| normal | Skalarprodukt der Normalvektoren 0 |

**Typische Fehler:** die Koordinaten des Punktes statt des Normalvektors vor x und y schreiben; einen Richtungsvektor mit einem Normalvektor verwechseln; aus parallelen Normalvektoren sofort auf ident schließen.""")

A('Selbsttest', ['m4-nv-buchst', 'm4-nv-st-strasse'])

PFADE.append({'id': 'v-m4-nvform', 'm': 4, 'v': 9, 'neu': 'Fassung 9: Punkte, Vektoren und Gleichungen gibst du in mathematischer Schreibweise ein. Fassung 8: Zuerst das Zahlenbeispiel, dann die allgemeine Geradengleichung, Normalvektor überall grün, neue Aufgabe „Von Zahlen zu Buchstaben“. Die Form y = k · x + d kommt erst im nächsten Lernpfad. Fassung 7: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 6: Merkboxen mit allgemeiner Skizze. Fassung 5: Tabelle „Parallel oder normal?“ am Handy schmäler, Vergleich als Rechnung mit beiden Normalvektoren.',
              'titel': 'Normalvektorform und Geradengleichung',
              'beschr': 'Normalvektor einer Geraden, Normalvektorform n · X = n · P, Geradengleichung a · x + b · y = c, '
                        'Punkt auf der Geraden, Gerade zeichnen mit den Achsenschnittpunkten, zwei Geraden parallel oder normal (AG 3.4, AG 3.5). Etwa 45 Minuten.',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 8  Darstellungsformen von Geraden (AG 3.4, AG 3.5, Bezug FA 2): Parameterform, Gleichung a · x + b · y = c und y = k · x + d
#    ineinander umwandeln, Parallele und Normale durch einen Punkt.
#    Roter Faden: Seilbahn in der Seitenansicht (x waagrecht, y Seehöhe, 1 Kästchen = 100 m), Talstation T = (0 | 6),
#    Bergstation B = (8 | 12), Seil g: X = (0 | 6) + t · (4; 3), 3x − 4y = −24, y = 0,75x + 6 (Steigung 75 %).
#    Materialseilbahn m parallel durch L = (2 | 7): 3x − 4y = −22, y = 0,75x + 5,5.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Eine Seilbahn führt von der Talstation T zur Bergstation B. Drei Unterlagen beschreiben das Seil g auf drei verschiedene Arten. Dabei ist x die waagrechte Entfernung und y die Seehöhe, ein Kästchen entspricht 100 m:

| Unterlage | Darstellung |
| Technik | X = [[vek 0; 6]] + t · [[vek 4; 3]] |
| Plan | 3x − 4y = −24 |
| Prospekt | y = 0,75x + 6 |

**Beschreiben alle drei dasselbe Seil?**

[[Klick]]

[[Bild seilbahn]]

Ja. Die Bergstation B = (8 | 12) erfüllt alle drei: Mit t = 2 ergibt sich [[vek 0; 6]] + 2 · [[vek 4; 3]] = [[vek 8; 12]], im Plan ist 3 · 8 − 4 · 12 = −24 und im Prospekt 0,75 · 8 + 6 = 12. Auch T = (0 | 6) erfüllt alle drei. Zwei gemeinsame Punkte bedeuten: dieselbe Gerade.

Jede Darstellung verrät etwas anderes auf einen Blick:

| Darstellung | sieht man direkt |
| X = P + t · [[→r]] | einen Punkt und einen Richtungsvektor |
| a · x + b · y = c | einen Normalvektor |
| y = k · x + d | die Steigung k und den Punkt (0 | d) |

[[Bild gerade-skizze]]

In diesem Lernpfad wechselst du zwischen den drei Darstellungen. Dabei hilft eine kleine Skizze: eine Gerade, ein bekannter Punkt, ein Richtungsvektor und ein Normalvektor. Dann sieht man sofort, wann man kippen muss.""")

T('Von der Parameterform zur Gleichung', """Die Technik gibt das Seil als X = [[vek 0; 6]] + t · [[vek 4; 3]] an. **Wie kommt man zur Gleichung im Plan?**

[[Klick]]

[[Bild df-p2g]]

Für die Gleichung braucht man einen Normalvektor. Die Skizze zeigt: Er steht normal auf den Richtungsvektor. Man erhält ihn also, indem man den Richtungsvektor kippt (Koordinaten vertauschen, bei einer das Vorzeichen ändern), wie im [[Lernpfad: Länge, Parallelität und Orthogonalität]]:

~ [[vek 4; 3]] gekippt: [[→n]] = [[vek 3; −4]]

Dann setzt man den Punkt T = (0 | 6) in die Normalvektorform ein, wie im [[Lernpfad: Normalvektorform und Geradengleichung]]:

~ [[vek 3; −4]] · [[vek x; y]] = [[vek 3; −4]] · [[vek 0; 6]]
~ 3x − 4y = −24

In welche Richtung man kippt, ist egal: Mit [[vek −3; 4]] erhält man −3x + 4y = 24. Das ist dieselbe Gleichung, nur mit −1 multipliziert.

> **Von der Parameterform zur Gleichung:** den Richtungsvektor kippen, das ergibt einen Normalvektor [[→n]]. Dann ausrechnen:
> ~ [[→n]] · X = [[→n]] · P""")

T('Von der Gleichung zu y = k · x + d', """**Wie steil ist das Seil? Forme die Gleichung 3x − 4y = −24 nach y um.**

[[Klick]]

[[Bild seilsteigung]]

~ 3x − 4y = −24 | − 3x
~ −4y = −3x − 24 | : (−4)
~ y = 0,75x + 6

Die Steigung ist k = 0,75: Pro 100 m waagrecht steigt das Seil um 75 m, also um 75 %. Bei x = 0 ist y = d = 6: Die Talstation liegt auf 600 m Seehöhe.

> **Von der Gleichung zu y = k · x + d:** nach y umformen. k ist die Steigung, d gibt den Punkt (0 | d) auf der y-Achse an.

Fehlt y in der Gleichung, zum Beispiel x = 5, ist die Gerade parallel zur y-Achse. Sie ist kein Graph einer Funktion und hat keine Darstellung y = k · x + d.""")

A('Übung 1: Gleichung aufstellen und umformen', ['m4-df-pgl', 'm4-df-kd'])

T('Von y = k · x + d zum Richtungsvektor', """Im Prospekt steht nur y = 0,75x + 6. **Welcher Richtungsvektor passt zu dieser Steigung?**

[[Klick]]

[[Bild kd-richtung]]

Geht man 1 nach rechts, steigt die Gerade um k = 0,75. Also ist [[vek 1; 0,75]] ein Richtungsvektor. Multipliziert man mit 4, fällt die Kommazahl weg: [[vek 1; 0,75]] ∥ [[vek 4; 3]].

Bei x = 0 ist y = 6, also liegt (0 | 6) auf der Geraden:

~ X = [[vek 0; 6]] + t · [[vek 1; 0,75]]

Kippt man [[vek 1; 0,75]], erhält man den Normalvektor [[vek 0,75; −1]] ∥ [[vek 3; −4]], wie im Plan.

[[Animation seilkd]]

> **Aus y = k · x + d abgelesen**
> [[Bild mb-kd]]
> | Punkt | Richtungs­vektor | Normal­vektor |
> | (0 | d) | [[vek 1; k]] | [[vek k; −1]] |""")

T('Von der Gleichung zur Parameterform', """Im Plan steht nur 3x − 4y = −24. **Wie findet man daraus eine Parameterform?**

[[Klick]]

[[Bild df-g2p]]

| Schritt | [[+]] Rechnung |
| Normalvektor ablesen | [[vek 3; −4]] |
| kippen: Richtungsvektor | [[vek 4; 3]] |
| Punkt mit x = 0 | −4y = −24, also y = 6 |

[[Klick]]

~ X = [[vek 0; 6]] + t · [[vek 4; 3]]

Ergibt x = 0 einen Bruch, setzt man y = 0 oder eine andere Zahl für x ein. Jeder Punkt der Geraden ist richtig.

> **Von der Gleichung zur Parameterform:** den Normalvektor kippen, das ergibt einen Richtungsvektor. Einen Punkt findet man, indem man x = 0 oder y = 0 einsetzt.""")

T('Parallele und Normale', """Für den Transport von Baumaterial wird eine Materialseilbahn m parallel zum Seil g gebaut. Sie beginnt beim Lager L = (2 | 7). **Wie lautet m in allen drei Darstellungen?**

[[Klick]]

Parallele Geraden haben parallele Richtungsvektoren, parallele Normalvektoren und dieselbe Steigung. Am einfachsten übernimmt man die Vektoren von g, nur der Punkt ändert sich:

| Darstellung | Seil g | [[+]] Material­seilbahn m |
| Parameter­form | [[vek 0; 6]] + t · [[vek 4; 3]] | [[vek 2; 7]] + t · [[vek 4; 3]] |
| Gleichung | 3x − 4y = −24 | 3x − 4y = −22 |
| k und d | y = 0,75x + 6 | y = 0,75x + 5,5 |

[[Klick]]

Für m: 3 · 2 − 4 · 7 = −22 und 7 = 0,75 · 2 + d, also d = 5,5.

[[Bild df-parnorm]]

Bei einer Geraden h, die normal auf g steht, tauschen Richtungs- und Normalvektor die Rollen: Der Richtungsvektor [[vek 4; 3]] von g ist ein Normalvektor von h. Geht h durch T = (0 | 6), gilt für h:

~ [[vek 4; 3]] · [[vek x; y]] = [[vek 4; 3]] · [[vek 0; 6]]
~ 4x + 3y = 18

> **Parallele und Normale**
> [[Bild mb-parnormal]]
> **m ist parallel zu g:** paralleler Richtungsvektor, paralleler Normalvektor, dieselbe Steigung.
> **h ist normal auf g:** Der Richtungsvektor von g ist ein Normalvektor von h.""")

A('Übung 2: Parameterform finden, parallel und normal', ['m4-df-kdparam', 'm4-df-glparam', 'm4-df-normale'])

T('Das Wichtigste auf einen Blick', """[[Bild gerade-skizze]]

| von … zu … | so geht es |
| Parameter­form → Gleichung | [[→r]] kippen ergibt [[→n]], dann [[→n]] · X = [[→n]] · P |
| Gleichung → y = k · x + d | nach y umformen |
| y = k · x + d → Vektoren | (0 | d), [[vek 1; k]], [[vek k; −1]] |
| Gleichung → Parameter­form | [[→n]] kippen ergibt [[→r]], Punkt mit x = 0 |
| parallel | parallele Vektoren, gleiche Steigung |
| normal | [[→r]] von g ist [[→n]] von h |

**Typische Fehler:** beim Kippen kein Vorzeichen ändern; beim Dividieren durch eine negative Zahl ein Vorzeichen vergessen; den Normalvektor als Richtungsvektor in die Parameterform schreiben; für x = 5 eine Darstellung y = k · x + d suchen.""")

A('Selbsttest', ['m4-df-buchst', 'm4-df-st-zuord', 'm4-df-st-lift'])

PFADE.append({'id': 'v-m4-formen', 'm': 4, 'v': 7, 'neu': 'Fassung 7: Punkte, Vektoren und Gleichungen gibst du in mathematischer Schreibweise ein. Fassung 6: Bilder neben dem Text, neue Aufgabe „Von Zahlen zu Buchstaben“, weniger Aufgaben. Fassung 5: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 4: Merkboxen mit allgemeiner Skizze. Fassung 3: Skizzen mit Gerade, Punkt, Richtungs- und Normalvektor bei jeder Umwandlung, Steigungsdreieck zum Richtungsvektor, die Kipprichtung bleibt offen (jedes Vielfache zählt). Fassung 2: Punkte in Rechnungen als Spaltenvektor. Fassung 1: Seilbahn mit Parameterform, Gleichung und y = k · x + d, Umwandlungen in alle Richtungen, Parallele und Normale.',
              'titel': 'Darstellungsformen von Geraden',
              'beschr': 'Seilbahn in der Seitenansicht: Parameterform, Gleichung a · x + b · y = c und y = k · x + d ineinander umwandeln, '
                        'Steigung und Richtungsvektor, Parallele und Normale durch einen Punkt (AG 3.4, AG 3.5). Etwa 45 Minuten.',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 9  Lagebeziehungen und Gleichungssysteme (AG 2.5, AG 3.4): Schnittpunkt zweier Geraden in Gleichungsform, die drei
#    Lösungsfälle geometrisch, Lösungsfälle mit Parameter. Parameterform mit Gleichung schneiden gestrichen (Johannes 29.12., 15:25: „noch nie bei der Matura gesehen“), Aufgaben nur in der Bank.
#    Roter Faden: Stadtplan (1 Kästchen = 100 m), Bahnlinie b: x − y = 1, Radweg r: 2x + y = 11, Bahnübergang S = (4 | 3),
#    Radweg q: 2x + y = 5 (parallel), alter Plan 4x + 2y = 22 (ident), Radweg p: a · x + 3y = c (a = 6, c = 33 ident),
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Auf dem Stadtplan (1 Kästchen = 100 m) verläuft die Bahnlinie b: x − y = 1. Ein neuer Radweg r: 2x + y = 11 soll sie überqueren. **Wo muss der Bahnübergang gebaut werden?**

[[Klick]]

[[Bild stadtplan]]

Der Bahnübergang S liegt auf beiden Geraden. Seine Koordinaten erfüllen also beide Gleichungen zugleich. Zusammen bilden die beiden Gleichungen ein **lineares Gleichungssystem** mit den Variablen x und y:

~ I: x − y = [[leer 1]]1
~ II: 2x + y = 11

Aus dem Plan liest man S = (4 | 3) ab. Probe: 4 − 3 = 1 und 2 · 4 + 3 = 11.

In diesem Lernpfad berechnest du Schnittpunkte mit Gleichungssystemen, erkennst die drei Lösungsfälle und deutest sie geometrisch.""")

T('Das Gleichungssystem lösen', """Die Bahnlinie b: x − y = 1 und der Radweg r: 2x + y = 11 kreuzen sich im Punkt S. Ablesen ist oft ungenau. **Wie berechnet man S?**

[[Klick]]

Man schreibt die beiden Gleichungen genau untereinander und addiert sie. Dabei fällt y weg:

~ I: x − y = [[leer 1]]1
~ II: 2x + y = 11
~ I + II: 3x[[leer  + y]] = 12 | : 3
~ x[[leer  + y]] = [[leer 1]]4

Dann setzt man x = 4 in I ein:

~ 4 − y = 1 | − 4
~ −y = −3 | · (−1)
~ y = 3

Die Lösung x = 4, y = 3 ergibt den Bahnübergang S = (4 | 3).

Man kann auch einsetzen: Aus I folgt y = x − 1. In II eingesetzt ergibt das 2x + x − 1 = 11, also 3x = 12 und wieder x = 4.

> **Schnittpunkt zweier Geraden in Gleichungsform:** das lineare Gleichungssystem lösen, zum Beispiel durch Addieren oder Einsetzen. Die Lösung x, y ergibt den Schnittpunkt (x | y).

**Mit Technologie** bekommst du x = 4 und y = 3:
• **GeoGebra (CAS):** Löse({x - y = 1, 2x + y = 11}, {x, y})
• **TI-Nspire CAS:** solve({x-y=1, 2x+y=11},{x,y})
• **ClassPad II:** solve({x-y=1, 2x+y=11},{x,y})""")

A('Übung 1: Schnittpunkte berechnen', ['m4-lb-schnitt', 'm4-lb-einsetzen'])

T('Keine oder unendlich viele Lösungen', """Neben dem Radweg r: 2x + y = 11 verläuft ein zweiter Radweg q: 2x + y = 5. **Wie viele gemeinsame Punkte haben r und q?**

[[Klick]]

[[Bild radwege]]

Subtrahiert man die Gleichungen, fallen x und y gleichzeitig weg:

~ I: 2x + y = 11
~ II: 2x + y = [[leer 1]]5
~ I − II: 0 = [[leer 1]]6

0 = 6 ist eine falsche Aussage: Das System hat **keine Lösung**. Die Radwege sind parallel und verschieden, sie haben keinen gemeinsamen Punkt.

In einem alten Plan steht der Radweg r als 4x + 2y = 22. Man multipliziert I mit 2 und subtrahiert:

~ 2 · I: 4x + 2y = 22
~ II: 4x + 2y = 22
~ 2 · I − II: 0 = [[leer 2]]0

0 = 0 ist eine wahre Aussage: Das System hat **unendlich viele Lösungen**. Beide Gleichungen beschreiben dieselbe Gerade.

> **Lösungsfälle**
> ~~
> **schneidend**
> [[Skizze wk-schneidend]]
> genau ein Schnittpunkt
> **genau eine Lösung**
> x = …, y = …
> ~~
> **parallel und verschieden**
> [[Skizze wk-parallel]]
> kein gemeinsamer Punkt
> **keine Lösung**
> falsche Aussage wie 0 = 6
> ~~
> **ident**
> [[Skizze wk-ident]]
> alle Punkte gemeinsam
> **unendlich viele Lösungen**
> wahre Aussage 0 = 0""")

T('Parameter bestimmen', """Für einen weiteren Radweg p: a · x + 3y = c sind die Zahlen a und c noch offen. **Wie muss man a und c wählen, damit p und der Radweg r: 2x + y = 11 parallel und verschieden sind, ident sind oder normal aufeinander stehen?**

[[Klick]]

Man vergleicht die Normalvektoren [[vek a; 3]] von p und [[vek 2; 1]] von r.

**Parallel:** Der eine Normalvektor ist ein Vielfaches des anderen. Wegen 3 = 3 · 1 muss auch a = 3 · 2 = 6 sein. Ob p und r dann ident oder verschieden sind, entscheidet die rechte Seite: 3 · 11 = 33.

[[Klick]]

**Normal:** Das Skalarprodukt der Normalvektoren ist 0:

~ [[vek a; 3]] · [[vek 2; 1]] = 0
~ 2a + 3 = 0 | − 3
~ 2a = −3 | : 2
~ a = −1,5

[[Klick]]

| a und c | [[+]] Lage von p zu r | [[++]] Lösungen |
| a = 6, c ≠ 33 | parallel und verschieden | keine |
| a = 6, c = 33 | ident | unendlich viele |
| a ≠ 6 | schneidend | genau eine |
| a = −1,5 | schneidend im rechten Winkel | genau eine |

[[Klick]]

[[Animation lgsparam]]

> **Parameter bestimmen**
> **parallel und verschieden:** Die Normalvektoren sind Vielfache, die rechten Seiten passen nicht dazu.
> **ident:** Die ganze Gleichung ist ein Vielfaches der anderen, auch die rechte Seite.
> **normal:** Das Skalarprodukt der Normalvektoren ist 0.""")

A('Übung 2: Parameter bestimmen', ['m4-lb-fall', 'm4-lb-param', 'm4-lb-parallel', 'm4-lb-ident', 'm4-lb-normal'])

T('Das Wichtigste auf einen Blick', """| Frage | Vorgehen |
| Schnittpunkt | Gleichungssystem lösen (addieren oder einsetzen) |
| genau eine Lösung | Normalvektoren keine Vielfachen: schneidend |
| keine Lösung | falsche Aussage wie 0 = 6: parallel und verschieden |
| unendlich viele | wahre Aussage 0 = 0: ident |
| normal | Skalarprodukt der Normalvektoren ist 0 |

**Typische Fehler:** beim Addieren eine Seite vergessen; nach x die y-Koordinate nicht berechnen; 0 = 0 als „keine Lösung“ deuten; bei identen Geraden nur die linke Seite vervielfachen.""")

A('Selbsttest', ['m4-lb-buchst', 'm4-lb-st-2aus5', 'm4-lb-st-laser'])

PFADE.append({'id': 'v-m4-lgs', 'm': 4, 'v': 9, 'neu': 'Fassung 9: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 8: Der TI-Nspire-Befehl für das Gleichungssystem steht mit geschwungenen Klammern. Fassung 7: Punkte, Vektoren und Gleichungen gibst du in mathematischer Schreibweise ein. Fassung 6: Gleichungen genau untereinander, die drei Lösungsfälle gezeichnet, mehr Aufgaben mit Parametern (parallel, ident, normal), ohne „Parameterform trifft Gleichung“, Bilder neben dem Text, neue Aufgabe „Von Zahlen zu Buchstaben“, weniger Aufgaben. Fassung 5: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 4: Merkbox „Lösungsfälle“ am Handy schmäler (zwei Spalten).',
              'titel': 'Lagebeziehungen und Gleichungssysteme',
              'beschr': 'Stadtplan mit Bahnlinie und Radwegen: Schnittpunkt zweier Geraden mit einem linearen Gleichungssystem, keine oder unendlich viele Lösungen, '
                        'Parameter so bestimmen, dass die Geraden parallel und verschieden sind, ident sind oder normal aufeinander stehen (AG 2.5, AG 3.4). Etwa 45 Minuten.',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 10  Exponentialfunktionen 1: Grundlegende Eigenschaften (FA 5.1–5.4), Johannes 26.12.2026, 16:08 („Einstieg wie bei mir: 10 000 €
#     Startkapital, 5 % p. a. → Tabelle anlegen, dann von konkreten Werten zu allgemeinen Parametern, in der Tabelle nach vor und zurück
#     rechnen“) und 16:37 (Schreibweise f(x) = c · aˣ wie im Schulbuch, a · bˣ nur als Hinweis; seine Aufteilung in 5 Lernpfade).
#     Aufbau wie OneNote M4Normal_Sicherung26 › Exponentialfunktionen (2.12., 4.12., 11.12.): eigene Zahlen außer dem Sparbuch.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Lena legt 10 000 € auf ein Sparbuch. Die Bank zahlt 5 % Zinsen pro Jahr (p. a., „per anno“). Die Zinsen bleiben auf dem Sparbuch und werden im nächsten Jahr mitverzinst.

**Wie viel Geld ist nach 1, 2 und 3 Jahren auf dem Sparbuch?**

[[Klick]]

[[Bild ex-tab-start]]

Zu den 100 % kommen jedes Jahr 5 % dazu:

~ 100 % + 5 % = 105 % = 1,05

Das Kapital wird also jedes Jahr mit 1,05 multipliziert.

**Und nach t Jahren?**

[[Klick]]

[[Animation expkapital]]

Nach t Jahren wurde t-mal mit 1,05 multipliziert:

~ K(t) = 10 000 · 1,05ᵗ

Weil t im Exponenten (in der Hochzahl) steht, heißt K eine **Exponentialfunktion**.""")

T('Lenas Sparbuch: Was bedeuten 10 000 und 1,05?', """Lenas Sparbuch ist K(t) = 10 000 · 1,05ᵗ. **Wie viel ist nach 0 Jahren darauf?**

[[Klick]]

K(0) = 10 000 · 1,05⁰ = 10 000. **Die Zahl 10 000** ist der Anfangswert: So viel hat Lena eingezahlt.

**Was passiert mit dem Kapital in jedem weiteren Jahr?**

[[Klick]]

[[Bild ex-tab-lena]]

**Die Zahl 1,05** ist der Faktor pro Jahr: Ein Jahr später ist es 1,05-mal so viel, also um 5 % mehr.

Vier Jahre später wurde viermal mit 1,05 multipliziert, also mit 1,05⁴.

**Und wie sieht man die beiden Zahlen im Graphen?**

[[Klick]]

[[Bild ex-k-lena]]

Der Graph beginnt im Punkt (0 | 10 000).

Die Pfeile aus der Tabelle findest du auch hier. Rot: 1 nach rechts, die Höhe wird mit 1,05 multipliziert. Grün: 4 nach rechts, die Höhe wird mit 1,05⁴ multipliziert.""")

T('Vor und zurück in der Tabelle', """**Wie viel hätte Lena ein Jahr früher einzahlen müssen, um heute 10 000 € zu haben?**

[[Klick]]

[[Bild ex-tabelle]]

Ein Jahr weiter heißt mal 1,05. Ein Jahr zurück heißt durch 1,05:

~ 10 000 : 1,05 ≈ 9 523,81

Ein Jahr früher hätten 9 523,81 € gereicht.

Statt durch 1,05 zu dividieren, kann man auch mit 1,05⁻¹ multiplizieren. Das ist dasselbe.

**Nach 3 Jahren sind 11 576,25 € auf dem Sparbuch. Wie viel ist es nach 10 Jahren?**

[[Klick]]

Vom 3. bis zum 10. Jahr sind es 7 Jahre:

~ 11 576,25 · 1,05⁷ ≈ 16 288,95

Nach 10 Jahren sind 16 288,95 € auf dem Sparbuch.

Zurück vom 10. zum 3. Jahr dividiert man durch 1,05⁷ oder multipliziert mit 1,05⁻⁷.

**Nach wie vielen Jahren sind zum ersten Mal mehr als 20 000 € auf dem Sparbuch?**

[[Klick]]

Durch Probieren mit dem Rechner:

~ K(14) = 10 000 · 1,05¹⁴ ≈ 19 799,32
~ K(15) = 10 000 · 1,05¹⁵ ≈ 20 789,28

Nach 15 Jahren sind es zum ersten Mal mehr als 20 000 €. Wie man so eine Zeit ausrechnet, lernst du im Lernpfad zum Logarithmus.""")

T('Allgemein: f(x) = c · aˣ', """Lenas Sparbuch war ein Beispiel. **Jede Exponentialfunktion ist so gebaut. Statt 10 000 schreibt man c, statt 1,05 schreibt man a.**

[[Klick]]

> **Exponentialfunktion**
> [[Bild ex-allg]]
> ~ f(x) = c · aˣ
> Dabei ist c ≠ 0 und a > 0.
> **c** ist der Anfangswert. Der Graph schneidet die senkrechte Achse im Punkt (0 | c).
> ~ c = f(0)
> **a** ist der Faktor, mit dem f(x) multipliziert wird, wenn x um 1 größer wird.
> ~ a = [[f(x + 1) | f(x)]]

**Was passiert mit f(x), wenn x um 1 oder um h größer wird?**

[[Klick]]

[[Bild ex-tab-allg]]

> **Wenn x größer wird**
> Wird x um 1 größer, wird f(x) mit a multipliziert:
> ~ f(x + 1) = f(x) · a
> Wird x um h größer, wird f(x) mit aʰ multipliziert:
> ~ f(x + h) = f(x) · aʰ
> Geht man in der Tabelle um h zurück, dividiert man durch aʰ. Das ist dasselbe wie mal a⁻ʰ:
> ~ f(x − h) = f(x) : aʰ = f(x) · a⁻ʰ""")

T('Prozent und Faktor', """Ein Auto verliert jedes Jahr 14 % seines Werts. **Mit welchem Faktor wird der Wert jedes Jahr multipliziert?**

[[Klick]]

~ 100 % − 14 % = 86 % = 0,86

**Welcher Anteil des Neuwerts ist nach 5 Jahren noch übrig?**

[[Klick]]

[[Bild ex-aufum]]

~ W(5) = c · 0,86⁵ ≈ 0,47 · c

Der Wert ist nach 5 Jahren **auf** 47 % des Neuwerts gesunken, also **um** 53 %. Den Neuwert c muss man dafür nicht kennen.

> **Prozent und Faktor**
> | Änderung pro Schritt | Faktor |
> | Zunahme um p % | a = 1 + [[p | 100]], also a > 1 |
> | Abnahme um p % | a = 1 − [[p | 100]], also 0 < a < 1 |

**Welcher Faktor gehört zu diesen Änderungen?**

| Änderung pro Schritt | [[+]] Faktor a |
| + 3 % | 1,03 |
| + 50 % | 1,5 |
| + 100 % (Verdopplung) | 2 |
| − 3 % | 0,97 |
| − 50 % (Halbierung) | 0,5 |""")

T('Was bewirken c und a?', """In der Animation kannst du c und a mit den Reglern verändern. **Was passiert mit dem Graphen, wenn du a veränderst? Und was macht c?**

[[Animation expca]]

[[Klick]]

> **Wirkung von c und a (für c > 0)**
> | Parameter | Wirkung auf den Graphen |
> | a > 1 | Der Graph steigt immer schneller (exponentielles Wachstum). |
> | 0 < a < 1 | Der Graph fällt immer langsamer (exponentielle Abnahme). |
> | a = 1 | Der Graph ist waagrecht. |
> | c | Der Graph schneidet die senkrechte Achse im Punkt (0 | c). |

**Kann der Graph die x-Achse erreichen?**

[[Klick]]

Nein. Eine positive Zahl bleibt positiv, wie oft man sie auch mit a > 0 multipliziert. Der Graph kommt der x-Achse beliebig nahe, erreicht sie aber nie. Die x-Achse heißt darum **Asymptote** des Graphen.""")

A('Übung 1: Tabelle, Faktor und Parameter', ['m4-ex1-tabelle', 'm4-ex1-aufum', 'm4-ex1-abnahme', 'm4-ex1-ohne', 'm4-ex1-param'])

T('Exponentiell oder linear?', """Zwei Funktionen:

| x | 0 | 1 | 2 | 3 |
| f(x) | 2 | 3 | 4,5 | 6,75 |
| g(x) | 2 | 3 | 4 | 5 |

**Welche ist exponentiell, welche ist linear? Wie lauten die Gleichungen?**

[[Klick]]

[[Bild ex-ablesen]]

Bei f wird bei jedem Schritt mit demselben Faktor multipliziert:

~ [[3 | 2]] = [[4,5 | 3]] = [[6,75 | 4,5]] = 1,5

Die ganze Höhe wird mit 1,5 multipliziert (grün), das ist ein Zuwachs um 50 % (rot).

f ist exponentiell mit c = f(0) = 2 und a = 1,5:

~ f(x) = 2 · 1,5ˣ

Bei g kommt bei jedem Schritt 1 dazu. g ist linear mit d = 2 und k = 1:

~ g(x) = x + 2

> **Exponentiell oder linear?**
> | | linear | exponentiell |
> | Term | k · x + d | c · aˣ |
> | Start | d = f(0) | c = f(0) |
> | x + 1 | + k | · a |
> | x + h | + h · k | · aʰ |
> | gleich bleibt | Differenz | Quotient |""")

T('Funktionsgleichung aufstellen: zwei Gleichungen', """Lenas Opa hat auch ein Sparbuch mit festem Zinssatz. Nach 2 Jahren sind 5 202 € darauf, nach 4 Jahren 5 412,16 €. **Wie viel hat er eingezahlt, und wie viel Prozent Zinsen bekommt er pro Jahr?**

[[Klick]]

[[Bild ex-tab-opa]]

Der Ansatz ist K(t) = c · aᵗ. Man kennt K(2) = 5 202 und K(4) = 5 412,16. Einsetzen ergibt zwei Gleichungen:

~ I: K(2) = c · a² = 5 202
~ II: K(4) = c · a⁴ = 5 412,16

Anders als bei der linearen Funktion wird hier nicht subtrahiert, sondern dividiert. Dann fällt c weg:

~ II : I: a² = [[5 412,16 | 5 202]] = 1,0404 | √
~ a = 1,02

Die negative Lösung a = −1,02 passt nicht, denn a > 0. Jetzt a in I einsetzen:

~ c · 1,02² = 5 202 | : 1,02²
~ c = 5 000

Also ist K(t) = 5 000 · 1,02ᵗ. Der Opa hat 5 000 € eingezahlt und bekommt 2 % Zinsen pro Jahr.

> **Exponentialfunktion durch zwei Punkte**
> | Schritt | Was ist zu tun? |
> | 1. Ansatz | f(x) = c · aˣ anschreiben |
> | 2. Einsetzen | Für jeden Punkt f(x₁) = y₁ anschreiben, das ergibt je eine Gleichung |
> | 3. Dividieren | II durch I dividieren, dann fällt c weg |
> | 4. Lösen | a mit einer Wurzel berechnen, a in I einsetzen, c berechnen |

**Der Graph einer Exponentialfunktion geht durch P = (−1 | 6) und Q = (2 | 0,75). Wie lautet ihre Gleichung?**

[[Klick]]

[[Bild ex-zwei-b]]

P liegt auf dem Graphen, also ist f(−1) = 6. Ebenso ist f(2) = 0,75.

~ I: f(−1) = c · a⁻¹ = 6
~ II: f(2) = c · a² = 0,75

Von −1 bis 2 sind es 3 Schritte:

~ II : I: a³ = [[0,75 | 6]] = 0,125 | ³√
~ a = 0,5

a in II einsetzen:

~ c · 0,5² = 0,75 | : 0,25
~ c = 3

Also ist f(x) = 3 · 0,5ˣ.

**Mit Technologie:** Die Programme zeigen auch die negative Lösung für a.
• **GeoGebra (CAS):** Löse({c*a^2 = 5202, c*a^4 = 5412.16}, {c, a})
• **TI-Nspire CAS:** solve({c*a^2=5202, c*a^4=5412.16},{c,a})
• **ClassPad II:** solve({c*a^2=5202, c*a^4=5412.16},{c,a})""")

A('Übung 2: Erkennen, ablesen, aufstellen', ['m4-ex1-pruefen', 'm4-ex1-ablesen', 'm4-ex1-start', 'm4-ex1-zweipunkte'])

T('Das Wichtigste auf einen Blick', """[[Bild ex-allg]]

| Begriff | Bedeutung |
| c = f(0) | Anfangswert. Im Graphen: Schnittpunkt (0 | c) mit der senkrechten Achse |
| a | Faktor, wenn x um 1 größer wird: f(x + 1) = f(x) · a |
| aʰ | Faktor, wenn x um h größer wird: f(x + h) = f(x) · aʰ |
| Zunahme um p % | a = 1 + [[p | 100]], also a > 1 |
| Abnahme um p % | a = 1 − [[p | 100]], also 0 < a < 1 |

[[Bild ex-graphen]]

| Aufgabe | Vorgehen |
| um h zurückrechnen | durch aʰ dividieren oder mit a⁻ʰ multiplizieren |
| exponentiell erkennen | gleiche x-Schritte, immer derselbe Quotient |
| c und a ablesen | c = f(0), a = f(1) : f(0) |
| Gleichung aus zwei Punkten | beide in f(x) = c · aˣ einsetzen und die Gleichungen dividieren |

**Typische Fehler:** Bei einer Abnahme um 14 % den Faktor 0,14 statt 0,86 verwenden. „Sinkt auf“ und „sinkt um“ verwechseln. Bei zwei Schritten a statt a² nehmen. Glauben, der Graph schneide irgendwann die x-Achse.""")

A('Selbsttest', ['m4-ex1-st-deuten', 'm4-ex1-st-2aus5', 'm4-ex1-st-luecke', 'm4-ex1-st-ebike', 'm4-ex1-st-medikament'])

PFADE.append({'id': 'v-m4-ex-grundlagen', 'm': 4, 'v': 5, 'neu': 'Fassung 5: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 4: Der TI-Nspire-Befehl für das Gleichungssystem steht mit geschwungenen Klammern. Fassung 3: Zuerst nur Lenas Sparbuch mit der Bedeutung von 10 000 und 1,05, danach allgemein f(x) = c · aˣ mit Tabelle und Skizze; neu: Gleichung aus zwei Punkten. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Sparbuch mit 10 000 € und 5 % (Animation), Tabelle vor und zurück, f(x) = c · aˣ, Prozent und Faktor, Graphen mit Reglern, exponentiell oder linear.',
              'titel': 'Exponentialfunktionen: Grundlegende Eigenschaften',
              'beschr': 'Lenas Sparbuch (10 000 €, 5 % p. a.): zuerst Anfangswert und Faktor in Tabelle und Graph, vor und zurück rechnen, '
                        'dann allgemein f(x) = c · aˣ mit f(x + 1) = f(x) · a, Prozent und Faktor („sinkt auf“ und „sinkt um“), Wirkung von c und a mit Reglern, '
                        'Asymptote, exponentiell oder linear, Gleichung aus zwei Punkten (FA 5.1–5.4). Etwa 50 Minuten.',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 11  Exponentialfunktionen 2: Halbwertszeit, Verdopplungszeit und Faktor bestimmen (FA 5.3, 5.5), Johannes 26.12.2026, 16:37
#     (Lernpfad 2 seiner Aufteilung: „Anwendungen: Halbwertszeit/Verdopplungszeit, Basis aus Angaben (nach 15 Jahren um 30 % gewachsen)“).
#     Aufbau wie OneNote M4Normal_Sicherung26 › Exponentialfunktionen (16.12.: τ im Graphen mit c/2, c/4, a = τ-te Wurzel aus 0,5,
#     zwei Werte: Tabelle zurückrechnen oder Gleichungen dividieren). Zeiten mit Logarithmus erst in Lernpfad 4. Eigene Zahlen.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein Experiment zum Nachmachen: 128 Schokolinsen sind auf einer Seite mit einem lachenden Gesicht bedruckt. Alle werden geworfen. Jede, die mit dem Gesicht nach oben landet, wird gegessen. Die übrigen werden wieder geworfen.

**Wie viele Schokolinsen sind nach 3 Würfen ungefähr noch übrig? Nach wie vielen Würfen ist ungefähr nur noch eine da?**

[[Klick]]

[[Animation exzerfall]]

Bei jedem Wurf bleibt ungefähr die Hälfte übrig:

[[Bild ex2-tab-linsen]]

~ N(n) = 128 · 0,5ⁿ

Nach 3 Würfen sind ungefähr 16 übrig, nach 7 Würfen ungefähr eine.

Beim radioaktiven Zerfall ist es genauso: Der Zufall entscheidet, welcher Atomkern zerfällt, aber die Anzahl nimmt exponentiell ab.""")

T('Halbwertszeit', """Nach einer Tasse Kaffee sind etwa 100 mg Koffein im Körper. Die Menge halbiert sich ungefähr alle 5 Stunden. **Lena trinkt um 14 Uhr Kaffee. Wie viel Koffein ist um Mitternacht noch da?**

[[Klick]]

[[Bild ex2-tab-koffein]]

Von 14 Uhr bis Mitternacht sind es 10 Stunden. Die Menge wird also zweimal halbiert:

~ K(10) = 100 · 0,5² = 25

Um Mitternacht sind noch 25 mg da, ein Viertel.

[[Klick]]

[[Bild ex2-koffein]]

Die 5 Stunden heißen **Halbwertszeit**. Man schreibt dafür τ (griechisch „tau“), manchmal auch T.

> **Halbwertszeit**
> Die Halbwertszeit τ ist die Zeit, in der sich eine exponentiell abnehmende Größe halbiert.
> Sie ist immer gleich lang, egal zu welchem Zeitpunkt man startet.
> Nach n Halbwertszeiten ist noch der Anteil 0,5ⁿ da.

**Jemand meint: „Nach zwei Halbwertszeiten ist das Koffein weg, weil zweimal die Hälfte das Ganze ist.“ Stimmt das?**

[[Klick]]

Nein. Die zweite Halbwertszeit halbiert nur das, was noch da ist. Null wird die Menge nie, der Graph kommt der Zeitachse nur immer näher.""")

T('Verdopplungszeit', """Manche Bakterien teilen sich alle 20 Minuten. In einer Probe sind 1 000 Bakterien. **Wie viele sind es nach 1 Stunde und nach 2 Stunden? Wann waren es 250?**

[[Klick]]

[[Bild ex2-teilung]]

1 Stunde sind 3 Verdopplungszeiten:

~ 1 000 · 2³ = 8 000

2 Stunden sind 6 Verdopplungszeiten:

~ 1 000 · 2⁶ = 64 000

250 ist ein Viertel von 1 000. Das war zwei Verdopplungszeiten früher, also vor 40 Minuten:

~ 1 000 · 2⁻² = 250

> **Verdopplungszeit**
> Die Verdopplungszeit τ ist die Zeit, in der sich eine exponentiell wachsende Größe verdoppelt.
> Auch sie hängt nicht vom Startzeitpunkt ab.
> Nach n Verdopplungszeiten ist die Größe auf das 2ⁿ-Fache gewachsen.""")

T('Von der Halbwertszeit zum Faktor a', """Lenas Koffein: 100 mg am Anfang, Halbwertszeit 5 Stunden. **Mit welchem Faktor a wird die Menge pro Stunde multipliziert? Um wie viel Prozent nimmt sie pro Stunde ab?**

[[Klick]]

[[Bild ex2-tab-koffa]]

Der Ansatz ist K(t) = 100 · aᵗ. Nach 5 Stunden sind 50 mg da:

~ K(5) = 100 · a⁵ = 50 | : 100
~ a⁵ = 0,5 | ⁵√
~ a = ⁵√0,5 ≈ 0,8706

[[Klick]]

Pro Stunde bleiben etwa 87 %, die Menge nimmt also um etwa 13 % ab.

~ K(t) = 100 · 0,8706ᵗ

**Typischer Fehler:** 50 % : 5 = 10 % Abnahme pro Stunde. Dann wären nach 5 Stunden noch 100 · 0,9⁵ ≈ 59 mg da und nicht 50 mg.""")

T('Allgemein: Faktor aus τ', """**Braucht man den Anfangswert, um a zu berechnen?**

[[Klick]]

[[Bild ex2-tab-tau]]

[[Bild ex2-tau-allg]]

Nein. Nach der Halbwertszeit τ ist die Hälfte von c da, egal wie groß c ist:

~ f(τ) = c · a[[^τ]] = 0,5 · c | : c
~ a[[^τ]] = 0,5

> **Faktor aus Halbwertszeit oder Verdopplungszeit**
> | gegeben | Gleichung für a |
> | Halbwertszeit τ | a[[^τ]] = 0,5 |
> | Verdopplungszeit τ | a[[^τ]] = 2 |
> Die Lösung ist jeweils die τ-te Wurzel.

**Mit Technologie:** Direkt geht es mit 0.5^(1/5). Oder du löst die Gleichung:
• **GeoGebra (CAS):** Löse(a^5 = 0.5, a)
• **TI-Nspire CAS:** solve(a^5=0.5,a)
• **ClassPad II:** solve(a^5=0.5,a)

Bei geraden Hochzahlen wie a² = 4 zeigt der Rechner auch eine negative Lösung. Sie passt nicht, denn a > 0.""")

A('Übung 1: Halbwertszeit und Verdopplungszeit', ['m4-ex2-anteil', 'm4-ex2-jod', 'm4-ex2-start', 'm4-ex2-faktor', 'm4-ex2-param'])

T('Halbwertszeit im Graphen', """In der Animation kannst du den Faktor a und den Startpunkt t₀ einstellen. Starte mit dem Beispiel „Abnahme“. **Wie lange dauert es, bis sich der Funktionswert halbiert hat? Hängt das vom Startpunkt ab?**

[[Klick]]

[[Animation extau]]

Egal wo man startet: Nach einer Halbwertszeit ist der Funktionswert halb so groß, nach zwei Halbwertszeiten ein Viertel. Bei Wachstum (a > 1) gilt dasselbe mit der Verdopplungszeit.

> **Halbwertszeit im Graphen ablesen**
> Den Anfangswert c halbieren. Bei 0,5 · c waagrecht zum Graphen gehen, dann senkrecht hinunter zur Zeitachse: Dort liegt τ.
> Kontrolle: Bei 2τ ist der Funktionswert 0,25 · c.
> Verdopplungszeit genauso, mit 2 · c und 4 · c.

Genau berechnen kann man τ mit dem Logarithmus. Das lernst du im Lernpfad „Zeiten berechnen“.""")

T('Faktor aus einer Gesamtänderung', """Die Einwohnerzahl einer Gemeinde ist in 15 Jahren um 30 % gewachsen. Wir nehmen exponentielles Wachstum an. **Um wie viel Prozent ist sie pro Jahr gewachsen?**

[[Klick]]

[[Bild ex2-tab-pop]]

Der Anfangswert c ist nicht gegeben. Um 30 % gewachsen heißt: Nach 15 Jahren sind es 130 % von c.

~ N(15) = c · a¹⁵ = 1,3 · c | : c
~ a¹⁵ = 1,3 | ¹⁵√
~ a = ¹⁵√1,3 ≈ 1,0176

Die Einwohnerzahl ist pro Jahr um etwa 1,76 % gewachsen.

> **Faktor aus einer Gesamtänderung**
> Ändert sich eine Größe in h Schritten auf das q‑Fache, dann gilt
> ~ aʰ = q
> Den Anfangswert c braucht man dafür nicht, er fällt beim Dividieren weg.
> Um 30 % mehr heißt q = 1,3. Um 40 % weniger heißt q = 0,6.""")

A('Übung 2: Ablesen und Faktor bestimmen', ['m4-ex2-graph', 'm4-ex2-gewachsen'])

T('Das Wichtigste auf einen Blick', """[[Bild ex2-tab-tau]]

| Begriff | Bedeutung |
| Halbwertszeit τ | Zeit, in der sich eine abnehmende Größe halbiert |
| Verdopplungszeit τ | Zeit, in der sich eine wachsende Größe verdoppelt |
| nach n Halbwertszeiten | noch der Anteil 0,5ⁿ |
| nach n Verdopplungszeiten | das 2ⁿ-Fache |

| gegeben | Gleichung für a |
| Halbwertszeit τ | a[[^τ]] = 0,5 |
| Verdopplungszeit τ | a[[^τ]] = 2 |
| in h Schritten auf das q-Fache | aʰ = q |

**Typische Fehler:** Glauben, nach zwei Halbwertszeiten sei alles weg. Bei „in 15 Jahren um 30 % gewachsen“ einfach 30 % : 15 = 2 % pro Jahr rechnen. Richtig ist a¹⁵ = 1,3. Bei „um 30 % gewachsen“ mit 0,3 statt 1,3 rechnen.""")

A('Selbsttest', ['m4-ex2-st-tau', 'm4-ex2-st-2aus5', 'm4-ex2-st-luecke', 'm4-ex2-st-start', 'm4-ex2-st-luftdruck'])

PFADE.append({'id': 'v-m4-ex-halbwert', 'm': 4, 'v': 4, 'neu': 'Fassung 4: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 3: Tabellen mit Pfeilen, zuerst das Zahlenbeispiel und dann allgemein, mehr Aufgaben ohne gegebenen Anfangswert. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Schokolinsen werfen (Animation), Halbwertszeit und Verdopplungszeit, Faktor als Wurzel, Halbwertszeit im Graphen (Animation), Faktor aus Gesamtänderung und aus zwei Werten.',
              'titel': 'Exponentialfunktionen: Halbwertszeit, Verdopplungszeit und Faktor bestimmen',
              'beschr': 'Schokolinsen-Experiment zum Zerfall, Halbwertszeit (Koffein) und Verdopplungszeit (Bakterien) in Tabelle und Graph, Faktor a aus τ, '
                        'zuerst mit Zahlen und dann allgemein, Halbwertszeit im Graphen ablesen, Faktor aus „in 15 Jahren um 30 % gewachsen“ ohne Anfangswert (FA 5.3, 5.5). Etwa 40 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 12  Exponentialfunktionen 3: Logarithmus, Exponentialgleichungen lösen (FA 5.5 Werkzeug, AG 2.1 Anmerkung), Johannes 26.12.2026, 16:37
#     („Log nur kurz: wie man mit Log Gleichungen mit der Unbekannten im Exponenten löst, Zehnerlogarithmus schön erklären, sonst nichts
#     von log/ln“; Lernpfad 3 seiner Aufteilung, möglichst kurz). Aufbau wie OneNote M4Normal_Sicherung26 › 27.11. „1.6 Logarithmen“:
#     Umkehroperationen 5 + x = 9 → x² = 16 → 2ˣ = 16, Logarithmus = Hochzahl, ln-Variante. Keine Rechenregeln außer log₁₀(aˣ) = x · log₁₀(a).
#     29.12.2026, 12:44 (Johannes, neue Reihenfolge): Zehnerlogarithmus, Logarithmen zu beliebiger Basis mit Kurzcheck zu log₂, ln,
#     Hochzahlregel für alle Logarithmen, dann Exponentialgleichungen mit ln.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Lena hat 10 000 € mit 5 % Zinsen pro Jahr angelegt. Durch Probieren haben wir herausgefunden: Nach 14 bis 15 Jahren sind es 20 000 €. **Mit welcher Gleichung berechnet man die Zeit genau?**

[[Klick]]

[[Bild lg-sparbuch]]

~ K(t) = 10 000 · 1,05ᵗ = 20 000 | : 10 000
~ 1,05ᵗ = 2

Die Unbekannte t steht in der Hochzahl. Für die anderen Rechenarten kennst du schon eine Umkehrung:

| Gleichung | Umkehrung |
| 5 + x = 9 | − 5 |
| 3 · x = 12 | : 3 |
| x² = 16 | √ |
| 2ˣ = 16 | ? |

[[Klick]]

Bei 2ˣ = 16 fragt man: 2 hoch wie viel ist 16? Die Antwort ist 4. Diese Frage nach der Hochzahl beantwortet der **Logarithmus**.""")

T('Der Zehnerlogarithmus', """In der Animation steht jede Zahl auf ihrer Höhe auf der „Zehnerleiter“. **Zehn hoch wie viel ist 1 000? Und zehn hoch wie viel ist 500?**

[[Klick]]

[[Animation lgleiter]]

Eine Sprosse höher heißt · 10, eine Sprosse tiefer heißt : 10. **Dividieren durch 10 ist dasselbe wie multiplizieren mit 10⁻¹.** So kommt man auch zu 0,1 = 10⁻¹ und 0,01 = 10⁻².

Viele Sprossen kennst du von Einheiten: 1 km = 10³ m, 1 cm = 10⁻² m.

10³ = 1 000, also ist der Zehnerlogarithmus von 1 000 gleich 3:

~ log₁₀(1 000) = 3

500 liegt zwischen 100 = 10² und 1 000 = 10³, also liegt log₁₀(500) zwischen 2 und 3. Der Taschenrechner (Taste log) liefert:

~ log₁₀(500) ≈ 2,699

| Zahl b | [[+]] als Zehnerpotenz | [[++]] log₁₀(b) |
| 0,01 | 10⁻² | −2 |
| 0,1 | 10⁻¹ | −1 |
| 1 | 10⁰ | 0 |
| 10 | 10¹ | 1 |
| 100 | 10² | 2 |
| 1 000 | 10³ | 3 |

[[Klick]]

> **Zehnerlogarithmus**
> log₁₀(b) beantwortet die Frage: **10 hoch wie viel ist b?** Die Antwort ist eine Hochzahl:
> ~ log₁₀(b) = x  ⇔  10ˣ = b  (b > 0)
> Für 0 und negative Zahlen gibt es keinen Logarithmus, denn 10ˣ ist immer positiv.

In der Formelsammlung findest du dafür auch die Kurzschreibweise lg(b) = log₁₀(b).

**Zwischen welchen ganzen Zahlen liegen log₁₀(75 000) und log₁₀(0,5)?**

[[Klick]]

75 000 liegt zwischen 10⁴ und 10⁵, also liegt log₁₀(75 000) zwischen 4 und 5. 0,5 liegt zwischen 10⁻¹ und 10⁰, also liegt log₁₀(0,5) zwischen −1 und 0.""")

A('Kurzcheck: Zehnerlogarithmus', ['m4-ex3-lg', 'm4-ex3-zwischen'])

T('Logarithmen zu anderen Basen', """Ein Blatt Papier wird immer wieder in der Mitte gefaltet. Nach x Faltungen liegen 2ˣ Lagen übereinander. **Wie oft muss man falten, bis es 16 Lagen sind?**

[[Klick]]

Man fragt: 2 hoch wie viel ist 16? Weil 2⁴ = 16 ist, muss man 4-mal falten. Das ist der Logarithmus zur Basis 2:

~ log₂(16) = 4

| Zahl b | [[+]] als Zweierpotenz | [[++]] log₂(b) |
| 0,5 | 2⁻¹ | −1 |
| 1 | 2⁰ | 0 |
| 2 | 2¹ | 1 |
| 8 | 2³ | 3 |
| 1 024 | 2¹⁰ | 10 |

[[Klick]]

Genauso geht es mit jeder anderen Basis: log₃(9) = 2, denn 3² = 9. Und log₅(125) = 3, denn 5³ = 125.

> **Logarithmus zur Basis a**
> logₐ(b) beantwortet die Frage: **a hoch wie viel ist b?**
> ~ logₐ(b) = x  ⇔  aˣ = b
> Die Basis a ist positiv und nicht 1, die Zahl b ist positiv.""")

A('Kurzcheck: Zweierlogarithmus', ['m4-ex3-log2', 'm4-ex3-basen'])

T('Der natürliche Logarithmus ln', """In den Naturwissenschaften verwendet man meist eine besondere Basis, die **eulersche Zahl** e ≈ 2,718, zum Beispiel beim radioaktiven Zerfall oder beim Wachstum von Bakterien. Woher sie kommt, siehst du im nächsten Lernpfad. **Wie heißt der Logarithmus zur Basis e?**

[[Klick]]

Er heißt **natürlicher Logarithmus** und hat ein eigenes Zeichen und eine eigene Taste am Taschenrechner: ln.

> **Natürlicher Logarithmus**
> ln(b) beantwortet die Frage: **e hoch wie viel ist b?**
> ~ ln(b) = logₑ(b)
> ~ ln(b) = x  ⇔  eˣ = b  (b > 0)

**Wie groß sind ln(e³), ln(e) und ln(1)?**

[[Klick]]

~ ln(e³) = 3
~ ln(e) = 1, denn e¹ = e
~ ln(1) = 0, denn e⁰ = 1

Andere Werte liefert der Taschenrechner, zum Beispiel ln(2) ≈ 0,693.""")

T('Die Hochzahl kommt herunter', """**Wie groß sind log₂(8) und log₂(8⁵)?**

[[Klick]]

8 = 2³, also ist log₂(8) = 3. Und 8⁵ = (2³)⁵ = 2¹⁵, denn beim Potenzieren einer Potenz multipliziert man die Hochzahlen:

~ log₂(8⁵) = 5 · 3 = 5 · log₂(8)

Die Hochzahl 5 ist vor den Logarithmus gewandert. **Gilt das auch bei anderen Basen?**

[[Klick]]

Ja, zum Beispiel beim Zehnerlogarithmus: 100⁴ = (10²)⁴ = 10⁸.

~ log₁₀(100⁴) = 4 · 2 = 4 · log₁₀(100)

[[Klick]]

> **Regel für alle Logarithmen, egal welche Basis**
> Die Hochzahl kommt herunter und wird zum Faktor:
> ~ log₂(aˣ) = x · log₂(a)
> ~ log₁₀(aˣ) = x · log₁₀(a)
> ~ ln(aˣ) = x · ln(a)""")

T('Exponentialgleichungen lösen', """Zurück zu Lena: 1,05ᵗ = 2. **Wie bekommt man t aus der Hochzahl heraus?**

[[Klick]]

Man wendet auf beiden Seiten ln an. Dabei kommt die Hochzahl herunter:

~ 1,05ᵗ = 2 | ln
~ t · ln(1,05) = ln(2) | : ln(1,05)
~ t = [[ln(2) | ln(1,05)]] ≈ 14,2

Nach etwa 14,2 Jahren wären es 20 000 €. Weil die Zinsen erst am Ende jedes Jahres dazukommen, sind es nach 15 Jahren zum ersten Mal mehr als 20 000 €.

[[Klick]]

> **Exponentialgleichung aˣ = b**
> Auf beiden Seiten ln anwenden, die Hochzahl kommt herunter:
> ~ x · ln(a) = ln(b)
> ~ x = [[ln(b) | ln(a)]]

**Typische Fehler:** [[ln(2) | ln(1,05)]] ist nicht ln(2 : 1,05). Und ln und log₁₀ darf man in einer Rechnung nicht mischen.

**Mit Technologie:**
• **GeoGebra (CAS):** NLöse(1.05^t = 2, t)
• **TI-Nspire CAS:** solve(1.05^t=2,t)
• **ClassPad II:** solve(1.05^t=2,t)""")

A('Übung 1: Einfache Gleichungen', ['m4-ex3-loesen', 'm4-ex3-sparbuch'])

T('Gleichungen mit Anfangswert', """Lenas Koffein: K(t) = 100 · 0,8706ᵗ (t in Stunden, K(t) in mg). **Was bedeutet 0,8706? Und wann sind nur noch 10 mg Koffein im Körper?**

[[Klick]]

Pro Stunde bleiben etwa 87,1 % übrig. Das heißt, dass pro Stunde etwa 12,9 % abgebaut werden.

[[Klick]]

~ K(t) = 100 · 0,8706ᵗ = 10 | : 100
~ 0,8706ᵗ = 0,1 | ln
~ t · ln(0,8706) = ln(0,1) | : ln(0,8706)
~ t = [[ln(0,1) | ln(0,8706)]] ≈ 16,6

[[Bild lg-koffein]]

Nach etwa 16,6 Stunden sind nur noch 10 mg im Körper.

**Typischer Fehler:** 100 · 0,8706ᵗ ist nicht 87,06ᵗ. Die Hochzahl gehört nur zu 0,8706, darum zuerst durch 100 dividieren.

[[Klick]]

**Und wenn der Anfangswert nicht bekannt ist? Wann sind nur noch 10 % da?**

[[Klick]]

Der Anfangswert heißt c. Er fällt beim Dividieren weg, das Ergebnis ist dasselbe:

~ K(t) = c · 0,8706ᵗ = 0,1 · c | : c
~ 0,8706ᵗ = 0,1

> **Gleichung c · aˣ = b**
> Zuerst durch c dividieren, dann ln anwenden:
> ~ aˣ = [[b | c]]""")

A('Übung 2: Gleichungen mit Anfangswert', ['m4-ex3-gleichungen', 'm4-ex3-ohne', 'm4-ex3-param'])

T('Das Wichtigste auf einen Blick', """[[Bild lg-strahl]]

| Begriff | Bedeutung |
| log₁₀(b) | 10 hoch wie viel ist b? Beispiel: log₁₀(1 000) = 3 |
| log₂(b) | 2 hoch wie viel ist b? Beispiel: log₂(16) = 4 |
| ln(b) | e hoch wie viel ist b? e ≈ 2,718 |
| Regel für alle Basen | ln(aˣ) = x · ln(a) |

| Gleichung | Lösung |
| aˣ = b | x = [[ln(b) | ln(a)]] |
| c · aˣ = b | zuerst durch c dividieren, dann wie oben |

[[Bild lg-sparbuch]]

**Typische Fehler:** Den Quotienten ln(2) : ln(1,05) zu ln(2 : 1,05) zusammenfassen. Bei c · aˣ den Anfangswert c mit a zusammenfassen. Den Logarithmus einer negativen Zahl oder von 0 berechnen wollen.""")

A('Selbsttest', ['m4-ex3-st-lg', 'm4-ex3-st-2aus5', 'm4-ex3-st-luecke', 'm4-ex3-st-oldtimer'])

PFADE.append({'id': 'v-m4-ex-log', 'm': 4, 'v': 5, 'neu': 'Fassung 5: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 4: Alle Gleichungen werden mit ln gelöst, der zweite Weg mit dem Zehnerlogarithmus entfällt. Fassung 3: Neue Reihenfolge: Zehnerlogarithmus, Logarithmen zu anderen Basen mit Kurzcheck, natürlicher Logarithmus, eine Regel für alle Logarithmen, dann Gleichungen mit ln. Mit Gleichungsketten und einer Aufgabe ohne gegebenen Anfangswert. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Zehnerleiter (Animation), Zehnerlogarithmus, Exponentialgleichungen mit log₁₀, Anfangswert, ln und Technologie.',
              'titel': 'Exponentialfunktionen: Logarithmus und Exponentialgleichungen',
              'beschr': 'Kurz und nur das Nötige: Frage nach der Hochzahl (2ˣ = 16), Zehnerlogarithmus auf der Zehnerleiter (Animation), log₁₀(b) zwischen zwei ganzen Zahlen, '
                        'Logarithmen zu anderen Basen (log₂), natürlicher Logarithmus ln, Regel ln(aˣ) = x · ln(a) für alle Basen, Exponentialgleichungen aˣ = b und c · aˣ = b mit ln lösen (Lenas 20 000 €, Koffein), '
                        'Lösen mit Technologie. Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 13  Exponentialfunktionen 4: Zeiten berechnen und die Basis e (FA 5.1, 5.3, 5.5), Johannes 26.12.2026, 16:37 (Lernpfad 4 seiner Aufteilung
#     „Berechnung von Zeiten und e-Basis“). Aufbau wie OneNote M4Normal_Sicherung26 › 18.12. (τ = ln(0,5) : ln(a), ln(2) : ln(a), C-14) und
#     8.1. (C-14 in Jahrtausenden, eulersche Zahl e, N₀ · e^(λt), N₀ · e^(−λt), Umrechnen a ↔ λ). Eigene Kontexte und Zahlen.
#     (eˣ)′ = eˣ kommt beim Differenzieren (Johannes 26.12., 16:39).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """1991 fanden Wanderer in den Ötztaler Alpen eine Gletschermumie, den „Mann aus dem Eis“. Lebende Organismen enthalten einen festen Anteil an radioaktivem Kohlenstoff C-14. Nach dem Tod zerfällt C-14 mit einer Halbwertszeit von etwa 5 730 Jahren. In der Mumie waren vereinfacht gesagt noch etwa 53 % des C-14 vorhanden. **Wie lange ist der Mann aus dem Eis ungefähr schon tot?**

[[Klick]]

Nach einer Halbwertszeit wären noch 50 % übrig. 53 % sind etwas mehr, also sind etwas weniger als 5 730 Jahre vergangen. Genau berechnen wir es gleich mit ln.""")

T('Halbwertszeit berechnen', """Lenas Koffein nimmt pro Stunde um 13 % ab: K(t) = 100 · 0,87ᵗ (t in Stunden, K(t) in mg). **Wie groß ist die Halbwertszeit τ?**

[[Klick]]

~ K(τ) = 100 · 0,87[[^τ]] = 50 | : 100
~ 0,87[[^τ]] = 0,5 | ln
~ τ · ln(0,87) = ln(0,5) | : ln(0,87)
~ τ = [[ln(0,5) | ln(0,87)]] ≈ 4,98

Nach etwa 5 Stunden ist nur noch die Hälfte da.""")

T('Allgemein: τ aus dem Faktor a', """**Hängt die Halbwertszeit vom Anfangswert ab?**

[[Klick]]

[[Bild ex2-tab-tau]]

Nein. Der Anfangswert c fällt beim Dividieren weg:

~ f(τ) = c · a[[^τ]] = 0,5 · c | : c
~ a[[^τ]] = 0,5 | ln
~ τ · ln(a) = ln(0,5) | : ln(a)

> **τ aus dem Faktor a**
> ~ Halbwertszeit: τ = [[ln(0,5) | ln(a)]]
> ~ Verdopplungszeit: τ = [[ln(2) | ln(a)]]""")

T('Wie lange ist das her?', """Zurück zum Mann aus dem Eis: C-14 hat eine Halbwertszeit von 5 730 Jahren, das sind 5,73 Jahrtausende. Noch 53 % sind übrig. **Wie viele Jahre sind vergangen?**

[[Klick]]

[[Bild ex4-oetzi]]

Wie viel C-14 es am Anfang war, weiß man nicht. Diese Menge heißt c, und t ist die Zeit in Jahrtausenden: f(t) = c · aᵗ.

**1. Faktor a aus der Halbwertszeit:** Nach 5,73 Jahrtausenden ist noch die Hälfte da.

~ f(5,73) = c · a[[^5,73]] = 0,5 · c | : c
~ a[[^5,73]] = 0,5 | [[^5,73]]√
~ a = [[^5,73]]√0,5 ≈ 0,8861

**Was bedeutet 0,8861?**

[[Klick]]

Pro Jahrtausend bleiben etwa 88,6 % übrig. Das heißt, dass pro Jahrtausend etwa 11,4 % abgebaut werden.

[[Klick]]

**2. Zeit aus den 53 %:** Jetzt ist die Hochzahl t gesucht.

~ f(t) = c · 0,8861ᵗ = 0,53 · c | : c
~ 0,8861ᵗ = 0,53 | ln
~ t · ln(0,8861) = ln(0,53) | : ln(0,8861)
~ t = [[ln(0,53) | ln(0,8861)]] ≈ 5,25

Der Mann aus dem Eis starb vor etwa 5,25 Jahrtausenden, also vor etwa 5 250 Jahren.""")

A('Übung 1: Zeiten berechnen', ['m4-ex4-tau', 'm4-ex4-c14', 'm4-ex4-param'])

T('Für Interessierte: Woher kommt die Zahl e?', """Ein Traumkonto bringt 100 % Zinsen pro Jahr: Aus 1 € werden nach einem Jahr 2 €. Was passiert, wenn die Bank die Zinsen öfter gutschreibt, zum Beispiel halbjährlich je 50 %? **Wird man so beliebig reich?**

[[Klick]]

[[Animation exeuler]]

**Halbjährlich:** Nach 6 Monaten kommen 50 % dazu, das ist der Faktor 1,5. Nach 12 Monaten kommen wieder 50 % dazu, jetzt auch von den Zinsen:

~ nach 6 Monaten: 1 € · 1,5 = 1,50 €
~ nach 12 Monaten: 1,50 € · 1,5 = 1 € · 1,5² = 2,25 €

[[Klick]]

**Monatlich:** 100 % : 12 ≈ 8,33 % pro Monat, also zwölfmal der Faktor 1,0833:

~ 1 € · 1,0833¹² ≈ 2,61 €

[[Klick]]

| wie oft pro Jahr verzinst | Kontostand nach 1 Jahr |
| 1-mal | 2 € |
| 2-mal | 2,25 € |
| 12-mal | 2,6130 € |
| 365-mal | [[+]] 2,7146 € |
| 1 000 000-mal | [[+]] 2,7183 € |

[[Klick]]

Nein, beliebig reich wird man nicht: Die Werte nähern sich der **eulerschen Zahl** e ≈ 2,71828. Sie ist wie π eine irrationale Zahl. [[TI-Nspire: Am TI-Nspire tippt man sie mit der Taste eˣ ein, nicht mit dem Buchstaben e.]] [[ClassPad: Am ClassPad nimmt man die Taste für eˣ auf der Mathematik-Tastatur, nicht den Buchstaben e.]]

[[Bild portraet-euler]]""")

T('Umschreiben auf die Basis e', """In den Naturwissenschaften ist die Basis e üblich. **Wie schreibt man damit K(t) = 100 · 0,87ᵗ?**

[[Klick]]

Man schreibt den Faktor 0,87 als Potenz von e. Die gesuchte Hochzahl heißt λ (griechisch „lambda“):

~ e[[^λ]] = 0,87 | ln
~ λ = ln(0,87) ≈ −0,139

[[Klick]]

Damit ist 0,87ᵗ = (e[[^−0,139]])ᵗ = e[[^−0,139 · t]]:

~ K(t) = 100 · 0,87ᵗ = 100 · e[[^−0,139 · t]]

**Und Lenas Sparbuch mit dem Faktor 1,05?**

[[Klick]]

~ λ = ln(1,05) ≈ 0,0488
~ K(t) = 10 000 · 1,05ᵗ = 10 000 · e[[^0,0488 · t]]""")

T('Allgemein: f(t) = c · e hoch λt', """**Woran erkennt man Wachstum und Abnahme?**

[[Klick]]

[[Bild ex4-lambda]]

> **Exponentialfunktion mit der Basis e**
> ~ f(t) = c · e[[^λ · t]]
> ~ a = e[[^λ]]
> ~ λ = ln(a)
> λ > 0: Wachstum (a > 1)
> λ < 0: Abnahme (0 < a < 1)

**Typischer Fehler:** λ ist nicht der Prozentsatz. Bei λ = 0,05 ist a = e[[^0,05]] ≈ 1,0513, also 5,13 % Wachstum.""")

T('Halbwertszeit mit der Basis e', """Für eine radioaktive Probe gilt N(t) = 80 · e[[^−0,2 · t]] (t in Tagen, N(t) in mg). **Wie groß ist τ?**

[[Klick]]

[[Bild ex4-ehalb]]

~ N(τ) = 80 · e[[^−0,2 · τ]] = 40 | : 80
~ e[[^−0,2 · τ]] = 0,5 | ln
~ −0,2 · τ = ln(0,5) | : (−0,2)
~ τ = [[ln(0,5) | −0,2]] ≈ 3,47

Die Halbwertszeit beträgt etwa 3,47 Tage. Und pro Tag zerfallen etwa 18,1 %, denn a = e[[^−0,2]] ≈ 0,8187.

[[Klick]]

> **Zeiten bei c · e[[^λ · t]]**
> ~ Halbwertszeit: τ = [[ln(0,5) | λ]]
> ~ Verdopplungszeit: τ = [[ln(2) | λ]]""")

A('Übung 2: Die Basis e', ['m4-ex4-umrechnen', 'm4-ex4-ehalb'])

T('Das Wichtigste auf einen Blick', """[[Bild ex4-ehalb]]

| gesucht | Rechnung |
| Halbwertszeit bei c · aˣ | τ = [[ln(0,5) | ln(a)]] |
| Verdopplungszeit bei c · aˣ | τ = [[ln(2) | ln(a)]] |
| Abnahme pro Zeiteinheit in Prozent | a = 0,8861: 88,6 % bleiben, also 11,4 % weniger |
| Zeit, bis der Anteil p übrig ist | zuerst a aus a[[^τ]] = 0,5, dann aᵗ = p nach t lösen |
| Halbwertszeit bei c · e[[^λ · t]] | τ = [[ln(0,5) | λ]] |
| Verdopplungszeit bei c · e[[^λ · t]] | τ = [[ln(2) | λ]] |

| Begriff | Bedeutung |
| e | eulersche Zahl, e ≈ 2,71828, irrational |
| f(t) = c · e[[^λ · t]] | Exponentialfunktion mit der Basis e |
| a ↔ λ | a = e[[^λ]], λ = ln(a) |
| λ > 0, λ < 0 | Wachstum, Abnahme |

**Typische Fehler:** Glauben, die Halbwertszeit hänge vom Anfangswert ab. λ mit dem Prozentsatz verwechseln. [[TI-Nspire, ClassPad: Am Rechner den Buchstaben e statt der Taste eˣ verwenden.]]""")

A('Selbsttest', ['m4-ex4-st-tau', 'm4-ex4-st-jod'])

PFADE.append({'id': 'v-m4-ex-zeit', 'm': 4, 'v': 5, 'neu': 'Fassung 5: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 4: Der Tipp zur Taste eˣ am TI-Nspire steht jetzt dort, wo e zum ersten Mal vorkommt. Fassung 3: Kompakter, Lösen mit ln wird aus dem vorigen Lernpfad vorausgesetzt. Zuerst Zahlenbeispiele, dann eigene Schritte „Allgemein“. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Mann aus dem Eis (C-14), Halbwertszeit und Verdopplungszeit berechnen, Traumkonto (Animation) zur eulerschen Zahl e, Basis e, Zeiten in der e-Form.',
              'titel': 'Exponentialfunktionen: Zeiten berechnen und die Basis e',
              'beschr': 'Halbwertszeit und Verdopplungszeit aus dem Faktor a berechnen, Anzahl der Halbwertszeiten und Alter bestimmen (C-14, Mann aus dem Eis), '
                        'eulersche Zahl e mit dem Traumkonto (Animation), f(t) = c · e^(λ · t), Umrechnen a = e^λ und λ = ln(a), Halbwertszeit in der e-Form, '
                        '(FA 5.1, 5.3, 5.5). Etwa 35 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 14  Exponentialfunktionen 5: Lineares und exponentielles Wachstum vergleichen (FA 5.6, FA 2.6), Johannes 26.12.2026, 16:37 (Lernpfad 5 seiner
#     Aufteilung „exponentielles vs. lineares Wachstum“). Aufbau wie OneNote M4Normal_Sicherung26 › 13.1. (gleiche Abnahme um 20 % des
#     Anfangswerts gegen Faktor 0,8). Eigene Kontexte und Zahlen.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Taschengeld-Wette für einen Monat: Angebot A gibt am ersten Tag 10 € und jeden Tag 10 € mehr. Angebot B gibt am ersten Tag 1 Cent und jeden Tag doppelt so viel wie am Vortag. **Welches Angebot würdest du nehmen?**

[[Klick]]

[[Animation exwette]]

| Tag | [[+]] A: jeden Tag + 10 € | [[++]] B: jeden Tag · 2 |
| 1 | 10 € | 0,01 € |
| 10 | 100 € | 5,12 € |
| 14 | 140 € | 81,92 € |
| 15 | 150 € | 163,84 € |
| 20 | 200 € | 5 242,88 € |
| 30 | 300 € | 5 368 709,12 € |

[[Klick]]

Zwei Wochen lang liegt A vorne, ab Tag 15 bekommt B mehr, und am Ende ist B unvorstellbar weit vorne. A wächst **linear**, B wächst **exponentiell**.""")

T('Linear oder exponentiell?', """Ein Auto kostet neu 20 000 €. Händler A sagt: „Es verliert jedes Jahr 10 % des Neupreises.“ Händler B sagt: „Es verliert jedes Jahr 10 % seines aktuellen Werts.“ **Ist das nicht dasselbe?**

[[Klick]]

[[Bild ex5-tab-lin]]

**Händler A:** 10 % des Neupreises sind immer 2 000 €. Jedes Jahr kommt derselbe Betrag weg. Die Abnahme ist linear:

~ A(t) = 20 000 − 2 000 · t

[[Klick]]

[[Bild ex5-tab-exp]]

**Händler B:** Jedes Jahr bleiben 90 % vom Wert des Vorjahrs. Es wird immer mit 0,9 multipliziert. Die Abnahme ist exponentiell:

~ B(t) = 20 000 · 0,9ᵗ

[[Klick]]

**Wie viel ist das Auto nach 10 Jahren wert?**

[[Klick]]

[[Bild ex5-auto]]

~ A(10) = 20 000 − 2 000 · 10 = 0
~ B(10) = 20 000 · 0,9¹⁰ ≈ 6 974

Bei A ist das Auto nach 10 Jahren nichts mehr wert, danach wäre der Wert sogar negativ. Bei B sinkt der Wert immer weiter, erreicht 0 aber nie.""")

T('Allgemein: gleicher Betrag oder gleicher Faktor', """**Was passiert mit f(x), wenn x um 1 größer wird?**

[[Klick]]

[[Bild ex5-tab-linallg]]

> **Linear: f(x) = k · x + d**
> Pro Schritt kommt immer derselbe Betrag k dazu:
> ~ f(x + 1) = f(x) + k

[[Klick]]

[[Bild ex5-tab-expallg]]

> **Exponentiell: f(x) = c · aˣ**
> Pro Schritt wird immer mit demselben Faktor a multipliziert:
> ~ f(x + 1) = f(x) · a
> Es kommt also immer derselbe Prozentsatz dazu oder weg.""")

T('Am Text und an der Tabelle erkennen', """**Welche dieser Beschreibungen sind linear, welche exponentiell?**

[[Klick]]

| Formulierung | [[+]] Modell |
| „nimmt jährlich um 3 % zu“ | exponentiell, a = 1,03 |
| „nimmt jährlich um 300 zu“ | linear, k = 300 |
| „verdoppelt sich alle 5 Jahre“ | exponentiell, τ = 5 Jahre (a⁵ = 2) |
| „sinkt jährlich um 8 % des Anfangswerts“ | linear, k = −0,08 · d (d = f(0), Anfangswert) |
| „sinkt jährlich auf 92 %“ | exponentiell, a = 0,92 |

[[Klick]]

**Und bei dieser Tabelle?**

| x | 0 | 1 | 2 | 3 |
| f(x) | 8 | 12 | 18 | 27 |

[[Klick]]

Man vergleicht die Änderungen Δf und die Quotienten benachbarter Werte:

| Schritt | [[+]] Δf = f(x + 1) − f(x) | [[+]] Quotient [[f(x + 1) | f(x)]] |
| von 0 auf 1 | 12 − 8 = 4 | 12 : 8 = 1,5 |
| von 1 auf 2 | 18 − 12 = 6 | 18 : 12 = 1,5 |
| von 2 auf 3 | 27 − 18 = 9 | 27 : 18 = 1,5 |

[[Klick]]

Die Änderungen sind verschieden, die Quotienten sind gleich. Die Funktion ist exponentiell: f(x) = 8 · 1,5ˣ. Pro Schritt kommen 50 % dazu.

> **Tabelle mit gleichen Schritten in x**
> Gleiche Änderungen Δf = f(x + 1) − f(x): linear.
> Gleiche Quotienten [[f(x + 1) | f(x)]]: exponentiell.""")

A('Übung 1: Linear oder exponentiell?', ['m4-ex5-tabelle', 'm4-ex5-zuord', 'm4-ex5-delta', 'm4-ex5-ebike'])

T('Wer überholt wen?', """Stadt A hat 50 000 Einwohner und wächst jedes Jahr um 1 500 Einwohner. Stadt B hat 40 000 Einwohner und wächst jedes Jahr um 4 %. **Holt Stadt B die Stadt A ein, und wenn ja, wann?**

[[Klick]]

[[Bild ex5-staedte]]

~ A(t) = 50 000 + 1 500 · t
~ B(t) = 40 000 · 1,04ᵗ

A hat am Anfang 10 000 Einwohner Vorsprung. Bei B wird aber der jährliche Zuwachs immer größer, weil 4 % von immer mehr genommen werden.

| Jahre | [[+]] A | [[++]] B |
| 10 | 65 000 | 59 210 |
| 15 | 72 500 | 72 038 |
| 16 | 74 000 | 74 919 |

[[Klick]]

Nach 16 Jahren hat B zum ersten Mal mehr Einwohner als A.

**Kann man den Zeitpunkt auch berechnen?**

[[Klick]]

~ A(t) = B(t)
~ 50 000 + 1 500 · t = 40 000 · 1,04ᵗ

Hier hilft der Logarithmus nicht, weil t auch außerhalb der Hochzahl vorkommt. Man braucht Technologie: t ≈ 15,3.

**Mit Technologie:** Die negative Lösung t ≈ −22,1 liegt vor dem Beobachtungsbeginn.
• **GeoGebra (CAS):** NLöse(50000 + 1500t = 40000*1.04^t, t)
• **TI-Nspire CAS:** solve(50000+1500·t=40000·1.04^t,t)
• **ClassPad II:** solve(50000+1500*t=40000*1.04^t,t)

> **Exponentiell überholt linear**
> Exponentielles Wachstum (a > 1) überholt auf lange Sicht jedes lineare Wachstum.""")

T('Welches Modell passt?', """Nach der Einnahme eines Medikaments wird die Menge im Blut stündlich gemessen: 200, 164, 134, 110 und 90 mg. **Passt ein lineares oder ein exponentielles Modell besser?**

[[Klick]]

[[Bild ex5-tab-mess]]

Die Änderungen ΔM sind −36, −30, −24 und −20, also verschieden. Die Quotienten sind ungefähr gleich:

~ 164 : 200 = 0,82
~ 134 : 164 ≈ 0,82
~ 110 : 134 ≈ 0,82

Ein exponentielles Modell passt:

~ M(t) = 200 · 0,82ᵗ

**Was bedeutet 0,82?**

[[Klick]]

Pro Stunde bleiben etwa 82 % übrig. Das heißt, dass pro Stunde etwa 18 % abgebaut werden.

[[Klick]]

[[Bild ex5-messwerte]]

Ein lineares Modell durch die ersten beiden Messwerte wäre L(t) = 200 − 36 · t. Es liegt schon bei t = 2 daneben (128 statt 134) und wird ab t ≈ 5,6 negativ. Eine negative Menge im Blut gibt es nicht.

> **Ist ein Modell angemessen?**
> Passen die Werte?
> Passt das Verhalten auf lange Sicht? Mengen werden nicht negativ, und kein Wachstum geht ewig weiter.
> Jedes Modell gilt nur in einem bestimmten Bereich.""")

A('Übung 2: Vergleichen und bewerten', ['m4-ex5-orte', 'm4-ex5-modell', 'm4-ex5-angemessen'])

T('Das Wichtigste auf einen Blick', """[[Bild ex5-auto]]

| Merkmal | linear | exponentiell |
| pro Schritt | + k | · a |
| Gleichung | k · x + d | c · aˣ |
| Tabelle | gleiches Δf | gleicher Quotient |
| Abnahme | erreicht 0 | erreicht 0 nie |

Exponentielles Wachstum überholt auf lange Sicht jedes lineare Wachstum.

| Aufgabe | Vorgehen |
| Wann überholt …? | Gleichung mit Technologie lösen oder Tabelle |
| Modell bewerten | Werte prüfen, Verhalten auf lange Sicht prüfen, Bereich angeben |

**Typische Fehler:** „Um 3 % pro Jahr“ für linear halten. „10 % des Neupreises“ und „10 % des aktuellen Werts“ verwechseln. Ein Modell weit über den Bereich der Daten hinaus verwenden.""")

A('Selbsttest', ['m4-ex5-st-prozent', 'm4-ex5-st-2aus5', 'm4-ex5-st-luecke', 'm4-ex5-st-follower'])

PFADE.append({'id': 'v-m4-ex-linexp', 'm': 4, 'v': 4, 'neu': 'Fassung 4: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 3: Tabellen mit Pfeilen, eigener Schritt „Allgemein“, Änderungen Δf und Quotienten vergleichen. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Taschengeld-Wette (Animation), Neupreis oder aktueller Wert, Signalwörter, Überholen mit Technologie, Angemessenheit von Modellen.',
              'titel': 'Exponentialfunktionen: Lineares und exponentielles Wachstum vergleichen',
              'beschr': 'Taschengeld-Wette (Animation: jeden Tag 10 € mehr gegen jeden Tag doppelt), gleicher Betrag oder gleicher Prozentsatz, '
                        '„10 % des Neupreises“ gegen „10 % des aktuellen Werts“, Signalwörter, Tabellen prüfen, wann exponentielles Wachstum lineares überholt '
                        '(mit Technologie), Angemessenheit eines Modells bewerten (FA 5.6, FA 2.6). Etwa 40 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 15  Winkelfunktionen 1: Bogenmaß, Sinus- und Cosinusfunktion (FA 6.1, 6.2, 6.4, 6.5, Einheitskreis), Johannes 26.12.2026, 18:02
#     („Bogenmaß, ‚normale‘ Sinus- und Cosinusfunktion aus dem Einheitskreis heraus entwickeln (Animation)“). Aufbau wie OneNote
#     M4Normal_Sicherung26 › Trigonometrische Funktionen (13. und 15. Jänner: Bogenmaß α = b : r, Tabelle Grad/Bogenmaß, H = 1 → Einheitskreis,
#     abgerollter Graph, sin(x + π/2) = cos(x)). Eigene Kontexte, Bilder und Zahlen. Wertetabellen (Johannes 27.12., 11:37).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein Riesenrad hat einen Radius von 30 m. Am Rand leuchtet eine Lampe. Sie startet rechts auf Höhe der Achse, das Rad dreht sich gegen den Uhrzeigersinn. **Wie hoch über der Achse ist die Lampe nach einer Drehung um 150°?**

[[Klick]]

[[Bild wf-riesenrad]]

Die Speiche ist die Hypotenuse. Mit der Achse schließt sie links 180° − 150° = 30° ein:

~ h = 30 · sin 30° = 15

Die Lampe ist 15 m über der Achse. Direkt mit 150° kommt dasselbe heraus:

~ h = 30 · sin 150° = 15

[[Klick]]

| Drehwinkel | [[+]] Höhe |
| 0° | 0 m |
| 30° | 15 m |
| 90° | 30 m |
| 150° | 15 m |
| 180° | 0 m |
| 270° | −30 m |
| 360° | 0 m |

Bei 270° ist die Lampe 30 m unter der Achse, daher das Minus. Nach 360° beginnt alles von vorne.""")

T('Sinus und Cosinus am Einheitskreis', """Den Einheitskreis kennst du aus M3: ein Kreis mit Radius 1. **Wo liest man dort sin 150° und cos 150° ab?**

[[Klick]]

[[Animation einheitskreis]]

Der Winkel α beginnt an der positiven x-Achse und dreht gegen den Uhrzeigersinn. Er führt zum Punkt P am Kreis.

> **Sinus und Cosinus am Einheitskreis**
> P = (cos α | sin α)
> Der Cosinus ist die x-Koordinate, der Sinus ist die y-Koordinate von P.

Das Riesenrad ist ein Einheitskreis, 30-mal vergrößert. Darum gilt h = 30 · sin α für jeden Drehwinkel.

**Ist sin 200° positiv oder negativ?**

[[Klick]]

Negativ: Bei 200° liegt P unter der x-Achse.

**Wie hängen sin α, cos α und tan α zusammen?**

[[Klick]]

Im Bild siehst du ein rechtwinkeliges Dreieck mit der Hypotenuse 1. Die Katheten sind sin α und cos α (ohne Vorzeichen). Mit dem Satz des Pythagoras folgt:

> **Zusammenhänge**
> ~ sin²α + cos²α = 1
> ~ tan α = [[sin α | cos α]]
> Das gilt für jeden Winkel, beim Tangens muss cos α ≠ 0 sein.""")

T('Das Bogenmaß', """Winkel misst du bisher in Grad. Man kann sie auch mit der Bogenlänge messen, das ist das Bogenmaß.

[[Bild wf-bogen]]

> **Bogenmaß**
> ~ α = [[b | r]]
> Winkel = Bogenlänge durch Radius. Das Bogenmaß gibt an, wie oft der Radius in den Bogen passt.

Die Einheit heißt Radiant (rad), meist lässt man sie weg. Ein Winkel ohne Gradzeichen ist im Bogenmaß gemeint.

**Die Lampe (Radius 30 m) legt am Kreis 60 m zurück. Um welchen Winkel hat sich das Riesenrad gedreht?**

[[Klick]]

~ α = [[b | r]] = [[60 | 30]] = 2

**Wie groß ist der volle Winkel 360° im Bogenmaß?**

[[Klick]]

Beim vollen Winkel ist der Bogen b der ganze Kreis. Seine Länge ist der Umfang u = 2 · r · π:

~ b = u = 2 · r · π
~ α = [[b | r]] = [[2 · r · π | r]] = 2π

Also ist 360° = 2π.

[[Klick]]

**Wie berechnet man die Bogenlänge b, wenn man den Winkel kennt?**

[[Klick]]

~ α = [[b | r]] | · r
~ b = α · r

**Das ist der Vorteil von rad:** Die Bogenlänge ist einfach Winkel mal Radius. Am Einheitskreis ist r = 1, dort ist der Winkel genau so groß wie die Bogenlänge.""")

T('Grad und Bogenmaß umrechnen', """Ein ganzer Kreis hat 360° oder 2π, ein halber Kreis also 180° oder π. **Wie groß ist der Winkel 150° im Bogenmaß?**

[[Klick]]

[[Bild wf-umrechnen]]

~ 150° · [[π | 180°]] = [[5π | 6]] ≈ 2,62

**Wie viel Grad hat der Winkel 2?**

[[Klick]]

~ 2 · [[180° | π]] ≈ 114,6°

[[Klick]]

Diese Winkel kommen oft vor:

| Grad | [[+]] Bogenmaß |
| 30° | [[π | 6]] ≈ 0,52 |
| 45° | [[π | 4]] ≈ 0,79 |
| 60° | [[π | 3]] ≈ 1,05 |
| 90° | [[π | 2]] ≈ 1,57 |
| 180° | π ≈ 3,14 |
| 270° | [[3π | 2]] ≈ 4,71 |
| 360° | 2π ≈ 6,28 |

**Welchen Weg legt die Lampe bei der Drehung um 150° zurück?**

[[Klick]]

~ b = α · r = [[5π | 6]] · 30 ≈ 78,5

Sie legt etwa 78,5 m zurück.""")

A('Übung 1: Bogenmaß', ['m4-wf1-tabelle', 'm4-wf1-pizza', 'm4-wf1-param'])

T('Vom Einheitskreis zur Sinusfunktion', """Jetzt misst du den Drehwinkel x im Bogenmaß und trägst die Höhe sin x des Punktes P über x auf. **Welche Kurve entsteht?**

[[Klick]]

[[Animation wfsinus]]

Am Einheitskreis ist der Bogen genau so lang wie der Winkel x in rad. Deshalb kann man den Bogen (violett) auf der x-Achse abrollen. Darüber zeichnet man die Höhe von P.

| x | [[+]] sin x |
| 0 | 0 |
| [[π | 6]] | 0,5 |
| [[π | 2]] | 1 |
| [[5π | 6]] | 0,5 |
| π | 0 |
| [[3π | 2]] | −1 |
| 2π | 0 |

[[Klick]]

> **Sinusfunktion**
> ~ f(x) = sin(x)
> Zu jedem Winkel x im Bogenmaß gehört die y-Koordinate von P am Einheitskreis.
> Alle Werte liegen zwischen −1 und 1.

**Für welche x zwischen 0 und 2π ist sin x negativ?**

[[Klick]]

Für π < x < 2π: Dort liegt P unter der x-Achse.""")

T('Die Cosinusfunktion', """Statt der Höhe kannst du auch die x-Koordinate von P auftragen. **Wie sieht der Graph von cos(x) aus?**

[[Klick]]

[[Animation wfcosinus]]

| x | [[+]] cos x |
| 0 | 1 |
| [[π | 2]] | 0 |
| π | −1 |
| [[3π | 2]] | 0 |
| 2π | 1 |

[[Klick]]

**Was hat der Cosinus mit dem Sinus zu tun?**

[[Klick]]

[[Bild wf-verschoben]]

Beide Graphen haben dieselbe Form. Der Sinus erreicht den Wert 1 bei [[π | 2]], der Cosinus schon bei 0.

> **Cosinus und Sinus**
> ~ cos(x) = sin(x + [[π | 2]])
> Verschiebt man den Graphen der Sinusfunktion um [[π | 2]] nach links, erhält man den Graphen der Cosinusfunktion.""")

T('Die Periode 2π', """Das Riesenrad dreht sich weiter, eine zweite Runde, eine dritte Runde. **Was passiert mit der Höhe der Lampe?**

[[Klick]]

[[Bild wf-periode]]

Nach jeder ganzen Umdrehung ist P wieder an derselben Stelle. Darum wiederholen sich alle Werte nach 2π. Sinus und Cosinus sind **periodisch**.

> **Periode 2π**
> ~ sin(x + 2π) = sin(x)
> ~ cos(x + 2π) = cos(x)

[[Klick]]

**Wie hoch über der Achse ist die Lampe beim Drehwinkel x = 2?**

[[Klick]]

~ h(2) = 30 · sin(2) ≈ 27,28

Sie ist etwa 27,28 m über der Achse.

**Mit Technologie:** Hier muss im Bogenmaß gerechnet werden.
• **GeoGebra:** rechnet ohne Gradzeichen von selbst im Bogenmaß
• **TI-Nspire:** den Winkel in den Dokument­einstellungen auf Bogenmaß stellen
• **ClassPad II:** unten in der Statusleiste den Winkel auf Bogenmaß (Rad) stellen
• **Taschenrechner:** den Modus RAD einstellen""")

A('Übung 2: Sinus und Cosinus', ['m4-wf2-werte', 'm4-wf2-graph', 'm4-wf2-riesenrad'])

T('Das Wichtigste auf einen Blick', """[[Bild wf-ueberblick]]

| Begriff | Bedeutung |
| Einheitskreis | cos x ist die x-Koordinate, sin x die y-Koordinate des Punktes P |
| Bogenmaß | α = [[b | r]], Bogenlänge geteilt durch Radius |
| Umrechnen | 180° = π, also · [[π | 180°]] oder · [[180° | π]] |
| Periode | 2π, also sin(x + 2π) = sin(x) |
| Verschiebung | cos(x) = sin(x + [[π | 2]]) |

| x | sin x | cos x |
| 0 | 0 | 1 |
| [[π | 2]] | 1 | 0 |
| π | 0 | −1 |
| [[3π | 2]] | −1 | 0 |
| 2π | 0 | 1 |

**Typische Fehler:** Den Rechner auf Grad lassen, obwohl im Bogenmaß gerechnet wird. Beim Umrechnen [[π | 180°]] und [[180° | π]] vertauschen. Die Verschiebung nach links mit „nach rechts“ verwechseln.""")

A('Selbsttest', ['m4-wf-st-bogen', 'm4-wf-st-zuord', 'm4-wf-st-luecke', 'm4-wf-st-ventil'])

PFADE.append({'id': 'v-m4-wf-grund', 'm': 4, 'v': 4, 'neu': 'Fassung 4: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 3: Zahlenbeispiel am Riesenrad zuerst, dann allgemein, Bogenmaß und Umrechnen mit Pfeilbild, weniger Aufgaben. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Riesenrad, Einheitskreis, Bogenmaß mit Schnurstücken (Animation), Umrechnen in Tabellen, Sinus- und Cosinusfunktion aus dem Einheitskreis abgerollt (Animationen), Periode 2π, Technologie.',
              'titel': 'Winkelfunktionen: Bogenmaß, Sinus- und Cosinusfunktion',
              'beschr': 'Riesenrad und Einheitskreis (sin und cos für jeden Winkel), Bogenmaß als Bogenlänge durch Radius, Grad und Bogenmaß umrechnen, '
                        'Sinus- und Cosinusfunktion aus dem Einheitskreis abgerollt (Animationen), cos(x) = sin(x + π/2), Periode 2π, Werte mit Technologie '
                        '(FA 6.1, FA 6.2, FA 6.4, FA 6.5). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 16  Winkelfunktionen 2: Allgemeine Sinusfunktion (FA 6.1, 6.2, 6.3), Johannes 26.12.2026, 18:02 („allgemeine Sinusfunktion, Wirkung
#     der Parameter mit Animation (r, ω, T)“). Aufbau wie OneNote M4Normal_Sicherung26 › 15. Jänner („5.6 Allgemeine Sinusfkt.“:
#     f(t) = r · sin(ω · t), Elongation, Amplitude r, Schwingungsdauer T = 2π : ω, ω = Anzahl der Schwingungen in [0; 2π],
#     Physik r · sin(ω · t), Mathematik a · sin(b · x)). Kein Hinweis auf A der Formelsammlung (Johannes 27.12., 11:31). Eigene Kontexte und Zahlen.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein Körper hängt an einer Feder und schwingt auf und ab, 2 cm nach oben und 2 cm nach unten. Ein Stift am Körper schreibt auf einen Papierstreifen, der gleichmäßig nach links gezogen wird. **Welche Kurve entsteht auf dem Papier?**

[[Klick]]

[[Animation wffeder]]

Es entsteht eine Sinuskurve. Die Auslenkung aus der Ruhelage (Elongation) hängt von der Zeit t ab:

~ f(t) = 2 · sin(t)

| t in s | [[+]] f(t) in cm |
| 0 | 0 |
| [[π | 2]] | 2 |
| π | 0 |
| [[3π | 2]] | −2 |
| 2π | 0 |

Nach 2π ≈ 6,28 Sekunden ist eine Schwingung fertig, dann beginnt alles von vorne.""")

T('Weiter ausgelenkt', """Der Körper wird 3 cm statt 2 cm weit ausgelenkt, sonst bleibt alles gleich. **Was ändert sich an der Kurve, und was bleibt gleich?**

[[Klick]]

[[Bild wf-amplitude]]

| t | 2 · sin(t) | [[+]] 3 · sin(t) |
| 0 | 0 | 0 |
| [[π | 2]] | 2 | 3 |
| π | 0 | 0 |
| [[3π | 2]] | −2 | −3 |
| 2π | 0 | 0 |

[[Klick]]

Die Kurve wird höher und tiefer. Die Nullstellen und die Dauer einer Schwingung bleiben gleich.

Die größte Auslenkung heißt **Amplitude**: zuerst 2 cm, dann 3 cm.""")

T('Schneller schwingen', """Mit einer härteren Feder schwingt der Körper schneller: g(t) = 2 · sin(2t). **Wie lange dauert jetzt eine Schwingung?**

[[Klick]]

[[Bild wf-omega]]

| t | [[+]] 2t | [[++]] 2 · sin(2t) |
| 0 | 0 | 0 |
| [[π | 4]] | [[π | 2]] | 2 |
| [[π | 2]] | π | 0 |
| [[3π | 4]] | [[3π | 2]] | −2 |
| π | 2π | 0 |

[[Klick]]

Eine Schwingung ist fertig, wenn in der Klammer 2π steht. Die Dauer T heißt **Periode**:

~ 2 · T = 2π | : 2
~ T = π ≈ 3,14

Eine Schwingung dauert nur noch etwa 3,14 s. Im Intervall [0; 2π] liegen jetzt zwei Schwingungen statt einer.""")

T('Allgemein: f(t) = r · sin(ω · t)', """Statt der Amplitude 2 schreibt man r, statt der Zahl vor t schreibt man ω (griechisch „omega“). **Wie lange dauert dann eine Schwingung?**

[[Klick]]

[[Bild wf-allg]]

~ ω · T = 2π | : ω
~ T = [[2π | ω]]

> **Allgemeine Sinusfunktion**
> ~ f(t) = r · sin(ω · t)
> r ist die Amplitude, der größte Funktionswert.
> ω ist die Anzahl der Schwingungen in [0; 2π].
> T ist die Periode, die Dauer einer Schwingung, zum Beispiel von einem Berg zum nächsten:
> ~ T = [[2π | ω]]
> ~ ω = [[2π | T]]

ω heißt in der Physik Kreisfrequenz. In der Mathematik schreibt man meist x statt t und andere Buchstaben für die Parameter. Gemeint ist dasselbe:

| Bedeutung | Physik | Mathe |
| Funktion | r · sin(ω · t) | a · sin(b · x) |
| Amplitude | r | a |
| Anzahl der Schwingungen in [0; 2π] | ω | b |
| Periode | [[2π | ω]] | [[2π | b]] |""")

T('Was bewirken r und ω?', """In der Animation kannst du r und ω mit den Reglern verändern. **Was passiert mit dem Graphen, wenn ω größer wird? Und was macht r?**

[[Klick]]

[[Animation wfparam]]

> **Wirkung von r und ω**
> Großes r: Der Graph wird in y-Richtung gestreckt.
> Großes ω: Der Graph wird in t-Richtung gestaucht. Je größer ω, desto kürzer dauert eine Schwingung.""")

A('Übung 1: Amplitude, ω und Periode', ['m4-wf3-tabelle', 'm4-wf3-periode', 'm4-wf3-param'])

T('Parameter aus dem Graphen ablesen', """Abgebildet ist der Graph einer Funktion f(x) = a · sin(b · x). **Wie groß sind a und b?**

[[Bild wf-ablesen]]

[[Klick]]

Der höchste Funktionswert ist 1,5, also ist a = 1,5.

Im Intervall [0; 2π] liegen zwei Schwingungen, also ist b = 2. Kontrolle: Eine Schwingung dauert π.

~ b = [[2π | T]] = [[2π | π]] = 2

Die Funktionsgleichung lautet:

~ f(x) = 1,5 · sin(2x)

**Ein anderer Graph hat den größten Wert 4, und eine Schwingung dauert 4π. Wie lautet seine Gleichung?**

[[Klick]]

~ a = 4
~ b = [[2π | 4π]] = 0,5
~ f(x) = 4 · sin(0,5x)""")

A('Übung 2: Ablesen und Kontexte', ['m4-wf3-ablesen', 'm4-wf4-ab', 'm4-wf4-riesenrad', 'm4-wf4-2aus5'])

T('Das Wichtigste auf einen Blick', """[[Bild wf-allg]]

| Parameter | Bedeutung |
| r (a) | Amplitude, größter Funktionswert |
| ω (b) | Anzahl der Schwingungen in [0; 2π]: Stauchen oder Strecken in t-Richtung |

~ T = [[2π | ω]]
~ ω = [[2π | T]]

| Ablesen | Vorgehen |
| r | höchsten Funktionswert ablesen |
| ω | Schwingungen in [0; 2π] zählen, oder 2π durch die Periode teilen |

**Typische Fehler:** T = 2π · ω statt 2π : ω rechnen. Die Periode mit ω verwechseln. Den Rechner auf Grad lassen.""")

A('Selbsttest', ['m4-wf-st2-ablesen', 'm4-wf-st2-2aus5', 'm4-wf-st2-luecke', 'm4-wf-st2-feder'])

PFADE.append({'id': 'v-m4-wf-allg', 'm': 4, 'v': 3, 'neu': 'Fassung 3: Federpendel als durchgehendes Beispiel, danach eigener Schritt „Allgemein“ mit Graph, weniger Aufgaben, ohne Netzspannung. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Federpendel schreibt auf einen Papierstreifen (Animation), Amplitude r, ω und Periode T (Animation mit gefärbten Schwingungen), Parameter ablesen, Physik und Mathematik, Netzspannung.',
              'titel': 'Winkelfunktionen: Allgemeine Sinusfunktion',
              'beschr': 'Federpendel mit Papierstreifen (Animation), Amplitude r, Kreisfrequenz ω als Anzahl der Schwingungen in [0; 2π], Periode T = 2π : ω '
                        '(Animation mit gefärbten Schwingungen), Parameter aus dem Graphen ablesen, r · sin(ω · t) und a · sin(b · x) '
                        '(FA 6.1, FA 6.2, FA 6.3). Etwa 45 Minuten.',
              'schritte': _s})

# Aufgabenpakete (Hausübung für etwa eine Woche), Regel vom 25.12.: jeder Lernpfad bekommt ein Paket
PKV_M4 = 2
PKNEU_M4 = 'Fassung 2: drei klassische Trainingsaufgaben wie im Schulbuch dazu (Serien und Textaufgaben, Johannes 26.12.: bis M5 klassische Schularbeiten). Fassung 1: Hausübung für etwa eine Woche, ein, zwei leichte Aufgaben, dann Typ 1 und Typ 2 auf Maturaniveau.'
for _kurz, _titel, _zus, _ids in [
  ('tupel', 'Vektoren als Zahlentupel',
   'Hausübung für etwa eine Woche: zwei leichte Rechenaufgaben zum Einstieg, drei klassische Trainingsaufgaben (Serien und Textaufgabe), dann Typ 1 zum Deuten im Kontext, zu Rechenregeln und mit Parameter und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m4-pk-vt-rechnen', 'm4-pk-vt-skalar', 'm4-pk-vt-k1', 'm4-pk-vt-k2', 'm4-pk-vt-k3', 'm4-pk-vt-deuten', 'm4-pk-vt-2aus5', 'm4-pk-vt-luecke', 'm4-pk-vt-mischung', 'm4-pk-vt-param', 'm4-pk-vt-t2']),
  ('pfeile', 'Punkte und Vektoren',
   'Hausübung für etwa eine Woche: zwei leichte Rechenaufgaben zum Einstieg, drei klassische Trainingsaufgaben (Serien und Textaufgabe), dann Typ 1 mit Vektoren im Gitter, Parallelogramm und Parameter und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m4-pk-pp-vektor', 'm4-pk-pp-schaft', 'm4-pk-pp-k1', 'm4-pk-pp-k2', 'm4-pk-pp-k3', 'm4-pk-pp-ablesen', 'm4-pk-pp-2aus5', 'm4-pk-pp-luecke', 'm4-pk-pp-zuord', 'm4-pk-pp-param', 'm4-pk-pp-t2']),
  ('rechnen', 'Rechnen mit Vektoren',
   'Hausübung für etwa eine Woche: zwei leichte Rechenaufgaben zum Einstieg, drei klassische Trainingsaufgaben (Serien und Textaufgabe), dann Typ 1 mit Vektoren im Gitter, Mittelpunkt, Teilungspunkt und Parameter und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m4-pk-rp-linear', 'm4-pk-rp-mitte', 'm4-pk-rp-k1', 'm4-pk-rp-k2', 'm4-pk-rp-k3', 'm4-pk-rp-k4', 'm4-pk-rp-k5', 'm4-pk-rp-gitter', 'm4-pk-rp-2aus5', 'm4-pk-rp-luecke', 'm4-pk-rp-teilung', 'm4-pk-rp-param', 'm4-pk-rp-t2']),
  ('normal', 'Länge, Parallelität und Orthogonalität',
   'Hausübung für etwa eine Woche: zwei leichte Rechenaufgaben zum Einstieg, drei klassische Trainingsaufgaben (Serien und Textaufgabe), dann Typ 1 zu Normalvektoren, Parallelität, Rechteck und Parameter und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m4-pk-ln-laenge', 'm4-pk-ln-kipp', 'm4-pk-ln-k1', 'm4-pk-ln-k2', 'm4-pk-ln-k3', 'm4-pk-ln-2aus5', 'm4-pk-ln-param', 'm4-pk-ln-rechteck', 'm4-pk-ln-zuord', 'm4-pk-ln-luecke', 'm4-pk-ln-t2']),
  ('param', 'Geraden in Parameterform',
   'Hausübung für etwa eine Woche: zwei leichte Rechenaufgaben zum Einstieg, drei klassische Trainingsaufgaben (Serien und Textaufgabe), dann Typ 1 zu Punkten auf Geraden, Achsenschnitt, Strecke und fehlender Koordinate und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m4-pk-gp-punkte', 'm4-pk-gp-zwei', 'm4-pk-gp-k1', 'm4-pk-gp-k2', 'm4-pk-gp-k3', 'm4-pk-gp-2aus5', 'm4-pk-gp-luecke', 'm4-pk-gp-fehlt', 'm4-pk-gp-zuord', 'm4-pk-gp-strecke', 'm4-pk-gp-t2']),
  ('lage', 'Lage zweier Geraden',
   'Hausübung für etwa eine Woche: zwei leichte Rechenaufgaben zum Einstieg, drei klassische Trainingsaufgaben (Serien und Textaufgabe), dann Typ 1 zu Lage, Schnittpunkt, Parameter und Bewegungen und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m4-pk-lg-pruef', 'm4-pk-lg-schnitt', 'm4-pk-lg-k1', 'm4-pk-lg-k2', 'm4-pk-lg-k3', 'm4-pk-lg-2aus5', 'm4-pk-lg-luecke', 'm4-pk-lg-param', 'm4-pk-lg-zuord', 'm4-pk-lg-treffen', 'm4-pk-lg-t2']),
  ('nvform', 'Normalvektorform und Geradengleichung',
   'Hausübung für etwa eine Woche: zwei leichte Rechenaufgaben zum Einstieg, drei klassische Trainingsaufgaben (Serien und Textaufgabe), dann Typ 1 zu Punkten auf Geraden, Normalvektoren, Parallelität und Parameter und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m4-pk-nv-aufstellen', 'm4-pk-nv-achsen', 'm4-pk-nv-k1', 'm4-pk-nv-k2', 'm4-pk-nv-k3', 'm4-pk-nv-2aus5', 'm4-pk-nv-luecke', 'm4-pk-nv-param', 'm4-pk-nv-zuord', 'm4-pk-nv-fehlt', 'm4-pk-nv-t2']),
  ('formen', 'Darstellungsformen von Geraden',
   'Hausübung für etwa eine Woche: zwei leichte Umwandlungen zum Einstieg, drei klassische Trainingsaufgaben (Serien und Textaufgabe), dann Typ 1 zu Gleichung, Steigung, Parameterform, Parameter und Normale und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m4-pk-df-pgl', 'm4-pk-df-kd', 'm4-pk-df-k1', 'm4-pk-df-k2', 'm4-pk-df-k3', 'm4-pk-df-2aus5', 'm4-pk-df-luecke', 'm4-pk-df-param', 'm4-pk-df-zuord', 'm4-pk-df-normale', 'm4-pk-df-t2']),
  ('lgs', 'Lagebeziehungen und Gleichungssysteme',
   'Hausübung für etwa eine Woche: zwei leichte Schnittpunkte zum Einstieg, drei klassische Trainingsaufgaben (Serien und Textaufgabe), dann Typ 1 zu Lösungsfällen und Parametern (parallel, ident, normal) und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m4-pk-lb-schnitt', 'm4-pk-lb-einsetzen', 'm4-pk-lb-k1', 'm4-pk-lb-k2', 'm4-pk-lb-k3', 'm4-pk-lb-2aus5', 'm4-pk-lb-luecke', 'm4-pk-lb-param', 'm4-pk-lb-ident', 'm4-pk-lb-normal', 'm4-pk-lb-lage', 'm4-pk-lb-t2'])]:
    PAKETE.append({'id': 'pk-m4-' + _kurz, 'm': 4, 'v': PKV_M4, 'neu': PKNEU_M4, 'titel': 'Übung: ' + _titel,
                   'beschr': 'Passt zum Lernpfad „' + _titel + '“. ' + _zus, 'aufgaben': _ids})
# Johannes 27.12.: „Vektor“ statt „Pfeil“, neue Titel der Lernpfade 2 und 3, Eingaben als Spaltenvektor bzw. Punkt (patch162)
for _p in PAKETE:
    if _p['id'] in ('pk-m4-pfeile', 'pk-m4-rechnen'):
        _p['v'] = 3
        _p['neu'] = 'Fassung 3: neuer Titel („' + _p['titel'][7:] + '“), „Vektor“ statt „Pfeil“, Eingaben als Spaltenvektor bzw. Punkt. ' + PKNEU_M4
# Johannes 27.12., 19:57: Weg mit Höhenunterschied passt nicht zur Karte, Aufgabe Bank am Feldweg im flachen Land
for _p in PAKETE:
    if _p['id'] == 'pk-m4-rechnen':
        _p['v'] = 5
        _p['neu'] = 'Fassung 5: zwei klassische Aufgaben zum Aneinanderhängen dazu (drei Kräfte an einer Kiste, Bootsfahrt in zwei Teilwegen, jeweils mit Lösungsskizze). Fassung 4: Die Aufgabe mit Bank und Brunnen spielt jetzt im flachen Land (Feldweg statt Wanderweg auf einen Gipfel). ' + _p['neu']
        _p['beschr'] = _p['beschr'].replace('drei klassische Trainingsaufgaben (Serien und Textaufgabe)', 'fünf klassische Trainingsaufgaben (Serien, Textaufgabe, Kräftesumme und Teilwege)')
        assert 'fünf klassische' in _p['beschr']
# Johannes 27.12., 21:04: Studierende beantworten immer die gestellte Frage (Aufgabe Ident oder parallel? mit Antwortteil)
for _p in PAKETE:
    if _p['id'] == 'pk-m4-lage':
        _p['v'] = 3
        _p['neu'] = 'Fassung 3: Bei „Ident oder verschieden?“ beantwortest du zum Schluss die Frage. ' + _p['neu']
# Johannes 29.12., 15:25: Schnittpunkt mit Parameterform und Gleichung kommt bei der Matura nicht vor, Aufgabe nur in der Bank
for _p in PAKETE:
    if _p['id'] == 'pk-m4-lgs':
        _p['v'] = 3
        _p['neu'] = 'Fassung 3: drei neue Aufgaben mit Parametern (ident, normal, Gerade in Parameterform). „Schnittpunkt mit Parameterform“ und „Gleichungssystem und Lösung“ stehen jetzt in der Aufgabenbank. ' + _p['neu']
# Exponentialfunktionen (Lernpfade 10 bis 14), eigene Pakete in Fassung 1
PAKETE.append({'id': 'pk-m4-ex-grundlagen', 'm': 4, 'v': 2, 'neu': 'Fassung 2: Neu sind zwei Aufgaben, bei denen der Anfangswert nicht gegeben ist (Steigende Mieten, Anfangswert gesucht). Die Zweierschritte sind jetzt in der Aufgabenbank.',
               'titel': 'Übung: Exponentialfunktionen: Grundlegende Eigenschaften',
               'beschr': 'Passt zum Lernpfad „Exponentialfunktionen: Grundlegende Eigenschaften“. Hausübung für etwa eine Woche: sechs klassische Trainingsaufgaben '
                         '(Tabelle vorwärts und zurück, Prozent und Faktor, Sparbuch, Wertverlust, steigende Mieten, Anfangswert gesucht), dann Typ 1 zum Deuten und Zuordnen und eine Typ-2-Aufgabe.',
               'aufgaben': ['m4-pk-ex1-tabelle', 'm4-pk-ex1-prozent', 'm4-pk-ex1-sparbuch', 'm4-pk-ex1-auto', 'm4-pk-ex1-miete', 'm4-pk-ex1-rueck', 'm4-pk-ex1-2aus5', 'm4-pk-ex1-zuord', 'm4-pk-ex1-teich']})
PAKETE.append({'id': 'pk-m4-ex-halbwert', 'm': 4, 'v': 1, 'neu': 'Fassung 1: Hausübung für etwa eine Woche.',
               'titel': 'Übung: Exponentialfunktionen: Halbwertszeit, Verdopplungszeit und Faktor bestimmen',
               'beschr': 'Passt zum Lernpfad „Exponentialfunktionen: Halbwertszeit, Verdopplungszeit und Faktor bestimmen“. Hausübung für etwa eine Woche: fünf klassische Trainingsaufgaben '
                         '(Halbwertszeit in der Tabelle, Verdopplung beim Sparen, Mietpreis, zwei Werte, Verdopplungszeit im Graphen), dann Typ 1 zu Halbwertszeit und Faktor und eine Typ-2-Aufgabe mit Modellkritik.',
               'aufgaben': ['m4-pk-ex2-caesium', 'm4-pk-ex2-sparen', 'm4-pk-ex2-preis', 'm4-pk-ex2-zweiwerte', 'm4-pk-ex2-graph', 'm4-pk-ex2-2aus5', 'm4-pk-ex2-luecke', 'm4-pk-ex2-t2']})
PAKETE.append({'id': 'pk-m4-ex-log', 'm': 4, 'v': 1, 'neu': 'Fassung 1: Hausübung für etwa eine Woche.',
               'titel': 'Übung: Exponentialfunktionen: Logarithmus und Exponentialgleichungen',
               'beschr': 'Passt zum Lernpfad „Exponentialfunktionen: Logarithmus und Exponentialgleichungen“. Hausübung für etwa eine Woche: fünf klassische Trainingsaufgaben '
                         '(Zehnerlogarithmen ohne Taschenrechner, Gleichungen lösen, Kapital, Bakterien, Wertverlust), dann Typ 1 zu Lösungen von Exponentialgleichungen und eine Typ-2-Aufgabe.',
               'aufgaben': ['m4-pk-ex3-lg', 'm4-pk-ex3-gleichungen', 'm4-pk-ex3-kapital', 'm4-pk-ex3-bakterien', 'm4-pk-ex3-abnahme', 'm4-pk-ex3-2aus5', 'm4-pk-ex3-zuord', 'm4-pk-ex3-t2']})
PAKETE.append({'id': 'pk-m4-ex-zeit', 'm': 4, 'v': 1, 'neu': 'Fassung 1: Hausübung für etwa eine Woche.',
               'titel': 'Übung: Exponentialfunktionen: Zeiten berechnen und die Basis e',
               'beschr': 'Passt zum Lernpfad „Exponentialfunktionen: Zeiten berechnen und die Basis e“. Hausübung für etwa eine Woche: fünf klassische Trainingsaufgaben '
                         '(Verdopplung und Halbierung, Knochenfunde, Umrechnen in die e-Form, Bakterien, Medikament), dann Typ 1 zur Basis e und zu Halbwertszeiten und eine Typ-2-Aufgabe.',
               'aufgaben': ['m4-pk-ex4-tau', 'm4-pk-ex4-c14', 'm4-pk-ex4-umrechnen', 'm4-pk-ex4-bakterien', 'm4-pk-ex4-medikament', 'm4-pk-ex4-2aus5', 'm4-pk-ex4-luecke', 'm4-pk-ex4-t2']})
PAKETE.append({'id': 'pk-m4-ex-linexp', 'm': 4, 'v': 1, 'neu': 'Fassung 1: Hausübung für etwa eine Woche.',
               'titel': 'Übung: Exponentialfunktionen: Lineares und exponentielles Wachstum vergleichen',
               'beschr': 'Passt zum Lernpfad „Exponentialfunktionen: Lineares und exponentielles Wachstum vergleichen“. Hausübung für etwa eine Woche: drei klassische Trainingsaufgaben '
                         '(Tabelle linear und exponentiell, Mieterhöhung, zwei Firmen mit Technologie), Typ 1 zu Signalwörtern, Eigenschaften und Messwerten und eine Typ-2-Aufgabe mit Modellkritik.',
               'aufgaben': ['m4-pk-ex5-tabelle', 'm4-pk-ex5-miete', 'm4-pk-ex5-firma', 'm4-pk-ex5-erkennen', 'm4-pk-ex5-zuord', 'm4-pk-ex5-2aus5', 'm4-pk-ex5-pruefen', 'm4-pk-ex5-t2']})
PAKETE.append({'id': 'pk-m4-wf-grund', 'm': 4, 'v': 1, 'neu': 'Fassung 1: Hausübung für etwa eine Woche.',
               'titel': 'Übung: Winkelfunktionen: Bogenmaß, Sinus- und Cosinusfunktion',
               'beschr': 'Passt zum Lernpfad „Winkelfunktionen: Bogenmaß, Sinus- und Cosinusfunktion“. Hausübung für etwa eine Woche: drei klassische Trainingsaufgaben '
                         '(Umrechnungstabelle, Minutenzeiger, Werte mit Technologie), Werte am Einheitskreis, Typ 1 zu Graph, Eigenschaften und Verschiebung und eine Typ-2-Aufgabe zum Riesenrad.',
               'aufgaben': ['m4-pk-wf1-tabelle', 'm4-pk-wf1-uhr', 'm4-pk-wf1-rechner', 'm4-pk-wf1-werte', 'm4-pk-wf1-welche', 'm4-pk-wf1-2aus5', 'm4-pk-wf1-luecke', 'm4-pk-wf1-t2']})
PAKETE.append({'id': 'pk-m4-wf-allg', 'm': 4, 'v': 1, 'neu': 'Fassung 1: Hausübung für etwa eine Woche.',
               'titel': 'Übung: Winkelfunktionen: Allgemeine Sinusfunktion',
               'beschr': 'Passt zum Lernpfad „Winkelfunktionen: Allgemeine Sinusfunktion“. Hausübung für etwa eine Woche: drei klassische Trainingsaufgaben '
                         '(Wertetabelle, ω und Periode, Nähmaschine), Parameter ablesen, Typ 1 zu Amplitude und Periode und eine Typ-2-Aufgabe zum Fahrraddynamo.',
               'aufgaben': ['m4-pk-wf2-tabelle', 'm4-pk-wf2-periode', 'm4-pk-wf2-naehen', 'm4-pk-wf2-ablesen', 'm4-pk-wf2-zuord', 'm4-pk-wf2-2aus5', 'm4-pk-wf2-luecke', 'm4-pk-wf2-t2']})
# Johannes 29.12.: Punkte ( | ), Vektoren als Spalte und Gleichungen direkt eingeben statt in Tabellen (nach allen Fassungen oben)
for _p in PAKETE:
    if _p['id'] in ['pk-m4-' + k for k in 'tupel pfeile rechnen normal param lage nvform formen lgs'.split()]:
        _p['v'] += 1
        _p['neu'] = 'Fassung %d: Punkte, Vektoren und Gleichungen gibst du in mathematischer Schreibweise ein. ' % _p['v'] + _p['neu']
# Johannes 30.12.: Mittelpunkt als 1/2 · (A + B) statt (A + B) : 2
for _p in PAKETE:
    if _p['id'] == 'pk-m4-rechnen':
        _p['v'] += 1
        _p['neu'] = 'Fassung %d: Mittelpunkt als ½ · (A + B) geschrieben. ' % _p['v'] + _p['neu']
