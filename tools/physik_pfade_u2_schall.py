"""Physik 2. Klasse: 2.6 Wie wir hören, 2.7 Ohren und Augen schützen (01.01.2027). Aufgaben pu2-ho-*, pu2-sz-* (physik_u2_schall.js)."""
from physik_pfade_ulib import BauU
B = BauU(2)
T, A, L, PF, PK = B.T, B.A, B.L, B.PF, B.PK

# ===================================================================================================================== 2.6
T('Was glaubst du?', """**Deine Freundin ruft dich über den Schulhof. Was kommt dabei von ihrem Mund bis zu deinem Ohr?**

| | Meine Vermutung |
| A | Luft, sie strömt wie Wind von ihr zu dir. |
| B | Eine Schwingung, die Luftteilchen selbst bleiben fast am Platz. |
| C | Kleine Schallteilchen, die durch die Luft fliegen. |
| D | Nichts, das Ohr holt sich den Ton. |

Leg die Hand an deinen Hals und summ einen Ton. Was spürst du?""")

T('Schall ist Zittern', """**Verfolge das rote Teilchen.** Wandert es bis zum Ohr?

[[Animation puschall]]

[[Klick]]

> **Schall** ist eine Schwingung, die sich ausbreitet.
> Die Teilchen schwingen nur **hin und her**. Die Schwingung wandert weiter.

[[Klick]]

| | so schwingen die Teilchen |
| laut | [[+]] weit |
| leise | [[+]] nur ein bisschen |
| hoher Ton | [[+]] oft in einer Sekunde |
| tiefer Ton | [[+]] selten in einer Sekunde |""")

T('Forschen: Tanzender Reis', """**Kann man Schall sehen?** Spannt Frischhaltefolie fest über eine Schüssel und streut ein paar Reiskörner darauf.

| | So geht es | Was macht der Reis? |
| 1 | Schlagt knapp daneben auf einen Topfdeckel. | |
| 2 | Singt laut und tief in die Nähe der Folie (nicht blasen). | |
| 3 | Geht weiter weg und versucht es noch einmal. | |

[[Klick]]

Die Folie macht dasselbe wie das **Trommelfell** in deinem Ohr: Sie schwingt mit.""")

A('Übung 1', ['pu2-ho-schwing-mc', 'pu2-ho-luecke', 'pu2-ho-laut-ein'])

T('Der Weg durch das Ohr', """**Sechs Stationen bis zum Gehirn.** Tipp sie der Reihe nach an.

[[Animation puohr]]

[[Klick]]

> **Sender** (Mund), **Weg** (Luft), **Empfänger** (Ohr): wie beim Sehen.
> Hören tust du erst im **Gehirn**.""")

T('Wie hoch hörst du?', """**Stellt den Ton zuerst leise.** Die Lehrkraft spielt immer höhere Töne. Hand herunter, sobald du nichts mehr hörst.

[[Animation puton]]

[[Klick]]

> Wie oft etwas in einer Sekunde schwingt, heißt **Frequenz**. Man misst sie in **Hertz** (Hz).
> Menschen hören von etwa 20 Hz bis 20 000 Hz.

[[Klick]]

Mit dem Alter hört man hohe Töne immer schlechter. Wer hat am längsten aufgezeigt?""")

T('Schall braucht Zeit', """**Schall ist schnell, aber viel langsamer als Licht.** In einer Sekunde schafft er etwa 340 m.

| Zeit zwischen Blitz und Donner | so weit weg |
| 3 s | [[+]] 1 km |
| 6 s | [[+]] 2 km |
| 15 s | [[+]] 5 km |

[[Klick]]

**Und im Weltall?** [[+]] Dort gibt es keine Luft, also nichts, was schwingen kann. Im Weltall ist es völlig still, auch wenn es in Filmen kracht.""")

