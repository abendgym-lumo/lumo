"""Physik Modul 1, Themengebiet Wellen: Lernpfade „Wellen“ und „Schall und Doppler-Effekt“.
Fassung vom 31.12.2026: Animation → Zahlen → Formel, Werte und Rechnungen Zeile für Zeile, Zeichnungen, Übungen mit Diagrammen.
Quelle: Skriptum Wellen_2026. Aufgaben ph1-wl-*, ph1-sc-*.
Animationen ententeich, querlaengs, seilwelle, antischall, wellenschieben, schwebung, seilerreger, geigensaite, lautsprecher, froschteich, zughupe (ph500v.js)."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# WELLEN 1: Wellen
# =====================================================================================================================
T('Nimmt die Welle die Ente mit?', """**Eine Ente schwimmt am Teich. Du wirfst einen Stein ins Wasser. Trägt die Welle sie ans Ufer?** Was glaubst du?

[[Animation ententeich]]

[[Klick]]

| nach | 1. Wellenberg | Ente |
| 0 s | [[+]] 0 m | [[+]] 4 m |
| 2 s | [[+]] 4 m | [[+]] 4 m |
| 3,6 s | [[+]] 8 m | [[+]] 4 m |

[[Klick]]

Nein. Die Ente geht nur **auf und ab**. Genauso bei der La-Ola im Stadion: Die Welle läuft herum, die Leute bleiben auf ihren Plätzen.

[[Klick]]

> **Welle:** eine Schwingung, die sich im Raum ausbreitet. Sie transportiert **Energie, aber keine Materie**.

[[Klick]]

**Wie viel Energie?** Hohe und schnelle Wellen tragen mehr.

| Welle | Energie |
| doppelte Amplitude | [[+]] 2² = 4-mal so viel |
| doppelte Frequenz | [[+]] 2² = 4-mal so viel |""")

T('Quer oder längs?', """**Oben ein Seil, unten eine Spiralfeder. Was ist gleich, was ist verschieden?**

[[Animation querlaengs]]

[[Klick]]

| | quer | längs |
| Name | [[+]] Transversalwelle | [[+]] Longitudinalwelle |
| Man sieht | [[+]] Berge und Täler | [[+]] dichte und dünne Stellen |
| Beispiele | [[+]] Seil, Wasser, Licht | [[+]] Schall, Feder |

[[Klick]]

> **Wellenarten:**
> | Art | Die Teilchen schwingen … |
> | **Transversalwelle** (Querwelle) | quer zur Laufrichtung |
> | **Longitudinalwelle** (Längswelle) | in Laufrichtung vor und zurück |

[[Klick]]

**Mini-Experiment:** Ein langes Seil auf den Boden legen, ein Ende festhalten lassen und einmal seitlich schlagen. Ein Berg läuft los, das Seil bleibt.""")

T('Schneller schütteln', """**Mia schüttelt das Seil doppelt so schnell. Läuft die Welle dann auch doppelt so schnell?** Was glaubst du?

[[Animation seilwelle]]

[[Klick]]

| Frequenz f | Wellenlänge λ | Tempo c |
| 1 Hz | [[+]] 4 m | [[+]] 4 m/s |
| 2 Hz | [[+]] 2 m | [[+]] 4 m/s |
| 4 Hz | [[+]] 1 m | [[+]] 4 m/s |

[[Klick]]

Nein. Das Tempo bleibt gleich, aber die Berge rücken **zusammen**. Der griechische Buchstabe λ heißt „Lambda“.

[[Klick]]

**Zahlenbeispiel** mit 2 Hz: In einer Schwingungsdauer rückt die Welle genau eine Wellenlänge weiter.

~ T = 0,5 s
~ λ = 2 m
~ c = [[Weg | Zeit]] [[+]] = [[λ | T]] [[+]] = [[2 m | 0,5 s]] [[+]] = 4 m/s""")

T('Die Wellengleichung', """**Statt T kennt man oft die Frequenz. Wie heißt die Formel dann?**

[[Klick]]

