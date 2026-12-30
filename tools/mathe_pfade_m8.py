"""Kompakte Matura-Lernpfade für Mathematik M8 (8. Semester, Wiederholung) und die passenden Aufgabenpakete (Übungen).

Wird von tools/mathe_pfade_gen.py importiert. Auftrag von Johannes (22.12.2026): nach Themen, nicht nach Einheiten;
sehr kompakt, im Unterricht am Beamer präsentierbar (Präsentationsmodus: ein Schritt = eine Folie).
Grundkompetenzen nach dem Katalog AHS (matura.gv.at, Stand Nov. 2024, WS 3.4/3.5 neu ab Mai 2027, kein WS 4 mehr).

Fassung 2 (22.12.2026, nach Rückmeldung von Johannes):
- Einstiege abwechseln (Frage, Beispiel, Behauptung, Definition), kein starres „Einstiegsfrage:“.
- Antworten nach [[Klick]]: Im Präsentationsmodus erscheinen sie erst auf Klick, Schritt für Schritt.
- Umformungen untereinander mit Strich: Zeilen „~ links = rechts | Umformung“ (jede Zeile ein Klick).
- Kein Kurz-Check mehr. Kurze Verständnisfragen stehen auf den Folien („Kurz nachgedacht“).
  Am Ende ein Matura-Training mit 5 Typ-1-Aufgaben auf Maturaniveau in neuen Kontexten (nicht die Folienbeispiele).
Textformat wie in mathe_pfade_gen.py: **fett**, [[Zähler | Nenner]], Zeilen mit | = Tabelle, > = Merkbox, [[Grafik N]], [[Bild name]].
"""

NEU = ('Fassung 3: Neu ist eine Trainingsaufgabe mit Kontext (kurze Typ-2-Teile, teils nach Kompensationsprüfungen) vor dem Matura-Training. '
       'Mehr Bilder auf den Folien. Matura-Training mit 5 Aufgaben auf Maturaniveau, Kurz-Check nur fürs Selbstlernen, Lösungen beim Präsentieren per Klick.')
PFADE = []
PAKETE = []
_s = []


def T(titel, text, graphs=None):
    _s.append({'typ': 'text', 'titel': titel, 'text': text, **({'graphs': graphs} if graphs else {})})


def A(titel, ids, praes=True):
    """Übungsschritt. praes=False: nur fürs Selbstlernen, der Präsentationsmodus überspringt ihn."""
    _s.append({'typ': 'aufgaben', 'titel': titel, 'aufgaben': ids, **({} if praes else {'praes': False})})


def PFAD(kurz, titel, beschr, hue, v=3, neu=NEU, pkv=None, pkneu=None):
    """Schließt den Lernpfad ab und legt das Aufgabenpaket (Übung) dazu an."""
    global _s
    PFADE.append({'id': 'v-m8-' + kurz, 'm': 8, 'v': v, **({'neu': neu} if neu else {}), 'titel': titel, 'beschr': beschr, 'schritte': _s})
    PAKETE.append({'id': 'pk-m8-' + kurz, 'm': 8, 'v': pkv or PKV, 'neu': pkneu or PKNEU, 'titel': 'Übung: ' + titel,
                   'beschr': 'Passt zum Lernpfad „' + titel + '“. Maturaniveau: ein, zwei leichte Aufgaben zum Einstieg, dann Typ 1 und Typ 2, auch nach Kompensationsprüfungen und mit reduziertem Kontext.', 'aufgaben': hue})
    _s = []


# Fassung der Aufgabenpakete (patch80): Übernommene Pakete mit kleinerer Fassung bekommen „Neue Fassung verfügbar“.
PKV = 2
PKNEU = ('Fassung 2: Maturaniveau. Nur mehr ein, zwei leichte Aufgaben, dazu eine Typ-2-Aufgabe nach einer Kompensationsprüfung '
         'und eine schwierigere mit reduziertem Kontext und Parametern.')

MT = 'Matura-Training'
TK = 'Trainingsaufgaben mit Kontext'
KC = 'Kurz-Check'

# ---------------------------------------------------------------- 1 Zahlen, Terme und Formeln
T('Zahlenmengen', """**Ist 0,333… ein Bruch? Und √2?**

[[Klick]]

0,333… = [[1 | 3]], also ja. √2 = 1,41421356… hat unendlich viele Nachkommastellen ohne Periode: Das ist kein Bruch.

**Schreibweise:** 0,333… = 0,[[.3]]. Der Punkt über der 3 zeigt die **Periode**: Diese Ziffer wiederholt sich ohne Ende. In Matura-Lösungen steht oft z. B. 0,666… mit drei Punkten. Das heißt nur „es geht weiter“. Dass sich eine Ziffer wiederholt, zeigt erst der Punkt.

**Und wie schreibt man [[1 | 6]] als Dezimalzahl?**

[[Klick]]

1 : 6 = 0,1666… = 0,1[[.6]]. Nur die 6 wiederholt sich, darum steht der Punkt nur über der 6.

[[Bild zahlenmengen]]

> **Zahlenmengen**
> | Menge | enthält |
> | ℕ natürliche Zahlen | 0, 1, 2, 3, … |
> | ℤ ganze Zahlen | dazu die negativen ganzen Zahlen |
> | ℚ rationale Zahlen | alle Brüche, also alle endlichen und periodischen Dezimalzahlen |
> | ℝ reelle Zahlen | dazu die irrationalen Zahlen wie √2 und π |
> | ℂ komplexe Zahlen | dazu Wurzeln aus negativen Zahlen, mit i² = −1 |
> Jede Menge enthält die vorige:
> ~ ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ ⊂ ℂ""")

T('Term, Gleichung, Äquivalenz', """2x = 6 und x² = 9: Beide Gleichungen haben die Lösung 3. **Sind sie deshalb äquivalent?**

[[Klick]]

~ 2x = 6 | : 2
~ x = 3
~ L = {3}
~~
~ x² = 9 | ±√
~ x = ±3
~ L = {−3; 3}

[[Klick]]

Nein. Die Lösungsmengen sind verschieden: x² = 9 hat noch die Lösung −3, denn (−3)² = 9. Beim Wurzelziehen darf das ± nicht fehlen.
**Äquivalent** heißt: Die Gleichungen haben genau dieselbe Lösungsmenge.

[[Klick]]

| Begriff | kurzes Beispiel |
| Term | 2x + 5 (kein Gleichheitszeichen) |
| Gleichung | 2x + 5 = 11 |
| Lösungsmenge | L = {3}, denn 2 · 3 + 5 = 11 |
| Formel | A = a · b (Fläche eines Rechtecks) |
| äquivalent | 2x + 5 = 11 und 2x = 6: beide mit L = {3} |

**Äquivalenzumformungen** ändern die Lösungsmenge nicht:

[[Bild waage]]

~ 2x + 5 = 11 | − 5
~ 2x = 6 | : 2
~ x = 3
~} drei äquivalente Gleichungen, alle mit L = {3}

[[Klick]]

Vorsicht, diese Umformungen ändern die Lösungsmenge:

| Umformung | Beispiel |
| quadrieren | Aus x = 3 wird x² = 9, die Lösung −3 kommt dazu. |
| mit 0 multiplizieren | Aus x = 3 wird 0 = 0, jedes x ist Lösung. |
| durch x dividieren | Aus x² = 3x wird x = 3, die Lösung 0 geht verloren. |

> **Äquivalenzumformungen**
> Äquivalente Gleichungen haben dieselbe Lösungsmenge.
> | Umformung | Äquivalenz­umformung? |
> | auf beiden Seiten dasselbe addieren oder subtrahieren | ja |
> | beide Seiten mit derselben Zahl ≠ 0 multiplizieren oder durch sie dividieren | ja |
> | quadrieren | nein, Lösungen können dazukommen |
> | mit 0 multiplizieren | nein, jede Zahl wird Lösung |
> | durch einen Term mit x dividieren | nein, Lösungen können verloren gehen |""")

T('Terme aufstellen und deuten', """Im Kino kostet eine Karte für Erwachsene 12 €, für Kinder 8 €. Eine Gruppe kauft e Erwachsenen- und k Kinderkarten.

**Gesamtpreis:** 12 · e + 8 · k
**Anzahl der Karten:** e + k

**Und was bedeutet [[12 · e + 8 · k | e + k]]?**

[[Klick]]

Gesamtpreis geteilt durch die Anzahl der Karten: der durchschnittliche Preis einer Karte in Euro.

[[Klick]]

**Kurz nachgedacht:** Was bedeutet 12 · e − 8 · e?

[[Klick]]

So viel Euro zahlen die Erwachsenen mehr, als wenn sie Kinderkarten hätten: 4 € pro Erwachsenem.

> **Terme deuten**
> Zuerst klären, wofür jede Variable steht.
> Bei einem Bruch fragen: Was steht im Zähler, was im Nenner?
> Die Einheit des Ergebnisses verrät die Bedeutung, z. B. € pro Karte.""")

T('Formeln umformen', """[[Bild kegel]]

Ein kegelförmiges Glas soll 1 Liter fassen, sein Radius ist 5 cm. **Wie hoch muss es sein?**

[[Klick]]

Dazu formt man die Formel für das Volumen nach h um:

~ V = [[r² · π · h | 3]] | · 3
~ 3 · V = r² · π · h | : (r² · π)
~ [[3 · V | r² · π]] = h

[[Klick]]

Mit V = 1000 cm³ und r = 5 cm: h = [[3 · 1000 | 25 · π]] ≈ 38,2 cm

[[Klick]]

**Mit Wurzel:** Die Kreisfläche ist A = r² · π. Nach r:

~ A = r² · π | : π
~ [[A | π]] = r² | Wurzel ziehen (r > 0)
~ √([[A | π]]) = r

> **Formeln umformen**
> Schritt für Schritt umformen und auf beiden Seiten dasselbe tun.
> | in der Formel | Gegenoperation |
> | + a | − a |
> | · a | : a (a ≠ 0) |
> | Quadrat | Wurzel, bei Längen nur die positive Lösung |""")

A(KC, ['m8-ag-zahlen-einordnen', 'm8-ag-begriffe-luecke', 'm8-ag-term-aufstellen'], praes=False)
T('Das Wichtigste auf einen Blick', """| Thema | Das Wichtigste |
| Zahlenmengen | ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ ⊂ ℂ |
| rational | Bruch = endliche oder periodische Dezimalzahl |
| irrational | unendlich viele Nachkomma­stellen ohne Periode, z. B. √2, π |
| komplex | i² = −1 |
| Term, Gleichung, Formel | 2x + 5; 2x + 5 = 11; A = a · b |
| äquivalent | dieselbe Lösungsmenge |
| keine Äquivalenz­umformung | quadrieren, mal 0, durch x dividieren |
| Formel umformen | auf beiden Seiten dieselbe Gegenoperation |

**Matura-Tipp:** Bei „Term deuten“ hilft die Frage: Was steht im Zähler, was im Nenner, und welche Einheit kommt heraus?""")

A(TK, ['m8-ag-kontext-woerter', 'm8-ag-zahlen-tr-handy', 'm8-ag-zahlen-tr-bmi', 'm8-ag-zahlen-tr-anhalteweg'])
A(MT, ['m8-ag-zahlen-aussagen', 'm8-ag-aequiv-gl', 'm8-ag-formel-wurzel', 'm8-ag-term-prozent', 'm8-ag-term-verein', 'm8-ag-mt-kegel-prozent', 'm8-ag-mt-t2-flyer'])
PFAD('zahlen', 'Zahlen, Terme und Formeln',
     'Zahlenmengen von ℕ bis ℂ, Term, Gleichung, Formel, Terme aufstellen, deuten und umformen (AG 1.1, AG 1.2, AG 2.1). Etwa 45 Minuten.',
     ['m-pot-regeln', 'm8-ag-hue-rational', 'm8-ag-hue-formel', 'm8-ag-hue-term-kosten', 'm8-ag-hue-umformung', 'm8-ag-pk-batterien', 'm8-ag-pk-kegel'], v=7,
     neu='Fassung 7: Merkboxen übersichtlich (Titel, eine Aussage pro Zeile, Formeln in eigenen Zeilen, Tabellen), „Das Wichtigste“ als Tabelle, am Ende des Matura-Trainings eine schwere Typ-1-Aufgabe und eine Typ-2-Aufgabe auf Maturaniveau (die Nummern davor bleiben). Fassung 6: Zwei Trainingsaufgaben mit Kontext und eine Typ-2-Aufgabe dazu (Handytarif, Body-Mass-Index, Typ 2 Anhalteweg), die Nummern davor bleiben. Fassung 5: Schreibweise periodischer Zahlen auf der Folie „Zahlenmengen“: 0,333… = 0,3 mit Punkt über der 3 (Periode), dazu die Frage, wie man 1/6 als Dezimalzahl schreibt. Fassung 4: Präsentation: Die Lösung kommt erst per Klick, die Schreibfläche steht zwischen Frage und Lösung. ' + NEU)

# ---------------------------------------------------------------- 2 Lineare Gleichungen und Ungleichungen
g_tarif = {'x': 'Minuten', 'y': 'Kosten in €', 'xmin': 0, 'xmax': 200, 'ymin': 0, 'ymax': 40, 'xstep': 20, 'ystep': 5,
           'kurven': [{'name': 'A', 'f': '10+0.1*x'}, {'name': 'B', 'f': '0.2*x'}],
           'marken': [{'x': 100, 'y': 20, 't': '(100 | 20)', 'pos': 'ol'}],
           'unter': 'Links vom Schnittpunkt ist B billiger, rechts davon A.'}
T('Lineare Gleichungen lösen', """**Tarif A:** 10 € Grundgebühr und 0,10 € pro Minute.
**Tarif B:** keine Grundgebühr, 0,20 € pro Minute.

**Ab wie vielen Minuten ist A billiger?**

[[Klick]]

[[Grafik 1]]

Zuerst: Wann sind beide gleich teuer?

[[Klick]]

~ 10 + 0,1 · x = 0,2 · x | − 0,1 · x
~ 10 = 0,1 · x | : 0,1
~ 100 = x

[[Klick]]

Ab mehr als 100 Minuten ist Tarif A billiger.

**Mit Technologie:** In GeoGebra liefert Löse(10 + 0.1x = 0.2x) die Lösung x = 100. Dezimalzahlen tippt man mit Punkt. Auf Englisch heißt der Befehl Solve, am TI-Nspire solve(10 + 0.1x = 0.2x, x).

**Probe:** 10 + 0,1 · 100 = 20 und 0,2 · 100 = 20. Bei 100 Minuten kosten beide Tarife 20 €.

> **Lineare Gleichung lösen**
> | Schritt | so geht es |
> | 1 | alle Terme mit x auf eine Seite, alle Zahlen auf die andere |
> | 2 | durch die Zahl vor x dividieren |
> | 3 | Probe: die Lösung in die Ausgangsgleichung einsetzen, beide Seiten müssen gleich sein |""", [g_tarif])

g_faelle = {'x': 'x', 'y': 'y', 'xmin': -1, 'xmax': 5, 'ymin': 0, 'ymax': 16, 'xstep': 1, 'ystep': 2,
            'kurven': [{'f': '2*x+5', 'von': -1, 'bis': 5, 'farbe': '#c0392b', 'strich': '7 5'},
                       {'f': '2*x+3', 'von': -1, 'bis': 5, 'farbe': '#1f4e9e', 'strich': ''},
                       {'f': 'x+5', 'von': -1, 'bis': 5, 'farbe': '#1e8449', 'strich': ''}],
            'marken': [{'x': 2, 'y': 7, 't': 'x = 2', 'pos': 'ur'}, {'x': 3.0, 'y': 12.4, 't': '2x + 5', 'pos': 'ol', 'punkt': False},
                       {'x': 4.15, 'y': 10.5, 't': '2x + 3', 'pos': 'r', 'punkt': False}, {'x': 4.15, 'y': 8.1, 't': 'x + 5', 'pos': 'r', 'punkt': False}],
            'unter': 'Linke und rechte Seite als Geraden: Blau und Grün schneiden sich bei x = 2: genau eine Lösung. Blau und Rot sind parallel und verschieden: keine Lösung. Wäre es dieselbe Gerade, gäbe es unendlich viele.'}
T('Wie viele Lösungen hat eine lineare Gleichung?', """Ein kleines Rätsel: **Welche Zahl löst 2x + 3 = 2x + 5?**

[[Klick]]

Keine! Zieht man 2x ab, bleibt 3 = 5. Das ist falsch, egal welches x man nimmt.

[[Grafik 1]]

| Gleichung | [[+]] vereinfacht | [[++]] Lösungen |
| 2x + 3 = x + 5 | x = 2 | genau eine |
| 2x + 3 = 2x + 5 | 3 = 5 (falsch) | keine |
| 2 · (x + 1) = 2x + 2 | 0 = 0 (wahr) | unendlich viele: alle x ∈ ℝ |

[[Klick]]

> **Lösungsfälle der linearen Gleichung a · x = b**
> | Fall | Lösungen |
> | a ≠ 0 | genau eine: x = [[b | a]] |
> | a = 0 und b ≠ 0 | keine, es bleibt eine falsche Aussage |
> | a = 0 und b = 0 | unendlich viele, es bleibt eine wahre Aussage |""", [g_faelle])

T('Ungleichungen', """Behauptung: Aus 2 < 5 folgt −2 < −5. **Stimmt das?**

[[Klick]]

Nein: −2 > −5. Multipliziert man mit einer negativen Zahl, dreht sich das Zeichen um.

[[Klick]]

**Beispiel:**

~ −2x + 4 < 10 | − 4
~ −2x < 6 | : (−2), Zeichen umdrehen!
~ x > −3

[[Bild zahlengerade]]

Die Lösungsmenge ist ein Intervall: (−3; ∞). Die runde Klammer heißt: −3 gehört nicht dazu. Bei ≤ oder ≥ gehört die Grenze dazu: [ ].

> **Ungleichungen lösen**
> Man formt um wie bei einer Gleichung, mit einer Ausnahme:
> Beim Multiplizieren oder Dividieren mit einer **negativen** Zahl dreht sich das Ungleichheitszeichen um.
> | im Text | Zeichen |
> | höchstens | ≤ |
> | mindestens | ≥ |
> Die Lösungsmenge ist ein Intervall: runde Klammer, wenn die Grenze nicht dazugehört, eckige Klammer, wenn sie dazugehört.""")

