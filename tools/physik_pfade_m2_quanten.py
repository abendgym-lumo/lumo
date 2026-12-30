"""Physik Modul 2, Themengebiet Atom- und Quantenphysik: Lernpfade „Quantensprünge und Fotoeffekt“ und
„Welle oder Teilchen? Doppelspalt und Materiewellen“ (30.12.2026). Themenpool 12 (12A Emission/Absorption, Bohr und Hα,
Doppelspalt mit Licht, Elektronen und Molekülen, makroskopische Objekte; 12B Fotoeffekt: Hallwachs, Wellenmodell versagt,
Einstein, E_kin-f-Diagramm, Bedeutung; Reflexionsfragen bis Unbestimmtheit, Nullpunktsenergie, Tunneleffekt).
Quelle: Skriptum „Quantenphysik“ (Fassung 2026) mit Muster- und Übungsbeispielen.
Aufgaben ph2-qu-*. Animationen bohr, fotoeffekt, doppelspalt, tunnel. Bilder ph-termschema, ph-hallwachs, ph-ekin-f, ph-tunnel."""
from physik_pfade_lib import Bau
B = Bau(2)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# QUANTEN 1: Quantensprünge und Fotoeffekt
# =====================================================================================================================
T('Warum leuchtet Feuerwerk rot, grün, gelb?', """**Was glaubst du?** Eine Glühbirne, eine Neonröhre und eine Natriumdampflampe: Zerlegt man ihr Licht mit dem Gitter, sehen alle drei Spektren gleich aus, nur verschieden hell. Stimmt das?

[[Klick]]

Nein. Die Glühbirne gibt einen lückenlosen Regenbogen (kontinuierlich), die Gaslampen nur einzelne **Linien**: Neon rot-orange, Natrium gelb (589 nm). Feuerwerk: Strontium rot, Barium grün, Natrium gelb, Kupfer blau. Warum nur bestimmte Farben?

**Rutherford 1911:** winziger positiver Kern, Elektronen außen. Klassisch unmöglich: Ein kreisendes Elektron müsste strahlen und in 10⁻⁸ s in den Kern stürzen. **Bohr 1913** setzte die klassische Physik an zwei Stellen außer Kraft:

| Bohr’sche Postulate | |
| 1 | Elektronen nur auf **erlaubten Bahnen**; dort strahlen sie nicht |
| 2 | jede Bahn hat eine feste Energie, ein **Energieniveau** E₁, E₂, E₃ …; n = 1 ist der Grundzustand |
| 3 | **Quantensprung** zwischen zwei Niveaus: die Energiedifferenz wird als Photon abgegeben oder aufgenommen |

> **Bohr’sche Frequenzbedingung:**
> ~ ΔE = h · f = h · c / λ
> h = 6,63 · 10⁻³⁴ J·s. Energien in **Elektronvolt**: 1 eV = 1,6 · 10⁻¹⁹ J. Sichtbare Photonen: 1,6 eV (rot) bis 3,3 eV (violett).

[[Bild ph-termschema]]

**Wasserstoff:** E_n = −13,6 eV / n². Negativ, weil das Elektron gebunden ist; 13,6 eV befreien es (Ionisierung). Sprünge auf n = 2 geben die vier sichtbaren **Balmer-Linien**, auf n = 1 die UV-Linien (Lyman), auf n = 3 Infrarot (Paschen). Heute weiß man: keine festen Bahnen, aber die Niveaus sind real und messbar.""")

