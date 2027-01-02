"""Erzeugt tools/physik_pfade.js (fertige Lernpfade für Physik) aus lesbaren Texten.

Aufruf: python3 tools/physik_pfade_gen.py, danach python3 tools/build_physik.py und python3 tools/build_mathe.py.
Textformat wie bei Mathematik (siehe mathe_pfade_gen.py): Leerzeile = Absatz, **fett**, Zeilen mit | = Tabelle,
Zeilen mit > = farbige Merkbox, [[Grafik 1]] = erstes Diagramm aus graphs, [[Lernpfad: Titel]] = Link auf einen Lernpfad,
[[Animation name]] als eigener Absatz = eingebaute Animation: kern, zerfallsarten, abschirmung, zerfall, kette, fusion,
rutherford, kernkraft, waage, spaltung, reaktor, fusionstemp, magnetfeld.
Animationen und Diagramme früh im Schritt platzieren: Am PC stehen sie rechts neben dem Text.
Didaktik (Johannes): Einstiegsfrage statt Definition, ein Beispiel als roter Faden, Wichtiges in Merkboxen,
in Physik wenig Mathematik (das Zerfallsgesetz kommt in Mathematik). Inhalte nach seinen Skripten (Kernphysik 2026 und SS17).
Beim Überarbeiten 'v' erhöhen.
"""
import json, pathlib

def pfad():
    s = []
    T = lambda titel, text, graphs=None: s.append({'typ': 'text', 'titel': titel, 'text': text, **({'graphs': graphs} if graphs else {})})
    A = lambda titel, ids: s.append({'typ': 'aufgaben', 'titel': titel, 'aufgaben': ids})
    return s, T, A

# Bindungsenergie pro Nukleon (gerundete Werte, wie BIND_P in der Aufgabenbank), y-Achse nach unten wie im Skriptum
BIND_P = [[2,1.11],[3,2.83],[4,7.07],[6,5.33],[7,5.61],[9,6.46],[11,6.93],[12,7.68],[14,7.48],[16,7.98],[19,7.78],[20,8.03],[24,8.26],[28,8.45],[32,8.49],[40,8.55],[48,8.72],[52,8.78],[56,8.79],[62,8.79],[64,8.74],[80,8.69],[90,8.71],[100,8.6],[120,8.5],[140,8.38],[160,8.18],[180,8.04],[197,7.92],[208,7.87],[222,7.69],[235,7.59],[238,7.57]]
def bind_g(marken, unter):
    return {'x': 'Massenzahl A', 'y': 'Bindungsenergie pro Nukleon in MeV', 'xmax': 240, 'ymax': 9, 'xstep': 40, 'ystep': 1, 'yrev': True,
            'kurven': [{'p': BIND_P, 'punkte': True, 'farbe': '#1f4e9e', 'strich': ''}], 'marken': marken, 'unter': unter}

# ---------------------------------------------------------------- 1. Der Atomkern
atomkern, T, A = pfad()

# vereinfachte Nuklidkarte: stabile Kerne liegen in einem Band, das sich mit wachsender Protonenzahl von N = Z wegbiegt
stabil = []
for Z in range(1, 83):
    if Z in (43, 61):
        continue
    nc = Z + 0.0064 * Z * Z
    w = 0.5 + 0.1 * Z * (1 - Z / 120)   # Band: in der Mitte am breitesten (Zinn hat 10 stabile Isotope)
    ns = {round(nc)} if Z % 2 else {N for N in range(int(nc - w), int(nc + w) + 1) if N % 2 == 0} | {round(nc)}
    stabil += [[Z, N] for N in sorted(ns) if N >= 0]
g_nuklid = {'x': 'Protonenzahl Z', 'y': 'Neutronenzahl N', 'xmax': 100, 'ymax': 150, 'xstep': 20, 'ystep': 25,
    'kurven': [{'f': 'x', 'von': 0, 'bis': 100, 'name': 'N = Z', 'strich': '7 5', 'farbe': '#888888'},
               {'p': stabil, 'nur': True, 'r': 2.6, 'farbe': '#1e8449'}],
    'marken': [{'x': 6, 'y': 6, 't': 'C-12', 'pos': 'ol'}, {'x': 26, 'y': 30, 't': 'Fe-56', 'pos': 'ol'},
               {'x': 82, 'y': 126, 't': 'Pb-208', 'pos': 'r'}, {'x': 92, 'y': 146, 't': 'U-238 (radioaktiv)', 'pos': 'l'}],
    'unter': 'Vereinfacht: Jeder grüne Punkt ist ein stabiler Kern. Schwere Kerne brauchen mehr Neutronen als Protonen.'}

T('Ein Schuss auf eine Goldfolie', """**Wie sieht ein Atom innen aus?** Ist es massiv wie eine Billardkugel?

[[Klick]]

[[Bild rosinenkuchen]]

Um 1900 stellte man es sich wie einen **Rosinenkuchen** vor: eine gleichmäßig verteilte, positiv geladene Masse, in der die negativen Elektronen stecken wie Rosinen (Modell von Thomson).

[[Klick]]

[[Bild rutherford_aufbau]]

Ernest Rutherford wollte das 1909 bis 1911 mit Hans Geiger und Ernest Marsden prüfen. Sie schossen **α-Teilchen** (kleine, schnelle, positiv geladene Teilchen) auf eine hauchdünne **Goldfolie**. Wo ein α-Teilchen auf den Leuchtschirm traf, blitzte er kurz auf.

**Was erwartest du nach dem Rosinenkuchenmodell?** Wohin fliegen die α-Teilchen?

[[Klick]]

**Erwartung:** Alle α-Teilchen fliegen fast ungestört durch, so wie eine Gewehrkugel durch einen Kuchen.

[[Klick]]

[[Animation rutherford]]

**Probier es aus:** Stell zuerst „Erwartung: Rosinenkuchen“ ein, dann „Wirklichkeit: Atomkern“. Wie viele Teilchen prallen zurück?

[[Klick]]

**Beobachtung:** Fast alle flogen tatsächlich geradeaus. Aber ganz wenige wurden stark abgelenkt, einige prallten sogar zurück! Rutherford war verblüfft: als ob eine Kanonenkugel von einem Blatt Papier abprallt.

> **Atommodell von Rutherford:** Das Atom ist fast leer.
> Fast die ganze Masse und die ganze positive Ladung sitzen in einem winzigen **Atomkern** in der Mitte.
> In der **Atomhülle** rundherum bewegen sich die negativen **Elektronen**.

Wie klein der Kern ist: Wäre ein Atom so groß wie ein Fußballstadion, dann wäre der Kern ein Sandkorn am Anstoßpunkt. Der Kern ist rund **100 000-mal kleiner** als das Atom.

Rutherfords Idee wird bis heute verwendet: Am CERN in Genf schießt man Teilchen aufeinander und schließt aus ihren Bahnen auf das Innere. So weiß man heute, dass Protonen und Neutronen selbst aus noch kleineren Teilchen bestehen, den **Quarks**.""")

T('Protonen und Neutronen', """[[Animation kern]]

**Warum ist Gold Gold und Blei Blei?** Beide sind schwere Metalle, und doch sind sie ganz verschieden.

[[Klick]]

Den Unterschied macht der Atomkern.

Der Kern besteht aus zwei Sorten von Teilchen: **Protonen** (positiv geladen) und **Neutronen** (ohne Ladung). Beide sind fast gleich schwer. Zusammen heißen sie **Nukleonen**, also Kernteilchen.

> **Protonenzahl Z:** legt das Element fest (Gold hat 79 Protonen, Blei 82).
> **Neutronenzahl N:** Zahl der Neutronen
> **Massenzahl A = Z + N:** Zahl aller Nukleonen
> **Schreibweise:** ²³⁵₉₂U heißt Uran-235: oben die Massenzahl A = 235, unten die Protonenzahl Z = 92, also N = 235 − 92 = 143 Neutronen.

**Probier es im Kernbaukasten aus:** Mach aus C-12 ein C-14. Gib dann ein Proton dazu. Was wird aus dem Kohlenstoff?

[[Klick]]

Kerne desselben Elements können verschieden viele Neutronen haben. Sie heißen **Isotope**. Chemisch verhalten sie sich gleich, nur ihre Masse ist verschieden, und manche sind radioaktiv.

| Element | Isotope | Bemerkung |
| Wasserstoff | ¹H, ²H (Deuterium), ³H (Tritium) | Deuterium und Tritium braucht man für die Kernfusion |
| Kohlenstoff | C-12, C-13, C-14 | C-14 ist radioaktiv und verrät das Alter von Funden |
| Uran | U-235, U-238 | U-235 lässt sich spalten (Kernkraftwerk) |""")