A(KC, ['m8-ag-gl-tarif', 'm8-ag-gl-faelle', 'm8-ag-ungl-dreh'], praes=False)
T('Das Wichtigste auf einen Blick', """| Thema | Das Wichtigste |
| lineare Gleichung | x auf eine Seite, Zahlen auf die andere, durch die Zahl vor x dividieren |
| a · x = b mit a ≠ 0 | genau eine Lösung |
| a = 0, b ≠ 0 | keine Lösung, falsche Aussage wie 3 = 5 |
| a = 0, b = 0 | unendlich viele Lösungen, wahre Aussage 0 = 0 |
| Ungleichung | mal oder durch eine negative Zahl: Zeichen umdrehen |
| Intervall | (−3; ∞) ohne −3, [−3; ∞) mit −3 |

**Matura-Tipp:** Beim Aufstellen zuerst festlegen, wofür die Variable steht („x ist die Anzahl der Minuten“). Dann jede Angabe im Text in einen Term übersetzen.""")

A(TK, ['m8-ag-kontext-lampen', 'm8-ag-gl-tr-taxi', 'm8-ag-ungl-tr-feier', 'm8-ag-gl-tr-strom'])
A(MT, ['m8-ag-gl-mischung', 'm8-ag-gl-tanks', 'm8-ag-gl-param', 'm8-ag-ungl-2aus5', 'm8-ag-ungl-ganz', 'm8-ag-mt-ungl-param', 'm8-ag-mt-t2-fest'])
PFAD('gleichungen', 'Lineare Gleichungen und Ungleichungen',
     'Gleichungen aufstellen und lösen, Lösungsfälle, Ungleichungen und Intervalle (AG 2.2, AG 2.4). Etwa 45 Minuten.',
     ['m-g-schritt', 'm8-ag-hue-gl-kontext', 'm8-ag-hue-intervall', 'm8-ag-hue-faelle-zuord', 'm8-ag-pk-pizza', 'm8-ag-pk-ungl-param'], v=10,
     neu='Fassung 10: Bei Geraden ohne gemeinsamen Punkt steht jetzt „parallel und verschieden“, weil auch idente Geraden parallel sind. Fassung 9: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 8: Merkboxen übersichtlich (Titel, eine Aussage pro Zeile, Formeln in eigenen Zeilen, Tabellen), „Das Wichtigste“ als Tabelle, am Ende des Matura-Trainings eine schwere Typ-1-Aufgabe und eine Typ-2-Aufgabe auf Maturaniveau (die Nummern davor bleiben). Fassung 7: Zwei Trainingsaufgaben mit Kontext und eine Typ-2-Aufgabe dazu (Taxifahrt, Budget einer Feier, Typ 2 Stromanbieter), die Nummern davor bleiben. Fassung 6: Das Wichtigste als Tabelle mit der Anzahl der Lösungen, passt aufs Handy. Fassung 5: Präsentation: Die Lösung kommt erst per Klick, die Schreibfläche steht zwischen Frage und Lösung. Technologie-Befehle (GeoGebra) bei den Beispielen. ' + NEU)

# ---------------------------------------------------------------- 3 Funktionen und lineare Funktionen
g_kreis = {'x': 'x', 'y': 'y', 'xmin': -2.35, 'xmax': 2.35, 'ymin': -1.25, 'ymax': 1.25, 'xstep': 0.5, 'ystep': 0.5, 'xticks': [-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2], 'yticks': [-1, -0.5, 0, 0.5, 1],
           'kurven': [{'f': 'sqrt(1-x^2)', 'von': -1, 'bis': 1, 'farbe': '#1f4e9e', 'strich': ''}, {'f': '-sqrt(1-x^2)', 'von': -1, 'bis': 1, 'farbe': '#1f4e9e', 'strich': ''}, {'p': [[0.5, -1.25], [0.5, 1.25]], 'farbe': '#c0392b', 'strich': '7 5'}],
           'marken': [{'x': 0.5, 'y': 0.866, 't': '(0,5 | 0,87)', 'pos': 'r'}, {'x': 0.5, 'y': -0.866, 't': '(0,5 | −0,87)', 'pos': 'r'}],
           'unter': 'Der Kreis x² + y² = 1 ist kein Funktionsgraph: Die senkrechte Gerade x = 0,5 trifft ihn zweimal.'}
T('Ist jede Kurve ein Funktionsgraph?', """[[Grafik 1]]

Der Kreis x² + y² = 1 ist eine schöne, glatte Kurve. **Ist er auch der Graph einer Funktion?**

[[Klick]]

Nein. Zu x = 0,5 gehören zwei y-Werte, 0,87 und −0,87. Eine Funktion darf jedem x nur **einen** y-Wert zuordnen.

> **Funktion**
> Eine Funktion ordnet jedem x aus der Definitionsmenge **genau ein** y aus der Wertemenge zu.
> Test am Graphen: Jede senkrechte Gerade trifft den Graphen höchstens einmal.
> Darstellen kann man eine Funktion als Text, Tabelle, Graph oder Gleichung.""", [g_kreis])

g_eig = {'x': 'x', 'y': 'f(x)', 'xmin': -2, 'xmax': 6, 'ymin': -3, 'ymax': 5, 'xstep': 1, 'ystep': 1,
         'kurven': [{'name': 'f', 'f': '-0.5*x^2+2*x+2.5'}],
         'marken': [{'x': -1, 'y': 0, 't': 'Nullstelle', 'pos': 'ol'}, {'x': 5, 'y': 0, 't': 'Nullstelle', 'pos': 'or'}, {'x': 2, 'y': 4.5, 't': 'Hochpunkt (2 | 4,5)', 'pos': 'o'}, {'x': 0, 'y': 2.5, 't': '(0 | 2,5)', 'pos': 'l'}],
         'unter': 'Links vom Hochpunkt steigt f, rechts davon fällt f.'}
T('Eigenschaften am Graphen ablesen', """[[Grafik 1]]

Am Graphen liest man ab:

| Eigenschaft | hier |
| Nullstellen | −1 und 5 |
| Schnitt mit der y-Achse | f(0) = 2,5 |
| Monotonie | steigend für x ≤ 2, fallend für x ≥ 2 |
| Extrempunkt | Hochpunkt (2 | 4,5) |

> **Eigenschaften von Funktionen**
> | Begriff | Bedeutung |
> | Nullstelle | f(x) = 0, der Graph trifft die x-Achse |
> | Schnitt mit der y-Achse | bei f(0) |
> | monoton steigend | größeres x, größerer oder gleicher Funktionswert |
> | monoton fallend | größeres x, kleinerer oder gleicher Funktionswert |
> | Extremstellen | lokales Maximum (Hochpunkt), lokales Minimum (Tiefpunkt) |

**Kurz nachgedacht:** Für welche x ist f(x) > 0?

[[Klick]]

Zwischen den Nullstellen, also für −1 < x < 5. Dort liegt der Graph über der x-Achse.""", [g_eig])

g_taxi = {'x': 'x in km', 'y': 'K in €', 'xmin': 0, 'xmax': 6, 'ymin': 0, 'ymax': 16, 'xstep': 1, 'ystep': 2,
          'kurven': [{'name': 'K', 'f': '2*x+4'}, {'p': [[2, 8], [3, 8], [3, 10]]}],
          'marken': [{'x': 0, 'y': 4, 't': 'd = 4', 'pos': 'r'}, {'x': 2.5, 'y': 8, 't': '1 km', 'pos': 'u', 'punkt': False}, {'x': 3, 'y': 9, 't': '+2 €', 'pos': 'r', 'punkt': False}],
          'unter': 'Grundgebühr 4 € (d), jeder Kilometer kostet 2 € mehr (k).'}
T('Lineare Funktionen: f(x) = k · x + d', """Zwei Zahlen genügen, um eine lineare Funktion festzulegen: **k** und **d**. Ein Beispiel zeigt, was sie bedeuten.

Eine Taxifahrt kostet 4 € Grundgebühr und 2 € pro Kilometer: K(x) = 2 · x + 4

[[Grafik 1]]

Beim Taxi ist d = 4 € die Grundgebühr und k = 2 € der Preis pro Kilometer.

> **Lineare Funktion f(x) = k · x + d**
> | Parameter | Bedeutung |
> | d = f(0) | Startwert, Schnitt mit der y-Achse |
> | k | Steigung: So viel ändert sich f, wenn x um 1 größer wird. |
> ~ k = [[f(x₂) − f(x₁) | x₂ − x₁]] = [[Δy | Δx]]
> Bei d = 0 ist f(x) = k · x **direkt proportional**: doppeltes x, doppeltes y.

**Kurz nachgedacht:** Wie weit kommt man mit dem Taxi für 20 €?

[[Klick]]

~ 2 · x + 4 = 20 | − 4
~ 2 · x = 16 | : 2
~ x = 8

Für 20 € kommt man 8 km weit.""", [g_taxi])

A(KC, ['m8-fa-funktion-2aus5', 'm8-fa-kd-ablesen', 'm8-fa-kd-deuten'], praes=False)
T('Das Wichtigste auf einen Blick', """| Thema | Das Wichtigste |
| Funktion | jedem x genau ein y; jede senkrechte Gerade trifft den Graphen höchstens einmal |
| Nullstelle | f(x) = 0 |
| Schnitt mit der y-Achse | f(0) |
| f(x) = k · x + d | k: Änderung pro Einheit von x, d: Startwert f(0) |
| Steigung | k = [[Δy | Δx]] |
| direkt proportional | f(x) = k · x |

**Matura-Tipp:** Bei „Deute k im Kontext“ immer mit Einheit antworten: „Pro Kilometer wird die Fahrt um 2 € teurer.“""")

A(TK, ['m8-fa-kontext-holz', 'm8-fa-lin-tr-tank', 'm8-fa-fkt-tr-temperatur', 'm8-fa-lin-tr-akku'])
A(MT, ['m8-fa-eigenschaften', 'm8-fa-temp-hoehe', 'm8-fa-lin-punkte', 'm8-fa-lin-tabelle', 'm8-fa-prop', 'm8-fa-lin-param-punkte', 'm8-fa-lin-param-zuord', 'm8-fa-mt-typen-2aus5', 'm8-fa-mt-t2-gletscher'])
PFAD('funktionen', 'Funktionen und lineare Funktionen',
     'Funktionsbegriff, Eigenschaften am Graphen, lineare Funktionen mit k und d, direkte Proportionalität (FA 1, FA 2). Etwa 45 Minuten.',
     ['m-lf-graph', 'm8-fa-hue-kerze', 'm8-fa-hue-kd-zuord', 'm8-fa-hue-mehrere', 'm8-fa-pk-typen-zuord', 'm8-fa-pk-typ-verdopplung', 'm8-fa-pk-temperatur', 'm8-fa-pk-lin-param'], v=7,
     pkv=4, pkneu='Fassung 4: Neu: zwei Typ-1-Aufgaben zum Überblick über die Funktionstypen (FA 1.9). Fassung 3: Windrad-Aufgabe mit Rotorfläche A, also eine Formel mit mehreren Größen (FA 1.8). ' + PKNEU,
     neu='Fassung 7: Merkboxen übersichtlich (Titel, eine Aussage pro Zeile, Formeln in eigenen Zeilen, Tabellen), „Das Wichtigste“ als Tabelle, am Ende des Matura-Trainings eine schwere Typ-1-Aufgabe und eine Typ-2-Aufgabe auf Maturaniveau (die Nummern davor bleiben). Fassung 6: Windrad-Aufgabe mit Rotorfläche A, also eine Formel mit mehreren Größen (FA 1.8). Fassung 5: Zwei Trainingsaufgaben mit Kontext und eine Typ-2-Aufgabe dazu (Heizöltank, Temperatur im Tagesverlauf, Typ 2 Handyakku), die Nummern davor bleiben. Fassung 4: Matura-Training mit zusätzlichen, trennschärferen Aufgaben, auch mit Parametern statt Zahlen. ' + NEU)

# ---------------------------------------------------------------- 4 Lineare Gleichungssysteme
T('Gleichungssysteme lösen', """Am Nebentisch zahlt jemand für 2 Kaffee und 1 Kuchen 11 €. Du zahlst für 1 Kaffee und 2 Kuchen 13 €. **Was kostet ein Kaffee?**

[[Bild kaffee]]

[[Klick]]

k = Preis eines Kaffees, u = Preis eines Kuchens:
I: 2k + u = 11
II: k + 2u = 13

**Einsetzen:** Aus I folgt u = 11 − 2k. Das setzt man in II ein:

~ k + 2 · (11 − 2k) = 13 | ausmultiplizieren
~ 22 − 3k = 13 | − 22
~ −3k = −9 | : (−3)
~ k = 3

[[Klick]]

Dann ist u = 11 − 2 · 3 = 5. Ein Kaffee kostet 3 €, ein Kuchen 5 €.

**Mit Technologie:** Löse({2k + u = 11, k + 2u = 13}, {k, u}) liefert k = 3 und u = 5. Gleichungen und Variablen stehen jeweils in geschwungenen Klammern.

**Probe** in beiden Gleichungen: 2 · 3 + 5 = 11 und 3 + 2 · 5 = 13.

> **Lineare Gleichungssysteme lösen**
> | Verfahren | so geht es |
> | Einsetzen | eine Gleichung nach einer Variablen auflösen und in die andere einsetzen |
> | Gleichsetzen | beide Gleichungen nach derselben Variablen auflösen und gleichsetzen |
> | Addieren | Gleichungen so vervielfachen, dass beim Addieren eine Variable wegfällt |
> Zum Schluss die Probe in **beiden** Gleichungen.""")

g_lgs = {'x': 'x', 'y': 'y', 'xmin': -1, 'xmax': 5, 'ymin': -1, 'ymax': 6, 'xstep': 1, 'ystep': 1,
         'kurven': [{'name': 'I', 'f': 'x+1'}, {'name': 'II', 'f': '-x+5'}, {'name': 'III', 'f': 'x-1', 'von': 0}],
         'marken': [{'x': 2, 'y': 3, 't': 'S(2 | 3)', 'pos': 'o'}],
         'unter': 'I: y = x + 1 und II: y = −x + 5 schneiden einander in S(2 | 3). III: y = x − 1 und I sind parallel und verschieden: kein gemeinsamer Punkt.'}
T('Gleichungssysteme geometrisch', """[[Grafik 1]]

Jede lineare Gleichung mit x und y beschreibt eine **Gerade**. Die Lösung des Systems ist der gemeinsame Punkt.

> **Lösungsfälle**
> | Lage der Geraden | Lösungen |
> | schneiden einander | genau eine |
> | parallel und verschieden | keine: beim Rechnen eine falsche Aussage wie 0 = 4 |
> | ident | unendlich viele: beim Rechnen 0 = 0 |
> Ident sind die Geraden, wenn eine Gleichung ein Vielfaches der anderen ist.

**Kurz nachgedacht:** Wie viele Lösungen hat I: x + y = 3, II: 2x + 2y = 6?

[[Klick]]

Unendlich viele: II ist das Doppelte von I. Beide Gleichungen beschreiben dieselbe Gerade.""", [g_lgs])

g_kerzen = {'x': 't in Stunden', 'y': 'Höhe in cm', 'xmin': 0, 'xmax': 10, 'ymin': 0, 'ymax': 22, 'xstep': 1, 'ystep': 2,
            'kurven': [{'name': 'A', 'f': '20-2*x', 'von': 0, 'bis': 10, 'at': 30}, {'name': 'B', 'f': '15-x', 'von': 0, 'bis': 10, 'at': 170}],
            'marken': [{'x': 5, 'y': 10, 't': 'S(5 | 10)', 'pos': 'o'}],
            'unter': 'Kerze A: A(t) = 20 − 2t, Kerze B: B(t) = 15 − t. Nach 5 Stunden sind beide 10 cm hoch.'}
T('Schnittpunkte von Funktionsgraphen', """Kerze A ist 20 cm hoch und brennt pro Stunde 2 cm ab. Kerze B ist 15 cm hoch und brennt pro Stunde 1 cm ab. **Wann sind beide gleich hoch?**

[[Klick]]

[[Grafik 1]]

A(t) = B(t):

~ 20 − 2t = 15 − t | + 2t
~ 20 = 15 + t | − 15
~ 5 = t

Einsetzen: A(5) = 20 − 10 = 10. Nach 5 Stunden sind beide Kerzen 10 cm hoch.

> **Schnittpunkt zweier Graphen**
> ~ f(x) = g(x)
> Diese Gleichung nach x lösen, dann y = f(x) berechnen.
> Im Kontext deuten: Was bedeuten x und y des Schnittpunkts?""", [g_kerzen])

A(KC, ['m8-ag-lgs-loesen', 'm8-ag-lgs-faelle', 'm8-fa-schnitt-ablesen'], praes=False)
T('Das Wichtigste auf einen Blick', """| Thema | Das Wichtigste |
| Lösen | Einsetzen, Gleichsetzen oder Addieren, dann Probe |
| Lösung | Schnittpunkt der beiden Geraden |
| schneidend | genau eine Lösung |
| parallel und verschieden | keine Lösung |
| ident | unendlich viele Lösungen |
| Schnittpunkt von f und g | f(x) = g(x) |

**Matura-Tipp:** Keine Lösung erkennt man schnell: Die linken Seiten sind Vielfache voneinander, die rechten Seiten nicht im selben Verhältnis.""")

A(TK, ['m8-ag-kontext-alm', 'm8-ag-lgs-tr-bad', 'm8-ag-lgs-tr-tarife', 'm8-ag-lgs-tr-obst'])
A(MT, ['m8-ag-lgs-theater', 'm8-ag-lgs-graph', 'm8-ag-lgs-param', 'm8-ag-lgs-loesung', 'm8-fa-schnitt-deuten', 'm8-fa-schnitt-ausserhalb', 'm8-ag-mt-lgs-2aus5', 'm8-ag-mt-t2-konzert'])
PFAD('lgs', 'Lineare Gleichungssysteme',
     'Gleichungssysteme in zwei Variablen aufstellen und lösen, Lösungsfälle geometrisch, Schnittpunkte von Funktionsgraphen (AG 2.5, FA 1.6). Etwa 45 Minuten.',
     ['m8-ag-hue-lgs-kontext', 'm8-fa-hue-schnitt-rechnen', 'm8-ag-hue-lgs-geo', 'm8-ag-hue-lgs-zuord', 'm8-ag-pk-weinhandel', 'm8-ag-pk-lgs-param'], v=9,
     neu='Fassung 9: Bei Geraden ohne gemeinsamen Punkt steht jetzt „parallel und verschieden“, weil auch idente Geraden parallel sind. Fassung 8: Merkboxen übersichtlich (Titel, eine Aussage pro Zeile, Formeln in eigenen Zeilen, Tabellen), „Das Wichtigste“ als Tabelle, am Ende des Matura-Trainings eine schwere Typ-1-Aufgabe und eine Typ-2-Aufgabe auf Maturaniveau (die Nummern davor bleiben). Fassung 7: Zwei Trainingsaufgaben mit Kontext und eine Typ-2-Aufgabe dazu (Freibad, keine Lösung im Kontext, Typ 2 Obststand), die Nummern davor bleiben. Fassung 6: Tabelle „Gleichungssysteme geometrisch“ passt aufs Handy. Fassung 5: Neue Aufgabe am Ende des Matura-Trainings: Der Schnittpunkt zweier Tarife liegt außerhalb des Bildes, also Funktionsgleichungen ablesen und gleichsetzen. Fassung 4: Technologie-Befehle (GeoGebra) bei den Beispielen. ' + NEU)

