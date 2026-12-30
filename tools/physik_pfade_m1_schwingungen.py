"""Physik Modul 1, Themengebiet Schwingungen: Lernpfade „Pendel und Schwingungen“ und „Resonanz“ (30.12.2026).
Schwingungen. Quelle: Skriptum Schwingungen_2026. Aufgaben ph1-sw-*, ph1-rs-*.
Animationen pendel, resonanz."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

g_sinus = [
 {'x': 't in s', 'y': 'y in cm', 'xmax': 4, 'ymax': 6, 'ymin': -6, 'xstep': 1, 'ystep': 2,
  'kurven': [{'f': '5*sin(3.1416*x)', 'von': 0, 'bis': 4, 'name': 'y = 5 cm · sin(ω · t)'}],
  'marken': [{'x': 0.5, 'y': 5, 't': 'Amplitude 5 cm', 'pos': 'or'}, {'x': 2, 'y': 0, 't': 'T = 2 s', 'pos': 'ur'}],
  'unter': 'Elongation-Zeit-Diagramm einer harmonischen Schwingung: eine Sinuskurve. Amplitude 5 cm, Schwingungsdauer T = 2 s, Frequenz 0,5 Hz.'},
]
g_daempf = [
 {'x': 't in s', 'y': 'y in cm', 'xmax': 8, 'ymax': 6, 'ymin': -6, 'xstep': 2, 'ystep': 2,
  'kurven': [{'f': '5*exp(-0.3*x)*sin(3.1416*x)', 'von': 0, 'bis': 8, 'name': 'gedämpft'}],
  'unter': 'Gedämpfte Schwingung: Die Amplitude nimmt ab, die Schwingungsdauer bleibt gleich. Die Energie wird durch Reibung zu Wärme.'},
]
g_resonanz = [
 {'x': 'Anregungsfrequenz f in Hz', 'y': 'Amplitude in cm', 'xmax': 4, 'ymax': 12, 'xstep': 1, 'ystep': 2,
  'kurven': [{'f': '1/sqrt((1-(x/2)^2)^2+(0.1*x)^2)', 'von': 0, 'bis': 4, 'name': 'schwache Dämpfung', 'farbe': '#c0392b'},
             {'f': '1/sqrt((1-(x/2)^2)^2+(0.5*x)^2)', 'von': 0, 'bis': 4, 'name': 'starke Dämpfung', 'farbe': '#1f4e9e'}],
  'marken': [{'x': 2, 'y': 0, 't': 'f₀ = 2 Hz', 'pos': 'ur'}],
  'unter': 'Resonanzkurve: Amplitude der erzwungenen Schwingung in Abhängigkeit von der Anregungsfrequenz. Bei f = f₀ (Eigenfrequenz) ist sie am größten, bei schwacher Dämpfung sehr groß.'},
]

# =====================================================================================================================
# SCHWINGUNGEN 1: Pendel und Schwingungen
# =====================================================================================================================
T('Das Seil am Badesee', """**Am Badesee hängt ein langes Seil von einem Ast. Zuerst schwingt sich Mia hinaus und wieder zurück, dann der doppelt so schwere Onkel Franz.** Wer ist schneller wieder am Ufer? Was glaubst du?

> **Mini-Experiment:** Schlüsselbund an eine Schnur, 1 m lang. Stopp die Zeit für 10 volle Schwingungen und teile durch 10. Dann die Schnur halb so lang. Dann doppelt so viele Schlüssel.

[[Klick]]

Beide sind **gleich lang** unterwegs. Die Masse spielt beim Pendel keine Rolle, so wie beim freien Fall: Der schwerere Körper wird stärker angezogen, ist aber genauso viel träger. Nur die **Länge** zählt (und g).

> **Grundbegriffe einer Schwingung:** Ein Körper bewegt sich regelmäßig um eine **Gleichgewichtslage** hin und her.
> | Begriff | Bedeutung |
> | Elongation y | momentane Auslenkung |
> | Amplitude r | größte Auslenkung |
> | Schwingungsdauer T | Zeit für ein Hin und Her (s) |
> | Frequenz f = 1 / T | Schwingungen je Sekunde (Hz) |

[[Grafik 1]]

