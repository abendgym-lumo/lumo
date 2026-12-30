"""Physik Modul 2, Themengebiet Astrophysik: Lernpfade „Sternlicht vermessen: Entfernung, Temperatur, Leuchtkraft“ und
„Leben und Tod der Sterne: das Hertzsprung-Russell-Diagramm“ (30.12.2026). 
Aufgaben ph2-as-*, dazu die vorhandenen as-*. Animationen parallaxe, hrd (planck aus den EM-Wellen). Bilder ph-hrd, ph-leuchtkraft, ph-roter-riese, ph-sternleben, ph-zwiebel (ph-spektren aus den EM-Wellen)."""
from physik_pfade_lib import Bau
B = Bau(2)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# ASTROPHYSIK 1: Sternlicht vermessen
# =====================================================================================================================
T('Wie weit ist das?', """**Was glaubst du?** Niemand war je bei einem Stern. Woher wissen wir trotzdem, wie weit er entfernt und wie heiß er ist? A: Raumsonden haben es gemessen. B: Alles steckt in seinem Licht. C: Das sind nur Schätzungen.

[[Klick]]

**B.** Alles, was wir über Sterne wissen, stammt aus ihrem Licht: Entfernung, Bewegung, chemische Zusammensetzung, Temperatur, Leuchtkraft und Größe. Dieser Lernpfad zeigt, wie man das herausholt. Zuerst brauchen wir passende Längeneinheiten, denn der Meter ist im Weltall lächerlich klein:

| Einheit | Bedeutung |
| **1 AE** (Astronomische Einheit) | Abstand Erde–Sonne, 1,5 · 10¹¹ m |
| **1 Lj** (Lichtjahr) | Weg des Lichts in einem Jahr, 9,46 · 10¹⁵ m |
| **1 pc** (Parsec) | Entfernung bei 1″ Parallaxe, 3,26 Lj |

> **Blick in die Vergangenheit:** Ein Lichtjahr ist eine **Strecke**, keine Zeit. Das Sonnenlicht braucht 8 Minuten zu uns, das Licht von Proxima Centauri 4,2 Jahre, das der Andromedagalaxie 2,5 Millionen Jahre. Wir sehen jeden Stern so, wie er war, als sein Licht losflog.

> **Mini-Experiment:** Halte den Daumen vor das Gesicht und schließe abwechselnd das linke und das rechte Auge: Der Daumen springt vor dem Hintergrund hin und her. Streck den Arm aus: Er springt weniger. Diese scheinbare Verschiebung heißt **Parallaxe**, und genau so misst man Sternentfernungen.""")

T('Messstation: Die Parallaxe', """Statt zweier Augen nimmt man zwei Positionen der Erde auf ihrer Bahn, ein halbes Jahr auseinander (300 Millionen km). Ein naher Stern verschiebt sich dann vor den fernen Hintergrundsternen.

[[Animation parallaxe]]

**So gehst du vor:** Stell 2 pc ein, geh auf „Jänner“ und lies die Lage des Sterns an der Skala ab, dann „Juli“. Die halbe Verschiebung ist der Parallaxenwinkel α. Trag ein und wiederhole mit 1 pc, 5 pc, 10 pc. Was passiert mit α, wenn der Stern weiter weg ist?

> **Parallaxenmethode:** Sonne, Erde und Stern bilden ein rechtwinkeliges Dreieck mit dem Erdbahnradius 1 AE als kurzer Seite. Je weiter der Stern, desto kleiner der Winkel α. Misst man α in Bogensekunden (1″ = 1/3600 Grad), gilt:
> ~ L = 1 / α   (L in Parsec, α in Bogensekunden)
> Bei α = 1″ ist der Stern 1 Parsec (Parallaxensekunde) entfernt. Selbst der nächste Stern hat nur 0,77″: Die Winkel sind winzig.

**Grenzen:** Von der Erde aus reicht die Methode etwa 300 Lichtjahre weit, der ESA-Satellit Gaia misst mit 0,00002″ Genauigkeit fast zwei Milliarden Sterne bis über 100 000 Lichtjahre. Für Galaxien braucht man andere Methoden: „Standardkerzen“ mit bekannter Leuchtkraft (Cepheiden) und die Rotverschiebung (nächster Schritt).""")