# ---------------------------------------------------------------- 5 Quadratische Gleichungen und Funktionen
g_wurf = {'x': 't in s', 'y': 'h in m', 'xmin': 0, 'xmax': 4.5, 'ymin': 0, 'ymax': 25, 'xstep': 0.5, 'ystep': 5,
          'kurven': [{'f': '-5*x^2+20*x', 'von': 0, 'bis': 4}],
          'marken': [{'x': 2, 'y': 20, 't': 'höchster Punkt (2 | 20)', 'pos': 'o'}, {'x': 4, 'y': 0, 't': 'Landung nach 4 s', 'pos': 'ol'}],
          'unter': 'h(t) = −5t² + 20t: eine nach unten offene Parabel.'}
T('Der Produkt-Null-Satz', """Ein Ball wird senkrecht nach oben geworfen. Seine Höhe ist h(t) = −5t² + 20t (h in m, t in s). **Wann ist er wieder am Boden?**

[[Klick]]

[[Grafik 1]]

Am Boden ist die Höhe 0. **Wir bestimmen also die Nullstellen von h:** h(t) = 0 setzen und die Gleichung lösen.

~ −5t² + 20t = 0 | −5t herausheben
~ −5t · (t − 4) = 0 | Produkt-Null-Satz

t = 0 (Abwurf) oder t = 4 (Landung)

> **Produkt-Null-Satz**
> Ein Produkt ist 0, wenn mindestens ein Faktor 0 ist.
> Fehlt die Zahl ohne x, kann man x herausheben.
> **Produktform:**
> ~ f(x) = a · (x − x₁) · (x − x₂)
> hat die Nullstellen x₁ und x₂.""", [g_wurf])

g_lf = {'x': 'x', 'y': 'f(x)', 'xmin': 0, 'xmax': 6, 'ymin': -2, 'ymax': 8, 'xstep': 1, 'ystep': 1,
        'kurven': [{'name': 'f', 'f': 'x^2-6*x+8', 'at': 185}],
        'marken': [{'x': 2, 'y': 0, 't': 'x₁ = 2', 'pos': 'ul'}, {'x': 4, 'y': 0, 't': 'x₂ = 4', 'pos': 'ur'}, {'x': 3, 'y': -1, 't': 'S(3 | −1)', 'pos': 'u'}],
        'unter': 'Die Lösungen von x² − 6x + 8 = 0 sind die Nullstellen der Parabel f(x) = x² − 6x + 8.'}
T('Die Lösungsformel', """Nicht jede quadratische Gleichung lässt sich so schön zerlegen. Für alle gibt es die **Lösungsformel**:

> **Kleine Lösungsformel** für x² + p · x + q = 0:
> ~ x₁,₂ = −[[p | 2]] ± √(([[p | 2]])² − q)
> **Große Lösungsformel** für a · x² + b · x + c = 0:
> ~ x₁,₂ = [[−b ± √(b² − 4ac) | 2a]]
> Die **Diskriminante** D ist der Term unter der Wurzel:
> | Formel | Diskriminante |
> | klein | D = ([[p | 2]])² − q |
> | groß | D = b² − 4ac |
> Anzahl der Lösungen:
> | D | Lösungen |
> | D > 0 | zwei |
> | D = 0 | genau eine |
> | D < 0 | keine reelle |

**Probier es aus:** x² − 6x + 8 = 0

[[Klick]]

[[Grafik 1]]

p = −6 und q = 8:
D = (−3)² − 8 = 9 − 8 = 1 > 0, also zwei Lösungen:
x = 3 ± √1 = 3 ± 1, also x₁ = 2 und x₂ = 4

**Mit Technologie:** Löse(x^2 - 6x + 8 = 0) liefert x = 2 und x = 4.

Mit der großen Formel (a = 1, b = −6, c = 8) ist D = (−6)² − 4 · 1 · 8 = 4. Die Zahl ist eine andere, das Vorzeichen aber immer dasselbe.""", [g_lf])

T('Der Satz von Vieta', """x² − 7x + 10 = 0. **Findest du die Lösungen ohne Formel?** Welche zwei Zahlen ergeben addiert 7 und multipliziert 10?

[[Klick]]

2 und 5, denn 2 + 5 = 7 und 2 · 5 = 10. Also x₁ = 2 und x₂ = 5.

> **Satz von Vieta**
> Hat x² + p · x + q = 0 die Lösungen x₁ und x₂, dann gilt:
> ~ x₁ + x₂ = −p
> ~ x₁ · x₂ = q
> Anders geschrieben:
> ~ x² + p · x + q = (x − x₁) · (x − x₂)
> Achtung: Vor x² muss 1 stehen. Sonst zuerst durch a dividieren.

**Kurz nachgedacht:** Gib eine quadratische Gleichung mit den Lösungen −2 und 3 an.

[[Klick]]

p = −(−2 + 3) = −1 und q = (−2) · 3 = −6, also x² − x − 6 = 0.

**Andere Variante: Produktform.** (x + 2) · (x − 3) = 0 ist schon eine quadratische Gleichung mit genau diesen Lösungen (Produkt-Null-Satz). Ausmultipliziert ergibt sie dieselbe Gleichung: x² − 3x + 2x − 6 = x² − x − 6 = 0.""")

g_par = {'x': 'x', 'y': 'f(x)', 'xmin': -1, 'xmax': 5, 'ymin': -2, 'ymax': 6, 'xstep': 1, 'ystep': 1,
         'kurven': [{'name': 'f', 'f': 'x^2-4*x+3', 'von': -0.645, 'bis': 4.645, 'at': 191}, {'name': 'g', 'f': 'x^2-4*x+4', 'von': -0.449, 'bis': 4.449, 'at': 182}, {'name': 'h', 'f': 'x^2-4*x+5', 'von': -0.236, 'bis': 4.236, 'at': 172}],
         'unter': 'f hat zwei Nullstellen (1 und 3), g genau eine (2), h keine. Das entspricht D > 0, D = 0 und D < 0.'}
T('Parabeln: Was bewirken a, b und c?', """**Quadratische Funktion:** f(x) = a · x² + b · x + c. Ihr Graph ist eine **Parabel**.

[[Animation parabel]]

**Schieb an a.** Wann ist die Parabel nach unten offen?

[[Klick]]

Für a < 0. Je größer |a|, desto schmaler ist sie. Bei a = 0 ist es keine Parabel mehr, sondern eine Gerade.

**Schieb an c.** Was ändert sich?

[[Klick]]

Die Parabel wandert nach oben oder unten: c = f(0) ist der Schnitt mit der y-Achse. b dagegen verschiebt die Parabel schräg, c bleibt dabei gleich.

**Setz b = 0.** Was fällt dir auf?

[[Klick]]

Die Parabel ist **symmetrisch zur y-Achse**, der Scheitel liegt bei S(0 | c). f(x) = a · x² + c ist eine gerade Funktion: f(−x) = f(x). Ist auch c = 0, liegt der Scheitel im Ursprung: f(x) = a · x². Diese beiden Sonderfälle kommen besonders oft vor.

**Wie viele Nullstellen kann eine Parabel haben?**

[[Klick]]

Zwei, eine oder keine. Um sie zu berechnen, setzen wir f(x) = 0. Das ergibt die quadratische Gleichung a · x² + b · x + c = 0, und wie viele Lösungen sie hat, sagt ihre **Diskriminante** D = b² − 4ac. Achte beim Schieben auf das farbige Feld.""")

g_neg = {'x': 'x', 'y': 'f(x)', 'xmin': -1, 'xmax': 3, 'ymin': -7, 'ymax': 1, 'xstep': 1, 'ystep': 1,
         'kurven': [{'f': '-x^2+2*x-3'}],
         'marken': [{'x': 1, 'y': -2, 't': 'S(1 | −2)', 'pos': 'u'}],
         'unter': 'f(x) = −x² + 2x − 3 ist nach unten offen, der Scheitel S(1 | −2) liegt unter der x-Achse.'}
T('Die Diskriminante', """**Hat die Parabel f(x) = −x² + 2x − 3 Nullstellen?** Du musst dafür nicht fertig rechnen.

[[Klick]]

[[Grafik 1]]

Wir setzen f(x) = 0 und erhalten die quadratische Gleichung −x² + 2x − 3 = 0. Für die Anzahl der Lösungen reicht die Diskriminante:

Große Formel mit a = −1, b = 2, c = −3:
D = 2² − 4 · (−1) · (−3) = 4 − 12 = −8 < 0

Oder kleine Formel, dafür zuerst durch −1 dividieren: x² − 2x + 3 = 0
D = (−1)² − 3 = −2 < 0

Keine Nullstelle: Die Parabel ist nach unten offen und liegt ganz unter der x-Achse.

> **Diskriminante und Parabel**
> | D | Lösungen | Parabel |
> | D > 0 | zwei | schneidet die x-Achse zweimal |
> | D = 0 | genau eine | Scheitel auf der x-Achse |
> | D < 0 | keine reelle | ganz über oder ganz unter der x-Achse |

**Kurz nachgedacht:** Für welches c berührt die Parabel f(x) = x² − 4x + c die x-Achse?

[[Klick]]

Berühren heißt: genau eine Nullstelle, also D = 0.

~ (−4)² − 4 · 1 · c = 0
~ 16 − 4c = 0 | + 4c
~ 16 = 4c | : 4
~ c = 4

Kontrolle mit den Reglern auf der Folie davor: a = 1, b = −4, c = 4.""", [g_neg])

A(KC, ['m8-ag-qg-produkt', 'm8-ag-qg-vieta', 'm8-ag-qg-diskr', 'm8-fa-qf-zuord'], praes=False)
T('Das Wichtigste auf einen Blick', """| Thema | Das Wichtigste |
| Produkt-Null-Satz | x · (x − 4) = 0, also x = 0 oder x = 4 |
| x² + px + q = 0 | x = −[[p | 2]] ± √(([[p | 2]])² − q) |
| Vieta | x₁ + x₂ = −p, x₁ · x₂ = q |
| D > 0 | zwei Nullstellen |
| D = 0 | eine Nullstelle, Scheitel auf der x-Achse |
| D < 0 | keine Nullstelle |
| a | a > 0 nach oben offen, a < 0 nach unten offen |
| c | c = f(0), Schnitt mit der y-Achse |
| f(x) = a · x² + c | symmetrisch zur y-Achse, Scheitel S(0 | c) |

[[Grafik 1]]

**Matura-Tipp:** Fragen wie „Wie viele Lösungen?“ oder „Für welches c genau eine Lösung?“ löst du mit der Diskriminante, ohne die Gleichung fertig zu lösen. Gleichung zum Graphen finden: Öffnung (Vorzeichen von a), Schnitt mit der y-Achse (c) und Nullstellen prüfen.""", [g_par])

A(TK, ['m8-fa-kontext-blobbing', 'm8-ag-qg-tr-beet', 'm8-fa-qf-tr-ball', 'm8-fa-qf-tr-eis'])
A(MT, ['m8-ag-qg-nullst', 'm8-ag-qg-c', 'm8-ag-qg-faelle-2aus5', 'm8-fa-qf-graph', 'm8-fa-qf-bruecke', 'm8-fa-qf-zuord-m', 'm8-ag-qg-vieta-param', 'm8-ag-mt-qg-keine', 'm8-fa-mt-t2-brunnen'])
PFAD('quadratisch', 'Quadratische Gleichungen und Funktionen',
     'Produkt-Null-Satz und Produktform, Lösungsformel, Diskriminante und Lösungsfälle (auch am Graphen), Satz von Vieta, Parabel mit Schiebereglern (AG 2.3, FA 4). Etwa 50 Minuten.',
     ['m-qg-diskr', 'm8-ag-hue-qg-text', 'm8-ag-hue-qg-vieta', 'm8-fa-pk-wurf-modell', 'm8-fa-pk-steinwurf', 'm8-ag-pk-qg-param'], v=9,
     pkv=3, pkneu='Fassung 3: Neu: Typ-1-Aufgabe zur Gültigkeit eines Modells (FA 1.7). ' + PKNEU,
     neu='Fassung 9: Merkboxen übersichtlich (Titel, eine Aussage pro Zeile, Formeln in eigenen Zeilen, Tabellen), „Das Wichtigste“ als Tabelle, am Ende des Matura-Trainings eine schwere Typ-1-Aufgabe und eine Typ-2-Aufgabe auf Maturaniveau (die Nummern davor bleiben). Fassung 8: Zwei Trainingsaufgaben mit Kontext und eine Typ-2-Aufgabe dazu (Beet, Flugbahn eines Balls, Typ 2 Eisverkauf), die Nummern davor bleiben. Fassung 7: Technologie-Befehle (GeoGebra) bei den Beispielen. Fassung 6: Matura-Training mit zwei zusätzlichen, trennschärferen Aufgaben (Parabeln zuordnen, Vieta mit Parametern). Fassung 5: Diskriminante mit kleiner und großer Formel angeschrieben, Beispiel mit nach unten offener Parabel, Sonderfälle a · x² + c und a · x², Produktform als andere Variante bei Vieta. Fassung 4: Parabel mit Schiebereglern für a, b und c, die Diskriminante wird live angezeigt. Mehr zur Diskriminante, neuer Schritt „Satz von Vieta“, Produktform beim Produkt-Null-Satz, Scheitelform entfernt. Davor: ' + NEU)

# ---------------------------------------------------------------- 6 Potenz- und Polynomfunktionen
g_pot = {'x': 'x', 'y': 'f(x)', 'xmin': -2, 'xmax': 3, 'ymin': -3, 'ymax': 5, 'xstep': 1, 'ystep': 1,
         'kurven': [{'name': 'x²', 'f': 'x^2', 'bis': 2.236}, {'name': 'x³', 'f': 'x^3', 'von': -1.442, 'bis': 1.709}, {'name': '1/x', 'f': '1/x', 'von': 0.2, 'bis': 3}, {'name': '√x', 'f': 'sqrt(x)', 'von': 0, 'bis': 3}],
         'unter': 'Potenzfunktionen: x² (Parabel), x³, [[1 | x]] (Hyperbel, nur für x > 0 gezeichnet) und √x = x hoch [[1 | 2]].'}
T('Potenzfunktionen', """Ein Würfel bekommt die doppelte Kantenlänge. **Hat er dann doppelt so viel Volumen?**

[[Klick]]

Nein, viel mehr: V = a³, also (2a)³ = 8 · a³. Das 8-Fache!

[[Bild wuerfel]]

> **Potenzfunktionen f(x) = a · xᶻ**
> | z | Graph |
> | 2 | Parabel |
> | 3 | kubische Funktion |
> | −1 | Hyperbel f(x) = [[a | x]] |
> | [[1 | 2]] | Wurzelfunktion |
> Wird x mit c multipliziert, wird f(x) mit cᶻ multipliziert:
> ~ f(c · x) = cᶻ · f(x)""")

g_hyp = {'x': 'Personen x', 'y': 'Stunden t(x)', 'xmin': 0, 'xmax': 7, 'ymin': 0, 'ymax': 14, 'xstep': 1, 'ystep': 2,
         'kurven': [{'name': 't', 'f': '12/x', 'von': 0.86, 'bis': 7}],
         'marken': [{'x': 1, 'y': 12, 't': '(1 | 12)', 'pos': 'r'}, {'x': 2, 'y': 6, 't': '(2 | 6)', 'pos': 'ur'}, {'x': 3, 'y': 4, 't': '(3 | 4)', 'pos': 'ur'}, {'x': 6, 'y': 2, 't': '(6 | 2)', 'pos': 'ol'}],
         'unter': 't(x) = [[12 | x]]: Die Punkte liegen auf einer Hyperbel. x · t(x) ist immer 12.'}
T('Indirekte Proportionalität', """Eine Person malt eine Wohnung in 12 Stunden aus. **Wie lange brauchen 3 Personen,** wenn alle gleich schnell arbeiten?

[[Klick]]

Dreimal so viele Personen, ein Drittel der Zeit: 12 : 3 = 4 Stunden.

[[Grafik 1]]

| Personen x | 1 | 2 | 3 | 4 | 6 |
| Stunden t(x) | 12 | [[+]] 6 | [[+]] 4 | [[+]] 3 | [[+]] 2 |

[[Klick]]

> **Indirekte Proportionalität**
> ~ f(x) = [[a | x]] = a · x⁻¹
> Das Produkt x · f(x) = a bleibt immer gleich.
> Doppeltes x, halber Funktionswert. Der Graph ist eine Hyperbel.""", [g_hyp])

g_poly = {'x': 'x', 'y': 'f(x)', 'xmin': -3, 'xmax': 3, 'ymin': -4, 'ymax': 4, 'xstep': 1, 'ystep': 1,
          'kurven': [{'name': 'f', 'f': '0.5*x^3-2*x', 'von': -2.65, 'bis': 2.65}],
          'marken': [{'x': -2, 'y': 0, 't': '−2', 'pos': 'ul'}, {'x': 0, 'y': 0, 't': '0', 'pos': 'ur'}, {'x': 2, 'y': 0, 't': '2', 'pos': 'ul'}],
          'unter': 'f(x) = 0,5 · x · (x − 2) · (x + 2): Grad 3, drei Nullstellen, zwei Extremstellen, eine Wendestelle.'}
