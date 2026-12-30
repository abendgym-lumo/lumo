"""Physik Modul 1, Themengebiet Wellen: Lernpfade „Wellen“ und „Schall und Doppler-Effekt“ (30.12.2026).
Themenpool 6 (6A laufende und stehende Wellen: Ö3 88,8 MHz, Gitarrensaite 60 cm / 624 m/s; 6B/6C Akustik: Biene und Hummel,
Ton/Klang/Geräusch, Hörfläche, Weber-Fechner, Doppler, Rotverschiebung). Quelle: Skriptum Wellen_2026. Aufgaben ph1-wl-*, ph1-sc-*.
Animationen welle, saite, dezibel, doppler. Bilder ph-wellenarten, ph-rotverschiebung."""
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

**Maturafrage:** Ö3 sendet auf 88,8 MHz. λ = c / f = 3 · 10⁸ : 88,8 · 10⁶ = **3,38 m**. Ein 50-Hz-Brummton hat in Luft λ = 340 : 50 = 6,8 m, in Wasser 1400 : 50 = 28 m.""")

A('Übung 1: Wellengleichung', ['wl-arten', 'wl-lambda-graph', 'ph1-wl-oe3'])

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

T('Messstation: die Gitarrensaite', """**Warum klingt eine Gitarrensaite höher, wenn man sie auf das Griffbrett drückt?**

Eine Welle läuft die Saite entlang, wird am festen Ende reflektiert und überlagert sich mit sich selbst. Bei passender Frequenz entsteht eine **stehende Welle**: Manche Stellen bleiben immer in Ruhe (**Knoten**), andere schwingen am stärksten (**Bäuche**).

[[Animation saite]]

**So gehst du vor:** Schau dir die Grundschwingung an und zähle Knoten und Bäuche. Wie viele halbe Wellenlängen passen auf die Saite? Dann die 2., 3. und 4. Oberschwingung. Zum Schluss: Saite verkürzen (Finger auf das Griffbrett).

[[Klick]]

> **Stehende Welle:** Zwei gleiche, gegenläufige Wellen (hinlaufend und reflektiert) überlagern sich. Knoten und Bäuche bleiben am Ort. Der Abstand zweier Knoten ist **λ/2**.
> **Eigenfrequenzen einer Saite** der Länge L (beide Enden fest):
> ~ f_n = n · c / (2 · L)    n = 1, 2, 3, …
> Grundschwingung n = 1: eine halbe Wellenlänge passt auf die Saite, λ₁ = 2L. Obertöne: 2 f₁, 3 f₁, …

**Maturafrage:** L = 60 cm, c = 624 m/s. λ₁ = 2 · 0,6 = 1,2 m, f₁ = 624 : 1,2 = **520 Hz**; Obertöne 1040 Hz, 1560 Hz, … Drückt man die Saite auf den 5. Bund (L kürzer), steigt f₁. Dickere Saiten (kleineres c) klingen tiefer, stärker gespannte höher.

Das Gleiche passiert in Flöten und Orgelpfeifen mit der Luftsäule, in der Mikrowelle (Drehteller, weil Knoten kalt bleiben) und in jedem WLAN-Zimmer.""")

A('Übung 2: Interferenz und Saite', ['ph1-wl-interferenz-mc', 'ph1-wl-saite-tab', 'ph1-wl-knoten-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Welle | Schwingung breitet sich aus; transportiert Energie, keine Materie |
> | transversal / longitudinal | quer (Seil, Licht) / längs (Schall, Feder) |
> | Wellengleichung | c = λ · f; c hängt nur vom Medium ab |
> | Interferenz | Auslenkungen addieren sich; Berg + Berg verstärkt, Berg + Tal löscht aus |
> | stehende Welle | Knoten und Bäuche fest; Knotenabstand λ/2 |
> | Saite | f_n = n · c / (2L); Grundschwingung λ₁ = 2L |

**Rückblick:** Das Holzstück am Teich: Was hast du am Anfang vermutet? Erkläre jetzt in einem Satz, was eine Welle transportiert und was nicht.

**Weiter:** Schall ist eine Longitudinalwelle. Wie laut ist laut, und warum klingt das Rettungsauto beim Vorbeifahren plötzlich tiefer? Lernpfad [[Lernpfad: Schall und Doppler-Effekt]].""")

