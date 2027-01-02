"""Physik Modul 2, Themengebiet Astrophysik: Lernpfade „Sternlicht vermessen: Entfernung, Temperatur, Leuchtkraft“ und
„Leben und Tod der Sterne: das Hertzsprung-Russell-Diagramm“ (31.12.2026, neu gestaltet: Zahlen vor der Formel, Zeichnungen, Tabellen schrittweise).
Aufgaben ph2-as-*, dazu die vorhandenen as-*. Animationen lichtpost, sternsprung, dopplerstern, hefeteig, gluehkurve, lichtflaeche, sterngleichgewicht, hrdwachst, sterntank, sonnenleben, supernova.
Bilder ph-parallaxe, ph-spektren, ph-doppler, ph-leuchtkraft, ph-gleichgewicht, ph-geburt, ph-hrd, ph-riesenbau, ph-sternleben."""
from physik_pfade_lib import Bau
B = Bau(2)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# ASTROPHYSIK 1: Sternlicht vermessen
# =====================================================================================================================
T('Wie weit ist das?', """**Was glaubst du?** Niemand war je bei einem Stern. Woher wissen wir trotzdem, wie weit er entfernt und wie heiß er ist?

[[Animation lichtpost]]

| | Woher? |
| A | Raumsonden waren dort und haben gemessen. |
| B | Alles steckt in seinem Licht. |
| C | Das sind nur Schätzungen. |

[[Klick]]

**B stimmt.** Und das Licht ist lange unterwegs: Wir sehen jeden Stern so, wie er **früher** war.

[[Klick]]

**Wie weit kommt das Licht in einem Jahr?**

~ c = 3 · 10⁸ m/s
~ t = 365 · 24 · 3600 s [[+]] = 3,15 · 10⁷ s
~ s = c · t [[+]] = 9,5 · 10¹⁵ m

| Einheit | Bedeutung | in Metern |
| **1 AE** (Astronomische Einheit) | [[+]] Abstand Erde–Sonne | [[+]] 1,5 · 10¹¹ m |
| **1 Lj** (Lichtjahr) | [[+]] Weg des Lichts in einem Jahr | [[+]] 9,5 · 10¹⁵ m |
| **1 pc** (Parsec) | [[+]] 3,26 Lichtjahre | [[+]] 3,1 · 10¹⁶ m |

> **Lichtjahr**
> Ein Lichtjahr ist eine **Strecke**, keine Zeit.
> Wer weit hinausschaut, schaut in die **Vergangenheit**.""")

T('Der Daumensprung am Himmel', """**Mini-Experiment:** Streck den Daumen aus und schließ abwechselnd das linke und das rechte Auge. Der Daumen springt vor dem Hintergrund. Hol ihn näher heran: Springt er mehr oder weniger?

[[Animation sternsprung]]

[[Klick]]

Die beiden „Augen“ sind die Erde im Jänner und im Juli. Der halbe Sprung heißt **Parallaxe** α. Man misst sie in Bogensekunden: 1″ ist der 3600. Teil von einem Grad.

| α in ″ | 1 | 0,5 | 0,1 |
| Entfernung L in pc | [[+]] 1 | [[+]] 2 | [[+]] 10 |

Halber Winkel, doppelte Entfernung.

[[Klick]]

> **Entfernung aus der Parallaxe**
> [[Skizze ph-parallaxe]]
> ~ L = [[1 | α]]
> | Zeichen | Bedeutung | Einheit |
> | L | Entfernung | [L] = 1 pc (Parsec) |
> | α | Parallaxe | [α] = 1″ (Bogensekunde) |
> **In Worten:** Je kleiner der Sprung am Himmel, desto weiter weg ist der Stern.

[[Klick]]

**Der nächste Stern, Proxima Centauri,** hat α = 0,77″:

~ L = [[1 | 0,77]] [[+]] = 1,3 pc
~ L = 1,3 · 3,26 Lj [[+]] = 4,2 Lj

Schon beim nächsten Stern ist der Winkel so klein wie eine 1-Euro-Münze in 6 km Entfernung. Der Satellit Gaia misst noch viel kleinere Winkel, so kennt man die Entfernung von mehr als einer Milliarde Sternen. Bei fernen Galaxien hilft nur ein anderer Trick. Er kommt gleich.""")