A('Übung 1: Entfernungen', ['as-lichtjahr', 'ph2-as-parallaxe-tab', 'ph2-as-proxima'])

T('Was uns das Sternlicht verrät', """**Absorptionslinien:** Zerlegt man Sternlicht mit Prisma oder Gitter, fehlen im Regenbogen schmale dunkle Linien. Die heiße Oberfläche sendet alle Farben aus, die kühleren Gase der Sternatmosphäre darüber verschlucken genau jene Wellenlängen, die zu den Energiestufen ihrer Atome passen. Das Linienmuster ist der **Fingerabdruck** jedes Elements.

[[Bild ph-spektren]]

Im Sonnenspektrum heißen die Linien nach ihrem Entdecker Fraunhofer-Linien. Helium wurde 1868 zuerst in der Sonne entdeckt (griechisch helios), erst später auf der Erde. Sterne bestehen zu rund 73 % aus Wasserstoff und 25 % aus Helium.

[[Klick]]

**Doppler-Effekt beim Licht:** Vom Rettungsauto kennst du es: Kommt es näher, klingt es höher. Bei Licht genauso, nur sieht man es an den Linien, deren Lage man aus dem Labor kennt:

| Linien verschoben nach … | Der Stern … |
| **rot** (größere Wellenlänge) | entfernt sich |
| **blau** (kleinere Wellenlänge) | nähert sich |

Je größer die Verschiebung, desto schneller. So misst man Sterngeschwindigkeiten, die Rotation von Galaxien und findet Planeten, die ihren Stern zum Wackeln bringen. Christian Doppler, Salzburger, hat den Effekt 1842 in Prag an Sternen vorhergesagt.

[[Klick]]

**Hubble-Gesetz:** Edwin Hubble fand in den 1920er-Jahren: Fast alle Galaxien zeigen Rotverschiebung, und zwar umso stärker, je weiter sie weg sind.

> ~ v = H · R        H ≈ 70 km/s pro Megaparsec
> Eine Galaxie in 1 Mpc entfernt sich mit 70 km/s, in 10 Mpc mit 700 km/s. Deutung: Der **Raum selbst dehnt sich aus**, wie ein Hefeteig mit Rosinen. Zurückgerechnet war alles vor **13,8 Milliarden Jahren** in einem Punkt: der Urknall. Umgekehrt gibt die Rotverschiebung die Entfernung ferner Galaxien.

**Stellung nehmen:** „Alle fliegen von uns weg, also sind wir das Zentrum.“ Was sieht eine Rosine im aufgehenden Teig?""")

A('Übung 2: Spektrum, Doppler, Hubble', ['ph2-as-linien-luecke', 'as-rotverschiebung', 'ph2-as-hubble'])

T('Messstation: Farbe und Temperatur', """Rote Sterne sind kühl, blaue heiß. Warum? Ein heißer Körper strahlt alle Wellenlängen ab, am stärksten aber bei einer bestimmten Wellenlänge λ_max, und die wandert mit steigender Temperatur zu kürzeren Wellen (Lernpfad [[Lernpfad: Licht als Welle und Wärmestrahlung]]).

[[Animation planck]]

**So gehst du vor:** Stell 3000 K, 6000 K und 12 000 K ein, lies λ_max ab und trag ein. Prüfe an deinen Werten: Ist λ_max · T immer gleich groß?

> **Wien’sches Verschiebungsgesetz:**
> ~ λ_max · T = b        T = b / λ_max        b = 2,9 · 10⁻³ K·m
> **Wega,** der hellste Stern am Sommerhimmel: Ihr Strahlungsmaximum liegt bei 302 nm (UV), also T = 2,9 · 10⁻³ / (302 · 10⁻⁹) = **9600 K**. Darum leuchtet sie bläulich weiß.

| Spektralklasse, Farbe | Temperatur, Beispiel |
| O, B blau | über 10 000 K, Spica |
| A, F weiß | 6000 bis 10 000 K, Sirius |
| G gelb | 5200 bis 6000 K, Sonne |
| K orange | 3700 bis 5200 K, Arktur |
| M rot | unter 3700 K, Antares |

Merkspruch der Astronomen: „Oh, Be A Fine Girl/Guy, Kiss Me.“""")

