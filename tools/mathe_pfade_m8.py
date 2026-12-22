"""Kompakte Matura-Lernpfade für Mathematik M8 (8. Semester, Wiederholung) und die passenden Übungspakete (Hausübungen).

Wird von tools/mathe_pfade_gen.py importiert. Auftrag von Johannes (22.12.2026): nach Themen, nicht nach Einheiten;
sehr kompakt, im Unterricht am Beamer präsentierbar (Präsentationsmodus: ein Schritt = eine Folie).
Grundkompetenzen nach dem Katalog AHS (matura.gv.at, Stand Nov. 2024, WS 3.4/3.5 neu ab Mai 2027, kein WS 4 mehr).
Aufbau je Lernpfad: Einstiegsfrage, 2–3 Folien mit Merkbox, Kurz-Check, Überblick, Matura-Check (neues Format).
Textformat wie in mathe_pfade_gen.py: **fett**, [[Zähler | Nenner]], Zeilen mit | = Tabelle, > = Merkbox, [[Grafik N]].
"""

PFADE = []
PAKETE = []
_s = []


def T(titel, text, graphs=None):
    _s.append({'typ': 'text', 'titel': titel, 'text': text, **({'graphs': graphs} if graphs else {})})


def A(titel, ids):
    _s.append({'typ': 'aufgaben', 'titel': titel, 'aufgaben': ids})


def PFAD(kurz, titel, beschr, hue):
    """Schließt den Lernpfad ab und legt das Übungspaket (Hausübung) dazu an."""
    global _s
    PFADE.append({'id': 'v-m8-' + kurz, 'm': 8, 'v': 1, 'titel': titel, 'beschr': beschr, 'schritte': _s})
    PAKETE.append({'id': 'pk-m8-' + kurz, 'm': 8, 'titel': 'Hausübung: ' + titel,
                   'beschr': 'Passt zum Lernpfad „' + titel + '“, im Maturaformat.', 'aufgaben': hue})
    _s = []


# ---------------------------------------------------------------- 1 Zahlen, Terme und Formeln
T('Ist 0,333… ein Bruch?', """**Einstiegsfrage:** Ist 0,333… ein Bruch? Und √2?

0,333… = [[1 | 3]], also ja. √2 = 1,41421356… hat unendlich viele Nachkommastellen ohne Periode: Das ist kein Bruch.

> | Menge | Was gehört dazu? | Beispiele |
> | ℕ natürliche Zahlen | 0, 1, 2, 3, … | 0, 7, √16 = 4 |
> | ℤ ganze Zahlen | auch die negativen | −107, −5 |
> | ℚ rationale Zahlen | alle Brüche = endliche und periodische Dezimalzahlen | [[3 | 7]], −7,15, 0,333… |
> | ℝ reelle Zahlen | auch die irrationalen Zahlen | √2, π |
> | ℂ komplexe Zahlen | auch Wurzeln aus negativen Zahlen: i² = −1 | √(−16) = 4i |
> ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ ⊂ ℂ: Jede Menge ist in der nächsten enthalten.""")

T('Term, Gleichung, Formel', """**Einstiegsfrage:** Ist 2x + 5 eine Gleichung?

Nein. Erst mit einem Gleichheitszeichen wird daraus eine: 2x + 5 = 11.

> **Variable:** Platzhalter für eine Zahl, z. B. x
> **Term:** Rechenausdruck ohne „=“, z. B. 2x + 5
> **Gleichung:** zwei Terme mit „=“, z. B. 2x + 5 = 11
> **Formel:** Gleichung mit Bedeutung, z. B. A = a · b
> **Äquivalenzumformung:** auf beiden Seiten dasselbe tun. Die Lösungsmenge bleibt gleich. Nie mit 0 multiplizieren oder durch 0 dividieren!""")

T('Terme aufstellen und deuten', """**Einstiegsfrage:** Eine Kinokarte kostet für Erwachsene 12 €, für Kinder 8 €. Was kosten e Erwachsenen- und k Kinderkarten?

Gesamtpreis: 12 · e + 8 · k

**Und was bedeutet [[12 · e + 8 · k | e + k]]?** Gesamtpreis geteilt durch die Anzahl der Karten: der durchschnittliche Preis einer Karte.

**Formeln umformen:** Das Kegelvolumen ist V = [[r² · π · h | 3]]. Nach h:
3 · V = r² · π · h, also h = [[3 · V | r² · π]]

> **Term deuten:** Was steht im Zähler, was im Nenner? Welche Einheit hat das Ergebnis?
> **Formel umformen:** Schritt für Schritt, auf beiden Seiten dasselbe. Was multipliziert ist, wird dividiert, und umgekehrt.""")

A('Kurz-Check', ['m8-ag-zahlen-2aus5', 'm8-ag-begriffe-luecke', 'm8-ag-term-aufstellen'])

T('Das Wichtigste auf einen Blick', """> ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ ⊂ ℂ
> Rational = Bruch = endliche oder periodische Dezimalzahl. Irrational: √2, π. In ℂ gilt i² = −1.
> Term (ohne „=“), Gleichung (mit „=“), Formel (Gleichung mit Bedeutung)
> Äquivalenzumformung: beide Seiten gleich behandeln, nie durch 0 dividieren

**Matura-Tipp:** Bei „Term deuten“ hilft die Frage: Was steht im Zähler, was im Nenner, und welche Einheit kommt heraus?""")

A('Matura-Check', ['m8-ag-term-deuten', 'm8-ag-zahlen-zuord', 'm8-ag-formel-umformen'])
PFAD('zahlen', 'Zahlen, Terme und Formeln',
     'Zahlenmengen von ℕ bis ℂ, Term, Gleichung, Formel, Terme aufstellen, deuten und umformen (AG 1.1, AG 1.2, AG 2.1). Etwa 45 Minuten.',
     ['m8-ag-hue-rational', 'm8-ag-hue-formel', 'm8-ag-hue-term-kosten', 'm8-ag-hue-umformung', 'm8-ag-komplex', 'm-pot-regeln'])

# ---------------------------------------------------------------- 2 Lineare Gleichungen und Ungleichungen
T('Ab wann ist Tarif A billiger?', """**Einstiegsfrage:** Tarif A kostet 10 € Grundgebühr und 0,10 € pro Minute, Tarif B 0,20 € pro Minute ohne Grundgebühr. Ab wie vielen Minuten ist A billiger?

**Gleich teuer:** 10 + 0,1 · x = 0,2 · x
10 = 0,1 · x
x = 100

**A billiger:** 10 + 0,1 · x < 0,2 · x, also x > 100. Ab mehr als 100 Minuten ist Tarif A billiger.

> **Lineare Gleichung** lösen: alle x auf eine Seite, die Zahlen auf die andere, dann durch den Faktor vor x dividieren.
> **Probe:** Lösung in die Ausgangsgleichung einsetzen. 10 + 0,1 · 100 = 20 = 0,2 · 100""")

T('Wie viele Lösungen hat eine lineare Gleichung?', """**Einstiegsfrage:** Welche Zahl löst 2x + 3 = 2x + 5?

Keine! Zieht man 2x ab, bleibt 3 = 5. Das ist falsch, egal welches x man nimmt.

| Gleichung | vereinfacht | Lösungen |
| 2x + 3 = x + 5 | x = 2 | genau eine |
| 2x + 3 = 2x + 5 | 3 = 5 (falsch) | keine |
| 2 · (x + 1) = 2x + 2 | 0 = 0 (wahr) | unendlich viele: alle x ∈ ℝ |

> Eine lineare Gleichung a · x = b hat
> genau eine Lösung, wenn a ≠ 0,
> keine Lösung, wenn a = 0 und b ≠ 0,
> unendlich viele Lösungen, wenn a = 0 und b = 0.""")

T('Ungleichungen', """**Einstiegsfrage:** Stimmt aus 2 < 5 auch −2 < −5?

Nein: −2 > −5. Multipliziert man mit einer negativen Zahl, dreht sich das Zeichen um.

**Beispiel:** −2x + 4 < 10
−2x < 6    | : (−2), Zeichen umdrehen!
x > −3

Die Lösungsmenge ist ein Intervall: (−3; ∞). Die runde Klammer heißt: −3 gehört nicht dazu. Bei ≤ oder ≥ gehört die Grenze dazu: [ ].

> **Ungleichung lösen** wie eine Gleichung, aber: Beim Multiplizieren oder Dividieren mit einer **negativen** Zahl dreht sich das Ungleichheitszeichen um.
> „höchstens“ heißt ≤, „mindestens“ heißt ≥.""")

A('Kurz-Check', ['m8-ag-gl-tarif', 'm8-ag-gl-faelle', 'm8-ag-ungl-dreh'])

T('Das Wichtigste auf einen Blick', """> | | genau eine Lösung | keine Lösung | unendlich viele |
> | a · x = b | a ≠ 0 | a = 0, b ≠ 0 | a = 0, b = 0 |
> | nach dem Vereinfachen | x = Zahl | falsche Aussage, z. B. 3 = 5 | wahre Aussage 0 = 0 |
> Ungleichung: Mal oder durch eine negative Zahl dreht das Zeichen um.

**Matura-Tipp:** Beim Aufstellen zuerst festlegen, wofür die Variable steht („b ist das Alter von Ben in Jahren“). Dann jede Angabe im Text in einen Term übersetzen.""")

