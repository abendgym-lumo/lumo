"""Physik Modul 1, Themengebiet Impuls und Drehbewegungen: Lernpfade „Impuls und Stöße“ und „Kreisbewegung und Drehimpuls“.
Fassung vom 31.12.2026: Animation → Zahlen → Formel, Werte und Rechnungen Zeile für Zeile, Zeichnungen, Übungen mit Diagrammen.
Aufgaben: ph1-im-*, ph1-ro-*. Animationen airhockey, skatewurf, kreisen, schnurreisst, sesseldreh, zylinderrennen (ph500v.js)."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# IMPULS 1: Impuls und Stöße
# =====================================================================================================================
T('Wer trifft härter?', """**Bodycheck beim Eishockey: Wer trifft härter, der schwere oder der schnelle Spieler?** Was glaubst du?

[[Klick]]

[[Bild ph-bodycheck]]

| | Spieler A | Spieler B |
| Masse m | [[+]] 100 kg | [[+]] 70 kg |
| v in km/h | [[+]] 18 km/h | [[+]] 36 km/h |
| v in m/s | [[+]] 5 m/s | [[+]] 10 m/s |

[[Klick]]

**Beides zählt. Wir multiplizieren Masse und Geschwindigkeit:**

~ A: 100 · 5 = 500 kg·m/s
~ B: 70 · 10 = 700 kg·m/s

Der leichtere, schnellere Spieler trifft härter.

[[Klick]]

> **Impuls = Masse mal Geschwindigkeit:**
> [[Skizze ph-mb-impuls]]
> ~ p = m · v
> | Zeichen | Bedeutung | Einheit |
> | p | Impuls | [p] = 1 kg·m/s |
> | m | Masse | [m] = 1 kg |
> | v | Geschwindigkeit | [v] = 1 m/s |
> Der Impuls ist ein **Vektor**, er zeigt in Bewegungsrichtung. Nach rechts rechnen wir plus, nach links minus.
> **In Worten:** Doppelte Masse oder doppelte Geschwindigkeit: doppelter Impuls.""")

T('Stoß am Airhockeytisch', """**Scheibe 1 (200 g) gleitet mit 3 m/s auf die ruhende Scheibe 2 (100 g). Wie schnell sind beide nach dem Stoß?** Was glaubst du?

[[Animation airhockey]]

[[Klick]]

**Impuls von Scheibe 1 plus Impuls von Scheibe 2** (200 g = 0,2 kg, 100 g = 0,1 kg):

~ vorher: 0,2 · 3 + 0,1 · 0 = 0,6
~ abgeprallt: 0,2 · 1 + 0,1 · 4 = 0,6
~ haften: 0,2 · 2 + 0,1 · 2 = 0,6

Impuls wandert von Scheibe 1 zu Scheibe 2. Die **Summe** bleibt gleich: 0,6 kg·m/s.

[[Klick]]

> **Impulserhaltungssatz:** Ohne resultierende Kraft von außen bleibt der Gesamtimpuls gleich:
> [[Skizze ph-mb-stoss]]
> ~ vorher = nachher
> ~ m₁ · v₁ + m₂ · v₂ = m₁ · v₁′ + m₂ · v₂′
> Der Strich ′ bedeutet „nach dem Stoß“.
> **In Worten:** Was der eine Körper an Impuls verliert, bekommt der andere dazu.

[[Klick]]

**Warum ist das so?** Beide Scheiben spüren gleich große, entgegengesetzte Kräfte (3. Newtonsches Gesetz), und das gleich lang. Was Scheibe 1 an Impuls verliert, bekommt Scheibe 2 dazu.

**Warum Airhockey?** Die Scheiben schweben auf Luft. Es gibt fast keine Reibung, die den Impuls ändert.""")

T('Rückstoß', """**Mia steht auf dem Skateboard und wirft einen Medizinball nach vorne. Wie schnell rollt sie zurück?**

[[Animation skatewurf]]

| | Medizinball | Mia mit Board |
| Masse | [[+]] 3 kg | [[+]] 60 kg |
| v | [[+]] 4 m/s | [[+]] v = ? |

[[Klick]]

Vorher steht alles still, der Gesamtimpuls ist **null**. Er muss auch nachher null sein: Mia bekommt gleich viel Impuls nach hinten wie der Ball nach vorne.

