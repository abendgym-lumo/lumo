"""8. Klasse (bisheriger Lehrplan): Strahlung in der Medizin, Teilchenphysik, Kosmologie, aktuelle Forschung.
Lernpfade medizin, teilchen, standardmodell, urknall, forschung. Dosen wie in der Animation pudosen (Lungenröntgen 0,02 mSv, Bauch-CT 10 mSv, natürlich 4,3 mSv im Jahr).
Hubble-Zahl rund 70 km/s je Megaparsec = 21 km/s je Million Lichtjahre; Weltalter 13,8 Mrd. Jahre (Planck 2018)."""
from physik_pfade_olib import BauO
B = BauO('8', 'Strahlung in der Medizin', 2)
T, A, PF, PK, mc, tab, zu, lue, ein, re = B.T, B.A, B.PF, B.PK, B.mc, B.tab, B.zu, B.lue, B.ein, B.re
BAU = [B]

# ===================================================================================================================== medizin
B.neu('medizin')
T('Hinter der Bleiwand', """**Beim Röntgen geht die Assistentin jedes Mal hinter eine Wand. Du bleibst liegen. Ist das nicht ungerecht?** Was glaubst du?

| | Meine Vermutung |
| A | Für dich ist die Strahlung ungefährlich, für sie nicht. |
| B | Du bekommst eine kleine Dosis und hast einen Nutzen. Sie hätte jeden Tag viele Dosen ohne Nutzen. |
| C | Die Wand schützt das Gerät. |

Begründe in einem Satz.""")
T('Schatten der Knochen', """**Warum sind Knochen am Röntgenbild weiß?** Verstell die Spannung der Röntgenröhre.

[[Animation poroent]]

[[Klick]]

Röntgenstrahlung wird in jedem Stoff geschwächt. Nach einer bestimmten Dicke ist nur mehr die Hälfte da:

| Stoff | halbiert nach rund |
| Muskel, Wasser | 3 cm |
| Knochen | [[+]] 1 cm |
| Blei | [[+]] 0,1 mm |

[[Klick]]

Wie viel kommt durch 9 cm Gewebe?

~ 9 cm = 3 · 3 cm
~ Rest = [[1 | 2]] · [[1 | 2]] · [[1 | 2]] [[+]] = [[1 | 8]] [[+]] ≈ 13 %

[[Klick]]

> Ein **Röntgenbild** ist ein Schattenbild: Wo viel Strahlung ankommt, wird es dunkel. Wo Knochen sie aufhält, bleibt es hell.

| Spannung | Kontrast | Dosis |
| niedrig | [[+]] groß | [[+]] groß, wenig kommt durch |
| hoch | [[+]] kleiner | [[+]] kleiner |""")
T('Scheibe für Scheibe', """**Auf einem Röntgenbild liegen alle Organe übereinander. Wie sieht man ein einzelnes?**

[[Klick]]

Beim **CT** (Computertomografie) dreht sich die Röhre um den Körper. Aus Hunderten Aufnahmen **berechnet** der Computer Schnittbilder.

[[Klick]]

| Untersuchung | Dosis |
| Lungenröntgen | 0,02 mSv |
| Flug nach New York | [[+]] 0,05 mSv |
| natürliche Strahlung in einem Jahr | [[+]] 4,3 mSv |
| CT vom Bauch | [[+]] 10 mSv |

Wie viele Lungenröntgen ergeben so viel Dosis wie ein Bauch-CT?

~ Anzahl = [[10 | 0,02]] [[+]] = 500""")
A('Übung 1', [
 tab('halb', 'Wie viel bleibt übrig?', 'Gewebe halbiert die Strahlung alle 3 cm.', [['Dicke', 'Rest in %'], ['3 cm', '?50'], ['6 cm', '?25'], ['12 cm', '?6,25']], 'Immer wieder halbieren.', '50 %; 25 %; 12,5 % nach 9 cm; 6,25 % nach 12 cm.', gen=[.5, .5, .3]),
 mc('blei', 'Ring am Finger', 'Warum soll man beim Röntgen der Hand den Ring abnehmen?', ['Metall hält die Strahlung fast ganz auf und verdeckt den Knochen dahinter.', 'Der Ring wird radioaktiv.', 'Der Ring schmilzt.', 'Der Ring verstärkt die Strahlung.'], ['Röntgenstrahlung macht Dinge nicht radioaktiv.', 'Dafür ist die Energie viel zu klein.', 'Er schwächt sie.'], 'Was macht Blei mit der Strahlung?', 'Am Bild sähe man nur einen weißen Ring und nichts dahinter.'),
])
T('Strahler im Körper', """**Ein Tumor braucht viel Zucker. Wie kann man ihn damit finden?** Starte die Messung und suche die Herde.

[[Animation popet]]

[[Klick]]

| | PET (Positronen-Emissions-Tomografie) |
| 1 | [[+]] Man spritzt Zucker mit Fluor-18, einem **β⁺-Strahler**. |
| 2 | [[+]] Das Positron trifft sofort ein Elektron, beide **zerstrahlen**. |
| 3 | [[+]] Zwei Gammaquanten fliegen **genau entgegengesetzt** davon. |
| 4 | [[+]] Viele solche Linien kreuzen sich im Tumor. |

[[Klick]]

Fluor-18 hat eine Halbwertszeit von rund 2 Stunden. Wie viel ist nach 6 Stunden noch da?

~ Rest = [[1 | 2]] · [[1 | 2]] · [[1 | 2]] [[+]] = [[1 | 8]]

Warum nimmt man keinen Stoff mit 30 Jahren? [[+]] Er würde noch strahlen, wenn die Untersuchung längst vorbei ist.""")
T('Heilen mit Strahlung', """**Strahlung schädigt Zellen. Wie kann man damit heilen?** Vergleiche die Strahlen.

[[Animation puprot]]

[[Klick]]

| Methode | Besonderheit |
| Bestrahlung aus vielen Richtungen | [[+]] Im Tumor addiert sich die Dosis, daneben bleibt sie klein. |
| Protonen und Ionen | [[+]] geben die meiste Energie am Ende ab, in Österreich in Wiener Neustadt (MedAustron) |
| Strahler im Körper | [[+]] Jod-131 sammelt sich in der Schilddrüse |

[[Klick]]

> Tumorzellen teilen sich oft und reparieren Schäden schlechter als gesunde Zellen. Darum bestrahlt man in **vielen kleinen Portionen**: Gesundes Gewebe kann sich dazwischen erholen.""")
T('Bilder ohne ionisierende Strahlung', """**Babys im Bauch röntgt man nicht. Was macht man stattdessen?**

| Methode | arbeitet mit | gut für |
| Ultraschall | [[+]] Echo von Schallwellen | [[+]] Schwangerschaft, Herz, Organe |
| MRT | [[+]] starkes Magnetfeld und Radiowellen | [[+]] Gehirn, Gelenke, Weichteile |

[[Klick]]

Beim **MRT** richten sich Wasserstoffkerne im Magnetfeld aus. Radiowellen stoßen sie an, und sie senden ein Signal zurück. [[+]] Keine ionisierende Strahlung. Dafür muss alles Eisen draußen bleiben, und es ist laut.""")
A('Übung 2', [
 ein('ion', 'Ionisierend oder nicht?', 'Ordne die Verfahren zu.', ['mit ionisierender Strahlung', 'ohne'], [['Röntgen', 'mit ionisierender Strahlung'], ['CT', 'mit ionisierender Strahlung'], ['MRT', 'ohne'], ['Ultraschall', 'ohne'], ['PET', 'mit ionisierender Strahlung']], 'Magnet und Schall ionisieren nicht.', 'Röntgen, CT und PET: ionisierend. MRT und Ultraschall: nicht.'),
 mc('wahl', 'Was verordnest du?', 'Eine 20-Jährige hat nach einem Skisturz Knieschmerzen. Am Röntgenbild ist kein Bruch. Man vermutet einen Bänderriss. Was ist sinnvoll?', ['ein MRT, es zeigt Bänder gut und braucht keine ionisierende Strahlung', 'ein CT vom ganzen Körper', 'noch fünf Röntgenbilder', 'eine PET mit Zucker'], ['Viel Dosis und für Bänder nicht ideal.', 'Bänder sieht man am Röntgenbild kaum.', 'Die zeigt Stoffwechsel, nicht Bänder.'], 'Was zeigt Weichteile?', 'MRT zeigt Wasser und damit Weichteile sehr gut.'),
])
T('Abwägen', """**„Ich will ein Ganzkörper-CT, zur Sicherheit, obwohl mir nichts fehlt.“** Was würdest du antworten?

| | Zum Abwägen |
| Nutzen | [[+]] Vielleicht findet man früh etwas. |
| Risiko | [[+]] 10 mSv oder mehr; Zufallsbefunde, die harmlos sind, aber Angst und Eingriffe auslösen. |
| Regel | [[+]] Jede Anwendung braucht einen Nutzen, der größer ist als das Risiko. Und die Dosis soll so klein wie möglich sein. |

[[Klick]]

Schreib eine kurze Antwort, die den Wunsch ernst nimmt und trotzdem ehrlich ist.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Röntgenbild | Schattenbild, Knochen schwächen mehr |
> | CT | viele Aufnahmen, Computer rechnet Schnitte, höhere Dosis |
> | PET | β⁺-Strahler im Körper, zwei Gammaquanten entgegengesetzt |
> | Strahlentherapie | Dosis im Tumor groß, daneben klein |
> | MRT, Ultraschall | ohne ionisierende Strahlung |
> | Regel | Nutzen größer als Risiko, Dosis so klein wie möglich |

**Rückblick:** B ist richtig. Bei 20 Aufnahmen am Tag kämen für die Assistentin im Jahr Tausende kleine Dosen zusammen.""")
A('Selbsttest', [
 zu('st', 'Verfahren', 'Ordne zu.', [['Röntgen', 'Schatten der Knochen'], ['PET', 'zeigt, wo viel Zucker verbraucht wird'], ['MRT', 'Magnetfeld und Radiowellen'], ['Ultraschall', 'Echo']], 'Womit arbeitet das Verfahren?', 'Röntgen: Schatten. PET: Stoffwechsel. MRT: Magnet. Ultraschall: Echo.'),
 mc('st', 'Nachher strahlen?', 'Nach einem Lungenröntgen fragt ein Patient, ob er jetzt strahlt und Abstand von Kindern halten soll. Was ist richtig?', ['Nein, nach dem Ausschalten ist die Strahlung weg, er ist nicht radioaktiv.', 'Ja, eine Woche lang.', 'Ja, aber nur nachts.', 'Nur, wenn er einen Ring trug.'], ['Das wäre nur bei Strahlern im Körper ein Thema, zum Beispiel nach einer PET für einige Stunden.', 'Röntgenstrahlung kennt keine Tageszeit.', 'Auch der Ring wird nicht radioaktiv.'], 'Ist der Raum nach dem Ausschalten der Lampe noch hell?', 'Röntgenstrahlung ist wie Licht: Sie macht Dinge nicht radioaktiv. Nach einer PET trägt man für einige Stunden wirklich einen Strahler in sich.'),
])
PF('Strahlung in der Medizin', 'Röntgen, CT, PET und Strahlentherapie verstehen, mit MRT und Ultraschall vergleichen, Nutzen und Risiko abwägen.')
PK([
 tab('pk-tc', 'Technetium', 'Technetium-99m hat eine Halbwertszeit von 6 Stunden. Am Morgen sind es 800 MBq.', [['nach', 'noch da in MBq'], ['6 h', '?400'], ['12 h', '?200'], ['24 h', '?50']], 'Alle 6 Stunden halbieren.', '400, 200, 100 (18 h), 50 MBq.'),
 mc('pk-kontrast', 'Der weiße Brei', 'Vor dem Röntgen des Magens trinkt man einen Brei mit Barium. Wozu?', ['Barium schwächt Röntgenstrahlung stark, so wird der Magen sichtbar.', 'Er schmeckt gut.', 'Er schützt vor Strahlung im ganzen Körper.', 'Er macht den Magen radioaktiv.'], ['Meistens nicht.', 'Nur der Schatten des Magens wird dichter.', 'Barium ist hier kein Strahler.'], 'Muskel und Magen schwächen fast gleich.', 'Ohne Kontrastmittel sieht man zwischen Magen und Umgebung kaum einen Unterschied.'),
 tab('pk-dosis', 'Dosis vergleichen', 'Ein Lungenröntgen hat 0,02 mSv.', [['', 'so viele Lungenröntgen'], ['Flug nach New York, 0,05 mSv', '?2,5'], ['ein Jahr natürliche Strahlung, 4,3 mSv', '?215'], ['Bauch-CT, 10 mSv', '?500']], 'Durch 0,02 heißt mal 50.', '0,05 · 50 = 2,5; 4,3 · 50 = 215; 10 · 50 = 500.'),
 lue('pk-pet', 'PET der Reihe nach', 'Der Tumor nimmt viel {{Zucker|Eisen|Luft}} auf. Das Fluor-18 sendet ein {{Positron|Proton|Neutron}} aus. Es trifft ein {{Elektron|Neutrino|Proton}}, und beide werden zu zwei {{Gammaquanten|Alphateilchen|Radiowellen}}, die {{entgegengesetzt|parallel|im Kreis}} fliegen.', 'Materie und Antimaterie.', 'Zucker, Positron, Elektron, Gammaquanten, entgegengesetzt.'),
 mc('pk-mrt', 'Schlüssel vor der Tür', 'Warum muss man vor dem MRT Schlüssel und Uhr ablegen?', ['Das Magnetfeld ist so stark, dass Eisen wie ein Geschoß hineingezogen wird.', 'Metall wird radioaktiv.', 'Das Gerät stiehlt Uhren.', 'Schlüssel stören den Schall.'], ['MRT arbeitet ohne Radioaktivität.', 'Sie würde stehen bleiben.', 'Es geht um das Magnetfeld.'], 'Es hat bis zu 3 Tesla.', '3 Tesla sind rund 60 000-mal so stark wie das Magnetfeld der Erde.'),
 mc('pk-portion', 'Warum 30-mal?', 'Eine Strahlentherapie wird oft auf 30 Tage verteilt statt auf einmal gegeben. Warum?', ['Gesunde Zellen reparieren Schäden zwischen den Terminen besser als Tumorzellen.', 'Damit das Gerät abkühlt.', 'Weil die Strahlung sonst ausgeht.', 'Weil Tumore nur tagsüber wachsen.'], ['Das Gerät behandelt dazwischen viele andere.', 'Sie wird jedes Mal neu erzeugt.', 'Sie wachsen Tag und Nacht.'], 'Was unterscheidet gesunde Zellen vom Tumor?', 'So trifft die Therapie den Tumor stärker als das gesunde Gewebe.'),
])

