"""Physik Modul 1, Themengebiet Kräfte: Lernpfade „Newtons Gesetze“ und „Kräfte im Alltag“ (30.12.2026).
Themenpool 2 (Newton'sche Gesetze und Kräfte; Maturafragen 2A Raumstation, Levis-Pferde, Gepard, Autofeder; 2B Masse, Gravitation).
Aufgaben: tools/physik_m1.js (ph1-nw-*, ph1-kr-*, ph1-pk-nw-*, ph1-pk-kr-*). Animationen kraftwagen, abstoss, feder, wippe (ph500.js)."""
from physik_pfade_lib import Bau
B = Bau(1)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# KRÄFTE 1: Newtons Gesetze (Trägheit, F = m · a, Wechselwirkung, Gleichgewicht)
# Fehlvorstellungen (Schecker, piko): Bewegung braucht dauernd Kraft; Kraft als mitgetragener Schwung; Kraft/Gegenkraft am selben Körper.
# =====================================================================================================================
T('Braucht Bewegung eine Kraft?', """**Ein Eishockey-Puck gleitet über das Eis, ein Auto rollt mit ausgekuppeltem Motor, eine Astronautin schwebt durch die Raumstation.** Was glaubst du: Braucht ein Körper eine Kraft, damit er in Bewegung **bleibt**?

> **Mini-Experiment (1 Minute):** Leg ein Blatt Papier auf den Tisch, stell ein Wasserglas darauf. Zieh das Blatt ruckartig weg. Was macht das Glas? (Langsam ziehen: Das Glas fährt mit. Warum?)

[[Klick]]

Zweitausend Jahre lang dachte man mit Aristoteles: Ja, ohne Kraft bleibt alles stehen. Galilei und Newton erkannten: **Nein.** Der Puck wird nur langsamer, weil die **Reibung** ihn bremst. Ohne Reibung würde er ewig gleichförmig weitergleiten. Das Glas bleibt stehen, weil es seine Bewegung (Ruhe) beibehält, solange das Papier es nur kurz und schwach mitnimmt.

> **1. Newtonsches Gesetz (Trägheitssatz):** Ein Körper bleibt in Ruhe oder bewegt sich geradlinig gleichförmig weiter, solange keine resultierende Kraft auf ihn wirkt.
> **Trägheit** ist die Eigenschaft jedes Körpers, sich gegen eine Änderung seiner Bewegung zu wehren. Das Maß dafür ist seine **Masse**.

Trägheit im Alltag: Beim Bremsen fliegst du nach vorne, weil **du** dich geradlinig weiterbewegst und das Auto darunter langsamer wird. Deshalb Sicherheitsgurt und Kopfstütze. Beim Festklopfen eines Hammerkopfs schlägt man den Stiel auf den Boden: Der Stiel stoppt, der schwere Kopf will weiter und rutscht fest.""")

T('Messstation: Kraft, Masse und Beschleunigung', """**Wovon hängt es ab, wie stark ein Körper beschleunigt wird?** Miss es selbst.

[[Animation kraftwagen]]

**So gehst du vor:** Stell F = 1 N und m = 1 kg ein, starte und lies die Zeit bis zur Lichtschranke bei 1 m ab. Rechne a = 2 · s / t² (das ist s = a · t²/2 umgestellt). Dann: **doppelte Kraft** (2 N), dann **doppelte Masse** (2 kg, F = 1 N). Trag ein:

| Kraft F | Masse m | Zeit für 1 m | a |
| 1 N | 1 kg | 1,41 s | 1 m/s² |
| 2 N | 1 kg | 1,00 s | 2 m/s² |
| 1 N | 2 kg | 2,00 s | 0,5 m/s² |

[[Klick]]

Doppelte Kraft: doppelte Beschleunigung. Doppelte Masse: halbe Beschleunigung. Zusammen:

> **2. Newtonsches Gesetz (dynamisches Grundgesetz):**
> ~ F = m · a
> Kraft in Newton (N), Masse in kg, Beschleunigung in m/s². **1 N** ist die Kraft, die 1 kg mit 1 m/s² beschleunigt: 1 N = 1 kg · m/s². Das ist ungefähr die Gewichtskraft einer Tafel Schokolade (100 g).

**Beispiel Gepard** (Maturafrage): 60 kg, von 0 auf 28 m/s in 8 s, also a = 28 : 8 = 3,5 m/s². Kraft: F = 60 · 3,5 = **210 N**. Zum Vergleich: Ein Auto (1200 kg) mit derselben Beschleunigung braucht 4200 N.

**Messunsicherheit:** Mit der Handstoppuhr liegst du leicht um 0,2 s daneben. Bei 1,41 s sind das 14 %, und weil t im Quadrat steht, wird a um fast 30 % falsch. Deshalb misst man mit Lichtschranken oder über eine längere Strecke.""")

