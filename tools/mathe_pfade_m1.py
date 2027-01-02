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
| + 100 € | [[+]] 60 € |
| − 85 € | [[+]] −25 € |

[[Klick]]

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

| Begriff | [[+]] Beispiel |
| natürliche Zahlen ℕ | 0, 1, 2, 3, … |
| ganze Zahlen ℤ | …, −2, −1, 0, 1, 2, … |
| Gegenzahl | Die Gegenzahl von 3 ist −3, die Gegenzahl von −8 ist 8. |
| Betrag | Abstand von der Null: Der Betrag von −8 ist 8. |

[[Klick]]

Für den Betrag gibt es ein kurzes Zeichen, zwei senkrechte Striche: |−8| = 8 und |3| = 3. Ein Betrag ist nie negativ.

**Ist −a immer eine negative Zahl?**

[[Klick]]

Nein. −a ist die Gegenzahl von a. Für a = −5 ist −a = 5, also positiv.""")

T('Addieren und Subtrahieren', """Plus und Minus sind Wege auf der Zahlengeraden. **In welche Richtung gehst du bei 3 − (−4)?**

[[Klick]]

[[Animation zgerade]]

Das Muster in der Tabelle zeigt, warum es nach rechts geht:

| Rechnung | [[+]] Ergebnis |
| 5 − 2 | 3 |
| 5 − 1 | 4 |
| 5 − 0 | 5 |
| 5 − (−1) | 6 |
| 5 − (−2) | 7 |

[[Klick]]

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

A('Übung 1: Addieren, Subtrahieren, Änderungen', ['m1-gz1-serie-k', 'm1-gz1-aenderung', 'm1-gz1-luecke'])

T('Multiplizieren und Dividieren', """Vier Monate lang werden dir je 15 € abgebucht: 4 · (−15) = −60. Das sind zusammen 60 € weniger. **Aber was ist (−4) · (−15)?**

[[Klick]]

Schau dir zuerst ein Muster mit kleineren Zahlen an:

| Rechnung | [[+]] Ergebnis |
| 2 · (−3) | −6 |
| 1 · (−3) | −3 |
| 0 · (−3) | 0 |
| (−1) · (−3) | 3 |
| (−2) · (−3) | 6 |

[[Klick]]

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

[[Klick]]

Nein! Die Hochzahl gilt nur für das, was direkt vor ihr steht. Mit Klammer wird die ganze Zahl −3 quadriert, ohne Klammer nur die 3. **Welche Vorzeichen haben diese Ergebnisse?**

| Rechnung | [[+]] Ergebnis |
| (−2)² | 4 |
| (−2)³ | −8 |
| (−2)⁴ | 16 |
| (−2)⁵ | −32 |

[[Klick]]

> **Negative Zahl mit Hochzahl**
> Gerade Hochzahl: Das Ergebnis ist positiv. Ungerade Hochzahl: Das Ergebnis ist negativ.
> Eine negative Zahl steht beim Potenzieren immer in Klammern.

**Mit Technologie:** Computer und Rechner rechnen genauso. Die Eingabe (-3)^2 liefert 9, die Eingabe -3^2 liefert −9. Vergisst du die Klammer, ist das Ergebnis falsch, obwohl der Rechner richtig rechnet.""")

A('Übung 2: Mal, durch, hoch', ['m1-gz2-serie-k', 'm1-gz2-hoch-k', 'm1-gz2-2aus5'])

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

A('Übung 3: Reihenfolge und Einsetzen', ['m1-gz3-serie-k', 'm1-gz3-richtig', 'm1-gz3-param-k'])

T('Das Wichtigste auf einen Blick', """| Thema | Regel und Beispiel |
| Vergleichen | Weiter links ist kleiner: −8 < −3 [[Skizze gz-sk-klein]] |
| Negative Zahl subtrahieren | 3 − (−4) = 3 + 4 = 7 [[Skizze gz-sk-minus]] |
| Änderung | neu minus alt: 3 − (−6) = 9 [[Skizze gz-sk-aend]] |
| mal und durch | gleiche Vorzeichen: positiv, verschiedene: negativ |
| Hochzahl | (−3)² = 9, aber −3² = −9 |
| Reihenfolge | Klammer, Hochzahl, mal und durch, plus und minus |
| Einsetzen | negative Zahlen in Klammern |

**Typische Fehler:** „minus und minus ist plus“ bei −2 − 3 verwenden (richtig ist −5); bei der Änderung alt minus neu rechnen; −3² und (−3)² verwechseln; bei 5 − 2 · 9 zuerst 5 − 2 rechnen; beim Einsetzen die Klammern vergessen.""")

A('Selbsttest', ['m1-gz-st-rechenop', 'm1-gz-st-wetter', 'm1-gz-st-quiz'])
PFADE.append({'id': 'v-m1-ganz', 'm': 1, 'v': 6, 'neu': 'Fassung 6: Der Hinweis zur Technologie gilt jetzt für alle Programme. Fassung 5: Weniger Aufgaben im Lernpfad: Jede Übung hat jetzt eine kleine Auswahl, der Selbsttest drei Aufgaben. Die übrigen Aufgaben stehen im Aufgabenpaket oder in der Aufgabenbank. Fassung 4: Manche Aufgaben sind jetzt leichter und haben konkrete Zahlen. Bei Änderungen wird jetzt auch die Rechnung angeschrieben, zum Beispiel 7 − (−4) = 11. Beim Präsentieren kommen die Ergebnisse in Tabellen Zeile für Zeile. Kleine Zahlengeraden in „Das Wichtigste“. Neu: Kontostand, Zahlengerade (Animation), Änderungen, Vorzeichenregeln, Hochzahlen, Reihenfolge, Einsetzen.',
              'titel': 'Rechnen mit ganzen Zahlen',
              'beschr': 'Zum Aufwärmen, ohne Vorwissen: negative Zahlen auf der Zahlengeraden, Änderungen berechnen, Vorzeichenregeln, Hochzahlen, '
                        'Reihenfolge beim Rechnen und Einsetzen in Formeln (AG 1.1). Selbsttest mit Aufgaben im Maturaformat. Etwa 40 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 2  Brüche und Dezimalzahlen (AG 1.1; Ausblick Wahrscheinlichkeiten, Runden)
#    Lohn 2 400 € als Einstieg, Balken (Animationen bruchbalken, bruchadd), Rechteck, Gläser.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Nora verdient 2 400 € im Monat. [[1 | 3]] davon geht für die Miete weg, [[1 | 4]] für Lebensmittel. **Wie viel Geld bleibt übrig?**

[[Klick]]

| Ausgabe | [[+]] Rechnung | [[++]] Betrag |
| Miete | 2 400 : 3 | 800 € |
| Lebensmittel | 2 400 : 4 | 600 € |
| übrig | 2 400 − 1 400 | 1 000 € |

[[Klick]]

**Welcher Teil des Lohns ist das zusammen: [[1 | 3]] + [[1 | 4]]?** Jemand rechnet oben plus oben, unten plus unten und bekommt [[2 | 7]]. Kann das stimmen?

[[Klick]]

Nein. [[2 | 7]] von 2 400 € sind nur rund 686 €. Das ist weniger als die Miete allein! Wie es richtig geht, siehst du in diesem Lernpfad.

**Wo kommt das bei der Matura vor?** Zahlen als Bruch oder Kommazahl haben eigene Aufgaben (Grundkompetenz AG 1.1). Dazu sind Wahrscheinlichkeiten oft Brüche, und fast jedes Ergebnis musst du sinnvoll runden.""")

T('Was ein Bruch bedeutet', """Drei Pizzen werden auf vier Personen gerecht aufgeteilt. **Wie viel bekommt jede Person?**

[[Bild br-pz-ganz]]

[[Klick]]

Jede Pizza wird in vier gleich große Stücke geschnitten. Ana, Ben, Cem und Dora bekommen von jeder Pizza ein Stück:

[[Bild br-pz-schnitt]]

[[Klick]]

Jede Person hat dann drei Stücke auf dem Teller:

[[Bild br-pz-teller]]

[[Klick]]

Jede Person bekommt drei Viertel einer Pizza. Ein Bruch ist also eine Division:

~ 3 : 4 = [[3 | 4]]
~ = 0,75

| Teil des Bruchs | [[+]] Bedeutung bei [[3 | 4]] |
| Zähler (oben) | 3 Teile werden genommen |
| Nenner (unten) | in 4 gleich große Teile wird geteilt |

[[Klick]]

Der Nenner ist nie 0, denn durch 0 kann man nicht dividieren.

**Berechne [[3 | 4]] von 2 400 €.**

[[Klick]]

Zuerst teilen, dann vervielfachen:

~ 2 400 : 4 = 600
~ 600 · 3 = 1 800

[[3 | 4]] **von** 2 400 € sind 1 800 €. Dieselbe Zahl bekommst du mit einer Multiplikation: [[3 | 4]] **·** 2 400.

**Wie multipliziert man einen Bruch mit einer Zahl?**

[[Klick]]

Die Zahl kommt zum Zähler, der Nenner bleibt gleich. Das Produkt im Zähler rechnest du nicht aus. Du dividierst zuerst 2 400 durch 4, genau wie oben:

~ [[3 | 4]] · 2 400 = [[3 · 2 400 | 4]]
~ = 3 · 600
~ = 1 800

So bleiben die Zahlen klein. Man sagt dazu: 2 400 wird gegen 4 **gekürzt**.

> **„von“ heißt „mal“**
> ~ [[a | b]] von G = [[a | b]] · G = [[a · G | b]]
> In Worten: Steht „von“ nach einem Bruch, dann multiplizierst du. Die Zahl kommt zum Zähler. Beispiel: [[2 | 3]] von 60 ist [[2 · 60 | 3]] = 2 · 20 = 40.""")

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
~ = [[2 | 3]]

**Berechne [[3 | 8]] · 40.**

[[Klick]]

Die 40 kommt zum Zähler. Kürze sie gleich gegen den Nenner 8, dann erst multiplizierst du:

~ [[3 | 8]] · 40 = [[3 · 40 | 8]]
~ = 3 · 5
~ = 15

> **Zuerst kürzen, dann multiplizieren**
> In Worten: Steht im Zähler ein Produkt, dann kürze, bevor du es ausrechnest. So bleiben die Zahlen klein.""")

A('Übung 1: Brüche verstehen', ['m1-br1-kuerzen', 'm1-br1-von', 'm1-br1-luecke'])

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

[[Klick]]

**Wie findest du immer einen gemeinsamen Nenner, zum Beispiel bei [[2 | 3]] + [[1 | 5]]?**

[[Klick]]

Multipliziere die beiden Nenner: 3 · 5 = 15. Jeder Bruch wird mit dem Nenner des anderen erweitert:

~ [[2 | 3]] + [[1 | 5]] = [[2 · 5 | 3 · 5]] + [[1 · 3 | 5 · 3]]
~ = [[10 + 3 | 15]]
~ = [[13 | 15]]

> **Verschiedene Nenner**
> ~ [[a | b]] + [[c | d]] = [[a · d + c · b | b · d]]
> ~ [[a | b]] − [[c | d]] = [[a · d − c · b | b · d]]
> In Worten: Multipliziere jeden Zähler mit dem Nenner des anderen Bruchs. Unten steht Nenner mal Nenner. (b und d sind nicht 0.)

Das klappt immer. Oft gibt es einen kleineren gemeinsamen Nenner, dann bleiben die Zahlen klein: Bei [[3 | 4]] und [[1 | 6]] genügt 12 statt 24.

[[Klick]]

**Berechne [[1 | 2]] − [[2 | 3]] und 2 + [[3 | 5]].**

[[Klick]]

~ [[1 | 2]] − [[2 | 3]] = [[3 | 6]] − [[4 | 6]] = −[[1 | 6]]
~ 2 + [[3 | 5]] = [[10 | 5]] + [[3 | 5]] = [[13 | 5]]

Eine ganze Zahl schreibst du zuerst als Bruch: 2 = [[10 | 5]].""")

T('Brüche multiplizieren', """Von einem Garten sind [[3 | 4]] Wiese. Auf [[2 | 3]] der Wiese wachsen Obstbäume. **Welcher Teil des ganzen Gartens ist das?**

[[Klick]]

Gesucht sind [[2 | 3]] **von** [[3 | 4]]. „Von“ heißt „mal“, also [[2 | 3]] **·** [[3 | 4]].

[[Bild br-mal]]

6 von 12 Feldern sind orange, also die Hälfte des Gartens. Ohne Bild rechnest du Zähler mal Zähler und Nenner mal Nenner:

~ [[2 | 3]] · [[3 | 4]] = [[2 · 3 | 3 · 4]]
~ = [[6 | 12]]
~ = [[1 | 2]]

**Geht das auch mit kleineren Zahlen?**

[[Klick]]

Ja, wenn du kürzt, bevor du multiplizierst. Die 3 steht im Zähler und im Nenner, sie fällt weg. Dann kürzt du noch 2 gegen 4:

~ [[2 · 3 | 3 · 4]] = [[2 | 4]]
~ = [[1 | 2]]

> **Multiplizieren**
> ~ [[a | b]] · [[c | d]] = [[a · c | b · d]]
> In Worten: Zähler mal Zähler, Nenner mal Nenner. Kürze, bevor du ausrechnest. Einen gemeinsamen Nenner brauchst du dafür nicht.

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
~ = [[15 | 8]]

**Stimmt das? „Mal macht größer, durch macht kleiner.“**

[[Klick]]

Nein, das ist ein weit verbreiteter Irrtum. Es kommt auf die zweite Zahl an:

| Rechnung | [[+]] Ergebnis | [[++]] verglichen mit 12 |
| 12 · 2 | 24 | größer |
| 12 · [[1 | 2]] | 6 | **kleiner** |
| 12 : 2 | 6 | kleiner |
| 12 : [[1 | 2]] | 24 | **größer** |

[[Klick]]

Bei positiven Zahlen gilt: Multiplizierst du mit einer Zahl **unter 1**, wird es kleiner. Dividierst du durch eine Zahl **unter 1**, wird es größer.""")

A('Übung 2: Mit Brüchen rechnen', ['m1-br2-strich-k', 'm1-br2-punkt-k', 'm1-br2-2aus5'])

T('Bruch und Dezimalzahl', """**Welche Zahl ist größer: 0,3 oder [[1 | 3]]?**

[[Klick]]

Dividiere Zähler durch Nenner: 1 : 3 = 0,3333… Die 3 kommt ohne Ende wieder. Also ist [[1 | 3]] ein bisschen größer als 0,3 = [[3 | 10]].

Eine Zahl mit Komma heißt **Dezimalzahl**. Nach dem Komma kommen Zehntel, Hundertstel, Tausendstel:

~ 0,75 = [[75 | 100]] = [[3 | 4]]
~ 0,009 = [[9 | 1000]]

| Bruch | [[+]] Dezimalzahl | [[++]] Art |
| [[1 | 2]] | 0,5 | endlich |
| [[3 | 8]] | 0,375 | endlich |
| [[1 | 3]] | 0,[[.3]] | periodisch |
| [[1 | 6]] | 0,1[[.6]] | periodisch |

[[Klick]]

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

| Rechnung | [[+]] Ergebnis | [[++]] im Kopf |
| 3,45 · 10 | 34,5 | Komma eine Stelle nach rechts |
| 3,45 : 100 | 0,0345 | Komma zwei Stellen nach links |
| 6 : 0,5 | 12 | durch ein Halb heißt mal 2 |
| 1,2 + 0,35 | 1,55 | Komma unter Komma |

[[Klick]]

**Runde 2,348 auf zwei Nachkommastellen.**

[[Klick]]

Die nächste Ziffer entscheidet. Hier ist sie 8, also wird aufgerundet: 2,348 ≈ 2,35. Das Zeichen ≈ heißt „ungefähr gleich“.

> **Runden**
> Ist die nächste Ziffer 0, 1, 2, 3 oder 4, wird abgerundet. Ist sie 5, 6, 7, 8 oder 9, wird aufgerundet.
> Runde erst das Endergebnis, nicht die Zwischenergebnisse.

**Mit Technologie:** Die Eingabe 1/3 + 1/4 liefert den Bruch [[7 | 12]].
• **GeoGebra (CAS):** Das Symbol ≈ zeigt die Dezimalzahl.
• **TI-Nspire CAS:** Mit enter kommt der Bruch, mit ctrl und enter die Dezimalzahl.
• **ClassPad II:** Unten in der Statusleiste stellst du von „Standard“ (Bruch) auf „Dezimal“ um.""")

A('Übung 3: Dezimalzahlen und Runden', ['m1-br3-um-k', 'm1-br3-rechnen-k', 'm1-br3-runden', 'm1-br3-zuord'])

T('Das Wichtigste auf einen Blick', """| Thema | Regel und Beispiel |
| Bruch | Zähler durch Nenner: [[3 | 4]] = 3 : 4 = 0,75 |
| **von** | **„von“ heißt „mal“**: [[3 | 4]] · 2 400 = [[3 · 2 400 | 4]] = 3 · 600 = 1 800 |
| Kürzen | oben und unten durch dieselbe Zahl: [[12 | 18]] = [[2 | 3]] |
| plus und minus | gleicher Nenner: [[1 | 3]] + [[1 | 4]] = [[7 | 12]] |
| verschiedene Nenner | [[a | b]] + [[c | d]] = [[a · d + c · b | b · d]] |
| mal | oben mal oben, unten mal unten, vorher kürzen |
| durch | mal Kehrwert: 3 : [[1 | 4]] = 12 |
| Dezimalzahl | endlich (0,375) oder periodisch (0,[[.3]]) |

**Typische Fehler:** glauben, dass „mal“ immer größer und „durch“ immer kleiner macht (12 · [[1 | 2]] = 6, aber 12 : [[1 | 2]] = 24); beim Addieren auch die Nenner addieren; beim Kürzen eine Zahl abziehen statt dividieren; 0,3 und [[1 | 3]] gleichsetzen; 0,3 · 0,2 = 0,6 rechnen; schon Zwischenergebnisse runden.""")

A('Selbsttest', ['m1-br-st-2aus5', 'm1-br-st-kehr', 'm1-br-st-lohn'])
PFADE.append({'id': 'v-m1-bruch', 'm': 1, 'v': 7, 'neu': 'Fassung 7: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 6: Weniger Aufgaben im Lernpfad: Jede Übung hat jetzt eine kleine Auswahl, der Selbsttest drei Aufgaben. Die übrigen Aufgaben stehen im Aufgabenpaket oder in der Aufgabenbank. Bei Bruch mal Zahl und Bruch mal Bruch wird jetzt zuerst gekürzt. Fassung 5: Bruch mal Zahl mit Rechenweg, dazu eine neue Aufgabe. Formel zum Addieren und Subtrahieren bei verschiedenen Nennern. Fassung 4: Selbsttest-Aufgabe „Von Zahlen zu Buchstaben“ in drei Schritten. Manche Aufgaben sind jetzt leichter und haben konkrete Zahlen. Brüche mit Bruchstrich eingeben, Bruchrechnungen mit Zwischenschritt. Neu: Bilder zum Aufteilen von Pizzen, Merkbox „von“ heißt „mal“. Beim Präsentieren kommen die Ergebnisse in Tabellen Zeile für Zeile. Neu: Teile des Lohns, Erweitern und Kürzen (Animation), Addieren (Animation), Multiplizieren und Dividieren mit Bildern, periodische Dezimalzahlen, Runden.',
              'titel': 'Brüche und Dezimalzahlen',
              'beschr': 'Zum Aufwärmen, ohne Vorwissen: was ein Bruch bedeutet, Kürzen und Erweitern, die vier Rechenarten mit Bildern, '
                        'endliche und periodische Dezimalzahlen, Runden (AG 1.1). Selbsttest mit Aufgaben im Maturaformat. Etwa 50 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 3  Zahlenmengen ℕ, ℤ, ℚ (AG 1.1, Matura-Kern; Ausblick irrationale Zahlen, ℝ kommt in M2)
#    Animationen zmengen (einordnen), zmmitte (immer eine Zahl dazwischen); Merkbox-Skizze mb-zm
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Drei Angaben, eine davon kann nicht stimmen. **Welche?**

| Angabe | Zahl |
| Personen im Kurs | 23,5 |
| Stockwerk der Tiefgarage | −2 |
| Kilogramm Äpfel | 1,5 |

[[Klick]]

Halbe Personen gibt es nicht. Beim Zählen, bei Stockwerken und beim Abwiegen braucht man verschiedene Arten von Zahlen. In der Mathematik fasst man sie zu **Zahlenmengen** zusammen.

**Ist [[8 | 4]] eine Zahl, mit der man Personen zählen kann?** Viele sagen: Nein, das ist ja ein Bruch.

[[Klick]]

Doch, denn 8 : 4 = 2. Es kommt auf den **Wert** an, nicht auf die Schreibweise.

**Wo kommt das bei der Matura vor?** Zahlenmengen sind eine eigene Grundkompetenz (AG 1.1). Meist stehen fünf Aussagen da, und zwei davon stimmen.""")

