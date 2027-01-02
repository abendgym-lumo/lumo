"""Physik Modul 1, Themengebiet Himmelsmechanik: Lernpfade „Weltbilder und Kepler“ und „Gravitation und Satelliten“.
Fassung vom 31.12.2026: Animation → Zahlen → Formel, Werte und Rechnungen Zeile für Zeile, Zeichnungen, Übungen mit Diagrammen.
Aufgaben ph1-hm-*. Animationen marsschleife, keplerflaechen, kanonenberg, satelliten (ph500v.js).
Der Titel „Gravitation und Satelliten“ wird im Lernpfad „Kräfte im Alltag“ verlinkt."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# HIMMELSMECHANIK 1: Weltbilder und Kepler
# =====================================================================================================================
T('Warum läuft der Mars rückwärts?', """**Der Mars wandert über Wochen vor den Sternen dahin. Dann bleibt er stehen, läuft zurück und dreht wieder um. Bremst er wirklich ab?** Was glaubst du?

[[Animation marsschleife]]

[[Klick]]

Nein. Die Erde läuft innen und ist **schneller**. Während sie den Mars überholt, scheint er zurückzubleiben. Das kennst du vom Autofahren: Das langsame Auto neben dir scheint rückwärts zu fahren.

[[Klick]]

| | Erde | Mars |
| Bahn | [[+]] innen | [[+]] außen |
| ein Umlauf | [[+]] 1 Jahr | [[+]] 1,9 Jahre |
| Geschwindigkeit | [[+]] 30 km/s | [[+]] 24 km/s |""")

T('Zwei Weltbilder', """**Früher dachte man, die Erde steht in der Mitte. Wie hat man dann die Schleifen erklärt?**

[[Bild ph-weltbilder]]

| | geozentrisch | heliozentrisch |
| In der Mitte | [[+]] die Erde | [[+]] die Sonne |
| Wer? | [[+]] Aristoteles, Ptolemäus (um 150) | [[+]] Kopernikus (1543), Galilei, Kepler |
| Schleifen | [[+]] zusätzliche Hilfskreise (Epizykel) | [[+]] Überholen |

[[Klick]]

**Warum hat man umgedacht?** Galilei sah 1610 mit dem Fernrohr vier **Jupitermonde**. Sie kreisen nicht um die Erde. Also ist die Erde nicht der Mittelpunkt von allem.

[[Klick]]

Kopernikus nahm noch Kreise an. Die richtige Bahnform fand **Johannes Kepler**, 14 Jahre lang Mathematiker in Linz.""")

T('Keplers erstes und zweites Gesetz', """**Ein Komet läuft auf einer Ellipse um die Sonne. Wo ist er am schnellsten?** Was glaubst du?

[[Animation keplerflaechen]]

[[Klick]]

| | nahe bei der Sonne | weit weg |
| Abstand | [[+]] 1 AE | [[+]] 4 AE |
| Geschwindigkeit | [[+]] 38 km/s | [[+]] 9 km/s |
| Farbfläche | [[+]] kurz und breit | [[+]] lang und schmal |

1 AE (Astronomische Einheit) ist der Abstand Erde–Sonne, rund 150 Millionen km.

[[Klick]]

> **1. Kepler-Gesetz:** Planeten und Kometen laufen auf **Ellipsen**. In einem **Brennpunkt** steht die Sonne.
> [[Skizze ph-ellipse]]
> **2. Kepler-Gesetz (Flächensatz):** Die Linie von der Sonne zum Planeten überstreicht in gleichen Zeiten **gleich große Flächen**. Nahe bei der Sonne ist er schneller.""")

T('Warum wird der Komet schneller?', """**Niemand schiebt den Komet an. Warum wird er zur Sonne hin schneller und danach wieder langsamer?**

[[Klick]]

[[Bild ph-bahnkraft]]

| | Anziehung zeigt | Komet wird |
| Hinweg | [[+]] schräg nach vorne | [[+]] schneller |
| Rückweg | [[+]] schräg nach hinten | [[+]] langsamer |

Wie mit dem Fahrrad: zuerst bergab, dann bergauf.

[[Klick]]

**Jahreszeiten auf dem Mars:** Die Marsbahn ist deutlich elliptischer als unsere. Im Herbst (Nordhalbkugel) ist er der Sonne am nächsten.

| Mars | Dauer |
| Frühling | [[+]] 193 Marstage |
| Herbst | [[+]] 143 Marstage |

[[Klick]]

