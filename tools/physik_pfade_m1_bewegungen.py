"""Physik Modul 1, Themengebiet Bewegungen: Lernpfade „Grundlagen: Größen, Einheiten und Vektoren“ (Vorspann), „Gleichförmig und beschleunigt“ und „Freier Fall und Würfe“ (30.12.2026).
Bewegungslehre, Kontext Sport und Straßenverkehr. Aufgaben: tools/physik_m1.js (ph1-bw-*, ph1-fa-*)."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# VORSPANN: Grundlagen (Johannes 30.12., 08:45: Einheiten, Skalar/Vektor, Bezugssystem gehören in ein eigenes Kapitel vor Lernpfad 1)
# =====================================================================================================================
T('Physik misst: Größen und Einheiten', """**„Das Auto fährt 80.“ Ist das eine physikalische Angabe?** Was glaubst du: Was fehlt da?

[[Klick]]

Die **Einheit**. Ohne sie weiß niemand, was gemeint ist:

| 80 … | … ist ungefähr so schnell wie |
| 80 km/h | [[+]] ein Auto auf der Landstraße |
| 80 m/s | [[+]] ein Rennwagen in der Formel 1 |

[[Klick]]

> **Physikalische Größe = Zahlenwert · Einheit**
> [[Skizze ph-mb-groesse]]

[[Klick]]

Sieben **Basiseinheiten** reichen für die ganze Physik. Die wichtigsten für uns:

| Größe | Formelzeichen | Basiseinheit |
| Länge, Weg | l, s | [[+]] Meter (m) |
| Zeit | t | [[+]] Sekunde (s) |
| Masse | m | [[+]] Kilogramm (kg) |
| Stromstärke | I | [[+]] Ampere (A) |
| Temperatur | T | [[+]] Kelvin (K) |

[[Klick]]

**Kurz geschrieben:** Eckige Klammern heißen „Einheit von“.

~ [t] = 1 s

Gelesen: „Die Einheit von t ist eine Sekunde.“

[[Klick]]

**Was ist [m]: ein Meter oder ein Kilogramm?** Was glaubst du?

[[Klick]]

~ [m] = 1 kg

In der Klammer steht immer das **Formelzeichen**, hier die Masse m. Der Meter gehört zum Weg: [s] = 1 m.

[[Klick]]

> **[t] = 1 s** heißt: Die Einheit von t ist eine Sekunde.
> In den Klammern steht das Formelzeichen, nie die Einheit.

[[Klick]]

Alle anderen Einheiten sind aus den Basiseinheiten zusammengesetzt. Geschwindigkeit ist Weg durch Zeit:

~ [v] = [[1 m | 1 s]] [[+]] = 1 m/s""")

T('Temperatur: Grad Celsius und Kelvin', """**Heißer geht immer. Geht es auch immer kälter?** Was glaubst du?

[[Klick]]

Nein. Temperatur heißt: So stark bewegen sich die Teilchen. Je kälter, desto ruhiger werden sie. Irgendwann geht es nicht mehr ruhiger.

**Stehen sie dann ganz still?** Fast. Laut Quantenphysik bleibt auch am kältesten Punkt eine winzige Restbewegung. Mehr dazu später in der Quantenphysik.

[[Klick]]

[[Bild ph-temperatur]]

**Grad Celsius** ist mit Wasser festgelegt: Bei 0 °C schmilzt Eis, bei 100 °C siedet Wasser. Dazwischen liegen 100 gleiche Teile.

**Kelvin** beginnt beim absoluten Nullpunkt. Die Schritte sind gleich groß wie bei Grad Celsius.

| | in °C | in K |
| absoluter Nullpunkt | −273 | [[+]] 0 |
| Eis schmilzt | 0 | [[+]] 273 |
| Wasser siedet | 100 | [[+]] 373 |

[[Klick]]

**Im Klassenzimmer hat es 20 °C. Wie viel Kelvin sind das?**

~ T = 20 + 273 [[+]] = 293 K

**Und wenn es um 5 °C wärmer wird?** Dann sind es auch 5 K mehr:

~ T = 293 + 5 [[+]] = 298 K

[[Klick]]

> **Absoluter Nullpunkt:** die tiefste mögliche Temperatur, 0 K = −273 °C (genau −273,15 °C).
> **Umrechnen:** von °C auf K plus 273, von K auf °C minus 273.""")

T('Vorsilben und Umrechnen', """**Ein Kraftwerk leistet 1 000 000 000 Watt, ein Haar ist 0,000 1 m dick.** Wer will so viele Nullen schreiben? Dafür gibt es **Vorsilben**:

| Vorsilbe | Faktor | Beispiel |
| G (Giga) | 10⁹ | [[+]] 1 GW = 1 000 000 000 W |
| M (Mega) | 10⁶ | [[+]] 1 MW = 1 000 000 W |
| k (Kilo) | 10³ | [[+]] 1 km = 1000 m |
| m (Milli) | 10⁻³ | [[+]] 1000 mm = 1 m |
| µ (Mikro) | 10⁻⁶ | [[+]] 1000 µm = 1 mm |
| n (Nano) | 10⁻⁹ | [[+]] 1000 nm = 1 µm |

[[Klick]]

**Umrechnen** heißt: die Vorsilbe durch ihren Faktor ersetzen.

**2,5 km in m:**

~ s = 2,5 ⟦k⟧m [[+]] = 2,5 · ⟦1000⟧ m [[+]] = 2500 m

**350 g in kg:**

~ m = 350 g [[+]] = [[350 | 1000]] kg [[+]] = 0,35 kg

[[Klick]]

Bei der **Zeit** geht es nicht mit 1000, sondern mit 60. **3 Stunden in Sekunden:**

~ 1 h = 60 · 60 s [[+]] = 3600 s
~ t = 3 · 3600 s [[+]] = 10 800 s""")

T('Von m/s zu km/h', """**Tom geht 1 m in jeder Sekunde. Wie weit kommt er in einer Stunde?** Schätze zuerst, dann lass ihn losgehen.

[[Animation kmh]]

[[Klick]]

Eine Minute hat 60 Sekunden, eine Stunde hat 60 Minuten. Also zweimal mal 60:

| Zeit | Weg bei 1 m/s |
| 1 s | [[+]] 1 m |
| 1 min | [[+]] 60 · 1 m = 60 m |
| 1 h | [[+]] 60 · 60 m = 3600 m |