~ c = [[λ | T]] [[+]] = λ · ⟦[[1 | T]]⟧ [[+]] = λ · ⟦f⟧

[[Klick]]

> **Wellengleichung:**
> [[Skizze ph-welle]]
> ~ c = λ · f
> | Zeichen | Bedeutung | Einheit |
> | λ | Wellenlänge: Abstand von Berg zu Berg | [λ] = 1 m |
> | f | Frequenz | [f] = 1/s = 1 Hz |
> | c | Ausbreitungsgeschwindigkeit | [c] = 1 m/s |
> Auf einem Seil und beim Schall hängt c nur vom **Medium** ab, nicht von der Frequenz.
> **In Worten:** Doppelte Frequenz: halbe Wellenlänge (im selben Medium).

[[Klick]]

| Welle | c |
| Schall in Luft | [[+]] 340 m/s |
| Schall in Wasser | [[+]] 1400 m/s |
| Licht und Funk | [[+]] 300 000 000 m/s |
| Schiffswelle, 10 m lang | [[+]] 4 m/s |
| Tsunami, über 100 km lang | [[+]] 200 m/s |

Auf Wasser laufen lange Wellen schneller als kurze.

[[Klick]]

**Rechenbeispiel:** Dein WLAN funkt mit 2,4 GHz. Wie lang sind seine Wellen?

~ c = 3 · 10⁸ m/s
~ f = 2,4 · 10⁹ Hz
~ λ = [[c | f]] [[+]] = [[3 · 10⁸ | 2,4 · 10⁹]] [[+]] = 0,125 m

Das sind 12,5 cm, etwa so lang wie dein Handy.""")

A('Übung 1: Wellen ablesen', ['wl-arten', 'ph1-wl-seile-tab'])

T('Lärm mit Lärm auslöschen', """**Im Zug brummt es. Ein guter Kopfhörer macht zusätzlichen Schall, und es wird leiser. Wie geht das?** Schalte um.

[[Animation antischall]]

[[Klick]]

Treffen sich zwei Wellen, **addieren** sich ihre Auslenkungen. Das heißt **Interferenz**.

| | Lärm | Gegenwelle | am Ohr |
| Berg auf Tal | +1 | −1 | [[+]] 0 |
| Berg auf Berg | +1 | +1 | [[+]] +2 |

[[Klick]]

Bei tiefen, gleichmäßigen Geräuschen (Motor, Flugzeug) klappt das gut. Stimmen ändern sich zu schnell.""")

T('Zwei Arten von Interferenz', """**Wie weit musst du die zweite Welle verschieben, damit es still wird?** Probiere es mit dem Regler.

[[Animation wellenschieben]]

[[Klick]]

| Welle 2 ist verschoben um | Es trifft |
| 0 | [[+]] Berg auf Berg |
| [[λ | 2]] | [[+]] Berg auf Tal |
| λ | [[+]] Berg auf Berg |

Diese Verschiebung heißt **Gangunterschied**.

[[Klick]]

**Und wenn die Wellen verschieden hoch sind?** Stell die Amplitude von Welle 2 um.

| Welle 1 | Welle 2 | Berg auf Berg | Berg auf Tal |
| 2 cm | 2 cm | [[+]] 4 cm | [[+]] 0 |
| 2 cm | 3 cm | [[+]] 5 cm | [[+]] 1 cm |

[[Klick]]

> **Interferenz:** Wellen mit gleicher Wellenlänge überlagern sich.
> [[Skizze ph-interferenz]]
> | | Gangunterschied | Amplitude |
> | **konstruktiv** | 0, λ, 2λ, … | r₁ + r₂ |
> | **destruktiv** | [[λ | 2]], [[3λ | 2]], … | r₁ − r₂ |
> r₁ ist die größere der beiden Amplituden. Ganz **ausgelöscht** wird nur, wenn beide Wellen gleich hoch sind.""")

T('Zwei Saiten, fast gleich gestimmt', """**Mia stimmt die Gitarre. Eine Saite klingt mit 440 Hz, die andere mit 444 Hz. Was hört sie, wenn beide gleichzeitig klingen?** Was glaubst du?