Schwingungen sind überall: Metronom, Uhrpendel, Stimmgabel, Gitarrensaite, Herzschlag, Autofederung, Atome im Kristall, Wechselstrom (50 Hz).""", g_sinus)

T('Messstation: das Fadenpendel', """**Wovon hängt die Schwingungsdauer ab?** Miss es.

[[Animation pendel]]

**So gehst du vor:** Stopp die Zeit für 10 Schwingungen (genauer als eine) und teile durch 10. Trag ein: Länge 1 m, dann 0,25 m, dann 2 m. Dann ändere die Masse und die Amplitude. Zum Schluss: dasselbe Pendel am Mond.

| Länge l | 0,25 m | 1 m | 2 m |
| T auf der Erde | 1,0 s | 2,0 s | 2,8 s |

[[Klick]]

Vierfache Länge, doppelte Schwingungsdauer: T wächst mit der **Wurzel** aus l. Masse und (kleine) Amplitude ändern nichts.

> **Fadenpendel:**
> ~ T = 2π · √(l / g)
> l ist die Länge bis zum Schwerpunkt des Pendelkörpers.
> Beispiel l = 1 m: T = 6,28 · √(0,1) ≈ 2,0 s (das „Sekundenpendel“, eine Sekunde pro Halbschwingung).

**Einen Planeten mit einer Schnur vermessen:** Stellt man die Formel um, bekommt man g = 4π² · l / T². Eine Astronautin lässt auf dem Mars einen Stein an einer 1 m langen Schnur pendeln und stoppt T = 3,26 s: g = 39,5 · 1 : 10,6 ≈ **3,7 m/s²**. Je länger das Pendel und je mehr Schwingungen man stoppt, desto genauer. Bei T aus 10 Schwingungen ist der Stoppfehler von 0,2 s nur noch 0,02 s pro Schwingung, also 1 %; weil T quadriert wird, 2 % bei g.

**Eine Pendeluhr auf Reisen:** Am Mond ist g nur ein Sechstel, also ist T um den Faktor √6 ≈ 2,4 länger. Die Uhr tickt in Zeitlupe: Nach einer Stunde zeigt sie erst rund 24 Minuten an. Und auf der Erde? Uhrmacher schieben die Pendelscheibe mit einer kleinen Schraube hinauf oder hinunter: Rückt der Schwerpunkt höher, ist das Pendel „kürzer“ und die Uhr geht schneller.""")

A('Übung 1: Schwingungsdauer', ['s-begriffe', 'ph1-sw-pendel-tab', 's-pendel'])

T('Harmonisch: Schwingung und Kreisbewegung', """Beleuchtet man eine Kugel, die auf einem Drehteller kreist, von der Seite, so schwingt ihr **Schatten** an der Wand hin und her, genau wie ein Pendel. Eine gleichförmige Kreisbewegung, von der Seite gesehen, ist eine **harmonische Schwingung**.

> **Harmonische Schwingung:**
> ~ y(t) = r · sin(ω · t)
> r ist die Amplitude, ω die Kreisfrequenz (dieselbe Größe wie die Winkelgeschwindigkeit der Kreisbewegung):
> ~ ω = 2π / T = 2π · f
> Eine Schwingung ist harmonisch, wenn die **rücktreibende Kraft proportional zur Auslenkung** ist: doppelte Auslenkung, doppelte Kraft (lineares Kraftgesetz, wie bei der Feder F = k · x).

[[Bild ph-fadenpendel]]

**Kräfte am Fadenpendel:** Die Gewichtskraft wird zerlegt. Ein Teil spannt den Faden (zusammen mit der Fadenkraft hält er die Kugel auf der Kreisbahn), der andere Teil zeigt zur Gleichgewichtslage zurück: F_rück = m · g · sin α. Für kleine Winkel ist sin α ≈ s / l, also

~ F_rück ≈ (m · g / l) · s

Doppelte Auslenkung, doppelte Kraft: Das Fadenpendel schwingt für kleine Winkel harmonisch. Und noch etwas steckt in der Formel: Ein doppelt so schwerer Körper wird doppelt so stark zurückgezogen, ist aber auch doppelt so träge. **Deshalb hängt T nicht von der Masse ab**, und Onkel Franz ist gleich schnell wieder da wie Mia.

