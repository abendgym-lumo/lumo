"""Lernpfade für Mathematik M1. Wird von tools/mathe_pfade_gen.py importiert.

Auftrag von Johannes (27.12.2026, 17:39): M1/M2 mit dem Grundkompetenzenkatalog abgleichen, Schwerpunkt Zentralmatura, M1/M2 dienen auch
zum Aufwärmen (manche waren 15 Jahre nicht in der Schule). 18:59 „Ja passt“ zum Konzept, 19:00 „Immer im Hinblick auf die Matura gestalten“.
Regeln: nichts voraussetzen, zuerst im Kopf, Beispiele aus dem Alltag Erwachsener, in jedem Lernpfad zeigen, wo der Stoff bei der Matura vorkommt.
Textformat wie in mathe_pfade_gen.py.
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
# 1  Rechnen mit ganzen Zahlen (AG 1.1; Ausblick AN 1.1, Funktionswerte)
#    Konto als Einstieg, danach Zahlengerade (Animation zgerade), Thermometer, Muster-Tabellen.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Auf deinem Konto stehen −40 €. Du bekommst 100 € zurücküberwiesen, dann wird die Stromrechnung mit 85 € abgebucht. **Wie hoch ist dein Kontostand danach?**

[[Klick]]

| Buchung | Kontostand |
| Anfang | −40 € |
| + 100 € | 60 € |
| − 85 € | −25 € |

Am nächsten Tag merkt die Bank: Eine Abbuchung von 20 € war ein Irrtum. Sie wird gestrichen. **Steigt oder sinkt dein Kontostand?**

[[Klick]]

Er steigt um 20 €. Eine Schuld wegnehmen ist so gut wie Geld bekommen:

~ −25 − (−20) = −25 + 20
~ = −5

In diesem Lernpfad rechnest du mit negativen Zahlen, zuerst im Kopf, dann mit Technologie. Wir beginnen ganz von vorne, du brauchst kein Vorwissen.

**Wo kommt das bei der Matura vor?** Es gibt eigene Aufgaben dazu (Grundkompetenz AG 1.1). Vor allem brauchst du es aber nebenbei: beim Einsetzen in Formeln und beim Berechnen von Änderungen. Ein falsches Vorzeichen kostet dort leicht den ganzen Punkt.""")

T('Negative Zahlen auf der Zahlengeraden', """**Was ist kleiner: −8 oder −3?** Denk an die Temperatur.

[[Klick]]

[[Bild gz-gerade]]

−8 ist kleiner, denn −8 °C ist kälter als −3 °C. Auf der Zahlengeraden steht die kleinere Zahl weiter links. Man schreibt −8 < −3 und liest „−8 ist kleiner als −3“. Die Spitze zeigt zur kleineren Zahl.

| Begriff | Beispiel |
| natürliche Zahlen ℕ | 0, 1, 2, 3, … |
| ganze Zahlen ℤ | …, −2, −1, 0, 1, 2, … |
| Gegenzahl | Die Gegenzahl von 3 ist −3, die Gegenzahl von −8 ist 8. |
| Betrag | Abstand von der Null: Der Betrag von −8 ist 8. |

Für den Betrag gibt es ein kurzes Zeichen, zwei senkrechte Striche: |−8| = 8 und |3| = 3. Ein Betrag ist nie negativ.

**Ist −a immer eine negative Zahl?**

[[Klick]]

Nein. −a ist die Gegenzahl von a. Für a = −5 ist −a = 5, also positiv.""")

T('Addieren und Subtrahieren', """Plus und Minus sind Wege auf der Zahlengeraden. **In welche Richtung gehst du bei 3 − (−4)?**

[[Klick]]

[[Animation zgerade]]

Das Muster in der Tabelle zeigt, warum es nach rechts geht:

| Rechnung | Ergebnis |
| 5 − 2 | 3 |
| 5 − 1 | 4 |
| 5 − 0 | 5 |
| 5 − (−1) | 6 |
| 5 − (−2) | 7 |

Du ziehst jedes Mal um 1 weniger ab, also wird das Ergebnis jedes Mal um 1 größer.

> **Rechenzeichen und Vorzeichen**
> ~ a + (−b) = a − b
> ~ a − (−b) = a + b
> In Worten: Eine negative Zahl addieren heißt subtrahieren. Eine negative Zahl subtrahieren heißt addieren.

**Berechne −7 + 4 und −7 − 4.**

[[Klick]]

~ −7 + 4 = −3
~ −7 − 4 = −11

Bei −7 − 4 gehst du von −7 aus noch weiter nach links. Das Ergebnis einer Addition heißt **Summe**, das Ergebnis einer Subtraktion heißt **Differenz**.""")