[[Klick]]

In einer Stunde schafft er 3600 m, das sind 3,6 km. Also:

~ 1 m/s = 3,6 km/h

[[Klick]]

> **1 m/s = 3,6 km/h**
> [[Skizze ph-mb-kmh]]
> **Kontrolle:** Die Zahl bei km/h ist immer die größere.

[[Klick]]

**10 m/s in km/h:** mal 3,6

~ v = 10 · 3,6 [[+]] = 36 km/h

[[Klick]]

**72 km/h in m/s:** durch 3,6

~ v = 72 : 3,6 [[+]] = 20 m/s

[[Klick]]

**Diese Paare begegnen dir oft.** Rechne im Kopf:

| | in m/s | umrechnen | in km/h |
| Rad | 5 | [[Skizze ph-pf-mal]] | [[+]] 18 |
| Auto in der Siedlung | 10 | [[Skizze ph-pf-mal]] | [[+]] 36 |
| Auto auf der Landstraße | [[+]] 20 | [[Skizze ph-pf-durch]] | 72 |
| Auto auf der Autobahn | [[+]] 30 | [[Skizze ph-pf-durch]] | 108 |""")

A('Übung 1: Einheiten umrechnen', ['g-vorsilben', 'ph1-gl-kmh-linie-tab', 'ph1-gl-kmh-mc'])

T('Wie genau ist eine Messung?', """**Tom läuft 20 m, fünf Freunde stoppen gleichzeitig mit der Handstoppuhr. Zeigen alle Uhren dieselbe Zeit?**

[[Animation stopper]]

| | Was glaubst du? |
| A | Ja, es ist ja derselbe Lauf. |
| B | Nein, und vier der fünf haben falsch gestoppt. |
| C | Nein, das ist bei jeder Messung so. |

[[Klick]]

**C.** Niemand drückt genau im richtigen Moment. Verlässlicher als eine einzelne Uhr ist der **Mittelwert**:

| | Mia | Ali | Eva | Jan | Lea |
| t in s | [[+]] 3,4 | [[+]] 3,2 | [[+]] 3,5 | [[+]] 3,3 | [[+]] 3,6 |

[[Klick]]

~ Summe = (3,4 + 3,2 + 3,5 + 3,3 + 3,6) s [[+]] = 17,0 s
~ Mittelwert = [[Summe | Anzahl]] [[+]] = [[17,0 s | 5]] [[+]] = 3,4 s

[[Klick]]

**Und beim Lineal? Wie lang ist dieser Bleistift?**

[[Bild ph-ablesen]]

| | Ablesung |
| ganze cm | [[+]] 7 cm |
| mm-Striche davor | [[+]] 3, also 7,3 cm |
| dazwischen geschätzt | [[+]] eine halbe Teilung, 0,05 cm |
| Ergebnis | [[+]] **7,35 cm** |

[[Klick]]

> **Jede Messung hat eine Unsicherheit.**
> **Skala:** auf eine halbe Teilung genau schätzen, nicht mehr Stellen anschreiben.
> **Mehrmals messen** und den Mittelwert nehmen.

[[Klick]]

> **Mini-Experiment, Reaktionszeit:** Dein Nachbar hält ein Lineal senkrecht, du hältst Daumen und Zeigefinger offen bei der Null. Es fällt ohne Vorwarnung, du greifst zu. Fünfmal messen, Mittelwert bilden. Wer im Kurs ist am schnellsten?
> | gefallen um | 5 cm | 11 cm | 20 cm |
> | Reaktionszeit | 0,10 s | 0,15 s | 0,20 s |
> Warum das so ist, zeigt der [[Lernpfad: Freier Fall und Würfe]].""")

T('Skalar und Vektor', """**Ein Riesenrad dreht sich ganz gleichmäßig, jede Gondel ist mit 2,7 km/h unterwegs. Bleibt die Geschwindigkeit von Toms Gondel gleich?** Entscheide dich zuerst allein, dann besprich es mit deinem Nachbarn.

[[Animation gondelfahrt]]

[[Klick]]

| | links | oben | rechts | unten |
| Tempo | [[+]] 2,7 km/h | [[+]] 2,7 km/h | [[+]] 2,7 km/h | [[+]] 2,7 km/h |
| Richtung | [[+]] ↑ | [[+]] → | [[+]] ↓ | [[+]] ← |

[[Klick]]

Nein! Das **Tempo** bleibt gleich, aber die **Richtung** ändert sich dauernd. Zur Geschwindigkeit gehört beides.

[[Klick]]

> **Vektor:** Größe mit Betrag **und Richtung**, gezeichnet als Pfeil.
> [[Skizze ph-vektor]]
> **Skalar:** Größe ohne Richtung, nur Zahl mit Einheit.

[[Klick]]

| | Skalar oder Vektor? |
| Masse 70 kg | [[+]] Skalar |
| Geschwindigkeit 20 m/s nach Norden | [[+]] Vektor |
| Zeit 12 s | [[+]] Skalar |
| Kraft 500 N nach oben | [[+]] Vektor |

[[Klick]]

Ein Vektor ändert sich, wenn sich sein Betrag **oder** seine Richtung ändert. In der Physik heißt jede Änderung der Geschwindigkeit **Beschleunigung**. Toms Gondel wird also dauernd beschleunigt, obwohl sie nie schneller wird. Mehr dazu im [[Lernpfad: Kreisbewegung und Drehimpuls]].""")

T('Vektoren addieren: im Boot über den Fluss', """**Tom rudert mit 3 m/s genau auf den Steg am anderen Ufer zu. Der Fluss strömt mit 4 m/s. Wo kommt er an?**

[[Animation bootfluss]]

[[Klick]]

**Wie schnell ist das Boot gegenüber dem Ufer?** 3 + 4 = 7 stimmt nicht, denn die beiden Pfeile zeigen in verschiedene Richtungen. Man hängt sie aneinander:

[[Bild ph-boot]]

~ v² = 3² + 4² [[+]] = 9 + 16 [[+]] = 25
~ v = √25 [[+]] = 5 m/s

[[Klick]]

> **Vektoren addieren:** Pfeile aneinanderhängen. Der Summenpfeil geht vom Anfang des ersten zur Spitze des letzten.
> Stehen sie im rechten Winkel aufeinander, hilft der Satz des Pythagoras.

