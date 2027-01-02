"""Physik Modul 2, Themengebiet Atom- und Quantenphysik: Lernpfade „Quantensprünge und Fotoeffekt“ und
„Welle oder Teilchen? Doppelspalt und Materiewellen“ (31.12.2026, neu gestaltet: Zahlen vor der Formel, Zeichnungen, Tabellen schrittweise).
Aufgaben ph2-qu-*, dazu die vorhandenen at-*. Animationen flammenfarbe, quantensprung, photonpasst, zinkplatte, fotobilanz, ekinlinie, einzelphotonen, eingesperrt, tunnelwurf.
Bilder ph-termschema, ph-mb-foto, ph-ekin-f, ph-solar, ph-dualbild, ph-broglie, ph-tunnel."""
from physik_pfade_lib import Bau
B = Bau(2)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# QUANTEN 1: Quantensprünge und Fotoeffekt
# =====================================================================================================================
T('Warum leuchtet Feuerwerk rot, grün, gelb?', """**Was glaubst du?** Eine Glühbirne, eine Neonröhre und eine Natriumlampe: Zerlegt man ihr Licht mit einem Gitter, sehen alle drei Spektren gleich aus, nur verschieden hell. Stimmt das?

[[Animation flammenfarbe]]

[[Klick]]

Nein. Die Glühbirne gibt einen lückenlosen Regenbogen. Leuchtende Gase senden nur einzelne **Linien** aus:

| Element | Farbe im Feuerwerk |
| Strontium | [[+]] rot |
| Barium | [[+]] grün |
| Natrium | [[+]] gelb |
| Kupfer | [[+]] blau |

**Warum nur bestimmte Farben?** Die Antwort steckt im Atom.""")

T('Das Atom, das es nicht geben dürfte', """**Rutherford 1911:** Das Atom hat einen winzigen positiven Kern, außen sind die Elektronen. Aber ein kreisendes Elektron müsste strahlen und dabei Energie verlieren.

[[Animation quantensprung]]

[[Klick]]

Nach der klassischen Physik wäre jedes Atom nach 0,000 000 01 s kaputt. **Bohr** stellte 1913 neue Regeln auf:

> **Bohr’sche Postulate**
> **1.** Elektronen gibt es nur auf **erlaubten Bahnen**. Dort strahlen sie nicht.
> **2.** Jede Bahn hat eine feste Energie, ein **Energieniveau** E₁, E₂, E₃ …
> **3.** Beim **Quantensprung** wird der Unterschied als **Photon** abgegeben oder aufgenommen.

Heute weiß man: Feste Bahnen gibt es nicht. Die Energieniveaus schon, man kann sie messen.""")

T('Welche Farbe hat ein Sprung?', """**Beim Wasserstoff kennt man die Stufen genau.** Die Energien sind negativ, weil das Elektron gebunden ist. Bei 0 eV ist es frei.

[[Bild ph-termschema]]

**Sprung von Stufe 5 auf Stufe 2:**

~ E₅ = −0,54 eV
~ E₂ = −3,4 eV
~ ΔE = −0,54 − (−3,4) [[+]] = 2,86 eV

[[Klick]]

**In Joule umrechnen.** 1 Elektronvolt (eV) sind 1,6 · 10⁻¹⁹ J:

~ ΔE = 2,86 · 1,6 · 10⁻¹⁹ J [[+]] = 4,58 · 10⁻¹⁹ J

**Frequenz und Wellenlänge** des Photons, mit E = h · f:

~ f = [[ΔE | h]] [[+]] = [[4,58 · 10⁻¹⁹ J | 6,63 · 10⁻³⁴ J·s]] [[+]] = 6,9 · 10¹⁴ Hz
~ λ = [[c | f]] [[+]] = [[3 · 10⁸ m/s | 6,9 · 10¹⁴ Hz]] [[+]] = 434 nm

Das ist die violette Linie.

[[Klick]]

> **Energie des Photons beim Quantensprung**
> ~ ΔE = h · f = [[h · c | λ]]
> h = 6,63 · 10⁻³⁴ J·s ist das **Planck’sche Wirkungsquantum**.
> **In Worten:** Doppelter Energiesprung: halbe Wellenlänge. Große Sprünge geben blaues Licht und UV, kleine rotes Licht und Infrarot.

[[Klick]]

**Schneller geht es** mit h · c = 1240 eV · nm:

~ λ = [[1240 | ΔE]] [[+]] = [[1240 | 2,86]] [[+]] = 434 nm

| Sprung | ΔE in eV | λ in nm | Farbe |
| 5 → 2 | [[+]] 2,86 | [[+]] 434 | [[+]] violett |
| 4 → 2 | [[+]] 2,55 | [[+]] 486 | [[+]] blaugrün |
| 3 → 2 | [[+]] 1,89 | [[+]] 656 | [[+]] rot |
| 2 → 1 | [[+]] 10,2 | [[+]] 122 | [[+]] UV, unsichtbar |

Sichtbare Photonen haben 1,6 eV (rot) bis 3,3 eV (violett).

**Für Interessierte:** Alle Stufen des Wasserstoffs in einer Formel:

~ E_n = −[[13,6 eV | n²]]

Die Linien heißen nach ihren Entdeckern Balmer (auf Stufe 2), Lyman (auf Stufe 1) und Paschen (auf Stufe 3).""")