A('Übung 2', ['pu2-ho-weg-mc', 'pu2-ho-donner-tab', 'pu2-ho-all-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Merke |
> | Schall | Schwingung, die sich ausbreitet |
> | Frequenz | Schwingungen in einer Sekunde, in Hz |
> | laut | Die Teilchen schwingen weit. |
> | hoch | Sie schwingen oft. |
> | Tempo | 340 m in 1 s, 1 km in 3 s |
> | ohne Luft | kein Schall |

**Rückblick:** B war richtig. Spielt es nach: Stellt euch in einer Reihe auf, Hände auf die Schultern der Person vor euch, und gebt einen leichten Schubs weiter.""")

A('Selbsttest', ['pu2-ho-st-mc', 'pu2-ho-st-ton-mc', 'pu2-ho-st-eisen-mc'])

L("""**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1, 2, 3, 5 und 6.

| Ablauf | Minuten |
| Abstimmen, Hand an den Hals | 10 |
| Schall ist Zittern | 15 |
| Tanzender Reis | 25 |
| Weg durch das Ohr | 15 |
| Hörtest | 15 |
| Schall braucht Zeit | 10 |
| Üben | 40 |

**Material je Gruppe:** Schüssel, Frischhaltefolie, Reiskörner, Topf und Kochlöffel. Dazu Stimmgabel mit Wasserglas, wenn vorhanden.

**Hörtest:** Die Animation spielt leise Töne von 1,5 Sekunden. Viele Klassenlautsprecher schaffen die ganz tiefen und die ganz hohen Töne nicht, das sagt dann nichts über die Ohren. Kinder, die schlecht hören, nicht bloßstellen: Alle schließen die Augen.

**Das glauben viele:** „Beim Reden strömt Luft bis zum anderen.“ „Lauter ist höher.“ Beides zeigt die Animation mit den zwei Reglern.

**Hintergrund:** In der Animation ist Bewegung und Abstand der Teilchen stark übertrieben. Gezeichnet ist nur die geordnete Bewegung durch den Schall, nicht die ungeordnete Wärmebewegung.

**Fächer verbinden:** Musik (Kammerton 440 Hz), Biologie (Ohr).""")
PF('hoeren', 'Wie wir hören',
   'Vom tanzenden Reis bis ins Gehirn: Schall ist eine Schwingung. Mit Hörtest und dem Weg durch das Ohr. Etwa 150 Minuten.',
   'Schall und Hören')
PK('hoeren', 'Wie wir hören', ['pu2-ho-pk-zuord', 'pu2-ho-pk-luecke', 'pu2-ho-pk-tab', 'pu2-ho-pk-echo-mc', 'pu2-ho-pk-hund-mc', 'pu2-ho-pk-becher-mc'], 'Schall und Hören')

# ===================================================================================================================== 2.7
T('Was glaubst du?', """**Im Konzert steht jemand direkt vor der Box. Wie lange ist das sicher für die Ohren?**

| | Meine Vermutung |
| A | so lange man will, das Ohr gewöhnt sich daran |
| B | etwa 4 Stunden |
| C | etwa 15 Minuten |
| D | nur eine Sekunde |

Hat es bei dir nach lauter Musik schon einmal im Ohr gepfiffen?""")

T('Abstand hilft', """**Schick Mia weiter weg von der Box.** Schau, was mit der sicheren Zeit passiert.

[[Animation pulaut]]

[[Klick]]

| Abstand | am Ohr | sicher |
| 1 m | 100 dB | [[+]] 15 Minuten |
| 2 m | 94 dB | [[+]] 1 Stunde |
| 4 m | 88 dB | [[+]] 4 Stunden |

[[Klick]]

> **Lautstärke** misst man in **Dezibel** (dB).
> Ab **85 dB** wird es auf Dauer gefährlich. Je **3 dB mehr** darf man nur **halb so lang** zuhören.""")

T('Warum macht Lärm taub?', """**In der Schnecke sitzen feine Härchen.** Sie machen aus der Schwingung ein Signal für das Gehirn.

[[Klick]]

Stell dir eine Wiese vor. Gehst du einmal darüber, stehen die Halme wieder auf. Trampeln viele Leute stundenlang darauf, bleiben sie liegen.

[[Klick]]

> Zerstörte Härchen **wachsen nicht nach**. Ein Hörschaden bleibt für immer.

[[Klick]]

**Pfeift es im Ohr oder hörst du wie durch Watte?** [[+]] Das ist eine Warnung. Gönn den Ohren einen ruhigen Tag. Ist es am nächsten Tag nicht weg, geh zur Ärztin oder zum Arzt.""")

T('Forschen: Wie laut ist es hier?', """**Messt mit einer Schallpegel-App.** Ein Handy für die ganze Klasse genügt. Schätzt immer zuerst.

| Ort oder Geräusch | geschätzt | gemessen |
| ganz stille Klasse | | |
| ein Mensch redet | | |
| alle reden | | |
| Gang in der Pause | | |
| Föhn in 50 cm Abstand | | |

[[Klick]]

Welche Regel würdet ihr für eure Klasse vorschlagen?""")

A('Übung 1', ['pu2-sz-laut-ein', 'pu2-sz-halb-tab', 'pu2-sz-kopf-mc'])

T('Auch Augen brauchen Schutz', """**Zu viel Licht schadet den Augen. Man spürt es oft erst Stunden später.**

| Gefahr | So schützt du dich |
| Sonne am Schnee oder Wasser | [[+]] Sonnenbrille mit „UV 400“ und CE-Zeichen |
| direkt in die Sonne schauen | [[+]] nie, auch nicht mit Sonnenbrille |
| Laser­pointer | [[+]] nie auf Menschen oder Tiere richten |
| helles Licht beim Schweißen | [[+]] wegschauen, Schweißer tragen einen Spezialhelm |
| lange am Bildschirm | [[+]] alle 20 Minuten kurz in die Ferne schauen |

[[Klick]]

> Eine dunkle Brille **ohne** UV-Schutz ist schlechter als keine: Die Pupillen werden groß und lassen noch mehr UV-Licht hinein.""")

A('Übung 2', ['pu2-sz-brille-mc', 'pu2-sz-auge-ein', 'pu2-sz-luecke'])

T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Lautstärke | misst man in dB |
> | ab 85 dB | auf Dauer gefährlich |
> | 3 dB mehr | nur mehr halb so lang |
> | Ohren schützen | leiser, weiter weg, kürzer, Ohrstöpsel |
> | Augen schützen | UV 400, nie in Sonne oder Laser schauen |

**Rückblick:** Bei der Box war C richtig. Gestaltet ein kleines Plakat: drei Tipps für das nächste Konzert.""")

A('Selbsttest', ['pu2-sz-st-mc', 'pu2-sz-st-disco-mc', 'pu2-sz-st-ski-mc'])

L("""**Zeit:** 2 bis 3 Stunden. Kernweg: Schritte 1 bis 4, 6 und 8.

| Ablauf | Minuten |
| Abstimmen | 5 |
| Abstand hilft | 20 |
| Warum macht Lärm taub? | 10 |
| Lautstärke messen | 30 |
| Augen schützen | 15 |
| Üben, Plakat | 45 |

**Material:** ein Handy mit Schallpegel-App für die Klasse, Föhn, Maßband, ein Paar Schaumstoff-Ohrstöpsel zum Herzeigen, Sonnenbrillen mit CE-Zeichen. Handy-Apps messen nur ungefähr (auf 5 dB genau).

**Hintergrund:** Grundlage ist die Regel aus dem Arbeitsschutz: 85 dB für 8 Stunden am Tag, je 3 dB mehr halbe Zeit. Im Freien sinkt der Pegel bei doppeltem Abstand um rund 6 dB, in der Disco wegen der Wände weniger. Einzelne Knalle (Böller, 150 dB und mehr) können sofort schaden.

**Das glauben viele:** „Das Ohr gewöhnt sich an Lärm.“ „Dunkle Gläser schützen immer.“

**Fächer verbinden:** Biologie (Ohr, Auge), Musik, Gesundheitsförderung.

**Berufe:** Tontechnik, Hörakustik, Augenoptik, Schweißerei.""")
PF('schutz', 'Ohren und Augen schützen',
   'Wie lange darf man vor der Box stehen? Lautstärke schätzen und messen, und worauf es bei einer Sonnenbrille ankommt. Etwa 125 Minuten.',
   'Schall und Hören')
PK('schutz', 'Ohren und Augen schützen', ['pu2-sz-pk-zuord', 'pu2-sz-pk-tipp-ein', 'pu2-sz-pk-tab', 'pu2-sz-pk-moped-mc', 'pu2-sz-pk-laser-mc', 'pu2-sz-pk-boxen-mc'], 'Schall und Hören')
