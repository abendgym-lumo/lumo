"""Physik Modul 2, Themengebiet Elektromagnetismus: Lernpfade „Magnetfelder und Lorentzkraft“ und „Induktion, Generator und Stromnetz“ (30.12.2026).
Aufgaben ph2-em-* und ph2-in-*. Animationen oersted, elektromagnet, lorentz, induktion, generator. Bilder ph-stabmagnet, ph-erdfeld, ph-uvw, ph-stromnetz."""
from physik_pfade_lib import Bau
B = Bau(2)
T, A, PF, PK = B.T, B.A, B.PF, B.PK

# =====================================================================================================================
# ELEKTROMAGNETISMUS 1: Magnetfelder und Lorentzkraft
# =====================================================================================================================
T('Warum zeigt der Kompass nach Norden?', """**Was glaubst du?** Der rote Nordpol der Kompassnadel zeigt nach Norden. Liegt dort oben in der Arktis also ein magnetischer **Nordpol**?

[[Klick]]

Nein. Ungleichnamige Pole ziehen einander an: Nahe dem geografischen Nordpol liegt ein magnetischer **Südpol**.

> **Magnetpole:** Gleichnamige Pole stoßen einander ab, ungleichnamige ziehen einander an. Die Kraft nimmt mit dem Abstand ab. **Einzelne Pole gibt es nicht:** Bricht man einen Stabmagneten durch, hat jedes Stück wieder Nord- und Südpol.

> **Mini-Experiment:** Büroklammern-Kette an einen Magneten hängen (magnetische Influenz: jede Klammer wird selbst zum Magneten). Eine Stricknadel mehrmals in dieselbe Richtung mit dem Magneten streichen: Sie wird magnetisch. Dann fallen lassen oder hämmern: Der Magnetismus ist großteils weg.

**Modell der Elementarmagnete:** Eisen, Nickel und Kobalt (ferromagnetisch) bestehen aus winzigen Elementarmagneten, in Bereichen schon gleich ausgerichtet (Weiß’sche Bezirke).

| Zustand | Elementarmagnete |
| unmagnetisch | ungeordnet, Wirkungen heben sich auf |
| magnetisiert | gleich ausgerichtet, Wirkungen addieren sich |
| Weicheisen | dreht leicht, verliert den Magnetismus sofort wieder |
| Stahl | behält die Ordnung: Restmagnetismus (Remanenz) |
| über 768 °C (Curie-Temperatur) | Ordnung zerstört, nicht mehr ferromagnetisch |

Streichen ordnet, Erschüttern und Erhitzen bringen die Unordnung zurück.""")

T('Feldlinien und das Magnetfeld der Erde', """**Das Magnetfeld sichtbar machen:** Eisenfeilspäne auf einem Blatt über dem Magneten reihen sich zu Linien, kleine Kompassnadeln zeigen die Richtung.

[[Bild ph-stabmagnet]]

> **Magnetische Feldlinien** verlaufen außen vom **Nord- zum Südpol** und sind **geschlossen** (im Inneren von S nach N). Ihre Richtung ist die Richtung des Nordpols einer Kompassnadel. Je **dichter** die Linien, desto stärker das Feld. Sie schneiden einander nie. Zwischen den Schenkeln eines Hufeisenmagneten sind sie parallel und gleich dicht: ein **homogenes** Feld.

[[Klick]]

**Die Erde ist ein Magnet:**

[[Bild ph-erdfeld]]

| Begriff | Bedeutung |
| Deklination | Winkel zwischen Kompass-Nord und geografisch Nord (Österreich: wenige Grad nach Osten) |
| Inklination | Neigung der Feldlinien gegen den Boden: Äquator 0°, magnetische Pole 90°, Linz etwa 64° |
| Stärke | etwa 50 µT (Mikrotesla): schwach, aber Kompass für Zugvögel und Meeresschildkröten |

Das Erdfeld schützt uns auch vor dem Sonnenwind, dazu später bei den Polarlichtern.""")

