"""Lernpfade für Mathematik M3 (Quadratische Gleichungen). Wird von tools/mathe_pfade_gen.py importiert.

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

| Gleichung | a | b | c |
| 2x² + 3x − 5 = 0 | 2 | 3 | −5 |
| x² − 7x = 0 | 1 | −7 | 0 |
| 5t² − 45 = 0 | 5 | 0 | −45 |
| −x² + 4 = 0 | −1 | 0 | 4 |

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

| Gleichung | Lösungsmenge |
| x² = 16 | L = {−4; 4}, denn 4² = 16 und (−4)² = 16 |
| x² = 7 | L = {−√7; √7}, also x ≈ ±2,65 |
| x² = 0 | L = {0}, denn nur 0² = 0 |
| x² = −16 | L = { }, denn ein Quadrat ist nie negativ |

Bei x² = −16 gibt es in den reellen Zahlen keine Lösung, die Lösungsmenge ist leer. Wer schon auf der rechten Seite eine negative Zahl sieht, ist fertig: L = { }.

**Achtung beim Umformen:** Bei 20 − 5x² = 0 steht vor x² ein Minus. Erst umformen, dann entscheiden:

~ 20 − 5x² = 0 | + 5x²
~ 20 = 5x² | : 5
~ 4 = x² | ±√
~ x = ±2

Die Gleichung hat zwei Lösungen, L = {−2; 2}.

> **Lösungsfälle bei x² = d**
> Ist d positiv, gibt es zwei Lösungen, nämlich √d und −√d. Ist d = 0, gibt es nur die Lösung 0. Ist d negativ, gibt es keine reelle Lösung.""")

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

