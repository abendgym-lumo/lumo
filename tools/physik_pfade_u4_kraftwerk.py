"""Physik 4. Klasse: 4.9 Kraftwerke im Vergleich, 4.13 Woran Physik heute forscht (01.01.2027). Aufgaben pu4-kr-*, pu4-fo-* (physik_u4_kraftwerk.js)."""
from physik_pfade_ulib import BauU
B = BauU(4)
T, A, L, PF, PK = B.T, B.A, B.L, B.PF, B.PK

# ===================================================================================================================== 4.9
T('Was glaubst du?', """**Woher kommt der Strom in Österreich? Welche Quelle liefert am meisten?**

| | Meine Vermutung |
| A | Atomkraft |
| B | Wind |
| C | Wasserkraft |
| D | Kohle |

[[Klick]]

Schätzt zuerst, wie viele von 100 Lampen diese Quelle betreibt.

| Quelle | Lampen von 100 (2025) |
| Wasser | [[+]] 51 |
| Sonne | [[+]] 13 |
| Gas | [[+]] 13 |
| Wind | [[+]] 12 |
| Holz, Biogas und anderes | [[+]] 11 |""")

T('Forschen: Windrad hebt Büroklammern', """**Baut ein Windrad aus Papier, einem Holzspieß und einem Trinkhalm.** An den Spieß kommt ein Faden mit Büroklammern.

| | So geht es |
| 1 | Papierrad falten und fest auf den Spieß stecken. |
| 2 | Spieß durch den Trinkhalm schieben, den Halm am Tischrand ankleben. |
| 3 | Mit dem Föhn (kalt) aus 50 cm Abstand anblasen. |

| Ich ändere | Klammern gehoben |
| 2 Flügel | |
| 4 Flügel | |
| stärker gedrehte Flügel | |

[[Klick]]

Welche Energie wird hier in welche umgewandelt? [[+]] Bewegung der Luft in Bewegung des Rades, dann in Lageenergie der Klammern.""")

T('So wird Strom gemacht', """**Sechs Kraftwerke, fast immer dieselbe Idee. Welcher Teil kommt fast überall vor?**

[[Animation pukwkette]]

[[Klick]]

> Fast jedes Kraftwerk dreht einen **Generator**: Ein Magnet dreht sich neben Spulen, und Strom fließt.
> Nur die **Solarzelle** macht aus Licht direkt Strom.""")

A('Übung 1', ['pu4-kr-kette-luecke', 'pu4-kr-ein', 'pu4-kr-dampf-mc'])

T('Eine Stadt versorgen', """**Du planst den Strom für 5000 Haushalte.** Schaffst du an allen drei Tagen mehr als 90 % ohne Gas?

[[Animation pudorf]]

[[Klick]]

| | Was habt ihr gebaut? | erneuerbar |
| Sommer­tag | | |
| Winter­tag | | |
| trüber Tag | | |

[[Klick]]

> Strom muss genau dann gemacht werden, **wenn er gebraucht wird**.
> Sonne und Wind brauchen darum **Speicher** und **Leitungen** zu den Nachbarn.""")

T('Steckbrief der Kraftwerke', """**Jede Gruppe übernimmt ein Kraftwerk und verteidigt es.** Die anderen suchen die Schwächen.

| | gut | schlecht |
| Wasser | [[+]] Tag und Nacht, regelbar | [[+]] stört Fluss und Fische |
| Wind | [[+]] stark im Winter | [[+]] schwankt, weit sichtbar |
| Sonne | [[+]] am Dach ist Platz | [[+]] nachts nichts, im Winter wenig |
| Gas | [[+]] läuft sofort an | [[+]] CO₂, muss gekauft werden |
| Atom | [[+]] wenig CO₂, viel Strom | [[+]] Abfall, Unfallgefahr, teuer |
| Bio­masse | [[+]] regelbar, von hier | [[+]] braucht viel Wald und Feld |""")

T('Der Gemeinderat entscheidet', """**Am Hügel neben dem Dorf sollen zwei Windräder stehen.** Zieht eine Rolle, bereitet euch fünf Minuten vor und stimmt am Ende ab.

| Rolle | Was ist dir wichtig? |
| Bürger­meisterin | Geld für die Gemeinde, Frieden im Dorf |
| Anrainer | Ruhe, schöne Aussicht |
| Energie­firma | viel Wind, kurze Leitung |
| Vogel­schützer | Brutplätze, Zugvögel |
| Jugend­liche | Klima in 50 Jahren |

[[Klick]]

Welche Gründe sind **messbar** (Lärm, Strom, Geld), welche sind **Werte**?

Wirklich passiert: 1978 stand in Zwentendorf ein fertiges Atomkraftwerk. Bei einer Volksabstimmung sagten 50,5 % Nein. Es ging nie in Betrieb.""")

A('Übung 2', ['pu4-kr-graph-mc', 'pu4-kr-tab', 'pu4-kr-argument-ein'])