[[Klick]]

**Und wie weit neben dem Steg landet Tom?** Der Fluss ist 60 m breit. Quer schafft das Boot 3 m in jeder Sekunde, der Fluss trägt es 4 m in jeder Sekunde mit:

~ Zeit für die Überfahrt: t = 60 : 3 [[+]] = 20 s
~ Weg mit dem Fluss: s = 4 · 20 [[+]] = 80 m""")

T('Bezugssystem und Massenpunkt', """**Mia sitzt im Zug, vor ihr steht ein Kaffeebecher. Bewegt sich der Becher?** Schau zuerst mit Tom vom Bahnsteig, dann mit Mia aus dem Zug.

[[Animation zugblick]]

[[Klick]]

| | Becher | Tom |
| Tom schaut vom Bahnsteig | [[+]] 100 km/h | [[+]] ruht |
| Mia schaut aus dem Zug | [[+]] ruht | [[+]] 100 km/h nach hinten |

[[Klick]]

Beide haben recht. Es kommt darauf an, **worauf man die Bewegung bezieht**.

> **Bezugssystem:** Ruhe und Bewegung gibt es nur gegenüber einem gewählten Bezugssystem. Meist wählen wir den Boden.

[[Klick]]

**Stellung nehmen:** „Die Sonne geht im Osten auf und wandert über den Himmel.“ Ist dieser Satz falsch?

[[Klick]]

Nein. Vom Erdboden aus gesehen wandert die Sonne über den Himmel, von der Sonne aus gesehen dreht sich die Erde. Für die Planetenbahnen ist die zweite Beschreibung viel einfacher (siehe [[Lernpfad: Weltbilder und Kepler]]).

[[Klick]]

**Noch eine Vereinfachung:** Oft reicht es zu wissen, **wo** ein Körper ist. Dann behandeln wir ihn wie einen Punkt.

[[Bild ph-massenpunkt]]

> **Modell Massenpunkt:** Die ganze Masse denken wir uns in einem Punkt. Das passt, wenn nur der Ort zählt, nicht wenn sich der Körper dreht oder verformt.""")

A('Übung 2: Vektoren und Bezugssysteme', ['ph1-gl-boot-tab', 'ph1-gl-bezug-mc', 'ph1-gl-massenpunkt-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Größe | Zahlenwert · Einheit, zum Beispiel m = 70 kg |
> | Basiseinheiten | m, s, kg, A, K; alle anderen daraus zusammengesetzt |
> | Eckige Klammern | „Einheit von“: [t] = 1 s, [m] = 1 kg |
> | Temperatur | 0 K = −273 °C ist der absolute Nullpunkt; von °C auf K plus 273 |
> | Vorsilben | G 10⁹, M 10⁶, k 10³, m 10⁻³, µ 10⁻⁶, n 10⁻⁹ |
> | Tempo umrechnen | 1 m/s = 3,6 km/h: auf km/h mal 3,6, auf m/s durch 3,6 |
> | Messen | halbe Teilung schätzen; mehrmals messen, Mittelwert nehmen |
> | Skalar | nur Zahl mit Einheit (Masse, Zeit) |
> | Vektor | Betrag und Richtung, ein Pfeil (Geschwindigkeit, Kraft) |
> | Bezugssystem | Ruhe und Bewegung sind relativ, meist zum Boden |
> | Massenpunkt | Modell: ganze Masse in einem Punkt, nur der Ort zählt |

**Rückblick:** Am Anfang hast du überlegt, ob „Das Auto fährt 80“ eine physikalische Angabe ist und ob die Geschwindigkeit der Gondel gleich bleibt. Was hast du vorher geglaubt, was weißt du jetzt? Schreib zwei Sätze ins Heft.

**Weiter geht es** mit der ersten richtigen Bewegung: [[Lernpfad: Gleichförmig und beschleunigt]].""")

A('Selbsttest', ['ph1-gl-st-einheit-luecke', 'ph1-gl-st-kurve-mc', 'g-runden'])

PF('grundlagen', 'Grundlagen: Größen, Einheiten und Vektoren',
   'Vorspann: Größen und Einheiten, Vorsilben, von m/s zu km/h, wie genau eine Messung ist, Skalar und Vektor, Bezugssystem und Massenpunkt. Etwa 45 Minuten.', 'Bewegungen')

PK('grundlagen', 'Grundlagen: Größen, Einheiten und Vektoren', ['ph1-pk-gl-einheiten-zuord', 'ph1-pk-gl-vorsilben-luecke', 'ph1-gl-umrechnen-tab', 'ph1-gl-kmh-tab', 'ph1-pk-gl-kelvin-tab', 'ph1-gl-messen-mc', 'ph1-gl-mittelwert-tab', 'ph1-gl-skalar-zuord', 'ph1-pk-gl-messung-mc'], 'Bewegungen')

# =====================================================================================================================
# BEWEGUNGEN 1: Gleichförmig und beschleunigt (Bezugssysteme, Skalar/Vektor, Massenpunkt, Translation, Diagramme)
# Kontext Sport (neuer Lehrplan 7. Klasse „Mechanik im Kontext Sport“): 100-m-Lauf, dazu Auto und Straßenverkehr.
# =====================================================================================================================
T('Wie schnell ist ein Sprinter?', """**Usain Bolt lief 2009 in Berlin die 100 m in 9,58 s, Weltrekord bis heute.** Wie schnell war er?

[[Klick]]

Dafür brauchen wir den zurückgelegten Weg **Δs** und die Zeit **Δt**. Das Zeichen Δ („Delta“) steht für eine Differenz.

~ Weg: Δs = 100 m
~ Zeit: Δt = 9,58 s
~ Geschwindigkeit: v = [[Δs | Δt]] = [[100 m | 9,58 s]] ≈ 10,4 m/s
~ in km/h: v = 10,4 · 3,6 ≈ 37,4 km/h

Das ist seine **mittlere Geschwindigkeit**: In jeder Sekunde kam er im Schnitt 10,4 m weiter. (Warum mal 3,6? Siehe [[Lernpfad: Grundlagen: Größen, Einheiten und Vektoren]].)

[[Klick]]

> **Mittlere Geschwindigkeit:** zurückgelegter Weg durch die dafür gebrauchte Zeit.
> ~ v = [[Δs | Δt]]
> | Zeichen | Bedeutung | Einheit |
> | v | Geschwindigkeit | [v] = 1 m/s |
> | Δs | gelaufener Weg | [Δs] = 1 m |
> | Δt | Zeit dafür | [Δt] = 1 s |""")