T('Experimentierstation: der Oersted-Versuch', """**1820 legte Hans Christian Oersted einen Draht über eine Kompassnadel.** Ohne Strom: nichts. Mit Strom: Die Nadel dreht sich quer. Zwei Gebiete, Elektrizität und Magnetismus, waren plötzlich eines.

[[Animation oersted]]

**So gehst du vor:** Strom auf 3 A, dann umpolen: Was machen die Nadeln? Lies den Ablenkwinkel am 2-cm-Ring und am 6-cm-Ring ab und trag beide ein. Bei welchem Strom zeigt die Nadel am 2-cm-Ring 45° (Leiterfeld gleich Erdfeld)?

[[Klick]]

> **Jeder elektrische Strom erzeugt ein Magnetfeld.** Um einen geraden Leiter verlaufen die Feldlinien kreisförmig. **Rechte-Faust-Regel:** Daumen in Stromrichtung (+ nach −), die gekrümmten Finger zeigen die Feldrichtung.
> ~ B = μ₀ · I / (2π · r)    mit μ₀ = 4π · 10⁻⁷ T·m/A, also μ₀/(2π) = 2 · 10⁻⁷ T·m/A
> B ist die **magnetische Flussdichte** in **Tesla (T)**. Doppelter Strom: doppeltes B. Dreifacher Abstand: ein Drittel.

| Magnetfeld | B |
| Neutronenstern | 10⁸ T |
| MRT im Krankenhaus | 1,5 bis 3 T |
| Neodym-Magnet | bis 1 T |
| Kühlschrankmagnet | 5 mT |
| Erdfeld in Österreich | 50 µT |
| unter einer 380-kV-Leitung | bis 20 µT |

**Beispiel Starthilfekabel:** Beim Starten fließen kurz 200 A. In 10 cm Abstand ist B = 2 · 10⁻⁷ · 200 : 0,1 = 4 · 10⁻⁴ T = **400 µT**, achtmal so viel wie das Erdfeld. Ein Kompass daneben spielt verrückt.""")

A('Übung 1: Magnete und gerader Leiter', ['ed-magnet', 'ph2-em-erdfeld-mc', 'ph2-em-bim-tab'])

T('Messstation: Spule und Elektromagnet', """**Ein Draht allein macht ein schwaches Feld.** Wickelt man ihn zu einer Spule, addieren sich die Felder der Windungen; im Inneren ist das Feld homogen. Ein Eisenkern verstärkt es um das Hundert- bis Tausendfache: der **Elektromagnet**.

[[Animation elektromagnet]]

**So gehst du vor:** Verdopple den Strom: Wie ändert sich B? Verdopple die Windungszahl. Dann den Eisenkern einschalten. Ab wann hilft mehr Strom nicht mehr (Sättigung)?

[[Klick]]

> **Magnetfeld einer langen Spule:**
> ~ B = μᵣ · μ₀ · I · N / l
> N/l ist die Wicklungsdichte (Windungen pro Meter). μᵣ (relative Permeabilität) sagt, um welchen Faktor der Kern das Feld verstärkt: Luft 1, Eisen 300 bis über 10 000. Ab etwa 2 T ist Eisen gesättigt.

**Beispiel Schrottplatz:** Der Hebemagnet am Kran hat eine 20 cm lange Spule mit 1000 Windungen, es fließen 2 A. N/l = 1000 : 0,2 m = 5000 /m. Ohne Kern: B = 4π · 10⁻⁷ · 2 · 5000 = 0,0126 T, das hebt keine Dose. Mit Eisenkern (μᵣ = 100): **1,26 T**, das hebt ein Auto. Strom aus, Auto fällt.

**Rechte-Hand-Regel (Spule):** Finger in Stromrichtung der Windungen, der Daumen zeigt zum Nordpol. Elektromagnete kann man ein- und ausschalten und regeln: Lasthebemagnet, Türöffner, Relais, Sicherungsautomat, MRT.""")

