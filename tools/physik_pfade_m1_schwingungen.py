"""Physik Modul 1, Themengebiet Schwingungen: Lernpfade „Pendel und Schwingungen“ und „Resonanz“.
Fassung vom 31.12.2026: Animation → Zahlen → Formel, Werte und Rechnungen Zeile für Zeile, Zeichnungen, Übungen mit Diagrammen.
Quelle: Skriptum Schwingungen_2026. Aufgaben ph1-sw-*, ph1-rs-*.
Animationen seilsee, kreisschatten, affenfeder, schaukel, waschmaschine (ph500v.js)."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# SCHWINGUNGEN 1: Pendel und Schwingungen
# =====================================================================================================================
T('Das Seil am Badesee', """**Am Badesee hängen zwei gleich lange Seile. Mia und ihr doppelt so schwerer Onkel Franz schwingen gleichzeitig los. Wer ist zuerst wieder zurück?** Was glaubst du?

[[Animation seilsee]]

[[Klick]]

| | Masse | Seil | ein Hin und Her |
| Mia | 50 kg | lang | [[+]] 4 s |
| Franz | 100 kg | lang | [[+]] 4 s |
| Franz | 100 kg | kurz | [[+]] 2 s |

[[Klick]]

Die **Masse** ist egal, wie beim freien Fall: Franz wird doppelt so stark angezogen, ist aber auch doppelt so träge. Nur die **Länge** des Seils zählt.

[[Klick]]

**Mini-Experiment:** Schlüsselbund an eine Schnur, 1 m lang. Stopp 10 Schwingungen. Dann doppelt so viele Schlüssel. Dann die Schnur kürzer.""")

T('Vier Wörter für jede Schwingung', """**Ein Hin und Her um eine Ruhelage heißt Schwingung. Wie beschreibt man sie genau?**

[[Klick]]

[[Bild ph-schwing]]

| Begriff | Bedeutung |
| Auslenkung y (Elongation) | [[+]] wo der Körper gerade ist |
| Amplitude r | [[+]] größte Auslenkung |
| Schwingungsdauer T | [[+]] Zeit für ein Hin und Her |
| Frequenz f | [[+]] Schwingungen pro Sekunde |

[[Klick]]

**Zahlenbeispiel:** Mia am langen Seil.

~ T = 4 s
~ f = [[1 | T]] [[+]] = [[1 | 4 s]] [[+]] = 0,25 Hz

In jeder Sekunde schafft sie ein Viertel Hin und Her.

[[Klick]]

> **Frequenz:**
> ~ f = [[1 | T]]
> | Zeichen | Bedeutung | Einheit |
> | f | Frequenz: Schwingungen pro Sekunde | [f] = 1/s = 1 Hz (Hertz) |
> | T | Schwingungsdauer | [T] = 1 s |
> **In Worten:** Je kürzer eine Schwingung dauert, desto größer die Frequenz.

[[Klick]]

Schwingungen sind überall: Gitarrensaite, Stimmgabel, Autofederung, Herzschlag, Wechselstrom (50 Hz).""")

T('Wie lang braucht ein Pendel?', """**Ein viermal so langes Pendel: Braucht es auch viermal so lang?** Was glaubst du?

| Länge l | Schwingungsdauer T |
| 0,25 m | [[+]] 1 s |
| 1 m | [[+]] 2 s |
| 4 m | [[+]] 4 s |

[[Klick]]

Nein. Vierfache Länge, nur **doppelte** Schwingungsdauer. T wächst mit der **Wurzel** aus der Länge.

[[Klick]]

> **Fadenpendel:**
> [[Skizze ph-mb-pendel]]
> ~ T = 2π · √([[l | g]])
> l misst man bis zur **Mitte** der Kugel.
> **In Worten:** Je länger das Pendel, desto langsamer schwingt es. Masse und (kleine) Amplitude sind egal.

[[Klick]]

**Rechenbeispiel:** Mias Seil ist 4 m lang.

~ l = 4 m
~ g ≈ 10 m/s²
~ T ≈ 2π · √([[4 | 10]]) [[+]] = 6,28 · 0,63 [[+]] ≈ 4 s

Das passt zur Animation.""")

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

A('Übung 1: Schwingungsdauer', ['ph1-sw-lesen-tab', 's-pendel'])

T('Schwingung und Kreis', """**Eine Kugel fährt auf einem Drehteller im Kreis. Eine Lampe leuchtet von der Seite. Was macht der Schatten an der Wand?** Was glaubst du?

[[Animation kreisschatten]]

[[Klick]]

Der Schatten **schwingt**, und seine Kurve ist eine **Sinuskurve**. Eine Runde am Teller ist ein Hin und Her an der Wand.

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
> **In Worten:** Je größer ω, desto schneller geht es hin und her. Je größer r, desto weiter.""")

T('Was zieht das Pendel zurück?', """**Das Pendel ist ausgelenkt. Welche Kraft bringt es zur Mitte zurück?**