T('Polynomfunktionen', """**Polynomfunktion** vom Grad n: f(x) = aₙ · xⁿ + … + a₁ · x + a₀

[[Grafik 1]]

Die Produktform zeigt die Nullstellen sofort: x · (x − 2) · (x + 2) = 0 hat die Lösungen 0, 2 und −2.

> **Polynomfunktion vom Grad n**
> | Stellen | höchstens |
> | Nullstellen | n |
> | Extremstellen | n − 1 |
> | Wendestellen | n − 2 |
> Bei ungeradem Grad gibt es mindestens eine Nullstelle: Der Graph kommt von unten und geht nach oben oder umgekehrt.
> Die **Produktform** a · (x − x₁) · (x − x₂) · … zeigt die Nullstellen x₁, x₂, …

**Kurz nachgedacht:** Ein Graph hat 4 Nullstellen und 3 Extremstellen. Welchen Grad hat die Polynomfunktion mindestens?

[[Klick]]

Mindestens 4: 4 Nullstellen brauchen Grad 4, und 3 Extremstellen brauchen ebenfalls Grad 4.""", [g_poly])

A(KC, ['m8-fa-pot-zuord', 'm8-fa-ip-arbeit', 'm8-fa-poly-grad'], praes=False)
T('Das Wichtigste auf einen Blick', """[[Grafik 1]]

| Funktion | Das Wichtigste |
| Potenz­funktion a · xᶻ | x mal c ergibt f(x) mal cᶻ |
| indirekt proportional [[a | x]] | x · f(x) = a, Hyperbel |
| Polynom vom Grad n | höchstens n Nullstellen, n − 1 Extremstellen, n − 2 Wendestellen |
| ungerader Grad | mindestens eine Nullstelle |

**Matura-Tipp:** Bei „Grad mindestens“ Nullstellen und Extremstellen zählen: 3 Nullstellen brauchen mindestens Grad 3.""", [g_pot])

A(TK, ['m8-fa-kontext-bus', 'm8-fa-pot-tr-ballon', 'm8-fa-poly-tr-schachtel', 'm8-fa-poly-tr-huegel'])
A(MT, ['m8-fa-pot-licht', 'm8-fa-ip-terme', 'm8-fa-pot-ab', 'm8-fa-poly-graph4', 'm8-fa-poly-2aus5', 'm8-fa-pot-zuord-m', 'm8-fa-mt-poly-term', 'm8-fa-mt-t2-gewinn'])
PFAD('polynome', 'Potenz- und Polynomfunktionen',
     'Potenzfunktionen, indirekte Proportionalität, Polynomfunktionen mit Grad, Nullstellen, Extrem- und Wendestellen (FA 3, FA 4). Etwa 45 Minuten.',
     ['m-ip-graph', 'm8-fa-hue-poly-graph', 'm8-fa-hue-wuerfel', 'm8-fa-hue-poly-nullst', 'm8-fa-pk-poly-tabelle', 'm8-fa-pk-poly-graph-werte', 'm8-fa-pk-schaukelstuhl', 'm8-fa-pk-poly-param'], v=8,
     pkv=3, pkneu='Fassung 3: Neu: zwei Typ-1-Aufgaben zum Wechsel zwischen Tabelle und Graph (FA 4.2). ' + PKNEU,
     neu='Fassung 8: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 7: Merkboxen übersichtlich (Titel, eine Aussage pro Zeile, Formeln in eigenen Zeilen, Tabellen), „Das Wichtigste“ als Tabelle, am Ende des Matura-Trainings eine schwere Typ-1-Aufgabe und eine Typ-2-Aufgabe auf Maturaniveau (die Nummern davor bleiben). Fassung 6: Zwei Trainingsaufgaben mit Kontext und eine Typ-2-Aufgabe dazu (Luftballon, Schachtel aus Karton, Typ 2 Hügel im Bikepark), die Nummern davor bleiben. Fassung 5: Tabelle im Wichtigsten passt aufs Handy. Fassung 4: Matura-Training mit zusätzlichen, trennschärferen Aufgaben, auch mit Parametern statt Zahlen. ' + NEU)

# ---------------------------------------------------------------- 7 Exponentialfunktionen
g_linexp = {'x': 't in Jahren', 'y': 'Guthaben in €', 'xmin': 0, 'xmax': 15, 'ymin': 0, 'ymax': 4500, 'xstep': 1, 'ystep': 500,
            'kurven': [{'name': '+100 € pro Jahr', 'f': '1000+100*x'}, {'name': '+10 % pro Jahr', 'f': '1000*1.1^x'}],
            'unter': 'Am Anfang wachsen beide fast gleich, dann zieht die Exponentialfunktion davon.'}
T('100 € mehr oder 10 % mehr?', """Zwei Angebote für dein Guthaben von 1000 €:
**Angebot 1:** Jedes Jahr kommen 100 € dazu.
**Angebot 2:** Jedes Jahr kommen 10 % dazu.

Welches nimmst du?

[[Klick]]

[[Grafik 1]]

| Jahr | 0 | 1 | 2 | 10 |
| +100 € | 1000 | [[+]] 1100 | [[++]] 1200 | [[++]] 2000 |
| +10 % | 1000 | [[+]] 1100 | [[+]] 1210 | [[+]] 2594 |

[[Klick]]

Am Anfang fast gleich, auf Dauer wächst die Exponentialfunktion viel schneller.

> **Linear oder exponentiell?**
> | Wachstum | pro Schritt |
> | linear | gleicher Betrag k dazu: f(x + 1) = f(x) + k |
> | exponentiell | gleicher Faktor b: f(x + 1) = b · f(x) |
> Exponentialfunktion mit dem Startwert a = f(0):
> ~ f(t) = a · bᵗ
> Zunahme um p %: b = 1 + [[p | 100]]. Abnahme um p %: b = 1 − [[p | 100]].""", [g_linexp])

g_exp = {'x': 't', 'y': 'f(t)', 'xmin': 0, 'xmax': 8, 'ymin': 0, 'ymax': 400, 'xstep': 1, 'ystep': 50,
         'kurven': [{'name': '100 · 1,2ᵗ', 'f': '100*1.2^x', 'bis': 7.6}, {'name': '100 · 0,8ᵗ', 'f': '100*0.8^x'}],
         'unter': 'b = 1,2: Wachstum um 20 % pro Schritt. b = 0,8: Abnahme um 20 % pro Schritt. Beide starten bei a = 100.'}
T('Die Parameter a und b', """[[Grafik 1]]

> **Exponentialfunktion f(t) = a · bᵗ**
> | Parameter | Bedeutung |
> | a = f(0) | Startwert, Schnitt mit der y-Achse |
> | b > 1 | Wachstum |
> | 0 < b < 1 | Abnahme |
> Eine Exponentialfunktion hat keine Nullstelle, denn bᵗ ist immer positiv.
> **e-Form:**
> ~ f(t) = a · e^(λ · t)
> λ > 0: Wachstum, λ < 0: Abnahme. Es gilt (eˣ)′ = eˣ.

**Kurz nachgedacht:** N(t) = 2000 · 0,9ᵗ beschreibt die Anzahl der Wildbienen in einem Gebiet (t in Jahren). Was bedeuten 2000 und 0,9?

[[Klick]]

Am Anfang gibt es 2000 Bienen. Jedes Jahr bleiben 90 %, es gehen also 10 % verloren.""", [g_exp])

g_hw = {'x': 't in Stunden', 'y': 'Menge in mg', 'xmin': 0, 'xmax': 16, 'ymin': 0, 'ymax': 110, 'xstep': 2, 'ystep': 10,
        'kurven': [{'name': 'm', 'f': '100*0.5^(x/4)', 'at': 20}],
        'marken': [{'x': 0, 'y': 100, 't': '100 mg', 'pos': 'r'}, {'x': 4, 'y': 50, 't': '50 mg', 'pos': 'or'}, {'x': 8, 'y': 25, 't': '25 mg', 'pos': 'or'}, {'x': 12, 'y': 12.5, 't': '12,5 mg', 'pos': 'or'}],
        'unter': 'Alle 4 Stunden halbiert sich die Menge, egal wann man zu zählen beginnt.'}
T('Halbwertszeit und Verdoppelungszeit', """Von einem Medikament wird in 4 Stunden die Hälfte abgebaut. **Wie viel ist nach 12 Stunden noch im Körper?**

[[Klick]]

[[Grafik 1]]

12 Stunden sind 3 Halbwertszeiten: [[1 | 2]] · [[1 | 2]] · [[1 | 2]] = [[1 | 8]] der Anfangsmenge.

> **Halbwertszeit und Verdoppelungszeit**
> | Zeit | Bedingung |
> | Halbwertszeit: Die Menge halbiert sich. | bᵀ = [[1 | 2]] |
> | Verdoppelungszeit: Die Menge verdoppelt sich. | bᵀ = 2 |
> Beide hängen nicht vom Startzeitpunkt ab.
> ~ T = [[ln(0,5) | ln(b)]] bzw. T = [[ln(2) | ln(b)]]

**Mit Technologie:** Wann sind nur noch 10 % da? Alle 4 Stunden halbiert sich die Menge, also gilt 0,5^(t/4) = 0,1. NLöse(0.5^(t/4) = 0.1) liefert t ≈ 13,3, also nach gut 13 Stunden. NLöse rechnet näherungsweise (englisch NSolve).

Das Zerfallsgesetz der Radioaktivität ist genau so eine Exponentialfunktion.""", [g_hw])

A(KC, ['m8-fa-exp-erkennen', 'm8-fa-exp-faktor', 'm8-fa-exp-halbwert'], praes=False)
T('Das Wichtigste auf einen Blick', """| Gesucht | So geht es |
| Funktion | f(t) = a · bᵗ mit Startwert a = f(0) und Faktor b pro Schritt |
| Zunahme um p % pro Schritt | b = 1 + [[p | 100]] |
| Abnahme um p % pro Schritt | b = 1 − [[p | 100]], z. B. −20 %: b = 0,8 |
| Zunahme um p % in n Schritten | bⁿ = 1 + [[p | 100]] |
| z. B. +20 % in 5 Jahren | b⁵ = 1,2, also b = ⁵√1,2 ≈ 1,037 |
| Halbwertszeit T | bᵀ = 0,5 |
| Verdoppelungszeit T | bᵀ = 2 |
| t | a · bᵗ = y lösen: t = [[ln(y : a) | ln(b)]] oder mit NLöse |

> **Exponentiell:** gleicher Faktor statt gleicher Betrag
> ~ f(t + 1) = b · f(t)

**Matura-Tipp:** Text mit „%“ pro Zeiteinheit oder „halbiert sich alle …“: exponentiell. Text mit „um … Liter pro Stunde“: linear.""")

A('Trainingsaufgaben mit Kontext', ['m8-fa-kontext-iod', 'm8-fa-exp-tr-faktor', 'm8-fa-exp-tr-caesium', 'm8-fa-exp-tr-licht', 'm8-fa-exp-tr-wald'])
A(MT, ['m8-fa-exp-param', 'm8-fa-exp-zehn', 'm8-fa-exp-eform', 'm8-fa-exp-eig-2aus5', 'm8-fa-exp-verdopplung', 'm8-fa-exp-zwei-jahre', 'm8-fa-exp-param-t', 'm8-fa-mt-exp-2aus5', 'm8-fa-mt-t2-koffein'])
PFAD('exponential', 'Exponentialfunktionen, Wachstum und Zerfall',
     'Linear oder exponentiell, Parameter a und b, e-Form, Halbwerts- und Verdoppelungszeit (FA 5). Etwa 45 Minuten.',
     ['m-exp-graph', 'm8-fa-hue-exp-bakterien', 'm8-fa-hue-exp-relativ', 'm8-fa-pk-tee-modell', 'm8-fa-hue-exp-t2', 'm8-fa-pk-vitamin', 'm8-fa-pk-exp-param', 'm8-fa-pk-exp-c14'], v=8,
     pkv=4, pkneu='Fassung 4: Neu: Typ-1-Aufgabe zum Arbeiten mit einem Modell (FA 1.7). Fassung 3: neue Typ-2-Aufgabe zur Radiokarbonmethode (Halbwertszeit, Alter berechnen). ' + PKNEU,
     neu='Fassung 8: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 7: Merkboxen übersichtlich (Titel, eine Aussage pro Zeile, Formeln in eigenen Zeilen, Tabellen), „Das Wichtigste“ als Tabelle, am Ende des Matura-Trainings eine schwere Typ-1-Aufgabe und eine Typ-2-Aufgabe auf Maturaniveau (die Nummern davor bleiben). Fassung 6: Trainingsaufgaben zu Wachstumsfaktor aus mehreren Jahren, Abnahmefaktor aus der Halbwertszeit, t berechnen und die Typ-2-Aufgabe Holz im Wald. Fassung 5: Technologie-Befehle (GeoGebra) bei den Beispielen. Fassung 4: Matura-Training mit zusätzlichen, trennschärferen Aufgaben, auch mit Parametern statt Zahlen. ' + NEU)

# ---------------------------------------------------------------- 8 Vektoren und Geraden
g_vadd = {'x': 'x', 'y': 'y', 'xmin': -0.5, 'xmax': 7.02, 'ymin': -0.5, 'ymax': 3.5, 'xstep': 1, 'ystep': 1, 'xticks': [0, 1, 2, 3, 4, 5, 6, 7], 'yticks': [0, 1, 2, 3],
          'kurven': [{'p': [[0, 0], [4, 1]], 'farbe': '#1f4e9e', 'strich': ''}, {'p': [[3.687, 1.065], [4, 1], [3.754, 0.795]], 'farbe': '#1f4e9e', 'strich': ''}, {'p': [[4, 1], [5, 3]], 'farbe': '#c0392b', 'strich': ''}, {'p': [[4.747, 2.805], [5, 3], [4.996, 2.68]], 'farbe': '#c0392b', 'strich': ''}, {'p': [[0, 0], [5, 3]], 'farbe': '#1e8449', 'strich': ''}, {'p': [[4.681, 2.971], [5, 3], [4.825, 2.732]], 'farbe': '#1e8449', 'strich': ''}],
          'marken': [{'x': 2.2, 'y': 0.55, 't': 'a = (4, 1)', 'pos': 'ur', 'punkt': False}, {'x': 4.55, 'y': 2, 't': 'b = (1, 2)', 'pos': 'r', 'punkt': False}, {'x': 2.2, 'y': 1.45, 't': 'a + b = (5, 3)', 'pos': 'ol', 'punkt': False}],
          'unter': 'Vektoren addieren heißt Pfeile aneinanderhängen: (4, 1) + (1, 2) = (5, 3).'}
T('Rechnen mit Vektoren', """Ein Café bestellt 20 kg Kaffee, 30 kg Zucker und 10 kg Kakao. Die Preise pro kg sind 12 €, 1 € und 8 €. **Was kostet alles zusammen?**

[[Klick]]

Mengen und Preise als Vektoren: [[→M]] = [[vek 20; 30; 10]] und [[→P]] = [[vek 12; 1; 8]]

~ [[→M]] · [[→P]] = 20 · 12 + 30 · 1 + 10 · 8
~ = 240 + 30 + 80 = 350

Alles zusammen kostet 350 €. Geometrisch zeichnet man Vektoren in der Ebene, Addieren heißt Vektoren aneinanderhängen:

[[Bild m8-vadd]]

> **Rechnen mit Vektoren**
> Gerechnet wird Koordinate für Koordinate. Summe und Vielfaches sind wieder Vektoren:
> ~ [[vek a₁; a₂]] + [[vek b₁; b₂]] = [[vek a₁ + b₁; a₂ + b₂]]
> ~ r · [[vek a₁; a₂]] = [[vek r · a₁; r · a₂]]
> Das Skalarprodukt ist eine **Zahl**, kein Vektor:
> ~ [[→a]] · [[→b]] = a₁ · b₁ + a₂ · b₂""")

T('Vom Punkt zum Vektor', """**Wie kommt man von A = (1 | 1) nach B = (4 | 3)?**

[[Klick]]

3 nach rechts, 2 nach oben:

~ [[→AB]] = B − A = [[vek 4 − 1; 3 − 1]] = [[vek 3; 2]]

Kippt man [[→AB]] um 90°, erhält man einen Normalvektor [[→n]] = [[vek −2; 3]]:

[[Bild m8-vpunkt]]

Länge: |[[→AB]]| = √(3² + 2²) = √13 ≈ 3,61

> **Punkte und Vektoren**
> Vektor von A nach B („Spitze minus Schaft“):
> ~ [[→AB]] = B − A
> Länge (Betrag) von [[→a]] = [[vek a₁; a₂]]:
> ~ |[[→a]]| = √(a₁² + a₂²)
> Mittelpunkt der Strecke AB:
> ~ M = [[1 | 2]] · (A + B)
> **Orthogonalitätskriterium:** [[→a]] und [[→b]] stehen normal, wenn [[→a]] · [[→b]] = 0.
> Kippregel in ℝ²: [[vek −a₂; a₁]] steht normal auf [[vek a₁; a₂]].""")

T('Geraden', """[[Bild m8-gerade]]

Im Bild: g: X = (1 | 2) + t · [[vek 2; 1]]. [[→n]] = [[vek −1; 2]] steht normal auf [[vek 2; 1]]. Mit P = (1 | 2) ergibt die Normalvektorform −x + 2y = −1 + 4 = 3.

> **Geraden**
> Parameterform (in ℝ² und ℝ³), mit Punkt P und Richtungsvektor [[→r]]:
> ~ X = P + t · [[→r]]
> Normalvektorform (nur in ℝ²), mit Normalvektor [[→n]] = [[vek a; b]]:
> ~ [[→n]] · X = [[→n]] · P
> ~ a · x + b · y = c
> Lage zweier Geraden:
> | Richtungs­vektoren | Lage |
> | parallel, gemein­samer Punkt | ident |
> | parallel, kein gemein­samer Punkt | parallel und ver­schie­den |
> | nicht parallel | schneidend, in ℝ³ auch windschief |

**Kurz nachgedacht:** Liegt der Punkt Q = (7 | 5) auf g?

[[Klick]]

Ja: Für t = 3 ist (1 | 2) + 3 · [[vek 2; 1]] = (7 | 5). Probe mit der Normalvektorform: −7 + 2 · 5 = 3""")

A(KC, ['m8-ag-vek-skalar', 'm8-ag-vek-normal', 'm-vek-ab'], praes=False)
T('Das Wichtigste auf einen Blick', """| Rechnung | Bedeutung |
| B − A | Vektor von A nach B |
| √(v₁² + v₂²) | Länge von [[→v]], eine Zahl |
| [[1 | 2]] · (A + B) | Mittelpunkt von AB |
| [[→a]] · [[→b]] = a₁ · b₁ + a₂ · b₂ | Skalarprodukt, eine Zahl |
| [[→a]] · [[→b]] = 0 | [[→a]] und [[→b]] stehen normal |
| X = P + t · [[→r]] | Gerade in Parameterform |
| a · x + b · y = c | Gerade mit Normalvektor [[vek a; b]] |

**Matura-Tipp:** Bei Vektoren im Kontext (Stückzahlen, Preise) immer fragen: Was steht in den Koordinaten? Das Skalarprodukt aus Mengen und Preisen ist der Gesamtpreis.""")

