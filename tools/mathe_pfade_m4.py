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

Die Einnahmen an beiden Tagen kann man auch einzeln ausrechnen: [[→D]] · [[→P]] = 35 · 2 + 20 · 1 + 10 · 3 = 70 + 20 + 30 = 120, und 131 + 120 = 251.

> **Vektor oder Zahl?**
> | Rechnung | Ergebnis |
> | Vektor + Vektor | ein Vektor |
> | Vektor − Vektor | ein Vektor |
> | Zahl · Vektor | ein Vektor |
> | Vektor · Vektor (Skalarprodukt) | eine Zahl |""")

A('Übung 2: Skalarprodukt und Deuten', ['m4-vt-skalar', 'm4-vt-einnahmen', 'm4-vt-zuord'])

T('Das Wichtigste auf einen Blick', """| Begriff | Bedeutung und Beispiel |
| Vektor | Zahlenliste in fester Reihenfolge, z. B. [[→M]] = [[vek 40; 15; 12]] |
| Koordinaten | die Zahlen im Vektor, a₁, a₂, … |
| Addieren | koordinatenweise: [[vek a₁; a₂; a₃]] + [[vek b₁; b₂; b₃]] = [[vek a₁ + b₁; a₂ + b₂; a₃ + b₃]] |
| Subtrahieren | koordinatenweise: [[vek a₁; a₂; a₃]] − [[vek b₁; b₂; b₃]] = [[vek a₁ − b₁; a₂ − b₂; a₃ − b₃]] |
| Vielfaches | jede Koordinate mal r: r · [[vek a₁; a₂; a₃]] = [[vek r · a₁; r · a₂; r · a₃]], das Ergebnis ist ein Vektor |
| Skalar­produkt | [[vek a₁; a₂; a₃]] · [[vek b₁; b₂; b₃]] = a₁ · b₁ + a₂ · b₂ + a₃ · b₃, das Ergebnis ist eine Zahl |
| im Kontext | Menge mal Preis ergibt Einnahmen, eine Differenz ergibt die Änderung |

**Typische Fehler:** die Reihenfolge der Koordinaten vertauschen; bei [[→D]] − [[→M]] Montag minus Dienstag rechnen; beim Skalarprodukt einen Vektor statt einer Zahl angeben; zu einem Vektor eine Zahl addieren.""")

A('Selbsttest', ['m4-vt-st-2aus5', 'm4-vt-st-luecke', 'm4-vt-st-theater'])

PFADE.append({'id': 'v-m4-tupel', 'm': 4, 'v': 5, 'neu': 'Fassung 5: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 4: Skalarprodukt im Bild sofort als Summe in einer Zeile, Merkbox „Vektor oder Zahl?“ als Tabelle, Rechenregeln im „Wichtigsten“ allgemein angeschrieben. Fassung 3: Tabelle „Vektoren und Koordinaten“ am Handy schmäler (zwei Spalten). Satz am Ende ohne „Pfeile“.',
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

Punkte und Vektoren schreibt man mit ihren Koordinaten, entweder nebeneinander in einer Zeile oder untereinander in einer Spalte:

| | Zeilenform | Spaltenform |
| Punkt A | A = (1 | 2) | A = [[vek 1; 2]] |
| Vektor [[→AB]] | [[→AB]] = (4 | 2) | [[→AB]] = [[vek 4; 2]] |

In Angaben stehen Punkte meist in Zeilenform. Zum Rechnen schreibt man Punkte und Vektoren meist in Spaltenform, dann stehen die Koordinaten schön untereinander.

> **Zeilenform und Spaltenform**
> Punkte und Vektoren kann man in Zeilenform oder in Spaltenform schreiben. Gerechnet wird meist in Spaltenform:
> ~ A = (1 | 2) = [[vek 1; 2]]""")

T('Vektoren verschieben', """Eine zweite Gruppe startet woanders im Park. Auch sie geht 4 Kästchen nach rechts und 2 nach oben. **Gehört ihr Weg zum selben Vektor [[vek 4; 2]]?**

[[Klick]]

[[Animation pfeil]]

Ja. Ein Vektor beginnt im **Schaft** und endet in der **Spitze**. Wo man ihn einzeichnet, spielt keine Rolle: Man darf einen Vektor beliebig verschieben, es bleibt derselbe Vektor. Es zählt nur, wie weit es nach rechts oder links und wie weit nach oben oder unten geht.

> **Vektoren verschieben**
> [[Bild mb-verschieben]]
> Verschiebt man einen Vektor, bleibt er derselbe Vektor. Gleich lange, parallele und gleich gerichtete Vektoren sind also gleich.""")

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

A('Übung 1: Vektoren ablesen und berechnen', ['m4-pp-ablesen', 'm4-pp-spitze', 'm4-pp-gegen'])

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
| Zeilen- und Spaltenform | A = (1 | 2) = [[vek 1; 2]], gerechnet wird meist in Spaltenform |
| Verschieben | Ein verschobener Vektor bleibt derselbe Vektor. |
| Spitze minus Schaft | [[→AB]] = B − A |
| Gegenvektor | [[→BA]] = −[[→AB]], beide Vorzeichen wechseln |
| Punkt plus Vektor | B = A + [[→AB]] |
| Vektoren aneinanderhängen | [[→AB]] + [[→BC]] = [[→AC]] |
| Parallelogramm ABCD | D = A + [[→BC]] |
| Muster | gleiche Seiten in gleicher Richtung sind derselbe Vektor |

**Typische Fehler:** A − B statt B − A rechnen; die Koordinaten der Spitze statt Spitze minus Schaft angeben; beim Ablesen das Minus für „nach links“ oder „nach unten“ vergessen; beim Parallelogramm den Gegenvektor erwischen.""")

A('Selbsttest', ['m4-pp-st-zuord', 'm4-pp-st-luecke', 'm4-pp-st-olauf'])

PFADE.append({'id': 'v-m4-pfeile', 'm': 4, 'v': 10, 'neu': 'Fassung 10: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 9: Merkbox Parallelogramm mit AB = DC und AD = BC (gegenüberliegende Seiten), Skizze mit allen vier Vektoren. Fassung 8: Merkboxen mit allgemeiner Skizze. Fassung 7: „Spitze minus Schaft“ Schritt für Schritt (Animation: Punkte, dann BC, dann Gegenvektor), Merkbox mit allgemeiner Skizze. Vektoren in den Animationen direkt ziehen. Fassung 6: „Gerechnet wird meist in Spaltenform“. Fassung 5: neuer Titel „Punkte und Vektoren“ (vorher „Punkte und Pfeile“), überall „Vektor“ statt „Pfeil“, Zeilen- und Spaltenform statt Ortsvektor, „Vektoren verschieben“ mit Animation, Bild zum Gegenvektor, Parallelogramm zum Selbst-Verschieben, Eingaben als Spaltenvektor bzw. Punkt, „Parallelogramm ergänzen“ mit Skizze. Fassung 4: Punkte werden beim Rechnen wie Vektoren untereinander geschrieben. Fassung 3: Pfeilkette und Parallelogramm als Schritt-Animation, neues Fliesenmuster aus Sechsecken, Übersichtsbild im Wichtigsten. Fassung 2: Jede Folie nennt ihre Angabe selbst. Fassung 1: Orientierungslauf im Park mit den Posten A, B, C und D.',
              'titel': 'Punkte und Vektoren',
              'beschr': 'Orientierungslauf im Park: Punkt und Vektor, Zeilen- und Spaltenform, Vektoren verschieben (Animation), Spitze minus Schaft, '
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

[[→b]] ist die eigene Geschwindigkeit der Fähre, [[→s]] die Geschwindigkeit der Strömung, beide in m/s. In jeder Sekunde kommen beide Verschiebungen zusammen. Hängt man die beiden Vektoren aneinander, erhält man die tatsächliche Geschwindigkeit [[→v]]:

~ [[→v]] = [[→b]] + [[→s]] = [[vek 0; 3]] + [[vek 2; 0]] = [[vek 2; 3]]

Geschwindigkeiten addiert man also wie Vektoren. In diesem Lernpfad rechnest du mit Vektoren: addieren, vervielfachen, subtrahieren, kombinieren und Punkte auf einer Strecke bestimmen.""")

T('Die Parallelogrammregel', """Ein Tanker wird von zwei Schleppbooten aus dem Hafen gezogen. Beide Seile ziehen am Bug P, mit den Kräften [[→F₁]] = [[vek 300; 200]] und [[→F₂]] = [[vek 400; −100]] (in kN). **In welche Richtung zieht die Gesamtkraft den Tanker, und wie groß sind ihre Koordinaten?**

[[Klick]]

[[Bild tanker]]

Beide Kräfte greifen im selben Punkt an, darum zeichnet man beide Vektoren von P aus. Man ergänzt sie zu einem Parallelogramm. Gegenüberliegende Seiten sind derselbe Vektor, also hängt die gestrichelte Kopie von [[→F₂]] genau an der Spitze von [[→F₁]]. Die Gesamtkraft ist darum die Diagonale von P aus:

~ [[→F]] = [[→F₁]] + [[→F₂]] = [[vek 300; 200]] + [[vek 400; −100]] = [[vek 700; 100]]

Der Tanker wird also fast genau nach rechts gezogen, nur leicht nach oben.

> **Parallelogrammregel**
> [[Bild mb-pgregel]]
> Beginnen [[→a]] und [[→b]] im selben Punkt, so ist [[→a]] + [[→b]] die Diagonale des Parallelogramms, die in diesem Punkt beginnt.

Auch bei der Fähre vom Anfang kann man [[→b]] und [[→s]] vom Anleger aus zeichnen. Weil Motor und Strömung dort normal aufeinander stehen, ist das Parallelogramm ein Rechteck.""")

T('Drei Kräfte', """Drei Kräfte greifen im selben Punkt P an. Im Bild ist ein Kästchen 100 N, also [[→F₁]] = [[vek 100; 300]], [[→F₂]] = [[vek 400; 100]] und [[→F₃]] = [[vek 100; −300]] (in N). **Wie bestimmt man die Gesamtkraft zeichnerisch und rechnerisch?**

[[Klick]]

[[Bild kraefte3]]

**Zeichnerisch:** Man hängt alle drei Vektoren aneinander. Die Gesamtkraft führt vom Schaft des ersten zur Spitze des letzten Vektors.

**Rechnerisch:** Man addiert Koordinate für Koordinate:

~ [[→F]] = [[→F₁]] + [[→F₂]] + [[→F₃]]
~ = [[vek 100 + 400 + 100; 300 + 100 − 300]] = [[vek 600; 100]]

Beides passt zusammen: In der Zeichnung führt die Gesamtkraft 6 Kästchen nach rechts und 1 Kästchen nach oben.

> **Mehrere Vektoren addieren**
> [[Bild mb-mehrere]]
> Zeichnerisch: alle Vektoren aneinanderhängen, die Summe führt vom Schaft des ersten zur Spitze des letzten. Rechnerisch: Koordinate für Koordinate addieren.""")

T('Vielfache von Vektoren', """Zurück zur Fähre: Sie kommt in jeder Sekunde um [[→v]] = [[vek 2; 3]] weiter. **Wo ist sie nach 10 Sekunden, vom Anleger aus gesehen?**

[[Klick]]

~ 10 · [[→v]] = [[vek 10 · 2; 10 · 3]] = [[vek 20; 30]]

Die Fähre ist 20 m flussabwärts und 30 m weit über den Fluss gekommen. Der Vektor 10 · [[→v]] zeigt in dieselbe Richtung wie [[→v]], ist aber 10-mal so lang.

> **Vielfaches r · [[→a]]**
> [[Bild mb-vielfach]]
> r · [[→a]] ist immer parallel zu [[→a]] und |r|-mal so lang. Ein negatives r dreht die Richtung um.

| r > 0: gleiche Richtung | r < 0: Gegenrichtung |
| r > 1: länger als [[→a]] | r < −1: länger als [[→a]] |
| r = 1: derselbe Vektor [[→a]] | r = −1: Gegenvektor −[[→a]] |
| 0 < r < 1: kürzer als [[→a]] | −1 < r < 0: kürzer als [[→a]] |

Für r = 0 entsteht der Nullvektor.

[[Animation vielfach]]""")

A('Übung 1: Parallelogrammregel, mehrere Kräfte und Vielfache', ['m4-rp-kraefte', 'm4-rp-vielfach', 'm4-rp-gitter'])

T('Subtrahieren', """Jetzt soll die Fähre genau quer über den Fluss fahren, und zwar mit [[→v]] = [[vek 0; 4]]. Die Strömung [[→s]] = [[vek 2; 0]] bleibt gleich. **Wie muss die Fähre steuern?**

[[Klick]]

[[Bild quer]]

Es muss [[→b]] + [[→s]] = [[→v]] gelten. Also:

~ [[→b]] = [[→v]] − [[→s]] = [[vek 0 − 2; 4 − 0]] = [[vek −2; 4]]

Die Fähre steuert schräg gegen die Strömung: in jeder Sekunde 2 m flussaufwärts und 4 m quer. Die Strömung gleicht das flussaufwärts genau aus.

> **Subtrahieren**
> [[Bild mb-subtrahieren]]
> ~ [[→a]] − [[→b]] = [[→a]] + (−[[→b]])
> Beginnen beide Vektoren im selben Punkt, so führt [[→a]] − [[→b]] von der Spitze von [[→b]] zur Spitze von [[→a]]. Das ist die zweite Diagonale des Parallelogramms.

[[Bild differenz2]]

Links: [[→b]] umdrehen und den Gegenvektor −[[→b]] an die Spitze von [[→a]] hängen. Rechts: Im Parallelogramm ABCD mit [[→a]] = [[→AB]] und [[→b]] = [[→AD]] sind beide Rechnungen Diagonalen.""")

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

A('Übung 2: Subtrahieren, Kombinieren, Parkettmuster', ['m4-rp-zeichnen', 'm4-rp-kombi', 'm4-rp-sechseck', 'm4-rp-parkett'])

T('Der Mittelpunkt einer Strecke', """Zurück zur ersten Fahrt mit [[vek 2; 3]] m/s: Die Fähre startet am Anleger A = (20 | 0) und legt nach 40 Sekunden am anderen Ufer in B = (100 | 120) an (Angaben in m). **Wo ist sie nach der halben Fahrzeit?**

[[Klick]]

Nach der halben Zeit hat sie den halben Weg geschafft: Sie ist im Mittelpunkt M der Strecke AB. Zuerst allgemein. Von A aus geht man den halben Vektor [[→AB]]:

~ M = A + [[1 | 2]] · [[→AB]] = A + [[1 | 2]] · (B − A)
~ = A + [[1 | 2]] · B − [[1 | 2]] · A
~ = [[1 | 2]] · A + [[1 | 2]] · B
~ = [[1 | 2]] · (A + B)

> **Mittelpunktsformel**
> [[Bild mb-mitte]]
> ~ M = A + [[1 | 2]] · [[→AB]] = [[1 | 2]] · (A + B)
> In Worten: Man addiert die beiden Punkte und halbiert. Jede Koordinate von M ist der Mittelwert der Koordinaten von A und B.

Jetzt mit Zahlen, auf beide Arten.

**Variante 1, mit dem halben Vektor:**

~ [[→AB]] = B − A = [[vek 100 − 20; 120 − 0]] = [[vek 80; 120]]
~ M = A + [[1 | 2]] · [[→AB]]
~ = [[vek 20; 0]] + [[vek 40; 60]] = [[vek 60; 60]]

**Variante 2, mit der Mittelpunktsformel:**

~ M = [[1 | 2]] · (A + B) = [[1 | 2]] · [[vek 20 + 100; 0 + 120]]
~ = [[1 | 2]] · [[vek 120; 120]] = [[vek 60; 60]]

Beide Male kommt M = (60 | 60) heraus. Dort ist die Fähre nach 20 Sekunden.""")