A('Übung 1: Entfernungen', ['ph2-as-winkel-tab', 'as-lichtjahr'])

T('Der Fingerabdruck im Sternlicht', """**Woraus besteht ein Stern?** Zerlegt man sein Licht, fehlen im Regenbogen schmale dunkle Linien.

[[Bild ph-spektren]]

| Schritt | was passiert |
| 1 | [[+]] Die heiße Oberfläche sendet alle Farben aus. |
| 2 | [[+]] Das Gas darüber, die Sternatmosphäre, ist kühler. |
| 3 | [[+]] Seine Atome schlucken nur die Farben, die zu ihren Energiestufen passen. |
| 4 | [[+]] Diese Farben fehlen: dunkle Linien. |

[[Klick]]

> **Absorptionslinien**
> Jedes Element hat sein eigenes Linienmuster, seinen **Fingerabdruck**.
> So weiß man: Sterne bestehen vor allem aus **Wasserstoff** (rund 73 %) und **Helium** (rund 25 %).

Helium hat man 1868 zuerst in der Sonne entdeckt, erst später auf der Erde. Daher der Name: helios heißt Sonne.""")

T('Kommt er näher oder fliegt er weg?', """**Vom Rettungsauto kennst du es:** Kommt es näher, klingt das Horn höher. Beim Licht geht das auch.

[[Animation dopplerstern]]

[[Klick]]

Die Linien im Labor kennt man genau. Man vergleicht:

| Linien verschoben nach … | Der Stern … |
| [[+]] **Rot** | [[+]] entfernt sich |
| [[+]] **Blau** | [[+]] kommt näher |
| [[+]] gar nicht | [[+]] behält seinen Abstand |

> **Doppler-Effekt beim Licht**
> [[Skizze ph-doppler]]
> Je größer die Verschiebung, desto **schneller**.

[[Klick]]

**Wozu das gut ist:** Manche Sterne wackeln regelmäßig, einmal rot, einmal blau. Dann kreist ein Planet um sie, den man selbst gar nicht sieht.

Christian Doppler aus Salzburg hat den Effekt 1842 vorhergesagt.""")

T('Das Weltall geht auf wie ein Hefeteig', """**Edwin Hubble** fand in den 1920er-Jahren: Fast alle Galaxien zeigen Rotverschiebung. Sie fliegen von uns weg! Sind wir also der Mittelpunkt?

[[Animation hefeteig]]

[[Klick]]

| Entfernung R in Mpc | 1 | 10 | 100 |
| Geschwindigkeit v in km/s | [[+]] 70 | [[+]] 700 | [[+]] 7000 |

10-mal so weit, 10-mal so schnell. 1 Mpc (Megaparsec) sind rund 3 Millionen Lichtjahre.

> **Hubble-Gesetz**
> ~ v = H · R
> H ≈ 70 km/s pro Megaparsec
> Nicht die Galaxien fliegen, der **Raum selbst** dehnt sich aus.
> **In Worten:** Je weiter weg eine Galaxie ist, desto schneller entfernt sie sich.

Das ist der andere Trick: Aus der Rotverschiebung bekommt man v und daraus die Entfernung.

[[Klick]]

**Wie lange ist das her?** Eine Galaxie ist heute 1 Mpc = 3,1 · 10¹⁹ km entfernt und wird mit 70 km/s weitergetragen. Wann war sie bei uns?

~ t = [[R | v]] [[+]] = [[3,1 · 10¹⁹ km | 70 km/s]] [[+]] = 4,4 · 10¹⁷ s

Das sind 14 Milliarden Jahre. Genauer sagt man heute: **13,8 Milliarden Jahre**. Damals war alles dicht beisammen, das war der **Urknall**.

[[Klick]]

**Nimm Stellung:** „Alle fliegen von uns weg, also sind wir das Zentrum.“ Was sagt die Rosine C dazu?""")

A('Übung 2: Spektrum und Hubble', ['ph2-as-flucht-tab', 'ph2-as-linien-luecke'])

