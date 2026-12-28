"""Lernpfade für Mathematik M2. Wird von tools/mathe_pfade_gen.py importiert.

Auftrag von Johannes (27.12.2026): Konzept M1/M2, „Immer im Hinblick auf die Matura gestalten“, die ersten beiden Semester sind Aufwärmsemester.
Regeln wie in mathe_pfade_m1.py. Textformat wie in mathe_pfade_gen.py.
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
            elif nach in '=·−+±<>≤≥≈⇔' or vor in '·' or tiefe > 0:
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
# 1  Potenzen (AG 2.1, Basis für FA 3 und FA 5)
#    Animation potkette (patch192), Aufgaben mit Hochzahl-Feldern (Zelle '^').
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Nimm ein Blatt Papier und falte es in der Mitte, dann noch einmal und noch einmal. **Wie oft schaffst du es?**

[[Klick]]

Nach ein paar Mal ist Schluss, das Papier wird zu dick. In Gedanken falten wir trotzdem weiter. **Wie viele Lagen wären es nach 10 Mal Falten?** Schätz zuerst.

[[Klick]]

| Falten | [[+]] Rechnung | [[++]] Lagen |
| 1-mal | 2 | 2 |
| 2-mal | 2 · 2 | 4 |
| 3-mal | 2 · 2 · 2 | 8 |
| 10-mal | 2 · 2 · … · 2 | 1 024 |

[[Klick]]

Über tausend Lagen, der Stapel wäre etwa 10 cm dick. Darum klappt es in Wirklichkeit nicht. Damit man nicht zehnmal die 2 schreiben muss, gibt es eine kurze Schreibweise: 2¹⁰.

**Wo kommt das bei der Matura vor?** Terme mit Potenzen gehören zu AG 2.1. Später brauchst du sie für Potenzfunktionen (FA 3) und für Exponentialfunktionen (FA 5), also für Zinsen, Bakterien und radioaktiven Zerfall.""")

T('Was ist eine Potenz?', """> **Potenz**
> ~ a⁴ = a · a · a · a
> a ist die **Basis**, 4 ist die **Hochzahl** (Exponent).
> In Worten: Die Hochzahl sagt, wie oft a als Faktor vorkommt.

**Wie groß ist 2³: 6 oder 8?**

[[Klick]]

2³ = 2 · 2 · 2 = 8. Die Zahl 6 wäre 2 · 3, also 2 + 2 + 2.

[[Klick]]

**Und bei negativen Zahlen?**

| Potenz | [[+]] ausgeschrieben | [[++]] Wert |
| (−2)³ | (−2) · (−2) · (−2) | −8 |
| (−2)² | (−2) · (−2) | 4 |
| −2² | −(2 · 2) | −4 |

[[Klick]]

Gerade Hochzahl: Die Minus heben sich paarweise auf. Ungerade Hochzahl: Ein Minus bleibt übrig. Ohne Klammer gehört das Minus nicht zur Basis.""")

A('Übung 1: Potenzen lesen', ['m2-pt1-werte', 'm2-pt1-schreib', 'm2-pt1-minus'])

T('Multiplizieren', """**Wie schreibt man 2³ · 2² als eine einzige Potenz?**

[[Klick]]

[[Animation potkette]]

~ 2³ · 2² = (2 · 2 · 2) · (2 · 2)
~ = 2⁵

> **Gleiche Basis multiplizieren**
> ~ aᵐ · aⁿ = aᵐ⁺ⁿ
> In Worten: Die Hochzahlen werden addiert, die Basis bleibt gleich.

[[Klick]]

**Geht das auch bei 2³ · 5²?**

[[Klick]]

Nein, die Basis ist verschieden. Hier rechnet man einfach aus: 8 · 25 = 200.

**Und bei a³ + a²?**

[[Klick]]

Auch nicht. Die Regel gilt nur für „mal“. Probe mit a = 2: 8 + 4 = 12, aber 2⁵ = 32.""")

T('Dividieren', """**Was bleibt übrig, wenn man 2⁵ durch 2³ dividiert?**

[[Klick]]

[[Animation potdurch]]

~ [[2⁵ | 2³]] = [[2 · 2 · 2 · 2 · 2 | 2 · 2 · 2]]
~ = 2 · 2
~ = 2²

Drei Faktoren werden gekürzt, zwei bleiben übrig.

> **Gleiche Basis dividieren**
> ~ [[aᵐ | aⁿ]] = aᵐ⁻ⁿ
> In Worten: Hochzahl oben minus Hochzahl unten. Dabei darf a nicht 0 sein.

[[Klick]]

**Was passiert bei a³ : a³ und bei a² : a⁵?** Stell in der Animation zuerst m = 3 und n = 3 ein, dann m = 2 und n = 5. Kürze und schau, was übrig bleibt.""")

T('Hochzahl 0 und negative Hochzahlen', """**Was könnte 10⁰ sein?** Schau dir die Reihe an. In jedem Schritt wird durch 10 dividiert:

| Potenz | [[+]] Wert |
| 10³ | 1 000 |
| 10² | 100 |
| 10¹ | 10 |
| 10⁰ | 1 |
| 10⁻¹ | [[1 | 10]] = 0,1 |
| 10⁻² | [[1 | 100]] = 0,01 |

[[Klick]]

Die Hochzahl zählt die Nullen: 10³ hat drei Nullen, 10⁰ hat keine Null mehr. Darum ist 10⁰ = 1 und nicht 0. Danach geht es mit Brüchen weiter.

**Klappt das auch bei der Basis 2?** Jetzt wird in jedem Schritt durch 2 dividiert:

| Potenz | [[+]] Wert |
| 2² | 4 |
| 2¹ | 2 |
| 2⁰ | 1 |
| 2⁻¹ | [[1 | 2]] |
| 2⁻² | [[1 | 4]] |

[[Klick]]

> **Hochzahl 0 und negative Hochzahlen**
> ~ a⁰ = 1
> ~ a⁻ⁿ = [[1 | aⁿ]]
> In Worten: Das Minus in der Hochzahl heißt „1 durch“. Dabei darf a nicht 0 sein.

[[Klick]]

**Ist 10⁻³ eine negative Zahl?**

[[Klick]]

Nein. 10⁻³ = [[1 | 1 000]] = 0,001. Die Zahl ist klein, aber positiv.

**Und ein Bruch hoch −1?**

[[Klick]]

Zähler und Nenner tauschen: ([[2 | 3]])⁻¹ = [[3 | 2]]. Das ist der Kehrwert.""")

A('Übung 2: Multiplizieren und dividieren', ['m2-pt2-hoch', 'm2-pt2-negativ', 'm2-pt2-reihe', 'm2-pt2-fehler'])

T('Potenz einer Potenz, Produkt und Bruch', """**Was ist (2³)²?**

[[Klick]]

Das Quadrat heißt „zweimal als Faktor“:

[[Animation potpot]]

~ (2³)² = 2³ · 2³
~ = 2⁶

> **Potenz einer Potenz**
> ~ (aᵐ)ⁿ = a[[^m · n]]
> In Worten: Die Hochzahlen werden multipliziert.

[[Klick]]

**Und mit zwei negativen Hochzahlen: (a⁻⁴)⁻³?**

[[Klick]]

~ (a⁻⁴)⁻³ = a[[^(−4) · (−3)]]
~ = a¹²

Minus mal minus ist plus, die Hochzahl wird also wieder positiv. Ist nur eine Hochzahl negativ, bleibt das Minus: (a⁻⁴)³ = a⁻¹².

[[Klick]]

**Und wenn in der Klammer ein Produkt steht, wie bei (3x)²?**

[[Klick]]

[[Animation potprodukt]]

~ (3x)² = 3x · 3x
~ = 9x²

> **Produkt und Bruch**
> ~ (a · b)ⁿ = aⁿ · bⁿ
> ~ ([[a | b]])ⁿ = [[aⁿ | bⁿ]]
> In Worten: Die Hochzahl gilt für jeden Faktor, auch für die Zahl davor.

[[Klick]]

**Achtung bei plus:** (3 + 4)² = 7² = 49, aber 3² + 4² = 25. Bei einer Summe darf man die Hochzahl nicht aufteilen. Wie es dort geht, lernst du bei den binomischen Formeln.""")

T('Bruch mit negativer Hochzahl', """**Was ist ([[2 | 3]])⁻²?** Das Minus heißt „1 durch“.

[[Klick]]

~ ([[2 | 3]])⁻² = 1 : ([[2 | 3]])²
~ = 1 : [[4 | 9]]
~ = [[9 | 4]]

[[Klick]]

**Geht das auch schneller?** [[9 | 4]] ist dasselbe wie ([[3 | 2]])². Man tauscht also Zähler und Nenner, und die Hochzahl wird positiv.

> **Bruch mit negativer Hochzahl**
> ~ ([[a | b]])⁻ⁿ = ([[b | a]])ⁿ
> In Worten: Kehrwert bilden, dann wird die Hochzahl positiv. Dabei dürfen a und b nicht 0 sein.

[[Klick]]

**Und mit einer Variablen: ([[x | 2]])⁻³?**

[[Klick]]

~ ([[x | 2]])⁻³ = ([[2 | x]])³
~ = [[8 | x³]]""")

T('Alles zusammen', """**Vereinfache [[a⁵ · a² | a³]].** Welche Regel kommt zuerst?

[[Klick]]

Zuerst oben zusammenfassen, dann dividieren:

~ [[a⁵ · a² | a³]] = [[a⁷ | a³]]
~ = a⁴

**Und mit negativer Hochzahl: (x²)³ · x⁻⁴?**

[[Klick]]

~ (x²)³ · x⁻⁴ = x⁶ · x⁻⁴
~ = x²

**Mit zwei Variablen: (a² · b⁻¹)³?**

[[Klick]]

Jeder Faktor bekommt die Hochzahl 3:

~ (a² · b⁻¹)³ = a⁶ · b⁻³
~ = [[a⁶ | b³]]

**Tipp:** Bist du unsicher, setz überall a = 2 ein. Links und rechts muss dasselbe herauskommen.""")

A('Übung 3: Regeln verbinden', ['m2-pt3-vorzeichen', 'm2-pt3-geruest', 'm2-pt3-kehrwert', 'm2-pt3-klammer', 'm2-pt3-zuord', 'm2-pt3-bruecke'])

T('Das Wichtigste auf einen Blick', """| Regel | Beispiel |
| aᵐ · aⁿ = aᵐ⁺ⁿ | 2³ · 2² = 2⁵ |
| [[aᵐ | aⁿ]] = aᵐ⁻ⁿ | [[2⁵ | 2³]] = 2² |
| (aᵐ)ⁿ = a[[^m · n]] | (a⁻⁴)⁻³ = a¹² |
| (a · b)ⁿ = aⁿ · bⁿ | (3x)² = 9x² |
| a⁰ = 1 | 5⁰ = 1 |
| a⁻ⁿ = [[1 | aⁿ]] | 2⁻³ = [[1 | 8]] |
| ([[a | b]]⁠)⁻ⁿ = ([[b | a]]⁠)ⁿ | ([[2 | 3]])⁻² = [[9 | 4]] |

**Typische Fehler:** 2³ = 6 rechnen; bei „mal“ die Hochzahlen multiplizieren; bei „plus“ die Hochzahlen addieren; a⁰ = 0 setzen; 2⁻³ für eine negative Zahl halten; bei (3x)² die 3 nicht quadrieren.""")

