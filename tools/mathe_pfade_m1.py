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
# 2  Brüche und Dezimalzahlen (AG 1.1; Ausblick Wahrscheinlichkeiten, Runden)
#    Lohn 2 400 € als Einstieg, Balken (Animationen bruchbalken, bruchadd), Rechteck, Gläser.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Nora verdient 2 400 € im Monat. [[1 | 3]] davon geht für die Miete weg, [[1 | 4]] für Lebensmittel. **Wie viel Geld bleibt übrig?**

[[Klick]]

| Ausgabe | Rechnung | Betrag |
| Miete | 2 400 : 3 | 800 € |
| Lebensmittel | 2 400 : 4 | 600 € |
| übrig | 2 400 − 1 400 | 1 000 € |

**Welcher Teil des Lohns ist das zusammen: [[1 | 3]] + [[1 | 4]]?** Jemand rechnet oben plus oben, unten plus unten und bekommt [[2 | 7]]. Kann das stimmen?

[[Klick]]

Nein. [[2 | 7]] von 2 400 € sind nur rund 686 €. Das ist weniger als die Miete allein! Wie es richtig geht, siehst du in diesem Lernpfad.

**Wo kommt das bei der Matura vor?** Zahlen als Bruch oder Kommazahl haben eigene Aufgaben (Grundkompetenz AG 1.1). Dazu sind Wahrscheinlichkeiten oft Brüche, und fast jedes Ergebnis musst du sinnvoll runden.""")

T('Was ein Bruch bedeutet', """Drei Pizzen werden auf vier Personen gerecht aufgeteilt. **Wie viel bekommt jede Person?**

[[Klick]]

Jede Person bekommt drei Viertel einer Pizza. Ein Bruch ist also eine Division:

~ 3 : 4 = [[3 | 4]]
~ = 0,75

| Teil des Bruchs | Bedeutung bei [[3 | 4]] |
| Zähler (oben) | 3 Teile werden genommen |
| Nenner (unten) | in 4 gleich große Teile wird geteilt |

Der Nenner ist nie 0, denn durch 0 kann man nicht dividieren.

**Berechne [[3 | 4]] von 2 400 €.**

[[Klick]]

Zuerst teilen, dann vervielfachen:

~ 2 400 : 4 = 600
~ 600 · 3 = 1 800

[[3 | 4]] von 2 400 € sind 1 800 €. Das Wort „von“ bedeutet bei Brüchen „mal“: [[3 | 4]] · 2 400 = 1 800.""")

T('Erweitern und Kürzen', """**Was ist mehr: [[2 | 3]] oder [[4 | 6]] einer Tafel Schokolade?**

[[Klick]]

[[Animation bruchbalken]]

Es ist gleich viel. Die Stücke sind nur kleiner, dafür sind es mehr. Beim **Erweitern** werden Zähler und Nenner mit derselben Zahl multipliziert. Beim **Kürzen** werden beide durch dieselbe Zahl dividiert:

~ [[2 | 3]] = [[2 · 2 | 3 · 2]] = [[4 | 6]]
~ [[12 | 18]] = [[12 : 6 | 18 : 6]] = [[2 | 3]]

> **Erweitern und Kürzen**
> [[Bild mb-br-erw]]
> ~ [[a | b]] = [[a · n | b · n]]
> In Worten: Zähler und Nenner mit derselben Zahl multiplizieren oder durch dieselbe Zahl dividieren. Der Wert bleibt gleich. (b und n sind nicht 0.)

**Kürze [[30 | 45]] so weit wie möglich.**

[[Klick]]

Du darfst in mehreren Schritten kürzen: zuerst durch 5, dann durch 3.

~ [[30 | 45]] = [[6 | 9]]
~ = [[2 | 3]]""")

A('Übung 1: Brüche verstehen', ['m1-br1-kuerzen', 'm1-br1-zwoelftel', 'm1-br1-teil', 'm1-br1-luecke'])

T('Brüche addieren und subtrahieren', """Zurück zu Noras Lohn: **Wie viel ist [[1 | 3]] + [[1 | 4]]?**