T('Messstation: die Lorentzkraft', """**Umgekehrt wirkt ein Magnetfeld auf Strom.** Eine Leiterschaukel zwischen den Polen eines Magneten schwingt zur Seite, sobald Strom fließt; umgepolt in die andere Richtung. Dieselbe Kraft wirkt auf jedes einzelne bewegte geladene Teilchen.

[[Animation lorentz]]

**So gehst du vor:** Leiterschaukel: Strom verdoppeln, Feld verdoppeln, umpolen. Elektron: Lies den Bahndurchmesser am Raster ab und vergleiche mit r = m·v/(e·B). Was passiert bei doppelter Geschwindigkeit, bei doppeltem Feld?

[[Klick]]

> **Lorentzkraft** (Strom bzw. Bewegung senkrecht zum Feld):
> ~ F = B · I · l        F = Q · v · B
> Sie steht senkrecht auf Strom- und Feldrichtung. Parallel zu den Feldlinien: keine Kraft.
> Einheit von B: 1 Tesla, 1 T = 1 N/(A·m).

[[Bild ph-uvw]]

**Kreisbahn:** Die Lorentzkraft steht immer senkrecht zur Bewegung, sie ändert nur die Richtung, nicht das Tempo. Sie ist die Zentripetalkraft: Q·v·B = m·v²/r, also **r = m·v/(Q·B)**. Schnelle und schwere Teilchen: große Kreise. Starkes Feld: enge Kreise.

**Beispiel E-Bike-Motor:** Ein 10 cm langer Draht, 20 A, B = 0,6 T: F = 0,6 · 20 · 0,1 = **1,2 N**. Mit vielen Windungen wird daraus genug Schub für den Berg. **Beispiel Teilchen:** Ein Proton im großen Beschleuniger am CERN fliegt fast mit Lichtgeschwindigkeit durch 8,3 T: F = 1,6 · 10⁻¹⁹ · 3 · 10⁸ · 8,3 = **4 · 10⁻¹⁰ N**, für ein Proton riesig.""")

A('Übung 2: Spule und Lorentzkraft', ['ph2-em-spule', 'ph2-em-motor-tab', 'ph2-em-uvw-mc'])

T('Anwendungen: vom Kopfhörer bis zum Polarlicht', """**Wo die Lorentzkraft arbeitet:**

| Anwendung | Prinzip |
| Kopfhörer | eine winzige Spule sitzt im Feld eines Dauermagneten und zittert im Takt der Musik; an ihr klebt die Membran |
| Elektromotor | drehbare Spule (Rotor) im Feld des Stators; der Kommutator polt jede halbe Drehung um |
| Synchrotron (CERN) | Ablenkmagnete (8,3 T) halten Protonen auf der Kreisbahn, elektrische Felder beschleunigen |
| Massenspektrometer | r = m·v/(Q·B): schwere Ionen fliegen auf größeren Kreisen |

**Polarlicht über Österreich:** In der Nacht auf den 11. Mai 2024 leuchtete der Himmel auch bei uns rot. Zwei Tage davor hatte die Sonne riesige Wolken geladener Teilchen ausgestoßen. Quer durch das Erdfeld kommen sie nicht: Die Lorentzkraft wickelt sie wie eine Schraube um die Feldlinien. Viele bleiben so jahrelang gefangen (Van-Allen-Gürtel). Andere rutschen entlang der Linien bis in die Luft über den Polargebieten und bringen in 100 bis 300 km Höhe Sauerstoff (grün, rot) und Stickstoff (blau, violett) zum Leuchten. Je stärker der Sturm, desto weiter südlich sieht man es.

[[Klick]]

**Stellung nehmen:** „Unter der Hochspannungsleitung wohnen? Nie, der Elektrosmog!“ Was sagt die Physik? Am Boden unter einer 380-kV-Leitung misst man bis 20 µT, das Erdfeld hat 50 µT, ein Föhn in 30 cm Abstand bis 10 µT. Der Grenzwert liegt bei 100 µT. Sammle Argumente: Messwert, Vergleich, Grenzwert, offene Fragen (Langzeitstudien), und formuliere eine begründete Meinung.

**Mini-Experiment:** Mit einer Kompass-App am Handy (Magnetometer) an ein Ladekabel, ein Laptop-Netzteil oder einen Kopfhörer herangehen und die µT-Werte vergleichen.""")

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Magnete | N und S, keine einzelnen Pole, Elementarmagnete; Feldlinien geschlossen, außen N → S |
> | Erdfeld | magnetischer Südpol im Norden; Deklination, Inklination (Linz 64°), 50 µT |
> | Oersted | jeder Strom erzeugt ein Magnetfeld; B = μ₀·I/(2π·r), Rechte-Faust-Regel |
> | Spule | B = μᵣ·μ₀·I·N/l; Eisenkern verstärkt (μᵣ), Sättigung bei 2 T |
> | Lorentzkraft | F = B·I·l, F = Q·v·B, UVW-Regel; Kreisbahn r = m·v/(Q·B) |

