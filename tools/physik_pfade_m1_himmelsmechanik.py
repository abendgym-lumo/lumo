"""Physik Modul 1, Themengebiet Himmelsmechanik: Lernpfade „Weltbilder und Kepler“ und „Gravitation und Satelliten“ (30.12.2026).
Aufgaben ph1-hm-*. Animationen ueberholen, kepler, newtonkanone. Bilder ph-cavendish, ph-geostationaer, ph-bahnkraft.
Der Titel „Gravitation und Satelliten“ wird im Lernpfad „Kräfte im Alltag“ verlinkt."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

g_fall = [
 {'x': 'Abstand vom Erdmittelpunkt in Erdradien', 'y': 'g in m/s²', 'xmax': 4, 'ymax': 10, 'xstep': 1, 'ystep': 2,
  'kurven': [{'f': '9.81/(x*x)', 'von': 1, 'bis': 4, 'name': 'g = G·M/r²'}],
  'marken': [{'x': 1, 'y': 9.81, 't': 'Boden', 'pos': 'or'}, {'x': 1.063, 'y': 8.7, 't': 'ISS: 8,7', 'pos': 'or'}, {'x': 2, 'y': 2.45, 't': '¼', 'pos': 'or'}, {'x': 3, 'y': 1.09, 't': '⅑', 'pos': 'or'}],
  'unter': 'Fallbeschleunigung über der Erde: In der Höhe der ISS ist g nur 11 % kleiner als am Boden. Beim doppelten Abstand vom Mittelpunkt ein Viertel, beim dreifachen ein Neuntel.'},
]

# =====================================================================================================================
# HIMMELSMECHANIK 1: Weltbilder und Kepler
# =====================================================================================================================
T('Warum läuft der Mars rückwärts?', """**Wer den Mars über Monate beobachtet, sieht ihn vor den Sternen langsam nach Osten wandern. Dann bleibt er stehen, läuft ein paar Wochen rückwärts und dreht wieder um: eine Schleife.** Was glaubst du: Bremst der Mars wirklich ab und fährt zurück?

[[Klick]]

Nein. Die Schleife ist ein **Überholeffekt**: Die Erde läuft auf der Innenbahn und ist schneller. Überholt sie den Mars, scheint er vor den fernen Sternen zurückzubleiben, so wie ein langsames Auto rückwärts zu fahren scheint, wenn du es überholst.

[[Animation ueberholen]]

> | Weltbild | Kernidee |
> | **geozentrisch** (Aristoteles, Ptolemäus um 150) | Erde ruht in der Mitte; Schleifen mit Hilfskreisen (Epizykeln) erklärt |
> | **heliozentrisch** (Kopernikus 1543, Kepler, Galilei) | Sonne in der Mitte; Erde dreht sich täglich und läuft jährlich um die Sonne; Schleifen = Überholen |

Galilei sah 1610 mit dem Fernrohr die vier großen **Jupitermonde**: Himmelskörper, die nicht um die Erde kreisen. Das geozentrische Weltbild war damit nicht mehr zu halten. Kopernikus nahm noch Kreisbahnen an; die richtige Bahnform fand Johannes Kepler, 14 Jahre lang Mathematiker in Linz.""")

T('Messstation: Keplers Ellipsen', """**Tycho Brahe vermaß die Planeten jahrzehntelang ohne Fernrohr; Kepler rechnete jahrelang** und fand drei Gesetze.

[[Animation kepler]]

**So gehst du vor:** Stell die Bahn stark elliptisch ein. Vergleiche die Geschwindigkeit nahe der Sonne (Perihel) und fern von ihr (Aphel). Die beiden gefärbten Flächen werden in gleicher Zeit überstrichen: Vergleiche sie. Dann stell die Erdbahn ein (e = 0,017): Siehst du noch eine Ellipse?

[[Klick]]

> **1. Kepler-Gesetz:** Die Planeten bewegen sich auf **Ellipsen**, in deren einem **Brennpunkt** die Sonne steht.
> **2. Kepler-Gesetz (Flächensatz):** Die Verbindungslinie Sonne–Planet überstreicht in gleichen Zeiten **gleich große Flächen**. In Sonnennähe ist der Planet schneller.

[[Bild ph-bahnkraft]]

**Warum wird ein Komet zur Sonne hin schneller?** Es ist wie beim Radfahren im Hügelland: Auf dem Hinweg „fällt“ er zur Sonne, die Anziehung zieht ihn auch nach vorne. Auf dem Rückweg geht es „bergauf“, sie zieht ihn auch nach hinten. Was von der Kraft quer zur Bahn zeigt, macht nur die Kurve. (Im Lernpfad Drehimpuls: L = m · r · v bleibt gleich, kleineres r heißt größeres v.)