[[Animation schwebung]]

[[Klick]]

| Saite 1 | Saite 2 | laut und leise |
| 440 Hz | 444 Hz | [[+]] 4-mal pro Sekunde |
| 440 Hz | 442 Hz | [[+]] 2-mal pro Sekunde |
| 440 Hz | 441 Hz | [[+]] 1-mal pro Sekunde |
| 440 Hz | 440 Hz | [[+]] immer gleich laut |

[[Klick]]

Jede Saite allein klingt gleichmäßig. Zusammen verschieben sich die Wellen ständig gegeneinander: Berg auf Berg ist **laut**, Berg auf Tal ist **leise**. Beim Stimmen dreht man so lange, bis das aufhört.

[[Klick]]

> **Schwebung:** Zwei Töne mit fast gleicher Frequenz werden zusammen abwechselnd laut und leise.
> ~ f_S = f₂ − f₁
> f_S ist die Zahl der Schwebungen pro Sekunde, f₂ die höhere Frequenz.
> **In Worten:** 3 Hz Unterschied: 3-mal pro Sekunde laut und leise.""")

T('Wann bleibt die Welle stehen?', """**Ein Seil ist rechts fest. Links bewegt ein Motor das andere Ende ein kleines Stück auf und ab. Bei welchen Frequenzen schwingt das Seil stark?** Was glaubst du?

[[Animation seilerreger]]

[[Klick]]

| Frequenz | Bäuche | Wellenlänge |
| 1 Hz | [[+]] 1 | [[+]] 4 m |
| 2 Hz | [[+]] 2 | [[+]] 2 m |
| 3 Hz | [[+]] 3 | [[+]] [[4 | 3]] m |
| 4 Hz | [[+]] 4 | [[+]] 1 m |
| 2,5 Hz | [[+]] keine | [[+]] passt nicht |

[[Klick]]

Die Welle läuft zum festen Ende, wird dort **reflektiert** und überlagert sich mit den Wellen, die nachkommen. Passt die Frequenz, verstärken sie einander und das Seil schaukelt sich auf: **Resonanz**.

[[Klick]]

> **Stehende Welle:** Hinlaufende und reflektierte Welle überlagern sich. Das Muster läuft nicht weiter.
> [[Skizze ph-mb-stehend]]
> **Knoten** bleiben in Ruhe, **Bäuche** schwingen am stärksten.
> Von Knoten zu Knoten ist es eine **halbe** Wellenlänge.
> Stark wird sie nur, wenn halbe Wellenlängen genau auf das Seil passen.""")

T('Ein Drittel der Wellenlänge, dreifache Frequenz', """**3 Bäuche statt 1 Bauch: Die Wellenlänge ist nur mehr ein Drittel. Warum ist die Frequenz dann genau dreimal so groß?**

[[Bild ph-drittel]]

Auf demselben Seil ist jede Welle gleich schnell, hier 4 m/s. In 1 s laufen also immer 4 m Welle vorbei. Wie viele Wellen sind das?

| Wellenlänge | Wellen in 1 s | Frequenz |
| 4 m | [[+]] 1 | [[+]] 1 Hz |
| 2 m | [[+]] 2 | [[+]] 2 Hz |
| [[4 | 3]] m | [[+]] 3 | [[+]] 3 Hz |

[[Klick]]

Ein Drittel so lang, also passen dreimal so viele hinein. Mit der Wellengleichung für die dritte Welle:

~ λ₃ = [[λ₁ | 3]]
~ f₃ = [[c | λ₃]] [[+]] = 3 · [[c | λ₁]] [[+]] = 3 · f₁

[[Klick]]

> **Gleiches Seil, gleiches c:** Halbe Wellenlänge: doppelte Frequenz. Ein Drittel der Wellenlänge: dreifache Frequenz.""")

T('Die Geigensaite', """**Eine Geige hat nur vier Saiten. Wie spielt man darauf Dutzende Töne?** Streiche die Saite an und hör zu.