A('Matura-Check', ['m8-ag-gl-aufstellen', 'm8-ag-ungl-2aus5', 'm8-ag-gl-param'])
PFAD('gleichungen', 'Lineare Gleichungen und Ungleichungen',
     'Gleichungen aufstellen und lösen, Lösungsfälle, Ungleichungen und Intervalle (AG 2.2, AG 2.4). Etwa 45 Minuten.',
     ['m8-ag-hue-intervall', 'm8-ag-hue-faelle-zuord', 'm8-ag-hue-gl-kontext', 'm-g-linear', 'm-g-schritt'])

# ---------------------------------------------------------------- 3 Funktionen und lineare Funktionen
g_kreis = {'x': 'x', 'y': 'y', 'xmin': -2.35, 'xmax': 2.35, 'ymin': -1.25, 'ymax': 1.25, 'xstep': 0.5, 'ystep': 0.5, 'xticks': [-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2], 'yticks': [-1, -0.5, 0, 0.5, 1],
           'kurven': [{'f': 'sqrt(1-x^2)', 'von': -1, 'bis': 1, 'farbe': '#1f4e9e', 'strich': ''}, {'f': '-sqrt(1-x^2)', 'von': -1, 'bis': 1, 'farbe': '#1f4e9e', 'strich': ''}, {'p': [[0.5, -1.25], [0.5, 1.25]], 'farbe': '#c0392b', 'strich': '7 5'}],
           'marken': [{'x': 0.5, 'y': 0.866, 't': '(0,5 | 0,87)', 'pos': 'r'}, {'x': 0.5, 'y': -0.866, 't': '(0,5 | −0,87)', 'pos': 'r'}],
           'unter': 'Der Kreis x² + y² = 1 ist kein Funktionsgraph: Die senkrechte Gerade x = 0,5 trifft ihn zweimal.'}
T('Ist jede Kurve ein Funktionsgraph?', """**Einstiegsfrage:** Ist der Kreis x² + y² = 1 der Graph einer Funktion?

[[Grafik 1]]

Nein. Zu x = 0,5 gehören zwei y-Werte, 0,87 und −0,87. Eine Funktion darf jedem x nur **einen** y-Wert zuordnen.

> **Funktion:** Zu jedem x aus der Definitionsmenge gibt es **genau ein** y aus der Wertemenge.
> **Test am Graphen:** Jede senkrechte Gerade trifft den Graphen höchstens einmal.
> Darstellungen: Text, Tabelle, Graph, Gleichung (Formel). In der Matura musst du zwischen ihnen wechseln können.""", [g_kreis])

g_eig = {'x': 'x', 'y': 'f(x)', 'xmin': -2, 'xmax': 6, 'ymin': -3, 'ymax': 5, 'xstep': 1, 'ystep': 1,
         'kurven': [{'name': 'f', 'f': '-0.5*x^2+2*x+2.5'}],
         'marken': [{'x': -1, 'y': 0, 't': 'Nullstelle', 'pos': 'ol'}, {'x': 5, 'y': 0, 't': 'Nullstelle', 'pos': 'or'}, {'x': 2, 'y': 4.5, 't': 'Hochpunkt (2 | 4,5)', 'pos': 'o'}, {'x': 0, 'y': 2.5, 't': '(0 | 2,5)', 'pos': 'l'}],
         'unter': 'Links vom Hochpunkt steigt f, rechts davon fällt f.'}
T('Eigenschaften am Graphen ablesen', """[[Grafik 1]]

> **Nullstelle:** f(x) = 0, der Graph schneidet die x-Achse (hier bei −1 und 5).
> **Schnitt mit der y-Achse:** f(0) (hier 2,5).
> **Monotonie:** steigend, wenn der Graph nach rechts bergauf geht (hier für x ≤ 2), sonst fallend.
> **Extremstellen:** lokales Maximum (Hochpunkt) oder Minimum (Tiefpunkt), hier Hochpunkt (2 | 4,5).

**Formeln mit mehreren Größen:** Beim Zylinder V = r² · π · h wird V 4-mal so groß, wenn r doppelt so groß wird. Denn (2r)² = 4r².""", [g_eig])

g_taxi = {'x': 'x in km', 'y': 'K in €', 'xmin': 0, 'xmax': 6, 'ymin': 0, 'ymax': 16, 'xstep': 1, 'ystep': 2,
          'kurven': [{'name': 'K', 'f': '2*x+4'}, {'p': [[2, 8], [3, 8], [3, 10]]}],
          'marken': [{'x': 0, 'y': 4, 't': 'd = 4', 'pos': 'r'}, {'x': 2.5, 'y': 8, 't': '1 km', 'pos': 'u', 'punkt': False}, {'x': 3, 'y': 9, 't': '+2 €', 'pos': 'r', 'punkt': False}],
          'unter': 'Grundgebühr 4 € (d), jeder Kilometer kostet 2 € mehr (k).'}
T('Lineare Funktionen: f(x) = k · x + d', """**Einstiegsfrage:** Eine Taxifahrt kostet 4 € Grundgebühr und 2 € pro Kilometer. Welche Funktion beschreibt den Preis?

K(x) = 2 · x + 4

[[Grafik 1]]

> **d** = f(0): Startwert, Schnitt mit der y-Achse (Grundgebühr).
> **k** = Steigung: Änderung von f, wenn x um 1 größer wird. k = [[f(x₂) − f(x₁) | x₂ − x₁]] = [[Δy | Δx]]
> f(x + 1) = f(x) + k: gleiche Änderung pro Schritt.
> **Direkt proportional:** d = 0, also f(x) = k · x. Doppeltes x, doppeltes y.""", [g_taxi])

A('Kurz-Check', ['m8-fa-funktion-2aus5', 'm8-fa-kd-ablesen', 'm8-fa-kd-deuten'])

T('Das Wichtigste auf einen Blick', """> Funktion: jedem x genau ein y (senkrechte Gerade trifft höchstens einmal)
> Nullstelle f(x) = 0, Schnitt mit der y-Achse f(0), Monotonie, Hoch- und Tiefpunkte
> | f(x) = k · x + d | k | d |
> | Bedeutung | Änderung pro Einheit von x | Startwert f(0) |
> | am Graphen | Steigung, k = [[Δy | Δx]] | Schnitt mit der y-Achse |
> Direkte Proportionalität: f(x) = k · x

**Matura-Tipp:** Lineare Tabelle: y ändert sich bei gleichen x-Schritten immer um denselben Betrag.""")

A('Matura-Check', ['m8-fa-lin-tabelle', 'm8-fa-eigenschaften', 'm8-fa-prop'])
PFAD('funktionen', 'Funktionen und lineare Funktionen',
     'Funktionsbegriff, Eigenschaften am Graphen, lineare Funktionen mit k und d, direkte Proportionalität (FA 1, FA 2). Etwa 45 Minuten.',
     ['m8-fa-hue-kd-zuord', 'm8-fa-hue-mehrere', 'm8-fa-hue-kerze', 'm-lf-graph', 'm-lf-k'])

# ---------------------------------------------------------------- 4 Lineare Gleichungssysteme
T('Was kosten Kaffee und Kuchen?', """**Einstiegsfrage:** 2 Kaffee und 1 Kuchen kosten 11 €, 1 Kaffee und 2 Kuchen kosten 13 €. Was kostet ein Kaffee?

k = Preis eines Kaffees, u = Preis eines Kuchens:
I: 2k + u = 11
II: k + 2u = 13

**Einsetzen:** Aus I: u = 11 − 2k. In II: k + 2 · (11 − 2k) = 13 → 22 − 3k = 13 → k = 3. Dann u = 11 − 6 = 5.
Ein Kaffee kostet 3 €, ein Kuchen 5 €.

> **Lösen** eines linearen Gleichungssystems mit zwei Variablen:
> **Einsetzen:** eine Gleichung nach einer Variablen auflösen und in die andere einsetzen
> **Gleichsetzen:** beide Gleichungen nach derselben Variablen auflösen und gleichsetzen
> **Addieren:** Gleichungen so vervielfachen, dass beim Addieren eine Variable wegfällt
> **Probe** in beiden Gleichungen: 2 · 3 + 5 = 11 und 3 + 2 · 5 = 13""")

g_lgs = {'x': 'x', 'y': 'y', 'xmin': -1, 'xmax': 5, 'ymin': -1, 'ymax': 6, 'xstep': 1, 'ystep': 1,
         'kurven': [{'name': 'I', 'f': 'x+1'}, {'name': 'II', 'f': '-x+5'}, {'name': 'III', 'f': 'x-1', 'von': 0}],
         'marken': [{'x': 2, 'y': 3, 't': 'S(2 | 3)', 'pos': 'o'}],
         'unter': 'I: y = x + 1 und II: y = −x + 5 schneiden einander in S(2 | 3). III: y = x − 1 ist parallel zu I: kein gemeinsamer Punkt.'}