PFADE.append({'id': 'v-m3-qg-sonder', 'm': 3, 'v': 1, 'neu': 'Fassung 1: Ausflug zum Aussichtsturm mit zwei Animationen (Stein fällt 45 m, Ball senkrecht nach oben), allgemeine Form, Wurzelziehen, Lösungsfälle, Herausheben, Produkt-Null-Satz und Produktform.',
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

Wäre die Plattform 20 m hoch, käme man mit Probieren nicht ans Ziel: Der Ball landet dann nach etwa 3,24 s. Für alle quadratischen Gleichungen gibt es darum eine **Lösungsformel**. Du lernst sie in zwei Formen kennen, einer kleinen und einer großen.""")

T('Die Normalform', """**Kurz nachgedacht:** Kann man 15 + 10t − 5t² = 0 so umformen, dass vor t² eine 1 steht?

[[Klick]]

Ja. Zuerst ordnen (t² nach vorne), dann durch die Zahl vor t² dividieren, hier durch −5:

~ −5t² + 10t + 15 = 0 | : (−5)
~ t² − 2t − 3 = 0

Jedes Glied wird durch −5 dividiert, die 0 rechts bleibt 0. Die Zahl vor t heißt p, die Zahl ohne t heißt q, beide mit Vorzeichen. Hier ist p = −2 und q = −3.

| Gleichung | Normalform, p und q |
| −5t² + 10t + 15 = 0 | t² − 2t − 3 = 0, p = −2, q = −3 |
| 2x² + 8x − 10 = 0 | x² + 4x − 5 = 0, p = 4, q = −5 |
| x² − 6x = −5 | x² − 6x + 5 = 0, p = −6, q = 5 |

> **Normalform**
> ~ x² + p · x + q = 0
> Vor x² steht 1. Aus der allgemeinen Form a · x² + b · x + c = 0 entsteht sie, wenn man jedes Glied durch a dividiert.""")

T('Die kleine Lösungsformel', """Für die Normalform gibt es eine fertige Formel. Sie steht auch in der Formelsammlung für die Matura. Woher sie kommt, zeigt der Extra-Lernpfad.

~ x₁,₂ = −[[p | 2]] ± √(([[p | 2]])² − q)

**Löse damit Mias Gleichung t² − 2t − 3 = 0.**

[[Klick]]

Mit p = −2 und q = −3 ist [[p | 2]] = −1:

~ t₁,₂ = −(−1) ± √((−1)² − (−3))
~ t₁,₂ = 1 ± √(1 + 3)
~ t₁,₂ = 1 ± 2
~ t₁ = −1, t₂ = 3
~ L = {−1; 3}

**Achtung Vorzeichen:** Bei p = −2 ist −[[p | 2]] = +1. Bei q = −3 wird unter der Wurzel addiert: 1 − (−3) = 4.

**Lösungen deuten:** t = −1 läge eine Sekunde vor dem Wurf, das passt nicht zum Kontext. Der Ball landet nach 3 Sekunden, genau wie beim Probieren.

**Schnelle Probe:** Die beiden Lösungen ergeben zusammen −p und multipliziert q: −1 + 3 = 2 = −p ✓ und (−1) · 3 = −3 = q ✓. Das ist der Satz von Vieta, mehr dazu im Extra-Lernpfad.

**Mit Technologie:** GeoGebra (CAS-Fenster): Löse(t^2 - 2t - 3 = 0, t) liefert {t = −1, t = 3}. TI-Nspire CAS: solve(t^2-2*t-3=0,t) liefert t = −1 or t = 3. Bei der 20-m-Plattform liefert Löse(20 + 10t - 5t^2 = 0, t) die Lösungen t = 1 ± √5. Näherungswerte gibt NLöse(…) in GeoGebra bzw. Strg + Enter beim TI-Nspire: t ≈ 3,24.

> **Kleine Lösungsformel (p-q-Formel)**
> Die Gleichung x² + p · x + q = 0 hat die Lösungen
> ~ x₁,₂ = −[[p | 2]] ± √(([[p | 2]])² − q)
> Ist der Ausdruck unter der Wurzel negativ, gibt es keine reelle Lösung.""")

A('Übung 1: Kleine Lösungsformel', ['m3-qg2-pq', 'm3-qg2-norm', 'm3-qg2-serie1'])

T('Die große Lösungsformel', """**Löse 2x² + 3x − 2 = 0.**

[[Klick]]

Für die kleine Formel müsste man zuerst durch 2 dividieren: x² + 1,5x − 1 = 0. Es geht auch ohne Dividieren. Die **große Lösungsformel** arbeitet direkt mit a, b und c, hier a = 2, b = 3 und c = −2:

~ x₁,₂ = [[−3 ± √(3² − 4 · 2 · (−2)) | 2 · 2]]
~ x₁,₂ = [[−3 ± √(9 + 16) | 4]] = [[−3 ± 5 | 4]]
~ x₁ = [[−8 | 4]] = −2, x₂ = [[2 | 4]] = 0,5
~ L = {−2; 0,5}

**Probe:** 2 · 0,5² + 3 · 0,5 − 2 = 0,5 + 1,5 − 2 = 0 ✓

> **Große Lösungsformel (a-b-c-Formel)**
> Die Gleichung a · x² + b · x + c = 0 mit a ≠ 0 hat die Lösungen
> ~ x₁,₂ = [[−b ± √(b² − 4ac) | 2a]]

Mias Gleichung −5t² + 10t + 15 = 0 geht auch so, mit a = −5, b = 10 und c = 15:

~ t₁,₂ = [[−10 ± √(100 + 300) | −10]] = [[−10 ± 20 | −10]]
~ t₁ = [[10 | −10]] = −1, t₂ = [[−30 | −10]] = 3

Dasselbe Ergebnis wie mit der kleinen Formel.

| Zahl vor x² | passende Formel |
| a = 1 | kleine Formel |
| a ≠ 1 | große Formel, oder zuerst durch a dividieren und dann die kleine Formel |

Beide Formeln stehen in der Formelsammlung. Nimm die, mit der du sicherer rechnest.""")

T('Welcher Weg ist der schnellste?', """**Wie löst du diese Gleichungen am schnellsten?** 3x² = 27; x² − 5x = 0; (x + 1) · (x − 4) = 0; x² − 3x − 4 = 0

[[Klick]]

| Gleichung | schnellster Weg und Lösungsmenge |
| 3x² = 27 | Wurzelziehen: x² = 9, L = {−3; 3} |
| x² − 5x = 0 | Herausheben: x · (x − 5) = 0, L = {0; 5} |
| (x + 1) · (x − 4) = 0 | Produkt-Null-Satz: L = {−1; 4} |
| x² − 3x − 4 = 0 | Lösungsformel: x = 1,5 ± √(2,25 + 4) = 1,5 ± 2,5, L = {−1; 4} |

Die Lösungsformel funktioniert immer, auch wenn b = 0 oder c = 0 ist. Die Sonderfälle sind aber schneller.

| Schritt | Was tun? |
| 1 | Ausmultiplizieren und alles auf eine Seite bringen, sodass rechts 0 steht |
| 2 | Fall erkennen: b = 0, c = 0, Produkt oder alle drei Glieder |
| 3 | Lösen und die Lösungsmenge angeben |
| 4 | Probe und, bei Textaufgaben, die Lösungen im Kontext deuten |""")

T('Textaufgaben', """Neben dem Aussichtsturm liegt ein rechteckiger Spielplatz. Sein Zaun ist 50 m lang, der Spielplatz hat 150 m². **Wie lang und wie breit ist er?**

[[Klick]]

| Schritt | Beim Spielplatz |
| Variable wählen | Breite x (in m). Länge und Breite ergeben zusammen den halben Umfang 25 m, also ist die Länge 25 − x. |
| Gleichung aufstellen | Flächeninhalt: x · (25 − x) = 150 |
| lösen | siehe unten |
| deuten | Welche Lösungen passen zum Spielplatz? |

~ x · (25 − x) = 150
~ 25x − x² = 150 | − 150
~ −x² + 25x − 150 = 0 | · (−1)
~ x² − 25x + 150 = 0

Kleine Lösungsformel mit p = −25 und q = 150:

~ x₁,₂ = 12,5 ± √(156,25 − 150)
~ x₁,₂ = 12,5 ± 2,5
~ x₁ = 10, x₂ = 15

**Lösungen deuten:** Ist die Breite 10 m, ist die Länge 15 m. Ist die Breite 15 m, ist die Länge 10 m. Beide Lösungen beschreiben denselben Spielplatz: 10 m mal 15 m.

**Probe:** Umfang 2 · (10 + 15) = 50 ✓, Fläche 10 · 15 = 150 ✓""")

A('Übung 2: Große Formel und Textaufgaben', ['m3-qg2-abc', 'm3-qg2-weg', 'm3-qg2-beet', 'm3-qg2-zahl', 'm3-qg2-ball'])

T('Das Wichtigste auf einen Blick', """| Begriff | Formel |
| Normalform | x² + p · x + q = 0 |
| kleine Lösungsformel | x₁,₂ = −[[p | 2]] ± √(([[p | 2]])² − q) |
| große Lösungsformel | x₁,₂ = [[−b ± √(b² − 4ac) | 2a]] |
| schnelle Probe (Vieta) | x₁ + x₂ = −p und x₁ · x₂ = q |

**Beispiel:** −5t² + 10t + 15 = 0 wird durch Dividieren durch −5 zur Normalform t² − 2t − 3 = 0. Die kleine Formel liefert t = 1 ± 2, also L = {−1; 3}. Die große Formel liefert direkt t = [[−10 ± 20 | −10]], dasselbe Ergebnis.

**Textaufgaben:** Variable wählen, Gleichung aufstellen, ordnen (rechts 0), lösen, Lösungen im Kontext deuten, Probe.

**Typische Fehler:** p und q ohne Vorzeichen ablesen; −[[p | 2]] falsch, wenn p negativ ist; bei negativem q unter der Wurzel subtrahieren statt addieren; bei der großen Formel nur durch 2 statt durch 2a dividieren; vor dem Lösen nicht ordnen (rechts muss 0 stehen); eine negative Zeit oder Länge als Ergebnis angeben.""")

A('Selbsttest', ['m3-qg2-st-serie', 'm3-qg2-st-mc', 'm3-qg2-st-rahmen'])

PFADE.append({'id': 'v-m3-qg-formel', 'm': 3, 'v': 1, 'neu': 'Fassung 1: Ballwurf von der Plattform des Aussichtsturms (Animation), Normalform, kleine und große Lösungsformel, schnellster Weg, Textaufgaben, Technologie.',
              'titel': 'Die Lösungsformel',
              'beschr': 'Ausflug zum Aussichtsturm: Mia wirft einen Ball von der 15 m hohen Plattform (15 + 10 · t − 5 · t² = 0). '
                        'Normalform, kleine Lösungsformel (p-q-Formel) und große Lösungsformel (a-b-c-Formel), der schnellste Lösungsweg, '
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

Mit der kleinen Lösungsformel:

~ t₁,₂ = 2 ± √(4 − 3) = 2 ± 1
~ t₁ = 1, t₂ = 3

Der Ball ist zweimal auf Höhe der Plattform: nach 1 s auf dem Weg hinauf und nach 3 s auf dem Weg hinunter. Beide Lösungen passen zum Kontext.

Eine quadratische Gleichung kann aber auch nur eine oder gar keine Lösung haben. Woran man das schon vor dem Fertigrechnen erkennt, lernst du in diesem Lernpfad.""")

T('Die Diskriminante', """**Wie oft ist der Ball 20 m hoch? Und wie oft 25 m?**

[[Klick]]

Schau zuerst zu: Der Knopf setzt die Linie auf 15 m, 20 m und 25 m und wirft jedes Mal den Ball.

[[Animation qghoehe]]

Rechnerisch geht es genauso wie bei 15 m. Entscheidend ist jeweils die Zahl unter der Wurzel:

| Höhe | Normalform und Zahl unter der Wurzel |
| 15 m | t² − 4t + 3 = 0: 2² − 3 = 1, zwei Lösungen (t = 2 ± 1) |
| 20 m | t² − 4t + 4 = 0: 2² − 4 = 0, eine Lösung (t = 2 ± 0) |
| 25 m | t² − 4t + 5 = 0: 2² − 5 = −1, keine Lösung (√(−1) gibt es nicht) |

Die Zahl unter der Wurzel heißt **Diskriminante** D (lateinisch discriminare, „unterscheiden“). Sie unterscheidet die drei Fälle.

Bei 20 m erreicht der Ball die Linie nur an seinem höchsten Punkt. Die beiden Lösungen 2 + 0 und 2 − 0 fallen zusammen, man spricht von einer **Doppellösung**. 25 m erreicht er nie.

> **Diskriminante**
> Der Ausdruck unter der Wurzel der Lösungsformel heißt Diskriminante D:
> ~ D = ([[p | 2]])² − q bzw. D = b² − 4ac
> Ist D > 0, gibt es zwei Lösungen. Ist D = 0, gibt es genau eine Lösung, x = −[[p | 2]] bzw. x = −[[b | 2a]]. Ist D < 0, gibt es keine reelle Lösung, L = { }.""")

T('Lösungsfälle schnell erkennen', """**Wie viele Lösungen haben x² − 6x + 9 = 0 und 2x² − 3x + 5 = 0? Rechne nicht fertig.**

[[Klick]]

| Gleichung | Diskriminante |
| x² − 6x + 9 = 0 | D = (−3)² − 9 = 0: eine Lösung, L = {3} |
| 2x² − 3x + 5 = 0 | D = (−3)² − 4 · 2 · 5 = 9 − 40 = −31: keine Lösung, L = { } |

Für die Anzahl der Lösungen reicht das Vorzeichen von D.

**Kurz nachgedacht:** Haben a und c verschiedene Vorzeichen, zum Beispiel bei 3x² + 7x − 2 = 0, dann gibt es immer zwei Lösungen. Warum?

[[Klick]]

Dann ist a · c negativ, also ist −4ac positiv. D = b² − 4ac ist dann eine Zahl, die nicht negativ ist (b²), plus eine positive Zahl. Also ist D > 0. Hier: D = 7² − 4 · 3 · (−2) = 49 + 24 = 73.

Auch die Sonderfälle aus dem ersten Lernpfad passen dazu: Bei x² + 16 = 0 ist p = 0 und q = 16, also D = 0 − 16 < 0, keine Lösung.""")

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

Ohne Kontext geht es genauso. Bei x² − 6x + c = 0 ist D = 9 − c:

| Parameter c | Lösungen |
| c < 9 | D > 0: zwei Lösungen |
| c = 9 | D = 0: eine Lösung, x = 3 |
| c > 9 | D < 0: keine Lösung |

> **Parameter bestimmen**
> Soll eine Gleichung genau eine Lösung haben, setzt man D = 0 und löst nach dem Parameter. Aus D > 0 bzw. D < 0 folgen die Werte für zwei bzw. keine Lösung.""")

T('Gleichung zu gegebenen Lösungen', """**Gib eine quadratische Gleichung an, die genau die Lösungen −2 und 5 hat.**

[[Klick]]

Rückwärts mit dem Produkt-Null-Satz: (x + 2) · (x − 5) = 0 hat genau die Lösungen −2 und 5. Ausmultipliziert:

~ (x + 2) · (x − 5) = 0
~ x² − 5x + 2x − 10 = 0
~ x² − 3x − 10 = 0

**Probe mit der Formel:** x = 1,5 ± √(2,25 + 10) = 1,5 ± 3,5, also −2 und 5 ✓

Es gibt unendlich viele solche Gleichungen: Multipliziert man beide Seiten mit einer Zahl ungleich 0, ändern sich die Lösungen nicht, zum Beispiel 2x² − 6x − 20 = 0.

Eine Gleichung mit der einzigen Lösung 4 ist (x − 4) · (x − 4) = 0, also x² − 8x + 16 = 0. Ihre Diskriminante ist D = 16 − 16 = 0.

> **Gleichung zu gegebenen Lösungen**
> Eine quadratische Gleichung mit den Lösungen x₁ und x₂ ist
> ~ (x − x₁) · (x − x₂) = 0""")

A('Übung 2: Parameter und Gleichung zu Lösungen', ['m3-qg3-param', 'm3-qg3-param2', 'm3-qg3-produkt', 'm3-qg3-ball'])

T('Das Wichtigste auf einen Blick', """| Diskriminante | Lösungen und Beispiel |
| D > 0 | zwei: t² − 4t + 3 = 0, D = 1, L = {1; 3} |
| D = 0 | eine (Doppellösung): t² − 4t + 4 = 0, D = 0, L = {2} |
| D < 0 | keine reelle: t² − 4t + 5 = 0, D = −1, L = { } |

| Begriff | Bedeutung |
| Diskriminante | D = ([[p | 2]])² − q bzw. D = b² − 4ac |
| Parameter | genau eine Lösung: D = 0 setzen und nach dem Parameter lösen |
| Gleichung zu Lösungen | (x − x₁) · (x − x₂) = 0 |

**Im Kontext:** Zwei Lösungen heißt beim Ball „einmal hinauf, einmal hinunter“, eine Lösung „genau am höchsten Punkt“, keine Lösung „so hoch kommt er nie“.

**Typische Fehler:** D mit falschem Vorzeichen von q berechnen; bei D = 0 zwei Lösungen angeben; bei D < 0 trotzdem weiterrechnen; bei der Gleichung zu den Lösungen die Vorzeichen vertauschen (Lösung 3 gehört zum Faktor x − 3).""")

A('Selbsttest', ['m3-qg3-st-zuord', 'm3-qg3-st-luecke', 'm3-qg3-st-param', 'm3-qg3-st-t2'])

PFADE.append({'id': 'v-m3-qg-faelle', 'm': 3, 'v': 1, 'neu': 'Fassung 1: Ball mit Höhenlinie bei 15, 20 und 25 m (Animation), Diskriminante, Lösungsfälle schnell erkennen, Parameter, Gleichung zu gegebenen Lösungen.',
              'titel': 'Lösungsfälle und Parameter',
              'beschr': 'Ausflug zum Aussichtsturm: Wann ist Mias Ball 15 m, 20 m oder 25 m hoch? Zwei, eine oder keine Lösung, Diskriminante D, '
                        'Lösungsfälle ohne Fertigrechnen, Gleichungen mit Parameter (genau eine Lösung), Gleichung zu gegebenen Lösungen, '
                        'Lösungen und Lösungsfälle im Kontext deuten (AG 2.3). Etwa 45 Minuten.',
              'schritte': _s})


# ---------------------------------------------------------------------------
# 4  Extra fürs Abendgymnasium (nicht im Maturakatalog): Vieta, Linearfaktoren, Herleitung, Lösungen in ℂ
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
| Quadratisches Ergänzen | Woher die Lösungsformel kommt |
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

| Zahlenpaar mit Produkt −15 | Summe |
| 1 und −15 | −14 |
| −1 und 15 | 14 |
| 3 und −5 | −2 ✓ |
| −3 und 5 | 2 |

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

T('Quadratisch ergänzen', """Schon vor über 1 000 Jahren hat der Mathematiker al-Chwarizmi in Bagdad quadratische Gleichungen mit Flächen gelöst. **Wie löst man x² + 6x = 16 mit einem Bild?**

[[Klick]]

Klick dich durch:

[[Animation qgergaenz]]

Dieselbe Rechnung ohne Bild:

~ x² + 6x = 16 | + 9
~ x² + 6x + 9 = 25
~ (x + 3)² = 25 | ±√
~ x + 3 = ±5 | − 3
~ x = −3 ± 5

Also x₁ = 2 und x₂ = −8, L = {−8; 2}. Das Bild zeigt nur x = 2, weil eine Seitenlänge nie negativ ist. Die Rechnung findet beide Lösungen.

Ergänzt wird immer das Quadrat der halben Zahl vor x, hier ([[6 | 2]])² = 9. Dann steht links ein vollständiges Quadrat (binomische Formel). Das heißt **quadratisches Ergänzen**.""")

T('So entsteht die Lösungsformel', """**Was kommt heraus, wenn man x² + p · x + q = 0 allgemein ergänzt?**

[[Klick]]

Zuerst q auf die rechte Seite bringen:

~ x² + p · x + q = 0 | − q
~ x² + p · x = −q

Auf beiden Seiten das Quadrat der halben Zahl p addieren:

~ x² + p · x + ([[p | 2]])² = ([[p | 2]])² − q

Links steht jetzt ein vollständiges Quadrat:

~ (x + [[p | 2]])² = ([[p | 2]])² − q

Wurzel ziehen mit ±, dann [[p | 2]] abziehen:

~ x + [[p | 2]] = ±√(([[p | 2]])² − q)
~ x = −[[p | 2]] ± √(([[p | 2]])² − q)

Das ist die kleine Lösungsformel. Die große entsteht genauso, wenn man vorher durch a dividiert.

**Kurz nachgedacht:** Warum gibt es bei D < 0 keine reelle Lösung?

[[Klick]]

In der Zeile (x + [[p | 2]])² = ([[p | 2]])² − q steht links ein Quadrat, und ein Quadrat ist nie negativ. Rechts steht D. Ist D negativ, kann die Gleichung für keine reelle Zahl x stimmen.""")

A('Übung 2: Quadratisch ergänzen', ['m3-qg4-ergaenz', 'm3-qg4-ergaenz2', 'm3-qg4-luecke'])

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

| Diskriminante | Lösungen |
| D > 0 | zwei reelle Lösungen |
| D = 0 | eine reelle Lösung |
| D < 0 | keine reelle Lösung, aber zwei komplexe Lösungen |

> **Lösungen in ℂ**
> Ist D < 0, hat die Gleichung in ℂ zwei Lösungen:
> ~ x₁,₂ = −[[p | 2]] ± √(−D) · i""")