T('Welches Photon wird geschluckt?', """**Jetzt umgekehrt:** Licht trifft auf ein Wasserstoffatom. Reicht es, wenn das Photon genug Energie hat?

[[Animation photonpasst]]

[[Klick]]

| Photon | was passiert |
| 10,2 eV | [[+]] passt genau von Stufe 1 auf Stufe 2: wird geschluckt |
| 11 eV | [[+]] passt zu keinem Sprung: geht durch |
| über 13,6 eV | [[+]] Elektron wird frei (**Ionisation**), der Rest ist Bewegungsenergie |

[[Klick]]

Ein Gas schluckt also genau die Farben, die es selbst aussenden kann.

[[Bild ph-spektren]]

| Spektrum | woher |
| kontinuierlich | [[+]] glühende feste Körper, dichte Gase: Glühdraht |
| Emission, helle Linien | [[+]] leuchtendes dünnes Gas: Neonröhre, Polarlicht |
| Absorption, dunkle Linien | [[+]] weißes Licht durch kühles Gas: Sonne |

> **Fingerabdruck der Elemente**
> Helle und dunkle Linien liegen bei jedem Element an **denselben Stellen**.
> So erkennt man, woraus ein Stern besteht, auch aus vielen Lichtjahren Entfernung.""")

A('Übung 1: Niveaus und Linien', ['ph2-qu-stufen-tab', 'ph2-qu-absorption-mc'])

T('Licht schlägt Elektronen heraus', """**Was glaubst du?** Eine negativ geladene Zinkplatte entlädt sich im UV-Licht sofort. Mit einer sehr hellen roten Lampe müsste es dann erst recht gehen?

[[Animation zinkplatte]]

[[Klick]]

**Hallwachs 1888:**

| Versuch | Ergebnis |
| rotes Licht, sehr hell | [[+]] nichts, auch nach Stunden nicht |
| UV, schwach | [[+]] entlädt sich sofort |
| UV durch eine Glasscheibe | [[+]] nichts, Glas schluckt UV |
| Platte positiv geladen | [[+]] nichts, die Elektronen werden zurückgeholt |

> **Fotoeffekt**
> Licht löst Elektronen aus einem Metall.
> Ob das passiert, entscheidet die **Frequenz**, nicht die Helligkeit.

[[Klick]]

**Für das Wellenmodell ist das ein Rätsel** (Lenard 1902):

| Änderung | Eine Welle müsste … | Man beobachtet … |
| helleres Licht | [[+]] schnellere Elektronen geben | [[+]] mehr Elektronen, gleich schnell |
| sehr schwaches Licht | [[+]] die Platte erst „aufladen“ | [[+]] Elektronen kommen sofort |
| höhere Frequenz | [[+]] nichts ändern | [[+]] schnellere Elektronen |""")

