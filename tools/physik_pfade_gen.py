"""Erzeugt tools/physik_pfade.js (fertige Lernpfade für Physik) aus lesbaren Texten.

Aufruf: python3 tools/physik_pfade_gen.py, danach python3 tools/build_physik.py und python3 tools/build_mathe.py.
Textformat wie bei Mathematik (siehe mathe_pfade_gen.py): Leerzeile = Absatz, **fett**, Zeilen mit | = Tabelle,
Zeilen mit > = farbige Merkbox, [[Grafik 1]] = erstes Diagramm aus graphs,
[[Animation name]] als eigener Absatz = eingebaute Animation (kern, zerfallsarten, abschirmung, zerfall, kette, fusion).
Animationen und Diagramme früh im Schritt platzieren: Am PC stehen sie rechts neben dem Text.
Didaktik (Johannes): Einstiegsfrage statt Definition, ein Beispiel als roter Faden, Wichtiges in Merkboxen,
in Physik wenig Mathematik (das Zerfallsgesetz kommt in Mathematik). Beim Überarbeiten 'v' erhöhen.
"""
import json, pathlib
schritte=[]
T=lambda titel,text,graphs=None: schritte.append({'typ':'text','titel':titel,'text':text,**({'graphs':graphs} if graphs else {})})
A=lambda titel,ids: schritte.append({'typ':'aufgaben','titel':titel,'aufgaben':ids})

T('Worum geht es?',"""1991 entdeckten zwei Wanderer in den Ötztaler Alpen einen Toten im Eis. Zuerst dachte man an einen verunglückten Bergsteiger. Heute weiß man: Ötzi lebte vor rund **5300 Jahren**.

**Aber woher weiß man das so genau?** Ötzi hatte ja keinen Ausweis dabei. Die Antwort steckt in seinen Atomkernen: Ein winziger Teil davon ist radioaktiv und wirkt wie eine Uhr, die seit seinem Tod läuft.

In diesem Lernpfad erfährst du,
1. woraus ein Atomkern besteht,
2. welche Strahlung radioaktive Kerne aussenden und wie man sich davor schützt,
3. was die Halbwertszeit ist und wie man damit Ötzis Alter bestimmt,
4. wie Kernkraftwerke und die Sonne Energie aus Atomkernen gewinnen.

Zum Ausprobieren gibt es Animationen. Rechnen musst du kaum.""")

T('Was steckt im Atomkern?',"""[[Animation kern]]

Ötzis Knochen enthalten Kohlenstoff, so wie jedes Lebewesen. **Sind alle Kohlenstoffatome gleich?** Fast: Sie unterscheiden sich in ihrem Kern.

Jedes Atom hat in der Mitte einen winzigen **Atomkern**, außen herum sind die Elektronen. Wäre ein Atom so groß wie ein Fußballstadion, dann wäre der Kern nur so groß wie ein Stecknadelkopf. Trotzdem steckt fast die ganze Masse im Kern.

Der Kern besteht aus zwei Sorten von Teilchen: **Protonen** (positiv geladen) und **Neutronen** (ohne Ladung). Zusammen heißen sie **Nukleonen**, also Kernteilchen.

> **Protonenzahl:** legt das Element fest. Kohlenstoff hat immer 6 Protonen.
> **Massenzahl** = Protonen + Neutronen (die Zahl in „Kohlenstoff-14“)
> **Isotope:** Kerne desselben Elements (gleich viele Protonen) mit verschieden vielen Neutronen, z. B. C-12 und C-14.

**Probier es im Kernbaukasten aus:** Mach aus C-12 ein C-14. Gib dann ein Proton dazu. Was wird aus dem Kohlenstoff?

C-12 (6 Protonen, 6 Neutronen) ist stabil. C-14 hat 2 Neutronen mehr. Solche Kerne halten nicht ewig: Sie sind **radioaktiv**. Von einer Billion Kohlenstoffatomen in deinem Körper ist ungefähr eines ein C-14.""")

A('Übung 1: Aufbau des Kerns',['kp-aufbau-tab','kp-isotope'])