**Jahreszeiten auf dem Mars:** Die Marsbahn ist deutlich elliptischer als unsere. Im Herbst der Nordhalbkugel ist der Mars der Sonne am nächsten und läuft am schnellsten: Dieser Herbst dauert nur **143 Marstage**, der Frühling **193**. Die Jahreszeiten selbst kommen aber auf dem Mars wie auf der Erde von der **Achsneigung**, nicht vom Abstand. Die Erde ist der Sonne Anfang Jänner am nächsten, mitten in unserem Winter.""")

A('Übung 1: Weltbilder und Ellipsen', ['hm-kepler', 'ph1-hm-schleife-mc', 'ph1-hm-marsherbst-mc'])

T('Das dritte Kepler-Gesetz', """**Je weiter ein Planet von der Sonne weg ist, desto länger braucht er für einen Umlauf.** Merkur 88 Tage, Erde 1 Jahr, Neptun 165 Jahre. Gibt es eine Regel?

[[Klick]]

> **3. Kepler-Gesetz:** Die Quadrate der Umlaufzeiten verhalten sich wie die dritten Potenzen der großen Halbachsen:
> ~ T² / a³ = C    für alle Planeten gleich
> Misst man T in **Jahren** und a in **Astronomischen Einheiten** (1 AE = 149,6 Mio. km = Abstand Erde–Sonne), ist C = 1: **T² = a³**.

**Beispiel:** Ein Asteroid braucht 8 Jahre für einen Umlauf. a³ = T² = 64, also a = ∛64 = **4 AE**: Er läuft zwischen Mars und Jupiter.

**Galileis vier Jupitermonde** halten sich an dieselbe Regel. Die Messwerte (a in Mio. km, T in Tagen):

| Mond | a | T | T² / a³ |
| Io | 0,422 | 1,77 | 41,7 |
| Europa | 0,671 | 3,55 | 41,7 |
| Ganymed | 1,070 | 7,15 | 41,7 |
| Kallisto | 1,883 | 16,69 | 41,7 |

Wieder ist T² / a³ für alle gleich, nur mit einer anderen Konstante C als bei der Sonne. C hängt von der Masse des Zentralkörpers ab, siehe Lernpfad [[Lernpfad: Gravitation und Satelliten]].

**Unser Sonnensystem:** vier Gesteinsplaneten innen (Merkur, Venus, Erde, Mars), Asteroidengürtel, vier Gasriesen außen (Jupiter, Saturn, Uranus, Neptun), dahinter Zwergplaneten wie Pluto. Die Sonne enthält 99,9 % der Masse.""")

A('Übung 2: Drittes Kepler-Gesetz', ['ph1-hm-saturnmonde-tab', 'ph1-hm-jupiter', 'ph1-hm-luecke'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Planetenschleife | Überholeffekt der schnelleren Erde (heliozentrisch) |
> | Weltbilder | geozentrisch (Ptolemäus, Epizykel) → heliozentrisch (Kopernikus, Galilei: Jupitermonde) |
> | Kepler 1 | Ellipsen, Sonne im Brennpunkt |
> | Kepler 2 | gleiche Flächen in gleichen Zeiten; Perihel schnell, Aphel langsam |
> | Kepler 3 | T² / a³ = C; in Jahren und AE: T² = a³ |
> | Jahreszeiten | Ursache ist die Achsneigung, nicht der Abstand; die Ellipse macht sie verschieden lang |

**Rückblick:** Die Marsschleife: Was hast du zuerst vermutet? Erkläre sie jetzt mit zwei Sätzen und dem Wort „überholen“.

**Weiter:** Kepler beschrieb, wie sich die Planeten bewegen. Newton erklärte, warum: Lernpfad [[Lernpfad: Gravitation und Satelliten]].""")

A('Selbsttest', ['ph1-hm-st-komet-mc', 'ph1-hm-st-saturn', 'ph1-hm-st-stellung-mc'])

PF('kepler', 'Weltbilder und Kepler',
   'Marsschleife und Überholeffekt, geozentrisch und heliozentrisch, Keplers drei Gesetze an der Messstation, Jahreszeiten auf dem Mars, Jupitermonde nachrechnen.',
   'Himmelsmechanik')
PK('kepler', 'Weltbilder und Kepler', ['hm-licht', 'ph1-pk-hm-venus', 'ph1-pk-hm-halley-tab', 'ph1-pk-hm-zuord', 'ph1-pk-hm-ellipse-mc', 'ph1-pk-hm-luecke', 'ph1-pk-hm-stellung-mc'], 'Himmelsmechanik')