T('Einsteins Erklärung: ein Photon, ein Elektron', """**Einstein 1905:** Licht kommt in Portionen, den **Photonen**. Ein Photon trifft ein Elektron und gibt ihm seine ganze Energie. Sparen geht nicht: Viele schwache Photonen helfen nicht.

[[Animation fotobilanz]]

[[Klick]]

**Violettes Licht (400 nm) auf Kalium:**

~ W_A = 2,3 eV
~ E = [[1240 | 400]] [[+]] = 3,1 eV
~ E_kin = 3,1 − 2,3 [[+]] = 0,8 eV

W_A ist die **Austrittsarbeit**: So viel Energie kostet es, das Elektron aus dem Metall zu holen.

[[Klick]]

**Wie schnell ist das Elektron?** (m = 9,11 · 10⁻³¹ kg)

~ E_kin = 0,8 · 1,6 · 10⁻¹⁹ J [[+]] = 1,28 · 10⁻¹⁹ J
~ v = √([[2 · E_kin | m]]) [[+]] = √([[2 · 1,28 · 10⁻¹⁹ | 9,11 · 10⁻³¹]]) [[+]] = 5,3 · 10⁵ m/s

Das sind 530 km in einer Sekunde.

[[Klick]]

> **Energiebilanz beim Fotoeffekt**
> [[Skizze ph-mb-foto]]
> ~ h · f = W_A + E_kin
> **Grenze:** Das Photon hat gerade noch genug Energie, E_kin = 0.
> ~ h · f_min = W_A
> Unter der **Grenzfrequenz** f_min kommt nie ein Elektron, egal wie hell das Licht ist.
> **In Worten:** Ein Teil der Photonenenergie löst das Elektron heraus, der Rest wird Bewegungsenergie.

[[Klick]]

**Bis zu welcher Wellenlänge klappt es bei Kalium?**

~ λ_max = [[1240 | W_A]] [[+]] = [[1240 | 2,3]] [[+]] = 540 nm

| Metall | W_A in eV | λ_max in nm | Farbe |
| Cäsium | 2,1 | [[+]] 590 | [[+]] gelb |
| Kalium | 2,3 | [[+]] 540 | [[+]] grün |
| Zink | 4,3 | [[+]] 290 | [[+]] UV |
| Silber | 4,7 | [[+]] 260 | [[+]] UV |

Dafür bekam Einstein den Nobelpreis 1921, nicht für die Relativitätstheorie.""")

T('Das Diagramm zum Fotoeffekt', """**Was passiert, wenn man die Frequenz langsam erhöht?** Die Energie der Elektronen misst man mit einer Gegenspannung U: Kommt gerade kein Elektron mehr an, ist E_kin = e · U.

[[Animation ekinlinie]]

[[Klick]]

**Wie steil ist die Gerade?** Werte für Kalium:

| f in 10¹⁴ Hz | 5,6 | 10 | 15 |
| E_kin in eV | [[+]] 0 | [[+]] 1,8 | [[+]] 3,9 |

~ Δf = 15 · 10¹⁴ − 10 · 10¹⁴ [[+]] = 5 · 10¹⁴ Hz
~ ΔE = 3,9 − 1,8 [[+]] = 2,1 eV [[+]] = 3,36 · 10⁻¹⁹ J
~ k = [[ΔE | Δf]] [[+]] = [[3,36 · 10⁻¹⁹ J | 5 · 10¹⁴ Hz]] [[+]] = 6,7 · 10⁻³⁴ J·s

Das ist h! Genauer gemessen: 6,63 · 10⁻³⁴ J·s.

[[Klick]]

**Vergleich mit y = k · x + d:**

[[Bild ph-ekin-f]]

~ E_kin = h · f − W_A

| im Diagramm | Bedeutung |
| Steigung k | [[+]] h, für jedes Metall gleich |
| Schnittpunkt mit der f-Achse | [[+]] Grenzfrequenz f_min |
| Verlängerung bis zur E-Achse | [[+]] −W_A |

> **E_kin-f-Diagramm**
> Alle Metalle geben **parallele** Geraden mit der Steigung **h**.
> Je größer die Austrittsarbeit, desto weiter rechts beginnt die Gerade.""")

A('Übung 2: Fotoeffekt', ['ph2-qu-gerade-tab', 'ph2-pk-qu-scheinwerfer-mc'])