A('Übung 1: Trägheit und F = m · a', ['ph1-nw-puck-mc', 'k-newton', 'ph1-nw-gepard-tab'])

T('Kräfte treten immer paarweise auf', """**Maturafrage:** Du schwebst in der Raumstation und drückst dich von einem doppelt so schweren Kollegen ab. Fliegt ihr gleich schnell auseinander? Was glaubst du?

[[Animation abstoss]]

**Probiere:** Stell Mia auf 60 kg (gleich schwer wie Tom), dann auf 120 kg, dann auf 30 kg. Wer fliegt schneller weg?

[[Klick]]

Die Kraft, mit der Tom Mia wegdrückt, ist **genauso groß** wie die Kraft, mit der Mia Tom wegdrückt (auch wenn nur einer aktiv drückt). Die doppelte Masse bekommt mit derselben Kraft die **halbe Beschleunigung** und fliegt halb so schnell weg. Du wirst also doppelt so schnell wie der Kollege.

> **3. Newtonsches Gesetz (Wechselwirkungsgesetz, „actio = reactio“):** Übt Körper A auf Körper B eine Kraft aus, so übt B auf A eine gleich große, entgegengesetzte Kraft aus. Die beiden Kräfte greifen an **verschiedenen** Körpern an.

**Rückstoß:** Die Rakete stößt Gas nach hinten aus, das Gas drückt die Rakete nach vorne. Beim Gehen drückst du den Boden nach hinten, der Boden schiebt dich nach vorne (auf Eis klappt das schlecht). Beim Schwimmen drückst du Wasser nach hinten.

**Die Levis-Pferde** (Maturafrage): Zwei Pferde ziehen an einer Hose. Macht es einen Unterschied, wenn nur ein Pferd zieht und die Hose an einem Pflock hängt? **Nein.** Der Pflock zieht mit genau der Kraft zurück, mit der das Pferd zieht, genauso wie das zweite Pferd. Die Hose spürt in beiden Fällen dieselbe Spannung.

**Typischer Einwand:** „Wenn Kraft und Gegenkraft immer gleich groß sind, warum bewegt sich dann überhaupt etwas?“ Weil sie an verschiedenen Körpern angreifen: Auf Mia wirkt nur Toms Kraft, auf Tom nur Mias. Keiner spürt beide.""")

A('Übung 2: Wechselwirkung', ['ph1-nw-raumstation-mc', 'ph1-nw-pferde-mc', 'k-wechsel'])

T('Kräfte addieren: das Gleichgewicht', """Kraft ist ein **Vektor**: Sie hat Betrag und Richtung. Wirken mehrere Kräfte auf einen Körper, zählt nur ihre Summe, die **resultierende Kraft**.

[[Bild ph-kraftaddition]]

> **Gleichgewicht:** Ist die resultierende Kraft null, so ist auch die Beschleunigung null. Der Körper bleibt in Ruhe (**statisches Gleichgewicht**: Buch auf dem Tisch, Gewichtskraft und Stützkraft des Tisches) oder bewegt sich gleichförmig weiter (**dynamisches Gleichgewicht**: Fallschirmspringer mit Endgeschwindigkeit, Auto bei konstantem Tempo: Motorkraft = Reibung + Luftwiderstand).

**Achtung, zwei verschiedene Dinge:** Kräfte im Gleichgewicht wirken auf **denselben** Körper (Buch: Gewichtskraft und Stützkraft). Kraft und Gegenkraft wirken auf **verschiedene** Körper (Buch drückt Tisch, Tisch drückt Buch).

**Fallschirmsprung in Kräften** (Reflexionsfrage): Nach dem Absprung ist die Gewichtskraft größer als der Luftwiderstand, die Springerin wird schneller. Der Luftwiderstand wächst, bis er gleich groß ist: Endgeschwindigkeit (rund 50 m/s), a = 0. Schirm auf: Der Luftwiderstand ist jetzt größer als die Gewichtskraft, sie wird gebremst, bis bei rund 5 m/s wieder Gleichgewicht herrscht.

**Stellung nehmen:** „Bei Tempo 30 brauche ich keinen Gurt.“ Rechne nach: 30 km/h sind 8,3 m/s. Beim Aufprall bleibt das Auto stehen, du fliegst wegen deiner Trägheit mit 8,3 m/s weiter, bis dich Lenkrad oder Scheibe stoppen. Das entspricht einem Sturz aus 3,5 m Höhe (erster Stock). Was antwortest du? Nenne das Newtonsche Gesetz, das dahintersteckt.""")