T('Radioaktive Strahlung: α, β und γ',"""[[Animation zerfallsarten]]

**Was passiert mit einem C-14-Kern?** Irgendwann wandelt er sich um und schleudert dabei etwas heraus. Das nennt man **radioaktive Strahlung**. Es gibt drei Arten. Probier sie in der Animation aus.

> | Strahlung | Was fliegt weg? | Was passiert mit dem Kern? |
> | α (Alpha) | ein Heliumkern: 2 Protonen + 2 Neutronen | 2 Protonen und 2 Neutronen weniger: ein anderes Element |
> | β (Beta) | ein schnelles Elektron | ein Neutron wird zum Proton: ein anderes Element |
> | γ (Gamma) | energiereiche Strahlung wie Licht, nur viel stärker | nur Energie: Das Element bleibt gleich |

C-14 ist ein **Betastrahler**: Ein Neutron wird zum Proton. Aus 6 Protonen werden 7, aus Kohlenstoff wird Stickstoff.

**Und was hat das mit Ötzi zu tun?** Solange ein Lebewesen lebt, nimmt es mit der Nahrung (Pflanzen aus der Luft) immer neues C-14 auf. Nach dem Tod kommt nichts mehr dazu. Ab dann wird das C-14 langsam weniger: Die Uhr beginnt zu laufen.""")

T('Wie schützt man sich vor Strahlung?',"""[[Animation abschirmung]]

**Kann ein Blatt Papier vor radioaktiver Strahlung schützen?** Bei einer Strahlungsart schon! Probier in der Animation aus, welche Strahlung wo hängen bleibt.

> | Strahlung | wird aufgehalten von |
> | α | einem Blatt Papier oder der obersten Hautschicht |
> | β | einigen Millimetern Aluminium |
> | γ | dicken Schichten aus Blei oder Beton (nur abgeschwächt, nie ganz) |

Radioaktive Strahlung kann Zellen schädigen und Krebs auslösen. Darum gelten drei Schutzregeln:

> **Strahlenschutz:** großer **Abstand**, gute **Abschirmung**, kurze **Aufenthaltsdauer**

**Achtung, Ausnahme:** α-Strahlung ist von außen harmlos, weil schon die Haut sie aufhält. Gelangt ein α-Strahler aber in den Körper, ist er besonders gefährlich. Das passiert zum Beispiel mit **Radon**, einem radioaktiven Gas aus dem Boden. Radon ist die größte natürliche Strahlenquelle in Österreich. Regelmäßiges Lüften hilft.""")

A('Übung 2: Strahlung',['kp-strahlen-zuord','kp-c14-luecke','kp-alpha-tab','kp-strahlung','kp-schutz'])

g_c14={'x':'t in Jahren','y':'C-14 in %','xmax':25000,'ymax':100,'xstep':5000,'ystep':25,'kurven':[{'f':'100*0.5^(x/5730)'}],
  'marken':[{'x':5730,'y':50,'t':'die Hälfte','pos':'or'},{'x':11460,'y':25,'t':'ein Viertel','pos':'or'},{'x':17190,'y':12.5,'t':'ein Achtel','pos':'or'}],
  'unter':'So nimmt das C-14 nach dem Tod eines Lebewesens ab: alle 5730 Jahre auf die Hälfte.'}

T('Halbwertszeit: die Uhr im Atomkern',"""[[Animation zerfall]]

**Wann zerfällt ein bestimmter C-14-Kern?** Morgen? In 10 000 Jahren? Das kann niemand vorhersagen. Der Zerfall eines einzelnen Kerns ist **reiner Zufall**.

Bei sehr vielen Kernen gibt es aber eine feste Regel. Starte die Animation und schau, wie viele Kerne nach jeder Halbwertszeit noch übrig sind.

> **Halbwertszeit:** die Zeit, nach der die Hälfte der radioaktiven Kerne zerfallen ist.
> | Zeit | 1 Halbwertszeit | 2 Halbwertszeiten | 3 Halbwertszeiten |
> | noch übrig | die Hälfte | ein Viertel | ein Achtel |

Jeder radioaktive Stoff hat seine eigene Halbwertszeit: C-14 rund **5700 Jahre** (genau 5730), Cäsium-137 rund 30 Jahre, manche Stoffe nur Sekunden.

[[Grafik 1]]

**Jetzt zu Ötzi:** Seit seinem Tod sind etwa 5300 Jahre vergangen, also noch nicht ganz eine Halbwertszeit. Darum ist noch **etwas mehr als die Hälfte** seines C-14 übrig. Forscher:innen messen, wie viel C-14 noch da ist, und lesen daraus das Alter ab. Das ist die **C-14-Methode** (Radiokarbonmethode). Sie funktioniert bis etwa 50 000 Jahre.""",[g_c14])

A('Übung 3: Halbwertszeit',['kp-zufall','kp-oetzi-klick','kp-alter','kp-tscherno-tab','kp-halbwert-klick'])

