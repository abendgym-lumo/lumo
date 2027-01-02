"""Physik Modul 1, Themengebiet Kräfte: Lernpfade „Newtons Gesetze“ und „Kräfte im Alltag“.
Fassung vom 31.12.2026: Animation → Zahlen → Formel, Werte und Rechnungen Zeile für Zeile, Zeichnungen, Übungen mit Diagrammen.
Aufgaben: tools/physik_m1.js (ph1-nw-*, ph1-kr-*, ph1-pk-nw-*, ph1-pk-kr-*). Animationen schieben, eislauf, federdia, wippen (ph500v.js)."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# KRÄFTE 1: Newtons Gesetze (Trägheit, F = m · a, Wechselwirkung, Gleichgewicht)
# Fehlvorstellungen (Schecker, piko): Bewegung braucht dauernd Kraft; Kraft als mitgetragener Schwung; Kraft/Gegenkraft am selben Körper.
# =====================================================================================================================
T('Braucht Bewegung eine Kraft?', """**Ein Eishockey-Puck gleitet über das Eis. Braucht er eine Kraft, damit er in Bewegung bleibt?** Was glaubst du?

[[Klick]]

[[Bild ph-puck]]

| Aristoteles | Galilei und Newton |
| Ohne Kraft bleibt alles stehen. | [[+]] Ohne Kraft bleibt alles, wie es ist. |

Der Puck wird nur deshalb langsamer, weil ihn die **Reibung** bremst.

[[Klick]]

> **1. Newtonsches Gesetz (Trägheitssatz):** Ein Körper bleibt in Ruhe oder bewegt sich geradlinig gleichförmig weiter, solange keine resultierende Kraft auf ihn wirkt.
> **Trägheit:** Jeder Körper wehrt sich gegen eine Änderung seiner Bewegung. Das Maß dafür ist seine **Masse**.

[[Klick]]

**Mini-Experiment:** Stell ein Wasserglas auf ein Blatt Papier. Zieh das Blatt ruckartig weg. Und jetzt langsam. Was ist der Unterschied?

[[Klick]]

**Trägheit im Alltag:**

| Was passiert? | Wer ist träge? |
| Das Blatt wird ruckartig weggezogen. | [[+]] Das Glas bleibt stehen. |
| Das Auto bremst. | [[+]] Du bewegst dich weiter, der Gurt hält dich. |
| Man klopft den Hammerstiel auf den Boden. | [[+]] Der schwere Kopf rutscht weiter und sitzt fest. |""")

T('Kraft, Masse und Beschleunigung', """**Tom und Mia schieben zwei leere Einkaufswagen an. Mia schiebt doppelt so fest. Um wie viel schneller wird ihr Wagen?** Was glaubst du? Gib dann Waren in Mias Wagen: Was ändert sich mit der Masse?

[[Animation schieben]]

[[Klick]]

**Um wie viel wird der Wagen in jeder Sekunde schneller?**

| Kraft F | Masse m | Beschleunigung a |
| 20 N | 20 kg | [[+]] 1 m/s² |
| 40 N | 20 kg | [[+]] 2 m/s² |
| 20 N | 40 kg | [[+]] 0,5 m/s² |
| 40 N | 40 kg | [[+]] 1 m/s² |

[[Klick]]

Doppelte Kraft, doppelte Beschleunigung. Doppelte Masse, halbe Beschleunigung. Beides doppelt: gleich schnell.

[[Klick]]

**Wir multiplizieren Masse und Beschleunigung:**

~ 20 · 1 = 20
~ 20 · 2 = 40
~ 40 · 0,5 = 20

Das ist jedes Mal genau die Kraft.

[[Klick]]

> **2. Newtonsches Gesetz (dynamisches Grundgesetz):**
> ~ F = m · a
> | Zeichen | Bedeutung | Einheit |
> | F | Kraft | 1 kg · m/s² = 1 N (Newton) |
> | m | Masse | kg |
> | a | Beschleunigung | m/s² |

