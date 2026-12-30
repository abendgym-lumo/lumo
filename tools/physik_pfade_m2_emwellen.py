"""Physik Modul 2, Themengebiet Elektromagnetische Wellen: Lernpfade „Elektromagnetische Wellen und das Spektrum“ und
„Licht als Welle und Wärmestrahlung“ (30.12.2026). 
Aufgaben ph2-ew-* und ph2-lw-*. Animationen spektrum, gitter, polarisation, planck. Bilder ph-emwelle, ph-doppelspalt, ph-spektren, ph-treibhaus."""
from physik_pfade_lib import Bau
B = Bau(2)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# EM-WELLEN 1: Elektromagnetische Wellen und das Spektrum
# =====================================================================================================================
T('Braucht Licht ein Medium?', """**Was glaubst du?** Im Weltall hört man keinen Schall, aber das Licht der Sonne kommt durch 150 Millionen Kilometer Vakuum zu uns. Braucht Licht einen „Träger“ wie Schall die Luft?

[[Klick]]

Nein. Eine elektromagnetische Welle trägt sich selbst: Ein sich änderndes elektrisches Feld erzeugt ein Magnetfeld, ein sich änderndes Magnetfeld ein elektrisches Feld (Maxwell, um 1860). Das ist Induktion, nur ohne Draht.

[[Bild ph-emwelle]]

> **Elektromagnetische Wellen:** schwingende **elektrische und magnetische Felder**, die einander erzeugen; **Transversalwellen** (E und B schwingen quer zur Ausbreitung und senkrecht zueinander); **kein Medium** nötig; im Vakuum alle gleich schnell:
> ~ c = 3 · 10⁸ m/s        c = λ · f
> Sie entstehen, wenn Ladungen **beschleunigt** werden: schwingende Elektronen in der Antenne, Quantensprünge im Atom, abgebremste Elektronen in der Röntgenröhre.

| Maxwell in Worten | |
| ruhende Ladungen | erzeugen elektrische Felder |
| bewegte Ladungen (Ströme) | erzeugen Magnetfelder (Oersted) |
| sich ändernde Magnetfelder | erzeugen elektrische Felder (Faraday) |
| sich ändernde elektrische Felder | erzeugen Magnetfelder |

> **Mini-Experiment:** Handy in Alufolie einwickeln und anrufen: Die Welle kommt nicht durch (Faraday-Käfig). In Glas und Wasser ist Licht langsamer, c_M = c/n (Wasser n = 1,33, Glas 1,5), darum knickt der Strohhalm im Glas.""")

T('Messstation: der Wellenrechner', """**Vom Stromnetz bis zur Gammastrahlung ist alles dieselbe Welle,** nur Frequenz und Wellenlänge unterscheiden sich, über 20 Zehnerpotenzen.

[[Animation spektrum]]

**So gehst du vor:** Stell UKW-Radio (100 MHz), WLAN (2,4 GHz), rotes Licht (4,3 · 10¹⁴ Hz) und Röntgenstrahlung (10¹⁸ Hz) ein. Lies jeweils Wellenlänge und Photonenenergie ab und trag sie ein. Wo liegt die Grenze „ionisierend“?

[[Klick]]

| Strahlungsart | Entstehung und Verwendung |
| Wechselstrom 50 Hz | λ = 6000 km; strahlt praktisch nichts ab |
| Radiowellen | schwingende Elektronen in der Antenne; UKW 100 MHz, DAB+, DVB-T2 |
| Mikrowellen | Magnetron, Antennen; Mikrowellenherd 2,45 GHz, WLAN, Handy, Radar, GPS |
| Infrarot | jeder warme Körper; Wärmebildkamera, Fernbedienung |
| sichtbares Licht 750 bis 380 nm | Quantensprünge in der Atomhülle |
| UV | Sonne, Gasentladung; Bräunung, Zellschäden |
| Röntgen | abgebremste schnelle Elektronen; Knochen absorbieren stark |
| Gamma | Atomkern (Zerfall); auch aus dem All, Atmosphäre schirmt ab |

**Mikrowellenherd:** Das 2,45-GHz-Feld dreht die Wassermoleküle (Dipole) hin und her, Stöße mit den Nachbarn machen daraus Wärme. Keine Resonanz: Sonst würde nur die oberste Schicht garen.""")

A('Übung 1: Spektrum und Wellengleichung', ['em-luecke', 'ph2-ew-wellen-tab', 'em-spektrum'])

