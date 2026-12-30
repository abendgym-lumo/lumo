"""Physik Modul 2, Themengebiet Relativitätstheorie: Lernpfade „Lichtuhr, Zeitdilatation und Längenkontraktion“ und
„E = m·c², GPS und Schwarze Löcher“ (30.12.2026). Themenpool 14 (14A Michelson-Morley, Postulate, Alpha Centauri 0,9c,
Zwillingsparadoxon, Alltag; 14B Einstein, absolute und relative Größen, Lichtuhr, Längenkontraktion, Myonen, τ).
Quelle: Skriptum „Relativitätstheorie“ (Fassung 2026) mit Muster- und Übungsbeispielen, Übungsblatt.
Aufgaben ph2-rt-*, dazu die vorhandenen rt-*. Animationen lichtuhr, beschleuniger, gps. Bilder ph-michelson, ph-myonen, ph-aequivalenz, ph-trichter."""
from physik_pfade_lib import Bau
B = Bau(2)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# RELATIVITÄT 1: Lichtuhr, Zeitdilatation und Längenkontraktion
# =====================================================================================================================
T('Merkt man, dass der Zug fährt?', """**Was glaubst du?** Du sitzt im Railjet, der ganz ruhig mit 200 km/h geradeaus fährt, Fenster verdunkelt. Kannst du mit einem Experiment herausfinden, ob der Zug fährt oder steht?

[[Klick]]

Nein. Ein fallender Ball fällt senkrecht, der Kaffee bleibt in der Tasse. **Relativitätsprinzip (Galilei, Newton):** In allen **Inertialsystemen** (kräftefrei, gleichförmig bewegt) laufen die mechanischen Vorgänge gleich ab. Erst Bremsen, Beschleunigen oder eine Kurve spürst du.

**Klassische Addition:** Du wirfst im Zug (80 km/h) einen Ball mit 10 km/h nach vorn. Am Bahndamm hat er 90 km/h. Raum und Zeit sind dabei für alle gleich: **absolut**.

**Die Ätherhypothese:** Wasserwellen brauchen Wasser, Schall braucht Luft. Also braucht Licht den „Äther“, der ruhend das All füllt? Dann müsste die Erde (30 km/s um die Sonne) einen Ätherwind spüren: Licht in Flugrichtung langsamer (c − v), gegen die Flugrichtung schneller (c + v).

[[Bild ph-michelson]]

**Michelson und Morley 1887:** Ein halbdurchlässiger Spiegel teilt den Strahl, zwei gleich lange Arme, Interferenz am Schirm. Dreht man den Apparat, müsste sich das Streifenmuster verschieben. **Ergebnis: keine Verschiebung,** zu keiner Tages- und Jahreszeit. Licht ist in alle Richtungen gleich schnell.

| Zum Experiment (Maturafrage) | richtig? |
| nicht genau genug, musste wiederholt werden | falsch: genau genug für den erwarteten Effekt |
| zeigte keinen Unterschied und war wertlos | falsch: das „negative“ Ergebnis war die Erkenntnis |
| legt nahe, den Äther fallen zu lassen | **richtig** |
| brachte keine neuen Erkenntnisse über den Äther | falsch |""")

T('Einsteins Postulate: Was ist absolut, was relativ?', """**Einstein 1905, 26 Jahre alt, Patentamt Bern:** Er nahm Michelson und Morley ernst und baute die **Spezielle Relativitätstheorie** auf zwei Annahmen:

> **Die Postulate von Einstein:**
> **1. Relativitätsprinzip:** Alle Inertialsysteme sind gleichberechtigt. Alle Naturgesetze, auch die für Licht, gelten in jedem gleich. Es gibt keinen absoluten Raum und keinen Äther.
> **2. Konstanz der Lichtgeschwindigkeit:** Licht ist im Vakuum für alle Beobachter gleich schnell, egal wie sich Quelle und Beobachter bewegen:
> ~ c = 3 · 10⁸ m/s

[[Klick]]

Das zweite Postulat ist revolutionär: Der Scheinwerfer des fahrenden Zuges hat am Bahndamm genau c, nicht c + v. Und weil c = Weg / Zeit für alle gleich ist, können **Weg und Zeit nicht mehr für alle gleich** sein.

| Größe | klassisch → Einstein |
| Lichtgeschwindigkeit c | relativ → **absolut** |
| Zeit, Länge | absolut → **relativ** |
| Masse | absolut → relativ |

**Stellung nehmen (Maturafrage):** „Alles ist relativ!“ Stimmt das? Nenne eine absolute und zwei relative Größen. (Gerade weil c absolut ist, müssen Zeit und Raum relativ sein.)

**Relativität der Gleichzeitigkeit:** Blitze schlagen vorn und hinten in einen fahrenden Zug ein. Für den Beobachter am Bahndamm in der Mitte kommen beide Lichtsignale gleichzeitig an. Der Schaffner in der Zugmitte fährt dem vorderen Blitz entgegen: Für ihn war der vordere Blitz **zuerst**. Beide haben recht. „Gleichzeitig“ hängt vom Beobachter ab.""")

