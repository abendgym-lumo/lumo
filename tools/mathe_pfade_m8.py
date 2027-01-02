"""Kompakte Matura-Lernpfade für Mathematik M8 (8. Semester, Wiederholung) und die passenden Aufgabenpakete (Übungen).

Wird von tools/mathe_pfade_gen.py importiert. Grundkompetenzen nach dem Katalog AHS (matura.gv.at; WS 3.4 und 3.5 neu ab Mai 2027).

Neu geschrieben am 30.12.2026 nach den Durchsichten von M1 bis M7. Auftrag von Johannes: In M8 ist wenig Zeit, der Stoff wird
„diagonal“ wiederholt. Nichts wird neu erarbeitet, alles darf vorausgesetzt werden. Vor den Aufgaben den Stoff nur kurz und
effizient ins Gedächtnis rufen, hin und wieder (nicht übertrieben) eine Querverbindung.
- 14 Lernpfade nach Themen: Vektoren und Geraden in 2D und 3D gemeinsam, Gleichungssysteme bei den linearen Gleichungen,
  Funktionstypen im Überblick, Differenzengleichungen beim exponentiellen Wachstum.
- Aufbau: „Erinnern“ (Merkbox, Bild, kurze Fragen per Klick), gleich danach ein, zwei Aufgaben, am Ende das Matura-Training
  mit einer schwereren Typ-1-Aufgabe und einer Typ-2-Aufgabe. Zusammen fünf bis sieben Aufgaben, der Rest steht im Übungspaket
  oder in der Aufgabenbank.
- Schreibweise wie in M3 bis M7, dazu ein Hinweis, wo Maturaaufgaben andere Buchstaben verwenden.
Textformat wie in mathe_pfade_gen.py und mathe_pfade_m7.py.
"""

from mathe_pfade_m7 import _kette, _nb

PFADE = []
PAKETE = []
_s = []

NEU = ('Neu geschrieben nach den Durchsichten von M1 bis M7: Der Stoff wird nur kurz in Erinnerung gerufen, danach kommen gleich die Aufgaben. '
       'Fünf bis sieben Aufgaben auf Maturaniveau, die übrigen stehen im Übungspaket oder in der Aufgabenbank.')
PKNEU = ('Neu zusammengestellt: zum Einstieg ein, zwei leichte Aufgaben, dann Typ 1 und Typ 2 auf Maturaniveau. '
         'Dazugekommen sind Aufgaben, die vorher im Lernpfad waren.')


def T(titel, text, graphs=None):
    _s.append({'typ': 'text', 'titel': titel, 'text': _kette(_nb(text)), **({'graphs': graphs} if graphs else {})})


def A(titel, ids):
    _s.append({'typ': 'aufgaben', 'titel': titel, 'aufgaben': ids})


def PFAD(kurz, titel, beschr, hue, v, pkv, neu=NEU, pkneu=PKNEU):
    """Schließt den Lernpfad ab und legt das Aufgabenpaket (Übung) dazu an."""
    global _s
    PFADE.append({'id': 'v-m8-' + kurz, 'm': 8, 'v': v, 'neu': neu, 'titel': titel, 'beschr': beschr, 'schritte': _s})
    PAKETE.append({'id': 'pk-m8-' + kurz, 'm': 8, 'v': pkv, 'neu': pkneu, 'titel': 'Übung: ' + titel,
                   'beschr': 'Passt zum Lernpfad „' + titel + '“. Maturaniveau: ein, zwei leichte Aufgaben zum Einstieg, dann Typ 1 und Typ 2, '
                             'auch nach Kompensationsprüfungen und mit reduziertem Kontext.', 'aufgaben': hue})
    _s = []


MT = 'Matura-Training'
BLAU, ROT, GRUEN = '#1f4e9e', '#c0392b', '#1e8449'

# ---------------------------------------------------------------- 1 Zahlen, Terme und Formeln
T('Zahlenmengen', """**Welche ist jeweils die kleinste Zahlenmenge, in der die Zahl liegt?**

[[Bild zahlenmengen]]

| Zahl | [[+]] kleinste Zahlenmenge |
| √16 | ℕ, denn √16 = 4 |
| −[[12 | 4]] | ℤ, denn das ist −3 |
| 0,4[[.7]] | ℚ, denn jede periodische Dezimalzahl ist ein Bruch |
| √5 | ℝ, denn √5 ist kein Bruch |
| 3 + 2i | ℂ, denn i² = −1 |

[[Klick]]

> **Zahlenmengen**
> ~ ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ ⊂ ℂ
> **rational:** Bruch zweier ganzer Zahlen, also eine endliche oder periodische Dezimalzahl
> **irrational:** unendlich viele Nachkommastellen ohne Periode, zum Beispiel √2 und π

**Querverbindung:** Komplexe Zahlen braucht man bei quadratischen Gleichungen mit negativer Diskriminante. x² = −9 hat in ℝ keine Lösung, in ℂ die Lösungen 3i und −3i.""")

T('Äquivalente Gleichungen', """Äquivalente Gleichungen haben dieselbe Lösungsmenge. **Welche Paare sind äquivalent?**

| Gleichungen | [[+]] äquivalent? |
| 4x = 12 und x + 2 = 5 | ja, beide haben nur die Lösung 3 |
| x = 5 und x² = 25 | nein, x² = 25 hat auch die Lösung −5 |
| x² = 3x und x = 3 | nein, x² = 3x hat auch die Lösung 0 |

[[Klick]]

**Durch x dividieren? Vorsicht!**

[[Spalten Linie]]

**Falsch:**

~ x² = 3x | : x
~ x = 3

Die Lösung 0 geht verloren.

[[Spalte]]

**Richtig:**

~ x² = 3x | − 3x
~ x² − 3x = 0
~ x · (x − 3) = 0
~ L = {0; 3}

[[/Spalten]]

> **Äquivalenzumformungen**
> | Umformung | erlaubt? |
> | auf beiden Seiten dasselbe addieren oder subtrahieren | ja |
> | beide Seiten mit einer Zahl ≠ 0 multiplizieren oder dividieren | ja |
> | durch einen Term mit x dividieren | nein, eine Lösung kann verloren gehen |
> | quadrieren | nein, eine Lösung kann dazukommen |""")

A('Anwenden: Zahlen und Gleichungen', ['m8-ag-zahlen-aussagen', 'm8-ag-aequiv-gl'])

T('Terme deuten', """Im Kino kostet eine Karte für Erwachsene 12 €, eine Kinderkarte 8 €. Es kommen e Erwachsene und k Kinder. **Was geben die Terme an?**

| Term | [[+]] Bedeutung |
| e + k | Anzahl aller Personen |
| 12 · e + 8 · k | Einnahmen in Euro |
| [[12 · e + 8 · k | e + k]] | durchschnittlicher Preis einer Karte in Euro |

[[Klick]]

> **Terme deuten**
> Zuerst klären, wofür jede Variable steht.
> Bei einem Bruch Zähler und Nenner einzeln deuten.
> Die Einheit verrät die Bedeutung, zum Beispiel Euro pro Karte.""")

T('Formeln umformen', """Eine Formel formt man um wie eine Gleichung.

[[Spalten Linie]]

**Trapezfläche: Wie lautet die Formel für c?**

~ A = [[(a + c) · h | 2]] | · 2
~ 2 · A = (a + c) · h | : h
~ [[2 · A | h]] = a + c | − a
~ [[2 · A | h]] − a = c

[[Spalte]]

**Kreisfläche: Der Radius wird um 10 % größer. Wie ändert sich die Fläche?**

~ neu = (1,1 · r)² · π
~  = 1,1² · r² · π
~  = 1,21 · A

Die Fläche wird um 21 % größer.

[[/Spalten]]

> **Prozent in Formeln**
> Eine Größe, die sich um p % ändert, ersetzt man durch ihr Vielfaches:
> ~ p % mehr: neu = alt · (1 + [[p | 100]])
> ~ p % weniger: neu = alt · (1 − [[p | 100]])
> Dann den Faktor vor der alten Formel ablesen.

[[Klick]]

> **Technologie: Formel umformen**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | c in der Trapezformel | Löse(A = (a + c) * h / 2, c) | solve(f=(a+c)*h/2,c) | solve(A=(a+c)*h/2,c) |
> Zwischen zwei Variablen immer ein Malzeichen tippen.
> [[TI-Nspire: Der TI-Nspire unterscheidet A und a nicht. Darum heißt die Fläche dort f.]]""")

A('Anwenden: Terme und Formeln', ['m8-ag-term-verein', 'm8-ag-formel-wurzel'])
A(MT, ['m8-ag-mt-kegel-prozent', 'm8-ag-mt-t2-flyer'])
PFAD('zahlen', 'Zahlen, Terme und Formeln',
     'Zahlenmengen von ℕ bis ℂ, äquivalente Gleichungen, Terme deuten, Formeln umformen (AG 1.1, AG 1.2, AG 2.1).',
     ['m-pot-regeln', 'm8-ag-hue-rational', 'm8-ag-hue-formel', 'm8-ag-hue-term-kosten', 'm8-ag-hue-umformung', 'm8-ag-term-prozent',
      'm8-ag-zahlen-tr-bmi', 'm8-ag-pk-batterien', 'm8-ag-pk-kegel2', 'm8-ag-zahlen-tr-anhalteweg'], v=9, pkv=4,
     neu='Fassung 9: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. ' + NEU,
     pkneu='Fassung 4: „Volumen eines Kegels“ hat im ersten Teil andere Prozentsätze als die Aufgabe im Lernpfad. ' + PKNEU)

# ---------------------------------------------------------------- 2 Lineare Gleichungen, Ungleichungen und Gleichungssysteme
T('Lineare Gleichungen: drei Fälle', """**Wie viele Lösungen hat jede Gleichung?**

| Gleichung | [[+]] vereinfacht | [[++]] Lösungen |
| 5x − 3 = 2x + 9 | 3x = 12 | genau eine: x = 4 |
| 2x + 7 = 2x − 1 | 7 = −1 | keine |
| 3 · (x + 2) = 3x + 6 | 6 = 6 | unendlich viele |""")

T('Gleichungen und Ungleichungen aufstellen', """Ein Fotobuch kostet bei Anbieter A 9 € und dazu 0,60 € pro Seite, bei Anbieter B 0,90 € pro Seite. **Ab wie vielen Seiten ist A günstiger?**

[[Klick]]

x ist die Anzahl der Seiten.

~ 9 + 0,6x < 0,9x | − 0,6x
~ 9 < 0,3x | : 0,3
~ 30 < x

Bei 30 Seiten kosten beide gleich viel. Ab 31 Seiten ist A günstiger.

[[Klick]]

**Und wenn man durch eine negative Zahl dividiert?**

~ 7 − 4x ≤ 15 | − 7
~ −4x ≤ 8 | : (−4)
~ x ≥ −2
~ L = [−2; ∞)

> **Ungleichungen**
> Beim Multiplizieren oder Dividieren mit einer **negativen** Zahl dreht sich das Zeichen um.
> | Lösung | Intervall |
> | x > a | (a; ∞), a gehört nicht dazu |
> | x ≤ a | (−∞; a], a gehört dazu |

[[Klick]]

> **Technologie: Ungleichung lösen**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | 7 − 4x ≤ 15 | Löse(7 - 4x <= 15, x) | solve(7-4x≤15,x) | solve(7-4x≤15,x) |""")

A('Anwenden: Gleichungen und Ungleichungen', ['m8-ag-gl-mischung', 'm8-ag-ungl-ganz'])

T('Gleichungssysteme', """**Was kostet ein Kaffee?**

[[Bild kaffee]]

[[Klick]]

k ist der Preis eines Kaffees, u der Preis eines Kuchens, beide in Euro.

~ I: 2k + u = 11
~ II: k + 2u = 13

[[Klick]]

[[Spalten Linie]]

**Einsetzen:** u = 11 − 2k in II

~ k + 2 · (11 − 2k) = 13
~ 22 − 3k = 13 | − 22
~ −3k = −9 | : (−3)
~ k = 3

[[Spalte]]

**Eliminieren:** I mal (−2), addieren

~ −2 · I: −4k − 2u = −22
~ II: k + 2u = 13
~ I + II: −3k = −9 | : (−3)
~ k = 3

[[/Spalten]]

Dann ist u = 11 − 2 · 3 = 5. Ein Kaffee kostet 3 €, ein Kuchen 5 €.

[[Klick]]

> **Technologie: Gleichungssystem lösen**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | k und u | Löse({2k + u = 11, k + 2u = 13}, {k, u}) | solve({2k+u=11,k+2u=13},{k,u}) | solve({2k+u=11,k+2u=13},{k,u}) |
> Keine Lösung: [[GeoGebra: GeoGebra zeigt { }.]] [[TI-Nspire: Der TI-Nspire zeigt false.]] [[ClassPad: Der ClassPad zeigt „No Solution“.]]""")

