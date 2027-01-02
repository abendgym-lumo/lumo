"""Physik Modul 2, Themengebiet Elektromagnetische Wellen: Lernpfade „Elektromagnetische Wellen und das Spektrum“ und
„Licht als Welle und Wärmestrahlung“ (31.12.2026, neu gestaltet: Zahlen vor der Formel, Zeichnungen, Tabellen schrittweise).
Aufgaben ph2-ew-* und ph2-lw-*. Animationen funkwelle, spektrumreise, photonenstoss, flammenfarbe, gangunterschied, polfilter, gluehkurve, treibhausspiel."""
from physik_pfade_lib import Bau
B = Bau(2)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# EM-WELLEN 1: Elektromagnetische Wellen und das Spektrum
# =====================================================================================================================
T('Braucht Licht ein Medium?', """**Was glaubst du?** Im Weltall hört man keinen Schall. Aber das Licht der Sonne kommt durch 150 Millionen Kilometer leeren Raum zu uns. Was schwingt da eigentlich?

[[Animation funkwelle]]

[[Klick]]

Es schwingen **Felder**. Das ist Induktion, nur ohne Draht: Ändert sich das elektrische Feld, entsteht ein Magnetfeld. Ändert sich das Magnetfeld, entsteht ein elektrisches Feld. So trägt sich die Welle selbst, ganz ohne Medium.

| Maxwell in Worten (um 1860) | erzeugt |
| ruhende Ladung | [[+]] elektrisches Feld |
| bewegte Ladung (Strom) | [[+]] Magnetfeld |
| Magnetfeld, das sich ändert | [[+]] elektrisches Feld |
| elektrisches Feld, das sich ändert | [[+]] Magnetfeld |

> **Elektromagnetische Welle**
> [[Skizze ph-emwelle]]
> E-Feld und B-Feld schwingen **quer** zur Ausbreitung (Transversalwelle) und senkrecht zueinander. Sie brauchen **kein Medium**.
> Sie entstehen, wenn Ladungen **beschleunigt** werden.

**Mini-Experiment:** Handy in Alufolie einwickeln und anrufen. Die Welle kommt nicht durch (Faraday-Käfig).""")

T('Wie lang ist eine Radiowelle?', """**Der Sender aus der Animation strahlt mit 100 MHz.** In 1 Sekunde verlassen 100 Millionen Wellen die Antenne, und die erste ist dann schon 300 000 km weit weg.

[[Bild ph-emwelle]]

~ c = 3 · 10⁸ m/s
~ f = 100 MHz = 10⁸ Hz
~ λ = [[c | f]] [[+]] = [[3 · 10⁸ | 10⁸]] [[+]] = 3 m

[[Klick]]

| Frequenz | Wellenlänge |
| 100 MHz | 3 m |
| 200 MHz | [[+]] 1,5 m |
| 1000 MHz = 1 GHz | [[+]] 0,3 m = 30 cm |

Doppelte Frequenz, halbe Wellenlänge. Das Produkt bleibt immer gleich.

[[Klick]]

> **Wellengleichung**
> ~ c = λ · f
> Im Vakuum sind **alle** elektromagnetischen Wellen gleich schnell:
> ~ c = 3 · 10⁸ m/s
> **In Worten:** Doppelte Frequenz: halbe Wellenlänge.

**In Glas und Wasser ist Licht langsamer:**

~ c_Wasser = [[c | n]] [[+]] = [[3 · 10⁸ | 1,33]] [[+]] = 2,26 · 10⁸ m/s

n heißt Brechzahl (Wasser 1,33, Glas 1,5). Darum sieht der Strohhalm im Wasserglas geknickt aus.""")

T('Eine Reise durch das Spektrum', """**Vom Stromnetz bis zur Gammastrahlung ist alles dieselbe Art von Welle.** Nur Wellenlänge und Frequenz sind verschieden. Was kommt nach dem Infrarot?

[[Animation spektrumreise]]

[[Klick]]

| Strahlung | Entstehung | Beispiel |
| Radiowellen | Elektronen schwingen in der Antenne | [[+]] UKW, DAB+, Fernsehen |
| Mikrowellen | Antenne, Magnetron | [[+]] WLAN, Handy, Radar, GPS |
| Infrarot (IR) | jeder warme Körper | [[+]] Wärmebild, Fernbedienung |
| Licht, 750 bis 380 nm | Elektronen springen im Atom | [[+]] rot (750) bis violett (380) |
| Ultraviolett (UV) | Sonne, Gasentladung | [[+]] Bräunung, Sonnenbrand |
| Röntgen | schnelle Elektronen werden gebremst | [[+]] Knochen, Flughafen |
| Gamma | Atomkern | [[+]] Zerfall, Weltall |

**Mikrowellenherd:** Wassermoleküle sind Dipole. Das Feld (2,45 GHz) dreht sie hin und her, sie stoßen ihre Nachbarn an, das Essen wird warm. Das ist **keine Resonanz**, sonst würde nur die oberste Schicht heiß.""")

