"""Physik Modul 1, Themengebiet Schwingungen: Lernpfade „Pendel und Schwingungen“ und „Resonanz“.
Fassung vom 31.12.2026: Animation → Zahlen → Formel, Werte und Rechnungen Zeile für Zeile, Zeichnungen, Übungen mit Diagrammen.
Quelle: Skriptum Schwingungen_2026. Aufgaben ph1-sw-*, ph1-rs-*.
Aufbau seit 2.1.2027: Federpendel → lineares Kraftgesetz → Kreisprojektion → Fadenpendel.
Animationen federaffe, affenfeder, kreisschatten, seilsee, schaukel, waschmaschine (ph500v.js)."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# SCHWINGUNGEN 1: Pendel und Schwingungen
# =====================================================================================================================
T('Ein Affe an der Feder', """**Ein Stoffaffe hängt an einer Feder. Mia hebt ihn 10 cm an und lässt los. Dann hebt sie ihn 20 cm an. Braucht er beim weiten Weg länger für ein Auf und Ab?** Was glaubst du?

[[Animation federaffe]]

[[Klick]]

| angehoben um | einmal auf und ab |
| 10 cm | [[+]] 2 s |
| 20 cm | [[+]] 2 s |

[[Klick]]

Beides dauert **gleich lang**. Der Weg ist doppelt so weit, aber der Affe ist auch doppelt so schnell unterwegs. Warum das so ist, klären wir gleich.""")

T('Vier Wörter für jede Schwingung', """**Ein Hin und Her um eine Ruhelage heißt Schwingung. Wie beschreibt man sie genau?**

[[Klick]]

[[Bild ph-schwing]]

| Begriff | Bedeutung |
| Auslenkung y (Elongation) | [[+]] wo der Körper gerade ist, von der Ruhelage aus gemessen |
| Amplitude r | [[+]] größte Auslenkung |
| Schwingungsdauer T | [[+]] Zeit für ein Hin und Her |
| Frequenz f | [[+]] Schwingungen pro Sekunde |

[[Klick]]

**Zahlenbeispiel:** der Affe an der Feder.

~ T = 2 s
~ f = [[1 | T]] [[+]] = [[1 | 2 s]] [[+]] = 0,5 Hz

In jeder Sekunde schafft er eine halbe Schwingung.

[[Klick]]

> **Frequenz:**
> ~ f = [[1 | T]]
> | Zeichen | Bedeutung | Einheit |
> | f | Frequenz: Schwingungen pro Sekunde | [f] = 1/s = 1 Hz (Hertz) |
> | T | Schwingungsdauer | [T] = 1 s |
> **In Worten:** Halbe Schwingungsdauer: doppelte Frequenz.

[[Klick]]

Schwingungen sind überall: Gitarrensaite, Stimmgabel, Autofederung, Herzschlag, Wechselstrom (50 Hz).""")

T('Was macht den Affen langsamer?', """**Ein viermal so schwerer Affe an der gleichen Feder: Schwingt er schneller oder langsamer? Und an einer härteren Feder?** Was glaubst du?

[[Animation affenfeder]]

[[Klick]]

| Affe | Feder | T |
| 0,5 kg | 20 N/m | [[+]] 1 s |
| 2 kg | 20 N/m | [[+]] 2 s |
| 2 kg | 80 N/m | [[+]] 1 s |

Der schwere Affe ist **träger**, darum dauert es länger. Die harte Feder **zieht stärker**, darum geht es schneller.

[[Klick]]

Vierfache Masse, aber nur **doppelte** Schwingungsdauer: In der Formel steht eine **Wurzel**.

[[Klick]]

> **Federpendel:**
> [[Skizze ph-mb-federpendel]]
> ~ T = 2π · √([[m | k]])
> | Zeichen | Bedeutung | Einheit |
> | T | Schwingungsdauer | [T] = 1 s |
> | m | Masse | [m] = 1 kg |
> | k | Federkonstante | [k] = 1 N/m |
> **In Worten:** **Vierfache** Masse: doppelte Schwingungsdauer. Vierfache Federkonstante: halbe Schwingungsdauer. Die Amplitude ist egal.

[[Klick]]

**Nachgerechnet** für den kleinen Affen:

~ m = 0,5 kg
~ k = 20 N/m
~ T = 2π · √([[0,5 | 20]]) [[+]] = 6,28 · 0,158 [[+]] ≈ 1 s

Das passt zur Animation.""")

A('Übung 1: Schwingung an der Feder', ['ph1-sw-vogel-tab', 'ph1-sw-feder-tab'])

T('Wer zieht den Affen zurück?', """**Der Affe ist einmal über der Ruhelage, einmal darunter. Wohin zieht ihn die Kraft?** Was glaubst du?

