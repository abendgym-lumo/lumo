"""Physik Modul 2, Themengebiet Elektromagnetismus: Lernpfade „Magnetfelder und Lorentzkraft“ und „Induktion, Generator und Stromnetz“.
Fassung vom 31.12.2026: Animation → Zahlen → Formel, Werte und Rechnungen Zeile für Zeile, Zeichnungen, Übungen mit Diagrammen.
Aufgaben ph2-em-* und ph2-in-*. Animationen nagelmagnet, oerstednadel, starthilfe, schrottmagnet, leiterschaukel, teilchenkreis,
magnetspule, stangefaehrt, kupferrohr, sinusdreh (ph500v.js)."""
from physik_pfade_lib import Bau
B = Bau(2)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# ELEKTROMAGNETISMUS 1: Magnetfelder und Lorentzkraft
# =====================================================================================================================
T('Vom Nagel zum Magneten', """**Tom streicht mit einem Magneten dreimal über einen Nagel. Danach hält der Nagel Büroklammern. Was hat sich im Nagel geändert?** Was glaubst du?

[[Animation nagelmagnet]]

[[Klick]]

| Zustand | Elementarmagnete |
| nicht magnetisch | [[+]] kreuz und quer |
| magnetisch | [[+]] alle in eine Richtung |
| nach dem Hammer | [[+]] wieder durcheinander |
| sehr heiß (768 °C) | [[+]] wieder durcheinander |

[[Klick]]

**Und wenn man einen Magneten zerbricht?** Jedes Stück hat wieder einen Nord- und einen Südpol.

[[Klick]]

> **Magnete:** Gleiche Pole stoßen einander ab, verschiedene ziehen einander an. Einzelne Pole gibt es nicht.
> | Eisen | Verhalten |
> | Weicheisen | verliert den Magnetismus sofort wieder |
> | Stahl | behält ihn |

[[Klick]]

**Mini-Experiment:** Mach es mit einer Stricknadel nach. Wie viele Büroklammern trägt sie?""")

T('Feldlinien', """**Kleine Kompassnadeln um einen Stabmagneten: Wohin zeigen sie?**

[[Klick]]

[[Bild ph-stabmagnet]]

| Wo? | Richtung der Feldlinien |
| außen | [[+]] vom Nordpol zum Südpol |
| innen | [[+]] vom Südpol zum Nordpol |
| dicht | [[+]] starkes Feld |

[[Klick]]

> **Magnetische Feldlinien** sind **geschlossen**. Sie zeigen, wohin der Nordpol einer Kompassnadel zeigt, und schneiden einander nie.

[[Klick]]

Zwischen den Schenkeln eines Hufeisenmagneten sind sie parallel und gleich dicht: ein **homogenes** Feld.""")

T('Warum zeigt der Kompass nach Norden?', """**Der Nordpol der Kompassnadel zeigt nach Norden. Liegt dort oben also ein magnetischer Nordpol?** Was glaubst du?

[[Klick]]

[[Bild ph-erdfeld]]

Nein! Verschiedene Pole ziehen einander an. Nahe dem geografischen Nordpol liegt ein magnetischer **Südpol**.

[[Klick]]

| Begriff | Bedeutung |
| Deklination | [[+]] Winkel zwischen Kompass-Nord und echtem Norden |
| Inklination | [[+]] Neigung der Feldlinien gegen den Boden |
| am Äquator | [[+]] 0° |
| in Linz | [[+]] 64° |
| am magnetischen Pol | [[+]] 90° |
| Stärke in Österreich | [[+]] rund 50 µT |

Das ist schwach. Zugvögeln und Meeresschildkröten reicht es als Kompass.""")

T('Strom macht ein Magnetfeld', """**1820 legte Hans Christian Oersted einen Draht neben einen Kompass und schaltete den Strom ein. Was passierte?** Was glaubst du?

[[Animation oerstednadel]]

[[Klick]]

| Strom | Kompassnadeln |
| aus | [[+]] zeigen nach Norden |
| ein | [[+]] stehen im Kreis um den Draht |
| umgepolt | [[+]] stehen im Kreis, andersherum |

Elektrizität und Magnetismus gehören zusammen!

[[Klick]]

> **Rechte-Faust-Regel:**
> [[Skizze ph-faust]]
> Daumen in Richtung des Stroms (von + nach −), dann zeigen die gekrümmten Finger die Richtung der Feldlinien.""")