A('Übung 1: Spektrum und Wellengleichung', ['ph2-ew-lies-tab', 'em-luecke'])

T('Photonen: Warum UV gefährlich ist und Radio nicht', """**Licht kommt in Portionen, den Photonen.** Um ein Elektron aus einem Atom zu werfen, braucht man etwa 10 eV. Schaffen das viele schwache Photonen gemeinsam?

[[Animation photonenstoss]]

[[Klick]]

Nein. Ein Elektron nimmt immer nur **ein** Photon auf. Es zählt nicht, wie viele kommen, sondern wie stark jedes einzelne ist.

[[Klick]]

**Wie viel Energie hat ein rotes Photon?**

~ h = 6,63 · 10⁻³⁴ J·s
~ λ = 700 nm = 7 · 10⁻⁷ m
~ f = [[c | λ]] [[+]] = [[3 · 10⁸ | 7 · 10⁻⁷]] [[+]] = 4,3 · 10¹⁴ Hz
~ E = h · f [[+]] = 6,63 · 10⁻³⁴ · 4,3 · 10¹⁴ [[+]] = 2,8 · 10⁻¹⁹ J
~ E = [[2,8 · 10⁻¹⁹ | 1,6 · 10⁻¹⁹]] eV [[+]] = 1,8 eV

> **Energie eines Photons**
> ~ E = h · f        E = [[h · c | λ]]
> | Zeichen | Bedeutung | Einheit |
> | E | Energie des Photons | [E] = 1 J, oft 1 eV = 1,6 · 10⁻¹⁹ J |
> | h | Planck’sche Konstante, 6,63 · 10⁻³⁴ | [h] = 1 J · s |
> | f | Frequenz | [f] = 1 Hz |
> **In Worten:** Doppelte Frequenz: doppelte Energie. Doppelte Wellenlänge: halbe Energie.""")

T('Was Strahlung im Körper macht', """**Drei Stufen der Wirkung.** Wo auf der Skala liegt dein Handy?

[[Bild ph-wirkung]]

| Strahlung | ein Photon |
| Handy, 2 GHz | [[+]] 8 µeV |
| rotes Licht | [[+]] 1,8 eV |
| Röntgen, 0,1 nm | [[+]] 12 400 eV |

[[Klick]]

| Wirkung | was passiert | Strahlung |
| Erwärmung | Moleküle wackeln stärker | [[+]] Radio, Mikrowellen, Infrarot |
| photochemisch | Moleküle verändern sich: Sehen, Photosynthese, Sonnenbrand | [[+]] Licht, UV-A, UV-B |
| ionisierend | Elektronen fliegen heraus, Krebsrisiko | [[+]] hartes UV, Röntgen, Gamma |

**Stellung nehmen:** „5G grillt unsere Zellen wie eine Mikrowelle!“ Vergleiche zuerst die Energie eines Photons (8 µeV gegen 10 eV), dann die Leistung (Handy höchstens 2 W, Herd 800 W im geschlossenen Metallkasten). Was ist nachgewiesen, was nicht?""")

T('Linien: der Fingerabdruck der Atome', """**Eine Prise Kochsalz in der Gasflamme:** Die blaue Flamme wird knallgelb. Woher kommt genau diese Farbe?

[[Animation flammenfarbe]]

[[Klick]]

Nach Bohr haben Elektronen im Atom nur bestimmte **Energiestufen**. Im Natrium ist der Sprung 2,1 eV hoch.

~ ΔE = 2,1 eV [[+]] = 2,1 · 1,6 · 10⁻¹⁹ J [[+]] = 3,36 · 10⁻¹⁹ J
~ f = [[ΔE | h]] [[+]] = [[3,36 · 10⁻¹⁹ | 6,63 · 10⁻³⁴]] [[+]] = 5,07 · 10¹⁴ Hz
~ λ = [[c | f]] [[+]] = [[3 · 10⁸ | 5,07 · 10¹⁴]] [[+]] = 5,9 · 10⁻⁷ m [[+]] = 590 nm

Das ist genau das Gelb der alten Straßenlampen.

> **Bohr’sche Frequenzbedingung**
> [[Skizze ph-sprung]]
> ~ ΔE = h · f
> Umgekehrt kann ein Atom nur Photonen mit genau passender Energie **schlucken** (Absorption).
> **In Worten:** Doppelter Energieunterschied im Atom: doppelte Frequenz des Lichts.""")

