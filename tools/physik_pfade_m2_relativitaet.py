"""Physik Modul 2, Themengebiet Relativitätstheorie: Lernpfade „Lichtuhr, Zeitdilatation und Längenkontraktion“ und
„E = m·c², GPS und Schwarze Löcher“ (31.12.2026, neu gestaltet: Zahlen vor der Formel, Zeichnungen, Tabellen schrittweise).
Aufgaben ph2-rt-*, dazu die vorhandenen rt-*. Animationen wettschwimmen, blitzzug, lichtuhren, zwillingsreise, myonenflug, ewigantrieb, raketenball, navifehler, sternverschiebung, sonnenloch."""
from physik_pfade_lib import Bau
B = Bau(2)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# RELATIVITÄT 1: Lichtuhr, Zeitdilatation und Längenkontraktion
# =====================================================================================================================
T('Merkt man, dass der Zug fährt?', """**Was glaubst du?** Du sitzt im Railjet, er fährt ganz ruhig mit 200 km/h geradeaus, die Fenster sind verdunkelt. Kannst du mit einem Experiment herausfinden, ob der Zug fährt oder steht?

[[Klick]]

Nein. Ein Ball fällt senkrecht, der Kaffee bleibt in der Tasse. Erst Bremsen, Beschleunigen oder eine Kurve spürst du.

> **Relativitätsprinzip (Galilei, Newton)**
> Ein **Inertialsystem** ist nicht beschleunigt: Es ruht oder bewegt sich gleichförmig.
> In allen Inertialsystemen laufen die mechanischen Vorgänge **gleich** ab.

[[Klick]]

**So rechnet man klassisch:** Du wirfst im Zug (80 km/h) einen Ball mit 10 km/h nach vorne. Vom Bahndamm aus gesehen ist er schneller:

~ v = 80 km/h + 10 km/h [[+]] = 90 km/h

Weg und Zeit sind dabei für alle gleich, also **absolut**. Stimmt das auch für Licht?""")

T('Ein Wettschwimmen', """**Wasserwellen brauchen Wasser, Schall braucht Luft.** Also braucht Licht den „Äther“, dachte man. Dann müsste die Erde, die mit 30 km/s um die Sonne rast, einen Ätherwind spüren. Wie misst man das? Mit einem Wettschwimmen!

[[Animation wettschwimmen]]

[[Klick]]

**Tom**, 1 km gegen die Strömung und zurück:

~ t_hin = [[1 km | 2 km/h]] [[+]] = 30 min
~ t_zurück = [[1 km | 8 km/h]] [[+]] = 7,5 min
~ t_Tom = 30 + 7,5 [[+]] = 37,5 min

**Mia**, quer hinüber und zurück:

~ v = √(5² − 3²) [[+]] = 4 km/h
~ t_Mia = [[2 km | 4 km/h]] [[+]] = 30 min

Mit Strömung gewinnt immer, wer **quer** schwimmt. Ohne Strömung ist es unentschieden.""")

T('Michelson und Morley: das Wettschwimmen mit Licht', """**1887 lassen Michelson und Morley zwei Lichtstrahlen um die Wette laufen,** einen längs und einen quer zum Ätherwind.

[[Bild ph-michelson]]

| Schritt | was passiert |
| 1 | Der halbdurchlässige Spiegel teilt das Licht. |
| 2 | [[+]] Beide Strahlen laufen gleich weit und kommen zurück. |
| 3 | [[+]] Am Schirm überlagern sie sich, es entstehen Streifen. |
| 4 | [[+]] Man dreht das Gerät. Gibt es einen Ätherwind, wandern die Streifen. |

[[Klick]]

**Ergebnis: Nichts wandert.** Zu keiner Tageszeit, zu keiner Jahreszeit. Jedes Mal unentschieden. Den Äther gibt es nicht, und Licht ist in alle Richtungen gleich schnell.

Manchmal ist das Spannendste an einem Experiment, dass nichts passiert.""")

