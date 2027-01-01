"""Physik 4. Klasse: 4.10 Strahlung im Alltag und in der Medizin, 4.11 Radioaktiver Zerfall, 4.12 Ionisierende Strahlung (01.01.2027). Aufgaben pu4-sr-*, pu4-ze-*, pu4-is-* (physik_u4_strahlung.js)."""
from physik_pfade_ulib import BauU
B = BauU(4)
T, A, L, PF, PK = B.T, B.A, B.L, B.PF, B.PK

# ===================================================================================================================== 4.10
T('Was glaubst du?', """**Was davon ist Strahlung?**

| | |
| A | das Signal vom WLAN |
| B | die Wärme vom Lagerfeuer |
| C | das Licht einer Lampe |
| D | das Röntgenbild beim Arzt |

Steht bei jedem Punkt auf, bei dem ihr Ja sagt. Was ist gefährlich, was nicht?""")

T('Forschen: Unsichtbares sehen', """**Ihr braucht eine Fernbedienung und ein Handy.** Haltet die Fernbedienung vor die Handykamera und drückt eine Taste.

| | Mit dem Auge | Am Handybild |
| Fern­bedienung vorne | | |

[[Klick]]

Was sendet die Fernbedienung? [[+]] Infrarot. Unser Auge sieht es nicht, manche Kameras schon.

**Zweiter Versuch: UV-Perlen.** Sie werden in der Sonne bunt. Deckt je eine Perle ab und wartet eine Minute am offenen Fenster.

| ohne Schutz | Sonnen­creme | T-Shirt | Fenster­glas |
| | | | |""")

T('Die Strahlen-Familie', """**Radio, Licht und Röntgen sind Verwandte.** Tipp die Mitglieder der Reihe nach an.

[[Animation pustrahlen]]

[[Klick]]

> Alle sind **elektromagnetische Wellen** und gleich schnell wie Licht.
> Je **kürzer** die Welle, desto mehr Energie hat jede einzelne Portion.
> **UV**, **Röntgen** und **Gamma** können Zellen schädigen.""")

A('Übung 1', ['pu4-sr-zuord', 'pu4-sr-ein', 'pu4-sr-hitze-mc'])

T('Was kommt durch?', """**Jede Strahlung hat andere Lieblingshindernisse.** Schätzt zuerst: Wie viele von zehn kommen durch?

[[Animation pudurch]]

[[Klick]]

| | Glas | Stoff | Hand | Blei |
| Radio | [[+]] ja | [[+]] ja | [[+]] ja | [[+]] nein |
| Licht | [[+]] ja | [[+]] wenig | [[+]] kaum | [[+]] nein |
| UV | [[+]] kaum | [[+]] kaum | [[+]] nein | [[+]] nein |
| Rönt­gen | [[+]] ja | [[+]] ja | [[+]] Haut ja, Knochen kaum | [[+]] nein |""")

T('Nachrichten mit Strahlung', """**Wenn du ein Video schaust, reist es mit mehreren Strahlen.** Wo fährt welche?

| Weg | Strahlung |
| Satellit zur Schüssel | [[+]] Mikrowellen |
| Glasfaser unter der Straße | [[+]] Infrarot (Laser) |
| WLAN im Zimmer | [[+]] Radiowellen |
| Bildschirm zum Auge | [[+]] Licht |

[[Klick]]

**Recherche:** „Ist Handystrahlung gefährlich?“ Sucht zwei Antworten und bewertet sie.

| Prüffrage | Quelle 1 | Quelle 2 |
| Wer schreibt das? | | |
| Gibt es Messungen? | | |
| Will jemand etwas verkaufen? | | |""")

A('Übung 2', ['pu4-sr-uv-mc', 'pu4-sr-luecke', 'pu4-sr-tab'])

T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Radio, Mikro­wellen | Nachrichten, Kochen |
> | Infra­rot | Wärme, Fern­bedienung |
> | Licht | das Einzige, was wir sehen |
> | UV | Sonnen­brand: Schatten, T-Shirt, Creme |
> | Röntgen, Gamma | Medizin, nur so viel wie nötig |