T('Messstation: Quantensprünge im Wasserstoffatom', """**Jeder Sprung hat seine Farbe.** Großer Sprung, großes ΔE, hohe Frequenz: blau oder UV. Kleiner Sprung: rot oder Infrarot.

[[Animation bohr]]

**So gehst du vor:** Lass das Elektron von n = 3 auf n = 2 springen (Hα) und trag ΔE und λ ein. Dann 4 → 2, 5 → 2, 2 → 1 und 4 → 3. Welche Sprünge sind sichtbar? Dann „Photon einstrahlen“: Was passiert bei 10,2 eV, 11 eV und 15 eV?

[[Klick]]

**Maturabeispiel Hα (3 → 2):** ΔE = −1,51 − (−3,40) = 1,89 eV = 3,02 · 10⁻¹⁹ J; f = ΔE/h = 4,56 · 10¹⁴ Hz; λ = c/f = **658 nm**, rot (gemessen 656 nm; die Farbe der roten Nebel im All).

**Schnellformel:** λ in nm = **1240 / ΔE in eV**. Hα: 1240 : 1,89 = 656 nm. Rote LED 1,9 eV: 650 nm.

| Spektrum | Entstehung, Beispiel |
| kontinuierlich | glühende feste Körper, dichte Gase: Glühdraht, Sonnenoberfläche |
| Emission (helle Linien) | leuchtendes dünnes Gas: Neonröhre, Natriumlampe, Polarlicht |
| Absorption (dunkle Linien) | weißes Licht durch kühles Gas: Sonne (Fraunhofer-Linien) |

> **Emission und Absorption:** Ein Gas schluckt genau die Wellenlängen, die es leuchtend aussendet. Darum liegen Absorptionslinien an denselben Stellen wie Emissionslinien: der **Fingerabdruck** des Elements, aus Lichtjahren Entfernung lesbar.

Ein Photon, das zu keinem Sprung passt, geht ungehindert durch (11 eV). Über 13,6 eV: Ionisation, der Rest wird Bewegungsenergie des freien Elektrons.""")

A('Übung 1: Niveaus und Linien', ['at-bohr', 'ph2-qu-hbeta-tab', 'ph2-qu-absorption-mc'])

T('Hallwachs: Licht schlägt Elektronen heraus', """**Was glaubst du?** Eine negativ geladene Zinkplatte wird mit UV-Licht bestrahlt und entlädt sich sofort. Mit einer sehr hellen roten Lampe müsste es dann erst recht gehen?

[[Klick]]

Nein. **Hallwachs 1888:** Rotes Licht entlädt die Platte nie, auch nicht hell und stundenlang. Eine Glasscheibe im UV-Strahl stoppt die Entladung (Glas schluckt UV). Eine positiv geladene Platte entlädt sich nicht: Die herausgelösten Elektronen werden gleich zurückgeholt.

[[Bild ph-hallwachs]]

> **Fotoeffekt:** Licht löst Elektronen aus einer Metalloberfläche (Fotoelektronen). Ob es passiert, entscheidet die **Frequenz**, nicht die Helligkeit.

| Veränderung | Wellenmodell erwartet → Beobachtung (Lenard 1902) |
| helleres Licht | schnellere Elektronen → mehr, aber nicht schnellere |
| sehr schwaches Licht | erst nach „Aufladezeit“ → sofort |
| rot statt UV | Effekt bei genug Helligkeit → unter der Grenzfrequenz nie |
| höhere Frequenz | kein Einfluss → schnellere Elektronen |

**Einstein 1905:** Licht besteht aus **Photonen** mit E = h · f. Ein Photon gibt seine ganze Energie an **ein** Elektron ab oder gar nichts. Elektronen können nicht „ansparen“: Milliarden zu schwache Photonen nützen nichts, wie viele Kinder, die einzeln gegen eine schwere Tür laufen.

> **Energiebilanz beim Fotoeffekt:**
> ~ h · f = W_A + E_kin        E_kin = h · f − W_A
> W_A **Austrittsarbeit** (Mindestenergie, hängt vom Metall ab). **Grenzfrequenz:** h · f_min = W_A, Grenzwellenlänge λ_max = h · c / W_A. Darunter nie ein Effekt, egal wie hell.

| Metall | W_A | λ_max |
| Cäsium | 2,1 eV | 590 nm (gelb) |
| Kalium | 2,3 eV | 540 nm (grün) |
| Zink | 4,3 eV | 290 nm (UV) |
| Silber | 4,7 eV | 260 nm (UV) |

Nobelpreis 1921 für Einstein: nicht für die Relativitätstheorie, sondern für den Fotoeffekt.""")