T('Lösungsfälle bei Gleichungssystemen', """**Querverbindung:** Jede Gleichung mit x und y beschreibt eine Gerade. Die Zahlen vor x und y sind die Koordinaten ihres Normalvektors. Die Lösung des Systems ist der gemeinsame Punkt der Geraden.

> **Lösungsfälle**
> ~~
> **schneidend**
> [[Skizze wk-schneidend]]
> genau eine Lösung
> Normalvektoren nicht parallel
> ~~
> **parallel und verschieden**
> [[Skizze wk-parallel]]
> keine Lösung (0 = 4)
> Normalvektoren parallel
> ~~
> **ident**
> [[Skizze wk-ident]]
> unendlich viele (0 = 0)
> Normalvektoren parallel

[[Klick]]

**Für welche a und b hat das System unendlich viele Lösungen?**

~ I: x − 2y = 3
~ II: −2x + a · y = b

[[Animation m8-lgs]]

[[Klick]]

Zuerst müssen die Normalvektoren parallel sein. Aus 1 wird −2, also ist der Faktor −2:

~ [[vek −2; a]] = −2 · [[vek 1; −2]] ⇒ a = 4

[[Klick]]

Dann muss auch die rechte Seite das −2-Fache sein: b = −2 · 3 = −6.

Bei a = 4 und b ≠ −6 gibt es keine Lösung, bei a ≠ 4 genau eine.""")

A('Anwenden: Zwei Angebote vergleichen', ['m8-fa-schnitt-ausserhalb'])
A(MT, ['m8-ag-mt-ungl-param', 'm8-ag-mt-lgs-2aus5', 'm8-ag-mt-t2-konzert'])
PFAD('gleichungen', 'Lineare Gleichungen, Ungleichungen und Gleichungssysteme',
     'Gleichungen und Ungleichungen aufstellen und lösen, Gleichungssysteme, Lösungsfälle, Schnittpunkte (AG 2.2, AG 2.4, AG 2.5, FA 1.6).',
     ['m-g-schritt', 'm8-ag-hue-gl-kontext', 'm8-ag-hue-intervall', 'm8-ag-hue-faelle-zuord', 'm8-ag-lgs-theater', 'm8-ag-hue-lgs-zuord',
      'm8-ag-lgs-tr-tarife', 'm8-ag-lgs-param2', 'm8-ag-pk-ungl-param', 'm8-ag-pk-lgs-param', 'm8-ag-pk-pizza', 'm8-ag-pk-weinhandel'], v=12, pkv=4,
     neu='Fassung 12: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. ' + NEU,
     pkneu='Fassung 4: „Wann gibt es keine Lösung?“ hat andere Zahlen als das Gleichungssystem im Lernpfad. ' + PKNEU)

# ---------------------------------------------------------------- 3 Funktionen und lineare Funktionen
T('Funktionen', """**Ein Rechteck hat den Umfang 20 m. Welche Fläche hat es, wenn es x Meter breit ist?**

[[Animation m8-rechteck]]

[[Klick]]

Breite und Höhe ergeben zusammen 10 m, also ist A(x) = x · (10 − x). Jede Breite x ergibt genau eine Fläche A(x).

| Schreibweise | [[+]] Bedeutung |
| A(3) = 21 | 3 m breit, 21 m² groß |
| A(x) = 16 | gesucht sind die Breiten mit 16 m² |
| A(0) = 0 | keine Breite, keine Fläche |

[[Klick]]

> **Funktion**
> ordnet jedem x aus der Definitionsmenge D **genau einen** Funktionswert f(x) zu.
> Jede senkrechte Gerade trifft den Graphen höchstens einmal.
> Alle Funktionswerte zusammen bilden die Wertemenge W.""")

g_eig = {'x': 'x', 'y': 'f(x)', 'xmin': -5, 'xmax': 4.5, 'ymin': -3, 'ymax': 5, 'xstep': 1, 'ystep': 1, 'neben': True,
         'kurven': [{'name': 'f', 'f': '(x+4)*(x-2)^2/8', 'von': -4.5, 'bis': 4.15, 'at': 40}],
         'marken': [{'x': -2, 'y': 4, 't': 'H', 'pos': 'o'}, {'x': 2, 'y': 0, 't': 'T', 'pos': 'u'}]}
T('Eigenschaften am Graphen', """**Was kann man am Graphen von f ablesen?**

[[Grafik 1]]

| Eigenschaft | [[+]] am Graphen | [[++]] Rechnung |
| Nullstellen | −4 und 2 | f(x) = 0 lösen |
| Schnitt mit der y-Achse | (0 | 2) | f(0) berechnen |
| Extrem­stellen | −2 und 2 | f′(x) = 0 lösen |
| Hochpunkt | H(−2 | 4) | f′(x) = 0, f″(x) < 0 |
| Tiefpunkt | T(2 | 0) | f′(x) = 0, f″(x) > 0 |
| streng monoton steigend | für x ≤ −2 und für x ≥ 2 | f′(x) > 0 lösen |
| streng monoton fallend | für −2 ≤ x ≤ 2 | f′(x) < 0 lösen |
| negative Werte | für x < −4 | f(x) < 0 lösen |

**Querverbindung:** f′(x) ist die Steigung des Graphen, f″(x) beschreibt die Krümmung.""", [g_eig])

A('Anwenden: Eigenschaften ablesen', ['m8-fa-eigenschaften'])

T('Lineare Funktionen', """**Wofür stehen k und d?**

[[Bild lf-m8]]

[[Klick]]

> **Lineare Funktion**
> ~ f(x) = k · x + d
> | Parameter | Bedeutung |
> | d = f(0) | Wert am Anfang, Schnitt mit der y-Achse |
> | k | Änderung, wenn x um 1 größer wird |
> ~ k = [[Δf | Δx]] = [[f(x₂) − f(x₁) | x₂ − x₁]]
> k ist die **mittlere Änderungsrate** in [x₁; x₂].
> φ ist der **Steigungswinkel**.
> ~ k = tan φ
> ~ φ = tan⁻¹(k)
> Bei d = 0 ist f(x) = k · x **direkt proportional**.

[[Klick]]

Aus einem Tank fließt Wasser: V(t) = −4t + 50 (t in Minuten, V(t) in Litern). **Was bedeuten −4 und 50?**

[[Klick]]

Am Anfang sind 50 Liter im Tank. Pro Minute werden es um 4 Liter weniger.

[[Klick]]

**Wo kommt k noch vor?**

| Querverbindung | [[+]] Zusammenhang mit k |
| Änderungsmaße | mittlere Änderungsrate in jedem Intervall gleich k |
| Ableitung | f′(x) = k für jedes x |
| Trigonometrie | tan φ = k, denn Δf ist die Gegenkathete und Δx die Ankathete von φ |

[[Klick]]

**Welche lineare Funktion geht durch die Punkte (2 | 3) und (6 | 5)? Wie groß ist φ?**

[[Klick]]

> **Technologie: Gerade durch zwei Punkte**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | Ansatz | f(x) := k*x + d | f(x):=k*x+d | Define f(x)=k*x+d |
> | k und d | Löse({f(2) = 3, f(6) = 5}, {k, d}) | solve({f(2)=3,f(6)=5},{k,d}) | solve({f(2)=3,f(6)=5},{k,d}) |
> | φ in Grad | atand(0.5) | tan⁻¹(0.5) | tan⁻¹(0.5) |
> Ergebnis: k = 0,5 und d = 2, also f(x) = 0,5 · x + 2 und φ ≈ 26,6°.""")

A('Anwenden: Lineare Funktionen', ['m8-fa-temp-hoehe', 'm8-fa-lin-param-punkte'])

T('Funktionstypen im Überblick', """[[Bild m8-typen]]

**Welcher Funktionstyp passt?**

| Situation | [[+]] Typ |
| jeden Monat 50 € sparen | linear |
| jedes Jahr 2 % Zinsen | exponentiell |
| doppelte Geschwindigkeit, halbe Fahrzeit | indirekt proportional |
| Höhe eines Balls beim Wurf | quadratisch |
| Höhe einer Gondel am Riesenrad | Sinus­funktion |

[[Klick]]

> **Kennzeichen**
> | Typ | Kennzeichen |
> | linear | pro Schritt gleicher Betrag dazu |
> | exponentiell | pro Schritt gleicher Faktor |
> | indirekt proportional | doppeltes x, halbes f(x) |
> | quadratisch | genau ein Hoch- oder Tiefpunkt |
> | Sinus­funktion | wiederholt sich |""")

A('Anwenden: Funktionstypen erkennen', ['m8-fa-pk-typen-zuord'])
A(MT, ['m8-fa-lin-param-aufstellen', 'm8-fa-mt-typen-2aus5', 'm8-fa-mt-t2-gletscher'])
PFAD('funktionen', 'Funktionen und lineare Funktionen',
     'Funktionsbegriff, Eigenschaften am Graphen, lineare Funktionen mit k und d, Funktionstypen im Überblick (FA 1, FA 2).',
     ['m-lf-graph', 'm8-fa-funktion-2aus5', 'm8-fa-hue-kerze', 'm8-fa-hue-kd-zuord', 'm8-fa-hue-mehrere', 'm8-fa-lin-tabelle', 'm8-fa-prop', 'm8-fa-lin-param-zuord',
      'm8-fa-pk-typ-verdopplung', 'm8-fa-pk-temperatur', 'm8-fa-pk-lin-param', 'm8-fa-fkt-tr-temperatur'], v=10, pkv=5,
     neu='Fassung 10: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. ' + NEU)

# ---------------------------------------------------------------- 4 Quadratische Gleichungen und Funktionen
T('Quadratische Gleichungen lösen', """**Wie kommt man jeweils am schnellsten zur Lösung?**

| Gleichung | [[+]] schnellster Weg |
| 2x² − 18 = 0 | Wurzel ziehen: x² = 9, also x = ±3 |
| x² + 5x = 0 | herausheben: x · (x + 5) = 0, also 0 und −5 |
| x² − 2x − 8 = 0 | Lösungsformel: x = [[2 ± √(4 + 32) | 2]], also 4 und −2 |

[[Klick]]

> **Lösungsformel**
> Die Gleichung a · x² + b · x + c = 0 hat die Lösungen
> ~ x₁,₂ = [[−b ± √(b² − 4ac) | 2a]]
> Bei x² + p · x + q = 0 ist a = 1, b = p und c = q.
> Fehlt b, zieht man die Wurzel. Fehlt c, hebt man x heraus.

[[Klick]]

> **Technologie: quadratische Gleichung**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | x² − 2x − 8 = 0 | Löse(x^2 - 2x - 8 = 0, x) | solve(x^2-2x-8=0,x) | solve(x^2-2x-8=0,x) |""")

T('Satz von Vieta', """**Welche Gleichung x² + p · x + q = 0 hat die Lösungen −2 und 5?**

[[Klick]]

[[Spalten Linie]]

**Mit Linearfaktoren:**

~ (x + 2) · (x − 5) = 0
~ x² − 5x + 2x − 10 = 0
~ x² − 3x − 10 = 0

[[Spalte]]

**Mit dem Satz von Vieta:**

~ p = −(−2 + 5) = −3
~ q = −2 · 5 = −10
~ x² − 3x − 10 = 0

[[/Spalten]]

> **Satz von Vieta**
> Hat x² + p · x + q = 0 die Lösungen x₁ und x₂, dann gilt:
> ~ p = −(x₁ + x₂)
> ~ q = x₁ · x₂
> ~ x² + p · x + q = (x − x₁) · (x − x₂)""")

T('Die Diskriminante', """**Wie viele Nullstellen hat f(x) = x² − 4x + c? Woran erkennt man das in der Rechnung?**

[[Animation m8-anzahl]]

[[Klick]]

> **Diskriminante**
> ~ D = b² − 4ac
> | D | Gleichung | Parabel |
> | D > 0 | zwei Lösungen | zwei Nullstellen |
> | D = 0 | eine Lösung | berührt die x-Achse |
> | D < 0 | keine reelle Lösung | keine Nullstelle |

[[Klick]]

**Für welche Werte von b hat x² + b · x + 9 = 0 genau eine Lösung?**

[[Klick]]

~ D = 0
~ b² − 4 · 1 · 9 = 0 | + 36
~ b² = 36 | ±√
~ b = ±6

Steht in der Angabe ein Parameter und wird nach der Anzahl der Lösungen gefragt, führt fast immer die Diskriminante zum Ziel.""")

A('Anwenden: Diskriminante und Vieta', ['m8-ag-qg-c', 'm8-ag-qg-vieta-param'])

