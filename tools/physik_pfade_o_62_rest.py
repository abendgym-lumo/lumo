"""6. Klasse, vor allem Realgymnasium (bisheriger Lehrplan): Brechung und Beugung, Batterien, Drehmoment. Lernpfade brechung, batterie, drehmoment.
Brechzahlen Wasser 1,33, Glas 1,5, Diamant 2,4; Energiedichten gerundet: Blei-Akku 35, Lithium-Ionen 250, Benzin 12 000 Wh/kg."""
from physik_pfade_olib import BauO
B = BauO('6', 'Optik', 2)
T, A, PF, PK, mc, tab, zu, lue, ein, re = B.T, B.A, B.PF, B.PK, B.mc, B.tab, B.zu, B.lue, B.ein, B.re
BAU = [B]

# ===================================================================================================================== brechung
B.neu('brechung')
T('Der tiefe Pool', """**Ein Schwimmbecken sieht flacher aus, als es ist. Woran liegt das?** Was glaubst du?

| | Meine Vermutung |
| A | Wasser vergrößert alles. |
| B | Das Licht ändert an der Wasseroberfläche seine Richtung. |
| C | Das Auge wird vom Blau getäuscht. |

Begründe in einem Satz.""")
T('Licht wird langsamer', """**Ein Auto fährt schräg von der Straße in den Schlamm. Ein Vorderrad bremst zuerst. Was passiert mit der Richtung?**

[[Klick]]

Das Auto dreht sich zum Schlamm hin. Genauso macht es eine Lichtwelle.

[[Bild po-fronten]]

| Stoff | c in km/s | Brechzahl n |
| Vakuum, Luft | 300 000 | 1 |
| Wasser | [[+]] 225 000 | [[+]] 1,33 |
| Glas | [[+]] 200 000 | [[+]] 1,5 |
| Diamant | [[+]] 125 000 | [[+]] 2,4 |

[[Klick]]

> ~ n = [[c | c_Stoff]]
> | Zeichen | Bedeutung | Einheit |
> | n | Brechzahl | ohne Einheit |
> | c | Lichtgeschwindigkeit im Vakuum | [c] = 1 km/s |
> | c_Stoff | Lichtgeschwindigkeit im Stoff | [c] = 1 km/s |
> **In Worten:** n = 1,5 heißt: Im Vakuum ist Licht 1,5-mal so schnell wie im Stoff. Wäre es im Stoff halb so schnell, wäre n = 2.""")
T('Messstation: Winkel ablesen', """**Wie stark wird Licht gebrochen?** Gemessen wird immer vom **Lot**, der gestrichelten Linie senkrecht zur Oberfläche.

[[Animation pobrech]]

[[Klick]]

| von Luft in Wasser: Einfallswinkel | Brechungswinkel |
| 0° | 0° |
| 30° | [[+]] 22° |
| 45° | [[+]] 32° |
| 60° | [[+]] 41° |

[[Klick]]

> **Brechung:** In einen Stoff, in dem Licht langsamer ist, wird es **zum Lot hin** gebrochen. Hinaus wird es **vom Lot weg** gebrochen.

Genau rechnet man mit dem Sinus: n₁ · sin α = n₂ · sin β. [[+]] In Worten: Im Stoff mit der größeren Brechzahl ist der Winkel zum Lot kleiner. Der doppelte Einfallswinkel gibt aber nicht den doppelten Brechungswinkel, das siehst du in der Tabelle bei 30° und 60°.""")
A('Übung 1', [
 lue('lot', 'Zum Lot oder vom Lot?', 'Licht geht von Luft in Glas: Es wird {{langsamer|schneller}} und {{zum Lot hin|vom Lot weg}} gebrochen. Beim Austritt wird es wieder {{schneller|langsamer}} und {{vom Lot weg|zum Lot hin}} gebrochen. Trifft es senkrecht auf, wird es {{gar nicht|besonders stark}} gebrochen.', 'Auto und Schlamm.', 'Langsamer, zum Lot; schneller, vom Lot; senkrecht gar nicht.'),
 tab('n', 'Brechzahl', 'Rechne mit c = 300 000 km/s.', [['Stoff', 'Lichtgeschwindigkeit in km/s', 'n'], ['Glas', '200 000', '?1,5'], ['Kunststoff', '187 500', '?1,6'], ['Kristall', '?150000', '2']], '300 000 durch die Geschwindigkeit.', '300 : 200 = 1,5; 300 : 187,5 = 1,6; 300 000 : 2 = 150 000 km/s.', gen=[.02, .02, 1000]),
])
T('Gefangenes Licht', """**Tauch unter und schau schräg nach oben: Ab einem gewissen Winkel ist die Wasseroberfläche ein Spiegel.** Finde den Winkel. Wähle „Wasser → Luft“.

[[Animation pobrech]]

[[Klick]]

| | Grenzwinkel |
| Wasser | [[+]] rund 49° |
| Glas | [[+]] rund 42° |
| Diamant | [[+]] rund 24° |

[[Klick]]

> **Totalreflexion:** Will Licht aus einem Stoff mit größerer in einen mit kleinerer Brechzahl und ist der Winkel zu flach, wird es **vollständig** reflektiert.

[[Klick]]

| Anwendung | Nutzen |
| Glasfaser | [[+]] Licht läuft im Zickzack kilometerweit, trägt das Internet |
| Endoskop | [[+]] Blick in den Magen |
| Diamant | [[+]] funkelt, weil Licht oft hin und her geworfen wird |
| Rückstrahler am Rad | [[+]] kleine Prismen werfen Licht zurück |""")
T('Warum der Regenbogen Farben hat', """**Weißes Licht geht durch ein Prisma, heraus kommen Farben. Hat das Glas sie gemacht?**

[[Bild po-prisma]]

[[Klick]]

Nein. Blaues Licht ist in Glas und Wasser etwas **langsamer** als rotes. [[+]] Darum wird es stärker gebrochen, und die Farben trennen sich (**Dispersion**).

[[Klick]]

**Regenbogen:** Das Licht wird beim Eintritt in den Tropfen gebrochen, hinten reflektiert und beim Austritt wieder gebrochen. Wo muss die Sonne stehen? [[+]] Immer hinter dir.""")
T('Um die Ecke', """**Du hörst jemanden um die Ecke reden, siehst ihn aber nicht. Warum kommt der Schall herum und das Licht nicht?** Verändere die Breite der Öffnung.

[[Animation pobeug]]

[[Klick]]

| Öffnung | dahinter |
| viel breiter als die Wellenlänge | [[+]] Welle geht gerade weiter, scharfer Schatten |
| ungefähr so breit wie die Wellenlänge | [[+]] Welle breitet sich in alle Richtungen aus |

[[Klick]]

> **Beugung:** Wellen laufen um Hindernisse herum. Das merkt man stark, wenn die Öffnung **nicht viel größer als die Wellenlänge** ist.

| | Wellenlänge | Türöffnung 1 m |
| Stimme | rund 1 m | [[+]] starke Beugung |
| Licht | rund 0,0005 mm | [[+]] keine merkliche Beugung |""")
A('Übung 2', [
 mc('speer', 'Der Reiher', 'Ein Reiher steht am Ufer und sieht schräg einen Fisch im Wasser. Wohin muss er stoßen?', ['tiefer, als er den Fisch sieht', 'höher, als er den Fisch sieht', 'genau dorthin, wo er ihn sieht', 'das ist Zufall'], ['Der Fisch scheint höher zu sein, als er ist.', 'Dann stößt er darüber vorbei.', 'Die Brechung ist berechenbar, Reiher lernen sie.'], 'Auch der Pool sieht flacher aus.', 'Der Lichtstrahl knickt an der Oberfläche. Das Gehirn denkt ihn gerade weiter, darum scheint der Fisch höher.'),
 ein('beug', 'Brechung, Totalreflexion oder Beugung?', 'Was steckt dahinter?', ['Brechung', 'Totalreflexion', 'Beugung'], [['Brille', 'Brechung'], ['Glasfaserkabel', 'Totalreflexion'], ['Schall kommt um die Hausecke', 'Beugung'], ['Regenbogenfarben im Prisma', 'Brechung'], ['Radioempfang hinter einem Hügel', 'Beugung'], ['Endoskop', 'Totalreflexion']], 'Knick, Spiegel oder Herumlaufen?', 'Brille, Prisma: Brechung. Glasfaser, Endoskop: Totalreflexion. Schall und Radiowellen: Beugung.'),
])
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Brechung | Richtungsänderung, weil die Geschwindigkeit anders ist |
> | Brechzahl | n = c : c_Stoff; Wasser 1,33; Glas 1,5 |
> | langsamer | zum Lot hin |
> | Totalreflexion | nur von n groß nach n klein, ab dem Grenzwinkel |
> | Dispersion | Blau wird stärker gebrochen als Rot |
> | Beugung | deutlich, wenn die Öffnung etwa so groß wie λ ist |

