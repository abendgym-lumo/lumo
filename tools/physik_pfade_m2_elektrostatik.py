"""Physik Modul 2, Themengebiet Elektrostatik: Lernpfade „Ladung, Influenz und Coulombkraft“ und „Elektrisches Feld und Kondensator“.
Fassung vom 31.12.2026: Animation → Zahlen → Formel, Werte und Rechnungen Zeile für Zeile, Zeichnungen, Übungen mit Diagrammen.
Aufgaben ph2-es-*. Animationen konfetti, zeigerspiel, coulombkurve, voltrennen, oelschweben (ph500v.js)."""
from physik_pfade_lib import Bau
B = Bau(2)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# ELEKTROSTATIK 1: Ladung, Influenz und Coulombkraft
# =====================================================================================================================
T('Warum springt das Konfetti aufs Lineal?', """**Reib ein Plastiklineal am Wollpullover und halte es über Konfetti: Die Schnipsel springen hoch. Das Konfetti ist aber gar nicht geladen. Warum wird es angezogen?** Was glaubst du?

[[Animation konfetti]]

[[Klick]]

| | nach dem Reiben |
| Lineal | [[+]] Elektronen zu viel: **negativ** |
| Wolle | [[+]] Elektronen fehlen: **positiv** |
| zusammen | [[+]] gleich viel Ladung wie vorher |

[[Klick]]

Reiben erzeugt also keine Ladung. Es **trennt** sie nur.

[[Klick]]

**Mini-Experiment:** Halte das geriebene Lineal auch neben einen dünnen Wasserstrahl oder neben eine leere Dose.""")

T('Wie viele Elektronen sind das?', """**Das Lineal trägt −16 Nanocoulomb. Wie viele Elektronen hat es zu viel?** Schätze zuerst.

[[Klick]]

| Ladung | Wert |
| Lineal | [[+]] 16 nC = 16 · 10⁻⁹ C |
| ein Elektron | [[+]] 1,6 · 10⁻¹⁹ C |

~ n = [[Q | e]] [[+]] = [[16 · 10⁻⁹ | 1,6 · 10⁻¹⁹]] [[+]] = 10¹¹

Hundert Milliarden, und trotzdem nur ein winziger Teil aller Elektronen im Lineal.

[[Klick]]

> **Elektrische Ladung:**
> ~ Q = n · e
> | Begriff | Bedeutung |
> | Einheit | 1 A · s = 1 C (Coulomb) |
> | Elementarladung | e = 1,6 · 10⁻¹⁹ C, die kleinste freie Ladung |
> | Ladungserhaltung | Ladung kann man trennen und ausgleichen, nie erzeugen |
> | gleiche Vorzeichen | stoßen einander ab |
> | verschiedene Vorzeichen | ziehen einander an |
> **In Worten:** Je mehr Elektronen zu viel oder zu wenig, desto größer die Ladung.

[[Klick]]

**Kennst du:** Du gehst über den Teppich, greifst zur Türklinke und bekommst einen Schlag. Deine Sohlen haben gerieben, dein Körper hat einige tausend Volt. An der Klinke gleicht sich das aus.""")

T('Influenz: Neutrales wird angezogen', """**Was macht das Lineal im Inneren eines neutralen Körpers?**

[[Klick]]

[[Bild ph-dipol]]

| Material | Was passiert? |
| Metall | [[+]] freie Elektronen wandern weg |
| Isolator | [[+]] jedes Atom verschiebt sich ein wenig: **Dipol** |
| beide | [[+]] Plus ist näher am Lineal |

[[Klick]]

Nahe Ladungen spüren die größere Kraft. Darum gewinnt die Anziehung.

[[Klick]]

> **Influenz:** Ein geladener Körper verschiebt die Ladungen in einem Körper in seiner Nähe. Darum zieht er auch **Neutrales** an.

[[Klick]]

Wassermoleküle sind schon von sich aus Dipole. Deshalb biegt sich der Wasserstrahl so deutlich.""")