T('Gleichungssysteme geometrisch', """[[Grafik 1]]

Jede lineare Gleichung mit x und y beschreibt eine **Gerade**. Die Lösung des Systems ist der gemeinsame Punkt.

> | Lage der Geraden | Anzahl der Lösungen | beim Rechnen |
> | schneiden einander | genau eine (Schnittpunkt) | x = …, y = … |
> | parallel und verschieden | keine | falsche Aussage, z. B. 0 = 4 |
> | ident (eine Gleichung ist ein Vielfaches der anderen) | unendlich viele | wahre Aussage 0 = 0 |""", [g_lgs])

g_tarif = {'x': 'Minuten', 'y': 'Kosten in €', 'xmin': 0, 'xmax': 200, 'ymin': 0, 'ymax': 40, 'xstep': 20, 'ystep': 5,
           'kurven': [{'name': 'A', 'f': '10+0.1*x'}, {'name': 'B', 'f': '0.2*x'}],
           'marken': [{'x': 100, 'y': 20, 't': '(100 | 20)', 'pos': 'ol'}],
           'unter': 'Links vom Schnittpunkt ist B billiger, rechts davon A.'}
T('Schnittpunkte von Funktionsgraphen', """**Einstiegsfrage:** Wann kosten die Handytarife A(x) = 10 + 0,1 · x und B(x) = 0,2 · x gleich viel?

[[Grafik 1]]

A(x) = B(x): 10 + 0,1x = 0,2x → x = 100. Einsetzen: A(100) = 20.

> **Schnittpunkt zweier Graphen:** f(x) = g(x) setzen und nach x lösen, dann y = f(x) berechnen.
> **Im Kontext deuten:** Bei 100 Minuten kosten beide Tarife 20 €. Darüber ist A billiger.""", [g_tarif])

A('Kurz-Check', ['m8-ag-lgs-loesen', 'm8-ag-lgs-faelle', 'm8-fa-schnitt-ablesen'])

T('Das Wichtigste auf einen Blick', """> Lösen: Einsetzen, Gleichsetzen oder Addieren, dann Probe
> Lösung = Schnittpunkt der beiden Geraden
> schneiden: eine Lösung | parallel: keine | ident: unendlich viele
> Schnittpunkt von f und g: f(x) = g(x)

**Matura-Tipp:** Keine Lösung erkennt man schnell: Die linken Seiten sind Vielfache voneinander, die rechten Seiten nicht im selben Verhältnis.""")

A('Matura-Check', ['m8-ag-lgs-aufstellen', 'm8-ag-lgs-param', 'm8-fa-schnitt-deuten'])
PFAD('lgs', 'Lineare Gleichungssysteme',
     'Gleichungssysteme in zwei Variablen aufstellen und lösen, Lösungsfälle geometrisch, Schnittpunkte von Funktionsgraphen (AG 2.5, FA 1.6). Etwa 45 Minuten.',
     ['m8-ag-hue-lgs-kontext', 'm8-ag-hue-lgs-geo', 'm8-ag-hue-lgs-zuord', 'm8-fa-hue-schnitt-rechnen'])

# ---------------------------------------------------------------- 5 Quadratische Gleichungen und Funktionen
g_wurf = {'x': 't in s', 'y': 'h in m', 'xmin': 0, 'xmax': 4.5, 'ymin': 0, 'ymax': 25, 'xstep': 0.5, 'ystep': 5,
          'kurven': [{'name': 'h', 'f': '-5*x^2+20*x', 'von': 0, 'bis': 4, 'at': 40}],
          'marken': [{'x': 2, 'y': 20, 't': 'höchster Punkt (2 | 20)', 'pos': 'o'}, {'x': 4, 'y': 0, 't': 'Landung nach 4 s', 'pos': 'ol'}],
          'unter': 'h(t) = −5t² + 20t: eine nach unten offene Parabel.'}
T('Wann landet der Ball?', """**Einstiegsfrage:** Ein Ball wird senkrecht nach oben geworfen: h(t) = −5t² + 20t (h in m, t in s). Wann ist er wieder am Boden?

[[Grafik 1]]

Am Boden ist h(t) = 0:
−5t² + 20t = 0
−5t · (t − 4) = 0
t = 0 (Abwurf) oder t = 4 (Landung)

> **Produkt-Null-Satz:** Ein Produkt ist 0, wenn mindestens ein Faktor 0 ist.
> Fehlt die Zahl ohne x, kann man immer x herausheben.""", [g_wurf])

T('Die Lösungsformel', """**Einstiegsfrage:** Wie löst man x² − 6x + 8 = 0?

Kleine Lösungsformel mit p = −6 und q = 8:
x = 3 ± √(9 − 8) = 3 ± 1, also x₁ = 2 und x₂ = 4

> **Kleine Lösungsformel** für x² + p · x + q = 0:
> x = −[[p | 2]] ± √(([[p | 2]])² − q)
> **Große Lösungsformel** für a · x² + b · x + c = 0:
> x = [[−b ± √(b² − 4ac) | 2a]]
> **Diskriminante** D (der Term unter der Wurzel): D > 0 zwei Lösungen, D = 0 genau eine, D < 0 keine reelle Lösung.""")

g_par = {'x': 'x', 'y': 'f(x)', 'xmin': -1, 'xmax': 5, 'ymin': -2, 'ymax': 6, 'xstep': 1, 'ystep': 1,
         'kurven': [{'name': 'f', 'f': 'x^2-4*x+3', 'von': -0.645, 'bis': 4.645, 'at': 191}, {'name': 'g', 'f': 'x^2-4*x+4', 'von': -0.449, 'bis': 4.449, 'at': 182}, {'name': 'h', 'f': 'x^2-4*x+5', 'von': -0.236, 'bis': 4.236, 'at': 172}],
         'unter': 'f hat zwei Nullstellen (1 und 3), g genau eine (2), h keine. Das entspricht D > 0, D = 0 und D < 0.'}
T('Quadratische Funktionen', """**Quadratische Funktion:** f(x) = a · x² + b · x + c. Ihr Graph ist eine **Parabel**.

[[Grafik 1]]

> a > 0: nach oben offen, a < 0: nach unten offen. Je größer |a|, desto schmaler.
> c = f(0): Schnitt mit der y-Achse.
> Nullstellen = Lösungen von f(x) = 0: zwei, eine oder keine (Diskriminante).
> **Scheitelform:** f(x) = a · (x − xₛ)² + yₛ mit Scheitel S(xₛ | yₛ).
> **Produktform:** f(x) = a · (x − x₁) · (x − x₂) mit den Nullstellen x₁ und x₂.""", [g_par])

A('Kurz-Check', ['m8-ag-qg-produkt', 'm8-ag-qg-diskr', 'm8-fa-qf-zuord'])

T('Das Wichtigste auf einen Blick', """> Produkt-Null-Satz: x · (x − 4) = 0 → x = 0 oder x = 4
> x² + px + q = 0: x = −[[p | 2]] ± √(([[p | 2]])² − q)
> D > 0: zwei, D = 0: eine, D < 0: keine reelle Lösung
> Parabel: a > 0 nach oben offen, c = f(0), Scheitelform a · (x − xₛ)² + yₛ

**Matura-Tipp:** Gleichung zum Graphen finden: Öffnung (Vorzeichen von a), Schnitt mit der y-Achse (c) und Nullstellen prüfen. Meist bleibt nur eine Antwort übrig.""")

A('Matura-Check', ['m8-ag-qg-faelle-2aus5', 'm8-fa-qf-graph', 'm8-fa-qf-wurf'])
PFAD('quadratisch', 'Quadratische Gleichungen und Funktionen',
     'Produkt-Null-Satz, Lösungsformel, Lösungsfälle, Parabeln mit Scheitel- und Produktform (AG 2.3, FA 4). Etwa 45 Minuten.',
     ['m8-ag-hue-qg-text', 'm8-fa-hue-qf-2aus5', 'm-qg-loesen', 'm-qg-diskr', 'm-qf-luecke'])

# ---------------------------------------------------------------- 6 Potenz- und Polynomfunktionen
g_pot = {'x': 'x', 'y': 'f(x)', 'xmin': -2, 'xmax': 3, 'ymin': -3, 'ymax': 5, 'xstep': 1, 'ystep': 1,
         'kurven': [{'name': 'x²', 'f': 'x^2', 'bis': 2.236}, {'name': 'x³', 'f': 'x^3', 'von': -1.442, 'bis': 1.709}, {'name': '1/x', 'f': '1/x', 'von': 0.2, 'bis': 3}, {'name': '√x', 'f': 'sqrt(x)', 'von': 0, 'bis': 3}],
         'unter': 'Potenzfunktionen: x² (Parabel), x³, [[1 | x]] (Hyperbel, nur für x > 0 gezeichnet) und √x = x hoch [[1 | 2]].'}
T('Doppelte Kante, wie viel mehr Volumen?', """**Einstiegsfrage:** Ein Würfel bekommt die doppelte Kantenlänge. Wie viel mehr Volumen hat er?

V = a³, also (2a)³ = 8 · a³: das 8-Fache.

[[Grafik 1]]

> **Potenzfunktion:** f(x) = a · xᶻ
> z = 2: Parabel, z = 3: kubische Funktion, z = −1: Hyperbel f(x) = [[a | x]], z = [[1 | 2]]: Wurzelfunktion
> Wird x mit c multipliziert, wird f(x) mit cᶻ multipliziert: doppelte Kante, (2)³ = 8-faches Volumen.""", [g_pot])