# ===================================================================================================================== teilchen
B.neu('teilchen', 'Teilchenphysik und Kosmologie')
T('Was ist wirklich unteilbar?', """**Atom heißt „unteilbar“. Dann fand man den Kern, dann Protonen und Neutronen. Geht es noch weiter?** Was glaubst du?

| | Meine Vermutung |
| A | Protonen sind die kleinsten Teilchen. |
| B | Protonen bestehen aus noch kleineren Teilchen. |
| C | Man kann immer weiter teilen, ohne Ende. |

Begründe in einem Satz.""")
T('Bau ein Proton', """**Aus zwei Sorten Quarks besteht alles, was du angreifen kannst.** Setz drei zusammen.

[[Animation poquark]]

[[Klick]]

| Quark | Ladung |
| up (u) | +[[2 | 3]] |
| down (d) | −[[1 | 3]] |

[[Klick]]

Welche drei ergeben die Ladung +1?

~ u + u + d = [[2 | 3]] + [[2 | 3]] − [[1 | 3]] [[+]] = 1

Und die Ladung 0?

~ u + d + d = [[2 | 3]] − [[1 | 3]] − [[1 | 3]] [[+]] = 0

[[Klick]]

> **Proton** = uud, **Neutron** = udd. Mit dem **Elektron** dazu hat man alle Bausteine der Atome.""")
T('Warum sieht man nie ein einzelnes Quark?', """**Zieht man zwei Magnete auseinander, wird die Kraft kleiner. Bei Quarks ist es anders.**

[[Klick]]

Die **starke Kraft** hält sie zusammen wie ein Gummiband: Sie lässt beim Ziehen nicht nach.

[[Klick]]

Zieht man stärker, steckt irgendwann sehr viel Energie im „Band“. [[+]] Dann entstehen daraus neue Quarks (E = m · c²). Am Ende hat man wieder nur Paare und Dreiergruppen.

[[Klick]]

Überraschend: Die drei Quarks haben zusammen nur rund 1 % der Masse des Protons. Woher kommt der Rest? [[+]] Aus der Bewegungs- und Bindungsenergie im Inneren. Deine Masse ist also fast nur Energie!""")
A('Übung 1', [
 tab('ladung', 'Ladungen zusammenzählen', 'u hat +2/3, d hat −1/3. Welche Ladung ergibt sich?', [['Teilchen', 'Ladung'], ['uud (Proton)', '?1'], ['udd (Neutron)', '?0'], ['uuu', '?2'], ['ddd', '?-1']], 'Dreimal 2/3 ist 2.', '4/3 − 1/3 = 1; 2/3 − 2/3 = 0; 6/3 = 2; −3/3 = −1.', gen=[.01, .01, .01, .01]),
 mc('beta', 'Was passiert beim Betazerfall?', 'Beim β⁻-Zerfall wird ein Neutron zu einem Proton. Was geschieht mit den Quarks?', ['Ein d-Quark wird zu einem u-Quark.', 'Ein u-Quark wird zu einem d-Quark.', 'Ein Quark verschwindet.', 'Alle drei Quarks fliegen heraus.'], ['Das wäre ein Proton, das zum Neutron wird (β⁺).', 'Es bleiben immer drei.', 'Einzelne Quarks gibt es nicht.'], 'udd wird zu uud.', 'Dabei entstehen ein Elektron und ein Antineutrino. Die Ladung stimmt: 0 = +1 − 1.'),
])
T('Jedes Teilchen hat ein Spiegelbild', """**Antimaterie klingt nach Film. In der Klinik verwendet man sie jeden Tag.**

| Teilchen | Antiteilchen |
| Elektron, −1 | [[+]] Positron, +1 |
| Proton, +1 | [[+]] Antiproton, −1 |

[[Klick]]

Treffen sich Teilchen und Antiteilchen, **zerstrahlen** sie: Ihre ganze Masse wird Energie.

[[Klick]]

1 g Antimaterie und 1 g Materie:

~ m = 0,002 kg
~ c = 3 · 10⁸ m/s
~ E = m · c² [[+]] = 0,002 · 9 · 10¹⁶ J [[+]] = 1,8 · 10¹⁴ J

[[Klick]]

> ~ E = m · c²
> | Zeichen | Bedeutung | Einheit |
> | E | Energie | [E] = 1 J |
> | m | Masse | [m] = 1 kg |
> | c | Lichtgeschwindigkeit | [c] = 1 m/s |
> **In Worten:** In jeder Masse steckt Energie. Schon wenig Masse entspricht sehr viel Energie, weil c² so groß ist.

Das entspricht rund 50 Millionen kWh. Gefährlich? [[+]] Alle Antimaterie, die das CERN je erzeugt hat, wiegt zusammen nur Milliardstel Gramm.""")
T('Das größte Mikroskop der Welt', """**Um Kleines zu sehen, braucht man Großes.** Warum baut man einen Ring mit 27 km?

[[Animation puring]]

[[Klick]]

| | Im Beschleuniger |
| 1 | [[+]] Magnete halten Protonen im Kreis, elektrische Felder beschleunigen sie. |
| 2 | [[+]] Zwei Strahlen stoßen fast mit Lichtgeschwindigkeit zusammen. |
| 3 | [[+]] Aus der Energie entstehen neue Teilchen. |
| 4 | [[+]] Detektoren, groß wie Häuser, messen die Spuren. |

[[Klick]]

Warum ein so großer Ring? [[+]] Je größer der Ring, desto sanfter die Kurve. Mehr Energie heißt außerdem kleinere Wellenlänge, und damit sieht man feinere Strukturen.""")
A('Übung 2', [
 zu('wer', 'Was ist was?', 'Ordne zu.', [['Proton', 'uud'], ['Neutron', 'udd'], ['Positron', 'Antiteilchen des Elektrons'], ['Neutrino', 'fast ohne Masse, durchdringt die Erde']], 'Drei Quarks oder einzelnes Teilchen?', 'uud, udd, Anti-Elektron, Neutrino.'),
 tab('neutrino', 'Geisterteilchen', 'Durch deinen Daumennagel (1 cm²) fliegen in jeder Sekunde rund 60 Milliarden Neutrinos von der Sonne.', [['Zeit', 'Milliarden Neutrinos'], ['10 s', '?600'], ['1 min', '?3600']], 'Mal 10, mal 60.', '60 · 10 = 600 Milliarden; 60 · 60 = 3600 Milliarden. Fast alle fliegen spurlos hindurch.'),
])
T('Was bringt das?', """**Österreich zahlt jedes Jahr Millionen Euro an das CERN. 2009 wollte der Wissenschaftsminister aussteigen, nach Protesten blieb Österreich doch dabei.** War das richtig?

| dafür | dagegen |
| [[+]] Wissen, woraus die Welt besteht | [[+]] kein direkter Nutzen im Alltag |
| [[+]] das World Wide Web wurde 1989 am CERN erfunden | [[+]] Geld fehlt anderswo, etwa in der Medizin |
| [[+]] Beschleuniger und Detektoren für die Krebstherapie | [[+]] hoher Stromverbrauch |
| [[+]] Ausbildung junger Forscherinnen und Forscher | |

[[Klick]]

Schreib als Abgeordnete oder Abgeordneter ein Statement von vier Sätzen. Verwende mindestens ein Gegenargument und entkräfte es.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Quarks | u (+2/3) und d (−1/3) |
> | Proton, Neutron | uud, udd |
> | starke Kraft | hält Quarks zusammen, lässt beim Ziehen nicht nach |
> | Antiteilchen | gleiche Masse, entgegengesetzte Ladung |
> | Zerstrahlung | E = m · c²: aus wenig Masse wird sehr viel Energie |
> | Beschleuniger | Energie wird zu neuen Teilchen |

**Rückblick:** Nach heutigem Wissen ist B richtig. Ob Quarks selbst aus etwas bestehen? [[+]] Man hat bisher nichts gefunden. Ausschließen kann man es nicht.""")
A('Selbsttest', [
 lue('st', 'Bausteine', 'Alles, was wir angreifen können, besteht aus {{u- und d-Quarks|Neutrinos|Positronen}} und {{Elektronen|Antiprotonen|Photonen}}. Ein Proton enthält {{drei|zwei|sechs}} Quarks. Ein einzelnes Quark {{gibt es nie frei|kann man kaufen|ist ein Atom}}.', 'Proton, Neutron, Elektron.', 'u und d, Elektronen, drei, nie frei.'),
 mc('st', 'Anti-Wasserstoff', 'Woraus besteht ein Atom Anti-Wasserstoff?', ['Antiproton und Positron', 'Proton und Positron', 'Antiproton und Elektron', 'zwei Neutronen'], ['Beide positiv, sie würden sich abstoßen.', 'Beide negativ.', 'Das wäre kein Atom.'], 'Alles wird durch das Antiteilchen ersetzt.', 'Am CERN hat man wirklich Anti-Wasserstoff hergestellt und gezeigt, dass er nach unten fällt (2023).'),
])
PF('Quarks, Antimaterie und das CERN', 'Protonen aus Quarks bauen, Antimaterie verstehen, den größten Beschleuniger der Welt besuchen und fragen, was das bringt.')
PK([
 ein('pk-bau', 'Elementar oder zusammengesetzt?', 'Was ist nach heutigem Wissen unteilbar?', ['elementar', 'aus Quarks'], [['Elektron', 'elementar'], ['Proton', 'aus Quarks'], ['Quark', 'elementar'], ['Neutron', 'aus Quarks'], ['Neutrino', 'elementar'], ['Atomkern', 'aus Quarks']], 'Besteht es aus Quarks?', 'Elektron, Quark, Neutrino: elementar. Proton, Neutron, Kern: aus Quarks.'),
 tab('pk-zaehl', 'Quarks zählen', 'Wie viele u- und d-Quarks stecken im Kern?', [['Kern', 'u-Quarks', 'd-Quarks'], ['Wasserstoff (1 p)', '?2', '?1'], ['Helium-4 (2 p, 2 n)', '?6', '?6'], ['Lithium-7 (3 p, 4 n)', '?10', '?11']], 'p = uud, n = udd.', '1 p: 2 u, 1 d. 2 p + 2 n: 4 + 2 = 6 u, 2 + 4 = 6 d. 3 p + 4 n: 6 + 4 = 10 u, 3 + 8 = 11 d.', gen=[.01] * 6),
 mc('pk-rund', 'Immer schneller?', 'Ein Proton im LHC hat schon 99,999 % der Lichtgeschwindigkeit. Man führt ihm noch viel Energie zu. Was passiert?', ['Es wird kaum schneller, aber seine Energie wächst weiter.', 'Es wird doppelt so schnell.', 'Es wird langsamer.', 'Es nimmt keine Energie mehr auf.'], ['c ist die Grenze.', 'Zugeführte Energie bremst nicht.', 'Doch, sonst könnte man keine schweren Teilchen erzeugen.'], 'Denk an Einstein.', 'Nahe an c steckt neue Energie kaum mehr im Tempo. Darum spricht man von Energie, nicht von Geschwindigkeit.'),
 mc('pk-spur', 'Spur im Magnetfeld', 'Im Detektor krümmt sich die Spur eines Elektrons im Magnetfeld nach links. Was macht ein Positron mit gleicher Geschwindigkeit?', ['Es krümmt sich gleich stark nach rechts.', 'Es krümmt sich nach links.', 'Es fliegt geradeaus.', 'Es bleibt stehen.'], ['Die Ladung ist entgegengesetzt.', 'Nur neutrale Teilchen fliegen gerade.', 'Das Feld ändert nur die Richtung.'], 'Lorentzkraft und Ladung.', 'So hat Carl Anderson 1932 das Positron entdeckt.'),
 mc('pk-welt', 'Angst vor dem Schwarzen Loch', 'Vor dem Start des LHC fürchteten manche, er könnte ein Schwarzes Loch erzeugen, das die Erde verschluckt. Was ist ein gutes Argument dagegen?', ['Kosmische Strahlung trifft die Erde seit Milliarden Jahren mit noch höheren Energien, und nichts ist passiert.', 'Die Forscher haben versprochen aufzupassen.', 'Schwarze Löcher gibt es nicht.', 'Der LHC ist dafür zu teuer.'], ['Ein Versprechen ist kein Beweis.', 'Doch, man hat sogar Bilder davon.', 'Der Preis sagt nichts über die Gefahr.'], 'Gibt es den Versuch schon in der Natur?', 'Die Natur macht das Experiment dauernd, in der oberen Atmosphäre.'),
 zu('pk-groesse', 'Von groß nach klein', 'Ordne die Größen zu.', [['Atom', '10⁻¹⁰ m'], ['Atomkern', '10⁻¹⁴ m'], ['Proton', '10⁻¹⁵ m'], ['Quark', 'kleiner als 10⁻¹⁸ m']], 'Immer kleiner.', 'Atom 10⁻¹⁰, Kern 10⁻¹⁴, Proton 10⁻¹⁵, Quark unter 10⁻¹⁸ m.'),
])

