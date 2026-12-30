"""Physik Modul 1, Themengebiet Impuls und Drehbewegungen: Lernpfade „Impuls und Stöße“ und „Kreisbewegung und Drehimpuls“ (30.12.2026).
Impuls und Drehimpuls.
Quelle: Johannes' Skriptum Mechanik2_2026 (Eishockey, Kettenkarussell, Hammerwerferin, Zylinderrennen). Aufgaben: ph1-im-*, ph1-ro-*. Animationen stoss, karussell, drehsessel."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# IMPULS 1: Impuls und Stöße
# =====================================================================================================================
T('Wer trifft härter?', """**Beim Eishockey rammt ein Spieler den Gegner mit einem Bodycheck.** Spieler A (100 kg) fährt mit 18 km/h, Spieler B (70 kg) mit 36 km/h. Wer trifft härter? Was glaubst du: Zählt die Masse oder die Geschwindigkeit?

[[Klick]]

Beides. Das Produkt aus Masse und Geschwindigkeit heißt **Impuls** (Newton nannte ihn „Bewegungsgröße“). A: 100 kg · 5 m/s = 500 kg·m/s. B: 70 kg · 10 m/s = **700 kg·m/s**. Der leichtere, schnellere Spieler hat den größeren Impuls.

> **Impuls:**
> ~ p = m · v
> Einheit kg·m/s. Der Impuls ist ein **Vektor**: Er zeigt in Bewegungsrichtung. Auf einer Geraden rechnet man mit Vorzeichen (nach rechts plus, nach links minus).

> **Mini-Experiment:** Leg einen Tennisball genau oben auf einen Basketball und lass beide zusammen aus Hüfthöhe fallen. Wie hoch springt der Tennisball? (Gesicht weg, er wird schnell!) Woher hat er den Schwung?""")

T('Messstation: Stöße auf der Luftkissenbahn', """**Zwei Wagen auf einer reibungsfreien Bahn. Was passiert, wenn der eine den anderen trifft?**

[[Animation stoss]]

**So gehst du vor:** Stell unelastisch ein (die Wagen bleiben aneinander kleben), Wagen 1 mit 2 kg und 3 m/s, Wagen 2 mit 1 kg in Ruhe. Lies die gemeinsame Geschwindigkeit nach dem Stoß ab. Vergleiche den Gesamtimpuls vorher und nachher in der Tabelle. Dann elastisch, gleiche Massen.

[[Klick]]

Vorher: 2 · 3 + 1 · 0 = 6 kg·m/s. Nachher: 3 kg · 2 m/s = 6 kg·m/s. Der **Gesamtimpuls bleibt gleich**, egal wie der Stoß abläuft.

> **Impulserhaltungssatz:** In einem abgeschlossenen System (keine Kraft von außen) bleibt der Gesamtimpuls erhalten:
> ~ m₁ · v₁ + m₂ · v₂ = m₁ · v₁′ + m₂ · v₂′
> Das folgt aus dem Wechselwirkungsgesetz: Beim Stoß wirken auf beide gleich große Kräfte gleich lang, also ändern sich ihre Impulse um gleich viel in Gegenrichtung.

**Rückstoß** ist Impulserhaltung aus der Ruhe: Vorher Gesamtimpuls null, nachher auch. **Mia am Skateboard** (zusammen 60 kg) wirft einen Medizinball (3 kg) mit 4 m/s nach vorne. Der Ball bekommt 3 · 4 = 12 kg·m/s, also muss Mia gleich viel Impuls nach hinten bekommen: 60 · v = 12, v = **0,2 m/s**. Genauso: Rakete und Gas, Gartenschlauch und Wasser, Boot und Person, die nach vorne geht.""")

A('Übung 1: Impuls und Erhaltung', ['ph1-im-bodycheck-mc', 'ph1-im-astro', 'ph1-im-luecke'])

T('Elastisch oder unelastisch?', """Bei **jedem** Stoß bleiben Impuls und Gesamtenergie erhalten. Der Unterschied liegt in der Bewegungsenergie:

| | elastisch | unelastisch |
| E_kin | bleibt erhalten | teils Wärme, Verformung |
| Beispiele | Billard, Curling | Knete, Fangen, Ankuppeln |
| gleiche Massen, einer ruht | Stoßender bleibt stehen | beide halb so schnell |
| kleben zusammen | | v′ = m₁v₁ / (m₁ + m₂) |