**Rückblick:** B ist richtig. Ein Pool mit 2 m Tiefe sieht von oben nur rund 1,5 m tief aus. Warum ist das gefährlich? [[+]] Nichtschwimmer unterschätzen die Tiefe.""")
A('Selbsttest', [
 mc('st', 'Glasstab im Öl', 'Ein Glasstab verschwindet in einem bestimmten Öl, man sieht ihn nicht mehr. Warum?', ['Öl und Glas haben dieselbe Brechzahl, das Licht wird nicht gebrochen.', 'Das Öl löst das Glas auf.', 'Das Öl ist undurchsichtig.', 'Das Glas wird unendlich dünn.'], ['Beim Herausziehen ist er wieder da.', 'Man sieht ja hindurch.', 'Die Form ändert sich nicht.'], 'Warum sieht man Glas überhaupt?', 'Man erkennt durchsichtige Dinge nur an Brechung und Spiegelung an der Grenze. Gleiche Brechzahl: keine Grenze für das Licht.'),
 lue('st', 'Glasfaser', 'In der Glasfaser läuft Licht durch {{Totalreflexion|Beugung|Dispersion}}. Der Kern muss eine {{größere|kleinere}} Brechzahl haben als der Mantel. Biegt man die Faser zu stark, wird der Winkel zum Lot {{zu klein|zu groß}}, und Licht {{tritt aus|wird schneller}}.', 'Grenzwinkel.', 'Totalreflexion, größere Brechzahl innen, Winkel zu klein, Licht tritt aus.'),
])
PF('Brechung, Totalreflexion und Beugung', 'Warum der Pool flacher aussieht, wie Glasfaser Licht gefangen hält und warum Schall um die Ecke kommt.')
PK([
 tab('pk-zeit', 'Internet durch Glas', 'In der Glasfaser läuft Licht mit 200 000 km/s.', [['Strecke', 'km', 'Zeit in ms'], ['Linz bis Wien', '200', '?1'], ['Linz bis New York', '7000', '?35']], '200 km in einer Millisekunde.', '200 : 200 000 s = 0,001 s = 1 ms; 7000 : 200 = 35 ms.'),
 mc('pk-loeffel', 'Löffel im Glas', 'Ein Löffel im Wasserglas sieht geknickt aus. Was zeigt das?', ['Das Licht vom unteren Teil wird beim Austritt gebrochen.', 'Der Löffel ist wirklich verbogen.', 'Wasser ist magnetisch.', 'Das Glas ist schmutzig.'], ['Herausgenommen ist er gerade.', 'Mit Magnetismus hat das nichts zu tun.', 'Es geht auch mit sauberem Glas.'], 'Was macht das Licht an der Oberfläche?', 'Das Gehirn nimmt an, dass Licht gerade läuft. Darum sehen wir den Löffel an der falschen Stelle.'),
 mc('pk-senk', 'Genau von oben', 'Du schaust senkrecht auf eine Münze im Wasser. Ist sie seitlich verschoben?', ['Nein, senkrecht wird nichts zur Seite gebrochen. Sie scheint nur näher.', 'Ja, nach links.', 'Ja, um 49°.', 'Sie ist unsichtbar.'], ['Bei 0° gibt es keinen Knick.', '49° ist der Grenzwinkel der Totalreflexion.', 'Man sieht sie gut.'], 'Einfallswinkel 0°.', 'Bei 0° geht Licht gerade durch. Der Abstand wirkt trotzdem kleiner.'),
 mc('pk-fern', 'Fata Morgana', 'Über heißem Asphalt sieht man manchmal „Wasserpfützen“, die verschwinden, wenn man näher kommt. Was ist das?', ['Licht vom Himmel wird in der heißen, dünneren Luft über der Straße so gebogen, dass es wie gespiegelt aussieht.', 'Es ist wirklich Wasser, das schnell verdunstet.', 'Der Asphalt schmilzt.', 'Die Augen sind überhitzt.'], ['Hingehen zeigt: Es ist trocken.', 'Dafür ist es nicht heiß genug.', 'Auch eine Kamera sieht es.'], 'Heiße Luft hat eine etwas kleinere Brechzahl.', 'Bei sehr flachem Winkel wirkt das wie eine Totalreflexion. Man sieht ein Stück Himmel auf der Straße.'),
 zu('pk-farbe', 'Reihenfolge der Farben', 'Ordne nach der Stärke der Brechung.', [['am wenigsten gebrochen', 'Rot'], ['mittel', 'Grün'], ['am stärksten gebrochen', 'Violett']], 'Kurze Wellenlänge, starke Brechung.', 'Rot, Grün, Violett.'),
 mc('pk-wlan', 'WLAN durch die Tür', 'WLAN hat eine Wellenlänge von rund 12 cm. Warum kommt es um Ecken besser herum als Licht?', ['Die Wellenlänge ist ähnlich groß wie Spalten und Kanten im Haus, darum ist die Beugung deutlich.', 'WLAN ist schneller als Licht.', 'WLAN ist heller.', 'WLAN braucht Luft zum Ausbreiten.'], ['Beide sind gleich schnell.', 'Es ist unsichtbar.', 'Auch im Vakuum kommt es voran.'], 'Vergleiche λ mit der Öffnung.', 'Dazu kommen Reflexionen an Wänden. Licht mit 0,0005 mm Wellenlänge wird an der Tür praktisch nicht gebeugt.'),
])

# ===================================================================================================================== batterie
B.neu('batterie', 'Elektrizität')
T('Strom aus der Zitrone', """**Steckt man einen Zinknagel und eine Kupfermünze in eine Zitrone, misst man rund 1 V. Woher kommt die Energie?** Was glaubst du?