**Rückblick:** Alle vier Antworten sind Strahlung. „Strahlung“ heißt also noch lange nicht „gefährlich“. Worauf kommt es an? [[+]] Auf die Art, die Stärke und die Dauer.""")

A('Selbsttest', ['pu4-sr-st-mc', 'pu4-sr-st-glas-mc', 'pu4-sr-st-schnell-mc'])

L("""**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3, 5 und 8.

| Ablauf | Minuten |
| Aufstehen | 5 |
| Fernbedienung und Perlen | 30 |
| Strahlen-Familie | 20 |
| Was kommt durch? | 20 |
| Nachrichten und Recherche | 35 |
| Üben | 45 |

**Material:** Fernbedienung, Handy (die vordere Kamera zeigt Infrarot oft besser), UV-Perlen (20 Stück unter 5 Euro), Sonnencreme, T-Shirt, Glasscheibe. Hinter dem Fenster werden die Perlen etwas bunt, weil ein Teil des UV (UV-A) durchkommt. Das ist ein guter Anlass zum Nachdenken: Die Animation zeigt das UV, das Sonnenbrand macht (UV-B).

**Handystrahlung:** Die Internationale Agentur für Krebsforschung stuft Radiowellen seit 2011 als „möglicherweise krebserregend“ ein, das heißt: Ein Zusammenhang ist nicht bewiesen und nicht ganz ausgeschlossen. Große Auswertungen für die Weltgesundheitsorganisation (2024) fanden keinen Zusammenhang mit Hirntumoren.

**Das glauben viele:** „Strahlung ist immer radioaktiv.“ „Die Mikrowelle macht das Essen radioaktiv.“ „Röntgenstrahlen bleiben im Körper.“ „Bei Wolken gibt es kein UV.“

**Sicherheit:** Nie direkt in die Sonne oder in einen Laser schauen.

**Berufe:** Radiologietechnologie, Nachrichtentechnik, Augenoptik.

**Fächer verbinden:** Biologie (Haut), Digitale Grundbildung (Quellen).""")
PF('strahlung', 'Strahlung im Alltag und in der Medizin',
   'Infrarot mit dem Handy sehen, UV-Perlen, die Strahlen-Familie und was durch Hand, Glas und Blei kommt. Etwa 155 Minuten.',
   'Strahlung und Radioaktivität')
PK('strahlung', 'Strahlung im Alltag und in der Medizin', ['pu4-sr-pk-zuord', 'pu4-sr-pk-luecke', 'pu4-sr-pk-tab', 'pu4-sr-pk-index-mc', 'pu4-sr-pk-ofen-mc', 'pu4-sr-pk-wolke-mc'], 'Strahlung und Radioaktivität')

# ===================================================================================================================== 4.11
T('Was glaubst du?', """**100 radioaktive Atome. Nach einer Stunde sind noch 50 übrig. Wie viele sind es nach zwei Stunden?**

| | Meine Vermutung |
| A | 0 |
| B | 25 |
| C | 50 |
| D | 100 |

Begründe deine Wahl in einem Satz.""")

T('Forschen: Würfel zerfallen', """**Jede Gruppe braucht 50 Würfel (oder 50 Münzen).** Alle werfen. Wer eine Sechs zeigt, scheidet aus. Zählt die übrigen.

| Wurf | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| übrig | 50 | | | | | | |

[[Klick]]

Zeichnet die Zahlen in ein Diagramm. Nach wie vielen Würfen ist die Hälfte weg? Vergleicht mit den anderen Gruppen.""")

T('Zufall mit Plan', """**Hier sind 60 Würfel. Kannst du vorhersagen, welcher als Nächster ausscheidet?**

[[Animation puwuerfel]]

[[Klick]]