**Golf und Tennisball:** Trifft ein schwerer Körper elastisch auf einen viel leichteren, wird der leichte schneller, als der schwere war (fast doppelt so schnell), und der schwere läuft kaum gebremst weiter: Golfschläger und Ball. Beim Mini-Experiment ist der Basketball der „Schläger“, darum schießt der Tennisball so hoch.

**Am Verschubbahnhof:** Ein beladener Güterwagen (30 t) rollt mit 2 m/s auf einen leeren stehenden Wagen (10 t). Die Kupplung rastet ein, beide rollen gemeinsam weiter (völlig unelastisch).

~ v′ = 30 · 2 / (30 + 10) = 60 / 40 = 1,5 m/s

Der schwere Wagen wird nur um 0,5 m/s langsamer, der leichte ändert seine Geschwindigkeit um 1,5 m/s, also **dreimal so stark**. Stünde im leeren Wagen jemand, würde es ihn ordentlich hinhauen. Immer trifft es den Leichteren stärker.

> **Kraftstoß:** Die Impulsänderung ist Kraft mal Zeit:
> ~ F · Δt = Δp
> Dieselbe Impulsänderung mit längerer Zeit heißt kleinere Kraft: Airbag, Knautschzone, Fangen mit nachgebenden Händen, Knie beugen beim Landen.

**Stellung nehmen:** „In einem großen, schweren Auto bin ich sicherer.“ Stimmt das für dich, für die anderen, für beide? Argumentiere mit der Impulserhaltung und dem Kraftstoß.""")

A('Übung 2: Stöße', ['ph1-im-autodrom-tab', 'ph1-im-curling-mc', 'ph1-im-airbag'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Impuls | p = m · v, Vektor, kg·m/s |
> | Impulserhaltung | Gesamtimpuls vorher = nachher (abgeschlossenes System) |
> | Rückstoß | aus der Ruhe: gleich große Impulse in Gegenrichtung (Rakete, Wurf vom Skateboard) |
> | elastisch | Bewegungsenergie bleibt; gleiche Massen tauschen die Geschwindigkeit |
> | unelastisch | Teil der Bewegungsenergie wird Wärme; zusammen: v′ = m₁v₁ / (m₁ + m₂) |
> | Kraftstoß | F · Δt = Δp; längere Zeit, kleinere Kraft (Airbag, Knautschzone) |

**Rückblick:** Bodycheck: Hättest du am Anfang auf den schweren Spieler getippt? Erkläre in einem Satz, warum beim Stoß der Impuls zählt und nicht die Masse allein.

**Weiter:** Was ist der Impuls einer Drehung? [[Lernpfad: Kreisbewegung und Drehimpuls]].""")

A('Selbsttest', ['ph1-im-st-tormann', 'ph1-im-st-stoss-mc', 'ph1-im-st-stellung-mc'])

PF('impuls', 'Impuls und Stöße',
   'Impuls, Impulserhaltung und Rückstoß an der Luftkissenbahn, Medizinball am Skateboard, Güterwagen und Golfball, Kraftstoß und Airbag.',
   'Impuls und Drehbewegungen')
PK('impuls', 'Impuls und Stöße', ['ph1-pk-im-boot', 'ph1-pk-im-kugel-tab', 'ph1-pk-im-luecke', 'ph1-pk-im-rakete-mc', 'ph1-pk-im-klick', 'ph1-pk-im-elast', 'ph1-pk-im-stellung-mc'], 'Impuls und Drehbewegungen')

