"""Physik Modul 1, Themengebiet Wellen: Lernpfade „Wellen“ und „Schall und Doppler-Effekt“ (30.12.2026).
Wellen, Akustik, Doppler-Effekt. Quelle: Skriptum Wellen_2026. Aufgaben ph1-wl-*, ph1-sc-*.
Animationen welle, saite, dezibel, doppler. Bilder ph-wellenarten, ph-dopplerlicht."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

g_interferenz = [
 {'x': 'Ort x in m', 'y': 'y', 'xmax': 4, 'ymax': 2.5, 'ymin': -2.5, 'xstep': 1, 'ystep': 1,
  'kurven': [{'f': 'sin(3.1416*x)', 'von': 0, 'bis': 4, 'name': 'Welle 1', 'farbe': '#1f4e9e'}, {'f': 'sin(3.1416*x)+0.001', 'von': 0, 'bis': 4, 'name': 'Welle 2 (Gangunterschied 0)', 'farbe': '#c0392b'}, {'f': '2*sin(3.1416*x)', 'von': 0, 'bis': 4, 'name': 'Summe: doppelte Amplitude', 'farbe': '#2e7d32'}],
  'unter': 'Konstruktive Interferenz: Berg trifft Berg (Gangunterschied 0, λ, 2λ, …). Die Summe hat die doppelte Amplitude.'},
 {'x': 'Ort x in m', 'y': 'y', 'xmax': 4, 'ymax': 2.5, 'ymin': -2.5, 'xstep': 1, 'ystep': 1,
  'kurven': [{'f': 'sin(3.1416*x)', 'von': 0, 'bis': 4, 'name': 'Welle 1', 'farbe': '#1f4e9e'}, {'f': '-sin(3.1416*x)', 'von': 0, 'bis': 4, 'name': 'Welle 2 (um λ/2 verschoben)', 'farbe': '#c0392b'}, {'f': '0*x', 'von': 0, 'bis': 4, 'name': 'Summe: Ruhe', 'farbe': '#2e7d32'}],
  'unter': 'Destruktive Interferenz: Berg trifft Tal (Gangunterschied λ/2, 3λ/2, …). Die Wellen löschen einander aus.'},
]
g_klang = [
 {'x': 't in ms', 'y': 'Druck', 'xmax': 4, 'ymax': 2, 'ymin': -2, 'xstep': 1, 'ystep': 1,
  'kurven': [{'f': 'sin(3.1416*x)', 'von': 0, 'bis': 4, 'name': 'Ton (Stimmgabel)', 'farbe': '#1f4e9e'},
             {'f': 'sin(3.1416*x)+0.5*sin(6.2832*x)+0.3*sin(9.4248*x)', 'von': 0, 'bis': 4, 'name': 'Klang (Grundton + Obertöne)', 'farbe': '#2e7d32'},
             {'f': '0.5*sin(11*x)+0.4*sin(17.3*x)+0.3*sin(29.1*x)+0.3*sin(5.3*x)', 'von': 0, 'bis': 4, 'name': 'Geräusch', 'farbe': '#c0392b'}],
  'unter': 'Ton: eine Sinusschwingung. Klang: Grundton mit Obertönen (ganzzahlige Vielfache der Grundfrequenz). Geräusch: unregelmäßig, kein fester Takt.'},
]

# =====================================================================================================================
# WELLEN 1: Wellen
# =====================================================================================================================
T('Nimmt die Welle das Holzstück mit?', """**Ein Holzstück treibt auf einem Teich. Du wirfst einen Stein hinein, die Wellen laufen zum Holz.** Was glaubst du: Schwimmt das Holzstück mit der Welle zum Ufer?

> **Mini-Experiment:** Ein langes Seil oder eine Spiralfeder (Slinky) auf dem Boden, ein Ende festhalten lassen. Einmal seitlich schlagen: ein Wellenberg läuft los. Die Feder zusammendrücken und loslassen: eine Verdichtung läuft durch. Das Seil selbst bleibt, wo es ist.

[[Klick]]

Nein. Die Welle **hebt und senkt** das Holz, aber sie nimmt es nicht mit. Genauso bei der La-Ola im Stadion: Die Welle läuft um das Stadion, die Leute bleiben auf ihren Plätzen. Was wandert, ist die **Bewegung**, nicht das Material.