| | Meine Vermutung |
| A | aus der Säure der Zitrone, sie ist voller Strom |
| B | aus dem Zink, das sich langsam auflöst |
| C | aus der Hand, die die Zitrone hält |

Begründe in einem Satz.""")
T('Zwei verschiedene Metalle', """**Was passiert mit zwei gleichen Metallen?** Probiere die Paare durch.

[[Animation pozelle]]

[[Klick]]

| Paar mit Kupfer | Spannung im Idealfall |
| Magnesium | [[+]] 2,7 V |
| Zink | [[+]] 1,1 V |
| Eisen | [[+]] 0,8 V |
| Kupfer | [[+]] 0 V |

[[Klick]]

| Wo? | Was passiert? |
| Zink ist unedel | [[+]] gibt leicht Elektronen ab, geht in Lösung: **Minuspol** |
| Kupfer ist edel | [[+]] nimmt Elektronen auf: **Pluspol** |
| außen im Draht | [[+]] fließen Elektronen vom Zink zum Kupfer |
| innen in der Lösung | [[+]] wandern Ionen und schließen den Kreis |

[[Klick]]

> Eine **Batterie** wandelt **chemische** in **elektrische** Energie um. Die Spannung hängt von den beiden Stoffen ab, **nicht** von ihrer Größe.""")
T('Was steht auf dem Akku?', """**Auf einem Handyakku steht 3,8 V und 4 Ah. Was bedeutet das?**