A('Übung 1: Rutherford und der Aufbau des Kerns', ['kp-ruth-mc', 'kp-ruth-luecke', 'kp-aufbau-tab', 'kp-schreibweise-tab', 'kp-isotope', 'kp-wasserstoff-zuord'])

T('Was hält den Kern zusammen?', """[[Animation kernkraft]]

Im Urankern sitzen 92 Protonen dicht gedrängt. Gleiche Ladungen stoßen einander ab. **Warum fliegt der Kern nicht auseinander?**

[[Klick]]

Die Abstoßung ist gewaltig: Zwei Protonen, die sich im Kern berühren (ihre Mittelpunkte sind etwa 1,7 · 10⁻¹⁵ m voneinander entfernt), drücken einander mit rund **80 N** weg. So stark zieht die Erde an einem Koffer mit 8 kg, und das bei winzigen Teilchen!

Es muss also eine noch stärkere Anziehung geben: die **Kernkraft** (starke Wechselwirkung). Sie zieht Protonen und Neutronen gleich stark an, reicht aber nur bis zum nächsten Nachbarn, also etwa 2 · 10⁻¹⁵ m weit.

**Probier es aus:** Zieh die beiden Protonen mit dem Regler langsam auseinander. Ab welchem Abstand ist die Kernkraft weg? Was bleibt übrig? Vergleiche dann mit „Proton – Neutron“.

[[Klick]]

Sobald sich die grünen Bereiche nicht mehr überschneiden (ab etwa 2 · 10⁻¹⁵ m), ist die Kernkraft weg. Zwischen zwei Protonen bleibt die elektrische Abstoßung übrig, zwischen Proton und Neutron wirkt dann gar keine Kraft mehr. Die Kernkraft wirkt also nur zwischen Nukleonen, die sich fast berühren.

> | Kraft | wirkt zwischen | Reichweite | Rolle im Atomkern |
> | Kernkraft (starke Wechselwirkung) | allen Nukleonen | nur bis zum Nachbarn | hält den Kern zusammen |
> | elektrische Kraft | Ladungen | sehr weit | stößt die Protonen ab |
""")

T('Die vier Grundkräfte', """**Seilziehen, Kühlschrankmagnet, Fahrradbremse, Sprungfeder, Regentropfen: Wie viele verschiedene Kräfte gibt es in der Natur?** Was glaubst du?

[[Klick]]

Nur **vier**. Zwei kennst du aus dem Alltag, zwei wirken nur auf winzigen Entfernungen im Atomkern.

> **Die vier Grundkräfte:**
> | Grundkraft | Reichweite | zuständig für |
> | Gravitation | [[+]] unbegrenzt | [[+]] Gewicht, Planeten, Gezeiten |
> | elektromagnetische Kraft | [[+]] unbegrenzt | [[+]] Atome, Chemie, Licht, Magnete |
> | starke Kraft (Kernkraft) | [[+]] nur bis zum Nachbarn im Kern | [[+]] Zusammenhalt des Atomkerns |
> | schwache Kraft | [[+]] noch kürzer | [[+]] β-Zerfall, Fusion in der Sonne |

[[Klick]]

**Wohin gehören Seilziehen, Bremse und Sprungfeder?**

[[Klick]]

Zur **elektromagnetischen Kraft**. Wenn du etwas berührst, ziehst oder drückst, wirken Kräfte zwischen den Elektronenhüllen der Atome. Vom Regentropfen bleibt nur sein Gewicht: Gravitation.

[[Klick]]

**Zwei Protonen stoßen einander elektrisch rund 10³⁶-mal so stark ab, wie sie einander durch die Gravitation anziehen. Warum spüren wir trotzdem vor allem die Gravitation?**

[[Klick]]

Weil sich Plus und Minus fast überall ausgleichen. Massen gleichen sich nie aus, und die Erde hat sehr viel davon.

Die schwache Kraft (auch: schwache Wechselwirkung) lernst du im [[Lernpfad: Radioaktivität und Strahlenschutz]] beim β-Zerfall kennen.""")

T('Welche Kerne sind stabil?', """[[Grafik 1]]

**Kann man beliebig viele Neutronen in einen Kern stopfen?**

[[Klick]]

Nein. Man kennt über 3000 verschiedene Kernsorten, aber nur rund **250** davon sind stabil. Alle anderen sind **radioaktiv**: Sie wandeln sich früher oder später von selbst um.

In der Grafik ist jeder stabile Kern ein Punkt. Bei leichten Kernen liegen die Punkte auf der Linie N = Z: gleich viele Neutronen wie Protonen, zum Beispiel C-12 mit 6 und 6.

Je mehr Protonen ein Kern hat, desto stärker stoßen sie einander ab. Neutronen helfen: Sie ziehen über die Kernkraft mit an, stoßen aber nicht ab. Darum biegt das Band nach oben: Blei-208 hat 82 Protonen und schon 126 Neutronen.

> **Leichte Kerne** sind stabil, wenn sie etwa gleich viele Neutronen wie Protonen haben.
> **Schwere Kerne** brauchen einen **Neutronenüberschuss**.
> Ab 83 Protonen ist **kein Kern mehr stabil**, alle sind radioaktiv (zum Beispiel Uran).
> Kerne mit zu vielen oder zu wenigen Neutronen sind radioaktiv.""", [g_nuklid])