1 N ist ungefähr die Gewichtskraft einer Tafel Schokolade (100 g).""")

T('Rechenbeispiel: die Bim', """**Eine Bim beschleunigt nach der Kurve von 18 km/h auf 54 km/h. Welche Kraft braucht sie dafür?**

[[Bild ph-bim]]

| Gegeben | Wert |
| Masse | [[+]] 40 t = 40 000 kg |
| Geschwindigkeit vorher | [[+]] 18 km/h = 5 m/s |
| Geschwindigkeit nachher | [[+]] 54 km/h = 15 m/s |
| Zeit | [[+]] 20 s |

[[Klick]]

~ Δv = 15 − 5 = 10 m/s
~ Δt = 20 s
~ a = [[Δv | Δt]] = [[10 | 20]] = 0,5 m/s²
~ F = m · a = 40 000 · 0,5 = 20 000 N

[[Klick]]

**Und ein Auto mit 1200 kg bei derselben Beschleunigung?**

~ F = 1200 · 0,5 = 600 N""")

A('Übung 1: Trägheit und Kraft', ['ph1-nw-puck-mc', 'ph1-nw-scooter-tab'])

T('Kräfte treten immer paarweise auf', """**Tom und Mia stehen auf dem Eis. Tom stößt Mia weg, sie hält nur die Hände hin. Bleibt Tom stehen?** Was glaubst du?

[[Animation eislauf]]

[[Klick]]

Nein, Tom gleitet rückwärts. Beide spüren eine **gleich große** Kraft, auch wenn nur einer drückt.

[[Klick]]

**Wer nimmt den Rucksack (30 kg)?** Stell es ein und sag vorher, wer schneller wird:

| Wer? | v von Tom | v vom anderen |
| Tom und Mia, je 60 kg | [[+]] 2 m/s | [[+]] 2 m/s |
| Mia mit Rucksack, 90 kg | [[+]] 2 m/s | [[+]] 1,3 m/s |
| Tom mit Rucksack, 90 kg | [[+]] 1,3 m/s | [[+]] 2 m/s |
| Schwester statt Mia, 30 kg | [[+]] 2 m/s | [[+]] 4 m/s |

[[Klick]]

Gleiche Kraft, aber wer weniger Masse hat, wird schneller.

[[Klick]]

> **3. Newtonsches Gesetz (Wechselwirkungsgesetz, „actio = reactio“):** Übt A auf B eine Kraft aus, so übt B auf A eine gleich große, entgegengesetzte Kraft aus. Die beiden Kräfte greifen an **verschiedenen** Körpern an.
> [[Skizze ph-mb-wechsel]]

[[Klick]]

**Rückstoß:** Wer etwas nach hinten drückt, wird selbst nach vorne gedrückt.

| | drückt nach hinten | wird nach vorne gedrückt von |
| Rakete | das Gas | [[+]] dem Gas |
| Gehen | den Boden | [[+]] dem Boden |
| Schwimmen | das Wasser | [[+]] dem Wasser |""")

T('Was zeigt der Kraftmesser?', """**An jeder Schnur hängt 1 kg, das zieht mit rund 10 N. Zeigt die linke Federwaage 0 N, 10 N oder 20 N?** Alle tippen, dann erst weiter.

[[Bild ph-waage]]

[[Klick]]

**10 N**, genau wie rechts. Auch die Wand muss mit 10 N dagegenhalten, sonst würde das Gewicht die Waage wegziehen. Ohne Gegenkraft kann man an nichts ziehen.

[[Klick]]

**Kraft und Gegenkraft sind immer gleich groß. Warum bewegt sich dann überhaupt etwas?**

[[Klick]]