T('Indirekte Proportionalität', """**Einstiegsfrage:** Eine Person malt eine Wohnung in 12 Stunden aus. Wie lange brauchen 3 Personen?

Dreimal so viele Personen, ein Drittel der Zeit: 12 : 3 = 4 Stunden.

| Personen x | 1 | 2 | 3 | 4 | 6 |
| Stunden t(x) | 12 | 6 | 4 | 3 | 2 |

> **Indirekt proportional:** f(x) = [[a | x]] = a · x⁻¹
> x · f(x) = a ist immer gleich (hier 12).
> Doppeltes x, halber Funktionswert. Der Graph ist eine Hyperbel.""")

g_poly = {'x': 'x', 'y': 'f(x)', 'xmin': -3, 'xmax': 3, 'ymin': -4, 'ymax': 4, 'xstep': 1, 'ystep': 1,
          'kurven': [{'name': 'f', 'f': '0.5*x^3-2*x', 'von': -2.65, 'bis': 2.65}],
          'marken': [{'x': -2, 'y': 0, 't': '−2', 'pos': 'ul'}, {'x': 0, 'y': 0, 't': '0', 'pos': 'ur'}, {'x': 2, 'y': 0, 't': '2', 'pos': 'ul'}],
          'unter': 'f(x) = 0,5 · x · (x − 2) · (x + 2): Grad 3, drei Nullstellen, zwei Extremstellen, eine Wendestelle.'}
T('Polynomfunktionen', """**Polynomfunktion** vom Grad n: f(x) = aₙ · xⁿ + … + a₁ · x + a₀

[[Grafik 1]]

> Eine Polynomfunktion vom Grad n hat höchstens
> n Nullstellen, n − 1 Extremstellen und n − 2 Wendestellen.
> Grad ungerade (z. B. 3): mindestens eine Nullstelle, der Graph geht von unten nach oben (oder umgekehrt).
> **Produktform** zeigt die Nullstellen: x · (x − 2) · (x + 2) = 0 → x = 0, 2, −2.""", [g_poly])

A('Kurz-Check', ['m8-fa-pot-zuord', 'm8-fa-ip-arbeit', 'm8-fa-poly-grad'])

T('Das Wichtigste auf einen Blick', """> | Funktion | Beispiel | Eigenschaft |
> | Potenzfunktion | a · xᶻ | x mal c → f(x) mal cᶻ |
> | indirekt proportional | [[a | x]] | x · f(x) = a, Hyperbel |
> | Polynom Grad n | 0,5x³ − 2x | höchstens n Nullstellen, n − 1 Extrem-, n − 2 Wendestellen |

**Matura-Tipp:** Bei „Grad mindestens“ Nullstellen und Extremstellen zählen: 3 Nullstellen brauchen mindestens Grad 3.""")

A('Matura-Check', ['m8-fa-poly-2aus5', 'm8-fa-pot-param', 'm8-fa-ip-erkennen'])
PFAD('polynome', 'Potenz- und Polynomfunktionen',
     'Potenzfunktionen, indirekte Proportionalität, Polynomfunktionen mit Grad, Nullstellen, Extrem- und Wendestellen (FA 3, FA 4). Etwa 45 Minuten.',
     ['m8-fa-hue-poly-graph', 'm8-fa-hue-wuerfel', 'm8-fa-hue-poly-nullst', 'm-ip-arbeiter', 'm-ip-graph'])

# ---------------------------------------------------------------- 7 Exponentialfunktionen
T('100 € mehr oder 5 % mehr?', """**Einstiegsfrage:** Dein Guthaben von 1000 € wächst jedes Jahr. Angebot 1: um 100 € pro Jahr. Angebot 2: um 10 % pro Jahr. Was ist besser?

| Jahr | 0 | 1 | 2 | 3 | 10 |
| +100 € (linear) | 1000 | 1100 | 1200 | 1300 | 2000 |
| +10 % (exponentiell) | 1000 | 1100 | 1210 | 1331 | 2594 |

Am Anfang gleich, auf Dauer wächst die Exponentialfunktion viel schneller.

> **Linear:** pro Schritt **gleicher Betrag** dazu: f(x + 1) = f(x) + k
> **Exponentiell:** pro Schritt **gleicher Faktor**: f(x + 1) = b · f(x)
> f(t) = a · bᵗ mit a = f(0) (Startwert). Zunahme um p: b = 1 + p. Abnahme um p: b = 1 − p.""")

g_exp = {'x': 't', 'y': 'f(t)', 'xmin': 0, 'xmax': 8, 'ymin': 0, 'ymax': 400, 'xstep': 1, 'ystep': 50,
         'kurven': [{'name': '100 · 1,2ᵗ', 'f': '100*1.2^x', 'bis': 7.6}, {'name': '100 · 0,8ᵗ', 'f': '100*0.8^x'}],
         'unter': 'b = 1,2: Wachstum um 20 % pro Schritt. b = 0,8: Abnahme um 20 % pro Schritt. Beide starten bei a = 100.'}
T('Die Parameter a und b', """[[Grafik 1]]

> a = f(0): Startwert, Schnitt mit der y-Achse.
> b > 1: Wachstum, 0 < b < 1: Abnahme.
> Eine Exponentialfunktion hat keine Nullstelle: bᵗ ist immer positiv.
> **e-Form:** f(t) = a · e^(λ · t). λ > 0: Wachstum, λ < 0: Abnahme. Es gilt (eˣ)′ = eˣ.

**Beispiel:** N(t) = 2000 · 0,9ᵗ (Wildbienen, t in Jahren): Start mit 2000, jedes Jahr bleiben 90 %, es gehen also 10 % verloren.""", [g_exp])

T('Halbwertszeit und Verdoppelungszeit', """**Einstiegsfrage:** Von einem Medikament wird in 4 Stunden die Hälfte abgebaut. Wie viel ist nach 12 Stunden noch da?

12 Stunden sind 3 Halbwertszeiten: [[1 | 2]] · [[1 | 2]] · [[1 | 2]] = [[1 | 8]] der Anfangsmenge.

> **Halbwertszeit T:** Zeit, in der sich die Menge halbiert. Sie hängt nicht vom Startzeitpunkt ab.
> **Verdoppelungszeit:** Zeit, in der sich die Menge verdoppelt.
> Berechnen aus f(t) = a · bᵗ: bᵀ = [[1 | 2]] bzw. bᵀ = 2, also T = [[ln(0,5) | ln(b)]] bzw. T = [[ln(2) | ln(b)]]

Das Zerfallsgesetz der Radioaktivität ist genau so eine Exponentialfunktion.""")

A('Kurz-Check', ['m8-fa-exp-erkennen', 'm8-fa-exp-faktor', 'm8-fa-exp-halbwert'])

T('Das Wichtigste auf einen Blick', """> f(t) = a · bᵗ: a = Startwert, b = Faktor pro Schritt
> +p %: b = 1 + p, −p %: b = 1 − p (z. B. −20 % → b = 0,8)
> f(t + 1) = b · f(t): gleicher Faktor statt gleicher Betrag
> Halbwertszeit: bᵀ = 0,5. Verdoppelungszeit: bᵀ = 2

**Matura-Tipp:** Text mit „%“ pro Zeiteinheit oder „halbiert sich alle …“: exponentiell. Text mit „um … Liter pro Stunde“: linear.""")

A('Matura-Check', ['m8-fa-exp-param', 'm8-fa-exp-eig-2aus5', 'm8-fa-exp-verdopplung'])
PFAD('exponential', 'Exponentialfunktionen, Wachstum und Zerfall',
     'Linear oder exponentiell, Parameter a und b, e-Form, Halbwerts- und Verdoppelungszeit (FA 5). Etwa 45 Minuten.',
     ['m8-fa-hue-exp-bakterien', 'm8-fa-hue-exp-relativ', 'm8-fa-hue-exp-t2', 'm-exp-zins', 'm-exp-graph'])

# ---------------------------------------------------------------- 8 Vektoren und Geraden
T('Was kostet die Bestellung?', """**Einstiegsfrage:** Ein Café bestellt 20 kg Kaffee, 30 kg Zucker und 10 kg Kakao. Die Preise pro kg sind 12 €, 1 € und 8 €. Was kostet alles zusammen?

Stückzahlen und Preise als Vektoren:
M = (20, 30, 10) und P = (12, 1, 8)
M · P = 20 · 12 + 30 · 1 + 10 · 8 = 240 + 30 + 80 = 350 €

> **Vektor:** Liste von Zahlen, z. B. (20, 30, 10). Gerechnet wird Koordinate für Koordinate.
> **Addition:** (a₁, a₂) + (b₁, b₂) = (a₁ + b₁, a₂ + b₂)
> **Vielfaches:** 2 · (3, 1) = (6, 2), gleiche Richtung, doppelte Länge
> **Skalarprodukt:** a · b = a₁ · b₁ + a₂ · b₂ + … Das Ergebnis ist eine **Zahl**, kein Vektor.""")