**Achtung:** Die Jahreszeiten selbst kommen von der **schrägen Achse**, nicht vom Abstand. Die Erde ist der Sonne Anfang Jänner am nächsten, mitten in unserem Winter.""")

A('Übung 1: Schleifen und Ellipsen', ['ph1-hm-schleife-mc', 'ph1-hm-komet-tab'])

T('Das dritte Kepler-Gesetz', """**Je weiter ein Planet von der Sonne weg ist, desto länger braucht er. Gibt es dafür eine Regel?** a ist die große Halbachse, T die Umlaufzeit.

| Planet | a in AE | T in Jahren | T² | a³ |
| Venus | 0,72 | 0,62 | [[+]] 0,38 | [[+]] 0,37 |
| Erde | 1 | 1 | [[+]] 1 | [[+]] 1 |
| Mars | 1,52 | 1,88 | [[+]] 3,5 | [[+]] 3,5 |
| Jupiter | 5,2 | 11,9 | [[+]] 141 | [[+]] 141 |

[[Klick]]

Die letzten beiden Spalten sind gleich.

[[Klick]]

> **3. Kepler-Gesetz:**
> ~ [[T² | a³]] = immer gleich
> Für alle Körper, die um dieselbe Sonne (oder denselben Planeten) kreisen. Mit T in **Jahren** und a in **AE** gilt bei unserer Sonne:
> ~ T² = a³
> **In Worten:** Je größer die Bahn, desto länger dauert ein Umlauf.

[[Klick]]

**Rechenbeispiel:** Ein Asteroid braucht 8 Jahre für einen Umlauf. Wie weit ist er von der Sonne weg?

~ a³ = T²
~ a³ = 8² = 64 | ∛
~ a = 4 AE

Er läuft zwischen Mars (1,5 AE) und Jupiter (5,2 AE).""")

A('Übung 2: Kepler-Gesetze', ['ph1-hm-ta-tab', 'ph1-hm-luecke'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Planetenschleife | die schnellere Erde überholt |
> | geozentrisch | Erde in der Mitte (Ptolemäus) |
> | heliozentrisch | Sonne in der Mitte (Kopernikus; Galileis Jupitermonde sprechen dafür) |
> | 1. Kepler-Gesetz | Ellipsen, Sonne im Brennpunkt |
> | 2. Kepler-Gesetz | gleiche Flächen in gleichen Zeiten: nah schnell, fern langsam |
> | 3. Kepler-Gesetz | [[T² | a³]] ist immer gleich; in Jahren und AE: T² = a³ |
> | Jahreszeiten | kommen von der schrägen Achse, nicht vom Abstand |

**Rückblick:** Die Marsschleife: Was hast du zuerst vermutet? Erkläre sie jetzt in zwei Sätzen mit dem Wort „überholen“.

**Weiter:** Kepler beschrieb, **wie** sich die Planeten bewegen. Newton erklärte, **warum**: [[Lernpfad: Gravitation und Satelliten]].""")

A('Selbsttest', ['ph1-hm-st-komet-mc', 'hm-kepler', 'ph1-hm-st-stellung-mc'])

PF('kepler', 'Weltbilder und Kepler',
   'Marsschleife und Überholen, geozentrisch und heliozentrisch, Keplers drei Gesetze mit einem Kometen, Jahreszeiten auf dem Mars.',
   'Himmelsmechanik')
PK('kepler', 'Weltbilder und Kepler', ['ph1-hm-marsherbst-mc', 'ph1-hm-saturnmonde-tab', 'ph1-hm-jupiter', 'ph1-hm-st-saturn', 'hm-licht', 'ph1-pk-hm-venus', 'ph1-pk-hm-halley-tab', 'ph1-pk-hm-zuord', 'ph1-pk-hm-ellipse-mc', 'ph1-pk-hm-luecke', 'ph1-pk-hm-stellung-mc'], 'Himmelsmechanik')

# =====================================================================================================================
# HIMMELSMECHANIK 2: Gravitation und Satelliten
# =====================================================================================================================
T('Warum fällt der Mond nicht herunter?', """**Der Apfel fällt vom Baum. Newton sagt: Dieselbe Kraft zieht auch am Mond. Warum fällt er dann nicht herunter?** Was glaubst du?

[[Klick]]

[[Bild ph-apfelmond]]

Er **fällt** ständig, nur fällt er immer daneben.

| Was wäre, wenn …? | Dann … |
| der Mond stehen bliebe | [[+]] würde er auf die Erde fallen |
| es keine Anziehung gäbe | [[+]] würde er geradeaus davonfliegen |
| beides zusammenwirkt | [[+]] läuft er im Kreis um die Erde |""")