T('Die Farbe verrät die Temperatur', """**Rot ist kühl, Blau ist heiß.** Bei Sternen ist es umgekehrt wie beim Wasserhahn. Warum?

[[Animation gluehkurve]]

[[Klick]]

Je heißer, desto weiter links liegt das Maximum λ_max ([[Lernpfad: Licht als Welle und Wärmestrahlung]]):

| T in K | 2900 | 5800 | 11600 |
| λ_max in nm | [[+]] 1000 | [[+]] 500 | [[+]] 250 |

Doppelt so heiß, halbe Wellenlänge.

[[Klick]]

**Wega,** der hellste Stern am Sommerhimmel, hat λ_max = 302 nm:

~ T = [[2,9 · 10⁻³ | λ_max]] [[+]] = [[2,9 · 10⁻³ | 302 · 10⁻⁹]] [[+]] = 9600 K

Darum leuchtet sie bläulich weiß.

[[Klick]]

> **Wien’sches Verschiebungsgesetz**
> ~ λ_max · T = 2,9 · 10⁻³ K·m
> ~ T = [[2,9 · 10⁻³ K·m | λ_max]]
> **In Worten:** Je heißer der Stern, desto kürzer die Wellenlänge, bei der er am stärksten strahlt.

[[Klick]]

| Klasse | Farbe | Temperatur | Beispiel |
| O, B | [[+]] blau | [[+]] über 10 000 K | [[+]] Spica |
| A, F | [[+]] weiß | [[+]] 6000 bis 10 000 K | [[+]] Sirius |
| G | [[+]] gelb | [[+]] 5200 bis 6000 K | [[+]] Sonne |
| K | [[+]] orange | [[+]] 3700 bis 5200 K | [[+]] Arktur |
| M | [[+]] rot | [[+]] unter 3700 K | [[+]] Antares |

Merkspruch: „Oh, Be A Fine Girl/Guy, Kiss Me.“""")

T('Warum ferne Sterne schwach leuchten', """**36 Lichtpunkte gehen durch ein Feld.** Wie viele treffen ein Feld, das doppelt so weit weg ist?

[[Animation lichtflaeche]]

[[Klick]]

| Abstand | 1 | 2 | 3 |
| Felder | [[+]] 1 | [[+]] 4 | [[+]] 9 |
| Punkte je Feld | [[+]] 36 | [[+]] 9 | [[+]] 4 |

Doppelter Abstand: ein **Viertel**. Dreifacher Abstand: ein **Neuntel**.

[[Klick]]

**Wie viel Leistung strahlt die Sonne ab?** Bei der Erde treffen auf 1 m² genau 1360 W (**Solarkonstante**). Diese Quadratmeter liegen auf einer riesigen Kugel mit dem Radius R = 1,5 · 10¹¹ m:

~ A = 4 · R² · π [[+]] = 4 · (1,5 · 10¹¹)² · π [[+]] = 2,8 · 10²³ m²
~ L = A · E [[+]] = 2,8 · 10²³ · 1360 W [[+]] = 3,8 · 10²⁶ W

In einer Sekunde ist das mehr Energie, als die ganze Menschheit in 500 000 Jahren braucht.

[[Klick]]

> **Leuchtkraft und Beleuchtungsstärke**
> [[Skizze ph-leuchtkraft]]
> ~ L = 4 · R² · π · E
> | Zeichen | Bedeutung | Einheit |
> | L | Leuchtkraft: gesamte Leistung des Sterns | [L] = 1 W |
> | E | Beleuchtungsstärke: kommt bei uns auf 1 m² an | [E] = 1 W/m² |
> | R | Abstand vom Stern | [R] = 1 m |
> **In Worten:** Leuchten zwei Sterne am Himmel gleich hell, dann strahlt der weiter entfernte in Wirklichkeit mehr ab.""")