[[Klick]]

**Ah** heißt Amperestunden: 4 Ah liefern 4 A eine Stunde lang oder 1 A vier Stunden lang. Wie lange reicht der Akku bei 0,4 A? [[+]] Zehn Stunden.

[[Klick]]

Wie viel Energie ist das?

~ U = 3,8 V
~ Q = 4 Ah
~ E = U · Q [[+]] ≈ 15 Wh [[+]] = 0,015 kWh

[[Klick]]

> ~ E = U · Q
> | Zeichen | Bedeutung | Einheit |
> | E | gespeicherte Energie | [E] = 1 Wh |
> | U | Spannung | [U] = 1 V |
> | Q | Ladung („Kapazität“) | [Q] = 1 Ah |
> **In Worten:** Doppelte Spannung: doppelte Energie. Doppelte Ladung: auch doppelte Energie.

[[Klick]]

Handy laden kostet also: [[+]] 0,015 kWh · 30 Cent, das ist rund ein halber Cent.""")
A('Übung 1', [
 tab('akku', 'Akkus vergleichen', 'E = U · Q', [['', 'U in V', 'Q in Ah', 'E in Wh'], ['E-Bike', '36', '15', '?540'], ['Laptop', '12', '5', '?60'], ['Autobatterie', '12', '?50', '600']], 'Volt mal Amperestunden ist Wattstunden.', '36 · 15 = 540 Wh; 12 · 5 = 60 Wh; 600 : 12 = 50 Ah.'),
 mc('gross', 'AA oder D?', 'Eine kleine AA-Batterie und eine dicke D-Batterie haben beide 1,5 V. Was ist bei der dicken anders?', ['Sie enthält mehr Stoff, also mehr Energie, und hält länger.', 'Sie hat heimlich mehr Spannung.', 'Nichts, sie ist nur größer verpackt.', 'Sie hat weniger Energie.'], ['Die Spannung hängt nur von den Stoffen ab.', 'Man merkt den Unterschied bei der Laufzeit.', 'Umgekehrt.'], 'Was hängt von der Größe ab?', 'Gleiche Stoffe, gleiche Spannung. Mehr Stoff heißt mehr Amperestunden.'),
])
T('Hintereinander oder nebeneinander', """**Die Fernbedienung braucht 3 V, die Batterie liefert 1,5 V. Was tun?**

[[Klick]]

| Schaltung | Spannung | hält |
| 2 Batterien in Serie (Plus an Minus) | [[+]] 3 V | [[+]] gleich lang |
| 2 Batterien parallel (Plus an Plus) | [[+]] 1,5 V | [[+]] doppelt so lang |

[[Klick]]

Ein E-Auto hat zum Beispiel 100 Zellen mit 3,7 V in Serie. Welche Spannung ist das?

~ U = 100 · 3,7 V [[+]] = 370 V

[[Klick]]

Warum leuchtet die Taschenlampe mit alten Batterien schwach, obwohl das Messgerät noch 1,4 V zeigt? [[+]] Der **Innenwiderstand** ist gewachsen. Sobald Strom fließt, bleibt ein Teil der Spannung in der Batterie.""")
T('Wie viel passt in ein Kilogramm?', """**Warum fliegen große Flugzeuge noch nicht mit Akkus?**

[[Bild po-dichte]]

[[Klick]]

| | Energie je kg |
| Blei-Akku | [[+]] rund 35 Wh |
| Lithium-Ionen-Akku | [[+]] rund 250 Wh |
| Müsliriegel | [[+]] rund 4700 Wh |
| Benzin | [[+]] rund 12 000 Wh |

[[Klick]]