~ 60 · v = 3 · 4
~ 60 · v = 12 | : 60
~ v = 0,2 m/s

[[Klick]]

**Genauso funktioniert:**

| Was wird weggestoßen? | Was bewegt sich in die Gegenrichtung? |
| heißes Gas | [[+]] die Rakete |
| Wasser aus dem Schlauch | [[+]] der Gartenschlauch |
| eine Person springt vom Boot ans Ufer | [[+]] das Boot |""")

A('Übung 1: Impuls und Rückstoß', ['ph1-im-bodycheck-mc', 'ph1-im-luecke'])

T('Elastisch oder unelastisch?', """**Zurück zum Airhockey: Der Impuls war immer 0,6. Bleibt auch die Bewegungsenergie gleich?**

Bewegungsenergie (mehr dazu im Lernpfad über die Energie):

~ E_kin = [[m · v² | 2]]

[[Klick]]

| | Scheibe 1 | Scheibe 2 | Summe |
| vorher | [[+]] [[0,2 · 3² | 2]] = 0,9 J | [[+]] 0 J | [[+]] **0,9 J** |
| prallen ab | [[+]] [[0,2 · 1² | 2]] = 0,1 J | [[+]] [[0,1 · 4² | 2]] = 0,8 J | [[+]] **0,9 J** |
| haften | [[+]] [[0,2 · 2² | 2]] = 0,4 J | [[+]] [[0,1 · 2² | 2]] = 0,2 J | [[+]] **0,6 J** |

Beim Haften fehlen 0,3 J. Sie sind **innere Energie** geworden: Das Klettband hat sich verformt und ist ein wenig wärmer.

[[Klick]]

> | | elastischer Stoß | unelastischer Stoß |
> | Impuls | bleibt gleich | bleibt gleich |
> | Bewegungsenergie | bleibt gleich | wird kleiner |
> | Beispiele | fast: Billardkugeln, Airhockey | Knete, Fangen, Ankuppeln |

[[Klick]]

**Elastischer, genau zentraler Stoß gegen einen ruhenden Körper:**

| Wer stößt? | Was passiert? |
| beide gleich schwer (Billard) | [[+]] Der Stoßende bleibt stehen, der andere übernimmt sein Tempo. |
| schwer gegen leicht (Golfschläger, Ball) | [[+]] Der Leichte wird fast doppelt so schnell wie der Schwere. |
| leicht gegen schwer (Tennisball, Wand) | [[+]] Der Leichte prallt zurück. |

[[Klick]]

**Mini-Experiment:** Leg einen Tennisball genau oben auf einen Basketball und lass beide aus Hüfthöhe fallen. Wie hoch springt der Tennisball? (Gesicht weg!) Wer ist hier der „Golfschläger“?""")

T('Rechenbeispiel: am Verschubbahnhof', """**Ein beladener Güterwagen rollt auf einen leeren, die Kupplung rastet ein. Wie schnell rollen beide weiter?**

[[Bild ph-gueter]]

| Gegeben | Wert |
| beladener Wagen | [[+]] m₁ = 30 t |
| seine Geschwindigkeit | [[+]] v₁ = 2 m/s |
| leerer Wagen | [[+]] m₂ = 10 t, steht |

[[Klick]]

~ vorher = nachher
~ 30 · 2 + 10 · 0 = (30 + 10) · v′
~ 60 = 40 · v′ | : 40
~ v′ = 1,5 m/s

Weil auf beiden Seiten Tonnen stehen, muss man nicht umrechnen.

[[Klick]]

**Um wie viel ändert sich die Geschwindigkeit?**

| | vorher | nachher | Änderung |
| schwerer Wagen | 2 m/s | 1,5 m/s | [[+]] 0,5 m/s |
| leichter Wagen | 0 m/s | 1,5 m/s | [[+]] 1,5 m/s |

Der leichte Wagen ist dreimal so leicht, seine Geschwindigkeit ändert sich **dreimal so stark**. Beim Zusammenstoß trifft es immer den Leichteren stärker.""")

T('Airbag und Knautschzone', """**Beim Unfall muss dein Kopf in jedem Fall von 10 m/s auf 0 abgebremst werden. Was bringt dann ein Airbag?**

[[Bild ph-kraftstoss]]

