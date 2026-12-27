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
g_auto = {'x': 't in s', 'y': 'v in m/s', 'xmin': 0, 'xmax': 10, 'xstep': 1, 'ymin': 0, 'ymax': 35, 'ystep': 5,
          'kurven': [{'name': 'v(t) = 6t − 0,3t²', 'f': '6*x-0.3*x^2', 'von': 0, 'bis': 10}],
          'marken': [{'x': 10, 'y': 30, 't': '(10 | 30)', 'pos': 'u'}],
          'unter': 'Geschwindigkeit des Autos: Sie nimmt immer langsamer zu. Nach 10 s sind es 30 m/s, das sind 108 km/h.'}

_s = []
T('Worum geht es?', """Ein Auto fährt bei Grün an der Ampel los, sein Weg ist s(t) = t² (t in s, s in m). Ableiten liefert die Geschwindigkeit, nochmals ableiten die Beschleunigung.

[[Bild umkehrung]]

**Ein Beschleunigungssensor misst nur a(t). Wie kommst du zur Geschwindigkeit und zum Weg?**

[[Klick]]

Du gehst die Pfeile zurück: von a(t) zu v(t) und von v(t) zu s(t). Diesen Rückweg nennt man **integrieren**. In diesem Lernpfad lernst du, wie das geht, und berechnest damit den Weg eines anfahrenden Autos.""")

T('Die Stammfunktion', """Integrieren heißt: Zu einer Funktion f suchst du eine Funktion F, deren Ableitung f ist.

**Welche Funktion ergibt abgeleitet 4x?**

[[Klick]]

Ein Term mit x² ergibt abgeleitet etwas mit x. Probieren wir:

| Versuch | [[+]] Ableitung | [[++]] passt? |
| x² | 2x | nur halb so viel |
| 4x² | 8x | doppelt so viel |
| 2x² | 4x | ✓ |

[[Klick]]

> **Stammfunktion**
> F heißt Stammfunktion von f, wenn gilt:
> ~ F′(x) = f(x)
> Integrieren ist die Umkehrung des Ableitens. Probe immer durch Ableiten.

| f(x) | [[+]] eine Stammfunktion F(x) | [[++]] Probe |
| 3x² | x³ | (x³)′ = 3x² ✓ |
| 5 | 5x | (5x)′ = 5 ✓ |
| x | 0,5x² | (0,5x²)′ = 0,5 · 2x = x ✓ |

[[Klick]]

**Achtung, typischer Fehler:** Die Ableitung ist **keine** Stammfunktion. Zu f(x) = 3x² ist 6x die Ableitung und x³ eine Stammfunktion.""")

A('Übung 1', ['m7-sf-erkennen', 'm7-sf-rueckwaerts', 'm7-sf-param'])

T('Unendlich viele Stammfunktionen', """Zu f(x) = 2x passt F(x) = x². Aber auch x² + 3 oder x² − 4 haben die Ableitung 2x, denn eine Konstante fällt beim Ableiten weg. Probier es mit den Reglern aus.

[[Animation stammfamilie]]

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

| Integral | [[+]] Ergebnis | [[++]] Probe |
| ∫ 3x² dx | x³ + C | (x³ + C)′ = 3x² |
| ∫ 4t dt | 2t² + C | (2t² + C)′ = 4t |
| ∫ 7 dx | 7x + C | (7x + C)′ = 7 |

[[Klick]]

Beim Auto heißt das: v(t) = ∫ a(t) dt und s(t) = ∫ v(t) dt.""")

T('Die Potenzregel entdecken', """Bei x² hast du durch Probieren eine Stammfunktion gefunden. Jetzt probierst du systematisch: Wähle f(x) = x, dann x² und x³, und tippe einen Term für F(x) ein. Lumo leitet ihn sofort ab. Du hast es, wenn die Probe F′(x) = f(x) zeigt.

[[Animation stammprobe]]

Wer schnell ist, probiert auch f(x) = x⁷.

**Was passiert beim Integrieren mit der Hochzahl, und durch welche Zahl dividierst du?**""")

T('Die Potenzregel', """Deine Ergebnisse aus dem Probierfeld im Überblick:

| f(x) | [[+]] F(x) | [[++]] Probe |
| x | [[x² | 2]] | ([[x² | 2]])′ = [[2x | 2]] = x |
| x² | [[x³ | 3]] | ([[x³ | 3]])′ = [[3x² | 3]] = x² |
| x³ | [[x⁴ | 4]] | ([[x⁴ | 4]])′ = [[4x³ | 4]] = x³ |

[[Klick]]

> **Potenzregel fürs Integrieren**
> ~ ∫ xⁿ dx = [[xⁿ⁺¹ | n + 1]] + C   (n ≠ −1)
> Hochzahl um 1 erhöhen, dann durch die neue Hochzahl dividieren.

Beispiel: ∫ x⁷ dx = [[x⁸ | 8]] + C. Probe: ([[x⁸ | 8]])′ = [[8x⁷ | 8]] = x⁷ ✓

Für n = 0 gilt ∫ 1 dx = x + C. Die Regel gilt auch für negative und gebrochene Hochzahlen, das übst du weiter hinten. Nur für n = −1 geht sie nicht: Dann müsstest du durch n + 1 = 0 dividieren. Für [[1 | x]] = x⁻¹ gibt es eine eigene Regel im Lernpfad „Integrationsregeln“.""")

T('Faktoren und Summen', """Beim Ableiten bleiben konstante Faktoren stehen, und Summen leitest du gliedweise ab. Beim Integrieren ist es genauso, es ist ja die Umkehrung.

> **Faktorregel und Summenregel**
> ~ ∫ k · f(x) dx = k · ∫ f(x) dx
> ~ ∫ (f(x) ± g(x)) dx = ∫ f(x) dx ± ∫ g(x) dx
> Konstante Faktoren bleiben stehen, Summen werden gliedweise integriert.

**Beispiel:** ∫ (6x² + 4x − 5) dx. Du integrierst jeden Summanden einzeln:

| Summand | [[+]] integriert |
| 6x² | 6 · [[x³ | 3]] = 2x³ |
| 4x | 4 · [[x² | 2]] = 2x² |
| −5 | −5x |

[[Klick]]

Zusammen: ∫ (6x² + 4x − 5) dx = 2x³ + 2x² − 5x + C

Probe: (2x³ + 2x² − 5x + C)′ = 6x² + 4x − 5 ✓

**Mit Technologie:** In GeoGebra (CAS) liefert Integral(6x^2+4x-5) das Ergebnis 2x³ + 2x² − 5x + c₁. Am TI-Nspire nimmst du die Integral-Vorlage ∫(6x^2+4x-5,x), das Ergebnis kommt ohne + C. Rechne zuerst selbst und kontrolliere dann mit Technologie.""")

A('Übung 2', ['m7-sf-integrale', 'm7-sf-zuord', 'm7-sf-param2'])

T('Von der Beschleunigung zum Weg', """Jetzt siehst du, wozu das Integrieren gut ist. Ein Auto fährt aus dem Stand los. Sein Beschleunigungssensor misst a(t) = 6 − 0,6t (t in s, a in m/s², 0 ≤ t ≤ 10): Am Anfang beschleunigt es stark, dann immer schwächer.

**Wie schnell ist das Auto nach 10 Sekunden, und welchen Weg hat es dann zurückgelegt?**

[[Klick]]

**Geschwindigkeit:** v ist eine Stammfunktion von a.

~ v(t) = ∫ a(t) dt
~ = ∫ (6 − 0,6t) dt
~ = 6t − 0,3t² + C₁

Das Auto fährt aus dem Stand los, also v(0) = 0. Eingesetzt: 0 + C₁ = 0, also C₁ = 0. Würde das Auto beim Start schon mit 2 m/s fahren, wäre C₁ = 2.

v(10) = 60 − 30 = 30 m/s, das sind 30 · 3,6 = 108 km/h.

[[Grafik 1]]

[[Klick]]

**Weg:** s ist eine Stammfunktion von v.

~ s(t) = ∫ v(t) dt
~ = ∫ (6t − 0,3t²) dt
~ = 3t² − 0,1t³ + C₂

Am Start ist s(0) = 0, also C₂ = 0. Nach 10 s: s(10) = 300 − 100 = 200 m.

Probe durch Ableiten: s′(t) = 6t − 0,3t² = v(t) ✓ und v′(t) = 6 − 0,6t = a(t) ✓

> **Anfangsbedingungen**
> Bei jedem Integrieren entsteht eine Konstante C.
> Bekannte Werte wie v(0) = 0 oder s(0) = 0 legen sie fest: einsetzen und C berechnen.

Dasselbe geht ohne Kontext: Der Graph von f mit f′(x) = x² soll durch P(3 | 5) gehen. Aus f(x) = [[x³ | 3]] + C und f(3) = 9 + C = 5 folgt C = −4, also f(x) = [[x³ | 3]] − 4.""", [g_auto])

A('Übung 3', ['m7-sf-anfahren', 'm7-sf-punkt'])

T('Brüche und Wurzeln', """Die Potenzregel gilt auch für negative und gebrochene Hochzahlen. Brüche und Wurzeln schreibst du dafür zuerst als Potenz:

| Term | [[+]] als Potenz |
| [[1 | x²]] | x⁻² |
| √x | x[[^½]] |
| ³√x | x[[^1/3]] |
| [[1 | √x]] | x[[^−½]] |

[[Klick]]

**Wie integrierst du [[1 | x²]]?**

[[Klick]]

Hochzahl um 1 erhöhen: −2 + 1 = −1. Dann durch −1 dividieren:

~ ∫ x⁻² dx = [[x⁻¹ | −1]] + C
~ = −[[1 | x]] + C

**Und wie integrierst du √x?**

[[Klick]]

Hochzahl um 1 erhöhen: ½ + 1 = [[3 | 2]]. Durch [[3 | 2]] dividieren heißt mal [[2 | 3]]:

~ ∫ x[[^½]] dx = [[2 | 3]] · x[[^3/2]] + C
~ = [[2 | 3]] · √(x³) + C

Probe: ([[2 | 3]] · x[[^3/2]])′ = [[2 | 3]] · [[3 | 2]] · x[[^½]] = √x ✓

> **Brüche und Wurzeln integrieren**
> Zuerst als Potenz schreiben: [[1 | xⁿ]] = x⁻ⁿ, √x = x[[^½]], ⁿ√x = x[[^1/n]].
> Dann die Potenzregel verwenden und zum Schluss wieder als Bruch oder Wurzel schreiben.""")

T('Graph von f und Graph von F', """Weil F′ = f gilt, kannst du am Graphen von f ablesen, wie der Graph einer Stammfunktion F verläuft. In der Animation siehst du oben den Graphen von f(x) = x² − 4, unten entsteht der Graph einer Stammfunktion F.

[[Animation stammgraph2]]

**Wo hat F einen Hochpunkt?**

[[Klick]]

Bei x = −2. Bis dahin ist f > 0, also steigt F. Danach ist f < 0, also fällt F. f wechselt bei x = −2 von + nach −, also hat F dort einen Hochpunkt. Bei x = 2 wechselt f von − nach +, dort hat F einen Tiefpunkt.

[[Klick]]

**Was macht F an der Stelle x = 0, an der f einen Tiefpunkt hat?** Probier in der Animation auch f(x) = x aus.

> **Graph von f und Graph einer Stammfunktion F (weil F′ = f)**
> | Graph von f | Graph von F |
> | f(x) > 0 | streng monoton steigend |
> | f(x) < 0 | streng monoton fallend |
> | Nullstelle mit Vorzeichen­wechsel + → − | Hochpunkt |
> | Nullstelle mit Vorzeichen­wechsel − → + | Tiefpunkt |
> | Hoch- oder Tiefpunkt | Wendepunkt |
> | Polynom vom Grad n | Polynom vom Grad n\u00a0+\u00a01 |

[[Klick]]

**Der NEW-Trick:** Schreib unter den Graphen von f das Wort **NEW** für **N**ullstelle, **E**xtremstelle und **W**endestelle. Bei F rückt das Wort um einen Platz nach links:

| Graph von F | **N** | **E** | **W** | |
| Graph von f | | **N** | **E** | **W** |

Senkrecht gelesen: Wo f eine Nullstelle mit Vorzeichenwechsel hat, hat F eine Extremstelle. Wo f eine Extremstelle hat, hat F eine Wendestelle. Bei f(x) = x² − 4: Nullstellen −2 und 2, also Extremstellen von F; Tiefpunkt bei 0, also Wendestelle von F.

Über dem N von F steht bei f nichts: Wo F Nullstellen hat, verrät dir f nicht, denn F ist nur bis auf + C festgelegt.

Das kennst du vom [[Lernpfad: Graphisch ableiten]]: f spielt hier die Rolle von F′.""")

A('Übung 4', ['m7-ir-potenz', 'm7-sf-graph'])

T('Das Wichtigste auf einen Blick', """| Was? | Formel oder Regel |
| Stammfunktion | F′(x) = f(x), Probe durch Ableiten |
| alle Stammfunktionen | F(x) + C, Graphen in y-Richtung verschoben |
| unbestimmtes Integral | ∫ f(x) dx = F(x) + C |
| Potenzregel | ∫ xⁿ dx = [[xⁿ⁺¹ | n + 1]] + C für n ≠ −1 |
| Faktor und Summe | Faktoren bleiben stehen, Summen gliedweise |
| Brüche, Wurzeln | zuerst als Potenz schreiben |
| Bewegungen | v(t) = ∫ a(t) dt, s(t) = ∫ v(t) dt |
| Anfangsbedingung | bekannten Wert einsetzen, C berechnen |
| f > 0 bzw. f < 0 | F steigt bzw. F fällt |
| Vorzeichenwechsel von f | Extremstelle von F |
| Extremstelle von f | Wendestelle von F |
| NEW-Trick | bei F rückt NEW um einen Platz nach links |

**Technologie:** GeoGebra Integral(f), TI-Nspire ∫(f(x),x). Beide geben eine Stammfunktion an, GeoGebra-CAS mit c₁.

**Typische Fehler:** abgeleitet statt integriert, nicht durch die neue Hochzahl dividiert, Konstante vergessen (∫ 5 dx = 5x, nicht 5), + C beim unbestimmten Integral vergessen, Anfangsbedingung nicht verwendet.""")

A('Selbsttest', ['m7-sf-st-2aus5', 'm7-sf-st-luecke', 'm7-sf-st-zuord', 'm7-sf-st-sbahn'])