T('Vom Fotoeffekt zur Solarzelle', """**Was macht das Balkonkraftwerk mit den Photonen?** Fast dasselbe wie Einsteins Metallplatte. Nur bleibt das Elektron im Material, es wird dort frei beweglich: **innerer Fotoeffekt**.

[[Bild ph-solar]]

**Silizium** braucht 1,1 eV:

~ λ_max = [[1240 | 1,1]] [[+]] = 1100 nm

Längeres Infrarot geht ungenutzt durch. Bei kürzeren Wellen erwärmt der Überschuss nur die Zelle. Darum kommt Silizium nie über rund 29 %, neue Dachmodule schaffen etwa 23 %. Im Labor legt man zwei oder mehr Materialien übereinander, jedes für einen anderen Teil des Lichts: 34 % (2026).

[[Klick]]

**Die LED macht es umgekehrt.** Rote LED mit 1,9 eV:

~ λ = [[1240 | 1,9]] [[+]] = 650 nm

[[Klick]]

| Gerät | Was das Licht macht |
| Handykamera | [[+]] löst in jedem Pixel Elektronen: mehr Photonen, helleres Pixel |
| Lichtschranke | [[+]] Strom fließt nur bei Licht |
| Leuchtstofflampe | [[+]] Quecksilberdampf sendet UV, die Leuchtschicht macht Licht daraus |
| Laser | [[+]] ein Photon löst den Quantensprung aus: eine genaue Kopie entsteht |

**Mini-Experiment:** Halte Tonic Water oder Textmarker unter eine UV-LED („Schwarzlicht“). Sie leuchten sichtbar: Das UV-Photon wird geschluckt, seine Energie kommt in kleineren Portionen wieder heraus.

[[Klick]]

**Sonnenbrand:** UV-B-Photonen haben über 3,9 eV. Sie schädigen das Erbgut in der Haut. Die Photonen einer Rotlichtlampe (1,8 eV) können das nicht, egal wie hell sie ist.

**Nimm Stellung:** „In der Dunkelkammer verwendet man rotes Licht, weil es so schwach ist.“ Stimmt die Begründung? Argumentiere mit der Energie pro Photon.""")

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Bohr | erlaubte Energieniveaus E₁, E₂ …; Quantensprung: ΔE = h · f |
> | Linien | Emission hell, Absorption dunkel, an denselben Stellen: Fingerabdruck |
> | Schnell gerechnet | λ in nm = 1240 / ΔE in eV |
> | Fotoeffekt | h · f = W_A + E_kin; ein Photon trifft ein Elektron |
> | Helligkeit | mehr Elektronen, aber nicht schnellere |
> | Diagramm | Steigung h, Beginn bei f_min, Verlängerung bis −W_A |
> | Anwendung | Solarzelle, Handykamera, Lichtschranke; umgekehrt: LED |

**Rückblick:** Warum hat Feuerwerk nur bestimmte Farben? Und warum passiert mit der hellen roten Lampe an der Zinkplatte nichts?

**Weiter:** Ein Photon nach dem anderen durch den Doppelspalt: [[Lernpfad: Welle oder Teilchen? Doppelspalt und Materiewellen]].""")

A('Selbsttest', ['ph2-qu-st-led', 'ph2-qu-st-luecke', 'ph2-qu-st-stellung-mc'])

PF('atom', 'Quantensprünge und Fotoeffekt',
   'Linienspektren und Bohr’sches Atommodell, Energieleiter und Farbe der Quantensprünge, Hallwachs-Versuch, Einsteins Photonen, h · f = W_A + E_kin mit Zahlen und im Diagramm, Solarzelle, LED und Laser, Stellung nehmen zur Dunkelkammer.',
   'Atom- und Quantenphysik')
PK('atom', 'Quantensprünge und Fotoeffekt', ['at-bohr', 'ph2-qu-hbeta-tab', 'ph2-pk-qu-natrium', 'ph2-pk-qu-lyman-tab', 'ph2-pk-qu-spektren-zuord', 'ph2-qu-kalium-tab', 'ph2-qu-unbekannt-tab', 'ph2-pk-qu-caesium-tab', 'ph2-pk-qu-stellung-mc'], 'Atom- und Quantenphysik')

# =====================================================================================================================
# QUANTEN 2: Welle oder Teilchen? Doppelspalt und Materiewellen
# =====================================================================================================================
T('Ein Photon nach dem anderen', """**Was glaubst du?** Man macht Laserlicht so schwach, dass immer nur **ein** Photon unterwegs ist, und schickt es durch einen Doppelspalt. Was zeigt der Schirm nach einer Stunde?

