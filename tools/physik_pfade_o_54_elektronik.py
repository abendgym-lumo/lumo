"""5. Klasse Realgymnasium (neuer Lehrplan): Elektronik. Lernpfade spulekond, diode, transistor, mini.
Quellen (bekannte Richtwerte): Schwellspannungen Silizium 0,7 V, LED rot 1,8 V, blau 3 V; Intel 4004 (1971) 2300 Transistoren."""
from physik_pfade_olib import BauO
B = BauO('5', 'Elektronik', 2)
T, A, PF, PK, mc, tab, zu, lue, ein, re = B.T, B.A, B.PF, B.PK, B.mc, B.tab, B.zu, B.lue, B.ein, B.re
BAU = [B]

# ===================================================================================================================== spulekond
B.neu('spulekond')
T('Der Blitz aus dem Handy', """**Ein Fotoblitz braucht für einen Augenblick viel mehr Leistung, als eine kleine Batterie liefern kann. Wie geht das?** Was glaubst du?

| | Meine Vermutung |
| A | Die Batterie strengt sich kurz stärker an. |
| B | Ein Bauteil sammelt die Energie langsam und gibt sie schnell ab. |
| C | Der Blitz holt sich Energie aus dem Licht im Raum. |

Begründe in einem Satz.""")
T('Zwei Platten speichern', """**Was ist in einem Kondensator?** Zwei Metallflächen, die einander nicht berühren.

[[Bild po-kondbau]]

[[Klick]]

| Zustand | Was ist los? |
| geladen | [[+]] eine Platte positiv, die andere negativ |
| dazwischen | [[+]] ein elektrisches Feld, darin steckt die Energie |
| Gleichstrom | [[+]] geht nicht durch, nur beim Laden fließt kurz Strom |

[[Klick]]

> Ein **Kondensator** speichert elektrische Ladung. Seine **Kapazität** C sagt, wie viel Ladung je Volt Platz hat. Einheit: **Farad** (F).""")
T('Laden und entladen', """**Die Lampe hängt mit dem Kondensator in einer Schleife. Leuchtet sie dauernd?**

[[Animation pokond]]

[[Klick]]

| | Strom am Anfang | Strom am Ende | Spannung am Kondensator |
| laden | [[+]] groß | [[+]] null | [[+]] steigt bis 9 V |
| entladen | [[+]] groß, andere Richtung | [[+]] null | [[+]] sinkt auf 0 V |

[[Klick]]

Was macht ein größerer Kondensator? [[+]] Er braucht länger, und die Lampe leuchtet länger.

[[Klick]]

**Achtung:** Große Kondensatoren bleiben auch nach dem Ausstecken geladen. Netzteile darum nie öffnen!""")
A('Übung 1', [
 lue('kond', 'Was passiert beim Laden?', 'Beim Laden ist der Strom zuerst {{groß|null|gleich bleibend}} und wird dann {{kleiner|größer}}. Die Spannung am Kondensator {{steigt|sinkt|bleibt null}}. Ist er voll, fließt {{kein Strom|viel Strom}} mehr.', 'Schau in der Animation auf die Lampe.', 'Zuerst groß, dann kleiner, die Spannung steigt, am Ende fließt kein Strom.'),
 mc('blitz', 'Energie und Leistung', 'Ein Kondensator speichert 2 J. Der Blitz dauert eine Tausendstelsekunde. Wie groß ist die Leistung?', ['2000 W', '2 W', '0,002 W', '200 000 W'], ['Das wäre die Leistung, wenn es 1 s dauert.', 'Energie durch Zeit, nicht mal Zeit.', 'Das ist zu viel, 2 : 0,001 rechnen.'], 'P = E : t.', '2 J : 0,001 s = 2000 W. Wenig Energie, aber in sehr kurzer Zeit.'),
])
T('Die träge Spule', """**Zwei gleiche Lampen werden gleichzeitig eingeschaltet. Vor einer sitzt eine Spule. Was siehst du?**

[[Animation pospule]]

[[Klick]]

| | Lampe ohne Spule | Lampe mit Spule |
| einschalten | [[+]] sofort hell | [[+]] wird langsam hell |
| länger warten | [[+]] hell | [[+]] gleich hell |

[[Klick]]

Warum? [[+]] Der wachsende Strom baut ein Magnetfeld auf. Dieses sich ändernde Feld erzeugt in der Spule selbst eine Spannung, die bremst.

[[Klick]]

> Eine **Spule** wehrt sich gegen **Änderungen** des Stroms. Ihre Energie steckt im **Magnetfeld**. Ein Eisenkern verstärkt die Wirkung.""")
T('Wo stecken sie?', """**In jedem Gerät arbeiten beide.** Was ist ihre Aufgabe?

| Gerät | Bauteil | Aufgabe |
| Fotoblitz, Defibrillator | Kondensator | [[+]] langsam sammeln, schnell abgeben |
| Netzteil | Kondensator | [[+]] Spannung glätten |
| Touchscreen | Kondensator | [[+]] der Finger verändert die Kapazität |
| Radio | Spule und Kondensator | [[+]] einen Sender herausfiltern |
| Induktionsherd, Ladeschale | Spule | [[+]] Magnetfeld erzeugen |
| Elektromotor, Relais | Spule | [[+]] Magnetkraft |

[[Klick]]

**Mini-Experiment:** Versuch das Handy mit einem Stift aus Kunststoff zu bedienen, dann mit dem Finger, dann mit einer Weintraube. Erkläre! [[+]] Finger und Weintraube leiten und verändern das elektrische Feld am Schirm, Kunststoff kaum.""")
A('Übung 2', [
 ein('wer', 'Spule oder Kondensator?', 'Ordne zu.', ['Spule', 'Kondensator'], [['Energie im Magnetfeld', 'Spule'], ['Energie im elektrischen Feld', 'Kondensator'], ['lässt Gleichstrom auf Dauer durch', 'Spule'], ['sperrt Gleichstrom auf Dauer', 'Kondensator'], ['besteht aus gewickeltem Draht', 'Spule'], ['besteht aus zwei getrennten Flächen', 'Kondensator']], 'Draht oder Platten?', 'Spule: Draht, Magnetfeld, lässt Gleichstrom durch. Kondensator: Platten, elektrisches Feld, sperrt Gleichstrom.'),
 mc('defi', 'Warum dauert das Laden?', 'Ein Defibrillator braucht einige Sekunden, bis er bereit ist. Warum?', ['Die Batterie füllt zuerst den Kondensator auf.', 'Der Strom ist sehr langsam.', 'Er muss sich erst aufwärmen.', 'Er sucht ein WLAN.'], ['Das elektrische Signal ist fast so schnell wie Licht.', 'Wärme braucht er nicht.', 'Er funktioniert auch ohne Netz.'], 'Sammeln, dann abgeben.', 'Die kleine Leistung der Batterie braucht Zeit, um die Energie für den kurzen Stromstoß zu sammeln.'),
])
T('Das Wichtigste auf einen Blick', """> | | Kondensator | Spule |
> | Bau | zwei getrennte Flächen | gewickelter Draht |
> | speichert Energie | im elektrischen Feld | im Magnetfeld |
> | Gleichstrom | sperrt auf Dauer | lässt ihn durch |
> | Einschalten | zuerst großer Strom | Strom wächst langsam |
> | Einheit | [C] = 1 F (Farad) | [L] = 1 H (Henry) |

**Rückblick:** B ist richtig. Womit könnte man den Kondensator beim Blitz vergleichen? [[+]] Mit dem Spülkasten am WC: langsam füllen, in kurzer Zeit leeren.""")
A('Selbsttest', [
 mc('st', 'Batterie weg', 'Man trennt einen geladenen Kondensator von der Batterie und hält eine LED daran. Was geschieht?', ['Sie leuchtet kurz und wird dann dunkel.', 'Sie leuchtet für immer.', 'Sie leuchtet nicht, ohne Batterie gibt es keinen Strom.', 'Der Kondensator lädt sich weiter auf.'], ['Der Vorrat ist begrenzt.', 'Die getrennten Ladungen gleichen sich aus, dabei fließt Strom.', 'Woher sollte die Energie kommen?'], 'Denk an das Entladen.', 'Die Ladungen gleichen sich über die LED aus. Die Spannung sinkt, das Licht erlischt.'),
 zu('st', 'Was passt?', 'Ordne zu.', [['Spülkasten', 'Kondensator'], ['schweres Schwungrad', 'Spule'], ['Farad', 'Einheit der Kapazität'], ['Eisenkern', 'verstärkt das Magnetfeld']], 'Das Schwungrad ist träge.', 'Spülkasten: Kondensator. Schwungrad: Spule, beide ändern sich nicht gern schnell.'),
])
PF('Kondensator und Spule', 'Zwei Bauteile, die Energie speichern: langsam sammeln und schnell abgeben, und warum eine Spule den Strom bremst.')
PK([
 re('pk-ladung', 'Ladung', 'Ein Kondensator hat eine Kapazität von {c} mF. Wie viel Ladung in Millicoulomb (mC) speichert er bei 5 V?', {'c': [1, 2, 10]}, 'c*5', 'mC', 'Kapazität heißt: Ladung je Volt.', '{c} mF heißt {c} mC je Volt. Bei 5 V sind es {=ERG} mC.', [['c/5', 'Je Volt so viel, bei 5 V fünfmal so viel.']]),
 mc('pk-touch', 'Handschuhe', 'Warum reagiert der Touchscreen nicht auf normale Wollhandschuhe?', ['Wolle leitet nicht, und der Finger ist zu weit weg, um das elektrische Feld merklich zu ändern.', 'Der Schirm braucht Wärme.', 'Wolle ist zu weich zum Drücken.', 'Handschuhe laden das Handy auf.'], ['Auch kalte Finger funktionieren.', 'Auf Druck kommt es nicht an.', 'Wolle kann sich aufladen, aber das Handy lädt sie nicht.'], 'Spezielle Handschuhe haben leitende Fäden.', 'Der Schirm misst Änderungen der Kapazität. Leitende Fingerspitzen lösen das Problem.'),
 tab('pk-entladen', 'Immer die Hälfte', 'Ein Kondensator wird über eine Lampe entladen. Alle 2 s halbiert sich die Spannung.', [['Zeit', 'Spannung in V'], ['0 s', '12'], ['2 s', '?6'], ['4 s', '?3'], ['6 s', '?1,5']], 'Immer halbieren.', '12, 6, 3, 1,5 V. So einen Verlauf nennt man exponentielle Abnahme.'),
 mc('pk-netz', 'Warum leuchtet es noch?', 'Man zieht den Stecker des Ladegeräts. Die kleine LED leuchtet noch kurz weiter. Warum?', ['Ein Kondensator im Ladegerät gibt seine gespeicherte Energie ab.', 'Im Kabel ist noch Strom unterwegs.', 'Die LED hat eine eigene Batterie.', 'Das Auge bildet sich das ein.'], ['Im Kabel bleibt nichts übrig, sobald der Kreis offen ist.', 'Die meisten haben keine.', 'Es dauert länger als jedes Nachbild.'], 'Welches Bauteil glättet die Spannung?', 'Der Glättungskondensator entlädt sich über die LED.'),
 mc('pk-funke', 'Der Funke beim Ausschalten', 'Schaltet man einen großen Elektromagneten plötzlich aus, springt am Schalter ein Funke. Warum?', ['Die Spule wehrt sich gegen das plötzliche Ende des Stroms und erzeugt eine hohe Spannung.', 'Der Schalter ist schmutzig.', 'Der Magnet zieht die Funken an.', 'Der Strom wird beim Ausschalten größer.'], ['Auch ein sauberer Schalter funkt.', 'Funken entstehen durch hohe Spannung in Luft.', 'Er will nur weiterfließen.'], 'Je schneller die Änderung, desto …', 'Sehr schnelle Änderung, sehr hohe Spannung. In Benzinmotoren nutzt man das für die Zündkerze.'),
 lue('pk-vergleich', 'Wasser-Vergleich', 'Der Kondensator gleicht einem {{Spülkasten|Wasserfall|Schwimmreifen}}, der langsam {{gefüllt|erhitzt|gestrichen}} und schnell geleert wird. Die Spule gleicht einem schweren {{Wasserrad|Spülkasten|Trichter}}, das erst {{langsam|sofort}} in Schwung kommt.', 'Speichern oder träge sein.', 'Spülkasten, gefüllt, Wasserrad, langsam.'),
])

