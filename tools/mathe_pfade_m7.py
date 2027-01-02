"""Lernpfade für Mathematik M7 (Integralrechnung). Wird von tools/mathe_pfade_gen.py importiert.

Auftrag von Johannes (25.12.2026, 20:33–21:12): Stammfunktion und unbestimmtes Integral, Integrationsregeln,
bestimmtes Integral, Flächenberechnung, Wegintegrale, Volumsintegrale, Weitere Anwendungen des Integrals,
zum Schluss numerisches Integrieren (Ober- und Untersummen erst dort).
Textformat wie in mathe_pfade_gen.py: **fett**, [[Zähler | Nenner]], Zeilen mit | = Tabelle, > = Merkbox,
> ~ = zentrierte Formel, ~ = Rechnung mit Strich, [[Klick]], [[Grafik N]], [[Bild name]], [[Animation name]].
"""

import re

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


def _kette(text):
    """Rechenketten in eine Zeile (Johannes 30.12.2026, 18:35): Beginnen alle weiteren Zeilen einer Rechnung mit = oder ≈,
    bekommt die erste Zeile "~> " statt "~ " (patch513). Umformungen mit Strich bleiben Zeile für Zeile."""
    def eine(m):
        z = m.group(0).split('\n')
        weiter = all(re.match(r'(?:> )?~ +(?:[=≈]|[+−·] )', x) for x in z[1:])
        strich = any('|' in re.sub(r'\[\[[^\]]*\]\]', '', x) for x in z)
        return re.sub(r'^((?:> )?)~ ', r'\1~> ', m.group(0)) if weiter and not strich else m.group(0)
    return re.sub(r'(?m)^(?:~ .*(?:\n~ .*)+|> ~ .*(?:\n> ~ .*)+)', eine, text)


def T(titel, text, graphs=None):
    _s.append({'typ': 'text', 'titel': titel, 'text': _kette(_nb(text)), **({'graphs': graphs} if graphs else {})})


def A(titel, ids):
    _s.append({'typ': 'aufgaben', 'titel': titel, 'aufgaben': ids})


# ---------------------------------------------------------------------------
# 1  Stammfunktion und unbestimmtes Integral (AN 3.1, AN 3.2, AN 4.2 für Polynome)
#    Roter Faden: Regenwassertank, der Durchflussmesser misst nur die Zuflussrate z = W′.
# ---------------------------------------------------------------------------
g_auto = {'x': 't in s', 'y': 'v in m/s', 'xmin': 0, 'xmax': 10, 'xstep': 1, 'ymin': 0, 'ymax': 40, 'ystep': 5, 'neben': True,
          'kurven': [{'name': 'v', 'f': '6*x-0.3*x^2+5', 'von': 0, 'bis': 10}],
          'marken': [{'x': 0, 'y': 5, 't': '(0 | 5)', 'pos': 'r'}, {'x': 10, 'y': 35, 't': '(10 | 35)', 'pos': 'u'}],
          'unter': 'Geschwindigkeit des Autos: Sie nimmt immer langsamer zu.'}

_s = []
T('Worum geht es?', """Ein Auto fährt bei Grün an der Ampel los, sein Weg ist s(t) = t² (t in s, s in m). Ableiten liefert die Geschwindigkeit, nochmals ableiten die Beschleunigung.

[[Bild umkehrung]]

**Ein Beschleunigungssensor misst nur a(t). Wie kommst du zur Geschwindigkeit und zum Weg?**

[[Klick]]

Du gehst die Pfeile zurück: von a(t) zu v(t) und von v(t) zu s(t). Diesen Rückweg nennt man **integrieren**. In diesem Lernpfad lernst du, wie das geht, und berechnest damit den Weg eines Autos.""")

T('Die Stammfunktion', """Integrieren heißt: Zu einer Funktion f suchst du eine Funktion F, deren Ableitung f ist.

**Welche Funktion ergibt abgeleitet 4x?**

[[Klick]]

Ein Term mit x² ergibt abgeleitet etwas mit x. Probieren wir:

| f(x) | [[+]] Versuch für F(x) | [[++]] Probe |
| 4x | x² | (x²)′ = 2x, nur halb so viel |
| 4x | 4x² | (4x²)′ = 8x, doppelt so viel |
| 4x | 2x² | (2x²)′ = 4x ✓ |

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

A('Übung 1', ['m7-sf-rueckwaerts'])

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

**Warum n ≠ −1?** Für n = −1 müsstest du durch n + 1 = 0 dividieren. Für x⁻¹ = [[1 | x]] gibt es eine eigene Regel im [[Lernpfad: Integrationsregeln]].""")

T('Faktoren und Summen', """Beim Ableiten bleiben konstante Faktoren stehen, und Summen leitest du gliedweise ab. Beim Integrieren ist es genauso, es ist ja die Umkehrung.

> **Faktorregel und Summenregel**
> ~ ∫ k · f(x) dx = k · ∫ f(x) dx
> ~ ∫ (f(x) ± g(x)) dx = ∫ f(x) dx ± ∫ g(x) dx
> Konstante Faktoren bleiben stehen, Summen werden gliedweise integriert.

**Beispiel:** Du integrierst jeden Summanden einzeln.

~ ∫ (6x² + 4x − 5) dx = 6 · [[x³ | 3]] + 4 · [[x² | 2]] − 5x + C
~ = 2x³ + 2x² − 5x + C

Probe: (2x³ + 2x² − 5x + C)′ = 6x² + 4x − 5 ✓

**Mit Technologie:** Rechne zuerst selbst und kontrolliere dann.
• **GeoGebra (CAS):** Integral(6x^2+4x-5) liefert 2x³ + 2x² − 5x + c₁.
• **TI-Nspire CAS:** Integral-Vorlage ∫(6x^2+4x-5,x), das Ergebnis kommt ohne + C.
• **ClassPad II:** Integral-Vorlage ∫(6x^2+4x-5,x), das Ergebnis kommt ohne + C.""")

A('Übung 2', ['m7-sf-integrale'])

T('Von der Beschleunigung zum Weg', """Zum Zeitpunkt t = 0 fährt ein E-Auto mit 5 m/s auf die Auffahrt einer Autobahn. Ab dann beschleunigt es mit a(t) = 6 − 0,6t (t in s, a in m/s², 0 ≤ t ≤ 10): zuerst stark, dann immer schwächer.

**Wie schnell ist das Auto nach 10 Sekunden, und welchen Weg hat es dann zurückgelegt?**

[[Klick]]

[[Grafik 1]]

**Geschwindigkeit:** v ist eine Stammfunktion von a.

~ v(t) = ∫ a(t) dt
~ = ∫ (6 − 0,6t) dt
~ = 6t − 0,3t² + C₁

[[Klick]]

**Anfangsbedingung:** Zum Zeitpunkt t = 0 fährt das Auto mit 5 m/s, also gilt v(0) = 5.

~ v(0) = 5
~ 6 · 0 − 0,3 · 0² + C₁ = 5
~ C₁ = 5

[[Klick]]

~ v(t) = 6t − 0,3t² + 5
~~
~ v(10) = 6 · 10 − 0,3 · 10² + 5
~ = 60 − 30 + 5 = 35

Nach 10 s fährt das Auto mit 35 m/s, das sind 126 km/h.

[[Klick]]

**Weg:** s ist eine Stammfunktion von v.

~ s(t) = ∫ v(t) dt
~ = ∫ (6t − 0,3t² + 5) dt
~ = 3t² − 0,1t³ + 5t + C₂

[[Klick]]

**Anfangsbedingung:** Der Weg wird ab dem Beginn der Auffahrt gemessen, also gilt s(0) = 0. Einsetzen ergibt C₂ = 0:

~ s(t) = 3t² − 0,1t³ + 5t
~~
~ s(10) = 3 · 10² − 0,1 · 10³ + 5 · 10
~ = 300 − 100 + 50 = 250

Nach 10 s hat das Auto 250 m zurückgelegt.

> **Anfangsbedingungen**
> Eine Anfangsbedingung ist ein bekannter Wert zum Zeitpunkt t = 0, zum Beispiel v(0) oder s(0).
> Bei jedem Integrieren entsteht eine Konstante C. Man bestimmt sie mit einem bekannten Funktionswert: einsetzen und nach C lösen.

[[Klick]]

**Ohne Kontext geht es genauso:** Gesucht ist die Funktion f mit f′(x) = x², deren Graph durch P(3 | 5) geht.

~ f(x) = ∫ x² dx
~ = [[x³ | 3]] + C
~~
~ f(3) = 5
~ [[3³ | 3]] + C = 5
~ 9 + C = 5 | − 9
~ C = −4

Also ist f(x) = [[x³ | 3]] − 4.""", [g_auto])

A('Übung 3', ['m7-sf-anfahren', 'm7-sf-punkt'])

T('Graph von f und Graph von F', """Weil F′ = f gilt, kannst du am Graphen von f ablesen, wie der Graph einer Stammfunktion F verläuft. In der Animation siehst du oben den Graphen von f(x) = x² − 4, unten entsteht der Graph einer Stammfunktion F.

[[Animation stammgraph2]]

**Wo hat F einen Hochpunkt?**

[[Klick]]

Bei x = −2: Links davon ist f > 0, also steigt F. Rechts davon ist f < 0, also fällt F.

[[Klick]]

**Und was macht F bei x = 0, wo f einen Tiefpunkt hat?**

[[Klick]]

Dort fällt F am steilsten, F hat also eine Wendestelle.

> **Vom Graphen von f zum Graphen einer Stammfunktion F**
> | Graph von f | Graph von F |
> | f(x) > 0 | streng monoton steigend |
> | f(x) < 0 | streng monoton fallend |
> | Nullstelle, Wechsel von + nach − | Hochpunkt |
> | Nullstelle, Wechsel von − nach + | Tiefpunkt |
> | Hoch- oder Tiefpunkt | Wendepunkt |
> | Polynom vom Grad n | Polynom vom Grad n\u00a0+\u00a01 |""")

T('Der NEW-Trick rückwärts', """Den NEW-Trick kennst du aus dem [[Lernpfad: Kurvendiskussion]]. Beim Ableiten rückt das Wort nach rechts.

**Wohin rückt es beim Integrieren?**

[[Klick]]

[[Bild newstamm]]

> **NEW beim Integrieren**
> **N**ullstelle, **E**xtremstelle, **W**endestelle: Beim Integrieren rückt das Wort **NEW** um einen Platz nach links.
> | F | **N** | **E** | **W** | |
> | f | | **N** | **E** | **W** |
> Lies senkrecht:
> • Über dem N von f steht ein E: Nullstellen von f (mit Vorzeichenwechsel) sind Extremstellen von F.
> • Über dem E von f steht ein W: Extremstellen von f sind Wendestellen von F.

Unter dem N von F steht nichts: Die Nullstellen von F kann man an f nicht ablesen, denn F ist nur bis auf + C festgelegt.""")

A('Übung 4', ['m7-sf-graph'])

T('Das Wichtigste auf einen Blick', """| Was? | Formel oder Regel |
| Stammfunktion | F′(x) = f(x), Probe durch Ableiten |
| alle Stammfunktionen | F(x) + C, Graphen in y-Richtung verschoben |
| unbestimmtes Integral | ∫ f(x) dx = F(x) + C |
| Potenzregel | ∫ xⁿ dx = [[xⁿ⁺¹ | n + 1]] + C für n ≠ −1 |
| Faktor und Summe | Faktoren bleiben stehen, Summen gliedweise |
| Bewegungen | v(t) = ∫ a(t) dt, s(t) = ∫ v(t) dt |
| Anfangsbedingung | bekannten Wert einsetzen, C berechnen |
| f > 0 bzw. f < 0 | F steigt bzw. F fällt |
| Vorzeichenwechsel von f | Extremstelle von F |
| Extremstelle von f | Wendestelle von F |
| NEW-Trick | bei F rückt NEW um einen Platz nach links |

**Technologie:** [[GeoGebra: GeoGebra Integral(f), im CAS mit c₁.]] [[TI-Nspire: TI-Nspire ∫(f(x),x), ohne + C.]] [[ClassPad: ClassPad ∫(f(x),x), ohne + C.]]

**Typische Fehler:** abgeleitet statt integriert, nicht durch die neue Hochzahl dividiert, Konstante vergessen (∫ 5 dx = 5x, nicht 5), + C beim unbestimmten Integral vergessen, Anfangsbedingung nicht verwendet.""")

A('Selbsttest', ['m7-sf-st-2aus5', 'm7-sf-st-sbahn'])