T('Quadratische Funktionen', """**Was ändert sich am Graphen, wenn man a, b oder c verändert?**

[[Animation m8-parabel]]

[[Klick]]

> **Quadratische Funktion**
> ~ f(x) = a · x² + b · x + c
> | Parameter | Graph |
> | a > 0 | nach oben offen |
> | a < 0 | nach unten offen |
> | c = f(0) | Schnitt mit der y-Achse |
> | b = 0 | symmetrisch zur y-Achse, S = (0 | c) |
> Bei b = 0 ist f eine **gerade Funktion**: f(−x) = f(x).""")

T('Der Scheitel', """**Wo liegt der Scheitel von f(x) = x² − 6x + 5?**

| Weg | [[+]] Rechnung |
| Mitte der Nullstellen | Nullstellen 1 und 5, Mitte bei x = 3 |
| Scheitelformel | x = −[[b | 2a]] = [[6 | 2]] = 3 |
| Ableitung | f′(x) = 2x − 6 = 0, also x = 3 |

[[Klick]]

Die zweite Koordinate berechnet man mit f: f(3) = 9 − 18 + 5 = −4. Der Scheitel ist S = (3 | −4).

[[Klick]]

> **Technologie: Scheitel**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | Funktion | f(x) := x^2 - 6x + 5 | f(x):=x^2-6x+5 | Define f(x)=x^2-6x+5 |
> | x-Wert | Löse(f'(x) = 0, x) | solve(d(f(x),x)=0,x) | solve(diff(f(x),x)=0,x) |
> | y-Wert | f(3) | f(3) | f(3) |""")

A('Anwenden: Parabeln', ['m8-fa-qf-graph', 'm8-fa-qf-bruecke'])
A(MT, ['m8-ag-mt-qg-keine', 'm8-fa-mt-t2-brunnen'])
PFAD('quadratisch', 'Quadratische Gleichungen und Funktionen',
     'Lösungswege, Diskriminante, Satz von Vieta, Parabel mit a, b, c und Scheitel (AG 2.3, FA 4.3).',
     ['m-qg-diskr', 'm8-ag-hue-qg-text', 'm8-ag-qg-nullst2', 'm8-ag-hue-qg-vieta', 'm8-ag-qg-faelle-2aus5', 'm8-fa-qf-zuord-m',
      'm8-fa-pk-wurf-modell', 'm8-ag-pk-qg-param', 'm8-fa-kontext-blobbing', 'm8-fa-pk-steinwurf', 'm8-fa-qf-tr-eis'], v=11, pkv=5,
     neu='Fassung 11: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. ' + NEU,
     pkneu='Fassung 5: „Gleichung zu zwei Lösungen“ hat andere Lösungen als das Beispiel zum Satz von Vieta im Lernpfad. ' + PKNEU)

# ---------------------------------------------------------------- 5 Potenz- und Polynomfunktionen
T('Potenzfunktionen', """[[Bild pot-typen]]

**Man verdoppelt x. Was passiert mit f(x)?**

| Funktion | [[+]] f(x) wird |
| f(x) = 3 · x² | mal 2² = 4 |
| f(x) = 0,5 · x³ | mal 2³ = 8 |
| f(x) = [[6 | x]] = 6 · x⁻¹ | mal 2⁻¹ = [[1 | 2]] |
| f(x) = √x = x[[^1/2]] | mal √2 |

[[Klick]]

> **Potenzfunktion**
> ~ f(x) = a · xᶻ
> Wird x mit k multipliziert, wird f(x) mit kᶻ multipliziert.
> | z | Graph |
> | gerade | gerade Funktion, symmetrisch zur y-Achse |
> | ungerade | ungerade Funktion, symmetrisch zum Ursprung |
> | negativ | zwei Äste, bei x = 0 nicht definiert |""")

T('Indirekte Proportionalität', """**Was haben die beiden Rechtecke gemeinsam?**

[[Animation m8-hyperbel]]

[[Klick]]

> **Indirekte Proportionalität**
> ~ f(x) = [[c | x]] = c · x⁻¹
> Doppeltes x, halbes f(x).
> Das Produkt ist immer gleich:
> ~ x · f(x) = c

[[Klick]]

**Welche der beiden Tabellen gehört zu einer indirekten Proportionalität?**

| x | 2 | 4 | 8 |
| f(x) | 12 | 6 | 3 |
| g(x) | 12 | 10 | 6 |

[[Klick]]

Nur f: Das Produkt x · f(x) ist immer 24. Bei g sind die Produkte 24, 40 und 48. „Je mehr, desto weniger“ allein reicht also nicht.""")

A('Anwenden: Potenzen und indirekte Proportionalität', ['m8-fa-pot-licht', 'm8-fa-ip-terme'])

g_poly = {'x': 'x', 'y': 'f(x)', 'xmin': -3, 'xmax': 3, 'ymin': -4, 'ymax': 4, 'xstep': 1, 'ystep': 1, 'neben': True,
          'kurven': [{'name': 'f', 'f': '0.5*x^3-2*x', 'von': -2.65, 'bis': 2.65}]}
T('Polynomfunktionen', """**Was verrät der Term f(x) = 0,5 · x · (x − 2) · (x + 2)?**

[[Grafik 1]]

| Eigenschaft | [[+]] hier |
| Grad | 3, denn ausmultipliziert beginnt der Term mit 0,5x³ |
| Nullstellen | 0, 2 und −2 |
| Extremstellen | zwei |
| Wendestellen | eine |

[[Klick]]

> **Polynomfunktion vom Grad n**
> | Stellen | Anzahl |
> | Nullstellen | höchstens n |
> | Extremstellen | höchstens n − 1 |
> | Wendestellen | höchstens n − 2 |
> Ungerader Grad: mindestens eine Nullstelle.
> **Produktform** mit den Nullstellen x₁, x₂, …:
> ~ f(x) = a · (x − x₁) · (x − x₂) · …
> a bekommt man aus einem weiteren Punkt.

**Querverbindung:** Beim Ableiten wird der Grad um 1 kleiner. f′ hat also höchstens n − 1 Nullstellen, darum hat f höchstens n − 1 Extremstellen.

[[Klick]]

> **Technologie: Polynomfunktion**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | ausmulti­plizieren | Multipliziere(0.5x * (x - 2) * (x + 2)) | expand(0.5x*(x-2)*(x+2)) | expand(0.5x*(x-2)*(x+2)) |
> | Nullstellen | Löse(0.5x^3 - 2x = 0, x) | solve(0.5x^3-2x=0,x) | solve(0.5x^3-2x=0,x) |""", [g_poly])

A('Anwenden: Polynomfunktionen', ['m8-fa-poly-graph4', 'm8-fa-poly-2aus5'])
A(MT, ['m8-fa-mt-poly-term', 'm8-fa-mt-t2-gewinn'])
PFAD('polynome', 'Potenz- und Polynomfunktionen',
     'Potenzfunktionen, indirekte Proportionalität, Polynomfunktionen: Grad, Nullstellen, Extrem- und Wendestellen (FA 3, FA 4).',
     ['m-ip-graph', 'm8-fa-hue-poly-graph', 'm8-fa-hue-wuerfel', 'm8-fa-hue-poly-nullst', 'm8-fa-pot-ab', 'm8-fa-pot-zuord-m', 'm8-fa-pk-poly-tabelle',
      'm8-fa-pk-poly-graph-werte', 'm8-fa-pk-poly-param', 'm8-fa-pk-schaukelstuhl', 'm8-fa-kontext-bus'], v=10, pkv=4,
     neu='Fassung 10: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. ' + NEU)

# ---------------------------------------------------------------- 6 Exponentialfunktionen, Wachstum und Zerfall
T('Linear oder exponentiell?', """**Was passiert mit dem Funktionswert, wenn x um 1 oder um 7 größer wird?**

[[Klick]]

[[Spalten Linie]]

**Linear:** f(x) = k · x + d

[[Bild m8-tab-lin]]

[[Bild m8-graph-lin]]

[[Spalte]]

**Exponentiell:** f(x) = c · aˣ

[[Bild m8-tab-exp]]

[[Bild m8-graph-exp]]

[[/Spalten]]

[[Klick]]

> **Linear oder exponentiell?**
> **Linear:** In gleichen Zeiten gleiche absolute Änderung, es kommt immer derselbe Betrag dazu.
> **Exponentiell:** In gleichen Zeiten gleiche relative Änderung, es wird immer mit demselben Faktor multipliziert.

**Andere Buchstaben:** In Maturaaufgaben steht oft f(t) = a · bᵗ. Dann ist a der Startwert und b der Faktor.""")

T('Faktor und Prozent', """**Wie groß ist der Faktor a pro Jahr?**

| Änderung | [[+]] Faktor |
| 7 % mehr pro Jahr | a = 1,07 |
| 3 % weniger pro Jahr | a = 0,97 |
| 20 % mehr in 4 Jahren | a⁴ = 1,2, also a = ⁴√1,2 ≈ 1,047 |

[[Klick]]

> **Faktor a und Basis e**
> ~ c · aˣ = c · e[[^λ · x]]
> ~ a = e[[^λ]]
> ~ λ = ln(a)
> λ > 0: Wachstum, λ < 0: Abnahme""")

A('Anwenden: Faktor und Prozent', ['m8-fa-exp-param', 'm8-fa-exp-zehn'])

g_handy = {'kl': 'halbwert', 'x': 't in Jahren', 'y': 'W(t) in €', 'xmin': 0, 'xmax': 8, 'ymin': 0, 'ymax': 900, 'xstep': 1, 'ystep': 100, 'neben': True,
           'kurven': [{'name': 'W', 'f': '800*0.5^(x/2)', 'at': 150}],
           'marken': [{'x': 0, 'y': 800, 't': '800 €', 'pos': 'r'}, {'x': 2, 'y': 400, 't': '400 €', 'pos': 'or'}, {'x': 4, 'y': 200, 't': '200 €', 'pos': 'or'}]}
T('Halbwertszeit und Verdopplungszeit', """Ein Handy kostet 800 €. Sein Wert halbiert sich alle 2 Jahre. **Wie viel ist es nach 6 Jahren wert? Wann ist es nur noch 150 € wert?**

[[Grafik 1]]

[[Klick]]

6 Jahre sind drei Halbwertszeiten: 800 · 0,5³ = 100. Nach 6 Jahren ist das Handy 100 € wert.

[[Klick]]

Für 150 € braucht man den Faktor pro Jahr:

~ a² = 0,5 | √
~ a = √0,5 ≈ 0,7071
~~
~ 800 · aᵗ = 150 | : 800
~ aᵗ = 0,1875 | ln
~ t = [[ln(0,1875) | ln(a)]] ≈ 4,83

Nach knapp 5 Jahren ist das Handy nur noch 150 € wert.

[[Klick]]

**Oder die Gleichung gleich mit Technologie lösen:**

> **Technologie: Faktor und Zeitpunkt**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | Faktor a | Löse(a^2 = 0.5, a) | solve(a^2=0.5,a) | solve(a^2=0.5,a) |
> | Zeitpunkt t | NLöse(800 * 0.5^(t/2) = 150, t) | solve(800*0.5^(t/2)=150,t) | solve(800*0.5^(t/2)=150,t) |
> Für den Faktor zählt nur die positive Lösung.

[[Klick]]

> **Halbwertszeit und Verdopplungszeit τ**
> ~ Halbwertszeit: a[[^τ]] = 0,5
> ~ Verdopplungszeit: a[[^τ]] = 2
> Beide hängen nicht vom Startzeitpunkt ab.
> Einen Zeitpunkt berechnet man mit dem Logarithmus:
> ~ aᵗ = q ⇒ t = [[ln(q) | ln(a)]]""", [g_handy])

A('Anwenden: Halbwertszeit und Verdopplungszeit', ['m8-fa-exp-tr-caesium', 'm8-fa-exp-param-t'])

T('Differenzengleichungen', """Eine Bücherei hat 500 Hörbücher. Jedes Jahr werden 40 % ausgemustert und 300 neue gekauft. **Wie viele Hörbücher sind es nach drei Jahren?**

[[Klick]]

xₙ ist die Anzahl nach n Jahren. 60 % bleiben, 300 kommen dazu:

~ xₙ₊₁ = 0,6 · xₙ + 300

| n | 0 | 1 | 2 | 3 |
| xₙ | 500 | [[+]] 600 | [[+]] 660 | [[+]] 696 |

[[Klick]]

> **Differenzengleichung**
> gibt an, wie man aus einem Wert den nächsten berechnet.
> | Gleichung | Wachstum |
> | xₙ₊₁ = xₙ + k | linear |
> | xₙ₊₁ = a · xₙ | exponentiell |
> | xₙ₊₁ = a · xₙ + b | gemischt |
> Im Gleichgewicht ändert sich nichts mehr:
> ~ x = a · x + b

[[Klick]]

**Wie viele Hörbücher sind es auf lange Sicht?**

[[Klick]]

~ x = 0,6 · x + 300 | − 0,6 · x
~ 0,4 · x = 300 | : 0,4
~ x = 750

Die Anzahl nähert sich 750.

[[Klick]]

> **Technologie: Differenzengleichung**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | x₀ bis x₁₀ | Iterationsliste(0.6x + 300, 500, 10) | 500 enter, 0.6*ans+300 enter, enter, … | Menü Zahlenfolgen, rekursiv: aₙ₊₁ = 0.6aₙ + 300, a₀ = 500 |""")