# ===================================================================================================================== diode
B.neu('diode')
T('Falsch herum eingelegt', """**Legt man die Batterie falsch ein, leuchtet eine Glühlampe trotzdem. Eine LED-Taschenlampe nicht. Warum?** Was glaubst du?

| | Meine Vermutung |
| A | Die LED braucht mehr Strom. |
| B | Die LED lässt den Strom nur in eine Richtung durch. |
| C | Die LED ist dann sofort kaputt. |

Begründe in einem Satz.""")
T('Die Einbahnstraße', """**Ab welcher Spannung leuchtet die LED?** Dreh die Spannung langsam auf, dann dreh die Batterie um.

[[Animation podiode]]

[[Klick]]

| | fließt Strom? |
| Batterie falsch herum | [[+]] nein |
| richtig herum, 1 V | [[+]] nein |
| richtig herum, 3 V (rote LED) | [[+]] ja, sie leuchtet |

[[Klick]]

> Eine **Diode** lässt Strom nur in **einer** Richtung durch, und erst ab einer **Schwellspannung**. Im Schaltzeichen zeigt das Dreieck die erlaubte Richtung.

[[Klick]]

| Bauteil | Schwellspannung |
| Silizium-Diode | rund 0,7 V |
| rote LED | rund 1,8 V |
| blaue, weiße LED | rund 3 V |""")
T('Warum nur in eine Richtung?', """**Eine Diode besteht aus zwei Schichten Silizium.** In jede hat man ein paar fremde Atome eingebaut.

[[Bild po-pn]]

[[Klick]]

| Schicht | hat |
| n | [[+]] einige bewegliche Elektronen zu viel |
| p | [[+]] einige Plätze ohne Elektron („Löcher“) |

[[Klick]]

| Batterie | an der Grenze |
| Plus an p | [[+]] Elektronen und Löcher treffen sich, Strom fließt |
| Plus an n | [[+]] beide werden weggezogen, die Grenze ist leer, kein Strom |

[[Klick]]

> In einer **LED** fallen die Elektronen an der Grenze in die Löcher und geben dabei **Licht** ab. Eine Solarzelle macht es umgekehrt: Licht hinein, Strom heraus.""")
A('Übung 1', [
 mc('kette', 'Zwei Dioden', 'Zwei Dioden sind in Serie geschaltet, aber gegeneinander gedreht. Was passiert mit der Lampe dahinter?', ['Sie leuchtet nie, egal wie die Batterie liegt.', 'Sie leuchtet immer.', 'Sie leuchtet doppelt so hell.', 'Sie blinkt.'], ['Eine der beiden sperrt immer.', 'Dioden liefern keine Energie.', 'Dafür bräuchte man eine Schaltung, die an- und ausschaltet.'], 'Zwei Einbahnstraßen gegeneinander.', 'In jeder Richtung sperrt eine der beiden.'),
 ein('farbe', 'Welche LED leuchtet?', 'Eine Batterie mit 2,4 V ist richtig angeschlossen (mit passendem Widerstand). Welche LED leuchtet?', ['leuchtet', 'leuchtet nicht'], [['rot, 1,8 V', 'leuchtet'], ['gelb, 2,0 V', 'leuchtet'], ['grün, 2,2 V', 'leuchtet'], ['blau, 3,0 V', 'leuchtet nicht'], ['weiß, 3,0 V', 'leuchtet nicht']], 'Die Batterie muss mehr als die Schwellspannung liefern.', 'Rot, Gelb und Grün: 2,4 V reichen. Blau und Weiß brauchen rund 3 V.'),
])
T('Nie ohne Widerstand', """**Warum sitzt vor jeder LED ein kleiner Widerstand?**

[[Bild po-led]]

[[Klick]]

Über der Schwelle steigt der Strom sehr steil. Ohne Widerstand brennt die LED durch.

[[Klick]]

Eine rote LED (2 V, 20 mA) soll an 5 V. Welcher Widerstand passt?

~ U_R = 5 V − 2 V [[+]] = 3 V
~ I = 20 mA = 0,02 A
~ R = [[U_R | I]] [[+]] = [[3 V | 0,02 A]] [[+]] = 150 Ω

[[Klick]]

> Der **Vorwiderstand** übernimmt den Rest der Spannung und begrenzt den Strom.
> ~ R = [[U_R | I]]
> | Zeichen | Bedeutung | Einheit |
> | R | Vorwiderstand | [R] = 1 Ω |
> | U_R | Spannung am Vorwiderstand | [U] = 1 V |
> | I | Strom durch die LED | [I] = 1 A |
> **In Worten:** Bleibt doppelt so viel Spannung übrig, braucht man den doppelten Widerstand. Soll nur halb so viel Strom fließen, auch.""")
T('Aus Wechsel mach Gleich', """**Aus der Steckdose kommt Wechselspannung. Das Handy braucht Gleichspannung.** Wie hilft eine Diode?

[[Bild po-gleich]]

[[Klick]]

| | Im Netzteil |
| 1 | [[+]] Ein Trafo verkleinert die Spannung. |
| 2 | [[+]] Dioden lassen nur eine Richtung durch. |
| 3 | [[+]] Ein Kondensator füllt die Lücken: Die Spannung wird glatt. |

[[Klick]]

> Diese Schaltung heißt **Gleichrichter**. Sie steckt in jedem Ladegerät.""")
A('Übung 2', [
 tab('vor', 'Der passende Vorwiderstand', 'Alle LEDs sollen mit 20 mA leuchten.', [['Batterie', 'LED', 'bleibt für R', 'Widerstand in Ω'], ['5 V', '3 V', '2 V', '?100'], ['9 V', '3 V', '?6', '?300'], ['12 V', '2 V', '?10', '?500']], 'R = Spannung am Widerstand : 0,02 A.', '2 : 0,02 = 100 Ω; 6 : 0,02 = 300 Ω; 10 : 0,02 = 500 Ω.'),
 zu('teile', 'Im Ladegerät', 'Welche Aufgabe hat welcher Teil?', [['Trafo', 'verkleinert die Spannung'], ['Dioden', 'lassen nur eine Richtung durch'], ['Kondensator', 'glättet'], ['Kontroll-LED', 'zeigt an, dass es läuft']], 'Reihenfolge wie im Bild.', 'Trafo, Dioden, Kondensator, LED.'),
])
T('Licht mit Folgen', """**Eine LED braucht rund 8 W für so viel Licht wie eine Glühlampe mit 60 W.**

| | Glühlampe | LED |
| Leistung | 60 W | 8 W |
| in 1000 h | 60 kWh | [[+]] 8 kWh |
| kostet bei 30 Cent je kWh | 18 € | [[+]] 2,40 € |

[[Klick]]

**Stellung nehmen:** Seit es sparsame LEDs gibt, werden viel mehr Gärten, Fassaden und Plätze beleuchtet als früher. Ist die LED trotzdem ein Gewinn für die Umwelt? Denk auch an Insekten und den Sternenhimmel.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Diode | Strom nur in eine Richtung |
> | Schwellspannung | Silizium 0,7 V, rote LED rund 1,8 V, blaue rund 3 V |
> | LED | Diode, die Licht abgibt |
> | Vorwiderstand | begrenzt den Strom |
> | Gleichrichter | macht aus Wechselspannung Gleichspannung |

**Rückblick:** B ist richtig. Warum ist C bei einer Taschenlampe fast immer falsch? [[+]] Kleine Spannungen in Sperrrichtung hält die LED aus. Erst bei hohen Spannungen wird sie zerstört.""")
A('Selbsttest', [
 mc('st', 'Solarlampe im Garten', 'In einer Solarlampe lädt das Solarmodul am Tag den Akku. Zwischen beiden sitzt eine Diode. Wozu?', ['Damit sich der Akku in der Nacht nicht über das Modul entlädt.', 'Damit das Modul leuchtet.', 'Damit mehr Sonne einfällt.', 'Zur Dekoration.'], ['Das Modul soll Strom liefern, nicht leuchten.', 'Auf das Licht hat sie keinen Einfluss.', 'Jedes Bauteil kostet und hat einen Zweck.'], 'Einbahnstraße!', 'Der Strom kann nur vom Modul zum Akku fließen, nicht zurück.'),
 lue('st', 'LED', 'Die LED leuchtet nur, wenn Plus an der {{p-Schicht|n-Schicht}} liegt und die Spannung {{größer|kleiner}} als die Schwellspannung ist. Ein {{Vorwiderstand|Magnet|Kondensator}} schützt sie vor zu viel Strom.', 'Positiv an p.', 'p-Schicht, größer, Vorwiderstand.'),
])
PF('Diode und LED', 'Einbahnstraße für den Strom: Schwellspannung, p- und n-Schicht, Vorwiderstand, Gleichrichter, und ob LEDs wirklich Strom sparen.')
PK([
 re('pk-rest', 'Was bleibt für den Widerstand?', 'Eine LED mit 3 V hängt an {u} V. Welche Spannung liegt am Vorwiderstand?', {'u': [5, 9, 12]}, 'u-3', 'V', 'In Serie teilt sich die Spannung auf.', '{u} V − 3 V = {=ERG} V.', [['u', 'Die LED nimmt 3 V davon.']]),
 tab('pk-kreis', 'Lichterkette', 'Blaue LEDs mit je 3 V werden in Serie geschaltet.', [['Anzahl', 'nötige Spannung in V'], ['2', '?6'], ['4', '?12'], ['?8', '24']], 'In Serie addieren sich die Spannungen.', '2 · 3 = 6 V, 4 · 3 = 12 V, 24 : 3 = 8 Stück.'),
 mc('pk-multimeter', 'Diode testen', 'Ein Messgerät zeigt in einer Richtung fast keinen Widerstand, in der anderen einen riesigen. Was heißt das?', ['Die Diode ist in Ordnung.', 'Die Diode ist kaputt.', 'Es ist ein normaler Draht.', 'Das Messgerät ist kaputt.'], ['Genau so soll sie sich verhalten.', 'Ein Draht leitet in beiden Richtungen.', 'Zwei verschiedene Werte sind hier richtig.'], 'Einbahnstraße.', 'In Durchlassrichtung leitet sie, in Sperrrichtung nicht.'),
 mc('pk-blau', 'Warum kam Blau so spät?', 'Rote LEDs gibt es seit den 1960er-Jahren, helle blaue erst seit den 1990ern. 2014 gab es dafür den Nobelpreis. Warum war Blau so wichtig?', ['Aus blauem Licht und einer gelben Leuchtschicht entsteht weißes Licht für Lampen.', 'Blau ist die schönste Farbe.', 'Blaues Licht braucht keine Energie.', 'Rote LEDs sind verboten.'], ['Um Geschmack ging es nicht.', 'Blaue LEDs brauchen sogar mehr Spannung.', 'Sie sind weiter in Gebrauch.'], 'Wie macht man Weiß?', 'Ohne blaue LED gäbe es keine weißen LED-Lampen und keine heutigen Bildschirme.'),
 ein('pk-richtung', 'Leitet oder sperrt?', 'Ein Dreieck im Schaltzeichen zeigt nach rechts zum Strich. Wann leitet die Diode?', ['leitet', 'sperrt'], [['Plus links, Minus rechts, 5 V', 'leitet'], ['Minus links, Plus rechts, 5 V', 'sperrt'], ['Plus links, Minus rechts, 0,2 V', 'sperrt'], ['Plus links, Minus rechts, 1,5 V', 'leitet']], 'Siliziumdiode: Schwelle 0,7 V.', 'Plus muss links sein und die Spannung über 0,7 V.'),
 mc('pk-warm', 'Auch LEDs werden warm', 'Eine LED macht rund 40 % des Stroms zu Licht. Was ist mit dem Rest?', ['Er macht die LED heiß, darum haben starke LEDs Kühlrippen.', 'Er verschwindet.', 'Er fließt in die Steckdose zurück.', 'Er wird zu Schall.'], ['Energie geht nicht verloren.', 'Bezahlt wird alles.', 'Man hört nichts.'], 'Energieerhaltung.', '60 % werden innere Energie. Bei der Glühlampe sind es rund 95 %.'),
])