T('Photonen: Warum UV brennt und Radio nicht', """**Licht wird in Portionen ausgesandt und aufgenommen: Photonen.** Je höher die Frequenz, desto größer die Energie eines Photons:

> **Photonenenergie:**
> ~ E = h · f = h · c / λ    mit h = 6,63 · 10⁻³⁴ J·s
> In der Atomphysik rechnet man in Elektronvolt: 1 eV = 1,6 · 10⁻¹⁹ J.

**Beispiele:** rotes Licht 700 nm → E = 6,63 · 10⁻³⁴ · 3 · 10⁸ : 7 · 10⁻⁷ = 2,8 · 10⁻¹⁹ J = **1,8 eV**. Röntgen 0,1 nm → **12 400 eV**. Handy 2 GHz → 6,63 · 10⁻³⁴ · 2 · 10⁹ = 1,3 · 10⁻²⁴ J = **8 µeV**.

[[Klick]]

Um ein Elektron aus einem Atom zu schlagen, braucht **ein** Photon etwa 10 eV (Wasser 12,6 eV). Viele schwache Photonen helfen einander nicht: Eine Million Radio-Photonen ionisieren kein einziges Molekül.

| Wirkung | Strahlung |
| Wärme | Wechselstrom, Radio, Mikrowellen, Infrarot (µeV bis 0,1 eV) |
| photochemisch (Sehen, Photosynthese, Sonnenbrand, DNA-Schäden) | sichtbares Licht, UV-A, UV-B (1,5 bis 4 eV) |
| ionisierend (Elektronen herausschlagen, Krebsrisiko) | hartes UV, Röntgen, Gamma (ab 10 eV) |

**Stellung nehmen:** „5G grillt unsere Zellen wie eine Mikrowelle!“ Vergleiche Photonenenergie (8 µeV gegen 10 eV) und Leistung (Handy höchstens 2 W, Herd 800 W im geschlossenen Metallkasten). Was ist nachgewiesen (Erwärmung, durch Grenzwerte klein gehalten), was nicht?""")

T('Wie Licht entsteht: Linien als Fingerabdruck', """**Nach Bohr können Elektronen im Atom nur bestimmte Energiestufen besetzen.** Springt ein Elektron von einer höheren auf eine tiefere Stufe, sendet das Atom ein Photon aus:

> **Bohr’sche Frequenzbedingung:**
> ~ ΔE = h · f
> Umgekehrt kann ein Atom nur Photonen mit genau passender Energie schlucken (Absorption).

**Beispiel Salz in der Flamme:** Eine Prise Kochsalz färbt die Gasflamme gelb. Im Natriumatom fällt ein Elektron um ΔE = 2,10 eV = 3,36 · 10⁻¹⁹ J: f = ΔE/h = 5,07 · 10¹⁴ Hz, λ = c/f = **592 nm**, genau das Gelb alter Straßenlampen (gemessen 589 nm).

[[Klick]]

[[Bild ph-spektren]]

| Spektrum | Entstehung |
| kontinuierlich | glühender fester Körper, Sonnenoberfläche: alle Wellenlängen |
| Emission (helle Linien) | leuchtendes Gas: nur die Sprünge seiner Atome |
| Absorption (dunkle Linien) | weißes Licht durch kühleres Gas: genau diese Wellenlängen fehlen |

Jedes Element hat sein eigenes Linienmuster, ein **Fingerabdruck** (Spektralanalyse).

**Ein Element aus dem Himmel:** Im Sonnenlicht fehlen viele schmale Farben (Fraunhofer-Linien), weil die kühlere Gashülle der Sonne sie schluckt. 1868 fand man dort eine gelbe Linie, die zu keinem bekannten Stoff passte. Man taufte das Element nach der Sonne (griechisch helios): **Helium**. Erst 27 Jahre später fand man es auf der Erde. Das Atommodell dahinter kommt im Lernpfad zur Quantenphysik.

**Mini-Experiment:** Durch eine CD (Reflexionsgitter) auf eine Energiesparlampe oder LED-Lampe schauen: Linien statt Regenbogen. Glühbirne oder Kerze: kontinuierlich.""")