T('Messstation: Bewegungsenergie gegen Frequenz', """**Die Bewegungsenergie der Elektronen misst man mit einer Gegenspannung U:** Kommt gerade kein Elektron mehr an, ist E_kin = e · U (Gegenfeldmethode).

[[Animation fotoeffekt]]

**So gehst du vor:** Kalium, 400 nm: Eintragen. Dann 350 nm, 300 nm, 250 nm. Ab welcher Wellenlänge kommt nichts mehr? Dreh die Helligkeit auf: Werden die Elektronen schneller? Dann dasselbe mit Zink. Lies aus zwei Punkten die Steigung ab.

[[Klick]]

[[Bild ph-ekin-f]]

Im **E_kin-f-Diagramm** gibt jedes Metall eine Gerade E_kin = h · f − W_A, wie y = k · x + d:

| Im Diagramm | Bedeutung |
| Steigung k | **h**, für alle Metalle gleich: Geraden parallel |
| Schnitt mit der f-Achse | Grenzfrequenz f_min |
| Verlängerung bis zur E-Achse | −W_A |
| sichtbares Licht 3,85 bis 7,9 · 10¹⁴ Hz | löst nur bei Cäsium (gelb bis violett) und Calcium (violett) aus |

**h messen (Maturafrage):** Zink-Gerade von 12 auf 14 · 10¹⁴ Hz: E_kin steigt um 0,83 eV. h = 0,83 · 1,6 · 10⁻¹⁹ J : 2 · 10¹⁴ Hz = **6,6 · 10⁻³⁴ J·s**.

**Maturabeispiel Kalium (W_A = 2,3 eV), 400 nm:** E = h·c/λ = 4,97 · 10⁻¹⁹ J = 3,11 eV. E_kin = 3,11 − 2,3 = **0,81 eV** = 1,3 · 10⁻¹⁹ J; v = √(2 · E_kin / m) = 5,3 · 10⁵ m/s. λ_max = 1240 : 2,3 = **540 nm**: Grün, Blau und Violett lösen aus, Gelb und Rot nicht.""")

A('Übung 2: Fotoeffekt', ['at-photoeffekt', 'ph2-qu-kalium-tab', 'ph2-qu-diagramm-mc'])

T('Vom Fotoeffekt zur Solarzelle', """**Historisch:** Der Fotoeffekt war der erste klare Beweis, dass Licht auch Teilchen ist. Zusammen mit den Linienspektren brachte er die Quantenphysik ins Rollen.

**Praktisch:** meist der **innere Fotoeffekt** im Halbleiter: Das Elektron verlässt das Material nicht, wird aber aus seiner Bindung gelöst und leitet.

| Anwendung | Physik |
| Solarzelle | Silizium braucht 1,1 eV pro Photon; Infrarot über 1100 nm bleibt ungenutzt, der Überschuss wird Wärme (Wirkungsgrad etwa 20 %) |
| Handykamera | jedes Pixel sammelt die freigesetzten Elektronen: mehr Photonen, helleres Pixel |
| Lichtschranke, Dämmerungsschalter | Strom nur bei Licht |
| LED (umgekehrt) | Elektron springt über eine Energielücke und sendet ein Photon: 1,9 eV rot, 2,7 eV blau |
| Leuchtstofflampe | Quecksilberdampf sendet UV, die Leuchtschicht macht daraus sichtbares Licht |
| Laser | ein Photon löst den Rücksprung aus (induzierte Emission): Kopie mit gleicher Frequenz, Richtung und Phase, darum kohärent |

**Am eigenen Körper:** UV-B-Photonen (über 3 eV) brechen Bindungen in der DNA: Sonnenbrand, Hautkrebsrisiko. Die Photonen einer Rotlichtlampe (1,8 eV) oder eines Heizstrahlers können das nicht, egal wie hell.

> **Mini-Experiment:** Weißes T-Shirt, Textmarker oder Tonic Water unter einer UV-LED („Schwarzlicht“): leuchtet sichtbar. Das UV-Photon wird geschluckt, die Energie in kleineren Portionen als sichtbares Licht abgegeben (Fluoreszenz, das Prinzip der Leuchtstofflampe).

**Stellung nehmen:** „In der Dunkelkammer verwendet man rotes Licht, weil es so schwach ist.“ Stimmt die Begründung? Argumentiere mit der Energie pro Photon, nicht mit der Helligkeit.""")

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Bohr | erlaubte Niveaus E₁, E₂ …; Quantensprung: ΔE = h·f; Wasserstoff E_n = −13,6 eV/n² |
> | Linien | Emission hell, Absorption dunkel an denselben Stellen; Fingerabdruck des Elements |
> | Schnellformel | λ in nm = 1240 / E in eV; Hα: 1,89 eV → 656 nm |
> | Fotoeffekt | E_kin = h·f − W_A; nur die Frequenz zählt, Helligkeit gibt mehr Elektronen |
> | Diagramm | Steigung h, Schnitt mit f-Achse f_min, mit E-Achse −W_A |
> | Bedeutung | Beweis für Photonen; Solarzelle, Kamera, LED, Laser |

