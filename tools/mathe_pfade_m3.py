"""Lernpfade für Mathematik M3 (Quadratische Gleichungen, Lineare Funktionen: k und d, Lineare Modelle). Wird von tools/mathe_pfade_gen.py importiert.

Auftrag von Johannes (26.12.2026, 18:34): „jetzt gehe zu M3. Da mache mir quadratische Gleichung (zuerst ohne Funktionen).
Verwende mein Skriptum und Mitschriften in M3-Kursen in Onenote.“ Aufteilung (18:46 „ja passt“): 1 Sonderfälle,
2 Lösungsformel (Vieta nur kurz als Probe), 3 Lösungsfälle, 4 Extra fürs Abendgym (Vieta, Herleitung, ℂ).
17:51: Bis M5 gibt es klassische Schularbeiten, darum mehr Trainingsaufgaben wie im Schulbuch, Typ 1 nicht im Fokus.
Quellen nur für den Aufbau: Skriptum quad_gleichungen1 und OneNote M3_WS25_26 (Probieren mit Probe, ± beim Wurzelziehen,
Produkt-Null-Satz „Ein Faktor muss Null sein“). Keine Beispiele aus dem Schulbuch. g ≈ 10 m/s², ohne Luftwiderstand.
Textformat wie in mathe_pfade_gen.py: **fett**, [[Zähler | Nenner]], Zeilen mit | = Tabelle, > = Merkbox,
> ~ = zentrierte Formel, ~ = Rechnung (Umformung rechts nach |), [[Klick]], [[Bild name]], [[Animation name]].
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
# 1  Sonderfälle: Wurzelziehen und Herausheben (AG 2.3)
#    Roter Faden: Ausflug zum Aussichtsturm. Mia lässt oben einen Stein fallen (5 · t² = 45),
#    unten wirft sie einen Ball senkrecht nach oben (20 · t − 5 · t² = 0).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Mia steht oben auf einem Aussichtsturm, 45 m über der Wiese, und lässt einen Stein fallen. Ohne Luftwiderstand gilt für den Fallweg s (in m) nach t Sekunden ungefähr

~ s ≈ 5 · t²

Die 5 kommt aus der Physik: Mit der Fallbeschleunigung g ≈ 10 m/s² ist s = [[g | 2]] · t².

**Wie lange fällt der Stein, bis er unten ist?**

[[Klick]]

Unten ist der Stein, wenn er 45 m gefallen ist. Gesucht ist also die Zeit t mit

~ 5 · t² = 45

Probieren wir Sekunde für Sekunde: Wie weit ist der Stein nach 1 s, nach 2 s und nach 3 s gefallen?

[[Animation qgfall]]

Nach 3 s ist er unten. **Probe:** 5 · 3² = 5 · 9 = 45 ✓. Auffällig: Nach doppelter Zeit ist der Fallweg viermal so lang, denn die Zeit steht im Quadrat.

In der Gleichung 5 · t² = 45 kommt die Unbekannte im Quadrat vor. So eine Gleichung heißt **quadratische Gleichung**. Probieren klappt nur bei schönen Zahlen. In diesem Lernpfad lernst du zwei einfache Fälle, die man ohne Probieren sicher löst: **Wurzelziehen** und **Herausheben**.""")

T('Was ist eine quadratische Gleichung?', """Jede quadratische Gleichung kann man so umformen, dass rechts 0 steht. Bei Mias Stein:

~ 5t² = 45 | − 45
~ 5t² − 45 = 0

Links stehen dann höchstens drei Glieder: eines mit x² (hier t²), eines mit x allein und eines ohne x. Die Zahlen davor heißen **Koeffizienten** a, b und c:

| Gleichung | [[+]] a | [[++]] b | [[++]] c |
| 2x² + 3x − 5 = 0 | 2 | 3 | −5 |
| x² − 7x = 0 | 1 | −7 | 0 |
| 5t² − 45 = 0 | 5 | 0 | −45 |
| −x² + 4 = 0 | −1 | 0 | 4 |

[[Klick]]

Fehlt ein Glied, ist sein Koeffizient 0. Vor x² steht unsichtbar eine 1, vor −x² eine −1.

> **Quadratische Gleichung (allgemeine Form)**
> ~ a · x² + b · x + c = 0 mit a ≠ 0
> a, b und c sind feste Zahlen, die Koeffizienten. c heißt auch konstantes Glied. Wäre a = 0, fiele x² weg, und die Gleichung wäre linear.

**Kurz nachgedacht:** Ist (x + 1)² = x² + 5 eine quadratische Gleichung?

[[Klick]]

Nein! Erst ausmultiplizieren und ordnen, dann entscheiden:

~ x² + 2x + 1 = x² + 5 | − x²
~ 2x + 1 = 5 | − 1
~ 2x = 4 | : 2
~ x = 2

x² fällt weg, die Gleichung ist linear, L = {2}.""")

T('Fall b = 0: Wurzelziehen', """Zurück zu Mias Stein. **Löse 5t² = 45 ohne Probieren.**

[[Klick]]

Es gibt kein Glied mit t allein (b = 0). Dann bringt man t² allein auf eine Seite und zieht auf beiden Seiten die Wurzel:

~ 5t² = 45 | : 5
~ t² = 9 | ±√
~ t = ±3
~ L = {−3; 3}

Warum ±? Nicht nur 3² = 9, auch (−3)² = 9. Beim Wurzelziehen gibt es darum zwei Lösungen.

**Probe:** 5 · (−3)² = 5 · 9 = 45 ✓ und 5 · 3² = 45 ✓

**Lösungen deuten:** Mathematisch hat die Gleichung zwei Lösungen. Im Kontext ist t die Zeit nach dem Loslassen, also nicht negativ. Nur t = 3 passt: Der Stein ist nach 3 Sekunden unten.

> **Wurzelziehen (b = 0)**
> Bring x² allein auf eine Seite. Ist die Zahl d auf der anderen Seite positiv, gibt es zwei Lösungen:
> ~ x² = d ⇔ x = ±√d
> Vergiss das ± nicht!""")

T('Zwei, eine oder keine Lösung', """**Welche Zahl ergibt quadriert 16? Welche 0? Und welche −16?**

[[Klick]]

| Gleichung | [[+]] Lösungsmenge |
| x² = 16 | L = {−4; 4}, denn 4² = 16 und (−4)² = 16 |
| x² = 7 | L = {−√7; √7}, also x ≈ ±2,65 |
| x² = 0 | L = {0}, denn nur 0² = 0 |
| x² = −16 | L = { }, denn ein Quadrat ist nie negativ |

[[Klick]]

Steht x² allein und rechts eine negative Zahl, bist du fertig: Es gibt keine reelle Lösung.

**Achtung beim Umformen:** Bei 20 − 5x² = 0 steht vor x² ein Minus. Erst umformen, dann entscheiden:

~ 20 − 5x² = 0 | + 5x²
~ 20 = 5x² | : 5
~ 4 = x² | ±√
~ x = ±2
~ L = {−2; 2}

> **Lösungsfälle bei x² = d**
> | Fall | Lösungen |
> | d > 0 | zwei Lösungen: L = {−√d; √d} |
> | d = 0 | eine Lösung: L = {0} |
> | d < 0 | keine reelle Lösung: L = { } |""")

A('Übung 1: Allgemeine Form und Wurzelziehen', ['m3-qg1-koeff', 'm3-qg1-wurzel', 'm3-qg1-serie1', 'm3-qg1-faelle'])

T('Fall c = 0: Herausheben', """Unten auf der Wiese wirft Mia einen Ball senkrecht nach oben, mit 20 m/s. Wir rechnen so, als würde er in Bodenhöhe starten. Für seine Höhe h (in m) nach t Sekunden gilt ungefähr

~ h ≈ 20 · t − 5 · t²

**Wann ist der Ball wieder am Boden?**

[[Klick]]

Am Boden ist die Höhe 0. Gesucht ist t mit

~ 20t − 5t² = 0

Wieder Sekunde für Sekunde: Wie hoch ist der Ball nach 1, 2, 3 und 4 Sekunden?

[[Animation qgwurf]]

Nach 4 s ist die Höhe wieder 0, und auch bei t = 0, beim Abwurf.

**Ohne Probieren:** Hier fehlt das konstante Glied (c = 0). Beide Glieder enthalten t, auch der Faktor 5 steckt in beiden. Man hebt 5t heraus:

~ 20t − 5t² = 0
~ 5t · (4 − t) = 0

Ein Produkt ist nur dann 0, wenn ein Faktor 0 ist:

~ 5t = 0 oder 4 − t = 0
~ t = 0 oder t = 4
~ L = {0; 4}

**Probe:** 20 · 4 − 5 · 4² = 80 − 80 = 0 ✓

**Lösungen deuten:** t = 0 ist der Abwurf, t = 4 die Landung. Der Ball ist 4 Sekunden in der Luft.

> **Produkt-Null-Satz**
> Ein Produkt ist genau dann null, wenn mindestens ein Faktor null ist:
> ~ A · B = 0 ⇔ A = 0 oder B = 0

> **Herausheben (c = 0)**
> Bei a · x² + b · x = 0 hebt man x heraus:
> ~ x · (a · x + b) = 0
> Mit dem Produkt-Null-Satz folgt x = 0 oder a · x + b = 0. Eine Lösung ist also immer 0.

**Typischer Fehler:** durch t dividieren. Aus 20t − 5t² = 0 wird dann 20 − 5t = 0, also nur t = 4. Die Lösung t = 0 geht verloren! Durch t darf man nicht dividieren, weil t auch 0 sein kann.""")

T('Gleichungen in Produktform', """**Löse (x − 3) · (x + 5) = 0. Musst du dafür ausmultiplizieren?**

[[Klick]]

Nein! Links steht schon ein Produkt, rechts 0. Mit dem Produkt-Null-Satz:

~ x − 3 = 0 oder x + 5 = 0
~ x = 3 oder x = −5
~ L = {−5; 3}

Ausmultipliziert wäre es x² + 2x − 15 = 0. Diese Gleichung lässt sich weder durch Wurzelziehen noch durch Herausheben lösen. Dafür gibt es die Lösungsformel, die du im nächsten Lernpfad kennenlernst.

**Achtung:** Der Produkt-Null-Satz gilt nur, wenn auf der anderen Seite 0 steht. Bei (x − 3) · (x + 5) = 9 folgt nicht x − 3 = 9! Probe mit x = 12: 9 · 17 = 153, nicht 9.

Auch bei x · (x − 5) = 2x muss man zuerst ausmultiplizieren und alles auf eine Seite bringen:

~ x² − 5x = 2x | − 2x
~ x² − 7x = 0
~ x · (x − 7) = 0
~ L = {0; 7}""")

A('Übung 2: Herausheben und Produkt-Null-Satz', ['m3-qg1-heraus', 'm3-qg1-serie2', 'm3-qg1-zahl', 'm3-qg1-param'])

T('Das Wichtigste auf einen Blick', """| Fall | Vorgehen und Beispiel |
| b = 0 | x² allein, dann ±√. 5t² = 45, t² = 9, L = {−3; 3} |
| c = 0 | x herausheben, Produkt-Null-Satz. 20t − 5t² = 5t · (4 − t) = 0, L = {0; 4} |
| Produkt = 0 | Produkt-Null-Satz direkt. (x − 3) · (x + 5) = 0, L = {−5; 3} |

| Fall bei x² = d | Lösungsmenge |
| d > 0 | zwei Lösungen, L = {−√d; √d} |
| d = 0 | eine Lösung, L = {0} |
| d < 0 | keine reelle Lösung, L = { } |

Im Kontext prüfen, welche Lösungen passen: Eine Fallzeit ist nicht negativ, t = 0 ist oft der Start.

**Typische Fehler:** beim Wurzelziehen das ± vergessen; durch x dividieren (die Lösung 0 geht verloren); den Produkt-Null-Satz verwenden, obwohl auf der anderen Seite nicht 0 steht; bei (x + 2)² das mittlere Glied der binomischen Formel vergessen.""")

A('Selbsttest', ['m3-qg1-st-serie', 'm3-qg1-st-2aus5', 'm3-qg1-st-luecke', 'm3-qg1-st-brems'])