g_vek = {'x': 'x', 'y': 'y', 'xmin': -2, 'xmax': 8.35, 'ymin': -1, 'ymax': 4.5, 'xstep': 1, 'ystep': 1, 'xticks': [-2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8],
         'kurven': [{'p': [[1, 1], [4, 3]], 'farbe': '#1f4e9e', 'strich': ''}, {'p': [[3.6, 2.97], [4, 3], [3.82, 2.64]], 'farbe': '#1f4e9e', 'strich': ''},
                    {'p': [[1, 1], [-1, 4]], 'farbe': '#c0392b', 'strich': '7 5'}],
         'marken': [{'x': 1, 'y': 1, 't': 'A(1 | 1)', 'pos': 'ur'}, {'x': 4, 'y': 3, 't': 'B(4 | 3)', 'pos': 'r'}, {'x': 2.5, 'y': 2, 't': 'AB = (3, 2)', 'pos': 'ol', 'punkt': False},
                    {'x': -0.2, 'y': 2.8, 't': '(−2, 3)', 'pos': 'r', 'punkt': False}],
         'unter': 'Der Vektor AB = B − A = (3, 2). Rot gestrichelt: der Normalvektor (−2, 3).'}
T('Vom Punkt zum Vektor', """[[Grafik 1]]

**Einstiegsfrage:** Wie kommt man von A(1 | 1) nach B(4 | 3)?

3 nach rechts, 2 nach oben: AB = B − A = (4 − 1, 3 − 1) = (3, 2)

> **Vektor zwischen zwei Punkten:** AB = B − A („Spitze minus Schaft“)
> **Länge (Betrag):** |AB| = √(3² + 2²) = √13 ≈ 3,61
> **Mittelpunkt** der Strecke AB: M = [[1 | 2]] · (A + B)
> **Normal** stehen zwei Vektoren, wenn a · b = 0. In ℝ²: (a₁, a₂) normal ist (−a₂, a₁). Zu (3, 2) also (−2, 3).""", [g_vek])

g_ger = {'x': 'x', 'y': 'y', 'xmin': -1, 'xmax': 7, 'ymin': -1, 'ymax': 5, 'xstep': 1, 'ystep': 1,
         'kurven': [{'name': 'g', 'f': '0.5*x+1.5'}],
         'marken': [{'x': 1, 'y': 2, 't': 't = 0', 'pos': 'ul'}, {'x': 3, 'y': 3, 't': 't = 1', 'pos': 'ul'}, {'x': 5, 'y': 4, 't': 't = 2', 'pos': 'ul'}],
         'unter': 'g: X = (1, 2) + t · (2, 1). Jeder Wert von t liefert einen Punkt der Geraden.'}
T('Geraden', """[[Grafik 1]]

> **Parameterform:** X = P + t · g mit Punkt P und Richtungsvektor g. Geht in ℝ² und in ℝ³.
> **Normalvektorform** (nur in ℝ²): n · X = n · P. Mit n = (a, b) heißt das a · x + b · y = c.
> Beispiel: n = (−1, 2) steht normal auf (2, 1). Mit P(1 | 2): −x + 2y = 3
> **Lage zweier Geraden:** Richtungsvektoren parallel? Dann parallel oder ident (liegt ein Punkt der einen auf der anderen?). Sonst schneiden sie einander, in ℝ³ können sie auch **windschief** sein.""", [g_ger])

A('Kurz-Check', ['m8-ag-vek-skalar', 'm8-ag-vek-normal', 'm-vek-ab'])

T('Das Wichtigste auf einen Blick', """> | Rechnung | Ergebnis | Bedeutung |
> | B − A | Vektor | von A nach B |
> | √(v₁² + v₂²) | Zahl | Länge des Vektors |
> | [[1 | 2]] · (A + B) | Punkt | Mittelpunkt von AB |
> | a · b = 0 | | a und b stehen normal |
> | X = P + t · g | Gerade | Parameterform |

**Matura-Tipp:** Bei Vektoren im Kontext (Stückzahlen, Preise) immer fragen: Was steht in den Koordinaten? Das Skalarprodukt aus Mengen und Preisen ist der Gesamtpreis.""")

A('Matura-Check', ['m8-ag-vek-deuten', 'm8-ag-ger-lage', 'm8-ag-ger-punkt'])
PFAD('vektoren', 'Vektoren und Geraden',
     'Rechnen mit Vektoren im Kontext, Skalarprodukt, Länge, Normalvektor, Geraden in Parameter- und Normalvektorform (AG 3). Etwa 45 Minuten.',
     ['m8-ag-hue-vek-zuord', 'm8-ag-hue-vek-laenge', 'm8-ag-hue-ger-normalform', 'm-vek-betrag', 'm-ger-param', 'm-3d-windschief'])

# ---------------------------------------------------------------- 9 Trigonometrie und Sinusfunktion
T('Wie steil ist die Rampe?', """**Einstiegsfrage:** Eine Rollstuhlrampe überwindet 1 m Höhe auf 12 m waagrechter Länge. Wie groß ist der Steigungswinkel?

tan α = [[Gegenkathete | Ankathete]] = [[1 | 12]], also α ≈ 4,8°

> Im rechtwinkeligen Dreieck gilt für den Winkel α:
> sin α = [[Gegenkathete | Hypotenuse]]
> cos α = [[Ankathete | Hypotenuse]]
> tan α = [[Gegenkathete | Ankathete]]
> Winkel aus dem Seitenverhältnis: mit sin⁻¹, cos⁻¹ oder tan⁻¹ am Taschenrechner (auf Grad stellen!).""")

g_ek = {'x': 'x', 'y': 'y', 'xmin': -2.26, 'xmax': 2.26, 'ymin': -1.2, 'ymax': 1.2, 'xstep': 0.5, 'ystep': 0.5, 'xticks': [-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2], 'yticks': [-1, -0.5, 0, 0.5, 1],
        'kurven': [{'f': 'sqrt(1-x^2)', 'von': -1, 'bis': 1, 'farbe': '#888', 'strich': ''}, {'f': '-sqrt(1-x^2)', 'von': -1, 'bis': 1, 'farbe': '#888', 'strich': ''},
                   {'p': [[0, 0], [0.866, 0.5]], 'farbe': '#1f4e9e', 'strich': ''}, {'p': [[0, 0], [-0.866, 0.5]], 'farbe': '#c0392b', 'strich': ''},
                   {'p': [[-0.866, 0.5], [0.866, 0.5]], 'farbe': '#555', 'strich': '3 4'}],
        'marken': [{'x': 0.866, 'y': 0.5, 't': '30°: (0,87 | 0,5)', 'pos': 'or'}, {'x': -0.866, 'y': 0.5, 't': '150°: (−0,87 | 0,5)', 'pos': 'ol'}],
        'unter': 'Gleiche Höhe: sin(150°) = sin(30°). Gespiegelte x-Koordinate: cos(150°) = −cos(30°).'}
T('Der Einheitskreis', """[[Grafik 1]]

**Einstiegsfrage:** Was ist sin(150°)? Im rechtwinkeligen Dreieck gibt es keinen Winkel von 150°.

Am **Einheitskreis** (Radius 1) gehört zu jedem Winkel ein Punkt P. Seine Koordinaten sind der Cosinus und der Sinus.

> P = (cos α | sin α): **cos** ist die x-Koordinate, **sin** die y-Koordinate.
> sin(180° − α) = sin α und cos(180° − α) = −cos α
> Vorzeichen: im 1. Quadranten beide positiv, im 2. Quadranten cos negativ, im 3. beide negativ, im 4. sin negativ.
> **Bogenmaß:** 180° = π, 90° = [[π | 2]], 360° = 2π""", [g_ek])

g_sin = {'x': 'x', 'y': 'f(x)', 'xmin': 0, 'xmax': 6.2832, 'ymin': -2.5, 'ymax': 2.5, 'xstep': 1, 'ystep': 1,
         'xticks': [0, 1.5708, 3.1416, 4.7124, 6.2832], 'xlab': ['0', 'π/2', 'π', '3π/2', '2π'],
         'kurven': [{'name': 'sin(x)', 'f': 'sin(x)', 'at': 60}, {'name': '2 · sin(x)', 'f': '2*sin(x)', 'at': 50}, {'name': 'sin(2x)', 'f': 'sin(2*x)', 'at': 130}],
         'unter': 'a = 2 macht den Graphen doppelt so hoch, b = 2 halbiert die Periode.'}
T('Die Sinusfunktion', """[[Grafik 1]]

> **f(x) = a · sin(b · x)**
> a = **Amplitude**: größter Funktionswert, der Graph geht von −a bis a.
> b bestimmt die **Periode**: p = [[2π | b]]. Größeres b, kürzere Periode, mehr Wellen.
> cos(x) = sin(x + [[π | 2]]): Der Cosinus ist der verschobene Sinus.
> Ableitungen: [sin(x)]′ = cos(x) und [cos(x)]′ = −sin(x)""", [g_sin])

A('Kurz-Check', ['m8-ag-trig-rampe', 'm8-ag-trig-dreieck', 'm8-ag-ek-vorzeichen'])

T('Das Wichtigste auf einen Blick', """> sin = [[GK | H]], cos = [[AK | H]], tan = [[GK | AK]]
> Einheitskreis: P = (cos α | sin α), sin(180° − α) = sin α, cos(180° − α) = −cos α
> a · sin(b · x): Amplitude a, Periode [[2π | b]]
> [sin(x)]′ = cos(x), [cos(x)]′ = −sin(x)

**Matura-Tipp:** a und b aus dem Graphen: a ist der höchste Wert. Für b die Länge einer ganzen Welle ablesen (Periode p), dann b = [[2π | p]].""")