T('Sirius vermessen, ohne vom Sessel aufzustehen', """**Sirius ist der hellste Stern am Nachthimmel.** Drei Dinge hat man gemessen:

| Messung | Wert |
| Maximum im Spektrum λ_max | [[+]] 293 nm |
| Beleuchtungsstärke E bei uns | [[+]] 1,17 · 10⁻⁷ W/m² |
| Entfernung R (Parallaxe) | [[+]] 8,14 · 10¹⁶ m |

[[Klick]]

**1. Wie heiß ist er?**

~ T = [[2,9 · 10⁻³ | 293 · 10⁻⁹]] [[+]] = 9900 K

[[Klick]]

**2. Wie viel strahlt er ab?**

~ L = 4 · R² · π · E [[+]] = 4 · (8,14 · 10¹⁶)² · π · 1,17 · 10⁻⁷ [[+]] = 9,7 · 10²⁷ W

[[Klick]]

**3. Wie groß ist er?** Ein heißer Körper strahlt umso mehr ab, je größer seine Oberfläche ist, und noch viel stärker, je heißer er ist:

> **Stefan-Boltzmann-Gesetz**
> ~ L = σ · 4 · r² · π · T⁴
> σ = 5,67 · 10⁻⁸ W/(m²·K⁴)
> **In Worten:** Je größer und je heißer der Stern, desto mehr strahlt er ab. Doppelter Radius: 4-mal so viel. Doppelt so heiß: **16-mal** so viel.

~ r² = [[L | 4 · π · σ · T⁴]] [[+]] = [[9,7 · 10²⁷ | 4 · π · 5,67 · 10⁻⁸ · 9900⁴]] [[+]] = 1,42 · 10¹⁸ m²
~ r = √(1,42 · 10¹⁸) [[+]] = 1,2 · 10⁹ m

[[Klick]]

**Vergleich mit der Sonne:**

| | Sonne | Sirius | Vergleich |
| Temperatur | 5800 K | [[+]] 9900 K | [[+]] 1,7-mal so heiß |
| Leuchtkraft | 3,8 · 10²⁶ W | [[+]] 9,7 · 10²⁷ W | [[+]] 25-mal so stark |
| Radius | 7 · 10⁸ m | [[+]] 1,2 · 10⁹ m | [[+]] 1,7-mal so groß |

**Kann man das überprüfen?** Ja, an der Sonne: Man rechnet genauso und bekommt fast genau den Radius, den man auch direkt messen kann.""")