T('Newtons Kanonenberg', """**Newton dachte sich eine Kanone auf einem sehr hohen Berg. Wie schnell muss die Kugel sein, damit sie nie mehr aufschlägt?** Probiere alle Geschwindigkeiten.

[[Animation kanonenberg]]

[[Klick]]

| Abschuss | Was passiert? |
| 5 km/s | [[+]] schlägt bald auf |
| 7 km/s | [[+]] kommt weiter, schlägt auf |
| 7,9 km/s | [[+]] Kreisbahn um die Erde |
| 9 km/s | [[+]] Ellipse |
| 11,2 km/s | [[+]] kommt nie zurück |

[[Klick]]

> **Kosmische Geschwindigkeiten (Erde):**
> | Name | Wert | Bedeutung |
> | erste | 7,9 km/s | Kreisbahn knapp über der Erde |
> | zweite | 11,2 km/s | entkommt der Erde für immer |""")

T('Wie stark ist die Anziehung?', """**Eine Raumfahrerin wiegt am Boden 720 N. Wie viel wiegt sie in doppelter und dreifacher Entfernung vom Erdmittelpunkt?** Was glaubst du: die Hälfte?

[[Klick]]

[[Bild ph-abstandgesetz]]

| Abstand | Gewichtskraft |
| 1 Erdradius | 720 N |
| 2 Erdradien | [[+]] [[720 | 4]] = 180 N |
| 3 Erdradien | [[+]] [[720 | 9]] = 80 N |

[[Klick]]

Doppelter Abstand: 2² = 4, also ein **Viertel**. Dreifacher Abstand: 3² = 9, also ein **Neuntel**.

[[Klick]]

> **Gravitationsgesetz (Newton 1687):** Je zwei Körper ziehen einander an.
> [[Skizze ph-gravi]]
> ~ F = G · [[M · m | r²]]
> | Zeichen | Bedeutung | Einheit |
> | F | Anziehungskraft | [F] = 1 N |
> | M, m | die beiden Massen | [m] = 1 kg |
> | r | Abstand der Mittelpunkte | [r] = 1 m |
> | G | Gravitationskonstante, 6,67 · 10⁻¹¹ | [G] = 1 N · m²/kg² |
> Beide Körper spüren **gleich viel** Kraft. Auch der Apfel zieht an der Erde.
> **In Worten:** Je größer die Massen und je kleiner der Abstand, desto stärker die Anziehung. Doppelter Abstand: nur ein Viertel der Kraft.""")

T('Cavendish wiegt die Erde', """**G ist winzig. Zwei Personen in 1 m Abstand ziehen einander nur mit 0,000 000 3 N an. Wie kann man so etwas messen?**

[[Klick]]

[[Bild ph-cavendish]]

Cavendish baute 1798 eine **Drehwaage**:

| Teil | Aufgabe |
| kleine Kugeln am Stab | [[+]] hängen an einem dünnen Draht und drehen sich ganz leicht |
| große Bleikugeln | [[+]] ziehen die kleinen an |
| Lichtstrahl auf der Skala | [[+]] macht die winzige Drehung sichtbar |

Damit kein Luftzug stört, las er die Skala mit einem Fernrohr von draußen ab.

[[Klick]]

**Jetzt kann man die Erde wiegen.** Das Gewicht eines Steins am Boden ist die Gravitationskraft:

~ m · g = G · [[M · m | R²]] | : m
~ g = [[G · M | R²]] | · R² : G
~ M = [[g · R² | G]]

[[Klick]]

> **Himmelskörper wiegen:** Aus g an der Oberfläche und dem Radius R folgt die Masse:
> ~ M = [[g · R² | G]]
> Erde: rund 6 · 10²⁴ kg. Mars: rund ein Neuntel davon.
> **In Worten:** Je stärker ein gleich großer Himmelskörper anzieht, desto mehr Masse hat er.""")

A('Übung 1: Gravitation', ['ph1-hm-gr-tab', 'ph1-hm-sonde-mc'])

T('Wie schnell ist ein Satellit?', """**Die ISS wiegt 400 Tonnen, ein kleiner Satellit nur 4 kg. Beide kreisen in derselben Höhe. Wer muss schneller sein?** Was glaubst du?

[[Klick]]

**Die Gravitation hält den Satelliten auf der Kreisbahn. Sie ist die Zentripetalkraft:**

~ F_Z = F_G
~ [[m · v² | r]] = G · [[M · m | r²]] | : m
~ [[v² | r]] = [[G · M | r²]] | · r
~ v² = [[G · M | r]]

[[Klick]]

Die Masse m des Satelliten hat sich weggekürzt. **Beide sind gleich schnell.**

[[Klick]]

> **Kreisbahn um einen Himmelskörper der Masse M:**
> ~ v = √([[G · M | r]])
> **In Worten:** Je weiter weg, desto **langsamer**. Die Masse des Satelliten ist egal.

[[Klick]]

**Schwerelos auf der ISS:**

| | Stimmt? |
| „In 400 km Höhe gibt es keine Schwerkraft.“ | [[+]] Nein, g ist dort noch 8,7 m/s². |
| „Alles fällt gemeinsam um die Erde.“ | [[+]] Ja. Nichts drückt gegen den Boden, darum schwebt alles. |""")