A('Selbsttest', ['m2-pt-st-regeln', 'm2-pt-st-luecke', 'm2-pt-st-matura', 'm2-pt-st-falten', 'm2-pt-st-wuerfel'])
PFADE.append({'id': 'v-m2-potenzen', 'm': 2, 'v': 2, 'neu': 'Fassung 2: Kästchen-Animationen zum Dividieren, zur Potenz einer Potenz und zu (3x)². Hochzahl 0 und negative Hochzahlen beginnen jetzt mit Zehnerpotenzen. Neu auch (a⁻⁴)⁻³ mit Aufgabe. Neuer Schritt „Bruch mit negativer Hochzahl“ mit Aufgabe. Neu: Potenzen, Rechenregeln mit Animation, Hochzahl 0 und negative Hochzahlen.',
              'titel': 'Potenzen',
              'beschr': 'Potenz als Kurzschreibweise, Rechenregeln entdecken, Hochzahl 0, negative Hochzahlen '
                        '(AG 2.1, Basis für FA 3 und FA 5). Selbsttest mit einer Aufgabe aus dem Aufgabenpool. Etwa 75 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 2  Zehnerpotenzen und Einheiten (AG 2.1, Kontexte im Katalog)
#    Bilder eh-flaeche, eh-wuerfel, mb-gleit, mb-laenge (patch193).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """In den Nachrichten hört man: „Der Staat hat 400 Milliarden Euro Schulden.“ Österreich hat rund 9 Millionen Einwohnerinnen und Einwohner. **Sind das pro Person eher 4 400 €, 44 000 € oder 440 000 €?** Die Zahlen sind gerundet.

[[Klick]]

Mit so vielen Nullen verzählt man sich leicht. Mit Zehnerpotenzen geht es bequem:

| Zahl | als Zehnerpotenz |
| 400 Milliarden | 4 · 10¹¹ |
| 9 Millionen | 9 · 10⁶ |

[[Klick]]

Man dividiert zuerst die Zahlen, dann die Zehnerpotenzen: 4 : 9 ≈ 0,44 und 10¹¹ : 10⁶ = 10⁵. Das sind rund **44 000 €** pro Person.

**Wo kommt das bei der Matura vor?** Sehr große und sehr kleine Zahlen und Einheiten kommen in vielen Textaufgaben vor, etwa bei Molekülen oder Satelliten (AG 2.1). Der Taschenrechner zeigt sie ebenfalls als Zehnerpotenz an.""")

T('Zehnerpotenzen lesen', """**Wie lauten die Hochzahlen?** Die Vorsilben kennst du von Einheiten, etwa Kilo bei Kilogramm.

| Zahl | Name | [[+]] Potenz | [[++]] Vorsilbe |
| 1 mit 12 Nullen | Billion | 10¹² | Tera (T) |
| 1 000 000 000 | Milliarde | 10⁹ | Giga (G) |
| 1 000 000 | Million | 10⁶ | Mega (M) |
| 1 000 | tausend | 10³ | Kilo (k) |
| 100 | hundert | 10² | Hekto (h) |
| 10 | zehn | 10¹ | Deka (da) |
| 1 | eins | 10⁰ | |
| 0,1 | Zehntel | 10⁻¹ | Dezi (d) |
| 0,01 | Hundertstel | 10⁻² | Zenti (c) |
| 0,001 | Tausendstel | 10⁻³ | Milli (m) |
| 0,000001 | Millionstel | 10⁻⁶ | Mikro (μ) |
| 0,000000001 | Milliardstel | 10⁻⁹ | Nano (n) |

**Was fällt dir bei der Hochzahl auf?**

[[Klick]]

Bei großen Zahlen ist sie gleich der Zahl der Nullen. Bei kleinen Zahlen steht ein Minus, und sie sagt, an welcher Stelle nach dem Komma die 1 steht.

Die Vorsilben stehen bei der Matura in der Formelsammlung (Abschnitt 2).

**Achtung bei englischen Texten:** „billion“ heißt auf Deutsch Milliarde, „trillion“ heißt Billion.""")

T('Gleitkommadarstellung', """Das Licht legt in einer Sekunde rund 300 000 000 m zurück. **Wie schreibt man das kürzer?**

[[Klick]]

~ 300 000 000 = 3 · 100 000 000
~ = 3 · 10⁸

[[Klick]]

**Und 45 000?** Schieb das Komma so weit, bis genau eine Ziffer davor steht:

[[Bild gleit-gross]]

Das Komma wandert 4 Stellen nach links, also 45 000 = 4,5 · 10⁴.

[[Klick]]

**Und 0,00032?**

[[Bild gleit-klein]]

Hier wandert es 4 Stellen nach rechts, also 0,00032 = 3,2 · 10⁻⁴.

[[Klick]]

> **Gleitkommadarstellung**
> ~ z = a · 10ᵏ
> Die Hochzahl k ist eine ganze Zahl. Üblich ist die **normalisierte** Form: a hat genau **eine** Ziffer vor dem Komma, und zwar nicht 0.
> Große Zahlen: k ist positiv. Zahlen zwischen 0 und 1: k ist negativ.

**Ist 45 · 10³ auch richtig?**

[[Klick]]

Ja, das ist auch eine Gleitkommadarstellung von 45 000, nur nicht die normalisierte. Theoretisch bist du frei: 45 · 10³ = 4,5 · 10⁴ = 0,45 · 10⁵.""")

A('Übung 1: Zahlen umschreiben', ['m2-zp1-potenz', 'm2-zp1-gleit', 'm2-zp1-zurueck', 'm2-zp1-richtig'])

T('Rechnen mit Zehnerpotenzen', """**Wie viel ist 3 · 10⁴ · 2 · 10⁵?**

[[Klick]]

Ordne: Zahlen zu Zahlen, Potenzen zu Potenzen.

~ (3 · 2) · (10⁴ · 10⁵) = 6 · 10⁹

**Und [[8 · 10⁷ | 2 · 10³]]?**

[[Klick]]

~ [[8 | 2]] · [[10⁷ | 10³]] = 4 · 10⁴

[[Klick]]

**Und 5 · 10³ · 4 · 10²?**

[[Klick]]

~ (5 · 4) · (10³ · 10²) = 20 · 10⁵
~ = 2 · 10 · 10⁵
~ = 2 · 10⁶

Normalisiert steht nur eine Ziffer vor dem Komma. Darum wird aus 20 die Rechnung 2 · 10, und die Hochzahl steigt um 1.

[[Klick]]

> **Mal und durch**
> ~ (a · 10ᵐ) · (b · 10ⁿ) = (a · b) · 10[[^m + n]]
> ~ [[a · 10ᵐ | b · 10ⁿ]] = [[a | b]] · 10[[^m − n]]
> In Worten: Zahlen und Zehnerpotenzen getrennt rechnen. Hochzahlen bei „mal“ addieren, bei „durch“ subtrahieren.

**Beim Addieren** geht das nur mit gleicher Hochzahl: 3 · 10⁵ + 2 · 10⁵ = 5 · 10⁵.""")

T('Milli, Kilo, Mega', """**Wie viele Meter sind 3 km, und wie viele sind 5 mm?**

[[Klick]]

3 km = 3 · 10³ m und 5 mm = 5 · 10⁻³ m. Für die Vorsilbe setzt du die Zehnerpotenz aus der Tabelle ein.

[[Klick]]

**Wie viele Fotos mit 4 MB passen auf einen Stick mit 64 GB?** (MB und GB sind Megabyte und Gigabyte.)

[[Klick]]

~ [[64 · 10⁹ | 4 · 10⁶]] = 16 · 10³
~ = 16 000""")

A('Übung 2: Rechnen und Vorsilben', ['m2-zp2-rechnen', 'm2-zp2-vorsilben', 'm2-zp2-daten', 'm2-zp2-ordnen'])

T('Flächeneinheiten', """Einheiten haben eine Reihenfolge. Bei Längen ist sie so:

[[Bild eh-kette-l]]

Von einer Einheit zur nächsten ist der Faktor 10: 1 m = 10 dm, 1 dm = 10 cm, 1 cm = 10 mm. Zurück dividiert man durch 10.

**Sind dann 1 m² auch 10 dm²?**

[[Klick]]

[[Bild eh-flaeche]]

Nein. In 1 m² passen 10 Reihen mit je 10 Quadraten:

~ 1 m² = 10 dm · 10 dm
~ = 100 dm²

> **Flächeneinheiten**
> Reihenfolge: m², dm², cm², mm². Von einer Einheit zur nächsten ist der Faktor **100**.
> ~ 1 m² = 100 dm² = 10 000 cm²
> Für Grundstücke: 1 Ar = 100 m², 1 Hektar = 10 000 m², 1 km² = 100 Hektar

**Wie viele m² hat ein Acker mit 2,5 Hektar?**

[[Klick]]

2,5 · 10 000 = 25 000 m²""")

T('Raumeinheiten', """**Und wie viele Würfel mit 1 dm Kantenlänge passen in 1 m³?**

[[Klick]]

[[Bild eh-wuerfel]]

10 nebeneinander, 10 hintereinander, 10 übereinander:

~ 1 m³ = 10 · 10 · 10 dm³
~ = 1 000 dm³

> **Raumeinheiten**
> Reihenfolge: m³, dm³, cm³, mm³. Von einer Einheit zur nächsten ist der Faktor **1 000**.
> ~ 1 m³ = 1 000 dm³
> ~ 1 dm³ = 1 000 cm³
> 1 Liter ist genau 1 dm³, 1 Milliliter ist genau 1 cm³.

[[Klick]]

**Ein Haushalt verbraucht 120 m³ Wasser im Jahr. Wie viele Liter sind das?**

[[Klick]]

120 · 1 000 = 120 000 Liter

[[Klick]]

**Überblick:**

[[Bild eh-kette]]""")

A('Übung 3: Flächen und Raum', ['m2-zp3-flaeche', 'm2-zp3-raum', 'm2-zp3-aussagen', 'm2-zp3-regen'])

T('Das Wichtigste auf einen Blick', """| Thema | Merke |
| 10⁶, 10⁹, 10¹² | Million, Milliarde, Billion |
| Gleitkomma | a · 10ᵏ, normalisiert: eine Ziffer vor dem Komma |
| 0,001 | 10⁻³ |
| mal, durch | Zahlen und Potenzen getrennt |
| k, M, G, T | 10³, 10⁶, 10⁹, 10¹² |
| m, μ, n | 10⁻³, 10⁻⁶, 10⁻⁹ |
| 1 m² | 100 dm² = 10 000 cm² |
| 1 m³ | 1 000 dm³ = 1 000 Liter |

**Typische Fehler:** bei 0,00032 nur die Nullen nach dem Komma zählen; bei 45 · 10³ das Komma vergessen; 1 m² mit 100 cm² gleichsetzen; „billion“ mit Billion übersetzen; beim Addieren die Hochzahlen addieren.

**Am Taschenrechner:** Die Anzeige 3.2E−4 heißt 3,2 · 10⁻⁴.""")

A('Selbsttest', ['m2-zp-st-gleit', 'm2-zp-st-luecke', 'm2-zp-st-wasser', 'm2-zp-st-haar', 'm2-zp-st-stausee'])
PFADE.append({'id': 'v-m2-zehner', 'm': 2, 'v': 2, 'neu': 'Fassung 2: Rechenregel mit Buchstaben, alle Zwischenschritte bei 5 · 10³ · 4 · 10², eine Umrechnung mit x, eine Tabelle von Tera bis Nano, normalisierte Gleitkommadarstellung, Einheiten der Reihe nach gezeichnet. Neu: große und kleine Zahlen als Zehnerpotenz, Gleitkommadarstellung, Vorsilben, Flächen- und Raumeinheiten.',
              'titel': 'Zehnerpotenzen und Einheiten',
              'beschr': 'Gleitkommadarstellung, Rechnen mit Zehnerpotenzen, Nano bis Giga, Flächen- und Raumeinheiten '
                        '(AG 2.1 und Kontexte der Matura). Selbsttest mit einer Aufgabe aus dem Aufgabenpool. Etwa 75 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 3  Wurzeln und Hochzahlen als Bruch (kurz; AG 1.2, AG 2.1)
#    Bilder mb-wurzel, mb-wurzel3 (patch193).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein quadratischer Garten ist 64 m² groß. **Wie lang ist eine Seite?**

[[Klick]]

8 m, denn 8 · 8 = 64.

**Und wenn er 50 m² groß ist?** Schätz zuerst.

[[Bild wu-garten]]

[[Klick]]

7 · 7 = 49 ist etwas zu klein, 8 · 8 = 64 viel zu groß. Die Seite ist also ein bisschen länger als 7 m. Die genaue Zahl heißt **Wurzel aus 50**, geschrieben √50.

**Wo kommt das bei der Matura vor?** Wurzeln stehen in vielen Formeln (AG 2.1). In M3 brauchst du sie für quadratische Gleichungen. Terme wie x[[^2/3]] gehören zu AG 1.2.""")

T('Die Quadratwurzel', """> **Quadratwurzel**
> [[Bild mb-wurzel]]
> √A ist die Zahl, die mit sich selbst multipliziert A ergibt.
> ~ √A · √A = A
> √A ist nie negativ, und auch A darf nicht negativ sein.

**Wie viel ist √81, √1, √0,25 und √(x⁴)?**

[[Klick]]

| Wurzel | [[+]] Wert | [[++]] Probe |
| √81 | 9 | 9 · 9 = 81 |
| √1 | 1 | 1 · 1 = 1 |
| √0,25 | 0,5 | 0,5 · 0,5 = 0,25 |
| √(x⁴) | x² | x² · x² = x⁴ |

[[Klick]]

**Und √(−9)? Ist das −3?**

[[Klick]]

Nein, denn (−3) · (−3) = +9. Mit den Zahlen, die du kennst, geht das nicht.

**Ist √25 gleich 5 oder gleich −5?**

[[Klick]]

√25 = 5. Die Wurzel ist immer die positive Zahl. Die Gleichung x² = 25 hat dagegen zwei Lösungen: 5 und −5.""")

T('Rechnen mit Wurzeln', """**Ist √4 · √9 dasselbe wie √36?**

[[Klick]]

2 · 3 = 6 und √36 = 6. Es stimmt.

**Und ist √9 + √16 dasselbe wie √25?**

[[Klick]]

3 + 4 = 7, aber √25 = 5. Bei plus geht es nicht!

> **Rechenregeln für Wurzeln** (a ≥ 0, b > 0)
> ~ √a · √b = √(a · b)
> ~ [[√a | √b]] = √([[a | b]])
> Nur bei mal und durch, nie bei plus und minus.

[[Klick]]

**Das hilft beim Vereinfachen.** Such eine Quadratzahl, die in 12 steckt:

~ √12 = √(4 · 3)
~ = √4 · √3
~ = 2 · √3

**Und √50?**

[[Klick]]

~ √50 = √(25 · 2)
~ = √25 · √2
~ = 5 · √2""")

A('Übung 1: Quadratwurzeln', ['m2-wu1-werte', 'm2-wu1-zwischen', 'm2-wu1-regeln'])

T('Dritte Wurzel und n-te Wurzel', """Ein würfelförmiger Tank fasst 27 m³. **Wie lang ist eine Kante?**

[[Klick]]

3 m, denn 3 · 3 · 3 = 27. Man nennt 3 die **dritte Wurzel** aus 27 und schreibt ³√27 = 3.

> **n-te Wurzel**
> [[Bild mb-wurzel3]]
> ⁿ√a ist die Zahl, die n-mal mit sich selbst multipliziert a ergibt (a ≥ 0).
> Bei der Quadratwurzel lässt man die 2 weg: √a = ²√a.

**Wie viel ist ³√8, ³√1000 und ⁴√16?**

[[Klick]]

| Wurzel | [[+]] Wert | [[++]] Probe |
| ³√8 | 2 | 2 · 2 · 2 = 8 |
| ³√1000 | 10 | 10 · 10 · 10 = 1 000 |
| ⁴√16 | 2 | 2 · 2 · 2 · 2 = 16 |

Wurzelziehen macht das Potenzieren also rückgängig.""")

T('Ein Bruch als Hochzahl', """**Was könnte 9[[^1/2]] sein?** Nimm die Regel „Hochzahlen multiplizieren“:

[[Klick]]

~ (9[[^1/2]])² = 9[[^1/2 · 2]]
~ = 9¹
~ = 9

Die Zahl 9[[^1/2]] ergibt also quadriert 9. Das ist die Wurzel: 9[[^1/2]] = √9 = 3.

[[Klick]]

**Und 8[[^2/3]]?**

[[Klick]]

Der Nenner 3 heißt dritte Wurzel, der Zähler 2 heißt hoch 2:

~ 8[[^2/3]] = (³√8)²
~ = 2²
~ = 4

> **Bruch als Hochzahl** (a > 0)
> ~ a[[^1/n]] = ⁿ√a
> ~ a[[^m/n]] = ⁿ√(aᵐ)
> In Worten: Der Nenner sagt, welche Wurzel. Der Zähler ist die Hochzahl.

[[Klick]]

Alle Rechenregeln für Potenzen gelten weiter:

~ x · x[[^1/2]] = x[[^1 + 1/2]]
~ = x[[^3/2]]""")

A('Übung 2: Wurzel und Potenz', ['m2-wu2-nte', 'm2-wu2-hoch', 'm2-wu2-zuord'])

T('Das Wichtigste auf einen Blick', """| Regel | Beispiel |
| √a · √a = a | √81 = 9 |
| √a · √b = √(a · b) | √4 · √9 = √36 |
| ³√a | ³√27 = 3 |
| a[[^1/n]] = ⁿ√a | 9[[^1/2]] = 3 |
| a[[^m/n]] = ⁿ√(aᵐ) | 8[[^2/3]] = 4 |

**Typische Fehler:** √(9 + 16) = 3 + 4 rechnen; durch 2 dividieren statt die Wurzel ziehen; √25 = −5 schreiben; Zähler und Nenner der Hochzahl verwechseln.

**Am Computer:** In GeoGebra und am TI-Nspire tippst du 8^(2/3). Vergiss die Klammer um den Bruch nicht, sonst wird 8² : 3 gerechnet.""")

A('Selbsttest', ['m2-wu-st-aussagen', 'm2-wu-st-luecke', 'm2-wu-st-matura', 'm2-wu-st-gold', 'm2-wu-st-fall'])
PFADE.append({'id': 'v-m2-wurzeln', 'm': 2, 'v': 2, 'neu': 'Fassung 2: Zeichnung der zwei Gärten, alle Zwischenschritte beim Vereinfachen, Wurzeln aus x⁴ und x⁶. Neu: Quadratwurzel, n-te Wurzel, Hochzahl als Bruch.',
              'titel': 'Wurzeln und Hochzahlen als Bruch',
              'beschr': 'Kurzer Lernpfad: Quadratwurzel, dritte Wurzel, Wurzel als Potenz (AG 1.2, AG 2.1). '
                        'Selbsttest mit Aufgaben aus dem Aufgabenpool. Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 4  Reelle und komplexe Zahlen (AG 1.1)
#    Animation wurzelzoom, Bilder mb-rk, rk-gerade, rk-ebene (patch193).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein Taschenrechner zeigt für √2 die Zahl 1,414213562. **Ist das der genaue Wert?** Schau auf die letzte Ziffer und überleg, was beim Quadrieren herauskommt.

[[Klick]]

Nein. Die letzte Ziffer ist 2, und 2 · 2 = 4. Das Quadrat endet also auf 4 und kann nicht genau 2 sein. Der Taschenrechner hat gerundet.

Was für eine Zahl ist √2 dann? Und gibt es auch √(−1)? Darum geht es hier.

**Wo kommt das bei der Matura vor?** AG 1.1 verlangt, dass du Zahlen den Mengen ℕ, ℤ, ℚ, ℝ und ℂ zuordnen kannst. Dazu gibt es sehr oft eine Typ-1-Aufgabe.""")

T('Zahlen, die kein Bruch sind', """In M1 hast du ℕ, ℤ und ℚ kennengelernt. Kurz zur Erinnerung:

| Menge | Zahlen |
| ℕ | 0, 1, 2, 3, … |
| ℤ | …, −2, −1, 0, 1, 2, … |
| ℚ | alle Brüche ganzer Zahlen |

Rationale Zahlen haben immer eine endliche oder eine periodische Dezimaldarstellung.

**Wo liegt √2?** Probier es mit Zahlen, die immer näher kommen:

[[Klick]]

[[Animation wurzelzoom]]

[[Klick]]

Man kommt beliebig nahe heran, trifft √2 aber nie genau. Die Dezimaldarstellung 1,41421356… endet nie und wird nie periodisch. √2 ist also **keine** rationale Zahl.

> **Irrationale Zahlen**
> Zahlen mit unendlicher, nicht periodischer Dezimaldarstellung heißen **irrational**. Man kann sie nicht als Bruch zweier ganzer Zahlen schreiben.
> Beispiele: √2, √3, √5 und π""")

T('Welche Wurzeln sind irrational?', """**Sind √9, √10 und √0,25 irrational?**

[[Klick]]

| Zahl | [[+]] Wert | [[++]] rational? |
| √9 | 3 | ja |
| √10 | 3,1622… | nein |
| √0,25 | 0,5 | ja |

[[Klick]]

Bei natürlichen Zahlen ist es einfach: Ist die Zahl unter der Wurzel eine **Quadratzahl** (0, 1, 4, 9, 16, 25, …), kommt eine natürliche Zahl heraus. Sonst ist die Wurzel irrational.

**Und −√36?**

[[Klick]]

√36 = 6, also ist −√36 = −6 eine ganze Zahl. Rechne zuerst aus, bevor du zuordnest.

**Und √([[9 | 4]])?**

[[Klick]]

[[3 | 2]] · [[3 | 2]] = [[9 | 4]], also ist die Wurzel gleich [[3 | 2]] und damit rational.""")

T('Die reellen Zahlen', """**Was kommt heraus, wenn man alle rationalen und alle irrationalen Zahlen zusammennimmt?**

[[Klick]]

[[Bild rk-gerade]]

> **Reelle Zahlen ℝ**
> ℝ besteht aus allen rationalen und allen irrationalen Zahlen.
> In Worten: Zu jedem Punkt auf der Zahlengeraden gehört genau eine reelle Zahl. Es gibt keine Lücken.

[[Klick]]

**Liegt 0,333… in ℝ?**

[[Klick]]

Ja. 0,333… = [[1 | 3]] ist rational, und jede rationale Zahl ist auch reell. Reell heißt also nicht „irrational“.""")

A('Übung 1: Rational oder irrational?', ['m2-rk1-erkennen', 'm2-rk1-menge', 'm2-rk1-luecke'])

T('Wozu noch mehr Zahlen?', """Zu jeder Menge gab es eine Gleichung, die sich nicht lösen ließ. Dann hat man neue Zahlen dazugenommen:

| Gleichung | [[+]] Lösung | [[++]] neu |
| x + 5 = 2 | −3 | ℤ |
| 2x = 1 | [[1 | 2]] | ℚ |
| x · x = 2, x > 0 | √2 | ℝ |
| x · x = −1 | ? | ? |

**Kann eine reelle Zahl mit sich selbst multipliziert −1 ergeben?**

[[Klick]]

Nein. Plus mal plus ist plus, und minus mal minus ist auch plus. Ein Quadrat ist in ℝ nie negativ.

[[Klick]]

Man hat darum eine neue Zahl erfunden, die **imaginäre Einheit** i. Für sie gilt:

~ i · i = −1

> **Komplexe Zahlen ℂ**
> Eine komplexe Zahl hat die Form a + b · i, wobei a und b reelle Zahlen sind.
> Beispiele: 3 + 2i, −i, und auch 5 = 5 + 0 · i
> Wurzeln aus negativen Zahlen liegen in ℂ, aber nicht in ℝ.

**Was ist √(−9)?**

[[Klick]]

√(−9) = 3i, denn 3i · 3i = 9 · i · i = −9.""")

T('Alle Zahlenmengen im Überblick', """> **Die Zahlenmengen liegen ineinander**
> [[Bild mb-rk]]
> ~ ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ ⊂ ℂ
> In Worten: Jede Menge ist in der nächsten ganz enthalten.

**In welchen Mengen liegt −4?**

[[Klick]]

In ℤ, ℚ, ℝ und ℂ, aber nicht in ℕ.

**Stimmt „Jede reelle Zahl ist eine rationale Zahl“?**

[[Klick]]

Nein, √2 ist ein Gegenbeispiel. Umgekehrt stimmt es: Jede rationale Zahl ist eine reelle Zahl.

[[Klick]]

**So gehst du bei „2 aus 5“ vor:**

| Schritt | Was? |
| 1 | Zahl ausrechnen, wenn möglich: −√100 = −10 |
| 2 | kleinste Menge suchen: ℤ |
| 3 | Alle Mengen darüber gelten auch: ℚ, ℝ, ℂ |
| 4 | „Jede …“: Such ein Gegenbeispiel. |""")

A('Übung 2: Alle Mengen', ['m2-rk2-wurzeln', 'm2-rk2-kleinste', 'm2-rk2-jede', 'm2-rk2-menge'])

T('Für Interessierte: Wo liegt i?', """Dieser Schritt ist freiwillig. Auf der Zahlengeraden ist kein Platz mehr, denn sie hat keine Lücken. **Wo könnte man i einzeichnen?**

[[Klick]]

Über der Zahlengeraden! Man braucht eine zweite Achse:

[[Bild rk-ebene]]

Waagrecht liegen die reellen Zahlen, senkrecht die Vielfachen von i. Jeder Punkt der Ebene ist eine komplexe Zahl. Der Punkt z ist 3 + 2i.

Gebraucht werden komplexe Zahlen zum Beispiel in der Elektrotechnik, um Wechselstrom zu berechnen.""")

T('Das Wichtigste auf einen Blick', """[[Bild mb-rk]]

| Menge | Kennzeichen |
| ℚ | Bruch; endlich oder periodisch |
| irrational | unendlich, nicht periodisch: √2, π |
| ℝ | alle Punkte der Zahlengeraden |
| ℂ | auch √(−1) = i |

**Typische Fehler:** jede Wurzel für irrational halten; −√100 nicht ausrechnen; glauben, dass reelle Zahlen nicht rational sein können; √(−4) für −2 halten; 0,333… für irrational halten, weil die Zahl nicht endet.""")

A('Selbsttest', ['m2-rk-st-1268', 'm2-rk-st-758', 'm2-rk-st-566', 'm2-rk-st-luecke', 'm2-rk-st-tisch'])
PFADE.append({'id': 'v-m2-reell', 'm': 2, 'v': 1, 'neu': 'Neu: irrationale Zahlen (Animation), reelle Zahlen, Ausblick auf komplexe Zahlen, vier Aufgaben aus dem Aufgabenpool.',
              'titel': 'Reelle und komplexe Zahlen',
              'beschr': 'Irrationale Zahlen, ℝ als lückenlose Zahlengerade, warum es ℂ gibt, Zahlen allen Mengen zuordnen (AG 1.1). '
                        'Selbsttest mit Aufgaben der Matura. Etwa 60 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 5  Klammern, Herausheben und binomische Formeln (AG 1.2, AG 2.1)
#    Animationen binplus, binminus, bindiff, Bilder mb-kk, mb-bplus, mb-bminus, mb-bdiff, bi- (patch194).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein quadratischer Raum ist 10 m lang und 10 m breit. Er wird in beide Richtungen um 3 m größer.

[[Bild bi-raum]]

Jemand sagt: „Dann kommen 3² = 9 Quadratmeter dazu.“ **Stimmt das?**

[[Klick]]

Nein. Der neue Raum hat 13 · 13 = 169 m². Es kommen 69 m² dazu, weil auch zwei lange Streifen dabei sind.

(10 + 3)² ist also nicht 10² + 3². Wie man solche Klammern richtig auflöst, lernst du hier.

**Wo kommt das bei der Matura vor?** AG 1.2 und AG 2.1 verlangen, dass du Terme umformst und gleichwertige Terme erkennst. Du brauchst es auch für quadratische Gleichungen und Funktionen ab M3.""")

T('Klammer mal Klammer', """Aus M1 kennst du: 3 · (x + 4) = 3x + 12. **Und was ist (x + 3) · (x + 2)?** Stell dir ein Rechteck mit diesen beiden Seiten vor.

[[Klick]]

[[Bild bi-zahl]]

Das Rechteck hat vier Teile. Alle vier zusammen ergeben die ganze Fläche:

~ (x + 3) · (x + 2) = x² + 2x + 3x + 6
~ = x² + 5x + 6

[[Klick]]

> **Klammer mal Klammer**
> [[Bild mb-kk]]
> ~ (a + b) · (c + d) = a·c + a·d + b·c + b·d
> In Worten: Jeder Teil der ersten Klammer wird mit jedem Teil der zweiten Klammer multipliziert.""")

T('Mit Minus rechnen', """Das Rechenzeichen gehört zur Zahl dahinter. **Multipliziere (x − 4) · (x + 6) aus.**

[[Klick]]

| Rechnung | [[+]] Ergebnis |
| x · x | x² |
| x · 6 | +6x |
| −4 · x | −4x |
| −4 · 6 | −24 |

[[Klick]]

~ (x − 4) · (x + 6) = x² + 6x − 4x − 24
~ = x² + 2x − 24

[[Klick]]

**Mach die Probe mit x = 10:** Links steht 6 · 16 = 96. Rechts steht 100 + 20 − 24 = 96. ✓

So eine Probe geht schnell und deckt fast jeden Fehler auf.""")

A('Übung 1: Klammern ausmultiplizieren', ['m2-bi1-geruest', 'm2-bi1-serie', 'm2-bi1-fehler'])

T('Eine Klammer zum Quadrat', """Zurück zum Raum. Jetzt mit Buchstaben: Aus der Seite a wird a + b. **Wie groß ist (a + b)²?**

[[Klick]]

[[Animation binplus]]

[[Klick]]

> **Erste binomische Formel**
> [[Bild mb-bplus]]
> ~ (a + b)² = a² + 2ab + b²
> In Worten: Quadrat des Ersten, plus zweimal Erstes mal Zweites, plus Quadrat des Zweiten.

**Berechne (x + 5)².**

[[Klick]]

Hier ist a = x und b = 5:

~ (x + 5)² = x² + 2 · x · 5 + 5²
~ = x² + 10x + 25""")

T('Und mit Minus?', """**Was ist (a − b)²?** Überleg zuerst: Kommt am Ende +b² oder −b² heraus?

[[Klick]]

[[Animation binminus]]

[[Klick]]

> **Zweite binomische Formel**
> [[Bild mb-bminus]]
> ~ (a − b)² = a² − 2ab + b²
> In Worten: Nur der mittlere Teil bekommt ein Minus. Das Quadrat am Ende ist immer positiv.

**Berechne (3x − 2)².**

[[Klick]]

Hier ist a = 3x und b = 2:

~ (3x − 2)² = (3x)² − 2 · 3x · 2 + 2²
~ = 9x² − 12x + 4""")

T('Plus mal Minus', """Ein quadratischer Bauplatz wird auf einer Seite um 2 m länger und auf der anderen um 2 m kürzer. **Bleibt die Fläche gleich?** Probier es mit 10 m.

[[Klick]]

Vorher: 10 · 10 = 100 m². Nachher: 12 · 8 = 96 m². Es sind 4 m² weniger, also 2².

[[Klick]]

[[Animation bindiff]]

[[Klick]]

> **Dritte binomische Formel**
> [[Bild mb-bdiff]]
> ~ (a + b) · (a − b) = a² − b²
> In Worten: Summe mal Differenz ist die Differenz der Quadrate. Der mittlere Teil fällt weg.

**Damit rechnest du ohne Taschenrechner:**

| Rechnung | [[+]] Trick | [[++]] Ergebnis |
| 98 · 102 | 100² − 2² | 9 996 |
| 51² | 50² + 2 · 50 + 1 | 2 601 |
| 29² | 30² − 2 · 30 + 1 | 841 |""")

A('Übung 2: Binomische Formeln', ['m2-bi2-geruest', 'm2-bi2-serie', 'm2-bi2-kopf', 'm2-bi2-2aus5'])

T('Zurück: Herausheben', """Bis jetzt wurden Klammern aufgelöst. **Geht es auch umgekehrt?** Mach aus 6x + 15 ein Produkt.

[[Klick]]

Such eine Zahl, die in beiden Teilen steckt. 6x = 3 · 2x und 15 = 3 · 5:

~ 6x + 15 = 3 · (2x + 5)

> **Herausheben**
> ~ a · b + a · c = a · (b + c)
> In Worten: Was in jedem Teil als Faktor steckt, kommt vor die Klammer.

[[Klick]]

| Term | [[+]] gemeinsam | [[++]] Produkt |
| 8x − 12 | 4 | 4 · (2x − 3) |
| x² + 7x | x | x · (x + 7) |
| 5x + 5 | 5 | 5 · (x + 1) |

[[Klick]]

Schau auf die letzte Zeile: In der Klammer bleibt eine **1** stehen, denn 5 · 1 = 5.

**Wozu ist das gut?** Mit einem Produkt kann man kürzen:

~ [[6x + 15 | 3]] = [[3 · (2x + 5) | 3]] = 2x + 5

**Darf man bei [[6x + 15 | 3]] nur die 6 durch 3 kürzen?**

[[Klick]]

Nein. Aus einer Summe darf man nicht einfach kürzen. Es müssen beide Teile dividiert werden: 2x + 5, nicht 2x + 15.""")

T('Zurück mit den binomischen Formeln', """**Welche Klammer steckt in x² + 6x + 9?**

[[Klick]]

| Frage | [[+]] Antwort |
| Was ist a? | √(x²) = x |
| Was ist b? | √9 = 3 |
| Passt die Mitte? | 2 · x · 3 = 6x ✓ |

[[Klick]]

~ x² + 6x + 9 = (x + 3)²

**Und x² − 49?**

[[Klick]]

Es gibt keine Mitte, und zwischen den Quadraten steht ein Minus. Das ist die dritte Formel:

~ x² − 49 = (x + 7) · (x − 7)

**Und x² + 49?**

[[Klick]]

Dafür gibt es in ℝ keine Zerlegung. Die dritte Formel braucht das Minus.

**Und x² + 8x + 25?**

[[Klick]]

a = x und b = 5, die Mitte wäre 2 · x · 5 = 10x. Das passt nicht, also ist es kein vollständiges Quadrat. Prüf immer die Mitte.""")

A('Übung 3: Zurück zum Produkt', ['m2-bi3-heraus', 'm2-bi3-binom', 'm2-bi3-kuerzen', 'm2-bi3-zuord'])

T('Das Wichtigste auf einen Blick', """[[Bild mb-bplus]]

| Name | Formel |
| Klammer mal Klammer | jeder Teil mal jeder Teil |
| 1. Formel | (a + b)² = a² + 2ab + b² |
| 2. Formel | (a − b)² = a² − 2ab + b² |
| 3. Formel | (a + b)(a − b) = a² − b² |
| Herausheben | a·b + a·c = a · (b + c) |

**Probe:** Setz in beide Terme eine Zahl ein, zum Beispiel 10. Sind die Werte verschieden, steckt ein Fehler drin.

**Typische Fehler:** (a + b)² = a² + b² schreiben und die Mitte vergessen; bei (a − b)² am Ende −b² schreiben; bei (3x)² nur das x quadrieren; aus einer Summe kürzen; beim Herausheben die 1 vergessen.""")

A('Selbsttest', ['m2-bi-st-2aus5', 'm2-bi-st-luecke', 'm2-bi-st-614', 'm2-bi-st-becken', 'm2-bi-st-platz'])
PFADE.append({'id': 'v-m2-binome', 'm': 2, 'v': 1, 'neu': 'Neu: die drei binomischen Formeln als Flächen (Animationen), Herausheben, Kopfrechentricks, eine Aufgabe aus dem Aufgabenpool.',
              'titel': 'Klammern und binomische Formeln',
              'beschr': 'Klammer mal Klammer, die drei binomischen Formeln aus Flächenbildern, Herausheben, zurück zum Produkt (AG 1.2, AG 2.1). '
                        'Auch ohne Taschenrechner. Selbsttest auf Maturaniveau. Etwa 90 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 6  Formeln umformen und deuten (AG 2.1, Basis für FA 1.2 und FA 1.8)
#    Animation formelfaktor, Bilder fo-kette, fo-kette2, fo-pizza, fo-sat (patch195).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """In einer Pizzeria gibt es zwei Größen:

[[Bild fo-pizza]]

Doppelter Durchmesser, doppelter Preis. **Ist das fair, oder ist eine der beiden ein besseres Angebot?**

[[Klick]]

Die große ist viel besser. Sie hat nicht doppelt so viel Fläche, sondern **viermal** so viel. Das sieht man an der Formel A = r² · π, ganz ohne auszurechnen.

In diesem Lernpfad lernst du zwei Dinge: Formeln so umformen, dass die gesuchte Größe allein steht, und aus einer Formel ablesen, was passiert, wenn sich eine Größe ändert.

**Wo kommt das bei der Matura vor?** AG 2.1 verlangt, dass du Formeln umformst und im Kontext deutest. Umformen brauchst du in fast jeder Typ-2-Aufgabe.""")

T('Buchstaben wie Zahlen behandeln', """Für den Weg gilt s = v · t. **Wie bekommst du die Zeit t?** Schau zuerst, was du mit Zahlen machen würdest.

[[Klick]]

| | mit Zahlen | mit Buchstaben |
| Gleichung | 150 = 50 · t | s = v · t |
| dividieren | durch 50 | durch v |
| Ergebnis | t = [[150 | 50]] | t = [[s | v]] |

[[Klick]]

Es ist derselbe Weg. Mit dem Strich schreibt man:

~ s = v · t | : v
~ [[s | v]] = t

> **Formeln umformen**
> Behandle die gesuchte Größe wie x und alle anderen Buchstaben wie Zahlen.
> Auf beiden Seiten machst du immer dasselbe. Durch einen Buchstaben darfst du nur dividieren, wenn er nicht 0 ist.""")

T('Mehrere Schritte', """Ein Mietauto kostet eine Grundgebühr G und p Euro pro Kilometer. Für n Kilometer zahlt man K = p · n + G. **Wie viele Kilometer kann man um K Euro fahren?** Womit fängst du an?

[[Klick]]

Schau, was mit n der Reihe nach passiert, und geh dann rückwärts:

[[Bild fo-kette2]]

[[Klick]]

~ K = p · n + G | − G
~ K − G = p · n | : p
~ [[K − G | p]] = n

[[Klick]]

**Probe mit Zahlen:** Grundgebühr 40 €, 0,50 € pro km, bezahlt wurden 90 €.

~ n = [[90 − 40 | 0,50]] = 100

Der ganze Unterschied K − G steht über dem Bruchstrich. **Warum ist [[K | p]] − G falsch?**

[[Klick]]

Mit Zahlen: 90 : 0,50 − 40 = 140. Dabei würde man die Grundgebühr in Euro von Kilometern abziehen. Das passt nicht zusammen.""")

A('Übung 1: Nach einer Größe umformen', ['m2-fo1-geruest', 'm2-fo1-terme', 'm2-fo1-zuord', 'm2-fo1-trapez'])

T('Die gesuchte Größe steht im Nenner', """Für die Geschwindigkeit gilt v = [[s | t]]. **Wie kommst du an t heran, wenn es unter dem Bruchstrich steht?**

[[Klick]]

Hol t zuerst aus dem Nenner. Dazu multiplizierst du mit t:

~ v = [[s | t]] | · t
~ v · t = s | : v
~ t = [[s | v]]

[[Klick]]

> **Größe im Nenner**
> Zuerst mit dem Nenner multiplizieren, dann dividieren.
> ~ a = [[b | c]] ⇔ c = [[b | a]]

**Die Dichte ist ϱ = [[m | V]]. Wie groß ist das Volumen V?**

[[Klick]]

~ ϱ = [[m | V]] | · V
~ ϱ · V = m | : ϱ
~ V = [[m | ϱ]]

**Probe:** 1 000 kg Holz mit 500 kg pro m³ sind 1 000 : 500 = 2 m³.""")

T('Quadrat und Wurzel', """Eine runde Tischplatte soll die Fläche A haben. **Welchen Radius braucht sie?** Es gilt A = r² · π.

[[Klick]]

Geh wieder rückwärts:

[[Bild fo-kette]]

[[Klick]]

~ A = r² · π | : π
~ [[A | π]] = r² | √
~ √([[A | π]]) = r

Eigentlich gibt es zwei Lösungen, plus und minus. Ein Radius ist aber nie negativ, darum nehmen wir nur die positive.

[[Klick]]

**Und wenn eine Wurzel da steht?** Dann wird quadriert. Ein Stein fällt aus der Höhe h in der Zeit t = √([[h | 5]]):

[[Klick]]

~ t = √([[h | 5]]) | ²
~ t² = [[h | 5]] | · 5
~ 5 · t² = h

> **Quadrat und Wurzel**
> Ein Quadrat löst man mit der Wurzel auf, eine Wurzel mit dem Quadrat.
> Davor muss das Quadrat oder die Wurzel **allein** auf einer Seite stehen.

**Beispiel zu diesem letzten Satz:** Bei E = [[m · v² | 2]] multiplizierst du zuerst mit 2 und dividierst durch m. Erst dann kommt die Wurzel: v = √([[2 · E | m]]).""")

A('Übung 2: Nenner, Quadrat und Wurzel', ['m2-fo2-nenner', 'm2-fo2-quadrat', 'm2-fo2-reihe', 'm2-fo2-2aus5'])

T('Was passiert, wenn …?', """Zurück zur Pizza. **Was passiert mit der Fläche, wenn der Radius verdoppelt wird?** Schätze auch für die anderen Formeln und probier es dann aus.

[[Klick]]

[[Animation formelfaktor]]

[[Klick]]

So rechnet man es allgemein. Statt r setzt man 2r ein:

~ neue Fläche = (2r)² · π = 4 · r² · π

Die Klammer ist wichtig, denn auch die 2 wird quadriert.""")

T('Aus der Formel ablesen', """> **Eine Größe wird verdoppelt, alles andere bleibt gleich**
> | So steht sie da | [[+]] Ergebnis |
> | als Faktor: s = v · t | verdoppelt |
> | im Quadrat: A = r² · π | mal 2² = 4 |
> | hoch 3: V = a³ | mal 2³ = 8 |
> | im Nenner: t = [[s | v]] | halbiert |

**Und wenn man verdreifacht?**

[[Klick]]

Dann nimmt man 3 statt 2: mal 3, mal 9, mal 27, ein Drittel.

[[Klick]]

**Vorsicht Falle:** Das Mietauto kostet K = 0,5 · n + 40. Verdoppeln sich die Kosten, wenn man doppelt so weit fährt?

[[Klick]]

| n | [[+]] K |
| 100 km | 90 € |
| 200 km | 140 € |

Nein. Die Grundgebühr zahlt man nur einmal. Die Regel gilt nur bei Produkten und Brüchen, nicht bei einer Summe.""")

T('Zwei Größen ändern sich', """Für ein Rechteck gilt A = a · b. **Die Seite a wird verdoppelt und b halbiert. Was passiert mit der Fläche?**

[[Klick]]

~ neue Fläche = 2a · [[b | 2]] = a · b

Sie bleibt gleich.

**Bei der Bewegungsenergie gilt E = [[m · v² | 2]]. Ein Lkw hat die zehnfache Masse eines Autos, fährt aber nur halb so schnell. Wie viel Mal so groß ist seine Energie?**

[[Klick]]

Schreib die Faktoren in die Formel: 10 für die Masse und ([[1 | 2]])² für die Geschwindigkeit.

~ 10 · [[1 | 4]] = 2,5

Die Energie des Lkw ist 2,5-mal so groß.""")

A('Übung 3: Formeln deuten', ['m2-fo3-faktor', 'm2-fo3-luecke', 'm2-fo3-pizza', 'm2-fo3-lkw'])

T('Das Wichtigste auf einen Blick', """[[Bild fo-kette]]

| Die Größe steht … | So wird sie frei |
| als Faktor | dividieren |
| in einer Summe | subtrahieren |
| im Nenner | zuerst mal Nenner |
| im Quadrat | Wurzel, ganz zum Schluss |
| unter der Wurzel | quadrieren |

**Verdoppeln:** Faktor bleibt mal 2, im Quadrat mal 4, hoch 3 mal 8, im Nenner die Hälfte.

**Typische Fehler:** nur einen Teil dividieren; die Wurzel ziehen, bevor r² allein steht; bei (2r)² die 2 nicht quadrieren; bei einer Formel mit Plus die Verdoppelungsregel verwenden.

**Tipp:** Setz Zahlen ein und mach die Probe. So findest du fast jeden Umformungsfehler.""")

A('Selbsttest', ['m2-fo-st-2aus5', 'm2-fo-st-luecke', 'm2-fo-st-kegel', 'm2-fo-st-satellit', 'm2-fo-st-strom'])
PFADE.append({'id': 'v-m2-formeln', 'm': 2, 'v': 2, 'neu': 'Fassung 2: Zeichnung zur Trapezformel. Neu: Umformen Schritt für Schritt, Was passiert beim Verdoppeln (Animation), eine Aufgabe nach dem Aufgabenpool (Satelliten).',
              'titel': 'Formeln umformen und deuten',
              'beschr': 'Nach jeder Größe umformen, auch aus Nenner, Quadrat und Wurzel. Ablesen, was passiert, wenn sich eine Größe verdoppelt (AG 2.1). '
                        'Selbsttest auf Maturaniveau. Etwa 90 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 7  Lineare Ungleichungen und Intervalle (AG 2.4)
#    Animationen unglprobe, unglmal, Bilder mb-intervall, un- (patch196).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein Lift trägt höchstens 450 kg. Du wiegst 80 kg, und jede Kiste wiegt 30 kg. **Wie viele Kisten darfst du auf einmal mitnehmen?**

[[Klick]]

Für die Kisten bleiben 450 − 80 = 370 kg. Und 370 : 30 = 12,33…

Du darfst also höchstens **12** Kisten mitnehmen. Gerundet wird hier nicht nach der üblichen Regel: Auch bei 12,9 wären es nur 12.

[[Klick]]

Erlaubt sind auch 3 oder 7 Kisten. Es gibt nicht nur eine Lösung, sondern viele. Darum steht hier keine Gleichung, sondern eine **Ungleichung**:

~ 80 + 30 · x ≤ 450

**Wo kommt das bei der Matura vor?** Zu AG 2.4 gibt es Typ-1-Aufgaben: Ungleichungen aufstellen, lösen, als Intervall angeben und im Kontext deuten.""")

T('Höchstens, mindestens, mehr als', """**Wie schreibt man „höchstens 450“?** Darf es auch genau 450 sein?

[[Klick]]

Ja. Höchstens heißt: 450 oder weniger, also ≤.

| Text | [[+]] Zeichen |
| weniger als 5 | x < 5 |
| höchstens 5 | x ≤ 5 |
| mehr als 5 | x > 5 |
| mindestens 5 | x ≥ 5 |

[[Klick]]

> **Ungleichheitszeichen**
> < und > heißen kleiner und größer. Bei ≤ und ≥ gehört die Grenze dazu.
> „Höchstens“ heißt ≤ und „mindestens“ heißt ≥.

**Achtung:** „Mindestens“ klingt nach „wenig“, bedeutet aber „so viel oder mehr“.""")

T('Vom Text zur Ungleichung', """Ein Saal kostet 300 € Miete. Karten werden um 12 € verkauft. Der Veranstalter will **mindestens** 1 500 € Gewinn machen. **Welche Ungleichung passt?**

[[Klick]]

| Teil des Satzes | [[+]] Term |
| Einnahmen bei x Karten | 12 · x |
| Gewinn | 12 · x − 300 |
| mindestens 1 500 | ≥ 1 500 |

[[Klick]]

~ 12 · x − 300 ≥ 1 500

**Und dieser Satz? „In der Gruppe sind mindestens doppelt so viele Kinder (K) wie Erwachsene (E).“**

[[Klick]]

Nimm ein Beispiel: Bei 5 Erwachsenen sind es 10 Kinder oder mehr. Also:

~ K ≥ 2 · E

Der Faktor 2 steht bei der **kleineren** Gruppe. Wer K und E vertauscht, sieht es am Beispiel sofort.""")

A('Übung 1: Ungleichungen aufstellen', ['m2-un1-zeichen', 'm2-un1-luecke', 'm2-un1-konto', 'm2-un1-verhaeltnis'])

T('Welche Zahlen lösen die Ungleichung?', """**Für welche Zahlen x stimmt 2x + 3 < 11?** Probier es aus.

[[Klick]]

[[Animation unglprobe]]

[[Klick]]

Alle Zahlen kleiner als 4 sind Lösungen, auch 3,9 und −100. Rechnen kann man wie bei einer Gleichung:

~ 2x + 3 < 11 | − 3
~ 2x < 8 | : 2
~ x < 4

**Gehört 4 selbst dazu?**

[[Klick]]

Nein, denn 2 · 4 + 3 = 11, und 11 ist nicht kleiner als 11. Bei ≤ würde 4 dazugehören.""")

T('Eine Rechnung ist gefährlich', """2 < 5 stimmt. **Bleibt das Zeichen richtig, wenn man auf beiden Seiten dasselbe rechnet?** Überleg zuerst und probier dann alle Knöpfe.

[[Klick]]

[[Animation unglmal]]

[[Klick]]

Bei einer negativen Zahl tauschen die beiden die Plätze: −2 > −5.

> **Das Zeichen umdrehen**
> Multipliziert oder dividiert man eine Ungleichung mit einer **negativen** Zahl, dreht sich das Zeichen um. Aus < wird >, aus ≤ wird ≥.
> Beim Addieren und Subtrahieren bleibt es immer gleich.

**Löse −3x + 5 ≤ 17.**

[[Klick]]

~ −3x + 5 ≤ 17 | − 5
~ −3x ≤ 12 | : (−3)
~ x ≥ −4

**Probe mit x = 0:** 5 ≤ 17 stimmt, und 0 ≥ −4 stimmt auch. ✓

**Dreht sich das Zeichen bei 3x < −12 auch um?**

[[Klick]]

Nein. Dividiert wird durch 3, und 3 ist positiv: x < −4. Es kommt nur auf die Zahl an, **durch die** man dividiert.""")

A('Übung 2: Ungleichungen lösen', ['m2-un2-geruest', 'm2-un2-drehen', 'm2-un2-serie', 'm2-un2-2aus5'])

T('Zahlengerade und Intervall', """**Wie zeichnet man x > 2 und x ≤ 3?**

[[Klick]]

[[Bild un-groesser]]

Der Punkt bei 2 ist leer, denn 2 gehört nicht dazu.

[[Bild un-kleinergl]]

Der Punkt bei 3 ist voll, denn 3 gehört dazu.

[[Klick]]

> **Intervalle**
> [[Bild mb-intervall]]
> Eckige Klammer: Die Grenze gehört dazu. Runde Klammer: Die Grenze gehört nicht dazu.
> Bei ∞ und −∞ steht immer eine runde Klammer.

| Ungleichung | [[+]] Intervall |
| x > 2 | (2; ∞) |
| x ≤ 3 | (−∞; 3] |
| −1 ≤ x < 6 | [−1; 6) |

Links steht immer die kleinere Zahl.""")

T('Zwei Ungleichungen gleichzeitig', """**Welche Zahlen erfüllen x > −2 und zugleich x ≤ 3?**

[[Klick]]

[[Bild un-zwei]]

Lösung ist nur, was in **beiden** Bereichen liegt. Das ist das Intervall (−2; 3].

**Wie viele ganze Zahlen sind das?**

[[Klick]]

−1, 0, 1, 2, 3, also fünf. −2 gehört nicht dazu.

**Und welche Zahlen erfüllen x > 5 und zugleich x < 1?**

[[Klick]]

Keine. Die beiden Bereiche haben nichts gemeinsam.""")

A('Übung 3: Intervalle', ['m2-un3-lesen', 'm2-un3-zuord', 'm2-un3-beide', 'm2-un3-luecke'])

T('Tarife vergleichen', """Ein Fitnessstudio bietet zwei Tarife an:

| | Beitrag im Monat | pro Besuch |
| Tarif A | 20 € | 5 € |
| Tarif B | 44 € | 2 € |

**Ab wie vielen Besuchen ist B günstiger?** Stell eine Ungleichung für x Besuche auf.

[[Klick]]

B ist günstiger heißt: Die Kosten von B sind **kleiner** als die von A.

~ 44 + 2x < 20 + 5x | − 2x
~ 44 < 20 + 3x | − 20
~ 24 < 3x | : 3
~ 8 < x

[[Klick]]

8 < x heißt dasselbe wie x > 8. **Schreib eine Antwort in Worten:**

[[Klick]]

„Wenn man mehr als 8-mal im Monat hingeht, ist Tarif B günstiger.“ Bei genau 8 Besuchen kosten beide 60 €.

[[Klick]]

**So eine Antwort will die Matura sehen.** Nur x > 8 reicht nicht, wenn im Text „im Kontext interpretieren“ steht. Es müssen die Größe, die Zahl und die Einheit vorkommen.""")

T('Das Wichtigste auf einen Blick', """[[Bild mb-intervall]]

| Wort | Zeichen |
| höchstens | ≤ |
| mindestens | ≥ |
| weniger als | < |
| mehr als | > |

**Lösen:** wie eine Gleichung. Beim Multiplizieren oder Dividieren mit einer negativen Zahl dreht sich das Zeichen um.

**Probe:** Setz eine Zahl aus der Lösung ein und eine, die nicht dazugehört.

**Typische Fehler:** „mindestens“ mit ≤ übersetzen; das Zeichen nicht umdrehen; das Zeichen wegen einer negativen Zahl auf der anderen Seite umdrehen; [ und ( verwechseln; die Antwort im Kontext vergessen.""")

A('Selbsttest', ['m2-un-st-delegation', 'm2-un-st-luecke', 'm2-un-st-beide', 'm2-un-st-gas', 'm2-un-st-umzug'])
PFADE.append({'id': 'v-m2-ungleichungen', 'm': 2, 'v': 1, 'neu': 'Neu: Lift und Kisten, Lösungen ausprobieren und Zeichen umdrehen (Animationen), Intervalle, drei Aufgaben aus dem Aufgabenpool.',
              'titel': 'Ungleichungen und Intervalle',
              'beschr': 'Aufstellen mit mindestens und höchstens, lösen, Zeichen umdrehen, Zahlengerade und Intervall, Antwort im Kontext (AG 2.4). '
                        'Selbsttest mit Aufgaben der Matura. Etwa 90 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 8  Satz des Pythagoras (Basis für AG 3 und AG 4)
#    Animationen pythwinkel, pythbeweis, Bilder mb-pyth, mb-pydiag, py- (patch197).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Du willst durch einen Park von einer Ecke zur gegenüberliegenden. Außen herum sind es 40 m und 30 m.

[[Bild py-park]]

**Wie viele Meter sparst du mit der Abkürzung quer durch?** Schätz zuerst.

[[Klick]]

Die Abkürzung ist 50 m lang, außen herum sind es 70 m. Du sparst 20 m. Wie man auf die 50 kommt, sagt der **Satz des Pythagoras**.

**Wo kommt das bei der Matura vor?** Er steckt in vielen Themen: Länge von Vektoren (AG 3), Sinus und Cosinus (AG 4), Abstände von Punkten. Du bekommst ihn dort nicht erklärt, sondern musst ihn einfach können.""")

T('Drei Quadrate', """Im rechtwinkeligen Dreieck haben die Seiten Namen:

[[Bild gm-kath]]

Die **Hypotenuse** liegt gegenüber dem rechten Winkel und ist immer die längste Seite. Die beiden anderen sind die **Katheten**.

**Was passiert, wenn man an jede Seite ein Quadrat zeichnet?** Verändere den Winkel und vergleiche die Flächen.

[[Klick]]

[[Animation pythwinkel]]

[[Klick]]

Nur bei 90° sind die beiden kleinen Quadrate zusammen genau so groß wie das große.

> **Satz des Pythagoras**
> [[Bild mb-pyth]]
> ~ a² + b² = c²
> In Worten: Im rechtwinkeligen Dreieck sind die Quadrate der beiden Katheten zusammen so groß wie das Quadrat der Hypotenuse.""")

T('Warum gilt das immer?', """Ein Beispiel ist noch kein Beweis. **Schau dir das große Quadrat an und verschieb die vier Dreiecke.**

[[Klick]]

[[Animation pythbeweis]]

[[Klick]]

| | vorher | nachher |
| großes Quadrat | gleich | gleich |
| vier Dreiecke | gleich | gleich |
| freie Fläche | c² | a² + b² |

[[Klick]]

Die freie Fläche muss also auch gleich sein. Das klappt mit jedem rechtwinkeligen Dreieck, egal wie lang a und b sind.""")

T('Seiten berechnen', """**Wie lang ist die Abkürzung im Park?** Gesucht ist die Hypotenuse.

[[Klick]]

~ c² = 40² + 30²
~ c² = 1 600 + 900 = 2 500 | √
~ c = 50

[[Klick]]

**Und wenn eine Kathete fehlt?** Eine 5 m lange Leiter lehnt an der Wand. Unten steht sie 3 m von der Wand entfernt. Wie hoch reicht sie?

[[Bild py-leiter5]]

[[Klick]]

Die Leiter liegt gegenüber dem rechten Winkel, sie ist die Hypotenuse:

~ 3² + h² = 5² | − 9
~ h² = 16 | √
~ h = 4

[[Klick]]

> **Seiten berechnen**
> Hypotenuse:
> ~ c = √(a² + b²)
> Kathete:
> ~ a = √(c² − b²)
> Frag zuerst: Ist die gesuchte Seite die Hypotenuse? Dann plus, sonst minus.

**Darf man √(3² + 4²) als 3 + 4 rechnen?**

[[Klick]]

Nein. √(9 + 16) = √25 = 5, aber 3 + 4 = 7. Bei einer Summe darf man die Wurzel nicht aufteilen.""")

A('Übung 1: Seiten berechnen', ['m2-py1-geruest', 'm2-py1-serie', 'm2-py1-formel', 'm2-py1-leiter'])

T('Ist der Winkel wirklich 90°?', """Auf einer Baustelle will man prüfen, ob eine Ecke rechtwinkelig ist, und hat nur ein Maßband. **Wie geht das?**

[[Klick]]

[[Bild py-seil]]

Man misst 4 m auf der einen Seite, 3 m auf der anderen und dann die Verbindung. Sind es genau 5 m, ist die Ecke rechtwinkelig:

~ 3² + 4² = 9 + 16 = 25 = 5²

[[Klick]]

> **Umkehrung**
> Gilt a² + b² = c² für die drei Seiten, dann ist das Dreieck rechtwinkelig. Gilt es nicht, dann ist es nicht rechtwinkelig.
> c ist dabei immer die längste Seite.

**Ist ein Dreieck mit den Seiten 5, 6 und 8 rechtwinkelig?**

[[Klick]]

25 + 36 = 61, aber 8² = 64. Nein, nur fast.""")

T('Diagonalen und Höhen', """Viele Figuren enthalten ein verstecktes rechtwinkeliges Dreieck. **Wo ist es hier?**

[[Klick]]

> **Diagonalen**
> [[Bild mb-pydiag]]
> Rechteck:
> ~ d = √(a² + b²)
> Quadrat:
> ~ d = √(a² + a²) = a · √2

[[Klick]]

**Und beim gleichschenkligen Dreieck?** Gegeben sind c = 6 und b = 5. Gesucht ist die Höhe.

[[Klick]]

[[Bild py-gleich]]

Die Höhe teilt die Basis in zwei Hälften. Eine Kathete ist also nur 3 lang:

~ h² = 5² − 3² = 16
~ h = 4

Die Fläche ist dann [[6 · 4 | 2]] = 12.""")

A('Übung 2: Prüfen, Diagonalen, Höhen', ['m2-py2-recht', 'm2-py2-diag', 'm2-py2-dach', 'm2-py2-luecke'])

T('Im Raum und im Koordinatensystem', """**Passt eine 13 m lange Stange in einen Raum mit 12 m Länge, 4 m Breite und 3 m Höhe?** Die längste Strecke geht quer durch den Raum.

[[Klick]]

[[Bild py-quader]]

Man rechnet zweimal. Zuerst die Diagonale e am Boden, dann d:

~ e² = 12² + 4² = 160
~ d² = e² + 3² = 169
~ d = 13

Sie passt genau hinein.

> **Raumdiagonale im Quader**
> ~ d = √(a² + b² + c²)

[[Klick]]

**Wie weit sind P(2 | 1) und Q(6 | 4) voneinander entfernt?**

[[Klick]]

[[Bild py-punkte]]

Die Katheten liest man aus den Koordinaten ab: 6 − 2 = 4 und 4 − 1 = 3.

~ √(4² + 3²) = 5

Genau so berechnet man in M4 die Länge eines Vektors.""")

A('Übung 3: Raum und Punkte', ['m2-py3-punkte', 'm2-py3-quader', 'm2-py3-dreieck'])

T('Das Wichtigste auf einen Blick', """[[Bild mb-pyth]]

| Gesucht | Formel |
| Hypotenuse | c = √(a² + b²) |
| Kathete | a = √(c² − b²) |
| Diagonale im Rechteck | d = √(a² + b²) |
| Diagonale im Quadrat | d = a · √2 |

**Vorgehen:** Skizze machen, rechten Winkel suchen, Hypotenuse markieren, dann einsetzen.

**Merk dir ein paar Zahlen:** 3, 4, 5 und 6, 8, 10 und 5, 12, 13.

**Typische Fehler:** bei einer Kathete addieren statt subtrahieren; die Wurzel vergessen; √(a² + b²) = a + b rechnen; beim gleichschenkligen Dreieck die ganze Basis nehmen; den Satz ohne rechten Winkel verwenden.""")

A('Selbsttest', ['m2-py-st-2aus5', 'm2-py-st-luecke', 'm2-py-st-formel', 'm2-py-st-tv', 'm2-py-st-berg'])
PFADE.append({'id': 'v-m2-pythagoras', 'm': 2, 'v': 2, 'neu': 'Fassung 2: Zeichnungen zu allen Sachaufgaben, zum Beispiel Leiter, Giebel und Seilbahn. Neu: drei Quadrate mit veränderbarem Winkel und ein Beweis zum Verschieben (Animationen), Diagonalen, Höhen, Quader, Abstand von Punkten.',
              'titel': 'Satz des Pythagoras',
              'beschr': 'Seiten im rechtwinkeligen Dreieck, Beweis mit Flächen, rechten Winkel prüfen, Diagonalen, Höhen, Raumdiagonale (Basis für AG 3 und AG 4). '
                        'Selbsttest auf Maturaniveau. Etwa 60 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 9  Kreis und Körper: Formeln nutzen (AG 2.1, Basis für FA 6 und M7)
#    Animationen kreisteile, kegelfuellen, Bilder mb-kreis, mb-zylinder, mb-spitz, mb-kugel, mb-koerper, kk- (patch198).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Stell dir ein Seil vor, das genau einmal um den Äquator der Erde liegt, rund 40 000 km lang. Jetzt wird es um **einen einzigen Meter** länger und schwebt überall gleich hoch über dem Boden.

[[Bild kk-seil]]

**Was passt unter dem Seil durch: ein Blatt Papier, eine Maus oder ein Mensch?**

[[Klick]]

Eine Maus! Der Abstand ist rund 16 cm. Die meisten tippen auf viel weniger. Warum das stimmt, kannst du am Ende dieses Lernpfads selbst nachrechnen.

**Wo kommt das bei der Matura vor?** Du musst die Formeln für Kreis, Zylinder, Kegel und Kugel nicht auswendig können, sie stehen in der Formelsammlung. Aber du musst sie auswählen, einsetzen, umformen und deuten (AG 2.1).""")

T('Der Umfang', """**Wie oft passt der Durchmesser d eines Kreises um den Rand herum?** Miss bei drei runden Dingen auch den Umfang u nach:

| | d | [[+]] u | [[++]] u : d |
| Tasse | 8 cm | 25 cm | 3,13 |
| Teller | 26 cm | 82 cm | 3,15 |
| Rad | 70 cm | 220 cm | 3,14 |

[[Klick]]

Es kommt immer ungefähr dieselbe Zahl heraus. Sie heißt **π** (Pi) und ist 3,14159… Du kennst sie schon als irrationale Zahl.

> **Kreis**
> [[Bild mb-kreis]]
> ~ d = 2 · r
> ~ u = 2 · r · π = d · π
> ~ A = r² · π
> r ist der Radius, d der Durchmesser, u der Umfang und A die Fläche.

**Wie weit kommt ein Rad mit 70 cm Durchmesser bei 100 Umdrehungen?**

[[Klick]]

~ u = 70 · π ≈ 220 cm = 2,2 m

Bei 100 Umdrehungen sind es rund 220 m.""")

T('Warum ist die Fläche r² · π?', """**Kann man einen Kreis in ein Rechteck verwandeln?** Zerschneide ihn wie eine Torte.

[[Klick]]

[[Animation kreisteile]]

[[Klick]]

Das Rechteck ist so hoch wie der Radius und so lang wie der halbe Umfang:

~ A = r · π · r = r² · π

[[Klick]]

**Ein Kreis hat 6 cm Durchmesser. Wie groß ist die Fläche?**

[[Klick]]

Achtung, gegeben ist der Durchmesser. Der Radius ist nur 3 cm:

~ A = 3² · π = 9π ≈ 28,3 cm²

**Zwei Tipps:** Rechne möglichst lange mit π und runde erst am Schluss. Und verwechsle die Formeln nicht: Eine Fläche hat cm², also gehört r² dazu.""")

A('Übung 1: Umfang und Fläche', ['m2-kk1-pi', 'm2-kk1-runden', 'm2-kk1-welche', 'm2-kk1-ring'])

T('Der Zylinder', """**Wie viel Wasser passt in ein rundes Fass?** Denk an einen Stapel Bierdeckel: Jeder hat dieselbe Fläche.

[[Klick]]

> **Zylinder**
> [[Bild mb-zylinder]]
> ~ V = G · h = r² · π · h
> In Worten: Grundfläche mal Höhe. Das gilt auch für jeden Quader und jedes Prisma.

[[Klick]]

**Ein Pool hat 4 m Durchmesser und ist 1 m tief. Wie viele Liter sind das ungefähr?**

[[Bild kk-pool]]

[[Klick]]

~ V = 2² · π · 1 = 4π ≈ 12,6 m³

1 m³ sind 1 000 Liter, also rund 12 600 Liter.""")

T('Pyramide, Kegel und Kugel', """**Wie oft kann man einen Kegel in einen Zylinder mit gleicher Grundfläche und Höhe umgießen?** Schätz zuerst.

[[Klick]]

[[Animation kegelfuellen]]

[[Klick]]

> **Pyramide und Kegel**
> [[Bild mb-spitz]]
> ~ V = [[G · h | 3]]
> ~ V(Kegel) = [[r² · π · h | 3]]
> In Worten: Spitze Körper haben ein Drittel vom Volumen des passenden Zylinders oder Quaders.

[[Klick]]

> **Kugel**
> [[Bild mb-kugel]]
> ~ V = [[4 | 3]] · r³ · π
> ~ O = 4 · r² · π

**Passt in ein Stanitzel (r = 3 cm, h = 12 cm) eine ganze Kugel Eis mit r = 3 cm, wenn sie schmilzt?**

[[Klick]]

| | [[+]] Volumen |
| Stanitzel | [[9π · 12 | 3]] = 36π |
| Kugel | [[4 | 3]] · 27 · π = 36π |

[[Klick]]

Es geht sich genau aus.""")

A('Übung 2: Volumen berechnen', ['m2-kk2-serie', 'm2-kk2-zuord', 'm2-kk2-silo', 'm2-kk2-2aus5'])

T('Nach r oder h umformen', """**Eine Dose soll 1 000 cm³ fassen und einen Radius von 5 cm haben. Wie hoch muss sie sein?** Forme zuerst die Formel um.

[[Klick]]

~ V = r² · π · h | : (r² · π)
~ [[V | r² · π]] = h

~ h = [[1 000 | 25π]] ≈ 12,7 cm

[[Klick]]

**Und wenn der Radius gesucht ist?**

[[Klick]]

~ V = r² · π · h | : (π · h)
~ [[V | π · h]] = r² | √
~ r = √([[V | π · h]])

[[Klick]]

**Jetzt das Seil um die Erde.** Der Umfang wird um 1 m länger. Aus u = 2 · r · π folgt:

~ r = [[u | 2π]]

[[Klick]]

Der neue Radius ist:

~ [[u + 1 | 2π]] = [[u | 2π]] + [[1 | 2π]]

Er ist um [[1 | 2π]] ≈ 0,16 m größer. Das u kommt darin nicht vor! Es wären also auch bei einem Fußball 16 cm.""")

T('Was passiert, wenn …?', """**Eine Dose wird doppelt so breit und dafür halb so hoch. Passt gleich viel hinein?**

[[Bild kk-dosen]]

[[Klick]]

Setz 2r und [[h | 2]] in die Formel ein:

~ (2r)² · π · [[h | 2]] = 4r² · π · [[h | 2]]
~ = 2 · r² · π · h

Es passt **doppelt** so viel hinein. Der Radius zählt im Quadrat, die Höhe nur einfach.

[[Klick]]

| Änderung | [[+]] Folge |
| Zylinder: r verdoppelt | V mal 4 |
| Zylinder: h verdoppelt | V mal 2 |
| Kugel: r verdoppelt | V mal 8, O mal 4 |
| Kreis: r verdoppelt | u mal 2, A mal 4 |""")

A('Übung 3: Umformen und deuten', ['m2-kk3-zahlen', 'm2-kk3-formel', 'm2-kk3-luecke', 'm2-kk3-topf'])

T('Das Wichtigste auf einen Blick', """[[Bild mb-koerper]]

| Figur | Formel |
| Kreis: Umfang | u = 2 · r · π |
| Kreis: Fläche | A = r² · π |
| Zylinder | V = r² · π · h |
| Kegel | V = [[r² · π · h | 3]] |
| Kugel | V = [[4 | 3]] · r³ · π |

**Einheiten prüfen:** Länge in cm, Fläche in cm², Volumen in cm³. So erkennst du die falsche Formel.

**Typische Fehler:** den Durchmesser statt des Radius einsetzen; r² als 2 · r rechnen; beim Kegel das Drittel vergessen; zu früh runden; beim Umformen nach r die Wurzel vergessen.""")

A('Selbsttest', ['m2-kk-st-2aus5', 'm2-kk-st-luecke', 'm2-kk-st-formel', 'm2-kk-st-gefaess', 'm2-kk-st-kerze'])
PFADE.append({'id': 'v-m2-kreis', 'm': 2, 'v': 2, 'neu': 'Fassung 2: Zeichnungen zu Pool, Dosen, Sandhaufen und Laufbahn. Neu: Seil um die Erde, Kreis zerlegen und Kegel umgießen (Animationen), Umformen nach r und h, eine Aufgabe nach dem Aufgabenpool (Blutgefäß).',
              'titel': 'Kreis und Körper',
              'beschr': 'Umfang und Fläche des Kreises, Volumen von Zylinder, Pyramide, Kegel und Kugel. Einsetzen, nach r oder h umformen, Änderungen deuten (AG 2.1). '
                        'Selbsttest auf Maturaniveau. Etwa 75 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# Aufgabenpakete (Hausübung)
# ---------------------------------------------------------------------------
_PK_LISTE = [('potenzen',
  'Potenzen',
  'drei Serien zum Kopfrechnen, Terme vereinfachen, Bakterien, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Tennisturnier).',
  ['m2-pk-pt-serie',
   'm2-pk-pt-regeln',
   'm2-pk-pt-bruch',
   'm2-pk-pt-klammer',
   'm2-pk-pt-vergleich',
   'm2-pk-pt-bakterien',
   'm2-pk-pt-zuord',
   'm2-pk-pt-2aus5',
   'm2-pk-pt-turnier']),
 ('zehner',
  'Zehnerpotenzen und Einheiten',
  'drei Serien, Licht von der Sonne, Pool füllen, Größen schätzen, eine Typ-1-Aufgabe und eine Typ-2-Aufgabe (Blutkörperchen).',
  ['m2-pk-zp-gleit',
   'm2-pk-zp-rechnen',
   'm2-pk-zp-einheiten',
   'm2-pk-zp-licht',
   'm2-pk-zp-pool',
   'm2-pk-zp-zuord',
   'm2-pk-zp-2aus5',
   'm2-pk-zp-blut']),
 ('wurzeln',
  'Wurzeln und Hochzahlen als Bruch',
  'zwei Serien, Würfel und Quadrat, eine Typ-1-Aufgabe und eine Typ-2-Aufgabe (Bremsweg).',
  ['m2-pk-wu-serie', 'm2-pk-wu-hoch', 'm2-pk-wu-zwischen', 'm2-pk-wu-regeln', 'm2-pk-wu-garten', 'm2-pk-wu-2aus5', 'm2-pk-wu-brems']),
 ('reell',
  'Reelle und komplexe Zahlen',
  'Zahlen einordnen, zwischen welchen Zahlen liegt die Wurzel, drei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Fliesen und Diagonale).',
  ['m2-pk-rk-einordnen', 'm2-pk-rk-zwischen', 'm2-pk-rk-quadrat', 'm2-pk-rk-zuord', 'm2-pk-rk-2aus5', 'm2-pk-rk-luecke', 'm2-pk-rk-fliesen']),
 ('binome',
  'Klammern und binomische Formeln',
  'drei Serien (eine ohne Taschenrechner), Herausheben, Foto mit Rand, eine Typ-1-Aufgabe und eine Typ-2-Aufgabe (ein Quadrat wird größer).',
  ['m2-pk-bi-klammer', 'm2-pk-bi-formeln', 'm2-pk-bi-kopf', 'm2-pk-bi-heraus', 'm2-pk-bi-zuord', 'm2-pk-bi-2aus5', 'm2-pk-bi-foto', 'm2-pk-bi-raum']),
 ('formeln',
  'Formeln umformen und deuten',
  'zwei Serien, Beschleunigung, Fahrenheit und Celsius, Faktoren ablesen, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Windrad).',
  ['m2-pk-fo-terme',
   'm2-pk-fo-zahlen',
   'm2-pk-fo-tempo',
   'm2-pk-fo-faktor',
   'm2-pk-fo-fahrenheit',
   'm2-pk-fo-pendel',
   'm2-pk-fo-2aus5',
   'm2-pk-fo-wind']),
 ('ungleichungen',
  'Ungleichungen und Intervalle',
  'eine Serie, ganze Zahlen im Intervall, Kinocard, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Handytarife).',
  ['m2-pk-un-loesen', 'm2-pk-un-zeichen', 'm2-pk-un-bild', 'm2-pk-un-ganz', 'm2-pk-un-zuord', 'm2-pk-un-kino', 'm2-pk-un-param', 'm2-pk-un-handy']),
 ('pythagoras',
  'Satz des Pythagoras',
  'eine Serie, Radtouren, Raute, Formel und Figur, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Zelt).',
  ['m2-pk-py-serie', 'm2-pk-py-weg', 'm2-pk-py-raute', 'm2-pk-py-zuord', 'm2-pk-py-punkte', 'm2-pk-py-2aus5', 'm2-pk-py-pyramide']),
 ('kreis',
  'Kreis und Körper',
  'zwei Serien, Tisch und Tischdecke, Fläche aus dem Umfang, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Regentonne).',
  ['m2-pk-kk-kreis', 'm2-pk-kk-koerper', 'm2-pk-kk-pizza', 'm2-pk-kk-formel', 'm2-pk-kk-zuord', 'm2-pk-kk-2aus5', 'm2-pk-kk-dose'])]
for _kurz, _titel, _zus, _ids in _PK_LISTE:
    PAKETE.append({'id': 'pk-m2-' + _kurz, 'm': 2, 'v': 1, 'neu': 'Neu: Hausübungspaket zum Lernpfad.', 'titel': 'Übung: ' + _titel,
                   'beschr': 'Passt zum Lernpfad „' + _titel + '“. Hausübung für etwa eine Woche: ' + _zus, 'aufgaben': _ids})