T('Einsteins Postulate', """**1905, Patentamt Bern:** Albert Einstein ist 26 Jahre alt und nimmt das Ergebnis ernst.

> **Die zwei Postulate von Einstein**
> **1. Relativitätsprinzip:** Alle Inertialsysteme sind gleichberechtigt. Alle Naturgesetze gelten in jedem gleich, auch die für Licht.
> **2. Konstanz der Lichtgeschwindigkeit:** Licht ist im Vakuum für **alle** gleich schnell, egal wie sich Lampe und Beobachter bewegen.

[[Klick]]

Der Scheinwerfer eines fahrenden Zuges hat am Bahndamm genau c, nicht c + v. Das hat Folgen:

~ c = [[Weg | Zeit]]

c ist für alle gleich. Also können Weg und Zeit **nicht** für alle gleich sein.

| Größe | Newton | Einstein |
| Lichtgeschwindigkeit | relativ | [[+]] **absolut** |
| Zeit | absolut | [[+]] **relativ** |
| Länge | absolut | [[+]] **relativ** |

**Stellung nehmen:** „Einstein sagt ja auch: Alles ist relativ“, meint jemand am Stammtisch. Was antwortest du?""")

T('Gleichzeitig? Kommt darauf an!', """**Zwei Blitze schlagen in einen fahrenden Zug ein, einer vorne, einer hinten.** Mia steht am Bahnsteig, der Schaffner mitten im Zug. Wer sieht was zuerst?

[[Animation blitzzug]]

[[Klick]]

| Beobachter | sieht zuerst | sagt |
| Mia am Bahnsteig | [[+]] beide zugleich | [[+]] „Es war gleichzeitig.“ |
| Schaffner im Zug | [[+]] den vorderen Blitz | [[+]] „Der vordere war zuerst.“ |

Der Schaffner sitzt genau in der Mitte, und auch für ihn ist das Licht von beiden Seiten gleich schnell. Also muss der vordere Blitz für ihn wirklich früher gewesen sein.

> **Relativität der Gleichzeitigkeit**
> Was für den einen gleichzeitig ist, ist es für den anderen nicht. **Beide haben recht.**""")

A('Übung 1: Von Newton zu Einstein', ['rt-zug-mc', 'rt-postulate-luecke'])

T('Die Lichtuhr', """**Einsteins einfachste Uhr:** Ein Lichtblitz läuft zwischen zwei Spiegeln auf und ab. Mias Uhr ruht, Toms Uhr fliegt im Raumschiff vorbei. Ticken beide gleich?

[[Animation lichtuhren]]

[[Klick]]

| Toms Geschwindigkeit | Mias Uhr | Toms Uhr |
| 0,6 c | 5 Ticks | [[+]] 4 Ticks |
| 0,8 c | 5 Ticks | [[+]] 3 Ticks |

Mia sieht das Licht in Toms Uhr **schräg** laufen. Der Weg ist länger, das Tempo c ist gleich. Also dauert jeder Tick länger.""")

T('Wie viel langsamer geht die Uhr?', """**Tom fliegt mit 0,6 c.** Während das Licht schräg 5 m weit läuft, fliegt die Uhr 3 m weiter. Wie weit sind die Spiegel voneinander entfernt?

[[Bild ph-lichtweg]]

~ d² = 5² − 3² [[+]] = 16
~ d = 4 m

Für Tom läuft das Licht also nur 4 m, für Mia 5 m. Beide messen dasselbe c. Darum vergehen bei Tom nur 4 Teile Zeit, wenn bei Mia 5 vergehen:

~ τ = [[4 | 5]] [[+]] = 0,8

[[Klick]]

**Allgemein**, mit t für Mia und t′ für Tom:

~ (c · t)² = (v · t)² + (c · t′)²

> **Zeitdilatation (Zeitdehnung)**
> ~ t′ = t · τ        τ = √(1 − [[v² | c²]])
> t Zeit des ruhenden Beobachters, t′ Zeit auf der bewegten Uhr. **Bewegte Uhren gehen langsamer.** Nicht nur Uhren: auch Herzschlag und Altern.
> **In Worten:** Bei 87 % der Lichtgeschwindigkeit geht die bewegte Uhr nur halb so schnell, vom ruhenden Beobachter aus gesehen.""")

T('Der Faktor τ', """**Warum merkt im Alltag niemand etwas davon?** Schau dir die Kurve an.

[[Bild ph-taukurve]]

| v | τ |
| Flugzeug, 250 m/s | 0,999 999 999 999 7 |
| 0,1 c | [[+]] 0,995 |
| 0,6 c | [[+]] 0,8 |
| 0,8 c | [[+]] 0,6 |
| 0,99 c | [[+]] 0,14 |
| c | [[+]] 0 |

Bis 0,1 c ist τ praktisch 1. Erst nahe an der Lichtgeschwindigkeit stürzt die Kurve ab.

[[Klick]]

**Nachgemessen:** 1971 flogen Hafele und Keating mit Atomuhren im Linienflugzeug um die Erde. Zurück am Boden zeigten die Uhren eine andere Zeit, genau wie berechnet.""")