[[Klick]]

[[Bild ph-fadenpendel]]

Die Gewichtskraft F_G wird zerlegt. Ein Teil spannt den Faden. Der andere Teil zeigt zur Mitte zurück.

[[Klick]]

Für kleine Winkel gilt:

~ F_rück = [[m · g | l]] · s

s ist der Weg von der Mitte weg.

| Auslenkung s | rücktreibende Kraft |
| 0 | [[+]] 0 |
| 1 cm | [[+]] F |
| 2 cm | [[+]] 2 · F |
| 3 cm | [[+]] 3 · F |

[[Klick]]

> **Wann ist eine Schwingung harmonisch?** Wenn die rücktreibende Kraft **proportional zur Auslenkung** ist: doppelte Auslenkung, doppelte Kraft.
> ~ F = k · s

[[Klick]]

**Und warum ist die Masse egal?** Doppelte Masse heißt doppelte Rückstellkraft, aber auch doppelte Trägheit. Das hebt sich auf.""")

T('Affen an der Feder', """**Zwei gleiche Federn. An einer hängt ein kleiner Affe, an der anderen ein viermal so schwerer. Ist die Masse hier auch egal?** Was glaubst du?

[[Animation affenfeder]]

[[Klick]]

| | klein | groß |
| Masse | 0,5 kg | 2 kg |
| T | [[+]] 1 s | [[+]] 2 s |

Bei der Feder zählt die Masse: Die Feder zieht am schweren Affen nicht stärker, er ist aber träger.

[[Klick]]

> **Federpendel:**
> [[Skizze ph-mb-federpendel]]
> ~ T = 2π · √([[m | k]])
> **In Worten:** Je größer die Masse, desto langsamer schwingt es. Je härter die Feder (größeres k), desto schneller. Die Amplitude ist egal.

[[Klick]]

**Nachgerechnet** für den kleinen Affen:

~ m = 0,5 kg
~ k = 20 N/m
~ T = 2π · √([[0,5 | 20]]) [[+]] = 6,28 · 0,158 [[+]] ≈ 1 s

[[Klick]]

**Zum Vergleichen:** Setz beim Fadenpendel für k den Ausdruck aus der rücktreibenden Kraft ein.

~ T = 2π · √([[m | ⟦k⟧]]) [[+]] = 2π · √([[m | ⟦m · g / l⟧]]) [[+]] = 2π · √([[l | g]])

Die Masse kürzt sich.

[[Klick]]

**Nicht harmonisch** schwingen zum Beispiel ein hüpfender Ball (Kraft nur beim Aufprall), das Herz oder ein Pendel mit großer Amplitude.""")

A('Übung 2: Feder und harmonische Schwingung', ['ph1-sw-feder-tab', 'ph1-sw-harmonisch-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Schwingung | Hin und Her um die Ruhelage: Auslenkung y, Amplitude r, Schwingungsdauer T |
> | Frequenz | f = [[1 | T]] in Hertz |
> | harmonisch | y = r · sin(ω · t); rücktreibende Kraft proportional zur Auslenkung |
> | Kreisfrequenz | ω = [[2π | T]] = 2π · f |
> | Fadenpendel | T = 2π · √([[l | g]]): nur Länge und g |
> | Federpendel | T = 2π · √([[m | k]]): Masse und Federhärte |
> | g messen | g = [[4π² · l | T²]], viele Schwingungen stoppen |

**Rückblick:** Mia und Onkel Franz am Seil: Was hast du zuerst gedacht? Nenne zwei Größen, die die Schwingungsdauer eines Fadenpendels **nicht** beeinflussen.

**Weiter:** Was passiert, wenn man eine Schwingung im richtigen Takt anstößt? [[Lernpfad: Resonanz]].""")

A('Selbsttest', ['ph1-sw-marsuhr-mc', 'ph1-sw-st-luecke', 'ph1-sw-st-stellung-mc'])

PF('schwingung', 'Pendel und Schwingungen',
   'Seil am Badesee, Begriffe einer Schwingung, Fadenpendel, g auf dem Mars, Kreisbewegung und Sinuskurve, Affen an der Feder.',
   'Schwingungen')
PK('schwingung', 'Pendel und Schwingungen', ['s-begriffe', 's-zaehlen', 's-frequenz-graph', 'ph1-sw-pendel-tab', 'ph1-sw-st-foucault', 'ph1-sw-hopser-tab', 'ph1-pk-sw-mond', 'ph1-pk-sw-feder', 'ph1-pk-sw-g-tab', 'ph1-pk-sw-zuord', 'ph1-pk-sw-stellung-mc'], 'Schwingungen')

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