A('Übung 3: Komplexe Lösungen', ['m3-qg4-komplex', 'm3-qg4-komplex-mc'])

T('Das Wichtigste auf einen Blick', """| Begriff | Formel |
| Satz von Vieta | x₁ + x₂ = −p und x₁ · x₂ = q |
| Linearfaktoren | a · x² + b · x + c = a · (x − x₁) · (x − x₂) |
| Quadratisch ergänzen | auf beiden Seiten ([[p | 2]])² addieren |
| Komplexe Lösungen | bei D < 0: x = −[[p | 2]] ± √(−D) · i |

| Beispiel | Lösung |
| x² + 2x − 15 = 0 | Produkt −15, Summe −2: L = {−5; 3} |
| x² + 6x = 16 | (x + 3)² = 25: L = {−8; 2} |
| x² − 2x + 5 = 0 | in ℂ: L = {1 − 2i; 1 + 2i} |

**Typische Fehler:** Bei Vieta das Vorzeichen von p vergessen (die Summe ist −p); beim Ergänzen nur links addieren; beim Zerlegen den Faktor a weglassen; √(−4) = −2 schreiben statt 2i.""")

A('Selbsttest', ['m3-qg4-st-vieta', 'm3-qg4-st-zerlegen', 'm3-qg4-st-ergaenz', 'm3-qg4-st-komplex', 'm3-qg4-st-zahlen'])