A('Übung 1: Von Newton zu Einstein', ['rt-zug-mc', 'rt-michelson-mc', 'rt-postulate-luecke'])

T('Messstation: Die Lichtuhr', """**Einsteins einfachste Uhr:** Zwischen zwei Spiegeln im Abstand d läuft ein Lichtblitz auf und ab. Ein Hin- und Rückweg ist ein „Tick“. Bei d = 1,5 m dauert ein Tick 10 ns.

[[Animation lichtuhr]]

**So gehst du vor:** Mias Uhr ruht, Toms Uhr fliegt im Raumschiff vorbei. Stell v = 0,6 c ein, lass 10 Ticks von Mias Uhr laufen und zähle Toms Ticks. Trag ein. Dann 0,8 c, 0,9 c, 0,99 c. Vergleiche mit τ = √(1 − v²/c²).

[[Klick]]

**Warum tickt die bewegte Uhr langsamer?** Für Tom läuft das Licht senkrecht. Mia sieht, wie sich die Spiegel weiterbewegen: Das Licht läuft **schräg**, also einen längeren Weg, mit **demselben c**. Also dauert der Tick für Mia länger. Pythagoras im Dreieck (halber Tick): (c·t/2)² = (v·t/2)² + (c·t′/2)²

> **Zeitdilatation (Zeitdehnung):**
> ~ t′ = t · τ        τ = √(1 − v²/c²)
> t′ Zeit auf der bewegten Uhr, t Zeit des ruhenden Beobachters, τ Zeitdehnungsfaktor (kleiner als 1). **Bewegte Uhren gehen langsamer.** Nicht nur die Uhr: Herzschlag, Altern, alles.

| v | τ | Bedeutung |
| ISS, 7,7 km/s | 0,999 999 999 7 | unmessbar im Alltag |
| 0,1 c | 0,995 | ab hier merklich |
| 0,6 c | 0,8 | Kopfrechen-Wert (3-4-5) |
| 0,9 c | 0,436 | Maturabeispiel |
| 0,99 c | 0,141 | Musterbeispiel |
| 0,9997 c | 0,0245 | Myonen |

**Bestätigt:** Hafele und Keating 1971 flogen mit Atomuhren um die Erde: Differenz zu den Boden-Uhren genau wie berechnet. Myonen, Teilchenbeschleuniger, GPS.""")

T('Reise zum Nachbarstern und das Zwillingsparadoxon', """**Maturabeispiel:** Raumschiff mit 0,9 c zu Alpha Centauri (4,5 Lichtjahre) und zurück. Ein Lichtjahr ist der Weg des Lichts in einem Jahr, darum rechnet man direkt in Jahren:

> ~ t = s / v = 9 Lj / (0,9 c) = 10 Jahre auf der Erde
> ~ τ = √(1 − 0,9²) = √0,19 = 0,436
> ~ t′ = t · τ = 10 · 0,436 = 4,36 Jahre an Bord

Mit 0,99 c (Skriptum): Erde 9,09 Jahre, Bord 9,09 · 0,141 = **1,28 Jahre**.

[[Klick]]

**Zwillingsparadoxon:** A bleibt auf der Erde, B fliegt mit 0,99 c hin und zurück. Bei der Rückkehr ist A 39, B erst 31. Aus Bs Sicht bewegt sich doch die Erde, müsste also A jünger sein? **Auflösung:** Die beiden sind nicht gleichberechtigt. A bleibt immer im selben Inertialsystem. B muss am Stern umkehren, also bremsen und beschleunigen: B wechselt das Inertialsystem. B altert **wirklich** weniger, nicht nur scheinbar.

**Alltag:** Formel-1-Rennen, 100 min mit 55 m/s: 1 − τ ≈ v²/(2c²) = 1,7 · 10⁻¹⁴, Δt = 6000 s · 1,7 · 10⁻¹⁴ = **0,1 ns**. Der Rennfahrer ist eine zehntel Milliardstelsekunde weniger gealtert.

**Stellung nehmen:** „Mit einem schnellen Raumschiff kann man in die Zukunft reisen.“ Stimmt das? Und zurück?""")