[[Klick]]

[[Bild ph-rueck]]

Immer zurück zur **Ruhelage**. Genau dort heben sich Federkraft und Gewichtskraft auf. Der Affe ist aber träge und schießt jedes Mal darüber hinaus.

[[Klick]]

**Wie groß ist diese Kraft?** Nach dem Hookeschen Gesetz, hier mit k = 20 N/m:

| Auslenkung y | 0 | 10 cm | 20 cm | 30 cm |
| Kraft zurück | 0 | [[+]] 2 N | [[+]] 4 N | [[+]] 6 N |

Doppelte Auslenkung, doppelte Kraft: Das ist ein **lineares Kraftgesetz**.

[[Klick]]

**Darum ist die Amplitude egal:** Der Weg ist doppelt so weit, aber die Kraft ist auch doppelt so groß.

[[Klick]]

> **Ursache der harmonischen Schwingung: das lineare Kraftgesetz**
> ~ F = −k · y
> | Zeichen | Bedeutung | Einheit |
> | F | rücktreibende Kraft | [F] = 1 N |
> | y | Auslenkung aus der Ruhelage | [y] = 1 m |
> | k | Kraft je Meter Auslenkung | [k] = 1 N/m |
> **Alles**, wofür dieses Gesetz gilt, schwingt **harmonisch**: Die Kurve ist eine Sinuskurve, und T hängt nicht von der Amplitude ab.
> **In Worten:** Doppelte Auslenkung: doppelte Kraft. Das Minus heißt: immer zur Ruhelage hin.

[[Klick]]

| Schwingung | harmonisch? |
| Stimmgabel | [[+]] ja: Die Zinken biegen sich wie eine Feder. |
| Wasser schwappt in der Badewanne | [[+]] bei kleinen Wellen fast genau |
| hüpfender Ball | [[+]] nein: In der Luft ist die Kraft immer gleich groß. |
| Herzschlag | [[+]] nein: Das EKG ist keine Sinuskurve. |""")

T('Schwingung und Kreis', """**Eine Kugel fährt auf einem Drehteller im Kreis. Eine Lampe leuchtet von der Seite. Was macht der Schatten an der Wand?** Was glaubst du?

[[Animation kreisschatten]]

[[Klick]]

Der Schatten **schwingt**, und seine Kurve ist eine **Sinuskurve**, genau wie beim Affen. Eine Runde am Teller ist ein Hin und Her an der Wand.

[[Klick]]

**Zahlenbeispiel:** Wo ist der Schatten nach 0,5 s?

~ r = 5 cm
~ T = 4 s
~ ω = [[2π | T]] [[+]] = [[6,28 | 4]] [[+]] = 1,57 pro Sekunde
~ y = r · sin(ω · t) [[+]] = 5 · sin(1,57 · 0,5) [[+]] ≈ 3,5 cm

Taschenrechner auf **RAD** stellen.

[[Klick]]

> **Harmonische Schwingung:**
> ~ y(t) = r · sin(ω · t)
> ~ ω = [[2π | T]] = 2π · f
> r ist die Amplitude, ω die Kreisfrequenz. Sie ist dieselbe Größe wie die Winkelgeschwindigkeit der Kreisbewegung.
> **In Worten:** Doppeltes r: schwingt doppelt so weit. Doppeltes ω: halbe Schwingungsdauer.

[[Klick]]

**Und was hat das mit der Feder zu tun?** Zur Mitte zieht die Zentripetalkraft F_Z = m · r · ω². An der Wand sieht man nur ihren senkrechten Teil F.

[[Bild ph-projektion]]

Das Dreieck der Kräfte hat dieselbe Form wie das Dreieck aus y und r:

~ [[F | F_Z]] = [[y | r]] | · F_Z
~ F = [[y | r]] · ⟦m · r · ω²⟧ [[+]] = m · ω² · y

Wieder ein **lineares Kraftgesetz**! Vor dem y steht einmal k, einmal m · ω²:

~ k = m · ω² | : m
~ ω² = [[k | m]] | √
~ ω = √([[k | m]])

[[Klick]]

~ T = [[2π | ω]] [[+]] = 2π · √([[m | k]])

So kommt man auf die Formel für das Federpendel.""")

T('Das Seil am Badesee', """**Am Badesee hängen zwei gleich lange Seile. Mia und ihr doppelt so schwerer Onkel Franz schwingen gleichzeitig los. An der Feder war der Schwere langsamer. Und hier?** Was glaubst du?

[[Animation seilsee]]

[[Klick]]