[[Animation einzelphotonen]]

| | Auf dem Schirm sieht man … |
| A | zwei helle Streifen, hinter jedem Spalt einer |
| B | viele Streifen wie bei einer Welle |
| C | gleichmäßig grau, weil einzelne Teilchen nicht interferieren |

[[Klick]]

**B stimmt.**

| Versuch | Was der Schirm zeigt |
| ein Photon | [[+]] einen Punkt, zufällig irgendwo |
| tausende Photonen | [[+]] Streifen, manche Stellen bleiben fast leer |
| ein Spalt zu | [[+]] keine Streifen |
| Weg gemessen | [[+]] keine Streifen |
| Fußbälle | [[+]] zwei Haufen, einer hinter jedem Spalt |

**Wo sind die Streifen?** Wie beim [[Lernpfad: Licht als Welle und Wärmestrahlung]]: hell bei einem Gangunterschied von 0, λ, 2λ …, dunkel bei λ/2, 3λ/2 …""")

T('Unterwegs eine Welle, am Schirm ein Teilchen', """**Wie kann ein einzelnes Photon mit sich selbst interferieren?** Max Born fand 1926 die Antwort: Die Welle sagt nicht, **wo** das Photon ist. Sie sagt, **wie wahrscheinlich** es dort ankommt.

**Ein Beispiel:** Von 1000 Photonen landen in der Mitte 100. Wie viele sind es an anderen Stellen?

| Amplitude der Welle | 1 | 0,5 | 0 |
| Amplitude² | [[+]] 1 | [[+]] 0,25 | [[+]] 0 |
| Treffer | [[+]] 100 | [[+]] 25 | [[+]] 0 |

[[Klick]]

> **Wahrscheinlichkeitsdeutung (Born)**
> Das **Quadrat der Amplitude** gibt an, wie wahrscheinlich ein Teilchen dort auftrifft.
> Der einzelne Treffer ist **zufällig**, das Muster aus vielen ist **sicher**.

Das liegt nicht an schlechten Messgeräten. Die Natur ist so.

[[Klick]]

**Wo zeigt sich welche Seite?**

| Welle | Teilchen |
| [[+]] Beugung und Interferenz | [[+]] Fotoeffekt |
| [[+]] Polarisation | [[+]] Quantensprünge im Atom |
| [[+]] beschrieben durch λ und f | [[+]] beschrieben durch E = h · f |

> **Welle-Teilchen-Dualismus**
> [[Skizze ph-dualbild]]
> Licht **breitet sich aus** wie eine Welle.
> Es wird **abgegeben und aufgenommen** wie ein Teilchen.
> Beides sind **Modelle**. Keines beschreibt das Licht allein vollständig.""")

A('Übung 1: Doppelspalt und Dualismus', ['ph2-qu-treffer-klick', 'ph2-qu-dualismus-zuord'])

T('Auch Elektronen sind Wellen', """**De Broglie drehte 1924 den Gedanken um:** Wenn Wellen Teilchen sind, sind dann Teilchen auch Wellen? Je größer der Impuls p, desto kürzer sollte die Wellenlänge sein.

**Ein Elektron, mit 100 V beschleunigt** (m = 9,11 · 10⁻³¹ kg):

~ E_kin = e · U [[+]] = 1,6 · 10⁻¹⁹ · 100 [[+]] = 1,6 · 10⁻¹⁷ J
~ v = √([[2 · E_kin | m]]) [[+]] = √([[2 · 1,6 · 10⁻¹⁷ | 9,11 · 10⁻³¹]]) [[+]] = 5,9 · 10⁶ m/s
~ p = m · v [[+]] = 5,4 · 10⁻²⁴ kg·m/s
~ λ = [[h | p]] [[+]] = [[6,63 · 10⁻³⁴ | 5,4 · 10⁻²⁴]] [[+]] = 1,2 · 10⁻¹⁰ m

Das ist ungefähr so groß wie ein Atom. Als Gitter taugt also ein Kristall!

[[Klick]]

> **De-Broglie-Wellenlänge**
> [[Skizze ph-broglie]]
> ~ λ = [[h | p]] = [[h | m · v]]
> **In Worten:** Doppelte Masse oder doppelte Geschwindigkeit: **halbe** Wellenlänge.