# =====================================================================================================================
# HIMMELSMECHANIK 2: Gravitation und Satelliten
# =====================================================================================================================
T('Warum fällt der Mond nicht herunter?', """**Der Apfel fällt vom Baum. Der Mond, sagt Newton, wird von derselben Kraft angezogen.** Warum fällt er dann nicht auf die Erde? Was glaubst du?

[[Klick]]

Er **fällt** ständig, nur fällt er daneben. Der Mond bewegt sich schnell seitwärts (1 km/s); die Erde zieht ihn dauernd aus der geraden Bahn zu sich hin, und zwar genau so stark, dass er im Kreis herum fällt. Ohne Gravitation würde er geradeaus davonfliegen, ohne Seitwärtsbewegung herunterfallen.

> **Gravitationsgesetz (Newton 1687):** Zwei Körper ziehen einander an mit
> ~ F = G · M · m / r²
> M, m Massen in kg, r Abstand der Mittelpunkte in m, G = 6,67 · 10⁻¹¹ N · m²/kg² (Gravitationskonstante). **Dreifacher Abstand: ein Neuntel der Kraft** (r steht im Quadrat). Die Kraft wirkt auf beide Körper gleich groß (Wechselwirkung), auch auf die Erde durch den Apfel.

Zwei Personen (70 kg, 60 kg) in 1 m Abstand ziehen sich mit 2,8 · 10⁻⁷ N an, dem Gewicht eines Staubkorns. Spürbar wird die Gravitation nur, wenn ein Körper riesig ist.

[[Bild ph-cavendish]]

**Cavendish wog die Erde:** 1798 maß er mit einer **Drehwaage** die winzige Anziehung zwischen Bleikugeln: Zwei kleine Kugeln hängen an einem Stab an einem dünnen Draht, zwei große Kugeln werden daneben gestellt, der Stab dreht sich ein kleines Stück, ein Lichtzeiger macht die Drehung sichtbar. Die Kugeln müssen schwer und genau rund sein, und es darf kein Luftzug gehen: Cavendish las die Skala mit einem Fernrohr von außerhalb des Raums ab. So bekam man G und damit die Masse der Erde: 5,97 · 10²⁴ kg.

**Einen Planeten wiegen, ohne ihn zu heben:** Das Gewicht eines Steins auf dem Boden ist nichts anderes als die Gravitationskraft: m · g = G · M · m / R². Die Masse m des Steins kürzt sich: **M = g · R² / G**. **Beispiel Mars:** Eine Sonde misst g = 3,71 m/s², der Radius ist 3390 km. M = 3,71 · (3,39 · 10⁶)² : 6,67 · 10⁻¹¹ = **6,4 · 10²³ kg**, ein Neuntel der Erde.

[[Grafik 1]]""", g_fall)

T('Messstation: Newtons Kanonenberg', """**Newton dachte sich eine Kanone auf einem sehr hohen Berg.** Je schneller die Kugel, desto weiter fällt sie, bis sie um die ganze Erde herum fällt.

[[Animation newtonkanone]]

**So gehst du vor:** Steigere die Geschwindigkeit in Schritten. Bei welchem Tempo trifft die Kugel nicht mehr auf? Bei welchem kommt sie nie zurück? Vergleiche mit den Werten unten.

[[Klick]]

> **Kreisbahnbedingung:** Die Gravitation liefert die Zentripetalkraft.
> ~ m · v² / r = G · M · m / r²    also    v = √(G · M / r)
> Die Bahngeschwindigkeit hängt nur von der Masse M des Zentralkörpers und vom Bahnradius r ab, **nicht von der Masse m** des Satelliten (sie kürzt sich).

| kosmische Geschwindigkeit | Wert | Bedeutung |
| 1. (Kreisbahn) | 7,9 km/s | knapp über dem Boden um die Erde |
| 2. (Flucht) | 11,2 km/s | entkommt der Erde für immer (= √2 · v₁) |
| 3. | 16,7 km/s | verlässt das Sonnensystem |

Zwischen 7,9 und 11,2 km/s sind die Bahnen Ellipsen, darüber Hyperbeln. Raketen starten senkrecht, um schnell aus der dichten Luft zu kommen, und kippen dann in die Waagrechte.

**ISS** in 400 km Höhe: r = 6370 + 400 = 6770 km. v = √(6,67 · 10⁻¹¹ · 5,97 · 10²⁴ : 6,77 · 10⁶) = **7,67 km/s** = 27 600 km/h, Umlauf T = 2πr / v = 5540 s = **92 min**, 16 Sonnenaufgänge am Tag.

**Schwerelos, aber nicht ohne Schwerkraft:** In 400 km Höhe ist g noch 8,7 m/s². Die Astronauten schweben, weil Station und Besatzung gemeinsam **frei fallen**, wie die Kanonenkugel. Schwerelosigkeit heißt: alles fällt gleich schnell, nichts drückt gegen den Boden.""")

A('Übung 1: Gravitationsgesetz', ['ph1-hm-sonde-mc', 'ph1-hm-mondmasse-tab', 'ph1-hm-kraft'])