A('Anwenden: Differenzengleichungen', ['m8-an-dg-2aus5'])
A(MT, ['m8-fa-mt-exp-2aus5', 'm8-fa-mt-t2-koffein'])
PFAD('exponential', 'Exponentialfunktionen, Wachstum und Zerfall',
     'Linear oder exponentiell, Faktor und Prozent, Basis e, Halbwerts- und Verdopplungszeit, Differenzengleichungen (FA 5, AN 1.4).',
     ['m-exp-graph', 'm8-fa-exp-erkennen', 'm8-fa-hue-exp-bakterien', 'm8-fa-hue-exp-relativ', 'm8-fa-exp-eform', 'm8-fa-exp-verdopplung', 'm8-fa-exp-eig-2aus5', 'm8-fa-pk-tee-modell',
      'm8-fa-pk-exp-param', 'm8-fa-pk-exp-c14', 'm8-fa-hue-exp-t2', 'm8-fa-pk-vitamin'], v=10, pkv=5,
     neu='Fassung 10: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. ' + NEU)

# ---------------------------------------------------------------- 7 Vektoren und Geraden (2D und 3D gemeinsam)
T('Rechnen mit Vektoren', """**Was ergibt sich für [[→a]] = [[vek 2; −1; 2]] und [[→b]] = [[vek 1; 4; 1]]?** In der Ebene rechnet man gleich, nur mit zwei Koordinaten.

| gesucht | [[+]] Ergebnis |
| [[→a]] + 2 · [[→b]] | [[vek 2 + 2; −1 + 8; 2 + 2]] = [[vek 4; 7; 4]] |
| Länge von [[→a]] | √(2² + (−1)² + 2²) = √9 = 3 |
| [[→a]] · [[→b]] | 2 · 1 + (−1) · 4 + 2 · 1 = 0 |

[[Klick]]

Das Skalarprodukt ist 0, also stehen [[→a]] und [[→b]] normal aufeinander.

> **Rechnen mit Vektoren**
> ~~
> **Länge:**
> ~ |[[→a]]| = √(a₁² + a₂² + a₃²)
> **Skalarprodukt:**
> ~ [[→a]] · [[→b]] = a₁ · b₁ + a₂ · b₂ + a₃ · b₃
> ~~
> | Lage | Formel | Zeichnung |
> | normal | [[→a]] · [[→b]] = 0 | [[Skizze m8-fo-normal]] |
> | parallel | [[→b]] = r · [[→a]] | [[Skizze m8-fo-parallel]] |

[[Klick]]

> **Technologie: Vektoren**
> | gesucht | GeoGebra (Algebra) | TI-Nspire CAS | ClassPad II |
> | Vektoren | a = (2, -1, 2), b = (1, 4, 1) | a:=[2,-1,2], b:=[1,4,1] | [2,-1,2]⇒a, [1,4,1]⇒b |
> | Länge | Länge(a) | norm(a) | norm(a) |
> | Skalarprodukt | Skalarprodukt(a, b) | dotP(a,b) | dotP(a,b) |""")

T('Punkte und Vektoren', """> **Punkte und Vektoren**
> | gesucht | Formel | Zeichnung |
> | Vektor von A nach B | [[→AB]] = B − A | [[Skizze m8-fo-ab]] |
> | Abstand von A und B | |[[→AB]]| | [[Skizze m8-fo-laenge]] |
> | Mittelpunkt von AB | M = [[1 | 2]] · (A + B) | [[Skizze m8-fo-mitte]] |

[[Klick]]

Eine Drohne fliegt von A = (1 | 0 | 2) nach B = (3 | 2 | 3), in km. **Wie weit ist das? Wo ist die Mitte?**

[[Klick]]

~ [[→AB]] = [[vek 3; 2; 3]] − [[vek 1; 0; 2]] = [[vek 2; 2; 1]]
~~
~ |[[→AB]]| = √(2² + 2² + 1²) = 3
~~
~ M = [[1 | 2]] · ([[vek 1; 0; 2]] + [[vek 3; 2; 3]]) = [[vek 2; 1; 2,5]]

Der Weg ist 3 km lang, die Mitte ist der Punkt (2 | 1 | 2,5).""")

T('Parallelogramm und Quadrat', """**Wie findet man die fehlenden Eckpunkte?**

[[Spalten Linie]]

**Parallelogramm:** A, B und C gegeben

[[Bild m8-para3]]

~ D = A + [[→BC]]
~ D = [[vek 1; 2]] + [[vek 2; 2]] = [[vek 3; 4]]

[[Spalte]]

**Quadrat:** A und B gegeben

[[Bild m8-quad2]]

~ [[→AB]] = [[vek 3; 1]] ⇒ [[→n]] = [[vek −1; 3]]
~ C = B + [[→n]] = [[vek 4; 5]]
~ D = A + [[→n]] = [[vek 1; 4]]

[[/Spalten]]

[[Klick]]

> **Fehlende Eckpunkte von ABCD**
> | Figur | gegeben | Rechnung |
> | Parallelo­gramm | A, B, C | D = A + [[→BC]] |
> | Quadrat | A, B | [[→AB]] = [[vek a; b]], [[→n]] = [[vek −b; a]][[br]]C = B + [[→n]],  D = A + [[→n]] |
> Andere Kipprichtung [[→n]] = [[vek b; −a]]: Das Quadrat liegt auf der anderen Seite von AB.""")

T('Vektoren im Parkettmuster', """**Wie kommt man entlang der Seiten von A nach H, wie von N nach A?**

[[Bild parkett-weg]]

[[Klick]]

~ [[→AH]] = [[→u]] + [[→v]] + [[→u]] + [[→v]] = 2 · [[→u]] + 2 · [[→v]]
~ [[→NA]] = −[[→w]] − [[→v]] − [[→w]] = −[[→v]] − 2 · [[→w]]

[[Klick]]

> **Vektoren in Mustern**
> Entlang der Seiten gehen und zählen.
> Gegen die Richtung eines Vektors: **minus**
> Jeder Weg zwischen zwei Punkten ergibt denselben Vektor.""")

TEILEN = True   # Karte vom 01.01.2027, 20:14: in „Vektoren“ und „Geraden“ teilen
if TEILEN:
    A('Anwenden: Vektoren', ['m8-ag-vek-foodtruck', 'm8-ag-vek-korb', 'm8-ag-vek-quadrat', 'm8-ag-vek-muster'])
    A(MT, ['m8-ag-mt-para', 'm8-ag-mt-quadrat'])
    PFAD('vektoren', 'Vektoren',
         'Vektoren in Ebene und Raum gemeinsam: Länge, Skalarprodukt, Punkte, Parallelogramm, Quadrat und Parkettmuster (AG 3.1 bis 3.3, 3.5).',
         ['m8-ag-hue-vek-laenge', 'm8-ag-vek-normal-a', 'm8-ag-vek-normal3d', 'm8-ag-vek-parallelogramm', 'm8-ag-hue-vek-zuord', 'm8-ag-mt-vek-dreieck', 'm8-ag-pk-pyramide'], v=17, pkv=7,
     neu='Fassung 17: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. ' + NEU)
else:
    A('Anwenden: Vektoren', ['m8-ag-vek-foodtruck', 'm8-ag-vek-quadrat', 'm8-ag-vek-muster'])

T('Geraden in Parameterform', """**Wie kommt man zu jedem Punkt der Geraden g?**

[[Bild m8-gerade]]

[[Klick]]

> **Parameterdarstellung**
> in der Ebene und im Raum
> ~ g: X = P + t · [[→r]]
> **durch zwei Punkte A und B:**
> ~ g: X = A + t · [[→AB]]
> **Bewegung:** [[→r]] ist der Geschwindigkeitsvektor [[→v]], seine Länge die Geschwindigkeit. Nicht kürzen!""")

T('Geraden in der Ebene (2D)', """[[Bild kd-richtung]]

**Wie beschreibt man die Gerade g?**

[[Klick]]

> **Darstellungen einer Geraden in der Ebene**
> | Darstellung | man braucht | Formel, Beispiel g |
> | Lineare Funktion | k und d | y = k · x + d[[br]]y = 0,75 · x + 6 |
> | Parameter­form | Punkt P, Richtungs­vektor [[→r]] | X = P + t · [[→r]][[br]]X = [[vek 0; 6]] + t · [[vek 4; 3]] |
> | Normal­vektorform | Punkt P, Normal­vektor [[→n]] | [[→n]] · X = [[→n]] · P[[br]][[vek 3; −4]] · X = [[vek 3; −4]] · [[vek 0; 6]] |
> | Gleichung | Punkt P, [[→n]] = [[vek a; b]] | a · x + b · y = c[[br]]3x − 4y = −24 |
> **Von k zu [[→r]]:** [[→r]] = [[vek 1; k]], hier [[vek 1; 0,75]] ∥ [[vek 4; 3]]
> **Von [[→r]] zu [[→n]]:** Koordinaten vertauschen, bei einer das Vorzeichen ändern (kippen)
> Im Raum gibt es nur die Parameterform.""")

T('Punkt und Gerade', """**Liegt der Punkt Q = (12 | 15) auf der Geraden g von vorhin?** Das geht mit jeder Darstellung:

| Darstellung von g | [[+]] Q einsetzen |
| y = 0,75 · x + 6 | 0,75 · 12 + 6 = 15 ✓ |
| 3x − 4y = −24 | 3 · 12 − 4 · 15 = −24 ✓ |
| X = [[vek 0; 6]] + t · [[vek 4; 3]] | I: 12 = 4t ⇒ t = 3[[br]]II: 15 = 6 + 3t ⇒ t = 3 ✓ |

[[Klick]]

Q liegt auf g.

> **Liegt ein Punkt auf der Geraden?**
> ~~
> **in der Ebene (2D)**
> in eine Darstellung einsetzen
> Die Gleichung muss stimmen.
> ~~
> **im Raum (3D)**
> in die Parameterform einsetzen
> dreimal dasselbe t
> ~~
> [[Skizze wk-punkt]]""")

T('Lage zweier Geraden in der Ebene (2D)', """**Wie können zwei Geraden in der Ebene liegen?**

[[Klick]]

> **Lage zweier Geraden in der Ebene (2D)**
> ~~
> **schneidend**
> [[Skizze wk-schneidend]]
> Richtungen nicht parallel
> ~~
> **parallel und verschieden**
> [[Skizze wk-parallel]]
> Richtungen parallel,
> ohne gemeinsamen Punkt
> ~~
> **ident**
> [[Skizze wk-ident]]
> Richtungen parallel,
> mit gemeinsamem Punkt

[[Klick]]

**Wie liegen g: y = 0,75 · x + 6 und h: X = [[vek 4; 9]] + s · [[vek −8; −6]] zueinander?**

| Frage | [[+]] Rechnung |
| Richtungen parallel? | g hat [[vek 4; 3]], und [[vek −8; −6]] = −2 · [[vek 4; 3]] ✓ |
| Liegt (4 | 9) auf g? | 0,75 · 4 + 6 = 9 ✓ |

[[Klick]]

g und h sind ident.

**Querverbindung:** Den Schnittpunkt berechnet man mit einem System aus zwei Gleichungen.""")

A('Anwenden: Geraden in der Ebene (2D)', ['m8-ag-ger-ident', 'm8-ag-ger-kd'])

T('Lage zweier Geraden im Raum (3D)', """**Was ist im Raum anders?**

[[Bild m8-lagen3d]]

[[Klick]]

> **Lage zweier Geraden im Raum (3D)**
> | Richtungen und Probe | Lage |
> | nicht parallel, III stimmt | schneidend |
> | nicht parallel, III stimmt nicht | windschief |
> | parallel, gemeinsamer Punkt | ident |
> | parallel, kein gemeinsamer Punkt | parallel und verschieden |
> Windschiefe Geraden gibt es nur im Raum, weil dort eine dritte Gleichung stimmen muss.

[[Klick]]

**Schneiden die Geraden einander, oder sind sie windschief?**

~ g: X = [[vek 1; 0; 4]] + t · [[vek 1; 2; −1]]
~~
~ h: X = [[vek 2; 5; 1]] + s · [[vek 1; −1; 1]]

Die Richtungsvektoren sind nicht parallel. Gleichsetzen ergibt drei Gleichungen für t und s:

[[Klick]]

~ I: 1 + t = 2 + s
~ II: 2t = 5 − s
~ III: 4 − t = 1 + s

[[Klick]]

[[Spalten Linie]]

**Aus I und II: t und s berechnen**

~ I: 1 + t = 2 + s
~ II: 2t = 5 − s
~ I + II: 1 + 3t = 7 | − 1
~ 3t = 6 | : 3
~ t = 2

t = 2 in I einsetzen:

~ 1 + 2 = 2 + s | − 2
~ 1 = s

[[Spalte]]

**Mit III: kontrollieren**

~ III: 4 − t = 1 + s
~ 4 − 2 = 1 + 1
~ 2 = 2 ✓

Alle drei Gleichungen stimmen, also schneiden g und h einander. t = 2 in g einsetzen:

~ S = [[vek 1; 0; 4]] + 2 · [[vek 1; 2; −1]] = [[vek 3; 4; 2]]

Stimmt III nicht, sind g und h windschief.

[[/Spalten]]

[[Klick]]

> **Technologie: Schnittpunkt**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | t und s | Löse({1 + t = 2 + s, 2t = 5 - s, 4 - t = 1 + s}, {t, s}) | solve({1+t=2+s,2t=5-s,4-t=1+s},{t,s}) | solve({1+t=2+s,2t=5-s},{t,s}), dann die dritte Gleichung prüfen |
> Kein gemeinsamer Punkt: [[GeoGebra: GeoGebra zeigt { }.]] [[TI-Nspire: Der TI-Nspire zeigt false.]] [[ClassPad: Am ClassPad passt die Lösung nicht in die dritte Gleichung.]]""")