Benzin enthält rund 50-mal so viel Energie je Kilogramm wie ein guter Akku. Warum fahren E-Autos trotzdem gut? [[+]] Der E-Motor nutzt rund 80 bis 90 %, der Benzinmotor nur rund 25 %. Und beim Bremsen lädt der Akku wieder auf.""")
A('Übung 2', [
 tab('serie', 'Schaltungen', 'Jede Zelle: 1,5 V und 2 Ah.', [['Schaltung', 'U in V', 'Q in Ah'], ['4 in Serie', '?6', '2'], ['3 parallel', '1,5', '?6'], ['2 in Serie', '?3', '?2']], 'Serie: Spannungen addieren. Parallel: Ladungen addieren.', '4 · 1,5 = 6 V; 3 · 2 = 6 Ah; 3 V und 2 Ah.'),
 mc('alt', 'Alt und neu gemischt', 'Warum soll man alte und neue Batterien nicht mischen?', ['Die alte bremst die neue und kann auslaufen, weil sie zu weit entladen wird.', 'Die neue wird dann alt angesteckt.', 'Die Spannung wird zu hoch.', 'Es ist egal.'], ['Batterien haben keine Krankheiten.', 'Sie wird eher zu klein.', 'Auslaufende Batterien zerstören Geräte.'], 'In Serie fließt durch alle derselbe Strom.', 'Die leere Zelle wird weiter „durchgedrückt“, bis sie beschädigt ist.'),
])
T('Die andere Seite', """**Akkus machen die Energiewende möglich. Was ist der Preis?** Sammelt zu zweit, dann deckt auf.

| Frage | Antwort |
| Woher kommen Lithium, Kobalt, Nickel? | [[+]] vor allem Australien, Chile, Kongo, Indonesien; teils unter schlechten Arbeitsbedingungen |
| Wie viel CO₂ steckt im Bau eines Autoakkus? | [[+]] einige Tonnen, je nach Strommix im Werk |
| Was passiert danach? | [[+]] zweites Leben als Hausspeicher, dann Recycling |
| Was kann ich tun? | [[+]] Akku länger nutzen, tauschen statt neues Gerät, nie in den Restmüll (Brandgefahr) |

[[Klick]]

**Stellung nehmen:** Soll jedes Handy so gebaut sein, dass man den Akku selbst tauschen kann? Die EU verlangt ab Februar 2027 leicht austauschbare Akkus in tragbaren Geräten. Nenn ein Argument der Hersteller dagegen und deine Antwort darauf.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Batterie | chemische Energie wird elektrische |
> | Spannung | hängt von den Stoffen ab |
> | Ladung in Ah | hängt von der Größe ab |
> | Energie | E = U · Q: Spannung mal Ladung |
> | Serie | Spannungen addieren |
> | parallel | Ladungen addieren |

