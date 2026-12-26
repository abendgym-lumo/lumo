"""Lernpfade für Mathematik M4 (Vektoren und Geraden in 2D). Wird von tools/mathe_pfade_gen.py importiert.

Auftrag von Johannes (26.12.2026, 08:44): Vektorrechnung nur in 2D (3D erst in M5), angeregt von seinen OneNote-Mitschriften
(nur der Aufbau, eigene Beispiele). Pfad 1 Vektoren als Tupel (Addieren, Subtrahieren, Skalarprodukt), Pfad 2 Punkte und Pfeile,
Pfad 3 Skalarprodukt geometrisch, Orthogonalität, Parallelität, Länge. 09:01: nur der gesamtösterreichische Maturakatalog,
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

| Koordinaten | Name | Beispiel |
| 2 | Zahlenpaar | [[vek 3; −1]] |
| 3 | Zahlentripel | Verkauf am Montag [[vek 40; 15; 12]] |
| n | n-Tupel | Stückzahlen von n Produkten |

Vektoren mit zwei Koordinaten kann man später auch als Punkte und Pfeile in der Ebene deuten.""")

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

~ [[→M]] · [[→P]] = 40 · 2 + 15 · 1 + 12 · 3 = 80 + 15 + 36 = 131

Die Einnahmen am Montag betragen 131 €. Diese Rechnung heißt **Skalarprodukt**, weil eine einzige Zahl herauskommt, ein Skalar.

> **Skalarprodukt**
> Man multipliziert die Koordinaten der Reihe nach und addiert die Produkte:
> ~ [[vek a₁; a₂]] · [[vek b₁; b₂]] = a₁ · b₁ + a₂ · b₂
> Das Ergebnis ist eine Zahl. Bei drei Koordinaten kommt a₃ · b₃ dazu.

**Nicht verwechseln:** Zahl mal Vektor ergibt einen Vektor (Vielfaches), Vektor mal Vektor ergibt eine Zahl (Skalarprodukt). Im Maturakatalog heißt das Skalarprodukt auch **Skalarmultiplikation**.""")

T('Was bedeutet welche Rechnung?', """Mit [[→M]], [[→D]] und [[→P]] kann man vieles rechnen. **Welche Rechnungen haben eine Bedeutung, und kommt ein Vektor oder eine Zahl heraus?**

[[Klick]]

| Rechnung | Ergebnis | Bedeutung |
| [[→M]] + [[→D]] | Vektor | Stück je Sorte an beiden Tagen |
| [[→D]] − [[→M]] | Vektor | Änderung je Sorte vom Montag zum Dienstag |
| [[→M]] · [[→P]] | Zahl: 131 | Einnahmen am Montag in € |
| ([[→M]] + [[→D]]) · [[→P]] | Zahl: 251 | Einnahmen an beiden Tagen in € |
| 1,1 · [[→P]] | Vektor | Preise nach einer Erhöhung um 10 % |
| [[→M]] · [[→D]] | Zahl | keine sinnvolle Bedeutung (Stück mal Stück) |
| [[→M]] + 5 | nicht definiert | Zu einem Vektor kann man keine Zahl addieren. |

Die Einnahmen an beiden Tagen kann man auch einzeln ausrechnen: [[→D]] · [[→P]] = 70 + 20 + 30 = 120, und 131 + 120 = 251.

> **Vektor oder Zahl?**
> Vektor plus oder minus Vektor ergibt einen Vektor. Zahl mal Vektor ergibt einen Vektor. Vektor mal Vektor (Skalarprodukt) ergibt eine Zahl.""")

A('Übung 2: Skalarprodukt und Deuten', ['m4-vt-skalar', 'm4-vt-einnahmen', 'm4-vt-zuord'])

T('Das Wichtigste auf einen Blick', """| Begriff | Bedeutung und Beispiel |
| Vektor | Zahlenliste in fester Reihenfolge, z. B. [[→M]] = [[vek 40; 15; 12]] |
| Koordinaten | die Zahlen im Vektor, a₁, a₂, … |
| Addieren, Subtrahieren | koordinatenweise, z. B. [[→D]] − [[→M]] = [[vek −5; 5; −2]] |
| Vielfaches r · [[→a]] | jede Koordinate mal r, das Ergebnis ist ein Vektor |
| Skalarprodukt [[→a]] · [[→b]] | a₁ · b₁ + a₂ · b₂ + …, das Ergebnis ist eine Zahl |
| im Kontext | Menge mal Preis ergibt Einnahmen, eine Differenz ergibt die Änderung |