**Rückblick:** Was hast du am Anfang geglaubt, welcher Pol im Norden liegt? Erkläre jetzt in einem Satz, warum es so sein muss.

**Weiter:** Strom macht Magnetfeld. Macht ein Magnetfeld auch Strom? [[Lernpfad: Induktion, Generator und Stromnetz]].""")

A('Selbsttest', ['ph2-em-st-kompass-mc', 'ph2-em-st-luecke', 'ph2-em-st-stellung-mc'])

PF('magnet', 'Magnetfelder und Lorentzkraft',
   'Kompass, Elementarmagnete und Feldlinien, Erdmagnetfeld, Oersted-Versuch an der Experimentierstation, Spule und Elektromagnet, Lorentzkraft und Kreisbahn an der Messstation, Polarlichter, Stellung nehmen zum Elektrosmog.',
   'Elektromagnetismus')
PK('magnet', 'Magnetfelder und Lorentzkraft', ['ed-motor', 'ph2-pk-em-spule', 'ph2-pk-em-lorentz', 'ph2-pk-em-leiter-tab', 'ph2-pk-em-zuord', 'ph2-pk-em-polarlicht-mc', 'ph2-pk-em-stellung-mc'], 'Elektromagnetismus')

# =====================================================================================================================
# ELEKTROMAGNETISMUS 2: Induktion, Generator und Stromnetz
# =====================================================================================================================
T('Macht ein Magnetfeld Strom?', """**Was glaubst du?** Ein starker Stabmagnet liegt ruhig in einer Spule, an der ein Voltmeter hängt. Zeigt das Voltmeter eine Spannung?

[[Klick]]

Nein. Erst wenn du den Magneten **bewegst**, schlägt der Zeiger aus; beim Herausziehen in die andere Richtung; je schneller, desto mehr. Michael Faraday fand das 1831 nach zehn Jahren Suche, ein gelernter Buchbinder ohne Schulbildung.

> **Induktion:** In einer Spule wird eine Spannung induziert, **solange sich das Magnetfeld in ihr ändert**. Je rascher die Änderung, je stärker das Feld und je mehr Windungen, desto größer die Spannung. Ein Eisenkern verstärkt.

> **Mini-Experiment:** Schüttel-Taschenlampe (ein Magnet rutscht durch eine Spule). Fahrraddynamo. Ein Neodym-Magnet fällt durch ein Kupferrohr wie in Zeitlupe, durch ein Plastikrohr normal.

Ob sich der Magnet oder die Spule bewegt, ist gleichgültig: Es zählt die **Relativbewegung**. Das Feld kann sich auch ohne Bewegung ändern, wenn in einer Nachbarspule der Strom ein- und ausgeschaltet wird (Transformator, Induktionsherd, kabelloses Laden).""")

T('Messstation: der bewegte Leiter', """**Der einfachste Fall:** Ein Leiterstück der Länge l bewegt sich mit v quer durch ein Feld B.

[[Animation induktion]]

**So gehst du vor:** Verdopple v, dann B, dann l und trag die Spannung ein. Dann „Magnet und Spule“: Bewege den Magneten langsam, schnell, gar nicht. Wann zeigt das Voltmeter null?

[[Klick]]

**Erklärung mit der Lorentzkraft:** Mit dem Leiter bewegen sich seine freien Elektronen durch das Feld. Die Lorentzkraft F = e·v·B schiebt sie an ein Ende: dort Minus, am anderen Ende Plus. Das elektrische Feld der getrennten Ladungen wächst, bis F_C = F_L, also e·E = e·v·B, E = v·B, und mit U = E·l:

> **Induktionsspannung im bewegten Leiter** (v senkrecht zu B):
> ~ U = B · l · v
> Richtung mit der UVW-Regel: Daumen Bewegung, Zeigefinger Feld, Mittelfinger technische Stromrichtung.

**Beispiel Flugzeug:** Die Tragflächen (60 m) schneiden bei 900 km/h = 250 m/s das senkrechte Erdfeld (4 · 10⁻⁵ T): U = 4 · 10⁻⁵ · 60 · 250 = **0,6 V** zwischen den Flügelspitzen. Messbar, aber zum Energiegewinnen braucht es viele Windungen, starke Felder und schnelle Bewegung: den Generator.