T('War Bolt immer gleich schnell?', """**Im Durchschnitt lief Bolt 10,4 m/s. War er am Start, in der Mitte und am Ende gleich schnell?** Entscheide dich zuerst allein, dann besprich es mit deinem Nachbarn.

[[Animation sprint]]

[[Klick]]

**Wo ist Bolt alle 2 Sekunden?** (auf Meter gerundet)

| Zeit t in s | 0 | 2 | 4 | 6 | 8 |
| Weg s in m | 0 | [[+]] 11 | [[+]] 33 | [[+]] 56 | [[+]] 81 |

[[Klick]]

**Wie schnell war er zwischen 2 s und 4 s?**

[[Bild ph-bolt-dreieck]]

~ Δs = 33 m − 11 m = 22 m
~ Δt = 4 s − 2 s = 2 s
~ v = [[Δs | Δt]] = [[22 m | 2 s]] = 11 m/s

[[Klick]]

**Und davor und danach?** Δt ist immer 2 s.

| Zeit in s | 0–2 | 2–4 | 4–6 | 6–8 |
| Δs in m | [[+]] 11 | 22 | [[+]] 23 | [[+]] 25 |
| v in m/s | [[+]] 5,5 | 11 | [[+]] 11,5 | [[+]] 12,5 |

[[Klick]]

Bolt war also nicht immer gleich schnell. In gleichen Zeiten kommt er immer weiter: Er **beschleunigt**, am Start am stärksten. Erst kurz vor dem Ziel wird er wieder ein wenig langsamer.

> **Mittlere Geschwindigkeit:** Durchschnitt über eine ganze Strecke.
> **Momentangeschwindigkeit:** Geschwindigkeit in einem bestimmten Zeitpunkt, so wie auf dem Tacho oder am Sportradar.""")

T('Gleichförmig: immer gleich schnell', """**Mia fährt mit dem E-Scooter, 5 m in jeder Sekunde.** Wie wird das Weg-Zeit-Diagramm ihrer Fahrt aussehen? Skizziere es zuerst ins Heft, dann lass Mia losfahren.

[[Animation gleichst]]

[[Klick]]

In gleichen Zeiten legt Mia gleiche Wege zurück. So eine Bewegung heißt **gleichförmig**. Im Diagramm entsteht eine **Gerade**.

[[Klick]]

**Was sagt die Steigung dieser Geraden?** Wir lesen zwei Punkte ab:

[[Bild ph-st-dreieck]]

| Zeit t | 5 s | 8 s |
| Weg s | [[+]] 25 m | [[+]] 40 m |

~ Δs = 40 m − 25 m = 15 m
~ Δt = 8 s − 5 s = 3 s
~ Steigung = [[Δs | Δt]] = [[15 m | 3 s]] = 5 m/s

[[Klick]]

Das ist genau Mias Geschwindigkeit.

> **Im Weg-Zeit-Diagramm ist die Steigung die Geschwindigkeit.**
> ~ v = [[Δs | Δt]]
> **In Worten:** Doppelte Steigung: doppelte Geschwindigkeit.""")

T('Was zeigt Mias Tacho?', """**Mia fährt noch einmal, immer mit 5 m/s.** Wie sieht jetzt das Geschwindigkeit-Zeit-Diagramm aus? Achte auf die Fläche unter der blauen Linie.

[[Animation gleichvt]]

[[Klick]]

**Wie groß ist diese Fläche?** Sie ist ein Rechteck.

[[Bild ph-fl-rechteck]]

~ t = 10 s
~ v = 5 m/s
~ Fläche: s = v · t
~ s = 5 · 10 = 50 m

[[Klick]]

So weit ist Mia in 10 s gefahren: Die Fläche unter der Linie ist der **Weg**.

[[Klick]]

> **Gleichförmige Bewegung (gleichförmige Translation):** Die Geschwindigkeit bleibt nach Betrag und Richtung gleich.
> ~ s = v · t
> | Weg-Zeit-Diagramm | Geschwindigkeit-Zeit-Diagramm |
> | [[Skizze ph-mb-st1]] | [[Skizze ph-mb-vt1]] |
> | Gerade, **Steigung = Geschwindigkeit** | waagrechte Linie, **Fläche = Weg** |
> **In Worten:** Doppelte Zeit oder doppelte Geschwindigkeit: doppelter Weg.""")

A('Übung 1: Geschwindigkeit', ['ph1-bw-botin-tab', 'g-kmh'])

T('Ist das Diagramm realistisch?', """**Schau dir das Diagramm der Radbotin noch einmal an. Kann Mia wirklich so fahren?** Nimm Stellung: Was passiert genau bei t = 10 s und bei t = 20 s?

[[Klick]]

[[Bild ph-knick]]

**Mögliche Antwort:** Nein. An den Knicken springt ihre Geschwindigkeit:

| Knick | kurz davor | kurz danach |
| t = 10 s | [[+]] 8 m/s | [[+]] 0 m/s |
| t = 20 s | [[+]] 0 m/s | [[+]] 6 m/s |

Mia müsste **unendlich stark bremsen** und danach **unendlich stark beschleunigen**. Das schafft niemand.

In Wirklichkeit dauern Bremsen und Anfahren ein paar Sekunden. Die Linie hat dort eine Rundung statt eines Knicks.

[[Klick]]

**Warum zeichnen wir es trotzdem so?** Weil man damit einfach rechnen kann. Bei einer längeren Fahrt machen die paar Sekunden kaum etwas aus.

> **Vereinfachen gehört zur Physik:** Wir lassen Unwichtiges weg, damit wir rechnen können. So ein vereinfachtes Bild heißt **Modell**. Man muss aber wissen, was man weggelassen hat.""")