PFADE.append({'id': 'v-m3-qg-sonder', 'm': 3, 'v': 3, 'neu': 'Fassung 3: Den ersten Schritt beim Umformen und Herausheben machen die Studierenden selbst, neue Übung „Von Zahlen zu Buchstaben“, Brüche statt „:“. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Ausflug zum Aussichtsturm mit zwei Animationen (Stein fällt 45 m, Ball senkrecht nach oben), allgemeine Form, Wurzelziehen, Lösungsfälle, Herausheben, Produkt-Null-Satz und Produktform.',
              'titel': 'Sonderfälle: Wurzelziehen und Herausheben',
              'beschr': 'Ausflug zum Aussichtsturm: Mia lässt einen Stein 45 m fallen (5 · t² = 45) und wirft einen Ball senkrecht nach oben (20 · t − 5 · t² = 0). '
                        'Allgemeine Form und Koeffizienten, Wurzelziehen mit ±, zwei, eine oder keine Lösung, Herausheben, Produkt-Null-Satz, Produktform '
                        'und Lösungen im Kontext deuten (AG 2.3). Etwa 45 Minuten.',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 2  Die Lösungsformel (AG 2.3)
#    Roter Faden: Mia wirft den Ball von der Plattform (15 m) hoch, er landet auf der Wiese (15 + 10 · t − 5 · t² = 0).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Mia steigt auf die Plattform des Aussichtsturms, 15 m über der Wiese. Von dort wirft sie einen Ball mit 10 m/s senkrecht nach oben. Er fällt danach am Turm vorbei auf die Wiese. Für seine Höhe h (in m) nach t Sekunden gilt ungefähr

~ h ≈ 15 + 10 · t − 5 · t²

**Wann landet der Ball auf der Wiese?**

[[Klick]]

Auf der Wiese ist die Höhe 0:

~ 15 + 10t − 5t² = 0

Mit den Sonderfällen kommt man hier nicht weiter: Wurzelziehen geht nicht, weil ein Glied mit t vorkommt. Herausheben geht nicht, weil 15 kein t enthält. Also wieder probieren, Sekunde für Sekunde: Wie hoch ist der Ball nach 1, 2 und 3 Sekunden?

[[Animation qgturm]]

Nach 3 s landet er. **Probe:** 15 + 10 · 3 − 5 · 3² = 15 + 30 − 45 = 0 ✓

Wäre die Plattform 20 m hoch, käme man mit Probieren nicht ans Ziel: Der Ball landet dann nach etwa 3,24 s. Darum gibt es eine **Lösungsformel**, die bei jeder quadratischen Gleichung funktioniert.""")

T('Die große Lösungsformel', """Diese Formel löst jede quadratische Gleichung. Sie steht auch in der Formelsammlung.

> **Große Lösungsformel (a-b-c-Formel)**
> Die Gleichung a · x² + b · x + c = 0 mit a ≠ 0 hat die Lösungen
> ~ x₁,₂ = [[−b ± √(b² − 4ac) | 2a]]
> Ist der Ausdruck unter der Wurzel negativ, gibt es keine reelle Lösung.

Du brauchst also nur a, b und c abzulesen, immer mit dem Vorzeichen. a steht vor x², b vor x, c ist die Zahl ohne x. **Rechts muss dabei 0 stehen.**

**Lies a, b und c ab.** Bring die Gleichung vorher auf die Form „= 0“, wenn es nötig ist.

[[Klick]]

| Gleichung | [[+]] rechts 0, geordnet | [[+]] a, b, c |
| 2x² + 3x − 2 = 0 | passt schon | a = 2, b = 3, c = −2 |
| 5 − 6x + x² = 0 | x² − 6x + 5 = 0 | a = 1, b = −6, c = 5 |
| 4x² = 7x − 3 | 4x² − 7x + 3 = 0 | a = 4, b = −7, c = 3 |

[[Klick]]

Steht vor x² keine Zahl, ist a = 1, denn x² = 1 · x². Bei −x² ist a = −1.

**Für Interessierte:** Woher die Formel kommt, zeigt ein eigener Extra-Lernpfad.

[[Lernpfad: Extra: Beweis der großen Lösungsformel]]""")

A('Übung 1: a, b und c ablesen', ['m3-qg2-koeff', 'm3-qg2-ordnen'])

T('In die Formel einsetzen', """**Löse Mias Gleichung 15 + 10t − 5t² = 0 mit der großen Lösungsformel.**

[[Klick]]

Geordnet lautet sie −5t² + 10t + 15 = 0. Also ist a = −5, b = 10 und c = 15:

~ t₁,₂ = [[−10 ± √(10² − 4 · (−5) · 15) | 2 · (−5)]]
~ t₁,₂ = [[−10 ± √(100 + 300) | −10]]
~ t₁,₂ = [[−10 ± √400 | −10]] = [[−10 ± 20 | −10]]
~ t₁ = [[−10 + 20 | −10]] = [[10 | −10]] = −1
~ t₂ = [[−10 − 20 | −10]] = [[−30 | −10]] = 3
~ L = {−1; 3}

**Lösungen deuten:** t = −1 läge eine Sekunde vor dem Wurf, das passt nicht zum Kontext. Der Ball landet nach 3 Sekunden, genau wie beim Probieren.

**Achtung Vorzeichen:** Setz negative Zahlen in Klammern ein. Aus − 4 · (−5) · 15 wird + 300. Ist b negativ, wird −b positiv, zum Beispiel −(−6) = 6.

**Mit Technologie:** GeoGebra (CAS-Fenster): Löse(15 + 10t - 5t^2 = 0, t) liefert {t = −1, t = 3}. TI-Nspire CAS: solve(15+10*t-5*t^2=0,t) liefert t = −1 or t = 3. Bei der 20-m-Plattform liefert Löse(20 + 10t - 5t^2 = 0, t) die Lösungen t = 1 ± √5. Näherungswerte gibt NLöse(…) in GeoGebra bzw. Strg + Enter beim TI-Nspire: t ≈ 3,24.""")

A('Übung 2: Gleichungen lösen', ['m3-qg2-abc', 'm3-qg2-serie1', 'm3-qg2-buchst'])

T('Die p-q-Form', """In vielen Büchern steht noch eine zweite Formel. Dividiert man die Gleichung durch a, steht vor x² eine 1. Das ist die **p-q-Form** (Normalform), und dazu gehört die **kleine Lösungsformel**:

~ x² + p · x + q = 0
~ x₁,₂ = −[[p | 2]] ± √(([[p | 2]])² − q)

**Du brauchst sie nicht extra.** Auch diese Gleichungen löst du mit der großen Lösungsformel, mit a = 1, b = p und c = q.

**Löse t² − 2t − 3 = 0.** Das ist Mias Gleichung, durch −5 dividiert.

[[Klick]]

~ t₁,₂ = [[2 ± √((−2)² − 4 · 1 · (−3)) | 2 · 1]]
~ t₁,₂ = [[2 ± √(4 + 12) | 2]] = [[2 ± √16 | 2]] = [[2 ± 4 | 2]]
~ t₁ = [[2 − 4 | 2]] = −1
~ t₂ = [[2 + 4 | 2]] = 3

Die Lösungen sind dieselben wie vorhin. Die p-q-Form kommt beim Satz von Vieta wieder vor.

[[Lernpfad: Extra: Vieta und komplexe Lösungen]]""")

T('Welcher Weg ist der schnellste?', """**Wie löst du diese Gleichungen am schnellsten?** 3x² = 27; x² − 5x = 0; (x + 1) · (x − 4) = 0; x² − 3x − 4 = 0

[[Klick]]

| Gleichung | [[+]] schnellster Weg und Lösungsmenge |
| 3x² = 27 | Wurzelziehen: x² = 9, L = {−3; 3} |
| x² − 5x = 0 | Herausheben: x · (x − 5) = 0, L = {0; 5} |
| (x + 1) · (x − 4) = 0 | Produkt-Null-Satz: L = {−1; 4} |
| x² − 3x − 4 = 0 | Lösungsformel: x = [[3 ± √(9 + 16) | 2]] = [[3 ± 5 | 2]], L = {−1; 4} |

[[Klick]]

Die Lösungsformel funktioniert immer, auch wenn b = 0 oder c = 0 ist. Die Sonderfälle sind aber schneller.

| Schritt | Was tun? |
| 1 | Ausmultiplizieren und alles auf eine Seite bringen, sodass rechts 0 steht |
| 2 | Fall erkennen: b = 0, c = 0, Produkt oder alle drei Glieder |
| 3 | Lösen und die Lösungsmenge angeben |
| 4 | Probe und, bei Textaufgaben, die Lösungen im Kontext deuten |""")

T('Textaufgaben', """Neben dem Aussichtsturm liegt ein rechteckiger Spielplatz. Sein Zaun ist 50 m lang, der Spielplatz hat 150 m². **Wie lang und wie breit ist er?**

[[Klick]]

[[Bild qg-spielplatz]]

**Variable wählen:** Breite x (in m). Länge und Breite ergeben zusammen den halben Umfang, also 25 m. Darum ist die Länge 25 − x.

**Gleichung aufstellen und ordnen:** Der Flächeninhalt ist Länge mal Breite.

~ x · (25 − x) = 150
~ 25x − x² = 150 | − 150
~ −x² + 25x − 150 = 0 | · (−1)
~ x² − 25x + 150 = 0

**Lösen:** a = 1, b = −25 und c = 150

~ x₁,₂ = [[25 ± √((−25)² − 4 · 1 · 150) | 2 · 1]]
~ x₁,₂ = [[25 ± √(625 − 600) | 2]] = [[25 ± √25 | 2]] = [[25 ± 5 | 2]]
~ x₁ = [[25 − 5 | 2]] = 10
~ x₂ = [[25 + 5 | 2]] = 15

**Lösungen deuten:** Ist die Breite 10 m, ist die Länge 15 m. Ist die Breite 15 m, ist die Länge 10 m. Beide Lösungen beschreiben denselben Spielplatz: 10 m mal 15 m.

**Probe:** Umfang 2 · (10 + 15) = 50 ✓, Fläche 10 · 15 = 150 ✓""")

A('Übung 3: Weg wählen und Textaufgaben', ['m3-qg2-weg', 'm3-qg2-beet', 'm3-qg2-zahl', 'm3-qg2-ball'])

T('Das Wichtigste auf einen Blick', """| Schritt | Was tun? |
| ordnen | a · x² + b · x + c = 0, rechts steht 0 |
| ablesen | a, b und c mit Vorzeichen |
| einsetzen | x₁,₂ = [[−b ± √(b² − 4ac) | 2a]] |

**Beispiel:** 15 + 10t − 5t² = 0 mit a = −5, b = 10, c = 15 ergibt t₁,₂ = [[−10 ± 20 | −10]], also L = {−1; 3}.

**Textaufgaben:** Variable wählen, Gleichung aufstellen, ordnen (rechts 0), lösen, Lösungen im Kontext deuten, Probe.

**Typische Fehler:** Koeffizienten ablesen, bevor rechts 0 steht; Vorzeichen beim Ablesen vergessen; −b falsch, wenn b negativ ist; bei negativem a oder c unter der Wurzel subtrahieren statt addieren; nur durch 2 statt durch 2a dividieren; eine negative Zeit oder Länge als Ergebnis angeben.""")

A('Selbsttest', ['m3-qg2-st-serie', 'm3-qg2-st-mc', 'm3-qg2-st-rahmen'])

PFADE.append({'id': 'v-m3-qg-formel', 'm': 3, 'v': 4, 'neu': 'Fassung 4: Die große Lösungsformel steht jetzt am Anfang, dann Übungen zum Ablesen von a, b, c und zum Einsetzen. Die p-q-Form kommt nur noch kurz vor, der Beweis steht in einem eigenen Extra-Lernpfad. Fassung 3: Alle Rechenschritte angeschrieben, Skizzen zu den Textaufgaben, die Normalform finden die Studierenden selbst. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Ballwurf von der Plattform des Aussichtsturms (Animation), Normalform, kleine und große Lösungsformel, schnellster Weg, Textaufgaben, Technologie.',
              'titel': 'Die Lösungsformel',
              'beschr': 'Ausflug zum Aussichtsturm: Mia wirft einen Ball von der 15 m hohen Plattform (15 + 10 · t − 5 · t² = 0). '
                        'Große Lösungsformel (a-b-c-Formel): a, b, c ablesen und einsetzen, kurz die p-q-Form, der schnellste Lösungsweg, '
                        'Textaufgaben mit Deutung der Lösungen, GeoGebra und TI-Nspire (AG 2.3). Etwa 50 Minuten.',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 3  Lösungsfälle und Parameter (AG 2.3)
#    Roter Faden: Mia wirft den Ball mit 20 m/s von der Wiese hoch. Wann ist er 15 m, 20 m, 25 m hoch?
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Mia steht wieder auf der Wiese und wirft den Ball mit 20 m/s senkrecht nach oben. Für seine Höhe gilt

~ h ≈ 20 · t − 5 · t²

Die Plattform des Aussichtsturms ist 15 m hoch. **Wann ist der Ball auf Höhe der Plattform?**

[[Klick]]

Gesucht ist t mit 20t − 5t² = 15:

~ 20t − 5t² = 15 | − 15
~ −5t² + 20t − 15 = 0 | : (−5)
~ t² − 4t + 3 = 0

Lösungsformel mit a = 1, b = −4 und c = 3:

~ t₁,₂ = [[4 ± √((−4)² − 4 · 1 · 3) | 2 · 1]]
~ t₁,₂ = [[4 ± √(16 − 12) | 2]] = [[4 ± √4 | 2]] = [[4 ± 2 | 2]]
~ t₁ = [[4 − 2 | 2]] = 1
~ t₂ = [[4 + 2 | 2]] = 3

Der Ball ist zweimal auf Höhe der Plattform: nach 1 s auf dem Weg hinauf und nach 3 s auf dem Weg hinunter. Beide Lösungen passen zum Kontext.

Eine quadratische Gleichung kann aber auch nur eine oder gar keine Lösung haben. Woran man das schon vor dem Fertigrechnen erkennt, lernst du in diesem Lernpfad.""")

T('Die Diskriminante', """**Wie oft ist der Ball 20 m hoch? Und wie oft 25 m?**

[[Klick]]

Schau zuerst zu: Der Knopf setzt die Linie auf 15 m, 20 m und 25 m und wirft jedes Mal den Ball.

[[Animation qghoehe]]

Geordnet und durch −5 dividiert lautet die Gleichung t² − 4t + 3 = 0 bei 15 m, t² − 4t + 4 = 0 bei 20 m und t² − 4t + 5 = 0 bei 25 m. Entscheidend ist die Zahl unter der Wurzel:

| Höhe | [[+]] unter der Wurzel | [[+]] Lösungen |
| 15 m | 16 − 12 = 4 | zwei: [[4 ± 2 | 2]] |
| 20 m | 16 − 16 = 0 | eine: [[4 ± 0 | 2]] |
| 25 m | 16 − 20 = −4 | keine |

[[Klick]]

Die Zahl unter der Wurzel heißt **Diskriminante** D (lateinisch discriminare, „unterscheiden“). Sie unterscheidet die drei Fälle.

Bei 20 m erreicht der Ball die Linie nur an seinem höchsten Punkt. Ob man 0 addiert oder subtrahiert, beide Lösungen sind 2. Man spricht von einer **Doppellösung**. 25 m erreicht er nie, denn √(−4) gibt es in ℝ nicht.

> **Diskriminante**
> Der Ausdruck unter der Wurzel der Lösungsformel heißt Diskriminante D.
> ~ D = b² − 4ac
> | Fall | Anzahl der Lösungen |
> | D > 0 | zwei Lösungen |
> | D = 0 | eine Lösung: x = −⁠[[b | 2a]] |
> | D < 0 | keine reelle Lösung: L = { } |

**Nebenbemerkung:** Bei der kleinen Lösungsformel (x² + p · x + q = 0) ist D = ([[p | 2]])² − q. Die Zahl ist eine andere, das Vorzeichen aber dasselbe. Die drei Fälle bleiben also gleich.""")

T('Lösungsfälle schnell erkennen', """**Wie viele Lösungen haben x² − 6x + 9 = 0 und 2x² − 3x + 5 = 0? Rechne nicht fertig.**

[[Klick]]

| Gleichung | [[+]] Diskriminante |
| x² − 6x + 9 = 0 | D = (−6)² − 4 · 1 · 9 = 36 − 36 = 0: eine Lösung |
| 2x² − 3x + 5 = 0 | D = (−3)² − 4 · 2 · 5 = 9 − 40 = −31: keine Lösung |

[[Klick]]

Für die Anzahl der Lösungen reicht das Vorzeichen von D.

**Kurz nachgedacht:** Haben a und c verschiedene Vorzeichen, zum Beispiel bei 3x² + 7x − 2 = 0, dann gibt es immer zwei Lösungen. Warum?

[[Klick]]

Dann ist a · c negativ, und aus − 4ac wird eine Addition: D = 7² − 4 · 3 · (−2) = 49 + 24 = 73. Zu b² kommt also immer etwas Positives dazu, darum ist D > 0.""")

A('Übung 1: Diskriminante', ['m3-qg3-d', 'm3-qg3-serie', 'm3-qg3-mc'])

T('Gleichungen mit Parameter', """**Mit welcher Geschwindigkeit v muss Mia werfen, damit der Ball genau 20 m hoch kommt?** Für die Höhe gilt dann h ≈ v · t − 5 · t².

[[Klick]]

Der Ball soll die Höhe 20 m genau einmal erreichen, an seinem höchsten Punkt. Die Gleichung v · t − 5t² = 20 soll also genau eine Lösung haben, das heißt D = 0:

~ v · t − 5t² = 20 | − 20
~ −5t² + v · t − 20 = 0 | · (−1)
~ 5t² − v · t + 20 = 0

Große Formel mit a = 5, b = −v und c = 20:

~ D = (−v)² − 4 · 5 · 20 = v² − 400

Genau eine Lösung heißt D = 0:

~ v² − 400 = 0 | + 400
~ v² = 400 | ±√
~ v = ±20

Nur die positive Geschwindigkeit passt: Mia muss mit 20 m/s werfen, genau wie bisher. Wirft sie schneller, ist D > 0, und der Ball fliegt über 20 m hinaus. Wirft sie langsamer, ist D < 0, und er kommt nicht so hoch.

Ohne Kontext geht es genauso. Bei x² − 6x + c = 0 ist D = (−6)² − 4 · 1 · c = 36 − 4c:

| Parameter c | [[+]] Lösungen |
| c < 9 | D > 0: zwei Lösungen |
| c = 9 | D = 0: eine Lösung, x = 3 |
| c > 9 | D < 0: keine Lösung |

[[Klick]]

> **Parameter bestimmen**
> Soll eine Gleichung genau eine Lösung haben, setzt man D = 0 und löst nach dem Parameter. Aus D > 0 bzw. D < 0 folgen die Werte für zwei bzw. keine Lösung.""")

T('Gleichung zu gegebenen Lösungen', """**Gib eine quadratische Gleichung an, die genau die Lösungen −2 und 5 hat.**

[[Klick]]

Rückwärts mit dem Produkt-Null-Satz: (x + 2) · (x − 5) = 0 hat genau die Lösungen −2 und 5. Ausmultipliziert:

~ (x + 2) · (x − 5) = 0
~ x² − 5x + 2x − 10 = 0
~ x² − 3x − 10 = 0

**Probe mit der Formel:** x = [[3 ± √(9 + 40) | 2]] = [[3 ± 7 | 2]], also −2 und 5 ✓

Es gibt unendlich viele solche Gleichungen: Multipliziert man beide Seiten mit einer Zahl ungleich 0, ändern sich die Lösungen nicht, zum Beispiel 2x² − 6x − 20 = 0.

> **Gleichung zu gegebenen Lösungen**
> Eine quadratische Gleichung mit den Lösungen x₁ und x₂ ist
> ~ (x − x₁) · (x − x₂) = 0""")

A('Übung 2: Parameter und Gleichung zu Lösungen', ['m3-qg3-param', 'm3-qg3-param2', 'm3-qg3-produkt', 'm3-qg3-ball'])

T('Das Wichtigste auf einen Blick', """| Diskriminante | Lösungen und Beispiel |
| D > 0 | zwei: t² − 4t + 3 = 0, D = 4, L = {1; 3} |
| D = 0 | eine (Doppellösung): t² − 4t + 4 = 0, D = 0, L = {2} |
| D < 0 | keine reelle: t² − 4t + 5 = 0, D = −4, L = { } |

| Begriff | Bedeutung |
| Diskriminante | D = b² − 4ac |
| Parameter | genau eine Lösung: D = 0 setzen und nach dem Parameter lösen |
| Gleichung zu Lösungen | (x − x₁) · (x − x₂) = 0 |

**Im Kontext:** Zwei Lösungen heißt beim Ball „einmal hinauf, einmal hinunter“, eine Lösung „genau am höchsten Punkt“, keine Lösung „so hoch kommt er nie“.

**Typische Fehler:** bei negativem a oder c unter der Wurzel subtrahieren statt addieren; bei D = 0 zwei Lösungen angeben; bei D < 0 trotzdem weiterrechnen; bei der Gleichung zu den Lösungen die Vorzeichen vertauschen (Lösung 3 gehört zum Faktor x − 3).""")

A('Selbsttest', ['m3-qg3-st-zuord', 'm3-qg3-st-luecke', 'm3-qg3-st-param', 'm3-qg3-st-t2'])

PFADE.append({'id': 'v-m3-qg-faelle', 'm': 3, 'v': 3, 'neu': 'Fassung 3: Durchgehend mit der großen Lösungsformel, D = b² − 4ac. Merkbox Diskriminante als Tabelle, Parameter zuerst mit Zahlen, dann mit dem Buchstaben c. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Ball mit Höhenlinie bei 15, 20 und 25 m (Animation), Diskriminante, Lösungsfälle schnell erkennen, Parameter, Gleichung zu gegebenen Lösungen.',
              'titel': 'Lösungsfälle und Parameter',
              'beschr': 'Ausflug zum Aussichtsturm: Wann ist Mias Ball 15 m, 20 m oder 25 m hoch? Zwei, eine oder keine Lösung, Diskriminante D, '
                        'Lösungsfälle ohne Fertigrechnen, Gleichungen mit Parameter (genau eine Lösung), Gleichung zu gegebenen Lösungen, '
                        'Lösungen und Lösungsfälle im Kontext deuten (AG 2.3). Etwa 45 Minuten.',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 4  Extra: Beweis der großen Lösungsformel (Johannes 28.12.2026, 21:35: „Extra-Informationspfad … für Interessierte“)
#    Zuerst mit Zahlen (2x² + 3x − 2 = 0), dann dieselben Schritte mit a, b, c. Trick: mit 4a multiplizieren, dann kommen keine Brüche vor.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Dieser Extra-Lernpfad ist für Interessierte. Er zeigt, woher die große Lösungsformel kommt. Zum Maturakatalog gehört der Beweis nicht.

**Welche der beiden Gleichungen kannst du ohne Lösungsformel lösen?** x² + 6x = 16 oder (x + 3)² = 25

[[Klick]]

Die zweite, durch Wurzelziehen:

~ (x + 3)² = 25 | ±√
~ x + 3 = ±5 | − 3
~ x = −3 ± 5
~ L = {−8; 2}

Bei der ersten stört, dass x zweimal vorkommt. Es sind aber beide dieselbe Gleichung, nur anders geschrieben. Die Idee des Beweises ist darum: Man formt jede quadratische Gleichung so um, dass links ein **Quadrat** steht. Dann kann man die Wurzel ziehen.""")

T('Quadratisch ergänzen', """Schon vor über 1 000 Jahren hat der Mathematiker al-Chwarizmi in Bagdad quadratische Gleichungen mit Flächen gelöst. **Wie löst man x² + 6x = 16 mit einem Bild?**

[[Klick]]

Klick dich durch:

[[Animation qgergaenz]]

Dieselbe Rechnung ohne Bild:

~ x² + 6x = 16 | + 9
~ x² + 6x + 9 = 25
~ (x + 3)² = 25

Diese Gleichung hast du schon gelöst: L = {−8; 2}. Das Bild zeigt nur x = 2, weil eine Seitenlänge nie negativ ist. Die Rechnung findet beide Lösungen.

Ergänzt wird immer das Quadrat der halben Zahl vor x, hier ([[6 | 2]])² = 9. Dann steht links ein vollständiges Quadrat (binomische Formel). Das heißt **quadratisches Ergänzen**.""")

A('Übung: Quadratisch ergänzen', ['m3-qg4-ergaenz', 'm3-qg4-ergaenz2'])

T('Zuerst mit Zahlen', """**Löse 2x² + 3x − 2 = 0 durch quadratisches Ergänzen.**

[[Klick]]

Vor x² steht 2, das ist kein Quadrat. Multipliziert man mit 4 · 2 = 8, steht dort 16x² = (4x)², und Brüche kommen auch keine vor:

~ 2x² + 3x − 2 = 0 | · 8
~ 16x² + 24x − 16 = 0 | + 16
~ 16x² + 24x = 16 | + 9
~ 16x² + 24x + 9 = 25
~ (4x + 3)² = 25 | ±√
~ 4x + 3 = ±5 | − 3
~ 4x = −3 ± 5 | : 4
~ x = [[−3 ± 5 | 4]]

Ergänzt wurde 3² = 9, denn (4x + 3)² = 16x² + 24x + 9.

~ x₁ = [[−3 − 5 | 4]] = −2
~ x₂ = [[−3 + 5 | 4]] = 0,5
~ L = {−2; 0,5}""")

T('Der Beweis', """**Mach dieselben Schritte mit a · x² + b · x + c = 0.** Statt mit 8 multipliziert man mit 4a, statt 3² ergänzt man b².

[[Klick]]

~ ax² + bx + c = 0 | · 4a
~ 4a²x² + 4abx + 4ac = 0 | − 4ac
~ 4a²x² + 4abx = −4ac | + b²
~ 4a²x² + 4abx + b² = b² − 4ac
~ (2ax + b)² = b² − 4ac | ±√
~ 2ax + b = ±√(b² − 4ac) | − b
~ 2ax = −b ± √(b² − 4ac) | : 2a
~ x = [[−b ± √(b² − 4ac) | 2a]]

Das ist die große Lösungsformel.

| Schritt | [[+]] Warum darf man das? |
| · 4a und : 2a | a ist nicht 0, sonst wäre die Gleichung nicht quadratisch |
| links ein Quadrat | (2ax + b)² = 4a²x² + 4abx + b² (binomische Formel) |
| ±√ | nur, wenn b² − 4ac nicht negativ ist, sonst gibt es keine reelle Lösung |

[[Klick]]

**Und die kleine Lösungsformel?** Sie ist der Fall a = 1, b = p und c = q:

~ x = [[−p ± √(p² − 4q) | 2]] = −[[p | 2]] ± √(([[p | 2]])² − q)""")

A('Probier es selbst', ['m3-qg4-beweis'])

PFADE.append({'id': 'v-m3-qg-beweis', 'm': 3, 'v': 1, 'neu': 'Fassung 1: Extra für Interessierte, quadratisches Ergänzen als Flächenbild (Animation), Beweis der großen Lösungsformel zuerst mit Zahlen, dann mit a, b, c.',
              'titel': 'Extra: Beweis der großen Lösungsformel',
              'beschr': 'Für Interessierte, nicht im Maturakatalog: Quadratisches Ergänzen als Flächenbild, dann der Beweis der großen Lösungsformel, '
                        'zuerst mit Zahlen und danach mit a, b und c. Etwa 20 Minuten.',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 4b Extra fürs Abendgymnasium (nicht im Maturakatalog): Vieta, Linearfaktoren, Herleitung, Lösungen in ℂ
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Denk dir zwei Zahlen: Zusammen ergeben sie 7, multipliziert 12. **Welche Zahlen sind es?**

[[Klick]]

Es sind 3 und 4. Genau diese Zahlen sind auch die Lösungen der Gleichung

~ x² − 7x + 12 = 0

Probe: 3² − 7 · 3 + 12 = 9 − 21 + 12 = 0 ✓ und 4² − 7 · 4 + 12 = 16 − 28 + 12 = 0 ✓

Das ist kein Zufall. In diesem Extra-Lernpfad geht es um

| Thema | Worum es geht |
| Satz von Vieta | Lösungen erraten und Gleichungen zerlegen |
| Komplexe Zahlen | Was bei D < 0 trotzdem geht |

Diese Inhalte sind Zusatzstoff am Abendgymnasium. Sie gehören nicht zum Maturakatalog der schriftlichen Matura.""")

T('Der Satz von Vieta', """**Warum ergeben die Lösungen 3 und 4 zusammen 7 und multipliziert 12?**

[[Klick]]

Die Gleichung (x − 3) · (x − 4) = 0 hat genau die Lösungen 3 und 4. Multipliziert man aus, kommt die Gleichung von vorhin heraus:

~ (x − 3) · (x − 4) = x² − 4x − 3x + 12 = x² − 7x + 12

Die Zahl vor x ist −(3 + 4), die Zahl ohne x ist 3 · 4. Allgemein mit den Lösungen x₁ und x₂:

~ (x − x₁) · (x − x₂) = x² − (x₁ + x₂) · x + x₁ · x₂

Vergleicht man mit x² + p · x + q, sieht man sofort, wie p und q mit den Lösungen zusammenhängen. Entdeckt hat das der französische Mathematiker François Viète (1540 bis 1603).

> **Satz von Vieta**
> Hat x² + p · x + q = 0 die Lösungen x₁ und x₂, dann gilt
> ~ x₁ + x₂ = −p und x₁ · x₂ = q""")

T('Lösungen erraten und zerlegen', """**Löse x² + 2x − 15 = 0 ohne Lösungsformel.**

[[Klick]]

Gesucht sind zwei Zahlen mit dem Produkt q = −15 und der Summe −p = −2. Das Produkt ist negativ, also haben die Zahlen verschiedene Vorzeichen:

| Zahlenpaar mit Produkt −15 | [[+]] Summe |
| 1 und −15 | −14 |
| −1 und 15 | 14 |
| 3 und −5 | −2 ✓ |
| −3 und 5 | 2 |

[[Klick]]

Also L = {−5; 3}. Raten klappt nur bei schönen Zahlen. Sonst nimmt man die Lösungsformel.

Mit den Lösungen kann man den Term auch als Produkt schreiben, man **zerlegt ihn in Linearfaktoren**:

~ x² + 2x − 15 = (x + 5) · (x − 3)

Steht vor x² eine Zahl a, hebt man sie zuerst heraus. Sie bleibt vorne stehen:

~ 2x² − 2x − 12 = 2 · (x² − x − 6)

x² − x − 6 = 0 hat die Lösungen 3 und −2, also:

~ 2x² − 2x − 12 = 2 · (x − 3) · (x + 2)

> **Zerlegung in Linearfaktoren**
> Hat a · x² + b · x + c = 0 die Lösungen x₁ und x₂, dann gilt
> ~ a · x² + b · x + c = a · (x − x₁) · (x − x₂)
> Ist D < 0, gibt es keine Zerlegung in reelle Linearfaktoren.""")

A('Übung 1: Vieta und Linearfaktoren', ['m3-qg4-vieta', 'm3-qg4-raten', 'm3-qg4-zerlegen', 'm3-qg4-probe'])

T('Lösungen in den komplexen Zahlen', """Die Gleichung x² + 4 = 0 hat in ℝ keine Lösung. **Gibt es trotzdem eine Zahl, deren Quadrat −4 ist?**

[[Klick]]

In den komplexen Zahlen ℂ gibt es die **imaginäre Einheit** i mit i² = −1. Dann ist (2i)² = 4 · i² = −4, und auch (−2i)² = −4:

~ x² + 4 = 0 | − 4
~ x² = −4 | ±√
~ x = ±2i

In ℂ gilt also L = {−2i; 2i}. Genauso hilft i bei der Lösungsformel, wenn D negativ ist:

**Löse x² − 2x + 5 = 0 in ℂ.**

~ x₁,₂ = 1 ± √(1 − 5) = 1 ± √(−4) = 1 ± 2i

L = {1 − 2i; 1 + 2i}. Auch der Satz von Vieta stimmt: (1 + 2i) + (1 − 2i) = 2 = −p und (1 + 2i) · (1 − 2i) = 1 − 4i² = 1 + 4 = 5 = q ✓

| Diskriminante | [[+]] Lösungen |
| D > 0 | zwei reelle Lösungen |
| D = 0 | eine reelle Lösung |
| D < 0 | keine reelle Lösung, aber zwei komplexe Lösungen |

[[Klick]]

> **Lösungen in ℂ**
> Ist D < 0, hat die Gleichung in ℂ zwei Lösungen:
> ~ x₁,₂ = −[[p | 2]] ± √(−D) · i""")

A('Übung 2: Komplexe Lösungen', ['m3-qg4-komplex', 'm3-qg4-komplex-mc'])

T('Das Wichtigste auf einen Blick', """| Begriff | Formel |
| Satz von Vieta | x₁ + x₂ = −p und x₁ · x₂ = q |
| Linearfaktoren | a · x² + b · x + c = a · (x − x₁) · (x − x₂) |
| Komplexe Lösungen | bei D < 0: x = −[[p | 2]] ± √(−D) · i |

| Beispiel | Lösung |
| x² + 2x − 15 = 0 | Produkt −15, Summe −2: L = {−5; 3} |
| x² − 2x + 5 = 0 | in ℂ: L = {1 − 2i; 1 + 2i} |

**Typische Fehler:** Bei Vieta das Vorzeichen von p vergessen (die Summe ist −p); beim Zerlegen den Faktor a weglassen; √(−4) = −2 schreiben statt 2i.""")

A('Selbsttest', ['m3-qg4-st-vieta', 'm3-qg4-st-zerlegen', 'm3-qg4-st-komplex', 'm3-qg4-st-zahlen'])

PFADE.append({'id': 'v-m3-qg-extra', 'm': 3, 'v': 3, 'neu': 'Fassung 3: Quadratisches Ergänzen und Beweis der Lösungsformel stehen jetzt in einem eigenen Extra-Lernpfad. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Extra fürs Abendgymnasium mit Satz von Vieta, Linearfaktoren, quadratischem Ergänzen als Flächenbild (Animation) und Lösungen in ℂ.',
              'titel': 'Extra: Vieta und komplexe Lösungen',
              'beschr': 'Zusatzstoff am Abendgymnasium, nicht im Maturakatalog: Satz von Vieta (Lösungen erraten), Zerlegung in Linearfaktoren, '
                        'Lösungen in den komplexen Zahlen bei D < 0. Etwa 30 Minuten.',
              'schritte': _s})


# ---------------------------------------------------------------------------
# G  Funktionen: Grundlagen (FA 1.1, FA 1.3, FA 1.4), Johannes 27.12.2026, 11:43 (Katalog FA 1.1–1.6; FA 1.5/1.6 kommen bei den Funktionsarten)
#    Fassung 4 (Johannes 27.12., 23:38–23:43): nur Grundbegriffe, noch keine Funktionstypen („Bei Grundlagen von Fkt. … da gehts nur um die Grundbegriffe“);
#    „Formeln als Funktionen“ mit den Typen steht jetzt bei den Potenzfunktionen. Werte ablesen mit P(x) = 3 · x (Tomaten, 3 €/kg), Tee-Animation Punkt für Punkt.
#    Ideen aus seinem Skriptum „Reelle Funktionen – Grundbegriffe“ (Einführungsbeispiel mit Term, Tabelle, Graph; Definitions- und
#    Wertemenge; Pfeildiagramm; Funktionswert, Argument, Parameter ermitteln). Eigene Kontexte, Bilder und Zahlen.
#    Roter Faden: Lena steckt mit 20 m Zaun ein rechteckiges Beet ab, A(x) = x · (10 − x) (Animation fkbeet).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Lena hat 20 m Zaun und steckt damit ein rechteckiges Gemüsebeet ab. Je nach Breite x wird das Beet anders lang und anders groß. **Wie breit soll Lena das Beet machen, damit es möglichst groß wird?**

[[Klick]]

[[Animation fkbeet]]

Breite und Länge ergeben zusammen den halben Zaun, also 10 m. Ist das Beet x Meter breit, ist es 10 − x Meter lang:

| Breite x | [[+]] Länge 10 − x | [[++]] Fläche A(x) |
| 1 m | 9 m | 9 m² |
| 2 m | 8 m | 16 m² |
| 3 m | 7 m | 21 m² |
| 4 m | 6 m | 24 m² |
| 5 m | 5 m | 25 m² |
| 6 m | 4 m | 24 m² |
| 8 m | 2 m | 16 m² |

[[Klick]]

Am größten ist das Beet bei 5 m Breite: ein Quadrat mit 25 m². Der Graph zeigt es auch, er ist symmetrisch und hat bei x = 5 seinen höchsten Punkt.

Zu jeder Breite gehört genau eine Fläche. So einen Zusammenhang nennt man **Funktion**. In diesem Lernpfad lernst du, was eine Funktion ist, wie man sie darstellt und wie man Werte abliest und deutet.""")

T('Was ist eine Funktion?', """Ein 2 m breites Beet hat 16 m², ein 8 m breites auch. **Kann Lena aus der Fläche 16 m² eindeutig auf die Breite schließen?**

[[Klick]]

[[Bild fk-pfeil]]

Nein. Von jeder Breite geht genau ein Pfeil zu einer Fläche. Von 16 m² gehen aber zwei Pfeile weg, zu 2 m und zu 8 m. Die Zuordnung Breite → Fläche ist eine Funktion, die Zuordnung Fläche → Breite nicht.

> **Funktion**
> Eine Funktion f ordnet jeder Zahl x aus der Definitionsmenge **genau eine** Zahl f(x) zu.
> In Worten: Von jedem x geht genau ein Pfeil weg. Ein Funktionswert darf aber zu mehreren x gehören.

| Begriff | beim Beet |
| Stelle (Argument) x | Breite x in m |
| Funktionswert f(x), gelesen „f von x“ | Fläche A(x) in m² |

Stelle und Funktionswert zusammen bilden ein **Wertepaar**, zum Beispiel (2 | 16): Ein 2 m breites Beet hat 16 m².""")

T('Funktion oder nicht?', """Nicht jeder Graph gehört zu einer Funktion. **Wie erkennst du am Graphen, ob jedem x genau ein Wert zugeordnet ist?**

[[Klick]]

[[Bild fk-senkrecht]]

Zieh in Gedanken senkrechte Geraden durch den Graphen. Trifft eine davon den Graphen zweimal, gehören zu diesem x zwei Werte.

> **Funktion am Graphen erkennen**
> Ein Graph gehört genau dann zu einer Funktion, wenn jede senkrechte Gerade ihn höchstens einmal schneidet.
> In Worten: Über jeder Stelle x liegt höchstens ein Punkt des Graphen.

Bei Zuordnungen aus dem Alltag hilft die Frage, ob es zu jedem Ausgangswert genau einen Wert gibt:

| Zuordnung | [[+]] Funktion? |
| jedem Zeitpunkt eines Tages die Temperatur in Linz | ja, zu jedem Zeitpunkt gibt es genau eine Temperatur |
| jeder Person ihre Handynummern | nein, manche haben zwei oder keine |
| jeder Zahl x ihr Quadrat x² | ja, zum Beispiel 3 → 9 und −3 → 9 |
| jeder Zahl die Zahlen, deren Quadrat sie ist | nein, zu 9 gehören 3 und −3 |

[[Klick]]

**Kurz nachgedacht:** Eine Wertetabelle enthält die Wertepaare (1 | 4), (2 | 4), (3 | 7) und (3 | 9). Gehört sie zu einer Funktion?

[[Klick]]

Nein. Zur Stelle 3 gehören zwei verschiedene Werte, 7 und 9. Dass der Wert 4 zweimal vorkommt, ist dagegen erlaubt.""")

A('Übung 1: Funktion oder nicht?', ['m3-fg1-zuord', 'm3-fg1-graphen', 'm3-fg1-tabelle'])

T('Darstellungen, Definitionsmenge und Wertemenge', """Die Beet-Funktion A(x) = x · (10 − x) kennst du jetzt auf vier Arten: in Worten, als Formel, als Tabelle und als Graph. **Welche Breiten x sind beim Beet überhaupt sinnvoll?**

[[Klick]]

[[Bild fk-dw]]

Sinnvoll sind Breiten von 0 m bis 10 m. Bei 0 m und bei 10 m ist das Beet nur noch ein Strich mit der Fläche 0. Die Flächen liegen dann zwischen 0 m² und 25 m².

> **Definitionsmenge und Wertemenge**
> Definitionsmenge D: alle Zahlen x, die man einsetzen darf oder die im Kontext sinnvoll sind.
> Wertemenge W: alle Funktionswerte, die dabei vorkommen.
> Beim Beet: D = [0; 10], also 0 ≤ x ≤ 10, und W = [0; 25].

Kurz schreibt man A(x) = x · (10 − x). Ausführlich, mit der Definitionsmenge, heißt es:

~ A: [0; 10] → ℝ, x ↦ x · (10 − x)

In Maturaaufgaben steht oft „Gegeben ist die Funktion f: ℝ → ℝ mit f(x) = …“. Das heißt: Du darfst jede reelle Zahl einsetzen, und die Funktionswerte sind reelle Zahlen.""")

T('Von der Tabelle zum Graphen', """Ein Becher Tee kühlt ab. Jakob misst die Temperatur zu verschiedenen Zeitpunkten:

| Zeit t in min | Temperatur T in °C |
| 0 | 90 |
| 5 | 69 |
| 10 | 55 |
| 15 | 45 |
| 20 | 37 |
| 30 | 29 |

**Wie zeichnest du zu dieser Tabelle den Graphen?**

[[Klick]]

[[Animation fktee]]

| Schritt | beim Tee |
| Achsen | erste Spalte nach rechts (t in min), zweite nach oben (T in °C), mit Einheiten |
| Maßstab | 1 Kästchen = 5 min bzw. 10 °C, damit alle Werte Platz haben |
| Punkte | jede Zeile ein Punkt, zum Beispiel 10 nach rechts und 55 nach oben |
| Verbinden | nur wenn Zwischenwerte Sinn ergeben: Die Temperatur sinkt ohne Sprünge, also glatte Kurve |

> **Tabelle und Graph**
> Jede Zeile der Tabelle ist ein Punkt des Graphen.
> In Worten: Der Wert aus der ersten Spalte ist die x-Koordinate, der Wert aus der zweiten Spalte die y-Koordinate.

Umgekehrt liest du aus einem Graphen eine Tabelle ab. Wähle dafür Stellen, an denen der Graph genau durch einen Gitterpunkt geht.

Nicht immer darf man verbinden: Kostet eine Kinokarte 9 €, gibt es für 1, 2, 3, … Karten nur einzelne Punkte, denn 2,5 Karten kann man nicht kaufen.""")

T('Werte ablesen und deuten', """Lena erntet in ihrem Beet Tomaten und verkauft sie am Bauernmarkt um 3 € pro Kilogramm. **Wie kommst du zu einer Formel für den Preis von x kg Tomaten?**

[[Klick]]

| Masse | [[+]] Preis |
| 1 kg | 3 · 1 = 3 € |
| 2 kg | 3 · 2 = 6 € |
| 5 kg | 3 · 5 = 15 € |
| x kg | 3 · x € |

[[Klick]]

Für jedes Kilogramm kommen 3 € dazu. Der Preis P(x) für x kg ist also

~ P(x) = 3 · x

Dabei ist x die Masse in kg und P(x) der Preis in €. **Was kosten 4 kg, und wie viele Kilogramm bekommt man für 18 €?**

[[Klick]]

[[Bild fk-preis]]

**Funktionswert gesucht:** Die Stelle x = 4 ist gegeben. Du setzt sie in die Formel ein:

~ P(4) = 3 · 4 = 12

4 kg Tomaten kosten 12 €. Am Graphen gehst du von x = 4 senkrecht hinauf zum Graphen und dann waagrecht hinüber zur senkrechten Achse.

[[Klick]]

**Stelle gesucht:** Der Funktionswert 18 ist gegeben. Gesucht ist die Stelle x mit P(x) = 18:

~ 3 · x = 18 | : 3
~ x = 6

Für 18 € bekommt man 6 kg Tomaten. Am Graphen gehst du von 18 waagrecht hinüber zum Graphen und dann senkrecht hinunter zur x-Achse.

> **Funktionswert und Stelle**
> | gesucht | rechnerisch |
> | Funktions­wert f(a) | a in die Formel einsetzen |
> | Stelle x mit f(x) = b | die Gleichung lösen |
> Deute die Werte immer im Kontext: Was bedeuten x und f(x), mit Einheiten?
> Ein Wertepaar (a | f(a)) ist ein Punkt des Graphen.
> [[Bild fk-ablesen-allg]]

**Mit Technologie:** In GeoGebra (CAS) definierst du die Funktion mit P(x):=3*x. Dann liefert P(4) den Wert 12 und Löse(P(x)=18) die Lösung {x = 6}. Im TI-Nspire (Calculator) schreibst du Define p(x)=3*x, dann p(4) und solve(p(x)=18,x). Eine Wertetabelle zeigen beide Programme auch an, im TI-Nspire zum Beispiel in der Graphs-Applikation mit ctrl T.""")

A('Übung 2: Tabelle, Graph und Werte', ['m3-fg2-punkte', 'm3-fg2-tabelle', 'm3-fg2-ablesen', 'm3-fg2-deuten', 'm3-fg2-tanken'])

T('Das Wichtigste auf einen Blick', """[[Bild fk-ueberblick]]

> **Funktion**
> Jedem x aus der Definitionsmenge D wird genau ein Funktionswert f(x) zugeordnet.
> Am Graphen: Jede senkrechte Gerade schneidet ihn höchstens einmal.

| Aufgabe | So gehst du vor |
| f(a) gesucht | a in die Formel einsetzen, oder am Graphen von x = a hinauf und hinüber |
| Stellen mit f(x) = b gesucht | Gleichung f(x) = b lösen, oder am Graphen von b hinüber und hinunter |
| Tabelle → Graph | jedes Wertepaar ist ein Punkt, Achsen mit Einheiten |

Deute Werte immer im Kontext: A(3) = 21 heißt „3 m breit, 21 m² groß“, P(4) = 12 heißt „4 kg kosten 12 €“.""")

A('Selbsttest', ['m3-fg-st-funktion', 'm3-fg-st-ablesen', 'm3-fg-st-taxi', 'm3-fg-st-rakete'])
PFADE.append({'id': 'v-m3-fkt-grund', 'm': 3, 'v': 4, 'neu': 'Fassung 4: Tee-Animation Punkt für Punkt per Klick, neue Übung „Punkte selbst eintragen“, Werte ablesen und deuten jetzt mit dem Tomatenpreis P(x) = 3 · x (ohne quadratische Gleichung), nur noch Grundbegriffe: Funktionstypen und Formeln mit mehreren Größen stehen jetzt im Lernpfad „Potenzfunktionen“. Fassung 3: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 2: Aufgaben zu Formeln mit mehreren Größen auch der Grundkompetenz FA 1.8 zugeordnet. Fassung 1: Gartenbeet mit 20 m Zaun (Animation), Funktionsbegriff mit Pfeildiagramm, Funktion am Graphen erkennen, Definitions- und Wertemenge, Tabelle und Graph (Animation Tee), Werte ablesen und deuten, Formeln als Funktionen.',
              'titel': 'Funktionen: Grundlagen',
              'beschr': 'Lena steckt mit 20\xa0m Zaun ein Beet ab: Was eine Funktion ist (Pfeildiagramm, senkrechte Geraden), Definitions- und Wertemenge, Wechsel zwischen Tabelle und Graph (Punkte selbst eintragen), Werte(paare) ablesen und im Kontext deuten (FA 1.1, FA 1.3, FA 1.4). Etwa 40 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 5  Lineare Funktionen: k und d (FA 2.1–2.4), Johannes 27.12.2026, 00:04 (Katalog FA 2.1–2.6) und 00:05
#    („verwende ruhig meine Mitschriften von M3-OneNote Notizbücher“: M3_WS25_26_NEU › Lineare Funktionen,
#    Aufbau wie 7.1/7.2 dort: Tabelle mit +1 ↔ +k, normiertes Steigungsdreieck, rise over run, f(x + h) = f(x) + h · k,
#    Schnittpunkte mit den Achsen, Gerade durch zwei Punkte schnell und für Interessierte mit zwei Gleichungen).
#    Roter Faden: Mia fährt E-Scooter, Freischalten 1 €, 0,25 € pro Minute (Animation lfscooter, patch143).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Mia leiht sich in der Stadt einen E-Scooter. Das Freischalten kostet 1 €, dazu kommen 0,25 € pro Minute.

**Was kostet eine Fahrt von 10 Minuten?**

[[Klick]]

[[Animation lfscooter]]

Nach 10 Minuten zahlt Mia 1 € + 10 · 0,25 € = 3,50 €. Jede Minute kommt gleich viel dazu, nämlich 0,25 €. In einer Tabelle rechnet man das bequem weiter:

| Zeit x in min | 0 | 1 | 2 | 3 | 10 | 20 |
| Kosten K(x) in € | 1 | 1,25 | 1,50 | 1,75 | 3,50 | 6 |

Eine Minute mehr kostet 0,25 € mehr, zehn Minuten mehr kosten 10 · 0,25 € = 2,50 € mehr. Nach x Minuten zahlt Mia

~ K(x) = 0,25 · x + 1

**Und zurück: Mia hat noch 5 € Guthaben. Freischalten 1 €, 0,25 € pro Minute: Wie lange kann sie fahren?**

[[Klick]]

Nach dem Freischalten bleiben 4 €. Das reicht für 4 : 0,25 = 16 Minuten. Mit der Gleichung:

~ 0,25 · x + 1 = 5 | − 1
~ 0,25 · x = 4 | : 0,25
~ x = 16

Mia kann 16 Minuten fahren.

Eine Funktion wie K heißt **lineare Funktion**. In diesem Lernpfad lernst du, was die beiden Zahlen 0,25 und 1 allgemein bedeuten. Du erkennst lineare Funktionen in jeder Darstellung, zeichnest ihre Graphen und stellst ihre Gleichung auf.""")

T('Vier Darstellungen', """Mias Tarif kann man auf vier Arten beschreiben:

| Darstellung | Mias E-Scooter |
| in Worten | Freischalten 1 €, dazu 0,25 € pro Minute |
| als Tabelle | x = 0, 1, 2, 3 ergibt K(x) = 1; 1,25; 1,50; 1,75 |
| als Gleichung | K(x) = 0,25 · x + 1 |
| als Graph | siehe Bild |

[[Bild lf-scooter]]

Wir rechnen so, als würde Mia auch für einen Teil einer Minute genau den passenden Anteil zahlen. Dann liegen alle Punkte auf einer Geraden, die bei x = 0 beginnt.

**Woran erkennt man in jeder Darstellung, dass eine Funktion linear ist?**

[[Klick]]

> **Lineare Funktion erkennen**
> | Darstellung | Woran man sie erkennt |
> | in Worten | pro Einheit von x immer gleich viel dazu oder weg |
> | Tabelle | gleiche Schritte bei x, gleiche Änderung bei f(x) |
> | Graph | eine Gerade, aber keine senkrechte |
> | Gleichung | f(x) = k · x + d mit festen Zahlen k und d |

**Kurz nachgedacht:** Gehört diese Tabelle zu einer linearen Funktion?

| x | 0 | 2 | 3 | 6 |
| f(x) | 1 | 5 | 7 | 13 |

[[Klick]]

Ja! Die Schritte bei x sind verschieden groß, darum muss man genau hinschauen:

| Schritt bei x | [[+]] Änderung bei f(x) | [[+]] pro Einheit von x |
| von 0 auf 2: + 2 | von 1 auf 5: + 4 | 4 : 2 = 2 |
| von 2 auf 3: + 1 | von 5 auf 7: + 2 | 2 : 1 = 2 |
| von 3 auf 6: + 3 | von 7 auf 13: + 6 | 6 : 3 = 2 |

[[Klick]]

Pro Einheit von x kommen immer 2 dazu. Die Funktion ist linear, es ist f(x) = 2 · x + 1.""")

T('Der Startwert d', """Mias Tarif: K(x) = 0,25 · x + 1. Setz x = 0 ein. **Was bedeutet das Ergebnis für Mia?**

[[Klick]]

~ K(0) = 0,25 · 0 + 1 = 1

Nach 0 Minuten zahlt Mia schon 1 €: Das ist das Freischalten. Im Graphen ist das der Punkt (0 | 1) auf der senkrechten Achse.

[[Bild lf-d]]

Allgemein steht bei f(x) = k · x + d die Zahl d am Ende. Für x = 0 fällt k · x weg, übrig bleibt f(0) = d.

> **Startwert d**
> Bei f(x) = k · x + d gilt
> ~ d = f(0)
> d ist der Funktionswert an der Stelle 0. Der Graph schneidet die senkrechte Achse (2. Achse) im Punkt (0 | d). Darum heißt d auch Achsenabschnitt.""")

T('Die Steigung k', """Mias Tarif: K(x) = 0,25 · x + 1. **Um wie viel wird die Fahrt mit jeder weiteren Minute teurer? Wo sieht man das im Graphen?**

[[Klick]]

Jede Minute kostet 0,25 €. Geht man im Graphen 1 nach rechts, geht es 0,25 nach oben. Dieses kleine Dreieck heißt **Steigungsdreieck**. Ist seine waagrechte Seite 1 lang, sieht man k sofort.

[[Bild lf-k-scooter]]

Ein größeres Steigungsdreieck ist leichter zu zeichnen und abzulesen, zum Beispiel 4 nach rechts und 1 nach oben. Auch daraus erhält man k:

~ k = [[1 | 4]] = 0,25

Steigung = Höhe durch Breite, auf Englisch kurz „rise over run“.

Zehn Minuten länger fahren kostet 10 · 0,25 € = 2,50 € mehr. Es gilt also K(x + 10) = K(x) + 10 · 0,25.

**Einheiten:** k = 0,25 € pro Minute, d = 1 €.

Die Breite eines Steigungsdreiecks heißt Δx, die Höhe Δf (gelesen „Delta x“ und „Delta f“). Δ ist das griechische D und steht für Differenz.

[[Bild lf-allg]]

> **Steigung k**
> Wird x um 1 größer, ändert sich f(x) um k:
> ~ f(x + 1) = f(x) + k
> Wird x um h größer, ändert sich f(x) um h · k:
> ~ f(x + h) = f(x) + h · k
> Aus einem beliebigen Steigungsdreieck mit der Breite Δx und der Höhe Δf:
> ~ k = [[Δf | Δx]] = [[f(x₂) − f(x₁) | x₂ − x₁]]
> In Worten: Steigung = Änderung der Funktionswerte durch Änderung der x-Werte. Steigt der Graph, ist k positiv, fällt er, ist k negativ.""")

T('Was bewirken k und d?', """In der Animation kannst du k und d verändern. Starte mit dem Beispiel „steigend“. **Was passiert mit dem Graphen, wenn k negativ wird? Und was macht d?**

[[Animation lfkd]]

[[Klick]]

> **Wirkung von k und d**
> | Parameter | Wirkung auf den Graphen |
> | k > 0 | Der Graph steigt. |
> | k < 0 | Der Graph fällt. |
> | k = 0 | Der Graph ist waagrecht, f(x) = d ist eine konstante Funktion. |
> | k weit weg von 0 | Je weiter k von 0 entfernt ist, desto steiler ist der Graph. |
> | d | Ändert man d, wird der Graph nach oben oder unten verschoben. Die Steigung bleibt gleich. |

**Zurück zu Mia:** Ein anderer Anbieter verlangt kein Freischalten, dafür 0,30 € pro Minute, also K₂(x) = 0,3 · x. **Wie unterscheidet sich sein Graph von Mias Graph K(x) = 0,25 · x + 1?**

[[Klick]]

Er beginnt im Ursprung (0 | 0), denn d = 0. Und er ist steiler, denn 0,3 > 0,25: Jede Minute kostet dort mehr.

[[Bild lf-anbieter]]

Die beiden Geraden schneiden einander im Punkt (20 | 6): Nach 20 Minuten kosten beide Fahrten 6 €. Davor liegt K₂ unter K, kurze Fahrten sind beim zweiten Anbieter billiger.

**Und eine senkrechte Gerade wie x = 3?** Sie ist kein Graph einer Funktion: Zur Stelle 3 gehörten unendlich viele Funktionswerte. Eine Funktion ordnet aber jedem x genau einen Wert zu.""")

A('Übung 1: Lineare Funktionen erkennen, k und d', ['m3-lf1-kd', 'm3-lf1-tabelle', 'm3-lf1-erkennen', 'm3-lf1-graph', 'm3-lf1-wirkung'])

T('Graphen zeichnen und Schnittpunkte mit den Achsen', """Zeichne den Graphen von f(x) = −0,75 · x + 3 ohne Wertetabelle. **Wo schneidet er die beiden Achsen?**

[[Klick]]

| Schritt | Vorgehen bei f(x) = −0,75 · x + 3 |
| 1 | d = 3: Den Punkt (0 | 3) auf der senkrechten Achse einzeichnen. |
| 2 | k = −0,75 = −[[3 | 4]]: Vom Punkt (0 | 3) aus 4 nach rechts und 3 nach unten. So kommt man zum Punkt (4 | 0). |
| 3 | Die Gerade durch beide Punkte zeichnen. |

[[Bild lf-zeichnen]]

Den Schnittpunkt mit der senkrechten Achse kennt man schon: (0 | 3), denn dort ist x = 0. Der Schnittpunkt mit der waagrechten Achse liegt dort, wo f(x) = 0 ist. Diese Stelle heißt **Nullstelle**. Rechnerisch:

~ −0,75 · x + 3 = 0 | − 3
~ −0,75 · x = −3 | : (−0,75)
~ x = 4

Die Nullstelle ist x = 4, der Schnittpunkt mit der waagrechten Achse N = (4 | 0). Das passt zum Bild.

> **Schnittpunkte mit den Achsen**
> Mit der senkrechten Achse (2. Achse): x = 0 einsetzen. Man erhält den Punkt (0 | d).
> Mit der waagrechten Achse (1. Achse): f(x) = 0 setzen und nach x lösen. Diese Stelle x heißt Nullstelle.
> Merkhilfe: Ein Punkt auf der 2. Achse hat die 1. Koordinate 0, ein Punkt auf der 1. Achse hat die 2. Koordinate 0.

**Mit Technologie:** In GeoGebra rechnest du im CAS-Fenster Löse(−0.75x + 3 = 0, x) (englisch Solve) und erhältst x = 4. Am TI-Nspire liefert solve(−0.75x + 3 = 0, x) dasselbe. Zum Zeichnen gibst du in GeoGebra f(x) = −0.75x + 3 ein, am TI-Nspire auf einer Graphs-Seite f1(x) = −0.75x + 3. Achtung: Beide verwenden den Dezimalpunkt statt des Kommas.""")

T('Funktionsgleichung aufstellen', """Mia weiß nicht mehr, wie viel das Freischalten kostet. Sie weiß nur noch: Für 6 Minuten zahlte sie 2,50 €, für 14 Minuten 4,50 €. **Wie lautet die Funktionsgleichung K(x) = k · x + d?**

[[Klick]]

Zuerst k: Die Punkte P = (6 | 2,5) und Q = (14 | 4,5) liegen auf dem Graphen. Das Steigungsdreieck zwischen ihnen ist 8 breit und 2 hoch:

[[Bild lf-zwei]]

~ k = [[4,5 − 2,5 | 14 − 6]] = [[2 | 8]] = 0,25

Dann d: Einen Punkt einsetzen, zum Beispiel P = (6 | 2,5):

~ 0,25 · 6 + d = 2,5
~ 1,5 + d = 2,5 | − 1,5
~ d = 1

Also ist K(x) = 0,25 · x + 1, das Freischalten kostet 1 €. **Probe** mit Q = (14 | 4,5): 0,25 · 14 + 1 = 3,5 + 1 = 4,5 ✓

> **Gerade durch zwei Punkte**
> Gegeben sind P = (x₁ | y₁) und Q = (x₂ | y₂) mit x₁ ≠ x₂.
> ~ k = [[y₂ − y₁ | x₂ − x₁]]
> Dann einen der Punkte in f(x) = k · x + d einsetzen und nach d lösen. Probe mit dem anderen Punkt.
> Ist k schon bekannt, genügt ein Punkt.

**Noch ein Beispiel, mit einer fallenden Geraden:** Die Gerade geht durch P = (−2 | 7) und Q = (4 | −2). **Wie lautet ihre Gleichung?**

[[Klick]]

[[Bild lf-zwei-b]]

~ k = [[−2 − 7 | 4 − (−2)]] = [[−9 | 6]] = −1,5

P = (−2 | 7) einsetzen:

~ −1,5 · (−2) + d = 7
~ 3 + d = 7 | − 3
~ d = 4

f(x) = −1,5 · x + 4. **Probe** mit Q = (4 | −2): −1,5 · 4 + 4 = −6 + 4 = −2 ✓

**Typischer Fehler:** Bei negativen Koordinaten das Minus vergessen. 4 − (−2) ist 6, nicht 2.""")

T('Für Interessierte: Mit zwei Gleichungen', """Dieser Schritt ist freiwillig. Für die Matura genügt der schnelle Weg aus dem Schritt davor.

Mias zwei Fahrten: Für 6 Minuten zahlte sie 2,50 €, für 14 Minuten 4,50 €. Man kann auch beide Punkte P = (6 | 2,5) und Q = (14 | 4,5) in K(x) = k · x + d einsetzen. **Wie erhält man daraus k und d?**

[[Klick]]

Man erhält zwei Gleichungen mit den Unbekannten k und d:

~ I: 6k + d = 2,5 | · (−1)
~ II: 14k + d = 4,5

I mit −1 multiplizieren und zu II addieren, dann fällt d weg:

~ I: −6k − d = −2,5
~ II: 14k + d = 4,5
~ I + II: 8k = 2 | : 8
~ k = 0,25

k in I einsetzen:

~ 6 · 0,25 + d = 2,5
~ 1,5 + d = 2,5 | − 1,5
~ d = 1

Wieder K(x) = 0,25 · x + 1. Der schnelle Weg rechnet k = [[Δf | Δx]] direkt, das ist genau die Differenz II − I.""")

A('Übung 2: Zeichnen, Nullstellen, Gleichung aufstellen', ['m3-lf1-zeichnen', 'm3-lf1-achsen', 'm3-lf1-zweipunkte', 'm3-lf1-punkt', 'm3-lf1-fxh'])

T('Das Wichtigste auf einen Blick', """[[Bild lf-allg]]

| Begriff | Bedeutung |
| d = f(0) | Startwert, Funktionswert an der Stelle 0. Im Graphen: Schnittpunkt (0 | d) mit der 2. Achse |
| k | Änderung von f(x), wenn x um 1 größer wird. Im Graphen: 1 nach rechts, k nach oben (bei k < 0 nach unten) |
| k = [[Δf | Δx]] | Höhe durch Breite eines beliebigen Steigungsdreiecks auf der Geraden |

Wird x um h größer, ändert sich f(x) um h · k: f(x + h) = f(x) + h · k.

[[Bild lf-wirkung]]

| Aufgabe | Vorgehen |
| linear erkennen | gleiche Schritte bei x ergeben gleiche Änderungen bei f(x); Graph ist eine Gerade |
| Graph zeichnen | (0 | d) einzeichnen, dann mit dem Steigungsdreieck weiter |
| Nullstelle | f(x) = 0 setzen und nach x lösen |
| Gerade durch P und Q | k = [[y₂ − y₁ | x₂ − x₁]], dann einen Punkt einsetzen und d berechnen |

**Typische Fehler:** Bei f(x) = 5 − 2 · x ist k = −2 und d = 5, nicht umgekehrt. Δx und Δf vertauscht (k ist Höhe durch Breite). Minus bei negativen Koordinaten vergessen. Nullstelle (f(x) = 0) und Startwert (x = 0) verwechselt.""")

A('Selbsttest', ['m3-lf1-st-zuord', 'm3-lf1-st-2aus5', 'm3-lf1-st-luecke', 'm3-lf1-st-tank'])

PFADE.append({'id': 'v-m3-lf-kd', 'm': 3, 'v': 2, 'neu': 'Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Mia fährt E-Scooter (Animation), vier Darstellungen, Startwert d und Steigung k mit Steigungsdreiecken, Wirkung von k und d (Regler), Graphen zeichnen, Nullstelle, Gerade durch zwei Punkte.',
              'titel': 'Lineare Funktionen: k und d',
              'beschr': 'Mia fährt E-Scooter (Freischalten 1 €, 0,25 € pro Minute): Tabelle vorwärts und zurück, vier Darstellungen und woran man lineare Funktionen erkennt, '
                        'Startwert d = f(0), Steigung k mit Steigungsdreiecken (f(x + 1) = f(x) + k, k = Δf : Δx), Wirkung von k und d mit Reglern, Graphen zeichnen, '
                        'Schnittpunkte mit den Achsen, Gerade durch zwei Punkte (FA 2.1–2.4). Etwa 50 Minuten.',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 6  Lineare Modelle und direkte Proportionalität (FA 2.2, 2.3, 2.5, 2.6), Johannes 27.12.2026, 00:04 (Katalog FA 2.1–2.6,
#    Anmerkung: k und d im Kontext deuten, auch Änderung der Parameter) und 00:05 (M3-OneNote: 7.3 Anwendungen, 7.4 direkte
#    Proportionalität mit Parameter bestimmen / y-Berechnung / x-Berechnung, 1/k beim Benzin, U = R · I, 7.5 Vergleich: Funktionsterme
#    gleichsetzen; Kerze mit Messtabelle fast linear). Eigene Zahlen und Kontexte.
#    Roter Faden: Leihauto, Tarif A 0,40 € pro km, Tarif B 30 € + 0,15 € pro km (Animation lftarif, patch144).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Mia will mit zwei Freundinnen einen Ausflug machen und leiht dafür ein Auto. Zwei Anbieter stehen zur Wahl:

| Tarif | Preis |
| A | 0,40 € pro gefahrenem Kilometer |
| B | 30 € Grundgebühr, dazu 0,15 € pro Kilometer |

**Welcher Tarif ist für eine Fahrt von 160 km billiger?**

[[Klick]]

[[Animation lftarif]]

Für 160 km kostet Tarif A 0,4 · 160 = 64 €, Tarif B 0,15 · 160 + 30 = 54 €. Tarif B ist um 10 € billiger.

Bei kurzen Fahrten ist es umgekehrt: Für 50 km zahlt man bei A nur 20 €, bei B schon 37,50 €.

Beide Kosten sind lineare Funktionen der Strecke x in km:

~ A(x) = 0,4 · x
~ B(x) = 0,15 · x + 30

In diesem Lernpfad deutest du k und d im Sachzusammenhang, lernst die direkte Proportionalität kennen, prüfst, ob ein lineares Modell zur Wirklichkeit passt, und vergleichst zwei lineare Funktionen.""")

T('k und d im Sachzusammenhang', """Tarif B: 30 € Grundgebühr und 0,15 € pro km, also B(x) = 0,15 · x + 30 (x in km, B(x) in €). **Was bedeuten die Zahlen 0,15 und 30 für Mia? Welche Einheiten haben sie?**

[[Klick]]

[[Bild lf2-deuten]]

| Zahl | [[+]] Bedeutung für Mia und Einheit |
| d = 30 | B(0) = 30: Schon bevor Mia losfährt, kostet das Auto 30 €. Das ist die Grundgebühr. Einheit: € |
| k = 0,15 | Jeder weitere Kilometer kostet 0,15 € mehr. Im Bild: 100 km mehr kosten 15 € mehr. Einheit: € pro km |

[[Klick]]

Die Einheit von k ist die Einheit von B(x) durch die Einheit von x, hier Euro durch Kilometer.

> **k und d im Sachzusammenhang**
> Beschreibt f(x) = k · x + d eine Größe, die von x abhängt, dann gilt:
> | Parameter | Bedeutung und Einheit |
> | d = f(0) | Wert der Größe zu Beginn, also bei x = 0. Einheit: wie f(x) |
> | k | Änderung der Größe, wenn x um 1 Einheit größer wird. Einheit: Einheit von f(x) pro Einheit von x |
> Ist k negativ, nimmt die Größe pro Einheit von x um den Betrag von k ab.

**Ein Beispiel mit negativem k:** Für eine brennende Kerze gilt h(t) = 20 − 1,3 · t (h(t) Länge in cm, t Zeit in Stunden seit dem Anzünden). **Was bedeuten 20 und −1,3?**

[[Klick]]

d = 20 cm: So lang ist die Kerze beim Anzünden. k = −1,3 cm pro Stunde: Jede Stunde wird die Kerze um 1,3 cm kürzer.

**Typische Maturafrage:** Tarif B, B(x) = 0,15 · x + 30. **Was gibt B(150) − B(100) im Sachzusammenhang an?**

[[Klick]]

B(150) − B(100) ist der Unterschied der Kosten: So viel mehr kostet eine Fahrt über 150 km als eine über 100 km. Das sind 50 Kilometer mehr, also

~ B(150) − B(100) = 50 · 0,15 = 7,5

Eine Fahrt über 150 km kostet 7,50 € mehr als eine über 100 km. Allgemein gilt f(x + h) − f(x) = h · k.""")

T('Wenn sich k oder d ändern', """Tarif B: B(x) = 0,15 · x + 30. Der Anbieter überlegt zwei Änderungen. **Wie verändert sich der Graph, wenn a) die Grundgebühr auf 40 € steigt, b) der Kilometerpreis auf 0,10 € sinkt?**

[[Klick]]

[[Bild lf2-param]]

| Änderung | [[+]] neue Funktion und Graph |
| a) Grundgebühr 40 € | B₁(x) = 0,15 · x + 40, parallel zu B, um 10 nach oben verschoben |
| b) 0,10 € pro km | B₂(x) = 0,1 · x + 30, gleicher Startpunkt (0 | 30), flacher |