Weil sie an zwei verschiedenen Körpern angreifen: Auf Mia wirkt nur Toms Kraft, auf Tom nur Mias Kraft. Keiner spürt beide.""")

A('Übung 2: Wechselwirkung', ['ph1-nw-boote-mc', 'ph1-nw-apfel-mc'])

T('Kräfte addieren', """**Zwei ziehen an einem Schlitten, einer mit 3 N, einer mit 4 N. Wie groß ist die Kraft zusammen?** Was glaubst du?

[[Klick]]

Das hängt von der Richtung ab, denn Kraft ist ein **Vektor**.

[[Bild ph-kraftaddition]]

| Richtung | Rechnung | zusammen |
| gleich | [[+]] 3 + 4 | [[+]] 7 N |
| entgegengesetzt | [[+]] 4 − 3 | [[+]] 1 N |
| rechter Winkel | [[+]] √(3² + 4²) | [[+]] 5 N |

Im rechten Winkel hilft der Satz des Pythagoras.

[[Klick]]

> **Resultierende Kraft:** die Summe aller Kräfte auf **einen** Körper. Ziehen zwei Kräfte schräg, ist sie die Diagonale im Parallelogramm.
> [[Skizze ph-mb-resultierend]]""")

T('Mia am Fahrrad', """**Mia tritt im höchsten Gang immer gleich fest. Warum wird sie nicht immer schneller?** Was glaubst du?

[[Klick]]

[[Bild ph-rad-kraft]]

| Phase | Kräfte | Bewegung |
| Anfahren | [[+]] Antrieb größer als Widerstand | [[+]] wird schneller |
| Volle Fahrt | [[+]] beide gleich groß | [[+]] a = 0, bleibt gleich schnell |
| Ausrollen | [[+]] nur noch Widerstand | [[+]] wird langsamer |

Der Luftwiderstand wächst mit dem Tempo, bis er den Antrieb ausgleicht.

[[Klick]]

**Und bei Gegenwind?** Was ändert sich?

[[Klick]]

Dann gleicht der Luftwiderstand den Antrieb schon bei kleinerem Tempo aus.

[[Klick]]

> **Gleichgewicht:** Die resultierende Kraft auf einen Körper ist null, also ist auch a = 0.
> | | statisch | dynamisch |
> | Bewegung | Der Körper bleibt in Ruhe. | Der Körper bewegt sich geradlinig gleichförmig weiter. |
> | Beispiel | Mia wartet an der Ampel. | Mia fährt auf ebener Straße konstant 30 km/h. |

[[Klick]]

**Nicht verwechseln:**

| | Kräfte wirken auf | Beispiel Buch auf dem Tisch |
| Gleichgewicht | denselben Körper | [[+]] Gewichtskraft und Stützkraft, beide am Buch |
| Kraft und Gegenkraft | zwei Körper | [[+]] Buch drückt Tisch, Tisch drückt Buch |""")

A('Übung 3: Kräfte im Gleichgewicht', ['ph1-nw-vtkraft-mc', 'ph1-nw-gleichgewicht-luecke'])

T('Tempo 30 ohne Gurt?', """**„Bei Tempo 30 brauche ich keinen Gurt.“** Was antwortest du? Welches Newtonsche Gesetz steckt dahinter?

[[Klick]]

**Mögliche Antwort:** Das Auto steht nach dem Aufprall, du fliegst wegen deiner **Trägheit** (1. Gesetz) mit 30 km/h weiter. Aus welcher Höhe müsstest du fallen, um so schnell zu werden?

~ v = 30 : 3,6 ≈ 8,3 m/s
~ h = [[v² | 2 · g]] = [[8,3² | 2 · 10]] ≈ 3,5 m

