"""Physik Modul 1, Themengebiet Impuls und Drehbewegungen: Lernpfade „Impuls und Stöße“ und „Kreisbewegung und Drehimpuls“ (30.12.2026).
Themenpool 4 (Maturafragen 4A Grundbegriffe der Drehbewegung, Drehimpuls, Pirouette, Salto, Sonnensystem; 4B Impuls, Surferin, Münzen, Kleinbus).
Quelle: Johannes' Skriptum Mechanik2_2026 (Eishockey, Kettenkarussell, Hammerwerferin, Zylinderrennen). Aufgaben: ph1-im-*, ph1-ro-*. Animationen stoss, karussell, pirouette."""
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

> **Mini-Experiment:** Zwei gleiche Münzen auf dem Tisch. Schnipp die eine zentral gegen die ruhende. Was macht die stoßende Münze nach dem Treffer? Und wenn du eine große gegen eine kleine schnippst?""")

T('Messstation: Stöße auf der Luftkissenbahn', """**Zwei Wagen auf einer reibungsfreien Bahn. Was passiert, wenn der eine den anderen trifft?**

[[Animation stoss]]

**So gehst du vor:** Stell unelastisch ein (die Wagen bleiben aneinander kleben), Wagen 1 mit 2 kg und 3 m/s, Wagen 2 mit 1 kg in Ruhe. Lies die gemeinsame Geschwindigkeit nach dem Stoß ab. Vergleiche den Gesamtimpuls vorher und nachher in der Tabelle. Dann elastisch, gleiche Massen.

[[Klick]]

Vorher: 2 · 3 + 1 · 0 = 6 kg·m/s. Nachher: 3 kg · 2 m/s = 6 kg·m/s. Der **Gesamtimpuls bleibt gleich**, egal wie der Stoß abläuft.

> **Impulserhaltungssatz:** In einem abgeschlossenen System (keine Kraft von außen) bleibt der Gesamtimpuls erhalten:
> ~ m₁ · v₁ + m₂ · v₂ = m₁ · v₁′ + m₂ · v₂′
> Das folgt aus dem Wechselwirkungsgesetz: Beim Stoß wirken auf beide gleich große Kräfte gleich lang, also ändern sich ihre Impulse um gleich viel in Gegenrichtung.

**Rückstoß** ist Impulserhaltung aus der Ruhe: Vorher Gesamtimpuls null, nachher auch. **Maturafrage Surferin:** Sie (50 kg) springt vom Brett (9 kg), das Brett schießt mit 3 m/s nach hinten weg. Ihr Impuls nach vorne muss gleich groß sein: 50 · v = 9 · 3, also v = 27 : 50 = **0,54 m/s**. Genauso: Rakete und Gas, Gewehr und Kugel, Boot und Person, die nach vorne geht.""")

A('Übung 1: Impuls und Erhaltung', ['ph1-im-bodycheck-mc', 'ph1-im-surferin', 'ph1-im-luecke'])

T('Elastisch oder unelastisch?', """Bei **jedem** Stoß bleiben Impuls und Gesamtenergie erhalten. Der Unterschied liegt in der Bewegungsenergie:

| | elastisch | unelastisch |
| E_kin | bleibt erhalten | teils Wärme, Verformung |
| Beispiele | Billard, Münzen | Unfall, Knete, Fangen |
| gleiche Massen, einer ruht | Stoßender bleibt stehen | beide halb so schnell |
| kleben zusammen | | v′ = m₁v₁ / (m₁ + m₂) |

**Münzen** (Maturafrage): Gleich schwere Münzen tauschen beim fast elastischen Stoß ihre Geschwindigkeit: Die stoßende bleibt liegen. Trifft eine schwere eine leichte, fliegt die leichte schneller weg als die schwere war, und die schwere rollt langsamer weiter.

**Maturafrage Auffahrunfall:** Kleinbus (2650 kg, 40 km/h) fährt auf einen stehenden Kleinwagen (1050 kg) auf, die Wracks verkeilen sich (völlig unelastisch).

~ v′ = 2650 · 40 / (2650 + 1050) = 106 000 / 3700 ≈ 28,6 km/h