[[Animation geigensaite]]

[[Klick]]

Beide Enden sind fest, dort sind immer Knoten. Der Bogen regt alle Schwingungen an, die auf die Saite passen.

| Bäuche | Wellenlänge | Frequenz | Intervall |
| 1 | [[+]] 2 · L | [[+]] f₁ | [[+]] Grundton |
| 2 | [[+]] L | [[+]] 2 · f₁ | [[+]] Oktave |
| 3 | [[+]] [[2 · L | 3]] | [[+]] 3 · f₁ | [[+]] Oktave + Quinte |
| 4 | [[+]] [[L | 2]] | [[+]] 4 · f₁ | [[+]] 2 Oktaven |
| 5 | [[+]] [[2 · L | 5]] | [[+]] 5 · f₁ | [[+]] 2 Oktaven + Terz |

[[Klick]]

Jede **Oktave** verdoppelt die Frequenz. Eine Quinte ist das 1,5-Fache, eine große Terz das 1,25-Fache.""")

T('So wird der Ton höher', """**Die Saite ist 33 cm lang. Welchen Ton spielt sie mit einem Bauch?**

[[Bild ph-saiten]]

~ L = 0,33 m
~ λ₁ = 2 · L [[+]] = 0,66 m
~ c = 290 m/s
~ f₁ = [[c | λ₁]] [[+]] = [[290 | 0,66]] [[+]] ≈ 440 Hz

Das ist der Kammerton a, nach dem sich das ganze Orchester stimmt.

[[Klick]]

> **Saite, an beiden Enden fest:**
> ~ f₁ = [[c | 2 · L]]
> f₁ ist der **Grundton**. Die **Obertöne** haben die doppelte, dreifache, vierfache Frequenz und so weiter.
> **In Worten:** Halbe Länge: doppelte Frequenz. Doppelte Geschwindigkeit der Welle: auch doppelte Frequenz.

[[Klick]]

Ein Ton wird höher, wenn λ kleiner oder c größer wird. Was ändert sich hier?

| | c | λ₁ = 2 · L | f₁ |
| Finger auf die Saite | [[+]] gleich | [[+]] kleiner | [[+]] höher |
| Saite stärker spannen | [[+]] größer | [[+]] gleich | [[+]] höher |
| dünnere Saite | [[+]] größer | [[+]] gleich | [[+]] höher |

[[Klick]]

Dasselbe passiert mit der Luft in Flöten und Orgelpfeifen und mit den Mikrowellen im Herd. Der Drehteller sorgt dafür, dass nichts dauernd in einem kalten Knoten steht.""")

A('Übung 2: Stehende Wellen', ['ph1-wl-seil-tab', 'ph1-wl-knoten-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Welle | Schwingung, die sich ausbreitet: Energie ja, Materie nein |
> | transversal | Teilchen schwingen quer (Seil, Licht) |
> | longitudinal | Teilchen schwingen längs (Schall, Feder) |
> | Wellengleichung | c = λ · f; auf dem Seil und beim Schall hängt c nur vom Medium ab |
> | Interferenz | Auslenkungen addieren sich: Berg auf Berg verstärkt, Berg auf Tal löscht aus |
> | stehende Welle | hinlaufende und reflektierte Welle überlagert; Knoten in Ruhe, von Knoten zu Knoten λ/2 |
> | Saite | Grundton f₁ = [[c | 2 · L]]; Obertöne 2 · f₁, 3 · f₁, … |

**Rückblick:** Die Ente am Teich: Was hast du am Anfang vermutet? Erkläre in einem Satz, was eine Welle transportiert und was nicht.

**Weiter:** Wie laut ist laut, und warum klingt die Hupe eines vorbeifahrenden Zugs plötzlich tiefer? [[Lernpfad: Schall und Doppler-Effekt]].""")

A('Selbsttest', ['ph1-wl-st-luecke', 'ph1-wl-st-stellung-mc'])

