/* Fertige Lernpfade (Vorlagen) für Physik. Nicht von Hand ändern: erzeugt von tools/physik_pfade_gen.py */
[
 {
  "id": "v-ph2-atomkern",
  "m": 2,
  "v": 5,
  "neu": "Fassung 5: Neuer Schritt „Die vier Grundkräfte“ (bisher in „Kräfte im Alltag“). Fassung 4: Folie „Ein Schuss auf eine Goldfolie“: erst Bild Rosinenkuchenmodell, dann Bild vom Versuchsaufbau und die Erwartung, die Animation erst danach. Fassung 3: Kernkraft-Animation maßstäblich mit dem Wirkungsbereich als grünem Kreis; Abstoßung zweier Protonen, die sich berühren: rund 80 N. Fassung 2: Präsentation: Die Lösung kommt erst per Klick, die Schreibfläche steht zwischen Frage und Lösung.",
  "titel": "Der Atomkern",
  "beschr": "Rutherfords Streuversuch, Protonen und Neutronen, Isotope, die Kernkraft, die vier Grundkräfte und welche Kerne stabil sind. Mit drei Animationen. Etwa 40 Minuten.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Ein Schuss auf eine Goldfolie",
    "text": "**Wie sieht ein Atom innen aus?** Ist es massiv wie eine Billardkugel?\n\n[[Klick]]\n\n[[Bild rosinenkuchen]]\n\nUm 1900 stellte man es sich wie einen **Rosinenkuchen** vor: eine gleichmäßig verteilte, positiv geladene Masse, in der die negativen Elektronen stecken wie Rosinen (Modell von Thomson).\n\n[[Klick]]\n\n[[Bild rutherford_aufbau]]\n\nErnest Rutherford wollte das 1909 bis 1911 mit Hans Geiger und Ernest Marsden prüfen. Sie schossen **α-Teilchen** (kleine, schnelle, positiv geladene Teilchen) auf eine hauchdünne **Goldfolie**. Wo ein α-Teilchen auf den Leuchtschirm traf, blitzte er kurz auf.\n\n**Was erwartest du nach dem Rosinenkuchenmodell?** Wohin fliegen die α-Teilchen?\n\n[[Klick]]\n\n**Erwartung:** Alle α-Teilchen fliegen fast ungestört durch, so wie eine Gewehrkugel durch einen Kuchen.\n\n[[Klick]]\n\n[[Animation rutherford]]\n\n**Probier es aus:** Stell zuerst „Erwartung: Rosinenkuchen“ ein, dann „Wirklichkeit: Atomkern“. Wie viele Teilchen prallen zurück?\n\n[[Klick]]\n\n**Beobachtung:** Fast alle flogen tatsächlich geradeaus. Aber ganz wenige wurden stark abgelenkt, einige prallten sogar zurück! Rutherford war verblüfft: als ob eine Kanonenkugel von einem Blatt Papier abprallt.\n\n> **Atommodell von Rutherford:** Das Atom ist fast leer.\n> Fast die ganze Masse und die ganze positive Ladung sitzen in einem winzigen **Atomkern** in der Mitte.\n> In der **Atomhülle** rundherum bewegen sich die negativen **Elektronen**.\n\nWie klein der Kern ist: Wäre ein Atom so groß wie ein Fußballstadion, dann wäre der Kern ein Sandkorn am Anstoßpunkt. Der Kern ist rund **100 000-mal kleiner** als das Atom.\n\nRutherfords Idee wird bis heute verwendet: Am CERN in Genf schießt man Teilchen aufeinander und schließt aus ihren Bahnen auf das Innere. So weiß man heute, dass Protonen und Neutronen selbst aus noch kleineren Teilchen bestehen, den **Quarks**."
   },
   {
    "typ": "text",
    "titel": "Protonen und Neutronen",
    "text": "[[Animation kern]]\n\n**Warum ist Gold Gold und Blei Blei?** Beide sind schwere Metalle, und doch sind sie ganz verschieden.\n\n[[Klick]]\n\nDen Unterschied macht der Atomkern.\n\nDer Kern besteht aus zwei Sorten von Teilchen: **Protonen** (positiv geladen) und **Neutronen** (ohne Ladung). Beide sind fast gleich schwer. Zusammen heißen sie **Nukleonen**, also Kernteilchen.\n\n> **Protonenzahl Z:** legt das Element fest (Gold hat 79 Protonen, Blei 82).\n> **Neutronenzahl N:** Zahl der Neutronen\n> **Massenzahl A = Z + N:** Zahl aller Nukleonen\n> **Schreibweise:** ²³⁵₉₂U heißt Uran-235: oben die Massenzahl A = 235, unten die Protonenzahl Z = 92, also N = 235 − 92 = 143 Neutronen.\n\n**Probier es im Kernbaukasten aus:** Mach aus C-12 ein C-14. Gib dann ein Proton dazu. Was wird aus dem Kohlenstoff?\n\n[[Klick]]\n\nKerne desselben Elements können verschieden viele Neutronen haben. Sie heißen **Isotope**. Chemisch verhalten sie sich gleich, nur ihre Masse ist verschieden, und manche sind radioaktiv.\n\n| Element | Isotope | Bemerkung |\n| Wasserstoff | ¹H, ²H (Deuterium), ³H (Tritium) | Deuterium und Tritium braucht man für die Kernfusion |\n| Kohlenstoff | C-12, C-13, C-14 | C-14 ist radioaktiv und verrät das Alter von Funden |\n| Uran | U-235, U-238 | U-235 lässt sich spalten (Kernkraftwerk) |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Rutherford und der Aufbau des Kerns",
    "aufgaben": [
     "kp-ruth-mc",
     "kp-ruth-luecke",
     "kp-aufbau-tab",
     "kp-schreibweise-tab",
     "kp-isotope",
     "kp-wasserstoff-zuord"
    ]
   },
   {
    "typ": "text",
    "titel": "Was hält den Kern zusammen?",
    "text": "[[Animation kernkraft]]\n\nIm Urankern sitzen 92 Protonen dicht gedrängt. Gleiche Ladungen stoßen einander ab. **Warum fliegt der Kern nicht auseinander?**\n\n[[Klick]]\n\nDie Abstoßung ist gewaltig: Zwei Protonen, die sich im Kern berühren (ihre Mittelpunkte sind etwa 1,7 · 10⁻¹⁵ m voneinander entfernt), drücken einander mit rund **80 N** weg. So stark zieht die Erde an einem Koffer mit 8 kg, und das bei winzigen Teilchen!\n\nEs muss also eine noch stärkere Anziehung geben: die **Kernkraft** (starke Wechselwirkung). Sie zieht Protonen und Neutronen gleich stark an, reicht aber nur bis zum nächsten Nachbarn, also etwa 2 · 10⁻¹⁵ m weit.\n\n**Probier es aus:** Zieh die beiden Protonen mit dem Regler langsam auseinander. Ab welchem Abstand ist die Kernkraft weg? Was bleibt übrig? Vergleiche dann mit „Proton – Neutron“.\n\n[[Klick]]\n\nSobald sich die grünen Bereiche nicht mehr überschneiden (ab etwa 2 · 10⁻¹⁵ m), ist die Kernkraft weg. Zwischen zwei Protonen bleibt die elektrische Abstoßung übrig, zwischen Proton und Neutron wirkt dann gar keine Kraft mehr. Die Kernkraft wirkt also nur zwischen Nukleonen, die sich fast berühren.\n\n> | Kraft | wirkt zwischen | Reichweite | Rolle im Atomkern |\n> | Kernkraft (starke Wechselwirkung) | allen Nukleonen | nur bis zum Nachbarn | hält den Kern zusammen |\n> | elektrische Kraft | Ladungen | sehr weit | stößt die Protonen ab |\n"
   },
   {
    "typ": "text",
    "titel": "Die vier Grundkräfte",
    "text": "**Seilziehen, Kühlschrankmagnet, Fahrradbremse, Sprungfeder, Regentropfen: Wie viele verschiedene Kräfte gibt es in der Natur?** Was glaubst du?\n\n[[Klick]]\n\nNur **vier**. Zwei kennst du aus dem Alltag, zwei wirken nur auf winzigen Entfernungen im Atomkern.\n\n> **Die vier Grundkräfte:**\n> | Grundkraft | Reichweite | zuständig für |\n> | Gravitation | [[+]] unbegrenzt | [[+]] Gewicht, Planeten, Gezeiten |\n> | elektromagnetische Kraft | [[+]] unbegrenzt | [[+]] Atome, Chemie, Licht, Magnete |\n> | starke Kraft (Kernkraft) | [[+]] nur bis zum Nachbarn im Kern | [[+]] Zusammenhalt des Atomkerns |\n> | schwache Kraft | [[+]] noch kürzer | [[+]] β-Zerfall, Fusion in der Sonne |\n\n[[Klick]]\n\n**Wohin gehören Seilziehen, Bremse und Sprungfeder?**\n\n[[Klick]]\n\nZur **elektromagnetischen Kraft**. Wenn du etwas berührst, ziehst oder drückst, wirken Kräfte zwischen den Elektronenhüllen der Atome. Vom Regentropfen bleibt nur sein Gewicht: Gravitation.\n\n[[Klick]]\n\n**Zwei Protonen stoßen einander elektrisch rund 10³⁶-mal so stark ab, wie sie einander durch die Gravitation anziehen. Warum spüren wir trotzdem vor allem die Gravitation?**\n\n[[Klick]]\n\nWeil sich Plus und Minus fast überall ausgleichen. Massen gleichen sich nie aus, und die Erde hat sehr viel davon.\n\nDie schwache Kraft (auch: schwache Wechselwirkung) lernst du im [[Lernpfad: Radioaktivität und Strahlenschutz]] beim β-Zerfall kennen."
   },
   {
    "typ": "text",
    "titel": "Welche Kerne sind stabil?",
    "text": "[[Grafik 1]]\n\n**Kann man beliebig viele Neutronen in einen Kern stopfen?**\n\n[[Klick]]\n\nNein. Man kennt über 3000 verschiedene Kernsorten, aber nur rund **250** davon sind stabil. Alle anderen sind **radioaktiv**: Sie wandeln sich früher oder später von selbst um.\n\nIn der Grafik ist jeder stabile Kern ein Punkt. Bei leichten Kernen liegen die Punkte auf der Linie N = Z: gleich viele Neutronen wie Protonen, zum Beispiel C-12 mit 6 und 6.\n\nJe mehr Protonen ein Kern hat, desto stärker stoßen sie einander ab. Neutronen helfen: Sie ziehen über die Kernkraft mit an, stoßen aber nicht ab. Darum biegt das Band nach oben: Blei-208 hat 82 Protonen und schon 126 Neutronen.\n\n> **Leichte Kerne** sind stabil, wenn sie etwa gleich viele Neutronen wie Protonen haben.\n> **Schwere Kerne** brauchen einen **Neutronenüberschuss**.\n> Ab 83 Protonen ist **kein Kern mehr stabil**, alle sind radioaktiv (zum Beispiel Uran).\n> Kerne mit zu vielen oder zu wenigen Neutronen sind radioaktiv.",
    "graphs": [
     {
      "x": "Protonenzahl Z",
      "y": "Neutronenzahl N",
      "xmax": 100,
      "ymax": 150,
      "xstep": 20,
      "ystep": 25,
      "kurven": [
       {
        "f": "x",
        "von": 0,
        "bis": 100,
        "name": "N = Z",
        "strich": "7 5",
        "farbe": "#888888"
       },
       {
        "p": [
         [
          1,
          1
         ],
         [
          2,
          2
         ],
         [
          3,
          3
         ],
         [
          4,
          4
         ],
         [
          5,
          5
         ],
         [
          6,
          6
         ],
         [
          7,
          7
         ],
         [
          8,
          8
         ],
         [
          9,
          10
         ],
         [
          10,
          10
         ],
         [
          10,
          11
         ],
         [
          10,
          12
         ],
         [
          11,
          12
         ],
         [
          12,
          12
         ],
         [
          12,
          13
         ],
         [
          12,
          14
         ],
         [
          13,
          14
         ],
         [
          14,
          14
         ],
         [
          14,
          15
         ],
         [
          14,
          16
         ],
         [
          15,
          16
         ],
         [
          16,
          16
         ],
         [
          16,
          18
         ],
         [
          17,
          19
         ],
         [
          18,
          18
         ],
         [
          18,
          20
         ],
         [
          18,
          22
         ],
         [
          19,
          21
         ],
         [
          20,
          20
         ],
         [
          20,
          22
         ],
         [
          20,
          23
         ],
         [
          20,
          24
         ],
         [
          21,
          24
         ],
         [
          22,
          22
         ],
         [
          22,
          24
         ],
         [
          22,
          25
         ],
         [
          22,
          26
         ],
         [
          23,
          26
         ],
         [
          24,
          26
         ],
         [
          24,
          28
         ],
         [
          24,
          30
         ],
         [
          25,
          29
         ],
         [
          26,
          28
         ],
         [
          26,
          30
         ],
         [
          26,
          32
         ],
         [
          27,
          32
         ],
         [
          28,
          30
         ],
         [
          28,
          32
         ],
         [
          28,
          33
         ],
         [
          28,
          34
         ],
         [
          29,
          34
         ],
         [
          30,
          34
         ],
         [
          30,
          36
         ],
         [
          30,
          38
         ],
         [
          31,
          37
         ],
         [
          32,
          36
         ],
         [
          32,
          38
         ],
         [
          32,
          39
         ],
         [
          32,
          40
         ],
         [
          33,
          40
         ],
         [
          34,
          38
         ],
         [
          34,
          40
         ],
         [
          34,
          41
         ],
         [
          34,
          42
         ],
         [
          34,
          44
         ],
         [
          35,
          43
         ],
         [
          36,
          42
         ],
         [
          36,
          44
         ],
         [
          36,
          46
         ],
         [
          37,
          46
         ],
         [
          38,
          44
         ],
         [
          38,
          46
         ],
         [
          38,
          47
         ],
         [
          38,
          48
         ],
         [
          38,
          50
         ],
         [
          39,
          49
         ],
         [
          40,
          48
         ],
         [
          40,
          50
         ],
         [
          40,
          52
         ],
         [
          41,
          52
         ],
         [
          42,
          50
         ],
         [
          42,
          52
         ],
         [
          42,
          53
         ],
         [
          42,
          54
         ],
         [
          42,
          56
         ],
         [
          44,
          54
         ],
         [
          44,
          56
         ],
         [
          44,
          58
         ],
         [
          45,
          58
         ],
         [
          46,
          56
         ],
         [
          46,
          58
         ],
         [
          46,
          60
         ],
         [
          46,
          62
         ],
         [
          47,
          61
         ],
         [
          48,
          60
         ],
         [
          48,
          62
         ],
         [
          48,
          63
         ],
         [
          48,
          64
         ],
         [
          48,
          66
         ],
         [
          49,
          64
         ],
         [
          50,
          62
         ],
         [
          50,
          64
         ],
         [
          50,
          66
         ],
         [
          50,
          68
         ],
         [
          51,
          68
         ],
         [
          52,
          66
         ],
         [
          52,
          68
         ],
         [
          52,
          69
         ],
         [
          52,
          70
         ],
         [
          52,
          72
         ],
         [
          53,
          71
         ],
         [
          54,
          70
         ],
         [
          54,
          72
         ],
         [
          54,
          73
         ],
         [
          54,
          74
         ],
         [
          54,
          76
         ],
         [
          55,
          74
         ],
         [
          56,
          72
         ],
         [
          56,
          74
         ],
         [
          56,
          76
         ],
         [
          56,
          78
         ],
         [
          57,
          78
         ],
         [
          58,
          76
         ],
         [
          58,
          78
         ],
         [
          58,
          80
         ],
         [
          58,
          82
         ],
         [
          59,
          81
         ],
         [
          60,
          80
         ],
         [
          60,
          82
         ],
         [
          60,
          83
         ],
         [
          60,
          84
         ],
         [
          60,
          86
         ],
         [
          62,
          84
         ],
         [
          62,
          86
         ],
         [
          62,
          87
         ],
         [
          62,
          88
         ],
         [
          62,
          90
         ],
         [
          63,
          88
         ],
         [
          64,
          86
         ],
         [
          64,
          88
         ],
         [
          64,
          90
         ],
         [
          64,
          92
         ],
         [
          65,
          92
         ],
         [
          66,
          90
         ],
         [
          66,
          92
         ],
         [
          66,
          94
         ],
         [
          66,
          96
         ],
         [
          67,
          96
         ],
         [
          68,
          94
         ],
         [
          68,
          96
         ],
         [
          68,
          98
         ],
         [
          68,
          100
         ],
         [
          69,
          99
         ],
         [
          70,
          98
         ],
         [
          70,
          100
         ],
         [
          70,
          101
         ],
         [
          70,
          102
         ],
         [
          70,
          104
         ],
         [
          71,
          103
         ],
         [
          72,
          102
         ],
         [
          72,
          104
         ],
         [
          72,
          105
         ],
         [
          72,
          106
         ],
         [
          72,
          108
         ],
         [
          73,
          107
         ],
         [
          74,
          106
         ],
         [
          74,
          108
         ],
         [
          74,
          109
         ],
         [
          74,
          110
         ],
         [
          74,
          112
         ],
         [
          75,
          111
         ],
         [
          76,
          110
         ],
         [
          76,
          112
         ],
         [
          76,
          113
         ],
         [
          76,
          114
         ],
         [
          76,
          116
         ],
         [
          77,
          115
         ],
         [
          78,
          114
         ],
         [
          78,
          116
         ],
         [
          78,
          117
         ],
         [
          78,
          118
         ],
         [
          78,
          120
         ],
         [
          79,
          119
         ],
         [
          80,
          118
         ],
         [
          80,
          120
         ],
         [
          80,
          121
         ],
         [
          80,
          122
         ],
         [
          80,
          124
         ],
         [
          81,
          123
         ],
         [
          82,
          122
         ],
         [
          82,
          124
         ],
         [
          82,
          125
         ],
         [
          82,
          126
         ],
         [
          82,
          128
         ]
        ],
        "nur": true,
        "r": 2.6,
        "farbe": "#1e8449"
       }
      ],
      "marken": [
       {
        "x": 6,
        "y": 6,
        "t": "C-12",
        "pos": "ol"
       },
       {
        "x": 26,
        "y": 30,
        "t": "Fe-56",
        "pos": "ol"
       },
       {
        "x": 82,
        "y": 126,
        "t": "Pb-208",
        "pos": "r"
       },
       {
        "x": 92,
        "y": 146,
        "t": "U-238 (radioaktiv)",
        "pos": "l"
       }
      ],
      "unter": "Vereinfacht: Jeder grüne Punkt ist ein stabiler Kern. Schwere Kerne brauchen mehr Neutronen als Protonen."
     }
    ]
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Kräfte und stabile Kerne",
    "aufgaben": [
     "ph2-kp-grundkraefte-zuord",
     "kp-kernkraft-mc",
     "kp-neutronen-mc",
     "kp-stabil-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Rutherford | Streuversuch mit α-Teilchen und Goldfolie: Das Atom ist fast leer, in der Mitte sitzt ein winziger Kern. |\n> | Atomkern | Protonen (positiv) und Neutronen (ohne Ladung), zusammen Nukleonen |\n> | Z, N, A | Protonenzahl, Neutronenzahl, Massenzahl A = Z + N |\n> | Isotope | gleiches Element (gleich viele Protonen), verschieden viele Neutronen |\n> | Kernkraft | sehr stark, aber nur bis zum Nachbarn; hält den Kern gegen die Abstoßung der Protonen zusammen |\n> | vier Grundkräfte | Gravitation, elektromagnetische, starke und schwache Kraft |\n> | stabile Kerne | nur rund 250; schwere Kerne brauchen mehr Neutronen; ab 83 Protonen alle radioaktiv |\n\n**Wie geht es weiter?** Ein Atomkern wiegt weniger als seine einzelnen Teile. Wohin die Masse verschwindet und warum man damit Energie gewinnen kann, erfährst du im [[Lernpfad: Bindungsenergie und Massendefekt]]."
   }
  ]
 },
 {
  "id": "v-ph2-bindung",
  "m": 2,
  "v": 4,
  "neu": "Fassung 4: Beim Präsentieren erscheinen die Ergebnisse in Tabellen Schritt für Schritt per Klick, zum Mitdenken. Fassung 3: Neue Frage „Warum ist der Unterschied so groß?“: Chemie spielt sich nur in der Atomhülle ab, die Kerne bleiben unverändert; Kernreaktionen verändern den Kern. Fassung 2: Präsentation: Die Lösung kommt erst per Klick, die Schreibfläche steht zwischen Frage und Lösung.",
  "titel": "Bindungsenergie und Massendefekt",
  "beschr": "Warum ein Kern weniger wiegt als seine Teile, E = m · c² und das Bindungsenergiediagramm: zwei Wege zur Kernenergie. Etwa 35 Minuten.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Ein Kern wiegt weniger als seine Teile",
    "text": "[[Animation waage]]\n\n**Du baust aus vier Legosteinen ein kleines Haus. Ist das Haus leichter als die vier Steine?**\n\n[[Klick]]\n\nNatürlich nicht. Bei Atomkernen ist es aber genau so!\n\nEin Heliumkern besteht aus 2 Protonen und 2 Neutronen. Leg die vier Teilchen in der Animation auf die Waage und verbinde sie dann.\n\nMassen von Kernen misst man in der **atomaren Masseneinheit u**. Ein Nukleon hat ungefähr 1 u.\n\n| | [[+]] Masse |\n| 2 Protonen (je 1,007 u) | 2,014 u |\n| 2 Neutronen (je 1,009 u) | 2,018 u |\n| alle 4 Teilchen einzeln | 4,032 u |\n| Heliumkern | 4,002 u |\n| Unterschied | 0,030 u |\n\n[[Klick]]\n\n> **Massendefekt Δm:** Ein Atomkern ist **leichter** als seine Protonen und Neutronen zusammen.\n> Die fehlende Masse ist beim Zusammenbau als **Energie** frei geworden.\n\nDas klingt nach wenig: 0,030 u von 4,032 u, also weniger als 1 %. Aber diese Masse steckt in einer riesigen Energie, wie der nächste Schritt zeigt."
   },
   {
    "typ": "text",
    "titel": "E = m · c²",
    "text": "**Wohin ist die Masse verschwunden?**\n\n[[Klick]]\n\nDie Antwort fand Albert Einstein schon 1905: Masse und Energie sind zwei Formen derselben Sache. Masse kann sich in Energie verwandeln und umgekehrt.\n\n> **Einsteins Formel:** E = m · c²\n> E … Energie, m … Masse, c … Lichtgeschwindigkeit (300 000 km/s = 3 · 10⁸ m/s)\n> **Bindungsenergie:** die Energie, die beim Zusammenbau eines Kerns frei wird. Genauso viel Energie braucht man, um den Kern wieder in seine Teile zu zerlegen.\n\nWeil c so groß ist, steckt in einer winzigen Masse eine riesige Energie: **1 Gramm** Masse entspricht rund 90 Billionen Joule. Damit könnte man etwa **7000 Haushalte ein ganzes Jahr** lang mit Strom versorgen.\n\nFür die kleinen Energien im Atomkern verwendet man die Einheit **Megaelektronvolt (MeV)**. Beim Zusammenbau eines Heliumkerns werden rund **28 MeV** frei, also rund **7 MeV pro Nukleon**.\n\nZum Vergleich: Beim Verbrennen von Kohle oder Benzin (einer chemischen Reaktion) werden pro Atom nur einige **Elektronvolt** frei. Kernreaktionen liefern also rund **eine Million Mal so viel** Energie.\n\n**Warum ist der Unterschied so groß?**\n\n[[Klick]]\n\n> **Chemie spielt sich nur in der Atomhülle ab.** Bei einer chemischen Reaktion ordnen sich nur die Elektronen neu, die Atomkerne bleiben unverändert. Darum stehen in einer chemischen Gleichung links genauso viele Kohlenstoffkerne C-12 wie rechts, zum Beispiel bei C + O₂ → CO₂.\n> **Kernreaktionen verändern den Kern selbst.** Dort halten die Kernkräfte die Nukleonen auf winzigem Raum viel fester zusammen als die elektrische Kraft die Elektronen in der Hülle.\n\nFast die gesamte Masse eines Atoms (über 99,9 %) steckt im winzigen Kern, die Elektronenhülle ist fast masselos. Bei Kernreaktionen verwandelt sich ein messbarer Teil dieser Masse in Energie: beim Heliumkern rund 0,7 %. Beim Verbrennen von Kohle ist es nur rund ein Zehnmilliardstel der Masse, das kann man nicht messen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Massendefekt",
    "aufgaben": [
     "kp-massendefekt-tab",
     "kp-defekt-mc",
     "kp-zerlegen-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Bindungsenergiediagramm",
    "text": "[[Grafik 1]]\n\n**Welcher Kern ist am festesten gebunden?**\n\n[[Klick]]\n\nDazu teilt man die Bindungsenergie durch die Zahl der Nukleonen: die **Bindungsenergie pro Nukleon**. Je größer sie ist, desto fester hält der Kern zusammen.\n\nIm Diagramm ist sie nach unten aufgetragen. So sieht es aus wie ein **Tal**: Je tiefer ein Kern liegt, desto stabiler ist er. Ganz unten, am tiefsten Punkt, liegen **Eisen und Nickel** mit fast 8,8 MeV pro Nukleon.\n\nWie eine Kugel, die ins Tal rollt, gibt ein Kern Energie ab, wenn er weiter nach unten kommt. Dafür gibt es zwei Wege:\n\n> **Zwei Wege zur Kernenergie**\n> **Kernspaltung:** Ein schwerer Kern (zum Beispiel Uran) zerfällt in zwei mittelschwere Kerne. Sie liegen tiefer: Energie wird frei.\n> **Kernfusion:** Leichte Kerne (zum Beispiel Wasserstoff) verschmelzen zu einem schwereren Kern. Er liegt viel tiefer: Energie wird frei.\n> Aus **Eisen** lässt sich auf keinem der beiden Wege Energie gewinnen.\n\nDarum ist Eisen auch die Endstation in den Sternen: Bis zum Eisen erzeugen sie ihre Energie durch Fusion, dann geht es nicht mehr weiter.",
    "graphs": [
     {
      "x": "Massenzahl A",
      "y": "Bindungsenergie pro Nukleon in MeV",
      "xmax": 240,
      "ymax": 9,
      "xstep": 40,
      "ystep": 1,
      "yrev": true,
      "kurven": [
       {
        "p": [
         [
          2,
          1.11
         ],
         [
          3,
          2.83
         ],
         [
          4,
          7.07
         ],
         [
          6,
          5.33
         ],
         [
          7,
          5.61
         ],
         [
          9,
          6.46
         ],
         [
          11,
          6.93
         ],
         [
          12,
          7.68
         ],
         [
          14,
          7.48
         ],
         [
          16,
          7.98
         ],
         [
          19,
          7.78
         ],
         [
          20,
          8.03
         ],
         [
          24,
          8.26
         ],
         [
          28,
          8.45
         ],
         [
          32,
          8.49
         ],
         [
          40,
          8.55
         ],
         [
          48,
          8.72
         ],
         [
          52,
          8.78
         ],
         [
          56,
          8.79
         ],
         [
          62,
          8.79
         ],
         [
          64,
          8.74
         ],
         [
          80,
          8.69
         ],
         [
          90,
          8.71
         ],
         [
          100,
          8.6
         ],
         [
          120,
          8.5
         ],
         [
          140,
          8.38
         ],
         [
          160,
          8.18
         ],
         [
          180,
          8.04
         ],
         [
          197,
          7.92
         ],
         [
          208,
          7.87
         ],
         [
          222,
          7.69
         ],
         [
          235,
          7.59
         ],
         [
          238,
          7.57
         ]
        ],
        "punkte": true,
        "farbe": "#1f4e9e",
        "strich": ""
       }
      ],
      "marken": [
       {
        "x": 2,
        "y": 1.11,
        "t": "Deuterium",
        "pos": "r"
       },
       {
        "x": 4,
        "y": 7.07,
        "t": "Helium-4",
        "pos": "r"
       },
       {
        "x": 56,
        "y": 8.79,
        "t": "Eisen-56",
        "pos": "u"
       },
       {
        "x": 235,
        "y": 7.59,
        "t": "Uran-235",
        "pos": "ol"
       }
      ],
      "unter": "Bindungsenergie pro Nukleon. Je tiefer ein Kern liegt, desto fester sind seine Nukleonen gebunden."
     }
    ]
   },
   {
    "typ": "text",
    "titel": "Wie viel Energie liefert eine Uranspaltung?",
    "text": "**Lohnt sich das überhaupt?** Lies im Diagramm grob ab:\n\n[[Klick]]\n\n| | Bindungsenergie pro Nukleon |\n| Uran-235 | rund 7,6 MeV |\n| Bruchstücke (Massenzahl um 120) | rund 8,5 MeV |\n| Gewinn pro Nukleon | [[+]] rund 0,9 MeV |\n\n[[Klick]]\n\nDer Urankern hat 235 Nukleonen. Jedes gewinnt rund 0,9 MeV, zusammen also rund 0,9 · 235 ≈ **200 MeV pro Spaltung**. Beim Verbrennen eines Kohlenstoffatoms werden nur rund 4 eV frei: Eine Spaltung liefert also rund **50 Millionen Mal so viel**.\n\nBei der Fusion ist der Sprung noch größer: Von Deuterium (rund 1,1 MeV pro Nukleon) zu Helium-4 (rund 7,1 MeV) gewinnt jedes Nukleon rund 6 MeV.\n\n> **Je größer der Höhenunterschied im Diagramm, desto mehr Energie wird pro Nukleon frei.**\n> Kernspaltung: rund 200 MeV pro Spaltung. Kernfusion: pro Nukleon noch deutlich mehr.\n\nWie man diese Energie nutzt, erfährst du in den Lernpfaden [[Lernpfad: Kernspaltung]] und [[Lernpfad: Kernfusion]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Das Bindungsenergiediagramm",
    "aufgaben": [
     "kp-eisen-klick",
     "kp-uran-ablesen-tab",
     "kp-fusion-ablesen-tab",
     "kp-eisen-mc",
     "kp-zweiwege-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Massendefekt | Ein Kern ist leichter als seine Protonen und Neutronen zusammen. |\n> | E = m · c² | Masse und Energie lassen sich ineinander umwandeln. Eine winzige Masse ist eine riesige Energie. |\n> | Bindungsenergie | wird beim Zusammenbau frei; genauso viel braucht man zum Zerlegen |\n> | Bindungsenergie pro Nukleon | am größten bei Eisen und Nickel (fast 8,8 MeV): am tiefsten im Diagramm |\n> | Kernspaltung | schwere Kerne → mittelschwere: rund 200 MeV pro Spaltung |\n> | Kernfusion | leichte Kerne → schwerere: pro Nukleon noch mehr Energie |\n\nKernreaktionen liefern rund eine Million Mal so viel Energie wie chemische Reaktionen: Sie verändern den Kern selbst, die Chemie ordnet nur die Elektronen in der Hülle neu. Weiter geht es mit [[Lernpfad: Kernspaltung]]."
   }
  ]
 },
 {
  "id": "v-ph2-spaltung",
  "m": 2,
  "v": 4,
  "neu": "Fassung 4: Wärme und Energie genauer formuliert. Fassung 3: Die Kettenreaktion zeigt jetzt den Moderator (Wasser bremst die schnellen Neutronen) und Steuerstäbe zum Einfahren von 0 bis 100 %, mit automatischer Regelung und Verlauf der Spaltungen pro Sekunde. Fassung 2: Präsentation: Die Lösung kommt erst per Klick, die Schreibfläche steht zwischen Frage und Lösung.",
  "titel": "Kernspaltung",
  "beschr": "Von Zwentendorf über die Entdeckung der Kernspaltung und die Kettenreaktion bis zum Kernkraftwerk, zu Unfällen und zur Atombombe. Mit drei Animationen. Etwa 45 Minuten.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Ein Kraftwerk, das nie lief",
    "text": "[[Animation spaltung]]\n\nIn **Zwentendorf** an der Donau steht ein fertig gebautes Kernkraftwerk, das nie Strom geliefert hat. Bei der Volksabstimmung am 5. November 1978 stimmten **50,47 %** dagegen. **Woher hätte es seine Energie bekommen?**\n\n[[Klick]]\n\nAus der **Kernspaltung**. Entdeckt wurde sie 1938 in Berlin: Otto Hahn und Fritz Straßmann beschossen Uran mit Neutronen und fanden danach **Barium**, ein viel leichteres Element. Erklären konnte das die Wiener Physikerin **Lise Meitner**, die nach Schweden fliehen musste: Der Urankern war in zwei Teile zerplatzt.\n\n**Schau dir in der Animation an, was passiert:** Ein langsames Neutron trifft einen Uran-235-Kern. Der Kern wird zu Uran-236, gerät ins Schwingen wie ein Wassertropfen, schnürt sich ein und zerplatzt.\n\n> **Kernspaltung:** n + U-235 → Ba-141 + Kr-92 + 3 n + Energie\n> Es entstehen zwei mittelschwere Bruchstücke und 2 bis 3 neue Neutronen.\n> Nukleonen und Protonen bleiben erhalten: 1 + 235 = 141 + 92 + 3 und 92 = 56 + 36.\n> Pro Spaltung werden rund **200 MeV** frei, vor allem als Bewegungsenergie der Bruchstücke. Sie werden im Brennstoff abgebremst, er wird dadurch **heiß**."
   },
   {
    "typ": "text",
    "titel": "Die Kettenreaktion",
    "text": "[[Animation kette]]\n\n**Bei jeder Spaltung entstehen 2 bis 3 neue Neutronen. Was passiert, wenn jedes davon wieder einen Kern spaltet?**\n\n[[Klick]]\n\nDann werden es immer mehr: eine **Kettenreaktion**.\n\n**Probier es aus:** Schieß ein Neutron ab, zuerst ohne Steuerstäbe. Fahr die Steuerstäbe dann etwa zur Hälfte ein, sobald die Kette läuft. Schalte zum Schluss den Moderator aus.\n\n[[Klick]]\n\nOhne Steuerstäbe wächst die Zahl der Spaltungen lawinenartig. Mit halb eingefahrenen Stäben läuft die Kette eine Weile ungefähr gleichmäßig. Ohne Moderator hört sie nach wenigen Spaltungen auf.\n\nEntscheidend ist, wie viele der neuen Neutronen wieder eine Spaltung auslösen. Diese Zahl heißt **Multiplikationsfaktor k**.\n\n> | k | Was passiert? | Wo? |\n> | k < 1 | Die Kettenreaktion erlischt (unterkritisch). | Reaktor nach dem Abschalten |\n> | k = 1 | Die Zahl der Spaltungen bleibt gleich (kritisch). | Kernkraftwerk im Betrieb |\n> | k > 1 | Die Zahl der Spaltungen wächst lawinenartig (überkritisch). | Atombombe |\n\nIm Kernkraftwerk muss k also genau bei 1 gehalten werden. Dafür sorgen die **Steuerstäbe**: Sie schlucken Neutronen. Eine **Regelung** fährt sie ein Stück hinein, wenn es zu viele Neutronen werden, und ein Stück heraus, wenn es zu wenige werden.\n\n**Probier „Automatisch regeln“ aus. Warum wandern die Steuerstäbe mit der Zeit heraus?**\n\n[[Klick]]\n\nDas Uran-235 wird verbraucht. Damit k trotzdem bei 1 bleibt, müssen die Stäbe weniger Neutronen schlucken. Ein echter Brennstab enthält so unvorstellbar viele Urankerne, dass ein Brennelement mehrere Jahre im Reaktor bleibt.\n\n> **Moderator:** Die Neutronen aus einer Spaltung sind sehr schnell und spalten Uran-235 kaum. Das Wasser bremst sie ab: Sie stoßen mit Wasserstoffkernen zusammen, die etwa gleich schwer sind wie ein Neutron. Langsame Neutronen spalten Uran-235 viel leichter.\n> Fehlt das Wasser, bleiben die Neutronen schnell, und die Kettenreaktion hört auf."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Spaltung und Kettenreaktion",
    "aufgaben": [
     "kp-spaltung-tab",
     "kp-meitner-luecke",
     "kp-kette",
     "kp-k-zuord"
    ]
   },
   {
    "typ": "text",
    "titel": "Wie funktioniert ein Kernkraftwerk?",
    "text": "[[Animation reaktor]]\n\n**Ein Kernkraftwerk ist eigentlich eine riesige Dampfmaschine. Was heißt das?**\n\n[[Klick]]\n\nDie Kernspaltung macht den Brennstoff heiß. Mit der Wärme macht man Dampf, der Dampf treibt eine Turbine, und die Turbine dreht einen Generator. Nur die Wärmequelle ist anders als in einem Kohlekraftwerk.\n\n**Probier es aus:** Fahr die Steuerstäbe weiter ein und wieder aus. Drück dann auf „Notabschaltung“.\n\n[[Klick]]\n\n> | Teil | Aufgabe |\n> | Brennstäbe | enthalten Uran, angereichert auf 3 bis 5 % U-235 |\n> | Moderator (Wasser) | bremst die Neutronen; langsame Neutronen spalten U-235 viel leichter |\n> | Steuerstäbe | schlucken Neutronen und halten k bei 1; ganz eingefahren stoppen sie die Kettenreaktion |\n> | Kühlmittel (Wasser) | bringt die Wärme aus dem Reaktor |\n> | Sicherheitsbehälter | dicke Hülle aus Stahl und Beton um den Reaktor |\n\nDie meisten Kernkraftwerke sind **Druckwasserreaktoren** mit zwei getrennten Kreisläufen:\n• **Primärkreislauf:** Das Wasser im Reaktor wird rund 300 °C heiß. Es steht unter hohem Druck und kocht deshalb nicht. Es ist radioaktiv und bleibt im Sicherheitsbehälter.\n• **Sekundärkreislauf:** Im Dampferzeuger gibt das heiße Wasser seine Wärme an einen zweiten Kreislauf ab. Dort entsteht Dampf für die Turbine.\n• Der Dampf wird im **Kondensator** mit Fluss- oder Kühlturmwasser wieder zu Wasser. Die Dampfwolke über dem Kühlturm ist nicht radioaktiv."
   },
   {
    "typ": "text",
    "titel": "Auch abgeschaltet wird es heiß",
    "text": "[[Grafik 1]]\n\n**Nach einer Notabschaltung stoppt die Kettenreaktion sofort. Warum muss der Reaktor trotzdem weiter gekühlt werden?**\n\n[[Klick]]\n\nDie Bruchstücke der Spaltung sind radioaktiv. Sie zerfallen weiter und erzeugen dabei Wärme, die **Nachzerfallswärme**. Gleich nach dem Abschalten sind das noch rund 6 % der vollen Leistung, nach einer Stunde rund 1 %, nach einem Tag rund 0,4 %. Bei einem großen Kraftwerk sind 1 % immer noch so viel wie tausende Heizlüfter.\n\n> **Nachzerfallswärme:** Auch ein abgeschalteter Reaktor muss noch tage- und wochenlang gekühlt werden.\n\n**Unfälle:**\n• **Tschernobyl** (Ukraine, 1986): Bei einem Test wurden Sicherheitsvorschriften grob verletzt. Der Reaktor hatte eine gefährliche Bauweise, die Leistung stieg in Sekunden auf ein Vielfaches, der Reaktor explodierte. Eine radioaktive Wolke zog über Europa, auch über Österreich.\n• **Fukushima** (Japan, 2011): Beim Erdbeben schalteten sich die Reaktoren sofort ab. Dann zerstörte ein Tsunami die Stromversorgung der Kühlpumpen. Die Nachzerfallswärme brachte die Brennstäbe in drei Blöcken zum Schmelzen.\n\n**Atommüll:** Abgebrannte Brennelemente strahlen noch Hunderttausende Jahre. Ein sicheres Endlager gibt es weltweit noch kaum, am weitesten ist Finnland mit einem Lager tief im Granit.\n\n**Österreich:** Zwentendorf ging nie ans Netz. Seit 1999 steht ein „atomfreies Österreich“ in der Verfassung. In den Nachbarländern laufen aber Kernkraftwerke, zum Beispiel Temelín (Tschechien) und Mochovce (Slowakei).",
    "graphs": [
     {
      "x": "t in Stunden nach dem Abschalten",
      "y": "Wärmeleistung in %",
      "xmax": 24,
      "ymax": 7,
      "xstep": 4,
      "ystep": 1,
      "kurven": [
       {
        "f": "6.22*((x*3600+1)^(-0.2)-(x*3600+31536000)^(-0.2))",
        "farbe": "#c0392b"
       }
      ],
      "marken": [
       {
        "x": 0,
        "y": 6,
        "t": "sofort: 6 %",
        "pos": "r"
       },
       {
        "x": 1,
        "y": 1.0,
        "t": "nach 1 Stunde: 1 %",
        "pos": "or"
       },
       {
        "x": 24,
        "y": 0.44,
        "t": "nach 1 Tag: 0,4 %",
        "pos": "ol"
       }
      ],
      "unter": "Nachzerfallswärme: Wärmeleistung nach dem Abschalten, in Prozent der vollen Leistung (vereinfacht)"
     }
    ]
   },
   {
    "typ": "text",
    "titel": "Reaktor oder Atombombe?",
    "text": "**Kann ein Kernkraftwerk explodieren wie eine Atombombe?**\n\n[[Klick]]\n\nNein. In einer Bombe muss die Kettenreaktion in einem winzigen Augenblick lawinenartig wachsen (k deutlich größer als 1).\n\nDafür braucht man eine **kritische Masse**: genug spaltbares Material auf einem Haufen, damit nicht zu viele Neutronen durch die Oberfläche entkommen. Bei reinem U-235 sind das etwa **50 kg**, eine Kugel von nur rund 17 cm Durchmesser. In der Bombe werden zwei kleinere Stücke durch Sprengstoff blitzschnell zusammengeschossen.\n\n> | | Kernkraftwerk | Atombombe |\n> | Uran | 3 bis 5 % U-235 | über 90 % U-235 (oder Plutonium) |\n> | Kettenreaktion | gesteuert, k = 1 | ungesteuert, k > 1 |\n> | Energie | gleichmäßig über Jahre | in einem millionstel Sekundenbruchteil |\n\nEin Reaktor kann also nicht wie eine Atombombe explodieren. Gefährlich sind aber Überhitzung, Dampf- und Wasserstoffexplosionen und die Freisetzung radioaktiver Stoffe, wie in Tschernobyl und Fukushima."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Kernkraftwerk und Atombombe",
    "aufgaben": [
     "kp-moderator-mc",
     "kp-steuerstaebe",
     "kp-kraftwerk-zuord",
     "kp-kreislauf-luecke",
     "kp-nachzerfall-mc",
     "kp-bombe-mc",
     "kp-zwentendorf-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Pro und Contra, das Wichtigste",
    "text": "**Soll man Kernkraftwerke bauen?**\n\n[[Klick]]\n\nDarüber wird seit Zwentendorf gestritten. Hier die wichtigsten Argumente:\n\n| Pro | Contra |\n| kaum CO₂ im Betrieb, gut für das Klima | Unfallrisiko (Tschernobyl, Fukushima) |\n| Strom rund um die Uhr, unabhängig vom Wetter | Atommüll strahlt Jahrtausende, Endlager fehlen |\n| sehr wenig Brennstoff: 1 g U-235 liefert so viel wie fast 3 t Kohle | Uranabbau belastet die Umwelt, Uran ist begrenzt |\n\n> | Begriff | Das Wichtigste |\n> | Kernspaltung | Neutron trifft U-235; zwei Bruchstücke, 2 bis 3 Neutronen und rund 200 MeV |\n> | Kettenreaktion | k < 1 erlischt, k = 1 Kernkraftwerk, k > 1 Atombombe |\n> | Kernkraftwerk | Wärme → Dampf → Turbine → Generator; Moderator bremst, Steuerstäbe regeln |\n> | Nachzerfallswärme | auch nach dem Abschalten weiter kühlen |\n> | Österreich | Zwentendorf nie in Betrieb, atomfrei laut Verfassung |\n\nWie die Sonne Energie aus Atomkernen gewinnt, erfährst du im [[Lernpfad: Kernfusion]]."
   }
  ]
 },
 {
  "id": "v-ph2-fusion",
  "m": 2,
  "v": 2,
  "neu": "Fassung 2: Präsentation: Die Lösung kommt erst per Klick, die Schreibfläche steht zwischen Frage und Lösung.",
  "titel": "Kernfusion",
  "beschr": "Was in der Sonne brennt, warum Fusion so heiß sein muss, Tokamak und Laserfusion, Vergleich mit der Kernspaltung. Mit zwei Animationen. Etwa 35 Minuten.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was brennt in der Sonne?",
    "text": "[[Animation fusion]]\n\nDie Sonne leuchtet seit rund 4,6 Milliarden Jahren. Bestünde sie aus Kohle, wäre sie nach einigen tausend Jahren ausgebrannt. **Was brennt da?**\n\n[[Klick]]\n\nIm Inneren der Sonne ist es rund **15 Millionen Grad** heiß, und der Druck ist riesig. Die Wasserstoffkerne (Protonen) sind dort so schnell, dass sie zusammenstoßen und **verschmelzen**. Aus vier Wasserstoffkernen wird in mehreren Schritten ein Heliumkern.\n\n> **Kernfusion:** Leichte Kerne verschmelzen zu einem schwereren Kern. Dabei wird Energie frei.\n> **In der Sonne:** 4 Wasserstoffkerne → 1 Heliumkern + Energie\n\nDer Heliumkern ist etwas leichter als die vier Wasserstoffkerne zusammen. Diese Masse wird zu Energie (E = m · c², siehe [[Lernpfad: Bindungsenergie und Massendefekt]]). So wird die Sonne jede Sekunde um rund **4 Millionen Tonnen** leichter, und sie hat trotzdem noch Vorrat für Milliarden Jahre.\n\n**Wir sind Sternenstaub:** Fast alle Elemente bis zum Eisen sind in Sternen durch Fusion entstanden. Der Kohlenstoff in deinem Körper und das Eisen in deinem Blut stammen aus Sternen, die lange vor der Sonne gelebt haben."
   },
   {
    "typ": "text",
    "titel": "Warum ist Fusion so schwierig?",
    "text": "[[Animation fusionstemp]]\n\n**Warum verschmelzen die Wasserstoffkerne in einem Glas Wasser nicht?**\n\n[[Klick]]\n\nBeide Kerne sind positiv geladen und stoßen einander ab. Erst wenn sie ganz nahe zusammenkommen, kann die Kernkraft sie packen. Dafür müssen sie extrem schnell sein, und das heißt: extrem heiß.\n\n**Probier es aus:** Stell die Temperatur ein. Ab wie vielen Millionen Grad verschmelzen die Kerne?\n\n[[Klick]]\n\nBei solchen Temperaturen werden alle Elektronen von den Kernen gerissen. Es entsteht ein **Plasma**, ein Gas aus Kernen und freien Elektronen.\n\n> **Bedingungen für Kernfusion:**\n> sehr hohe **Temperatur** (in einem Fusionsreaktor über 100 Millionen Grad),\n> genügend hohe **Dichte** (viele Kerne auf engem Raum),\n> lange genug **zusammenhalten** (Einschlusszeit).\n\n**Und warum schafft es die Sonne mit „nur“ 15 Millionen Grad?**\n\n[[Klick]]\n\nSie ist riesig und der Druck in ihrem Inneren ist gewaltig. Unter den unvorstellbar vielen Kernen verschmelzen immer wieder einige, auch wenn ein einzelner Kern dafür im Mittel Milliarden Jahre warten muss. Darum brennt die Sonne so langsam und so lange."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Fusion in der Sonne",
    "aufgaben": [
     "kp-fusion-bed-luecke",
     "kp-sonne-energie-mc",
     "kp-stahl-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Fusion auf der Erde",
    "text": "**Kein Gefäß hält 100 Millionen Grad aus. Wie kann man das Plasma trotzdem einsperren?**\n\n[[Klick]]\n\nAuf der Erde verwendet man nicht gewöhnlichen Wasserstoff, sondern seine schweren Isotope:\n\n> **Fusion im Reaktor:** Deuterium + Tritium → Helium-4 + Neutron + 17,6 MeV\n> Deuterium gibt es fast unbegrenzt im Meerwasser. Tritium kann man im Reaktor aus Lithium herstellen.\n\n**Magnetischer Käfig (Tokamak):** Das Plasma besteht aus geladenen Teilchen. Riesige Magnetspulen zwingen sie auf Bahnen in einem ringförmigen Gefäß, ohne dass sie die Wand berühren. Der größte Versuchsreaktor, **ITER**, entsteht in Südfrankreich mit Beteiligung von 35 Staaten. Der Betrieb mit Deuterium und Tritium ist für Ende der 2030er-Jahre geplant.\n\n**Laserfusion:** Ein pfefferkorngroßes Kügelchen aus Deuterium und Tritium wird von allen Seiten mit extrem starken Lasern beschossen und zusammengepresst. In den USA (National Ignition Facility) lieferte so ein Kügelchen 2022 zum ersten Mal mehr Fusionsenergie, als die Laser hineingesteckt hatten. Die Anlage selbst braucht aber noch viel mehr Strom, als die Fusion liefert.\n\n> **Stand Ende 2026:** Fusion im Labor funktioniert, aber noch kein Fusionskraftwerk liefert Strom. Bis dahin wird es noch Jahrzehnte dauern.\n\n**Die Vorteile wären groß:** Brennstoff fast unbegrenzt, kein CO₂, kein langlebiger Atommüll (nur die Reaktorwände werden radioaktiv) und keine Kettenreaktion, die außer Kontrolle geraten kann. Bei einer Störung kühlt das Plasma ab und die Fusion erlischt von selbst."
   },
   {
    "typ": "text",
    "titel": "Spaltung und Fusion im Vergleich",
    "text": "**Was ist besser: Kernspaltung oder Kernfusion?**\n\n[[Klick]]\n\nBeide gewinnen Energie aus Atomkernen, aber auf entgegengesetzten Wegen.\n\n> | | Kernspaltung | Kernfusion |\n> | Was passiert? | ein schwerer Kern zerplatzt in zwei mittelschwere | leichte Kerne verschmelzen zu einem schwereren |\n> | Brennstoff | Uran-235 | Deuterium und Tritium |\n> | Wo? | Kernkraftwerk, Atombombe | Sonne und Sterne, Versuchsreaktoren, Wasserstoffbombe |\n> | Energie pro kg | sehr viel | rund viermal so viel |\n> | Abfall | langlebiger Atommüll | kein langlebiger Atommüll |\n> | Stand | seit den 1950er-Jahren in Betrieb | noch Forschung |\n\nBeide liegen im [[Lernpfad: Bindungsenergie und Massendefekt]] am Bindungsenergiediagramm: Die Spaltung kommt von rechts ins Tal, die Fusion von links. Die Fusion fällt dabei viel tiefer."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Fusion auf der Erde",
    "aufgaben": [
     "kp-tokamak-luecke",
     "kp-fusion-vergleich-mc",
     "kp-fusion-vorteile-mc",
     "kp-spalt-fusion-zuord",
     "kp-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Kernfusion | leichte Kerne verschmelzen zu einem schwereren, Energie wird frei |\n> | Sonne | 15 Millionen Grad im Inneren, Wasserstoff → Helium, wird jede Sekunde 4 Millionen Tonnen leichter |\n> | Bedingungen | sehr hohe Temperatur, hohe Dichte, lange genug zusammenhalten |\n> | Plasma | so heiß, dass die Elektronen von den Kernen gerissen sind |\n> | Reaktor | Deuterium + Tritium; Tokamak (Magnetkäfig, ITER) oder Laserfusion |\n> | Stand | im Labor gelungen, noch kein Kraftwerk |\n\n**Wir sind Sternenstaub:** Die Elemente in deinem Körper sind in Sternen durch Kernfusion entstanden."
   }
  ]
 },
 {
  "id": "v-ph2-radioaktivitaet",
  "m": 2,
  "v": 3,
  "neu": "Fassung 3: β-Zerfall als Teilchenbild (n → p + e⁻ + Antineutrino, p → n + e⁺ + Neutrino), auch in der Animation; Kerne räumlich; Animation „Strahlenwirkung“ (α, β, γ bei gleicher Energiedosis); Bild zur Strahlenbelastung mit den aktuellen Werten für Österreich (rund 6 mSv, Radon seit 2021 neu berechnet); Abstandsregel mit Voraussetzung (Quelle strahlt gleichmäßig in alle Richtungen). Fassung 2: Präsentation: Die Lösung kommt erst per Klick, die Schreibfläche steht zwischen Frage und Lösung.",
  "titel": "Radioaktivität und Strahlenschutz",
  "beschr": "Wie alt ist Ötzi? α-, β- und γ-Strahlung, Halbwertszeit und C-14-Methode, Wirkung auf den Körper, Strahlung im Alltag und Strahlenschutz. Mit vier Animationen, ohne Zerfallsgesetz. Etwa 60 Minuten.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Wie alt ist Ötzi?",
    "text": "1991 entdeckten zwei Wanderer in den Ötztaler Alpen einen Toten im Eis. Zuerst dachte man an einen verunglückten Bergsteiger. Heute weiß man: Ötzi lebte vor rund **5300 Jahren**.\n\n**Aber woher weiß man das so genau?** Ötzi hatte ja keinen Ausweis dabei.\n\n[[Klick]]\n\nDie Antwort steckt in seinen Atomkernen: Ein winziger Teil davon ist **radioaktiv** und wirkt wie eine Uhr, die seit seinem Tod läuft.\n\nEntdeckt hat die Radioaktivität **Henri Becquerel** 1896 durch Zufall: Ein Uransalz, das in einer Schublade lag, schwärzte eine Fotoplatte, ganz ohne Licht. **Marie Curie** untersuchte das genauer, gab der Erscheinung ihren Namen und entdeckte die Elemente Polonium und Radium. Sie bekam dafür zwei Nobelpreise.\n\n> **Radioaktivität:** Instabile Atomkerne wandeln sich von selbst in andere Kerne um und senden dabei Strahlung aus.\n\nIn diesem Lernpfad erfährst du, welche Strahlung aus dem Kern kommt, was die Halbwertszeit ist (und damit Ötzis Alter), wie die Strahlung auf den Körper wirkt und wie man sich schützt. Rechnen musst du kaum."
   },
   {
    "typ": "text",
    "titel": "Was fliegt aus dem Kern?",
    "text": "[[Animation zerfallsarten]]\n\n**Was passiert, wenn ein radioaktiver Kern zerfällt?**\n\n[[Klick]]\n\nEr schleudert etwas heraus und wird dabei oft zu einem anderen Element. Probier die vier Möglichkeiten in der Animation aus.\n\n> | Strahlung | Was fliegt weg? | Was passiert mit dem Kern? | Z | A |\n> | α (Alpha) | Heliumkern: 2 Protonen + 2 Neutronen | ein anderes Element, 2 Plätze weiter vorne | − 2 | − 4 |\n> | β⁻ (Beta-minus) | Elektron (und ein Antineutrino) | ein Neutron wird zum Proton | + 1 | gleich |\n> | β⁺ (Beta-plus) | Positron (wie ein Elektron, aber positiv) und ein Neutrino | ein Proton wird zum Neutron | − 1 | gleich |\n> | γ (Gamma) | energiereiche Strahlung wie Licht, nur viel stärker | nur Energie, das Element bleibt gleich | gleich | gleich |\n\n**Beispiele:**\n• Kohlenstoff-14 ist ein **β⁻-Strahler**: Aus 6 Protonen werden 7, aus Kohlenstoff wird Stickstoff-14.\n• Radium-226 ist ein **α-Strahler**: Es wird zu Radon-222 (88 − 2 = 86 Protonen, 226 − 4 = 222 Nukleonen).\n• Fluor-18 ist ein **β⁺-Strahler**. Man verwendet es in der Medizin für die PET-Untersuchung.\n\nBeim β-Zerfall verwandelt die schwache Wechselwirkung im Kern ein Neutron in ein Proton oder umgekehrt. Dabei fliegt noch ein fast unsichtbares Teilchen mit weg: beim β⁻-Zerfall ein **Antineutrino**, beim β⁺-Zerfall ein **Neutrino**.\n\n[[Bild betazerfall]]"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Zerfallsarten",
    "aufgaben": [
     "kp-strahlen-zuord",
     "kp-zerfall-tab",
     "kp-c14-luecke",
     "kp-alpha-tab",
     "kp-betaplus-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Wie weit kommt die Strahlung?",
    "text": "[[Animation magnetfeld]]\n\n**Wie kann man die drei Strahlungsarten auseinanderhalten?**\n\n[[Klick]]\n\nMan schickt sie durch ein Magnetfeld. Schalte es in der Animation ein.\n\n• **α-Teilchen** sind positiv und schwer: Sie werden nur wenig abgelenkt.\n• **β⁻-Teilchen** (Elektronen) sind negativ und sehr leicht: Sie werden stark in die andere Richtung abgelenkt.\n• **γ-Strahlung** ist ungeladen: Sie fliegt geradeaus.\n\n[[Animation abschirmung]]\n\n**Kann ein Blatt Papier vor radioaktiver Strahlung schützen?**\n\n[[Klick]]\n\nBei einer Strahlungsart schon! Probier aus, welche Strahlung wo hängen bleibt.\n\n> | Strahlung | Reichweite in Luft | wird aufgehalten von |\n> | α | wenige Zentimeter | einem Blatt Papier oder der obersten Hautschicht |\n> | β | einige Meter | einigen Millimetern Aluminium oder Plexiglas |\n> | γ | sehr weit | dicken Schichten aus Blei oder Beton (nur abgeschwächt, nie ganz) |\n\n**Achtung, Ausnahme:** α-Strahlung ist von außen harmlos, weil schon die Haut sie aufhält. Gelangt ein α-Strahler aber in den Körper, zum Beispiel beim Einatmen, ist er besonders gefährlich."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Strahlung erkennen und abschirmen",
    "aufgaben": [
     "kp-magnet-mc",
     "kp-strahlung",
     "kp-umwandlungen-zuord"
    ]
   },
   {
    "typ": "text",
    "titel": "Halbwertszeit: die Uhr im Atomkern",
    "text": "[[Animation zerfall]]\n\n**Wann zerfällt ein bestimmter C-14-Kern?** Morgen? In 10 000 Jahren?\n\n[[Klick]]\n\nDas kann niemand vorhersagen. Der Zerfall eines einzelnen Kerns ist **reiner Zufall**.\n\nBei sehr vielen Kernen gibt es aber eine feste Regel. Starte die Animation und schau, wie viele Kerne nach jeder Halbwertszeit noch übrig sind.\n\n> **Halbwertszeit:** die Zeit, nach der die Hälfte der radioaktiven Kerne zerfallen ist.\n> | Zeit | 1 Halbwertszeit | 2 Halbwertszeiten | 3 Halbwertszeiten |\n> | noch übrig | die Hälfte | ein Viertel | ein Achtel |\n\nJeder radioaktive Stoff hat seine eigene Halbwertszeit:\n\n| Stoff | Strahlung | Halbwertszeit | Bedeutung |\n| Fluor-18 | β⁺ | 110 Minuten | PET-Untersuchung in der Medizin |\n| Radon-222 | α | 3,8 Tage | radioaktives Gas aus dem Boden |\n| Jod-131 | β⁻ | 8 Tage | entsteht im Reaktor, sammelt sich in der Schilddrüse |\n| Cobalt-60 | β⁻ | 5,3 Jahre | Strahlentherapie, Sterilisation |\n| Cäsium-137 | β⁻ | 30 Jahre | Tschernobyl-Cäsium in Pilzen und Wild |\n| Kohlenstoff-14 | β⁻ | 5730 Jahre | Altersbestimmung |\n| Plutonium-239 | α | 24 100 Jahre | Atommüll, Kernwaffen |\n| Uran-238 | α | 4,5 Milliarden Jahre | natürliches Uran im Boden |\n\n> **Aktivität:** Zahl der Zerfälle pro Sekunde, gemessen in **Becquerel (Bq)**. 1 Bq = 1 Zerfall pro Sekunde.\n> Kurze Halbwertszeit: strahlt stark, ist aber bald „verbraucht“. Lange Halbwertszeit: strahlt schwach, dafür sehr lange.\n\nAuch dein eigener Körper ist radioaktiv: rund **8000 Bq**, vor allem durch Kalium-40 und Kohlenstoff-14 aus der Nahrung. Wie man mit der Halbwertszeit genau rechnet (Zerfallsgesetz), lernst du in Mathematik bei den Exponentialfunktionen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 3: Halbwertszeit und Aktivität",
    "aufgaben": [
     "kp-zufall",
     "kp-rest",
     "kp-kurz-lang-mc",
     "kp-aktivitaet-mc",
     "kp-halbwert-klick",
     "kp-halbwert-graph"
    ]
   },
   {
    "typ": "text",
    "titel": "Die C-14-Methode: Ötzis Alter",
    "text": "[[Grafik 1]]\n\n**Jetzt zurück zu Ötzi.** In der Luft entsteht ständig neues C-14. Pflanzen nehmen es auf, Tiere und Menschen essen die Pflanzen. Solange ein Lebewesen lebt, ist in ihm immer gleich viel C-14.\n\nNach dem Tod kommt kein neues C-14 mehr dazu. Das vorhandene zerfällt: alle 5730 Jahre auf die Hälfte. Ab dann läuft die Uhr.\n\nSeit Ötzis Tod sind etwa 5300 Jahre vergangen, also noch nicht ganz eine Halbwertszeit. Darum ist noch **etwas mehr als die Hälfte** seines C-14 übrig. Forscher:innen messen, wie viel C-14 noch da ist, und lesen daraus das Alter ab.\n\n> **C-14-Methode (Radiokarbonmethode):** Aus dem Rest an C-14 in einem Fund aus Holz, Knochen oder Stoff bestimmt man, wie lange das Lebewesen schon tot ist. Sie funktioniert bis etwa 50 000 Jahre.\n\n**Cäsium aus Tschernobyl:** Beim Reaktorunfall 1986 fiel Cäsium-137 auch auf österreichische Wälder und Wiesen. Seine Halbwertszeit ist 30 Jahre. 40 Jahre später ist noch rund **40 %** davon da. Pilze sammeln es an, und Wildschweine fressen diese Pilze.",
    "graphs": [
     {
      "x": "t in Jahren",
      "y": "C-14 in %",
      "xmax": 25000,
      "ymax": 100,
      "xstep": 5000,
      "ystep": 25,
      "kurven": [
       {
        "f": "100*0.5^(x/5730)"
       }
      ],
      "marken": [
       {
        "x": 5730,
        "y": 50,
        "t": "die Hälfte",
        "pos": "or"
       },
       {
        "x": 11460,
        "y": 25,
        "t": "ein Viertel",
        "pos": "or"
       },
       {
        "x": 17190,
        "y": 12.5,
        "t": "ein Achtel",
        "pos": "or"
       }
      ],
      "unter": "So nimmt das C-14 nach dem Tod eines Lebewesens ab: alle 5730 Jahre auf die Hälfte."
     }
    ]
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 4: Altersbestimmung",
    "aufgaben": [
     "kp-oetzi-klick",
     "kp-alter",
     "kp-tscherno-tab",
     "kp-dino-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Wie wirkt Strahlung auf den Körper?",
    "text": "**Warum ist radioaktive Strahlung gefährlich?**\n\n[[Klick]]\n\nSie schlägt in den Zellen Elektronen aus Atomen und Molekülen heraus und zerstört chemische Bindungen. Am schlimmsten sind Schäden an der Erbsubstanz **DNA**. Viele Schäden kann die Zelle reparieren, aber nicht alle.\n\n• **Strahlenkrankheit:** Nach einer sehr hohen Dosis in kurzer Zeit (ab etwa 1 Sv) wird man krank: Übelkeit, Haarausfall, Blutbildung gestört. Ab etwa 5 Sv ist sie oft tödlich. Je höher die Dosis, desto schwerer die Krankheit.\n• **Spätschäden** (Krebs, Erbschäden): Sie können schon bei kleinen Dosen auftreten. Die Dosis bestimmt hier nicht, wie schwer die Krankheit ist, sondern **wie wahrscheinlich** sie ist.\n\n> **Energiedosis:** D = [[E | m]], gemessen in **Gray (Gy)**: die Strahlungsenergie, die 1 kg Körper aufnimmt.\n> **Äquivalentdosis:** H = q · D, gemessen in **Sievert (Sv)**: berücksichtigt, wie schädlich die Strahlungsart ist.\n> Qualitätsfaktor q: β und γ q = 1, α q = 20. Im Alltag rechnet man in Millisievert (1 mSv = 0,001 Sv).\n\n[[Animation ionisation]]\n\n**Probier es aus:** Starte nacheinander α-, β- und γ-Strahlung. Was ist jedes Mal gleich, was ist anders?\n\n[[Klick]]\n\nGleich ist die Zahl der Ionisationen, denn die Energiedosis ist gleich. Aber α-Strahlung gibt ihre ganze Energie auf einem winzigen Stück Gewebe ab. Die Ionisationen liegen so dicht, dass die DNA oft an beiden Strängen bricht. Das kann die Zelle schwer reparieren. Darum schädigt α-Strahlung bei gleicher Energiedosis rund 20-mal so stark.\n\n**Erstaunlich:** Eine tödliche Dosis von 5 Gy sind bei 70 kg Körpermasse nur 350 J. So viel Energie nimmt man mit einem Schluck warmem Tee auf! Gefährlich ist nicht die Energiemenge, sondern dass die Strahlung gezielt einzelne Moleküle zerstört."
   },
   {
    "typ": "text",
    "titel": "Strahlung im Alltag und Strahlenschutz",
    "text": "**Wie viel Strahlung bekommst du ohnehin jedes Jahr ab?**\n\n[[Klick]]\n\nIn Österreich sind es im Mittel rund **6 mSv pro Jahr**:\n• **natürliche Strahlung**, etwa 4,3 mSv: Mehr als zwei Drittel davon (rund 3 mSv) kommen vom **Radon**, einem radioaktiven Gas aus dem Uran im Boden. Es steigt durch Ritzen in Keller und Erdgeschoß, besonders in Granitgebieten wie dem **Mühlviertel** und dem Waldviertel. Dazu kommen Strahlung aus dem Weltall (im Flugzeug und auf Bergen stärker), aus dem Gestein und aus der Nahrung.\n• **Medizin**, etwa 1,7 mSv: vor allem Computertomografie (CT) und Röntgen. Tschernobyl trägt heute weniger als 0,01 mSv bei.\n\n[[Bild strahlenbelastung]]\n\nÄltere Bücher nennen 4,5 mSv. Seit 2021 wird die Dosis durch Radon mit neuen Daten berechnet: Sie ist doppelt so hoch wie früher angegeben (3 statt 1,5 mSv).\n\n| Strahlenbelastung | Äquivalentdosis |\n| Röntgenbild der Lunge | 0,02 mSv |\n| Flug Wien – New York | etwa 0,05 mSv |\n| Grenzwert für zusätzliche Belastung der Bevölkerung | 1 mSv pro Jahr |\n| mittlere Belastung in Österreich | rund 6 mSv pro Jahr |\n| CT des Bauchraums | etwa 10 mSv |\n| Grenzwert für Menschen, die beruflich mit Strahlung arbeiten | 20 mSv pro Jahr |\n| akute Strahlenkrankheit | ab etwa 1000 mSv |\n\n> **Regeln des Strahlenschutzes:**\n> **Abstand halten:** Strahlt eine kleine Quelle gleichmäßig in alle Richtungen, trifft bei doppeltem Abstand nur noch ein Viertel der Strahlung.\n> **Abschirmen:** Papier gegen α, Aluminium gegen β, Blei und Beton gegen γ.\n> **Aufenthaltsdauer kurz halten:** Die Dosis wächst mit der Zeit.\n> **Nicht aufnehmen:** Radioaktive Stoffe nicht einatmen, essen oder trinken.\n\nGegen Radon hilft regelmäßiges **Lüften** und ein dichter Keller. **Jodtabletten** bei einem Reaktorunfall füllen die Schilddrüse mit normalem Jod, damit sie das radioaktive Jod-131 nicht mehr aufnimmt.\n\n**Strahlung kann auch nützen:** Strahlentherapie gegen Tumore, Sterilisieren von Verbandsmaterial, PET-Untersuchung mit Fluor-18, Altersbestimmung und Prüfen von Schweißnähten."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 5: Wirkung und Strahlenschutz",
    "aufgaben": [
     "kp-strahlenkrankheit-luecke",
     "kp-dosis-tab",
     "kp-radon-mc",
     "kp-abstand-mc",
     "kp-schutz",
     "kp-jod-mc",
     "kp-lebensmittel-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Radioaktivität | instabile Kerne wandeln sich von selbst um und senden Strahlung aus |\n> | α-Strahlung | Heliumkerne; Papier hält sie auf; im Körper sehr gefährlich |\n> | β-Strahlung | β⁻: Elektronen (Neutron → Proton), β⁺: Positronen (Proton → Neutron); Aluminium hält sie auf |\n> | γ-Strahlung | energiereiche Strahlung; Blei oder Beton schwächen sie ab |\n> | Halbwertszeit | Zeit, nach der die Hälfte der Kerne zerfallen ist |\n> | Aktivität | Zerfälle pro Sekunde in Becquerel (Bq) |\n> | Dosis | Energiedosis in Gray, Äquivalentdosis in Sievert; Österreich rund 6 mSv pro Jahr, am meisten durch Radon |\n> | Strahlenschutz | Abstand, Abschirmen, kurze Aufenthaltsdauer, nicht aufnehmen |\n\n**Ötzi in drei Sätzen:** Nach seinem Tod hat Ötzi kein neues C-14 mehr aufgenommen. Das vorhandene C-14 zerfällt mit einer Halbwertszeit von rund 5700 Jahren. In seinen Knochen ist noch etwas mehr als die Hälfte davon übrig, also ist er etwas jünger als 5700 Jahre: rund 5300 Jahre."
   }
  ]
 },
 {
  "id": "v-ph1-grundlagen",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Grundlagen: Größen, Einheiten und Vektoren",
  "beschr": "Vorspann: Größen und Einheiten, Vorsilben, von m/s zu km/h, wie genau eine Messung ist, Skalar und Vektor, Bezugssystem und Massenpunkt. Etwa 45 Minuten.",
  "thema": "Bewegungen",
  "schritte": [
   {
    "typ": "text",
    "titel": "Physik misst: Größen und Einheiten",
    "text": "**„Das Auto fährt 80.“ Ist das eine physikalische Angabe?** Was glaubst du: Was fehlt da?\n\n[[Klick]]\n\nDie **Einheit**. Ohne sie weiß niemand, was gemeint ist:\n\n| 80 … | … ist ungefähr so schnell wie |\n| 80 km/h | [[+]] ein Auto auf der Landstraße |\n| 80 m/s | [[+]] ein Rennwagen in der Formel 1 |\n\n[[Klick]]\n\n> **Physikalische Größe = Zahlenwert · Einheit**\n> [[Skizze ph-mb-groesse]]\n\n[[Klick]]\n\nSieben **Basiseinheiten** reichen für die ganze Physik. Die wichtigsten für uns:\n\n| Größe | Formel­zeichen | Basis­einheit |\n| Länge, Weg | l, s | [[+]] Meter (m) |\n| Zeit | t | [[+]] Sekunde (s) |\n| Masse | m | [[+]] Kilogramm (kg) |\n| Strom­stärke | I | [[+]] Ampere (A) |\n| Temperatur | T | [[+]] Kelvin (K) |\n\n[[Klick]]\n\n**Kurz geschrieben:** Eckige Klammern heißen „Einheit von“.\n\n~ [t] = 1 s\n\nGelesen: „Die Einheit von t ist eine Sekunde.“\n\n[[Klick]]\n\n**Was ist [m]: ein Meter oder ein Kilogramm?** Was glaubst du?\n\n[[Klick]]\n\n~ [m] = 1 kg\n\nIn der Klammer steht immer das **Formelzeichen**, hier die Masse m. Der Meter gehört zum Weg: [s] = 1 m.\n\n[[Klick]]\n\n> **[t] = 1 s** heißt: Die Einheit von t ist eine Sekunde.\n> In den Klammern steht das Formelzeichen, nie die Einheit.\n\n[[Klick]]\n\nAlle anderen Einheiten sind aus den Basiseinheiten zusammengesetzt. Geschwindigkeit ist Weg durch Zeit:\n\n~ [v] = [[1 m | 1 s]] [[+]] = 1 m/s"
   },
   {
    "typ": "text",
    "titel": "Temperatur: Grad Celsius und Kelvin",
    "text": "**Heißer geht immer. Geht es auch immer kälter?** Was glaubst du?\n\n[[Klick]]\n\nNein. Temperatur heißt: So stark bewegen sich die Teilchen. Je kälter, desto ruhiger werden sie. Irgendwann geht es nicht mehr ruhiger.\n\n**Stehen sie dann ganz still?** Fast. Laut Quantenphysik bleibt auch am kältesten Punkt eine winzige Restbewegung. Mehr dazu später in der Quantenphysik.\n\n[[Klick]]\n\n[[Bild ph-temperatur]]\n\n**Grad Celsius** ist mit Wasser festgelegt: Bei 0 °C schmilzt Eis, bei 100 °C siedet Wasser. Dazwischen liegen 100 gleiche Teile.\n\n**Kelvin** beginnt beim absoluten Nullpunkt. Die Schritte sind gleich groß wie bei Grad Celsius.\n\n| | in °C | in K |\n| absoluter Nullpunkt | −273 | [[+]] 0 |\n| Eis schmilzt | 0 | [[+]] 273 |\n| Wasser siedet | 100 | [[+]] 373 |\n\n[[Klick]]\n\n**Im Klassenzimmer hat es 20 °C. Wie viel Kelvin sind das?**\n\n~ T = 20 + 273 [[+]] = 293 K\n\n**Und wenn es um 5 °C wärmer wird?** Dann sind es auch 5 K mehr:\n\n~ T = 293 + 5 [[+]] = 298 K\n\n[[Klick]]\n\n> **Absoluter Nullpunkt:** die tiefste mögliche Temperatur, 0 K = −273 °C (genau −273,15 °C).\n> **Umrechnen:** von °C auf K plus 273, von K auf °C minus 273."
   },
   {
    "typ": "text",
    "titel": "Vorsilben und Umrechnen",
    "text": "**Ein Kraftwerk leistet 1 000 000 000 Watt, ein Haar ist 0,000 1 m dick.** Wer will so viele Nullen schreiben? Dafür gibt es **Vorsilben**:\n\n| Vorsilbe | Faktor | Beispiel |\n| G (Giga) | 10⁹ | [[+]] 1 GW = 1 000 000 000 W |\n| M (Mega) | 10⁶ | [[+]] 1 MW = 1 000 000 W |\n| k (Kilo) | 10³ | [[+]] 1 km = 1000 m |\n| m (Milli) | 10⁻³ | [[+]] 1000 mm = 1 m |\n| µ (Mikro) | 10⁻⁶ | [[+]] 1000 µm = 1 mm |\n| n (Nano) | 10⁻⁹ | [[+]] 1000 nm = 1 µm |\n\n[[Klick]]\n\n**Umrechnen** heißt: die Vorsilbe durch ihren Faktor ersetzen.\n\n**2,5 km in m:**\n\n~ s = 2,5 ⟦k⟧m [[+]] = 2,5 · ⟦1000⟧ m [[+]] = 2500 m\n\n**350 g in kg:**\n\n~ m = 350 g [[+]] = [[350 | 1000]] kg [[+]] = 0,35 kg\n\n[[Klick]]\n\nBei der **Zeit** geht es nicht mit 1000, sondern mit 60. **3 Stunden in Sekunden:**\n\n~ 1 h = 60 · 60 s [[+]] = 3600 s\n~ t = 3 · 3600 s [[+]] = 10 800 s"
   },
   {
    "typ": "text",
    "titel": "Von m/s zu km/h",
    "text": "**Tom geht 1 m in jeder Sekunde. Wie weit kommt er in einer Stunde?** Schätze zuerst, dann lass ihn losgehen.\n\n[[Animation kmh]]\n\n[[Klick]]\n\nEine Minute hat 60 Sekunden, eine Stunde hat 60 Minuten. Also zweimal mal 60:\n\n| Zeit | Weg bei 1 m/s |\n| 1 s | [[+]] 1 m |\n| 1 min | [[+]] 60 · 1 m = 60 m |\n| 1 h | [[+]] 60 · 60 m = 3600 m |\n\n[[Klick]]\n\nIn einer Stunde schafft er 3600 m, das sind 3,6 km. Also:\n\n~ 1 m/s = 3,6 km/h\n\n[[Klick]]\n\n> **1 m/s = 3,6 km/h**\n> [[Skizze ph-mb-kmh]]\n> **Kontrolle:** Die Zahl bei km/h ist immer die größere.\n\n[[Klick]]\n\n**10 m/s in km/h:** mal 3,6\n\n~ v = 10 · 3,6 [[+]] = 36 km/h\n\n[[Klick]]\n\n**72 km/h in m/s:** durch 3,6\n\n~ v = 72 : 3,6 [[+]] = 20 m/s\n\n[[Klick]]\n\n**Diese Paare begegnen dir oft.** Rechne im Kopf:\n\n| | in m/s | umrechnen | in km/h |\n| Rad | 5 | [[Skizze ph-pf-mal]] | [[+]] 18 |\n| Auto in der Siedlung | 10 | [[Skizze ph-pf-mal]] | [[+]] 36 |\n| Auto auf der Landstraße | [[+]] 20 | [[Skizze ph-pf-durch]] | 72 |\n| Auto auf der Autobahn | [[+]] 30 | [[Skizze ph-pf-durch]] | 108 |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Einheiten umrechnen",
    "aufgaben": [
     "g-vorsilben",
     "ph1-gl-kmh-linie-tab",
     "ph1-gl-kmh-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Wie genau ist eine Messung?",
    "text": "**Tom läuft 20 m, fünf Freunde stoppen gleichzeitig mit der Handstoppuhr. Zeigen alle Uhren dieselbe Zeit?**\n\n[[Animation stopper]]\n\n| | Was glaubst du? |\n| A | Ja, es ist ja derselbe Lauf. |\n| B | Nein, und vier der fünf haben falsch gestoppt. |\n| C | Nein, das ist bei jeder Messung so. |\n\n[[Klick]]\n\n**C.** Niemand drückt genau im richtigen Moment. Verlässlicher als eine einzelne Uhr ist der **Mittelwert**:\n\n| | Mia | Ali | Eva | Jan | Lea |\n| t in s | [[+]] 3,4 | [[+]] 3,2 | [[+]] 3,5 | [[+]] 3,3 | [[+]] 3,6 |\n\n[[Klick]]\n\n~ Summe = (3,4 + 3,2 + 3,5 + 3,3 + 3,6) s [[+]] = 17,0 s\n~ Mittelwert = [[Summe | Anzahl]] [[+]] = [[17,0 s | 5]] [[+]] = 3,4 s\n\n[[Klick]]\n\n**Und beim Lineal? Wie lang ist dieser Bleistift?**\n\n[[Bild ph-ablesen]]\n\n| | Ablesung |\n| ganze cm | [[+]] 7 cm |\n| mm-Striche davor | [[+]] 3, also 7,3 cm |\n| dazwischen geschätzt | [[+]] eine halbe Teilung, 0,05 cm |\n| Ergebnis | [[+]] **7,35 cm** |\n\n[[Klick]]\n\n> **Jede Messung hat eine Unsicherheit.**\n> **Skala:** auf eine halbe Teilung genau schätzen, nicht mehr Stellen anschreiben.\n> **Mehrmals messen** und den Mittelwert nehmen.\n\n[[Klick]]\n\n> **Mini-Experiment, Reaktionszeit:** Dein Nachbar hält ein Lineal senkrecht, du hältst Daumen und Zeigefinger offen bei der Null. Es fällt ohne Vorwarnung, du greifst zu. Fünfmal messen, Mittelwert bilden. Wer im Kurs ist am schnellsten?\n> | gefallen um | 5 cm | 11 cm | 20 cm |\n> | Reaktionszeit | 0,10 s | 0,15 s | 0,20 s |\n> Warum das so ist, zeigt der [[Lernpfad: Freier Fall und Würfe]]."
   },
   {
    "typ": "text",
    "titel": "Skalar und Vektor",
    "text": "**Ein Riesenrad dreht sich ganz gleichmäßig, jede Gondel ist mit 2,7 km/h unterwegs. Bleibt die Geschwindigkeit von Toms Gondel gleich?** Entscheide dich zuerst allein, dann besprich es mit deinem Nachbarn.\n\n[[Animation gondelfahrt]]\n\n[[Klick]]\n\n| | links | oben | rechts | unten |\n| Tempo | [[+]] 2,7 km/h | [[+]] 2,7 km/h | [[+]] 2,7 km/h | [[+]] 2,7 km/h |\n| Richtung | [[+]] ↑ | [[+]] → | [[+]] ↓ | [[+]] ← |\n\n[[Klick]]\n\nNein! Das **Tempo** bleibt gleich, aber die **Richtung** ändert sich dauernd. Zur Geschwindigkeit gehört beides.\n\n[[Klick]]\n\n> **Vektor:** Größe mit Betrag **und Richtung**, gezeichnet als Pfeil.\n> [[Skizze ph-vektor]]\n> **Skalar:** Größe ohne Richtung, nur Zahl mit Einheit.\n\n[[Klick]]\n\n| | Skalar oder Vektor? |\n| Masse 70 kg | [[+]] Skalar |\n| Geschwin­digkeit 20 m/s nach Norden | [[+]] Vektor |\n| Zeit 12 s | [[+]] Skalar |\n| Kraft 500 N nach oben | [[+]] Vektor |\n\n[[Klick]]\n\nEin Vektor ändert sich, wenn sich sein Betrag **oder** seine Richtung ändert. In der Physik heißt jede Änderung der Geschwindigkeit **Beschleunigung**. Toms Gondel wird also dauernd beschleunigt, obwohl sie nie schneller wird. Mehr dazu im [[Lernpfad: Kreisbewegung und Drehimpuls]]."
   },
   {
    "typ": "text",
    "titel": "Vektoren addieren: im Boot über den Fluss",
    "text": "**Tom rudert mit 3 m/s genau auf den Steg am anderen Ufer zu. Der Fluss strömt mit 4 m/s. Wo kommt er an?**\n\n[[Animation bootfluss]]\n\n[[Klick]]\n\n**Wie schnell ist das Boot gegenüber dem Ufer?** 3 + 4 = 7 stimmt nicht, denn die beiden Pfeile zeigen in verschiedene Richtungen. Man hängt sie aneinander:\n\n[[Bild ph-boot]]\n\n~ v² = 3² + 4² [[+]] = 9 + 16 [[+]] = 25\n~ v = √25 [[+]] = 5 m/s\n\n[[Klick]]\n\n> **Vektoren addieren:** Pfeile aneinanderhängen. Der Summenpfeil geht vom Anfang des ersten zur Spitze des letzten.\n> Stehen sie im rechten Winkel aufeinander, hilft der Satz des Pythagoras.\n\n[[Klick]]\n\n**Und wie weit neben dem Steg landet Tom?** Der Fluss ist 60 m breit. Quer schafft das Boot 3 m in jeder Sekunde, der Fluss trägt es 4 m in jeder Sekunde mit:\n\n~ Zeit für die Überfahrt: t = 60 : 3 [[+]] = 20 s\n~ Weg mit dem Fluss: s = 4 · 20 [[+]] = 80 m"
   },
   {
    "typ": "text",
    "titel": "Bezugssystem und Massenpunkt",
    "text": "**Mia sitzt im Zug, vor ihr steht ein Kaffeebecher. Bewegt sich der Becher?** Schau zuerst mit Tom vom Bahnsteig, dann mit Mia aus dem Zug.\n\n[[Animation zugblick]]\n\n[[Klick]]\n\n| | Becher | Tom |\n| Tom schaut vom Bahnsteig | [[+]] 100 km/h | [[+]] ruht |\n| Mia schaut aus dem Zug | [[+]] ruht | [[+]] 100 km/h nach hinten |\n\n[[Klick]]\n\nBeide haben recht. Es kommt darauf an, **worauf man die Bewegung bezieht**.\n\n> **Bezugssystem:** Ruhe und Bewegung gibt es nur gegenüber einem gewählten Bezugssystem. Meist wählen wir den Boden.\n\n[[Klick]]\n\n**Stellung nehmen:** „Die Sonne geht im Osten auf und wandert über den Himmel.“ Ist dieser Satz falsch?\n\n[[Klick]]\n\nNein. Vom Erdboden aus gesehen wandert die Sonne über den Himmel, von der Sonne aus gesehen dreht sich die Erde. Für die Planetenbahnen ist die zweite Beschreibung viel einfacher (siehe [[Lernpfad: Weltbilder und Kepler]]).\n\n[[Klick]]\n\n**Noch eine Vereinfachung:** Oft reicht es zu wissen, **wo** ein Körper ist. Dann behandeln wir ihn wie einen Punkt.\n\n[[Bild ph-massenpunkt]]\n\n> **Modell Massenpunkt:** Die ganze Masse denken wir uns in einem Punkt. Das passt, wenn nur der Ort zählt, nicht wenn sich der Körper dreht oder verformt."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Vektoren und Bezugssysteme",
    "aufgaben": [
     "ph1-gl-boot-tab",
     "ph1-gl-bezug-mc",
     "ph1-gl-massenpunkt-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Größe | Zahlenwert · Einheit, zum Beispiel m = 70 kg |\n> | Basiseinheiten | m, s, kg, A, K; alle anderen daraus zusammen­gesetzt |\n> | Eckige Klammern | „Einheit von“: [t] = 1 s, [m] = 1 kg |\n> | Temperatur | 0 K = −273 °C ist der absolute Nullpunkt; von °C auf K plus 273 |\n> | Vorsilben | G 10⁹, M 10⁶, k 10³, m 10⁻³, µ 10⁻⁶, n 10⁻⁹ |\n> | Tempo umrechnen | 1 m/s = 3,6 km/h: auf km/h mal 3,6, auf m/s durch 3,6 |\n> | Messen | halbe Teilung schätzen; mehrmals messen, Mittelwert nehmen |\n> | Skalar | nur Zahl mit Einheit (Masse, Zeit) |\n> | Vektor | Betrag und Richtung, ein Pfeil (Geschwin­digkeit, Kraft) |\n> | Bezugs­system | Ruhe und Bewegung sind relativ, meist zum Boden |\n> | Massenpunkt | Modell: ganze Masse in einem Punkt, nur der Ort zählt |\n\n**Rückblick:** Am Anfang hast du überlegt, ob „Das Auto fährt 80“ eine physikalische Angabe ist und ob die Geschwindigkeit der Gondel gleich bleibt. Was hast du vorher geglaubt, was weißt du jetzt? Schreib zwei Sätze ins Heft.\n\n**Weiter geht es** mit der ersten richtigen Bewegung: [[Lernpfad: Gleichförmig und beschleunigt]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-gl-st-einheit-luecke",
     "ph1-gl-st-kurve-mc",
     "g-runden"
    ]
   }
  ]
 },
 {
  "id": "v-ph1-bewegung",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Gleichförmig und beschleunigt",
  "beschr": "Vom 100-m-Lauf zum Bremsweg: Geschwindigkeit, gleichförmige und beschleunigte Bewegung, s-t- und v-t-Diagramme, die während der Fahrt entstehen. Etwa 45 Minuten.",
  "thema": "Bewegungen",
  "schritte": [
   {
    "typ": "text",
    "titel": "Wie schnell ist ein Sprinter?",
    "text": "**Usain Bolt lief 2009 in Berlin die 100 m in 9,58 s, Weltrekord bis heute.** Wie schnell war er?\n\n[[Klick]]\n\nDafür brauchen wir den zurückgelegten Weg **Δs** und die Zeit **Δt**. Das Zeichen Δ („Delta“) steht für eine Differenz.\n\n~ Weg: Δs = 100 m\n~ Zeit: Δt = 9,58 s\n~ Geschwindigkeit: v = [[Δs | Δt]] = [[100 m | 9,58 s]] ≈ 10,4 m/s\n~ in km/h: v = 10,4 · 3,6 ≈ 37,4 km/h\n\nDas ist seine **mittlere Geschwindigkeit**: In jeder Sekunde kam er im Schnitt 10,4 m weiter. (Warum mal 3,6? Siehe [[Lernpfad: Grundlagen: Größen, Einheiten und Vektoren]].)\n\n[[Klick]]\n\n> **Mittlere Geschwindigkeit:** zurückgelegter Weg durch die dafür gebrauchte Zeit.\n> ~ v = [[Δs | Δt]]\n> | Zeichen | Bedeutung | Einheit |\n> | v | Geschwin­digkeit | [v] = 1 m/s |\n> | Δs | gelaufener Weg | [Δs] = 1 m |\n> | Δt | Zeit dafür | [Δt] = 1 s |"
   },
   {
    "typ": "text",
    "titel": "War Bolt immer gleich schnell?",
    "text": "**Im Durchschnitt lief Bolt 10,4 m/s. War er am Start, in der Mitte und am Ende gleich schnell?** Entscheide dich zuerst allein, dann besprich es mit deinem Nachbarn.\n\n[[Animation sprint]]\n\n[[Klick]]\n\n**Wo ist Bolt alle 2 Sekunden?** (auf Meter gerundet)\n\n| Zeit t in s | 0 | 2 | 4 | 6 | 8 |\n| Weg s in m | 0 | [[+]] 11 | [[+]] 33 | [[+]] 56 | [[+]] 81 |\n\n[[Klick]]\n\n**Wie schnell war er zwischen 2 s und 4 s?**\n\n[[Bild ph-bolt-dreieck]]\n\n~ Δs = 33 m − 11 m = 22 m\n~ Δt = 4 s − 2 s = 2 s\n~ v = [[Δs | Δt]] = [[22 m | 2 s]] = 11 m/s\n\n[[Klick]]\n\n**Und davor und danach?** Δt ist immer 2 s.\n\n| Zeit in s | 0–2 | 2–4 | 4–6 | 6–8 |\n| Δs in m | [[+]] 11 | 22 | [[+]] 23 | [[+]] 25 |\n| v in m/s | [[+]] 5,5 | 11 | [[+]] 11,5 | [[+]] 12,5 |\n\n[[Klick]]\n\nBolt war also nicht immer gleich schnell. In gleichen Zeiten kommt er immer weiter: Er **beschleunigt**, am Start am stärksten. Erst kurz vor dem Ziel wird er wieder ein wenig langsamer.\n\n> **Mittlere Geschwindigkeit:** Durchschnitt über eine ganze Strecke.\n> **Momentangeschwindigkeit:** Geschwindigkeit in einem bestimmten Zeitpunkt, so wie auf dem Tacho oder am Sportradar."
   },
   {
    "typ": "text",
    "titel": "Gleichförmig: immer gleich schnell",
    "text": "**Mia fährt mit dem E-Scooter, 5 m in jeder Sekunde.** Wie wird das Weg-Zeit-Diagramm ihrer Fahrt aussehen? Skizziere es zuerst ins Heft, dann lass Mia losfahren.\n\n[[Animation gleichst]]\n\n[[Klick]]\n\nIn gleichen Zeiten legt Mia gleiche Wege zurück. So eine Bewegung heißt **gleichförmig**. Im Diagramm entsteht eine **Gerade**.\n\n[[Klick]]\n\n**Was sagt die Steigung dieser Geraden?** Wir lesen zwei Punkte ab:\n\n[[Bild ph-st-dreieck]]\n\n| Zeit t | 5 s | 8 s |\n| Weg s | [[+]] 25 m | [[+]] 40 m |\n\n~ Δs = 40 m − 25 m = 15 m\n~ Δt = 8 s − 5 s = 3 s\n~ Steigung = [[Δs | Δt]] = [[15 m | 3 s]] = 5 m/s\n\n[[Klick]]\n\nDas ist genau Mias Geschwindigkeit.\n\n> **Im Weg-Zeit-Diagramm ist die Steigung die Geschwindigkeit.**\n> ~ v = [[Δs | Δt]]\n> **In Worten:** Doppelte Steigung: doppelte Geschwindigkeit."
   },
   {
    "typ": "text",
    "titel": "Was zeigt Mias Tacho?",
    "text": "**Mia fährt noch einmal, immer mit 5 m/s.** Wie sieht jetzt das Geschwindigkeit-Zeit-Diagramm aus? Achte auf die Fläche unter der blauen Linie.\n\n[[Animation gleichvt]]\n\n[[Klick]]\n\n**Wie groß ist diese Fläche?** Sie ist ein Rechteck.\n\n[[Bild ph-fl-rechteck]]\n\n~ t = 10 s\n~ v = 5 m/s\n~ Fläche: s = v · t\n~ s = 5 · 10 = 50 m\n\n[[Klick]]\n\nSo weit ist Mia in 10 s gefahren: Die Fläche unter der Linie ist der **Weg**.\n\n[[Klick]]\n\n> **Gleichförmige Bewegung (gleichförmige Translation):** Die Geschwindigkeit bleibt nach Betrag und Richtung gleich.\n> ~ s = v · t\n> | Weg-Zeit-Diagramm | Geschwin­digkeit-Zeit-Diagramm |\n> | [[Skizze ph-mb-st1]] | [[Skizze ph-mb-vt1]] |\n> | Gerade, **Steigung = Geschwin­digkeit** | waagrechte Linie, **Fläche = Weg** |\n> **In Worten:** Doppelte Zeit oder doppelte Geschwindigkeit: doppelter Weg."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Geschwindigkeit",
    "aufgaben": [
     "ph1-bw-botin-tab",
     "g-kmh"
    ]
   },
   {
    "typ": "text",
    "titel": "Ist das Diagramm realistisch?",
    "text": "**Schau dir das Diagramm der Radbotin noch einmal an. Kann Mia wirklich so fahren?** Nimm Stellung: Was passiert genau bei t = 10 s und bei t = 20 s?\n\n[[Klick]]\n\n[[Bild ph-knick]]\n\n**Mögliche Antwort:** Nein. An den Knicken springt ihre Geschwindigkeit:\n\n| Knick | kurz davor | kurz danach |\n| t = 10 s | [[+]] 8 m/s | [[+]] 0 m/s |\n| t = 20 s | [[+]] 0 m/s | [[+]] 6 m/s |\n\nMia müsste **unendlich stark bremsen** und danach **unendlich stark beschleunigen**. Das schafft niemand.\n\nIn Wirklichkeit dauern Bremsen und Anfahren ein paar Sekunden. Die Linie hat dort eine Rundung statt eines Knicks.\n\n[[Klick]]\n\n**Warum zeichnen wir es trotzdem so?** Weil man damit einfach rechnen kann. Bei einer längeren Fahrt machen die paar Sekunden kaum etwas aus.\n\n> **Vereinfachen gehört zur Physik:** Wir lassen Unwichtiges weg, damit wir rechnen können. So ein vereinfachtes Bild heißt **Modell**. Man muss aber wissen, was man weggelassen hat."
   },
   {
    "typ": "text",
    "titel": "Beschleunigen: Tom fährt an",
    "text": "**Tom steht an der Ampel, sie wird grün.** Schau zuerst nur auf die Straße: Wie viele Meter schafft er in der 1. Sekunde, wie viele in der 2., in der 3.?\n\n[[Animation anfahrtv]]\n\n[[Klick]]\n\n| Sekunde | 1. | 2. | 3. | 4. |\n| Weg in dieser Sekunde | [[+]] 1 m | [[+]] 3 m | [[+]] 5 m | [[+]] 7 m |\n\n[[Klick]]\n\nTom wird also immer schneller.\n\n[[Klick]]\n\n**Wie stark ändert sich seine Geschwindigkeit?** Wir lesen im Diagramm zwei Punkte ab:\n\n[[Bild ph-vt-dreieck]]\n\n| Zeit t | 2 s | 5 s |\n| Geschwin­digkeit v | [[+]] 4 m/s | [[+]] 10 m/s |\n\n~ Δv = 10 m/s − 4 m/s = 6 m/s\n~ Δt = 5 s − 2 s = 3 s\n~ a = [[Δv | Δt]] = [[6 m/s | 3 s]] = 2 m/s²\n\n[[Klick]]\n\nIn jeder Sekunde wird Tom um 2 m/s schneller. Das ist seine **Beschleunigung a**.\n\n[[Klick]]\n\n> **Beschleunigung:** Änderung der Geschwindigkeit pro Zeit.\n> ~ a = [[Δv | Δt]]\n> | Zeichen | Bedeutung | Einheit |\n> | a | Beschleu­nigung | [a] = 1 m/s pro s = 1 m/s² |\n> | Δv | Änderung von v | [Δv] = 1 m/s |\n> | Δt | Zeit dafür | [Δt] = 1 s |\n> Beim Bremsen ist Δv negativ (Verzögerung).\n> **In Worten:** Gleiche Änderung von v in der halben Zeit: doppelte Beschleunigung."
   },
   {
    "typ": "text",
    "titel": "Wie weit kommt Tom?",
    "text": "**Tom fährt aus dem Stand an, a = 2 m/s². Wie weit kommt er in 6 s?** Der Weg ist wieder die Fläche unter der blauen Linie. Welche Form hat sie jetzt?\n\n[[Klick]]\n\nZuerst die Geschwindigkeit nach 6 s:\n\n~ v = a · t\n~ v = 2 · 6 = 12 m/s\n\n[[Klick]]\n\n[[Bild ph-fl-dreieck]]\n\nDie Fläche ist jetzt ein **Dreieck**, genau das halbe Rechteck:\n\n~ t = 6 s\n~ v = 12 m/s\n~ Fläche: s = [[t · v | 2]]\n~ s = [[6 · 12 | 2]] = 36 m\n\n[[Klick]]\n\n**Das geht auch allgemein.** Für v setzen wir a · t ein:\n\n[[Bild ph-fl-dreieck-a]]\n\n~ s = [[t · ⟦v⟧ | 2]] [[+]] = [[t · ⟦a · t⟧ | 2]] [[+]] = [[a · t² | 2]]\n\n[[Klick]]\n\n**Und das Weg-Zeit-Diagramm?** Wird es wieder eine Gerade? Was glaubst du?\n\n[[Animation anfahrts]]\n\n[[Klick]]\n\n**Und die Beschleunigung?** Sie ist die ganze Zeit gleich groß. Das Beschleunigung-Zeit-Diagramm (kurz a-t-Diagramm) zeigt eine waagrechte Linie:\n\n[[Bild ph-at]]\n\n[[Klick]]\n\n> **Gleichmäßig beschleunigte Bewegung aus dem Stand** (a bleibt gleich):\n> ~ v = a · t\n> ~ s = [[a · t² | 2]]\n> Die zweite Formel heißt **Weg-Zeit-Gesetz**. Wir nennen sie auch **Galileo-Formel**: Galileo Galilei entdeckte sie um 1600 mit Kugeln, die eine schiefe Rinne hinunterrollen.\n> | Weg-Zeit-Diagramm | Geschwin­digkeit-Zeit-Diagramm |\n> | [[Skizze ph-mb-st2]] | [[Skizze ph-mb-vt2]] |\n> | **Parabel** | steigende Gerade, **Steigung = a, Fläche = Weg** |\n> **In Worten:** Doppelte Zeit: doppelte Geschwindigkeit, aber vierfacher Weg."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Diagramme lesen",
    "aufgaben": [
     "ph1-bw-ampel-tab",
     "b-st-klick"
    ]
   },
   {
    "typ": "text",
    "titel": "Bremsen: Warum Tempo so viel ausmacht",
    "text": "**Landstraße, 90 km/h. Plötzlich steht 50 m vor dir ein Reh. Geht sich das aus?** Entscheide dich, dann schau zu.\n\n[[Animation bremsen]]\n\n[[Klick]]\n\nZuerst vergeht rund eine Sekunde, bis der Fuß auf der Bremse ist. In dieser Zeit fährt das Auto ungebremst weiter, das ist der **Reaktionsweg**. Erst dann beginnt der **Bremsweg**.\n\n[[Klick]]\n\n**Wie lang ist der Bremsweg?** Er ist wieder die Fläche unter der blauen Linie, ein Dreieck:\n\n[[Bild ph-fl-brems]]\n\nDie Bremszeit t kennen wir noch nicht:\n\n~ v = a · t | : a\n~ t = [[v | a]]\n\n[[Klick]]\n\nDas setzen wir für t ein:\n\n~ s = [[v | 2]] · ⟦t⟧ [[+]] = [[v | 2]] · ⟦[[v | a]]⟧ [[+]] = [[v² | 2 · a]]\n\n[[Klick]]\n\n> **Zeitfreie Gleichung und Bremsweg:**\n> [[Skizze ph-mb-brems]]\n> ~ v² = 2 · a · s\n> ~ s = [[v² | 2 · a]]\n> Der Bremsweg wächst mit dem **Quadrat** der Geschwindigkeit: doppeltes Tempo, vierfacher Bremsweg.\n> **Anhalteweg = Reaktionsweg + Bremsweg**"
   },
   {
    "typ": "text",
    "titel": "Geht es sich mit dem Reh aus?",
    "text": "**Bleibt Tom vor dem Reh stehen?** Berechne seinen Anhalteweg.\n\n[[Bild ph-reh]]\n\n| Gegeben | Wert |\n| Tempo | [[+]] 90 km/h |\n| Abstand zum Reh | [[+]] 50 m |\n| Reaktionszeit | [[+]] 1 s |\n| Bremsverzögerung (trockener Asphalt) | [[+]] a = 10 m/s² |\n\n[[Klick]]\n\n~ Tempo: v = 90 : 3,6 = 25 m/s\n~ Reaktionsweg: s₁ = v · t = 25 · 1 = 25 m\n~ Bremsweg: s₂ = [[v² | 2 · a]] = [[25² | 2 · 10]] = [[625 | 20]] ≈ 31 m\n~ Anhalteweg: s₁ + s₂ = 25 + 31 = 56 m\n\nDas sind um 6 m zu viel.\n\n[[Klick]]\n\n**Und mit 72 km/h, also 20 m/s?** Rechne genauso:\n\n|  | 90 km/h | 72 km/h |\n| Reaktions­weg | 25 m | [[+]] 20 m |\n| Bremsweg | 31 m | [[+]] 20 m |\n| Anhalteweg | 56 m | [[+]] 40 m |\n\nDas Reh lebt.\n\n[[Klick]]\n\n**Stellung nehmen:** In vielen Städten gilt in Wohngebieten Tempo 30 statt 50. Eine Autofahrerin sagt: „Das bringt fast nichts, 20 km/h weniger.“ Nimm aus physikalischer Sicht Stellung. Nenne zwei Argumente.\n\n[[Klick]]\n\n**Mögliche Antwort:** Nach wie vielen Metern steht das Auto?\n\n[[Bild ph-tempo30]]\n\n**1. Argument:** Der Bremsweg wächst mit dem Quadrat der Geschwindigkeit. Mit Tempo 30 ist er nicht einmal halb so lang.\n\n[[Klick]]\n\n**2. Argument:** Läuft 15 m vor dem Auto ein Kind auf die Straße, steht das Auto mit Tempo 30 rechtzeitig. Mit Tempo 50 hat es da gerade erst zu bremsen begonnen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 3: Bremsen im Diagramm",
    "aufgaben": [
     "ph1-bw-anhalte-tab",
     "ph1-bw-nass-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | gleich­förmig | v bleibt gleich, s = v · t; s-t-Gerade, v-t waagrecht, Fläche = Weg |\n> | beschleu­nigt | a = Δv/Δt in m/s², aus dem Stand v = a · t und s = a · t²/2 (Galileo-Formel); s-t-Parabel, a-t waagrecht |\n> | zeitfrei | v² = 2 · a · s, Bremsweg wächst mit dem Quadrat der Geschwin­digkeit |\n> | Diagramme | Steigung der s-t-Linie = Geschwin­digkeit, Steigung der v-t-Linie = Beschleu­nigung, Fläche unter der v-t-Linie = Weg |\n\n**Rückblick:** Am Anfang hast du überlegt, ob ein Sprinter die ganze Zeit gleich schnell ist, und ob sich das Bremsen vor dem Reh ausgeht. Was hast du vorher geglaubt, was weißt du jetzt? Schreib zwei Sätze ins Heft.\n\n**Zum Weiterdenken:** Warum braucht ein Auto zum Anfahren und zum Bremsen eine Kraft, zum Dahinrollen aber fast keine? Das klärt der [[Lernpfad: Newtons Gesetze]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-bw-st-ueberholen",
     "ph1-bw-st-diagramm",
     "ph1-bw-st-tempo"
    ]
   }
  ]
 },
 {
  "id": "v-ph1-fall",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Freier Fall und Würfe",
  "beschr": "Was fällt schneller? Erdbeschleunigung, Fallformeln, Luftwiderstand und Fallschirm, Unabhängigkeitsprinzip, waagrechter und schiefer Wurf im Sport. Mit Animationen in Zeitlupe. Etwa 45 Minuten.",
  "thema": "Bewegungen",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was fällt schneller?",
    "text": "**Du lässt eine Stahlkugel und eine gleich große Holzkugel gleichzeitig aus 2 m Höhe fallen. Welche ist zuerst unten?** Entscheide dich zuerst allein, dann besprich es mit deinem Nachbarn.\n\n[[Klick]]\n\nDie meisten Menschen sagen: die schwere. Das dachte auch Aristoteles vor 2300 Jahren. Galilei zeigte um 1600, dass es nicht stimmt: Die Kugeln kommen gleichzeitig an.\n\n[[Klick]]\n\n**Und Hammer und Feder?** Das probierte 1971 der Astronaut David Scott auf dem Mond aus. Vergleiche mit der Erde:\n\n[[Animation hammerfeder]]\n\n[[Klick]]\n\n| | Erde | Mond |\n| Luft | [[+]] ja | [[+]] nein |\n| Hammer und Feder | [[+]] Hammer zuerst unten | [[+]] gleichzeitig unten |\n\n[[Klick]]\n\nDie Feder fällt bei uns nur deshalb langsamer, weil die Luft sie bremst.\n\n> **Freier Fall:** Fall ohne Luftwiderstand.\n> **Im freien Fall sind alle Körper gleich schnell,** egal wie schwer sie sind."
   },
   {
    "typ": "text",
    "titel": "Die Erdbeschleunigung g",
    "text": "**Ein Stein fällt in eine tiefe Schlucht. Wie schnell ist er nach 1 s, nach 2 s, nach 3 s?** Was glaubst du?\n\n[[Klick]]\n\nMessungen zeigen: **In jeder Sekunde wird der Stein um rund 10 m/s schneller.**\n\n| Zeit t | 0 s | 1 s | 2 s | 3 s |\n| v gemessen | 0 m/s | [[+]] 9,81 m/s | [[+]] 19,62 m/s | [[+]] 29,43 m/s |\n| v gerundet | 0 m/s | [[+]] 10 m/s | [[+]] 20 m/s | [[+]] 30 m/s |\n\n[[Klick]]\n\n[[Bild ph-fall-v]]\n\n**Wie groß ist seine Beschleunigung?** Wir nehmen die gerundeten Werte bei 1 s und bei 3 s:\n\n~ Δv = 30 m/s − 10 m/s = 20 m/s\n~ Δt = 3 s − 1 s = 2 s\n~ a = [[Δv | Δt]] ≈ [[20 m/s | 2 s]] = 10 m/s²\n\n[[Klick]]\n\n> **Erdbeschleunigung g:** Beschleunigung beim freien Fall auf der Erde.\n> ~ g = 9,81 m/s² (bei uns in Österreich)\n> Zum Kopfrechnen runden wir, der Fehler ist nur 2 %:\n> ~ g ≈ 10 m/s²"
   },
   {
    "typ": "text",
    "titel": "Halbe Zeit, halber Weg?",
    "text": "**Tom lässt von einer 20 m hohen Brücke eine Wasserbombe in den Fluss fallen. Nach 2 s klatscht sie auf. Wo ist sie nach 1 s?** Auf halber Höhe? Was glaubst du?\n\n[[Animation fallen]]\n\n[[Klick]]\n\n| Zeit t | 0 s | 0,5 s | 1 s | 1,5 s | 2 s |\n| Fallweg s | 0 m | [[+]] 1,25 m | [[+]] 5 m | [[+]] 11,25 m | [[+]] 20 m |\n| v in m/s | 0 | [[+]] 5 | [[+]] 10 | [[+]] 15 | [[+]] 20 |\n\n[[Klick]]\n\nNach der halben Zeit ist erst ein **Viertel** des Weges geschafft: 5 m von 20 m.\n\n[[Klick]]\n\n**Woher kommen diese Zahlen?** Der freie Fall ist eine gleichmäßig beschleunigte Bewegung aus dem Stand, so wie Toms Auto an der Ampel. Wir nehmen die Galileo-Formel (das Weg-Zeit-Gesetz) und setzen a = g ein:\n\n~ s = [[⟦a⟧ · t² | 2]] [[+]] = [[⟦g⟧ · t² | 2]] [[+]] ≈ [[10 · t² | 2]] = 5 · t²\n\n[[Klick]]\n\n**Wir prüfen es für t = 2 s:**\n\n~ v = g · t ≈ 10 · 2 = 20 m/s\n~ s ≈ 5 · t² = 5 · 2² = 20 m\n\n[[Klick]]\n\n> **Freier Fall aus der Ruhe:**\n> [[Skizze ph-mb-fall]]\n> ~ v = g · t\n> ~ s = [[g · t² | 2]]\n> Doppelte Zeit, vierfacher Fallweg."
   },
   {
    "typ": "text",
    "titel": "Und auf dem Mond?",
    "text": "**Auf dem Mond fällt ein Stein in der 1. Sekunde nur 0,8 m. Wie weit ist er nach 2 s gefallen?** Schätze ohne Formel.\n\n[[Klick]]\n\nDoppelte Zeit, vierfacher Fallweg. Das gilt auch auf dem Mond:\n\n| Zeit t | 1 s | 2 s |\n| Fallweg auf dem Mond | 0,8 m | [[+]] 4 · 0,8 m = 3,2 m |\n| Fallweg auf der Erde | 5 m | [[+]] 4 · 5 m = 20 m |"
   },
   {
    "typ": "text",
    "titel": "Mit Luftwiderstand: der Fallschirmsprung",
    "text": "**Tom springt mit dem Fallschirm aus dem Flugzeug. Wird er bis zum Öffnen des Schirms immer schneller?** Was glaubst du? Achte auf den roten Pfeil.\n\n[[Animation fallschirm]]\n\n[[Klick]]\n\nNein. Nach etwa 10 s bleibt seine Geschwindigkeit gleich. Er hat seine **Endgeschwindigkeit** erreicht.\n\n[[Klick]]\n\n**Warum?** Auf Tom wirken zwei **Kräfte**. Zur Erinnerung aus der Unterstufe: Eine Kraft zieht oder drückt in eine bestimmte Richtung. Man zeichnet sie als Pfeil und misst sie in Newton (N).\n\n| Kraft | Was tut sie? |\n| Gewichts­kraft F_G | [[+]] Die Erde zieht Tom nach unten, immer gleich stark. |\n| Luft­widerstand F_Luft | [[+]] Die Luft bremst ihn, sie drückt nach oben. Je schneller er fällt, desto stärker. |\n\n[[Klick]]\n\nIrgendwann ist der Luftwiderstand genau so groß wie die Gewichtskraft.\n\n[[Bild ph-luftkraft]]\n\n| Phase | Geschwin­digkeit |\n| 1. nach dem Absprung | [[+]] wird größer |\n| 2. nach etwa 10 s | [[+]] bleibt 50 m/s (180 km/h) |\n| 3. Schirm geht auf | [[+]] wird kleiner |\n| 4. vor der Landung | [[+]] bleibt 5 m/s (18 km/h) |\n\n[[Klick]]\n\n> **Endgeschwindigkeit:** Ein fallender Körper wird so lange schneller, bis der Luftwiderstand genauso groß ist wie die Gewichtskraft.\n> ~ F_Luft = F_G\n> Ab dann fällt er gleichförmig.\n\n[[Klick]]\n\n**Und die Feder?** Ihre Gewichtskraft ist winzig. Der Luftwiderstand gleicht sie schon bei kleiner Geschwindigkeit aus.\n\nMehr über Kräfte kommt im [[Lernpfad: Newtons Gesetze]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Freier Fall",
    "aufgaben": [
     "ph1-fa-diagramm-tab",
     "ph1-fa-tab",
     "ph1-fa-luft-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Der waagrechte Wurf: zwei Münzen, ein Klimpern",
    "text": "**Zwei Münzen liegen am Tischrand. Die eine schnippst du kräftig weg, die andere schubst du im selben Moment nur ganz leicht über die Kante. Welche klimpert zuerst am Boden?** Was glaubst du? Probiere es aus und **hör** genau hin.\n\n[[Animation wurfpaar]]\n\n[[Klick]]\n\nMan hört nur **ein** Klimpern. In Zeitlupe und aus 5 m Höhe siehst du, warum.\n\n[[Klick]]\n\nBeide Bälle sind in jedem Moment **gleich hoch** und landen gleichzeitig.\n\n[[Klick]]\n\n**Wie weit fliegt der geworfene Ball?** Probiere die drei Geschwindigkeiten aus:\n\n| Abwurf mit v₀ | 2 m/s | 4 m/s | 6 m/s |\n| Fallzeit aus 5 m Höhe | [[+]] 1 s | [[+]] 1 s | [[+]] 1 s |\n| Wurfweite | [[+]] 2 m | [[+]] 4 m | [[+]] 6 m |\n\n[[Klick]]\n\nDie Fallzeit ist immer gleich. Doppelt so schnell geworfen heißt nur: doppelt so weit.\n\n[[Klick]]\n\n[[Bild ph-wurf-waag]]\n\n> **Unabhängigkeitsprinzip:** Die waagrechte und die senkrechte Bewegung beeinflussen einander nicht.\n> **Waagrecht** gleichförmig:\n> ~ s = v₀ · t\n> **Senkrecht** freier Fall:\n> ~ h = [[g · t² | 2]]\n> Die Bahn ist eine **Wurfparabel**.\n> **In Worten:** Aus derselben Höhe doppelt so schnell abgeworfen: gleiche Fallzeit, doppelte Weite."
   },
   {
    "typ": "text",
    "titel": "Rechenbeispiel: der Klippensprung",
    "text": "**Eine Klippenspringerin springt ins Meer. Am Fuß der Klippe ragen Felsen ins Wasser. Wie schnell muss sie mindestens waagrecht abspringen?**\n\n[[Bild ph-klippe]]\n\n[[Klick]]\n\n**1. Wie lange fällt sie?** Dafür zählt nur die Höhe, h = 20 m:\n\n~ h = 5 · t²\n~ 20 = 5 · t² | : 5\n~ 4 = t² | √\n~ t = 2 s\n\n[[Klick]]\n\n**2. Wie schnell muss sie sein?** Waagrecht ist die Bewegung gleichförmig:\n\n~ s = 6 m\n~ t = 2 s\n~ v₀ = [[s | t]] = [[6 m | 2 s]] = 3 m/s\n\n[[Klick]]\n\nSie muss mit mehr als 3 m/s wegspringen, das sind rund 11 km/h: ein paar flotte Laufschritte Anlauf."
   },
   {
    "typ": "text",
    "titel": "Der schiefe Wurf: Welcher Winkel ist der beste?",
    "text": "**Fußball, Kugelstoßen, Weitsprung: Alle „werfen“ schräg nach oben. Bei welchem Winkel fliegt ein Körper am weitesten?** Was glaubst du? Die Bälle landen hier auf derselben Höhe, auf der sie abgeworfen werden.\n\n[[Animation wurfdrei]]\n\n[[Klick]]\n\n| Winkel | 30° | 45° | 60° |\n| Wurfweite | [[+]] 8,7 m | [[+]] 10 m | [[+]] 8,7 m |\n| Flugzeit | [[+]] 1,0 s | [[+]] 1,4 s | [[+]] 1,7 s |\n\n[[Klick]]\n\nAm weitesten fliegt der Ball bei **45°**. Das gilt, wenn Abwurf und Landung **gleich hoch** sind. Mit 30° und 60° fliegt er gleich weit, der steile Wurf geht aber höher und dauert länger.\n\n[[Klick]]\n\n[[Bild ph-wurf-schief]]\n\n> **Schiefer Wurf** (auch: schräger Wurf)**:** Der Körper fliegt gleichförmig in Abwurfrichtung und fällt gleichzeitig frei.\n> Die Bahn ist eine **Parabel**.\n> Sind Abwurf und Landung **gleich hoch**, ist die Wurfweite ohne Luftwiderstand bei **45°** am größten.\n\n[[Klick]]\n\n**Im Sport ist der beste Winkel meistens kleiner. Warum?**\n\n| Sportart | Winkel | Grund |\n| Kugelstoßen | etwa 40° | [[+]] Die Kugel fliegt in 2 m Höhe los, landet aber am Boden. |\n| Weitsprung | etwa 20° | [[+]] Das Tempo kommt aus dem Anlauf. Wer steiler abspringt, bremst sich ab. |"
   },
   {
    "typ": "text",
    "titel": "Der Affenschuss",
    "text": "**Tom zielt mit der Bananenkanone genau auf den Affen. Der Affe sieht den Schuss und lässt sich fallen. Trifft die Banane trotzdem?** Entscheide dich, dann probiere es aus.\n\n[[Animation affenschuss]]\n\n[[Klick]]\n\n| | schnelle Banane | langsame Banane |\n| Flugzeit | [[+]] 1 s | [[+]] 1,6 s |\n| Banane fällt unter die Ziellinie | [[+]] 5 m | [[+]] 12,8 m |\n| Affe fällt unter den Ast | [[+]] 5 m | [[+]] 12,8 m |\n\n[[Klick]]\n\nSie trifft immer, solange sie nicht vorher am Boden landet. Beide fallen in derselben Zeit um dasselbe Stück:\n\n~ s = [[g · t² | 2]]\n\n[[Klick]]\n\nDas ist wieder das **Unabhängigkeitsprinzip**: Ohne Schwerkraft flöge die Banane gerade zum Affen, und der bliebe am Ast.\n\n[[Klick]]\n\nWie hoch und wie schnell etwas fliegt, kann man auch ohne Zeiten ausrechnen, nur mit der Energie: [[Lernpfad: Arbeit und Energie]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Würfe",
    "aufgaben": [
     "ph1-fa-unabh-mc",
     "b-waagrecht",
     "ph1-fa-schief-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | freier Fall | Fall ohne Luft­widerstand, alle Körper gleich schnell, a = g ≈ 10 m/s² |\n> | Fallformeln | v = g · t, s = g · t²/2 ≈ 5 · t²; nach 1, 2, 3 s: 5, 20, 45 m und 10, 20, 30 m/s |\n> | Luft­widerstand | wächst mit v; End­geschwin­digkeit, wenn Luft­widerstand = Gewichts­kraft (Fallschirm) |\n> | Unabhängig­keits­prinzip | waagrechte und senkrechte Bewegung stören einander nicht; Wurfbahn = Parabel |\n> | waagrechter Wurf | Fallzeit aus der Höhe, Weite = v₀ · t |\n> | schiefer Wurf | größte Weite bei 45°, wenn Abwurf und Landung gleich hoch sind; 30° und 60° gleich weit; im Sport meistens kleinerer Winkel |\n\n**Rückblick:** Was hast du am Anfang bei „schwer und leicht“ und bei den zwei Münzen geglaubt? Formuliere in einem Satz, was dich überzeugt hat.\n\n**Stellung nehmen:** Der Astronaut Alan Shepard schlug 1971 auf dem Mond zwei Golfbälle. „Mit demselben Schlag fliegt der Ball dort mindestens sechsmal so weit wie bei uns.“ Stimmt das? Denk an die Flugzeit und an die Luft.\n\n[[Klick]]\n\nJa, das stimmt.\n\n**1. Flugzeit:** Am Mond ist die Fallbeschleunigung nur ein Sechstel. Der Ball ist sechsmal so lang in der Luft und kommt in dieser Zeit sechsmal so weit.\n\n**2. Luft:** Auf der Erde bremst zusätzlich der Luftwiderstand, am Mond gibt es keine Luft. Darum „mindestens“.\n\n(Shepard selbst kam nicht so weit: Im steifen Raumanzug konnte er nur mit einer Hand schlagen.)"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-fa-st-bahn-tab",
     "ph1-fa-st-mond",
     "ph1-fa-st-stellung"
    ]
   }
  ]
 },
 {
  "id": "v-ph1-newton",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Newtons Gesetze",
  "beschr": "Trägheit, F = m · a und Wechselwirkung: Einkaufswagen anschieben, Abstoßen auf dem Eis, Bim, Kraftmesser und Fahrrad. Etwa 60 Minuten.",
  "thema": "Kräfte",
  "schritte": [
   {
    "typ": "text",
    "titel": "Braucht Bewegung eine Kraft?",
    "text": "**Ein Eishockey-Puck gleitet über das Eis. Braucht er eine Kraft, damit er in Bewegung bleibt?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-puck]]\n\n| Aristoteles | Galilei und Newton |\n| Ohne Kraft bleibt alles stehen. | [[+]] Ohne Kraft bleibt alles, wie es ist. |\n\nDer Puck wird nur deshalb langsamer, weil ihn die **Reibung** bremst.\n\n[[Klick]]\n\n> **1. Newtonsches Gesetz (Trägheitssatz):** Ein Körper bleibt in Ruhe oder bewegt sich geradlinig gleichförmig weiter, solange keine resultierende Kraft auf ihn wirkt.\n> **Trägheit:** Jeder Körper wehrt sich gegen eine Änderung seiner Bewegung. Das Maß dafür ist seine **Masse**.\n\n[[Klick]]\n\n**Mini-Experiment:** Stell ein Wasserglas auf ein Blatt Papier. Zieh das Blatt ruckartig weg. Und jetzt langsam. Was ist der Unterschied?\n\n[[Klick]]\n\n**Trägheit im Alltag:**\n\n| Was passiert? | Wer ist träge? |\n| Das Blatt wird ruckartig weggezogen. | [[+]] Das Glas bleibt stehen. |\n| Das Auto bremst. | [[+]] Du bewegst dich weiter, der Gurt hält dich. |\n| Man klopft den Hammerstiel auf den Boden. | [[+]] Der schwere Kopf rutscht weiter und sitzt fest. |"
   },
   {
    "typ": "text",
    "titel": "Kraft, Masse und Beschleunigung",
    "text": "**Tom und Mia schieben zwei leere Einkaufswagen an. Mia schiebt doppelt so fest. Um wie viel schneller wird ihr Wagen?** Was glaubst du? Gib dann Waren in Mias Wagen: Was ändert sich mit der Masse?\n\n[[Animation schieben]]\n\n[[Klick]]\n\n**Um wie viel wird der Wagen in jeder Sekunde schneller?**\n\n| Kraft F | Masse m | Beschleu­nigung a |\n| 20 N | 20 kg | [[+]] 1 m/s² |\n| 40 N | 20 kg | [[+]] 2 m/s² |\n| 20 N | 40 kg | [[+]] 0,5 m/s² |\n| 40 N | 40 kg | [[+]] 1 m/s² |\n\n[[Klick]]\n\nDoppelte Kraft, doppelte Beschleunigung. Doppelte Masse, halbe Beschleunigung. Beides doppelt: gleich schnell.\n\n[[Klick]]\n\n**Wir multiplizieren Masse und Beschleunigung:**\n\n~ 20 · 1 = 20\n~ 20 · 2 = 40\n~ 40 · 0,5 = 20\n\nDas ist jedes Mal genau die Kraft.\n\n[[Klick]]\n\n> **2. Newtonsches Gesetz (dynamisches Grundgesetz):**\n> ~ F = m · a\n> | Zeichen | Bedeutung | Einheit |\n> | F | Kraft | [F] = 1 kg · m/s² = 1 N (Newton) |\n> | m | Masse | [m] = 1 kg |\n> | a | Beschleu­nigung | [a] = 1 m/s² |\n> **In Worten:** Doppelte Kraft: doppelte Beschleunigung. Doppelte Masse: halbe Beschleunigung.\n\n1 N ist ungefähr die Gewichtskraft einer Tafel Schokolade (100 g)."
   },
   {
    "typ": "text",
    "titel": "Rechenbeispiel: die Bim",
    "text": "**Eine Bim beschleunigt nach der Kurve von 18 km/h auf 54 km/h. Welche Kraft braucht sie dafür?**\n\n[[Bild ph-bim]]\n\n| Gegeben | Wert |\n| Masse | [[+]] 40 t = 40 000 kg |\n| Geschwin­digkeit vorher | [[+]] 18 km/h = 5 m/s |\n| Geschwin­digkeit nachher | [[+]] 54 km/h = 15 m/s |\n| Zeit dafür | [[+]] Δt = 20 s |\n\n[[Klick]]\n\n~ Δv = 15 − 5 = 10 m/s\n~ a = [[Δv | Δt]] = [[10 | 20]] = 0,5 m/s²\n~ F = m · a = 40 000 · 0,5 = 20 000 N\n\n[[Klick]]\n\n**Und ein Auto mit 1200 kg bei derselben Beschleunigung?**\n\n~ F = 1200 · 0,5 = 600 N"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Trägheit und Kraft",
    "aufgaben": [
     "ph1-nw-puck-mc",
     "ph1-nw-scooter-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Kräfte treten immer paarweise auf",
    "text": "**Tom und Mia stehen auf dem Eis. Tom stößt Mia weg, sie hält nur die Hände hin. Bleibt Tom stehen?** Was glaubst du?\n\n[[Animation eislauf]]\n\n[[Klick]]\n\nNein, Tom gleitet rückwärts. Beide spüren eine **gleich große** Kraft, auch wenn nur einer drückt.\n\n[[Klick]]\n\n**Wer nimmt den Rucksack (30 kg)?** Stell es ein und sag vorher, wer schneller wird:\n\n| Wer? | v von Tom | v vom anderen |\n| Tom und Mia, je 60 kg | [[+]] 2 m/s | [[+]] 2 m/s |\n| Mia mit Rucksack, 90 kg | [[+]] 2 m/s | [[+]] 1,3 m/s |\n| Tom mit Rucksack, 90 kg | [[+]] 1,3 m/s | [[+]] 2 m/s |\n| Schwester statt Mia, 30 kg | [[+]] 2 m/s | [[+]] 4 m/s |\n\n[[Klick]]\n\nGleiche Kraft, aber wer weniger Masse hat, wird schneller.\n\n[[Klick]]\n\n> **3. Newtonsches Gesetz (Wechselwirkungsgesetz, „actio = reactio“):** Übt A auf B eine Kraft aus, so übt B auf A eine gleich große, entgegengesetzte Kraft aus. Die beiden Kräfte greifen an **verschiedenen** Körpern an.\n> [[Skizze ph-mb-wechsel]]\n\n[[Klick]]\n\n**Rückstoß:** Wer etwas nach hinten drückt, wird selbst nach vorne gedrückt.\n\n| | drückt nach hinten | wird nach vorne gedrückt von |\n| Rakete | das Gas | [[+]] dem Gas |\n| Gehen | den Boden | [[+]] dem Boden |\n| Schwimmen | das Wasser | [[+]] dem Wasser |"
   },
   {
    "typ": "text",
    "titel": "Was zeigt der Kraftmesser?",
    "text": "**An jeder Schnur hängt 1 kg, das zieht mit rund 10 N. Zeigt die linke Federwaage 0 N, 10 N oder 20 N?** Alle tippen, dann erst weiter.\n\n[[Bild ph-waage]]\n\n[[Klick]]\n\n**10 N**, genau wie rechts. Auch die Wand muss mit 10 N dagegenhalten, sonst würde das Gewicht die Waage wegziehen. Ohne Gegenkraft kann man an nichts ziehen.\n\n[[Klick]]\n\n**Kraft und Gegenkraft sind immer gleich groß. Warum bewegt sich dann überhaupt etwas?**\n\n[[Klick]]\n\nWeil sie an zwei verschiedenen Körpern angreifen: Auf Mia wirkt nur Toms Kraft, auf Tom nur Mias Kraft. Keiner spürt beide."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Wechselwirkung",
    "aufgaben": [
     "ph1-nw-boote-mc",
     "ph1-nw-apfel-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Kräfte addieren",
    "text": "**Zwei ziehen an einem Schlitten, einer mit 3 N, einer mit 4 N. Wie groß ist die Kraft zusammen?** Was glaubst du?\n\n[[Klick]]\n\nDas hängt von der Richtung ab, denn Kraft ist ein **Vektor**.\n\n[[Bild ph-kraftaddition]]\n\n| Richtung | Rechnung | zusammen |\n| gleich | [[+]] 3 + 4 | [[+]] 7 N |\n| entgegen­gesetzt | [[+]] 4 − 3 | [[+]] 1 N |\n| rechter Winkel | [[+]] √(3² + 4²) | [[+]] 5 N |\n\nIm rechten Winkel hilft der Satz des Pythagoras.\n\n[[Klick]]\n\n> **Resultierende Kraft:** die Summe aller Kräfte auf **einen** Körper. Ziehen zwei Kräfte schräg, ist sie die Diagonale im Parallelogramm.\n> [[Skizze ph-mb-resultierend]]"
   },
   {
    "typ": "text",
    "titel": "Mia am Fahrrad",
    "text": "**Mia tritt im höchsten Gang immer gleich fest. Warum wird sie nicht immer schneller?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-rad-kraft]]\n\n| Phase | Kräfte | Bewegung |\n| Anfahren | [[+]] Antrieb größer als Widerstand | [[+]] wird schneller |\n| Volle Fahrt | [[+]] beide gleich groß | [[+]] a = 0, bleibt gleich schnell |\n| Ausrollen | [[+]] nur noch Widerstand | [[+]] wird langsamer |\n\nDer Luftwiderstand wächst mit dem Tempo, bis er den Antrieb ausgleicht.\n\n[[Klick]]\n\n**Und bei Gegenwind?** Was ändert sich?\n\n[[Klick]]\n\nDann gleicht der Luftwiderstand den Antrieb schon bei kleinerem Tempo aus.\n\n[[Klick]]\n\n> **Gleichgewicht:** Die resultierende Kraft auf einen Körper ist null, also ist auch a = 0.\n> | | statisch | dynamisch |\n> | Bewegung | Der Körper bleibt in Ruhe. | Der Körper bewegt sich geradlinig gleich­förmig weiter. |\n> | Beispiel | Mia wartet an der Ampel. | Mia fährt auf ebener Straße konstant 30 km/h. |\n\n[[Klick]]\n\n**Nicht verwechseln:**\n\n| | Kräfte wirken auf | Beispiel Buch auf dem Tisch |\n| Gleich­gewicht | denselben Körper | [[+]] Gewichts­kraft und Stützkraft, beide am Buch |\n| Kraft und Gegenkraft | zwei Körper | [[+]] Buch drückt Tisch, Tisch drückt Buch |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 3: Kräfte im Gleichgewicht",
    "aufgaben": [
     "ph1-nw-vtkraft-mc",
     "ph1-nw-gleichgewicht-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Tempo 30 ohne Gurt?",
    "text": "**„Bei Tempo 30 brauche ich keinen Gurt.“** Was antwortest du? Welches Newtonsche Gesetz steckt dahinter?\n\n[[Klick]]\n\n**Mögliche Antwort:** Das Auto steht nach dem Aufprall, du fliegst wegen deiner **Trägheit** (1. Gesetz) mit 30 km/h weiter. Aus welcher Höhe müsstest du fallen, um so schnell zu werden?\n\n~ v = 30 : 3,6 ≈ 8,3 m/s\n~ h = [[v² | 2 · g]] = [[8,3² | 2 · 10]] ≈ 3,5 m\n\nDas ist ein Sturz aus dem ersten Stock."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Gesetz | Das Wichtigste |\n> | 1. Trägheit | ohne resultierende Kraft: Ruhe oder gleich­förmig geradlinig weiter; Maß ist die Masse |\n> | 2. Grundgesetz | F = m · a; 1 N = 1 kg · m/s²; doppelte Kraft, doppelte Beschleu­nigung |\n> | 3. Wechsel­wirkung | Kraft und Gegenkraft gleich groß, entgegen­gesetzt, an zwei Körpern; Rückstoß |\n> | Gleich­gewicht | resultierende Kraft null, a = 0: Ruhe oder konstantes Tempo |\n\n**Rückblick:** Am Anfang ging es um den Puck. Hättest du vorher gesagt, dass er eine Kraft braucht, um weiterzugleiten? Schreib in einem Satz auf, was sich an deiner Vorstellung geändert hat.\n\n**Weiter:** Welche Kräfte gibt es überhaupt? [[Lernpfad: Kräfte im Alltag]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-nw-st-tischtuch-mc",
     "ph1-nw-st-zug-tab",
     "ph1-nw-st-gurt-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph1-kraefte",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Kräfte im Alltag",
  "beschr": "Gewicht und Masse, Feder als Kraftmesser (Hooke), Kräfte zerlegen und Reibung. Etwa 50 Minuten.",
  "thema": "Kräfte",
  "schritte": [
   {
    "typ": "text",
    "titel": "Masse und Gewicht",
    "text": "**Auf dem Mond „wiegt“ eine Astronautin nur ein Sechstel. Hat sie dort auch nur ein Sechstel ihrer Masse?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-gewicht]]\n\n| | Masse m | Gewichts­kraft F_G |\n| Was ist das? | [[+]] wie träge und wie schwer ein Körper ist | [[+]] Kraft, mit der ein Himmels­körper an ihm zieht |\n| Einheit | [[+]] [m] = 1 kg | [[+]] [F_G] = 1 N |\n| auf dem Mond | [[+]] gleich wie auf der Erde | [[+]] nur ein Sechstel |\n\n[[Klick]]\n\n**Wie groß ist die Gewichtskraft auf 60 kg?** Der **Ortsfaktor g** sagt, mit wie viel Newton 1 kg angezogen wird:\n\n| Ort | g gemessen | zum Kopfrechnen |\n| Erde | 9,81 N/kg | [[+]] rund 10 N/kg |\n| Mond | 1,62 N/kg | [[+]] rund ein Sechstel davon |\n\n~ Erde: F_G ≈ 60 · 10 = 600 N\n~ Mond: F_G ≈ 600 : 6 = 100 N\n\n[[Klick]]\n\n> **Gewichtskraft:**\n> ~ F_G = m · g\n> | Zeichen | Bedeutung | Einheit |\n> | F_G | Gewichts­kraft | [F_G] = 1 N |\n> | m | Masse | [m] = 1 kg |\n> | g | Ortsfaktor | [g] = 1 N/kg = 1 m/s² |\n> g ist dieselbe Zahl wie die Fallbeschleunigung.\n> **In Worten:** Doppelte Masse oder doppelter Ortsfaktor: doppelte Gewichtskraft."
   },
   {
    "typ": "text",
    "titel": "Ist g überall auf der Erde gleich?",
    "text": "**Am Nordpol oder am Äquator: Wo ist 1 kg ein bisschen schwerer?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-erdform]]\n\n| Ort | g gemessen |\n| Nordpol | [[+]] 9,83 N/kg |\n| Österreich | [[+]] 9,81 N/kg |\n| Äquator | [[+]] 9,78 N/kg |\n\nJe weiter weg vom Erdmittelpunkt, desto kleiner ist g. Am Äquator ist man 21 km weiter weg als am Pol.\n\nAußerdem dreht sich die Erde. Auch das macht g am Äquator etwas kleiner."
   },
   {
    "typ": "text",
    "titel": "Was misst eine Waage?",
    "text": "**Die Astronautin (60 kg) stellt sich auf dem Mond auf ihre Badezimmerwaage. Was zeigt die Waage an?** Was glaubst du?\n\n[[Klick]]\n\nDie Waage misst eine **Kraft** und rechnet so um, als wäre sie auf der Erde:\n\n~ F_G ≈ 600 : 6 = 100 N\n~ Anzeige: 100 : 10 = 10 kg\n\nDie Masse ist aber noch immer 60 kg.\n\n[[Klick]]\n\n**Und in der Raumstation?** Dort zeigt die Waage null. Trotzdem kann man die Masse bestimmen: Die Astronautin schwingt auf einem **Federsitz** hin und her. Je größer die Masse, desto träger ist sie, desto langsamer schwingt sie."
   },
   {
    "typ": "text",
    "titel": "Die Feder als Kraftmesser",
    "text": "**Ein Zwergseidenäffchen (100 g) hängt an einer Feder, sie wird 5 cm länger. Was passiert, wenn doppelt so viele daran hängen?** Was glaubst du?\n\n[[Animation federdia]]\n\n[[Klick]]\n\n| F in N | 0 | 1 | 2 | 3 | 4 | 5 |\n| x in cm | 0 | [[+]] 5 | [[+]] 10 | [[+]] 15 | [[+]] 20 | [[+]] 25 |\n\nDoppelte Kraft, doppelte Verlängerung: Der Graph ist eine **Gerade**.\n\n[[Klick]]\n\n**Welche Kraft bräuchte man für einen ganzen Meter?** Wir nehmen den Punkt bei 4 N:\n\n~ F = 4 N\n~ x = 20 cm = 0,2 m\n~ [[F | x]] = [[4 | 0,2]] = 20 N/m\n\nBei jedem anderen Punkt kommt dasselbe heraus. Diese Zahl heißt **Federkonstante k**.\n\n[[Klick]]\n\n**Jetzt zeichnen wir F nach oben und x nach rechts.** Ist die Gerade bei einer härteren Feder steiler oder flacher?\n\n[[Klick]]\n\nSteiler, denn für jeden Meter braucht man mehr Kraft. **Die Steigung der Geraden ist k.**\n\n[[Klick]]\n\n> **Federkraft (Hookesches Gesetz):**\n> [[Skizze ph-mb-feder]]\n> ~ F = k · x\n> | Zeichen | Bedeutung | Einheit |\n> | F | Kraft | [F] = 1 N |\n> | k | Feder­konstante = Steigung der Geraden | [k] = 1 N/m |\n> | x | Verlän­gerung (Dehnung) | [x] = 1 m |\n> Gilt nur, solange die Feder nicht überdehnt wird. Die Feder zieht zurück, darum schreibt man auch F = −k · x.\n> **In Worten:** Doppelte Dehnung: doppelte Kraft. Doppelte Federkonstante: auch doppelte Kraft.\n\nBeschriftet man die Feder in Newton statt in Zentimetern, hat man einen **Kraftmesser**. So arbeitet auch die Küchenwaage."
   },
   {
    "typ": "text",
    "titel": "Rechenbeispiel: die Federgabel",
    "text": "**Du stützt dich mit 300 N auf den Lenker deines Mountainbikes, die Gabel sinkt 3 cm ein. Wie weit sinkt sie bei der Landung nach einem Sprung ein, wenn 1000 N wirken?**\n\n[[Bild ph-gabel]]\n\n**1. Wie hart ist die Feder?**\n\n~ F = 300 N\n~ x = 3 cm = 0,03 m\n~ k = [[F | x]] = [[300 | 0,03]] = 10 000 N/m\n\n[[Klick]]\n\n**2. Wie weit bei 1000 N?**\n\n~ F = k · x | : k\n~ x = [[F | k]] = [[1000 | 10 000]] = 0,1 m\n\nDas sind 10 cm. Hat die Gabel nur 8 cm Federweg, schlägt sie durch."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Gewicht und Feder",
    "aufgaben": [
     "k-luecke",
     "ph1-kr-feder-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Kräfte zerlegen: die schiefe Ebene",
    "text": "**Warum fährt ein Schlitten auf dem steilen Hang schneller als auf dem flachen? Die Gewichtskraft ist doch gleich groß.**\n\n[[Klick]]\n\n[[Bild ph-hang]]\n\nDie Gewichtskraft zeigt schräg zur Piste. Wir **zerlegen** sie in zwei Teile:\n\n| Teil | Richtung | Wirkung |\n| Hangab­triebs­kraft F_H | [[+]] bergab | [[+]] macht den Schlitten schneller |\n| Normal­kraft F_N | [[+]] senkrecht auf die Piste | [[+]] drückt ihn auf den Schnee |\n\n[[Klick]]\n\n> **Je steiler der Hang,**\n> | desto größer F_H | desto kleiner F_N |\n> | F_H = F_G · sin α | F_N = F_G · cos α |\n\nDer Schlitten wird schneller **und** hat weniger Halt."
   },
   {
    "typ": "text",
    "titel": "Reibung",
    "text": "**Tom zieht eine Kiste (50 kg) über den Boden. Muss er gleich fest ziehen wie zum Hochheben?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-kiste]]\n\nNein, viel weniger. Wie viel, sagt die **Reibungszahl μ** („mü“). Holz auf Holz hat etwa μ = 0,4:\n\n~ F_G ≈ 50 · 10 = 500 N\n~ F_N = 500 N\n~ F_R = 0,4 · 500 = 200 N\n\nMit 200 N rutscht die Kiste gleichförmig weiter.\n\n[[Klick]]\n\n> **Reibungskraft:**\n> ~ F_R = μ · F_N\n> | Zeichen | Bedeutung | Einheit |\n> | F_R | Reibungskraft | [F_R] = 1 N |\n> | μ | Reibungszahl, je nach Oberflächen | ohne Einheit |\n> | F_N | Normal­kraft: wie fest es aufdrückt | [F_N] = 1 N |\n> **In Worten:** Doppelte Reibungszahl oder doppelte Normalkraft: doppelte Reibungskraft.\n> **Drei Arten:**\n> | Haft­reibung | Gleit­reibung | Roll­reibung |\n> | nichts rutscht | es rutscht | es rollt |\n> | am größten | kleiner | viel kleiner |\n\n[[Klick]]\n\n**Ein Auto bremst. Haftet der Reifen auf der Straße, rutscht er oder rollt er nur?** Was glaubst du?\n\n[[Klick]]\n\nEr **haftet**: Die Stelle, die gerade den Boden berührt, steht für einen Moment still. Die Rollreibung ist viel kleiner, rund 0,01.\n\n| Straße | trocken | nass | Schnee | Eis |\n| μ (Haft­reibung) | [[+]] 0,8 | [[+]] 0,5 | [[+]] 0,2 | [[+]] 0,1 |\n\n[[Klick]]\n\n**Reibung ist nicht nur lästig.** Ohne sie könntest du nicht gehen, nicht bremsen und keinen Knoten binden.\n\n**Und ABS?** Es verhindert, dass die Räder blockieren. Blockierte Reifen rutschen nur, und Haften bremst besser als Gleiten."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Hang und Reibung",
    "aufgaben": [
     "ph1-kr-hang-mc",
     "ph1-kr-haft-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Masse | kg, überall gleich, Maß für Trägheit und Schwere |\n> | Gewichts­kraft | F_G = m · g, hängt vom Ort ab (Erde rund 10 N/kg, am Pol etwas mehr als am Äquator; Mond rund ein Sechstel davon) |\n> | Federkraft | F = k · x, Gerade im F-x-Diagramm, Kraftmesser |\n> | Zerlegen | schiefe Ebene: Hangabtrieb F_H = F_G · sin α, Normal­kraft F_N = F_G · cos α |\n> | Reibung | F_R = μ · F_N; Haften größer als Gleiten, Rollen am kleinsten |\n\n**Rückblick:** Masse oder Gewicht: Welches Wort hast du bisher im Alltag verwendet, wenn du eigentlich das andere gemeint hast? Nenne eine Situation, in der der Unterschied wichtig ist."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-kr-st-waage-mc",
     "ph1-kr-reibung-luecke",
     "ph1-kr-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph1-energie",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Arbeit und Energie",
  "beschr": "Arbeit als Fläche, Energieformen in der Halfpipe, Energieerhaltungssatz im Alltag, innere Energie, Trampolin und Box-Jump, Energie beim Autounfall, Krapfen und Liegestütze, Perpetuum mobile. Etwa 75 Minuten.",
  "thema": "Energie",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was ist Arbeit?",
    "text": "**Tom trägt einen schweren Koffer durch den Bahnhof, dann hebt er ihn in den Zug. Wann verrichtet er physikalische Arbeit am Koffer?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-koffer]]\n\n| | Tragen | Heben |\n| Kraft zeigt | [[+]] nach oben | [[+]] nach oben |\n| Weg zeigt | [[+]] waagrecht | [[+]] nach oben |\n| Arbeit? | [[+]] nein | [[+]] **ja** |\n\n[[Klick]]\n\nTragen ist anstrengend, aber keine Arbeit am Koffer. Arbeit gibt es nur, wenn die Kraft **entlang des Weges** wirkt.\n\n[[Klick]]\n\n> **Arbeit = Kraft mal Weg:**\n> ~ W = F · s\n> | Zeichen | Bedeutung | Einheit |\n> | W | Arbeit | [W] = 1 N · m = 1 J (Joule) |\n> | F | Kraft in Wegrichtung | [F] = 1 N |\n> | s | Weg | [s] = 1 m |\n> **In Worten:** Doppelte Kraft oder doppelter Weg: doppelte Arbeit.\n\nEin Joule ist wenig: eine Tafel Schokolade (1 N) um 1 m heben."
   },
   {
    "typ": "text",
    "titel": "Arbeit ist eine Fläche",
    "text": "**Tom schiebt eine Kiste mit 200 N 5 m weit. Mia spannt eine Feder 0,4 m weit, am Ende braucht sie auch 200 N. Wer verrichtet mehr Arbeit?** Was glaubst du?\n\n[[Animation arbeitflaeche]]\n\n[[Klick]]\n\n**Kiste:** Die Kraft ist immer gleich, das ergibt ein Rechteck.\n\n~ W = F · s [[+]] = 200 · 5 [[+]] = 1000 J\n\n[[Klick]]\n\n**Feder:** Die Kraft wächst von 0 bis 200 N, das ergibt ein halbes Rechteck.\n\n~ W = [[F · s | 2]] [[+]] = [[200 · 0,4 | 2]] [[+]] = 40 J\n\n[[Klick]]\n\n> **Arbeit = Fläche im F-s-Diagramm**\n\n[[Klick]]\n\n**Die wichtigsten Formen der Arbeit:**\n\n| Arbeit | Formel | Beispiel |\n| Heben | m · g · h | [[+]] 70 kg um 3 m, g ≈ 10 m/s²: 70 · 10 · 3 = 2100 J |\n| Beschleunigen | [[m · v² | 2]] | [[+]] 80 kg auf 5 m/s: [[80 · 25 | 2]] = 1000 J |\n| Feder spannen | [[k · x² | 2]] | [[+]] 500 N/m um 0,4 m: [[500 · 0,16 | 2]] = 40 J |\n| gegen Reibung schieben | F_R · s | [[+]] 200 N über 5 m: 1000 J |"
   },
   {
    "typ": "text",
    "titel": "In der Halfpipe",
    "text": "**Tom rollt in 3,2 m Höhe los. Wie hoch kommt er auf der anderen Seite?** Was glaubst du: höher, gleich hoch oder weniger hoch?\n\n[[Animation halfpipe]]\n\n[[Klick]]\n\nOhne Reibung **genau gleich hoch**. Rechnen wir mit (Tom und Board: 50 kg):\n\n| | oben | halbe Höhe | unten |\n| Höhe h | 3,2 m | 1,6 m | 0 m |\n| m · g · h | [[+]] 1600 J | [[+]] 800 J | [[+]] 0 J |\n| Bewegung | [[+]] 0 J | [[+]] 800 J | [[+]] 1600 J |\n| Summe | [[+]] **1600 J** | [[+]] **1600 J** | [[+]] **1600 J** |\n\n[[Klick]]\n\n> **Energie** ist gespeicherte Arbeit, darum dieselbe Einheit: [E] = 1 J\n> | Energieform | Formel |\n> | Lageenergie (potenzielle Energie) | E_pot = m · g · h |\n> | Bewegungs­energie (kinetische Energie) | E_kin = [[m · v² | 2]] |\n> | Spann­energie (elastische Energie) | E_el = [[k · x² | 2]] |\n> **Ohne Reibung** und Luftwiderstand bleibt die Summe dieser drei gleich.\n> **In Worten:** Doppelte Höhe: doppelte Lageenergie. Die Bewegungsenergie wächst mit dem **Quadrat** der Geschwindigkeit, die Spannenergie mit dem Quadrat der Dehnung."
   },
   {
    "typ": "text",
    "titel": "Wie schnell ist Tom unten?",
    "text": "**Oben ist alles Lageenergie, unten alles Bewegungsenergie. Daraus können wir die Geschwindigkeit berechnen.**\n\n[[Bild ph-halfpipe-v]]\n\n~ E_kin = E_pot\n~ [[m · v² | 2]] = m · g · h | : m\n~ [[v² | 2]] = g · h | · 2\n~ v² = 2 · g · h\n~ v = √(2 · g · h)\n\n[[Klick]]\n\n**Mit h = 3,2 m:**\n\n~ v ≈ √(2 · 10 · 3,2) [[+]] = √64 [[+]] = 8 m/s\n\n[[Klick]]\n\nDie Masse hat sich weggekürzt. Ein schwerer Skater ist unten genauso schnell wie ein leichter, wie beim freien Fall.\n\n[[Klick]]\n\n> **Start aus der Ruhe in der Höhe h, ohne Reibung:**\n> ~ v = √(2 · g · h)\n> Das gilt für jede Form der Bahn: Halfpipe, Rutsche, freier Fall.\n> **In Worten:** **Vierfache** Höhe: doppelte Geschwindigkeit. Die Masse ist egal."
   },
   {
    "typ": "text",
    "titel": "Innere Energie",
    "text": "**Mia radelt mit 25 km/h und bremst bis zum Stillstand. Wo ist ihre Bewegungsenergie hin?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-innere]]\n\nVor allem in den Bremsen: Sie sind wärmer geworden. Die Energie steckt jetzt bei den **Teilchen** im Metall, sie schwingen stärker.\n\n[[Klick]]\n\n> **Innere Energie** = Energie der Teilchen in einem Körper\n> | Was gehört dazu? | Wann nimmt sie zu? |\n> | ungeordnete Bewegung der Teilchen | Der Körper wird wärmer. |\n> | Kräfte zwischen den Teilchen | Eis schmilzt, Blech verbiegt sich bleibend. |\n\n[[Klick]]\n\n**Gehört jede Verformung zur inneren Energie?**\n\n| | elastisch | plastisch |\n| Beispiel | Feder, Trampolin | Knautsch­zone, verbogener Löffel |\n| Form danach | [[+]] wie vorher | [[+]] bleibt verbogen |\n| Energie | [[+]] Spann­energie: Man bekommt sie zurück. | [[+]] wird innere Energie: Man bekommt sie nicht zurück. |\n\n**Mini-Experiment:** Biege eine Büroklammer zehnmal schnell hin und her und greif sofort auf die Knickstelle. Was spürst du?\n\n[[Klick]]\n\n**Und „Wärme“?** Im Alltag meint man damit oft die innere Energie. In der Physik ist **Wärme** nur die Energie, die von einem heißeren auf einen kälteren Körper übergeht, zum Beispiel von der Bremse in die kühle Luft.\n\nAuch die **chemische Energie** (Essen, Holz, Akku) gehört genau genommen zur inneren Energie. Wir schreiben sie wie üblich extra an."
   },
   {
    "typ": "text",
    "titel": "Der Energieerhaltungssatz",
    "text": "**Und woher hatte Mia die Bewegungsenergie?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-sonnenkette]]\n\nAus dem Frühstück, und das Getreide dafür ist in der Sonne gewachsen. Auch Mia selbst wird beim Radeln warm: Ein Teil wird unterwegs zu innerer Energie.\n\n[[Klick]]\n\n> **Energieerhaltungssatz:**\n> Energie wird nur von einer Form in eine andere **umgewandelt**, nie erzeugt und nie vernichtet.\n> In einem abgeschlossenen System bleibt die **Summe aller Energien gleich**.\n\nAbgeschlossen heißt: Es kommt keine Energie herein und keine geht hinaus.\n\n[[Klick]]\n\n**Der Energiesatz ist überall.** Was wird da umgewandelt?\n\n| | vorher | nachher |\n| Wasser­kraftwerk | [[+]] Lageenergie | [[+]] elektrische Energie |\n| Wasser­kocher | [[+]] elektrische Energie | [[+]] innere Energie |\n| Handy | [[+]] chemische Energie (Akku) | [[+]] Licht, Schall, innere Energie |\n| Lagerfeuer | [[+]] chemische Energie (Holz) | [[+]] Licht, innere Energie |\n| E-Auto bremst | [[+]] Bewegungs­energie | [[+]] chemische Energie, innere Energie |\n| Stern­schnuppe | [[+]] Bewegungs­energie | [[+]] Licht, innere Energie |\n\nFast immer entsteht nebenbei auch innere Energie, sogar im Wasserkraftwerk.\n\n[[Klick]]\n\n**Rekuperation:** E-Autos, Hybridautos und viele Züge bremsen mit dem Motor. Er wird dabei zum Generator und liefert Strom zurück. In einem ADAC-Test bekamen E-Autos in der Stadt so rund ein Drittel der Energie zurück."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Arbeit und Energie",
    "aufgaben": [
     "ph1-en-fs-tab",
     "ph1-en-kette-zuord",
     "ph1-en-turm-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Am Trampolin",
    "text": "**Mia springt am Trampolin. Unten im Tuch steht sie kurz still. Wo ist ihre Energie geblieben?** Was glaubst du?\n\n[[Animation trampolinhupf]]\n\n[[Klick]]\n\n| Wo ist Mia? | Welche Energie ist am größten? |\n| ganz oben | [[+]] Lageenergie |\n| kurz vor dem Tuch | [[+]] Bewegungs­energie |\n| ganz unten im Tuch | [[+]] Spann­energie |\n| wieder ganz oben | [[+]] Lageenergie |\n\n[[Klick]]\n\n**Bleibt Mia steif wie ein Brett, wird jeder Sprung ein bisschen niedriger.** Ein Teil der Energie wird in Tuch und Federn zu innerer Energie.\n\n[[Klick]]\n\n**Wie kommt sie höher?** Sie drückt unten die Beine kräftig durch. Ihre Muskeln verrichten Arbeit und stecken neue Energie hinein."
   },
   {
    "typ": "text",
    "titel": "Box-Jump",
    "text": "**Tom springt auf eine 1 m hohe Kiste. Muss er dafür 1 m hoch springen?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-boxjump]]\n\nNein. Für die Hubarbeit zählt der **Körperschwerpunkt** (roter Punkt).\n\n| | Füße | Schwerpunkt |\n| vorher | [[+]] 0 m | [[+]] 1 m |\n| auf der Kiste | [[+]] 1 m | [[+]] 1,5 m |\n| Unterschied | [[+]] 1 m | [[+]] **0,5 m** |\n\n[[Klick]]\n\n~ W = m · g · h\n~ W ≈ 70 · 10 · 0,5 = 350 J\n\nMit 1 m wären es 700 J. Wer die Beine anzieht, spart die Hälfte."
   },
   {
    "typ": "text",
    "titel": "Doppelt so schnell, vierfache Energie",
    "text": "**Eine Radfahrerin (mit Rad 80 kg) fährt zuerst 5 m/s, dann 10 m/s, dann 15 m/s. Wie wächst ihre Bewegungsenergie?**\n\n[[Bild ph-vquadrat]]\n\n| v | E_kin |\n| 5 m/s | [[+]] [[80 · 25 | 2]] = 1000 J |\n| 10 m/s | [[+]] [[80 · 100 | 2]] = 4000 J |\n| 15 m/s | [[+]] [[80 · 225 | 2]] = 9000 J |\n\n[[Klick]]\n\n> **Bewegungsenergie wächst mit v²:**\n> Doppelte Geschwindigkeit, **vierfache** Energie. Dreifache Geschwindigkeit, **neunfache** Energie.\n> Genauso wachsen der **Bremsweg** (bei gleicher Bremskraft) und die **Energie beim Autounfall**."
   },
   {
    "typ": "text",
    "titel": "Energie beim Autounfall",
    "text": "**Ein Auto prallt mit 36, 72 oder 108 km/h gegen eine Mauer. Aus welcher Höhe müsste es fallen, um gleich schnell aufzuschlagen?** Schätze zuerst.\n\n[[Bild ph-unfall]]\n\n~ E_pot = E_kin\n~ m · g · h = [[m · v² | 2]] | : m\n~ g · h = [[v² | 2]] | : g\n~ h = [[v² | 2 · g]] ≈ [[v² | 20]]\n\n[[Klick]]\n\n**Ein Kleinwagen mit 1000 kg:**\n\n| v | E_kin | Fallhöhe h | so hoch wie |\n| 36 km/h = 10 m/s | [[+]] 50 000 J | [[+]] [[100 | 20]] = 5 m | [[+]] knapp 2. Stock |\n| 72 km/h = 20 m/s | [[+]] 200 000 J | [[+]] [[400 | 20]] = 20 m | [[+]] knapp 7. Stock |\n| 108 km/h = 30 m/s | [[+]] 450 000 J | [[+]] [[900 | 20]] = 45 m | [[+]] 15. Stock |\n\n[[Klick]]\n\n**Wo ist die Energie nach dem Unfall?** Sie ist innere Energie geworden: Die Knautschzone ist bleibend verformt, das Blech ist wärmer als vorher.\n\nSchon **doppeltes** Tempo heißt **viermal** so viel Energie. Die soll die Knautschzone aufnehmen, nicht die Insassen."
   },
   {
    "typ": "text",
    "titel": "Wohin verschwindet die Energie?",
    "text": "**In Wirklichkeit kommt Tom in der Halfpipe jedes Mal weniger hoch. Verschwindet da Energie?** Was glaubst du?\n\n[[Animation halfpipereib]]\n\n[[Klick]]\n\nNein. Durch Reibung und Luftwiderstand wird sie zu **innerer Energie**: Rollen, Bahn und Luft werden ein wenig wärmer. Die Summe bleibt 1600 J.\n\n[[Klick]]\n\nDiese innere Energie bekommt man praktisch nicht mehr zurück. Im Alltag heißt das „Energie verbrauchen“, physikalisch wird sie **entwertet**.\n\n[[Klick]]\n\n> **Vier Grundideen zur Energie:**\n> | Energie wird … | Beispiel |\n> | umgewandelt | Lage wird Bewegung |\n> | erhalten | die Summe bleibt gleich |\n> | transportiert | Stromleitung, Sonnenlicht, Tankwagen |\n> | entwertet | am Ende wird fast alles zu innerer Energie |\n\n[[Klick]]\n\n**Perpetuum mobile:** Eine Maschine, die ewig läuft und dabei Arbeit abgibt, müsste Energie aus dem Nichts erzeugen. Das geht nicht. Die Pariser Akademie prüft seit 1775 keine solchen Vorschläge mehr."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Energie im Sport",
    "aufgaben": [
     "ph1-en-ski-mc",
     "ph1-en-seil-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Wie viele Liegestütze hat ein Krapfen?",
    "text": "**Ein Faschingskrapfen hat rund 1200 kJ. Wie viele Liegestütze sind das?** Schätze zuerst.\n\n**Ein Liegestütz:** Tom hebt etwa 40 kg um 30 cm.\n\n~ W = m · g · h\n~ W ≈ 40 · 10 · 0,3 = 120 J\n\n[[Klick]]\n\n**Alle Liegestütze:**\n\n~ 1200 kJ = 1 200 000 J\n~ Anzahl = [[1 200 000 | 120]] = 10 000\n\n[[Klick]]\n\nMuskeln machen aber nur rund ein Viertel der Energie zu Bewegung. Der Rest wird innere Energie: Dir wird heiß, du schwitzt. Also „nur“ **2500 Liegestütze**.\n\n[[Klick]]\n\n**Stellung nehmen:** „Nach jedem Krapfen müsste ich 2500 Liegestütze machen, sonst nehme ich zu.“ Was fehlt in dieser Rechnung?\n\n[[Klick]]\n\n**Mögliche Antwort:** Dein Körper wandelt auch im Sitzen rund 100 J pro Sekunde um (Herz, Atmung, Gehirn, Körpertemperatur). Das ist etwas mehr als der **Grundumsatz**: So heißt der Bedarf in völliger Ruhe, liegend und nüchtern, rund 70 bis 80 J pro Sekunde.\n\n~ t = [[1 200 000 | 100]] = 12 000 s\n\nDas sind gut drei Stunden Dasitzen. Ob man zunimmt, entscheidet die Bilanz über viele Tage."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 3: Erhaltung und Entwertung",
    "aufgaben": [
     "ph1-en-ball-tab",
     "ph1-en-perpetuum-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Arbeit | W = F · s, Kraft entlang des Weges, Fläche im F-s-Diagramm |\n> | Lageenergie | E_pot = m · g · h |\n> | Bewegungs­energie | E_kin = [[m · v² | 2]], doppeltes v, vierfache Energie |\n> | Spann­energie | E_el = [[k · x² | 2]] |\n> | innere Energie | Energie der Teilchen in einem Körper; nimmt beim Erwärmen und beim bleibenden Verformen zu |\n> | Wärme | Energie, die vom heißeren auf den kälteren Körper übergeht |\n> | Energiesatz | Energie wird nur umgewandelt, die Summe bleibt gleich |\n> | ohne Reibung | Lage wird Bewegung: v = √(2 · g · h) |\n> | Reibung | macht daraus innere Energie: entwertet, nicht vernichtet |\n> | Perpetuum mobile | unmöglich, weil es den Energiesatz verletzt |\n\n**Rückblick:** Hast du bisher „Energie verbrauchen“ gesagt? Was passiert wirklich?\n\n**Weiter:** Wie schnell wird Energie umgewandelt, und wie viel davon kommt an? [[Lernpfad: Leistung und Wirkungsgrad]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-en-arbeit-mc",
     "ph1-en-st-springteufel-zuord",
     "ph1-en-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph1-leistung",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Leistung und Wirkungsgrad",
  "beschr": "Leistung beim Kistenziehen, Kilowattstunde als Fläche, Wirkungsgrad von der Glühlampe bis zum Kran, E-Auto und Wärmepumpe. Etwa 55 Minuten.",
  "thema": "Energie",
  "schritte": [
   {
    "typ": "text",
    "titel": "Wer leistet mehr?",
    "text": "**Tom und Mia ziehen beim Umzug gleich schwere Kisten in den zweiten Stock. Tom braucht halb so lang. Wer verrichtet mehr Arbeit?** Was glaubst du?\n\n[[Animation kistenzug]]\n\n[[Klick]]\n\n| | Tom | Mia |\n| Masse | [[+]] 20 kg | [[+]] 20 kg |\n| Höhe | [[+]] 6 m | [[+]] 6 m |\n| Arbeit m · g · h (mit g ≈ 10) | [[+]] 1200 J | [[+]] 1200 J |\n| Zeit | [[+]] 4 s | [[+]] 8 s |\n\nBeide verrichten **gleich viel** Arbeit. Tom schafft sie aber in der halben Zeit.\n\n[[Klick]]\n\n**Arbeit pro Sekunde:**\n\n~ Tom: [[1200 | 4]] = 300 J/s = 300 W\n~ Mia: [[1200 | 8]] = 150 J/s = 150 W\n\nIm Diagramm ist das die **Steigung** der Linie.\n\n[[Klick]]\n\n> **Leistung = Arbeit durch Zeit:**\n> ~ P = [[W | t]]\n> | Zeichen | Bedeutung | Einheit |\n> | P | Leistung | [P] = 1 J/s = 1 W (Watt) |\n> | W | Arbeit oder umgewandelte Energie | [W] = 1 J |\n> | t | Zeit | [t] = 1 s |\n> **In Worten:** Gleiche Arbeit in der halben Zeit: doppelte Leistung."
   },
   {
    "typ": "text",
    "titel": "Wie viel ist ein Watt?",
    "text": "**Ordne zuerst selbst: Mensch, Auto, Föhn, Donaukraftwerk, Pferd. Wer leistet am wenigsten?**\n\n[[Klick]]\n\n| | Leistung |\n| Mensch beim gemütlichen Radeln | [[+]] 100 W |\n| Pferd (1 PS) | [[+]] 735 W |\n| Mensch im Sprint, ganz kurz | [[+]] 1000 W |\n| Föhn | [[+]] 2000 W = 2 kW |\n| Auto | [[+]] 100 000 W = 100 kW |\n| Donau­kraftwerk Freudenau | [[+]] 170 000 000 W = 170 MW |\n\n[[Klick]]\n\n**Mini-Experiment:** Wie groß ist deine Leistung? Mach zehn Kniebeugen so schnell du kannst, jemand stoppt die Zeit. Bei jeder hebst du dich um rund 0,5 m.\n\n[[Klick]]\n\n**Beispiel mit 70 kg und 15 s:**\n\n~ W ≈ 10 · 70 · 10 · 0,5 = 3500 J\n~ P = [[3500 | 15]] ≈ 230 W\n\nWer von euch schafft mehr?"
   },
   {
    "typ": "text",
    "titel": "Die Kilowattstunde",
    "text": "**Was braucht mehr Energie: eine halbe Stunde föhnen oder zehn Stunden am Laptop arbeiten?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-kwh]]\n\n| | Föhn | Laptop |\n| Leistung | [[+]] 2 kW | [[+]] 0,1 kW |\n| Zeit | [[+]] 0,5 h | [[+]] 10 h |\n| Energie P · t | [[+]] 1 kWh | [[+]] 1 kWh |\n\nGleich viel! Die Energie ist die **Fläche** unter der P-t-Linie.\n\n[[Klick]]\n\n> **Energie = Leistung mal Zeit:**\n> ~ E = P · t\n> | Zeichen | Bedeutung | Einheit |\n> | E | Energie | [E] = 1 W · s = 1 J, im Haushalt 1 kWh |\n> | P | Leistung | [P] = 1 W oder 1 kW |\n> | t | Zeit | [t] = 1 s oder 1 h |\n> **1 Kilowattstunde (kWh)** ist die Energie, die ein Gerät mit 1 kW in einer Stunde umwandelt.\n> ~ 1 kWh = 1000 W · 3600 s = 3 600 000 J\n> **In Worten:** Doppelte Leistung oder doppelte Zeit: doppelte Energie.\n\nAuf der Stromrechnung kostet eine Kilowattstunde rund 30 Cent."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Leistung",
    "aufgaben": [
     "ph1-le-wt-tab",
     "ph1-le-kniebeugen-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Wirkungsgrad: Was kommt an?",
    "text": "**Eine Glühlampe mit 60 W und eine LED mit 8 W leuchten gleich hell. Wo bleiben die restlichen 52 W?** Was glaubst du?\n\n[[Bild ph-wirkungsgrad]]\n\n[[Klick]]\n\nDie Lampe wird heiß und gibt sie als **Wärme** an das Zimmer ab. Die Glühlampe ist eigentlich ein Heizgerät, das nebenbei ein wenig leuchtet.\n\n[[Klick]]\n\n| | Glühlampe | LED |\n| hinein | [[+]] 60 W | [[+]] 8 W |\n| Licht | [[+]] 3 W | [[+]] 3 W |\n| Anteil | [[+]] [[3 | 60]] = 5 % | [[+]] [[3 | 8]] ≈ 38 % |\n\n[[Klick]]\n\n> **Wirkungsgrad = Nutzen durch Aufwand:**\n> ~ η = [[E_nutz | E_zu]] = [[P_nutz | P_zu]]\n> η („eta“) gibt man meist in Prozent an. Wegen des Energiesatzes ist er **nie größer als 100 %**.\n> **In Worten:** So viel von der zugeführten Energie kommt an. 80 % Wirkungsgrad: 80 % Nutzen, 20 % gehen ungenutzt weg."
   },
   {
    "typ": "text",
    "titel": "Rechenbeispiel: der Kran",
    "text": "**Ein Kran hebt 500 kg in 20 s um 12 m. Sein Motor nimmt 4 kW auf. Wie gut ist er?**\n\n[[Bild ph-kran]]\n\n~ W = m · g · h ≈ 500 · 10 · 12 = 60 000 J\n~ P_nutz = [[60 000 | 20]] = 3000 W\n~ η = [[P_nutz | P_zu]] = [[3000 | 4000]] = 75 %\n\nDie übrigen 1000 W erwärmen Motor und Getriebe.\n\n[[Klick]]\n\n**Typische Wirkungsgrade:**\n\n| Gerät | Wirkungs­grad |\n| Photo­voltaik, neues Dachmodul | [[+]] rund 23 % |\n| Muskel | [[+]] rund 25 % |\n| Benzinmotor im Auto | [[+]] 20 bis 30 % |\n| Wasser­kraftwerk | [[+]] rund 90 % |\n| Elektro­motor | [[+]] rund 90 % |\n\n**Photovoltaik wird besser:** Im Labor schaffen Solarmodule aus mehreren Materialien schon 34 % (2026). Silizium allein kommt nie über rund 29 %."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Wirkungsgrad",
    "aufgaben": [
     "ph1-le-eta-tab",
     "ph1-le-eta-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "E-Auto oder Benzinauto?",
    "text": "**„Ein E-Auto ist sinnlos, solange der Strom aus Gaskraftwerken kommt.“** Stimmt das?\n\nBeide Autos bekommen **gleich viel Energie**, 100 kWh: das eine als Erdgas fürs Kraftwerk, das andere als Benzin in den Tank. Bei wem kommt mehr am Rad an?\n\n[[Bild ph-ekette]]\n\n**E-Auto mit Strom aus Erdgas:**\n\n~ Gaskraftwerk 50 %: 100 · 0,5 = 50 kWh\n~ Leitung und Laden 90 %: 50 · 0,9 = 45 kWh\n~ Motor 90 %: 45 · 0,9 ≈ 40 kWh\n\n**Benzinauto:**\n\n~ Motor 28 %: 100 · 0,28 = 28 kWh\n\n[[Klick]]\n\nSelbst mit Gasstrom kommt beim E-Auto mehr am Rad an. Ein Auto, das direkt mit Erdgas fährt, hat ebenfalls einen Verbrennungsmotor und schafft kaum mehr als der Benziner.\n\nFörderung und Transport von Gas und Benzin haben wir bei beiden weggelassen.\n\n[[Klick]]\n\n> **Mehrere Stufen hintereinander:** Die Wirkungsgrade werden **multipliziert**.\n\n[[Klick]]\n\n**Und mit dem österreichischen Strom?**\n\n| Strom­erzeugung in Österreich 2025 | rund |\n| Wasserkraft | [[+]] 50 % |\n| Wind und Sonne | [[+]] 25 % |\n| Erdgas, Kohle und Öl | [[+]] 17 % |\n| Biomasse und Sonstiges | [[+]] 8 % |\n\n2025 führten die Flüsse wenig Wasser. In guten Jahren ist der Anteil der Wasserkraft größer.\n\n**Stellung nehmen:** Wie verändert das die Bilanz? Nenne auch ein Argument, das nicht in der Rechnung steckt (Herstellung, Rohstoffe, Lärm)."
   },
   {
    "typ": "text",
    "titel": "Die Wärmepumpe",
    "text": "**Eine Wärmepumpe liefert mit 1 kWh Strom 4 kWh Wärme. Verstößt das gegen den Energiesatz?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-waermepumpe]]\n\n| | Energie |\n| Strom | [[+]] 1 kWh |\n| Wärme aus der kalten Außenluft | [[+]] 3 kWh |\n| Wärme im Haus | [[+]] 4 kWh |\n\nNein. Sie **pumpt** Wärme von draußen herein, so wie ein Kühlschrank Wärme von innen nach außen schafft.\n\n[[Klick]]\n\n**Wirkungsgrad 400 %?** So liest man es oft. Da wird nur der Strom gezählt:\n\n~ [[Wärme im Haus | Strom]] = [[4 kWh | 1 kWh]] = 4\n\nDiese Zahl heißt **Leistungszahl**. Ein Wirkungsgrad ist sie nicht, denn auch die 3 kWh aus der Luft gehen hinein. Zusammen sind es 4 kWh hinein und 4 kWh heraus, nie mehr als 100 %.\n\n[[Klick]]\n\n**Energie sparen, obwohl sie erhalten bleibt?** Es heißt: weniger wertvolle Energie in lauwarme Umgebung verwandeln.\n\n| Was hilft? | Beispiel |\n| weniger brauchen | [[+]] Dämmung, kurze Wege, Licht aus |\n| besserer Wirkungs­grad | [[+]] LED, Elektro­motor, Wärmepumpe |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 3: Energie im Alltag",
    "aufgaben": [
     "ph1-le-tag-tab",
     "ph1-le-pumpe-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Leistung | P = [[W | t]] in Watt, 1 W = 1 J/s, Steigung im W-t-Diagramm |\n> | Energie aus Leistung | E = P · t, Fläche im P-t-Diagramm |\n> | Kilowattstunde | 1 kWh = 3 600 000 J |\n> | Wirkungs­grad | η = [[E_nutz | E_zu]], nie über 100 %, der Rest erwärmt Gerät und Umgebung |\n> | mehrere Stufen | Wirkungsgrade multiplizieren |\n> | Wärmepumpe | Leistungszahl 3 bis 4: 1 kWh Strom bringt 3 bis 4 kWh Wärme, weil sie Wärme aus der Umgebung holt |\n\n**Rückblick:** Arbeit und Leistung: Erkläre den Unterschied in einem Satz mit Toms und Mias Kisten."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-le-st-luecke",
     "ph1-le-stellung-mc",
     "ph1-le-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph1-impuls",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Impuls und Stöße",
  "beschr": "Bodycheck und Airhockey: Impuls, Impulserhaltung und Rückstoß, elastische und unelastische Stöße, Kraftstoß und Airbag. Etwa 50 Minuten.",
  "thema": "Impuls und Drehbewegungen",
  "schritte": [
   {
    "typ": "text",
    "titel": "Wer trifft härter?",
    "text": "**Bodycheck beim Eishockey: Wer trifft härter, der schwere oder der schnelle Spieler?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-bodycheck]]\n\n| | Spieler A | Spieler B |\n| Masse m | [[+]] 100 kg | [[+]] 70 kg |\n| v in km/h | [[+]] 18 km/h | [[+]] 36 km/h |\n| v in m/s | [[+]] 5 m/s | [[+]] 10 m/s |\n\n[[Klick]]\n\n**Beides zählt. Wir multiplizieren Masse und Geschwindigkeit:**\n\n~ A: 100 · 5 = 500 kg·m/s\n~ B: 70 · 10 = 700 kg·m/s\n\nDer leichtere, schnellere Spieler trifft härter.\n\n[[Klick]]\n\n> **Impuls = Masse mal Geschwindigkeit:**\n> [[Skizze ph-mb-impuls]]\n> ~ p = m · v\n> | Zeichen | Bedeutung | Einheit |\n> | p | Impuls | [p] = 1 kg·m/s |\n> | m | Masse | [m] = 1 kg |\n> | v | Geschwin­digkeit | [v] = 1 m/s |\n> Der Impuls ist ein **Vektor**, er zeigt in Bewegungsrichtung. Nach rechts rechnen wir plus, nach links minus.\n> **In Worten:** Doppelte Masse oder doppelte Geschwindigkeit: doppelter Impuls."
   },
   {
    "typ": "text",
    "titel": "Stoß am Airhockeytisch",
    "text": "**Scheibe 1 (200 g) gleitet mit 3 m/s auf die ruhende Scheibe 2 (100 g). Wie schnell sind beide nach dem Stoß?** Was glaubst du?\n\n[[Animation airhockey]]\n\n[[Klick]]\n\n**Impuls von Scheibe 1 plus Impuls von Scheibe 2** (200 g = 0,2 kg, 100 g = 0,1 kg):\n\n~ vorher: 0,2 · 3 + 0,1 · 0 = 0,6\n~ abgeprallt: 0,2 · 1 + 0,1 · 4 = 0,6\n~ haften: 0,2 · 2 + 0,1 · 2 = 0,6\n\nImpuls wandert von Scheibe 1 zu Scheibe 2. Die **Summe** bleibt gleich: 0,6 kg·m/s.\n\n[[Klick]]\n\n> **Impulserhaltungssatz:** Ohne resultierende Kraft von außen bleibt der Gesamtimpuls gleich:\n> [[Skizze ph-mb-stoss]]\n> ~ vorher = nachher\n> ~ m₁ · v₁ + m₂ · v₂ = m₁ · v₁′ + m₂ · v₂′\n> Der Strich ′ bedeutet „nach dem Stoß“.\n> **In Worten:** Was der eine Körper an Impuls verliert, bekommt der andere dazu.\n\n[[Klick]]\n\n**Warum ist das so?** Beide Scheiben spüren gleich große, entgegengesetzte Kräfte (3. Newtonsches Gesetz), und das gleich lang. Was Scheibe 1 an Impuls verliert, bekommt Scheibe 2 dazu.\n\n**Warum Airhockey?** Die Scheiben schweben auf Luft. Es gibt fast keine Reibung, die den Impuls ändert."
   },
   {
    "typ": "text",
    "titel": "Rückstoß",
    "text": "**Mia steht auf dem Skateboard und wirft einen Medizinball nach vorne. Wie schnell rollt sie zurück?**\n\n[[Animation skatewurf]]\n\n| | Medizinball | Mia mit Board |\n| Masse | [[+]] 3 kg | [[+]] 60 kg |\n| v | [[+]] 4 m/s | [[+]] v = ? |\n\n[[Klick]]\n\nVorher steht alles still, der Gesamtimpuls ist **null**. Er muss auch nachher null sein: Mia bekommt gleich viel Impuls nach hinten wie der Ball nach vorne.\n\n~ 60 · v = 3 · 4\n~ 60 · v = 12 | : 60\n~ v = 0,2 m/s\n\n[[Klick]]\n\n**Genauso funktioniert:**\n\n| Was wird weggestoßen? | Was bewegt sich in die Gegen­richtung? |\n| heißes Gas | [[+]] die Rakete |\n| Wasser aus dem Schlauch | [[+]] der Gartenschlauch |\n| eine Person springt vom Boot ans Ufer | [[+]] das Boot |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Impuls und Rückstoß",
    "aufgaben": [
     "ph1-im-bodycheck-mc",
     "ph1-im-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Elastisch oder unelastisch?",
    "text": "**Zurück zum Airhockey: Der Impuls war immer 0,6. Bleibt auch die Bewegungsenergie gleich?**\n\nBewegungsenergie (mehr dazu im Lernpfad über die Energie):\n\n~ E_kin = [[m · v² | 2]]\n\n[[Klick]]\n\n| | Scheibe 1 | Scheibe 2 | Summe |\n| vorher | [[+]] [[0,2 · 3² | 2]] = 0,9 J | [[+]] 0 J | [[+]] **0,9 J** |\n| prallen ab | [[+]] [[0,2 · 1² | 2]] = 0,1 J | [[+]] [[0,1 · 4² | 2]] = 0,8 J | [[+]] **0,9 J** |\n| haften | [[+]] [[0,2 · 2² | 2]] = 0,4 J | [[+]] [[0,1 · 2² | 2]] = 0,2 J | [[+]] **0,6 J** |\n\nBeim Haften fehlen 0,3 J. Sie sind **innere Energie** geworden: Das Klettband hat sich verformt und ist ein wenig wärmer.\n\n[[Klick]]\n\n> | | elasti­scher Stoß | unelasti­scher Stoß |\n> | Impuls | bleibt gleich | bleibt gleich |\n> | Bewegungs­energie | bleibt gleich | wird kleiner |\n> | Beispiele | fast: Billard­kugeln, Airhockey | Knete, Fangen, Ankuppeln |\n\n[[Klick]]\n\n**Elastischer, genau zentraler Stoß gegen einen ruhenden Körper:**\n\n| Wer stößt? | Was passiert? |\n| beide gleich schwer (Billard) | [[+]] Der Stoßende bleibt stehen, der andere übernimmt sein Tempo. |\n| schwer gegen leicht (Golfschläger, Ball) | [[+]] Der Leichte wird fast doppelt so schnell wie der Schwere. |\n| leicht gegen schwer (Tennisball, Wand) | [[+]] Der Leichte prallt zurück. |\n\n[[Klick]]\n\n**Mini-Experiment:** Leg einen Tennisball genau oben auf einen Basketball und lass beide aus Hüfthöhe fallen. Wie hoch springt der Tennisball? (Gesicht weg!) Wer ist hier der „Golfschläger“?"
   },
   {
    "typ": "text",
    "titel": "Rechenbeispiel: am Verschubbahnhof",
    "text": "**Ein beladener Güterwagen rollt auf einen leeren, die Kupplung rastet ein. Wie schnell rollen beide weiter?**\n\n[[Bild ph-gueter]]\n\n| Gegeben | Wert |\n| beladener Wagen | [[+]] m₁ = 30 t |\n| seine Geschwin­digkeit | [[+]] v₁ = 2 m/s |\n| leerer Wagen | [[+]] m₂ = 10 t, steht |\n\n[[Klick]]\n\n~ vorher = nachher\n~ 30 · 2 + 10 · 0 = (30 + 10) · v′\n~ 60 = 40 · v′ | : 40\n~ v′ = 1,5 m/s\n\nWeil auf beiden Seiten Tonnen stehen, muss man nicht umrechnen.\n\n[[Klick]]\n\n**Um wie viel ändert sich die Geschwindigkeit?**\n\n| | vorher | nachher | Änderung |\n| schwerer Wagen | 2 m/s | 1,5 m/s | [[+]] 0,5 m/s |\n| leichter Wagen | 0 m/s | 1,5 m/s | [[+]] 1,5 m/s |\n\nDer leichte Wagen ist dreimal so leicht, seine Geschwindigkeit ändert sich **dreimal so stark**. Beim Zusammenstoß trifft es immer den Leichteren stärker."
   },
   {
    "typ": "text",
    "titel": "Airbag und Knautschzone",
    "text": "**Beim Unfall muss dein Kopf in jedem Fall von 10 m/s auf 0 abgebremst werden. Was bringt dann ein Airbag?**\n\n[[Bild ph-kraftstoss]]\n\n| Kopf mit 5 kg | ohne Airbag | mit Airbag |\n| Impuls­änderung | [[+]] 5 · 10 = 50 kg·m/s | [[+]] 50 kg·m/s |\n| Bremszeit | [[+]] 0,01 s | [[+]] 0,1 s |\n| Kraft | [[+]] [[50 | 0,01]] = 5000 N | [[+]] [[50 | 0,1]] = 500 N |\n\n[[Klick]]\n\nZehnmal so viel Zeit, nur ein Zehntel der Kraft.\n\n[[Klick]]\n\n**Woher kommt das?** Aus F = m · a. Die Beschleunigung ist Δv durch Δt:\n\n~ F = m · ⟦a⟧ [[+]] = m · ⟦[[Δv | Δt]]⟧ | · Δt\n~ F · Δt = m · Δv\n\nDie Masse bleibt gleich. Darum ist m · Δv genau die Änderung von p = m · v, also **Δp**.\n\n[[Klick]]\n\n> **Kraftstoß = Impulsänderung:**\n> ~ F · Δt = Δp\n> | Zeichen | Bedeutung | Einheit |\n> | F | mittlere Kraft | [F] = 1 N |\n> | Δt | Dauer des Stoßes | [Δt] = 1 s |\n> | Δp | Impuls­änderung | [Δp] = 1 N · s = 1 kg · m/s |\n> Im F-t-Diagramm ist das die Fläche unter der Linie. Ist Δp vorgegeben wie beim Airbag: längere Zeit, kleinere Kraft.\n> **In Worten:** Doppelte Kraft oder doppelt so lange Wirkung: doppelte Impulsänderung.\n\n[[Klick]]\n\n**Wo nützt man das noch?** Knautschzone, Helm, dicke Matte beim Hochsprung, Knie beugen beim Landen, Hände mitnehmen beim Ballfangen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Stöße im Diagramm",
    "aufgaben": [
     "ph1-im-vt-tab",
     "ph1-im-curling-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Impuls | p = m · v, Vektor, Einheit kg·m/s |\n> | Impuls­erhaltung | Gesamt­impuls vorher = nachher (ohne resultierende Kraft von außen) |\n> | Rückstoß | aus der Ruhe: gleich große Impulse in Gegen­richtung |\n> | elasti­scher Stoß | Bewegungs­energie bleibt gleich; gleich schwere Körper tauschen die Geschwin­digkeit |\n> | unelasti­scher Stoß | ein Teil der Bewegungs­energie wird innere Energie (bleibende Verformung, Erwärmung); bleiben sie zusammen: m₁ · v₁ = (m₁ + m₂) · v′ |\n> | Kraftstoß | F · Δt = Δp; längere Zeit, kleinere Kraft (Airbag, Knautsch­zone) |\n\n**Rückblick:** Auf wen hast du beim Bodycheck getippt? Erkläre in einem Satz, warum die Masse allein nicht reicht.\n\n**Stellung nehmen:** „In einem großen, schweren Auto bin ich sicherer.“ Stimmt das für dich? Für die anderen? Für alle zusammen?\n\n**Weiter:** Gibt es auch einen Impuls beim Drehen? [[Lernpfad: Kreisbewegung und Drehimpuls]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-im-ft-tab",
     "ph1-im-st-stoss-mc",
     "ph1-im-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph1-rotation",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Kreisbewegung und Drehimpuls",
  "beschr": "Karussell: Umlaufdauer, Winkel- und Bahngeschwindigkeit, Zentripetalkraft; Drehsessel, Headspin und Pulsar: Trägheitsmoment und Drehimpuls. Etwa 50 Minuten.",
  "thema": "Impuls und Drehbewegungen",
  "schritte": [
   {
    "typ": "text",
    "titel": "Außen oder innen?",
    "text": "**Tom sitzt im Karussell außen, Mia innen. Wer ist schneller, oder sind beide gleich schnell?** Was glaubst du?\n\n[[Animation kreisen]]\n\n[[Klick]]\n\n**Wie lang ist eine Runde?** So lang wie der **Kreisumfang**. Lass ein Rad einmal abrollen:\n\n[[Bild ph-umfang]]\n\nDer Umfang ist bei jedem Kreis rund 3,14-mal so lang wie der Durchmesser. Diese Zahl heißt **π** (Pi).\n\n~ Umfang = Durchmesser · π [[+]] = 2 · r · π\n\n[[Klick]]\n\n**Für eine Runde brauchen beide gleich lang, aber der Weg ist verschieden:**\n\n| | Tom | Mia |\n| Radius r | [[+]] 10 m | [[+]] 5 m |\n| Weg = Umfang 2 · r · π | [[+]] 62,8 m | [[+]] 31,4 m |\n| Zeit T | [[+]] 6,28 s | [[+]] 6,28 s |\n| v = Weg : Zeit | [[+]] [[62,8 | 6,28]] = 10 m/s | [[+]] [[31,4 | 6,28]] = 5 m/s |\n\nDoppelter Radius, doppelte Geschwindigkeit.\n\n[[Klick]]\n\n> **Bahngeschwindigkeit:** Kreisumfang durch Zeit für eine Runde.\n> [[Skizze ph-mb-bahn]]\n> ~ v = [[2 · r · π | T]]\n> | Zeichen | Bedeutung | Einheit |\n> | v | Bahn­geschwin­digkeit | [v] = 1 m/s |\n> | 2 · r · π | Kreisumfang: Weg einer Runde | [U] = 1 m |\n> | r | Radius | [r] = 1 m |\n> | T | Umlaufdauer (eine Runde) | [T] = 1 s |\n> **In Worten:** Doppelter Radius: doppelte Geschwindigkeit. Halbe Umlaufdauer: auch doppelte Geschwindigkeit."
   },
   {
    "typ": "text",
    "titel": "Wie schnell dreht es sich?",
    "text": "**Beide sitzen auf demselben Karussell. Was ist bei Tom und Mia gleich?**\n\n[[Klick]]\n\nBeide überstreichen in derselben Zeit denselben **Winkel**.\n\n[[Klick]]\n\n**Winkel ohne Grad:** Man zählt, wie oft der Radius in den Bogen passt. Passt er genau einmal hinein, ist das **1 Radiant** (1 rad). Der Name kommt vom Radius.\n\n[[Bild ph-radiant]]\n\n~ Winkel = [[Bogen | Radius]]\n~ 360° = [[2 · r · π | r]] [[+]] = 2π [[+]] ≈ 6,28 rad\n\n[[Klick]]\n\n**Winkel pro Zeit, für beide gleich:**\n\n~ ω = [[Winkel | Zeit]]\n~ ω = [[2π | T]] [[+]] = [[6,28 | 6,28]] [[+]] = 1 rad/s\n\n[[Klick]]\n\n**Und jetzt mal Radius:**\n\n| | Tom | Mia |\n| r · ω | [[+]] 10 · 1 = 10 | [[+]] 5 · 1 = 5 |\n\nDas ist genau die Geschwindigkeit von vorhin.\n\n[[Klick]]\n\n> | Größe | Formel | Einheit |\n> | Frequenz f: Runden pro Sekunde | [[1 | T]] | [f] = 1/s = 1 Hz (Hertz) |\n> | Winkel­geschwin­digkeit ω: Winkel pro Sekunde | [[2π | T]] = 2π · f | [ω] = 1 rad/s |\n> | Bahn­geschwin­digkeit v: Weg pro Sekunde | r · ω | [v] = 1 m/s |\n> **Winkelgeschwindigkeit:** überall gleich. **Bahngeschwindigkeit:** außen größer."
   },
   {
    "typ": "text",
    "titel": "Die Schnur reißt",
    "text": "**Ein Puck kreist an einer Schnur am Airhockeytisch, du schaust von oben zu. Die Schnur reißt. Gleitet er nach außen oder geradeaus weiter?** Was glaubst du?\n\n[[Animation schnurreisst]]\n\n[[Klick]]\n\nGeradeaus, in der Richtung, in die er gerade unterwegs war (**tangential**). Der Tisch trägt ihn, Reibung gibt es fast keine. Ohne resultierende Kraft bewegt sich ein Körper geradlinig weiter: 1. Newtonsches Gesetz.\n\n[[Klick]]\n\nVorher hat ihn die Schnur ständig zur Mitte gezogen. Das Tempo bleibt gleich, aber die **Richtung** ändert sich dauernd.\n\n[[Klick]]\n\nAuch eine Richtungsänderung ist eine Beschleunigung, und dafür braucht es eine Kraft:\n\n> **Zentripetalkraft:** Jede Kreisbewegung braucht eine Kraft zur Mitte.\n> [[Skizze ph-mb-kreis]]\n> ~ F_Z = [[m · v² | r]] = m · r · ω²\n> **In Worten:** Doppelte Masse oder halber Radius: doppelte Kraft. Mit der Geschwindigkeit wächst die Kraft **quadratisch**.\n\n[[Klick]]\n\n| Kreis­bewegung | Wer zieht zur Mitte? |\n| Hammerwurf | [[+]] das Seil, an dem die Werferin zieht |\n| Auto in der Kurve | [[+]] die Haft­reibung der Reifen |\n| Mond um die Erde | [[+]] die Gravitation |\n\nReicht die Haftreibung nicht (Eis, zu schnell), dann rutscht das Auto geradeaus aus der Kurve."
   },
   {
    "typ": "text",
    "titel": "Rechenbeispiel: Auto in der Kurve",
    "text": "**Ein Auto (1000 kg) fährt mit 36 km/h durch eine Kurve mit 50 m Radius. Wie viel Reibung braucht es? Und bei doppeltem Tempo?**\n\n| | 36 km/h | 72 km/h |\n| v in m/s | [[+]] 10 m/s | [[+]] 20 m/s |\n| v² | [[+]] 100 | [[+]] 400 |\n| F_Z | [[+]] [[1000 · 100 | 50]] = 2000 N | [[+]] [[1000 · 400 | 50]] = 8000 N |\n\n[[Klick]]\n\nDoppeltes Tempo, **vierfache** Kraft. Halber Radius (engere Kurve), doppelte Kraft.\n\n[[Klick]]\n\n**Und die Fliehkraft?** Im Karussell spürst du, wie es dich nach außen drückt.\n\n| Wer schaut zu? | Was sieht man? |\n| Mia fährt mit | [[+]] Eine Kraft drückt mich nach außen (**Zentrifugalkraft**). |\n| Tom steht daneben | [[+]] Mia will geradeaus weiter. Der Sitz zwingt sie auf die Kreisbahn. |\n\nDie Zentrifugalkraft gibt es nur für den, der sich mitdreht. Man nennt sie **Scheinkraft**. Dahinter steckt die Trägheit."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Kreisbewegung",
    "aufgaben": [
     "ph1-ro-vr-tab",
     "ph1-ro-kurve-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Am Drehsessel",
    "text": "**Mia sitzt am Drehsessel, in jeder Hand eine Hantel, die Arme weit ausgestreckt. Tom schubst sie an. Dann zieht sie die Arme an. Was passiert?**\n\n[[Animation sesseldreh]]\n\n[[Klick]]\n\nSie dreht sich **schneller**, obwohl niemand mehr anschiebt. Bei Drehungen zählt nicht nur die Masse, sondern auch, wie weit sie von der Achse weg ist.\n\n[[Klick]]\n\n> **Trägheitsmoment J:** Es zählt, wie viel Masse wie weit außen sitzt.\n> ~ J = m₁ · r₁² + m₂ · r₂² + …\n> | Zeichen | Bedeutung | Einheit |\n> | J | Trägheits­moment | [J] = 1 kg · m² |\n> | m₁, m₂ | Massen der Teile | [m] = 1 kg |\n> | r₁, r₂ | Abstände von der Achse | [r] = 1 m |\n> Großes J heißt: schwer in Drehung zu versetzen und schwer zu bremsen.\n> **In Worten:** Doppelte Masse: doppeltes J. Doppelter Abstand von der Achse: **vierfaches** J.\n\n[[Klick]]\n\n| | Arme ausgestreckt | Arme angezogen |\n| J | [[+]] 3 kg·m² | [[+]] 1 kg·m² |\n| ω | [[+]] 2 rad/s | [[+]] 6 rad/s |\n| J · ω | [[+]] 3 · 2 = **6** | [[+]] 1 · 6 = **6** |\n\n[[Klick]]\n\n> **Drehimpuls:**\n> [[Skizze ph-mb-dreh]]\n> ~ L = J · ω\n> **Drehimpulserhaltung:** Dreht niemand von außen an, dann bleibt L gleich:\n> ~ J · ω = J′ · ω′\n> Kleineres Trägheitsmoment, schnellere Drehung.\n> **In Worten:** Doppeltes Trägheitsmoment oder doppeltes ω: doppelter Drehimpuls.\n\n[[Klick]]\n\n**Mini-Experiment:** Bürosessel, zwei volle Wasserflaschen, Füße hoch, anschubsen lassen, Arme anziehen, wieder ausstrecken. Danach kurz sitzen bleiben!"
   },
   {
    "typ": "text",
    "titel": "Vom Headspin zum Pulsar",
    "text": "**Die Breakdancerin holt mit weit gegrätschten Beinen Schwung. Was macht sie, damit sie richtig loswirbelt? Und wie bremst sie?**\n\n[[Bild ph-headspin]]\n\n| Beine | J | ω |\n| gegrätscht | [[+]] groß | [[+]] klein |\n| zusammen | [[+]] klein | [[+]] groß |\n\nZum Bremsen macht sie die Beine wieder breit. In welchen Sportarten nützt man das noch?\n\n[[Klick]]\n\n**Dasselbe macht ein Stern am Ende seines Lebens:**\n\n| | Radius | eine Drehung |\n| Kern des Sterns | [[+]] einige Tausend km | [[+]] viele Minuten |\n| Pulsar im Krebsnebel | [[+]] rund 10 km | [[+]] 0,03 s (30-mal pro Sekunde) |\n\nDer Kern stürzt in sich zusammen, J wird winzig, ω riesig."
   },
   {
    "typ": "text",
    "titel": "Zylinderrennen",
    "text": "**Zwei gleich schwere, gleich große Zylinder rollen eine Rampe hinunter. Einer ist voll, einer hohl. Welcher ist zuerst unten?** Was glaubst du?\n\n[[Animation zylinderrennen]]\n\n[[Klick]]\n\nDer **Vollzylinder** gewinnt.\n\n| | Voll­zylinder | Hohl­zylinder |\n| Masse sitzt | [[+]] auch nahe der Achse | [[+]] ganz außen |\n| Trägheits­moment | [[+]] kleiner | [[+]] größer |\n| Energie in der Drehung | [[+]] ein Drittel | [[+]] die Hälfte |\n| Energie für die Fahrt | [[+]] zwei Drittel | [[+]] die Hälfte |\n\n[[Klick]]\n\n> **Rotationsenergie:**\n> ~ E_rot = [[J · ω² | 2]]\n> Wie E_kin = [[m · v² | 2]], nur mit J statt m und ω statt v.\n> **In Worten:** Doppeltes Trägheitsmoment: doppelte Energie. Doppeltes ω: **vierfache** Energie."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Drehimpuls",
    "aufgaben": [
     "ph1-ro-hantel-mc",
     "ph1-ro-sessel-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "Geradlinige Bewegung und Drehung gehorchen denselben Gesetzen, nur mit anderen Größen:\n\n> | geradlinig | Drehung |\n> | Weg s | Winkel φ (in rad) |\n> | Geschwin­digkeit v | Winkel­geschwin­digkeit ω, v = r · ω |\n> | Masse m | Trägheits­moment J |\n> | Impuls p = m · v | Drehimpuls L = J · ω |\n> | E_kin = [[m · v² | 2]] | E_rot = [[J · ω² | 2]] |\n> | Impuls­erhaltung (Airhockey) | Dreh­impuls­erhaltung (Drehsessel, Pulsar) |\n\n> **Zentripetalkraft:** F_Z = [[m · v² | r]], zeigt zur Mitte. Seil, Reibung oder Gravitation liefern sie.\n> **Zentrifugalkraft:** Scheinkraft, nur für Mitfahrende.\n\n**Rückblick:** Die Schnur reißt. Was hast du am Anfang gesagt? Welche Beobachtung verleitet einen zu „nach außen“?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-ro-pulsar-mc",
     "ph1-ro-st-galaxie-mc",
     "ph1-ro-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph1-schwingung",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Pendel und Schwingungen",
  "beschr": "Affe an der Feder, Begriffe einer Schwingung, Federpendel, lineares Kraftgesetz, Kreisbewegung und Sinuskurve, Fadenpendel, g auf dem Mars. Etwa 55 Minuten.",
  "thema": "Schwingungen",
  "schritte": [
   {
    "typ": "text",
    "titel": "Ein Affe an der Feder",
    "text": "**Ein Stoffaffe hängt an einer Feder. Mia hebt ihn 10 cm an und lässt los. Dann hebt sie ihn 20 cm an. Braucht er beim weiten Weg länger für ein Auf und Ab?** Was glaubst du?\n\n[[Animation federaffe]]\n\n[[Klick]]\n\n| angehoben um | einmal auf und ab |\n| 10 cm | [[+]] 2 s |\n| 20 cm | [[+]] 2 s |\n\n[[Klick]]\n\nBeides dauert **gleich lang**. Der Weg ist doppelt so weit, aber der Affe ist auch doppelt so schnell unterwegs. Warum das so ist, klären wir gleich."
   },
   {
    "typ": "text",
    "titel": "Vier Wörter für jede Schwingung",
    "text": "**Ein Hin und Her um eine Ruhelage heißt Schwingung. Wie beschreibt man sie genau?**\n\n[[Klick]]\n\n[[Bild ph-schwing]]\n\n| Begriff | Bedeutung |\n| Auslenkung y (Elongation) | [[+]] wo der Körper gerade ist, von der Ruhelage aus gemessen |\n| Amplitude r | [[+]] größte Auslenkung |\n| Schwingungs­dauer T | [[+]] Zeit für ein Hin und Her |\n| Frequenz f | [[+]] Schwin­gungen pro Sekunde |\n\n[[Klick]]\n\n**Zahlenbeispiel:** der Affe an der Feder.\n\n~ T = 2 s\n~ f = [[1 | T]] [[+]] = [[1 | 2 s]] [[+]] = 0,5 Hz\n\nIn jeder Sekunde schafft er eine halbe Schwingung.\n\n[[Klick]]\n\n> **Frequenz:**\n> ~ f = [[1 | T]]\n> | Zeichen | Bedeutung | Einheit |\n> | f | Frequenz: Schwin­gungen pro Sekunde | [f] = 1/s = 1 Hz (Hertz) |\n> | T | Schwingungs­dauer | [T] = 1 s |\n> **In Worten:** Halbe Schwingungsdauer: doppelte Frequenz.\n\n[[Klick]]\n\nSchwingungen sind überall: Gitarrensaite, Stimmgabel, Autofederung, Herzschlag, Wechselstrom (50 Hz)."
   },
   {
    "typ": "text",
    "titel": "Was macht den Affen langsamer?",
    "text": "**Ein viermal so schwerer Affe an der gleichen Feder: Schwingt er schneller oder langsamer? Und an einer härteren Feder?** Was glaubst du?\n\n[[Animation affenfeder]]\n\n[[Klick]]\n\n| Affe | Feder | T |\n| 0,5 kg | 20 N/m | [[+]] 1 s |\n| 2 kg | 20 N/m | [[+]] 2 s |\n| 2 kg | 80 N/m | [[+]] 1 s |\n\nDer schwere Affe ist **träger**, darum dauert es länger. Die harte Feder **zieht stärker**, darum geht es schneller.\n\n[[Klick]]\n\nVierfache Masse, aber nur **doppelte** Schwingungsdauer: In der Formel steht eine **Wurzel**.\n\n[[Klick]]\n\n> **Federpendel:**\n> [[Skizze ph-mb-federpendel]]\n> ~ T = 2π · √([[m | k]])\n> | Zeichen | Bedeutung | Einheit |\n> | T | Schwingungs­dauer | [T] = 1 s |\n> | m | Masse | [m] = 1 kg |\n> | k | Feder­konstante | [k] = 1 N/m |\n> **In Worten:** **Vierfache** Masse: doppelte Schwingungsdauer. Vierfache Federkonstante: halbe Schwingungsdauer. Die Amplitude ist egal.\n\n[[Klick]]\n\n**Nachgerechnet** für den kleinen Affen:\n\n~ m = 0,5 kg\n~ k = 20 N/m\n~ T = 2π · √([[0,5 | 20]]) [[+]] = 6,28 · 0,158 [[+]] ≈ 1 s\n\nDas passt zur Animation."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Schwingung an der Feder",
    "aufgaben": [
     "ph1-sw-vogel-tab",
     "ph1-sw-feder-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Wer zieht den Affen zurück?",
    "text": "**Der Affe ist einmal über der Ruhelage, einmal darunter. Wohin zieht ihn die Kraft?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-rueck]]\n\nImmer zurück zur **Ruhelage**. Genau dort heben sich Federkraft und Gewichtskraft auf. Der Affe ist aber träge und schießt jedes Mal darüber hinaus.\n\n[[Klick]]\n\n**Wie groß ist diese Kraft?** Nach dem Hookeschen Gesetz, hier mit k = 20 N/m:\n\n| Auslenkung y | 0 | 10 cm | 20 cm | 30 cm |\n| Kraft zurück | 0 | [[+]] 2 N | [[+]] 4 N | [[+]] 6 N |\n\nDoppelte Auslenkung, doppelte Kraft: Das ist ein **lineares Kraftgesetz**.\n\n[[Klick]]\n\n**Darum ist die Amplitude egal:** Der Weg ist doppelt so weit, aber die Kraft ist auch doppelt so groß.\n\n[[Klick]]\n\n> **Ursache der harmonischen Schwingung: das lineare Kraftgesetz**\n> ~ F = −k · y\n> | Zeichen | Bedeutung | Einheit |\n> | F | rücktreibende Kraft | [F] = 1 N |\n> | y | Auslenkung aus der Ruhelage | [y] = 1 m |\n> | k | Kraft je Meter Auslenkung | [k] = 1 N/m |\n> **Alles**, wofür dieses Gesetz gilt, schwingt **harmonisch**: Die Kurve ist eine Sinuskurve, und T hängt nicht von der Amplitude ab.\n> **In Worten:** Doppelte Auslenkung: doppelte Kraft. Das Minus heißt: immer zur Ruhelage hin.\n\n[[Klick]]\n\n| Schwingung | harmonisch? |\n| Stimmgabel | [[+]] ja: Die Zinken biegen sich wie eine Feder. |\n| Wasser schwappt in der Badewanne | [[+]] bei kleinen Wellen fast genau |\n| hüpfender Ball | [[+]] nein: In der Luft ist die Kraft immer gleich groß. |\n| Herzschlag | [[+]] nein: Das EKG ist keine Sinuskurve. |"
   },
   {
    "typ": "text",
    "titel": "Schwingung und Kreis",
    "text": "**Eine Kugel fährt auf einem Drehteller im Kreis. Eine Lampe leuchtet von der Seite. Was macht der Schatten an der Wand?** Was glaubst du?\n\n[[Animation kreisschatten]]\n\n[[Klick]]\n\nDer Schatten **schwingt**, und seine Kurve ist eine **Sinuskurve**, genau wie beim Affen. Eine Runde am Teller ist ein Hin und Her an der Wand.\n\n[[Klick]]\n\n**Zahlenbeispiel:** Wo ist der Schatten nach 0,5 s?\n\n~ r = 5 cm\n~ T = 4 s\n~ ω = [[2π | T]] [[+]] = [[6,28 | 4]] [[+]] = 1,57 pro Sekunde\n~ y = r · sin(ω · t) [[+]] = 5 · sin(1,57 · 0,5) [[+]] ≈ 3,5 cm\n\nTaschenrechner auf **RAD** stellen.\n\n[[Klick]]\n\n> **Harmonische Schwingung:**\n> ~ y(t) = r · sin(ω · t)\n> ~ ω = [[2π | T]] = 2π · f\n> r ist die Amplitude, ω die Kreisfrequenz. Sie ist dieselbe Größe wie die Winkelgeschwindigkeit der Kreisbewegung.\n> **In Worten:** Doppeltes r: schwingt doppelt so weit. Doppeltes ω: halbe Schwingungsdauer.\n\n[[Klick]]\n\n**Und was hat das mit der Feder zu tun?** Zur Mitte zieht die Zentripetalkraft F_Z = m · r · ω². An der Wand sieht man nur ihren senkrechten Teil F.\n\n[[Bild ph-projektion]]\n\nDas Dreieck der Kräfte hat dieselbe Form wie das Dreieck aus y und r:\n\n~ [[F | F_Z]] = [[y | r]] | · F_Z\n~ F = [[y | r]] · ⟦m · r · ω²⟧ [[+]] = m · ω² · y\n\nWieder ein **lineares Kraftgesetz**! Vor dem y steht einmal k, einmal m · ω²:\n\n~ k = m · ω² | : m\n~ ω² = [[k | m]] | √\n~ ω = √([[k | m]])\n\n[[Klick]]\n\n~ T = [[2π | ω]] [[+]] = 2π · √([[m | k]])\n\nSo kommt man auf die Formel für das Federpendel."
   },
   {
    "typ": "text",
    "titel": "Das Seil am Badesee",
    "text": "**Am Badesee hängen zwei gleich lange Seile. Mia und ihr doppelt so schwerer Onkel Franz schwingen gleichzeitig los. An der Feder war der Schwere langsamer. Und hier?** Was glaubst du?\n\n[[Animation seilsee]]\n\n[[Klick]]\n\n| | Masse | Seil | ein Hin und Her |\n| Mia | 50 kg | lang | [[+]] 4 s |\n| Franz | 100 kg | lang | [[+]] 4 s |\n| Franz | 100 kg | kurz | [[+]] 2 s |\n\n[[Klick]]\n\nBeim Pendel ist die **Masse** egal, wie beim freien Fall: Franz wird doppelt so stark angezogen, ist aber auch doppelt so träge. Nur die **Länge** des Seils zählt.\n\n[[Klick]]\n\n**Mini-Experiment:** Schlüsselbund an eine Schnur, 1 m lang. Stopp 10 Schwingungen. Dann doppelt so viele Schlüssel. Dann die Schnur kürzer."
   },
   {
    "typ": "text",
    "titel": "Das Fadenpendel",
    "text": "**Schwingt auch ein Pendel harmonisch?** Dann müsste die rücktreibende Kraft proportional zur Auslenkung sein.\n\n[[Klick]]\n\n[[Bild ph-fadenpendel]]\n\nDie Gewichtskraft F_G wird zerlegt. Ein Teil spannt den Faden. Der andere Teil zeigt zur Mitte zurück.\n\n[[Klick]]\n\nFür **kleine Ausschläge** hat das Kräftedreieck dieselbe Form wie das Dreieck aus Faden und Auslenkung s:\n\n~ [[F_rück | F_G]] ≈ [[s | l]] | · F_G\n~ F_rück ≈ [[⟦m · g⟧ | l]] · s\n\nDoppelte Auslenkung, doppelte Kraft: ein **lineares Kraftgesetz** mit k = [[m · g | l]]. Also schwingt auch das Pendel harmonisch.\n\n[[Klick]]\n\n**Jetzt setzen wir k in die Formel für das Federpendel ein:**\n\n~ T = 2π · √([[m | ⟦k⟧]]) [[+]] = 2π · √([[m | ⟦m · g / l⟧]]) [[+]] = 2π · √([[l | g]])\n\nDie Masse kürzt sich. Darum sind Mia und Franz gleich schnell.\n\n[[Klick]]\n\n**Rechenbeispiel:** Mias Seil ist 4 m lang.\n\n~ l = 4 m\n~ g ≈ 10 m/s²\n~ T ≈ 2π · √([[4 | 10]]) [[+]] = 6,28 · 0,63 [[+]] ≈ 4 s\n\n[[Klick]]\n\n**Ein viermal so langes Pendel: Braucht es auch viermal so lang?**\n\n| Länge l | 0,25 m | 1 m | 4 m |\n| Schwingungs­dauer T | [[+]] 1 s | [[+]] 2 s | [[+]] 4 s |\n\n[[Klick]]\n\n> **Fadenpendel** (kleine Ausschläge):\n> [[Skizze ph-mb-pendel]]\n> ~ T = 2π · √([[l | g]])\n> | Zeichen | Bedeutung | Einheit |\n> | l | Länge bis zur **Mitte** der Kugel | [l] = 1 m |\n> | g | Fall­beschleu­nigung | [g] = 1 m/s² |\n> **In Worten:** **Vierfache** Länge: doppelte Schwingungsdauer. Masse und Amplitude sind egal.\n\n[[Klick]]\n\n**Und bei großen Ausschlägen?** Dann zieht es schwächer zurück als nach dem linearen Gesetz. Bei 30° dauert eine Schwingung um 2 % länger, bei 90° schon um 18 %."
   },
   {
    "typ": "text",
    "titel": "Mit einer Schnur auf dem Mars",
    "text": "**Eine Astronautin will wissen, wie stark der Mars anzieht. Sie hat nur eine Schnur, einen Stein und eine Uhr.** Reicht das?\n\n[[Klick]]\n\nSie lässt den Stein pendeln und stoppt **10 Schwingungen** auf einmal: 32,6 s.\n\n~ l = 1 m\n~ 10 · T = 32,6 s | : 10\n~ T = 3,26 s\n\n[[Klick]]\n\nSie formt die Pendelformel auf g um:\n\n~ T = 2π · √([[l | g]]) | (…)²\n~ T² = 4π² · [[l | g]] | · g\n~ T² · g = 4π² · l | : T²\n~ g = [[4π² · l | T²]]\n\n[[Klick]]\n\n~ g = [[39,5 · 1 | 3,26²]] [[+]] = [[39,5 | 10,6]] [[+]] ≈ 3,7 m/s²\n\n[[Klick]]\n\n**Warum 10 Schwingungen?** Beim Stoppen verschätzt man sich um etwa 0,2 s.\n\n| Gestoppt | Fehler bei T |\n| 1 Schwingung | [[+]] 0,2 s |\n| 10 Schwin­gungen | [[+]] 0,02 s |\n\n[[Klick]]\n\n**Eine Pendeluhr am Mond:** Dort ist g nur ein Sechstel. Also ist T um den Faktor √6 ≈ 2,4 länger, und die Uhr geht in Zeitlupe. Nach einer Stunde zeigt sie erst 24 Minuten."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Pendel und harmonische Schwingung",
    "aufgaben": [
     "ph1-sw-lesen-tab",
     "ph1-sw-harmonisch-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Schwingung | Hin und Her um die Ruhelage: Auslenkung y, Amplitude r, Schwingungs­dauer T |\n> | Frequenz | f = [[1 | T]] in Hertz |\n> | Federpendel | T = 2π · √([[m | k]]): Masse und Feder­konstante |\n> | Ursache | lineares Kraftgesetz F = −k · y: doppelte Auslenkung, doppelte Kraft zurück |\n> | harmonisch | y = r · sin(ω · t), wie der Schatten einer Kreis­bewegung |\n> | Kreisfrequenz | ω = [[2π | T]] = 2π · f |\n> | Fadenpendel | T = 2π · √([[l | g]]): nur Länge und g, bei kleinen Ausschlägen |\n> | g messen | g = [[4π² · l | T²]], viele Schwin­gungen stoppen |\n\n**Rückblick:** An der Feder ist der schwere Affe langsamer, am Seil sind Mia und Onkel Franz gleich schnell. Was hast du zuerst gedacht? Erkläre den Unterschied.\n\n**Weiter:** Was passiert, wenn man eine Schwingung im richtigen Takt anstößt? [[Lernpfad: Resonanz]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-sw-st-luecke",
     "ph1-sw-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph1-resonanz",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Resonanz",
  "beschr": "Waschmaschine und Schaukel: Eigenfrequenz und Takt, Dämpfung, Resonanzkurve, nützliche und gefährliche Resonanz. Etwa 40 Minuten.",
  "thema": "Schwingungen",
  "schritte": [
   {
    "typ": "text",
    "titel": "Warum hüpft die Waschmaschine?",
    "text": "**Die Waschmaschine fährt zum Schleudern hoch. Bei welcher Drehzahl rüttelt sie am stärksten?** Was glaubst du: bei der höchsten?\n\n[[Animation waschmaschine]]\n\n[[Klick]]\n\n| Drehzahl | Ausschlag |\n| 0 U/min | [[+]] 0 mm |\n| 200 U/min | [[+]] 1 mm |\n| 400 U/min | [[+]] 14 mm |\n| 800 U/min | [[+]] 3 mm |\n| 1200 U/min | [[+]] 3 mm |\n\n[[Klick]]\n\nNicht die Stärke zählt, sondern der **Takt**. Die Trommel hängt an Federn und schwingt von selbst in einem bestimmten Takt. Die Wäsche liegt ungleich verteilt und gibt ihr bei jeder Umdrehung einen Stoß. Bei 400 U/min kommt jeder Stoß genau im richtigen Moment."
   },
   {
    "typ": "text",
    "titel": "Schubsen im richtigen Takt",
    "text": "**Mia schaukelt. Tom schubst jedes Mal ganz leicht. Was ist besser: im Takt oder möglichst oft?** Probiere beides.\n\n[[Animation schaukel]]\n\n[[Klick]]\n\n| | im Takt | zu schnell |\n| Pause zwischen den Schubsern | 3 s | 1,9 s |\n| Schubser in 24 s | [[+]] 8 | [[+]] 13 |\n| Mias Ausschlag am Ende | [[+]] fast 1 m | [[+]] winzig |\n\n[[Klick]]\n\nIm Takt bringt jeder Schubs Energie dazu. Sie **sammelt sich** Schwingung für Schwingung an: kleine Ursache, große Wirkung.\n\n[[Klick]]\n\n> | Begriff | Bedeutung |\n> | Eigen­frequenz f₀ | so schwingt etwas, wenn man es einmal anstößt und dann in Ruhe lässt (**freie Schwingung**) |\n> | Anregungs­frequenz f | so oft pro Sekunde wird von außen angestoßen (**erzwungene Schwingung**) |\n> | Resonanz | f = f₀: Die Schwingung schaukelt sich auf |\n\n[[Klick]]\n\n**Zahlenbeispiel:** Mias Schaukel braucht 3 s für ein Hin und Her.\n\n~ f₀ = [[1 | T]] [[+]] = [[1 | 3 s]] [[+]] ≈ 0,33 Hz"
   },
   {
    "typ": "text",
    "titel": "Dämpfung",
    "text": "**Niemand schubst mehr. Was passiert mit der Schaukel?**\n\n[[Klick]]\n\n[[Bild ph-daempf]]\n\n| | mit der Zeit |\n| Amplitude | [[+]] wird kleiner |\n| Schwingungs­dauer | [[+]] bleibt gleich |\n| Energie | [[+]] wird durch Reibung zu innerer Energie |\n\n[[Klick]]\n\n> **Dämpfung:** Reibung nimmt der Schwingung Energie weg. Die Amplitude nimmt ab, die Frequenz bleibt gleich.\n\n[[Klick]]\n\nManchmal **will** man Dämpfung: Ohne Stoßdämpfer würde ein Auto nach jeder Bodenwelle lange weiterschaukeln."
   },
   {
    "typ": "text",
    "titel": "Die Resonanzkurve",
    "text": "**Zurück zur Waschmaschine. Was bringt ein Dämpfer?** Schalte oben in der Animation um und vergleiche.\n\n[[Klick]]\n\n[[Bild ph-reskurve]]\n\n| | schwache Dämpfung | starke Dämpfung |\n| Form der Kurve | [[+]] hoch und schmal | [[+]] flach und breit |\n| bei der Eigen­frequenz | [[+]] sehr große Amplitude | [[+]] kleine Amplitude |\n| weit weg davon | [[+]] kaum ein Unterschied | [[+]] kaum ein Unterschied |\n\n[[Klick]]\n\n> **Resonanz:** Stimmt die Anregungsfrequenz mit der Eigenfrequenz überein, wird die Amplitude am größten.\n> ~ f = f₀\n> Bei schwacher Dämpfung kann etwas dabei kaputtgehen (**Resonanzkatastrophe**)."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung: Resonanz",
    "aufgaben": [
     "ph1-rs-kurve-klick",
     "ph1-rs-kurven-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Resonanz: nützlich oder gefährlich?",
    "text": "**Wo hilft Resonanz, wo schadet sie?** Überlege zu jeder Spalte ein Beispiel, bevor du weiterklickst.\n\n| nützlich | gefährlich |\n| [[+]] Schaukel | [[+]] Wasch­maschine beim Hochfahren |\n| [[+]] Radio: abgestimmt auf den Sender | [[+]] Brücken: Tacoma 1940 (Wind), London 2000 (Gleich­schritt) |\n| [[+]] Gitarre und Geige: Der Holzkörper verstärkt | [[+]] Häuser bei Erdbeben |\n| [[+]] MRT im Krankenhaus | [[+]] Auto mit kaputten Stoßdämpfern |\n\n[[Klick]]\n\n**Was kann man tun?**\n\n| Maßnahme | Beispiel |\n| Takt vermeiden | [[+]] Soldaten gehen über Brücken nicht im Gleich­schritt |\n| Eigen­frequenz verschieben | [[+]] Bauteil steifer oder schwerer machen |\n| Dämpfer einbauen | [[+]] Stoßdämpfer im Auto, Pendel im Hochhaus |\n\n[[Klick]]\n\n**Stellung nehmen:** Ein Hochhaus soll in einem Erdbebengebiet gebaut werden. Erdbebenwellen haben meist 0,1 bis 10 Hz. Was muss die Ingenieurin über das Haus wissen? Welche zwei Maßnahmen schlägst du vor?"
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | freie Schwingung | schwingt mit der Eigen­frequenz f₀ |\n> | erzwungene Schwingung | schwingt mit der Anregungs­frequenz f mit |\n> | Dämpfung | Reibung: Amplitude nimmt ab, Frequenz bleibt gleich |\n> | Resonanz | f = f₀: größte Amplitude, die Energie sammelt sich an |\n> | Resonanz­kurve | schwache Dämpfung: hoch und schmal; starke Dämpfung: flach und breit |\n\n[[Bild ph-reskurve]]\n\n**Rückblick:** Waschmaschine: Hättest du vorher gesagt, dass „schneller“ auch „ruhiger“ heißen kann? Was könnte der Hersteller tun, damit sie beim Hochfahren weniger rüttelt?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-rs-st-bus-mc",
     "ph1-rs-luecke",
     "ph1-rs-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph1-wellen",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Wellen",
  "beschr": "Ente am Teich, Quer- und Längswellen, Wellengleichung am Seil, Interferenz und Antischall, Schwebung, stehende Wellen auf Seil und Geigensaite. Etwa 70 Minuten.",
  "thema": "Wellen",
  "schritte": [
   {
    "typ": "text",
    "titel": "Nimmt die Welle die Ente mit?",
    "text": "**Eine Ente schwimmt am Teich. Du wirfst einen Stein ins Wasser. Trägt die Welle sie ans Ufer?** Was glaubst du?\n\n[[Animation ententeich]]\n\n[[Klick]]\n\n| nach | 1. Wellenberg | Ente |\n| 0 s | [[+]] 0 m | [[+]] 4 m |\n| 2 s | [[+]] 4 m | [[+]] 4 m |\n| 3,6 s | [[+]] 8 m | [[+]] 4 m |\n\n[[Klick]]\n\nNein. Die Ente geht nur **auf und ab**. Genauso bei der La-Ola im Stadion: Die Welle läuft herum, die Leute bleiben auf ihren Plätzen.\n\n[[Klick]]\n\n> **Welle:** eine Schwingung, die sich im Raum ausbreitet. Sie transportiert **Energie, aber keine Materie**.\n\n[[Klick]]\n\n**Wie viel Energie?** Hohe und schnelle Wellen tragen mehr.\n\n| Welle | Energie |\n| doppelte Amplitude | [[+]] 2² = 4-mal so viel |\n| doppelte Frequenz | [[+]] 2² = 4-mal so viel |"
   },
   {
    "typ": "text",
    "titel": "Quer oder längs?",
    "text": "**Oben ein Seil, unten eine Spiralfeder. Was ist gleich, was ist verschieden?**\n\n[[Animation querlaengs]]\n\n[[Klick]]\n\n| | quer | längs |\n| Name | [[+]] Transversal­welle | [[+]] Longitu­dinal­welle |\n| Man sieht | [[+]] Berge und Täler | [[+]] dichte und dünne Stellen |\n| Beispiele | [[+]] Seil, Wasser, Licht | [[+]] Schall, Feder |\n\n[[Klick]]\n\n> **Wellenarten:**\n> | Art | Die Teilchen schwingen … |\n> | **Transversal­welle** (Querwelle) | quer zur Laufrichtung |\n> | **Longitu­dinal­welle** (Längswelle) | in Laufrichtung vor und zurück |\n\n[[Klick]]\n\n**Mini-Experiment:** Ein langes Seil auf den Boden legen, ein Ende festhalten lassen und einmal seitlich schlagen. Ein Berg läuft los, das Seil bleibt."
   },
   {
    "typ": "text",
    "titel": "Schneller schütteln",
    "text": "**Mia schüttelt das Seil doppelt so schnell. Läuft die Welle dann auch doppelt so schnell?** Was glaubst du?\n\n[[Animation seilwelle]]\n\n[[Klick]]\n\n| Frequenz f | Wellen­länge λ | Tempo c |\n| 1 Hz | [[+]] 4 m | [[+]] 4 m/s |\n| 2 Hz | [[+]] 2 m | [[+]] 4 m/s |\n| 4 Hz | [[+]] 1 m | [[+]] 4 m/s |\n\n[[Klick]]\n\nNein. Das Tempo bleibt gleich, aber die Berge rücken **zusammen**. Der griechische Buchstabe λ heißt „Lambda“.\n\n[[Klick]]\n\n**Zahlenbeispiel** mit 2 Hz: In einer Schwingungsdauer rückt die Welle genau eine Wellenlänge weiter.\n\n~ T = 0,5 s\n~ λ = 2 m\n~ c = [[Weg | Zeit]] [[+]] = [[λ | T]] [[+]] = [[2 m | 0,5 s]] [[+]] = 4 m/s"
   },
   {
    "typ": "text",
    "titel": "Die Wellengleichung",
    "text": "**Statt T kennt man oft die Frequenz. Wie heißt die Formel dann?**\n\n[[Klick]]\n\n~ c = [[λ | T]] [[+]] = λ · ⟦[[1 | T]]⟧ [[+]] = λ · ⟦f⟧\n\n[[Klick]]\n\n> **Wellengleichung:**\n> [[Skizze ph-welle]]\n> ~ c = λ · f\n> | Zeichen | Bedeutung | Einheit |\n> | λ | Wellen­länge: Abstand von Berg zu Berg | [λ] = 1 m |\n> | f | Frequenz | [f] = 1/s = 1 Hz |\n> | c | Ausbrei­tungs­geschwin­digkeit | [c] = 1 m/s |\n> Auf einem Seil und beim Schall hängt c nur vom **Medium** ab, nicht von der Frequenz.\n> **In Worten:** Doppelte Frequenz: halbe Wellenlänge (im selben Medium).\n\n[[Klick]]\n\n| Welle | c |\n| Schall in Luft | [[+]] 340 m/s |\n| Schall in Wasser | [[+]] 1400 m/s |\n| Licht und Funk | [[+]] 300 000 000 m/s |\n| Schiffswelle, 10 m lang | [[+]] 4 m/s |\n| Tsunami, über 100 km lang | [[+]] 200 m/s |\n\nAuf Wasser laufen lange Wellen schneller als kurze.\n\n[[Klick]]\n\n**Rechenbeispiel:** Dein WLAN funkt mit 2,4 GHz. Wie lang sind seine Wellen?\n\n~ c = 3 · 10⁸ m/s\n~ f = 2,4 · 10⁹ Hz\n~ λ = [[c | f]] [[+]] = [[3 · 10⁸ | 2,4 · 10⁹]] [[+]] = 0,125 m\n\nDas sind 12,5 cm, etwa so lang wie dein Handy."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Wellen ablesen",
    "aufgaben": [
     "wl-arten",
     "ph1-wl-seile-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Lärm mit Lärm auslöschen",
    "text": "**Im Zug brummt es. Ein guter Kopfhörer macht zusätzlichen Schall, und es wird leiser. Wie geht das?** Schalte um.\n\n[[Animation antischall]]\n\n[[Klick]]\n\nTreffen sich zwei Wellen, **addieren** sich ihre Auslenkungen. Das heißt **Interferenz**.\n\n| | Lärm | Gegenwelle | am Ohr |\n| Berg auf Tal | +1 | −1 | [[+]] 0 |\n| Berg auf Berg | +1 | +1 | [[+]] +2 |\n\n[[Klick]]\n\nBei tiefen, gleichmäßigen Geräuschen (Motor, Flugzeug) klappt das gut. Stimmen ändern sich zu schnell."
   },
   {
    "typ": "text",
    "titel": "Zwei Arten von Interferenz",
    "text": "**Wie weit musst du die zweite Welle verschieben, damit es still wird?** Probiere es mit dem Regler.\n\n[[Animation wellenschieben]]\n\n[[Klick]]\n\n| Welle 2 ist verschoben um | Es trifft |\n| 0 | [[+]] Berg auf Berg |\n| [[λ | 2]] | [[+]] Berg auf Tal |\n| λ | [[+]] Berg auf Berg |\n\nDiese Verschiebung heißt **Gangunterschied**.\n\n[[Klick]]\n\n**Und wenn die Wellen verschieden hoch sind?** Stell die Amplitude von Welle 2 um.\n\n| Welle 1 | Welle 2 | Berg auf Berg | Berg auf Tal |\n| 2 cm | 2 cm | [[+]] 4 cm | [[+]] 0 |\n| 2 cm | 3 cm | [[+]] 5 cm | [[+]] 1 cm |\n\n[[Klick]]\n\n> **Interferenz:** Wellen mit gleicher Wellenlänge überlagern sich.\n> [[Skizze ph-interferenz]]\n> | | Gang­unterschied | Amplitude |\n> | **konstruk­tiv** | 0, λ, 2λ, … | r₁ + r₂ |\n> | **destruk­tiv** | [[λ | 2]], [[3λ | 2]], … | r₁ − r₂ |\n> r₁ ist die größere der beiden Amplituden. Ganz **ausgelöscht** wird nur, wenn beide Wellen gleich hoch sind."
   },
   {
    "typ": "text",
    "titel": "Zwei Saiten, fast gleich gestimmt",
    "text": "**Mia stimmt die Gitarre. Eine Saite klingt mit 440 Hz, die andere mit 444 Hz. Was hört sie, wenn beide gleichzeitig klingen?** Was glaubst du?\n\n[[Animation schwebung]]\n\n[[Klick]]\n\n| Saite 1 | Saite 2 | laut und leise |\n| 440 Hz | 444 Hz | [[+]] 4-mal pro Sekunde |\n| 440 Hz | 442 Hz | [[+]] 2-mal pro Sekunde |\n| 440 Hz | 441 Hz | [[+]] 1-mal pro Sekunde |\n| 440 Hz | 440 Hz | [[+]] immer gleich laut |\n\n[[Klick]]\n\nJede Saite allein klingt gleichmäßig. Zusammen verschieben sich die Wellen ständig gegeneinander: Berg auf Berg ist **laut**, Berg auf Tal ist **leise**. Beim Stimmen dreht man so lange, bis das aufhört.\n\n[[Klick]]\n\n> **Schwebung:** Zwei Töne mit fast gleicher Frequenz werden zusammen abwechselnd laut und leise.\n> ~ f_S = f₂ − f₁\n> f_S ist die Zahl der Schwebungen pro Sekunde, f₂ die höhere Frequenz.\n> **In Worten:** 3 Hz Unterschied: 3-mal pro Sekunde laut und leise."
   },
   {
    "typ": "text",
    "titel": "Wann bleibt die Welle stehen?",
    "text": "**Ein Seil ist rechts fest. Links bewegt ein Motor das andere Ende ein kleines Stück auf und ab. Bei welchen Frequenzen schwingt das Seil stark?** Was glaubst du?\n\n[[Animation seilerreger]]\n\n[[Klick]]\n\n| Frequenz | Bäuche | Wellen­länge |\n| 1 Hz | [[+]] 1 | [[+]] 4 m |\n| 2 Hz | [[+]] 2 | [[+]] 2 m |\n| 3 Hz | [[+]] 3 | [[+]] [[4 | 3]] m |\n| 4 Hz | [[+]] 4 | [[+]] 1 m |\n| 2,5 Hz | [[+]] keine | [[+]] passt nicht |\n\n[[Klick]]\n\nDie Welle läuft zum festen Ende, wird dort **reflektiert** und überlagert sich mit den Wellen, die nachkommen. Passt die Frequenz, verstärken sie einander und das Seil schaukelt sich auf: **Resonanz**.\n\n[[Klick]]\n\n> **Stehende Welle:** Hinlaufende und reflektierte Welle überlagern sich. Das Muster läuft nicht weiter.\n> [[Skizze ph-mb-stehend]]\n> **Knoten** bleiben in Ruhe, **Bäuche** schwingen am stärksten.\n> Von Knoten zu Knoten ist es eine **halbe** Wellenlänge.\n> Stark wird sie nur, wenn halbe Wellenlängen genau auf das Seil passen."
   },
   {
    "typ": "text",
    "titel": "Ein Drittel der Wellenlänge, dreifache Frequenz",
    "text": "**3 Bäuche statt 1 Bauch: Die Wellenlänge ist nur mehr ein Drittel. Warum ist die Frequenz dann genau dreimal so groß?**\n\n[[Bild ph-drittel]]\n\nAuf demselben Seil ist jede Welle gleich schnell, hier 4 m/s. In 1 s laufen also immer 4 m Welle vorbei. Wie viele Wellen sind das?\n\n| Wellen­länge | Wellen in 1 s | Frequenz |\n| 4 m | [[+]] 1 | [[+]] 1 Hz |\n| 2 m | [[+]] 2 | [[+]] 2 Hz |\n| [[4 | 3]] m | [[+]] 3 | [[+]] 3 Hz |\n\n[[Klick]]\n\nEin Drittel so lang, also passen dreimal so viele hinein. Mit der Wellengleichung für die dritte Welle:\n\n~ λ₃ = [[λ₁ | 3]]\n~ f₃ = [[c | λ₃]] [[+]] = 3 · [[c | λ₁]] [[+]] = 3 · f₁\n\n[[Klick]]\n\n> **Gleiches Seil, gleiches c:** Halbe Wellenlänge: doppelte Frequenz. Ein Drittel der Wellenlänge: dreifache Frequenz."
   },
   {
    "typ": "text",
    "titel": "Die Geigensaite",
    "text": "**Eine Geige hat nur vier Saiten. Wie spielt man darauf Dutzende Töne?** Streiche die Saite an und hör zu.\n\n[[Animation geigensaite]]\n\n[[Klick]]\n\nBeide Enden sind fest, dort sind immer Knoten. Der Bogen regt alle Schwingungen an, die auf die Saite passen.\n\n| Bäuche | Wellen­länge | Frequenz | Intervall |\n| 1 | [[+]] 2 · L | [[+]] f₁ | [[+]] Grundton |\n| 2 | [[+]] L | [[+]] 2 · f₁ | [[+]] Oktave |\n| 3 | [[+]] [[2 · L | 3]] | [[+]] 3 · f₁ | [[+]] Oktave + Quinte |\n| 4 | [[+]] [[L | 2]] | [[+]] 4 · f₁ | [[+]] 2 Oktaven |\n| 5 | [[+]] [[2 · L | 5]] | [[+]] 5 · f₁ | [[+]] 2 Oktaven + Terz |\n\n[[Klick]]\n\nJede **Oktave** verdoppelt die Frequenz. Eine Quinte ist das 1,5-Fache, eine große Terz das 1,25-Fache."
   },
   {
    "typ": "text",
    "titel": "So wird der Ton höher",
    "text": "**Die Saite ist 33 cm lang. Welchen Ton spielt sie mit einem Bauch?**\n\n[[Bild ph-saiten]]\n\n~ L = 0,33 m\n~ λ₁ = 2 · L [[+]] = 0,66 m\n~ c = 290 m/s\n~ f₁ = [[c | λ₁]] [[+]] = [[290 | 0,66]] [[+]] ≈ 440 Hz\n\nDas ist der Kammerton a, nach dem sich das ganze Orchester stimmt.\n\n[[Klick]]\n\n> **Saite, an beiden Enden fest:**\n> ~ f₁ = [[c | 2 · L]]\n> f₁ ist der **Grundton**. Die **Obertöne** haben die doppelte, dreifache, vierfache Frequenz und so weiter.\n> **In Worten:** Halbe Länge: doppelte Frequenz. Doppelte Geschwindigkeit der Welle: auch doppelte Frequenz.\n\n[[Klick]]\n\nEin Ton wird höher, wenn λ kleiner oder c größer wird. Was ändert sich hier?\n\n| | c | λ₁ = 2 · L | f₁ |\n| Finger auf die Saite | [[+]] gleich | [[+]] kleiner | [[+]] höher |\n| Saite stärker spannen | [[+]] größer | [[+]] gleich | [[+]] höher |\n| dünnere Saite | [[+]] größer | [[+]] gleich | [[+]] höher |\n\n[[Klick]]\n\nDasselbe passiert mit der Luft in Flöten und Orgelpfeifen und mit den Mikrowellen im Herd. Der Drehteller sorgt dafür, dass nichts dauernd in einem kalten Knoten steht."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Stehende Wellen",
    "aufgaben": [
     "ph1-wl-seil-tab",
     "ph1-wl-knoten-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Welle | Schwingung, die sich ausbreitet: Energie ja, Materie nein |\n> | transversal | Teilchen schwingen quer (Seil, Licht) |\n> | longitu­dinal | Teilchen schwingen längs (Schall, Feder) |\n> | Wellen­gleichung | c = λ · f; auf dem Seil und beim Schall hängt c nur vom Medium ab |\n> | Interfe­renz | Auslen­kungen addieren sich: Berg auf Berg verstärkt, Berg auf Tal löscht aus |\n> | stehende Welle | hinlaufende und reflektierte Welle überlagert; Knoten in Ruhe, von Knoten zu Knoten λ/2 |\n> | Saite | Grundton f₁ = [[c | 2 · L]]; Obertöne 2 · f₁, 3 · f₁, … |\n\n**Rückblick:** Die Ente am Teich: Was hast du am Anfang vermutet? Erkläre in einem Satz, was eine Welle transportiert und was nicht.\n\n**Weiter:** Wie laut ist laut, und warum klingt die Hupe eines vorbeifahrenden Zugs plötzlich tiefer? [[Lernpfad: Schall und Doppler-Effekt]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-wl-st-luecke",
     "ph1-wl-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph1-schall",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Schall und Doppler-Effekt",
  "beschr": "Musik aus der Flasche, Tonhöhe und Lautstärke, Ton, Klang und Geräusch, Dezibel mit hundert Fröschen, Doppler-Effekt beim hupenden Zug und bei den Sternen. Etwa 60 Minuten.",
  "thema": "Wellen",
  "schritte": [
   {
    "typ": "text",
    "titel": "Musik aus der Flasche",
    "text": "**Zwei gleiche Glasflaschen, eine fast voll mit Wasser, eine fast leer. Du bläst über die Öffnung, bis es tutet. Welche klingt tiefer?** Probiere es aus.\n\n[[Klick]]\n\n[[Bild ph-flaschen]]\n\n| | fast voll | fast leer |\n| Luftsäule | [[+]] kurz | [[+]] lang |\n| schwingt | [[+]] schnell | [[+]] langsam |\n| Ton | [[+]] hoch | [[+]] tief |\n\n[[Klick]]\n\nBeim Blasen schwingt die **Luft** in der Flasche, nicht das Glas. Lange Luftsäulen schwingen langsam, so wie lange Pendel.\n\n[[Klick]]\n\n**Mini-Experiment:** Ein Lineal über die Tischkante halten und anschnipsen. Kürzer herausstehen lassen: schneller, höher."
   },
   {
    "typ": "text",
    "titel": "Wie kommt der Ton zum Ohr?",
    "text": "**Was passiert zwischen Lautsprecher und Ohr?** Vergleiche die drei Töne.\n\n[[Animation lautsprecher]]\n\n[[Klick]]\n\nDer Lautsprecher drückt die Luft im Takt zusammen. Dichte und dünne Stellen laufen zum Ohr: **Schall ist eine Longitudinalwelle.**\n\n[[Klick]]\n\n| Was wir hören | Was dahintersteckt |\n| Tonhöhe | [[+]] Frequenz |\n| Lautstärke | [[+]] Amplitude |\n\n[[Klick]]\n\n**Zahlenbeispiel:** Beim tiefen Ton dauert eine Schwingung 4 ms.\n\n~ T = 4 ms [[+]] = 0,004 s\n~ f = [[1 | T]] [[+]] = [[1 | 0,004]] [[+]] = 250 Hz\n\n[[Klick]]\n\n> **Schall** braucht ein **Medium**: In Luft läuft er mit 340 m/s, in Wasser mit 1400 m/s, in Stahl mit 5000 m/s. Im Vakuum gibt es keinen Schall.\n> Menschen hören etwa **20 Hz bis 20 000 Hz**, im Alter weniger."
   },
   {
    "typ": "text",
    "titel": "Ton, Klang, Geräusch",
    "text": "**Am Telefon erkennst du eine Freundin schon am „Hallo“, auch wenn jemand anderer gleich hoch spricht. Woran?**\n\n[[Klick]]\n\n[[Bild ph-tonklang]]\n\n| | Kurve | Beispiel |\n| Ton | [[+]] eine Sinuskurve | [[+]] Stimmgabel |\n| Klang | [[+]] Muster, das sich wiederholt | [[+]] Gitarre, Stimme |\n| Geräusch | [[+]] kein festes Muster | [[+]] Rauschen, Rascheln |\n\n[[Klick]]\n\n> **Klang** ist Grundton plus **Obertöne** (2-, 3-, 4-fache Frequenz …). Welche Obertöne wie stark mitklingen, macht die **Klangfarbe**.\n\nDaran erkennst du die Stimme."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Töne",
    "aufgaben": [
     "ph1-sc-flasche-mc",
     "ph1-sc-schirm-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Wie laut sind 100 Frösche?",
    "text": "**Am Teich quakt ein Frosch, dann zwei, dann zehn, dann hundert. Ist es dann hundertmal so laut?** Was glaubst du?\n\n[[Animation froschteich]]\n\n[[Klick]]\n\n| Frösche | Intensität | Pegel |\n| 1 | 1-fach | [[+]] 50 dB |\n| 2 | 2-fach | [[+]] 53 dB |\n| 10 | 10-fach | [[+]] 60 dB |\n| 20 | 20-fach | [[+]] 63 dB |\n| 100 | 100-fach | [[+]] 70 dB |\n\n[[Klick]]\n\nZehnmal so viele Frösche empfindet das Ohr nur als **einen Schritt lauter**. Darum misst man die Lautstärke in **Dezibel**.\n\n[[Klick]]\n\n> **Schallpegel:**\n> | Intensität | Pegel |\n> | mal 2 | + 3 dB |\n> | mal 10 | + 10 dB |\n> | mal 100 | + 20 dB |\n> ~ L = 10 · lg([[I | I₀]]) dB\n> I ist die Schallintensität (Leistung pro Quadratmeter), I₀ = 10⁻¹² W/m² die Hörschwelle.\n\n[[Klick]]\n\n**Nachgerechnet** für einen Frosch mit 10⁻⁷ W/m²:\n\n~ L = 10 · lg([[10⁻⁷ | 10⁻¹²]]) [[+]] = 10 · lg(10⁵) [[+]] = 10 · 5 [[+]] = 50 dB"
   },
   {
    "typ": "text",
    "titel": "Ab wann wird es gefährlich?",
    "text": "**Kopfhörer am Anschlag: schlimm oder egal?**\n\n[[Klick]]\n\n[[Bild ph-dezibel]]\n\nAb **85 dB** schadet dauernder Lärm dem Gehör. Zerstörte Hörzellen wachsen nicht nach.\n\n| Pegel | höchstens pro Tag |\n| 85 dB | [[+]] 8 Stunden |\n| 88 dB | [[+]] 4 Stunden |\n| 91 dB | [[+]] 2 Stunden |\n| 100 dB | [[+]] 15 Minuten |\n\n3 dB mehr heißt doppelte Intensität, also halbe Zeit.\n\n[[Klick]]\n\n**Hörfläche:** Am empfindlichsten ist das Ohr bei **2000 bis 5000 Hz** (Sprache, Babygeschrei). Sehr tiefe Töne brauchen viel mehr Pegel, um gleich laut zu wirken. Darum piepsen Rauchmelder bei rund 3000 Hz."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Lautstärke",
    "aufgaben": [
     "ph1-pk-sc-db-tab",
     "ph1-sc-klang-zuord"
    ]
   },
   {
    "typ": "text",
    "titel": "Der hupende Zug",
    "text": "**Ein Schnellzug rast hupend durch den Bahnhof: Tüüüü-tööööö. Genau beim Vorbeifahren kippt der Ton nach unten. Hat der Zug zwei Hupen?** Was glaubst du?\n\n[[Animation zughupe]]\n\n[[Klick]]\n\n| | Wellenberge | Tom hört |\n| Zug steht | überall gleich weit | [[+]] 400 Hz |\n| Zug kommt | [[+]] dicht | [[+]] 453 Hz |\n| Zug fährt weg | [[+]] weit auseinander | [[+]] 358 Hz |\n\n[[Klick]]\n\nNein. Die Hupe macht immer denselben Ton. Aber jeder neue Wellenberg startet ein Stück weiter vorne: **Vorne liegen sie dichter, hinten weiter auseinander.**\n\n[[Klick]]\n\n> **Doppler-Effekt:**\n> [[Skizze ph-mb-doppler]]\n> Quelle kommt näher: **höherer** Ton. Quelle entfernt sich: **tieferer** Ton."
   },
   {
    "typ": "text",
    "titel": "Den Doppler-Effekt berechnen",
    "text": "**Um wie viel höher ist der Ton?** Schau eine Sekunde lang zu, während der Zug mit 40 m/s auf Tom zufährt.\n\n[[Klick]]\n\n| In 1 Sekunde | |\n| Wellenberge aus der Hupe | [[+]] 400 |\n| Der Schall kommt weit | [[+]] 340 m |\n| Der Zug kommt weit | [[+]] 40 m |\n\n[[Klick]]\n\nDie 400 Berge haben also nur 340 m − 40 m = 300 m Platz.\n\n~ λ = [[300 m | 400]] [[+]] = 0,75 m\n~ f = [[c | λ]] [[+]] = [[340 | 0,75]] [[+]] ≈ 453 Hz\n\n[[Klick]]\n\n> | Die Quelle … | Tom hört |\n> | kommt näher | f = f₀ · [[c | c − v]] |\n> | entfernt sich | f = f₀ · [[c | c + v]] |\n> f₀ ist die Frequenz der Hupe, c die Schallgeschwindigkeit, v die Geschwindigkeit der Quelle.\n> **In Worten:** Kommt die Quelle näher, klingt der Ton höher. Entfernt sie sich, klingt er tiefer.\n\n[[Klick]]\n\n**Und beim Wegfahren?**\n\n~ f₀ = 400 Hz\n~ c = 340 m/s\n~ v = 40 m/s\n~ f = 400 · [[340 | 340 + 40]] [[+]] = 400 · [[340 | 380]] [[+]] ≈ 358 Hz\n\n[[Klick]]\n\n**Schallmauer:** Fliegt ein Jet schneller als der Schall, türmen sich alle Wellenberge zu einem Kegel auf. Streift er dich, hörst du den **Überschallknall**. In der Animation: „Düsenjet“."
   },
   {
    "typ": "text",
    "titel": "Doppler bei den Sternen",
    "text": "**Auch Licht ist eine Welle. Was passiert mit dem Licht eines Sterns, der sich bewegt?**\n\n[[Klick]]\n\n[[Bild ph-dopplerlicht]]\n\n| Der Stern … | Wellen | Linien rücken |\n| kommt näher | [[+]] kürzer | [[+]] zum Blauen |\n| fährt weg | [[+]] länger | [[+]] zum Roten (**Rot­verschie­bung**) |\n\n[[Klick]]\n\n**So findet man fremde Planeten:** Ein großer Planet zieht an seinem Stern. Der Stern „eiert“, und seine Linien wandern im Takt hin und her. So entdeckte man 1995 den ersten Planeten bei einem sonnenähnlichen Stern (Nobelpreis 2019).\n\n[[Klick]]\n\n**Das Universum dehnt sich aus:** Bei fernen Galaxien rücken die Linien fast immer zum Roten, und zwar umso mehr, je weiter sie weg sind (Hubble 1929).\n\n[[Klick]]\n\n| Doppler im Alltag | Was wird gemessen? |\n| Radarpistole | [[+]] Tempo von Autos |\n| Ultraschall beim Arzt | [[+]] Tempo des Blutes |\n| Wetterradar | [[+]] Bewegung des Regens |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 3: Doppler-Effekt",
    "aufgaben": [
     "ph1-sc-motorrad-tab",
     "ph1-sc-doppler-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Schall | Längswelle, in Luft 340 m/s, im Vakuum keiner |\n> | Tonhöhe | Frequenz |\n> | Lautstärke | Amplitude |\n> | Ton, Klang, Geräusch | Sinuskurve; Grundton mit Obertönen; kein festes Muster |\n> | Schallpegel | mal 10: + 10 dB; mal 2: + 3 dB; ab 85 dB Gehörschutz |\n> | Doppler-Effekt | nähern: höher, f₀ · [[c | c − v]]; entfernen: tiefer, f₀ · [[c | c + v]] |\n> | Rot­verschie­bung | Galaxien entfernen sich, das Universum dehnt sich aus |\n\n**Rückblick:** 100 Frösche: Was hast du geschätzt? Um wie viel dB wird es lauter, wenn sich die Zahl der Frösche verdoppelt?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-sc-exoplanet-mc",
     "ph1-sc-st-luecke",
     "ph1-sc-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph1-strom",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Strom, Spannung, Widerstand",
  "beschr": "Wird Strom verbraucht? Wassermodell, Elektronen im Draht, Ohmsches Gesetz und Kennlinien, Messgeräte, Widerstand eines Drahts. Etwa 55 Minuten.",
  "thema": "Elektrizität",
  "schritte": [
   {
    "typ": "text",
    "titel": "Wird der Strom verbraucht?",
    "text": "**Eine Lampe hängt an einer Batterie, mit zwei Drähten: einer hin, einer zurück. Fließt im Rückleiter weniger Strom?** Was glaubst du?\n\n[[Animation stromkreis]]\n\n[[Klick]]\n\n| | hin | zurück |\n| Strom­stärke | 0,5 A | [[+]] 0,5 A |\n| Elektronen | alle | [[+]] alle |\n| Energie | viel | [[+]] wenig |\n\n[[Klick]]\n\nNein, es fließt genauso viel zurück. Die Lampe verbraucht keinen Strom. Sie gibt **Energie** als Licht und Wärme ab.\n\n[[Klick]]\n\n> **Stromkreis:** Strom ist fließende Ladung. Sie fließt nur, wenn der Kreis **geschlossen** ist, und sie geht nicht verloren.\n\n[[Klick]]\n\n**Mini-Experiment:** Eine Batterie, ein Lämpchen, **ein einziger** Draht. Bring das Lämpchen zum Leuchten."
   },
   {
    "typ": "text",
    "titel": "Dasselbe mit Wasser",
    "text": "**Strom sieht man nicht, Wasser schon. Welche Teile gehören zusammen?**\n\n[[Klick]]\n\n[[Bild ph-wassermodell]]\n\n| Wasser­kreislauf | Stromkreis |\n| Pumpe | [[+]] Batterie |\n| Druck­unterschied | [[+]] Spannung U in Volt |\n| Liter pro Sekunde | [[+]] Strom­stärke I in Ampere |\n| Engstelle | [[+]] Widerstand R in Ohm |\n| Wasserrad | [[+]] Lampe |\n\n[[Klick]]\n\nMehr Druck: mehr Wasser pro Sekunde. Engeres Rohr: weniger. Genauso ist es beim Strom."
   },
   {
    "typ": "text",
    "titel": "Was fließt da eigentlich?",
    "text": "**Wir schauen in einen Kupferdraht hinein.** Vergleiche: ohne Spannung, mit Spannung.\n\n[[Animation elektronengas]]\n\n[[Klick]]\n\n| Teilchen | Was tun sie? |\n| Atomrümpfe (+) | [[+]] bleiben an ihrem Platz, zappeln |\n| freie Elektronen (−) | [[+]] wandern langsam zum Pluspol |\n\n[[Klick]]\n\nLangsam heißt: weniger als 1 mm pro Sekunde. Die Lampe leuchtet trotzdem sofort, weil **alle** Elektronen im Kreis gleichzeitig losgehen, wie bei einer Fahrradkette.\n\n[[Klick]]\n\n**Zahlenbeispiel:** In 10 s fließt durch die Lampe eine Ladung von 5 Coulomb.\n\n~ Q = 5 C\n~ t = 10 s\n~ I = [[Q | t]] [[+]] = [[5 C | 10 s]] [[+]] = 0,5 A\n\n[[Klick]]\n\n> **Stromstärke:**\n> ~ I = [[Q | t]]\n> | Zeichen | Bedeutung | Einheit |\n> | I | Strom­stärke | [I] = 1 C/s = 1 A (Ampere) |\n> | Q | Ladung | [Q] = 1 C (Coulomb) |\n> | t | Zeit | [t] = 1 s |\n> Bei 1 A fließen in jeder Sekunde rund 6 · 10¹⁸ Elektronen vorbei.\n> **In Worten:** Doppelte Ladung in derselben Zeit: doppelte Stromstärke.\n\n[[Klick]]\n\n| | Richtung |\n| Elektronen | [[+]] von Minus nach Plus |\n| technische Stromrichtung | [[+]] von Plus nach Minus (früher so festgelegt) |\n| Gleichstrom (Batterie) | [[+]] immer gleich |\n| Wechsel­strom (Steckdose, 230 V) | [[+]] schwingt hin und her, 50-mal pro Sekunde |"
   },
   {
    "typ": "text",
    "titel": "Spannung aufdrehen",
    "text": "**Wir drehen die Spannung langsam auf. Doppelte Spannung, doppelter Strom?** Was glaubst du?\n\n[[Animation kennlinie]]\n\n[[Klick]]\n\n| U | I bei 10 Ω | I bei 20 Ω |\n| 0 V | [[+]] 0 A | [[+]] 0 A |\n| 4 V | [[+]] 0,4 A | [[+]] 0,2 A |\n| 8 V | [[+]] 0,8 A | [[+]] 0,4 A |\n| 12 V | [[+]] 1,2 A | [[+]] 0,6 A |\n\n[[Klick]]\n\n**Zahlenbeispiel:** Dividiere Spannung durch Stromstärke, einmal bei 4 V und einmal bei 12 V.\n\n~ [[U | I]] = [[4 V | 0,4 A]] [[+]] = 10 Ω\n~ [[U | I]] = [[12 V | 1,2 A]] [[+]] = 10 Ω\n\nEs kommt immer dasselbe heraus: der **Widerstand**.\n\n[[Klick]]\n\n> **Ohmsches Gesetz:**\n> ~ R = [[U | I]]\n> ~ U = R · I\n> | Zeichen | Bedeutung | Einheit |\n> | R | Widerstand | [R] = 1 V/A = 1 Ω (Ohm) |\n> | U | Spannung | [U] = 1 V (Volt) |\n> | I | Strom­stärke | [I] = 1 A |\n> Es gilt für viele Leiter, solange sich die Temperatur nicht ändert.\n> **In Worten:** Doppelte Spannung: doppelter Strom. Doppelter Widerstand: halber Strom."
   },
   {
    "typ": "text",
    "titel": "Kennlinien",
    "text": "**Drei Bauteile, drei Linien. Welches hat den größten Widerstand?**\n\n[[Klick]]\n\n[[Bild ph-kennlinien]]\n\n| Bauteil | Kennlinie |\n| 10 Ω | [[+]] Gerade, steil |\n| 20 Ω | [[+]] Gerade, flach |\n| Glühlampe | [[+]] Kurve, die abbiegt |\n\n[[Klick]]\n\nFlacher heißt: weniger Strom bei gleicher Spannung, also **mehr Widerstand**.\n\n[[Klick]]\n\n> | Leiter | Kennlinie | Beispiel |\n> | **ohmsch** | Gerade durch den Ursprung | Metalldraht bei gleicher Temperatur |\n> | **nicht ohmsch** | gekrümmt | Glühlampe, Diode |\n\n[[Klick]]\n\n**Warum biegt die Kurve der Glühlampe ab?** Ihr Draht wird heiß. Dann zappeln die Atomrümpfe stärker, und die Elektronen stoßen öfter an. In der Animation davor: „Draht glüht“."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Ohmsches Gesetz",
    "aufgaben": [
     "ph1-el-kenn-tab",
     "st-ohm"
    ]
   },
   {
    "typ": "text",
    "titel": "Strom und Spannung messen",
    "text": "**Wo steckt man die Messgeräte an?**\n\n[[Klick]]\n\n[[Bild ph-messen]]\n\n| | Amperemeter | Voltmeter |\n| misst | [[+]] Strom­stärke | [[+]] Spannung |\n| kommt | [[+]] **in Reihe** | [[+]] **parallel** |\n| Warum? | [[+]] Der Strom muss durch das Gerät. | [[+]] Es vergleicht zwei Punkte. |\n\n[[Klick]]\n\n**Vorsicht:** Ein Amperemeter hat fast keinen Widerstand. Parallel zur Lampe angesteckt, ist es ein Kurzschluss."
   },
   {
    "typ": "text",
    "titel": "Der Widerstand eines Drahts",
    "text": "**Der Heizdraht im Toaster glüht, das Kabel zur Steckdose bleibt kühl. Durch beide fließt derselbe Strom. Warum?**\n\n[[Klick]]\n\n[[Bild ph-draehte]]\n\n| Draht | Widerstand |\n| Draht 1 | R |\n| doppelt so lang | [[+]] 2 · R |\n| doppelter Querschnitt | [[+]] [[R | 2]] |\n\n[[Klick]]\n\nLanger Draht: mehr Stöße. Dicker Draht: mehr Platz für die Elektronen.\n\n[[Klick]]\n\n> **Widerstand eines Drahts:**\n> ~ R = ρ · [[l | A]]\n> | Zeichen | Bedeutung | Einheit |\n> | R | Widerstand | [R] = 1 Ω |\n> | l | Länge | [l] = 1 m |\n> | A | Querschnitt | [A] = 1 mm² |\n> | ρ („rho“) | spezifischer Widerstand, hängt vom Material ab | [ρ] = 1 Ω · mm²/m |\n> **In Worten:** Doppelte Länge: doppelter Widerstand. Doppelter Querschnitt: halber Widerstand.\n\n[[Klick]]\n\n| Material | ρ in Ω · mm²/m |\n| Kupfer | [[+]] 0,017 |\n| Aluminium | [[+]] 0,027 |\n| Eisen | [[+]] 0,10 |\n| Konstantan | [[+]] 0,50 |\n\nDer Heizdraht im Toaster ist **dünn** und aus einem schlechten Leiter, das Kabel ist **dick** und aus Kupfer. Darum wird nur der Heizdraht heiß.\n\n[[Klick]]\n\n**Rechenbeispiel:** 2 m Konstantandraht mit 0,2 mm² Querschnitt.\n\n~ l = 2 m\n~ A = 0,2 mm²\n~ ρ = 0,5 Ω · mm²/m\n~ R = ρ · [[l | A]] [[+]] = 0,5 · [[2 | 0,2]] [[+]] = 5 Ω"
   },
   {
    "typ": "text",
    "titel": "Warum brennt die Lampe beim Einschalten durch?",
    "text": "**Glühlampen brennen fast immer genau beim Einschalten durch. Warum nicht, während sie leuchten?** Was glaubst du?\n\n[[Klick]]\n\n| 60-W-Lampe an 230 V | kalt | heiß |\n| Widerstand | 60 Ω | 880 Ω |\n| Strom­stärke | [[+]] [[230 | 60]] = 3,8 A | [[+]] [[230 | 880]] = 0,26 A |\n\n[[Klick]]\n\nIm ersten Moment ist der Draht noch kalt. Dann fließt rund **15-mal** so viel Strom wie später. Das hält ein alter Draht oft nicht aus.\n\n[[Klick]]\n\n**Konstantan** heißt so, weil sein Widerstand fast nicht von der Temperatur abhängt. Es ist gut für Messwiderstände."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Drähte",
    "aufgaben": [
     "ph1-el-draehte-tab",
     "ph1-el-einschalten-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Stromkreis | geschlossen; Ladung bleibt gleich, Energie wird umgewandelt |\n> | Strom­stärke | I = [[Q | t]] in Ampere |\n> | Spannung | Antrieb, wie der Druck­unterschied beim Wasser, in Volt |\n> | Ohmsches Gesetz | R = [[U | I]] in Ohm; Kennlinie ist eine Gerade |\n> | nicht ohmsch | Glühlampe: R steigt mit der Temperatur; Diode |\n> | Draht | R = ρ · [[l | A]] |\n> | Messen | Amperemeter in Reihe, Voltmeter parallel |\n\n**Rückblick:** Fließt im Rückleiter weniger Strom? Sag in einem Satz, was im Stromkreis gleich bleibt und was weniger wird.\n\n**Weiter:** Was passiert, wenn mehrere Lampen am selben Kreis hängen, und was kosten zwei Stunden Kekse backen? [[Lernpfad: Schaltungen und elektrische Energie]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-el-st-luecke",
     "st-messen",
     "ph1-el-st-oekostrom-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph1-schaltung",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Schaltungen und elektrische Energie",
  "beschr": "Lichterkette und Fernseher: Serien- und Parallelschaltung, Kurzschluss mit der Büroklammer, Kilowattstunden, Leistung, Wasserkocher in den USA, Akku und Sicherung. Etwa 55 Minuten.",
  "thema": "Elektrizität",
  "schritte": [
   {
    "typ": "text",
    "titel": "Eine Lampe kaputt, alle dunkel?",
    "text": "**Bei alten Lichterketten geht die ganze Kette aus, wenn ein Lämpchen kaputt ist. Zu Hause bleibt der Fernseher an, wenn die Lampe daneben durchbrennt. Was ist der Unterschied?**\n\n[[Animation lichterkette]]\n\n[[Klick]]\n\n| | Lichterkette | zu Hause |\n| Name | [[+]] Serien­schaltung | [[+]] Parallel­schaltung |\n| Wege | [[+]] ein einziger | [[+]] jede Lampe hat einen |\n| Eine kaputt | [[+]] alle aus | [[+]] die anderen leuchten |\n\n[[Klick]]\n\n**Mini-Experiment:** Zwei Lämpchen und eine Batterie, einmal hintereinander, einmal nebeneinander. Wo leuchten sie heller?"
   },
   {
    "typ": "text",
    "titel": "Serienschaltung",
    "text": "**20 Ω und 30 Ω hintereinander an 12 V. Welcher Widerstand bekommt mehr Spannung?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-reihe]]\n\nDer Strom muss durch **beide** Widerstände.\n\n~ R = 20 Ω + 30 Ω [[+]] = 50 Ω\n~ I = [[U | R]] [[+]] = [[12 V | 50 Ω]] [[+]] = 0,24 A\n~ U₁ = R₁ · I [[+]] = 20 · 0,24 [[+]] = 4,8 V\n~ U₂ = R₂ · I [[+]] = 30 · 0,24 [[+]] = 7,2 V\n\n[[Klick]]\n\nProbe: 4,8 V + 7,2 V = 12 V. Der **größere** Widerstand bekommt mehr Spannung.\n\n[[Klick]]\n\n> **Serienschaltung:** ein Weg.\n> | Größe | Regel |\n> | Strom­stärke | überall gleich |\n> | Spannung | teilt sich auf: U = U₁ + U₂ |\n> | Widerstand | R = R₁ + R₂ |\n> **In Worten:** Jeder weitere Widerstand macht den Gesamtwiderstand größer."
   },
   {
    "typ": "text",
    "titel": "Parallelschaltung",
    "text": "**Dieselben Widerstände nebeneinander. Wird der Gesamtwiderstand größer oder kleiner?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-paral]]\n\nAn **beiden** liegen die vollen 12 V.\n\n~ I₁ = [[12 V | 20 Ω]] [[+]] = 0,6 A\n~ I₂ = [[12 V | 30 Ω]] [[+]] = 0,4 A\n~ I = 0,6 A + 0,4 A [[+]] = 1 A\n~ R = [[U | I]] [[+]] = [[12 V | 1 A]] [[+]] = 12 Ω\n\n[[Klick]]\n\n12 Ω ist **kleiner** als jeder einzelne. Das ist wie im Supermarkt: Mit einer zweiten Kassa kommen mehr Leute durch.\n\n[[Klick]]\n\n> **Parallelschaltung:** mehrere Wege.\n> | Größe | Regel |\n> | Spannung | überall gleich |\n> | Strom­stärke | teilt sich auf: I = I₁ + I₂ |\n> | Widerstand | [[1 | R]] = [[1 | R₁]] + [[1 | R₂]] |\n> **In Worten:** Jeder weitere Weg macht den Gesamtwiderstand kleiner."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Schaltungen",
    "aufgaben": [
     "st-reihe",
     "ph1-el-parallel-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Tom und die Büroklammer",
    "text": "**Eine Lampe leuchtet an einer Batterie. Tom klemmt eine Büroklammer von Draht zu Draht, und die Lampe geht aus. Warum?**\n\n[[Klick]]\n\n[[Bild ph-kurz]]\n\n| | Lampe | Büroklammer |\n| Widerstand | groß | [[+]] fast null |\n| Strom | [[+]] fast keiner | [[+]] riesig |\n\n[[Klick]]\n\nDie Klammer liegt **parallel** zur Lampe. Fast der ganze Strom nimmt den bequemen Weg.\n\n[[Klick]]\n\n> **Kurzschluss:** ein Weg fast ohne Widerstand. Der Strom wird riesig, Drähte und Batterie werden heiß.\n\nZu Hause schaltet in diesem Moment die **Sicherung** ab."
   },
   {
    "typ": "text",
    "titel": "Was kosten zwei Stunden Kekse backen?",
    "text": "**Das Backrohr hat 2,3 kW, das Handy-Ladegerät 0,02 kW. Was kosten zwei Stunden?** Schätze zuerst.\n\n[[Animation stromzaehler]]\n\n[[Klick]]\n\n**Zahlenbeispiel:** das Backrohr.\n\n~ P = 2,3 kW\n~ t = 2 h\n~ E = P · t [[+]] = 2,3 kW · 2 h [[+]] = 4,6 kWh\n\nBei 30 Cent pro kWh:\n\n~ Kosten = 4,6 · 30 Cent [[+]] = 138 Cent [[+]] = 1,38 €\n\n[[Klick]]\n\n> **Elektrische Energie:**\n> ~ E = P · t\n> Im Diagramm ist sie die Fläche. Im Haushalt misst man sie in **Kilowattstunden**:\n> ~ 1 kWh = 1000 W · 3600 s = 3 600 000 J\n> **In Worten:** Doppelte Leistung oder doppelte Zeit: doppelte Energie.\n\n[[Klick]]\n\nBezahlt wird also Energie, nicht Strom. Die Elektronen fließen ja alle zurück."
   },
   {
    "typ": "text",
    "titel": "Spannung mal Strom",
    "text": "**Wie viel Strom zieht das Backrohr?**\n\n[[Klick]]\n\nJedes Coulomb, das durch 230 V getrieben wird, liefert 230 J. Das führt zur Leistung:\n\n> **Elektrische Leistung:**\n> ~ P = U · I\n> | Zeichen | Bedeutung | Einheit |\n> | P | Leistung | [P] = 1 V · A = 1 W (Watt) |\n> | U | Spannung | [U] = 1 V |\n> | I | Strom­stärke | [I] = 1 A |\n> **In Worten:** Doppelter Strom bei gleicher Spannung: doppelte Leistung.\n\n[[Klick]]\n\n~ P = 2300 W\n~ U = 230 V\n~ I = [[P | U]] [[+]] = [[2300 | 230]] [[+]] = 10 A\n~ R = [[U | I]] [[+]] = [[230 | 10]] [[+]] = 23 Ω\n\n[[Klick]]\n\n**Mit dem Widerstand** geht es auch:\n\n~ P = ⟦U⟧ · I [[+]] = ⟦R · I⟧ · I [[+]] = R · I²\n\nDoppelter Strom heißt also **vierfache** Leistung, der Draht heizt viermal so stark."
   },
   {
    "typ": "text",
    "titel": "Mit dem Wasserkocher in die USA",
    "text": "**Dein Wasserkocher hat zu Hause 2300 W. In den USA liefert die Steckdose nur halb so viel Spannung. Kocht das Wasser dann halb so schnell?** Was glaubst du?\n\n[[Klick]]\n\n| | Österreich | USA |\n| Spannung | 230 V | 115 V |\n| Heizdraht | 23 Ω | [[+]] 23 Ω |\n| Strom­stärke | 10 A | [[+]] [[115 | 23]] = 5 A |\n| Leistung | 2300 W | [[+]] 115 · 5 = 575 W |\n\n[[Klick]]\n\nHalbe Spannung, halber Strom: Das ist nur **ein Viertel** der Leistung. Der Tee braucht viermal so lang."
   },
   {
    "typ": "text",
    "titel": "Akku und Sicherung",
    "text": "**Auf deinem Akku steht 4500 mAh. Wie lange kannst du damit Videos schauen?**\n\n[[Klick]]\n\nmAh heißt Milliampere mal Stunden. Das ist eine **Ladung**: Q = I · t. Beim Videoschauen fließen 0,5 A.\n\n~ Q = 4500 mAh = 4,5 Ah\n~ I = 0,5 A\n~ t = [[Q | I]] [[+]] = [[4,5 | 0,5]] [[+]] = 9 Stunden\n\n[[Klick]]\n\n**Wann fällt die Sicherung?** Eine Haushaltssicherung schaltet bei 16 A ab.\n\n~ P = U · I [[+]] = 230 · 16 [[+]] ≈ 3700 W\n\n[[Klick]]\n\n| Geräte an einer Leiste | zusammen | Sicherung |\n| Wasser­kocher (2300 W) | 2300 W | [[+]] hält |\n| + Raclette-Grill (1150 W) | [[+]] 3450 W | [[+]] hält gerade noch |\n| + Föhn (2000 W) | [[+]] 5450 W | [[+]] fällt |\n\nDünne Verlängerungskabel werden schon vorher heiß, denn P = R · I²."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Leistung und Energie",
    "aufgaben": [
     "ph1-el-abend-tab",
     "ph1-el-kurz-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Serie | ein Weg; I gleich, U teilt sich; R = R₁ + R₂ |\n> | parallel | mehrere Wege; U gleich, I teilt sich; [[1 | R]] = [[1 | R₁]] + [[1 | R₂]] |\n> | Kurzschluss | Weg fast ohne Widerstand, riesiger Strom |\n> | Leistung | P = U · I = R · I² |\n> | Energie | E = P · t; 1 kWh = 3,6 Millionen J |\n> | Ladung | Q = I · t; 4500 mAh heißt 4,5 A für 1 Stunde |\n> | Sicherung | 16 A bei 230 V, also rund 3700 W |\n\n**Rückblick:** Lichterkette und Fernseher: Welche Schaltung ist welche, und woran erkennst du es?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-pk-el-luecke",
     "st-parallel",
     "ph1-el-st-stellung2-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph1-kepler",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Weltbilder und Kepler",
  "beschr": "Marsschleife und Überholen, geozentrisch und heliozentrisch, Keplers drei Gesetze mit einem Kometen, Jahreszeiten auf dem Mars. Etwa 45 Minuten.",
  "thema": "Himmelsmechanik",
  "schritte": [
   {
    "typ": "text",
    "titel": "Warum läuft der Mars rückwärts?",
    "text": "**Der Mars wandert über Wochen vor den Sternen dahin. Dann bleibt er stehen, läuft zurück und dreht wieder um. Bremst er wirklich ab?** Was glaubst du?\n\n[[Animation marsschleife]]\n\n[[Klick]]\n\nNein. Die Erde läuft innen und ist **schneller**. Während sie den Mars überholt, scheint er zurückzubleiben. Das kennst du vom Autofahren: Das langsame Auto neben dir scheint rückwärts zu fahren.\n\n[[Klick]]\n\n| | Erde | Mars |\n| Bahn | [[+]] innen | [[+]] außen |\n| ein Umlauf | [[+]] 1 Jahr | [[+]] 1,9 Jahre |\n| Geschwin­digkeit | [[+]] 30 km/s | [[+]] 24 km/s |"
   },
   {
    "typ": "text",
    "titel": "Zwei Weltbilder",
    "text": "**Früher dachte man, die Erde steht in der Mitte. Wie hat man dann die Schleifen erklärt?**\n\n[[Bild ph-weltbilder]]\n\n| | geo­zentrisch | helio­zentrisch |\n| In der Mitte | [[+]] die Erde | [[+]] die Sonne |\n| Wer? | [[+]] Aristoteles, Ptolemäus (um 150) | [[+]] Kopernikus (1543), Galilei, Kepler |\n| Schleifen | [[+]] zusätzliche Hilfskreise (Epizykel) | [[+]] Überholen |\n\n[[Klick]]\n\n**Warum hat man umgedacht?** Galilei sah 1610 mit dem Fernrohr vier **Jupitermonde**. Sie kreisen nicht um die Erde. Also ist die Erde nicht der Mittelpunkt von allem.\n\n[[Klick]]\n\nKopernikus nahm noch Kreise an. Die richtige Bahnform fand **Johannes Kepler**, 14 Jahre lang Mathematiker in Linz."
   },
   {
    "typ": "text",
    "titel": "Keplers erstes und zweites Gesetz",
    "text": "**Ein Komet läuft auf einer Ellipse um die Sonne. Wo ist er am schnellsten?** Was glaubst du?\n\n[[Animation keplerflaechen]]\n\n[[Klick]]\n\n| | nahe bei der Sonne | weit weg |\n| Abstand | [[+]] 1 AE | [[+]] 4 AE |\n| Geschwin­digkeit | [[+]] 38 km/s | [[+]] 9 km/s |\n| Farbfläche | [[+]] kurz und breit | [[+]] lang und schmal |\n\n1 AE (Astronomische Einheit) ist der Abstand Erde–Sonne, rund 150 Millionen km.\n\n[[Klick]]\n\n> **1. Kepler-Gesetz:** Planeten und Kometen laufen auf **Ellipsen**. In einem **Brennpunkt** steht die Sonne.\n> [[Skizze ph-ellipse]]\n> **2. Kepler-Gesetz (Flächensatz):** Die Linie von der Sonne zum Planeten überstreicht in gleichen Zeiten **gleich große Flächen**. Nahe bei der Sonne ist er schneller."
   },
   {
    "typ": "text",
    "titel": "Warum wird der Komet schneller?",
    "text": "**Niemand schiebt den Komet an. Warum wird er zur Sonne hin schneller und danach wieder langsamer?**\n\n[[Klick]]\n\n[[Bild ph-bahnkraft]]\n\n| | Anziehung zeigt | Komet wird |\n| Hinweg | [[+]] schräg nach vorne | [[+]] schneller |\n| Rückweg | [[+]] schräg nach hinten | [[+]] langsamer |\n\nWie mit dem Fahrrad: zuerst bergab, dann bergauf.\n\n[[Klick]]\n\n**Jahreszeiten auf dem Mars:** Die Marsbahn ist deutlich elliptischer als unsere. Im Herbst (Nordhalbkugel) ist er der Sonne am nächsten.\n\n| Mars | Dauer |\n| Frühling | [[+]] 193 Marstage |\n| Herbst | [[+]] 143 Marstage |\n\n[[Klick]]\n\n**Achtung:** Die Jahreszeiten selbst kommen von der **schrägen Achse**, nicht vom Abstand. Die Erde ist der Sonne Anfang Jänner am nächsten, mitten in unserem Winter."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Schleifen und Ellipsen",
    "aufgaben": [
     "ph1-hm-schleife-mc",
     "ph1-hm-komet-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Das dritte Kepler-Gesetz",
    "text": "**Je weiter ein Planet von der Sonne weg ist, desto länger braucht er. Gibt es dafür eine Regel?** a ist die große Halbachse, T die Umlaufzeit.\n\n| Planet | a in AE | T in Jahren | T² | a³ |\n| Venus | 0,72 | 0,62 | [[+]] 0,38 | [[+]] 0,37 |\n| Erde | 1 | 1 | [[+]] 1 | [[+]] 1 |\n| Mars | 1,52 | 1,88 | [[+]] 3,5 | [[+]] 3,5 |\n| Jupiter | 5,2 | 11,9 | [[+]] 141 | [[+]] 141 |\n\n[[Klick]]\n\nDie letzten beiden Spalten sind gleich.\n\n[[Klick]]\n\n> **3. Kepler-Gesetz:**\n> ~ [[T² | a³]] = immer gleich\n> Für alle Körper, die um dieselbe Sonne (oder denselben Planeten) kreisen. Mit T in **Jahren** und a in **AE** gilt bei unserer Sonne:\n> ~ T² = a³\n> **In Worten:** Doppelt so große Bahn: fast dreimal so lange Umlaufzeit (√8 ≈ 2,8).\n\n[[Klick]]\n\n**Rechenbeispiel:** Ein Asteroid braucht 8 Jahre für einen Umlauf. Wie weit ist er von der Sonne weg?\n\n~ a³ = T²\n~ a³ = 8² = 64 | ∛\n~ a = 4 AE\n\nEr läuft zwischen Mars (1,5 AE) und Jupiter (5,2 AE)."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Kepler-Gesetze",
    "aufgaben": [
     "ph1-hm-ta-tab",
     "ph1-hm-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Planeten­schleife | die schnellere Erde überholt |\n> | geo­zentrisch | Erde in der Mitte (Ptolemäus) |\n> | helio­zentrisch | Sonne in der Mitte (Kopernikus; Galileis Jupiter­monde sprechen dafür) |\n> | 1. Kepler-Gesetz | Ellipsen, Sonne im Brennpunkt |\n> | 2. Kepler-Gesetz | gleiche Flächen in gleichen Zeiten: nah schnell, fern langsam |\n> | 3. Kepler-Gesetz | [[T² | a³]] ist immer gleich; in Jahren und AE: T² = a³ |\n> | Jahres­zeiten | kommen von der schrägen Achse, nicht vom Abstand |\n\n**Rückblick:** Die Marsschleife: Was hast du zuerst vermutet? Erkläre sie jetzt in zwei Sätzen mit dem Wort „überholen“.\n\n**Weiter:** Kepler beschrieb, **wie** sich die Planeten bewegen. Newton erklärte, **warum**: [[Lernpfad: Gravitation und Satelliten]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-hm-st-komet-mc",
     "hm-kepler",
     "ph1-hm-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph1-gravitation",
  "m": 1,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Gravitation und Satelliten",
  "beschr": "Apfel und Mond, Newtons Kanonenberg, Gravitationsgesetz, Cavendish wiegt die Erde, Kreisbahn, ISS und Schwerelosigkeit, geostationäre Satelliten. Etwa 50 Minuten.",
  "thema": "Himmelsmechanik",
  "schritte": [
   {
    "typ": "text",
    "titel": "Warum fällt der Mond nicht herunter?",
    "text": "**Der Apfel fällt vom Baum. Newton sagt: Dieselbe Kraft zieht auch am Mond. Warum fällt er dann nicht herunter?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-apfelmond]]\n\nEr **fällt** ständig, nur fällt er immer daneben.\n\n| Was wäre, wenn …? | Dann … |\n| der Mond stehen bliebe | [[+]] würde er auf die Erde fallen |\n| es keine Anziehung gäbe | [[+]] würde er geradeaus davonfliegen |\n| beides zusammenwirkt | [[+]] läuft er im Kreis um die Erde |"
   },
   {
    "typ": "text",
    "titel": "Newtons Kanonenberg",
    "text": "**Newton dachte sich eine Kanone auf einem sehr hohen Berg. Wie schnell muss die Kugel sein, damit sie nie mehr aufschlägt?** Probiere alle Geschwindigkeiten.\n\n[[Animation kanonenberg]]\n\n[[Klick]]\n\n| Abschuss | Was passiert? |\n| 5 km/s | [[+]] schlägt bald auf |\n| 7 km/s | [[+]] kommt weiter, schlägt auf |\n| 7,9 km/s | [[+]] Kreisbahn um die Erde |\n| 9 km/s | [[+]] Ellipse |\n| 11,2 km/s | [[+]] kommt nie zurück |\n\n[[Klick]]\n\n> **Kosmische Geschwindigkeiten (Erde):**\n> | Name | Wert | Bedeutung |\n> | erste | 7,9 km/s | Kreisbahn knapp über der Erde |\n> | zweite | 11,2 km/s | entkommt der Erde für immer |"
   },
   {
    "typ": "text",
    "titel": "Wie stark ist die Anziehung?",
    "text": "**Eine Raumfahrerin wiegt am Boden 720 N. Wie viel wiegt sie in doppelter und dreifacher Entfernung vom Erdmittelpunkt?** Was glaubst du: die Hälfte?\n\n[[Klick]]\n\n[[Bild ph-abstandgesetz]]\n\n| Abstand | Gewichts­kraft |\n| 1 Erdradius | 720 N |\n| 2 Erdradien | [[+]] [[720 | 4]] = 180 N |\n| 3 Erdradien | [[+]] [[720 | 9]] = 80 N |\n\n[[Klick]]\n\nDoppelter Abstand: 2² = 4, also ein **Viertel**. Dreifacher Abstand: 3² = 9, also ein **Neuntel**.\n\n[[Klick]]\n\n> **Gravitationsgesetz (Newton 1687):** Je zwei Körper ziehen einander an.\n> [[Skizze ph-gravi]]\n> ~ F = G · [[M · m | r²]]\n> | Zeichen | Bedeutung | Einheit |\n> | F | Anziehungs­kraft | [F] = 1 N |\n> | M, m | die beiden Massen | [m] = 1 kg |\n> | r | Abstand der Mittelpunkte | [r] = 1 m |\n> | G | Gravita­tions­konstante, 6,67 · 10⁻¹¹ | [G] = 1 N · m²/kg² |\n> Beide Körper spüren **gleich viel** Kraft. Auch der Apfel zieht an der Erde.\n> **In Worten:** Doppelte Masse: doppelte Kraft. Doppelter Abstand: nur ein **Viertel** der Kraft."
   },
   {
    "typ": "text",
    "titel": "Cavendish wiegt die Erde",
    "text": "**G ist winzig. Zwei Personen in 1 m Abstand ziehen einander nur mit 0,000 000 3 N an. Wie kann man so etwas messen?**\n\n[[Klick]]\n\n[[Bild ph-cavendish]]\n\nCavendish baute 1798 eine **Drehwaage**:\n\n| Teil | Aufgabe |\n| kleine Kugeln am Stab | [[+]] hängen an einem dünnen Draht und drehen sich ganz leicht |\n| große Bleikugeln | [[+]] ziehen die kleinen an |\n| Lichtstrahl auf der Skala | [[+]] macht die winzige Drehung sichtbar |\n\nDamit kein Luftzug stört, las er die Skala mit einem Fernrohr von draußen ab.\n\n[[Klick]]\n\n**Jetzt kann man die Erde wiegen.** Das Gewicht eines Steins am Boden ist die Gravitationskraft:\n\n~ m · g = G · [[M · m | R²]] | : m\n~ g = [[G · M | R²]] | · R² : G\n~ M = [[g · R² | G]]\n\n[[Klick]]\n\n> **Himmelskörper wiegen:** Aus g an der Oberfläche und dem Radius R folgt die Masse:\n> ~ M = [[g · R² | G]]\n> Erde: rund 6 · 10²⁴ kg. Mars: rund ein Neuntel davon.\n> **In Worten:** Gleich groß, aber doppeltes g: doppelte Masse."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Gravitation",
    "aufgaben": [
     "ph1-hm-gr-tab",
     "ph1-hm-sonde-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Wie schnell ist ein Satellit?",
    "text": "**Die ISS wiegt 400 Tonnen, ein kleiner Satellit nur 4 kg. Beide kreisen in derselben Höhe. Wer muss schneller sein?** Was glaubst du?\n\n[[Klick]]\n\n**Die Gravitation hält den Satelliten auf der Kreisbahn. Sie ist die Zentripetalkraft:**\n\n~ F_Z = F_G\n~ [[m · v² | r]] = G · [[M · m | r²]] | : m\n~ [[v² | r]] = [[G · M | r²]] | · r\n~ v² = [[G · M | r]]\n\n[[Klick]]\n\nDie Masse m des Satelliten hat sich weggekürzt. **Beide sind gleich schnell.**\n\n[[Klick]]\n\n> **Kreisbahn um einen Himmelskörper der Masse M:**\n> ~ v = √([[G · M | r]])\n> **In Worten:** **Vierfacher** Bahnradius: halbe Geschwindigkeit. Die Masse des Satelliten ist egal.\n\n[[Klick]]\n\n**Schwerelos auf der ISS:**\n\n| | Stimmt? |\n| „In 400 km Höhe gibt es keine Schwerkraft.“ | [[+]] Nein, g ist dort noch 8,7 m/s². |\n| „Alles fällt gemeinsam um die Erde.“ | [[+]] Ja. Nichts drückt gegen den Boden, darum schwebt alles. |"
   },
   {
    "typ": "text",
    "titel": "Der Fernsehsatellit steht still",
    "text": "**Eine Satellitenschüssel zeigt immer auf denselben Punkt. Warum bewegt sich der Satellit nicht weg?**\n\n[[Animation satelliten]]\n\n[[Klick]]\n\nEr braucht für eine Runde genau so lang wie die Erde für eine Drehung: 23 h 56 min. Dafür gibt es nur **eine** passende Höhe.\n\n[[Klick]]\n\n| Bahn | Höhe | Umlauf | v |\n| ISS | [[+]] 400 km | [[+]] 92 min | [[+]] 7,7 km/s |\n| GPS | [[+]] 20 200 km | [[+]] 12 h | [[+]] 3,9 km/s |\n| geo­stationär | [[+]] 35 800 km | [[+]] 23 h 56 min | [[+]] 3,1 km/s |\n| Mond | [[+]] 380 000 km | [[+]] 27 Tage | [[+]] 1,0 km/s |\n\n[[Klick]]\n\n> **Geostationär:** 35 800 km über dem **Äquator**, in Drehrichtung der Erde. Von der Erde aus scheint der Satellit stillzustehen."
   },
   {
    "typ": "text",
    "titel": "Kein Satellitenfernsehen am Nordpol",
    "text": "**In Kenia zeigt die Schüssel senkrecht nach oben, in Linz schräg nach Süden. Und am Nordpol?**\n\n[[Klick]]\n\n[[Bild ph-geostationaer]]\n\nAm Pol liegt der Satellit **unter dem Horizont**.\n\n[[Klick]]\n\n**Könnte man einen Satelliten direkt über den Pol hängen?** Nein. Die Gravitation zieht zum Erdmittelpunkt, darum ist er der Mittelpunkt jeder Kreisbahn. Ein Satellit, der über dem Pol „stehen“ will, fällt herunter wie ein Stein.\n\n[[Klick]]\n\n**Auch die Sonne wackelt.** Jupiter zieht an der Sonne genauso stark wie sie an ihm. Beide kreisen um ihren **gemeinsamen Schwerpunkt**, er liegt knapp außerhalb der Sonne. So ein Wackeln verrät Planeten bei fernen Sternen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Satelliten",
    "aufgaben": [
     "ph1-hm-vr-tab",
     "ph1-hm-pol-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Gravita­tions­gesetz | F = G · [[M · m | r²]]; doppelter Abstand, ein Viertel der Kraft |\n> | G messen | Cavendish, Drehwaage (1798) |\n> | Himmels­körper wiegen | M = [[g · R² | G]] |\n> | Kreisbahn | Gravitation = Zentripetalkraft, v² = [[G · M | r]], unabhängig von m |\n> | kosmische Geschwindigkeiten | 7,9 km/s Kreisbahn, 11,2 km/s Flucht |\n> | schwerelos | alles fällt gemeinsam, die Schwerkraft ist noch da |\n> | geo­stationär | 23 h 56 min, 35 800 km hoch, nur über dem Äquator |\n\n**Rückblick:** Warum fällt der Mond nicht herunter? Antworte jetzt mit den Wörtern „fällt“ und „seitwärts“."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "hm-iss",
     "ph1-hm-st-luecke",
     "ph1-hm-st-stellung2-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph2-ladung",
  "m": 2,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Ladung, Influenz und Coulombkraft",
  "beschr": "Lineal und Konfetti: Ladung und Elementarladung, Influenz, Elektroskop, Coulombsches Gesetz, Vergleich mit der Gravitation. Etwa 50 Minuten.",
  "thema": "Elektrostatik",
  "schritte": [
   {
    "typ": "text",
    "titel": "Warum springt das Konfetti aufs Lineal?",
    "text": "**Reib ein Plastiklineal am Wollpullover und halte es über Konfetti: Die Schnipsel springen hoch. Das Konfetti ist aber gar nicht geladen. Warum wird es angezogen?** Was glaubst du?\n\n[[Animation konfetti]]\n\n[[Klick]]\n\n| | nach dem Reiben |\n| Lineal | [[+]] Elektronen zu viel: **negativ** |\n| Wolle | [[+]] Elektronen fehlen: **positiv** |\n| zusammen | [[+]] gleich viel Ladung wie vorher |\n\n[[Klick]]\n\nReiben erzeugt also keine Ladung. Es **trennt** sie nur.\n\n[[Klick]]\n\n**Mini-Experiment:** Halte das geriebene Lineal auch neben einen dünnen Wasserstrahl oder neben eine leere Dose."
   },
   {
    "typ": "text",
    "titel": "Wie viele Elektronen sind das?",
    "text": "**Das Lineal trägt −16 Nanocoulomb. Wie viele Elektronen hat es zu viel?** Schätze zuerst.\n\n[[Klick]]\n\n| Ladung | Wert |\n| Lineal | [[+]] 16 nC = 16 · 10⁻⁹ C |\n| ein Elektron | [[+]] 1,6 · 10⁻¹⁹ C |\n\n~ n = [[Q | e]] [[+]] = [[16 · 10⁻⁹ | 1,6 · 10⁻¹⁹]] [[+]] = 10¹¹\n\nHundert Milliarden, und trotzdem nur ein winziger Teil aller Elektronen im Lineal.\n\n[[Klick]]\n\n> **Elektrische Ladung:**\n> ~ Q = n · e\n> | Begriff | Bedeutung |\n> | Einheit | 1 A · s = 1 C (Coulomb) |\n> | Elementar­ladung | e = 1,6 · 10⁻¹⁹ C, die kleinste freie Ladung |\n> | Ladungs­erhaltung | Ladung kann man trennen und ausgleichen, nie erzeugen |\n> | gleiche Vorzeichen | stoßen einander ab |\n> | verschiedene Vorzeichen | ziehen einander an |\n> **In Worten:** Ladung gibt es nur in ganzen Portionen e. Doppelt so viele Portionen: doppelte Ladung.\n\n[[Klick]]\n\n**Kennst du:** Du gehst über den Teppich, greifst zur Türklinke und bekommst einen Schlag. Deine Sohlen haben gerieben, dein Körper hat einige tausend Volt. An der Klinke gleicht sich das aus."
   },
   {
    "typ": "text",
    "titel": "Influenz: Neutrales wird angezogen",
    "text": "**Was macht das Lineal im Inneren eines neutralen Körpers?**\n\n[[Klick]]\n\n[[Bild ph-dipol]]\n\n| Material | Was passiert? |\n| Metall | [[+]] freie Elektronen wandern weg |\n| Isolator | [[+]] jedes Atom verschiebt sich ein wenig: **Dipol** |\n| beide | [[+]] Plus ist näher am Lineal |\n\n[[Klick]]\n\nNahe Ladungen spüren die größere Kraft. Darum gewinnt die Anziehung.\n\n[[Klick]]\n\n> **Influenz:** Ein geladener Körper verschiebt die Ladungen in einem Körper in seiner Nähe. Darum zieht er auch **Neutrales** an.\n\n[[Klick]]\n\nWassermoleküle sind schon von sich aus Dipole. Deshalb biegt sich der Wasserstrahl so deutlich."
   },
   {
    "typ": "text",
    "titel": "Das Elektroskop",
    "text": "**Mit dem Elektroskop kann man Ladung sehen. Schlägt der Zeiger auch aus, wenn der Stab nur in die Nähe kommt?** Was glaubst du?\n\n[[Animation zeigerspiel]]\n\n[[Klick]]\n\n| | Ausschlag | nachher |\n| Stab nur nähern | [[+]] ja | [[+]] geht zurück |\n| Stab berührt | [[+]] ja | [[+]] bleibt |\n| Metall­löffel | [[+]] verschwindet | [[+]] entladen |\n| trockenes Holz | [[+]] bleibt | [[+]] Isolator! |\n\n[[Klick]]\n\n**Warum schlägt der Zeiger aus?** Stab und Zeiger sind gleich geladen und stoßen einander ab.\n\n[[Klick]]\n\n**Uranerz daneben:** Der Ausschlag sinkt langsam, weil die Strahlung die Luft leitend macht. So fand Victor Franz Hess 1912 im Ballon die **kosmische Strahlung**: In 5 km Höhe entluden sich seine Elektroskope schneller als am Boden. Dafür bekam der Österreicher den Nobelpreis."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Ladung und Influenz",
    "aufgaben": [
     "ph2-es-reiben-luecke",
     "ph2-es-elektroskop-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Wie stark ist die Kraft?",
    "text": "**Zwei geladene Kugeln stoßen einander ab. Doppelter Abstand, halbe Kraft?** Was glaubst du?\n\n[[Animation coulombkurve]]\n\n[[Klick]]\n\n| Abstand | Kraft |\n| 1 cm | [[+]] 36 mN |\n| 2 cm | [[+]] 9 mN |\n| 3 cm | [[+]] 4 mN |\n| 6 cm | [[+]] 1 mN |\n\n[[Klick]]\n\nDoppelter Abstand: ein **Viertel**. Dreifacher Abstand: ein **Neuntel**. Das kennst du von der Gravitation.\n\n[[Klick]]\n\n**Zahlenbeispiel:** beide Kugeln 20 nC, Abstand 2 cm.\n\n~ Q₁ = Q₂ = 2 · 10⁻⁸ C\n~ r = 0,02 m\n~ F = 9 · 10⁹ · [[2 · 10⁻⁸ · 2 · 10⁻⁸ | 0,02²]] [[+]] = 0,009 N [[+]] = 9 mN\n\n[[Klick]]\n\n> **Coulombsches Gesetz:**\n> [[Skizze ph-mb-coulomb]]\n> ~ F = k · [[Q₁ · Q₂ | r²]]\n> | Zeichen | Bedeutung | Einheit |\n> | F | Kraft | [F] = 1 N |\n> | Q₁, Q₂ | die beiden Ladungen | [Q] = 1 C |\n> | r | Abstand der Mittelpunkte | [r] = 1 m |\n> | k | Konstante, 9 · 10⁹ | [k] = 1 N · m²/C² |\n> Beide Körper spüren die gleiche Kraft.\n> **In Worten:** Doppelte Ladung: doppelte Kraft. Doppelter Abstand: nur ein **Viertel** der Kraft."
   },
   {
    "typ": "text",
    "titel": "Coulomb gegen Newton",
    "text": "**Zwei Elektronen stoßen einander elektrisch ab, und sie ziehen einander durch ihre Masse an. Wer gewinnt?** Was glaubst du?\n\n[[Klick]]\n\n| Kraft | Formel |\n| elektrisch | [[+]] F_C = k · [[e² | r²]] |\n| Gravitation | [[+]] F_G = G · [[m² | r²]] |\n\n[[Klick]]\n\nDividiert man, fällt der Abstand weg:\n\n~ [[F_C | F_G]] = [[k · e² | G · m²]] [[+]] = 4 · 10⁴²\n\nEine 4 mit 42 Nullen, egal wie weit sie voneinander entfernt sind!\n\n[[Klick]]\n\n> | | Gravitation | Coulomb­kraft |\n> | wirkt zwischen | Massen | Ladungen |\n> | Richtung | nur anziehend | anziehend oder abstoßend |\n> | Stärke | winzig | riesig |\n> | regiert | Planeten, Sterne | Atome, Moleküle |\n\n[[Klick]]\n\n**Warum spüren wir dann vor allem die Gravitation?** Weil sich Plus und Minus fast überall ausgleichen. Massen gleichen sich nie aus."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Coulombkraft",
    "aufgaben": [
     "ph2-es-kurve-tab",
     "ph2-es-vergleich-zuord"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Ladung | Q = n · e, e = 1,6 · 10⁻¹⁹ C; Reiben trennt Elektronen |\n> | Influenz | Ladungen verschieben sich; Neutrales wird angezogen |\n> | Elektroskop | Stab und Zeiger gleich geladen: Ausschlag |\n> | Coulomb | F = k · [[Q₁ · Q₂ | r²]]; doppelter Abstand, ein Viertel der Kraft |\n> | Vergleich | Form wie Gravitation, aber 10⁴²-mal stärker und auch abstoßend |\n\n**Rückblick:** Das Lineal und das Konfetti: Erkläre jetzt mit dem Wort „Influenz“, warum etwas Neutrales angezogen wird.\n\n**Weiter:** Wie „weiß“ das Konfetti, dass das Lineal da ist, ohne es zu berühren? [[Lernpfad: Elektrisches Feld und Kondensator]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph2-es-st-ladung",
     "ph2-es-st-luecke",
     "ph2-es-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph2-feld",
  "m": 2,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Elektrisches Feld und Kondensator",
  "beschr": "Feldlinien, Feldstärke und Spannung, Elektronvolt und Ionentriebwerk, Millikan-Versuch, Kondensator, Faraday-Käfig, Spitzenwirkung und Schrittspannung. Etwa 55 Minuten.",
  "thema": "Elektrostatik",
  "schritte": [
   {
    "typ": "text",
    "titel": "Wie „weiß“ das Konfetti, dass das Lineal da ist?",
    "text": "**Das Lineal zieht Konfetti an, ohne es zu berühren. Wie kommt die Kraft durch die Luft?** Was glaubst du?\n\n[[Klick]]\n\nFaradays Idee: Eine Ladung verändert den Raum um sich herum. Sie macht ein **elektrisches Feld**. Das Konfetti spürt das Feld dort, wo es liegt.\n\n[[Klick]]\n\n[[Bild ph-feldbilder]]\n\n[[Klick]]\n\n> **Feldlinien lesen:**\n> | Im Bild | Bedeutung |\n> | Pfeilrichtung | Kraft auf eine **positive** Ladung, von + nach − |\n> | dicht | starkes Feld |\n> | gleich dicht und parallel | überall gleich stark: **homogenes Feld** |\n> | mehr Linien an einer Ladung | diese Ladung ist größer |\n\nFeldlinien schneiden einander nie, und auf Metall stehen sie senkrecht."
   },
   {
    "typ": "text",
    "titel": "Wie stark ist das Feld?",
    "text": "**Ein Staubkorn mit 2 nC spürt im Feld eine Kraft von 40 µN. Wie groß wäre sie bei 1 C?**\n\n[[Klick]]\n\n~ Q = 2 · 10⁻⁹ C\n~ F = 40 · 10⁻⁶ N\n~ E = [[F | Q]] [[+]] = [[40 · 10⁻⁶ N | 2 · 10⁻⁹ C]] [[+]] = 20 000 N/C\n\n[[Klick]]\n\n> **Elektrische Feldstärke:** Kraft pro Coulomb.\n> ~ E = [[F | Q]]\n> ~ F = Q · E\n> | Zeichen | Bedeutung | Einheit |\n> | E | elektrische Feldstärke | [E] = 1 N/C |\n> | F | Kraft | [F] = 1 N |\n> | Q | Ladung | [Q] = 1 C |\n> **In Worten:** Doppeltes Feld oder doppelte Ladung: doppelte Kraft.\n\nDasselbe kennst du von der Schwerkraft: Rund 10 N/kg ist die Kraft pro Kilogramm.\n\n[[Klick]]\n\n| Feld | Stärke |\n| zwischen zwei Platten | [[+]] überall gleich |\n| um eine Punktladung | [[+]] E = k · [[Q | r²]], nimmt nach außen schnell ab |"
   },
   {
    "typ": "text",
    "titel": "Spannung: der elektrische Höhenunterschied",
    "text": "**Eine Masse hochheben kostet Arbeit. Eine Ladung gegen das Feld schieben auch.**\n\n[[Klick]]\n\n[[Bild ph-schubsen]]\n\n| | Schwerkraft | Feld |\n| Kraft | m · g | [[+]] Q · E |\n| Weg | h | [[+]] d |\n| Arbeit | m · g · h | [[+]] Q · E · d |\n\n[[Klick]]\n\nDer Teil E · d heißt **Spannung** U. Dann bleibt:\n\n~ W = Q · ⟦E · d⟧ [[+]] = Q · ⟦U⟧\n\n[[Klick]]\n\n**Zahlenbeispiel:** Platten im Abstand 2 cm an 1000 V, Ladung 2 µC.\n\n~ U = 1000 V\n~ d = 0,02 m\n~ E = [[U | d]] [[+]] = [[1000 V | 0,02 m]] [[+]] = 50 000 V/m\n~ W = Q · U [[+]] = 2 · 10⁻⁶ · 1000 [[+]] = 0,002 J\n\n[[Klick]]\n\n> **Spannung:** Arbeit pro Ladung.\n> ~ U = [[W | Q]]\n> Im homogenen Feld:\n> ~ U = E · d\n> | Zeichen | Bedeutung | Einheit |\n> | U | Spannung | [U] = 1 J/C = 1 V (Volt) |\n> | W | Arbeit | [W] = 1 J |\n> | E | Feldstärke | [E] = 1 V/m = 1 N/C |\n> | d | Abstand der Platten | [d] = 1 m |\n> **In Worten:** Doppeltes Feld oder doppelter Weg entlang der Feldlinien: doppelte Spannung.\n> Alle Punkte mit gleicher Spannung bilden eine **Äquipotentialfläche**, wie eine Höhenschichtlinie im Gebirge.\n\n[[Klick]]\n\n**Schönes Wetter:** Zwischen Boden und Luft liegen rund 130 V pro Meter. Du spürst nichts davon, weil dein Körper leitet."
   },
   {
    "typ": "text",
    "titel": "Teilchen beschleunigen: das Elektronvolt",
    "text": "**Ein Elektron und ein schweres Xenon-Ion durchlaufen beide 1000 V. Wer hat am Ende mehr Energie?** Was glaubst du?\n\n[[Animation voltrennen]]\n\n[[Klick]]\n\n| Spannung | Energie |\n| 0 V | [[+]] 0 eV |\n| 500 V | [[+]] 500 eV |\n| 1000 V | [[+]] 1000 eV |\n\nBeide haben gleich viel, denn beide tragen eine Elementarladung.\n\n[[Klick]]\n\n> **Elektronvolt:** Energie, die ein Teilchen mit einer Elementarladung bei 1 V gewinnt.\n> ~ 1 eV = 1,6 · 10⁻¹⁹ J\n> **In Worten:** Doppelte Spannung: doppelte Energie. 1000 V geben einem Elektron 1000 eV.\n\n[[Klick]]\n\n**Ionentriebwerk einer Raumsonde:** Wie schnell fliegt das Xenon-Ion hinaus?\n\n~ E_kin = 1000 eV [[+]] = 1,6 · 10⁻¹⁶ J\n~ m = 2,2 · 10⁻²⁵ kg\n~ E_kin = [[m · v² | 2]]\n~ v = √([[2 · E_kin | m]]) [[+]] ≈ 38 000 m/s [[+]] = 38 km/s\n\n[[Klick]]\n\nRund zehnmal so schnell wie das Gas einer normalen Rakete. Das leichte Elektron schafft bei gleicher Energie fast 19 000 km/s."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Feld und Spannung",
    "aufgaben": [
     "ph2-es-verlauf-tab",
     "ph2-es-filter-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Millikan: ein Tröpfchen schwebt",
    "text": "**Wie misst man die Ladung eines einzelnen Elektrons?** Robert Millikan ließ 1909 winzige Öltröpfchen zwischen zwei Platten schweben.\n\n[[Animation oelschweben]]\n\n[[Klick]]\n\n| Tröpfchen | schwebt bei | Ladung |\n| 1 | [[+]] 500 V | [[+]] 3,2 · 10⁻¹⁹ C |\n| 2 | [[+]] 250 V | [[+]] 6,4 · 10⁻¹⁹ C |\n| 3 | [[+]] 200 V | [[+]] 8,0 · 10⁻¹⁹ C |\n\n[[Klick]]\n\n**So rechnet man Tröpfchen 1:** Beim Schweben sind beide Kräfte gleich groß.\n\n~ m = 1,6 · 10⁻¹⁵ kg\n~ d = 0,01 m\n~ U = 500 V\n~ Q · [[U | d]] = m · g\n~ Q = [[m · g · d | U]] [[+]] = [[1,6 · 10⁻¹⁴ · 0,01 | 500]] [[+]] = 3,2 · 10⁻¹⁹ C\n\n[[Klick]]\n\n**Was fällt auf?** 3,2 und 6,4 und 8,0 sind das 2-, 4- und 5-Fache von 1,6. Dazwischen kommt nichts vor.\n\n[[Klick]]\n\n> **Millikan-Versuch:** Ladung gibt es nur in ganzen Portionen. Die kleinste Portion ist die **Elementarladung** e = 1,6 · 10⁻¹⁹ C."
   },
   {
    "typ": "text",
    "titel": "Der Kondensator",
    "text": "**Ein Blitzgerät lädt sekundenlang auf und gibt alles in einer Tausendstelsekunde ab. Wo steckt die Ladung inzwischen?**\n\n[[Klick]]\n\n> **Kondensator:** zwei Metallflächen mit einem Isolator dazwischen. Er speichert Ladung.\n> ~ Q = C · U\n> | Zeichen | Bedeutung | Einheit |\n> | C | Kapazität | [C] = 1 C/V = 1 F (Farad) |\n> | Q | Ladung | [Q] = 1 C (Coulomb) |\n> | U | Spannung | [U] = 1 V |\n> **In Worten:** Doppelte Kapazität oder doppelte Spannung: doppelte Ladung.\n\n[[Klick]]\n\n[[Bild ph-kapaz]]\n\n| Änderung | Kapazität |\n| doppelte Fläche | [[+]] doppelt so groß |\n| halber Abstand | [[+]] doppelt so groß |\n| Isolator dazwischen | [[+]] größer |\n\n[[Klick]]\n\n| Gerät | Aufgabe des Kondensators |\n| Blitzgerät, Defibrillator | [[+]] langsam laden, blitzschnell entladen |\n| Netzteil | [[+]] Spannung glätten |\n| Touchscreen | [[+]] dein Finger ist die zweite Platte |"
   },
   {
    "typ": "text",
    "titel": "Käfig und Spitze",
    "text": "**Warum bricht das Telefonat im Lift ab?** Was glaubst du?\n\n[[Klick]]\n\nDie Liftkabine ist aus Metall. Ihre freien Elektronen verschieben sich so lange, bis **innen kein Feld** mehr übrig ist.\n\n> **Faradayscher Käfig:** Eine geschlossene Metallhülle schirmt elektrische Felder ab. Ein Gitter reicht.\n\nDas nützt man auch: Gitter in der Mikrowellentür, Karosserie des Autos bei Gewitter.\n\n[[Klick]]\n\n**Und an einer Spitze?** Dort drängen sich die Feldlinien zusammen.\n\n[[Bild ph-spitze]]\n\n| An der Spitze | Was passiert? |\n| Feld | [[+]] am stärksten |\n| Luft | [[+]] wird leitend |\n| Elmsfeuer | [[+]] Mastspitzen leuchten vor dem Gewitter |\n| Blitz­ableiter | [[+]] Spitze + dicke Erdleitung |"
   },
   {
    "typ": "text",
    "titel": "Gewitter im Freien",
    "text": "**Ein Gewitter überrascht dich auf der Wiese. Hinlegen, weitergehen oder hocken?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-schritt]]\n\nSchlägt ein Blitz ein, fließt der Strom durch den Boden nach allen Seiten weg. Nach außen wird die Spannung kleiner.\n\n| Haltung | Spannung zwischen den Füßen |\n| großer Schritt | [[+]] groß, Strom durch den Körper |\n| Füße zusammen | [[+]] fast null |\n\n[[Klick]]\n\n> **Schrittspannung:** In die Hocke gehen, Füße zusammen, nicht hinlegen, weg von einzelnen Bäumen. Am besten ins Auto.\n\n[[Klick]]\n\nKühe trifft es öfter: Zwischen ihren Vorder- und Hinterbeinen liegen zwei Meter."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Anwendungen",
    "aufgaben": [
     "ph2-es-alufolie-mc",
     "ph2-es-elmsfeuer-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Feldstärke | E = [[F | Q]] in N/C = V/m; Feldlinien von + nach −, dicht heißt stark |\n> | homogenes Feld | zwischen zwei Platten überall gleich; U = E · d |\n> | Spannung | U = [[W | Q]], „elektrischer Höhen­unterschied“ |\n> | Elektron­volt | 1 eV = 1,6 · 10⁻¹⁹ J |\n> | Millikan | Ladung nur in Portionen von e = 1,6 · 10⁻¹⁹ C |\n> | Kondensator | Q = C · U; C wächst mit der Fläche und bei kleinem Abstand |\n> | Käfig, Spitze | Metallhülle innen feldfrei; Feld an Spitzen stark |\n\n**Rückblick:** Wie „weiß“ das Konfetti, dass das Lineal da ist? Antworte mit dem Wort „Feld“."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph2-es-millikan-mc",
     "ph2-es-st-luecke2",
     "ph2-es-st-stellung2-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph2-magnet",
  "m": 2,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Magnetfelder und Lorentzkraft",
  "beschr": "Nagel und Elementarmagnete, Feldlinien, Erdmagnetfeld, Strom macht Magnetfeld, Spule und Elektromagnet am Schrottplatz, Lorentzkraft, Kreisbahnen, Polarlicht. Etwa 60 Minuten.",
  "thema": "Elektromagnetismus",
  "schritte": [
   {
    "typ": "text",
    "titel": "Vom Nagel zum Magneten",
    "text": "**Tom streicht mit einem Magneten dreimal über einen Nagel. Danach hält der Nagel Büroklammern. Was hat sich im Nagel geändert?** Was glaubst du?\n\n[[Animation nagelmagnet]]\n\n[[Klick]]\n\n| Zustand | Elementar­magnete |\n| nicht magnetisch | [[+]] kreuz und quer |\n| magnetisch | [[+]] alle in eine Richtung |\n| nach dem Hammer | [[+]] wieder durcheinander |\n| sehr heiß (768 °C) | [[+]] wieder durcheinander |\n\n[[Klick]]\n\n**Und wenn man einen Magneten zerbricht?** Jedes Stück hat wieder einen Nord- und einen Südpol.\n\n[[Klick]]\n\n> **Magnete:** Gleiche Pole stoßen einander ab, verschiedene ziehen einander an. Einzelne Pole gibt es nicht.\n> | Eisen | Verhalten |\n> | Weicheisen | verliert den Magnetismus sofort wieder |\n> | Stahl | behält ihn |\n\n[[Klick]]\n\n**Mini-Experiment:** Mach es mit einer Stricknadel nach. Wie viele Büroklammern trägt sie?"
   },
   {
    "typ": "text",
    "titel": "Feldlinien",
    "text": "**Kleine Kompassnadeln um einen Stabmagneten: Wohin zeigen sie?**\n\n[[Klick]]\n\n[[Bild ph-stabmagnet]]\n\n| Wo? | Richtung der Feldlinien |\n| außen | [[+]] vom Nordpol zum Südpol |\n| innen | [[+]] vom Südpol zum Nordpol |\n| dicht | [[+]] starkes Feld |\n\n[[Klick]]\n\n> **Magnetische Feldlinien** sind **geschlossen**. Sie zeigen, wohin der Nordpol einer Kompassnadel zeigt, und schneiden einander nie.\n\n[[Klick]]\n\nZwischen den Schenkeln eines Hufeisenmagneten sind sie parallel und gleich dicht: ein **homogenes** Feld."
   },
   {
    "typ": "text",
    "titel": "Warum zeigt der Kompass nach Norden?",
    "text": "**Der Nordpol der Kompassnadel zeigt nach Norden. Liegt dort oben also ein magnetischer Nordpol?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-erdfeld]]\n\nNein! Verschiedene Pole ziehen einander an. Nahe dem geografischen Nordpol liegt ein magnetischer **Südpol**.\n\n[[Klick]]\n\n| Begriff | Bedeutung |\n| Deklination | [[+]] Winkel zwischen Kompass-Nord und echtem Norden |\n| Inklination | [[+]] Neigung der Feldlinien gegen den Boden |\n| am Äquator | [[+]] 0° |\n| in Linz | [[+]] 64° |\n| am magnetischen Pol | [[+]] 90° |\n| Stärke in Österreich | [[+]] rund 50 µT |\n\nDas ist schwach. Zugvögeln und Meeresschildkröten reicht es als Kompass."
   },
   {
    "typ": "text",
    "titel": "Strom macht ein Magnetfeld",
    "text": "**1820 legte Hans Christian Oersted einen Draht neben einen Kompass und schaltete den Strom ein. Was passierte?** Was glaubst du?\n\n[[Animation oerstednadel]]\n\n[[Klick]]\n\n| Strom | Kompassnadeln |\n| aus | [[+]] zeigen nach Norden |\n| ein | [[+]] stehen im Kreis um den Draht |\n| umgepolt | [[+]] stehen im Kreis, andersherum |\n\nElektrizität und Magnetismus gehören zusammen!\n\n[[Klick]]\n\n> **Rechte-Faust-Regel:**\n> [[Skizze ph-faust]]\n> Daumen in Richtung des Stroms (von + nach −), dann zeigen die gekrümmten Finger die Richtung der Feldlinien."
   },
   {
    "typ": "text",
    "titel": "Wie stark ist das Feld?",
    "text": "**Beim Starthilfegeben fließen 200 A durch das rote Kabel. Ein Handy misst das Magnetfeld.**\n\n[[Animation starthilfe]]\n\n[[Klick]]\n\n| Abstand | Feld B |\n| 10 cm | [[+]] 400 µT |\n| 20 cm | [[+]] 200 µT |\n| 40 cm | [[+]] 100 µT |\n| 80 cm | [[+]] 50 µT |\n\n[[Klick]]\n\nDoppelter Abstand: **halbes** Feld. Bei der Coulombkraft war es ein Viertel.\n\n[[Klick]]\n\n**So rechnet man das aus:** 10 cm neben dem Kabel.\n\n~ I = 200 A\n~ r = 0,1 m\n~ B = 2 · 10⁻⁷ · [[I | r]] [[+]] = 2 · 10⁻⁷ · [[200 | 0,1]] [[+]] = 4 · 10⁻⁴ T [[+]] = 400 µT\n\n[[Klick]]\n\n> **Feld eines geraden Drahts:**\n> ~ B = [[μ₀ | 2π]] · [[I | r]]\n> | Zeichen | Bedeutung | Einheit |\n> | B | magnetische Flussdichte | [B] = 1 T (Tesla) |\n> | I | Strom­stärke | [I] = 1 A |\n> | r | Abstand vom Draht | [r] = 1 m |\n> [[μ₀ | 2π]] = 2 · 10⁻⁷ T·m/A\n> **In Worten:** Doppelter Strom: doppeltes Feld. Doppelter Abstand: halbes Feld.\n\n[[Klick]]\n\n| Feld | Stärke |\n| Erde | [[+]] 50 µT |\n| Kühlschrank­magnet | [[+]] 5 mT |\n| stärkster Dauermagnet | [[+]] 1 T |\n| MRT im Krankenhaus | [[+]] 1,5 T bis 3 T |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Magnete und gerader Draht",
    "aufgaben": [
     "ph2-em-erdfeld-mc",
     "ph2-em-kabel-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Der Kran am Schrottplatz",
    "text": "**Eine Spule mit 1000 Windungen, 20 cm lang, 2 A. Hebt sie ein Auto?** Was glaubst du?\n\n[[Animation schrottmagnet]]\n\n[[Klick]]\n\n**Zahlenbeispiel** ohne Eisenkern:\n\n~ [[N | l]] = [[1000 | 0,2 m]] [[+]] = 5000 Windungen pro Meter\n~ I = 2 A\n~ B = μ₀ · I · [[N | l]] [[+]] = 4π · 10⁻⁷ · 2 · 5000 [[+]] = 0,0126 T\n\n[[Klick]]\n\n| | Flussdichte | hebt |\n| ohne Kern | [[+]] 0,0126 T | [[+]] keine Dose |\n| mit Eisenkern (100-fach) | [[+]] 1,26 T | [[+]] ein Auto |\n\n[[Klick]]\n\n> **Magnetfeld einer langen Spule:**\n> ~ B = μᵣ · μ₀ · I · [[N | l]]\n> μᵣ sagt, wievielmal so stark der Kern das Feld macht: Luft 1, Eisen ab 100. Bei etwa 2 T sind alle Elementarmagnete ausgerichtet, mehr geht kaum.\n> **In Worten:** Doppelter Strom oder doppelt so viele Windungen auf gleicher Länge: doppeltes Feld.\n\n[[Klick]]\n\n[[Bild ph-spulfeld]]\n\n**Wo ist der Nordpol?** Finger der rechten Hand in Stromrichtung um die Spule legen: Der Daumen zeigt zum Nordpol.\n\n[[Klick]]\n\nElektromagnete kann man **ausschalten**: Türöffner, Relais, Sicherungsautomat, MRT."
   },
   {
    "typ": "text",
    "titel": "Das Magnetfeld drückt auf den Strom",
    "text": "**Strom wirkt auf Magnete. Wirkt ein Magnet auch auf Strom?** Wir hängen einen Draht zwischen die Pole.\n\n[[Animation leiterschaukel]]\n\n[[Klick]]\n\n| Strom | Kraft |\n| 0 A | [[+]] 0 N |\n| 5 A | [[+]] 0,3 N |\n| 10 A | [[+]] 0,6 N |\n| 20 A | [[+]] 1,2 N |\n\n[[Klick]]\n\n**Zahlenbeispiel E-Bike-Motor:** 10 cm Draht im Feld 0,6 T, 20 A.\n\n~ B = 0,6 T\n~ I = 20 A\n~ l = 0,1 m\n~ F = B · I · l [[+]] = 0,6 · 20 · 0,1 [[+]] = 1,2 N\n\nMit vielen Windungen reicht das für den Berg.\n\n[[Klick]]\n\n> **Lorentzkraft** auf einen Draht quer zum Feld:\n> ~ F = B · I · l\n> | Zeichen | Bedeutung | Einheit |\n> | F | Kraft | [F] = 1 N |\n> | B | magnetische Flussdichte | [B] = 1 N/(A · m) = 1 T (Tesla) |\n> | I | Strom­stärke | [I] = 1 A |\n> | l | Länge des Drahts im Feld | [l] = 1 m |\n> Sie steht quer zum Strom **und** quer zum Feld. Läuft der Draht entlang der Feldlinien, ist sie null.\n> **In Worten:** Doppeltes Feld, doppelter Strom oder doppelte Länge im Feld: jedes Mal die doppelte Kraft.\n\n[[Klick]]\n\n[[Bild ph-uvw]]\n\n**UVW-Regel, rechte Hand:**\n\n| Finger | zeigt |\n| Daumen | [[+]] **U**rsache: Strom I |\n| Zeigefinger | [[+]] **V**ermittlung: Feld B |\n| Mittelfinger | [[+]] **W**irkung: Kraft F |"
   },
   {
    "typ": "text",
    "titel": "Teilchen auf Kreisbahnen",
    "text": "**Ein geladenes Teilchen fliegt quer durch ein Magnetfeld. Wird es schneller?** Was glaubst du?\n\n[[Animation teilchenkreis]]\n\n[[Klick]]\n\n| | Kreis |\n| doppelt so schnell | [[+]] doppelt so groß |\n| doppeltes Feld | [[+]] halb so groß |\n\nSchneller wird es nie: Die Kraft steht immer **quer** zur Bewegung.\n\n[[Klick]]\n\nDie Lorentzkraft ist hier die Zentripetalkraft:\n\n~ Q · v · B = [[m · v² | r]]  | · r\n~ Q · v · B · r = m · v²  | : (Q · v · B)\n~ r = [[m · v | Q · B]]\n\n[[Klick]]\n\n> **Lorentzkraft auf ein Teilchen** quer zum Feld:\n> ~ F = Q · v · B\n> ~ r = [[m · v | Q · B]]\n> **In Worten:** Doppelte Geschwindigkeit: doppelte Kraft und doppelter Radius. Doppeltes Feld: halber Radius.\n\n[[Klick]]\n\n**CERN:** Ein Proton fliegt fast mit Lichtgeschwindigkeit durch 8,3 T.\n\n~ F = 1,6 · 10⁻¹⁹ · 3 · 10⁸ · 8,3 [[+]] = 4 · 10⁻¹⁰ N\n\nFür ein Proton ist das riesig. Nur so bleibt es auf seiner 27 km langen Runde."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Lorentzkraft",
    "aufgaben": [
     "ph2-em-kraft-tab",
     "ph2-em-uvw-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Vom Kopfhörer bis zum Polarlicht",
    "text": "**Wo arbeitet die Lorentzkraft?**\n\n[[Klick]]\n\n| Gerät | Was passiert? |\n| Kopfhörer | [[+]] Spule im Magnetfeld zittert im Takt der Musik |\n| Elektro­motor | [[+]] Spule dreht sich; Strom wird jede halbe Drehung umgepolt |\n| Teilchenbeschleuniger | [[+]] Magnete halten die Protonen auf der Kreisbahn |\n| Massen­spektro­meter | [[+]] schwere Ionen fliegen größere Kreise |\n\n[[Klick]]\n\n**Polarlicht über Österreich, 11. Mai 2024:** Der Himmel leuchtete auch bei uns rot.\n\n| Schritt | Was passiert? |\n| 1. Sonnensturm | [[+]] Die Sonne schleudert geladene Teilchen weg. |\n| 2. Erdfeld | [[+]] Die Lorentz­kraft wickelt sie um die Feldlinien. |\n| 3. Van-Allen-Gürtel | [[+]] Viele bleiben dort gefangen. |\n| 4. Pole | [[+]] Andere rutschen entlang der Linien in die Luft. |\n| 5. Leuchten | [[+]] Sauer­stoff leuchtet grün und rot, Stickstoff blau. |\n\nDas passiert in 100 bis 300 km Höhe. Je stärker der Sturm, desto weiter südlich sieht man es.\n\n[[Klick]]\n\n**Mini-Experiment:** Halte eine Kompass-App an dein Ladekabel und an einen Kopfhörer. Wie viele µT liest du ab?"
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Magnete | N und S, keine einzelnen Pole; Elementar­magnete geordnet |\n> | Feldlinien | geschlossen, außen von N nach S |\n> | Erdfeld | magnetischer Südpol im Norden, rund 50 µT |\n> | gerader Draht | B = [[μ₀ | 2π]] · [[I | r]]; Kreise, Rechte-Faust-Regel |\n> | Spule | B = μᵣ · μ₀ · I · [[N | l]]; Eisenkern verstärkt |\n> | Lorentz­kraft | F = B · I · l und F = Q · v · B; UVW-Regel |\n> | Kreisbahn | r = [[m · v | Q · B]] |\n\n**Rückblick:** Welcher magnetische Pol liegt im Norden? Erkläre in einem Satz, warum es so sein muss.\n\n**Weiter:** Strom macht ein Magnetfeld. Macht ein Magnetfeld auch Strom? [[Lernpfad: Induktion, Generator und Stromnetz]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph2-em-st-kompass-mc",
     "ph2-em-st-luecke",
     "ph2-em-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph2-induktion",
  "m": 2,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Induktion, Generator und Stromnetz",
  "beschr": "Magnet und Spule, bewegter Leiter, magnetischer Fluss, Lenzsche Regel am Kupferrohr, Generator und Wechselspannung, Hochspannung und Transformator, Gefahr Strom und FI-Schalter. Etwa 55 Minuten.",
  "thema": "Elektromagnetismus",
  "schritte": [
   {
    "typ": "text",
    "titel": "Macht ein Magnetfeld Strom?",
    "text": "**Ein starker Magnet liegt ruhig in einer Spule. Zeigt das Voltmeter etwas an?** Was glaubst du?\n\n[[Animation magnetspule]]\n\n[[Klick]]\n\n| Magnet | Spannung |\n| liegt still | [[+]] keine |\n| fährt langsam hinein | [[+]] klein |\n| fährt schnell hinein | [[+]] groß |\n| fährt heraus | [[+]] andere Richtung |\n\n[[Klick]]\n\nDas fand Michael Faraday 1831, nach zehn Jahren Suche.\n\n> **Induktion:** In einer Spule entsteht Spannung, **solange sich das Magnetfeld in ihr ändert**. Schnellere Änderung, stärkeres Feld, mehr Windungen: mehr Spannung.\n\n[[Klick]]\n\nOb sich der Magnet bewegt oder die Spule, ist egal.\n\n[[Klick]]\n\n**Mini-Experiment:** Schüttel-Taschenlampe: Ein Magnet rutscht durch eine Spule. Siehst du ihn?"
   },
   {
    "typ": "text",
    "titel": "Eine Stange wird zur Batterie",
    "text": "**Eine Metallstange fährt quer durch ein Magnetfeld. Was machen ihre freien Elektronen?**\n\n[[Animation stangefaehrt]]\n\n[[Klick]]\n\n| Tempo | Spannung |\n| 0 m/s | [[+]] 0 V |\n| 1 m/s | [[+]] 0,1 V |\n| 2 m/s | [[+]] 0,2 V |\n| 4 m/s | [[+]] 0,4 V |\n\n[[Klick]]\n\nDie Lorentzkraft schiebt die Elektronen an ein Ende. Dort ist Minus, am anderen Ende Plus.\n\n[[Klick]]\n\n**Zahlenbeispiel:**\n\n~ B = 0,5 T\n~ l = 0,2 m\n~ v = 4 m/s\n~ U = B · l · v [[+]] = 0,5 · 0,2 · 4 [[+]] = 0,4 V\n\n[[Klick]]\n\n> **Bewegter Leiter** quer zum Feld:\n> ~ U = B · l · v\n> **In Worten:** Doppeltes Feld, doppelte Länge oder doppelte Geschwindigkeit: jedes Mal die doppelte Spannung.\n\n[[Klick]]\n\n**Flugzeug im Erdfeld:** 60 m Spannweite, 250 m/s.\n\n~ U = 4 · 10⁻⁵ · 60 · 250 [[+]] = 0,6 V\n\nSo viel liegt zwischen den Flügelspitzen. Eine Lampe bringt das nicht zum Leuchten."
   },
   {
    "typ": "text",
    "titel": "Der magnetische Fluss",
    "text": "**Warum gibt es in der Spule nur bei einer Änderung Spannung?**\n\n[[Klick]]\n\nZähle die Feldlinien, die durch die Spule gehen. Diese Zahl nennt man den **magnetischen Fluss** Φ („Phi“).\n\n[[Klick]]\n\n| | Fluss Φ | Spannung |\n| Magnet kommt | [[+]] wird größer | [[+]] ja |\n| Magnet liegt still | [[+]] bleibt gleich | [[+]] nein |\n| Magnet geht | [[+]] wird kleiner | [[+]] ja, umgekehrt |\n\n[[Klick]]\n\n**Zahlenbeispiel:** Spule mit 100 Windungen. Der Fluss steigt in 0,5 s von 1 mWb auf 3 mWb.\n\n~ ΔΦ = 3 mWb − 1 mWb [[+]] = 2 mWb = 0,002 Vs\n~ Δt = 0,5 s\n~ U = N · [[ΔΦ | Δt]] [[+]] = 100 · [[0,002 | 0,5]] [[+]] = 0,4 V\n\n[[Klick]]\n\n> **Induktionsgesetz:**\n> ~ U = −N · [[ΔΦ | Δt]]\n> | Zeichen | Bedeutung | Einheit |\n> | U | induzierte Spannung | [U] = 1 V |\n> | N | Zahl der Windungen | keine |\n> | ΔΦ | Änderung des magnetischen Flusses | [ΔΦ] = 1 V · s = 1 Wb (Weber) |\n> | Δt | dafür gebrauchte Zeit | [Δt] = 1 s |\n> Das Minus steht für die Richtung. Mehr dazu im nächsten Schritt.\n> **In Worten:** Gleiche Änderung des Flusses in der halben Zeit: doppelte Spannung. Doppelt so viele Windungen: auch doppelte Spannung."
   },
   {
    "typ": "text",
    "titel": "Bremsen ohne Berührung",
    "text": "**Ein Magnet fällt durch ein Plastikrohr und einer durch ein Kupferrohr. Kupfer ist nicht magnetisch. Welcher ist zuerst unten?** Was glaubst du?\n\n[[Animation kupferrohr]]\n\n[[Klick]]\n\n| Rohr | Fallzeit |\n| Plastik | [[+]] 0,45 s |\n| Kupfer | [[+]] 4,9 s |\n\nDer fallende Magnet induziert Ströme im Kupfer. Die sind selbst Magnete und halten ihn auf.\n\n[[Klick]]\n\n> **Lenzsche Regel:** Der Induktionsstrom wirkt immer seiner **Ursache entgegen**.\n\nDas muss so sein: Elektrische Energie gibt es nicht gratis. Ein Generator geht schwerer, sobald man eine Lampe anschließt.\n\n[[Klick]]\n\n| Anwendung | Was passiert? |\n| Wirbelstrom­bremse | [[+]] Freifallturm, ICE: Magnete bremsen ohne Abrieb |\n| Induktions­herd | [[+]] Ströme im Topfboden machen den Topf heiß |\n| Mikrofon | [[+]] Schall bewegt eine Spule, es entsteht Spannung |\n| Trafo | [[+]] dünne Bleche verhindern störende Ringströme |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Induktion",
    "aufgaben": [
     "ph2-in-fluss-tab",
     "ed-lenz"
    ]
   },
   {
    "typ": "text",
    "titel": "Der Generator",
    "text": "**Eine Spule dreht sich im Magnetfeld. Welche Spannung entsteht?**\n\n[[Animation sinusdreh]]\n\n[[Klick]]\n\n[[Bild ph-spullage]]\n\n| Seiten der Spule | Spannung |\n| quer zu den Linien | [[+]] am größten |\n| entlang der Linien | [[+]] null |\n| nach einer halben Drehung | [[+]] andere Richtung |\n\n[[Klick]]\n\n> **Wechselspannung:** U schwingt wie ein Sinus.\n> ~ U(t) = U_s · sin(ω · t)\n> ~ U_s = N · B · A · ω  mit  ω = 2π · f\n> **In Worten:** Doppelt so schnell gedreht: doppelte Frequenz **und** doppelte Spannung.\n\n[[Klick]]\n\n**Steckdose:**\n\n| Größe | Wert |\n| Frequenz f | [[+]] 50 Hz |\n| Periodendauer T = [[1 | f]] | [[+]] 20 ms |\n| Spitze U_s | [[+]] 325 V |\n| wirkt wie Gleichspannung (Effektivwert) | [[+]] 230 V |\n\n[[Klick]]\n\n> | | Motor | Generator |\n> | hinein | elektrische Energie | Bewegung |\n> | heraus | Bewegung | elektrische Energie |\n> | Physik | Lorentz­kraft | Induktion |\n\nDer Aufbau ist derselbe. Das E-Bike nutzt beides: Bergab wird der Motor zum Generator."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Wechselspannung",
    "aufgaben": [
     "sn-netz-graph",
     "ph2-in-dynamo-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Warum 380 000 Volt?",
    "text": "**Vom Kraftwerk in die Steckdose:** Wozu hat die Freileitung eine so gefährlich hohe Spannung?\n\n[[Klick]]\n\n[[Bild ph-stromnetz]]\n\n[[Klick]]\n\nDie Leitung hat einen Widerstand und wird warm. Diese Leistung ist verloren:\n\n~ P_V = R · I²\n\n[[Klick]]\n\n**Zahlenbeispiel:** 1 MW durch eine Leitung mit 10 Ω.\n\n| | mit 10 kV | mit 100 kV |\n| Strom I = [[P | U]] | [[+]] 100 A | [[+]] 10 A |\n| Verlust R · I² | [[+]] 100 000 W | [[+]] 1000 W |\n| in Prozent | [[+]] 10 % | [[+]] 0,1 % |\n\nZehnfache Spannung, ein **Hundertstel** Verlust.\n\n[[Klick]]\n\n> **Transformator:** ändert Wechselspannungen durch Induktion.\n> [[Skizze ph-trafo]]\n> ~ [[U₁ | U₂]] = [[N₁ | N₂]]\n> **In Worten:** Die Seite mit mehr Windungen hat die größere Spannung: doppelt so viele Windungen, doppelte Spannung.\n\n[[Klick]]\n\n**Drehstrom:** Drei Spulen im Generator, um 120° versetzt, liefern drei Leitungen (Phasen).\n\n| Anschluss | Spannung |\n| Phase gegen Neutralleiter: Steckdose | [[+]] 230 V |\n| Phase gegen Phase: Herd, Wallbox | [[+]] 400 V |"
   },
   {
    "typ": "text",
    "titel": "Gefahr Strom",
    "text": "**Was ist gefährlich, die Spannung oder der Strom?** Was glaubst du?\n\n[[Klick]]\n\nDer Strom durch den Körper. Der Körper hat etwa 1000 Ω.\n\n~ I = [[U | R]] [[+]] = [[230 V | 1000 Ω]] [[+]] = 0,23 A [[+]] = 230 mA\n\n[[Klick]]\n\n| Strom durch den Körper | Wirkung |\n| 1 mA | [[+]] Kribbeln |\n| 10 mA | [[+]] Muskel­krampf, Loslassen geht nicht |\n| ab 30 mA | [[+]] Lebensgefahr, Herzkammer­flimmern |\n\n[[Klick]]\n\n**Der FI-Schalter rettet Leben:** Er vergleicht, ob alles zurückkommt.\n\n[[Bild ph-fi]]\n\n| Schutz | schützt |\n| Sicherung (16 A) | [[+]] die **Leitung** vor Überhitzung |\n| FI-Schalter (30 mA) | [[+]] den **Menschen** |\n| Schutz­leiter (gelb-grün) | [[+]] leitet Strom vom Gehäuse zur Erde |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 3: Stromnetz und Sicherheit",
    "aufgaben": [
     "ph2-in-verlust-tab",
     "sn-fi"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Induktion | Spannung nur, solange sich das Feld ändert; U = −N · [[ΔΦ | Δt]] |\n> | bewegter Leiter | U = B · l · v |\n> | Lenz | Induktions­strom wirkt der Ursache entgegen |\n> | Generator | U(t) = U_s · sin(ω · t); 50 Hz, 20 ms, 230 V |\n> | Hoch­spannung | kleiner Strom, wenig Verlust: P_V = R · I² |\n> | Transformator | [[U₁ | U₂]] = [[N₁ | N₂]], nur Wechsel­strom |\n> | Sicherheit | ab 30 mA gefährlich; FI schützt Menschen, Sicherung schützt Leitungen |\n\n**Rückblick:** Der ruhende Magnet in der Spule: Welches Wort im Merksatz ist das wichtigste?\n\n**Weiter:** Ein schwingender Strom macht ein schwingendes Feld, und das löst sich vom Draht: [[Lernpfad: Elektromagnetische Wellen und das Spektrum]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph2-in-koerper-mc",
     "ph2-in-st-luecke",
     "ph2-in-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph2-spektrum",
  "m": 2,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Elektromagnetische Wellen und das Spektrum",
  "beschr": "Licht braucht kein Medium: Maxwell in Worten, c = λ·f, eine Reise durch das Spektrum über 20 Zehnerpotenzen, Photonenenergie und Wirkungen (Erwärmung, photochemisch, ionisierend), Linienspektren und die Entdeckung des Heliums, Stellung nehmen zu 5G. Etwa 50 Minuten.",
  "thema": "Elektromagnetische Wellen",
  "schritte": [
   {
    "typ": "text",
    "titel": "Braucht Licht ein Medium?",
    "text": "**Was glaubst du?** Im Weltall hört man keinen Schall. Aber das Licht der Sonne kommt durch 150 Millionen Kilometer leeren Raum zu uns. Was schwingt da eigentlich?\n\n[[Animation funkwelle]]\n\n[[Klick]]\n\nEs schwingen **Felder**. Das ist Induktion, nur ohne Draht: Ändert sich das elektrische Feld, entsteht ein Magnetfeld. Ändert sich das Magnetfeld, entsteht ein elektrisches Feld. So trägt sich die Welle selbst, ganz ohne Medium.\n\n| Maxwell in Worten (um 1860) | erzeugt |\n| ruhende Ladung | [[+]] elektrisches Feld |\n| bewegte Ladung (Strom) | [[+]] Magnetfeld |\n| Magnetfeld, das sich ändert | [[+]] elektrisches Feld |\n| elektrisches Feld, das sich ändert | [[+]] Magnetfeld |\n\n> **Elektromagnetische Welle**\n> [[Skizze ph-emwelle]]\n> E-Feld und B-Feld schwingen **quer** zur Ausbreitung (Transversalwelle) und senkrecht zueinander. Sie brauchen **kein Medium**.\n> Sie entstehen, wenn Ladungen **beschleunigt** werden.\n\n**Mini-Experiment:** Handy in Alufolie einwickeln und anrufen. Die Welle kommt nicht durch (Faraday-Käfig)."
   },
   {
    "typ": "text",
    "titel": "Wie lang ist eine Radiowelle?",
    "text": "**Der Sender aus der Animation strahlt mit 100 MHz.** In 1 Sekunde verlassen 100 Millionen Wellen die Antenne, und die erste ist dann schon 300 000 km weit weg.\n\n[[Bild ph-emwelle]]\n\n~ c = 3 · 10⁸ m/s\n~ f = 100 MHz = 10⁸ Hz\n~ λ = [[c | f]] [[+]] = [[3 · 10⁸ | 10⁸]] [[+]] = 3 m\n\n[[Klick]]\n\n| Frequenz | Wellen­länge |\n| 100 MHz | 3 m |\n| 200 MHz | [[+]] 1,5 m |\n| 1000 MHz = 1 GHz | [[+]] 0,3 m = 30 cm |\n\nDoppelte Frequenz, halbe Wellenlänge. Das Produkt bleibt immer gleich.\n\n[[Klick]]\n\n> **Wellengleichung**\n> ~ c = λ · f\n> Im Vakuum sind **alle** elektromagnetischen Wellen gleich schnell:\n> ~ c = 3 · 10⁸ m/s\n> **In Worten:** Doppelte Frequenz: halbe Wellenlänge.\n\n**In Glas und Wasser ist Licht langsamer:**\n\n~ c_Wasser = [[c | n]] [[+]] = [[3 · 10⁸ | 1,33]] [[+]] = 2,26 · 10⁸ m/s\n\nn heißt Brechzahl (Wasser 1,33, Glas 1,5). Darum sieht der Strohhalm im Wasserglas geknickt aus."
   },
   {
    "typ": "text",
    "titel": "Eine Reise durch das Spektrum",
    "text": "**Vom Stromnetz bis zur Gammastrahlung ist alles dieselbe Art von Welle.** Nur Wellenlänge und Frequenz sind verschieden. Was kommt nach dem Infrarot?\n\n[[Animation spektrumreise]]\n\n[[Klick]]\n\n| Strahlung | Entste­hung | Beispiel |\n| Radio­wellen | Elektronen schwingen in der Antenne | [[+]] UKW, DAB+, Fernsehen |\n| Mikro­wellen | Antenne, Magnetron | [[+]] WLAN, Handy, Radar, GPS |\n| Infrarot (IR) | jeder warme Körper | [[+]] Wärmebild, Fern­bedienung |\n| Licht, 750 bis 380 nm | Elektronen springen im Atom | [[+]] rot (750) bis violett (380) |\n| Ultraviolett (UV) | Sonne, Gas­entladung | [[+]] Bräunung, Sonnenbrand |\n| Röntgen | schnelle Elektronen werden gebremst | [[+]] Knochen, Flughafen |\n| Gamma | Atomkern | [[+]] Zerfall, Weltall |\n\n**Mikrowellenherd:** Wassermoleküle sind Dipole. Das Feld (2,45 GHz) dreht sie hin und her, sie stoßen ihre Nachbarn an, das Essen wird warm. Das ist **keine Resonanz**, sonst würde nur die oberste Schicht heiß."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Spektrum und Wellengleichung",
    "aufgaben": [
     "ph2-ew-lies-tab",
     "em-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Photonen: Warum UV gefährlich ist und Radio nicht",
    "text": "**Licht kommt in Portionen, den Photonen.** Um ein Elektron aus einem Atom zu werfen, braucht man etwa 10 eV. Schaffen das viele schwache Photonen gemeinsam?\n\n[[Animation photonenstoss]]\n\n[[Klick]]\n\nNein. Ein Elektron nimmt immer nur **ein** Photon auf. Es zählt nicht, wie viele kommen, sondern wie stark jedes einzelne ist.\n\n[[Klick]]\n\n**Wie viel Energie hat ein rotes Photon?**\n\n~ h = 6,63 · 10⁻³⁴ J·s\n~ λ = 700 nm = 7 · 10⁻⁷ m\n~ f = [[c | λ]] [[+]] = [[3 · 10⁸ | 7 · 10⁻⁷]] [[+]] = 4,3 · 10¹⁴ Hz\n~ E = h · f [[+]] = 6,63 · 10⁻³⁴ · 4,3 · 10¹⁴ [[+]] = 2,8 · 10⁻¹⁹ J\n~ E = [[2,8 · 10⁻¹⁹ | 1,6 · 10⁻¹⁹]] eV [[+]] = 1,8 eV\n\n> **Energie eines Photons**\n> ~ E = h · f   E = [[h · c | λ]]\n> | Zeichen | Bedeutung | Einheit |\n> | E | Energie des Photons | [E] = 1 J, oft 1 eV = 1,6 · 10⁻¹⁹ J |\n> | h | Planck’sche Konstante, 6,63 · 10⁻³⁴ | [h] = 1 J · s |\n> | f | Frequenz | [f] = 1 Hz |\n> **In Worten:** Doppelte Frequenz: doppelte Energie. Doppelte Wellenlänge: halbe Energie."
   },
   {
    "typ": "text",
    "titel": "Was Strahlung im Körper macht",
    "text": "**Drei Stufen der Wirkung.** Wo auf der Skala liegt dein Handy?\n\n[[Bild ph-wirkung]]\n\n| Strahlung | ein Photon |\n| Handy, 2 GHz | [[+]] 8 µeV |\n| rotes Licht | [[+]] 1,8 eV |\n| Röntgen, 0,1 nm | [[+]] 12 400 eV |\n\n[[Klick]]\n\n| Wirkung | was passiert | Strahlung |\n| Erwärmung | Moleküle wackeln stärker | [[+]] Radio, Mikro­wellen, Infrarot |\n| photo­chemisch | Moleküle verändern sich: Sehen, Photo­synthese, Sonnenbrand | [[+]] Licht, UV-A, UV-B |\n| ionisie­rend | Elektronen fliegen heraus, Krebsrisiko | [[+]] hartes UV, Röntgen, Gamma |\n\n**Stellung nehmen:** „5G grillt unsere Zellen wie eine Mikrowelle!“ Vergleiche zuerst die Energie eines Photons (8 µeV gegen 10 eV), dann die Leistung (Handy höchstens 2 W, Herd 800 W im geschlossenen Metallkasten). Was ist nachgewiesen, was nicht?"
   },
   {
    "typ": "text",
    "titel": "Linien: der Fingerabdruck der Atome",
    "text": "**Eine Prise Kochsalz in der Gasflamme:** Die blaue Flamme wird knallgelb. Woher kommt genau diese Farbe?\n\n[[Animation flammenfarbe]]\n\n[[Klick]]\n\nNach Bohr haben Elektronen im Atom nur bestimmte **Energiestufen**. Im Natrium ist der Sprung 2,1 eV hoch.\n\n~ ΔE = 2,1 eV [[+]] = 2,1 · 1,6 · 10⁻¹⁹ J [[+]] = 3,36 · 10⁻¹⁹ J\n~ f = [[ΔE | h]] [[+]] = [[3,36 · 10⁻¹⁹ | 6,63 · 10⁻³⁴]] [[+]] = 5,07 · 10¹⁴ Hz\n~ λ = [[c | f]] [[+]] = [[3 · 10⁸ | 5,07 · 10¹⁴]] [[+]] = 5,9 · 10⁻⁷ m [[+]] = 590 nm\n\nDas ist genau das Gelb der alten Straßenlampen.\n\n> **Bohr’sche Frequenzbedingung**\n> [[Skizze ph-sprung]]\n> ~ ΔE = h · f\n> Umgekehrt kann ein Atom nur Photonen mit genau passender Energie **schlucken** (Absorption).\n> **In Worten:** Doppelter Energieunterschied im Atom: doppelte Frequenz des Lichts."
   },
   {
    "typ": "text",
    "titel": "Ein Element aus dem Himmel",
    "text": "**Jedes Element hat sein eigenes Linienmuster.** Wo die hellen Linien des Gases sind, fehlen die Farben, wenn weißes Licht hindurchgeht.\n\n[[Bild ph-spektren]]\n\n| Spektrum | Entste­hung |\n| kontinu­ierlich | [[+]] glühender Körper |\n| Emission, helle Linien | [[+]] leuchtendes Gas |\n| Absorption, dunkle Linien | [[+]] weißes Licht durch kühleres Gas |\n\n[[Klick]]\n\n**Im Sonnenlicht fehlen viele schmale Farben** (Fraunhofer-Linien), weil die kühlere Gashülle der Sonne sie schluckt. 1868 fand man dort eine gelbe Linie, die zu keinem bekannten Stoff passte. Man nannte das neue Element nach der Sonne (griechisch helios) **Helium**. Erst 27 Jahre später fand man es auf der Erde.\n\n**Mini-Experiment:** Schau schräg über eine CD auf eine Energiesparlampe: einzelne Farben. Bei einer Kerze: ein durchgehender Regenbogen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Photonen und Spektren",
    "aufgaben": [
     "ph2-ew-stufen-tab",
     "ph2-ew-wirkung-zuord"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | EM-Welle | schwingende E- und B-Felder, transversal, kein Medium |\n> | Wellen­gleichung | c = λ · f mit c = 3 · 10⁸ m/s |\n> | Spektrum | Radio, Mikro­wellen, Infrarot, Licht (750 bis 380 nm), UV, Röntgen, Gamma |\n> | Photon | E = h · f, ionisie­rend ab etwa 10 eV |\n> | Linien | ΔE = h · f, helle Linien (Emission), dunkle Linien (Absorption) |\n\n**Rückblick:** Braucht Licht ein Medium? Was schwingt, und warum kann Schall das nicht?\n\n**Weiter:** Streifen, Filter und glühende Körper: [[Lernpfad: Licht als Welle und Wärmestrahlung]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph2-ew-st-quecksilber-tab",
     "ph2-ew-st-luecke",
     "ph2-ew-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph2-licht",
  "m": 2,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Licht als Welle und Wärmestrahlung",
  "beschr": "Kohärenz, Beugung und Interferenz, Wellenlänge am Gitter messen, Polarisation und LCD, Strahlungskurven mit Wien und Stefan-Boltzmann, Sterntemperaturen, Strahlungsbilanz der Erde und Treibhauseffekt, Stellung nehmen zu CO₂. Etwa 65 Minuten.",
  "thema": "Elektromagnetische Wellen",
  "schritte": [
   {
    "typ": "text",
    "titel": "Zwei Lampen, dunkle Streifen?",
    "text": "**Was glaubst du?** Zwei Taschenlampen leuchten auf dieselbe Wand. Wellen können einander auslöschen. Siehst du dunkle Streifen?\n\n[[Klick]]\n\nNein. In einer Lampe senden Milliarden Atome, jedes wann es will. Für Streifen müssen die Wellen im **gleichen Takt** schwingen: Das Licht muss **kohärent** sein, wie beim Laser.\n\n[[Klick]]\n\n> **Interferenz: Wellen überlagern sich**\n> [[Skizze ph-ueberlag]]\n> **Verstärkung** bei einem Gangunterschied von 0, λ, 2λ, …\n> **Auslöschung** bei einem Gangunterschied von ½ λ, 1½ λ, …\n\nSo arbeitet auch der Kopfhörer mit Antischall.\n\n[[Klick]]\n\n> **Beugung (Huygens)**\n> [[Skizze ph-beugung]]\n> Jeder Punkt einer Welle ist Ausgangspunkt einer neuen kleinen Welle. Je schmaler der Spalt, desto weiter läuft das Licht **in den Schatten** hinein.\n\n| Modell | erklärt |\n| Teilchen (Newton) | [[+]] Schatten, Spiegelung |\n| Welle (Huygens) | [[+]] Brechung, Beugung, Interfe­renz, Polari­sation |\n\n**Mini-Experiment:** Halte zwei Finger ganz eng vor eine helle Lampe und schau durch den Spalt: dunkle Linien!"
   },
   {
    "typ": "text",
    "titel": "Zwei Spalte, viele Streifen",
    "text": "**Thomas Young, 1802:** Er schickt Licht durch zwei enge Spalte. Am Schirm sieht er nicht zwei helle Streifen, sondern viele. Warum?\n\n[[Animation gangunterschied]]\n\n[[Klick]]\n\n| Gang­unterschied | im Punkt P |\n| 0 | hell (Mitte) |\n| ½ λ | [[+]] dunkel |\n| λ | [[+]] hell |\n| 1½ λ | [[+]] dunkel |\n| 2 λ | [[+]] hell |\n\nMit Teilchen kann man das nicht erklären: Licht plus Licht gibt an manchen Stellen **dunkel**. Das können nur Wellen.\n\nEin **Gitter** hat statt zwei Spalten viele hundert. Die hellen Stellen werden dadurch schmal und scharf."
   },
   {
    "typ": "text",
    "titel": "Die Wellenlänge von Licht messen",
    "text": "**Mit einem Maßband kann man die Wellenlänge von Licht messen.** Der Trick: Im Bild steckt derselbe Winkel α zweimal.\n\n[[Bild ph-doppelspalt]]\n\n~ sin α = [[λ | a]]\n~ tan α = [[b | L]]\n\nBei kleinen Winkeln sind sin α und tan α fast gleich:\n\n~ [[λ | a]] = [[b | L]]  | · a\n~ λ = [[a · b | L]]\n\n[[Klick]]\n\n**Grüner Laserpointer** an einem Gitter mit 80 Linien pro mm:\n\n~ a = [[1 mm | 80]] [[+]] = 0,0125 mm [[+]] = 1,25 · 10⁻⁵ m\n~ L = 1,5 m\n~ b = 6,4 cm = 0,064 m\n~ λ = [[a · b | L]] [[+]] = [[1,25 · 10⁻⁵ · 0,064 | 1,5]] [[+]] = 5,33 · 10⁻⁷ m [[+]] = 533 nm\n\n> **Doppelspalt und Gitter** (erste helle Stelle neben der Mitte)\n> ~ λ = [[a · b | L]]\n> a Abstand der Spalte, b Abstand von der Mitte, L Abstand zum Schirm. **Alles in Meter!**\n> **In Worten:** Doppelte Wellenlänge: Die helle Stelle liegt doppelt so weit von der Mitte weg.\n\n[[Klick]]\n\n| Änderung | Streifen |\n| Rot statt Grün | [[+]] weiter auseinander (λ größer) |\n| mehr Linien pro mm | [[+]] weiter auseinander (a kleiner) |\n| weißes Licht | [[+]] Regenbogen, nur die Mitte bleibt weiß |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Interferenz am Gitter",
    "aufgaben": [
     "ph2-lw-schirm-tab",
     "ph2-lw-gitter-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Polarisation: Licht durch den Lattenzaun",
    "text": "**Eine Seilwelle kommt durch einen senkrechten Lattenzaun nur, wenn sie senkrecht schwingt.** Geht das auch mit Licht? Dreh das zweite Filter!\n\n[[Animation polfilter]]\n\n[[Klick]]\n\n| Winkel zwischen den Filtern | Helligkeit |\n| 0° | 100 % |\n| 45° | [[+]] 50 % |\n| 90° (gekreuzt) | [[+]] 0 % |\n\n> **Polarisation**\n> Normales Licht schwingt in allen Richtungen quer zum Strahl. Ein **Polarisationsfilter** lässt nur **eine** Richtung durch. Gekreuzte Filter sperren alles.\n> Das beweist: Licht ist eine **Transversalwelle**. Schall (longitudinal) lässt sich nicht polarisieren."
   },
   {
    "typ": "text",
    "titel": "Polarisiertes Licht im Alltag",
    "text": "**Warum tragen viele beim Autofahren und Fischen eine Polbrille?**\n\n[[Bild ph-polbrille]]\n\nLicht, das an Wasser, Glas oder einer nassen Straße gespiegelt wird, ist **waagrecht** polarisiert (beim Brewster-Winkel ganz). Die Brille lässt nur senkrecht schwingendes Licht durch, die Blendung ist weg.\n\n[[Klick]]\n\n**Zucker dreht Licht.** Quarz und Zuckerlösung drehen die Schwingungsrichtung (**optische Aktivität**). Je mehr Zucker, desto größer der Winkel. So misst man den Zuckergehalt.\n\n**Dein Bildschirm (LCD)** nützt beides, schau dir in der Animation oben „LCD-Pixel“ an:\n\n| Spannung am Flüssigkristall | Licht | Pixel |\n| aus | [[+]] wird um 90° gedreht, passt durch Filter 2 | [[+]] hell |\n| ein | [[+]] wird nicht gedreht | [[+]] dunkel |\n\nRote, grüne und blaue Pixel mischen alle Farben.\n\n**Mini-Experiment:** Halte eine Polbrille vor den Laptop und dreh sie: Der Bildschirm wird schwarz. Mit einem Stück Klarsichtfolie dazwischen gibt es bunte Muster."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Polarisation",
    "aufgaben": [
     "ph2-lw-polfilter-mc",
     "ph2-lw-zucker-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Jeder Körper strahlt",
    "text": "**Ein Tisch strahlt, eine Glühbirne strahlt, die Sonne strahlt.** Warum sehen wir nur zwei davon im Dunkeln leuchten?\n\n[[Animation gluehkurve]]\n\n[[Klick]]\n\n| T | λ_max | λ_max · T |\n| 1450 K | 2000 nm | 2,9 · 10⁻³ K·m |\n| 2900 K | [[+]] 1000 nm | [[+]] 2,9 · 10⁻³ K·m |\n| 5800 K | [[+]] 500 nm | [[+]] 2,9 · 10⁻³ K·m |\n\nDoppelte Temperatur, halbe Wellenlänge. Das Produkt ist immer gleich.\n\n> **Wien’sches Verschiebungsgesetz**\n> [[Skizze ph-mb-wien]]\n> ~ λ_max = [[b | T]]\n> mit b = 2,9 · 10⁻³ K·m.\n> **In Worten:** Doppelte Temperatur (in Kelvin): Das Maximum liegt bei der halben Wellenlänge.\n\n[[Klick]]\n\n**Wie heiß ist der rötliche Stern Aldebaran?** Er strahlt bei 750 nm am stärksten.\n\n~ λ_max = 750 nm = 7,5 · 10⁻⁷ m\n~ T = [[b | λ_max]] [[+]] = [[2,9 · 10⁻³ | 7,5 · 10⁻⁷]] [[+]] = 3870 K\n\nKühler als die Sonne. Genauso misst das Ohrthermometer Fieber: Es berührt nichts, es misst nur die Wärmestrahlung."
   },
   {
    "typ": "text",
    "titel": "Doppelt so heiß, wie viel mehr?",
    "text": "**Was glaubst du?** Ein Körper wird von 300 K auf 600 K erhitzt. Strahlt er doppelt, viermal oder sechzehnmal so stark?\n\n[[Klick]]\n\n> **Stefan-Boltzmann-Gesetz**\n> [[Skizze ph-mal16]]\n> ~ P = σ · A · T⁴\n> mit σ = 5,67 · 10⁻⁸ W/(m²·K⁴), A Oberfläche, **T in Kelvin**.\n> **In Worten:** Doppelte Oberfläche: doppelte Leistung. Mit der Temperatur wächst die Leistung hoch 4.\n\n2⁴ = 16, also sechzehnmal so stark.\n\n[[Klick]]\n\n**Wie viel strahlst du ab?** Deine Haut strahlt hinaus, die Wände strahlen zurück:\n\n~ T_Haut = 33 °C = 306 K\n~ T_Raum = 20 °C = 293 K\n~ A = 1,4 m²\n~ P = σ · A · (T_Haut⁴ − T_Raum⁴)\n~ P = 5,67 · 10⁻⁸ · 1,4 · (306⁴ − 293⁴) W [[+]] = 111 W\n\nSo viel wie eine alte Glühbirne. Darum friert man ohne Kleidung schon bei 20 °C.\n\n| Körper | λ_max | sichtbar? |\n| Tisch, 300 K | [[+]] rund 10 µm | [[+]] nein, nur Infrarot |\n| Glühfaden, 2800 K | [[+]] rund 1000 nm | [[+]] wenig, fast alles Infrarot |\n| Sonne, 5800 K | [[+]] 500 nm | [[+]] ja, Maximum im Sichtbaren |\n| Rigel, 12 000 K | [[+]] 240 nm | [[+]] ja, bläulich, viel UV |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 3: Strahlungsgesetze",
    "aufgaben": [
     "ph2-lw-planck-tab",
     "ph2-lw-schmied-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Der Treibhauseffekt",
    "text": "**Die Erde nimmt Sonnenlicht auf und strahlt Infrarot ab.** Im Gleichgewicht ist beides gleich viel. Was passiert, wenn Gase in der Luft einen Teil des Infrarots abfangen?\n\n[[Animation treibhausspiel]]\n\n[[Klick]]\n\n| Atmosphäre | Temperatur |\n| ohne Treibhausgase | −18 °C |\n| mit Treibhausgasen | [[+]] +15 °C |\n| doppelt so viel CO₂ | [[+]] rund +18 °C |\n\n> **Treibhauseffekt**\n> Wasserdampf, CO₂ und Methan lassen **Sonnenlicht durch**, schlucken aber **Infrarot** und strahlen einen Teil zurück. Der Boden wird wärmer, bis wieder gleich viel hinausgeht wie hereinkommt.\n> **Natürlich** (33 °C): macht die Erde bewohnbar. **Vom Menschen verstärkt:** macht sie wärmer, als uns lieb ist."
   },
   {
    "typ": "text",
    "titel": "CO₂ auf dem Berg und Methan im Stall",
    "text": "**Seit 1958 misst man auf dem Mauna Loa (Hawaii) das CO₂ in der Luft,** bei uns auch am Sonnblick.\n\n[[Bild ph-co2]]\n\n| Jahr | CO₂ in ppm |\n| vor 1800 | 280 |\n| 1960 | [[+]] 317 |\n| 2000 | [[+]] 370 |\n| 2024 | [[+]] 424 |\n\nppm heißt „Teilchen pro Million Teilchen“. Die Erde ist heute schon mehr als 1 °C wärmer als vor der Industrialisierung.\n\n[[Klick]]\n\n**Die Kuh und das Auto:** 1 kg Methan heizt (über 100 Jahre) wie 28 kg CO₂, 1 kg Lachgas wie 270 kg. Eine Milchkuh rülpst rund 100 kg Methan im Jahr.\n\n~ Kuh = 100 kg · 28 [[+]] = 2800 kg CO₂ im Jahr\n~ Auto = 160 g CO₂ pro km = 0,16 kg pro km\n~ Weg = [[2800 kg | 0,16 kg pro km]] [[+]] = 17 500 km\n\nEine Kuh heizt also ungefähr so stark wie ein Auto, das im Jahr 17 500 km fährt.\n\n**Stellung nehmen:** „CO₂ ist nur 0,04 % der Luft, so wenig kann nichts bewirken.“ Bedenke: Stickstoff und Sauerstoff (99 %) lassen Infrarot einfach durch."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Interfe­renz | kohärentes Licht: Gang­unterschied λ hell, ½ λ dunkel |\n> | Gitter | λ = a · b / L, rot weiter außen als blau |\n> | Polari­sation | nur bei Transversal­wellen, gekreuzte Filter dunkel, LCD |\n> | Wien | λ_max = b / T: doppelte Temperatur, halbe Wellen­länge |\n> | Stefan-Boltzmann | P = σ · A · T⁴: doppelte Temperatur, 16-fache Leistung |\n> | Treibhaus | Sonnenlicht hinein, Infrarot teilweise zurück: +15 °C statt −18 °C |\n\n**Rückblick:** Zurück zu den zwei Taschenlampen: Welches Wort hat gefehlt, damit Streifen entstehen?\n\n**Weiter:** Am Doppelspalt ist Licht eine Welle, am Schirm kommt es als Teilchen an. Das klärt der Lernpfad zur Quantenphysik."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph2-lw-st-laser",
     "ph2-lw-st-treibhaus-mc",
     "ph2-lw-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph2-atom",
  "m": 2,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Quantensprünge und Fotoeffekt",
  "beschr": "Linienspektren und Bohr’sches Atommodell, Energieleiter und Farbe der Quantensprünge, Hallwachs-Versuch, Einsteins Photonen, h · f = W_A + E_kin mit Zahlen und im Diagramm, Solarzelle, LED und Laser, Stellung nehmen zur Dunkelkammer. Etwa 55 Minuten.",
  "thema": "Atom- und Quantenphysik",
  "schritte": [
   {
    "typ": "text",
    "titel": "Warum leuchtet Feuerwerk rot, grün, gelb?",
    "text": "**Was glaubst du?** Eine Glühbirne, eine Neonröhre und eine Natriumlampe: Zerlegt man ihr Licht mit einem Gitter, sehen alle drei Spektren gleich aus, nur verschieden hell. Stimmt das?\n\n[[Animation flammenfarbe]]\n\n[[Klick]]\n\nNein. Die Glühbirne gibt einen lückenlosen Regenbogen. Leuchtende Gase senden nur einzelne **Linien** aus:\n\n| Element | Farbe im Feuerwerk |\n| Strontium | [[+]] rot |\n| Barium | [[+]] grün |\n| Natrium | [[+]] gelb |\n| Kupfer | [[+]] blau |\n\n**Warum nur bestimmte Farben?** Die Antwort steckt im Atom."
   },
   {
    "typ": "text",
    "titel": "Das Atom, das es nicht geben dürfte",
    "text": "**Rutherford 1911:** Das Atom hat einen winzigen positiven Kern, außen sind die Elektronen. Aber ein kreisendes Elektron müsste strahlen und dabei Energie verlieren.\n\n[[Animation quantensprung]]\n\n[[Klick]]\n\nNach der klassischen Physik wäre jedes Atom nach 0,000 000 01 s kaputt. **Bohr** stellte 1913 neue Regeln auf:\n\n> **Bohr’sche Postulate**\n> **1.** Elektronen gibt es nur auf **erlaubten Bahnen**. Dort strahlen sie nicht.\n> **2.** Jede Bahn hat eine feste Energie, ein **Energieniveau** E₁, E₂, E₃ …\n> **3.** Beim **Quantensprung** wird der Unterschied als **Photon** abgegeben oder aufgenommen.\n\nHeute weiß man: Feste Bahnen gibt es nicht. Die Energieniveaus schon, man kann sie messen."
   },
   {
    "typ": "text",
    "titel": "Welche Farbe hat ein Sprung?",
    "text": "**Beim Wasserstoff kennt man die Stufen genau.** Die Energien sind negativ, weil das Elektron gebunden ist. Bei 0 eV ist es frei.\n\n[[Bild ph-termschema]]\n\n**Sprung von Stufe 5 auf Stufe 2:**\n\n~ E₅ = −0,54 eV\n~ E₂ = −3,4 eV\n~ ΔE = −0,54 − (−3,4) [[+]] = 2,86 eV\n\n[[Klick]]\n\n**In Joule umrechnen.** 1 Elektronvolt (eV) sind 1,6 · 10⁻¹⁹ J:\n\n~ ΔE = 2,86 · 1,6 · 10⁻¹⁹ J [[+]] = 4,58 · 10⁻¹⁹ J\n\n**Frequenz und Wellenlänge** des Photons, mit E = h · f:\n\n~ f = [[ΔE | h]] [[+]] = [[4,58 · 10⁻¹⁹ J | 6,63 · 10⁻³⁴ J·s]] [[+]] = 6,9 · 10¹⁴ Hz\n~ λ = [[c | f]] [[+]] = [[3 · 10⁸ m/s | 6,9 · 10¹⁴ Hz]] [[+]] = 434 nm\n\nDas ist die violette Linie.\n\n[[Klick]]\n\n> **Energie des Photons beim Quantensprung**\n> ~ ΔE = h · f = [[h · c | λ]]\n> h = 6,63 · 10⁻³⁴ J·s ist das **Planck’sche Wirkungsquantum**.\n> **In Worten:** Doppelter Energiesprung: halbe Wellenlänge. Große Sprünge geben blaues Licht und UV, kleine rotes Licht und Infrarot.\n\n[[Klick]]\n\n**Schneller geht es** mit h · c = 1240 eV · nm:\n\n~ λ = [[1240 | ΔE]] [[+]] = [[1240 | 2,86]] [[+]] = 434 nm\n\n| Sprung | ΔE in eV | λ in nm | Farbe |\n| 5 → 2 | [[+]] 2,86 | [[+]] 434 | [[+]] violett |\n| 4 → 2 | [[+]] 2,55 | [[+]] 486 | [[+]] blaugrün |\n| 3 → 2 | [[+]] 1,89 | [[+]] 656 | [[+]] rot |\n| 2 → 1 | [[+]] 10,2 | [[+]] 122 | [[+]] UV, unsichtbar |\n\nSichtbare Photonen haben 1,6 eV (rot) bis 3,3 eV (violett).\n\n**Für Interessierte:** Alle Stufen des Wasserstoffs in einer Formel:\n\n~ E_n = −[[13,6 eV | n²]]\n\nDie Linien heißen nach ihren Entdeckern Balmer (auf Stufe 2), Lyman (auf Stufe 1) und Paschen (auf Stufe 3)."
   },
   {
    "typ": "text",
    "titel": "Welches Photon wird geschluckt?",
    "text": "**Jetzt umgekehrt:** Licht trifft auf ein Wasserstoffatom. Reicht es, wenn das Photon genug Energie hat?\n\n[[Animation photonpasst]]\n\n[[Klick]]\n\n| Photon | was passiert |\n| 10,2 eV | [[+]] passt genau von Stufe 1 auf Stufe 2: wird geschluckt |\n| 11 eV | [[+]] passt zu keinem Sprung: geht durch |\n| über 13,6 eV | [[+]] Elektron wird frei (**Ionisation**), der Rest ist Bewegungs­energie |\n\n[[Klick]]\n\nEin Gas schluckt also genau die Farben, die es selbst aussenden kann.\n\n[[Bild ph-spektren]]\n\n| Spektrum | woher |\n| kontinu­ierlich | [[+]] glühende feste Körper, dichte Gase: Glühdraht |\n| Emission, helle Linien | [[+]] leuchtendes dünnes Gas: Neonröhre, Polarlicht |\n| Absorption, dunkle Linien | [[+]] weißes Licht durch kühles Gas: Sonne |\n\n> **Fingerabdruck der Elemente**\n> Helle und dunkle Linien liegen bei jedem Element an **denselben Stellen**.\n> So erkennt man, woraus ein Stern besteht, auch aus vielen Lichtjahren Entfernung."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Niveaus und Linien",
    "aufgaben": [
     "ph2-qu-stufen-tab",
     "ph2-qu-absorption-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Licht schlägt Elektronen heraus",
    "text": "**Was glaubst du?** Eine negativ geladene Zinkplatte entlädt sich im UV-Licht sofort. Mit einer sehr hellen roten Lampe müsste es dann erst recht gehen?\n\n[[Animation zinkplatte]]\n\n[[Klick]]\n\n**Hallwachs 1888:**\n\n| Versuch | Ergebnis |\n| rotes Licht, sehr hell | [[+]] nichts, auch nach Stunden nicht |\n| UV, schwach | [[+]] entlädt sich sofort |\n| UV durch eine Glasscheibe | [[+]] nichts, Glas schluckt UV |\n| Platte positiv geladen | [[+]] nichts, die Elektronen werden zurückgeholt |\n\n> **Fotoeffekt**\n> Licht löst Elektronen aus einem Metall.\n> Ob das passiert, entscheidet die **Frequenz**, nicht die Helligkeit.\n\n[[Klick]]\n\n**Für das Wellenmodell ist das ein Rätsel** (Lenard 1902):\n\n| Änderung | Eine Welle müsste … | Man beobachtet … |\n| helleres Licht | [[+]] schnellere Elektronen geben | [[+]] mehr Elektronen, gleich schnell |\n| sehr schwaches Licht | [[+]] die Platte erst „aufladen“ | [[+]] Elektronen kommen sofort |\n| höhere Frequenz | [[+]] nichts ändern | [[+]] schnellere Elektronen |"
   },
   {
    "typ": "text",
    "titel": "Einsteins Erklärung: ein Photon, ein Elektron",
    "text": "**Einstein 1905:** Licht kommt in Portionen, den **Photonen**. Ein Photon trifft ein Elektron und gibt ihm seine ganze Energie. Sparen geht nicht: Viele schwache Photonen helfen nicht.\n\n[[Animation fotobilanz]]\n\n[[Klick]]\n\n**Violettes Licht (400 nm) auf Kalium:**\n\n~ W_A = 2,3 eV\n~ E = [[1240 | 400]] [[+]] = 3,1 eV\n~ E_kin = 3,1 − 2,3 [[+]] = 0,8 eV\n\nW_A ist die **Austrittsarbeit**: So viel Energie kostet es, das Elektron aus dem Metall zu holen.\n\n[[Klick]]\n\n**Wie schnell ist das Elektron?** (m = 9,11 · 10⁻³¹ kg)\n\n~ E_kin = 0,8 · 1,6 · 10⁻¹⁹ J [[+]] = 1,28 · 10⁻¹⁹ J\n~ v = √([[2 · E_kin | m]]) [[+]] = √([[2 · 1,28 · 10⁻¹⁹ | 9,11 · 10⁻³¹]]) [[+]] = 5,3 · 10⁵ m/s\n\nDas sind 530 km in einer Sekunde.\n\n[[Klick]]\n\n> **Energiebilanz beim Fotoeffekt**\n> [[Skizze ph-mb-foto]]\n> ~ h · f = W_A + E_kin\n> **Grenze:** Das Photon hat gerade noch genug Energie, E_kin = 0.\n> ~ h · f_min = W_A\n> Unter der **Grenzfrequenz** f_min kommt nie ein Elektron, egal wie hell das Licht ist.\n> **In Worten:** Ein Teil der Photonenenergie löst das Elektron heraus, der Rest wird Bewegungsenergie.\n\n[[Klick]]\n\n**Bis zu welcher Wellenlänge klappt es bei Kalium?**\n\n~ λ_max = [[1240 | W_A]] [[+]] = [[1240 | 2,3]] [[+]] = 540 nm\n\n| Metall | W_A in eV | λ_max in nm | Farbe |\n| Cäsium | 2,1 | [[+]] 590 | [[+]] gelb |\n| Kalium | 2,3 | [[+]] 540 | [[+]] grün |\n| Zink | 4,3 | [[+]] 290 | [[+]] UV |\n| Silber | 4,7 | [[+]] 260 | [[+]] UV |\n\nDafür bekam Einstein den Nobelpreis 1921, nicht für die Relativitätstheorie."
   },
   {
    "typ": "text",
    "titel": "Das Diagramm zum Fotoeffekt",
    "text": "**Was passiert, wenn man die Frequenz langsam erhöht?** Die Energie der Elektronen misst man mit einer Gegenspannung U: Kommt gerade kein Elektron mehr an, ist E_kin = e · U.\n\n[[Animation ekinlinie]]\n\n[[Klick]]\n\n**Wie steil ist die Gerade?** Werte für Kalium:\n\n| f in 10¹⁴ Hz | 5,6 | 10 | 15 |\n| E_kin in eV | [[+]] 0 | [[+]] 1,8 | [[+]] 3,9 |\n\n~ Δf = 15 · 10¹⁴ − 10 · 10¹⁴ [[+]] = 5 · 10¹⁴ Hz\n~ ΔE = 3,9 − 1,8 [[+]] = 2,1 eV [[+]] = 3,36 · 10⁻¹⁹ J\n~ k = [[ΔE | Δf]] [[+]] = [[3,36 · 10⁻¹⁹ J | 5 · 10¹⁴ Hz]] [[+]] = 6,7 · 10⁻³⁴ J·s\n\nDas ist h! Genauer gemessen: 6,63 · 10⁻³⁴ J·s.\n\n[[Klick]]\n\n**Vergleich mit y = k · x + d:**\n\n[[Bild ph-ekin-f]]\n\n~ E_kin = h · f − W_A\n\n| im Diagramm | Bedeutung |\n| Steigung k | [[+]] h, für jedes Metall gleich |\n| Schnittpunkt mit der f-Achse | [[+]] Grenz­frequenz f_min |\n| Verlän­gerung bis zur E-Achse | [[+]] −W_A |\n\n> **E_kin-f-Diagramm**\n> Alle Metalle geben **parallele** Geraden mit der Steigung **h**.\n> Je größer die Austrittsarbeit, desto weiter rechts beginnt die Gerade."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Fotoeffekt",
    "aufgaben": [
     "ph2-qu-gerade-tab",
     "ph2-pk-qu-scheinwerfer-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Vom Fotoeffekt zur Solarzelle",
    "text": "**Was macht das Balkonkraftwerk mit den Photonen?** Fast dasselbe wie Einsteins Metallplatte. Nur bleibt das Elektron im Material, es wird dort frei beweglich: **innerer Fotoeffekt**.\n\n[[Bild ph-solar]]\n\n**Silizium** braucht 1,1 eV:\n\n~ λ_max = [[1240 | 1,1]] [[+]] = 1100 nm\n\nLängeres Infrarot geht ungenutzt durch. Bei kürzeren Wellen erwärmt der Überschuss nur die Zelle. Darum kommt Silizium nie über rund 29 %, neue Dachmodule schaffen etwa 23 %. Im Labor legt man zwei oder mehr Materialien übereinander, jedes für einen anderen Teil des Lichts: 34 % (2026).\n\n[[Klick]]\n\n**Die LED macht es umgekehrt.** Rote LED mit 1,9 eV:\n\n~ λ = [[1240 | 1,9]] [[+]] = 650 nm\n\n[[Klick]]\n\n| Gerät | Was das Licht macht |\n| Handykamera | [[+]] löst in jedem Pixel Elektronen: mehr Photonen, helleres Pixel |\n| Licht­schranke | [[+]] Strom fließt nur bei Licht |\n| Leuchtstoff­lampe | [[+]] Quecksilber­dampf sendet UV, die Leucht­schicht macht Licht daraus |\n| Laser | [[+]] ein Photon löst den Quanten­sprung aus: eine genaue Kopie entsteht |\n\n**Mini-Experiment:** Halte Tonic Water oder Textmarker unter eine UV-LED („Schwarzlicht“). Sie leuchten sichtbar: Das UV-Photon wird geschluckt, seine Energie kommt in kleineren Portionen wieder heraus.\n\n[[Klick]]\n\n**Sonnenbrand:** UV-B-Photonen haben über 3,9 eV. Sie schädigen das Erbgut in der Haut. Die Photonen einer Rotlichtlampe (1,8 eV) können das nicht, egal wie hell sie ist.\n\n**Nimm Stellung:** „In der Dunkelkammer verwendet man rotes Licht, weil es so schwach ist.“ Stimmt die Begründung? Argumentiere mit der Energie pro Photon."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Bohr | erlaubte Energieniveaus E₁, E₂ …; Quanten­sprung: ΔE = h · f |\n> | Linien | Emission hell, Absorption dunkel, an denselben Stellen: Finger­abdruck |\n> | Schnell gerechnet | λ in nm = 1240 / ΔE in eV |\n> | Fotoeffekt | h · f = W_A + E_kin; ein Photon trifft ein Elektron |\n> | Helligkeit | mehr Elektronen, aber nicht schnellere |\n> | Diagramm | Steigung h, Beginn bei f_min, Verlän­gerung bis −W_A |\n> | Anwendung | Solarzelle, Handykamera, Licht­schranke; umgekehrt: LED |\n\n**Rückblick:** Warum hat Feuerwerk nur bestimmte Farben? Und warum passiert mit der hellen roten Lampe an der Zinkplatte nichts?\n\n**Weiter:** Ein Photon nach dem anderen durch den Doppelspalt: [[Lernpfad: Welle oder Teilchen? Doppelspalt und Materiewellen]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph2-qu-st-led",
     "ph2-qu-st-luecke",
     "ph2-qu-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph2-dualismus",
  "m": 2,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Welle oder Teilchen? Doppelspalt und Materiewellen",
  "beschr": "Doppelspalt mit einzelnen Photonen, Wahrscheinlichkeitsdeutung nach Born, Welle-Teilchen-Dualismus, de-Broglie-Wellenlänge vom Elektron bis zu Tom, Elektronenmikroskop, Unbestimmtheit und Nullpunktsenergie, Tunneleffekt an der Wand, Stellung nehmen zur Quantenphysik im Alltag. Etwa 50 Minuten.",
  "thema": "Atom- und Quantenphysik",
  "schritte": [
   {
    "typ": "text",
    "titel": "Ein Photon nach dem anderen",
    "text": "**Was glaubst du?** Man macht Laserlicht so schwach, dass immer nur **ein** Photon unterwegs ist, und schickt es durch einen Doppelspalt. Was zeigt der Schirm nach einer Stunde?\n\n[[Animation einzelphotonen]]\n\n| | Auf dem Schirm sieht man … |\n| A | zwei helle Streifen, hinter jedem Spalt einer |\n| B | viele Streifen wie bei einer Welle |\n| C | gleichmäßig grau, weil einzelne Teilchen nicht interferieren |\n\n[[Klick]]\n\n**B stimmt.**\n\n| Versuch | Was der Schirm zeigt |\n| ein Photon | [[+]] einen Punkt, zufällig irgendwo |\n| tausende Photonen | [[+]] Streifen, manche Stellen bleiben fast leer |\n| ein Spalt zu | [[+]] keine Streifen |\n| Weg gemessen | [[+]] keine Streifen |\n| Fußbälle | [[+]] zwei Haufen, einer hinter jedem Spalt |\n\n**Wo sind die Streifen?** Wie beim [[Lernpfad: Licht als Welle und Wärmestrahlung]]: hell bei einem Gangunterschied von 0, λ, 2λ …, dunkel bei λ/2, 3λ/2 …"
   },
   {
    "typ": "text",
    "titel": "Unterwegs eine Welle, am Schirm ein Teilchen",
    "text": "**Wie kann ein einzelnes Photon mit sich selbst interferieren?** Max Born fand 1926 die Antwort: Die Welle sagt nicht, **wo** das Photon ist. Sie sagt, **wie wahrscheinlich** es dort ankommt.\n\n**Ein Beispiel:** Von 1000 Photonen landen in der Mitte 100. Wie viele sind es an anderen Stellen?\n\n| Amplitude der Welle | 1 | 0,5 | 0 |\n| Amplitude² | [[+]] 1 | [[+]] 0,25 | [[+]] 0 |\n| Treffer | [[+]] 100 | [[+]] 25 | [[+]] 0 |\n\n[[Klick]]\n\n> **Wahrscheinlichkeitsdeutung (Born)**\n> Das **Quadrat der Amplitude** gibt an, wie wahrscheinlich ein Teilchen dort auftrifft.\n> Der einzelne Treffer ist **zufällig**, das Muster aus vielen ist **sicher**.\n\nDas liegt nicht an schlechten Messgeräten. Die Natur ist so.\n\n[[Klick]]\n\n**Wo zeigt sich welche Seite?**\n\n| Welle | Teilchen |\n| [[+]] Beugung und Interfe­renz | [[+]] Fotoeffekt |\n| [[+]] Polari­sation | [[+]] Quanten­sprünge im Atom |\n| [[+]] beschrieben durch λ und f | [[+]] beschrieben durch E = h · f |\n\n> **Welle-Teilchen-Dualismus**\n> [[Skizze ph-dualbild]]\n> Licht **breitet sich aus** wie eine Welle.\n> Es wird **abgegeben und aufgenommen** wie ein Teilchen.\n> Beides sind **Modelle**. Keines beschreibt das Licht allein vollständig."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Doppelspalt und Dualismus",
    "aufgaben": [
     "ph2-qu-treffer-klick",
     "ph2-qu-dualismus-zuord"
    ]
   },
   {
    "typ": "text",
    "titel": "Auch Elektronen sind Wellen",
    "text": "**De Broglie drehte 1924 den Gedanken um:** Wenn Wellen Teilchen sind, sind dann Teilchen auch Wellen? Je größer der Impuls p, desto kürzer sollte die Wellenlänge sein.\n\n**Ein Elektron, mit 100 V beschleunigt** (m = 9,11 · 10⁻³¹ kg):\n\n~ E_kin = e · U [[+]] = 1,6 · 10⁻¹⁹ · 100 [[+]] = 1,6 · 10⁻¹⁷ J\n~ v = √([[2 · E_kin | m]]) [[+]] = √([[2 · 1,6 · 10⁻¹⁷ | 9,11 · 10⁻³¹]]) [[+]] = 5,9 · 10⁶ m/s\n~ p = m · v [[+]] = 5,4 · 10⁻²⁴ kg·m/s\n~ λ = [[h | p]] [[+]] = [[6,63 · 10⁻³⁴ | 5,4 · 10⁻²⁴]] [[+]] = 1,2 · 10⁻¹⁰ m\n\nDas ist ungefähr so groß wie ein Atom. Als Gitter taugt also ein Kristall!\n\n[[Klick]]\n\n> **De-Broglie-Wellenlänge**\n> [[Skizze ph-broglie]]\n> ~ λ = [[h | p]] = [[h | m · v]]\n> **In Worten:** Doppelte Masse oder doppelte Geschwindigkeit: **halbe** Wellenlänge.\n\n[[Klick]]\n\n**Und es stimmt:**\n\n| Jahr | Versuch |\n| 1927 | [[+]] Davisson und Germer: Elektronen werden am Kristall gebeugt |\n| 1961 | [[+]] Jönsson: Elektronen am Doppelspalt |\n| 1989 | [[+]] Tonomura: einzeln, Punkt für Punkt |\n| 1999 | [[+]] Zeilinger und Arndt in Wien: Fußball-Moleküle aus 60 Atomen |\n| 2019 | [[+]] Wien: Moleküle aus 2000 Atomen |"
   },
   {
    "typ": "text",
    "titel": "Kann Tom durch zwei Türen gleichzeitig gehen?",
    "text": "**Tom hat auch eine Wellenlänge.** Er wiegt 80 kg und geht mit 1 m/s:\n\n~ p = 80 · 1 [[+]] = 80 kg·m/s\n~ λ = [[6,63 · 10⁻³⁴ | 80]] [[+]] = 8,3 · 10⁻³⁶ m\n\n[[Klick]]\n\n| Objekt | λ in m | Vergleich |\n| Elektron (100 V) | [[+]] 1,2 · 10⁻¹⁰ | [[+]] so groß wie ein Atom |\n| Neutron im Reaktor | [[+]] 1,8 · 10⁻¹⁰ | [[+]] so groß wie ein Atom |\n| Fußball-Molekül C₆₀ | [[+]] 2,8 · 10⁻¹² | [[+]] viel kleiner als ein Atom |\n| Staubkorn | [[+]] 6,6 · 10⁻²² | [[+]] viel kleiner als ein Atomkern |\n| Tom | [[+]] 8,3 · 10⁻³⁶ | [[+]] unvorstellbar klein |\n\nStreifen sieht man nur, wenn die Spalte ungefähr so klein sind wie die Wellenlänge. Solche Türen gibt es nicht. Tom muss sich also für eine entscheiden.\n\n[[Klick]]\n\n**Kurze Wellen sind nützlich: das Elektronenmikroskop.** Was viel kleiner ist als die Wellenlänge, sieht man nicht.\n\n| Mikroskop | kleinstes Detail | Was man sieht |\n| mit Licht | [[+]] 200 nm | [[+]] Zellen, große Bakterien |\n| mit Elektronen | [[+]] unter 0,1 nm | [[+]] Viren (100 nm), sogar einzelne Atome |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: De-Broglie-Wellenlänge",
    "aufgaben": [
     "ph2-qu-lambda-tab",
     "ph2-qu-tueren-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Heisenberg: Ganz stillhalten geht nicht",
    "text": "**Was passiert, wenn man ein Elektron immer enger einsperrt?**\n\n[[Animation eingesperrt]]\n\n[[Klick]]\n\nEine Welle hat keinen genauen Ort. Δx ist die Unschärfe des Orts, Δp die Unschärfe des Impulses:\n\n| Δx | 1 | 0,5 | 0,25 |\n| Δp | [[+]] 1 | [[+]] 2 | [[+]] 4 |\n\nHalber Platz, doppelte Unruhe.\n\n> **Unbestimmtheitsrelation (Heisenberg 1927)**\n> ~ Δx · Δp ≥ [[h | 4 · π]]\n> **In Worten:** Liegt der **Ort** doppelt so genau fest, dann verdoppelt sich die kleinste mögliche Unbestimmtheit des **Impulses**.\n> Das liegt nicht am Messgerät, sondern an der Natur.\n\n[[Klick]]\n\n**Wie groß ist das in Zahlen?** Mit Δp = m · Δv:\n\n| Objekt | Δx | kleinstes Δv |\n| Elektron im Atom | 10⁻¹⁰ m | [[+]] 580 km in der Sekunde |\n| Fußball | 1 mm | [[+]] 10⁻³¹ m/s, merkt niemand |\n\n[[Klick]]\n\n| Folge | warum |\n| keine Bahnen im Atom | [[+]] Ort **und** Impuls genau: das gibt es nicht |\n| Atome stürzen nicht ein | [[+]] im Kern eingesperrt hätte das Elektron riesige Energie |\n| **Nullpunkts­energie** | [[+]] ein eingesperrtes Teilchen ruht nie, auch nicht bei 0 K; Helium bleibt flüssig |"
   },
   {
    "typ": "text",
    "titel": "Durch die Wand: der Tunneleffekt",
    "text": "**Tom wirft einen Ball gegen eine zu hohe Wand.** Der kommt nie hinüber. Und ein Elektron?\n\n[[Animation tunnelwurf]]\n\n[[Klick]]\n\n**Je dicker die Wand, desto seltener:**\n\n| Dicke der Wand | einfach | doppelt | dreifach |\n| Es kommt durch in | [[+]] 30 % | [[+]] 9 % | [[+]] 2,7 % |\n\n~ P = 0,3 · 0,3 [[+]] = 0,09 [[+]] = 9 %\n\nMit jeder Schicht wird die Wahrscheinlichkeit mit demselben Faktor kleiner. Sie nimmt **exponentiell** ab.\n\n[[Klick]]\n\n> **Tunneleffekt**\n> [[Skizze ph-tunnel]]\n> Die Welle reicht in die Wand hinein und klingt dort rasch ab.\n> Ist die Wand dünn, bleibt etwas übrig: Das Teilchen kann **dahinter** auftauchen.\n> Es verliert dabei keine Energie.\n\n„Tunnel“ ist eigentlich kein gutes Wort: Niemand gräbt, die Wand bleibt ganz.\n\n[[Klick]]\n\n| Wo? | Was tunnelt? |\n| Alpha­zerfall | [[+]] das Alphateilchen aus dem Atomkern |\n| Sonne | [[+]] Protonen: So kommen sie sich nahe genug für die Kernfusion |\n| Rastertunnel­mikroskop | [[+]] Elektronen zwischen Spitze und Oberfläche: macht Atome sichtbar |\n| USB-Stick, SSD | [[+]] Elektronen durch eine Isolier­schicht: So wird gespeichert |\n\n**Nimm Stellung:** „Quantenphysik ist nur für Physiker, im Alltag spielt sie keine Rolle.“ Was hast du heute schon benutzt, das ohne sie nicht funktioniert? (LED, Laser, Solarzelle, Handy …)"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 3: Unbestimmtheit und Tunneleffekt",
    "aufgaben": [
     "ph2-qu-wand-tab",
     "ph2-qu-nullpunkt-luecke",
     "ph2-qu-tunnel-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Doppelspalt | einzelne Photonen: jeder Treffer ein Punkt, viele Treffer geben Streifen |\n> | Born | Amplitude² = Wahrschein­lichkeit, das Teilchen dort zu finden |\n> | Dualismus | unterwegs wie eine Welle, beim Treffer wie ein Teilchen |\n> | De Broglie | λ = h/(m · v); Elektron: atomgroß, Mensch: unvorstellbar klein |\n> | Heisenberg | Δx · Δp ≥ h/(4π): keine Bahnen, Nullpunkts­energie |\n> | Tunnel­effekt | Welle klingt in der Wand ab; Alpha­zerfall, Sonne, USB-Stick |\n\n**Rückblick:** Ein Photon nach dem anderen: Hattest du A, B oder C? Was hat dich überzeugt?\n\n**Weiter:** Was passiert, wenn ein Alphateilchen aus dem Kern tunnelt? Das zeigen die Lernpfade zur Kernphysik."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph2-qu-st-elektron-tab",
     "ph2-qu-st-unbestimmt-mc",
     "ph2-qu-st-alltag-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph2-srt",
  "m": 2,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Lichtuhr, Zeitdilatation und Längenkontraktion",
  "beschr": "Relativitätsprinzip, das Wettschwimmen von Michelson und Morley, Einsteins Postulate, Gleichzeitigkeit, Lichtuhr und Faktor τ, Reise zu Barnards Stern und Zwillingsparadoxon, Längenkontraktion und Myonen aus beiden Sichten, Stellung nehmen zu „Alles ist relativ“. Etwa 75 Minuten.",
  "thema": "Relativitätstheorie",
  "schritte": [
   {
    "typ": "text",
    "titel": "Merkt man, dass der Zug fährt?",
    "text": "**Was glaubst du?** Du sitzt im Railjet, er fährt ganz ruhig mit 200 km/h geradeaus, die Fenster sind verdunkelt. Kannst du mit einem Experiment herausfinden, ob der Zug fährt oder steht?\n\n[[Klick]]\n\nNein. Ein Ball fällt senkrecht, der Kaffee bleibt in der Tasse. Erst Bremsen, Beschleunigen oder eine Kurve spürst du.\n\n> **Relativitätsprinzip (Galilei, Newton)**\n> Ein **Inertialsystem** ist nicht beschleunigt: Es ruht oder bewegt sich gleichförmig.\n> In allen Inertialsystemen laufen die mechanischen Vorgänge **gleich** ab.\n\n[[Klick]]\n\n**So rechnet man klassisch:** Du wirfst im Zug (80 km/h) einen Ball mit 10 km/h nach vorne. Vom Bahndamm aus gesehen ist er schneller:\n\n~ v = 80 km/h + 10 km/h [[+]] = 90 km/h\n\nWeg und Zeit sind dabei für alle gleich, also **absolut**. Stimmt das auch für Licht?"
   },
   {
    "typ": "text",
    "titel": "Ein Wettschwimmen",
    "text": "**Wasserwellen brauchen Wasser, Schall braucht Luft.** Also braucht Licht den „Äther“, dachte man. Dann müsste die Erde, die mit 30 km/s um die Sonne rast, einen Ätherwind spüren. Wie misst man das? Mit einem Wettschwimmen!\n\n[[Animation wettschwimmen]]\n\n[[Klick]]\n\n**Tom**, 1 km gegen die Strömung und zurück:\n\n~ t_hin = [[1 km | 2 km/h]] [[+]] = 30 min\n~ t_zurück = [[1 km | 8 km/h]] [[+]] = 7,5 min\n~ t_Tom = 30 + 7,5 [[+]] = 37,5 min\n\n**Mia**, quer hinüber und zurück:\n\n~ v = √(5² − 3²) [[+]] = 4 km/h\n~ t_Mia = [[2 km | 4 km/h]] [[+]] = 30 min\n\nMit Strömung gewinnt immer, wer **quer** schwimmt. Ohne Strömung ist es unentschieden."
   },
   {
    "typ": "text",
    "titel": "Michelson und Morley: das Wettschwimmen mit Licht",
    "text": "**1887 lassen Michelson und Morley zwei Lichtstrahlen um die Wette laufen,** einen längs und einen quer zum Ätherwind.\n\n[[Bild ph-michelson]]\n\n| Schritt | was passiert |\n| 1 | Der halbdurchlässige Spiegel teilt das Licht. |\n| 2 | [[+]] Beide Strahlen laufen gleich weit und kommen zurück. |\n| 3 | [[+]] Am Schirm überlagern sie sich, es entstehen Streifen. |\n| 4 | [[+]] Man dreht das Gerät. Gibt es einen Ätherwind, wandern die Streifen. |\n\n[[Klick]]\n\n**Ergebnis: Nichts wandert.** Zu keiner Tageszeit, zu keiner Jahreszeit. Jedes Mal unentschieden. Den Äther gibt es nicht, und Licht ist in alle Richtungen gleich schnell.\n\nManchmal ist das Spannendste an einem Experiment, dass nichts passiert."
   },
   {
    "typ": "text",
    "titel": "Einsteins Postulate",
    "text": "**1905, Patentamt Bern:** Albert Einstein ist 26 Jahre alt und nimmt das Ergebnis ernst.\n\n> **Die zwei Postulate von Einstein**\n> **1. Relativitätsprinzip:** Alle Inertialsysteme sind gleichberechtigt. Alle Naturgesetze gelten in jedem gleich, auch die für Licht.\n> **2. Konstanz der Lichtgeschwindigkeit:** Licht ist im Vakuum für **alle** gleich schnell, egal wie sich Lampe und Beobachter bewegen.\n\n[[Klick]]\n\nDer Scheinwerfer eines fahrenden Zuges hat am Bahndamm genau c, nicht c + v. Das hat Folgen:\n\n~ c = [[Weg | Zeit]]\n\nc ist für alle gleich. Also können Weg und Zeit **nicht** für alle gleich sein.\n\n| Größe | Newton | Einstein |\n| Licht­geschwin­digkeit | relativ | [[+]] **absolut** |\n| Zeit | absolut | [[+]] **relativ** |\n| Länge | absolut | [[+]] **relativ** |\n\n**Stellung nehmen:** „Einstein sagt ja auch: Alles ist relativ“, meint jemand am Stammtisch. Was antwortest du?"
   },
   {
    "typ": "text",
    "titel": "Gleichzeitig? Kommt darauf an!",
    "text": "**Zwei Blitze schlagen in einen fahrenden Zug ein, einer vorne, einer hinten.** Mia steht am Bahnsteig, der Schaffner mitten im Zug. Wer sieht was zuerst?\n\n[[Animation blitzzug]]\n\n[[Klick]]\n\n| Beobachter | sieht zuerst | sagt |\n| Mia am Bahnsteig | [[+]] beide zugleich | [[+]] „Es war gleichzeitig.“ |\n| Schaffner im Zug | [[+]] den vorderen Blitz | [[+]] „Der vordere war zuerst.“ |\n\nDer Schaffner sitzt genau in der Mitte, und auch für ihn ist das Licht von beiden Seiten gleich schnell. Also muss der vordere Blitz für ihn wirklich früher gewesen sein.\n\n> **Relativität der Gleichzeitigkeit**\n> Was für den einen gleichzeitig ist, ist es für den anderen nicht. **Beide haben recht.**"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Von Newton zu Einstein",
    "aufgaben": [
     "rt-zug-mc",
     "rt-postulate-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Die Lichtuhr",
    "text": "**Einsteins einfachste Uhr:** Ein Lichtblitz läuft zwischen zwei Spiegeln auf und ab. Mias Uhr ruht, Toms Uhr fliegt im Raumschiff vorbei. Ticken beide gleich?\n\n[[Animation lichtuhren]]\n\n[[Klick]]\n\n| Toms Geschwin­digkeit | Mias Uhr | Toms Uhr |\n| 0,6 c | 5 Ticks | [[+]] 4 Ticks |\n| 0,8 c | 5 Ticks | [[+]] 3 Ticks |\n\nMia sieht das Licht in Toms Uhr **schräg** laufen. Der Weg ist länger, das Tempo c ist gleich. Also dauert jeder Tick länger."
   },
   {
    "typ": "text",
    "titel": "Wie viel langsamer geht die Uhr?",
    "text": "**Tom fliegt mit 0,6 c.** Während das Licht schräg 5 m weit läuft, fliegt die Uhr 3 m weiter. Wie weit sind die Spiegel voneinander entfernt?\n\n[[Bild ph-lichtweg]]\n\n~ d² = 5² − 3² [[+]] = 16\n~ d = 4 m\n\nFür Tom läuft das Licht also nur 4 m, für Mia 5 m. Beide messen dasselbe c. Darum vergehen bei Tom nur 4 Teile Zeit, wenn bei Mia 5 vergehen:\n\n~ τ = [[4 | 5]] [[+]] = 0,8\n\n[[Klick]]\n\n**Allgemein**, mit t für Mia und t′ für Tom:\n\n~ (c · t)² = (v · t)² + (c · t′)²\n\n> **Zeitdilatation (Zeitdehnung)**\n> ~ t′ = t · τ   τ = √(1 − [[v² | c²]])\n> t Zeit des ruhenden Beobachters, t′ Zeit auf der bewegten Uhr. **Bewegte Uhren gehen langsamer.** Nicht nur Uhren: auch Herzschlag und Altern.\n> **In Worten:** Bei 87 % der Lichtgeschwindigkeit geht die bewegte Uhr nur halb so schnell, vom ruhenden Beobachter aus gesehen."
   },
   {
    "typ": "text",
    "titel": "Der Faktor τ",
    "text": "**Warum merkt im Alltag niemand etwas davon?** Schau dir die Kurve an.\n\n[[Bild ph-taukurve]]\n\n| v | τ |\n| Flugzeug, 250 m/s | 0,999 999 999 999 7 |\n| 0,1 c | [[+]] 0,995 |\n| 0,6 c | [[+]] 0,8 |\n| 0,8 c | [[+]] 0,6 |\n| 0,99 c | [[+]] 0,14 |\n| c | [[+]] 0 |\n\nBis 0,1 c ist τ praktisch 1. Erst nahe an der Lichtgeschwindigkeit stürzt die Kurve ab.\n\n[[Klick]]\n\n**Nachgemessen:** 1971 flogen Hafele und Keating mit Atomuhren im Linienflugzeug um die Erde. Zurück am Boden zeigten die Uhren eine andere Zeit, genau wie berechnet."
   },
   {
    "typ": "text",
    "titel": "Das Zwillingsparadoxon",
    "text": "**Ana und Ben sind Zwillinge, 30 Jahre alt.** Ben fliegt mit 0,8 c zu Barnards Stern (6 Lichtjahre) und wieder zurück. Wie alt sind sie beim Wiedersehen?\n\n[[Animation zwillingsreise]]\n\n[[Klick]]\n\n~ s = 2 · 6 Lj = 12 Lj\n~ v = 0,8 c\n~ t = [[s | v]] [[+]] = [[12 | 0,8]] [[+]] = 15 Jahre auf der Erde\n~ τ = √(1 − 0,8²) [[+]] = √0,36 [[+]] = 0,6\n~ t′ = t · τ [[+]] = 15 · 0,6 [[+]] = 9 Jahre an Bord\n\n| | Ana | Ben |\n| Alter beim Wiedersehen | [[+]] 45 | [[+]] 39 |\n\n[[Klick]]\n\n**Das Paradoxon:** Für Ben hat sich doch die Erde bewegt. Müsste nicht Ana jünger sein?\n\nNein. Ana bleibt immer im selben Inertialsystem. Ben muss beim Stern **umkehren**, also bremsen und beschleunigen. Die beiden sind nicht gleichberechtigt. Ben ist **wirklich** weniger gealtert.\n\n**Dienstjubiläum im Railjet:** Wer 40 Jahre lang mit 180 km/h Lok fährt, ist am Ende rund 3 µs jünger geblieben. Eine Anti-Falten-Creme ist günstiger."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Zeitdilatation",
    "aufgaben": [
     "ph2-rt-welt-tab",
     "rt-tau-klick"
    ]
   },
   {
    "typ": "text",
    "titel": "Auch Längen schrumpfen",
    "text": "**Eine Rückfrage an Ben:** Für den Hinflug (6 Lichtjahre) hat seine Borduhr nur 4,5 Jahre gezeigt. War er schneller als das Licht?\n\n[[Klick]]\n\nNein. Aus seiner Sicht war die **Strecke kürzer**:\n\n~ L = 6 Lj\n~ τ = 0,6\n~ L′ = L · τ [[+]] = 6 · 0,6 [[+]] = 3,6 Lj\n~ t′ = [[L′ | v]] [[+]] = [[3,6 | 0,8]] [[+]] = 4,5 Jahre\n\n> **Längenkontraktion (Lorentzkontraktion)**\n> [[Skizze ph-laenge]]\n> ~ L′ = L · τ\n> L Länge in Ruhe, L′ Länge des bewegten Körpers. Verkürzt wird nur **in Bewegungsrichtung**, quer dazu ändert sich nichts.\n> **In Worten:** Bei 87 % der Lichtgeschwindigkeit ist ein Körper in Bewegungsrichtung nur halb so lang, vom ruhenden Beobachter aus gesehen.\n\nFür die Leute an Bord ist das Raumschiff normal lang. Aus ihrer Sicht sind **wir** gestaucht."
   },
   {
    "typ": "text",
    "titel": "Myonen: der Beweis in deiner Hand",
    "text": "**Halt deine Hand auf:** Etwa jede Sekunde fliegt ein **Myon** hindurch, ein schwerer Verwandter des Elektrons. Es entsteht rund 10 km über dir und lebt nur 2,2 µs. Wie schafft es den Weg?\n\n[[Animation myonenflug]]\n\n[[Klick]]\n\n**Ohne Einstein:**\n\n~ s = v · t′ [[+]] = 3 · 10⁸ · 2,2 · 10⁻⁶ [[+]] = 660 m\n\n**Mit Einstein:** v = 0,998 c, das gibt τ = 0,063.\n\n| Sicht | Rechnung | Ergebnis |\n| Erde: Das Myon lebt länger. | [[+]] t = 2,2 µs : 0,063 = 35 µs | [[+]] Es kommt über 10 km weit. |\n| Myon: Der Weg ist kürzer. | [[+]] L′ = 10 km · 0,063 = 0,63 km | [[+]] 660 m reichen. |\n\nZwei Sichtweisen, dasselbe Ergebnis: **Das Myon kommt an.** Zeitdilatation und Längenkontraktion gehören zusammen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 3: Längenkontraktion und Myonen",
    "aufgaben": [
     "rt-rakete-calc",
     "rt-myon-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Inertial­system | gleich­förmig bewegt, alle gleich­berechtigt |\n> | Michelson und Morley | kein Äther, c in alle Richtungen gleich |\n> | Postulate | c ist absolut, Zeit und Länge sind relativ |\n> | Faktor τ | τ = √(1 − v²/c²): bei 0,6 c → 0,8, bei 0,8 c → 0,6 |\n> | Zeit­dilata­tion | t′ = t · τ: bewegte Uhren gehen langsamer |\n> | Längen­kontrak­tion | L′ = L · τ, nur in Bewegungsrichtung |\n\n**Rückblick:** Was kannst du im verdunkelten Railjet messen, was nicht? Und warum muss die Zeit relativ sein, wenn c absolut ist?\n\n**Weiter:** Warum nichts schneller als Licht wird und warum das Navi Einstein braucht: [[Lernpfad: E = m·c², GPS und Schwarze Löcher]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph2-rt-st-tauceti-tab",
     "ph2-rt-st-luecke",
     "ph2-rt-st-stellung-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph2-emc",
  "m": 2,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "E = m·c², GPS und Schwarze Löcher",
  "beschr": "Dynamische Masse, E = m·c² (Büroklammer, Sonne, Kraftwerk), Äquivalenzprinzip mit Mini-Experiment, Uhren im Gravitationsfeld und GPS, gekrümmter Raum, Lichtablenkung 1919, Schwarzschild-Radius, Stellung nehmen zu Atombombe und Staubsauger. Etwa 50 Minuten.",
  "thema": "Relativitätstheorie",
  "schritte": [
   {
    "typ": "text",
    "titel": "Schneller als das Licht?",
    "text": "**Was glaubst du?** Eine Rakete hat einen Antrieb, der ewig gleich stark schiebt. Nach Newton wird sie immer schneller. Überholt sie irgendwann das Licht?\n\n[[Animation ewigantrieb]]\n\n[[Klick]]\n\nNein. Je schneller sie ist, desto schwerer lässt sie sich weiter beschleunigen. Ihre **Masse nimmt zu**.\n\n**Eine 1000-kg-Sonde fliegt mit 0,6 c:**\n\n~ m₀ = 1000 kg\n~ τ = 0,8\n~ m = [[m₀ | τ]] [[+]] = [[1000 | 0,8]] [[+]] = 1250 kg\n\n| v | m : m₀ |\n| 0,6 c | 1,25 |\n| 0,9 c | [[+]] 2,3 |\n| 0,99 c | [[+]] 7,1 |\n| 0,9999 c | [[+]] 71 |\n| c | [[+]] unendlich |\n\n> **Dynamische Masse**\n> ~ m = [[m₀ | τ]]\n> m₀ Masse in Ruhe. **Kein Körper mit Ruhemasse erreicht c.** Nur Teilchen ohne Ruhemasse (Photonen) fliegen mit c.\n> **In Worten:** Bei 87 % der Lichtgeschwindigkeit ist die Masse doppelt so groß. Ganz nahe an c wächst sie ohne Grenze.\n\n**Am CERN** haben die Protonen fast c. Ihre Masse ist dort rund 7000-mal so groß wie in Ruhe, darum braucht man riesige Magnete, um sie auf der Bahn zu halten."
   },
   {
    "typ": "text",
    "titel": "E = m · c²",
    "text": "**Woher kommt die zusätzliche Masse der Rakete?** Aus der Energie des Antriebs. Masse und Energie sind **gleichwertig**. Wie viel Energie steckt dann in einer Büroklammer mit 1 g?\n\n[[Bild ph-gramm]]\n\n~ m = 1 g = 0,001 kg\n~ c² = (3 · 10⁸)² [[+]] = 9 · 10¹⁶ m²/s²\n~ E = m · c² [[+]] = 0,001 · 9 · 10¹⁶ [[+]] = 9 · 10¹³ J\n\nEin Haushalt braucht im Jahr 4000 kWh, das sind 1,44 · 10¹⁰ J. Wie viele Jahre reicht die Büroklammer?\n\n~ Jahre = [[9 · 10¹³ | 1,44 · 10¹⁰]] [[+]] = 6250\n\n> **Masse und Energie sind gleichwertig**\n> ~ E = m · c²   Δm = [[ΔE | c²]]\n> **In Worten:** Wer Energie bekommt, wird **schwerer**. Wer Energie abgibt, wird **leichter**.\n\nIm Alltag merkt man nichts: Eine Feder, die man mit 1000 J spannt, wird um 10⁻¹⁴ kg schwerer."
   },
   {
    "typ": "text",
    "titel": "Die Sonne nimmt ab",
    "text": "**Die Sonne strahlt jede Sekunde 3,85 · 10²⁶ J ab.** Diese Energie kommt aus der Fusion von Wasserstoff zu Helium. Wie viel Masse verliert sie dabei?\n\n~ Δm = [[ΔE | c²]] [[+]] = [[3,85 · 10²⁶ | 9 · 10¹⁶]] [[+]] = 4,3 · 10⁹ kg\n\nDas sind über **4 Millionen Tonnen in jeder Sekunde**. Bei 2 · 10³⁰ kg Gesamtmasse fällt das auch in Milliarden Jahren kaum auf.\n\n[[Klick]]\n\n| Wer gibt Energie ab? | Massenverlust |\n| Sonne | [[+]] 4,3 Millionen Tonnen pro Sekunde |\n| Kern­kraftwerk, 1000 MW | [[+]] 0,35 kg im ganzen Jahr |\n| Lagerfeuer | [[+]] unmessbar wenig |\n\nMehr zum Massendefekt der Atomkerne: [[Lernpfad: Bindungsenergie und Massendefekt]].\n\n**Stellung nehmen:** „E = m · c² ist die Formel der Atombombe, Einstein ist schuld.“ Was sagt die Formel wirklich, und wer entscheidet über die Anwendung?"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Masse und Energie",
    "aufgaben": [
     "ph2-rt-masse-tab",
     "rt-masse-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Äquivalenzprinzip",
    "text": "**Was glaubst du?** Eine Astronautin sitzt in einer Kabine ohne Fenster. Sie lässt einen Ball los, er fällt mit rund 10 m/s². Steht die Kabine auf der Erde, oder wird sie im All beschleunigt?\n\n[[Animation raketenball]]\n\n[[Klick]]\n\nSie kann es nicht unterscheiden. Darauf baute Einstein 1915 die **Allgemeine Relativitätstheorie**.\n\n> **Äquivalenzprinzip**\n> [[Skizze ph-aequivalenz]]\n> **Schwerkraft und Beschleunigung sind gleichwertig.**\n> Wer frei fällt, ist schwerelos.\n\n[[Klick]]\n\n| Folge | Beispiel |\n| Freier Fall ist Schwere­losigkeit. | [[+]] Die ISS und ihre Besatzung fallen gemeinsam um die Erde. |\n| Schwerkraft krümmt Licht. | [[+]] Sternenlicht wird an der Sonne abgelenkt. |\n| Uhren gehen bei starker Schwerkraft langsamer. | [[+]] Im Tal altert man etwas langsamer als am Berg. |\n\n**Mini-Experiment:** Stich zwei Löcher in eine PET-Flasche und füll sie mit Wasser: Es spritzt heraus. Lass die Flasche fallen: Während des Falls spritzt **nichts**."
   },
   {
    "typ": "text",
    "titel": "Warum das Navi Einstein braucht",
    "text": "**GPS-Satelliten** fliegen in 20 000 km Höhe mit 3,9 km/s. Dein Navi misst, wie lange ihre Signale unterwegs sind. Was passiert, wenn man die Uhren im Satelliten nicht korrigiert?\n\n[[Animation navifehler]]\n\n[[Klick]]\n\n| Effekt | Satelliten­uhr pro Tag |\n| Bewegung (Spezielle Theorie) | [[+]] geht **nach**: −7 µs |\n| schwächere Schwerkraft (Allgemeine Theorie) | [[+]] geht **vor**: +45 µs |\n| zusammen | [[+]] **+38 µs** |\n\n**So weit läuft das Signal in 38 µs:**\n\n~ t = 38 µs = 38 · 10⁻⁶ s\n~ s = c · t [[+]] = 3 · 10⁸ · 38 · 10⁻⁶ [[+]] = 11 400 m\n\nNach nur einem Tag wäre dein Navi um **11 km** daneben. Darum stellt man die Satellitenuhren schon am Boden etwas langsamer ein.\n\n**Einstein im Alltag:** Navi, Kernkraftwerk, Sonne, Teilchenbeschleuniger. Und sogar die gelbe Farbe von Gold kommt von den schnellen Elektronen im Goldatom."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Äquivalenzprinzip und GPS",
    "aufgaben": [
     "ph2-rt-uhr-tab",
     "rt-aequivalenz-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Der gekrümmte Raum",
    "text": "**Einsteins neue Idee:** Die Sonne zieht die Erde nicht mit einer Kraft an. Sie **krümmt den Raum** (genauer: die Raumzeit), und die Erde fliegt darin „geradeaus“.\n\n[[Bild ph-trichter]]\n\nAuch Licht folgt der Krümmung, obwohl es keine Masse hat. Kann man das sehen?\n\n[[Klick]]\n\n[[Animation sternverschiebung]]\n\n**Sonnenfinsternis 1919:** Eddington fotografiert Sterne neben der verdunkelten Sonne. Sie stehen scheinbar an der falschen Stelle, und zwar genau um den Winkel, den Einstein berechnet hat. Über Nacht ist Einstein weltberühmt.\n\n**2015** misst man zum ersten Mal **Gravitationswellen**: Zwei Schwarze Löcher sind verschmolzen und haben den Raum zum Zittern gebracht (Nobelpreis 2017)."
   },
   {
    "typ": "text",
    "titel": "Schwarze Löcher",
    "text": "**Was glaubst du?** Die Sonne wird plötzlich zu einem Schwarzen Loch, ihre Masse bleibt gleich. Saugt sie die Erde ein?\n\n[[Animation sonnenloch]]\n\n[[Klick]]\n\nNein. Die Gravitation hängt nur von **Masse und Abstand** ab. Gefährlich ist es nur ganz nahe:\n\n> **Schwarzschild-Radius**\n> [[Skizze ph-ereignis]]\n> ~ r_S = [[2 · G · M | c²]]\n> Drückt man eine Masse auf diesen Radius zusammen, entkommt nicht einmal Licht. Die Grenze heißt **Ereignishorizont**.\n> **In Worten:** Doppelte Masse: doppelter Radius.\n\n[[Klick]]\n\n| Masse | r_S |\n| Erde | [[+]] 9 mm, eine Haselnuss |\n| Sonne | [[+]] 3 km, eine Kleinstadt |\n| Zentrum der Milchstraße (4 Millionen Sonnen) | [[+]] 12 Millionen km |\n\n**Woher weiß man, dass es sie gibt?** Im Zentrum der Milchstraße kreisen Sterne um etwas Unsichtbares (Nobelpreis 2020). 2019 gab es das erste „Foto“ aus der Galaxie M87: ein leuchtender Ring aus heißem Gas um einen dunklen Fleck."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | dynamische Masse | m = m₀ / τ: nichts mit Ruhemasse erreicht c |\n> | E = m · c² | 1 g steht für 9 · 10¹³ J, die Sonne wird leichter |\n> | Äquivalenz­prinzip | Schwerkraft = Beschleu­nigung, freier Fall = schwerelos |\n> | GPS | Uhren gehen 38 µs pro Tag vor, das wären 11 km Fehler |\n> | gekrümmter Raum | Massen krümmen den Raum, auch Licht folgt der Krümmung |\n> | Schwarzes Loch | r_S = 2 · G · M / c², Sonne 3 km, Erde 9 mm |\n\n**Rückblick:** Die Rakete mit dem ewigen Antrieb: Wohin geht die Energie, wenn v nicht mehr wächst?\n\n**Weiter:** Sterne, Galaxien und der Urknall: die Lernpfade zur Astrophysik."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph2-rt-st-schwarzschild",
     "rt-sl-mc",
     "ph2-rt-st-sauger-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph2-sternlicht",
  "m": 2,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Sternlicht vermessen: Entfernung, Temperatur, Leuchtkraft",
  "beschr": "Lichtjahr und Parsec, Parallaxe als Daumensprung, dunkle Linien als Fingerabdruck, Doppler-Effekt, Hubble-Gesetz am Hefeteig (Stellung nehmen: Zentrum?), Farbe und Temperatur, Leuchtkraft und Beleuchtungsstärke, Beispiel „Sirius vermessen“. Etwa 60 Minuten.",
  "thema": "Astrophysik",
  "schritte": [
   {
    "typ": "text",
    "titel": "Wie weit ist das?",
    "text": "**Was glaubst du?** Niemand war je bei einem Stern. Woher wissen wir trotzdem, wie weit er entfernt und wie heiß er ist?\n\n[[Animation lichtpost]]\n\n| | Woher? |\n| A | Raumsonden waren dort und haben gemessen. |\n| B | Alles steckt in seinem Licht. |\n| C | Das sind nur Schätzungen. |\n\n[[Klick]]\n\n**B stimmt.** Und das Licht ist lange unterwegs: Wir sehen jeden Stern so, wie er **früher** war.\n\n[[Klick]]\n\n**Wie weit kommt das Licht in einem Jahr?**\n\n~ c = 3 · 10⁸ m/s\n~ t = 365 · 24 · 3600 s [[+]] = 3,15 · 10⁷ s\n~ s = c · t [[+]] = 9,5 · 10¹⁵ m\n\n| Einheit | Bedeutung | in Metern |\n| **1 AE** (Astro­nomische Einheit) | [[+]] Abstand Erde–Sonne | [[+]] 1,5 · 10¹¹ m |\n| **1 Lj** (Lichtjahr) | [[+]] Weg des Lichts in einem Jahr | [[+]] 9,5 · 10¹⁵ m |\n| **1 pc** (Parsec) | [[+]] 3,26 Lichtjahre | [[+]] 3,1 · 10¹⁶ m |\n\n> **Lichtjahr**\n> Ein Lichtjahr ist eine **Strecke**, keine Zeit.\n> Wer weit hinausschaut, schaut in die **Vergangenheit**."
   },
   {
    "typ": "text",
    "titel": "Der Daumensprung am Himmel",
    "text": "**Mini-Experiment:** Streck den Daumen aus und schließ abwechselnd das linke und das rechte Auge. Der Daumen springt vor dem Hintergrund. Hol ihn näher heran: Springt er mehr oder weniger?\n\n[[Animation sternsprung]]\n\n[[Klick]]\n\nDie beiden „Augen“ sind die Erde im Jänner und im Juli. Der halbe Sprung heißt **Parallaxe** α. Man misst sie in Bogensekunden: 1″ ist der 3600. Teil von einem Grad.\n\n| α in ″ | 1 | 0,5 | 0,1 |\n| Entfernung L in pc | [[+]] 1 | [[+]] 2 | [[+]] 10 |\n\nHalber Winkel, doppelte Entfernung.\n\n[[Klick]]\n\n> **Entfernung aus der Parallaxe**\n> [[Skizze ph-parallaxe]]\n> ~ L = [[1 | α]]\n> | Zeichen | Bedeutung | Einheit |\n> | L | Entfernung | [L] = 1 pc (Parsec) |\n> | α | Parallaxe | [α] = 1″ (Bogensekunde) |\n> **In Worten:** Halber Winkel: doppelte Entfernung.\n\n[[Klick]]\n\n**Der nächste Stern, Proxima Centauri,** hat α = 0,77″:\n\n~ L = [[1 | 0,77]] [[+]] = 1,3 pc\n~ L = 1,3 · 3,26 Lj [[+]] = 4,2 Lj\n\nSchon beim nächsten Stern ist der Winkel so klein wie eine 1-Euro-Münze in 6 km Entfernung. Der Satellit Gaia misst noch viel kleinere Winkel, so kennt man die Entfernung von mehr als einer Milliarde Sternen. Bei fernen Galaxien hilft nur ein anderer Trick. Er kommt gleich."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Entfernungen",
    "aufgaben": [
     "ph2-as-winkel-tab",
     "as-lichtjahr"
    ]
   },
   {
    "typ": "text",
    "titel": "Der Fingerabdruck im Sternlicht",
    "text": "**Woraus besteht ein Stern?** Zerlegt man sein Licht, fehlen im Regenbogen schmale dunkle Linien.\n\n[[Bild ph-spektren]]\n\n| Schritt | was passiert |\n| 1 | [[+]] Die heiße Oberfläche sendet alle Farben aus. |\n| 2 | [[+]] Das Gas darüber, die Stern­atmosphäre, ist kühler. |\n| 3 | [[+]] Seine Atome schlucken nur die Farben, die zu ihren Energiestufen passen. |\n| 4 | [[+]] Diese Farben fehlen: dunkle Linien. |\n\n[[Klick]]\n\n> **Absorptionslinien**\n> Jedes Element hat sein eigenes Linienmuster, seinen **Fingerabdruck**.\n> So weiß man: Sterne bestehen vor allem aus **Wasserstoff** (rund 73 %) und **Helium** (rund 25 %).\n\nHelium hat man 1868 zuerst in der Sonne entdeckt, erst später auf der Erde. Daher der Name: helios heißt Sonne."
   },
   {
    "typ": "text",
    "titel": "Kommt er näher oder fliegt er weg?",
    "text": "**Vom Rettungsauto kennst du es:** Kommt es näher, klingt das Horn höher. Beim Licht geht das auch.\n\n[[Animation dopplerstern]]\n\n[[Klick]]\n\nDie Linien im Labor kennt man genau. Man vergleicht:\n\n| Linien verschoben nach … | Der Stern … |\n| [[+]] **Rot** | [[+]] entfernt sich |\n| [[+]] **Blau** | [[+]] kommt näher |\n| [[+]] gar nicht | [[+]] behält seinen Abstand |\n\n> **Doppler-Effekt beim Licht**\n> [[Skizze ph-doppler]]\n> Je größer die Verschiebung, desto **schneller**.\n\n[[Klick]]\n\n**Wozu das gut ist:** Manche Sterne wackeln regelmäßig, einmal rot, einmal blau. Dann kreist ein Planet um sie, den man selbst gar nicht sieht.\n\nChristian Doppler aus Salzburg hat den Effekt 1842 vorhergesagt."
   },
   {
    "typ": "text",
    "titel": "Das Weltall geht auf wie ein Hefeteig",
    "text": "**Edwin Hubble** fand in den 1920er-Jahren: Fast alle Galaxien zeigen Rotverschiebung. Sie fliegen von uns weg! Sind wir also der Mittelpunkt?\n\n[[Animation hefeteig]]\n\n[[Klick]]\n\n| Entfernung R in Mpc | 1 | 10 | 100 |\n| Geschwin­digkeit v in km/s | [[+]] 70 | [[+]] 700 | [[+]] 7000 |\n\n10-mal so weit, 10-mal so schnell. 1 Mpc (Megaparsec) sind rund 3 Millionen Lichtjahre.\n\n> **Hubble-Gesetz**\n> ~ v = H · R\n> H ≈ 70 km/s pro Megaparsec\n> Nicht die Galaxien fliegen, der **Raum selbst** dehnt sich aus.\n> **In Worten:** Doppelte Entfernung: Die Galaxie entfernt sich doppelt so schnell.\n\nDas ist der andere Trick: Aus der Rotverschiebung bekommt man v und daraus die Entfernung.\n\n[[Klick]]\n\n**Wie lange ist das her?** Eine Galaxie ist heute 1 Mpc = 3,1 · 10¹⁹ km entfernt und wird mit 70 km/s weitergetragen. Wann war sie bei uns?\n\n~ t = [[R | v]] [[+]] = [[3,1 · 10¹⁹ km | 70 km/s]] [[+]] = 4,4 · 10¹⁷ s\n\nDas sind 14 Milliarden Jahre. Genauer sagt man heute: **13,8 Milliarden Jahre**. Damals war alles dicht beisammen, das war der **Urknall**.\n\n[[Klick]]\n\n**Nimm Stellung:** „Alle fliegen von uns weg, also sind wir das Zentrum.“ Was sagt die Rosine C dazu?"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Spektrum und Hubble",
    "aufgaben": [
     "ph2-as-flucht-tab",
     "ph2-as-linien-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Die Farbe verrät die Temperatur",
    "text": "**Rot ist kühl, Blau ist heiß.** Bei Sternen ist es umgekehrt wie beim Wasserhahn. Warum?\n\n[[Animation gluehkurve]]\n\n[[Klick]]\n\nJe heißer, desto weiter links liegt das Maximum λ_max ([[Lernpfad: Licht als Welle und Wärmestrahlung]]):\n\n| T in K | 2900 | 5800 | 11600 |\n| λ_max in nm | [[+]] 1000 | [[+]] 500 | [[+]] 250 |\n\nDoppelt so heiß, halbe Wellenlänge.\n\n[[Klick]]\n\n**Wega,** der hellste Stern am Sommerhimmel, hat λ_max = 302 nm:\n\n~ T = [[2,9 · 10⁻³ | λ_max]] [[+]] = [[2,9 · 10⁻³ | 302 · 10⁻⁹]] [[+]] = 9600 K\n\nDarum leuchtet sie bläulich weiß.\n\n[[Klick]]\n\n> **Wien’sches Verschiebungsgesetz**\n> ~ λ_max · T = 2,9 · 10⁻³ K·m\n> ~ T = [[2,9 · 10⁻³ K·m | λ_max]]\n> **In Worten:** Doppelte Temperatur: Das Maximum liegt bei der halben Wellenlänge.\n\n[[Klick]]\n\n| Klasse | Farbe | Temperatur | Beispiel |\n| O, B | [[+]] blau | [[+]] über 10 000 K | [[+]] Spica |\n| A, F | [[+]] weiß | [[+]] 6000 bis 10 000 K | [[+]] Sirius |\n| G | [[+]] gelb | [[+]] 5200 bis 6000 K | [[+]] Sonne |\n| K | [[+]] orange | [[+]] 3700 bis 5200 K | [[+]] Arktur |\n| M | [[+]] rot | [[+]] unter 3700 K | [[+]] Antares |\n\nMerkspruch: „Oh, Be A Fine Girl/Guy, Kiss Me.“"
   },
   {
    "typ": "text",
    "titel": "Warum ferne Sterne schwach leuchten",
    "text": "**36 Lichtpunkte gehen durch ein Feld.** Wie viele treffen ein Feld, das doppelt so weit weg ist?\n\n[[Animation lichtflaeche]]\n\n[[Klick]]\n\n| Abstand | 1 | 2 | 3 |\n| Felder | [[+]] 1 | [[+]] 4 | [[+]] 9 |\n| Punkte je Feld | [[+]] 36 | [[+]] 9 | [[+]] 4 |\n\nDoppelter Abstand: ein **Viertel**. Dreifacher Abstand: ein **Neuntel**.\n\n[[Klick]]\n\n**Wie viel Leistung strahlt die Sonne ab?** Bei der Erde treffen auf 1 m² genau 1360 W (**Solarkonstante**). Diese Quadratmeter liegen auf einer riesigen Kugel mit dem Radius R = 1,5 · 10¹¹ m:\n\n~ A = 4 · R² · π [[+]] = 4 · (1,5 · 10¹¹)² · π [[+]] = 2,8 · 10²³ m²\n~ L = A · E [[+]] = 2,8 · 10²³ · 1360 W [[+]] = 3,8 · 10²⁶ W\n\nIn einer Sekunde ist das mehr Energie, als die ganze Menschheit in 500 000 Jahren braucht.\n\n[[Klick]]\n\n> **Leuchtkraft und Beleuchtungsstärke**\n> [[Skizze ph-leuchtkraft]]\n> ~ L = 4 · R² · π · E\n> | Zeichen | Bedeutung | Einheit |\n> | L | Leuchtkraft: gesamte Leistung des Sterns | [L] = 1 W |\n> | E | Beleuch­tungs­stärke: kommt bei uns auf 1 m² an | [E] = 1 W/m² |\n> | R | Abstand vom Stern | [R] = 1 m |\n> **In Worten:** Gleich hell am Himmel, aber doppelt so weit weg: Der Stern strahlt in Wirklichkeit **viermal** so viel ab."
   },
   {
    "typ": "text",
    "titel": "Sirius vermessen, ohne vom Sessel aufzustehen",
    "text": "**Sirius ist der hellste Stern am Nachthimmel.** Drei Dinge hat man gemessen:\n\n| Messung | Wert |\n| Maximum im Spektrum λ_max | [[+]] 293 nm |\n| Beleuch­tungs­stärke E bei uns | [[+]] 1,17 · 10⁻⁷ W/m² |\n| Entfernung R (Parallaxe) | [[+]] 8,14 · 10¹⁶ m |\n\n[[Klick]]\n\n**1. Wie heiß ist er?**\n\n~ T = [[2,9 · 10⁻³ | 293 · 10⁻⁹]] [[+]] = 9900 K\n\n[[Klick]]\n\n**2. Wie viel strahlt er ab?**\n\n~ L = 4 · R² · π · E [[+]] = 4 · (8,14 · 10¹⁶)² · π · 1,17 · 10⁻⁷ [[+]] = 9,7 · 10²⁷ W\n\n[[Klick]]\n\n**3. Wie groß ist er?** Ein heißer Körper strahlt umso mehr ab, je größer seine Oberfläche ist, und noch viel stärker, je heißer er ist:\n\n> **Stefan-Boltzmann-Gesetz**\n> ~ L = σ · 4 · r² · π · T⁴\n> σ = 5,67 · 10⁻⁸ W/(m²·K⁴)\n> **In Worten:** Doppelter Radius: **viermal** so viel Leuchtkraft. Doppelte Temperatur: **16-mal** so viel.\n\n~ r² = [[L | 4 · π · σ · T⁴]] [[+]] = [[9,7 · 10²⁷ | 4 · π · 5,67 · 10⁻⁸ · 9900⁴]] [[+]] = 1,42 · 10¹⁸ m²\n~ r = √(1,42 · 10¹⁸) [[+]] = 1,2 · 10⁹ m\n\n[[Klick]]\n\n**Vergleich mit der Sonne:**\n\n| | Sonne | Sirius | Vergleich |\n| Temperatur | 5800 K | [[+]] 9900 K | [[+]] 1,7-mal so heiß |\n| Leuchtkraft | 3,8 · 10²⁶ W | [[+]] 9,7 · 10²⁷ W | [[+]] 25-mal so stark |\n| Radius | 7 · 10⁸ m | [[+]] 1,2 · 10⁹ m | [[+]] 1,7-mal so groß |\n\n**Kann man das überprüfen?** Ja, an der Sonne: Man rechnet genauso und bekommt fast genau den Radius, den man auch direkt messen kann."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 3: Sterne vermessen",
    "aufgaben": [
     "ph2-as-abstand-tab",
     "as-farbe"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Einheiten | 1 AE = 1,5 · 10¹¹ m; 1 Lj = 9,5 · 10¹⁵ m (Strecke!); 1 pc = 3,26 Lj |\n> | Parallaxe | L = 1/α; halber Winkel, doppelte Entfernung |\n> | Dunkle Linien | Finger­abdruck der Elemente in der Stern­atmosphäre |\n> | Doppler | nach Rot: entfernt sich; nach Blau: kommt näher |\n> | Hubble | v = H · R; der Raum dehnt sich aus; Urknall vor 13,8 Mrd. Jahren |\n> | Wien | λ_max · T = 2,9 · 10⁻³ K·m; rot kühl, blau heiß |\n> | Leuchtkraft | L = 4 · R² · π · E; doppelter Abstand: ein Viertel |\n> | Stefan-Boltzmann | L = σ · 4 · r² · π · T⁴; daraus die Größe des Sterns |\n\n**Rückblick:** Woher kennen wir die Temperatur, die Leuchtkraft und die Größe von Sirius? Und wie prüft man, ob die Methode stimmt?\n\n**Weiter:** Trägt man Leuchtkraft und Temperatur vieler Sterne in ein Diagramm ein, kann man ihr Leben ablesen: [[Lernpfad: Leben und Tod der Sterne: das Hertzsprung-Russell-Diagramm]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph2-as-st-parallaxe-mc",
     "ph2-as-st-pollux-tab",
     "ph2-as-st-zentrum-mc"
    ]
   }
  ]
 },
 {
  "id": "v-ph2-sterne",
  "m": 2,
  "v": 1,
  "neu": "Fassung 1 (30.12.2026): Einstieg mit Konzeptfrage, Messstation zum Mitmessen, Stellung nehmen, Selbsttest.",
  "titel": "Leben und Tod der Sterne: das Hertzsprung-Russell-Diagramm",
  "beschr": "Gravitation gegen Gasdruck, Sternentstehung, das HRD Stern für Stern, Größe ablesen (Antares), die Wette um die Lebensdauer, Roter Riese, Supernova, Weißer Zwerg, Neutronenstern und Schwarzes Loch, Stellung nehmen: Sternenstaub. Etwa 60 Minuten.",
  "thema": "Astrophysik",
  "schritte": [
   {
    "typ": "text",
    "titel": "Warum fällt die Sonne nicht zusammen?",
    "text": "**Was glaubst du?** Die Gravitation zieht alle Teile der Sonne zur Mitte, seit 4,6 Milliarden Jahren. Warum ist sie noch nicht zusammengestürzt?\n\n[[Animation sterngleichgewicht]]\n\n| | Warum? |\n| A | Sie dreht sich. |\n| B | Der heiße Gasdruck hält dagegen. |\n| C | Sie ist innen hohl. |\n\n[[Klick]]\n\n**B stimmt.** Das ganze Leben eines Sterns ist ein Kräftemessen:\n\n| | wirkt | wird stärker bei |\n| **Gravitation** | [[+]] nach innen | [[+]] mehr Masse |\n| **Gasdruck** | [[+]] nach außen | [[+]] höherer Temperatur |\n\n> **Gleichgewicht im Stern**\n> [[Skizze ph-gleichgewicht]]\n> Die **Kernfusion** heizt nach. Darum bleiben beide gleich stark.\n> Geht der Brennstoff aus, gewinnt die **Gravitation**."
   },
   {
    "typ": "text",
    "titel": "Wie ein Stern entsteht",
    "text": "**Am Anfang ist eine kalte Wolke** aus Wasserstoff, Helium und etwas Staub.\n\n[[Bild ph-geburt]]\n\n| Schritt | was passiert |\n| 1 | [[+]] Die Gravitation zieht die Wolke zusammen. Dabei wird sie heiß. |\n| 2 | [[+]] Sie dreht sich immer schneller, wie die Eisläuferin mit angelegten Armen. Außen bleibt eine Scheibe. |\n| 3 | [[+]] Bei 10 Millionen Grad zündet die Fusion: Der Stern leuchtet. Aus der Scheibe werden Planeten. |\n\n[[Klick]]\n\n**Wetten wir?** Ein Stern mit 10 Sonnenmassen hat 10-mal so viel Brennstoff wie die Sonne. Tom wettet, dass er auch 10-mal so lang leuchtet. Mia wettet dagegen. Wer gewinnt? Die Antwort kommt nach der ersten Übung."
   },
   {
    "typ": "text",
    "titel": "Ein Diagramm für alle Sterne",
    "text": "**Um 1910 hatten Hertzsprung und Russell dieselbe Idee:** Jeder Stern bekommt einen Punkt, nach oben die Leuchtkraft, nach rechts die Temperatur. Liegen die Punkte kreuz und quer?\n\n[[Animation hrdwachst]]\n\n[[Klick]]\n\nNein, sie liegen in drei Gruppen:\n\n| Gruppe | Lage | Bedeutung |\n| **Hauptreihe** | [[+]] Diagonale | [[+]] 90 % aller Sterne, auch die Sonne |\n| **Riesen** | [[+]] rechts oben | [[+]] kühl, aber riesig |\n| **Weiße Zwerge** | [[+]] links unten | [[+]] heiß, aber so klein wie die Erde |\n\nL☉ heißt: Leuchtkraft der Sonne."
   },
   {
    "typ": "text",
    "titel": "Wie groß ist der Stern? Das Diagramm weiß es",
    "text": "**Zwei Sterne sind gleich heiß.** Dann leuchtet jeder Quadratmeter gleich stark. Einer hat aber die 100-fache Leuchtkraft:\n\n[[Bild ph-hrd]]\n\n| | Leuchtkraft | Oberfläche | Radius |\n| Stern 1 | 1 | 1 | 1 |\n| Stern 2 | 100 | [[+]] 100 | [[+]] 10 |\n\nEr muss 100-mal so viel Fläche haben, also den 10-fachen Radius.\n\n[[Klick]]\n\n> **Größe im HRD**\n> ~ L = σ · 4 · r² · π · T⁴\n> **In Worten:** Übereinander im Diagramm heißt: gleich heiß. Der obere Stern strahlt mehr ab, also ist er **größer**.\n> Rechts oben stehen die **größten**, links unten die **kleinsten** Sterne.\n\n[[Klick]]\n\n**Wie groß ist Antares,** das rote Herz des Skorpions? Er hat 76 000 L☉ und nur 3600 K, die Sonne 5800 K.\n\nWäre er so heiß wie die Sonne:\n\n~ r = √(76 000) [[+]] = 276 Sonnenradien\n\nEr ist aber kühler, jeder Quadratmeter leuchtet schwächer. Also muss er noch größer sein:\n\n~ r = 276 · ([[5800 | 3600]])² [[+]] = 276 · 2,6 [[+]] = 718 Sonnenradien\n\nRund 700 Sonnenradien: An der Stelle der Sonne würde er Merkur, Venus, Erde und Mars verschlucken."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Im HRD lesen",
    "aufgaben": [
     "as-hrd-klick",
     "ph2-as-hrd-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Wer lebt länger?",
    "text": "**Jetzt wird die Wette aufgelöst.**\n\n[[Animation sterntank]]\n\n[[Klick]]\n\n| | Sonne | Stern mit 10 Sonnen­massen |\n| Brennstoff | 1 | [[+]] 10-mal so viel |\n| Verbrauch | 1 | [[+]] 5000-mal so viel |\n\n~ t = [[10 | 5000]] · 10 Mrd. Jahre [[+]] = 0,02 Mrd. Jahre [[+]] = 20 Mio. Jahre\n\nMia gewinnt. Der große Stern ist wie ein Sportwagen: großer Tank, aber ständig an der Zapfsäule.\n\n[[Klick]]\n\n**Warum verbraucht er so viel?** Mehr Masse, stärkere Gravitation. Er braucht mehr Gasdruck, also eine höhere Temperatur im Kern. Dann läuft die Fusion viel schneller ([[Lernpfad: Kernfusion]]).\n\n| Stern | Farbe | Lebensdauer |\n| 0,1 Sonnen­massen | [[+]] rot, 3000 K | [[+]] über 1000 Mrd. Jahre |\n| 1 Sonnenmasse | [[+]] gelb, 5800 K | [[+]] 10 Mrd. Jahre |\n| 10 Sonnen­massen | [[+]] blau, 25 000 K | [[+]] 20 Mio. Jahre |\n\n> **Masse und Lebensdauer**\n> Je **größer** die Masse, desto **kürzer** lebt der Stern."
   },
   {
    "typ": "text",
    "titel": "Die Sonne wird ein Roter Riese",
    "text": "**Und wie geht es mit unserer Sonne weiter?**\n\n[[Animation sonnenleben]]\n\n[[Klick]]\n\n| Zeit | was passiert |\n| heute | [[+]] Hauptreihe: Im Kern wird Wasser­stoff zu Helium. |\n| in 5 Mrd. Jahren | [[+]] Der Wasser­stoff im Kern ist aus. |\n| danach | [[+]] Der Kern schrumpft und wird **heißer**. |\n| | [[+]] Rundherum brennt der Wasser­stoff weiter, die Hülle bläht sich auf. |\n| | [[+]] Außen wird sie kühler und rot: ein **Roter Riese**. |\n\n[[Bild ph-riesenbau]]\n\nMerkur und Venus werden verschluckt. Die Erde ist da schon längst unbewohnbar.\n\n[[Klick]]\n\nIm Kern hat es dann 100 Millionen Grad. Jetzt zündet **Helium** und wird zu Kohlenstoff und Sauerstoff.\n\n> **Roter Riese**\n> Kern: klein und sehr heiß. Hülle: riesig und kühl.\n> Kühl und trotzdem hell, weil die **Oberfläche** so groß ist."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Leben der Sterne",
    "aufgaben": [
     "ph2-as-tank-tab",
     "as-hrd-riese"
    ]
   },
   {
    "typ": "text",
    "titel": "Wie Sterne enden",
    "text": "**Leichte Sterne gehen leise, schwere mit einem Knall.** Was passiert in einem schweren Stern?\n\n[[Animation supernova]]\n\n[[Klick]]\n\n**Beim Eisen ist Schluss:** Es hat fast die größte Bindungsenergie pro Nukleon ([[Lernpfad: Bindungsenergie und Massendefekt]]). Verschmelzen bringt keine Energie mehr. Der Kern stürzt in Sekundenbruchteilen zusammen, die Hülle explodiert.\n\n[[Klick]]\n\n> **Die Masse entscheidet**\n> [[Skizze ph-sternleben]]\n\n[[Klick]]\n\n| Überrest | wie groß | wie schwer |\n| **Weißer Zwerg** | [[+]] wie die Erde | [[+]] halbe bis 1,4 Sonnen­massen |\n| **Neutronen­stern** | [[+]] 20 km, wie Wien | [[+]] 1,4 bis 3 Sonnen­massen |\n| **Schwarzes Loch** | [[+]] ab 9 km Radius | [[+]] mehr als 3 Sonnen­massen |\n\nEin **Planetarischer Nebel** hat nichts mit Planeten zu tun. Er ist die abgestoßene Hülle eines Sterns und sah in alten Fernrohren nur so rund aus. Den Hantelnebel im Sternbild Fuchs sieht man schon mit einem guten Fernglas."
   },
   {
    "typ": "text",
    "titel": "Sind wir Sternenstaub?",
    "text": "**Woher kommen die Atome in deinem Körper?** Nach dem Urknall gab es fast nur Wasserstoff und Helium.\n\n| Element | im Körper | entstanden in |\n| Wasser­stoff | im Wasser | [[+]] im Urknall |\n| Kohlen­stoff, Sauer­stoff | überall | [[+]] in Sternen, bei der Fusion |\n| Eisen | im Blut | [[+]] in schweren Sternen und Super­novae |\n| Iod | in der Schilddrüse | [[+]] vor allem bei Kollisionen von Neutronensternen |\n\n[[Klick]]\n\nBeim Tod der Sterne werden die Elemente im Weltall verteilt. Daraus entstehen neue Sterne, Planeten und irgendwann du.\n\n**Nimm Stellung:** „Wir sind Sternenstaub.“ Ist das Poesie oder Physik?"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 3: Wie Sterne enden",
    "aufgaben": [
     "ph2-as-ende-zuord",
     "ph2-as-neutronenstern-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Gleich­gewicht | Gravitation nach innen, Gasdruck nach außen; die Fusion heizt nach |\n> | Entste­hung | Wolke fällt zusammen, Scheibe, Zündung bei 10 Mio. Grad |\n> | HRD | oben leuchtstark, rechts kühl; Hauptreihe, Riesen, Weiße Zwerge |\n> | Größe | gleich heiß, aber heller heißt größer; Riesen rechts oben |\n> | Lebensdauer | mehr Masse, kürzeres Leben: Sonne 10 Mrd. Jahre, 10 Sonnen­massen 20 Mio. Jahre |\n> | Roter Riese | Kern schrumpft und wird heißer, Hülle bläht sich auf |\n> | Ende | bis 8 Sonnen­massen Weißer Zwerg; schwerer: Supernova, dann Neutronen­stern oder Schwarzes Loch |\n\n**Rückblick:** Warum hat Tom die Wette verloren? Und was hält die Sonne heute auf, damit sie nicht zusammenstürzt?\n\n**Weiter:** Woher die Energie kommt, steht im [[Lernpfad: Kernfusion]]. Wie man Temperatur und Leuchtkraft misst, im [[Lernpfad: Sternlicht vermessen: Entfernung, Temperatur, Leuchtkraft]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph2-as-st-tagebuch-luecke",
     "as-hrd-ende",
     "ph2-as-st-antares-mc"
    ]
   }
  ]
 }
]