A('Matura-Check', ['m8-fa-sin-param', 'm8-fa-sin-zuord', 'm-ek-x'])
PFAD('trigonometrie', 'Trigonometrie und Sinusfunktion',
     'Winkelfunktionen im rechtwinkeligen Dreieck, Einheitskreis, Sinusfunktion mit Amplitude und Periode, Ableitungen (AG 4, FA 6). Etwa 45 Minuten.',
     ['m8-fa-hue-sin-ableitung', 'm8-fa-hue-sin-periode', 'm8-ag-hue-trig-baum', 'm-trig-sin', 'm-trig-tan', 'm-wf-werte'])

# ---------------------------------------------------------------- 10 Änderungsraten und Ableitung
T('Wie schnell wächst die Stadt?', """**Einstiegsfrage:** Eine Stadt hatte 2020 genau 20 000 Einwohner:innen, 2025 waren es 23 000. Wie stark ist sie gewachsen?

Das kann man auf drei Arten sagen:

> | Änderungsmaß | Formel | Beispiel |
> | absolute Änderung | f(b) − f(a) | 23 000 − 20 000 = 3 000 Personen |
> | relative Änderung | [[f(b) − f(a) | f(a)]] | [[3 000 | 20 000]] = 0,15 = 15 % |
> | mittlere Änderungsrate (Differenzenquotient) | [[f(b) − f(a) | b − a]] | [[3 000 | 5]] = 600 Personen pro Jahr |
> | momentane Änderungsrate (Differentialquotient) | f′(x) | Zuwachs pro Jahr genau im Jahr x |""")

g_sek = {'x': 'x', 'y': 'f(x)', 'xmin': 0, 'xmax': 4, 'ymin': -1, 'ymax': 7, 'xstep': 1, 'ystep': 1,
         'kurven': [{'name': 'f', 'f': '0.5*x^2', 'bis': 3.74}, {'f': '2*x-1.5', 'von': 0.5, 'bis': 3.8}, {'f': '2*x-2', 'von': 0.8, 'bis': 4}],
         'marken': [{'x': 1, 'y': 0.5, 't': 'f(1) = 0,5', 'pos': 'r'}, {'x': 3, 'y': 4.5, 't': 'f(3) = 4,5', 'pos': 'l'}, {'x': 2, 'y': 2, 't': 'f′(2) = 2', 'pos': 'r'}],
         'unter': 'Blau: f(x) = 0,5x². Rot gestrichelt: die Sekante durch x = 1 und x = 3 mit der Steigung [[4,5 − 0,5 | 3 − 1]] = 2. Grün gepunktet: die Tangente bei x = 2, ebenfalls mit Steigung 2.'}
T('Sekante und Tangente', """[[Grafik 1]]

> **Differenzenquotient** [[f(b) − f(a) | b − a]] = Steigung der **Sekante** = mittlere Änderungsrate in [a; b]
> **Differentialquotient** f′(x) = [[lim h → 0]] [[f(x + h) − f(x) | h]] = Steigung der **Tangente** = momentane Änderungsrate
> Im Kontext: s(t) ist der Weg, dann ist s′(t) = v(t) die Geschwindigkeit und v′(t) = a(t) die Beschleunigung.
> Einheit der Änderungsrate: Einheit von f pro Einheit von x (z. B. Personen pro Jahr, m/s).""", [g_sek])

T('Ableitungsregeln', """**Einstiegsfrage:** Was ist die Ableitung von f(x) = 2x³ − 5x + 7?

f′(x) = 6x² − 5. Die 7 fällt weg, sie ändert nichts an der Steigung.

> | Funktion | Ableitung |
> | xⁿ | n · xⁿ⁻¹ |
> | k · f(x) | k · f′(x) |
> | f(x) ± g(x) | f′(x) ± g′(x) |
> | Zahl k | 0 |
> | eˣ | eˣ |
> | sin(x) | cos(x) |
> | cos(x) | −sin(x) |
> | f(k · x) | k · f′(k · x) |

Alle Regeln stehen in der Formelsammlung. Üben musst du, sie sicher anzuwenden.""")

A('Kurz-Check', ['m6-ae-luecke', 'm6-d-mittlere', 'm8-an-abl-2aus5'])

T('Das Wichtigste auf einen Blick', """> absolute Änderung f(b) − f(a), relative Änderung [[f(b) − f(a) | f(a)]]
> mittlere Änderungsrate [[f(b) − f(a) | b − a]] = Sekantensteigung
> momentane Änderungsrate f′(x) = Tangentensteigung
> Weg s, Geschwindigkeit s′ = v, Beschleunigung v′ = a

**Matura-Tipp:** Bei „Deute im Kontext“ immer mit Einheit antworten: „f′(3) = 600 heißt: Im Jahr 3 wächst die Stadt momentan um 600 Personen pro Jahr.“""")

A('Matura-Check', ['m6-d-deuten', 'm6-ae-zuord', 'm8-an-kette'])
PFAD('ableitung', 'Änderungsraten und Ableitung',
     'Absolute, relative, mittlere und momentane Änderung, Sekante und Tangente, Ableitungsregeln (AN 1, AN 2). Etwa 45 Minuten.',
     ['m6-ae-2aus5', 'm6-d-potenz', 'm6-ar-st-2aus5', 'm6-d-zuord', 'm6-w-deuten', 'm6-ae-bevoelkerung'])

# ---------------------------------------------------------------- 11 Kurvendiskussion
T('Wo ist der Gipfel?', """**Einstiegsfrage:** Woran erkennt man am Höhenprofil eines Wanderwegs, wo der Gipfel ist?

Vor dem Gipfel geht es bergauf, danach bergab. Genau am Gipfel ist der Weg kurz waagrecht.

> **f′ zeigt die Monotonie:** f′(x) > 0: f steigt. f′(x) < 0: f fällt.
> **Extremstelle:** f′(x) = 0 und f′ wechselt das Vorzeichen. Von + nach −: Maximum, von − nach +: Minimum.
> **f″ zeigt die Krümmung:** f″(x) > 0: linksgekrümmt (positiv gekrümmt). f″(x) < 0: rechtsgekrümmt (negativ gekrümmt).
> **Wendestelle:** f″(x) = 0 und f″ wechselt das Vorzeichen. Dort ändert sich die Krümmung.""")

g_kd = {'x': 'x', 'y': 'y', 'xmin': -2.5, 'xmax': 2.5, 'ymin': -4, 'ymax': 6, 'xstep': 0.5, 'ystep': 1,
        'kurven': [{'name': 'f', 'f': 'x^3-3*x', 'von': -2.19, 'bis': 2.35, 'at': 190}, {'name': 'f′', 'f': '3*x^2-3', 'von': -1.73, 'bis': 1.73, 'at': 185}],
        'marken': [{'x': -1, 'y': 2, 't': 'H(−1 | 2)', 'pos': 'o'}, {'x': 1, 'y': -2, 't': 'T(1 | −2)', 'pos': 'u'}, {'x': -1, 'y': 0, 't': '', 'pos': 'o'}, {'x': 1, 'y': 0, 't': '', 'pos': 'o'}],
        'unter': 'f(x) = x³ − 3x und f′(x) = 3x² − 3. Wo f′ die x-Achse schneidet, hat f Hoch- und Tiefpunkt.'}
T('f und f′ im Vergleich', """[[Grafik 1]]

> **Nullstellen von f′** sind die möglichen Extremstellen von f (hier x = −1 und x = 1).
> **Wo f′ über der x-Achse liegt**, steigt f. Wo f′ darunter liegt, fällt f.
> **Extremstellen von f′** sind Wendestellen von f (hier x = 0).
> Dasselbe gilt für F und f, wenn F eine Stammfunktion von f ist: F′ = f.""", [g_kd])

T('Eigenschaften in Gleichungen übersetzen', """**Einstiegsfrage:** Gesucht ist eine Polynomfunktion f vom Grad 3. Wie viele Angaben braucht man?

f(x) = ax³ + bx² + cx + d hat **4 Unbekannte**, man braucht also 4 Gleichungen.

| Angabe im Text | Gleichung |
| Der Graph geht durch P(1 | 3). | f(1) = 3 |
| Der Graph schneidet die y-Achse bei 2. | f(0) = 2 |
| Bei x = 2 liegt ein Extrempunkt. | f′(2) = 0 |
| Bei x = 0 liegt ein Wendepunkt. | f″(0) = 0 |
| Die Tangente bei x = 1 hat die Steigung 4. | f′(1) = 4 |

> Polynom vom Grad n: n + 1 Koeffizienten, also n + 1 Bedingungen.
> Jede Angabe im Text wird zu **einer** Gleichung mit f, f′ oder f″.""")

A('Kurz-Check', ['m6-d-hochpunkt', 'm6-d-kruemmung', 'm8-an-mono-luecke'])

T('Das Wichtigste auf einen Blick', """> | | > 0 | = 0 mit Vorzeichenwechsel | < 0 |
> | f′ | f steigt | Extremstelle von f | f fällt |
> | f″ | linksgekrümmt | Wendestelle von f | rechtsgekrümmt |
> Punkt auf dem Graphen: f(x) = y. Extremum: f′ = 0. Wendepunkt: f″ = 0.

**Matura-Tipp:** Beim Graphen von f′ nicht nach Hoch- und Tiefpunkten suchen, sondern nach Nullstellen und Vorzeichen. Sie sagen, was f tut.""")