[[Klick]]

[[Animation bruchadd]]

Drittel und Viertel sind verschieden große Teile. Mit Zwölfteln klappt es, denn 12 ist durch 3 und durch 4 teilbar:

~ [[1 | 3]] + [[1 | 4]] = [[4 | 12]] + [[3 | 12]]
~ = [[7 | 12]]

[[7 | 12]] des Lohns sind weg, [[5 | 12]] bleiben übrig. Die Probe stimmt: 2 400 : 12 · 5 = 1 000 €.

> **Addieren und Subtrahieren**
> ~ [[a | c]] + [[b | c]] = [[a + b | c]]
> ~ [[a | c]] − [[b | c]] = [[a − b | c]]
> In Worten: Bring beide Brüche auf denselben Nenner. Dann rechnest du nur mit den Zählern, der Nenner bleibt gleich.

**Berechne [[1 | 2]] − [[2 | 3]] und 2 + [[3 | 5]].**

[[Klick]]

~ [[1 | 2]] − [[2 | 3]] = [[3 | 6]] − [[4 | 6]] = −[[1 | 6]]
~ 2 + [[3 | 5]] = [[10 | 5]] + [[3 | 5]] = [[13 | 5]]

Eine ganze Zahl schreibst du zuerst als Bruch: 2 = [[10 | 5]].""")

T('Brüche multiplizieren', """Von einem Garten sind [[3 | 4]] Wiese. Auf [[2 | 3]] der Wiese wachsen Obstbäume. **Welcher Teil des ganzen Gartens ist das?**

[[Klick]]

[[Bild br-mal]]

6 von 12 Feldern sind orange, also die Hälfte des Gartens. Ohne Bild rechnest du Zähler mal Zähler und Nenner mal Nenner:

~ [[2 | 3]] · [[3 | 4]] = [[2 · 3 | 3 · 4]]
~ = [[6 | 12]]
~ = [[1 | 2]]

> **Multiplizieren**
> ~ [[a | b]] · [[c | d]] = [[a · c | b · d]]
> In Worten: Zähler mal Zähler, Nenner mal Nenner. Einen gemeinsamen Nenner brauchst du dafür nicht.

**Bei der Matura** kommt genau diese Rechnung bei Wahrscheinlichkeiten vor: „zwei Drittel von drei Vierteln“ ist eine Multiplikation.""")

T('Brüche dividieren', """Du hast 3 Liter Saft und füllst Gläser zu je [[1 | 4]] Liter. **Wie viele Gläser werden voll?**

[[Klick]]

[[Bild br-glas]]

Es sind 12 Gläser. In jedem Liter stecken 4 Viertel, also:

~ 3 : [[1 | 4]] = 3 · 4
~ = 12

Durch einen kleinen Bruch dividieren ergibt also eine größere Zahl. Vertauscht man bei einem Bruch Zähler und Nenner, entsteht der **Kehrwert**. Der Kehrwert von [[1 | 4]] ist 4, der Kehrwert von [[2 | 5]] ist [[5 | 2]].

> **Dividieren**
> ~ [[a | b]] : [[c | d]] = [[a | b]] · [[d | c]]
> In Worten: Statt durch einen Bruch zu dividieren, multiplizierst du mit seinem Kehrwert.

**Berechne [[3 | 4]] : [[2 | 5]].**

[[Klick]]

~ [[3 | 4]] : [[2 | 5]] = [[3 | 4]] · [[5 | 2]]
~ = [[15 | 8]]""")

A('Übung 2: Mit Brüchen rechnen', ['m1-br2-strich', 'm1-br2-punkt', 'm1-br2-torte', 'm1-br2-2aus5'])

T('Bruch und Dezimalzahl', """**Welche Zahl ist größer: 0,3 oder [[1 | 3]]?**

