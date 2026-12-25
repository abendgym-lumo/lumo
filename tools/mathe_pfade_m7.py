"""Lernpfade für Mathematik M7 (Integralrechnung). Wird von tools/mathe_pfade_gen.py importiert.

Auftrag von Johannes (25.12.2026, 20:33–21:12): Stammfunktion und unbestimmtes Integral, Integrationsregeln,
bestimmtes Integral, Flächenberechnung, Wegintegrale, Volumsintegrale, Integrale über Änderungsraten,
zum Schluss numerisches Integrieren (Ober- und Untersummen erst dort).
Textformat wie in mathe_pfade_gen.py: **fett**, [[Zähler | Nenner]], Zeilen mit | = Tabelle, > = Merkbox,
> ~ = zentrierte Formel, ~ = Rechnung mit Strich, [[Klick]], [[Grafik N]], [[Bild name]], [[Animation name]].
"""

PFADE = []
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
            if c in '([':
                tiefe += 1
            elif c in ')]':
                tiefe -= 1
            if c != ' ':
                r += c
                continue
            vor = f[i - 1] if i else ''
            nach = f[i + 1] if i + 1 < len(f) else ''
            if vor == '|' or nach == '|' or f[i + 1:i + 5] == 'über' or f[i - 4:i] == 'über':
                r += ' '
            elif nach in '=·−+±<>≤≥' or vor in '·∫' or tiefe > 0 or f[i + 1:i + 3] in ('dx', 'dt'):
                r += '\u00a0'
            else:
                r += ' '
        out.append('> ~ ' + r)
    return '\n'.join(out)


def T(titel, text, graphs=None):
    _s.append({'typ': 'text', 'titel': titel, 'text': _nb(text), **({'graphs': graphs} if graphs else {})})


def A(titel, ids):
    _s.append({'typ': 'aufgaben', 'titel': titel, 'aufgaben': ids})


# ---------------------------------------------------------------------------
# 1  Stammfunktion und unbestimmtes Integral (AN 3.1, AN 3.2, AN 4.2 für Polynome)
#    Roter Faden: Regenwassertank, der Durchflussmesser misst nur die Zuflussrate z = W′.
# ---------------------------------------------------------------------------
g_konst = {'x': 't in min', 'y': 'W in L', 'xmin': 0, 'xmax': 10, 'xstep': 1, 'ymin': 0, 'ymax': 600, 'ystep': 100,
           'kurven': [{'name': 'W(t) = 30t + 200', 'f': '30*x+200'}, {'name': 'W(t) = 30t', 'f': '30*x', 'strich': True}],
           'unter': 'Gleicher Zufluss von 30 L pro Minute: Mit 200 L am Anfang liegt die Gerade um 200 höher. Beide Geraden haben die Steigung 30.'}
g_stark = {'x': 't in min', 'y': 'W in L', 'xmin': 0, 'xmax': 10, 'xstep': 1, 'ymin': 0, 'ymax': 500, 'ystep': 100,
           'kurven': [{'name': 'W(t) = 2t² + 200', 'f': '2*x^2+200'}],
           'unter': 'Der Regen wird stärker (z(t) = 4t): Die Wassermenge steigt immer schneller, der Graph wird immer steiler.'}

_s = []
T('Worum geht es?', """Nach einem Gewitter will Familie Huber wissen, wie viel Regenwasser in ihrem Tank ist. Der Tank hat keine Füllstandsanzeige. Am Fallrohr sitzt aber ein Durchflussmesser. Er misst die **Zuflussrate** z, also wie viele Liter pro Minute gerade in den Tank fließen.

[[Bild regentank]]

**Kann man aus der Zuflussrate die Wassermenge W im Tank berechnen?**

[[Klick]]

Die Zuflussrate ist die Änderungsrate der Wassermenge, also ihre Ableitung: z(t) = W′(t). In der Differentialrechnung hast du aus einer Funktion die Ableitung berechnet. Jetzt gehst du den umgekehrten Weg: **von der Ableitung zurück zur Funktion.**""")