**Allgemein (Faraday):** Der **magnetische Fluss Φ** ist anschaulich die Zahl der Feldlinien durch die Spule. U = −N · ΔΦ/Δt: Spannung entsteht, wenn sich die Zahl der Feldlinien durch die Spule ändert, und zwar umso mehr, je schneller.""")

T('Lenz’sche Regel: Bremse ohne Berührung', """**In welche Richtung fließt der Induktionsstrom?**

> **Lenz’sche Regel:** Der Induktionsstrom ist stets so gerichtet, dass er **seiner Ursache entgegenwirkt**. Das ist Energieerhaltung: Elektrische Energie entsteht nur, wenn jemand gegen die Bremskraft Arbeit verrichtet. Ein Generator wird schwerer zu drehen, sobald man Verbraucher anschließt.

[[Klick]]

| Anwendung | Was passiert |
| Magnet im Kupferrohr | Wirbelströme im Rohr bremsen den fallenden Magneten (Zeitlupe) |
| Wirbelstrombremse | Magnete über einer Metallscheibe oder Schiene: bremst ohne Berührung und Verschleiß (Freefall-Tower, ICE, Lkw) |
| Induktionsherd | Spule mit 20 bis 50 kHz Wechselstrom induziert Wirbelströme im Eisenboden des Topfs; der Topf wird heiß, die Platte kaum; eine Glasschüssel bleibt kalt |
| Mikrofon | umgekehrter Kopfhörer: Schall bewegt Membran und Spule im Magnetfeld, Induktion liefert die Signalspannung |
| Trafo-Bleche | unerwünschte Wirbelströme erwärmen Eisenkerne; darum dünne, isolierte Bleche |

**Mini-Experiment:** Einen starken Magneten an einem Faden über einer Alu- oder Kupferplatte pendeln lassen: Ohne Platte pendelt er lange, über der Platte bleibt er fast sofort stehen.""")

A('Übung 1: Induktion und Lenz', ['ed-induktion', 'ph2-in-stange-tab', 'ed-lenz'])

T('Messstation: der Generator', """**Woher kommt der Strom aus der Steckdose?** Eine Spule dreht sich im Magnetfeld. Ihre langen Seiten durchschneiden Feldlinien, es wird eine Spannung induziert, die mit der Stellung der Spule schwankt.

[[Animation generator]]

**So gehst du vor:** Lies die Periodendauer T aus dem Diagramm ab und vergleiche mit 1/f. Verdopple die Drehzahl: Was passiert mit T und mit der Spitzenspannung? Beobachte, in welcher Stellung der Spule die Spannung null ist.

[[Klick]]

> **Wechselspannung des Generators:**
> ~ U(t) = U_s · sin(ω·t)    mit ω = 2π · f, f = 1/T
> ~ U_s = N · B · A · ω
> Spulenfläche **parallel** zu den Feldlinien: Die Seiten schneiden quer, **U maximal**. Spulenfläche **senkrecht**: Die Seiten laufen entlang der Linien, **U = 0**. Nach einer halben Drehung wechselt das Vorzeichen. Netz: f = 50 Hz, T = 20 ms, Spitze 325 V, Effektivwert 230 V.

Vergleich: Mit dem Stift quer über ein liniertes Blatt fahren kreuzt viele Linien, entlang der Linien keine.

**Schleifringe** liefern Wechselspannung, ein **Kommutator** (wie beim Motor) pulsierende Gleichspannung. Im Kraftwerk dreht sich ein Elektromagnet (Polrad) innen, die Spulen stehen fest außen, angetrieben von einer Wasser- oder Dampfturbine.

> **Motor und Generator haben denselben Aufbau.** Motor: elektrische → mechanische Energie (Lorentzkraft). Generator: mechanische → elektrische Energie (Induktion).""")

A('Übung 2: Wechselspannung', ['sn-netz-graph', 'ph2-in-generator-tab', 'ph2-in-dynamo-mc'])

T('Das Stromnetz: Hochspannung, Drehstrom, Sicherheit', """**Vom Kraftwerk zur Steckdose:**

[[Bild ph-stromnetz]]

**Warum 380 000 Volt?** Die Leitung hat einen Widerstand R und wird warm: Verlustleistung **P_V = I² · R**. Dieselbe Leistung P = U · I kann man mit kleinem U und großem I oder mit großem U und kleinem I übertragen.