| Kopf mit 5 kg | ohne Airbag | mit Airbag |
| Impulsänderung | [[+]] 5 · 10 = 50 kg·m/s | [[+]] 50 kg·m/s |
| Bremszeit | [[+]] 0,01 s | [[+]] 0,1 s |
| Kraft | [[+]] [[50 | 0,01]] = 5000 N | [[+]] [[50 | 0,1]] = 500 N |

[[Klick]]

Zehnmal so viel Zeit, nur ein Zehntel der Kraft.

[[Klick]]

**Woher kommt das?** Aus F = m · a. Die Beschleunigung ist Δv durch Δt:

~ F = m · ⟦a⟧ [[+]] = m · ⟦[[Δv | Δt]]⟧ | · Δt
~ F · Δt = m · Δv

Die Masse bleibt gleich. Darum ist m · Δv genau die Änderung von p = m · v, also **Δp**.

[[Klick]]

> **Kraftstoß = Impulsänderung:**
> ~ F · Δt = Δp
> | Zeichen | Bedeutung | Einheit |
> | F | mittlere Kraft | [F] = 1 N |
> | Δt | Dauer des Stoßes | [Δt] = 1 s |
> | Δp | Impulsänderung | [Δp] = 1 N · s = 1 kg · m/s |
> Im F-t-Diagramm ist das die Fläche unter der Linie. Ist Δp vorgegeben wie beim Airbag: längere Zeit, kleinere Kraft.
> **In Worten:** Doppelte Kraft oder doppelt so lange Wirkung: doppelte Impulsänderung.

[[Klick]]

**Wo nützt man das noch?** Knautschzone, Helm, dicke Matte beim Hochsprung, Knie beugen beim Landen, Hände mitnehmen beim Ballfangen.""")

A('Übung 2: Stöße im Diagramm', ['ph1-im-vt-tab', 'ph1-im-curling-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Impuls | p = m · v, Vektor, Einheit kg·m/s |
> | Impulserhaltung | Gesamtimpuls vorher = nachher (ohne resultierende Kraft von außen) |
> | Rückstoß | aus der Ruhe: gleich große Impulse in Gegenrichtung |
> | elastischer Stoß | Bewegungsenergie bleibt gleich; gleich schwere Körper tauschen die Geschwindigkeit |
> | unelastischer Stoß | ein Teil der Bewegungsenergie wird innere Energie (bleibende Verformung, Erwärmung); bleiben sie zusammen: m₁ · v₁ = (m₁ + m₂) · v′ |
> | Kraftstoß | F · Δt = Δp; längere Zeit, kleinere Kraft (Airbag, Knautschzone) |

**Rückblick:** Auf wen hast du beim Bodycheck getippt? Erkläre in einem Satz, warum die Masse allein nicht reicht.

**Stellung nehmen:** „In einem großen, schweren Auto bin ich sicherer.“ Stimmt das für dich? Für die anderen? Für alle zusammen?

**Weiter:** Gibt es auch einen Impuls beim Drehen? [[Lernpfad: Kreisbewegung und Drehimpuls]].""")

A('Selbsttest', ['ph1-im-ft-tab', 'ph1-im-st-stoss-mc', 'ph1-im-st-stellung-mc'])

PF('impuls', 'Impuls und Stöße',
   'Bodycheck und Airhockey: Impuls, Impulserhaltung und Rückstoß, elastische und unelastische Stöße, Kraftstoß und Airbag.',
   'Impuls und Drehbewegungen')
PK('impuls', 'Impuls und Stöße', ['ph1-im-astro', 'ph1-im-autodrom-tab', 'ph1-im-airbag', 'ph1-im-st-tormann', 'ph1-pk-im-boot', 'ph1-pk-im-kugel-tab', 'ph1-pk-im-luecke', 'ph1-pk-im-rakete-mc', 'ph1-pk-im-klick', 'ph1-pk-im-elast', 'ph1-pk-im-stellung-mc'], 'Impuls und Drehbewegungen')