**Rückblick:** B ist richtig. Woran merkt man es? [[+]] Der Zinknagel wird mit der Zeit dünner. Die Zitrone dient nur als Lösung, in der Ionen wandern.""")
A('Selbsttest', [
 lue('st', 'In der Batterie', 'Das unedle Metall gibt {{Elektronen|Protonen|Neutronen}} ab und ist der {{Minuspol|Pluspol}}. Außen fließen die Elektronen durch den {{Draht|Becher}}, innen wandern {{Ionen|Elektronen|Neutronen}}. Ist das Zink verbraucht, ist die Batterie {{leer|voll}}.', 'Zink und Kupfer.', 'Elektronen, Minuspol, Draht, Ionen, leer.'),
 mc('st', 'Länger spielen', 'Dein Controller braucht 2 Zellen in Serie (3 V). Wie spielst du doppelt so lange, ohne ihn zu beschädigen?', ['mit Zellen, die doppelt so viele Amperestunden haben', 'mit 4 Zellen in Serie', 'mit einer Zelle', 'mit umgedrehten Zellen'], ['6 V wären zu viel für das Gerät.', '1,5 V sind zu wenig.', 'Dann läuft er gar nicht.'], 'Die Spannung muss gleich bleiben.', 'Gleiche Spannung, mehr Ladung.'),
])
PF('Energie aus Batterien', 'Warum zwei Metalle eine Spannung ergeben, was 4 Ah bedeuten, Serie und parallel, und was Akkus der Umwelt kosten.')
PK([
 re('pk-dauer', 'Wie lange hält sie?', 'Ein Akku hat {q} Ah. Die Lampe braucht 0,5 A. Wie viele Stunden leuchtet sie?', {'q': [2, 3, 5]}, 'q/0.5', 'h', 'Ladung durch Strom.', '{q} Ah : 0,5 A = {=ERG} h.', [['q*0.5', 'Dividieren.']]),
 tab('pk-zellen', 'Wie viele Zellen?', 'Eine Lithium-Zelle hat 3,6 V.', [['Gerät', 'Spannung', 'Zellen in Serie'], ['Akkuschrauber', '18 V', '?5'], ['E-Bike', '36 V', '?10'], ['E-Auto', '360 V', '?100']], 'Durch 3,6.', '18 : 3,6 = 5; 36 : 3,6 = 10; 360 : 3,6 = 100.'),
 mc('pk-gleich', 'Zwei Kupfernägel', 'Jemand steckt zwei Kupfernägel in die Zitrone und misst 0 V. Was hat er falsch gemacht?', ['Er braucht zwei verschiedene Metalle.', 'Die Zitrone ist zu klein.', 'Er muss die Zitrone schütteln.', 'Kupfer leitet nicht.'], ['Auch eine riesige Zitrone hilft nicht.', 'Schütteln ändert die Stoffe nicht.', 'Kupfer leitet sehr gut.'], 'Wovon hängt die Spannung ab?', 'Ohne Unterschied gibt keiner leichter Elektronen ab als der andere.'),
 mc('pk-rekord', 'Rekord-Zitronen', 'Mit 10 Zitronen in Serie (je 0,9 V) leuchtet eine LED nur schwach, obwohl 9 V reichen würden. Warum?', ['Die Zitronen haben einen großen Innenwiderstand und liefern nur sehr wenig Strom.', 'LEDs mögen keine Säure.', '9 V sind zu wenig für eine LED.', 'Der Strom ist sauer.'], ['Die LED hängt nur an den Drähten.', '2 bis 3 V genügen.', 'Strom hat keinen Geschmack.'], 'Was passiert mit der Spannung, wenn Strom fließt?', 'Sobald Strom fließt, bleibt fast die ganze Spannung in den Zitronen.'),
 ein('pk-muell', 'Wohin damit?', 'Wohin gehört das?', ['Sammelbox im Geschäft', 'Restmüll'], [['leere AA-Batterie', 'Sammelbox im Geschäft'], ['aufgeblähter Handyakku', 'Sammelbox im Geschäft'], ['zerbrochene Keramiktasse', 'Restmüll'], ['Knopfzelle', 'Sammelbox im Geschäft'], ['schmutziges Backpapier', 'Restmüll']], 'Was enthält wertvolle oder gefährliche Stoffe?', 'Alle Batterien und Akkus kann man in jedem Geschäft abgeben, das sie verkauft. Aufgeblähte Akkus nicht mehr laden und die Pole abkleben.'),
 tab('pk-auto', 'Reichweite', 'Ein E-Auto braucht 18 kWh auf 100 km.', [['Akku in kWh', 'Reichweite in km'], ['36', '?200'], ['54', '?300'], ['?90', '500']], 'Wie oft geht 18 hinein?', '36 : 18 = 2, also 200 km; 300 km; 5 · 18 = 90 kWh.'),
])

# ===================================================================================================================== drehmoment
B.neu('drehmoment', 'Impuls und Drehbewegungen')
T('Die festsitzende Schraube', """**Die Radmutter lässt sich nicht lösen. Die Mechanikerin steckt ein langes Rohr auf den Schraubenschlüssel, und es geht. Warum?** Was glaubst du?

| | Meine Vermutung |
| A | Durch das Rohr wird ihre Kraft größer. |
| B | Dieselbe Kraft dreht stärker, weil sie weiter außen angreift. |
| C | Das Rohr macht den Schlüssel schwerer. |

Begründe in einem Satz.""")
T('Kraft mal Hebelarm', """**Wie stark eine Kraft dreht, hängt von zwei Dingen ab.**

[[Bild po-schluessel]]

[[Klick]]

Sie zieht mit 200 N, einmal 0,2 m und einmal 0,6 m von der Schraube entfernt:

~ M₁ = 200 N · 0,2 m [[+]] = 40 N·m
~ M₂ = 200 N · 0,6 m [[+]] = 120 N·m

[[Klick]]

> ~ M = F · r
> | Zeichen | Bedeutung | Einheit |
> | M | Drehmoment | [M] = 1 N · m |
> | F | Kraft, senkrecht zum Hebelarm | [F] = 1 N |
> | r | Hebelarm, Abstand zur Drehachse | [r] = 1 m |
> **In Worten:** Doppelte Kraft: doppeltes Drehmoment. Doppelter Hebelarm: auch doppeltes Drehmoment.

[[Klick]]

Auf der Mutter steht „110 N·m“. Was heißt das? [[+]] So fest soll man sie anziehen, zum Beispiel mit 275 N in 0,4 m Abstand.""")
T('Der Kran darf nicht kippen', """**Warum kann ein Kran außen weniger heben als innen?** Hebe Lasten und halte ihn im Gleichgewicht.

[[Animation pokran]]

[[Klick]]

| Last | Abstand | Drehmoment der Last |
| 2 t (20 kN) | 10 m | [[+]] 200 kN·m |
| 2 t (20 kN) | 40 m | [[+]] 800 kN·m |
| 8 t (80 kN) | 10 m | [[+]] 800 kN·m |

[[Klick]]

> **Hebelgesetz:** Im Gleichgewicht sind die Drehmomente links und rechts gleich groß.
> ~ F₁ · r₁ = F₂ · r₂
> | Zeichen | Bedeutung | Einheit |
> | F₁, F₂ | Kraft links, Kraft rechts | [F] = 1 N |
> | r₁, r₂ | Hebelarm links, rechts | [r] = 1 m |
> **In Worten:** Wer doppelt so weit außen zieht, braucht nur die halbe Kraft.