T('Leuchtkraft und Beleuchtungsstärke', """**Leuchtkraft L** ist die gesamte Leistung, die ein Stern in alle Richtungen abstrahlt (in Watt). Sie hängt von Temperatur **und** Oberfläche ab:

> **Stefan-Boltzmann-Gesetz:**
> ~ L = σ · A · T⁴        A = 4 · r² · π        σ = 5,67 · 10⁻⁸ W/(m²·K⁴)
> Ein doppelt so heißer Stern strahlt bei gleicher Größe **16-mal** so viel ab. Ein kühler Stern kann trotzdem eine riesige Leuchtkraft haben, wenn er riesig ist.

[[Klick]]

Wie hell uns ein Stern **erscheint**, hängt zusätzlich von der Entfernung ab. Die Leistung, die pro Quadratmeter bei uns ankommt, heißt **Beleuchtungsstärke E** (W/m²):

[[Bild ph-leuchtkraft]]

> ~ E = L / (4 · R² · π)        L = 4 · R² · π · E
> Doppelter Abstand, ein Viertel. Für die Sonne misst man außerhalb der Atmosphäre die **Solarkonstante S = 1360 W/m²**.

[[Klick]]

**Sirius vermessen, ohne vom Sessel aufzustehen.** Der hellste Stern am Nachthimmel: λ_max = 293 nm, bei uns kommen E = 1,17 · 10⁻⁷ W/m² an, Entfernung R = 8,6 Lj = 8,14 · 10¹⁶ m:

| Schritt | Rechnung |
| Temperatur | T = b/λ_max = 9900 K |
| Leuchtkraft | L = 4 · R² · π · E = 9,7 · 10²⁷ W, 25-mal die Sonne |
| Radius | r = √(L / (4·π·σ·T⁴)) = 1,2 · 10⁹ m, 1,7-mal die Sonne |

**Stimmt die Methode?** Der Test ist unser eigener Stern: Rechnet man bei der Sonne genauso, kommt fast genau der Radius heraus, den man auch direkt messen kann (696 000 km).

**Antares** (Skorpion, 3600 K, 76 000 L☉) kommt so auf 700 Sonnenradien. Säße er an der Stelle der Sonne, wären Merkur, Venus, Erde und Mars verschluckt.""")