Das ist ein Sturz aus dem ersten Stock.""")

T('Das Wichtigste auf einen Blick', """> | Gesetz | Das Wichtigste |
> | 1. Trägheit | ohne resultierende Kraft: Ruhe oder gleichförmig geradlinig weiter; Maß ist die Masse |
> | 2. Grundgesetz | F = m · a; 1 N = 1 kg · m/s²; doppelte Kraft, doppelte Beschleunigung |
> | 3. Wechselwirkung | Kraft und Gegenkraft gleich groß, entgegengesetzt, an zwei Körpern; Rückstoß |
> | Gleichgewicht | resultierende Kraft null, a = 0: Ruhe oder konstantes Tempo |

**Rückblick:** Am Anfang ging es um den Puck. Hättest du vorher gesagt, dass er eine Kraft braucht, um weiterzugleiten? Schreib in einem Satz auf, was sich an deiner Vorstellung geändert hat.

**Weiter:** Welche Kräfte gibt es überhaupt? [[Lernpfad: Kräfte im Alltag]].""")

A('Selbsttest', ['ph1-nw-st-tischtuch-mc', 'ph1-nw-st-zug-tab', 'ph1-nw-st-gurt-mc'])

PF('newton', 'Newtons Gesetze',
   'Trägheit, F = m · a und Wechselwirkung: Einkaufswagen anschieben, Abstoßen auf dem Eis, Bim, Kraftmesser und Fahrrad.',
   'Kräfte')
PK('newton', 'Newtons Gesetze', ['k-traegheit', 'k-newton', 'ph1-pk-nw-rad', 'ph1-pk-nw-luecke', 'ph1-pk-nw-rakete-mc', 'ph1-pk-nw-lift-klick', 'ph1-pk-nw-tab', 'ph1-pk-nw-stellung-mc'], 'Kräfte')

# =====================================================================================================================
# KRÄFTE 2: Kräfte im Alltag (Gewichtskraft, Federkraft, Zerlegung, Reibung, Drehmoment, Grundkräfte)
# =====================================================================================================================
T('Masse und Gewicht', """**Auf dem Mond „wiegt“ eine Astronautin nur ein Sechstel. Hat sie dort auch nur ein Sechstel ihrer Masse?** Was glaubst du?

[[Klick]]

[[Bild ph-gewicht]]

| | Masse m | Gewichtskraft F_G |
| Was ist das? | wie träge und wie schwer ein Körper ist | Kraft, mit der ein Himmelskörper an ihm zieht |
| Einheit | kg | N |
| auf dem Mond | [[+]] gleich wie auf der Erde | [[+]] nur ein Sechstel |

[[Klick]]

**Wie groß ist die Gewichtskraft auf 60 kg?** Der **Ortsfaktor g** sagt, mit wie viel Newton 1 kg angezogen wird:

| Ort | g gemessen | zum Kopfrechnen |
| Erde | 9,81 N/kg | [[+]] rund 10 N/kg |
| Mond | 1,62 N/kg | [[+]] rund ein Sechstel davon |

~ Erde: F_G ≈ 60 · 10 = 600 N
~ Mond: F_G ≈ 600 : 6 = 100 N

[[Klick]]

> **Gewichtskraft:**
> ~ F_G = m · g
> | Zeichen | Bedeutung | Einheit |
> | F_G | Gewichtskraft | N |
> | m | Masse | kg |
> | g | Ortsfaktor | N/kg = m/s² |
> g ist dieselbe Zahl wie die Fallbeschleunigung.""")

T('Ist g überall auf der Erde gleich?', """**Am Nordpol oder am Äquator: Wo ist 1 kg ein bisschen schwerer?** Was glaubst du?

[[Klick]]

[[Bild ph-erdform]]

| Ort | g gemessen |
| Nordpol | [[+]] 9,83 N/kg |
| Österreich | [[+]] 9,81 N/kg |
| Äquator | [[+]] 9,78 N/kg |

Je weiter weg vom Erdmittelpunkt, desto kleiner ist g. Am Äquator ist man 21 km weiter weg als am Pol.

