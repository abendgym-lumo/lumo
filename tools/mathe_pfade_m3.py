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

**Mit Technologie:**
• **GeoGebra (CAS):** Löse(15 + 10t - 5t^2 = 0, t) liefert {t = −1, t = 3}.
• **TI-Nspire CAS:** solve(15+10*t-5*t^2=0,t) liefert t = −1 or t = 3.
• **ClassPad II:** solve(15+10*t-5*t^2=0,t) liefert {t = −1, t = 3}.

Bei der 20-m-Plattform kommen die Lösungen t = 1 ± √5 heraus. Den Näherungswert t ≈ 3,24 bekommst du so: [[GeoGebra: In GeoGebra mit NLöse(…).]] [[TI-Nspire: Am TI-Nspire mit Strg + Enter.]] [[ClassPad: Am ClassPad stellst du unten in der Statusleiste von „Standard“ auf „Dezimal“ um.]]""")

A('Übung 2: Gleichungen lösen', ['m3-qg2-abc', 'm3-qg2-serie1', 'm3-qg2-buchst'])

T('Die p-q-Form', """In vielen Büchern steht noch eine zweite Formel. Dividiert man die Gleichung durch a, steht vor x² eine 1. Das ist die **p-q-Form** (Normalform), und dazu gehört die **kleine Lösungsformel**:

~ x² + p · x + q = 0
~ x₁,₂ = −[[p | 2]] ± √(([[p | 2]])² − q)

**Du brauchst sie nicht extra.** Auch diese Gleichungen löst du mit der großen Lösungsformel, mit a = 1, b = p und c = q.

Die p-q-Form kommt beim Satz von Vieta wieder vor.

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

PFADE.append({'id': 'v-m3-qg-formel', 'm': 3, 'v': 6, 'neu': 'Fassung 6: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 5: Die p-q-Form steht nur mehr kurz da, ohne zweite Rechnung. Fassung 4: Die große Lösungsformel steht jetzt am Anfang, dann Übungen zum Ablesen von a, b, c und zum Einsetzen. Die p-q-Form kommt nur noch kurz vor, der Beweis steht in einem eigenen Extra-Lernpfad. Fassung 3: Alle Rechenschritte angeschrieben, Skizzen zu den Textaufgaben, die Normalform finden die Studierenden selbst. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Ballwurf von der Plattform des Aussichtsturms (Animation), Normalform, kleine und große Lösungsformel, schnellster Weg, Textaufgaben, Technologie.',
              'titel': 'Die Lösungsformel',
              'beschr': 'Ausflug zum Aussichtsturm: Mia wirft einen Ball von der 15 m hohen Plattform (15 + 10 · t − 5 · t² = 0). '
                        'Große Lösungsformel (a-b-c-Formel): a, b, c ablesen und einsetzen, kurz die p-q-Form, der schnellste Lösungsweg, '
                        'Textaufgaben mit Deutung der Lösungen, Lösen mit Technologie (AG 2.3). Etwa 50 Minuten.',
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

A('Übung 1: Diskriminante', ['m3-qg3-d', 'm3-qg3-mc'])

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

Dieselbe Rechnung ohne Bild: Links soll (x + 3)² = x² + 2 · x · 3 + 3² stehen. Das **doppelte Produkt** ist schon da, denn 6x = 2 · x · 3. Es fehlt nur noch 3² = 9:

~ x² + 6x = 16
~ x² + 2 · x · 3 = 16 | + 3²
~ x² + 2 · x · 3 + 3² = 25
~ (x + 3)² = 25

Diese Gleichung hast du schon gelöst: L = {−8; 2}. Das Bild zeigt nur x = 2, weil eine Seitenlänge nie negativ ist. Die Rechnung findet beide Lösungen.

Ergänzt wird immer das Quadrat der halben Zahl vor x, hier ([[6 | 2]])² = 9. Dann steht links ein vollständiges Quadrat (binomische Formel). Das heißt **quadratisches Ergänzen**.""")

A('Übung: Quadratisch ergänzen', ['m3-qg4-ergaenz', 'm3-qg4-ergaenz2'])

T('Zuerst mit Zahlen', """**Löse 2x² + 3x − 2 = 0 durch quadratisches Ergänzen.**

[[Klick]]

Vor x² steht 2, das ist kein Quadrat. Multipliziert man mit 4 · 2 = 8, steht dort 16x² = (4x)², und Brüche kommen auch keine vor:

~ 2x² + 3x − 2 = 0 | · 8
~ 16x² + 24x − 16 = 0 | + 16
~ 16x² + 24x = 16

Das doppelte Produkt ist 24x = 2 · 4x · 3. Es fehlt also 3² = 9:

~ (4x)² + 2 · 4x · 3 = 16 | + 3²
~ (4x)² + 2 · 4x · 3 + 3² = 25
~ (4x + 3)² = 25 | ±√
~ 4x + 3 = ±5 | − 3
~ 4x = −3 ± 5 | : 4
~ x = [[−3 ± 5 | 4]]

~ x₁ = [[−3 − 5 | 4]] = −2
~ x₂ = [[−3 + 5 | 4]] = 0,5
~ L = {−2; 0,5}""")

T('Der Beweis', """**Mach dieselben Schritte mit a · x² + b · x + c = 0.** Statt mit 8 multipliziert man mit 4a, statt 3² ergänzt man b².

[[Klick]]

~ ax² + bx + c = 0 | · 4a
~ 4a²x² + 4abx + 4ac = 0 | − 4ac
~ 4a²x² + 4abx = −4ac | + b²

Warum + b²? Das doppelte Produkt ist 4abx = 2 · 2ax · b, zum vollständigen Quadrat fehlt also noch b²:

~ (2ax)² + 2 · 2ax · b + b² = b² − 4ac

Links steht jetzt ein Quadrat:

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

~ x = [[−p ± √(p² − 4q) | 2]]
~ x = −[[p | 2]] ± √(([[p | 2]])² − q)""")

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
T('Der Satz von Vieta', """Eine quadratische Gleichung soll die Lösungen 3 und 4 haben. **Wie könnte die Gleichung heißen?**

[[Klick]]

Ein Produkt ist 0, wenn ein Faktor 0 ist. Darum passt:

~ (x − 3) · (x − 4) = 0
~ x² − 4x − 3x + 12 = 0
~ x² − 7x + 12 = 0

**Vergleiche mit der p-q-Form x² + p · x + q = 0. Wie hängen p und q mit den Lösungen 3 und 4 zusammen?**

[[Klick]]

~ p = −7 = −(3 + 4)
~ q = 12 = 3 · 4

p ist die negative Summe der Lösungen, q ist ihr Produkt. **Gilt das immer?** Dieselbe Rechnung mit beliebigen Lösungen x₁ und x₂:

[[Klick]]

~ (x − x₁) · (x − x₂) = 0
~ x² − x₂ · x − x₁ · x + x₁ · x₂ = 0
~ x² − (x₁ + x₂) · x + x₁ · x₂ = 0

Vor x steht immer −(x₁ + x₂), ohne x steht immer x₁ · x₂. Damit ist der Satz bewiesen. Er ist nach dem französischen Mathematiker François Viète (1540 bis 1603) benannt.

> **Satz von Vieta**
> Hat x² + p · x + q = 0 die Lösungen x₁ und x₂, dann gilt
> ~ negative Summe: p = −(x₁ + x₂)
> ~ Produkt: q = x₁ · x₂""")

T('Zerlegung in Linearfaktoren', """Mit den Lösungen kann man einen quadratischen Term als Produkt schreiben. **Wie heißt 2x² − 2x − 12 als Produkt?**

[[Klick]]

Zuerst löst man 2x² − 2x − 12 = 0:

~ x₁,₂ = [[2 ± √((−2)² − 4 · 2 · (−12)) | 2 · 2]]
~ x₁,₂ = [[2 ± √100 | 4]] = [[2 ± 10 | 4]]
~ x₁ = 3
~ x₂ = −2

Zu jeder Lösung gehört eine Klammer. Die Zahl 2 vor x² bleibt vorne stehen:

~ 2x² − 2x − 12 = 2 · (x − 3) · (x + 2)

> **Zerlegung in Linearfaktoren**
> Hat a · x² + b · x + c = 0 die Lösungen x₁ und x₂, dann gilt
> ~ a · x² + b · x + c = a · (x − x₁) · (x − x₂)""")

A('Übung 1: Vieta und Linearfaktoren', ['m3-qg4-buchst', 'm3-qg4-zerlegen'])

T('Komplexe Lösungen', """**Löse x² − 2x + 5 = 0.**

[[Klick]]

~ x₁,₂ = [[2 ± √((−2)² − 4 · 1 · 5) | 2]]
~ x₁,₂ = [[2 ± √(−16) | 2]]

In ℝ gibt es keine Lösung, weil unter der Wurzel eine negative Zahl steht. In den komplexen Zahlen ℂ gibt es die **imaginäre Einheit** i mit i² = −1. Damit ist

~ √(−16) = 4i, denn (4i)² = 16 · i² = −16

Das setzt man in die Lösungsformel ein:

[[Klick]]

~ x₁,₂ = [[2 ± 4i | 2]] = 1 ± 2i
~ L = {1 − 2i; 1 + 2i}""")

A('Übung 2: Komplexe Lösungen', ['m3-qg4-komplex'])

T('Das Wichtigste auf einen Blick', """| Begriff | Formel |
| Satz von Vieta | p = −(x₁ + x₂) und q = x₁ · x₂ |
| Linearfaktoren | a · x² + b · x + c = a · (x − x₁) · (x − x₂) |
| Komplexe Lösungen | √(−16) = 4i, denn i² = −1 |

| Beispiel | Ergebnis |
| Lösungen 3 und 4 | x² − 7x + 12 = 0 |
| 2x² − 2x − 12 | 2 · (x − 3) · (x + 2) |
| x² − 2x + 5 = 0 | in ℂ: L = {1 − 2i; 1 + 2i} |

**Typische Fehler:** Bei Vieta das Minus vor der Summe vergessen; beim Zerlegen den Faktor a weglassen; √(−4) = −2 schreiben statt 2i.""")

A('Selbsttest', ['m3-qg4-st-vieta', 'm3-qg4-st-zerlegen', 'm3-qg4-st-komplex', 'm3-qg4-st-zahlen'])

PFADE.append({'id': 'v-m3-qg-extra', 'm': 3, 'v': 4, 'neu': 'Fassung 4: Neuer Einstieg über die Lösungen 3 und 4 mit Beweis des Satzes von Vieta, kein Raten mehr, Linearfaktoren und komplexe Lösungen gekürzt. Fassung 3: Komplexe Lösungen mit der großen Lösungsformel, neue Aufgabe von Zahlen zu Buchstaben. Quadratisches Ergänzen und Beweis der Lösungsformel stehen jetzt in einem eigenen Extra-Lernpfad. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Extra fürs Abendgymnasium mit Satz von Vieta, Linearfaktoren, quadratischem Ergänzen als Flächenbild (Animation) und Lösungen in ℂ.',
              'titel': 'Extra: Vieta und komplexe Lösungen',
              'beschr': 'Zusatzstoff am Abendgymnasium, nicht im Maturakatalog: Satz von Vieta mit Beweis, Zerlegung in Linearfaktoren, '
                        'Lösungen in den komplexen Zahlen bei D < 0. Etwa 20 Minuten.',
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
| jeder Zahl die Zahlen, deren Quadrat sie ist | nein, zu 9 gehören 3 und −3 |""")

A('Übung 1: Funktion oder nicht?', ['m3-fg1-zuord', 'm3-fg1-graphen', 'm3-fg1-tabelle'])

T('Darstellungen, Definitionsmenge und Wertemenge', """Die Beet-Funktion A(x) = x · (10 − x) kennst du jetzt auf vier Arten: in Worten, als Formel, als Tabelle und als Graph. **Welche Breiten x sind beim Beet überhaupt sinnvoll?**

[[Klick]]

[[Bild fk-dw]]

Sinnvoll sind Breiten von 0 m bis 10 m. Bei 0 m und bei 10 m ist das Beet nur noch ein Strich mit der Fläche 0. Die Flächen liegen dann zwischen 0 m² und 25 m². Die Definitionsmenge ist also D = [0; 10], die Wertemenge W = [0; 25].

> **Definitionsmenge und Wertemenge**
> Definitionsmenge D: alle Zahlen x, die man einsetzen darf oder die im Kontext sinnvoll sind.
> Wertemenge W: alle Funktionswerte, die dabei vorkommen.

Kurz schreibt man A(x) = x · (10 − x). Ausführlich, mit der Definitionsmenge, heißt es:

~ A: [0; 10] → ℝ, x ↦ x · (10 − x)

Oft liest du „Gegeben ist die Funktion f: ℝ → ℝ mit f(x) = …“. Das heißt: Du darfst jede reelle Zahl einsetzen, und die Funktionswerte sind reelle Zahlen.""")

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

Nicht immer darf man verbinden: Kostet eine Kinokarte 9 €, gibt es für 1, 2, 3, … Karten nur einzelne Punkte, denn 2,5 Karten kann man nicht kaufen.""")

T('Werte ablesen und deuten', """Lena erntet in ihrem Beet Tomaten und verkauft sie am Bauernmarkt um 3 € pro Kilogramm. **Wie kommst du zu einer Formel für den Preis von x kg Tomaten?**

[[Klick]]

| Masse | [[+]] Preis |
| 1 kg | 3 · 1 = 3 € |
| 2 kg | 3 · 2 = 6 € |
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
> [[Bild fk-ablesen-allg]]
> | gesucht | rechnerisch |
> | Funktions­wert f(a) | a in die Formel einsetzen |
> | Stelle x mit f(x) = b | die Gleichung lösen |
> Deute die Werte immer im Kontext: Was bedeuten x und f(x), mit Einheiten?
> Ein Wertepaar (a | f(a)) ist ein Punkt des Graphen.

**Mit Technologie** speicherst du die Funktion und rechnest dann mit ihr:
• **GeoGebra (CAS):** P(x):=3*x, dann liefert P(4) den Wert 12 und Löse(P(x)=18) die Lösung {x = 6}.
• **TI-Nspire CAS:** Define p(x)=3*x, dann p(4) und solve(p(x)=18,x)
• **ClassPad II:** Define p(x)=3*x, dann p(4) und solve(p(x)=18,x)""")

A('Übung 2: Tabelle, Graph und Werte', ['m3-fg2-punkte', 'm3-fg2-tabelle', 'm3-fg2-ablesen', 'm3-fg2-tanken'])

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
PFADE.append({'id': 'v-m3-fkt-grund', 'm': 3, 'v': 6, 'neu': 'Fassung 6: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 5: Bilder stehen neben dem Text, Aufgaben zum Temperaturgraphen zusammengefasst, Tanken jetzt von Zahlen zu Buchstaben mit selbst aufgestellter Formel. Fassung 4: Tee-Animation Punkt für Punkt per Klick, neue Übung „Punkte selbst eintragen“, Werte ablesen und deuten jetzt mit dem Tomatenpreis P(x) = 3 · x (ohne quadratische Gleichung), nur noch Grundbegriffe: Funktionstypen und Formeln mit mehreren Größen stehen jetzt im Lernpfad „Potenzfunktionen“. Fassung 3: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 2: Aufgaben zu Formeln mit mehreren Größen auch der Grundkompetenz FA 1.8 zugeordnet. Fassung 1: Gartenbeet mit 20 m Zaun (Animation), Funktionsbegriff mit Pfeildiagramm, Funktion am Graphen erkennen, Definitions- und Wertemenge, Tabelle und Graph (Animation Tee), Werte ablesen und deuten, Formeln als Funktionen.',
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

**Was kostet eine Fahrt von 10 Minuten? Und eine von x Minuten?**

[[Klick]]

[[Animation lfscooter]]

~ K(10) = 0,25 · 10 + 1 = 3,5

Nach 10 Minuten zahlt Mia 3,50 €. Nach x Minuten zahlt sie

~ K(x) = 0,25 · x + 1

K ist eine **lineare Funktion**. In diesem Lernpfad lernst du, was die beiden Zahlen 0,25 und 1 bedeuten, wie man den Graphen zeichnet und wie man die Gleichung aufstellt.""")