PF('wellen', 'Wellen',
   'Ente am Teich, Quer- und Längswellen, Wellengleichung am Seil, Interferenz und Antischall, Schwebung, stehende Wellen auf Seil und Geigensaite.',
   'Wellen')
PK('wellen', 'Wellen', ['wl-lambda-graph', 'wl-schall', 'ph1-wl-interferenz-mc', 'ph1-wl-fledermaus', 'ph1-wl-st-wasser', 'ph1-pk-wl-handy', 'ph1-pk-wl-seil-tab', 'ph1-pk-wl-zuord', 'ph1-pk-wl-harfe', 'ph1-wl-bass-tab', 'ph1-pk-wl-klick', 'ph1-pk-wl-stellung-mc'], 'Wellen')

# =====================================================================================================================
# WELLEN 2: Schall und Doppler-Effekt
# =====================================================================================================================
T('Musik aus der Flasche', """**Zwei gleiche Glasflaschen, eine fast voll mit Wasser, eine fast leer. Du bläst über die Öffnung, bis es tutet. Welche klingt tiefer?** Probiere es aus.

[[Klick]]

[[Bild ph-flaschen]]

| | fast voll | fast leer |
| Luftsäule | [[+]] kurz | [[+]] lang |
| schwingt | [[+]] schnell | [[+]] langsam |
| Ton | [[+]] hoch | [[+]] tief |

[[Klick]]

Beim Blasen schwingt die **Luft** in der Flasche, nicht das Glas. Lange Luftsäulen schwingen langsam, so wie lange Pendel.

[[Klick]]

**Mini-Experiment:** Ein Lineal über die Tischkante halten und anschnipsen. Kürzer herausstehen lassen: schneller, höher.""")

T('Wie kommt der Ton zum Ohr?', """**Was passiert zwischen Lautsprecher und Ohr?** Vergleiche die drei Töne.

[[Animation lautsprecher]]

[[Klick]]

Der Lautsprecher drückt die Luft im Takt zusammen. Dichte und dünne Stellen laufen zum Ohr: **Schall ist eine Longitudinalwelle.**

[[Klick]]

| Was wir hören | Was dahintersteckt |
| Tonhöhe | [[+]] Frequenz |
| Lautstärke | [[+]] Amplitude |

[[Klick]]

**Zahlenbeispiel:** Beim tiefen Ton dauert eine Schwingung 4 ms.

~ T = 4 ms [[+]] = 0,004 s
~ f = [[1 | T]] [[+]] = [[1 | 0,004]] [[+]] = 250 Hz

[[Klick]]

> **Schall** braucht ein **Medium**: In Luft läuft er mit 340 m/s, in Wasser mit 1400 m/s, in Stahl mit 5000 m/s. Im Vakuum gibt es keinen Schall.
> Menschen hören etwa **20 Hz bis 20 000 Hz**, im Alter weniger.""")

T('Ton, Klang, Geräusch', """**Am Telefon erkennst du eine Freundin schon am „Hallo“, auch wenn jemand anderer gleich hoch spricht. Woran?**

[[Klick]]

[[Bild ph-tonklang]]

| | Kurve | Beispiel |
| Ton | [[+]] eine Sinuskurve | [[+]] Stimmgabel |
| Klang | [[+]] Muster, das sich wiederholt | [[+]] Gitarre, Stimme |
| Geräusch | [[+]] kein festes Muster | [[+]] Rauschen, Rascheln |

[[Klick]]

> **Klang** ist Grundton plus **Obertöne** (2-, 3-, 4-fache Frequenz …). Welche Obertöne wie stark mitklingen, macht die **Klangfarbe**.

Daran erkennst du die Stimme.""")

A('Übung 1: Töne', ['ph1-sc-flasche-mc', 'ph1-sc-schirm-tab'])