A(TK, ['m8-ag-kontext-billard', 'm8-ag-vek-tr-kurse', 'm8-ag-ger-tr-boot', 'm8-ag-ger-tr-faehre'])
A(MT, ['m8-ag-vek-deuten', 'm8-ag-vek-normal-a', 'm8-ag-vek-parallelogramm', 'm8-ag-ger-lage', 'm8-ag-ger-punkt', 'm8-ag-mt-vek-dreieck', 'm8-ag-mt-t2-schiffe'])
PFAD('vektoren', 'Vektoren und Geraden',
     'Rechnen mit Vektoren im Kontext, Skalarprodukt, Länge, Normalvektor, Geraden in Parameter- und Normalvektorform (AG 3). Etwa 45 Minuten.',
     ['m-ger-param', 'm8-ag-hue-vek-laenge', 'm8-ag-hue-vek-zuord', 'm8-ag-hue-ger-normalform', 'm8-ag-pk-pyramide', 'm8-ag-pk-ger-param'], v=8,
     neu='Fassung 8: Bei Geraden ohne gemeinsamen Punkt steht jetzt „parallel und verschieden“, weil auch idente Geraden parallel sind. Fassung 7: Merkboxen übersichtlich (Titel, eine Aussage pro Zeile, Formeln in eigenen Zeilen, Tabellen), „Das Wichtigste“ als Tabelle, am Ende des Matura-Trainings eine schwere Typ-1-Aufgabe und eine Typ-2-Aufgabe auf Maturaniveau (die Nummern davor bleiben). Fassung 6: „Vektor“ statt „Pfeil“, ohne „Ortsvektor“. Fassung 5: Zwei Trainingsaufgaben mit Kontext und eine Typ-2-Aufgabe dazu (Einnahmen aus Kursen, ferngesteuertes Boot, Typ 2 Fähre und Segelboot), die Nummern davor bleiben. Fassung 4: Schreibweise wie in M4 (Spaltenvektoren, Vektorpfeile, Punkte mit senkrechtem Strich), neue Bilder im Gitter, Normalvektor mit Kippregel. ' + NEU,
     pkv=4, pkneu='Fassung 4: ohne „Ortsvektor“ in einer Rückmeldung der Glaspyramide. Fassung 3: Schreibweise wie in M4 (Spaltenvektoren), Glaspyramide ohne Winkelformel (der Maturakatalog verlangt beim Skalarprodukt geometrisch nur a · b = 0). ' + PKNEU)

# ---------------------------------------------------------------- 9 Trigonometrie und Sinusfunktion
T('Winkelfunktionen im rechtwinkeligen Dreieck', """Eine Rollstuhlrampe überwindet 1 m Höhe auf 12 m waagrechter Länge. **Wie groß ist der Steigungswinkel?**

[[Bild dreieck]]

[[Klick]]

tan α = [[Gegenkathete von α | Ankathete von α]] = [[1 | 12]], also α ≈ 4,8°

> **Winkelfunktionen im rechtwinkeligen Dreieck**
> Für den Winkel α gilt:
> ~ sin α = [[Gegenkathete von α | Hypotenuse]]
> ~ cos α = [[Ankathete von α | Hypotenuse]]
> ~ tan α = [[Gegenkathete von α | Ankathete von α]]
> Ankathete und Gegenkathete gehören immer zu einem bestimmten Winkel: Die Gegenkathete von α ist die Ankathete von β.
> Den Winkel aus einem Seitenverhältnis liefern sin⁻¹, cos⁻¹ und tan⁻¹ (Taschenrechner auf Grad stellen).""")

T('Steigung und Steigungswinkel', """Eine Gerade hat die Steigung k = 0,5. **Unter welchem Winkel φ steigt sie gegenüber der x-Achse an?**

[[Klick]]

[[Animation steigung]]

Im Steigungsdreieck ist Δy die Gegenkathete von φ und Δx die Ankathete von φ. Also ist tan φ = [[Δy | Δx]] = k = 0,5 und φ = tan⁻¹(0,5) ≈ 26,6°.

> **Steigung und Steigungswinkel**
> ~ k = tan φ
> ~ φ = tan⁻¹(k)
> φ wird von der positiven x-Richtung aus gemessen. Bei k < 0 fällt die Gerade, φ ist dann negativ.
> Bei Funktionen ist f′(x₀) die Steigung der Tangente an der Stelle x₀:
> ~ tan φ = f′(x₀)

**Kurz nachgedacht:** Eine Straße steigt unter dem Winkel 5° an. Wie groß ist ihre Steigung in Prozent?

[[Klick]]

k = tan(5°) ≈ 0,087, also rund 8,7 % Steigung.""")

g_ek = {'x': 'x', 'y': 'y', 'xmin': -2.26, 'xmax': 2.26, 'ymin': -1.2, 'ymax': 1.2, 'xstep': 0.5, 'ystep': 0.5, 'xticks': [-2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2], 'yticks': [-1, -0.5, 0, 0.5, 1],
        'kurven': [{'f': 'sqrt(1-x^2)', 'von': -1, 'bis': 1, 'farbe': '#888', 'strich': ''}, {'f': '-sqrt(1-x^2)', 'von': -1, 'bis': 1, 'farbe': '#888', 'strich': ''},
                   {'p': [[0, 0], [0.866, 0.5]], 'farbe': '#1f4e9e', 'strich': ''}, {'p': [[0, 0], [-0.866, 0.5]], 'farbe': '#c0392b', 'strich': ''},
                   {'p': [[-0.866, 0.5], [0.866, 0.5]], 'farbe': '#555', 'strich': '3 4'}],
        'marken': [{'x': 0.866, 'y': 0.5, 't': '30°: (0,87 | 0,5)', 'pos': 'or'}, {'x': -0.866, 'y': 0.5, 't': '150°: (−0,87 | 0,5)', 'pos': 'ol'}],
        'unter': 'Gleiche Höhe: sin(150°) = sin(30°). Gespiegelte x-Koordinate: cos(150°) = −cos(30°).'}
T('Der Einheitskreis', """Ein rechtwinkeliges Dreieck hat keinen Winkel von 150°. Trotzdem liefert der Taschenrechner sin(150°) = 0,5. **Woher kommt dieser Wert?**

[[Klick]]

[[Animation einheitskreis]]

Am **Einheitskreis** (Radius 1) gehört zu jedem Winkel ein Punkt P. Seine Koordinaten sind der Cosinus und der Sinus. **Der Winkel beginnt immer an der positiven x-Achse** und dreht gegen den Uhrzeigersinn. Der Punkt zu 150° liegt genauso hoch wie der zu 30°.

**Schieb an α.** In welchen Quadranten ist sin α negativ?

[[Klick]]

Im 3. und 4. Quadranten, also für 180° < α < 360°: Dort liegt P unter der x-Achse.

> **Einheitskreis**
> Zum Winkel α gehört der Punkt
> ~ P = (cos α | sin α)
> cos α ist die x-Koordinate, sin α die y-Koordinate.
> ~ sin(180° − α) = sin α
> ~ cos(180° − α) = −cos α
> Vorzeichen:
> | Quadrant | sin α | cos α |
> | 1. | + | + |
> | 2. | + | − |
> | 3. | − | − |
> | 4. | − | + |
> **Bogenmaß:**
> ~ 180° = π
> ~ 360° = 2π""")

g_sin = {'x': 'x', 'y': 'f(x)', 'xmin': 0, 'xmax': 6.2832, 'ymin': -2.5, 'ymax': 2.5, 'xstep': 1, 'ystep': 1,
         'xticks': [0, 1.5708, 3.1416, 4.7124, 6.2832], 'xlab': ['0', 'π/2', 'π', '3π/2', '2π'],
         'kurven': [{'name': 'sin(x)', 'f': 'sin(x)', 'at': 60}, {'name': '2 · sin(x)', 'f': '2*sin(x)', 'at': 50}, {'name': 'sin(2x)', 'f': 'sin(2*x)', 'at': 130}],
         'unter': 'a = 2 macht den Graphen doppelt so hoch, b = 2 halbiert die Periode.'}
T('Die Sinusfunktion', """[[Animation sinus]]

**Schieb an a und an b.** Was ändert sich am Graphen, was bleibt gleich?

[[Klick]]

a streckt den Graphen in die Höhe (bei negativem a gespiegelt), die Periode bleibt gleich. b staucht ihn waagrecht: Im Intervall [0; 2π] liegen genau b Schwingungen. Größeres b, mehr Schwingungen, kürzere Periode, die Höhe bleibt gleich.

> **Sinusfunktion f(x) = a · sin(b · x)**
> | Parameter | Bedeutung |
> | a (a > 0) | Amplitude: Der Graph geht von −a bis a. |
> | b | Anzahl der Schwingungen im Intervall [0; 2π] |
> Periode:
> ~ p = [[2π | b]]
> Größeres b: mehr Schwingungen, kürzere Periode.
> In der Physik schreibt man y(t) = r · sin(ω · t) mit der Amplitude r, der Kreisfrequenz ω und der Periodendauer T = [[2π | ω]].
> Der Cosinus ist der verschobene Sinus:
> ~ cos(x) = sin(x + [[π | 2]])
> Ableitungen:
> ~ [sin(x)]′ = cos(x)
> ~ [cos(x)]′ = −sin(x)

**Kurz nachgedacht:** Welche Amplitude und welche Periode hat f(x) = 4 · sin(0,5 · x)?

[[Klick]]

Amplitude 4, Periode [[2π | 0,5]] = 4π. Wegen b = 0,5 liegt in [0; 2π] nur eine halbe Schwingung. Der Graph ist viermal so hoch und doppelt so lang wie sin(x).""")

A(KC, ['m8-ag-trig-rampe', 'm8-ag-trig-dreieck', 'm8-ag-ek-vorzeichen'], praes=False)
A('Übung: Steigung und Steigungswinkel', ['m8-ag-steig-winkel', 'm8-ag-steig-param', 'm8-ag-steig-prozent', 'm8-an-steig-tangente'])
T('Das Wichtigste auf einen Blick', """| Thema | Das Wichtigste |
| sin α, cos α, tan α | [[GK | H]], [[AK | H]], [[GK | AK]] |
| GK, AK, H | Gegenkathete von α, Ankathete von α, Hypotenuse |
| Steigungs­winkel | k = tan φ |
| bei Funktionen | tan φ = f′(x₀) |
| Einheitskreis | Der Punkt zum Winkel α hat die Koordinaten cos α und sin α. |
| 180° − α | sin bleibt gleich, cos wechselt das Vorzeichen |
| a · sin(b · x) | Amplitude a, b Schwingungen in [0; 2π] |
| Periode | p = [[2π | b]] |
| Physik | y(t) = r · sin(ω · t) |
| Periodendauer | T = [[2π | ω]] |
| Ableitungen | [sin(x)]′ = cos(x), [cos(x)]′ = −sin(x) |

**Matura-Tipp:** a und b aus dem Graphen: a ist der höchste Wert. Für b die Länge einer ganzen Welle ablesen (Periode p), dann b = [[2π | p]].""")

A(TK, ['m8-ag-kontext-leiter', 'm8-ag-trig-tr-drachen', 'm8-ag-trig-tr-flugzeug', 'm8-fa-sin-tr-hafen'])
A(MT, ['m8-ag-trig-turm', 'm8-ag-ek-quadrant', 'm8-fa-sin-param', 'm8-fa-sin-zuord', 'm8-fa-sin-tag', 'm8-fa-mt-sin-ableitung', 'm8-ag-mt-t2-seilbahn'])
PFAD('trigonometrie', 'Trigonometrie und Sinusfunktion',
     'Winkelfunktionen im rechtwinkeligen Dreieck, Einheitskreis, Sinusfunktion mit Amplitude und Periode, Ableitungen (AG 4, FA 6). Etwa 45 Minuten.',
     ['m-trig-tan', 'm8-ag-hue-trig-baum', 'm8-fa-hue-sin-ableitung', 'm8-ag-pk-ek-param', 'm8-fa-pk-sin-tangente', 'm8-ag-pk-warte', 'm8-fa-pk-sin-param'], v=8,
     pkv=3, pkneu='Fassung 3: Neu: Typ-1-Aufgabe zur Ableitung der Sinusfunktion (FA 6.6). ' + PKNEU,
     neu='Fassung 8: Merkboxen übersichtlich (Titel, eine Aussage pro Zeile, Formeln in eigenen Zeilen, Tabellen), „Das Wichtigste“ als Tabelle, am Ende des Matura-Trainings eine schwere Typ-1-Aufgabe und eine Typ-2-Aufgabe auf Maturaniveau (die Nummern davor bleiben). Fassung 7: Zwei Trainingsaufgaben mit Kontext und eine Typ-2-Aufgabe dazu (Drachen, Steigflug, Typ 2 Wasserstand im Hafen), die Nummern davor bleiben. Fassung 6: In der Physik heißt die Amplitude r: y(t) = r · sin(ω · t). Pfeilspitzen der Winkelbögen enden genau am Schenkel. Fassung 5: Neue Folie „Steigung und Steigungswinkel“ (k = tan φ, auch für Tangenten: tan φ = f′(x₀)) mit Animation und eine Übung mit vier Aufgaben, zwei davon mit Parametern. Lösungen mit Skizzen und Winkelbögen. Einheitskreis als Animation mit Schieberegler für α (der Winkel beginnt an der positiven x-Achse, sin und cos als Strecken, Spiegelpunkt 180° − α) und Sinusfunktion mit Schiebereglern für a und b, b als Anzahl der Schwingungen in [0; 2π], Schreibweise der Physik mit ω und T. Fassung 4: Ankathete und Gegenkathete stehen immer mit ihrem Winkel da („Ankathete von α“), dazu der Hinweis, dass die Gegenkathete von α die Ankathete von β ist. ' + NEU)

# ---------------------------------------------------------------- 10 Änderungsraten und Ableitung
g_stadt = {'x': 't in Jahren ab 2020', 'y': 'Einwohner:innen', 'xmin': 0, 'xmax': 6, 'ymin': 19000, 'ymax': 24000, 'xstep': 1, 'ystep': 1000,
           'kurven': [{'name': 'P', 'f': '20000*1.15^(x/5)', 'at': 190}, {'p': [[0, 20000], [5, 23000]], 'farbe': '#c0392b', 'strich': '7 5'}, {'p': [[0, 20000], [5, 20000], [5, 23000]], 'farbe': '#1e8449', 'strich': ''}],
           'marken': [{'x': 0, 'y': 20000, 't': '2020: 20 000', 'pos': 'ur'}, {'x': 5, 'y': 23000, 't': '2025: 23 000', 'pos': 'ol'}, {'x': 2.5, 'y': 20000, 't': 'Δt = 5 Jahre', 'pos': 'u', 'punkt': False}, {'x': 5, 'y': 21500, 't': 'ΔP = 3 000', 'pos': 'r', 'punkt': False}],
           'unter': 'Die mittlere Änderungsrate ist die Steigung der roten Sekante: [[3 000 | 5]] = 600 Personen pro Jahr.'}
T('Vier Änderungsmaße', """2020 hatte eine Stadt 20 000 Einwohner:innen, 2025 waren es 23 000.
„Sie ist um 3 000 gewachsen“, sagt die eine. „Um 15 %“, sagt der andere. „Um 600 pro Jahr“, sagt die dritte. **Wer hat recht?**

[[Klick]]

Alle drei. Sie verwenden verschiedene Änderungsmaße:

[[Grafik 1]]

| Änderungsmaß | Formel und Beispiel |
| absolute Änderung | f(b) − f(a) = 3 000 Personen |
| relative Änderung | [[f(b) − f(a) | f(a)]] = 15 % |
| mittlere Änderungs­rate (Differenzen­quotient) | [[f(b) − f(a) | b − a]] = 600 Personen pro Jahr |
| momentane Änderungs­rate (Differential­quotient) | f′(x): Zuwachs pro Jahr genau im Jahr x |""", [g_stadt])

g_sek = {'x': 'x', 'y': 'f(x)', 'xmin': 0, 'xmax': 4, 'ymin': -1, 'ymax': 7, 'xstep': 1, 'ystep': 1,
         'kurven': [{'name': 'f', 'f': '0.5*x^2', 'bis': 3.74}, {'f': '2*x-1.5', 'von': 0.5, 'bis': 3.8}, {'f': '2*x-2', 'von': 0.8, 'bis': 4}],
         'marken': [{'x': 1, 'y': 0.5, 't': 'f(1) = 0,5', 'pos': 'r'}, {'x': 3, 'y': 4.5, 't': 'f(3) = 4,5', 'pos': 'l'}, {'x': 2, 'y': 2, 't': 'f′(2) = 2', 'pos': 'r'}],
         'unter': 'Blau: f(x) = 0,5x². Rot gestrichelt: die Sekante durch x = 1 und x = 3 mit der Steigung [[4,5 − 0,5 | 3 − 1]] = 2. Grün gepunktet: die Tangente bei x = 2, ebenfalls mit Steigung 2.'}
T('Sekante und Tangente', """[[Grafik 1]]

> **Sekante und Tangente**
> | Begriff | Bedeutung |
> | Differenzen­quotient [[f(b) − f(a) | b − a]] | Steigung der Sekante, mittlere Änderungsrate in [a; b] |
> | Differential­quotient f′(x) | Steigung der Tangente, momentane Änderungsrate |
> ~ f′(x) = [[lim h → 0]] [[f(x + h) − f(x) | h]]
> Einheit der Änderungsrate: Einheit von f pro Einheit von x.
> Ist s(t) der Weg, dann ist s′(t) = v(t) die Geschwindigkeit und v′(t) = a(t) die Beschleunigung.

**Kurz nachgedacht:** s(t) ist der Weg eines Radfahrers in m, t die Zeit in s. Was bedeutet s′(10) = 6?

[[Klick]]

10 Sekunden nach dem Start fährt er momentan mit einer Geschwindigkeit von 6 m/s.""", [g_sek])