Außerdem dreht sich die Erde. Auch das macht g am Äquator etwas kleiner.""")

T('Was misst eine Waage?', """**Die Astronautin (60 kg) stellt sich auf dem Mond auf ihre Badezimmerwaage. Was zeigt die Waage an?** Was glaubst du?

[[Klick]]

Die Waage misst eine **Kraft** und rechnet so um, als wäre sie auf der Erde:

~ F_G ≈ 600 : 6 = 100 N
~ Anzeige: 100 : 10 = 10 kg

Die Masse ist aber noch immer 60 kg.

[[Klick]]

**Und in der Raumstation?** Dort zeigt die Waage null. Trotzdem kann man die Masse bestimmen: Die Astronautin schwingt auf einem **Federsitz** hin und her. Je größer die Masse, desto träger ist sie, desto langsamer schwingt sie.""")

T('Die Feder als Kraftmesser', """**Ein Zwergseidenäffchen (100 g) hängt an einer Feder, sie wird 5 cm länger. Was passiert, wenn doppelt so viele daran hängen?** Was glaubst du?

[[Animation federdia]]

[[Klick]]

| F in N | 0 | 1 | 2 | 3 | 4 | 5 |
| x in cm | 0 | [[+]] 5 | [[+]] 10 | [[+]] 15 | [[+]] 20 | [[+]] 25 |

Doppelte Kraft, doppelte Verlängerung: Der Graph ist eine **Gerade**.

[[Klick]]

**Welche Kraft bräuchte man für einen ganzen Meter?** Wir nehmen den Punkt bei 4 N:

~ F = 4 N
~ x = 20 cm = 0,2 m
~ [[F | x]] = [[4 | 0,2]] = 20 N/m

Bei jedem anderen Punkt kommt dasselbe heraus. Diese Zahl heißt **Federkonstante k**.

[[Klick]]

**Jetzt zeichnen wir F nach oben und x nach rechts.** Ist die Gerade bei einer härteren Feder steiler oder flacher?

[[Klick]]

> **Federkraft (Hookesches Gesetz):**
> [[Skizze ph-mb-feder]]
> ~ F = k · x
> | Zeichen | Bedeutung | Einheit |
> | F | Kraft | N |
> | k | Federkonstante: große Zahl, harte Feder | N/m |
> | x | Verlängerung | m |
> Gilt nur, solange die Feder nicht überdehnt wird. Die Feder zieht zurück, darum schreibt man auch F = −k · x.

Beschriftet man die Feder in Newton statt in Zentimetern, hat man einen **Kraftmesser**. So arbeitet auch die Küchenwaage.""")

T('Rechenbeispiel: die Federgabel', """**Du stützt dich mit 300 N auf den Lenker deines Mountainbikes, die Gabel sinkt 3 cm ein. Wie weit sinkt sie bei der Landung nach einem Sprung ein, wenn 1000 N wirken?**

[[Bild ph-gabel]]

**1. Wie hart ist die Feder?**

~ F = 300 N
~ x = 3 cm = 0,03 m
~ k = [[F | x]] = [[300 | 0,03]] = 10 000 N/m

[[Klick]]

**2. Wie weit bei 1000 N?**

~ F = k · x | : k
~ x = [[F | k]] = [[1000 | 10 000]] = 0,1 m

Das sind 10 cm. Hat die Gabel nur 8 cm Federweg, schlägt sie durch.""")

A('Übung 1: Gewicht und Feder', ['k-luecke', 'ph1-kr-feder-tab'])

T('Kräfte zerlegen: die schiefe Ebene', """**Warum fährt ein Schlitten auf dem steilen Hang schneller als auf dem flachen? Die Gewichtskraft ist doch gleich groß.**

[[Klick]]

[[Bild ph-hang]]

Die Gewichtskraft zeigt schräg zur Piste. Wir **zerlegen** sie in zwei Teile:

