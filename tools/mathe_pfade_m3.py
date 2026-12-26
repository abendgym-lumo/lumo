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
# Aufgabenpakete (Hausübung): bis M5 klassische Schularbeiten, darum zuerst Trainingsaufgaben wie im Schulbuch,
# dann zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe.
# ---------------------------------------------------------------------------
PKV_M3 = 1
PKNEU_M3 = 'Fassung 1: Hausübung für etwa eine Woche, zuerst klassische Trainingsaufgaben, dann zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe.'
_PK_LISTE = [
  ('qg-sonder', 'Sonderfälle: Wurzelziehen und Herausheben',
   'Hausübung für etwa eine Woche: zwei Serien zum Lösen, drei Textaufgaben (Klippensprung, Grundstück, Ballwurf), zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Springbrunnen).',
   ['m3-pk-qg1-wurzel', 'm3-pk-qg1-heraus', 'm3-pk-qg1-klippe', 'm3-pk-qg1-grund', 'm3-pk-qg1-ball', 'm3-pk-qg1-2aus5', 'm3-pk-qg1-param', 'm3-pk-qg1-t2']),
]
for _kurz, _titel, _zus, _ids in _PK_LISTE:
    PAKETE.append({'id': 'pk-m3-' + _kurz, 'm': 3, 'v': PKV_M3, 'neu': PKNEU_M3, 'titel': 'Übung: ' + _titel,
                   'beschr': 'Passt zum Lernpfad „' + _titel + '“. ' + _zus, 'aufgaben': _ids})