T('Mias Tarif: Was bedeuten 0,25 und 1?', """Mias Tarif ist K(x) = 0,25 · x + 1. **Was zahlt Mia nach 0 Minuten?**

[[Klick]]

~ K(0) = 0,25 · 0 + 1 = 1

**Die Zahl 1** ist der Startwert: Nach 0 Minuten zahlt Mia schon 1 € für das Freischalten.

**Um wie viel wird die Fahrt mit jeder weiteren Minute teurer?**

[[Klick]]

[[Bild lf-tab-mia]]

**Die Zahl 0,25** ist der Preis pro Minute: Jede Minute mehr kostet 0,25 € mehr.

Vier Minuten mehr kosten 4 · 0,25 € = 1 € mehr.

**Und wie sieht man die beiden Zahlen im Graphen?**

[[Klick]]

[[Bild lf-k-scooter]]

Der Graph beginnt im Punkt (0 | 1).

Die Pfeile aus der Tabelle werden hier zu **Steigungsdreiecken**. Rot: 1 nach rechts und 0,25 nach oben. Grün: 4 nach rechts und 1 nach oben. Die Steigung ist bei beiden gleich:

~ [[0,25 | 1]] = [[1 | 4]] = 0,25

Steigung ist Höhe durch Breite, auf Englisch „rise over run“.""")

T('Allgemein: f(x) = k · x + d', """Mias Tarif war ein Beispiel. **Jede lineare Funktion ist so gebaut. Statt 0,25 schreibt man k, statt 1 schreibt man d.**

[[Klick]]

> **Lineare Funktion**
> [[Bild lf-allg]]
> ~ f(x) = k · x + d
> **d** ist der Startwert (Achsenabschnitt). Der Graph schneidet die senkrechte Achse im Punkt (0 | d).
> ~ d = f(0)
> **k** ist die Steigung, also Höhe durch Breite eines Steigungsdreiecks.
> ~ k = [[Δf | Δx]] = [[f(x₂) − f(x₁) | x₂ − x₁]]

Δ (gelesen „Delta“) ist das griechische D und steht für Differenz.

**Was passiert mit f(x), wenn x um 1 oder um h größer wird?**

[[Klick]]

[[Bild lf-tab-allg]]

> **Wenn x größer wird**
> Wird x um 1 größer, ändert sich f(x) um k:
> ~ f(x + 1) = f(x) + k
> Wird x um h größer, ändert sich f(x) um h · k:
> ~ f(x + h) = f(x) + h · k""")

T('Linear oder nicht?', """Gehört diese Tabelle zu einer linearen Funktion?

| x | 0 | 2 | 3 | 6 |
| f(x) | 1 | 5 | 7 | 13 |

[[Klick]]

Die Schritte bei x sind verschieden groß, darum rechnet man die Änderung pro Einheit von x aus:

| Änderung bei x | [[+]] Änderung bei f(x) | [[+]] Steigung [[Δf | Δx]] |
| Δx = 2 − 0 = 2 | Δf = 5 − 1 = 4 | [[4 | 2]] = 2 |
| Δx = 3 − 2 = 1 | Δf = 7 − 5 = 2 | [[2 | 1]] = 2 |
| Δx = 6 − 3 = 3 | Δf = 13 − 7 = 6 | [[6 | 3]] = 2 |

[[Klick]]

Ja. Die Steigung ist überall k = 2, und bei x = 0 steht d = 1. Also ist f(x) = 2 · x + 1.

> **Lineare Funktion erkennen**
> | Darstellung | Woran man sie erkennt |
> | in Worten | pro Einheit von x immer gleich viel dazu oder weg |
> | Tabelle | [[Δf | Δx]] ist überall gleich |
> | Gleichung | f(x) = k · x + d mit festen Zahlen k und d |
> | Graph | eine Gerade, aber keine senkrechte |""")

T('Was bewirken k und d?', """In der Animation kannst du k und d mit den Reglern verändern. **Was passiert mit dem Graphen, wenn du k veränderst? Und was macht d?**

[[Animation lfkd]]

[[Klick]]

> **Wirkung von k und d**
> | Parameter | Wirkung auf den Graphen |
> | k > 0 | Der Graph steigt. |
> | k < 0 | Der Graph fällt. |
> | k = 0 | Der Graph ist waagrecht (konstante Funktion). |
> | k ändern | Der Graph dreht sich um (0 | d). Je weiter k von 0 weg ist, desto steiler ist er. |
> | d ändern | Der Graph wird nach oben oder unten verschoben. |""")

A('Übung 1: Lineare Funktionen erkennen, k und d', ['m3-lf1-kd', 'm3-lf1-tabelle', 'm3-lf1-erkennen', 'm3-lf1-graph'])

T('Graphen zeichnen und Schnittpunkte mit den Achsen', """**Wie zeichnet man den Graphen von f(x) = −0,75 · x + 4 ohne Wertetabelle?**

[[Klick]]

[[Bild lf-zeichnen]]

**Startpunkt:** d = 4, also (0 | 4).

**Steigungsdreieck:** k = −0,75 = −[[3 | 4]]. Das Minus heißt: nach unten.

~ 1 nach rechts → [[3 | 4]] nach unten | · 4
~ 4 nach rechts → 3 nach unten

So kommt man vom Startpunkt zum Punkt (4 | 1). Die Gerade geht durch beide Punkte.

**Wo schneidet der Graph von g(x) = 0,5 · x − 2 die beiden Achsen?**

[[Klick]]

[[Bild lf-achsen]]

**Senkrechte Achse:** Dort ist x = 0.

~ g(0) = 0,5 · 0 − 2 = −2

Der Schnittpunkt ist (0 | −2).

**Waagrechte Achse:** Dort ist g(x) = 0. Diese Stelle heißt **Nullstelle**.

~ 0,5 · x − 2 = 0 | + 2
~ 0,5 · x = 2 | : 0,5
~ x = 4

Der Schnittpunkt ist N = (4 | 0).

> **Schnittpunkte mit den Achsen**
> | Achse | Rechnung |
> | senkrecht | x = 0 einsetzen, das ergibt den Punkt (0 | d) |
> | waagrecht | f(x) = 0 nach x lösen, das ergibt die Nullstelle |

**Mit Technologie** bekommst du x = 4. Alle Programme verwenden den Dezimalpunkt.
• **GeoGebra (CAS):** Löse(0.5x − 2 = 0, x)
• **TI-Nspire CAS:** solve(0.5x − 2 = 0, x)
• **ClassPad II:** solve(0.5x − 2 = 0, x)""")

T('Funktionsgleichung aufstellen mit dem Steigungsdreieck', """Mia weiß nicht mehr, wie viel das Freischalten kostet. Sie weiß nur noch: Für 6 Minuten zahlte sie 2,50 €, für 14 Minuten 4,50 €. **Wie lautet die Funktionsgleichung K(x) = k · x + d?**

[[Klick]]

[[Bild lf-zwei]]

Die Punkte P = (6 | 2,5) und Q = (14 | 4,5) liegen auf dem Graphen. **Zuerst k** aus dem Steigungsdreieck:

~ k = [[4,5 − 2,5 | 14 − 6]] = [[2 | 8]] = 0,25

**Dann d:** P = (6 | 2,5) einsetzen.

~ K(6) = 0,25 · 6 + d = 2,5
~ 1,5 + d = 2,5 | − 1,5
~ d = 1

Also ist K(x) = 0,25 · x + 1. Probe mit Q: 0,25 · 14 + 1 = 4,5 ✓

> **Gerade durch zwei Punkte**
> Gegeben sind P = (x₁ | y₁) und Q = (x₂ | y₂) mit x₁ ≠ x₂.
> ~ Steigung: k = [[y₂ − y₁ | x₂ − x₁]]
> Für d einen der Punkte in f(x) = k · x + d einsetzen.

**Eine Gerade geht durch P = (−2 | 7) und Q = (4 | −2). Wie lautet ihre Gleichung?**

[[Klick]]

[[Bild lf-zwei-b]]

~ k = [[−2 − 7 | 4 − (−2)]] = [[−9 | 6]] = −1,5

P = (−2 | 7) einsetzen:

~ f(−2) = −1,5 · (−2) + d = 7
~ 3 + d = 7 | − 3
~ d = 4

Also ist f(x) = −1,5 · x + 4.""")

T('Zweiter Weg: Punkte einsetzen, Gleichungssystem lösen', """Dieser Weg geht auch bei anderen Funktionen, zum Beispiel bei quadratischen. **Wie erhält man k und d, wenn man nur P = (6 | 2,5) und Q = (14 | 4,5) einsetzt?**

[[Klick]]

Jeder Punkt ergibt eine Gleichung. Man setzt ihn in K(x) = k · x + d ein:

~ I: K(6) = k · 6 + d = 2,5
~ II: K(14) = k · 14 + d = 4,5

Zieht man I von II ab, fällt d weg:

~ II − I: 8k = 2 | : 8
~ k = 0,25

k in I einsetzen:

~ 0,25 · 6 + d = 2,5
~ 1,5 + d = 2,5 | − 1,5
~ d = 1

Also ist K(x) = 0,25 · x + 1, wie vorhin.

> **Parameter einer Funktion bestimmen**
> | Schritt | Was ist zu tun? |
> | 1. Ansatz | Funktionsgleichung mit Parametern anschreiben, hier f(x) = k · x + d |
> | 2. Einsetzen | Für jeden Punkt f(x₁) = y₁ anschreiben, das ergibt je eine Gleichung |
> | 3. Lösen | Gleichungssystem lösen und die Parameter in den Ansatz einsetzen |
> Man braucht so viele Punkte, wie Parameter gesucht sind.

**Mit Technologie** bekommst du k = 0,25 und d = 1:
• **GeoGebra (CAS):** Löse({6k + d = 2.5, 14k + d = 4.5}, {k, d})
• **TI-Nspire CAS:** solve({6k + d = 2.5, 14k + d = 4.5}, {k, d})
• **ClassPad II:** solve({6k + d = 2.5, 14k + d = 4.5}, {k, d})""")

A('Übung 2: Zeichnen, Nullstellen, Gleichung aufstellen', ['m3-lf1-gerade1', 'm3-lf1-gerade2', 'm3-lf1-achsen', 'm3-lf1-zweipunkte', 'm3-lf1-zweigl', 'm3-lf1-punkt', 'm3-lf1-fxh'])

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
| Gerade durch P und Q | k = [[y₂ − y₁ | x₂ − x₁]], dann einen Punkt einsetzen und d berechnen. Oder: beide Punkte in f(x) = k · x + d einsetzen und das Gleichungssystem lösen |

**Typische Fehler:** Bei f(x) = 5 − 2 · x ist k = −2 und d = 5, nicht umgekehrt. Δx und Δf vertauscht (k ist Höhe durch Breite). Minus bei negativen Koordinaten vergessen: 4 − (−2) = 6. Nullstelle (f(x) = 0) und Startwert (x = 0) verwechselt.""")

A('Selbsttest', ['m3-lf1-st-zuord', 'm3-lf1-st-2aus5', 'm3-lf1-st-luecke', 'm3-lf1-st-tank'])

PFADE.append({'id': 'v-m3-lf-kd', 'm': 3, 'v': 7, 'neu': 'Fassung 7: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 6: Beim Einsetzen von Punkten steht jetzt überall dieselbe Gleichungskette, zum Beispiel I: K(6) = k · 6 + d = 2,5. Der TI-Nspire-Befehl für das Gleichungssystem steht mit geschwungenen Klammern. Fassung 5: Tabelle bei „Linear oder nicht?“ mit Δx und Δf. Fassung 4: Zuerst nur Mias Tarif mit der Bedeutung von k und d, danach allgemein f(x) = k · x + d mit Tabelle und Skizze. Fassung 3: Kürzer, Bilder neben dem Text, Schnittpunkte mit den Achsen von Zahlen zu Buchstaben. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Mia fährt E-Scooter (Animation), vier Darstellungen, Startwert d und Steigung k mit Steigungsdreiecken, Wirkung von k und d (Regler), Graphen zeichnen, Nullstelle, Gerade durch zwei Punkte.',
              'titel': 'Lineare Funktionen: k und d',
              'beschr': 'Mia fährt E-Scooter (Freischalten 1 €, 0,25 € pro Minute): zuerst k und d in Tabelle und Graph von Mias Tarif, '
                        'dann allgemein f(x) = k · x + d mit Steigungsdreiecken und f(x + 1) = f(x) + k, lineare Funktionen erkennen, Wirkung von k und d mit Reglern, Graphen zeichnen, '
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

Beide Kosten sind lineare Funktionen der Strecke x in km:

~ A(x) = 0,4 · x
~ B(x) = 0,15 · x + 30

Für 160 km ergibt das:

~ A(160) = 0,4 · 160 = 64
~ B(160) = 0,15 · 160 + 30 = 54

Tarif B ist um 10 € billiger. Bei kurzen Fahrten ist es umgekehrt: Für 50 km zahlt man bei A nur 20 €, bei B schon 37,50 €.

In diesem Lernpfad vergleichst du zuerst diese beiden Tarife genau. Danach geht es um direkte Proportionalität und um die Frage, wann ein lineares Modell passt.""")

T('k und d im Sachzusammenhang', """Tarif B: B(x) = 0,15 · x + 30 (x in km, B(x) in €). **Was bedeuten die Zahlen 0,15 und 30 für Mia? Welche Einheiten haben sie?**

[[Klick]]

[[Bild lf2-deuten]]

| Zahl | [[+]] Bedeutung für Mia |
| d = 30 € | Grundgebühr: So viel kostet das Auto schon vor dem Losfahren. |
| k = 0,15 € pro km | Jeder weitere Kilometer kostet 0,15 € mehr. |

> **k und d im Sachzusammenhang**
> | Parameter | Bedeutung |
> | d = f(0) | Wert zu Beginn (x = 0), Einheit wie f(x) |
> | k | Änderung, wenn x um 1 größer wird, Einheit von f(x) pro Einheit von x |

**Was gibt B(150) − B(100) im Sachzusammenhang an?**

[[Klick]]

So viel mehr kostet eine Fahrt über 150 km als eine über 100 km. Das sind 50 Kilometer mehr:

~ B(150) − B(100) = 50 · 0,15 = 7,5

Die längere Fahrt kostet 7,50 € mehr.""")

A('Übung 1: k und d im Sachzusammenhang', ['m3-lf2-deuten', 'm3-lf2-differenz', 'm3-lf2-taxi', 'm3-lf2-param'])

T('Zwei lineare Funktionen vergleichen', """Die beiden Leihauto-Tarife sind A(x) = 0,4 · x und B(x) = 0,15 · x + 30 (x in km, Kosten in €). **Ab welcher Strecke ist Tarif B billiger?**

[[Klick]]

[[Bild lf2-tarife]]

Gleich teuer sind beide dort, wo sich die Graphen schneiden:

~ 0,4 · x = 0,15 · x + 30 | − 0,15 · x
~ 0,25 · x = 30 | : 0,25
~ x = 120

Die Kosten bei 120 km:

~ A(120) = 0,4 · 120 = 48

Bei 120 km kosten beide Tarife 48 €. Bei längeren Fahrten ist B billiger, weil sein Graph dort unter dem von A liegt.

> **Zwei lineare Funktionen vergleichen**
> Schnittpunkt der Graphen: Funktionsterme gleichsetzen und nach x lösen.
> ~ f(x) = g(x)
> Den Funktionswert erhält man durch Einsetzen in f oder g.
> Links und rechts vom Schnittpunkt sieht man, welche Funktion die kleineren Werte hat.

**Mit Technologie** bekommst du x = 120:
• **GeoGebra (CAS):** Löse(0.4x = 0.15x + 30, x), graphisch mit Schneide(f, g)
• **TI-Nspire CAS:** solve(0.4x = 0.15x + 30, x), graphisch mit Graph analysieren › Schnittpunkt
• **ClassPad II:** solve(0.4x = 0.15x + 30, x), graphisch mit Analyse › Grafische Lösung › Schnittpunkt""")

A('Übung 2: Zwei Funktionen vergleichen', ['m3-lf2-strom', 'm3-lf2-tanks'])