T('Von den natürlichen zu den ganzen Zahlen', """Zum Zählen reichen 0, 1, 2, 3 und so weiter. **Welche dieser Rechnungen hat wieder so ein Ergebnis: 5 + 7, 5 · 7, 5 − 7?**

[[Klick]]

~ 5 + 7 = 12
~ 5 · 7 = 35
~ 5 − 7 = −2

Beim Subtrahieren kommt man manchmal unter 0. Dafür braucht man die negativen Zahlen.

> **Zwei Zahlenmengen**
> ~ ℕ = {0, 1, 2, 3, …}
> ~ ℤ = {…, −2, −1, 0, 1, 2, …}
> ℕ sind die **natürlichen Zahlen**, ℤ sind die **ganzen Zahlen**.

In der geschwungenen Klammer stehen die Zahlen der Menge. Man nennt sie **Elemente**. Die Punkte heißen: Es geht so weiter.

| Zeichen | [[+]] Bedeutung |
| 3 ∈ ℕ | 3 ist ein Element von ℕ |
| −3 ∉ ℕ | −3 ist kein Element von ℕ |
| −3 ∈ ℤ | −3 ist ein Element von ℤ |""")

T('Von den ganzen zu den rationalen Zahlen', """**Drei Personen teilen sich 2 Pizzen. Gibt es dafür eine ganze Zahl?**

[[Klick]]

Nein, 2 : 3 = [[2 | 3]] liegt zwischen 0 und 1. Beim Dividieren braucht man also auch die Brüche.

> **Rationale Zahlen ℚ**
> Eine Zahl ist **rational**, wenn man sie als Bruch aus zwei ganzen Zahlen schreiben kann. Der Nenner darf nicht 0 sein.
> ~ [[a | b]] mit a ∈ ℤ, b ∈ ℤ, b ≠ 0

**Kurz erinnert:** Der Punkt über einer Ziffer heißt **periodisch**. Diese Ziffer wiederholt sich ohne Ende.

| Schreibweise | bedeutet |
| 0,[[.3]] | 0,3333… |
| 1,1[[.6]] | 1,1666… |

Man liest „null Komma drei periodisch“. Bei 1,1[[.6]] wiederholt sich nur die 6.

**Welche dieser Zahlen sind rational: 0,7, −1,25, 0,[[.3]] und 6?**

[[Klick]]

Alle vier, denn jede lässt sich als Bruch schreiben:

| Zahl | [[+]] als Bruch |
| 0,7 | [[7 | 10]] |
| −1,25 | −[[5 | 4]] |
| 0,[[.3]] | [[1 | 3]] |
| 6 | [[6 | 1]] |

[[Klick]]

Rational sind also alle ganzen Zahlen, alle endlichen und alle periodischen Dezimalzahlen. Das gilt auch umgekehrt: Dividierst du Zähler durch Nenner, kommt **immer** eine endliche oder eine periodische Dezimalzahl heraus.""")

A('Übung 1: Zahlen erkennen', ['m1-zm1-einordnen', 'm1-zm1-bruch-k', 'm1-zm1-zeichen'])

T('Eine Menge liegt in der anderen', """Jede natürliche Zahl ist auch eine ganze Zahl, und jede ganze Zahl ist auch rational. Die Mengen liegen also ineinander. **Wohin gehören 4, −3, 0,75, [[8 | 4]], −1,2, −6,0 und 1,1[[.6]]?**

[[Klick]]

[[Animation zmengen]]

> **Teilmengen**
> [[Bild mb-zm]]
> ~ ℕ ⊂ ℤ ⊂ ℚ
> In Worten: ℕ ist eine **Teilmenge** von ℤ. Jede Zahl aus ℕ liegt auch in ℤ. Und jede Zahl aus ℤ liegt auch in ℚ.
> Brüche als Dezimalzahl sind immer **endlich oder periodisch**: [[3 | 4]] = 0,75 und [[7 | 6]] = 1,1[[.6]].

**Gilt das auch umgekehrt? Ist jede ganze Zahl eine natürliche Zahl?**

[[Klick]]

Nein. Ein einziges **Gegenbeispiel** genügt: −5 ist ganz, aber nicht natürlich.

**Bei der Matura** steht manchmal ⊆ statt ⊂. Das heißt „Teilmenge oder gleich“. Mit einem kleinen Plus sind nur die positiven Zahlen gemeint: ℤ⁺ = {1, 2, 3, …}. Die 0 gehört da nicht dazu.""")

T('Wie dicht liegen die Zahlen?', """Zwischen 3 und 4 liegt keine ganze Zahl. **Und welche rationale Zahl liegt zwischen 0,3 und 0,4?**

[[Klick]]

[[Animation zmmitte]]

Die Mitte ist immer eine Möglichkeit. So findest du auch zwischen zwei Brüchen einen dritten:

~ [[1 | 4]] + [[1 | 2]] = [[3 | 4]]
~ [[3 | 4]] : 2 = [[3 | 8]]

[[3 | 8]] liegt genau in der Mitte zwischen [[1 | 4]] und [[1 | 2]].

> **Mitte zweier Zahlen**
> ~ [[a + b | 2]]
> In Worten: beide Zahlen addieren, dann durch 2 dividieren.
> Zwischen zwei verschiedenen rationalen Zahlen liegen immer unendlich viele weitere.""")

A('Übung 2: Mengen und Zahlengerade', ['m1-zm2-aussagen', 'm1-zm2-mitte-k', 'm1-zm2-anzahl'])

T('Kommt immer eine ganze Zahl heraus?', """Bei der Matura wird oft mit Buchstaben gefragt: **a und b sind natürliche Zahlen, beide nicht 0. Welche Ergebnisse sind sicher wieder natürlich?**

| Rechnung | [[+]] Beispiel | [[++]] immer natürlich? |
| a + b | 2 + 5 = 7 | ja |
| a · b | 2 · 5 = 10 | ja |
| a − b | 2 − 5 = −3 | nein |
| a : b | 2 : 5 = 0,4 | nein |

[[Klick]]

So gehst du vor:

| Antwort | [[+]] Was du brauchst |
| nein | ein Gegenbeispiel genügt |
| ja | ein Grund, der für alle Zahlen gilt |

[[Klick]]

Dass 6 : 2 = 3 natürlich ist, ändert nichts am Nein. Gefragt ist, ob es **immer** klappt.

> **In welcher Menge bleibt das Ergebnis?**
> In ℕ kannst du immer addieren und multiplizieren.
> In ℤ kannst du außerdem immer subtrahieren.
> In ℚ kannst du außerdem immer dividieren, nur nicht durch 0.""")