| | Masse | Seil | ein Hin und Her |
| Mia | 50 kg | lang | [[+]] 4 s |
| Franz | 100 kg | lang | [[+]] 4 s |
| Franz | 100 kg | kurz | [[+]] 2 s |

[[Klick]]

Beim Pendel ist die **Masse** egal, wie beim freien Fall: Franz wird doppelt so stark angezogen, ist aber auch doppelt so träge. Nur die **Länge** des Seils zählt.

[[Klick]]

**Mini-Experiment:** Schlüsselbund an eine Schnur, 1 m lang. Stopp 10 Schwingungen. Dann doppelt so viele Schlüssel. Dann die Schnur kürzer.""")

T('Das Fadenpendel', """**Schwingt auch ein Pendel harmonisch?** Dann müsste die rücktreibende Kraft proportional zur Auslenkung sein.

[[Klick]]

[[Bild ph-fadenpendel]]

Die Gewichtskraft F_G wird zerlegt. Ein Teil spannt den Faden. Der andere Teil zeigt zur Mitte zurück.

[[Klick]]

Für **kleine Ausschläge** hat das Kräftedreieck dieselbe Form wie das Dreieck aus Faden und Auslenkung s:

~ [[F_rück | F_G]] ≈ [[s | l]] | · F_G
~ F_rück ≈ [[⟦m · g⟧ | l]] · s

Doppelte Auslenkung, doppelte Kraft: ein **lineares Kraftgesetz** mit k = [[m · g | l]]. Also schwingt auch das Pendel harmonisch.

[[Klick]]

**Jetzt setzen wir k in die Formel für das Federpendel ein:**

~ T = 2π · √([[m | ⟦k⟧]]) [[+]] = 2π · √([[m | ⟦m · g / l⟧]]) [[+]] = 2π · √([[l | g]])

Die Masse kürzt sich. Darum sind Mia und Franz gleich schnell.

[[Klick]]

**Rechenbeispiel:** Mias Seil ist 4 m lang.

~ l = 4 m
~ g ≈ 10 m/s²
~ T ≈ 2π · √([[4 | 10]]) [[+]] = 6,28 · 0,63 [[+]] ≈ 4 s

[[Klick]]

**Ein viermal so langes Pendel: Braucht es auch viermal so lang?**

| Länge l | 0,25 m | 1 m | 4 m |
| Schwingungsdauer T | [[+]] 1 s | [[+]] 2 s | [[+]] 4 s |

[[Klick]]

> **Fadenpendel** (kleine Ausschläge):
> [[Skizze ph-mb-pendel]]
> ~ T = 2π · √([[l | g]])
> | Zeichen | Bedeutung | Einheit |
> | l | Länge bis zur **Mitte** der Kugel | [l] = 1 m |
> | g | Fallbeschleunigung | [g] = 1 m/s² |
> **In Worten:** **Vierfache** Länge: doppelte Schwingungsdauer. Masse und Amplitude sind egal.

[[Klick]]

**Und bei großen Ausschlägen?** Dann zieht es schwächer zurück als nach dem linearen Gesetz. Bei 30° dauert eine Schwingung um 2 % länger, bei 90° schon um 18 %.""")

T('Mit einer Schnur auf dem Mars', """**Eine Astronautin will wissen, wie stark der Mars anzieht. Sie hat nur eine Schnur, einen Stein und eine Uhr.** Reicht das?

[[Klick]]

Sie lässt den Stein pendeln und stoppt **10 Schwingungen** auf einmal: 32,6 s.

~ l = 1 m
~ 10 · T = 32,6 s | : 10
~ T = 3,26 s

[[Klick]]

Sie formt die Pendelformel auf g um:

~ T = 2π · √([[l | g]]) | (…)²
~ T² = 4π² · [[l | g]] | · g
~ T² · g = 4π² · l | : T²
~ g = [[4π² · l | T²]]

[[Klick]]

~ g = [[39,5 · 1 | 3,26²]] [[+]] = [[39,5 | 10,6]] [[+]] ≈ 3,7 m/s²

[[Klick]]

**Warum 10 Schwingungen?** Beim Stoppen verschätzt man sich um etwa 0,2 s.

| Gestoppt | Fehler bei T |
| 1 Schwingung | [[+]] 0,2 s |
| 10 Schwingungen | [[+]] 0,02 s |

[[Klick]]