A('Übung 2: Zeitdilatation', ['rt-tau-tab', 'rt-tau-klick', 'rt-zwilling-mc'])

T('Längenkontraktion: Wie die Myonen den Boden erreichen', """**Rückfrage an die Raumfahrer:** Für den Hinflug zu Alpha Centauri brauchten sie nur 0,64 Jahre. Sind sie 4,5 Lichtjahre mit 7-facher Lichtgeschwindigkeit geflogen? Nein: Aus ihrer Sicht ist die **Strecke kürzer**.

> **Längenkontraktion (Lorentzkontraktion):**
> ~ L′ = L · τ
> L Ruhelänge, L′ Länge des bewegten Körpers. **Bewegte Körper sind in Bewegungsrichtung verkürzt,** quer dazu ändert sich nichts. Raumfahrer: L′ = 4,5 Lj · 0,141 = 0,64 Lj, in 0,64 Jahren mit 0,99 c geschafft.

Eine Rakete mit 0,8 c (τ = 0,6) ist für uns nur 60 % so lang. Für die Raumfahrer ist sie normal lang und wir sind gestaucht.

[[Klick]]

**Myonen (Maturafrage):** In 20 km Höhe entstehen durch kosmische Strahlung Myonen, Lebensdauer t′ = 2 µs, v = 0,9997 c. Klassisch kämen sie s = v · t′ = 0,9997 · 3 · 10⁸ · 2 · 10⁻⁶ = **600 m** weit und wären längst zerfallen. Trotzdem erreichen viele den Boden.

[[Bild ph-myonen]]

| Sicht | Rechnung |
| Erde: Zeitdilatation | τ = √(1 − 0,9997²) = 0,0245; das Myon lebt für uns t = t′/τ = 2 µs : 0,0245 = **82 µs** und fliegt 24,6 km |
| Myon: Längenkontraktion | die Atmosphäre rast verkürzt vorbei: L′ = 20 km · 0,0245 = **0,49 km**; in 2 µs schafft es 600 m |

Beide Sichtweisen, dasselbe Ergebnis: Das Myon kommt an. Zeitdilatation und Längenkontraktion sind zwei Seiten derselben Sache.""")