**Typische Fehler:** die Reihenfolge der Koordinaten vertauschen; bei [[→D]] − [[→M]] Montag minus Dienstag rechnen; beim Skalarprodukt einen Vektor statt einer Zahl angeben; zu einem Vektor eine Zahl addieren.""")

A('Selbsttest', ['m4-vt-st-2aus5', 'm4-vt-st-luecke', 'm4-vt-st-theater'])

PFADE.append({'id': 'v-m4-tupel', 'm': 4, 'v': 1, 'neu': 'Fassung 1: Pausenbar am Abendgymnasium mit Verkauf am Montag und Dienstag und den Preisen.',
              'titel': 'Vektoren als Zahlentupel',
              'beschr': 'Pausenbar am Abendgymnasium: Vektor als Zahlenliste in fester Reihenfolge, Koordinaten, Addieren und Subtrahieren, Vielfache, '
                        'Skalarprodukt als Menge mal Preis (Kassabon), welche Rechnung was bedeutet und ob ein Vektor oder eine Zahl herauskommt (AG 3.1, AG 3.3). Etwa 40 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 2  Punkte und Pfeile (AG 3.2, AG 3.3)
#    Roter Faden: Orientierungslauf im Park, A = (1 | 2), B = (5 | 4), C = (4 | 7), D = (0 | 5), 1 Kästchen = 100 m.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Beim Orientierungslauf im Park bekommt jede Gruppe einen Plan mit Koordinatengitter. Ein Kästchen entspricht 100 m. Der Eingang O liegt im Ursprung, Posten A bei (1 | 2), Posten B bei (5 | 4). **Wie beschreibt man mit Zahlen, wie man von A nach B kommt?**

[[Klick]]

[[Bild olauf]]

Von A nach B geht es 4 Kästchen nach rechts und 2 nach oben. Diese Verschiebung ist der Vektor [[vek 4; 2]]. Weil er von A nach B führt, schreibt man [[→AB]] = [[vek 4; 2]].

In diesem Lernpfad deutest du Vektoren mit zwei Koordinaten als Punkte und als Pfeile.""")

T('Punkte und Vektoren', """**Was ist der Unterschied zwischen dem Punkt (4 | 2) und dem Vektor [[vek 4; 2]]?**

[[Klick]]

| | Schreibweise | Bedeutung |
| Punkt | A = (1 | 2), waagrecht mit Strich | ein Ort im Plan |
| Vektor | [[vek 4; 2]], senkrecht untereinander | eine Verschiebung: 4 nach rechts, 2 nach oben |

Trotzdem hängen Punkte und Vektoren eng zusammen: Vom Eingang O = (0 | 0) zum Posten A geht es 1 nach rechts und 2 nach oben. Der Pfeil von O zu A hat also dieselben Koordinaten wie der Punkt A.

> **Ortsvektor**
> Der Pfeil vom Ursprung O zu einem Punkt heißt Ortsvektor des Punktes. Er hat dieselben Koordinaten wie der Punkt:
> ~ A = (1 | 2), [[→OA]] = [[vek 1; 2]]
> Darum darf man mit Punkten genauso rechnen wie mit Vektoren.""")

T('Viele Pfeile, ein Vektor', """Eine zweite Gruppe startet woanders im Park. Auch sie geht 4 Kästchen nach rechts und 2 nach oben. **Gehört ihr Weg zum selben Vektor [[vek 4; 2]]?**

[[Klick]]

[[Animation pfeil]]

Ja. Ein Pfeil hat einen Anfangspunkt, den **Schaft**, und einen Endpunkt, die **Spitze**. Wo der Schaft liegt, spielt für den Vektor keine Rolle. Es zählt nur die Verschiebung: wie weit nach rechts oder links und wie weit nach oben oder unten.

> **Pfeil und Vektor**
> Pfeile, die gleich lang und parallel sind und in dieselbe Richtung zeigen, stellen denselben Vektor dar. Ein Vektor hat also unendlich viele Pfeile.""")