Der Bus wird nur um 11,4 km/h langsamer, der Kleinwagen von 0 auf 28,6 km/h beschleunigt. Für die Insassen zählt die **Geschwindigkeitsänderung**, und die ist im leichten Auto zweieinhalbmal so groß.

> **Kraftstoß:** Die Impulsänderung ist Kraft mal Zeit:
> ~ F · Δt = Δp
> Dieselbe Impulsänderung mit längerer Zeit heißt kleinere Kraft: Airbag, Knautschzone, Fangen mit nachgebenden Händen, Knie beugen beim Landen.

**Stellung nehmen:** „In einem großen, schweren Auto bin ich sicherer.“ Stimmt das für dich, für die anderen, für beide? Argumentiere mit der Impulserhaltung und dem Kraftstoß.""")

A('Übung 2: Stöße', ['ph1-im-kleinbus-tab', 'ph1-im-muenzen-mc', 'ph1-im-airbag'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Impuls | p = m · v, Vektor, kg·m/s |
> | Impulserhaltung | Gesamtimpuls vorher = nachher (abgeschlossenes System) |
> | Rückstoß | aus der Ruhe: gleich große Impulse in Gegenrichtung (Rakete, Surferin) |
> | elastisch | Bewegungsenergie bleibt; gleiche Massen tauschen die Geschwindigkeit |
> | unelastisch | Teil der Bewegungsenergie wird Wärme; zusammen: v′ = m₁v₁ / (m₁ + m₂) |
> | Kraftstoß | F · Δt = Δp; längere Zeit, kleinere Kraft (Airbag, Knautschzone) |

**Rückblick:** Bodycheck: Hättest du am Anfang auf den schweren Spieler getippt? Erkläre in einem Satz, warum beim Stoß der Impuls zählt und nicht die Masse allein.

**Weiter:** Was ist der Impuls einer Drehung? Lernpfad [[Lernpfad: Kreisbewegung und Drehimpuls]].""")

A('Selbsttest', ['ph1-im-st-tormann', 'ph1-im-st-stoss-mc', 'ph1-im-st-stellung-mc'])

PF('impuls', 'Impuls und Stöße',
   'Impuls, Impulserhaltung und Rückstoß an der Luftkissenbahn, Surferin, Münzen und Auffahrunfall aus den Maturafragen, Kraftstoß und Airbag.',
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

**Kettenkarussell** (Reflexionsfrage): r = 36 m, T = 10 s. Frequenz f = 0,1 Hz, Winkelgeschwindigkeit ω = 6,28 : 10 = 0,63 rad/s, Bahngeschwindigkeit v = 36 · 0,63 = **22,6 m/s** (81 km/h). Ganz innen bei r = 3 m ist ω gleich, aber v nur 1,9 m/s: **Alle haben dieselbe Winkelgeschwindigkeit, außen ist man schneller.**""")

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

**Hammerwerferin** (Skriptum): 4 kg, r = 1,8 m, v = 27 m/s. F_Z = 4 · 27² : 1,8 = **1620 N**, so viel wie 162 kg tragen.""")

A('Übung 1: Kreisbewegung', ['d-frequenz', 'ph1-ro-karussell-tab', 'ph1-ro-kurve-mc'])