A('Matura-Check', ['m8-an-bed-zuord', 'm8-an-stamm-graph', 'm6-d-fstrich-graph'])
PFAD('kurvendiskussion', 'Kurvendiskussion',
     'Monotonie, Extremstellen, Krümmung und Wendestellen mit f′ und f″, Graphen von f und f′, Eigenschaften in Gleichungen übersetzen (AN 3). Etwa 45 Minuten.',
     ['m8-an-hue-wende', 'm8-an-hue-fstrich-tab', 'm-d-graph', 'm6-d-tangente', 'm6-w-gewinnmax', 'm6-t2-rad'])

# ---------------------------------------------------------------- 12 Integral
g_vt = {'x': 't in s', 'y': 'v in m/s', 'xmin': 0, 'xmax': 6, 'ymin': 0, 'ymax': 12, 'xstep': 1, 'ystep': 2,
        'kurven': [{'name': 'v', 'f': '2*x', 'von': 0, 'bis': 5}, {'p': [[5, 0], [5, 10]], 'farbe': '#1f4e9e', 'strich': '3 4'}],
        'marken': [{'x': 5, 'y': 10, 't': '(5 | 10)', 'pos': 'l'}, {'x': 3.4, 'y': 2.5, 't': 'Fläche = 25 m', 'pos': 'o', 'punkt': False}],
        'unter': 'v(t) = 2t. Die Fläche unter dem Graphen ist ein Dreieck: [[5 · 10 | 2]] = 25. Das Auto fährt in 5 s also 25 m.'}
T('Wie weit fährt das Auto?', """[[Grafik 1]]

**Einstiegsfrage:** Ein Auto fährt 10 s lang mit 20 m/s. Wie weit kommt es? 20 · 10 = 200 m. Das ist die Rechtecksfläche unter dem v-t-Graphen.

Und wenn die Geschwindigkeit nicht konstant ist? Dann ist der Weg immer noch die **Fläche unter dem Graphen**.

> **Bestimmtes Integral** ∫ₐᵇ f(x) dx: Grenzwert der Summe vieler schmaler Rechtecke f(xᵢ) · Δx
> **Im Kontext:** Integral einer Änderungsrate = Gesamtänderung im Intervall
> ∫ v(t) dt = Weg, ∫ Zuflussrate dt = zugeflossene Menge, ∫ Leistung dt = Energie""", [g_vt])

T('Stammfunktion und Hauptsatz', """**Einstiegsfrage:** Welche Funktion hat die Ableitung 3x²? x³, aber auch x³ + 5. Die Zahl fällt beim Ableiten weg.

> **Stammfunktion:** F′(x) = f(x). Alle Stammfunktionen unterscheiden sich nur um eine Zahl C.
> | f(x) | F(x) |
> | xⁿ (n ≠ −1) | [[xⁿ⁺¹ | n + 1]] |
> | k | k · x |
> | eˣ | eˣ |
> | sin(x) | −cos(x) |
> | cos(x) | sin(x) |
> **Hauptsatz:** ∫ₐᵇ f(x) dx = F(b) − F(a)

**Beispiel:** ∫₀³ x² dx = [[3³ | 3]] − [[0³ | 3]] = 9""")

g_fl = {'x': 'x', 'y': 'f(x)', 'xmin': -0.5, 'xmax': 2.5, 'ymin': -1.5, 'ymax': 3.5, 'xstep': 0.5, 'ystep': 0.5,
        'kurven': [{'name': 'f', 'f': 'x^2-1', 'von': -0.3, 'bis': 2.12}, {'p': [[2, 0], [2, 3]], 'farbe': '#888', 'strich': '3 4'}],
        'marken': [{'x': 1, 'y': 0, 't': 'Nullstelle 1', 'pos': 'ur'}, {'x': 0.15, 'y': -1.3, 't': 'zählt negativ', 'pos': 'r', 'punkt': False}, {'x': 1.7, 'y': 0.6, 't': 'zählt positiv', 'pos': 'l', 'punkt': False}],
        'unter': 'f(x) = x² − 1 im Intervall [0; 2]. Das Integral ist −[[2 | 3]] + [[4 | 3]] = [[2 | 3]], die Fläche ist [[2 | 3]] + [[4 | 3]] = 2.'}
T('Integral und Fläche', """[[Grafik 1]]

**Einstiegsfrage:** Ist das Integral immer die Fläche?

Nein. Flächen **unter** der x-Achse zählen im Integral **negativ**. Hier: ∫₀² (x² − 1) dx = [[2 | 3]], aber die Fläche ist 2.

> **Fläche zwischen Graph und x-Achse:** an den Nullstellen teilen, jedes Teilintegral berechnen, die Beträge addieren.
> **Fläche zwischen zwei Graphen:** Schnittstellen berechnen, dann ∫ (oben − unten) dx.""", [g_fl])

A('Kurz-Check', ['m8-an-int-summe', 'm-i-stamm', 'm8-an-int-regeln'])

T('Das Wichtigste auf einen Blick', """> F′ = f, F(x) = [[xⁿ⁺¹ | n + 1]] + C für f(x) = xⁿ
> ∫ₐᵇ f(x) dx = F(b) − F(a)
> Integral einer Rate = Gesamtänderung (Weg, Menge, Energie)
> Unter der x-Achse zählt das Integral negativ. Fläche: an Nullstellen teilen, Beträge addieren.
> Mittelwert einer Funktion in [a; b]: [[1 | b − a]] · ∫ₐᵇ f(x) dx

**Matura-Tipp:** Einheiten helfen beim Deuten: Liter pro Minute mal Minuten ergibt Liter. Das Integral der Rate ist also eine Menge.""")

A('Matura-Check', ['m8-an-int-flaeche', 'm8-an-int-deuten', 'm-i-flaeche-graph'])
PFAD('integral', 'Integral',
     'Integral als Fläche und als Gesamtänderung, Stammfunktionen, Hauptsatz, Flächen unter und zwischen Graphen (AN 4). Etwa 45 Minuten.',
     ['m8-an-hue-int-berechnen', 'm8-an-hue-int-zwei', 'm8-an-hue-int-weg', 'm8-an-hue-stamm-zuord', 'm8-an-hue-int-t2'])

# ---------------------------------------------------------------- 13 Statistik, Wahrscheinlichkeit, Binomialverteilung
g_box = {'x': 'Lernzeit in Stunden pro Woche', 'y': '', 'xmin': 0, 'xmax': 12, 'ymin': 0, 'ymax': 2, 'xstep': 1, 'ystep': 2,
         'kurven': [{'p': [[2, 1], [4, 1]], 'farbe': '#1f4e9e', 'strich': ''}, {'p': [[4, 0.5], [7, 0.5], [7, 1.5], [4, 1.5], [4, 0.5]], 'farbe': '#1f4e9e', 'strich': ''},
                    {'p': [[5, 0.5], [5, 1.5]], 'farbe': '#c0392b', 'strich': ''}, {'p': [[7, 1], [10, 1]], 'farbe': '#1f4e9e', 'strich': ''},
                    {'p': [[2, 0.7], [2, 1.3]], 'farbe': '#1f4e9e', 'strich': ''}, {'p': [[10, 0.7], [10, 1.3]], 'farbe': '#1f4e9e', 'strich': ''}],
         'marken': [{'x': 2, 'y': 1.3, 't': 'Min', 'pos': 'o', 'punkt': False}, {'x': 4, 'y': 1.5, 't': 'q₁', 'pos': 'o', 'punkt': False}, {'x': 5, 'y': 1.5, 't': 'Median', 'pos': 'o', 'punkt': False},
                    {'x': 7, 'y': 1.5, 't': 'q₃', 'pos': 'o', 'punkt': False}, {'x': 10, 'y': 1.3, 't': 'Max', 'pos': 'o', 'punkt': False}],
         'unter': 'In der Box liegen die mittleren 50 % der Werte. Spannweite 10 − 2 = 8 Stunden.'}
T('Mittelwert, Median, Boxplot', """[[Grafik 1]]

**Einstiegsfrage:** 5 Personen verdienen 2 000 €, 2 100 €, 2 200 €, 2 300 € und 12 000 €. Was ist ein „typisches“ Einkommen?

Arithmetisches Mittel: [[20 600 | 5]] = 4 120 €. Median: 2 200 €. Der Median beschreibt die Gruppe hier besser.

> **Arithmetisches Mittel** x̄ = [[x₁ + x₂ + … + xₙ | n]]: reagiert stark auf Ausreißer
> **Median:** mittlerer Wert der geordneten Liste (bei gerader Anzahl: Mittel der beiden mittleren)
> **Quartile** q₁, q₃: mindestens 25 % bzw. 75 % der Werte sind kleiner oder gleich
> **Streuung:** Spannweite (Max − Min), Quartilsabstand (q₃ − q₁), Standardabweichung""", [g_box])