| 1 MW, Leitung 10 Ω | 10 kV | 100 kV |
| I = P/U | 100 A | 10 A |
| P_V = I²·R | 100 kW (10 %) | 1 kW (0,1 %) |

Zehnfache Spannung, ein Hundertstel Verlust. Der **Transformator** macht das: U₁/U₂ = N₁/N₂, und er funktioniert nur mit Wechselstrom (Induktion!).

[[Klick]]

**Drehstrom:** Drei um 120° versetzte Spulen im Generator liefern drei Phasen L1, L2, L3. Phase gegen Neutralleiter: **230 V** (Steckdose). Phase gegen Phase: **400 V** (Herd, Wallbox). Bei gleicher Belastung heben sich die Ströme im Neutralleiter auf, die Fernleitung braucht nur drei Seile.

**Gefahr Strom:** Nicht die Spannung, der Strom durch den Körper zählt. Körperwiderstand etwa 1000 Ω: 230 V → 0,23 A = 230 mA, weit über der Grenze.

| Strom durch den Körper | Wirkung |
| 1 mA | Kribbeln |
| 10 bis 15 mA | Muskelkrampf, Loslassen unmöglich |
| ab 30 mA | lebensgefährlich (Herzkammerflimmern) |
| 230 mA (230 V, 1 kΩ) | tödlich in Sekunden |

| Schutz | wovor |
| Leitungssicherung (10 bis 16 A) | Kabelbrand; schützt die Leitung, nicht den Menschen |
| Schutzleiter (gelb-grün) | Spannung am Metallgehäuse fließt zur Erde ab |
| FI-Schalter (30 mA) | vergleicht Hin- und Rückstrom; bei Differenz Abschaltung in Millisekunden; schützt den Menschen |

**Stellung nehmen:** „Wozu ein FI-Schalter im Bad? Wir haben ja Sicherungen.“ Ein Föhn fällt in die Badewanne: Welcher der beiden schaltet rechtzeitig ab, und warum hilft der andere nicht?""")

A('Übung 3: Stromnetz und Sicherheit', ['ph2-in-verlust-tab', 'ph2-in-koerper-mc', 'sn-fi'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Induktion | Spannung, solange sich das Magnetfeld ändert; U = B·l·v; Fluss Φ, U = −N·ΔΦ/Δt |
> | Lenz | Induktionsstrom wirkt seiner Ursache entgegen (Energieerhaltung); Wirbelstrombremse, Induktionsherd |
> | Generator | U = U_s·sin(ωt), ω = 2πf, U_s = N·B·A·ω; 50 Hz; Motor umgekehrt |
> | Stromnetz | Hochspannung wegen P_V = I²·R; Trafo; Drehstrom 230/400 V |
> | Sicherheit | ab 30 mA gefährlich; Sicherung schützt Leitung, FI schützt Menschen |

**Rückblick:** Der ruhende Magnet in der Spule: Warum war deine erste Antwort richtig oder falsch? Welches Wort ist entscheidend?

**Weiter:** Ein Wechselstrom im Draht erzeugt ein wechselndes Magnetfeld, das ein wechselndes elektrisches Feld erzeugt … und beides löst sich vom Draht: [[Lernpfad: Elektromagnetische Wellen und das Spektrum]].""")

A('Selbsttest', ['ph2-in-st-faraday-mc', 'ph2-in-st-luecke', 'ph2-in-st-stellung-mc'])

PF('induktion', 'Induktion, Generator und Stromnetz',
   'Faradays Entdeckung, bewegter Leiter und Magnet in der Spule an der Messstation, Lenz’sche Regel mit Wirbelstrombremse und Induktionsherd, Generator mit Sinusspannung, Hochspannung und Verluste, Drehstrom, Gefahr Strom, Sicherung und FI.',
   'Elektromagnetismus')
PK('induktion', 'Induktion, Generator und Stromnetz', ['ed-trafo', 'ph2-pk-in-flugzeug', 'ph2-pk-in-generator-mc', 'ph2-pk-in-verlust', 'ph2-pk-in-zuord', 'ph2-pk-in-luecke', 'ph2-pk-in-stellung-mc'], 'Elektromagnetismus')

PFADE, PAKETE = B.PFADE, B.PAKETE