A('Übung 2: Photonen und Spektren', ['ph2-ew-photon', 'ph2-ew-wirkung-zuord', 'ph2-ew-helium-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | EM-Welle | schwingende E- und B-Felder, transversal, kein Medium, c = 3·10⁸ m/s, c = λ·f |
> | Spektrum | Wechselstrom, Radio, Mikrowellen, IR, Licht (750 bis 380 nm), UV, Röntgen, Gamma |
> | Photon | E = h·f = h·c/λ; 1 eV = 1,6·10⁻¹⁹ J; ionisierend ab etwa 10 eV |
> | Linien | ΔE = h·f; Emission hell, Absorption dunkel; so fand man das Helium in der Sonne |

**Rückblick:** Braucht Licht ein Medium? Was trägt die Welle, und warum kann Schall das nicht?

**Weiter:** Streifen, Filter und glühende Körper: Lernpfad [[Lernpfad: Licht als Welle und Wärmestrahlung]].""")

A('Selbsttest', ['ph2-ew-st-quecksilber-tab', 'ph2-ew-st-luecke', 'ph2-ew-st-stellung-mc'])

PF('spektrum', 'Elektromagnetische Wellen und das Spektrum',
   'Licht braucht kein Medium: Maxwell in Worten, c = λ·f, Wellenrechner über 20 Zehnerpotenzen, Photonenenergie und Wirkungen (Wärme, photochemisch, ionisierend), Linienspektren und die Entdeckung des Heliums, Stellung nehmen zu 5G.',
   'Elektromagnetische Wellen')
PK('spektrum', 'Elektromagnetische Wellen und das Spektrum', ['em-radio', 'ph2-pk-ew-frequenz', 'ph2-pk-ew-photon-tab', 'em-uv', 'ph2-pk-ew-zuord', 'ph2-pk-ew-luecke', 'ph2-pk-ew-stellung-mc'], 'Elektromagnetische Wellen')

# =====================================================================================================================
# EM-WELLEN 2: Licht als Welle und Wärmestrahlung
# =====================================================================================================================
T('Zwei Lampen, dunkle Streifen?', """**Was glaubst du?** Zwei Taschenlampen leuchten auf dieselbe Wand. Wellen können sich auslöschen. Siehst du dunkle Streifen?

[[Klick]]

Nein. Interferenz braucht **kohärentes** Licht, also Wellen im gleichen Takt. In einer Lampe senden Milliarden Atome unabhängig kurze Wellenzüge aus. Laserlicht ist kohärent, darum geht es mit dem Laser.

> **Interferenz:** Gangunterschied 0, λ, 2λ, … → Berg auf Berg, **Verstärkung** (konstruktiv). Gangunterschied λ/2, 3λ/2, … → Berg auf Tal, **Auslöschung** (destruktiv). Antischall-Kopfhörer nutzen das.

**Beugung (Huygens):** Jeder Punkt einer Wellenfront ist Ausgangspunkt einer Elementarwelle. Hinter einem schmalen Spalt breitet sich die Welle nach allen Seiten aus, auch in den Schatten. Je schmaler der Spalt, desto stärker.

| Modell | Erklärt |
| Teilchen (Newton) | Schatten, Reflexion |
| Welle (Huygens) | Reflexion, Brechung, Beugung, Interferenz, Polarisation |

> **Mini-Experiment:** Zwei Finger ganz eng vor eine helle Lampe halten und durch den Spalt schauen: dunkle Linien (Beugung). Laserpointer schräg auf eine CD: Lichtpunkte an der Wand (Reflexionsgitter).""")

T('Messstation: Wellenlänge mit dem Gitter messen', """**Thomas Young, 1802:** Licht durch zwei enge Spalte gibt viele helle und dunkle Streifen, keine zwei Lichtstreifen. Von jedem Spalt geht eine Elementarwelle aus, die beiden überlagern sich.

[[Animation gitter]]

**So gehst du vor:** Lies den Abstand b des 1. Maximums von der Mitte am Lineal ab und berechne λ = a·b/L. Dann rotes statt grünes Licht, dann ein Gitter mit mehr Linien: Was passiert mit b?

[[Klick]]

[[Bild ph-doppelspalt]]

> **Doppelspalt und Gitter** (Maximum 1. Ordnung, kleine Winkel):
> ~ sin α = λ/a        tan α = b/L        →   b/L = λ/a
> ~ λ = a · b / L
> a Spaltabstand bzw. Gitterkonstante, b Abstand des Maximums von der Mitte, L Schirmabstand. Alle Längen in Meter.

**Beispiel grüner Laserpointer:** Gitter mit 80 Linien pro mm → a = 1 mm : 80 = 1,25 · 10⁻⁵ m. L = 1,5 m, b = 6,4 cm: λ = 1,25 · 10⁻⁵ · 0,064 : 1,5 = 5,33 · 10⁻⁷ m = **533 nm**. Typischer Fehler: a nicht in Meter umgerechnet.

| Beobachtung | Grund |
| Gitter: scharfe Maxima | viele Spalte, Doppelspalt verschmiert |
| rot weiter außen als blau | b ~ λ (beim Prisma umgekehrt: Blau wird stärker gebrochen) |
| weißes Licht: Spektren | jede Farbe hat ihr eigenes Maximum, nur das 0. Maximum ist weiß |
| mehr Linien pro cm | kleineres a, größeres b |""")

A('Übung 1: Interferenz am Gitter', ['op-doppelspalt', 'ph2-lw-gitter-tab', 'ph2-lw-gitter-mc'])

T('Polarisation: Licht durch den Lattenzaun', """**Eine Seilwelle kommt durch einen senkrechten Schlitz nur, wenn sie senkrecht schwingt.** Licht ist eine Transversalwelle, der elektrische Feldvektor schwingt quer. Normales Licht schwingt in allen Richtungen (unpolarisiert).

[[Animation polarisation]]

**So gehst du vor:** Dreh den zweiten Filter von 0° auf 90°. Bei welchem Winkel ist es dunkel? Dann das LCD-Pixel: Was macht die Spannung?

[[Klick]]

> **Polarisation:** Ein Polarisationsfilter lässt nur **eine** Schwingungsrichtung durch. **Gekreuzte Filter** (90°) sperren alles. Das beweist: Licht ist eine **Transversalwelle**. Schall (longitudinal) lässt sich nicht polarisieren.

| Polarisiertes Licht entsteht | Anwendung |
| im Polarisationsfilter | Sonnenbrille, Fotografie |
| bei Reflexion an Wasser, nasser Straße, Glas (Brewster-Winkel) | Polbrille schluckt die Spiegelungen |
| **optische Aktivität:** Quarz, Zuckerlösung drehen die Schwingungsrichtung | Zuckergehalt messen, LCD |

**LCD (Flüssigkristallanzeige):** Hintergrundlicht → Filter 1 → Flüssigkristall → Filter 2, um 90° gedreht. Ohne Spannung **dreht** der Kristall die Schwingungsrichtung um 90°: Licht kommt durch, Pixel **hell**. Mit Spannung richten sich die Moleküle aus, keine Drehung, Pixel **dunkel**. Drei Subpixel (rot, grün, blau) mischen alle Farben.

> **Mini-Experiment:** Polarisations-Sonnenbrille vor Laptop oder Handy halten und drehen: Der Bildschirm wird dunkel. Zwei Polbrillen gekreuzt: schwarz. Dazwischen ein Stück Klarsichtfolie oder Plastiklineal: bunte Spannungsmuster.""")

A('Übung 2: Polarisation', ['ph2-lw-polfilter-mc', 'ph2-lw-zucker-luecke', 'ph2-lw-transversal-mc'])

T('Messstation: Jeder Körper strahlt', """**Ein Tisch strahlt, eine Glühbirne strahlt, die Sonne strahlt:** alles Wärmestrahlung, nur bei verschiedener Temperatur. Welche Wellenlängen wie stark vorkommen, zeigt die **Planck-Kurve**.

[[Animation planck]]

**So gehst du vor:** Stell 300 K (Tisch), 2800 K (Glühfaden), 5800 K (Sonne), 12 000 K (Rigel) ein. Lies jeweils λ_max ab und trag es ein. Prüfe: λ_max · T ist immer gleich. Wie ändert sich die Leistung, wenn du T verdoppelst?

[[Klick]]

> **Wien’sches Verschiebungsgesetz:** Je heißer, desto kurzwelliger das Maximum.
> ~ λ_max = b / T    mit b = 2,9 · 10⁻³ K·m
> **Stefan-Boltzmann-Gesetz:** Je heißer, desto mehr Leistung, und zwar mit T⁴.
> ~ P = σ · A · T⁴    mit σ = 5,67 · 10⁻⁸ W/(m²·K⁴)
> Doppelte Temperatur (in Kelvin!): sechzehnfache Leistung. Netto gegen die Umgebung: P = σ · A · (T_K⁴ − T_U⁴).

| Körper | λ_max und Spektrum |
| Tisch, 300 K | 10 µm, nur Infrarot (blau ist er nur im reflektierten Licht) |
| Glühfaden, 2800 K | 1040 nm, fast alles Infrarot, wenig sichtbar: Glühbirne ist eine Heizung |
| Sonne, 5800 K | 500 nm, Maximum im Sichtbaren, dazu IR und UV |
| Rigel, 12 000 K | 240 nm, Maximum im UV, erscheint bläulich-weiß |

**Fieber messen mit Infrarot:** Das Ohrthermometer berührt das Trommelfell nicht, es misst dessen Wärmestrahlung. Dasselbe klappt über Lichtjahre: Der rötliche Stern Aldebaran strahlt bei 750 nm am stärksten, T = b/λ_max = 2,9 · 10⁻³ : 7,5 · 10⁻⁷ = **3870 K**. Kühler als die Sonne.

**Mensch:** Haut 33 °C = 306 K, Raum 20 °C = 293 K, 1,4 m²: P = 5,67 · 10⁻⁸ · 1,4 · (306⁴ − 293⁴) ≈ **111 W**. Darum friert man unbekleidet schon bei 20 °C.""")

A('Übung 3: Strahlungsgesetze', ['ph2-lw-wien-tab', 'ph2-lw-stefan', 'ph2-lw-schmied-mc'])

T('Strahlungsbilanz der Erde und Treibhauseffekt', """**Die Erde bekommt kurzwellige Strahlung von der Sonne und gibt langwellige Infrarotstrahlung ab.** Im Gleichgewicht ist beides gleich groß.

[[Bild ph-treibhaus]]

Ohne Atmosphäre läge die Gleichgewichtstemperatur bei **−18 °C**. Tatsächlich sind es **+15 °C**. Den Unterschied macht der **natürliche Treibhauseffekt**: Wasserdampf und CO₂ lassen Sonnenlicht durch, absorbieren aber einen Teil der Infrarotstrahlung des Bodens und strahlen sie teilweise zurück (Gegenstrahlung). Wie das Glas im Gewächshaus.

[[Klick]]

**Anthropogen:** Verbrennen von Kohle, Öl und Gas, Landwirtschaft und Industrie verstärken den Effekt. Die Mitteltemperatur liegt heute schon gut 1 °C über der vorindustriellen.

**CO₂ auf dem Berg:** Auf dem Mauna Loa (Hawaii) wird die Luft seit 1958 laufend gemessen, bei uns auch am Sonnblick. 1960 waren es 317 ppm (Teile pro Million), heute rund 424 ppm, vor der Industrialisierung 280 ppm.

**Die Kuh und das Auto:** Treibhausgase wirken verschieden stark. 1 kg Methan heizt über 100 Jahre gerechnet wie 28 kg CO₂, 1 kg Lachgas wie 270 kg. Eine Milchkuh rülpst im Jahr etwa 100 kg Methan, das entspricht 2800 kg CO₂. Ein Auto mit 160 g CO₂ pro km kommt damit **17 500 km** weit.

**Stellung nehmen:** „CO₂ ist nur 0,04 % der Luft, so wenig kann nichts bewirken.“ Argumentiere mit der Absorption: Stickstoff und Sauerstoff (99 %) absorbieren kein Infrarot, CO₂ schon. Welche Rolle spielt die Menge, welche die Eigenschaft?""")

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Interferenz | kohärentes Licht; Gangunterschied n·λ hell, (n + ½)·λ dunkel |
> | Gitter | λ = a·b/L; a = 1 cm : Linien pro cm; rot weiter außen als blau |
> | Polarisation | nur Transversalwellen; gekreuzte Filter dunkel; Reflexion, optische Aktivität, LCD |
> | Wien | λ_max = b/T, b = 2,9·10⁻³ K·m; Sterntemperatur aus dem Spektrum |
> | Stefan-Boltzmann | P = σ·A·T⁴; doppelte Temperatur, 16-fache Leistung |
> | Treibhaus | Sonnenlicht rein, Infrarot teilweise zurück; −18 °C ohne, +15 °C mit; CO₂ 280 → 424 ppm |

**Rückblick:** Die zwei Taschenlampen: Welches Wort hat gefehlt, damit Streifen entstehen?

**Weiter:** Beim Doppelspalt kommt Licht als Welle an, aber als Teilchen auf dem Schirm: der Lernpfad zur Quantenphysik.""")

A('Selbsttest', ['ph2-lw-st-laser', 'ph2-lw-st-treibhaus-mc', 'ph2-lw-st-stellung-mc'])

PF('licht', 'Licht als Welle und Wärmestrahlung',
   'Kohärenz, Beugung und Interferenz, Wellenlänge am Gitter messen (Messstation), Polarisation und LCD, Planck-Kurve mit Wien und Stefan-Boltzmann (Messstation), Sterntemperaturen, Strahlungsbilanz der Erde und Treibhauseffekt, Stellung nehmen zu CO₂.',
   'Elektromagnetische Wellen')
PK('licht', 'Licht als Welle und Wärmestrahlung', ['op-prisma', 'ph2-pk-lw-gitter', 'ph2-pk-lw-abstand-tab', 'ph2-pk-lw-pol-zuord', 'ph2-pk-lw-wien', 'ph2-pk-lw-sonne-mc', 'ph2-pk-lw-stellung-mc'], 'Elektromagnetische Wellen')

PFADE, PAKETE = B.PFADE, B.PAKETE