T('Teilungspunkte', """Die Fähre fährt in 40 Sekunden vom Anleger A = (20 | 0) nach B = (100 | 120). **Wo ist die Fähre nach 10 Sekunden, also nach einem Viertel der Fahrzeit? Und wo nach einem beliebigen Bruchteil t des Weges?**

[[Klick]]

Nach einem Viertel der Zeit hat die Fähre ein Viertel des Weges geschafft:

~ T = A + 0,25 · [[→AB]] = [[vek 20; 0]] + [[vek 20; 30]] = [[vek 40; 30]]

Der Punkt T teilt die Strecke AB im Verhältnis 1 : 3. Genauso kommt man zu jedem anderen Bruchteil des Weges:

> **Punkte der Strecke AB**
> [[Bild mb-teilung]]
> ~ X = A + t · [[→AB]] mit 0 ≤ t ≤ 1
> t = 0 ergibt A, t = 1 ergibt B, t = 0,5 den Mittelpunkt. Jedes t zwischen 0 und 1 ergibt einen Punkt der Strecke.

[[Animation teilung]]

**Ausblick:** Lässt man für t alle reellen Zahlen zu, also auch negative und größere als 1, entsteht nicht nur die Strecke, sondern die ganze Gerade durch A und B. Das ist die Parameterform einer Geraden.""")

T('Punkt gegeben, Zahl gesucht', """Ein Fahrgast fotografiert die Fähre im Punkt X = (80 | 90), Angaben in m. Die Fähre fährt wieder von A = (20 | 0) nach B = (100 | 120). **Für welche Zahl t gilt X = A + t · [[→AB]]? Und für welche Zahl r gilt X = B + r · [[→AB]]?**

[[Klick]]

Von A aus: Der Vektor [[→AX]] muss ein Vielfaches von [[→AB]] = [[vek 80; 120]] sein.

~ [[→AX]] = X − A = [[vek 80 − 20; 90 − 0]] = [[vek 60; 90]]
~ [[vek 60; 90]] = t · [[vek 80; 120]]

Jede Koordinate ergibt dieselbe Zahl: 60 : 80 = 0,75 und 90 : 120 = 0,75. Also t = 0,75: Die Fähre hat drei Viertel des Weges geschafft, nach 30 Sekunden.

Von B aus muss man gegen die Fahrtrichtung zurückgehen. Darum ist die Zahl negativ:

~ [[→BX]] = X − B = [[vek 80 − 100; 90 − 120]] = [[vek −20; −30]]
~ [[vek −20; −30]] = r · [[vek 80; 120]]

−20 : 80 = −0,25 und −30 : 120 = −0,25, also r = −0,25. X liegt ein Viertel von [[→AB]] vor B.

> **Zahl zu einem gegebenen Punkt**
> ~ X = A + t · [[→AB]] heißt [[→AX]] = t · [[→AB]]
> Man dividiert jede Koordinate von [[→AX]] durch die passende Koordinate von [[→AB]]. Kommt beide Male dieselbe Zahl heraus, ist das t. Ein negatives t heißt: in die Gegenrichtung von [[→AB]].

Kommen zwei verschiedene Zahlen heraus, liegt der Punkt nicht auf der Geraden durch A und B.""")

A('Übung 3: Mittelpunkt, Teilungspunkte, Zahl gesucht', ['m4-rp-mitte', 'm4-rp-teilung', 'm4-rp-umkehr'])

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
| Zahl gesucht | [[→AX]] = t · [[→AB]]: Koordinaten dividieren, beide Male dieselbe Zahl |
| im Kontext | Geschwindig­keiten und Kräfte addiert man wie Vektoren |

**Typische Fehler:** [[→a]] − [[→b]] in die falsche Richtung zeichnen; bei −2 · [[→b]] nur einmal −[[→b]] anhängen; beim Mittelpunkt nur die Hälfte von [[→AB]] angeben und A vergessen; den Teilungspunkt von B statt von A aus berechnen; bei negativem t die Richtung nicht umdrehen.""")

A('Selbsttest', ['m4-rp-st-2aus5', 'm4-rp-st-luecke', 'm4-rp-st-faehre'])

PFADE.append({'id': 'v-m4-rechnen', 'm': 4, 'v': 7, 'neu': 'Fassung 7: Merkboxen mit allgemeiner Skizze. Fassung 6: neuer Titel „Rechnen mit Vektoren“ (vorher „Rechnen mit Pfeilen“), überall „Vektor“ statt „Pfeil“, drei Kräfte zeichnerisch und rechnerisch, neuer Schritt „Mehrere Rechenarten kombinieren“ mit Animation a − 2b + c, neues Parkettmuster, Mittelpunktsformel zuerst allgemein und dann auf zwei Arten, neuer Schritt „Punkt gegeben, Zahl gesucht“ (auch negativ), neue Aufgaben dazu, Eingaben als Spaltenvektor bzw. Punkt. Fassung 5: neue Aufgaben „Kräfte aus dem Gitter“ und „Diagonalen im Sechseck“. Fassung 4: Punkte in Rechnungen als Spaltenvektor, neue Zeichenaufgabe „Summe und Differenz zeichnen“. Fassung 3: Übersichtsbild im Wichtigsten. Fassung 2: Parallelogrammregel mit einem Tanker und zwei Schleppbooten, Vielfache mit Tabelle aller Fälle, Subtrahieren mit Gegenvektor und zweiter Diagonale.',
              'titel': 'Rechnen mit Vektoren',
              'beschr': 'Fähre auf dem Fluss: Geschwindigkeiten addieren, Parallelogrammregel am Tanker, drei Kräfte zeichnerisch und rechnerisch, Vielfache mit Animation, Subtrahieren als zweite Diagonale, '
                        'a − 2b + c zeichnerisch und rechnerisch (Animation), Parkettmuster, Mittelpunktsformel, Teilungspunkte X = A + t · AB mit Animation, Zahl t zu einem Punkt (AG 3.3). Etwa 55 Minuten.',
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

Beide Koordinaten haben denselben Faktor 3, denn 12 : 4 = 3 und 9 : 3 = 3. Die Seite AB ist parallel zum Weg.

> **Parallelitätskriterium**
> [[Bild mb-parallel]]
> Zwei Vektoren [[→a]] und [[→b]], die nicht der Nullvektor sind, sind parallel, wenn es eine Zahl r gibt mit
> ~ [[→b]] = r · [[→a]]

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
| Richtung kürzen | [[→AB]] = [[vek 12; 9]] = 3 · [[vek 4; 3]] |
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
| parallel | [[→b]] = r · [[→a]], z. B. [[vek 12; 9]] = 3 · [[vek 4; 3]] |
| normal (orthogonal) | [[→a]] · [[→b]] = 0, z. B. [[vek 12; 9]] · [[vek −6; 8]] = 0 |
| Kippregel | Koordinaten tauschen, bei einer das Vorzeichen ändern, z. B. [[vek 4; 3]] ⊥ [[vek −3; 4]] und [[vek 4; 3]] ⊥ [[vek 3; −4]] |
| Normalvektor | ein Vektor, der normal auf [[→a]] steht |

**Typische Fehler:** bei der Länge die Koordinaten addieren (12 + 9 statt √(12² + 9²)); (−8)² = −64 rechnen; beim Kippen nur das Vorzeichen ändern, ohne die Koordinaten zu vertauschen; parallel und normal verwechseln: Ein Vielfaches ist parallel, ein Skalarprodukt 0 bedeutet normal.""")

A('Selbsttest', ['m4-ln-st-zuord', 'm4-ln-st-luecke', 'm4-ln-st-robot'])