PFADE.append({'id': 'v-m3-qg-extra', 'm': 3, 'v': 1, 'neu': 'Fassung 1: Extra fürs Abendgymnasium mit Satz von Vieta, Linearfaktoren, quadratischem Ergänzen als Flächenbild (Animation) und Lösungen in ℂ.',
              'titel': 'Extra: Vieta, Herleitung und komplexe Lösungen',
              'beschr': 'Zusatzstoff am Abendgymnasium, nicht im Maturakatalog: Satz von Vieta (Lösungen erraten), Zerlegung in Linearfaktoren, '
                        'quadratisches Ergänzen als Flächenbild, Herleitung der Lösungsformel, Lösungen in den komplexen Zahlen bei D < 0. Etwa 45 Minuten.',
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
  ('qg-extra', 'Extra: Vieta, Herleitung und komplexe Lösungen',
   'Hausübung zum Extra-Lernpfad (Zusatzstoff am Abendgymnasium, nicht im Maturakatalog): Raten mit Vieta, zweite Lösung, Linearfaktoren, quadratisches Ergänzen, komplexe Lösungen und ein Beet mit Umfang und Fläche.',
   ['m3-pk-qg4-raten', 'm3-pk-qg4-zweite', 'm3-pk-qg4-zerlegen', 'm3-pk-qg4-ergaenz', 'm3-pk-qg4-komplex', 'm3-pk-qg4-mc', 'm3-pk-qg4-luecke', 'm3-pk-qg4-beet']),
]
for _kurz, _titel, _zus, _ids in _PK_LISTE:
    PAKETE.append({'id': 'pk-m3-' + _kurz, 'm': 3, 'v': PKV_M3, 'neu': PKNEU_M3, 'titel': 'Übung: ' + _titel,
                   'beschr': 'Passt zum Lernpfad „' + _titel + '“. ' + _zus, 'aufgaben': _ids})