[[Klick]]

Bei B₁ kostet jede Fahrt genau 10 € mehr als bei B, egal wie weit Mia fährt. Bei B₂ spart sie pro Kilometer 0,05 €: je weiter sie fährt, desto mehr, bei 200 km sind es 10 €.

> **Änderung der Parameter**
> Ändert man d um eine Zahl c, ändert sich jeder Funktionswert um c. Der Graph wird um c nach oben (c > 0) oder nach unten (c < 0) verschoben, die Steigung bleibt gleich.
> Ändert man k, ändert sich die Zunahme pro Einheit von x. Der Graph dreht sich um den Punkt (0 | d). Bei positivem k gilt: größeres k, steilerer Graph.

**Kurz nachgedacht:** Mia fährt mit Tarif B, B(x) = 0,15 · x + 30. **Kostet die doppelte Strecke das Doppelte? Was müsste am Tarif anders sein, damit es so ist?**

[[Klick]]

Nein: 100 km kosten 45 €, 200 km kosten 60 €, nicht 90 €. Die Grundgebühr zahlt man nur einmal. Nur ohne Grundgebühr, also mit d = 0, kostet die doppelte Strecke das Doppelte. Genau so ist Tarif A. Darum geht es nach der Übung.""")

A('Übung 1: k und d im Sachzusammenhang', ['m3-lf2-deuten', 'm3-lf2-einheit', 'm3-lf2-differenz', 'm3-lf2-taxi', 'm3-lf2-param'])

T('Direkte Proportionalität', """Tarif A: 0,40 € pro km ohne Grundgebühr, also A(x) = 0,4 · x. Tarif B: B(x) = 0,15 · x + 30. **Mia fährt einmal 100 km und einmal 200 km. Bei welchem Tarif kostet die doppelte Strecke das Doppelte?**