# ===================================================================================================================== standardmodell
B.neu('standardmodell', 'Teilchenphysik und Kosmologie')
T('Der Baukasten der Welt', """**Die Chemie hat über hundert Elemente. Wie viele Arten von Bausteinen kennt die Teilchenphysik?** Schätz!

| | Meine Schätzung |
| A | drei |
| B | zwölf, dazu einige Kraftteilchen |
| C | mehrere Hundert |

[[Klick]]

[[Bild po-standard]]""")
T('Drei Familien', """**Was ist das Muster in der Tabelle?**

[[Klick]]

| Familie | 1. | 2. | 3. |
| Quark, +2/3 | up | charm | top |
| Quark, −1/3 | down | strange | bottom |
| Lepton, −1 | Elektron | Myon | Tau |
| Neutrino, 0 | [[+]] ν (e) | [[+]] ν (μ) | [[+]] ν (τ) |

[[Klick]]

Woraus besteht die normale Materie? [[+]] Nur aus der ersten Familie: u, d und Elektron.

Und die anderen? [[+]] Sie sind schwerer und zerfallen in Sekundenbruchteilen. Myonen entstehen zum Beispiel, wenn kosmische Strahlung auf die Atmosphäre trifft. Rund eines fliegt jede Sekunde durch deine Hand.

[[Klick]]

> **Leptonen** („leichte“) spüren die starke Kraft nicht. **Quarks** spüren alle Kräfte.""")
T('Kräfte durch Austausch', """**Zwei Kinder auf Skateboards werfen einander einen schweren Ball zu. Was passiert?** [[+]] Sie rollen auseinander. Der Ball überträgt eine Kraft.

[[Klick]]

In der Teilchenphysik übertragen **Austauschteilchen** die Kräfte:

| Kraft | Teilchen | Beispiel |
| stark | Gluon | [[+]] hält Quarks und Kerne zusammen |
| elektromagnetisch | Photon | [[+]] Atome, Licht, Chemie |
| schwach | W und Z | [[+]] Betazerfall, Fusion in der Sonne |
| Gravitation | (Graviton, nie gefunden) | [[+]] Planeten, Galaxien |

[[Klick]]

Der Ballvergleich erklärt Abstoßung. Was erklärt er schlecht? [[+]] Die Anziehung. Jedes Bild hat Grenzen.""")
A('Übung 1', [
 zu('kraft', 'Welche Kraft ist zuständig?', 'Ordne zu.', [['Kühlschrankmagnet', 'elektromagnetisch'], ['Kern zerfällt unter Aussendung eines Elektrons', 'schwach'], ['Protonen halten im Kern zusammen', 'stark'], ['Mond bleibt auf der Bahn', 'Gravitation']], 'Vier Kräfte, vier Beispiele.', 'Magnet: elektromagnetisch. Betazerfall: schwach. Kern: stark. Mond: Gravitation.'),
 ein('art', 'Quark, Lepton oder Kraftteilchen?', 'Ordne zu.', ['Quark', 'Lepton', 'Kraftteilchen'], [['top', 'Quark'], ['Myon', 'Lepton'], ['Photon', 'Kraftteilchen'], ['Neutrino', 'Lepton'], ['strange', 'Quark'], ['Gluon', 'Kraftteilchen']], 'Schau in die Tabelle.', 'Top, strange: Quarks. Myon, Neutrino: Leptonen. Photon, Gluon: Kraftteilchen.'),
])
T('Energie wird zu Masse', """**Zwei Elektronen stoßen zusammen, heraus kommt etwas 200-mal so Schweres. Wie geht das?** Erhöhe die Energie.

[[Animation pocrash]]

[[Klick]]

| Energie | kann entstehen |
| 0,3 GeV | [[+]] Myon und Antimyon |
| 92 GeV | [[+]] Z-Teilchen |
| 250 GeV | [[+]] Higgs-Teilchen (zusammen mit einem Z) |
| 350 GeV | [[+]] top und Antitop |

[[Klick]]

> Aus Bewegungsenergie kann Masse werden: E = m · c². **In Worten:** Je schwerer ein Teilchen, desto mehr Energie braucht man dafür. Darum gibt man die Masse von Teilchen in **GeV** an. Ein Proton hat rund 1 GeV.

[[Klick]]

Warum entsteht nie ein einzelnes Myon, sondern immer ein Paar? [[+]] Die Ladung muss erhalten bleiben. Vorher war sie −1 + 1 = 0.""")
T('Das Higgs-Teilchen', """**1964 vorhergesagt, 2012 gefunden. Warum war es so wichtig?**

[[Klick]]

Das **Higgs-Feld** erfüllt den ganzen Raum. Teilchen, die es spüren, haben Masse. [[+]] Wie jemand, der durch tiefen Schnee geht: Wer stark einsinkt, ist träge. Das Photon spürt es nicht und hat keine Masse.

[[Klick]]

| Jahr | Was geschah? |
| 1964 | Peter Higgs, François Englert und andere sagen es voraus. |
| 2012 | [[+]] Am LHC wird ein Teilchen mit 125 GeV entdeckt. |
| 2013 | [[+]] Nobelpreis für Higgs und Englert |

Wie lange lebt es? [[+]] Rund 10⁻²² Sekunden. Man sieht nur, was von ihm übrig bleibt, und erkennt es an der Summe der Energien.""")
A('Übung 2', [
 tab('masse', 'Reicht die Energie?', 'Für ein Paar braucht man die doppelte Masse.', [['Teilchen', 'Masse in GeV', 'nötig für ein Paar in GeV'], ['Proton', '1', '?2'], ['W', '80', '?160'], ['top', '173', '?346']], 'Teilchen und Antiteilchen.', '2 GeV, 160 GeV, 346 GeV.'),
 mc('erhalt', 'Was ist verboten?', 'Welche Reaktion kann es nicht geben?', ['Elektron + Positron → Elektron + Photon', 'Elektron + Positron → zwei Photonen', 'Elektron + Positron → Myon + Antimyon', 'Elektron + Positron → Quark + Antiquark'], ['Ladung 0 auf beiden Seiten, möglich.', '−1 + 1 = 0, möglich.', 'Ladung bleibt 0, möglich.'], 'Zähl die Ladungen.', 'Vorher 0, nachher −1: Die Ladung bleibt nicht erhalten.'),
])
T('Was das Modell nicht kann', """**Das Standardmodell hat jeden Test bestanden. Trotzdem ist es nicht fertig.**

| offene Frage | Stand |
| Gravitation | [[+]] kommt im Modell gar nicht vor |
| dunkle Materie | [[+]] kein bekanntes Teilchen passt |
| Warum gibt es mehr Materie als Antimaterie? | [[+]] bisher nicht erklärt |
| Masse der Neutrinos | [[+]] im ursprünglichen Modell null, gemessen nicht null |
| Warum genau drei Familien? | [[+]] unbekannt |

[[Klick]]

**Zum Diskutieren:** Ist eine Theorie, die nicht alles erklärt, falsch? Vergleiche mit Newtons Gesetzen.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Bausteine | 6 Quarks, 6 Leptonen, in 3 Familien |
> | normale Materie | nur u, d, Elektron |
> | Kräfte | stark (Gluon), elektromagnetisch (Photon), schwach (W, Z) |
> | Higgs | gibt Teilchen Masse, entdeckt 2012 |
> | E = m · c² | aus Energie entstehen Paare von Teilchen |
> | offen | Gravitation, dunkle Materie, Antimaterie |

**Rückblick:** B ist richtig, dazu kommen zu jedem Baustein das Antiteilchen und das Higgs.""")
A('Selbsttest', [
 lue('st', 'Standardmodell', 'Es gibt {{sechs|drei|hundert}} Quarks und sechs {{Leptonen|Protonen|Gluonen}}. Licht besteht aus {{Photonen|Myonen|Gluonen}}. Das 2012 entdeckte {{Higgs-Teilchen|Graviton|Positron}} gehört zum Feld, das anderen Teilchen ihre {{Masse|Ladung|Farbe}} gibt.', 'Baukasten.', 'Sechs, Leptonen, Photonen, Higgs, Masse.'),
 mc('st', 'Aus zwei mach viel', 'Im großen Beschleuniger in Genf stoßen zwei Protonen zusammen, jedes hat rund 1 GeV Masse. Dabei entsteht manchmal ein Higgs-Teilchen mit 125 GeV. Woher kommt diese Masse?', ['Aus der Bewegungsenergie der Protonen.', 'Das Higgs-Teilchen war in einem Proton versteckt.', 'Aus der Luft im Rohr.', 'Masse kann aus nichts entstehen.'], ['Dann wäre das Proton viel schwerer als 1 GeV.', 'Im Rohr ist fast völliges Vakuum.', 'Die Energie muss immer irgendwoher kommen.'], 'E = m · c²', 'Die Protonen sind fast so schnell wie Licht. Ihre Bewegungsenergie ist tausende Male größer als 1 GeV, ein Teil davon wird zur Masse neuer Teilchen.'),
])
PF('Das Standardmodell der Teilchenphysik', 'Zwölf Bausteine in drei Familien, Kräfte durch Austausch, Higgs, und was noch niemand erklären kann.')
PK([
 tab('pk-ladung', 'Ladung prüfen', 'Welche Ladung fehlt, damit die Bilanz stimmt?', [['vorher', 'nachher', 'Ladung von X'], ['Neutron (0)', 'Proton (+1) + X + Antineutrino (0)', '?-1'], ['Myon (−1)', 'X + zwei Neutrinos (0)', '?-1'], ['Photon (0)', 'Elektron (−1) + X', '?1']], 'Summe vorher = Summe nachher.', '−1 (Elektron); −1 (Elektron); +1 (Positron).', gen=[.01, .01, .01]),
 mc('pk-alltag', 'Nicht alltäglich', 'Warum finden wir in der Natur kaum Teilchen der zweiten und dritten Familie?', ['Sie sind schwerer und zerfallen schnell in leichtere.', 'Sie sind unsichtbar klein.', 'Sie kommen nur am CERN vor.', 'Sie sind verboten.'], ['Das sind die der ersten Familie auch.', 'Myonen regnen dauernd vom Himmel.', 'Die Natur erlaubt sie, nur nicht lange.'], 'Ein Stein rollt den Berg hinunter.', 'Schwere Teilchen gehen von selbst in leichtere über, wenn die Erhaltungssätze es erlauben.'),
 zu('pk-hist', 'Wann entdeckt?', 'Ordne zu.', [['1897', 'Elektron'], ['1932', 'Neutron und Positron'], ['1995', 'top-Quark'], ['2012', 'Higgs-Teilchen']], 'Je schwerer, desto später.', 'Für schwerere Teilchen braucht man mehr Energie und größere Maschinen.'),
 mc('pk-schnee', 'Das Schneefeld', 'Das Higgs-Feld wird oft mit Schnee verglichen. Wo hinkt der Vergleich?', ['Schnee bremst jede Bewegung, das Higgs-Feld bremst gleichförmige Bewegung nicht.', 'Das Higgs-Feld ist kalt.', 'Schnee ist weiß.', 'Der Vergleich ist perfekt.'], ['Ein Feld hat keine Temperatur wie Schnee.', 'Die Farbe ist für den Vergleich unwichtig.', 'Kein Bild ist perfekt.'], 'Was macht ein Körper ohne Kraft?', 'Nach Newton bewegt sich ein Körper ohne Kraft gleichförmig weiter. Masse heißt Trägheit, nicht Reibung.'),
 tab('pk-gev', 'Wie schwer ist das?', 'Ein Proton hat rund 1 GeV.', [['Teilchen', 'Masse in GeV', 'so viele Protonen'], ['Higgs', '125', '?125'], ['Goldkern (197 Nukleonen)', '?197', '197']], '1 Proton, 1 GeV.', 'Das Higgs ist so schwer wie ein mittelgroßer Atomkern, aber ein einzelnes Teilchen.', gen=[1, 3]),
 mc('pk-funde', 'Fünf Sigma', 'Physikerinnen sprechen erst von einer „Entdeckung“, wenn die Wahrscheinlichkeit für einen Zufall unter 1 zu 3 Millionen liegt. Warum so streng?', ['Bei Milliarden Messungen kommen auffällige Zufälle vor, man will keinen Fehlalarm.', 'Weil sie ungern etwas entdecken.', 'Weil Computer so langsam sind.', 'Das ist gesetzlich vorgeschrieben.'], ['Entdeckungen sind der Lohn der Arbeit.', 'Die Rechner sind sehr schnell.', 'Es ist eine Vereinbarung in der Forschung.'], 'Wer oft würfelt, würfelt auch einmal fünf Sechser.', 'Mehrmals sind auffällige Signale mit mehr Daten wieder verschwunden.'),
])