Darum hängt am Kran ein Schild: außen 2 t, innen 8 t. Ein breiter Fuß und die Gewichte am Boden gleichen einen Unterschied aus, aber nur bis zu einer Grenze.""")
A('Übung 1', [
 tab('hebel', 'Gleichgewicht', 'Ergänze so, dass nichts kippt.', [['links: Kraft in N', 'Abstand in m', 'rechts: Kraft in N', 'Abstand in m'], ['300', '2', '600', '?1'], ['50', '4', '?100', '2'], ['20', '3', '?60', '1']], 'Kraft mal Abstand muss gleich sein.', '600 : 600 = 1 m; 200 : 2 = 100 N; 60 : 1 = 60 N.'),
 mc('schere', 'Die Astschere', 'Warum hat eine Astschere lange Griffe und kurze Schneiden?', ['Die Hand hat einen langen Hebelarm, der Ast einen kurzen. So wirkt am Ast eine viel größere Kraft.', 'Damit man weiter vom Baum entfernt ist.', 'Weil lange Griffe leichter sind.', 'Damit die Schere schneller zugeht.'], ['Das ist ein Nebeneffekt.', 'Sie sind schwerer.', 'Die Schneiden gehen sogar langsamer zu.'], 'F₁ · r₁ = F₂ · r₂.', 'Zehnmal längerer Arm, zehnmal so große Kraft, aber nur ein Zehntel des Wegs.'),
])
T('Wo ist der Schwerpunkt?', """**Warum kippt ein Doppeldeckerbus nicht, obwohl er so hoch ist?** Neige den Bus. Wo sitzen die Fahrgäste am besten?

[[Animation pokipp]]

[[Klick]]

| | kippt ab ungefähr |
| leer | [[+]] 37° |
| alle oben | [[+]] 30° |
| alle unten | [[+]] 39° |

[[Klick]]

> Im **Schwerpunkt** kann man sich die ganze Masse vereint denken. Ein Körper steht, solange die **senkrechte Linie** durch den Schwerpunkt die **Standfläche** trifft.

[[Klick]]

Was macht etwas standfest? [[+]] Ein tiefer Schwerpunkt und eine breite Standfläche.

**Mini-Experiment:** Stell dich mit dem Rücken und den Fersen an eine Wand. Heb eine Münze vor deinen Füßen auf, ohne die Knie zu beugen. [[+]] Es geht nicht: Das Gesäß kann nicht nach hinten ausweichen, der Schwerpunkt wandert vor die Zehen.""")
A('Übung 2', [
 ein('stand', 'Standfest?', 'Macht das einen Gegenstand standfester oder wackeliger?', ['standfester', 'wackeliger'], [['Gewichte im Fuß des Sonnenschirms', 'standfester'], ['Dachbox voll beladen', 'wackeliger'], ['Beine beim Ringen weit auseinander', 'standfester'], ['schwere Bücher ganz oben im Regal', 'wackeliger'], ['Kiel aus Blei am Segelboot', 'standfester']], 'Schwerpunkt tief, Fläche breit.', 'Gewicht unten und breite Beine: standfester. Gewicht oben: wackeliger.'),
 mc('ruck', 'Schwerer Rucksack', 'Warum beugst du dich mit einem schweren Rucksack nach vorne?', ['damit der gemeinsame Schwerpunkt wieder über den Füßen liegt', 'damit der Rucksack leichter wird', 'damit der Wind weniger bremst', 'aus Gewohnheit'], ['Die Gewichtskraft bleibt gleich.', 'Beim Gehen spielt der Wind kaum eine Rolle.', 'Aufrecht würdest du nach hinten kippen.'], 'Wo liegt der Schwerpunkt von dir und dem Rucksack?', 'Der Rucksack verschiebt den Schwerpunkt nach hinten. Vorbeugen gleicht das aus.'),
])
T('Drehen braucht Drehmoment', """**Ein Drehmoment macht für Drehungen, was eine Kraft für geradlinige Bewegungen macht.**

| geradeaus | Drehung |
| Kraft ändert die Geschwindigkeit | [[+]] Drehmoment ändert die Drehgeschwindigkeit |
| große Masse ist träge | [[+]] Masse weit außen ist besonders träge |
| Impuls bleibt ohne Kraft erhalten | [[+]] Drehimpuls bleibt ohne Drehmoment erhalten |

[[Klick]]

Warum trägt eine Seiltänzerin eine lange Stange? [[+]] Die Masse weit außen macht sie träge gegen das Kippen. Sie gewinnt Zeit, um auszugleichen. Hängen die Enden nach unten, liegt auch der Schwerpunkt tiefer.

Mehr dazu: [[Lernpfad: Kreisbewegung und Drehimpuls]].""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Drehmoment | M = F · r: Kraft mal Hebelarm, in N·m |
> | Hebelgesetz | F₁ · r₁ = F₂ · r₂: doppelter Hebelarm, halbe Kraft |
> | langer Hebel | weniger Kraft, mehr Weg |
> | Schwerpunkt | dort denkt man sich die ganze Masse |
> | steht sicher | Linie durch den Schwerpunkt trifft die Standfläche |