T('Das Elektroskop', """**Mit dem Elektroskop kann man Ladung sehen. Schlägt der Zeiger auch aus, wenn der Stab nur in die Nähe kommt?** Was glaubst du?

[[Animation zeigerspiel]]

[[Klick]]

| | Ausschlag | nachher |
| Stab nur nähern | [[+]] ja | [[+]] geht zurück |
| Stab berührt | [[+]] ja | [[+]] bleibt |
| Metalllöffel | [[+]] verschwindet | [[+]] entladen |
| trockenes Holz | [[+]] bleibt | [[+]] Isolator! |

[[Klick]]

**Warum schlägt der Zeiger aus?** Stab und Zeiger sind gleich geladen und stoßen einander ab.

[[Klick]]

**Uranerz daneben:** Der Ausschlag sinkt langsam, weil die Strahlung die Luft leitend macht. So fand Victor Franz Hess 1912 im Ballon die **kosmische Strahlung**: In 5 km Höhe entluden sich seine Elektroskope schneller als am Boden. Dafür bekam der Österreicher den Nobelpreis.""")

A('Übung 1: Ladung und Influenz', ['ph2-es-reiben-luecke', 'ph2-es-elektroskop-mc'])

T('Wie stark ist die Kraft?', """**Zwei geladene Kugeln stoßen einander ab. Doppelter Abstand, halbe Kraft?** Was glaubst du?

[[Animation coulombkurve]]

[[Klick]]

| Abstand | Kraft |
| 1 cm | [[+]] 36 mN |
| 2 cm | [[+]] 9 mN |
| 3 cm | [[+]] 4 mN |
| 6 cm | [[+]] 1 mN |

[[Klick]]

Doppelter Abstand: ein **Viertel**. Dreifacher Abstand: ein **Neuntel**. Das kennst du von der Gravitation.

[[Klick]]

**Zahlenbeispiel:** beide Kugeln 20 nC, Abstand 2 cm.

~ Q₁ = Q₂ = 2 · 10⁻⁸ C
~ r = 0,02 m
~ F = 9 · 10⁹ · [[2 · 10⁻⁸ · 2 · 10⁻⁸ | 0,02²]] [[+]] = 0,009 N [[+]] = 9 mN

[[Klick]]

> **Coulombsches Gesetz:**
> [[Skizze ph-mb-coulomb]]
> ~ F = k · [[Q₁ · Q₂ | r²]]
> | Zeichen | Bedeutung | Einheit |
> | F | Kraft | [F] = 1 N |
> | Q₁, Q₂ | die beiden Ladungen | [Q] = 1 C |
> | r | Abstand der Mittelpunkte | [r] = 1 m |
> | k | Konstante, 9 · 10⁹ | [k] = 1 N · m²/C² |
> Beide Körper spüren die gleiche Kraft.
> **In Worten:** Je größer die Ladungen und je kleiner der Abstand, desto stärker die Kraft. Doppelter Abstand: nur ein Viertel.""")

T('Coulomb gegen Newton', """**Zwei Elektronen stoßen einander elektrisch ab, und sie ziehen einander durch ihre Masse an. Wer gewinnt?** Was glaubst du?

[[Klick]]

| Kraft | Formel |
| elektrisch | [[+]] F_C = k · [[e² | r²]] |
| Gravitation | [[+]] F_G = G · [[m² | r²]] |

[[Klick]]

Dividiert man, fällt der Abstand weg:

~ [[F_C | F_G]] = [[k · e² | G · m²]] [[+]] = 4 · 10⁴²

Eine 4 mit 42 Nullen, egal wie weit sie voneinander entfernt sind!

[[Klick]]

> | | Gravitation | Coulombkraft |
> | wirkt zwischen | Massen | Ladungen |
> | Richtung | nur anziehend | anziehend oder abstoßend |
> | Stärke | winzig | riesig |
> | regiert | Planeten, Sterne | Atome, Moleküle |

[[Klick]]

**Warum spüren wir dann vor allem die Gravitation?** Weil sich Plus und Minus fast überall ausgleichen. Massen gleichen sich nie aus.""")