T('Änderungen berechnen', """In der Früh hat es −6 °C, zu Mittag 3 °C. **Um wie viel Grad ist die Temperatur gestiegen?**

[[Klick]]

[[Bild gz-thermo]]

~ 3 − (−6) = 3 + 6
~ = 9

Die Temperatur ist um 9 °C gestiegen.

> **Änderung**
> ~ Änderung = neuer Wert − alter Wert
> Positiv heißt: Der Wert ist gestiegen. Negativ heißt: Der Wert ist gesunken.

Bis zum Abend sinkt die Temperatur von 3 °C auf −4 °C. **Berechne die Änderung.**

[[Klick]]

~ −4 − 3 = −7

Die Temperatur ist um 7 °C gesunken.

**Bei der Matura** heißt das „absolute Änderung“ (Grundkompetenz AN 1.1). Du rechnest dort genauso: neu minus alt. Die Reihenfolge ist wichtig, sonst stimmt das Vorzeichen nicht.""")

A('Übung 1: Addieren, Subtrahieren, Änderungen', ['m1-gz1-serie', 'm1-gz1-konto', 'm1-gz1-aenderung', 'm1-gz1-luecke'])

T('Multiplizieren und Dividieren', """Vier Monate lang werden dir je 15 € abgebucht: 4 · (−15) = −60. Das sind zusammen 60 € weniger. **Aber was ist (−4) · (−15)?**

[[Klick]]

Schau dir zuerst ein Muster mit kleineren Zahlen an:

| Rechnung | Ergebnis |
| 2 · (−3) | −6 |
| 1 · (−3) | −3 |
| 0 · (−3) | 0 |
| (−1) · (−3) | 3 |
| (−2) · (−3) | 6 |

Von Zeile zu Zeile wird das Ergebnis um 3 größer. Darum ist minus mal minus plus, und (−4) · (−15) = 60.

> **Vorzeichenregel für mal und durch**
> | Vorzeichen der beiden Zahlen | Ergebnis |
> | gleich | positiv |
> | verschieden | negativ |

**Berechne (−12) : (−3) und 20 : (−5).**

[[Klick]]

~ (−12) : (−3) = 4
~ 20 : (−5) = −4

Die Regel gilt nur für mal und durch. Bei −2 − 3 = −5 hilft sie nicht, das ist ein Weg nach links.

**Durch null kann man nicht dividieren.** Bei 5 : 0 müsste eine Zahl mal 0 wieder 5 ergeben, und die gibt es nicht. Umgekehrt geht es: 0 : 5 = 0.""")

T('Hochzahlen und Vorzeichen', """Eine Hochzahl sagt, wie oft eine Zahl mit sich selbst multipliziert wird: 2⁴ = 2 · 2 · 2 · 2 = 16. **Ist (−3)² dasselbe wie −3²?**

[[Klick]]

~ (−3)² = (−3) · (−3)
~ = 9
~~
~ −3² = −(3 · 3)
~ = −9

Nein! Die Hochzahl gilt nur für das, was direkt vor ihr steht. Mit Klammer wird die ganze Zahl −3 quadriert, ohne Klammer nur die 3.

| Rechnung | Ergebnis |
| (−2)² | 4 |
| (−2)³ | −8 |
| (−2)⁴ | 16 |
| (−2)⁵ | −32 |

> **Negative Zahl mit Hochzahl**
> Gerade Hochzahl: Das Ergebnis ist positiv. Ungerade Hochzahl: Das Ergebnis ist negativ.
> Eine negative Zahl steht beim Potenzieren immer in Klammern.

**Mit Technologie:** GeoGebra und TI-Nspire rechnen genauso. Die Eingabe (-3)^2 liefert 9, die Eingabe -3^2 liefert −9. Vergisst du die Klammer, ist das Ergebnis falsch, obwohl der Rechner richtig rechnet.""")

A('Übung 2: Mal, durch, hoch', ['m1-gz2-serie', 'm1-gz2-hoch', 'm1-gz2-abo', 'm1-gz2-2aus5'])

T('Was kommt zuerst?', """Zwei Personen berechnen 2 + 3 · (−4). Eine bekommt −20, die andere −10. **Wer hat recht?**

[[Klick]]

Richtig ist −10, denn mal kommt vor plus: 2 + (−12) = −10.

> **Reihenfolge**
> | Schritt | Was? |
> | 1 | Klammern |
> | 2 | Hochzahlen |
> | 3 | mal und durch, von links nach rechts |
> | 4 | plus und minus, von links nach rechts |

**Berechne 5 − 2 · (1 − 4)².** Schreib in jede Zeile nur einen Schritt.

[[Klick]]

~ 5 − 2 · (1 − 4)² = 5 − 2 · (−3)²
~ = 5 − 2 · 9
~ = 5 − 18
~ = −13

Der häufigste Fehler ist, mit 5 − 2 = 3 zu beginnen. Die 2 gehört aber zum Malzeichen.

**Von links nach rechts** ist wichtig, wenn gleichrangige Zeichen vorkommen: 10 − 4 − 3 = 6 − 3 = 3 und 24 : 4 · 2 = 6 · 2 = 12.""")