T('Satelliten und das dritte Kepler-Gesetz', """**Fernsehsatelliten stehen scheinbar still am Himmel.** In Kenia zeigt die Schüssel senkrecht nach oben, bei uns schräg nach Süden, und am Nordpol gibt es gar kein Satellitenfernsehen. Warum?

[[Klick]]

Setzt man in die Kreisbahnbedingung v = 2πr / T ein, folgt:

> ~ T² / r³ = 4π² / (G · M)
> Das ist das **dritte Kepler-Gesetz**, hergeleitet aus dem Gravitationsgesetz. Die Konstante hängt nur von der Masse M des Zentralkörpers ab. Kennt man T und r eines einzigen Satelliten oder Mondes, kann man M ausrechnen: Mit der Erdbahn (r = 1,496 · 10¹¹ m, T = 1 Jahr) ergibt sich die **Sonnenmasse 1,99 · 10³⁰ kg**, 330 000 Erdmassen.

**Geostationär:** Der Satellit muss die Erde genau in einer Erdumdrehung umrunden (23 h 56 min), in Drehrichtung der Erde, über dem Äquator. Aus T folgt r = 42 150 km, also **35 800 km Höhe**, fast sechs Erdradien. Niedriger geht nicht: Ein tieferer Satellit ist schneller (v = √(GM/r)) und überholt die Erddrehung.

[[Bild ph-geostationaer]]

**Kein Fernsehen am Nordpol:** Der Mittelpunkt jeder Satellitenbahn ist der Erdmittelpunkt, denn dorthin zieht die Gravitation. Stillstehen und zugleich mit der Erde mitlaufen geht deshalb nur auf dem Kreis über dem Äquator, und der liegt vom Pol aus unter dem Horizont. Ein Satellit, der einfach über dem Pol „hängt“, würde wie ein Stein herunterfallen. Polarstationen benutzen deshalb viele tiefe Satelliten, die abwechselnd vorbeiziehen.

| Bahn | Höhe | Umlaufzeit | v |
| ISS | 400 km | 92 min | 7,7 km/s |
| GPS | 20 200 km | 12 h | 3,9 km/s |
| geostationär | 35 800 km | 23 h 56 min | 3,1 km/s |
| Mond | 384 000 km | 27,3 d | 1,0 km/s |

**Auch die Sonne wackelt:** Kräfte wirken immer auf beide Körper. Jupiter zieht an der Sonne genauso stark wie sie an ihm. Beide kreisen deshalb um ihren **gemeinsamen Schwerpunkt**, und der liegt 742 000 km vom Sonnenmittelpunkt entfernt, knapp außerhalb der Sonne (Radius 696 000 km). So ein Wackeln verrät Planeten bei fernen Sternen. Bei uns merkt man die gegenseitige Anziehung am Meer: Der Mond zieht am Wasser, es entstehen die **Gezeiten**.""")

A('Übung 2: Satelliten', ['hm-iss', 'ph1-hm-iss-tab', 'ph1-hm-pol-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Gravitationsgesetz | F = G · M · m / r²; dreifacher Abstand, ein Neuntel |
> | G messen | Cavendish, Drehwaage (1798) |
> | Planeten wiegen | m · g = G · M · m / R², also M = g · R² / G |
> | gemeinsamer Schwerpunkt | beide Körper bewegen sich; auch die Sonne wackelt |
> | Kreisbahn | F_Z = F_G: v = √(GM/r), unabhängig von m |
> | kosmische v | 7,9 km/s Kreis, 11,2 km/s Flucht, 16,7 km/s Sonnensystem |
> | Schwerelos | gemeinsamer freier Fall, nicht „keine Schwerkraft“ |
> | geostationär | T = 23 h 56 min, 35 800 km, nur über dem Äquator |

**Rückblick:** Warum fällt der Mond nicht herunter? Antworte jetzt mit den Wörtern „fällt“ und „seitwärts“.""")

A('Selbsttest', ['ph1-hm-st-mond', 'ph1-hm-st-luecke', 'ph1-hm-st-stellung2-mc'])

PF('gravitation', 'Gravitation und Satelliten',
   'Apfel und Mond: Gravitationsgesetz, Cavendish, den Mars wiegen, Newtons Kanonenberg an der Messstation, ISS und Schwerelosigkeit, kosmische Geschwindigkeiten, geostationäre Satelliten.',
   'Himmelsmechanik')
PK('gravitation', 'Gravitation und Satelliten', ['hm-mond', 'ph1-pk-hm-hoehe', 'ph1-pk-hm-gps-tab', 'ph1-pk-hm-sonne', 'ph1-pk-hm-zuord2', 'ph1-pk-hm-flucht-mc', 'ph1-pk-hm-sonnenwackeln-mc'], 'Himmelsmechanik')

PFADE, PAKETE = B.PFADE, B.PAKETE