T('Konstanter Zufluss', """Zuerst regnet es gleichmäßig. Der Durchflussmesser zeigt die ganze Zeit 30 L pro Minute: z(t) = 30.

**Wie viel Wasser fließt in t Minuten in den Tank?**

[[Klick]]

[[Grafik 1]]

In jeder Minute 30 L, in t Minuten also 30 · t Liter. Das ist Unterstufen-Rechnen: Zuflussrate mal Zeit. Waren am Anfang schon 200 L im Tank, dann gilt:

> ~ W(t) = 30t + 200

[[Klick]]

Probe durch Ableiten: W′(t) = 30 ✓. Die 200 fällt beim Ableiten weg. **Die Zuflussrate verrät also nicht, wie viel Wasser am Anfang im Tank war.**""", [g_konst])

T('Der Regen wird stärker', """Jetzt regnet es immer stärker. Der Durchflussmesser zeigt z(t) = 4t (t in Minuten, z in Litern pro Minute): nach 1 Minute 4 L pro Minute, nach 5 Minuten schon 20 L pro Minute.

Einfach multiplizieren geht nicht mehr, die Rate ändert sich ja dauernd. Wir suchen eine Funktion W mit **W′(t) = 4t**.

**Welche Funktion ergibt abgeleitet 4t?**

[[Klick]]

[[Grafik 1]]

Ein Term mit t² ergibt abgeleitet etwas mit t. Probieren wir:

| Versuch | Ableitung | passt? |
| W(t) = t² | 2t | nur halb so viel |
| W(t) = 4t² | 8t | doppelt so viel |
| W(t) = 2t² | 4t | ✓ |

[[Klick]]

Mit 200 L am Anfang ist W(t) = 2t² + 200. Probe: W′(t) = 4t ✓""", [g_stark])

T('Die Stammfunktion', """Was du gerade gemacht hast, heißt **integrieren**: zu einer Funktion f eine Funktion F suchen, deren Ableitung f ist.

> **Stammfunktion**
> F heißt Stammfunktion von f, wenn gilt:
> ~ F′(x) = f(x)
> Integrieren ist die Umkehrung des Ableitens. Probe immer durch Ableiten.

Die Frage lautet also immer: **Was ergibt abgeleitet f(x)?**

| f(x) | eine Stammfunktion F(x) | Probe |
| 3x² | x³ | (x³)′ = 3x² ✓ |
| 2x | x² | (x²)′ = 2x ✓ |
| 5 | 5x | (5x)′ = 5 ✓ |
| x | 0,5x² | (0,5x²)′ = 0,5 · 2x = x ✓ |

[[Klick]]

**Achtung, typischer Fehler:** Die Ableitung ist **keine** Stammfunktion. Zu f(x) = 3x² ist 6x die Ableitung und x³ eine Stammfunktion.""")

A('Übung 1', ['m7-sf-erkennen', 'm7-sf-rueckwaerts', 'm7-sf-param'])

T('Unendlich viele Stammfunktionen', """Zurück zum Tank mit z(t) = 4t. Zu W′(t) = 4t passt W(t) = 2t² + 200, aber genauso 2t² oder 2t² + 350. Alle haben die Ableitung 4t. Probier es mit den Reglern aus.

[[Animation stammschar]]

**Was haben alle diese Graphen gemeinsam?**

[[Klick]]

Sie sind nur nach oben oder unten verschoben. An jeder Stelle haben sie dieselbe Steigung, die Tangenten sind parallel.

> **Alle Stammfunktionen**
> Ist F eine Stammfunktion von f, dann ist auch F + C eine Stammfunktion, C ist eine beliebige Zahl:
> ~ (F(x) + C)′ = F′(x) + 0 = f(x)
> Die Graphen aller Stammfunktionen entstehen durch Verschieben in Richtung der y-Achse.""")