T('Spitze minus Schaft', """Posten C liegt bei (4 | 7). **Mit welchem Vektor kommt man von B = (5 | 4) nach C, ohne Kästchen zu zählen?**

[[Klick]]

Man subtrahiert die Koordinaten des Anfangspunkts von denen des Endpunkts:

~ [[→BC]] = C − B = [[vek 4 − 5; 7 − 4]] = [[vek −1; 3]]

Also 1 Kästchen nach links und 3 nach oben. Ein Minus bedeutet nach links oder nach unten.

> **Spitze minus Schaft**
> ~ [[→AB]] = B − A
> Der Vektor von A nach B ist der Endpunkt B minus den Anfangspunkt A.

In die Gegenrichtung, von C nach B, ist es [[→CB]] = B − C = [[vek 1; −3]]. Das ist der **Gegenvektor** von [[→BC]]: gleich lang und parallel, aber entgegengesetzt gerichtet. Man schreibt [[→CB]] = −[[→BC]].""")

A('Übung 1: Vektoren ablesen und berechnen', ['m4-pp-ablesen', 'm4-pp-spitze', 'm4-pp-gegen'])

T('Punkt plus Vektor', """Beim Posten C steht auf einem Zettel: „Geh [[vek 2; −4]] weiter, dort ist das Ziel Z.“ **Wo liegt das Ziel?**

[[Klick]]

Man hängt den Vektor an den Punkt C an und addiert die Koordinaten:

~ Z = C + [[vek 2; −4]] = (4 + 2 | 7 − 4) = (6 | 3)

> **Punkt plus Vektor**
> ~ B = A + [[→AB]]
> Wer vom Punkt A aus den Vektor [[→AB]] geht, landet im Punkt B. Kurz: Spitze = Schaft + Vektor.""")

T('Pfeile aneinanderhängen', """Gruppe 1 läuft von A über B nach C, Gruppe 2 direkt von A nach C. **Haben beide am Ende dieselbe Verschiebung geschafft?**

[[Klick]]

[[Bild olauf-kette]]

~ [[→AB]] + [[→BC]] = [[vek 4; 2]] + [[vek −1; 3]] = [[vek 3; 5]]
~ [[→AC]] = C − A = [[vek 4 − 1; 7 − 2]] = [[vek 3; 5]]

Beide Wege enden in C. Die Summe der beiden Vektoren ist der direkte Vektor von A nach C.

> **Addieren heißt Pfeile aneinanderhängen**
> Der zweite Pfeil beginnt an der Spitze des ersten. Der Summenpfeil führt vom Schaft des ersten zur Spitze des zweiten:
> ~ [[→AB]] + [[→BC]] = [[→AC]]

Wer von A nach B und wieder zurück läuft, steht am Ende wieder in A: [[→AB]] + [[→BA]] = [[vek 0; 0]]. Dieser Vektor heißt **Nullvektor**.""")

T('Parallelogramm ergänzen', """Die Posten A, B und C sollen mit einem vierten Posten D ein Parallelogramm ABCD bilden. **Wo liegt D?**

[[Klick]]

[[Bild parallelogramm]]

Im Parallelogramm sind gegenüberliegende Seiten gleich lang und parallel. Die Pfeile von A nach D und von B nach C stellen also denselben Vektor dar: [[→AD]] = [[→BC]] = [[vek −1; 3]].

~ D = A + [[→BC]] = (1 − 1 | 2 + 3) = (0 | 5)

Probe: [[→DC]] = C − D = [[vek 4; 2]] = [[→AB]].

> **Parallelogramm ABCD ergänzen**
> ~ D = A + [[→BC]]
> Die Eckpunkte A, B, C, D liegen der Reihe nach rundherum, meist gegen den Uhrzeigersinn.""")