> Wann **ein** Kern zerfällt, ist **Zufall**.
> Von **sehr vielen** zerfällt in gleicher Zeit immer der gleiche **Anteil**.""")

T('Halbwertszeit', """**Nach einer Halbwertszeit ist die Hälfte der Kerne zerfallen.** Und dann?

| Halbwerts­zeiten | übrig von 800 |
| 0 | 800 |
| 1 | [[+]] 400 |
| 2 | [[+]] 200 |
| 3 | [[+]] 100 |
| 4 | [[+]] 50 |

[[Klick]]

| Stoff | Halbwerts­zeit | Wo? |
| Tech­netium | 6 Stunden | Medizin |
| Radon | 4 Tage | Luft im Keller |
| Kohlen­stoff-14 | 5700 Jahre | Alter von Knochen |
| Pluto­nium | 24 000 Jahre | Atommüll |""")

A('Übung 1', ['pu4-ze-hz-tab', 'pu4-ze-zufall-mc', 'pu4-ze-graph-mc'])

T('Was fliegt heraus?', """**Ein instabiler Kern wird etwas los.** Es gibt drei Arten.

[[Animation pustrahler]]

[[Klick]]

| | Was ist es? | Was hält es auf? |
| α (Alpha) | [[+]] 2 Protonen und 2 Neutronen | [[+]] ein Blatt Papier |
| β (Beta) | [[+]] ein schnelles Elektron | [[+]] ein paar mm Aluminium |
| γ (Gamma) | [[+]] Strahlung wie Licht, aber viel stärker | [[+]] dickes Blei schwächt es |

[[Klick]]

> **Radioaktiv** ist ein Stoff, dessen Kerne von selbst zerfallen und dabei Strahlung aussenden.""")

T('Wie alt ist Ötzi?', """**Solange ein Mensch lebt, nimmt er mit dem Essen Kohlenstoff-14 auf. Danach zerfällt es.** Bei Ötzi war noch etwas mehr als die Hälfte da.

| Anteil übrig | Jahre vergangen |
| alles | 0 |
| die Hälfte | [[+]] 5700 |
| ein Viertel | [[+]] 11 400 |

[[Klick]]

Ötzi hatte noch rund 53 %. Ist er älter oder jünger als 5700 Jahre? [[+]] Jünger: rund 5300 Jahre.""")

A('Übung 2', ['pu4-ze-arten-zuord', 'pu4-ze-luecke', 'pu4-ze-alter-mc'])

T('Das Wichtigste auf einen Blick', """> | | Merke |
> | radio­aktiv | Der Kern zerfällt von selbst. |
> | ein Kern | Zufall |
> | viele Kerne | In der Halbwerts­zeit zerfällt die Hälfte. |
> | α, β, γ | Papier, Aluminium, dickes Blei |

**Rückblick:** B war richtig. Warum nicht 0? [[+]] Es zerfällt immer die Hälfte von dem, was noch da ist.""")

A('Selbsttest', ['pu4-ze-st-mc', 'pu4-ze-st-drei-mc', 'pu4-ze-st-muenze-mc'])

L("""**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 4, 6 und 9.

| Ablauf | Minuten |
| Abstimmen | 5 |
| Würfel | 25 |
| Zufall mit Plan | 10 |
| Halbwertszeit | 15 |
| Drei Arten | 20 |
| Ötzi | 10 |
| Üben | 45 |

**Material je Gruppe:** 50 kleine Würfel. Ersatz: 50 Centmünzen, „Zahl“ scheidet aus, dann ist die Halbwertszeit genau ein Wurf. Auch die ganze Klasse kann spielen: Alle stehen auf und werfen eine Münze, wer Zahl hat, setzt sich.

**Das glauben viele:** „Nach zwei Halbwertszeiten ist alles weg.“ „Alte Kerne zerfallen eher als junge.“ „Was bestrahlt wird, wird radioaktiv.“ Das Würfeln hilft: Der Würfel weiß nicht, wie oft er schon geworfen wurde.