T('Einsetzen wie bei der Matura', """Bei der Matura setzt du oft eine Zahl in eine Formel ein. Ein Beispiel: y = x² − 3 · x + 1. **Berechne y für x = −2.**

[[Klick]]

~ y = (−2)² − 3 · (−2) + 1
~ = 4 + 6 + 1
~ = 11

> **Einsetzen**
> Ersetze den Buchstaben durch die Zahl. Eine negative Zahl setzt du immer in Klammern ein.

Ohne Klammern entsteht −2² = −4 statt (−2)² = 4, und das Ergebnis ist falsch.

Mit gerundeten Zahlen prüfst du ein Ergebnis im Kopf. Der Rechner zeigt für 19 · (−31) die Zahl 589. **Kann das stimmen?**

[[Klick]]

Nein, denn 20 · (−30) = −600. Das Ergebnis muss negativ sein und in der Nähe von −600 liegen. Richtig ist −589.""")

A('Übung 3: Reihenfolge und Einsetzen', ['m1-gz3-serie', 'm1-gz3-einsetzen', 'm1-gz3-richtig', 'm1-gz3-param'])

T('Das Wichtigste auf einen Blick', """| Thema | Regel und Beispiel |
| Vergleichen | Weiter links ist kleiner: −8 < −3 |
| Negative Zahl subtrahieren | 3 − (−4) = 3 + 4 = 7 |
| Änderung | neu minus alt: 3 − (−6) = 9 |
| mal und durch | gleiche Vorzeichen: positiv, verschiedene: negativ |
| Hochzahl | (−3)² = 9, aber −3² = −9 |
| Reihenfolge | Klammer, Hochzahl, mal und durch, plus und minus |
| Einsetzen | negative Zahlen in Klammern |

**Typische Fehler:** „minus und minus ist plus“ bei −2 − 3 verwenden (richtig ist −5); bei der Änderung alt minus neu rechnen; −3² und (−3)² verwechseln; bei 5 − 2 · 9 zuerst 5 − 2 rechnen; beim Einsetzen die Klammern vergessen.""")

A('Selbsttest', ['m1-gz-st-serie', 'm1-gz-st-rechenop', 'm1-gz-st-summe', 'm1-gz-st-wetter', 'm1-gz-st-quiz'])
PFADE.append({'id': 'v-m1-ganz', 'm': 1, 'v': 1, 'neu': 'Neu: Kontostand, Zahlengerade (Animation), Änderungen, Vorzeichenregeln, Hochzahlen, Reihenfolge, Einsetzen.',
              'titel': 'Rechnen mit ganzen Zahlen',
              'beschr': 'Zum Aufwärmen, ohne Vorwissen: negative Zahlen auf der Zahlengeraden, Änderungen berechnen, Vorzeichenregeln, Hochzahlen, '
                        'Reihenfolge beim Rechnen und Einsetzen in Formeln (AG 1.1). Selbsttest mit Aufgaben im Maturaformat. Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# Aufgabenpakete (Hausübung) und Startcheck
# ---------------------------------------------------------------------------
_PK_LISTE = [
  ('ganz', 'Rechnen mit ganzen Zahlen',
   'Hausübung für etwa eine Woche: drei Serien zum Kopfrechnen, Lift im Bürohaus, Werte einsetzen, vier Typ-1-Aufgaben nach Art der Matura und eine Typ-2-Aufgabe (Gewinn und Verlust).',
   ['m1-pk-gz-strich', 'm1-pk-gz-punkt', 'm1-pk-gz-reihe', 'm1-pk-gz-lift', 'm1-pk-gz-einsetzen', 'm1-pk-gz-zuord', 'm1-pk-gz-2aus5', 'm1-pk-gz-differenz', 'm1-pk-gz-t2']),
]
PAKETE.append({'id': 'pk-m1-start', 'm': 1, 'v': 1, 'neu': 'Neu: Startcheck für M1.', 'titel': 'Startcheck M1 (freiwillig)',
               'beschr': 'Zehn kurze Aufgaben aus dem ganzen Modul, etwa 15 Minuten, zum Einschätzen und nicht zum Benoten. Bei jeder Lösung steht, wo das Thema wiederholt wird. Vorwissen ist nicht nötig.',
               'aufgaben': ['m1-sc-ganz', 'm1-sc-reihe', 'm1-sc-bruch', 'm1-sc-dezimal', 'm1-sc-prozent', 'm1-sc-term', 'm1-sc-gleichung', 'm1-sc-text', 'm1-sc-rechteck', 'm1-sc-winkel']})
for _kurz, _titel, _zus, _ids in _PK_LISTE:
    PAKETE.append({'id': 'pk-m1-' + _kurz, 'm': 1, 'v': 1, 'neu': 'Neu: Hausübungspaket zum Lernpfad.', 'titel': 'Übung: ' + _titel,
                   'beschr': 'Passt zum Lernpfad „' + _titel + '“. ' + _zus, 'aufgaben': _ids})