A('Übung 2: Kräfte und stabile Kerne', ['ph2-kp-grundkraefte-zuord', 'kp-kernkraft-mc', 'kp-neutronen-mc', 'kp-stabil-luecke'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Rutherford | Streuversuch mit α-Teilchen und Goldfolie: Das Atom ist fast leer, in der Mitte sitzt ein winziger Kern. |
> | Atomkern | Protonen (positiv) und Neutronen (ohne Ladung), zusammen Nukleonen |
> | Z, N, A | Protonenzahl, Neutronenzahl, Massenzahl A = Z + N |
> | Isotope | gleiches Element (gleich viele Protonen), verschieden viele Neutronen |
> | Kernkraft | sehr stark, aber nur bis zum Nachbarn; hält den Kern gegen die Abstoßung der Protonen zusammen |
> | vier Grundkräfte | Gravitation, elektromagnetische, starke und schwache Kraft |
> | stabile Kerne | nur rund 250; schwere Kerne brauchen mehr Neutronen; ab 83 Protonen alle radioaktiv |

**Wie geht es weiter?** Ein Atomkern wiegt weniger als seine einzelnen Teile. Wohin die Masse verschwindet und warum man damit Energie gewinnen kann, erfährst du im [[Lernpfad: Bindungsenergie und Massendefekt]].""")

# ---------------------------------------------------------------- 2. Bindungsenergie und Massendefekt
bindung, T, A = pfad()

T('Ein Kern wiegt weniger als seine Teile', """[[Animation waage]]

**Du baust aus vier Legosteinen ein kleines Haus. Ist das Haus leichter als die vier Steine?**

[[Klick]]

Natürlich nicht. Bei Atomkernen ist es aber genau so!

Ein Heliumkern besteht aus 2 Protonen und 2 Neutronen. Leg die vier Teilchen in der Animation auf die Waage und verbinde sie dann.

Massen von Kernen misst man in der **atomaren Masseneinheit u**. Ein Nukleon hat ungefähr 1 u.

| | [[+]] Masse |
| 2 Protonen (je 1,007 u) | 2,014 u |
| 2 Neutronen (je 1,009 u) | 2,018 u |
| alle 4 Teilchen einzeln | 4,032 u |
| Heliumkern | 4,002 u |
| Unterschied | 0,030 u |

[[Klick]]

> **Massendefekt Δm:** Ein Atomkern ist **leichter** als seine Protonen und Neutronen zusammen.
> Die fehlende Masse ist beim Zusammenbau als **Energie** frei geworden.

Das klingt nach wenig: 0,030 u von 4,032 u, also weniger als 1 %. Aber diese Masse steckt in einer riesigen Energie, wie der nächste Schritt zeigt.""")

T('E = m · c²', """**Wohin ist die Masse verschwunden?**

[[Klick]]

Die Antwort fand Albert Einstein schon 1905: Masse und Energie sind zwei Formen derselben Sache. Masse kann sich in Energie verwandeln und umgekehrt.

> **Einsteins Formel:** E = m · c²
> E … Energie, m … Masse, c … Lichtgeschwindigkeit (300 000 km/s = 3 · 10⁸ m/s)
> **Bindungsenergie:** die Energie, die beim Zusammenbau eines Kerns frei wird. Genauso viel Energie braucht man, um den Kern wieder in seine Teile zu zerlegen.

Weil c so groß ist, steckt in einer winzigen Masse eine riesige Energie: **1 Gramm** Masse entspricht rund 90 Billionen Joule. Damit könnte man etwa **7000 Haushalte ein ganzes Jahr** lang mit Strom versorgen.

Für die kleinen Energien im Atomkern verwendet man die Einheit **Megaelektronvolt (MeV)**. Beim Zusammenbau eines Heliumkerns werden rund **28 MeV** frei, also rund **7 MeV pro Nukleon**.

Zum Vergleich: Beim Verbrennen von Kohle oder Benzin (einer chemischen Reaktion) werden pro Atom nur einige **Elektronvolt** frei. Kernreaktionen liefern also rund **eine Million Mal so viel** Energie.

**Warum ist der Unterschied so groß?**

[[Klick]]

> **Chemie spielt sich nur in der Atomhülle ab.** Bei einer chemischen Reaktion ordnen sich nur die Elektronen neu, die Atomkerne bleiben unverändert. Darum stehen in einer chemischen Gleichung links genauso viele Kohlenstoffkerne C-12 wie rechts, zum Beispiel bei C + O₂ → CO₂.
> **Kernreaktionen verändern den Kern selbst.** Dort halten die Kernkräfte die Nukleonen auf winzigem Raum viel fester zusammen als die elektrische Kraft die Elektronen in der Hülle.

Fast die gesamte Masse eines Atoms (über 99,9 %) steckt im winzigen Kern, die Elektronenhülle ist fast masselos. Bei Kernreaktionen verwandelt sich ein messbarer Teil dieser Masse in Energie: beim Heliumkern rund 0,7 %. Beim Verbrennen von Kohle ist es nur rund ein Zehnmilliardstel der Masse, das kann man nicht messen.""")

A('Übung 1: Massendefekt', ['kp-massendefekt-tab', 'kp-defekt-mc', 'kp-zerlegen-mc'])

g_bind = bind_g([{'x': 2, 'y': 1.11, 't': 'Deuterium', 'pos': 'r'}, {'x': 4, 'y': 7.07, 't': 'Helium-4', 'pos': 'r'},
                 {'x': 56, 'y': 8.79, 't': 'Eisen-56', 'pos': 'u'}, {'x': 235, 'y': 7.59, 't': 'Uran-235', 'pos': 'ol'}],
                'Bindungsenergie pro Nukleon. Je tiefer ein Kern liegt, desto fester sind seine Nukleonen gebunden.')

T('Das Bindungsenergiediagramm', """[[Grafik 1]]

**Welcher Kern ist am festesten gebunden?**

[[Klick]]

Dazu teilt man die Bindungsenergie durch die Zahl der Nukleonen: die **Bindungsenergie pro Nukleon**. Je größer sie ist, desto fester hält der Kern zusammen.

Im Diagramm ist sie nach unten aufgetragen. So sieht es aus wie ein **Tal**: Je tiefer ein Kern liegt, desto stabiler ist er. Ganz unten, am tiefsten Punkt, liegen **Eisen und Nickel** mit fast 8,8 MeV pro Nukleon.

Wie eine Kugel, die ins Tal rollt, gibt ein Kern Energie ab, wenn er weiter nach unten kommt. Dafür gibt es zwei Wege:

> **Zwei Wege zur Kernenergie**
> **Kernspaltung:** Ein schwerer Kern (zum Beispiel Uran) zerfällt in zwei mittelschwere Kerne. Sie liegen tiefer: Energie wird frei.
> **Kernfusion:** Leichte Kerne (zum Beispiel Wasserstoff) verschmelzen zu einem schwereren Kern. Er liegt viel tiefer: Energie wird frei.
> Aus **Eisen** lässt sich auf keinem der beiden Wege Energie gewinnen.

Darum ist Eisen auch die Endstation in den Sternen: Bis zum Eisen erzeugen sie ihre Energie durch Fusion, dann geht es nicht mehr weiter.""", [g_bind])

T('Wie viel Energie liefert eine Uranspaltung?', """**Lohnt sich das überhaupt?** Lies im Diagramm grob ab:

[[Klick]]

| | Bindungsenergie pro Nukleon |
| Uran-235 | rund 7,6 MeV |
| Bruchstücke (Massenzahl um 120) | rund 8,5 MeV |
| Gewinn pro Nukleon | [[+]] rund 0,9 MeV |

[[Klick]]

Der Urankern hat 235 Nukleonen. Jedes gewinnt rund 0,9 MeV, zusammen also rund 0,9 · 235 ≈ **200 MeV pro Spaltung**. Beim Verbrennen eines Kohlenstoffatoms werden nur rund 4 eV frei: Eine Spaltung liefert also rund **50 Millionen Mal so viel**.

Bei der Fusion ist der Sprung noch größer: Von Deuterium (rund 1,1 MeV pro Nukleon) zu Helium-4 (rund 7,1 MeV) gewinnt jedes Nukleon rund 6 MeV.

> **Je größer der Höhenunterschied im Diagramm, desto mehr Energie wird pro Nukleon frei.**
> Kernspaltung: rund 200 MeV pro Spaltung. Kernfusion: pro Nukleon noch deutlich mehr.

Wie man diese Energie nutzt, erfährst du in den Lernpfaden [[Lernpfad: Kernspaltung]] und [[Lernpfad: Kernfusion]].""")

A('Übung 2: Das Bindungsenergiediagramm', ['kp-eisen-klick', 'kp-uran-ablesen-tab', 'kp-fusion-ablesen-tab', 'kp-eisen-mc', 'kp-zweiwege-luecke'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Massendefekt | Ein Kern ist leichter als seine Protonen und Neutronen zusammen. |
> | E = m · c² | Masse und Energie lassen sich ineinander umwandeln. Eine winzige Masse ist eine riesige Energie. |
> | Bindungsenergie | wird beim Zusammenbau frei; genauso viel braucht man zum Zerlegen |
> | Bindungsenergie pro Nukleon | am größten bei Eisen und Nickel (fast 8,8 MeV): am tiefsten im Diagramm |
> | Kernspaltung | schwere Kerne → mittelschwere: rund 200 MeV pro Spaltung |
> | Kernfusion | leichte Kerne → schwerere: pro Nukleon noch mehr Energie |

Kernreaktionen liefern rund eine Million Mal so viel Energie wie chemische Reaktionen: Sie verändern den Kern selbst, die Chemie ordnet nur die Elektronen in der Hülle neu. Weiter geht es mit [[Lernpfad: Kernspaltung]].""")

# ---------------------------------------------------------------- 3. Kernspaltung
spaltung, T, A = pfad()

T('Ein Kraftwerk, das nie lief', """[[Animation spaltung]]

In **Zwentendorf** an der Donau steht ein fertig gebautes Kernkraftwerk, das nie Strom geliefert hat. Bei der Volksabstimmung am 5. November 1978 stimmten **50,47 %** dagegen. **Woher hätte es seine Energie bekommen?**

[[Klick]]

Aus der **Kernspaltung**. Entdeckt wurde sie 1938 in Berlin: Otto Hahn und Fritz Straßmann beschossen Uran mit Neutronen und fanden danach **Barium**, ein viel leichteres Element. Erklären konnte das die Wiener Physikerin **Lise Meitner**, die nach Schweden fliehen musste: Der Urankern war in zwei Teile zerplatzt.

**Schau dir in der Animation an, was passiert:** Ein langsames Neutron trifft einen Uran-235-Kern. Der Kern wird zu Uran-236, gerät ins Schwingen wie ein Wassertropfen, schnürt sich ein und zerplatzt.

> **Kernspaltung:** n + U-235 → Ba-141 + Kr-92 + 3 n + Energie
> Es entstehen zwei mittelschwere Bruchstücke und 2 bis 3 neue Neutronen.
> Nukleonen und Protonen bleiben erhalten: 1 + 235 = 141 + 92 + 3 und 92 = 56 + 36.
> Pro Spaltung werden rund **200 MeV** frei, vor allem als Bewegungsenergie der Bruchstücke. Sie werden im Brennstoff abgebremst, er wird dadurch **heiß**.""")

T('Die Kettenreaktion', """[[Animation kette]]

**Bei jeder Spaltung entstehen 2 bis 3 neue Neutronen. Was passiert, wenn jedes davon wieder einen Kern spaltet?**

[[Klick]]

Dann werden es immer mehr: eine **Kettenreaktion**.

**Probier es aus:** Schieß ein Neutron ab, zuerst ohne Steuerstäbe. Fahr die Steuerstäbe dann etwa zur Hälfte ein, sobald die Kette läuft. Schalte zum Schluss den Moderator aus.

[[Klick]]

Ohne Steuerstäbe wächst die Zahl der Spaltungen lawinenartig. Mit halb eingefahrenen Stäben läuft die Kette eine Weile ungefähr gleichmäßig. Ohne Moderator hört sie nach wenigen Spaltungen auf.

Entscheidend ist, wie viele der neuen Neutronen wieder eine Spaltung auslösen. Diese Zahl heißt **Multiplikationsfaktor k**.

> | k | Was passiert? | Wo? |
> | k < 1 | Die Kettenreaktion erlischt (unterkritisch). | Reaktor nach dem Abschalten |
> | k = 1 | Die Zahl der Spaltungen bleibt gleich (kritisch). | Kernkraftwerk im Betrieb |
> | k > 1 | Die Zahl der Spaltungen wächst lawinenartig (überkritisch). | Atombombe |

Im Kernkraftwerk muss k also genau bei 1 gehalten werden. Dafür sorgen die **Steuerstäbe**: Sie schlucken Neutronen. Eine **Regelung** fährt sie ein Stück hinein, wenn es zu viele Neutronen werden, und ein Stück heraus, wenn es zu wenige werden.

**Probier „Automatisch regeln“ aus. Warum wandern die Steuerstäbe mit der Zeit heraus?**

[[Klick]]

Das Uran-235 wird verbraucht. Damit k trotzdem bei 1 bleibt, müssen die Stäbe weniger Neutronen schlucken. Ein echter Brennstab enthält so unvorstellbar viele Urankerne, dass ein Brennelement mehrere Jahre im Reaktor bleibt.

> **Moderator:** Die Neutronen aus einer Spaltung sind sehr schnell und spalten Uran-235 kaum. Das Wasser bremst sie ab: Sie stoßen mit Wasserstoffkernen zusammen, die etwa gleich schwer sind wie ein Neutron. Langsame Neutronen spalten Uran-235 viel leichter.
> Fehlt das Wasser, bleiben die Neutronen schnell, und die Kettenreaktion hört auf.""")

A('Übung 1: Spaltung und Kettenreaktion', ['kp-spaltung-tab', 'kp-meitner-luecke', 'kp-kette', 'kp-k-zuord'])

T('Wie funktioniert ein Kernkraftwerk?', """[[Animation reaktor]]

**Ein Kernkraftwerk ist eigentlich eine riesige Dampfmaschine. Was heißt das?**

[[Klick]]

Die Kernspaltung macht den Brennstoff heiß. Mit der Wärme macht man Dampf, der Dampf treibt eine Turbine, und die Turbine dreht einen Generator. Nur die Wärmequelle ist anders als in einem Kohlekraftwerk.

**Probier es aus:** Fahr die Steuerstäbe weiter ein und wieder aus. Drück dann auf „Notabschaltung“.

[[Klick]]

> | Teil | Aufgabe |
> | Brennstäbe | enthalten Uran, angereichert auf 3 bis 5 % U-235 |
> | Moderator (Wasser) | bremst die Neutronen; langsame Neutronen spalten U-235 viel leichter |
> | Steuerstäbe | schlucken Neutronen und halten k bei 1; ganz eingefahren stoppen sie die Kettenreaktion |
> | Kühlmittel (Wasser) | bringt die Wärme aus dem Reaktor |
> | Sicherheitsbehälter | dicke Hülle aus Stahl und Beton um den Reaktor |

Die meisten Kernkraftwerke sind **Druckwasserreaktoren** mit zwei getrennten Kreisläufen:
• **Primärkreislauf:** Das Wasser im Reaktor wird rund 300 °C heiß. Es steht unter hohem Druck und kocht deshalb nicht. Es ist radioaktiv und bleibt im Sicherheitsbehälter.
• **Sekundärkreislauf:** Im Dampferzeuger gibt das heiße Wasser seine Wärme an einen zweiten Kreislauf ab. Dort entsteht Dampf für die Turbine.
• Der Dampf wird im **Kondensator** mit Fluss- oder Kühlturmwasser wieder zu Wasser. Die Dampfwolke über dem Kühlturm ist nicht radioaktiv.""")

g_nach = {'x': 't in Stunden nach dem Abschalten', 'y': 'Wärmeleistung in %', 'xmax': 24, 'ymax': 7, 'xstep': 4, 'ystep': 1,
    'kurven': [{'f': '6.22*((x*3600+1)^(-0.2)-(x*3600+31536000)^(-0.2))', 'farbe': '#c0392b'}],
    'marken': [{'x': 0, 'y': 6, 't': 'sofort: 6 %', 'pos': 'r'}, {'x': 1, 'y': 1.0, 't': 'nach 1 Stunde: 1 %', 'pos': 'or'},
               {'x': 24, 'y': 0.44, 't': 'nach 1 Tag: 0,4 %', 'pos': 'ol'}],
    'unter': 'Nachzerfallswärme: Wärmeleistung nach dem Abschalten, in Prozent der vollen Leistung (vereinfacht)'}

T('Auch abgeschaltet wird es heiß', """[[Grafik 1]]

**Nach einer Notabschaltung stoppt die Kettenreaktion sofort. Warum muss der Reaktor trotzdem weiter gekühlt werden?**

[[Klick]]

Die Bruchstücke der Spaltung sind radioaktiv. Sie zerfallen weiter und erzeugen dabei Wärme, die **Nachzerfallswärme**. Gleich nach dem Abschalten sind das noch rund 6 % der vollen Leistung, nach einer Stunde rund 1 %, nach einem Tag rund 0,4 %. Bei einem großen Kraftwerk sind 1 % immer noch so viel wie tausende Heizlüfter.

> **Nachzerfallswärme:** Auch ein abgeschalteter Reaktor muss noch tage- und wochenlang gekühlt werden.

**Unfälle:**
• **Tschernobyl** (Ukraine, 1986): Bei einem Test wurden Sicherheitsvorschriften grob verletzt. Der Reaktor hatte eine gefährliche Bauweise, die Leistung stieg in Sekunden auf ein Vielfaches, der Reaktor explodierte. Eine radioaktive Wolke zog über Europa, auch über Österreich.
• **Fukushima** (Japan, 2011): Beim Erdbeben schalteten sich die Reaktoren sofort ab. Dann zerstörte ein Tsunami die Stromversorgung der Kühlpumpen. Die Nachzerfallswärme brachte die Brennstäbe in drei Blöcken zum Schmelzen.

**Atommüll:** Abgebrannte Brennelemente strahlen noch Hunderttausende Jahre. Ein sicheres Endlager gibt es weltweit noch kaum, am weitesten ist Finnland mit einem Lager tief im Granit.

**Österreich:** Zwentendorf ging nie ans Netz. Seit 1999 steht ein „atomfreies Österreich“ in der Verfassung. In den Nachbarländern laufen aber Kernkraftwerke, zum Beispiel Temelín (Tschechien) und Mochovce (Slowakei).""", [g_nach])

T('Reaktor oder Atombombe?', """**Kann ein Kernkraftwerk explodieren wie eine Atombombe?**

[[Klick]]

Nein. In einer Bombe muss die Kettenreaktion in einem winzigen Augenblick lawinenartig wachsen (k deutlich größer als 1).

Dafür braucht man eine **kritische Masse**: genug spaltbares Material auf einem Haufen, damit nicht zu viele Neutronen durch die Oberfläche entkommen. Bei reinem U-235 sind das etwa **50 kg**, eine Kugel von nur rund 17 cm Durchmesser. In der Bombe werden zwei kleinere Stücke durch Sprengstoff blitzschnell zusammengeschossen.

> | | Kernkraftwerk | Atombombe |
> | Uran | 3 bis 5 % U-235 | über 90 % U-235 (oder Plutonium) |
> | Kettenreaktion | gesteuert, k = 1 | ungesteuert, k > 1 |
> | Energie | gleichmäßig über Jahre | in einem millionstel Sekundenbruchteil |

Ein Reaktor kann also nicht wie eine Atombombe explodieren. Gefährlich sind aber Überhitzung, Dampf- und Wasserstoffexplosionen und die Freisetzung radioaktiver Stoffe, wie in Tschernobyl und Fukushima.""")

A('Übung 2: Kernkraftwerk und Atombombe', ['kp-moderator-mc', 'kp-steuerstaebe', 'kp-kraftwerk-zuord', 'kp-kreislauf-luecke', 'kp-nachzerfall-mc', 'kp-bombe-mc', 'kp-zwentendorf-luecke'])

T('Pro und Contra, das Wichtigste', """**Soll man Kernkraftwerke bauen?**

[[Klick]]

Darüber wird seit Zwentendorf gestritten. Hier die wichtigsten Argumente:

| Pro | Contra |
| kaum CO₂ im Betrieb, gut für das Klima | Unfallrisiko (Tschernobyl, Fukushima) |
| Strom rund um die Uhr, unabhängig vom Wetter | Atommüll strahlt Jahrtausende, Endlager fehlen |
| sehr wenig Brennstoff: 1 g U-235 liefert so viel wie fast 3 t Kohle | Uranabbau belastet die Umwelt, Uran ist begrenzt |

> | Begriff | Das Wichtigste |
> | Kernspaltung | Neutron trifft U-235; zwei Bruchstücke, 2 bis 3 Neutronen und rund 200 MeV |
> | Kettenreaktion | k < 1 erlischt, k = 1 Kernkraftwerk, k > 1 Atombombe |
> | Kernkraftwerk | Wärme → Dampf → Turbine → Generator; Moderator bremst, Steuerstäbe regeln |
> | Nachzerfallswärme | auch nach dem Abschalten weiter kühlen |
> | Österreich | Zwentendorf nie in Betrieb, atomfrei laut Verfassung |

Wie die Sonne Energie aus Atomkernen gewinnt, erfährst du im [[Lernpfad: Kernfusion]].""")

# ---------------------------------------------------------------- 4. Kernfusion
fusion, T, A = pfad()

T('Was brennt in der Sonne?', """[[Animation fusion]]

Die Sonne leuchtet seit rund 4,6 Milliarden Jahren. Bestünde sie aus Kohle, wäre sie nach einigen tausend Jahren ausgebrannt. **Was brennt da?**

[[Klick]]

Im Inneren der Sonne ist es rund **15 Millionen Grad** heiß, und der Druck ist riesig. Die Wasserstoffkerne (Protonen) sind dort so schnell, dass sie zusammenstoßen und **verschmelzen**. Aus vier Wasserstoffkernen wird in mehreren Schritten ein Heliumkern.

> **Kernfusion:** Leichte Kerne verschmelzen zu einem schwereren Kern. Dabei wird Energie frei.
> **In der Sonne:** 4 Wasserstoffkerne → 1 Heliumkern + Energie

Der Heliumkern ist etwas leichter als die vier Wasserstoffkerne zusammen. Diese Masse wird zu Energie (E = m · c², siehe [[Lernpfad: Bindungsenergie und Massendefekt]]). So wird die Sonne jede Sekunde um rund **4 Millionen Tonnen** leichter, und sie hat trotzdem noch Vorrat für Milliarden Jahre.

**Wir sind Sternenstaub:** Fast alle Elemente bis zum Eisen sind in Sternen durch Fusion entstanden. Der Kohlenstoff in deinem Körper und das Eisen in deinem Blut stammen aus Sternen, die lange vor der Sonne gelebt haben.""")

T('Warum ist Fusion so schwierig?', """[[Animation fusionstemp]]

**Warum verschmelzen die Wasserstoffkerne in einem Glas Wasser nicht?**

[[Klick]]

Beide Kerne sind positiv geladen und stoßen einander ab. Erst wenn sie ganz nahe zusammenkommen, kann die Kernkraft sie packen. Dafür müssen sie extrem schnell sein, und das heißt: extrem heiß.

**Probier es aus:** Stell die Temperatur ein. Ab wie vielen Millionen Grad verschmelzen die Kerne?

[[Klick]]

Bei solchen Temperaturen werden alle Elektronen von den Kernen gerissen. Es entsteht ein **Plasma**, ein Gas aus Kernen und freien Elektronen.

> **Bedingungen für Kernfusion:**
> sehr hohe **Temperatur** (in einem Fusionsreaktor über 100 Millionen Grad),
> genügend hohe **Dichte** (viele Kerne auf engem Raum),
> lange genug **zusammenhalten** (Einschlusszeit).

**Und warum schafft es die Sonne mit „nur“ 15 Millionen Grad?**

[[Klick]]

Sie ist riesig und der Druck in ihrem Inneren ist gewaltig. Unter den unvorstellbar vielen Kernen verschmelzen immer wieder einige, auch wenn ein einzelner Kern dafür im Mittel Milliarden Jahre warten muss. Darum brennt die Sonne so langsam und so lange.""")

A('Übung 1: Fusion in der Sonne', ['kp-fusion-bed-luecke', 'kp-sonne-energie-mc', 'kp-stahl-mc'])

T('Fusion auf der Erde', """**Kein Gefäß hält 100 Millionen Grad aus. Wie kann man das Plasma trotzdem einsperren?**

[[Klick]]

Auf der Erde verwendet man nicht gewöhnlichen Wasserstoff, sondern seine schweren Isotope:

> **Fusion im Reaktor:** Deuterium + Tritium → Helium-4 + Neutron + 17,6 MeV
> Deuterium gibt es fast unbegrenzt im Meerwasser. Tritium kann man im Reaktor aus Lithium herstellen.

**Magnetischer Käfig (Tokamak):** Das Plasma besteht aus geladenen Teilchen. Riesige Magnetspulen zwingen sie auf Bahnen in einem ringförmigen Gefäß, ohne dass sie die Wand berühren. Der größte Versuchsreaktor, **ITER**, entsteht in Südfrankreich mit Beteiligung von 35 Staaten. Der Betrieb mit Deuterium und Tritium ist für Ende der 2030er-Jahre geplant.

**Laserfusion:** Ein pfefferkorngroßes Kügelchen aus Deuterium und Tritium wird von allen Seiten mit extrem starken Lasern beschossen und zusammengepresst. In den USA (National Ignition Facility) lieferte so ein Kügelchen 2022 zum ersten Mal mehr Fusionsenergie, als die Laser hineingesteckt hatten. Die Anlage selbst braucht aber noch viel mehr Strom, als die Fusion liefert.

> **Stand Ende 2026:** Fusion im Labor funktioniert, aber noch kein Fusionskraftwerk liefert Strom. Bis dahin wird es noch Jahrzehnte dauern.

**Die Vorteile wären groß:** Brennstoff fast unbegrenzt, kein CO₂, kein langlebiger Atommüll (nur die Reaktorwände werden radioaktiv) und keine Kettenreaktion, die außer Kontrolle geraten kann. Bei einer Störung kühlt das Plasma ab und die Fusion erlischt von selbst.""")

T('Spaltung und Fusion im Vergleich', """**Was ist besser: Kernspaltung oder Kernfusion?**

[[Klick]]

Beide gewinnen Energie aus Atomkernen, aber auf entgegengesetzten Wegen.

> | | Kernspaltung | Kernfusion |
> | Was passiert? | ein schwerer Kern zerplatzt in zwei mittelschwere | leichte Kerne verschmelzen zu einem schwereren |
> | Brennstoff | Uran-235 | Deuterium und Tritium |
> | Wo? | Kernkraftwerk, Atombombe | Sonne und Sterne, Versuchsreaktoren, Wasserstoffbombe |
> | Energie pro kg | sehr viel | rund viermal so viel |
> | Abfall | langlebiger Atommüll | kein langlebiger Atommüll |
> | Stand | seit den 1950er-Jahren in Betrieb | noch Forschung |

Beide liegen im [[Lernpfad: Bindungsenergie und Massendefekt]] am Bindungsenergiediagramm: Die Spaltung kommt von rechts ins Tal, die Fusion von links. Die Fusion fällt dabei viel tiefer.""")

A('Übung 2: Fusion auf der Erde', ['kp-tokamak-luecke', 'kp-fusion-vergleich-mc', 'kp-fusion-vorteile-mc', 'kp-spalt-fusion-zuord', 'kp-luecke'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Kernfusion | leichte Kerne verschmelzen zu einem schwereren, Energie wird frei |
> | Sonne | 15 Millionen Grad im Inneren, Wasserstoff → Helium, wird jede Sekunde 4 Millionen Tonnen leichter |
> | Bedingungen | sehr hohe Temperatur, hohe Dichte, lange genug zusammenhalten |
> | Plasma | so heiß, dass die Elektronen von den Kernen gerissen sind |
> | Reaktor | Deuterium + Tritium; Tokamak (Magnetkäfig, ITER) oder Laserfusion |
> | Stand | im Labor gelungen, noch kein Kraftwerk |

**Wir sind Sternenstaub:** Die Elemente in deinem Körper sind in Sternen durch Kernfusion entstanden.""")

# ---------------------------------------------------------------- 5. Radioaktivität und Strahlenschutz
radio, T, A = pfad()

T('Wie alt ist Ötzi?', """1991 entdeckten zwei Wanderer in den Ötztaler Alpen einen Toten im Eis. Zuerst dachte man an einen verunglückten Bergsteiger. Heute weiß man: Ötzi lebte vor rund **5300 Jahren**.

**Aber woher weiß man das so genau?** Ötzi hatte ja keinen Ausweis dabei.

[[Klick]]

Die Antwort steckt in seinen Atomkernen: Ein winziger Teil davon ist **radioaktiv** und wirkt wie eine Uhr, die seit seinem Tod läuft.

Entdeckt hat die Radioaktivität **Henri Becquerel** 1896 durch Zufall: Ein Uransalz, das in einer Schublade lag, schwärzte eine Fotoplatte, ganz ohne Licht. **Marie Curie** untersuchte das genauer, gab der Erscheinung ihren Namen und entdeckte die Elemente Polonium und Radium. Sie bekam dafür zwei Nobelpreise.

> **Radioaktivität:** Instabile Atomkerne wandeln sich von selbst in andere Kerne um und senden dabei Strahlung aus.

In diesem Lernpfad erfährst du, welche Strahlung aus dem Kern kommt, was die Halbwertszeit ist (und damit Ötzis Alter), wie die Strahlung auf den Körper wirkt und wie man sich schützt. Rechnen musst du kaum.""")

T('Was fliegt aus dem Kern?', """[[Animation zerfallsarten]]

**Was passiert, wenn ein radioaktiver Kern zerfällt?**

[[Klick]]

Er schleudert etwas heraus und wird dabei oft zu einem anderen Element. Probier die vier Möglichkeiten in der Animation aus.

> | Strahlung | Was fliegt weg? | Was passiert mit dem Kern? | Z | A |
> | α (Alpha) | Heliumkern: 2 Protonen + 2 Neutronen | ein anderes Element, 2 Plätze weiter vorne | − 2 | − 4 |
> | β⁻ (Beta-minus) | Elektron (und ein Antineutrino) | ein Neutron wird zum Proton | + 1 | gleich |
> | β⁺ (Beta-plus) | Positron (wie ein Elektron, aber positiv) und ein Neutrino | ein Proton wird zum Neutron | − 1 | gleich |
> | γ (Gamma) | energiereiche Strahlung wie Licht, nur viel stärker | nur Energie, das Element bleibt gleich | gleich | gleich |

**Beispiele:**
• Kohlenstoff-14 ist ein **β⁻-Strahler**: Aus 6 Protonen werden 7, aus Kohlenstoff wird Stickstoff-14.
• Radium-226 ist ein **α-Strahler**: Es wird zu Radon-222 (88 − 2 = 86 Protonen, 226 − 4 = 222 Nukleonen).
• Fluor-18 ist ein **β⁺-Strahler**. Man verwendet es in der Medizin für die PET-Untersuchung.

Beim β-Zerfall verwandelt die schwache Wechselwirkung im Kern ein Neutron in ein Proton oder umgekehrt. Dabei fliegt noch ein fast unsichtbares Teilchen mit weg: beim β⁻-Zerfall ein **Antineutrino**, beim β⁺-Zerfall ein **Neutrino**.

[[Bild betazerfall]]""")

A('Übung 1: Zerfallsarten', ['kp-strahlen-zuord', 'kp-zerfall-tab', 'kp-c14-luecke', 'kp-alpha-tab', 'kp-betaplus-mc'])

T('Wie weit kommt die Strahlung?', """[[Animation magnetfeld]]

**Wie kann man die drei Strahlungsarten auseinanderhalten?**

[[Klick]]

Man schickt sie durch ein Magnetfeld. Schalte es in der Animation ein.

• **α-Teilchen** sind positiv und schwer: Sie werden nur wenig abgelenkt.
• **β⁻-Teilchen** (Elektronen) sind negativ und sehr leicht: Sie werden stark in die andere Richtung abgelenkt.
• **γ-Strahlung** ist ungeladen: Sie fliegt geradeaus.

[[Animation abschirmung]]

**Kann ein Blatt Papier vor radioaktiver Strahlung schützen?**

[[Klick]]

Bei einer Strahlungsart schon! Probier aus, welche Strahlung wo hängen bleibt.

> | Strahlung | Reichweite in Luft | wird aufgehalten von |
> | α | wenige Zentimeter | einem Blatt Papier oder der obersten Hautschicht |
> | β | einige Meter | einigen Millimetern Aluminium oder Plexiglas |
> | γ | sehr weit | dicken Schichten aus Blei oder Beton (nur abgeschwächt, nie ganz) |

**Achtung, Ausnahme:** α-Strahlung ist von außen harmlos, weil schon die Haut sie aufhält. Gelangt ein α-Strahler aber in den Körper, zum Beispiel beim Einatmen, ist er besonders gefährlich.""")

A('Übung 2: Strahlung erkennen und abschirmen', ['kp-magnet-mc', 'kp-strahlung', 'kp-umwandlungen-zuord'])

T('Halbwertszeit: die Uhr im Atomkern', """[[Animation zerfall]]

**Wann zerfällt ein bestimmter C-14-Kern?** Morgen? In 10 000 Jahren?

[[Klick]]

Das kann niemand vorhersagen. Der Zerfall eines einzelnen Kerns ist **reiner Zufall**.

Bei sehr vielen Kernen gibt es aber eine feste Regel. Starte die Animation und schau, wie viele Kerne nach jeder Halbwertszeit noch übrig sind.

> **Halbwertszeit:** die Zeit, nach der die Hälfte der radioaktiven Kerne zerfallen ist.
> | Zeit | 1 Halbwertszeit | 2 Halbwertszeiten | 3 Halbwertszeiten |
> | noch übrig | die Hälfte | ein Viertel | ein Achtel |

Jeder radioaktive Stoff hat seine eigene Halbwertszeit:

| Stoff | Strahlung | Halbwertszeit | Bedeutung |
| Fluor-18 | β⁺ | 110 Minuten | PET-Untersuchung in der Medizin |
| Radon-222 | α | 3,8 Tage | radioaktives Gas aus dem Boden |
| Jod-131 | β⁻ | 8 Tage | entsteht im Reaktor, sammelt sich in der Schilddrüse |
| Cobalt-60 | β⁻ | 5,3 Jahre | Strahlentherapie, Sterilisation |
| Cäsium-137 | β⁻ | 30 Jahre | Tschernobyl-Cäsium in Pilzen und Wild |
| Kohlenstoff-14 | β⁻ | 5730 Jahre | Altersbestimmung |
| Plutonium-239 | α | 24 100 Jahre | Atommüll, Kernwaffen |
| Uran-238 | α | 4,5 Milliarden Jahre | natürliches Uran im Boden |

> **Aktivität:** Zahl der Zerfälle pro Sekunde, gemessen in **Becquerel (Bq)**. 1 Bq = 1 Zerfall pro Sekunde.
> Kurze Halbwertszeit: strahlt stark, ist aber bald „verbraucht“. Lange Halbwertszeit: strahlt schwach, dafür sehr lange.

Auch dein eigener Körper ist radioaktiv: rund **8000 Bq**, vor allem durch Kalium-40 und Kohlenstoff-14 aus der Nahrung. Wie man mit der Halbwertszeit genau rechnet (Zerfallsgesetz), lernst du in Mathematik bei den Exponentialfunktionen.""")

A('Übung 3: Halbwertszeit und Aktivität', ['kp-zufall', 'kp-rest', 'kp-kurz-lang-mc', 'kp-aktivitaet-mc', 'kp-halbwert-klick', 'kp-halbwert-graph'])

g_c14 = {'x': 't in Jahren', 'y': 'C-14 in %', 'xmax': 25000, 'ymax': 100, 'xstep': 5000, 'ystep': 25, 'kurven': [{'f': '100*0.5^(x/5730)'}],
  'marken': [{'x': 5730, 'y': 50, 't': 'die Hälfte', 'pos': 'or'}, {'x': 11460, 'y': 25, 't': 'ein Viertel', 'pos': 'or'}, {'x': 17190, 'y': 12.5, 't': 'ein Achtel', 'pos': 'or'}],
  'unter': 'So nimmt das C-14 nach dem Tod eines Lebewesens ab: alle 5730 Jahre auf die Hälfte.'}

T('Die C-14-Methode: Ötzis Alter', """[[Grafik 1]]

**Jetzt zurück zu Ötzi.** In der Luft entsteht ständig neues C-14. Pflanzen nehmen es auf, Tiere und Menschen essen die Pflanzen. Solange ein Lebewesen lebt, ist in ihm immer gleich viel C-14.

Nach dem Tod kommt kein neues C-14 mehr dazu. Das vorhandene zerfällt: alle 5730 Jahre auf die Hälfte. Ab dann läuft die Uhr.

Seit Ötzis Tod sind etwa 5300 Jahre vergangen, also noch nicht ganz eine Halbwertszeit. Darum ist noch **etwas mehr als die Hälfte** seines C-14 übrig. Forscher:innen messen, wie viel C-14 noch da ist, und lesen daraus das Alter ab.

> **C-14-Methode (Radiokarbonmethode):** Aus dem Rest an C-14 in einem Fund aus Holz, Knochen oder Stoff bestimmt man, wie lange das Lebewesen schon tot ist. Sie funktioniert bis etwa 50 000 Jahre.

**Cäsium aus Tschernobyl:** Beim Reaktorunfall 1986 fiel Cäsium-137 auch auf österreichische Wälder und Wiesen. Seine Halbwertszeit ist 30 Jahre. 40 Jahre später ist noch rund **40 %** davon da. Pilze sammeln es an, und Wildschweine fressen diese Pilze.""", [g_c14])

A('Übung 4: Altersbestimmung', ['kp-oetzi-klick', 'kp-alter', 'kp-tscherno-tab', 'kp-dino-mc'])

T('Wie wirkt Strahlung auf den Körper?', """**Warum ist radioaktive Strahlung gefährlich?**

[[Klick]]

Sie schlägt in den Zellen Elektronen aus Atomen und Molekülen heraus und zerstört chemische Bindungen. Am schlimmsten sind Schäden an der Erbsubstanz **DNA**. Viele Schäden kann die Zelle reparieren, aber nicht alle.

• **Strahlenkrankheit:** Nach einer sehr hohen Dosis in kurzer Zeit (ab etwa 1 Sv) wird man krank: Übelkeit, Haarausfall, Blutbildung gestört. Ab etwa 5 Sv ist sie oft tödlich. Je höher die Dosis, desto schwerer die Krankheit.
• **Spätschäden** (Krebs, Erbschäden): Sie können schon bei kleinen Dosen auftreten. Die Dosis bestimmt hier nicht, wie schwer die Krankheit ist, sondern **wie wahrscheinlich** sie ist.

> **Energiedosis:** D = [[E | m]], gemessen in **Gray (Gy)**: die Strahlungsenergie, die 1 kg Körper aufnimmt.
> **Äquivalentdosis:** H = q · D, gemessen in **Sievert (Sv)**: berücksichtigt, wie schädlich die Strahlungsart ist.
> Qualitätsfaktor q: β und γ q = 1, α q = 20. Im Alltag rechnet man in Millisievert (1 mSv = 0,001 Sv).

[[Animation ionisation]]

**Probier es aus:** Starte nacheinander α-, β- und γ-Strahlung. Was ist jedes Mal gleich, was ist anders?

[[Klick]]

Gleich ist die Zahl der Ionisationen, denn die Energiedosis ist gleich. Aber α-Strahlung gibt ihre ganze Energie auf einem winzigen Stück Gewebe ab. Die Ionisationen liegen so dicht, dass die DNA oft an beiden Strängen bricht. Das kann die Zelle schwer reparieren. Darum schädigt α-Strahlung bei gleicher Energiedosis rund 20-mal so stark.

**Erstaunlich:** Eine tödliche Dosis von 5 Gy sind bei 70 kg Körpermasse nur 350 J. So viel Energie nimmt man mit einem Schluck warmem Tee auf! Gefährlich ist nicht die Energiemenge, sondern dass die Strahlung gezielt einzelne Moleküle zerstört.""")

T('Strahlung im Alltag und Strahlenschutz', """**Wie viel Strahlung bekommst du ohnehin jedes Jahr ab?**

[[Klick]]

In Österreich sind es im Mittel rund **6 mSv pro Jahr**:
• **natürliche Strahlung**, etwa 4,3 mSv: Mehr als zwei Drittel davon (rund 3 mSv) kommen vom **Radon**, einem radioaktiven Gas aus dem Uran im Boden. Es steigt durch Ritzen in Keller und Erdgeschoß, besonders in Granitgebieten wie dem **Mühlviertel** und dem Waldviertel. Dazu kommen Strahlung aus dem Weltall (im Flugzeug und auf Bergen stärker), aus dem Gestein und aus der Nahrung.
• **Medizin**, etwa 1,7 mSv: vor allem Computertomografie (CT) und Röntgen. Tschernobyl trägt heute weniger als 0,01 mSv bei.

[[Bild strahlenbelastung]]

Ältere Bücher nennen 4,5 mSv. Seit 2021 wird die Dosis durch Radon mit neuen Daten berechnet: Sie ist doppelt so hoch wie früher angegeben (3 statt 1,5 mSv).

| Strahlenbelastung | Äquivalentdosis |
| Röntgenbild der Lunge | 0,02 mSv |
| Flug Wien – New York | etwa 0,05 mSv |
| Grenzwert für zusätzliche Belastung der Bevölkerung | 1 mSv pro Jahr |
| mittlere Belastung in Österreich | rund 6 mSv pro Jahr |
| CT des Bauchraums | etwa 10 mSv |
| Grenzwert für Menschen, die beruflich mit Strahlung arbeiten | 20 mSv pro Jahr |
| akute Strahlenkrankheit | ab etwa 1000 mSv |

> **Regeln des Strahlenschutzes:**
> **Abstand halten:** Strahlt eine kleine Quelle gleichmäßig in alle Richtungen, trifft bei doppeltem Abstand nur noch ein Viertel der Strahlung.
> **Abschirmen:** Papier gegen α, Aluminium gegen β, Blei und Beton gegen γ.
> **Aufenthaltsdauer kurz halten:** Die Dosis wächst mit der Zeit.
> **Nicht aufnehmen:** Radioaktive Stoffe nicht einatmen, essen oder trinken.

Gegen Radon hilft regelmäßiges **Lüften** und ein dichter Keller. **Jodtabletten** bei einem Reaktorunfall füllen die Schilddrüse mit normalem Jod, damit sie das radioaktive Jod-131 nicht mehr aufnimmt.

**Strahlung kann auch nützen:** Strahlentherapie gegen Tumore, Sterilisieren von Verbandsmaterial, PET-Untersuchung mit Fluor-18, Altersbestimmung und Prüfen von Schweißnähten.""")

A('Übung 5: Wirkung und Strahlenschutz', ['kp-strahlenkrankheit-luecke', 'kp-dosis-tab', 'kp-radon-mc', 'kp-abstand-mc', 'kp-schutz', 'kp-jod-mc', 'kp-lebensmittel-mc'])

T('Das Wichtigste auf einen Blick', """> | Begriff | Das Wichtigste |
> | Radioaktivität | instabile Kerne wandeln sich von selbst um und senden Strahlung aus |
> | α-Strahlung | Heliumkerne; Papier hält sie auf; im Körper sehr gefährlich |
> | β-Strahlung | β⁻: Elektronen (Neutron → Proton), β⁺: Positronen (Proton → Neutron); Aluminium hält sie auf |
> | γ-Strahlung | energiereiche Strahlung; Blei oder Beton schwächen sie ab |
> | Halbwertszeit | Zeit, nach der die Hälfte der Kerne zerfallen ist |
> | Aktivität | Zerfälle pro Sekunde in Becquerel (Bq) |
> | Dosis | Energiedosis in Gray, Äquivalentdosis in Sievert; Österreich rund 6 mSv pro Jahr, am meisten durch Radon |
> | Strahlenschutz | Abstand, Abschirmen, kurze Aufenthaltsdauer, nicht aufnehmen |

**Ötzi in drei Sätzen:** Nach seinem Tod hat Ötzi kein neues C-14 mehr aufgenommen. Das vorhandene C-14 zerfällt mit einer Halbwertszeit von rund 5700 Jahren. In seinen Knochen ist noch etwas mehr als die Hälfte davon übrig, also ist er etwas jünger als 5700 Jahre: rund 5300 Jahre.""")

v = [
 {'id': 'v-ph2-atomkern', 'm': 2, 'v': 5, 'neu': 'Fassung 5: Neuer Schritt „Die vier Grundkräfte“ (bisher in „Kräfte im Alltag“). Fassung 4: Folie „Ein Schuss auf eine Goldfolie“: erst Bild Rosinenkuchenmodell, dann Bild vom Versuchsaufbau und die Erwartung, die Animation erst danach. Fassung 3: Kernkraft-Animation maßstäblich mit dem Wirkungsbereich als grünem Kreis; Abstoßung zweier Protonen, die sich berühren: rund 80 N. Fassung 2: Präsentation: Die Lösung kommt erst per Klick, die Schreibfläche steht zwischen Frage und Lösung.', 'titel': 'Der Atomkern',
  'beschr': 'Rutherfords Streuversuch, Protonen und Neutronen, Isotope, die Kernkraft, die vier Grundkräfte und welche Kerne stabil sind. Mit drei Animationen. Etwa 40 Minuten.',
  'schritte': atomkern},
 {'id': 'v-ph2-bindung', 'm': 2, 'v': 4, 'neu': 'Fassung 4: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 3: Neue Frage „Warum ist der Unterschied so groß?“: Chemie spielt sich nur in der Atomhülle ab, die Kerne bleiben unverändert; Kernreaktionen verändern den Kern. Fassung 2: Präsentation: Die Lösung kommt erst per Klick, die Schreibfläche steht zwischen Frage und Lösung.', 'titel': 'Bindungsenergie und Massendefekt',
  'beschr': 'Warum ein Kern weniger wiegt als seine Teile, E = m · c² und das Bindungsenergiediagramm: zwei Wege zur Kernenergie. Etwa 35 Minuten.',
  'schritte': bindung},
 {'id': 'v-ph2-spaltung', 'm': 2, 'v': 4, 'neu': 'Fassung 4: Wärme und Energie genauer formuliert. Fassung 3: Die Kettenreaktion zeigt jetzt den Moderator (Wasser bremst die schnellen Neutronen) und Steuerstäbe zum Einfahren von 0 bis 100 %, mit automatischer Regelung und Verlauf der Spaltungen pro Sekunde. Fassung 2: Präsentation: Die Lösung kommt erst per Klick, die Schreibfläche steht zwischen Frage und Lösung.', 'titel': 'Kernspaltung',
  'beschr': 'Von Zwentendorf über die Entdeckung der Kernspaltung und die Kettenreaktion bis zum Kernkraftwerk, zu Unfällen und zur Atombombe. Mit drei Animationen. Etwa 45 Minuten.',
  'schritte': spaltung},
 {'id': 'v-ph2-fusion', 'm': 2, 'v': 2, 'neu': 'Fassung 2: Präsentation: Die Lösung kommt erst per Klick, die Schreibfläche steht zwischen Frage und Lösung.', 'titel': 'Kernfusion',
  'beschr': 'Was in der Sonne brennt, warum Fusion so heiß sein muss, Tokamak und Laserfusion, Vergleich mit der Kernspaltung. Mit zwei Animationen. Etwa 35 Minuten.',
  'schritte': fusion},
 {'id': 'v-ph2-radioaktivitaet', 'm': 2, 'v': 3, 'neu': 'Fassung 3: β-Zerfall als Teilchenbild (n → p + e⁻ + Antineutrino, p → n + e⁺ + Neutrino), auch in der Animation; Kerne räumlich; Animation „Strahlenwirkung“ (α, β, γ bei gleicher Energiedosis); Bild zur Strahlenbelastung mit den aktuellen Werten für Österreich (rund 6 mSv, Radon seit 2021 neu berechnet); Abstandsregel mit Voraussetzung (Quelle strahlt gleichmäßig in alle Richtungen). Fassung 2: Präsentation: Die Lösung kommt erst per Klick, die Schreibfläche steht zwischen Frage und Lösung.', 'titel': 'Radioaktivität und Strahlenschutz',
  'beschr': 'Wie alt ist Ötzi? α-, β- und γ-Strahlung, Halbwertszeit und C-14-Methode, Wirkung auf den Körper, Strahlung im Alltag und Strahlenschutz. Mit vier Animationen, ohne Zerfallsgesetz. Etwa 60 Minuten.',
  'schritte': radio},
]
# Aufgabenpakete (Hausübung) zu den Kernphysik-Lernpfaden, Johannes 25.12.2026, 23:03: „jeder von uns erstellte Lernpfad ein passendes Übungspaket“.
# Die Aufgaben stehen in tools/physik_kp_pakete.js (build_physik.py hängt sie an die Aufgabenbank an).
PKV = 1
PKNEU = 'Fassung 1: Hausübung für etwa eine Woche, zuerst leichte Aufgaben, dann Verstehen, Abschätzen und Anwenden.'
PAKETE = []
for _kurz, _titel, _ids in [
  ('atomkern', 'Der Atomkern', ['kp-pk-ak-aufbau', 'kp-pk-ak-begriffe', 'kp-pk-ak-isotop', 'kp-pk-ak-kraefte', 'kp-pk-ak-groesse', 'kp-pk-ak-elektronen', 'kp-pk-ak-dichte']),
  ('bindung', 'Bindungsenergie und Massendefekt', ['kp-pk-bi-luecke', 'kp-pk-bi-einstein', 'kp-pk-bi-deuterium', 'kp-pk-bi-kurve', 'kp-pk-bi-kohle', 'kp-pk-bi-sonne']),
  ('spaltung', 'Kernspaltung', ['kp-pk-sp-gleichung', 'kp-pk-sp-moderator', 'kp-pk-sp-anreichern', 'kp-pk-sp-neutronen', 'kp-pk-sp-kritisch', 'kp-pk-sp-leistung', 'kp-pk-sp-wirkungsgrad']),
  ('fusion', 'Kernfusion', ['kp-pk-fu-gleichung', 'kp-pk-fu-sonne', 'kp-pk-fu-begriffe', 'kp-pk-fu-energie', 'kp-pk-fu-heiss', 'kp-pk-fu-brennstoff', 'kp-pk-fu-kraftwerk']),
  ('radioaktivitaet', 'Radioaktivität und Strahlenschutz', ['kp-pk-ra-zerfall', 'kp-pk-ra-abschirmung', 'kp-pk-ra-technetium', 'kp-pk-ra-halbwert', 'kp-pk-ra-c14', 'kp-pk-ra-innen', 'kp-pk-ra-ct'])]:
    PAKETE.append({'id': 'pk-ph2-' + _kurz, 'm': 2, 'v': PKV, 'neu': PKNEU, 'titel': 'Übung: ' + _titel,
                   'beschr': 'Passt zum Lernpfad „' + _titel + '“. Hausübung für etwa eine Woche: zuerst leichte Aufgaben zum Einstieg, dann Aufgaben zum Verstehen, Abschätzen und Anwenden.', 'aufgaben': _ids})
# Alle weiteren Physik-Lernpfade (Modul 1 und Modul 2 außer Kernphysik, 30.12.2026) stehen in physik_pfade_m1.py und physik_pfade_m2.py.
# Ihre Aufgaben liegen in tools/physik_m1.js und tools/physik_m2.js (build_physik.py hängt sie an die Aufgabenbank an).
import sys as _sys
_sys.path.insert(0, str(pathlib.Path(__file__).parent))
import physik_pfade_m1 as _m1, physik_pfade_m2 as _m2
v += _m1.PFADE + _m2.PFADE
PAKETE += _m1.PAKETE + _m2.PAKETE
# Unterstufe (2. bis 4. Klasse, AHS und Mittelschule, ab 01.01.2027): physik_pfade_u2.py bis _u4.py, Aufgaben in physik_u2.js bis _u4.js
import physik_pfade_u as _u
v += _u.PFADE
PAKETE += _u.PAKETE
# AHS-Oberstufe (Tagesschule, 02.01.2027): eigene Lernpfade v-po-… in physik_pfade_o_*.py, Plan je Klasse in oberstufe.js
import physik_pfade_o as _o
v += _o.PFADE
PAKETE += _o.PAKETE
_o.pruefen([x['id'] for x in v])
_ids = [x['id'] for x in v] + [x['id'] for x in PAKETE]
assert len(_ids) == len(set(_ids)), 'doppelte id: ' + str([i for i in _ids if _ids.count(i) > 1])
pathlib.Path(__file__).with_name('physik_pakete.js').write_text(json.dumps(PAKETE, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
ziel = pathlib.Path(__file__).with_name('physik_pfade.js')
ziel.write_text('/* Fertige Lernpfade (Vorlagen) für Physik. Nicht von Hand ändern: erzeugt von tools/physik_pfade_gen.py */\n' + json.dumps(v, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('ok', [(p['titel'], len(p['schritte'])) for p in v])