# =====================================================================================================================
# IMPULS 2: Kreisbewegung und Drehimpuls
# =====================================================================================================================
T('Außen oder innen?', """**Tom sitzt im Karussell außen, Mia innen. Wer ist schneller, oder sind beide gleich schnell?** Was glaubst du?

[[Animation kreisen]]

[[Klick]]

**Wie lang ist eine Runde?** So lang wie der **Kreisumfang**. Lass ein Rad einmal abrollen:

[[Bild ph-umfang]]

Der Umfang ist bei jedem Kreis rund 3,14-mal so lang wie der Durchmesser. Diese Zahl heißt **π** (Pi).

~ Umfang = Durchmesser · π [[+]] = 2 · r · π

[[Klick]]

**Für eine Runde brauchen beide gleich lang, aber der Weg ist verschieden:**

| | Tom | Mia |
| Radius r | [[+]] 10 m | [[+]] 5 m |
| Weg = Umfang 2 · r · π | [[+]] 62,8 m | [[+]] 31,4 m |
| Zeit T | [[+]] 6,28 s | [[+]] 6,28 s |
| v = Weg : Zeit | [[+]] [[62,8 | 6,28]] = 10 m/s | [[+]] [[31,4 | 6,28]] = 5 m/s |

Doppelter Radius, doppelte Geschwindigkeit.

[[Klick]]

> **Bahngeschwindigkeit:** Kreisumfang durch Zeit für eine Runde.
> [[Skizze ph-mb-bahn]]
> ~ v = [[2 · r · π | T]]
> | Zeichen | Bedeutung | Einheit |
> | v | Bahngeschwindigkeit | [v] = 1 m/s |
> | 2 · r · π | Kreisumfang: Weg einer Runde | [U] = 1 m |
> | r | Radius | [r] = 1 m |
> | T | Umlaufdauer (eine Runde) | [T] = 1 s |
> **In Worten:** Doppelter Radius: doppelte Geschwindigkeit. Halbe Umlaufdauer: auch doppelte Geschwindigkeit.""")

T('Wie schnell dreht es sich?', """**Beide sitzen auf demselben Karussell. Was ist bei Tom und Mia gleich?**

[[Klick]]

Beide überstreichen in derselben Zeit denselben **Winkel**.

[[Klick]]

**Winkel ohne Grad:** Man zählt, wie oft der Radius in den Bogen passt. Passt er genau einmal hinein, ist das **1 Radiant** (1 rad). Der Name kommt vom Radius.

[[Bild ph-radiant]]

~ Winkel = [[Bogen | Radius]]
~ 360° = [[2 · r · π | r]] [[+]] = 2π [[+]] ≈ 6,28 rad

[[Klick]]

**Winkel pro Zeit, für beide gleich:**

~ ω = [[Winkel | Zeit]]
~ ω = [[2π | T]] [[+]] = [[6,28 | 6,28]] [[+]] = 1 rad/s

[[Klick]]

**Und jetzt mal Radius:**

| | Tom | Mia |
| r · ω | [[+]] 10 · 1 = 10 | [[+]] 5 · 1 = 5 |

Das ist genau die Geschwindigkeit von vorhin.

[[Klick]]

> | Größe | Formel | Einheit |
> | Frequenz f: Runden pro Sekunde | [[1 | T]] | [f] = 1/s = 1 Hz (Hertz) |
> | Winkelgeschwindigkeit ω: Winkel pro Sekunde | [[2π | T]] = 2π · f | [ω] = 1 rad/s |
> | Bahngeschwindigkeit v: Weg pro Sekunde | r · ω | [v] = 1 m/s |
> **Winkelgeschwindigkeit:** überall gleich. **Bahngeschwindigkeit:** außen größer.""")

T('Die Schnur reißt', """**Ein Puck kreist an einer Schnur am Airhockeytisch, du schaust von oben zu. Die Schnur reißt. Gleitet er nach außen oder geradeaus weiter?** Was glaubst du?

[[Animation schnurreisst]]

[[Klick]]

Geradeaus, in der Richtung, in die er gerade unterwegs war (**tangential**). Der Tisch trägt ihn, Reibung gibt es fast keine. Ohne resultierende Kraft bewegt sich ein Körper geradlinig weiter: 1. Newtonsches Gesetz.

[[Klick]]

Vorher hat ihn die Schnur ständig zur Mitte gezogen. Das Tempo bleibt gleich, aber die **Richtung** ändert sich dauernd.

[[Klick]]

Auch eine Richtungsänderung ist eine Beschleunigung, und dafür braucht es eine Kraft:

> **Zentripetalkraft:** Jede Kreisbewegung braucht eine Kraft zur Mitte.
> [[Skizze ph-mb-kreis]]
> ~ F_Z = [[m · v² | r]] = m · r · ω²
> **In Worten:** Doppelte Masse oder halber Radius: doppelte Kraft. Mit der Geschwindigkeit wächst die Kraft **quadratisch**.

[[Klick]]

| Kreisbewegung | Wer zieht zur Mitte? |
| Hammerwurf | [[+]] das Seil, an dem die Werferin zieht |
| Auto in der Kurve | [[+]] die Haftreibung der Reifen |
| Mond um die Erde | [[+]] die Gravitation |

Reicht die Haftreibung nicht (Eis, zu schnell), dann rutscht das Auto geradeaus aus der Kurve.""")