# =====================================================================================================================
# IMPULS 2: Kreisbewegung und Drehimpuls
# =====================================================================================================================
T('Im Kettenkarussell', """**Du sitzt im Kettenkarussell und die Kette reißt.** Wohin fliegst du: gerade nach außen oder geradeaus weiter in Fahrtrichtung? Was glaubst du?

[[Klick]]

Geradeaus **tangential** weiter (1. Newtonsches Gesetz): Ohne Kraft bewegt sich ein Körper geradlinig. Die Kette hat dich die ganze Zeit zur Mitte hin gezogen und so auf der Kreisbahn gehalten. Eine Kreisbewegung ist eine **beschleunigte** Bewegung, obwohl das Tempo gleich bleibt: Die Richtung ändert sich dauernd.

> **Grundgrößen der Kreisbewegung:**
> | Größe | Formel |
> | Umlaufdauer T (s) | Zeit für eine Runde |
> | Frequenz f (Hz) | f = 1 / T, Runden je Sekunde |
> | Winkelgeschwindigkeit ω (rad/s) | ω = 2π / T = 2π · f |
> | Bahngeschwindigkeit v (m/s) | v = 2πr / T = r · ω, tangential |

**Bogenmaß:** Der Winkel wird als Bogenlänge am Einheitskreis gemessen, eine volle Runde sind 2π ≈ 6,28 rad (= 360°).

**Beispiel:** Du fliegst auf einem Kreis mit r = 10 m und brauchst T = 6,28 s für eine Runde. Dann ist ω = 6,28 : 6,28 = 1 rad/s und v = 10 · 1 = **10 m/s** (36 km/h). Wer innen bei r = 3 m sitzt, hat dasselbe ω, aber nur v = 3 m/s: **Alle haben dieselbe Winkelgeschwindigkeit, außen ist man schneller.**""")

T('Messstation: Karussell von oben', """**Miss Umlaufdauer und Bahngeschwindigkeit.**

[[Animation karussell]]

**So gehst du vor:** Stopp mit der Stoppuhr die Zeit für eine Runde (oder für fünf Runden, das ist genauer, dann durch 5). Rechne f, ω und v = r · ω aus. Verschieb dann den Sitz nach innen: Was ändert sich, was bleibt? Blende die Pfeile ein und lass die Kette reißen.

[[Klick]]

Der **Geschwindigkeitspfeil** zeigt tangential, der **Kraftpfeil** immer zur Mitte. Reißt die Kette, fliegt der Sitz geradlinig in Pfeilrichtung weiter, nicht radial nach außen.

> **Zentripetalkraft:** Jede Kreisbewegung braucht eine Kraft zum Mittelpunkt:
> ~ F_Z = m · v² / r = m · r · ω²
> Doppeltes Tempo, vierfache Kraft. Halber Radius (engere Kurve), doppelte Kraft.

Wer liefert die Zentripetalkraft? Die Kette am Karussell, die **Haftreibung** der Reifen beim Auto in der Kurve, die **Gravitation** beim Mond, die elektrische Kraft beim Elektron. Reicht die Haftreibung nicht (Eis, zu schnell), fährt das Auto geradeaus aus der Kurve.

**Zentrifugalkraft:** Im Karussell spürst du, wie es dich nach außen drückt. Das ist deine **Trägheit**: Du willst geradeaus, der Sitz zwingt dich auf die Kreisbahn. Für einen Beobachter, der mitfährt, sieht das wie eine Kraft nach außen aus (**Scheinkraft**). Von außen gesehen gibt es nur die Zentripetalkraft nach innen.

**Hammerwerferin:** 4 kg, r = 1,8 m, v = 27 m/s. F_Z = 4 · 27² : 1,8 = **1620 N**, so viel wie 162 kg tragen.""")

A('Übung 1: Kreisbewegung', ['d-frequenz', 'ph1-ro-karussell-tab', 'ph1-ro-kurve-mc'])