A('Übung 3: Gleichgewicht und Bremsen', ['ph1-nw-gleichgewicht-luecke', 'ph1-nw-fallschirm-mc', 'ph1-nw-bremskraft'])

T('Das Wichtigste auf einen Blick', """> | Gesetz | Das Wichtigste |
> | 1. Trägheit | ohne resultierende Kraft: Ruhe oder gleichförmig geradlinig weiter; Maß ist die Masse |
> | 2. Grundgesetz | F = m · a; 1 N = 1 kg · m/s²; doppelte Kraft, doppelte Beschleunigung |
> | 3. Wechselwirkung | Kraft und Gegenkraft gleich groß, entgegengesetzt, an zwei Körpern; Rückstoß |
> | Gleichgewicht | resultierende Kraft null, a = 0: Ruhe oder konstantes Tempo |
> | Messen | a = 2 · s / t², Zeitfehler zählt doppelt, Lichtschranke statt Handstoppuhr |

**Rückblick:** Am Anfang ging es um den Puck. Hättest du vorher gesagt, dass er eine Kraft braucht, um weiterzugleiten? Formuliere in einem Satz, was sich an deiner Vorstellung geändert hat.

**Weiter:** Welche Kräfte gibt es überhaupt, und wie misst man sie? Lernpfad [[Lernpfad: Kräfte im Alltag]].""")

A('Selbsttest', ['ph1-nw-st-tischtuch-mc', 'ph1-nw-st-zug-tab', 'ph1-nw-st-gurt-mc'])

PF('newton', 'Newtons Gesetze',
   'Trägheit, F = m · a und Wechselwirkung, mit Messstation am Wagen, Abstoßen auf dem Eis, Gepard und Levis-Pferden aus den Maturafragen.',
   'Kräfte')
PK('newton', 'Newtons Gesetze', ['k-traegheit', 'ph1-pk-nw-rad', 'ph1-pk-nw-luecke', 'ph1-pk-nw-rakete-mc', 'ph1-pk-nw-lift-klick', 'ph1-pk-nw-tab', 'ph1-pk-nw-stellung-mc'], 'Kräfte')

# =====================================================================================================================
# KRÄFTE 2: Kräfte im Alltag (Gewichtskraft, Federkraft, Zerlegung, Reibung, Drehmoment, Grundkräfte)
# =====================================================================================================================
T('Masse und Gewicht', """**Auf dem Mond „wiegt“ eine Astronautin nur ein Sechstel.** Hat sie dort auch nur ein Sechstel ihrer Masse? Was glaubst du?

[[Klick]]

Nein. Die **Masse** (in kg) ist eine Eigenschaft des Körpers und überall gleich: Sie sagt, wie träge er ist und wie stark er von anderen Massen angezogen wird (träge und schwere Masse). Die **Gewichtskraft** (in N) ist die Kraft, mit der ein Himmelskörper an ihr zieht. Sie hängt vom Ort ab.

> **Gewichtskraft:**
> ~ F_G = m · g
> mit dem **Ortsfaktor** g ≈ 10 N/kg auf der Erde (genauer 9,81 N/kg; das ist dieselbe Zahl wie die Fallbeschleunigung 9,81 m/s²). Mond: 1,6 N/kg. Eine Person mit 70 kg wiegt auf der Erde 700 N, am Mond 112 N, hat aber überall 70 kg.

**Was misst eine Waage?** Eine Personenwaage misst eine Kraft (sie wird zusammengedrückt) und rechnet in kg um, als wäre sie auf der Erde. Am Mond zeigt sie 12 kg an, obwohl die Masse 70 kg ist. In der Schwerelosigkeit zeigt sie null. Dort misst man die Masse über die **Trägheit**: Die Astronautin schwingt auf einem Federsitz, je größer die Masse, desto langsamer die Schwingung (Astronautenwaage).

> **Mini-Experiment:** Ein Gummiband und ein Schlüsselbund sind ein Kraftmesser. Häng einen Schlüssel dran, zwei, drei: Miss die Dehnung mit dem Lineal. Wächst sie gleichmäßig?""")