T('Wie stark ist das Feld?', """**Beim Starthilfegeben fließen 200 A durch das rote Kabel. Ein Handy misst das Magnetfeld.**

[[Animation starthilfe]]

[[Klick]]

| Abstand | Feld B |
| 10 cm | [[+]] 400 µT |
| 20 cm | [[+]] 200 µT |
| 40 cm | [[+]] 100 µT |
| 80 cm | [[+]] 50 µT |

[[Klick]]

Doppelter Abstand: **halbes** Feld. Bei der Coulombkraft war es ein Viertel.

[[Klick]]

**So rechnet man das aus:** 10 cm neben dem Kabel.

~ I = 200 A
~ r = 0,1 m
~ B = 2 · 10⁻⁷ · [[I | r]] [[+]] = 2 · 10⁻⁷ · [[200 | 0,1]] [[+]] = 4 · 10⁻⁴ T [[+]] = 400 µT

[[Klick]]

> **Feld eines geraden Drahts:**
> ~ B = [[μ₀ | 2π]] · [[I | r]]
> | Zeichen | Bedeutung | Einheit |
> | B | magnetische Flussdichte | [B] = 1 T (Tesla) |
> | I | Stromstärke | [I] = 1 A |
> | r | Abstand vom Draht | [r] = 1 m |
> [[μ₀ | 2π]] = 2 · 10⁻⁷ T·m/A
> **In Worten:** Doppelter Strom: doppeltes Feld. Doppelter Abstand: halbes Feld.

[[Klick]]

| Feld | Stärke |
| Erde | [[+]] 50 µT |
| Kühlschrankmagnet | [[+]] 5 mT |
| stärkster Dauermagnet | [[+]] 1 T |
| MRT im Krankenhaus | [[+]] 1,5 T bis 3 T |""")

A('Übung 1: Magnete und gerader Draht', ['ph2-em-erdfeld-mc', 'ph2-em-kabel-tab'])

T('Der Kran am Schrottplatz', """**Eine Spule mit 1000 Windungen, 20 cm lang, 2 A. Hebt sie ein Auto?** Was glaubst du?

[[Animation schrottmagnet]]

[[Klick]]

**Zahlenbeispiel** ohne Eisenkern:

~ [[N | l]] = [[1000 | 0,2 m]] [[+]] = 5000 Windungen pro Meter
~ I = 2 A
~ B = μ₀ · I · [[N | l]] [[+]] = 4π · 10⁻⁷ · 2 · 5000 [[+]] = 0,0126 T

[[Klick]]

| | Flussdichte | hebt |
| ohne Kern | [[+]] 0,0126 T | [[+]] keine Dose |
| mit Eisenkern (100-fach) | [[+]] 1,26 T | [[+]] ein Auto |

[[Klick]]

> **Magnetfeld einer langen Spule:**
> ~ B = μᵣ · μ₀ · I · [[N | l]]
> μᵣ sagt, wievielmal so stark der Kern das Feld macht: Luft 1, Eisen ab 100. Bei etwa 2 T sind alle Elementarmagnete ausgerichtet, mehr geht kaum.
> **In Worten:** Doppelter Strom oder doppelt so viele Windungen auf gleicher Länge: doppeltes Feld.

[[Klick]]

[[Bild ph-spulfeld]]

**Wo ist der Nordpol?** Finger der rechten Hand in Stromrichtung um die Spule legen: Der Daumen zeigt zum Nordpol.

[[Klick]]

Elektromagnete kann man **ausschalten**: Türöffner, Relais, Sicherungsautomat, MRT.""")