T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Generator | macht aus Bewegung Strom |
> | erneuer­bar | Wasser, Wind, Sonne, Holz |
> | fossil | Kohle, Öl, Gas: viel CO₂ |
> | Problem | Strom wird nicht immer dann gemacht, wenn man ihn braucht |
> | Lösung | Speicher, Leitungen, Sparen |

**Rückblick:** C war richtig. Im Winter kauft Österreich oft Strom aus dem Ausland. Warum gerade im Winter? [[+]] Die Flüsse führen wenig Wasser, die Sonne scheint kurz, und man braucht mehr Strom.""")

A('Selbsttest', ['pu4-kr-st-mc', 'pu4-kr-st-solar-mc', 'pu4-kr-st-plan-mc'])

L("""**Zeit:** 4 Stunden. Kernweg: Schritte 1, 3, 5, 6 und 9.

| Ablauf | Minuten |
| Abstimmen | 5 |
| Windrad bauen | 40 |
| Kraftwerkstypen | 20 |
| Eine Stadt versorgen | 25 |
| Steckbriefe | 25 |
| Gemeinderat | 30 |
| Üben | 45 |

**Material je Gruppe:** festes Papier, Holzspieß, dicker Trinkhalm, Faden, Büroklammern, Klebeband, ein Föhn für alle.

**Zahlen:** Stromerzeugung Österreich 2025: 73,1 TWh, Verbrauch 71,5 TWh (E-Control, Austrian Power Grid). CO₂ je Kilowattstunde: mittlere Werte mit Bau und Brennstoff, Weltklimarat 2014. Zwentendorf: 5. November 1978, 50,47 % Nein.

**Modell der Stadt:** mittlerer Bedarf 2 Megawatt, Windrad 3 Megawatt, Solardach 5 Kilowatt-Peak, Speicher 8 Megawattstunden. Der trübe Tag ist das eigentliche Problem. Weisen Sie darauf hin, dass ein Jahr mehr ist als drei Tage.

**Das glauben viele:** „Im Kraftwerk werden Elektronen erzeugt.“ „Strom kann man im Netz speichern.“ „Atomkraftwerke machen den Strom direkt aus Strahlung.“ Auch dort wird Wasser gekocht.

**Ethisch bewerten:** Der Lehrplan verlangt es. Trennen Sie Tatsachen und Werte, und lassen Sie jede begründete Meinung gelten.

**Berufe:** Elektrotechnik, Mechatronik, Solarteurin und Solarteur, Energietechnik (HTL, Lehre).

**Fächer verbinden:** Geografie, Politische Bildung, Technisches Werken.

**Sicherheit:** Föhn nur kalt und nicht in Wassernähe.""")
PF('kraftwerke', 'Kraftwerke im Vergleich',
   'Ein Windrad bauen, sechs Kraftwerke vergleichen, eine kleine Stadt versorgen und im Gemeinderat abstimmen. Etwa 190 Minuten.',
   'Kraftwerke und Energieversorgung')
PK('kraftwerke', 'Kraftwerke im Vergleich', ['pu4-kr-pk-zuord', 'pu4-kr-pk-luecke', 'pu4-kr-pk-tab', 'pu4-kr-pk-graph-mc', 'pu4-kr-pk-pump-mc', 'pu4-kr-pk-atom-mc'], 'Kraftwerke und Energieversorgung')

# ===================================================================================================================== 4.13
T('Was glaubst du?', """**Welche dieser Maschinen gibt es wirklich in Österreich?**

| | |
| A | einen Computer, der mit einzelnen Atomen rechnet |
| B | eine Uhr, die mit Atomkernen tickt |
| C | eine Anlage, die Krebs mit schnellen Teilchen bestrahlt |
| D | einen Motor, der ohne Energie ewig läuft |

Steht bei jedem Punkt auf, den ihr für wahr haltet.""")

T('Vom Weltall zum Quark', """**Physik forscht am Größten und am Kleinsten.** Schätzt vor jedem Schritt: Was kommt als Nächstes?

[[Animation pugroesse]]

[[Klick]]

Welche dieser Welten würde dich interessieren? Schreib eine eigene Frage dazu auf.""")

T('Teilchen prallen zusammen', """**Was kommt heraus, wenn winzige Teilchen fast mit Lichtgeschwindigkeit zusammenstoßen?**

[[Animation puring]]

[[Klick]]

> Ein **Teilchenbeschleuniger** macht Teilchen sehr schnell.
> Beim Zusammenstoß wird aus **Energie** neue **Materie**.

[[Klick]]

Der große Ring am CERN steht seit Sommer 2026 still und wird umgebaut. Um **2030** soll er mit viel mehr Zusammenstößen wieder anlaufen. Wie alt bist du dann?""")

T('Forschung, die heilt', """**In Wiener Neustadt steht auch ein Beschleuniger, aber für Kranke.** Wo geben die Strahlen ihre Energie ab? Vergleiche.

[[Animation puprot]]

[[Klick]]