| Teil | Richtung | Wirkung |
| Hangabtriebskraft F_H | [[+]] bergab | [[+]] macht den Schlitten schneller |
| Normalkraft F_N | [[+]] senkrecht auf die Piste | [[+]] drückt ihn auf den Schnee |

[[Klick]]

> **Je steiler der Hang,**
> | desto größer F_H | desto kleiner F_N |
> | F_H = F_G · sin α | F_N = F_G · cos α |

Der Schlitten wird schneller **und** hat weniger Halt.""")

T('Reibung', """**Tom zieht eine Kiste (50 kg) über den Boden. Muss er gleich fest ziehen wie zum Hochheben?** Was glaubst du?

[[Klick]]

[[Bild ph-kiste]]

Nein, viel weniger. Wie viel, sagt die **Reibungszahl μ** („mü“). Holz auf Holz hat etwa μ = 0,4:

~ F_G ≈ 50 · 10 = 500 N
~ F_N = 500 N
~ F_R = 0,4 · 500 = 200 N

Mit 200 N rutscht die Kiste gleichförmig weiter.

[[Klick]]

> **Reibungskraft:**
> ~ F_R = μ · F_N
> | Zeichen | Bedeutung | Einheit |
> | F_R | Reibungskraft | N |
> | μ | Reibungszahl, je nach Oberflächen | ohne Einheit |
> | F_N | Normalkraft: wie fest es aufdrückt | N |
> **Drei Arten:**
> | Haftreibung | Gleitreibung | Rollreibung |
> | nichts rutscht | es rutscht | es rollt |
> | am größten | kleiner | viel kleiner |

[[Klick]]

**Ein Auto bremst. Haftet der Reifen auf der Straße, rutscht er oder rollt er nur?** Was glaubst du?

[[Klick]]

Er **haftet**: Die Stelle, die gerade den Boden berührt, steht für einen Moment still. Die Rollreibung ist viel kleiner, rund 0,01.

| Straße | trocken | nass | Schnee | Eis |
| μ (Haftreibung) | [[+]] 0,8 | [[+]] 0,5 | [[+]] 0,2 | [[+]] 0,1 |

[[Klick]]

**Reibung ist nicht nur lästig.** Ohne sie könntest du nicht gehen, nicht bremsen und keinen Knoten binden.

**Und ABS?** Es verhindert, dass die Räder blockieren. Blockierte Reifen rutschen nur, und Haften bremst besser als Gleiten.""")

A('Übung 2: Hang und Reibung', ['ph1-kr-hang-mc', 'ph1-kr-haft-tab'])

T('Drehmoment: die Wippe', """**Tom sitzt 1,5 m von der Mitte. Mia ist schwerer. Muss sie näher zur Mitte oder weiter weg?** Was glaubst du? Probiere auch die beiden anderen.

[[Animation wippen]]

[[Klick]]

| | Kraft F | Abstand r | F · r |
| Tom | 400 N | 1,5 m | 600 N·m |
| Mia | 600 N | [[+]] 1 m | [[+]] 600 N·m |
| Schwester | 300 N | [[+]] 2 m | [[+]] 600 N·m |
| Mia mit Rucksack | 800 N | [[+]] 0,75 m | [[+]] 600 N·m |

[[Klick]]

Nicht die Kraft allein zählt, sondern **Kraft mal Abstand**.

[[Klick]]

> **Drehmoment:**
> [[Skizze ph-mb-hebel]]
> ~ M = F · r
> | Zeichen | Bedeutung | Einheit |
> | M | Drehmoment | N · m |
> | F | Kraft | N |
> | r | Hebelarm: Abstand der Kraft vom Drehpunkt | m |
> **Hebelgesetz (Gleichgewicht):**
> ~ F₁ · r₁ = F₂ · r₂

[[Klick]]

**Kleine Kraft, langer Hebelarm:** Türgriff weit weg von den Angeln, langer Schraubenschlüssel, Schubkarre, Nussknacker, Flaschenöffner.