A('Übung 3: Sterne vermessen', ['ph2-as-abstand-tab', 'as-farbe'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Einheiten | 1 AE = 1,5 · 10¹¹ m; 1 Lj = 9,5 · 10¹⁵ m (Strecke!); 1 pc = 3,26 Lj |
> | Parallaxe | L = 1/α; je kleiner der Winkel, desto weiter der Stern |
> | Dunkle Linien | Fingerabdruck der Elemente in der Sternatmosphäre |
> | Doppler | nach Rot: entfernt sich; nach Blau: kommt näher |
> | Hubble | v = H · R; der Raum dehnt sich aus; Urknall vor 13,8 Mrd. Jahren |
> | Wien | λ_max · T = 2,9 · 10⁻³ K·m; rot kühl, blau heiß |
> | Leuchtkraft | L = 4 · R² · π · E; doppelter Abstand: ein Viertel |
> | Stefan-Boltzmann | L = σ · 4 · r² · π · T⁴; daraus die Größe des Sterns |

**Rückblick:** Woher kennen wir die Temperatur, die Leuchtkraft und die Größe von Sirius? Und wie prüft man, ob die Methode stimmt?

**Weiter:** Trägt man Leuchtkraft und Temperatur vieler Sterne in ein Diagramm ein, kann man ihr Leben ablesen: [[Lernpfad: Leben und Tod der Sterne: das Hertzsprung-Russell-Diagramm]].""")

A('Selbsttest', ['ph2-as-st-parallaxe-mc', 'ph2-as-st-pollux-tab', 'ph2-as-st-zentrum-mc'])

PF('sternlicht', 'Sternlicht vermessen: Entfernung, Temperatur, Leuchtkraft',
   'Lichtjahr und Parsec, Parallaxe als Daumensprung, dunkle Linien als Fingerabdruck, Doppler-Effekt, Hubble-Gesetz am Hefeteig (Stellung nehmen: Zentrum?), Farbe und Temperatur, Leuchtkraft und Beleuchtungsstärke, Beispiel „Sirius vermessen“.',
   'Astrophysik')
PK('sternlicht', 'Sternlicht vermessen: Entfernung, Temperatur, Leuchtkraft', ['ph2-pk-as-einheiten-zuord', 'ph2-as-proxima', 'ph2-pk-as-doppler-mc', 'as-rotverschiebung', 'ph2-pk-as-hubble-tab', 'ph2-as-wien', 'ph2-as-mars', 'ph2-as-wega-tab', 'ph2-pk-as-arktur-tab', 'ph2-pk-as-stellung-mc'], 'Astrophysik')

# =====================================================================================================================
# ASTROPHYSIK 2: Leben und Tod der Sterne
# =====================================================================================================================
T('Warum fällt die Sonne nicht zusammen?', """**Was glaubst du?** Die Gravitation zieht alle Teile der Sonne zur Mitte, seit 4,6 Milliarden Jahren. Warum ist sie noch nicht zusammengestürzt?

[[Animation sterngleichgewicht]]

| | Warum? |
| A | Sie dreht sich. |
| B | Der heiße Gasdruck hält dagegen. |
| C | Sie ist innen hohl. |

[[Klick]]

**B stimmt.** Das ganze Leben eines Sterns ist ein Kräftemessen:

| | wirkt | wird stärker bei |
| **Gravitation** | [[+]] nach innen | [[+]] mehr Masse |
| **Gasdruck** | [[+]] nach außen | [[+]] höherer Temperatur |

> **Gleichgewicht im Stern**
> [[Skizze ph-gleichgewicht]]
> Die **Kernfusion** heizt nach. Darum bleiben beide gleich stark.
> Geht der Brennstoff aus, gewinnt die **Gravitation**.""")

T('Wie ein Stern entsteht', """**Am Anfang ist eine kalte Wolke** aus Wasserstoff, Helium und etwas Staub.

[[Bild ph-geburt]]

| Schritt | was passiert |
| 1 | [[+]] Die Gravitation zieht die Wolke zusammen. Dabei wird sie heiß. |
| 2 | [[+]] Sie dreht sich immer schneller, wie die Eisläuferin mit angelegten Armen. Außen bleibt eine Scheibe. |
| 3 | [[+]] Bei 10 Millionen Grad zündet die Fusion: Der Stern leuchtet. Aus der Scheibe werden Planeten. |

[[Klick]]

**Wetten wir?** Ein Stern mit 10 Sonnenmassen hat 10-mal so viel Brennstoff wie die Sonne. Tom wettet, dass er auch 10-mal so lang leuchtet. Mia wettet dagegen. Wer gewinnt? Die Antwort kommt nach der ersten Übung.""")

T('Ein Diagramm für alle Sterne', """**Um 1910 hatten Hertzsprung und Russell dieselbe Idee:** Jeder Stern bekommt einen Punkt, nach oben die Leuchtkraft, nach rechts die Temperatur. Liegen die Punkte kreuz und quer?

[[Animation hrdwachst]]

[[Klick]]

Nein, sie liegen in drei Gruppen:

| Gruppe | Lage | Bedeutung |
| **Hauptreihe** | [[+]] Diagonale | [[+]] 90 % aller Sterne, auch die Sonne |
| **Riesen** | [[+]] rechts oben | [[+]] kühl, aber riesig |
| **Weiße Zwerge** | [[+]] links unten | [[+]] heiß, aber so klein wie die Erde |

L☉ heißt: Leuchtkraft der Sonne.""")

T('Wie groß ist der Stern? Das Diagramm weiß es', """**Zwei Sterne sind gleich heiß.** Dann leuchtet jeder Quadratmeter gleich stark. Einer hat aber die 100-fache Leuchtkraft:

[[Bild ph-hrd]]

| | Leuchtkraft | Oberfläche | Radius |
| Stern 1 | 1 | 1 | 1 |
| Stern 2 | 100 | [[+]] 100 | [[+]] 10 |

Er muss 100-mal so viel Fläche haben, also den 10-fachen Radius.

[[Klick]]

> **Größe im HRD**
> ~ L = σ · 4 · r² · π · T⁴
> **In Worten:** Übereinander im Diagramm heißt: gleich heiß. Der obere Stern strahlt mehr ab, also ist er **größer**.
> Rechts oben stehen die **größten**, links unten die **kleinsten** Sterne.

[[Klick]]

**Wie groß ist Antares,** das rote Herz des Skorpions? Er hat 76 000 L☉ und nur 3600 K, die Sonne 5800 K.

Wäre er so heiß wie die Sonne:

~ r = √(76 000) [[+]] = 276 Sonnenradien

Er ist aber kühler, jeder Quadratmeter leuchtet schwächer. Also muss er noch größer sein:

~ r = 276 · ([[5800 | 3600]])² [[+]] = 276 · 2,6 [[+]] = 718 Sonnenradien

Rund 700 Sonnenradien: An der Stelle der Sonne würde er Merkur, Venus, Erde und Mars verschlucken.""")

A('Übung 1: Im HRD lesen', ['as-hrd-klick', 'ph2-as-hrd-tab'])

T('Wer lebt länger?', """**Jetzt wird die Wette aufgelöst.**

[[Animation sterntank]]

[[Klick]]

| | Sonne | Stern mit 10 Sonnenmassen |
| Brennstoff | 1 | [[+]] 10-mal so viel |
| Verbrauch | 1 | [[+]] 5000-mal so viel |

~ t = [[10 | 5000]] · 10 Mrd. Jahre [[+]] = 0,02 Mrd. Jahre [[+]] = 20 Mio. Jahre

Mia gewinnt. Der große Stern ist wie ein Sportwagen: großer Tank, aber ständig an der Zapfsäule.

[[Klick]]

**Warum verbraucht er so viel?** Mehr Masse, stärkere Gravitation. Er braucht mehr Gasdruck, also eine höhere Temperatur im Kern. Dann läuft die Fusion viel schneller ([[Lernpfad: Kernfusion]]).

| Stern | Farbe | Lebensdauer |
| 0,1 Sonnenmassen | [[+]] rot, 3000 K | [[+]] über 1000 Mrd. Jahre |
| 1 Sonnenmasse | [[+]] gelb, 5800 K | [[+]] 10 Mrd. Jahre |
| 10 Sonnenmassen | [[+]] blau, 25 000 K | [[+]] 20 Mio. Jahre |

> **Masse und Lebensdauer**
> Je **größer** die Masse, desto **kürzer** lebt der Stern.""")

T('Die Sonne wird ein Roter Riese', """**Und wie geht es mit unserer Sonne weiter?**

[[Animation sonnenleben]]

[[Klick]]

| Zeit | was passiert |
| heute | [[+]] Hauptreihe: Im Kern wird Wasserstoff zu Helium. |
| in 5 Mrd. Jahren | [[+]] Der Wasserstoff im Kern ist aus. |
| danach | [[+]] Der Kern schrumpft und wird **heißer**. |
| | [[+]] Rundherum brennt der Wasserstoff weiter, die Hülle bläht sich auf. |
| | [[+]] Außen wird sie kühler und rot: ein **Roter Riese**. |

[[Bild ph-riesenbau]]

Merkur und Venus werden verschluckt. Die Erde ist da schon längst unbewohnbar.

[[Klick]]

Im Kern hat es dann 100 Millionen Grad. Jetzt zündet **Helium** und wird zu Kohlenstoff und Sauerstoff.

> **Roter Riese**
> Kern: klein und sehr heiß. Hülle: riesig und kühl.
> Kühl und trotzdem hell, weil die **Oberfläche** so groß ist.""")

A('Übung 2: Leben der Sterne', ['ph2-as-tank-tab', 'as-hrd-riese'])

T('Wie Sterne enden', """**Leichte Sterne gehen leise, schwere mit einem Knall.** Was passiert in einem schweren Stern?

[[Animation supernova]]

[[Klick]]

**Beim Eisen ist Schluss:** Es hat fast die größte Bindungsenergie pro Nukleon ([[Lernpfad: Bindungsenergie und Massendefekt]]). Verschmelzen bringt keine Energie mehr. Der Kern stürzt in Sekundenbruchteilen zusammen, die Hülle explodiert.

[[Klick]]

> **Die Masse entscheidet**
> [[Skizze ph-sternleben]]

[[Klick]]

| Überrest | wie groß | wie schwer |
| **Weißer Zwerg** | [[+]] wie die Erde | [[+]] halbe bis 1,4 Sonnenmassen |
| **Neutronenstern** | [[+]] 20 km, wie Wien | [[+]] 1,4 bis 3 Sonnenmassen |
| **Schwarzes Loch** | [[+]] ab 9 km Radius | [[+]] mehr als 3 Sonnenmassen |

Ein **Planetarischer Nebel** hat nichts mit Planeten zu tun. Er ist die abgestoßene Hülle eines Sterns und sah in alten Fernrohren nur so rund aus. Den Hantelnebel im Sternbild Fuchs sieht man schon mit einem guten Fernglas.""")

T('Sind wir Sternenstaub?', """**Woher kommen die Atome in deinem Körper?** Nach dem Urknall gab es fast nur Wasserstoff und Helium.

| Element | im Körper | entstanden in |
| Wasserstoff | im Wasser | [[+]] im Urknall |
| Kohlenstoff, Sauerstoff | überall | [[+]] in Sternen, bei der Fusion |
| Eisen | im Blut | [[+]] in schweren Sternen und Supernovae |
| Iod | in der Schilddrüse | [[+]] vor allem bei Kollisionen von Neutronensternen |

[[Klick]]

Beim Tod der Sterne werden die Elemente im Weltall verteilt. Daraus entstehen neue Sterne, Planeten und irgendwann du.

**Nimm Stellung:** „Wir sind Sternenstaub.“ Ist das Poesie oder Physik?""")

A('Übung 3: Wie Sterne enden', ['ph2-as-ende-zuord', 'ph2-as-neutronenstern-tab'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Gleichgewicht | Gravitation nach innen, Gasdruck nach außen; die Fusion heizt nach |
> | Entstehung | Wolke fällt zusammen, Scheibe, Zündung bei 10 Mio. Grad |
> | HRD | oben leuchtstark, rechts kühl; Hauptreihe, Riesen, Weiße Zwerge |
> | Größe | gleich heiß, aber heller heißt größer; Riesen rechts oben |
> | Lebensdauer | mehr Masse, kürzeres Leben: Sonne 10 Mrd. Jahre, 10 Sonnenmassen 20 Mio. Jahre |
> | Roter Riese | Kern schrumpft und wird heißer, Hülle bläht sich auf |
> | Ende | bis 8 Sonnenmassen Weißer Zwerg; schwerer: Supernova, dann Neutronenstern oder Schwarzes Loch |

**Rückblick:** Warum hat Tom die Wette verloren? Und was hält die Sonne heute auf, damit sie nicht zusammenstürzt?

**Weiter:** Woher die Energie kommt, steht im [[Lernpfad: Kernfusion]]. Wie man Temperatur und Leuchtkraft misst, im [[Lernpfad: Sternlicht vermessen: Entfernung, Temperatur, Leuchtkraft]].""")

A('Selbsttest', ['ph2-as-st-tagebuch-luecke', 'as-hrd-ende', 'ph2-as-st-antares-mc'])

PF('sterne', 'Leben und Tod der Sterne: das Hertzsprung-Russell-Diagramm',
   'Gravitation gegen Gasdruck, Sternentstehung, das HRD Stern für Stern, Größe ablesen (Antares), die Wette um die Lebensdauer, Roter Riese, Supernova, Weißer Zwerg, Neutronenstern und Schwarzes Loch, Stellung nehmen: Sternenstaub.',
   'Astrophysik')
PK('sterne', 'Leben und Tod der Sterne: das Hertzsprung-Russell-Diagramm', ['ph2-as-gleichgewicht-mc', 'ph2-pk-as-hrd-zuord', 'ph2-as-radius-mc', 'ph2-as-lebensdauer-luecke', 'ph2-pk-as-lebensdauer-mc', 'ph2-pk-as-riese-luecke', 'ph2-as-st-riese-mc', 'ph2-pk-as-deneb', 'ph2-pk-as-zwiebel-mc', 'ph2-pk-as-schwarzschild', 'ph2-pk-as-sternenstaub-mc'], 'Astrophysik')

PFADE, PAKETE = B.PFADE, B.PAKETE