T('Rechenbeispiel: Auto in der Kurve', """**Ein Auto (1000 kg) fährt mit 36 km/h durch eine Kurve mit 50 m Radius. Wie viel Reibung braucht es? Und bei doppeltem Tempo?**

| | 36 km/h | 72 km/h |
| v in m/s | [[+]] 10 m/s | [[+]] 20 m/s |
| v² | [[+]] 100 | [[+]] 400 |
| F_Z | [[+]] [[1000 · 100 | 50]] = 2000 N | [[+]] [[1000 · 400 | 50]] = 8000 N |

[[Klick]]

Doppeltes Tempo, **vierfache** Kraft. Halber Radius (engere Kurve), doppelte Kraft.

[[Klick]]

**Und die Fliehkraft?** Im Karussell spürst du, wie es dich nach außen drückt.

| Wer schaut zu? | Was sieht man? |
| Mia fährt mit | [[+]] Eine Kraft drückt mich nach außen (**Zentrifugalkraft**). |
| Tom steht daneben | [[+]] Mia will geradeaus weiter. Der Sitz zwingt sie auf die Kreisbahn. |

Die Zentrifugalkraft gibt es nur für den, der sich mitdreht. Man nennt sie **Scheinkraft**. Dahinter steckt die Trägheit.""")

A('Übung 1: Kreisbewegung', ['ph1-ro-vr-tab', 'ph1-ro-kurve-mc'])

T('Am Drehsessel', """**Mia sitzt am Drehsessel, in jeder Hand eine Hantel, die Arme weit ausgestreckt. Tom schubst sie an. Dann zieht sie die Arme an. Was passiert?**

[[Animation sesseldreh]]

[[Klick]]

Sie dreht sich **schneller**, obwohl niemand mehr anschiebt. Bei Drehungen zählt nicht nur die Masse, sondern auch, wie weit sie von der Achse weg ist.

[[Klick]]

> **Trägheitsmoment J:** Es zählt, wie viel Masse wie weit außen sitzt.
> ~ J = m₁ · r₁² + m₂ · r₂² + …
> | Zeichen | Bedeutung | Einheit |
> | J | Trägheitsmoment | [J] = 1 kg · m² |
> | m₁, m₂ | Massen der Teile | [m] = 1 kg |
> | r₁, r₂ | Abstände von der Achse | [r] = 1 m |
> Großes J heißt: schwer in Drehung zu versetzen und schwer zu bremsen.
> **In Worten:** Doppelte Masse: doppeltes J. Doppelter Abstand von der Achse: **vierfaches** J.

[[Klick]]

| | Arme ausgestreckt | Arme angezogen |
| J | [[+]] 3 kg·m² | [[+]] 1 kg·m² |
| ω | [[+]] 2 rad/s | [[+]] 6 rad/s |
| J · ω | [[+]] 3 · 2 = **6** | [[+]] 1 · 6 = **6** |

[[Klick]]

> **Drehimpuls:**
> [[Skizze ph-mb-dreh]]
> ~ L = J · ω
> **Drehimpulserhaltung:** Dreht niemand von außen an, dann bleibt L gleich:
> ~ J · ω = J′ · ω′
> Kleineres Trägheitsmoment, schnellere Drehung.
> **In Worten:** Doppeltes Trägheitsmoment oder doppeltes ω: doppelter Drehimpuls.

[[Klick]]

**Mini-Experiment:** Bürosessel, zwei volle Wasserflaschen, Füße hoch, anschubsen lassen, Arme anziehen, wieder ausstrecken. Danach kurz sitzen bleiben!""")