T('Direkte Proportionalität', """Tarif A: A(x) = 0,4 · x. Tarif B: B(x) = 0,15 · x + 30. **Mia fährt einmal 100 km und einmal 200 km. Bei welchem Tarif kostet die doppelte Strecke das Doppelte?**

[[Klick]]

[[Bild lf2-prop]]

| Strecke | 100 km | 200 km |
| Tarif A | [[+]] 40 € | [[+]] 80 € |
| Tarif B | [[+]] 45 € | [[+]] 60 € |

[[Klick]]

Nur bei Tarif A, weil es dort keine Grundgebühr gibt. Pro Kilometer zahlt man immer gleich viel:

~ [[40 | 100]] = [[80 | 200]] = 0,4

Man sagt: Die Kosten sind **direkt proportional** zur Strecke.

> **Direkte Proportionalität**
> ~ f(x) = k · x
> Das ist eine lineare Funktion mit d = 0. Ihr Graph ist eine Gerade durch den Ursprung.
> Verdoppelt (verdreifacht, halbiert) man x, so verdoppelt (verdreifacht, halbiert) sich auch f(x).
> Kurz schreibt man f(x) ~ x. Der Proportionalitätsfaktor ist
> ~ k = [[f(x) | x]]

Viele Formeln aus der Physik beschreiben eine direkte Proportionalität:

| Formel | in Worten |
| s = v · t | **Weg s ~ Zeit t:** Je länger man mit gleicher Geschwindigkeit v unterwegs ist, desto größer ist der zurückgelegte Weg. Doppelte Zeit, doppelter Weg. |
| U = R · I | **Spannung U ~ Stromstärke I:** Je mehr Strom durch denselben Widerstand R fließt, desto größer ist die Spannung. Doppelte Stromstärke, doppelte Spannung. |
| m = ρ · V | **Masse m ~ Volumen V:** Je mehr man von einem Stoff mit der Dichte ρ hat, desto schwerer ist er. Doppeltes Volumen, doppelte Masse. |

Der Proportionalitätsfaktor k ist hier v, R oder ρ.""")

T('Rechnen mit direkter Proportionalität', """Mias Leihauto braucht auf 75 km 6 L Benzin. Der Verbrauch V(x) ist direkt proportional zur Strecke x. **Wie viel Benzin braucht es für 200 km? Wie weit kommt es mit 30 L?**

[[Klick]]

Ansatz für eine direkte Proportionalität:

~ V(x) = k · x

Bekannt ist V(75) = 6. Einsetzen ergibt k:

~ V(75) = k · 75 = 6 | : 75
~ k = 0,08

Die Funktionsgleichung ist V(x) = 0,08 · x. Pro Kilometer braucht das Auto 0,08 L.

[[Klick]]

~ V(200) = 0,08 · 200 = 16

Für 200 km braucht es 16 L.

[[Klick]]

~ 0,08 · x = 30 | : 0,08
~ x = 375

Mit 30 L kommt es 375 km weit.

**Was bedeutet der Kehrwert von k?**

[[Klick]]

~ [[1 | k]] = [[1 | 0,08]] = 12,5

Die Einheit ist jetzt Kilometer pro Liter: Mit einem Liter kommt das Auto 12,5 km weit.""")

A('Übung 3: Direkte Proportionalität', ['m3-lf2-prop-erkennen', 'm3-lf2-prop-rechnen', 'm3-lf2-prop-tabelle', 'm3-lf2-prop-luecke'])

T('Passt ein lineares Modell?', """Eine Kerze wird angezündet, ihre Länge h(t) in cm wird jede Stunde gemessen (t in Stunden):

| t | 0 | 1 | 2 | 3 | 4 | 5 |
| h(t) | 20,0 | 18,7 | 17,5 | 16,1 | 14,9 | 13,6 |

**Passt hier ein lineares Modell? Wie lange brennt die Kerze ungefähr?**

[[Klick]]

[[Bild lf2-kerze]]

Die Kerze wird jede Stunde um 1,2 bis 1,4 cm kürzer. Die Änderungen sind fast gleich groß, ein lineares Modell passt gut. Im Mittel ändert sich die Länge pro Stunde um

~ k = [[13,6 − 20,0 | 5]] ≈ −1,3

Das Modell ist h(t) = 20 − 1,3 · t. Abgebrannt ist die Kerze, wenn h(t) = 0 ist:

~ 20 − 1,3 · t = 0 | + 1,3 · t
~ 20 = 1,3 · t | : 1,3
~ t ≈ 15,4

Die Kerze brennt etwa 15 Stunden. Danach liefert das Modell negative Längen, das ist Unsinn. Es gilt nur für 0 ≤ t ≤ 15,4. Diesen Bereich nennt man **Gültigkeitsbereich** des Modells.""")

T('Wann passt kein lineares Modell?', """Eine Faustregel aus der Fahrschule lautet: Bremsweg in m ≈ ([[v | 10]])², v in km/h. **Ist der Bremsweg eine lineare Funktion der Geschwindigkeit?**

[[Klick]]

[[Bild lf2-bremsweg]]

| v in km/h | 50 | 100 |
| Bremsweg in m | [[+]] 25 | [[+]] 100 |

[[Klick]]

Nein. Bei doppelter Geschwindigkeit ist der Bremsweg 4-mal so lang. Pro 10 km/h mehr kommt immer mehr Bremsweg dazu, der Graph wird immer steiler.

> **Ist ein lineares Modell angemessen?**
> | Änderungen bei gleich großen x-Schritten | lineares Modell |
> | (ungefähr) gleich groß | passt |
> | immer größer oder immer kleiner | passt nicht |
> Jedes Modell gilt nur in seinem Gültigkeitsbereich.""")

A('Übung 4: Passt das Modell?', ['m3-lf2-angemessen', 'm3-lf2-gueltig'])

T('Das Wichtigste auf einen Blick', """[[Bild lf2-deuten]]

| Begriff | Bedeutung im Sachzusammenhang |
| d = f(0) | Wert zu Beginn (bei x = 0), Einheit wie f(x), zum Beispiel Grundgebühr 30 € |
| k | Änderung pro Einheit von x, Einheit „Einheit von f(x) pro Einheit von x“, zum Beispiel 0,15 € pro km |
| f(x + h) − f(x) = h · k | Änderung, wenn x um h größer wird |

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

PFADE.append({'id': 'v-m3-lf-modelle', 'm': 3, 'v': 6, 'neu': 'Fassung 6: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 5: Beim Einsetzen von Punkten steht jetzt überall dieselbe Gleichungskette, zum Beispiel I: K(6) = k · 6 + d = 2,5. Fassung 4: Kürzer und neu geordnet (zuerst die Tarife, dann direkte Proportionalität, dann Modelle prüfen), Bilder neben dem Text, Taxifahrt von Zahlen zu Buchstaben. Fassung 3: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 2: Drei Tabellen am Handy schmäler (zwei Spalten).',
              'titel': 'Lineare Modelle und direkte Proportionalität',
              'beschr': 'Mia leiht ein Auto (Tarif A 0,40 € pro km, Tarif B 30 € + 0,15 € pro km): k und d im Sachzusammenhang mit Einheiten, f(x + h) − f(x), '
                        'zwei lineare Funktionen vergleichen, direkte Proportionalität f(x) = k · x (rechnen mit k, Beispiele aus der Physik), '
                        'ist ein lineares Modell angemessen (Messwerte, Gültigkeitsbereich, Gegenbeispiel) (FA 2.2, 2.3, 2.5, 2.6). Etwa 50 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# Q1  Quadratische Funktionen 1: Graph und Parameter (FA 3.1–3.3 für a · x² + c, FA 4.1 und 4.3), Johannes 27.12.2026, 11:39
#     („Mache dann nichtlineare Fkt. (Quadratische Fkt. - da kannst du Querverbindungen zu Diskriminante machen - Indirekte
#     Proportionalitätsfkt. - und auch Potenzfkt.)“, 11:40 Katalog FA 3). Ideen aus seinen Prüfungsfragen M3 und einem Übungsblatt
#     (Wertetabelle und Graph, Scheitel berechnen, Gleichung aus Punkten). Eigene Kontexte, Bilder und Zahlen.
#     Roter Faden: Springbrunnen h(x) = −0,5 · x² + 2 · x (Animation qfbrunnen), Animationen qfac (a und c) und qfabc (b), patch156.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Im Park steht ein Springbrunnen. Die Düse sitzt am Boden und spritzt das Wasser schräg nach oben. Für den Wasserstrahl gilt h(x) = −0,5 · x² + 2 · x (x waagrechter Abstand von der Düse, h(x) Höhe, beides in m). **Wie hoch spritzt das Wasser, und wie weit von der Düse landet es?**

[[Klick]]

[[Animation qfbrunnen]]

| x in m | h(x) in m |
| 0 | 0 |
| 1 | 1,5 |
| 2 | 2 |
| 3 | 1,5 |
| 4 | 0 |

Das Wasser steigt bis 2 m Höhe und landet 4 m von der Düse entfernt. Die Werte sind symmetrisch: h(1) = h(3) = 1,5. So einen Bogen nennt man **Parabel**, der höchste Punkt (2 | 2) ist ihr **Scheitel**.""")

T('Allgemein: f(x) = a · x² + b · x + c', """**Wie sieht der Graph einer quadratischen Funktion allgemein aus?**

[[Klick]]

[[Bild qf-allg]]

> **Quadratische Funktion**
> ~ f(x) = a · x² + b · x + c mit a ≠ 0
> Der Graph ist eine Parabel. Der Scheitel S ist ihr höchster oder tiefster Punkt.
> Die Parabel ist symmetrisch zur senkrechten Geraden durch den Scheitel (Symmetrieachse).

Setzt man x = 0 ein, bleibt nur c übrig: f(0) = c. Der Graph schneidet die y-Achse also im Punkt (0 | c).""")

T('Nullstellen berechnen', """**Wie berechnet man, wo das Wasser landet?** Dort ist die Höhe 0, also h(x) = 0.

[[Klick]]

Das ist eine quadratische Gleichung mit a = −0,5, b = 2 und c = 0:

~ −0,5 · x² + 2 · x = 0
~ x₁,₂ = [[−2 ± √(2² − 4 · (−0,5) · 0) | 2 · (−0,5)]]
~ x₁,₂ = [[−2 ± √4 | −1]] = [[−2 ± 2 | −1]]
~ x₁ = [[−2 + 2 | −1]] = 0
~ x₂ = [[−2 − 2 | −1]] = 4

Bei x₁ = 0 ist die Düse, bei x₂ = 4 landet das Wasser.

> **Nullstellen**
> ~ f(x) = 0
> Die Lösungen dieser Gleichung heißen Nullstellen von f. Dort schneidet oder berührt der Graph die x-Achse.

**Mit Technologie:**
• **GeoGebra (CAS):** h(x):=-0.5x^2+2x speichern, dann Löse(h(x)=0)
• **TI-Nspire CAS:** solve(-0.5x^2+2x=0,x)
• **ClassPad II:** solve(-0.5x^2+2x=0,x)""")

T('Scheitelformel', """**Wie berechnet man den Scheitel von f(x) = a · x² + b · x + c?**

[[Klick]]

[[Bild qf-mitte]]

> **Scheitelformel**
> ~ xₛ = −[[b | 2 · a]]
> ~ yₛ = f(xₛ)

**Warum?** Teilt man den Bruch in der großen Lösungsformel auf, dann steht die Formel schon da:

~ x₁,₂ = −[[b | 2 · a]] ± [[√(b² − 4 · a · c) | 2 · a]]

Von −[[b | 2 · a]] geht es gleich weit nach links und nach rechts zu den Nullstellen. Der Scheitel liegt genau in der Mitte.""")

T('Den Scheitel berechnen', """**Wo ist der höchste Punkt des Springbrunnens h(x) = −0,5 · x² + 2 · x?**

[[Klick]]

[[Bild qf-scheitel]]

Hier ist a = −0,5 und b = 2:

~ xₛ = −[[2 | 2 · (−0,5)]] = −[[2 | −1]] = 2
~ yₛ = h(2) = −0,5 · 2² + 2 · 2 = 2

Der Scheitel ist S = (2 | 2).

**Wo liegt der Scheitel von f(x) = 2 · x² − 8 · x + 3?**

[[Klick]]

Hier ist a = 2 und b = −8:

~ xₛ = −[[−8 | 2 · 2]] = [[8 | 4]] = 2
~ yₛ = f(2) = 2 · 2² − 8 · 2 + 3 = 8 − 16 + 3 = −5

Der Scheitel ist S = (2 | −5).

**Mit Technologie** findest du den Scheitel (2 | −5) so:
• **GeoGebra (CAS):** f(x):=2x^2-8x+3 speichern, dann Extremum(f)
• **TI-Nspire CAS:** den Graphen zeichnen, dann Menü, Graph analysieren, Minimum
• **ClassPad II:** den Graphen zeichnen, dann Analyse › Grafische Lösung › Minimum""")

A('Übung 1: Nullstellen und Scheitel', ['m3-qf4-nullst', 'm3-qf2-s', 'm3-qf4-buch'])

T('Die Normalparabel f(x) = x²', """Die einfachste quadratische Funktion ist f(x) = x². **Wie ändert sich der Funktionswert, wenn man x verdoppelt, verdreifacht oder vervierfacht?**

[[Klick]]

[[Bild qf-faktor]]

Doppeltes x, vierfacher Funktionswert. Dreifaches x, neunfacher Funktionswert. Der Faktor wird also mitquadriert:

~ f(2 · x) = (2 · x)² = 4 · x²
~ f(3 · x) = (3 · x)² = 9 · x²

[[Bild qf-normal]]

Der Graph heißt **Normalparabel**. Ihr Scheitel ist (0 | 0). Sie ist symmetrisch zur 2. Achse (y-Achse), zum Beispiel ist (−2)² = 2² = 4.""")

T('Allgemein: Was bewirken a, b und c?', """Verändere die drei Parameter in f(x) = a · x² + b · x + c. **Was passiert mit der Parabel?**

[[Animation qfabc]]

[[Klick]]

> **Wirkung von a, b und c**
> | Parameter | Wirkung auf den Graphen |
> | a > 0 | Die Parabel ist nach oben offen. |
> | a < 0 | Die Parabel ist nach unten offen. |
> | a ändern | Je weiter a von 0 weg ist, desto schmaler ist die Parabel. |
> | b = 0 | Der Graph ist symmetrisch zur 2. Achse (y-Achse), der Scheitel ist S = (0 | c). |
> | b ändern | Der Scheitel wandert nach links oder rechts und dabei nach oben oder unten. |
> | c ändern | Die Parabel wird nach oben oder unten verschoben. |""")

T('Wie viele Nullstellen?', """Hier siehst du die Parabel f(x) = x² − 4 · x + c. **Verändere c. Wann hat die Parabel zwei Nullstellen, wann nur eine und wann keine?**

[[Animation qfanzahl]]

[[Klick]]

Die Anzahl der Nullstellen erkennst du an der Diskriminante D = b² − 4 · a · c, der Zahl unter der Wurzel. Hier ist immer a = 1 und b = −4:

~ c = 3: D = 16 − 12 = 4
~ c = 4: D = 16 − 16 = 0
~ c = 5: D = 16 − 20 = −4

> **Diskriminante und Graph**
> | D | Graph |
> | D > 0 | zwei Nullstellen, der Graph schneidet die x-Achse zweimal |
> | D = 0 | eine Nullstelle, der Scheitel liegt auf der x-Achse |
> | D < 0 | keine Nullstelle, der Graph liegt ganz über oder ganz unter der x-Achse |""")

A('Übung 2: Parameter und Diskriminante', ['m3-qf1-zeichnen', 'm3-qf1-zuord', 'm3-qf2-vorzeichen', 'm3-qf4-anzahl', 'm3-qf5-param'])

T('Funktionsgleichung aus Punkten', """**Eine Parabel geht durch (0 | 3), (1 | 0) und (4 | 3). Wie lautet ihre Gleichung?**

[[Klick]]

Der Weg ist derselbe wie bei den linearen Funktionen: Ansatz, Punkte einsetzen, Gleichungssystem lösen. Gesucht sind drei Parameter, also braucht man drei Punkte. Man setzt sie in f(x) = a · x² + b · x + c ein:

~ I: f(0) = c = 3
~ II: f(1) = a + b + c = 0
~ III: f(4) = 16a + 4b + c = 3

c = 3 in II und III einsetzen:

~ II: a + b = −3
~ III: 16a + 4b = 0 | : 4

Die dritte Gleichung heißt jetzt 4a + b = 0. Zieht man II davon ab, fällt b weg:

~ 3a = 3 | : 3
~ a = 1

a = 1 in II einsetzen:

~ 1 + b = −3 | − 1
~ b = −4

Also ist f(x) = x² − 4 · x + 3.

**Mit Technologie:**
• **GeoGebra (CAS):** Löse({c=3, a+b+c=0, 16a+4b+c=3}, {a, b, c})
• **TI-Nspire CAS:** solve({c=3, a+b+c=0, 16a+4b+c=3}, {a,b,c})
• **ClassPad II:** solve({c=3, a+b+c=0, 16a+4b+c=3}, {a,b,c})""")

A('Übung 3: Funktionsgleichung aufstellen', ['m3-qf1-ablesen', 'm3-qf3-zwei', 'm3-qf3-drei'])