# ===================================================================================================================== transistor
B.neu('transistor')
T('100 Milliarden in der Hosentasche', """**Auf dem Chip eines Handys sitzen mehr Transistoren, als es Menschen auf der Erde gibt. Was macht ein Transistor?** Was glaubst du?

| | Meine Vermutung |
| A | Er speichert Strom wie eine kleine Batterie. |
| B | Er ist ein Schalter ohne bewegliche Teile. |
| C | Er misst die Temperatur. |

Begründe in einem Satz.""")
T('Ein Hahn für Strom', """**Mit einer kleinen Drehung am Wasserhahn steuerst du einen großen Wasserstrahl.** Der Transistor kann das mit Strom.

[[Bild po-hahn]]

[[Klick]]

| Anschluss | Vergleich |
| Kollektor C | [[+]] Zufluss |
| Basis B | [[+]] Griff am Hahn |
| Emitter E | [[+]] Abfluss |

[[Klick]]

> Ein **Transistor** hat drei Anschlüsse. Ein **kleiner** Strom an der **Basis** steuert einen **großen** Strom vom **Kollektor** zum **Emitter**.""")
T('Klein steuert groß', """**Wie viel Basisstrom braucht die Lampe?** Dreh langsam auf und lies ab.

[[Animation potrans]]

[[Klick]]

| Basisstrom | Strom durch die Lampe |
| 0 mA | [[+]] 0 mA, aus |
| 0,1 mA | [[+]] 10 mA |
| 0,2 mA | [[+]] 20 mA |
| 0,5 mA | [[+]] 50 mA, ganz hell |
| 0,8 mA | [[+]] 50 mA, mehr geht nicht |

[[Klick]]

Der Lampenstrom ist hier **hundertmal** so groß wie der Basisstrom.

~ I_C = 100 · I_B

[[Klick]]

> Der Transistor kann **verstärken** (Musik, Hörgerät) oder **schalten** (Computer: aus = 0, ein = 1). Die Energie kommt dabei immer von der Batterie, nie vom Transistor.""")
A('Übung 1', [
 tab('verst', 'Verstärkung', 'Der Transistor verstärkt 200-fach.', [['Basisstrom', 'Kollektorstrom in mA'], ['0,1 mA', '?20'], ['0,5 mA', '?100'], ['?2', '400']], 'Mal 200 oder durch 200.', '0,1 · 200 = 20 mA; 0,5 · 200 = 100 mA; 400 : 200 = 2 mA.'),
 mc('energie', 'Gratis-Energie?', '„Ein Transistor macht aus wenig Strom viel Strom. Damit kann man Energie gewinnen!“ Was stimmt nicht?', ['Die Energie kommt aus der Batterie. Der Transistor steuert nur, wie viel fließt.', 'Nichts, das stimmt so.', 'Transistoren brauchen gar keinen Strom.', 'Nur große Transistoren gewinnen Energie.'], ['Energie entsteht nie aus nichts.', 'Ohne Batterie fließt gar nichts.', 'Auch große steuern nur.'], 'Wer dreht, liefert nicht das Wasser.', 'Auch der Wasserhahn macht kein Wasser.'),
])
T('Die Pflanze meldet sich', """**Eine LED soll leuchten, solange die Erde feucht ist.** So eine Schaltung kann man in der Schule bauen.

[[Bild po-feucht]]

[[Klick]]

| | So misst der Sensor |
| 1 | [[+]] Zwei Nägel stecken in der Erde. |
| 2 | [[+]] Ist sie feucht, fließt ein winziger Strom zur Basis. |
| 3 | [[+]] Der Transistor schaltet ein, die LED leuchtet. |
| 4 | [[+]] Ist die Erde trocken, fließt nichts, und die LED ist aus. |

[[Klick]]

Warum hängt man die LED nicht direkt an die Nägel? [[+]] Durch feuchte Erde fließt viel zu wenig Strom für die LED.

**Erfinde selbst:** Was kann statt der Nägel vor der Basis sitzen? [[+]] Zum Beispiel ein Lichtsensor (Dämmerungslicht), ein Temperatursensor (Frostwarner), ein Mikrofon (Klatschschalter).""")
T('Rechnen mit Schaltern', """**Wie kann ein Haufen Schalter rechnen?**

[[Klick]]

Zwei Transistoren in Serie: Die Lampe leuchtet nur, wenn **beide** eingeschaltet sind. Das heißt **UND**.

| A | B | A UND B | A ODER B |
| 0 | 0 | [[+]] 0 | [[+]] 0 |
| 1 | 0 | [[+]] 0 | [[+]] 1 |
| 0 | 1 | [[+]] 0 | [[+]] 1 |
| 1 | 1 | [[+]] 1 | [[+]] 1 |

[[Klick]]

Wie schaltet man für ODER? [[+]] Zwei Transistoren parallel: Einer genügt.

[[Klick]]

Aus UND, ODER und NICHT kann man alles bauen: addieren, vergleichen, speichern, Bilder anzeigen.""")
A('Übung 2', [
 ein('logik', 'UND oder ODER?', 'Welche Logik steckt dahinter?', ['UND', 'ODER'], [['Die Presse läuft nur, wenn beide Hände an den Tasten sind.', 'UND'], ['Das Licht im Auto geht an, wenn irgendeine Tür offen ist.', 'ODER'], ['Alarm, wenn Fenster oder Tür aufgeht.', 'ODER'], ['Die Mikrowelle startet nur bei geschlossener Tür und gedrückter Starttaste.', 'UND']], 'Beide nötig oder reicht eines?', 'Presse und Mikrowelle: UND. Autolicht und Alarm: ODER.'),
 mc('feucht', 'Zu empfindlich', 'Der Feuchtigkeitsmelder leuchtet auch bei trockener Erde ein wenig. Was hilft?', ['die Nägel weiter auseinander stecken, dann ist der Widerstand größer', 'eine stärkere Batterie nehmen', 'die LED umdrehen', 'dickere Nägel nehmen'], ['Dann fließt noch mehr Basisstrom.', 'Dann leuchtet sie gar nicht mehr.', 'Das macht den Widerstand eher kleiner.'], 'Der Basisstrom muss kleiner werden.', 'Größerer Widerstand, kleinerer Basisstrom, der Transistor bleibt bei trockener Erde aus.'),
])
T('Immer kleiner', """**Wie viele Transistoren passen auf einen Chip?**

[[Bild po-moore]]

| Jahr | Transistoren auf einem Chip |
| 1971 | 2300 |
| 1989 | [[+]] rund 1 Million |
| 2006 | [[+]] rund 300 Millionen |
| heute | [[+]] zig Milliarden, die größten über 100 Milliarden |

Die Zahl hat sich rund 50 Jahre lang ungefähr **alle zwei Jahre verdoppelt** („Mooresches Gesetz“). Ist das ein Naturgesetz? [[+]] Nein, eine Beobachtung und ein Ziel der Industrie. Kleiner als ein paar Atome geht es nicht.

[[Klick]]

**Stellung nehmen:** Ein Handy enthält seltene Metalle und wird im Schnitt nur wenige Jahre benutzt. Sollen Hersteller verpflichtet werden, Geräte reparierbar zu bauen? Nenn zwei Argumente.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Transistor | kleiner Strom an der Basis steuert großen Strom |
> | Anschlüsse | Basis, Kollektor, Emitter |
> | verstärken | Mikrofon, Hörgerät, Radio |
> | schalten | 0 und 1 im Computer |
> | UND | zwei Transistoren in Serie |
> | ODER | zwei Transistoren parallel |

**Rückblick:** B ist richtig. Was ist der Vorteil gegenüber einem Schalter mit Kontakten? [[+]] Milliardenfach kleiner, Milliarden Schaltvorgänge in der Sekunde, kein Verschleiß.""")
A('Selbsttest', [
 lue('st', 'Transistor', 'Fließt kein Basisstrom, ist der Transistor {{gesperrt|offen wie ein Draht|geladen}}. Ein kleiner {{Basisstrom|Kollektorstrom|Wasserstrahl}} genügt, und der viel größere {{Kollektorstrom|Basisstrom}} fließt. Die Energie liefert {{die Batterie|der Transistor|die Basis}}.', 'Klein steuert groß.', 'Gesperrt, Basisstrom, Kollektorstrom, Batterie.'),
 mc('st', 'Verdoppeln', 'Ein Chip hat 1 Milliarde Transistoren. Die Zahl verdoppelt sich alle 2 Jahre. Wie viele sind es nach 6 Jahren?', ['8 Milliarden', '6 Milliarden', '3 Milliarden', '12 Milliarden'], ['6 Jahre sind drei Verdopplungen.', 'Nicht plus 1 je Schritt, sondern mal 2.', 'Rechne 1, 2, 4, 8.'], 'Wie oft wird verdoppelt?', '1, 2, 4, 8: nach drei Verdopplungen 8 Milliarden.'),
])
PF('Der Transistor', 'Ein Schalter ohne bewegliche Teile: Kleiner Strom steuert großen, ein Feuchtigkeitsmelder, und wie Schalter rechnen.')
PK([
 re('pk-basis', 'Wie viel Basisstrom?', 'Ein Motor braucht {i} mA. Der Transistor verstärkt 100-fach. Wie groß muss der Basisstrom mindestens sein?', {'i': [50, 200, 500]}, 'i/100', 'mA', 'Durch 100.', '{i} mA : 100 = {=ERG} mA.', [['i*100', 'Der Basisstrom ist kleiner, nicht größer.']]),
 tab('pk-und', 'Wahr oder falsch?', 'Alarmanlage: Alarm = (Tür offen ODER Fenster offen) UND eingeschaltet. Trag 1 oder 0 ein.', [['Tür', 'Fenster', 'eingeschaltet', 'Alarm'], ['1', '0', '1', '?1'], ['0', '0', '1', '?0'], ['1', '1', '0', '?0']], 'Zuerst die Klammer.', '1 ODER 0 = 1, UND 1 = 1. 0 ODER 0 = 0. Ist sie ausgeschaltet, gibt es nie Alarm.', gen=[.01, .01, .01]),
 mc('pk-hoer', 'Hörgerät', 'Was macht ein Transistor im Hörgerät?', ['Er verstärkt das schwache Signal des Mikrofons mit Energie aus der Batterie.', 'Er sammelt Schall.', 'Er macht aus Lärm Energie.', 'Er kühlt das Ohr.'], ['Das macht das Mikrofon.', 'Dafür wäre Schall viel zu schwach.', 'Mit Kühlung hat er nichts zu tun.'], 'Klein steuert groß.', 'Das kleine Mikrofonsignal steuert den größeren Strom für den Lautsprecher.'),
 mc('pk-daemm', 'Dämmerungslicht', 'Eine Lampe soll bei Dunkelheit angehen. Der Lichtsensor leitet bei Licht gut, im Dunkeln schlecht. Wann bekommt die Basis Strom, wenn der Sensor den Basisstrom bei Licht zum Minuspol ableitet?', ['im Dunkeln', 'bei hellem Licht', 'immer', 'nie'], ['Bei Licht leitet der Sensor den Strom an der Basis vorbei.', 'Dann wäre es kein Dämmerungslicht.', 'Im Dunkeln bleibt der Strom für die Basis übrig.'], 'Der Sensor nimmt der Basis bei Licht den Strom weg.', 'Im Dunkeln leitet der Sensor kaum, der Strom fließt in die Basis, die Lampe geht an.'),
 zu('pk-sensor', 'Sensor und Gerät', 'Welcher Sensor gehört vor die Basis?', [['Dämmerungslicht', 'Lichtsensor'], ['Frostwarner', 'Temperatursensor'], ['Klatschschalter', 'Mikrofon'], ['Pegelmelder im Keller', 'zwei blanke Drähte']], 'Was soll gemessen werden?', 'Licht, Temperatur, Schall, Wasser.'),
 mc('pk-moore', 'Gesetz oder Trend?', 'Warum ist das „Mooresche Gesetz“ kein physikalisches Gesetz?', ['Es beschreibt eine Entwicklung der Technik, die auch wieder enden kann.', 'Weil Moore kein Physiker war.', 'Weil es nur in Amerika gilt.', 'Weil man es nicht in Zahlen ausdrücken kann.'], ['Wer es formuliert hat, entscheidet nicht.', 'Gesetze der Natur gelten überall, ein Trend hängt nicht am Land.', 'Doch, die Verdopplung ist eine Zahl.'], 'Könnte die Industrie damit aufhören?', 'Naturgesetze gelten immer. Ein Trend hängt von Menschen, Geld und Grenzen der Technik ab.'),
])