T('Der Fernsehsatellit steht still', """**Eine Satellitenschüssel zeigt immer auf denselben Punkt. Warum bewegt sich der Satellit nicht weg?**

[[Animation satelliten]]

[[Klick]]

Er braucht für eine Runde genau so lang wie die Erde für eine Drehung: 23 h 56 min. Dafür gibt es nur **eine** passende Höhe.

[[Klick]]

| Bahn | Höhe | Umlauf | v |
| ISS | [[+]] 400 km | [[+]] 92 min | [[+]] 7,7 km/s |
| GPS | [[+]] 20 200 km | [[+]] 12 h | [[+]] 3,9 km/s |
| geostationär | [[+]] 35 800 km | [[+]] 23 h 56 min | [[+]] 3,1 km/s |
| Mond | [[+]] 380 000 km | [[+]] 27 Tage | [[+]] 1,0 km/s |

[[Klick]]

> **Geostationär:** 35 800 km über dem **Äquator**, in Drehrichtung der Erde. Von der Erde aus scheint der Satellit stillzustehen.""")

T('Kein Satellitenfernsehen am Nordpol', """**In Kenia zeigt die Schüssel senkrecht nach oben, in Linz schräg nach Süden. Und am Nordpol?**

[[Klick]]

[[Bild ph-geostationaer]]

Am Pol liegt der Satellit **unter dem Horizont**.

[[Klick]]

**Könnte man einen Satelliten direkt über den Pol hängen?** Nein. Die Gravitation zieht zum Erdmittelpunkt, darum ist er der Mittelpunkt jeder Kreisbahn. Ein Satellit, der über dem Pol „stehen“ will, fällt herunter wie ein Stein.

[[Klick]]

**Auch die Sonne wackelt.** Jupiter zieht an der Sonne genauso stark wie sie an ihm. Beide kreisen um ihren **gemeinsamen Schwerpunkt**, er liegt knapp außerhalb der Sonne. So ein Wackeln verrät Planeten bei fernen Sternen.""")

A('Übung 2: Satelliten', ['ph1-hm-vr-tab', 'ph1-hm-pol-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Gravitationsgesetz | F = G · [[M · m | r²]]; doppelter Abstand, ein Viertel der Kraft |
> | G messen | Cavendish, Drehwaage (1798) |
> | Himmelskörper wiegen | M = [[g · R² | G]] |
> | Kreisbahn | Gravitation = Zentripetalkraft, v² = [[G · M | r]], unabhängig von m |
> | kosmische Geschwindigkeiten | 7,9 km/s Kreisbahn, 11,2 km/s Flucht |
> | schwerelos | alles fällt gemeinsam, die Schwerkraft ist noch da |
> | geostationär | 23 h 56 min, 35 800 km hoch, nur über dem Äquator |

**Rückblick:** Warum fällt der Mond nicht herunter? Antworte jetzt mit den Wörtern „fällt“ und „seitwärts“.""")

A('Selbsttest', ['hm-iss', 'ph1-hm-st-luecke', 'ph1-hm-st-stellung2-mc'])

PF('gravitation', 'Gravitation und Satelliten',
   'Apfel und Mond, Newtons Kanonenberg, Gravitationsgesetz, Cavendish wiegt die Erde, Kreisbahn, ISS und Schwerelosigkeit, geostationäre Satelliten.',
   'Himmelsmechanik')
PK('gravitation', 'Gravitation und Satelliten', ['ph1-hm-mondmasse-tab', 'ph1-hm-kraft', 'ph1-hm-iss-tab', 'ph1-hm-st-mond', 'hm-mond', 'ph1-pk-hm-hoehe', 'ph1-pk-hm-gps-tab', 'ph1-pk-hm-sonne', 'ph1-pk-hm-zuord2', 'ph1-pk-hm-flucht-mc', 'ph1-pk-hm-sonnenwackeln-mc'], 'Himmelsmechanik')

PFADE, PAKETE = B.PFADE, B.PAKETE