T('Das Wichtigste auf einen Blick', """[[Bild qf-mitte]]

| Parameter | Wirkung |
| a | a > 0 nach oben offen, a < 0 nach unten offen; je weiter weg von 0, desto schmaler |
| b | b = 0: symmetrisch zur 2. Achse (y-Achse), sonst liegt der Scheitel links oder rechts davon |
| c | Schnittpunkt (0 | c) mit der y-Achse, denn f(0) = c |

| Aufgabe | Vorgehen |
| Nullstellen | f(x) = 0 setzen und lösen |
| Scheitel | xₛ mit der Scheitelformel berechnen, dann yₛ = f(xₛ) |
| Anzahl der Nullstellen | Vorzeichen von D = b² − 4 · a · c ansehen |
| Gleichung | Ansatz, bekannte Punkte einsetzen, a, b und c berechnen |

**Typische Fehler:** In xₛ = −[[b | 2 · a]] das Minus vergessen, wenn b negativ ist. Beim Einsetzen negativer Zahlen die Klammer vergessen: (−3)² = 9. Bei der Diskriminante ein negatives c ohne Klammer einsetzen: Für f(x) = x² + x − 6 ist D = 1² − 4 · 1 · (−6) = 25.""")

A('Selbsttest', ['m3-qf-st-zuord', 'm3-qf-st-scheitel', 'm3-qf-st2-anzahl', 'm3-qf-st2-luecke'])
PFADE.append({'id': 'v-m3-qf-graph', 'm': 3, 'v': 5, 'neu': 'Fassung 5: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 4: Beim Einsetzen von Punkten steht jetzt überall dieselbe Gleichungskette, zum Beispiel I: K(6) = k · 6 + d = 2,5. Der TI-Nspire-Befehl für das Gleichungssystem steht mit geschwungenen Klammern. Fassung 3: Kürzer, zuerst das Zahlenbeispiel, dann allgemein; Wirkung von a, b und c mit Reglern; Funktionsgleichung aus drei Punkten; Nullstellen und Diskriminante gehören jetzt dazu. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken.',
              'titel': 'Quadratische Funktionen: Graph, Scheitel und Nullstellen',
              'beschr': 'Ein Springbrunnen spritzt im Bogen: Parabel, Nullstellen und Scheitel berechnen, Wirkung der Parameter a, b und c, Anzahl der Nullstellen mit der Diskriminante, '
                        'Funktionsgleichung aus Punkten, mit Technologie (FA 3.1–3.3, FA 4.1, FA 4.3, FA 4.4). Etwa 60 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# Q2  Quadratische Funktionen 2: Nullstellen, Diskriminante und Anwendungen (FA 4.3, FA 4.4, FA 1.5), Johannes 27.12.2026, 11:39
#     („Quadratische Fkt. - da kannst du Querverbindungen zu Diskriminante machen“). Querverbindung zum Lernpfad
#     „Lösungsfälle und Parameter“ (v-m3-qg-faelle) und zur M8-Animation parabel. Eigene Kontexte, Bilder und Zahlen.
#     Roter Faden: Tim springt vom 3-m-Brett, h(t) ≈ 3 + 2 · t − 5 · t² (Animation qfsprung, patch157).
# ---------------------------------------------------------------------------
_s = []
T('Der Sprung vom 3-m-Brett', """Jetzt wendest du alles an, was du über quadratische Funktionen weißt.

Tim springt im Freibad vom 3-m-Brett. Er stößt sich nach oben ab, für seine Höhe über dem Wasser gilt h(t) = −5 · t² + 2 · t + 3 (t in s, h(t) in m). **Wann taucht Tim ins Wasser ein, und wie hoch ist er höchstens?**

[[Klick]]

[[Animation qfsprung]]

[[Bild qf-null-ueberblick]]

Beim Eintauchen ist die Höhe 0, also h(t) = 0. Hier ist a = −5, b = 2 und c = 3:

~ −5 · t² + 2 · t + 3 = 0
~ t₁,₂ = [[−2 ± √(2² − 4 · (−5) · 3) | 2 · (−5)]]
~ t₁,₂ = [[−2 ± √64 | −10]] = [[−2 ± 8 | −10]]
~ t₁ = [[−2 + 8 | −10]] = −0,6
~ t₂ = [[−2 − 8 | −10]] = 1

Tim taucht nach 1 s ein. Die Lösung t₁ = −0,6 liegt vor dem Absprung, sie passt nicht zum Kontext.

[[Klick]]

Die größte Höhe hat Tim im Scheitel:

~ tₛ = −[[2 | 2 · (−5)]] = [[2 | 10]] = 0,2
~ h(0,2) = −5 · 0,2² + 2 · 0,2 + 3 = 3,2

Nach 0,2 s ist Tim am höchsten, 3,2 m über dem Wasser.""")

A('Übung 1: Springen und Spritzen', ['m3-qf4-turm', 'm3-qf2-brunnen'])

T('Der Torbogen', """Ein Torbogen hat die Form einer Parabel. Er ist unten 40 m breit und in der Mitte 10 m hoch. Das Koordinatensystem liegt so, dass die y-Achse durch die Mitte geht. **Wie lautet die Funktionsgleichung?**

[[Klick]]

[[Bild qf-bogen]]

Der Scheitel liegt auf der y-Achse, also ist b = 0:

~ f(x) = a · x² + c

Bekannt sind die Punkte (0 | 10) und (20 | 0):

~ I: f(0) = a · 0² + c = 10
~ II: f(20) = a · 20² + c = 0

Aus I folgt c = 10. In II einsetzen:

~ 400 · a + 10 = 0 | − 10
~ 400 · a = −10 | : 400
~ a = −0,025

Die Funktionsgleichung ist f(x) = −0,025 · x² + 10.""")

A('Übung 2: Bögen', ['m3-qf3-tunnel'])

T('Der Golfball am Hang', """Ein Golfball wird am Fuß eines Hangs abgeschlagen. Seine Flugbahn ist h(x) = −0,05 · x² + x, der Hang steigt gleichmäßig an: g(x) = 0,2 · x (x waagrechte Entfernung, Höhen in m). **Wo landet der Ball am Hang?**

[[Klick]]

[[Bild qf-l-hang]]

Im Schnittpunkt sind beide Höhen gleich, also setzt man h(x) = g(x):

~ −0,05 · x² + x = 0,2 · x | − 0,2 · x
~ −0,05 · x² + 0,8 · x = 0
~ x · (−0,05 · x + 0,8) = 0

x₁ = 0 ist der Abschlag. Die Klammer ergibt:

~ −0,05 · x + 0,8 = 0 | − 0,8
~ −0,05 · x = −0,8 | : (−0,05)
~ x₂ = 16

Die Höhe erhält man durch Einsetzen: g(16) = 0,2 · 16 = 3,2. Der Ball landet im Punkt (16 | 3,2).

> **Schnittpunkte von zwei Graphen**
> ~ f(x) = g(x)
> Gleichung lösen, dann x einsetzen und die y-Koordinate berechnen.

**Mit Technologie:**
• **GeoGebra (CAS):** Löse(h(x)=g(x))
• **TI-Nspire CAS:** solve(h(x)=g(x),x)
• **ClassPad II:** solve(h(x)=g(x),x)""")

A('Übung 3: Schnittpunkte', ['m3-qf5-schnittp', 'm3-qf5-hang'])

A('Übung 4: Gemischt', ['m3-qf3-kugel', 'm3-qf4-zuord', 'm3-qf-st-luecke'])

T('Das Wichtigste auf einen Blick', """[[Bild qf-null-ueberblick]]

| Frage im Kontext | Rechnung |
| Wie hoch ist es am Anfang? | f(0) = c ablesen |
| Wann oder wo ist die Höhe 0? | Nullstellen: f(x) = 0 lösen |
| Wie hoch ist es höchstens? | Scheitel: xₛ berechnen, dann yₛ = f(xₛ) |
| Wann oder wo ist die Höhe H? | f(x) = H lösen |
| Wo treffen einander zwei Graphen? | f(x) = g(x) lösen, dann x einsetzen |
| Wie lautet die Gleichung? | Koordinatensystem wählen, Punkte einsetzen |

**Typische Fehler:** Lösungen nicht im Kontext prüfen (negative Zeit). Die Scheitelstelle xₛ mit dem größten Wert yₛ verwechseln. Bei Schnittpunkten die y-Koordinate vergessen.""")

A('Selbsttest', ['m3-qf-st-feuer', 'm3-qf-st2-schnitt', 'm3-qf-st2-freistoss'])
PFADE.append({'id': 'v-m3-qf-null', 'm': 3, 'v': 6, 'neu': 'Fassung 6: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 5: Beim Einsetzen von Punkten steht jetzt überall dieselbe Gleichungskette, zum Beispiel I: K(6) = k · 6 + d = 2,5. Fassung 4: Reiner Anwendungspfad: 3-m-Brett, Torbogen und Golfball, dazu gemischte Übungen. Nullstellen und Diskriminante sind jetzt im Lernpfad „Graph, Scheitel und Nullstellen“. Fassung 3: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken.',
              'titel': 'Quadratische Funktionen: Anwendungen',
              'beschr': 'Sprung vom 3-m-Brett, Torbogen und Golfball am Hang: Nullstellen, Scheitel, Funktionsgleichung und Schnittpunkte im Kontext berechnen und deuten '
                        '(FA 1.6, FA 3.2, FA 4.3, FA 4.4). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# I  Indirekte Proportionalität (FA 3.4, FA 3.2), Johannes 27.12.2026, 11:39 („Indirekte Proportionalitätsfkt.“).
#     Roter Faden: Tanzfläche mit 24 m², y = 24 : x (Animation iprechteck, patch158). Eigene Kontexte, Bilder und Zahlen.
#     Querverbindungen: Fahrzeit t(v) = 100 : v (bis 27.12. im Lernpfad Grundlagen), Physik (Boyle-Mariotte).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Für das Schulfest wird eine rechteckige Tanzfläche aufgebaut. Sie soll genau 24 m² groß sein. Ist sie x Meter breit, dann ist sie y Meter lang. **Wie hängt die Länge von der Breite ab?**

[[Animation iprechteck]]

[[Klick]]

Der Flächeninhalt ist Breite mal Länge, und er bleibt immer gleich:

~ x · y = 24 | : x
~ y = [[24 | x]]

Je breiter die Tanzfläche ist, desto kürzer ist sie.

**Wie ändert sich die Länge, wenn die Breite verdoppelt oder verdreifacht wird?**

[[Klick]]

[[Bild ip-tab]]

Doppelte Breite, halbe Länge. Dreifache Breite, ein Drittel der Länge. Man sagt: Die Länge ist **indirekt proportional** zur Breite.""")

T('Allgemein: Indirekte Proportionalität', """> **Indirekte Proportionalität**
> ~ f(x) = [[c | x]] = c · x⁻¹
> Dabei ist c eine feste Zahl, c ≠ 0 und x ≠ 0.
> In Worten: Verdoppelt (verdreifacht, halbiert) man x, dann wird f(x) halbiert (gedrittelt, verdoppelt).
> Das Produkt ist immer gleich:
> ~ x · f(x) = c
> Kurz schreibt man f(x) ~ [[1 | x]].

[[Klick]]

Der Unterschied zur direkten Proportionalität:

| | direkt | indirekt |
| Formel | f(x) = k · x | f(x) = [[c | x]] |
| kurz | f(x) ~ x | f(x) ~ [[1 | x]] |
| x mal 2 | f(x) mal 2 | f(x) durch 2 |
| immer gleich | [[f(x) | x]] = k | x · f(x) = c |

[[Klick]]

Auch viele Formeln beschreiben eine indirekte Proportionalität. Der Zähler ist dabei fest:

| Formel | in Worten |
| t = [[s | v]] | **t ~ [[1 | v]]** (Fahrzeit t, Geschwindigkeit v): Je schneller man eine Strecke s fährt, desto kürzer ist die Fahrzeit. Doppelte Geschwindigkeit, halbe Zeit. |
| I = [[U | R]] | **I ~ [[1 | R]]** (Stromstärke I, Widerstand R): Je größer der Widerstand bei gleicher Spannung U ist, desto kleiner ist die Stromstärke. Doppelter Widerstand, halbe Stromstärke. |""")

T('Rechnen mit indirekter Proportionalität', """Für eine Radtour brauchst du 3 Stunden, wenn du durchschnittlich 20 km/h fährst. **Wie lange brauchst du mit 15 km/h? Wie schnell musst du fahren, damit du nur 2 Stunden brauchst?**

[[Klick]]

[[Bild ip-radtour]]

Je schneller du fährst, desto kürzer ist die Fahrzeit. Doppelte Geschwindigkeit, halbe Zeit. Die Zeit t ist indirekt proportional zur Geschwindigkeit v:

~ t(v) = [[c | v]]

Bekannt ist t(20) = 3. Einsetzen ergibt c:

~ t(20) = [[c | 20]] = 3 | · 20
~ c = 60

Die Funktionsgleichung ist t(v) = [[60 | v]]. Die Zahl 60 ist die Länge der Strecke in km.

[[Klick]]

~ t(15) = [[60 | 15]] = 4

Mit 15 km/h brauchst du 4 Stunden.

[[Klick]]

~ [[60 | v]] = 2 | · v
~ 60 = 2 · v | : 2
~ v = 30

Für 2 Stunden musst du 30 km/h fahren.""")

T('Reicht „je mehr, desto weniger“?', """Auf einer Wertkarte sind 30 € Guthaben. Jeden Tag werden 0,50 € abgebucht. Je mehr Tage vergehen, desto kleiner ist das Guthaben. **Ist es deshalb indirekt proportional zur Anzahl der Tage t? Stell die Funktionsgleichung auf.**

[[Klick]]

~ G(t) = 30 − 0,5 · t

Das ist eine **lineare Funktion** mit k = −0,5 und d = 30. Eine indirekte Proportionalität hätte die Form G(t) = [[c | t]].

[[Klick]]

> **Indirekte Proportionalität erkennen**
> „Je mehr, desto weniger“ allein reicht nicht. Die Funktionsgleichung muss die Form f(x) = [[c | x]] haben.
> In einer Tabelle erkennst du das am Produkt: x · f(x) ist immer gleich.""")

A('Übung 1: Erkennen und berechnen', ['m3-ip1-erkennen', 'm3-ip1-buch', 'm3-ip3-spritze'])

T('Der Graph: eine Hyperbel', """**Wie sieht der Graph von f(x) = [[6 | x]] aus, wenn x auch negativ sein darf?**

[[Klick]]

[[Bild ip-sechs]]

| x | f(x) |
| −6 | [[+]] −1 |
| −3 | [[+]] −2 |
| −2 | [[+]] −3 |
| −1 | [[+]] −6 |
| 0 | [[+]] nicht definiert |
| 1 | [[+]] 6 |
| 2 | [[+]] 3 |
| 3 | [[+]] 2 |
| 6 | [[+]] 1 |

[[Klick]]

Durch 0 kann man nicht dividieren. Darum gehört 0 nicht zur Definitionsmenge:

~ D = ℝ ∖ {0}

Der Graph heißt **Hyperbel** und besteht aus zwei getrennten **Ästen**.

**Mit Technologie** zeichnest du den Graphen so:
• **GeoGebra:** f(x)=6/x in die Eingabezeile tippen
• **TI-Nspire:** in der Graphs-Applikation f1(x)=6/x eingeben
• **ClassPad II:** im Menü Grafik & Tabelle y1=6/x eingeben""")

T('Allgemein: Was bewirkt c?', """Verändere c in f(x) = [[c | x]]. **Wo liegen die Äste, und wie weit sind sie vom Ursprung entfernt?**

[[Animation ipa]]

[[Klick]]

> **Hyperbel**
> ~ f(x) = [[c | x]]
> | Eigenschaft | Graph |
> | c > 0 | Äste im 1. und 3. Quadranten |
> | c < 0 | Äste im 2. und 4. Quadranten |
> | je weiter c von 0 weg ist | desto weiter liegen die Äste vom Ursprung weg |
> | x = 1 | Der Graph geht durch (1 | c). |
> | Achsen | Der Graph kommt ihnen beliebig nahe, schneidet sie aber nie. Sie heißen **Asymptoten**. |""")

T('Funktionsgleichung aus einem Punkt', """Der Graph einer Funktion f mit f(x) = [[c | x]] geht durch den Punkt P = (4 | 1,5). **Wie lautet die Funktionsgleichung?**

[[Klick]]

[[Bild ip-punkt]]

~ f(4) = 1,5
~ [[c | 4]] = 1,5 | · 4
~ c = 6

Die Funktionsgleichung ist f(x) = [[6 | x]].

Das Rechteck unter P hat den Flächeninhalt 4 · 1,5 = 6. Das ist genau c.

> **c aus einem Punkt**
> ~ c = x · f(x)
> In Worten: Multipliziere die beiden Koordinaten des Punktes.""")

A('Übung 2: Graph und c', ['m3-ip2-ablesen', 'm3-ip2-luecke'])

T('Das Wichtigste auf einen Blick', """[[Bild ip-ueberblick]]

> **Indirekte Proportionalität**
> ~ f(x) = [[c | x]] = c · x⁻¹
> Kurz: f(x) ~ [[1 | x]]
> In Worten: Doppeltes x, halbes f(x). Das Produkt x · f(x) = c ist für jeden Punkt gleich.

| Aufgabe | Vorgehen |
| Tabelle prüfen | Ist x · y für alle Wertepaare gleich? |
| Gleichung finden | Ansatz, bekanntes Wertepaar einsetzen, c berechnen |
| Lage der Äste | c > 0: 1. und 3. Quadrant, c < 0: 2. und 4. Quadrant |
| Definitionsmenge | D = ℝ ∖ {0} |

**Typische Fehler:** Bei „je mehr, desto weniger“ sofort indirekt proportional annehmen. Bei der Lage der Äste das Vorzeichen von c übersehen. Prozente falsch übertragen: Wird x um 50 % größer, dann wird f(x) nicht um 50 % kleiner, sondern durch 1,5 dividiert.""")

A('Selbsttest', ['m3-ip-st-erkennen', 'm3-ip-st-becken'])
PFADE.append({'id': 'v-m3-ip', 'm': 3, 'v': 7, 'neu': 'Fassung 7: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 6: Beim Einsetzen von Punkten steht jetzt überall dieselbe Gleichungskette, zum Beispiel I: K(6) = k · 6 + d = 2,5. Fassung 5: Kürzer, zuerst das Beispiel, dann allgemein; Rechnen mit Ansatz f(x) = c : x; Formeln auch in Worten. Fassung 4: Beispiel Fahrzeit t(v) = 100 : v direkt erklärt (der Lernpfad „Funktionen: Grundlagen“ behandelt keine Funktionstypen mehr). Fassung 3: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 2: Definitionsmenge ℝ ∖ {0} und die Achsen als Asymptoten der Hyperbel.',
              'titel': 'Indirekte Proportionalität',
              'beschr': 'Eine Tanzfläche mit 24 m²: indirekt proportionale Zusammenhänge an Tabelle, Formel und Graph erkennen, die Hyperbel f(x) = c : x, c aus einem Punkt bestimmen und im Kontext deuten, '
                        'Fahrzeit und Geschwindigkeit (FA 3.4, FA 3.2). Etwa 40 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# P  Potenzfunktionen (FA 3.1–3.3), Johannes 27.12.2026, 11:39 („und auch Potenzfkt.“) und 11:45 (F = m · v² : r, F(m), F(v), F(r) skizzieren).
#     Roter Faden am Anfang: Schneekugeln V(r) ≈ 4,19 · r³. Animationen potz, potab (patch159). Eigene Kontexte, Bilder und Zahlen.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Für einen Schneemann rollst du drei Kugeln mit den Radien 1 dm, 2 dm und 3 dm. **Braucht die Kugel mit dem doppelten Radius doppelt so viel Schnee?**

[[Bild pot-schnee]]

[[Klick]]

Für das Volumen einer Kugel gilt (r in dm, V in Liter):

~ V(r) = [[4 | 3]] · π · r³ ≈ 4,19 · r³

[[Klick]]

[[Bild pot-tab]]

Nein. Der Radius kommt in der Formel hoch 3 vor. Darum gilt:

~ 2³ = 2 · 2 · 2 = 8
~ 3³ = 3 · 3 · 3 = 27

Je größer der Radius ist, desto größer ist das Volumen. Doppelter Radius, achtfaches Volumen. Dreifacher Radius, 27-faches Volumen. Kurz: V(r) ~ r³""")

T('Allgemein: Potenzfunktion', """> **Potenzfunktion**
> ~ f(x) = a · xᶻ
> Dabei ist z eine feste Hochzahl: eine ganze Zahl ungleich 0 oder [[1 | 2]].
> In Worten: Wird x mit k multipliziert, dann wird f(x) mit kᶻ multipliziert.

[[Klick]]

Viele Funktionen, die du schon kennst, sind Potenzfunktionen:

| z | Funktion | [[+]] x mal 2 |
| 2 | a · x² | f(x) mal 2² = 4 |
| −1 | a · x⁻¹ = [[a | x]] | f(x) mal 2⁻¹ = [[1 | 2]] |
| ½ | a · √x | f(x) mal √2 ≈ 1,41 |

z = 1 ist die direkte Proportionalität, z = −1 die indirekte Proportionalität.""")

T('Hochzahlen und Graphen', """Hier ist a = 1, also f(x) = xᶻ. **Wie verändert die Hochzahl z den Graphen?**

[[Animation potz]]

[[Klick]]

Alle Graphen gehen durch den Punkt (1 | 1), denn 1ᶻ = 1.

[[Klick]]

[[Bild pot-typen]]

**Gerade Hochzahl:** (−2)² = 4 und 2² = 4. Für x und −x kommt derselbe Funktionswert heraus. Der Graph ist symmetrisch zur 2. Achse (y-Achse).

**Ungerade Hochzahl:** (−2)³ = −8 und 2³ = 8. Die Funktionswerte unterscheiden sich nur im Vorzeichen. Der Graph ist symmetrisch zum Ursprung.

**Negative Hochzahl:** x⁻¹ = [[1 | x]] und x⁻² = [[1 | x²]]. Durch 0 kann man nicht dividieren. Der Graph besteht aus zwei Ästen.

**Hochzahl ½:** Das ist die Wurzelfunktion √x. Aus negativen Zahlen kann man in ℝ keine Wurzel ziehen.

[[Klick]]

> **Hochzahl und Graph (a = 1)**
> | Hochzahl z | Graph |
> | gerade (2, 4, −2, …) | symmetrisch zur 2. Achse (y-Achse) |
> | ungerade (1, 3, −1, …) | symmetrisch zum Ursprung |
> | negativ (−1, −2, …) | zwei Äste, für x = 0 nicht definiert |
> | [[1 | 2]] | nur für x ≥ 0 definiert |""")

A('Übung 1: Hochzahlen und Graphen', ['m3-pot1-tabelle', 'm3-pot1-zuord', 'm3-pot1-buchst'])

T('Allgemein: Was bewirken a und b?', """Zur Potenz kommt noch eine Zahl b dazu: f(x) = a · xᶻ + b. **Verändere a und b. Was passiert mit dem Graphen?**

[[Animation potab]]

[[Klick]]

> **Parameter a und b**
> ~ f(x) = a · xᶻ + b
> | Parameter | Wirkung |
> | a > 1 | steiler (gestreckt) |
> | 0 < a < 1 | flacher (gestaucht) |
> | a < 0 | zusätzlich an der x-Achse gespiegelt |
> | b > 0 | nach oben verschoben |
> | b < 0 | nach unten verschoben |
> Bei positiver Hochzahl geht der Graph durch (0 | b).""")

T('a und b aus zwei Punkten', """Eine Pizzeria berechnet den Preis P(d) (in €) aus dem Durchmesser d (in cm) mit P(d) = a · d² + b. Eine Pizza mit 20 cm kostet 6 €, eine mit 40 cm kostet 18 €. **Wie lautet die Funktionsgleichung?**

[[Klick]]

Beide Wertepaare einsetzen:

~ I: P(20) = a · 20² + b = 6
~ II: P(40) = a · 40² + b = 18

Die Quadrate ausrechnen:

~ I: 400 · a + b = 6
~ II: 1 600 · a + b = 18

[[Klick]]

Zieht man I von II ab, fällt b weg:

~ II − I: 1 200 · a = 12 | : 1 200
~ a = 0,01

a in I einsetzen:

~ 400 · 0,01 + b = 6
~ 4 + b = 6 | − 4
~ b = 2

Die Funktionsgleichung ist P(d) = 0,01 · d² + 2.

[[Klick]]

[[Bild pot-pizza]]

**Bedeutung:** b = 2 ist der Grundpreis in €, der bei jeder Pizza gleich ist. Der Teil 0,01 · d² wächst mit der Fläche der Pizza: Doppelter Durchmesser, vierfacher Wert.

> **a und b bestimmen**
> Zwei Punkte in f(x) = a · xᶻ + b einsetzen und das Gleichungssystem lösen.
> Ist der Punkt (0 | b) bekannt, dann hast du b sofort.""")

A('Übung 2: Parameter a und b', ['m3-pot2-graph', 'm3-pot2-torte'])

T('Formeln mit mehreren Größen', """Fährt ein Auto durch eine Kurve, braucht es eine Kraft F zum Mittelpunkt der Kurve, die Zentripetalkraft:

~ F = [[m · v² | r]]

Dabei ist m die Masse, v die Geschwindigkeit und r der Radius der Kurve. **Wie hängt die Kraft von der Geschwindigkeit ab, wenn m = 1 000 kg und r = 100 m fest sind?**

[[Klick]]

~ F(v) = [[1 000 · v² | 100]] = 10 · v²

Das ist eine quadratische Funktion. Je schneller das Auto fährt, desto größer ist die Kraft. Doppelte Geschwindigkeit, vierfache Kraft.

[[Klick]]

Genauso kannst du m oder r als Variable wählen und die anderen Größen festhalten:

[[Bild pot-zentri]]

| kurz | in Worten |
| F(m) ~ m | **linear, Hochzahl 1:** Doppelte Masse, doppelte Kraft. |
| F(v) ~ v² | **quadratisch, Hochzahl 2:** Doppelte Geschwindigkeit, vierfache Kraft. |
| F(r) ~ [[1 | r]] | **indirekt proportional, Hochzahl −1:** Doppelter Radius, halbe Kraft. |

[[Klick]]

> **Formel als Funktion**
> Eine Größe ist die Variable, alle anderen Größen sind fest.
> Die Hochzahl der Variable bestimmt den Funktionstyp. Steht die Variable im Nenner, dann ist die Hochzahl negativ.""")

A('Übung 3: Formeln mit mehreren Größen', ['m3-fg3-energie', 'm3-pot3-lampe'])

T('Das Wichtigste auf einen Blick', """[[Bild pot-typen]]

> **Potenzfunktion**
> ~ f(x) = a · xᶻ + b
> In Worten: z bestimmt die Form, a streckt, staucht oder spiegelt, b verschiebt nach oben oder unten.

| Aufgabe | Vorgehen |
| Form des Graphen | Ist z gerade, ungerade, negativ oder ½? |
| a und b gesucht | zwei Punkte einsetzen, Gleichungssystem lösen |
| x wird mit k multipliziert | Bei b = 0 wird f(x) mit kᶻ multipliziert. |
| Formel mit mehreren Größen | eine Größe als Variable, die anderen festhalten |

**Typische Fehler:** Mit k statt mit kᶻ multiplizieren (doppelter Radius ist nicht doppeltes Volumen). Bei 2 · x³ zuerst mit 2 multiplizieren statt zuerst zu potenzieren. Bei d² = 25 das Wurzelziehen vergessen.""")

A('Selbsttest', ['m3-pot-st-zuord', 'm3-pot-st-kurve'])
PFADE.append({'id': 'v-m3-pot', 'm': 3, 'v': 6, 'neu': 'Fassung 6: Beim Einsetzen von Punkten steht jetzt überall dieselbe Gleichungskette, zum Beispiel I: K(6) = k · 6 + d = 2,5. Fassung 5: Kürzer und mit weniger Übungen, zuerst die Schneekugeln, dann allgemein; a und b aus zwei Punkten mit Gleichungssystem; Formeln auch in Worten. Fassung 4: Neue Merkbox „Formel als Funktion“ mit den Funktionstypen und zwei Aufgaben aus dem Lernpfad „Funktionen: Grundlagen“ (Bewegungsenergie, Funktionstypen zuordnen). Fassung 3: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 2: Aufgaben zu Formeln mit mehreren Größen auch der Grundkompetenz FA 1.8 zugeordnet. Fassung 1: Schneekugeln, Graphen für die Hochzahlen −2, −1, ½, 1, 2, 3 (Animation), Parameter a und b (Animation), Pizzapreis, Formeln mit mehreren Größen (Zentripetalkraft).',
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
T('Worum geht es?', """Viele Rolltreppen steigen unter einem Winkel von 30° an. Du fährst auf so einer Rolltreppe 12 m weit. **Wie viel höher bist du dann?**

[[Animation trtreppe]]

[[Klick]]

| Strecke s | Höhe h |
| 2 m | 1 m |
| 4 m | 2 m |
| 8 m | 4 m |
| 12 m | 6 m |

Nach 12 m bist du 6 m höher. Die Höhe ist immer halb so groß wie die Strecke:

~ [[h | s]] = [[6 | 12]] = 0,5

**Ändert sich dieses Verhältnis, wenn die Rolltreppe steiler ist?**

[[Klick]]

Ja. Bei 40° ist [[h | s]] ≈ 0,64, bei 50° schon ≈ 0,77. Je größer der Winkel ist, desto größer ist das Verhältnis.""")

T('Ankathete, Gegenkathete und Hypotenuse', """Im rechtwinkeligen Dreieck haben die drei Seiten eigene Namen. **Welche Seite heißt wie?**

[[Klick]]

[[Bild tr-namen]]

> **Seiten im rechtwinkeligen Dreieck**
> Die **Hypotenuse** liegt gegenüber vom rechten Winkel. Sie ist die längste Seite.
> Die **Ankathete** von α liegt am Winkel α an.
> Die **Gegenkathete** von α liegt dem Winkel α gegenüber.

Ankathete und Gegenkathete hängen davon ab, von welchem Winkel aus du schaust: Die Gegenkathete von α ist die Ankathete von β. Nur die Hypotenuse bleibt immer dieselbe.""")

T('Allgemein: Sinus, Cosinus und Tangens', """**Warum hängt das Verhältnis [[h | s]] nur vom Winkel ab?**

[[Klick]]

[[Bild tr-aehnlich]]

Alle rechtwinkeligen Dreiecke mit demselben Winkel α haben dieselbe Form, sie sind nur verschieden groß. Solche Dreiecke heißen **ähnlich**. Ihre Seitenverhältnisse sind gleich:

~ [[2 | 4]] = [[4 | 8]] = [[6 | 12]] = 0,5

Darum bekommen diese Verhältnisse eigene Namen.

[[Klick]]

> **Sinus, Cosinus und Tangens**
> [[Bild mb-tr-sct]]
> ~ sin α = [[Gegenkathete von α | Hypotenuse]]
> ~ cos α = [[Ankathete von α | Hypotenuse]]
> ~ tan α = [[Gegenkathete von α | Ankathete von α]]

[[Klick]]

> **Kurz und umgeformt**
> | kurz | umgeformt |
> | sin α = [[G | H]] | G = H · sin α |
> | cos α = [[A | H]] | A = H · cos α |
> | tan α = [[G | A]] | G = A · tan α |
> Mit G = H · sin α und A = H · cos α zerlegst du eine schräge Strecke in einen senkrechten und einen waagrechten Teil.

Bei der Rolltreppe mit 30° ist also sin 30° = 0,5.

Die Hypotenuse ist die längste Seite. Darum liegen sin α und cos α zwischen 0 und 1. Der Tangens kann auch größer als 1 sein.""")

T('Werte mit Technologie', """**Wie bekommst du sin 35°?**

[[Klick]]

Mit Technologie: sin 35° ≈ 0,574. Der Winkel muss dabei auf **Grad** eingestellt sein.

| Werkzeug | So geht es |
| GeoGebra CAS | sin(35°) eingeben, dann ≈ drücken. Das Gradzeichen ° bekommst du mit Alt + O. |
| TI-Nspire CAS | Winkel in den Dokument­einstellungen auf Grad stellen. sin(35) mit ctrl + enter als Dezimalzahl. |
| ClassPad II | Unten in der Statusleiste den Winkel auf Grad stellen und „Dezimal“ wählen. Dann sin(35) eingeben. |
| Taschen­rechner | Modus DEG einstellen, dann sin 35. |

Bekommst du für sin 35° den Wert −0,428, dann rechnet dein Gerät im Bogenmaß (RAD).""")

T('Seiten berechnen', """Eine 6 m lange Leiter lehnt an einer Wand und schließt mit dem Boden einen Winkel von 70° ein. **Wie hoch reicht die Leiter, und wie weit steht ihr Fuß von der Wand weg?**

[[Bild tr-leiter]]

[[Klick]]

Die Leiter ist die Hypotenuse. Die Höhe h ist die Gegenkathete von 70°:

~ sin 70° = [[h | 6]] | · 6
~ h = 6 · sin 70° ≈ 5,64

[[Klick]]

Der Abstand d ist die Ankathete von 70°:

~ cos 70° = [[d | 6]] | · 6
~ d = 6 · cos 70° ≈ 2,05

Die Leiter reicht 5,64 m hoch, ihr Fuß steht 2,05 m von der Wand weg.""")

T('Wenn die gesuchte Seite im Nenner steht', """Die Leiter soll 4 m hoch reichen, der Winkel ist wieder 70°. **Wie lang muss sie sein?**

[[Klick]]

[[Bild tr-leiter2]]

Gegeben ist die Gegenkathete von 70°, gesucht ist die Hypotenuse s:

~ sin 70° = [[4 | s]] | · s
~ s · sin 70° = 4 | : sin 70°
~ s = [[4 | sin 70°]] ≈ 4,26

Die Leiter muss etwa 4,26 m lang sein. sin 70° ist einfach eine Zahl, etwa 0,94. Darum darfst du durch sin 70° dividieren.

[[Klick]]

> **Seite berechnen**
> 1. Skizze zeichnen, gegebene Größen und die gesuchte Seite eintragen.
> 2. Vom gegebenen Winkel aus schauen: Welche Seite ist gegeben, welche ist gesucht?
> 3. Die Winkelfunktion mit diesen beiden Seiten aufschreiben und umformen.""")

A('Übung 1: Seiten berechnen', ['m3-tr1-namen', 'm3-tr1-seiten', 'm3-tr1-buch', 'm3-tr1-dach'])

T('Winkel berechnen', """Eine 5 m lange Leiter steht mit dem Fuß 1,5 m von der Wand entfernt. Sie steht sicher, wenn der Winkel mit dem Boden zwischen 65° und 75° liegt. **Steht diese Leiter sicher?**

[[Bild tr-bsp-leiterwinkel]]

[[Klick]]

Gegeben sind die Ankathete von α und die Hypotenuse, also passt der Cosinus:

~ cos α = [[1,5 | 5]] = 0,3
~ α = cos⁻¹(0,3) ≈ 72,5°

Die Leiter steht sicher.

[[Klick]]

> **Winkel berechnen**
> Mit sin⁻¹, cos⁻¹ und tan⁻¹ bekommst du aus dem Seitenverhältnis den Winkel.
> In Worten: cos⁻¹(0,3) ist der Winkel, dessen Cosinus 0,3 ist.

| Werkzeug | So geht es |
| GeoGebra CAS | acosd(0.3), dann ≈. Das d am Ende steht für Grad, ebenso bei asind und atand. |
| TI-Nspire CAS | cos⁻¹(0.3) aus dem Menü der Taste trig, Winkel auf Grad gestellt. |
| ClassPad II | cos⁻¹(0.3) von der Tastatur Trig, Winkel auf Grad gestellt. |
| Taschen­rechner | SHIFT cos 0,3 (Modus DEG). |""")

T('Zusammenhänge zwischen sin, cos und tan', """Es ist sin 30° = 0,5 und auch cos 60° = 0,5. **Ist das Zufall?**

[[Klick]]

[[Bild tr-beziehung]]

Nein. Die Seite a ist die Gegenkathete von α, aber die Ankathete von β:

~ sin α = [[a | c]] = cos β

Dabei ist β = 90° − α.

[[Klick]]

Dividiert man den Satz des Pythagoras durch c², dann entstehen Sinus und Cosinus:

~ a² + b² = c² | : c²
~ [[a² | c²]] + [[b² | c²]] = 1
~ sin²α + cos²α = 1

[[Klick]]

> **Zusammenhänge**
> ~ sin α = cos(90° − α)
> ~ cos α = sin(90° − α)
> ~ sin²α + cos²α = 1
> ~ tan α = [[sin α | cos α]]
> Die Schreibweise sin²α bedeutet (sin α)².""")

A('Übung 2: Winkel und Zusammenhänge', ['m3-tr2-winkel', 'm3-tr2-dreieck', 'm3-tr2-sessellift', 'm3-tr2-2aus5'])

T('Das Wichtigste auf einen Blick', """[[Bild tr-ueberblick]]

| Aufgabe | Vorgehen |
| Seite gesucht | Winkelfunktion mit der gegebenen und der gesuchten Seite aufschreiben, umformen |
| Winkel gesucht | Seitenverhältnis berechnen, dann sin⁻¹, cos⁻¹ oder tan⁻¹ |

> **Zusammenhänge**
> ~ sin α = cos(90° − α)
> ~ tan α = [[sin α | cos α]]
> ~ sin²α + cos²α = 1

**Typische Fehler:** Ankathete und Gegenkathete vertauschen, wenn der Winkel oben liegt. Multiplizieren statt dividieren, wenn die gesuchte Seite im Nenner steht. Der Rechner steht auf RAD statt auf DEG.""")

A('Selbsttest', ['m3-tr-st-zuord', 'm3-tr-st-formel', 'm3-tr-st-rolltreppe'])
PFADE.append({'id': 'v-m3-tr-grund', 'm': 3, 'v': 6, 'neu': 'Fassung 6: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 5: Kürzer, Leiter als durchgehendes Beispiel beim Rechnen, alle Umformungen, Aufgabe von Zahlen zu Buchstaben. Fassung 4: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 3: Merkboxen mit allgemeiner Skizze. Fassung 2: Beim Dividieren durch sin 35°: Das ist einfach eine Zahl.',
              'titel': 'Trigonometrie: Sinus, Cosinus und Tangens',
              'beschr': 'Eine Rolltreppe steigt unter 30° an: Ankathete, Gegenkathete und Hypotenuse, ähnliche Dreiecke, Definition von Sinus, Cosinus und Tangens, '
                        'Seiten und Winkel in rechtwinkeligen Dreiecken berechnen (mit Technologie in Grad), Zusammenhänge sin α = cos(90° − α), tan α = sin α : cos α (AG 4.1). Etwa 50 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 8  Trigonometrie 2: Anwendungen in Ebene und Raum (AG 4.1), Johannes 27.12.2026, 11:31
#    (Katalog: einfache Kontexte in der Ebene und im Raum, kein Sinus-/Cosinussatz). Ideen aus seiner Stoffliste M3
#    (Berechnungen in rechtwinkeligen Dreiecken: ebene Figuren, Körper, Vermessung; trigonometrische Flächenformel, seit 2.1.2027 im Extra-Lernpfad 10) und
#    seinen Schularbeiten (Winkel zwischen Rechteck-Diagonalen, Quader- und Würfeldiagonalen). Eigene Kontexte, Bilder und Zahlen.
#    Roter Faden: Kirchturm anpeilen (Animation trturm), Körper zum Drehen (Animation trraum). Farben wie in Lernpfad 7.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein Kirchturm ist zu hoch zum Abmessen. Ein Messgerät auf einem Stativ steht 50 m vom Turm entfernt und 1,6 m über dem Boden. Zur Turmspitze zeigt es einen Winkel von 38,7° gegenüber der Waagrechten. **Wie hoch ist der Turm?**

[[Bild tr2-turm]]

[[Klick]]

h ist die Höhe über dem Messgerät. Vom Messgerät aus sind 50 m die Ankathete und h die Gegenkathete:

~ tan 38,7° = [[h | 50]] | · 50
~ h = 50 · tan 38,7° ≈ 40,06

Dazu kommt die Höhe des Messgeräts:

~ 40,06 + 1,6 ≈ 41,7

Der Turm ist etwa 41,7 m hoch.

[[Klick]]

**Was ändert sich, wenn das Messgerät weiter weg steht?**

[[Animation trturm]]

Der Winkel wird kleiner. Die berechnete Höhe bleibt gleich.""")

T('Höhenwinkel und Tiefenwinkel', """Von einem 30 m hohen Aussichtsturm am Seeufer siehst du ein Boot unter einem **Tiefenwinkel** von 25°. **Wie weit ist das Boot vom Turm entfernt?**

[[Klick]]

[[Bild tr2-hoehentiefe]]

Der Höhenwinkel beim Boot ist genauso groß wie der Tiefenwinkel oben, denn die beiden waagrechten Linien sind parallel. Im Dreieck liegt also beim Boot der Winkel 25°:

~ tan 25° = [[30 | e]] | · e
~ e · tan 25° = 30 | : tan 25°
~ e = [[30 | tan 25°]] ≈ 64,34

Das Boot ist etwa 64 m vom Turm entfernt.

[[Klick]]

> **Höhenwinkel und Tiefenwinkel**
> [[Bild mb-tr-hoehentiefe]]
> Der **Höhenwinkel** liegt zwischen der Waagrechten und der Blickrichtung nach oben.
> Der **Tiefenwinkel** liegt zwischen der Waagrechten und der Blickrichtung nach unten.
> Beide sind gleich groß, wenn man dieselbe Strecke von unten und von oben anschaut.""")

T('Steigung in Prozent', """An einer Passstraße steht ein Verkehrszeichen mit 12 %. **Unter welchem Winkel steigt die Straße an?**

[[Klick]]

[[Bild tr2-schild]]

12 % Steigung heißt: Auf 100 m waagrechter Strecke steigt die Straße um 12 m.

~ tan α = [[12 | 100]] = 0,12
~ α = tan⁻¹(0,12) ≈ 6,84°

[[Klick]]

> **Steigung und Steigungswinkel**
> [[Bild mb-tr-steigung]]
> ~ k = [[Höhenunterschied | waagrechte Strecke]]
> ~ k = tan α
> In Worten: Die Steigung ist der Tangens des Steigungswinkels.

Das ist dieselbe Steigung k wie bei den linearen Funktionen.""")

A('Übung 1: Höhen, Tiefen und Steigungen', ['m3-tr3-baum', 'm3-tr3-leuchtturm', 'm3-tr3-prozent', 'm3-tr3-2aus5'])

T('Gleichschenkelige Dreiecke', """Ein Haus ist 10 m breit und hat ein Satteldach mit 35° Dachneigung. **Wie hoch ist der Giebel, und wie lang ist eine Dachfläche von der Spitze bis zur unteren Kante?**

[[Klick]]

[[Bild tr2-giebel]]

Der Giebel ist gleichschenkelig, aber nicht rechtwinkelig. Die Höhe h teilt ihn in zwei gleiche rechtwinkelige Dreiecke:

~ tan 35° = [[h | 5]] | · 5
~ h = 5 · tan 35° ≈ 3,50

[[Klick]]

Die Dachfläche s ist die Hypotenuse:

~ cos 35° = [[5 | s]] | · s
~ s · cos 35° = 5 | : cos 35°
~ s = [[5 | cos 35°]] ≈ 6,10

Der Giebel ist 3,50 m hoch, die Dachfläche ist 6,10 m lang.

[[Klick]]

> **Ebene Figuren**
> [[Bild mb-tr-figuren]]
> Zerlege die Figur in rechtwinkelige Dreiecke. Dazu zeichnest du Höhen oder Diagonalen ein.""")

T('Diagonalen im Rechteck', """Ein Rechteck ist 120 cm lang und 50 cm hoch. **Wie groß ist der spitze Winkel φ zwischen den beiden Diagonalen?**

[[Klick]]

[[Bild tr2-rechteck]]

Zuerst berechnest du α im rechtwinkeligen Dreieck ABC:

~ tan α = [[50 | 120]]
~ α = tan⁻¹([[50 | 120]]) ≈ 22,62°

[[Klick]]

Das Dreieck ABM ist gleichschenkelig, also liegt auch bei B der Winkel α. Der Winkel bei M ist:

~ 180° − 2 · 22,62° = 134,76°

φ ist der Nebenwinkel:

~ φ = 180° − 134,76° = 45,24°""")

A('Übung 2: Ebene Figuren', ['m3-tr4-giebel', 'm3-tr4-tv', 'm3-tr4-formel'])

T('Rechtwinkelige Dreiecke im Quader', """Ein Umzugskarton ist 4 dm lang, 3 dm breit und 2 dm hoch. Ein Stab liegt von einer unteren Ecke schräg zur gegenüberliegenden oberen Ecke. **Unter welchem Winkel ist der Stab gegen den Boden geneigt?**

[[Klick]]

[[Animation trraum]]

Unter dem Stab liegt die Diagonale e der Grundfläche:

~ e² = 4² + 3² = 25 | √
~ e = 5

[[Klick]]

Die Diagonale e, die Höhe 2 dm und der Stab bilden ein rechtwinkeliges Dreieck:

~ tan φ = [[2 | 5]] = 0,4
~ φ = tan⁻¹(0,4) ≈ 21,8°""")

T('Neigungswinkel in der Pyramide', """Eine quadratische Pyramide hat die Grundkante a = 4 und die Höhe h = 3. **Wie stark ist eine Seitenkante gegen die Grundfläche geneigt, wie stark eine Seitenfläche?**

[[Klick]]

> **Rechtwinkelige Dreiecke im Raum**
> [[Bild mb-tr-raum]]
> Eine Kathete liegt in der Grundfläche, die andere ist die Höhe.
> Seitenkante: Die Kathete in der Grundfläche ist die halbe Diagonale.
> Seitenfläche: Die Kathete in der Grundfläche ist die halbe Grundkante.

[[Klick]]

**Seitenkante:** Die Diagonale der Grundfläche ist √(4² + 4²) ≈ 5,66, die Hälfte davon ist 2,83.

~ tan α = [[3 | 2,83]]
~ α = tan⁻¹([[3 | 2,83]]) ≈ 46,7°

[[Klick]]

**Seitenfläche:** Die halbe Grundkante ist 2.

~ tan β = [[3 | 2]]
~ β = tan⁻¹([[3 | 2]]) ≈ 56,3°""")

A('Übung 3: Körper', ['m3-tr5-quader', 'm3-tr5-wuerfel', 'm3-tr5-pyramide'])

T('Das Wichtigste auf einen Blick', """[[Bild tr2-ueberblick]]

| Situation | rechtwinkeliges Dreieck |
| Turm, Baum, Berg | Höhe, waagrechter Abstand, Sichtlinie |
| gleich­schenkeliges Dreieck | die Höhe auf die Basis halbiert es |
| Rechteck | zwei Seiten und die Diagonale |
| Quader, Pyramide | Strecke in der Grundfläche, Höhe und schräge Strecke |

> **Steigung**
> ~ k = tan α

**Typische Fehler:** Den Tiefenwinkel ins Dreieck einzeichnen. Er liegt zwischen der Waagrechten und der Blickrichtung, also außerhalb. Beim gleichschenkeligen Dreieck mit der ganzen Basis statt mit der halben rechnen. Die Höhe des Messgeräts vergessen.""")

A('Selbsttest', ['m3-tr-st2-ballon', 'm3-tr-st2-formel', 'm3-tr-st2-zeltdach'])
PFADE.append({'id': 'v-m3-tr-anw', 'm': 3, 'v': 5, 'neu': 'Fassung 5: Die trigonometrische Flächenformel steht jetzt im Extra-Lernpfad „Flächenformel, Sinussatz und Cosinussatz“. Fassung 4: Kürzer, Zahlenbeispiel und allgemeiner Fall getrennt, alle Umformungen, Aufgabe von Zahlen zu Buchstaben. Fassung 3: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 2: Merkboxen mit allgemeiner Skizze. Fassung 1: Kirchturm anpeilen (Animation), Höhen- und Tiefenwinkel, Steigung in Prozent, ebene Figuren (Giebel, Rechteck-Diagonalen), Höhe und Flächeninhalt, Körper zum Drehen (Animation).',
              'titel': 'Trigonometrie: Anwendungen in Ebene und Raum',
              'beschr': 'Ein Kirchturm wird angepeilt: Höhen- und Tiefenwinkel, Steigung in Prozent und Steigungswinkel, gleichschenkelige Dreiecke und Rechteck-Diagonalen, '
                        'Neigungswinkel in Quader, Würfel und Pyramide (AG 4.1). Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 9  Trigonometrie 3: Sinus und Cosinus am Einheitskreis (AG 4.2), Johannes 27.12.2026, 11:31
#    (Katalog AG 4.2: Definitionen von Sinus und Cosinus für Winkel größer als 90° kennen und einsetzen können).
#    Seine Stoffliste M3: Einheitskreis (Winkel > 90°), trigonometrische Flächenformel. Eigene Kontexte, Bilder und Zahlen.
#    Roter Faden: Ladekran schwenkt nach hinten (Animation trkran). Einheitskreis-Animation aus M8, zwei Lösungen (Animation trzwei).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein Ladekran auf einem Lastwagen hat einen 10 m langen Ausleger. Der Winkel α wird vorne an der Waagrechten gemessen. Bei α = 30° ist die Spitze 5 m über dem Drehpunkt und 8,66 m davor. **Wo ist die Spitze bei α = 150°?**

[[Klick]]

[[Animation trkran]]

Sie ist wieder 5 m über dem Drehpunkt, aber 8,66 m dahinter. Der Rechner liefert genau diese Werte:

~ 10 · sin 150° = 5
~ 10 · cos 150° ≈ −8,66

Ein negativer Cosinus bedeutet hier: hinter dem Drehpunkt.

[[Klick]]

Ein rechtwinkeliges Dreieck mit einem Winkel von 150° gibt es nicht. Sinus und Cosinus brauchen für solche Winkel also eine neue Festlegung.""")

T('Der Einheitskreis', """Der **Einheitskreis** hat den Radius 1 und den Mittelpunkt im Ursprung. **Wo findest du sin α und cos α am Einheitskreis?**

[[Klick]]

[[Bild tr3-def]]

Der Winkel α beginnt an der positiven x-Achse und dreht gegen den Uhrzeigersinn. Im rechtwinkeligen Dreieck hat die Hypotenuse die Länge 1:

~ cos α = [[x | 1]] = x
~ sin α = [[y | 1]] = y

[[Klick]]

> **Sinus und Cosinus am Einheitskreis**
> P = (cos α | sin α)
> In Worten: Der Cosinus ist die x-Koordinate von P, der Sinus ist die y-Koordinate. Das gilt für alle Winkel.

[[Klick]]

**Was passiert mit cos α, wenn α größer als 90° wird?**

[[Animation einheitskreis]]

P liegt dann links von der y-Achse, und cos α wird negativ.""")

T('Vorzeichen in den vier Quadranten', """**In welchen Quadranten ist sin α positiv, in welchen cos α?**

[[Klick]]

[[Bild tr3-quadranten]]

> **Vorzeichen**
> sin α ist oberhalb der x-Achse positiv, unterhalb negativ.
> cos α ist rechts von der y-Achse positiv, links davon negativ.
> Beide Werte liegen immer zwischen −1 und 1.

[[Klick]]

Auf den Achsen liest du die Werte direkt ab:

| Winkel α | [[+]] sin α | [[++]] cos α |
| 0° | 0 | 1 |
| 90° | 1 | 0 |
| 180° | 0 | −1 |
| 270° | −1 | 0 |
| 360° | 0 | 1 |""")

A('Übung 1: Einheitskreis und Vorzeichen', ['m3-tr6-werte', 'm3-tr6-kran', 'm3-tr6-punkte'])

T('Verschiedene Winkel, gleicher Sinus', """sin 30° und sin 150° sind beide 0,5. **Woran liegt das?**

[[Klick]]

[[Bild tr3-symm]]

Spiegelt man den Punkt zu 30° an der y-Achse, bekommt man den Punkt zu 180° − 30° = 150°. Er liegt gleich hoch, nur die x-Koordinate wechselt das Vorzeichen:

~ sin 150° = sin 30°
~ cos 150° = −cos 30°

[[Klick]]

Unter der x-Achse geht es genauso. Der grüne Punkt liegt 30° **vor** 360°, sein Spiegelbild (violett) liegt 30° **nach** 180°:

~ grün: 360° − 30° = 330°
~ violett: 180° + 30° = 210°

Beide liegen gleich tief: sin 330° = sin 210° = −0,5.

[[Klick]]

> **Spiegeln am Einheitskreis**
> ~ sin(180° − α) = sin α
> ~ cos(180° − α) = −cos α
> ~ cos(360° − α) = cos α""")

T('Zwei Lösungen beim Sinus', """**Für welche Winkel zwischen 0° und 360° ist sin α = 0,5?**

[[Klick]]

[[Animation trzwei]]

Die Gerade y = 0,5 schneidet den Einheitskreis zweimal. Der Rechner liefert nur einen Winkel, den zweiten bekommst du durch Spiegeln:

~ α₁ = sin⁻¹(0,5) = 30°
~ α₂ = 180° − 30° = 150°""")

T('Der Rechner liefert einen negativen Winkel', """**Für welche Winkel zwischen 0° und 360° ist sin α = −0,6?**

[[Klick]]

~ sin⁻¹(−0,6) ≈ −36,87°

Das Minus bedeutet: Der Punkt P₁ liegt 36,87° **unter** der x-Achse.

[[Klick]]

[[Bild tr3-negativ]]

Bis zur vollen Drehung fehlen also noch 36,87°:

~ α₁ = 360° − 36,87° = 323,13°

[[Klick]]

Das Spiegelbild P₂ liegt links, genauso tief unter der x-Achse. Du drehst zuerst 180° und dann noch 36,87° weiter:

~ α₂ = 180° + 36,87° = 216,87°

Das passt zur Regel 180° − α₁: 180° − (−36,87°) = 180° + 36,87°.""")

T('Zwei Lösungen beim Cosinus', """**Für welche Winkel zwischen 0° und 360° ist cos α = −0,5?**

[[Klick]]

~ α₁ = cos⁻¹(−0,5) = 120°

[[Klick]]

[[Bild tr3-cos]]

Der Cosinus ist die x-Koordinate. Beide Punkte liegen daher auf der senkrechten Geraden x = −0,5.

Zu P₁ drehst du 120° nach oben. Zu P₂ drehst du genauso weit nach unten, also 120° weniger als eine volle Drehung:

~ α₂ = 360° − 120° = 240°

[[Klick]]

[[Bild tr3-gleich]]

> **Gleichungen mit Sinus und Cosinus**
> | Gleichung | α₁ | α₂ |
> | sin α = c | sin⁻¹(c) | 180° − α₁ |
> | cos α = c | cos⁻¹(c) | 360° − α₁ |
> **Sinus:** Beide Punkte liegen gleich hoch. Du spiegelst an der y-Achse.
> **Cosinus:** Beide Punkte liegen übereinander. Du spiegelst an der x-Achse.
> Ist ein Winkel negativ, rechnest du + 360°.""")

A('Übung 2: Zwei Lösungen', ['m3-tr7-buch', 'm3-tr7-gleichung', 'm3-tr7-kran'])

T('Das Wichtigste auf einen Blick', """[[Bild tr3-ueberblick]]

> **Einheitskreis**
> P = (cos α | sin α)
> ~ sin(180° − α) = sin α
> ~ cos(180° − α) = −cos α

| Gleichung | α₁ | α₂ |
| sin α = c | sin⁻¹(c) | 180° − α₁ |
| cos α = c | cos⁻¹(c) | 360° − α₁ |

**Typische Fehler:** Sinus und Cosinus am Einheitskreis verwechseln: cos α ist die x-Koordinate, sin α die y-Koordinate. Die zweite Lösung vergessen. Beim Cosinus 180° − α₁ statt 360° − α₁ rechnen.""")

A('Selbsttest', ['m3-tr-st3-punkt', 'm3-tr-st3-luecke'])
PFADE.append({'id': 'v-m3-tr-ek', 'm': 3, 'v': 3, 'neu': 'Fassung 3: Kürzer, weniger Aufgaben, Gleichungen mit Sinus und mit Cosinus getrennt und mit Skizzen erklärt, ohne Flächenformel für stumpfe Winkel, Aufgabe von Zahlen zu Buchstaben. Fassung 2: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 1: Ladekran schwenkt nach hinten (Animation), Einheitskreis P = (cos α | sin α), Vorzeichen in den Quadranten, sin(180° − α), zwei Lösungen (Animation), Flächenformel für stumpfe Winkel.',
              'titel': 'Trigonometrie: Sinus und Cosinus am Einheitskreis',
              'beschr': 'Ein Ladekran schwenkt nach hinten: Einheitskreis mit P = (cos α | sin α), Vorzeichen in den vier Quadranten, sin(180° − α) = sin α und cos(180° − α) = −cos α, '
                        'zwei Lösungen von sin α = c und cos α = c (AG 4.2). Etwa 40 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 10  Extra: Flächenformel, Sinussatz und Cosinussatz, Johannes 2.1.2027, 13:17 („wird ein Abendgym Extra Lernpfad oder? So wie Kreis.“)
#     Zusatzstoff am Abendgymnasium, nicht im Maturakatalog. Die Flächenformel stand bis dahin in Lernpfad 8.
#     Roter Faden: Slackline über eine Schlucht (Sinussatz), Hütte, See und Parkplatz (Cosinussatz), zwei Inseln. Eigene Kontexte, Bilder und Zahlen.
#     Farben: Seite und gegenüberliegender Winkel gleich (a rot, b blau, c violett). Bilder und Animationen: patch700.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Lena will eine Slackline über eine Schlucht spannen, vom Baum A zum Baum C auf der anderen Seite. Direkt messen kann sie diese Strecke nicht. Auf ihrer Seite misst sie 30 m von A bis zu einem Punkt B, dazu die Winkel 70° bei A und 60° bei B. **Reicht ihr 35 m langes Band von A bis C?**

[[Bild trx-schlucht]]

[[Klick]]

Das Dreieck ABC hat keinen rechten Winkel. Ankathete, Gegenkathete und Hypotenuse gibt es hier also nicht.

Du lernst jetzt drei Formeln, die in **jedem** Dreieck gelten: die trigonometrische Flächenformel, den Sinussatz und den Cosinussatz. Alle drei entstehen mit demselben Trick: Eine Höhe teilt das Dreieck in zwei rechtwinkelige Dreiecke.

[[Klick]]

> **Bezeichnungen im Dreieck**
> [[Bild mb-trx-namen]]
> Jede Seite liegt dem Winkel mit dem passenden Buchstaben gegenüber: a gegenüber von α, b gegenüber von β, c gegenüber von γ.""")

T('Flächeninhalt mit dem Sinus', """Ein dreieckiges Grundstück hat bei A einen Winkel von 65°. Die beiden Seiten, die von A ausgehen, sind 50 m und 70 m lang. **Wie groß ist das Grundstück?**

[[Klick]]

[[Bild tr2-grund]]

Für den Flächeninhalt fehlt die Höhe h. Sie ist die Gegenkathete von 65°:

~ sin 65° = [[h | 50]] | · 50
~ h = 50 · sin 65° ≈ 45,32

[[Klick]]

~ A = [[70 · 45,32 | 2]] ≈ 1586

Das Grundstück ist etwa 1586 m² groß.""")

T('Allgemein: Flächeninhalt eines Dreiecks', """**Wie lautet die Formel für zwei Seiten b und c und den Winkel α dazwischen?**

[[Klick]]

[[Bild tr2-hoehe]]

~ sin α = [[h | b]] | · b
~ h = b · sin α

Das setzt du in die Flächenformel ein:

~ A = [[c · h | 2]] = [[c · b · sin α | 2]]

[[Klick]]

> **Trigonometrische Flächenformel**
> ~ A = [[b · c · sin α | 2]]
> ~ A = [[a · c · sin β | 2]]
> ~ A = [[a · b · sin γ | 2]]
> In Worten: Multipliziere zwei Seiten mit dem Sinus des Winkels, den sie einschließen, und dividiere durch 2.""")

T('Stumpfer Winkel', """Zwei Seiten eines Dreiecks sind 6 cm und 4 cm lang. **Bei welchem Winkel dazwischen ist der Flächeninhalt am größten?**

[[Klick]]

[[Animation trxflaeche]]

Am größten ist er bei 90°, denn sin 90° = 1:

~ A = [[6 · 4 · 1 | 2]] = 12

[[Klick]]

**Gilt die Formel auch bei einem stumpfen Winkel?** Die Höhe liegt dann außerhalb des Dreiecks:

[[Klick]]

[[Bild tr3-stumpf]]

~ h = b · sin(180° − γ)
~ h = b · sin γ

Denn sin(180° − γ) = sin γ, das kennst du vom Einheitskreis. Die Flächenformel gilt also für jeden Winkel im Dreieck.""")

A('Übung 1: Flächeninhalt', ['m3-tr4-flaeche', 'm3-tr4-buch', 'm3-tr7-flaeche'])

T('Zurück zur Schlucht', """Lena kennt c = 30 m, α = 70° und β = 60°. **Wie lang ist die Strecke b von A nach C?**

[[Klick]]

Der dritte Winkel ergibt sich aus der Winkelsumme:

~ γ = 180° − 70° − 60° = 50°

[[Klick]]

[[Bild trx-sinhoehe]]

Die Höhe h von A auf die Seite BC teilt das Dreieck. Im Dreieck ABF ist h die Gegenkathete von 60°:

~ sin 60° = [[h | 30]] | · 30
~ h = 30 · sin 60° ≈ 25,98

[[Klick]]

Im Dreieck AFC ist h die Gegenkathete von 50°:

~ sin 50° = [[25,98 | b]] | · b
~ b · sin 50° = 25,98 | : sin 50°
~ b = [[25,98 | sin 50°]] ≈ 33,9

Die Strecke ist etwa 33,9 m lang. Das 35 m lange Band reicht.""")

T('Allgemein: Der Sinussatz', """Den Flächeninhalt eines Dreiecks kannst du mit α oder mit β berechnen. **Was folgt, wenn du beide Formeln gleichsetzt?**

[[Klick]]

~ [[b · c · sin α | 2]] = [[a · c · sin β | 2]] | · 2
~ b · c · sin α = a · c · sin β | : c
~ b · sin α = a · sin β | : sin α
~ b = [[a · sin β | sin α]] | : sin β
~ [[b | sin β]] = [[a | sin α]]

Mit γ geht es genauso.

[[Klick]]

> **Sinussatz**
> [[Bild mb-trx-namen]]
> ~ [[a | sin α]] = [[b | sin β]] = [[c | sin γ]]
> In Worten: Dividierst du eine Seite durch den Sinus des Winkels gegenüber, kommt bei allen drei Seiten dasselbe heraus.

[[Klick]]

Lenas Rechnung wird damit kürzer. Bekannt ist das Paar c = 30 und γ = 50°:

~ [[b | sin 60°]] = [[30 | sin 50°]] | · sin 60°
~ b = [[30 · sin 60° | sin 50°]] ≈ 33,9

**Mit Technologie:** Stell zuerst auf Grad um.
• **GeoGebra (CAS):** Löse(b/sin(60°)=30/sin(50°), b)
• **TI-Nspire CAS:** solve(b/sin(60)=30/sin(50),b)
• **ClassPad II:** solve(b/sin(60)=30/sin(50),b)""")

T('Winkel mit dem Sinussatz', """In einem Dreieck sind a = 6 cm, b = 8 cm und α = 42°. **Wie groß ist β?**

[[Klick]]

Steht der gesuchte Winkel im Zähler, ist das Umformen leichter. Du darfst auf beiden Seiten den Kehrwert nehmen:

~ [[sin β | 8]] = [[sin 42° | 6]] | · 8
~ sin β = [[8 · sin 42° | 6]] ≈ 0,892
~ β₁ = sin⁻¹(0,892) ≈ 63,1°

[[Klick]]

Der Sinus hat zwischen 0° und 180° aber **zwei** Lösungen:

~ β₂ = 180° − 63,1° = 116,9°

**Passt β₂ auch in das Dreieck?**

[[Klick]]

[[Bild trx-zwei]]

Ja, denn 42° + 116,9° = 158,9° ist kleiner als 180°. Es gibt zwei verschiedene Dreiecke mit diesen Angaben.

[[Klick]]

> **Winkel mit dem Sinussatz**
> Der Rechner liefert nur den spitzen Winkel β₁. Prüfe auch β₂ = 180° − β₁.
> Ist α + β₂ kleiner als 180°, gibt es zwei Dreiecke, sonst nur eines.
> Liegt der bekannte Winkel der **längeren** der beiden Seiten gegenüber, gibt es immer nur ein Dreieck.""")

A('Übung 2: Sinussatz', ['m3-trx1-seite', 'm3-trx1-buch', 'm3-trx1-winkel'])

T('Zwei Seiten und der Winkel dazwischen', """Von einer Hütte A führen zwei gerade Forststraßen weg: eine 6 km zum See C, die andere 8 km zum Parkplatz B. Dazwischen liegt ein Winkel von 60°. **Wie weit ist es in der Luftlinie vom Parkplatz zum See?**

[[Bild trx-huette]]

[[Klick]]

Der Sinussatz hilft hier nicht: Zu keiner bekannten Seite kennst du den Winkel gegenüber. Wieder teilt eine Höhe das Dreieck:

[[Bild trx-koshoehe]]

**Links**, im Dreieck AFC, berechnest du x und h²:

~ cos 60° = [[x | 6]] | · 6
~ x = 6 · cos 60° = 3

~ h² = 6² − 3² = 27

[[Klick]]

**Rechts**, im Dreieck FBC, ist die waagrechte Kathete 8 − 3 = 5:

~ a² = 27 + 5²
~ a² = 52 | √
~ a ≈ 7,2

Vom Parkplatz zum See sind es etwa 7,2 km.""")

T('Allgemein: Der Cosinussatz', """**Wie berechnest du a allgemein aus b, c und α?**

[[Klick]]

[[Bild trx-kosallg]]

~ links: x = b · cos α
~ links: h² = b² − x²
~ rechts: a² = h² + (c − x)²

[[Klick]]

Setz h² ein und löse die Klammer auf:

~ a² = b² − x² + (c − x)²
~ a² = b² − x² + c² − 2 · c · x + x²
~ a² = b² + c² − 2 · c · x

[[Klick]]

Jetzt noch x = b · cos α einsetzen:

~ a² = b² + c² − 2 · b · c · cos α

[[Klick]]

> **Cosinussatz**
> [[Bild mb-trx-kos]]
> ~ a² = b² + c² − 2 · b · c · cos α
> ~ b² = a² + c² − 2 · a · c · cos β
> ~ c² = a² + b² − 2 · a · b · cos γ
> In Worten: Addiere die Quadrate von zwei Seiten und subtrahiere ihr doppeltes Produkt mal dem Cosinus des Winkels dazwischen. Das ergibt das Quadrat der dritten Seite.

[[Klick]]

Bei der Hütte:

~ a² = 6² + 8² − 2 · 6 · 8 · cos 60°
~ a² = 36 + 64 − 48 = 52""")

T('Cosinussatz und Satz des Pythagoras', """**Was wird aus dem Cosinussatz, wenn α = 90° ist?**

[[Klick]]

[[Animation trxkos]]

Wegen cos 90° = 0 fällt der letzte Teil weg. Übrig bleibt der Satz des Pythagoras:

~ a² = b² + c²

[[Klick]]

| Winkel α | [[+]] cos α | [[++]] Vergleich |
| spitz | positiv | a² < b² + c² |
| 90° | 0 | a² = b² + c² |
| stumpf | negativ | a² > b² + c² |

[[Klick]]

Bei einem stumpfen Winkel liegt die Höhe außerhalb des Dreiecks, und x = b · cos α ist negativ. Die Formel gilt auch dann.""")

T('Winkel aus drei Seiten', """Ein Dreieck hat die Seiten 3 cm, 5 cm und 7 cm. **Wie groß ist der größte Winkel?**

[[Klick]]

[[Bild trx-drei]]

Der größte Winkel liegt der längsten Seite gegenüber. Also ist a = 7, und α liegt zwischen 3 und 5:

~ 7² = 3² + 5² − 2 · 3 · 5 · cos α
~ 49 = 34 − 30 · cos α | − 34
~ 15 = −30 · cos α | : (−30)
~ cos α = −0,5
~ α = cos⁻¹(−0,5) = 120°

[[Klick]]

Zwischen 0° und 180° gehört zu jedem Cosinuswert genau ein Winkel. Anders als beim Sinussatz gibt es hier also keine zweite Lösung.

[[Klick]]

> **Winkel mit dem Cosinussatz**
> ~ cos α = [[b² + c² − a² | 2 · b · c]]""")

A('Übung 3: Cosinussatz', ['m3-trx2-seite', 'm3-trx2-buch', 'm3-trx2-winkel'])

T('Welcher Satz passt?', """**Woran erkennst du, ob du mit dem Sinussatz oder mit dem Cosinussatz beginnst?**

[[Klick]]

[[Bild trx-faelle]]

| gegeben | [[+]] Ansatz |
| eine Seite und zwei Winkel | dritten Winkel berechnen, dann Sinussatz |
| zwei Seiten und der Winkel gegenüber von einer der beiden | Sinussatz, auf zwei Lösungen achten |
| zwei Seiten und der Winkel dazwischen | Cosinussatz |
| drei Seiten | Cosinussatz, nach dem Winkel auflösen |

[[Klick]]

> **Sinussatz oder Cosinussatz?**
> Kennst du zwei Winkel, berechne zuerst den dritten.
> Kennst du eine Seite **und** den Winkel gegenüber, nimm den Sinussatz. Sonst nimm den Cosinussatz.""")

T('Entfernung zweier Inseln', """In einem See liegen zwei kleine Inseln P und Q. Vom Ufer aus wird vermessen: A und B sind 100 m voneinander entfernt, die Winkel stehen in der Skizze. **Wie weit sind die Inseln voneinander entfernt?**

[[Bild trx-inseln]]

[[Klick]]

Im Dreieck APQ liegt bei A der Winkel 35°. Kennst du AP und AQ, hilft der Cosinussatz.

[[Klick]]

**1. Sinussatz im Dreieck ABP:** Bei A liegen 45° + 35° = 80°, bei B 40°. Für P bleiben 60°.

~ [[AP | sin 40°]] = [[100 | sin 60°]] | · sin 40°
~ AP = [[100 · sin 40° | sin 60°]] ≈ 74,2

[[Klick]]

**2. Sinussatz im Dreieck ABQ:** Bei A liegen 45°, bei B 40° + 35° = 75°. Für Q bleiben 60°.

~ [[AQ | sin 75°]] = [[100 | sin 60°]] | · sin 75°
~ AQ = [[100 · sin 75° | sin 60°]] ≈ 111,5

[[Klick]]

**3. Cosinussatz im Dreieck APQ:**

~ PQ² = 74,2² + 111,5²
~ [[leer PQ² =]] − 2 · 74,2 · 111,5 · cos 35°
~ PQ² ≈ 4383,7 | √
~ PQ ≈ 66,2

Die Inseln sind etwa 66 m voneinander entfernt.""")

A('Übung 4: Vermessung', ['m3-trx3-zuord', 'm3-trx3-ballon'])

T('Das Wichtigste auf einen Blick', """> **Formeln für jedes Dreieck**
> [[Bild mb-trx-namen]]
> ~ A = [[b · c · sin α | 2]]
> ~ [[a | sin α]] = [[b | sin β]] = [[c | sin γ]]
> ~ a² = b² + c² − 2 · b · c · cos α

| Formel | Idee der Herleitung |
| Flächenformel | h = b · sin α in A = [[c · h | 2]] einsetzen |
| Sinussatz | zwei Flächenformeln gleichsetzen |
| Cosinussatz | Höhe einzeichnen, zweimal Satz des Pythagoras |

**Typische Fehler:** Beim Sinussatz eine Seite mit dem falschen Winkel verbinden. Die zweite Lösung 180° − β₁ nicht prüfen. Beim Cosinussatz einen Winkel einsetzen, der nicht zwischen den beiden Seiten liegt, oder am Ende die Wurzel vergessen.""")

A('Selbsttest', ['m3-trx-st-2aus5', 'm3-trx-st-luecke', 'm3-trx-st-regatta'])
PFADE.append({'id': 'v-m3-tr-extra', 'm': 3, 'v': 2, 'neu': 'Fassung 2: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 1: Extra fürs Abendgymnasium mit trigonometrischer Flächenformel (bisher in „Anwendungen in Ebene und Raum“), Sinussatz und Cosinussatz, jeweils zuerst als Zahlenbeispiel, dann mit Herleitung.',
              'titel': 'Extra: Flächenformel, Sinussatz und Cosinussatz',
              'beschr': 'Zusatzstoff am Abendgymnasium, nicht im Maturakatalog: trigonometrische Flächenformel, Sinussatz und Cosinussatz mit Herleitung, '
                        'zwei Lösungen beim Sinussatz, Vergleich mit dem Satz des Pythagoras, Vermessungsaufgaben. Etwa 60 Minuten.',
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
   'Hausübung zum Extra-Lernpfad (Zusatzstoff am Abendgymnasium, nicht im Maturakatalog): Gleichung aufstellen, zweite Lösung, Linearfaktoren, komplexe Lösungen und ein Beet mit Umfang und Fläche.',
   ['m3-pk-qg4-gleichung', 'm3-pk-qg4-zweite', 'm3-pk-qg4-zerlegen', 'm3-pk-qg4-komplex', 'm3-pk-qg4-mc', 'm3-pk-qg4-luecke', 'm3-pk-qg4-beet']),
  ('fkt-grund', 'Funktionen: Grundlagen',
   'Hausübung für etwa eine Woche: Funktion oder nicht (Alltag und Graphen), Tabelle und Graph, Punkte eintragen (Backrohr), Regenwassertank, Wertetabelle, Stellen berechnen und eine Typ-2-Aufgabe (Parkgarage).',
   ['m3-pk-fg-zuord', 'm3-pk-fg-graphen', 'm3-pk-fg-tabgraph', 'm3-pk-fg-punkte', 'm3-pk-fg-ablesen', 'm3-pk-fg-werte', 'm3-pk-fg-stellen', 'm3-pk-fg-t2']),
  ('lf-kd', 'Lineare Funktionen: k und d',
   'Hausübung für etwa eine Woche: Tabelle vorwärts und zurück, Schnittpunkte mit den Achsen, Geraden durch zwei Punkte, Graph zeichnen, Rechnung vom Installateur, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Pool abpumpen).',
   ['m3-pk-lf1-tabelle', 'm3-pk-lf1-achsen', 'm3-pk-lf1-zweipunkte', 'm3-pk-lf1-zeichnen', 'm3-pk-lf1-handwerker', 'm3-pk-lf1-2aus5', 'm3-pk-lf1-zuord', 'm3-pk-lf1-pool']),
  ('lf-modelle', 'Lineare Modelle und direkte Proportionalität',
   'Hausübung für etwa eine Woche: Umzugskosten, Drucker und eine proportionale Tabelle, Handytarife vergleichen, Messreihe beim Füllen eines Beckens, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (zwei Kerzen).',
   ['m3-pk-lf2-umzug', 'm3-pk-lf2-drucker', 'm3-pk-lf2-proptab', 'm3-pk-lf2-handy', 'm3-pk-lf2-becken', 'm3-pk-lf2-2aus5', 'm3-pk-lf2-zuord', 'm3-pk-lf2-kerzen']),
  ('qf-graph', 'Quadratische Funktionen: Graph, Scheitel und Nullstellen',
   'Hausübung für etwa eine Woche: Scheitel und Nullstellen berechnen, Anzahl der Nullstellen mit der Diskriminante, Parameter bestimmen, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Brückenbogen).',
   ['m3-pk-qf1-scheitel', 'm3-pk-qf2-null', 'm3-pk-qf2-anzahl', 'm3-pk-qf2-param', 'm3-pk-qf1-param', 'm3-pk-qf1-zuord', 'm3-pk-qf2-zuord', 'm3-pk-qf1-t2']),
  ('qf-null', 'Quadratische Funktionen: Anwendungen',
   'Hausübung für etwa eine Woche: Delfinsprung, Hängebrücke, Schnittpunkte mit einer Geraden, Symmetrie nutzen, drei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Feuerwerksrakete).',
   ['m3-pk-qf2-delfin', 'm3-pk-qf2-seil', 'm3-pk-qf2-schnitt', 'm3-pk-qf1-symm', 'm3-pk-qf1-luecke', 'm3-pk-qf1-2aus5', 'm3-pk-qf2-2aus5', 'm3-pk-qf2-t2']),
  ('ip', 'Indirekte Proportionalität',
   'Hausübung für etwa eine Woche: Wertetabelle, c aus Punkt und Graph bestimmen, Kosten aufteilen, drei Typ-1-Aufgaben zu Produkt, Verdoppeln und Prozenten und eine Typ-2-Aufgabe (Bahnstrecke).',
   ['m3-pk-ip-tabelle', 'm3-pk-ip-punkt', 'm3-pk-ip-graph', 'm3-pk-ip-huette', 'm3-pk-ip-zuord', 'm3-pk-ip-2aus5', 'm3-pk-ip-luecke', 'm3-pk-ip-t2']),
  ('pot', 'Potenzfunktionen',
   'Hausübung für etwa eine Woche: Wertetabelle mit Wurzel, a und b bestimmen, Würfeloberfläche, vier Typ-1-Aufgaben zu Symmetrie, Funktionstypen und Faktoren und eine Typ-2-Aufgabe (Bremsweg).',
   ['m3-pk-pot-tabelle', 'm3-pot1-faktor', 'm3-pk-pot-symm', 'm3-pk-pot-ab', 'm3-pk-pot-wuerfel', 'm3-pot3-pendel', 'm3-pk-pot-zuord', 'm3-pk-pot-2aus5', 'm3-pk-pot-luecke', 'm3-pk-pot-t2']),
  ('tr-grund', 'Trigonometrie: Sinus, Cosinus und Tangens',
   'Hausübung für etwa eine Woche: Seiten und Winkel in zwei Serien, Baumschatten, Rutsche, ein Dreieck auflösen, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Förderband).',
   ['m3-pk-tr1-seiten', 'm3-pk-tr1-winkel', 'm3-pk-tr1-baum', 'm3-pk-tr1-rutsche', 'm3-pk-tr1-dreieck', 'm3-pk-tr1-zuord', 'm3-pk-tr1-2aus5', 'm3-pk-tr1-t2']),
  ('tr-anw', 'Trigonometrie: Anwendungen in Ebene und Raum',
   'Hausübung für etwa eine Woche: Drachen, Flussbreite, Steigungen, Raute, Stab in der Kiste, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Drohne).',
   ['m3-pk-tr2-drachen', 'm3-pk-tr2-fluss', 'm3-pk-tr2-steigung', 'm3-pk-tr2-raute', 'm3-pk-tr2-kiste', 'm3-pk-tr2-zuord', 'm3-pk-tr2-2aus5', 'm3-pk-tr2-t2']),
  ('tr-ek', 'Trigonometrie: Sinus und Cosinus am Einheitskreis',
   'Hausübung für etwa eine Woche: Werte mit Technologie, Gleichungen mit zwei Lösungen, Windrad, Fahrradpedal, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Sonnensegel).',
   ['m3-pk-tr3-werte', 'm3-pk-tr3-gleichung', 'm3-pk-tr3-windrad', 'm3-pk-tr3-pedal', 'm3-pk-tr3-zuord', 'm3-pk-tr3-2aus5', 'm3-pk-tr3-t2']),
  ('tr-extra', 'Extra: Flächenformel, Sinussatz und Cosinussatz',
   'Hausübung zum Extra-Lernpfad (Zusatzstoff am Abendgymnasium, nicht im Maturakatalog): Flächeninhalt, Dreiecke auflösen, zwei mögliche Dreiecke, Fahnenmast am Hang, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Park).',
   ['m3-pk-tr3-flaeche', 'm3-pk-trx-wsw', 'm3-pk-trx-ssw', 'm3-pk-trx-sss', 'm3-pk-trx-mast', 'm3-tr4-parallelogramm', 'm3-pk-trx-2aus5', 'm3-pk-trx-park']),
]
# Eigene Fassungen einzelner Pakete (Johannes 27.12., 23:41–23:43: Grundlagen ohne Funktionstypen und ohne quadratische Gleichungen)
_PK_FASSUNG = {'qg-extra': (2, 'Fassung 2: Neue Aufgabe „Gleichung aufstellen“ statt Raten, sonst zum neuen Lernpfad passend. ' + PKNEU_M3),
               'tr-ek': (2, 'Fassung 2: Die Aufgabe zur Fläche mit stumpfem Winkel ist weggefallen. ' + PKNEU_M3),
               'pot': (2, 'Fassung 2: Zwei Aufgaben aus dem Lernpfad dazugenommen (x verdoppeln, Fadenpendel). ' + PKNEU_M3),
               'qf-graph': (2, 'Fassung 2: Nullstellen und Diskriminante gehören jetzt zu diesem Paket. ' + PKNEU_M3),
               'qf-null': (2, 'Fassung 2: Nur noch Anwendungen und gemischte Aufgaben, neu sind Delfinsprung und Hängebrücke. ' + PKNEU_M3),
               'fkt-grund': (2, 'Fassung 2: Neue Aufgabe „Punkte eintragen“ (Backrohr), „Stellen berechnen“ mit f(x) = 3 · x − 6 statt einer quadratischen Gleichung, die Aufgabe zu Funktionstypen ist weggefallen. ' + PKNEU_M3)}
for _kurz, _titel, _zus, _ids in _PK_LISTE:
    _v, _neu = _PK_FASSUNG.get(_kurz, (PKV_M3, PKNEU_M3))
    PAKETE.append({'id': 'pk-m3-' + _kurz, 'm': 3, 'v': _v, 'neu': _neu, 'titel': 'Übung: ' + _titel,
                   'beschr': 'Passt zum Lernpfad „' + _titel + '“. ' + _zus, 'aufgaben': _ids})
