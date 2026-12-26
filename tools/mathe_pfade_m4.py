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

# Aufgabenpakete (Hausübung für etwa eine Woche), Regel vom 25.12.: jeder Lernpfad bekommt ein Paket
PKV_M4 = 1
PKNEU_M4 = 'Fassung 1: Hausübung für etwa eine Woche, ein, zwei leichte Aufgaben, dann Typ 1 und Typ 2 auf Maturaniveau.'
for _kurz, _titel, _zus, _ids in [
  ('tupel', 'Vektoren als Zahlentupel',
   'Hausübung für etwa eine Woche: zwei leichte Rechenaufgaben zum Einstieg, dann Typ 1 zum Deuten im Kontext, zu Rechenregeln und mit Parameter und eine Typ-2-Aufgabe auf Maturaniveau.',
   ['m4-pk-vt-rechnen', 'm4-pk-vt-skalar', 'm4-pk-vt-deuten', 'm4-pk-vt-2aus5', 'm4-pk-vt-luecke', 'm4-pk-vt-mischung', 'm4-pk-vt-param', 'm4-pk-vt-t2'])]:
    PAKETE.append({'id': 'pk-m4-' + _kurz, 'm': 4, 'v': PKV_M4, 'neu': PKNEU_M4, 'titel': 'Übung: ' + _titel,
                   'beschr': 'Passt zum Lernpfad „' + _titel + '“. ' + _zus, 'aufgaben': _ids})