**Rückblick:** Feuerwerk und Natriumlampe: Warum nur bestimmte Farben? Und die helle rote Lampe an der Zinkplatte: Warum passiert nichts?

**Weiter:** Ein Photon nach dem anderen durch den Doppelspalt: Lernpfad [[Lernpfad: Welle oder Teilchen? Doppelspalt und Materiewellen]].""")

A('Selbsttest', ['ph2-qu-st-led', 'ph2-qu-st-luecke', 'ph2-qu-st-stellung-mc'])

PF('atom', 'Quantensprünge und Fotoeffekt',
   'Linienspektren und Bohr’sches Atommodell (Messstation Termschema), Hα und die Schnellformel 1240/E, Hallwachs-Versuch, Einsteins Photonen, E_kin = h·f − W_A im Diagramm (Messstation), Solarzelle, LED, Laser, Stellung nehmen zur Dunkelkammer.',
   'Atom- und Quantenphysik')
PK('atom', 'Quantensprünge und Fotoeffekt', ['ph2-pk-qu-natrium', 'ph2-pk-qu-lyman-tab', 'ph2-pk-qu-silber', 'ph2-pk-qu-caesium-tab', 'ph2-pk-qu-spektren-zuord', 'ph2-pk-qu-wellenmodell-mc', 'ph2-pk-qu-stellung-mc'], 'Atom- und Quantenphysik')

# =====================================================================================================================
# QUANTEN 2: Welle oder Teilchen? Doppelspalt und Materiewellen
# =====================================================================================================================
T('Ein Photon nach dem anderen', """**Was glaubst du?** Man macht Laserlicht so schwach, dass immer nur **ein** Photon unterwegs ist, und schickt es durch den Doppelspalt auf einen Kamerachip. Was zeigt der Chip nach einer Stunde?

| | |
| A | zwei helle Streifen, hinter jedem Spalt einer |
| B | das Streifenmuster der Welle |
| C | gleichmäßig grau, weil einzelne Teilchen nicht interferieren |

[[Klick]]

**B.** Jedes Photon trifft an **einem Punkt** auf (Teilchen), nie ein halbes. Wo, ist **zufällig**. Nach tausenden Treffern steht das **Interferenzmuster** da: An die dunklen Stellen kommt fast nie ein Photon. Schließt man einen Spalt, verschwindet das Muster. Misst man, durch welchen Spalt das Photon geht, auch.

**Wiederholung Young 1802:** Von beiden Spalten gehen Elementarwellen aus. Gangunterschied 0, λ, 2λ … hell, λ/2, 3λ/2 … dunkel.

> ~ b/L = λ/a        λ = a · b / L
> a Spaltabstand, b Abstand des 1. Maximums von der Mitte, L Schirmabstand (Herleitung im Lernpfad [[Lernpfad: Licht als Welle und Wärmestrahlung]]).""")

T('Experimentierstation: Doppelspalt mit einzelnen Teilchen', """**Photonen, Elektronen, Moleküle, Fußbälle:** Wer macht Streifen?

[[Animation doppelspalt]]

**So gehst du vor:** Schieß 1 Photon, dann 100, dann Dauerbetrieb: Ab wann erkennst du das Muster? Vergleiche die Treffer in der Mitte und im 1. Minimum. Schließ einen Spalt. Schalte „Weg messen“ ein. Dann Elektron: Was macht eine höhere Geschwindigkeit mit dem Streifenabstand? Zuletzt der Fußball.

[[Klick]]

> **Born’sche Wahrscheinlichkeitsdeutung (1926):** Die Welle sagt nicht, **wo** das Teilchen ist, sondern **wie wahrscheinlich** es dort ist. Sie geht durch beide Spalte und interferiert mit sich selbst; das **Quadrat ihrer Amplitude** ist die Wahrscheinlichkeit, das Teilchen dort zu finden. Der einzelne Treffer ist zufällig, das Muster ist sicher.

| Wellenverhalten (Ausbreitung) | Teilchenverhalten (Wechselwirkung) |
| Beugung, Interferenz am Doppelspalt und Gitter | Fotoeffekt |
| Polarisation | Emission und Absorption im Atom |
| beschrieben durch λ und f | beschrieben durch E = h · f |