T('Die Schreibweise ∫ f(x) dx', """Für „alle Stammfunktionen von f“ gibt es eine kurze Schreibweise.

> **Unbestimmtes Integral**
> ~ ∫ f(x) dx = F(x) + C
> Gelesen: „Integral von f von x dx“. C heißt **Integrationskonstante**.

Das Zeichen ∫ ist ein langgezogenes S. Woher dieses S kommt, ist ein kleines Geheimnis. Es wird am Ende des Kapitels im Lernpfad „Numerisches Integrieren“ gelüftet. Das dx sagt, nach welcher Variablen integriert wird:

| Integral | Ergebnis | Probe |
| ∫ 3x² dx | x³ + C | (x³ + C)′ = 3x² |
| ∫ 4t dt | 2t² + C | (2t² + C)′ = 4t |
| ∫ 7 dx | 7x + C | (7x + C)′ = 7 |

Beim Tank heißt das: W(t) = ∫ z(t) dt = ∫ 4t dt = 2t² + C.""")

T('Die Potenzregel', """Bei x² hilft Probieren. Bei x⁷ wird es mühsam. Schau dir das Muster an:

| f(x) | F(x) | Probe |
| x | [[x² | 2]] | ([[x² | 2]])′ = [[2x | 2]] = x |
| x² | [[x³ | 3]] | ([[x³ | 3]])′ = [[3x² | 3]] = x² |
| x³ | [[x⁴ | 4]] | ([[x⁴ | 4]])′ = [[4x³ | 4]] = x³ |

**Was passiert mit der Hochzahl?**

[[Klick]]

> **Potenzregel fürs Integrieren**
> ~ ∫ xⁿ dx = [[xⁿ⁺¹ | n + 1]] + C
> Hochzahl um 1 erhöhen, dann durch die neue Hochzahl dividieren.

Beispiel: ∫ x⁷ dx = [[x⁸ | 8]] + C. Probe: ([[x⁸ | 8]])′ = [[8x⁷ | 8]] = x⁷ ✓

Die Regel gilt hier für n = 0, 1, 2, … (für n = 0 ist ∫ 1 dx = x + C). Negative und gebrochene Hochzahlen kommen im Lernpfad „Integrationsregeln“.""")

T('Faktoren und Summen', """Beim Ableiten bleiben konstante Faktoren stehen, und Summen leitest du gliedweise ab. Beim Integrieren ist es genauso, es ist ja die Umkehrung.

> **Faktorregel und Summenregel**
> ~ ∫ k · f(x) dx = k · ∫ f(x) dx
> ~ ∫ (f(x) ± g(x)) dx = ∫ f(x) dx ± ∫ g(x) dx
> Konstante Faktoren bleiben stehen, Summen werden gliedweise integriert.

**Beispiel:** ∫ (6x² + 4x − 5) dx. Du integrierst jeden Summanden einzeln:

| Summand | integriert |
| 6x² | 6 · [[x³ | 3]] = 2x³ |
| 4x | 4 · [[x² | 2]] = 2x² |
| −5 | −5x |

Zusammen: ∫ (6x² + 4x − 5) dx = 2x³ + 2x² − 5x + C

Probe: (2x³ + 2x² − 5x + C)′ = 6x² + 4x − 5 ✓

**Mit Technologie:** In GeoGebra (CAS) liefert Integral(6x^2+4x-5) das Ergebnis 2x³ + 2x² − 5x + c₁. Am TI-Nspire nimmst du die Integral-Vorlage ∫(6x^2+4x-5,x), das Ergebnis kommt ohne + C. Rechne zuerst selbst und kontrolliere dann mit Technologie.""")

A('Übung 2', ['m7-sf-integrale', 'm7-sf-zuord', 'm7-sf-param2'])

T('Wie viel Wasser ist im Tank?', """Zurück zur Einstiegsfrage. Der Regen wird stärker, z(t) = 4t. Alle Stammfunktionen sind W(t) = 2t² + C.

Familie Huber weiß: Beim Start der Messung waren 200 L im Tank, also W(0) = 200. Damit kann man C berechnen:

~ W(0) = 2 · 0² + C = 200
~ C = 200

[[Klick]]

**Wie viel Wasser ist nach 10 Minuten im Tank?**

[[Klick]]

W(10) = 2 · 10² + 200 = 400. Nach 10 Minuten sind 400 L im Tank.

> **Stammfunktion durch einen gegebenen Punkt**
> Zuerst alle Stammfunktionen F(x) + C anschreiben.
> Dann den bekannten Punkt einsetzen und C berechnen.

Ein Beispiel ohne Tank: Gesucht ist f mit f′(x) = x², deren Graph durch P(3 | 5) geht.

~ f(x) = [[x³ | 3]] + C
~ f(3) = 9 + C = 5
~ C = −4

Also ist f(x) = [[x³ | 3]] − 4. Probe: f′(x) = x² ✓, f(3) = 9 − 4 = 5 ✓""")