A('Selbsttest', ['ph1-wl-st-wasser', 'ph1-wl-st-luecke', 'ph1-wl-st-stellung-mc'])

PF('wellen', 'Wellen',
   'Holzstück am Teich und La-Ola: Transversal- und Longitudinalwelle, Wellengleichung an der Messstation, Interferenz und Antischall, stehende Wellen auf der Gitarrensaite.',
   'Wellen')
PK('wellen', 'Wellen', ['wl-schall', 'ph1-pk-wl-radio', 'ph1-pk-wl-seil-tab', 'ph1-pk-wl-zuord', 'ph1-pk-wl-saite', 'ph1-pk-wl-klick', 'ph1-pk-wl-stellung-mc'], 'Wellen')

# =====================================================================================================================
# WELLEN 2: Schall und Doppler-Effekt
# =====================================================================================================================
T('Biene oder Hummel?', """**Du sitzt mit geschlossenen Augen auf der Terrasse. Etwas summt vorbei.** Woran hörst du, ob es eine Biene oder eine Hummel war? Was glaubst du?

[[Klick]]

Die Hummel brummt **tiefer**. Ihre Flügel schlagen langsamer (etwa 130-mal pro Sekunde, die Biene über 200-mal). Die Flügel versetzen die Luft in Schwingung, und diese Schwingung läuft als **Schallwelle** zu deinem Ohr.

> **Schall** ist eine **Longitudinalwelle**: Die Luftteilchen schwingen hin und her, Verdichtungen und Verdünnungen laufen mit 340 m/s durch die Luft (in Wasser 1400 m/s, in Stahl 5000 m/s). Im Vakuum gibt es keinen Schall, weil nichts schwingen kann.
> | Was wir hören | Was physikalisch dahintersteckt |
> | Tonhöhe | Frequenz (hoch: hohe Frequenz) |
> | Lautstärke | Amplitude |
> | Hörbereich | etwa 20 Hz bis 20 kHz (im Alter weniger) |

> **Mini-Experiment:** Lineal an der Tischkante festhalten und anschnipsen. Kürzer herausstehen lassen: schneller, höher. Länger: langsamer, tiefer.

[[Grafik 1]]

> **Ton:** eine Sinusschwingung (Stimmgabel). **Klang:** Grundton und Obertöne mit ganzzahligen Vielfachen der Grundfrequenz (Gitarre, Stimme). **Geräusch:** unregelmäßig (Rauschen, Rascheln).

**Maturafrage:** Das C auf der Klarinette klingt anders als am Klavier, obwohl die Grundfrequenz gleich ist. Der Unterschied steckt in den **Obertönen**: welche vorkommen und wie stark. Das nennt man Klangfarbe.""", g_klang)

T('Messstation: Wie laut sind 50 Kinder?', """**Ein Kind ruft im Klassenzimmer. Dann zwei, dann zehn, dann die ganze Schule.** Wie laut wird es? Was glaubst du: Sind 10 Kinder zehnmal so laut wie eines?

[[Animation dezibel]]

**So gehst du vor:** Trag den Pegel für 1, 2, 4, 10, 50 und 100 Kinder in die Tabelle ein. Um wie viel dB steigt er bei doppelt so vielen? Bei zehnmal so vielen?

[[Klick]]

Die **Schallintensität** I (Leistung pro Quadratmeter) addiert sich: 10 Kinder, 10-fache Intensität. Das Ohr empfindet das aber nicht als zehnmal so laut, sondern nur als **einen Schritt lauter** (Weber-Fechner-Gesetz). Darum rechnet man mit dem Logarithmus.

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

**Maturafrage (Hörfläche):** Wie laut wir einen Ton empfinden, hängt auch von der Frequenz ab. Am empfindlichsten ist das Ohr bei **2000 bis 5000 Hz** (Sprache, Babygeschrei); sehr tiefe und sehr hohe Töne brauchen viel mehr Pegel, um gleich laut zu wirken. Die Aussage „Es ist egal, wie hoch der Ton ist, nur die Lautstärke tut weh“ stimmt daher nicht ganz: Bei 3000 Hz tut ein Ton früher weh als bei 50 Hz.""")