T('Messstation: die Feder als Kraftmesser', """**Wie hängt die Dehnung einer Feder von der Kraft ab?** Miss es.

[[Animation feder]]

**So gehst du vor:** Häng 100 g, 200 g, 300 g, 400 g und 500 g an und trag jeweils den Messwert ein. Blende dann das F-x-Diagramm ein. Was siehst du?

[[Klick]]

Alle Punkte liegen auf einer **Geraden durch den Ursprung**: Doppelte Kraft, doppelte Dehnung. Der Quotient F / x ist konstant, bei der weichen Feder 1 N : 5 cm = 20 N/m.

> **Federkraft (Hookesches Gesetz):**
> ~ F = k · x
> k heißt **Federkonstante** (Federhärte) in N/m, x ist die Verlängerung. Die Feder zieht der Dehnung entgegen, deshalb schreibt man auch F = −k · x. Das gilt nur, solange die Feder nicht überdehnt wird.

Mit dieser Geraden wird aus einer Feder ein **Kraftmesser**: Skala in Newton statt in Zentimetern. Jede Personenwaage, jede Küchenwaage arbeitet so.

**Beispiel Autofeder** (Maturafrage): Ein Schüler (40 kg, also 400 N) drückt eine ausgebaute Autofeder 2 cm zusammen. k = 400 N : 0,02 m = **20 000 N/m**. Vier solche Federn tragen ein Auto. Wird es mit 480 kg beladen, trägt jede Feder 120 kg = 1200 N mehr und gibt um 1200 : 20 000 = 0,06 m = **6 cm** nach.

**Messunsicherheit:** Am Maßstab liest du auf etwa 0,2 cm genau ab. Bei 5 cm Dehnung sind das 4 %, bei 25 cm nur noch 0,8 %. Deshalb nimmt man zum Bestimmen von k möglichst große Massen (ohne die Feder zu überdehnen) oder die Steigung der Geraden durch alle Punkte.""")

A('Übung 1: Gewicht und Feder', ['k-luecke', 'ph1-kr-feder-tab', 'k-mond'])

T('Kräfte zerlegen: schiefe Ebene und Reibung', """Genauso wie man zwei Kräfte zu einer zusammensetzt, kann man eine Kraft in zwei Teile **zerlegen**. Das braucht man auf jeder Rampe, Skipiste und Straße mit Gefälle.

[[Bild ph-hang]]

Nur die **Hangabtriebskraft** F_H beschleunigt den Schlitten bergab. Die **Normalkraft** F_N drückt ihn auf die Unterlage, und von ihr hängt die Reibung ab. Je steiler, desto größer F_H und desto kleiner F_N: Der Schlitten wird schneller **und** hat weniger Halt.

> **Reibungskraft:**
> ~ F_R = μ · F_N
> μ („mü“) ist die **Reibungszahl**, sie hängt von den beiden Oberflächen ab. **Haftreibung** (nichts rutscht) ist größer als **Gleitreibung** (es rutscht), und **Rollreibung** ist viel kleiner als beide.

| Reifen auf | Asphalt trocken | Asphalt nass | Schnee | Eis |
| μ | 0,8 | 0,5 | 0,2 | 0,1 |

Reibung ist oft **störend** (Maschinen, Luftwiderstand, Energieverlust), aber ohne sie geht nichts: Gehen, Bremsen, Lenken, ein Knoten, eine Schraube, alles funktioniert nur mit Reibung. ABS verhindert, dass die Räder blockieren, weil rollende Reifen (Haftreibung) besser bremsen als rutschende (Gleitreibung).

**Beispiel:** Eine Kiste (50 kg) wird über den Boden gezogen, μ = 0,4. F_N = F_G = 500 N, also F_R = 0,4 · 500 = **200 N**. Mehr braucht man nicht, um sie gleichförmig zu ziehen, egal wie schnell.""")