A('Anwenden: Geraden im Raum (3D)', ['m8-ag-ger3d-punkt', 'm8-ag-ger3d-lage'])
A(MT, ['m8-ag-mt-ger-punkt', 'm8-ag-mt-t2-schiffe'] if TEILEN else ['m8-ag-mt-quadrat', 'm8-ag-mt-ger-punkt', 'm8-ag-mt-t2-schiffe'])
if TEILEN:
    PFAD('geraden', 'Geraden in Ebene und Raum',
         'Parameterform in 2D und 3D, Darstellungen einer Geraden in der Ebene, Punkt und Gerade, Lage zweier Geraden zuerst in der Ebene, dann im Raum (AG 3.4, 3.5).',
         ['m-ger-param', 'm8-ag-ger-lage', 'm8-ag-hue-ger-normalform', 'm8-ag-vek-tr-kurse', 'm8-ag-pk-ger-param', 'm8-ag-ger-tr-faehre', 'm8-ag-kontext-billard'], v=3, pkv=1,
     neu='Fassung 3: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. ' + NEU)
else:
    PFAD('vektoren', 'Vektoren und Geraden',
         'Vektoren in Ebene und Raum, fehlende Eckpunkte, Geraden in der Ebene und im Raum, Lage zweier Geraden (AG 3).',
         ['m-ger-param', 'm8-ag-vek-korb', 'm8-ag-mt-para', 'm8-ag-mt-vek-dreieck', 'm8-ag-hue-vek-laenge', 'm8-ag-vek-normal-a', 'm8-ag-vek-normal3d', 'm8-ag-vek-parallelogramm', 'm8-ag-hue-vek-zuord', 'm8-ag-ger-lage',
          'm8-ag-hue-ger-normalform', 'm8-ag-vek-tr-kurse', 'm8-ag-pk-ger-param', 'm8-ag-ger-tr-faehre', 'm8-ag-pk-pyramide', 'm8-ag-kontext-billard'], v=13, pkv=7)

# ---------------------------------------------------------------- 8 Trigonometrie und Sinusfunktion
T('Rechtwinkeliges Dreieck', """**Wie berechnet man eine Seite, wie einen Winkel?**

[[Bild tr-ueberblick]]

[[Klick]]

> **Rechtwinkeliges Dreieck**
> | gesucht | so geht es |
> | Seite | sin, cos oder tan anschreiben und umformen |
> | Winkel | sin⁻¹, cos⁻¹ oder tan⁻¹ |
> Kein rechtwinkeliges Dreieck zu sehen? **Hilfslinie** einzeichnen.
> Tiefenwinkel und Höhenwinkel misst man von der **Waagrechten** aus.

[[Klick]]

Ein Zelt wird mit einer 2,5 m langen Schnur abgespannt. Sie bildet mit dem Boden einen Winkel von 40°. **Wie weit vom Fuß der Zeltstange steckt der Hering?**

[[Klick]]

Gegeben ist die Hypotenuse, gesucht die Ankathete von 40°:

~ cos 40° = [[x | 2,5]] | · 2,5
~ 2,5 · cos 40° = x
~ x ≈ 1,92

Der Hering steckt etwa 1,92 m vom Fuß der Zeltstange entfernt.""")

T('Steigung und Steigungswinkel', """**Wie hängen Steigung und Steigungswinkel zusammen?**

[[Animation m8-steigung]]

[[Klick]]

> **Steigung und Steigungswinkel**
> ~ k = [[Δy | Δx]] = tan φ
> ~ φ = tan⁻¹(k)
> Eine Steigung von p % bedeutet k = [[p | 100]].

[[Klick]]

**Wie groß ist der Steigungswinkel einer Straße mit 12 % Steigung?**

[[Klick]]

~ φ = tan⁻¹(0,12) ≈ 6,8°

**Querverbindung:** Die Ableitung ist die Steigung der Tangente. Für ihren Steigungswinkel gilt tan φ = f′(x).

[[Klick]]

> **Technologie: Winkelfunktionen**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | 2,5 · cos 40° | 2.5 * cos(40°) | 2.5*cos(40) | 2.5*cos(40) |
> | tan⁻¹(0,12) in Grad | atand(0.12) | tan⁻¹(0.12) | tan⁻¹(0.12) |
> [[TI-Nspire, ClassPad: Winkel auf Grad stellen, für Sinusfunktionen auf Bogenmaß.]] [[ClassPad: Am ClassPad tippst du dazu unten in der Statusleiste auf die Winkeleinstellung.]]""")

A('Anwenden: Dreieck und Steigung', ['m8-ag-trig-turm', 'm8-ag-steig-param'])

T('Einheitskreis', """**Was liest man am Einheitskreis ab?**

[[Animation m8-einheitskreis]]

[[Klick]]

> **Einheitskreis**
> P = (cos α | sin α)
> ~ sin²α + cos²α = 1
> ~ sin(180° − α) = sin α
> ~ cos(180° − α) = −cos α

[[Klick]]

**Für welche Winkel zwischen 0° und 360° ist sin α = 0,5?**

[[Klick]]

~ α₁ = sin⁻¹(0,5) = 30°
~~
~ α₂ = 180° − 30° = 150°

Für 30° und für 150°: Beide Punkte liegen gleich hoch.""")

A('Anwenden: Einheitskreis', ['m8-ag-ek-quadrant'])

T('Sinusfunktion', """**Was ändert sich am Graphen, wenn man r oder ω verändert?**

[[Bild m8-sin-allg]]

[[Klick]]

> **Allgemeine Sinusfunktion**
> ~ f(t) = r · sin(ω · t)
> | Größe | Bedeutung |
> | r | Amplitude, größter Funktionswert |
> | ω | Schwingungen in [0; 2π] |
> | T = [[2π | ω]] | Periode: je größer ω, desto kürzer |
> **Ableitungen:**
> ~ (sin x)′ = cos x
> ~ (cos x)′ = −sin x

**Andere Buchstaben:** In Maturaaufgaben steht oft f(x) = a · sin(b · x). Dann ist a die Amplitude, und b hat die Rolle von ω.

[[Klick]]

Ein Pendel braucht für eine Schwingung 3 Sekunden und schlägt 4 cm weit aus. **Welche Sinusfunktion passt dazu?**

[[Klick]]

~ ω = [[2π | T]] = [[2π | 3]] ≈ 2,09

f(t) = 4 · sin(2,09 · t), mit t in Sekunden und f(t) in Zentimetern.""")

A('Anwenden: Sinusfunktion', ['m8-fa-sin-param', 'm8-fa-sin-allg'])
A(MT, ['m8-ag-mt-trig-skizze', 'm8-fa-mt-sin-ableitung', 'm8-ag-mt-t2-seilbahn'])
PFAD('trigonometrie', 'Trigonometrie und Sinusfunktion',
     'Rechtwinkeliges Dreieck, Steigungswinkel, Einheitskreis, allgemeine Sinusfunktion und ihre Ableitung (AG 4, FA 6).',
     ['m-trig-tan', 'm8-ag-trig-damm', 'm8-ag-hue-trig-baum', 'm8-fa-hue-sin-ableitung', 'm8-ag-pk-ek-param', 'm8-fa-pk-sin-tangente', 'm8-ag-pk-warte',
      'm8-fa-pk-sin-param'], v=13, pkv=5,
     neu='Fassung 13: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. ' + NEU)

# ---------------------------------------------------------------- 9 Änderungsraten und Ableitung
g_stadt = {'x': 't in Jahren ab 2020', 'y': 'Einwohner:innen', 'xmin': 0, 'xmax': 6, 'ymin': 19000, 'ymax': 24000, 'xstep': 1, 'ystep': 1000,
           'kurven': [{'name': 'P', 'f': '20000+200*x+80*x^2', 'at': 190}, {'p': [[0, 20000], [5, 23000]], 'farbe': ROT, 'strich': '7 5'},
                      {'p': [[0, 20000], [5, 20000], [5, 23000]], 'farbe': GRUEN, 'strich': ''}],
           'marken': [{'x': 2.5, 'y': 20000, 't': 'Δt = 5', 'pos': 'u', 'punkt': False}, {'x': 5, 'y': 21500, 't': 'ΔP', 'pos': 'r', 'punkt': False}]}
T('Änderungsmaße', """2020 hatte eine Stadt 20 000 Einwohner:innen, 2025 waren es 23 000. **Wie gibt man diese Änderung an?**

[[Grafik 1]]

[[Klick]]

> **Änderungsmaße im Intervall [a; b]**
> | Maß | Formel und Beispiel |
> | absolute Änderung | f(b) − f(a)[[br]]23 000 − 20 000 = 3 000 Personen |
> | relative Änderung | [[f(b) − f(a) | f(a)]][[br]][[3 000 | 20 000]] = 0,15 = 15 % |
> | mittlere Änderungs­rate, **Differenzen­quotient** | [[f(b) − f(a) | b − a]][[br]][[3 000 | 5]] = 600 Personen pro Jahr |
> **Lineares Wachstum:** in gleichen Zeiten gleiche absolute Änderung
> **Exponentielles Wachstum:** in gleichen Zeiten gleiche relative Änderung""", [g_stadt])

A('Anwenden: Änderungsmaße', ['m8-an-ae-zuord'])

T('Mittlere und momentane Änderungsrate', """[[Spalten Linie]]

**Mittlere Änderungsrate**

[[Bild ae-sekante]]

Steigung der **Sekante**

[[Spalte]]

**Momentane Änderungsrate**

[[Bild m8-tangente]]

Steigung der **Tangente**

[[/Spalten]]

> **Ableitung: momentane Änderungsrate, Differenzialquotient**
> ~ f′(a) = [[lim b → a]] [[f(b) − f(a) | b − a]]
> ~ = [[lim Δx → 0]] [[Δf | Δx]]
> Rückt b immer näher an a, wird aus der Sekante die Tangente.
> **Einheit von f′:** Einheit von f pro Einheit von x

[[Klick]]

K(t) ist die Temperatur eines Kaffees in °C, t die Zeit in Minuten. **Was bedeutet K′(5) = −3?**

[[Klick]]

Nach 5 Minuten nimmt die Temperatur momentan um 3 °C pro Minute ab.""")

T('Weg, Geschwindigkeit, Beschleunigung', """> **Weg, Geschwindigkeit, Beschleunigung**
> [[Bild m8-sva]]
> **Weg im Intervall [a; b]:**
> ~ s[[_ a bis b]] = [[∫ a bis b]] v(t) dt
> ~ = s(b) − s(a)

s(t) ist der Weg in Metern, t die Zeit in Sekunden. **Was geben die Ausdrücke an?**

| Ausdruck | [[+]] Bedeutung |
| s(10) − s(4) | Weg zwischen t = 4 und t = 10 in m |
| [[s(10) − s(4) | 6]] | mittlere Geschwindigkeit in m/s |
| [[1 | 6]] · [[∫ 4 bis 10]] v(t) dt | auch mittlere Geschwindigkeit in m/s (Weg durch Zeit) |
| s′(4) | momentane Geschwindigkeit nach 4 s in m/s |
| s″(4) | Beschleunigung nach 4 s in m/s² |""")

A('Anwenden: Ableitung deuten', ['m8-an-dq-graph', 'm8-an-abl-deuten'])