T('Zahlen, die kein Bruch sind', """Zwei Quadrate mit 1 m Seitenlänge werden zerschnitten und zu einem großen Quadrat zusammengelegt. **Wie lang ist die Seite s?**

[[Bild zm-wurzel2]]

[[Klick]]

Das große Quadrat hat 2 m² Fläche. Gesucht ist also eine Zahl s mit s · s = 2. Probieren wir:

| s | [[+]] s · s |
| 1,4 | 1,96 |
| 1,5 | 2,25 |
| 1,41 | 1,9881 |
| 1,42 | 2,0164 |

[[Klick]]

Die Zahl liegt zwischen 1,41 und 1,42. Man nennt sie **Wurzel aus 2** und schreibt √2. Ihre Dezimalzahl ist 1,41421… Sie endet nie und wird nie periodisch.

> **Irrationale Zahlen**
> Manche Zahlen auf der Zahlengeraden lassen sich nicht als Bruch zweier ganzer Zahlen schreiben. Sie heißen **irrational**.
> Beispiele: √2, √3 und die Kreiszahl π = 3,14159…

**Ist √9 auch irrational?**

[[Klick]]

Nein, denn 3 · 3 = 9. Also ist √9 = 3 eine natürliche Zahl. Auch hier zählt der Wert und nicht die Schreibweise.

Mehr über Wurzeln und über die Menge aller Zahlen auf der Zahlengeraden erfährst du später.""")

A('Übung 3: Immer, manchmal, nie', ['m1-zm3-immer', 'm1-zm3-rational', 'm1-zm3-produkt'])

T('Das Wichtigste auf einen Blick', """| Menge | Zahlen |
| ℕ natürliche Zahlen | 0, 1, 2, 3, … |
| ℤ ganze Zahlen | …, −2, −1, 0, 1, 2, … |
| ℚ rationale Zahlen | alle Brüche: [[3 | 4]], −1,25, 0,[[.3]], 6. Als Dezimalzahl sind sie immer **endlich oder periodisch**. |
| irrational | kein Bruch: √2, √3, π. Die Dezimalzahl hört nie auf und hat **keine Periode**. |

| Zeichen | Bedeutung |
| ∈ und ∉ | ist Element, ist kein Element |
| ℕ ⊂ ℤ ⊂ ℚ | jede Menge liegt in der nächsten |

**So prüfst du eine Zahl:** zuerst ausrechnen oder kürzen, dann von innen nach außen fragen: natürlich? ganz? als Bruch schreibbar?

**Typische Fehler:** [[8 | 4]] wegen des Bruchstrichs nicht für natürlich halten; 0 vergessen (0 ∈ ℕ); glauben, dass 3 nicht rational ist; periodische Zahlen für irrational halten; aus einem passenden Beispiel „immer“ schließen.""")