T('Das Magnetfeld drückt auf den Strom', """**Strom wirkt auf Magnete. Wirkt ein Magnet auch auf Strom?** Wir hängen einen Draht zwischen die Pole.

[[Animation leiterschaukel]]

[[Klick]]

| Strom | Kraft |
| 0 A | [[+]] 0 N |
| 5 A | [[+]] 0,3 N |
| 10 A | [[+]] 0,6 N |
| 20 A | [[+]] 1,2 N |

[[Klick]]

**Zahlenbeispiel E-Bike-Motor:** 10 cm Draht im Feld 0,6 T, 20 A.

~ B = 0,6 T
~ I = 20 A
~ l = 0,1 m
~ F = B · I · l [[+]] = 0,6 · 20 · 0,1 [[+]] = 1,2 N

Mit vielen Windungen reicht das für den Berg.

[[Klick]]

> **Lorentzkraft** auf einen Draht quer zum Feld:
> ~ F = B · I · l
> | Zeichen | Bedeutung | Einheit |
> | F | Kraft | [F] = 1 N |
> | B | magnetische Flussdichte | [B] = 1 N/(A · m) = 1 T (Tesla) |
> | I | Stromstärke | [I] = 1 A |
> | l | Länge des Drahts im Feld | [l] = 1 m |
> Sie steht quer zum Strom **und** quer zum Feld. Läuft der Draht entlang der Feldlinien, ist sie null.
> **In Worten:** Doppeltes Feld, doppelter Strom oder doppelte Länge im Feld: jedes Mal die doppelte Kraft.

[[Klick]]

[[Bild ph-uvw]]

**UVW-Regel, rechte Hand:**

| Finger | zeigt |
| Daumen | [[+]] **U**rsache: Strom I |
| Zeigefinger | [[+]] **V**ermittlung: Feld B |
| Mittelfinger | [[+]] **W**irkung: Kraft F |""")

T('Teilchen auf Kreisbahnen', """**Ein geladenes Teilchen fliegt quer durch ein Magnetfeld. Wird es schneller?** Was glaubst du?

[[Animation teilchenkreis]]

[[Klick]]

| | Kreis |
| doppelt so schnell | [[+]] doppelt so groß |
| doppeltes Feld | [[+]] halb so groß |

Schneller wird es nie: Die Kraft steht immer **quer** zur Bewegung.

[[Klick]]

Die Lorentzkraft ist hier die Zentripetalkraft:

~ Q · v · B = [[m · v² | r]]  | · r
~ Q · v · B · r = m · v²  | : (Q · v · B)
~ r = [[m · v | Q · B]]

[[Klick]]

> **Lorentzkraft auf ein Teilchen** quer zum Feld:
> ~ F = Q · v · B
> ~ r = [[m · v | Q · B]]
> **In Worten:** Doppelte Geschwindigkeit: doppelte Kraft und doppelter Radius. Doppeltes Feld: halber Radius.

[[Klick]]

**CERN:** Ein Proton fliegt fast mit Lichtgeschwindigkeit durch 8,3 T.

~ F = 1,6 · 10⁻¹⁹ · 3 · 10⁸ · 8,3 [[+]] = 4 · 10⁻¹⁰ N

Für ein Proton ist das riesig. Nur so bleibt es auf seiner 27 km langen Runde.""")

A('Übung 2: Lorentzkraft', ['ph2-em-kraft-tab', 'ph2-em-uvw-mc'])

T('Vom Kopfhörer bis zum Polarlicht', """**Wo arbeitet die Lorentzkraft?**

[[Klick]]

| Gerät | Was passiert? |
| Kopfhörer | [[+]] Spule im Magnetfeld zittert im Takt der Musik |
| Elektromotor | [[+]] Spule dreht sich; Strom wird jede halbe Drehung umgepolt |
| Teilchenbeschleuniger | [[+]] Magnete halten die Protonen auf der Kreisbahn |
| Massenspektrometer | [[+]] schwere Ionen fliegen größere Kreise |

[[Klick]]

**Polarlicht über Österreich, 11. Mai 2024:** Der Himmel leuchtete auch bei uns rot.

| Schritt | Was passiert? |
| 1. Sonnensturm | [[+]] Die Sonne schleudert geladene Teilchen weg. |
| 2. Erdfeld | [[+]] Die Lorentzkraft wickelt sie um die Feldlinien. |
| 3. Van-Allen-Gürtel | [[+]] Viele bleiben dort gefangen. |
| 4. Pole | [[+]] Andere rutschen entlang der Linien in die Luft. |
| 5. Leuchten | [[+]] Sauerstoff leuchtet grün und rot, Stickstoff blau. |

Das passiert in 100 bis 300 km Höhe. Je stärker der Sturm, desto weiter südlich sieht man es.

[[Klick]]

**Mini-Experiment:** Halte eine Kompass-App an dein Ladekabel und an einen Kopfhörer. Wie viele µT liest du ab?""")

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Magnete | N und S, keine einzelnen Pole; Elementarmagnete geordnet |
> | Feldlinien | geschlossen, außen von N nach S |
> | Erdfeld | magnetischer Südpol im Norden, rund 50 µT |
> | gerader Draht | B = [[μ₀ | 2π]] · [[I | r]]; Kreise, Rechte-Faust-Regel |
> | Spule | B = μᵣ · μ₀ · I · [[N | l]]; Eisenkern verstärkt |
> | Lorentzkraft | F = B · I · l und F = Q · v · B; UVW-Regel |
> | Kreisbahn | r = [[m · v | Q · B]] |