**Eine Pendeluhr am Mond:** Dort ist g nur ein Sechstel. Also ist T um den Faktor √6 ≈ 2,4 länger, und die Uhr geht in Zeitlupe. Nach einer Stunde zeigt sie erst 24 Minuten.""")

A('Übung 2: Pendel und harmonische Schwingung', ['ph1-sw-lesen-tab', 'ph1-sw-harmonisch-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Schwingung | Hin und Her um die Ruhelage: Auslenkung y, Amplitude r, Schwingungsdauer T |
> | Frequenz | f = [[1 | T]] in Hertz |
> | Federpendel | T = 2π · √([[m | k]]): Masse und Federkonstante |
> | Ursache | lineares Kraftgesetz F = −k · y: doppelte Auslenkung, doppelte Kraft zurück |
> | harmonisch | y = r · sin(ω · t), wie der Schatten einer Kreisbewegung |
> | Kreisfrequenz | ω = [[2π | T]] = 2π · f |
> | Fadenpendel | T = 2π · √([[l | g]]): nur Länge und g, bei kleinen Ausschlägen |
> | g messen | g = [[4π² · l | T²]], viele Schwingungen stoppen |

**Rückblick:** An der Feder ist der schwere Affe langsamer, am Seil sind Mia und Onkel Franz gleich schnell. Was hast du zuerst gedacht? Erkläre den Unterschied.

**Weiter:** Was passiert, wenn man eine Schwingung im richtigen Takt anstößt? [[Lernpfad: Resonanz]].""")

A('Selbsttest', ['ph1-sw-st-luecke', 'ph1-sw-st-stellung-mc'])

PF('schwingung', 'Pendel und Schwingungen',
   'Affe an der Feder, Begriffe einer Schwingung, Federpendel, lineares Kraftgesetz, Kreisbewegung und Sinuskurve, Fadenpendel, g auf dem Mars.',
   'Schwingungen')
PK('schwingung', 'Pendel und Schwingungen', ['s-begriffe', 's-zaehlen', 's-frequenz-graph', 's-pendel', 'ph1-sw-pendel-tab', 'ph1-sw-marsuhr-mc', 'ph1-sw-st-foucault', 'ph1-sw-hopser-tab', 'ph1-pk-sw-mond', 'ph1-pk-sw-feder', 'ph1-pk-sw-g-tab', 'ph1-pk-sw-zuord', 'ph1-pk-sw-stellung-mc'], 'Schwingungen')

# =====================================================================================================================
# SCHWINGUNGEN 2: Resonanz
# =====================================================================================================================
T('Warum hüpft die Waschmaschine?', """**Die Waschmaschine fährt zum Schleudern hoch. Bei welcher Drehzahl rüttelt sie am stärksten?** Was glaubst du: bei der höchsten?

[[Animation waschmaschine]]

[[Klick]]

| Drehzahl | Ausschlag |
| 0 U/min | [[+]] 0 mm |
| 200 U/min | [[+]] 1 mm |
| 400 U/min | [[+]] 14 mm |
| 800 U/min | [[+]] 3 mm |
| 1200 U/min | [[+]] 3 mm |

[[Klick]]

Nicht die Stärke zählt, sondern der **Takt**. Die Trommel hängt an Federn und schwingt von selbst in einem bestimmten Takt. Die Wäsche liegt ungleich verteilt und gibt ihr bei jeder Umdrehung einen Stoß. Bei 400 U/min kommt jeder Stoß genau im richtigen Moment.""")

T('Schubsen im richtigen Takt', """**Mia schaukelt. Tom schubst jedes Mal ganz leicht. Was ist besser: im Takt oder möglichst oft?** Probiere beides.

[[Animation schaukel]]

[[Klick]]

| | im Takt | zu schnell |
| Pause zwischen den Schubsern | 3 s | 1,9 s |
| Schubser in 24 s | [[+]] 8 | [[+]] 13 |
| Mias Ausschlag am Ende | [[+]] fast 1 m | [[+]] winzig |

[[Klick]]

Im Takt bringt jeder Schubs Energie dazu. Sie **sammelt sich** Schwingung für Schwingung an: kleine Ursache, große Wirkung.

[[Klick]]

> | Begriff | Bedeutung |
> | Eigenfrequenz f₀ | so schwingt etwas, wenn man es einmal anstößt und dann in Ruhe lässt (**freie Schwingung**) |
> | Anregungsfrequenz f | so oft pro Sekunde wird von außen angestoßen (**erzwungene Schwingung**) |
> | Resonanz | f = f₀: Die Schwingung schaukelt sich auf |

[[Klick]]

**Zahlenbeispiel:** Mias Schaukel braucht 3 s für ein Hin und Her.

~ f₀ = [[1 | T]] [[+]] = [[1 | 3 s]] [[+]] ≈ 0,33 Hz""")