T('Wahrscheinlichkeiten berechnen', """**Einstiegsfrage:** Wie wahrscheinlich ist bei zwei Würfen mit einem Würfel ein Sechser-Pasch?

[[1 | 6]] · [[1 | 6]] = [[1 | 36]] ≈ 2,8 %

> **Laplace:** P(E) = [[Anzahl der günstigen Fälle | Anzahl der möglichen Fälle]]
> **Baumdiagramm:** entlang eines Pfades **multiplizieren**, mehrere Pfade **addieren**
> **Ohne Zurücklegen** ändern sich die Wahrscheinlichkeiten beim zweiten Zug.
> **Gegenereignis:** P(mindestens einmal) = 1 − P(keinmal)""")

g_bin = {'x': 'k (richtig geraten)', 'y': 'P(X = k)', 'xmin': -0.5, 'xmax': 8.5, 'ymin': 0, 'ymax': 0.3, 'xstep': 1, 'ystep': 0.05,
         'kurven': [{'stab': True, 'p': [[0, 0.056], [1, 0.188], [2, 0.282], [3, 0.25], [4, 0.146], [5, 0.058], [6, 0.016], [7, 0.003], [8, 0.0004]]}],
         'unter': 'X ~ B(10; 0,25): 10 Fragen mit je 4 Antworten, alles geraten. E(X) = 10 · 0,25 = 2,5.'}
T('Binomialverteilung', """[[Grafik 1]]

**Einstiegsfrage:** Jemand rät bei einem Test mit 10 Fragen und je 4 Antworten alles. Wie viele Treffer sind zu erwarten?

E(X) = n · p = 10 · 0,25 = 2,5

> **Binomialverteilt** ist X, wenn: n gleiche, unabhängige Versuche, nur „Erfolg“ oder „Misserfolg“, gleiche Erfolgswahrscheinlichkeit p
> P(X = k) = (n über k) · pᵏ · (1 − p)ⁿ⁻ᵏ
> Erwartungswert E(X) = n · p, Standardabweichung σ = √(n · p · (1 − p))
> „höchstens 2“: P(X ≤ 2) = P(X = 0) + P(X = 1) + P(X = 2). „mindestens 1“: 1 − P(X = 0)""", [g_bin])

A('Kurz-Check', ['m8-ws-mittel-median', 'm-stat-median', 'm8-ws-gegen'])

T('Das Wichtigste auf einen Blick', """> Mittel reagiert auf Ausreißer, der Median nicht. Boxplot: Min, q₁, Median, q₃, Max
> Laplace: günstige durch mögliche. Pfad: multiplizieren, mehrere Pfade: addieren
> mindestens einmal = 1 − keinmal
> Binomialverteilung: P(X = k) = (n über k) · pᵏ · (1 − p)ⁿ⁻ᵏ, E(X) = n · p, σ = √(n · p · (1 − p))

**Matura-Tipp:** Bei Termen wie (10 über 3) · 0,25³ · 0,75⁷ fragen: Was ist n, was ist p, wie viele Erfolge (k) stehen in der Hochzahl?""")

A('Matura-Check', ['m8-ws-boxplot', 'm6-b-modell', 'm6-b-term'])
PFAD('statistik', 'Statistik, Wahrscheinlichkeit und Binomialverteilung',
     'Kennzahlen und Boxplot, Laplace, Baumdiagramm, Gegenereignis, Erwartungswert, Binomialverteilung (WS 1, WS 2, WS 3.1 bis 3.3). Etwa 45 Minuten.',
     ['m8-ws-hue-boxplot-luecke', 'm8-ws-hue-laplace', 'm8-ws-baum', 'm6-v-erwartung', 'm6-b-hoechstens', 'm6-t2-raten'])

# ---------------------------------------------------------------- 14 Normalverteilung (neu ab Mai 2027)
g_nv = {'x': 'Füllmenge in g', 'y': 'Dichte', 'xmin': 486, 'xmax': 514, 'ymin': 0, 'ymax': 0.11, 'xstep': 4, 'ystep': 0.02,
        'kurven': [{'name': 'f', 'f': 'normD(500,4,x)', 'at': 120}, {'p': [[496, 0], [496, 0.0605]], 'farbe': '#888', 'strich': '3 4'}, {'p': [[504, 0], [504, 0.0605]], 'farbe': '#888', 'strich': '3 4'}],
        'marken': [{'x': 500, 'y': 0.0997, 't': 'μ = 500', 'pos': 'o'}, {'x': 496, 'y': 0.0605, 't': 'μ − σ', 'pos': 'l'}, {'x': 504, 'y': 0.0605, 't': 'μ + σ', 'pos': 'r'}],
        'unter': 'Füllmenge X ~ N(500; 4). Die Wendestellen liegen bei μ ± σ, also bei 496 g und 504 g.'}
T('Wie viel ist wirklich in der Packung?', """[[Grafik 1]]

**Einstiegsfrage:** Auf einer Packung steht 500 g. Ist wirklich genau 500 g drin?

Fast nie. Die Füllmengen streuen um 500 g. Werte nahe 500 g sind häufig, große Abweichungen selten. Das beschreibt die **Normalverteilung**.

> X ist **normalverteilt** mit Erwartungswert μ und Standardabweichung σ.
> Der Graph der **Dichtefunktion** ist eine Glockenkurve: symmetrisch um μ, Maximum bei μ, Wendestellen bei μ ± σ.
> **Wahrscheinlichkeit = Fläche** unter der Glockenkurve. Die Gesamtfläche ist 1.
> P(X = a) = 0 für jeden einzelnen Wert. P(X ≤ μ) = 0,5.""", [g_nv])

g_nv2 = {'x': 'x', 'y': 'Dichte', 'xmin': 480, 'xmax': 530, 'ymin': 0, 'ymax': 0.11, 'xstep': 5, 'ystep': 0.02,
         'kurven': [{'name': 'μ = 500, σ = 4', 'f': 'normD(500,4,x)', 'at': 75}, {'name': 'μ = 510, σ = 4', 'f': 'normD(510,4,x)', 'at': 130}, {'name': 'μ = 500, σ = 8', 'f': 'normD(500,8,x)', 'at': 20}],
         'unter': 'Größeres μ: nach rechts verschoben. Größeres σ: breiter und flacher, die Fläche bleibt 1.'}
T('μ, σ und die σ-Regeln', """[[Grafik 1]]

**Einstiegsfrage:** Was passiert mit der Glocke, wenn μ oder σ größer wird?

Ein größeres μ verschiebt sie nach rechts. Ein größeres σ macht sie breiter und flacher, denn die Fläche bleibt immer 1.

Wie viel Fläche in der Nähe von μ liegt, ist bei jeder Normalverteilung gleich:

> | Bereich | Wahrscheinlichkeit | Beispiel μ = 500 g, σ = 4 g |
> | μ ± σ | ≈ 68,3 % | 496 g bis 504 g |
> | μ ± 2σ | ≈ 95,4 % | 492 g bis 508 g |
> | μ ± 3σ | ≈ 99,7 % | 488 g bis 512 g |""", [g_nv2])

T('Rechnen mit Technologie', """**Einstiegsfrage:** Wie wahrscheinlich enthält eine Packung weniger als 498 g?

Mit Technologie (z. B. GeoGebra, Wahrscheinlichkeitsrechner): P(X < 498) ≈ 0,309, also etwa 31 %.

> P(X ≤ a): Fläche **links** von a
> P(X ≥ a) = 1 − P(X ≤ a)
> P(a ≤ X ≤ b) = P(X ≤ b) − P(X ≤ a)
> **Quantil:** gesucht ist x mit P(X ≤ x) = q (z. B. „die größten 10 %“: q = 0,9)
> **Symmetrisches Intervall** mit 90 %: links und rechts bleiben je 5 %. Grenzen μ ± 1,645 · σ, hier 493,42 g bis 506,58 g.""")

A('Kurz-Check', ['m8-ws-nv-param-zuord', 'm8-ws-nv-sigma', 'm8-ws-nv-symm'])

T('Das Wichtigste auf einen Blick', """> Glockenkurve: symmetrisch um μ, Wendestellen μ ± σ, Fläche 1
> Wahrscheinlichkeit = Fläche, P(X = a) = 0, P(X ≤ μ) = 0,5
> μ ± σ: 68,3 %, μ ± 2σ: 95,4 %, μ ± 3σ: 99,7 %
> Technologie: P(X ≤ a), 1 − P(X ≤ a), Quantile

**Matura-Tipp:** Neu ab der Matura 2027. Zeichne bei jeder Aufgabe kurz die Glocke und schraffiere die gesuchte Fläche. Dann siehst du, ob links, rechts oder dazwischen gefragt ist.""")

A('Matura-Check', ['m8-ws-nv-2aus5', 'm8-ws-nv-technik', 'm-nv-graph'])
PFAD('normalverteilung', 'Normalverteilung',
     'Neu ab der Matura 2027: Dichtefunktion, Bedeutung von μ und σ, σ-Regeln, Wahrscheinlichkeiten und Quantile mit Technologie (WS 3.4, WS 3.5). Etwa 45 Minuten.',
     ['m8-ws-hue-nv-quantil', 'm8-ws-hue-nv-intervall', 'm8-ws-hue-nv-graph', 'm8-ws-hue-nv-luecke', 'm8-ws-hue-nv-t2', 'm-nv-sigma'])