T('Das Zwillingsparadoxon', """**Ana und Ben sind Zwillinge, 30 Jahre alt.** Ben fliegt mit 0,8 c zu Barnards Stern (6 Lichtjahre) und wieder zurück. Wie alt sind sie beim Wiedersehen?

[[Animation zwillingsreise]]

[[Klick]]

~ s = 2 · 6 Lj = 12 Lj
~ v = 0,8 c
~ t = [[s | v]] [[+]] = [[12 | 0,8]] [[+]] = 15 Jahre auf der Erde
~ τ = √(1 − 0,8²) [[+]] = √0,36 [[+]] = 0,6
~ t′ = t · τ [[+]] = 15 · 0,6 [[+]] = 9 Jahre an Bord

| | Ana | Ben |
| Alter beim Wiedersehen | [[+]] 45 | [[+]] 39 |

[[Klick]]

**Das Paradoxon:** Für Ben hat sich doch die Erde bewegt. Müsste nicht Ana jünger sein?

Nein. Ana bleibt immer im selben Inertialsystem. Ben muss beim Stern **umkehren**, also bremsen und beschleunigen. Die beiden sind nicht gleichberechtigt. Ben ist **wirklich** weniger gealtert.

**Dienstjubiläum im Railjet:** Wer 40 Jahre lang mit 180 km/h Lok fährt, ist am Ende rund 3 µs jünger geblieben. Eine Anti-Falten-Creme ist günstiger.""")

A('Übung 2: Zeitdilatation', ['ph2-rt-welt-tab', 'rt-tau-klick'])

T('Auch Längen schrumpfen', """**Eine Rückfrage an Ben:** Für den Hinflug (6 Lichtjahre) hat seine Borduhr nur 4,5 Jahre gezeigt. War er schneller als das Licht?

[[Klick]]

Nein. Aus seiner Sicht war die **Strecke kürzer**:

~ L = 6 Lj
~ τ = 0,6
~ L′ = L · τ [[+]] = 6 · 0,6 [[+]] = 3,6 Lj
~ t′ = [[L′ | v]] [[+]] = [[3,6 | 0,8]] [[+]] = 4,5 Jahre

> **Längenkontraktion (Lorentzkontraktion)**
> [[Skizze ph-laenge]]
> ~ L′ = L · τ
> L Länge in Ruhe, L′ Länge des bewegten Körpers. Verkürzt wird nur **in Bewegungsrichtung**, quer dazu ändert sich nichts.
> **In Worten:** Bei 87 % der Lichtgeschwindigkeit ist ein Körper in Bewegungsrichtung nur halb so lang, vom ruhenden Beobachter aus gesehen.

Für die Leute an Bord ist das Raumschiff normal lang. Aus ihrer Sicht sind **wir** gestaucht.""")

T('Myonen: der Beweis in deiner Hand', """**Halt deine Hand auf:** Etwa jede Sekunde fliegt ein **Myon** hindurch, ein schwerer Verwandter des Elektrons. Es entsteht rund 10 km über dir und lebt nur 2,2 µs. Wie schafft es den Weg?

[[Animation myonenflug]]

[[Klick]]

**Ohne Einstein:**

~ s = v · t′ [[+]] = 3 · 10⁸ · 2,2 · 10⁻⁶ [[+]] = 660 m

**Mit Einstein:** v = 0,998 c, das gibt τ = 0,063.

| Sicht | Rechnung | Ergebnis |
| Erde: Das Myon lebt länger. | [[+]] t = 2,2 µs : 0,063 = 35 µs | [[+]] Es kommt über 10 km weit. |
| Myon: Der Weg ist kürzer. | [[+]] L′ = 10 km · 0,063 = 0,63 km | [[+]] 660 m reichen. |

Zwei Sichtweisen, dasselbe Ergebnis: **Das Myon kommt an.** Zeitdilatation und Längenkontraktion gehören zusammen.""")