T('Vom Headspin zum Pulsar', """**Die Breakdancerin holt mit weit gegrätschten Beinen Schwung. Was macht sie, damit sie richtig loswirbelt? Und wie bremst sie?**

[[Bild ph-headspin]]

| Beine | J | ω |
| gegrätscht | [[+]] groß | [[+]] klein |
| zusammen | [[+]] klein | [[+]] groß |

Zum Bremsen macht sie die Beine wieder breit. In welchen Sportarten nützt man das noch?

[[Klick]]

**Dasselbe macht ein Stern am Ende seines Lebens:**

| | Radius | eine Drehung |
| Kern des Sterns | [[+]] einige Tausend km | [[+]] viele Minuten |
| Pulsar im Krebsnebel | [[+]] rund 10 km | [[+]] 0,03 s (30-mal pro Sekunde) |

Der Kern stürzt in sich zusammen, J wird winzig, ω riesig.""")

T('Zylinderrennen', """**Zwei gleich schwere, gleich große Zylinder rollen eine Rampe hinunter. Einer ist voll, einer hohl. Welcher ist zuerst unten?** Was glaubst du?

[[Animation zylinderrennen]]

[[Klick]]

Der **Vollzylinder** gewinnt.

| | Vollzylinder | Hohlzylinder |
| Masse sitzt | [[+]] auch nahe der Achse | [[+]] ganz außen |
| Trägheitsmoment | [[+]] kleiner | [[+]] größer |
| Energie in der Drehung | [[+]] ein Drittel | [[+]] die Hälfte |
| Energie für die Fahrt | [[+]] zwei Drittel | [[+]] die Hälfte |

[[Klick]]

> **Rotationsenergie:**
> ~ E_rot = [[J · ω² | 2]]
> Wie E_kin = [[m · v² | 2]], nur mit J statt m und ω statt v.
> **In Worten:** Doppeltes Trägheitsmoment: doppelte Energie. Doppeltes ω: **vierfache** Energie.""")

A('Übung 2: Drehimpuls', ['ph1-ro-hantel-mc', 'ph1-ro-sessel-tab'])

T('Das Wichtigste auf einen Blick', """Geradlinige Bewegung und Drehung gehorchen denselben Gesetzen, nur mit anderen Größen:

> | geradlinig | Drehung |
> | Weg s | Winkel φ (in rad) |
> | Geschwindigkeit v | Winkelgeschwindigkeit ω, v = r · ω |
> | Masse m | Trägheitsmoment J |
> | Impuls p = m · v | Drehimpuls L = J · ω |
> | E_kin = [[m · v² | 2]] | E_rot = [[J · ω² | 2]] |
> | Impulserhaltung (Airhockey) | Drehimpulserhaltung (Drehsessel, Pulsar) |

> **Zentripetalkraft:** F_Z = [[m · v² | r]], zeigt zur Mitte. Seil, Reibung oder Gravitation liefern sie.
> **Zentrifugalkraft:** Scheinkraft, nur für Mitfahrende.

**Rückblick:** Die Schnur reißt. Was hast du am Anfang gesagt? Welche Beobachtung verleitet einen zu „nach außen“?""")

A('Selbsttest', ['ph1-ro-pulsar-mc', 'ph1-ro-st-galaxie-mc', 'ph1-ro-st-stellung-mc'])

PF('rotation', 'Kreisbewegung und Drehimpuls',
   'Karussell: Umlaufdauer, Winkel- und Bahngeschwindigkeit, Zentripetalkraft; Drehsessel, Headspin und Pulsar: Trägheitsmoment und Drehimpuls.',
   'Impuls und Drehbewegungen')
PK('rotation', 'Kreisbewegung und Drehimpuls', ['d-frequenz', 'ph1-ro-karussell-tab', 'ph1-ro-st-hammer', 'ph1-pk-ro-rad', 'ph1-pk-ro-zentri', 'ph1-pk-ro-faden-tab', 'ph1-pk-ro-zuord', 'ph1-pk-ro-zylinder-mc', 'ph1-pk-ro-mond', 'ph1-pk-ro-stellung-mc'], 'Impuls und Drehbewegungen')

PFADE, PAKETE = B.PFADE, B.PAKETE