T('Ableitungsregeln', """> **Ableitungsregeln**
> | f(x) | f′(x) |
> | a · xⁿ | a · n · xⁿ⁻¹ |
> | [[1 | x]] = x⁻¹ | −x⁻² = −[[1 | x²]] |
> | √x = x[[^1/2]] | [[1 | 2]] · x[[^−1/2]] = [[1 | 2√x]] |
> | sin(k · x) | k · cos(k · x) |
> | cos(k · x) | −k · sin(k · x) |
> | e[[^k · x]] | k · e[[^k · x]] |
> Summen leitet man gliedweise ab.
> Ein Faktor bleibt stehen, eine Konstante allein fällt weg.

[[Klick]]

**Wie lautet die Ableitung von f(x) = 4x³ + 2 · sin(3x) + 7?**

[[Klick]]

f′(x) = 12x² + 6 · cos(3x)

[[Klick]]

> **Technologie: Ableitung**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | Funktion | f(x) := 4x^3 + 2sin(3x) + 7 | f(x):=4x^3+2*sin(3*x)+7 | Define f(x)=4x^3+2sin(3x)+7 |
> | Ableitung | f'(x) | d(f(x),x) | diff(f(x),x) |
> | Steigung bei 2 | f'(2) | d(f(x),x)∣x=2 | diff(f(x),x,1,2) |
> Winkel im Bogenmaß: [[GeoGebra: GeoGebra rechnet ohne Gradzeichen von selbst so.]] [[TI-Nspire: TI-Nspire auf RAD stellen.]] [[ClassPad: Am ClassPad unten in der Statusleiste Rad einstellen.]]

[[Klick]]

**Querverbindung:** Bei f(x) = c · e[[^λ · x]] ist f′(x) = λ · f(x). Die momentane Änderungsrate ist also direkt proportional zum Bestand.""")

A('Anwenden: Ableitungsregeln', ['m8-an-abl-param', 'm8-an-regeln-allg'])
A(MT, ['m8-an-mt-dq-grenze', 'm8-an-mt-t2-oel'])
PFAD('ableitung', 'Änderungsraten und Ableitung',
     'Absolute und relative Änderung, Differenzen- und Differenzialquotient, Ableitung deuten, Ableitungsregeln (AN 1.1 bis 1.3, AN 2.1).',
     ['m8-an-relativ', 'm8-an-dq-temp', 'm8-an-mt-speicher-2aus5', 'm6-d-potenz', 'm6-ae-2aus5', 'm6-ar-st-2aus5', 'm6-w-deuten', 'm6-ae-bevoelkerung', 'm8-an-pk-dq-param',
      'm8-fa-pk-gezeiten', 'm8-an-pk-autofahrt'], v=12, pkv=5,
     neu='Fassung 12: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. ' + NEU)

# ---------------------------------------------------------------- 10 Kurvendiskussion
T('Monotonie und Krümmung', """**Was verraten f′ und f″ über den Wanderweg f(x) = −25x³ + 150x²?**

[[Bild kd-weg]]

[[Klick]]

> **Monotonie und Krümmung**
> | Vorzeichen | Graph von f | Zeichnung |
> | f′(x) > 0 | steigt | [[Skizze m8-fo-steigt]] |
> | f′(x) < 0 | fällt | [[Skizze m8-fo-faellt]] |
> | f″(x) > 0 | links­gekrümmt (positiv) | [[Skizze m8-fo-links]] |
> | f″(x) < 0 | rechts­gekrümmt (negativ) | [[Skizze m8-fo-rechts]] |""")

T('Besondere Punkte berechnen', """> **Besondere Punkte**
> | Punkt | Bedingung | Zeichnung |
> | Hochpunkt | f′(x) = 0, f″(x) < 0 | [[Skizze m8-fo-hoch]] |
> | Tiefpunkt | f′(x) = 0, f″(x) > 0 | [[Skizze m8-fo-tief]] |
> | Wende­punkt | f″(x) = 0, f″ wechselt das Vorzeichen | [[Skizze m8-fo-wende]] |
> | Sattel­punkt | Wendepunkt mit f′(x) = 0 | [[Skizze m8-fo-sattel]] |
> Ist f″(x) = 0 und f‴(x) ≠ 0, wechselt f″ dort sicher das Vorzeichen.
> Die zweite Koordinate berechnet man immer mit f.

[[Klick]]

**Wo sind der Gipfel und die steilste Stelle des Wegs f(x) = −25x³ + 150x²?**

[[Klick]]

[[Spalten Linie]]

**Gipfel:**

~ f′(x) = −75x² + 300x = 0
~ x · (−75x + 300) = 0
~ x = 0 oder x = 4

f″(4) = −300 < 0, also ist bei x = 4 der Hochpunkt H = (4 | 800).

[[Spalte]]

**Steilste Stelle:**

~ f″(x) = −150x + 300 = 0
~ x = 2

Dort liegt der Wendepunkt W = (2 | 400). Die Steigung ist f′(2) = 300.

[[/Spalten]]

[[Klick]]

> **Technologie: besondere Punkte**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | Funktion | f(x) := -25x^3 + 150x^2 | f(x):=-25x^3+150x^2 | Define f(x)=-25x^3+150x^2 |
> | Extremstellen | Löse(f'(x) = 0, x) | solve(d(f(x),x)=0,x) | solve(diff(f(x),x)=0,x) |
> | Wendestellen | Löse(f''(x) = 0, x) | solve(d(f(x),x,2)=0,x) | solve(diff(f(x),x,2)=0,x) |
> | Hochpunkt bei 4? | f''(4), f(4) | d(f(x),x,2)∣x=4, f(4) | diff(f(x),x,2,4), f(4) |""")

A('Anwenden: Bedingungen lesen', ['m8-an-poly3-punkte'])

T('Der Graph von f und der Graph von f′', """**Was ist f′ dort, wo f einen Hochpunkt hat?**

[[Bild m8-new]]

[[Klick]]

Dort hat f′ eine Nullstelle: Die Tangente ist waagrecht.

> **Der NEW-Trick**
> **N**ullstelle, **E**xtremstelle, **W**endestelle rücken beim Ableiten um einen Platz nach rechts.
> | f | **N** | **E** | **W** | |
> | f′ | | **N** | **E** | **W** |
> f steigt, wo f′ > 0 ist. f fällt, wo f′ < 0 ist.
> Wechselt f′ von + nach −, hat f ein Maximum, von − nach + ein Minimum.

**Matura-Tipp:** Zuerst nachsehen, welcher Graph abgebildet ist, der von f oder der von f′.""")

A('Anwenden: Vom Graphen von f′ zu f', ['m8-an-fstrich-parabel'])

T('Eigenschaften in Gleichungen übersetzen', """> **Eigenschaften und Gleichungen**
> | Eigenschaft von f | Gleichung |
> | Der Graph geht durch P = (a | b). | f(a) = b |
> | a ist eine Nullstelle. | f(a) = 0 |
> | a ist eine Extremstelle. | f′(a) = 0 |
> | a ist eine Wendestelle. | f″(a) = 0 |
> | Die Tangente bei a hat die Steigung k. | f′(a) = k |
> Ein Polynom vom Grad n hat n + 1 Koeffizienten. So viele Gleichungen braucht man.

[[Klick]]

**Wie lautet f(x) = a · x² + b · x + c mit f(0) = 1 und dem Hochpunkt H = (2 | 5)?**

[[Klick]]

~ I: f(0) = c = 1
~ II: f(2) = 4a + 2b + c = 5
~ III: f′(2) = 4a + b = 0

[[Klick]]

c = 1 in II einsetzen:

~ II: 4a + 2b = 4
~ III: 4a + b = 0
~ II − III: b = 4

b = 4 in III ergibt a = −1, also f(x) = −x² + 4x + 1.

[[Klick]]

> **Technologie: Funktion aus Eigenschaften**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | Ansatz | f(x) := a*x^2 + b*x + c | f(x):=a*x^2+b*x+c, g(x):=d(f(x),x) | Define f(x)=a*x^2+b*x+c, Define g(x)=diff(f(x),x) |
> | a, b und c | Löse({f(0) = 1, f(2) = 5, f'(2) = 0}, {a, b, c}) | solve({f(0)=1,f(2)=5,g(2)=0},{a,b,c}) | solve({f(0)=1,f(2)=5,g(2)=0},{a,b,c}) |""")

A('Anwenden: Bedingungen aufstellen', ['m8-an-bed-zuord', 'm8-an-wp-aufstellen'])
A(MT, ['m8-an-param-extrem', 'm8-an-mt-sattel', 'm8-an-mt-t2-kosten'])
PFAD('kurvendiskussion', 'Kurvendiskussion',
     'Monotonie, Krümmung, Extrem- und Wendepunkte, Graph von f und f′, Funktionen aus Eigenschaften (AN 3.2, AN 3.3).',
     ['m8-an-max-2aus5', 'm-d-graph-achsen', 'm8-an-hue-wende', 'm8-an-hue-fstrich-tab', 'm8-an-vzw-luecke', 'm8-an-stamm-graph', 'm8-an-pk-kd-param',
      'm8-an-kd-tr-medikament', 'm6-t2-rad', 'm8-an-pk-skatepark'], v=12, pkv=4,
     neu='Fassung 12: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 11: Beim Aufstellen der Gleichungen steht die Gleichungskette wie in den früheren Modulen, zum Beispiel II: f(2) = 4a + 2b + c = 5. ' + NEU)

# ---------------------------------------------------------------- 11 Integral
T('Stammfunktion', """> **Stammfunktion**
> F ist Stammfunktion von f:
> ~ F′(x) = f(x)
> ~ ∫ f(x) dx = F(x) + C
> | f(x) | F(x) |
> | xⁿ mit n ≠ −1 | [[xⁿ⁺¹ | n + 1]] |
> | [[1 | x]] | ln(x) für x > 0 |
> | eˣ | eˣ |
> | sin(x) | −cos(x) |
> | cos(x) | sin(x) |
> | f(k · x) | [[1 | k]] · F(k · x) |

[[Klick]]

Ein Boot fährt mit v(t) = 2t + 3 (t in Sekunden, v(t) in m/s). Am Anfang ist es 5 m vom Steg entfernt. **Wie weit ist es nach t Sekunden vom Steg entfernt?**

[[Klick]]

~ s(t) = ∫ (2t + 3) dt = t² + 3t + C
~~
~ s(0) = 5 ⇒ C = 5

s(t) = t² + 3t + 5. Erst die **Anfangsbedingung** s(0) = 5 legt C fest.""")

A('Anwenden: Stammfunktion', ['m8-an-stamm-xmax'])

T('Bestimmtes Integral', """> **Bestimmtes Integral**
> ~~
> ~> [[∫ a bis b]] f(x) dx
> ~ = [[Strich]] F(x) [[Strich a bis b]]
> ~ = F(b) − F(a)
> Flächen unter der x-Achse zählen negativ.
> **Näherung:** Summe aller f(x) · Δx
> ~~
> [[Skizze bi-allg]]

[[Klick]]

> **Rechenregeln**
> ~~
> | Regel | Formel |
> | Faktor | [[∫ a bis b]] c · f(x) dx [[br]]= c · [[∫ a bis b]] f(x) dx |
> | Summe | [[∫ a bis b]] (f(x) + g(x)) dx [[br]]= [[∫ a bis b]] f(x) dx + [[∫ a bis b]] g(x) dx |
> | Intervall teilen | [[∫ a bis c]] f(x) dx [[br]]= [[∫ a bis b]] f(x) dx + [[∫ b bis c]] f(x) dx |
> ~~
> [[Skizze m8-int-teil]]""")

g_fl = {'kl': 'intfl', 'x': 'x', 'y': 'f(x)', 'xmin': -1, 'xmax': 3, 'ymin': -2, 'ymax': 4, 'xstep': 1, 'ystep': 1, 'neben': True,
        'kurven': [{'name': 'f', 'f': 'x^2-1', 'von': -0.5, 'bis': 2.1,
                    'fuell': [{'von': 0, 'bis': 1, 'farbe': ROT, 'deck': 0.3}, {'von': 1, 'bis': 2, 'farbe': GRUEN, 'deck': 0.35}]}]}