**Hintergrund:** Beim Betazerfall fliegt noch ein zweites, kaum nachweisbares Teilchen mit (Antineutrino), hier weggelassen. Bei 60 Würfeln beträgt die „Halbwertszeit“ rechnerisch 3,8 Würfe. Ötzi: gefunden 1991, gestorben um 3250 vor Christus. Radiokarbonwerte müssen mit Baumringen geeicht werden, daher die gerundeten Zahlen.

**Für Schnelle:** Die Animation [[Lernpfad: Ionisierende Strahlung: Nutzen und Schutz]] führt weiter.

**Fächer verbinden:** Mathematik (Zufall, halbieren), Geschichte (Altersbestimmung), Chemie (Atombau).""")
PF('zerfall', 'Radioaktiver Zerfall',
   'Mit 50 Würfeln die Halbwertszeit entdecken, drei Strahlenarten und das Alter von Ötzi. Etwa 130 Minuten.',
   'Strahlung und Radioaktivität')
PK('zerfall', 'Radioaktiver Zerfall', ['pu4-ze-pk-zuord', 'pu4-ze-pk-luecke', 'pu4-ze-pk-tab', 'pu4-ze-pk-graph-mc', 'pu4-ze-pk-rest-mc', 'pu4-ze-pk-gedaecht-mc'], 'Strahlung und Radioaktivität')

# ===================================================================================================================== 4.12
T('Was glaubst du?', """**Woher bekommen Menschen in Österreich die meiste ionisierende Strahlung?**

| | Meine Vermutung |
| A | aus Atomkraftwerken |
| B | vom Handy |
| C | aus dem Boden und aus der Medizin |
| D | aus dem Mikrowellenherd |

Begründe deine Wahl in einem Satz.""")

T('Woher kommt sie?', """**Im Durchschnitt sind es rund 6 mSv (Millisievert) im Jahr.** Schätzt zuerst die Anteile.

| Quelle | mSv im Jahr |
| Radon, ein Gas aus dem Boden | [[+]] 3 |
| Medizin (Röntgen, CT) | [[+]] 1,7 |
| Weltall, Gestein, Essen | [[+]] 1,3 |
| Atomkraftwerke, Tschernobyl | [[+]] unter 0,1 |

[[Klick]]

> **Ionisierend** heißt: Die Strahlung reißt Elektronen aus Atomen. So kann sie das Erbgut in den Zellen beschädigen.
> Die **Dosis** misst man in **Millisievert** (mSv).

[[Klick]]

Was tun gegen Radon? [[+]] Im Keller lüften, Risse im Boden abdichten. Oberösterreich hat Gebiete mit viel Granit und viel Radon.""")

T('Wo bekommt man mehr ab?', """**Fünf Paare.** Zeigt links oder rechts, bevor jemand tippt.

[[Animation pudosen]]""")

A('Übung 1', ['pu4-is-quelle-ein', 'pu4-is-dosis-tab', 'pu4-is-radon-mc'])

T('Die drei A: Abstand, Aufenthalt, Abschirmung', """**Wie schützt sich jemand, der mit Strahlung arbeitet?** Probier alle drei Möglichkeiten.

[[Animation pugeiger]]

[[Klick]]

| | Regel |
| Abstand | [[+]] doppelt so weit weg: nur ein Viertel |
| Aufenthalt | [[+]] halb so lang: nur die Hälfte |
| Abschirmung | [[+]] Blei oder dicker Beton |""")

T('Papier, Aluminium, Blei', """**Welche Strahlung wird wo aufgehalten?** Nimm die Platten der Reihe nach weg.

[[Animation abschirmung]]

[[Klick]]

α-Strahlen hält schon ein Blatt Papier auf. Warum sind sie trotzdem gefährlich? [[+]] Wenn man den Stoff einatmet oder verschluckt, treffen sie die Zellen direkt. Darum ist Radon ein Problem.""")

T('Nutzen und Risiko', """**Strahlung schadet, und Strahlung heilt.** Entscheidet bei jedem Fall: dafür oder dagegen?