# ===================================================================================================================== mini
B.neu('mini')
T('Wer gießt die Tomaten?', """**In den Ferien ist niemand zu Hause. Wie könnte ein Gerät die Tomaten nur dann gießen, wenn sie es brauchen?** Was muss es können?

| | Meine Vermutung |
| A | Es muss nur pünktlich einschalten. |
| B | Es muss etwas messen, entscheiden und handeln. |
| C | Es muss ein Roboter mit Armen sein. |

Begründe deine Wahl in einem Satz.""")
T('Messen, entscheiden, handeln', """**Jedes automatische Gerät hat drei Teile.**

[[Bild po-eva]]

[[Klick]]

| | heißt | bei den Tomaten |
| Eingabe | Sensor | [[+]] Feuchtigkeitssensor |
| Verarbeitung | Mikrocontroller | [[+]] vergleicht mit einem Grenzwert |
| Ausgabe | Aktor | [[+]] kleine Pumpe |

[[Klick]]

> **EVA:** **E**ingabe, **V**erarbeitung, **A**usgabe. Ein **Mikrocontroller** ist ein winziger Computer auf einem Chip, zum Beispiel auf dem micro:bit oder am Arduino.

[[Klick]]

So sieht das Programm in Worten aus:

| Zeile | Anweisung |
| 1 | wiederhole immer: |
| 2 | [[+]] miss die Feuchtigkeit |
| 3 | [[+]] wenn sie kleiner als 30 % ist: Pumpe 5 Sekunden ein |
| 4 | [[+]] warte 10 Minuten |""")
T('Das nervöse Fenster', """**Ein Glashaus soll sein Fenster selbst öffnen, wenn es zu warm wird.** Stell die Regel ein und lass einen Tag laufen.

[[Animation posens]]

[[Klick]]

| Abstand zwischen Ein und Aus | Der Motor schaltet … |
| 0 °C | [[+]] ständig, er geht bald kaputt |
| 3 °C | [[+]] viel seltener |
| 6 °C | [[+]] noch seltener, aber die Temperatur schwankt stark |

[[Klick]]

> Gute Regelungen schalten bei **einem** Wert ein und bei einem **anderen** wieder aus. Den Abstand nennt man **Hysterese**. So arbeitet auch der Kühlschrank.""")
A('Übung 1', [
 ein('eva', 'Eingabe, Verarbeitung, Ausgabe', 'Ein Bewegungsmelder schaltet das Licht im Stiegenhaus. Und andere Geräte …', ['Eingabe', 'Verarbeitung', 'Ausgabe'], [['Temperatursensor', 'Eingabe'], ['Motor', 'Ausgabe'], ['Mikrocontroller', 'Verarbeitung'], ['Lautsprecher', 'Ausgabe'], ['Taster', 'Eingabe'], ['Lichtsensor', 'Eingabe']], 'Sensor oder Aktor?', 'Eingabe: Sensoren und Taster. Verarbeitung: Mikrocontroller. Ausgabe: Motor und Lautsprecher.'),
 mc('regel', 'Kühlschrank', 'Ein Kühlschrank kühlt ab 7 °C und hört bei 4 °C auf. Warum nicht ab 5 °C bis 5 °C?', ['Der Motor würde ständig ein- und ausschalten.', 'Dann wäre es zu kalt.', 'Dann bräuchte er kein Kabel.', 'Weil 5 °C verboten sind.'], ['Die Temperatur wäre sogar genauer.', 'Energie braucht er immer.', 'Es geht um das Schalten, nicht um den Wert.'], 'Denk an das nervöse Fenster.', 'Mit 3 °C Abstand läuft der Motor seltener, dafür länger. Das schont ihn.'),
])
T('Vom Messwert zur Zahl', """**Der Sensor liefert eine Spannung zwischen 0 V und 3 V. Der Mikrocontroller kennt nur Zahlen von 0 bis 1000.** Was heißt 400?

[[Klick]]

~ U = [[400 | 1000]] · 3 V [[+]] = 1,2 V

[[Klick]]

Woher weiß das Programm, ob das trocken oder nass ist? [[+]] Man muss **kalibrieren**: in trockener und in nasser Erde messen und die Werte aufschreiben.

| | Zahl |
| ganz trocken | 200 |
| ganz nass | 800 |
| Grenze „gießen“ bei halb feucht | [[+]] 500 |

[[Klick]]

Vereinfachung: Echte Mikrocontroller zählen meist bis 1023 oder 4095. [[+]] Das sind 2 hoch 10 und 2 hoch 12, jeweils minus 1.""")
T('Euer Funktionsmodell', """**Plant ein eigenes Gerät.** Ihr braucht kein fertiges Gerät, ein guter Plan genügt.

Ideen: Lüftungs-Ampel für das Klassenzimmer (CO₂), Fahrrad-Alarm, Vogelfutter-Zähler, Trinkerinnerung, Dämmerungslicht.

| Schritt | Frage |
| 1 | Welches Problem löst das Gerät, und für wen? |
| 2 | Welcher Sensor, welcher Aktor? |
| 3 | Programm in Worten: „wenn …, dann …, sonst …“ |
| 4 | Skizze der Schaltung |
| 5 | Wie testet ihr, ob es funktioniert? |
| 6 | Was kann schiefgehen? |

[[Klick]]

**Beispiel Lüftungs-Ampel:**

| wenn CO₂ … | dann |
| unter 1000 ppm | [[+]] grün |
| 1000 bis 1400 ppm | [[+]] gelb |
| über 1400 ppm | [[+]] rot, Fenster auf |""")
A('Übung 2', [
 tab('zahl', 'Zahl und Spannung', 'Der Mikrocontroller macht aus 0 V bis 5 V eine Zahl von 0 bis 1000.', [['Spannung in V', 'Zahl'], ['5', '1000'], ['2,5', '?500'], ['?1', '200'], ['4', '?800']], '1 V entspricht 200.', '2,5 · 200 = 500; 200 : 200 = 1 V; 4 · 200 = 800.'),
 mc('fehler', 'Finde den Fehler', 'Programm: „wenn es dunkel ist, Licht ein“. Das Licht geht an, aber am Morgen nie mehr aus. Was fehlt?', ['ein „sonst Licht aus“', 'eine stärkere Lampe', 'ein zweiter Lichtsensor', 'eine Batterie'], ['Die Helligkeit ist nicht das Problem.', 'Der eine Sensor genügt.', 'Strom ist ja da, das Licht brennt.'], 'Was tut das Programm, wenn es hell ist?', 'Ein Computer macht nur, was dasteht. Für „hell“ muss man auch etwas festlegen.'),
])
T('Alles automatisch?', """**In vielen Jugendzimmern sitzen heute mehr Mikrocontroller als 1970 in ganz Österreich Computer standen.** Ist das gut?

| | dafür | dagegen |
| Auto bremst von selbst | [[+]] weniger Unfälle | [[+]] Fehlalarme, man verlässt sich darauf |
| Kassa ohne Personal | [[+]] schnell | [[+]] Arbeitsplätze, Hilfe fehlt |
| Uhr misst Puls und Schlaf | [[+]] früh Krankheiten erkennen | [[+]] Wer bekommt die Daten? |
| Kühlschrank mit Internet | [[+]] Einkaufsliste | [[+]] Strom, nach wenigen Jahren keine Updates |

[[Klick]]

**Debatte:** Wählt ein Beispiel. Eine Gruppe ist dafür, eine dagegen. Am Ende formuliert ihr gemeinsam eine Bedingung, unter der beide zustimmen können.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | EVA | Eingabe, Verarbeitung, Ausgabe |
> | Sensor | macht aus Licht, Wärme, Feuchtigkeit eine Spannung |
> | Aktor | Motor, Lampe, Lautsprecher, Pumpe |
> | Mikrocontroller | winziger Computer, führt wenn-dann-Regeln aus |
> | Hysterese | Abstand zwischen Ein und Aus |
> | kalibrieren | Messwerte mit bekannten Fällen vergleichen |

**Rückblick:** B ist richtig. Ein Schalter mit Zeituhr (A) gießt auch, wenn es gerade geregnet hat.""")
A('Selbsttest', [
 zu('st', 'Gerät und Regel', 'Ordne zu.', [['Rauchmelder', 'wenn Rauch, dann Ton'], ['Thermostat', 'wenn zu kalt, dann heizen'], ['Einparkhilfe', 'wenn näher, dann schneller piepsen'], ['Regensensor am Auto', 'wenn nass, dann wischen']], 'Wenn … dann …', 'Jedes Gerät vergleicht einen Messwert mit einer Regel.'),
 mc('st', 'Der Sensor spinnt', 'Der Feuchtigkeitssensor fällt aus und meldet immer 0. Was macht die Gießanlage?', ['Sie gießt immer weiter. Das Programm braucht eine Sicherung, zum Beispiel höchstens 3-mal am Tag.', 'Sie merkt den Fehler von selbst.', 'Sie gießt nie.', 'Sie ruft den Gärtner an.'], ['Nur, wenn man das programmiert hat.', '0 heißt für das Programm „ganz trocken“.', 'Dafür bräuchte sie eine eigene Funktion.'], 'Was bedeutet 0 für das Programm?', 'Gute Technik rechnet mit Fehlern. Man plant Grenzen und Warnungen ein.'),
])
PF('Sensoren und Mini-Computer', 'Messen, entscheiden, handeln: ein Glashaus regeln, ein eigenes Gerät planen und überlegen, was automatisch gehen soll.')
PK([
 ein('pk-eva', 'Die Schiebetür', 'Automatische Tür im Supermarkt: Was ist was?', ['Eingabe', 'Verarbeitung', 'Ausgabe'], [['Radar über der Tür', 'Eingabe'], ['Motor der Tür', 'Ausgabe'], ['Steuerung im Kasten', 'Verarbeitung'], ['Notfalltaste', 'Eingabe'], ['Warnton', 'Ausgabe']], 'Was misst, was entscheidet, was handelt?', 'Radar und Taste: Eingabe. Steuerung: Verarbeitung. Motor und Ton: Ausgabe.'),
 lue('pk-prog', 'Programm für das Nachtlicht', 'wenn Helligkeit {{kleiner|größer}} als 100, dann Licht {{ein|aus}}, sonst Licht {{aus|ein}}. Damit es in der Dämmerung nicht flackert, schaltet es erst bei {{mehr als 150|genau 100|weniger als 50}} wieder aus.', 'Der Ausschaltwert muss über dem Einschaltwert liegen.', 'Kleiner als 100: ein. Sonst aus, und zwar erst über 150 (Hysterese).'),
 tab('pk-kal', 'Kalibrieren', 'Ein Sensor zeigt bei 0 °C die Zahl 100 und bei 50 °C die Zahl 600. Dazwischen gleichmäßig.', [['Temperatur in °C', 'Zahl'], ['0', '100'], ['10', '?200'], ['25', '?350'], ['?40', '500']], 'Je Grad wächst die Zahl um 10.', '500 : 50 = 10 je Grad. 100 + 100 = 200; 100 + 250 = 350; (500 − 100) : 10 = 40 °C.'),
 mc('pk-oft', 'Wie oft messen?', 'Ein Sensor mit Batterie soll ein Jahr lang die Temperatur im Wald messen. Was spart am meisten Energie?', ['alle 30 Minuten kurz messen und dazwischen schlafen', 'jede Sekunde messen', 'das Display dauernd eingeschaltet lassen', 'die Messwerte laut ansagen'], ['So schnell ändert sich die Temperatur nicht.', 'Im Wald schaut niemand hin.', 'Lautsprecher brauchen viel Energie.'], 'Wie schnell ändert sich die Messgröße?', 'Mikrocontroller können schlafen und brauchen dann fast keinen Strom.'),
 mc('pk-wahl', 'Messen oder überwachen?', 'Eine Schule will mit CO₂-Sensoren lüften. Jemand schlägt vor, zusätzlich Kameras einzubauen, um die Personen zu zählen. Was ist ein gutes Argument dagegen?', ['Für das Lüften genügt der CO₂-Wert. Man soll nur messen, was man wirklich braucht.', 'Kameras sind zu klein.', 'CO₂ kann man nicht messen.', 'Kameras brauchen keinen Strom.'], ['Die Größe ist kein Argument.', 'Doch, mit günstigen Sensoren.', 'Doch, und das wäre kein Nachteil.'], 'Datenschutz.', 'Datensparsamkeit: So wenig Daten wie möglich, so viele wie nötig.'),
 tab('pk-co2', 'Die Lüftungs-Ampel', 'Im Klassenzimmer steigt der CO₂-Wert in 10 Minuten um 200 ppm. Nach dem Lüften sind es 500 ppm.', [['Minuten', 'ppm'], ['0', '500'], ['20', '?900'], ['?45', '1400']], 'Je Minute 20 ppm.', '500 + 20 · 20 = 900 ppm. 1400 − 500 = 900, 900 : 20 = 45 Minuten.'),
])