> **Welle:** Eine Welle ist eine Schwingung, die sich im Raum ausbreitet. Sie transportiert **Energie, aber keine Materie**.

[[Bild ph-wellenarten]]

> | Wellenart | Teilchen schwingen … |
> | **Transversalwelle** (Querwelle): Seil, Wasser, La-Ola, Licht | quer zur Ausbreitung |
> | **Longitudinalwelle** (Längswelle): Schall, Spiralfeder, Stau | längs der Ausbreitung |""")

T('Messstation: Seilwelle vermessen', """**Wie hängen Frequenz, Wellenlänge und Tempo zusammen?** Miss es am Seil.

[[Animation welle]]

**So gehst du vor:** Stell 1 Hz ein, halte die Bewegung an und lies am Maßstab die **Wellenlänge λ** ab (Abstand zweier Berge). Trag ein. Dann 2 Hz und 3 Hz. Dann das schwere Seil. Beobachte den Korken: Fährt er mit?

[[Klick]]

> **Grundgrößen einer Welle:**
> | Größe | Bedeutung |
> | Amplitude | größte Auslenkung |
> | Wellenlänge λ („lambda“) | Abstand zweier Berge (m) |
> | T und f = 1/T | wie bei der Schwingung |
> | Geschwindigkeit c | Tempo eines Bergs (m/s) |

In einer Schwingungsdauer T rückt der Wellenberg genau um eine Wellenlänge weiter: c = λ / T, und mit f = 1/T:

> **Wellengleichung:**
> ~ c = λ · f
> Die Geschwindigkeit c hängt nur vom **Medium** ab (Seil, Luft, Wasser), nicht von der Frequenz. Darum gilt: **doppelte Frequenz, halbe Wellenlänge.**

| Welle | c |
| Schall in Luft | 340 m/s |
| Schall in Wasser | 1400 m/s |
| Licht, Funk | 300 000 km/s |

**Beispiel:** Dein WLAN funkt mit 2,4 GHz. λ = c / f = 3 · 10⁸ : 2,4 · 10⁹ = 0,125 m = **12,5 cm**. Der Kammerton a (440 Hz) hat in Luft λ = 340 : 440 = 0,77 m, unter Wasser 1400 : 440 = 3,2 m.""")

A('Übung 1: Wellengleichung', ['wl-arten', 'wl-lambda-graph', 'ph1-wl-fledermaus'])

T('Zwei Wellen treffen sich: Interferenz', """**Kopfhörer mit Geräuschunterdrückung lassen den Lärm im Zug fast verschwinden.** Wie kann man Schall mit Schall „wegzaubern“?

Treffen zwei Wellen am selben Ort zusammen, **addieren sich ihre Auslenkungen**. Das heißt Interferenz.

[[Grafik 1]]

[[Grafik 2]]

> **Interferenz:**
> | Interferenz | Gangunterschied |
> | **konstruktiv**: Berg auf Berg, Verstärkung | 0, λ, 2λ, … |
> | **destruktiv**: Berg auf Tal, Auslöschung | λ/2, 3λ/2, … |

**Antischall:** Das Mikrofon am Kopfhörer nimmt den Lärm auf, die Elektronik erzeugt eine Gegenwelle mit vertauschtem Berg und Tal. Am Ohr trifft Berg auf Tal: destruktive Interferenz, der Lärm wird leise. Das klappt gut bei tiefen, gleichmäßigen Geräuschen (Motor, Flugzeug), schlecht bei schnellen Änderungen (Stimmen).

Zwei Töne mit fast gleicher Frequenz wechseln zwischen Verstärkung und Auslöschung: Man hört ein An- und Abschwellen, die **Schwebung**. So stimmen Musiker ihre Instrumente: Die Schwebung verschwindet, wenn beide gleich hoch klingen.""", g_interferenz)

T('Messstation: die Geigensaite', """**Eine Geige hat nur vier Saiten. Wie macht die Geigerin daraus Dutzende verschiedene Töne?**

Eine Welle läuft die Saite entlang, wird am festen Ende reflektiert und überlagert sich mit sich selbst. Bei passender Frequenz entsteht eine **stehende Welle**: Manche Stellen bleiben immer in Ruhe (**Knoten**), andere schwingen am stärksten (**Bäuche**).