[[Klick]]

| Strecke | 100 km | 200 km |
| Tarif A | [[+]] 40 € | [[+]] 80 € |
| Tarif B | [[+]] 45 € | [[+]] 60 € |

[[Klick]]

[[Bild lf2-prop]]

Bei Tarif A kostet die doppelte Strecke genau das Doppelte, die dreifache Strecke das Dreifache, und für 0 km zahlt man 0 €. Pro Kilometer kostet es immer gleich viel: 40 € : 100 km = 80 € : 200 km = 0,40 € pro km. Man sagt: Die Kosten sind **direkt proportional** zur Strecke.

Bei Tarif B ist das nicht so: 60 € sind weniger als 2 · 45 € = 90 €.

> **Direkte Proportionalität**
> Eine Funktion f heißt direkt proportional, wenn
> ~ f(x) = k · x
> Das ist eine lineare Funktion mit d = 0. Ihr Graph ist eine Gerade durch den Ursprung (0 | 0).
> Verdoppelt (verdreifacht, halbiert) man x, so verdoppelt (verdreifacht, halbiert) sich auch f(x).
> Für x ≠ 0 ist der Quotient [[f(x) | x]] immer gleich k = f(1). k heißt Proportionalitätsfaktor.
> Man schreibt kurz f(x) ~ x und sagt: „f(x) ist direkt proportional zu x.“

Jede direkt proportionale Funktion ist linear. Aber nicht jede lineare Funktion ist direkt proportional: B(x) = 0,15 · x + 30 hat d = 30 ≠ 0.

Viele Formeln aus der Physik beschreiben eine direkte Proportionalität:

| Formel | Was ist direkt proportional? |
| s = v · t | Weg s ~ Zeit t bei gleichbleibender Geschwindigkeit, Proportionalitätsfaktor ist die Geschwindigkeit v |
| U = R · I | Spannung U ~ Stromstärke I bei einem Widerstand mit gleichbleibender Temperatur, Proportionalitätsfaktor ist der Widerstand R |
| m = ρ · V | Masse m ~ Volumen V bei einem einheitlichen Stoff, Proportionalitätsfaktor ist die Dichte ρ |""")

T('Rechnen mit direkter Proportionalität', """Mias Leihauto braucht auf 75 km 6 L Benzin. Der Verbrauch ist direkt proportional zur Strecke. **Wie viel Benzin braucht es für 200 km? Wie weit kommt es mit 30 L?**

[[Klick]]

| Schritt | Rechnung |
| k bestimmen | k = [[6 | 75]] = 0,08, also V(x) = 0,08 · x (V in L, x in km) |
| Wert berechnen | V(200) = 0,08 · 200 = 16 |
| x berechnen | 0,08 · x = 30, also x = 30 : 0,08 = 375 |

Für 200 km braucht das Auto 16 L, mit 30 L kommt es 375 km weit. Der dritte Schritt als Gleichung:

~ 0,08 · x = 30 | : 0,08
~ x = 375

Die Einheit von k ist Liter pro Kilometer: Pro Kilometer braucht das Auto 0,08 L. Auf 100 km sind das 8 L, so steht der Verbrauch meist im Prospekt.

Der Kehrwert [[1 | k]] = [[1 | 0,08]] = 12,5 hat die Einheit Kilometer pro Liter: Mit einem Liter kommt das Auto 12,5 km weit. Auch die Strecke ist direkt proportional zur Benzinmenge.""")

A('Übung 2: Direkte Proportionalität', ['m3-lf2-prop-erkennen', 'm3-lf2-prop-rechnen', 'm3-lf2-prop-tabelle', 'm3-lf2-prop-luecke'])

T('Passt ein lineares Modell?', """Lineare Funktionen sind Modelle: Sie beschreiben die Wirklichkeit oft nur ungefähr und nur in einem bestimmten Bereich. Ein Beispiel: Eine Kerze wird angezündet, ihre Länge wird jede Stunde gemessen.

| t in h | h(t) in cm |
| 0 | 20,0 |
| 1 | 18,7 |
| 2 | 17,5 |
| 3 | 16,1 |
| 4 | 14,9 |
| 5 | 13,6 |

**Passt hier ein lineares Modell? Wie lange brennt die Kerze ungefähr?**

[[Klick]]

Die Kerze wird jede Stunde um 1,2 bis 1,4 cm kürzer, im Mittel um (20,0 − 13,6) : 5 = 1,28 ≈ 1,3 cm. Die Änderungen sind fast gleich groß, die Messpunkte liegen fast auf einer Geraden. Ein lineares Modell passt gut:

~ h(t) = 20 − 1,3 · t

[[Bild lf2-kerze]]

Abgebrannt ist die Kerze, wenn h(t) = 0 ist:

~ 20 − 1,3 · t = 0 | + 1,3 · t
~ 20 = 1,3 · t | : 1,3
~ t ≈ 15,4

Die Kerze brennt etwa 15 Stunden. Für t > 15,4 liefert das Modell negative Längen, das ist Unsinn. Das Modell gilt nur für 0 ≤ t ≤ 15,4. Diesen Bereich nennt man **Gültigkeitsbereich** des Modells.""")

T('Wann passt kein lineares Modell?', """**Bremsweg:** Eine Faustregel aus der Fahrschule lautet: Bremsweg in m ≈ (v : 10)², v in km/h. **Ist der Bremsweg eine lineare Funktion der Geschwindigkeit?**

[[Klick]]

| v in km/h | 50 | 100 |
| Bremsweg in m | 25 | 100 |

[[Bild lf2-bremsweg]]

Bei doppelter Geschwindigkeit ist der Bremsweg 4-mal so lang. Der Graph ist keine Gerade, er wird immer steiler: Pro 10 km/h mehr kommt immer mehr Bremsweg dazu. Ein lineares Modell passt nicht.

| Situation | Warum nicht linear? |
| Bremsweg | Doppelte Geschwindigkeit ergibt den 4-fachen Bremsweg. |
| Kapital mit Zinseszins | Jedes Jahr kommt ein fester Prozentsatz dazu, also jedes Jahr mehr Euro. |
| Körpergröße eines Menschen | Ein Kind wächst nicht ewig gleichmäßig weiter. |

**Zurück zu Mias E-Scooter** (Freischalten 1 €, 0,25 € pro Minute): Viele Anbieter verrechnen jede begonnene Minute voll. **Ist K(x) = 0,25 · x + 1 dann noch ein brauchbares Modell?**

[[Klick]]

[[Bild lf2-treppe]]

Die echten Kosten sind eine Treppe: bis zum Ende der 1. Minute 1,25 €, bis zum Ende der 2. Minute 1,50 € und so weiter. Die Gerade K liegt nie über der Treppe, der Unterschied ist immer kleiner als 0,25 €. Für längere Fahrten ist K ein brauchbares Modell, auf den Cent genau stimmt es aber nicht.

> **Ist ein lineares Modell angemessen?**
> Ein lineares Modell passt, wenn in gleich großen x-Schritten (ungefähr) gleich viel dazukommt oder weggeht. Dann liegen die Punkte (fast) auf einer Geraden.
> Es passt nicht, wenn die Änderungen immer größer oder immer kleiner werden, zum Beispiel wenn pro Schritt ein fester Prozentsatz dazukommt.
> Jedes Modell gilt nur in einem bestimmten Bereich, dem Gültigkeitsbereich. Außerhalb kann es Unsinn liefern, etwa negative Längen.""")

T('Zwei lineare Funktionen vergleichen', """Zurück zu den Leihauto-Tarifen: A(x) = 0,4 · x und B(x) = 0,15 · x + 30 (x in km, Kosten in €). **Ab welcher Strecke ist Tarif B billiger?**

[[Klick]]

Gleich teuer sind beide dort, wo sich die Graphen schneiden. Dort ist A(x) = B(x):

~ 0,4 · x = 0,15 · x + 30 | − 0,15 · x
~ 0,25 · x = 30 | : 0,25
~ x = 120

Kosten: A(120) = 0,4 · 120 = 48. Probe mit B: 0,15 · 120 + 30 = 18 + 30 = 48 ✓

[[Bild lf2-tarife]]

Bei 120 km kosten beide Tarife 48 €. Links vom Schnittpunkt liegt der Graph von A unter dem von B, dort ist A billiger. Ab 120 km ist B billiger.

> **Zwei lineare Funktionen vergleichen**
> Wo sind f(x) und g(x) gleich groß? Die Funktionsterme gleichsetzen, f(x) = g(x), und nach x lösen.
> Den Funktionswert erhält man durch Einsetzen in f, die andere Funktion dient als Probe.
> Links und rechts vom Schnittpunkt sieht man im Graphen, welche Funktion die kleineren Werte hat.
> Im Sachzusammenhang immer sagen, was der Schnittpunkt bedeutet, hier: Bei 120 km kosten beide Tarife 48 €.

**Mit Technologie:** In GeoGebra im CAS-Fenster Löse(0.4x = 0.15x + 30, x), am TI-Nspire solve(0.4x = 0.15x + 30, x). Beide liefern x = 120. Graphisch: beide Funktionen zeichnen und den Schnittpunkt bestimmen lassen, in GeoGebra mit Schneide(f, g), am TI-Nspire auf einer Graphs-Seite mit Menü › Graph analysieren › Schnittpunkt.""")

A('Übung 3: Modelle prüfen und vergleichen', ['m3-lf2-strom', 'm3-lf2-angemessen', 'm3-lf2-gueltig', 'm3-lf2-tanks'])

T('Das Wichtigste auf einen Blick', """[[Bild lf2-deuten]]

| Begriff | Bedeutung im Sachzusammenhang |
| d = f(0) | Wert zu Beginn (bei x = 0), Einheit wie f(x), zum Beispiel Grundgebühr 30 € |
| k | Änderung pro Einheit von x, Einheit „Einheit von f(x) pro Einheit von x“, zum Beispiel 0,15 € pro km |
| f(x + h) − f(x) = h · k | Änderung, wenn x um h größer wird |

| Änderung | Graph |
| d größer oder kleiner | parallel nach oben oder unten verschoben |
| k größer oder kleiner | dreht sich um (0 | d), wird steiler oder flacher |

[[Bild lf2-prop]]

| Funktion | Kennzeichen |
| direkt proportional, f(x) = k · x | Gerade durch (0 | 0), doppeltes x ergibt doppeltes f(x), k = [[f(x) | x]] |
| linear mit d ≠ 0 | doppeltes x ergibt nicht das doppelte f(x) |

[[Bild lf2-tarife]]

| Aufgabe | Vorgehen |
| lineares Modell prüfen | Ergeben gleich große x-Schritte ungefähr gleich große Änderungen? Nur im Gültigkeitsbereich verwenden. |
| zwei Funktionen vergleichen | Funktionsterme gleichsetzen, Schnittpunkt im Sachzusammenhang deuten |