T('Graph von f und Graph von F', """Nach dem Regen läuft die Gartenpumpe. Jetzt gilt z(t) = 20 − 4t: Zuerst fließt mehr zu, als abgepumpt wird (z > 0). Ab t = 5 wird mehr abgepumpt (z < 0). Am Anfang waren 300 L im Tank.

[[Animation stammgraph]]

**Wann ist am meisten Wasser im Tank?**

[[Klick]]

Bei t = 5. Bis dahin steigt W, weil z > 0 ist. Danach fällt W, weil z < 0 ist. z wechselt bei t = 5 von + nach −, also hat W dort einen Hochpunkt.

[[Klick]]

Probier in der Animation auch die Funktionen x und x² − 4 aus. **Was macht F an der Stelle, an der f einen Tiefpunkt hat?**

> **Graph von f und Graph einer Stammfunktion F (weil F′ = f)**
> | Graph von f | Graph von F |
> | f(x) > 0 | streng monoton steigend |
> | f(x) < 0 | streng monoton fallend |
> | Nullstelle mit Vorzeichen­wechsel + → − | Hochpunkt |
> | Nullstelle mit Vorzeichen­wechsel − → + | Tiefpunkt |
> | Hoch- oder Tiefpunkt | Wendepunkt |
> | Polynom vom Grad n | Polynom vom Grad n + 1 |

Das kennst du vom [[Lernpfad: Graphisch ableiten]]: f spielt hier die Rolle von F′.""")

A('Übung 3', ['m7-sf-punkt', 'm7-sf-graph'])

T('Das Wichtigste auf einen Blick', """| Was? | Formel oder Regel |
| Stammfunktion | F′(x) = f(x), Probe durch Ableiten |
| alle Stammfunktionen | F(x) + C, Graphen in y-Richtung verschoben |
| unbestimmtes Integral | ∫ f(x) dx = F(x) + C |
| Potenzregel | ∫ xⁿ dx = [[xⁿ⁺¹ | n + 1]] + C |
| Faktor und Summe | Faktoren bleiben stehen, Summen gliedweise |
| durch einen Punkt | F(x) + C anschreiben, Punkt einsetzen, C berechnen |
| f > 0 bzw. f < 0 | F steigt bzw. F fällt |
| Vorzeichenwechsel von f | Extremstelle von F |
| Extremstelle von f | Wendestelle von F |

**Technologie:** GeoGebra Integral(f), TI-Nspire ∫(f(x),x). Beide geben eine Stammfunktion an, GeoGebra-CAS mit c₁.

**Typische Fehler:** abgeleitet statt integriert, nicht durch die neue Hochzahl dividiert, Konstante vergessen (∫ 5 dx = 5x, nicht 5), + C beim unbestimmten Integral vergessen, Funktionswerte von f mit Funktionswerten von F verwechselt.""")

A('Selbsttest', ['m7-sf-st-2aus5', 'm7-sf-st-luecke', 'm7-sf-st-zuord', 'm7-sf-st-speicher'])

PFADE.append({'id': 'v-m7-stammfunktion', 'm': 7, 'v': 1,
              'neu': 'Fassung 1: Regenwassertank mit Durchflussmesser als roter Faden, Stammfunktion durch Rückwärts-Ableiten, alle Stammfunktionen (Animation), Schreibweise, Potenz-, Faktor- und Summenregel für Polynome, Stammfunktion durch einen Punkt, Graph von f und F (Animation).',
              'titel': 'Stammfunktion und unbestimmtes Integral',
              'beschr': 'Von der Änderungsrate zurück zur Funktion: Stammfunktion, Integrationskonstante, unbestimmtes Integral, Polynome integrieren, Zusammenhang der Graphen von f und F (AN 3.1, AN 3.2, AN 4.2).',
              'schritte': _s})