[[Animation saite]]

**So gehst du vor:** Schau dir die Grundschwingung an und zähle Knoten und Bäuche. Wie viele halbe Wellenlängen passen auf die Saite? Dann die 2., 3. und 4. Oberschwingung. Zum Schluss: Saite verkürzen (Finger auf das Griffbrett).

[[Klick]]

> **Stehende Welle:** Zwei gleiche, gegenläufige Wellen (hinlaufend und reflektiert) überlagern sich. Knoten und Bäuche bleiben am Ort. Der Abstand zweier Knoten ist **λ/2**.
> **Eigenfrequenzen einer Saite** der Länge L (beide Enden fest):
> ~ f_n = n · c / (2 · L)    n = 1, 2, 3, …
> Grundschwingung n = 1: eine halbe Wellenlänge passt auf die Saite, λ₁ = 2L. Obertöne: 2 f₁, 3 f₁, …

**Beispiel a-Saite:** L = 33 cm, c = 290 m/s. λ₁ = 2 · 0,33 = 0,66 m, f₁ = 290 : 0,66 ≈ **440 Hz**, der Kammerton a, nach dem sich das ganze Orchester stimmt. Setzt die Geigerin den Finger so auf, dass nur noch 22 cm schwingen (zwei Drittel), hört man 660 Hz. Dickere Saiten (kleineres c) klingen tiefer, stärker gespannte höher.

Das Gleiche passiert in Flöten und Orgelpfeifen mit der Luftsäule, in der Mikrowelle (Drehteller, weil Knoten kalt bleiben) und in jedem WLAN-Zimmer.""")

A('Übung 2: Interferenz und Saite', ['ph1-wl-interferenz-mc', 'ph1-wl-bass-tab', 'ph1-wl-knoten-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Welle | Schwingung breitet sich aus; transportiert Energie, keine Materie |
> | transversal / longitudinal | quer (Seil, Licht) / längs (Schall, Feder) |
> | Wellengleichung | c = λ · f; c hängt nur vom Medium ab |
> | Interferenz | Auslenkungen addieren sich; Berg + Berg verstärkt, Berg + Tal löscht aus |
> | stehende Welle | Knoten und Bäuche fest; Knotenabstand λ/2 |
> | Saite | f_n = n · c / (2L); Grundschwingung λ₁ = 2L |

**Rückblick:** Das Holzstück am Teich: Was hast du am Anfang vermutet? Erkläre jetzt in einem Satz, was eine Welle transportiert und was nicht.

**Weiter:** Schall ist eine Longitudinalwelle. Wie laut ist laut, und warum klingt die Hupe eines vorbeifahrenden Zugs plötzlich tiefer? Lernpfad [[Lernpfad: Schall und Doppler-Effekt]].""")

A('Selbsttest', ['ph1-wl-st-wasser', 'ph1-wl-st-luecke', 'ph1-wl-st-stellung-mc'])

PF('wellen', 'Wellen',
   'Holzstück am Teich und La-Ola: Transversal- und Longitudinalwelle, Wellengleichung an der Messstation, Interferenz und Antischall, stehende Wellen auf der Geigensaite.',
   'Wellen')
PK('wellen', 'Wellen', ['wl-schall', 'ph1-pk-wl-handy', 'ph1-pk-wl-seil-tab', 'ph1-pk-wl-zuord', 'ph1-pk-wl-harfe', 'ph1-pk-wl-klick', 'ph1-pk-wl-stellung-mc'], 'Wellen')

