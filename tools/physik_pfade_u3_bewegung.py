"""Physik 3. Klasse, Themengebiet Bewegungen, Lernpfade 3.1 bis 3.3 (01.01.2027). Aufgaben pu3-te-*, pu3-da-*, pu3-ae-* (physik_u3_bewegung.js)."""
from physik_pfade_ulib import BauU
B = BauU(3)
T, A, L, PF, PK = B.T, B.A, B.L, B.PF, B.PK

# ===================================================================================================================== 3.1
T('Was glaubst du?', """**Auf dem Tacho steht 50 km/h. Das Auto ist aber erst vor zwei Minuten losgefahren. Kann das stimmen?**

| | Meine Vermutung |
| A | Nein. Für 50 km/h muss man eine ganze Stunde fahren. |
| B | Nein. In zwei Minuten kommt man nur 2 km weit. |
| C | Ja. Würde es eine Stunde lang so weiterfahren, käme es 50 km weit. |
| D | Ja, aber nur, wenn es bergab geht. |

Schreib deinen Buchstaben ins Heft. Am Ende schauen wir nach.""")

T('Bewegt sich Mia?', """**Mia sitzt im fahrenden Zug und liest. Bewegt sie sich?** Stimmt zuerst ab.

[[Animation zugblick]]

[[Klick]]

| Wer schaut? | Bewegt sich Mia? |
| ihr Sitznachbar | [[+]] nein |
| Tom am Bahnsteig | [[+]] ja |

[[Klick]]

> Ob sich etwas bewegt, hängt davon ab, **womit man vergleicht**.
> Im Alltag vergleichen wir mit dem **Boden**.""")

T('Wer ist schneller?', """**Mia geht, ein Rad, ein Auto und ein Gepard starten gleichzeitig.** Wie weit kommt jeder in 3 Sekunden? Schätz zuerst und schreib es auf.

[[Animation purennen]]

[[Klick]]

Alle hatten gleich lang Zeit. Wer schneller ist, schafft **mehr Weg in derselben Zeit**.

[[Klick]]

| | in 3 s | in 1 s |
| Mia | 3 m | [[+]] 1 m |
| Rad | 15 m | [[+]] 5 m |
| Auto im Ort | 42 m | [[+]] 14 m |
| Gepard | 90 m | [[+]] 30 m |

[[Klick]]

> Das **Tempo** sagt, wie viel Weg man in jeder Sekunde (oder in jeder Stunde) schafft.
> ~ Tempo = [[Weg | Zeit]]""")

T('Miss dein Gehtempo', """**Wie schnell gehst du?** Ihr braucht ein Maßband, zwei Stück Kreide und eine Stoppuhr.

| Zu dritt | |
| 1 | Messt auf dem Gang oder im Hof 10 m ab. |
| 2 | Eine Person geht, eine stoppt, eine schreibt. |
| 3 | Jede Strecke dreimal messen. |

[[Klick]]

| | Weg | Zeit | Tempo |
| gehen | 10 m | | |
| schnell gehen | 10 m | | |
| laufen | 10 m | | |

[[Klick]]

**Beispiel:** Tom braucht zum Gehen 8 s. Wie schnell ist er?

~ Tempo = [[10 m | 8 s]] [[+]] = 1,25 m/s

[[Klick]]

Warum messt ihr dreimal? [[+]] Man drückt immer ein wenig zu früh oder zu spät. Der mittlere Wert ist verlässlicher.""")

T('Meter pro Sekunde und Kilometer pro Stunde', """**Mia geht 1 m in jeder Sekunde. Wie viele Kilometer schafft sie in einer Stunde?** Schätz zuerst.

[[Animation kmh]]

[[Klick]]

> ~ 1 m/s = 3,6 km/h

[[Klick]]

| | m/s | km/h |
| langsam gehen | 1 | [[+]] 3,6 |
| Rad fahren | 5 | [[+]] 18 |
| Welt­rekord im Sprint | 10 | [[+]] 36 |
| Autobahn | 36 | [[+]] 130 |""")