[[Klick]]

**Und es stimmt:**

| Jahr | Versuch |
| 1927 | [[+]] Davisson und Germer: Elektronen werden am Kristall gebeugt |
| 1961 | [[+]] Jönsson: Elektronen am Doppelspalt |
| 1989 | [[+]] Tonomura: einzeln, Punkt für Punkt |
| 1999 | [[+]] Zeilinger und Arndt in Wien: Fußball-Moleküle aus 60 Atomen |
| 2019 | [[+]] Wien: Moleküle aus 2000 Atomen |""")

T('Kann Tom durch zwei Türen gleichzeitig gehen?', """**Tom hat auch eine Wellenlänge.** Er wiegt 80 kg und geht mit 1 m/s:

~ p = 80 · 1 [[+]] = 80 kg·m/s
~ λ = [[6,63 · 10⁻³⁴ | 80]] [[+]] = 8,3 · 10⁻³⁶ m

[[Klick]]

| Objekt | λ in m | Vergleich |
| Elektron (100 V) | [[+]] 1,2 · 10⁻¹⁰ | [[+]] so groß wie ein Atom |
| Neutron im Reaktor | [[+]] 1,8 · 10⁻¹⁰ | [[+]] so groß wie ein Atom |
| Fußball-Molekül C₆₀ | [[+]] 2,8 · 10⁻¹² | [[+]] viel kleiner als ein Atom |
| Staubkorn | [[+]] 6,6 · 10⁻²² | [[+]] viel kleiner als ein Atomkern |
| Tom | [[+]] 8,3 · 10⁻³⁶ | [[+]] unvorstellbar klein |

Streifen sieht man nur, wenn die Spalte ungefähr so klein sind wie die Wellenlänge. Solche Türen gibt es nicht. Tom muss sich also für eine entscheiden.

[[Klick]]

**Kurze Wellen sind nützlich: das Elektronenmikroskop.** Was viel kleiner ist als die Wellenlänge, sieht man nicht.

| Mikroskop | kleinstes Detail | Was man sieht |
| mit Licht | [[+]] 200 nm | [[+]] Zellen, große Bakterien |
| mit Elektronen | [[+]] unter 0,1 nm | [[+]] Viren (100 nm), sogar einzelne Atome |""")

A('Übung 2: De-Broglie-Wellenlänge', ['ph2-qu-lambda-tab', 'ph2-qu-tueren-mc'])

T('Heisenberg: Ganz stillhalten geht nicht', """**Was passiert, wenn man ein Elektron immer enger einsperrt?**

[[Animation eingesperrt]]

[[Klick]]

Eine Welle hat keinen genauen Ort. Δx ist die Unschärfe des Orts, Δp die Unschärfe des Impulses:

| Δx | 1 | 0,5 | 0,25 |
| Δp | [[+]] 1 | [[+]] 2 | [[+]] 4 |

Halber Platz, doppelte Unruhe.

> **Unbestimmtheitsrelation (Heisenberg 1927)**
> ~ Δx · Δp ≥ [[h | 4 · π]]
> **In Worten:** Liegt der **Ort** doppelt so genau fest, dann verdoppelt sich die kleinste mögliche Unbestimmtheit des **Impulses**.
> Das liegt nicht am Messgerät, sondern an der Natur.

[[Klick]]

**Wie groß ist das in Zahlen?** Mit Δp = m · Δv:

| Objekt | Δx | kleinstes Δv |
| Elektron im Atom | 10⁻¹⁰ m | [[+]] 580 km in der Sekunde |
| Fußball | 1 mm | [[+]] 10⁻³¹ m/s, merkt niemand |

[[Klick]]

| Folge | warum |
| keine Bahnen im Atom | [[+]] Ort **und** Impuls genau: das gibt es nicht |
| Atome stürzen nicht ein | [[+]] im Kern eingesperrt hätte das Elektron riesige Energie |
| **Nullpunktsenergie** | [[+]] ein eingesperrtes Teilchen ruht nie, auch nicht bei 0 K; Helium bleibt flüssig |""")

T('Durch die Wand: der Tunneleffekt', """**Tom wirft einen Ball gegen eine zu hohe Wand.** Der kommt nie hinüber. Und ein Elektron?