g_abl = {'x': 'x', 'y': 'y', 'xmin': -2, 'xmax': 2, 'ymin': -6, 'ymax': 16, 'xstep': 0.5, 'ystep': 2,
         'kurven': [{'name': 'f', 'f': '2*x^3-5*x+7', 'von': -2, 'bis': 2}, {'name': 'f′', 'f': '6*x^2-5', 'von': -1.85, 'bis': 1.85, 'farbe': '#c0392b', 'strich': '7 5'}],
         'unter': 'f(x) = 2x³ − 5x + 7 (blau) und f′(x) = 6x² − 5 (rot): Wo f′ negativ ist, fällt f. Wo f′ = 0 ist, hat f einen Hoch- oder Tiefpunkt.'}
T('Ableitungsregeln', """Alle Regeln stehen in der Formelsammlung. Üben musst du, sie sicher anzuwenden.

> **Ableitungsregeln**
> | Funktion | Ableitung |
> | xⁿ | n · xⁿ⁻¹ |
> | [[1 | x]] = x⁻¹ | −x⁻² = −[[1 | x²]] |
> | √x = x[[^½]] | ½ · x[[^−½]] = [[1 | 2√x]] |
> | k · f(x) | k · f′(x) |
> | f(x) ± g(x) | f′(x) ± g′(x) |
> | Zahl k | 0 |
> | eˣ | eˣ |
> | sin(x) | cos(x) |
> | cos(x) | −sin(x) |
> | f(k · x) | k · f′(k · x) |

**Probier es aus:** Was ist die Ableitung von f(x) = 2x³ − 5x + 7?

[[Klick]]

f′(x) = 6x² − 5. Die 7 fällt weg, sie ändert nichts an der Steigung.

**Mit Technologie:** Ableitung(2x^3 - 5x + 7) liefert 6x² − 5 (englisch Derivative). Am TI-Nspire: d(2x^3 - 5x + 7, x) oder die Vorlage Ableitung im Menü Analysis.

[[Grafik 1]]""", [g_abl])

A(KC, ['m6-ae-luecke', 'm6-d-mittlere', 'm8-an-abl-2aus5'], praes=False)
T('Das Wichtigste auf einen Blick', """| Änderungsmaß | Formel |
| absolute Änderung | f(b) − f(a) |
| relative Änderung | [[f(b) − f(a) | f(a)]] |
| mittlere Änderungsrate | [[f(b) − f(a) | b − a]], die Sekantensteigung |
| momentane Änderungsrate | f′(x), die Tangentensteigung |
| Weg s, Geschwindigkeit v, Beschleunigung a | v = s′, a = v′ |

**Matura-Tipp:** Bei „Deute im Kontext“ immer mit Einheit antworten: „f′(3) = 600 heißt: Im Jahr 3 wächst die Stadt momentan um 600 Personen pro Jahr.“""")

A(TK, ['m8-an-kontext-foerderband', 'm8-an-ae-tr-ticket', 'm8-an-dq-tr-ballon', 'm8-an-tr-pool'])
A(MT, ['m8-an-relativ', 'm8-an-dq-temp', 'm6-d-deuten', 'm6-ae-zuord', 'm8-an-kette', 'm8-an-mt-speicher-2aus5', 'm8-an-mt-t2-oel'])
PFAD('ableitung', 'Änderungsraten und Ableitung',
     'Absolute, relative, mittlere und momentane Änderung, Sekante und Tangente, Ableitungsregeln (AN 1, AN 2). Etwa 45 Minuten.',
     ['m6-d-potenz', 'm6-ae-2aus5', 'm6-ar-st-2aus5', 'm6-w-deuten', 'm6-ae-bevoelkerung', 'm8-fa-pk-gezeiten', 'm8-an-pk-autofahrt', 'm8-an-pk-dq-param'], v=8,
     pkv=3, pkneu='Fassung 3: Neu: Typ-1-Aufgabe Ebbe und Flut mit der Ableitung des Sinus (FA 6.6). ' + PKNEU,
     neu='Fassung 8: Merkboxen übersichtlich (Titel, eine Aussage pro Zeile, Formeln in eigenen Zeilen, Tabellen), „Das Wichtigste“ als Tabelle, am Ende des Matura-Trainings eine schwere Typ-1-Aufgabe und eine Typ-2-Aufgabe auf Maturaniveau (die Nummern davor bleiben). Fassung 7: Zwei Trainingsaufgaben mit Kontext und eine Typ-2-Aufgabe dazu (Monatsticket, Heißluftballon, Typ 2 Pool ablassen), die Nummern davor bleiben. Fassung 6: Tabelle „Vier Änderungsmaße“ passt aufs Handy. Fassung 5: Ableitungsregeln auch für Brüche und Wurzeln, Ableiten am TI-Nspire. Fassung 4: Technologie-Befehle (GeoGebra) bei den Beispielen. ' + NEU)

# ---------------------------------------------------------------- 11 Kurvendiskussion
g_weg = {'x': 'Weg in km', 'y': 'Höhe in m', 'xmin': 0, 'xmax': 6.5, 'ymin': 0, 'ymax': 950, 'xstep': 1, 'ystep': 100,
         'kurven': [{'name': 'f', 'f': '-25*x^3+150*x^2', 'von': 0, 'bis': 6, 'fuell': {'deck': 0.12}}],
         'marken': [{'x': 4, 'y': 800, 't': 'Gipfel: f′ = 0', 'pos': 'o'}, {'x': 1.3, 'y': 198.6, 't': 'bergauf: f′ > 0', 'pos': 'ol'}, {'x': 5.3, 'y': 491, 't': 'bergab: f′ < 0', 'pos': 'r'}, {'x': 2, 'y': 400, 't': 'Wendepunkt: f″ = 0', 'pos': 'r'}],
         'unter': 'Höhenprofil f(x) = −25x³ + 150x². Am Wendepunkt ist der Weg am steilsten.'}
T('Monotonie und Krümmung', """Ein Wanderweg hat das Höhenprofil f(x) = −25x³ + 150x² (x in km, f(x) in m). **Woran erkennt man den Gipfel, ohne das Bild anzusehen?**

[[Klick]]

Vor dem Gipfel geht es bergauf, danach bergab. Genau am Gipfel ist der Weg kurz waagrecht: f′(x) = 0. Am Wendepunkt ist der Weg am steilsten, dort wechselt die Krümmung. Die Leisten unter dem Graphen zeigen die Vorzeichen von f′ und f″.

[[Bild kd-weg]]

> **Monotonie, Extremstellen, Krümmung**
> | Bedingung | Bedeutung für f |
> | f′(x) > 0 | f steigt |
> | f′(x) < 0 | f fällt |
> | f′(x) = 0, Vorzeichen­wechsel von + nach − | Maximum |
> | f′(x) = 0, Vorzeichen­wechsel von − nach + | Minimum |
> | f″(x) > 0 | linksgekrümmt, positiv gekrümmt |
> | f″(x) < 0 | rechtsgekrümmt, negativ gekrümmt |
> | f″(x) = 0 mit Vorzeichen­wechsel | Wendestelle |""")

g_kd = {'x': 'x', 'y': 'y', 'xmin': -2.5, 'xmax': 2.5, 'ymin': -4, 'ymax': 6, 'xstep': 0.5, 'ystep': 1,
        'kurven': [{'name': 'f', 'f': 'x^3-3*x', 'von': -2.19, 'bis': 2.35, 'at': 190}, {'name': 'f′', 'f': '3*x^2-3', 'von': -1.73, 'bis': 1.73, 'at': 185}],
        'marken': [{'x': -1, 'y': 2, 't': 'H(−1 | 2)', 'pos': 'o'}, {'x': 1, 'y': -2, 't': 'T(1 | −2)', 'pos': 'u'}, {'x': -1, 'y': 0, 't': '', 'pos': 'o'}, {'x': 1, 'y': 0, 't': '', 'pos': 'o'}],
        'unter': 'f(x) = x³ − 3x und f′(x) = 3x² − 3. Wo f′ die x-Achse schneidet, hat f Hoch- und Tiefpunkt.'}
T('f und f′ im Vergleich', """Gegeben ist f(x) = x³ − 3x mit der Ableitung f′(x) = 3x² − 3. **Woran erkennt man am Graphen von f′, wo f Hoch- und Tiefpunkte hat?**

[[Klick]]

[[Animation ableitung-kub]]

Drück ▶ Abspielen: Der Punkt P läuft am Graphen von f entlang, unten entsteht der Graph von f′. Bei x = −1 und x = 1 ist die Tangente waagrecht, dort schneidet der Graph von f′ die x-Achse.

> **Graph von f und Graph von f′**
> | am Graphen von f′ | bedeutet für f |
> | Nullstelle mit Vorzeichen­wechsel | Extremstelle |
> | über der x-Achse | f steigt |
> | unter der x-Achse | f fällt |
> | Extremstelle | Wendestelle |
> Dasselbe gilt für F und f, wenn F eine Stammfunktion von f ist, denn F′ = f.

**Kurz nachgedacht:** Wo hat f′ seinen kleinsten Wert, und was bedeutet das für f?

[[Klick]]

Bei x = 0. Dort fällt f am stärksten: Das ist die Wendestelle von f.""")

g_hoch = {'x': 'x', 'y': 'y', 'xmin': -1, 'xmax': 3.5, 'ymin': 0, 'ymax': 6, 'xstep': 0.5, 'ystep': 1,
          'kurven': [{'name': 'f', 'f': '-0.5*x^3+1.5*x^2+3', 'von': -1, 'bis': 3.45}, {'p': [[1.2, 5], [2.8, 5]], 'farbe': '#c0392b', 'strich': '7 5'}],
          'marken': [{'x': 2, 'y': 5, 't': 'H(2 | 5)', 'pos': 'ol'}, {'x': 0, 'y': 3, 't': 'f(0) = 3', 'pos': 'ur'}, {'x': 1, 'y': 4, 't': 'W', 'pos': 'ul'}],
          'unter': 'Hochpunkt H(2 | 5): Der Punkt liegt auf dem Graphen, also f(2) = 5, und die Tangente ist waagrecht (rot), also f′(2) = 0. Im Wendepunkt W gilt f″(1) = 0.'}
T('Eigenschaften in Gleichungen übersetzen', """f(x) = ax³ + bx² + cx + d hat **4 Unbekannte**. Um f zu finden, braucht man also 4 Angaben, und jede wird zu einer Gleichung:

| Angabe im Text | [[+]] Gleichung |
| Der Graph geht durch P(1 | 3). | f(1) = 3 |
| Der Graph schneidet die y-Achse bei 2. | f(0) = 2 |
| Bei x = 2 liegt ein Extrempunkt. | f′(2) = 0 |
| Bei x = 0 liegt ein Wendepunkt. | f″(0) = 0 |
| Die Tangente bei x = 1 hat die Steigung 4. | f′(1) = 4 |

[[Klick]]

> **Funktionen aus Eigenschaften aufstellen**
> Ein Polynom vom Grad n hat n + 1 Koeffizienten. Man braucht also n + 1 Bedingungen.
> Jede Angabe im Text wird zu **einer** Gleichung mit f, f′ oder f″.

**Kurz nachgedacht:** „Der Graph hat in H(2 | 5) einen Hochpunkt.“ Wie viele Gleichungen stecken in diesem Satz?

[[Klick]]

Zwei: f(2) = 5 (der Punkt liegt auf dem Graphen) und f′(2) = 0 (dort ist ein Extremum).

[[Grafik 1]]""", [g_hoch])

A(KC, ['m6-d-hochpunkt', 'm6-d-kruemmung', 'm8-an-mono-luecke'], praes=False)
T('Das Wichtigste auf einen Blick', """| Bedingung | Bedeutung für f |
| f′ > 0 | f steigt |
| f′ < 0 | f fällt |
| f′ = 0 mit Vorzeichen­wechsel | Extremstelle |
| f″ > 0 | linksgekrümmt |
| f″ < 0 | rechtsgekrümmt |
| f″ = 0 mit Vorzeichen­wechsel | Wendestelle |
| Graph geht durch den Punkt mit x = a und y = b | f(a) = b |
| Hoch- oder Tiefpunkt bei a | f′(a) = 0 |
| Wendepunkt bei a | f″(a) = 0 |

**Matura-Tipp:** Beim Graphen von f′ nicht nach Hoch- und Tiefpunkten suchen, sondern nach Nullstellen und Vorzeichen. Sie sagen, was f tut.""")

A(TK, ['m8-an-kontext-rutsche', 'm8-an-kd-tr-freibad', 'm8-an-kd-tr-medikament', 'm8-an-kd-tr-garage'])
A(MT, ['m8-an-max-2aus5', 'm8-an-vzw-luecke', 'm6-d-fstrich-graph', 'm8-an-bed-zuord', 'm8-an-stamm-graph', 'm8-an-param-extrem', 'm8-an-mt-sattel', 'm8-an-mt-t2-kosten'])
PFAD('kurvendiskussion', 'Kurvendiskussion',
     'Monotonie, Extremstellen, Krümmung und Wendestellen mit f′ und f″, Graphen von f und f′, Eigenschaften in Gleichungen übersetzen (AN 3). Etwa 45 Minuten.',
     ['m-d-graph-achsen', 'm8-an-hue-wende', 'm8-an-hue-fstrich-tab', 'm6-t2-rad', 'm8-an-pk-skatepark', 'm8-an-pk-kd-param'], v=8,
     neu='Fassung 8: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 7: Merkboxen übersichtlich (Titel, eine Aussage pro Zeile, Formeln in eigenen Zeilen, Tabellen), „Das Wichtigste“ als Tabelle, am Ende des Matura-Trainings eine schwere Typ-1-Aufgabe und eine Typ-2-Aufgabe auf Maturaniveau (die Nummern davor bleiben). Fassung 6: Zwei Trainingsaufgaben mit Kontext und eine Typ-2-Aufgabe dazu (Freibad, Medikament, Typ 2 Einfahrt in eine Tiefgarage), die Nummern davor bleiben. Fassung 5: Bilder wie in M6: Höhenprofil mit den Vorzeichenleisten von f′ und f″, Animation „Graph von f′ entsteht“ für x³ − 3x, Das Wichtigste als Tabelle, die aufs Handy passt. Fassung 4: Matura-Training mit zusätzlichen, trennschärferen Aufgaben, auch mit Parametern statt Zahlen. ' + NEU)

# ---------------------------------------------------------------- 12 Integral
g_vt = {'x': 't in s', 'y': 'v in m/s', 'xmin': 0, 'xmax': 6, 'ymin': 0, 'ymax': 12, 'xstep': 1, 'ystep': 2,
        'kurven': [{'name': 'v', 'f': '2*x', 'von': 0, 'bis': 5, 'fuell': {}}, {'p': [[5, 0], [5, 10]], 'farbe': '#1f4e9e', 'strich': '3 4'}],
        'marken': [{'x': 5, 'y': 10, 't': '(5 | 10)', 'pos': 'l'}, {'x': 3.4, 'y': 2.5, 't': 'Fläche = 25 m', 'pos': 'o', 'punkt': False}],
        'unter': 'v(t) = 2t. Die Fläche unter dem Graphen ist ein Dreieck: [[5 · 10 | 2]] = 25. Das Auto fährt in 5 s also 25 m.'}
T('Weg als Fläche', """Ein Auto fährt 10 s lang mit 20 m/s. **Wie weit kommt es?**

[[Klick]]

20 · 10 = 200 m. Das ist die Rechtecksfläche unter dem v-t-Graphen.

[[Klick]]

[[Grafik 1]]

Und wenn die Geschwindigkeit nicht konstant ist? Dann ist der Weg immer noch die **Fläche unter dem Graphen**, im Bild 25 m.

[[Klick]]

Ohne Dreiecksformel nähert man die Fläche mit schmalen Rechtecken an. Die Rechtecke der **Untersumme** U bleiben unter dem Graphen, die der **Obersumme** O ragen darüber hinaus. Je mehr Streifen, desto näher rücken U und O an 25 m.

[[Animation m8-streifen]]

> **Bestimmtes Integral**
> Untersumme und Obersumme nähern sich bei immer schmaleren Streifen demselben Wert. Dieser Grenzwert ist das bestimmte Integral ∫ₐᵇ f(x) dx.
> Integral einer Änderungsrate = Gesamtänderung im Intervall:
> | Rate | Integral |
> | Geschwindigkeit v(t) | Weg |
> | Zuflussrate | zugeflossene Menge |
> | Leistung | Energie |""", [g_vt])

g_stamm = {'x': 'x', 'y': 'y', 'xmin': 0, 'xmax': 3.5, 'ymin': 0, 'ymax': 12, 'xstep': 0.5, 'ystep': 2,
           'kurven': [{'name': 'f', 'f': 'x^2', 'von': 0, 'bis': 3.45, 'fuell': {'von': 0, 'bis': 3, 'farbe': '#1e8449', 'deck': 0.3}}],
           'unter': '∫₀³ x² dx = F(3) − F(0) = 9: So groß ist die grüne Fläche unter f(x) = x².'}
T('Stammfunktion und Hauptsatz', """Rückwärts gedacht: **Welche Funktion hat die Ableitung 3x²?**

[[Klick]]

x³, aber auch x³ + 5 oder x³ − 2. Die Zahl fällt beim Ableiten weg.

> **Stammfunktion und Hauptsatz**
> F ist eine Stammfunktion von f, wenn F′(x) = f(x). Alle Stammfunktionen unterscheiden sich nur um eine Zahl C.
> | f(x) | F(x) |
> | xⁿ (n ≠ −1) | [[xⁿ⁺¹ | n + 1]] |
> | k | k · x |
> | eˣ | eˣ |
> | sin(x) | −cos(x) |
> | cos(x) | sin(x) |
> Hauptsatz:
> ~ ∫ₐᵇ f(x) dx = F(b) − F(a)

**Probier es aus:** ∫₀³ x² dx = ?

[[Klick]]

F(x) = [[x³ | 3]], also [[3³ | 3]] − [[0³ | 3]] = 9

**Mit Technologie:** Integral(x^2, 0, 3) liefert 9, Integral(x^2) eine Stammfunktion.

[[Klick]]

**Warum liefert eine Stammfunktion die Fläche?** Die Fläche A(x) von 0 bis x wächst umso schneller, je höher der Graph von f ist: A′(x) = f(x). Die Flächenfunktion A ist also selbst eine Stammfunktion von f.

[[Animation flaechenfkt-x2]]""")