> **Welle-Teilchen-Dualismus:** Licht breitet sich aus wie eine Welle und wird abgegeben und aufgenommen wie ein Teilchen. Beide Bilder sind **Modelle**, verbunden durch E = h · f und die Wahrscheinlichkeitsdeutung.

Vorhersagen kann man nicht, wo das nächste Photon landet, nur die Verteilung vieler. Das ist kein Mangel der Messgeräte: Die Natur ist so.""")

A('Übung 1: Doppelspalt und Dualismus', ['ph2-qu-einzeln-mc', 'ph2-qu-dualismus-zuord', 'ph2-qu-born-luecke'])

T('Materiewellen: auch Elektronen interferieren', """**De Broglie 1924:** Wenn Lichtwellen Teilchen sind, sind Teilchen dann auch Wellen? Für Photonen gilt p = E/c = h·f/(λ·f) = h/λ. De Broglie drehte das um und nahm an, es gilt für alles:

> **De-Broglie-Wellenlänge:**
> ~ λ = h / p = h / (m · v)
> Je größer der Impuls, desto kleiner die Wellenlänge. Einheiten: J·s : (kg·m/s) = m.

**Nachweis:** Davisson und Germer 1927: Elektronen werden am Kristall gebeugt wie Licht am Gitter (Atomabstand etwa 0,1 nm). Jönsson 1961: Elektronen am Doppelspalt. Tonomura 1989: einzeln, Punkt für Punkt. Wien 1999 (Zeilinger und Arndt): C₆₀-Moleküle; 2019 Moleküle aus 2000 Atomen.

[[Klick]]

**Musterbeispiel Elektron, 100 V:** E_kin = e · U = 1,6 · 10⁻¹⁷ J; v = √(2E/m) = 5,9 · 10⁶ m/s; λ = h/(m·v) = 6,63 · 10⁻³⁴ : (9,11 · 10⁻³¹ · 5,9 · 10⁶) = **1,2 · 10⁻¹⁰ m = 0,12 nm**, gerade ein Atomabstand.

| Objekt | m und v | λ |
| Elektron (100 V) | 9,1 · 10⁻³¹ kg, 5,9 · 10⁶ m/s | 1,2 · 10⁻¹⁰ m |
| Neutron (Reaktor) | 1,7 · 10⁻²⁷ kg, 2200 m/s | 1,8 · 10⁻¹⁰ m |
| C₆₀-Molekül | 1,2 · 10⁻²⁴ kg, 200 m/s | 2,8 · 10⁻¹² m |
| Staubkorn | 10⁻⁹ kg, 1 mm/s | 6,6 · 10⁻²² m |
| Fußball | 0,43 kg, 25 m/s | 6,2 · 10⁻³⁵ m |

**Warum interferieren Fußbälle nicht?** Interferenz braucht Spalte von der Größe der Wellenlänge. 10⁻³⁵ m ist 10²⁰-mal kleiner als ein Atomkern: Kein Spalt der Welt ist so fein. Der Ball fliegt klassisch ins Tor.

**Elektronenmikroskop:** Auflösung etwa eine Wellenlänge. Licht: 200 nm, Viren (100 nm) bleiben unsichtbar. Elektronen mit 100 kV: 0,004 nm, also Viren, Zellbestandteile und einzelne Atome. Magnetspulen wirken als Linsen.""")

A('Übung 2: De-Broglie-Wellenlänge', ['ph2-qu-debroglie', 'ph2-qu-mikroskop-tab', 'ph2-qu-fussball-mc'])

T('Unbestimmtheit, Nullpunktsenergie und Tunneleffekt', """**Heisenberg 1927:** Eine Welle hat keinen scharfen Ort. Je genauer der Ort eines Teilchens festliegt, desto unbestimmter ist sein Impuls, und umgekehrt:

> **Unbestimmtheitsrelation:**
> ~ Δx · Δp ≥ h / (4π)
> Keine Frage schlechter Messgeräte, sondern eine Eigenschaft der Natur. Darum gibt es keine Bahnen im Atom: Ein Elektron mit festem Ort **und** festem Impuls gibt es nicht.