A('Selbsttest', ['m1-zm-st-aussagen', 'm1-zm-st-bus', 'm1-zm-st-periode'])
PFADE.append({'id': 'v-m1-mengen', 'm': 1, 'v': 6, 'neu': 'Fassung 6: Weniger Aufgaben im Lernpfad: Jede Übung hat jetzt eine kleine Auswahl, der Selbsttest drei Aufgaben. Die übrigen Aufgaben stehen im Aufgabenpaket oder in der Aufgabenbank. Fassung 5: Kleine Verbesserungen in den Texten.',
              'titel': 'Zahlenmengen',
              'beschr': 'Natürliche, ganze und rationale Zahlen, die Zeichen ∈ und ⊂, Zahlen zwischen zwei Brüchen, Aussagen mit „immer“ prüfen, '
                        'Ausblick auf irrationale Zahlen (AG 1.1). Selbsttest mit Aufgaben im Maturaformat. Etwa 45 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 4  Prozentrechnen (AG 2.1; Basis für AN 1.1 und FA 5)
#    Animationen przfeld (Hunderterfeld), przfaktor (Änderungsfaktor); Merkbox-Skizzen mb-prz, mb-fakt
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Eine Jacke kostet 80 €. Im Abverkauf wird sie um 20 % billiger. Danach wird der neue Preis wieder um 20 % erhöht. **Kostet die Jacke jetzt wieder 80 €?**

[[Klick]]

Nein, sie kostet nur 76,80 €. Die ersten 20 % werden von 80 € berechnet, die zweiten 20 % vom kleineren Preis.

**Prozent heißt also immer: Prozent wovon?** Mit dieser Frage kommst du durch den ganzen Lernpfad.

**Wo kommt das bei der Matura vor?** Prozente stecken in Aufgaben zu Preisen, Statistiken und Wahrscheinlichkeiten. Für Wachstum und Abnahme brauchst du die Faktoren aus diesem Lernpfad.""")

T('Was Prozent bedeutet', """„Prozent“ kommt vom lateinischen „pro centum“, das heißt „von hundert“. **Wie viel sind 15 % von 400 €?**

[[Klick]]

[[Animation przfeld]]

~ 1 % von 400 € = 400 € : 100 = 4 €
~ 15 % von 400 € = 15 · 4 € = 60 €

> **Prozent**
> 1 % ist ein Hundertstel.
> ~ p % = [[p | 100]]

Diese Anteile solltest du auswendig kennen:

| Prozent | [[+]] Bruch | [[++]] Dezimalzahl |
| 1 % | [[1 | 100]] | 0,01 |
| 10 % | [[1 | 10]] | 0,1 |
| 20 % | [[1 | 5]] | 0,2 |
| 25 % | [[1 | 4]] | 0,25 |
| 50 % | [[1 | 2]] | 0,5 |
| 75 % | [[3 | 4]] | 0,75 |

[[Klick]]

Selten kommt **Promille** vor: 1 ‰ = [[1 | 1000]] = 0,001.""")

T('Anteil, Prozentwert, Grundwert', """**Wie viel sind 30 % von 60 €?**

[[Klick]]

**„Von“ heißt „mal“**, wie bei den Brüchen:

~ 0,3 · 60 € = 18 €

> **Drei Begriffe**
> [[Bild mb-prz]]
> ~ W = [[p | 100]] · G
> In Worten: Der **Grundwert** G ist das Ganze, also 100 %. Der **Prozentwert** W ist der Teil davon. Der **Prozentsatz** p % sagt, wie groß der Teil ist.

**18 von 24 Personen im Kurs sind berufstätig. Wie viel Prozent sind das?**

[[Klick]]

Teil durch Ganzes:

~ [[18 | 24]] = [[3 | 4]] = 0,75
~ = 75 %""")

T('Vom Teil zum Ganzen', """Eine Versicherung ersetzt 45 % einer Reparatur, das sind 90 €. **Was hat die ganze Reparatur gekostet?**

[[Bild prz-grund]]

[[Klick]]

Geh über 1 %:

| Anteil | Betrag |
| 45 % | 90 € |
| 1 % | [[+]] 90 € : 45 = 2 € |
| 100 % | [[+]] 100 · 2 € = 200 € |

[[Klick]]

Schneller geht es in einem Schritt. Vom Ganzen zum Teil rechnest du **mal** 0,45. Zurück zum Ganzen rechnest du also **durch** 0,45:

[[Bild prz-pfeil]]

~ 90 € : 0,45 = 200 €

> **Hin und zurück**
> ~ W = G · [[p | 100]]
> ~ G = W : [[p | 100]]""")

A('Übung 1: Teil, Ganzes, Prozentsatz', ['m1-pr1-um-k', 'm1-pr1-rechnung', 'm1-pr1-gesucht', 'm1-pr1-text'])

T('Teurer und billiger mit einem Faktor', """Zurück zur Jacke für 80 €: **Berechne den Preis nach 20 % Rabatt in einem einzigen Schritt.**

[[Klick]]

Nach dem Rabatt zahlst du noch 80 % des alten Preises:

~ 80 € · 0,8 = 64 €

[[Animation przfaktor]]

> **Änderungsfaktor**
> ~ um p % mehr: Faktor 1 + [[p | 100]]
> ~ um p % weniger: Faktor 1 − [[p | 100]]
> In Worten: Der alte Wert ist 100 % = 1. Du zählst die Änderung dazu oder ziehst sie ab.

| Änderung | [[+]] Faktor |
| + 20 % | 1,2 |
| + 3 % | 1,03 |
| − 15 % | 0,85 |
| − 2,5 % | 0,975 |
| + 100 % | 2 |

[[Klick]]

Achte auf ein kleines Wort: „sinkt **um** 30 %“ heißt Faktor 0,7. „Sinkt **auf** 30 %“ heißt Faktor 0,3.""")

T('Zurück zum alten Preis', """Ein Rad kostet nach 10 % Rabatt noch 720 €. **Wie viel hat es vorher gekostet?** Jemand rechnet 720 + 72 = 792 €. Stimmt das?

[[Klick]]

Die Probe zeigt: 792 € · 0,9 = 712,80 €. Das stimmt also nicht. Die 10 % wurden vom **alten** Preis abgezogen, nicht vom neuen. Vom neuen Preis kommst du mit einer Division zurück:

~ alt · 0,9 = 720 €
~ alt = 720 € : 0,9
~ alt = 800 €

> **Vor und zurück**
> [[Bild mb-fakt]]
> ~ neu = alt · Faktor
> ~ alt = neu : Faktor

**Eine Rechnung beträgt 240 € inklusive 20 % Umsatzsteuer. Wie hoch ist der Betrag ohne Steuer?**

[[Klick]]

240 € sind 120 % des Betrags ohne Steuer: 240 € : 1,2 = 200 €. Die Steuer beträgt 40 €.""")

A('Übung 2: Faktoren', ['m1-pr2-faktor-k', 'm1-pr2-preis', 'm1-pr2-luecke', 'm1-pr2-zurueck-k'])

T('Mehrere Änderungen hintereinander', """**Um wie viel Prozent ist die Jacke nach − 20 % und + 20 % insgesamt billiger?**

[[Klick]]

[[Bild prz-kette]]

~ 0,8 · 1,2 = 0,96

Faktor 0,96 heißt: Es bleiben 96 %. Die Jacke ist um 4 % billiger als am Anfang.

> **Mehrere Änderungen**
> Multipliziere die Faktoren. Die Reihenfolge ist egal.
> Die Prozentsätze darfst du nicht einfach addieren.

**Eine Miete steigt zweimal hintereinander um 10 %. Um wie viel Prozent steigt sie insgesamt?**

[[Klick]]

1,1 · 1,1 = 1,21, also um 21 % und nicht um 20 %. Beim zweiten Mal werden die 10 % schon von der höheren Miete berechnet.""")

T('Absolute und relative Änderung', """Eine Miete steigt von 800 € auf 880 €. **Um wie viel Euro steigt sie? Um wie viel Prozent?**

[[Klick]]

| Änderung | [[+]] Rechnung | [[++]] Ergebnis |
| absolut | 880 − 800 | 80 € |
| relativ | [[80 | 800]] = 0,1 | 10 % |

[[Klick]]

> **Zwei Arten von Änderung**
> ~ absolut: neu − alt
> ~ relativ: [[neu − alt | alt]]
> In Worten: Die absolute Änderung hat eine Einheit, zum Beispiel Euro. Die relative Änderung vergleicht mit dem **alten** Wert und wird oft in Prozent angegeben.

**Und wenn die Miete von 880 € wieder auf 800 € sinkt?**

[[Klick]]

~ [[800 − 880 | 880]] = [[−80 | 880]]
~ ≈ −0,091

Sie sinkt um rund 9,1 %. Der Unterschied sind wieder 80 €, aber der alte Wert ist jetzt größer.

**Vorsicht bei Prozentpunkten:** Der Anteil der Radfahrenden steigt von 20 % auf 25 %. Das sind 5 **Prozentpunkte** mehr, aber [[5 | 20]] = 0,25, also 25 **Prozent** mehr.

**Bei der Matura** gehören die absolute und die relative Änderung zu einer eigenen Grundkompetenz (AN 1.1).""")

A('Übung 3: Änderungen', ['m1-pr3-relativ', 'm1-pr3-kette', 'm1-pr3-punkte', 'm1-pr3-param'])

T('Das Wichtigste auf einen Blick', """| Frage | Rechnung |
| 30 % von 60 | 0,3 · 60 = 18 |
| 18 von 24 in Prozent | 18 : 24 = 0,75 = 75 % |
| 45 % sind 90, ganz? | 90 : 0,45 = 200 |
| 80 um 20 % weniger | 80 · 0,8 = 64 |
| 80 um 20 % mehr | 80 · 1,2 = 96 |
| zurück zum alten Wert | neu : Faktor |
| mehrere Änderungen | Faktoren multiplizieren |
| relative Änderung | (neu − alt) : alt |

**Typische Fehler:** den falschen Grundwert nehmen; beim Zurückrechnen die Prozente wieder dazuzählen statt durch den Faktor dividieren; Prozentsätze addieren; „um“ und „auf“ verwechseln; + 3 % als Faktor 1,3 schreiben (richtig ist 1,03).

**Mit Technologie:** Tippe Faktoren als Dezimalzahl ein, zum Beispiel 80 · 0,8 · 1,2. Dann brauchst du keine Prozenttaste.""")

A('Selbsttest', ['m1-pr-st-2aus5', 'm1-pr-st-gehalt', 'm1-pr-st-aktion'])
PFADE.append({'id': 'v-m1-prozent', 'm': 1, 'v': 7, 'neu': 'Fassung 7: „Vom Teil zum Ganzen“ endet mit der Merkbox, die Tabelle danach hat dasselbe noch einmal gezeigt. Fassung 6: Weniger Aufgaben im Lernpfad: Jede Übung hat jetzt eine kleine Auswahl, der Selbsttest drei Aufgaben. Die übrigen Aufgaben stehen im Aufgabenpaket oder in der Aufgabenbank. Fassung 5: Kleine Verbesserungen in den Texten.',
              'titel': 'Prozentrechnen',
              'beschr': 'Teil, Ganzes und Prozentsatz, Änderungsfaktor statt „+ 20 %“, zurück zum alten Preis, mehrere Änderungen hintereinander, '
                        'absolute und relative Änderung (AG 2.1, Vorbereitung auf AN 1.1 und FA 5). Selbsttest mit Aufgaben im Maturaformat. Etwa 50 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 5  Terme (AG 1.2, AG 2.1, Matura-Kern)
#    Merkbox-Skizze mb-klam. Animation termwert am 28.12. auf Wunsch von Johannes entfernt. Herausheben und binomische Formeln kommen in M2, Lernpfad 5.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein Fitnessstudio verlangt einmal 30 € für die Anmeldung und dann 25 € pro Monat. **Wie viel zahlst du insgesamt für 4 Monate, für 10 Monate und für x Monate?**

[[Klick]]

| Monate | [[+]] Rechnung | [[++]] Kosten |
| 4 | 30 + 25 · 4 | 130 € |
| 10 | 30 + 25 · 10 | 280 € |
| x | 30 + 25 · x | je nach x |

[[Klick]]

Die letzte Zeile gilt für jede Zahl von Monaten. Jemand rechnet weiter: 30 + 25 · x = 55 · x. **Stimmt das?**

[[Klick]]

Nein. Für 4 Monate wären das 55 · 4 = 220 €, richtig sind 130 €. Die 30 € zahlst du nur einmal und nicht jeden Monat. Was man zusammenfassen darf und was nicht, lernst du hier.

**Wo kommt das bei der Matura vor?** Terme aufstellen, umformen und deuten gehört zu zwei Grundkompetenzen (AG 1.2 und AG 2.1). Fast jede Aufgabe mit einer Formel baut darauf auf.""")

T('Variable und Term', """Das x von vorhin steht für eine Zahl, die noch nicht feststeht. So ein Buchstabe heißt **Variable**.

> **Term**
> Ein Term ist ein sinnvoller Rechenausdruck aus Zahlen, Variablen und Rechenzeichen.
> Setzt du für die Variablen Zahlen ein, bekommst du den **Wert** des Terms.

**Was davon ist ein Term?**

| Ausdruck | [[+]] Term? |
| 3 · x + 5 | ja |
| 7 | ja, auch eine einzelne Zahl |
| 5 + · x | nein, das ergibt keinen Sinn |
| x + 2 = 9 | nein, das ist eine Gleichung |

[[Klick]]

Den Malpunkt vor einer Variablen oder einer Klammer lässt man oft weg:

| kurz | [[+]] heißt |
| 25x | 25 · x |
| x | 1 · x |
| −x | (−1) · x |
| ab | a · b |
| x² | x · x |

[[Klick]]

**Berechne den Wert von 2x² − x für x = −3.**

[[Klick]]

~ 2 · (−3)² − (−3) = 2 · 9 + 3
~ = 21

Zwischen 2 und x² steht ein unsichtbarer Malpunkt. Die negative Zahl kommt in Klammern.""")

T('Vom Text zum Term', """Ein Heft kostet h Euro, ein Buch kostet b Euro. **Wie viel kosten 5 Hefte und 2 Bücher zusammen?**

[[Klick]]

~ 5 · h + 2 · b

Wichtig ist, wofür der Buchstabe steht: h ist der **Preis** eines Hefts in Euro und nicht das Wort „Heft“. Eine Variable steht immer für eine Zahl.

**Schreib als Term. Die gesuchte Zahl heißt x.**

| Text | [[+]] Term |
| um 5 mehr als x | x + 5 |
| um 5 weniger als x | x − 5 |
| das Dreifache von x | 3x |
| die Hälfte von x | [[x | 2]] |
| um 20 % mehr als x | 1,2x |
| das Doppelte von x, vermehrt um 3 | 2x + 3 |
| das Doppelte der Summe aus x und 3 | 2 · (x + 3) |

[[Klick]]

Bei den letzten beiden Zeilen macht die Klammer den Unterschied. Für x = 10 kommt einmal 23 heraus und einmal 26.

> **So stellst du einen Term auf**
> | Schritt | Was? |
> | 1 | Schreib auf, wofür die Variable steht, mit Einheit. |
> | 2 | Rechne zuerst mit einer echten Zahl. |
> | 3 | Ersetze diese Zahl durch die Variable. |""")

T('Terme deuten', """Bei einem Konzert kaufen E Erwachsene und K Kinder Karten. Erwachsene zahlen p Euro, Kinder die Hälfte. **Was bedeuten diese Terme?**

| Term | [[+]] Bedeutung |
| E + K | Zahl der Karten insgesamt |
| E · p | Einnahmen von den Erwachsenen in Euro |
| K · [[p | 2]] | Einnahmen von den Kindern in Euro |
| E · p + K · [[p | 2]] | Einnahmen insgesamt in Euro |

[[Klick]]

Lies zuerst, wofür jeder Buchstabe steht. Dann prüfst du die Einheit: Personen mal Euro pro Person ergibt Euro.

**Was wäre dann E + p?**

[[Klick]]

Das kann man rechnen, es ergibt aber keinen Sinn: Personen und Euro darf man nicht zusammenzählen.

**Bei der Matura** musst du solche Terme aufstellen oder in Worten erklären. Dort sind oft auch Angaben dabei, die du nicht brauchst.""")

A('Übung 1: Terme aufstellen und deuten', ['m1-te1-text-k', 'm1-te1-taxi', 'm1-te1-hotel'])

T('Zwei Terme, derselbe Wert?', """**Ist 3x + 2 dasselbe wie 5x?** Jemand macht die Probe mit x = 1 und bekommt beide Male 5.

[[Klick]]

| x | [[+]] 3x + 2 | [[+]] 5x |
| 1 | 3 · 1 + 2 = 5 | 5 · 1 = 5 |
| 2 | 3 · 2 + 2 = 8 | 5 · 2 = 10 |

Für x = 1 ist der Wert zufällig gleich, für x = 2 nicht mehr. Die beiden Terme sind also **nicht** gleichwertig.

> **Äquivalente Terme**
> Zwei Terme heißen **äquivalent** (gleichwertig), wenn sie für jede Zahl, die man einsetzt, denselben Wert haben.
> Eine einzige Zahl mit verschiedenen Werten genügt als Gegenbeispiel.

**Reicht eine Probe mit x = 1 als Beweis, dass zwei Terme äquivalent sind?**

[[Klick]]

Nein. Eine Probe kann nur zeigen, dass etwas falsch ist. Nimm dafür besser eine Zahl wie 2 oder 10, nicht 0 oder 1. Sicher bist du erst durch Umformen.""")

T('Zusammenfassen', """Drei Pakete wiegen je x Kilogramm, dazu kommen zwei weitere gleiche Pakete. **Wie schwer sind alle zusammen?**

[[Klick]]

~ 3x + 2x = 5x

Das geht, weil beide Teile Vielfache derselben Variablen sind. Man nennt sie **gleichartig**.

> **Gleichartige Teile zusammenfassen**
> ~ a · x + b · x = (a + b) · x
> In Worten: Zähl die Zahlen vor x zusammen, das x bleibt. x, x² und Zahlen ohne x sind verschiedene Arten.

**Fasse 7x − 4 − 2x + 9 zusammen.**

[[Klick]]

Das Rechenzeichen vor einem Teil gehört zu diesem Teil und wandert mit:

~ 7x − 4 − 2x + 9 = 7x − 2x − 4 + 9
~ = 5x + 5

**Was lässt sich hier zusammenfassen?**

| Term | [[+]] zusammengefasst |
| 6x − x | 5x |
| 4x + 3 | geht nicht |
| x + x² | geht nicht |
| 2a + 3b + a | 3a + 3b |
| x · x | x² |
| x + x | 2x |

[[Klick]]

Verwechsle die letzten beiden nicht: Für x = 5 ist x · x = 25, aber x + x = 10.""")

A('Übung 2: Vergleichen und zusammenfassen', ['m1-te2-serie-k', 'm1-te2-probe', 'm1-te2-2aus5'])

T('Klammern ausmultiplizieren', """Drei Personen kaufen je eine Karte um x Euro und ein Getränk um 4 Euro. **Schreib die Kosten auf zwei Arten.**

[[Klick]]

[[Bild term-klam]]

Entweder du rechnest zuerst pro Person oder du rechnest Karten und Getränke getrennt:

~ 3 · (x + 4) = 3 · x + 3 · 4
~ = 3x + 12

> **Ausmultiplizieren**
> [[Bild mb-klam]]
> ~ a · (b + c) = a · b + a · c
> ~ a · (b − c) = a · b − a · c
> In Worten: Die Zahl vor der Klammer wird mit **jedem** Teil in der Klammer multipliziert.

**Multipliziere −2 · (3x − 5) aus.**

[[Klick]]

~ −2 · (3x − 5) = (−2) · 3x − (−2) · 5
~ = −6x + 10

Der häufigste Fehler ist, nur den ersten Teil zu multiplizieren: 3 · (x + 4) ist nicht 3x + 4.""")

T('Ein Minus vor der Klammer', """Du zahlst mit einem 50-€-Schein. Die Ware kostet x Euro, dazu kommen 5 € Lieferung. **Wie viel bekommst du zurück?**

[[Klick]]

Beides wird abgezogen, die Ware und die Lieferung:

~ 50 − (x + 5) = 50 − x − 5
~ = 45 − x

Beim nächsten Mal holst du die Ware selbst ab, die Lieferung fällt also weg. Außerdem hast du einen Gutschein über 5 € und zahlst nur x − 5 Euro. **Wie viel bekommst du jetzt auf 50 € zurück?**

[[Klick]]

~ 50 − (x − 5) = 50 − x + 5
~ = 55 − x

Ziehst du den vollen Preis x ab, hast du um 5 € zu viel abgezogen. Darum kommen sie wieder dazu.

> **Minus vor der Klammer**
> ~ a − (b + c) = a − b − c
> ~ a − (b − c) = a − b + c
> In Worten: Lässt du die Klammer weg, dreht sich in der Klammer jedes Rechenzeichen um. Steht ein Plus vor der Klammer, bleibt alles gleich.

**Vereinfache 5x − 2 · (x − 3).**

[[Klick]]

~ 5x − 2 · (x − 3) = 5x − (2x − 6)
~ = 5x − 2x + 6
~ = 3x + 6

**Mit Technologie** kannst du dein Ergebnis kontrollieren:
• **GeoGebra (CAS):** Vereinfache(5x - 2(x - 3))
• **TI-Nspire CAS:** expand(5x-2(x-3))
• **ClassPad II:** simplify(5x-2(x-3))""")

A('Übung 3: Klammern auflösen', ['m1-te3-serie-k', 'm1-te3-umfang', 'm1-te3-param'])

T('Das Wichtigste auf einen Blick', """| Thema | Regel und Beispiel |
| Variable | steht für eine Zahl, zum Beispiel für den Preis in Euro |
| Term | Rechenausdruck ohne Gleichheitszeichen |
| äquivalent | für jede Zahl derselbe Wert |
| plus und minus | nur Gleichartiges zusammenfassen: 7x + 5 − 2x = 5x + 5 |
| mal Klammer | jeden Teil: 3 · (x + 4) = 3x + 12 |
| minus Klammer | Zeichen umdrehen: 9 − (x − 5) = 9 − x + 5 |
| einsetzen | negative Zahlen in Klammern |

**Typische Fehler:** 3x + 2 zu 5x zusammenfassen; x · x und x + x verwechseln; nur den ersten Teil der Klammer multiplizieren; bei einem Minus vor der Klammer das zweite Zeichen nicht umdrehen; „um 5 weniger als x“ als 5 − x schreiben.

**So prüfst du dich selbst:** Setz in den alten und in den neuen Term dieselbe Zahl ein, zum Beispiel x = 10. Kommt Verschiedenes heraus, steckt ein Fehler drin.""")

A('Selbsttest', ['m1-te-st-luecke', 'm1-te-st-strom', 'm1-te-st-raten'])
PFADE.append({'id': 'v-m1-terme', 'm': 1, 'v': 4, 'neu': 'Fassung 4: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 3: Weniger Aufgaben im Lernpfad: Jede Übung hat jetzt eine kleine Auswahl, der Selbsttest drei Aufgaben. Die übrigen Aufgaben stehen im Aufgabenpaket oder in der Aufgabenbank. Fassung 2: Die Probe mit zwei Zahlen steht jetzt in einer kleinen Tabelle, die Animation mit den Streifen ist weg. Das Beispiel mit dem Gutschein ist klarer formuliert.',
              'titel': 'Terme aufstellen und vereinfachen',
              'beschr': 'Variable als Platzhalter, vom Text zum Term und zurück, gleichwertige Terme, zusammenfassen, Klammern auflösen '
                        '(AG 1.2, AG 2.1). Selbsttest mit Aufgaben im Maturaformat. Etwa 50 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 6  Lineare Gleichungen lösen (AG 1.2, AG 2.2, Matura-Kern)
#    Animation waage (beide Seiten gleich verändern), Merkbox-Skizze mb-waage. Textaufgaben (Gleichung aufstellen, Lösung deuten) kommen in Lernpfad 7.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Zwei Handytarife: Tarif A kostet 8 € im Monat und dazu 3 € pro Gigabyte (GB). Tarif B kostet 2 € im Monat und dazu 5 € pro GB. **Bei wie vielen GB kosten beide gleich viel?**

[[Klick]]

Du kannst es ausprobieren:

| GB | [[+]] Tarif A | [[+]] Tarif B |
| 0 | 8 € | 2 € |
| 1 | 11 € | 7 € |
| 2 | 14 € | 12 € |
| 3 | 17 € | 17 € |

[[Klick]]

Bei 3 GB sind beide gleich teuer. Hier hat das Probieren geklappt. **Was machst du aber, wenn die Lösung 3,75 ist?**

[[Klick]]

Dafür schreibt man eine Gleichung an: Links stehen die Kosten von A, rechts die Kosten von B.

~ 8 + 3x = 2 + 5x

Die Zahlen findest du in der Tabelle wieder: In der Zeile für 0 GB stehen 8 und 2. Mit jedem GB kommen bei A 3 € dazu, bei B 5 €.

In diesem Lernpfad lernst du, wie man so eine Gleichung Schritt für Schritt löst, ganz ohne Raten.

**Wo kommt das bei der Matura vor?** Lineare Gleichungen sind eine eigene Grundkompetenz (AG 2.2). Du brauchst sie außerdem bei Funktionen, Formeln und Wahrscheinlichkeiten.""")

T('Gleichung, Lösung und Probe', """> **Gleichung und Lösung**
> Eine Gleichung besteht aus zwei Termen mit einem Gleichheitszeichen dazwischen.
> Eine Zahl ist eine **Lösung**, wenn beim Einsetzen links und rechts derselbe Wert herauskommt.

**Ist x = 4 eine Lösung von 3x − 5 = 7? Und x = 2?**

[[Klick]]

| x | [[+]] links: 3x − 5 | [[++]] rechts | [[++]] Lösung? |
| 4 | 3 · 4 − 5 = 7 | 7 | ja |
| 2 | 3 · 2 − 5 = 1 | 7 | nein |

[[Klick]]

Dieses Einsetzen heißt **Probe**. Damit kannst du jede Gleichung selbst kontrollieren, auch bei einer Schularbeit.

Alle Lösungen zusammen bilden die **Lösungsmenge**. Man schreibt sie in geschwungene Klammern: L = {4}.""")

T('Die Waage', """Auf einer Waage liegen links 2 gleich schwere Pakete und 3 Gewichte zu je 1 kg. Rechts liegen 9 solche Gewichte. Die Waage ist im Gleichgewicht. **Wie schwer ist ein Paket?**

[[Klick]]

[[Animation glwaage]]

Nimmst du nur auf einer Seite etwas weg, kippt die Waage. Machst du auf beiden Seiten dasselbe, bleibt sie im Gleichgewicht.

[[Klick]]

Hier nimmst du auf beiden Seiten 3 Gewichte weg. Dann sind 2 Pakete so schwer wie 6 kg, und ein Paket wiegt 3 kg.

> **Äquivalenzumformung**
> [[Bild mb-waage]]
> Die Lösung bleibt gleich, wenn du auf **beiden Seiten** dasselbe machst:
> | erlaubt | Bedingung |
> | dasselbe addieren | keine |
> | dasselbe subtrahieren | keine |
> | mit derselben Zahl multiplizieren | nicht mit 0 |
> | durch dieselbe Zahl dividieren | nicht durch 0 |

Zwei Gleichungen mit denselben Lösungen heißen **äquivalent**. Daher kommt der Name.""")

T('Lösen mit dem Strich', """Rechts neben die Gleichung kommt ein Strich. Dahinter schreibst du, was du auf beiden Seiten machst.

**Löse 3x + 5 = 20.**

[[Klick]]

~ 3x + 5 = 20 | − 5
~ 3x = 15 | : 3
~ x = 5

[[Klick]]

**Probe:** 3 · 5 + 5 = 20 ✓

**Woher weißt du, was hinter den Strich kommt?** Schau, was bei x noch dabeisteht, und mach das Gegenteil:

| bei x steht | [[+]] Gegenteil |
| + 5 | − 5 |
| − 7 | + 7 |
| mal 3 | : 3 |
| durch 4 | · 4 |

[[Klick]]

> **Gleichung a · x + b = c lösen**
> | Gleichung | auf beiden Seiten |
> | a · x + b = c | minus b |
> | a · x = c − b | durch a |
> | x = [[c − b | a]] | fertig |
> In Worten: Zuerst kommt weg, was addiert oder subtrahiert wird. Danach dividierst du durch die Zahl vor x. Sie darf nicht 0 sein.

**Löse 6 − 2x = 14.**

[[Klick]]

~ 6 − 2x = 14 | − 6
~ −2x = 8 | : (−2)
~ x = −4

Das Minus gehört zu 2x und bleibt stehen, wenn die 6 weg ist. Probe: 6 − 2 · (−4) = 6 + 8 = 14 ✓""")

A('Übung 1: Schritt für Schritt lösen', ['m1-gl1-loesung', 'm1-gl1-serie-k', 'm1-gl1-geruest-k', 'm1-gl1-kaffee'])

T('x auf beiden Seiten', """Zurück zu den Handytarifen: 8 + 3x = 2 + 5x. **Was machst du, wenn x links und rechts steht?**

[[Klick]]

Du holst alle x auf eine Seite. Am besten subtrahierst du die kleinere Anzahl von x, dann bleibt die Zahl vor x positiv:

~ 8 + 3x = 2 + 5x | − 3x
~ 8 = 2 + 2x | − 2
~ 6 = 2x | : 2
~ 3 = x

[[Klick]]

Ob x links oder rechts steht, ist egal: 3 = x heißt dasselbe wie x = 3.

**Probe:** links 8 + 3 · 3 = 17, rechts 2 + 5 · 3 = 17 ✓

Bei 3 GB kosten beide Tarife 17 €.

[[Klick]]

**Muss die Variable immer x heißen?**

[[Klick]]

Nein, jeder Buchstabe ist erlaubt. Oft verrät er, worum es geht: t steht für die Zeit, p für einen Preis, a für eine Seitenlänge. Gerechnet wird genau gleich:

~ 5t − 2 = 3t + 8 | − 3t
~ 2t − 2 = 8 | + 2
~ 2t = 10 | : 2
~ t = 5""")

T('Gleichungen mit Klammern', """**Löse 3 · (x − 2) = x + 8.**

[[Klick]]

Zuerst löst du die Klammer auf, dann geht es weiter wie vorhin:

~ 3 · (x − 2) = x + 8
~ 3x − 6 = x + 8 | − x
~ 2x − 6 = 8 | + 6
~ 2x = 14 | : 2
~ x = 7

[[Klick]]

Beim Auflösen der Klammer steht nichts hinter dem Strich. Du formst nur die linke Seite um und machst nichts mit beiden Seiten.

> **So löst du eine lineare Gleichung**
> | Schritt | Was? |
> | 1 | Klammern auflösen und jede Seite zusammenfassen |
> | 2 | alle x auf eine Seite, alle Zahlen auf die andere |
> | 3 | durch die Zahl vor x dividieren |
> | 4 | Probe in der ersten Gleichung |

**Mit Technologie** bekommst du die Lösung x = 7:
• **GeoGebra (CAS):** Löse(3(x - 2) = x + 8)
• **TI-Nspire CAS:** solve(3(x-2)=x+8,x)
• **ClassPad II:** solve(3(x-2)=x+8,x)""")

A('Übung 2: x auf beiden Seiten und Klammern', ['m1-gl2-seiten', 'm1-gl2-klammer', 'm1-gl2-buchst'])

T('Gleichungen mit Brüchen', """Die Hälfte eines Gehalts geht für Miete und Essen weg, ein Drittel für Auto und Freizeit. Zusammen sind das 1 500 €. **Wie hoch ist das Gehalt?**

[[Klick]]

~ [[x | 2]] + [[x | 3]] = 1 500

Brüche wirst du los, indem du beide Seiten mit dem gemeinsamen Nenner multiplizierst. Hier ist das 6:

~ [[x | 2]] + [[x | 3]] = 1 500 | · 6
~ ([[x | 2]] + [[x | 3]]) · 6 = 9 000

[[Klick]]

**Distributivgesetz:** Jeder Teil in der Klammer wird mit 6 multipliziert.

~ [[x | 2]] · 6 + [[x | 3]] · 6 = 9 000

[[Klick]]

**Kürzen:** [[6x | 2]] = 3x und [[6x | 3]] = 2x. Die Brüche sind weg.

~ 3x + 2x = 9 000
~ 5x = 9 000 | : 5
~ x = 1 800

[[Klick]]

**Warum steht zwischen · 6 und : 5 kein Strich?** Dort hast du nur die linke Seite anders angeschrieben: Klammer auflösen, kürzen, zusammenfassen. Das ist noch keine Äquivalenzumformung. Die gibt es hier nur zweimal: · 6 und : 5.

[[Klick]]

Das Gehalt ist 1 800 €. Probe: 900 + 600 = 1 500 ✓

**Achtung:** Multipliziert wird **jeder** Teil auf beiden Seiten, auch eine Zahl ohne Bruch:

~ [[x | 4]] + 3 = 5 | · 4
~ x + 12 = 20 | − 12
~ x = 8

Schneller geht es hier, wenn du zuerst 3 subtrahierst. Beide Wege sind richtig.""")

T('Eine, keine oder unendlich viele Lösungen', """**Welche Zahl löst 2x + 3 = 2x + 5?**

[[Klick]]

~ 2x + 3 = 2x + 5 | − 2x
~ 3 = 5

Das ist falsch, egal welche Zahl du für x nimmst. Die Gleichung hat **keine Lösung**. Du hast dich nicht verrechnet.

[[Klick]]

**Und 2 · (x + 1) = 2x + 2?**

[[Klick]]

~ 2x + 2 = 2x + 2 | − 2x
~ 2 = 2

Das ist immer wahr. **Jede Zahl** ist eine Lösung, also gibt es unendlich viele.

> **Wie viele Lösungen gibt es?**
> | am Ende steht | Lösungen |
> | x = Zahl | genau eine |
> | falsche Aussage wie 3 = 5 | keine, L = { } |
> | wahre Aussage wie 2 = 2 | unendlich viele, jede Zahl |

**Wie viele Lösungen hat 5x = 0?**

[[Klick]]

Genau eine, nämlich x = 0. Null ist eine ganz normale Lösung.""")

T('Vorsicht: Das ist keine Äquivalenzumformung', """Jemand löst 5x = 3x so: „Ich dividiere durch x, dann steht 5 = 3 da. Also gibt es keine Lösung.“ **Stimmt das?**

[[Klick]]

Nein. x = 0 ist eine Lösung, denn 5 · 0 = 3 · 0. Beim Dividieren durch x ist sie verloren gegangen, weil x selbst 0 sein kann. Richtig ist:

~ 5x = 3x | − 3x
~ 2x = 0 | : 2
~ x = 0

[[Klick]]

| Umformung | [[+]] Warum nicht? |
| durch x dividieren | x könnte 0 sein, dann geht eine Lösung verloren |
| mit 0 multiplizieren | es bleibt 0 = 0, plötzlich passt jede Zahl |
| nur eine Seite ändern | die Waage kippt |

[[Klick]]

**Bei der Matura** wird oft nicht nach der Lösung gefragt, sondern danach, welche Gleichungen äquivalent sind oder welche Umformung falsch ist.""")

A('Übung 3: Brüche, Lösungsfälle und Buchstaben', ['m1-gl3-bruch', 'm1-gl3-faelle', 'm1-gl3-buchst'])

T('Das Wichtigste auf einen Blick', """| Thema | Regel und Beispiel |
| Lösung | Zahl, die beide Seiten gleich macht |
| Probe | Lösung in die erste Gleichung einsetzen |
| Umformen | auf beiden Seiten dasselbe: 3x + 5 = 20, minus 5, dann durch 3 |
| x auf beiden Seiten | die kleinere Anzahl von x subtrahieren |
| Klammern | zuerst auflösen |
| Brüche | jeden Teil mal gemeinsamer Nenner |
| 3 = 5 | keine Lösung |
| 2 = 2 | jede Zahl ist Lösung |

**Typische Fehler:** nur auf einer Seite rechnen; bei 6 − 2x = 14 das Minus vor 2x vergessen; beim Multiplizieren die Zahl ohne Bruch auslassen; durch x dividieren; x = 0 mit „keine Lösung“ verwechseln.

**So prüfst du dich selbst:** Mach die Probe immer in der ersten Gleichung. Setzt du erst in einer späteren Zeile ein, übersiehst du Fehler davor.""")

A('Selbsttest', ['m1-gl-st-luecke', 'm1-gl-st-fahrenheit', 'm1-gl-st-kerzen'])
PFADE.append({'id': 'v-m1-gleichungen', 'm': 1, 'v': 4, 'neu': 'Fassung 4: Mit Technologie: Die Befehle stehen jetzt je Programm (GeoGebra, TI-Nspire und neu Casio ClassPad II). Im Kurs erscheinen nur die Programme, die in den Kurseinstellungen gewählt sind. Fassung 3: Weniger Aufgaben im Lernpfad: Jede Übung hat jetzt eine kleine Auswahl, der Selbsttest drei Aufgaben. Die übrigen Aufgaben stehen im Aufgabenpaket oder in der Aufgabenbank. Fassung 2: Die Tariftabelle am Anfang beginnt jetzt bei 0 GB. Bei Gleichungen mit Brüchen stehen alle Zwischenschritte dabei, auch in der Übung. Die Variable heißt nicht mehr überall x. Neu: Gleichungen lösen mit der Waage (Animation), Umformen mit dem Strich, Klammern und Brüche, keine oder unendlich viele Lösungen.',
              'titel': 'Lineare Gleichungen lösen',
              'beschr': 'Lösung und Probe, Waage, Umformen Schritt für Schritt, x auf beiden Seiten, Klammern, Brüche, Lösungsfälle '
                        '(AG 1.2, AG 2.2). Selbsttest mit Aufgaben im Maturaformat. Etwa 50 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 7  Textaufgaben mit Gleichungen (AG 2.2, Matura-Kern)
#    Animation begegnung (zwei Fahrräder fahren aufeinander zu), Merkbox-Skizze mb-weg.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Anna, Ben und Carla teilen 90 € Trinkgeld auf. Ben bekommt doppelt so viel wie Anna. Carla bekommt um 10 € mehr als Anna. **Wie viel bekommt Anna?**

Schätz zuerst: Sind es 30 €, mehr oder weniger?

[[Klick]]

Bei 30 € für Anna bekäme Ben 60 €, und Carla ginge leer aus. Anna bekommt also weniger. Mit Probieren kommt man hier irgendwann ans Ziel:

| Anna | [[+]] Ben | [[++]] Carla | [[++]] zusammen |
| 10 € | 20 € | 20 € | 50 € |
| 20 € | 40 € | 30 € | 90 € |

[[Klick]]

Anna bekommt 20 €. Mit einer Gleichung findest du so etwas ohne Probieren, auch wenn die Zahlen nicht so schön sind.

**Wo kommt das bei der Matura vor?** Gleichungen aus einem Text aufstellen und ihre Lösung deuten gehört zur Grundkompetenz AG 2.2. Oft musst du nur die Gleichung hinschreiben und gar nicht ausrechnen.""")

T('In vier Schritten zur Lösung', """> **So löst du eine Textaufgabe**
> | Schritt | Was? |
> | 1 | Schreib auf, wofür x steht, mit Einheit. |
> | 2 | Schreib alles andere als Term mit x. |
> | 3 | Stell die Gleichung auf. |
> | 4 | Löse sie und mach die Probe am Text. |

**Noch einmal das Trinkgeld:** 90 € für drei. Ben bekommt doppelt so viel wie Anna, Carla um 10 € mehr als Anna.

[[Klick]]

**Schritt 1 und 2:** x ist der Betrag für Anna in Euro.

| Person | [[+]] Betrag in € |
| Anna | x |
| Ben | 2x |
| Carla | x + 10 |

[[Klick]]

**Schritt 3:** Alle drei Beträge zusammen sind 90 €.

~ x + 2x + x + 10 = 90

[[Klick]]

**Schritt 4:**

~ 4x + 10 = 90 | − 10
~ 4x = 80 | : 4
~ x = 20

Anna bekommt 20 €, Ben 40 € und Carla 30 €. **Probe am Text:** 20 + 40 + 30 = 90 ✓

[[Klick]]

**Warum die Probe am Text und nicht in der Gleichung?** Ist schon die Gleichung falsch, merkst du das nur am Text.

**Tipp:** Nimm als x meistens die Größe, mit der alles andere verglichen wird. Hier ist das Anna.""")

T('Vom Satz zur Gleichung', """In einem Betrieb arbeiten x Frauen und y Männer. Es sind dreimal so viele Männer wie Frauen. **Welche Gleichung stimmt: 3x = y oder 3y = x?**

[[Klick]]

Nimm echte Zahlen: Bei 10 Frauen sind es 30 Männer. Jetzt setzt du ein:

| Gleichung | [[+]] mit x = 10, y = 30 | [[++]] Stimmt? |
| 3x = y | 3 · 10 = 30 | ja |
| 3y = x | 3 · 30 = 90, nicht 10 | nein |

[[Klick]]

Das Dreifache gehört zur **kleineren** Zahl, damit beide Seiten gleich werden.

> **Vergleiche als Gleichung**
> | y ist … | Gleichung |
> | um a größer als x | y = x + a |
> | um a kleiner als x | y = x − a |
> | a-mal so groß wie x | y = a · x |
> | um 20 % größer als x | y = 1,2 · x |
> Probe: Setz echte Zahlen ein.

**Schreib als Gleichung: „y ist um 30 % kleiner als x.“**

[[Klick]]

~ y = 0,7 · x

Den Faktor 0,7 kennst du vom Prozentrechnen.""")

A('Übung 1: Gleichungen aufstellen', ['m1-tx1-terme-k', 'm1-tx1-kosten', 'm1-tx1-betrieb'])

T('Alter: heute und später', """Ein Vater ist 40 Jahre alt, seine Tochter ist 10. **In wie vielen Jahren ist er doppelt so alt wie sie?**

[[Klick]]

x ist die Zahl der Jahre ab heute. Beide werden gleich viel älter:

| Person | heute | [[+]] in x Jahren |
| Vater | 40 | 40 + x |
| Tochter | 10 | 10 + x |

[[Klick]]

Dann ist der Vater doppelt so alt wie die Tochter. Links steht sein Alter, rechts das Doppelte von ihrem:

~ 40 + x = 2 · (10 + x)
~ 40 + x = 20 + 2x | − x
~ 40 = 20 + x | − 20
~ 20 = x

In 20 Jahren. **Probe:** Der Vater ist dann 60, die Tochter 30 ✓

Eine kleine Tabelle mit „heute“ und „später“ hilft bei allen Aufgaben, in denen sich etwas mit der Zeit ändert.""")

T('Weg, Zeit und Geschwindigkeit', """Du fährst mit dem Rad 2 Stunden lang mit 15 km/h. **Wie weit kommst du?**

[[Klick]]

15 km/h heißt: 15 km in jeder Stunde. In 2 Stunden sind das 15 · 2 = 30 km.

> **Bewegung mit gleichbleibender Geschwindigkeit**
> [[Bild mb-weg]]
> ~ s = v · t
> In Worten: Weg ist Geschwindigkeit mal Zeit.
> | gesucht | Rechnung |
> | Weg s | v · t |
> | Zeit t | s : v |
> | Geschwindigkeit v | s : t |

**Achte auf die Einheiten.** Bei km/h muss die Zeit in Stunden stehen:

| Zeit | [[+]] in Stunden |
| 30 min | 0,5 h |
| 15 min | 0,25 h |
| 20 min | [[1 | 3]] h |

**Wie lange brauchst du für 6 km mit 12 km/h?**

[[Klick]]

~ t = 6 : 12
~ = 0,5

Das sind 0,5 Stunden, also 30 Minuten.""")

T('Zwei fahren aufeinander zu', """Zwei Orte sind 30 km voneinander entfernt. Alex startet in A mit 18 km/h, Bea gleichzeitig in B mit 12 km/h. Sie fahren einander entgegen. **Wann treffen sie sich?**

[[Klick]]

[[Animation begegnung]]

Beim Treffen haben beide zusammen genau die ganze Strecke zurückgelegt.

[[Klick]]

x ist die Fahrzeit in Stunden. Alex fährt 18x km, Bea fährt 12x km:

~ 18x + 12x = 30
~ 30x = 30 | : 30
~ x = 1

Sie treffen sich nach 1 Stunde, 18 km von A entfernt.

[[Klick]]

**Und wenn Bea eine halbe Stunde später startet?** Dann ist sie um 0,5 Stunden kürzer unterwegs. Ihre Fahrzeit ist x − 0,5:

~ 18x + 12 · (x − 0,5) = 30
~ 18x + 12x − 6 = 30 | + 6
~ 30x = 36 | : 30
~ x = 1,2

Alex ist 1,2 Stunden unterwegs, Bea 0,7 Stunden.""")

A('Übung 2: Alter und Bewegung', ['m1-tx2-alter', 'm1-tx2-weg-k', 'm1-tx2-treffen'])

T('Gleichungen lesen und deuten', """Sechs Personen teilen sich die Miete für einen Raum, jede zahlt 40 €. Einige steigen aus, danach zahlt jede übrige Person 60 €. **Was bedeutet hier 6 · 40 = (6 − x) · 60?**

[[Klick]]

Geh die Gleichung Stück für Stück durch:

| Teil | [[+]] Bedeutung |
| 6 · 40 | ganze Miete vorher |
| x | Zahl der Personen, die aussteigen |
| 6 − x | Zahl der Personen, die bleiben |
| (6 − x) · 60 | ganze Miete nachher |

[[Klick]]

Die Miete ist gleich geblieben, darum steht dazwischen ein Gleichheitszeichen. Die Lösung x = 2 heißt: Zwei Personen sind ausgestiegen.

> **Lösung deuten**
> Sag in einem Satz, wofür x steht, mit Einheit und mit den Wörtern aus dem Text.
> Prüfe dann, ob die Zahl im Text Sinn ergibt.

**Für einen Ausflug mit 130 Personen passen 50 in einen Bus. Die Gleichung 50x = 130 hat die Lösung x = 2,6. Was ist die Antwort?**

[[Klick]]

Man braucht 3 Busse. Die Gleichung ist richtig gelöst, aber 2,6 Busse gibt es nicht. Auch eine negative Zahl von Personen oder Stunden wäre ein Hinweis, dass etwas nicht stimmt.""")

A('Übung 3: Gleichungen deuten', ['m1-tx3-loewen', 'm1-tx3-bremsen', 'm1-tx3-kisten', 'm1-tx3-praxis'])

T('Das Wichtigste auf einen Blick', """| Thema | Regel und Beispiel |
| x festlegen | mit Einheit: x ist der Betrag für Anna in € |
| dreimal so viele y wie x | y = 3x |
| um 20 % mehr als x | 1,2x |
| in x Jahren | beide werden älter: 40 + x und 10 + x |
| Weg | s = v · t, zum Beispiel 18 · 2 = 36 km |
| einander entgegen | beide Wege zusammen sind die ganze Strecke |
| später gestartet | Fahrzeit x − 0,5 |
| deuten | Satz mit Einheit, Probe am Text |

**Typische Fehler:** nicht aufschreiben, wofür x steht; „dreimal so viele“ auf die falsche Seite setzen; beim Alter nur eine Person älter werden lassen; Minuten und Stunden mischen; nach x aufhören, obwohl etwas anderes gefragt ist.

**So prüfst du dich selbst:** Lies den Text noch einmal und setz dein Ergebnis in jeden Satz ein.""")

A('Selbsttest', ['m1-tx-st-luecke', 'm1-tx-st-gewinn', 'm1-tx-st-konzert'])
PFADE.append({'id': 'v-m1-textaufgaben', 'm': 1, 'v': 2, 'neu': 'Fassung 2: Weniger Aufgaben im Lernpfad: Jede Übung hat jetzt eine kleine Auswahl, der Selbsttest drei Aufgaben. Die übrigen Aufgaben stehen im Aufgabenpaket oder in der Aufgabenbank. Neu: Textaufgaben in vier Schritten, Vergleiche als Gleichung, Alter, Bewegung mit s = v · t (Animation), Gleichungen und Lösungen deuten.',
              'titel': 'Textaufgaben mit Gleichungen',
              'beschr': 'Größe benennen, Gleichung aufstellen, Lösung deuten: Aufteilen, Alter, Bewegung '
                        '(AG 2.2). Selbsttest mit Aufgaben im Maturaformat. Etwa 50 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 8  Winkel, Dreiecke und Vierecke (Aufwärmen; Basis für Vektoren AG 3 und Trigonometrie AG 4)
#    Animation wsumme, Skizzen gm-/mb- (Zeichner gmP).
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein Satteldach steigt links und rechts gleich steil an, jeweils im Winkel von 35°. **Wie groß ist der Winkel γ oben am First?**

[[Bild gm-dach]]

Schätz zuerst: kleiner als 90°, genau 90° oder größer?

[[Klick]]

Er ist größer als 90°. Ausrechnen kannst du ihn ohne Winkelmesser, denn die drei Winkel in einem Dreieck hängen zusammen. Wie, das findest du hier heraus.

**Wo kommt das bei der Matura vor?** Zu Winkeln allein gibt es kaum Aufgaben. Du brauchst sie aber für Vektoren (AG 3) und für Sinus, Cosinus und Tangens (AG 4). Dort wird vorausgesetzt, dass du Wörter wie „Hypotenuse“ oder „normal“ kennst.""")

T('Punkte im Koordinatensystem', """[[Bild gm-koord]]

Ein Punkt hat zwei Koordinaten. **Wie kommst du vom Ursprung, also der Mitte, zum Punkt A?**

[[Klick]]

3 Schritte nach rechts und 2 nach oben. Man schreibt A = (3 | 2).

> **Koordinaten**
> P = (x | y): Zuerst kommt x (nach rechts oder links), dann y (nach oben oder unten).
> Negativ heißt nach links oder nach unten.

**Lies B, C und D ab.**

| Punkt | [[+]] Koordinaten |
| B | (−2 | 1) |
| C | (−3 | −2) |
| D | (2 | 0) |

[[Klick]]

D liegt auf der x-Achse, darum ist y = 0.

**Ist (3 | 2) derselbe Punkt wie (2 | 3)?**

[[Klick]]

Nein. Die Reihenfolge ist wichtig: Zuerst x, dann y.""")

T('Winkel benennen', """Winkel misst man in Grad. Eine volle Drehung hat 360°. Winkel bekommen griechische Buchstaben: α (Alpha), β (Beta), γ (Gamma), δ (Delta).

| Winkel | Beispiele |
| spitz: kleiner als 90° | [[Skizze wi-spitz]] |
| rechter Winkel: genau 90° | [[Skizze wi-recht]] |
| stumpf: zwischen 90° und 180° | [[Skizze wi-stumpf]] |
| gestreckt: genau 180° | [[Skizze wi-gestreckt]] |

Einen rechten Winkel erkennst du in Skizzen am Punkt im Winkelbogen.

**Zwei Geraden schneiden sich. Einer der vier Winkel ist 40° groß. Wie groß sind die anderen?**

[[Klick]]

Zwei Winkel nebeneinander sind zusammen ein gestreckter Winkel: 180° − 40° = 140°. Der gegenüberliegende Winkel ist wieder 40° groß.

> **Winkel an zwei sich schneidenden Geraden**
> [[Bild mb-schnitt]]
> ~ α + β = 180°
> In Worten: Gegenüberliegende Winkel sind gleich groß. Winkel nebeneinander ergeben zusammen 180°.""")

T('Parallel und normal', """**Woran erkennst du auf einem Stadtplan zwei parallele Straßen?**

[[Klick]]

Sie haben überall denselben Abstand und treffen sich nie, auch wenn man sie verlängert.

| Zeichen | Bild |
| g ∥ h: g ist parallel zu h | [[Skizze gm-par]] |
| g ⊥ h: g ist normal auf h | [[Skizze gm-norm]] |

In Skizzen bekommen parallele Geraden zwei kurze Schrägstriche. „Normal“ heißt in der Mathematik nicht „gewöhnlich“, sondern „im rechten Winkel“. Man sagt auch orthogonal.

[[Klick]]

> **Eine Gerade schneidet zwei Parallelen**
> [[Bild mb-stufen]]
> ~ α + β = 180°
> In Worten: Sind g und h parallel (g ∥ h), dann entstehen an beiden Geraden dieselben Winkel α und β.""")

A('Übung 1: Punkte und Winkel', ['m1-wi1-punkte-k', 'm1-wi1-art', 'm1-wi1-schnitt'])

T('Die Winkelsumme im Dreieck', """**Kann ein Dreieck zwei rechte Winkel haben?**

[[Klick]]

[[Animation wsumme]]

Verändere α und β. Die Summe bleibt immer 180°, egal wie das Dreieck aussieht.

> **Winkelsumme im Dreieck**
> [[Bild mb-wsum]]
> ~ α + β + γ = 180°

[[Klick]]

Mit zwei rechten Winkeln wären die 180° schon verbraucht. Für den dritten Winkel bliebe nichts übrig, also geht es nicht.

**Und das Dach vom Anfang mit zweimal 35°?**

[[Klick]]

~ γ = 180° − 35° − 35°
~ = 110°""")

T('Besondere Dreiecke', """> **Drei besondere Dreiecke**
> [[Bild mb-dreiecke]]
> | Dreieck | Eigenschaft |
> | rechtwinkelig | ein Winkel ist 90° |
> | gleichschenklig | zwei Seiten gleich lang, zwei Winkel gleich groß |
> | gleichseitig | alle Seiten gleich lang, jeder Winkel 60° |

**Warum hat im gleichseitigen Dreieck jeder Winkel 60°?**

[[Klick]]

Alle drei Winkel sind gleich groß und ergeben zusammen 180°. 180° : 3 = 60°.

**In einem gleichschenkligen Dreieck ist der Winkel an der Spitze 20°. Wie groß sind die beiden anderen?**

[[Klick]]

Für beide zusammen bleiben 180° − 20° = 160°. Sie sind gleich groß, also hat jeder 80°.""")

T('Namen im rechtwinkeligen Dreieck', """Diese beiden Namen brauchst du ab jetzt immer wieder, zum Beispiel beim Satz des Pythagoras und beim Sinus:

[[Bild gm-kath]]

| Name | Lage |
| Katheten | die beiden Seiten am rechten Winkel |
| Hypotenuse | gegenüber vom rechten Winkel = **längste Seite** |

**Warum ist die Hypotenuse immer die längste Seite?**

[[Klick]]

In jedem Dreieck liegt die längste Seite dem größten Winkel gegenüber. Hier ist das der rechte Winkel, denn die beiden anderen Winkel sind spitz.

**Wie groß sind die beiden spitzen Winkel zusammen?**

[[Klick]]

180° − 90° = 90°. Kennst du einen, kennst du sofort auch den anderen.""")

T('Die Höhe', """**Wie hoch ist ein Dreieck?** Das hängt davon ab, auf welche Seite man es stellt.

[[Klick]]

> **Höhe**
> [[Bild mb-hoehe]]
> Die Höhe geht von einer Ecke aus und steht **normal** auf der gegenüberliegenden Seite.

[[Klick]]

Zu jeder der drei Seiten gehört eine eigene Höhe. Bei einem Dreieck mit einem stumpfen Winkel kann die Höhe auch außerhalb liegen:

[[Bild gm-hoehe2]]

Man verlängert dann die Seite. Die Höhe bleibt der kürzeste Abstand von der Ecke zu dieser Geraden.""")

A('Übung 2: Dreiecke', ['m1-wi2-dritter', 'm1-wi2-gleich', 'm1-wi2-namen', 'm1-wi2-hoehe'])

T('Vierecke', """> **Besondere Vierecke**
> [[Bild mb-vierecke]]
> | Viereck | Eigenschaft |
> | Quadrat | alle Seiten gleich lang, alle Winkel 90° |
> | Rechteck | alle Winkel 90° |
> | Raute | alle Seiten gleich lang |
> | Parallelogramm | zwei Paare paralleler Seiten |
> | Trapez | mindestens zwei Seiten parallel |

**Wie groß sind alle vier Winkel zusammen?**

[[Klick]]

Schneide ein Viereck von Ecke zu Ecke durch. Es entstehen zwei Dreiecke, also 2 · 180° = 360°. Das gilt für jedes Viereck.

**Ist ein Quadrat ein Rechteck?**

[[Klick]]

Ja. Ein Rechteck braucht nur vier rechte Winkel, und die hat ein Quadrat auch. Umgekehrt gilt es nicht: Nicht jedes Rechteck ist ein Quadrat.

[[Klick]]

**Winkel im Parallelogramm:** Gegenüberliegende Winkel sind gleich groß. Zwei benachbarte ergeben zusammen 180°.

[[Bild mb-paraw]]

~ α + β = 180°""")

A('Übung 3: Vierecke', ['m1-wi3-zuord', 'm1-wi3-para', 'm1-wi3-aussagen'])

T('Das Wichtigste auf einen Blick', """| Thema | Regel |
| Punkt | zuerst x (nach rechts), dann y (nach oben) |
| nebeneinander | zusammen 180° |
| gegenüber | gleich groß |
| g ∥ h | parallel, gleiche Richtung |
| g ⊥ h | normal, rechter Winkel |
| Dreieck | Winkelsumme 180° |
| Viereck | Winkelsumme 360° |
| Hypotenuse | gegenüber vom rechten Winkel, längste Seite |
| Höhe | steht normal auf einer Seite |

**Typische Fehler:** x und y vertauschen; „normal“ mit „gewöhnlich“ verwechseln; die Höhe schräg einzeichnen; beim gleichschenkligen Dreieck vergessen, den Rest durch 2 zu dividieren; glauben, dass ein Quadrat kein Rechteck ist.""")

A('Selbsttest', ['m1-wi-st-luecke', 'm1-wi-st-verhaeltnis', 'm1-wi-st-leiter'])
PFADE.append({'id': 'v-m1-winkel', 'm': 1, 'v': 5, 'neu': 'Fassung 5: Die Merkbox „Besondere Vierecke“ zeigt fünf Vierecke, das Deltoid wird später nicht gebraucht. Fassung 4: Weniger Aufgaben im Lernpfad: Jede Übung hat jetzt eine kleine Auswahl, der Selbsttest drei Aufgaben. Die übrigen Aufgaben stehen im Aufgabenpaket oder in der Aufgabenbank. Fassung 3: Kleine Verbesserungen in den Texten.',
              'titel': 'Winkel, Dreiecke und Vierecke',
              'beschr': 'Koordinatensystem, Winkel, parallel und normal, Winkelsumme, besondere Dreiecke, Höhe, Vierecke '
                        '(Basis für AG 3 und AG 4). Etwa 50 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# 9  Flächen berechnen mit Formeln (AG 2.1, Basis für AN 4)
#    Animation flverschieben (Parallelogramm, Dreieck, Trapez), Skizzen mb-recht, mb-fpara, mb-fdrei, mb-ftrap, fl-.
# ---------------------------------------------------------------------------
_s = []
T('Worum geht es?', """Ein Teppich ist 2 m lang und 1 m breit und kostet 40 €. Ein zweiter ist doppelt so lang und doppelt so breit. **Kostet er bei gleichem Quadratmeterpreis auch doppelt so viel?**

[[Klick]]

| Teppich | Länge | Breite | [[+]] Fläche | [[++]] Preis |
| 1 | 2 m | 1 m | 2 m² | 40 € |
| 2 | 4 m | 2 m | 8 m² | 160 € |

[[Klick]]

Er kostet **viermal** so viel. In den großen Teppich passt der kleine viermal hinein:

[[Bild fl-teppich]]

Solche Überlegungen brauchst du oft: beim Boden, beim Ausmalen, beim Grundstück und bei der Matura.

**Wo kommt das bei der Matura vor?** Formeln aufstellen, einsetzen und deuten gehört zu AG 2.1. Außerdem berechnest du später Flächen unter Graphen (AN 4). Dort werden Rechtecke, Dreiecke und Trapeze vorausgesetzt.""")

T('Umfang und Fläche', """Ein Zimmer ist 5 m lang und 3 m breit. **Wie viele Meter Sesselleiste und wie viel Quadratmeter Boden brauchst du?** Die Tür lassen wir weg.

[[Klick]]

| Gesucht | [[+]] Rechnung |
| Umfang (Rand) | 5 + 3 + 5 + 3 = 16 m |
| Fläche (Boden) | 5 · 3 = 15 m² |

[[Klick]]

> **Rechteck**
> [[Bild mb-recht]]
> ~ A = a · b
> ~ U = 2a + 2b
> In Worten: Die Fläche ist Länge mal Breite. Der Umfang ist die Summe aller Seiten. Beim Quadrat ist b = a, also A = a².

**Achte auf die Einheiten:** Beide Längen müssen in derselben Einheit stehen. Aus Metern werden Quadratmeter.

**Eine Tischplatte ist 1,2 m lang und 50 cm breit. Wie groß ist sie?**

[[Klick]]

~ 1,2 m · 0,5 m = 0,6 m²""")

T('Vom Rechteck zu den anderen Figuren', """**Wie groß ist die Fläche, wenn die Figur schräg ist?** Du brauchst dafür nur das Rechteck und eine gute Idee.

[[Klick]]

[[Animation flverschieben]]

[[Bild fl-ideen]]

| Figur | [[+]] Idee |
| Parallelogramm | Dreieck abschneiden und auf der anderen Seite ansetzen: ein Rechteck |
| Dreieck | zwei gleiche Dreiecke sind ein Parallelogramm |
| Trapez | zwei gleiche Trapeze sind ein Parallelogramm |

[[Klick]]

In jeder Formel kommt die **Höhe** vor. Sie steht normal auf der Grundseite. Die schräge Seite brauchst du für die Fläche nicht.""")

T('Parallelogramm und Dreieck', """> **Fläche des Parallelogramms**
> [[Bild mb-fpara]]
> ~ A = a · h
> In Worten: Seite mal Höhe auf diese Seite.

> **Fläche des Dreiecks**
> [[Bild mb-fdrei]]
> ~ A = [[c · h | 2]]
> In Worten: Seite mal Höhe auf diese Seite, dann die Hälfte.

**Ein Dreieck hat eine 6 cm lange Seite, die Höhe darauf ist 5 cm. Wie groß ist es?**

[[Klick]]

~ A = [[6 · 5 | 2]]
~ = 15 cm²

**Und wenn du die Höhe noch nicht kennst, also h cm?** Rechne genau gleich, nur steht statt 5 jetzt h:

[[Klick]]

~ A = [[6 · h | 2]]
~ = 3h cm²

**Und ein rechtwinkeliges Dreieck mit den Katheten 3 cm und 4 cm?**

[[Klick]]

Die Katheten stehen normal aufeinander. Eine ist also die Höhe auf die andere:

~ A = [[3 · 4 | 2]]
~ = 6 cm²""")

T('Trapez', """Ein Grundstück hat zwei parallele Seiten mit 20 m und 30 m. Ihr Abstand ist 10 m. **Wie groß ist es ungefähr?** Ein Rechteck mit 20 m Länge ist zu klein, eines mit 30 m zu groß.

[[Klick]]

Nimm die Mitte zwischen 20 und 30, also 25 m:

~ 25 · 10 = 250 m²

Das ist sogar der genaue Wert.

> **Fläche des Trapezes**
> [[Bild mb-ftrap]]
> ~ A = [[(a + c) · h | 2]]
> In Worten: Mittelwert der beiden parallelen Seiten mal Abstand.

[[Klick]]

Mit der Formel: (30 + 20) · 10 : 2 = 250 ✓""")

A('Übung 1: Flächen berechnen', ['m1-fl1-zimmer-k', 'm1-fl1-para', 'm1-fl1-drei', 'm1-fl1-trap'])

T('Zusammengesetzte Flächen', """**Wie groß ist dieser Raum?** Alle Ecken sind rechte Winkel.

[[Bild fl-l]]

[[Klick]]

Es gibt zwei Wege:

[[Bild fl-wege]]

| Weg | [[+]] Rechnung |
| zerlegen in zwei Rechtecke | 4 · 5 + 2 · 3 = 26 m² |
| ergänzen, dann Ecke abziehen | 6 · 5 − 2 · 2 = 26 m² |

[[Klick]]

**Woher kommt die zweite 2?** Links ist der Raum 5 m lang, rechts nur 3 m. Es fehlen also 5 − 3 = 2 m.

> **Zusammengesetzte Flächen**
> Zerlege in Figuren, die du kennst, und zähl zusammen. Oder ergänze zu einer größeren Figur und zieh ab.
> Rechnest du beide Wege, hast du gleich eine Probe.""")

T('Formeln rückwärts benutzen', """Ein rechteckiges Beet soll 24 m² groß werden. Es ist 6 m lang. **Wie breit muss es sein?**

[[Klick]]

Setz ein, was du kennst, und löse die Gleichung:

~ 24 = 6 · b | : 6
~ 4 = b

Das Beet muss 4 m breit sein.

**Ein Dreieck ist 20 cm² groß, die Seite c ist 8 cm lang. Wie groß ist die Höhe auf c?**

[[Klick]]

~ 20 = [[8 · h | 2]] | · 2
~ 40 = 8 · h | : 8
~ 5 = h

Die Höhe ist 5 cm. Probe: 8 · 5 : 2 = 20 ✓

[[Klick]]

**Und ganz ohne Zahlen?** Die Schritte bleiben gleich:

~ A = [[c · h | 2]] | · 2
~ 2 · A = c · h | : c
~ [[2 · A | c]] = h

So eine Formel hilft, wenn du dieselbe Rechnung oft brauchst. Später übst du das genauer.""")

A('Übung 2: Zusammensetzen und rückwärts rechnen', ['m1-fl2-giebel', 'm1-fl2-rueck-k', 'm1-fl2-formel'])

T('Was passiert, wenn …?', """Bei der Matura wird oft gefragt, wie sich eine Fläche ändert. **Ein Rechteck ist 3 m lang und 2 m breit. Was passiert mit der Fläche?**

| Änderung | [[+]] neue Fläche | [[++]] Faktor |
| Länge verdoppeln | 6 · 2 = 12 m² | mal 2 |
| beide Seiten verdoppeln | 6 · 4 = 24 m² | mal 4 |
| beide Seiten verdreifachen | 9 · 6 = 54 m² | mal 9 |
| Länge mal 2, Breite halbieren | 6 · 1 = 6 m² | gleich |

[[Klick]]

> **Seiten verändern**
> [[Bild mb-kfach]]
> Werden beide Seiten eines Rechtecks mit k multipliziert, wird die Fläche mit k · k multipliziert. Im Bild ist k = 3.
> ~ (k · a) · (k · b) = k² · a · b

**Tipp:** Weißt du nicht weiter, nimm einfache Zahlen und rechne beide Flächen aus.""")

A('Übung 3: Formeln deuten', ['m1-fl3-aendern', 'm1-fl3-einheit', 'm1-fl3-trapez', 'm1-fl3-terme'])

T('Das Wichtigste auf einen Blick', """| Figur | Fläche |
| Rechteck | A = a · b |
| Parallelogramm | A = a · h |
| Dreieck | A = [[c · h | 2]] |
| Trapez | A = [[(a + c) · h | 2]] |

| Thema | Merke |
| Umfang | alle Seiten zusammenzählen, Einheit m |
| Fläche | Einheit m² |
| Höhe | steht normal auf der Seite |
| Seite gesucht | einsetzen und Gleichung lösen |
| beide Seiten mal 2 | Fläche mal 4 |

**Typische Fehler:** Umfang und Fläche verwechseln; mit der schrägen Seite statt mit der Höhe rechnen; beim Dreieck das Halbieren vergessen; Meter und Zentimeter mischen; beim Rückwärtsrechnen das Verdoppeln vergessen.""")

A('Selbsttest', ['m1-fl-st-luecke', 'm1-fl-st-grund', 'm1-fl-st-garten'])
PFADE.append({'id': 'v-m1-flaechen', 'm': 1, 'v': 5, 'neu': 'Fassung 5: Ein veralteter Hinweis beim Trapez ist gestrichen. Fassung 4: Weniger Aufgaben im Lernpfad: Jede Übung hat jetzt eine kleine Auswahl, der Selbsttest drei Aufgaben. Die übrigen Aufgaben stehen im Aufgabenpaket oder in der Aufgabenbank. Fassung 3: Kleine Verbesserungen in den Texten.',
              'titel': 'Flächen berechnen mit Formeln',
              'beschr': 'Rechteck, Parallelogramm, Dreieck, Trapez, zusammengesetzte Flächen, Formeln einsetzen und umstellen '
                        '(AG 2.1, Basis für AN 4). Selbsttest mit Aufgaben im Maturaformat. Etwa 50 Minuten.',
              'schritte': _s})

# ---------------------------------------------------------------------------
# Aufgabenpakete (Hausübung) und Startcheck
# ---------------------------------------------------------------------------
_PK_LISTE = [
  ('ganz', 'Rechnen mit ganzen Zahlen',
   'Hausübung für etwa eine Woche: drei Serien zum Kopfrechnen, Lift im Bürohaus, Werte einsetzen, drei Typ-1-Aufgaben nach Art der Matura und eine Typ-2-Aufgabe (Gewinn und Verlust). Dazu kommen fünf Aufgaben, die bisher im Lernpfad standen.',
   ['m1-pk-gz-strich', 'm1-pk-gz-punkt', 'm1-pk-gz-reihe', 'm1-pk-gz-lift', 'm1-pk-gz-einsetzen', 'm1-pk-gz-zuord', 'm1-gz1-konto', 'm1-gz2-abo', 'm1-gz3-einsetzen', 'm1-gz-st-serie', 'm1-pk-gz-2aus5', 'm1-pk-gz-differenz', 'm1-gz-st-summe', 'm1-pk-gz-t2']),
  ('bruch', 'Brüche und Dezimalzahlen',
   'Hausübung für etwa eine Woche: Kürzen, vier Rechenarten und Dezimalzahlen in Serien, Kochen für Gäste, Arbeitszeit, eine Typ-1-Aufgabe und zwei Typ-2-Aufgaben (Arbeitsweg, Tankanzeige). Dazu kommen fünf Aufgaben, die bisher im Lernpfad standen.',
   ['m1-pk-br-kuerzen', 'm1-pk-br-strich', 'm1-pk-br-punkt', 'm1-pk-br-dezimal', 'm1-pk-br-kochen', 'm1-pk-br-stunden', 'm1-pk-br-zuord', 'm1-br1-zwoelftel', 'm1-br1-teil', 'm1-br2-torte', 'm1-br-st-serie', 'm1-pk-br-2aus5', 'm1-pk-br-rest', 'm1-pk-br-tank', 'm1-br-st-kurs']),
  ('mengen', 'Zahlenmengen',
   'Hausübung für etwa eine Woche: Zahlen einordnen, Mitte und Zahlengerade, Zahlen abzählen, drei Typ-1-Aufgaben nach Art der Matura und zwei Typ-2-Aufgaben (Fliesen, drei Zahlen hintereinander). Dazu kommen zwei Aufgaben, die bisher im Lernpfad standen.',
   ['m1-pk-zm-einordnen', 'm1-pk-zm-ordnen', 'm1-pk-zm-mitte', 'm1-pk-zm-zaehlen', 'm1-pk-zm-zuord', 'm1-pk-zm-mengen', 'm1-pk-zm-liegt', 'm1-zm-st-rational', 'm1-zm-st-ausdruck', 'm1-pk-zm-fliesen', 'm1-pk-zm-ungerade']),
  ('prozent', 'Prozentrechnen',
   'Hausübung für etwa eine Woche: Kopfrechnen, Teil und Ganzes, Faktoren, Benzinpreis, Umsatzsteuer, zwei Typ-1-Aufgaben und zwei Typ-2-Aufgaben (Miete und Einkommen, Mitglieder eines Vereins). Dazu kommen drei Aufgaben, die bisher im Lernpfad standen.',
   ['m1-pk-pr-serie', 'm1-pk-pr-tabelle', 'm1-pk-pr-faktor', 'm1-pk-pr-erde', 'm1-pk-pr-benzin', 'm1-pk-pr-steuer', 'm1-pr1-serie', 'm1-pk-pr-zuord', 'm1-pk-pr-2aus5', 'm1-pr-st-kleid', 'm1-pr-st-flug', 'm1-pk-pr-miete', 'm1-pk-pr-verein']),
  ('terme', 'Terme aufstellen und vereinfachen',
   'Hausübung für etwa eine Woche: zwei Serien zum Umformen, Terme aufstellen, Werte einsetzen, E-Bike ausborgen, Zaun um ein Grundstück, zwei Typ-1-Aufgaben und zwei Typ-2-Aufgaben (Kosten für ein Fest, Zahlen im Kalender). Dazu kommen fünf Aufgaben, die bisher im Lernpfad standen.',
   ['m1-pk-te-serie', 'm1-pk-te-klammer', 'm1-pk-te-text', 'm1-pk-te-einsetzen', 'm1-pk-te-rad', 'm1-pk-te-zaun', 'm1-te1-zuord', 'm1-te3-fehler', 'm1-pk-te-zuord', 'm1-pk-te-2aus5', 'm1-te2-luecke', 'm1-te-st-positiv', 'm1-te-st-museum', 'm1-pk-te-fest', 'm1-pk-te-kalender']),
  ('gleichungen', 'Lineare Gleichungen lösen',
   'Hausübung für etwa eine Woche: Gleichungen lösen in vier Serien, Klammern und Brüche, Umfang eines Teppichs, eine Typ-1-Aufgabe und zwei Typ-2-Aufgaben (Regentonnen, Nebenjobs). Dazu kommen fünf Aufgaben, die bisher im Lernpfad standen.',
   ['m1-pk-gl-serie', 'm1-pk-gl-zwei', 'm1-pk-gl-seiten', 'm1-pk-gl-klammer', 'm1-pk-gl-bruch', 'm1-pk-gl-rechteck', 'm1-gl2-minus', 'm1-gl2-rad', 'm1-pk-gl-zuord', 'm1-gl3-aequi', 'm1-gl-st-aequiv', 'm1-gl-st-koerper', 'm1-pk-gl-tonnen', 'm1-pk-gl-jobs']),
  ('textaufgaben', 'Textaufgaben mit Gleichungen',
   'Hausübung für etwa eine Woche: Zahlenrätsel, Terme aufstellen, Miete aufteilen, Alter, Weg und Zeit, Einholen, zwei Typ-1-Aufgaben und zwei Typ-2-Aufgaben (Ausflug, Wandern). Dazu kommen vier Aufgaben, die bisher im Lernpfad standen.',
   ['m1-pk-tx-raetsel', 'm1-pk-tx-terme', 'm1-pk-tx-teilen', 'm1-pk-tx-alter', 'm1-pk-tx-weg', 'm1-pk-tx-einholen', 'm1-tx1-preis', 'm1-pk-tx-zuord', 'm1-pk-tx-2aus5', 'm1-tx2-spaeter', 'm1-tx-st-rad', 'm1-tx-st-sport', 'm1-pk-tx-ausflug', 'm1-pk-tx-wandern']),
  ('winkel', 'Winkel, Dreiecke und Vierecke',
   'Hausübung für etwa eine Woche: Punkte verschieben, Winkel in Dreiecken und Vierecken, Winkel auf der Uhr, Fachwörter, eine Typ-1-Aufgabe und eine Typ-2-Aufgabe (Dreieck im Koordinatensystem). Dazu kommen vier Aufgaben, die bisher im Lernpfad standen.',
   ['m1-pk-wi-punkte', 'm1-pk-wi-dreieck', 'm1-pk-wi-viereck', 'm1-pk-wi-uhr', 'm1-pk-wi-gleichung', 'm1-pk-wi-zuord', 'm1-wi1-zeichen', 'm1-wi3-ecke', 'm1-pk-wi-2aus5', 'm1-wi-st-aussagen', 'm1-wi-st-koord', 'm1-pk-wi-koord']),
  ('flaechen', 'Flächen berechnen mit Formeln',
   'Hausübung für etwa eine Woche: Flächen in Serie, rückwärts rechnen, Zimmer ausmalen, Hof pflastern, zwei Typ-1-Aufgaben und eine Typ-2-Aufgabe (Acker teilen). Dazu kommen drei Aufgaben, die bisher im Lernpfad standen.',
   ['m1-pk-fl-serie', 'm1-pk-fl-rueck', 'm1-pk-fl-wand', 'm1-pk-fl-hoehe', 'm1-pk-fl-hof', 'm1-fl2-boden', 'm1-pk-fl-zuord', 'm1-pk-fl-2aus5', 'm1-fl-st-aendern', 'm1-fl-st-rahmen', 'm1-pk-fl-acker']),
]
PAKETE.append({'id': 'pk-m1-start', 'm': 1, 'v': 1, 'neu': 'Neu: Startcheck für M1.', 'titel': 'Startcheck M1 (freiwillig)',
               'beschr': 'Zehn kurze Aufgaben aus dem ganzen Modul, etwa 15 Minuten, zum Einschätzen und nicht zum Benoten. Bei jeder Lösung steht, wo das Thema wiederholt wird. Vorwissen ist nicht nötig.',
               'aufgaben': ['m1-sc-ganz', 'm1-sc-reihe', 'm1-sc-bruch', 'm1-sc-dezimal', 'm1-sc-prozent', 'm1-sc-term', 'm1-sc-gleichung', 'm1-sc-text', 'm1-sc-rechteck', 'm1-sc-winkel']})
for _kurz, _titel, _zus, _ids in _PK_LISTE:
    PAKETE.append({'id': 'pk-m1-' + _kurz, 'm': 1, 'v': {'ganz': 4, 'terme': 2, 'gleichungen': 3, 'textaufgaben': 2, 'winkel': 2, 'flaechen': 2}.get(_kurz, 3), 'neu': ('Fassung 3: „Keine Lösung“ mit x² und x³ steht jetzt im Paket „Potenzen“ von M2. ' if _kurz == 'gleichungen' else '') + 'Neu dabei: Aufgaben, die bisher im Lernpfad standen.' + (' Bei Bruch mal Zahl und Bruch mal Bruch wird jetzt zuerst gekürzt.' if _kurz == 'bruch' else ''), 'titel': 'Übung: ' + _titel,
                   'beschr': 'Passt zum Lernpfad „' + _titel + '“. ' + _zus, 'aufgaben': _ids})