# ===================================================================================================================== urknall
B.neu('urknall', 'Teilchenphysik und Kosmologie')
T('Wo war der Urknall?', """**„Der Urknall war eine Explosion irgendwo im leeren Weltall.“ Stimmt das?** Was glaubst du?

| | Meine Vermutung |
| A | Ja, und man kann den Ort noch finden. |
| B | Nein, der Raum selbst hat sich ausgedehnt. Es war überall. |
| C | Ja, aber der Ort ist von uns zu weit weg. |

Begründe in einem Satz.""")
T('Der Teig geht auf', """**Jede Rosine sieht alle anderen davonlaufen. Welche ist die Mitte?**

[[Animation hefeteig]]

[[Klick]]

| Frage | Beobachtung |
| Welche Rosine entfernt sich schneller? | [[+]] die weiter entfernte |
| Bewegen sich die Rosinen durch den Teig? | [[+]] nein, der Teig dehnt sich |
| Gibt es eine Mitte? | [[+]] Jede Rosine sieht dasselbe. |

Wo hinkt der Vergleich? [[+]] Der Teig hat einen Rand und dehnt sich in die Küche aus. Das Weltall dehnt sich nicht in etwas hinein.""")
T('Messstation: Galaxien', """**Woran erkennt man, wie schnell eine Galaxie davonläuft?** Wähle Galaxien und trage sie ins Diagramm ein.

[[Animation pohubble]]

[[Klick]]

| Entfernung | Fluchtgeschwindigkeit |
| 100 Mio. Lichtjahre | 2100 km/s |
| 200 Mio. Lichtjahre | [[+]] 4200 km/s |
| 1000 Mio. Lichtjahre | [[+]] 21 000 km/s |

[[Klick]]

> **Hubble-Lemaître-Gesetz:**
> ~ v = H · d
> | Zeichen | Bedeutung | Einheit |
> | v | Fluchtgeschwindigkeit | [v] = 1 km/s |
> | H | Hubble-Zahl, rund 21 | km/s je Mio. Lichtjahre |
> | d | Entfernung | [d] = 1 Mio. Lichtjahre |
> **In Worten:** Je weiter eine Galaxie entfernt ist, desto schneller entfernt sie sich. Doppelte Entfernung, doppelte Geschwindigkeit.

[[Klick]]

Die Linien im Licht ferner Galaxien sind nach Rot verschoben: Das Licht wurde unterwegs **mit dem Raum gedehnt**.""")
A('Übung 1', [
 tab('hub', 'Wie schnell, wie weit?', 'v = H · d mit H = 20 km/s je Million Lichtjahre, gerundet.', [['Entfernung in Mio. Lichtjahren', 'v in km/s'], ['50', '?1000'], ['300', '?6000'], ['?700', '14 000']], 'Mal 20 oder durch 20.', '50 · 20 = 1000; 300 · 20 = 6000; 14 000 : 20 = 700.'),
 mc('mitte', 'Wir in der Mitte?', 'Alle fernen Galaxien entfernen sich von uns. Sind wir also in der Mitte des Weltalls?', ['Nein, von jeder Galaxie aus sieht es genauso aus.', 'Ja, das ist der Beweis.', 'Ja, aber nur ungefähr.', 'Nein, denn wir bewegen uns selbst am schnellsten.'], ['Denk an die Rosinen.', 'Es gibt keine Mitte.', 'Dafür gibt es keinen Hinweis.'], 'Setz dich auf eine andere Rosine.', 'Dehnt sich der Raum überall gleich, sieht jeder Beobachter dasselbe.'),
])
T('Den Film zurückspulen', """**Wenn heute alles auseinanderläuft, war früher alles näher beisammen. Wann war der Anfang?**

[[Klick]]

Eine Galaxie ist 1 Million Lichtjahre entfernt und läuft mit 21 km/s davon. Licht braucht für diese Strecke 1 Million Jahre, es ist aber viel schneller:

~ Verhältnis = [[300 000 km/s | 21 km/s]] [[+]] ≈ 14 000

Die Galaxie brauchte also 14 000-mal so lang wie das Licht:

~ t ≈ 14 000 · 1 Mio. Jahre [[+]] = 14 Milliarden Jahre

[[Klick]]

Genaue Messungen ergeben **13,8 Milliarden Jahre**. So einfach gerechnet passt es erstaunlich gut. [[+]] Die Ausdehnung war nicht immer gleich schnell, die Effekte gleichen sich zufällig fast aus.""")
T('Drei Beweisstücke', """**Niemand war dabei. Warum sind sich die Forschenden trotzdem so sicher?**

| Spur | Was sie zeigt |
| Galaxienflucht | [[+]] Der Raum dehnt sich aus. |
| Hintergrundstrahlung | [[+]] Aus allen Richtungen kommt Mikrowellenstrahlung mit 2,7 K, das „Nachglühen“ aus der Zeit 380 000 Jahre nach dem Anfang. |
| Wasserstoff und Helium | [[+]] Überall rund 75 % Wasserstoff und 25 % Helium, genau wie für die ersten Minuten berechnet. |

[[Klick]]

Die Hintergrundstrahlung wurde 1965 durch **Zufall** entdeckt: Penzias und Wilson hielten das Rauschen in ihrer Antenne zuerst für die Folge von Taubendreck.""")
T('13,8 Milliarden Jahre in einer Minute', """**Was kam zuerst: Atome, Sterne oder Licht, das frei fliegen kann?** Reise durch die Zeit.

[[Animation pozeit]]

[[Klick]]

| Zeit | Was geschah |
| rund 1 Hunderttausendstel Sekunde | [[+]] Quarks verbinden sich zu Protonen und Neutronen |
| 3 Minuten | [[+]] die ersten Heliumkerne |
| 380 000 Jahre | [[+]] Atome entstehen, das Weltall wird durchsichtig |
| rund 200 Mio. Jahre | [[+]] die ersten Sterne |
| 9,2 Mrd. Jahre | [[+]] Sonne und Erde |
| 13,8 Mrd. Jahre | [[+]] heute |

[[Klick]]

Kohlenstoff, Sauerstoff und Eisen entstanden erst später im Inneren von Sternen. [[+]] Du bestehst also zum Teil aus Sternenstaub.""")
A('Übung 2', [
 tab('kalender', 'Das Jahr des Weltalls', 'Stell dir vor, 13,8 Milliarden Jahre dauern genau ein Jahr. Ein Monat sind dann rund 1,15 Milliarden Jahre.', [['Ereignis', 'vor Mrd. Jahren', 'vor … Monaten'], ['Entstehung der Erde', '4,6', '?4'], ['halbes Weltalter', '6,9', '?6']], 'Durch 1,15.', '4,6 : 1,15 = 4 Monate, also Anfang September. 6,9 : 1,15 = 6. Die Menschen kommen erst in den letzten Minuten des 31. Dezember.'),
 mc('blick', 'Blick in die Vergangenheit', 'Ein Teleskop sieht eine Galaxie, deren Licht 10 Milliarden Jahre unterwegs war. Was sieht man?', ['die Galaxie, wie sie vor 10 Milliarden Jahren war', 'die Galaxie, wie sie heute ist', 'die Galaxie in 10 Milliarden Jahren', 'nur ein Spiegelbild der Milchstraße'], ['Das heutige Licht ist noch unterwegs.', 'In die Zukunft sehen kann man nicht.', 'Es ist eine andere Galaxie.'], 'Wie alt ist das Licht, das ankommt?', 'Teleskope sind Zeitmaschinen: Je weiter, desto früher.'),
])
T('Was wir nicht wissen', """**95 % des Weltalls sind unbekannt.**

[[Bild po-inhalt]]

| | Warum glaubt man daran? |
| dunkle Materie | [[+]] Galaxien drehen sich so schnell, dass sie ohne zusätzliche Masse auseinanderfliegen würden. |
| dunkle Energie | [[+]] Die Ausdehnung wird schneller statt langsamer. |

[[Klick]]

**Was war vor dem Urknall?** [[+]] Ehrliche Antwort: Das weiß niemand. Vielleicht hat die Frage keinen Sinn, weil auch die Zeit damals begann.

**Diskutiert:** Kann jemand an einen Schöpfer glauben und den Urknall für richtig halten? Georges Lemaître, der die Idee hatte, war katholischer Priester und Physiker.""")
T('Das Wichtigste auf einen Blick', """> | | Merke |
> | Ausdehnung | Der Raum dehnt sich, es gibt keine Mitte. |
> | Hubble-Lemaître | v = H · d: doppelt so weit, doppelt so schnell |
> | Alter | 13,8 Milliarden Jahre |
> | Belege | Galaxienflucht, Hintergrundstrahlung (2,7 K), 75 % H und 25 % He |
> | Inhalt | 5 % normale Materie, 27 % dunkle Materie, 68 % dunkle Energie |

**Rückblick:** B ist richtig. Auch dort, wo du gerade sitzt, war der Urknall.""")
A('Selbsttest', [
 zu('st', 'Belege', 'Was belegt was?', [['Rotverschiebung', 'Der Raum dehnt sich.'], ['Mikrowellen aus allen Richtungen', 'Früher war alles heiß und dicht.'], ['25 % Helium', 'Kernfusion in den ersten Minuten'], ['schnelle Drehung der Galaxien', 'dunkle Materie']], 'Vier Spuren.', 'Rotverschiebung: Ausdehnung. Mikrowellen: heißer Anfang. Helium: erste Minuten. Drehung: dunkle Materie.'),
 mc('st', 'Dehnst du dich mit?', 'Wird auch der Abstand zwischen Erde und Sonne durch die Ausdehnung des Raums größer?', ['Praktisch nicht, die Gravitation hält das Sonnensystem zusammen.', 'Ja, jedes Jahr um 1000 km.', 'Ja, darum wird es kälter.', 'Nein, weil sich nur leere Stellen mit Farbe dehnen.'], ['Gemessen wird nichts dergleichen.', 'Die Temperatur der Erde hat andere Gründe.', 'Farbe hat damit nichts zu tun.'], 'Rosinen dehnen sich auch nicht.', 'Nur über sehr große Entfernungen, zwischen Galaxienhaufen, setzt sich die Ausdehnung durch.'),
])
PF('Der Urknall und die Geschichte des Weltalls', 'Galaxien vermessen, das Alter des Weltalls selbst berechnen, drei Belege für den Urknall und was noch unbekannt ist.')
PK([
 re('pk-v', 'Fluchtgeschwindigkeit', 'Eine Galaxie ist {d} Millionen Lichtjahre entfernt. Wie schnell entfernt sie sich? (H = 20 km/s je Million Lichtjahre)', {'d': [40, 150, 500]}, 'd*20', 'km/s', 'v = H · d', '20 · {d} = {=ERG} km/s.', [['d/20', 'Weiter weg heißt schneller: multiplizieren.']]),
 mc('pk-rot', 'Warum rot?', 'Warum ist das Licht ferner Galaxien zu größeren Wellenlängen verschoben?', ['Der Raum hat sich gedehnt, während das Licht unterwegs war.', 'Ferne Galaxien bestehen aus rotem Gas.', 'Das Teleskop hat ein rotes Glas.', 'Licht wird beim Fliegen müde.'], ['Alle Linien sind gleich verschoben, egal welches Element.', 'Es passiert mit jedem Teleskop.', 'Diese Idee wurde geprüft und widerlegt.'], 'Zeichne eine Welle auf ein Gummiband und zieh.', 'Mit dem Raum wird auch die Welle länger.'),
 lue('pk-zeit', 'Der Reihe nach', 'Nach 3 Minuten gab es {{Heliumkerne|Sterne|Planeten}}. Nach 380 000 Jahren entstanden {{Atome|Quarks|Galaxien}}, und das Licht konnte {{frei fliegen|entstehen|stehen bleiben}}. Die ersten Sterne leuchteten nach rund {{200 Millionen Jahren|3 Minuten|13 Milliarden Jahren}}.', 'Erst Kerne, dann Atome, dann Sterne.', 'Heliumkerne, Atome, frei fliegen, 200 Millionen Jahre.'),
 mc('pk-tv', 'Rauschen im Fernseher', 'Alte Röhrenfernseher zeigten ohne Sender ein Schneegestöber. Ein kleiner Teil davon kam vom Urknall. Wie ist das möglich?', ['Die Antenne empfängt auch die Hintergrundstrahlung, sie ist überall.', 'Im Fernseher fand ein Urknall statt.', 'Die Strahlung kommt aus der Steckdose.', 'Das ist ein Märchen.'], ['Gemeint ist der Rest der Strahlung von damals.', 'Dort kommen nur 50 Hz an.', 'Rund 1 % des Rauschens kam wirklich daher.'], '2,7 K entspricht Mikrowellen.', 'In jedem Kubikzentimeter des Weltalls sind rund 400 dieser Photonen.'),
 tab('pk-teile', 'Von 100 Anteilen', 'Woraus besteht das Weltall?', [['', 'Prozent'], ['normale Materie', '5'], ['dunkle Materie', '27'], ['dunkle Energie', '?68'], ['davon unbekannt zusammen', '?95']], 'Alles zusammen ist 100 %.', '100 − 5 − 27 = 68 %. Unbekannt: 27 + 68 = 95 %.'),
 mc('pk-theorie', 'Nur eine Theorie?', '„Der Urknall ist ja nur eine Theorie.“ Was bedeutet „Theorie“ in der Naturwissenschaft?', ['ein Erklärungsgebäude, das durch viele Messungen gestützt ist und Vorhersagen erlaubt', 'eine bloße Vermutung', 'etwas, das man auswendig lernt', 'eine Meinung, über die man abstimmt'], ['Das heißt Hypothese.', 'Lernen macht etwas nicht richtig.', 'Messungen entscheiden, nicht Stimmen.'], 'Auch die Gravitation beschreibt man mit einer Theorie.', 'Die Hintergrundstrahlung wurde vorhergesagt, bevor man sie fand.'),
])