T('Beschleunigen: Tom fährt an', """**Tom steht an der Ampel, sie wird grün.** Schau zuerst nur auf die Straße: Wie viele Meter schafft er in der 1. Sekunde, wie viele in der 2., in der 3.?

[[Animation anfahrtv]]

[[Klick]]

| Sekunde | 1. | 2. | 3. | 4. |
| Weg in dieser Sekunde | [[+]] 1 m | [[+]] 3 m | [[+]] 5 m | [[+]] 7 m |

[[Klick]]

Tom wird also immer schneller.

[[Klick]]

**Wie stark ändert sich seine Geschwindigkeit?** Wir lesen im Diagramm zwei Punkte ab:

[[Bild ph-vt-dreieck]]

| Zeit t | 2 s | 5 s |
| Geschwindigkeit v | [[+]] 4 m/s | [[+]] 10 m/s |

~ Δv = 10 m/s − 4 m/s = 6 m/s
~ Δt = 5 s − 2 s = 3 s
~ a = [[Δv | Δt]] = [[6 m/s | 3 s]] = 2 m/s²

[[Klick]]

In jeder Sekunde wird Tom um 2 m/s schneller. Das ist seine **Beschleunigung a**.

[[Klick]]

> **Beschleunigung:** Änderung der Geschwindigkeit pro Zeit.
> ~ a = [[Δv | Δt]]
> | Zeichen | Bedeutung | Einheit |
> | a | Beschleunigung | [a] = 1 m/s pro s = 1 m/s² |
> | Δv | Änderung von v | [Δv] = 1 m/s |
> | Δt | Zeit dafür | [Δt] = 1 s |
> Beim Bremsen ist Δv negativ (Verzögerung).
> **In Worten:** Gleiche Änderung von v in der halben Zeit: doppelte Beschleunigung.""")

T('Wie weit kommt Tom?', """**Tom fährt aus dem Stand an, a = 2 m/s². Wie weit kommt er in 6 s?** Der Weg ist wieder die Fläche unter der blauen Linie. Welche Form hat sie jetzt?

[[Klick]]

Zuerst die Geschwindigkeit nach 6 s:

~ v = a · t
~ v = 2 · 6 = 12 m/s

[[Klick]]

[[Bild ph-fl-dreieck]]

Die Fläche ist jetzt ein **Dreieck**, genau das halbe Rechteck:

~ t = 6 s
~ v = 12 m/s
~ Fläche: s = [[t · v | 2]]
~ s = [[6 · 12 | 2]] = 36 m

[[Klick]]

**Das geht auch allgemein.** Für v setzen wir a · t ein:

[[Bild ph-fl-dreieck-a]]

~ s = [[t · ⟦v⟧ | 2]] [[+]] = [[t · ⟦a · t⟧ | 2]] [[+]] = [[a · t² | 2]]

[[Klick]]

**Und das Weg-Zeit-Diagramm?** Wird es wieder eine Gerade? Was glaubst du?

[[Animation anfahrts]]

[[Klick]]

**Und die Beschleunigung?** Sie ist die ganze Zeit gleich groß. Das Beschleunigung-Zeit-Diagramm (kurz a-t-Diagramm) zeigt eine waagrechte Linie:

[[Bild ph-at]]

[[Klick]]

> **Gleichmäßig beschleunigte Bewegung aus dem Stand** (a bleibt gleich):
> ~ v = a · t
> ~ s = [[a · t² | 2]]
> Die zweite Formel heißt **Weg-Zeit-Gesetz**. Wir nennen sie auch **Galileo-Formel**: Galileo Galilei entdeckte sie um 1600 mit Kugeln, die eine schiefe Rinne hinunterrollen.
> | Weg-Zeit-Diagramm | Geschwindigkeit-Zeit-Diagramm |
> | [[Skizze ph-mb-st2]] | [[Skizze ph-mb-vt2]] |
> | **Parabel** | steigende Gerade, **Steigung = a, Fläche = Weg** |
> **In Worten:** Doppelte Zeit: doppelte Geschwindigkeit, aber vierfacher Weg.""")

A('Übung 2: Diagramme lesen', ['ph1-bw-ampel-tab', 'b-st-klick'])

T('Bremsen: Warum Tempo so viel ausmacht', """**Landstraße, 90 km/h. Plötzlich steht 50 m vor dir ein Reh. Geht sich das aus?** Entscheide dich, dann schau zu.

[[Animation bremsen]]

[[Klick]]

Zuerst vergeht rund eine Sekunde, bis der Fuß auf der Bremse ist. In dieser Zeit fährt das Auto ungebremst weiter, das ist der **Reaktionsweg**. Erst dann beginnt der **Bremsweg**.

[[Klick]]

**Wie lang ist der Bremsweg?** Er ist wieder die Fläche unter der blauen Linie, ein Dreieck:

[[Bild ph-fl-brems]]

Die Bremszeit t kennen wir noch nicht:

~ v = a · t | : a
~ t = [[v | a]]

[[Klick]]

Das setzen wir für t ein:

~ s = [[v | 2]] · ⟦t⟧ [[+]] = [[v | 2]] · ⟦[[v | a]]⟧ [[+]] = [[v² | 2 · a]]

[[Klick]]

> **Zeitfreie Gleichung und Bremsweg:**
> [[Skizze ph-mb-brems]]
> ~ v² = 2 · a · s
> ~ s = [[v² | 2 · a]]
> Der Bremsweg wächst mit dem **Quadrat** der Geschwindigkeit: doppeltes Tempo, vierfacher Bremsweg.
> **Anhalteweg = Reaktionsweg + Bremsweg**""""")

T('Geht es sich mit dem Reh aus?', """**Bleibt Tom vor dem Reh stehen?** Berechne seinen Anhalteweg.

[[Bild ph-reh]]

| Gegeben | Wert |
| Tempo | [[+]] 90 km/h |
| Abstand zum Reh | [[+]] 50 m |
| Reaktionszeit | [[+]] 1 s |
| Bremsverzögerung (trockener Asphalt) | [[+]] a = 10 m/s² |

[[Klick]]

~ Tempo: v = 90 : 3,6 = 25 m/s
~ Reaktionsweg: s₁ = v · t = 25 · 1 = 25 m
~ Bremsweg: s₂ = [[v² | 2 · a]] = [[25² | 2 · 10]] = [[625 | 20]] ≈ 31 m
~ Anhalteweg: s₁ + s₂ = 25 + 31 = 56 m

Das sind um 6 m zu viel.

[[Klick]]

**Und mit 72 km/h, also 20 m/s?** Rechne genauso:

|  | 90 km/h | 72 km/h |
| Reaktionsweg | 25 m | [[+]] 20 m |
| Bremsweg | 31 m | [[+]] 20 m |
| Anhalteweg | 56 m | [[+]] 40 m |

Das Reh lebt.

[[Klick]]

**Stellung nehmen:** In vielen Städten gilt in Wohngebieten Tempo 30 statt 50. Eine Autofahrerin sagt: „Das bringt fast nichts, 20 km/h weniger.“ Nimm aus physikalischer Sicht Stellung. Nenne zwei Argumente.

[[Klick]]

**Mögliche Antwort:** Nach wie vielen Metern steht das Auto?

[[Bild ph-tempo30]]

**1. Argument:** Der Bremsweg wächst mit dem Quadrat der Geschwindigkeit. Mit Tempo 30 ist er nicht einmal halb so lang.

[[Klick]]

**2. Argument:** Läuft 15 m vor dem Auto ein Kind auf die Straße, steht das Auto mit Tempo 30 rechtzeitig. Mit Tempo 50 hat es da gerade erst zu bremsen begonnen.""")