> **Federpendel:**
> ~ T = 2π · √(m / k)
> Größere Masse: langsamer. Härtere Feder: schneller. Die Amplitude spielt keine Rolle.

**Zum Vergleichen:** Setz beim Fadenpendel statt k den Ausdruck m · g / l ein, der oben vor dem s steht. Was kürzt sich?

**Beispiel:** Eine Feder mit k = 20 N/m trägt 200 g. T = 6,28 · √(0,2 : 20) = 6,28 · 0,1 ≈ 0,63 s, also f ≈ **1,6 Hz**. Soll das Pendel nur noch halb so schnell schwingen, brauchst du die vierfache Masse, also 800 g.

**Nicht harmonisch** sind zum Beispiel ein hüpfender Ball (Kraft nur beim Aufprall), der Herzschlag oder ein Pendel mit großer Amplitude.""")

A('Übung 2: Harmonische Schwingung', ['ph1-sw-hopser-tab', 'ph1-sw-harmonisch-mc', 'ph1-sw-marsuhr-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Schwingung | Hin und Her um die Gleichgewichtslage; Elongation, Amplitude, T, f = 1/T |
> | harmonisch | y = r · sin(ω t), ω = 2π/T; rücktreibende Kraft proportional zur Auslenkung |
> | Fadenpendel | T = 2π √(l/g): nur Länge und g, nicht Masse, nicht Amplitude |
> | Federpendel | T = 2π √(m/k): Masse und Federhärte |
> | g messen | g = 4π² l / T², viele Schwingungen stoppen |
> | anderer Himmelskörper | kleineres g, längeres T (Mond: Faktor √6 ≈ 2,4) |

**Rückblick:** Mia und Onkel Franz am Seil: Was hast du zuerst gedacht? Nenne zwei Größen, die die Schwingungsdauer **nicht** beeinflussen, und eine, die es tut.

**Weiter:** Was passiert, wenn man eine Schwingung im richtigen Takt anstößt? [[Lernpfad: Resonanz]].""")

A('Selbsttest', ['ph1-sw-st-foucault', 'ph1-sw-st-luecke', 'ph1-sw-st-stellung-mc'])

PF('schwingung', 'Pendel und Schwingungen',
   'Seil am Badesee, Fadenpendel mit Stoppuhr (g auf dem Mars, Pendeluhr am Mond), harmonische Schwingung und Kreisbewegung, Kräfte am Fadenpendel, Federpendel.',
   'Schwingungen')
PK('schwingung', 'Pendel und Schwingungen', ['s-zaehlen', 's-frequenz-graph', 'ph1-pk-sw-mond', 'ph1-pk-sw-feder', 'ph1-pk-sw-g-tab', 'ph1-pk-sw-zuord', 'ph1-pk-sw-stellung-mc'], 'Schwingungen')

# =====================================================================================================================
# SCHWINGUNGEN 2: Resonanz
# =====================================================================================================================
T('Warum hüpft die Waschmaschine?', """**Die Waschmaschine fährt zum Schleudern hoch. Kurz rüttelt sie so wild, dass sie fast durchs Bad wandert. Dann dreht sie noch schneller, und plötzlich ist sie wieder ruhig.** Warum rüttelt sie nicht bei der höchsten Drehzahl am stärksten? Was glaubst du?

[[Klick]]

Es kommt nicht auf die Stärke an, sondern auf den **Takt**. Die Trommel hängt an Federn und hat eine **Eigenfrequenz**, mit der sie von selbst hin- und herschwingt. Die ungleich verteilte Wäsche gibt ihr bei jeder Umdrehung einen Stoß. Passt die Drehzahl genau zur Eigenfrequenz, kommt jeder Stoß im richtigen Moment, und die Schwingung schaukelt sich auf. Bei höherer Drehzahl kommen die Stöße zu schnell, und es wird wieder ruhig.

> **Freie Schwingung:** Einmal angestoßen, schwingt ein System mit seiner **Eigenfrequenz** f₀ (Pendel: aus l und g, Feder: aus m und k). Durch Reibung nimmt die Amplitude ab (**Dämpfung**), die Frequenz bleibt gleich.

[[Grafik 1]]

> **Erzwungene Schwingung:** Wird das System dauernd von außen mit einer **Anregungsfrequenz** f angestoßen, schwingt es nach kurzer Zeit mit dieser Frequenz f mit. Wie groß die Amplitude wird, hängt davon ab, wie nahe f bei f₀ liegt.""", g_daempf)