T('Fläche oder Integral?', """**Ist der Flächeninhalt der gefärbten Flächen gleich dem Integral von f(x) = x² − 1 von 0 bis 2?**

[[Grafik 1]]

[[Klick]]

Nein. Mit Technologie:

**Integral:**

~ [[∫ 0 bis 2]] (x² − 1) dx = [[2 | 3]]

**Flächeninhalt:** Zuerst die Nullstelle berechnen.

~ f(x) = 0 ⇒ x² − 1 = 0 ⇒ x₁ = −1, x₂ = 1

Zwischen 0 und 2 liegt nur x = 1. Dort wird geteilt:

~ A = [[Betrag]] [[∫ 0 bis 1]] (x² − 1) dx [[/Betrag]] + [[∫ 1 bis 2]] (x² − 1) dx
~ = [[2 | 3]] + [[4 | 3]] = 2

Beim Integral wird die rote Fläche abgezogen, beim Flächeninhalt kommt sie dazu.

> **Flächeninhalt**
> Beim Integrieren zählen Flächen unter der x-Achse **negativ**. Deshalb der Betrag.
> ~~
> **Mit der x-Achse:** f(x) = 0 lösen, an der Nullstelle n teilen
> ~ A = [[Betrag]] [[∫ a bis n]] f(x) dx [[/Betrag]] + [[∫ n bis b]] f(x) dx
> [[Skizze m8-fl-achse]]
> ~~
> **Zwischen zwei Graphen:** Oberfunktion − Unterfunktion
> ~ A = [[∫ a bis b]] (f(x) − g(x)) dx
> [[Skizze fb-zwischen]]

[[Klick]]

> **Technologie: Integral und Fläche**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | Integral | Integral(x^2 - 1, 0, 2) | ∫(x^2-1,x,0,2) | ∫(x^2-1,x,0,2) |
> | Nullstelle | Löse(x^2 - 1 = 0, x) | solve(x^2-1=0,x) | solve(x^2-1=0,x) |
> | Fläche | abs(Integral(x^2 - 1, 0, 1)) + Integral(x^2 - 1, 1, 2) | abs(∫(x^2-1,x,0,1))+∫(x^2-1,x,1,2) | abs(∫(x^2-1,x,0,1))+∫(x^2-1,x,1,2) |""", [g_fl])

A('Anwenden: Integral und Fläche', ['m8-an-int-ftab', 'm8-an-int-naeherung', 'm8-an-int-flaechen'])

g_rad = {'kl': 'radweg', 'x': 't in s', 'y': 'v in m/s', 'xmin': 0, 'xmax': 6, 'ymin': 0, 'ymax': 12, 'xstep': 1, 'ystep': 2, 'neben': True,
         'kurven': [{'name': 'v', 'f': '2*x', 'von': 0, 'bis': 6, 'fuell': {'von': 0, 'bis': 5, 'farbe': GRUEN, 'deck': 0.3}, 'at': 150}],
         'kasten': {'x': [3, 4], 'y': [2, 4], 'tx': '1 s', 'ty': '2 m/s', 't': '2 m'}}
T('Integral im Kontext', """Ein Rad beschleunigt aus dem Stand: v(t) = 2t. **Was bedeutet die Fläche unter dem Graphen von 0 bis 5 Sekunden?**

[[Grafik 1]]

[[Klick]]

**Schau auf die Einheit:** Meter pro Sekunde mal Sekunden ergibt Meter. Die Fläche ist der Weg:

~ [[∫ 0 bis 5]] 2t dt = 25

Das Rad fährt in den ersten 5 Sekunden 25 m weit.

[[Klick]]

> **Das Integral als verallgemeinertes Produkt**
> Ändert sich ein Faktor laufend, wird aus dem Produkt ein Integral.
> | Größe | konstant | veränderlich |
> | Weg | s = v · t | s = [[∫ a bis b]] v(t) dt |
> | Energie | E = P · t | E = [[∫ a bis b]] P(t) dt |
> | Arbeit | W = F · s | W = [[∫ a bis b]] F(s) ds |
> | Volumen | V = A · h | V = [[∫ a bis b]] A(x) dx |
> | Zufluss (Rate R) | V = R · t | V = [[∫ a bis b]] R(t) dt |

> **Mittelwert von f im Intervall [a; b]**
> ~~
> ~ m = [[1 | b − a]] · [[∫ a bis b]] f(x) dx
> Das Rechteck mit der Höhe m ist gleich groß wie die Fläche unter dem Graphen.
> ~~
> [[Skizze m8-mittel]]

[[Klick]]

**Nach wie vielen Sekunden ist das Rad 36 m weit gefahren?**

[[Klick]]

~ [[∫ 0 bis b]] 2t dt = 36 ⇒ b = 6

Nach 6 Sekunden.

> **Technologie: Grenze gesucht**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | b | Löse(Integral(2t, t, 0, b) = 36, b) | solve(∫(2t,t,0,b)=36,b) | solve(∫(2t,t,0,b)=36,b) |
> Hier zählt nur die positive Lösung.""", [g_rad])

A('Anwenden: Integral deuten', ['m8-an-int-schnee'])
A(MT, ['m8-an-mt-int-2aus5', 'm8-an-mt-t2-solar'])
PFAD('integral', 'Integral',
     'Stammfunktion, bestimmtes Integral, Flächen, Integral als verallgemeinertes Produkt (AN 3.1, AN 4.1 bis 4.3).',
     ['m8-an-stamm-bed', 'm8-an-int-regeln', 'm8-an-int-flaeche', 'm8-an-int-deuten', 'm8-an-hue-int-berechnen', 'm8-an-hue-int-weg', 'm8-an-hue-stamm-zuord', 'm8-an-pk-int-deuten', 'm8-an-int-param', 'm8-an-pk-int-param',
      'm8-an-hue-int-t2', 'm8-an-pk-silo'], v=11, pkv=4,
     neu='Fassung 11: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. ' + NEU)

# ---------------------------------------------------------------- 12 Beschreibende Statistik
g_hi = {'x': 'Fahrzeit in Minuten', 'y': 'Personen pro Minute', 'xmin': 0, 'xmax': 60, 'ymin': 0, 'ymax': 1, 'xstep': 10, 'ystep': 0.1, 'neben': True,
        'kurven': [{'p': [[10, 0], [10, 0.5], [20, 0.5], [20, 0]], 'farbe': '#1f4e9e', 'strich': ''}, {'p': [[20, 0.5], [20, 0.9], [30, 0.9], [30, 0]], 'farbe': '#1f4e9e', 'strich': ''}, {'p': [[30, 0.3], [50, 0.3], [50, 0]], 'farbe': '#1f4e9e', 'strich': ''}]}
T('Häufigkeiten und Histogramm', """**7 von 20 Studierenden kommen mit dem Bus. Welcher Winkel gehört dazu im Kreisdiagramm?**

[[Bild umfrage-diagramme]]

[[Klick]]

~ h = [[7 | 20]] = 0,35 = 35 %

~ Winkel = 0,35 · 360° = 126°

[[Klick]]

Messwerte wie Fahrzeiten fasst man zu **Klassen** zusammen. Der Flächeninhalt jeder Säule entspricht der **absoluten Häufigkeit** H. **Wie hoch sind die Säulen im Histogramm?**

[[Grafik 1]]

| Klasse | H | [[+]] Höhe der Säule |
| [10; 20[ | 5 | 5 : 10 = 0,5 |
| [20; 30[ | 9 | 9 : 10 = 0,9 |
| [30; 50[ | 6 | 6 : 20 = 0,3 |

[[Klick]]

> **Häufigkeiten**
> ~ relative Häufigkeit h = [[H | n]]
> | Diagramm | Formel | Zeichnung |
> | Kreisdiagramm | α = h · 360° | [[Skizze m8-fo-kreis]] |
> | Histogramm | Höhe = [[H | b]] oder [[h | b]] | [[Skizze m8-fo-histo]] |
> Im Histogramm entspricht der **Flächeninhalt** der Säule der absoluten Häufigkeit H oder der relativen Häufigkeit h. Das steht in der Angabe. b ist die Klassenbreite.""", [g_hi])

A('Anwenden: Histogramm', ['m8-ws-pk-histo'])

T('Mittelwert, Median und Modus', """Fünf Personen verdienen 1 500 €, 2 000 €, 2 500 €, 3 000 € und 11 000 €. **Beschreibt das arithmetische Mittel oder der Median die Gruppe besser?**

[[Bild m8-ausreisser]]

[[Klick]]

~ x̄ = [[20 000 | 5]] = 4 000 €
~~
~ Median = 2 500 €

Der Median passt besser. Das hohe Einkommen zieht das arithmetische Mittel nach oben, der Median ändert sich dadurch nicht.

> **Zentralmaße**
> | Kennzahl | Bedeutung |
> | Mittel x̄ | [[Summe aller Werte | Anzahl n]] |
> | Median | Mitte der geordneten Liste |
> | Modus | häufigster Wert |
> ~ Summe aller Werte = n · x̄""")

T('Streuung', """Max fährt mit dem Bus, Sara mit dem Auto. Beide brauchen im Mittel 20 Minuten. **Wessen Fahrzeit ist verlässlicher?**

[[Bild zweistreuung]]

[[Klick]]

Die Fahrzeiten von Max liegen näher beim Mittel. Mit Technologie: s = 2 min bei Max und s = 8 min bei Sara.

> **Varianz und Standardabweichung**
> ~ s² = [[(x₁ − x̄)² + … + (xₙ − x̄)² | n]]
> ~ s = √(s²)
> s² ist das Mittel der Abweichungsquadrate. s hat dieselbe Einheit wie die Werte.

[[Klick]]

**Was passiert mit den Kennzahlen, wenn man alle Werte verändert?**

| alle Werte | [[+]] x̄ und Median | [[++]] s |
| + c | + c | bleibt gleich |
| · k (k > 0) | · k | · k |

[[Klick]]

> **Technologie: Kennzahlen**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | Liste | w := {18, 19, 20, 21, 22} | w:={18,19,20,21,22} | {18,19,20,21,22}⇒w |
> | x̄ | Mittelwert(w) | mean(w) | mean(w) |
> | Median | Median(w) | median(w) | median(w) |
> | s | Standardabweichung(w) | stDevPop(w) | Menü Statistik: Calc, Statistik mit einer Variablen, Wert σx |
> Ergebnis: x̄ = 20, Median 20, s ≈ 1,41""")

A('Anwenden: Kennzahlen', ['m8-ws-mt-mittel-neu', 'm8-ws-median-t', 'm8-ws-stb'])

T('Boxplot', """[[Bild boxvergleich]]

**Kann man das aus den Boxplots ablesen?**

| Aussage | [[+]] ablesbar? |
| Im Winter braucht mindestens die Hälfte 30 min oder länger. | ja, der Median ist 30 min |
| Der Quartils­abstand ist im Winter größer. | ja, 20 min statt 16 min |
| Im Winter brauchen alle länger als im Herbst. | nein, einzelne Personen sieht man nicht |
| Im Herbst ist das arithmetische Mittel 24,5 min. | nein, 24,5 min ist der Median |

[[Klick]]

> **Boxplot**
> ~~
> In jedem der vier Teile liegt etwa ein Viertel der Werte.
> ~ Spannweite = Max − Min
> ~ Quartilsabstand = q₃ − q₁
> ~~
> [[Skizze m8-box]]""")

A('Anwenden: Boxplot', ['m8-ws-mt-boxvergleich'])
A(MT, ['m8-ws-mt-t2-akkus'])
PFAD('statistik', 'Beschreibende Statistik',
     'Häufigkeiten und Histogramm, Mittelwert und Median, Standardabweichung, Boxplot (WS 1.1 bis 1.4).',
     ['m8-ws-kennzahl', 'm8-ws-boxplot', 'm-stat-median', 'm8-ws-mittel-median', 'm8-ws-hue-boxplot-luecke', 'm8-ws-tr-lauf', 'm8-ws-pk-fehlend', 'm8-ws-pk-streuung', 'm8-ws-tr-verspaetung',
      'm8-ws-pk-t2-kurse', 'm8-ws-pk-t2-param'], v=12, pkv=5,
     neu='Fassung 12: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. ' + NEU)

# ---------------------------------------------------------------- 13 Wahrscheinlichkeit und Binomialverteilung
T('Baumdiagramm und Gegenereignis', """> **Wahrscheinlichkeit**
> | Regel | Formel | Zeichnung |
> | Laplace | [[günstige Ausgänge | alle Ausgänge]] | [[Skizze m8-fo-laplace]] |
> | ein Pfad | p₁ · p₂ | [[Skizze m8-fo-pfad]] |
> | mehrere Pfade | Produkte addieren | [[Skizze m8-fo-pfade]] |
> | mindestens einmal | 1 − P(keinmal) | [[Skizze m8-fo-gegen]] |
> **Viele Versuche:** Die relative Häufigkeit ist ein Schätzwert für die Wahrscheinlichkeit.

[[Klick]]

In einem Säckchen sind 3 rote und 2 blaue Kugeln. Man zieht zweimal ohne Zurücklegen. **Wie wahrscheinlich sind zwei rote Kugeln? Und wie wahrscheinlich ist mindestens eine blaue?**

[[Klick]]

[[Bild m8-ziehen]]

~ P(r, r) = [[3 | 5]] · [[2 | 4]] = [[6 | 20]] = 0,3

[[Klick]]

**Mindestens eine blaue, direkt:**

~ P = P(r, b) + P(b, r) + P(b, b)
~ = [[6 | 20]] + [[6 | 20]] + [[2 | 20]] = [[14 | 20]] = 0,7

[[Klick]]

**Einfacher mit dem Gegenereignis:**

~ P = 1 − P(r, r) = 1 − 0,3 = 0,7""")

A('Anwenden: Gegenereignis', ['m8-ws-ereignis-zuord', 'm8-ws-ziehen-n'])