A('Übung 3: Bremsen im Diagramm', ['ph1-bw-anhalte-tab', 'ph1-bw-nass-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | gleichförmig | v bleibt gleich, s = v · t; s-t-Gerade, v-t waagrecht, Fläche = Weg |
> | beschleunigt | a = Δv/Δt in m/s², aus dem Stand v = a · t und s = a · t²/2 (Galileo-Formel); s-t-Parabel, a-t waagrecht |
> | zeitfrei | v² = 2 · a · s, Bremsweg wächst mit dem Quadrat der Geschwindigkeit |
> | Diagramme | Steigung der s-t-Linie = Geschwindigkeit, Steigung der v-t-Linie = Beschleunigung, Fläche unter der v-t-Linie = Weg |

**Rückblick:** Am Anfang hast du überlegt, ob ein Sprinter die ganze Zeit gleich schnell ist, und ob sich das Bremsen vor dem Reh ausgeht. Was hast du vorher geglaubt, was weißt du jetzt? Schreib zwei Sätze ins Heft.

**Zum Weiterdenken:** Warum braucht ein Auto zum Anfahren und zum Bremsen eine Kraft, zum Dahinrollen aber fast keine? Das klärt der [[Lernpfad: Newtons Gesetze]].""")

A('Selbsttest', ['ph1-bw-st-ueberholen', 'ph1-bw-st-diagramm', 'ph1-bw-st-tempo'])

PF('bewegung', 'Gleichförmig und beschleunigt',
   'Vom 100-m-Lauf zum Bremsweg: Geschwindigkeit, gleichförmige und beschleunigte Bewegung, s-t- und v-t-Diagramme, die während der Fahrt entstehen. Etwa 45 Minuten.', 'Bewegungen')

PK('bewegung', 'Gleichförmig und beschleunigt', ['ph1-bw-bolt-tab', 'ph1-pk-bw-radweg', 'ph1-pk-bw-mondlaser', 'ph1-pk-bw-luecke', 'b-vt-klick', 'ph1-pk-bw-beschl', 'ph1-pk-bw-weg', 'b-bremsweg', 'ph1-pk-bw-diagramm'], 'Bewegungen')

# =====================================================================================================================
# BEWEGUNGEN 2: Freier Fall und Würfe (freier Fall, Unabhängigkeitsprinzip, waagrechter und schiefer Wurf)
# =====================================================================================================================
T('Was fällt schneller?', """**Du lässt eine Stahlkugel und eine gleich große Holzkugel gleichzeitig aus 2 m Höhe fallen. Welche ist zuerst unten?** Entscheide dich zuerst allein, dann besprich es mit deinem Nachbarn.

[[Klick]]

Die meisten Menschen sagen: die schwere. Das dachte auch Aristoteles vor 2300 Jahren. Galilei zeigte um 1600, dass es nicht stimmt: Die Kugeln kommen gleichzeitig an.

[[Klick]]

**Und Hammer und Feder?** Das probierte 1971 der Astronaut David Scott auf dem Mond aus. Vergleiche mit der Erde:

[[Animation hammerfeder]]

[[Klick]]

| | Erde | Mond |
| Luft | [[+]] ja | [[+]] nein |
| Hammer und Feder | [[+]] Hammer zuerst unten | [[+]] gleichzeitig unten |

[[Klick]]

Die Feder fällt bei uns nur deshalb langsamer, weil die Luft sie bremst.

> **Freier Fall:** Fall ohne Luftwiderstand.
> **Im freien Fall sind alle Körper gleich schnell,** egal wie schwer sie sind.""")

T('Die Erdbeschleunigung g', """**Ein Stein fällt in eine tiefe Schlucht. Wie schnell ist er nach 1 s, nach 2 s, nach 3 s?** Was glaubst du?

[[Klick]]

Messungen zeigen: **In jeder Sekunde wird der Stein um rund 10 m/s schneller.**

| Zeit t | 0 s | 1 s | 2 s | 3 s |
| v gemessen | 0 m/s | [[+]] 9,81 m/s | [[+]] 19,62 m/s | [[+]] 29,43 m/s |
| v gerundet | 0 m/s | [[+]] 10 m/s | [[+]] 20 m/s | [[+]] 30 m/s |

[[Klick]]

[[Bild ph-fall-v]]

**Wie groß ist seine Beschleunigung?** Wir nehmen die gerundeten Werte bei 1 s und bei 3 s:

~ Δv = 30 m/s − 10 m/s = 20 m/s
~ Δt = 3 s − 1 s = 2 s
~ a = [[Δv | Δt]] ≈ [[20 m/s | 2 s]] = 10 m/s²

[[Klick]]

> **Erdbeschleunigung g:** Beschleunigung beim freien Fall auf der Erde.
> ~ g = 9,81 m/s² (bei uns in Österreich)
> Zum Kopfrechnen runden wir, der Fehler ist nur 2 %:
> ~ g ≈ 10 m/s²""")

T('Halbe Zeit, halber Weg?', """**Tom lässt von einer 20 m hohen Brücke eine Wasserbombe in den Fluss fallen. Nach 2 s klatscht sie auf. Wo ist sie nach 1 s?** Auf halber Höhe? Was glaubst du?

[[Animation fallen]]

[[Klick]]

| Zeit t | 0 s | 0,5 s | 1 s | 1,5 s | 2 s |
| Fallweg s | 0 m | [[+]] 1,25 m | [[+]] 5 m | [[+]] 11,25 m | [[+]] 20 m |
| v in m/s | 0 | [[+]] 5 | [[+]] 10 | [[+]] 15 | [[+]] 20 |

[[Klick]]

Nach der halben Zeit ist erst ein **Viertel** des Weges geschafft: 5 m von 20 m.

[[Klick]]

**Woher kommen diese Zahlen?** Der freie Fall ist eine gleichmäßig beschleunigte Bewegung aus dem Stand, so wie Toms Auto an der Ampel. Wir nehmen die Galileo-Formel (das Weg-Zeit-Gesetz) und setzen a = g ein:

~ s = [[⟦a⟧ · t² | 2]] [[+]] = [[⟦g⟧ · t² | 2]] [[+]] ≈ [[10 · t² | 2]] = 5 · t²

[[Klick]]

**Wir prüfen es für t = 2 s:**

~ v = g · t ≈ 10 · 2 = 20 m/s
~ s ≈ 5 · t² = 5 · 2² = 20 m

[[Klick]]

> **Freier Fall aus der Ruhe:**
> [[Skizze ph-mb-fall]]
> ~ v = g · t
> ~ s = [[g · t² | 2]]
> Doppelte Zeit, vierfacher Fallweg.""")

T('Und auf dem Mond?', """**Auf dem Mond fällt ein Stein in der 1. Sekunde nur 0,8 m. Wie weit ist er nach 2 s gefallen?** Schätze ohne Formel.

[[Klick]]

Doppelte Zeit, vierfacher Fallweg. Das gilt auch auf dem Mond:

| Zeit t | 1 s | 2 s |
| Fallweg auf dem Mond | 0,8 m | [[+]] 4 · 0,8 m = 3,2 m |
| Fallweg auf der Erde | 5 m | [[+]] 4 · 5 m = 20 m |""")

T('Mit Luftwiderstand: der Fallschirmsprung', """**Tom springt mit dem Fallschirm aus dem Flugzeug. Wird er bis zum Öffnen des Schirms immer schneller?** Was glaubst du? Achte auf den roten Pfeil.

[[Animation fallschirm]]

[[Klick]]

Nein. Nach etwa 10 s bleibt seine Geschwindigkeit gleich. Er hat seine **Endgeschwindigkeit** erreicht.

[[Klick]]

**Warum?** Auf Tom wirken zwei **Kräfte**. Zur Erinnerung aus der Unterstufe: Eine Kraft zieht oder drückt in eine bestimmte Richtung. Man zeichnet sie als Pfeil und misst sie in Newton (N).

| Kraft | Was tut sie? |
| Gewichtskraft F_G | [[+]] Die Erde zieht Tom nach unten, immer gleich stark. |
| Luftwiderstand F_Luft | [[+]] Die Luft bremst ihn, sie drückt nach oben. Je schneller er fällt, desto stärker. |

[[Klick]]

Irgendwann ist der Luftwiderstand genau so groß wie die Gewichtskraft.

[[Bild ph-luftkraft]]

| Phase | Geschwindigkeit |
| 1. nach dem Absprung | [[+]] wird größer |
| 2. nach etwa 10 s | [[+]] bleibt 50 m/s (180 km/h) |
| 3. Schirm geht auf | [[+]] wird kleiner |
| 4. vor der Landung | [[+]] bleibt 5 m/s (18 km/h) |

[[Klick]]

> **Endgeschwindigkeit:** Ein fallender Körper wird so lange schneller, bis der Luftwiderstand genauso groß ist wie die Gewichtskraft.
> ~ F_Luft = F_G
> Ab dann fällt er gleichförmig.

[[Klick]]

**Und die Feder?** Ihre Gewichtskraft ist winzig. Der Luftwiderstand gleicht sie schon bei kleiner Geschwindigkeit aus.

Mehr über Kräfte kommt im [[Lernpfad: Newtons Gesetze]].""")

A('Übung 1: Freier Fall', ['ph1-fa-diagramm-tab', 'ph1-fa-tab', 'ph1-fa-luft-luecke'])

T('Der waagrechte Wurf: zwei Münzen, ein Klimpern', """**Zwei Münzen liegen am Tischrand. Die eine schnippst du kräftig weg, die andere schubst du im selben Moment nur ganz leicht über die Kante. Welche klimpert zuerst am Boden?** Was glaubst du? Probiere es aus und **hör** genau hin.

[[Animation wurfpaar]]

[[Klick]]

Man hört nur **ein** Klimpern. In Zeitlupe und aus 5 m Höhe siehst du, warum.

[[Klick]]

Beide Bälle sind in jedem Moment **gleich hoch** und landen gleichzeitig.

[[Klick]]

**Wie weit fliegt der geworfene Ball?** Probiere die drei Geschwindigkeiten aus:

| Abwurf mit v₀ | 2 m/s | 4 m/s | 6 m/s |
| Fallzeit aus 5 m Höhe | [[+]] 1 s | [[+]] 1 s | [[+]] 1 s |
| Wurfweite | [[+]] 2 m | [[+]] 4 m | [[+]] 6 m |

[[Klick]]

Die Fallzeit ist immer gleich. Doppelt so schnell geworfen heißt nur: doppelt so weit.

[[Klick]]

[[Bild ph-wurf-waag]]

> **Unabhängigkeitsprinzip:** Die waagrechte und die senkrechte Bewegung beeinflussen einander nicht.
> **Waagrecht** gleichförmig:
> ~ s = v₀ · t
> **Senkrecht** freier Fall:
> ~ h = [[g · t² | 2]]
> Die Bahn ist eine **Wurfparabel**.
> **In Worten:** Aus derselben Höhe doppelt so schnell abgeworfen: gleiche Fallzeit, doppelte Weite.""")

T('Rechenbeispiel: der Klippensprung', """**Eine Klippenspringerin springt ins Meer. Am Fuß der Klippe ragen Felsen ins Wasser. Wie schnell muss sie mindestens waagrecht abspringen?**

[[Bild ph-klippe]]

[[Klick]]

**1. Wie lange fällt sie?** Dafür zählt nur die Höhe, h = 20 m:

~ h = 5 · t²
~ 20 = 5 · t² | : 5
~ 4 = t² | √
~ t = 2 s

[[Klick]]

**2. Wie schnell muss sie sein?** Waagrecht ist die Bewegung gleichförmig:

~ s = 6 m
~ t = 2 s
~ v₀ = [[s | t]] = [[6 m | 2 s]] = 3 m/s

[[Klick]]

Sie muss mit mehr als 3 m/s wegspringen, das sind rund 11 km/h: ein paar flotte Laufschritte Anlauf.""")

T('Der schiefe Wurf: Welcher Winkel ist der beste?', """**Fußball, Kugelstoßen, Weitsprung: Alle „werfen“ schräg nach oben. Bei welchem Winkel fliegt ein Körper am weitesten?** Was glaubst du? Die Bälle landen hier auf derselben Höhe, auf der sie abgeworfen werden.

[[Animation wurfdrei]]

[[Klick]]

| Winkel | 30° | 45° | 60° |
| Wurfweite | [[+]] 8,7 m | [[+]] 10 m | [[+]] 8,7 m |
| Flugzeit | [[+]] 1,0 s | [[+]] 1,4 s | [[+]] 1,7 s |

[[Klick]]

Am weitesten fliegt der Ball bei **45°**. Das gilt, wenn Abwurf und Landung **gleich hoch** sind. Mit 30° und 60° fliegt er gleich weit, der steile Wurf geht aber höher und dauert länger.

[[Klick]]

[[Bild ph-wurf-schief]]

> **Schiefer Wurf** (auch: schräger Wurf)**:** Der Körper fliegt gleichförmig in Abwurfrichtung und fällt gleichzeitig frei.
> Die Bahn ist eine **Parabel**.
> Sind Abwurf und Landung **gleich hoch**, ist die Wurfweite ohne Luftwiderstand bei **45°** am größten.

[[Klick]]

**Im Sport ist der beste Winkel meistens kleiner. Warum?**

| Sportart | Winkel | Grund |
| Kugelstoßen | etwa 40° | [[+]] Die Kugel fliegt in 2 m Höhe los, landet aber am Boden. |
| Weitsprung | etwa 20° | [[+]] Das Tempo kommt aus dem Anlauf. Wer steiler abspringt, bremst sich ab. |""")

T('Der Affenschuss', """**Tom zielt mit der Bananenkanone genau auf den Affen. Der Affe sieht den Schuss und lässt sich fallen. Trifft die Banane trotzdem?** Entscheide dich, dann probiere es aus.

[[Animation affenschuss]]

[[Klick]]

| | schnelle Banane | langsame Banane |
| Flugzeit | [[+]] 1 s | [[+]] 1,6 s |
| Banane fällt unter die Ziellinie | [[+]] 5 m | [[+]] 12,8 m |
| Affe fällt unter den Ast | [[+]] 5 m | [[+]] 12,8 m |

[[Klick]]

Sie trifft immer, solange sie nicht vorher am Boden landet. Beide fallen in derselben Zeit um dasselbe Stück:

~ s = [[g · t² | 2]]

[[Klick]]

Das ist wieder das **Unabhängigkeitsprinzip**: Ohne Schwerkraft flöge die Banane gerade zum Affen, und der bliebe am Ast.

[[Klick]]

Wie hoch und wie schnell etwas fliegt, kann man auch ohne Zeiten ausrechnen, nur mit der Energie: [[Lernpfad: Arbeit und Energie]].""")

A('Übung 2: Würfe', ['ph1-fa-unabh-mc', 'b-waagrecht', 'ph1-fa-schief-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | freier Fall | Fall ohne Luftwiderstand, alle Körper gleich schnell, a = g ≈ 10 m/s² |
> | Fallformeln | v = g · t, s = g · t²/2 ≈ 5 · t²; nach 1, 2, 3 s: 5, 20, 45 m und 10, 20, 30 m/s |
> | Luftwiderstand | wächst mit v; Endgeschwindigkeit, wenn Luftwiderstand = Gewichtskraft (Fallschirm) |
> | Unabhängigkeitsprinzip | waagrechte und senkrechte Bewegung stören einander nicht; Wurfbahn = Parabel |
> | waagrechter Wurf | Fallzeit aus der Höhe, Weite = v₀ · t |
> | schiefer Wurf | größte Weite bei 45°, wenn Abwurf und Landung gleich hoch sind; 30° und 60° gleich weit; im Sport meistens kleinerer Winkel |

**Rückblick:** Was hast du am Anfang bei „schwer und leicht“ und bei den zwei Münzen geglaubt? Formuliere in einem Satz, was dich überzeugt hat.

**Stellung nehmen:** Der Astronaut Alan Shepard schlug 1971 auf dem Mond zwei Golfbälle. „Mit demselben Schlag fliegt der Ball dort mindestens sechsmal so weit wie bei uns.“ Stimmt das? Denk an die Flugzeit und an die Luft.

[[Klick]]

Ja, das stimmt.

**1. Flugzeit:** Am Mond ist die Fallbeschleunigung nur ein Sechstel. Der Ball ist sechsmal so lang in der Luft und kommt in dieser Zeit sechsmal so weit.

**2. Luft:** Auf der Erde bremst zusätzlich der Luftwiderstand, am Mond gibt es keine Luft. Darum „mindestens“.

(Shepard selbst kam nicht so weit: Im steifen Raumanzug konnte er nur mit einer Hand schlagen.)""")

A('Selbsttest', ['ph1-fa-st-bahn-tab', 'ph1-fa-st-mond', 'ph1-fa-st-stellung'])

PF('fall', 'Freier Fall und Würfe',
   'Was fällt schneller? Erdbeschleunigung, Fallformeln, Luftwiderstand und Fallschirm, Unabhängigkeitsprinzip, waagrechter und schiefer Wurf im Sport. Mit Animationen in Zeitlupe. Etwa 45 Minuten.', 'Bewegungen')

PK('fall', 'Freier Fall und Würfe', ['ph1-fa-turm', 'b-fallzeit', 'ph1-pk-fa-brunnen', 'ph1-pk-fa-hoch', 'ph1-pk-fa-fallschirm', 'ph1-pk-fa-klick', 'ph1-pk-fa-wurf-tab', 'ph1-pk-fa-weitsprung', 'ph1-fa-st-paket'], 'Bewegungen')

PFADE, PAKETE = B.PFADE, B.PAKETE