# =====================================================================================================================
# WELLEN 2: Schall und Doppler-Effekt
# =====================================================================================================================
T('Musik aus der Flasche', """**Zwei gleiche Glasflaschen, eine fast voll mit Wasser, eine fast leer. Du bläst über die Öffnung, bis es tutet.** Welche klingt tiefer? Was glaubst du? Probiere es aus.

[[Klick]]

Die fast **leere** klingt tiefer. Beim Blasen schwingt die Luft in der Flasche. Eine lange Luftsäule schwingt langsamer als eine kurze, so wie ein langes Pendel. Diese Schwingung läuft als **Schallwelle** zu deinem Ohr, und je langsamer sie ist, desto tiefer ist der Ton.

> **Schall** ist eine **Longitudinalwelle**: Die Luftteilchen schwingen hin und her, Verdichtungen und Verdünnungen laufen mit 340 m/s durch die Luft (in Wasser 1400 m/s, in Stahl 5000 m/s). Im Vakuum gibt es keinen Schall, weil nichts schwingen kann.
> | Was wir hören | Was physikalisch dahintersteckt |
> | Tonhöhe | Frequenz (hoch: hohe Frequenz) |
> | Lautstärke | Amplitude |
> | Hörbereich | etwa 20 Hz bis 20 kHz (im Alter weniger) |

> **Mini-Experiment:** Lineal an der Tischkante festhalten und anschnipsen. Kürzer herausstehen lassen: schneller, höher. Länger: langsamer, tiefer.

[[Grafik 1]]

> **Ton:** eine Sinusschwingung (Stimmgabel). **Klang:** Grundton und Obertöne mit ganzzahligen Vielfachen der Grundfrequenz (Gitarre, Stimme). **Geräusch:** unregelmäßig (Rauschen, Rascheln).

**Klangfarbe:** Am Telefon erkennst du eine Freundin schon am „Hallo“, auch wenn jemand anderer genau gleich hoch spricht. Der Unterschied steckt in den **Obertönen**: welche vorkommen und wie stark. Das nennt man Klangfarbe.""", g_klang)

T('Messstation: Wie laut sind 50 Frösche?', """**Am Teich quakt ein Frosch. Dann zwei, dann zehn, dann hundert.** Wie laut wird es? Was glaubst du: Klingen 10 Frösche zehnmal so laut wie einer?

[[Animation dezibel]]

**So gehst du vor:** Trag den Pegel für 1, 2, 4, 10, 50 und 100 Frösche in die Tabelle ein. Um wie viel dB steigt er bei doppelt so vielen? Bei zehnmal so vielen?

[[Klick]]

Die **Schallintensität** I (Leistung pro Quadratmeter) addiert sich: 10 Frösche, 10-fache Intensität. Das Ohr empfindet das aber nicht als zehnmal so laut, sondern nur als **einen Schritt lauter** (Weber-Fechner-Gesetz). Darum rechnet man mit dem Logarithmus.

> **Schallpegel:**
> ~ L = 10 · lg(I / I₀) dB    mit I₀ = 10⁻¹² W/m² (Hörschwelle)
> Zehnfache Intensität: **+10 dB**. Doppelte Intensität: **+3 dB**. Halbe Intensität: −3 dB.

| Schallquelle | Pegel |
| Hörschwelle | 0 dB |
| Flüstern | 20 bis 30 dB |
| Gespräch | 60 dB |
| starker Verkehr | 80 dB |
| Disco, Presslufthammer | 100 bis 110 dB |
| Schmerzgrenze | 130 dB |

Ab etwa **85 dB** schadet dauernder Lärm dem Gehör: Gehörschutz ist Pflicht. Kopfhörer am Anschlag schaffen 100 dB.

**Hörfläche:** Wie laut wir einen Ton empfinden, hängt auch von der Frequenz ab. Am empfindlichsten ist das Ohr bei **2000 bis 5000 Hz** (Sprache, Babygeschrei); sehr tiefe und sehr hohe Töne brauchen viel mehr Pegel, um gleich laut zu wirken. Darum piepsen Rauchmelder bei rund 3000 Hz: Dort wecken sie uns am sichersten, und das mit einer kleinen Batterie.""")

A('Übung 1: Schall und Lautstärke', ['ph1-sc-flasche-mc', 'ph1-sc-pegel-tab', 'ph1-sc-klang-zuord'])