| Fall | Nutzen | Risiko |
| Röntgen nach einem Sturz | [[+]] Man sieht den Bruch. | [[+]] sehr klein |
| CT bei Schnupfen | [[+]] keiner | [[+]] unnötige Dosis |
| Strahlen gegen Krebs | [[+]] töten kranke Zellen | [[+]] treffen auch gesunde |
| Rauch­melder mit Strahler | [[+]] warnt vor Feuer | [[+]] schwer zu ent­sorgen |

[[Klick]]

> Man wägt immer ab: Ist der **Nutzen größer** als das **Risiko**?
> Und dann gilt: so wenig **wie möglich**, so viel **wie nötig**.""")

A('Übung 2', ['pu4-is-schutz-ein', 'pu4-is-abstand-tab', 'pu4-is-risiko-mc'])

T('Das Wichtigste auf einen Blick', """> | | Merke |
> | ioni­sierend | α, β, γ und Röntgen |
> | 6 mSv | im Jahr, Durchschnitt in Österreich |
> | größte Quelle | Radon: lüften! |
> | Schutz | Abstand, Aufenthalt, Abschirmung |
> | Medizin | Nutzen größer als Risiko |

**Rückblick:** C war richtig. Warum zählen Handy und Mikrowellenherd hier nicht? [[+]] Ihre Portionen sind zu schwach, um Elektronen aus Atomen zu reißen.""")

A('Selbsttest', ['pu4-is-st-mc', 'pu4-is-st-schutz-mc', 'pu4-is-st-zelle-mc'])

L("""**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 3, 5, 7 und 9.

| Ablauf | Minuten |
| Abstimmen | 5 |
| Quellen | 15 |
| Dosis-Spiel | 15 |
| Drei A | 20 |
| Papier, Alu, Blei | 15 |
| Nutzen und Risiko | 25 |
| Üben | 45 |

**Kein Versuch mit Strahlern nötig.** Wer einen Geigerzähler hat: Die natürliche Strahlung im Klassenzimmer messen (Nulleffekt), dann an einer Granitplatte. Schulstrahler nur nach den geltenden Vorschriften verwenden.

**Zahlen:** Durchschnitt in Österreich rund 6 mSv im Jahr, davon 4,3 natürlich (Radon rund 3) und 1,7 Medizin (Strahlenschutzbericht des Bundes). Grenzwert für die Bevölkerung durch künstliche Quellen (ohne Medizin): 1 mSv im Jahr, für beruflich Exponierte 20 mSv. Strahlenkrankheit erst ab rund 1000 mSv in kurzer Zeit.

**Radonkarte:** Auf geoland.at und radon.gv.at kann man die eigene Gemeinde nachschauen.

**Das glauben viele:** „Nach dem Röntgen strahlt man selbst.“ „Künstliche Strahlung ist gefährlicher als natürliche.“ Dem Körper ist die Herkunft egal, es zählen Art und Dosis.

**Behutsam sein:** In vielen Familien gibt es Krebskranke. Betonen, dass Bestrahlung vielen Menschen hilft.

**Berufe:** Radiologietechnologie, Strahlenschutz, Medizintechnik.

**Fächer verbinden:** Biologie (Zelle, Erbgut), Geografie (Granit, Radon), Geschichte (Marie Curie, Tschernobyl).""")
PF('schutz', 'Ionisierende Strahlung: Nutzen und Schutz',
   'Woher die Strahlung kommt, was mehr Dosis bringt und wie man sich schützt: Abstand, Aufenthalt, Abschirmung. Etwa 140 Minuten.',
   'Strahlung und Radioaktivität')
PK('schutz', 'Ionisierende Strahlung: Nutzen und Schutz', ['pu4-is-pk-zuord', 'pu4-is-pk-luecke', 'pu4-is-pk-tab', 'pu4-is-pk-flug-mc', 'pu4-is-pk-schuerze-mc', 'pu4-is-pk-lebens-mc'], 'Strahlung und Radioaktivität')