A('Übung 3: Längenkontraktion und Myonen', ['rt-myon-mc', 'ph2-rt-myon-tab', 'rt-rakete-calc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Inertialsystem | kräftefrei, gleichförmig; alle gleichberechtigt (Relativitätsprinzip) |
> | Michelson und Morley | keine Verschiebung: kein Äther, c in alle Richtungen gleich |
> | Postulate | Relativitätsprinzip; c für alle gleich: c absolut, Zeit und Länge relativ |
> | Faktor τ | τ = √(1 − v²/c²); 0,6 c → 0,8; 0,9 c → 0,436; 0,99 c → 0,141 |
> | Zeitdilatation | t′ = t·τ: bewegte Uhren gehen langsamer (Lichtuhr, Zwillinge, Myonen) |
> | Längen­kontraktion | L′ = L·τ in Bewegungs­richtung (Rakete, Atmosphäre für das Myon) |

**Rückblick:** Der verdunkelte Railjet: Was kannst du messen, was nicht? Und warum muss die Zeit relativ sein, wenn c absolut ist?

**Weiter:** Warum nichts schneller als Licht wird, was E = m·c² mit der Sonne zu tun hat und warum das Navi Einstein braucht: Lernpfad [[Lernpfad: E = m·c², GPS und Schwarze Löcher]].""")

A('Selbsttest', ['ph2-rt-st-centauri-tab', 'ph2-rt-st-luecke', 'ph2-rt-st-stellung-mc'])

PF('srt', 'Lichtuhr, Zeitdilatation und Längenkontraktion',
   'Relativitätsprinzip, Äther und Michelson-Morley, Einsteins Postulate, Gleichzeitigkeit, Lichtuhr als Messstation (Ticks zählen, τ bestimmen), Alpha Centauri und Zwillingsparadoxon, Längenkontraktion und Myonen aus beiden Sichten, Stellung nehmen zu „Alles ist relativ“.',
   'Relativitätstheorie')
PK('srt', 'Lichtuhr, Zeitdilatation und Längenkontraktion', ['rt-effekte-zuord', 'ph2-pk-rt-tau', 'ph2-pk-rt-wochen-tab', 'ph2-pk-rt-rakete-tab', 'rt-gleichzeitig-luecke', 'ph2-pk-rt-f1-mc', 'ph2-pk-rt-stellung-mc'], 'Relativitätstheorie')

# =====================================================================================================================
# RELATIVITÄT 2: E = m·c², GPS und Schwarze Löcher
# =====================================================================================================================
T('Schneller als das Licht?', """**Was glaubst du?** Eine Rakete hat einen Antrieb, der ewig mit konstanter Kraft schiebt. Nach Newton wird sie immer schneller. Überholt sie irgendwann das Licht?

[[Klick]]

Nein. Je schneller ein Körper ist, desto schwerer lässt er sich weiter beschleunigen: Seine **Masse nimmt zu**.

> **Dynamische Masse:**
> ~ m = m₀ / τ = m₀ / √(1 − v²/c²)
> m₀ Ruhemasse, m Masse des bewegten Körpers. Bei v → c wird m unendlich: **Kein Körper mit Ruhemasse erreicht c.** Nur Teilchen ohne Ruhemasse (Photonen) fliegen mit c.

[[Animation beschleuniger]]

**So gehst du vor:** Schalte den Antrieb ein und stopp die Zeit, bis v = 0,5 c, 0,9 c, 0,99 c erreicht ist. Lies m/m₀ ab. Vergleiche mit der klassischen Rechnung (grau).

[[Klick]]

**Musterbeispiel:** Elektron (m₀ = 9,1 · 10⁻³¹ kg) mit 0,99 c im Beschleuniger: τ = 0,141, m = 9,1 · 10⁻³¹ : 0,141 = **6,5 · 10⁻³⁰ kg**, 7,1-mal so schwer. Am CERN müssen die Magnetfelder (r = m·v/(q·B)) deshalb mit der Masse mitwachsen. Bei v = 0,866 c ist m = 2 m₀ (τ = 0,5).

| v | m / m₀ |
| 0,3 c | 1,05 |
| 0,6 c | 1,25 |
| 0,9 c | 2,3 |
| 0,99 c | 7,1 |
| 0,9999 c | 71 |""")

T('E = m·c²: Woher die Sonne ihre Energie nimmt', """**Woher kommt die zusätzliche Masse der schnellen Rakete?** Aus der zugeführten Energie. Einstein erkannte: Masse und Energie sind **gleichwertig**.

> **Äquivalenz von Masse und Energie:**
> ~ E = m · c²        Δm = ΔE / c²
> Energie zuführen (Bewegung, Wärme, Spannen) macht schwerer, Energie abgeben leichter. Weil c² = 9 · 10¹⁶ m²/s² riesig ist, steckt in winziger Masse gewaltige Energie.

**Alltag unmessbar:** Eine Feder mit 1000 J gespannt: Δm = 1000 : 9 · 10¹⁶ = 10⁻¹⁴ kg. **1 g vollständig umgewandelt:** E = 0,001 · 9 · 10¹⁶ = **9 · 10¹³ J**; ein Haushalt (4000 kWh = 1,44 · 10¹⁰ J im Jahr) käme damit 6250 Jahre aus.

[[Klick]]

**Musterbeispiel Sonne:** Sie strahlt jede Sekunde E = 3,85 · 10²⁶ J ab (Fusion von Wasserstoff zu Helium). m = E/c² = 3,85 · 10²⁶ : 9 · 10¹⁶ = **4,3 · 10⁹ kg**: über 4 Millionen Tonnen pro Sekunde. Bei 2 · 10³⁰ kg Gesamtmasse fällt das auch in Milliarden Jahren kaum auf.

**Kernkraftwerk, 1000 MW ein Jahr:** E = 10⁹ W · 3,15 · 10⁷ s = 3,15 · 10¹⁶ J → Δm = **0,35 kg** Brennstoffmasse werden zu elektrischer Energie (dazu die Abwärme). Der Massendefekt der Kerne ist im Lernpfad [[Lernpfad: Bindungsenergie und Massendefekt]].

**Stellung nehmen:** „E = m·c² ist die Formel der Atombombe, Einstein ist schuld.“ Was sagt die Formel wirklich, und wer entscheidet über die Anwendung?""")

A('Übung 1: Masse und Energie', ['rt-masse-mc', 'rt-masse-calc', 'ph2-rt-emc-tab'])

T('Das Äquivalenzprinzip: Schwer oder beschleunigt?', """**Was glaubst du?** Eine Astronautin sitzt in einer fensterlosen Rakete. Sie lässt einen Ball los, er fällt mit 10 m/s². Steht die Rakete auf der Erde, oder beschleunigt sie im All?

[[Klick]]

Sie kann es nicht unterscheiden. 1915 baute Einstein darauf die **Allgemeine Relativitätstheorie (ART)**, die auch beschleunigte Systeme und die Gravitation beschreibt.

[[Bild ph-aequivalenz]]

> **Äquivalenzprinzip:** Schwerkraft und Beschleunigung sind gleichwertig. Freier Fall ist gleichwertig mit **Schwerelosigkeit**: Wer frei fällt, spürt keine Schwerkraft. Die ISS und ihre Astronauten fallen gemeinsam um die Erde, darum schweben sie.

**Folge für Licht:** In der beschleunigten Rakete läuft ein waagrechter Lichtstrahl gekrümmt (der Boden kommt ihm entgegen). Also krümmt auch die Schwerkraft das Licht.

**Folge für Uhren:** Uhren gehen im Gravitationsfeld **langsamer**. Je stärker die Gravitation, desto langsamer die Zeit: Im Tal altert man ein klein wenig langsamer als am Berg. Auch Maßstäbe ändern sich im Gravitationsfeld.

> **Mini-Experiment:** PET-Flasche mit zwei Löchern seitlich, voll Wasser: Es spritzt heraus. Flasche fallen lassen: Während des Falls spritzt **nichts**. Wasser und Flasche fallen gemeinsam, schwerelos. Zweites: Smartphone-Sensor-App im Aufzug zeigt beim Anfahren mehr, beim Bremsen weniger als 9,8 m/s².""")

T('Messstation: Warum das Navi Einstein braucht', """**GPS-Satelliten** kreisen in 20 000 km Höhe mit 3,9 km/s. Der Empfänger berechnet seine Position aus den Laufzeiten der Signale. Dafür müssen die Satellitenuhren auf Milliardstel Sekunden genau gehen.

[[Animation gps]]

**So gehst du vor:** Lies ab, wie viel die Satellitenuhr pro Tag durch die Bewegung (SRT) und durch die schwächere Gravitation (ART) abweicht. Stell „Tage ohne Korrektur“ ein und lies den Positionsfehler ab.

[[Klick]]

| Effekt | Satellitenuhr gegenüber Erde |
| Bewegung 3,9 km/s (SRT) | geht **nach**: −7 µs pro Tag |
| schwächere Gravitation (ART) | geht **vor**: +45 µs pro Tag |
| zusammen | **+38 µs pro Tag** |

In 38 µs läuft das Signal s = c · t = 3 · 10⁸ · 38 · 10⁻⁶ = **11 400 m**. Ohne Korrektur wäre dein Navi nach einem Tag um 11 km daneben. Die Satellitenuhren sind deshalb ab Werk etwas langsamer eingestellt.

**Wo noch im Alltag (Maturafrage)?** Teilchenbeschleuniger (Massenzunahme), Kernkraftwerke und die Sonne (E = m·c²), Atomuhren, das Gold-Gelb (relativistische Elektronen).""")

A('Übung 2: Äquivalenzprinzip und GPS', ['rt-aequivalenz-luecke', 'rt-gps-mc', 'ph2-rt-gps'])

T('Gekrümmter Raum und Schwarze Löcher', """**Einsteins neue Deutung der Gravitation:** Massen **krümmen die Raumzeit**. Ein Planet fliegt im gekrümmten Raum „geradeaus“, für uns sieht das wie eine Bahn um die Sonne aus.

[[Bild ph-trichter]]

**Beweis 1919:** Bei der Sonnenfinsternis maß Eddington Sterne nahe am Sonnenrand. Sie erschienen verschoben, genau um den von Einstein berechneten Winkel: Die Sonne lenkt das Licht ab. Nach Newton dürfte masseloses Licht gar nicht abgelenkt werden. **2015:** Gravitationswellen von zwei verschmelzenden Schwarzen Löchern gemessen (Nobelpreis 2017).

[[Klick]]

**Schwarze Löcher:** Drückt man eine Masse unter den **Schwarzschild-Radius** zusammen, entkommt nicht einmal Licht. Diese Grenze heißt **Ereignishorizont**.

> ~ r_S = 2 · G · M / c²
> Sonne: 3 km (heute 700 000 km Radius). Erde: 9 mm, eine Haselnuss. Je größer die Masse, desto größer r_S.

| Beobachtet | Wie |
| Zentrum der Milchstraße | 4 Millionen Sonnenmassen; Sterne kreisen eng darum (Nobelpreis 2020) |
| M87, 2019 | erstes „Foto“: leuchtender Ring aus einfallender Materie um den Schatten |
| Doppelsterne | Gas vom Partner heizt sich auf und leuchtet im Röntgenlicht |

**Stellung nehmen:** „Ein Schwarzes Loch saugt alles auf wie ein Staubsauger.“ Würde die Sonne zum Schwarzen Loch (gleiche Masse): Was ändert sich an der Erdbahn? (Nichts: Gravitation hängt von Masse und Abstand ab.)

**Warum ist Einstein so populär (Maturafrage)?** Ein Patentangestellter stellt Raum und Zeit auf den Kopf, seine Vorhersagen (Lichtablenkung 1919) treffen spektakulär ein, dazu Pazifist, Emigrant 1933, Nobelpreis für den Fotoeffekt, das Foto mit der Zunge.""")

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | dynamische Masse | m = m₀/τ; bei c unendlich: nichts mit Ruhemasse erreicht c |
> | E = m·c² | 1 g = 9·10¹³ J; Sonne verliert 4,3·10⁹ kg pro Sekunde; Kraftwerk 0,35 kg im Jahr |
> | Äquivalenzprinzip | Schwerkraft = Beschleunigung; freier Fall = Schwerelosigkeit (ISS) |
> | Uhren im Feld | gehen im Gravitationsfeld langsamer; GPS +38 µs pro Tag = 11 km |
> | gekrümmter Raum | Lichtablenkung 1919, Gravitationswellen 2015 |
> | Schwarzes Loch | r_S = 2GM/c²; Sonne 3 km, Erde 9 mm; Ereignishorizont |

**Rückblick:** Die Rakete mit dem ewigen Antrieb: Wohin geht die Energie, wenn v nicht mehr wächst?

**Weiter:** Sterne, Galaxien und der Urknall: die Lernpfade zur Astrophysik.""")

A('Selbsttest', ['ph2-rt-st-schwarzschild', 'rt-sl-mc', 'ph2-rt-st-sauger-mc'])

PF('emc', 'E = m·c², GPS und Schwarze Löcher',
   'Dynamische Masse mit dem Beschleuniger als Messstation, E = m·c² (Sonne, Kraftwerk, 1 g), Äquivalenzprinzip mit Mini-Experiment, Uhren im Gravitationsfeld und GPS (Messstation), gekrümmter Raum, Lichtablenkung 1919, Schwarzschild-Radius, Stellung nehmen zu Atombombe und Staubsauger.',
   'Relativitätstheorie')
PK('emc', 'E = m·c², GPS und Schwarze Löcher', ['rt-emc2-calc', 'ph2-pk-rt-kkw-tab', 'ph2-pk-rt-doppelt', 'rt-raum-luecke', 'ph2-pk-rt-gps-tab', 'ph2-pk-rt-erde', 'ph2-pk-rt-gps-stellung-mc'], 'Relativitätstheorie')

PFADE, PAKETE = B.PFADE, B.PAKETE