PFADE.append({'id': 'v-m7-stammfunktion', 'm': 7, 'v': 10,
              'neu': 'Fassung 10: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 9: Beispiel mit dem Auto jetzt mit Anfangsgeschwindigkeit 5 m/s, damit die Konstante wirklich gebraucht wird, Einsetzen und Ausrechnen getrennt, NEW-Trick in einem eigenen Schritt mit Bild, weniger Aufgaben, Bilder neben dem Text, kürzer. Brüche und Wurzeln kommen jetzt im Lernpfad „Integrationsregeln“. Fassung 8: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 7: Beim Graphen von f und F steht der NEW-Trick (Nullstelle, Extremstelle, Wendestelle; bei F rückt das Wort um einen Platz nach links). Fassung 6: Übung „Moped beschleunigt“ und Selbsttest „S-Bahn“ mit Anfangswerten ungleich 0, damit die Konstanten wirklich bestimmt werden müssen. Fassung 5: Beim Auto steht der Zwischenschritt v(t) = ∫ a(t) dt = ∫ (6 − 0,6t) dt, ebenso beim Weg. Fassung 4: Neuer Schritt „Die Potenzregel entdecken“ mit Probierfeld (F(x) eintippen, die Probe F′(x) rechnet sofort mit), mehr Abstand vor n ≠ −1. Fassung 3: Einstieg kürzer, ohne Tabelle der Umkehrungen, gleich mit dem anfahrenden Auto. Fassung 2: Einstieg über s(t) → v(t) → a(t), Stammfunktion ohne Kontext, Potenzregel für n ≠ −1, gleich danach Beispiel Auto: aus a(t) mit Anfangsbedingungen v(t) und s(t), Brüche und Wurzeln integrieren, Selbsttest mit anfahrender S-Bahn.',
              'titel': 'Stammfunktion und unbestimmtes Integral',
              'beschr': 'Integrieren als Umkehrung des Ableitens: Stammfunktion, Integrationskonstante, unbestimmtes Integral, Potenzregel, von der Beschleunigung zu Geschwindigkeit und Weg, Graphen von f und F (AN 3.1, AN 3.2, AN 4.2).',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 2  Integrationsregeln (AN 4.2): Potenzregel für alle Hochzahlen ≠ −1, 1/x, eˣ, sin, cos, f(k · x), Umformen.
#    Ohne Kontexte (Johannes 30.12.2026, 17:51: „in diesen Kapitel ist der kontext nicht so wichtig“), nur die Regeln.
#    Baum, Atmung und Kaffee kommen in Lernpfad 7 (Änderungsraten).
# ---------------------------------------------------------------------------
g_ln = {'x': 'x', 'y': 'y', 'xmin': 0, 'xmax': 6, 'xstep': 1, 'ymin': -2, 'ymax': 3, 'ystep': 1, 'neben': True,
        'kurven': [{'name': 'ln', 'f': 'ln(x)', 'von': 0.13, 'bis': 6}, {'name': '1/x', 'f': '1/x', 'von': 0.34, 'bis': 6, 'farbe': '#c0392b', 'strich': '7 5'}],
        'sekante': {'modus': 'tangente', 'b': 2, 'von': 0.5, 'bis': 5.5, 'schritt': 0.1, 'var': 'x', 'fn': 'ln', 'bn': 'x', 'was': 'Steigung von ln', 'nk': 3},
        'unter': 'Blau: ln(x), rot gestrichelt: 1/x. Zieh P und vergleiche die Steigung von ln mit dem Wert der roten Kurve an derselben Stelle.'}

_s = []
T('Worum geht es?', """Aus dem letzten Lernpfad kennst du die Potenzregel. **Zu welchen dieser Funktionen findest du damit eine Stammfunktion?**

| f(x) | x³ | [[1 | x²]] | √x | [[1 | x]] | eˣ | cos(3x) |
| F(x) | [[+]][[x⁴ | 4]] | [[+]]? | [[+]]? | [[+]]? | [[+]]? | [[+]]? |

[[Klick]]

Bei [[1 | x²]] und √x hilft die Potenzregel auch, wenn du sie zuerst als Potenz schreibst. Für die anderen Funktionen brauchst du neue Regeln.

Jede Ableitungsregel ist, rückwärts gelesen, eine Integrationsregel. Mit der Probe durch Ableiten kontrollierst du dein Ergebnis selbst.""")

T('Brüche und Wurzeln', """Die Potenzregel gilt auch für negative und gebrochene Hochzahlen. Brüche und Wurzeln schreibst du dafür zuerst als Potenz:

| Term | [[1 | x²]] | √x | ³√x | [[1 | √x]] |
| als Potenz | [[+]] x⁻² | [[+]] x[[^½]] | [[+]] x[[^1/3]] | [[+]] x[[^−½]] |

[[Klick]]

**Wie integrierst du [[1 | x²]] und √x?** Hochzahl um 1 erhöhen, dann durch die neue Hochzahl dividieren:

[[Spalten Linie]]

Neue Hochzahl: −2 + 1 = −1

~ ∫ x⁻² dx = [[x⁻¹ | −1]] + C
~ = −[[1 | x]] + C

[[Spalte]]

Neue Hochzahl: ½ + 1 = [[3 | 2]]

~ ∫ x[[^½]] dx = [[x[[^3/2]] ÷ [[3 | 2]]]] + C
~ = [[2 | 3]] · x[[^3/2]] + C
~ = [[2 | 3]] · √(x³) + C

[[/Spalten]]

Durch [[3 | 2]] dividieren heißt mit [[2 | 3]] multiplizieren.

**Ein Faktor davor bleibt stehen:**

~ ∫ [[30 | √x]] dx = ∫ 30 · x[[^−½]] dx
~ = 30 · [[x[[^½]] ÷ ½]] + C
~ = 60 · √x + C

[[Klick]]

> **Brüche und Wurzeln integrieren**
> Zuerst als Potenz schreiben: [[1 | xⁿ]] = x⁻ⁿ, √x = x[[^½]], ⁿ√x = x[[^1/n]].
> Dann die Potenzregel verwenden (in der Formelsammlung heißt die Hochzahl q):
> ~ ∫ xⁿ dx = [[xⁿ⁺¹ | n + 1]] + C   (n ≠ −1)""")

A('Übung 1', ['m7-ir-potenz'])

T('Der Sonderfall 1/x', """Mit der Potenzregel wäre ∫ x⁻¹ dx = [[x⁰ | 0]]. Durch 0 kann man aber nicht dividieren. Es muss eine andere Funktion sein, die abgeleitet [[1 | x]] ergibt.

**Probier es aus:** Zieh den Punkt P auf dem Graphen von ln(x) an verschiedene Stellen. Vergleiche die Steigung der Tangente mit dem Wert von [[1 | x]] (rote Kurve) an derselben Stelle.

[[Grafik 1]]

[[Klick]]

Die Funktion ln(x) hat bei x = 2 die Steigung [[1 | 2]], bei x = 4 die Steigung [[1 | 4]]. Es gilt überall (ln x)′ = [[1 | x]].

> **Stammfunktion von [[1 | x]]**
> ~ ∫ [[1 | x]] dx = ln(x) + C   (für x > 0)
> In der Formelsammlung steht der Logarithmus vom Betrag von x, dann gilt die Regel auch für negative x.

**Beispiel:** ∫ [[5 | x]] dx = 5 · ln(x) + C

**Typischer Fehler:** ∫ [[1 | x²]] dx ist nicht ln(x²). Nur [[1 | x]] ergibt den Logarithmus, [[1 | x²]] = x⁻² integrierst du mit der Potenzregel.""", [g_ln])

T('eˣ, sin und cos integrieren', """[[Spalten]]
**eˣ**

~ (eˣ)′ = eˣ
~ ∫ eˣ dx = eˣ + C
[[Spalte]]
**cos(x)**

~ (sin x)′ = cos x
~ ∫ cos(x) dx = sin(x) + C
[[/Spalten]]

**Und welche Funktion ergibt abgeleitet sin(x)?** Schau in der Animation zu, wie unten eine Stammfunktion F entsteht.

[[Animation stammregeln]]

[[Klick]]

Am Anfang ist sin(x) > 0, also muss F steigen. Der Graph von cos(x) fällt dort, der von −cos(x) steigt.

~ F(x) = −cos(x)

Probe: (−cos x)′ = −⁠(−sin x) = sin x ✓

> **Grundintegrale aus der Formelsammlung**
> | f(x) | Stammfunktion F(x) |
> | xⁿ (n ≠ −1) | [[xⁿ⁺¹ | n + 1]] |
> | [[1 | x]] | ln(x) für x > 0 |
> | eˣ | eˣ |
> | sin(x) | −cos(x) |
> | cos(x) | sin(x) |
> x im Bogenmaß. Faktoren bleiben stehen, Summen werden gliedweise integriert.

**Merkhilfe:** Beim Ableiten geht es im Kreis sin → cos → −sin → −cos → sin. Beim Integrieren gehst du den Kreis rückwärts.

**Beispiel:** ∫ (eˣ − 4 · sin x) dx = eˣ + 4 · cos(x) + C""")

A('Übung 2', ['m7-ir-grund'])

T('Die Regel für f(k · x)', """Beim Ableiten von f(k · x) kommt k als Faktor dazu, zum Beispiel (sin(3x))′ = 3 · cos(3x).

**Was ist dann eine Stammfunktion von cos(3x)?**

[[Klick]]

Beim Integrieren dividierst du durch k = 3:

~ ∫ cos(3x) dx = [[1 | 3]] · sin(3x) + C

Probe: ([[1 | 3]] · sin(3x))′ = [[1 | 3]] · 3 · cos(3x) = cos(3x) ✓

> **Regel für f(k · x)**
> ~ ∫ f(k · x) dx = [[1 | k]] · F(k · x) + C
> Dabei ist F eine Stammfunktion von f und k ≠ 0.

**Zwei weitere Beispiele:**

~ ∫ e[[^2x]] dx = [[1 | 2]] · e[[^2x]] + C
~~
~ ∫ sin(5x) dx = −[[1 | 5]] · cos(5x) + C

**Ein Faktor davor bleibt stehen:**

~ ∫ 6 · e[[^3x]] dx = 6 · [[1 | 3]] · e[[^3x]] + C
~ = 2 · e[[^3x]] + C""")

A('Übung 3', ['m7-ir-kx'])

T('Zuerst umformen', """Für Produkte und Quotienten gibt es keine einfache Integrationsregel.

**Wie integrierst du ∫ (x + 1)² dx und ∫ [[x³ + 2x | x]] dx?**

[[Klick]]

Forme zuerst so um, dass eine Summe von Potenzen dasteht:

~ ∫ (x + 1)² dx = ∫ (x² + 2x + 1) dx
~ = [[x³ | 3]] + x² + x + C
~~
~ ∫ [[x³ + 2x | x]] dx = ∫ (x² + 2) dx
~ = [[x³ | 3]] + 2x + C

**Typischer Fehler:** ∫ x · x dx ist nicht [[x² | 2]] · [[x² | 2]]. Richtig ist ∫ x² dx = [[x³ | 3]] + C.

[[Klick]]

**Tipp:** Wenn du unsicher bist, verwende Technologie:
• **GeoGebra (CAS):** Integral((x + 1)^2, x)
• **TI-Nspire CAS:** ∫((x+1)^2,x)
• **ClassPad II:** ∫((x+1)^2,x)

Sieht das Ergebnis anders aus als deines, mach die Probe und leite es ab: [[GeoGebra: Ableitung(x^3/3 + x^2 + x, x) in GeoGebra.]] [[TI-Nspire: d(x^3/3+x^2+x,x) am TI-Nspire.]] [[ClassPad: diff(x^3/3+x^2+x,x) am ClassPad.]] Kommt die Funktion im Integral heraus, hast du richtig gerechnet.

[[Klick]]

**Kann man jede Funktion so integrieren?**

[[Klick]]

Nein. Zu f(x) = e[[^−x²]], der Glockenkurve, gibt es zwar Stammfunktionen, man kann sie aber nicht mit den uns bekannten Funktionen hinschreiben. Wie man solche Integrale trotzdem berechnet, lernst du im [[Lernpfad: Numerisches Integrieren]].""")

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

A('Selbsttest', ['m7-ir-st-2aus5', 'm7-ir-st-punkt'])

PFADE.append({'id': 'v-m7-integrationsregeln', 'm': 7, 'v': 6,
              'neu': 'Fassung 6: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 5: Kürzer und klarer: nur noch die Regeln, Brüche und Wurzeln kommen jetzt hier (bisher im Lernpfad „Stammfunktion und unbestimmtes Integral“), die Anwendungen kommen im Lernpfad „Weitere Anwendungen des Integrals“. Rechnungen Zeile für Zeile, Tipp zum Kontrollieren mit Technologie, weniger Aufgaben, neue Aufgabe mit Punkt im Selbsttest, bei „Zuerst umformen“ eine falsche Lösung ausgebessert. Fassung 4: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 3: mehr Abstand vor n ≠ −1 in der Potenzregel. Fassung 2: Brüche und Wurzeln kommen jetzt schon im Lernpfad „Stammfunktion und unbestimmtes Integral“ vor, hier nur noch als Wiederholung am Baum.',
              'titel': 'Integrationsregeln',
              'beschr': 'Wurzeln und Brüche als Potenzen integrieren, 1/x, eˣ, sin und cos, die Regel für f(k · x) und Umformen vor dem Integrieren (AN 4.2).',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 3  Bestimmtes Integral (AN 4.2, AN 4.3): Definition [F(x)] mit Grenzen, Bedeutung als Fläche (nur über der x-Achse),
#    Rechenregeln, Grenze gesucht, Parameter gesucht. Ohne Flächenfunktion (Johannes 30.12., 18:09), Nullstellen und Flächen unter der x-Achse erst in „Flächenberechnung“.
#    Keine Streifen/Ober- und Untersummen (Johannes 21:12, erst im Lernpfad „Numerisches Integrieren“).
# ---------------------------------------------------------------------------
GRUEN = '#2ecc71'
ROT = '#e74c3c'
g_trap = {'x': 'x', 'y': 'f(x)', 'xmin': 0, 'xmax': 4, 'xstep': 1, 'ymin': 0, 'ymax': 8, 'ystep': 2, 'neben': True,
          'kurven': [{'name': 'f(x) = 2x', 'f': '2*x', 'von': 0, 'bis': 4, 'fuell': {'von': 1, 'bis': 3, 'farbe': GRUEN, 'deck': 0.35}}],
          'marken': [{'x': 1, 'y': 2, 't': '(1 | 2)', 'pos': 'l'}, {'x': 3, 'y': 6, 't': '(3 | 6)', 'pos': 'l'}],
          'unter': 'Die Fläche zwischen Graph und x-Achse von 1 bis 3'}
g_tor = {'x': 'x in m', 'y': 'f(x) in m', 'xmin': -0.5, 'xmax': 5, 'xticks': [], 'ymin': -0.5, 'ymax': 5, 'yticks': [], 'neben': True,
         'stellen': [{'x': 0, 'n': 'x₁', 'z': 1, 'pos': 'ur'}, {'x': 4, 'n': 'x₂', 'z': 1, 'pos': 'u'}],
         'kurven': [{'name': 'f(x) = 4x − x²', 'f': '4*x-x^2', 'von': 0, 'bis': 4, 'fuell': {'von': 0, 'bis': 4, 'farbe': GRUEN, 'deck': 0.35}}],
         'unter': 'Das Scheunentor im Koordinatensystem'}

_s = []
T('Das bestimmte Integral', """Beim unbestimmten Integral kommt eine Funktion mit + C heraus. Beim **bestimmten Integral** gibt es zusätzlich zwei Grenzen a und b. Heraus kommt eine **Zahl**.

> **Bestimmtes Integral**
> F ist eine Stammfunktion von f:
> ~ [[∫ a bis b]] f(x) dx = [[Strich]] F(x) [[Strich a bis b]] = F(b) − F(a)
> a heißt untere Grenze, b obere Grenze.

**Berechne [[∫ 1 bis 3]] 2x dx.**

[[Klick]]

Schreib zuerst die Stammfunktion mit den Grenzen an. Setz dann die obere und die untere Grenze ein:

~ [[∫ 1 bis 3]] 2x dx = [[Strich]] x² [[Strich 1 bis 3]]
~ = 3² − 1²
~ = 8

**Warum brauchst du hier kein + C?**

[[Klick]]

C fällt beim Subtrahieren weg:

~ (3² + C) − (1² + C) = 3² − 1²

**Berechne [[∫ −1 bis 2]] 3x² dx.**

[[Klick]]

Setz negative Zahlen immer in Klammern ein:

~ [[∫ −1 bis 2]] 3x² dx = [[Strich]] x³ [[Strich −1 bis 2]]
~ = 2³ − (−1)³
~ = 8 − (−1)
~ = 9

**Mit Technologie:**
• **GeoGebra (CAS):** Integral(3x^2, -1, 2)
• **TI-Nspire CAS:** ∫(3x^2,x,-1,2)
• **ClassPad II:** ∫(3x^2,x,-1,2)""")

T('Das Integral ist eine Fläche', """**Wie groß ist die grüne Fläche? Berechne sie ohne Integral.**

[[Grafik 1]]

[[Klick]]

Es ist ein Trapez. Die parallelen Seiten sind 2 und 6 lang, der Abstand ist 2:

~ A = [[(2 + 6) · 2 | 2]]
~ = 8

**Vergleiche mit [[∫ 1 bis 3]] 2x dx. Was fällt dir auf?**

[[Klick]]

Das Integral ist auch 8, es gibt also den Flächeninhalt an. Das gilt auch, wenn der Rand krumm ist.

> **Das bestimmte Integral als Fläche**
> Liegt der Graph von f zwischen a und b über der x-Achse, ist das bestimmte Integral der Inhalt der Fläche zwischen Graph und x-Achse:
> ~~
> ~ A = [[∫ a bis b]] f(x) dx
> ~ = F(b) − F(a)
> ~~
> [[Skizze bi-allg]]""", [g_trap])

T('Das Scheunentor', """Das Tor einer alten Scheune hat die Form eines Parabelbogens.

[[Bild scheune]]

Der Boden liegt auf der x-Achse. Der Bogen ist der Graph von f(x) = 4x − x² (x und f(x) in m).

**Wie breit ist das Tor am Boden? Berechne dann den Flächeninhalt der Toröffnung.**

[[Klick]]

[[Grafik 1]]

**Breite:** Am Boden ist f(x) = 0. Heb x heraus, dann hilft der Produkt-Null-Satz:

~ 4x − x² = 0
~ x · (4 − x) = 0
~ x₁ = 0, x₂ = 4

[[Zeig]]

Das Tor ist 4 m breit.

**Fläche:** Die Nullstellen sind die Grenzen des Integrals:

~ A = [[∫ 0 bis 4]] (4x − x²) dx
~ = [[Strich]] 2x² − [[x³ | 3]] [[Strich 0 bis 4]]
~ = (2 · 4² − [[4³ | 3]]) − 0
~ = 32 − [[64 | 3]]
~ = [[32 | 3]] ≈ 10,67 m²

Zum Vergleich: Ein Quadrat mit 4 m Seitenlänge hat 16 m².""", [g_tor])

A('Übung 1', ['m7-bi-kette', 'm7-bi-ausdruck'])

T('Rechenregeln', """Faktoren bleiben stehen, Summen integrierst du gliedweise. Dazu kommen zwei Regeln für die Grenzen:

| Regel | Beispiel |
| Faktor | [[∫ 0 bis 3]] 5x² dx = 5 · [[∫ 0 bis 3]] x² dx |
| Summe | [[∫ 0 bis 3]] (x² + 1) dx = [[∫ 0 bis 3]] x² dx + [[∫ 0 bis 3]] 1 dx |
| Intervall teilen | [[∫ 0 bis 3]] x² dx = [[∫ 0 bis 1]] x² dx + [[∫ 1 bis 3]] x² dx |
| gleiche Grenzen | [[∫ 2 bis 2]] x² dx = 0 |

**Von einer Funktion f weiß man: [[∫ 1 bis 4]] f(x) dx = 6. Berechne [[∫ 1 bis 4]] (2 · f(x) + 1) dx.**

[[Klick]]

~ [[∫ 1 bis 4]] (2 · f(x) + 1) dx = 2 · [[∫ 1 bis 4]] f(x) dx + [[∫ 1 bis 4]] 1 dx
~ = 2 · 6 + 3
~ = 15

[[Klick]]

[[Bild bi-eins]]

**Achtung:** Auch die 1 wird integriert. [[∫ 1 bis 4]] 1 dx ist die Fläche eines Rechtecks, 3 breit und 1 hoch:

~ [[∫ 1 bis 4]] 1 dx = 3 · 1
~ = 3""")

A('Übung 2', ['m7-bi-teilen'])

T('Eine Grenze ist gesucht', """**Für welche obere Grenze b > 0 gilt [[∫ 0 bis b]] x² dx = 72?**

[[Bild bi-grenze]]

[[Klick]]

Rechne mit b wie mit einer Zahl:

~ [[∫ 0 bis b]] x² dx = 72
~ [[Strich]] [[x³ | 3]] [[Strich 0 bis b]] = 72
~ [[b³ | 3]] − 0 = 72 | · 3
~ b³ = 216 | ∛
~ b = 6

**Mit Technologie:**
• **GeoGebra (CAS):** Löse(Integral(x^2, 0, b) = 72, b)
• **TI-Nspire CAS:** solve(∫(x^2,x,0,b)=72,b)
• **ClassPad II:** solve(∫(x^2,x,0,b)=72,b)""")

T('Ein Parameter ist gesucht', """Der Graph von f(x) = x² + c begrenzt mit der x-Achse zwischen 0 und 3 eine Fläche mit dem Inhalt 15.

**Wie groß ist c?**

[[Bild bi-param]]

[[Klick]]

Auch c wird integriert, daraus wird c · x:

~ [[∫ 0 bis 3]] (x² + c) dx = 15
~ [[Strich]] [[x³ | 3]] + c · x [[Strich 0 bis 3]] = 15
~ (9 + 3c) − 0 = 15 | − 9
~ 3c = 6 | : 3
~ c = 2

**Mit Technologie:**
• **GeoGebra (CAS):** Löse(Integral(x^2 + c, x, 0, 3) = 15, c)
• **TI-Nspire CAS:** solve(∫(x^2+c,x,0,3)=15,c)
• **ClassPad II:** solve(∫(x^2+c,x,0,3)=15,c)

> **Grenze oder Parameter gesucht**
> 1. Integral gleich dem vorgegebenen Wert setzen
> 2. Stammfunktion bilden und Grenzen einsetzen
> 3. Gleichung nach der gesuchten Größe lösen""")

A('Übung 3', ['m7-bi-grenze', 'm7-bi-param'])

T('Das Wichtigste auf einen Blick', """| Was? | Formel oder Regel |
| bestimmtes Integral | [[∫ a bis b]] f(x) dx = F(b) − F(a), eine Zahl |
| Graph über der x-Achse | Integral = Flächeninhalt |
| Faktor, Summe | gliedweise integrieren, auch Konstanten |
| Intervall teilen | Integrale addieren |
| Grenze oder Parameter gesucht | Integral gleich dem Wert setzen, Gleichung lösen |

**Technologie:** [[GeoGebra: GeoGebra Integral(f, a, b).]] [[TI-Nspire: TI-Nspire ∫(f(x),x,a,b).]] [[ClassPad: ClassPad ∫(f(x),x,a,b).]]

**Typische Fehler:** F(a) − F(b) statt F(b) − F(a), in f statt in F eingesetzt, Vorzeichenfehler bei negativen Grenzen, Konstante nicht mitintegriert ([[∫ 1 bis 4]] 1 dx = 3, nicht 1).""")

A('Selbsttest', ['m7-bi-st-flaechen', 'm7-bi-st-bauplatz'])

PFADE.append({'id': 'v-m7-bestimmtes-integral', 'm': 7, 'v': 5,
              'neu': 'Fassung 5: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 4: Neuer Aufbau: zuerst die Definition mit Beispiel, dann die Bedeutung als Fläche mit Skizze, nur Graphen über der x-Achse, weniger Aufgaben, Grenze oder Parameter gesucht. Flächen unter der x-Achse und Nullstellen kommen jetzt in „Flächenberechnung“. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Scheunentor (Parabelbogen) als Einstieg, Flächenfunktion mit Animation (A′ = f), Hauptsatz und bestimmtes Integral, Fläche unter der x-Achse, Rechenregeln, Grenze gesucht, Parameter gesucht (f(x) = a − x², Fläche 36), Selbsttest mit Bauplatz am Bach.',
              'titel': 'Bestimmtes Integral',
              'beschr': 'Bestimmtes Integral berechnen, Bedeutung als Fläche zwischen Graph und x-Achse, Rechenregeln, gesuchte Grenzen und Parameter (AN 4.2, AN 4.3).',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 4  Flächenberechnung (AN 4.3): Fläche über Nullstellen hinweg, Fläche zwischen zwei Graphen,
#    mehr als zwei Schnittstellen, zusammengesetzte Flächen, Parameter gesucht (Johannes 25.12., 21:00).
#    Keine Streifen/Ober- und Untersummen (erst im Lernpfad „Numerisches Integrieren“).
# ---------------------------------------------------------------------------
_s = []
GRAU = '#95a5a6'
g_unter = {'x': 'x', 'y': 'f(x)', 'xmin': -1, 'xmax': 5, 'xticks': [], 'ymin': -5, 'ymax': 2, 'yticks': [], 'neben': True,
          'stellen': [{'x': 0, 'n': 'x₁', 'z': 1, 'pos': 'ol'}, {'x': 4, 'n': 'x₂', 'z': 1, 'pos': 'or'}],
           'kurven': [{'name': 'f(x) = x² − 4x', 'f': 'x^2-4*x', 'von': -0.6, 'bis': 4.6, 'fuell': {'von': 0, 'bis': 4, 'farbe': ROT, 'deck': 0.3}}],
           'unter': 'Rot: Diese Fläche zählt im Integral negativ.'}

g_hook = {'x': 'x', 'y': 'f(x)', 'xmin': -1, 'xmax': 4, 'xticks': [], 'ymin': -2, 'ymax': 4, 'yticks': [], 'neben': True,
          'stellen': [{'x': 0, 'n': 'x₁', 'z': 1, 'pos': 'ul'}, {'x': 2, 'n': 'x₂', 'z': 1, 'pos': 'ol'}, {'x': 3, 'n': '3'}],
          'kurven': [{'name': 'f(x) = x² − 2x', 'f': 'x^2-2*x', 'von': -0.7, 'bis': 3.2,
                      'fuell': [{'von': 0, 'bis': 2, 'farbe': ROT, 'deck': 0.3}, {'von': 2, 'bis': 3, 'farbe': GRUEN, 'deck': 0.35}]}],
          'marken': [{'x': 1, 'y': -0.45, 't': 'A₁', 'punkt': False}, {'x': 2.68, 'y': 0.55, 't': 'A₂', 'punkt': False}],
          'unter': 'Rot zählt im Integral negativ, grün positiv.'}
g_logo = {'x': 'x in cm', 'y': 'y in cm', 'xmin': -3, 'xmax': 3, 'xticks': [], 'ymin': -3, 'ymax': 5, 'yticks': [], 'neben': True,
          'stellen': [{'x': -2, 'n': 'x₁', 'z': 1, 'pos': 'ul'}, {'x': 2, 'n': 'x₂', 'z': 1, 'pos': 'ur'}],
          'kurven': [{'name': 'f(x) = 4 − x²', 'f': '4-x^2', 'von': -2.8, 'bis': 2.8,
                      'fuell': {'von': -2, 'bis': 2, 'zu': '0.5*x^2-2', 'farbe': GRUEN, 'deck': 0.35}},
                     {'name': 'g(x) = 0,5x² − 2', 'f': '0.5*x^2-2', 'von': -3, 'bis': 3}],
          'unter': 'Das Logo liegt zwischen den Graphen von f (oben) und g (unten).'}
g_drei = {'x': 'x', 'y': 'y', 'xmin': -1.5, 'xmax': 1.5, 'xticks': [], 'ymin': -1.5, 'ymax': 1.5, 'yticks': [], 'neben': True,
          'stellen': [{'x': -1, 'y': -1, 'n': 'x₁', 'z': 1, 'pos': 'o'}, {'x': 0, 'n': 'x₂', 'z': 1, 'pos': 'ur'}, {'x': 1, 'y': 1, 'n': 'x₃', 'z': 1, 'pos': 'u'}],
          'kurven': [{'name': 'f(x) = x³', 'f': 'x^3', 'von': -1.14, 'bis': 1.14,
                      'fuell': [{'von': -1, 'bis': 0, 'zu': 'x', 'farbe': GRUEN, 'deck': 0.35}, {'von': 0, 'bis': 1, 'zu': 'x', 'farbe': ROT, 'deck': 0.3}]},
                     {'name': 'g(x) = x', 'f': 'x', 'von': -1.5, 'bis': 1.5}],
          'unter': 'Grün: f liegt oben. Rot: g liegt oben.'}
g_zus = {'x': 'x', 'y': 'y', 'xmin': -0.5, 'xmax': 2.5, 'xticks': [], 'ymin': -0.5, 'ymax': 2.5, 'yticks': [], 'neben': True,
          'stellen': [{'x': 1, 'y': 1, 'n': 'a', 'z': 1, 'pos': 'u'}, {'x': 2, 'n': 'b', 'z': 1, 'pos': 'u'}],
         'kurven': [{'name': 'y = x²', 'f': 'x^2', 'von': -0.4, 'bis': 1.55, 'fuell': {'von': 0, 'bis': 1, 'farbe': GRUEN, 'deck': 0.35}},
                    {'name': 'y = −x + 2', 'f': '2-x', 'von': -0.3, 'bis': 2.4, 'fuell': {'von': 1, 'bis': 2, 'farbe': GRUEN, 'deck': 0.35}}],
         'marken': [{'x': 0.8, 'y': 0.22, 't': 'A₁', 'punkt': False}, {'x': 1.3, 'y': 0.3, 't': 'A₂', 'punkt': False}],
         'unter': 'Links begrenzt die Parabel, rechts die Gerade, unten die x-Achse.'}

T('Fläche unter der x-Achse', """Bisher lag der Graph immer über der x-Achse. Der Graph von f(x) = x² − 4x schließt mit der x-Achse eine Fläche **darunter** ein.

In diesem Kapitel berechnest du alle Integrale mit **Technologie**. Zwischenschritte schreibst du nicht mehr an.

[[Grafik 1]]

**Von wo bis wo reicht die Fläche?**

[[Klick]]

Von Nullstelle zu Nullstelle:

~ x² − 4x = 0
~ x · (x − 4) = 0
~ x₁ = 0, x₂ = 4

[[Zeig]]

**Berechne das Integral mit diesen Grenzen. Was fällt dir auf?**

[[Klick]]

~ [[∫ 0 bis 4]] (x² − 4x) dx = −[[32 | 3]] ≈ −10,67

**Mit Technologie:**
• **GeoGebra (CAS):** Integral(x^2 - 4x, 0, 4)
• **TI-Nspire CAS:** ∫(x^2-4x,x,0,4)
• **ClassPad II:** ∫(x^2-4x,x,0,4)

Das Integral ist negativ, weil alle Funktionswerte zwischen 0 und 4 negativ sind. Der Flächeninhalt ist A = [[32 | 3]] ≈ 10,67.

> **Graph unter der x-Achse**
> Liegt der Graph von f zwischen a und b unter der x-Achse, ist das Integral negativ. Der Flächeninhalt A ist dann der **Betrag** des Integrals.
> ~~
> ~ A = [[Betrag]] [[∫ a bis b]] f(x) dx [[/Betrag]]
> ~~
> [[Skizze fb-unter]]""", [g_unter])

A('Übung 1', ['m7-bi-nullstellen'])

T('Fläche über Nullstellen hinweg', """Technologie liefert für das Integral [[∫ 0 bis 3]] (x² − 2x) dx den Wert 0.

[[Grafik 1]]

**Ist die Fläche zwischen dem Graphen und der x-Achse von 0 bis 3 wirklich 0?**

[[Klick]]

Nein. Das Integral zählt A₁ negativ und A₂ positiv. Beide Flächen sind gleich groß, also heben sie sich im Integral auf.

> **Fläche über Nullstellen hinweg**
> Integriere nie über eine Nullstelle hinweg.
> 1. Nullstellen berechnen
> 2. dort teilen und jedes Teilintegral einzeln berechnen
> 3. Beträge der Teilintegrale addieren

**Nullstellen:**

~ x² − 2x = 0
~ x · (x − 2) = 0
~ x₁ = 0, x₂ = 2

[[Zeig]]

[[Klick]]

**Teilintegrale:**

~ [[∫ 0 bis 2]] (x² − 2x) dx = −[[4 | 3]]
~~
~ [[∫ 2 bis 3]] (x² − 2x) dx = [[4 | 3]]

[[Klick]]

**Flächeninhalt:**

~ A = [[Betrag]] −[[4 | 3]] [[/Betrag]] + [[Betrag]] [[4 | 3]] [[/Betrag]] = [[8 | 3]] ≈ 2,67

**Mit Technologie:** abs steht für den Betrag und kommt immer außen um das fertige Integral.
• **GeoGebra (CAS):** abs(Integral(x^2 - 2x, 0, 2)) + abs(Integral(x^2 - 2x, 2, 3))
• **TI-Nspire CAS:** abs(∫(x^2-2x,x,0,2))+abs(∫(x^2-2x,x,2,3))
• **ClassPad II:** abs(∫(x^2-2x,x,0,2))+abs(∫(x^2-2x,x,2,3))""", [g_hook])

A('Übung 2', ['m7-fb-teil'])

T('Fläche zwischen zwei Graphen', """Eine Firma lässt ihr Logo aus Blech schneiden. Es liegt zwischen den Graphen von f(x) = 4 − x² und g(x) = 0,5x² − 2 (in cm). Die Schnittstellen heißen a und b.

**Wie viel Blech braucht ein Logo?** Schieb beide Graphen mit dem Regler nach oben, bis sie zwischen den Schnittstellen über der x-Achse liegen.

[[Animation zwischenflaeche]]

[[Klick]]

Die Form des Logos ändert sich beim Verschieben nicht. Jetzt siehst du: Fläche unter f minus Fläche unter g (grau).

~ A = [[∫ a bis b]] f(x) dx − [[∫ a bis b]] g(x) dx
~ = [[∫ a bis b]] (f(x) − g(x)) dx

Beim Verschieben bleibt auch f(x) − g(x) gleich. Darum gilt die Formel auch, wenn ein Teil der Fläche unter der x-Achse liegt.

> **Fläche zwischen zwei Graphen**
> Zwischen a und b darf es keine Schnittstelle geben, a und b selbst dürfen Schnittstellen sein. Nullstellen spielen keine Rolle.
> ~~
> ~ A = [[∫ a bis b]] (f(x) − g(x)) dx
> **Oberfunktion − Unterfunktion**
> Hast du die beiden vertauscht, ist das Integral negativ. Sein Betrag ist trotzdem der richtige Flächeninhalt.
> ~~
> [[Skizze fb-zwischen]]""")

T('Das Logo berechnen', """[[Grafik 1]]

**Schnittstellen:** Setz f(x) = g(x).

~ 4 − x² = 0,5x² − 2 | + x² + 2
~ 6 = 1,5x² | : 1,5
~ 4 = x² | √
~ x₁ = −2, x₂ = 2

[[Zeig]]

[[Klick]]

**Flächeninhalt:** f ist die Oberfunktion, denn f(0) = 4 und g(0) = −2.

~ A = [[∫ −2 bis 2]] (f(x) − g(x)) dx = 16

Ein Logo braucht 16 cm² Blech.

[[Klick]]

**Mit Technologie:** Speichere zuerst f(x) := 4 - x^2 und g(x) := 0.5x^2 - 2[[ClassPad: , am ClassPad mit Define f(x)=4-x^2 und Define g(x)=0.5x^2-2]].
• **GeoGebra (CAS):** Löse(f(x) = g(x), x) und Integral(f(x) - g(x), -2, 2)
• **TI-Nspire CAS:** solve(f(x)=g(x),x) und ∫(f(x)-g(x),x,-2,2)
• **ClassPad II:** solve(f(x)=g(x),x) und ∫(f(x)-g(x),x,-2,2)

**Typischer Fehler:** Du tippst die Terme direkt ein und vergisst die Klammer um g(x). Richtig ist 4 - x^2 - (0.5x^2 - 2).""", [g_logo])

A('Übung 3', ['m7-fb-gerade', 'm7-fb-oben'])

T('Mehr als zwei Schnittstellen', """Die Graphen von f(x) = x³ und g(x) = x schließen eine Fläche mit zwei Teilen ein.

[[Grafik 1]]

**Wo schneiden die Graphen einander?**

[[Klick]]

~ x³ = x | − x
~ x³ − x = 0
~ x · (x² − 1) = 0
~ x₁ = −1, x₂ = 0, x₃ = 1

[[Zeig]]

**Warum ist [[∫ −1 bis 1]] (f(x) − g(x)) dx = 0, obwohl die Fläche nicht 0 ist?**

[[Klick]]

Bei 0 wechselt die Oberfunktion. Links ist f(x) − g(x) positiv, rechts negativ, die Teile heben sich auf.

> **Mehr als zwei Schnittstellen**
> Integriere nie über eine Schnittstelle hinweg. Teile an allen Schnittstellen, berechne jedes Teilintegral von f − g einzeln und addiere die Beträge.

[[Klick]]

**Teilintegrale:**

~ [[∫ −1 bis 0]] (x³ − x) dx = [[1 | 4]]
~~
~ [[∫ 0 bis 1]] (x³ − x) dx = −[[1 | 4]]

[[Klick]]

**Flächeninhalt:**

~ A = [[Betrag]] [[1 | 4]] [[/Betrag]] + [[Betrag]] −[[1 | 4]] [[/Betrag]] = [[1 | 2]]""", [g_drei])

T('Zusammengesetzte Flächen', """Die grüne Fläche wird von der Parabel y = x², der Geraden y = −x + 2 und der x-Achse begrenzt.

[[Grafik 1]]

**Wie berechnest du ihren Inhalt?**

[[Klick]]

> **Zusammengesetzte Flächen**
> 1. Schnittpunkte und Nullstellen berechnen
> 2. dort teilen, wo die obere oder die untere Begrenzung wechselt
> 3. Teilflächen einzeln berechnen und addieren

[[Klick]]

**Schnittstelle a:**

~ x² = −x + 2 | + x − 2
~ x² + x − 2 = 0
~ x₁ = −2, x₂ = 1

Die Fläche liegt rechts von der y-Achse, also ist a = 1. Dort wechselt die obere Begrenzung.

**Nullstelle b der Geraden:** −x + 2 = 0 ergibt b = 2.

[[Zeig]]

[[Klick]]

**Teilflächen:**

~ A₁ = [[∫ 0 bis 1]] x² dx = [[1 | 3]]
~~
~ A₂ = [[∫ 1 bis 2]] (−x + 2) dx = [[1 | 2]]

~ A = [[1 | 3]] + [[1 | 2]] = [[5 | 6]] ≈ 0,83

[[Klick]]

**Wie berechnest du A₂ ohne Integral?**

[[Klick]]

A₂ ist ein Dreieck mit der Grundlinie b − a = 1 und der Höhe a² = 1: A₂ = [[1 · 1 | 2]] = [[1 | 2]].""", [g_zus])

A('Übung 4', ['m7-fb-zusammen'])

T('Das Wichtigste auf einen Blick', """| Was? | Formel oder Regel |
| Graph unter der x-Achse | Integral negativ, Flächeninhalt = Betrag des Integrals |
| Fläche über Nullstellen hinweg | nie über eine Nullstelle integrieren: dort teilen, Beträge der Teilintegrale addieren |
| Fläche zwischen zwei Graphen | A = [[∫ a bis b]] (f(x) − g(x)) dx, Oberfunktion − Unterfunktion, dazwischen keine Schnittstelle |
| Nullstellen von f und g | spielen für die Fläche zwischen den Graphen keine Rolle |
| mehr als zwei Schnittstellen | nie über eine Schnittstelle integrieren: dort teilen, Beträge addieren |
| zusammengesetzte Fläche | teilen, wo die Begrenzung wechselt, Teilflächen addieren |

**Technologie:** [[GeoGebra: GeoGebra-CAS Löse(f(x) = g(x), x) und abs(Integral(f(x) - g(x), a, b)).]] [[TI-Nspire: TI-Nspire solve(f(x)=g(x),x) und abs(∫(f(x)-g(x),x,a,b)).]] [[ClassPad: ClassPad solve(f(x)=g(x),x) und abs(∫(f(x)-g(x),x,a,b)).]] Der Betrag kommt außen um das Integral.

**Typische Fehler:** über eine Nullstelle oder Schnittstelle hinweg integriert (die Teile heben sich auf), Klammer bei f(x) − g(x) vergessen, Unterfunktion − Oberfunktion gerechnet und den Betrag vergessen, bei zusammengesetzten Flächen die Formel für zwei Graphen verwendet.""")

A('Selbsttest', ['m7-fb-st-2aus5', 'm7-fb-st-teich'])

PFADE.append({'id': 'v-m7-flaechenberechnung', 'm': 7, 'v': 5,
              'neu': 'Fassung 5: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 4: Beginnt mit der Fläche unter der x-Achse, Nullstellen als Grenzen (bisher in „Bestimmtes Integral“), Integrale mit Technologie ohne Zwischenschritte, Betrag immer außen um das Integral, weniger Aufgaben. Fassung 3: Zuerst die Regel, dann das Beispiel, Rechnungen Zeile für Zeile, Teilflächen im Bild beschriftet, Bilder neben dem Text, Parameteraufgabe jetzt im Selbsttest. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Einstieg mit einem Integral, das 0 ergibt, obwohl der Graph Flächen einschließt, Fläche über Nullstellen hinweg, Fläche zwischen zwei Graphen mit Animation (beide Graphen verschieben, die Fläche bleibt gleich) und Logo, mehr als zwei Schnittstellen, zusammengesetzte Flächen, Parameter gesucht, Selbsttest mit Gartenteich.',
              'titel': 'Flächenberechnung',
              'beschr': 'Flächen unter der x-Achse und über Nullstellen hinweg, Flächen zwischen zwei Graphen, mehr als zwei Schnittstellen, zusammengesetzte Flächen und gesuchte Parameter (AN 4.3).',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 5  Wegintegrale (AN 4.3): Weg = Fläche unter dem v-t-Graphen, roter Faden „konstant: multiplizieren,
#    veränderlich: integrieren“ (Johannes 25.12., 21:01 und 21:07), ohne Streifen (21:12).
#    Begründung über Stammfunktion und Hauptsatz: s′ = v, also ∫ v dt = s(b) − s(a).
# ---------------------------------------------------------------------------
_s = []
g_rad = {'x': 't in s', 'y': 'v in m/s', 'xmin': 0, 'xmax': 12, 'xstep': 2, 'ymin': 0, 'ymax': 8, 'ystep': 2, 'neben': True,
         'kurven': [{'name': 'v = 6', 'f': '6', 'von': 0, 'bis': 10, 'fuell': {'von': 0, 'bis': 10, 'farbe': GRUEN, 'deck': 0.35}}],
         'marken': [{'x': 5, 'y': 3, 't': '6 · 10 = 60', 'punkt': False}],
         'unter': 'Geschwindigkeit-Zeit-Diagramm der Radfahrerin'}
g_ball = {'x': 't in s', 'y': 'v in m/s', 'xmin': 0, 'xmax': 3.5, 'xticks': [], 'ymin': -20, 'ymax': 20, 'yticks': [], 'neben': True,
          'stellen': [{'x': 1.5, 'n': '?', 'v': 't = 1,5', 'z': 1, 'pos': 'or'}, {'x': 2.5, 'n': '2,5', 'pos': 'or'}],
          'marken': [{'x': 0, 'y': 15, 't': '15', 'pos': 'l'}],
          'kurven': [{'name': 'v(t) = 15 − 10t', 'f': '15-10*x', 'von': 0, 'bis': 3,
                      'fuell': [{'von': 0, 'bis': 1.5, 'farbe': GRUEN, 'deck': 0.35}, {'von': 1.5, 'bis': 2.5, 'farbe': ROT, 'deck': 0.3}]}],
          'unter': 'Grün: Der Ball fliegt hinauf (v > 0). Rot: Er fällt wieder hinunter (v < 0).'}
g_bim = {'x': 't in s', 'y': 'v in m/s', 'xmin': 0, 'xmax': 60, 'xstep': 10, 'ymin': 0, 'ymax': 10, 'ystep': 2, 'neben': True,
         'kurven': [{'name': 'v', 'f': '0.6*x-0.01*x^2', 'von': 0, 'bis': 60, 'fuell': {'von': 0, 'bis': 60, 'farbe': GRUEN, 'deck': 0.35}},
                    {'name': '6 m/s', 'f': '6', 'von': 0, 'bis': 60, 'farbe': '#8e24aa', 'strich': '7 5'}],
         'unter': 'Die Fläche unter dem Graphen von v ist so groß wie das Rechteck mit der Höhe 6.'}

T('Worum geht es?', """Eine Radfahrerin fährt 10 Sekunden lang gleichmäßig mit 6 m/s.

[[Grafik 1]]

~ s = v · t
~ = 6 · 10
~ = 60 m

**Wo siehst du die 60 m im Diagramm?**

[[Klick]]

Als Fläche: Unter dem Graphen liegt ein Rechteck, 10 breit und 6 hoch.

**Und wenn sich die Geschwindigkeit ändert?** Eine Straßenbahn fährt an, wird schneller und bremst wieder. Auch ihr Weg ist eine Fläche.""", [g_rad])

T('Weg = Fläche unter dem Graphen', """Eine Straßenbahn fährt in 60 s von Haltestelle A nach Haltestelle B. Ihre Geschwindigkeit ist v(t) = 0,6t − 0,01t² (t in s, v in m/s).

**Vergleiche die grüne Fläche und den Weg der Bim.** Spiel die Fahrt ab.

[[Animation bimfahrt]]

[[Klick]]

Sie sind immer gleich groß.

**Warum ist das so?**

[[Klick]]

Aus s′(t) = v(t) folgt: Der Weg s ist eine Stammfunktion von v. Darum gilt:

~ [[∫ t₁ bis t₂]] v(t) dt = s(t₂) − s(t₁)

> **Weg aus der Geschwindigkeit**
> | v | Weg | Fläche |
> | konstant | v · t | Rechteck |
> | verän\u00adderlich | [[∫ t₁ bis t₂]] v(t) dt | unter dem Graphen |""")

T('Die Fahrt der Bim berechnen', """**Wie weit sind die beiden Haltestellen voneinander entfernt?**

[[Klick]]

[[Grafik 1]]

~ [[∫ 0 bis 60]] (0,6t − 0,01t²) dt = 360 m

[[Klick]]

**Wie schnell müsste eine Bim gleichmäßig fahren, um in 60 s gleich weit zu kommen?**

[[Klick]]

~ [[360 m | 60 s]] = 6 m/s

Das ist die **mittlere Geschwindigkeit**.

> **Mittlere Geschwindigkeit**
> ~ [[Weg | Zeit]] = [[1 | t₂ − t₁]] · [[∫ t₁ bis t₂]] v(t) dt""", [g_bim])

A('Übung 1', ['m7-wi-bremsen', 'm7-wi-trapez'])

T('Hinauf und wieder hinunter', """Zum Zeitpunkt t = 0 wird ein Ball mit 15 m/s senkrecht nach oben geworfen. Mit g ≈ 10 m/s² ist v(t) = 15 − 10t (t in s, v in m/s).

[[Grafik 1]]

**Wann ist der Ball am höchsten Punkt und wie hoch ist er dort?**

[[Klick]]

Am höchsten Punkt ist seine Geschwindigkeit 0:

~ 15 − 10t = 0 | + 10t
~ 15 = 10t | : 10
~ t = 1,5

[[Zeig]]

[[Klick]]

~ [[∫ 0 bis 1,5]] (15 − 10t) dt = 11,25 m

Danach ist v(t) negativ: Der Ball fällt.

[[Klick]]

**Wie hoch ist der Ball nach 2,5 s?**

[[Klick]]

[[Bild wurf-ball]]

Integriere einfach von 0 bis 2,5, auch über die Nullstelle hinweg:

~ [[∫ 0 bis 2,5]] (15 − 10t) dt = 6,25 m

Das Fallen zählt von selbst negativ: 11,25 − 5 = 6,25.

[[Klick]]

**Was bedeutet es, dass [[∫ 0 bis 3]] (15 − 10t) dt = 0 ist?**

[[Klick]]

Nach 3 s ist der Ball wieder an der Abwurfstelle.

> **Ortsänderung: Wie weit bist du vom Ausgangspunkt entfernt?**
> ~ [[∫ t₁ bis t₂]] v(t) dt
> Eine Bewegung zurück (v < 0) zählt negativ. Darum integrierst du über Nullstellen von v **hinweg**. Bei Flächen musst du dort teilen.
> Ist v nie negativ, ist die Ortsänderung auch der zurückgelegte Weg.""", [g_ball])

A('Übung 2', ['m7-wi-stein', 'm7-wi-zug'])

T('Die Zeit ist gesucht', """Zum Zeitpunkt t = 0 beginnt ein Auto zu bremsen: v(t) = 20 − 2t (t in s, v in m/s).

**Nach wie vielen Sekunden hat es 75 m zurückgelegt?**

[[Klick]]

~ [[∫ 0 bis b]] (20 − 2t) dt = 75

[[Klick]]

Mit Technologie erhältst du b₁ = 5 und b₂ = 15.

**Welche Lösung passt?**

[[Klick]]

Nur b = 5. Nach 10 s steht das Auto (v(10) = 0), danach gilt die Formel nicht mehr.

> **Zeit gesucht**
> 1. Integral mit der Grenze b gleich dem Weg setzen
> 2. Gleichung nach b lösen
> 3. Lösungen prüfen: Gilt die Formel zu dieser Zeit noch?""")

A('Übung 3', ['m7-wi-grenze'])

T('Das Wichtigste auf einen Blick', """| Was? | Formel oder Regel |
| v konstant (Unterstufe) | s = v · t, Rechteck im v-t-Diagramm |
| v veränderlich | Ortsänderung = [[∫ t₁ bis t₂]] v(t) dt = s(t₂) − s(t₁), Fläche unter dem Graphen |
| Bewegung zurück (v < 0) | zählt im Integral negativ, über Nullstellen von v hinweg integrieren |
| Integral ist 0 | wieder am Ausgangspunkt |
| mittlere Geschwindigkeit | [[1 | t₂ − t₁]] · [[∫ t₁ bis t₂]] v(t) dt |
| Zeit gesucht | Integral mit b gleich dem Weg setzen, Lösungen prüfen |

**Typische Fehler:** Nur v(t₂) − v(t₁) gerechnet statt des Integrals, bei einer Bewegung zurück Beträge addiert wie bei Flächen, Lösungen außerhalb des Zeitraums nicht verworfen.""")

A('Selbsttest', ['m7-wi-st-roboter', 'm7-wi-st-drohne'])

PFADE.append({'id': 'v-m7-wegintegrale', 'm': 7, 'v': 2,
              'neu': 'Fassung 2: Kürzer, Integrale mit Technologie ohne Zwischenschritte, Skizzen zum Wurf nach oben, Ausgangspunkt t = 0 immer angegeben, Bilder neben dem Text, Entfernung vom Ausgangspunkt statt zurückgelegter Weg, weniger Aufgaben. Fassung 1: Radfahrerin mit konstanter Geschwindigkeit (Rechteck), Straßenbahn zwischen zwei Haltestellen mit Animation (die Fläche wächst wie der Weg), mittlere Geschwindigkeit, Wurf nach oben (Ortsänderung und zurückgelegter Weg), von der Beschleunigung zur Geschwindigkeit, Zeit gesucht, Selbsttest mit Drohne.',
              'titel': 'Wegintegrale',
              'beschr': 'Weg als Fläche unter dem Geschwindigkeit-Zeit-Graphen: konstant multiplizieren, veränderlich integrieren, mittlere Geschwindigkeit, Entfernung vom Ausgangspunkt bei Bewegungen hin und zurück (AN 4.3).',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 6  Volumsintegrale: Volumen = Fläche unter dem Graphen der Querschnittsfläche A(x), roter Faden
#    „konstant: multiplizieren, veränderlich: integrieren“ (Johannes 25.12., 21:03 und 21:07), ohne Streifen (21:12).
#    Zuerst allgemein (Vase, Pyramide), dann Drehkörper um die x-Achse, Füllhöhe nur am Rande (21:04).
# ---------------------------------------------------------------------------
_s = []
g_glas = {'x': 'x in cm', 'y': 'A in cm²', 'xmin': 0, 'xmax': 12, 'xstep': 2, 'ymin': 0, 'ymax': 40, 'ystep': 10, 'neben': True,
          'kurven': [{'name': 'A', 'f': '30', 'von': 0, 'bis': 10, 'farbe': '#8e24aa', 'fuell': {'von': 0, 'bis': 10, 'farbe': '#5dade2', 'deck': 0.5}}],
          'marken': [{'x': 5, 'y': 15, 't': 'V = 30 · 10 = 300', 'punkt': False}],
          'unter': 'Violett: der Graph der Querschnittsflächenfunktion A. Blau: das Volumen V.'}

T('Worum geht es?', """Ein zylindrisches Glas hat eine Grundfläche von 30 cm². Das Wasser steht 10 cm hoch.

[[Bild wasserglas]]

~ V = G · h
~ = 30 · 10
~ = 300 cm³

Schneidest du das Glas in der Höhe x waagrecht durch, siehst du die **Querschnittsfläche** mit dem Flächeninhalt A(x). Beim zylindrischen Glas gilt in jeder Höhe:

~ A(x) = 30

Die Funktion A heißt **Querschnittsflächenfunktion**.

[[Klick]]

[[Grafik 1]]

**Wo siehst du die 300 cm³ im Diagramm?**

[[Klick]]

Als Fläche: Unter dem Graphen liegt ein Rechteck, 10 breit und 30 hoch.

**Und wenn ein Körper nicht überall gleich breit ist?** Auch das Volumen einer Vase, einer Pyramide oder eines Weinglases ist eine Fläche.""", [g_glas])

T('Volumen = Fläche unter dem Graphen', """Verschiedene Gefäße werden mit Wasser gefüllt. Steht das Wasser x cm hoch, ist die Wasseroberfläche genau die Querschnittsfläche in der Höhe x. Ihr Flächeninhalt ist A(x).

[[Animation vasefuellen]]

Füll zuerst das zylindrische Glas, dann die anderen Gefäße.

**Wie sieht der Graph der Querschnittsflächenfunktion A aus? Und wo siehst du die Wassermenge V(x)?**

[[Klick]]

Beim zylindrischen Glas ist A(x) in jeder Höhe gleich groß, der Graph ist waagrecht. Bei den anderen Gefäßen ändert sich A(x) mit der Höhe. Die Wassermenge V(x) ist jedes Mal die **Fläche unter dem Graphen von A** zwischen 0 und x.

[[Klick]]

Das kennst du schon vom Weg: Bei veränderlicher Geschwindigkeit musst du integrieren. Beim Volumen ist es genauso: Bei veränderlicher Querschnittsfläche integrierst du die Querschnittsflächenfunktion A.

> **Volumen = Integral der Querschnittsflächenfunktion**
> | | konstant | verän\u00adderlich |
> | Weg s | v · t | [[∫ t₁ bis t₂]] v(t) dt |
> | Volu\u00admen V | G · h | [[∫ a bis b]] A(x) dx |""")

T('Das Volumen einer Pyramide', """Für das Volumen einer Pyramide kennst du die Formel V = [[G · h | 3]]. **Stimmt das Drittel?**

Rechne mit einem Integral nach: Die Grundfläche ist ein Quadrat mit 6 m Seitenlänge, die Höhe ist 12 m.

[[Bild pyramide]]

**Wie lautet die Querschnittsflächenfunktion A?**

[[Klick]]

Der Querschnitt in der Höhe x ist ein Quadrat mit der Seitenlänge s(x). Sie nimmt auf 12 m Höhe gleichmäßig von 6 m auf 0 ab, das sind 0,5 m pro Meter:

~ s(x) = 6 − 0,5x
~ A(x) = s(x)² = (6 − 0,5x)²

**Wie groß ist das Volumen?**

[[Klick]]

**Mit dem Integral:**

~ V = [[∫ 0 bis 12]] (6 − 0,5x)² dx = 144 m³

[[Klick]]

**Mit der Formel:**

~ V = [[G · h | 3]] = [[36 · 12 | 3]] = 144 m³

Beide Wege ergeben dasselbe: Das Drittel stimmt.""")

A('Übung 1', ['m7-vi-silo'])

g_dreh = {'x': 'x', 'y': 'y', 'xmin': -2, 'xmax': 3, 'xstep': 1, 'ymin': -4, 'ymax': 4, 'ystep': 1, 'neben': True,
          'kurven': [{'name': 'f', 'f': '0.5*x^2+1', 'von': -1, 'bis': 2}, {'f': '-(0.5*x^2+1)', 'von': -1, 'bis': 2, 'farbe': '#7f8c8d', 'strich': '6 4'}],
          'unter': 'Der Graph von f dreht sich um die x-Achse.'}

T('Drehkörper', """Dreht sich der Graph einer Funktion f um die x-Achse, entsteht ein **Drehkörper** (auch Rotationskörper).

[[Animation drehkoerper]]

Dreh den Graphen ganz herum und verschieb dann den Querschnitt. Probier auch die anderen Körper aus.

**Welche Form hat der Querschnitt an der Stelle x, und wie lautet die Querschnittsflächenfunktion A?**

[[Klick]]

[[Bild drehquerschnitt]]

Die Querschnittsflächen sind **Kreise mit dem Radius f(x)**.

~ Kreis: A = r² · π
~ hier: A(x) = f(x)² · π

[[Klick]]

**Und das Volumen?** Du integrierst wie immer die Querschnittsflächenfunktion:

~ V = [[∫ a bis b]] A(x) dx = [[∫ a bis b]] f(x)² · π dx

> **Volumen eines Drehkörpers (Drehung um die x-Achse)**
> ~ V = π · [[∫ a bis b]] f(x)² dx
> Zuerst quadrieren, dann integrieren. Den Faktor π darfst du vor das Integral schreiben.""")

T('Das Volumen eines Drehkörpers berechnen', """Der Graph von f(x) = 0,5x² + 1 dreht sich zwischen x = −1 und x = 2 um die x-Achse.

[[Grafik 1]]

**Wie groß ist das Volumen des Drehkörpers?**

[[Klick]]

Setz die Grenzen und den Funktionsterm in die Formel ein:

~ V = π · [[∫ −1 bis 2]] (0,5x² + 1)² dx ≈ 24,03

**Typischer Fehler:** Klammer vergessen. 0.5x^2+1^2 ist nicht (0.5x^2+1)^2.

[[Klick]]

**Und wenn die Grenzen nicht angegeben sind?** Dann musst du sie zuerst ausrechnen. Oft sind es die Nullstellen von f.""", [g_dreh])

A('Übung 2', ['m7-vi-paraboloid', 'm7-vi-formel'])

T('Woher kommt die Kegelformel?', """Für das Volumen eines Kegels kennst du die Formel V = [[r² · π · h | 3]]. Jetzt kannst du sie herleiten.

[[Bild kegelachse]]

Leg den Kegel so ins Koordinatensystem, dass seine Spitze im Ursprung liegt. Dann entsteht er, wenn sich eine Gerade um die x-Achse dreht.

**Wie lautet die Gleichung dieser Geraden?**

[[Klick]]

Die Gerade geht durch den Ursprung und den Punkt (h | r). Ihre Steigung ist k = [[r | h]]:

~ f(x) = [[r | h]] · x

**Wie groß ist das Volumen?** Die Parameter r und h bleiben als Buchstaben stehen.

[[Klick]]

~ V = π · [[∫ 0 bis h]] ([[r | h]] · x)² dx = [[r² · π · h | 3]]

Das ist die Formel für den Kegel.""")

T('Wie hoch steht der Wein?', """Das Innere eines Weinglases entsteht durch Drehung von f(x) = √(2x), 0 ≤ x ≤ 8, um die x-Achse (x und f(x) in cm).

[[Animation weinglas]]

**Wie viel Wein passt in das volle Glas?**

[[Klick]]

Du integrierst von 0 bis 8. **Freu dich über eine Wurzel in f(x):** Beim Quadrieren fällt sie weg.

~ V = π · [[∫ 0 bis 8]] (√(2x))² dx = π · [[∫ 0 bis 8]] 2x dx = 64π ≈ 201 cm³

[[Klick]]

[[Bild weinglas]]

**Wie hoch steht der Wein, wenn das Glas halb voll ist?**

[[Klick]]

Die Füllhöhe b ist unbekannt. Du integrierst von 0 bis b, und das Volumen muss 32π ergeben:

~ π · [[∫ 0 bis b]] 2x dx = 32π
~ π · b² = 32π | : π
~ b² = 32
~ b = √32 ≈ 5,66 cm

**Mit Technologie** kommt auch b ≈ −5,66 heraus. Eine Höhe ist aber positiv.
• **GeoGebra (CAS):** Löse(π*Integral(2x, 0, b) = 32π, b)
• **TI-Nspire CAS:** solve(π*∫(2x,x,0,b)=32*π,b)
• **ClassPad II:** solve(π*∫(2x,x,0,b)=32*π,b)

[[Klick]]

Der Wein steht höher als bei der halben Glashöhe 4 cm: Unten ist das Glas schmal, oben passt viel mehr hinein.

> **Füllhöhe b gesucht**
> Integriere von 0 bis b, setz das Volumen gleich dem gegebenen Wert und löse nach b:
> ~ π · [[∫ 0 bis b]] f(x)² dx = V""")

A('Übung 3', ['m7-vi-kugel', 'm7-vi-fuellhoehe'])

T('Das Wichtigste auf einen Blick', """| Was? | Formel oder Regel |
| Querschnitt konstant | V = G · h, Rechteck unter dem Graphen von A |
| Querschnitt veränderlich | V = [[∫ a bis b]] A(x) dx, Integral der Quer\u00adschnittsflächen\u00adfunktion A |
| Pyramide, Kegel | das Integral ergibt dasselbe wie die Formel V = [[G · h | 3]] |
| Drehkörper um die x-Achse | Querschnitt ist ein Kreis mit dem Radius f(x): V = π · [[∫ a bis b]] f(x)² dx |
| Füllhöhe b gesucht | von 0 bis b integrieren, gleich dem gegebenen Volumen setzen, nach b lösen |

**Immer dieselbe Idee:** Bei konstanten Größen multiplizierst du, bei veränderlichen integrierst du.

| | konstant | verän\u00adderlich |
| Weg s | v · t | [[∫ t₁ bis t₂]] v(t) dt |
| Volu\u00admen V | G · h | [[∫ a bis b]] A(x) dx |

**Typische Fehler:** Klammer vergessen (0.5x^2 statt (0.5x)^2), π vergessen, zuerst integriert und dann quadriert, cm³ und Liter verwechselt (1 l = 1 dm³ = 1000 cm³), „halbe Höhe = halbes Volumen“ angenommen.""")

A('Selbsttest', ['m7-vi-st-2aus5', 'm7-vi-st-glas'])

PFADE.append({'id': 'v-m7-volumsintegrale', 'm': 7, 'v': 3,
              'neu': 'Fassung 3: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 2: Kürzer, Integrale mit Technologie ohne Zwischenschritte, Drehkörper zuerst mit gegebenen Funktionen, dann die Kegelformel mit r und h, Weinglas zum Kippen und Cocktailglas mit Skizze, verschiedene Gefäße zum Füllen, Bilder neben dem Text, weniger Aufgaben. Fassung 1: zylindrisches Glas als Rechteck unter dem Graphen der Querschnittsfläche, Vase füllen mit Animation (die Fläche wächst wie die Wassermenge), Pyramide (woher das Drittel kommt), Drehkörper mit Animation, Kegelformel hergeleitet, Füllhöhe im Weinglas, Selbsttest mit Trinkglas.',
              'titel': 'Volumsintegrale',
              'beschr': 'Volumen als Integral der Querschnittsflächenfunktion: konstant multiplizieren, veränderlich integrieren, Pyramide und Kegel, Drehkörper bei Drehung um die x-Achse, Füllhöhen.',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 7  Weitere Anwendungen des Integrals (AN 4.3): Energie = ∫ Leistung dt, Arbeit = ∫ Kraft ds, Wassermenge = ∫ Zuflussrate dt
#    (Johannes 25.12., 21:06; Regentank „eher dann am Ende bei Integral über Zuflussraten“, 21:58). Roter Faden 21:07,
#    ohne Streifen (21:12). Atmen, Baum und Kaffee aus Lernpfad 2 hierher (Johannes 30.12.2026, 17:51). Am Ende die ganze Tabelle „Unterstufe → jetzt“.
# ---------------------------------------------------------------------------
_s = []
g_pv = {'x': 't in h ab 6 Uhr', 'y': 'P in kW', 'xmin': 0, 'xmax': 12, 'xstep': 2, 'ymin': 0, 'ymax': 8, 'ystep': 2, 'neben': True,
        'kurven': [{'name': 'P', 'f': '2.4*x-0.2*x^2', 'von': 0, 'bis': 12, 'fuell': {'von': 0, 'bis': 12, 'farbe': GRUEN, 'deck': 0.35}},
                   {'name': 'mittlere Leistung', 'f': '4.8', 'von': 0, 'bis': 12, 'farbe': '#8e24aa', 'strich': '7 5'}],
        'unter': 'Das Rechteck unter der strichlierten Linie ist so groß wie die Fläche unter dem Graphen von P.'}
g_feder = {'x': 's in m', 'y': 'F in N', 'xmin': 0, 'xmax': 0.6, 'xstep': 0.1, 'ymin': 0, 'ymax': 250, 'ystep': 50,
           'kurven': [{'name': 'F(s) = 400s', 'f': '400*x', 'von': 0, 'bis': 0.6, 'fuell': {'von': 0, 'bis': 0.5, 'farbe': GRUEN, 'deck': 0.35}}],
           'neben': True, 'unter': 'Die nötige Kraft wächst gleichmäßig mit der Dehnung s.'}
g_regen = {'x': 't in min', 'y': 'z in L/min', 'xmin': 0, 'xmax': 22, 'xstep': 2, 'ymin': 0, 'ymax': 35, 'ystep': 5, 'neben': True,
           'kurven': [{'name': 'z', 'f': '6*x-0.3*x^2', 'von': 0, 'bis': 20, 'fuell': {'von': 0, 'bis': 20, 'farbe': '#5dade2', 'deck': 0.5}}],
           'kasten': {'x': [8, 10], 'y': [10, 15], 'tx': '2 min', 'ty': '5 L/min', 't': '10 L'},
           'unter': 'Die blaue Fläche ist das Wasser, das dazukommt. Ein Kästchen ist 2 min · 5 L/min = 10 L.'}
g_handy = {'x': 't in h', 'y': 'I in mA', 'xmin': 0, 'xmax': 3, 'xstep': 0.5, 'ymin': 0, 'ymax': 2500, 'ystep': 500, 'neben': True,
           'kurven': [{'f': '2000', 'von': 0, 'bis': 1.5, 'farbe': '#1f4e9e', 'strich': '', 'fuell': {'von': 0, 'bis': 1.5, 'farbe': '#2ecc71', 'deck': 0.36}},
                      {'name': 'I', 'f': '5000-2000*x', 'von': 1.5, 'bis': 2.5, 'farbe': '#1f4e9e', 'strich': '', 'fuell': {'von': 1.5, 'bis': 2.5, 'farbe': '#2ecc71', 'deck': 0.36}}],
           'kasten': {'x': [0.5, 1], 'y': [500, 1000], 'tx': '0,5 h', 'ty': '500 mA', 't': '250 mAh', 'z': 1},
           'unter': 'Stromstärke beim Laden eines Handys (vereinfacht)'}
g_atem = {'x': 't in s', 'y': 'z in L pro s', 'xmin': 0, 'xmax': 7, 'xstep': 1, 'ymin': -0.75, 'ymax': 0.75, 'ystep': 0.25, 'neben': True,
          'kurven': [{'name': 'z(t) = 0,5 · sin(2t)', 'f': '0.5*sin(2*x)'}],
          'marken': [{'x': 0.79, 'y': 0.5, 't': 'einatmen', 'pos': 'o', 'punkt': False}, {'x': 2.36, 'y': -0.5, 't': 'ausatmen', 'pos': 'u', 'punkt': False}],
          'unter': 'Luftstrom beim ruhigen Atmen'}
g_lunge = {'x': 't in s', 'y': 'V in L', 'xmin': 0, 'xmax': 7, 'xstep': 1, 'ymin': 2.25, 'ymax': 3.25, 'ystep': 0.25, 'neben': True,
           'kurven': [{'name': 'V', 'f': '2.75-0.25*cos(2*x)'}],
           'marken': [{'x': 0, 'y': 2.5, 't': '2,5 L', 'pos': 'r'}, {'x': 1.57, 'y': 3, 't': '3 L', 'pos': 'o'}],
           'unter': 'Luft in der Lunge. Die y-Achse beginnt bei 2,25.'}

T('Worum geht es?', """Ein Heizlüfter läuft 3 Stunden lang mit der Leistung 2 kW.

[[Animation heizluefter]]

~ W = P · t
~ = 2 · 3
~ = 6 kWh

**Wo siehst du die 6 kWh im Diagramm?**

[[Klick]]

Als Fläche: Unter dem Graphen liegt ein Rechteck, 3 breit und 2 hoch.

**Und wenn sich die Leistung ändert?** Schalt noch einmal ein und dreh dabei am Regler.

[[Klick]]

Die Energie ist wieder die **Fläche unter dem Graphen**, wie beim Weg und beim Volumen. Dasselbe gilt für die Arbeit und für Wassermengen.""")

T('Energie aus der Leistung', """Eine Photovoltaikanlage liefert an einem Sommertag zwischen 6 und 18 Uhr die Leistung P(t) = 2,4t − 0,2t² (t in Stunden ab 6 Uhr, P in kW).

**Wie viel Energie liefert sie an diesem Tag?**

[[Klick]]

[[Grafik 1]]

Die Leistung ist die Änderungsrate der Energie: W′(t) = P(t). Also ist die Energie das Integral der Leistung:

~ W = [[∫ 0 bis 12]] (2,4t − 0,2t²) dt = 57,6 kWh

Die Einheit passt: kW · h = kWh.

[[Klick]]

**Mit welcher gleichbleibenden Leistung hätte sie gleich viel geliefert?**

[[Klick]]

~ [[57,6 kWh | 12 h]] = 4,8 kW

Das ist die **mittlere Leistung**.

> **Energie aus der Leistung**
> | | konstant | verän\u00adderlich |
> | Energie W | P · t | [[∫ t₁ bis t₂]] P(t) dt |""", [g_pv])

A('Übung 1', ['m7-ra-deutung'])

T('Arbeit aus der Kraft', """Eine Radfahrerin fährt gegen den Wind. Um ihr Tempo zu halten, braucht sie die Kraft F = 40 N in Fahrtrichtung.

[[Animation radwind]]

**Wie viel Arbeit verrichtet sie auf 100 m, wenn der Wind gleich bleibt?**

[[Klick]]

~ W = F · s
~ = 40 · 100
~ = 4 000 J

Die Einheit passt: N · m = J. Im Diagramm ist die Arbeit die Fläche eines Rechtecks.

**Und wenn der Wind stärker und schwächer wird?** Fahr noch einmal los und verändere dabei den Wind.

[[Klick]]

Dann ändert sich die Kraft. Die Arbeit ist wieder die **Fläche unter dem Graphen**, also musst du integrieren.

> **Arbeit aus der Kraft**
> | | konstant | verän\u00adderlich |
> | Arbeit W | F · s | [[∫ s₁ bis s₂]] F(s) ds |""")

T('Arbeit beim Dehnen einer Feder', """Beim Dehnen einer Feder wird die nötige Kraft immer größer. Für einen Expander (ein Trainingsgerät mit Federn) gilt F(s) = 400s (s = Dehnung in m, F in N).

[[Grafik 1]]

**Wie viel Arbeit ist nötig, um ihn 0,5 m weit zu dehnen?**

[[Klick]]

Die Kraft ist die Änderungsrate der Arbeit: W′(s) = F(s). Also ist die Arbeit das Integral der Kraft:

~ W = [[∫ 0 bis 0,5]] 400s ds = 50 J

[[Klick]]

**Kontrolle im Diagramm:** Die Fläche ist ein Dreieck, [[0,5 · 200 | 2]] = 50 ✓""", [g_feder])

A('Übung 2', ['m7-ra-bogen'])

T('Wasser im Tank', """Zum Zeitpunkt t = 0 sind 150 Liter Regenwasser in einem Tank. Dann beginnt es zu regnen. Die **Zuflussrate** ist z(t) = 6t − 0,3t² (t in min, z in Liter pro Minute, 0 ≤ t ≤ 20).

[[Bild regentank]]

**Wie viel Wasser ist nach 20 Minuten im Tank?**

[[Klick]]

[[Grafik 1]]

Die Einheit „Liter **pro Minute**“ verrät: z ist eine Änderungsrate. Das Integral sagt, wie viel Wasser dazukommt:

~ [[∫ 0 bis 20]] (6t − 0,3t²) dt = 400 Liter

**Im Tank sind dann:**

~ 150 + 400 = 550 Liter

[[Klick]]

> **Bestand aus der Änderungsrate**
> ~ neuer Bestand = alter Bestand + [[∫ t₁ bis t₂]] z(t) dt
> Das Integral einer Änderungsrate ist die **Änderung** der Größe, nicht die Größe selbst.""", [g_regen])

T('Schau auf die Einheit', """Ein leerer Handy-Akku wird geladen. Das Diagramm zeigt die Stromstärke I (t in h, I in mA).

[[Grafik 1]]

**Was bedeutet die Fläche unter dem Graphen?**

[[Klick]]

Schau dir ein Kästchen an. Es ist 0,5 h breit und 500 mA hoch:

~ 0,5 h · 500 mA = 250 mAh

[[Zeig]]

Die Einheit mAh kennst du vom Akku. Die Fläche ist also die **Ladung**, die in den Akku fließt.

[[Klick]]

**Wie viel ist das?** Rechteck + rechtwinkliges Dreieck:

~ 1,5 · 2000 + [[1 · 2000 | 2]] = 4 000 mAh

**Crazy Integrationsvariante:** 16 Kästchen zählen, 16 · 250 = 4 000. Das machst du nur, wenn es nicht anders geht.

[[Klick]]

> **Matura-Tipp: Schau auf die Einheit**
> **Rate:** Die Einheit ist meist „pro Zeit“, z. B. L/min, m/s oder W = J/s.
> **Fläche:** Einheiten der Achsen multiplizieren. **Steigung:** Einheiten dividieren.
> | y-Achse | x-Achse | Fläche |
> | m/s | s | m (Weg) |
> | kW | h | kWh (Energie) |
> | N | m | N · m = J (Arbeit) |
> | L/min | min | L (Wasser\u00admenge) |
> Beim Ankreuzen fallen damit oft gleich mehrere Antworten weg.""", [g_handy])

A('Übung 3', ['m7-ra-schritte', 'm7-ra-ausdruck'])

T('Zufluss und Abfluss', """Zum Zeitpunkt t = 0 sind 200 Liter im Tank. Der Regen lässt nach: Pro Minute fließen 30 − 2t Liter zu. Gleichzeitig pumpt eine Pumpe 10 Liter pro Minute ab. Die Wassermenge ändert sich also mit der Rate

~ r(t) = 30 − 2t − 10
~ = 20 − 2t

[[Animation zuabfluss]]

**Wann ist am meisten Wasser im Tank, und wie viel ist es?**

[[Klick]]

Solange r(t) > 0 ist, fließt mehr zu als ab (grün). Der Wechsel ist bei der Nullstelle von r:

~ 20 − 2t = 0 | + 2t
~ 20 = 2t | : 2
~ t = 10

Danach ist r(t) < 0, es fließt mehr ab als zu (rot). Am meisten Wasser ist also bei t = 10 im Tank:

~ 200 + [[∫ 0 bis 10]] (20 − 2t) dt = 200 + 100 = 300 Liter

[[Klick]]

**Wie viel ist nach 15 Minuten im Tank?**

[[Klick]]

~ [[∫ 10 bis 15]] (20 − 2t) dt = −25 Liter
~~
~ 300 − 25 = 275 Liter

> **Zufluss und Abfluss**
> | Rate | Bestand | Fläche |
> | r(t) > 0 | nimmt zu | positiv |
> | r(t) < 0 | nimmt ab | negativ |
> Wechselt r von + nach −, hat der Bestand dort ein Maximum, von − nach + ein Minimum (NEW-Trick).""")

T('Luft in der Lunge', """Beim ruhigen Atmen strömt Luft mit der Rate z(t) = 0,5 · sin(2t) in die Lunge (t in s, z in Liter pro Sekunde). Zum Zeitpunkt t = 0 sind 2,5 L Luft in der Lunge.

[[Grafik 1]]

**Wie viel Luft V(t) ist zu jedem Zeitpunkt t in der Lunge?**

[[Klick]]

Liter **pro Sekunde**: z ist die Änderungsrate von V. Jetzt ist eine Funktion gesucht, nicht nur ein Wert. V ist eine Stammfunktion von z:

~ V(t) = ∫ 0,5 · sin(2t) dt = −0,25 · cos(2t) + C

**Zum Zeitpunkt t = 0 sind 2,5 L in der Lunge:**

~ V(0) = 2,5
~ −0,25 · cos(0) + C = 2,5
~ −0,25 + C = 2,5 | + 0,25
~ C = 2,75

[[Klick]]

[[Grafik 2]]

~ V(t) = −0,25 · cos(2t) + 2,75

Der Cosinus schwankt zwischen −1 und 1, die Luftmenge also zwischen 2,5 L und 3 L. Pro Atemzug atmest du 0,5 L ein.

[[Klick]]

**Kürzer mit dem Integral:** Einatmen dauert eine halbe Periode. Aus T = [[2π | 2]] = π folgt [[T | 2]] = [[π | 2]]:

~ [[∫ 0 bis π/2]] 0,5 · sin(2t) dt = 0,5 L""", [g_atem, g_lunge])

A('Übung 4', ['m7-ir-laufen'])

T('Das Wichtigste auf einen Blick', """**Immer dieselbe Idee:** Bei konstanten Größen multiplizierst du, bei veränderlichen integrierst du.

| | konstant | verän\u00adderlich |
| Weg s | v · t | [[∫ t₁ bis t₂]] v(t) dt |
| Volu\u00admen V | G · h | [[∫ a bis b]] A(x) dx |
| Energie W | P · t | [[∫ t₁ bis t₂]] P(t) dt |
| Arbeit W | F · s | [[∫ s₁ bis s₂]] F(s) ds |
| Wasser\u00admenge V | z · t | [[∫ t₁ bis t₂]] z(t) dt |

| Was? | Formel oder Regel |
| Integral einer Änderungsrate | Gesamtänderung der Größe |
| neuer Bestand | alter Bestand + Integral der Rate |
| Rate negativ | Bestand nimmt ab, die Fläche zählt negativ |
| Einheit der Fläche | Einheit der y-Achse · Einheit der x-Achse, z. B. kW · h = kWh |
| mittlere Leistung | [[1 | t₂ − t₁]] · [[∫ t₁ bis t₂]] P(t) dt |

**Typische Fehler:** Anfangsbestand vergessen, das Integral als Bestand statt als Änderung gedeutet, P(t₂) − P(t₁) statt des Integrals gerechnet, Einheiten verwechselt (kW statt kWh).""")

A('Selbsttest', ['m7-ra-st-2aus5', 'm7-ra-st-becken'])

PFADE.append({'id': 'v-m7-aenderungsraten', 'm': 7, 'v': 2,
              'neu': 'Fassung 2: Neuer Name (bisher „Integrale über Änderungsraten“). Kürzer, weniger Aufgaben, Integrale mit Technologie ohne Zwischenschritte, Bilder neben dem Text. Atmen kommt jetzt hier statt im Lernpfad „Integrationsregeln“. Heizlüfter und Radfahrt gegen den Wind zum Selbstregeln, Matura-Tipp „Schau auf die Einheit“. Fassung 1: Heizlüfter als Rechteck, Energie einer Photovoltaikanlage aus der Leistung, Arbeit beim Dehnen einer Feder, Regenwassertank mit Zuflussrate und Anfangsmenge, Zufluss und Abfluss mit Animation, ganze Tabelle „Unterstufe → jetzt“, Selbsttest mit Regenrückhaltebecken.',
              'titel': 'Weitere Anwendungen des Integrals',
              'beschr': 'Das Integral einer Änderungsrate ist die Gesamtänderung: Energie aus der Leistung, Arbeit aus der Kraft, Wassermenge aus der Zuflussrate, Bestand mit Anfangswert, Zu- und Abfluss (AN 4.3).',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 8  Numerisches Integrieren (AN 4.1): Unter- und Obersumme, Grenzwert, Δx → dx („das Geheimnis der Schreibweise“),
#    Anwendungen als Summe kleiner Produkte. Trapezsumme weg (Johannes 30.12., 22:45: nicht maturarelevant, geprüft AN 4.1). Erst hier Streifen (Johannes 25.12., 21:12).
# ---------------------------------------------------------------------------
_s = []
VIOLETT = '#ce93d8'
g_glocke = {'x': 'x', 'y': 'y', 'xmin': -2, 'xmax': 2, 'xstep': 1, 'ymin': 0, 'ymax': 1.2, 'ystep': 0.2, 'neben': True,
            'kurven': [{'name': 'f', 'f': 'exp(-x^2)', 'von': -2, 'bis': 2, 'fuell': {'von': 0, 'bis': 1, 'farbe': GRUEN, 'deck': 0.4}}],
            'unter': 'Die Glockenkurve f(x) = e⁻ˣ²'}
g_glocke1 = {'x': 'x', 'y': 'y', 'xmin': -0.5, 'xmax': 1.5, 'xstep': 0.5, 'ymin': 0, 'ymax': 1.2, 'ystep': 0.2, 'neben': True,
             'kurven': [{'name': '', 'f': '1', 'von': 0, 'bis': 1, 'farbe': '#8e24aa', 'strich': '', 'fuell': {'von': 0, 'bis': 1, 'farbe': VIOLETT, 'deck': 0.45}},
                        {'name': '', 'f': 'exp(-1)', 'von': 0, 'bis': 1, 'farbe': '#1e8449', 'strich': '', 'fuell': {'von': 0, 'bis': 1, 'farbe': GRUEN, 'deck': 0.5}},
                        {'name': 'f', 'f': 'exp(-x^2)', 'von': -0.5, 'bis': 1.5, 'farbe': '#1f4e9e', 'strich': ''}],
             'marken': [{'x': 0.5, 'y': 0.18, 't': '1 · 0,37', 'punkt': False}, {'x': 0.5, 'y': 1.08, 't': '1 · 1', 'punkt': False}],
             'unter': 'Grün: Höhe f(1) ≈ 0,37. Violett: Höhe f(0) = 1.'}

T('Worum geht es?', """Gesucht ist die grüne Fläche unter der Glockenkurve f(x) = e[[^−x²]] zwischen 0 und 1.

[[Grafik 1]]

**Kannst du sie mit einer Stammfunktion berechnen?**

[[Klick]]

Nein. Zu e[[^−x²]] kann man keine Stammfunktion mit den uns bekannten Funktionen hinschreiben. Dann rechnet man **numerisch**: Man nähert die Fläche an, zum Beispiel durch Rechtecke.

[[Klick]]

**Zwischen welchen Werten liegt die Fläche sicher?**

[[Klick]]

[[Grafik 2]]

Das grüne Rechteck liegt unter dem Graphen, das violette ragt darüber hinaus. Beide sind 1 breit:

~ 1 · f(1) < [[∫ 0 bis 1]] e[[^−x²]] dx < 1 · f(0)
~ 0,37 < [[∫ 0 bis 1]] e[[^−x²]] dx < 1

Mit schmaleren Rechtecken wird es genauer.""", [g_glocke, g_glocke1])

T('Untersumme und Obersumme', """Teile das Intervall [0; 1] in 4 gleich breite Streifen. Jeder ist Δx = 0,25 breit. In jedem Streifen liegt ein niedriges Rechteck unter dem Graphen, ein hohes ragt darüber hinaus.

[[Animation streifen]]

| x | f(x) = e[[^−x²]] |
| 0 | 1 |
| 0,25 | 0,939 |
| 0,5 | 0,779 |
| 0,75 | 0,570 |
| 1 | 0,368 |

**Wie groß ist die Summe der niedrigen und wie groß die Summe der hohen Rechtecke?**

[[Klick]]

Die Funktion fällt. Im Streifen ist der Funktionswert am rechten Rand am kleinsten, am linken Rand am größten.

**Untersumme U** (niedrige Rechtecke):

~ U = 0,25 · (0,939 + 0,779 + 0,570 + 0,368)
~ ≈ 0,664

**Obersumme O** (hohe Rechtecke):

~ O = 0,25 · (1 + 0,939 + 0,779 + 0,570)
~ ≈ 0,822

[[Klick]]

Die gesuchte Fläche liegt also zwischen 0,664 und 0,822.

> **Untersumme und Obersumme**
> Teile [a; b] in n gleich breite Streifen mit der Breite Δx = [[b − a | n]].
> **Untersumme U:** Rechtecke mit dem kleinsten Funktionswert im Streifen
> **Obersumme O:** Rechtecke mit dem größten Funktionswert im Streifen
> ~ U ≤ [[∫ a bis b]] f(x) dx ≤ O""")

T('Immer mehr Streifen', """Je mehr Streifen, desto kleiner wird der Unterschied zwischen U und O. Mit Technologie geht das auch für sehr viele Streifen:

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

> **Das Integral als Grenzwert**
> Für n → ∞ gehen Untersumme und Obersumme gegen das Integral [[∫ a bis b]] f(x) dx.

**Mit Technologie:**
• **GeoGebra:** Untersumme(e^(-x^2), 0, 1, 10) und Obersumme(e^(-x^2), 0, 1, 10)
• **TI-Nspire:** f(x) speichern, dann mit dem Summenzeichen ∑(f(0.1*i)*0.1, i, 1, 10) für die Untersumme und ∑(f(0.1*i)*0.1, i, 0, 9) für die Obersumme
• **ClassPad II:** f(x) mit Define speichern, dann mit dem Summenzeichen Σ(f(0.1*i)*0.1, i, 1, 10) für die Untersumme und Σ(f(0.1*i)*0.1, i, 0, 9) für die Obersumme""")

A('Übung 1', ['m7-ni-summen'])

T('Das Geheimnis der Schreibweise', """Jeder Streifen ist ein Rechteck mit der Höhe f(xᵢ) und der Breite Δx. Kurz schreibt man die Summe so:

~ f(x₁) · Δx + … + f(xₙ) · Δx = [[Σ i bis n]] f(xᵢ) · Δx

Σ („Sigma“) ist das große griechische S: Setz für i zuerst 1, dann 2, … bis n ein und addiere alles.

**Was wird daraus, wenn es immer mehr Streifen werden?**

[[Klick]]

Die Streifen werden immer schmaler, und aus der Summe wird das Integral:

~ [[Σ i bis n]] f(xᵢ) · Δx [[Pfeil n → ∞]] [[∫ a bis b]] f(x) dx

[[Klick]]

[[Spalten]]
**Daher kommt die Schreibweise:**

| Summe | Σ | f(xᵢ) | Δx |
| Integral | ∫ | f(x) | dx |

Leibniz hat das Zeichen ∫ im Jahr 1675 eingeführt: ein langgezogenes S für „summa“, die Summe.

[[Spalte]]

[[Bild portraet-leibniz]]

[[/Spalten]]

> **Das Integral als Grenzwert einer Summe von Produkten**
> ~ [[∫ a bis b]] f(x) dx = [[lim n → ∞]] [[Σ i bis n]] f(xᵢ) · Δx""")

T('Jetzt verstehst du die Anwendungen', """**Warum multiplizierst du bei konstanter Geschwindigkeit, integrierst aber bei veränderlicher?**

[[Klick]]

In einem schmalen Streifen ist v fast konstant: Weg ≈ v · Δt. Das Integral addiert alle diese Wege:

~ [[Σ i bis n]] v(tᵢ) · Δt [[Pfeil n → ∞]] [[∫ a bis b]] v(t) dt

[[Klick]]

**Bei den anderen Anwendungen ist es genauso:**

| Größe | [[+]] ein Streifen | [[++]] alle Streifen |
| Weg s | v · Δt | [[∫ a bis b]] v(t) dt |
| Volumen V | A · Δx | [[∫ a bis b]] A(x) dx |
| Energie W | P · Δt | [[∫ a bis b]] P(t) dt |
| Arbeit W | F · Δs | [[∫ a bis b]] F(s) ds |
| Wasser V | z · Δt | [[∫ a bis b]] z(t) dt |

[[Klick]]

[[Spalten]]

> **Im Kleinen multiplizieren, dann alles addieren**
> In einem schmalen Streifen ist die veränderliche Größe fast konstant. Das Integral ist der Grenzwert der Summe dieser Produkte.

[[Spalte]]

[[Bild ni-streifen]]

[[/Spalten]]""")

A('Übung 2', ['m7-ni-bedeutung', 'm7-ni-messwerte'])

T('Das Wichtigste auf einen Blick', """| Was? | Formel oder Regel |
| Streifenbreite | Δx = [[b − a | n]] |
| Untersumme U | Rechtecke mit dem kleinsten Funktionswert im Streifen |
| Obersumme O | Rechtecke mit dem größten Funktionswert im Streifen |
| Abschätzung | U ≤ [[∫ a bis b]] f(x) dx ≤ O |
| Grenzwert | für n → ∞ gehen U und O gegen das Integral |

**Die Schreibweise:** Das ∫ ist ein langgezogenes S für Summe, dx erinnert an die Streifenbreite Δx.

~ [[Σ i bis n]] f(xᵢ) · Δx [[Pfeil n → ∞]] [[∫ a bis b]] f(x) dx

**Anwendungen:** Auf einem schmalen Streifen multiplizieren wie in der Unterstufe (v · Δt, A · Δx, P · Δt, F · Δs, z · Δt), dann alles addieren.

**Technologie:** [[GeoGebra: GeoGebra Untersumme(f, 0, 1, 4) und Obersumme(f, 0, 1, 4).]] [[TI-Nspire: TI-Nspire mit dem Summenzeichen ∑, zum Beispiel ∑(f(0.25*i)*0.25, i, 1, 4).]] [[ClassPad: ClassPad mit dem Summenzeichen Σ, zum Beispiel Σ(f(0.25*i)*0.25, i, 1, 4).]]

**Typische Fehler:** nicht mit der Breite Δx multipliziert, Unter- und Obersumme bei fallenden Funktionen verwechselt, die falsche Anzahl an Streifen genommen.""")

A('Selbsttest', ['m7-ni-st-2aus5', 'm7-ni-st-param', 'm7-ni-st-laufband'])

PFADE.append({'id': 'v-m7-numerisch', 'm': 7, 'v': 4,
              'neu': 'Fassung 4: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 3: Mit Summenzeichen und Zeichnung, ohne Trapezsumme, kürzer, Rechnungen Zeile für Zeile, Bilder neben dem Text, weniger Aufgaben. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Glockenkurve ohne hinschreibbare Stammfunktion, Unter- und Obersumme mit Animation, immer mehr Streifen (Säule aus den Unterschieden), das Geheimnis der Schreibweise ∫ … dx, Anwendungen als Summe kleiner Produkte, Selbsttest mit Speicherteich.',
              'titel': 'Numerisches Integrieren',
              'beschr': 'Integrale näherungsweise berechnen: Untersumme und Obersumme, das Integral als Grenzwert einer Summe von Produkten f(x) · Δx, woher die Schreibweise kommt, Näherungswerte aus Messwerten (AN 4.1).',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 9  Stetige Zufallsvariablen (kurz; Johannes 25.12., 23:02): Unterschied zu diskret, Dichtefunktion,
#    Wahrscheinlichkeiten als Flächen. Roter Faden: Wartezeit auf die Bim (gleich verteilt, Rechteck), dann Paketzustellung
#    mit f(x) = 0,006x(10 − x) (Fläche = Integral).
# ---------------------------------------------------------------------------
_s = []
g_bim = {'x': 'Wartezeit x in min', 'y': 'Höhe', 'xmin': 0, 'xmax': 12, 'xstep': 2, 'ymin': 0, 'ymax': 0.15, 'ystep': 0.05, 'neben': True,
         'kurven': [{'name': 'f', 'f': '0.1', 'von': 0, 'bis': 10, 'fuell': {'von': 0, 'bis': 3, 'farbe': GRUEN, 'deck': 0.45}}],
         'marken': [{'x': 1.5, 'y': 0.05, 't': '0,3', 'punkt': False}],
         'unter': 'Wartezeit auf die Bim: Die ganze Fläche ist 1.'}
g_paket = {'x': 'x in h nach 8 Uhr', 'y': 'Dichte', 'xmin': 0, 'xmax': 10, 'xstep': 2, 'ymin': 0, 'ymax': 0.2, 'ystep': 0.05, 'neben': True,
           'kurven': [{'name': 'f', 'f': '0.006*x*(10-x)', 'von': 0, 'bis': 10, 'fuell': {'von': 0, 'bis': 4, 'farbe': GRUEN, 'deck': 0.45}}],
           'unter': 'Grün: Paket kommt vor 12 Uhr'}
g_paket2 = {'x': 'x in h nach 8 Uhr', 'y': 'Dichte', 'xmin': 0, 'xmax': 10, 'xstep': 2, 'ymin': 0, 'ymax': 0.2, 'ystep': 0.05, 'neben': True,
            'kurven': [{'name': 'f', 'f': '0.006*x*(10-x)', 'von': 0, 'bis': 10, 'fuell': {'von': 4, 'bis': 6, 'farbe': GRUEN, 'deck': 0.45}}],
            'unter': 'Grün: Paket kommt zwischen 12 und 14 Uhr'}

g_param9 = {'x': 'x', 'y': 'f(x)', 'xmin': 0, 'xmax': 4, 'xstep': 1, 'ymin': 0, 'ymax': 1.2, 'ystep': 0.5, 'yticks': [], 'neben': True,
            'kurven': [{'name': 'f', 'f': 'x^2/9', 'von': 0, 'bis': 3, 'fuell': {'von': 0, 'bis': 3, 'farbe': GRUEN, 'deck': 0.45}}],
            'marken': [{'x': 2.3, 'y': 0.2, 't': '1', 'punkt': False}],
            'unter': 'Die ganze Fläche muss 1 sein.'}

T('Worum geht es?', """Die Bim fährt alle 10 Minuten. Du kommst zu einer zufälligen Zeit zur Haltestelle. X ist deine Wartezeit in Minuten.

**Welche Werte kann X annehmen? Was ist anders als bei der Augenzahl eines Würfels?**

[[Klick]]

[[Spalten Linie]]
**Augenzahl: diskret**

Nur einzelne Werte sind möglich: 1, 2, 3, 4, 5, 6
[[Spalte]]
**Wartezeit: stetig**

Jeder Wert zwischen 0 und 10 ist möglich: 3 min, 3,7 min, 3,71 min …
[[/Spalten]]

> **Stetige Zufallsvariable**
> Eine Zufallsvariable heißt **stetig**, wenn sie jeden Wert eines Intervalls annehmen kann.""")

T('Wahrscheinlichkeiten sind Flächen', """Alle Wartezeiten zwischen 0 und 10 Minuten sind gleich wahrscheinlich. X ist **gleichverteilt**.

**Wie wahrscheinlich wartest du höchstens 3 Minuten?**

[[Klick]]

Das sind 3 von 10 Minuten:

~ P(X ≤ 3) = [[3 | 10]] = 0,3

**Wie kannst du das zeichnen?**

[[Klick]]

Als Fläche. X liegt sicher zwischen 0 und 10, darum hat das ganze Rechteck die Fläche 1:

~ 10 · Höhe = 1
~ Höhe = 0,1

[[Klick]]

[[Grafik 1]]

Grün ist der Teil von 0 bis 3:

~ P(X ≤ 3) = 3 · 0,1
~ = 0,3

**Wie wahrscheinlich wartest du genau 3 Minuten?**

[[Klick]]

Genau 3 heißt 3,000…, nicht den kleinsten Bruchteil einer Sekunde mehr oder weniger. Dieser Streifen hat die Breite 0:

~ P(X = 3) = 0 · 0,1
~ = 0

> **Wahrscheinlichkeiten bei stetigen Zufallsvariablen**
> Wahrscheinlichkeiten sind Flächen. Ein einzelner Wert hat die Wahrscheinlichkeit 0:
> ~ P(X = a) = 0
> Darum ist es egal, ob du < oder ≤ schreibst.""", [g_bim])

A('Übung 1', ['m7-sz-ubahn'])

T('Die Dichtefunktion', """Nicht immer sind alle Werte gleich wahrscheinlich. Ein Paketdienst stellt zwischen 8 und 18 Uhr zu, am häufigsten um die Mittagszeit. X ist die Zeit in Stunden nach 8 Uhr, zu der ein Paket ankommt.

[[Animation dichte]]

Das Histogramm zeigt 10 000 Pakete. Die **Fläche** jeder Säule ist der Anteil der Pakete in diesem Zeitraum.

**Was passiert, wenn die Säulen immer schmäler werden?**

[[Klick]]

Sie nähern sich einer glatten Kurve. Das ist der Graph der **Dichtefunktion**:

~ f(x) = 0,006x · (10 − x) für 0 ≤ x ≤ 10

Auch zur Bim gehört eine Dichtefunktion: f(x) = 0,1 für 0 ≤ x ≤ 10.

> **Dichtefunktion f**
> Wahrscheinlichkeiten sind Flächen unter dem Graphen von f:
> ~ P(a ≤ X ≤ b) = [[∫ a bis b]] f(x) dx
> Dabei ist f(x) ≥ 0, und die ganze Fläche unter dem Graphen ist 1.""")

T('Wahrscheinlichkeiten berechnen', """**Wie wahrscheinlich kommt das Paket vor 12 Uhr?**

[[Grafik 1]]

[[Klick]]

12 Uhr ist 4 Stunden nach 8 Uhr. Gesucht ist P(X ≤ 4).

~ P(X ≤ 4) = [[∫ 0 bis 4]] 0,006x · (10 − x) dx = 0,352

Das Paket kommt mit etwa 35 % Wahrscheinlichkeit vor 12 Uhr.

**Und zwischen 12 und 14 Uhr?**

[[Klick]]

[[Grafik 2]]

~ P(4 ≤ X ≤ 6) = [[∫ 4 bis 6]] 0,006x · (10 − x) dx = 0,296

**Es ist f(5) = 0,15. Kommt das Paket also mit 15 % Wahrscheinlichkeit um 13 Uhr?**

[[Klick]]

Nein. f(5) ist nur die Höhe des Graphen. Für genau 13 Uhr gilt P(X = 5) = 0.

> **Wahrscheinlichkeit = Fläche, nicht Funktionswert**
> ~ P(a ≤ X ≤ b) = [[∫ a bis b]] f(x) dx
> f(x) ist nur die Höhe des Graphen an der Stelle x.""", [g_paket, g_paket2])

A('Übung 2', ['m7-sz-paket', 'm7-sz-genau'])

T('Diskret und stetig im Vergleich', """| | diskret | stetig |
| Beispiel | Augenzahl | Wartezeit |
| Werte | einzelne | Intervall |
| Diagramm | Stäbe | Fläche |
| P(X = a) | Höhe des Stabs | 0 |
| insgesamt | Summe 1 | Fläche 1 |

Diskrete Zufallsvariablen beschreibt man mit der **Wahrscheinlichkeitsfunktion**, stetige mit der **Dichtefunktion**.

**Kann eine Dichtefunktion auch Werte über 1 haben?**

[[Klick]]

Ja. Beim Sessellift kommt alle 0,5 Minuten ein Sessel. Die Wartezeit ist gleichverteilt:

~ 0,5 · Höhe = 1
~ Höhe = 2

Nur die Flächen sind Wahrscheinlichkeiten, nicht die Höhen.""")

T('Das Wichtigste auf einen Blick', """| Was? | Regel |
| stetig | jeder Wert eines Intervalls ist möglich |
| P(a ≤ X ≤ b) | [[∫ a bis b]] f(x) dx |
| P(X = a) | 0 |
| ganze Fläche | 1 |
| gleichverteilt | Dichte = [[1 | b − a]] |
| f(x) | Höhe, keine Wahrscheinlichkeit |

**Typische Fehler:** den Funktionswert f(x) als Wahrscheinlichkeit gelesen, f(b) − f(a) statt des Integrals gerechnet.

Die wichtigste stetige Verteilung ist die Normalverteilung. Sie kommt im nächsten Lernpfad.""")

A('Selbsttest', ['m7-sz-st-2aus5', 'm7-sz-st-akku2'])

PFADE.append({'id': 'v-m7-stetige-zv', 'm': 7, 'v': 3,
              'neu': 'Fassung 3: Ohne den Schritt „Parameter bestimmen“, im Selbsttest ist die Dichtefunktion ganz gegeben. Fassung 2: Kürzer, Integrale mit Technologie ohne Zwischenschritte, Bilder neben dem Text, eigener Schritt zum Parameter, weniger Aufgaben. Fassung 1: Wartezeit auf die Bim (P(X = 3) = 0, Wahrscheinlichkeit als Rechteck), vom Histogramm zur Dichtefunktion mit Animation, Wahrscheinlichkeiten bei der Paketzustellung als Integral, Vergleich diskret und stetig, Selbsttest mit E-Scooter-Akku.',
              'titel': 'Stetige Zufallsvariablen',
              'beschr': 'Unterschied zwischen diskreten und stetigen Zufallsvariablen, Dichtefunktion, Wahrscheinlichkeiten als Flächen unter dem Graphen der Dichtefunktion.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 10  Normalverteilung und Arbeiten mit der Normalverteilung (WS 3.4, WS 3.5)
#     Johannes 25.12., 23:02: Quantile, symmetrische Intervalle um μ mit Technologie, σ-Regeln laut Formelsammlung.
#     Roter Faden: Masse von Äpfeln, X ~ N(μ = 180; σ = 20). Ideen aus Mathefern7\Skriptum2026\Normalverteilung.docx, nicht übernommen.
# ---------------------------------------------------------------------------
_s = []
_hp = [[110, 0]]
for _a, _h in [(110, 0.00011), (120, 0.00049), (130, 0.00165), (140, 0.00441), (150, 0.00918), (160, 0.01499), (170, 0.01915),
               (180, 0.01915), (190, 0.01499), (200, 0.00918), (210, 0.00441), (220, 0.00165), (230, 0.00049), (240, 0.00011)]:
    _hp += [[_a, _h], [_a + 10, _h]]
_hp += [[250, 0]]
g_aepfel = {'x': 'Masse x in g', 'y': 'Anteil pro g', 'xmin': 100, 'xmax': 260, 'xstep': 20, 'ymin': 0, 'ymax': 0.025, 'ystep': 0.005, 'neben': True,
            'kurven': [{'name': '', 'p': _hp, 'farbe': '#5dade2', 'strich': ''},
                       {'name': 'Glockenkurve', 'f': 'normD(180,20,x)', 'von': 100, 'bis': 260, 'farbe': '#1f4e9e', 'strich': '', 'at': 131}],
            'unter': 'Masse von 1 000 Äpfeln in Klassen zu 10 g'}
g_saft = {'x': 'Masse x in g', 'y': 'Dichte', 'xmin': 100, 'xmax': 260, 'xstep': 20, 'ymin': 0, 'ymax': 0.025, 'ystep': 0.005, 'neben': True,
          'kurven': [{'name': 'f', 'f': 'normD(180,20,x)', 'von': 100, 'bis': 260, 'at': 144, 'fuell': {'von': 100, 'bis': 150, 'farbe': GRUEN, 'deck': 0.5}}],
          'marken': [{'x': 150, 'y': 0, 't': '150', 'pos': 'o'}],
          'unter': 'Gesucht: Fläche links von 150 g'}
g_premium = {'x': 'Masse x in g', 'y': 'Dichte', 'xmin': 100, 'xmax': 260, 'xstep': 20, 'ymin': 0, 'ymax': 0.025, 'ystep': 0.005, 'neben': True,
             'kurven': [{'name': 'f', 'f': 'normD(180,20,x)', 'von': 100, 'bis': 260, 'at': 50, 'fuell': {'von': 210, 'bis': 260, 'farbe': GRUEN, 'deck': 0.5}}],
             'marken': [{'x': 210, 'y': 0, 't': '210', 'pos': 'o'}],
             'unter': 'Gesucht: Fläche rechts von 210 g'}
g_schale = {'x': 'Masse x in g', 'y': 'Dichte', 'xmin': 100, 'xmax': 260, 'xstep': 20, 'ymin': 0, 'ymax': 0.025, 'ystep': 0.005, 'neben': True,
            'kurven': [{'name': 'f', 'f': 'normD(180,20,x)', 'von': 100, 'bis': 260, 'at': 156, 'fuell': {'von': 170, 'bis': 200, 'farbe': GRUEN, 'deck': 0.5}}],
            'unter': 'Gesucht: Fläche zwischen 170 g und 200 g'}
g_geschenk = {'x': 'Masse x in g', 'y': 'Dichte', 'xmin': 100, 'xmax': 260, 'xticks': [180], 'ymin': 0, 'ymax': 0.025, 'ystep': 0.005, 'neben': True,
              'kurven': [{'name': 'f', 'f': 'normD(180,20,x)', 'von': 100, 'bis': 260, 'at': 37, 'fuell': {'von': 205.6, 'bis': 260, 'farbe': GRUEN, 'deck': 0.5}}],
              'marken': [{'x': 180, 'y': 0.006, 't': '90 %', 'punkt': False}, {'x': 232, 'y': 0.004, 't': '10 %', 'punkt': False}, {'x': 205.6, 'y': 0, 't': 'x', 'pos': 'o'}],
              'unter': 'Gesucht: die Grenze x'}

g_brot = {'x': 'Masse x in g', 'y': 'Dichte', 'xmin': 960, 'xmax': 1100, 'xticks': [1000], 'ymin': 0, 'ymax': 0.03, 'ystep': 0.01, 'neben': True,
          'kurven': [{'name': 'f', 'f': 'normD(1030.8,15,x)', 'von': 960, 'bis': 1100, 'at': 140, 'fuell': {'von': 960, 'bis': 1000, 'farbe': GRUEN, 'deck': 0.6}}],
          'marken': [{'x': 985, 'y': 0.004, 't': '2 %', 'punkt': False}],
          'unter': 'Links von 1 000 g liegen nur 2 % der Fläche.'}

T('Worum geht es?', """Ein Obstbauer wiegt 1 000 Äpfel. Die meisten wiegen um die 180 g, sehr leichte und sehr schwere sind selten.

**Wie sieht das Histogramm der Massen aus?**

[[Klick]]

[[Grafik 1]]

Wie eine Glocke: in der Mitte hoch, links und rechts gleich, nach außen flach. Die Fläche jeder Säule ist der Anteil der Äpfel, wie in [[Lernpfad: Stetige Zufallsvariablen]].

Die glatte Kurve dazu heißt **Glockenkurve**, nach dem Mathematiker Carl Friedrich Gauß auch gaußsche Glockenkurve.

**Warum entsteht eine Glocke?**

[[Klick]]

Viele kleine Zufälle wirken zusammen, beim Apfel zum Beispiel Sonne, Regen und der Platz am Baum. Genauso ist es bei Körpergrößen, Füllmengen und Messfehlern.

> **Normalverteilung**
> Eine stetige Zufallsvariable X heißt **normalverteilt**, wenn der Graph ihrer Dichtefunktion eine Glockenkurve ist.""", [g_aepfel])

T('Erwartungswert und Standardabweichung', """Zwei Zahlen legen jede Glockenkurve fest: der **Erwartungswert μ** („mü“) und die **Standardabweichung σ** („sigma“).

Bei den Äpfeln ist μ = 180 g und σ = 20 g. Man schreibt kurz X ~ N(μ = 180; σ = 20).

[[Animation glocke]]

**Was passiert, wenn du μ veränderst?**

[[Klick]]

Die Glocke verschiebt sich nach links oder rechts, ihre Form bleibt gleich.

**Und wenn du σ vergrößerst?**

[[Klick]]

Sie wird breiter und zugleich flacher, denn die Fläche darunter bleibt immer 1.

> **Glockenkurve**
> ~~
> Sie ist symmetrisch zur Geraden x = μ.
> Maximum: x = μ
> Wendestellen: x = μ − σ und x = μ + σ
> ~~
> [[Skizze nv-allg]]""")

T('Die σ-Regeln', """**Wie viel Prozent der Äpfel wiegen zwischen 160 g und 200 g?**

[[Klick]]

[[Animation sigmaregeln]]

Das ist der Bereich von μ − σ bis μ + σ. Darin liegen etwa 68,3 %, also gut zwei Drittel.

Verändere σ: Der Anteil bleibt bei jeder Normalverteilung gleich.

> **σ-Regeln** (stehen in der Formelsammlung)
> ~~
> ~ P(μ − σ ≤ X ≤ μ + σ) ≈ 0,683
> ~ P(μ − 2σ ≤ X ≤ μ + 2σ) ≈ 0,954
> ~ P(μ − 3σ ≤ X ≤ μ + 3σ) ≈ 0,997
> ~~
> [[Skizze nv-sigma]]

**Wie viele der 1 000 Äpfel wiegen mehr als 200 g?**

[[Klick]]

Außerhalb von 160 g bis 200 g liegen 1 − 0,683 = 0,317. Die Glocke ist symmetrisch, also liegt die Hälfte davon rechts:

~ P(X > 200) ≈ [[0,317 | 2]]
~ ≈ 0,16

Das sind rund 160 Äpfel.""")

A('Übung 1', ['m7-nv-pendler', 'm7-nv-ablesen'])

T('Wahrscheinlichkeiten mit Technologie', """Äpfel unter 150 g werden zu Saft gepresst. **Wie viel Prozent der Ernte sind das?**

[[Grafik 1]]

[[Klick]]

Gesucht ist die Fläche links von 150. Zur Dichtefunktion gibt es keine Stammfunktion zum Hinschreiben, darum rechnet die Technologie:

~ P(X ≤ 150) ≈ 0,0668

Etwa 6,7 % der Äpfel werden zu Saft.

**Mit Technologie:**
• **GeoGebra:** Am einfachsten geht es mit dem **Wahrscheinlich­keits­rechner**: „Normal“ wählen, μ = 180 und σ = 20 eintippen, dann einstellen, was gesucht ist. Du siehst dabei auch die Glocke. Oder mit dem Befehl Normal(180, 20, 150).
• **TI-Nspire:** normCdf(−∞, 150, 180, 20)
• **ClassPad II:** normCDf(−∞, 150, 20, 180). Achtung: σ steht vor μ.

> **So gehst du vor**
> 1. Verteilung mit μ und σ angeben
> 2. Skizze zeichnen, gesuchte Fläche färben
> 3. Wahrscheinlichkeit aufschreiben, zum Beispiel P(X ≤ a)
> 4. Mit Technologie berechnen
> 5. Antwortsatz schreiben""", [g_saft])

T('Rechts von a und zwischen a und b', """Äpfel über 210 g sind Premium-Äpfel. **Wie viel Prozent sind das?**

[[Grafik 1]]

[[Klick]]

Der Befehl Normal liefert die Fläche **links** von 210. Die ganze Fläche ist 1, also bleibt rechts der Rest:

~ P(X ≥ 210) = 1 − P(X ≤ 210)
~ ≈ 1 − 0,9332
~ = 0,0668

Das ist gleich viel wie unter 150 g, denn 150 und 210 liegen gleich weit von μ = 180 entfernt.

**Wie viel Prozent der Äpfel wiegen zwischen 170 g und 200 g?**

[[Klick]]

[[Grafik 2]]

Von der Fläche links von 200 ziehst du die Fläche links von 170 ab:

~ P(170 ≤ X ≤ 200) = P(X ≤ 200) − P(X ≤ 170)
~ ≈ 0,8413 − 0,3085
~ = 0,5328

Probier alle drei Fälle aus:

[[Animation nvrechner]]

> **Flächen unter der Glockenkurve**
> [[Skizze nv-flaechen]]
> | gesucht | GeoGebra | TI-Nspire | ClassPad II |
> | P(X ≤ a) | Normal(μ, σ, a) | normCdf(−∞, a, μ, σ) | normCDf(−∞, a, σ, μ) |
> | P(X ≥ a) | 1 − Normal(μ, σ, a) | normCdf(a, ∞, μ, σ) | normCDf(a, ∞, σ, μ) |
> | P(a ≤ X ≤ b) | Normal(μ, σ, b) − Normal(μ, σ, a) | normCdf(a, b, μ, σ) | normCDf(a, b, σ, μ) |

[[TI-Nspire: **TI-Nspire:** zuerst die untere, dann die obere Grenze, zum Beispiel normCdf(210, ∞, 180, 20).]] [[ClassPad: **ClassPad II:** zuerst die beiden Grenzen, dann σ und erst dann μ, zum Beispiel normCDf(210, ∞, 20, 180).]]""", [g_premium, g_schale])

A('Übung 2', ['m7-nv-eier'])

T('Grenze gesucht: Quantil', """Die schwersten 10 % der Äpfel kommen in eine Geschenkbox. **Ab welcher Masse ist ein Apfel dabei?**

[[Grafik 1]]

[[Klick]]

Jetzt ist die Fläche bekannt und die Grenze x gesucht. Rechts von x liegen 10 %, also links davon 90 %:

~ P(X ≤ x) = 0,9
~ x ≈ 205,6

Äpfel ab etwa 206 g kommen in die Geschenkbox.

**Mit Technologie:**
• **GeoGebra:** Im Wahrscheinlich­keits­rechner tippst du statt der Grenze die Wahrscheinlichkeit 0.9 ein. Oder mit dem Befehl InversNormal(180, 20, 0.9).
• **TI-Nspire:** invNorm(0.9, 180, 20)
• **ClassPad II:** invNormCDf(0.9, 20, 180)

**Typischer Fehler:** Mit der Fläche 0,1 statt 0,9 bekommst du x ≈ 154,4. Das ist die Grenze der **leichtesten** 10 %.

[[Animation quantil]]

> **Quantil**
> Die Grenze x mit P(X ≤ x) = p heißt **p-Quantil**.
> Es zählt immer die Fläche **links** von x.
> | gesucht | GeoGebra | TI-Nspire | ClassPad II |
> | Quantil x | InversNormal(μ, σ, p) | invNorm(p, μ, σ) | invNormCDf(p, σ, μ) |""", [g_geschenk])

T('Symmetrischer Bereich um μ', """**In welchem Bereich um 180 g liegen die mittleren 90 % der Äpfel?**

[[Klick]]

[[Animation nvintervall]]

Außerhalb bleiben 10 %, wegen der Symmetrie links 5 % und rechts 5 %.

Links der unteren Grenze liegen also 5 %, links der oberen Grenze 95 %:

~ P(X ≤ x₁) = 0,05
~ x₁ ≈ 147,1
~ P(X ≤ x₂) = 0,95
~ x₂ ≈ 212,9

**Mit Technologie:**
• **GeoGebra:** InversNormal(180, 20, 0.05) und InversNormal(180, 20, 0.95)
• **TI-Nspire:** invNorm(0.05, 180, 20) und invNorm(0.95, 180, 20)
• **ClassPad II:** invNormCDf(0.05, 20, 180) und invNormCDf(0.95, 20, 180)

Die mittleren 90 % der Äpfel wiegen zwischen etwa 147 g und 213 g.

**Kontrolle:** Beide Grenzen sind 32,9 g von μ = 180 g entfernt.

> **Symmetrischer Bereich um μ**
> Der Bereich hat die Wahrscheinlichkeit γ („gamma“). Links und rechts bleibt je [[1 − γ | 2]].
> Für die untere Grenze x₁ gilt:
> ~ P(X ≤ x₁) = [[1 − γ | 2]]
> Die obere Grenze x₂ liegt gleich weit über μ.""")

A('Übung 3', ['m7-nv-quantil'])

T('Für Interessierte: μ gesucht', """Dieser Schritt ist freiwillig. Für die Matura genügt es, Wahrscheinlichkeiten und Grenzen zu berechnen.

Die Masse der Brote einer Bäckerei streut mit σ = 15 g. Nur 2 % der Brote sollen weniger als 1 000 g wiegen. **Auf welchen Erwartungswert μ muss die Maschine eingestellt werden?**

[[Grafik 1]]

[[Klick]]

Schreib die Bedingung als Gleichung auf und löse sie mit Technologie:

~ P(X ≤ 1000) = 0,02
~ μ ≈ 1030,8

Die Maschine muss auf etwa 1 031 g eingestellt werden.

**Mit Technologie:** Dabei steht m für μ, und 1000 ist der Startwert für die Suche.
• **GeoGebra (CAS):** NLöse(Normal(m, 15, 1000) = 0.02, m = 1000)
• **TI-Nspire CAS:** nSolve(normCdf(−∞, 1000, m, 15) = 0.02, m = 1000)
• **ClassPad II:** solve(normCDf(−∞, 1000, 15, m) = 0.02, m, 1000)

Genauso findet man σ, wenn μ gegeben ist.""", [g_brot])

T('Das Wichtigste auf einen Blick', """| Was? | Regel |
| Glockenkurve | symmetrisch um μ, Maximum bei μ, Wendestellen bei μ ± σ |
| σ-Regeln | μ ± σ: 68,3 %, μ ± 2σ: 95,4 %, μ ± 3σ: 99,7 % |
| links von a | P(X ≤ a) |
| rechts von a | P(X ≥ a) = 1 − P(X ≤ a) |
| zwischen a und b | P(a ≤ X ≤ b) = P(X ≤ b) − P(X ≤ a) |
| Quantil | Grenze x mit P(X ≤ x) = p, also p = Fläche links |
| symmetrisch um μ | links und rechts bleibt je [[1 − γ | 2]] |

| gesucht | GeoGebra | TI-Nspire | ClassPad II |
| P(X ≤ a) | Normal(μ, σ, a) | normCdf(−∞, a, μ, σ) | normCDf(−∞, a, σ, μ) |
| P(a ≤ X ≤ b) | Normal(μ, σ, b) − Normal(μ, σ, a) | normCdf(a, b, μ, σ) | normCDf(a, b, σ, μ) |
| x mit P(X ≤ x) = p | InversNormal(μ, σ, p) | invNorm(p, μ, σ) | invNormCDf(p, σ, μ) |

**Typische Fehler:** bei „mehr als“ das 1 − vergessen, beim Quantil die Fläche rechts statt links eingesetzt, μ und σ im Befehl vertauscht, beim symmetrischen Bereich links den ganzen Rest statt der Hälfte genommen.

**Matura-Tipp:** Zeichne bei jeder Aufgabe kurz die Glocke und färbe die gesuchte Fläche. Dann siehst du sofort, ob links, rechts oder dazwischen gefragt ist.""")

A('Selbsttest', ['m7-nv-st-2aus5', 'm7-nv-st-kerze2'])

PFADE.append({'id': 'v-m7-normalverteilung', 'm': 7, 'v': 4,
              'neu': 'Fassung 4: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 3: „μ gesucht“ ist nur mehr ein kurzer Schritt für Interessierte und kommt im Selbsttest nicht mehr vor. Grenzen heißen x statt k. Fassung 2: Kürzer, Rechnungen Zeile für Zeile, Bilder neben dem Text, Merkboxen mit Skizze, Wahrscheinlichkeitsrechner von GeoGebra zuerst, weniger Aufgaben. Fassung 1: Glockenkurve aus dem Histogramm von Äpfeln, μ und σ mit Animation, σ-Regeln, Wahrscheinlichkeiten links, rechts und dazwischen mit Technologie, Quantile, symmetrische Bereiche um μ, μ oder σ gesucht, Selbsttest mit Kerzen.',
              'titel': 'Normalverteilung',
              'beschr': 'Glockenkurve, Bedeutung von μ und σ, σ-Regeln, Wahrscheinlichkeiten und Quantile mit Technologie, symmetrische Bereiche um μ (WS 3.4, WS 3.5).',
              'schritte': _s})