PFADE.append({'id': 'v-m4-normal', 'm': 4, 'v': 9, 'neu': 'Fassung 9: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 8: Merkboxen mit allgemeiner Skizze. Fassung 7: Verweis auf den umbenannten Lernpfad „Rechnen mit Vektoren“, „Vektoren“ statt „Pfeile“. Fassung 6: Die Kipprichtung bleibt offen: Beim Kippen zählen beide Richtungen, im Wichtigsten stehen beide Normalvektoren. Fassung 5: Punkte in Rechnungen als Spaltenvektor. Fassung 4: Übersichtsbild im Wichtigsten (Länge, parallel, normal). Fassung 3: Die Begründung des Skalarprodukts ist als „Für Interessierte“ gekennzeichnet, die Merkbox zur Kippregel sagt die Regel auch in Worten, die Länge wird nur als Endergebnis abgefragt. Fassung 2: Jede Folie nennt ihre Angabe selbst (Punkte, Gleichungen), damit man sie gut präsentieren kann. Fassung 1: Spielfeld auf der Wiese abstecken mit Länge, Parallelität, rechtem Winkel und Kippregel.',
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

T('Die Parameterdarstellung', """Statt 2 oder −1 kann man jede Zahl t einsetzen: t Stunden nach 10 Uhr ist das Boot im Punkt

~ X = P + t · [[→r]]

**Welche Punkte erhält man, wenn t alle reellen Zahlen durchläuft?**

[[Klick]]

| t | [[+]] Uhrzeit | [[++]] Punkt X |
| −1 | 9 Uhr | (−1 | −3) |
| 0 | 10 Uhr | (2 | 1) = P |
| 1,5 | 11:30 Uhr | (6,5 | 7) |
| 2 | 12 Uhr | (8 | 9) |

[[Klick]]

Zu jedem t gehört genau ein Punkt X. Durchläuft t alle reellen Zahlen, auch negative Zahlen und Kommazahlen, so erhält man alle Punkte der Geraden g durch P in Richtung [[→r]].

> **Parameterdarstellung einer Geraden**
> [[Bild mb-param]]
> ~ g: X = P + t · [[→r]] mit t ∈ ℝ
> P ist ein Punkt der Geraden, [[→r]] ein Richtungsvektor, t heißt Parameter. ℝ steht für die reellen Zahlen.

[[Animation gerade]]""")

T('Viele Darstellungen derselben Geraden', """Das Segelboot fährt auf g: X = [[vek 2; 1]] + t · [[vek 3; 4]]. **Kann man den Kurs des Bootes auch anders beschreiben?**

[[Klick]]

Ja. Als Punkt eignet sich jeder Punkt der Geraden, zum Beispiel Q = (8 | 9). Als Richtungsvektor eignet sich jedes Vielfache von [[→r]] außer dem Nullvektor, zum Beispiel [[vek −3; −4]].

| Parameterdarstellung | [[+]] verwendet |
| X = [[vek 2; 1]] + t · [[vek 3; 4]] | P und [[→r]] |
| X = [[vek 8; 9]] + t · [[vek 3; 4]] | Q und [[→r]] |
| X = [[vek 2; 1]] + t · [[vek −3; −4]] | P und −[[→r]] |

[[Klick]]

Alle drei beschreiben dieselbe Gerade. Nur gehören dann zu den Punkten andere Werte von t, t passt also nicht mehr zur Uhrzeit.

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

In jeder Stunde legt das Boot den Vektor [[→r]] zurück. Seine Geschwindigkeit ist die Länge dieses Vektors:

~ |[[→r]]| = √(3² + 4²) = √25 = 5

Das Boot fährt 5 km/h.

> **Richtungsvektor = Geschwindigkeitsvektor [[→v]]**
> Wird t in Zeiteinheiten gemessen (Sekunden, Minuten, Stunden), dann gibt der Richtungsvektor an, wie weit sich das Objekt in einer Zeiteinheit bewegt. Er heißt dann **Geschwindigkeitsvektor** [[→v]], seine Länge ist die Geschwindigkeit:
> ~ X = P + t · [[→v]]
> ~ Geschwindigkeit = |[[→v]]|

| Frage | Rechnung |
| Wo ist das Objekt nach t Stunden? | t in X = P + t · [[→r]] einsetzen |
| Wann ist es im Punkt Q? | Q für X einsetzen, t berechnen |
| Kommt es durch den Punkt R? | R einsetzen: dasselbe t aus beiden Koordinaten? |
| Wie schnell ist es? | Länge des Richtungsvektors |

**Achtung:** Bei Bewegungsaufgaben darf man den Richtungsvektor nicht kürzen oder vervielfachen. Mit [[vek 6; 8]] statt [[vek 3; 4]] wäre das Boot doppelt so schnell, und t würde nicht mehr zur Uhrzeit passen.""")

A('Übung 2: Punkte und Bewegungen', ['m4-gp-liegt', 'm4-gp-fehlt', 'm4-gp-tempo'])

T('Das Wichtigste auf einen Blick', """| Begriff | Bedeutung und Beispiel |
| Parameter­darstellung | g: X = P + t · [[→r]] mit t ∈ ℝ, P Punkt, [[→r]] Richtungs­vektor [[Skizze wk-param]] |
| Gerade durch A und B | X = A + t · [[→AB]], für 0 ≤ t ≤ 1 nur die Strecke AB [[Skizze wk-strecke]] |
| nicht eindeutig | jeder Punkt von g und jedes Vielfache von [[→r]] außer dem Nullvektor passen [[Skizze wk-eindeutig]] |
| Punkt auf g? | einsetzen: beide Koordinaten ergeben dasselbe t, dann Q ∈ g; verschiedene t, dann R ∉ g [[Skizze wk-punkt]] |
| Bewegung | t in Zeiteinheiten: Richtungs­vektor = Geschwindigkeits­vektor [[→v]], Geschwindigkeit |[[→v]]| [[Skizze wk-bewegung]] |

**Typische Fehler:** Punkt und Richtungsvektor verwechseln; beim Prüfen nur aus einer Koordinate t ausrechnen; bei Bewegungsaufgaben den Richtungsvektor kürzen; vergessen, dass negative t Zeiten vor dem Start bedeuten.""")

A('Selbsttest', ['m4-gp-st-2aus5', 'm4-gp-st-luecke', 'm4-gp-st-drohne'])

PFADE.append({'id': 'v-m4-param', 'm': 4, 'v': 7, 'neu': 'Fassung 7: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 6: Parameterwerte t in der Skizze, Insel und Boje getrennt gerechnet (I ∉ g, B ∈ g), Geschwindigkeit in eigener Zeile, kleine Skizzen im „Wichtigsten“, Aufgabe „Liegt der Punkt auf g?“ mit Antwortsatz. Fassung 5: Merkboxen mit allgemeiner Skizze. Fassung 4: Verweis auf den umbenannten Lernpfad „Rechnen mit Vektoren“. Fassung 3: Punkte in Rechnungen als Spaltenvektor, Merkbox „Richtungsvektor = Geschwindigkeitsvektor“, neue Aufgabe „Parameterwerte finden“. Fassung 2: Jede Folie nennt ihre Angabe selbst (Punkte, Gleichungen), damit man sie gut präsentieren kann. Fassung 1: Segelboot auf dem See mit Parameterdarstellung, Punkt auf der Geraden und Bewegungsaufgaben.',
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

| Lage | So erkennt man sie |
| schneidend: genau ein gemeinsamer Punkt | Richtungsvektoren nicht parallel |
| parallel, nicht ident: kein gemeinsamer Punkt | Richtungsvektoren parallel, Q liegt nicht auf g |
| ident: unendlich viele gemeinsame Punkte | Richtungsvektoren parallel, Q liegt auf g |

> **Lage zweier Geraden**
> Sind die Richtungsvektoren nicht parallel, so schneiden die Geraden einander in genau einem Punkt. Sind sie parallel, so sind die Geraden ident, wenn ein Punkt von h auf g liegt, sonst sind sie parallel und haben keinen gemeinsamen Punkt. Identische Geraden haben unendlich viele gemeinsame Punkte.

Ob die Richtungsvektoren parallel sind, prüft man mit dem **Parallelitätskriterium**: Gibt es eine Zahl r mit [[→b]] = r · [[→a]]? Du kennst es aus dem [[Lernpfad: Länge, Parallelität und Orthogonalität]]

Beim Segelboot und beim Motorboot müsste [[vek 2; −4]] = r · [[vek 3; 4]] gelten. Aus der 1. Koordinate folgt r = [[2 | 3]], aus der 2. Koordinate r = −1. Es gibt kein solches r, die Richtungsvektoren sind nicht parallel. Die Kurse schneiden einander.""")

T('Parallel oder ident?', """Ein Kajak fährt auf k: X = [[vek 2; 5]] + u · [[vek 6; 8]], ein Ruderboot auf m: X = [[vek 5; 5]] + u · [[vek −3; −4]]. Die Startpunkte sind K = (2 | 5) und R = (5 | 5). **Wie liegen diese Kurse zum Kurs des Segelboots, g: X = [[vek 2; 1]] + t · [[vek 3; 4]]?**

[[Klick]]

Nach dem Parallelitätskriterium sind beide Richtungsvektoren Vielfache von [[vek 3; 4]], denn [[vek 6; 8]] = 2 · [[vek 3; 4]] und [[vek −3; −4]] = −1 · [[vek 3; 4]]. Die Kurse sind also parallel oder sogar ident. Liegt der bekannte Punkt der anderen Geraden auch auf g?

[[Bild lage-pi]]

**Kajak:** K = (2 | 5) in g einsetzen.

~ [[vek 2; 5]] = [[vek 2; 1]] + t · [[vek 3; 4]]
~ 2 = 2 + 3t, also t = 0
~ 5 = 1 + 4t, also t = 1

Verschiedene t: K ∉ g. Die Kurse k und g sind parallel, aber nicht ident. Das Kajak kreuzt den Kurs des Segelboots nie.

[[Klick]]

**Ruderboot:** R = (5 | 5) in g einsetzen.

~ [[vek 5; 5]] = [[vek 2; 1]] + t · [[vek 3; 4]]
~ 5 = 2 + 3t, also t = 1
~ 5 = 1 + 4t, also t = 1

Gleiches t: R ∈ g. Die Kurse m und g sind ident, sie haben unendlich viele gemeinsame Punkte. Das Ruderboot fährt auf demselben Kurs wie das Segelboot, nur in die Gegenrichtung.""")

A('Übung 1: Lage erkennen', ['m4-lg-pruef', 'm4-lg-parallel', 'm4-lg-2aus5'])

T('Den Schnittpunkt berechnen', """Das Segelboot fährt auf g: X = [[vek 2; 1]] + t · [[vek 3; 4]], das Motorboot auf h: X = [[vek 6; 13]] + s · [[vek 2; −4]]. **Wo kreuzen sich die Kurse von Segelboot und Motorboot?**

[[Klick]]

Im Schnittpunkt gelten beide Gleichungen. Man setzt sie gleich:

~ [[vek 2; 1]] + t · [[vek 3; 4]] = [[vek 6; 13]] + s · [[vek 2; −4]]

Jede Koordinate liefert eine Gleichung. Man schreibt beide so untereinander, wie sie dastehen:

~ I: 2 + 3t = 6 + 2s | · 2
~ II: 1 + 4t = 13 − 4s

Nach · 2 steht in I +4s und in II −4s. Addiert man die beiden Gleichungen, fällt s weg:

~ I: 4 + 6t = 12 + 4s
~ II: 1 + 4t = 13 − 4s
~ I + II: 5 + 10t = 25 | − 5
~ 10t = 20 | : 10
~ t = 2

t = 2 in g einsetzen:

~ S = [[vek 2; 1]] + 2 · [[vek 3; 4]] = [[vek 8; 9]]

Probe: s aus I berechnen. 2 + 3 · 2 = 6 + 2s ergibt 8 = 6 + 2s, also s = 1. Eingesetzt in h: [[vek 6; 13]] + 1 · [[vek 2; −4]] = [[vek 8; 9]] ✓

> **Schnittpunkt zweier Geraden**
> Man setzt die Parameterdarstellungen gleich. Jede Koordinate liefert eine Gleichung, I und II. Man multipliziert so, dass beim Addieren ein Parameter wegfällt, und berechnet den anderen. Diesen setzt man in seine Gerade ein: t in g, s in h.""")

T('Kreuzen oder zusammenstoßen?', """Die Kurse kreuzen sich in S = (8 | 9). **Stoßen die Boote dort zusammen?**

[[Klick]]

t und s geben hier beide die Zeit nach 10 Uhr an. Das Segelboot ist für t = 2 in S, also um 12 Uhr. Das Motorboot ist für s = 1 in S, also schon um 11 Uhr. Die Boote sind zu verschiedenen Zeiten in S und stoßen nicht zusammen.

> **Treffen sich zwei bewegte Objekte?**
> Messen t und s dieselbe Zeit, so treffen sich die Objekte nur, wenn sie zur selben Zeit im Schnittpunkt sind, also wenn t = s ist.

[[Animation zweiboote]]""")

T('Schneiden im rechten Winkel', """Ein Rettungsboot fährt vom Kreuzungspunkt S = (8 | 9) aus auf n: X = [[vek 8; 9]] + u · [[vek 4; −3]]. **Kreuzt es den Kurs des Segelboots, g: X = [[vek 2; 1]] + t · [[vek 3; 4]], im rechten Winkel?**

[[Klick]]

Man prüft mit dem **Orthogonalitätskriterium**: Zwei Vektoren stehen normal aufeinander, wenn ihr Skalarprodukt 0 ist. Hier sind es die Richtungsvektoren:

~ [[vek 3; 4]] · [[vek 4; −3]] = 3 · 4 + 4 · (−3)
~ = 12 − 12 = 0

Die Geraden g und n stehen normal aufeinander. Beim Motorboot ist

~ [[vek 3; 4]] · [[vek 2; −4]] = 3 · 2 + 4 · (−4)
~ = 6 − 16 = −10

Das Skalarprodukt ist nicht 0. Der Kurs des Motorboots kreuzt g also nicht im rechten Winkel.

Das Orthogonalitätskriterium kennst du aus dem [[Lernpfad: Länge, Parallelität und Orthogonalität]]""")

A('Übung 2: Schnittpunkt und Bewegungen', ['m4-lg-schnitt', 'm4-lg-treffen', 'm4-lg-normal'])

T('Das Wichtigste auf einen Blick', """| Frage | Vorgehen |
| Wie liegen g und h? | Richtungsvektoren parallel (Parallelitäts­kriterium)? Wenn ja: Liegt ein Punkt von h auf g? |
| schneidend | Richtungsvektoren nicht parallel, genau ein Schnittpunkt [[Skizze wk-schneidend]] |
| parallel | Richtungsvektoren parallel, kein gemeinsamer Punkt [[Skizze wk-parallel]] |
| ident | Richtungsvektoren parallel, ein Punkt von h und damit jeder liegt auf g [[Skizze wk-ident]] |
| Schnittpunkt | gleichsetzen, I und II addieren, sodass ein Parameter wegfällt, t in g einsetzen |
| rechter Winkel | Orthogonalitäts­kriterium: Skalar­produkt der Richtungsvektoren ist 0 [[Skizze wk-normal]] |
| Treffen bei Bewegungen | zur selben Zeit im Schnittpunkt [[Skizze wk-treffen]] |

**Typische Fehler:** für beide Geraden denselben Parameter verwenden; aus parallelen Richtungsvektoren sofort auf ident schließen; beim Schnittpunkt t in h statt in g einsetzen; Kreuzen der Bahnen mit Zusammenstoßen verwechseln.""")

A('Selbsttest', ['m4-lg-st-zuord', 'm4-lg-st-luecke', 'm4-lg-st-schiffe'])

PFADE.append({'id': 'v-m4-lage', 'm': 4, 'v': 5, 'neu': 'Fassung 5: Parallelitäts- und Orthogonalitätskriterium beim Namen genannt, Kajak und Ruderboot getrennt gerechnet, Skalarprodukt ausgeschrieben, kleine Skizzen im „Wichtigsten“. Fassung 4: Tabelle „Drei mögliche Lagen“ am Handy schmäler (zwei Spalten).',
              'titel': 'Lage zweier Geraden',
              'beschr': 'Segelboot und Motorboot auf dem See: schneidend, parallel oder ident, Schnittpunkt durch Gleichsetzen und Additionsverfahren, '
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

Bisher hast du Geraden mit einem Punkt und einem Richtungsvektor beschrieben. In diesem Lernpfad beschreibst du sie mit einem Punkt und einem Normalvektor, zuerst ganz allgemein und ohne Badesee.""")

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

T('Die Geradengleichung', """Die Normalvektorform [[→n]] · X = [[→n]] · P lautet mit [[→n]] = [[vek a; b]], P = (p₁ | p₂) und X = (x | y) ausgeschrieben [[vek a; b]] · [[vek x; y]] = [[vek a; b]] · [[vek p₁; p₂]]. **Was ergibt sich, wenn man die Skalarprodukte ausrechnet?**

[[Klick]]

~ a · x + b · y = a · p₁ + b · p₂

Rechts steht eine Zahl. Man nennt sie c:

> **Geradengleichung** einer Geraden in der Ebene
> ~ a · x + b · y = c
> Die Zahlen vor x und y bilden einen Normalvektor [[→n]] = [[vek a; b]].

Umgekehrt verrät jede Geradengleichung einen Normalvektor: 3x − 4y = 7 hat den Normalvektor [[vek 3; −4]].""")

T('Ein Beispiel', """**Wie lautet eine Gleichung der Geraden g durch P = (4 | 3) mit dem Normalvektor [[→n]] = [[vek 1; 2]]?**

[[Klick]]

~ [[vek 1; 2]] · [[vek x; y]] = [[vek 1; 2]] · [[vek 4; 3]]
~ 1 · x + 2 · y = 1 · 4 + 2 · 3
~ x + 2y = 10

Ein Punkt liegt genau dann auf g, wenn seine Koordinaten die Gleichung erfüllen:

| Punkt | [[+]] einsetzen | [[++]] auf g? |
| (8 | 1) | 8 + 2 · 1 = 10 | ja |
| (6 | 4) | 6 + 2 · 4 = 14 | nein |

[[Klick]]

Löst man die Gleichung nach y auf, erhält man die Form y = k · x + d, die du von den linearen Funktionen kennst:

~ x + 2y = 10 | − x
~ 2y = 10 − x | : 2
~ y = 5 − 0,5 · x
~ y = −0,5 · x + 5

Also ist k = −0,5 und d = 5: Die Gerade fällt um 0,5, wenn x um 1 zunimmt, und schneidet die y-Achse bei 5. Als Funktion geschrieben: g(x) = −0,5 · x + 5.

Zurück zum Badesee: Kiosk und Stegrichtung waren genau P = (4 | 3) und [[→n]] = [[vek 1; 2]]. Das Ufer hat also die Gleichung x + 2y = 10.""")

A('Übung 1: Normalvektorform und Gleichung', ['m4-nv-aufstellen', 'm4-nv-ablesen', 'm4-nv-fehlt'])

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
| s | [[vek 2; −1]] · [[vek 1; 2]] = 0 | normal |

[[Klick]]

Das Skalarprodukt bei s: 2 · 1 + (−1) · 2 = 2 − 2 = 0.

h ist nicht ident mit g: Dividiert man die Gleichung von h durch 2, erhält man x + 2y = 6 und nicht x + 2y = 10. Am Badesee könnte h ein Radweg parallel zum Ufer sein und s ein Steg durch den Kiosk.

> **Zwei Geraden in Gleichungsform**
> [[Bild mb-zweigl]]
> Parallele Normalvektoren: Die Geraden sind parallel. Sie sind ident, wenn eine Gleichung ein Vielfaches der anderen ist.
> Skalarprodukt der Normalvektoren gleich 0: Die Geraden stehen normal aufeinander.""")

A('Übung 2: Zeichnen und vergleichen', ['m4-nv-achsen', 'm4-nv-lage', 'm4-nv-param'])

T('Das Wichtigste auf einen Blick', """[[Bild nv-herleitung]]

| Frage | Vorgehen |
| Normal­vektorform | [[→n]] · X = [[→n]] · P |
| Geraden­gleichung | a · x + b · y = c mit [[→n]] = [[vek a; b]] |
| y = k · x + d | Geradengleichung nach y auflösen |
| Punkt auf g? | einsetzen, die Gleichung muss stimmen |
| Gerade zeichnen | Achsen­schnittpunkte: y = 0 bzw. x = 0 |
| parallel | Normalvektoren parallel |
| ident | Gleichungen sind Vielfache |
| normal | Skalarprodukt der Normalvektoren 0 |

**Typische Fehler:** die Koordinaten des Punktes statt des Normalvektors vor x und y schreiben; einen Richtungsvektor mit einem Normalvektor verwechseln; aus parallelen Normalvektoren sofort auf ident schließen.""")

A('Selbsttest', ['m4-nv-st-zuord', 'm4-nv-st-luecke', 'm4-nv-st-strasse'])

PFADE.append({'id': 'v-m4-nvform', 'm': 4, 'v': 7, 'neu': 'Fassung 7: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 6: Merkboxen mit allgemeiner Skizze. Fassung 5: Tabelle „Parallel oder normal?“ am Handy schmäler, Vergleich als Rechnung mit beiden Normalvektoren.',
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
T('Worum geht es?', """Eine Seilbahn führt von der Talstation T zur Bergstation B. Drei Unterlagen beschreiben das Seil g auf drei verschiedene Arten:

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

In diesem Lernpfad wechselst du zwischen den drei Darstellungen. Dabei hilft eine kleine Skizze: eine Gerade, ein bekannter Punkt, ein Richtungsvektor und ein Normalvektor. Dann sieht man sofort, wann man kippen muss.

[[Bild gerade-skizze]]""")

T('Von der Parameterform zur Gleichung', """Die Technik gibt das Seil als X = [[vek 0; 6]] + t · [[vek 4; 3]] an. **Wie kommt man zur Gleichung im Plan?**

[[Klick]]

Für die Gleichung braucht man einen Normalvektor. Die Skizze zeigt: Er steht normal auf den Richtungsvektor. Man erhält ihn also, indem man den Richtungsvektor kippt (Koordinaten vertauschen, bei einer das Vorzeichen ändern), wie im [[Lernpfad: Länge, Parallelität und Orthogonalität]]:

[[Bild df-p2g]]

~ [[vek 4; 3]] gekippt: [[→n]] = [[vek 3; −4]]

Dann setzt man den Punkt T = (0 | 6) in die Normalvektorform ein, wie im [[Lernpfad: Normalvektorform und Geradengleichung]]:

~ [[vek 3; −4]] · [[vek x; y]] = [[vek 3; −4]] · [[vek 0; 6]]
~ 3x − 4y = −24

In welche Richtung man kippt, ist egal: Mit [[vek −3; 4]] erhält man −3x + 4y = 24. Das ist dieselbe Gleichung, nur mit −1 multipliziert.

> **Von der Parameterform zur Gleichung:** den Richtungsvektor kippen, das ergibt einen Normalvektor [[→n]]. Dann ausrechnen:
> ~ [[→n]] · X = [[→n]] · P""")

T('Von der Gleichung zu y = k · x + d', """**Wie steil ist das Seil? Forme die Gleichung 3x − 4y = −24 nach y um.**

[[Klick]]

~ 3x − 4y = −24 | − 3x
~ −4y = −3x − 24 | : (−4)
~ y = 0,75x + 6

Die Steigung ist k = 0,75: Pro 100 m waagrecht steigt das Seil um 75 m, also um 75 %. Bei x = 0 ist y = d = 6: Die Talstation liegt auf 600 m Seehöhe.

[[Bild seilsteigung]]

> **Von der Gleichung zu y = k · x + d:** nach y umformen. k ist die Steigung, d gibt den Punkt (0 | d) auf der y-Achse an.

Fehlt y in der Gleichung, zum Beispiel x = 5, ist die Gerade parallel zur y-Achse. Sie ist kein Graph einer Funktion und hat keine Darstellung y = k · x + d.""")

A('Übung 1: Gleichung aufstellen und umformen', ['m4-df-pgl', 'm4-df-kd', 'm4-df-zuord'])

T('Von y = k · x + d zum Richtungsvektor', """Im Prospekt steht nur y = 0,75x + 6. **Welcher Richtungsvektor passt zu dieser Steigung?**

[[Klick]]

Geht man 1 nach rechts, steigt die Gerade um k = 0,75. Also ist [[vek 1; 0,75]] ein Richtungsvektor, mit 4 multipliziert [[vek 4; 3]].

[[Bild kd-richtung]]

Bei x = 0 ist y = 6, also liegt (0 | 6) auf der Geraden:

~ X = [[vek 0; 6]] + t · [[vek 1; 0,75]]

Kippt man [[vek 1; 0,75]], erhält man den Normalvektor [[vek 0,75; −1]], mit 4 multipliziert [[vek 3; −4]] wie im Plan.

> **Aus y = k · x + d abgelesen**
> [[Bild mb-kd]]
> | Punkt | Richtungs­vektor | Normal­vektor |
> | (0 | d) | [[vek 1; k]] | [[vek k; −1]] |

[[Animation seilkd]]""")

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

Parallele Geraden haben denselben Richtungsvektor, denselben Normalvektor und dieselbe Steigung. Nur der Punkt ändert sich:

| Darstellung | Seil g | [[+]] Material­seilbahn m |
| Parameter­form | [[vek 0; 6]] + t · [[vek 4; 3]] | [[vek 2; 7]] + t · [[vek 4; 3]] |
| Gleichung | 3x − 4y = −24 | 3x − 4y = −22 |
| k und d | y = 0,75x + 6 | y = 0,75x + 5,5 |

[[Klick]]

Für m: 3 · 2 − 4 · 7 = −22 und 7 = 0,75 · 2 + d, also d = 5,5.

Bei einer Geraden h, die normal auf g steht, tauschen Richtungs- und Normalvektor die Rollen: Der Richtungsvektor [[vek 4; 3]] von g ist ein Normalvektor von h. Durch T = (0 | 6) ergibt das h: 4x + 3y = 18.

[[Bild df-parnorm]]

> **Parallel zu g:** derselbe Richtungsvektor, derselbe Normalvektor, dieselbe Steigung.
> **Normal auf g:** Der Richtungsvektor von g ist ein Normalvektor von h.
> [[Bild mb-parnormal]]""")

A('Übung 2: Parameterform finden, parallel und normal', ['m4-df-kdparam', 'm4-df-glparam', 'm4-df-normale'])

T('Das Wichtigste auf einen Blick', """[[Bild gerade-skizze]]

| von … zu … | so geht es |
| Parameter­form → Gleichung | [[→r]] kippen ergibt [[→n]], dann [[→n]] · X = [[→n]] · P |
| Gleichung → y = k · x + d | nach y umformen |
| y = k · x + d → Vektoren | (0 | d), [[vek 1; k]], [[vek k; −1]] |
| Gleichung → Parameter­form | [[→n]] kippen ergibt [[→r]], Punkt mit x = 0 |
| parallel | gleiche Vektoren und Steigung |
| normal | [[→r]] von g ist [[→n]] von h |

**Typische Fehler:** beim Kippen kein Vorzeichen ändern; beim Dividieren durch eine negative Zahl ein Vorzeichen vergessen; den Normalvektor als Richtungsvektor in die Parameterform schreiben; für x = 5 eine Darstellung y = k · x + d suchen.""")

A('Selbsttest', ['m4-df-st-zuord', 'm4-df-st-luecke', 'm4-df-st-lift'])

PFADE.append({'id': 'v-m4-formen', 'm': 4, 'v': 5, 'neu': 'Fassung 5: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 4: Merkboxen mit allgemeiner Skizze. Fassung 3: Skizzen mit Gerade, Punkt, Richtungs- und Normalvektor bei jeder Umwandlung, Steigungsdreieck zum Richtungsvektor, die Kipprichtung bleibt offen (jedes Vielfache zählt). Fassung 2: Punkte in Rechnungen als Spaltenvektor. Fassung 1: Seilbahn mit Parameterform, Gleichung und y = k · x + d, Umwandlungen in alle Richtungen, Parallele und Normale.',
              'titel': 'Darstellungsformen von Geraden',
              'beschr': 'Seilbahn in der Seitenansicht: Parameterform, Gleichung a · x + b · y = c und y = k · x + d ineinander umwandeln, '
                        'Steigung und Richtungsvektor, Parallele und Normale durch einen Punkt (AG 3.4, AG 3.5). Etwa 45 Minuten.',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 9  Lagebeziehungen und Gleichungssysteme (AG 2.5, AG 3.4): Schnittpunkt zweier Geraden in Gleichungsform, die drei
#    Lösungsfälle geometrisch, Lösungsfälle mit Parameter, Gerade in Parameterform mit Gerade als Gleichung schneiden.
#    Roter Faden: Stadtplan (1 Kästchen = 100 m), Bahnlinie b: x − y = 1, Radweg r: 2x + y = 11, Bahnübergang S = (4 | 3),
#    Radweg q: 2x + y = 5 (parallel), alter Plan 4x + 2y = 22 (ident), Radweg p: a · x + 3y = c (a = 6, c = 33 ident),
#    Radfahrerin X = (1 | 9) + t · (1; −2), t in Minuten, erreicht S nach 3 Minuten.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Auf dem Stadtplan (1 Kästchen = 100 m) verläuft die Bahnlinie b: x − y = 1. Ein neuer Radweg r: 2x + y = 11 soll sie überqueren. **Wo muss der Bahnübergang gebaut werden?**

[[Klick]]

[[Bild stadtplan]]

Der Bahnübergang S liegt auf beiden Geraden. Seine Koordinaten erfüllen also beide Gleichungen zugleich. Zusammen bilden die beiden Gleichungen ein **lineares Gleichungssystem** mit den Variablen x und y:

~ I: x − y = 1
~ II: 2x + y = 11

Aus dem Plan liest man S = (4 | 3) ab. Probe: 4 − 3 = 1 und 2 · 4 + 3 = 11.

In diesem Lernpfad berechnest du Schnittpunkte mit Gleichungssystemen, erkennst die drei Lösungsfälle und deutest sie geometrisch.""")

T('Das Gleichungssystem lösen', """Die Bahnlinie b: x − y = 1 und der Radweg r: 2x + y = 11 kreuzen sich im Punkt S. Ablesen ist oft ungenau. **Wie berechnet man S?**

[[Klick]]

Addiert man die beiden Gleichungen, fällt y weg:

~ I + II: 3x = 12 | : 3
~ x = 4

Dann setzt man x = 4 in I ein:

~ 4 − y = 1 | − 4
~ −y = −3 | · (−1)
~ y = 3

Die Lösung x = 4, y = 3 ergibt den Bahnübergang S = (4 | 3).

Man kann auch einsetzen: Aus I folgt y = x − 1. In II eingesetzt ergibt das 2x + x − 1 = 11, also 3x = 12 und wieder x = 4.

> **Schnittpunkt zweier Geraden in Gleichungsform:** das lineare Gleichungssystem lösen, zum Beispiel durch Addieren oder Einsetzen. Die Lösung x, y ergibt den Schnittpunkt (x | y).""")

A('Übung 1: Schnittpunkte berechnen', ['m4-lb-schnitt', 'm4-lb-pruef', 'm4-lb-einsetzen'])

T('Keine oder unendlich viele Lösungen', """Neben dem Radweg r: 2x + y = 11 verläuft ein zweiter Radweg q: 2x + y = 5. **Wie viele gemeinsame Punkte haben r und q?**

[[Klick]]

[[Bild radwege]]

Subtrahiert man die Gleichungen, fallen x und y gleichzeitig weg:

~ I: 2x + y = 11
~ II: 2x + y = 5
~ I − II: 0 = 6

0 = 6 ist eine falsche Aussage: Das System hat **keine Lösung**. Die Radwege sind parallel und haben keinen gemeinsamen Punkt.

In einem alten Plan steht r als 4x + 2y = 22, das Doppelte von 2x + y = 11. Nimmt man 2x + y = 11 als I und 4x + 2y = 22 als II, ergibt 2 · I − II die Gleichung 0 = 0. Das ist eine wahre Aussage: **unendlich viele Lösungen**. Beide Gleichungen beschreiben dieselbe Gerade.

> **Lösungsfälle**
> | Lage | Lösungen beim Rechnen |
> | schneidend | genau eine: x = …, y = … |
> | parallel | keine: falsche Aussage wie 0 = 6 |
> | ident | unendlich viele: wahre Aussage 0 = 0 |""")

T('Lösungsfälle mit Parameter', """Für einen weiteren Radweg p: a · x + 3y = c sind die Zahlen a und c noch offen. **Für welche Werte ist p parallel zum Radweg r: 2x + y = 11 oder sogar ident mit r?**

[[Klick]]

Man vergleicht die Normalvektoren wie im [[Lernpfad: Normalvektorform und Geradengleichung]]: [[vek a; 3]] muss ein Vielfaches von [[vek 2; 1]] sein. Das geht nur mit dem Faktor 3, also a = 6.

| a und c | [[+]] Lage von p zu r | [[++]] Lösungen |
| a ≠ 6 | schneidend | genau eine |
| a = 6, c ≠ 33 | parallel | keine |
| a = 6, c = 33 | ident | unendlich viele |

[[Klick]]

Mit a = 6 und c = 33 ist p: 6x + 3y = 33 das Dreifache von r: 2x + y = 11.

> **Lösungsfälle erkennen:** Sind die Normalvektoren keine Vielfachen, gibt es genau eine Lösung. Sind sie Vielfache, gibt es keine Lösung (parallel) oder unendlich viele (ident, wenn die ganze Gleichung ein Vielfaches ist).

[[Animation lgsparam]]""")

T('Parameterform trifft Gleichung', """Eine Radfahrerin fährt auf dem Radweg r: X = [[vek 1; 9]] + t · [[vek 1; −2]], t in Minuten. **Nach wie vielen Minuten erreicht sie den Bahnübergang?**

[[Klick]]

Ein Punkt der Parameterform hat die Koordinaten x = 1 + t und y = 9 − 2t. Diese setzt man in die Gleichung der Bahnlinie b: x − y = 1 ein:

~ (1 + t) − (9 − 2t) = 1 | vereinfachen
~ 3t − 8 = 1 | + 8
~ 3t = 9 | : 3
~ t = 3

Nach 3 Minuten erreicht sie den Bahnübergang: [[vek 1; 9]] + 3 · [[vek 1; −2]] = [[vek 4; 3]] = S.

> **Parameterform und Gleichung:** x und y aus der Parameterform in die Gleichung einsetzen, nach t lösen und t in die Parameterform einsetzen.""")

A('Übung 2: Lösungsfälle und Parameterform', ['m4-lb-fall', 'm4-lb-param', 'm4-lb-paramgl'])

T('Das Wichtigste auf einen Blick', """| Frage | Vorgehen |
| Schnittpunkt | Gleichungssystem lösen (addieren oder einsetzen) |
| genau eine Lösung | Normalvektoren keine Vielfachen: schneidend |
| keine Lösung | falsche Aussage wie 0 = 6: parallel |
| unendlich viele | wahre Aussage 0 = 0: ident |
| Parameterform und Gleichung | x und y einsetzen, nach t lösen |

**Typische Fehler:** beim Addieren eine Seite vergessen; nach x die y-Koordinate nicht berechnen; 0 = 0 als „keine Lösung“ deuten; t statt des Schnittpunkts angeben.""")

A('Selbsttest', ['m4-lb-st-2aus5', 'm4-lb-st-luecke', 'm4-lb-st-laser'])

PFADE.append({'id': 'v-m4-lgs', 'm': 4, 'v': 5, 'neu': 'Fassung 5: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 4: Merkbox „Lösungsfälle“ am Handy schmäler (zwei Spalten).',
              'titel': 'Lagebeziehungen und Gleichungssysteme',
              'beschr': 'Stadtplan mit Bahnlinie und Radwegen: Schnittpunkt zweier Geraden mit einem linearen Gleichungssystem, keine oder unendlich viele Lösungen, '
                        'Lösungsfälle mit Parameter, Gerade in Parameterform mit Gerade als Gleichung schneiden (AG 2.5, AG 3.4). Etwa 45 Minuten.',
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

**Mit Technologie:** Löse({c*a^2 = 5202, c*a^4 = 5412.16}, {c, a}) im CAS von GeoGebra oder solve(c*a^2=5202 and c*a^4=5412.16,{c,a}) am TI-Nspire. Beide zeigen auch die negative Lösung für a.""")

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

PFADE.append({'id': 'v-m4-ex-grundlagen', 'm': 4, 'v': 3, 'neu': 'Fassung 3: Zuerst nur Lenas Sparbuch mit der Bedeutung von 10 000 und 1,05, danach allgemein f(x) = c · aˣ mit Tabelle und Skizze; neu: Gleichung aus zwei Punkten. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Sparbuch mit 10 000 € und 5 % (Animation), Tabelle vor und zurück, f(x) = c · aˣ, Prozent und Faktor, Graphen mit Reglern, exponentiell oder linear.',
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

Bei jedem Wurf landet ungefähr die Hälfte mit dem Gesicht nach oben. Es bleibt also jedes Mal ungefähr die Hälfte übrig:

| Würfe | übrig (ungefähr) |
| 0 | 128 |
| 1 | 64 |
| 2 | 32 |
| 3 | 16 |
| ⋮ | ⋮ |
| 7 | 1 |

~ N(n) = 128 · 0,5ⁿ

Nach 3 Würfen sind ungefähr 16 übrig, nach 7 Würfen ungefähr eine, denn 128 · 0,5⁷ = 1. Die Anzahl halbiert sich bei jedem Wurf: Die **Halbwertszeit** beträgt 1 Wurf. Beim radioaktiven Zerfall ist es genauso: Der Zufall entscheidet, welcher Atomkern zerfällt, aber die Anzahl nimmt exponentiell ab.

In diesem Lernpfad lernst du Halbwertszeit und Verdopplungszeit kennen und bestimmst den Faktor a aus Angaben wie „in 15 Jahren um 30 % gewachsen“.""")

T('Halbwertszeit', """Nach einer Tasse Kaffee sind etwa 100 mg Koffein im Körper. Vereinfacht gilt: Der Körper baut das Koffein so ab, dass sich die Menge alle 5 Stunden halbiert. **Wie viel Koffein ist nach 10 und nach 15 Stunden noch im Körper? Wer um 14 Uhr Kaffee trinkt: Wie viel ist um Mitternacht noch da?**

[[Klick]]

[[Bild ex2-koffein]]

| Zeit seit dem Kaffee | [[+]] Koffein |
| 0 h | 100 mg |
| 5 h | 50 mg |
| 10 h | 25 mg |
| 15 h | 12,5 mg |

[[Klick]]

Von 14 Uhr bis Mitternacht sind es 10 Stunden, also 2 Halbwertszeiten. Ein Viertel ist noch da: 25 mg.

> **Halbwertszeit**
> Die Halbwertszeit τ ist die Zeit, in der sich eine exponentiell abnehmende Größe halbiert.
> Sie ist immer gleich lang, egal zu welchem Zeitpunkt man startet.
> Nach n Halbwertszeiten ist noch der Anteil 0,5ⁿ da: nach 2 Halbwertszeiten ein Viertel, nach 3 ein Achtel.

Statt τ (griechisch „tau“) schreibt man oft auch T oder T½.

**Kurz nachgedacht:** Jemand meint: „Nach zwei Halbwertszeiten ist das Koffein weg, weil zweimal die Hälfte das Ganze ist.“ **Stimmt das?**

[[Klick]]

Nein. Die zweite Halbwertszeit halbiert nur das, was noch da ist: 100 mg → 50 mg → 25 mg. Eine exponentiell abnehmende Größe wird nie ganz null, ihr Graph kommt der Zeitachse nur immer näher.""")

T('Verdopplungszeit', """Bakterien vermehren sich unter guten Bedingungen sehr schnell: Manche Arten teilen sich alle 20 Minuten. In einer Probe sind 1 000 Bakterien. **Wie viele sind es nach 1 Stunde und nach 2 Stunden? Wann waren es 250?**

[[Klick]]

[[Bild ex2-teilung]]

1 Stunde sind 3 Verdopplungszeiten: 1 000 · 2³ = 8 000. 2 Stunden sind 6 Verdopplungszeiten: 1 000 · 2⁶ = 64 000.

250 ist ein Viertel von 1 000. Zwei Verdopplungszeiten früher, also 40 Minuten vorher, waren es 250 Bakterien.

> **Verdopplungszeit**
> Die Verdopplungszeit τ ist die Zeit, in der sich eine exponentiell wachsende Größe verdoppelt.
> Auch sie hängt nicht vom Startzeitpunkt ab.
> Nach n Verdopplungszeiten ist die Größe auf das 2ⁿ-Fache gewachsen.

| Zeit | [[+]] Faktor |
| τ | · 2 |
| 2 τ | · 4 |
| 3 τ | · 8 |
| 10 τ | · 1 024 |

[[Klick]]

Nach 10 Verdopplungszeiten ist eine Größe schon über tausendmal so groß. So schnell wächst exponentielles Wachstum.""")

T('Vom τ zum Faktor a', """Koffein: Start 100 mg, Halbwertszeit 5 Stunden. **Mit welchem Faktor a wird die Menge pro Stunde multipliziert? Um wie viel Prozent nimmt sie pro Stunde ab?**

[[Klick]]

In 5 Stunden wird fünfmal mit a multipliziert. Insgesamt muss die Hälfte herauskommen:

~ a⁵ = 0,5
~ a = ⁵√0,5 ≈ 0,8706

Pro Stunde wird die Menge mit 0,8706 multipliziert. Sie nimmt also um etwa 13 % ab:

~ K(t) = 100 · 0,8706ᵗ  (t in h, K(t) in mg)

Probe: K(5) = 100 · 0,8706⁵ ≈ 50 ✓

**Typischer Fehler:** 50 % : 5 = 10 % Abnahme pro Stunde. Dann wäre K(5) = 100 · 0,9⁵ ≈ 59 mg und nicht 50 mg.

> **Faktor aus Halbwertszeit oder Verdopplungszeit**
> | gegeben | Faktor a |
> | Halbwertszeit τ | a^τ = 0,5, also a = τ-te Wurzel aus 0,5 |
> | Verdopplungszeit τ | a^τ = 2, also a = τ-te Wurzel aus 2 |
> In Worten: In der Zeit τ wird τ-mal mit a multipliziert. Insgesamt muss die Hälfte (das Doppelte) herauskommen.

**Mit Technologie:** Wurzeln wie ⁵√0,5 rechnet man als Hochzahl 1/5.

| Werkzeug | Eingabe |
| GeoGebra CAS | Löse(a^5 = 0.5, a), schneller: 0.5^(1/5) |
| TI-Nspire CAS | solve(a^5=0.5,a), schneller: 0.5^(1/5) |

Beide liefern a ≈ 0,8706. Bei einer geraden Hochzahl wie a² = 4 zeigt der Rechner auch eine negative Lösung. Die passt nicht, denn a > 0.""")

A('Übung 1: Halbwertszeit und Verdopplungszeit', ['m4-ex2-jod', 'm4-ex2-anteil', 'm4-ex2-faktor', 'm4-ex2-bakterien', 'm4-ex2-deuten'])

T('Halbwertszeit im Graphen', """In der Animation kannst du den Faktor a und den Startpunkt t₀ einstellen. Starte mit dem Beispiel „Abnahme“. **Wie lange dauert es, bis sich der Funktionswert halbiert hat? Hängt das vom Startpunkt ab?**

[[Klick]]

[[Animation extau]]

Egal wo man startet: Nach einer Halbwertszeit ist der Funktionswert halb so groß, nach zwei Halbwertszeiten ein Viertel. Bei Wachstum (a > 1) gilt dasselbe mit der Verdopplungszeit.

> **Halbwertszeit im Graphen ablesen**
> Den Anfangswert c halbieren. Bei c : 2 waagrecht zum Graphen gehen, dann senkrecht hinunter zur Zeitachse: Dort liegt τ.
> Kontrolle: Bei 2τ ist der Funktionswert c : 4, bei 3τ ist er c : 8.
> Verdopplungszeit genauso, mit 2 · c und 4 · c.

Genau berechnen kann man τ mit dem Logarithmus. Das lernst du im Lernpfad „Zeiten berechnen“.""")

T('Faktor aus einer Gesamtänderung', """Die Einwohnerzahl einer Gemeinde ist in 15 Jahren um 30 % gewachsen. Wir nehmen exponentielles Wachstum an. **Um wie viel Prozent ist die Einwohnerzahl pro Jahr gewachsen?**

[[Klick]]

Um 30 % gewachsen heißt: auf 130 %, also auf das 1,3-Fache. In 15 Jahren wird 15-mal mit a multipliziert:

~ a¹⁵ = 1,3
~ a = ¹⁵√1,3 ≈ 1,0176

Die Einwohnerzahl ist pro Jahr um etwa 1,76 % gewachsen.

[[Bild ex2-basis]]

**Typischer Fehler:** 30 % : 15 = 2 % pro Jahr. Mit 2 % pro Jahr wären es nach 15 Jahren 1,02¹⁵ ≈ 1,346, also 34,6 % mehr und nicht 30 %.

> **Faktor aus einer Gesamtänderung**
> Ändert sich eine Größe in h Schritten insgesamt auf das q-Fache, gilt
> ~ aʰ = q, also a = ʰ√q
> Zuerst die Gesamtänderung als Faktor q schreiben: um 30 % mehr ergibt q = 1,3, um 40 % weniger ergibt q = 0,6.""")

T('Faktor aus zwei Werten', """Mias Video-Kanal wächst exponentiell. 2 Wochen nach dem Start hat er 1 800 Follower, 5 Wochen nach dem Start 6 075. **Mit welchem Faktor wächst die Zahl pro Woche? Wie viele Follower hatte der Kanal beim Start?**

[[Klick]]

[[Bild ex2-zweiwerte]]

Von Woche 2 bis Woche 5 sind es 3 Wochen, also wird dreimal mit a multipliziert:

~ a³ = 6 075 : 1 800 = 3,375
~ a = ³√3,375 = 1,5

Pro Woche wächst die Zahl um 50 %. Zurück zum Start sind es 2 Wochen, also zweimal durch a dividieren:

~ c = 1 800 : 1,5² = 800
~ F(t) = 800 · 1,5ᵗ  (t in Wochen)

Probe: F(5) = 800 · 1,5⁵ = 6 075 ✓

**Dasselbe mit zwei Gleichungen:** Beide Werte in F(t) = c · aᵗ einsetzen und die zweite Gleichung durch die erste dividieren. Dabei fällt c weg:

~ I: c · a² = 1 800
~ II: c · a⁵ = 6 075
~ II : I: a³ = 3,375, also a = 1,5

Dann a in I einsetzen: c · 2,25 = 1 800, also c = 800.

> **Exponentialfunktion aus zwei Werten**
> | Schritt | Rechnung im Beispiel |
> | Abstand der beiden Stellen | 5 − 2 = 3 |
> | Quotient der Werte ist a hoch Abstand | a³ = 6 075 : 1 800 |
> | a als Wurzel | a = ³√3,375 = 1,5 |
> | zurück zur Stelle 0 | c = 1 800 : 1,5² = 800 |
> Bei Jahreszahlen zuerst festlegen, welches Jahr t = 0 ist, zum Beispiel 2020.""")

A('Übung 2: Ablesen und Faktor bestimmen', ['m4-ex2-graph', 'm4-ex2-gewachsen', 'm4-ex2-zweiwerte', 'm4-ex2-fehler', 'm4-ex2-steinbock'])

T('Das Wichtigste auf einen Blick', """[[Bild ex2-koffein]]

| Begriff | Bedeutung |
| Halbwertszeit τ | Zeit, in der sich eine abnehmende Größe halbiert |
| Verdopplungszeit τ | Zeit, in der sich eine wachsende Größe verdoppelt |
| nach n Halbwertszeiten | noch der Anteil 0,5ⁿ |
| nach n Verdopplungszeiten | das 2ⁿ-Fache |

[[Bild ex2-zweiwerte]]

| gegeben | Faktor a |
| Halbwertszeit τ | a^τ = 0,5, a = τ-te Wurzel aus 0,5 |
| Verdopplungszeit τ | a^τ = 2, a = τ-te Wurzel aus 2 |
| in h Schritten auf das q-Fache | aʰ = q, a = ʰ√q |
| zwei Werte im Abstand h | aʰ = Quotient der Werte, dann zurück zu c |

**Typische Fehler:** Glauben, nach zwei Halbwertszeiten sei alles weg. Eine Gesamtänderung durch die Anzahl der Schritte dividieren (30 % : 15 = 2 %). Bei „um 30 % gewachsen“ mit 0,3 statt 1,3 rechnen. Die negative Lösung von a² = … nehmen.""")

A('Selbsttest', ['m4-ex2-st-tau', 'm4-ex2-st-2aus5', 'm4-ex2-st-luecke', 'm4-ex2-st-luftdruck'])

PFADE.append({'id': 'v-m4-ex-halbwert', 'm': 4, 'v': 2, 'neu': 'Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Schokolinsen werfen (Animation), Halbwertszeit und Verdopplungszeit, Faktor als Wurzel, Halbwertszeit im Graphen (Animation), Faktor aus Gesamtänderung und aus zwei Werten.',
              'titel': 'Exponentialfunktionen: Halbwertszeit, Verdopplungszeit und Faktor bestimmen',
              'beschr': 'Schokolinsen-Experiment zum Zerfall, Halbwertszeit (Koffein) und Verdopplungszeit (Bakterien), nach n Halbwertszeiten 0,5ⁿ, '
                        'Faktor a aus τ (a = ⁵√0,5), Halbwertszeit im Graphen ablesen, Faktor aus „in 15 Jahren um 30 % gewachsen“ und aus zwei Werten '
                        '(Tabelle zurückrechnen oder zwei Gleichungen dividieren), mit GeoGebra und TI-Nspire (FA 5.3, 5.5). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 12  Exponentialfunktionen 3: Logarithmus, Exponentialgleichungen lösen (FA 5.5 Werkzeug, AG 2.1 Anmerkung), Johannes 26.12.2026, 16:37
#     („Log nur kurz: wie man mit Log Gleichungen mit der Unbekannten im Exponenten löst, Zehnerlogarithmus schön erklären, sonst nichts
#     von log/ln“; Lernpfad 3 seiner Aufteilung, möglichst kurz). Aufbau wie OneNote M4Normal_Sicherung26 › 27.11. „1.6 Logarithmen“:
#     Umkehroperationen 5 + x = 9 → x² = 16 → 2ˣ = 16, Logarithmus = Hochzahl, ln-Variante. Keine Rechenregeln außer lg(aˣ) = x · lg a.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Lena hat 10 000 € mit 5 % Zinsen pro Jahr angelegt. Im ersten Lernpfad haben wir durch Probieren herausgefunden: 20 000 € sind es nach 14 bis 15 Jahren. **Welche Gleichung muss man lösen, um die Zeit genau zu berechnen? Warum hilft keine der bekannten Umformungen?**

[[Klick]]

~ 10 000 · 1,05ᵗ = 20 000 | : 10 000
~ 1,05ᵗ = 2

[[Bild lg-sparbuch]]

Die Unbekannte t steht in der Hochzahl. Bisher hatten wir für jede Rechenart eine Umkehrung:

| Gleichung | Umkehrung |
| 5 + x = 9 | − 5 |
| 3 · x = 12 | : 3 |
| x² = 16 | √ |
| 2ˣ = 16 | ? |

Bei 2ˣ = 16 fragt man: 2 hoch wie viel ist 16? Die Antwort ist 4. Diese Frage nach der Hochzahl beantwortet der **Logarithmus**.

In diesem kurzen Lernpfad lernst du den Zehnerlogarithmus kennen und löst damit Gleichungen, bei denen die Unbekannte in der Hochzahl steht.""")

T('Der Zehnerlogarithmus', """In der Animation steht jede Zahl auf ihrer Höhe auf der „Zehnerleiter“. **Zehn hoch wie viel ist 1 000? Und zehn hoch wie viel ist 500?**

[[Klick]]

[[Animation lgleiter]]

10³ = 1 000, also ist der Zehnerlogarithmus von 1 000 gleich 3: lg 1 000 = 3. Die Zahl 500 liegt zwischen 100 = 10² und 1 000 = 10³, also liegt lg 500 zwischen 2 und 3. Der Taschenrechner (Taste log) liefert lg 500 ≈ 2,699, denn 10[[^2,699]] ≈ 500.

| Zahl b | [[+]] als Zehnerpotenz | [[++]] lg b |
| 0,01 | 10⁻² | −2 |
| 0,1 | 10⁻¹ | −1 |
| 1 | 10⁰ | 0 |
| 10 | 10¹ | 1 |
| 100 | 10² | 2 |
| 1 000 | 10³ | 3 |

[[Klick]]

> **Zehnerlogarithmus**
> lg b ist die Hochzahl, mit der man 10 potenzieren muss, um b zu erhalten:
> ~ lg b = x  ⇔  10ˣ = b  (b > 0)
> Zahlen zwischen zwei Zehnerpotenzen haben einen Logarithmus zwischen den beiden Hochzahlen.
> Für 0 und negative Zahlen gibt es keinen Logarithmus, denn 10ˣ ist immer positiv.

Auf dem Taschenrechner heißt lg meist log.

**Kurz nachgedacht:** **Zwischen welchen ganzen Zahlen liegen lg 75 000 und lg 0,5?**

[[Klick]]

75 000 liegt zwischen 10 000 = 10⁴ und 100 000 = 10⁵, also liegt lg 75 000 zwischen 4 und 5 (genau ≈ 4,875). 0,5 liegt zwischen 0,1 = 10⁻¹ und 1 = 10⁰, also liegt lg 0,5 zwischen −1 und 0 (genau ≈ −0,301).""")

T('Exponentialgleichungen lösen', """Zurück zu Lena: 1,05ᵗ = 2. **Wie bekommt man t aus der Hochzahl heraus?**

[[Klick]]

Man wendet auf beiden Seiten lg an. Dabei hilft eine Regel: Die Hochzahl wird zum Faktor.

~ lg(aˣ) = x · lg a

Damit:

~ 1,05ᵗ = 2 | lg
~ t · lg 1,05 = lg 2 | : lg 1,05
~ t = [[lg 2 | lg 1,05]] ≈ 14,2

Nach etwa 14,2 Jahren wären es 20 000 €. Weil die Zinsen erst am Ende jedes Jahres dazukommen, sind es nach 15 Jahren zum ersten Mal mehr als 20 000 €, wie beim Probieren.

**Warum gilt die Regel?** Jede positive Zahl lässt sich als Zehnerpotenz schreiben: 1,05 ≈ 10[[^0,0212]], denn lg 1,05 ≈ 0,0212. Beim Potenzieren werden die Hochzahlen multipliziert: 1,05ᵗ ≈ (10[[^0,0212]])ᵗ = 10[[^0,0212 · t]]. Die Hochzahl von 10 ist also t · lg 1,05, und genau das ist lg(1,05ᵗ).

> **Exponentialgleichung aˣ = b lösen**
> Auf beiden Seiten lg anwenden, die Hochzahl wird zum Faktor: x · lg a = lg b.
> ~ x = [[lg b | lg a]]  (a > 0, a ≠ 1, b > 0)
> In Worten: Logarithmus der rechten Seite durch Logarithmus der Basis.

**Typischer Fehler:** [[lg 2 | lg 1,05]] ist nicht lg(2 : 1,05). Man darf die beiden Logarithmen nicht zusammenfassen.""")

A('Übung 1: Logarithmus und einfache Gleichungen', ['m4-ex3-lg', 'm4-ex3-zwischen', 'm4-ex3-loesen', 'm4-ex3-rechnung', 'm4-ex3-sparbuch'])

T('Gleichungen mit Anfangswert', """Koffein: K(t) = 100 · 0,8706ᵗ (t in Stunden, K(t) in mg, Halbwertszeit 5 Stunden). **Wann sind nur noch 10 mg Koffein im Körper?**

[[Klick]]

~ 100 · 0,8706ᵗ = 10 | : 100
~ 0,8706ᵗ = 0,1 | lg
~ t · lg 0,8706 = lg 0,1 | : lg 0,8706
~ t = [[lg 0,1 | lg 0,8706]] ≈ 16,6

Nach etwa 16,6 Stunden sind nur noch 10 mg im Körper. Beide Logarithmen sind negativ, der Quotient ist positiv.

[[Bild lg-koffein]]

> **Gleichung c · aˣ = b lösen**
> Zuerst durch c dividieren, dann lg anwenden:
> ~ aˣ = [[b | c]]
> ~ x = [[lg(b : c) | lg a]]

**Typischer Fehler:** 100 · 0,8706ᵗ ist nicht 87,06ᵗ. Die Hochzahl gehört nur zu 0,8706, darum zuerst durch 100 dividieren.""")

T('Der natürliche Logarithmus und Technologie', """Auf dem Taschenrechner gibt es neben log auch ln. **Liefert ln für 1,05ᵗ = 2 dasselbe Ergebnis?**

[[Klick]]

ln ist der **natürliche Logarithmus**, der Logarithmus zur Basis e ≈ 2,718. Mehr zur Zahl e kommt im Lernpfad „Zeiten berechnen und die Basis e“. Die Regel gilt genauso, ln(aˣ) = x · ln a:

~ t = [[ln 2 | ln 1,05]] ≈ [[0,6931 | 0,04879]] ≈ 14,2

Das Ergebnis ist dasselbe. Für Gleichungen ist es egal, ob man lg oder ln verwendet. Nur mischen darf man nicht.

> **lg oder ln**
> ~ x = [[lg b | lg a]] = [[ln b | ln a]]
> Beide liefern dieselbe Lösung von aˣ = b.

| Werkzeug | Eingabe |
| GeoGebra CAS | Löse(1.05^t = 2, t), dann mit ≈ als Dezimalzahl, oder NLöse(1.05^t = 2, t) |
| TI-Nspire CAS | solve(1.05^t=2,t) |

Beide liefern t ≈ 14,2. Zur Kontrolle kann man auch den Logarithmus zur Basis 1,05 direkt eingeben: in GeoGebra log(1.05, 2), im TI-Nspire mit der Vorlage für den Logarithmus mit Basis.""")

A('Übung 2: Gleichungen mit Anfangswert', ['m4-ex3-bakterien', 'm4-ex3-gleichungen', 'm4-ex3-umformung', 'm4-ex3-ln'])

T('Das Wichtigste auf einen Blick', """[[Bild lg-strahl]]

| Begriff | Bedeutung |
| lg b | Hochzahl, mit der man 10 potenzieren muss, um b zu erhalten |
| lg 1 000 = 3 | denn 10³ = 1 000 |
| lg 1 = 0, lg 0,1 = −1 | denn 10⁰ = 1, 10⁻¹ = 0,1 |
| ln b | Logarithmus zur Basis e ≈ 2,718 |
| Regel | lg(aˣ) = x · lg a, ebenso mit ln |

| Gleichung | Lösung |
| aˣ = b | x = [[lg b | lg a]] = [[ln b | ln a]] |
| c · aˣ = b | zuerst durch c dividieren, dann wie oben |

[[Bild lg-sparbuch]]

**Typische Fehler:** lg 2 : lg 1,05 zu lg(2 : 1,05) zusammenfassen. Bei c · aˣ den Anfangswert c mit a zusammenfassen. lg einer negativen Zahl oder von 0 berechnen wollen.""")

A('Selbsttest', ['m4-ex3-st-lg', 'm4-ex3-st-2aus5', 'm4-ex3-st-luecke', 'm4-ex3-st-oldtimer'])

PFADE.append({'id': 'v-m4-ex-log', 'm': 4, 'v': 2, 'neu': 'Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Zehnerleiter (Animation), Zehnerlogarithmus, Exponentialgleichungen mit lg, Anfangswert, ln und Technologie.',
              'titel': 'Exponentialfunktionen: Logarithmus und Exponentialgleichungen',
              'beschr': 'Kurz und nur das Nötige: Frage nach der Hochzahl (2ˣ = 16), Zehnerlogarithmus auf der Zehnerleiter (Animation), lg b zwischen zwei ganzen Zahlen, '
                        'Regel lg(aˣ) = x · lg a, Exponentialgleichungen aˣ = b und c · aˣ = b lösen (Lenas 20 000 €, Koffein), natürlicher Logarithmus ln, '
                        'GeoGebra und TI-Nspire. Etwa 30 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 13  Exponentialfunktionen 4: Zeiten berechnen und die Basis e (FA 5.1, 5.3, 5.5), Johannes 26.12.2026, 16:37 (Lernpfad 4 seiner Aufteilung
#     „Berechnung von Zeiten und e-Basis“). Aufbau wie OneNote M4Normal_Sicherung26 › 18.12. (τ = ln 0,5 : ln a, ln 2 : ln a, C-14) und
#     8.1. (C-14 in Jahrtausenden, eulersche Zahl e, N₀ · e^(λt), N₀ · e^(−λt), Umrechnen a ↔ λ). Eigene Kontexte und Zahlen.
#     (eˣ)′ = eˣ kommt beim Differenzieren (Johannes 26.12., 16:39).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """1991 fanden Wanderer in den Ötztaler Alpen eine Gletschermumie, den „Mann aus dem Eis“. Lebende Organismen enthalten einen festen Anteil an radioaktivem Kohlenstoff C-14. Nach dem Tod zerfällt C-14 mit einer Halbwertszeit von etwa 5 730 Jahren. Im Gewebe der Mumie war vereinfacht gesagt noch etwa 53 % des ursprünglichen C-14-Anteils vorhanden. **Wie alt ist der Mann aus dem Eis ungefähr?**

[[Klick]]

Nach einer Halbwertszeit wären nur noch 50 % übrig. 53 % ist etwas mehr, also ist er etwas jünger als 5 730 Jahre. Genau berechnen wir es im dritten Schritt.

In diesem Lernpfad berechnest du Halbwertszeiten, Verdopplungszeiten und andere Zeiten mit dem Logarithmus. Dann lernst du die eulersche Zahl e kennen und die Schreibweise f(t) = c · e[[^λ · t]], die auch in der Matura vorkommt.""")

T('Halbwertszeit und Verdopplungszeit berechnen', """Koffein wird im Körper mit dem Faktor 0,87 pro Stunde abgebaut: K(t) = 100 · 0,87ᵗ (t in Stunden, K(t) in mg). **Wie lange dauert es, bis nur noch die Hälfte da ist?**

[[Klick]]

Nach der Halbwertszeit τ wurde τ-mal mit 0,87 multipliziert, und das Ergebnis ist die Hälfte. Der Anfangswert 100 spielt dabei keine Rolle:

~ 0,87[[^τ]] = 0,5 | lg
~ τ · lg 0,87 = lg 0,5 | : lg 0,87
~ τ = [[lg 0,5 | lg 0,87]] ≈ 4,98

Die Halbwertszeit beträgt etwa 5 Stunden. Genauso bei Lenas Sparbuch mit dem Faktor 1,05: Die Verdopplungszeit ist τ = lg 2 : lg 1,05 ≈ 14,2 Jahre.

> **Halbwertszeit und Verdopplungszeit aus dem Faktor a**
> ~ Halbwertszeit: τ = [[lg 0,5 | lg a]]  (0 < a < 1)
> ~ Verdopplungszeit: τ = [[lg 2 | lg a]]  (a > 1)
> Statt lg darf man auch ln verwenden. Der Anfangswert c spielt keine Rolle.

**Kurz nachgedacht:** Eine Größe verdoppelt sich alle 6 Jahre. **Wie lange dauert es, bis sie auf das 8-Fache gewachsen ist?**

[[Klick]]

8 = 2³, also braucht es 3 Verdopplungszeiten: 3 · 6 = 18 Jahre. Dafür braucht man keinen Taschenrechner.""")

T('Wie viele Halbwertszeiten sind vergangen?', """Zurück zum Mann aus dem Eis: Halbwertszeit 5 730 Jahre, noch 53 % C-14 übrig. **Wie viele Halbwertszeiten sind vergangen, und wie alt ist er?**

[[Klick]]

Nach n Halbwertszeiten ist der Anteil 0,5ⁿ übrig. n muss keine ganze Zahl sein:

~ 0,5ⁿ = 0,53 | lg
~ n = [[lg 0,53 | lg 0,5]] ≈ 0,916

Es ist knapp eine Halbwertszeit vergangen:

~ t ≈ 0,916 · 5 730 ≈ 5 250

Der Mann aus dem Eis starb vor etwa 5 250 Jahren. Im Graphen sind die Jahre in Jahrtausenden angegeben.

[[Bild ex4-oetzi]]

> **Zeit aus der Halbwertszeit**
> Ist noch der Anteil p übrig, so sind n Halbwertszeiten vergangen:
> ~ 0,5ⁿ = p, also n = [[lg p | lg 0,5]]
> Die vergangene Zeit ist t = n · τ.

Genauso mit der Verdopplungszeit: Ist eine Größe auf das q-Fache gewachsen, gilt 2ⁿ = q.""")

A('Übung 1: Zeiten berechnen', ['m4-ex4-tau', 'm4-ex4-anzahl', 'm4-ex4-c14', 'm4-ex4-medikament', 'm4-ex4-verdopplung'])

T('Die eulersche Zahl e', """Ein Traumkonto bringt 100 % Zinsen pro Jahr: Aus 1 € werden nach einem Jahr 2 €. Was passiert, wenn die Bank die Zinsen öfter gutschreibt, zum Beispiel halbjährlich je 50 %? **Wird man so beliebig reich?**

[[Klick]]

[[Animation exeuler]]

Halbjährlich: 1 € · 1,5² = 2,25 €. Monatlich: 1 € · (1 + [[1 | 12]])¹² ≈ 2,61 €. Je öfter verzinst wird, desto mehr, aber nie mehr als etwa 2,72 €.

| wie oft pro Jahr verzinst | Kontostand nach 1 Jahr |
| 1-mal | 2 € |
| 2-mal | 2,25 € |
| 12-mal | 2,6130 € |
| 365-mal | [[+]] 2,7146 € |
| 1 000 000-mal | [[+]] 2,7183 € |

[[Klick]]

Die Werte nähern sich einer besonderen Zahl, der **eulerschen Zahl e**.

> **Eulersche Zahl e**
> ~ e ≈ 2,71828
> e ist wie π eine irrationale Zahl: Die Nachkommastellen enden nie und wiederholen sich nicht.
> Auf dem Taschenrechner gibt es die Taste eˣ.

[[Bild portraet-euler]]""")

T('Exponentialfunktionen mit der Basis e', """In der Matura und in den Naturwissenschaften schreibt man Exponentialfunktionen oft mit der Basis e. **Wie schreibt man Lenas K(t) = 10 000 · 1,05ᵗ mit der Basis e?**

[[Klick]]

Man schreibt den Faktor 1,05 als Potenz von e: 1,05 = e[[^λ]]. Die Hochzahl λ (Lambda) ist der natürliche Logarithmus von 1,05:

~ λ = ln 1,05 ≈ 0,0488
~ K(t) = 10 000 · 1,05ᵗ = 10 000 · e[[^0,0488 · t]]

Kontrolle mit dem Taschenrechner: e[[^0,0488]] ≈ 1,05. Für das Koffein mit dem Faktor 0,87 ist λ = ln 0,87 ≈ −0,139, also K(t) = 100 · e[[^−0,139 · t]].

> **Exponentialfunktion mit der Basis e**
> ~ f(t) = c · e[[^λ · t]]
> ~ a = e[[^λ]] und λ = ln a
> λ > 0: Wachstum (a > 1). λ < 0: Abnahme (0 < a < 1).

[[Bild ex4-lambda]]

In der Matura heißt die Funktion f(x) = a · e[[^λ · x]], dort ist a der Anfangswert. Bei Abnahme schreibt man oft auch c · e[[^−λ · t]] mit positivem λ, zum Beispiel beim radioaktiven Zerfall.

**Typischer Fehler:** λ ist nicht der Prozentsatz. Bei λ = 0,05 ist a = e[[^0,05]] ≈ 1,0513, das ist ein Wachstum um 5,13 % pro Zeiteinheit, nicht um 5 %.""")

T('Zeiten in der e-Form berechnen', """Eine radioaktive Probe: N(t) = 80 · e[[^−0,2 · t]] (t in Tagen, N(t) in mg). **Wie groß ist die Halbwertszeit?**

[[Klick]]

Hier hilft ln, denn ln ist der Logarithmus zur Basis e: ln(e[[^x]]) = x.

~ 80 · e[[^−0,2 · τ]] = 40 | : 80
~ e[[^−0,2 · τ]] = 0,5 | ln
~ −0,2 · τ = ln 0,5 | : (−0,2)
~ τ = [[ln 0,5 | −0,2]] ≈ 3,47

Die Halbwertszeit beträgt etwa 3,47 Tage. Nach zwei Halbwertszeiten, also nach etwa 6,93 Tagen, sind noch 20 mg da.

[[Bild ex4-ehalb]]

> **Halbwertszeit und Verdopplungszeit bei c · e[[^λ · t]]**
> ~ Halbwertszeit: τ = [[ln 0,5 | λ]]  (λ < 0)
> ~ Verdopplungszeit: τ = [[ln 2 | λ]]  (λ > 0)
> Andere Zeiten: Gleichung aufstellen, durch c dividieren, ln anwenden.

| Werkzeug | Eingabe |
| GeoGebra CAS | Löse(80 e^(-0.2t) = 40, t), dann mit ≈ als Dezimalzahl |
| TI-Nspire CAS | solve(80·e^(-0.2·t)=40,t) mit der Taste eˣ |

Im TI-Nspire muss e mit der Taste eˣ eingegeben werden, denn der Buchstabe e ist dort eine Variable. In GeoGebra kann man e tippen oder exp(-0.2t) schreiben.""")

A('Übung 2: Die Basis e', ['m4-ex4-umrechnen', 'm4-ex4-ehalb', 'm4-ex4-euler', 'm4-ex4-lambda'])

T('Das Wichtigste auf einen Blick', """[[Bild ex4-ehalb]]

| gesucht | Rechnung |
| Halbwertszeit bei c · aˣ | τ = [[lg 0,5 | lg a]] |
| Verdopplungszeit bei c · aˣ | τ = [[lg 2 | lg a]] |
| vergangene Halbwertszeiten, Anteil p übrig | n = [[lg p | lg 0,5]], Zeit t = n · τ |
| Halbwertszeit bei c · e[[^λ · t]] | τ = [[ln 0,5 | λ]] |
| Verdopplungszeit bei c · e[[^λ · t]] | τ = [[ln 2 | λ]] |

| Begriff | Bedeutung |
| e | eulersche Zahl, e ≈ 2,71828, irrational |
| f(t) = c · e[[^λ · t]] | Exponentialfunktion mit der Basis e |
| a ↔ λ | a = e[[^λ]], λ = ln a |
| λ > 0, λ < 0 | Wachstum, Abnahme |

**Typische Fehler:** Glauben, die Halbwertszeit hänge vom Anfangswert ab. λ mit dem Prozentsatz verwechseln. Im TI-Nspire den Buchstaben e statt der Taste eˣ verwenden.""")

A('Selbsttest', ['m4-ex4-st-tau', 'm4-ex4-st-2aus5', 'm4-ex4-st-zuord', 'm4-ex4-st-jod'])

PFADE.append({'id': 'v-m4-ex-zeit', 'm': 4, 'v': 2, 'neu': 'Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Mann aus dem Eis (C-14), Halbwertszeit und Verdopplungszeit berechnen, Traumkonto (Animation) zur eulerschen Zahl e, Basis e, Zeiten in der e-Form.',
              'titel': 'Exponentialfunktionen: Zeiten berechnen und die Basis e',
              'beschr': 'Halbwertszeit und Verdopplungszeit aus dem Faktor a berechnen, Anzahl der Halbwertszeiten und Alter bestimmen (C-14, Mann aus dem Eis), '
                        'eulersche Zahl e mit dem Traumkonto (Animation), f(t) = c · e^(λ · t), Umrechnen a = e^λ und λ = ln a, Halbwertszeit in der e-Form, '
                        'GeoGebra und TI-Nspire (FA 5.1, 5.3, 5.5). Etwa 45 Minuten.',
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

Zwei Wochen lang liegt A vorne, ab Tag 15 bekommt B mehr, und am Ende ist B unvorstellbar weit vorne. A wächst **linear**, B wächst **exponentiell**.

In diesem Lernpfad unterscheidest du lineares und exponentielles Wachstum, vergleichst beide und entscheidest, welches Modell zu einer Situation passt.""")

T('Linear oder exponentiell?', """Ein Auto kostet neu 20 000 €. Händler A sagt: „Es verliert jedes Jahr 10 % des Neupreises.“ Händler B sagt: „Es verliert jedes Jahr 10 % seines aktuellen Werts.“ **Ist das nicht dasselbe?**

[[Klick]]

Im ersten Jahr verliert das Auto bei beiden 2 000 €. Danach nicht mehr: Bei A sind es immer 2 000 €, bei B 10 % von immer weniger.

| Jahre | [[+]] A: jedes Jahr − 2 000 € | [[++]] B: jedes Jahr · 0,9 |
| 0 | 20 000 € | 20 000 € |
| 1 | 18 000 € | 18 000 € |
| 2 | 16 000 € | 16 200 € |
| 3 | 14 000 € | 14 580 € |
| 5 | 10 000 € | 11 810 € |
| 10 | 0 € | 6 974 € |

[[Klick]]

[[Bild ex5-auto]]

> **Linear oder exponentiell**
> Linear: Pro Schritt kommt immer derselbe **Betrag** dazu oder weg. f(x) = k · x + d, der Graph ist eine Gerade.
> Exponentiell: Pro Schritt wird immer mit demselben **Faktor** multipliziert, es kommt also immer derselbe **Prozentsatz** dazu oder weg. f(x) = c · aˣ.

Bei A wird das Auto nach 10 Jahren 0 € wert, danach wäre der Wert sogar negativ. Bei B sinkt der Wert immer weiter, erreicht 0 aber nie.""")

T('Linear oder exponentiell aus dem Text erkennen', """Oft steckt das Modell in einer Formulierung. **Welche dieser Beschreibungen sind linear, welche exponentiell?**

[[Klick]]

| Formulierung | [[+]] Modell |
| „nimmt jährlich um 3 % zu“ | exponentiell, a = 1,03 |
| „nimmt jährlich um 300 zu“ | linear, k = 300 |
| „verdoppelt sich alle 5 Jahre“ | exponentiell |
| „sinkt jährlich um 8 % des Anfangswerts“ | linear |
| „sinkt jährlich auf 92 %“ | exponentiell, a = 0,92 |
| „wächst pro Stunde um ein Drittel“ | exponentiell, a = [[4 | 3]] |

[[Klick]]

> **Signalwörter**
> Prozent vom aktuellen Wert, „verdoppelt sich“, „halbiert sich“: exponentiell.
> Fester Betrag pro Zeiteinheit, Prozent vom Anfangswert: linear.

**Kurz nachgedacht:** Eine Tabelle zeigt die Werte 6; 9; 13,5; 20,25 für x = 0, 1, 2, 3. **Linear oder exponentiell?**

[[Klick]]

Die Differenzen sind 3; 4,5; 6,75, also nicht gleich. Die Quotienten sind immer 1,5. Die Werte gehören zu einer Exponentialfunktion f(x) = 6 · 1,5ˣ.""")

A('Übung 1: Linear oder exponentiell?', ['m4-ex5-tabelle', 'm4-ex5-zuord', 'm4-ex5-erkennen', 'm4-ex5-ebike', 'm4-ex5-folge'])

T('Wer überholt wen?', """Stadt A hat 50 000 Einwohner und wächst jedes Jahr um 1 500 Einwohner. Stadt B hat 40 000 Einwohner und wächst jedes Jahr um 4 %. **Holt Stadt B die Stadt A ein, und wenn ja, wann?**

[[Klick]]

Am Anfang wächst A schneller: 1 500 Einwohner, bei B nur 4 % von 40 000 = 1 600, aber B startet tiefer. Weil B jedes Jahr mit 1,04 multipliziert, wird der jährliche Zuwachs von B immer größer.

| Jahre | [[+]] A: 50 000 + 1 500 · t | [[++]] B: 40 000 · 1,04ᵗ |
| 10 | 65 000 | 59 210 |
| 15 | 72 500 | 72 038 |
| 16 | 74 000 | 74 919 |

[[Klick]]

[[Bild ex5-staedte]]

Die Gleichung 40 000 · 1,04ᵗ = 50 000 + 1 500 · t kann man mit dem Logarithmus allein nicht lösen, weil t einmal in der Hochzahl und einmal als Faktor vorkommt. Hier helfen Technologie oder eine Tabelle: t ≈ 15,3. Nach gut 15 Jahren hat B mehr Einwohner als A.

| Werkzeug | Eingabe |
| GeoGebra CAS | NLöse(40000*1.04^t = 50000 + 1500t, t) |
| TI-Nspire CAS | solve(40000·1.04^t = 50000 + 1500·t, t) |
| Grafik | beide Graphen zeichnen, Schnittpunkt bestimmen |

Die Werkzeuge liefern auch eine negative Lösung t ≈ −22,1. Sie liegt vor dem Beobachtungsbeginn und ist hier ohne Bedeutung.

> **Exponentiell überholt linear**
> Exponentielles Wachstum (a > 1) überholt auf lange Sicht jedes lineare Wachstum, egal wie klein der Prozentsatz und wie groß der Vorsprung ist.""")

T('Welches Modell passt?', """Nach der Einnahme eines Medikaments wird die Menge im Blut stündlich gemessen. **Passt ein lineares oder ein exponentielles Modell besser?**

| t in h | Menge in mg |
| 0 | 200 |
| 1 | 164 |
| 2 | 134 |
| 3 | 110 |
| 4 | 90 |

[[Klick]]

Die Differenzen 36, 30, 24, 20 werden kleiner. Die Quotienten sind ungefähr gleich: 164 : 200 = 0,82, 134 : 164 ≈ 0,82, 110 : 134 ≈ 0,82, 90 : 110 ≈ 0,82. Ein exponentielles Modell passt: M(t) = 200 · 0,82ᵗ.

Ein lineares Modell durch die ersten beiden Messwerte wäre L(t) = 200 − 36 · t. Es liegt schon bei t = 2 daneben (128 statt 134) und wird ab t ≈ 5,6 negativ. Eine negative Menge im Blut gibt es nicht.

[[Bild ex5-messwerte]]

> **Ist ein Modell angemessen?**
> Passen die Werte? Gleiche Differenzen sprechen für linear, gleiche Quotienten für exponentiell.
> Passt das Verhalten auf lange Sicht? Mengen werden nicht negativ, und kein Wachstum geht ewig weiter.
> Jedes Modell gilt nur in einem bestimmten Bereich.""")

A('Übung 2: Vergleichen und bewerten', ['m4-ex5-orte', 'm4-ex5-modell', 'm4-ex5-angemessen', 'm4-ex5-schnitt'])

T('Das Wichtigste auf einen Blick', """[[Bild ex5-auto]]

| Merkmal | linear | exponentiell |
| pro Schritt | + k | · a |
| Gleichung | k · x + d | c · aˣ |
| Tabelle | gleiche Differenzen | gleiche Quotienten |
| Abnahme | erreicht 0 | erreicht 0 nie |

Exponentielles Wachstum überholt auf lange Sicht jedes lineare Wachstum.

| Aufgabe | Vorgehen |
| Wann überholt …? | Gleichung mit Technologie lösen oder Tabelle |
| Modell bewerten | Werte prüfen, Verhalten auf lange Sicht prüfen, Bereich angeben |

**Typische Fehler:** „Um 3 % pro Jahr“ für linear halten. „10 % des Neupreises“ und „10 % des aktuellen Werts“ verwechseln. Ein Modell weit über den Bereich der Daten hinaus verwenden.""")

A('Selbsttest', ['m4-ex5-st-prozent', 'm4-ex5-st-2aus5', 'm4-ex5-st-luecke', 'm4-ex5-st-follower'])

PFADE.append({'id': 'v-m4-ex-linexp', 'm': 4, 'v': 2, 'neu': 'Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Taschengeld-Wette (Animation), Neupreis oder aktueller Wert, Signalwörter, Überholen mit Technologie, Angemessenheit von Modellen.',
              'titel': 'Exponentialfunktionen: Lineares und exponentielles Wachstum vergleichen',
              'beschr': 'Taschengeld-Wette (Animation: jeden Tag 10 € mehr gegen jeden Tag doppelt), gleicher Betrag oder gleicher Prozentsatz, '
                        '„10 % des Neupreises“ gegen „10 % des aktuellen Werts“, Signalwörter, Tabellen prüfen, wann exponentielles Wachstum lineares überholt '
                        '(GeoGebra, TI-Nspire), Angemessenheit eines Modells bewerten (FA 5.6, FA 2.6). Etwa 40 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 15  Winkelfunktionen 1: Bogenmaß, Sinus- und Cosinusfunktion (FA 6.1, 6.2, 6.4, 6.5, Einheitskreis), Johannes 26.12.2026, 18:02
#     („Bogenmaß, ‚normale‘ Sinus- und Cosinusfunktion aus dem Einheitskreis heraus entwickeln (Animation)“). Aufbau wie OneNote
#     M4Normal_Sicherung26 › Trigonometrische Funktionen (13. und 15. Jänner: Bogenmaß α = b : r, Tabelle Grad/Bogenmaß, H = 1 → Einheitskreis,
#     abgerollter Graph, sin(x + π/2) = cos(x)). Eigene Kontexte, Bilder und Zahlen. Wertetabellen (Johannes 27.12., 11:37).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein Riesenrad hat einen Radius von 30 m. Eine Gondel startet rechts auf Höhe der Achse, das Rad dreht sich gegen den Uhrzeigersinn. **Wie hoch über der Achse ist die Gondel nach einer Drehung um 150°?**

[[Bild wf-riesenrad]]

[[Klick]]

Bei 30° hilft das rechtwinkelige Dreieck mit der Speiche als Hypotenuse: h = 30 · sin 30° = 15 m. Nach 150° ist die Gondel auf der anderen Seite, aber genauso hoch wie bei 30°, denn die Speiche schließt dort mit der Achse ebenfalls 30° ein. Also ist die Gondel wieder 15 m über der Achse, und tatsächlich liefert der Taschenrechner 30 · sin 150° = 15.

| Drehwinkel | [[+]] Höhe über der Achse |
| 0° | 0 m |
| 30° | 15 m |
| 90° | 30 m |
| 150° | 15 m |
| 180° | 0 m |
| 270° | −30 m |
| 360° | 0 m |

[[Klick]]

Bei 270° ist die Gondel ganz unten, 30 m unter der Achse. Das schreiben wir als −30 m. Nach 360° beginnt alles von vorne.

In diesem Lernpfad lernst du, was sin und cos für beliebige Winkel bedeuten, wie man Winkel im **Bogenmaß** misst und wie daraus die **Sinusfunktion** und die **Cosinusfunktion** entstehen.""")

T('Sinus und Cosinus am Einheitskreis', """Ein rechtwinkeliges Dreieck hat keinen Winkel von 150°. **Was bedeutet dann sin 150°?**

[[Klick]]

[[Animation einheitskreis]]

Man nimmt einen Kreis mit Radius 1, den **Einheitskreis**. Der Winkel α beginnt immer an der positiven x-Achse und dreht gegen den Uhrzeigersinn. Zu jedem Winkel gehört ein Punkt P am Kreis.

Für Winkel zwischen 0° und 90° gibt es ein rechtwinkeliges Dreieck mit der Hypotenuse 1. Die Gegenkathete von α ist dann sin α, die Ankathete ist cos α. Also ist P = (cos α | sin α). Genau so legt man sin und cos für **jeden** Winkel fest.

> **Sinus und Cosinus am Einheitskreis**
> P = (cos α | sin α)
> Der Cosinus ist die x-Koordinate, der Sinus ist die y-Koordinate des Punktes P am Einheitskreis.

| α | [[+]] cos α | [[++]] sin α |
| 0° | 1 | 0 |
| 90° | 0 | 1 |
| 180° | −1 | 0 |
| 270° | 0 | −1 |
| 360° | 1 | 0 |

[[Klick]]

Das Riesenrad ist ein Einheitskreis, 30-mal vergrößert. Darum gilt h = 30 · sin α für jeden Drehwinkel.

**Kurz nachgedacht:** Ist sin 200° positiv oder negativ?

[[Klick]]

Negativ: Bei 200° liegt P im 3. Quadranten, also unter der x-Achse.""")

T('Das Bogenmaß', """Winkel misst du bisher in Grad. Die Zahl 360 für eine ganze Umdrehung ist aber willkürlich gewählt. **Kann man einen Winkel auch mit einer Länge messen?**

[[Klick]]

[[Animation wfschnur]]

Ein Marienkäfer legt am Kreis Schnurstücke ab, jedes genau so lang wie der Radius. Zu einem Stück gehört der Winkel 1, zu zwei Stücken der Winkel 2 und so weiter. Um den ganzen Kreis passen 6 Stücke und noch ein kleiner Rest: genau 2π ≈ 6,28 Stücke, weil der Umfang 2π · r ist.

[[Bild wf-bogen]]

> **Bogenmaß**
> ~ α = [[b | r]]
> Der Winkel im Bogenmaß gibt an, wie oft der Radius in den Bogen passt: Bogenlänge geteilt durch Radius.
> Am Einheitskreis (r = 1) ist der Winkel im Bogenmaß gleich der Länge des Bogens.
> ~ 360° = 2π

Die Einheit heißt Radiant (rad). Meist lässt man sie weg: Ein Winkel ohne Gradzeichen ist im Bogenmaß gemeint.

**Kurz nachgedacht:** Wie viel Grad ist der Winkel 1 ungefähr?

[[Klick]]

360° : 2π ≈ 57,3°. Der Winkel 1 ist also etwas kleiner als 60°.""")

T('Grad und Bogenmaß umrechnen', """Ein runder Kuchen wird in 6 gleich große Stücke geschnitten. **Wie groß ist der Winkel eines Stücks in Grad und im Bogenmaß?**

[[Klick]]

360° : 6 = 60° und 2π : 6 = [[π | 3]] ≈ 1,05.

Weil 180° dasselbe ist wie π, kannst du jeden Winkel umrechnen:

| Grad | [[+]] Bogenmaß |
| 0° | 0 |
| 30° | [[π | 6]] ≈ 0,52 |
| 45° | [[π | 4]] ≈ 0,79 |
| 60° | [[π | 3]] ≈ 1,05 |
| 90° | [[π | 2]] ≈ 1,57 |
| 180° | π ≈ 3,14 |
| 270° | [[3π | 2]] ≈ 4,71 |
| 360° | 2π ≈ 6,28 |

[[Klick]]

> **Umrechnen**
> ~ Bogenmaß = Grad · [[π | 180°]]
> ~ Grad = Bogenmaß · [[180° | π]]
> In Worten: 180° entsprechen π. Von Grad ins Bogenmaß multipliziert man mit π und dividiert durch 180°, vom Bogenmaß in Grad umgekehrt.

Ein Beispiel in die andere Richtung: 2,5 im Bogenmaß sind 2,5 · [[180° | π]] ≈ 143,2°.

Am Taschenrechner stellst du dafür den Modus ein: DEG für Grad, RAD für Bogenmaß.""")

A('Übung 1: Bogenmaß', ['m4-wf1-tabelle', 'm4-wf1-pizza', 'm4-wf1-rad', 'm4-wf1-zuord', 'm4-wf1-luecke'])

T('Vom Einheitskreis zur Sinusfunktion', """Jetzt misst du den Drehwinkel x im Bogenmaß und trägst die Höhe sin x des Punktes P über x auf. **Welche Kurve entsteht?**

[[Klick]]

[[Animation wfsinus]]

Der Bogen am Kreis (orange) wird auf der x-Achse abgerollt: Zum Winkel x gehört auf der x-Achse die Stelle x, genau so weit vom Ursprung entfernt, wie der Bogen lang ist. Darüber zeichnet man die Höhe sin x. So entsteht die **Sinusfunktion** f(x) = sin(x).

| x | [[+]] sin x |
| 0 | 0 |
| [[π | 6]] ≈ 0,52 | 0,5 |
| [[π | 2]] ≈ 1,57 | 1 |
| [[5π | 6]] ≈ 2,62 | 0,5 |
| π ≈ 3,14 | 0 |
| [[3π | 2]] ≈ 4,71 | −1 |
| 2π ≈ 6,28 | 0 |

[[Klick]]

> **Sinusfunktion**
> ~ f(x) = sin(x)
> Jeder reellen Zahl x (einem Winkel im Bogenmaß) wird die y-Koordinate des zugehörigen Punktes am Einheitskreis zugeordnet.
> Alle Werte liegen zwischen −1 und 1. Im Intervall [0; 2π]: Nullstellen 0, π und 2π, Hochpunkt bei [[π | 2]], Tiefpunkt bei [[3π | 2]].

**Kurz nachgedacht:** Für welche x zwischen 0 und 2π ist sin x negativ?

[[Klick]]

Für π < x < 2π: Dort liegt P unter der x-Achse.""")

T('Die Cosinusfunktion', """Statt der Höhe kannst du auch die x-Koordinate von P auftragen. **Wie sieht der Graph von cos(x) aus, und was hat er mit dem Sinus zu tun?**

[[Klick]]

[[Animation wfcosinus]]

| x | [[+]] cos x |
| 0 | 1 |
| [[π | 2]] ≈ 1,57 | 0 |
| π ≈ 3,14 | −1 |
| [[3π | 2]] ≈ 4,71 | 0 |
| 2π ≈ 6,28 | 1 |

[[Klick]]

Der Graph der Cosinusfunktion hat genau dieselbe Form wie der Graph der Sinusfunktion. Er beginnt nur bei 1 statt bei 0: Der Sinus erreicht den Wert 1 erst bei [[π | 2]], der Cosinus schon bei 0.

[[Bild wf-verschoben]]

> **Cosinus und Sinus**
> ~ cos(x) = sin(x + [[π | 2]])
> Verschiebt man den Graphen der Sinusfunktion um [[π | 2]] nach links, erhält man den Graphen der Cosinusfunktion.

**Kurz nachgedacht:** Wo hat die Cosinusfunktion im Intervall [0; 2π] Nullstellen?

[[Klick]]

Bei [[π | 2]] und bei [[3π | 2]]: Dort liegt P auf der y-Achse, seine x-Koordinate ist 0.""")

T('Periode 2π und Werte mit Technologie', """Das Riesenrad dreht sich weiter, eine zweite Runde, eine dritte Runde. **Was passiert mit der Höhe der Gondel?**

[[Klick]]

[[Bild wf-periode]]

Nach jeder ganzen Umdrehung ist P wieder an derselben Stelle. Darum wiederholen sich alle Werte nach 2π. Sinus und Cosinus sind **periodisch** mit der **Periode** 2π.

> **Periode 2π**
> ~ sin(x + 2π) = sin(x)
> ~ cos(x + 2π) = cos(x)
> Nach einer ganzen Umdrehung, also nach 2π, wiederholen sich alle Werte.

Werte wie sin(2) berechnest du mit Technologie. Wichtig: Es muss im Bogenmaß gerechnet werden.

| Werkzeug | So geht es |
| GeoGebra CAS | sin(2) eingeben, dann ≈ drücken. Ohne Gradzeichen rechnet GeoGebra im Bogenmaß, mit Gradzeichen in Grad. |
| TI-Nspire CAS | Winkel in den Dokument­einstellungen auf Bogenmaß stellen. sin(2) mit ctrl + enter als Dezimalzahl. |
| Taschen­rechner | Modus RAD einstellen. |

Ergebnis: sin(2) ≈ 0,909.

**Typischer Fehler:** Der Rechner steht auf Grad. Dann kommt sin(2°) ≈ 0,035 heraus.""")

A('Übung 2: Sinus und Cosinus', ['m4-wf2-werte', 'm4-wf2-graph', 'm4-wf2-rechner', 'm4-wf2-riesenrad', 'm4-wf2-2aus5'])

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

PFADE.append({'id': 'v-m4-wf-grund', 'm': 4, 'v': 2, 'neu': 'Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Riesenrad, Einheitskreis, Bogenmaß mit Schnurstücken (Animation), Umrechnen in Tabellen, Sinus- und Cosinusfunktion aus dem Einheitskreis abgerollt (Animationen), Periode 2π, Technologie.',
              'titel': 'Winkelfunktionen: Bogenmaß, Sinus- und Cosinusfunktion',
              'beschr': 'Riesenrad und Einheitskreis (sin und cos für jeden Winkel), Bogenmaß als Anzahl der Radien im Bogen (Animation), Grad und Bogenmaß umrechnen, '
                        'Sinus- und Cosinusfunktion aus dem Einheitskreis abgerollt (Animationen), cos(x) = sin(x + π/2), Periode 2π, Werte mit GeoGebra und TI-Nspire '
                        '(FA 6.1, FA 6.2, FA 6.4, FA 6.5). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 16  Winkelfunktionen 2: Allgemeine Sinusfunktion (FA 6.1, 6.2, 6.3), Johannes 26.12.2026, 18:02 („allgemeine Sinusfunktion, Wirkung
#     der Parameter mit Animation (r, ω, T)“). Aufbau wie OneNote M4Normal_Sicherung26 › 15. Jänner („5.6 Allgemeine Sinusfkt.“:
#     f(t) = r · sin(ω · t), Elongation, Amplitude r, Schwingungsdauer T = 2π : ω, ω = Anzahl der Schwingungen in [0; 2π],
#     Physik r · sin(ω · t), Mathematik a · sin(b · x)). Kein Hinweis auf A der Formelsammlung (Johannes 27.12., 11:31). Eigene Kontexte und Zahlen.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein Körper hängt an einer Feder und schwingt auf und ab. Ein Stift am Körper schreibt auf einen Papierstreifen, der gleichmäßig nach links gezogen wird. **Welche Kurve entsteht auf dem Papier?**

[[Klick]]

[[Animation wffeder]]

Es entsteht eine Sinuskurve. Die Auslenkung aus der Ruhelage (Elongation) hängt von der Zeit t ab. Mit r = 2 cm und ω = 2 gilt f(t) = 2 · sin(2t):

| t in s | f(t) in cm |
| 0 | 0 |
| [[π | 4]] ≈ 0,79 | 2 |
| [[π | 2]] ≈ 1,57 | 0 |
| [[3π | 4]] ≈ 2,36 | −2 |
| π ≈ 3,14 | 0 |

Nach π ≈ 3,14 Sekunden ist der Körper wieder in der Ruhelage und bewegt sich nach oben: Eine Schwingung ist fertig, alles beginnt von vorne.

In diesem Lernpfad lernst du die **allgemeine Sinusfunktion** f(t) = r · sin(ω · t) kennen: was r und ω bedeuten, wie lange eine Schwingung dauert und wie man die Parameter aus einem Graphen abliest.""")

T('Die Amplitude r', """Der Körper wird einmal 2 cm und einmal 3 cm weit ausgelenkt, sonst bleibt alles gleich. **Was ändert sich an der Kurve, und was bleibt gleich?**

[[Klick]]

[[Bild wf-amplitude]]

| t | sin(t) | [[+]] 3 · sin(t) |
| 0 | 0 | 0 |
| [[π | 2]] | 1 | 3 |
| π | 0 | 0 |
| [[3π | 2]] | −1 | −3 |
| 2π | 0 | 0 |

[[Klick]]

Jeder Funktionswert wird mit 3 multipliziert. Die Kurve wird höher und tiefer, die Nullstellen und die Dauer einer Schwingung bleiben gleich.

> **Amplitude**
> ~ f(t) = r · sin(t)
> r heißt Amplitude: Das ist der größte Funktionswert, die größte Auslenkung aus der Ruhelage.
> Alle Werte von sin(t) werden mit r multipliziert. Der Graph wird in y-Richtung gestreckt, die Werte liegen zwischen −r und r.

**Kurz nachgedacht:** Wie sieht der Graph von f(t) = 0,5 · sin(t) im Vergleich zu sin(t) aus?

[[Klick]]

Halb so hoch: Die Werte liegen zwischen −0,5 und 0,5, der Graph ist in y-Richtung gestaucht. Nullstellen und Periode bleiben gleich.""")

T('ω und die Periode T', """Vergleiche sin(t) und sin(2t). **Wie viele Schwingungen passen jeweils in das Intervall [0; 2π]?**

[[Klick]]

| t | [[+]] 2t | [[++]] sin(2t) |
| 0 | 0 | 0 |
| [[π | 4]] | [[π | 2]] | 1 |
| [[π | 2]] | π | 0 |
| [[3π | 4]] | [[3π | 2]] | −1 |
| π | 2π | 0 |

[[Klick]]

Bei sin(2t) ist schon bei t = π eine ganze Schwingung fertig. In [0; 2π] passen also zwei Schwingungen, bei sin(t) nur eine.

[[Animation wfparam]]

> **Kreisfrequenz ω und Periode T**
> In f(t) = sin(ω · t) gibt ω an, wie viele Schwingungen im Intervall [0; 2π] liegen.
> Die Dauer einer Schwingung heißt Periode T (Schwingungsdauer). Je größer ω, desto kürzer ist eine Schwingung.
> ~ T = [[2π | ω]]
> ~ ω = [[2π | T]]

ω heißt in der Physik **Kreisfrequenz**. Der Graph von sin(ω · t) ist gegenüber sin(t) in t-Richtung gestaucht (bei ω > 1) oder gestreckt (bei ω < 1).

**Kurz nachgedacht:** Wie lange dauert eine Schwingung bei f(t) = sin(0,5 · t)?

[[Klick]]

T = 2π : 0,5 = 4π ≈ 12,57: Im Intervall [0; 2π] liegt nur eine halbe Schwingung.""")

A('Übung 1: Amplitude, ω und Periode', ['m4-wf3-tabelle', 'm4-wf3-ablesen', 'm4-wf3-periode', 'm4-wf3-zuord', 'm4-wf3-luecke'])

T('Parameter aus dem Graphen ablesen', """Abgebildet ist der Graph einer Funktion f(x) = a · sin(b · x). **Wie groß sind a und b?**

[[Bild wf-ablesen]]

[[Klick]]

| Was ablesen? | [[+]] Ergebnis |
| höchster Funktionswert | a = 1,5 |
| Schwingungen in [0; 2π] | b = 2 |
| Kontrolle über die Periode | Eine Schwingung dauert π, also b = 2π : π = 2 |

[[Klick]]

Also ist f(x) = 1,5 · sin(2x).

In der Physik schreibt man die Zeit t und die Parameter r und ω:

~ f(t) = r · sin(ω · t)

In der Mathematik schreibt man meist x und die Parameter a und b:

~ f(x) = a · sin(b · x)

Gemeint ist dasselbe:

| Bedeutung | Physik | Mathe |
| größter Funktionswert (Amplitude) | r | a |
| Schwingungen in [0; 2π] | ω | b |
| Periode | [[2π | ω]] | [[2π | b]] |

**Kurz nachgedacht:** Ein Graph hat den größten Wert 4, und eine Schwingung dauert 4π. Wie lautet seine Gleichung?

[[Klick]]

a = 4 und b = 2π : 4π = 0,5, also f(x) = 4 · sin(0,5x).""")

T('Netzspannung', """Die Spannung in der Steckdose ändert sich ständig: u(t) = 325 · sin(100π · t), u in Volt, t in Sekunden. **Wie groß ist die höchste Spannung, und wie lange dauert eine Schwingung?**

[[Klick]]

[[Bild wf-netz]]

| Frage | [[+]] Antwort |
| höchste Spannung | Amplitude 325 V |
| Dauer einer Schwingung | T = 2π : 100π = 0,02 s = 20 ms |
| Schwingungen pro Sekunde | 1 : 0,02 = 50 |

[[Klick]]

Die 50 Schwingungen pro Sekunde sind die bekannten 50 Hertz. Die 230 V auf Geräten sind ein Mittelwert (Effektivwert), die höchste Spannung ist 325 V.

Werte berechnest du mit Technologie, wieder im Bogenmaß:

| Werkzeug | So geht es |
| GeoGebra CAS | u(t) := 325 sin(100 π t) definieren, dann u(0.003) eingeben und ≈ drücken |
| TI-Nspire CAS | Winkel auf Bogenmaß. Define u(t)=325·sin(100·π·t), dann u(0.003) mit ctrl + enter |

Nach 3 ms ist u(0,003) = 325 · sin(0,3π) ≈ 262,9 V.

**Kurz nachgedacht:** Wann ist die Spannung zum ersten Mal am höchsten?

[[Klick]]

Nach einer Viertelschwingung: t = 0,02 : 4 = 0,005 s = 5 ms. Probe: 100π · 0,005 = [[π | 2]], sin([[π | 2]]) = 1.""")

A('Übung 2: Ablesen und Kontexte', ['m4-wf4-ab', 'm4-wf4-riesenrad', 'm4-wf4-schaukel', 'm4-wf4-2aus5'])

T('Das Wichtigste auf einen Blick', """[[Bild wf-allg-ueberblick]]

| Parameter | Bedeutung |
| r (a) | Amplitude, größter Funktionswert: Strecken oder Stauchen in y-Richtung |
| ω (b) | Anzahl der Schwingungen in [0; 2π]: Stauchen oder Strecken in t-Richtung |

~ T = [[2π | ω]]
~ ω = [[2π | T]]

| Ablesen | Vorgehen |
| r | höchsten Funktionswert ablesen |
| ω | Schwingungen in [0; 2π] zählen, oder 2π durch die Periode teilen |

**Typische Fehler:** T = 2π · ω statt 2π : ω rechnen. Die Periode mit ω verwechseln. Den Rechner auf Grad lassen.""")

A('Selbsttest', ['m4-wf-st2-ablesen', 'm4-wf-st2-2aus5', 'm4-wf-st2-luecke', 'm4-wf-st2-feder'])

PFADE.append({'id': 'v-m4-wf-allg', 'm': 4, 'v': 2, 'neu': 'Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Federpendel schreibt auf einen Papierstreifen (Animation), Amplitude r, ω und Periode T (Animation mit gefärbten Schwingungen), Parameter ablesen, Physik und Mathematik, Netzspannung.',
              'titel': 'Winkelfunktionen: Allgemeine Sinusfunktion',
              'beschr': 'Federpendel mit Papierstreifen (Animation), Amplitude r, Kreisfrequenz ω als Anzahl der Schwingungen in [0; 2π], Periode T = 2π : ω '
                        '(Animation mit gefärbten Schwingungen), Parameter aus dem Graphen ablesen, r · sin(ω · t) und a · sin(b · x), Netzspannung mit GeoGebra und TI-Nspire '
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
   'Hausübung für etwa eine Woche: zwei leichte Schnittpunkte zum Einstieg, drei klassische Trainingsaufgaben (Serien und Textaufgabe), dann Typ 1 zu Lösungsfällen, Parameter und Parameterform und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m4-pk-lb-schnitt', 'm4-pk-lb-einsetzen', 'm4-pk-lb-k1', 'm4-pk-lb-k2', 'm4-pk-lb-k3', 'm4-pk-lb-2aus5', 'm4-pk-lb-luecke', 'm4-pk-lb-param', 'm4-pk-lb-zuord', 'm4-pk-lb-paramgl', 'm4-pk-lb-t2'])]:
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
        _p['neu'] = 'Fassung 3: Bei „Ident oder parallel?“ beantwortest du zum Schluss die Frage. ' + _p['neu']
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