**Rückblick:** Welcher magnetische Pol liegt im Norden? Erkläre in einem Satz, warum es so sein muss.

**Weiter:** Strom macht ein Magnetfeld. Macht ein Magnetfeld auch Strom? [[Lernpfad: Induktion, Generator und Stromnetz]].""")

A('Selbsttest', ['ph2-em-st-kompass-mc', 'ph2-em-st-luecke', 'ph2-em-st-stellung-mc'])

PF('magnet', 'Magnetfelder und Lorentzkraft',
   'Nagel und Elementarmagnete, Feldlinien, Erdmagnetfeld, Strom macht Magnetfeld, Spule und Elektromagnet am Schrottplatz, Lorentzkraft, Kreisbahnen, Polarlicht.',
   'Elektromagnetismus')
PK('magnet', 'Magnetfelder und Lorentzkraft', ['ed-magnet', 'ed-motor', 'ph2-em-bim-tab', 'ph2-pk-em-leiter-tab', 'ph2-em-spule', 'ph2-pk-em-spule', 'ph2-em-motor-tab', 'ph2-pk-em-lorentz', 'ph2-pk-em-zuord', 'ph2-pk-em-polarlicht-mc', 'ph2-pk-em-stellung-mc'], 'Elektromagnetismus')

# =====================================================================================================================
# ELEKTROMAGNETISMUS 2: Induktion, Generator und Stromnetz
# =====================================================================================================================
T('Macht ein Magnetfeld Strom?', """**Ein starker Magnet liegt ruhig in einer Spule. Zeigt das Voltmeter etwas an?** Was glaubst du?

[[Animation magnetspule]]

[[Klick]]

| Magnet | Spannung |
| liegt still | [[+]] keine |
| fährt langsam hinein | [[+]] klein |
| fährt schnell hinein | [[+]] groß |
| fährt heraus | [[+]] andere Richtung |

[[Klick]]

Das fand Michael Faraday 1831, nach zehn Jahren Suche.

> **Induktion:** In einer Spule entsteht Spannung, **solange sich das Magnetfeld in ihr ändert**. Schnellere Änderung, stärkeres Feld, mehr Windungen: mehr Spannung.

[[Klick]]

Ob sich der Magnet bewegt oder die Spule, ist egal.

[[Klick]]

**Mini-Experiment:** Schüttel-Taschenlampe: Ein Magnet rutscht durch eine Spule. Siehst du ihn?""")

T('Eine Stange wird zur Batterie', """**Eine Metallstange fährt quer durch ein Magnetfeld. Was machen ihre freien Elektronen?**

[[Animation stangefaehrt]]

[[Klick]]

| Tempo | Spannung |
| 0 m/s | [[+]] 0 V |
| 1 m/s | [[+]] 0,1 V |
| 2 m/s | [[+]] 0,2 V |
| 4 m/s | [[+]] 0,4 V |

[[Klick]]

Die Lorentzkraft schiebt die Elektronen an ein Ende. Dort ist Minus, am anderen Ende Plus.

[[Klick]]

**Zahlenbeispiel:**

~ B = 0,5 T
~ l = 0,2 m
~ v = 4 m/s
~ U = B · l · v [[+]] = 0,5 · 0,2 · 4 [[+]] = 0,4 V

[[Klick]]

> **Bewegter Leiter** quer zum Feld:
> ~ U = B · l · v
> **In Worten:** Doppeltes Feld, doppelte Länge oder doppelte Geschwindigkeit: jedes Mal die doppelte Spannung.

[[Klick]]

**Flugzeug im Erdfeld:** 60 m Spannweite, 250 m/s.

~ U = 4 · 10⁻⁵ · 60 · 250 [[+]] = 0,6 V

So viel liegt zwischen den Flügelspitzen. Eine Lampe bringt das nicht zum Leuchten.""")

T('Der magnetische Fluss', """**Warum gibt es in der Spule nur bei einer Änderung Spannung?**

[[Klick]]

Zähle die Feldlinien, die durch die Spule gehen. Diese Zahl nennt man den **magnetischen Fluss** Φ („Phi“).

[[Klick]]