A('Übung 2: Hang und Reibung', ['ph1-kr-hang-mc', 'ph1-kr-reibung', 'ph1-kr-reibung-luecke'])

T('Drehmoment: die Wippe', """**Tom (40 kg) sitzt 1,5 m von der Mitte. Wo muss die schwerere Mia (60 kg) sitzen, damit die Wippe waagrecht bleibt?** Was glaubst du?

[[Animation wippe]]

**Probiere:** Mia 60 kg, Abstand verändern. Dann Mia 30 kg, dann 80 kg: Finde jeweils den Abstand, bei dem Gleichgewicht herrscht.

[[Klick]]

Ob sich etwas dreht, entscheidet nicht die Kraft allein, sondern Kraft mal Hebelarm: das **Drehmoment**.

> **Drehmoment:**
> ~ M = F · r
> F ist die Kraft, r der Abstand ihrer Wirkungslinie von der Drehachse (Hebelarm), Einheit N·m. **Gleichgewicht**, wenn das Drehmoment links gleich dem Drehmoment rechts ist (Hebelgesetz): F₁ · r₁ = F₂ · r₂.

Tom: 400 N · 1,5 m = 600 N·m. Mia mit 600 N muss also bei 1 m sitzen, mit 300 N bei 2 m, mit 800 N bei 0,75 m.

**Im Alltag:** Türgriff möglichst weit weg von den Angeln, langer Schraubenschlüssel, Schubkarre, Nussknacker, Flaschenöffner. Immer dasselbe: kleine Kraft mal langer Hebelarm statt großer Kraft mal kurzem.

**Statisches Gleichgewicht** heißt: Summe der Kräfte null (sonst würde die Wippe wegfliegen) **und** Summe der Drehmomente null (sonst würde sie sich drehen).""")

T('Gravitation, Coulomb und die vier Grundkräfte', """Alle Kräfte, die du kennst, lassen sich auf wenige **Grundkräfte** zurückführen. Zwei davon haben fast dieselbe Formel:

| | Gravitation | Coulombkraft |
| Formel | G · m₁ · m₂ / r² | k · q₁ · q₂ / r² |
| zwischen | Massen | Ladungen |
| Richtung | nur anziehend | anziehend oder abstoßend |
| Stärke | extrem schwach | extrem stark |
| abschirmen | unmöglich | möglich (Käfig) |
| Reichweite | unendlich, 1/r² | unendlich, 1/r² |

**Warum spüren wir dann die Gravitation und nicht die viel stärkere elektrische Kraft?** Weil Materie insgesamt neutral ist: Plus und Minus heben sich auf. Massen heben sich nie auf, und die Erde hat sehr viel davon. Zwischen zwei Menschen in 1 m Abstand ist die Gravitationskraft kleiner als ein Millionstel Newton. Das Gravitationsgesetz, Cavendish und die Masse der Erde kommen im Lernpfad [[Lernpfad: Gravitation und Satelliten]].

> **Die vier Grundkräfte:**
> | Grundkraft | zuständig für |
> | Gravitation (Massen) | Fall, Planeten, Gezeiten |
> | elektromagnetische (Ladungen) | Atome, Chemie, Reibung, Feder, Licht |
> | starke (Reichweite 10⁻¹⁵ m) | Zusammenhalt des Atomkerns |
> | schwache (sehr kurze Reichweite) | Betazerfall, Fusion in der Sonne |

Federkraft, Reibung, Stützkraft, Muskelkraft: Alle Alltagskräfte außer dem Gewicht sind im Grunde **elektromagnetisch**, nämlich Kräfte zwischen den Elektronenhüllen der Atome.""")

A('Übung 3: Hebel und Grundkräfte', ['d-moment', 'd-wippe', 'ph1-kr-grundkraefte-zuord'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Masse | kg, überall gleich, Maß für Trägheit und Schwere |
> | Gewichtskraft | F_G = m · g, hängt vom Ort ab (Erde 10 N/kg, Mond 1,6 N/kg) |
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
PK('kraefte', 'Kräfte im Alltag', ['k-feder-graph', 'ph1-pk-kr-hooke', 'ph1-pk-kr-mars', 'ph1-pk-kr-reibung-mc', 'ph1-pk-kr-nuss', 'ph1-pk-kr-vergleich-zuord', 'ph1-pk-kr-klick'], 'Kräfte')

PFADE, PAKETE = B.PFADE, B.PAKETE