A('Übung 2: Punkt plus Vektor, Pfeilketten, Parallelogramm', ['m4-pp-punkt', 'm4-pp-kette', 'm4-pp-parallelogramm'])

T('Das Wichtigste auf einen Blick', """| Begriff | Bedeutung und Beispiel |
| Punkt | ein Ort, z. B. A = (1 | 2) |
| Vektor | eine Verschiebung, z. B. [[vek 4; 2]]: 4 nach rechts, 2 nach oben |
| Ortsvektor | Pfeil vom Ursprung zum Punkt, gleiche Koordinaten wie der Punkt |
| Pfeil | von Schaft (Anfang) zu Spitze (Ende), gleich lange, parallele, gleich gerichtete Pfeile sind derselbe Vektor |
| Spitze minus Schaft | [[→AB]] = B − A |
| Gegenvektor | [[→BA]] = −[[→AB]], beide Vorzeichen wechseln |
| Punkt plus Vektor | B = A + [[→AB]] |
| Pfeile aneinanderhängen | [[→AB]] + [[→BC]] = [[→AC]] |
| Parallelogramm ABCD | D = A + [[→BC]] |

**Typische Fehler:** A − B statt B − A rechnen; die Koordinaten der Spitze statt Spitze minus Schaft angeben; beim Ablesen das Minus für „nach links“ oder „nach unten“ vergessen; beim Parallelogramm den Gegenvektor erwischen.""")

A('Selbsttest', ['m4-pp-st-zuord', 'm4-pp-st-luecke', 'm4-pp-st-olauf'])

PFADE.append({'id': 'v-m4-pfeile', 'm': 4, 'v': 1, 'neu': 'Fassung 1: Orientierungslauf im Park mit den Posten A, B, C und D.',
              'titel': 'Punkte und Pfeile',
              'beschr': 'Orientierungslauf im Park: Punkt und Vektor, Ortsvektor, Pfeil mit Schaft und Spitze (Animation: viele Pfeile, ein Vektor), Spitze minus Schaft, '
                        'Gegenvektor, Punkt plus Vektor, Pfeile aneinanderhängen und Nullvektor, Parallelogramm ergänzen (AG 3.2, AG 3.3). Etwa 40 Minuten.',
              'schritte': _s})

# Aufgabenpakete (Hausübung für etwa eine Woche), Regel vom 25.12.: jeder Lernpfad bekommt ein Paket
PKV_M4 = 1
PKNEU_M4 = 'Fassung 1: Hausübung für etwa eine Woche, ein, zwei leichte Aufgaben, dann Typ 1 und Typ 2 auf Maturaniveau.'
for _kurz, _titel, _zus, _ids in [
  ('tupel', 'Vektoren als Zahlentupel',
   'Hausübung für etwa eine Woche: zwei leichte Rechenaufgaben zum Einstieg, dann Typ 1 zum Deuten im Kontext, zu Rechenregeln und mit Parameter und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m4-pk-vt-rechnen', 'm4-pk-vt-skalar', 'm4-pk-vt-deuten', 'm4-pk-vt-2aus5', 'm4-pk-vt-luecke', 'm4-pk-vt-mischung', 'm4-pk-vt-param', 'm4-pk-vt-t2']),
  ('pfeile', 'Punkte und Pfeile',
   'Hausübung für etwa eine Woche: zwei leichte Rechenaufgaben zum Einstieg, dann Typ 1 mit Pfeilen im Gitter, Parallelogramm und Parameter und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m4-pk-pp-vektor', 'm4-pk-pp-schaft', 'm4-pk-pp-ablesen', 'm4-pk-pp-2aus5', 'm4-pk-pp-luecke', 'm4-pk-pp-zuord', 'm4-pk-pp-param', 'm4-pk-pp-t2'])]:
    PAKETE.append({'id': 'pk-m4-' + _kurz, 'm': 4, 'v': PKV_M4, 'neu': PKNEU_M4, 'titel': 'Übung: ' + _titel,
                   'beschr': 'Passt zum Lernpfad „' + _titel + '“. ' + _zus, 'aufgaben': _ids})