T('Messstation: die Resonanzkurve', """**Rege das Federpendel mit verschiedenen Frequenzen an und miss die Amplitude**, wenn sie sich eingependelt hat.

[[Animation resonanz]]

**So gehst du vor:** Eigenfrequenz des Pendels ist 1 Hz. Stell 0,5 Hz ein, warte, bis die Amplitude gleich bleibt, trag ein. Dann 0,8, 1,0, 1,2 und 2 Hz. Zeichne die Punkte in ein Diagramm (Amplitude über f). Dann dasselbe mit starker Dämpfung.

[[Klick]]

[[Grafik 1]]

> **Resonanz:** Stimmt die Anregungsfrequenz mit der Eigenfrequenz überein (f = f₀), wird die Amplitude am größten. Bei **schwacher Dämpfung** kann sie so groß werden, dass das System zerstört wird (Resonanzkatastrophe). **Starke Dämpfung** macht die Kurve flach und breit.

Bei Resonanz kommt jeder Anstoß im richtigen Moment, und die Energie sammelt sich Schwingung für Schwingung an: kleine Ursache, große Wirkung.

| Resonanz nützlich | Resonanz gefährlich |
| Schaukel anschubsen | Waschmaschine beim Hochfahren |
| Radio: Schwingkreis auf den Sender abgestimmt | Brücken: Tacoma 1940 (Wind), London 2000 (Gleichschritt) |
| Instrumente, Resonanzkasten | Erdbeben und Gebäude |
| MRT (Magnetresonanz) | Auto ohne Stoßdämpfer |

Soldaten gehen über Brücken nicht im Gleichschritt. Stoßdämpfer im Auto sind Dämpfer: Sie sorgen dafür, dass die Karosserie nach einer Bodenwelle nicht nachschwingt.

**Stellung nehmen:** Ein Hochhaus in einem Erdbebengebiet soll gebaut werden. Was muss der Ingenieur über die Eigenfrequenz des Gebäudes und die typischen Frequenzen von Erdbebenwellen (etwa 0,1 bis 10 Hz) wissen? Welche zwei Maßnahmen schlägst du vor? (Stichwörter: Eigenfrequenz verschieben, Dämpfer einbauen.)""", g_resonanz)

A('Übung: Resonanz', ['s-resonanz', 'ph1-rs-kurve-klick', 'ph1-rs-luecke'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | freie Schwingung | schwingt mit Eigenfrequenz f₀, Amplitude klingt durch Dämpfung ab |
> | erzwungene Schwingung | schwingt mit der Anregungsfrequenz f mit |
> | Resonanz | f = f₀: größte Amplitude; Energie sammelt sich bei jedem Anstoß |
> | Resonanzkurve | Amplitude über f; schmal und hoch bei schwacher, flach bei starker Dämpfung |
> | Beispiele | Schaukel, Radio, Waschmaschine, Brücken, Erdbeben, Stoßdämpfer |

**Rückblick:** Waschmaschine: Hättest du vorher gesagt, dass „schneller“ auch „ruhiger“ heißen kann? Was könnte der Hersteller tun, damit sie beim Hochfahren weniger rüttelt (zwei Möglichkeiten)?""")

A('Selbsttest', ['ph1-rs-st-bus-mc', 'ph1-rs-st-bruecke-mc', 'ph1-rs-st-stellung-mc'])

PF('resonanz', 'Resonanz',
   'Waschmaschine und Schaukel: freie und erzwungene Schwingung, Eigenfrequenz, Dämpfung, Resonanzkurve an der Messstation, Resonanz in Technik und Alltag.',
   'Schwingungen')
PK('resonanz', 'Resonanz', ['s-klick-schnell', 'ph1-pk-rs-daempfung-mc', 'ph1-pk-rs-schaukel', 'ph1-pk-rs-luecke', 'ph1-pk-rs-moped-tab', 'ph1-pk-rs-zuord', 'ph1-pk-rs-stellung-mc'], 'Schwingungen')

PFADE, PAKETE = B.PFADE, B.PAKETE