T('Zufallsvariable und Erwartungswert', """Eine Runde an diesem Glücksrad kostet 2 € Einsatz. X ist die Auszahlung in Euro. **Ist das Spiel fair?**

[[Bild m8-rad-fair]]

| k | 0 | 5 | 10 |
| P(X = k) | [[+]] 0,7 | [[++]] 0,2 | [[++]] 0,1 |

[[Klick]]

~ E(X) = 0 · 0,7 + 5 · 0,2 + 10 · 0,1 = 2

Auf lange Sicht werden pro Runde 2 € ausbezahlt, genau der Einsatz. Das Spiel ist fair.

[[Klick]]

~ V(X) = (0 − 2)² · 0,7 + (5 − 2)² · 0,2 + (10 − 2)² · 0,1
~ = 11

~ σ = √11 ≈ 3,32

> **Erwartungswert und Standardabweichung**
> ~ μ = E(X) = x₁ · p₁ + x₂ · p₂ + … + xₙ · pₙ
> ~ V(X) = (x₁ − μ)² · p₁ + … + (xₙ − μ)² · pₙ
> ~ σ = √(V(X))
> **Faires Spiel:** erwartete Auszahlung = Einsatz""")

A('Anwenden: Faires Spiel', ['m8-ws-mt-fair-param'])

T('Die Binomialverteilung', """> **Binomialverteilung**
> X zählt die Erfolge bei n unabhängigen Versuchen mit gleicher Erfolgswahrscheinlichkeit p.
> Dann ist X **binomialverteilt**, kurz **X ~ Bin(n; p)**. Es gilt die **Bernoulli-Formel**:
> ~ P(X = k) = [[n über k]] · p[[^k]] · (1 − p)[[^n − k]]
> | Teil | Bedeutung |
> | [[n über k]] | so viele Möglichkeiten für k Erfolge bei n Versuchen |
> | p[[^k]] | k Erfolge |
> | (1 − p)[[^n − k]] | n − k Misserfolge |
> ~ E(X) = n · p
> ~ σ = √(n · p · (1 − p))

[[Klick]]

Ein Test hat 10 Fragen mit je 4 Antworten, nur eine ist richtig. Jemand kreuzt blind an. **Wie wahrscheinlich sind genau 2 richtige Antworten?**

[[Klick]]

X … Anzahl der richtigen Antworten bei 10 Fragen
X ~ Bin(n = 10; p = 0,25)

~ P(X = 2) = [[10 über 2]] · 0,25² · 0,75⁸
~ = 45 · 0,25² · 0,75⁸
~ ≈ 0,282

[[Klick]]

[[Animation m8-raten]]

Zu erwarten sind 10 · 0,25 = 2,5 richtige Antworten.

Die Standardabweichung ist √(10 · 0,25 · 0,75) ≈ 1,37.

Simuliere viele Tests und vergleiche die Säulen mit der Formel.""")

T('Höchstens, mindestens, wie oft?', """> **Höchstens und mindestens**
> | gesucht | Rechnung | Zeichnung |
> | höchstens a | P(X ≤ a) | [[Skizze m8-fo-hoechst]] |
> | mindestens a | 1 − P(X ≤ a − 1) | [[Skizze m8-fo-mindest]] |
> | von a bis b | P(X ≤ b) − P(X ≤ a − 1) | [[Skizze m8-fo-vonbis]] |
> ~ P(X ≥ 1) = 1 − (1 − p)ⁿ

[[Klick]]

In jeder Müslipackung steckt mit der Wahrscheinlichkeit 0,3 ein Gutschein. Eva kauft 8 Packungen. **Wie wahrscheinlich sind höchstens 2, mindestens 3 und mindestens 1 Gutschein?**

[[Klick]]

X … Anzahl der Gutscheine beim Kauf von 8 Packungen
X ~ Bin(n = 8; p = 0,3)

~ P(X ≤ 2) ≈ 0,552
~ P(X ≥ 3) = 1 − P(X ≤ 2) ≈ 0,448
~ P(X ≥ 1) = 1 − 0,7⁸ ≈ 0,942

[[Klick]]

> **Technologie: Binomialverteilung**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | P(X = 2) | Binomial(8, 0.3, 2, false) | binomPdf(8,0.3,2) | binomialPDf(2,8,0.3) |
> | P(X ≤ 2) | Binomial(8, 0.3, 2, true) | binomCdf(8,0.3,0,2) | binomialCDf(0,2,8,0.3) |
> | P(X ≥ 3) | 1 - Binomial(8, 0.3, 2, true) | binomCdf(8,0.3,3,8) | binomialCDf(3,8,8,0.3) |
> [[GeoGebra: Am einfachsten geht es mit dem **Wahrscheinlichkeitsrechner** von GeoGebra: „Binomial“ wählen, n und p eintippen.]] [[ClassPad: Am ClassPad kommt zuerst der Wert k, dann n und p. Du findest die Befehle unter Aktion › Verteilungsfunktion › Diskret.]]

[[Klick]]

**Wie viele Packungen muss man kaufen, damit man mit mindestens 99 % Wahrscheinlichkeit wenigstens einen Gutschein bekommt?**

[[Klick]]

Jetzt ist n gesucht: X ~ Bin(n; p = 0,3)

~ P(X ≥ 1) ≥ 0,99
~ 1 − 0,7ⁿ ≥ 0,99 | − 1
~ −0,7ⁿ ≥ −0,01 | · (−1)
~ 0,7ⁿ ≤ 0,01 | ln
~ n · ln(0,7) ≤ ln(0,01) | : ln(0,7)
~ n ≥ 12,9

ln(0,7) ist negativ, darum dreht sich beim Dividieren das Zeichen um.

Bei „Wie viele mindestens?“ rundet man immer auf: Es müssen mindestens 13 Packungen sein.

[[Klick]]

> **Technologie: n gesucht**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | n für 99 % | NLöse(1 - 0.7^n = 0.99, n) | solve(1-0.7^n=0.99,n) | solve(1-0.7^n=0.99,n) |""")

A('Anwenden: Binomialverteilung', ['m6-b-term', 'm8-ws-binom-erw'])
A(MT, ['m8-ws-binom-diagramm', 'm8-ws-mt-t2-kontrolle'])
PFAD('wahrscheinlichkeit', 'Wahrscheinlichkeit und Binomialverteilung',
     'Laplace, Baumdiagramm, Gegenereignis, Zufallsvariable, Erwartungswert, Bernoulli-Formel (WS 2, WS 3.1 bis 3.3).',
     ['m8-ws-gegen', 'm8-ws-binom-param', 'm8-ws-baum', 'm8-ws-hue-laplace', 'm8-ws-kc-erw', 'm6-kb-st-folgen', 'm6-b-hoechstens', 'm8-ws-pk-wuerfel', 'm8-ws-pk-mindestens', 'm8-ws-tr-ampeln',
      'm8-ws-kontext-heuschnupfen', 'm8-ws-tr-flug'], v=5, pkv=3,
     neu='Fassung 5: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. ' + NEU)

# ---------------------------------------------------------------- 14 Normalverteilung (neu ab Mai 2027)
T('Die Glockenkurve', """> **Normalverteilung X ~ N(μ; σ)**
> ~~
> symmetrisch zur Geraden x = μ
> Maximum bei μ
> Wendestellen bei μ − σ und μ + σ
> ~~
> [[Skizze nv-allg]]

[[Klick]]

**Wie ändert sich die Glockenkurve, wenn μ größer wird? Und wenn σ größer wird?**

[[Klick]]

[[Bild m8-glocke]]

Bei größerem μ wandert sie nach rechts. Bei größerem σ wird sie breiter und flacher, denn die Fläche unter der ganzen Kurve ist immer 1.

[[Klick]]

**Querverbindung:** Die Wahrscheinlichkeit ist ein Integral der Dichtefunktion f:

~ P(a ≤ X ≤ b) = [[∫ a bis b]] f(x) dx

Ein einzelner Wert hat die Wahrscheinlichkeit 0. Darum ist es egal, ob man < oder ≤ schreibt.""")

A('Anwenden: Glockenkurve', ['m8-ws-nv-ablesen'])

T('σ-Regeln', """> **σ-Regeln** (stehen in der Formelsammlung)
> ~~
> ~ P(μ − σ ≤ X ≤ μ + σ) ≈ 0,683
> ~ P(μ − 2σ ≤ X ≤ μ + 2σ) ≈ 0,954
> ~ P(μ − 3σ ≤ X ≤ μ + 3σ) ≈ 0,997
> ~~
> [[Skizze nv-sigma]]

[[Klick]]

Mehlpackungen wiegen im Mittel 500 g, die Standardabweichung ist 4 g. **Wie viel Prozent der Packungen wiegen mehr als 504 g?**

[[Klick]]

X … Masse einer Packung in g
X ~ N(μ = 500; σ = 4)

504 g ist μ + σ. Außerhalb von μ ± σ liegen 100 % − 68,3 % = 31,7 %.

Rechts davon liegt die Hälfte: Etwa 15,9 % der Packungen wiegen mehr als 504 g.""")

A('Anwenden: σ-Regeln', ['m8-ws-nv-ausdruecke', 'm8-ws-nv-flaeche'])

T('Wahrscheinlichkeit gesucht', """> **Wahrscheinlichkeit gesucht**
> | gesucht | Rechnung | Zeichnung |
> | links von a | P(X ≤ a) | [[Skizze m8-fo-nvl]] |
> | rechts von a | 1 − P(X ≤ a) | [[Skizze m8-fo-nvr]] |
> | zwischen a und b | P(X ≤ b) − P(X ≤ a) | [[Skizze m8-fo-nvz]] |

[[Klick]]

X … Masse einer Mehlpackung in g
X ~ N(μ = 500; σ = 4)

**Wie wahrscheinlich wiegt eine Packung weniger als 498 g?**

[[Animation nv8-rechner]]

[[Klick]]

~ P(X ≤ 498) ≈ 0,309

[[Klick]]

> **Technologie: Wahrscheinlichkeit gesucht**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | P(X ≤ 498) | Normal(500, 4, 498) | normCdf(−∞,498,500,4) | normCDf(−∞,498,4,500) |
> | P(X ≥ 498) | 1 - Normal(500, 4, 498) | normCdf(498,∞,500,4) | normCDf(498,∞,4,500) |
> [[GeoGebra: Oder im **Wahrscheinlichkeitsrechner** von GeoGebra: „Normal“ wählen, μ und σ eintippen.]] [[ClassPad: Achtung am ClassPad: σ steht vor μ.]]""")

T('Grenze gesucht', """X … Masse einer Mehlpackung in g
X ~ N(μ = 500; σ = 4)

**Über welcher Masse liegen nur 10 % der Packungen? In welchem symmetrischen Bereich um μ liegen 90 %?**

[[Klick]]

[[Spalten Linie]]

**Die schwersten 10 %**

[[Skizze m8-nv-k]]

~ P(X ≤ x) = 0,9
~ x ≈ 505,1

Nur 10 % der Packungen wiegen mehr als 505,1 g.

[[Spalte]]

**Der mittlere Bereich mit 90 %**

[[Skizze m8-nv-sym]]

~ P(X ≤ x₁) = 0,05 ⇒ x₁ ≈ 493,4
~ P(X ≤ x₂) = 0,95 ⇒ x₂ ≈ 506,6

90 % der Packungen wiegen zwischen 493,4 g und 506,6 g.

[[/Spalten]]

[[Klick]]

> **Technologie: Grenze gesucht**
> | gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |
> | x | InversNormal(500, 4, 0.9) | invNorm(0.9,500,4) | invNormCDf(0.9,4,500) |
> | x₁ | InversNormal(500, 4, 0.05) | invNorm(0.05,500,4) | invNormCDf(0.05,4,500) |
> Immer die Fläche **links** von der Grenze eingeben. [[ClassPad: Am ClassPad steht auch hier σ vor μ.]]""")

A('Anwenden: Technologie', ['m8-ws-nv-ausschuss'])
A(MT, ['m8-ws-mt-t2-eier'])
PFAD('normalverteilung', 'Normalverteilung',
     'Neu ab der Matura 2027: Glockenkurve, μ und σ, σ-Regeln, Wahrscheinlichkeiten und Grenzen mit Technologie (WS 3.4, WS 3.5).',
     ['m-nv-sigma', 'm8-ws-nv-param-zuord', 'm8-ws-nv-regeln', 'm8-ws-nv-technik', 'm8-ws-hue-nv-intervall', 'm8-ws-hue-nv-graph', 'm8-ws-hue-nv-luecke', 'm8-ws-nv-2aus5', 'm8-ws-pk-nv-param', 'm8-ws-nv-tr-becher',
      'm8-ws-kontext-led', 'm8-ws-hue-nv-t2', 'm8-ws-pk-broetchen'], v=11, pkv=4,
     neu='Fassung 11: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. ' + NEU)