A('Übung 3: Sterne vermessen', ['as-farbe', 'ph2-as-wien', 'ph2-as-wega-tab'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Einheiten | 1 AE = 1,5 · 10¹¹ m; 1 Lj = 9,46 · 10¹⁵ m (Strecke!); 1 pc = 3,26 Lj |
> | Parallaxe | halbe Verschiebung Jänner–Juli; L = 1/α pc; je kleiner α, desto weiter |
> | Spektrallinien | Absorption in der Sternatmosphäre: Fingerabdruck der Elemente |
> | Doppler | rot = entfernt sich, blau = nähert sich; Verschiebung ∝ Geschwindigkeit |
> | Hubble | v = H · R; Raum dehnt sich aus; Urknall vor 13,8 Mrd. Jahren |
> | Wien | λ_max · T = 2,9 · 10⁻³ K·m; rot kühl, blau heiß; Wega 302 nm → 9600 K |
> | Leuchtkraft | L = σ · 4r²π · T⁴; Beleuchtungsstärke E = L/(4R²π), bei uns von der Sonne 1360 W/m² |

**Rückblick:** Was hast du am Anfang geglaubt, woher wir die Temperatur eines Sterns kennen? Welche drei Größen von Sirius hast du aus seinem Licht berechnet, und wie prüft man die Methode?

**Weiter:** Trägt man Leuchtkraft gegen Temperatur auf, ordnen sich die Sterne in Gruppen, und man kann ihr Leben ablesen: Lernpfad [[Lernpfad: Leben und Tod der Sterne: das Hertzsprung-Russell-Diagramm]].""")

A('Selbsttest', ['ph2-as-st-parallaxe-mc', 'ph2-as-st-pollux-tab', 'ph2-as-st-zentrum-mc'])

PF('sternlicht', 'Sternlicht vermessen: Entfernung, Temperatur, Leuchtkraft',
   'Astronomische Einheiten, Parallaxe als Messstation, Absorptionslinien, Doppler-Effekt und Hubble-Gesetz (Stellung nehmen: Zentrum?), Wien’sches Gesetz mit der Planck-Messstation, Stefan-Boltzmann, Leuchtkraft und Beleuchtungsstärke, Beispiel „Sirius vermessen“.',
   'Astrophysik')
PK('sternlicht', 'Sternlicht vermessen: Entfernung, Temperatur, Leuchtkraft', ['ph2-pk-as-parsec', 'ph2-pk-as-einheiten-zuord', 'ph2-pk-as-doppler-mc', 'ph2-pk-as-hubble-tab', 'ph2-as-mars', 'ph2-pk-as-arktur-tab', 'ph2-pk-as-stellung-mc'], 'Astrophysik')

# =====================================================================================================================
# ASTROPHYSIK 2: Leben und Tod der Sterne
# =====================================================================================================================
T('Warum fällt die Sonne nicht zusammen?', """**Was glaubst du?** Die Gravitation zieht alle Teile der Sonne zur Mitte, seit 4,6 Milliarden Jahren. Warum ist sie nicht längst zu einem Klumpen zusammengestürzt? A: Sie dreht sich. B: Der heiße Gasdruck hält dagegen. C: Sie ist innen hohl.

[[Klick]]

**B.** Das ganze Sternenleben ist ein Kräftemessen:

| Gegenspieler | wirkt |
| **Gravitation** | nach innen, stärker bei mehr Masse |
| **Gasdruck** (Teilchenbewegung) | nach außen, stärker bei höherer Temperatur |

Solange die Kernfusion die abgestrahlte Energie nachliefert, halten sich beide die Waage. Geht der Brennstoff aus, gewinnt die Gravitation. Das ist der rote Faden dieses Lernpfads.

[[Klick]]

**Wie ein Stern entsteht:** In einer kalten Gas- und Staubwolke (Wasserstoff, Helium) überwiegt irgendwo die Gravitation, die Wolke stürzt zusammen.

| Schritt | Was passiert |
| 1 Kontraktion | Lageenergie wird Wärme: ein **Protostern** |
| 2 Scheibe | dreht sich immer schneller (wie am Drehsessel, [[Lernpfad: Kreisbewegung und Drehimpuls]]); daraus Planeten |
| 3 Zündung | bei 10 Millionen K zündet H → He, der Stern leuchtet und ist stabil |

**Wetten wir?** Ein Stern mit 20 Sonnenmassen hat 20-mal so viel Brennstoff wie die Sonne. Tom wettet, dass er auch 20-mal so lang leuchtet. Mia wettet dagegen. Wer gewinnt? Die Antwort kommt in Schritt 4.""")

T('Experimentierstation: Das Hertzsprung-Russell-Diagramm', """Um 1910 trugen Hertzsprung und Russell Sterne in ein Diagramm ein: nach oben die Leuchtkraft, nach rechts die Temperatur (Achtung: nach rechts **kühler**). Die Sterne liegen nicht beliebig, sondern in wenigen Gruppen.

[[Animation hrd]]

**So gehst du vor:** Stell einen Stern mit 3500 K und 1000 L☉ ein: Wie groß muss er sein? Dann 20 000 K und 0,01 L☉. Dann einen Punkt auf der Hauptreihe. Trag jeweils ein. Zum Schluss „Weg der Sonne“.

> **Größe aus dem HRD ablesen:** Wegen L = σ · 4r²π · T⁴ strahlen zwei Sterne gleicher Temperatur (übereinander im Diagramm) pro Quadratmeter gleich viel. Der leuchtkräftigere muss die **größere Oberfläche** haben. Die größten Sterne stehen rechts oben, die kleinsten links unten.

| Gruppe | Lage und Bedeutung |
| **Hauptreihe** | Diagonale; 90 % aller Sterne, Wasserstoffbrennen; links oben heiß und massereich, rechts unten rote Zwerge |
| **Rote Riesen, Überriesen** | rechts oben: kühl, aber riesig |
| **Weiße Zwerge** | links unten: heiß, aber winzig (erdgroß) |""")

A('Übung 1: Im HRD lesen', ['ph2-as-gleichgewicht-mc', 'as-hrd-klick', 'as-hrd'])

T('Hauptreihe, Lebensdauer und der Rote Riese', """[[Bild ph-hrd]]

**Zwei Riesen am Sommerhimmel:** Tief im Süden glüht rötlich **Antares**, das Herz des Skorpions (3600 K, 700 Sonnenradien). Hoch oben strahlt weiß **Deneb** im Schwan (8500 K, 200 Sonnenradien). Deneb ist rund 2000 Lichtjahre weg und gehört trotzdem zu den hellsten Sternen am Himmel. Beide stehen ganz oben im HRD und werden als Supernova enden.

**Wer lebt länger?** Den Großteil ihres Lebens fusionieren Sterne auf der Hauptreihe Wasserstoff zu Helium ([[Lernpfad: Kernfusion]]). Massereiche Sterne haben mehr Brennstoff, aber ihre stärkere Gravitation verlangt im Kern höheren Druck und höhere Temperatur: Die Fusion rast.

| Masse | Lebensdauer auf der Hauptreihe |
| 0,1 M☉ (roter Zwerg, 3000 K) | über 1000 Milliarden Jahre |
| 1 M☉ (Sonne, 5800 K) | 10 Milliarden Jahre |
| 15 M☉ (blauer Riese, 30 000 K) | 15 Millionen Jahre |

Mia gewinnt: Der Stern mit 20 Sonnenmassen leuchtet nur rund 10 Millionen Jahre, 1000-mal **kürzer** als die Sonne. Ein Sportwagen mit großem Tank, der trotzdem ständig an der Zapfsäule steht.

[[Klick]]

**Der Rote Riese:** Ist der Wasserstoff im Kern verbraucht, fehlt dort die Energiequelle. Der Kern verliert Druck, zieht sich zusammen und wird dabei **heißer**. In einer Schale um den Kern fusioniert weiter Wasserstoff, und die Hülle bläht sich gewaltig auf. Die Oberfläche wird kühler und rot, die Leuchtkraft steigt wegen der riesigen Fläche. Bei 100 Millionen K zündet im Kern das Heliumbrennen (He → C, O).

[[Bild ph-roter-riese]]

In rund 5 Milliarden Jahren bläht sich die Sonne bis etwa zur Erdbahn auf. Merkur und Venus werden verschluckt, die Erde ist dann längst unbewohnbar.""")

A('Übung 2: Leben der Sterne', ['ph2-as-radius-mc', 'ph2-as-lebensdauer-luecke', 'as-sonne'])

T('Das Ende der Sterne', """Wie ein Stern endet, hängt nur von seiner Masse ab.

| Anfangsmasse | Ende |
| bis etwa 8 M☉ (auch die Sonne) | Roter Riese, **Planetarischer Nebel**, **Weißer Zwerg** |
| etwa 8 bis 25 M☉ | Überriese, **Supernova**, **Neutronenstern** |
| über etwa 25 M☉ | Überriese, Supernova, **Schwarzes Loch** |

**Sterne wie die Sonne:** Nach dem Heliumbrennen reicht die Temperatur für weitere Fusionen nicht. Der Stern stößt seine Hülle sanft ab, sie leuchtet als Planetarischer Nebel (zum Beispiel der Hantelnebel im Sternbild Fuchs, mit einem guten Fernglas zu sehen). Mit Planeten hat er nichts zu tun, er sah nur in alten Fernrohren so rund aus. Der heiße Kern, erdgroß und eine Sonnenmasse schwer, hält als **Weißer Zwerg** durch den Druck der Elektronen stand und kühlt über Milliarden Jahre aus.

[[Klick]]

**Massereiche Sterne** fusionieren weiter: Kohlenstoff, Sauerstoff, Neon, Silizium, wie eine Zwiebel in Schalen. Ganz innen sammelt sich Eisen.

[[Bild ph-zwiebel]]

Beim Eisen ist Schluss: Es hat die größte Bindungsenergie pro Nukleon ([[Lernpfad: Bindungsenergie und Massendefekt]]), Fusion liefert nichts mehr. Erreicht der Eisenkern 1,4 Sonnenmassen, bricht er in Sekundenbruchteilen zusammen, Protonen und Elektronen werden zu Neutronen, die Hülle prallt ab: eine **Supernova**, wochenlang so hell wie eine ganze Galaxie. Übrig bleibt ein **Neutronenstern** (20 km, so groß wie Wien, ein Teelöffel wiegt Milliarden Tonnen) oder, ab etwa 3 Sonnenmassen Restkern, ein **Schwarzes Loch** ([[Lernpfad: E = m·c², GPS und Schwarze Löcher]]).

[[Bild ph-sternleben]]

**Stellung nehmen:** „Wir sind Sternenstaub.“ Poesie oder Physik? Fast alle Elemente außer Wasserstoff und Helium wurden in Sternen erbrütet und bei ihrem Tod verteilt, Gold und Uran erst bei Supernovae und Neutronenstern-Kollisionen. Der Kohlenstoff in deinem Körper war einmal in einem Stern, der vor der Sonne gestorben ist.""")

A('Übung 3: Wie Sterne enden', ['as-hrd-riese', 'ph2-as-ende-zuord', 'ph2-as-neutronenstern-tab'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Gleichgewicht | Gravitation nach innen gegen Gasdruck nach außen; Fusion liefert nach |
> | Entstehung | Wolke stürzt zusammen, Protostern, Scheibe, Zündung bei 10 Mio. K |
> | HRD | oben leuchtkräftig, rechts kühl; Hauptreihe diagonal, Riesen rechts oben, Weiße Zwerge links unten |
> | Größe | gleiche T übereinander: leuchtkräftiger = größer; r = √L · (5800/T)² |
> | Lebensdauer | mehr Masse, kürzeres Leben: 15 M☉ 15 Mio. Jahre, Sonne 10 Mrd. Jahre |
> | Roter Riese | Kern schrumpft und heizt, Hülle bläht sich bis zur Erdbahn, Heliumbrennen |
> | Ende | bis 8 M☉: Planetarischer Nebel + Weißer Zwerg; schwerer: Supernova, Neutronenstern oder Schwarzes Loch |

**Rückblick:** Warum hat Tom die Wette verloren? Und die Frage vom Anfang: Was hält die Sonne auf, und was passiert, wenn das nicht mehr geht?

**Weiter:** Woher die Energie der Fusion kommt, steht im Lernpfad [[Lernpfad: Kernfusion]]; wie man Temperatur und Leuchtkraft misst, im Lernpfad [[Lernpfad: Sternlicht vermessen: Entfernung, Temperatur, Leuchtkraft]].""")

A('Selbsttest', ['ph2-as-st-tagebuch-luecke', 'as-hrd-ende', 'ph2-as-st-riese-mc', 'ph2-as-st-antares-mc'])

PF('sterne', 'Leben und Tod der Sterne: das Hertzsprung-Russell-Diagramm',
   'Gravitation gegen Gasdruck, Sternentstehung, HRD als Experimentierstation (Größe ablesen), Antares und Deneb, Lebensdauer und Masse, Roter Riese, Ende der Sterne (Planetarischer Nebel, Weißer Zwerg, Supernova, Neutronenstern, Schwarzes Loch), Stellung nehmen: Sternenstaub.',
   'Astrophysik')
PK('sterne', 'Leben und Tod der Sterne: das Hertzsprung-Russell-Diagramm', ['ph2-pk-as-hrd-zuord', 'ph2-pk-as-lebensdauer-mc', 'ph2-pk-as-riese-luecke', 'ph2-pk-as-deneb', 'ph2-pk-as-schwarzschild', 'ph2-pk-as-zwiebel-mc', 'ph2-pk-as-sternenstaub-mc'], 'Astrophysik')

PFADE, PAKETE = B.PFADE, B.PAKETE