# ===================================================================================================================== forschung
B.neu('forschung', 'Physik heute')
T('Alles schon entdeckt?', """**1874 fragte ein Schüler namens Max Planck einen Professor, ob er Physik studieren soll. Der riet ab: Es sei fast alles erforscht.** Was wäre heute der richtige Rat?

| | Meine Meinung |
| A | Der Professor hätte heute recht. |
| B | Es gibt mehr offene Fragen denn je. |
| C | Nur die Technik macht noch Fortschritte. |

[[Klick]]

Planck studierte trotzdem. [[+]] 26 Jahre später begründete er die Quantenphysik.""")
T('Messstation: fremde Planeten', """**Einen Planeten bei einem anderen Stern sieht man nicht. Wie findet man ihn trotzdem?** Lass Planeten verschiedener Größe vorbeiziehen.

[[Animation potransit]]

[[Klick]]

| Planet | Stern wird dunkler um |
| wie Jupiter (1/10 des Sterns) | [[+]] 1 % |
| halb so groß | [[+]] 0,25 % |
| wie die Erde (1/100 des Sterns) | [[+]] 0,01 % |

Warum nur ein Viertel bei halbem Durchmesser? [[+]] Es kommt auf die verdeckte **Fläche** an: 0,5 · 0,5 = 0,25.

[[Klick]]

> **Transitmethode:** Zieht ein Planet vor seinem Stern vorbei, wird der Stern regelmäßig ein wenig dunkler.

Der erste Planet bei einem sonnenähnlichen Stern wurde 1995 gefunden. Heute kennt man über **6000**. Auf einigen sucht das James-Webb-Teleskop nach Wasserdampf und anderen Gasen in der Atmosphäre.""")
A('Übung 1', [
 tab('transit', 'Wie groß ist der Planet?', 'Der Stern wird um den Anteil (Durchmesser Planet : Durchmesser Stern)² dunkler.', [['Durchmesser im Vergleich zum Stern', 'dunkler um in %'], ['0,1', '?1'], ['0,2', '?4'], ['?0,05', '0,25']], '0,1 · 0,1 = 0,01 = 1 %.', '0,1² = 1 %; 0,2² = 0,04 = 4 %; 0,05² = 0,0025 = 0,25 %.', gen=[.05, .1, .002]),
 mc('dreimal', 'Ein einziges Mal dunkler', 'Ein Stern wird einmal kurz dunkler. Warum sagt man noch nicht „Planet entdeckt“?', ['Es könnte eine andere Ursache haben. Erst wenn es sich regelmäßig wiederholt, spricht viel für einen Planeten.', 'Weil ein Planet immer heller macht.', 'Weil man zuerst hinfliegen muss.', 'Weil Planeten nur nachts vorbeiziehen.'], ['Er deckt Licht ab.', 'Dafür ist es viel zu weit.', 'Am Stern gibt es keine Nacht.'], 'Flecken, Messfehler, zweiter Stern …', 'Wiederholbarkeit ist ein Grundprinzip der Naturwissenschaft.'),
])
T('Wellen im Raum', """**2015 zitterten zwei Detektoren in den USA für eine Fünftelsekunde. Was war geschehen?**

[[Bild po-ligo]]

[[Klick]]

| | Was steckt dahinter? |
| Ursache | [[+]] Vor 1,3 Milliarden Jahren verschmolzen zwei Schwarze Löcher. |
| Wirkung | [[+]] Gravitationswellen: Der Raum selbst wird gestreckt und gestaucht. |
| gemessen | [[+]] 4 km lange Arme änderten ihre Länge um weniger als ein Hundertstel eines Protons. |
| vorhergesagt | [[+]] von Albert Einstein, rund 100 Jahre vorher |

[[Klick]]

Warum zwei Detektoren, 3000 km voneinander entfernt? [[+]] Ein Lastwagen erschüttert nur einen. Eine Welle aus dem All trifft beide, mit wenigen Millisekunden Abstand.""")
T('Quanten aus Österreich', """**2022 bekam Anton Zeilinger aus Ried im Innkreis den Nobelpreis für Physik. Wofür?**

[[Klick]]

Für Experimente mit **verschränkten** Teilchen: Zwei Photonen gehören zusammen, auch wenn sie weit voneinander entfernt sind. Misst man das eine, steht fest, was man beim anderen finden wird.

[[Klick]]

| Technik | Idee | Stand |
| Quantenkryptografie | [[+]] Abhören verändert die Teilchen und fällt auf | [[+]] erste Strecken in Betrieb |
| Quantencomputer | [[+]] Qubits können 0 und 1 überlagern | [[+]] kleine Rechner, auch aus Innsbruck, mit vielen Fehlern |
| Quantensensoren | [[+]] extrem genaue Uhren und Messgeräte | [[+]] teils schon im Einsatz |

[[Klick]]

Kann man mit Verschränkung schneller als Licht telefonieren? [[+]] Nein. Jede Seite sieht für sich nur Zufall. Erst beim Vergleich, und der braucht ein normales Signal, erkennt man den Zusammenhang.""")
T('Die Sonne auf die Erde holen', """**Dezember 2022, Kalifornien: Erstmals lieferte eine Kernfusion mehr Energie, als die Laser hineingesteckt hatten. Problem gelöst?**

| | Energie |
| Laserlicht auf die Kapsel | 2 MJ |
| durch Fusion frei geworden | [[+]] 3 MJ |
| Strom für die Laser | [[+]] rund 300 MJ |

[[Klick]]

Wie viel Prozent des Stroms kamen zurück?

~ Anteil = [[3 | 300]] [[+]] = 0,01 [[+]] = 1 %

[[Klick]]

Beide Aussagen sind richtig: „Durchbruch!“ und „Noch weit vom Kraftwerk entfernt.“ Welche würdest du als Schlagzeile nehmen, und warum?""")
A('Übung 2', [
 ein('stand', 'Gesichert oder offen?', 'Was ist heute gut belegt, was ist offen?', ['gut belegt', 'offen'], [['Es gibt Planeten bei anderen Sternen.', 'gut belegt'], ['Es gibt Leben auf anderen Planeten.', 'offen'], ['Gravitationswellen existieren.', 'gut belegt'], ['Woraus die dunkle Materie besteht.', 'offen'], ['Verschränkte Teilchen gibt es.', 'gut belegt'], ['Fusionskraftwerke liefern 2040 Strom.', 'offen']], 'Wurde es gemessen, mehrfach und unabhängig?', 'Belegt: Exoplaneten, Gravitationswellen, Verschränkung. Offen: Leben, dunkle Materie, Zeitplan der Fusion.'),
 mc('werbung', 'Quanten im Supermarkt', 'Im Internet gibt es „Quanten-Armbänder“, die die Gesundheit stärken sollen. Was ist die beste erste Frage?', ['Gibt es unabhängige Studien, die eine Wirkung zeigen?', 'Gibt es sie auch in Blau?', 'Wie viele Sterne hat der Händler?', 'Trägt sie ein Filmstar?'], ['Die Farbe ändert die Wirkung nicht.', 'Bewertungen können gekauft sein.', 'Berühmt heißt nicht fachkundig.'], 'PLURV, Belege, Quellen.', 'Das Wort „Quanten“ klingt nach Wissenschaft, ist hier aber nur Werbung.'),
])
T('Forschung oder Unsinn?', """**Jeden Tag gibt es neue Meldungen. Welche kannst du ernst nehmen?**

[[Animation pumeldung]]

[[Klick]]

**Euer Auftrag:** Sucht zu zweit eine aktuelle Meldung aus der Physik (ORF Science, Universität Linz, CERN, ESA). Macht einen Steckbrief:

| Frage | Eure Antwort |
| Was ist neu? | in zwei Sätzen |
| Wer hat es herausgefunden, und wo steht es? | Fachzeitschrift, Institut |
| Wie wurde gemessen? | |
| Was ist noch unsicher? | |
| Wofür könnte es gut sein? | |

Stellt ihn in zwei Minuten vor.""")
T('Das Wichtigste auf einen Blick', """> | Gebiet | Idee |
> | Exoplaneten | Stern wird beim Vorbeiziehen etwas dunkler |
> | Gravitationswellen | Raum wird gestreckt und gestaucht, seit 2015 messbar |
> | Quantentechnik | Verschränkung und Überlagerung nutzen |
> | Kernfusion | 2022 erstmals mehr als Laserenergie, noch kein Kraftwerk |
> | gute Quelle | sagt, wer, wie und wie unsicher |

**Rückblick:** B ist richtig. Welche offene Frage würdest **du** gerne beantworten?""")
A('Selbsttest', [
 zu('st', 'Methode und Entdeckung', 'Ordne zu.', [['Lichtkurve eines Sterns', 'Exoplanet'], ['4 km lange Laserarme', 'Gravitationswelle'], ['zwei zusammengehörige Photonen', 'Verschränkung'], ['Laser auf eine winzige Kapsel', 'Kernfusion']], 'Was wird gemessen?', 'Lichtkurve, Laserarme, Photonenpaare, Laserfusion.'),
 mc('st', 'Mehr heraus als hinein?', '„Die Fusion lieferte mehr Energie, als hineingesteckt wurde.“ Welche Nachfrage ist am wichtigsten?', ['Hinein in was: nur das Laserlicht oder der ganze Strom für die Anlage?', 'Welche Farbe hatte der Laser?', 'Wie hieß der Chef?', 'War das Wetter gut?'], ['Das ändert die Bilanz nicht.', 'Der Name sagt nichts über die Energie.', 'Das Experiment steht in einer Halle.'], 'Wo zieht man die Grenze?', 'Je nachdem, was man mitzählt, kommt 150 % oder 1 % heraus.'),
])
PF('Physik heute: aktuelle Forschung', 'Fremde Planeten, zitternder Raum, Quanten aus Österreich und Fusion, und wie man Forschungsmeldungen prüft.')
PK([
 tab('pk-bilanz', 'Zwei Bilanzen', 'Fusion 2022: Laser 2 MJ, Fusion 3 MJ, Strom für die Anlage 300 MJ.', [['verglichen mit', 'heraus in %'], ['dem Laserlicht', '?150'], ['dem ganzen Strom', '?1']], '3 : 2 und 3 : 300.', '150 % und 1 %. Beides steht in Zeitungen, je nachdem, was man erzählen will.', gen=[2, .05]),
 mc('pk-signal', 'Schneller als Licht?', 'Warum kann man mit verschränkten Teilchen keine Nachricht schneller als Licht schicken?', ['Man kann nicht bestimmen, welches Ergebnis herauskommt, jede Seite sieht nur Zufall.', 'Weil die Teilchen zu langsam fliegen.', 'Weil es verboten ist.', 'Weil Verschränkung nur im Labor von Zeilinger geht.'], ['Photonen fliegen mit Lichtgeschwindigkeit.', 'Gesetze der Menschen spielen keine Rolle.', 'Sie wurde auf der ganzen Welt nachgewiesen, sogar mit Satelliten.'], 'Kannst du mit einem Würfel, der zufällig fällt, etwas mitteilen?', 'Erst der Vergleich über ein normales Signal zeigt den Zusammenhang.'),
 tab('pk-laufzeit', 'Zwei Detektoren', 'Die Detektoren sind 3000 km voneinander entfernt. Gravitationswellen laufen mit 300 000 km/s.', [['', 'Ergebnis'], ['größter Zeitunterschied in ms', '?10']], 't = s : v, in Millisekunden.', '3000 : 300 000 = 0,01 s = 10 ms. Aus dem gemessenen Unterschied (7 ms) schließt man auf die Richtung.'),
 mc('pk-zone', 'Bewohnbar?', 'Ein Planet liegt in der „bewohnbaren Zone“ seines Sterns. Was heißt das?', ['Dort könnte es flüssiges Wasser geben, mehr nicht.', 'Dort wohnt jemand.', 'Dort ist die Luft atembar.', 'Man kann in einem Jahr hinfliegen.'], ['Ob es Leben gibt, weiß man nicht.', 'Über die Luft sagt der Abstand nichts.', 'Zum nächsten Stern braucht Licht 4 Jahre, eine Sonde Zehntausende.'], 'Nicht zu heiß, nicht zu kalt.', 'Auch Venus und Mars liegen am Rand der Zone der Sonne und sind unbewohnbar.'),
 lue('pk-meldung', 'Eine gute Meldung', 'Seriöse Berichte nennen {{die Quelle|nur Gefühle|geheime Experten}}, erklären, {{wie gemessen wurde|wer reich wird}}, und geben {{Unsicherheiten|Garantien|Rabatte}} an. Ergebnisse sind verlässlicher, wenn {{andere Gruppen|dieselben Leute|Influencer}} sie bestätigt haben.', 'Wer, wie, wie sicher?', 'Quelle, Messung, Unsicherheiten, andere Gruppen.'),
 mc('pk-geld', 'Grundlagenforschung', 'Welches Beispiel zeigt am besten, dass man den Nutzen von Forschung oft nicht vorhersehen kann?', ['Die Relativitätstheorie galt als nutzlos, heute braucht sie jedes Navi.', 'Ein Toaster toastet Brot.', 'Ein Auto wurde gebaut, um zu fahren.', 'Regenschirme schützen vor Regen.'], ['Dort war der Nutzen von Anfang an klar.', 'Auch das war geplant.', 'Auch hier kannte man den Zweck.'], 'Wo kam der Nutzen viel später?', 'Ohne Korrektur nach Einstein wäre GPS nach einem Tag um Kilometer falsch.'),
])