**Typische Fehler:** Bei d ≠ 0 annehmen, dass das doppelte x das doppelte f(x) ergibt. Die Einheit von k vergessen: k ist immer „pro“. Das Modell außerhalb des Gültigkeitsbereichs verwenden. Beim Schnittpunkt nur x angeben, ohne zu sagen, was er im Sachzusammenhang bedeutet.""")

A('Selbsttest', ['m3-lf2-st-deuten', 'm3-lf2-st-prop', 'm3-lf2-st-luecke', 'm3-lf2-st-rad'])

PFADE.append({'id': 'v-m3-lf-modelle', 'm': 3, 'v': 3, 'neu': 'Fassung 3: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 2: Drei Tabellen am Handy schmäler (zwei Spalten).',
              'titel': 'Lineare Modelle und direkte Proportionalität',
              'beschr': 'Mia leiht ein Auto (Tarif A 0,40 € pro km, Tarif B 30 € + 0,15 € pro km): k und d im Sachzusammenhang mit Einheiten, f(x + h) − f(x), '
                        'Wirkung von Änderungen der Parameter, direkte Proportionalität f(x) = k · x (rechnen mit k, Beispiele aus der Physik), '
                        'ist ein lineares Modell angemessen (Messwerte, Gültigkeitsbereich, Gegenbeispiele), zwei lineare Funktionen vergleichen (FA 2.2, 2.3, 2.5, 2.6). Etwa 50 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# Q1  Quadratische Funktionen 1: Graph und Parameter (FA 3.1–3.3 für a · x² + c, FA 4.1 und 4.3), Johannes 27.12.2026, 11:39
#     („Mache dann nichtlineare Fkt. (Quadratische Fkt. - da kannst du Querverbindungen zu Diskriminante machen - Indirekte
#     Proportionalitätsfkt. - und auch Potenzfkt.)“, 11:40 Katalog FA 3). Ideen aus seinen Prüfungsfragen M3 und einem Übungsblatt
#     (Wertetabelle und Graph, Scheitel berechnen, Gleichung aus Punkten). Eigene Kontexte, Bilder und Zahlen.
#     Roter Faden: Springbrunnen h(x) = −0,5 · x² + 2 · x (Animation qfbrunnen), Animationen qfac (a und c) und qfabc (b), patch156.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Im Park steht ein Springbrunnen. Die Düse sitzt am Boden und spritzt das Wasser schräg nach oben. Für den Wasserstrahl gilt h(x) = −0,5 · x² + 2 · x (x waagrechter Abstand von der Düse, h(x) Höhe, beides in m). **Wie hoch spritzt das Wasser, und wie weit von der Düse landet es?**

[[Klick]]

[[Animation qfbrunnen]]

| x in m | h(x) in m |
| 0 | 0 |
| 1 | 1,5 |
| 2 | 2 |
| 3 | 1,5 |
| 4 | 0 |

Das Wasser steigt bis 2 m Höhe und landet 4 m von der Düse entfernt. Die Werte sind symmetrisch: h(1) = h(3) = 1,5. So einen Bogen nennt man **Parabel**. Die Funktion heißt **quadratische Funktion**, weil x quadriert vorkommt.

In diesem Lernpfad lernst du, wie die Parameter a, b und c die Parabel formen und wie du den höchsten oder tiefsten Punkt findest.""")

T('Die Normalparabel', """Die einfachste quadratische Funktion ist f(x) = x². **Wie sieht ihr Graph aus, und woran erkennst du sie in einer Tabelle?**

[[Klick]]

| x | [[+]] f(x) = x² |
| −3 | 9 |
| −2 | 4 |
| −1 | 1 |
| 0 | 0 |
| 1 | 1 |
| 2 | 4 |
| 3 | 9 |

[[Klick]]

[[Bild qf-normal]]

Der Graph heißt **Normalparabel**. Er ist symmetrisch zur y-Achse, weil zum Beispiel (−2)² = 2² = 4 ist. Sein tiefster Punkt ist der **Scheitel** S = (0 | 0).

Bei einer linearen Funktion wächst f(x) bei jedem Schritt um dasselbe k. Bei x² ist das anders:

[[Bild qf-zuwachs]]

> **Quadratische Funktion**
> f(x) = a · x² + b · x + c mit a ≠ 0
> In Worten: x kommt höchstens quadriert vor, und die Zahl vor x² ist nicht 0. Der Graph ist eine Parabel.

In einer Tabelle mit gleich großen x-Schritten erkennst du eine quadratische Funktion daran, dass die Zuwächse selbst gleichmäßig wachsen oder fallen.""")

T('Der Parameter a', """Vor x² kann eine Zahl stehen, zum Beispiel 2 · x² oder −x². **Was bewirkt der Parameter a in f(x) = a · x²?**

[[Klick]]

| x | x² | [[+]] 2 · x² | [[++]] 0,5 · x² |
| 0 | 0 | 0 | 0 |
| 1 | 1 | 2 | 0,5 |
| 2 | 4 | 8 | 2 |
| 3 | 9 | 18 | 4,5 |

[[Klick]]

Bei 2 · x² sind alle Werte doppelt so groß wie bei x²: Die Parabel steigt schneller und wird schmaler. Bei 0,5 · x² sind sie halb so groß: Die Parabel wird breiter. Bei −x² dreht sich das Vorzeichen um: Die Parabel ist nach unten offen.

[[Bild qf-a]]

[[Animation qfac]]

> **Der Parameter a**
> a > 0: nach oben offen. a < 0: nach unten offen.
> a größer als 1 oder kleiner als −1: schmaler als die Normalparabel. a zwischen −1 und 1: breiter.
> In Worten: Das Vorzeichen von a entscheidet über die Öffnung, der Betrag von a über die Breite.""")

T('Der Parameter c', """Jetzt kommt zu x² noch eine Zahl dazu, zum Beispiel x² + 2 oder x² − 3. **Wie verändert c die Parabel in f(x) = a · x² + c?**

[[Klick]]

| x | x² | [[+]] x² + 2 | [[++]] x² − 3 |
| 0 | 0 | 2 | −3 |
| 1 | 1 | 3 | −2 |
| 2 | 4 | 6 | 1 |
| 3 | 9 | 11 | 6 |

[[Klick]]

Jeder Wert ist um 2 größer bzw. um 3 kleiner. Die ganze Parabel wird nach oben bzw. nach unten verschoben, ihre Form bleibt gleich.

[[Bild qf-c]]

> **Der Parameter c**
> f(x) = a · x² + c hat den Scheitel S = (0 | c).
> In Worten: c verschiebt die Parabel senkrecht, c > 0 nach oben, c < 0 nach unten. Die Form bestimmt weiterhin a.

**Achtung bei den Namen:** In Maturaaufgaben zu Potenzfunktionen heißt die Verschiebung oft b, also f(x) = a · x² + b. Gemeint ist dasselbe: der Funktionswert bei x = 0.""")

A('Übung 1: Die Parameter a und c', ['m3-qf1-zuord', 'm3-qf1-tabelle', 'm3-qf1-luecke', 'm3-qf1-ablesen'])

T('Scheitel und Symmetrieachse', """Zurück zum Springbrunnen mit h(x) = −0,5 · x² + 2 · x. Hier kommt auch ein Glied mit x vor, der Scheitel liegt nicht auf der y-Achse. **Wie findest du den höchsten Punkt, ohne eine lange Tabelle zu rechnen?**

[[Klick]]

[[Bild qf-scheitel]]

Das Wasser ist bei x = 0 und bei x = 4 auf der Höhe 0. Weil die Parabel symmetrisch ist, liegt der Scheitel genau in der Mitte:

~ xₛ = [[0 + 4 | 2]] = 2
~ h(2) = −0,5 · 2² + 2 · 2 = 2

Der Scheitel ist S = (2 | 2), die Symmetrieachse ist die senkrechte Gerade x = 2.

> **Scheitel mit Symmetrie**
> Der Scheitel liegt in der Mitte zwischen zwei Stellen mit gleichem Funktionswert.
> In Worten: Zwei Stellen mit gleicher Höhe suchen, die Mitte nehmen und einsetzen.

Für eine Formel nimmst du die zwei Stellen, an denen f(x) = a · x² + b · x + c den Wert c hat. Das Herausheben kennst du von den quadratischen Gleichungen:

~ a · x² + b · x + c = c | − c
~ a · x² + b · x = 0
~ x · (a · x + b) = 0
~ x₁ = 0, x₂ = −[[b | a]]

Die Mitte von 0 und −[[b | a]] ist die Hälfte davon:

> **Scheitelformel**
> xₛ = −[[b | 2 · a]] und yₛ = f(xₛ)
> In Worten: Die x-Koordinate des Scheitels ist −b durch 2a. Die y-Koordinate bekommst du durch Einsetzen.

Beim Springbrunnen ist a = −0,5 und b = 2, das ergibt wie oben:

~ xₛ = −[[2 | 2 · (−0,5)]] = −[[2 | −1]] = 2

**Mit Technologie:** In GeoGebra (CAS) definierst du h(x):=-0.5x^2+2x. Löse(h(x)=0) liefert {x = 0, x = 4}, die Mitte ist 2, und h(2) liefert 2. Als Schnelltrick zeigt Extremum(h) den Scheitel (2, 2) direkt. Im TI-Nspire (Calculator) schreibst du Define h(x)=-0.5x^2+2x, dann solve(h(x)=0,x) und h(2). In der Graphs-Applikation findest du den Scheitel unter Menü, Graph analysieren, Maximum (bei einer nach oben offenen Parabel Minimum).""")

T('Der Parameter b', """In f(x) = a · x² + b · x + c gibt es noch den Parameter b. **Was passiert mit der Parabel, wenn du b veränderst?**

[[Klick]]

[[Animation qfabc]]

Setz x = 0 ein: f(0) = a · 0² + b · 0 + c = c. Der Punkt (0 | c) liegt also immer auf der Parabel, egal wie a und b gewählt sind. Ändert sich b, wandert der Scheitel nach links oder rechts und dabei auch nach oben oder unten. Öffnung und Breite bleiben gleich, die bestimmt a.

| Parameter | am Graphen |
| a | Öffnung (Vorzeichen) und Breite |
| b | Lage des Scheitels links oder rechts der y-Achse |
| c | Schnittpunkt mit der y-Achse bei y = c |

> **Die Parameter am Graphen**
> c = f(0): Dort schneidet die Parabel die y-Achse.
> b = 0: Der Scheitel liegt auf der y-Achse. Sonst liegt er links oder rechts davon.
> In Worten: c liest du an der y-Achse ab, das Vorzeichen von a an der Öffnung, die Lage des Scheitels hängt von a und b ab.

**Kurz nachgedacht:** Eine nach oben offene Parabel hat ihren Scheitel rechts von der y-Achse. Welches Vorzeichen hat b?

[[Klick]]

Es gilt xₛ = −[[b | 2 · a]] > 0 und a > 0. Das geht nur, wenn b negativ ist, so wie bei f(x) = x² − 4 · x + 3 mit dem Scheitel (2 | −1). Liegt der Scheitel rechts der y-Achse, haben a und b verschiedene Vorzeichen, liegt er links, haben sie dasselbe Vorzeichen.""")

A('Übung 2: Scheitel und Parameter', ['m3-qf2-scheitel', 'm3-qf2-brunnen', 'm3-qf2-vorzeichen', 'm3-qf2-2aus5'])

T('Parameter aus Punkten bestimmen', """Ein Torbogen hat die Form einer Parabel. Er ist unten 40 m breit und in der Mitte 10 m hoch. Das Koordinatensystem liegt so, dass die y-Achse durch die Mitte geht.

[[Bild qf-bogen]]

**Wie lautet die Funktionsgleichung des Bogens, und wie breit ist er in 4 m Höhe?**

[[Klick]]

Der Scheitel liegt auf der y-Achse, also ist b = 0 und f(x) = a · x² + c. Der Scheitel (0 | 10) liefert c = 10. Der rechte Fußpunkt (20 | 0) liefert a:

~ a · 20² + 10 = 0
~ 400 · a + 10 = 0 | − 10
~ 400 · a = −10 | : 400
~ a = −0,025

Der Bogen hat die Gleichung f(x) = −0,025 · x² + 10. In 4 m Höhe gilt f(x) = 4:

~ −0,025 · x² + 10 = 4 | − 10
~ −0,025 · x² = −6 | : (−0,025)
~ x² = 240 | ±√
~ x₁ ≈ −15,49, x₂ ≈ 15,49

[[Bild qf-l-bogen]]

In 4 m Höhe ist der Bogen 2 · 15,49 ≈ 31 m breit.

> **Parameter bestimmen**
> Jeder bekannte Punkt liefert eine Gleichung: Koordinaten in f(x) einsetzen.
> In Worten: Du brauchst so viele Punkte, wie Parameter unbekannt sind. Für a · x² + c sind das zwei.

**Mit Technologie:** In GeoGebra (CAS) schreibst du f(x):=a*x^2+c und dann Löse({f(0)=10, f(20)=0},{a,c}). Im TI-Nspire (Calculator) lautet der Befehl solve(c=10 and a*20^2+c=0,{a,c}). So kannst du auch a · x² + b · x + c aus drei Punkten bestimmen, mit drei Gleichungen.""")

A('Übung 3: Funktionsgleichungen aufstellen', ['m3-qf3-punkte', 'm3-qf3-tunnel', 'm3-qf3-kugel'])

T('Das Wichtigste auf einen Blick', """[[Bild qf-ueberblick]]

> **Quadratische Funktion**
> f(x) = a · x² + b · x + c mit a ≠ 0, der Graph ist eine Parabel.
> Scheitel: xₛ = −[[b | 2 · a]], yₛ = f(xₛ). Die Symmetrieachse ist die senkrechte Gerade durch den Scheitel.

| Parameter | Wirkung |
| a > 0 bzw. a < 0 | nach oben bzw. nach unten offen |
| a größer als 1 oder kleiner als −1 | schmaler als die Normalparabel |
| a zwischen −1 und 1 | breiter als die Normalparabel |
| b = 0 | Scheitel auf der y-Achse |
| c | Schnittpunkt mit der y-Achse, denn f(0) = c |

Der Scheitel liegt immer in der Mitte zwischen zwei Stellen mit gleichem Funktionswert. Parameter bestimmst du, indem du bekannte Punkte einsetzt.""")