T('Kernspaltung: Energie aus Uran',"""[[Animation kette]]

In **Zwentendorf** in Niederösterreich steht ein fertig gebautes Kernkraftwerk, das nie Strom geliefert hat: 1978 stimmte die Mehrheit in einer Volksabstimmung dagegen. **Woher hätte es seine Energie bekommen?**

Aus der **Kernspaltung**: Trifft ein Neutron einen Uran-235-Kern, dann zerplatzt der Kern in zwei mittelschwere Bruchstücke. Dabei werden viel Energie und 2 bis 3 neue Neutronen frei.

> **Kernspaltung:** Neutron + Uran-235 → zwei Bruchstücke + 2 bis 3 Neutronen + Energie
> **Kettenreaktion:** Die neuen Neutronen spalten weitere Kerne, diese wieder weitere und so fort.

Probier es in der Animation aus: Ohne Steuerstäbe wächst die Zahl der Spaltungen lawinenartig, wie in einer Atombombe. Im Kernkraftwerk fangen **Steuerstäbe** Neutronen ein. So bleibt die Kettenreaktion unter Kontrolle.

Die Energiemenge ist riesig: Die Spaltung von 1 Gramm Uran-235 liefert ungefähr so viel Energie wie das Verbrennen von 3 Tonnen Kohle. Dafür bleiben radioaktive Abfälle übrig, die zum Teil viele tausend Jahre lang strahlen.""")

T('Kernfusion: das Feuer der Sonne',"""[[Animation fusion]]

Die Sonne leuchtet seit rund 4,6 Milliarden Jahren. Bestünde sie aus Kohle, wäre sie nach einigen tausend Jahren ausgebrannt. **Was brennt da?**

Im Inneren der Sonne ist es rund 15 Millionen Grad heiß. Die Wasserstoffkerne sind dort so schnell, dass sie zusammenstoßen und **verschmelzen**. Aus vier Wasserstoffkernen wird in mehreren Schritten ein Heliumkern. Das nennt man **Kernfusion**.

Der Heliumkern ist ein kleines bisschen leichter als die vier Wasserstoffkerne zusammen. Diese fehlende Masse wird zu Energie (Einsteins berühmte Formel E = m · c²). So wird die Sonne jede Sekunde um rund 4 Millionen Tonnen leichter.

> | | Kernspaltung | Kernfusion |
> | Was passiert? | ein schwerer Kern zerfällt in zwei mittelschwere | leichte Kerne verschmelzen zu einem schwereren |
> | Beispiel | Uran-235 im Kernkraftwerk | Wasserstoff zu Helium in der Sonne |

Auf der Erde versucht man seit Jahrzehnten, Fusionskraftwerke zu bauen, zum Beispiel im Forschungsprojekt ITER in Frankreich. Bis sie Strom liefern, wird es aber noch dauern.""")

T('Das Wichtigste auf einen Blick',"""> | Begriff | Das Wichtigste |
> | Atomkern | Protonen (positiv) und Neutronen (ohne Ladung) |
> | Isotope | gleiches Element (gleich viele Protonen), verschieden viele Neutronen |
> | α-Strahlung | Heliumkerne; Papier hält sie auf; im Körper sehr gefährlich |
> | β-Strahlung | Elektronen; einige Millimeter Aluminium halten sie auf |
> | γ-Strahlung | energiereiche Strahlung; Blei oder Beton schwächen sie ab |
> | Halbwertszeit | Zeit, nach der die Hälfte der Kerne zerfallen ist |
> | Kernspaltung | schwerer Kern zerplatzt, Kettenreaktion, Kernkraftwerk |
> | Kernfusion | leichte Kerne verschmelzen, Energiequelle der Sonne |

**Ötzi in drei Sätzen:** Nach seinem Tod hat Ötzi kein neues C-14 mehr aufgenommen. Das vorhandene C-14 zerfällt mit einer Halbwertszeit von rund 5700 Jahren. In seinen Knochen ist noch etwas mehr als die Hälfte davon übrig, also ist er etwas jünger als 5700 Jahre: rund 5300 Jahre.""")

A('Selbsttest',['kp-kette','kp-steuerstaebe','kp-umwandlungen-zuord','kp-luecke','as-sonne','kp-rest'])
kernphysik=schritte

v=[{'id':'v-ph2-kernphysik','m':2,'v':1,'titel':'Kernphysik',
   'beschr':'Vom Aufbau des Atomkerns über radioaktive Strahlung und Halbwertszeit (Wie alt ist Ötzi?) bis zu Kernspaltung und Kernfusion. Mit sechs Animationen zum Ausprobieren, ohne Zerfallsgesetz. Etwa 60 Minuten.',
   'schritte':kernphysik}]
ziel = pathlib.Path(__file__).with_name('physik_pfade.js')
ziel.write_text('/* Fertige Lernpfade (Vorlagen) für Physik. Nicht von Hand ändern: erzeugt von tools/physik_pfade_gen.py */\n'+json.dumps(v,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
print('ok', len(kernphysik))