A('Übung 3: Längenkontraktion und Myonen', ['rt-rakete-calc', 'rt-myon-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Inertialsystem | gleichförmig bewegt, alle gleichberechtigt |
> | Michelson und Morley | kein Äther, c in alle Richtungen gleich |
> | Postulate | c ist absolut, Zeit und Länge sind relativ |
> | Faktor τ | τ = √(1 − v²/c²): bei 0,6 c → 0,8, bei 0,8 c → 0,6 |
> | Zeitdilatation | t′ = t · τ: bewegte Uhren gehen langsamer |
> | Längenkontraktion | L′ = L · τ, nur in Bewegungsrichtung |

**Rückblick:** Was kannst du im verdunkelten Railjet messen, was nicht? Und warum muss die Zeit relativ sein, wenn c absolut ist?

**Weiter:** Warum nichts schneller als Licht wird und warum das Navi Einstein braucht: [[Lernpfad: E = m·c², GPS und Schwarze Löcher]].""")

A('Selbsttest', ['ph2-rt-st-tauceti-tab', 'ph2-rt-st-luecke', 'ph2-rt-st-stellung-mc'])

PF('srt', 'Lichtuhr, Zeitdilatation und Längenkontraktion',
   'Relativitätsprinzip, das Wettschwimmen von Michelson und Morley, Einsteins Postulate, Gleichzeitigkeit, Lichtuhr und Faktor τ, Reise zu Barnards Stern und Zwillingsparadoxon, Längenkontraktion und Myonen aus beiden Sichten, Stellung nehmen zu „Alles ist relativ“.',
   'Relativitätstheorie')
PK('srt', 'Lichtuhr, Zeitdilatation und Längenkontraktion', ['ph2-rt-boote-tab', 'rt-effekte-zuord', 'rt-gleichzeitig-luecke', 'rt-tau-tab', 'ph2-pk-rt-tau', 'ph2-pk-rt-urlaub-tab', 'rt-zwilling-mc', 'ph2-pk-rt-rakete-tab', 'ph2-rt-pion-tab', 'ph2-pk-rt-flugzeug-mc', 'ph2-pk-rt-stellung-mc'], 'Relativitätstheorie')

# =====================================================================================================================
# RELATIVITÄT 2: E = m·c², GPS und Schwarze Löcher
# =====================================================================================================================
T('Schneller als das Licht?', """**Was glaubst du?** Eine Rakete hat einen Antrieb, der ewig gleich stark schiebt. Nach Newton wird sie immer schneller. Überholt sie irgendwann das Licht?

[[Animation ewigantrieb]]

[[Klick]]

Nein. Je schneller sie ist, desto schwerer lässt sie sich weiter beschleunigen. Ihre **Masse nimmt zu**.

**Eine 1000-kg-Sonde fliegt mit 0,6 c:**

~ m₀ = 1000 kg
~ τ = 0,8
~ m = [[m₀ | τ]] [[+]] = [[1000 | 0,8]] [[+]] = 1250 kg

| v | m : m₀ |
| 0,6 c | 1,25 |
| 0,9 c | [[+]] 2,3 |
| 0,99 c | [[+]] 7,1 |
| 0,9999 c | [[+]] 71 |
| c | [[+]] unendlich |

> **Dynamische Masse**
> ~ m = [[m₀ | τ]]
> m₀ Masse in Ruhe. **Kein Körper mit Ruhemasse erreicht c.** Nur Teilchen ohne Ruhemasse (Photonen) fliegen mit c.
> **In Worten:** Bei 87 % der Lichtgeschwindigkeit ist die Masse doppelt so groß. Ganz nahe an c wächst sie ohne Grenze.

**Am CERN** haben die Protonen fast c. Ihre Masse ist dort rund 7000-mal so groß wie in Ruhe, darum braucht man riesige Magnete, um sie auf der Bahn zu halten.""")

T('E = m · c²', """**Woher kommt die zusätzliche Masse der Rakete?** Aus der Energie des Antriebs. Masse und Energie sind **gleichwertig**. Wie viel Energie steckt dann in einer Büroklammer mit 1 g?

[[Bild ph-gramm]]

~ m = 1 g = 0,001 kg
~ c² = (3 · 10⁸)² [[+]] = 9 · 10¹⁶ m²/s²
~ E = m · c² [[+]] = 0,001 · 9 · 10¹⁶ [[+]] = 9 · 10¹³ J

Ein Haushalt braucht im Jahr 4000 kWh, das sind 1,44 · 10¹⁰ J. Wie viele Jahre reicht die Büroklammer?

~ Jahre = [[9 · 10¹³ | 1,44 · 10¹⁰]] [[+]] = 6250

> **Masse und Energie sind gleichwertig**
> ~ E = m · c²        Δm = [[ΔE | c²]]
> **In Worten:** Wer Energie bekommt, wird **schwerer**. Wer Energie abgibt, wird **leichter**.

Im Alltag merkt man nichts: Eine Feder, die man mit 1000 J spannt, wird um 10⁻¹⁴ kg schwerer.""")

T('Die Sonne nimmt ab', """**Die Sonne strahlt jede Sekunde 3,85 · 10²⁶ J ab.** Diese Energie kommt aus der Fusion von Wasserstoff zu Helium. Wie viel Masse verliert sie dabei?

~ Δm = [[ΔE | c²]] [[+]] = [[3,85 · 10²⁶ | 9 · 10¹⁶]] [[+]] = 4,3 · 10⁹ kg

Das sind über **4 Millionen Tonnen in jeder Sekunde**. Bei 2 · 10³⁰ kg Gesamtmasse fällt das auch in Milliarden Jahren kaum auf.

[[Klick]]

| Wer gibt Energie ab? | Massenverlust |
| Sonne | [[+]] 4,3 Millionen Tonnen pro Sekunde |
| Kernkraftwerk, 1000 MW | [[+]] 0,35 kg im ganzen Jahr |
| Lagerfeuer | [[+]] unmessbar wenig |

Mehr zum Massendefekt der Atomkerne: [[Lernpfad: Bindungsenergie und Massendefekt]].

**Stellung nehmen:** „E = m · c² ist die Formel der Atombombe, Einstein ist schuld.“ Was sagt die Formel wirklich, und wer entscheidet über die Anwendung?""")

A('Übung 1: Masse und Energie', ['ph2-rt-masse-tab', 'rt-masse-mc'])

T('Das Äquivalenzprinzip', """**Was glaubst du?** Eine Astronautin sitzt in einer Kabine ohne Fenster. Sie lässt einen Ball los, er fällt mit rund 10 m/s². Steht die Kabine auf der Erde, oder wird sie im All beschleunigt?

[[Animation raketenball]]

[[Klick]]

Sie kann es nicht unterscheiden. Darauf baute Einstein 1915 die **Allgemeine Relativitätstheorie**.

> **Äquivalenzprinzip**
> [[Skizze ph-aequivalenz]]
> **Schwerkraft und Beschleunigung sind gleichwertig.**
> Wer frei fällt, ist schwerelos.

[[Klick]]

| Folge | Beispiel |
| Freier Fall ist Schwerelosigkeit. | [[+]] Die ISS und ihre Besatzung fallen gemeinsam um die Erde. |
| Schwerkraft krümmt Licht. | [[+]] Sternenlicht wird an der Sonne abgelenkt. |
| Uhren gehen bei starker Schwerkraft langsamer. | [[+]] Im Tal altert man etwas langsamer als am Berg. |

**Mini-Experiment:** Stich zwei Löcher in eine PET-Flasche und füll sie mit Wasser: Es spritzt heraus. Lass die Flasche fallen: Während des Falls spritzt **nichts**.""")

T('Warum das Navi Einstein braucht', """**GPS-Satelliten** fliegen in 20 000 km Höhe mit 3,9 km/s. Dein Navi misst, wie lange ihre Signale unterwegs sind. Was passiert, wenn man die Uhren im Satelliten nicht korrigiert?

[[Animation navifehler]]

[[Klick]]

| Effekt | Satellitenuhr pro Tag |
| Bewegung (Spezielle Theorie) | [[+]] geht **nach**: −7 µs |
| schwächere Schwerkraft (Allgemeine Theorie) | [[+]] geht **vor**: +45 µs |
| zusammen | [[+]] **+38 µs** |

**So weit läuft das Signal in 38 µs:**

~ t = 38 µs = 38 · 10⁻⁶ s
~ s = c · t [[+]] = 3 · 10⁸ · 38 · 10⁻⁶ [[+]] = 11 400 m

Nach nur einem Tag wäre dein Navi um **11 km** daneben. Darum stellt man die Satellitenuhren schon am Boden etwas langsamer ein.

**Einstein im Alltag:** Navi, Kernkraftwerk, Sonne, Teilchenbeschleuniger. Und sogar die gelbe Farbe von Gold kommt von den schnellen Elektronen im Goldatom.""")

A('Übung 2: Äquivalenzprinzip und GPS', ['ph2-rt-uhr-tab', 'rt-aequivalenz-luecke'])

T('Der gekrümmte Raum', """**Einsteins neue Idee:** Die Sonne zieht die Erde nicht mit einer Kraft an. Sie **krümmt den Raum** (genauer: die Raumzeit), und die Erde fliegt darin „geradeaus“.

[[Bild ph-trichter]]

Auch Licht folgt der Krümmung, obwohl es keine Masse hat. Kann man das sehen?

[[Klick]]

[[Animation sternverschiebung]]

**Sonnenfinsternis 1919:** Eddington fotografiert Sterne neben der verdunkelten Sonne. Sie stehen scheinbar an der falschen Stelle, und zwar genau um den Winkel, den Einstein berechnet hat. Über Nacht ist Einstein weltberühmt.

**2015** misst man zum ersten Mal **Gravitationswellen**: Zwei Schwarze Löcher sind verschmolzen und haben den Raum zum Zittern gebracht (Nobelpreis 2017).""")

T('Schwarze Löcher', """**Was glaubst du?** Die Sonne wird plötzlich zu einem Schwarzen Loch, ihre Masse bleibt gleich. Saugt sie die Erde ein?

[[Animation sonnenloch]]

[[Klick]]

Nein. Die Gravitation hängt nur von **Masse und Abstand** ab. Gefährlich ist es nur ganz nahe:

> **Schwarzschild-Radius**
> [[Skizze ph-ereignis]]
> ~ r_S = [[2 · G · M | c²]]
> Drückt man eine Masse auf diesen Radius zusammen, entkommt nicht einmal Licht. Die Grenze heißt **Ereignishorizont**.
> **In Worten:** Doppelte Masse: doppelter Radius.

[[Klick]]

| Masse | r_S |
| Erde | [[+]] 9 mm, eine Haselnuss |
| Sonne | [[+]] 3 km, eine Kleinstadt |
| Zentrum der Milchstraße (4 Millionen Sonnen) | [[+]] 12 Millionen km |

**Woher weiß man, dass es sie gibt?** Im Zentrum der Milchstraße kreisen Sterne um etwas Unsichtbares (Nobelpreis 2020). 2019 gab es das erste „Foto“ aus der Galaxie M87: ein leuchtender Ring aus heißem Gas um einen dunklen Fleck.""")

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | dynamische Masse | m = m₀ / τ: nichts mit Ruhemasse erreicht c |
> | E = m · c² | 1 g steht für 9 · 10¹³ J, die Sonne wird leichter |
> | Äquivalenzprinzip | Schwerkraft = Beschleunigung, freier Fall = schwerelos |
> | GPS | Uhren gehen 38 µs pro Tag vor, das wären 11 km Fehler |
> | gekrümmter Raum | Massen krümmen den Raum, auch Licht folgt der Krümmung |
> | Schwarzes Loch | r_S = 2 · G · M / c², Sonne 3 km, Erde 9 mm |

**Rückblick:** Die Rakete mit dem ewigen Antrieb: Wohin geht die Energie, wenn v nicht mehr wächst?

**Weiter:** Sterne, Galaxien und der Urknall: die Lernpfade zur Astrophysik.""")

A('Selbsttest', ['ph2-rt-st-schwarzschild', 'rt-sl-mc', 'ph2-rt-st-sauger-mc'])

PF('emc', 'E = m·c², GPS und Schwarze Löcher',
   'Dynamische Masse, E = m·c² (Büroklammer, Sonne, Kraftwerk), Äquivalenzprinzip mit Mini-Experiment, Uhren im Gravitationsfeld und GPS, gekrümmter Raum, Lichtablenkung 1919, Schwarzschild-Radius, Stellung nehmen zu Atombombe und Staubsauger.',
   'Relativitätstheorie')
PK('emc', 'E = m·c², GPS und Schwarze Löcher', ['rt-masse-calc', 'ph2-pk-rt-doppelt', 'rt-emc2-calc', 'ph2-rt-emc-tab', 'ph2-pk-rt-kkw-tab', 'rt-raum-luecke', 'rt-gps-mc', 'ph2-rt-gps', 'ph2-pk-rt-gps-tab', 'ph2-pk-rt-erde', 'ph2-pk-rt-gps-stellung-mc'], 'Relativitätstheorie')

PFADE, PAKETE = B.PFADE, B.PAKETE