T('Ein Element aus dem Himmel', """**Jedes Element hat sein eigenes Linienmuster.** Wo die hellen Linien des Gases sind, fehlen die Farben, wenn weißes Licht hindurchgeht.

[[Bild ph-spektren]]

| Spektrum | Entstehung |
| kontinuierlich | [[+]] glühender Körper |
| Emission, helle Linien | [[+]] leuchtendes Gas |
| Absorption, dunkle Linien | [[+]] weißes Licht durch kühleres Gas |

[[Klick]]

**Im Sonnenlicht fehlen viele schmale Farben** (Fraunhofer-Linien), weil die kühlere Gashülle der Sonne sie schluckt. 1868 fand man dort eine gelbe Linie, die zu keinem bekannten Stoff passte. Man nannte das neue Element nach der Sonne (griechisch helios) **Helium**. Erst 27 Jahre später fand man es auf der Erde.

**Mini-Experiment:** Schau schräg über eine CD auf eine Energiesparlampe: einzelne Farben. Bei einer Kerze: ein durchgehender Regenbogen.""")

A('Übung 2: Photonen und Spektren', ['ph2-ew-stufen-tab', 'ph2-ew-wirkung-zuord'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | EM-Welle | schwingende E- und B-Felder, transversal, kein Medium |
> | Wellengleichung | c = λ · f mit c = 3 · 10⁸ m/s |
> | Spektrum | Radio, Mikrowellen, Infrarot, Licht (750 bis 380 nm), UV, Röntgen, Gamma |
> | Photon | E = h · f, ionisierend ab etwa 10 eV |
> | Linien | ΔE = h · f, helle Linien (Emission), dunkle Linien (Absorption) |

**Rückblick:** Braucht Licht ein Medium? Was schwingt, und warum kann Schall das nicht?

**Weiter:** Streifen, Filter und glühende Körper: [[Lernpfad: Licht als Welle und Wärmestrahlung]].""")

A('Selbsttest', ['ph2-ew-st-quecksilber-tab', 'ph2-ew-st-luecke', 'ph2-ew-st-stellung-mc'])

PF('spektrum', 'Elektromagnetische Wellen und das Spektrum',
   'Licht braucht kein Medium: Maxwell in Worten, c = λ·f, eine Reise durch das Spektrum über 20 Zehnerpotenzen, Photonenenergie und Wirkungen (Erwärmung, photochemisch, ionisierend), Linienspektren und die Entdeckung des Heliums, Stellung nehmen zu 5G.',
   'Elektromagnetische Wellen')
PK('spektrum', 'Elektromagnetische Wellen und das Spektrum', ['ph2-ew-wellen-tab', 'em-radio', 'em-spektrum', 'ph2-pk-ew-frequenz', 'ph2-ew-photon', 'ph2-pk-ew-photon-tab', 'em-uv', 'ph2-pk-ew-zuord', 'ph2-ew-helium-mc', 'ph2-pk-ew-luecke', 'ph2-pk-ew-stellung-mc'], 'Elektromagnetische Wellen')

# =====================================================================================================================
# EM-WELLEN 2: Licht als Welle und Wärmestrahlung
# =====================================================================================================================
T('Zwei Lampen, dunkle Streifen?', """**Was glaubst du?** Zwei Taschenlampen leuchten auf dieselbe Wand. Wellen können einander auslöschen. Siehst du dunkle Streifen?

[[Klick]]

Nein. In einer Lampe senden Milliarden Atome, jedes wann es will. Für Streifen müssen die Wellen im **gleichen Takt** schwingen: Das Licht muss **kohärent** sein, wie beim Laser.

[[Klick]]

> **Interferenz: Wellen überlagern sich**
> [[Skizze ph-ueberlag]]
> **Verstärkung** bei einem Gangunterschied von 0, λ, 2λ, …
> **Auslöschung** bei einem Gangunterschied von ½ λ, 1½ λ, …

So arbeitet auch der Kopfhörer mit Antischall.

[[Klick]]

> **Beugung (Huygens)**
> [[Skizze ph-beugung]]
> Jeder Punkt einer Welle ist Ausgangspunkt einer neuen kleinen Welle. Je schmaler der Spalt, desto weiter läuft das Licht **in den Schatten** hinein.

| Modell | erklärt |
| Teilchen (Newton) | [[+]] Schatten, Spiegelung |
| Welle (Huygens) | [[+]] Brechung, Beugung, Interferenz, Polarisation |

**Mini-Experiment:** Halte zwei Finger ganz eng vor eine helle Lampe und schau durch den Spalt: dunkle Linien!""")

T('Zwei Spalte, viele Streifen', """**Thomas Young, 1802:** Er schickt Licht durch zwei enge Spalte. Am Schirm sieht er nicht zwei helle Streifen, sondern viele. Warum?

[[Animation gangunterschied]]

[[Klick]]

| Gangunterschied | im Punkt P |
| 0 | hell (Mitte) |
| ½ λ | [[+]] dunkel |
| λ | [[+]] hell |
| 1½ λ | [[+]] dunkel |
| 2 λ | [[+]] hell |

Mit Teilchen kann man das nicht erklären: Licht plus Licht gibt an manchen Stellen **dunkel**. Das können nur Wellen.

Ein **Gitter** hat statt zwei Spalten viele hundert. Die hellen Stellen werden dadurch schmal und scharf.""")

T('Die Wellenlänge von Licht messen', """**Mit einem Maßband kann man die Wellenlänge von Licht messen.** Der Trick: Im Bild steckt derselbe Winkel α zweimal.

[[Bild ph-doppelspalt]]

~ sin α = [[λ | a]]
~ tan α = [[b | L]]

Bei kleinen Winkeln sind sin α und tan α fast gleich:

~ [[λ | a]] = [[b | L]]  | · a
~ λ = [[a · b | L]]

[[Klick]]

**Grüner Laserpointer** an einem Gitter mit 80 Linien pro mm:

~ a = [[1 mm | 80]] [[+]] = 0,0125 mm [[+]] = 1,25 · 10⁻⁵ m
~ L = 1,5 m
~ b = 6,4 cm = 0,064 m
~ λ = [[a · b | L]] [[+]] = [[1,25 · 10⁻⁵ · 0,064 | 1,5]] [[+]] = 5,33 · 10⁻⁷ m [[+]] = 533 nm

> **Doppelspalt und Gitter** (erste helle Stelle neben der Mitte)
> ~ λ = [[a · b | L]]
> a Abstand der Spalte, b Abstand von der Mitte, L Abstand zum Schirm. **Alles in Meter!**
> **In Worten:** Doppelte Wellenlänge: Die helle Stelle liegt doppelt so weit von der Mitte weg.

[[Klick]]

| Änderung | Streifen |
| Rot statt Grün | [[+]] weiter auseinander (λ größer) |
| mehr Linien pro mm | [[+]] weiter auseinander (a kleiner) |
| weißes Licht | [[+]] Regenbogen, nur die Mitte bleibt weiß |""")

A('Übung 1: Interferenz am Gitter', ['ph2-lw-schirm-tab', 'ph2-lw-gitter-mc'])

T('Polarisation: Licht durch den Lattenzaun', """**Eine Seilwelle kommt durch einen senkrechten Lattenzaun nur, wenn sie senkrecht schwingt.** Geht das auch mit Licht? Dreh das zweite Filter!

[[Animation polfilter]]

[[Klick]]

| Winkel zwischen den Filtern | Helligkeit |
| 0° | 100 % |
| 45° | [[+]] 50 % |
| 90° (gekreuzt) | [[+]] 0 % |

> **Polarisation**
> Normales Licht schwingt in allen Richtungen quer zum Strahl. Ein **Polarisationsfilter** lässt nur **eine** Richtung durch. Gekreuzte Filter sperren alles.
> Das beweist: Licht ist eine **Transversalwelle**. Schall (longitudinal) lässt sich nicht polarisieren.""")

T('Polarisiertes Licht im Alltag', """**Warum tragen viele beim Autofahren und Fischen eine Polbrille?**

[[Bild ph-polbrille]]

Licht, das an Wasser, Glas oder einer nassen Straße gespiegelt wird, ist **waagrecht** polarisiert (beim Brewster-Winkel ganz). Die Brille lässt nur senkrecht schwingendes Licht durch, die Blendung ist weg.

[[Klick]]

**Zucker dreht Licht.** Quarz und Zuckerlösung drehen die Schwingungsrichtung (**optische Aktivität**). Je mehr Zucker, desto größer der Winkel. So misst man den Zuckergehalt.

**Dein Bildschirm (LCD)** nützt beides, schau dir in der Animation oben „LCD-Pixel“ an:

| Spannung am Flüssigkristall | Licht | Pixel |
| aus | [[+]] wird um 90° gedreht, passt durch Filter 2 | [[+]] hell |
| ein | [[+]] wird nicht gedreht | [[+]] dunkel |

Rote, grüne und blaue Pixel mischen alle Farben.

**Mini-Experiment:** Halte eine Polbrille vor den Laptop und dreh sie: Der Bildschirm wird schwarz. Mit einem Stück Klarsichtfolie dazwischen gibt es bunte Muster.""")

A('Übung 2: Polarisation', ['ph2-lw-polfilter-mc', 'ph2-lw-zucker-luecke'])

T('Jeder Körper strahlt', """**Ein Tisch strahlt, eine Glühbirne strahlt, die Sonne strahlt.** Warum sehen wir nur zwei davon im Dunkeln leuchten?

[[Animation gluehkurve]]

[[Klick]]

| T | λ_max | λ_max · T |
| 1450 K | 2000 nm | 2,9 · 10⁻³ K·m |
| 2900 K | [[+]] 1000 nm | [[+]] 2,9 · 10⁻³ K·m |
| 5800 K | [[+]] 500 nm | [[+]] 2,9 · 10⁻³ K·m |

Doppelte Temperatur, halbe Wellenlänge. Das Produkt ist immer gleich.

> **Wien’sches Verschiebungsgesetz**
> [[Skizze ph-mb-wien]]
> ~ λ_max = [[b | T]]
> mit b = 2,9 · 10⁻³ K·m.
> **In Worten:** Doppelte Temperatur (in Kelvin): Das Maximum liegt bei der halben Wellenlänge.

[[Klick]]

**Wie heiß ist der rötliche Stern Aldebaran?** Er strahlt bei 750 nm am stärksten.

~ λ_max = 750 nm = 7,5 · 10⁻⁷ m
~ T = [[b | λ_max]] [[+]] = [[2,9 · 10⁻³ | 7,5 · 10⁻⁷]] [[+]] = 3870 K

Kühler als die Sonne. Genauso misst das Ohrthermometer Fieber: Es berührt nichts, es misst nur die Wärmestrahlung.""")

T('Doppelt so heiß, wie viel mehr?', """**Was glaubst du?** Ein Körper wird von 300 K auf 600 K erhitzt. Strahlt er doppelt, viermal oder sechzehnmal so stark?

[[Klick]]

> **Stefan-Boltzmann-Gesetz**
> [[Skizze ph-mal16]]
> ~ P = σ · A · T⁴
> mit σ = 5,67 · 10⁻⁸ W/(m²·K⁴), A Oberfläche, **T in Kelvin**.
> **In Worten:** Doppelte Oberfläche: doppelte Leistung. Mit der Temperatur wächst die Leistung hoch 4.

2⁴ = 16, also sechzehnmal so stark.

[[Klick]]

**Wie viel strahlst du ab?** Deine Haut strahlt hinaus, die Wände strahlen zurück:

~ T_Haut = 33 °C = 306 K
~ T_Raum = 20 °C = 293 K
~ A = 1,4 m²
~ P = σ · A · (T_Haut⁴ − T_Raum⁴)
~ P = 5,67 · 10⁻⁸ · 1,4 · (306⁴ − 293⁴) W [[+]] = 111 W

So viel wie eine alte Glühbirne. Darum friert man ohne Kleidung schon bei 20 °C.

| Körper | λ_max | sichtbar? |
| Tisch, 300 K | [[+]] rund 10 µm | [[+]] nein, nur Infrarot |
| Glühfaden, 2800 K | [[+]] rund 1000 nm | [[+]] wenig, fast alles Infrarot |
| Sonne, 5800 K | [[+]] 500 nm | [[+]] ja, Maximum im Sichtbaren |
| Rigel, 12 000 K | [[+]] 240 nm | [[+]] ja, bläulich, viel UV |""")

A('Übung 3: Strahlungsgesetze', ['ph2-lw-planck-tab', 'ph2-lw-schmied-mc'])

T('Der Treibhauseffekt', """**Die Erde nimmt Sonnenlicht auf und strahlt Infrarot ab.** Im Gleichgewicht ist beides gleich viel. Was passiert, wenn Gase in der Luft einen Teil des Infrarots abfangen?

[[Animation treibhausspiel]]

[[Klick]]

| Atmosphäre | Temperatur |
| ohne Treibhausgase | −18 °C |
| mit Treibhausgasen | [[+]] +15 °C |
| doppelt so viel CO₂ | [[+]] rund +18 °C |

> **Treibhauseffekt**
> Wasserdampf, CO₂ und Methan lassen **Sonnenlicht durch**, schlucken aber **Infrarot** und strahlen einen Teil zurück. Der Boden wird wärmer, bis wieder gleich viel hinausgeht wie hereinkommt.
> **Natürlich** (33 °C): macht die Erde bewohnbar. **Vom Menschen verstärkt:** macht sie wärmer, als uns lieb ist.""")

T('CO₂ auf dem Berg und Methan im Stall', """**Seit 1958 misst man auf dem Mauna Loa (Hawaii) das CO₂ in der Luft,** bei uns auch am Sonnblick.

[[Bild ph-co2]]

| Jahr | CO₂ in ppm |
| vor 1800 | 280 |
| 1960 | [[+]] 317 |
| 2000 | [[+]] 370 |
| 2024 | [[+]] 424 |

ppm heißt „Teilchen pro Million Teilchen“. Die Erde ist heute schon mehr als 1 °C wärmer als vor der Industrialisierung.

[[Klick]]

**Die Kuh und das Auto:** 1 kg Methan heizt (über 100 Jahre) wie 28 kg CO₂, 1 kg Lachgas wie 270 kg. Eine Milchkuh rülpst rund 100 kg Methan im Jahr.

~ Kuh = 100 kg · 28 [[+]] = 2800 kg CO₂ im Jahr
~ Auto = 160 g CO₂ pro km = 0,16 kg pro km
~ Weg = [[2800 kg | 0,16 kg pro km]] [[+]] = 17 500 km

Eine Kuh heizt also ungefähr so stark wie ein Auto, das im Jahr 17 500 km fährt.

**Stellung nehmen:** „CO₂ ist nur 0,04 % der Luft, so wenig kann nichts bewirken.“ Bedenke: Stickstoff und Sauerstoff (99 %) lassen Infrarot einfach durch.""")

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Interferenz | kohärentes Licht: Gangunterschied λ hell, ½ λ dunkel |
> | Gitter | λ = a · b / L, rot weiter außen als blau |
> | Polarisation | nur bei Transversalwellen, gekreuzte Filter dunkel, LCD |
> | Wien | λ_max = b / T: doppelte Temperatur, halbe Wellenlänge |
> | Stefan-Boltzmann | P = σ · A · T⁴: doppelte Temperatur, 16-fache Leistung |
> | Treibhaus | Sonnenlicht hinein, Infrarot teilweise zurück: +15 °C statt −18 °C |

**Rückblick:** Zurück zu den zwei Taschenlampen: Welches Wort hat gefehlt, damit Streifen entstehen?

**Weiter:** Am Doppelspalt ist Licht eine Welle, am Schirm kommt es als Teilchen an. Das klärt der Lernpfad zur Quantenphysik.""")

A('Selbsttest', ['ph2-lw-st-laser', 'ph2-lw-st-treibhaus-mc', 'ph2-lw-st-stellung-mc'])

PF('licht', 'Licht als Welle und Wärmestrahlung',
   'Kohärenz, Beugung und Interferenz, Wellenlänge am Gitter messen, Polarisation und LCD, Strahlungskurven mit Wien und Stefan-Boltzmann, Sterntemperaturen, Strahlungsbilanz der Erde und Treibhauseffekt, Stellung nehmen zu CO₂.',
   'Elektromagnetische Wellen')
PK('licht', 'Licht als Welle und Wärmestrahlung', ['op-prisma', 'op-doppelspalt', 'ph2-lw-gitter-tab', 'ph2-pk-lw-gitter', 'ph2-pk-lw-abstand-tab', 'ph2-lw-transversal-mc', 'ph2-pk-lw-pol-zuord', 'ph2-lw-wien-tab', 'ph2-pk-lw-wien', 'ph2-lw-stefan', 'ph2-pk-lw-sonne-mc', 'ph2-pk-lw-stellung-mc'], 'Elektromagnetische Wellen')

PFADE, PAKETE = B.PFADE, B.PAKETE