| | Fluss Φ | Spannung |
| Magnet kommt | [[+]] wird größer | [[+]] ja |
| Magnet liegt still | [[+]] bleibt gleich | [[+]] nein |
| Magnet geht | [[+]] wird kleiner | [[+]] ja, umgekehrt |

[[Klick]]

**Zahlenbeispiel:** Spule mit 100 Windungen. Der Fluss steigt in 0,5 s von 1 mWb auf 3 mWb.

~ ΔΦ = 3 mWb − 1 mWb [[+]] = 2 mWb = 0,002 Vs
~ Δt = 0,5 s
~ U = N · [[ΔΦ | Δt]] [[+]] = 100 · [[0,002 | 0,5]] [[+]] = 0,4 V

[[Klick]]

> **Induktionsgesetz:**
> ~ U = −N · [[ΔΦ | Δt]]
> | Zeichen | Bedeutung | Einheit |
> | U | induzierte Spannung | [U] = 1 V |
> | N | Zahl der Windungen | keine |
> | ΔΦ | Änderung des magnetischen Flusses | [ΔΦ] = 1 V · s = 1 Wb (Weber) |
> | Δt | dafür gebrauchte Zeit | [Δt] = 1 s |
> Das Minus steht für die Richtung. Mehr dazu im nächsten Schritt.
> **In Worten:** Gleiche Änderung des Flusses in der halben Zeit: doppelte Spannung. Doppelt so viele Windungen: auch doppelte Spannung.""")

T('Bremsen ohne Berührung', """**Ein Magnet fällt durch ein Plastikrohr und einer durch ein Kupferrohr. Kupfer ist nicht magnetisch. Welcher ist zuerst unten?** Was glaubst du?

[[Animation kupferrohr]]

[[Klick]]

| Rohr | Fallzeit |
| Plastik | [[+]] 0,45 s |
| Kupfer | [[+]] 4,9 s |

Der fallende Magnet induziert Ströme im Kupfer. Die sind selbst Magnete und halten ihn auf.

[[Klick]]

> **Lenzsche Regel:** Der Induktionsstrom wirkt immer seiner **Ursache entgegen**.

Das muss so sein: Elektrische Energie gibt es nicht gratis. Ein Generator geht schwerer, sobald man eine Lampe anschließt.

[[Klick]]

| Anwendung | Was passiert? |
| Wirbelstrombremse | [[+]] Freifallturm, ICE: Magnete bremsen ohne Abrieb |
| Induktionsherd | [[+]] Ströme im Topfboden machen den Topf heiß |
| Mikrofon | [[+]] Schall bewegt eine Spule, es entsteht Spannung |
| Trafo | [[+]] dünne Bleche verhindern störende Ringströme |""")

A('Übung 1: Induktion', ['ph2-in-fluss-tab', 'ed-lenz'])

T('Der Generator', """**Eine Spule dreht sich im Magnetfeld. Welche Spannung entsteht?**

[[Animation sinusdreh]]

[[Klick]]

[[Bild ph-spullage]]

| Seiten der Spule | Spannung |
| quer zu den Linien | [[+]] am größten |
| entlang der Linien | [[+]] null |
| nach einer halben Drehung | [[+]] andere Richtung |

[[Klick]]

> **Wechselspannung:** U schwingt wie ein Sinus.
> ~ U(t) = U_s · sin(ω · t)
> ~ U_s = N · B · A · ω  mit  ω = 2π · f
> **In Worten:** Doppelt so schnell gedreht: doppelte Frequenz **und** doppelte Spannung.

[[Klick]]

**Steckdose:**

| Größe | Wert |
| Frequenz f | [[+]] 50 Hz |
| Periodendauer T = [[1 | f]] | [[+]] 20 ms |
| Spitze U_s | [[+]] 325 V |
| wirkt wie Gleichspannung (Effektivwert) | [[+]] 230 V |

[[Klick]]

> | | Motor | Generator |
> | hinein | elektrische Energie | Bewegung |
> | heraus | Bewegung | elektrische Energie |
> | Physik | Lorentzkraft | Induktion |

Der Aufbau ist derselbe. Das E-Bike nutzt beides: Bergab wird der Motor zum Generator.""")

A('Übung 2: Wechselspannung', ['sn-netz-graph', 'ph2-in-dynamo-mc'])

T('Warum 380 000 Volt?', """**Vom Kraftwerk in die Steckdose:** Wozu hat die Freileitung eine so gefährlich hohe Spannung?

[[Klick]]

[[Bild ph-stromnetz]]

[[Klick]]