A('Übung 2: Coulombkraft', ['ph2-es-kurve-tab', 'ph2-es-vergleich-zuord'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Ladung | Q = n · e, e = 1,6 · 10⁻¹⁹ C; Reiben trennt Elektronen |
> | Influenz | Ladungen verschieben sich; Neutrales wird angezogen |
> | Elektroskop | Stab und Zeiger gleich geladen: Ausschlag |
> | Coulomb | F = k · [[Q₁ · Q₂ | r²]]; doppelter Abstand, ein Viertel der Kraft |
> | Vergleich | Form wie Gravitation, aber 10⁴²-mal stärker und auch abstoßend |

**Rückblick:** Das Lineal und das Konfetti: Erkläre jetzt mit dem Wort „Influenz“, warum etwas Neutrales angezogen wird.

**Weiter:** Wie „weiß“ das Konfetti, dass das Lineal da ist, ohne es zu berühren? [[Lernpfad: Elektrisches Feld und Kondensator]].""")

A('Selbsttest', ['ph2-es-st-ladung', 'ph2-es-st-luecke', 'ph2-es-st-stellung-mc'])

PF('ladung', 'Ladung, Influenz und Coulombkraft',
   'Lineal und Konfetti: Ladung und Elementarladung, Influenz, Elektroskop, Coulombsches Gesetz, Vergleich mit der Gravitation.',
   'Elektrostatik')
PK('ladung', 'Ladung, Influenz und Coulombkraft', ['ph2-es-lineal', 'ph2-pk-es-elektronen', 'es-coulomb', 'ph2-pk-es-coulomb', 'ph2-pk-es-abstand-tab', 'ph2-es-elektronenpaar-tab', 'ph2-pk-es-influenz-mc', 'ph2-pk-es-zuord', 'ph2-pk-es-luecke', 'ph2-pk-es-stellung-mc'], 'Elektrostatik')

# =====================================================================================================================
# ELEKTROSTATIK 2: Elektrisches Feld und Kondensator
# =====================================================================================================================
T('Wie „weiß“ das Konfetti, dass das Lineal da ist?', """**Das Lineal zieht Konfetti an, ohne es zu berühren. Wie kommt die Kraft durch die Luft?** Was glaubst du?

[[Klick]]

Faradays Idee: Eine Ladung verändert den Raum um sich herum. Sie macht ein **elektrisches Feld**. Das Konfetti spürt das Feld dort, wo es liegt.

[[Klick]]

[[Bild ph-feldbilder]]

[[Klick]]

> **Feldlinien lesen:**
> | Im Bild | Bedeutung |
> | Pfeilrichtung | Kraft auf eine **positive** Ladung, von + nach − |
> | dicht | starkes Feld |
> | gleich dicht und parallel | überall gleich stark: **homogenes Feld** |
> | mehr Linien an einer Ladung | diese Ladung ist größer |

Feldlinien schneiden einander nie, und auf Metall stehen sie senkrecht.""")

T('Wie stark ist das Feld?', """**Ein Staubkorn mit 2 nC spürt im Feld eine Kraft von 40 µN. Wie groß wäre sie bei 1 C?**

[[Klick]]

~ Q = 2 · 10⁻⁹ C
~ F = 40 · 10⁻⁶ N
~ E = [[F | Q]] [[+]] = [[40 · 10⁻⁶ N | 2 · 10⁻⁹ C]] [[+]] = 20 000 N/C

[[Klick]]

> **Elektrische Feldstärke:** Kraft pro Coulomb.
> ~ E = [[F | Q]]
> ~ F = Q · E
> | Zeichen | Bedeutung | Einheit |
> | E | elektrische Feldstärke | [E] = 1 N/C |
> | F | Kraft | [F] = 1 N |
> | Q | Ladung | [Q] = 1 C |
> **In Worten:** Je stärker das Feld und je größer die Ladung, desto größer die Kraft.

Dasselbe kennst du von der Schwerkraft: Rund 10 N/kg ist die Kraft pro Kilogramm.

[[Klick]]

| Feld | Stärke |
| zwischen zwei Platten | [[+]] überall gleich |
| um eine Punktladung | [[+]] E = k · [[Q | r²]], nimmt nach außen schnell ab |""")

T('Spannung: der elektrische Höhenunterschied', """**Eine Masse hochheben kostet Arbeit. Eine Ladung gegen das Feld schieben auch.**

[[Klick]]

[[Bild ph-schubsen]]

| | Schwerkraft | Feld |
| Kraft | m · g | [[+]] Q · E |
| Weg | h | [[+]] d |
| Arbeit | m · g · h | [[+]] Q · E · d |

[[Klick]]

Der Teil E · d heißt **Spannung** U. Dann bleibt:

~ W = Q · ⟦E · d⟧ [[+]] = Q · ⟦U⟧

[[Klick]]

**Zahlenbeispiel:** Platten im Abstand 2 cm an 1000 V, Ladung 2 µC.

~ U = 1000 V
~ d = 0,02 m
~ E = [[U | d]] [[+]] = [[1000 V | 0,02 m]] [[+]] = 50 000 V/m
~ W = Q · U [[+]] = 2 · 10⁻⁶ · 1000 [[+]] = 0,002 J

[[Klick]]

> **Spannung:** Arbeit pro Ladung.
> ~ U = [[W | Q]]
> Im homogenen Feld:
> ~ U = E · d
> | Zeichen | Bedeutung | Einheit |
> | U | Spannung | [U] = 1 J/C = 1 V (Volt) |
> | W | Arbeit | [W] = 1 J |
> | E | Feldstärke | [E] = 1 V/m = 1 N/C |
> | d | Abstand der Platten | [d] = 1 m |
> **In Worten:** Je stärker das Feld und je länger der Weg entlang der Feldlinien, desto größer die Spannung.
> Alle Punkte mit gleicher Spannung bilden eine **Äquipotentialfläche**, wie eine Höhenschichtlinie im Gebirge.

[[Klick]]

**Schönes Wetter:** Zwischen Boden und Luft liegen rund 130 V pro Meter. Du spürst nichts davon, weil dein Körper leitet.""")

T('Teilchen beschleunigen: das Elektronvolt', """**Ein Elektron und ein schweres Xenon-Ion durchlaufen beide 1000 V. Wer hat am Ende mehr Energie?** Was glaubst du?

[[Animation voltrennen]]

[[Klick]]

| Spannung | Energie |
| 0 V | [[+]] 0 eV |
| 500 V | [[+]] 500 eV |
| 1000 V | [[+]] 1000 eV |

Beide haben gleich viel, denn beide tragen eine Elementarladung.

[[Klick]]

> **Elektronvolt:** Energie, die ein Teilchen mit einer Elementarladung bei 1 V gewinnt.
> ~ 1 eV = 1,6 · 10⁻¹⁹ J
> **In Worten:** Je größer die Spannung, desto mehr Energie bekommt das Teilchen: 1000 V geben einem Elektron 1000 eV.

[[Klick]]

**Ionentriebwerk einer Raumsonde:** Wie schnell fliegt das Xenon-Ion hinaus?

~ E_kin = 1000 eV [[+]] = 1,6 · 10⁻¹⁶ J
~ m = 2,2 · 10⁻²⁵ kg
~ E_kin = [[m · v² | 2]]
~ v = √([[2 · E_kin | m]]) [[+]] ≈ 38 000 m/s [[+]] = 38 km/s

[[Klick]]

Rund zehnmal so schnell wie das Gas einer normalen Rakete. Das leichte Elektron schafft bei gleicher Energie fast 19 000 km/s.""")

A('Übung 1: Feld und Spannung', ['ph2-es-verlauf-tab', 'ph2-es-filter-tab'])

T('Millikan: ein Tröpfchen schwebt', """**Wie misst man die Ladung eines einzelnen Elektrons?** Robert Millikan ließ 1909 winzige Öltröpfchen zwischen zwei Platten schweben.

[[Animation oelschweben]]

[[Klick]]

| Tröpfchen | schwebt bei | Ladung |
| 1 | [[+]] 500 V | [[+]] 3,2 · 10⁻¹⁹ C |
| 2 | [[+]] 250 V | [[+]] 6,4 · 10⁻¹⁹ C |
| 3 | [[+]] 200 V | [[+]] 8,0 · 10⁻¹⁹ C |

[[Klick]]

**So rechnet man Tröpfchen 1:** Beim Schweben sind beide Kräfte gleich groß.

~ m = 1,6 · 10⁻¹⁵ kg
~ d = 0,01 m
~ U = 500 V
~ Q · [[U | d]] = m · g
~ Q = [[m · g · d | U]] [[+]] = [[1,6 · 10⁻¹⁴ · 0,01 | 500]] [[+]] = 3,2 · 10⁻¹⁹ C

[[Klick]]

**Was fällt auf?** 3,2 und 6,4 und 8,0 sind das 2-, 4- und 5-Fache von 1,6. Dazwischen kommt nichts vor.

[[Klick]]

> **Millikan-Versuch:** Ladung gibt es nur in ganzen Portionen. Die kleinste Portion ist die **Elementarladung** e = 1,6 · 10⁻¹⁹ C.""")

T('Der Kondensator', """**Ein Blitzgerät lädt sekundenlang auf und gibt alles in einer Tausendstelsekunde ab. Wo steckt die Ladung inzwischen?**

[[Klick]]

> **Kondensator:** zwei Metallflächen mit einem Isolator dazwischen. Er speichert Ladung.
> ~ Q = C · U
> | Zeichen | Bedeutung | Einheit |
> | C | Kapazität | [C] = 1 C/V = 1 F (Farad) |
> | Q | Ladung | [Q] = 1 C (Coulomb) |
> | U | Spannung | [U] = 1 V |
> **In Worten:** Je größer die Kapazität und je höher die Spannung, desto mehr Ladung.

[[Klick]]

[[Bild ph-kapaz]]

| Änderung | Kapazität |
| doppelte Fläche | [[+]] doppelt so groß |
| halber Abstand | [[+]] doppelt so groß |
| Isolator dazwischen | [[+]] größer |

[[Klick]]

| Gerät | Aufgabe des Kondensators |
| Blitzgerät, Defibrillator | [[+]] langsam laden, blitzschnell entladen |
| Netzteil | [[+]] Spannung glätten |
| Touchscreen | [[+]] dein Finger ist die zweite Platte |""")

T('Käfig und Spitze', """**Warum bricht das Telefonat im Lift ab?** Was glaubst du?

[[Klick]]

Die Liftkabine ist aus Metall. Ihre freien Elektronen verschieben sich so lange, bis **innen kein Feld** mehr übrig ist.

> **Faradayscher Käfig:** Eine geschlossene Metallhülle schirmt elektrische Felder ab. Ein Gitter reicht.

Das nützt man auch: Gitter in der Mikrowellentür, Karosserie des Autos bei Gewitter.

[[Klick]]

**Und an einer Spitze?** Dort drängen sich die Feldlinien zusammen.

[[Bild ph-spitze]]

| An der Spitze | Was passiert? |
| Feld | [[+]] am stärksten |
| Luft | [[+]] wird leitend |
| Elmsfeuer | [[+]] Mastspitzen leuchten vor dem Gewitter |
| Blitzableiter | [[+]] Spitze + dicke Erdleitung |""")

T('Gewitter im Freien', """**Ein Gewitter überrascht dich auf der Wiese. Hinlegen, weitergehen oder hocken?** Was glaubst du?

[[Klick]]

[[Bild ph-schritt]]

Schlägt ein Blitz ein, fließt der Strom durch den Boden nach allen Seiten weg. Nach außen wird die Spannung kleiner.

| Haltung | Spannung zwischen den Füßen |
| großer Schritt | [[+]] groß, Strom durch den Körper |
| Füße zusammen | [[+]] fast null |

[[Klick]]

> **Schrittspannung:** In die Hocke gehen, Füße zusammen, nicht hinlegen, weg von einzelnen Bäumen. Am besten ins Auto.

[[Klick]]

Kühe trifft es öfter: Zwischen ihren Vorder- und Hinterbeinen liegen zwei Meter.""")

A('Übung 2: Anwendungen', ['ph2-es-alufolie-mc', 'ph2-es-elmsfeuer-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Feldstärke | E = [[F | Q]] in N/C = V/m; Feldlinien von + nach −, dicht heißt stark |
> | homogenes Feld | zwischen zwei Platten überall gleich; U = E · d |
> | Spannung | U = [[W | Q]], „elektrischer Höhenunterschied“ |
> | Elektronvolt | 1 eV = 1,6 · 10⁻¹⁹ J |
> | Millikan | Ladung nur in Portionen von e = 1,6 · 10⁻¹⁹ C |
> | Kondensator | Q = C · U; C wächst mit der Fläche und bei kleinem Abstand |
> | Käfig, Spitze | Metallhülle innen feldfrei; Feld an Spitzen stark |

**Rückblick:** Wie „weiß“ das Konfetti, dass das Lineal da ist? Antworte mit dem Wort „Feld“.""")

A('Selbsttest', ['ph2-es-millikan-mc', 'ph2-es-st-luecke2', 'ph2-es-st-stellung2-mc'])

PF('feld', 'Elektrisches Feld und Kondensator',
   'Feldlinien, Feldstärke und Spannung, Elektronvolt und Ionentriebwerk, Millikan-Versuch, Kondensator, Faraday-Käfig, Spitzenwirkung und Schrittspannung.',
   'Elektrostatik')
PK('feld', 'Elektrisches Feld und Kondensator', ['es-feldlinien', 'ph2-es-st-feld', 'ph2-pk-es-feldstaerke', 'ph2-pk-es-platten-tab', 'ph2-es-ionen', 'ph2-pk-es-proton', 'es-kondensator', 'ph2-pk-es-kondensator-mc', 'ph2-pk-es-klammer-zuord', 'ph2-pk-es-klick', 'ph2-pk-es-stellung2-mc'], 'Elektrostatik')

PFADE, PAKETE = B.PFADE, B.PAKETE