g_fl = {'x': 'x', 'y': 'f(x)', 'xmin': -0.5, 'xmax': 2.5, 'ymin': -1.5, 'ymax': 3.5, 'xstep': 0.5, 'ystep': 0.5,
        'kurven': [{'name': 'f', 'f': 'x^2-1', 'von': -0.3, 'bis': 2.12, 'fuell': [{'von': 0, 'bis': 1, 'farbe': '#c0392b', 'deck': 0.3}, {'von': 1, 'bis': 2, 'farbe': '#1e8449', 'deck': 0.3}]}, {'p': [[2, 0], [2, 3]], 'farbe': '#888', 'strich': '3 4'}],
        'marken': [{'x': 1, 'y': 0, 't': 'Nullstelle 1', 'pos': 'ur'}, {'x': 0.15, 'y': -1.3, 't': 'zählt negativ', 'pos': 'r', 'punkt': False}, {'x': 1.7, 'y': 0.6, 't': 'zählt positiv', 'pos': 'l', 'punkt': False}],
        'unter': 'f(x) = x² − 1 im Intervall [0; 2]. Das Integral ist −[[2 | 3]] + [[4 | 3]] = [[2 | 3]], die Fläche ist [[2 | 3]] + [[4 | 3]] = 2.'}
T('Integral und Fläche', """[[Grafik 1]]

Behauptung: Das Integral ist immer die Fläche unter dem Graphen. **Stimmt das?**

[[Klick]]

Nein. Flächen **unter** der x-Achse zählen im Integral **negativ**. Hier: ∫₀² (x² − 1) dx = [[2 | 3]], aber die Fläche ist 2.

> **Integral und Fläche**
> Flächen unter der x-Achse zählen im Integral negativ.
> Fläche zwischen Graph und x-Achse: an den Nullstellen teilen, jedes Teilintegral berechnen, die Beträge addieren.
> Fläche zwischen zwei Graphen: Schnittstellen berechnen, dann
> ~ A = ∫ₐᵇ (oben − unten) dx""", [g_fl])

rects = [{'p': [[a, 0], [a, 0.5 * a * a + 1], [a + 0.5, 0.5 * a * a + 1], [a + 0.5, 0]], 'farbe': '#d35400', 'strich': ''} for a in [k * 0.5 for k in range(8)]]
g_riemann = {'x': 'x', 'y': 'f(x)', 'xmin': 0, 'xmax': 4.5, 'ymin': 0, 'ymax': 10, 'xstep': 0.5, 'ystep': 1,
             'kurven': [{'name': 'f', 'f': '0.5*x^2+1', 'von': 0, 'bis': 4.2, 'fuell': {'von': 0, 'bis': 4, 'deck': 0.15}}] + rects,
             'unter': 'Die Fläche wird durch Rechtecke angenähert. Je schmaler sie sind, desto genauer. Der Grenzwert ist das Integral.'}
A(KC, ['m8-an-int-summe', 'm-i-stamm', 'm-i-flaeche-graph'], praes=False)
T('Das Wichtigste auf einen Blick', """[[Grafik 1]]

| Thema | Das Wichtigste |
| Stammfunktion | F′ = f |
| zu f(x) = xⁿ | F(x) = [[xⁿ⁺¹ | n + 1]] + C |
| Hauptsatz | ∫ₐᵇ f(x) dx = F(b) − F(a) |
| Integral einer Rate | Gesamtänderung, z. B. Weg, Menge, Energie |
| unter der x-Achse | Integral negativ |
| Fläche | an den Nullstellen teilen, Beträge addieren |
| Mittelwert von f in [a; b] | [[1 | b − a]] · ∫ₐᵇ f(x) dx |

**Matura-Tipp:** Einheiten helfen beim Deuten: Liter pro Minute mal Minuten ergibt Liter. Das Integral der Rate ist also eine Menge.""", [g_riemann])

A(TK, ['m8-an-kontext-gondel', 'm8-an-int-tr-zufluss', 'm8-an-int-tr-lift', 'm8-an-int-tr-kanal'])
A(MT, ['m8-an-stamm-bed', 'm8-an-int-regeln', 'm8-an-int-teile', 'm8-an-int-flaeche', 'm8-an-int-deuten', 'm8-an-int-param', 'm8-an-mt-int-2aus5', 'm8-an-mt-t2-solar'])
PFAD('integral', 'Integral',
     'Integral als Fläche und als Gesamtänderung, Stammfunktionen, Hauptsatz, Flächen unter und zwischen Graphen (AN 4). Etwa 45 Minuten.',
     ['m8-an-hue-int-berechnen', 'm8-an-hue-int-weg', 'm8-an-hue-stamm-zuord', 'm8-an-pk-int-deuten', 'm8-an-hue-int-t2', 'm8-an-pk-silo', 'm8-an-pk-int-param'], v=8,
     neu='Fassung 8: Merkboxen übersichtlich (Titel, eine Aussage pro Zeile, Formeln in eigenen Zeilen, Tabellen), „Das Wichtigste“ als Tabelle, am Ende des Matura-Trainings eine schwere Typ-1-Aufgabe und eine Typ-2-Aufgabe auf Maturaniveau (die Nummern davor bleiben). Fassung 7: Zwei Trainingsaufgaben mit Kontext und eine Typ-2-Aufgabe dazu (Zufluss, Lift, Typ 2 Querschnitt eines Kanals), die Nummern davor bleiben. Fassung 6: Animationen wie in M7: Untersumme und Obersumme beim Auto, Flächenfunktion für x² (A′ = f). Fassung 5: Technologie-Befehle (GeoGebra) bei den Beispielen. Fassung 4: Matura-Training mit zusätzlichen, trennschärferen Aufgaben, auch mit Parametern statt Zahlen. ' + NEU)

# ---------------------------------------------------------------- 13 Beschreibende Statistik
# Johannes 27.12., 21:44: Beschreibende Statistik und diskrete Wahrscheinlichkeitsrechnung in M8 trennen.
# Bilder und Animationen aus den M5-Statistik-Lernpfaden (umfrage-diagramme, histogramm, taeuschung, boxvergleich, zweistreuung).
T('Häufigkeiten und Diagramme', """20 Studierende wurden gefragt, wie sie zur Schule kommen: Bus 7, Auto 5, Rad 4, Zug 3, zu Fuß 1. **Wie groß ist der Anteil der Busfahrer:innen, und wie groß wird ihr Sektor im Kreisdiagramm?**

[[Klick]]

[[Bild umfrage-diagramme]]

~ h = [[7 | 20]] = 0,35 = 35 %
~ Winkel = 0,35 · 360° = 126°

[[Klick]]

Bei Messwerten wie Anfahrtszeiten fasst man **Klassen** zusammen, z. B. [10; 20[ (von 10 bis unter 20 Minuten). Sind die Klassen verschieden breit, ist im **Histogramm** die **Fläche** jeder Säule die Häufigkeit:

| Klasse | H | Höhe = H : Breite |
| [0; 10[ | 2 | [[+]] 0,2 |
| [10; 20[ | 5 | [[+]] 0,5 |
| [20; 30[ | 7 | [[+]] 0,7 |
| [30; 40[ | 3 | [[+]] 0,3 |
| [40; 60[ | 3 | [[+]] 0,15 |
| Summe | 20 | |

[[Klick]]

[[Animation histogramm]]

> **Häufigkeiten und Diagramme**
> | Begriff | Bedeutung |
> | absolute Häufigkeit H | Anzahl der Werte mit dieser Ausprägung |
> | relative Häufigkeit h | Anteil an allen n Werten |
> ~ h = [[H | n]]
> Im Kreisdiagramm ist der Winkel des Sektors h · 360°.
> Im Histogramm ist die Fläche der Säule die Häufigkeit der Klasse:
> ~ Höhe = [[H | Klassenbreite]]

**Kurz nachgedacht:** Eine Schule wirbt: „Die Zufriedenheit ist von 82 % auf 86 % gestiegen.“ Im Werbe-Diagramm ist die Säule für 2026 dreimal so hoch wie die für 2025. Ist die Zufriedenheit stark gestiegen?

[[Klick]]

[[Bild taeuschung]]

Nein. Die Achse beginnt erst bei 80 %, darum wirkt der Unterschied riesig. Der Anteil ist nur um 4 Prozentpunkte gestiegen, das sind relativ [[4 | 82]] ≈ 4,9 % mehr.""")

T('Mittelwert, Median und Modus', """5 Personen verdienen 2 000 €, 2 100 €, 2 200 €, 2 300 € und 12 000 €. **Was ist ein „typisches“ Einkommen?**

[[Klick]]

Die Summe ist 20 600 €.
~ x̄ = [[20 600 | 5]] = 4 120 €

Median: der mittlere Wert der geordneten Liste, also 2 200 €.

Der Median beschreibt die Gruppe hier besser: 4 von 5 Personen verdienen viel weniger als 4 120 €. Der Ausreißer 12 000 € zieht das arithmetische Mittel nach oben, den Median nicht.

[[Klick]]

**Mit Häufigkeiten:** Notenspiegel einer Schularbeit mit 20 Studierenden. **Berechne Mittelwert, Median und Modus.**

| Note | Anzahl | [[+]] Note · Anzahl |
| 1 | 3 | 3 |
| 2 | 5 | 10 |
| 3 | 8 | 24 |
| 4 | 3 | 12 |
| 5 | 1 | 5 |
| Summe | 20 | 54 |

[[Klick]]

~ x̄ = [[54 | 20]] = 2,7

Median: Bei 20 Noten liegen der 10. und der 11. Wert in der Mitte. Die Plätze 1 bis 3 haben die Note 1, 4 bis 8 die Note 2, 9 bis 16 die Note 3. Beide mittleren Werte sind 3, der Median ist 3.

Modus: Die Note 3 kommt am häufigsten vor (8-mal).

> **Mittelwert, Median und Modus**
> | Kennzahl | so bestimmt man sie |
> | arithmetisches Mittel x̄ | Summe aller Werte durch ihre Anzahl n |
> | Median | mittlerer Wert der geordneten Liste, bei gerader Anzahl das Mittel der beiden mittleren |
> | Modus | häufigster Wert |
> ~ x̄ = [[x₁ + x₂ + … + xₙ | n]]
> ~ Summe aller Werte = n · x̄
> Ein Ausreißer verändert das arithmetische Mittel stark, den Median kaum.

**Kurz nachgedacht:** Zu den 5 Personen mit 2 000 €, 2 100 €, 2 200 €, 2 300 € und 12 000 € kommt eine sechste mit 2 600 €. Wie ändern sich Mittelwert und Median?

[[Klick]]

~ x̄ = [[20 600 + 2 600 | 6]]
~ = [[23 200 | 6]] ≈ 3 866,67 €

Der Median ist jetzt das Mittel der beiden mittleren Werte 2 200 € und 2 300 €, also 2 250 €.""")

T('Quartile und Boxplot', """Die Boxplots zeigen die Anfahrtszeiten von 20 Studierenden im Herbst (5 | 15 | 24,5 | 31 | 55) und im Winter (10 | 20 | 30 | 40 | 70), jeweils Min | q₁ | Median | q₃ | Max in Minuten.

[[Bild boxvergleich]]

Behauptung: **Im Winter brauchen alle länger als im Herbst.** Stimmt das?

[[Klick]]

Das kann man aus den Boxplots nicht ablesen. Ein Boxplot zeigt keine einzelnen Personen, nur Anteile:

| | [[+]] Herbst | [[++]] Winter |
| Median | 24,5 min | 30 min |
| Quartils­abstand | 31 − 15 = 16 min | 40 − 20 = 20 min |
| Spannweite | 55 − 5 = 50 min | 70 − 10 = 60 min |

[[Klick]]

Im Winter braucht mindestens die Hälfte 30 Minuten oder länger. Im Herbst braucht mindestens die Hälfte höchstens 24,5 Minuten. Die Fahrzeiten sind im Winter also eher länger und streuen stärker, aber einzelne Personen können im Winter schneller sein.

> **Quartile und Boxplot**
> | Kennzahl | Bedeutung |
> | q₁ (1. Quartil) | mindestens 25 % der Werte sind ≤ q₁ |
> | Median | mindestens 50 % der Werte sind ≤ Median, mindestens 50 % sind ≥ Median |
> | q₃ (3. Quartil) | mindestens 75 % der Werte sind ≤ q₃ |
> q₁ ist der Median der unteren Hälfte, q₃ der Median der oberen Hälfte (bei ungerader Anzahl ohne den Median).
> Der Boxplot zeigt Min, q₁, Median, q₃ und Max. In der Box liegt die mittlere Hälfte der Werte.
> ~ Spannweite = Max − Min
> ~ Quartilsabstand = q₃ − q₁""")

T('Streuung: Standardabweichung', """Max fährt mit dem Bus, Sara mit dem Auto. Ihre Fahrzeiten an fünf Tagen in Minuten: Max 23, 17, 21, 19, 20 und Sara 32, 8, 24, 16, 20. Beide haben das Mittel x̄ = 20 min. **Wessen Fahrzeit ist verlässlicher?**

[[Bild zweistreuung]]

[[Klick]]

Max weicht um 3, −3, 1, −1 und 0 Minuten vom Mittel ab:
~ s² = [[3² + (−3)² + 1² + (−1)² + 0² | 5]]
~ = [[20 | 5]] = 4
~ s = √4 = 2 min

Sara weicht um 12, −12, 4, −4 und 0 Minuten ab:
~ s² = [[12² + (−12)² + 4² + (−4)² + 0² | 5]]
~ = [[320 | 5]] = 64
~ s = √64 = 8 min

Saras Fahrzeiten streuen viermal so stark. Die Fahrzeit von Max ist verlässlicher.

**Mit Technologie:** In GeoGebra liefert Standardabweichung({32, 8, 24, 16, 20}) den Wert 8 (englisch SD). Beim TI-Nspire: Statistik mit einer Variablen, der Wert σx.

> **Varianz und Standardabweichung**
> Die empirische Varianz s² ist das Mittel der quadrierten Abweichungen vom arithmetischen Mittel x̄:
> ~ s² = [[(x₁ − x̄)² + … + (xₙ − x̄)² | n]]
> Die Standardabweichung s ist die Wurzel daraus und hat dieselbe Einheit wie die Werte:
> ~ s = √(s²)
> Je größer s ist, desto stärker streuen die Werte um x̄.

**Kurz nachgedacht:** Wegen einer Baustelle braucht Sara jeden Tag 5 Minuten länger. Was passiert mit x̄ und s?

[[Klick]]

x̄ = 25 min, s bleibt 8 min: Alle Werte verschieben sich gleich, die Abstände zum Mittel bleiben gleich.

> **Alle Werte verändern**
> | alle Werte | Mittel x̄ | Standard­abweichung s |
> | plus c | x̄ + c | bleibt gleich |
> | mal c (c > 0) | x̄ · c | s · c |""")

A(KC, ['m8-ws-mittel-median', 'm-stat-median', 'm8-ws-kc-streuung'], praes=False)
T('Das Wichtigste auf einen Blick', """| Kennzahl | Bedeutung |
| relative Häufigkeit | h = [[H | n]], Winkel im Kreisdiagramm h · 360° |
| Histogramm | Fläche der Säule = Häufigkeit der Klasse |
| arithmetisches Mittel | x̄ = [[Summe der Werte | n]], empfindlich für Ausreißer |
| Median | Mitte der geordneten Liste, unempfindlich für Ausreißer |
| Modus | häufigster Wert |
| q₁ und q₃ | mindestens 25 % bzw. 75 % der Werte sind kleiner oder gleich |
| Boxplot | Min, q₁, Median, q₃, Max; die Box enthält die mittlere Hälfte |
| Spannweite | Max − Min |
| Quartils­abstand | q₃ − q₁ |
| Standard­abweichung | s = √(s²), s² = Mittel der quadrierten Abweichungen von x̄ |
| alle Werte plus c | x̄ + c, s bleibt gleich |
| alle Werte mal c | x̄ · c, s · c |

**Matura-Tipp:** Ein Boxplot zeigt Anteile, keine einzelnen Werte. Richtig ist „mindestens 25 % brauchen höchstens 15 Minuten“, nicht „genau 5 Personen brauchen 15 Minuten“.""")

A(TK, ['m8-ws-tr-verspaetung', 'm8-ws-tr-noten', 'm8-ws-tr-lauf'])
A(MT, ['m8-ws-kennzahl', 'm8-ws-boxplot', 'm8-ws-mt-boxvergleich', 'm8-ws-mt-mittel-neu', 'm8-ws-mt-t2-akkus'])
PFAD('statistik', 'Beschreibende Statistik',
     'Häufigkeiten und Diagramme, Histogramm, Mittelwert, Median, Modus, Quartile und Boxplot, Standardabweichung (WS 1.1 bis 1.4). Etwa 45 Minuten.',
     ['m8-ws-hue-boxplot-luecke', 'm8-ws-pk-histo', 'm8-ws-pk-fehlend', 'm8-ws-pk-streuung', 'm8-ws-pk-t2-kurse', 'm8-ws-pk-t2-param'], v=9,
     neu='Fassung 9: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 8: Nur noch beschreibende Statistik, die Wahrscheinlichkeitsrechnung hat jetzt einen eigenen Lernpfad „Wahrscheinlichkeit und Binomialverteilung“. Neue Folien zu Diagrammen und Histogramm, Quartilen und Boxplot sowie zur Standardabweichung, übersichtliche Merkboxen, am Ende Aufgaben auf Maturaniveau mit einer Typ-2-Aufgabe. ' +
     'Fassung 7: Zwei Trainingsaufgaben mit Kontext und eine Typ-2-Aufgabe dazu. Fassung 6: Simulation wie in M6. Fassung 5: Technologie-Befehle (GeoGebra) bei den Beispielen. Fassung 4: Matura-Training mit zusätzlichen, trennschärferen Aufgaben. ' + NEU,
     pkv=3, pkneu='Fassung 3: Nur noch beschreibende Statistik (Histogramm, Mittelwert, Boxplot, Standardabweichung), mit zwei Typ-2-Aufgaben. Die Aufgaben zur Wahrscheinlichkeitsrechnung stehen jetzt im Paket „Übung: Wahrscheinlichkeit und Binomialverteilung“.')

