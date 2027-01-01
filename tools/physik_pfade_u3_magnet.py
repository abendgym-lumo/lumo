"""Physik 3. Klasse: 3.7 Magnete, 3.11 Gefahren und Schutz, 3.12 Elektromotor und Generator (01.01.2027). Aufgaben pu3-mg-*, pu3-gf-*, pu3-mo-* (physik_u3_magnet.js)."""
from physik_pfade_ulib import BauU
B = BauU(3)
T, A, L, PF, PK = B.T, B.A, B.L, B.PF, B.PK

# ===================================================================================================================== 3.7
T('Was glaubst du?', """**Du brichst einen Stabmagneten genau in der Mitte auseinander. Was bekommst du?**

| | Meine Vermutung |
| A | ein Stück nur mit Nordpol und ein Stück nur mit Südpol |
| B | zwei kleinere Magnete, jeder mit Nordpol und Südpol |
| C | zwei Stücke Eisen, die nicht mehr magnetisch sind |
| D | einen stärkeren und einen schwächeren Magneten |

Schreib deinen Buchstaben ins Heft.""")

T('Was zieht ein Magnet an?', """**Alle Metalle? Nur glänzende Dinge? Alles, was Strom leitet?** Schreib zuerst deine Vermutung zu allen acht Gegenständen auf.

[[Animation pumagnet]]

[[Klick]]

**Mit echten Sachen:** Testet zehn Dinge aus der Federschachtel und aus der Klasse.

[[Klick]]

> Magnete ziehen Dinge aus **Eisen** an (auch Nickel und Kobalt).
> Aluminium, Kupfer, Gold und Silber sind Metalle, werden aber **nicht** angezogen.

[[Klick]]

**Achtung:** Haltet starke Magnete von Bankomatkarten und Handys fern. Kleine Magnete nie in den Mund nehmen.""")

T('Zwei Pole', """**Jeder Magnet hat zwei Enden, die Pole.** Was passiert, wenn zwei Magnete einander nahekommen?

[[Animation pupole]]

[[Klick]]

| Pole | Was passiert? |
| Nord zu Süd | [[+]] anziehen |
| Nord zu Nord | [[+]] abstoßen |
| Süd zu Süd | [[+]] abstoßen |

[[Klick]]

> **Gleiche** Pole stoßen einander ab, **verschiedene** ziehen einander an.
> Der Pol, der nach Norden zeigt, heißt **Nordpol**.""")

A('Übung 1', ['pu3-mg-eisen-ein', 'pu3-mg-pole-mc', 'pu3-mg-dose-mc'])

T('Der Raum um den Magneten', """**Ein Magnet wirkt, ohne etwas zu berühren.** Mit Kompassen kann man sichtbar machen, was rund um ihn los ist. Tipp ins Bild.

[[Animation pufeld]]

[[Klick]]

**Zum Nachmachen:** Magnet unter ein Blatt Papier legen, Eisenfeilspäne darüberstreuen, leicht klopfen.

[[Klick]]

> Rund um einen Magneten ist ein **Magnetfeld**. Es zeigt vom Nordpol zum Südpol.
> An den **Polen** ist es am stärksten.""")

T('Die Erde ist ein Magnet', """**Warum zeigt eine Kompassnadel nach Norden?**

[[Bild pu-mg-erde]]

[[Klick]]

Auch die Erde hat ein Magnetfeld. Die Kompassnadel richtet sich darin aus.

[[Klick]]

**Zum Knobeln:** Der Nordpol der Nadel wird nach Norden gezogen. Welcher magnetische Pol liegt also im Norden der Erde? [[+]] Ein magnetischer Südpol, denn verschiedene Pole ziehen einander an.""")

T('Warum ist Eisen magnetisch?', """**Ein Nagel ist normalerweise kein Magnet. Streichst du mit einem Magneten darüber, wird er einer.** Was passiert im Inneren?

[[Animation nagelmagnet]]

[[Klick]]

Man stellt sich vor: Im Eisen sind unzählige winzige Magnete. Zeigen sie durcheinander, merkt man außen nichts. Sind sie **geordnet**, ist der ganze Nagel ein Magnet.

[[Klick]]

| Das beobachtet man | So erklärt es das Modell |
| Streichen macht magnetisch. | [[+]] Die kleinen Magnete werden geordnet. |
| Draufhauen macht es wieder weg. | [[+]] Die Ordnung geht verloren. |
| Nach dem Brechen hat man zwei Magnete. | [[+]] In jedem Stück sind die kleinen Magnete noch geordnet. |

[[Klick]]

> **Eisen-Magnet-Modell:** Magnetisches Eisen besteht aus vielen kleinen, geordneten Magneten.
> Einen einzelnen Pol gibt es nicht.""")