**Rückblick:** B ist richtig. Ihre Kraft bleibt gleich, nur der Hebelarm wird länger.

**Achtung:** N·m ist hier keine Energie, obwohl 1 J auch 1 N·m ist. Beim Drehmoment stehen Kraft und Hebelarm **senkrecht** aufeinander, bei der Arbeit wirkt die Kraft **entlang** des Wegs.""")
A('Selbsttest', [
 tab('st', 'Der Nagel im Brett', 'Ein Kuhfuß hebt einen Nagel. Man drückt mit 100 N am Ende des 0,6 m langen Arms. Der kurze Arm hat 0,03 m.', [['', 'Ergebnis'], ['Drehmoment der Hand in N·m', '?60'], ['Kraft am Nagel in N', '?2000']], 'Beide Drehmomente sind gleich.', '100 · 0,6 = 60 N·m; 60 : 0,03 = 2000 N, das Zwanzigfache.'),
 mc('st', 'Der schiefe Turm', 'Der Schiefe Turm von Pisa steht seit 800 Jahren schief. Warum fällt er nicht um?', ['Das Lot durch seinen Schwerpunkt trifft noch die Grundfläche.', 'Weil er sehr leicht ist.', 'Weil er sich dreht.', 'Weil Marmor klebt.'], ['Er wiegt rund 14 500 t.', 'Er steht still.', 'Kleben hält keinen Turm.'], 'Wo ist die senkrechte Linie?', 'Erst wenn das Lot über den Rand der Grundfläche hinauswandert, kippt er.'),
])
PF('Drehmoment, Hebel und Schwerpunkt', 'Warum lange Hebel helfen, wann ein Kran kippt und was einen Doppeldeckerbus auf den Rädern hält.')
PK([
 re('pk-moment', 'Schraubenschlüssel', 'Jemand zieht mit {f} N an einem 0,5 m langen Schlüssel. Wie groß ist das Drehmoment?', {'f': [60, 100, 240]}, 'f*0.5', 'Nm', 'M = F · r', '{f} N · 0,5 m = {=ERG} N·m.', [['f/0.5', 'Kraft mal Hebelarm.']]),
 tab('pk-mobile', 'Das Mobile', 'An einem Stab hängt links ein Fisch mit 30 g, 20 cm vom Faden entfernt.', [['rechts hängt', 'Abstand in cm'], ['ein Stern mit 20 g', '?30'], ['ein Mond mit 60 g', '?10'], ['ein Vogel mit 40 g', '?15']], '30 · 20 = 600.', '600 : 20 = 30 cm; 600 : 60 = 10 cm; 600 : 40 = 15 cm.'),
 mc('pk-rad', 'Fahrradpedal', 'In welcher Stellung der Kurbel wirkt beim Treten nach unten das größte Drehmoment?', ['wenn die Kurbel waagrecht steht', 'wenn das Pedal ganz oben ist', 'wenn das Pedal ganz unten ist', 'immer gleich'], ['Dann zeigt die Kraft zur Achse, der Hebelarm ist null.', 'Auch dann ist der Hebelarm null.', 'Der wirksame Abstand ändert sich dauernd.'], 'Kraft nach unten, Hebelarm senkrecht dazu.', 'Waagrechte Kurbel: voller Hebelarm. Oben und unten kann man nur mit dem Schwung des anderen Beins weiter.'),
 mc('pk-vogel', 'Flamingo', 'Ein Flamingo steht auf einem Bein. Wo muss sein Schwerpunkt liegen?', ['genau über dem Fuß', 'über dem gehobenen Bein', 'im Schnabel', 'egal wo'], ['Dann würde er kippen.', 'Der Schnabel ist leicht und weit vorne.', 'Sonst fällt er um.'], 'Standfläche.', 'Die Standfläche ist klein, der Schwerpunkt muss genau darüber sein.'),
 mc('pk-tuer', 'Schubkarre', 'Eine Schubkarre wird beladen. Wo legst du die schweren Steine hin, damit du wenig heben musst?', ['möglichst nahe zum Rad', 'möglichst nahe zu den Griffen', 'genau in die Mitte', 'das ist egal'], ['Dann trägst du fast alles selbst.', 'Besser als hinten, aber nicht am besten.', 'Der Abstand zur Achse entscheidet.'], 'Die Drehachse ist das Rad.', 'Kurzer Hebelarm der Last, kleines Drehmoment, wenig Kraft an den Griffen.'),
 zu('pk-teile', 'Hebel im Alltag', 'Wo ist die Drehachse?', [['Nussknacker', 'am Ende, beim Gelenk'], ['Schere', 'in der Mitte, bei der Schraube'], ['Schubkarre', 'am Rad'], ['Unterarm', 'im Ellbogen']], 'Was bewegt sich nicht?', 'Gelenk, Schraube, Rad, Ellbogen.'),
])