T('Dämpfung', """**Niemand schubst mehr. Was passiert mit der Schaukel?**

[[Klick]]

[[Bild ph-daempf]]

| | mit der Zeit |
| Amplitude | [[+]] wird kleiner |
| Schwingungsdauer | [[+]] bleibt gleich |
| Energie | [[+]] wird durch Reibung zu innerer Energie |

[[Klick]]

> **Dämpfung:** Reibung nimmt der Schwingung Energie weg. Die Amplitude nimmt ab, die Frequenz bleibt gleich.

[[Klick]]

Manchmal **will** man Dämpfung: Ohne Stoßdämpfer würde ein Auto nach jeder Bodenwelle lange weiterschaukeln.""")

T('Die Resonanzkurve', """**Zurück zur Waschmaschine. Was bringt ein Dämpfer?** Schalte oben in der Animation um und vergleiche.

[[Klick]]

[[Bild ph-reskurve]]

| | schwache Dämpfung | starke Dämpfung |
| Form der Kurve | [[+]] hoch und schmal | [[+]] flach und breit |
| bei der Eigenfrequenz | [[+]] sehr große Amplitude | [[+]] kleine Amplitude |
| weit weg davon | [[+]] kaum ein Unterschied | [[+]] kaum ein Unterschied |

[[Klick]]

> **Resonanz:** Stimmt die Anregungsfrequenz mit der Eigenfrequenz überein, wird die Amplitude am größten.
> ~ f = f₀
> Bei schwacher Dämpfung kann etwas dabei kaputtgehen (**Resonanzkatastrophe**).""")

A('Übung: Resonanz', ['ph1-rs-kurve-klick', 'ph1-rs-kurven-tab'])

T('Resonanz: nützlich oder gefährlich?', """**Wo hilft Resonanz, wo schadet sie?** Überlege zu jeder Spalte ein Beispiel, bevor du weiterklickst.

| nützlich | gefährlich |
| [[+]] Schaukel | [[+]] Waschmaschine beim Hochfahren |
| [[+]] Radio: abgestimmt auf den Sender | [[+]] Brücken: Tacoma 1940 (Wind), London 2000 (Gleichschritt) |
| [[+]] Gitarre und Geige: Der Holzkörper verstärkt | [[+]] Häuser bei Erdbeben |
| [[+]] MRT im Krankenhaus | [[+]] Auto mit kaputten Stoßdämpfern |

[[Klick]]

**Was kann man tun?**

| Maßnahme | Beispiel |
| Takt vermeiden | [[+]] Soldaten gehen über Brücken nicht im Gleichschritt |
| Eigenfrequenz verschieben | [[+]] Bauteil steifer oder schwerer machen |
| Dämpfer einbauen | [[+]] Stoßdämpfer im Auto, Pendel im Hochhaus |

[[Klick]]

**Stellung nehmen:** Ein Hochhaus soll in einem Erdbebengebiet gebaut werden. Erdbebenwellen haben meist 0,1 bis 10 Hz. Was muss die Ingenieurin über das Haus wissen? Welche zwei Maßnahmen schlägst du vor?""")

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | freie Schwingung | schwingt mit der Eigenfrequenz f₀ |
> | erzwungene Schwingung | schwingt mit der Anregungsfrequenz f mit |
> | Dämpfung | Reibung: Amplitude nimmt ab, Frequenz bleibt gleich |
> | Resonanz | f = f₀: größte Amplitude, die Energie sammelt sich an |
> | Resonanzkurve | schwache Dämpfung: hoch und schmal; starke Dämpfung: flach und breit |

[[Bild ph-reskurve]]

**Rückblick:** Waschmaschine: Hättest du vorher gesagt, dass „schneller“ auch „ruhiger“ heißen kann? Was könnte der Hersteller tun, damit sie beim Hochfahren weniger rüttelt?""")

A('Selbsttest', ['ph1-rs-st-bus-mc', 'ph1-rs-luecke', 'ph1-rs-st-stellung-mc'])

PF('resonanz', 'Resonanz',
   'Waschmaschine und Schaukel: Eigenfrequenz und Takt, Dämpfung, Resonanzkurve, nützliche und gefährliche Resonanz.',
   'Schwingungen')
PK('resonanz', 'Resonanz', ['s-resonanz', 's-klick-schnell', 'ph1-rs-st-bruecke-mc', 'ph1-pk-rs-daempfung-mc', 'ph1-pk-rs-schaukel', 'ph1-pk-rs-luecke', 'ph1-pk-rs-moped-tab', 'ph1-pk-rs-zuord', 'ph1-pk-rs-stellung-mc'], 'Schwingungen')

PFADE, PAKETE = B.PFADE, B.PAKETE