T('Wie laut sind 100 Frösche?', """**Am Teich quakt ein Frosch, dann zwei, dann zehn, dann hundert. Ist es dann hundertmal so laut?** Was glaubst du?

[[Animation froschteich]]

[[Klick]]

| Frösche | Intensität | Pegel |
| 1 | 1-fach | [[+]] 50 dB |
| 2 | 2-fach | [[+]] 53 dB |
| 10 | 10-fach | [[+]] 60 dB |
| 20 | 20-fach | [[+]] 63 dB |
| 100 | 100-fach | [[+]] 70 dB |

[[Klick]]

Zehnmal so viele Frösche empfindet das Ohr nur als **einen Schritt lauter**. Darum misst man die Lautstärke in **Dezibel**.

[[Klick]]

> **Schallpegel:**
> | Intensität | Pegel |
> | mal 2 | + 3 dB |
> | mal 10 | + 10 dB |
> | mal 100 | + 20 dB |
> ~ L = 10 · lg([[I | I₀]]) dB
> I ist die Schallintensität (Leistung pro Quadratmeter), I₀ = 10⁻¹² W/m² die Hörschwelle.

[[Klick]]

**Nachgerechnet** für einen Frosch mit 10⁻⁷ W/m²:

~ L = 10 · lg([[10⁻⁷ | 10⁻¹²]]) [[+]] = 10 · lg(10⁵) [[+]] = 10 · 5 [[+]] = 50 dB""")

T('Ab wann wird es gefährlich?', """**Kopfhörer am Anschlag: schlimm oder egal?**

[[Klick]]

[[Bild ph-dezibel]]

Ab **85 dB** schadet dauernder Lärm dem Gehör. Zerstörte Hörzellen wachsen nicht nach.

| Pegel | höchstens pro Tag |
| 85 dB | [[+]] 8 Stunden |
| 88 dB | [[+]] 4 Stunden |
| 91 dB | [[+]] 2 Stunden |
| 100 dB | [[+]] 15 Minuten |

3 dB mehr heißt doppelte Intensität, also halbe Zeit.

[[Klick]]

**Hörfläche:** Am empfindlichsten ist das Ohr bei **2000 bis 5000 Hz** (Sprache, Babygeschrei). Sehr tiefe Töne brauchen viel mehr Pegel, um gleich laut zu wirken. Darum piepsen Rauchmelder bei rund 3000 Hz.""")

A('Übung 2: Lautstärke', ['ph1-pk-sc-db-tab', 'ph1-sc-klang-zuord'])

T('Der hupende Zug', """**Ein Schnellzug rast hupend durch den Bahnhof: Tüüüü-tööööö. Genau beim Vorbeifahren kippt der Ton nach unten. Hat der Zug zwei Hupen?** Was glaubst du?

[[Animation zughupe]]

[[Klick]]

| | Wellenberge | Tom hört |
| Zug steht | überall gleich weit | [[+]] 400 Hz |
| Zug kommt | [[+]] dicht | [[+]] 453 Hz |
| Zug fährt weg | [[+]] weit auseinander | [[+]] 358 Hz |

[[Klick]]

Nein. Die Hupe macht immer denselben Ton. Aber jeder neue Wellenberg startet ein Stück weiter vorne: **Vorne liegen sie dichter, hinten weiter auseinander.**

[[Klick]]

> **Doppler-Effekt:**
> [[Skizze ph-mb-doppler]]
> Quelle kommt näher: **höherer** Ton. Quelle entfernt sich: **tieferer** Ton.""")