Die Leitung hat einen Widerstand und wird warm. Diese Leistung ist verloren:

~ P_V = R · I²

[[Klick]]

**Zahlenbeispiel:** 1 MW durch eine Leitung mit 10 Ω.

| | mit 10 kV | mit 100 kV |
| Strom I = [[P | U]] | [[+]] 100 A | [[+]] 10 A |
| Verlust R · I² | [[+]] 100 000 W | [[+]] 1000 W |
| in Prozent | [[+]] 10 % | [[+]] 0,1 % |

Zehnfache Spannung, ein **Hundertstel** Verlust.

[[Klick]]

> **Transformator:** ändert Wechselspannungen durch Induktion.
> [[Skizze ph-trafo]]
> ~ [[U₁ | U₂]] = [[N₁ | N₂]]
> **In Worten:** Die Seite mit mehr Windungen hat die größere Spannung: doppelt so viele Windungen, doppelte Spannung.

[[Klick]]

**Drehstrom:** Drei Spulen im Generator, um 120° versetzt, liefern drei Leitungen (Phasen).

| Anschluss | Spannung |
| Phase gegen Neutralleiter: Steckdose | [[+]] 230 V |
| Phase gegen Phase: Herd, Wallbox | [[+]] 400 V |""")

T('Gefahr Strom', """**Was ist gefährlich, die Spannung oder der Strom?** Was glaubst du?

[[Klick]]

Der Strom durch den Körper. Der Körper hat etwa 1000 Ω.

~ I = [[U | R]] [[+]] = [[230 V | 1000 Ω]] [[+]] = 0,23 A [[+]] = 230 mA

[[Klick]]

| Strom durch den Körper | Wirkung |
| 1 mA | [[+]] Kribbeln |
| 10 mA | [[+]] Muskelkrampf, Loslassen geht nicht |
| ab 30 mA | [[+]] Lebensgefahr, Herzkammerflimmern |

[[Klick]]

**Der FI-Schalter rettet Leben:** Er vergleicht, ob alles zurückkommt.

[[Bild ph-fi]]

| Schutz | schützt |
| Sicherung (16 A) | [[+]] die **Leitung** vor Überhitzung |
| FI-Schalter (30 mA) | [[+]] den **Menschen** |
| Schutzleiter (gelb-grün) | [[+]] leitet Strom vom Gehäuse zur Erde |""")

A('Übung 3: Stromnetz und Sicherheit', ['ph2-in-verlust-tab', 'sn-fi'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Induktion | Spannung nur, solange sich das Feld ändert; U = −N · [[ΔΦ | Δt]] |
> | bewegter Leiter | U = B · l · v |
> | Lenz | Induktionsstrom wirkt der Ursache entgegen |
> | Generator | U(t) = U_s · sin(ω · t); 50 Hz, 20 ms, 230 V |
> | Hochspannung | kleiner Strom, wenig Verlust: P_V = R · I² |
> | Transformator | [[U₁ | U₂]] = [[N₁ | N₂]], nur Wechselstrom |
> | Sicherheit | ab 30 mA gefährlich; FI schützt Menschen, Sicherung schützt Leitungen |

**Rückblick:** Der ruhende Magnet in der Spule: Welches Wort im Merksatz ist das wichtigste?

**Weiter:** Ein schwingender Strom macht ein schwingendes Feld, und das löst sich vom Draht: [[Lernpfad: Elektromagnetische Wellen und das Spektrum]].""")

A('Selbsttest', ['ph2-in-koerper-mc', 'ph2-in-st-luecke', 'ph2-in-st-stellung-mc'])

PF('induktion', 'Induktion, Generator und Stromnetz',
   'Magnet und Spule, bewegter Leiter, magnetischer Fluss, Lenzsche Regel am Kupferrohr, Generator und Wechselspannung, Hochspannung und Transformator, Gefahr Strom und FI-Schalter.',
   'Elektromagnetismus')
PK('induktion', 'Induktion, Generator und Stromnetz', ['ed-induktion', 'ph2-in-st-faraday-mc', 'ph2-in-stange-tab', 'ph2-pk-in-flugzeug', 'ph2-in-generator-tab', 'ph2-pk-in-generator-mc', 'ed-trafo', 'ph2-pk-in-verlust', 'ph2-pk-in-zuord', 'ph2-pk-in-luecke', 'ph2-pk-in-stellung-mc'], 'Elektromagnetismus')

PFADE, PAKETE = B.PFADE, B.PAKETE