T('Am Drehsessel: der Drehimpuls', """**Mia sitzt auf einem Drehsessel, in jeder Hand eine Hantel, die Arme weit ausgestreckt. Tom schubst sie an. Dann zieht sie die Arme an.** Was passiert mit ihrer Drehung?

[[Animation drehsessel]]

[[Klick]]

Sie dreht sich **schneller**, ohne dass jemand sie anschiebt. Bei Drehungen ist nicht nur die Masse wichtig, sondern auch, **wie weit sie von der Achse entfernt** ist.

> **Trägheitsmoment:**
> ~ J = m₁ · r₁² + m₂ · r₂² + …
> Einheit kg·m². Je weiter die Masse von der Drehachse weg ist, desto schwerer lässt sich der Körper in Drehung versetzen oder abbremsen.
> **Rotationsenergie:**
> ~ E_rot = J · ω² / 2
> Wie E_kin = m · v² / 2, nur mit J statt m und ω statt v.

> **Drehimpuls und Drehimpulserhaltung:**
> ~ L = J · ω
> Solange von außen kein Drehmoment wirkt, bleibt L erhalten: J · ω = J′ · ω′. **Kleineres Trägheitsmoment, schnellere Drehung.**

> **Mini-Experiment:** Das geht mit jedem Bürosessel und zwei vollen Wasserflaschen. Füße hoch, anschubsen lassen, Arme anziehen, wieder ausstrecken. (Danach kurz sitzen bleiben.)

Mia mit ausgestreckten Armen: J = 3 kg·m², ω = 2 rad/s, also L = 6 kg·m²/s. Arme angezogen: J = 1 kg·m², daher ω′ = 6 : 1 = **6 rad/s**, dreimal so schnell. (Ihre Rotationsenergie steigt dabei von 6 J auf 18 J. Die Arbeit dafür leisten ihre Muskeln beim Anziehen der Arme gegen die „Fliehkraft“.)

**Breakdance:** Beim Headspin holt die Tänzerin mit weit gegrätschten Beinen Schwung und zieht sie dann zusammen. J wird kleiner, sie wirbelt los. Zum Bremsen macht sie die Beine wieder breit. Überlege selbst: In welchen Sportarten nützt man das noch?

**Vom Stern zum Pulsar:** Am Ende seines Lebens stürzt der Kern eines großen Sterns in sich zusammen, von einigen Tausend Kilometern Radius auf rund 10 km. J schrumpft gewaltig, und weil L erhalten bleibt, rast der Rest danach los: Der Pulsar im Krebsnebel dreht sich **30-mal pro Sekunde**.

**Zylinderrennen:** Ein Vollzylinder und ein Hohlzylinder rollen eine Rampe hinunter. Der **Vollzylinder gewinnt**, auch wenn er schwerer ist: Seine Masse sitzt näher an der Achse, das Trägheitsmoment ist kleiner, weniger Energie steckt in der Drehung und mehr in der Fahrt.""")

A('Übung 2: Drehimpuls', ['ph1-ro-hantel-mc', 'ph1-ro-sessel-tab', 'ph1-ro-pulsar-mc'])

T('Das Wichtigste auf einen Blick', """Translation und Rotation gehorchen denselben Gesetzen, nur mit anderen Größen:

> | geradlinig | Drehung |
> | Weg s | Winkel φ (rad) |
> | Geschwindigkeit v | ω = 2π/T, v = r · ω |
> | Masse m | Trägheitsmoment J = Σ m · r² |
> | Kraft F | Drehmoment M = F · r |
> | Impuls p = m · v | Drehimpuls L = J · ω |
> | E_kin = m · v²/2 | E_rot = J · ω²/2 |
> | Impulserhaltung | Drehimpulserhaltung (Drehsessel, Pulsar) |

> **Zentripetalkraft** F_Z = m · v²/r zum Mittelpunkt, geliefert von Kette, Reibung oder Gravitation. Zentrifugalkraft ist eine Scheinkraft im mitdrehenden System.

**Rückblick:** Kette reißt: Was hättest du am Anfang gesagt? Welche Alltagsbeobachtung hat dich zu „nach außen“ verleitet, und wie erklärst du sie jetzt?""")

A('Selbsttest', ['ph1-ro-st-hammer', 'ph1-ro-st-galaxie-mc', 'ph1-ro-st-stellung-mc'])

PF('rotation', 'Kreisbewegung und Drehimpuls',
   'Kettenkarussell: Umlaufdauer, Frequenz, Winkel- und Bahngeschwindigkeit, Zentripetalkraft; Drehsessel, Breakdance und Pulsar mit Trägheitsmoment und Drehimpuls.',
   'Impuls und Drehbewegungen')
PK('rotation', 'Kreisbewegung und Drehimpuls', ['ph1-pk-ro-rad', 'ph1-pk-ro-zentri', 'ph1-pk-ro-faden-tab', 'ph1-pk-ro-zuord', 'ph1-pk-ro-zylinder-mc', 'ph1-pk-ro-mond', 'ph1-pk-ro-stellung-mc'], 'Impuls und Drehbewegungen')

PFADE, PAKETE = B.PFADE, B.PAKETE