# ---------------------------------------------------------------- 14 Wahrscheinlichkeit und Binomialverteilung
T('Wahrscheinlichkeiten berechnen', """Zwei Würfe mit einem Würfel. **Wie wahrscheinlich ist ein Sechser-Pasch? Und wie wahrscheinlich ist mindestens ein Sechser?**

[[Klick]]

[[Bild baum]]

Sechser-Pasch: Pfad Sechser, Sechser.
~ P(6, 6) = [[1 | 6]] · [[1 | 6]] = [[1 | 36]] ≈ 2,8 %

E sei „mindestens ein Sechser“. Das Gegenereignis ist „kein Sechser“, der Pfad kein Sechser, kein Sechser.
~ P(E) = 1 − [[5 | 6]] · [[5 | 6]]
~ = 1 − [[25 | 36]] = [[11 | 36]] ≈ 30,6 %

> **Wahrscheinlichkeiten berechnen**
> Laplace, wenn alle Ausgänge gleich wahrscheinlich sind:
> ~ P(E) = [[günstige Ausgänge | mögliche Ausgänge]]
> **Multiplikationsregel:** Entlang eines Pfades werden die Wahrscheinlichkeiten multipliziert.
> **Additionsregel:** Die Wahrscheinlichkeiten mehrerer Pfade werden addiert.
> Ohne Zurücklegen ändern sich die Wahrscheinlichkeiten von Stufe zu Stufe.
> **Gegenereignis:**
> ~ P(mindestens einmal) = 1 − P(keinmal)""")

T('Zufallsvariable und Erwartungswert', """[[Bild m8-rad-fair]]

Ein Glücksrad hat 10 gleich große Felder: 1 Feld zahlt 10 € aus, 2 Felder zahlen 5 € aus, 7 Felder zahlen nichts. Ein Spiel kostet 2 € Einsatz. **Lohnt sich das Spiel auf lange Sicht?**

[[Klick]]

Die Zufallsvariable X ist die Auszahlung in €. Ihre Wahrscheinlichkeitsfunktion:

| k | 0 | 5 | 10 | Σ |
| P(X = k) | 0,7 | 0,2 | 0,1 | 1 |

Σ (großes griechisches Sigma) steht für die Summe. Sie muss immer 1 sein.

~ E(X) = 0 · 0,7 + 5 · 0,2 + 10 · 0,1
~ = 0 + 1 + 1 = 2 €

Auf lange Sicht bekommt man pro Spiel durchschnittlich 2 € zurück, genau den Einsatz. Das Spiel ist **fair**: Man gewinnt und verliert auf Dauer nichts.

[[Klick]]

Wie stark schwankt die Auszahlung um 2 €? Das misst die Standardabweichung σ („sigma“). Die quadrierten Abweichungen von 2 € sind (0 − 2)² = 4, (5 − 2)² = 9 und (10 − 2)² = 64. Gewichtet mit den Wahrscheinlichkeiten ergibt das die Varianz V(X):
~ V(X) = 4 · 0,7 + 9 · 0,2 + 64 · 0,1
~ = 2,8 + 1,8 + 6,4 = 11
~ σ = √11 ≈ 3,32 €

> **Zufallsvariable, Erwartungswert und Standardabweichung**
> Eine Zufallsvariable X ordnet jedem Ausgang eine Zahl zu. Ihre Wahrscheinlichkeitsfunktion schreibt man als Tabelle k | P(X = k), die Summe ist 1.
> Erwartungswert μ = E(X):
> ~ E(X) = k₁ · P(X = k₁) + k₂ · P(X = k₂) + …
> Auf lange Sicht pendelt sich der Durchschnitt der Werte von X bei μ ein.
> Varianz und Standardabweichung:
> ~ V(X) = (k₁ − μ)² · P(X = k₁) + (k₂ − μ)² · P(X = k₂) + …
> ~ σ = √V(X)
> Ein Spiel ist fair, wenn der erwartete Reingewinn 0 ist, also E(Auszahlung) = Einsatz.""")

g_bin = {'x': 'k (richtig geraten)', 'y': 'P(X = k)', 'xmin': -0.5, 'xmax': 8.5, 'ymin': 0, 'ymax': 0.3, 'xstep': 1, 'ystep': 0.05, 'xticks': [0, 1, 2, 3, 4, 5, 6, 7, 8],
         'kurven': [{'stab': True, 'p': [[0, 0.056], [1, 0.188], [2, 0.282], [3, 0.25], [4, 0.146], [5, 0.058], [6, 0.016], [7, 0.003], [8, 0.0004]]}],
         'unter': 'X ~ B(10; 0,25): 10 Fragen mit je 4 Antworten, alles geraten. E(X) = 10 · 0,25 = 2,5.'}
T('Binomialverteilung', """Jemand rät bei einem Test mit 10 Fragen und je 4 Antworten alles. **Wie viele Treffer sind zu erwarten, und wie wahrscheinlich sind genau 2 Treffer?**

[[Klick]]

[[Grafik 1]]

X = Anzahl der Treffer, n = 10, p = 0,25.
~ E(X) = n · p = 10 · 0,25 = 2,5
~ P(X = 2) = [[10 über 2]] · 0,25² · 0,75⁸ ≈ 0,282

[[10 über 2]] = 45 ist die Anzahl der Möglichkeiten, welche 2 der 10 Fragen die Treffer sind.

**Mit Technologie:** BinomialVerteilung(10, 0.25, 2, false) liefert P(X = 2) ≈ 0,282. Mit true statt false erhält man P(X ≤ 2) ≈ 0,526 (englisch BinomialDist). Beim TI-Nspire: binomPdf(10, 0.25, 2) bzw. binomCdf(10, 0.25, 0, 2).

> **Binomialverteilung**
> X zählt die Erfolge bei n gleichen, unabhängigen Versuchen mit nur zwei Ausgängen (Erfolg oder Misserfolg) und gleicher Erfolgswahrscheinlichkeit p.
> ~ P(X = k) = [[n über k]] · pᵏ · (1 − p)ⁿ⁻ᵏ
> ~ E(X) = n · p
> ~ σ = √(n · p · (1 − p))
> | gesucht | so rechnet man |
> | höchstens 2 | P(X ≤ 2) = P(X = 0) + P(X = 1) + P(X = 2) |
> | mindestens 1 | P(X ≥ 1) = 1 − P(X = 0) |

[[Klick]]

**Probier es aus:** Simuliere viele Tests mit je 10 geratenen Fragen. Bei vielen Tests liegen die relativen Häufigkeiten (blaue Säulen) meist nahe bei den Wahrscheinlichkeiten P(X = k) (schwarze Striche).

[[Animation m8-raten]]""", [g_bin])

A(KC, ['m8-ws-gegen', 'm8-ws-kc-erw'], praes=False)
T('Das Wichtigste auf einen Blick', """| Gesucht | So geht es |
| Laplace | P(E) = [[günstige Ausgänge | mögliche Ausgänge]] |
| Pfad im Baum | Wahrscheinlichkeiten multiplizieren |
| mehrere Pfade | Pfad­wahrscheinlich­keiten addieren |
| mindestens einmal | 1 − P(keinmal) |
| Erwartungs­wert | E(X) = k₁ · P(X = k₁) + k₂ · P(X = k₂) + … |
| Standard­abweichung | σ = √V(X), V(X) = (k₁ − μ)² · P(X = k₁) + … |
| faires Spiel | E(Auszahlung) = Einsatz |
| binomial­verteilt | n unabhängige Versuche, gleiches p, Erfolg oder Misserfolg |
| P(X = k) | [[n über k]] · pᵏ · (1 − p)ⁿ⁻ᵏ |
| E(X) und σ | E(X) = n · p, σ = √(n · p · (1 − p)) |

**Matura-Tipp:** Bei Termen wie [[10 über 3]] · 0,25³ · 0,75⁷ fragen: Was ist n, was ist p, wie viele Erfolge (k) stehen in der Hochzahl?""")

A(TK, ['m8-ws-kontext-heuschnupfen', 'm8-ws-tr-ampeln', 'm8-ws-tr-flug'])
A(MT, ['m6-b-modell', 'm6-b-term', 'm8-ws-binom-erw', 'm8-ws-binom-param', 'm8-ws-mt-fair-param', 'm8-ws-mt-t2-kontrolle'])
PFAD('wahrscheinlichkeit', 'Wahrscheinlichkeit und Binomialverteilung',
     'Laplace, Baumdiagramm, Gegenereignis, Zufallsvariable, Erwartungswert und Standardabweichung, Binomialverteilung (WS 2, WS 3.1 bis 3.3). Etwa 45 Minuten.',
     ['m8-ws-baum', 'm8-ws-hue-laplace', 'm6-b-hoechstens', 'm6-t2-raten', 'm8-ws-pk-wuerfel', 'm8-ws-pk-mindestens'], v=2,
     neu='Fassung 2: Begriffe wie in M6: Wahrscheinlichkeitsfunktion, Reingewinn, Bedeutung des Erwartungswerts. Neu seit 27.12.2026: eigener Lernpfad zur Wahrscheinlichkeitsrechnung, getrennt von der beschreibenden Statistik. Mit Zufallsvariable und Erwartungswert, am Ende Aufgaben auf Maturaniveau mit einer Typ-2-Aufgabe.',
     pkv=1, pkneu='Neu: eigenes Paket zur Wahrscheinlichkeitsrechnung (früher Teil von „Übung: Statistik, Wahrscheinlichkeit und Binomialverteilung“).')

# ---------------------------------------------------------------- 15 Normalverteilung (neu ab Mai 2027)
g_nv = {'x': 'Füllmenge in g', 'y': 'Dichte', 'xmin': 486, 'xmax': 514, 'ymin': 0, 'ymax': 0.11, 'xstep': 4, 'ystep': 0.02,
        'kurven': [{'name': 'f', 'f': 'normD(500,4,x)', 'at': 120, 'fuell': {'von': 496, 'bis': 504, 'deck': 0.25}}, {'p': [[496, 0], [496, 0.0605]], 'farbe': '#888', 'strich': '3 4'}, {'p': [[504, 0], [504, 0.0605]], 'farbe': '#888', 'strich': '3 4'}],
        'marken': [{'x': 500, 'y': 0.0997, 't': 'μ = 500', 'pos': 'o'}, {'x': 496, 'y': 0.0605, 't': 'μ − σ', 'pos': 'l'}, {'x': 504, 'y': 0.0605, 't': 'μ + σ', 'pos': 'r'}],
        'unter': 'Füllmenge mit μ = 500 g und σ = 4 g. Die Wendestellen liegen bei μ ± σ. Die gefärbte Fläche ist P(496 ≤ X ≤ 504) ≈ 68,3 %.'}
T('Die Normalverteilung', """Auf einer Packung steht 500 g. **Ist wirklich genau 500 g drin?**

[[Klick]]

[[Grafik 1]]

Fast nie. Die Füllmengen streuen um 500 g. Werte nahe 500 g sind häufig, große Abweichungen selten. Das beschreibt die **Normalverteilung**.

> **Normalverteilung**
> X ist normalverteilt mit Erwartungswert μ und Standardabweichung σ.
> Der Graph der Dichtefunktion ist eine Glockenkurve: symmetrisch um μ, Maximum bei μ, Wendestellen bei μ ± σ.
> Wahrscheinlichkeit = Fläche unter der Glockenkurve. Die Gesamtfläche ist 1.
> ~ P(X = a) = 0
> ~ P(X ≤ μ) = 0,5""", [g_nv])

g_nv2 = {'x': 'x', 'y': 'Dichte', 'xmin': 480, 'xmax': 530, 'ymin': 0, 'ymax': 0.11, 'xstep': 5, 'ystep': 0.02,
         'kurven': [{'name': 'μ = 500, σ = 4', 'f': 'normD(500,4,x)', 'at': 75}, {'name': 'μ = 510, σ = 4', 'f': 'normD(510,4,x)', 'at': 130}, {'name': 'μ = 500, σ = 8', 'f': 'normD(500,8,x)', 'at': 20}],
         'unter': 'Größeres μ: nach rechts verschoben. Größeres σ: breiter und flacher, die Fläche bleibt 1.'}
T('μ, σ und die σ-Regeln', """[[Grafik 1]]

Drei Glockenkurven. **Was haben μ und σ mit ihrer Lage und Form zu tun?**

[[Klick]]

Ein größeres μ verschiebt die Glocke nach rechts. Ein größeres σ macht sie breiter und flacher, denn die Fläche bleibt immer 1.

**Probier es aus:** Verschiebe μ und verändere σ.

[[Animation nv8-glocke]]

[[Klick]]

Wie viel Fläche in der Nähe von μ liegt, ist bei jeder Normalverteilung gleich:

Bei μ = 500 g und σ = 4 g liegen etwa 68,3 % der Packungen zwischen 496 g und 504 g, 95,4 % zwischen 492 g und 508 g und 99,7 % zwischen 488 g und 512 g.

> **σ-Regeln**
> | Bereich | Wahrscheinlichkeit |
> | μ ± σ | ≈ 68,3 % |
> | μ ± 2σ | ≈ 95,4 % |
> | μ ± 3σ | ≈ 99,7 % |""", [g_nv2])

g_nv3 = {'x': 'Füllmenge in g', 'y': 'Dichte', 'xmin': 486, 'xmax': 514, 'ymin': 0, 'ymax': 0.11, 'xstep': 2, 'ystep': 0.02,
         'kurven': [{'name': 'f', 'f': 'normD(500,4,x)', 'at': 140, 'fuell': {'von': 486, 'bis': 498, 'farbe': '#c0392b', 'deck': 0.3}}],
         'marken': [{'x': 498, 'y': 0, 't': '498', 'pos': 'o'}, {'x': 493, 'y': 0.012, 't': 'P(X < 498) ≈ 0,309', 'pos': 'ol', 'punkt': False}],
         'unter': 'Gesucht ist die Fläche links von 498 g. Technologie liefert P(X < 498) ≈ 0,309.'}
T('Rechnen mit Technologie', """**Wie wahrscheinlich enthält eine Packung weniger als 498 g?** (μ = 500 g, σ = 4 g)

[[Klick]]

[[Grafik 1]]

**Mit Technologie:** P(X < 498) ≈ 0,309, also etwa 31 %. In GeoGebra: Normal(500, 4, 498, true) oder der Wahrscheinlichkeitsrechner. Quantile: InversNormal(500, 4, 0.95) ≈ 506,58.

Das symmetrische Intervall mit 90 % reicht hier von 493,42 g bis 506,58 g.

> **Rechnen mit der Normalverteilung**
> | gesucht | so geht es |
> | P(X ≤ a) | Fläche links von a |
> | P(X ≥ a) | 1 − P(X ≤ a) |
> | P(a ≤ X ≤ b) | P(X ≤ b) − P(X ≤ a) |
> **Quantil:** gesucht ist x mit P(X ≤ x) = q, z. B. für „die größten 10 %“ q = 0,9.
> **Symmetrisches Intervall** mit 90 %: Links und rechts bleiben je 5 %. Die Grenzen sind μ ± 1,645 · σ.

[[Klick]]

**Probier es aus:** Wähle die Fläche links von a, rechts von a oder zwischen a und b und verschiebe die Grenzen.

[[Animation nv8-rechner]]""", [g_nv3])

g_bands = {'x': '', 'y': 'Dichte', 'xmin': 486, 'xmax': 514, 'ymin': 0, 'ymax': 0.11, 'xstep': 4, 'ystep': 0.02,
           'xticks': [488, 492, 496, 500, 504, 508, 512], 'xlab': ['μ − 3σ', 'μ − 2σ', 'μ − σ', 'μ', 'μ + σ', 'μ + 2σ', 'μ + 3σ'],
           'kurven': [{'f': 'normD(500,4,x)', 'fuell': [{'von': 488, 'bis': 512, 'deck': 0.12}, {'von': 492, 'bis': 508, 'deck': 0.16}, {'von': 496, 'bis': 504, 'deck': 0.22}]}],
           'unter': 'Dunkel: μ ± σ (68,3 %). Bis zum mittleren Ton: μ ± 2σ (95,4 %). Ganz: μ ± 3σ (99,7 %).'}
A(KC, ['m8-ws-nv-kurve', 'm8-ws-nv-symm', 'm8-ws-nv-sigma'], praes=False)
T('Das Wichtigste auf einen Blick', """[[Grafik 1]]

| Thema | Das Wichtigste |
| Glockenkurve | symmetrisch um μ, Wendestellen μ ± σ, Fläche 1 |
| Wahrscheinlichkeit | Fläche unter der Kurve; P(X = a) = 0, P(X ≤ μ) = 0,5 |
| μ ± σ | ≈ 68,3 % |
| μ ± 2σ | ≈ 95,4 % |
| μ ± 3σ | ≈ 99,7 % |
| Technologie | P(X ≤ a), 1 − P(X ≤ a), Quantile |

**Matura-Tipp:** Neu ab der Matura 2027. Zeichne bei jeder Aufgabe kurz die Glocke und schraffiere die gesuchte Fläche. Dann siehst du, ob links, rechts oder dazwischen gefragt ist.""", [g_bands])

A(TK, ['m8-ws-kontext-led', 'm8-ws-nv-tr-zug', 'm8-ws-nv-tr-becher', 'm8-ws-nv-tr-aepfel'])
A(MT, ['m8-ws-nv-param-zuord', 'm8-ws-nv-ablesen', 'm8-ws-nv-regeln', 'm8-ws-nv-2aus5', 'm8-ws-nv-technik', 'm8-ws-mt-nv-sigma', 'm8-ws-mt-t2-eier'])
PFAD('normalverteilung', 'Normalverteilung',
     'Neu ab der Matura 2027: Dichtefunktion, Bedeutung von μ und σ, σ-Regeln, Wahrscheinlichkeiten und Quantile mit Technologie (WS 3.4, WS 3.5). Etwa 45 Minuten.',
     ['m-nv-sigma', 'm8-ws-hue-nv-intervall', 'm8-ws-hue-nv-graph', 'm8-ws-hue-nv-luecke', 'm8-ws-hue-nv-t2', 'm8-ws-pk-broetchen', 'm8-ws-pk-nv-param'], v=8,
     neu='Fassung 8: Merkboxen übersichtlich (Titel, eine Aussage pro Zeile, Formeln in eigenen Zeilen, Tabellen), „Das Wichtigste“ als Tabelle, am Ende des Matura-Trainings eine schwere Typ-1-Aufgabe und eine Typ-2-Aufgabe auf Maturaniveau (die Nummern davor bleiben). Fassung 7: Zwei Trainingsaufgaben mit Kontext und eine Typ-2-Aufgabe dazu (Fahrzeit eines Zuges, Kaffeebecher, Typ 2 Äpfel sortieren), die Nummern davor bleiben. Fassung 6: Animationen wie in M7: Glockenkurve mit Reglern für μ und σ, Flächenrechner links, rechts und zwischen. Fassung 5: Tabelle der σ-Regeln passt aufs Handy. Fassung 4: Technologie-Befehle (GeoGebra) bei den Beispielen. ' + NEU)