A('Übung 1: Schall und Lautstärke', ['ph1-sc-biene-mc', 'ph1-sc-pegel-tab', 'ph1-sc-klang-zuord'])

T('Messstation: das Rettungsauto', """**Ein Rettungsauto fährt mit Sirene an dir vorbei.** Zuerst klingt sie höher, im Moment des Vorbeifahrens kippt der Ton nach unten. Warum?

[[Animation doppler]]

**So gehst du vor:** Lass das Auto stehen (v = 0): Die Wellenberge sind überall gleich weit auseinander. Dann 20 m/s: Vergleiche die Abstände vor und hinter dem Auto, und die Frequenzen, die Mia und Tom hören. Zum Schluss: Schieb v über 340 m/s.

[[Klick]]

Die Sirene sendet in gleichen Zeitabständen Wellenberge aus. Fährt das Auto, sendet es jeden neuen Berg ein Stück weiter vorne aus: **Vorne liegen die Berge dichter** (kürzere Wellenlänge, höherer Ton), hinten weiter auseinander (tieferer Ton).

> **Doppler-Effekt:** Nähern sich Quelle und Beobachter einander, hört man einen höheren Ton, entfernen sie sich, einen tieferen.
> ~ Quelle nähert sich:    f = f₀ · c / (c − v)
> ~ Quelle entfernt sich:    f = f₀ · c / (c + v)

**Beispiel:** 72 km/h = 20 m/s, Sirene 600 Hz. Zufahrt: 600 · 340 : 320 = **637,5 Hz**. Wegfahrt: 600 · 340 : 360 = **566,7 Hz**. Der Ton springt um rund 70 Hz nach unten.

**Schallmauer:** Ist das Flugzeug so schnell wie der Schall, türmen sich alle Wellenberge vor ihm auf. Bei Überschall bleibt ein Kegel zurück, der als **Überschallknall** über den Boden fegt.

**Doppler bei Licht** (Maturafrage): Entfernt sich eine Lichtquelle, werden die Wellen länger, die Spektrallinien rücken zum Roten (**Rotverschiebung**).

[[Bild ph-rotverschiebung]]

Fast alle Galaxien zeigen Rotverschiebung, und zwar umso stärker, je weiter sie weg sind: Das Universum **dehnt sich aus** (Hubble 1929). Weitere Anwendungen: Radarpistole der Polizei, Ultraschall-Messung des Blutflusses, Wetterradar.""")

A('Übung 2: Doppler-Effekt', ['wl-doppler', 'ph1-sc-rettung-tab', 'ph1-sc-rot-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Schall | Longitudinalwelle, 340 m/s in Luft, kein Schall im Vakuum |
> | Tonhöhe, Lautstärke | Frequenz, Amplitude; Ton / Klang (Obertöne) / Geräusch |
> | Schallpegel | L = 10 lg(I/I₀) dB; ×10 = +10 dB, ×2 = +3 dB; ab 85 dB Gehörschutz |
> | Hörfläche | Ohr am empfindlichsten bei 2 bis 5 kHz |
> | Doppler | Zufahrt höher f₀·c/(c − v), Wegfahrt tiefer f₀·c/(c + v) |
> | Rotverschiebung | Galaxien entfernen sich, Universum dehnt sich aus |

**Rückblick:** 50 Kinder: Was hast du geschätzt? Um wie viel dB wird es lauter, wenn sich die Zahl der Kinder verdoppelt?""")

A('Selbsttest', ['ph1-sc-st-echo', 'ph1-sc-st-luecke', 'ph1-sc-st-stellung-mc'])

PF('schall', 'Schall und Doppler-Effekt',
   'Biene oder Hummel: Schall als Longitudinalwelle, Ton, Klang und Geräusch, Schallpegel in dB an der Messstation, Hörfläche, Doppler-Effekt beim Rettungsauto, Rotverschiebung.',
   'Wellen')
PK('schall', 'Schall und Doppler-Effekt', ['wl-weltall', 'ph1-pk-sc-gewitter', 'ph1-pk-sc-db-tab', 'ph1-pk-sc-doppler', 'ph1-pk-sc-zuord', 'ph1-pk-sc-luecke', 'ph1-pk-sc-stellung-mc'], 'Wellen')

PFADE, PAKETE = B.PFADE, B.PAKETE