A('Übung 1', ['pu3-te-groesser-mc', 'pu3-te-tempo-tab', 'pu3-te-einheit-zuord'])

T('Ein Diagramm zeichnet sich selbst', """**Mia fährt immer gleich schnell mit dem E-Scooter. Wie sieht ihre Fahrt im Diagramm aus?** Zeig mit dem Finger in die Luft, bevor du startest.

[[Animation gleichst]]

[[Klick]]

In jeder Sekunde kommt gleich viel Weg dazu. Darum entsteht eine **gerade Linie**.

[[Klick]]

> Im **Weg-Zeit-Diagramm** steht nach rechts die Zeit und nach oben der Weg.
> Je **steiler** die Linie, desto **schneller**. Eine **waagrechte** Linie heißt: Es steht.""")

T('Welche Geschichte ist das?', """**Sechs Diagramme, sechs kleine Geschichten.** Entscheide zuerst, dann drück.

[[Animation pugesch]]

[[Klick]]

**Im Heft:** Zeichne deinen Schulweg als Weg-Zeit-Diagramm. Wo gehst du, wo wartest du, wo fährst du? Tauscht die Hefte und erzählt die Geschichte des anderen.""")

A('Übung 2', ['pu3-te-diagramm-tab', 'pu3-te-linie-luecke', 'pu3-te-schnitt-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Bewegung | immer im Vergleich zu etwas, meist zum Boden |
> | Tempo | Weg durch Zeit |
> | Einheiten | 1 m/s = 3,6 km/h |
> | Weg-Zeit-Diagramm | steil = schnell, waagrecht = steht |

**Rückblick:** Am Anfang war C richtig. 50 km/h sagt, wie schnell das Auto **jetzt** ist, nicht wie lange es schon fährt. In zwei Minuten kommt es dabei keine 2 km weit.""")

A('Selbsttest', ['pu3-te-st-mc', 'pu3-te-st-story-mc', 'pu3-te-st-tacho-mc'])

L("""**Zeit:** 4 Stunden. Kernweg: Schritte 1, 3, 4, 7, 8. Die Umrechnung in km/h (Schritt 5) kann man später nachholen.

| Ablauf | Minuten |
| Abstimmen, Bewegt sich Mia? | 15 |
| Wettlauf, Tempo | 20 |
| Gehtempo messen | 40 |
| Einheiten | 15 |
| Diagramm und Geschichten | 35 |
| Üben | 40 |

**Material je Gruppe:** Maßband, Kreide, Stoppuhr (oder Uhr mit Sekundenzeiger).

**Das glauben viele:** „Das Diagramm zeigt die Straße.“ Eine fallende Linie wird als bergab gelesen. Hilfreich: die Geschichte immer mit „Nach 2 Minuten ist Mia … Meter weit“ erzählen.

**Hintergrund:** „Tempo“ meint nur den Betrag, „Geschwindigkeit“ Betrag und Richtung. Diese Unterscheidung verlangt der Lehrplan, sie kommt im nächsten Lernpfad. Im Alltag verwendet man beide Wörter gleich.

**Fächer verbinden:** Mathematik (direkte Proportionalität, Diagramme), Bewegung und Sport.""")
PF('tempo', 'Ort, Tempo, Geschwindigkeit',
   'Ein Wettlauf mit einem Gepard, das eigene Gehtempo messen, m/s und km/h, Weg-Zeit-Diagramme lesen. Mit dem Spiel „Welche Geschichte ist das?“. Etwa 200 Minuten.',
   'Bewegungen')
PK('tempo', 'Ort, Tempo, Geschwindigkeit', ['pu3-te-pk-rang-zuord', 'pu3-te-pk-bim-tab', 'pu3-te-pk-bezug-mc', 'pu3-te-pk-story-mc', 'pu3-te-pk-schnecke-tab', 'pu3-te-pk-mittel-mc'], 'Bewegungen')

# ===================================================================================================================== 3.2
T('Was glaubst du?', """**Zwei Motorräder fahren auf einer langen Straße aneinander vorbei. Beide Tachos zeigen 80 km/h. Haben sie dieselbe Geschwindigkeit?**

| | Meine Vermutung |
| A | Ja, beide Tachos zeigen dasselbe. |
| B | Nein, sie fahren in verschiedene Richtungen. |
| C | Das kommt auf die Farbe der Motorräder an. |
| D | Nein, das schwerere ist schneller. |

Schreib deinen Buchstaben ins Heft und begründe in einem Satz.""")

T('Drohnenpost', """**Die Drohne soll ein Paket zum roten Haus bringen.** Du hast zwei Möglichkeiten: Wohin soll sie fliegen? Wie schnell?

[[Animation pudrohne]]

[[Klick]]

Nur „schnell“ genügt nicht. Man muss auch die **Richtung** sagen.

[[Klick]]

> **Tempo:** wie schnell (zum Beispiel 10 m/s).
> **Geschwindigkeit:** wie schnell **und wohin** (zum Beispiel 10 m/s nach Norden).
> Man zeichnet sie als **Pfeil**: Länge = Tempo, Spitze = Richtung.""")

T('Punktspuren lesen', """**Die Drohne hat jede Sekunde einen Punkt hinterlassen.** Was verraten solche Punkte? Fünf Spuren, entscheide zuerst.

[[Animation pustrobo]]

[[Klick]]

| Die Punkte | Die Bewegung |
| gleicher Abstand | [[+]] immer gleich schnell |
| Abstand wird größer | [[+]] immer schneller |
| Abstand wird kleiner | [[+]] immer langsamer |
| auf einer Kurve | [[+]] Die Richtung ändert sich. |""")

T('Forschen: Mach deine eigene Punktspur', """**Wie rollt ein Ball auf einer Rampe? Wird er immer schneller?** Macht eure eigene Punktspur.

| | Mit Kreide | Mit einem Gerät der Schule |
| 1 | Jemand klatscht jede Sekunde. | Den Ball von der Seite filmen. |
| 2 | Bei jedem Klatschen die Stelle mit Kreide markieren. | Bild für Bild weiter­schalten, jede Stelle auf eine Folie zeichnen. |

[[Klick]]

Messt die Abstände zwischen den Punkten und tragt sie ein.

| | 1. Sekunde | 2. Sekunde | 3. Sekunde |
| Rampe | | | |
| ebener Boden | | | |

[[Klick]]

**Was kommt heraus?** [[+]] Auf der Rampe werden die Abstände größer. Auf dem Boden bleiben sie fast gleich und werden langsam kleiner.""")

A('Übung 1', ['pu3-da-was-ein', 'pu3-da-spur-mc', 'pu3-da-drohne-tab'])

T('Pfeile auf der Bahn', """**Ein Spielzeugzug fährt im Kreis, der Tacho zeigt immer dasselbe.** Wie sehen die Pfeile an den vier Stellen aus?

[[Bild pu-da-kreis]]

[[Klick]]

| | Was bleibt gleich? |
| Länge der Pfeile | [[+]] gleich, das Tempo ändert sich nicht |
| Richtung der Pfeile | [[+]] ändert sich dauernd |

[[Klick]]

> In einer Kurve ändert sich die **Geschwindigkeit**, auch wenn das **Tempo** gleich bleibt.""")

A('Übung 2', ['pu3-da-kurve-mc', 'pu3-da-pfeil-luecke', 'pu3-da-weg-tab'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Tempo | wie schnell |
> | Geschwindigkeit | wie schnell und wohin |
> | Pfeil | Länge = Tempo, Spitze = Richtung |
> | Punktspur | großer Abstand = schnell |
> | Kurve | Die Geschwindigkeit ändert sich immer. |

**Rückblick:** Bei den Motorrädern war B richtig: gleiches Tempo, aber verschiedene Geschwindigkeiten. Wie würdest du die beiden Pfeile zeichnen?""")

A('Selbsttest', ['pu3-da-st-mc', 'pu3-da-st-spur-mc', 'pu3-da-st-wind-mc'])

L("""**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 4 und 6.

| Ablauf | Minuten |
| Abstimmen | 5 |
| Drohnenpost, Tempo und Geschwindigkeit | 20 |
| Punktspuren | 15 |
| Eigene Punktspur | 45 |
| Zug im Kreis | 15 |
| Üben | 40 |

**Material je Gruppe:** Ball oder Spielzeugauto, schiefes Brett, Kreide, Maßband. Oder ein Tablet der Schule (Aufnahme mit Einzelbildern), ein Blatt Folie, Folienstift.

**Das glauben viele:** „Mehr Punkte heißt schneller.“ Mehr Punkte heißt nur: länger unterwegs. Auf den Abstand achten.

**Hintergrund:** Der Lehrplan verlangt zweidimensionale Bewegungen und digitale Werkzeuge. Für die Videoauswertung gibt es freie Programme. Die Variante mit Kreide und Klatschen zeigt dasselbe Prinzip und geht ohne Gerät.

**Berufe:** Lotsendienst in der Flugsicherung, Drohnenvermessung, Spieleentwicklung.""")
PF('darstellen', 'Bewegungen darstellen',
   'Mit der Drohne ein Paket liefern, Tempo und Geschwindigkeit unterscheiden, Punktspuren lesen und selbst machen. Mit dem Spiel „Drohnenpost“. Etwa 180 Minuten.',
   'Bewegungen')
PK('darstellen', 'Bewegungen darstellen', ['pu3-da-pk-zuord', 'pu3-da-pk-karte-mc', 'pu3-da-pk-tab', 'pu3-da-pk-luecke', 'pu3-da-pk-ringel-mc', 'pu3-da-pk-zwei-mc'], 'Bewegungen')

# ===================================================================================================================== 3.3
T('Was glaubst du?', """**Ein Ball rollt geradeaus. Du kickst ihn kurz genau von der Seite. Wie rollt er danach?**

| | Meine Vermutung |
| A | genau in die Richtung, in die ich gekickt habe |
| B | schräg weiter |
| C | einen Bogen und dann wieder geradeaus wie vorher |
| D | gar nicht mehr |

Zeichne deine Vermutung ins Heft: Ball, Stoß und die Spur danach.""")

T('Probier es mit einer Murmel', """**Lasst eine Murmel über den Tisch rollen und blast sie mit einem Strohhalm von der Seite an.**

| Zu zweit | |
| 1 | Klebt mit Klebeband eine gerade Startlinie. |
| 2 | Blast immer an derselben Stelle und quer zur Bahn. |
| 3 | Markiert, wo die Murmel vom Tisch rollt. Fangt sie mit einer Schachtel. |

[[Klick]]

Was ändert sich, wenn ihr stärker blast? [[+]] Die Murmel wird stärker abgelenkt.

Was ändert sich, wenn die Murmel schneller rollt? [[+]] Sie wird weniger abgelenkt.""")

T('Der Stoß in Zeitlupe', """**Von der Seite, von hinten, von vorne oder gar nicht.** Zeig jedes Mal zuerst mit dem Finger, wie die Kugel weiterrollt.

[[Animation pustoss]]

[[Klick]]

Die Kugel vergisst ihre alte Geschwindigkeit nicht. Der Stoß gibt ihr eine **Zusatzgeschwindigkeit** dazu.

[[Klick]]

> ~ alte Geschwindigkeit + Zusatzgeschwindigkeit = neue Geschwindigkeit
> Ohne Einwirkung von außen bleibt die Geschwindigkeit **gleich**: gleiches Tempo, gleiche Richtung.

[[Klick]]

| Die Kraft wirkt | Das passiert |
| von hinten | [[+]] schneller |
| von vorne | [[+]] langsamer |
| von der Seite | [[+]] andere Richtung |""")

A('Übung 1', ['pu3-ae-was-zuord', 'pu3-ae-elfer-mc', 'pu3-ae-ohne-mc'])

T('Wie viel ändert sich?', """**Mia schiebt Einkaufswagen an.** Wovon hängt ab, wie schnell der Wagen wird? Ändert immer nur einen Regler.

[[Animation puwagen]]

[[Klick]]

| Je … | desto … |
| größer die Kraft | [[+]] größer die Zusatzgeschwindigkeit |
| länger die Kraft wirkt | [[+]] größer die Zusatzgeschwindigkeit |
| größer die Masse | [[+]] kleiner die Zusatzgeschwindigkeit |

[[Klick]]

> **Kraft mal Zeit** bewirkt **Masse mal Zusatzgeschwindigkeit**.
> In Worten: Stark und lang schieben bringt viel. Ein voller Wagen ist schwerer in Fahrt zu bringen und **schwerer zu bremsen**.""")

T('Wo steckt das im Alltag?', """**Erkläre jedes Beispiel mit Kraft, Zeit oder Masse.** Überleg zu zweit, dann deck auf.

| | [[?]] Erklärung |
| Beim Handball holt man weit aus. | [[?]] Die Kraft wirkt länger, der Ball wird schneller. |
| Beim Fangen geht man mit den Händen zurück. | [[?]] Das Bremsen dauert länger, die Kraft ist kleiner. |
| Ein Lkw braucht einen längeren Bremsweg. | [[?]] Er hat viel mehr Masse. |
| Auf Glatteis kommt man nicht um die Kurve. | [[?]] Es fehlt die Kraft von der Seite. |""")

A('Übung 2', ['pu3-ae-je-luecke', 'pu3-ae-matte-mc', 'pu3-ae-wagen-tab'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | ohne Kraft | nichts ändert sich |
> | mit Kraft | neue Geschwin­digkeit = alte + Zusatz |
> | mehr Kraft, mehr Zeit | größere Änderung |
> | mehr Masse | kleinere Änderung |

**Rückblick:** Beim Kick von der Seite war B richtig. Vergleiche mit deiner Zeichnung im Heft. Warum kann A nicht stimmen?""")

A('Selbsttest', ['pu3-ae-st-mc', 'pu3-ae-st-weltall-mc', 'pu3-ae-st-helm-mc'])

L("""**Zeit:** 4 Stunden. Kernweg: Schritte 1 bis 3 und 5.

| Ablauf | Minuten |
| Abstimmen und zeichnen | 10 |
| Murmel anblasen | 35 |
| Stoß in Zeitlupe, Merksatz | 20 |
| Einkaufswagen | 20 |
| Alltag erklären | 15 |
| Üben | 40 |

**Material je Gruppe:** Murmel, Strohhalm, Klebeband, Lineal als Startrampe, Schachtel zum Fangen.

**Das glauben viele:** „Der Ball fliegt dorthin, wohin ich trete.“ „Ohne Kraft bleibt alles stehen.“ Im Alltag wirkt immer Reibung, darum scheint der zweite Satz zu stimmen. Gute Gegenbeispiele: Eisstock, Luftkissentisch.

**Hintergrund:** Das ist die Newton'sche Bewegungsgleichung in der Form „Kraft mal Zeit ist Masse mal Zusatzgeschwindigkeit“. Der Lehrplan verlangt sie nur mit Je-desto-Sätzen, darum wird hier nicht gerechnet. Der zweidimensionale Zugang mit dem Stoß von der Seite beugt der Verwechslung von Kraft und Geschwindigkeit vor.

**Berufe:** Fahrzeugtechnik, Sportwissenschaft, Unfallforschung.""")
PF('aendern', 'Was Geschwindigkeit ändert',
   'Eine Murmel ablenken, den Stoß in Zeitlupe vorhersagen, Einkaufswagen anschieben. Kraft, Zeit und Masse mit Je-desto-Sätzen. Etwa 200 Minuten.',
   'Bewegungen')
PK('aendern', 'Was Geschwindigkeit ändert', ['pu3-ae-pk-ein', 'pu3-ae-pk-curling-mc', 'pu3-ae-pk-luecke', 'pu3-ae-pk-hund-mc', 'pu3-ae-pk-tab', 'pu3-ae-pk-sonde-mc'], 'Bewegungen')