T('Pirouette: der Drehimpuls', """**Eine Eiskunstläuferin dreht sich mit ausgestreckten Armen. Dann zieht sie die Arme an den Körper.** Was passiert mit ihrer Drehung? Probiere es mit Mia.

[[Animation pirouette]]

[[Klick]]

Sie dreht sich **schneller**, ohne dass jemand sie anschiebt. Bei Drehungen ist nicht nur die Masse wichtig, sondern auch, **wie weit sie von der Achse entfernt** ist.

> **Trägheitsmoment:**
> ~ J = m₁ · r₁² + m₂ · r₂² + …
> Einheit kg·m². Je weiter die Masse von der Drehachse weg ist, desto schwerer lässt sich der Körper in Drehung versetzen oder abbremsen. Rotationsenergie: E_rot = J · ω² / 2 (wie E_kin = m · v² / 2, nur mit J statt m und ω statt v).

> **Drehimpuls und Drehimpulserhaltung:**
> ~ L = J · ω
> Solange von außen kein Drehmoment wirkt, bleibt L erhalten: J · ω = J′ · ω′. **Kleineres Trägheitsmoment, schnellere Drehung.**

Mia mit ausgestreckten Armen: J = 3 kg·m², ω = 2 rad/s, also L = 6 kg·m²/s. Arme angezogen: J = 1 kg·m², daher ω′ = 6 : 1 = **6 rad/s**, dreimal so schnell. (Ihre Rotationsenergie steigt dabei von 6 J auf 18 J. Die Arbeit dafür leisten ihre Muskeln beim Anziehen der Arme gegen die „Fliehkraft“.)

**Salto** (Maturafrage): Gehockt ist J klein, der Turmspringer dreht schnell und schafft mehrere Salti. **Gestreckt** ist J groß, die Drehung langsam, man braucht mehr Höhe oder mehr Drehimpuls vom Absprung. Deshalb werden gestreckte Salti höher bewertet. Kurz vor dem Eintauchen streckt er sich: Die Drehung wird langsam, er taucht gerade ein.

**Entstehung des Sonnensystems** (Maturafrage): Eine riesige, langsam rotierende Gaswolke zieht sich durch die Gravitation zusammen. J wird kleiner, also rotiert sie immer schneller. Die Fliehwirkung drückt das Gas in eine **Scheibe** senkrecht zur Drehachse, in der sich die Planeten bilden. Darum kreisen alle Planeten in derselben Ebene und im selben Drehsinn.

**Zylinderrennen:** Ein Vollzylinder und ein Hohlzylinder rollen eine Rampe hinunter. Der **Vollzylinder gewinnt**, auch wenn er schwerer ist: Seine Masse sitzt näher an der Achse, das Trägheitsmoment ist kleiner, weniger Energie steckt in der Drehung und mehr in der Fahrt.""")

A('Übung 2: Drehimpuls', ['d-eislauf', 'ph1-ro-pirouette-tab', 'ph1-ro-salto-mc'])

T('Das Wichtigste auf einen Blick', """Translation und Rotation gehorchen denselben Gesetzen, nur mit anderen Größen:

> | geradlinig | Drehung |
> | Weg s | Winkel φ (rad) |
> | Geschwindigkeit v | ω = 2π/T, v = r · ω |
> | Masse m | Trägheitsmoment J = Σ m · r² |
> | Kraft F | Drehmoment M = F · r |
> | Impuls p = m · v | Drehimpuls L = J · ω |
> | E_kin = m · v²/2 | E_rot = J · ω²/2 |
> | Impulserhaltung | Drehimpulserhaltung (Pirouette, Salto) |

> **Zentripetalkraft** F_Z = m · v²/r zum Mittelpunkt, geliefert von Kette, Reibung oder Gravitation. Zentrifugalkraft ist eine Scheinkraft im mitdrehenden System.

**Rückblick:** Kette reißt: Was hättest du am Anfang gesagt? Welche Alltagsbeobachtung hat dich zu „nach außen“ verleitet, und wie erklärst du sie jetzt?""")

A('Selbsttest', ['ph1-ro-st-hammer', 'ph1-ro-st-sonnensystem-mc', 'ph1-ro-st-stellung-mc'])

PF('rotation', 'Kreisbewegung und Drehimpuls',
   'Kettenkarussell: Umlaufdauer, Frequenz, Winkel- und Bahngeschwindigkeit, Zentripetalkraft; Pirouette, Salto und Planetenscheibe mit Trägheitsmoment und Drehimpuls.',
   'Impuls und Drehbewegungen')
PK('rotation', 'Kreisbewegung und Drehimpuls', ['ph1-pk-ro-rad', 'ph1-pk-ro-zentri', 'ph1-pk-ro-faden-tab', 'ph1-pk-ro-zuord', 'ph1-pk-ro-zylinder-mc', 'ph1-pk-ro-mond', 'ph1-pk-ro-stellung-mc'], 'Impuls und Drehbewegungen')

PFADE, PAKETE = B.PFADE, B.PAKETE