| | Röntgen | Ionen |
| vor dem Tumor | [[+]] viel | [[+]] wenig |
| im Tumor | [[+]] mittel | [[+]] am meisten |
| hinter dem Tumor | [[+]] noch etwas | [[+]] fast nichts |""")

A('Übung 1', ['pu4-fo-zuord', 'pu4-fo-gross-tab', 'pu4-fo-ionen-mc'])

T('Drei Nachrichten aus Österreich', """**Jede Gruppe nimmt eine Nachricht und erklärt sie den anderen in drei Sätzen.**

| Wo? | Was? | Wozu? |
| Wien, Oktober 2026 | Eine Uhr tickt mit Atom­kernen: in 30 Millionen Jahren eine Sekunde falsch. | [[+]] genauer messen, neue Physik finden |
| Inns­bruck, Nov. 2026 | Ein Quanten­computer mit 20 Qubits hilft allen Uni­versitäten. | [[+]] neue Stoffe be­rechnen |
| Wiener Neu­stadt | 3700 Menschen wurden schon mit schnellen Teil­chen bestrahlt. | [[+]] Krebs heilen, Gesundes schonen |""")

T('Forschung oder Unsinn?', """**Drei Fragen helfen dir bei jeder Meldung.**

| | |
| 1 | Wer sagt es? |
| 2 | Hat es jemand nachgeprüft? |
| 3 | Will mir jemand etwas verkaufen? |

[[Animation pumeldung]]""")

T('Forschen: Eine echte Nachricht', """**Sucht eine Nachricht aus der Physik, die nicht älter als ein Jahr ist.** Macht daraus ein Plakat oder zwei Minuten Vortrag.

| Frage | Unsere Antwort |
| Was wurde herausgefunden? | |
| Wer hat geforscht, und wo steht es? | |
| Wozu ist es gut? | |
| Was weiß man noch nicht? | |
| Wie sicher sind wir (1 bis 5)? | |""")

A('Übung 2', ['pu4-fo-quelle-ein', 'pu4-fo-luecke', 'pu4-fo-kosten-mc'])

T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Forschung | fragt, misst, und andere prüfen nach |
> | CERN | neue Teilchen aus Energie |
> | Ionen | treffen den Tumor, schonen den Rest |
> | Quanten­computer | rechnet mit Atomen |
> | gute Quelle | Name, Messung, zweite Gruppe |

**Rückblick:** A, B und C gibt es. D kann es nicht geben. Warum nicht? [[+]] Energie entsteht nicht aus nichts. Jede Reibung bremst den Motor.""")

A('Selbsttest', ['pu4-fo-st-mc', 'pu4-fo-st-wissen-mc', 'pu4-fo-st-motor-mc'])

L("""**Zeit:** 3 Stunden, der Vortrag kommt später dazu. Kernweg: Schritte 1, 2, 4, 6 und 7.

| Ablauf | Minuten |
| Aufstehen | 5 |
| Vom Weltall zum Quark | 15 |
| CERN | 10 |
| Ionen gegen Krebs | 15 |
| Drei Nachrichten | 25 |
| Forschung oder Unsinn? | 15 |
| Eigene Nachricht | 45 |
| Üben | 25 |

**Zum Nachlesen (gelesen am 1. Jänner 2027):** Atomkernuhr: tuwien.at, 8. Oktober 2026, Fachzeitschrift Nature (TU Wien und PTB Braunschweig, eine zweite Gruppe in China). Quantencomputer: news.at, 30. November 2026 (Universität Innsbruck, Firma AQT, 20 Qubits). MedAustron: news.at, 9. Oktober 2026, 3700 Behandelte seit 2016. CERN: home.cern, letzte Zusammenstöße am 27. Juni 2026, Neustart etwa Mitte 2030.

**Bitte jährlich prüfen:** Dieser Lernpfad veraltet am schnellsten. Ersetzen Sie die drei Nachrichten durch neue, der Aufbau bleibt.

**Das glauben viele:** „Forschung weiß immer alles sicher.“ „Wenn Forschende ihre Meinung ändern, haben sie versagt.“ Gerade das Nachprüfen und Verbessern macht Forschung stark.

**Ausflüge:** Ars Electronica Center Linz, Technisches Museum Wien, Lange Nacht der Forschung, CERN (Führungen für Schulklassen).

**Berufe:** Physiklaborantin und Physiklaborant (Lehre), Medizintechnik, Radiologietechnologie, Studium Physik.

**Fächer verbinden:** Deutsch (Nachricht zusammenfassen), Digitale Grundbildung, Englisch.""")
PF('forschung', 'Woran Physik heute forscht',
   'Vom Weltall zum Quark, Teilchen gegen Krebs, drei Nachrichten aus Österreich und: Forschung oder Unsinn? Etwa 155 Minuten.',
   'Physik heute')
PK('forschung', 'Woran Physik heute forscht', ['pu4-fo-pk-zuord', 'pu4-fo-pk-luecke', 'pu4-fo-pk-tab', 'pu4-fo-pk-cern-mc', 'pu4-fo-pk-uhr-mc', 'pu4-fo-pk-meldung-mc'], 'Physik heute')