A('Selbsttest', ['m3-qf-st-zuord', 'm3-qf-st-luecke', 'm3-qf-st-scheitel', 'm3-qf-st-feuer'])
PFADE.append({'id': 'v-m3-qf-graph', 'm': 3, 'v': 2, 'neu': 'Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Springbrunnen (Animation), Normalparabel und Zuwächse, Wirkung von a und c (Animation), Scheitel mit Symmetrie und Scheitelformel, Wirkung von b (Animation), Parameter aus Punkten bestimmen (Torbogen).',
              'titel': 'Quadratische Funktionen: Graph und Parameter',
              'beschr': 'Ein Springbrunnen spritzt im Bogen: Normalparabel, Wirkung der Parameter a, b und c, Scheitel und Symmetrieachse, Funktionsgleichung aus Punkten bestimmen, '
                        'mit Technologie (FA 3.1–3.3, FA 4.1, FA 4.3). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# Q2  Quadratische Funktionen 2: Nullstellen, Diskriminante und Anwendungen (FA 4.3, FA 4.4, FA 1.5), Johannes 27.12.2026, 11:39
#     („Quadratische Fkt. - da kannst du Querverbindungen zu Diskriminante machen“). Querverbindung zum Lernpfad
#     „Lösungsfälle und Parameter“ (v-m3-qg-faelle) und zur M8-Animation parabel. Eigene Kontexte, Bilder und Zahlen.
#     Roter Faden: Tim springt vom 3-m-Brett, h(t) ≈ 3 + 2 · t − 5 · t² (Animation qfsprung, patch157).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Tim springt im Freibad vom 3-m-Brett. Er stößt sich nach oben ab, für seine Höhe über dem Wasser gilt h(t) ≈ 3 + 2 · t − 5 · t² (t in s, h(t) in m). **Wann taucht Tim ins Wasser ein?**

[[Klick]]

[[Animation qfsprung]]

| t in s | h(t) in m |
| 0 | 3 |
| 0,2 | 3,2 |
| 0,4 | 3 |
| 0,6 | 2,4 |
| 0,8 | 1,4 |
| 1 | 0 |

Nach 1 s ist Tim auf der Höhe 0, also an der Wasseroberfläche. Gesucht war eine Stelle mit h(t) = 0, eine **Nullstelle**.

In diesem Lernpfad lernst du, wie du Nullstellen berechnest, wie dir die Diskriminante ihre Anzahl verrät und wie du mit quadratischen Funktionen Schnittpunkte und größte Werte findest.""")

T('Nullstellen berechnen', """Nicht immer hilft eine Tabelle. **Wie berechnest du die Nullstellen von h(t) = 3 + 2 · t − 5 · t²?**

[[Klick]]

Du setzt h(t) = 0 und löst die quadratische Gleichung, zum Beispiel mit der kleinen Lösungsformel:

~ −5 · t² + 2 · t + 3 = 0 | : (−5)
~ t² − 0,4 · t − 0,6 = 0
~ t₁,₂ = 0,2 ± √(0,04 + 0,6)
~ t₁,₂ = 0,2 ± 0,8
~ t₁ = 1, t₂ = −0,6

Mit der großen Lösungsformel geht es ohne Dividieren, hier mit a = −5, b = 2 und c = 3:

~ t₁,₂ = [[−2 ± √(4 + 60) | −10]] = [[−2 ± 8 | −10]]
~ t₁ = [[−2 − 8 | −10]] = 1, t₂ = [[−2 + 8 | −10]] = −0,6

Tim taucht nach 1 s ein. Die zweite Nullstelle t = −0,6 liegt vor dem Absprung, sie passt nicht zum Kontext.

> **Nullstellen**
> Die Nullstellen von f sind die Lösungen der Gleichung f(x) = 0.
> In Worten: An den Nullstellen schneidet oder berührt der Graph die x-Achse, die Punkte heißen (x | 0).

Der Scheitel liegt genau in der Mitte zwischen den Nullstellen: tₛ = [[−0,6 + 1 | 2]] = 0,2 und h(0,2) = 3,2. Tim ist nach 0,2 s am höchsten, 3,2 m über dem Wasser.

Die große Formel zeigt diese Mitte sofort, wenn du den Bruch aufteilst:

~ x₁,₂ = −[[b | 2 · a]] ± [[√(b² − 4 · a · c) | 2 · a]]

Der erste Teil ist die Scheitelstelle, hier mit a = −5 und b = 2:

~ xₛ = −[[b | 2 · a]] = −[[2 | −10]] = 0,2

Die beiden Nullstellen liegen gleich weit links und rechts davon.

| Funktion | [[+]] schnellster Weg zu den Nullstellen |
| f(x) = x² − 9 (kein Glied mit x) | x² = 9, also x = ±3 |
| f(x) = x² − 5 · x (keine Zahl ohne x) | x herausheben: x · (x − 5) = 0, also x = 0 oder x = 5 |
| f(x) = x² − x − 6 (alle Glieder) | Lösungsformel: x = 3 oder x = −2 |

[[Klick]]

**Mit Technologie:** In GeoGebra (CAS) definierst du h(t):=3+2t-5t^2 und schreibst Löse(h(t)=0). Das liefert {t = −0.6, t = 1}. Im Grafik-Fenster zeigt Nullstelle(h) die Punkte direkt. Im TI-Nspire (Calculator) schreibst du Define h(t)=3+2t-5t^2 und solve(h(t)=0,t). In der Graphs-Applikation findest du sie unter Menü, Graph analysieren, Nullstelle.""")

T('Wie viele Nullstellen?', """Eine Parabel kann die x-Achse zweimal schneiden, sie nur berühren oder gar nicht treffen. **Wie erkennst du die Anzahl der Nullstellen, ohne fertig zu rechnen?**

[[Klick]]

[[Bild qf-drei]]

Entscheidend ist die Zahl unter der Wurzel, die **Diskriminante** D. Du kennst sie aus dem Lernpfad „Lösungsfälle und Parameter“. Dort hat sie die Lösungen einer Gleichung gezählt, hier zählt sie die Schnittpunkte mit der x-Achse.

| Funktion | [[+]] Diskriminante und Nullstellen |
| x² − 4 · x + 3 | D = (−2)² − 3 = 1 > 0: zwei Nullstellen, 1 und 3 |
| x² − 4 · x + 4 | D = 4 − 4 = 0: eine Nullstelle, 2 |
| x² − 4 · x + 5 | D = 4 − 5 = −1 < 0: keine Nullstelle |

[[Klick]]

> **Diskriminante und Graph**
> D > 0: zwei Nullstellen, der Graph schneidet die x-Achse zweimal.
> D = 0: eine Nullstelle, der Scheitel liegt auf der x-Achse.
> D < 0: keine Nullstelle, der Graph liegt ganz über oder ganz unter der x-Achse.
> In Worten: Die Diskriminante verrät, wie oft die Parabel die x-Achse trifft.

Probier es aus: Verändere a, b und c und beobachte D und die Nullstellen. Die Animation verwendet die große Formel D = b² − 4ac, das Vorzeichen von D ist bei beiden Formeln gleich.

[[Animation parabel]]

Am Graphen geht es auch ohne Rechnung: Ist die Parabel nach oben offen und liegt ihr Scheitel unter der x-Achse, gibt es zwei Nullstellen. Liegt der Scheitel darüber, gibt es keine.""")

A('Übung 1: Nullstellen und Diskriminante', ['m3-qf4-null', 'm3-qf4-anzahl', 'm3-qf4-zuord', 'm3-qf4-turm'])

T('Parameter und Nullstellen', """Gegeben ist f(x) = x² + 2 · x + c. **Für welche Werte von c hat f zwei, eine oder keine Nullstelle?**

[[Klick]]

Mit der kleinen Lösungsformel (p = 2, q = c) ist die Diskriminante:

~ D = 1² − c = 1 − c

| c | [[+]] Diskriminante | [[++]] Nullstellen |
| c < 1 | D > 0 | zwei |
| c = 1 | D = 0 | eine, x = −1 |
| c > 1 | D < 0 | keine |

[[Klick]]

[[Bild qf-cparam]]

Am Graphen ist das gut zu sehen: c verschiebt die Parabel nach oben oder unten. Bei c = 1 berührt der Scheitel (−1 | 0) gerade die x-Achse.

> **Parameter bestimmen**
> Für genau eine Nullstelle setzt du D = 0 und löst nach dem Parameter.
> In Worten: Die Grenze zwischen zwei und keiner Nullstelle ist der Fall, in dem der Scheitel auf der x-Achse liegt.""")

T('Parabel und Gerade', """Ein Golfball wird am Fuß eines Hangs abgeschlagen. Seine Flugbahn ist h(x) = −0,05 · x² + x, der Hang steigt gleichmäßig an: g(x) = 0,2 · x (x waagrechte Entfernung, Höhen in m).

[[Bild qf-hang]]

**Wo landet der Ball am Hang?**

[[Klick]]

Im Schnittpunkt sind beide Höhen gleich, also setzt du h(x) = g(x):

~ −0,05 · x² + x = 0,2 · x | − 0,2 · x
~ −0,05 · x² + 0,8 · x = 0 | · (−20)
~ x² − 16 · x = 0
~ x · (x − 16) = 0
~ x₁ = 0, x₂ = 16

x = 0 ist der Abschlag. Der Ball landet bei x = 16 in der Höhe g(16) = 3,2 m, also im Punkt (16 | 3,2).

[[Bild qf-l-hang]]

Wie viele Schnittpunkte eine Parabel mit einer Geraden hat, verrät wieder die Diskriminante der Gleichung f(x) = g(x):

[[Bild qf-geraden]]

| Gerade g(x) | [[+]] Gleichung x² = g(x) und Schnittpunkte |
| 2 · x + 3 | x² − 2 · x − 3 = 0, D = 4 > 0: zwei Schnittpunkte, bei x = −1 und x = 3 |
| 2 · x − 1 | x² − 2 · x + 1 = 0, D = 0: ein Berührpunkt bei x = 1, die Gerade ist eine Tangente |
| 2 · x − 2 | x² − 2 · x + 2 = 0, D = −1 < 0: kein Schnittpunkt |

[[Klick]]

> **Schnittpunkte von Parabel und Gerade**
> Setze f(x) = g(x), bring alles auf eine Seite und löse die quadratische Gleichung. Die y-Koordinate bekommst du durch Einsetzen.
> In Worten: D > 0 zwei Schnittpunkte, D = 0 ein Berührpunkt (die Gerade ist eine Tangente), D < 0 kein Schnittpunkt.

**Mit Technologie:** In GeoGebra (CAS) liefert Löse(h(x)=g(x)) die Stellen {x = 0, x = 16}, im Grafik-Fenster zeigt Schneide(h, g) die Punkte. Im TI-Nspire schreibst du solve(h(x)=g(x),x), in der Graphs-Applikation findest du die Punkte unter Menü, Graph analysieren, Schnittpunkt.""")

A('Übung 2: Parameter und Schnittpunkte', ['m3-qf5-param', 'm3-qf5-schnitt', 'm3-qf5-luecke', 'm3-qf5-hang'])

T('Größter Wert: das Gehege an der Mauer', """Für Hühner soll an einer Mauer ein rechteckiges Gehege entstehen. Es gibt 40 m Zaun, an der Mauer braucht man keinen.

[[Bild qf-mauer]]

**Wie lang müssen die Seiten sein, damit das Gehege möglichst groß wird?**

[[Klick]]

Sind die beiden Seiten quer zur Mauer je x Meter lang, bleiben für die Seite parallel zur Mauer 40 − 2 · x Meter. Die Fläche ist

~ A(x) = x · (40 − 2 · x) = −2 · x² + 40 · x

Das ist eine nach unten offene Parabel, ihr Scheitel ist der höchste Punkt. Die Nullstellen sind x = 0 und x = 20 (dann ist das Gehege nur ein Strich), der Scheitel liegt in der Mitte:

~ xₛ = 10
~ A(10) = 10 · 20 = 200

[[Bild qf-mauer-graph]]

Die Seiten quer zur Mauer sind 10 m lang, die Seite parallel zur Mauer 20 m. Das Gehege hat dann 200 m².

> **Größter oder kleinster Wert**
> Der größte Wert einer nach unten offenen Parabel (oder der kleinste einer nach oben offenen) ist die y-Koordinate des Scheitels.
> In Worten: Größte Fläche, größter Gewinn, größte Höhe: Scheitel suchen.""")

A('Übung 3: Anwendungen', ['m3-qf6-mauer', 'm3-qf6-gewinn', 'm3-qf6-2aus5'])

T('Das Wichtigste auf einen Blick', """[[Bild qf-null-ueberblick]]

> **Nullstellen einer quadratischen Funktion**
> f(x) = 0 lösen: Wurzelziehen (ohne x-Glied), Herausheben (ohne Zahl) oder Lösungsformel.
> Der Scheitel liegt in der Mitte zwischen den Nullstellen.

| Diskriminante | Nullstellen und Graph |
| D > 0 | zwei, der Graph schneidet die x-Achse zweimal |
| D = 0 | eine, der Scheitel liegt auf der x-Achse |
| D < 0 | keine, der Graph liegt ganz über oder ganz unter der x-Achse |

| Aufgabe | So gehst du vor |
| Schnittpunkte mit einer Geraden | f(x) = g(x) setzen und lösen |
| genau eine Nullstelle | D = 0 setzen und nach dem Parameter lösen |
| größter oder kleinster Wert | Scheitel berechnen |

Prüfe Lösungen immer im Kontext: Eine negative Zeit oder eine negative Länge passt meistens nicht.""")

A('Selbsttest', ['m3-qf-st2-anzahl', 'm3-qf-st2-luecke', 'm3-qf-st2-schnitt', 'm3-qf-st2-freistoss'])
PFADE.append({'id': 'v-m3-qf-null', 'm': 3, 'v': 3, 'neu': 'Fassung 3: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 2: Nullstellen auch mit der großen Lösungsformel, die Scheitelstelle −b : (2a) als Mitte der großen Formel.',
              'titel': 'Quadratische Funktionen: Nullstellen und Anwendungen',
              'beschr': 'Tim springt vom 3-m-Brett: Nullstellen berechnen und im Kontext deuten, Anzahl der Nullstellen mit der Diskriminante, Parameter für genau eine Nullstelle, '
                        'Schnittpunkte von Parabel und Gerade, größte Fläche und größter Gewinn mit dem Scheitel (FA 4.3, FA 4.4, FA 1.5). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# I  Indirekte Proportionalität (FA 3.4, FA 3.2), Johannes 27.12.2026, 11:39 („Indirekte Proportionalitätsfkt.“).
#     Roter Faden: Tanzfläche mit 24 m², y = 24 : x (Animation iprechteck, patch158). Eigene Kontexte, Bilder und Zahlen.
#     Querverbindungen: Fahrzeit t(v) = 100 : v (bis 27.12. im Lernpfad Grundlagen), Physik (Boyle-Mariotte).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Für das Schulfest wird eine rechteckige Tanzfläche aufgebaut. Sie soll genau 24 m² groß sein. Ist sie x Meter breit, dann ist sie y Meter lang. **Wie hängt die Länge von der Breite ab?**

[[Klick]]

[[Animation iprechteck]]

| Breite x in m | Länge y in m |
| 1 | 24 |
| 2 | 12 |
| 3 | 8 |
| 4 | 6 |
| 6 | 4 |
| 8 | 3 |
| 12 | 2 |

Das Produkt ist immer gleich: x · y = 24. Also ist y = [[24 | x]]. Je breiter die Tanzfläche, desto kürzer ist sie, und zwar im selben Verhältnis: doppelte Breite, halbe Länge.

Solche Zusammenhänge heißen **indirekt proportional**. In diesem Lernpfad lernst du, wie du sie an Tabelle, Formel und Graph erkennst und wie du mit ihnen rechnest.""")

T('Direkt oder indirekt proportional?', """Direkt proportionale Zusammenhänge kennst du schon, zum Beispiel beim Einkaufen: doppelte Menge, doppelter Preis. **Woran erkennst du an einer Tabelle, ob ein Zusammenhang direkt oder indirekt proportional ist?**

[[Klick]]

[[Bild ip-faktor]]

Bei der Tanzfläche gilt: Wird x verdoppelt, dann wird y halbiert. Von x = 2 zu x = 4 sinkt y von 12 auf 6, von x = 4 zu x = 8 noch einmal auf die Hälfte, von 6 auf 3. Wird x verdreifacht (von 1 auf 3), dann wird y durch 3 dividiert (von 24 auf 8).

| direkt proportional | indirekt proportional |
| x mal 2, dann y mal 2 | x mal 2, dann y durch 2 |
| y : x bleibt gleich | x · y bleibt gleich |
| Formel y = k · x | Formel y = a : x |
| Graph: Gerade durch den Ursprung | Graph: Hyperbel |

Probe in der Tabelle der Tanzfläche: 1 · 24 = 2 · 12 = 3 · 8 = 4 · 6 = 24.

> **Indirekte Proportionalität**
> ~ f(x) = [[a | x]] = a · x⁻¹
> Dabei ist a eine feste Zahl, a ≠ 0, und x ≠ 0.
> In Worten: Wird x mit einem Faktor multipliziert, dann wird f(x) durch denselben Faktor dividiert. Das Produkt x · f(x) = a ist immer gleich.

Die Schreibweise a · x⁻¹ zeigt: Die indirekte Proportionalität ist eine **Potenzfunktion** mit der Hochzahl −1, denn x⁻¹ = [[1 | x]].""")

A('Übung 1: Erkennen und berechnen', ['m3-ip1-tabelle', 'm3-ip1-erkennen', 'm3-ip1-faktor', 'm3-ip1-kontext'])

T('Der Graph: eine Hyperbel', """Wie sieht der Graph von f(x) = [[6 | x]] aus, wenn auch negative Zahlen für x erlaubt sind? **Was passiert bei x = 0?**

[[Klick]]

| x | [[+]] f(x) = 6 : x |
| −6 | −1 |
| −2 | −3 |
| −1 | −6 |
| 1 | 6 |
| 2 | 3 |
| 3 | 2 |
| 6 | 1 |

[[Klick]]

Für x = 0 ist f nicht definiert, denn durch 0 kann man nicht dividieren. Die Definitionsmenge ist darum D = ℝ ∖ {0}, also alle reellen Zahlen ohne 0. Auch f(x) wird nie 0, die Wertemenge ist ebenfalls W = ℝ ∖ {0}. Der Graph besteht aus zwei getrennten Teilen, den **Ästen** der Hyperbel.

[[Bild ip-hyperbel]]

Die Hyperbel schneidet keine der beiden Achsen. Je größer x ist, desto näher kommt f(x) an 0, und je näher x an 0 liegt, desto größer wird der Betrag von f(x). Ist a negativ wie bei g(x) = [[−6 | x]], dann liegen die Äste im 2. und 4. Quadranten.

> **Hyperbel**
> Der Graph von f(x) = [[a | x]] heißt Hyperbel. Für x = 0 ist f nicht definiert.
> In Worten: Für a > 0 liegen die Äste im 1. und 3. Quadranten, für a < 0 im 2. und 4. Quadranten. Die Hyperbel kommt den Achsen beliebig nahe, schneidet sie aber nie. Darum heißen die beiden Achsen **Asymptoten** der Hyperbel.

Probier es aus: Verändere a und beobachte, wo die Äste liegen und wie weit sie vom Ursprung entfernt sind.

[[Animation ipa]]

In Kontexten wie Längen, Zeiten oder Preisen ist x meistens positiv. Dann brauchst du nur den Ast im 1. Quadranten: Für a > 0 fällt er zuerst steil und dann immer flacher.

**Mit Technologie:** In GeoGebra tippst du f(x)=6/x in die Eingabezeile, im TI-Nspire in der Graphs-Applikation f1(x)=6/x. Für x = 0 zeichnen beide nichts.""")

T('a bestimmen und deuten', """Der Graph einer Funktion f(x) = [[a | x]] geht durch den Punkt P = (4 | 1,5). **Wie groß ist a?**

[[Klick]]

Du setzt den Punkt ein: 1,5 = [[a | 4]]. Multiplizieren mit 4 ergibt a = 4 · 1,5 = 6. Kurz: a ist das Produkt der beiden Koordinaten.

~ a = x · f(x) = 4 · 1,5 = 6

[[Bild ip-punkt]]

Im Bild ist das Rechteck unter P eingezeichnet: Es hat den Flächeninhalt 4 · 1,5 = 6, also genau a, wie die Tanzfläche. Besonders einfach ist der Punkt an der Stelle 1: f(1) = [[a | 1]] = a. Der Graph geht also immer durch (1 | a), hier durch (1 | 6).

Im Kontext ist a die feste Gesamtgröße, die aufgeteilt wird:

| Kontext und Formel | [[+]] a bedeutet |
| Tanzfläche: y = 24 : x | Flächeninhalt 24 m² |
| Fahrt über 120 km: t = 120 : v | Länge der Strecke, 120 km |
| Bus um 300 € für x Personen: K = 300 : x | Gesamtkosten, 300 € |

[[Klick]]

> **a bestimmen**
> ~ a = x · f(x)
> In Worten: Multipliziere die beiden Koordinaten eines beliebigen Punktes des Graphen. Der Graph geht immer durch (1 | a).

Ein Beispiel aus dem Alltag: Für 100 km brauchst du bei der Geschwindigkeit v (in km/h) die Fahrzeit t(v) = [[100 | v]] Stunden. Fährst du doppelt so schnell, halbiert sich die Fahrzeit.""")

A('Übung 2: Graph und a', ['m3-ip2-ablesen', 'm3-ip2-punkt', 'm3-ip2-luecke', 'm3-ip2-zuord'])

T('Druck und Volumen', """In einer Spritze sind 60 ml Luft eingeschlossen, der Druck ist 1 bar. Du hältst die Öffnung zu und drückst den Kolben langsam hinein. **Wie groß ist der Druck, wenn die Luft nur noch 20 ml einnimmt?**

[[Klick]]

Bleibt die Temperatur gleich, ist der Druck p indirekt proportional zum Volumen V. Das ist das **Gesetz von Boyle und Mariotte** aus der Physik: p · V bleibt gleich.

~ p · V = 1 · 60 = 60
~ p(V) = [[60 | V]]
~ p(20) = [[60 | 20]] = 3

Auf ein Drittel des Volumens zusammengedrückt, hat die Luft den dreifachen Druck, 3 bar.

[[Bild ip-boyle]]

Vorsicht: Nicht jeder Zusammenhang nach dem Muster „je mehr, desto weniger“ ist indirekt proportional. Ein Wertkartenhandy hat 30 € Guthaben, jeden Tag werden 0,50 € abgebucht. Nach t Tagen ist das Guthaben G(t) = 30 − 0,5 · t.

| t in Tagen | G(t) in € | [[+]] t · G(t) |
| 10 | 25 | 250 |
| 20 | 20 | 400 |
| 30 | 15 | 450 |

[[Klick]]

Je mehr Tage, desto weniger Guthaben, aber das Produkt ändert sich: Bei doppelt so vielen Tagen ist das Guthaben nicht halb so groß. G ist eine lineare Funktion.

> **Indirekt proportional prüfen**
> Prüfe in der Tabelle, ob das Produkt x · y für alle Wertepaare gleich ist.
> In Worten: „Je mehr, desto weniger“ reicht nicht. Doppelt so viel muss genau halb so viel ergeben.""")

A('Übung 3: Anwendungen', ['m3-ip3-spritze', 'm3-ip3-pumpen', 'm3-ip3-prozent', 'm3-ip3-2aus5'])

T('Das Wichtigste auf einen Blick', """[[Bild ip-ueberblick]]

> **Indirekte Proportionalität**
> ~ f(x) = [[a | x]] = a · x⁻¹
> Dabei ist a ≠ 0 und x ≠ 0.
> In Worten: Doppeltes x, halbes f(x). Das Produkt x · f(x) = a ist für jeden Punkt gleich. Der Graph ist eine Hyperbel.

| Frage | So gehst du vor |
| Ist eine Tabelle indirekt proportional? | x · y für alle Wertepaare berechnen: immer gleich? |
| a gesucht | a = x · f(x) mit einem Punkt, oder a = f(1) |
| Wie ändert sich f(x), wenn x mit k multipliziert wird? | f(x) wird durch k dividiert |
| Wo liegen die Äste? | a > 0: 1. und 3. Quadrant, a < 0: 2. und 4. Quadrant |
| Asymptoten | die beiden Achsen: Der Graph kommt ihnen beliebig nahe, schneidet sie aber nie |
| Definitionsmenge | D = ℝ ∖ {0}, denn durch 0 kann man nicht dividieren |

Im Kontext ist a die feste Gesamtgröße, zum Beispiel eine Fläche, eine Strecke oder ein Gesamtpreis.""")

A('Selbsttest', ['m3-ip-st-erkennen', 'm3-ip-st-graph', 'm3-ip-st-luecke', 'm3-ip-st-becken'])
PFADE.append({'id': 'v-m3-ip', 'm': 3, 'v': 4, 'neu': 'Fassung 4: Beispiel Fahrzeit t(v) = 100 : v direkt erklärt (der Lernpfad „Funktionen: Grundlagen“ behandelt keine Funktionstypen mehr). Fassung 3: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 2: Definitionsmenge ℝ ∖ {0} und die Achsen als Asymptoten der Hyperbel.',
              'titel': 'Indirekte Proportionalität',
              'beschr': 'Eine Tanzfläche mit 24 m²: indirekt proportionale Zusammenhänge an Tabelle, Formel und Graph erkennen, die Hyperbel f(x) = a : x, a aus einem Punkt bestimmen und im Kontext deuten, '
                        'Druck und Volumen aus der Physik (FA 3.4, FA 3.2). Etwa 40 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# P  Potenzfunktionen (FA 3.1–3.3), Johannes 27.12.2026, 11:39 („und auch Potenzfkt.“) und 11:45 (F = m · v² : r, F(m), F(v), F(r) skizzieren).
#     Roter Faden am Anfang: Schneekugeln V(r) ≈ 4,19 · r³. Animationen potz, potab (patch159). Eigene Kontexte, Bilder und Zahlen.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Für einen Schneemann rollst du drei Kugeln mit den Radien 1 dm, 2 dm und 3 dm. **Braucht die Kugel mit dem doppelten Radius doppelt so viel Schnee?**

[[Klick]]

[[Bild pot-schnee]]

Für das Volumen einer Kugel gilt (r in dm, V in Liter):

~ V(r) = [[4 | 3]] · π · r³ ≈ 4,19 · r³

| r in dm | V(r) in l |
| 1 | 4,2 |
| 2 | 33,5 |
| 3 | 113,1 |
| 4 | 268,1 |

Doppelter Radius heißt nicht doppelt so viel Schnee, sondern 2³ = 8-mal so viel: 33,5 : 4,19 ≈ 8. Dreifacher Radius ergibt 3³ = 27-mal so viel.

Funktionen wie V(r) = 4,19 · r³ heißen **Potenzfunktionen**: Die Variable steht in einer Potenz mit fester Hochzahl. In diesem Lernpfad lernst du ihre Graphen kennen, die Wirkung der Parameter a und b, und wie du Formeln mit mehreren Größen wie F = [[m · v² | r]] als Funktionen liest.""")

T('Hochzahlen und Graphen', """Bei einer Potenzfunktion f(x) = a · xᶻ bestimmt die Hochzahl z die Form des Graphen. Für die Matura sind die ganzen Zahlen außer 0 und z = [[1 | 2]] wichtig. **Wie sehen die Graphen für a = 1 aus?**

[[Klick]]

[[Animation potz]]

Zur Erinnerung an die Potenzregeln: x⁻¹ = [[1 | x]], x⁻² = [[1 | x²]] und x[[^1/2]] = √x. Die indirekte Proportionalität aus dem letzten Lernpfad ist also die Potenzfunktion mit z = −1.

[[Bild pot-typen]]

| Hochzahl z | [[+]] Graph und Eigenschaften |
| 1 | Gerade durch den Ursprung |
| 2, 4, … (gerade) | U-Form wie eine Parabel, symmetrisch zur y-Achse |
| 3, 5, … (ungerade) | steigt überall, symmetrisch zum Ursprung |
| −1, −3, … | zwei Äste im 1. und 3. Quadranten, symmetrisch zum Ursprung |
| −2, −4, … | zwei Äste über der x-Achse, symmetrisch zur y-Achse |
| ½ | Wurzelfunktion √x, nur für x ≥ 0 definiert |

[[Klick]]

> **Potenzfunktion**
> ~ f(x) = a · xᶻ
> Dabei ist z eine ganze Zahl ungleich 0 oder z = [[1 | 2]].
> In Worten: Gerade Hochzahl, symmetrisch zur y-Achse. Ungerade Hochzahl, symmetrisch zum Ursprung. Negative Hochzahl, für x = 0 nicht definiert. Für a = 1 geht jeder Graph durch (1 | 1).""")

A('Übung 1: Hochzahlen und Graphen', ['m3-pot1-tabelle', 'm3-pot1-zuord', 'm3-pot1-luecke', 'm3-pot1-faktor'])

T('Die Parameter a und b', """Oft kommen zur Potenz noch ein Faktor a und eine Zahl b dazu: f(x) = a · xᶻ + b. **Wie verändern a und b den Graphen?**

[[Klick]]

[[Animation potab]]

| Parameter | Wirkung auf den Graphen von xᶻ |
| a größer als 1 oder kleiner als −1 | gestreckt, steiler |
| a zwischen −1 und 1 | gestaucht, flacher |
| a negativ | zusätzlich an der x-Achse gespiegelt |
| b positiv | um b nach oben verschoben |
| b negativ | um den Betrag von b nach unten verschoben |

Bei positiver Hochzahl ist f(0) = a · 0ᶻ + b = b: Der Graph schneidet die y-Achse im Punkt (0 | b). Bei negativer Hochzahl gibt es f(0) nicht. Dann kommt der Graph der waagrechten Geraden y = b beliebig nahe.

> **Parameter a und b**
> ~ f(x) = a · xᶻ + b
> In Worten: a streckt oder staucht den Graphen in y-Richtung und spiegelt ihn bei a < 0 an der x-Achse. b verschiebt ihn nach oben oder unten.

Das kennst du von den quadratischen Funktionen a · x² + c: Dort heißt die Verschiebung c, in Maturaaufgaben zu Potenzfunktionen meistens b.""")

T('a und b bestimmen und deuten', """Eine Pizzeria berechnet den Preis ihrer runden Pizzen aus dem Durchmesser d (in cm): P(d) = a · d² + b (P in €). **Wie findest du a und b aus dem Graphen, und was bedeuten sie?**

[[Klick]]

[[Bild pot-pizza]]

Der Graph beginnt bei (0 | 2), also ist b = P(0) = 2. Den Faktor a bestimmst du mit einem zweiten Punkt, zum Beispiel (30 | 11):

~ a · 30² + 2 = 11 | − 2
~ 900 · a = 9 | : 900
~ a = 0,01

Also ist P(d) = 0,01 · d² + 2. Probe mit (40 | 18): 0,01 · 1 600 + 2 = 18.

Im Kontext ist b = 2 € ein Grundpreis, der bei jeder Pizza gleich ist, zum Beispiel für Karton und Arbeit. Der Rest, 0,01 · d², wächst mit d², also mit der Fläche der Pizza. Bei doppeltem Durchmesser ist die Fläche viermal so groß, der Preis aber nur dreimal (P(20) = 6, P(40) = 18), weil der Grundpreis gleich bleibt.

> **a und b bestimmen**
> Bei positiver Hochzahl ist b = f(0). Den Faktor a findest du, indem du einen zweiten Punkt einsetzt.
> In Worten: Erst b ablesen, dann einen Punkt einsetzen und nach a lösen.""")

A('Übung 2: Parameter a und b', ['m3-pot2-graph', 'm3-pot2-luecke', 'm3-pot2-torte', 'm3-pot2-2aus5'])

T('Formeln mit mehreren Größen', """Fährt ein Auto durch eine Kurve, braucht es eine Kraft zum Mittelpunkt der Kurve, die Zentripetalkraft. Für ein Auto mit der Masse m (in kg) und der Geschwindigkeit v (in m/s) auf einer Kreisbahn mit dem Radius r (in m) gilt für diese Kraft (in N):

~ F = [[m · v² | r]]

**Wie hängt F von m, von v und von r ab?**

[[Klick]]

Du wählst eine Größe als Variable und hältst alle anderen fest. Die festen Größen nennt man Parameter. Mit m = 1 000 kg, v = 20 m/s und r = 100 m ist

~ F = [[1 000 · 400 | 100]] = 4 000 N

Lässt man nur eine Größe variieren und behält die anderen beiden Werte, entstehen drei Funktionen:

| Variable | [[+]] Funktion und Typ |
| m | F(m) = 4 · m, linear (Hochzahl 1) |
| v | F(v) = 10 · v², quadratisch (Hochzahl 2) |
| r | F(r) = 400 000 : r, indirekt proportional (Hochzahl −1) |

[[Klick]]

> **Formel als Funktion**
> Eine Größe ist die Variable, alle anderen Größen sind fest (Parameter).
> Wie die Variable in der Formel vorkommt, bestimmt den Funktionstyp:
> | Variable x kommt vor als | Funktionstyp |
> | k · x + d | linear |
> | a · x² | quadratisch |
> | a : x | indirekt proportional |
> | a · xᶻ | Potenzfunktion mit Hochzahl z |

Für Skizzen reichen die Grundformen. Weil m, v und r positiv sind, brauchst du nur den 1. Quadranten:

[[Bild pot-zentri]]

An der Hochzahl siehst du sofort, was passiert, wenn sich eine Größe ändert:

| Änderung | [[+]] Wirkung auf F |
| doppelte Masse | doppelte Kraft, 2¹ = 2 |
| doppelte Geschwindigkeit | vierfache Kraft, 2² = 4 |
| doppelter Radius | halbe Kraft, 2⁻¹ = 0,5 |

[[Klick]]

> **Faktoren bei Potenzfunktionen**
> ~ f(k · x) = a · (k · x)ᶻ = kᶻ · f(x)
> In Worten: Wird die Variable mit k multipliziert, dann wird f(x) = a · xᶻ mit kᶻ multipliziert. Das gilt nur ohne b.

Darum sind zu schnelle Kurvenfahrten gefährlich: 20 % mehr Geschwindigkeit brauchen 1,2² = 1,44, also 44 % mehr Kraft.""")

A('Übung 3: Formeln mit mehreren Größen', ['m3-pot3-zentri', 'm3-fg3-energie', 'm3-pot3-zylinder', 'm3-pot3-pendel', 'm3-pot3-lampe'])

T('Das Wichtigste auf einen Blick', """[[Bild pot-typen]]

> **Potenzfunktionen**
> ~ f(x) = a · xᶻ + b
> Dabei ist z eine ganze Zahl ungleich 0 oder z = [[1 | 2]].
> In Worten: z bestimmt die Form, a streckt, staucht oder spiegelt, b verschiebt nach oben oder unten.

| Frage | So gehst du vor |
| Form des Graphen | Hochzahl ansehen: gerade, ungerade, negativ oder ½ |
| b gesucht (Hochzahl positiv) | b = f(0) ablesen |
| a gesucht | einen zweiten Punkt einsetzen und nach a lösen |
| x wird mit k multipliziert (ohne b) | f(x) wird mit kᶻ multipliziert |
| Formel mit mehreren Größen | eine Größe als Variable, die anderen festhalten, Hochzahl ablesen |""")

A('Selbsttest', ['m3-pot-st-zuord', 'm3-fg3-typ', 'm3-pot-st-faktor', 'm3-pot-st-ab', 'm3-pot-st-kurve'])
PFADE.append({'id': 'v-m3-pot', 'm': 3, 'v': 4, 'neu': 'Fassung 4: Neue Merkbox „Formel als Funktion“ mit den Funktionstypen und zwei Aufgaben aus dem Lernpfad „Funktionen: Grundlagen“ (Bewegungsenergie, Funktionstypen zuordnen). Fassung 3: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 2: Aufgaben zu Formeln mit mehreren Größen auch der Grundkompetenz FA 1.8 zugeordnet. Fassung 1: Schneekugeln, Graphen für die Hochzahlen −2, −1, ½, 1, 2, 3 (Animation), Parameter a und b (Animation), Pizzapreis, Formeln mit mehreren Größen (Zentripetalkraft).',
              'titel': 'Potenzfunktionen',
              'beschr': 'Schneekugeln für einen Schneemann: Graphen von a · xᶻ + b für verschiedene Hochzahlen erkennen, a und b bestimmen und deuten, Formeln mit mehreren Größen wie F = m · v² : r als Funktionen lesen, ihren Typ erkennen und skizzieren '
                        '(FA 1.2, FA 1.8, FA 3.1, FA 3.2, FA 3.3). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 7  Trigonometrie 1: Sinus, Cosinus und Tangens im rechtwinkeligen Dreieck (AG 4.1), Johannes 27.12.2026, 11:31
#    („Und dann mache den Bereich Trigonometrie. Verwende meine OneNote Mitschriften, Skriptum (falls ich eines habe).
#    Ziel ist nur, die Schüler gut auf die Zentralmatura vorzubereiten.“ Katalog: einfache Kontexte, kein Sinus-/Cosinussatz).
#    Aufbau wie sein Skriptum Mathefern3/trigonometrie.doc (A, G, H vom Winkel aus gesehen; Seitenverhältnisse sind in allen
#    ähnlichen Dreiecken gleich) und seine Stoffliste M3 (Beziehungen zwischen sin, cos und tan). Eigene Kontexte, Bilder und Zahlen.
#    Roter Faden: Rolltreppe mit 30° (Animation trtreppe). Farben wie im Bild „dreieck“: Ankathete blau, Gegenkathete rot, Hypotenuse grün.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Viele Rolltreppen steigen unter einem Winkel von 30° an. Du fährst auf so einer Rolltreppe 12 m weit. **Wie viel höher bist du dann?**

[[Animation trtreppe]]

[[Klick]]

6 m. Die Höhe h ist während der ganzen Fahrt halb so groß wie die gefahrene Strecke s:

| gefahrene Strecke s | Höhe h |
| 2 m | 1 m |
| 4 m | 2 m |
| 8 m | 4 m |
| 12 m | 6 m |

Das Verhältnis h : s = 0,5 hängt nur vom Winkel ab. Dreh am Regler α: Bei 40° ist h : s ≈ 0,64, bei 50° schon ≈ 0,77.

In diesem Lernpfad lernst du, wie du mit **Sinus**, **Cosinus** und **Tangens** Seiten und Winkel in rechtwinkeligen Dreiecken berechnest.""")

T('Ankathete, Gegenkathete und Hypotenuse', """Im rechtwinkeligen Dreieck haben die drei Seiten eigene Namen. **Welche Seite heißt wie?**

[[Klick]]

[[Bild tr-namen]]

> Die **Hypotenuse** liegt gegenüber vom rechten Winkel. Sie ist die längste Seite.
> Die **Ankathete** von α liegt am Winkel α an.
> Die **Gegenkathete** von α liegt dem Winkel α gegenüber.

Ankathete und Gegenkathete hängen davon ab, von welchem Winkel aus du schaust: Die Gegenkathete von α ist die Ankathete von β. Schreib darum immer dazu, welchen Winkel du meinst. Nur die Hypotenuse bleibt immer dieselbe.

**Kurz nachgedacht:** Welche Seite ist bei der Rolltreppe die Gegenkathete von α?

[[Klick]]

Die Höhe h. Die gefahrene Strecke s ist die Hypotenuse, der waagrechte Weg x ist die Ankathete von α.""")

T('Sinus, Cosinus und Tangens', """Bei der Rolltreppe mit 30° ist h : s immer 0,5, egal wie weit du schon gefahren bist. **Warum hängt das Verhältnis nur vom Winkel ab?**

[[Klick]]

[[Bild tr-aehnlich]]

Alle rechtwinkeligen Dreiecke mit demselben Winkel α haben dieselbe Form, sie sind nur verschieden groß. Solche Dreiecke heißen **ähnlich**. In ähnlichen Dreiecken sind die Seitenverhältnisse gleich. Darum bekommen diese Verhältnisse eigene Namen.

> **Sinus, Cosinus und Tangens im rechtwinkeligen Dreieck**
> [[Bild mb-tr-sct]]
> ~ sin α = [[Gegenkathete von α | Hypotenuse]]
> ~ cos α = [[Ankathete von α | Hypotenuse]]
> ~ tan α = [[Gegenkathete von α | Ankathete von α]]
> In Worten: Der Sinus ist Gegenkathete durch Hypotenuse, der Cosinus ist Ankathete durch Hypotenuse, der Tangens ist Gegenkathete durch Ankathete.

Bei der Rolltreppe ist also sin 30° = [[h | s]] = 0,5, cos 30° = [[x | s]] ≈ 0,87 und tan 30° = [[h | x]] ≈ 0,58. Das sind genau die drei Verhältnisse oben links in der Animation.

Die Hypotenuse ist die längste Seite. Darum liegen sin α und cos α immer zwischen 0 und 1. Der Tangens kann auch größer als 1 werden, zum Beispiel ist tan 60° ≈ 1,73.""")

T('Werte mit Technologie', """Den Sinus von 30° kannst du an der Rolltreppe ablesen. **Wie bekommst du sin 35° oder tan 72°?**

[[Klick]]

Mit Technologie. Wichtig: In der Trigonometrie misst du Winkel in **Grad**.

| Werkzeug | So geht es |
| GeoGebra CAS | sin(35°) eingeben, dann ≈ drücken. Das Gradzeichen ° bekommst du mit Alt + O. |
| TI-Nspire CAS | Winkel in den Dokument­einstellungen auf Grad stellen. sin(35) mit ctrl + enter als Dezimalzahl. |
| Taschen­rechner | Modus DEG einstellen, dann sin 35. |

| Winkel | [[+]] sin | [[++]] cos | [[++]] tan |
| 30° | 0,5 | 0,866 | 0,577 |
| 35° | 0,574 | 0,819 | 0,700 |
| 72° | 0,951 | 0,309 | 3,078 |

[[Klick]]

**Typischer Fehler:** Steht der Rechner auf Bogenmaß (RAD), liefert sin(35) den Wert −0,428. Ein negativer Sinus kann im rechtwinkeligen Dreieck nicht stimmen, also zuerst den Modus prüfen.""")

T('Seiten berechnen', """Eine 6 m lange Leiter lehnt an einer Wand und schließt mit dem Boden einen Winkel von 70° ein. **Wie hoch reicht die Leiter, und wie weit steht ihr Fuß von der Wand weg?**

[[Bild tr-leiter]]

[[Klick]]

Die Leiter ist die Hypotenuse. Die Höhe h ist die Gegenkathete von 70°, der Abstand d die Ankathete von 70°.

~ sin 70° = [[h | 6]] | · 6
~ h = 6 · sin 70° ≈ 5,64 m

~ cos 70° = [[d | 6]] | · 6
~ d = 6 · cos 70° ≈ 2,05 m

Probe mit dem Satz des Pythagoras: 5,64² + 2,05² ≈ 36 = 6².

> **So berechnest du eine Seite**
> 1. Skizze zeichnen, gegebene Größen und die gesuchte Seite eintragen.
> 2. Vom gegebenen Winkel aus schauen: Welche Seite ist gegeben, welche gesucht (Ankathete, Gegenkathete, Hypotenuse)?
> 3. Die Winkelfunktion wählen, in der genau diese beiden Seiten vorkommen, und nach der gesuchten Seite umformen.

**Kurz nachgedacht:** Eine Rolltreppe mit 35° überwindet 6 m Höhe. Wie lang ist sie?

[[Bild tr-bsp-rolltreppe]]

[[Klick]]

Gegeben ist die Gegenkathete von 35°, gesucht die Hypotenuse s. Hier steht die gesuchte Seite im Nenner, darum wird es eine Division:

~ sin 35° = [[6 | s]] | · s
~ s · sin 35° = 6 | : sin 35°
~ s = [[6 | sin 35°]] ≈ 10,46 m

sin 35° ist einfach eine Zahl, etwa 0,57. Darum darfst du durch sin 35° dividieren wie durch jede andere Zahl.""")

A('Übung 1: Seiten berechnen', ['m3-tr1-namen', 'm3-tr1-seiten', 'm3-tr1-zipline', 'm3-tr1-dach', 'm3-tr1-formel'])

T('Winkel berechnen', """Eine 5 m lange Leiter steht mit dem Fuß 1,5 m von der Wand entfernt. Eine Anlegeleiter steht sicher, wenn sie mit dem Boden einen Winkel zwischen 65° und 75° einschließt. **Steht diese Leiter sicher?**

[[Bild tr-bsp-leiterwinkel]]

[[Klick]]

Gegeben sind die Ankathete von α und die Hypotenuse, also passt der Cosinus:

~ cos α = [[1,5 | 5]] = 0,3
~ α = cos⁻¹(0,3) ≈ 72,5°

Die Leiter steht sicher.

> **Winkel aus einem Seitenverhältnis**
> Mit den Umkehrfunktionen sin⁻¹, cos⁻¹ und tan⁻¹ bekommst du aus dem Verhältnis den Winkel.
> ~ α = cos⁻¹(0,3) ≈ 72,5°
> In Worten: cos⁻¹(0,3) ist der Winkel, dessen Cosinus 0,3 ist.

| Werkzeug | So geht es |
| GeoGebra CAS | acosd(0.3), dann ≈. Das d am Ende steht für Grad, ebenso bei asind und atand. |
| TI-Nspire CAS | cos⁻¹(0.3) aus dem Menü der Taste trig, Winkel auf Grad gestellt. |
| Taschen­rechner | SHIFT cos 0,3 (Modus DEG). |

**Kurz nachgedacht:** Eine Rampe überwindet 0,5 m Höhe auf 6 m waagrechter Länge. Unter welchem Winkel steigt sie an?

[[Klick]]

Gegeben sind die Gegenkathete und die Ankathete, also der Tangens: tan α = [[0,5 | 6]] ≈ 0,083, α = tan⁻¹([[0,5 | 6]]) ≈ 4,8°.""")

T('Zusammenhänge zwischen sin, cos und tan', """Mit dem Taschenrechner findest du: sin 30° = 0,5 und cos 60° = 0,5. **Ist das Zufall?**

[[Klick]]

[[Bild tr-beziehung]]

Nein. Im rechtwinkeligen Dreieck ist β = 90° − α. Die Seite a ist die Gegenkathete von α, aber die Ankathete von β. Darum ist sin α = cos β, also sin 30° = cos 60°.

> **Zusammenhänge**
> ~ sin α = cos(90° − α)
> ~ cos α = sin(90° − α)
> ~ tan α = [[sin α | cos α]]
> ~ sin²α + cos²α = 1
> In Worten: Der Sinus eines spitzen Winkels ist der Cosinus des anderen spitzen Winkels. Der Tangens ist Sinus durch Cosinus. sin²α bedeutet (sin α)².

Die zweite Zeile siehst du im Dreieck: [[sin α | cos α]] = [[a : c | b : c]] = [[a | b]] = tan α. Die dritte Zeile ist der Satz des Pythagoras a² + b² = c², durch c² dividiert.""")

A('Übung 2: Winkel berechnen und Zusammenhänge', ['m3-tr2-winkel', 'm3-tr2-dreieck', 'm3-tr2-sessellift', 'm3-tr2-2aus5', 'm3-tr2-luecke'])

T('Das Wichtigste auf einen Blick', """[[Bild tr-ueberblick]]

> **Im rechtwinkeligen Dreieck**
> ~ sin α = [[Gegenkathete von α | Hypotenuse]]
> ~ cos α = [[Ankathete von α | Hypotenuse]]
> ~ tan α = [[Gegenkathete von α | Ankathete von α]]
> Die Hypotenuse liegt gegenüber vom rechten Winkel. Ankathete und Gegenkathete gibt es nur zu einem bestimmten Winkel.

| Aufgabe | Vorgehen |
| Seite gesucht | Winkelfunktion mit der gegebenen und der gesuchten Seite aufschreiben, umformen. Steht die gesuchte Seite im Nenner, wird dividiert. |
| Winkel gesucht | Seitenverhältnis berechnen, dann sin⁻¹, cos⁻¹ oder tan⁻¹. |
| Technologie | Immer in Grad rechnen (DEG). |

> **Zusammenhänge**
> ~ sin α = cos(90° − α)
> ~ tan α = [[sin α | cos α]]
> ~ sin²α + cos²α = 1""")

A('Selbsttest', ['m3-tr-st-zuord', 'm3-tr-st-dreieck', 'm3-tr-st-formel', 'm3-tr-st-rolltreppe'])
PFADE.append({'id': 'v-m3-tr-grund', 'm': 3, 'v': 4, 'neu': 'Fassung 4: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 3: Merkboxen mit allgemeiner Skizze. Fassung 2: Beim Dividieren durch sin 35°: Das ist einfach eine Zahl.',
              'titel': 'Trigonometrie: Sinus, Cosinus und Tangens',
              'beschr': 'Eine Rolltreppe steigt unter 30° an: Ankathete, Gegenkathete und Hypotenuse, ähnliche Dreiecke, Definition von Sinus, Cosinus und Tangens, '
                        'Seiten und Winkel in rechtwinkeligen Dreiecken berechnen (mit Technologie in Grad), Zusammenhänge sin α = cos(90° − α), tan α = sin α : cos α (AG 4.1). Etwa 50 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 8  Trigonometrie 2: Anwendungen in Ebene und Raum (AG 4.1), Johannes 27.12.2026, 11:31
#    (Katalog: einfache Kontexte in der Ebene und im Raum, kein Sinus-/Cosinussatz). Ideen aus seiner Stoffliste M3
#    (Berechnungen in rechtwinkeligen Dreiecken: ebene Figuren, Körper, Vermessung; trigonometrische Flächenformel) und
#    seinen Schularbeiten (Winkel zwischen Rechteck-Diagonalen, Quader- und Würfeldiagonalen). Eigene Kontexte, Bilder und Zahlen.
#    Roter Faden: Kirchturm anpeilen (Animation trturm), Körper zum Drehen (Animation trraum). Farben wie in Lernpfad 7.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein Kirchturm ist zu hoch zum Abmessen. Ein Messgerät auf einem Stativ steht 50 m vom Turm entfernt und 1,6 m über dem Boden. Zur Turmspitze zeigt es einen Winkel von 38,7° gegenüber der Waagrechten. **Wie hoch ist der Turm?**

[[Bild tr2-turm]]

[[Klick]]

Vom Messgerät aus ist der Abstand 50 m die Ankathete, die Höhe h über dem Messgerät die Gegenkathete von 38,7°. Also passt der Tangens:

~ tan 38,7° = [[h | 50]] | · 50
~ h = 50 · tan 38,7° ≈ 40,06 m

Dazu kommt die Höhe des Messgeräts: 40,06 m + 1,6 m ≈ 41,7 m.

[[Animation trturm]]

Zieh am Regler: Weiter weg wird der Winkel kleiner, die Rechnung ergibt aber immer etwa dieselbe Höhe. So vermisst man Gebäude, Bäume und Berge, ohne hinaufzusteigen.

In diesem Lernpfad wendest du Sinus, Cosinus und Tangens in Sachaufgaben an: Höhen- und Tiefenwinkel, Steigungen, ebene Figuren und Körper.""")

T('Höhenwinkel und Tiefenwinkel', """Von einem 30 m hohen Aussichtsturm am Seeufer siehst du ein Boot. Deine Blickrichtung zum Boot ist um 25° gegenüber der Waagrechten nach unten geneigt. **Wie weit ist das Boot vom Turm entfernt?**

[[Bild tr2-hoehentiefe]]

[[Klick]]

> **Höhenwinkel und Tiefenwinkel**
> [[Bild mb-tr-hoehentiefe]]
> Der **Höhenwinkel** liegt zwischen der Waagrechten und der Blickrichtung nach oben.
> Der **Tiefenwinkel** liegt zwischen der Waagrechten und der Blickrichtung nach unten.
> Beide misst du immer von der Waagrechten aus, nie von der Senkrechten.

Die gestrichelte Waagrechte oben und die Wasseroberfläche sind parallel. Darum ist der Höhenwinkel beim Boot genauso groß wie der Tiefenwinkel oben (Wechselwinkel). Im Dreieck aus Turmfuß, Boot und Turmspitze liegt also beim Boot der Winkel 25°. Die Turmhöhe 30 m ist seine Gegenkathete, die Entfernung e seine Ankathete:

~ tan 25° = [[30 | e]] | · e
~ e · tan 25° = 30 | : tan 25°
~ e = [[30 | tan 25°]] ≈ 64,34 m

**Typischer Fehler:** Der Tiefenwinkel liegt nicht im Dreieck. Im Dreieck liegt oben beim Turm der Winkel 90° − 25° = 65°. Mit ihm geht es auch, dann ist e die Gegenkathete: e = 30 · tan 65° ≈ 64,34 m. Falsch wäre 30 · tan 25°.""")

T('Steigung in Prozent', """An einer Passstraße steht dieses Verkehrszeichen. **Unter welchem Winkel steigt die Straße an?**

[[Bild tr2-schild]]

[[Klick]]

12 % Steigung heißt: Auf 100 m waagrechter Strecke steigt die Straße um 12 m. Die 12 m sind die Gegenkathete, die 100 m die Ankathete des Steigungswinkels α:

~ tan α = [[12 | 100]] = 0,12
~ α = tan⁻¹(0,12) ≈ 6,84°

> **Steigung und Steigungswinkel**
> [[Bild mb-tr-steigung]]
> ~ Steigung = [[Höhenunterschied | waagrechte Strecke]]
> ~ Steigung = tan α
> In Worten: Die Steigung ist der Tangens des Steigungswinkels. In Prozent: 12 % = 0,12.

Das kennst du von den linearen Funktionen: Die Steigung k einer Geraden ist tan α. In der Animation heißt der Winkel φ.

[[Animation steigung]]

**Kurz nachgedacht:** Welcher Steigungswinkel gehört zu 100 % Steigung?

[[Klick]]

tan α = 1, also α = 45°. 100 % bedeutet nicht senkrecht: Auf 100 m waagrecht geht es 100 m hinauf. Eine senkrechte Wand hat gar keine Steigung in Prozent, weil die waagrechte Strecke 0 ist.""")

A('Übung 1: Höhen, Tiefen und Steigungen', ['m3-tr3-baum', 'm3-tr3-leuchtturm', 'm3-tr3-prozent', 'm3-tr3-2aus5', 'm3-tr3-luecke'])

T('Ebene Figuren', """Ein Haus ist 10 m breit und hat ein Satteldach mit 35° Dachneigung. **Wie hoch ist der Giebel, und wie lang ist eine Dachfläche von der Spitze bis zur unteren Kante?**

[[Bild tr2-giebel]]

[[Klick]]

Der Giebel ist ein gleichschenkeliges Dreieck, aber kein rechtwinkeliges. Die Höhe h teilt ihn in zwei gleiche rechtwinkelige Dreiecke. In jedem ist die halbe Breite 5 m die Ankathete von 35°:

~ tan 35° = [[h | 5]] ⇒ h = 5 · tan 35° ≈ 3,50 m
~ cos 35° = [[5 | s]] ⇒ s = [[5 | cos 35°]] ≈ 6,10 m

> **Ebene Figuren**
> [[Bild mb-tr-figuren]]
> Zerlege die Figur in rechtwinkelige Dreiecke. Dafür eignen sich Höhen (im gleichschenkeligen Dreieck, im Trapez, im Parallelogramm) und Diagonalen (im Rechteck, in der Raute).

**Kurz nachgedacht:** Ein Rechteck ist 120 cm lang und 50 cm hoch. Wie groß ist der spitze Winkel φ zwischen den beiden Diagonalen?

[[Bild tr2-rechteck]]

[[Klick]]

Im rechtwinkeligen Dreieck ABC ist tan α = [[50 | 120]], also α ≈ 22,62°.

Die Diagonalen halbieren einander, darum sind MA und MB gleich lang. Das Dreieck ABM ist gleichschenkelig und hat auch bei B den Winkel α. Mit der Winkelsumme ist der Winkel bei M im Dreieck ABM 180° − 2 · 22,62° = 134,76°. φ ist sein Nebenwinkel:

~ φ = 180° − 134,76° = 45,24°

Das ist genau 2 · α.""")

T('Höhe und Flächeninhalt im Dreieck', """Ein dreieckiges Grundstück hat bei A einen Winkel von 52°. Die beiden Seiten, die von A ausgehen, sind b = 40 m und c = 65 m lang. **Wie groß ist das Grundstück?**

[[Klick]]

[[Bild tr2-hoehe]]

Für die Fläche brauchst du eine Höhe. Die Höhe h auf c bildet mit b ein rechtwinkeliges Dreieck AFC. Darin ist b die Hypotenuse und h die Gegenkathete von α:

~ h = b · sin α = 40 · sin 52° ≈ 31,52 m
~ A = [[c · h | 2]] = [[65 · 31,52 | 2]] ≈ 1024 m²

Setzt du h = b · sin α in die Flächenformel ein, bekommst du eine Formel ohne Höhe:

> **Flächeninhalt eines Dreiecks aus zwei Seiten und dem Winkel dazwischen**
> ~ A = [[1 | 2]] · b · c · sin α
> In Worten: Die Hälfte des Produkts zweier Seiten mal dem Sinus des Winkels, den sie einschließen.

Probe: [[1 | 2]] · 40 · 65 · sin 52° ≈ 1024 m². Ebenso gilt A = [[1 | 2]] · a · b · sin γ und A = [[1 | 2]] · a · c · sin β.""")

A('Übung 2: Ebene Figuren', ['m3-tr4-giebel', 'm3-tr4-tv', 'm3-tr4-flaeche', 'm3-tr4-formel', 'm3-tr4-parallelogramm'])

T('Rechtwinkelige Dreiecke im Raum', """Ein Umzugskarton ist 4 dm lang, 3 dm breit und 2 dm hoch. Ein Stab liegt von einer unteren Ecke schräg zur gegenüberliegenden oberen Ecke. **Unter welchem Winkel ist der Stab gegen den Boden geneigt?**

[[Klick]]

[[Animation trraum]]

Der Stab liegt auf einer Raumdiagonale d. Senkrecht darunter liegt die Diagonale e der Grundfläche. Mit der Höhe c bilden sie ein rechtwinkeliges Dreieck, der rechte Winkel liegt unten in der Grundfläche:

~ e = √(4² + 3²) = 5 dm
~ tan φ = [[2 | 5]] = 0,4 ⇒ φ ≈ 21,8°

Der Stab ist d = √(5² + 2²) = √29 ≈ 5,39 dm lang.

> **Im Raum**
> [[Bild mb-tr-raum]]
> Such ein rechtwinkeliges Dreieck, in dem der gesuchte Winkel liegt. Meist ist eine Kathete eine Strecke in der Grundfläche und die andere eine Höhe. Die Strecke in der Grundfläche bekommst du oft mit dem Satz des Pythagoras.

Bei einer quadratischen Pyramide gibt es zwei verschiedene Neigungswinkel. Probier in der Animation die Knöpfe „Pyramide: Kante“ und „Pyramide: Fläche“:

Bei der Seitenkante ist die Kathete in der Grundfläche die halbe Diagonale, bei der Seitenfläche die halbe Grundkante:

| Neigungswinkel | [[+]] Rechnung für a = 4 und h = 3 |
| Seitenkante | tan φ = [[3 | 2 · √2]] ⇒ φ ≈ 46,7° |
| Seitenfläche | tan ψ = [[3 | 2]] ⇒ ψ ≈ 56,3° |

[[Klick]]

Die Seitenfläche ist steiler als die Seitenkante, weil ihre Kathete in der Grundfläche kürzer ist.""")

A('Übung 3: Körper', ['m3-tr5-quader', 'm3-tr5-wuerfel', 'm3-tr5-pyramide', 'm3-tr5-luecke', 'm3-tr5-zuord'])

T('Das Wichtigste auf einen Blick', """[[Bild tr2-ueberblick]]

> **Anwendungen**
> Höhenwinkel und Tiefenwinkel misst du von der Waagrechten aus.
> ~ Steigung = tan α
> ~ A = [[1 | 2]] · b · c · sin α
> In Worten: p % Steigung bedeutet tan α = p : 100. Der Flächeninhalt eines Dreiecks ist das halbe Produkt zweier Seiten mal dem Sinus des eingeschlossenen Winkels.

| Situation | rechtwinkeliges Dreieck |
| Turm, Baum, Berg | Höhe, waagrechter Abstand, Sichtlinie |
| gleich­schenkeliges Dreieck | die Höhe auf die Basis halbiert es |
| Rechteck | zwei Seiten und die Diagonale |
| Raute | die halben Diagonalen und eine Seite |
| Quader, Pyramide | Strecke in der Grundfläche, Höhe und schräge Strecke |

Vergiss bei Messungen nicht die Höhe des Messgeräts oder die Augenhöhe.""")

A('Selbsttest', ['m3-tr-st2-ballon', 'm3-tr-st2-formel', 'm3-tr-st2-2aus5', 'm3-tr-st2-zeltdach'])
PFADE.append({'id': 'v-m3-tr-anw', 'm': 3, 'v': 3, 'neu': 'Fassung 3: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 2: Merkboxen mit allgemeiner Skizze. Fassung 1: Kirchturm anpeilen (Animation), Höhen- und Tiefenwinkel, Steigung in Prozent, ebene Figuren (Giebel, Rechteck-Diagonalen), Höhe und Flächeninhalt, Körper zum Drehen (Animation).',
              'titel': 'Trigonometrie: Anwendungen in Ebene und Raum',
              'beschr': 'Ein Kirchturm wird angepeilt: Höhen- und Tiefenwinkel, Steigung in Prozent und Steigungswinkel, gleichschenkelige Dreiecke und Rechteck-Diagonalen, '
                        'Höhe und Flächeninhalt A = ½ · b · c · sin α, Neigungswinkel in Quader, Würfel und Pyramide (AG 4.1). Etwa 50 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 9  Trigonometrie 3: Sinus und Cosinus am Einheitskreis (AG 4.2), Johannes 27.12.2026, 11:31
#    (Katalog AG 4.2: Definitionen von Sinus und Cosinus für Winkel größer als 90° kennen und einsetzen können).
#    Seine Stoffliste M3: Einheitskreis (Winkel > 90°), trigonometrische Flächenformel. Eigene Kontexte, Bilder und Zahlen.
#    Roter Faden: Ladekran schwenkt nach hinten (Animation trkran). Einheitskreis-Animation aus M8, zwei Lösungen (Animation trzwei).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein Ladekran auf einem Lastwagen hat einen 10 m langen Ausleger. Er schwenkt von vorne über oben nach hinten, der Winkel α wird vorne an der Waagrechten gemessen. Bei α = 30° ist die Spitze 10 · cos 30° ≈ 8,66 m vor dem Drehpunkt und 10 · sin 30° = 5 m darüber. **Wo ist die Spitze bei α = 150°?**

[[Klick]]

[[Animation trkran]]

Wieder 5 m über dem Drehpunkt, aber 8,66 m dahinter. Der Taschenrechner liefert dazu genau passende Werte:

| Winkel α | [[+]] 10 · cos α | [[++]] 10 · sin α |
| 30° | 8,66 m | 5 m |
| 90° | 0 m | 10 m |
| 150° | −8,66 m | 5 m |
| 180° | −10 m | 0 m |

[[Klick]]

Für einen stumpfen Winkel gibt es kein rechtwinkeliges Dreieck mit diesem Winkel. Trotzdem haben sin 150° und cos 150° einen Sinn: Ein negativer Cosinus bedeutet hier „hinter dem Drehpunkt“.

In diesem Lernpfad lernst du, wie Sinus und Cosinus am **Einheitskreis** für alle Winkel festgelegt sind.""")

T('Der Einheitskreis', """Der Einheitskreis hat den Radius 1 und den Mittelpunkt im Ursprung. **Wie kannst du sin α und cos α am Einheitskreis ablesen?**

[[Klick]]

[[Bild tr3-def]]

Der Winkel α beginnt immer an der positiven x-Achse und dreht gegen den Uhrzeigersinn. Sein zweiter Schenkel schneidet den Kreis im Punkt P. Bei einem spitzen Winkel entsteht ein rechtwinkeliges Dreieck mit der Hypotenuse 1:

~ cos α = [[x | 1]] = x
~ sin α = [[y | 1]] = y

> **Sinus und Cosinus am Einheitskreis**
> P = (cos α | sin α)
> In Worten: Der Cosinus ist die x-Koordinate, der Sinus die y-Koordinate des Punktes P am Einheitskreis. So sind sin α und cos α für alle Winkel festgelegt, auch über 90°.

[[Animation einheitskreis]]

Zieh am Regler α über 90° hinaus. P wandert in den 2. Quadranten, seine x-Koordinate cos α wird negativ.""")

T('Vorzeichen in den vier Quadranten', """Bei 150° ist cos α negativ und sin α positiv. **Welche Vorzeichen haben sin α und cos α in den anderen Bereichen?**

[[Klick]]

[[Bild tr3-quadranten]]

Die Achsen teilen den Einheitskreis in vier Quadranten. Liegt P rechts von der y-Achse, ist cos α positiv. Liegt P oberhalb der x-Achse, ist sin α positiv.

> **Vorzeichen**
> 1. Quadrant (0° bis 90°): sin α und cos α positiv.
> 2. Quadrant (90° bis 180°): sin α positiv, cos α negativ.
> 3. Quadrant (180° bis 270°): sin α und cos α negativ.
> 4. Quadrant (270° bis 360°): sin α negativ, cos α positiv.

Auf den Achsen kannst du die Werte direkt ablesen:

| Winkel α | [[+]] sin α | [[++]] cos α |
| 0° | 0 | 1 |
| 90° | 1 | 0 |
| 180° | 0 | −1 |
| 270° | −1 | 0 |
| 360° | 0 | 1 |

[[Klick]]

Weil P auf einem Kreis mit Radius 1 liegt, sind sin α und cos α immer zwischen −1 und 1. Auch sin²α + cos²α = 1 gilt für alle Winkel.""")

A('Übung 1: Einheitskreis und Vorzeichen', ['m3-tr6-werte', 'm3-tr6-kran', 'm3-tr6-punkte', 'm3-tr6-luecke', 'm3-tr6-2aus5'])

T('Winkel über 90° zurückführen', """Der Taschenrechner zeigt sin 150° = 0,5, also denselben Wert wie sin 30°. **Woran liegt das?**

[[Klick]]

[[Bild tr3-symm]]

Spiegelst du P an der y-Achse, bekommst du den Punkt zum Winkel 180° − α. Er liegt gleich hoch, nur die x-Koordinate wechselt das Vorzeichen. Die Punkte zu 180° + α und 360° − α entstehen durch Spiegeln am Ursprung und an der x-Achse:

| Winkel | [[+]] Sinus | [[++]] Cosinus |
| 180° − α | sin α | −cos α |
| 180° + α | −sin α | −cos α |
| 360° − α | −sin α | cos α |

[[Klick]]

> **Ergänzungswinkel auf 180°**
> ~ sin(180° − α) = sin α
> ~ cos(180° − α) = −cos α
> In Worten: Ein stumpfer Winkel hat denselben Sinus wie sein Ergänzungswinkel auf 180°. Der Cosinus wechselt das Vorzeichen.""")

T('Zwei Lösungen', """Gesucht sind alle Winkel α zwischen 0° und 360° mit sin α = 0,5. **Wie viele Lösungen gibt es, und wie findest du sie?**

[[Klick]]

[[Animation trzwei]]

Die Gerade y = 0,5 schneidet den Einheitskreis zweimal, also gibt es zwei Lösungen:

~ α₁ = sin⁻¹(0,5) = 30°
~ α₂ = 180° − 30° = 150°

Der Taschenrechner liefert mit sin⁻¹ und cos⁻¹ immer nur **eine** Lösung. Die zweite bekommst du mit der Symmetrie:

| Gleichung | α₁ (Rechner) | [[+]] α₂ |
| sin α = c | sin⁻¹(c) | 180° − α₁ |
| cos α = c | cos⁻¹(c) | 360° − α₁ |

[[Klick]]

Ist c negativ, liefert sin⁻¹ einen negativen Winkel, zum Beispiel sin⁻¹(−0,6) ≈ −36,87°. Addierst du 360°, bekommst du 323,13°. Die andere Lösung ist 180° + 36,87° = 216,87°. Die Animation zeigt das für jedes c.

**Kurz nachgedacht:** Welche Winkel zwischen 0° und 360° erfüllen cos α = −0,5?

[[Klick]]

cos⁻¹(−0,5) = 120°, die zweite Lösung ist 360° − 120° = 240°. Beide liegen links von der y-Achse, wo cos α negativ ist.""")

T('Flächeninhalt mit stumpfem Winkel', """Ein Dreieck hat die Seiten a = 6 cm und b = 5 cm. Sie schließen den Winkel γ = 120° ein. **Gilt die Flächenformel mit dem Sinus auch für diesen stumpfen Winkel?**

[[Klick]]

[[Bild tr3-stumpf]]

Ja. Bei einem stumpfen Winkel liegt die Höhe außerhalb des Dreiecks. Im rechtwinkeligen Dreieck AFC liegt bei C der Winkel 180° − γ = 60°, und es gilt sin(180° − γ) = sin γ:

~ h = b · sin(180° − γ) = b · sin γ
~ A = [[1 | 2]] · 6 · 5 · sin 120° ≈ 12,99 cm²

> **Flächenformel für alle Dreiecke**
> ~ A = [[1 | 2]] · a · b · sin γ
> In Worten: Die Formel gilt für spitze, rechte und stumpfe Winkel, weil sin(180° − γ) = sin γ ist.

**Kurz nachgedacht:** Bei welchem Winkel γ ist die Fläche für a = 6 cm und b = 5 cm am größten?

[[Klick]]

Bei γ = 90°, denn dort hat sin γ den größten Wert 1. Die Fläche ist dann [[1 | 2]] · 6 · 5 = 15 cm². Bei 60° und bei 120° ist sie gleich groß.""")

A('Übung 2: Gleichungen und Flächen', ['m3-tr7-gleichung', 'm3-tr7-symm', 'm3-tr7-zuord', 'm3-tr7-kran', 'm3-tr7-flaeche'])

T('Das Wichtigste auf einen Blick', """[[Bild tr3-ueberblick]]

> **Einheitskreis**
> P = (cos α | sin α): Der Cosinus ist die x-Koordinate, der Sinus die y-Koordinate.
> ~ sin(180° − α) = sin α
> ~ cos(180° − α) = −cos α
> ~ A = [[1 | 2]] · a · b · sin γ
> Die Flächenformel gilt auch für stumpfe Winkel.

| Gleichung | α₁ | α₂ |
| sin α = c | sin⁻¹(c) | 180° − α₁ |
| cos α = c | cos⁻¹(c) | 360° − α₁ |

Beide Lösungen liegen zwischen 0° und 360°. Liefert der Rechner einen negativen Winkel, rechnest du + 360°. Für c = 1 und c = −1 gibt es nur eine Lösung.""")

A('Selbsttest', ['m3-tr-st3-punkt', 'm3-tr-st3-2aus5', 'm3-tr-st3-luecke', 'm3-tr-st3-flaeche'])
PFADE.append({'id': 'v-m3-tr-ek', 'm': 3, 'v': 2, 'neu': 'Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Ladekran schwenkt nach hinten (Animation), Einheitskreis P = (cos α | sin α), Vorzeichen in den Quadranten, sin(180° − α), zwei Lösungen (Animation), Flächenformel für stumpfe Winkel.',
              'titel': 'Trigonometrie: Sinus und Cosinus am Einheitskreis',
              'beschr': 'Ein Ladekran schwenkt nach hinten: Einheitskreis mit P = (cos α | sin α), Vorzeichen in den vier Quadranten, sin(180° − α) = sin α und cos(180° − α) = −cos α, '
                        'zwei Lösungen von sin α = c und cos α = c, Flächenformel A = ½ · a · b · sin γ auch für stumpfe Winkel (AG 4.2). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# Aufgabenpakete (Hausübung): bis M5 klassische Schularbeiten, darum zuerst Trainingsaufgaben wie im Schulbuch,
# dann zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe.
# ---------------------------------------------------------------------------
PKV_M3 = 1
PKNEU_M3 = 'Fassung 1: Hausübung für etwa eine Woche, zuerst klassische Trainingsaufgaben, dann zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe.'
_PK_LISTE = [
  ('qg-sonder', 'Sonderfälle: Wurzelziehen und Herausheben',
   'Hausübung für etwa eine Woche: zwei Serien zum Lösen, drei Textaufgaben (Klippensprung, Grundstück, Ballwurf), zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Springbrunnen).',
   ['m3-pk-qg1-wurzel', 'm3-pk-qg1-heraus', 'm3-pk-qg1-klippe', 'm3-pk-qg1-grund', 'm3-pk-qg1-ball', 'm3-pk-qg1-2aus5', 'm3-pk-qg1-param', 'm3-pk-qg1-t2']),
  ('qg-formel', 'Die Lösungsformel',
   'Hausübung für etwa eine Woche: zwei Serien zum Lösen, drei Textaufgaben (Ball vom Dach, Rechteck, Summe und Produkt), zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Ball vom Turm).',
   ['m3-pk-qg2-serie1', 'm3-pk-qg2-serie2', 'm3-pk-qg2-dach', 'm3-pk-qg2-rechteck', 'm3-pk-qg2-zahlen', 'm3-pk-qg2-2aus5', 'm3-pk-qg2-luecke', 'm3-pk-qg2-t2']),
  ('qg-faelle', 'Lösungsfälle und Parameter',
   'Hausübung für etwa eine Woche: Diskriminante und Lösungen, ein Parameter, Ballmaschine und Gleichung zu gegebenen Lösungen, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Rechtecke mit gleichem Umfang).',
   ['m3-pk-qg3-d', 'm3-pk-qg3-serie', 'm3-pk-qg3-param', 'm3-pk-qg3-ball', 'm3-pk-qg3-produkt', 'm3-pk-qg3-2aus5', 'm3-pk-qg3-luecke', 'm3-pk-qg3-t2']),
  ('qg-extra', 'Extra: Vieta und komplexe Lösungen',
   'Hausübung zum Extra-Lernpfad (Zusatzstoff am Abendgymnasium, nicht im Maturakatalog): Raten mit Vieta, zweite Lösung, Linearfaktoren, quadratisches Ergänzen, komplexe Lösungen und ein Beet mit Umfang und Fläche.',
   ['m3-pk-qg4-raten', 'm3-pk-qg4-zweite', 'm3-pk-qg4-zerlegen', 'm3-pk-qg4-ergaenz', 'm3-pk-qg4-komplex', 'm3-pk-qg4-mc', 'm3-pk-qg4-luecke', 'm3-pk-qg4-beet']),
  ('fkt-grund', 'Funktionen: Grundlagen',
   'Hausübung für etwa eine Woche: Funktion oder nicht (Alltag und Graphen), Tabelle und Graph, Punkte eintragen (Backrohr), Regenwassertank, Wertetabelle, Stellen berechnen und eine Typ-2-Aufgabe (Parkgarage).',
   ['m3-pk-fg-zuord', 'm3-pk-fg-graphen', 'm3-pk-fg-tabgraph', 'm3-pk-fg-punkte', 'm3-pk-fg-ablesen', 'm3-pk-fg-werte', 'm3-pk-fg-stellen', 'm3-pk-fg-t2']),
  ('lf-kd', 'Lineare Funktionen: k und d',
   'Hausübung für etwa eine Woche: Tabelle vorwärts und zurück, Schnittpunkte mit den Achsen, Geraden durch zwei Punkte, Graph zeichnen, Rechnung vom Installateur, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Pool abpumpen).',
   ['m3-pk-lf1-tabelle', 'm3-pk-lf1-achsen', 'm3-pk-lf1-zweipunkte', 'm3-pk-lf1-zeichnen', 'm3-pk-lf1-handwerker', 'm3-pk-lf1-2aus5', 'm3-pk-lf1-zuord', 'm3-pk-lf1-pool']),
  ('lf-modelle', 'Lineare Modelle und direkte Proportionalität',
   'Hausübung für etwa eine Woche: Umzugskosten, Drucker und eine proportionale Tabelle, Handytarife vergleichen, Messreihe beim Füllen eines Beckens, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (zwei Kerzen).',
   ['m3-pk-lf2-umzug', 'm3-pk-lf2-drucker', 'm3-pk-lf2-proptab', 'm3-pk-lf2-handy', 'm3-pk-lf2-becken', 'm3-pk-lf2-2aus5', 'm3-pk-lf2-zuord', 'm3-pk-lf2-kerzen']),
  ('qf-graph', 'Quadratische Funktionen: Graph und Parameter',
   'Hausübung für etwa eine Woche: Wertetabelle, Scheitel berechnen, Parameter aus Punkten, Symmetrie nutzen, drei Typ-1-Aufgaben zur Wirkung der Parameter und eine Typ-2-Aufgabe (Brückenbogen).',
   ['m3-pk-qf1-tabelle', 'm3-pk-qf1-scheitel', 'm3-pk-qf1-param', 'm3-pk-qf1-symm', 'm3-pk-qf1-zuord', 'm3-pk-qf1-2aus5', 'm3-pk-qf1-luecke', 'm3-pk-qf1-t2']),
  ('qf-null', 'Quadratische Funktionen: Nullstellen und Anwendungen',
   'Hausübung für etwa eine Woche: Nullstellen berechnen, Anzahl der Nullstellen mit der Diskriminante, Parameter für genau eine Nullstelle, Schnittpunkte mit einer Geraden, größte Fläche, drei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Feuerwerksrakete).',
   ['m3-pk-qf2-null', 'm3-pk-qf2-anzahl', 'm3-pk-qf2-param', 'm3-pk-qf2-schnitt', 'm3-pk-qf2-flaeche', 'm3-pk-qf2-zuord', 'm3-pk-qf2-2aus5', 'm3-pk-qf2-t2']),
  ('ip', 'Indirekte Proportionalität',
   'Hausübung für etwa eine Woche: Wertetabelle, a aus Punkt und Graph bestimmen, Kosten aufteilen, drei Typ-1-Aufgaben zu Produkt, Verdoppeln und Prozenten und eine Typ-2-Aufgabe (Bahnstrecke).',
   ['m3-pk-ip-tabelle', 'm3-pk-ip-punkt', 'm3-pk-ip-graph', 'm3-pk-ip-huette', 'm3-pk-ip-zuord', 'm3-pk-ip-2aus5', 'm3-pk-ip-luecke', 'm3-pk-ip-t2']),
  ('pot', 'Potenzfunktionen',
   'Hausübung für etwa eine Woche: Wertetabelle mit Wurzel, a und b bestimmen, Würfeloberfläche, vier Typ-1-Aufgaben zu Symmetrie, Funktionstypen und Faktoren und eine Typ-2-Aufgabe (Bremsweg).',
   ['m3-pk-pot-tabelle', 'm3-pk-pot-symm', 'm3-pk-pot-ab', 'm3-pk-pot-wuerfel', 'm3-pk-pot-zuord', 'm3-pk-pot-2aus5', 'm3-pk-pot-luecke', 'm3-pk-pot-t2']),
  ('tr-grund', 'Trigonometrie: Sinus, Cosinus und Tangens',
   'Hausübung für etwa eine Woche: Seiten und Winkel in zwei Serien, Baumschatten, Rutsche, ein Dreieck auflösen, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Förderband).',
   ['m3-pk-tr1-seiten', 'm3-pk-tr1-winkel', 'm3-pk-tr1-baum', 'm3-pk-tr1-rutsche', 'm3-pk-tr1-dreieck', 'm3-pk-tr1-zuord', 'm3-pk-tr1-2aus5', 'm3-pk-tr1-t2']),
  ('tr-anw', 'Trigonometrie: Anwendungen in Ebene und Raum',
   'Hausübung für etwa eine Woche: Drachen, Flussbreite, Steigungen, Raute, Stab in der Kiste, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Drohne).',
   ['m3-pk-tr2-drachen', 'm3-pk-tr2-fluss', 'm3-pk-tr2-steigung', 'm3-pk-tr2-raute', 'm3-pk-tr2-kiste', 'm3-pk-tr2-zuord', 'm3-pk-tr2-2aus5', 'm3-pk-tr2-t2']),
  ('tr-ek', 'Trigonometrie: Sinus und Cosinus am Einheitskreis',
   'Hausübung für etwa eine Woche: Werte mit Technologie, Gleichungen mit zwei Lösungen, Fläche mit stumpfem Winkel, Windrad, Fahrradpedal, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Sonnensegel).',
   ['m3-pk-tr3-werte', 'm3-pk-tr3-gleichung', 'm3-pk-tr3-flaeche', 'm3-pk-tr3-windrad', 'm3-pk-tr3-pedal', 'm3-pk-tr3-zuord', 'm3-pk-tr3-2aus5', 'm3-pk-tr3-t2']),
]
# Eigene Fassungen einzelner Pakete (Johannes 27.12., 23:41–23:43: Grundlagen ohne Funktionstypen und ohne quadratische Gleichungen)
_PK_FASSUNG = {'fkt-grund': (2, 'Fassung 2: Neue Aufgabe „Punkte eintragen“ (Backrohr), „Stellen berechnen“ mit f(x) = 3 · x − 6 statt einer quadratischen Gleichung, die Aufgabe zu Funktionstypen ist weggefallen. ' + PKNEU_M3)}
for _kurz, _titel, _zus, _ids in _PK_LISTE:
    _v, _neu = _PK_FASSUNG.get(_kurz, (PKV_M3, PKNEU_M3))
    PAKETE.append({'id': 'pk-m3-' + _kurz, 'm': 3, 'v': _v, 'neu': _neu, 'titel': 'Übung: ' + _titel,
                   'beschr': 'Passt zum Lernpfad „' + _titel + '“. ' + _zus, 'aufgaben': _ids})