PFADE.append({'id': 'v-m7-stammfunktion', 'm': 7, 'v': 8,
              'neu': 'Fassung 8: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 7: Beim Graphen von f und F steht der NEW-Trick (Nullstelle, Extremstelle, Wendestelle; bei F rückt das Wort um einen Platz nach links). Fassung 6: Übung „Moped beschleunigt“ und Selbsttest „S-Bahn“ mit Anfangswerten ungleich 0, damit die Konstanten wirklich bestimmt werden müssen. Fassung 5: Beim Auto steht der Zwischenschritt v(t) = ∫ a(t) dt = ∫ (6 − 0,6t) dt, ebenso beim Weg. Fassung 4: Neuer Schritt „Die Potenzregel entdecken“ mit Probierfeld (F(x) eintippen, die Probe F′(x) rechnet sofort mit), mehr Abstand vor n ≠ −1. Fassung 3: Einstieg kürzer, ohne Tabelle der Umkehrungen, gleich mit dem anfahrenden Auto. Fassung 2: Einstieg über s(t) → v(t) → a(t), Stammfunktion ohne Kontext, Potenzregel für n ≠ −1, gleich danach Beispiel Auto: aus a(t) mit Anfangsbedingungen v(t) und s(t), Brüche und Wurzeln integrieren, Selbsttest mit anfahrender S-Bahn.',
              'titel': 'Stammfunktion und unbestimmtes Integral',
              'beschr': 'Integrieren als Umkehrung des Ableitens: Stammfunktion, Integrationskonstante, unbestimmtes Integral, Potenzregel auch für Brüche und Wurzeln, von der Beschleunigung zu Geschwindigkeit und Weg, Graphen von f und F (AN 3.1, AN 3.2, AN 4.2).',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 2  Integrationsregeln (AN 4.2): Potenzregel für alle Hochzahlen ≠ −1, 1/x, eˣ, sin, cos, f(k · x), Umformen.
#    Kontexte: Baum (Wurzel), Atmung (f(k · x)), Kaffee im Selbsttest (e-Funktion).
# ---------------------------------------------------------------------------
g_baum = {'x': 't in Jahren', 'y': 'w in cm pro Jahr', 'xmin': 0, 'xmax': 25, 'xstep': 5, 'ymin': 0, 'ymax': 35, 'ystep': 5,
          'kurven': [{'name': 'w(t)', 'f': '30/sqrt(x)', 'von': 1, 'bis': 25}],
          'marken': [{'x': 1, 'y': 30, 't': '(1 | 30)', 'pos': 'r'}, {'x': 25, 'y': 6, 't': '(25 | 6)', 'pos': 'o'}],
          'unter': 'Wachstumsrate des Baums: Im 1. Jahr wächst er 30 cm pro Jahr, nach 25 Jahren nur mehr 6 cm pro Jahr.'}
g_ln = {'x': 'x', 'y': 'y', 'xmin': 0, 'xmax': 6, 'xstep': 1, 'ymin': -2, 'ymax': 3, 'ystep': 1,
        'kurven': [{'name': 'ln', 'f': 'ln(x)', 'von': 0.13, 'bis': 6}, {'name': '1/x', 'f': '1/x', 'von': 0.34, 'bis': 6, 'farbe': '#c0392b', 'strich': '7 5'}],
        'sekante': {'modus': 'tangente', 'b': 2, 'von': 0.5, 'bis': 5.5, 'schritt': 0.1, 'var': 'x', 'fn': 'ln', 'bn': 'x', 'was': 'Steigung von ln', 'nk': 3},
        'unter': 'Blau: ln(x), rot gestrichelt: 1/x. Zieh P und vergleiche die Steigung von ln mit dem Wert der roten Kurve an derselben Stelle.'}
g_atem = {'x': 't in s', 'y': 'z in L pro s', 'xmin': 0, 'xmax': 7, 'xstep': 1, 'ymin': -0.75, 'ymax': 0.75, 'ystep': 0.25,
          'kurven': [{'name': 'z(t) = 0,5 · sin(2t)', 'f': '0.5*sin(2*x)'}],
          'marken': [{'x': 0.79, 'y': 0.5, 't': 'einatmen', 'pos': 'o', 'punkt': False}, {'x': 2.36, 'y': -0.5, 't': 'ausatmen', 'pos': 'u', 'punkt': False}],
          'unter': 'Luftstrom beim ruhigen Atmen: z > 0 heißt einatmen, z < 0 heißt ausatmen.'}
g_lunge = {'x': 't in s', 'y': 'V in L', 'xmin': 0, 'xmax': 7, 'xstep': 1, 'ymin': 2.25, 'ymax': 3.25, 'ystep': 0.25,
           'kurven': [{'name': 'V(t) = 2,75 − 0,25 · cos(2t)', 'f': '2.75-0.25*cos(2*x)'}],
           'marken': [{'x': 0, 'y': 2.5, 't': '2,5 L', 'pos': 'r'}, {'x': 1.57, 'y': 3, 't': '3 L', 'pos': 'o'}],
           'unter': 'Luft in der Lunge: zwischen 2,5 L und 3 L, bei jedem Atemzug 0,5 L. Die y-Achse beginnt bei 2,25.'}

_s = []
T('Worum geht es?', """Mit der Potenzregel kannst du Polynome, Brüche wie [[1 | x²]] und Wurzeln integrieren. In Anwendungen kommen aber auch andere Funktionen vor:

[[Bild regelkontexte]]

| Situation | Änderungsrate |
| Ein junger Baum wächst immer langsamer. | w(t) = [[30 | √t]] cm pro Jahr |
| Beim Atmen wechselt der Luftstrom die Richtung. | z(t) = 0,5 · sin(2t) Liter pro Sekunde |
| Kaffee kühlt ab, zuerst schnell, dann langsam. | T′(t) = −3 · e[[^−0,05t]] °C pro Minute |

Gesucht ist jeweils die Größe selbst: die Höhe des Baums, die Luft in der Lunge, die Temperatur.

**Wie findest du zu solchen Funktionen eine Stammfunktion?**

[[Klick]]

Mit derselben Idee wie bisher: Jede Ableitungsregel ist, rückwärts gelesen, eine Integrationsregel. Mit der Probe durch Ableiten kontrollierst du jedes Ergebnis selbst. Zuerst wendest du die Potenzregel beim Baum an, dann kommen der Sonderfall [[1 | x]], eˣ, sin und cos, die Regel für f(k · x) und das Umformen vor dem Integrieren.""")

T('Wiederholung: Wurzeln beim Baum', """Ein junger Baum ist 1 Jahr nach dem Pflanzen 80 cm hoch. Danach wächst er mit der Rate w(t) = [[30 | √t]] cm pro Jahr (t in Jahren, t ≥ 1). Für seine Höhe h brauchst du eine Stammfunktion von w.

[[Grafik 1]]

**Wie integrierst du [[30 | √t]]?**

[[Klick]]

Wie im Lernpfad „Stammfunktion und unbestimmtes Integral“: zuerst als Potenz schreiben, [[1 | √t]] = t[[^−½]]. Dann die Potenzregel: −½ + 1 = ½, durch ½ dividieren heißt mal 2:

~ ∫ 30 · t[[^−½]] dt = 30 · 2 · t[[^½]] + C
~ = 60 · √t + C

Probe: (60 · t[[^½]])′ = 60 · ½ · t[[^−½]] = [[30 | √t]] ✓. Wie hoch der Baum nach 16 Jahren ist, rechnest du gleich in der Übung aus.

> **Zur Erinnerung: Potenzregel**
> ~ ∫ xⁿ dx = [[xⁿ⁺¹ | n + 1]] + C   (n ≠ −1)
> Brüche und Wurzeln zuerst als Potenz schreiben. In der Formelsammlung heißt die Hochzahl q.

Für n = −1 müsstest du durch 0 dividieren. Diesen Sonderfall schaust du dir nach der Übung an.""", [g_baum])

A('Übung 1', ['m7-ir-baum', 'm7-ir-param'])

T('Der Sonderfall 1/x', """Mit der Potenzregel wäre ∫ x⁻¹ dx = [[x⁰ | 0]]. Durch 0 kann man aber nicht dividieren. Es muss eine andere Funktion sein, die abgeleitet [[1 | x]] ergibt.

**Probier es aus:** Zieh den Punkt P auf dem Graphen von ln(x) an verschiedene Stellen. Vergleiche die Steigung der Tangente mit dem Wert von [[1 | x]] (rote Kurve) an derselben Stelle.

[[Grafik 1]]

[[Klick]]

Bei x = 2 ist die Steigung 0,5 = [[1 | 2]], bei x = 4 ist sie 0,25 = [[1 | 4]]. Die Steigung von ln(x) ist überall genau [[1 | x]]: (ln x)′ = [[1 | x]].

> **Stammfunktion von [[1 | x]]**
> ~ ∫ [[1 | x]] dx = ln(x) + C   (für x > 0)
> In der Formelsammlung steht der Logarithmus vom Betrag von x, dann gilt die Regel auch für negative x.

Typischer Fehler: ∫ [[1 | x²]] dx ist nicht ln(x²). Nur [[1 | x]] ergibt den Logarithmus, [[1 | x²]] = x⁻² integrierst du mit der Potenzregel.""", [g_ln])

T('eˣ, sin und cos integrieren', """Aus der Differentialrechnung kennst du (eˣ)′ = eˣ und (sin x)′ = cos x. Rückwärts gelesen: Eine Stammfunktion von eˣ ist eˣ, eine Stammfunktion von cos(x) ist sin(x).

**Und welche Funktion ergibt abgeleitet sin(x)?** Schau in der Animation zu, wie unten eine Stammfunktion F entsteht.

[[Animation stammregeln]]

[[Klick]]

F(x) = −cos(x). Am Anfang ist sin(x) > 0, also muss F steigen: cos(x) fällt dort, −cos(x) steigt. Probe: (−cos x)′ = −⁠(−sin x) = sin x ✓

> **Grundintegrale aus der Formelsammlung**
> | f(x) | Stammfunktion F(x) |
> | xⁿ (n ≠ −1) | [[xⁿ⁺¹ | n + 1]] |
> | [[1 | x]] | ln(x) für x > 0 |
> | eˣ | eˣ |
> | sin(x) | −cos(x) |
> | cos(x) | sin(x) |
> x im Bogenmaß. Faktoren bleiben stehen, Summen werden gliedweise integriert.

**Merkhilfe:** Beim Ableiten geht es im Kreis sin → cos → −sin → −cos → sin. Beim Integrieren gehst du den Kreis rückwärts. Beispiel: ∫ (eˣ − 2 · sin x) dx = eˣ + 2 · cos(x) + C""")

A('Übung 2', ['m7-ir-grund', 'm7-ir-2aus5', 'm7-ir-sinpunkt'])

T('Die Regel für f(k · x)', """Beim ruhigen Atmen strömt Luft mit der Rate z(t) = 0,5 · sin(2t) in die Lunge (t in Sekunden, z in Liter pro Sekunde). Ist z > 0, atmest du ein, ist z < 0, atmest du aus.

[[Grafik 1]]

**Welche Funktion V beschreibt die Luft in der Lunge?** Gesucht ist eine Stammfunktion von 0,5 · sin(2t).

[[Klick]]

Erster Versuch: −0,5 · cos(2t). Probe mit der Regel für f(k · x) aus der Differentialrechnung:
[−0,5 · cos(2t)]′ = −0,5 · (−sin(2t)) · 2 = sin(2t)
Das ist doppelt so viel wie z(t). Beim Ableiten kommt k = 2 als Faktor dazu, also dividierst du beim Integrieren durch 2:

~ V(t) = −0,25 · cos(2t) + C

Probe: [−0,25 · cos(2t)]′ = −0,25 · (−sin(2t)) · 2 = 0,5 · sin(2t) ✓

> **Regel für f(k · x)**
> ~ ∫ f(k · x) dx = [[1 | k]] · F(k · x) + C
> Beim Ableiten kommt k als Faktor dazu, beim Integrieren dividierst du durch k.
> Beispiele:
> ~ ∫ e[[^2x]] dx = [[1 | 2]] · e[[^2x]] + C
> ~ ∫ cos(3x) dx = [[1 | 3]] · sin(3x) + C

[[Grafik 2]]

Am Ende des Ausatmens sind etwa 2,5 L Luft in der Lunge: V(0) = −0,25 + C = 2,5, also C = 2,75. Die Luftmenge schwankt zwischen 2,5 L und 3 L, bei jedem Atemzug atmest du 0,5 L ein. Ein Atemzug dauert π ≈ 3,1 Sekunden, das sind etwa 19 Atemzüge pro Minute.""", [g_atem, g_lunge])

A('Übung 3', ['m7-ir-kx', 'm7-ir-kx-param', 'm7-ir-laufen'])

T('Zuerst umformen', """Für Produkte und Quotienten gibt es keine einfache Integrationsregel. Ein häufiger Fehler: ∫ x · x dx ist nicht [[x² | 2]] · [[x² | 2]], denn das ergibt abgeleitet x³ und nicht x².

**Wie integrierst du ∫ (x + 1)² dx?**

[[Klick]]

Zuerst so umformen, dass eine Summe von Potenzen dasteht, dann gliedweise integrieren:

| Integral | [[+]] umformen | [[+]] integriert |
| ∫ (x + 1)² dx | x² + 2x + 1 | [[x³ | 3]] + x² + x + C |
| ∫ x · (x − 3) dx | x² − 3x | [[x³ | 3]] − [[3x² | 2]] + C |
| ∫ [[x³ + 2x | x]] dx | x² + 2 | [[x³ | 3]] + 2x + C |
| ∫ [[6 | √x]] dx | 6 · x[[^−½]] | 12 · √x + C |

[[Klick]]

Probe jeweils durch Ableiten. Kontrollieren kannst du wie gewohnt mit Technologie.

**Kann man jede Funktion so integrieren?**

[[Klick]]

Nein. Zu f(x) = e[[^−x²]], der Glockenkurve, gibt es zwar Stammfunktionen, man kann sie aber nicht mit den bekannten Funktionen hinschreiben. GeoGebra antwortet mit einer Sonderfunktion. Wie man solche Integrale trotzdem berechnet, lernst du am Ende des Kapitels im Lernpfad „Numerisches Integrieren“.""")

A('Übung 4', ['m7-ir-umformen', 'm7-ir-fehler'])

T('Das Wichtigste auf einen Blick', """| Funktion bzw. Regel | Stammfunktion |
| xⁿ (n ≠ −1) | [[xⁿ⁺¹ | n + 1]] |
| [[1 | x²]], √x, ³√x | zuerst als Potenz: x⁻², x[[^½]], x[[^1/3]] |
| [[1 | x]] | ln(x) für x > 0 |
| eˣ | eˣ |
| sin(x) | −cos(x) |
| cos(x) | sin(x) |
| f(k · x) | [[1 | k]] · F(k · x) |
| Produkte, Quotienten | zuerst umformen |

**Typische Fehler:** ∫ [[1 | x²]] dx = ln(x²), Vorzeichen bei sin und cos vertauscht, bei f(k · x) mit k multipliziert statt dividiert, Produkte faktorweise integriert. Die **Probe durch Ableiten** deckt alle diese Fehler auf.""")

A('Selbsttest', ['m7-ir-st-2aus5', 'm7-ir-st-luecke', 'm7-ir-st-zuord', 'm7-ir-st-kaffee'])

PFADE.append({'id': 'v-m7-integrationsregeln', 'm': 7, 'v': 4,
              'neu': 'Fassung 4: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 3: mehr Abstand vor n ≠ −1 in der Potenzregel. Fassung 2: Brüche und Wurzeln kommen jetzt schon im Lernpfad „Stammfunktion und unbestimmtes Integral“ vor, hier nur noch als Wiederholung am Baum.',
              'titel': 'Integrationsregeln',
              'beschr': 'Wurzeln und Brüche als Potenzen integrieren, 1/x, eˣ, sin und cos, die Regel für f(k · x) und Umformen vor dem Integrieren (AN 4.2).',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 3  Bestimmtes Integral (AN 4.2, AN 4.3): Flächenfunktion, Hauptsatz, Fläche über und unter der x-Achse,
#    Rechenregeln, Grenze gesucht, Parameter gesucht. Nicht über Nullstellen hinweg integrieren (kommt in „Flächenberechnung“).
#    Keine Streifen/Ober- und Untersummen (Johannes 21:12, erst im Lernpfad „Numerisches Integrieren“).
# ---------------------------------------------------------------------------
GRUEN = '#2ecc71'
ROT = '#e74c3c'
g_ab = {'x': 'x', 'y': 'f(x)', 'xmin': 0, 'xmax': 3.5, 'xstep': 1, 'ymin': 0, 'ymax': 10, 'ystep': 2,
        'kurven': [{'name': 'f(x) = x²', 'f': 'x^2', 'von': 0, 'bis': 3.5,
                    'fuell': [{'von': 0, 'bis': 1, 'farbe': '#95a5a6', 'deck': 0.35}, {'von': 1, 'bis': 3, 'farbe': GRUEN, 'deck': 0.35}]}],
        'unter': 'Grau: A(1), die Fläche von 0 bis 1. Grün: die Fläche von 1 bis 3, also A(3) − A(1).'}
g_tor = {'x': 'x in m', 'y': 'f(x) in m', 'xmin': -3, 'xmax': 3, 'xstep': 1, 'ymin': -1, 'ymax': 5, 'ystep': 1,
         'kurven': [{'name': 'f(x) = 4 − x²', 'f': '4-x^2', 'von': -2.6, 'bis': 2.6, 'fuell': {'von': -2, 'bis': 2, 'farbe': GRUEN, 'deck': 0.35}}],
         'marken': [{'x': -2, 'y': 0, 't': '−2', 'pos': 'u'}, {'x': 2, 'y': 0, 't': '2', 'pos': 'u'}, {'x': 0, 'y': 4, 't': '(0 | 4)', 'pos': 'r'}],
         'unter': 'Das Scheunentor im Koordinatensystem: Boden auf der x-Achse, die y-Achse in der Mitte des Tors.'}
g_unter = {'x': 'x', 'y': 'f(x)', 'xmin': -1, 'xmax': 5, 'xstep': 1, 'ymin': -5, 'ymax': 2, 'ystep': 1,
           'kurven': [{'name': 'f(x) = x² − 4x', 'f': 'x^2-4*x', 'von': -0.6, 'bis': 4.6, 'fuell': {'von': 0, 'bis': 4, 'farbe': ROT, 'deck': 0.3}}],
           'unter': 'Zwischen 0 und 4 liegt der Graph unter der x-Achse. Diese Fläche zählt im Integral negativ (rot).'}

_s = []
T('Worum geht es?', """Das Tor einer alten Scheune hat die Form eines Parabelbogens: unten 4 m breit, in der Mitte 4 m hoch. Für ein neues Holztor braucht der Tischler den Flächeninhalt der Öffnung.

[[Bild scheune]]

Das Tor passt genau in ein Quadrat mit 4 m · 4 m = 16 m². **Schätze: Ist die Toröffnung größer oder kleiner als die Hälfte davon?**

[[Klick]]

Größer: Der Bogen ist oben breit. Wie groß genau, sagt dir das **bestimmte Integral**. Rechtecke und Dreiecke kannst du schon berechnen. Für den krummen Rand brauchst du die Stammfunktion. In diesem Lernpfad berechnest du Flächen zwischen einem Graphen und der x-Achse, auch unterhalb der x-Achse, und suchst Grenzen und Parameter, sodass eine Fläche einen vorgegebenen Inhalt hat.""")

T('Die Flächenfunktion', """Lass die rechte Grenze wandern: **A(x)** ist der Inhalt der Fläche zwischen dem Graphen von f und der x-Achse von 0 bis x. Bei zwei Funktionen kennst du A(x) aus der Unterstufe:

| f(x) | [[+]] Form der Fläche | [[++]] A(x) | [[+]] A′(x) |
| 2 | Rechteck, 2 hoch, x breit | 2 · x | 2 |
| x | Dreieck, x hoch, x breit | [[x · x | 2]] = [[x² | 2]] | x |

[[Klick]]

**Vergleiche A′(x) mit f(x). Was fällt dir auf?**

[[Klick]]

Es gilt A′(x) = f(x): Die Flächenfunktion ist eine **Stammfunktion** von f.

[[Animation flaechenfkt]]

Prüfe es in der Animation auch bei f(x) = x², wo der Rand krumm ist: Die Tangente an den Graphen von A hat an jeder Stelle die Steigung f(x₀). Die Fläche wächst umso schneller, je höher der Graph von f ist. Für f(x) = x² ist A(x) = [[x³ | 3]], zum Beispiel A(3) = 9.

> **Flächenfunktion**
> A(x) = Inhalt der Fläche zwischen dem Graphen von f und der x-Achse von 0 bis x
> ~ A′(x) = f(x)
> Die Flächenfunktion ist eine Stammfunktion von f. Das gilt für jede Funktion, deren Graph keine Sprünge hat (**Hauptsatz der Differential- und Integralrechnung**).""")

T('Das bestimmte Integral', """Wie groß ist die Fläche unter f(x) = x² zwischen x = 1 und x = 3?

[[Grafik 1]]

Von der Fläche bis 3 ziehst du die Fläche bis 1 ab: A(3) − A(1) = 9 − [[1 | 3]] = [[26 | 3]] ≈ 8,67.

[[Klick]]

Statt A darfst du **jede** Stammfunktion F nehmen. F unterscheidet sich von A nur um eine Konstante C, und die hebt sich beim Subtrahieren weg: F(3) − F(1) = (A(3) + C) − (A(1) + C) = A(3) − A(1).

> **Bestimmtes Integral**
> ~ [[∫ a bis b]] f(x) dx = F(b) − F(a)
> F ist irgendeine Stammfunktion von f. a heißt untere Grenze, b obere Grenze.
> Liegt der Graph von f zwischen a und b über der x-Achse, ist das bestimmte Integral der Inhalt der Fläche zwischen Graph und x-Achse.

Das Zeichen ∫ kennst du vom unbestimmten Integral. Beim bestimmten Integral kommt aber eine **Zahl** heraus, kein Term. Die Konstante C lässt du weg.

**Mit Technologie:** GeoGebra Integral(x^2, 1, 3), TI-Nspire ∫(x^2,x,1,3). Beide liefern [[26 | 3]] ≈ 8,67.""", [g_ab])

T('Das Scheunentor', """Leg das Koordinatensystem so, dass der Boden auf der x-Achse liegt und die y-Achse durch die Mitte des Tors geht. Dann beschreibt f(x) = 4 − x² den Bogen (x und f(x) in m). Die Nullstellen −2 und 2 sind die Grenzen.

[[Grafik 1]]

**Berechne den Inhalt der Toröffnung.**

[[Klick]]

| Schritt | Rechnung |
| Stammfunktion | F(x) = 4x − [[x³ | 3]] |
| obere Grenze | F(2) = 8 − [[8 | 3]] = [[16 | 3]] |
| untere Grenze | F(−2) = −8 + [[8 | 3]] = −[[16 | 3]] |
| Differenz | F(2) − F(−2) = [[16 | 3]] + [[16 | 3]] = [[32 | 3]] |

Die Toröffnung hat [[32 | 3]] ≈ 10,67 m².

[[Klick]]

**F(−2) ist negativ. Ist da etwas falsch?**

[[Klick]]

Nein. F(−2) ist keine Fläche, sondern nur ein Wert der Stammfunktion. Erst die Differenz F(2) − F(−2) ist die Fläche. Achte beim Einsetzen negativer Zahlen auf Klammern: (−2)³ = −8.

Und deine Schätzung? [[32 | 3]] ist genau [[2 | 3]] von 16. Jeder Parabelbogen füllt [[2 | 3]] des Rechtecks, in das er genau hineinpasst. Das wusste schon Archimedes vor über 2200 Jahren.""", [g_tor])

A('Übung 1', ['m7-bi-kette', 'm7-bi-nullstellen', 'm7-bi-ausdruck'])

T('Fläche unter der x-Achse', """**Kann ein bestimmtes Integral negativ sein?** Berechne [[∫ 0 bis 4]] (x² − 4x) dx.

[[Grafik 1]]

[[Klick]]

| Schritt | Rechnung |
| Stammfunktion | F(x) = [[x³ | 3]] − 2x² |
| Differenz | F(4) − F(0) = [[64 | 3]] − 32 − 0 = −[[32 | 3]] |

Das Integral ist −[[32 | 3]] ≈ −10,67, also negativ: Alle Funktionswerte zwischen 0 und 4 sind negativ.

[[Klick]]

Der Graph ist das Scheunentor, an der x-Achse gespiegelt und um 2 nach rechts verschoben. Die Fläche ist also wieder [[32 | 3]] ≈ 10,67. Eine Fläche ist nie negativ: Sie ist der **Betrag** des Integrals.

> **Graph unter der x-Achse**
> Liegt der Graph von f zwischen a und b unter der x-Achse, ist [[∫ a bis b]] f(x) dx negativ.
> Der Flächeninhalt ist dann der Betrag des Integrals, also das Integral ohne Minus.

In den Bildern ist eine Fläche, die im Integral positiv zählt, grün, eine Fläche, die negativ zählt, rot. In diesem Lernpfad liegt die Fläche zwischen a und b immer ganz über oder ganz unter der x-Achse. Was passiert, wenn der Graph dazwischen die x-Achse schneidet, lernst du im Lernpfad „Flächenberechnung“.""", [g_unter])

T('Rechenregeln', """Für bestimmte Integrale gelten dieselben Regeln wie beim Integrieren. Dazu kommen zwei Regeln für die Grenzen:

| Regel | Beispiel |
| Faktor bleibt stehen | [[∫ 0 bis 3]] 5x² dx = 5 · [[∫ 0 bis 3]] x² dx = 5 · 9 = 45 |
| Summe gliedweise | [[∫ 0 bis 3]] (x² + 1) dx = 9 + 3 = 12 |
| Grenzen vertauschen | [[∫ 3 bis 0]] x² dx = −9 |
| gleiche Grenzen | [[∫ 2 bis 2]] x² dx = 0 |

Beim Vertauschen der Grenzen rechnest du F(a) − F(b) statt F(b) − F(a): Das Vorzeichen dreht sich um.

**Es gilt [[∫ 1 bis 4]] f(x) dx = 6. Berechne [[∫ 1 bis 4]] (2 · f(x) + 1) dx.**

[[Klick]]

2 · 6 + [[∫ 1 bis 4]] 1 dx = 12 + 3 = 15. Achtung: Auch die 1 wird integriert. [[∫ 1 bis 4]] 1 dx = 4 − 1 = 3 ist die Fläche eines Rechtecks, 1 hoch und 3 breit.""")

A('Übung 2', ['m7-bi-negativ', 'm7-bi-regeln'])

T('Die Grenze ist gesucht', """In der Animation zur Flächenfunktion war für f(x) = x² die Fläche von 0 bis 3 genau 9. Jetzt umgekehrt:

**Wo muss die obere Grenze b liegen, damit [[∫ 0 bis b]] x² dx = 72 ist?**

[[Klick]]

Rechne das Integral mit b als oberer Grenze aus: [[∫ 0 bis b]] x² dx = [[b³ | 3]] − 0 = [[b³ | 3]]. Diesen Term setzt du gleich 72:

~ [[b³ | 3]] = 72 | · 3
~ b³ = 216 | ∛
~ b = 6

Probe: [[6³ | 3]] = [[216 | 3]] = 72 ✓. Doppelte Grenze, achtfache Fläche: 9 · 8 = 72.

> **Grenze gesucht**
> Integral mit der Grenze b als Variable ausrechnen,
> gleich dem vorgegebenen Wert setzen und die Gleichung nach b lösen.
> Nur Lösungen nehmen, die zur Aufgabe passen, z. B. b > 0.

**Mit Technologie:** GeoGebra Löse(Integral(x^2, 0, b) = 72, b), TI-Nspire solve(∫(x^2,x,0,b)=72,b).""")

T('Ein Parameter ist gesucht', """Jetzt steckt der Parameter in der Funktion: f(x) = a − x² mit a > 0. **Für welches a schließt der Graph mit der x-Achse eine Fläche mit dem Inhalt 36 ein?** Probier zuerst mit dem Regler.

[[Animation paramflaeche]]

[[Klick]]

Die Grenzen sind die Nullstellen. Sie hängen von a ab: a − x² = 0, also x = ±√a.

| Schritt | Rechnung |
| Stammfunktion | F(x) = a · x − [[x³ | 3]] |
| obere Grenze | F(√a) = a · √a − [[a · √a | 3]] = [[2 | 3]] · a · √a |
| untere Grenze | F(−√a) = −[[2 | 3]] · a · √a |
| Integral | [[4 | 3]] · a · √a |

[[Klick]]

Jetzt die Gleichung lösen: [[4 | 3]] · a · √a = 36, also a · √a = 27. Wegen 9 · √9 = 9 · 3 = 27 ist **a = 9**. Probe: f(x) = 9 − x² hat die Nullstellen ±3 und [[∫ −3 bis 3]] (9 − x²) dx = 18 − (−18) = 36 ✓

> **Parameter gesucht**
> 1. Grenzen bestimmen, oft die Nullstellen (sie können vom Parameter abhängen)
> 2. Integral mit dem Parameter ausrechnen
> 3. gleich dem vorgegebenen Flächeninhalt setzen und nach dem Parameter lösen

**Mit Technologie:** GeoGebra Löse(Integral(a - x^2, -sqrt(a), sqrt(a)) = 36, a) liefert a = 9.""")

A('Übung 3', ['m7-bi-grenze', 'm7-bi-param', 'm7-bi-param2'])

T('Das Wichtigste auf einen Blick', """| Was? | Formel oder Regel |
| Flächenfunktion | A(x) = Fläche von 0 bis x, A′(x) = f(x) |
| bestimmtes Integral | [[∫ a bis b]] f(x) dx = F(b) − F(a), eine Zahl |
| Graph über der x-Achse | Integral = Flächeninhalt |
| Graph unter der x-Achse | Integral negativ, Flächeninhalt = Betrag |
| Faktor, Summe | wie beim Integrieren, Konstanten mitintegrieren |
| Grenzen vertauschen | Vorzeichen dreht sich um |
| Grenze gesucht | Integral mit b ausrechnen, gleich dem Wert setzen, lösen |
| Parameter gesucht | Grenzen (Nullstellen) mit Parameter, Integral gleich dem Wert setzen, lösen |

**Technologie:** GeoGebra Integral(f, a, b), TI-Nspire ∫(f(x),x,a,b).

**Typische Fehler:** F(a) − F(b) statt F(b) − F(a), in f statt in F eingesetzt, Vorzeichenfehler bei negativen Grenzen wie F(−2), negatives Integral als Flächeninhalt angegeben, Konstante nicht mitintegriert ([[∫ 1 bis 4]] 1 dx = 3, nicht 1).""")

A('Selbsttest', ['m7-bi-st-2aus5', 'm7-bi-st-luecke', 'm7-bi-st-zuord', 'm7-bi-st-bauplatz'])

PFADE.append({'id': 'v-m7-bestimmtes-integral', 'm': 7, 'v': 2,
              'neu': 'Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Scheunentor (Parabelbogen) als Einstieg, Flächenfunktion mit Animation (A′ = f), Hauptsatz und bestimmtes Integral, Fläche unter der x-Achse, Rechenregeln, Grenze gesucht, Parameter gesucht (f(x) = a − x², Fläche 36), Selbsttest mit Bauplatz am Bach.',
              'titel': 'Bestimmtes Integral',
              'beschr': 'Flächenfunktion und Hauptsatz, bestimmtes Integral als Fläche zwischen Graph und x-Achse, Flächen unter der x-Achse, Rechenregeln, gesuchte Grenzen und Parameter (AN 4.2, AN 4.3).',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 4  Flächenberechnung (AN 4.3): Fläche über Nullstellen hinweg, Fläche zwischen zwei Graphen,
#    mehr als zwei Schnittstellen, zusammengesetzte Flächen, Parameter gesucht (Johannes 25.12., 21:00).
#    Keine Streifen/Ober- und Untersummen (erst im Lernpfad „Numerisches Integrieren“).
# ---------------------------------------------------------------------------
_s = []
GRAU = '#95a5a6'
g_hook = {'x': 'x', 'y': 'f(x)', 'xmin': -1, 'xmax': 4, 'xstep': 1, 'ymin': -2, 'ymax': 4, 'ystep': 1,
          'kurven': [{'name': 'f(x) = x² − 2x', 'f': 'x^2-2*x', 'von': -0.7, 'bis': 3.2,
                      'fuell': [{'von': 0, 'bis': 2, 'farbe': ROT, 'deck': 0.3}, {'von': 2, 'bis': 3, 'farbe': GRUEN, 'deck': 0.35}]}],
          'unter': 'Rot: Diese Fläche zählt im Integral negativ. Grün: Diese Fläche zählt positiv. Beide sind gleich groß.'}
g_logo = {'x': 'x in cm', 'y': 'y in cm', 'xmin': -3, 'xmax': 3, 'xstep': 1, 'ymin': -3, 'ymax': 5, 'ystep': 1,
          'kurven': [{'name': 'f(x) = 4 − x²', 'f': '4-x^2', 'von': -2.8, 'bis': 2.8,
                      'fuell': {'von': -2, 'bis': 2, 'zu': '0.5*x^2-2', 'farbe': GRUEN, 'deck': 0.35}},
                     {'name': 'g(x) = 0,5x² − 2', 'f': '0.5*x^2-2', 'von': -3, 'bis': 3}],
          'marken': [{'x': -2, 'y': 0, 't': '−2', 'pos': 'ul'}, {'x': 2, 'y': 0, 't': '2', 'pos': 'ur'}],
          'unter': 'Das Logo: die Linse zwischen dem Graphen von f (oben) und dem Graphen von g (unten). Die Graphen schneiden einander bei −2 und 2.'}
g_drei = {'x': 'x', 'y': 'y', 'xmin': -1.5, 'xmax': 1.5, 'xstep': 0.5, 'ymin': -1.5, 'ymax': 1.5, 'ystep': 0.5,
          'kurven': [{'name': 'f(x) = x³', 'f': 'x^3', 'von': -1.14, 'bis': 1.14,
                      'fuell': [{'von': -1, 'bis': 0, 'zu': 'x', 'farbe': GRUEN, 'deck': 0.35}, {'von': 0, 'bis': 1, 'zu': 'x', 'farbe': ROT, 'deck': 0.3}]},
                     {'name': 'g(x) = x', 'f': 'x', 'von': -1.5, 'bis': 1.5}],
          'unter': 'Grün: f liegt oben, das Integral von f − g ist positiv. Rot: g liegt oben, das Integral von f − g ist negativ.'}
g_zus = {'x': 'x', 'y': 'y', 'xmin': -0.5, 'xmax': 2.5, 'xstep': 0.5, 'ymin': -0.5, 'ymax': 2.5, 'ystep': 0.5,
         'kurven': [{'name': 'y = x²', 'f': 'x^2', 'von': -0.4, 'bis': 1.55, 'fuell': {'von': 0, 'bis': 1, 'farbe': GRUEN, 'deck': 0.35}},
                    {'name': 'y = −x + 2', 'f': '2-x', 'von': -0.3, 'bis': 2.4, 'fuell': {'von': 1, 'bis': 2, 'farbe': GRUEN, 'deck': 0.35}}],
         'marken': [{'x': 1, 'y': 1, 't': '(1 | 1)', 'pos': 'l'}],
         'unter': 'Die grüne Fläche: links begrenzt die Parabel, rechts die Gerade, unten die x-Achse.'}

T('Worum geht es?', """Im [[Lernpfad: Bestimmtes Integral]] lag die Fläche immer ganz über oder ganz unter der x-Achse. Jetzt schneidet der Graph die x-Achse.

[[Grafik 1]]

Du tippst in GeoGebra Integral(x^2 - 2x, 0, 3) ein und bekommst 0. **Ist die Fläche zwischen dem Graphen und der x-Achse von 0 bis 3 wirklich 0?**

[[Klick]]

Nein, im Bild siehst du zwei Flächen. Das Integral zählt die rote Fläche unter der x-Achse negativ und die grüne Fläche darüber positiv. Beide sind gleich groß, also heben sie sich auf.

In diesem Lernpfad berechnest du Flächen über Nullstellen hinweg, Flächen zwischen zwei Graphen und Flächen, die aus mehreren Teilen bestehen.""", [g_hook])

T('Fläche über Nullstellen hinweg', """Für den Flächeninhalt teilst du an den Nullstellen und berechnest jede Teilfläche einzeln.

[[Grafik 1]]

**1. Nullstellen:** x² − 2x = x · (x − 2) = 0, also x = 0 und x = 2. Von 0 bis 2 liegt der Graph unter der x-Achse, von 2 bis 3 darüber.

[[Klick]]

**2. Teilintegrale** mit der Stammfunktion F(x) = [[x³ | 3]] − x²:

~ I₁ = [[∫ 0 bis 2]] (x² − 2x) dx
~ = F(2) − F(0) = [[8 | 3]] − 4 − 0 = −[[4 | 3]]
~ I₂ = [[∫ 2 bis 3]] (x² − 2x) dx
~ = F(3) − F(2) = 0 − (−[[4 | 3]]) = [[4 | 3]]

[[Klick]]

**3. Flächeninhalt:** Das negative Teilintegral zählt ohne Minus.

~ A = [[4 | 3]] + [[4 | 3]] = [[8 | 3]] ≈ 2,67

> **Fläche über Nullstellen hinweg**
> 1. Nullstellen im Intervall berechnen und eine Skizze machen
> 2. an den Nullstellen teilen und jedes Teilintegral einzeln berechnen
> 3. die Beträge der Teilintegrale addieren (negative ohne Minus)

**Mit Technologie:** GeoGebra-CAS Löse(x^2 - 2x = 0, x) für die Nullstellen, dann Integral(x^2 - 2x, 0, 2) und Integral(x^2 - 2x, 2, 3). Zum Kontrollieren liefert Integral(abs(x^2 - 2x), 0, 3) gleich den Flächeninhalt [[8 | 3]], am TI-Nspire ∫(abs(x^2-2x),x,0,3).""", [g_hook])

A('Übung 1', ['m7-fb-teil', 'm7-fb-ausdruck', 'm7-fb-null'])

T('Fläche zwischen zwei Graphen', """Eine Firma lässt ihr Logo aus Blech schneiden. Es ist eine Linse zwischen den Graphen von f(x) = 4 − x² und g(x) = 0,5x² − 2 (in cm). **Wie viel Blech braucht ein Logo?**

[[Animation zwischenflaeche]]

Das Logo liegt teils über, teils unter der x-Achse. Schieb beide Graphen mit dem Regler nach oben, bis zwischen den Schnittstellen beide über der x-Achse liegen. **Wie berechnest du dann die grüne Fläche?**

[[Klick]]

Fläche unter f minus Fläche unter g (grau), also

~ A = [[∫ −2 bis 2]] f(x) dx − [[∫ −2 bis 2]] g(x) dx
~ = [[∫ −2 bis 2]] (f(x) − g(x)) dx

Beim Verschieben bleibt f(x) − g(x) = 6 − 1,5x² gleich, also bleibt auch die grüne Fläche gleich groß. Darum gilt die Formel überall, auch unter der x-Achse.

> **Fläche zwischen zwei Graphen**
> ~ A = [[∫ a bis b]] (f(x) − g(x)) dx
> a und b sind die Schnittstellen der beiden Graphen, f ist zwischen a und b der obere Graph.
> Wo die Graphen die x-Achse schneiden, spielt keine Rolle.""")

T('Das Logo berechnen', """[[Grafik 1]]

**1. Schnittstellen:** Setz f(x) = g(x).

~ 4 − x² = 0,5x² − 2 | + x² + 2
~ 6 = 1,5x² | : 1,5
~ 4 = x²
~ x₁ = −2, x₂ = 2

[[Klick]]

**2. Oberer Graph:** f(0) = 4 und g(0) = −2, also liegt f oben.

**3. Integral der Differenz:** f(x) − g(x) = 4 − x² − (0,5x² − 2) = 6 − 1,5x², eine Stammfunktion ist 6x − 0,5x³.

~ A = [[∫ −2 bis 2]] (6 − 1,5x²) dx
~ = (12 − 4) − (−12 + 4)
~ = 8 − (−8) = 16

[[Klick]]

Ein Logo braucht 16 cm² Blech.

**Typischer Fehler:** Klammer vergessen. 4 − x² − 0,5x² − 2 ist falsch, denn das Minus vor g(x) dreht beide Vorzeichen um: −(0,5x² − 2) = −0,5x² + 2.

**Mit Technologie:** GeoGebra-CAS f(x) := 4 - x^2 und g(x) := 0.5x^2 - 2, dann Löse(f(x) = g(x), x) und Integral(f(x) - g(x), -2, 2). TI-Nspire: solve(f(x)=g(x),x) und ∫(f(x)-g(x),x,-2,2).""", [g_logo])

A('Übung 2', ['m7-fb-gerade', 'm7-fb-zwei', 'm7-fb-oben'])

T('Mehr als zwei Schnittstellen', """Die Graphen von f(x) = x³ und g(x) = x schneiden einander dreimal. **Welchen Wert hat [[∫ −1 bis 1]] (x³ − x) dx?**

[[Grafik 1]]

[[Klick]]

Schnittstellen: x³ − x = x · (x² − 1) = 0, also x = −1, x = 0 und x = 1. Mit der Stammfunktion H(x) = [[x⁴ | 4]] − [[x² | 2]]:

| von … bis | [[+]] Teilintegral von f − g | [[++]] oben liegt |
| −1 bis 0 | H(0) − H(−1) = 0 − (−[[1 | 4]]) = [[1 | 4]] | f |
| 0 bis 1 | H(1) − H(0) = −[[1 | 4]] − 0 = −[[1 | 4]] | g |

[[Klick]]

Das ganze Integral ist [[1 | 4]] − [[1 | 4]] = 0, die Teile heben sich wieder auf. Der Flächeninhalt ist [[1 | 4]] + [[1 | 4]] = [[1 | 2]].

> **Mehr als zwei Schnittstellen**
> An einer Schnittstelle kann der obere Graph wechseln. Teile darum an allen Schnittstellen,
> berechne jedes Teilintegral von f − g und addiere die Beträge.
> Dann ist es egal, ob du f − g oder g − f integrierst.""", [g_drei])

T('Zusammengesetzte Flächen', """Die grüne Fläche wird von der Parabel y = x², der Geraden y = −x + 2 und der x-Achse begrenzt. **Warum ist [[∫ 0 bis 2]] (−x + 2 − x²) dx nicht ihr Flächeninhalt?**

[[Grafik 1]]

[[Klick]]

Die Formel für die Fläche zwischen zwei Graphen gilt nur von Schnittstelle zu Schnittstelle der beiden Graphen. Diese Fläche wird aber unten von der x-Achse begrenzt, oben links von der Parabel und oben rechts von der Geraden. Das Integral aus der Frage ergibt sogar −[[2 | 3]].

[[Klick]]

Teile dort, wo die obere Begrenzung wechselt: beim Schnittpunkt der Graphen. Aus x² = −x + 2 folgt x² + x − 2\u00a0=\u00a00, also x = 1 (x = −2 liegt nicht im Bild).

~ A₁ = [[∫ 0 bis 1]] x² dx = [[1 | 3]]
~ A₂ = [[∫ 1 bis 2]] (−x + 2) dx = [[1 | 2]]
~ A = [[1 | 3]] + [[1 | 2]] = [[5 | 6]] ≈ 0,83

A₂ ist ein Dreieck mit Grundlinie 1 und Höhe 1. Das geht auch ohne Integral: [[1 · 1 | 2]] = [[1 | 2]].

> **Zusammengesetzte Flächen**
> 1. Skizze machen, Schnittpunkte und Nullstellen berechnen
> 2. dort teilen, wo die obere oder die untere Begrenzung wechselt
> 3. Teilflächen einzeln berechnen und addieren (Dreiecke und Rechtecke auch ohne Integral)""", [g_zus])

A('Übung 3', ['m7-fb-drei', 'm7-fb-zusammen', 'm7-fb-param'])

T('Das Wichtigste auf einen Blick', """| Was? | Formel oder Regel |
| Fläche über Nullstellen hinweg | an den Nullstellen teilen, Beträge der Teilintegrale addieren |
| Fläche zwischen zwei Graphen | A = [[∫ a bis b]] (f(x) − g(x)) dx, a und b Schnittstellen, f oben |
| Nullstellen von f und g | spielen für die Fläche zwischen den Graphen keine Rolle |
| mehr als zwei Schnittstellen | an allen Schnittstellen teilen, Beträge addieren |
| zusammengesetzte Fläche | teilen, wo die Begrenzung wechselt, Teilflächen addieren |
| Parameter gesucht | Fläche mit dem Parameter berechnen, gleich dem Wert setzen, lösen |

**Technologie:** GeoGebra-CAS Löse(f(x) = g(x), x) und Integral(f(x) - g(x), a, b), TI-Nspire solve(f(x)=g(x),x) und ∫(f(x)-g(x),x,a,b). Kontrolle: Integral(abs(f(x) - g(x)), a, b).

**Typische Fehler:** über eine Nullstelle oder Schnittstelle hinweg integriert (die Teile heben sich auf), Klammer bei f(x) − g(x) vergessen, den unteren Graphen zuerst geschrieben (negatives Ergebnis), bei zusammengesetzten Flächen die Formel für zwei Graphen verwendet.""")

A('Selbsttest', ['m7-fb-st-2aus5', 'm7-fb-st-luecke', 'm7-fb-st-zuord', 'm7-fb-st-teich'])

PFADE.append({'id': 'v-m7-flaechenberechnung', 'm': 7, 'v': 2,
              'neu': 'Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Einstieg mit einem Integral, das 0 ergibt, obwohl der Graph Flächen einschließt, Fläche über Nullstellen hinweg, Fläche zwischen zwei Graphen mit Animation (beide Graphen verschieben, die Fläche bleibt gleich) und Logo, mehr als zwei Schnittstellen, zusammengesetzte Flächen, Parameter gesucht, Selbsttest mit Gartenteich.',
              'titel': 'Flächenberechnung',
              'beschr': 'Flächen über Nullstellen hinweg, Flächen zwischen zwei Graphen, mehr als zwei Schnittstellen, zusammengesetzte Flächen und gesuchte Parameter (AN 4.3).',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 5  Wegintegrale (AN 4.3): Weg = Fläche unter dem v-t-Graphen, roter Faden „konstant: multiplizieren,
#    veränderlich: integrieren“ (Johannes 25.12., 21:01 und 21:07), ohne Streifen (21:12).
#    Begründung über Stammfunktion und Hauptsatz: s′ = v, also ∫ v dt = s(b) − s(a).
# ---------------------------------------------------------------------------
_s = []
g_rad = {'x': 't in s', 'y': 'v in m/s', 'xmin': 0, 'xmax': 12, 'xstep': 2, 'ymin': 0, 'ymax': 8, 'ystep': 2,
         'kurven': [{'name': 'v = 6', 'f': '6', 'von': 0, 'bis': 10, 'fuell': {'von': 0, 'bis': 10, 'farbe': GRUEN, 'deck': 0.35}}],
         'marken': [{'x': 5, 'y': 3, 't': '6 · 10 = 60', 'punkt': False}],
         'unter': 'Die Radfahrerin fährt 10 s lang mit 6 m/s. Im v-t-Diagramm ist das ein Rechteck.'}
g_ball = {'x': 't in s', 'y': 'v in m/s', 'xmin': 0, 'xmax': 3.5, 'xstep': 0.5, 'ymin': -20, 'ymax': 20, 'ystep': 5,
          'kurven': [{'name': 'v(t) = 15 − 10t', 'f': '15-10*x', 'von': 0, 'bis': 3,
                      'fuell': [{'von': 0, 'bis': 1.5, 'farbe': GRUEN, 'deck': 0.35}, {'von': 1.5, 'bis': 3, 'farbe': ROT, 'deck': 0.3}]}],
          'unter': 'Grün: Der Ball fliegt hinauf (v > 0). Rot: Er fällt wieder hinunter (v < 0).'}
g_eauto = {'x': 't in s', 'y': 'a in m/s²', 'xmin': 0, 'xmax': 10, 'xstep': 1, 'ymin': 0, 'ymax': 5, 'ystep': 1,
           'kurven': [{'name': 'a(t) = 4 − 0,5t', 'f': '4-0.5*x', 'von': 0, 'bis': 8, 'fuell': {'von': 0, 'bis': 8, 'farbe': GRUEN, 'deck': 0.35}}],
           'unter': 'Die Fläche unter dem a-t-Graphen ist die Zunahme der Geschwindigkeit.'}

T('Worum geht es?', """Eine Radfahrerin fährt 10 Sekunden lang gleichmäßig mit 6 m/s. Aus der Unterstufe weißt du: Weg = Geschwindigkeit · Zeit, also 6 m/s · 10 s = 60 m.

[[Grafik 1]]

**Wo siehst du die 60 m im Geschwindigkeit-Zeit-Diagramm?**

[[Klick]]

Als Fläche: Unter dem Graphen liegt ein Rechteck, 10 breit und 6 hoch. Sein Flächeninhalt ist 10 · 6 = 60.

Aber kaum etwas fährt lange gleichmäßig. Eine Straßenbahn fährt an, wird schneller und bremst wieder. In diesem Lernpfad berechnest du Wege bei veränderlicher Geschwindigkeit: mit dem Integral.""", [g_rad])

T('Weg = Fläche unter dem Graphen', """Eine Straßenbahn fährt von Haltestelle A nach Haltestelle B. Ihre Geschwindigkeit ist v(t) = 0,6t − 0,01t² (t in s, v in m/s), die Fahrt dauert 60 s.

[[Animation bimfahrt]]

Spiel die Fahrt ab. **Was haben die grüne Fläche und der Weg der Bim gemeinsam?**

[[Klick]]

Sie sind immer gleich groß. Das ist kein Zufall: Aus dem [[Lernpfad: Stammfunktion und unbestimmtes Integral]] weißt du, dass s′(t) = v(t) gilt. Der Weg s ist also eine Stammfunktion von v, und nach dem Hauptsatz ist

~ [[∫ a bis b]] v(t) dt = s(b) − s(a)

der Weg zwischen den Zeitpunkten a und b.

> **Weg aus der Geschwindigkeit**
> | | Unter\u00adstufe | jetzt |
> | v | konstant | verän\u00adderlich |
> | s | v · t | [[∫ a bis b]] v(t) dt |
> | Fläche | Rechteck | unter dem Graphen |""")

T('Die Fahrt der Bim berechnen', """**Wie weit sind die beiden Haltestellen voneinander entfernt?**

[[Klick]]

Eine Stammfunktion von v ist s(t) = 0,3t² − [[t³ | 300]].

~ s = [[∫ 0 bis 60]] (0,6t − 0,01t²) dt
~ = s(60) − s(0)
~ = 1080 − 720 − 0 = 360

Die Haltestellen sind 360 m voneinander entfernt.

[[Klick]]

**Mit welcher gleichbleibenden Geschwindigkeit wäre eine Bim in derselben Zeit gleich weit gekommen?**

[[Klick]]

360 m in 60 s, also [[360 m | 60 s]] = 6 m/s. Das ist die **mittlere Geschwindigkeit**. In der Animation zeigt der Knopf „Rechteck mit gleicher Fläche“ das Rechteck 6 · 60 = 360. Es ist so groß wie die ganze Fläche unter dem Graphen.

> **Mittlere Geschwindigkeit im Zeitintervall [a; b]**
> ~ mittlere Geschwindigkeit = [[Weg | Zeit]] = [[1 | b − a]] · [[∫ a bis b]] v(t) dt

**Mit Technologie:** GeoGebra-CAS Integral(0.6t - 0.01t^2, t, 0, 60), TI-Nspire ∫(0.6t-0.01t^2,t,0,60). Bei einer anderen Variablen als x musst du sie angeben.""")

A('Übung 1', ['m7-wi-bremsen', 'm7-wi-trapez', 'm7-wi-ausdruck'])

T('Hinauf und wieder hinunter', """Ein Ball wird mit 15 m/s senkrecht nach oben geworfen und nach 3 s in derselben Höhe wieder gefangen. Mit g ≈ 10 m/s² ist seine Geschwindigkeit v(t) ≈ 15 − 10t (nach oben positiv). **Welchen Wert hat [[∫ 0 bis 3]] v(t) dt, und welchen Weg hat der Ball zurückgelegt?**

[[Grafik 1]]

[[Klick]]

Bei t = 1,5 s ist v = 0: Dort ist der Ball oben und kehrt um. Danach ist v negativ, er fällt. Mit der Stammfunktion s(t) = 15t − 5t²:

~ [[∫ 0 bis 1,5]] v(t) dt = 22,5 − 11,25 = 11,25
~ [[∫ 1,5 bis 3]] v(t) dt = 0 − 11,25 = −11,25

[[Klick]]

Das ganze Integral ist 11,25 − 11,25 = 0: Der Ball ist wieder dort, wo er losgeflogen ist. Zurückgelegt hat er 11,25 m hinauf und 11,25 m hinunter, zusammen 22,5 m.

> **Ortsänderung und zurückgelegter Weg**
> [[∫ a bis b]] v(t) dt ist die **Ortsänderung**: Zeiten mit v(t) < 0 (Bewegung zurück) zählen negativ.
> Den **zurückgelegten Weg** bekommst du wie bei der Flächenberechnung: an den Nullstellen von v teilen und die Beträge addieren.
> Bewegt sich der Körper nur in eine Richtung (v ≥ 0), sind beide gleich.""", [g_ball])

T('Von der Beschleunigung zur Geschwindigkeit', """Dasselbe gilt eine Stufe tiefer: Die Beschleunigung a(t) ist die Änderungsrate der Geschwindigkeit. Ein E-Auto fährt mit 5 m/s und beschleunigt dann 8 s lang mit a(t) = 4 − 0,5t (t in s, a in m/s²). **Wie schnell ist es danach?**

[[Grafik 1]]

[[Klick]]

~ [[∫ 0 bis 8]] (4 − 0,5t) dt = (32 − 16) − 0 = 16

Die Geschwindigkeit nimmt um 16 m/s zu: 5 + 16 = 21 m/s, das sind 75,6 km/h. Die Einheit passt: m/s² · s = m/s. Die Fläche ist ein Dreieck, auch so geht es: [[8 · 4 | 2]] = 16.

> **Was die Fläche unter dem Graphen bedeutet**
> | Graph | Fläche darunter | Einheit |
> | v(t) | Ortsänderung, s(b)\u00a0−\u00a0s(a) | m |
> | a(t) | Geschwindigkeits\u00adänderung, v(b)\u00a0−\u00a0v(a) | m/s |""", [g_eauto])

A('Übung 2', ['m7-wi-stein', 'm7-wi-zug', 'm7-wi-bedeutung'])

T('Die Zeit ist gesucht', """Ein Auto bremst von 20 m/s mit v(t) = 20 − 2t (t in s, v in m/s), nach 10 s steht es. **Nach wie vielen Sekunden hat es 75 m zurückgelegt?**

[[Klick]]

Rechne das Integral mit der oberen Grenze b aus und setz es gleich 75:

~ [[∫ 0 bis b]] (20 − 2t) dt = 20b − b²
~ 20b − b² = 75 | − 75, · (−1)
~ b² − 20b + 75 = 0
~ b₁ = 5, b₂ = 15

[[Klick]]

Nur b = 5 passt: Nach 10 s steht das Auto, die Formel v(t) = 20 − 2t gilt nur bis dahin. Das Auto hat nach 5 s 75 m zurückgelegt.

> **Zeit gesucht**
> 1. Integral mit der Grenze b ausrechnen
> 2. gleich dem vorgegebenen Weg setzen und nach b lösen
> 3. Lösungen im Sachzusammenhang prüfen (gilt die Formel zu dieser Zeit?)""")

A('Übung 3', ['m7-wi-grenze', 'm7-wi-aufzug'])

T('Das Wichtigste auf einen Blick', """| Was? | Formel oder Regel |
| v konstant (Unterstufe) | s = v · t, Rechteck im v-t-Diagramm |
| v veränderlich | Ortsänderung = [[∫ a bis b]] v(t) dt = s(b) − s(a), Fläche unter dem Graphen |
| Bewegung zurück (v < 0) | zählt im Integral negativ |
| zurückgelegter Weg | an den Nullstellen von v teilen, Beträge addieren |
| mittlere Geschwindigkeit | [[1 | b − a]] · [[∫ a bis b]] v(t) dt |
| Beschleunigung | [[∫ a bis b]] a(t) dt = v(b) − v(a), Änderung der Geschwindigkeit |
| Zeit gesucht | Integral mit b gleich dem Weg setzen, Lösungen prüfen |

**Technologie:** GeoGebra-CAS Integral(v(t), t, a, b), TI-Nspire ∫(v(t),t,a,b).

**Typische Fehler:** v(b) − v(a) statt Integral gerechnet, Ortsänderung und zurückgelegten Weg verwechselt, Lösungen außerhalb des Zeitraums nicht verworfen, a-t-Fläche als Weg gedeutet.""")

A('Selbsttest', ['m7-wi-st-2aus5', 'm7-wi-st-luecke', 'm7-wi-st-zuord', 'm7-wi-st-drohne'])

PFADE.append({'id': 'v-m7-wegintegrale', 'm': 7, 'v': 1,
              'neu': 'Fassung 1: Radfahrerin mit konstanter Geschwindigkeit (Rechteck), Straßenbahn zwischen zwei Haltestellen mit Animation (die Fläche wächst wie der Weg), mittlere Geschwindigkeit, Wurf nach oben (Ortsänderung und zurückgelegter Weg), von der Beschleunigung zur Geschwindigkeit, Zeit gesucht, Selbsttest mit Drohne.',
              'titel': 'Wegintegrale',
              'beschr': 'Weg als Fläche unter dem Geschwindigkeit-Zeit-Graphen: konstant multiplizieren, veränderlich integrieren, Ortsänderung und zurückgelegter Weg, mittlere Geschwindigkeit, Geschwindigkeitsänderung aus der Beschleunigung (AN 4.3).',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 6  Volumsintegrale: Volumen = Fläche unter dem Graphen der Querschnittsfläche A(x), roter Faden
#    „konstant: multiplizieren, veränderlich: integrieren“ (Johannes 25.12., 21:03 und 21:07), ohne Streifen (21:12).
#    Zuerst allgemein (Vase, Pyramide), dann Drehkörper um die x-Achse, Füllhöhe nur am Rande (21:04).
# ---------------------------------------------------------------------------
_s = []
g_glas = {'x': 'x in cm', 'y': 'A in cm²', 'xmin': 0, 'xmax': 12, 'xstep': 2, 'ymin': 0, 'ymax': 40, 'ystep': 10,
          'kurven': [{'name': 'A = 30', 'f': '30', 'von': 0, 'bis': 10, 'fuell': {'von': 0, 'bis': 10, 'farbe': GRUEN, 'deck': 0.35}}],
          'marken': [{'x': 5, 'y': 15, 't': '30 · 10 = 300', 'punkt': False}],
          'unter': 'Das zylindrische Glas hat in jeder Höhe x dieselbe Querschnittsfläche A = 30 cm².'}
g_pyr = {'x': 'x in m', 'y': 'A in m²', 'xmin': 0, 'xmax': 7, 'xstep': 1, 'ymin': 0, 'ymax': 40, 'ystep': 5,
         'kurven': [{'name': 'A(x) = (6 − x)²', 'f': '(6-x)^2', 'von': 0, 'bis': 6, 'fuell': {'von': 0, 'bis': 6, 'farbe': GRUEN, 'deck': 0.35}},
                    {'name': 'Quader', 'p': [[0, 36], [6, 36], [6, 0]], 'farbe': '#d35400', 'strich': '7 5'}],
         'marken': [{'x': 1.3, 'y': 8, 't': '72', 'punkt': False}],
         'unter': 'Grün: die Fläche unter dem Graphen von A, das Volumen der Pyramide (72). Orange gestrichelt: das Rechteck 36 · 6 = 216, das Volumen eines Quaders.'}
g_wein = {'x': 'x in cm', 'y': 'y in cm', 'xmin': 0, 'xmax': 9, 'xstep': 1, 'ymin': -5, 'ymax': 5, 'ystep': 1,
          'kurven': [{'name': 'f(x) = √(2x)', 'f': 'sqrt(2*x)', 'von': 0, 'bis': 8,
                      'fuell': {'von': 0, 'bis': 5.657, 'zu': '-sqrt(2*x)', 'farbe': '#8e44ad', 'deck': 0.3}},
                     {'f': '-sqrt(2*x)', 'von': 0, 'bis': 8, 'farbe': '#7f8c8d', 'strich': '6 4'}],
          'unter': 'Das Weinglas liegt hier auf der Seite, x ist die Höhe über dem tiefsten Punkt. Violett: das halbe Volumen, bis zur Höhe 5,66 cm.'}

T('Worum geht es?', """Ein zylindrisches Glas hat eine Grundfläche von 30 cm². Steht das Wasser 10 cm hoch, sind 30 cm² · 10 cm = 300 cm³ drin. Volumen = Grundfläche · Höhe, das kennst du aus der Unterstufe.

Schneidest du das Glas in einer Höhe x waagrecht durch, ist die Schnittfläche immer 30 cm². Diese Fläche heißt **Querschnittsfläche** A(x). Das Diagramm zeigt sie für jede Höhe x.

[[Grafik 1]]

**Wo siehst du die 300 cm³ im Diagramm?**

[[Klick]]

Als Fläche: Unter dem Graphen liegt ein Rechteck, 10 breit und 30 hoch. Sein Flächeninhalt ist 10 · 30 = 300.

Eine Vase, eine Pyramide oder ein Fass ist aber nicht überall gleich breit. In diesem Lernpfad berechnest du Volumen bei veränderlicher Querschnittsfläche mit dem Integral, zum Schluss auch von Drehkörpern.""", [g_glas])

T('Volumen = Fläche unter dem Graphen', """Jetzt wird eine bauchige Vase gefüllt. Ihre Querschnittsfläche ändert sich mit der Höhe: Wo die Vase breit ist, ist auch die Wasseroberfläche groß.

[[Animation vasefuellen]]

Spiel das Füllen ab. **Was haben die grüne Fläche und das eingefüllte Wasser gemeinsam?**

[[Klick]]

Sie sind immer gleich groß. Das ist kein Zufall: Steigt das Wasser um ein kleines Stück Δx, kommt eine dünne Wasserschicht dazu. Sie ist fast ein Zylinder mit der Grundfläche A(x), also ist ΔV ≈ A(x) · Δx und [[ΔV | Δx]] ≈ A(x). Für Δx → 0 wird daraus V′(x) = A(x): Das Volumen ist eine Stammfunktion der Querschnittsfläche. Nach dem Hauptsatz ist

~ [[∫ a bis b]] A(x) dx = V(b) − V(a)

das Volumen zwischen den Höhen a und b.

> **Volumen aus der Querschnittsfläche**
> | | Unter\u00adstufe | jetzt |
> | A | konstant | verän\u00adderlich |
> | V | G · h | [[∫ a bis b]] A(x) dx |
> | Fläche | Rechteck | unter dem Graphen |""")

T('Woher kommt das Drittel?', """Für das Volumen einer Pyramide hast du in der Unterstufe V = [[G · h | 3]] gelernt. **Woher kommt das Drittel?** Rechne nach, an einer Pyramide mit quadratischer Grundfläche 6 m × 6 m und der Höhe 6 m.

[[Bild pyramide]]

[[Klick]]

In der Höhe x ist der Querschnitt ein Quadrat. Seine Seitenlänge nimmt gleichmäßig ab, von 6 m am Boden bis 0 an der Spitze: Mit jedem Meter Höhe wird sie um 1 m kürzer, sie ist also 6 − x. Damit ist A(x) = (6 − x)² = 36 − 12x + x², und eine Stammfunktion ist V(x) = 36x − 6x² + [[x³ | 3]].

~ V = [[∫ 0 bis 6]] (36 − 12x + x²) dx
~ = 216 − 216 + 72 − 0 = 72

[[Klick]]

Die Pyramide hat 72 m³. Die Formel aus der Unterstufe gibt dasselbe: [[36 · 6 | 3]] = 72. Im Diagramm siehst du das Drittel: Die Fläche unter dem Graphen von A ist ein Drittel des Rechtecks 36 · 6 = 216. So viel hätte ein Quader mit derselben Grundfläche und Höhe.

[[Grafik 1]]

**Mit Technologie:** GeoGebra-CAS Integral((6 - x)^2, x, 0, 6), TI-Nspire ∫((6-x)^2,x,0,6).""", [g_pyr])

A('Übung 1', ['m7-vi-trog', 'm7-vi-silo', 'm7-vi-ausdruck'])

T('Drehkörper', """Dreht sich der Graph einer Funktion f um die x-Achse, entsteht ein **Drehkörper** (auch Rotationskörper). Aus der Geraden f(x) = 0,5x zwischen 0 und 6 wird so ein Kegel.

[[Animation drehkoerper]]

Dreh den Graphen ganz herum und verschieb dann den Querschnitt. Probier auch die anderen Körper aus. **Welche Form hat der Querschnitt an der Stelle x, und wie groß ist seine Fläche?**

[[Klick]]

Der Punkt (x | f(x)) läuft auf einem Kreis um die x-Achse. Der Querschnitt ist also ein Kreis mit dem Radius f(x), seine Fläche ist A(x) = π · f(x)². Das setzt du in V = ∫ A(x) dx ein:

> **Volumen eines Drehkörpers (Drehung um die x-Achse)**
> ~ V = π · [[∫ a bis b]] f(x)² dx
> Zuerst quadrieren, dann integrieren. Den Faktor π darfst du vor das Integral schreiben.""")

T('Der Kegel', """**Wie groß ist das Volumen des Kegels aus der Animation (f(x) = 0,5x, 0 ≤ x ≤ 6)?**

[[Klick]]

~ V = π · [[∫ 0 bis 6]] (0,5x)² dx
~ = π · [[∫ 0 bis 6]] 0,25x² dx
~ = π · ([[0,25 · 6³ | 3]] − 0)
~ = 18π ≈ 56,55

Achtung: (0,5x)² = 0,25x², nicht 0,5x². Der Kegel hat den Radius r = f(6) = 3 und die Höhe h = 6. Die Formel aus der Unterstufe gibt dasselbe: [[3² · π · 6 | 3]] = 18π.

[[Klick]]

**Das geht auch allgemein.** Ein Kegel mit Radius r und Höhe h entsteht durch Drehung von f(x) = [[r | h]] · x zwischen 0 und h:

~ V = π · [[∫ 0 bis h]] [[r² | h²]] · x² dx
~ = π · [[r² | h²]] · [[h³ | 3]]
~ = [[r² · π · h | 3]]

So kommt das Drittel in die Kegelformel.

**Mit Technologie:** GeoGebra-CAS pi * Integral((0.5x)^2, x, 0, 6), TI-Nspire π·∫((0.5x)^2,x,0,6).""")

A('Übung 2', ['m7-vi-paraboloid', 'm7-vi-kugel', 'm7-vi-formel'])

T('Wie hoch steht der Wein?', """Das Innere eines Weinglases entsteht durch Drehung von f(x) = √(2x) um die x-Achse, 0 ≤ x ≤ 8 (x und f(x) in cm). Stell dir das Glas aufgestellt vor: x ist die Höhe über dem tiefsten Punkt. In der Animation zum Drehkörper findest du es unter „Glas“. **Wie hoch steht der Wein, wenn das Glas halb voll ist?**

[[Klick]]

Wegen f(x)² = 2x ist das Volumen bis zur Höhe b

~ V(b) = π · [[∫ 0 bis b]] 2x dx = π · b²

Ganz voll sind es V(8) = 64π ≈ 201 cm³, halb voll also 32π:

~ π · b² = 32π | : π
~ b² = 32
~ b = √32 ≈ 5,66

[[Klick]]

Der Wein steht etwa 5,7 cm hoch, deutlich höher als bei der halben Glashöhe 4 cm. Bei 4 cm wäre nur π · 4² = 16π im Glas, ein Viertel: Unten ist das Glas schmal, oben passt viel mehr hinein.

[[Grafik 1]]""", [g_wein])

A('Übung 3', ['m7-vi-fuellhoehe', 'm7-vi-param', 'm7-vi-fass'])

T('Das Wichtigste auf einen Blick', """| Was? | Formel oder Regel |
| Querschnitt konstant (Unterstufe) | V = G · h, Rechteck unter dem Graphen von A |
| Querschnitt veränderlich | V = [[∫ a bis b]] A(x) dx, Fläche unter dem Graphen von A |
| Pyramide, Kegel | das Drittel in V = [[G · h | 3]] kommt aus dem Integral |
| Drehkörper um die x-Achse | Querschnitt ist ein Kreis: A(x) = π · f(x)², V = π · [[∫ a bis b]] f(x)² dx |
| Füllhöhe gesucht | Volumen bis zur Höhe b gleich dem gegebenen Volumen setzen, nach b lösen |

**Immer dieselbe Idee:** Wo du in der Unterstufe multipliziert hast, integrierst du jetzt bei veränderlichen Größen.

| Unterstufe (konstant) | jetzt (veränderlich) |
| s = v · t | s = [[∫ a bis b]] v(t) dt |
| V = G · h | V = [[∫ a bis b]] A(x) dx |

**Technologie:** GeoGebra-CAS Integral(A(x), x, a, b) bzw. pi * Integral(f(x)^2, x, a, b), TI-Nspire ∫(A(x),x,a,b) bzw. π·∫(f(x)^2,x,a,b).

**Typische Fehler:** (0,5x)² als 0,5x² gerechnet, π vergessen, zuerst integriert und dann quadriert, cm³ und Liter verwechselt (1 l = 1 dm³ = 1000 cm³), „halbe Höhe = halbes Volumen“ angenommen.""")

A('Selbsttest', ['m7-vi-st-2aus5', 'm7-vi-st-luecke', 'm7-vi-st-zuord', 'm7-vi-st-glas'])

PFADE.append({'id': 'v-m7-volumsintegrale', 'm': 7, 'v': 1,
              'neu': 'Fassung 1: zylindrisches Glas als Rechteck unter dem Graphen der Querschnittsfläche, Vase füllen mit Animation (die Fläche wächst wie die Wassermenge), Pyramide (woher das Drittel kommt), Drehkörper mit Animation, Kegelformel hergeleitet, Füllhöhe im Weinglas, Selbsttest mit Trinkglas.',
              'titel': 'Volumsintegrale',
              'beschr': 'Volumen als Fläche unter dem Graphen der Querschnittsfläche: konstant multiplizieren, veränderlich integrieren, Pyramide und Kegel, Drehkörper bei Drehung um die x-Achse, Füllhöhen.',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 7  Integrale über Änderungsraten (AN 4.3): Energie = ∫ Leistung dt, Arbeit = ∫ Kraft ds, Wassermenge = ∫ Zuflussrate dt
#    (Johannes 25.12., 21:06; Regentank „eher dann am Ende bei Integral über Zuflussraten“, 21:58). Roter Faden 21:07,
#    ohne Streifen (21:12). Am Ende die ganze Tabelle „Unterstufe → jetzt“.
# ---------------------------------------------------------------------------
_s = []
g_heiz = {'x': 't in h', 'y': 'P in kW', 'xmin': 0, 'xmax': 4, 'xstep': 1, 'ymin': 0, 'ymax': 3, 'ystep': 1,
          'kurven': [{'name': 'P = 2', 'f': '2', 'von': 0, 'bis': 3, 'fuell': {'von': 0, 'bis': 3, 'farbe': GRUEN, 'deck': 0.35}}],
          'marken': [{'x': 1.5, 'y': 1, 't': '2 · 3 = 6', 'punkt': False}],
          'unter': 'Der Heizlüfter hat 3 Stunden lang dieselbe Leistung P = 2 kW.'}
g_pv = {'x': 't in h ab 6 Uhr', 'y': 'P in kW', 'xmin': 0, 'xmax': 12, 'xstep': 2, 'ymin': 0, 'ymax': 8, 'ystep': 1,
        'kurven': [{'name': 'P(t) = 0,2t · (12 − t)', 'f': '0.2*x*(12-x)', 'von': 0, 'bis': 12, 'fuell': {'von': 0, 'bis': 12, 'farbe': GRUEN, 'deck': 0.35}}],
        'unter': 'Leistung der Photovoltaikanlage. Zu Mittag (t = 6, also 12 Uhr) ist sie mit 7,2 kW am größten.'}
g_feder = {'x': 's in m', 'y': 'F in N', 'xmin': 0, 'xmax': 0.6, 'xstep': 0.1, 'ymin': 0, 'ymax': 250, 'ystep': 50,
           'kurven': [{'name': 'F(s) = 400s', 'f': '400*x', 'von': 0, 'bis': 0.6, 'fuell': {'von': 0, 'bis': 0.5, 'farbe': GRUEN, 'deck': 0.35}}],
           'unter': 'Die nötige Kraft wächst gleichmäßig mit der Dehnung s.'}
g_regen = {'x': 't in min', 'y': 'z in L/min', 'xmin': 0, 'xmax': 22, 'xstep': 2, 'ymin': 0, 'ymax': 35, 'ystep': 5,
           'kurven': [{'name': 'z(t) = 6t − 0,3t²', 'f': '6*x-0.3*x^2', 'von': 0, 'bis': 20, 'fuell': {'von': 0, 'bis': 20, 'farbe': GRUEN, 'deck': 0.35}}],
           'unter': 'Zuflussrate während des Regenschauers. Nach 10 Minuten ist sie mit 30 Litern pro Minute am größten.'}

T('Worum geht es?', """Ein Heizlüfter mit einer Leistung von 2 kW läuft 3 Stunden lang. Aus der Unterstufe weißt du: Energie = Leistung · Zeit, also W = 2 kW · 3 h = 6 kWh.

[[Grafik 1]]

**Wo siehst du die 6 kWh im Leistung-Zeit-Diagramm?**

[[Klick]]

Als Fläche: Unter dem Graphen liegt ein Rechteck, 3 breit und 2 hoch, also 6.

Das kennst du schon vom Weg (s = v · t) und vom Volumen (V = G · h). In diesem Lernpfad kommen Energie, Arbeit und Wassermengen dazu, jeweils mit veränderlicher Leistung, Kraft oder Zuflussrate. Am Ende siehst du: Es ist immer dasselbe.""", [g_heiz])

T('Energie aus der Leistung', """Eine Photovoltaikanlage auf einem Hausdach liefert an einem sonnigen Sommertag zwischen 6 und 18 Uhr die Leistung P(t) = 0,2t · (12 − t) (t in Stunden ab 6 Uhr, P in kW). **Wie viel Energie liefert sie an diesem Tag?**

[[Grafik 1]]

[[Klick]]

Die Leistung gibt an, wie schnell Energie geliefert wird: P ist die Änderungsrate der Energie, W′(t) = P(t). Wie beim Weg ist die Energie also eine Stammfunktion der Leistung, und die Fläche unter dem Graphen ist die Energie. Mit P(t) = 2,4t − 0,2t² und der Stammfunktion W(t) = 1,2t² − [[t³ | 15]]:

~ W = [[∫ 0 bis 12]] (2,4t − 0,2t²) dt
~ = 172,8 − 115,2 − 0 = 57,6

Die Anlage liefert an diesem Tag 57,6 kWh. Die Einheit passt: kW · h = kWh.

[[Klick]]

**Mit welcher gleichbleibenden Leistung hätte sie in den 12 Stunden gleich viel geliefert?**

[[Klick]]

57,6 kWh : 12 h = 4,8 kW. Das ist die **mittlere Leistung**. Ein Rechteck, 12 breit und 4,8 hoch, hat dieselbe Fläche wie die Fläche unter dem Graphen.

> **Energie aus der Leistung**
> | | Unter\u00adstufe | jetzt |
> | P | konstant | verän\u00adderlich |
> | W | P · t | [[∫ a bis b]] P(t) dt |
> | Fläche | Rechteck | unter dem Graphen |""", [g_pv])

A('Übung 1', ['m7-ra-laden', 'm7-ra-deutung', 'm7-ra-pvparam'])

T('Arbeit aus der Kraft', """Auch die Arbeit ist in der Unterstufe ein Produkt: Wirkt eine konstante Kraft F in Wegrichtung, ist die Arbeit W = F · s. Beim Dehnen einer Feder wird die nötige Kraft aber immer größer.

Ein Expander (ein Trainingsgerät mit Federn) braucht für jeden Zentimeter Dehnung 4 N mehr Kraft: F(s) = 400s (s in m, F in N). **Wie viel Arbeit ist nötig, um ihn 0,5 m weit zu dehnen?**

[[Grafik 1]]

[[Klick]]

Am Ende sind es F(0,5) = 200 N. 200 N · 0,5 m = 100 J wäre aber zu viel: Am Anfang ist die Kraft viel kleiner. Die Kraft ist die Änderungsrate der Arbeit nach dem Weg, W′(s) = F(s). Wie bei Weg und Energie ist die Arbeit also die Fläche unter dem Graphen:

~ W = [[∫ 0 bis 0,5]] 400s ds = 200 · 0,5² − 0 = 50

Es sind 50 J. Das ist die Fläche des Dreiecks: [[0,5 · 200 | 2]] = 50. Die Einheit passt: N · m = J.

[[Klick]]

Allgemein, mit der Federkonstante k: W = [[∫ 0 bis s]] k · x dx = [[k · s² | 2]]. Diese Formel für die Spannenergie kennst du vielleicht aus der Physik.

> **Arbeit aus der Kraft**
> | | Unter\u00adstufe | jetzt |
> | F | konstant | verän\u00adderlich |
> | W | F · s | [[∫ a bis b]] F(s) ds |
> | Fläche | Rechteck | unter dem Graphen |""", [g_feder])

A('Übung 2', ['m7-ra-feder', 'm7-ra-bogen', 'm7-ra-einheit'])

T('Wasser im Tank', """Am Fallrohr eines Hauses misst ein Durchflussmesser, wie viel Regenwasser pro Minute in einen Tank fließt: die **Zuflussrate** z(t).

[[Bild regentank]]

Bei einem Regenschauer ist z(t) = 6t − 0,3t² (t in min, z in Liter pro Minute, 0 ≤ t ≤ 20). Nach 10 Minuten zeigt der Durchflussmesser 30 Liter pro Minute, das ist der stärkste Zufluss. Vor dem Schauer sind 150 Liter im Tank. **Wie viel Wasser ist nach dem Schauer im Tank?**

[[Grafik 1]]

[[Klick]]

Die Zuflussrate ist die Änderungsrate der Wassermenge. Das Integral sagt also, wie viel Wasser dazukommt:

~ [[∫ 0 bis 20]] (6t − 0,3t²) dt = 1200 − 800 − 0 = 400

Es fließen 400 Liter zu, im Tank sind dann 150 + 400 = 550 Liter. Das Integral allein sagt nur, wie viel dazukommt. Wie viel insgesamt drin ist, hängt auch von der Anfangsmenge ab.

> **Bestand aus der Änderungsrate**
> ~ Menge zur Zeit b = Menge zur Zeit a + [[∫ a bis b]] z(t) dt
> Das Integral einer Änderungsrate ist die **Änderung** der Größe, nicht die Größe selbst.""", [g_regen])

T('Zufluss und Abfluss', """Nach einem Gewitter lässt der Regen nach: Es fließen z(t) = 30 − 2t Liter pro Minute zu (0 ≤ t ≤ 15). Gleichzeitig pumpt eine Gartenpumpe 10 Liter pro Minute ab. Am Anfang sind 200 Liter im Tank. Die Wassermenge ändert sich also mit der Rate r(t) = 30 − 2t − 10 = 20 − 2t.

[[Animation zuabfluss]]

**Wann ist am meisten Wasser im Tank? Und wie viel ist nach 15 Minuten drin?**

[[Klick]]

Bis t = 10 ist r(t) positiv: Es fließt mehr zu als ab, die Menge nimmt zu (grün). Danach ist r(t) negativ, die Menge nimmt ab (rot). Am meisten Wasser ist also bei t = 10 im Tank:

~ 200 + [[∫ 0 bis 10]] (20 − 2t) dt = 200 + 100 = 300

[[Klick]]

Von 10 bis 15 kommt ein negativer Beitrag dazu:

~ [[∫ 10 bis 15]] (20 − 2t) dt = (300 − 225) − (200 − 100) = −25

Nach 15 Minuten sind 300 − 25 = 275 Liter im Tank.

> **Zufluss und Abfluss**
> Ist die Änderungsrate positiv, nimmt der Bestand zu: Die Fläche zählt positiv. Ist sie negativ, nimmt er ab: Die Fläche zählt negativ.
> Wechselt die Rate von + nach −, hat der Bestand dort ein Maximum, von − nach + ein Minimum. Das ist der NEW-Trick: Wo die Rate eine Nullstelle mit Vorzeichenwechsel hat, hat der Bestand eine Extremstelle.""")

A('Übung 3', ['m7-ra-teich', 'm7-ra-speicher', 'm7-ra-ausdruck'])

T('Das Wichtigste auf einen Blick', """**Immer dieselbe Idee:** Ist eine Größe die Änderungsrate einer anderen, ist ihr Integral die Gesamtänderung. Wo du in der Unterstufe multipliziert hast, integrierst du bei veränderlichen Größen.

| Unterstufe (konstant) | jetzt (veränderlich) |
| s = v · t | s = [[∫ a bis b]] v(t) dt |
| V = G · h | V = [[∫ a bis b]] A(x) dx |
| W = P · t | W = [[∫ a bis b]] P(t) dt |
| W = F · s | W = [[∫ a bis b]] F(s) ds |
| Menge = z · t | Menge = [[∫ a bis b]] z(t) dt |

| Was? | Formel oder Regel |
| Integral einer Änderungsrate | [[∫ a bis b]] f′(x) dx = f(b) − f(a), die Gesamtänderung |
| Bestand | Bestand zur Zeit b = Bestand zur Zeit a + Integral der Rate |
| Rate negativ | Bestand nimmt ab, die Fläche zählt negativ |
| Einheit des Integrals | Einheit der Rate · Einheit der Variablen, z. B. kW · h = kWh, N · m = J |
| mittlere Leistung | [[1 | b − a]] · [[∫ a bis b]] P(t) dt |

**Technologie:** GeoGebra-CAS Integral(P(t), t, a, b), TI-Nspire ∫(P(t),t,a,b).

**Typische Fehler:** Anfangsbestand vergessen, das Integral als Bestand statt als Änderung gedeutet, P(b) − P(a) statt des Integrals gerechnet, Einheiten verwechselt (kW statt kWh).""")

A('Selbsttest', ['m7-ra-st-2aus5', 'm7-ra-st-luecke', 'm7-ra-st-zuord', 'm7-ra-st-becken'])

PFADE.append({'id': 'v-m7-aenderungsraten', 'm': 7, 'v': 1,
              'neu': 'Fassung 1: Heizlüfter als Rechteck, Energie einer Photovoltaikanlage aus der Leistung, Arbeit beim Dehnen einer Feder, Regenwassertank mit Zuflussrate und Anfangsmenge, Zufluss und Abfluss mit Animation, ganze Tabelle „Unterstufe → jetzt“, Selbsttest mit Regenrückhaltebecken.',
              'titel': 'Integrale über Änderungsraten',
              'beschr': 'Das Integral einer Änderungsrate ist die Gesamtänderung: Energie aus der Leistung, Arbeit aus der Kraft, Wassermenge aus der Zuflussrate, Bestand mit Anfangswert, Zu- und Abfluss (AN 4.3).',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 8  Numerisches Integrieren (AN 4.1): Unter- und Obersumme, Grenzwert, Δx → dx („das Geheimnis der Schreibweise“),
#    Anwendungen als Summe kleiner Produkte, Trapeze bei Messwerten. Erst hier Streifen (Johannes 25.12., 21:12).
# ---------------------------------------------------------------------------
_s = []
ORANGE = '#f39c12'
g_glocke = {'x': 'x', 'y': 'y', 'xmin': -2, 'xmax': 2, 'xstep': 0.5, 'ymin': 0, 'ymax': 1.2, 'ystep': 0.2,
            'kurven': [{'name': 'f', 'f': 'exp(-x^2)', 'von': -2, 'bis': 2, 'fuell': {'von': 0, 'bis': 1, 'farbe': GRUEN, 'deck': 0.4}}],
            'unter': 'Die Glockenkurve f(x) = e⁻ˣ². Gesucht ist die grüne Fläche von 0 bis 1.'}
g_glocke1 = {'x': 'x', 'y': 'y', 'xmin': -0.5, 'xmax': 1.5, 'xstep': 0.5, 'ymin': 0, 'ymax': 1.2, 'ystep': 0.2,
             'kurven': [{'name': '', 'f': '1', 'von': 0, 'bis': 1, 'farbe': '#b9770e', 'strich': '', 'fuell': {'von': 0, 'bis': 1, 'farbe': ORANGE, 'deck': 0.3}},
                        {'name': '', 'f': 'exp(-1)', 'von': 0, 'bis': 1, 'farbe': '#1e8449', 'strich': '', 'fuell': {'von': 0, 'bis': 1, 'farbe': GRUEN, 'deck': 0.5}},
                        {'name': 'f', 'f': 'exp(-x^2)', 'von': -0.5, 'bis': 1.5, 'farbe': '#1f4e9e', 'strich': ''}],
             'marken': [{'x': 0.5, 'y': 0.18, 't': '1 · 0,37', 'punkt': False}, {'x': 0.5, 'y': 1.08, 't': '1 · 1', 'punkt': False}],
             'unter': 'Das grüne Rechteck (Höhe f(1) ≈ 0,37) liegt unter dem Graphen, das orange (Höhe f(0) = 1) ragt darüber hinaus.'}
g_gps = {'x': 't in s', 'y': 'v in m/s', 'xmin': 0, 'xmax': 45, 'xstep': 5, 'ymin': 0, 'ymax': 8, 'ystep': 1,
         'kurven': [{'name': '', 'p': [[10, 0], [10, 6]], 'farbe': '#888', 'strich': '4 4'},
                    {'name': '', 'p': [[20, 0], [20, 7]], 'farbe': '#888', 'strich': '4 4'},
                    {'name': '', 'p': [[30, 0], [30, 6]], 'farbe': '#888', 'strich': '4 4'},
                    {'name': '', 'p': [[40, 0], [40, 5]], 'farbe': '#888', 'strich': '4 4'},
                    {'name': 'v', 'p': [[0, 4], [10, 6], [20, 7], [30, 6], [40, 5]], 'punkte': True, 'farbe': '#1f4e9e', 'strich': ''}],
         'unter': 'Messwerte alle 10 Sekunden, geradlinig verbunden. Unter dem Graphen entstehen vier Trapeze.'}

T('Worum geht es?', """Die Glockenkurve f(x) = e[[^−x²]] begegnet dir bald wieder, bei der Normalverteilung. Dort sind Wahrscheinlichkeiten Flächen unter so einer Kurve. Gesucht ist die grüne Fläche:

~ [[∫ 0 bis 1]] e[[^−x²]] dx

[[Grafik 1]]

**Wie kannst du diese Fläche berechnen?**

[[Klick]]

Mit einer Stammfunktion geht es nicht: Zu e[[^−x²]] kann man keine Stammfunktion mit den bekannten Funktionen hinschreiben. Das hat man bewiesen. Bei Messwerten, etwa einer Geschwindigkeit, die alle 10 Sekunden gemessen wird, gibt es nicht einmal einen Funktionsterm.

Dann rechnet man **numerisch**: Man nähert die Fläche durch Flächen an, die man leicht ausrechnen kann, zum Beispiel durch Rechtecke.

**Zwischen welchen Werten liegt die Fläche sicher?**

[[Klick]]

[[Grafik 2]]

Das Rechteck mit der Höhe f(0) = 1 ragt über den Graphen hinaus, das Rechteck mit der Höhe f(1) = e[[^−1]] ≈ 0,37 liegt ganz darunter. Beide sind 1 breit:

~ 0,37 < [[∫ 0 bis 1]] e[[^−x²]] dx < 1

Das ist noch sehr ungenau. Mit schmaleren Rechtecken wird es besser.""", [g_glocke, g_glocke1])

T('Untersumme und Obersumme', """Teile das Intervall [0; 1] in 4 gleich breite Streifen. Jeder Streifen ist Δx = 0,25 breit. In jedem Streifen gibt es ein Rechteck, das unter dem Graphen bleibt, und eines, das über den Graphen hinausragt.

[[Animation streifen]]

Weil f auf [0; 1] fällt, gehört zum niedrigen Rechteck der Funktionswert am rechten Rand, zum hohen der am linken Rand:

| x | f(x) = e[[^−x²]] |
| 0 | 1 |
| 0,25 | 0,939 |
| 0,5 | 0,779 |
| 0,75 | 0,570 |
| 1 | 0,368 |

**Wie groß sind die Summen der niedrigen und der hohen Rechtecke?**

[[Klick]]

~ U = 0,25 · (0,939 + 0,779 + 0,570 + 0,368) ≈ 0,664
~ O = 0,25 · (1 + 0,939 + 0,779 + 0,570) ≈ 0,822

Die Fläche liegt also zwischen 0,664 und 0,822.

> **Untersumme und Obersumme**
> Teile [a; b] in n gleich breite Streifen. Jeder ist Δx = [[b − a | n]] breit.
> **Untersumme U:** Summe der Rechtecke mit dem kleinsten Funktionswert im Streifen als Höhe.
> **Obersumme O:** Summe der Rechtecke mit dem größten Funktionswert im Streifen als Höhe.
> ~ U ≤ [[∫ a bis b]] f(x) dx ≤ O""")

T('Immer mehr Streifen', """Mit mehr Streifen werden die orangen Lücken kleiner. Mit Technologie kann man auch sehr viele Streifen ausrechnen:

| n | Δx | [[+]] U | [[++]] O |
| 4 | 0,25 | 0,664 | 0,822 |
| 10 | 0,1 | 0,715 | 0,778 |
| 100 | 0,01 | 0,744 | 0,750 |
| 1000 | 0,001 | 0,7465 | 0,7471 |

[[Klick]]

**Gegen welchen Wert gehen U und O?**

[[Klick]]

Beide gehen gegen dieselbe Zahl, das Integral:

~ [[∫ 0 bis 1]] e[[^−x²]] dx ≈ 0,7468

**Wie schnell kommen sich U und O näher?**

[[Klick]]

[[Animation streifensaeule]]

Schiebt man die orangen Unterschiede nach links in den ersten Streifen, stapeln sie sich zu einer Säule. Sie ist Δx breit und f(0) − f(1) ≈ 0,632 hoch:

~ O − U = Δx · (f(0) − f(1)) ≈ [[0,632 | n]]

Doppelt so viele Streifen ergeben einen halb so großen Unterschied.

> **Das Integral als Grenzwert**
> Je mehr Streifen, desto näher liegen U und O beieinander. Für n → ∞ gehen beide gegen das Integral.
> Bei einer monotonen Funktion gilt: O − U = Δx · (größter Funktionswert − kleinster Funktionswert).""")

A('Übung 1', ['m7-ni-summen', 'm7-ni-fallend', 'm7-ni-aussage'])

T('Das Geheimnis der Schreibweise', """Schreib die Summe der Rechtecke für n Streifen aus. x₁, x₂, …, xₙ sind die Stellen, an denen die Rechteckhöhen abgelesen werden:

~ f(x₁) · Δx + f(x₂) · Δx + … + f(xₙ) · Δx

Jeder Summand ist ein schmales Rechteck: Höhe mal Breite. Für n → ∞ wird Δx immer kleiner, und die Summe geht gegen das Integral.

**Erkennst du jetzt, woher die Schreibweise [[∫ a bis b]] f(x) dx kommt?**

[[Klick]]

| Summe der Rechtecke | Integral |
| Summe | ∫ (langes S) |
| f(x) · Δx | f(x) dx |
| Breite Δx | dx (Breite → 0) |

Gottfried Wilhelm Leibniz hat das Zeichen ∫ im Jahr 1675 eingeführt: ein langgezogenes S für „summa“, die Summe.

> **Das Integral als Grenzwert einer Summe**
> ~ [[∫ a bis b]] f(x) dx = [[lim n → ∞]] (f(x₁) · Δx + … + f(xₙ) · Δx)
> Das ∫ ist ein langgezogenes S für Summe. Das dx erinnert an die Streifenbreite Δx, die gegen 0 geht.""")

T('Jetzt verstehst du die Anwendungen', """In den Anwendungen hieß es immer: konstant multiplizieren, veränderlich integrieren. Jetzt siehst du, warum das zusammenpasst.

Auf einem sehr schmalen Streifen ändert sich die Geschwindigkeit kaum. Dort gilt wie in der Unterstufe: Weg ≈ v · Δt. Das Integral addiert alle diese kleinen Wege:

~ v(t₁) · Δt + v(t₂) · Δt + … + v(tₙ) · Δt → [[∫ a bis b]] v(t) dt

**Wie sieht das bei den anderen Anwendungen aus?**

[[Klick]]

| Größe | [[+]] ein Streifen | [[++]] alle Streifen |
| Weg | v · Δt | [[∫ a bis b]] v(t) dt |
| Volumen | A · Δx | [[∫ a bis b]] A(x) dx |
| Energie | P · Δt | [[∫ a bis b]] P(t) dt |
| Arbeit | F · Δs | [[∫ a bis b]] F(s) ds |
| Wasser | z · Δt | [[∫ a bis b]] z(t) dt |

[[Klick]]

> **Im Kleinen multiplizieren, dann alles addieren**
> Auf einem schmalen Streifen ist die veränderliche Größe fast konstant. Dort darfst du wie in der Unterstufe multiplizieren. Das Integral ist der Grenzwert der Summe dieser Produkte.""")

A('Übung 2', ['m7-ni-schreibweise', 'm7-ni-bedeutung', 'm7-ni-genau'])

T('Trapeze statt Rechtecke', """Eine Radfahrerin zeichnet mit dem Handy alle 10 Sekunden ihre Geschwindigkeit auf:

| t in s | 0 | 10 | 20 | 30 | 40 |
| v in m/s | 4 | 6 | 7 | 6 | 5 |

Einen Funktionsterm gibt es nicht. Verbindet man die Messpunkte geradlinig, entstehen unter dem Graphen Trapeze.

[[Grafik 1]]

**Wie weit fährt sie in den 40 Sekunden ungefähr?**

[[Klick]]

Ein Trapez hat die Fläche Breite · Mittelwert der beiden Höhen:

| Zeitraum | [[+]] Trapezfläche |
| 0 bis 10 s | 10 · [[4 + 6 | 2]] = 50 |
| 10 bis 20 s | 10 · [[6 + 7 | 2]] = 65 |
| 20 bis 30 s | 10 · [[7 + 6 | 2]] = 65 |
| 30 bis 40 s | 10 · [[6 + 5 | 2]] = 55 |

[[Klick]]

~ s ≈ 50 + 65 + 65 + 55 = 235

Sie fährt ungefähr 235 m.

[[Animation trapeze]]

Bei der Glockenkurve liefern schon 4 Trapeze 0,743, der genaue Wert ist 0,7468. Bei einer monotonen Funktion ist die Trapezsumme der Mittelwert von Untersumme und Obersumme: [[0,664 + 0,822 | 2]] = 0,743.

> **Trapezsumme**
> ~ T = Δx · ([[f(x₀) + f(x₁) | 2]] + [[f(x₁) + f(x₂) | 2]] + … + [[f(xₙ₋₁) + f(xₙ) | 2]])
> Ist der Graph rechtsgekrümmt, liegen die Trapeze unter dem Graphen: T ist zu klein. Ist er linksgekrümmt, ist T zu groß.""", [g_gps])

A('Übung 3', ['m7-ni-messwerte', 'm7-ni-trapez', 'm7-ni-kruemmung'])

T('Das Wichtigste auf einen Blick', """| Was? | Formel oder Regel |
| Streifenbreite | Δx = [[b − a | n]] |
| Untersumme U | Rechtecke mit dem kleinsten Funktionswert im Streifen |
| Obersumme O | Rechtecke mit dem größten Funktionswert im Streifen |
| Abschätzung | U ≤ [[∫ a bis b]] f(x) dx ≤ O |
| Grenzwert | für n → ∞ gehen U und O gegen das Integral |
| Genauigkeit (monoton) | O − U = Δx · (größter − kleinster Funktionswert) |
| Trapezsumme | Δx · Summe der Mittelwerte benachbarter Funktionswerte |

**Die Schreibweise:** [[∫ a bis b]] f(x) dx ist der Grenzwert der Summe f(x₁) · Δx + … + f(xₙ) · Δx. Das ∫ ist ein langgezogenes S für Summe, dx erinnert an die Streifenbreite.

**Anwendungen:** Auf einem schmalen Streifen multiplizieren wie in der Unterstufe (v · Δt, A · Δx, P · Δt, F · Δs), dann alles addieren.

**Technologie:** GeoGebra zeichnet mit Untersumme(f, 0, 1, 4), Obersumme(f, 0, 1, 4) und Trapezsumme(f, 0, 1, 4) die Streifen und gibt die Summe an. Integrale ohne hinschreibbare Stammfunktion rechnet GeoGebra-CAS mit Integral(exp(−x^2), x, 0, 1) und ≈ numerisch aus, TI-Nspire mit ∫(e^(−x^2),x,0,1) im Näherungsmodus: 0,7468.

**Typische Fehler:** nicht mit der Breite Δx multipliziert, Unter- und Obersumme bei fallenden Funktionen verwechselt, beim Trapez den ersten und letzten Wert voll gezählt, die falsche Anzahl an Streifen genommen.""")

A('Selbsttest', ['m7-ni-st-2aus5', 'm7-ni-st-luecke', 'm7-ni-st-zuord', 'm7-ni-st-teich'])

PFADE.append({'id': 'v-m7-numerisch', 'm': 7, 'v': 2,
              'neu': 'Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Glockenkurve ohne hinschreibbare Stammfunktion, Unter- und Obersumme mit Animation, immer mehr Streifen (Säule aus den Unterschieden), das Geheimnis der Schreibweise ∫ … dx, Anwendungen als Summe kleiner Produkte, Trapeze bei Messwerten, Selbsttest mit Speicherteich.',
              'titel': 'Numerisches Integrieren',
              'beschr': 'Integrale näherungsweise berechnen: Untersumme und Obersumme, das Integral als Grenzwert einer Summe von Produkten f(x) · Δx, woher die Schreibweise kommt, Trapezsumme bei Messwerten (AN 4.1).',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 9  Stetige Zufallsvariablen (kurz; Johannes 25.12., 23:02): Unterschied zu diskret, Dichtefunktion,
#    Wahrscheinlichkeiten als Flächen. Roter Faden: Wartezeit auf die Bim (gleich verteilt, Rechteck), dann Paketzustellung
#    mit f(x) = 0,006x(10 − x) (Fläche = Integral).
# ---------------------------------------------------------------------------
_s = []
g_bim = {'x': 'Wartezeit x in min', 'y': 'Höhe', 'xmin': 0, 'xmax': 12, 'xstep': 1, 'ymin': 0, 'ymax': 0.15, 'ystep': 0.05,
         'kurven': [{'name': 'f', 'f': '0.1', 'von': 0, 'bis': 10, 'fuell': {'von': 0, 'bis': 3, 'farbe': GRUEN, 'deck': 0.45}}],
         'marken': [{'x': 1.5, 'y': 0.05, 't': '3 · 0,1 = 0,3', 'punkt': False}],
         'unter': 'Wartezeit auf die Bim: überall zwischen 0 und 10 gleich hoch. Die ganze Fläche ist 10 · 0,1 = 1.'}
g_paket = {'x': 'x in h nach 8 Uhr', 'y': 'Dichte', 'xmin': 0, 'xmax': 10, 'xstep': 1, 'ymin': 0, 'ymax': 0.2, 'ystep': 0.05,
           'kurven': [{'name': 'f', 'f': '0.006*x*(10-x)', 'von': 0, 'bis': 10, 'fuell': {'von': 0, 'bis': 4, 'farbe': GRUEN, 'deck': 0.45}}],
           'unter': 'Die grüne Fläche ist die Wahrscheinlichkeit, dass das Paket vor 12 Uhr kommt.'}
g_paket2 = {'x': 'x in h nach 8 Uhr', 'y': 'Dichte', 'xmin': 0, 'xmax': 10, 'xstep': 1, 'ymin': 0, 'ymax': 0.2, 'ystep': 0.05,
            'kurven': [{'name': 'f', 'f': '0.006*x*(10-x)', 'von': 0, 'bis': 10, 'fuell': {'von': 4, 'bis': 6, 'farbe': GRUEN, 'deck': 0.45}}],
            'unter': 'Die grüne Fläche ist die Wahrscheinlichkeit, dass das Paket zwischen 12 und 14 Uhr kommt.'}

T('Worum geht es?', """Die Bim fährt alle 10 Minuten. Du kommst zu einer zufälligen Zeit zur Haltestelle, ohne auf den Fahrplan zu schauen. X ist deine Wartezeit in Minuten.

Beim Würfeln kann die Augenzahl nur 1, 2, 3, 4, 5 oder 6 sein. Eine solche Zufallsvariable mit einzelnen Werten heißt **diskret**. Die Wartezeit dagegen kann jeden Wert zwischen 0 und 10 annehmen: 3 Minuten, 3,7 Minuten, 3,71 Minuten … Eine solche Zufallsvariable heißt **stetig**.

**Wie groß ist die Wahrscheinlichkeit, genau 3 Minuten zu warten?**

[[Klick]]

Alle Wartezeiten zwischen 0 und 10 sind gleich wahrscheinlich, man sagt: X ist **gleichverteilt**. Zwischen 2,9 und 3,1 Minuten wartest du mit 2 % Wahrscheinlichkeit (0,2 von 10 Minuten), zwischen 2,99 und 3,01 nur mehr mit 0,2 %. Für genau 3,000… Minuten bleibt nichts übrig: P(X = 3) = 0.

Sinnvoll sind also nur Fragen nach Intervallen: Höchstens 3 Minuten wartest du mit 30 % Wahrscheinlichkeit, denn 3 von 10 Minuten sind 30 %. P(X ≤ 3) = 0,3.

**Wo siehst du die 0,3 im Diagramm?**

[[Klick]]

[[Grafik 1]]

Als Fläche: Die Höhe 0,1 ist so gewählt, dass die ganze Fläche 10 · 0,1 = 1 ist. Die grüne Fläche von 0 bis 3 ist 3 · 0,1 = 0,3. Bei stetigen Zufallsvariablen sind Wahrscheinlichkeiten Flächen.""", [g_bim])

T('Die Dichtefunktion', """Nicht immer ist jeder Wert gleich wahrscheinlich. Ein Paketdienst stellt zwischen 8 und 18 Uhr zu, am häufigsten um die Mittagszeit. X ist die Zeit in Stunden nach 8 Uhr, zu der ein Paket ankommt.

Für 10 000 Pakete wurde die Zeit notiert. Im Histogramm ist jede Säule so hoch gezeichnet, dass ihre **Fläche** den Anteil der Pakete in diesem Zeitraum angibt.

[[Animation dichte]]

**Was passiert, wenn die Klassen immer schmaler werden und es immer mehr Pakete sind?**

[[Klick]]

Die Säulen schmiegen sich an eine glatte Kurve, den Graphen der **Dichtefunktion**

~ f(x) = 0,006x · (10 − x) für 0 ≤ x ≤ 10

Außerhalb von [0; 10] ist f(x) = 0. Die Wahrscheinlichkeit für einen Zeitraum ist die Fläche unter dem Graphen von f. Auch die Bim hat eine Dichtefunktion: f(x) = 0,1 für 0 ≤ x ≤ 10, ein Rechteck.

> **Dichtefunktion**
> Eine stetige Zufallsvariable X wird durch eine Dichtefunktion f beschrieben:
> ~ P(a ≤ X ≤ b) = [[∫ a bis b]] f(x) dx
> Dabei ist f(x) ≥ 0, und die Fläche unter dem ganzen Graphen ist 1.""")

T('Wahrscheinlichkeiten berechnen', """**Wie wahrscheinlich kommt das Paket am Vormittag, also vor 12 Uhr?**

[[Grafik 1]]

[[Klick]]

Vor 12 Uhr heißt 0 ≤ X ≤ 4. Eine Stammfunktion von f(x) = 0,06x − 0,006x² ist F(x) = 0,03x² − 0,002x³:

~ P(X ≤ 4) = [[∫ 0 bis 4]] f(x) dx = F(4) − F(0)
~ = 0,48 − 0,128 − 0 = 0,352

Das Paket kommt mit etwa 35 % Wahrscheinlichkeit am Vormittag.

**Und zwischen 12 und 14 Uhr?**

[[Klick]]

[[Grafik 2]]

~ P(4 ≤ X ≤ 6) = F(6) − F(4) = 0,648 − 0,352 = 0,296

Weil P(X = 4) = 0 ist, ist es egal, ob man < oder ≤ schreibt: P(X < 4) = P(X ≤ 4).

f(5) = 0,15 heißt **nicht**, dass das Paket mit 15 % Wahrscheinlichkeit um 13 Uhr kommt. Für die 6 Minuten von 12:57 bis 13:03 Uhr ist die Fläche ungefähr ein Rechteck: 0,15 · 0,1 = 0,015, also 1,5 %.

> **Wahrscheinlichkeit = Fläche, nicht Funktionswert**
> ~ P(a ≤ X ≤ b) = F(b) − F(a)
> Dabei ist F eine Stammfunktion der Dichtefunktion f. Der Funktionswert f(x) selbst ist keine Wahrscheinlichkeit.""", [g_paket, g_paket2])

A('Übung 1', ['m7-sz-ubahn', 'm7-sz-paket', 'm7-sz-genau'])

T('Diskret und stetig im Vergleich', """| | diskret | stetig |
| Beispiel | Augenzahl | Wartezeit |
| Werte | einzelne | Intervall |
| Bild | Stäbe | Dichte |
| P(X = a) | auch > 0 | immer 0 |
| P berechnen | Stäbe addieren | Fläche |
| insgesamt | Summe 1 | Fläche 1 |

**Muss die Dichte immer kleiner als 1 sein?**

[[Klick]]

Nein. Bei einem Sessellift kommt alle 30 Sekunden ein Sessel. Die Wartezeit liegt also zwischen 0 und 0,5 Minuten, alle Werte gleich wahrscheinlich. Damit die Fläche 1 ist, muss die Dichte 2 sein: 0,5 · 2 = 1. Nur die Flächen sind Wahrscheinlichkeiten, die Dichte darf größer als 1 sein.

> **Gesamtfläche 1**
> Die Fläche unter dem ganzen Graphen einer Dichtefunktion ist immer 1. Damit bestimmt man fehlende Parameter: Integral über den ganzen Bereich = 1.""")

A('Übung 2', ['m7-sz-param', 'm7-sz-dichte', 'm7-sz-stetig'])

T('Das Wichtigste auf einen Blick', """| Was? | Formel oder Regel |
| stetige Zufallsvariable | kann jeden Wert eines Intervalls annehmen |
| Dichtefunktion f | f(x) ≥ 0, Fläche unter dem ganzen Graphen = 1 |
| Wahrscheinlichkeit | P(a ≤ X ≤ b) = [[∫ a bis b]] f(x) dx = F(b) − F(a) |
| einzelner Wert | P(X = a) = 0, daher P(X < a) = P(X ≤ a) |
| gleichverteilt auf [a; b] | Dichte = [[1 | b − a]] (Rechteck) |
| Funktionswert f(x) | keine Wahrscheinlichkeit, darf größer als 1 sein |

**Technologie:** GeoGebra-CAS Integral(f(x), x, a, b), TI-Nspire ∫(f(x),x,a,b), wie bei jedem bestimmten Integral.

**Typische Fehler:** f(x) als Wahrscheinlichkeit gelesen, f(b) − f(a) statt F(b) − F(a) gerechnet, bei Parametern die Gesamtfläche nicht gleich 1 gesetzt.

Die wichtigste stetige Verteilung, die Normalverteilung, lernst du als Nächstes kennen.""")

A('Selbsttest', ['m7-sz-st-2aus5', 'm7-sz-st-luecke', 'm7-sz-st-zuord', 'm7-sz-st-akku'])

PFADE.append({'id': 'v-m7-stetige-zv', 'm': 7, 'v': 1,
              'neu': 'Fassung 1: Wartezeit auf die Bim (P(X = 3) = 0, Wahrscheinlichkeit als Rechteck), vom Histogramm zur Dichtefunktion mit Animation, Wahrscheinlichkeiten bei der Paketzustellung als Integral, Vergleich diskret und stetig, Selbsttest mit E-Scooter-Akku.',
              'titel': 'Stetige Zufallsvariablen',
              'beschr': 'Unterschied zwischen diskreten und stetigen Zufallsvariablen, Dichtefunktion, Wahrscheinlichkeiten als Flächen unter dem Graphen der Dichtefunktion.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 10  Normalverteilung und Arbeiten mit der Normalverteilung (WS 3.4, WS 3.5)
#     Johannes 25.12., 23:02: Quantile, symmetrische Intervalle um μ mit Technologie, σ-Regeln laut Formelsammlung.
#     Roter Faden: Masse von Äpfeln, X ~ N(μ = 180, σ = 20). Ideen aus Mathefern7\Skriptum2026\Normalverteilung.docx, nicht übernommen.
# ---------------------------------------------------------------------------
_s = []
_hp = [[110, 0]]
for _a, _h in [(110, 0.00011), (120, 0.00049), (130, 0.00165), (140, 0.00441), (150, 0.00918), (160, 0.01499), (170, 0.01915),
               (180, 0.01915), (190, 0.01499), (200, 0.00918), (210, 0.00441), (220, 0.00165), (230, 0.00049), (240, 0.00011)]:
    _hp += [[_a, _h], [_a + 10, _h]]
_hp += [[250, 0]]
g_aepfel = {'x': 'Masse x in g', 'y': 'Anteil pro g', 'xmin': 100, 'xmax': 260, 'xstep': 20, 'ymin': 0, 'ymax': 0.025, 'ystep': 0.005,
            'kurven': [{'name': '', 'p': _hp, 'farbe': '#5dade2', 'strich': ''},
                       {'name': 'Glockenkurve', 'f': 'normD(180,20,x)', 'von': 100, 'bis': 260, 'farbe': '#1f4e9e', 'strich': '', 'at': 131}],
            'unter': 'Masse von 1 000 Äpfeln in Klassen zu 10 g: Die Fläche jeder Säule ist der Anteil der Äpfel. Die Säulen bilden eine Glocke.'}
g_saft = {'x': 'Masse x in g', 'y': 'Dichte', 'xmin': 100, 'xmax': 260, 'xstep': 20, 'ymin': 0, 'ymax': 0.025, 'ystep': 0.005,
          'kurven': [{'name': 'f', 'f': 'normD(180,20,x)', 'von': 100, 'bis': 260, 'at': 144, 'fuell': {'von': 100, 'bis': 150, 'farbe': GRUEN, 'deck': 0.5}}],
          'marken': [{'x': 150, 'y': 0, 't': '150', 'pos': 'o'}],
          'unter': 'Skizze: gesucht ist die Fläche links von 150 g.'}
g_premium = {'x': 'Masse x in g', 'y': 'Dichte', 'xmin': 100, 'xmax': 260, 'xstep': 20, 'ymin': 0, 'ymax': 0.025, 'ystep': 0.005,
             'kurven': [{'name': 'f', 'f': 'normD(180,20,x)', 'von': 100, 'bis': 260, 'at': 50, 'fuell': {'von': 210, 'bis': 260, 'farbe': GRUEN, 'deck': 0.5}}],
             'marken': [{'x': 210, 'y': 0, 't': '210', 'pos': 'o'}],
             'unter': 'Fläche rechts von 210 g = ganze Fläche 1 minus Fläche links von 210 g.'}
g_schale = {'x': 'Masse x in g', 'y': 'Dichte', 'xmin': 100, 'xmax': 260, 'xstep': 20, 'ymin': 0, 'ymax': 0.025, 'ystep': 0.005,
            'kurven': [{'name': 'f', 'f': 'normD(180,20,x)', 'von': 100, 'bis': 260, 'at': 156, 'fuell': {'von': 170, 'bis': 200, 'farbe': GRUEN, 'deck': 0.5}}],
            'unter': 'Fläche zwischen 170 g und 200 g = Fläche links von 200 minus Fläche links von 170.'}
g_geschenk = {'x': 'Masse x in g', 'y': 'Dichte', 'xmin': 100, 'xmax': 260, 'xstep': 20, 'ymin': 0, 'ymax': 0.025, 'ystep': 0.005,
              'kurven': [{'name': 'f', 'f': 'normD(180,20,x)', 'von': 100, 'bis': 260, 'at': 37, 'fuell': {'von': 205.6, 'bis': 260, 'farbe': GRUEN, 'deck': 0.5}}],
              'marken': [{'x': 180, 'y': 0.006, 't': '90 %', 'punkt': False}, {'x': 232, 'y': 0.004, 't': '10 %', 'punkt': False}, {'x': 205.6, 'y': 0, 't': 'k', 'pos': 'o'}],
              'unter': 'Die Grenze k ist gesucht: rechts davon 10 %, links davon 90 % der Fläche.'}

g_brot = {'x': 'Masse x in g', 'y': 'Dichte', 'xmin': 960, 'xmax': 1100, 'xstep': 20, 'ymin': 0, 'ymax': 0.03, 'ystep': 0.01,
          'kurven': [{'name': 'f', 'f': 'normD(1030.8,15,x)', 'von': 960, 'bis': 1100, 'at': 140, 'fuell': {'von': 960, 'bis': 1000, 'farbe': GRUEN, 'deck': 0.6}}],
          'marken': [{'x': 1000, 'y': 0, 't': '1000', 'pos': 'o'}, {'x': 985, 'y': 0.004, 't': '2 %', 'punkt': False}],
          'unter': 'Die Glocke ist so weit nach rechts geschoben, dass links von 1 000 g nur 2 % der Fläche liegen.'}

T('Worum geht es?', """Ein Obstbauer wiegt 1 000 Äpfel seiner Ernte. Die meisten wiegen um die 180 g, sehr leichte und sehr schwere Äpfel sind selten.

**Wie sieht das Histogramm der Massen aus?**

[[Klick]]

[[Grafik 1]]

Wie in [[Lernpfad: Stetige Zufallsvariablen]] ist jede Säule so hoch, dass ihre Fläche den Anteil der Äpfel angibt. Die Säulen bilden eine Glocke: hoch in der Mitte, auf beiden Seiten gleich, nach außen flach. Die glatte Kurve dazu heißt **Glockenkurve**, nach dem Mathematiker Carl Friedrich Gauß auch gaußsche Glockenkurve.

Eine Glocke entsteht immer dann, wenn viele kleine, zufällige Einflüsse zusammenwirken: beim Apfel Sonne, Regen und der Platz am Baum. Genauso bei Körpergrößen, Füllmengen oder Messfehlern.

> **Normalverteilung**
> Eine stetige Zufallsvariable X heißt **normalverteilt**, wenn der Graph ihrer Dichtefunktion eine Glockenkurve ist.
> Wahrscheinlichkeiten sind wieder Flächen unter dem Graphen, die ganze Fläche ist 1.""", [g_aepfel])

T('Erwartungswert und Standardabweichung', """Jede Glockenkurve ist durch zwei Zahlen festgelegt, die du von diskreten Zufallsvariablen kennst. Der griechische Buchstabe μ, gesprochen „mü“, steht für den Erwartungswert. Der Buchstabe σ, gesprochen „sigma“, steht für die Standardabweichung.

| Zahl | Bedeutung für die Glocke |
| μ | Stelle des **Maximums** |
| σ | Abstand von μ zu den **Wendestellen** |

An den Wendestellen wechselt die Krümmung der Glocke, in der Animation sind es die roten Punkte.

Bei den Äpfeln ist μ = 180 g und σ = 20 g. Man schreibt kurz X ~ N(μ = 180, σ = 20), gelesen: X ist normalverteilt mit μ = 180 und σ = 20.

[[Animation glocke]]

**Was passiert, wenn du μ veränderst? Und was, wenn du σ vergrößerst?**

[[Klick]]

μ verschiebt die Glocke nach links oder rechts, ihre Form bleibt gleich. Ein größeres σ macht die Glocke breiter und zugleich flacher, denn die Fläche darunter bleibt immer 1.

> **Die Glockenkurve**
> symmetrisch zur Geraden x = μ, Maximum bei x = μ
> Wendestellen bei x = μ − σ und x = μ + σ
> größeres σ: breiter und flacher, die Fläche bleibt 1""")

T('Die σ-Regeln', """**Wie viel Prozent der Äpfel wiegen zwischen 160 g und 200 g?**

Das ist der Bereich von μ − σ bis μ + σ.

[[Klick]]

Etwa 68,3 %, also gut zwei Drittel. Das Besondere: Dieser Anteil ist bei **jeder** Normalverteilung gleich, egal wie groß μ und σ sind. Genauso gibt es feste Anteile für 2σ und 3σ:

> **σ-Regeln** (stehen in der Formelsammlung)
> ~ P(μ − σ ≤ X ≤ μ + σ) ≈ 0,683
> ~ P(μ − 2σ ≤ X ≤ μ + 2σ) ≈ 0,954
> ~ P(μ − 3σ ≤ X ≤ μ + 3σ) ≈ 0,997

Wähle einen Bereich und verändere σ: Der Anteil bleibt gleich.

[[Animation sigmaregeln]]

**Wie viele der 1 000 Äpfel wiegen mehr als 200 g?**

[[Klick]]

Außerhalb von 160 g bis 200 g liegen 1 − 0,683 = 0,317. Wegen der Symmetrie ist die Hälfte davon rechts:

~ P(X > 200) ≈ [[1 − 0,683 | 2]] ≈ 0,16

Etwa 16 % der Äpfel, also rund 160 Stück, wiegen mehr als 200 g. Fast alle Äpfel (99,7 %) wiegen zwischen 120 g und 240 g.""")

A('Übung 1', ['m7-nv-pendler', 'm7-nv-ablesen', 'm7-nv-eigenschaft'])

T('Wahrscheinlichkeiten mit Technologie', """Äpfel unter 150 g sind zu klein für den Verkauf und werden zu Saft gepresst. **Wie viel Prozent der Ernte sind das?**

[[Klick]]

150 g liegt 1,5σ unter μ, die σ-Regeln helfen hier nicht. Die Fläche ist ein Integral der Dichtefunktion. Ihre Gleichung steht in der Formelsammlung, sie ist eine verschobene und gestreckte Form von e[[^−x²]] aus [[Lernpfad: Numerisches Integrieren]]. Wie dort gibt es keine Stammfunktion zum Hinschreiben. Darum rechnet die Technologie.

[[Grafik 1]]

| Schritt | Äpfel unter 150 g |
| Verteilung | N(μ = 180, σ = 20) |
| Skizze | Fläche links von 150 |
| gesucht | P(X ≤ 150) |
| Technologie | ≈ 0,0668 |

Etwa 6,7 % der Äpfel werden zu Saft.

**Technologie:** In GeoGebra (CAS oder Eingabezeile) liefert Normal(180, 20, 150) die Fläche links von 150. Am TI-Nspire: normCdf(−∞, 150, 180, 20). Zur Kontrolle zeigt der Wahrscheinlichkeitsrechner von GeoGebra die Skizze gleich mit.

> **So gehst du vor**
> Verteilung angeben, Skizze mit der gesuchten Fläche, Wahrscheinlichkeit aufschreiben, mit Technologie berechnen, Antwortsatz.
> ~ P(X ≤ a) = Normal(μ, σ, a)
> Der Befehl liefert immer die Fläche **links** von a.""", [g_saft])

T('Rechts von a und zwischen a und b', """Äpfel über 210 g verkauft der Obstbauer als Premium-Äpfel. **Wie viel Prozent sind das?**

[[Klick]]

[[Grafik 1]]

Die ganze Fläche ist 1. Rechts von 210 liegt, was links fehlt:

~ P(X ≥ 210) = 1 − P(X ≤ 210)
~ = 1 − Normal(180, 20, 210) ≈ 0,0668

Genauso viel wie unter 150 g, denn 150 und 210 liegen gleich weit von μ = 180 entfernt.

**Und wie viele Äpfel wiegen zwischen 170 g und 200 g?**

[[Klick]]

[[Grafik 2]]

Von der Fläche links von 200 nimmst du die Fläche links von 170 weg:

~ P(170 ≤ X ≤ 200) = P(X ≤ 200) − P(X ≤ 170)
~ ≈ 0,8413 − 0,3085 ≈ 0,533

Etwa 53 % der Äpfel wiegen zwischen 170 g und 200 g.

> **Flächen unter der Glockenkurve**
> ~ P(X ≥ a) = 1 − P(X ≤ a)
> ~ P(a ≤ X ≤ b) = P(X ≤ b) − P(X ≤ a)
> Weil P(X = a) = 0 ist, ist es egal, ob du < oder ≤ schreibst.

Probiere alle drei Fälle aus, wie im Wahrscheinlichkeitsrechner:

[[Animation nvrechner]]""", [g_premium, g_schale])

A('Übung 2', ['m7-nv-eier', 'm7-nv-fahrt', 'm7-nv-befehl'])

T('Grenzen gesucht: Quantile', """Die schwersten 10 % der Äpfel kommen in eine Geschenkbox. **Ab welcher Masse ist ein Apfel dabei?**

Jetzt ist die Fläche bekannt und die Grenze k gesucht.

[[Klick]]

[[Grafik 1]]

Rechts von k sollen 10 % liegen, also links davon 90 %:

~ P(X ≤ k) = 0,9

In GeoGebra: InversNormal(180, 20, 0.9) ≈ 205,6. Am TI-Nspire: invNorm(0.9, 180, 20). Äpfel ab etwa 206 g kommen in die Geschenkbox.

> **Quantil**
> Die Grenze k mit P(X ≤ k) = p heißt **p-Quantil**. Hier ist 205,6 g das 90-%-Quantil.
> ~ k = InversNormal(μ, σ, p)
> Auch hier zählt immer die Fläche **links** von k.

[[Animation quantil]]

**Typischer Fehler:** InversNormal(180, 20, 0.1) ≈ 154,4 ist die Grenze der **leichtesten** 10 %, nicht der schwersten.""", [g_geschenk])

T('Symmetrische Bereiche um μ', """Der Obstbauer will angeben, in welchem Bereich um 180 g die mittleren 90 % seiner Äpfel liegen. **Wo sind die Grenzen?**

Gesucht ist ein Bereich, der symmetrisch um μ liegt: von 180 − k bis 180 + k.

[[Klick]]

Außerhalb bleiben 10 %, wegen der Symmetrie links 5 % und rechts 5 %. Für die untere Grenze ist also die Fläche links 0,05:

~ InversNormal(180, 20, 0.05) ≈ 147,1

Die untere Grenze liegt 32,9 g unter 180, die obere genauso weit darüber: 180 + 32,9 = 212,9. Die mittleren 90 % der Äpfel wiegen zwischen etwa 147 g und 213 g.

Die Wahrscheinlichkeit des Bereichs nennt man oft γ, griechisch „gamma“. Verändere γ:

[[Animation nvintervall]]

Für γ = 0,95 erhältst du 180 ± 39,2 g, das ist fast μ ± 2σ. Das passt zur σ-Regel mit 95,4 %.

> **Symmetrischer Bereich um μ** mit Wahrscheinlichkeit γ
> Links und rechts bleibt je [[1 − γ | 2]]. Die untere Grenze ist
> ~ InversNormal(μ, σ, [[1 − γ | 2]])
> Die obere Grenze liegt gleich weit über μ.""")

T('μ oder σ gesucht', """Ein Bäcker bäckt Brote. Die Masse streut mit σ = 15 g. Höchstens 2 % der Brote dürfen weniger als 1 000 g wiegen. **Auf welchen Erwartungswert μ muss er die Maschine einstellen?**

[[Klick]]

Jetzt ist μ unbekannt. Schreibe die Bedingung als Gleichung auf und löse sie mit Technologie:

~ P(X ≤ 1000) = 0,02

[[Grafik 1]]

In GeoGebra-CAS: NLöse(Normal(m, 15, 1000) = 0.02, m = 1000) ergibt m ≈ 1030,8. Dabei steht m für μ, und 1000 ist der Startwert für die Suche. Am TI-Nspire: nSolve(normCdf(−∞, 1000, m, 15) = 0.02, m).

Ein größeres μ schiebt die Glocke nach rechts, dann liegen weniger Brote unter 1 000 g. Der Bäcker muss also mindestens μ ≈ 1 031 g einstellen.

**Und wenn μ = 1 000 g fest ist?**

[[Klick]]

Dann muss die Maschine genauer arbeiten. Sollen höchstens 5 % der Brote unter 980 g wiegen, löst du Normal(1000, s, 980) = 0.05 nach s: σ ≈ 12,2 g. Die Standardabweichung darf höchstens 12,2 g sein.

> **μ oder σ gesucht**
> Bedingung als Gleichung aufschreiben, z. B. P(X ≤ 1000) = 0,02, und mit Technologie lösen (NLöse, nSolve).
> Skizze zur Kontrolle: größeres μ schiebt die Glocke nach rechts, kleineres σ macht sie schmäler.""", [g_brot])

A('Übung 3', ['m7-nv-quantil', 'm7-nv-intervall', 'm7-nv-param'])

T('Das Wichtigste auf einen Blick', """| Was? | Regel |
| Glockenkurve | symmetrisch um μ, Maximum bei μ, Wendestellen bei μ ± σ |
| σ-Regeln | μ ± σ: 68,3 %, μ ± 2σ: 95,4 %, μ ± 3σ: 99,7 % |
| links von a | P(X ≤ a) = Normal(μ, σ, a) |
| rechts von a | P(X ≥ a) = 1 − P(X ≤ a) |
| zwischen a und b | P(X ≤ b) − P(X ≤ a) |
| Quantil | k mit P(X ≤ k) = p: InversNormal(μ, σ, p) |
| symmetrisch um μ | untere Grenze: Fläche links [[1 − γ | 2]] |
| μ oder σ gesucht | Gleichung mit NLöse lösen |

**TI-Nspire:** normCdf(a, b, μ, σ), invNorm(p, μ, σ), nSolve.

**Typische Fehler:** bei „mehr als“ das 1 − vergessen, bei InversNormal die Fläche rechts statt links eingesetzt, μ und σ im Befehl vertauscht, beim symmetrischen Bereich links den ganzen Rest statt der Hälfte genommen.

**Matura-Tipp:** Zeichne bei jeder Aufgabe kurz die Glocke und färbe die gesuchte Fläche. Dann siehst du sofort, ob links, rechts oder dazwischen gefragt ist.""")

A('Selbsttest', ['m7-nv-st-2aus5', 'm7-nv-st-luecke', 'm7-nv-st-zuord', 'm7-nv-st-kerze'])

PFADE.append({'id': 'v-m7-normalverteilung', 'm': 7, 'v': 1,
              'neu': 'Fassung 1: Glockenkurve aus dem Histogramm von Äpfeln, μ und σ mit Animation, σ-Regeln, Wahrscheinlichkeiten links, rechts und dazwischen mit Technologie, Quantile, symmetrische Bereiche um μ, μ oder σ gesucht, Selbsttest mit Kerzen.',
              'titel': 'Normalverteilung',
              'beschr': 'Glockenkurve, Bedeutung von μ und σ, σ-Regeln, Wahrscheinlichkeiten und Quantile mit Technologie, symmetrische Bereiche um μ, Parameter gesucht (WS 3.4, WS 3.5).',
              'schritte': _s})