T('Forschen: Draht magnetisieren und teilen', """**Prüft das Modell nach.** Ihr braucht ein Stück Eisendraht, einen Magneten, eine Zange und einen Kompass.

| | So geht es | Beobachtung |
| 1 | Streicht zwanzigmal in **dieselbe** Richtung über den Draht. | |
| 2 | Haltet beide Enden an den Kompass. | |
| 3 | Zwickt den Draht in der Mitte durch und prüft alle vier Enden. | |
| 4 | Klopft ein Stück fest auf den Tisch und prüft noch einmal. | |

[[Klick]]

Stimmen eure Beobachtungen mit dem Modell überein?""")

A('Übung 2', ['pu3-mg-modell-luecke', 'pu3-mg-teilen-mc', 'pu3-mg-hitze-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | angezogen wird | Eisen, Nickel, Kobalt |
> | Pole | gleiche stoßen ab, verschiedene ziehen an |
> | Magnetfeld | vom Nordpol zum Südpol |
> | Modell | viele kleine geordnete Magnete |
> | Teilen | ergibt immer zwei ganze Magnete |

**Rückblick:** B war richtig. Erklär das mit einer Zeichnung der kleinen Magnete im Heft.""")

A('Selbsttest', ['pu3-mg-st-mc', 'pu3-mg-st-kompass-mc', 'pu3-mg-st-stab-mc'])

L("""**Zeit:** 4 Stunden. Kernweg: Schritte 1 bis 3, 7 und 8.

| Ablauf | Minuten |
| Abstimmen | 5 |
| Was zieht ein Magnet an? | 25 |
| Pole | 15 |
| Magnetfeld mit Eisenspänen | 25 |
| Erde und Kompass | 15 |
| Modell, Draht teilen | 45 |
| Üben | 40 |

**Material je Gruppe:** zwei Stabmagnete, Eisendraht (weich genug für die Zange, zum Beispiel aufgebogene Büroklammer), Zange, Kompass, Eisenfeilspäne in einer verschlossenen flachen Schale.

**Das glauben viele:** „Magnete ziehen alle Metalle an.“ „Große Magnete sind immer stärker.“ „Nordpol ist plus, Südpol ist minus.“ Magnetische Pole und elektrische Ladungen sind zwei verschiedene Dinge.

**Hintergrund:** Das Eisen-Magnet-Modell steht wörtlich im Lehrplan, ebenso das Vergleichen von Modellen mit eigenen Beobachtungen. 1-, 2- und 5-Cent-Münzen bestehen aus Stahl mit einer Kupferschicht, 10 bis 50 Cent nicht.

**Sicherheit:** Menschen mit Herzschrittmacher halten von starken Magneten Abstand. Kleine Neodym-Magnete sind beim Verschlucken lebensgefährlich, nicht austeilen.""")
PF('magnete', 'Magnete',
   'Was wird angezogen? Pole, Magnetfeld mit Kompass und Eisenspänen, und ein Modell, das erklärt, warum man einen einzelnen Pol nie findet. Etwa 200 Minuten.',
   'Magnetismus')
PK('magnete', 'Magnete', ['pu3-mg-pk-zuord', 'pu3-mg-pk-schrott-mc', 'pu3-mg-pk-luecke', 'pu3-mg-pk-schwebe-mc', 'pu3-mg-pk-tuer-ein', 'pu3-mg-pk-nadel-mc'], 'Magnetismus')

# ===================================================================================================================== 3.11
T('Was glaubst du?', """**Auf einer Hochspannungsleitung sitzt ein Vogel. Warum passiert ihm nichts?**

| | Meine Vermutung |
| A | Seine Füße leiten nicht. |
| B | Die Leitung ist mit Kunststoff überzogen. |
| C | Er berührt nur einen Draht, es gibt keinen Weg zu einem zweiten Punkt. |
| D | In der Leitung fließt gerade kein Strom. |

Denk an den geschlossenen Kreis, bevor du abstimmst.""")

T('Sechs Gefahren', """**In dieser Wohnung ist einiges nicht in Ordnung. Findest du alles?**

[[Animation pugefahr]]

[[Klick]]

**Hausübung:** Geh mit einem Erwachsenen durch eure Wohnung. Was ist gut gelöst? Was würdest du ändern? (Nur schauen, nichts angreifen.)""")

T('Was macht Strom mit dem Körper?', """**Auch dein Körper leitet Strom, er besteht großteils aus Salzwasser.** Die Muskeln werden von winzigen Strömen gesteuert. Kommt ein Strom von außen, verkrampfen sie.

[[Klick]]

| Stromstärke | Wirkung |
| 1 mA | [[+]] leichtes Kribbeln |
| 10 mA | [[+]] Muskeln verkrampfen, man kann nicht mehr loslassen |
| 50 mA | [[+]] Das Herz kann aus dem Takt kommen: Lebensgefahr |

Zum Vergleich: Durch ein Glühlämpchen fließen etwa 200 mA.

[[Klick]]

> Mit der **Steckdose** (230 V) darf man nie Versuche machen.
> Nasse Haut leitet viel besser als trockene.""")

T('Die Sicherung', """**Vier Geräte an einer Leitung. Welche zwei dürfen nicht gleichzeitig laufen?** Rechne im Kopf, dann schalte ein.

[[Animation pusicher]]

[[Klick]]

> Der **Leitungsschutzschalter** („Sicherung“) schaltet ab, wenn **zu viel Strom** fließt: bei einem Kurzschluss oder bei zu vielen Geräten.
> Er schützt die **Leitung** vor dem Heißwerden, also vor einem Brand.

[[Klick]]

**Versuch der Lehrkraft:** Ein paar Fäden Stahlwolle werden zwischen zwei Klemmen an eine Flachbatterie angeschlossen. Was seht ihr? [[+]] Die dünnen Fäden glühen und brennen durch. So funktioniert eine Schmelzsicherung.""")

A('Übung 1', ['pu3-gf-verhalten-ein', 'pu3-gf-leiste-tab', 'pu3-gf-vogel-mc'])

T('Der FI rettet Leben', """**Die Sicherung schaltet erst bei 16 A ab. Für einen Menschen sind schon 0,05 A gefährlich.** Darum gibt es einen zweiten Schalter.

[[Animation pufi]]

[[Klick]]

> Der **Fehlerstrom-Schutzschalter** (FI) vergleicht den Strom **hin** und **zurück**.
> Fehlen mehr als 30 mA, schaltet er in einem Augenblick ab. Er schützt **Menschen**.

[[Klick]]

**Daheim nachschauen:** Im Sicherungskasten hat der FI eine Prüftaste („T“). Zweimal im Jahr soll ein Erwachsener sie drücken.""")

T('Doppelter Schutz: der dritte Draht', """**Warum hat ein Schukostecker zusätzlich zwei Metallstreifen?**

[[Klick]]

| Bauteil | Wozu? |
| zwei Stifte | [[+]] hin und zurück, das ist der Stromkreis |
| Metallstreifen an der Seite (Schutzleiter) | [[+]] verbindet das Gehäuse mit der Erde |
| Kunststoffgehäuse | [[+]] isoliert, man kann nichts Gefährliches berühren |

[[Klick]]

Berührt innen ein loser Draht das Metallgehäuse, fließt der Strom über den **Schutzleiter** ab und nicht durch dich. Sicherung oder FI schalten sofort aus.""")

T('Was tun bei einem Stromunfall?', """**Bring die Schritte in die richtige Reihenfolge. Dann deck auf.**

Rettung anrufen (144), Strom abschalten, Erste Hilfe leisten, nicht berühren!

[[Klick]]

| | Was tun? |
| 1 | [[+]] **Nicht berühren!** Sonst fließt der Strom auch durch dich. |
| 2 | [[+]] **Strom abschalten:** FI oder Sicherung ausschalten, Stecker ziehen. |
| 3 | [[+]] **144** anrufen. |
| 4 | [[+]] **Erste Hilfe** leisten, bis die Rettung kommt. |

[[Klick]]

> Nach jedem Stromschlag zur Ärztin oder zum Arzt, auch wenn man sich gut fühlt.""")

A('Übung 2', ['pu3-gf-schutz-zuord', 'pu3-gf-fi-mc', 'pu3-gf-hilfe-mc'])

T('Das Wichtigste auf einen Blick', """> | Schutz | schützt vor |
> | Sicherung | zu viel Strom, Brand |
> | FI | Strom durch den Menschen |
> | Schutz­leiter | Spannung am Gehäuse |
> | Isolierung | Berühren |
> | du selbst | Strom und Wasser trennen, nichts Kaputtes verwenden |

**Rückblick:** Beim Vogel war C richtig. Warum darf man trotzdem nie auf einen Mast klettern oder in der Nähe einen Drachen steigen lassen?""")

A('Selbsttest', ['pu3-gf-st-mc', 'pu3-gf-st-fi-mc', 'pu3-gf-st-bad-mc'])

L("""**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 4, 6 und 8.

| Ablauf | Minuten |
| Abstimmen, Suchbild | 20 |
| Strom und Körper | 15 |
| Sicherung, Stahlwolle | 30 |
| FI und Schutzleiter | 30 |
| Stromunfall | 15 |
| Üben | 30 |

**Nur die Lehrkraft:** Stahlwolle (fein, 000) auf feuerfester Unterlage, Flachbatterie, Schutzbrille, Wasser oder Löschdecke bereit. Nur wenige Fäden nehmen, Abstand zur Klasse halten.

**Das glauben viele:** „Die Sicherung schützt mich vor einem Stromschlag.“ Sie schützt die Leitung. Für Menschen ist der FI da.

**Hintergrund:** Die Grenzen in mA sind grobe Richtwerte für Wechselstrom durch den ganzen Körper und hängen von Dauer und Weg ab. In der Animation sind Elektronen gezeichnet, die im Kreis wandern. Im Stromnetz pendeln sie in Wirklichkeit hin und her. Der Vergleich im FI funktioniert genauso. Ein echter 16-A-Schalter verträgt 17 A noch eine Weile und schaltet erst ab, wenn es länger dauert. Die Animation schaltet sofort ab.

**Berufe:** Elektrikerin und Elektriker, Brandschutz, Rettungsdienst.

**Fächer verbinden:** Erste Hilfe (Biologie), Verbraucherbildung.""")
PF('gefahren', 'Gefahren und Schutz',
   'Ein Suchbild mit sechs Gefahren, Sicherung und FI verstehen, richtig handeln bei einem Stromunfall. Mit dem Spiel „Sechs Gefahren“. Etwa 140 Minuten.',
   'Stromkreis')
PK('gefahren', 'Gefahren und Schutz', ['pu3-gf-pk-ja-ein', 'pu3-gf-pk-zahl-zuord', 'pu3-gf-pk-tab', 'pu3-gf-pk-luecke', 'pu3-gf-pk-drachen-mc', 'pu3-gf-pk-baustelle-mc'], 'Stromkreis')

# ===================================================================================================================== 3.12
T('Was glaubst du?', """**Im E-Scooter steckt ein Elektromotor. Beim Bremsen wird der Akku wieder ein wenig geladen. Wie geht das?**

| | Meine Vermutung |
| A | Im Scooter ist zusätzlich ein zweites Gerät, das Strom macht. |
| B | Derselbe Motor arbeitet beim Bremsen umgekehrt und macht Strom. |
| C | Die Bremse reibt, und aus der Wärme wird Strom. |
| D | Das stimmt nicht, ein Motor braucht immer nur Strom. |

Schreib deinen Buchstaben ins Heft.""")

T('Warum dreht sich ein Motor?', """**Zwei Dauermagnete, dazwischen eine Spule. Fließt Strom, ist auch die Spule ein Magnet.** Überleg zuerst: Dreht sie sich immer weiter oder bleibt sie stehen?

[[Animation pumotor]]

[[Klick]]

**Ohne Umpolen** bleibt sie stehen, sobald Nordpol und Südpol einander gegenüberstehen.

[[Klick]]

> Ein **Elektromotor** dreht sich, weil sich Pole anziehen und abstoßen.
> Nach jeder halben Drehung wird die **Stromrichtung umgekehrt**. Darum hört er nicht auf.""")

T('Bau den einfachsten Motor der Welt', """**Batterie, Magnet, zwei Büroklammern und ein Stück Draht. Mehr braucht es nicht.**

| | So geht es |
| 1 | Wickelt 50 cm Kupferlackdraht zehnmal um eine Batterie. Zieht die Spule ab und lasst an zwei Seiten je 3 cm gerade wegstehen. |
| 2 | Ein Ende rundherum blank schaben, das andere **nur auf der oberen Hälfte**. |
| 3 | Biegt zwei Büroklammern zu Haltern und befestigt sie mit einem Gummiring an den Polen der Batterie. |
| 4 | Magnet auf die Batterie, Spule einlegen, leicht anstoßen. |

[[Klick]]

**Warum nur die halbe Seite blank?** [[+]] So fließt nur bei der halben Drehung Strom. Die andere Hälfte dreht die Spule mit Schwung weiter. Das ersetzt das Umpolen.""")

A('Übung 1', ['pu3-mo-teile-zuord', 'pu3-mo-umpolen-mc', 'pu3-mo-luecke'])

T('Und umgekehrt?', """**Ein Motor macht aus Strom Bewegung. Geht es auch andersherum?** Dreh den Magneten vor der Spule und schau auf den Zeiger.

[[Animation pugen]]

[[Klick]]

| Magnet | Spule |
| Der Magnet steht. | [[+]] keine Spannung |
| Der Magnet dreht sich. | [[+]] Der Zeiger schlägt hin und her aus. |
| Er dreht sich schneller. | [[+]] mehr Spannung, die Lampe ist heller |

[[Klick]]

> Ein **Generator** macht aus Bewegung Strom.
> **Bewegt** sich ein Magnet bei einer Spule, entsteht in ihr eine Spannung.""")

T('Zwei Richtungen, eine Maschine', """**Motor und Generator sind gleich gebaut.** Nur die Richtung ist anders.

[[Bild pu-mo-paar]]

[[Klick]]

| Motor | Generator |
| [[+]] Waschmaschine | [[+]] Windrad |
| [[+]] E-Scooter beim Anfahren | [[+]] E-Scooter beim Bremsen |
| [[+]] Ventilator | [[+]] Fahrraddynamo |
| [[+]] Lift nach oben | [[+]] Wasserkraftwerk |

[[Klick]]

**Versuch:** Verbindet zwei kleine Motoren mit zwei Kabeln. Dreht einen mit der Hand. Was macht der andere? [[+]] Er dreht sich auch. Der erste ist der Generator, der zweite der Motor.""")

A('Übung 2', ['pu3-mo-richtung-ein', 'pu3-mo-dynamo-mc', 'pu3-mo-wind-luecke'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Motor | Strom hinein, Bewegung heraus |
> | Generator | Bewegung hinein, Strom heraus |
> | Umpolen | damit der Motor nicht stehen bleibt |
> | mehr Spannung | schneller drehen, stärkerer Magnet, mehr Windungen |

**Rückblick:** Beim E-Scooter war B richtig. Das nennt man Rekuperation. Welche Fahrzeuge in Österreich machen das noch?""")

A('Selbsttest', ['pu3-mo-st-mc', 'pu3-mo-st-gen-mc', 'pu3-mo-st-hand-mc'])

L("""**Zeit:** 4 Stunden. Kernweg: Schritte 1, 2, 5 und 6. Der Motorbau ist das Erlebnis, aber er braucht Geduld.

| Ablauf | Minuten |
| Abstimmen | 5 |
| Warum dreht sich ein Motor? | 20 |
| Motor bauen | 60 |
| Generator | 20 |
| Zwei Richtungen, zwei Motoren | 25 |
| Üben | 40 |

**Material je Gruppe:** Monozelle (D) oder Mignonzelle, runder Magnet, 50 cm Kupferlackdraht (0,5 bis 0,8 mm), zwei große Büroklammern, Gummiring, Schleifpapier. Für die ganze Klasse: zwei kleine Spielzeugmotoren, zwei Kabel, Fahrraddynamo.

**Wenn der Motor nicht läuft:** Meistens ist der Lack nicht sauber ab oder die Spule nicht ausgewuchtet. Leicht anstoßen, Magnet umdrehen.

**Das glauben viele:** „Ein Generator erzeugt Energie.“ Er wandelt Bewegungsenergie um. Wer Strom entnimmt, muss fester kurbeln. Das führt zum Lernpfad „Energie bleibt erhalten“.

**Hintergrund:** Die Animation zeigt die Spule als Elektromagneten. Das genügt für die 3. Klasse. Die Kraft auf den Leiter kommt erst in der Oberstufe. Viele moderne Motoren drehen den Magneten und lassen die Spulen ruhen.

**Berufe:** Mechatronik, Kraftwerkstechnik, Kfz-Technik.""")
PF('motor', 'Elektromotor und Generator',
   'Verstehen, warum sich ein Motor dreht, den einfachsten Motor der Welt bauen und ihn umgekehrt als Generator verwenden. Etwa 190 Minuten.',
   'Elektromotor und Generator')
PK('motor', 'Elektromotor und Generator', ['pu3-mo-pk-ein', 'pu3-mo-pk-lampe-mc', 'pu3-mo-pk-luecke', 'pu3-mo-pk-tab', 'pu3-mo-pk-stark-mc', 'pu3-mo-pk-perpetuum-mc'], 'Elektromotor und Generator')