[[Klick]]

Dividiere Zähler durch Nenner: 1 : 3 = 0,3333… Die 3 kommt ohne Ende wieder. Also ist [[1 | 3]] ein bisschen größer als 0,3 = [[3 | 10]].

Eine Zahl mit Komma heißt **Dezimalzahl**. Nach dem Komma kommen Zehntel, Hundertstel, Tausendstel:

~ 0,75 = [[75 | 100]] = [[3 | 4]]
~ 0,009 = [[9 | 1000]]

| Bruch | Dezimalzahl | Art |
| [[1 | 2]] | 0,5 | endlich |
| [[3 | 8]] | 0,375 | endlich |
| [[1 | 3]] | 0,[[.3]] | periodisch |
| [[1 | 6]] | 0,1[[.6]] | periodisch |

Der Punkt über der Ziffer heißt: Diese Ziffer wiederholt sich ohne Ende. Man nennt sie die **Periode**.

> **Bruch und Dezimalzahl**
> Zähler durch Nenner ergibt eine Dezimalzahl. Sie endet, oder sie ist periodisch.
> Umgekehrt lässt sich jede endliche und jede periodische Dezimalzahl als Bruch schreiben.

**Bei der Matura** wird genau das gefragt, meist mit fünf Aussagen, von denen zwei stimmen.""")

T('Mit Dezimalzahlen rechnen und runden', """**Wie viel ist 0,3 · 0,2?** Viele sagen 0,6.

[[Klick]]

~ 0,3 · 0,2 = [[3 | 10]] · [[2 | 10]]
~ = [[6 | 100]]
~ = 0,06

Zwei Zahlen mit je einer Stelle nach dem Komma ergeben zwei Stellen nach dem Komma.

| Rechnung | So geht es im Kopf |
| 3,45 · 10 = 34,5 | Komma eine Stelle nach rechts |
| 3,45 : 100 = 0,0345 | Komma zwei Stellen nach links |
| 6 : 0,5 = 12 | durch ein Halb heißt mal 2 |
| 1,2 + 0,35 = 1,55 | Komma unter Komma: 1,20 + 0,35 |

**Runde 2,348 auf zwei Nachkommastellen.**

[[Klick]]

Die nächste Ziffer entscheidet. Hier ist sie 8, also wird aufgerundet: 2,348 ≈ 2,35. Das Zeichen ≈ heißt „ungefähr gleich“.

> **Runden**
> Ist die nächste Ziffer 0, 1, 2, 3 oder 4, wird abgerundet. Ist sie 5, 6, 7, 8 oder 9, wird aufgerundet.
> Runde erst das Endergebnis, nicht die Zwischenergebnisse.

**Mit Technologie:** In GeoGebra (CAS) liefert die Eingabe 1/3 + 1/4 den Bruch [[7 | 12]], das Symbol ≈ zeigt die Dezimalzahl. Beim TI-Nspire CAS bekommst du mit enter den Bruch und mit ctrl und enter die Dezimalzahl.""")

A('Übung 3: Dezimalzahlen und Runden', ['m1-br3-um', 'm1-br3-rechnen', 'm1-br3-runden', 'm1-br3-zuord'])

T('Das Wichtigste auf einen Blick', """| Thema | Regel und Beispiel |
| Bruch | Zähler durch Nenner: [[3 | 4]] = 3 : 4 = 0,75 |
| Teil von | „von“ heißt mal: [[3 | 4]] · 2 400 = 1 800 |
| Kürzen | oben und unten durch dieselbe Zahl: [[12 | 18]] = [[2 | 3]] |
| plus und minus | gleicher Nenner: [[1 | 3]] + [[1 | 4]] = [[7 | 12]] |
| mal | oben mal oben, unten mal unten |
| durch | mal Kehrwert: 3 : [[1 | 4]] = 12 |
| Dezimalzahl | endlich (0,375) oder periodisch (0,[[.3]]) |