T('Den Doppler-Effekt berechnen', """**Um wie viel höher ist der Ton?** Schau eine Sekunde lang zu, während der Zug mit 40 m/s auf Tom zufährt.

[[Klick]]

| In 1 Sekunde | |
| Wellenberge aus der Hupe | [[+]] 400 |
| Der Schall kommt weit | [[+]] 340 m |
| Der Zug kommt weit | [[+]] 40 m |

[[Klick]]

Die 400 Berge haben also nur 340 m − 40 m = 300 m Platz.

~ λ = [[300 m | 400]] [[+]] = 0,75 m
~ f = [[c | λ]] [[+]] = [[340 | 0,75]] [[+]] ≈ 453 Hz

[[Klick]]

> | Die Quelle … | Tom hört |
> | kommt näher | f = f₀ · [[c | c − v]] |
> | entfernt sich | f = f₀ · [[c | c + v]] |
> f₀ ist die Frequenz der Hupe, c die Schallgeschwindigkeit, v die Geschwindigkeit der Quelle.
> **In Worten:** Kommt die Quelle näher, klingt der Ton höher. Entfernt sie sich, klingt er tiefer.

[[Klick]]

**Und beim Wegfahren?**

~ f₀ = 400 Hz
~ c = 340 m/s
~ v = 40 m/s
~ f = 400 · [[340 | 340 + 40]] [[+]] = 400 · [[340 | 380]] [[+]] ≈ 358 Hz

[[Klick]]

**Schallmauer:** Fliegt ein Jet schneller als der Schall, türmen sich alle Wellenberge zu einem Kegel auf. Streift er dich, hörst du den **Überschallknall**. In der Animation: „Düsenjet“.""")

T('Doppler bei den Sternen', """**Auch Licht ist eine Welle. Was passiert mit dem Licht eines Sterns, der sich bewegt?**

[[Klick]]

[[Bild ph-dopplerlicht]]

| Der Stern … | Wellen | Linien rücken |
| kommt näher | [[+]] kürzer | [[+]] zum Blauen |
| fährt weg | [[+]] länger | [[+]] zum Roten (**Rotverschiebung**) |

[[Klick]]

**So findet man fremde Planeten:** Ein großer Planet zieht an seinem Stern. Der Stern „eiert“, und seine Linien wandern im Takt hin und her. So entdeckte man 1995 den ersten Planeten bei einem sonnenähnlichen Stern (Nobelpreis 2019).

[[Klick]]

**Das Universum dehnt sich aus:** Bei fernen Galaxien rücken die Linien fast immer zum Roten, und zwar umso mehr, je weiter sie weg sind (Hubble 1929).

[[Klick]]

| Doppler im Alltag | Was wird gemessen? |
| Radarpistole | [[+]] Tempo von Autos |
| Ultraschall beim Arzt | [[+]] Tempo des Blutes |
| Wetterradar | [[+]] Bewegung des Regens |""")

A('Übung 3: Doppler-Effekt', ['ph1-sc-motorrad-tab', 'ph1-sc-doppler-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Schall | Längswelle, in Luft 340 m/s, im Vakuum keiner |
> | Tonhöhe | Frequenz |
> | Lautstärke | Amplitude |
> | Ton, Klang, Geräusch | Sinuskurve; Grundton mit Obertönen; kein festes Muster |
> | Schallpegel | mal 10: + 10 dB; mal 2: + 3 dB; ab 85 dB Gehörschutz |
> | Doppler-Effekt | nähern: höher, f₀ · [[c | c − v]]; entfernen: tiefer, f₀ · [[c | c + v]] |
> | Rotverschiebung | Galaxien entfernen sich, das Universum dehnt sich aus |

**Rückblick:** 100 Frösche: Was hast du geschätzt? Um wie viel dB wird es lauter, wenn sich die Zahl der Frösche verdoppelt?""")

A('Selbsttest', ['ph1-sc-exoplanet-mc', 'ph1-sc-st-luecke', 'ph1-sc-st-stellung-mc'])

PF('schall', 'Schall und Doppler-Effekt',
   'Musik aus der Flasche, Tonhöhe und Lautstärke, Ton, Klang und Geräusch, Dezibel mit hundert Fröschen, Doppler-Effekt beim hupenden Zug und bei den Sternen.',
   'Wellen')
PK('schall', 'Schall und Doppler-Effekt', ['wl-weltall', 'ph1-sc-st-echo', 'ph1-pk-sc-feuerwerk', 'ph1-sc-pegel-tab', 'ph1-sc-modellflug-tab', 'ph1-pk-sc-doppler', 'ph1-pk-sc-zuord', 'ph1-pk-sc-luecke', 'ph1-pk-sc-stellung-mc'], 'Wellen')

PFADE, PAKETE = B.PFADE, B.PAKETE