[[Animation tunnelwurf]]

[[Klick]]

**Je dicker die Wand, desto seltener:**

| Dicke der Wand | einfach | doppelt | dreifach |
| Es kommt durch in | [[+]] 30 % | [[+]] 9 % | [[+]] 2,7 % |

~ P = 0,3 · 0,3 [[+]] = 0,09 [[+]] = 9 %

Mit jeder Schicht wird die Wahrscheinlichkeit mit demselben Faktor kleiner. Sie nimmt **exponentiell** ab.

[[Klick]]

> **Tunneleffekt**
> [[Skizze ph-tunnel]]
> Die Welle reicht in die Wand hinein und klingt dort rasch ab.
> Ist die Wand dünn, bleibt etwas übrig: Das Teilchen kann **dahinter** auftauchen.
> Es verliert dabei keine Energie.

„Tunnel“ ist eigentlich kein gutes Wort: Niemand gräbt, die Wand bleibt ganz.

[[Klick]]

| Wo? | Was tunnelt? |
| Alphazerfall | [[+]] das Alphateilchen aus dem Atomkern |
| Sonne | [[+]] Protonen: So kommen sie sich nahe genug für die Kernfusion |
| Rastertunnelmikroskop | [[+]] Elektronen zwischen Spitze und Oberfläche: macht Atome sichtbar |
| USB-Stick, SSD | [[+]] Elektronen durch eine Isolierschicht: So wird gespeichert |

**Nimm Stellung:** „Quantenphysik ist nur für Physiker, im Alltag spielt sie keine Rolle.“ Was hast du heute schon benutzt, das ohne sie nicht funktioniert? (LED, Laser, Solarzelle, Handy …)""")

A('Übung 3: Unbestimmtheit und Tunneleffekt', ['ph2-qu-wand-tab', 'ph2-qu-nullpunkt-luecke', 'ph2-qu-tunnel-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Doppelspalt | einzelne Photonen: jeder Treffer ein Punkt, viele Treffer geben Streifen |
> | Born | Amplitude² = Wahrscheinlichkeit, das Teilchen dort zu finden |
> | Dualismus | unterwegs wie eine Welle, beim Treffer wie ein Teilchen |
> | De Broglie | λ = h/(m · v); Elektron: atomgroß, Mensch: unvorstellbar klein |
> | Heisenberg | Δx · Δp ≥ h/(4π): keine Bahnen, Nullpunktsenergie |
> | Tunneleffekt | Welle klingt in der Wand ab; Alphazerfall, Sonne, USB-Stick |

**Rückblick:** Ein Photon nach dem anderen: Hattest du A, B oder C? Was hat dich überzeugt?

**Weiter:** Was passiert, wenn ein Alphateilchen aus dem Kern tunnelt? Das zeigen die Lernpfade zur Kernphysik.""")

A('Selbsttest', ['ph2-qu-st-elektron-tab', 'ph2-qu-st-unbestimmt-mc', 'ph2-qu-st-alltag-mc'])

PF('dualismus', 'Welle oder Teilchen? Doppelspalt und Materiewellen',
   'Doppelspalt mit einzelnen Photonen, Wahrscheinlichkeitsdeutung nach Born, Welle-Teilchen-Dualismus, de-Broglie-Wellenlänge vom Elektron bis zu Tom, Elektronenmikroskop, Unbestimmtheit und Nullpunktsenergie, Tunneleffekt an der Wand, Stellung nehmen zur Quantenphysik im Alltag.',
   'Atom- und Quantenphysik')
PK('dualismus', 'Welle oder Teilchen? Doppelspalt und Materiewellen', ['ph2-qu-born-luecke', 'ph2-pk-qu-doppelspalt-mc', 'ph2-qu-debroglie', 'ph2-pk-qu-proton-tab', 'ph2-pk-qu-neutron', 'ph2-qu-mikroskop-tab', 'ph2-pk-qu-mikroskop-mc', 'at-unschaerfe', 'ph2-pk-qu-tunnel-zuord', 'ph2-pk-qu-dual-stellung-mc'], 'Atom- und Quantenphysik')

PFADE, PAKETE = B.PFADE, B.PAKETE