**Typische Fehler:** beim Addieren auch die Nenner addieren; beim Kürzen eine Zahl abziehen statt dividieren; 0,3 und [[1 | 3]] gleichsetzen; 0,3 · 0,2 = 0,6 rechnen; schon Zwischenergebnisse runden.""")

A('Selbsttest', ['m1-br-st-serie', 'm1-br-st-2aus5', 'm1-br-st-kehr', 'm1-br-st-lohn', 'm1-br-st-kurs'])
PFADE.append({'id': 'v-m1-bruch', 'm': 1, 'v': 1, 'neu': 'Neu: Teile des Lohns, Erweitern und Kürzen (Animation), Addieren (Animation), Multiplizieren und Dividieren mit Bildern, periodische Dezimalzahlen, Runden.',
              'titel': 'Brüche und Dezimalzahlen',
              'beschr': 'Zum Aufwärmen, ohne Vorwissen: was ein Bruch bedeutet, Kürzen und Erweitern, die vier Rechenarten mit Bildern, '
                        'endliche und periodische Dezimalzahlen, Runden (AG 1.1). Selbsttest mit Aufgaben im Maturaformat. Etwa 60 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# Aufgabenpakete (Hausübung) und Startcheck
# ---------------------------------------------------------------------------
_PK_LISTE = [
  ('ganz', 'Rechnen mit ganzen Zahlen',
   'Hausübung für etwa eine Woche: drei Serien zum Kopfrechnen, Lift im Bürohaus, Werte einsetzen, vier Typ-1-Aufgaben nach Art der Matura und eine Typ-2-Aufgabe (Gewinn und Verlust).',
   ['m1-pk-gz-strich', 'm1-pk-gz-punkt', 'm1-pk-gz-reihe', 'm1-pk-gz-lift', 'm1-pk-gz-einsetzen', 'm1-pk-gz-zuord', 'm1-pk-gz-2aus5', 'm1-pk-gz-differenz', 'm1-pk-gz-t2']),
  ('bruch', 'Brüche und Dezimalzahlen',
   'Hausübung für etwa eine Woche: Kürzen, vier Rechenarten und Dezimalzahlen in Serien, Kochen für Gäste, Arbeitszeit, zwei Typ-1-Aufgaben und zwei Typ-2-Aufgaben (Arbeitsweg, Tankanzeige).',
   ['m1-pk-br-kuerzen', 'm1-pk-br-strich', 'm1-pk-br-punkt', 'm1-pk-br-dezimal', 'm1-pk-br-kochen', 'm1-pk-br-stunden', 'm1-pk-br-zuord', 'm1-pk-br-2aus5', 'm1-pk-br-rest', 'm1-pk-br-tank']),
]
PAKETE.append({'id': 'pk-m1-start', 'm': 1, 'v': 1, 'neu': 'Neu: Startcheck für M1.', 'titel': 'Startcheck M1 (freiwillig)',
               'beschr': 'Zehn kurze Aufgaben aus dem ganzen Modul, etwa 15 Minuten, zum Einschätzen und nicht zum Benoten. Bei jeder Lösung steht, wo das Thema wiederholt wird. Vorwissen ist nicht nötig.',
               'aufgaben': ['m1-sc-ganz', 'm1-sc-reihe', 'm1-sc-bruch', 'm1-sc-dezimal', 'm1-sc-prozent', 'm1-sc-term', 'm1-sc-gleichung', 'm1-sc-text', 'm1-sc-rechteck', 'm1-sc-winkel']})
for _kurz, _titel, _zus, _ids in _PK_LISTE:
    PAKETE.append({'id': 'pk-m1-' + _kurz, 'm': 1, 'v': 1, 'neu': 'Neu: Hausübungspaket zum Lernpfad.', 'titel': 'Übung: ' + _titel,
                   'beschr': 'Passt zum Lernpfad „' + _titel + '“. ' + _zus, 'aufgaben': _ids})