T('Messstation: der hupende Zug', """**Du stehst am Bahnsteig, ein Schnellzug rast hupend durch.** Tüüüü-tööööö: Genau beim Vorbeifahren kippt der Ton nach unten. Hat der Lokführer eine zweite Hupe?

[[Animation doppler]]

**So gehst du vor:** Lass den Zug stehen (v = 0): Die Wellenberge sind überall gleich weit auseinander. Dann 40 m/s: Vergleiche die Abstände vor und hinter dem Zug, und die Frequenzen, die Mia und Tom hören. Zum Schluss der Düsenzug: Schieb v über 340 m/s.

[[Klick]]

Nein, die Hupe sendet immer denselben Ton, in gleichen Zeitabständen einen Wellenberg nach dem anderen. Fährt der Zug, startet jeder neue Berg ein Stück weiter vorne: **Vorne liegen die Berge dichter** (kürzere Wellenlänge, höherer Ton), hinten weiter auseinander (tieferer Ton).

> **Doppler-Effekt:** Nähern sich Quelle und Beobachter einander, hört man einen höheren Ton, entfernen sie sich, einen tieferen.
> ~ Quelle nähert sich:    f = f₀ · c / (c − v)
> ~ Quelle entfernt sich:    f = f₀ · c / (c + v)

**Beispiel:** 144 km/h = 40 m/s, Hupe 400 Hz. Zufahrt: 400 · 340 : 300 = **453 Hz**. Wegfahrt: 400 · 340 : 380 = **358 Hz**. Der Ton springt um fast 100 Hz nach unten, das sind in der Musik vier Halbtöne.

**Schallmauer:** Ist das Flugzeug so schnell wie der Schall, türmen sich alle Wellenberge vor ihm auf. Bei Überschall bleibt ein Kegel zurück, der als **Überschallknall** über den Boden fegt.

**Doppler bei Licht:** Entfernt sich eine Lichtquelle, werden die Wellen länger, die dunklen Linien in ihrem Spektrum rücken zum Roten (**Rotverschiebung**). Kommt sie näher, rücken sie zum Blauen.

[[Bild ph-dopplerlicht]]

**So findet man fremde Planeten:** Ein großer Planet zieht an seinem Stern, der Stern „eiert“ ein wenig. Seine Linien wandern im Takt des Planeten hin und her, einmal zum Blauen, einmal zum Roten. So wurde 1995 der erste Planet bei einem sonnenähnlichen Stern entdeckt (51 Pegasi, Nobelpreis 2019).

Bei fernen Galaxien rücken die Linien fast immer nur zum Roten, und zwar umso stärker, je weiter sie weg sind: Der Raum **dehnt sich aus** (Hubble 1929). Weitere Anwendungen: Radarpistole der Polizei, Ultraschall-Messung des Blutflusses, Wetterradar.""")

A('Übung 2: Doppler-Effekt', ['ph1-sc-doppler-mc', 'ph1-sc-modellflug-tab', 'ph1-sc-exoplanet-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Schall | Longitudinalwelle, 340 m/s in Luft, kein Schall im Vakuum |
> | Tonhöhe, Lautstärke | Frequenz, Amplitude; Ton / Klang (Obertöne) / Geräusch |
> | Schallpegel | L = 10 lg(I/I₀) dB; ×10 = +10 dB, ×2 = +3 dB; ab 85 dB Gehörschutz |
> | Hörfläche | Ohr am empfindlichsten bei 2 bis 5 kHz |
> | Doppler | Zufahrt höher f₀·c/(c − v), Wegfahrt tiefer f₀·c/(c + v) |
> | Rotverschiebung | Galaxien entfernen sich, Universum dehnt sich aus |

**Rückblick:** 50 Frösche: Was hast du geschätzt? Um wie viel dB wird es lauter, wenn sich die Zahl der Frösche verdoppelt?""")

A('Selbsttest', ['ph1-sc-st-echo', 'ph1-sc-st-luecke', 'ph1-sc-st-stellung-mc'])

PF('schall', 'Schall und Doppler-Effekt',
   'Musik aus der Flasche: Schall als Longitudinalwelle, Ton, Klang und Geräusch, Schallpegel in dB an der Messstation, Hörfläche, Doppler-Effekt beim hupenden Zug und beim Licht der Sterne.',
   'Wellen')
PK('schall', 'Schall und Doppler-Effekt', ['wl-weltall', 'ph1-pk-sc-feuerwerk', 'ph1-pk-sc-db-tab', 'ph1-pk-sc-doppler', 'ph1-pk-sc-zuord', 'ph1-pk-sc-luecke', 'ph1-pk-sc-stellung-mc'], 'Wellen')

PFADE, PAKETE = B.PFADE, B.PAKETE