| Folge | Erklärung |
| **Nullpunktsenergie** | ein eingesperrtes Teilchen (Δx klein) hat großes Δp und kann nie ruhen; Helium bleibt selbst bei 0 K flüssig |
| Atome sind stabil | das Elektron kann nicht in den Kern: Δx ≈ 10⁻¹⁵ m hieße riesiges Δp und riesige Energie |
| **Tunneleffekt** | die Welle reicht in eine Wand hinein, die das Teilchen klassisch nie überwinden könnte; mit kleiner Wahrscheinlichkeit ist es dahinter |

[[Animation tunnel]]

**So gehst du vor:** Lass Tom 10-mal klassisch werfen, dann als Quantenteilchen. Verdopple die Wanddicke: Wie ändert sich T?

[[Klick]]

[[Bild ph-tunnel]]

**Warum „Tunnel“ kein gutes Wort ist:** Niemand gräbt. Die Wand bleibt ganz, das Teilchen verliert keine Energie. Die Wahrscheinlichkeitswelle klingt in der Wand **exponentiell** ab; was übrig bleibt, läuft dahinter weiter. Dickere Wand: viel seltener.

| Tunneleffekt in der Praxis | |
| Alphazerfall | das α-Teilchen tunnelt aus dem Kern; darum Halbwertszeiten von Mikrosekunden bis Milliarden Jahren |
| Kernfusion in der Sonne | Protonen tunneln durch die elektrische Abstoßung, sonst wäre die Sonne dafür zu kalt |
| Rastertunnelmikroskop | Tunnelstrom zwischen Spitze und Oberfläche bildet einzelne Atome ab |
| Flash-Speicher (USB-Stick, SSD) | Elektronen tunneln durch eine Isolierschicht aufs Gate |

**Stellung nehmen:** „Quantenphysik ist Theorie für Physiker, im Alltag spielt sie keine Rolle.“ Zähle auf, was du heute schon benutzt hast, das ohne Quantenphysik nicht funktioniert (LED, Laser, Solarzelle, Transistor, Flash-Speicher, MRT).""")

A('Übung 3: Unbestimmtheit und Tunneleffekt', ['at-unschaerfe', 'ph2-qu-tunnel-mc', 'ph2-qu-nullpunkt-luecke'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Doppelspalt einzeln | jeder Treffer ein Punkt, zufällig; viele Treffer: Interferenzmuster; ein Spalt zu oder Weg gemessen: kein Muster |
> | Born | Amplitude² = Wahrscheinlichkeit, das Teilchen dort zu finden |
> | Dualismus | Ausbreitung wie Welle (λ, f), Wechselwirkung wie Teilchen (E = h·f) |
> | de Broglie | λ = h/(m·v); Elektron 100 V: 0,12 nm; Fußball 10⁻³⁵ m: nie Interferenz |
> | Heisenberg | Δx·Δp ≥ h/(4π): keine Bahnen, Nullpunktsenergie |
> | Tunneleffekt | Welle klingt in der Wand ab; Alphazerfall, Sonne, Rastertunnelmikroskop, Flash |

**Rückblick:** Ein Photon nach dem anderen: Hattest du A, B oder C? Was hat dich überzeugt?

**Weiter:** Was im Kern passiert, wenn das α-Teilchen tunnelt: die Lernpfade zur Kernphysik.""")

A('Selbsttest', ['ph2-qu-st-elektron-tab', 'ph2-qu-st-unbestimmt-mc', 'ph2-qu-st-alltag-mc'])

PF('dualismus', 'Welle oder Teilchen? Doppelspalt und Materiewellen',
   'Doppelspalt mit einzelnen Photonen, Elektronen und Molekülen (Experimentierstation), Born’sche Wahrscheinlichkeitsdeutung, Welle-Teilchen-Dualismus, de-Broglie-Wellenlänge und Elektronenmikroskop, Unbestimmtheit, Nullpunktsenergie, Tunneleffekt mit Tom an der Wand, Stellung nehmen zur Quantentechnik.',
   'Atom- und Quantenphysik')
PK('dualismus', 'Welle oder Teilchen? Doppelspalt und Materiewellen', ['ph2-pk-qu-proton-tab', 'ph2-pk-qu-neutron', 'ph2-pk-qu-doppelspalt-mc', 'ph2-pk-qu-luecke', 'ph2-pk-qu-tunnel-zuord', 'ph2-pk-qu-mikroskop-mc', 'ph2-pk-qu-dual-stellung-mc'], 'Atom- und Quantenphysik')

PFADE, PAKETE = B.PFADE, B.PAKETE