[[Klick]]

**Wann ist die Wippe wirklich in Ruhe?** Wenn sich die Kräfte **und** die Drehmomente aufheben. Sonst würde sie wegfliegen oder sich drehen.""")

T('Die vier Grundkräfte', """**Zwei Kräfte haben fast dieselbe Formel:**

| | Gravitation | elektrische Kraft (Coulomb) |
| Formel | [[G · m₁ · m₂ | r²]] | [[k · q₁ · q₂ | r²]] |
| zwischen | [[+]] Massen | [[+]] Ladungen |
| Richtung | [[+]] nur anziehend | [[+]] anziehend oder abstoßend |
| Stärke | [[+]] extrem schwach | [[+]] extrem stark |
| abschirmen | [[+]] unmöglich | [[+]] möglich (Metallkäfig) |

[[Klick]]

**Warum spüren wir dann die schwache Gravitation und nicht die starke elektrische Kraft?** Was glaubst du?

[[Klick]]

Weil es gleich viel Plus und Minus gibt, das hebt sich auf. Massen heben sich nie auf, und die Erde hat sehr viel davon. Mehr dazu im [[Lernpfad: Gravitation und Satelliten]].

[[Klick]]

> **Die vier Grundkräfte:**
> | Grundkraft | zuständig für |
> | Gravitation | Fall, Planeten, Gezeiten |
> | elektromagnetische Kraft | Atome, Chemie, Licht, Reibung, Feder |
> | starke Kraft (nur im Atomkern) | Zusammenhalt des Atomkerns |
> | schwache Kraft (nur im Atomkern) | Betazerfall, Fusion in der Sonne |

[[Klick]]

Alle Alltagskräfte außer dem Gewicht sind **elektromagnetisch**: Es sind Kräfte zwischen den Elektronenhüllen der Atome.""")

A('Übung 3: Hebel und Grundkräfte', ['d-wippe', 'ph1-kr-grundkraefte-zuord'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Masse | kg, überall gleich, Maß für Trägheit und Schwere |
> | Gewichtskraft | F_G = m · g, hängt vom Ort ab (Erde rund 10 N/kg, am Pol etwas mehr als am Äquator; Mond rund ein Sechstel davon) |
> | Federkraft | F = k · x, Gerade im F-x-Diagramm, Kraftmesser |
> | Zerlegen | schiefe Ebene: Hangabtrieb F_H = F_G · sin α, Normalkraft F_N = F_G · cos α |
> | Reibung | F_R = μ · F_N; Haften größer als Gleiten, Rollen am kleinsten |
> | Drehmoment | M = F · r; Gleichgewicht, wenn links = rechts |
> | Grundkräfte | Gravitation, elektromagnetisch, stark, schwach; Alltagskräfte sind elektromagnetisch |

**Rückblick:** Masse oder Gewicht: Welches Wort hast du bisher im Alltag verwendet, wenn du eigentlich das andere gemeint hast? Nenne eine Situation, in der der Unterschied wichtig ist.""")

A('Selbsttest', ['ph1-kr-st-waage-mc', 'ph1-kr-st-hebel', 'ph1-kr-st-stellung-mc'])

PF('kraefte', 'Kräfte im Alltag',
   'Gewicht und Masse, Feder als Kraftmesser (Hooke), Kräfte zerlegen, Reibung, Drehmoment an der Wippe und die vier Grundkräfte.',
   'Kräfte')
PK('kraefte', 'Kräfte im Alltag', ['k-feder-graph', 'ph1-pk-kr-hooke', 'k-mond', 'ph1-pk-kr-mars', 'ph1-kr-reibung', 'ph1-pk-kr-reibung-mc', 'ph1-pk-kr-nuss', 'ph1-pk-kr-vergleich-zuord', 'ph1-pk-kr-klick'], 'Kräfte')

PFADE, PAKETE = B.PFADE, B.PAKETE
