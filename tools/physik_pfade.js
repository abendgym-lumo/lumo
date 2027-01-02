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
    "text": "**Mia fährt mit dem E-Scooter, 5 m in jeder Sekunde.** Wie wird das Weg-Zeit-Diagramm ihrer Fahrt aussehen? Skizziere es zuerst ins Heft, dann lass Mia losfahren.\n\n[[Animation gleichst]]\n\n[[Klick]]\n\nIn gleichen Zeiten legt Mia gleiche Wege zurück. So eine Bewegung heißt **gleichförmig**. Im Diagramm entsteht eine **Gerade**.\n\n[[Klick]]\n\n**Was sagt die Steigung dieser Geraden?** Wir lesen zwei Punkte ab:\n\n[[Bild ph-st-dreieck]]\n\n| Zeit t | 5 s | 8 s |\n| Weg s | [[+]] 25 m | [[+]] 40 m |\n\n~ Δs = 40 m − 25 m = 15 m\n~ Δt = 8 s − 5 s = 3 s\n~ Steigung = [[Δs | Δt]] = [[15 m | 3 s]] = 5 m/s\n\n[[Klick]]\n\nDas ist genau Mias Geschwindigkeit.\n\n> **Im Weg-Zeit-Diagramm ist die Steigung die Geschwindigkeit.**\n> ~ v = [[Δs | Δt]]\n> **In Worten:** Je steiler die Linie, desto größer die Geschwindigkeit."
   },
   {
    "typ": "text",
    "titel": "Was zeigt Mias Tacho?",
    "text": "**Mia fährt noch einmal, immer mit 5 m/s.** Wie sieht jetzt das Geschwindigkeit-Zeit-Diagramm aus? Achte auf die Fläche unter der blauen Linie.\n\n[[Animation gleichvt]]\n\n[[Klick]]\n\n**Wie groß ist diese Fläche?** Sie ist ein Rechteck.\n\n[[Bild ph-fl-rechteck]]\n\n~ t = 10 s\n~ v = 5 m/s\n~ Fläche: s = v · t\n~ s = 5 · 10 = 50 m\n\n[[Klick]]\n\nSo weit ist Mia in 10 s gefahren: Die Fläche unter der Linie ist der **Weg**.\n\n[[Klick]]\n\n> **Gleichförmige Bewegung (gleichförmige Translation):** Die Geschwindigkeit bleibt nach Betrag und Richtung gleich.\n> ~ s = v · t\n> | Weg-Zeit-Diagramm | Geschwin­digkeit-Zeit-Diagramm |\n> | [[Skizze ph-mb-st1]] | [[Skizze ph-mb-vt1]] |\n> | Gerade, **Steigung = Geschwin­digkeit** | waagrechte Linie, **Fläche = Weg** |\n> **In Worten:** Je schneller und je länger du unterwegs bist, desto weiter kommst du."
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
    "text": "**Tom steht an der Ampel, sie wird grün.** Schau zuerst nur auf die Straße: Wie viele Meter schafft er in der 1. Sekunde, wie viele in der 2., in der 3.?\n\n[[Animation anfahrtv]]\n\n[[Klick]]\n\n| Sekunde | 1. | 2. | 3. | 4. |\n| Weg in dieser Sekunde | [[+]] 1 m | [[+]] 3 m | [[+]] 5 m | [[+]] 7 m |\n\n[[Klick]]\n\nTom wird also immer schneller.\n\n[[Klick]]\n\n**Wie stark ändert sich seine Geschwindigkeit?** Wir lesen im Diagramm zwei Punkte ab:\n\n[[Bild ph-vt-dreieck]]\n\n| Zeit t | 2 s | 5 s |\n| Geschwin­digkeit v | [[+]] 4 m/s | [[+]] 10 m/s |\n\n~ Δv = 10 m/s − 4 m/s = 6 m/s\n~ Δt = 5 s − 2 s = 3 s\n~ a = [[Δv | Δt]] = [[6 m/s | 3 s]] = 2 m/s²\n\n[[Klick]]\n\nIn jeder Sekunde wird Tom um 2 m/s schneller. Das ist seine **Beschleunigung a**.\n\n[[Klick]]\n\n> **Beschleunigung:** Änderung der Geschwindigkeit pro Zeit.\n> ~ a = [[Δv | Δt]]\n> | Zeichen | Bedeutung | Einheit |\n> | a | Beschleu­nigung | [a] = 1 m/s pro s = 1 m/s² |\n> | Δv | Änderung von v | [Δv] = 1 m/s |\n> | Δt | Zeit dafür | [Δt] = 1 s |\n> Beim Bremsen ist Δv negativ (Verzögerung).\n> **In Worten:** Je rascher sich v ändert, desto größer ist a."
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
    "text": "**Tom und Mia schieben zwei leere Einkaufswagen an. Mia schiebt doppelt so fest. Um wie viel schneller wird ihr Wagen?** Was glaubst du? Gib dann Waren in Mias Wagen: Was ändert sich mit der Masse?\n\n[[Animation schieben]]\n\n[[Klick]]\n\n**Um wie viel wird der Wagen in jeder Sekunde schneller?**\n\n| Kraft F | Masse m | Beschleu­nigung a |\n| 20 N | 20 kg | [[+]] 1 m/s² |\n| 40 N | 20 kg | [[+]] 2 m/s² |\n| 20 N | 40 kg | [[+]] 0,5 m/s² |\n| 40 N | 40 kg | [[+]] 1 m/s² |\n\n[[Klick]]\n\nDoppelte Kraft, doppelte Beschleunigung. Doppelte Masse, halbe Beschleunigung. Beides doppelt: gleich schnell.\n\n[[Klick]]\n\n**Wir multiplizieren Masse und Beschleunigung:**\n\n~ 20 · 1 = 20\n~ 20 · 2 = 40\n~ 40 · 0,5 = 20\n\nDas ist jedes Mal genau die Kraft.\n\n[[Klick]]\n\n> **2. Newtonsches Gesetz (dynamisches Grundgesetz):**\n> ~ F = m · a\n> | Zeichen | Bedeutung | Einheit |\n> | F | Kraft | [F] = 1 kg · m/s² = 1 N (Newton) |\n> | m | Masse | [m] = 1 kg |\n> | a | Beschleu­nigung | [a] = 1 m/s² |\n> **In Worten:** Je mehr Kraft, desto mehr Beschleunigung. Je mehr Masse, desto weniger.\n\n1 N ist ungefähr die Gewichtskraft einer Tafel Schokolade (100 g)."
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
    "text": "**Auf dem Mond „wiegt“ eine Astronautin nur ein Sechstel. Hat sie dort auch nur ein Sechstel ihrer Masse?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-gewicht]]\n\n| | Masse m | Gewichts­kraft F_G |\n| Was ist das? | wie träge und wie schwer ein Körper ist | Kraft, mit der ein Himmels­körper an ihm zieht |\n| Einheit | [m] = 1 kg | [F_G] = 1 N |\n| auf dem Mond | [[+]] gleich wie auf der Erde | [[+]] nur ein Sechstel |\n\n[[Klick]]\n\n**Wie groß ist die Gewichtskraft auf 60 kg?** Der **Ortsfaktor g** sagt, mit wie viel Newton 1 kg angezogen wird:\n\n| Ort | g gemessen | zum Kopfrechnen |\n| Erde | 9,81 N/kg | [[+]] rund 10 N/kg |\n| Mond | 1,62 N/kg | [[+]] rund ein Sechstel davon |\n\n~ Erde: F_G ≈ 60 · 10 = 600 N\n~ Mond: F_G ≈ 600 : 6 = 100 N\n\n[[Klick]]\n\n> **Gewichtskraft:**\n> ~ F_G = m · g\n> | Zeichen | Bedeutung | Einheit |\n> | F_G | Gewichts­kraft | [F_G] = 1 N |\n> | m | Masse | [m] = 1 kg |\n> | g | Ortsfaktor | [g] = 1 N/kg = 1 m/s² |\n> g ist dieselbe Zahl wie die Fallbeschleunigung.\n> **In Worten:** Je mehr Masse und je größer der Ortsfaktor, desto größer die Gewichtskraft."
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
    "text": "**Ein Zwergseidenäffchen (100 g) hängt an einer Feder, sie wird 5 cm länger. Was passiert, wenn doppelt so viele daran hängen?** Was glaubst du?\n\n[[Animation federdia]]\n\n[[Klick]]\n\n| F in N | 0 | 1 | 2 | 3 | 4 | 5 |\n| x in cm | 0 | [[+]] 5 | [[+]] 10 | [[+]] 15 | [[+]] 20 | [[+]] 25 |\n\nDoppelte Kraft, doppelte Verlängerung: Der Graph ist eine **Gerade**.\n\n[[Klick]]\n\n**Welche Kraft bräuchte man für einen ganzen Meter?** Wir nehmen den Punkt bei 4 N:\n\n~ F = 4 N\n~ x = 20 cm = 0,2 m\n~ [[F | x]] = [[4 | 0,2]] = 20 N/m\n\nBei jedem anderen Punkt kommt dasselbe heraus. Diese Zahl heißt **Federkonstante k**.\n\n[[Klick]]\n\n**Jetzt zeichnen wir F nach oben und x nach rechts.** Ist die Gerade bei einer härteren Feder steiler oder flacher?\n\n[[Klick]]\n\nSteiler, denn für jeden Meter braucht man mehr Kraft. **Die Steigung der Geraden ist k.**\n\n[[Klick]]\n\n> **Federkraft (Hookesches Gesetz):**\n> [[Skizze ph-mb-feder]]\n> ~ F = k · x\n> | Zeichen | Bedeutung | Einheit |\n> | F | Kraft | [F] = 1 N |\n> | k | Feder­konstante = Steigung der Geraden | [k] = 1 N/m |\n> | x | Verlän­gerung (Dehnung) | [x] = 1 m |\n> Gilt nur, solange die Feder nicht überdehnt wird. Die Feder zieht zurück, darum schreibt man auch F = −k · x.\n> **In Worten:** Je härter die Feder und je weiter sie gedehnt ist, desto größer die Kraft.\n\nBeschriftet man die Feder in Newton statt in Zentimetern, hat man einen **Kraftmesser**. So arbeitet auch die Küchenwaage."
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
    "text": "**Tom zieht eine Kiste (50 kg) über den Boden. Muss er gleich fest ziehen wie zum Hochheben?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-kiste]]\n\nNein, viel weniger. Wie viel, sagt die **Reibungszahl μ** („mü“). Holz auf Holz hat etwa μ = 0,4:\n\n~ F_G ≈ 50 · 10 = 500 N\n~ F_N = 500 N\n~ F_R = 0,4 · 500 = 200 N\n\nMit 200 N rutscht die Kiste gleichförmig weiter.\n\n[[Klick]]\n\n> **Reibungskraft:**\n> ~ F_R = μ · F_N\n> | Zeichen | Bedeutung | Einheit |\n> | F_R | Reibungskraft | [F_R] = 1 N |\n> | μ | Reibungszahl, je nach Oberflächen | ohne Einheit |\n> | F_N | Normal­kraft: wie fest es aufdrückt | [F_N] = 1 N |\n> **In Worten:** Je größer die Reibungszahl und je fester es aufdrückt, desto größer die Reibung.\n> **Drei Arten:**\n> | Haft­reibung | Gleit­reibung | Roll­reibung |\n> | nichts rutscht | es rutscht | es rollt |\n> | am größten | kleiner | viel kleiner |\n\n[[Klick]]\n\n**Ein Auto bremst. Haftet der Reifen auf der Straße, rutscht er oder rollt er nur?** Was glaubst du?\n\n[[Klick]]\n\nEr **haftet**: Die Stelle, die gerade den Boden berührt, steht für einen Moment still. Die Rollreibung ist viel kleiner, rund 0,01.\n\n| Straße | trocken | nass | Schnee | Eis |\n| μ (Haft­reibung) | [[+]] 0,8 | [[+]] 0,5 | [[+]] 0,2 | [[+]] 0,1 |\n\n[[Klick]]\n\n**Reibung ist nicht nur lästig.** Ohne sie könntest du nicht gehen, nicht bremsen und keinen Knoten binden.\n\n**Und ABS?** Es verhindert, dass die Räder blockieren. Blockierte Reifen rutschen nur, und Haften bremst besser als Gleiten."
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
    "text": "**Tom trägt einen schweren Koffer durch den Bahnhof, dann hebt er ihn in den Zug. Wann verrichtet er physikalische Arbeit am Koffer?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-koffer]]\n\n| | Tragen | Heben |\n| Kraft zeigt | [[+]] nach oben | [[+]] nach oben |\n| Weg zeigt | [[+]] waagrecht | [[+]] nach oben |\n| Arbeit? | [[+]] nein | [[+]] **ja** |\n\n[[Klick]]\n\nTragen ist anstrengend, aber keine Arbeit am Koffer. Arbeit gibt es nur, wenn die Kraft **entlang des Weges** wirkt.\n\n[[Klick]]\n\n> **Arbeit = Kraft mal Weg:**\n> ~ W = F · s\n> | Zeichen | Bedeutung | Einheit |\n> | W | Arbeit | [W] = 1 N · m = 1 J (Joule) |\n> | F | Kraft in Wegrichtung | [F] = 1 N |\n> | s | Weg | [s] = 1 m |\n> **In Worten:** Je größer die Kraft und je länger der Weg, desto mehr Arbeit.\n\nEin Joule ist wenig: eine Tafel Schokolade (1 N) um 1 m heben."
   },
   {
    "typ": "text",
    "titel": "Arbeit ist eine Fläche",
    "text": "**Tom schiebt eine Kiste mit 200 N 5 m weit. Mia spannt eine Feder 0,4 m weit, am Ende braucht sie auch 200 N. Wer verrichtet mehr Arbeit?** Was glaubst du?\n\n[[Animation arbeitflaeche]]\n\n[[Klick]]\n\n**Kiste:** Die Kraft ist immer gleich, das ergibt ein Rechteck.\n\n~ W = F · s [[+]] = 200 · 5 [[+]] = 1000 J\n\n[[Klick]]\n\n**Feder:** Die Kraft wächst von 0 bis 200 N, das ergibt ein halbes Rechteck.\n\n~ W = [[F · s | 2]] [[+]] = [[200 · 0,4 | 2]] [[+]] = 40 J\n\n[[Klick]]\n\n> **Arbeit = Fläche im F-s-Diagramm**\n\n[[Klick]]\n\n**Die wichtigsten Formen der Arbeit:**\n\n| Arbeit | Formel | Beispiel |\n| Heben | m · g · h | [[+]] 70 kg um 3 m, g ≈ 10 m/s²: 70 · 10 · 3 = 2100 J |\n| Beschleunigen | [[m · v² | 2]] | [[+]] 80 kg auf 5 m/s: [[80 · 25 | 2]] = 1000 J |\n| Feder spannen | [[k · x² | 2]] | [[+]] 500 N/m um 0,4 m: [[500 · 0,16 | 2]] = 40 J |\n| gegen Reibung schieben | F_R · s | [[+]] 200 N über 5 m: 1000 J |"
   },
   {
    "typ": "text",
    "titel": "In der Halfpipe",
    "text": "**Tom rollt in 3,2 m Höhe los. Wie hoch kommt er auf der anderen Seite?** Was glaubst du: höher, gleich hoch oder weniger hoch?\n\n[[Animation halfpipe]]\n\n[[Klick]]\n\nOhne Reibung **genau gleich hoch**. Rechnen wir mit (Tom und Board: 50 kg):\n\n| | oben | halbe Höhe | unten |\n| Höhe h | 3,2 m | 1,6 m | 0 m |\n| m · g · h | [[+]] 1600 J | [[+]] 800 J | [[+]] 0 J |\n| Bewegung | [[+]] 0 J | [[+]] 800 J | [[+]] 1600 J |\n| Summe | [[+]] **1600 J** | [[+]] **1600 J** | [[+]] **1600 J** |\n\n[[Klick]]\n\n> **Energie** ist gespeicherte Arbeit, darum dieselbe Einheit: [E] = 1 J\n> | Energieform | Formel |\n> | Lageenergie (potenzielle Energie) | E_pot = m · g · h |\n> | Bewegungs­energie (kinetische Energie) | E_kin = [[m · v² | 2]] |\n> | Spann­energie (elastische Energie) | E_el = [[k · x² | 2]] |\n> **Ohne Reibung** und Luftwiderstand bleibt die Summe dieser drei gleich.\n> **In Worten:** Je höher, desto mehr Lageenergie. Je schneller, desto mehr Bewegungsenergie. Je stärker gespannt, desto mehr Spannenergie."
   },
   {
    "typ": "text",
    "titel": "Wie schnell ist Tom unten?",
    "text": "**Oben ist alles Lageenergie, unten alles Bewegungsenergie. Daraus können wir die Geschwindigkeit berechnen.**\n\n[[Bild ph-halfpipe-v]]\n\n~ E_kin = E_pot\n~ [[m · v² | 2]] = m · g · h | : m\n~ [[v² | 2]] = g · h | · 2\n~ v² = 2 · g · h\n~ v = √(2 · g · h)\n\n[[Klick]]\n\n**Mit h = 3,2 m:**\n\n~ v ≈ √(2 · 10 · 3,2) [[+]] = √64 [[+]] = 8 m/s\n\n[[Klick]]\n\nDie Masse hat sich weggekürzt. Ein schwerer Skater ist unten genauso schnell wie ein leichter, wie beim freien Fall.\n\n[[Klick]]\n\n> **Start aus der Ruhe in der Höhe h, ohne Reibung:**\n> ~ v = √(2 · g · h)\n> Das gilt für jede Form der Bahn: Halfpipe, Rutsche, freier Fall.\n> **In Worten:** Je höher der Start, desto schneller bist du unten. Die Masse ist egal."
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
    "text": "**Tom und Mia ziehen beim Umzug gleich schwere Kisten in den zweiten Stock. Tom braucht halb so lang. Wer verrichtet mehr Arbeit?** Was glaubst du?\n\n[[Animation kistenzug]]\n\n[[Klick]]\n\n| | Tom | Mia |\n| Masse | [[+]] 20 kg | [[+]] 20 kg |\n| Höhe | [[+]] 6 m | [[+]] 6 m |\n| Arbeit m · g · h (mit g ≈ 10) | [[+]] 1200 J | [[+]] 1200 J |\n| Zeit | [[+]] 4 s | [[+]] 8 s |\n\nBeide verrichten **gleich viel** Arbeit. Tom schafft sie aber in der halben Zeit.\n\n[[Klick]]\n\n**Arbeit pro Sekunde:**\n\n~ Tom: [[1200 | 4]] = 300 J/s = 300 W\n~ Mia: [[1200 | 8]] = 150 J/s = 150 W\n\nIm Diagramm ist das die **Steigung** der Linie.\n\n[[Klick]]\n\n> **Leistung = Arbeit durch Zeit:**\n> ~ P = [[W | t]]\n> | Zeichen | Bedeutung | Einheit |\n> | P | Leistung | [P] = 1 J/s = 1 W (Watt) |\n> | W | Arbeit oder umgewandelte Energie | [W] = 1 J |\n> | t | Zeit | [t] = 1 s |\n> **In Worten:** Je mehr Arbeit in je kürzerer Zeit, desto größer die Leistung."
   },
   {
    "typ": "text",
    "titel": "Wie viel ist ein Watt?",
    "text": "**Ordne zuerst selbst: Mensch, Auto, Föhn, Donaukraftwerk, Pferd. Wer leistet am wenigsten?**\n\n[[Klick]]\n\n| | Leistung |\n| Mensch beim gemütlichen Radeln | [[+]] 100 W |\n| Pferd (1 PS) | [[+]] 735 W |\n| Mensch im Sprint, ganz kurz | [[+]] 1000 W |\n| Föhn | [[+]] 2000 W = 2 kW |\n| Auto | [[+]] 100 000 W = 100 kW |\n| Donau­kraftwerk Freudenau | [[+]] 170 000 000 W = 170 MW |\n\n[[Klick]]\n\n**Mini-Experiment:** Wie groß ist deine Leistung? Mach zehn Kniebeugen so schnell du kannst, jemand stoppt die Zeit. Bei jeder hebst du dich um rund 0,5 m.\n\n[[Klick]]\n\n**Beispiel mit 70 kg und 15 s:**\n\n~ W ≈ 10 · 70 · 10 · 0,5 = 3500 J\n~ P = [[3500 | 15]] ≈ 230 W\n\nWer von euch schafft mehr?"
   },
   {
    "typ": "text",
    "titel": "Die Kilowattstunde",
    "text": "**Was braucht mehr Energie: eine halbe Stunde föhnen oder zehn Stunden am Laptop arbeiten?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-kwh]]\n\n| | Föhn | Laptop |\n| Leistung | [[+]] 2 kW | [[+]] 0,1 kW |\n| Zeit | [[+]] 0,5 h | [[+]] 10 h |\n| Energie P · t | [[+]] 1 kWh | [[+]] 1 kWh |\n\nGleich viel! Die Energie ist die **Fläche** unter der P-t-Linie.\n\n[[Klick]]\n\n> **Energie = Leistung mal Zeit:**\n> ~ E = P · t\n> | Zeichen | Bedeutung | Einheit |\n> | E | Energie | [E] = 1 W · s = 1 J, im Haushalt 1 kWh |\n> | P | Leistung | [P] = 1 W oder 1 kW |\n> | t | Zeit | [t] = 1 s oder 1 h |\n> **1 Kilowattstunde (kWh)** ist die Energie, die ein Gerät mit 1 kW in einer Stunde umwandelt.\n> ~ 1 kWh = 1000 W · 3600 s = 3 600 000 J\n> **In Worten:** Je größer die Leistung und je länger das Gerät läuft, desto mehr Energie.\n\nAuf der Stromrechnung kostet eine Kilowattstunde rund 30 Cent."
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
    "text": "**Eine Glühlampe mit 60 W und eine LED mit 8 W leuchten gleich hell. Wo bleiben die restlichen 52 W?** Was glaubst du?\n\n[[Bild ph-wirkungsgrad]]\n\n[[Klick]]\n\nDie Lampe wird heiß und gibt sie als **Wärme** an das Zimmer ab. Die Glühlampe ist eigentlich ein Heizgerät, das nebenbei ein wenig leuchtet.\n\n[[Klick]]\n\n| | Glühlampe | LED |\n| hinein | [[+]] 60 W | [[+]] 8 W |\n| Licht | [[+]] 3 W | [[+]] 3 W |\n| Anteil | [[+]] [[3 | 60]] = 5 % | [[+]] [[3 | 8]] ≈ 38 % |\n\n[[Klick]]\n\n> **Wirkungsgrad = Nutzen durch Aufwand:**\n> ~ η = [[E_nutz | E_zu]] = [[P_nutz | P_zu]]\n> η („eta“) gibt man meist in Prozent an. Wegen des Energiesatzes ist er **nie größer als 100 %**.\n> **In Worten:** Je größer der Wirkungsgrad, desto weniger Energie geht ungenutzt weg."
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
    "text": "**Bodycheck beim Eishockey: Wer trifft härter, der schwere oder der schnelle Spieler?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild ph-bodycheck]]\n\n| | Spieler A | Spieler B |\n| Masse m | [[+]] 100 kg | [[+]] 70 kg |\n| v in km/h | [[+]] 18 km/h | [[+]] 36 km/h |\n| v in m/s | [[+]] 5 m/s | [[+]] 10 m/s |\n\n[[Klick]]\n\n**Beides zählt. Wir multiplizieren Masse und Geschwindigkeit:**\n\n~ A: 100 · 5 = 500 kg·m/s\n~ B: 70 · 10 = 700 kg·m/s\n\nDer leichtere, schnellere Spieler trifft härter.\n\n[[Klick]]\n\n> **Impuls = Masse mal Geschwindigkeit:**\n> [[Skizze ph-mb-impuls]]\n> ~ p = m · v\n> | Zeichen | Bedeutung | Einheit |\n> | p | Impuls | [p] = 1 kg·m/s |\n> | m | Masse | [m] = 1 kg |\n> | v | Geschwin­digkeit | [v] = 1 m/s |\n> Der Impuls ist ein **Vektor**, er zeigt in Bewegungsrichtung. Nach rechts rechnen wir plus, nach links minus.\n> **In Worten:** Je schwerer und je schneller ein Körper ist, desto größer sein Impuls."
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
    "text": "**Beim Unfall muss dein Kopf in jedem Fall von 10 m/s auf 0 abgebremst werden. Was bringt dann ein Airbag?**\n\n[[Bild ph-kraftstoss]]\n\n| Kopf mit 5 kg | ohne Airbag | mit Airbag |\n| Impuls­änderung | [[+]] 5 · 10 = 50 kg·m/s | [[+]] 50 kg·m/s |\n| Bremszeit | [[+]] 0,01 s | [[+]] 0,1 s |\n| Kraft | [[+]] [[50 | 0,01]] = 5000 N | [[+]] [[50 | 0,1]] = 500 N |\n\n[[Klick]]\n\nZehnmal so viel Zeit, nur ein Zehntel der Kraft.\n\n[[Klick]]\n\n**Woher kommt das?** Aus F = m · a. Die Beschleunigung ist Δv durch Δt:\n\n~ F = m · ⟦a⟧ [[+]] = m · ⟦[[Δv | Δt]]⟧ | · Δt\n~ F · Δt = m · Δv\n\nDie Masse bleibt gleich. Darum ist m · Δv genau die Änderung von p = m · v, also **Δp**.\n\n[[Klick]]\n\n> **Kraftstoß = Impulsänderung:**\n> ~ F · Δt = Δp\n> | Zeichen | Bedeutung | Einheit |\n> | F | mittlere Kraft | [F] = 1 N |\n> | Δt | Dauer des Stoßes | [Δt] = 1 s |\n> | Δp | Impuls­änderung | [Δp] = 1 N · s = 1 kg · m/s |\n> Im F-t-Diagramm ist das die Fläche unter der Linie. Ist Δp vorgegeben wie beim Airbag: längere Zeit, kleinere Kraft.\n> **In Worten:** Je größer die Kraft und je länger sie wirkt, desto stärker ändert sich der Impuls.\n\n[[Klick]]\n\n**Wo nützt man das noch?** Knautschzone, Helm, dicke Matte beim Hochsprung, Knie beugen beim Landen, Hände mitnehmen beim Ballfangen."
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
    "text": "**Tom sitzt im Karussell außen, Mia innen. Wer ist schneller, oder sind beide gleich schnell?** Was glaubst du?\n\n[[Animation kreisen]]\n\n[[Klick]]\n\n**Wie lang ist eine Runde?** So lang wie der **Kreisumfang**. Lass ein Rad einmal abrollen:\n\n[[Bild ph-umfang]]\n\nDer Umfang ist bei jedem Kreis rund 3,14-mal so lang wie der Durchmesser. Diese Zahl heißt **π** (Pi).\n\n~ Umfang = Durchmesser · π [[+]] = 2 · r · π\n\n[[Klick]]\n\n**Für eine Runde brauchen beide gleich lang, aber der Weg ist verschieden:**\n\n| | Tom | Mia |\n| Radius r | [[+]] 10 m | [[+]] 5 m |\n| Weg = Umfang 2 · r · π | [[+]] 62,8 m | [[+]] 31,4 m |\n| Zeit T | [[+]] 6,28 s | [[+]] 6,28 s |\n| v = Weg : Zeit | [[+]] [[62,8 | 6,28]] = 10 m/s | [[+]] [[31,4 | 6,28]] = 5 m/s |\n\nDoppelter Radius, doppelte Geschwindigkeit.\n\n[[Klick]]\n\n> **Bahngeschwindigkeit:** Kreisumfang durch Zeit für eine Runde.\n> [[Skizze ph-mb-bahn]]\n> ~ v = [[2 · r · π | T]]\n> | Zeichen | Bedeutung | Einheit |\n> | v | Bahn­geschwin­digkeit | [v] = 1 m/s |\n> | 2 · r · π | Kreisumfang: Weg einer Runde | [U] = 1 m |\n> | r | Radius | [r] = 1 m |\n> | T | Umlaufdauer (eine Runde) | [T] = 1 s |\n> **In Worten:** Je größer der Kreis und je kürzer die Umlaufdauer, desto größer die Geschwindigkeit."
   },
   {
    "typ": "text",
    "titel": "Wie schnell dreht es sich?",
    "text": "**Beide sitzen auf demselben Karussell. Was ist bei Tom und Mia gleich?**\n\n[[Klick]]\n\nBeide überstreichen in derselben Zeit denselben **Winkel**.\n\n[[Klick]]\n\n**Winkel ohne Grad:** Man zählt, wie oft der Radius in den Bogen passt. Passt er genau einmal hinein, ist das **1 Radiant** (1 rad). Der Name kommt vom Radius.\n\n[[Bild ph-radiant]]\n\n~ Winkel = [[Bogen | Radius]]\n~ 360° = [[2 · r · π | r]] [[+]] = 2π [[+]] ≈ 6,28 rad\n\n[[Klick]]\n\n**Winkel pro Zeit, für beide gleich:**\n\n~ ω = [[Winkel | Zeit]]\n~ ω = [[2π | T]] [[+]] = [[6,28 | 6,28]] [[+]] = 1 rad/s\n\n[[Klick]]\n\n**Und jetzt mal Radius:**\n\n| | Tom | Mia |\n| r · ω | [[+]] 10 · 1 = 10 | [[+]] 5 · 1 = 5 |\n\nDas ist genau die Geschwindigkeit von vorhin.\n\n[[Klick]]\n\n> | Größe | Formel | Einheit |\n> | Frequenz f: Runden pro Sekunde | [[1 | T]] | [f] = 1/s = 1 Hz (Hertz) |\n> | Winkel­geschwin­digkeit ω: Winkel pro Sekunde | [[2π | T]] = 2π · f | [ω] = 1 rad/s |\n> | Bahn­geschwin­digkeit v: Weg pro Sekunde | r · ω | [v] = 1 m/s |\n> **Winkelgeschwindigkeit:** überall gleich. **Bahngeschwindigkeit:** außen größer."
   },
   {
    "typ": "text",
    "titel": "Die Schnur reißt",
    "text": "**Ein Puck kreist an einer Schnur am Airhockeytisch, du schaust von oben zu. Die Schnur reißt. Gleitet er nach außen oder geradeaus weiter?** Was glaubst du?\n\n[[Animation schnurreisst]]\n\n[[Klick]]\n\nGeradeaus, in der Richtung, in die er gerade unterwegs war (**tangential**). Der Tisch trägt ihn, Reibung gibt es fast keine. Ohne resultierende Kraft bewegt sich ein Körper geradlinig weiter: 1. Newtonsches Gesetz.\n\n[[Klick]]\n\nVorher hat ihn die Schnur ständig zur Mitte gezogen. Das Tempo bleibt gleich, aber die **Richtung** ändert sich dauernd.\n\n[[Klick]]\n\nAuch eine Richtungsänderung ist eine Beschleunigung, und dafür braucht es eine Kraft:\n\n> **Zentripetalkraft:** Jede Kreisbewegung braucht eine Kraft zur Mitte.\n> [[Skizze ph-mb-kreis]]\n> ~ F_Z = [[m · v² | r]] = m · r · ω²\n> **In Worten:** Je schwerer, je schneller und je enger die Kurve, desto mehr Kraft braucht es zur Mitte.\n\n[[Klick]]\n\n| Kreis­bewegung | Wer zieht zur Mitte? |\n| Hammerwurf | [[+]] das Seil, an dem die Werferin zieht |\n| Auto in der Kurve | [[+]] die Haft­reibung der Reifen |\n| Mond um die Erde | [[+]] die Gravitation |\n\nReicht die Haftreibung nicht (Eis, zu schnell), dann rutscht das Auto geradeaus aus der Kurve."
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
    "text": "**Mia sitzt am Drehsessel, in jeder Hand eine Hantel, die Arme weit ausgestreckt. Tom schubst sie an. Dann zieht sie die Arme an. Was passiert?**\n\n[[Animation sesseldreh]]\n\n[[Klick]]\n\nSie dreht sich **schneller**, obwohl niemand mehr anschiebt. Bei Drehungen zählt nicht nur die Masse, sondern auch, wie weit sie von der Achse weg ist.\n\n[[Klick]]\n\n> **Trägheitsmoment J:** Je mehr Masse und je weiter außen, desto größer.\n> ~ J = m₁ · r₁² + m₂ · r₂² + …\n> | Zeichen | Bedeutung | Einheit |\n> | J | Trägheits­moment | [J] = 1 kg · m² |\n> | m₁, m₂ | Massen der Teile | [m] = 1 kg |\n> | r₁, r₂ | Abstände von der Achse | [r] = 1 m |\n> Großes J heißt: schwer in Drehung zu versetzen und schwer zu bremsen.\n\n[[Klick]]\n\n| | Arme ausgestreckt | Arme angezogen |\n| J | [[+]] 3 kg·m² | [[+]] 1 kg·m² |\n| ω | [[+]] 2 rad/s | [[+]] 6 rad/s |\n| J · ω | [[+]] 3 · 2 = **6** | [[+]] 1 · 6 = **6** |\n\n[[Klick]]\n\n> **Drehimpuls:**\n> [[Skizze ph-mb-dreh]]\n> ~ L = J · ω\n> **Drehimpulserhaltung:** Dreht niemand von außen an, dann bleibt L gleich:\n> ~ J · ω = J′ · ω′\n> Kleineres Trägheitsmoment, schnellere Drehung.\n> **In Worten:** Je größer das Trägheitsmoment und je schneller die Drehung, desto größer der Drehimpuls.\n\n[[Klick]]\n\n**Mini-Experiment:** Bürosessel, zwei volle Wasserflaschen, Füße hoch, anschubsen lassen, Arme anziehen, wieder ausstrecken. Danach kurz sitzen bleiben!"
   },
   {
    "typ": "text",
    "titel": "Vom Headspin zum Pulsar",
    "text": "**Die Breakdancerin holt mit weit gegrätschten Beinen Schwung. Was macht sie, damit sie richtig loswirbelt? Und wie bremst sie?**\n\n[[Bild ph-headspin]]\n\n| Beine | J | ω |\n| gegrätscht | [[+]] groß | [[+]] klein |\n| zusammen | [[+]] klein | [[+]] groß |\n\nZum Bremsen macht sie die Beine wieder breit. In welchen Sportarten nützt man das noch?\n\n[[Klick]]\n\n**Dasselbe macht ein Stern am Ende seines Lebens:**\n\n| | Radius | eine Drehung |\n| Kern des Sterns | [[+]] einige Tausend km | [[+]] viele Minuten |\n| Pulsar im Krebsnebel | [[+]] rund 10 km | [[+]] 0,03 s (30-mal pro Sekunde) |\n\nDer Kern stürzt in sich zusammen, J wird winzig, ω riesig."
   },
   {
    "typ": "text",
    "titel": "Zylinderrennen",
    "text": "**Zwei gleich schwere, gleich große Zylinder rollen eine Rampe hinunter. Einer ist voll, einer hohl. Welcher ist zuerst unten?** Was glaubst du?\n\n[[Animation zylinderrennen]]\n\n[[Klick]]\n\nDer **Vollzylinder** gewinnt.\n\n| | Voll­zylinder | Hohl­zylinder |\n| Masse sitzt | [[+]] auch nahe der Achse | [[+]] ganz außen |\n| Trägheits­moment | [[+]] kleiner | [[+]] größer |\n| Energie in der Drehung | [[+]] ein Drittel | [[+]] die Hälfte |\n| Energie für die Fahrt | [[+]] zwei Drittel | [[+]] die Hälfte |\n\n[[Klick]]\n\n> **Rotationsenergie:**\n> ~ E_rot = [[J · ω² | 2]]\n> Wie E_kin = [[m · v² | 2]], nur mit J statt m und ω statt v.\n> **In Worten:** Je größer das Trägheitsmoment und je schneller die Drehung, desto mehr Energie. Doppeltes ω: vierfache Energie."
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
  "beschr": "Seil am Badesee, Begriffe einer Schwingung, Fadenpendel, g auf dem Mars, Kreisbewegung und Sinuskurve, Affen an der Feder. Etwa 50 Minuten.",
  "thema": "Schwingungen",
  "schritte": [
   {
    "typ": "text",
    "titel": "Das Seil am Badesee",
    "text": "**Am Badesee hängen zwei gleich lange Seile. Mia und ihr doppelt so schwerer Onkel Franz schwingen gleichzeitig los. Wer ist zuerst wieder zurück?** Was glaubst du?\n\n[[Animation seilsee]]\n\n[[Klick]]\n\n| | Masse | Seil | ein Hin und Her |\n| Mia | 50 kg | lang | [[+]] 4 s |\n| Franz | 100 kg | lang | [[+]] 4 s |\n| Franz | 100 kg | kurz | [[+]] 2 s |\n\n[[Klick]]\n\nDie **Masse** ist egal, wie beim freien Fall: Franz wird doppelt so stark angezogen, ist aber auch doppelt so träge. Nur die **Länge** des Seils zählt.\n\n[[Klick]]\n\n**Mini-Experiment:** Schlüsselbund an eine Schnur, 1 m lang. Stopp 10 Schwingungen. Dann doppelt so viele Schlüssel. Dann die Schnur kürzer."
   },
   {
    "typ": "text",
    "titel": "Vier Wörter für jede Schwingung",
    "text": "**Ein Hin und Her um eine Ruhelage heißt Schwingung. Wie beschreibt man sie genau?**\n\n[[Klick]]\n\n[[Bild ph-schwing]]\n\n| Begriff | Bedeutung |\n| Auslenkung y (Elongation) | [[+]] wo der Körper gerade ist |\n| Amplitude r | [[+]] größte Auslenkung |\n| Schwingungs­dauer T | [[+]] Zeit für ein Hin und Her |\n| Frequenz f | [[+]] Schwin­gungen pro Sekunde |\n\n[[Klick]]\n\n**Zahlenbeispiel:** Mia am langen Seil.\n\n~ T = 4 s\n~ f = [[1 | T]] [[+]] = [[1 | 4 s]] [[+]] = 0,25 Hz\n\nIn jeder Sekunde schafft sie ein Viertel Hin und Her.\n\n[[Klick]]\n\n> **Frequenz:**\n> ~ f = [[1 | T]]\n> | Zeichen | Bedeutung | Einheit |\n> | f | Frequenz: Schwin­gungen pro Sekunde | [f] = 1/s = 1 Hz (Hertz) |\n> | T | Schwingungs­dauer | [T] = 1 s |\n> **In Worten:** Je kürzer eine Schwingung dauert, desto größer die Frequenz.\n\n[[Klick]]\n\nSchwingungen sind überall: Gitarrensaite, Stimmgabel, Autofederung, Herzschlag, Wechselstrom (50 Hz)."
   },
   {
    "typ": "text",
    "titel": "Wie lang braucht ein Pendel?",
    "text": "**Ein viermal so langes Pendel: Braucht es auch viermal so lang?** Was glaubst du?\n\n| Länge l | Schwingungs­dauer T |\n| 0,25 m | [[+]] 1 s |\n| 1 m | [[+]] 2 s |\n| 4 m | [[+]] 4 s |\n\n[[Klick]]\n\nNein. Vierfache Länge, nur **doppelte** Schwingungsdauer. T wächst mit der **Wurzel** aus der Länge.\n\n[[Klick]]\n\n> **Fadenpendel:**\n> [[Skizze ph-mb-pendel]]\n> ~ T = 2π · √([[l | g]])\n> l misst man bis zur **Mitte** der Kugel.\n> **In Worten:** Je länger das Pendel, desto langsamer schwingt es. Masse und (kleine) Amplitude sind egal.\n\n[[Klick]]\n\n**Rechenbeispiel:** Mias Seil ist 4 m lang.\n\n~ l = 4 m\n~ g ≈ 10 m/s²\n~ T ≈ 2π · √([[4 | 10]]) [[+]] = 6,28 · 0,63 [[+]] ≈ 4 s\n\nDas passt zur Animation."
   },
   {
    "typ": "text",
    "titel": "Mit einer Schnur auf dem Mars",
    "text": "**Eine Astronautin will wissen, wie stark der Mars anzieht. Sie hat nur eine Schnur, einen Stein und eine Uhr.** Reicht das?\n\n[[Klick]]\n\nSie lässt den Stein pendeln und stoppt **10 Schwingungen** auf einmal: 32,6 s.\n\n~ l = 1 m\n~ 10 · T = 32,6 s | : 10\n~ T = 3,26 s\n\n[[Klick]]\n\nSie formt die Pendelformel auf g um:\n\n~ T = 2π · √([[l | g]]) | (…)²\n~ T² = 4π² · [[l | g]] | · g\n~ T² · g = 4π² · l | : T²\n~ g = [[4π² · l | T²]]\n\n[[Klick]]\n\n~ g = [[39,5 · 1 | 3,26²]] [[+]] = [[39,5 | 10,6]] [[+]] ≈ 3,7 m/s²\n\n[[Klick]]\n\n**Warum 10 Schwingungen?** Beim Stoppen verschätzt man sich um etwa 0,2 s.\n\n| Gestoppt | Fehler bei T |\n| 1 Schwingung | [[+]] 0,2 s |\n| 10 Schwin­gungen | [[+]] 0,02 s |\n\n[[Klick]]\n\n**Eine Pendeluhr am Mond:** Dort ist g nur ein Sechstel. Also ist T um den Faktor √6 ≈ 2,4 länger, und die Uhr geht in Zeitlupe. Nach einer Stunde zeigt sie erst 24 Minuten."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Schwingungsdauer",
    "aufgaben": [
     "ph1-sw-lesen-tab",
     "s-pendel"
    ]
   },
   {
    "typ": "text",
    "titel": "Schwingung und Kreis",
    "text": "**Eine Kugel fährt auf einem Drehteller im Kreis. Eine Lampe leuchtet von der Seite. Was macht der Schatten an der Wand?** Was glaubst du?\n\n[[Animation kreisschatten]]\n\n[[Klick]]\n\nDer Schatten **schwingt**, und seine Kurve ist eine **Sinuskurve**. Eine Runde am Teller ist ein Hin und Her an der Wand.\n\n[[Klick]]\n\n**Zahlenbeispiel:** Wo ist der Schatten nach 0,5 s?\n\n~ r = 5 cm\n~ T = 4 s\n~ ω = [[2π | T]] [[+]] = [[6,28 | 4]] [[+]] = 1,57 pro Sekunde\n~ y = r · sin(ω · t) [[+]] = 5 · sin(1,57 · 0,5) [[+]] ≈ 3,5 cm\n\nTaschenrechner auf **RAD** stellen.\n\n[[Klick]]\n\n> **Harmonische Schwingung:**\n> ~ y(t) = r · sin(ω · t)\n> ~ ω = [[2π | T]] = 2π · f\n> r ist die Amplitude, ω die Kreisfrequenz. Sie ist dieselbe Größe wie die Winkelgeschwindigkeit der Kreisbewegung.\n> **In Worten:** Je größer ω, desto schneller geht es hin und her. Je größer r, desto weiter."
   },
   {
    "typ": "text",
    "titel": "Was zieht das Pendel zurück?",
    "text": "**Das Pendel ist ausgelenkt. Welche Kraft bringt es zur Mitte zurück?**\n\n[[Klick]]\n\n[[Bild ph-fadenpendel]]\n\nDie Gewichtskraft F_G wird zerlegt. Ein Teil spannt den Faden. Der andere Teil zeigt zur Mitte zurück.\n\n[[Klick]]\n\nFür kleine Winkel gilt:\n\n~ F_rück = [[m · g | l]] · s\n\ns ist der Weg von der Mitte weg.\n\n| Auslenkung s | rücktreibende Kraft |\n| 0 | [[+]] 0 |\n| 1 cm | [[+]] F |\n| 2 cm | [[+]] 2 · F |\n| 3 cm | [[+]] 3 · F |\n\n[[Klick]]\n\n> **Wann ist eine Schwingung harmonisch?** Wenn die rücktreibende Kraft **proportional zur Auslenkung** ist: doppelte Auslenkung, doppelte Kraft.\n> ~ F = k · s\n\n[[Klick]]\n\n**Und warum ist die Masse egal?** Doppelte Masse heißt doppelte Rückstellkraft, aber auch doppelte Trägheit. Das hebt sich auf."
   },
   {
    "typ": "text",
    "titel": "Affen an der Feder",
    "text": "**Zwei gleiche Federn. An einer hängt ein kleiner Affe, an der anderen ein viermal so schwerer. Ist die Masse hier auch egal?** Was glaubst du?\n\n[[Animation affenfeder]]\n\n[[Klick]]\n\n| | klein | groß |\n| Masse | 0,5 kg | 2 kg |\n| T | [[+]] 1 s | [[+]] 2 s |\n\nBei der Feder zählt die Masse: Die Feder zieht am schweren Affen nicht stärker, er ist aber träger.\n\n[[Klick]]\n\n> **Federpendel:**\n> [[Skizze ph-mb-federpendel]]\n> ~ T = 2π · √([[m | k]])\n> **In Worten:** Je größer die Masse, desto langsamer schwingt es. Je härter die Feder (größeres k), desto schneller. Die Amplitude ist egal.\n\n[[Klick]]\n\n**Nachgerechnet** für den kleinen Affen:\n\n~ m = 0,5 kg\n~ k = 20 N/m\n~ T = 2π · √([[0,5 | 20]]) [[+]] = 6,28 · 0,158 [[+]] ≈ 1 s\n\n[[Klick]]\n\n**Zum Vergleichen:** Setz beim Fadenpendel für k den Ausdruck aus der rücktreibenden Kraft ein.\n\n~ T = 2π · √([[m | ⟦k⟧]]) [[+]] = 2π · √([[m | ⟦m · g / l⟧]]) [[+]] = 2π · √([[l | g]])\n\nDie Masse kürzt sich.\n\n[[Klick]]\n\n**Nicht harmonisch** schwingen zum Beispiel ein hüpfender Ball (Kraft nur beim Aufprall), das Herz oder ein Pendel mit großer Amplitude."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Feder und harmonische Schwingung",
    "aufgaben": [
     "ph1-sw-feder-tab",
     "ph1-sw-harmonisch-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Schwingung | Hin und Her um die Ruhelage: Auslenkung y, Amplitude r, Schwingungs­dauer T |\n> | Frequenz | f = [[1 | T]] in Hertz |\n> | harmonisch | y = r · sin(ω · t); rücktreibende Kraft proportio­nal zur Auslenkung |\n> | Kreisfrequenz | ω = [[2π | T]] = 2π · f |\n> | Fadenpendel | T = 2π · √([[l | g]]): nur Länge und g |\n> | Federpendel | T = 2π · √([[m | k]]): Masse und Federhärte |\n> | g messen | g = [[4π² · l | T²]], viele Schwin­gungen stoppen |\n\n**Rückblick:** Mia und Onkel Franz am Seil: Was hast du zuerst gedacht? Nenne zwei Größen, die die Schwingungsdauer eines Fadenpendels **nicht** beeinflussen.\n\n**Weiter:** Was passiert, wenn man eine Schwingung im richtigen Takt anstößt? [[Lernpfad: Resonanz]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-sw-marsuhr-mc",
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
  "beschr": "Ente am Teich, Quer- und Längswellen, Wellengleichung am Seil, Interferenz und Antischall, stehende Wellen auf der Geigensaite. Etwa 55 Minuten.",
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
    "text": "**Statt T kennt man oft die Frequenz. Wie heißt die Formel dann?**\n\n[[Klick]]\n\n~ c = [[λ | T]] [[+]] = λ · ⟦[[1 | T]]⟧ [[+]] = λ · ⟦f⟧\n\n[[Klick]]\n\n> **Wellengleichung:**\n> [[Skizze ph-welle]]\n> ~ c = λ · f\n> | Zeichen | Bedeutung | Einheit |\n> | λ | Wellen­länge: Abstand von Berg zu Berg | [λ] = 1 m |\n> | f | Frequenz | [f] = 1/s = 1 Hz |\n> | c | Ausbrei­tungs­geschwin­digkeit | [c] = 1 m/s |\n> c hängt nur vom **Medium** ab.\n> **In Worten:** Je höher die Frequenz, desto kürzer die Wellenlänge (im selben Medium).\n\n[[Klick]]\n\n| Welle | c |\n| Schall in Luft | [[+]] 340 m/s |\n| Schall in Wasser | [[+]] 1400 m/s |\n| Licht und Funk | [[+]] 300 000 000 m/s |\n\n[[Klick]]\n\n**Rechenbeispiel:** Dein WLAN funkt mit 2,4 GHz. Wie lang sind seine Wellen?\n\n~ c = 3 · 10⁸ m/s\n~ f = 2,4 · 10⁹ Hz\n~ λ = [[c | f]] [[+]] = [[3 · 10⁸ | 2,4 · 10⁹]] [[+]] = 0,125 m\n\nDas sind 12,5 cm, etwa so lang wie dein Handy."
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
    "text": "**Wie weit muss die zweite Welle verschoben sein, damit es still wird?**\n\n[[Klick]]\n\n[[Bild ph-interferenz]]\n\n| Welle 2 ist verschoben um | Es trifft |\n| 0 | [[+]] Berg auf Berg |\n| [[λ | 2]] | [[+]] Berg auf Tal |\n| λ | [[+]] Berg auf Berg |\n\nDiese Verschiebung heißt **Gangunterschied**.\n\n[[Klick]]\n\n> | Interfe­renz | Gang­unterschied | Ergebnis |\n> | **konstruk­tiv** | 0, λ, 2λ, … | Verstär­kung |\n> | **destruk­tiv** | [[λ | 2]], [[3λ | 2]], … | Auslöschung |\n\n[[Klick]]\n\n**Zum Hören:** Zwei Gitarrensaiten mit fast gleicher Frequenz klingen abwechselnd laut und leise. Das heißt **Schwebung**. Beim Stimmen dreht man so lange, bis sie verschwindet."
   },
   {
    "typ": "text",
    "titel": "Die Geigensaite",
    "text": "**Eine Geige hat nur vier Saiten. Wie spielt man darauf Dutzende Töne?**\n\n[[Animation geigensaite]]\n\n[[Klick]]\n\nDie Welle läuft zum Ende, wird **reflektiert** und überlagert sich mit sich selbst. Es entsteht eine **stehende Welle**.\n\n| Bild | Knoten | Wellen­länge | Frequenz |\n| 1 Bauch | [[+]] 2 | [[+]] 66 cm | [[+]] 440 Hz |\n| 2 Bäuche | [[+]] 3 | [[+]] 33 cm | [[+]] 880 Hz |\n| 3 Bäuche | [[+]] 4 | [[+]] 22 cm | [[+]] 1320 Hz |\n\n[[Klick]]\n\n**Knoten** bleiben in Ruhe, **Bäuche** schwingen am stärksten. Von Knoten zu Knoten ist es eine **halbe** Wellenlänge.\n\n[[Klick]]\n\n**Zahlenbeispiel:** die ganze Saite, ein Bauch.\n\n~ L = 0,33 m\n~ λ = 2 · L [[+]] = 0,66 m\n~ c = 290 m/s\n~ f = [[c | λ]] [[+]] = [[290 | 0,66]] [[+]] ≈ 440 Hz\n\nDas ist der Kammerton a, nach dem sich das ganze Orchester stimmt."
   },
   {
    "typ": "text",
    "titel": "Eigenfrequenzen einer Saite",
    "text": "**Welche Töne kann eine Saite spielen?** Nur solche, bei denen halbe Wellenlängen genau auf die Saite passen.\n\n[[Klick]]\n\n[[Bild ph-saiten]]\n\n| Bäuche n | Wellen­länge | Frequenz |\n| 1 | [[+]] 2 · L | [[+]] f₁ (Grundton) |\n| 2 | [[+]] L | [[+]] 2 · f₁ |\n| 3 | [[+]] [[2 · L | 3]] | [[+]] 3 · f₁ |\n| n | [[+]] [[2 · L | n]] | [[+]] n · f₁ |\n\n[[Klick]]\n\n> **Saite, an beiden Enden fest:**\n> ~ f = n · [[c | 2 · L]]\n> n = 1 ist der **Grundton**, n = 2, 3, … sind die **Obertöne**.\n> **In Worten:** Je kürzer die Saite und je schneller die Welle darauf läuft, desto höher der Ton.\n\n[[Klick]]\n\n| So wird der Ton höher | Warum |\n| Finger auf die Saite | [[+]] L wird kleiner |\n| Saite stärker spannen | [[+]] c wird größer |\n| dünnere Saite | [[+]] c wird größer |\n\n[[Klick]]\n\nDasselbe passiert mit der Luft in Flöten und Orgelpfeifen und mit den Mikrowellen im Herd. Der Drehteller sorgt dafür, dass nichts dauernd in einem kalten Knoten steht."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Interferenz und Saite",
    "aufgaben": [
     "ph1-wl-summe-tab",
     "ph1-wl-knoten-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Das Wichtigste |\n> | Welle | Schwingung, die sich ausbreitet: Energie ja, Materie nein |\n> | transversal | Teilchen schwingen quer (Seil, Licht) |\n> | longitu­dinal | Teilchen schwingen längs (Schall, Feder) |\n> | Wellen­gleichung | c = λ · f; c hängt nur vom Medium ab |\n> | Interfe­renz | Auslen­kungen addieren sich: Berg auf Berg verstärkt, Berg auf Tal löscht aus |\n> | stehende Welle | Knoten in Ruhe; Knoten­abstand ist eine halbe Wellen­länge |\n> | Saite | f = n · [[c | 2 · L]] |\n\n**Rückblick:** Die Ente am Teich: Was hast du am Anfang vermutet? Erkläre in einem Satz, was eine Welle transportiert und was nicht.\n\n**Weiter:** Wie laut ist laut, und warum klingt die Hupe eines vorbeifahrenden Zugs plötzlich tiefer? [[Lernpfad: Schall und Doppler-Effekt]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "ph1-wl-st-luecke",
     "ph1-wl-interferenz-mc",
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
    "text": "**Um wie viel höher ist der Ton?** Schau eine Sekunde lang zu, während der Zug mit 40 m/s auf Tom zufährt.\n\n[[Klick]]\n\n| In 1 Sekunde | |\n| Wellenberge aus der Hupe | [[+]] 400 |\n| Der Schall kommt weit | [[+]] 340 m |\n| Der Zug kommt weit | [[+]] 40 m |\n\n[[Klick]]\n\nDie 400 Berge haben also nur 340 m − 40 m = 300 m Platz.\n\n~ λ = [[300 m | 400]] [[+]] = 0,75 m\n~ f = [[c | λ]] [[+]] = [[340 | 0,75]] [[+]] ≈ 453 Hz\n\n[[Klick]]\n\n> | Die Quelle … | Tom hört |\n> | kommt näher | f = f₀ · [[c | c − v]] |\n> | entfernt sich | f = f₀ · [[c | c + v]] |\n> f₀ ist die Frequenz der Hupe, c die Schallgeschwindigkeit, v die Geschwindigkeit der Quelle.\n> **In Worten:** Kommt die Quelle näher, klingt der Ton höher. Entfernt sie sich, klingt er tiefer. Je schneller, desto deutlicher.\n\n[[Klick]]\n\n**Und beim Wegfahren?**\n\n~ f₀ = 400 Hz\n~ c = 340 m/s\n~ v = 40 m/s\n~ f = 400 · [[340 | 340 + 40]] [[+]] = 400 · [[340 | 380]] [[+]] ≈ 358 Hz\n\n[[Klick]]\n\n**Schallmauer:** Fliegt ein Jet schneller als der Schall, türmen sich alle Wellenberge zu einem Kegel auf. Streift er dich, hörst du den **Überschallknall**. In der Animation: „Düsenjet“."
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
    "text": "**Wir schauen in einen Kupferdraht hinein.** Vergleiche: ohne Spannung, mit Spannung.\n\n[[Animation elektronengas]]\n\n[[Klick]]\n\n| Teilchen | Was tun sie? |\n| Atomrümpfe (+) | [[+]] bleiben an ihrem Platz, zappeln |\n| freie Elektronen (−) | [[+]] wandern langsam zum Pluspol |\n\n[[Klick]]\n\nLangsam heißt: weniger als 1 mm pro Sekunde. Die Lampe leuchtet trotzdem sofort, weil **alle** Elektronen im Kreis gleichzeitig losgehen, wie bei einer Fahrradkette.\n\n[[Klick]]\n\n**Zahlenbeispiel:** In 10 s fließt durch die Lampe eine Ladung von 5 Coulomb.\n\n~ Q = 5 C\n~ t = 10 s\n~ I = [[Q | t]] [[+]] = [[5 C | 10 s]] [[+]] = 0,5 A\n\n[[Klick]]\n\n> **Stromstärke:**\n> ~ I = [[Q | t]]\n> | Zeichen | Bedeutung | Einheit |\n> | I | Strom­stärke | [I] = 1 C/s = 1 A (Ampere) |\n> | Q | Ladung | [Q] = 1 C (Coulomb) |\n> | t | Zeit | [t] = 1 s |\n> Bei 1 A fließen in jeder Sekunde rund 6 · 10¹⁸ Elektronen vorbei.\n> **In Worten:** Je mehr Ladung in einer Sekunde vorbeifließt, desto größer die Stromstärke.\n\n[[Klick]]\n\n| | Richtung |\n| Elektronen | [[+]] von Minus nach Plus |\n| technische Stromrichtung | [[+]] von Plus nach Minus (früher so festgelegt) |\n| Gleichstrom (Batterie) | [[+]] immer gleich |\n| Wechsel­strom (Steckdose, 230 V) | [[+]] schwingt hin und her, 50-mal pro Sekunde |"
   },
   {
    "typ": "text",
    "titel": "Spannung aufdrehen",
    "text": "**Wir drehen die Spannung langsam auf. Doppelte Spannung, doppelter Strom?** Was glaubst du?\n\n[[Animation kennlinie]]\n\n[[Klick]]\n\n| U | I bei 10 Ω | I bei 20 Ω |\n| 0 V | [[+]] 0 A | [[+]] 0 A |\n| 4 V | [[+]] 0,4 A | [[+]] 0,2 A |\n| 8 V | [[+]] 0,8 A | [[+]] 0,4 A |\n| 12 V | [[+]] 1,2 A | [[+]] 0,6 A |\n\n[[Klick]]\n\n**Zahlenbeispiel:** Dividiere Spannung durch Stromstärke, einmal bei 4 V und einmal bei 12 V.\n\n~ [[U | I]] = [[4 V | 0,4 A]] [[+]] = 10 Ω\n~ [[U | I]] = [[12 V | 1,2 A]] [[+]] = 10 Ω\n\nEs kommt immer dasselbe heraus: der **Widerstand**.\n\n[[Klick]]\n\n> **Ohmsches Gesetz:**\n> ~ R = [[U | I]]\n> ~ U = R · I\n> | Zeichen | Bedeutung | Einheit |\n> | R | Widerstand | [R] = 1 V/A = 1 Ω (Ohm) |\n> | U | Spannung | [U] = 1 V (Volt) |\n> | I | Strom­stärke | [I] = 1 A |\n> Es gilt für viele Leiter, solange sich die Temperatur nicht ändert.\n> **In Worten:** Je größer die Spannung, desto mehr Strom fließt. Je größer der Widerstand, desto weniger."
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
    "text": "**Der Heizdraht im Toaster glüht, das Kabel zur Steckdose bleibt kühl. Durch beide fließt derselbe Strom. Warum?**\n\n[[Klick]]\n\n[[Bild ph-draehte]]\n\n| Draht | Widerstand |\n| Draht 1 | R |\n| doppelt so lang | [[+]] 2 · R |\n| doppelter Querschnitt | [[+]] [[R | 2]] |\n\n[[Klick]]\n\nLanger Draht: mehr Stöße. Dicker Draht: mehr Platz für die Elektronen.\n\n[[Klick]]\n\n> **Widerstand eines Drahts:**\n> ~ R = ρ · [[l | A]]\n> | Zeichen | Bedeutung | Einheit |\n> | R | Widerstand | [R] = 1 Ω |\n> | l | Länge | [l] = 1 m |\n> | A | Querschnitt | [A] = 1 mm² |\n> | ρ („rho“) | spezifischer Widerstand, hängt vom Material ab | [ρ] = 1 Ω · mm²/m |\n> **In Worten:** Je länger und je dünner der Draht, desto größer sein Widerstand.\n\n[[Klick]]\n\n| Material | ρ in Ω · mm²/m |\n| Kupfer | 0,017 |\n| Aluminium | 0,027 |\n| Eisen | 0,10 |\n| Konstantan | 0,50 |\n\nDer Heizdraht im Toaster ist **dünn** und aus einem schlechten Leiter, das Kabel ist **dick** und aus Kupfer. Darum wird nur der Heizdraht heiß.\n\n[[Klick]]\n\n**Rechenbeispiel:** 2 m Konstantandraht mit 0,2 mm² Querschnitt.\n\n~ l = 2 m\n~ A = 0,2 mm²\n~ ρ = 0,5 Ω · mm²/m\n~ R = ρ · [[l | A]] [[+]] = 0,5 · [[2 | 0,2]] [[+]] = 5 Ω"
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
    "text": "**Das Backrohr hat 2,3 kW, das Handy-Ladegerät 0,02 kW. Was kosten zwei Stunden?** Schätze zuerst.\n\n[[Animation stromzaehler]]\n\n[[Klick]]\n\n**Zahlenbeispiel:** das Backrohr.\n\n~ P = 2,3 kW\n~ t = 2 h\n~ E = P · t [[+]] = 2,3 kW · 2 h [[+]] = 4,6 kWh\n\nBei 30 Cent pro kWh:\n\n~ Kosten = 4,6 · 30 Cent [[+]] = 138 Cent [[+]] = 1,38 €\n\n[[Klick]]\n\n> **Elektrische Energie:**\n> ~ E = P · t\n> Im Diagramm ist sie die Fläche. Im Haushalt misst man sie in **Kilowattstunden**:\n> ~ 1 kWh = 1000 W · 3600 s = 3 600 000 J\n> **In Worten:** Je größer die Leistung und je länger das Gerät läuft, desto mehr Energie.\n\n[[Klick]]\n\nBezahlt wird also Energie, nicht Strom. Die Elektronen fließen ja alle zurück."
   },
   {
    "typ": "text",
    "titel": "Spannung mal Strom",
    "text": "**Wie viel Strom zieht das Backrohr?**\n\n[[Klick]]\n\nJedes Coulomb, das durch 230 V getrieben wird, liefert 230 J. Das führt zur Leistung:\n\n> **Elektrische Leistung:**\n> ~ P = U · I\n> | Zeichen | Bedeutung | Einheit |\n> | P | Leistung | [P] = 1 V · A = 1 W (Watt) |\n> | U | Spannung | [U] = 1 V |\n> | I | Strom­stärke | [I] = 1 A |\n> **In Worten:** Je größer Spannung und Stromstärke, desto größer die Leistung.\n\n[[Klick]]\n\n~ P = 2300 W\n~ U = 230 V\n~ I = [[P | U]] [[+]] = [[2300 | 230]] [[+]] = 10 A\n~ R = [[U | I]] [[+]] = [[230 | 10]] [[+]] = 23 Ω\n\n[[Klick]]\n\n**Mit dem Widerstand** geht es auch:\n\n~ P = ⟦U⟧ · I [[+]] = ⟦R · I⟧ · I [[+]] = R · I²\n\nDoppelter Strom heißt also **vierfache** Leistung, der Draht heizt viermal so stark."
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
    "text": "**Je weiter ein Planet von der Sonne weg ist, desto länger braucht er. Gibt es dafür eine Regel?** a ist die große Halbachse, T die Umlaufzeit.\n\n| Planet | a in AE | T in Jahren | T² | a³ |\n| Venus | 0,72 | 0,62 | [[+]] 0,38 | [[+]] 0,37 |\n| Erde | 1 | 1 | [[+]] 1 | [[+]] 1 |\n| Mars | 1,52 | 1,88 | [[+]] 3,5 | [[+]] 3,5 |\n| Jupiter | 5,2 | 11,9 | [[+]] 141 | [[+]] 141 |\n\n[[Klick]]\n\nDie letzten beiden Spalten sind gleich.\n\n[[Klick]]\n\n> **3. Kepler-Gesetz:**\n> ~ [[T² | a³]] = immer gleich\n> Für alle Körper, die um dieselbe Sonne (oder denselben Planeten) kreisen. Mit T in **Jahren** und a in **AE** gilt bei unserer Sonne:\n> ~ T² = a³\n> **In Worten:** Je größer die Bahn, desto länger dauert ein Umlauf.\n\n[[Klick]]\n\n**Rechenbeispiel:** Ein Asteroid braucht 8 Jahre für einen Umlauf. Wie weit ist er von der Sonne weg?\n\n~ a³ = T²\n~ a³ = 8² = 64 | ∛\n~ a = 4 AE\n\nEr läuft zwischen Mars (1,5 AE) und Jupiter (5,2 AE)."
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
    "text": "**Eine Raumfahrerin wiegt am Boden 720 N. Wie viel wiegt sie in doppelter und dreifacher Entfernung vom Erdmittelpunkt?** Was glaubst du: die Hälfte?\n\n[[Klick]]\n\n[[Bild ph-abstandgesetz]]\n\n| Abstand | Gewichts­kraft |\n| 1 Erdradius | 720 N |\n| 2 Erdradien | [[+]] [[720 | 4]] = 180 N |\n| 3 Erdradien | [[+]] [[720 | 9]] = 80 N |\n\n[[Klick]]\n\nDoppelter Abstand: 2² = 4, also ein **Viertel**. Dreifacher Abstand: 3² = 9, also ein **Neuntel**.\n\n[[Klick]]\n\n> **Gravitationsgesetz (Newton 1687):** Je zwei Körper ziehen einander an.\n> [[Skizze ph-gravi]]\n> ~ F = G · [[M · m | r²]]\n> | Zeichen | Bedeutung | Einheit |\n> | F | Anziehungs­kraft | [F] = 1 N |\n> | M, m | die beiden Massen | [m] = 1 kg |\n> | r | Abstand der Mittelpunkte | [r] = 1 m |\n> | G | Gravita­tions­konstante, 6,67 · 10⁻¹¹ | [G] = 1 N · m²/kg² |\n> Beide Körper spüren **gleich viel** Kraft. Auch der Apfel zieht an der Erde.\n> **In Worten:** Je größer die Massen und je kleiner der Abstand, desto stärker die Anziehung. Doppelter Abstand: nur ein Viertel der Kraft."
   },
   {
    "typ": "text",
    "titel": "Cavendish wiegt die Erde",
    "text": "**G ist winzig. Zwei Personen in 1 m Abstand ziehen einander nur mit 0,000 000 3 N an. Wie kann man so etwas messen?**\n\n[[Klick]]\n\n[[Bild ph-cavendish]]\n\nCavendish baute 1798 eine **Drehwaage**:\n\n| Teil | Aufgabe |\n| kleine Kugeln am Stab | [[+]] hängen an einem dünnen Draht und drehen sich ganz leicht |\n| große Bleikugeln | [[+]] ziehen die kleinen an |\n| Lichtstrahl auf der Skala | [[+]] macht die winzige Drehung sichtbar |\n\nDamit kein Luftzug stört, las er die Skala mit einem Fernrohr von draußen ab.\n\n[[Klick]]\n\n**Jetzt kann man die Erde wiegen.** Das Gewicht eines Steins am Boden ist die Gravitationskraft:\n\n~ m · g = G · [[M · m | R²]] | : m\n~ g = [[G · M | R²]] | · R² : G\n~ M = [[g · R² | G]]\n\n[[Klick]]\n\n> **Himmelskörper wiegen:** Aus g an der Oberfläche und dem Radius R folgt die Masse:\n> ~ M = [[g · R² | G]]\n> Erde: rund 6 · 10²⁴ kg. Mars: rund ein Neuntel davon.\n> **In Worten:** Je stärker ein gleich großer Himmelskörper anzieht, desto mehr Masse hat er."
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
    "text": "**Die ISS wiegt 400 Tonnen, ein kleiner Satellit nur 4 kg. Beide kreisen in derselben Höhe. Wer muss schneller sein?** Was glaubst du?\n\n[[Klick]]\n\n**Die Gravitation hält den Satelliten auf der Kreisbahn. Sie ist die Zentripetalkraft:**\n\n~ F_Z = F_G\n~ [[m · v² | r]] = G · [[M · m | r²]] | : m\n~ [[v² | r]] = [[G · M | r²]] | · r\n~ v² = [[G · M | r]]\n\n[[Klick]]\n\nDie Masse m des Satelliten hat sich weggekürzt. **Beide sind gleich schnell.**\n\n[[Klick]]\n\n> **Kreisbahn um einen Himmelskörper der Masse M:**\n> ~ v = √([[G · M | r]])\n> **In Worten:** Je weiter weg, desto **langsamer**. Die Masse des Satelliten ist egal.\n\n[[Klick]]\n\n**Schwerelos auf der ISS:**\n\n| | Stimmt? |\n| „In 400 km Höhe gibt es keine Schwerkraft.“ | [[+]] Nein, g ist dort noch 8,7 m/s². |\n| „Alles fällt gemeinsam um die Erde.“ | [[+]] Ja. Nichts drückt gegen den Boden, darum schwebt alles. |"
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
    "text": "**Das Lineal trägt −16 Nanocoulomb. Wie viele Elektronen hat es zu viel?** Schätze zuerst.\n\n[[Klick]]\n\n| Ladung | Wert |\n| Lineal | [[+]] 16 nC = 16 · 10⁻⁹ C |\n| ein Elektron | [[+]] 1,6 · 10⁻¹⁹ C |\n\n~ n = [[Q | e]] [[+]] = [[16 · 10⁻⁹ | 1,6 · 10⁻¹⁹]] [[+]] = 10¹¹\n\nHundert Milliarden, und trotzdem nur ein winziger Teil aller Elektronen im Lineal.\n\n[[Klick]]\n\n> **Elektrische Ladung:**\n> ~ Q = n · e\n> | Begriff | Bedeutung |\n> | Einheit | 1 A · s = 1 C (Coulomb) |\n> | Elementar­ladung | e = 1,6 · 10⁻¹⁹ C, die kleinste freie Ladung |\n> | Ladungs­erhaltung | Ladung kann man trennen und ausgleichen, nie erzeugen |\n> | gleiche Vorzeichen | stoßen einander ab |\n> | verschiedene Vorzeichen | ziehen einander an |\n> **In Worten:** Je mehr Elektronen zu viel oder zu wenig, desto größer die Ladung.\n\n[[Klick]]\n\n**Kennst du:** Du gehst über den Teppich, greifst zur Türklinke und bekommst einen Schlag. Deine Sohlen haben gerieben, dein Körper hat einige tausend Volt. An der Klinke gleicht sich das aus."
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
    "text": "**Zwei geladene Kugeln stoßen einander ab. Doppelter Abstand, halbe Kraft?** Was glaubst du?\n\n[[Animation coulombkurve]]\n\n[[Klick]]\n\n| Abstand | Kraft |\n| 1 cm | [[+]] 36 mN |\n| 2 cm | [[+]] 9 mN |\n| 3 cm | [[+]] 4 mN |\n| 6 cm | [[+]] 1 mN |\n\n[[Klick]]\n\nDoppelter Abstand: ein **Viertel**. Dreifacher Abstand: ein **Neuntel**. Das kennst du von der Gravitation.\n\n[[Klick]]\n\n**Zahlenbeispiel:** beide Kugeln 20 nC, Abstand 2 cm.\n\n~ Q₁ = Q₂ = 2 · 10⁻⁸ C\n~ r = 0,02 m\n~ F = 9 · 10⁹ · [[2 · 10⁻⁸ · 2 · 10⁻⁸ | 0,02²]] [[+]] = 0,009 N [[+]] = 9 mN\n\n[[Klick]]\n\n> **Coulombsches Gesetz:**\n> [[Skizze ph-mb-coulomb]]\n> ~ F = k · [[Q₁ · Q₂ | r²]]\n> | Zeichen | Bedeutung | Einheit |\n> | F | Kraft | [F] = 1 N |\n> | Q₁, Q₂ | die beiden Ladungen | [Q] = 1 C |\n> | r | Abstand der Mittelpunkte | [r] = 1 m |\n> | k | Konstante, 9 · 10⁹ | [k] = 1 N · m²/C² |\n> Beide Körper spüren die gleiche Kraft.\n> **In Worten:** Je größer die Ladungen und je kleiner der Abstand, desto stärker die Kraft. Doppelter Abstand: nur ein Viertel."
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
    "text": "**Ein Staubkorn mit 2 nC spürt im Feld eine Kraft von 40 µN. Wie groß wäre sie bei 1 C?**\n\n[[Klick]]\n\n~ Q = 2 · 10⁻⁹ C\n~ F = 40 · 10⁻⁶ N\n~ E = [[F | Q]] [[+]] = [[40 · 10⁻⁶ N | 2 · 10⁻⁹ C]] [[+]] = 20 000 N/C\n\n[[Klick]]\n\n> **Elektrische Feldstärke:** Kraft pro Coulomb.\n> ~ E = [[F | Q]]\n> ~ F = Q · E\n> | Zeichen | Bedeutung | Einheit |\n> | E | elektrische Feldstärke | [E] = 1 N/C |\n> | F | Kraft | [F] = 1 N |\n> | Q | Ladung | [Q] = 1 C |\n> **In Worten:** Je stärker das Feld und je größer die Ladung, desto größer die Kraft.\n\nDasselbe kennst du von der Schwerkraft: Rund 10 N/kg ist die Kraft pro Kilogramm.\n\n[[Klick]]\n\n| Feld | Stärke |\n| zwischen zwei Platten | [[+]] überall gleich |\n| um eine Punktladung | [[+]] E = k · [[Q | r²]], nimmt nach außen schnell ab |"
   },
   {
    "typ": "text",
    "titel": "Spannung: der elektrische Höhenunterschied",
    "text": "**Eine Masse hochheben kostet Arbeit. Eine Ladung gegen das Feld schieben auch.**\n\n[[Klick]]\n\n[[Bild ph-schubsen]]\n\n| | Schwerkraft | Feld |\n| Kraft | m · g | [[+]] Q · E |\n| Weg | h | [[+]] d |\n| Arbeit | m · g · h | [[+]] Q · E · d |\n\n[[Klick]]\n\nDer Teil E · d heißt **Spannung** U. Dann bleibt:\n\n~ W = Q · ⟦E · d⟧ [[+]] = Q · ⟦U⟧\n\n[[Klick]]\n\n**Zahlenbeispiel:** Platten im Abstand 2 cm an 1000 V, Ladung 2 µC.\n\n~ U = 1000 V\n~ d = 0,02 m\n~ E = [[U | d]] [[+]] = [[1000 V | 0,02 m]] [[+]] = 50 000 V/m\n~ W = Q · U [[+]] = 2 · 10⁻⁶ · 1000 [[+]] = 0,002 J\n\n[[Klick]]\n\n> **Spannung:** Arbeit pro Ladung.\n> ~ U = [[W | Q]]\n> Im homogenen Feld:\n> ~ U = E · d\n> | Zeichen | Bedeutung | Einheit |\n> | U | Spannung | [U] = 1 J/C = 1 V (Volt) |\n> | W | Arbeit | [W] = 1 J |\n> | E | Feldstärke | [E] = 1 V/m = 1 N/C |\n> | d | Abstand der Platten | [d] = 1 m |\n> **In Worten:** Je stärker das Feld und je länger der Weg entlang der Feldlinien, desto größer die Spannung.\n> Alle Punkte mit gleicher Spannung bilden eine **Äquipotentialfläche**, wie eine Höhenschichtlinie im Gebirge.\n\n[[Klick]]\n\n**Schönes Wetter:** Zwischen Boden und Luft liegen rund 130 V pro Meter. Du spürst nichts davon, weil dein Körper leitet."
   },
   {
    "typ": "text",
    "titel": "Teilchen beschleunigen: das Elektronvolt",
    "text": "**Ein Elektron und ein schweres Xenon-Ion durchlaufen beide 1000 V. Wer hat am Ende mehr Energie?** Was glaubst du?\n\n[[Animation voltrennen]]\n\n[[Klick]]\n\n| Spannung | Energie |\n| 0 V | [[+]] 0 eV |\n| 500 V | [[+]] 500 eV |\n| 1000 V | [[+]] 1000 eV |\n\nBeide haben gleich viel, denn beide tragen eine Elementarladung.\n\n[[Klick]]\n\n> **Elektronvolt:** Energie, die ein Teilchen mit einer Elementarladung bei 1 V gewinnt.\n> ~ 1 eV = 1,6 · 10⁻¹⁹ J\n> **In Worten:** Je größer die Spannung, desto mehr Energie bekommt das Teilchen: 1000 V geben einem Elektron 1000 eV.\n\n[[Klick]]\n\n**Ionentriebwerk einer Raumsonde:** Wie schnell fliegt das Xenon-Ion hinaus?\n\n~ E_kin = 1000 eV [[+]] = 1,6 · 10⁻¹⁶ J\n~ m = 2,2 · 10⁻²⁵ kg\n~ E_kin = [[m · v² | 2]]\n~ v = √([[2 · E_kin | m]]) [[+]] ≈ 38 000 m/s [[+]] = 38 km/s\n\n[[Klick]]\n\nRund zehnmal so schnell wie das Gas einer normalen Rakete. Das leichte Elektron schafft bei gleicher Energie fast 19 000 km/s."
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
    "text": "**Ein Blitzgerät lädt sekundenlang auf und gibt alles in einer Tausendstelsekunde ab. Wo steckt die Ladung inzwischen?**\n\n[[Klick]]\n\n> **Kondensator:** zwei Metallflächen mit einem Isolator dazwischen. Er speichert Ladung.\n> ~ Q = C · U\n> | Zeichen | Bedeutung | Einheit |\n> | C | Kapazität | [C] = 1 C/V = 1 F (Farad) |\n> | Q | Ladung | [Q] = 1 C (Coulomb) |\n> | U | Spannung | [U] = 1 V |\n> **In Worten:** Je größer die Kapazität und je höher die Spannung, desto mehr Ladung.\n\n[[Klick]]\n\n[[Bild ph-kapaz]]\n\n| Änderung | Kapazität |\n| doppelte Fläche | [[+]] doppelt so groß |\n| halber Abstand | [[+]] doppelt so groß |\n| Isolator dazwischen | [[+]] größer |\n\n[[Klick]]\n\n| Gerät | Aufgabe des Kondensators |\n| Blitzgerät, Defibrillator | [[+]] langsam laden, blitzschnell entladen |\n| Netzteil | [[+]] Spannung glätten |\n| Touchscreen | [[+]] dein Finger ist die zweite Platte |"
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
    "text": "**Beim Starthilfegeben fließen 200 A durch das rote Kabel. Ein Handy misst das Magnetfeld.**\n\n[[Animation starthilfe]]\n\n[[Klick]]\n\n| Abstand | Feld B |\n| 10 cm | [[+]] 400 µT |\n| 20 cm | [[+]] 200 µT |\n| 40 cm | [[+]] 100 µT |\n| 80 cm | [[+]] 50 µT |\n\n[[Klick]]\n\nDoppelter Abstand: **halbes** Feld. Bei der Coulombkraft war es ein Viertel.\n\n[[Klick]]\n\n**So rechnet man das aus:** 10 cm neben dem Kabel.\n\n~ I = 200 A\n~ r = 0,1 m\n~ B = 2 · 10⁻⁷ · [[I | r]] [[+]] = 2 · 10⁻⁷ · [[200 | 0,1]] [[+]] = 4 · 10⁻⁴ T [[+]] = 400 µT\n\n[[Klick]]\n\n> **Feld eines geraden Drahts:**\n> ~ B = [[μ₀ | 2π]] · [[I | r]]\n> | Zeichen | Bedeutung | Einheit |\n> | B | magnetische Flussdichte | [B] = 1 T (Tesla) |\n> | I | Strom­stärke | [I] = 1 A |\n> | r | Abstand vom Draht | [r] = 1 m |\n> [[μ₀ | 2π]] = 2 · 10⁻⁷ T·m/A\n> **In Worten:** Je stärker der Strom und je näher am Draht, desto stärker das Feld.\n\n[[Klick]]\n\n| Feld | Stärke |\n| Erde | 50 µT |\n| Kühlschrank­magnet | 5 mT |\n| stärkster Dauermagnet | 1 T |\n| MRT im Krankenhaus | 1,5 T bis 3 T |"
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
    "text": "**Eine Spule mit 1000 Windungen, 20 cm lang, 2 A. Hebt sie ein Auto?** Was glaubst du?\n\n[[Animation schrottmagnet]]\n\n[[Klick]]\n\n**Zahlenbeispiel** ohne Eisenkern:\n\n~ [[N | l]] = [[1000 | 0,2 m]] [[+]] = 5000 Windungen pro Meter\n~ I = 2 A\n~ B = μ₀ · I · [[N | l]] [[+]] = 4π · 10⁻⁷ · 2 · 5000 [[+]] = 0,0126 T\n\n[[Klick]]\n\n| | Flussdichte | hebt |\n| ohne Kern | [[+]] 0,0126 T | [[+]] keine Dose |\n| mit Eisenkern (100-fach) | [[+]] 1,26 T | [[+]] ein Auto |\n\n[[Klick]]\n\n> **Magnetfeld einer langen Spule:**\n> ~ B = μᵣ · μ₀ · I · [[N | l]]\n> μᵣ sagt, wievielmal so stark der Kern das Feld macht: Luft 1, Eisen ab 100. Bei etwa 2 T sind alle Elementarmagnete ausgerichtet, mehr geht kaum.\n> **In Worten:** Je stärker der Strom und je dichter die Windungen liegen, desto stärker das Feld.\n\n[[Klick]]\n\n[[Bild ph-spulfeld]]\n\n**Wo ist der Nordpol?** Finger der rechten Hand in Stromrichtung um die Spule legen: Der Daumen zeigt zum Nordpol.\n\n[[Klick]]\n\nElektromagnete kann man **ausschalten**: Türöffner, Relais, Sicherungsautomat, MRT."
   },
   {
    "typ": "text",
    "titel": "Das Magnetfeld drückt auf den Strom",
    "text": "**Strom wirkt auf Magnete. Wirkt ein Magnet auch auf Strom?** Wir hängen einen Draht zwischen die Pole.\n\n[[Animation leiterschaukel]]\n\n[[Klick]]\n\n| Strom | Kraft |\n| 0 A | [[+]] 0 N |\n| 5 A | [[+]] 0,3 N |\n| 10 A | [[+]] 0,6 N |\n| 20 A | [[+]] 1,2 N |\n\n[[Klick]]\n\n**Zahlenbeispiel E-Bike-Motor:** 10 cm Draht im Feld 0,6 T, 20 A.\n\n~ B = 0,6 T\n~ I = 20 A\n~ l = 0,1 m\n~ F = B · I · l [[+]] = 0,6 · 20 · 0,1 [[+]] = 1,2 N\n\nMit vielen Windungen reicht das für den Berg.\n\n[[Klick]]\n\n> **Lorentzkraft** auf einen Draht quer zum Feld:\n> ~ F = B · I · l\n> | Zeichen | Bedeutung | Einheit |\n> | F | Kraft | [F] = 1 N |\n> | B | magnetische Flussdichte | [B] = 1 N/(A · m) = 1 T (Tesla) |\n> | I | Strom­stärke | [I] = 1 A |\n> | l | Länge des Drahts im Feld | [l] = 1 m |\n> Sie steht quer zum Strom **und** quer zum Feld. Läuft der Draht entlang der Feldlinien, ist sie null.\n> **In Worten:** Je stärker das Feld, je größer der Strom und je länger der Draht im Feld, desto größer die Kraft.\n\n[[Klick]]\n\n[[Bild ph-uvw]]\n\n**UVW-Regel, rechte Hand:**\n\n| Finger | zeigt |\n| Daumen | [[+]] **U**rsache: Strom I |\n| Zeigefinger | [[+]] **V**ermittlung: Feld B |\n| Mittelfinger | [[+]] **W**irkung: Kraft F |"
   },
   {
    "typ": "text",
    "titel": "Teilchen auf Kreisbahnen",
    "text": "**Ein geladenes Teilchen fliegt quer durch ein Magnetfeld. Wird es schneller?** Was glaubst du?\n\n[[Animation teilchenkreis]]\n\n[[Klick]]\n\n| | Kreis |\n| doppelt so schnell | [[+]] doppelt so groß |\n| doppeltes Feld | [[+]] halb so groß |\n\nSchneller wird es nie: Die Kraft steht immer **quer** zur Bewegung.\n\n[[Klick]]\n\nDie Lorentzkraft ist hier die Zentripetalkraft:\n\n~ Q · v · B = [[m · v² | r]]  | · r\n~ Q · v · B · r = m · v²  | : (Q · v · B)\n~ r = [[m · v | Q · B]]\n\n[[Klick]]\n\n> **Lorentzkraft auf ein Teilchen** quer zum Feld:\n> ~ F = Q · v · B\n> ~ r = [[m · v | Q · B]]\n> **In Worten:** Je schneller das Teilchen, desto größer die Kraft und desto weiter der Kreis. Je stärker das Feld, desto enger der Kreis.\n\n[[Klick]]\n\n**CERN:** Ein Proton fliegt fast mit Lichtgeschwindigkeit durch 8,3 T.\n\n~ F = 1,6 · 10⁻¹⁹ · 3 · 10⁸ · 8,3 [[+]] = 4 · 10⁻¹⁰ N\n\nFür ein Proton ist das riesig. Nur so bleibt es auf seiner 27 km langen Runde."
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
    "text": "**Eine Metallstange fährt quer durch ein Magnetfeld. Was machen ihre freien Elektronen?**\n\n[[Animation stangefaehrt]]\n\n[[Klick]]\n\n| Tempo | Spannung |\n| 0 m/s | [[+]] 0 V |\n| 1 m/s | [[+]] 0,1 V |\n| 2 m/s | [[+]] 0,2 V |\n| 4 m/s | [[+]] 0,4 V |\n\n[[Klick]]\n\nDie Lorentzkraft schiebt die Elektronen an ein Ende. Dort ist Minus, am anderen Ende Plus.\n\n[[Klick]]\n\n**Zahlenbeispiel:**\n\n~ B = 0,5 T\n~ l = 0,2 m\n~ v = 4 m/s\n~ U = B · l · v [[+]] = 0,5 · 0,2 · 4 [[+]] = 0,4 V\n\n[[Klick]]\n\n> **Bewegter Leiter** quer zum Feld:\n> ~ U = B · l · v\n> **In Worten:** Je stärker das Feld, je länger der Leiter und je schneller er sich bewegt, desto größer die Spannung.\n\n[[Klick]]\n\n**Flugzeug im Erdfeld:** 60 m Spannweite, 250 m/s.\n\n~ U = 4 · 10⁻⁵ · 60 · 250 [[+]] = 0,6 V\n\nSo viel liegt zwischen den Flügelspitzen. Eine Lampe bringt das nicht zum Leuchten."
   },
   {
    "typ": "text",
    "titel": "Der magnetische Fluss",
    "text": "**Warum gibt es in der Spule nur bei einer Änderung Spannung?**\n\n[[Klick]]\n\nZähle die Feldlinien, die durch die Spule gehen. Diese Zahl nennt man den **magnetischen Fluss** Φ („Phi“).\n\n[[Klick]]\n\n| | Fluss Φ | Spannung |\n| Magnet kommt | [[+]] wird größer | [[+]] ja |\n| Magnet liegt still | [[+]] bleibt gleich | [[+]] nein |\n| Magnet geht | [[+]] wird kleiner | [[+]] ja, umgekehrt |\n\n[[Klick]]\n\n**Zahlenbeispiel:** Spule mit 100 Windungen. Der Fluss steigt in 0,5 s von 1 mWb auf 3 mWb.\n\n~ ΔΦ = 3 mWb − 1 mWb [[+]] = 2 mWb = 0,002 Vs\n~ Δt = 0,5 s\n~ U = N · [[ΔΦ | Δt]] [[+]] = 100 · [[0,002 | 0,5]] [[+]] = 0,4 V\n\n[[Klick]]\n\n> **Induktionsgesetz:**\n> ~ U = −N · [[ΔΦ | Δt]]\n> | Zeichen | Bedeutung | Einheit |\n> | U | induzierte Spannung | [U] = 1 V |\n> | N | Zahl der Windungen | keine |\n> | ΔΦ | Änderung des magnetischen Flusses | [ΔΦ] = 1 V · s = 1 Wb (Weber) |\n> | Δt | dafür gebrauchte Zeit | [Δt] = 1 s |\n> Das Minus steht für die Richtung. Mehr dazu im nächsten Schritt.\n> **In Worten:** Je schneller sich der Fluss ändert und je mehr Windungen, desto größer die Spannung."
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
    "text": "**Der Sender aus der Animation strahlt mit 100 MHz.** In 1 Sekunde verlassen 100 Millionen Wellen die Antenne, und die erste ist dann schon 300 000 km weit weg.\n\n[[Bild ph-emwelle]]\n\n~ c = 3 · 10⁸ m/s\n~ f = 100 MHz = 10⁸ Hz\n~ λ = [[c | f]] [[+]] = [[3 · 10⁸ | 10⁸]] [[+]] = 3 m\n\n[[Klick]]\n\n| Frequenz | Wellen­länge |\n| 100 MHz | 3 m |\n| 200 MHz | [[+]] 1,5 m |\n| 1000 MHz = 1 GHz | [[+]] 0,3 m = 30 cm |\n\nDoppelte Frequenz, halbe Wellenlänge. Das Produkt bleibt immer gleich.\n\n[[Klick]]\n\n> **Wellengleichung**\n> ~ c = λ · f\n> Im Vakuum sind **alle** elektromagnetischen Wellen gleich schnell:\n> ~ c = 3 · 10⁸ m/s\n> **In Worten:** Je höher die Frequenz, desto kürzer die Welle.\n\n**In Glas und Wasser ist Licht langsamer:**\n\n~ c_Wasser = [[c | n]] [[+]] = [[3 · 10⁸ | 1,33]] [[+]] = 2,26 · 10⁸ m/s\n\nn heißt Brechzahl (Wasser 1,33, Glas 1,5). Darum sieht der Strohhalm im Wasserglas geknickt aus."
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
    "text": "**Licht kommt in Portionen, den Photonen.** Um ein Elektron aus einem Atom zu werfen, braucht man etwa 10 eV. Schaffen das viele schwache Photonen gemeinsam?\n\n[[Animation photonenstoss]]\n\n[[Klick]]\n\nNein. Ein Elektron nimmt immer nur **ein** Photon auf. Es zählt nicht, wie viele kommen, sondern wie stark jedes einzelne ist.\n\n[[Klick]]\n\n**Wie viel Energie hat ein rotes Photon?**\n\n~ h = 6,63 · 10⁻³⁴ J·s\n~ λ = 700 nm = 7 · 10⁻⁷ m\n~ f = [[c | λ]] [[+]] = [[3 · 10⁸ | 7 · 10⁻⁷]] [[+]] = 4,3 · 10¹⁴ Hz\n~ E = h · f [[+]] = 6,63 · 10⁻³⁴ · 4,3 · 10¹⁴ [[+]] = 2,8 · 10⁻¹⁹ J\n~ E = [[2,8 · 10⁻¹⁹ | 1,6 · 10⁻¹⁹]] eV [[+]] = 1,8 eV\n\n> **Energie eines Photons**\n> ~ E = h · f   E = [[h · c | λ]]\n> | Zeichen | Bedeutung | Einheit |\n> | E | Energie des Photons | [E] = 1 J, oft 1 eV = 1,6 · 10⁻¹⁹ J |\n> | h | Planck’sche Konstante, 6,63 · 10⁻³⁴ | [h] = 1 J · s |\n> | f | Frequenz | [f] = 1 Hz |\n> **In Worten:** Je höher die Frequenz und je kürzer die Wellenlänge, desto mehr Energie hat ein Photon."
   },
   {
    "typ": "text",
    "titel": "Was Strahlung im Körper macht",
    "text": "**Drei Stufen der Wirkung.** Wo auf der Skala liegt dein Handy?\n\n[[Bild ph-wirkung]]\n\n| Strahlung | ein Photon |\n| Handy, 2 GHz | [[+]] 8 µeV |\n| rotes Licht | [[+]] 1,8 eV |\n| Röntgen, 0,1 nm | [[+]] 12 400 eV |\n\n[[Klick]]\n\n| Wirkung | was passiert | Strahlung |\n| Erwärmung | Moleküle wackeln stärker | [[+]] Radio, Mikro­wellen, Infrarot |\n| photo­chemisch | Moleküle verändern sich: Sehen, Photo­synthese, Sonnenbrand | [[+]] Licht, UV-A, UV-B |\n| ionisie­rend | Elektronen fliegen heraus, Krebsrisiko | [[+]] hartes UV, Röntgen, Gamma |\n\n**Stellung nehmen:** „5G grillt unsere Zellen wie eine Mikrowelle!“ Vergleiche zuerst die Energie eines Photons (8 µeV gegen 10 eV), dann die Leistung (Handy höchstens 2 W, Herd 800 W im geschlossenen Metallkasten). Was ist nachgewiesen, was nicht?"
   },
   {
    "typ": "text",
    "titel": "Linien: der Fingerabdruck der Atome",
    "text": "**Eine Prise Kochsalz in der Gasflamme:** Die blaue Flamme wird knallgelb. Woher kommt genau diese Farbe?\n\n[[Animation flammenfarbe]]\n\n[[Klick]]\n\nNach Bohr haben Elektronen im Atom nur bestimmte **Energiestufen**. Im Natrium ist der Sprung 2,1 eV hoch.\n\n~ ΔE = 2,1 eV [[+]] = 2,1 · 1,6 · 10⁻¹⁹ J [[+]] = 3,36 · 10⁻¹⁹ J\n~ f = [[ΔE | h]] [[+]] = [[3,36 · 10⁻¹⁹ | 6,63 · 10⁻³⁴]] [[+]] = 5,07 · 10¹⁴ Hz\n~ λ = [[c | f]] [[+]] = [[3 · 10⁸ | 5,07 · 10¹⁴]] [[+]] = 5,9 · 10⁻⁷ m [[+]] = 590 nm\n\nDas ist genau das Gelb der alten Straßenlampen.\n\n> **Bohr’sche Frequenzbedingung**\n> [[Skizze ph-sprung]]\n> ~ ΔE = h · f\n> Umgekehrt kann ein Atom nur Photonen mit genau passender Energie **schlucken** (Absorption).\n> **In Worten:** Je größer der Sprung im Atom, desto höher die Frequenz des Lichts."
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
    "text": "**Mit einem Maßband kann man die Wellenlänge von Licht messen.** Der Trick: Im Bild steckt derselbe Winkel α zweimal.\n\n[[Bild ph-doppelspalt]]\n\n~ sin α = [[λ | a]]\n~ tan α = [[b | L]]\n\nBei kleinen Winkeln sind sin α und tan α fast gleich:\n\n~ [[λ | a]] = [[b | L]]  | · a\n~ λ = [[a · b | L]]\n\n[[Klick]]\n\n**Grüner Laserpointer** an einem Gitter mit 80 Linien pro mm:\n\n~ a = [[1 mm | 80]] [[+]] = 0,0125 mm [[+]] = 1,25 · 10⁻⁵ m\n~ L = 1,5 m\n~ b = 6,4 cm = 0,064 m\n~ λ = [[a · b | L]] [[+]] = [[1,25 · 10⁻⁵ · 0,064 | 1,5]] [[+]] = 5,33 · 10⁻⁷ m [[+]] = 533 nm\n\n> **Doppelspalt und Gitter** (erste helle Stelle neben der Mitte)\n> ~ λ = [[a · b | L]]\n> a Abstand der Spalte, b Abstand von der Mitte, L Abstand zum Schirm. **Alles in Meter!**\n> **In Worten:** Je länger die Welle, desto weiter außen liegt die helle Stelle.\n\n[[Klick]]\n\n| Änderung | Streifen |\n| Rot statt Grün | [[+]] weiter auseinander (λ größer) |\n| mehr Linien pro mm | [[+]] weiter auseinander (a kleiner) |\n| weißes Licht | [[+]] Regenbogen, nur die Mitte bleibt weiß |"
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
    "text": "**Ein Tisch strahlt, eine Glühbirne strahlt, die Sonne strahlt.** Warum sehen wir nur zwei davon im Dunkeln leuchten?\n\n[[Animation gluehkurve]]\n\n[[Klick]]\n\n| T | λ_max | λ_max · T |\n| 1450 K | 2000 nm | 2,9 · 10⁻³ K·m |\n| 2900 K | [[+]] 1000 nm | [[+]] 2,9 · 10⁻³ K·m |\n| 5800 K | [[+]] 500 nm | [[+]] 2,9 · 10⁻³ K·m |\n\nDoppelte Temperatur, halbe Wellenlänge. Das Produkt ist immer gleich.\n\n> **Wien’sches Verschiebungsgesetz**\n> [[Skizze ph-mb-wien]]\n> ~ λ_max = [[b | T]]\n> mit b = 2,9 · 10⁻³ K·m.\n> **In Worten:** Je heißer der Körper, desto kurzwelliger strahlt er.\n\n[[Klick]]\n\n**Wie heiß ist der rötliche Stern Aldebaran?** Er strahlt bei 750 nm am stärksten.\n\n~ λ_max = 750 nm = 7,5 · 10⁻⁷ m\n~ T = [[b | λ_max]] [[+]] = [[2,9 · 10⁻³ | 7,5 · 10⁻⁷]] [[+]] = 3870 K\n\nKühler als die Sonne. Genauso misst das Ohrthermometer Fieber: Es berührt nichts, es misst nur die Wärmestrahlung."
   },
   {
    "typ": "text",
    "titel": "Doppelt so heiß, wie viel mehr?",
    "text": "**Was glaubst du?** Ein Körper wird von 300 K auf 600 K erhitzt. Strahlt er doppelt, viermal oder sechzehnmal so stark?\n\n[[Klick]]\n\n> **Stefan-Boltzmann-Gesetz**\n> [[Skizze ph-mal16]]\n> ~ P = σ · A · T⁴\n> mit σ = 5,67 · 10⁻⁸ W/(m²·K⁴), A Oberfläche, **T in Kelvin**.\n> **In Worten:** Je größer die Oberfläche und je heißer der Körper, desto mehr strahlt er ab. Die Temperatur zählt dabei am meisten.\n\n2⁴ = 16, also sechzehnmal so stark.\n\n[[Klick]]\n\n**Wie viel strahlst du ab?** Deine Haut strahlt hinaus, die Wände strahlen zurück:\n\n~ T_Haut = 33 °C = 306 K\n~ T_Raum = 20 °C = 293 K\n~ A = 1,4 m²\n~ P = σ · A · (T_Haut⁴ − T_Raum⁴)\n~ P = 5,67 · 10⁻⁸ · 1,4 · (306⁴ − 293⁴) W [[+]] = 111 W\n\nSo viel wie eine alte Glühbirne. Darum friert man ohne Kleidung schon bei 20 °C.\n\n| Körper | λ_max | sichtbar? |\n| Tisch, 300 K | [[+]] rund 10 µm | [[+]] nein, nur Infrarot |\n| Glühfaden, 2800 K | [[+]] rund 1000 nm | [[+]] wenig, fast alles Infrarot |\n| Sonne, 5800 K | [[+]] 500 nm | [[+]] ja, Maximum im Sichtbaren |\n| Rigel, 12 000 K | [[+]] 240 nm | [[+]] ja, bläulich, viel UV |"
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
    "text": "> | Begriff | Das Wichtigste |\n> | Interfe­renz | kohärentes Licht: Gang­unterschied λ hell, ½ λ dunkel |\n> | Gitter | λ = a · b / L, rot weiter außen als blau |\n> | Polari­sation | nur bei Transversal­wellen, gekreuzte Filter dunkel, LCD |\n> | Wien | λ_max = b / T: je heißer, desto kurzwelliger |\n> | Stefan-Boltzmann | P = σ · A · T⁴: doppelte Temperatur, 16-fache Leistung |\n> | Treibhaus | Sonnenlicht hinein, Infrarot teilweise zurück: +15 °C statt −18 °C |\n\n**Rückblick:** Zurück zu den zwei Taschenlampen: Welches Wort hat gefehlt, damit Streifen entstehen?\n\n**Weiter:** Am Doppelspalt ist Licht eine Welle, am Schirm kommt es als Teilchen an. Das klärt der Lernpfad zur Quantenphysik."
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
    "text": "**Beim Wasserstoff kennt man die Stufen genau.** Die Energien sind negativ, weil das Elektron gebunden ist. Bei 0 eV ist es frei.\n\n[[Bild ph-termschema]]\n\n**Sprung von Stufe 5 auf Stufe 2:**\n\n~ E₅ = −0,54 eV\n~ E₂ = −3,4 eV\n~ ΔE = −0,54 − (−3,4) [[+]] = 2,86 eV\n\n[[Klick]]\n\n**In Joule umrechnen.** 1 Elektronvolt (eV) sind 1,6 · 10⁻¹⁹ J:\n\n~ ΔE = 2,86 · 1,6 · 10⁻¹⁹ J [[+]] = 4,58 · 10⁻¹⁹ J\n\n**Frequenz und Wellenlänge** des Photons, mit E = h · f:\n\n~ f = [[ΔE | h]] [[+]] = [[4,58 · 10⁻¹⁹ J | 6,63 · 10⁻³⁴ J·s]] [[+]] = 6,9 · 10¹⁴ Hz\n~ λ = [[c | f]] [[+]] = [[3 · 10⁸ m/s | 6,9 · 10¹⁴ Hz]] [[+]] = 434 nm\n\nDas ist die violette Linie.\n\n[[Klick]]\n\n> **Energie des Photons beim Quantensprung**\n> ~ ΔE = h · f = [[h · c | λ]]\n> h = 6,63 · 10⁻³⁴ J·s ist das **Planck’sche Wirkungsquantum**.\n> **In Worten:** Je größer der Sprung, desto kürzer die Wellenlänge. Große Sprünge geben blaues Licht und UV, kleine rotes Licht und Infrarot.\n\n[[Klick]]\n\n**Schneller geht es** mit h · c = 1240 eV · nm:\n\n~ λ = [[1240 | ΔE]] [[+]] = [[1240 | 2,86]] [[+]] = 434 nm\n\n| Sprung | ΔE in eV | λ in nm | Farbe |\n| 5 → 2 | [[+]] 2,86 | [[+]] 434 | [[+]] violett |\n| 4 → 2 | [[+]] 2,55 | [[+]] 486 | [[+]] blaugrün |\n| 3 → 2 | [[+]] 1,89 | [[+]] 656 | [[+]] rot |\n| 2 → 1 | [[+]] 10,2 | [[+]] 122 | [[+]] UV, unsichtbar |\n\nSichtbare Photonen haben 1,6 eV (rot) bis 3,3 eV (violett).\n\n**Für Interessierte:** Alle Stufen des Wasserstoffs in einer Formel:\n\n~ E_n = −[[13,6 eV | n²]]\n\nDie Linien heißen nach ihren Entdeckern Balmer (auf Stufe 2), Lyman (auf Stufe 1) und Paschen (auf Stufe 3)."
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
    "text": "**De Broglie drehte 1924 den Gedanken um:** Wenn Wellen Teilchen sind, sind dann Teilchen auch Wellen? Je größer der Impuls p, desto kürzer sollte die Wellenlänge sein.\n\n**Ein Elektron, mit 100 V beschleunigt** (m = 9,11 · 10⁻³¹ kg):\n\n~ E_kin = e · U [[+]] = 1,6 · 10⁻¹⁹ · 100 [[+]] = 1,6 · 10⁻¹⁷ J\n~ v = √([[2 · E_kin | m]]) [[+]] = √([[2 · 1,6 · 10⁻¹⁷ | 9,11 · 10⁻³¹]]) [[+]] = 5,9 · 10⁶ m/s\n~ p = m · v [[+]] = 5,4 · 10⁻²⁴ kg·m/s\n~ λ = [[h | p]] [[+]] = [[6,63 · 10⁻³⁴ | 5,4 · 10⁻²⁴]] [[+]] = 1,2 · 10⁻¹⁰ m\n\nDas ist ungefähr so groß wie ein Atom. Als Gitter taugt also ein Kristall!\n\n[[Klick]]\n\n> **De-Broglie-Wellenlänge**\n> [[Skizze ph-broglie]]\n> ~ λ = [[h | p]] = [[h | m · v]]\n> **In Worten:** Je schwerer und je schneller ein Teilchen, desto **kürzer** seine Wellenlänge.\n\n[[Klick]]\n\n**Und es stimmt:**\n\n| Jahr | Versuch |\n| 1927 | [[+]] Davisson und Germer: Elektronen werden am Kristall gebeugt |\n| 1961 | [[+]] Jönsson: Elektronen am Doppelspalt |\n| 1989 | [[+]] Tonomura: einzeln, Punkt für Punkt |\n| 1999 | [[+]] Zeilinger und Arndt in Wien: Fußball-Moleküle aus 60 Atomen |\n| 2019 | [[+]] Wien: Moleküle aus 2000 Atomen |"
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
    "text": "**Was passiert, wenn man ein Elektron immer enger einsperrt?**\n\n[[Animation eingesperrt]]\n\n[[Klick]]\n\nEine Welle hat keinen genauen Ort. Δx ist die Unschärfe des Orts, Δp die Unschärfe des Impulses:\n\n| Δx | 1 | 0,5 | 0,25 |\n| Δp | [[+]] 1 | [[+]] 2 | [[+]] 4 |\n\nHalber Platz, doppelte Unruhe.\n\n> **Unbestimmtheitsrelation (Heisenberg 1927)**\n> ~ Δx · Δp ≥ [[h | 4 · π]]\n> **In Worten:** Je genauer der **Ort** festliegt, desto unbestimmter ist der **Impuls**.\n> Das liegt nicht am Messgerät, sondern an der Natur.\n\n[[Klick]]\n\n**Wie groß ist das in Zahlen?** Mit Δp = m · Δv:\n\n| Objekt | Δx | kleinstes Δv |\n| Elektron im Atom | 10⁻¹⁰ m | [[+]] 580 km in der Sekunde |\n| Fußball | 1 mm | [[+]] 10⁻³¹ m/s, merkt niemand |\n\n[[Klick]]\n\n| Folge | warum |\n| keine Bahnen im Atom | [[+]] Ort **und** Impuls genau: das gibt es nicht |\n| Atome stürzen nicht ein | [[+]] im Kern eingesperrt hätte das Elektron riesige Energie |\n| **Nullpunkts­energie** | [[+]] ein eingesperrtes Teilchen ruht nie, auch nicht bei 0 K; Helium bleibt flüssig |"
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
    "text": "**Tom fliegt mit 0,6 c.** Während das Licht schräg 5 m weit läuft, fliegt die Uhr 3 m weiter. Wie weit sind die Spiegel voneinander entfernt?\n\n[[Bild ph-lichtweg]]\n\n~ d² = 5² − 3² [[+]] = 16\n~ d = 4 m\n\nFür Tom läuft das Licht also nur 4 m, für Mia 5 m. Beide messen dasselbe c. Darum vergehen bei Tom nur 4 Teile Zeit, wenn bei Mia 5 vergehen:\n\n~ τ = [[4 | 5]] [[+]] = 0,8\n\n[[Klick]]\n\n**Allgemein**, mit t für Mia und t′ für Tom:\n\n~ (c · t)² = (v · t)² + (c · t′)²\n\n> **Zeitdilatation (Zeitdehnung)**\n> ~ t′ = t · τ   τ = √(1 − [[v² | c²]])\n> t Zeit des ruhenden Beobachters, t′ Zeit auf der bewegten Uhr. **Bewegte Uhren gehen langsamer.** Nicht nur Uhren: auch Herzschlag und Altern.\n> **In Worten:** Je schneller sich eine Uhr bewegt, desto langsamer geht sie, vom ruhenden Beobachter aus gesehen."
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
    "text": "**Eine Rückfrage an Ben:** Für den Hinflug (6 Lichtjahre) hat seine Borduhr nur 4,5 Jahre gezeigt. War er schneller als das Licht?\n\n[[Klick]]\n\nNein. Aus seiner Sicht war die **Strecke kürzer**:\n\n~ L = 6 Lj\n~ τ = 0,6\n~ L′ = L · τ [[+]] = 6 · 0,6 [[+]] = 3,6 Lj\n~ t′ = [[L′ | v]] [[+]] = [[3,6 | 0,8]] [[+]] = 4,5 Jahre\n\n> **Längenkontraktion (Lorentzkontraktion)**\n> [[Skizze ph-laenge]]\n> ~ L′ = L · τ\n> L Länge in Ruhe, L′ Länge des bewegten Körpers. Verkürzt wird nur **in Bewegungsrichtung**, quer dazu ändert sich nichts.\n> **In Worten:** Je schneller ein Körper, desto kürzer ist er in Bewegungsrichtung, vom ruhenden Beobachter aus gesehen.\n\nFür die Leute an Bord ist das Raumschiff normal lang. Aus ihrer Sicht sind **wir** gestaucht."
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
    "text": "**Was glaubst du?** Eine Rakete hat einen Antrieb, der ewig gleich stark schiebt. Nach Newton wird sie immer schneller. Überholt sie irgendwann das Licht?\n\n[[Animation ewigantrieb]]\n\n[[Klick]]\n\nNein. Je schneller sie ist, desto schwerer lässt sie sich weiter beschleunigen. Ihre **Masse nimmt zu**.\n\n**Eine 1000-kg-Sonde fliegt mit 0,6 c:**\n\n~ m₀ = 1000 kg\n~ τ = 0,8\n~ m = [[m₀ | τ]] [[+]] = [[1000 | 0,8]] [[+]] = 1250 kg\n\n| v | m : m₀ |\n| 0,6 c | 1,25 |\n| 0,9 c | [[+]] 2,3 |\n| 0,99 c | [[+]] 7,1 |\n| 0,9999 c | [[+]] 71 |\n| c | [[+]] unendlich |\n\n> **Dynamische Masse**\n> ~ m = [[m₀ | τ]]\n> m₀ Masse in Ruhe. **Kein Körper mit Ruhemasse erreicht c.** Nur Teilchen ohne Ruhemasse (Photonen) fliegen mit c.\n> **In Worten:** Je näher an der Lichtgeschwindigkeit, desto größer die Masse, ohne Grenze.\n\n**Am CERN** haben die Protonen fast c. Ihre Masse ist dort rund 7000-mal so groß wie in Ruhe, darum braucht man riesige Magnete, um sie auf der Bahn zu halten."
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
    "text": "**Was glaubst du?** Die Sonne wird plötzlich zu einem Schwarzen Loch, ihre Masse bleibt gleich. Saugt sie die Erde ein?\n\n[[Animation sonnenloch]]\n\n[[Klick]]\n\nNein. Die Gravitation hängt nur von **Masse und Abstand** ab. Gefährlich ist es nur ganz nahe:\n\n> **Schwarzschild-Radius**\n> [[Skizze ph-ereignis]]\n> ~ r_S = [[2 · G · M | c²]]\n> Drückt man eine Masse auf diesen Radius zusammen, entkommt nicht einmal Licht. Die Grenze heißt **Ereignishorizont**.\n> **In Worten:** Je mehr Masse, desto größer der Radius: doppelte Masse, doppelter Radius.\n\n[[Klick]]\n\n| Masse | r_S |\n| Erde | [[+]] 9 mm, eine Haselnuss |\n| Sonne | [[+]] 3 km, eine Kleinstadt |\n| Zentrum der Milchstraße (4 Millionen Sonnen) | [[+]] 12 Millionen km |\n\n**Woher weiß man, dass es sie gibt?** Im Zentrum der Milchstraße kreisen Sterne um etwas Unsichtbares (Nobelpreis 2020). 2019 gab es das erste „Foto“ aus der Galaxie M87: ein leuchtender Ring aus heißem Gas um einen dunklen Fleck."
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
    "text": "**Mini-Experiment:** Streck den Daumen aus und schließ abwechselnd das linke und das rechte Auge. Der Daumen springt vor dem Hintergrund. Hol ihn näher heran: Springt er mehr oder weniger?\n\n[[Animation sternsprung]]\n\n[[Klick]]\n\nDie beiden „Augen“ sind die Erde im Jänner und im Juli. Der halbe Sprung heißt **Parallaxe** α. Man misst sie in Bogensekunden: 1″ ist der 3600. Teil von einem Grad.\n\n| α in ″ | 1 | 0,5 | 0,1 |\n| Entfernung L in pc | [[+]] 1 | [[+]] 2 | [[+]] 10 |\n\nHalber Winkel, doppelte Entfernung.\n\n[[Klick]]\n\n> **Entfernung aus der Parallaxe**\n> [[Skizze ph-parallaxe]]\n> ~ L = [[1 | α]]\n> | Zeichen | Bedeutung | Einheit |\n> | L | Entfernung | [L] = 1 pc (Parsec) |\n> | α | Parallaxe | [α] = 1″ (Bogensekunde) |\n> **In Worten:** Je kleiner der Sprung am Himmel, desto weiter weg ist der Stern.\n\n[[Klick]]\n\n**Der nächste Stern, Proxima Centauri,** hat α = 0,77″:\n\n~ L = [[1 | 0,77]] [[+]] = 1,3 pc\n~ L = 1,3 · 3,26 Lj [[+]] = 4,2 Lj\n\nSchon beim nächsten Stern ist der Winkel so klein wie eine 1-Euro-Münze in 6 km Entfernung. Der Satellit Gaia misst noch viel kleinere Winkel, so kennt man die Entfernung von mehr als einer Milliarde Sternen. Bei fernen Galaxien hilft nur ein anderer Trick. Er kommt gleich."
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
    "text": "**Edwin Hubble** fand in den 1920er-Jahren: Fast alle Galaxien zeigen Rotverschiebung. Sie fliegen von uns weg! Sind wir also der Mittelpunkt?\n\n[[Animation hefeteig]]\n\n[[Klick]]\n\n| Entfernung R in Mpc | 1 | 10 | 100 |\n| Geschwin­digkeit v in km/s | [[+]] 70 | [[+]] 700 | [[+]] 7000 |\n\n10-mal so weit, 10-mal so schnell. 1 Mpc (Megaparsec) sind rund 3 Millionen Lichtjahre.\n\n> **Hubble-Gesetz**\n> ~ v = H · R\n> H ≈ 70 km/s pro Megaparsec\n> Nicht die Galaxien fliegen, der **Raum selbst** dehnt sich aus.\n> **In Worten:** Je weiter weg eine Galaxie ist, desto schneller entfernt sie sich.\n\nDas ist der andere Trick: Aus der Rotverschiebung bekommt man v und daraus die Entfernung.\n\n[[Klick]]\n\n**Wie lange ist das her?** Eine Galaxie ist heute 1 Mpc = 3,1 · 10¹⁹ km entfernt und wird mit 70 km/s weitergetragen. Wann war sie bei uns?\n\n~ t = [[R | v]] [[+]] = [[3,1 · 10¹⁹ km | 70 km/s]] [[+]] = 4,4 · 10¹⁷ s\n\nDas sind 14 Milliarden Jahre. Genauer sagt man heute: **13,8 Milliarden Jahre**. Damals war alles dicht beisammen, das war der **Urknall**.\n\n[[Klick]]\n\n**Nimm Stellung:** „Alle fliegen von uns weg, also sind wir das Zentrum.“ Was sagt die Rosine C dazu?"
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
    "text": "**Rot ist kühl, Blau ist heiß.** Bei Sternen ist es umgekehrt wie beim Wasserhahn. Warum?\n\n[[Animation gluehkurve]]\n\n[[Klick]]\n\nJe heißer, desto weiter links liegt das Maximum λ_max ([[Lernpfad: Licht als Welle und Wärmestrahlung]]):\n\n| T in K | 2900 | 5800 | 11600 |\n| λ_max in nm | [[+]] 1000 | [[+]] 500 | [[+]] 250 |\n\nDoppelt so heiß, halbe Wellenlänge.\n\n[[Klick]]\n\n**Wega,** der hellste Stern am Sommerhimmel, hat λ_max = 302 nm:\n\n~ T = [[2,9 · 10⁻³ | λ_max]] [[+]] = [[2,9 · 10⁻³ | 302 · 10⁻⁹]] [[+]] = 9600 K\n\nDarum leuchtet sie bläulich weiß.\n\n[[Klick]]\n\n> **Wien’sches Verschiebungsgesetz**\n> ~ λ_max · T = 2,9 · 10⁻³ K·m\n> ~ T = [[2,9 · 10⁻³ K·m | λ_max]]\n> **In Worten:** Je heißer der Stern, desto kürzer die Wellenlänge, bei der er am stärksten strahlt.\n\n[[Klick]]\n\n| Klasse | Farbe | Temperatur | Beispiel |\n| O, B | [[+]] blau | [[+]] über 10 000 K | [[+]] Spica |\n| A, F | [[+]] weiß | [[+]] 6000 bis 10 000 K | [[+]] Sirius |\n| G | [[+]] gelb | [[+]] 5200 bis 6000 K | [[+]] Sonne |\n| K | [[+]] orange | [[+]] 3700 bis 5200 K | [[+]] Arktur |\n| M | [[+]] rot | [[+]] unter 3700 K | [[+]] Antares |\n\nMerkspruch: „Oh, Be A Fine Girl/Guy, Kiss Me.“"
   },
   {
    "typ": "text",
    "titel": "Warum ferne Sterne schwach leuchten",
    "text": "**36 Lichtpunkte gehen durch ein Feld.** Wie viele treffen ein Feld, das doppelt so weit weg ist?\n\n[[Animation lichtflaeche]]\n\n[[Klick]]\n\n| Abstand | 1 | 2 | 3 |\n| Felder | [[+]] 1 | [[+]] 4 | [[+]] 9 |\n| Punkte je Feld | [[+]] 36 | [[+]] 9 | [[+]] 4 |\n\nDoppelter Abstand: ein **Viertel**. Dreifacher Abstand: ein **Neuntel**.\n\n[[Klick]]\n\n**Wie viel Leistung strahlt die Sonne ab?** Bei der Erde treffen auf 1 m² genau 1360 W (**Solarkonstante**). Diese Quadratmeter liegen auf einer riesigen Kugel mit dem Radius R = 1,5 · 10¹¹ m:\n\n~ A = 4 · R² · π [[+]] = 4 · (1,5 · 10¹¹)² · π [[+]] = 2,8 · 10²³ m²\n~ L = A · E [[+]] = 2,8 · 10²³ · 1360 W [[+]] = 3,8 · 10²⁶ W\n\nIn einer Sekunde ist das mehr Energie, als die ganze Menschheit in 500 000 Jahren braucht.\n\n[[Klick]]\n\n> **Leuchtkraft und Beleuchtungsstärke**\n> [[Skizze ph-leuchtkraft]]\n> ~ L = 4 · R² · π · E\n> | Zeichen | Bedeutung | Einheit |\n> | L | Leuchtkraft: gesamte Leistung des Sterns | [L] = 1 W |\n> | E | Beleuch­tungs­stärke: kommt bei uns auf 1 m² an | [E] = 1 W/m² |\n> | R | Abstand vom Stern | [R] = 1 m |\n> **In Worten:** Leuchten zwei Sterne am Himmel gleich hell, dann strahlt der weiter entfernte in Wirklichkeit mehr ab."
   },
   {
    "typ": "text",
    "titel": "Sirius vermessen, ohne vom Sessel aufzustehen",
    "text": "**Sirius ist der hellste Stern am Nachthimmel.** Drei Dinge hat man gemessen:\n\n| Messung | Wert |\n| Maximum im Spektrum λ_max | [[+]] 293 nm |\n| Beleuch­tungs­stärke E bei uns | [[+]] 1,17 · 10⁻⁷ W/m² |\n| Entfernung R (Parallaxe) | [[+]] 8,14 · 10¹⁶ m |\n\n[[Klick]]\n\n**1. Wie heiß ist er?**\n\n~ T = [[2,9 · 10⁻³ | 293 · 10⁻⁹]] [[+]] = 9900 K\n\n[[Klick]]\n\n**2. Wie viel strahlt er ab?**\n\n~ L = 4 · R² · π · E [[+]] = 4 · (8,14 · 10¹⁶)² · π · 1,17 · 10⁻⁷ [[+]] = 9,7 · 10²⁷ W\n\n[[Klick]]\n\n**3. Wie groß ist er?** Ein heißer Körper strahlt umso mehr ab, je größer seine Oberfläche ist, und noch viel stärker, je heißer er ist:\n\n> **Stefan-Boltzmann-Gesetz**\n> ~ L = σ · 4 · r² · π · T⁴\n> σ = 5,67 · 10⁻⁸ W/(m²·K⁴)\n> **In Worten:** Je größer und je heißer der Stern, desto mehr strahlt er ab. Doppelter Radius: 4-mal so viel. Doppelt so heiß: **16-mal** so viel.\n\n~ r² = [[L | 4 · π · σ · T⁴]] [[+]] = [[9,7 · 10²⁷ | 4 · π · 5,67 · 10⁻⁸ · 9900⁴]] [[+]] = 1,42 · 10¹⁸ m²\n~ r = √(1,42 · 10¹⁸) [[+]] = 1,2 · 10⁹ m\n\n[[Klick]]\n\n**Vergleich mit der Sonne:**\n\n| | Sonne | Sirius | Vergleich |\n| Temperatur | 5800 K | [[+]] 9900 K | [[+]] 1,7-mal so heiß |\n| Leuchtkraft | 3,8 · 10²⁶ W | [[+]] 9,7 · 10²⁷ W | [[+]] 25-mal so stark |\n| Radius | 7 · 10⁸ m | [[+]] 1,2 · 10⁹ m | [[+]] 1,7-mal so groß |\n\n**Kann man das überprüfen?** Ja, an der Sonne: Man rechnet genauso und bekommt fast genau den Radius, den man auch direkt messen kann."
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
    "text": "> | Begriff | Das Wichtigste |\n> | Einheiten | 1 AE = 1,5 · 10¹¹ m; 1 Lj = 9,5 · 10¹⁵ m (Strecke!); 1 pc = 3,26 Lj |\n> | Parallaxe | L = 1/α; je kleiner der Winkel, desto weiter der Stern |\n> | Dunkle Linien | Finger­abdruck der Elemente in der Stern­atmosphäre |\n> | Doppler | nach Rot: entfernt sich; nach Blau: kommt näher |\n> | Hubble | v = H · R; der Raum dehnt sich aus; Urknall vor 13,8 Mrd. Jahren |\n> | Wien | λ_max · T = 2,9 · 10⁻³ K·m; rot kühl, blau heiß |\n> | Leuchtkraft | L = 4 · R² · π · E; doppelter Abstand: ein Viertel |\n> | Stefan-Boltzmann | L = σ · 4 · r² · π · T⁴; daraus die Größe des Sterns |\n\n**Rückblick:** Woher kennen wir die Temperatur, die Leuchtkraft und die Größe von Sirius? Und wie prüft man, ob die Methode stimmt?\n\n**Weiter:** Trägt man Leuchtkraft und Temperatur vieler Sterne in ein Diagramm ein, kann man ihr Leben ablesen: [[Lernpfad: Leben und Tod der Sterne: das Hertzsprung-Russell-Diagramm]]."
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
 },
 {
  "id": "v-pu2-sehen",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Warum sehen wir etwas?",
  "beschr": "Lampe, Buch, Auge: Licht muss ins Auge kommen. Mit Guckloch-Schachtel und der Frage, wer in der Nacht gesehen wird. Etwa 135 Minuten.",
  "thema": "Sehen und Licht",
  "lehr": "**Zeit:** 3 Stunden. Kernweg: Schritte 1, 2, 4, 6 und 7.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Der Weg des Lichts | 20 |\n| Schachtel mit Guckloch | 30 |\n| Lichtquellen, Sender und Empfänger | 20 |\n| Sichtbar in der Nacht | 20 |\n| Üben | 40 |\n\n**Material je Gruppe:** Schuhkarton mit zwei Löchern, kleines Spielzeug, Taschenlampe. Dazu Reflektoren, ein heller und ein dunkler Stoff.\n\n**Das glauben viele:** „Das Auge schickt einen Sehstrahl aus.“ „Im Dunkeln gewöhnen sich die Augen, dann sieht man alles.“ „Der Mond leuchtet selbst.“ Darum gehen die Pfeile in allen Zeichnungen **zum** Auge.\n\n**Hintergrund:** Das Sender-Empfänger-Modell und die Sicherheit im Straßenverkehr stehen im Lehrplan. Die Entfernungen 25 m, 40 m und 140 m nennt der ÖAMTC. 40 m ist auch ungefähr der Anhalteweg bei 50 km/h nach der Faustformel.\n\n**Fächer verbinden:** Biologie (Auge), Verkehrserziehung.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Du sitzt in einem Keller ohne Fenster. Das Licht geht aus, es ist völlig dunkel. Vor dir sitzt eine weiße Katze. Was siehst du nach zehn Minuten?**\n\n| | Meine Vermu­tung |\n| A | die Katze, weil sie weiß ist |\n| B | die Umrisse, weil sich die Augen an das Dunkel gewöhnen |\n| C | nur ihre leuchtenden Augen |\n| D | gar nichts |\n\nWie könnte man das ausprobieren?"
   },
   {
    "typ": "text",
    "titel": "Der Weg des Lichts",
    "text": "**Lampe, Buch, Auge. Wann sieht man das Buch?** Tipp auf die Lampe, die Bretter und das Auge. Sag immer **vorher**, was passiert.\n\n[[Animation pusehen]]\n\n[[Klick]]\n\n> Wir sehen etwas nur, wenn **Licht von dort in unser Auge** kommt.\n> Das Auge sendet nichts aus, es **empfängt**."
   },
   {
    "typ": "text",
    "titel": "Leuchtet es selbst?",
    "text": "**Manche Dinge machen ihr Licht selbst, andere werfen nur Licht zurück.**\n\n| | leuchtet selbst? |\n| Sonne | [[+]] ja |\n| Mond | [[+]] nein, er wirft Sonnenlicht zurück |\n| Kerzen­flamme | [[+]] ja |\n| Spiegel | [[+]] nein |\n| Katzen­augen | [[+]] nein, sie werfen Licht besonders gut zurück |\n| Handy­display | [[+]] ja |\n\n[[Klick]]\n\n> Was selbst Licht aussendet, heißt **Lichtquelle**.\n> Alles andere sehen wir, weil es beleuchtet wird."
   },
   {
    "typ": "text",
    "titel": "Forschen: die Schachtel mit dem Guckloch",
    "text": "**Ein Schuhkarton, ein kleines Loch vorne, ein Loch mit Klappe oben.**\n\n| | So geht es | Was sehe ich? |\n| 1 | Legt ein Spielzeug hinein und macht den Deckel zu. | |\n| 2 | Klappe oben zu: Schaut durch das Guckloch. | |\n| 3 | Klappe öffnen und mit der Taschen­lampe hineinleuchten. | |\n\n[[Klick]]\n\nLasst jemanden raten, was in der Schachtel ist. Ab wann geht es?\n\n[[Klick]]\n\n**Bei der Katze im Keller war also D richtig.** Ganz ohne Licht sieht man nichts. In einem „dunklen“ Zimmer ist fast immer noch ein bisschen Licht."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-se-quelle-ein",
     "pu2-se-weg-mc",
     "pu2-se-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Sender, Weg, Empfänger",
    "text": "**Beim Sehen gibt es immer drei Teile.** Fehlt einer, sieht man nichts.\n\n| Sender | Weg | Empfänger |\n| Lampe | Luft | Auge |\n| Ampel | [[+]] Luft | [[+]] Auge des Fahrers |\n| Fern­bedienung | [[+]] Luft | [[+]] Fernseher |\n| Sonne | [[+]] Weltall, Luft | [[+]] Solarzelle |\n\n[[Klick]]\n\nAuch beim Reden ist es so: Mund, Luft, Ohr. Das kommt im Lernpfad „Wie wir hören“."
   },
   {
    "typ": "text",
    "titel": "Siehst du mich?",
    "text": "**In der Nacht ist das Licht der Scheinwerfer der Sender. Dein Gewand muss es zurückwerfen.** Aus welcher Entfernung sieht dich der Fahrer?\n\n[[Animation pureflektor]]\n\n[[Klick]]\n\n| | sichtbar ab |\n| dunkles Gewand | [[+]] 25 m |\n| helles Gewand | [[+]] 40 m |\n| Reflektor | [[+]] 140 m |\n\n[[Klick]]\n\n**Auftrag:** Wie viele Reflektoren sind auf deiner Schultasche, deiner Jacke, deinem Rad? Leuchte im dunklen Zimmer mit der Taschenlampe darauf."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-se-sender-zuord",
     "pu2-se-nacht-mc",
     "pu2-se-mond-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Sehen | Licht kommt ins Auge |\n> | Licht­quelle | leuchtet selbst |\n> | beleuchtet | wirft Licht zurück |\n> | Sender, Weg, Empfänger | Alle drei braucht man zum Sehen. |\n> | Reflektor | 140 m statt 25 m |\n\n**Rückblick:** Zeichne einen Apfel, eine Lampe und ein Auge. Zeichne mit Pfeilen ein, wie das Licht läuft."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-se-st-mc",
     "pu2-se-st-apfel-mc",
     "pu2-se-st-blick-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-sehen-l",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Warum sehen wir etwas?",
  "beschr": "Lampe, Buch, Auge: Licht muss ins Auge kommen. Mit Guckloch-Schachtel und der Frage, wer in der Nacht gesehen wird. Etwa 135 Minuten.",
  "thema": "Sehen und Licht",
  "leicht": "v-pu2-sehen",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Viele denken, das Auge schickt etwas aus. Lassen Sie den Lichtweg immer mit dem Finger von der Lampe über das Buch zum Auge zeigen.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 Stunden. Kernweg: Schritte 1, 2, 4, 6 und 7.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Der Weg des Lichts | 20 |\n| Schachtel mit Guckloch | 30 |\n| Lichtquellen, Sender und Empfänger | 20 |\n| Sichtbar in der Nacht | 20 |\n| Üben | 40 |\n\n**Material je Gruppe:** Schuhkarton mit zwei Löchern, kleines Spielzeug, Taschenlampe. Dazu Reflektoren, ein heller und ein dunkler Stoff.\n\n**Das glauben viele:** „Das Auge schickt einen Sehstrahl aus.“ „Im Dunkeln gewöhnen sich die Augen, dann sieht man alles.“ „Der Mond leuchtet selbst.“ Darum gehen die Pfeile in allen Zeichnungen **zum** Auge.\n\n**Hintergrund:** Das Sender-Empfänger-Modell und die Sicherheit im Straßenverkehr stehen im Lehrplan. Die Entfernungen 25 m, 40 m und 140 m nennt der ÖAMTC. 40 m ist auch ungefähr der Anhalteweg bei 50 km/h nach der Faustformel.\n\n**Fächer verbinden:** Biologie (Auge), Verkehrserziehung.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Es ist ganz dunkel. Kein Licht, kein Fenster. Vor dir sitzt eine weiße Katze. Was siehst du?**\n\n| | Ich glaube |\n| A | die Katze, weil sie weiß ist |\n| B | nach einer Zeit die Umrisse |\n| C | nur ihre Augen |\n| D | gar nichts |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| der Sender | schickt Licht weg, zum Beispiel die Lampe |\n| der Empfänger | bekommt das Licht, zum Beispiel das Auge |\n| beleuchten | Licht auf etwas scheinen lassen |"
   },
   {
    "typ": "text",
    "titel": "Der Weg des Lichts",
    "text": "**Lampe, Buch, Auge. Wann sieht man das Buch?**\n\n| | Tipp darauf |\n| 1 | Schalte die Lampe ein und aus. |\n| 2 | Stell ein Brett in den Weg. |\n| 3 | Mach das Auge zu. |\n\n[[Animation pusehen]]\n\n[[Klick]]\n\n> Wir sehen etwas nur, wenn **Licht von dort in unser Auge** kommt."
   },
   {
    "typ": "text",
    "titel": "Leuchtet es selbst?",
    "text": "**Manche Dinge machen selbst Licht. Andere werfen Licht nur zurück.**\n\n| | Macht es selbst Licht? |\n| Sonne | [[+]] ja |\n| Kerze | [[+]] ja |\n| Handy | [[+]] ja |\n| Mond | [[+]] nein |\n| Spiegel | [[+]] nein |\n\n[[Klick]]\n\n> Was selbst Licht macht, heißt **Lichtquelle**."
   },
   {
    "typ": "text",
    "titel": "Forschen: die Schachtel mit dem Guckloch",
    "text": "**Ihr braucht einen Schuhkarton mit einem kleinen Loch vorne und einer Klappe oben.**\n\n| | So geht es | Was sehe ich? |\n| 1 | Legt ein Spielzeug hinein. Deckel zu! | |\n| 2 | Klappe zu: Schaut durch das Loch. | |\n| 3 | Klappe auf, Taschen­lampe hinein: Schaut noch einmal. | |\n\n[[Klick]]\n\n**Bei der Katze war D richtig.** Ohne Licht sieht man gar nichts."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-se-quelle-ein-l",
     "pu2-se-weg-mc-l",
     "pu2-se-luecke-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Sender, Weg, Empfänger",
    "text": "**Zum Sehen braucht man immer drei Teile.**\n\n| Sender | Weg | Empfänger |\n| Lampe | Luft | Auge |\n| Ampel | Luft | [[+]] Auge |\n| Fern­bedienung | Luft | [[+]] Fernseher |\n\n[[Klick]]\n\nFehlt ein Teil, sieht man nichts."
   },
   {
    "typ": "text",
    "titel": "Siehst du mich?",
    "text": "**In der Nacht: Wer wird zuerst gesehen?** Wähle das Gewand und lass das Auto fahren.\n\n[[Animation pureflektor]]\n\n[[Klick]]\n\n| | Das Auto sieht dich ab |\n| dunkles Gewand | [[+]] 25 m |\n| helles Gewand | [[+]] 40 m |\n| Reflektor | [[+]] 140 m |\n\n[[Klick]]\n\n**Auftrag:** Zähl die Reflektoren auf deiner Schultasche."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-se-sender-zuord-l",
     "pu2-se-nacht-mc-l",
     "pu2-se-mond-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Sehen | Licht kommt ins Auge. |\n> | Licht­quelle | macht selbst Licht |\n> | beleuchtet | wirft Licht zurück |\n> | Reflektor | Man sieht dich schon aus 140 m. |\n\n**Rückblick:** Zeichne eine Lampe, einen Apfel und ein Auge. Zeichne Pfeile: So läuft das Licht."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-se-st-mc-l",
     "pu2-se-st-apfel-mc-l",
     "pu2-se-st-blick-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-lichtweg",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Wie Licht sich ausbreitet",
  "beschr": "Lichtbündel, drei Karten mit Loch und das Tempo des Lichts. Dazu: Was passiert, wenn Licht auf Papier, Spiegel, Glas oder schwarzen Stoff trifft? Etwa 130 Minuten.",
  "thema": "Sehen und Licht",
  "lehr": "**Zeit:** 3 Stunden. Kernweg: Schritte 1, 2, 3 und 5.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Blende und Lichtbündel | 20 |\n| Drei Karten | 25 |\n| Wie schnell ist Licht? | 15 |\n| Licht trifft auf Dinge | 25 |\n| Üben | 40 |\n\n**Material je Gruppe:** drei Karten mit Loch (alle gleich gelocht), Knetmasse, Schnur, Taschenlampe, kleiner Spiegel, weißes und schwarzes Papier.\n\n**Das glauben viele:** „Licht bleibt bei der Lampe.“ „Lichtstrahlen kann man sehen.“ Sehen kann man nur, was Licht ins Auge streut.\n\n**Hintergrund:** Geradlinig gilt, solange das Licht im selben Stoff bleibt. Beim Übergang in Wasser oder Glas knickt es, das kommt im Lernpfad „Linsen, Auge und optische Geräte“.\n\n**Sicherheit:** Nie in die Sonne, in starke Lampen oder in Laser schauen. Laserpointer sind für diesen Versuch nicht nötig.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Im Kino sieht man manchmal einen hellen Streifen vom Projektor zur Leinwand. In sauberer Luft sieht man ihn nicht. Warum?**\n\n| | Meine Vermu­tung |\n| A | Licht ist unsichtbar. Man sieht nur den Staub, den es beleuchtet. |\n| B | In sauberer Luft gibt es kein Licht. |\n| C | Das Licht ist so schnell, dass man es nicht sieht. |\n| D | Der Streifen ist ein Fehler im Projektor. |\n\nHast du so einen Streifen schon einmal gesehen, zum Beispiel im Wald oder im Nebel?"
   },
   {
    "typ": "text",
    "titel": "Ein Loch lässt Licht durch",
    "text": "**Ein kleiner Punkt leuchtet in alle Richtungen. Was lässt die Blende durch?** Verändere das Loch und den Abstand.\n\n[[Animation pubuendel]]\n\n[[Klick]]\n\n> Licht breitet sich **geradlinig** und **in alle Richtungen** aus.\n> Was durch ein Loch kommt, heißt **Lichtbündel**.\n> Ein ganz dünnes Bündel zeichnen wir als Linie: den **Lichtstrahl**."
   },
   {
    "typ": "text",
    "titel": "Forschen: drei Karten mit Loch",
    "text": "**Ist Licht wirklich so gerade wie eine Schnur?** Ihr braucht drei gleich große Karten mit einem Loch in der Mitte, Knetmasse und eine Taschenlampe.\n\n| | So geht es | Kommt Licht durch? |\n| 1 | Stellt die Karten hinter­einander, alle Löcher in einer Linie. | [[+]] ja |\n| 2 | Schiebt die mittlere Karte 2 cm zur Seite. | [[+]] nein |\n| 3 | Zieht eine Schnur durch alle drei Löcher und spannt sie. Nehmt sie heraus und leuchtet wieder. | [[+]] ja |\n\n[[Klick]]\n\n**Und was macht den Lichtweg sichtbar?** Klopft über dem Lichtbündel zwei Tafelschwämme aus.\n\n[[Klick]]\n\nDer Staub wirft das Licht in euer Auge. Bei der Frage am Anfang war also A richtig."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-li-gerade-mc",
     "pu2-li-luecke",
     "pu2-li-loch-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Wie schnell ist Licht?",
    "text": "**Schätz zuerst: Wie lange braucht das Licht bis zum Mond? Und von der Sonne zu uns?**\n\n[[Animation pulichtzeit]]\n\n[[Klick]]\n\n> Licht schafft **300 000 km in einer Sekunde**.\n> Schneller ist nichts.\n\n[[Klick]]\n\nIn einer Sekunde käme das Licht siebeneinhalb Mal um die Erde. Wenn du einen Blitz siehst, ist er also praktisch im selben Moment passiert.\n\n[[Klick]]\n\n**Zum Nachdenken:** Die Sonne, die du siehst, ist 8 Minuten alt. Was heißt das?\n\n[[Klick]]\n\nDas Licht ist vor gut 8 Minuten weggeflogen. Wir sehen sie so, wie sie damals war."
   },
   {
    "typ": "text",
    "titel": "Was passiert, wenn Licht auftrifft?",
    "text": "**Leuchte mit der Taschenlampe im dunklen Raum auf verschiedene Dinge.**\n\n| Licht auf | Was passiert? | Name |\n| weißes Papier | [[+]] geht in alle Rich­tungen zurück | [[+]] Streu­ung |\n| Spiegel | [[+]] geht in **eine** Richtung zurück | [[+]] Refle­xion |\n| Fenster­glas | [[+]] geht großteils durch | [[+]] durch­sichtig |\n| schwarzen Stoff | [[+]] bleibt drinnen und macht ihn warm | [[+]] Ab­sorp­tion |\n\n[[Klick]]\n\n**Probier aus:** Halte ein weißes Blatt neben dein Gesicht und leuchte darauf. Dann nimm ein schwarzes. Was sieht dein Gegenüber?\n\n[[Klick]]\n\nMit dem weißen Blatt wird dein Gesicht heller, weil das Papier Licht dorthin streut."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-li-auftreff-zuord",
     "pu2-li-zeit-tab",
     "pu2-li-blitz-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Ausbreitung | geradlinig, in alle Richtungen |\n> | Licht­bündel | Licht, das durch ein Loch kommt |\n> | Licht­strahl | gedachte dünne Linie |\n> | Tempo | 300 000 km in 1 s |\n> | Streuung | zurück in alle Richtungen |\n> | Reflexion | zurück in eine Richtung |\n\n**Rückblick:** Erklär jemandem, warum man im Nebel die Lichtkegel der Autos sieht."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-li-st-mc",
     "pu2-li-st-karten-mc",
     "pu2-li-st-stern-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-lichtweg-l",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Wie Licht sich ausbreitet",
  "beschr": "Lichtbündel, drei Karten mit Loch und das Tempo des Lichts. Dazu: Was passiert, wenn Licht auf Papier, Spiegel, Glas oder schwarzen Stoff trifft? Etwa 130 Minuten.",
  "thema": "Sehen und Licht",
  "leicht": "v-pu2-lichtweg",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** „Licht ist unsichtbar“ klingt verrückt. Zeigen Sie es mit ausgeklopftem Kreidestaub, das überzeugt mehr als jede Erklärung.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 Stunden. Kernweg: Schritte 1, 2, 3 und 5.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Blende und Lichtbündel | 20 |\n| Drei Karten | 25 |\n| Wie schnell ist Licht? | 15 |\n| Licht trifft auf Dinge | 25 |\n| Üben | 40 |\n\n**Material je Gruppe:** drei Karten mit Loch (alle gleich gelocht), Knetmasse, Schnur, Taschenlampe, kleiner Spiegel, weißes und schwarzes Papier.\n\n**Das glauben viele:** „Licht bleibt bei der Lampe.“ „Lichtstrahlen kann man sehen.“ Sehen kann man nur, was Licht ins Auge streut.\n\n**Hintergrund:** Geradlinig gilt, solange das Licht im selben Stoff bleibt. Beim Übergang in Wasser oder Glas knickt es, das kommt im Lernpfad „Linsen, Auge und optische Geräte“.\n\n**Sicherheit:** Nie in die Sonne, in starke Lampen oder in Laser schauen. Laserpointer sind für diesen Versuch nicht nötig.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Im Nebel sieht man das Licht vom Auto als hellen Streifen. In sauberer Luft nicht. Warum?**\n\n| | Ich glaube |\n| A | Man sieht nur die Tröpfchen, auf die das Licht fällt. |\n| B | In sauberer Luft gibt es kein Licht. |\n| C | Das Licht ist zu schnell. |\n| D | Die Scheinwerfer sind kaputt. |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| geradlinig | gerade wie eine Schnur |\n| die Blende | eine Platte mit einem Loch |\n| das Lichtbündel | das Licht, das durch das Loch kommt |"
   },
   {
    "typ": "text",
    "titel": "Ein Loch lässt Licht durch",
    "text": "**Was lässt die Blende durch?**\n\n| | Probier aus |\n| 1 | Mach das Loch kleiner. |\n| 2 | Schieb die Blende weiter weg. |\n| 3 | Wann ist der helle Fleck klein? |\n\n[[Animation pubuendel]]\n\n[[Klick]]\n\n> Licht geht **geradlinig** und **in alle Richtungen**.\n> Was durch das Loch kommt, heißt **Lichtbündel**."
   },
   {
    "typ": "text",
    "titel": "Forschen: drei Karten mit Loch",
    "text": "**Ist Licht so gerade wie eine Schnur?** Ihr braucht drei Karten mit Loch, Knetmasse und eine Taschenlampe.\n\n| | So geht es | Kommt Licht durch? |\n| 1 | Alle Löcher in einer Linie. | [[+]] ja |\n| 2 | Mittlere Karte zur Seite schieben. | [[+]] nein |\n| 3 | Mit einer Schnur wieder gerade machen. | [[+]] ja |\n\n[[Klick]]\n\nBei der Frage am Anfang war **A** richtig. Die Tröpfchen werfen das Licht in dein Auge."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-li-gerade-mc-l",
     "pu2-li-luecke-l",
     "pu2-li-loch-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Wie schnell ist Licht?",
    "text": "**Wie lange braucht das Licht zum Mond? Und von der Sonne zu uns?** Schätz zuerst.\n\n[[Animation pulichtzeit]]\n\n[[Klick]]\n\n| | Das Licht braucht |\n| vom Mond | [[+]] gut 1 Sekunde |\n| von der Sonne | [[+]] gut 8 Minuten |\n\n[[Klick]]\n\n> Licht schafft **300 000 km in einer Sekunde**. Schneller ist nichts."
   },
   {
    "typ": "text",
    "titel": "Was passiert, wenn Licht auftrifft?",
    "text": "**Leuchte mit der Taschenlampe auf vier Dinge.**\n\n| Licht auf | Was passiert? |\n| weißes Papier | [[+]] geht in alle Richtungen zurück |\n| Spiegel | [[+]] geht in **eine** Richtung zurück |\n| Fensterglas | [[+]] geht durch |\n| schwarzer Stoff | [[+]] bleibt drinnen |\n\n[[Klick]]\n\nHalte ein weißes Blatt neben dein Gesicht und leuchte darauf. Was sehen die anderen?\n\n[[Klick]]\n\nDein Gesicht wird heller."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-li-auftreff-zuord-l",
     "pu2-li-zeit-tab-l",
     "pu2-li-blitz-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Aus­breitung | geradlinig, in alle Richtungen |\n> | Tempo | 300 000 km in 1 s |\n> | Papier | Streuung: zurück in alle Richtungen |\n> | Spiegel | Reflexion: zurück in eine Richtung |\n\n**Rückblick:** Ergänze den Satz: „Im Nebel sieht man das Licht, weil …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-li-st-mc-l",
     "pu2-li-st-karten-mc-l",
     "pu2-li-st-stern-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-schatten",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Schatten",
  "beschr": "Aus der Katze wird ein Monster: Schattenraum, Schattenbild, Kern- und Halbschatten, Finsternisse. Mit dem Spiel „Wer war’s?“. Etwa 150 Minuten.",
  "thema": "Sehen und Licht",
  "lehr": "**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 4 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen, Schattentiere | 15 |\n| Größe des Schattens | 20 |\n| Schattenraum, zwei Lampen | 35 |\n| Spiel „Wer war's?“ | 15 |\n| Schatten im Weltall | 20 |\n| Üben | 40 |\n\n**Material je Gruppe:** zwei Taschenlampen, ein Ball, weißes Papier, verschiedene Gegenstände für das Rätsel.\n\n**Das glauben viele:** „Der Schatten ist etwas, das aus dem Gegenstand herauskommt.“ „Der Schatten ist nur an der Wand.“ Das Absuchen mit dem Blatt hilft gegen beides.\n\n**Hintergrund:** Schattenraum und Schattenbild stehen als Begriffe im Lehrplan. Echte Lampen sind nicht punktförmig, darum ist der Rand des Schattens verwaschen. Die Sonnenfinsternis vom 12. August 2026 war in Österreich nur teilweise zu sehen. Die nächste am 2. August 2027 ist in Nordafrika und Südspanien total, bei uns teilweise.\n\n**Fächer verbinden:** Kunst (Schattentheater), Geografie (Sonnenuhr).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Du machst mit der Hand ein Schattentier an der Wand. Wie wird der Schatten größer?**\n\n| | Meine Vermu­tung |\n| A | mit der Hand näher zur Wand |\n| B | mit der Hand näher zur Lampe |\n| C | mit einer stärkeren Lampe |\n| D | Der Schatten ist immer so groß wie die Hand. |\n\nDunkelt den Raum ab und probiert es mit einer Taschenlampe."
   },
   {
    "typ": "text",
    "titel": "Aus der Katze wird ein Monster",
    "text": "**Die Katze geht auf die Lampe zu. Wie groß wird ihr Schatten?** Schätz bei 50 cm, dann schieb den Regler.\n\n[[Animation puschatten]]\n\n[[Klick]]\n\n| Katze vor der Lampe | Schatten |\n| 100 cm (an der Wand) | [[+]] 20 cm |\n| 50 cm | [[+]] 40 cm |\n\n[[Klick]]\n\n> Ein **Schatten** entsteht, wo ein Gegenstand dem Licht im Weg ist.\n> **Näher zur Lampe** heißt: größerer Schatten."
   },
   {
    "typ": "text",
    "titel": "Schatten ist mehr als ein Bild",
    "text": "**Hinter der Säule ist nicht nur an der Wand ein Schatten.** Schick Mia an der Wand entlang. Wann sieht sie die Lampe nicht?\n\n[[Animation puraum]]\n\n[[Klick]]\n\n> Hinter dem Gegenstand ist ein ganzer **Schattenraum** ohne Licht.\n> An der Wand sieht man nur das **Schattenbild**.\n\n[[Klick]]\n\n**Mit zwei Lampen:**\n\n| Mia sieht | Hier ist |\n| beide Lampen | [[+]] volles Licht |\n| eine Lampe | [[+]] Halb­schatten |\n| keine Lampe | [[+]] Kern­schatten |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Wo ist der Schattenraum?",
    "text": "**Sucht den Schattenraum mit einem Blatt Papier ab.** Ihr braucht eine Lampe, einen Ball und ein weißes Blatt.\n\n| | So geht es | Beobach­tung |\n| 1 | Haltet das Blatt knapp hinter den Ball. | |\n| 2 | Geht mit dem Blatt langsam weiter weg. | |\n| 3 | Schaltet eine zweite Lampe daneben ein. | |\n\n[[Klick]]\n\nWie viele Schatten seht ihr bei zwei Lampen? Wo ist es am dunkelsten?\n\n[[Klick]]\n\nZwei Schatten. Wo sie sich überdecken, ist der Kernschatten."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-sc-gross-mc",
     "pu2-sc-tab",
     "pu2-sc-lampen-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Spiel: Wer war’s?",
    "text": "**Ein Gegenstand, zwei Schatten.** Zeig mit den Fingern 1, 2 oder 3, bevor aufgelöst wird.\n\n[[Animation puwerwars]]\n\n[[Klick]]\n\n**Selbst ein Rätsel bauen:** Halte einen Gegenstand hinter ein beleuchtetes Blatt Papier und dreh ihn. Wer errät ihn zuerst?"
   },
   {
    "typ": "text",
    "titel": "Schatten im Weltall",
    "text": "**Auch Erde und Mond werfen Schatten, hunderttausende Kilometer lang.** Was sieht man von der Erde aus?\n\n[[Animation pufinster]]\n\n[[Klick]]\n\n| | Wer steht in der Mitte? | Wann? |\n| Sonnen­finsternis | [[+]] der Mond | [[+]] am Tag, bei Neumond |\n| Mond­finsternis | [[+]] die Erde | [[+]] in der Nacht, bei Vollmond |\n\n[[Klick]]\n\n**Achtung:** Nie ohne spezielle Finsternisbrille in die Sonne schauen. Eine gewöhnliche Sonnenbrille genügt nicht."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-sc-finster-ein",
     "pu2-sc-uhr-luecke",
     "pu2-sc-wolke-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Schatten­raum | der ganze Raum ohne Licht |\n> | Schatten­bild | was man an der Wand sieht |\n> | größer | näher zur Lampe |\n> | Kern­schatten | von keiner Lampe beleuchtet |\n> | Halb­schatten | nur von einer Lampe beleuchtet |\n\n**Rückblick:** Im Stadion hat jeder Spieler vier Schatten. Warum?\n\n[[Klick]]\n\nWeil von vier Seiten Scheinwerfer leuchten."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-sc-st-mc",
     "pu2-sc-st-baum-mc",
     "pu2-sc-st-mond-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-schatten-l",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Schatten",
  "beschr": "Aus der Katze wird ein Monster: Schattenraum, Schattenbild, Kern- und Halbschatten, Finsternisse. Mit dem Spiel „Wer war’s?“. Etwa 150 Minuten.",
  "thema": "Sehen und Licht",
  "leicht": "v-pu2-schatten",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Das Wort „Schattenraum“ mit einem Blatt Papier erlebbar machen: Wo wird das Blatt dunkel?\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 4 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen, Schattentiere | 15 |\n| Größe des Schattens | 20 |\n| Schattenraum, zwei Lampen | 35 |\n| Spiel „Wer war's?“ | 15 |\n| Schatten im Weltall | 20 |\n| Üben | 40 |\n\n**Material je Gruppe:** zwei Taschenlampen, ein Ball, weißes Papier, verschiedene Gegenstände für das Rätsel.\n\n**Das glauben viele:** „Der Schatten ist etwas, das aus dem Gegenstand herauskommt.“ „Der Schatten ist nur an der Wand.“ Das Absuchen mit dem Blatt hilft gegen beides.\n\n**Hintergrund:** Schattenraum und Schattenbild stehen als Begriffe im Lehrplan. Echte Lampen sind nicht punktförmig, darum ist der Rand des Schattens verwaschen. Die Sonnenfinsternis vom 12. August 2026 war in Österreich nur teilweise zu sehen. Die nächste am 2. August 2027 ist in Nordafrika und Südspanien total, bei uns teilweise.\n\n**Fächer verbinden:** Kunst (Schattentheater), Geografie (Sonnenuhr).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Du machst mit der Hand einen Schatten an der Wand. Wie wird der Schatten größer?**\n\n| | Ich glaube |\n| A | mit der Hand näher zur Wand |\n| B | mit der Hand näher zur Lampe |\n| C | mit einer stärkeren Lampe |\n| D | Der Schatten ist immer gleich groß. |\n\nProbiert es gleich aus!\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| der Schatten | Hier kommt kein Licht hin. |\n| der Kern­schatten | ganz dunkel |\n| der Halb­schatten | nur halb dunkel |"
   },
   {
    "typ": "text",
    "titel": "Aus der Katze wird ein Monster",
    "text": "**Die Katze geht zur Lampe. Was macht ihr Schatten?** Schieb den Regler langsam.\n\n[[Animation puschatten]]\n\n[[Klick]]\n\n| Die Katze ist | Der Schatten ist |\n| bei der Wand | [[+]] klein |\n| nahe bei der Lampe | [[+]] groß |\n\n[[Klick]]\n\n> Ein **Schatten** entsteht, wo etwas dem Licht im Weg ist.\n> **Näher zur Lampe** heißt: größerer Schatten."
   },
   {
    "typ": "text",
    "titel": "Schatten ist mehr als ein Bild",
    "text": "**Mia geht an der Wand entlang. Wann sieht sie die Lampe nicht?**\n\n[[Animation puraum]]\n\n[[Klick]]\n\n> Hinter dem Gegenstand ist ein ganzer **Schattenraum** ohne Licht.\n\n[[Klick]]\n\nMit zwei Lampen:\n\n| Mia sieht | Hier ist |\n| beide Lampen | [[+]] Licht |\n| eine Lampe | [[+]] Halb­schatten |\n| keine Lampe | [[+]] Kern­schatten |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Wo ist der Schattenraum?",
    "text": "**Sucht den Schattenraum mit einem Blatt Papier ab.** Ihr braucht eine Lampe, einen Ball und ein weißes Blatt.\n\n| | So geht es | Beobach­tung |\n| 1 | Haltet das Blatt knapp hinter den Ball. | |\n| 2 | Geht mit dem Blatt langsam weiter weg. | |\n| 3 | Schaltet eine zweite Lampe daneben ein. | |\n\n[[Klick]]\n\nWie viele Schatten seht ihr bei zwei Lampen? Wo ist es am dunkelsten?\n\n[[Klick]]\n\nZwei Schatten. Wo sie sich überdecken, ist der Kernschatten."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-sc-gross-mc-l",
     "pu2-sc-tab-l",
     "pu2-sc-lampen-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Spiel: Wer war’s?",
    "text": "**Ein Ding, zwei Schatten.** Zeig mit den Fingern 1, 2 oder 3.\n\n[[Animation puwerwars]]\n\n[[Klick]]\n\n**Macht selbst ein Rätsel:** Haltet ein Ding hinter ein beleuchtetes Blatt. Wer errät es?"
   },
   {
    "typ": "text",
    "titel": "Schatten im Weltall",
    "text": "**Auch Erde und Mond haben Schatten.** Schau dir beide Finsternisse an.\n\n[[Animation pufinster]]\n\n[[Klick]]\n\n| | In der Mitte steht |\n| Sonnen­finsternis | [[+]] der Mond |\n| Mond­finsternis | [[+]] die Erde |\n\n[[Klick]]\n\n**Achtung:** Schau nie ohne spezielle Brille in die Sonne!"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-sc-finster-ein-l",
     "pu2-sc-uhr-luecke-l",
     "pu2-sc-wolke-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Schatten | Hier kommt kein Licht hin. |\n> | größer | näher zur Lampe |\n> | Kern­schatten | von keiner Lampe beleuchtet |\n> | Halb­schatten | nur von einer Lampe beleuchtet |\n\n**Rückblick:** B war richtig. Ergänze: „Der Schatten wird größer, wenn …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-sc-st-mc-l",
     "pu2-sc-st-baum-mc-l",
     "pu2-sc-st-mond-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-tagnacht",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Tag, Nacht und Jahreszeiten",
  "beschr": "Die Erde dreht sich und wandert mit schiefer Achse um die Sonne. Mit Globus und Lampe, und mit der Frage, warum es im Winter kalt ist. Etwa 130 Minuten.",
  "thema": "Tag, Nacht und Mondphasen",
  "lehr": "**Zeit:** 3 Stunden. Kernweg: Schritte 1, 2, 3, 5 und 6.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Tag und Nacht | 15 |\n| Globus und Lampe | 30 |\n| Jahr und Jahres­zeiten | 20 |\n| Steil oder flach | 20 |\n| Üben | 40 |\n\n**Material je Gruppe:** Globus oder Ball, Klebepunkt, helle Lampe, Taschenlampe, kariertes Papier.\n\n**Das glauben viele:** „Im Sommer sind wir näher bei der Sonne.“ Gegenbeweis: Im Jänner ist der Abstand mit rund 147 Millionen km am kleinsten, im Juli mit rund 152 Millionen km am größten. Auf der Südhalbkugel ist gleichzeitig Sommer.\n\n**Hintergrund:** Achsneigung 23,4°. Höhe der Sonne in Linz (48,3° Nord) zu Mittag: 65° im Juni, 42° im März und September, 18° im Dezember. Die Animation von oben zeigt die Ellipse nur wegen der schrägen Ansicht, die Bahn ist fast ein Kreis.\n\n**Fächer verbinden:** Geografie (Zeitzonen, Klimazonen).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Warum ist es im Sommer warm und im Winter kalt?**\n\n| | Meine Vermu­tung |\n| A | Im Sommer ist die Erde näher bei der Sonne. |\n| B | Im Sommer brennt die Sonne stärker. |\n| C | Im Sommer steht die Sonne höher, und die Tage sind länger. |\n| D | Im Winter verdecken die Wolken die Sonne. |\n\nDenk auch daran: Wenn bei uns Winter ist, ist in Australien Sommer."
   },
   {
    "typ": "text",
    "titel": "Tag und Nacht",
    "text": "**Geht wirklich die Sonne auf?** Dreh die Erde und schau rechts, was man in Linz sieht.\n\n[[Animation putag]]\n\n[[Klick]]\n\n> Die **Erde dreht sich** in 24 Stunden einmal um sich selbst.\n> Auf der Seite zur Sonne ist **Tag**, auf der anderen **Nacht**.\n\n[[Klick]]\n\nWir sagen „Die Sonne geht auf“. In Wirklichkeit drehen wir uns ins Licht hinein."
   },
   {
    "typ": "text",
    "titel": "Forschen: eure eigene Erde",
    "text": "**Der Globus ist die Erde, die Lampe ist die Sonne.** Ohne Globus geht es auch mit einem Ball und einem Klebepunkt für Linz.\n\n| | So geht es | Beobach­tung |\n| 1 | Dreht den Globus von Westen nach Osten. Wann ist in Linz Mittag? | |\n| 2 | Wo ist gerade Nacht, wenn in Linz Mittag ist? | |\n| 3 | Kippt die Achse zur Lampe. Wie lang ist Linz jetzt im Licht? | |\n| 4 | Kippt die Achse von der Lampe weg. | |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-tn-dreh-mc",
     "pu2-tn-zeit-tab",
     "pu2-tn-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Ein Jahr um die Sonne",
    "text": "**Die Erdachse ist schief.** Lass die Erde ein Jahr lang um die Sonne wandern. Was ändert sich in Linz?\n\n[[Animation pujahr]]\n\n[[Klick]]\n\n| | Juni | Dezember |\n| Sonne zu Mittag | [[+]] 65° hoch | [[+]] 18° hoch |\n| so lange hell | [[+]] 16 h | [[+]] 8 h |\n\n[[Klick]]\n\n> Die Erde braucht **ein Jahr** für einen Weg um die Sonne.\n> Weil ihre **Achse schief** ist, bekommt einmal die Nordhälfte und einmal die Südhälfte mehr Licht."
   },
   {
    "typ": "text",
    "titel": "Steil oder flach?",
    "text": "**Dieselbe Sonne, dasselbe Licht. Warum wärmt es im Dezember so wenig?**\n\n[[Animation pusommer]]\n\n[[Klick]]\n\n**Zum Nachmachen:** Leuchte mit der Taschenlampe einmal gerade, einmal schräg auf ein kariertes Blatt. Zähl die beleuchteten Kästchen.\n\n[[Klick]]\n\n> **Sommer:** Sonne hoch, lange Tage, viel Licht auf jeden Quadratmeter.\n> **Winter:** Sonne tief, kurze Tage, wenig Licht auf jeden Quadratmeter.\n\n[[Klick]]\n\n**Am Anfang war C richtig.** Und A? Anfang Jänner ist die Erde der Sonne sogar am **nächsten**."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-tn-jahr-ein",
     "pu2-tn-austral-mc",
     "pu2-tn-schatten-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Tag und Nacht | Die Erde dreht sich in 24 h um sich selbst. |\n> | Jahr | Die Erde wandert einmal um die Sonne. |\n> | Jahres­zeiten | Die Achse ist schief. |\n> | Sommer | Sonne hoch, Tage lang |\n> | Winter | Sonne tief, Tage kurz |\n\n**Rückblick:** Spielt es nach: Eine Person ist die Sonne, eine ist die Erde und dreht sich, während sie langsam um die Sonne geht."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-tn-st-mc",
     "pu2-tn-st-jahr-mc",
     "pu2-tn-st-pol-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-tagnacht-l",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Tag, Nacht und Jahreszeiten",
  "beschr": "Die Erde dreht sich und wandert mit schiefer Achse um die Sonne. Mit Globus und Lampe, und mit der Frage, warum es im Winter kalt ist. Etwa 130 Minuten.",
  "thema": "Tag, Nacht und Mondphasen",
  "leicht": "v-pu2-tagnacht",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** „Näher bei der Sonne“ ist die häufigste Vorstellung. Anfang Jänner ist die Erde der Sonne am nächsten, und trotzdem ist bei uns Winter.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 Stunden. Kernweg: Schritte 1, 2, 3, 5 und 6.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Tag und Nacht | 15 |\n| Globus und Lampe | 30 |\n| Jahr und Jahres­zeiten | 20 |\n| Steil oder flach | 20 |\n| Üben | 40 |\n\n**Material je Gruppe:** Globus oder Ball, Klebepunkt, helle Lampe, Taschenlampe, kariertes Papier.\n\n**Das glauben viele:** „Im Sommer sind wir näher bei der Sonne.“ Gegenbeweis: Im Jänner ist der Abstand mit rund 147 Millionen km am kleinsten, im Juli mit rund 152 Millionen km am größten. Auf der Südhalbkugel ist gleichzeitig Sommer.\n\n**Hintergrund:** Achsneigung 23,4°. Höhe der Sonne in Linz (48,3° Nord) zu Mittag: 65° im Juni, 42° im März und September, 18° im Dezember. Die Animation von oben zeigt die Ellipse nur wegen der schrägen Ansicht, die Bahn ist fast ein Kreis.\n\n**Fächer verbinden:** Geografie (Zeitzonen, Klimazonen).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Warum ist es im Sommer warm und im Winter kalt?**\n\n| | Ich glaube |\n| A | Im Sommer ist die Erde näher bei der Sonne. |\n| B | Im Sommer brennt die Sonne stärker. |\n| C | Im Sommer steht die Sonne höher, und die Tage sind länger. |\n| D | Im Winter sind immer Wolken da. |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| sich drehen | im Kreis bewegen wie ein Kreisel |\n| die Erdachse | eine gedachte Stange durch die Erde |\n| schief | nicht gerade |"
   },
   {
    "typ": "text",
    "titel": "Tag und Nacht",
    "text": "**Geht wirklich die Sonne auf?** Dreh die Erde langsam. Wo ist Linz?\n\n[[Animation putag]]\n\n[[Klick]]\n\n| Linz ist | In Linz ist |\n| auf der Seite zur Sonne | [[+]] Tag |\n| auf der anderen Seite | [[+]] Nacht |\n\n[[Klick]]\n\n> Die **Erde dreht sich** in 24 Stunden einmal um sich selbst."
   },
   {
    "typ": "text",
    "titel": "Forschen: eure eigene Erde",
    "text": "**Der Globus ist die Erde, die Lampe ist die Sonne.** Klebt einen Punkt auf Linz.\n\n| | So geht es |\n| 1 | Dreht den Globus langsam. |\n| 2 | Wann ist in Linz Tag? Wann ist Nacht? |\n| 3 | Kippt die Achse zur Lampe: In Linz ist jetzt länger Tag. |\n\n[[Klick]]\n\nSagt laut mit: „Jetzt ist in Linz Tag. Jetzt ist in Linz Nacht.“"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-tn-dreh-mc-l",
     "pu2-tn-zeit-tab-l",
     "pu2-tn-luecke-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Ein Jahr um die Sonne",
    "text": "**Die Erde wandert in einem Jahr um die Sonne. Ihre Achse ist schief.**\n\n[[Animation pujahr]]\n\n[[Klick]]\n\n| In Linz | Juni | Dezember |\n| Die Sonne steht | [[+]] hoch | [[+]] tief |\n| Es ist hell | [[+]] 16 Stunden | [[+]] 8 Stunden |\n\n[[Klick]]\n\n> Die Erde braucht **ein Jahr** für einen Weg um die Sonne.\n> Weil ihre **Achse schief** ist, gibt es Sommer und Winter."
   },
   {
    "typ": "text",
    "titel": "Steil oder flach?",
    "text": "**Warum wärmt die Sonne im Dezember so wenig?** Vergleiche die hellen Flecken.\n\n[[Animation pusommer]]\n\n[[Klick]]\n\n| | Sommer | Winter |\n| Licht kommt | [[+]] steil | [[+]] flach |\n| Der Fleck ist | [[+]] klein und warm | [[+]] groß und kühl |\n\n[[Klick]]\n\n> **Sommer:** Sonne hoch, lange Tage.\n> **Winter:** Sonne tief, kurze Tage.\n\nAm Anfang war **C** richtig."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-tn-jahr-ein-l",
     "pu2-tn-austral-mc-l",
     "pu2-tn-schatten-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Tag und Nacht | Die Erde dreht sich um sich selbst: 24 h. |\n> | ein Jahr | Die Erde wandert um die Sonne. |\n> | Sommer | Sonne hoch, Tage lang |\n> | Winter | Sonne tief, Tage kurz |\n\n**Rückblick:** Spielt es nach. Eine Person ist die Sonne. Eine ist die Erde, dreht sich und geht um die Sonne."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-tn-st-mc-l",
     "pu2-tn-st-jahr-mc-l",
     "pu2-tn-st-pol-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-mond",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Mondphasen",
  "beschr": "Warum sieht der Mond jeden Tag anders aus? Mit Kugel und Lampe nachspielen und im Mondquiz bestehen. Etwa 130 Minuten.",
  "thema": "Tag, Nacht und Mondphasen",
  "lehr": "**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 5 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Mond von oben und von Linz | 20 |\n| Kopf als Erde | 30 |\n| Phasen benennen, Quiz | 25 |\n| Wie weit, wie groß? | 10 |\n| Üben | 40 |\n\n**Material:** eine helle Lampe ohne Schirm in der Mitte des abgedunkelten Raums, je Person eine Styroporkugel (5 bis 8 cm) auf einem Stift. Basketball, Tennisball, Maßband.\n\n**Das glauben viele:** „Der Schatten der Erde macht die Mondphasen.“ Das ist die hartnäckigste falsche Vorstellung. Der Versuch mit der Kugel widerlegt sie, weil man den Schatten des eigenen Kopfes nur bei Vollmond sieht.\n\n**Hintergrund:** Der Mond braucht 27,3 Tage für einen Umlauf und 29,5 Tage von Neumond zu Neumond, weil die Erde inzwischen weiterwandert. Nicht jeder Vollmond ist eine Finsternis, weil die Mondbahn um 5° geneigt ist. Rechts und links gelten für die Nordhalbkugel, am Äquator liegt die Sichel wie ein Boot.\n\n**Fächer verbinden:** Religion (Ostern, Ramadan und der Mondkalender), Geografie (Gezeiten).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Heute ist Halbmond. Warum ist die andere Hälfte des Mondes dunkel?**\n\n| | Meine Vermu­tung |\n| A | Der Schatten der Erde fällt auf den Mond. |\n| B | Dort bekommt der Mond gerade kein Sonnenlicht. |\n| C | Wolken sind davor. |\n| D | Die Hälfte des Mondes fehlt. |\n\nHast du heute schon den Mond gesehen? Wie sieht er gerade aus?"
   },
   {
    "typ": "text",
    "titel": "Der Mond wandert um die Erde",
    "text": "**Links schaust du aus dem Weltall, rechts von Linz aus.** Lass den Mond einen Monat lang wandern.\n\n[[Animation pumond]]\n\n[[Klick]]\n\n> Die Sonne beleuchtet **immer eine Hälfte** des Mondes.\n> Von der Erde aus sehen wir davon einmal mehr, einmal weniger. Das sind die **Mondphasen**."
   },
   {
    "typ": "text",
    "titel": "Forschen: Dein Kopf ist die Erde",
    "text": "**Dunkelt das Zimmer ab. Eine Lampe ist die Sonne, eine Styroporkugel auf einem Stift ist der Mond.**\n\n| | So geht es | Was siehst du auf der Kugel? |\n| 1 | Halte die Kugel zur Lampe. | [[+]] dunkel: Neumond |\n| 2 | Dreh dich eine Viertel­drehung nach links. | [[+]] rechts hell: Halbmond |\n| 3 | Dreh dich, bis die Lampe hinter dir ist. Halte die Kugel über den Kopf. | [[+]] ganz hell: Vollmond |\n| 4 | Noch eine Viertel­drehung nach links. | [[+]] links hell: Halbmond |\n\n[[Klick]]\n\nWas passiert bei Schritt 3, wenn du die Kugel **nicht** hoch hältst?\n\n[[Klick]]\n\nDein Kopf wirft einen Schatten auf die Kugel: eine Mondfinsternis."
   },
   {
    "typ": "text",
    "titel": "Neumond, Vollmond und zurück",
    "text": "**Ein ganzer Durchgang dauert 29 bis 30 Tage, also ungefähr einen Monat.**\n\n| Tag | Phase | hell ist |\n| 0 | Neumond | [[+]] nichts |\n| 7 | zunehmender Halbmond | [[+]] die rechte Hälfte |\n| 15 | Vollmond | [[+]] alles |\n| 22 | abnehmender Halbmond | [[+]] die linke Hälfte |\n\n[[Klick]]\n\n> **Rechts hell:** Der Mond **nimmt zu**.\n> **Links hell:** Der Mond **nimmt ab**."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-mo-phase-zuord",
     "pu2-mo-tage-tab",
     "pu2-mo-halb-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Mondquiz",
    "text": "**Fünf Monde, fünf Fragen.** Alle heben zuerst die Hand, dann wird aufgelöst.\n\n[[Animation puphase]]\n\n[[Klick]]\n\n**Auftrag für einen Monat:** Zeichne jeden zweiten Abend den Mond in eine kleine Tabelle. Schreib Datum und Uhrzeit dazu. Manchmal musst du ihn am Vormittag suchen."
   },
   {
    "typ": "text",
    "titel": "Wie weit, wie groß?",
    "text": "**Ist die Erde ein Basketball, dann ist der Mond ein Tennisball.** Wie weit muss man den Tennisball weghalten?\n\n| | Meine Vermu­tung |\n| A | 50 cm |\n| B | 2 m |\n| C | 7 m |\n\n[[Klick]]\n\nC ist richtig: 7 m, das ist fast quer durch die Klasse. Stellt es nach!\n\n[[Klick]]\n\nIn Wirklichkeit ist der Mond 384 000 km entfernt. Ein Raumschiff braucht dafür etwa drei Tage."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-mo-finster-mc",
     "pu2-mo-luecke",
     "pu2-mo-erde-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Mond | leuchtet nicht selbst, immer zur Hälfte beleuchtet |\n> | Phasen | Wir sehen verschieden viel von der hellen Hälfte. |\n> | ein Durchgang | 29 bis 30 Tage |\n> | zunehmend | rechts hell |\n> | abnehmend | links hell |\n\n**Rückblick:** B war richtig. Erklär mit Lampe und Kugel, warum A nicht stimmt."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-mo-st-mc",
     "pu2-mo-st-form-mc",
     "pu2-mo-st-vollmond-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-mond-l",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Mondphasen",
  "beschr": "Warum sieht der Mond jeden Tag anders aus? Mit Kugel und Lampe nachspielen und im Mondquiz bestehen. Etwa 130 Minuten.",
  "thema": "Tag, Nacht und Mondphasen",
  "leicht": "v-pu2-mond",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Mondphase und Mondfinsternis werden oft verwechselt. Beim Nachspielen mit der Kugel beides zeigen: Kugel hoch (Vollmond), Kugel im Kopfschatten (Finsternis).\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 5 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Mond von oben und von Linz | 20 |\n| Kopf als Erde | 30 |\n| Phasen benennen, Quiz | 25 |\n| Wie weit, wie groß? | 10 |\n| Üben | 40 |\n\n**Material:** eine helle Lampe ohne Schirm in der Mitte des abgedunkelten Raums, je Person eine Styroporkugel (5 bis 8 cm) auf einem Stift. Basketball, Tennisball, Maßband.\n\n**Das glauben viele:** „Der Schatten der Erde macht die Mondphasen.“ Das ist die hartnäckigste falsche Vorstellung. Der Versuch mit der Kugel widerlegt sie, weil man den Schatten des eigenen Kopfes nur bei Vollmond sieht.\n\n**Hintergrund:** Der Mond braucht 27,3 Tage für einen Umlauf und 29,5 Tage von Neumond zu Neumond, weil die Erde inzwischen weiterwandert. Nicht jeder Vollmond ist eine Finsternis, weil die Mondbahn um 5° geneigt ist. Rechts und links gelten für die Nordhalbkugel, am Äquator liegt die Sichel wie ein Boot.\n\n**Fächer verbinden:** Religion (Ostern, Ramadan und der Mondkalender), Geografie (Gezeiten).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Heute sehen wir einen halben Mond. Warum ist die andere Hälfte dunkel?**\n\n| | Ich glaube |\n| A | Die Erde wirft einen Schatten darauf. |\n| B | Dort scheint gerade keine Sonne hin. |\n| C | Eine Wolke ist davor. |\n| D | Die Hälfte vom Mond fehlt. |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| der Vollmond | Man sieht den ganzen Mond. |\n| der Neumond | Man sieht den Mond nicht. |\n| zunehmen | mehr werden |\n| abnehmen | weniger werden |"
   },
   {
    "typ": "text",
    "titel": "Der Mond wandert um die Erde",
    "text": "**Der Mond wandert um die Erde.** Links: Blick aus dem Weltall. Rechts: So sieht man ihn in Linz.\n\n[[Animation pumond]]\n\n[[Klick]]\n\n> Die Sonne beleuchtet **immer eine Hälfte** vom Mond.\n> Wir sehen davon einmal mehr, einmal weniger. Das sind die **Mondphasen**."
   },
   {
    "typ": "text",
    "titel": "Forschen: Dein Kopf ist die Erde",
    "text": "**Eine Lampe ist die Sonne. Eine Kugel ist der Mond. Dein Kopf ist die Erde.**\n\n| | So geht es | Die Kugel ist |\n| 1 | Halte die Kugel zur Lampe. | [[+]] dunkel: Neumond |\n| 2 | Dreh dich ein Viertel nach links. | [[+]] halb hell: Halbmond |\n| 3 | Dreh dich, bis die Lampe hinter dir ist. Kugel hoch! | [[+]] ganz hell: Vollmond |"
   },
   {
    "typ": "text",
    "titel": "Neumond, Vollmond und zurück",
    "text": "**Von Neumond zu Neumond vergeht ungefähr ein Monat.**\n\n| Tag | So heißt er | hell ist |\n| 0 | Neumond | [[+]] nichts |\n| 7 | Halbmond | [[+]] rechts |\n| 15 | Vollmond | [[+]] alles |\n| 22 | Halbmond | [[+]] links |\n\n[[Klick]]\n\n> **Rechts hell:** Der Mond **nimmt zu**.\n> **Links hell:** Der Mond **nimmt ab**."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-mo-phase-zuord-l",
     "pu2-mo-tage-tab-l",
     "pu2-mo-halb-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Mondquiz",
    "text": "**Fünf Monde, fünf Fragen.** Hebt zuerst die Hand.\n\n[[Animation puphase]]\n\n[[Klick]]\n\n**Auftrag:** Zeichne eine Woche lang jeden Abend den Mond. Schreib das Datum dazu."
   },
   {
    "typ": "text",
    "titel": "Wie weit, wie groß?",
    "text": "**Die Erde ist ein Basketball. Dann ist der Mond ein Tennisball.** Wie weit ist er weg?\n\n| | Ich glaube |\n| A | 50 cm |\n| B | 2 m |\n| C | 7 m |\n\n[[Klick]]\n\nC ist richtig. Stellt es in der Klasse nach!\n\n[[Klick]]\n\nIn echt ist der Mond **384 000 km** weit weg."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-mo-finster-mc-l",
     "pu2-mo-luecke-l",
     "pu2-mo-erde-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Mond | leuchtet nicht selbst |\n> | immer | Eine Hälfte ist beleuchtet. |\n> | Voll­mond | Wir sehen alles. |\n> | Neu­mond | Wir sehen nichts. |\n> | ein Durch­gang | etwa ein Monat |\n\n**Rückblick:** B war richtig. Zeig es mit Lampe und Kugel."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-mo-st-mc-l",
     "pu2-mo-st-form-mc-l",
     "pu2-mo-st-vollmond-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-hoeren",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Wie wir hören",
  "beschr": "Vom tanzenden Reis bis ins Gehirn: Schall ist eine Schwingung. Mit Hörtest und dem Weg durch das Ohr. Etwa 150 Minuten.",
  "thema": "Schall und Hören",
  "lehr": "**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1, 2, 3, 5 und 6.\n\n| Ablauf | Minuten |\n| Abstimmen, Hand an den Hals | 10 |\n| Schall ist Zittern | 15 |\n| Tanzender Reis | 25 |\n| Weg durch das Ohr | 15 |\n| Hörtest | 15 |\n| Schall braucht Zeit | 10 |\n| Üben | 40 |\n\n**Material je Gruppe:** Schüssel, Frischhaltefolie, Reiskörner, Topf und Kochlöffel. Dazu Stimmgabel mit Wasserglas, wenn vorhanden.\n\n**Hörtest:** Die Animation spielt leise Töne von 1,5 Sekunden. Viele Klassenlautsprecher schaffen die ganz tiefen und die ganz hohen Töne nicht, das sagt dann nichts über die Ohren. Kinder, die schlecht hören, nicht bloßstellen: Alle schließen die Augen.\n\n**Das glauben viele:** „Beim Reden strömt Luft bis zum anderen.“ „Lauter ist höher.“ Beides zeigt die Animation mit den zwei Reglern.\n\n**Hintergrund:** In der Animation ist Bewegung und Abstand der Teilchen stark übertrieben. Gezeichnet ist nur die geordnete Bewegung durch den Schall, nicht die ungeordnete Wärmebewegung.\n\n**Fächer verbinden:** Musik (Kammerton 440 Hz), Biologie (Ohr).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Deine Freundin ruft dich über den Schulhof. Was kommt dabei von ihrem Mund bis zu deinem Ohr?**\n\n| | Meine Vermu­tung |\n| A | Luft, sie strömt wie Wind von ihr zu dir. |\n| B | Eine Schwingung, die Luft­teilchen selbst bleiben fast am Platz. |\n| C | Kleine Schallteilchen, die durch die Luft fliegen. |\n| D | Nichts, das Ohr holt sich den Ton. |\n\nLeg die Hand an deinen Hals und summ einen Ton. Was spürst du?"
   },
   {
    "typ": "text",
    "titel": "Schall ist Zittern",
    "text": "**Verfolge das rote Teilchen.** Wandert es bis zum Ohr?\n\n[[Animation puschall]]\n\n[[Klick]]\n\n> **Schall** ist eine Schwingung, die sich ausbreitet.\n> Die Teilchen schwingen nur **hin und her**. Die Schwingung wandert weiter.\n\n[[Klick]]\n\n| | so schwingen die Teilchen |\n| laut | [[+]] weit |\n| leise | [[+]] nur ein bisschen |\n| hoher Ton | [[+]] oft in einer Sekunde |\n| tiefer Ton | [[+]] selten in einer Sekunde |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Tanzender Reis",
    "text": "**Kann man Schall sehen?** Spannt Frischhaltefolie fest über eine Schüssel und streut ein paar Reiskörner darauf.\n\n| | So geht es | Was macht der Reis? |\n| 1 | Schlagt knapp daneben auf einen Topfdeckel. | |\n| 2 | Singt laut und tief in die Nähe der Folie (nicht blasen). | |\n| 3 | Geht weiter weg und versucht es noch einmal. | |\n\n[[Klick]]\n\nDie Folie macht dasselbe wie das **Trommelfell** in deinem Ohr: Sie schwingt mit."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-ho-schwing-mc",
     "pu2-ho-luecke",
     "pu2-ho-laut-ein"
    ]
   },
   {
    "typ": "text",
    "titel": "Der Weg durch das Ohr",
    "text": "**Sechs Stationen bis zum Gehirn.** Tipp sie der Reihe nach an.\n\n[[Animation puohr]]\n\n[[Klick]]\n\n> **Sender** (Mund), **Weg** (Luft), **Empfänger** (Ohr): wie beim Sehen.\n> Hören tust du erst im **Gehirn**."
   },
   {
    "typ": "text",
    "titel": "Wie hoch hörst du?",
    "text": "**Stellt den Ton zuerst leise.** Die Lehrkraft spielt immer höhere Töne. Hand herunter, sobald du nichts mehr hörst.\n\n[[Animation puton]]\n\n[[Klick]]\n\n> Wie oft etwas in einer Sekunde schwingt, heißt **Frequenz**. Man misst sie in **Hertz** (Hz).\n> Menschen hören von etwa 20 Hz bis 20 000 Hz.\n\n[[Klick]]\n\nMit dem Alter hört man hohe Töne immer schlechter. Wer hat am längsten aufgezeigt?"
   },
   {
    "typ": "text",
    "titel": "Schall braucht Zeit",
    "text": "**Schall ist schnell, aber viel langsamer als Licht.** In einer Sekunde schafft er etwa 340 m.\n\n| Zeit zwischen Blitz und Donner | so weit weg |\n| 3 s | [[+]] 1 km |\n| 6 s | [[+]] 2 km |\n| 15 s | [[+]] 5 km |\n\n[[Klick]]\n\n**Und im Weltall?**\n\n[[Klick]]\n\nDort gibt es keine Luft, also nichts, was schwingen kann. Im Weltall ist es völlig still, auch wenn es in Filmen kracht."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-ho-weg-mc",
     "pu2-ho-donner-tab",
     "pu2-ho-all-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Schall | Schwingung, die sich ausbreitet |\n> | Frequenz | Schwin­gungen in einer Sekunde, in Hz |\n> | laut | Die Teilchen schwingen weit. |\n> | hoch | Sie schwingen oft. |\n> | Tempo | 340 m in 1 s, 1 km in 3 s |\n> | ohne Luft | kein Schall |\n\n**Rückblick:** B war richtig. Spielt es nach: Stellt euch in einer Reihe auf, Hände auf die Schultern der Person vor euch, und gebt einen leichten Schubs weiter."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-ho-st-mc",
     "pu2-ho-st-ton-mc",
     "pu2-ho-st-eisen-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-hoeren-l",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Wie wir hören",
  "beschr": "Vom tanzenden Reis bis ins Gehirn: Schall ist eine Schwingung. Mit Hörtest und dem Weg durch das Ohr. Etwa 150 Minuten.",
  "thema": "Schall und Hören",
  "leicht": "v-pu2-hoeren",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** „Luft strömt zum Ohr“ ist eine hartnäckige Vorstellung. Die Schubs-Reihe im Rückblick hilft mehr als jeder Text, am besten schon nach Schritt 2 machen.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1, 2, 3, 5 und 6.\n\n| Ablauf | Minuten |\n| Abstimmen, Hand an den Hals | 10 |\n| Schall ist Zittern | 15 |\n| Tanzender Reis | 25 |\n| Weg durch das Ohr | 15 |\n| Hörtest | 15 |\n| Schall braucht Zeit | 10 |\n| Üben | 40 |\n\n**Material je Gruppe:** Schüssel, Frischhaltefolie, Reiskörner, Topf und Kochlöffel. Dazu Stimmgabel mit Wasserglas, wenn vorhanden.\n\n**Hörtest:** Die Animation spielt leise Töne von 1,5 Sekunden. Viele Klassenlautsprecher schaffen die ganz tiefen und die ganz hohen Töne nicht, das sagt dann nichts über die Ohren. Kinder, die schlecht hören, nicht bloßstellen: Alle schließen die Augen.\n\n**Das glauben viele:** „Beim Reden strömt Luft bis zum anderen.“ „Lauter ist höher.“ Beides zeigt die Animation mit den zwei Reglern.\n\n**Hintergrund:** In der Animation ist Bewegung und Abstand der Teilchen stark übertrieben. Gezeichnet ist nur die geordnete Bewegung durch den Schall, nicht die ungeordnete Wärmebewegung.\n\n**Fächer verbinden:** Musik (Kammerton 440 Hz), Biologie (Ohr).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Jemand ruft dich. Was kommt vom Mund bis zu deinem Ohr?**\n\n| | Ich glaube |\n| A | Luft, wie ein Wind |\n| B | ein Zittern der Luft |\n| C | kleine Schallteilchen |\n| D | nichts |\n\nLeg die Hand auf deinen Hals und summ. Was spürst du?\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| schwingen | schnell hin und her zittern |\n| der Schall | das Zittern, das wir hören |\n| die Frequenz | wie oft etwas in einer Sekunde zittert |"
   },
   {
    "typ": "text",
    "titel": "Schall ist Zittern",
    "text": "**Schau nur auf das rote Teilchen.** Kommt es beim Ohr an?\n\n[[Animation puschall]]\n\n[[Klick]]\n\n> **Schall** ist ein Zittern (eine **Schwingung**), das weiterwandert.\n> Die Teilchen selbst bleiben fast am Platz.\n\n[[Klick]]\n\n| | Die Teilchen zittern |\n| laut | [[+]] weit |\n| leise | [[+]] nur wenig |\n| hoher Ton | [[+]] sehr schnell |\n| tiefer Ton | [[+]] langsam |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Tanzender Reis",
    "text": "**Kann man Schall sehen?** Spannt Frischhaltefolie fest über eine Schüssel und streut ein paar Reiskörner darauf.\n\n| | So geht es | Was macht der Reis? |\n| 1 | Schlagt knapp daneben auf einen Topfdeckel. | |\n| 2 | Singt laut und tief in die Nähe der Folie (nicht blasen). | |\n| 3 | Geht weiter weg und versucht es noch einmal. | |\n\n[[Klick]]\n\nDie Folie macht dasselbe wie das **Trommelfell** in deinem Ohr: Sie schwingt mit."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-ho-schwing-mc-l",
     "pu2-ho-luecke-l",
     "pu2-ho-laut-ein-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Der Weg durch das Ohr",
    "text": "**Wie kommt der Schall ins Gehirn?** Tipp die Stationen der Reihe nach an.\n\n[[Animation puohr]]\n\n[[Klick]]\n\n| | Station |\n| 1 | [[+]] Gehörgang |\n| 2 | [[+]] Trommel­fell: zittert mit |\n| 3 | [[+]] kleine Knochen |\n| 4 | [[+]] Schnecke |\n| 5 | [[+]] Gehirn: Jetzt hörst du! |"
   },
   {
    "typ": "text",
    "titel": "Wie hoch hörst du?",
    "text": "**Wie hohe Töne hörst du?** Alle heben die Hand. Wer nichts mehr hört, gibt sie herunter.\n\n[[Animation puton]]\n\n[[Klick]]\n\n> Wie oft etwas in einer Sekunde schwingt, heißt **Frequenz**. Man misst sie in **Hertz** (Hz).\n> Menschen hören bis etwa 20 000 Hz.\n\n[[Klick]]\n\nÄltere Menschen hören hohe Töne schlechter."
   },
   {
    "typ": "text",
    "titel": "Schall braucht Zeit",
    "text": "**Zähl die Sekunden zwischen Blitz und Donner.** 3 Sekunden heißt: 1 km weit weg.\n\n| Zeit | So weit weg |\n| 3 s | 1 km |\n| 6 s | [[+]] 2 km |\n| 9 s | [[+]] 3 km |\n\n[[Klick]]\n\nIm Weltall ist keine Luft. Hört man dort etwas?\n\n[[Klick]]\n\nNein, dort ist es ganz still. Es gibt nichts, was zittern kann."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-ho-weg-mc-l",
     "pu2-ho-donner-tab-l",
     "pu2-ho-all-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Schall | ein Zittern, das weiter­wandert |\n> | laut | Es zittert weit. |\n> | hoch | Es zittert schnell. |\n> | Tempo | 1 km in 3 s |\n> | ohne Luft | kein Schall |\n\n**Rückblick:** B war richtig. Stellt euch in eine Reihe und gebt einen leichten Schubs weiter. Was wandert? Wer bleibt am Platz?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-ho-st-mc-l",
     "pu2-ho-st-ton-mc-l",
     "pu2-ho-st-eisen-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-schutz",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Ohren und Augen schützen",
  "beschr": "Wie lange darf man vor der Box stehen? Lautstärke schätzen und messen, und worauf es bei einer Sonnenbrille ankommt. Etwa 125 Minuten.",
  "thema": "Schall und Hören",
  "lehr": "**Zeit:** 2 bis 3 Stunden. Kernweg: Schritte 1 bis 4, 6 und 8.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Abstand hilft | 20 |\n| Warum macht Lärm taub? | 10 |\n| Lautstärke messen | 30 |\n| Augen schützen | 15 |\n| Üben, Plakat | 45 |\n\n**Material:** ein Handy mit Schallpegel-App für die Klasse, Föhn, Maßband, ein Paar Schaumstoff-Ohrstöpsel zum Herzeigen, Sonnenbrillen mit CE-Zeichen. Handy-Apps messen nur ungefähr (auf 5 dB genau).\n\n**Hintergrund:** Grundlage ist die Regel aus dem Arbeitsschutz: 85 dB für 8 Stunden am Tag, je 3 dB mehr halbe Zeit. Im Freien sinkt der Pegel bei doppeltem Abstand um rund 6 dB, in der Disco wegen der Wände weniger. Einzelne Knalle (Böller, 150 dB und mehr) können sofort schaden.\n\n**Das glauben viele:** „Das Ohr gewöhnt sich an Lärm.“ „Dunkle Gläser schützen immer.“\n\n**Fächer verbinden:** Biologie (Ohr, Auge), Musik, Gesundheitsförderung.\n\n**Berufe:** Tontechnik, Hörakustik, Augenoptik, Schweißerei.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Im Konzert steht jemand direkt vor der Box. Wie lange ist das sicher für die Ohren?**\n\n| | Meine Vermu­tung |\n| A | so lange man will, das Ohr gewöhnt sich daran |\n| B | etwa 4 Stunden |\n| C | etwa 15 Minuten |\n| D | nur eine Sekunde |\n\nHat es bei dir nach lauter Musik schon einmal im Ohr gepfiffen?"
   },
   {
    "typ": "text",
    "titel": "Abstand hilft",
    "text": "**Schick Mia weiter weg von der Box.** Schau, was mit der sicheren Zeit passiert.\n\n[[Animation pulaut]]\n\n[[Klick]]\n\n| Abstand | am Ohr | sicher |\n| 1 m | 100 dB | [[+]] 15 Minuten |\n| 2 m | 94 dB | [[+]] 1 Stunde |\n| 4 m | 88 dB | [[+]] 4 Stunden |\n\n[[Klick]]\n\n> **Lautstärke** misst man in **Dezibel** (dB).\n> Ab **85 dB** wird es auf Dauer gefährlich. Je **3 dB mehr** darf man nur **halb so lang** zuhören."
   },
   {
    "typ": "text",
    "titel": "Warum macht Lärm taub?",
    "text": "**In der Schnecke sitzen feine Härchen.** Sie machen aus der Schwingung ein Signal für das Gehirn.\n\n[[Klick]]\n\nStell dir eine Wiese vor. Gehst du einmal darüber, stehen die Halme wieder auf. Trampeln viele Leute stundenlang darauf, bleiben sie liegen.\n\n[[Klick]]\n\n> Zerstörte Härchen **wachsen nicht nach**. Ein Hörschaden bleibt für immer.\n\n[[Klick]]\n\n**Pfeift es im Ohr oder hörst du wie durch Watte?**\n\n[[Klick]]\n\nDas ist eine Warnung. Gönn den Ohren einen ruhigen Tag. Ist es am nächsten Tag nicht weg, geh zur Ärztin oder zum Arzt."
   },
   {
    "typ": "text",
    "titel": "Forschen: Wie laut ist es hier?",
    "text": "**Messt mit einer Schallpegel-App.** Ein Handy für die ganze Klasse genügt. Schätzt immer zuerst.\n\n| Ort oder Geräusch | geschätzt | gemessen |\n| ganz stille Klasse | | |\n| ein Mensch redet | | |\n| alle reden | | |\n| Gang in der Pause | | |\n| Föhn in 50 cm Abstand | | |\n\n[[Klick]]\n\nWelche Regel würdet ihr für eure Klasse vorschlagen?"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-sz-laut-ein",
     "pu2-sz-halb-tab",
     "pu2-sz-kopf-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Auch Augen brauchen Schutz",
    "text": "**Zu viel Licht schadet den Augen. Man spürt es oft erst Stunden später.**\n\n| Gefahr | So schützt du dich |\n| Sonne am Schnee oder Wasser | [[+]] Sonnen­brille mit „UV 400“ und CE-Zeichen |\n| direkt in die Sonne schauen | [[+]] nie, auch nicht mit Sonnen­brille |\n| Laser­pointer | [[+]] nie auf Menschen oder Tiere richten |\n| helles Licht beim Schweißen | [[+]] wegschauen, Schweißer tragen einen Spezialhelm |\n| lange am Bildschirm | [[+]] alle 20 Minuten kurz in die Ferne schauen |\n\n[[Klick]]\n\n> Eine dunkle Brille **ohne** UV-Schutz ist schlechter als keine: Die Pupillen werden groß und lassen noch mehr UV-Licht hinein."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-sz-brille-mc",
     "pu2-sz-auge-ein",
     "pu2-sz-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Lautstärke | misst man in dB |\n> | ab 85 dB | auf Dauer gefährlich |\n> | 3 dB mehr | nur mehr halb so lang |\n> | Ohren schützen | leiser, weiter weg, kürzer, Ohrstöpsel |\n> | Augen schützen | UV 400, nie in Sonne oder Laser schauen |\n\n**Rückblick:** Bei der Box war C richtig. Gestaltet ein kleines Plakat: drei Tipps für das nächste Konzert."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-sz-st-mc",
     "pu2-sz-st-disco-mc",
     "pu2-sz-st-ski-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-schutz-l",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Ohren und Augen schützen",
  "beschr": "Wie lange darf man vor der Box stehen? Lautstärke schätzen und messen, und worauf es bei einer Sonnenbrille ankommt. Etwa 125 Minuten.",
  "thema": "Schall und Hören",
  "leicht": "v-pu2-schutz",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Keine Angst machen, sondern Regeln üben: leiser, weiter weg, kürzer. Ohrstöpsel zum Ausprobieren mitbringen.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 2 bis 3 Stunden. Kernweg: Schritte 1 bis 4, 6 und 8.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Abstand hilft | 20 |\n| Warum macht Lärm taub? | 10 |\n| Lautstärke messen | 30 |\n| Augen schützen | 15 |\n| Üben, Plakat | 45 |\n\n**Material:** ein Handy mit Schallpegel-App für die Klasse, Föhn, Maßband, ein Paar Schaumstoff-Ohrstöpsel zum Herzeigen, Sonnenbrillen mit CE-Zeichen. Handy-Apps messen nur ungefähr (auf 5 dB genau).\n\n**Hintergrund:** Grundlage ist die Regel aus dem Arbeitsschutz: 85 dB für 8 Stunden am Tag, je 3 dB mehr halbe Zeit. Im Freien sinkt der Pegel bei doppeltem Abstand um rund 6 dB, in der Disco wegen der Wände weniger. Einzelne Knalle (Böller, 150 dB und mehr) können sofort schaden.\n\n**Das glauben viele:** „Das Ohr gewöhnt sich an Lärm.“ „Dunkle Gläser schützen immer.“\n\n**Fächer verbinden:** Biologie (Ohr, Auge), Musik, Gesundheitsförderung.\n\n**Berufe:** Tontechnik, Hörakustik, Augenoptik, Schweißerei.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Du stehst im Konzert ganz nahe bei der Box. Wie lange ist das sicher?**\n\n| | Ich glaube |\n| A | so lange ich will |\n| B | 4 Stunden |\n| C | 15 Minuten |\n| D | nur eine Sekunde |\n\nHat es nach lauter Musik schon einmal in deinem Ohr gepfiffen?\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| die Lautstärke | wie laut etwas ist |\n| das Dezibel (dB) | damit misst man die Lautstärke |\n| UV-Licht | unsichtbares Licht von der Sonne, macht Sonnenbrand |"
   },
   {
    "typ": "text",
    "titel": "Abstand hilft",
    "text": "**Geh mit Mia weiter weg von der Box.** Was passiert mit der sicheren Zeit?\n\n[[Animation pulaut]]\n\n[[Klick]]\n\n| Abstand | sicher |\n| 1 m | [[+]] 15 Minuten |\n| 2 m | [[+]] 1 Stunde |\n| 4 m | [[+]] 4 Stunden |\n\n[[Klick]]\n\n> **Lautstärke** misst man in **Dezibel** (dB).\n> Ab **85 dB** wird es auf Dauer gefährlich."
   },
   {
    "typ": "text",
    "titel": "Warum macht Lärm taub?",
    "text": "**Tief im Ohr sitzen feine Härchen. Sie melden dem Gehirn den Ton.**\n\nDenk an eine Wiese:\n\n| Was passiert? | Das Gras |\n| Du gehst einmal darüber. | [[+]] steht wieder auf |\n| Hundert Leute trampeln darauf. | [[+]] bleibt liegen |\n\n[[Klick]]\n\n> Kaputte Härchen **wachsen nicht nach**.\n\n[[Klick]]\n\nPfeift es im Ohr? Dann brauchen deine Ohren **Ruhe**. Ist es am nächsten Tag nicht weg, geh zum Arzt."
   },
   {
    "typ": "text",
    "titel": "Forschen: Wie laut ist es hier?",
    "text": "**Messt mit einer Schallpegel-App.** Ein Handy für die ganze Klasse genügt. Schätzt immer zuerst.\n\n| Ort oder Geräusch | geschätzt | gemessen |\n| ganz stille Klasse | | |\n| ein Mensch redet | | |\n| alle reden | | |\n| Gang in der Pause | | |\n| Föhn in 50 cm Abstand | | |\n\n[[Klick]]\n\nWelche Regel würdet ihr für eure Klasse vorschlagen?"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-sz-laut-ein-l",
     "pu2-sz-halb-tab-l",
     "pu2-sz-kopf-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Auch Augen brauchen Schutz",
    "text": "**Auch Augen brauchen Schutz.**\n\n| Gefahr | So schützt du dich |\n| Sonne am Schnee | [[+]] Sonnen­brille mit „UV 400“ |\n| in die Sonne schauen | [[+]] nie! |\n| Laserpointer | [[+]] nie auf Menschen richten |\n| lange am Bildschirm | [[+]] oft in die Ferne schauen |\n\n[[Klick]]\n\n> Kauf nur Sonnenbrillen mit **UV 400**."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-sz-brille-mc-l",
     "pu2-sz-auge-ein-l",
     "pu2-sz-luecke-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Laut­stärke | misst man in dB |\n> | ab 85 dB | auf Dauer gefährlich |\n> | Ohren | leiser, weiter weg, kürzer |\n> | Augen | UV 400, nie in die Sonne schauen |\n\n**Rückblick:** C war richtig. Macht ein Plakat: drei Tipps für das nächste Konzert."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-sz-st-mc-l",
     "pu2-sz-st-disco-mc-l",
     "pu2-sz-st-ski-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-bilder",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Lochkamera und Spiegel",
  "beschr": "Eine Kamera aus einer Dose bauen, mit Licht ein Ziel treffen und verstehen, was ein toter Winkel ist. Etwa 165 Minuten.",
  "thema": "Spiegel und Linsen",
  "lehr": "**Zeit:** 4 Stunden. Kernweg: Schritte 1 bis 3, 5, 6 und 7.\n\n| Ablauf | Minuten |\n| Abstimmen, Loch­kamera am Beamer | 20 |\n| Loch­kamera bauen | 45 |\n| Spiegel, Ziel treffen | 20 |\n| Spiegel­bild | 20 |\n| Toter Winkel | 15 |\n| Üben | 45 |\n\n**Material je Gruppe:** Kartonröhre oder Dose ohne Boden, Alufolie, Butterpapier, Gummiringe, Nadel, schwarzes Papier. Kleiner Spiegel, Taschenlampe, Geodreieck.\n\n**Das glauben viele:** „Der Spiegel vertauscht links und rechts.“ Er vertauscht vorne und hinten: Was von dir wegzeigt, zeigt im Spiegel zu dir. „Aus größerer Entfernung sehe ich im Spiegel mehr von mir.“ Der Ausschnitt bleibt gleich.\n\n**Hintergrund:** Leuchtpunkt und Bildpunkt sind Lehrplanbegriffe. Der schiefe Winkel wird immer vom Lot aus gemessen, das ist der häufigste Fehler.\n\n**Sicherheit:** Mit dem Spiegel nie jemandem Sonnenlicht ins Gesicht lenken.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Ein stockfinsteres Zimmer mit einem winzigen Loch im Fensterladen. Draußen scheint die Sonne. Was sieht man innen an der Wand gegenüber?**\n\n| | Meine Vermu­tung |\n| A | nur einen hellen Punkt |\n| B | die Straße und die Häuser, aber auf dem Kopf |\n| C | die Straße und die Häuser, ganz normal |\n| D | gar nichts |\n\nDas hat man schon vor über tausend Jahren beobachtet."
   },
   {
    "typ": "text",
    "titel": "Vom Leuchtpunkt zum Bildpunkt",
    "text": "**Eine Schachtel mit einem Loch, das ist schon eine Kamera.** Verändere zuerst das Loch, dann den Abstand der Kerze.\n\n[[Animation pulochkamera]]\n\n[[Klick]]\n\n> Jeder Punkt der Kerze schickt Licht durch das Loch. Aus einem **Leuchtpunkt** wird ein **Bildpunkt**.\n> Weil das Licht geradeaus geht, steht das Bild **auf dem Kopf**.\n\n[[Klick]]\n\n| Loch | Bild |\n| klein | [[+]] scharf, aber dunkel |\n| groß | [[+]] hell, aber verschwommen |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Baut eine Lochkamera",
    "text": "**Ihr braucht eine Dose oder Kartonröhre, Alufolie, Butterpapier, Gummiringe und eine Nadel.**\n\n| | So geht es |\n| 1 | Eine Seite mit Alufolie schließen, mit der Nadel ein Loch in die Mitte stechen. |\n| 2 | Die andere Seite mit Butterpapier bespannen, das ist der Schirm. |\n| 3 | Schwarzes Papier um den Schirm wickeln, damit es dort dunkel ist. |\n| 4 | Auf ein helles Fenster oder eine Kerze richten. |\n\n[[Klick]]\n\nWas passiert, wenn du das Fenster von links nach rechts anschaust? Und wenn du ein zweites Loch stichst?\n\n[[Klick]]\n\nDas Bild wandert verkehrt herum. Mit zwei Löchern siehst du zwei Bilder."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-bi-kopf-mc",
     "pu2-bi-loch-luecke",
     "pu2-bi-groesse-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Der Spiegel: Triff das Ziel",
    "text": "**Das Licht prallt vom Spiegel ab wie ein Ball vom Boden.** Stell den Winkel so ein, dass du das Ziel triffst. Schätz zuerst!\n\n[[Animation puspiegel]]\n\n[[Klick]]\n\n> **Reflexionsgesetz:** Einfallswinkel = Reflexionswinkel.\n> Man misst beide Winkel vom **Lot** aus."
   },
   {
    "typ": "text",
    "titel": "Wo ist das Spiegelbild?",
    "text": "**Mia steht 1,5 m vor dem Spiegel. Wo scheint ihr Spiegelbild zu stehen?**\n\n[[Animation pubild]]\n\n[[Klick]]\n\n> Das Spiegelbild ist **gleich groß** und **gleich weit** hinter dem Spiegel wie du davor.\n\n[[Klick]]\n\n**Zum Ausprobieren:** Wie groß muss ein Spiegel sein, damit du dich ganz siehst?\n\n[[Klick]]\n\nHalb so groß wie du. Der blaue Teil in der Animation genügt, egal wie weit weg du stehst."
   },
   {
    "typ": "text",
    "titel": "Der tote Winkel",
    "text": "**Im Auto, im Bus und im Lkw sieht der Fahrer mit den Spiegeln nicht alles.** Was er nicht sieht, heißt toter Winkel.\n\n[[Klick]]\n\nWarum kann dich der Lkw-Fahrer nicht sehen, wenn du rechts neben ihm stehst?\n\n[[Klick]]\n\nVon dir kommt kein Licht über den Spiegel in sein Auge.\n\n[[Klick]]\n\n> **Merksatz für die Straße:** Siehst du im Spiegel die Augen des Fahrers **nicht**, dann sieht er dich auch nicht.\n\n[[Klick]]\n\nWarum stimmt das?\n\n[[Klick]]\n\nDer Lichtweg ist in beide Richtungen derselbe."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-bi-winkel-tab",
     "pu2-bi-spiegel-mc",
     "pu2-bi-lkw-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Loch­kamera | Bild steht auf dem Kopf |\n> | kleines Loch | scharf, aber dunkel |\n> | Reflexions­gesetz | Einfallswinkel = Reflexionswinkel |\n> | Spiegel­bild | gleich groß, gleich weit dahinter |\n> | toter Winkel | Augen im Spiegel suchen |\n\n**Rückblick:** B war richtig. Zeichne das Zimmer mit dem Loch und zwei Lichtstrahlen: einen vom Dach eines Hauses, einen von der Straße."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-bi-st-mc",
     "pu2-bi-st-dist-mc",
     "pu2-bi-st-ecke-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-bilder-l",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Lochkamera und Spiegel",
  "beschr": "Eine Kamera aus einer Dose bauen, mit Licht ein Ziel treffen und verstehen, was ein toter Winkel ist. Etwa 165 Minuten.",
  "thema": "Spiegel und Linsen",
  "leicht": "v-pu2-bilder",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Beim toten Winkel in den Hof gehen: ein Auto der Lehrkraft, ein Kind am Steuer (Motor aus, Schlüssel weg), die anderen stellen sich rundherum auf. Wen sieht es im Spiegel?\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 4 Stunden. Kernweg: Schritte 1 bis 3, 5, 6 und 7.\n\n| Ablauf | Minuten |\n| Abstimmen, Loch­kamera am Beamer | 20 |\n| Loch­kamera bauen | 45 |\n| Spiegel, Ziel treffen | 20 |\n| Spiegel­bild | 20 |\n| Toter Winkel | 15 |\n| Üben | 45 |\n\n**Material je Gruppe:** Kartonröhre oder Dose ohne Boden, Alufolie, Butterpapier, Gummiringe, Nadel, schwarzes Papier. Kleiner Spiegel, Taschenlampe, Geodreieck.\n\n**Das glauben viele:** „Der Spiegel vertauscht links und rechts.“ Er vertauscht vorne und hinten: Was von dir wegzeigt, zeigt im Spiegel zu dir. „Aus größerer Entfernung sehe ich im Spiegel mehr von mir.“ Der Ausschnitt bleibt gleich.\n\n**Hintergrund:** Leuchtpunkt und Bildpunkt sind Lehrplanbegriffe. Der schiefe Winkel wird immer vom Lot aus gemessen, das ist der häufigste Fehler.\n\n**Sicherheit:** Mit dem Spiegel nie jemandem Sonnenlicht ins Gesicht lenken.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Ein dunkles Zimmer mit einem winzigen Loch im Fensterladen. Was sieht man innen an der Wand?**\n\n| | Ich glaube |\n| A | nur einen hellen Punkt |\n| B | die Straße, aber auf dem Kopf |\n| C | die Straße, ganz normal |\n| D | gar nichts |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| der Schirm | Hier sieht man das Bild, zum Beispiel auf Papier. |\n| scharf | gut zu sehen, nicht verschwommen |\n| der Winkel | sagt, wie schräg etwas ist |"
   },
   {
    "typ": "text",
    "titel": "Vom Leuchtpunkt zum Bildpunkt",
    "text": "**Eine Schachtel mit einem Loch ist schon eine Kamera.**\n\n| | Probier aus |\n| 1 | Mach das Loch größer und kleiner. |\n| 2 | Schieb die Kerze näher. |\n\n[[Animation pulochkamera]]\n\n[[Klick]]\n\n> Licht geht geradeaus durch das Loch. Darum steht das Bild **auf dem Kopf**.\n\n[[Klick]]\n\n| Loch | Bild |\n| klein | [[+]] scharf, aber dunkel |\n| groß | [[+]] hell, aber verschwommen |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Baut eine Lochkamera",
    "text": "**Ihr braucht eine Dose oder Kartonröhre, Alufolie, Butterpapier, Gummiringe und eine Nadel.**\n\n| | So geht es |\n| 1 | Eine Seite mit Alufolie schließen, mit der Nadel ein Loch in die Mitte stechen. |\n| 2 | Die andere Seite mit Butterpapier bespannen, das ist der Schirm. |\n| 3 | Schwarzes Papier um den Schirm wickeln, damit es dort dunkel ist. |\n| 4 | Auf ein helles Fenster oder eine Kerze richten. |\n\n[[Klick]]\n\nWas passiert, wenn du das Fenster von links nach rechts anschaust? Und wenn du ein zweites Loch stichst?\n\n[[Klick]]\n\nDas Bild wandert verkehrt herum. Mit zwei Löchern siehst du zwei Bilder."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-bi-kopf-mc-l",
     "pu2-bi-loch-luecke-l",
     "pu2-bi-groesse-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Der Spiegel: Triff das Ziel",
    "text": "**Das Licht prallt vom Spiegel ab wie ein Ball.** Stell den Winkel ein und triff das Ziel.\n\n[[Animation puspiegel]]\n\n[[Klick]]\n\n> **Reflexionsgesetz:** Einfallswinkel = Reflexionswinkel.\n> So schräg, wie das Licht kommt, geht es auch wieder weg."
   },
   {
    "typ": "text",
    "titel": "Wo ist das Spiegelbild?",
    "text": "**Mia steht vor dem Spiegel. Wo ist ihr Spiegelbild?** Schieb Mia vor und zurück.\n\n[[Animation pubild]]\n\n[[Klick]]\n\n| Mia steht | Das Bild ist hinter dem Spiegel |\n| 1 m davor | [[+]] 1 m |\n| 2 m davor | [[+]] 2 m |\n\n[[Klick]]\n\n> Das Spiegelbild ist **gleich groß** und **gleich weit** hinter dem Spiegel."
   },
   {
    "typ": "text",
    "titel": "Der tote Winkel",
    "text": "**Der Fahrer im Lkw sieht im Spiegel nicht alles.** Was er nicht sieht, heißt **toter Winkel**.\n\n[[Klick]]\n\n> Siehst du im Spiegel die Augen vom Fahrer **nicht**, dann sieht er dich auch nicht.\n\n[[Klick]]\n\n| Was tust du neben einem Lkw? | |\n| rechts daneben stehen | [[+]] gefährlich! |\n| dahinter warten | [[+]] richtig |\n| Augen im Spiegel suchen | [[+]] richtig |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-bi-winkel-tab-l",
     "pu2-bi-spiegel-mc-l",
     "pu2-bi-lkw-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Loch­kamera | Das Bild steht auf dem Kopf. |\n> | kleines Loch | scharf, aber dunkel |\n> | Spiegel | Winkel hinein = Winkel hinaus |\n> | Spiegel­bild | gleich groß, gleich weit dahinter |\n> | toter Winkel | Augen im Spiegel suchen |\n\n**Rückblick:** B war richtig. Ergänze: „Das Bild steht auf dem Kopf, weil …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-bi-st-mc-l",
     "pu2-bi-st-dist-mc-l",
     "pu2-bi-st-ecke-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-linsen",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Linsen, Auge und optische Geräte",
  "beschr": "Die Münze, die plötzlich auftaucht, ein Fenster auf Papier und die Frage, was eine Brille macht. Etwa 170 Minuten.",
  "thema": "Spiegel und Linsen",
  "lehr": "**Zeit:** 4 Stunden. Kernweg: Schritte 1 bis 4, 6 und 9.\n\n| Ablauf | Minuten |\n| Münze im Häferl | 20 |\n| Licht knickt | 10 |\n| Sammel­linse am Beamer | 20 |\n| Fenster auf Papier | 30 |\n| Auge und Brille | 20 |\n| Optische Geräte, Diskussion | 25 |\n| Üben | 45 |\n\n**Material je Gruppe:** Häferl (nicht durchsichtig), Münze, Wasserkrug, Lupe (Brennweite 10 bis 20 cm), weißes Papier, Lineal.\n\n**Das glauben viele:** „Halbe Linse, halbes Bild.“ „Das Auge sendet etwas aus.“ „Die Brille macht alles größer.“\n\n**Hintergrund:** In der Animation hat die Linse 20 cm Brennweite. Beim Auge bricht die Hornhaut das Licht stärker als die Linse. Die Linse stellt auf nah und fern scharf. Weitsichtige junge Menschen können das oft ausgleichen und merken es nur an müden Augen.\n\n**Berufe:** Augenoptik, Fotografie, Feinoptik.\n\n**Fächer verbinden:** Biologie (Auge), Digitale Grundbildung (Recht am eigenen Bild).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Eine Münze liegt am Boden eines Häferls. Du schaust so, dass der Rand sie gerade verdeckt. Jetzt gießt jemand Wasser hinein. Was passiert?**\n\n| | Meine Vermu­tung |\n| A | Nichts, der Rand ist ja noch immer im Weg. |\n| B | Die Münze wird sichtbar, obwohl sich nichts bewegt hat. |\n| C | Die Münze schwimmt nach oben. |\n| D | Das Wasser wird zum Spiegel, man sieht sich selbst. |\n\nProbiert es zu dritt aus: eine schaut, eine hält die Münze fest, einer gießt."
   },
   {
    "typ": "text",
    "titel": "Licht knickt",
    "text": "**Gieß langsam Wasser hinein und verfolge den Weg des Lichts.**\n\n[[Animation pumuenze]]\n\n[[Klick]]\n\n> Geht Licht **schräg** von Wasser oder Glas in Luft, ändert es an der Grenze seine Richtung. Das heißt **Brechung**.\n\n[[Klick]]\n\nDarum schaut ein Trinkhalm im Glas geknickt aus. Und darum ist das Wasser im Schwimmbad tiefer, als es wirkt."
   },
   {
    "typ": "text",
    "titel": "Die Sammellinse",
    "text": "**Eine Linse aus Glas bricht das Licht so, dass es wieder zusammenkommt.** Schieb den Schirm, bis das Bild scharf ist.\n\n[[Animation pulinse]]\n\n[[Klick]]\n\n| Kerze | scharfes Bild |\n| weit weg | [[+]] nahe bei der Linse, klein |\n| nahe | [[+]] weit weg von der Linse, groß |\n\n[[Klick]]\n\n> Eine **Sammellinse** sammelt das Licht eines Leuchtpunkts wieder in **einem Bildpunkt**.\n> Anders als das kleine Loch lässt sie viel Licht durch: Das Bild ist **hell und scharf**."
   },
   {
    "typ": "text",
    "titel": "Forschen: Fenster auf Papier",
    "text": "**Ihr braucht nur eine Lupe und ein weißes Blatt.** Stellt euch weit weg vom Fenster.\n\n| | So geht es | Beobach­tung |\n| 1 | Haltet das Blatt an die Wand gegenüber vom Fenster und die Lupe davor. | |\n| 2 | Bewegt die Lupe langsam vor und zurück, bis etwas scharf wird. | |\n| 3 | Messt den Abstand zwischen Lupe und Blatt. | |\n| 4 | Haltet die Lupe halb mit der Hand zu. Was ändert sich am Bild? | |\n\n[[Klick]]\n\nBei 4 glauben viele, dass das halbe Bild fehlt.\n\n[[Klick]]\n\nEs bleibt ganz, es wird nur dunkler. Jeder Teil der Linse macht das ganze Bild.\n\n[[Klick]]\n\n**Achtung:** Nie mit der Lupe in die Sonne schauen, und nie Sonnenlicht damit sammeln. Papier kann brennen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-ln-brech-mc",
     "pu2-ln-luecke",
     "pu2-ln-bild-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Dein Auge ist eine Kamera",
    "text": "**Vorne eine Linse, hinten die Netzhaut als Schirm.** Was ist bei Kurzsichtigen anders? Setz ihnen die Brille auf.\n\n[[Animation puauge]]\n\n[[Klick]]\n\n| Kamera | Auge |\n| Linse | [[+]] Augen­linse und Hornhaut |\n| Blende | [[+]] Pupille |\n| Chip | [[+]] Netzhaut |\n\n[[Klick]]\n\n> Wer **kurzsichtig** ist, sieht Nahes gut und braucht eine **Zerstreuungslinse**.\n> Wer **weitsichtig** ist, braucht eine **Sammellinse**.\n\n[[Klick]]\n\nAuch auf der Netzhaut steht das Bild auf dem Kopf. Dein Gehirn dreht es um."
   },
   {
    "typ": "text",
    "titel": "Optische Geräte",
    "text": "**Was bringen sie, und was muss man bedenken?**\n\n| Gerät | Nutzen | Risiko |\n| Mikro­skop | [[+]] zeigt Bakterien | [[+]] kaum eines |\n| Glas­faser | [[+]] schnelles Inter­net, Blick in den Magen | [[+]] kaum eines |\n| Handy­kamera | [[+]] Erin­nerungen, Video­anruf | [[+]] Bilder ohne Erlaub­nis |\n| Über­wa­chungs­kamera | [[+]] klärt Straf­taten auf | [[+]] Man wird beob­achtet. |\n\n[[Klick]]\n\n**Redet darüber:** Soll am Schulhof eine Kamera hängen? Jede Gruppe sammelt zwei Gründe dafür und zwei dagegen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-ln-auge-zuord",
     "pu2-ln-brille-ein",
     "pu2-ln-foto-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Brechung | Licht knickt beim Übergang in einen anderen Stoff |\n> | Sammel­linse | sammelt Licht in einem Bildpunkt |\n> | Auge | Linse, Pupille, Netzhaut |\n> | kurz­sichtig | Zerstreu­ungs­linse |\n> | weit­sichtig | Sammel­linse |\n\n**Rückblick:** B war richtig. Zeichne das Häferl mit Wasser und den geknickten Lichtweg."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-ln-st-mc",
     "pu2-ln-st-auge-mc",
     "pu2-ln-st-fisch-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-linsen-l",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Linsen, Auge und optische Geräte",
  "beschr": "Die Münze, die plötzlich auftaucht, ein Fenster auf Papier und die Frage, was eine Brille macht. Etwa 170 Minuten.",
  "thema": "Spiegel und Linsen",
  "leicht": "v-pu2-linsen",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Die Wörter kurzsichtig und weitsichtig mit Brillen aus der Klasse erklären (freiwillig): Durch welche Brille schaut die Schrift kleiner aus? Das ist die für Kurzsichtige.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 4 Stunden. Kernweg: Schritte 1 bis 4, 6 und 9.\n\n| Ablauf | Minuten |\n| Münze im Häferl | 20 |\n| Licht knickt | 10 |\n| Sammel­linse am Beamer | 20 |\n| Fenster auf Papier | 30 |\n| Auge und Brille | 20 |\n| Optische Geräte, Diskussion | 25 |\n| Üben | 45 |\n\n**Material je Gruppe:** Häferl (nicht durchsichtig), Münze, Wasserkrug, Lupe (Brennweite 10 bis 20 cm), weißes Papier, Lineal.\n\n**Das glauben viele:** „Halbe Linse, halbes Bild.“ „Das Auge sendet etwas aus.“ „Die Brille macht alles größer.“\n\n**Hintergrund:** In der Animation hat die Linse 20 cm Brennweite. Beim Auge bricht die Hornhaut das Licht stärker als die Linse. Die Linse stellt auf nah und fern scharf. Weitsichtige junge Menschen können das oft ausgleichen und merken es nur an müden Augen.\n\n**Berufe:** Augenoptik, Fotografie, Feinoptik.\n\n**Fächer verbinden:** Biologie (Auge), Digitale Grundbildung (Recht am eigenen Bild).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Eine Münze liegt im Häferl. Du siehst sie gerade nicht mehr. Jetzt gießt jemand Wasser hinein. Was passiert?**\n\n| | Ich glaube |\n| A | Nichts. |\n| B | Man sieht die Münze plötzlich. |\n| C | Die Münze schwimmt. |\n| D | Das Wasser wird zum Spiegel. |\n\nProbiert es aus: Eine Person schaut, eine gießt langsam.\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| die Linse | ein rundes, gewölbtes Stück Glas |\n| die Brechung | Das Licht knickt. |\n| die Netzhaut | der „Schirm“ hinten im Auge |"
   },
   {
    "typ": "text",
    "titel": "Licht knickt",
    "text": "**Gieß Wasser hinein. Schau auf den Weg vom Licht.**\n\n[[Animation pumuenze]]\n\n[[Klick]]\n\n> Geht Licht **schräg** aus dem Wasser in die Luft, dann **knickt** es. Das heißt **Brechung**.\n\n[[Klick]]\n\nSteck einen Trinkhalm ins Wasser. Was siehst du?\n\n[[Klick]]\n\nEr schaut geknickt aus."
   },
   {
    "typ": "text",
    "titel": "Die Sammellinse",
    "text": "**Eine Lupe ist eine Sammellinse.** Schieb den Schirm, bis das Bild scharf ist.\n\n[[Animation pulinse]]\n\n[[Klick]]\n\n> Eine **Sammellinse** sammelt das Licht von einem Punkt wieder in **einem Punkt**.\n> Dann ist das Bild **hell und scharf**."
   },
   {
    "typ": "text",
    "titel": "Forschen: Fenster auf Papier",
    "text": "**Ihr braucht eine Lupe und ein weißes Blatt.** Stellt euch weit weg vom Fenster.\n\n| | So geht es |\n| 1 | Haltet das Blatt an die Wand gegenüber vom Fenster. |\n| 2 | Haltet die Lupe davor und bewegt sie langsam. |\n| 3 | Stopp, wenn das Bild scharf ist! |\n\n[[Klick]]\n\nWas seht ihr?\n\n[[Klick]]\n\ndas Fenster, klein und auf dem Kopf\n\n[[Klick]]\n\n**Achtung:** Nie mit der Lupe in die Sonne schauen! Papier kann brennen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-ln-brech-mc-l",
     "pu2-ln-luecke-l",
     "pu2-ln-bild-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Dein Auge ist eine Kamera",
    "text": "**Dein Auge ist wie eine Kamera.** Setz den Augen die richtige Brille auf.\n\n[[Animation puauge]]\n\n[[Klick]]\n\n| Kamera | Auge |\n| Linse | [[+]] Augen­linse |\n| Loch | [[+]] Pupille |\n| Chip | [[+]] Netzhaut |\n\n[[Klick]]\n\n> **Kurzsichtig:** Man sieht Nahes gut, Fernes schlecht.\n> **Weitsichtig:** Man sieht Fernes gut, Nahes schlecht.\n> Eine **Brille** hilft beiden."
   },
   {
    "typ": "text",
    "titel": "Optische Geräte",
    "text": "**Wofür braucht man das?**\n\n| Gerät | Es hilft |\n| Mikroskop | [[+]] ganz Kleines sehen |\n| Fernrohr | [[+]] ganz Fernes sehen |\n| Handy­kamera | [[+]] Fotos machen |\n| Überwachungs­kamera | [[+]] Diebe finden |\n\n[[Klick]]\n\n**Redet darüber:** Soll am Schulhof eine Kamera hängen? „Ich bin dafür, weil …“ „Ich bin dagegen, weil …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-ln-auge-zuord-l",
     "pu2-ln-brille-ein-l",
     "pu2-ln-foto-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Brechung | Das Licht knickt. |\n> | Sammel­linse | sammelt Licht in einem Punkt |\n> | Auge | Pupille, Linse, Netz­haut |\n> | kurz­sichtig | sieht Nahes gut |\n> | weit­sichtig | sieht Fernes gut |\n\n**Rückblick:** B war richtig. Ergänze: „Man sieht die Münze, weil das Licht …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-ln-st-mc-l",
     "pu2-ln-st-auge-mc-l",
     "pu2-ln-st-fisch-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-farben",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Farben und Spektrum",
  "beschr": "Im roten Licht ist das Blatt schwarz. Farben mischen auf der Bühne, weißes Licht zerlegen mit Prisma und CD. Etwa 135 Minuten.",
  "thema": "Farben und Spektrum",
  "lehr": "**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1, 2, 3, 5 und 8.\n\n| Ablauf | Minuten |\n| Abstimmen, Bühne | 25 |\n| Farben mischen, Wassertropfen | 20 |\n| Prisma | 15 |\n| CD und Lampen | 30 |\n| Üben | 45 |\n\n**Material je Gruppe:** alte CD, verschiedene Lampen, rotes und grünes Transparentpapier, farbige Gegenstände, Pipette oder Trinkhalm für den Wassertropfen. Ein Prisma für die Klasse.\n\n**Das glauben viele:** „Das Prisma färbt das Licht.“ „Farbe steckt im Gegenstand.“ „Rot und Grün gibt Braun.“ Das gilt für Malfarben, die Licht verschlucken, nicht für Licht.\n\n**Hintergrund:** Die Animation rechnet nur mit drei Farben (Rot, Grün, Blau), so wie ein Display und wie die drei Sorten Zapfen im Auge. Die Banane wird im grünen Licht darum grün. Echte Farben hängen vom ganzen Spektrum ab.\n\n**Fächer verbinden:** Kunst (Mischen von Malfarben dagegenhalten), Biologie (Zapfen im Auge, Rot-Grün-Schwäche).\n\n**Rücksicht:** Rund 8 von 100 Buben und weniger als 1 von 100 Mädchen unterscheiden Rot und Grün schlecht. Farben immer auch benennen.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**In einem finsteren Raum leuchtet nur eine rote Lampe. Welche Farbe hat dort ein grünes Blatt?**\n\n| | Meine Vermu­tung |\n| A | grün, denn Blätter sind immer grün |\n| B | rot |\n| C | fast schwarz |\n| D | gelb |\n\nSchreib deinen Buchstaben auf. Gleich kannst du es testen."
   },
   {
    "typ": "text",
    "titel": "Bühne frei",
    "text": "**Drei Scheinwerfer, fünf Dinge.** Sag vorher an, welche Farbe jedes Ding haben wird.\n\n[[Animation pufarbe]]\n\n[[Klick]]\n\n| | im weißen Licht | nur rotes Licht |\n| weißes T-Shirt | weiß | [[+]] rot |\n| Tomate | rot | [[+]] rot |\n| Blatt | grün | [[+]] fast schwarz |\n\n[[Klick]]\n\n> Ein **rotes** Ding wirft nur **rotes** Licht zurück und verschluckt den Rest.\n> Eine Farbe sieht man nur, wenn sie im Licht auch **enthalten** ist."
   },
   {
    "typ": "text",
    "titel": "Aus Rot und Grün wird Gelb",
    "text": "**Mischt man farbiges Licht, wird es immer heller.** Probier es auf der Bühne aus, schau dabei auf das weiße T-Shirt.\n\n| Licht | ergibt |\n| Rot + Grün | [[+]] Gelb |\n| Rot + Blau | [[+]] Magenta (Pink) |\n| Grün + Blau | [[+]] Cyan (Türkis) |\n| Rot + Grün + Blau | [[+]] Weiß |\n\n[[Klick]]\n\n**Versuch:** Setz mit dem Finger einen winzigen Wassertropfen auf ein weißes Handydisplay. Er wirkt wie eine Lupe. Was siehst du?\n\n[[Klick]]\n\nLauter kleine rote, grüne und blaue Punkte. Daraus macht das Display alle Farben."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-fa-rot-mc",
     "pu2-fa-misch-zuord",
     "pu2-fa-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Was steckt im weißen Licht?",
    "text": "**Ein Prisma ist ein dreieckiges Stück Glas. Was macht es mit weißem Licht?** Teste danach rotes und blaues Licht.\n\n[[Animation puprisma]]\n\n[[Klick]]\n\n> Weißes Licht besteht aus **allen Farben**. Zerlegt man es, entsteht das **Spektrum**:\n> Rot, Orange, Gelb, Grün, Blau, Violett.\n\n[[Klick]]\n\nNeben Rot liegt **Infrarot** (spürt man als Wärme), neben Violett **Ultraviolett** (macht Sonnenbrand). Beides können wir nicht sehen. Drück auf „Was ist daneben?“."
   },
   {
    "typ": "text",
    "titel": "Forschen: Regenbogen von der CD",
    "text": "**Nehmt eine alte CD und leuchtet darauf.** Vergleicht verschiedene Lampen.\n\n| Licht | Welche Farben sehe ich? |\n| Tageslicht vom Fenster | |\n| LED-Lampe | |\n| Handylampe | |\n| Kerze | |\n\n[[Klick]]\n\n**Regenbogen:** Stell dich mit dem Rücken zur Sonne und sprüh Wasser in die Luft. Was übernimmt die Arbeit des Prismas?\n\n[[Klick]]\n\nDie Wassertropfen. Sie brechen das Sonnenlicht und werfen es zu dir zurück."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-fa-prisma-mc",
     "pu2-fa-spek-luecke",
     "pu2-fa-bogen-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | weißes Licht | enthält alle Farben |\n> | Spektrum | Rot, Orange, Gelb, Grün, Blau, Violett |\n> | Körper­farbe | Was nicht verschluckt wird, kommt zurück. |\n> | schwarz | verschluckt alles |\n> | weiß | wirft alles zurück |\n> | Display | mischt Rot, Grün und Blau |\n\n**Rückblick:** C war richtig. Warum soll man Gewand vor dem Kauf bei Tageslicht anschauen?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-fa-st-mc",
     "pu2-fa-st-banane-mc",
     "pu2-fa-st-tv-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu2-farben-l",
  "sek": 1,
  "m": 2,
  "v": 1,
  "titel": "Farben und Spektrum",
  "beschr": "Im roten Licht ist das Blatt schwarz. Farben mischen auf der Bühne, weißes Licht zerlegen mit Prisma und CD. Etwa 135 Minuten.",
  "thema": "Farben und Spektrum",
  "leicht": "v-pu2-farben",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Farbmischen mit Licht und mit Malfarben ist verschieden. Beim Malen werden Mischungen dunkler, beim Licht heller.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1, 2, 3, 5 und 8.\n\n| Ablauf | Minuten |\n| Abstimmen, Bühne | 25 |\n| Farben mischen, Wassertropfen | 20 |\n| Prisma | 15 |\n| CD und Lampen | 30 |\n| Üben | 45 |\n\n**Material je Gruppe:** alte CD, verschiedene Lampen, rotes und grünes Transparentpapier, farbige Gegenstände, Pipette oder Trinkhalm für den Wassertropfen. Ein Prisma für die Klasse.\n\n**Das glauben viele:** „Das Prisma färbt das Licht.“ „Farbe steckt im Gegenstand.“ „Rot und Grün gibt Braun.“ Das gilt für Malfarben, die Licht verschlucken, nicht für Licht.\n\n**Hintergrund:** Die Animation rechnet nur mit drei Farben (Rot, Grün, Blau), so wie ein Display und wie die drei Sorten Zapfen im Auge. Die Banane wird im grünen Licht darum grün. Echte Farben hängen vom ganzen Spektrum ab.\n\n**Fächer verbinden:** Kunst (Mischen von Malfarben dagegenhalten), Biologie (Zapfen im Auge, Rot-Grün-Schwäche).\n\n**Rücksicht:** Rund 8 von 100 Buben und weniger als 1 von 100 Mädchen unterscheiden Rot und Grün schlecht. Farben immer auch benennen.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Im Zimmer leuchtet nur eine rote Lampe. Welche Farbe hat dort ein grünes Blatt?**\n\n| | Ich glaube |\n| A | grün |\n| B | rot |\n| C | fast schwarz |\n| D | gelb |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| der Scheinwerfer | eine starke Lampe auf der Bühne |\n| verschlucken | behalten, nicht zurückwerfen |\n| das Spektrum | die Farben vom Regenbogen nebeneinander |"
   },
   {
    "typ": "text",
    "titel": "Bühne frei",
    "text": "**Schalte nur das rote Licht ein.** Welche Farbe haben jetzt die Dinge?\n\n[[Animation pufarbe]]\n\n[[Klick]]\n\n| Im roten Licht | |\n| weißes T-Shirt | [[+]] rot |\n| rote Tomate | [[+]] rot |\n| grünes Blatt | [[+]] fast schwarz |\n\n[[Klick]]\n\n> Ein **rotes** Ding wirft nur **rotes** Licht zurück.\n> Fehlt diese Farbe im Licht, schaut es schwarz aus."
   },
   {
    "typ": "text",
    "titel": "Aus Rot und Grün wird Gelb",
    "text": "**Was passiert, wenn zwei Lampen zusammen leuchten?** Schau auf das weiße T-Shirt.\n\n| Licht | ergibt |\n| Rot + Grün | [[+]] Gelb |\n| Rot + Blau | [[+]] Magenta (Pink) |\n| Grün + Blau | [[+]] Cyan (Türkis) |\n| Rot + Grün + Blau | [[+]] Weiß |\n\n[[Klick]]\n\n**Versuch:** Setz einen winzigen Wassertropfen auf ein weißes Handydisplay. Was siehst du?\n\n[[Klick]]\n\nkleine rote, grüne und blaue Punkte"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu2-fa-rot-mc-l",
     "pu2-fa-misch-zuord-l",
     "pu2-fa-tab-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Was steckt im weißen Licht?",
    "text": "**Ein Prisma ist ein Stück Glas mit drei Ecken. Was macht es mit weißem Licht?**\n\n[[Animation puprisma]]\n\n[[Klick]]\n\n> In weißem Licht stecken **alle Farben**:\n> Rot, Orange, Gelb, Grün, Blau, Violett.\n\n[[Klick]]\n\n| Daneben liegt | |\n| bei Rot | [[+]] Infrarot: Das spürst du als Wärme. |\n| bei Violett | [[+]] Ultraviolett: Das macht Sonnenbrand. |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Regenbogen von der CD",
    "text": "**Nehmt eine alte CD und leuchtet darauf.** Welche Farben seht ihr?\n\n| Licht | Farben |\n| vom Fenster | |\n| Handylampe | |\n| Kerze | |\n\n[[Klick]]\n\nWer macht beim Regenbogen die Farben?\n\n[[Klick]]\n\nDie Regentropfen. Jeder Tropfen ist wie ein kleines Prisma."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu2-fa-prisma-mc-l",
     "pu2-fa-spek-luecke-l",
     "pu2-fa-bogen-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | weißes Licht | Darin stecken alle Farben. |\n> | rotes Ding | wirft nur Rot zurück |\n> | schwarz | verschluckt alles |\n> | weiß | wirft alles zurück |\n> | Handy | mischt Rot, Grün und Blau |\n\n**Rückblick:** C war richtig. Ergänze: „Das Blatt ist schwarz, weil im Licht kein …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu2-fa-st-mc-l",
     "pu2-fa-st-banane-mc-l",
     "pu2-fa-st-tv-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-tempo",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Ort, Tempo, Geschwindigkeit",
  "beschr": "Ein Wettlauf mit einem Gepard, das eigene Gehtempo messen, m/s und km/h, Weg-Zeit-Diagramme lesen. Mit dem Spiel „Welche Geschichte ist das?“. Etwa 200 Minuten.",
  "thema": "Bewegungen",
  "lehr": "**Zeit:** 4 Stunden. Kernweg: Schritte 1, 3, 4, 7, 8. Die Umrechnung in km/h (Schritt 5) kann man später nachholen.\n\n| Ablauf | Minuten |\n| Abstimmen, Bewegt sich Mia? | 15 |\n| Wettlauf, Tempo | 20 |\n| Gehtempo messen | 40 |\n| Einheiten | 15 |\n| Diagramm und Geschichten | 35 |\n| Üben | 40 |\n\n**Material je Gruppe:** Maßband, Kreide, Stoppuhr (oder Uhr mit Sekundenzeiger).\n\n**Das glauben viele:** „Das Diagramm zeigt die Straße.“ Eine fallende Linie wird als bergab gelesen. Hilfreich: die Geschichte immer mit „Nach 2 Minuten ist Mia … Meter weit“ erzählen.\n\n**Hintergrund:** „Tempo“ meint nur den Betrag, „Geschwindigkeit“ Betrag und Richtung. Diese Unterscheidung verlangt der Lehrplan, sie kommt im nächsten Lernpfad. Im Alltag verwendet man beide Wörter gleich.\n\n**Fächer verbinden:** Mathematik (direkte Proportionalität, Diagramme), Bewegung und Sport.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Auf dem Tacho steht 50 km/h. Das Auto ist aber erst vor zwei Minuten losgefahren. Kann das stimmen?**\n\n| | Meine Vermu­tung |\n| A | Nein. Für 50 km/h muss man eine ganze Stunde fahren. |\n| B | Nein. In zwei Minuten kommt man nur 2 km weit. |\n| C | Ja. Würde es eine Stunde lang so weiterfahren, käme es 50 km weit. |\n| D | Ja, aber nur, wenn es bergab geht. |\n\nSchreib deinen Buchstaben ins Heft. Am Ende schauen wir nach."
   },
   {
    "typ": "text",
    "titel": "Bewegt sich Mia?",
    "text": "**Mia sitzt im fahrenden Zug und liest. Bewegt sie sich?** Stimmt zuerst ab.\n\n[[Animation zugblick]]\n\n[[Klick]]\n\n| Wer schaut? | Bewegt sich Mia? |\n| ihr Sitznachbar | [[+]] nein |\n| Tom am Bahnsteig | [[+]] ja |\n\n[[Klick]]\n\n> Ob sich etwas bewegt, hängt davon ab, **womit man vergleicht**.\n> Im Alltag vergleichen wir mit dem **Boden**."
   },
   {
    "typ": "text",
    "titel": "Wer ist schneller?",
    "text": "**Mia geht, ein Rad, ein Auto und ein Gepard starten gleichzeitig.** Wie weit kommt jeder in 3 Sekunden? Schätz zuerst und schreib es auf.\n\n[[Animation purennen]]\n\n[[Klick]]\n\nAlle hatten gleich lang Zeit. Wer schneller ist, schafft **mehr Weg in derselben Zeit**.\n\n[[Klick]]\n\n| | in 3 s | in 1 s |\n| Mia | 3 m | [[+]] 1 m |\n| Rad | 15 m | [[+]] 5 m |\n| Auto im Ort | 42 m | [[+]] 14 m |\n| Gepard | 90 m | [[+]] 30 m |\n\n[[Klick]]\n\n> Das **Tempo** sagt, wie viel Weg man in jeder Sekunde (oder in jeder Stunde) schafft.\n> ~ Tempo = [[Weg | Zeit]]"
   },
   {
    "typ": "text",
    "titel": "Miss dein Gehtempo",
    "text": "**Wie schnell gehst du?** Ihr braucht ein Maßband, zwei Stück Kreide und eine Stoppuhr.\n\n| Zu dritt | |\n| 1 | Messt auf dem Gang oder im Hof 10 m ab. |\n| 2 | Eine Person geht, eine stoppt, eine schreibt. |\n| 3 | Jede Strecke dreimal messen. |\n\n[[Klick]]\n\n| | Weg | Zeit | Tempo |\n| gehen | 10 m | | |\n| schnell gehen | 10 m | | |\n| laufen | 10 m | | |\n\n[[Klick]]\n\n**Beispiel:** Tom braucht zum Gehen 8 s. Wie schnell ist er?\n\n~ Tempo = [[10 m | 8 s]] [[+]] = 1,25 m/s\n\n[[Klick]]\n\nWarum messt ihr dreimal?\n\n[[Klick]]\n\nMan drückt immer ein wenig zu früh oder zu spät. Der mittlere Wert ist verlässlicher."
   },
   {
    "typ": "text",
    "titel": "Meter pro Sekunde und Kilometer pro Stunde",
    "text": "**Mia geht 1 m in jeder Sekunde. Wie viele Kilometer schafft sie in einer Stunde?** Schätz zuerst.\n\n[[Animation kmh]]\n\n[[Klick]]\n\n> ~ 1 m/s = 3,6 km/h\n\n[[Klick]]\n\n| | m/s | km/h |\n| langsam gehen | 1 | [[+]] 3,6 |\n| Rad fahren | 5 | [[+]] 18 |\n| Welt­rekord im Sprint | 10 | [[+]] 36 |\n| Autobahn | 36 | [[+]] 130 |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-te-groesser-mc",
     "pu3-te-tempo-tab",
     "pu3-te-einheit-zuord"
    ]
   },
   {
    "typ": "text",
    "titel": "Ein Diagramm zeichnet sich selbst",
    "text": "**Mia fährt immer gleich schnell mit dem E-Scooter. Wie sieht ihre Fahrt im Diagramm aus?** Zeig mit dem Finger in die Luft, bevor du startest.\n\n[[Animation gleichst]]\n\n[[Klick]]\n\nIn jeder Sekunde kommt gleich viel Weg dazu. Darum entsteht eine **gerade Linie**.\n\n[[Klick]]\n\n> Im **Weg-Zeit-Diagramm** steht nach rechts die Zeit und nach oben der Weg.\n> Je **steiler** die Linie, desto **schneller**. Eine **waagrechte** Linie heißt: Es steht."
   },
   {
    "typ": "text",
    "titel": "Welche Geschichte ist das?",
    "text": "**Sechs Diagramme, sechs kleine Geschichten.** Entscheide zuerst, dann drück.\n\n[[Animation pugesch]]\n\n[[Klick]]\n\n**Im Heft:** Zeichne deinen Schulweg als Weg-Zeit-Diagramm. Wo gehst du, wo wartest du, wo fährst du? Tauscht die Hefte und erzählt die Geschichte des anderen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-te-diagramm-tab",
     "pu3-te-linie-luecke",
     "pu3-te-schnitt-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Bewegung | immer im Vergleich zu etwas, meist zum Boden |\n> | Tempo | Weg durch Zeit |\n> | Einheiten | 1 m/s = 3,6 km/h |\n> | Weg-Zeit-Diagramm | steil = schnell, waagrecht = steht |\n\n**Rückblick:** Am Anfang war C richtig. 50 km/h sagt, wie schnell das Auto **jetzt** ist, nicht wie lange es schon fährt. In zwei Minuten kommt es dabei keine 2 km weit."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-te-st-mc",
     "pu3-te-st-story-mc",
     "pu3-te-st-tacho-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-tempo-l",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Ort, Tempo, Geschwindigkeit",
  "beschr": "Ein Wettlauf mit einem Gepard, das eigene Gehtempo messen, m/s und km/h, Weg-Zeit-Diagramme lesen. Mit dem Spiel „Welche Geschichte ist das?“. Etwa 200 Minuten.",
  "thema": "Bewegungen",
  "leicht": "v-pu3-tempo",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Mit dem Finger mitfahren: Steigt die Linie, bewegt sich jemand. Liegt sie flach, steht jemand. Das hilft mehr als jede Rechnung.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 4 Stunden. Kernweg: Schritte 1, 3, 4, 7, 8. Die Umrechnung in km/h (Schritt 5) kann man später nachholen.\n\n| Ablauf | Minuten |\n| Abstimmen, Bewegt sich Mia? | 15 |\n| Wettlauf, Tempo | 20 |\n| Gehtempo messen | 40 |\n| Einheiten | 15 |\n| Diagramm und Geschichten | 35 |\n| Üben | 40 |\n\n**Material je Gruppe:** Maßband, Kreide, Stoppuhr (oder Uhr mit Sekundenzeiger).\n\n**Das glauben viele:** „Das Diagramm zeigt die Straße.“ Eine fallende Linie wird als bergab gelesen. Hilfreich: die Geschichte immer mit „Nach 2 Minuten ist Mia … Meter weit“ erzählen.\n\n**Hintergrund:** „Tempo“ meint nur den Betrag, „Geschwindigkeit“ Betrag und Richtung. Diese Unterscheidung verlangt der Lehrplan, sie kommt im nächsten Lernpfad. Im Alltag verwendet man beide Wörter gleich.\n\n**Fächer verbinden:** Mathematik (direkte Proportionalität, Diagramme), Bewegung und Sport.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Auf dem Tacho steht 50 km/h. Das Auto fährt aber erst seit zwei Minuten. Kann das stimmen?**\n\n| | Ich glaube |\n| A | Nein. Man muss dafür eine ganze Stunde fahren. |\n| B | Nein. In zwei Minuten kommt man nur 2 km weit. |\n| C | Ja. In einer ganzen Stunde wären es 50 km. |\n| D | Ja, aber nur, wenn es bergab geht. |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| das Tempo | wie schnell etwas ist |\n| der Weg | wie weit man kommt |\n| steil | geht stark nach oben |\n| waagrecht | liegt flach wie ein Tisch |"
   },
   {
    "typ": "text",
    "titel": "Bewegt sich Mia?",
    "text": "**Mia sitzt im fahrenden Zug und liest. Bewegt sie sich?** Stimmt zuerst ab.\n\n[[Animation zugblick]]\n\n[[Klick]]\n\n| Wer schaut? | Bewegt sich Mia? |\n| ihr Sitz­nachbar | [[+]] nein |\n| Tom am Bahnsteig | [[+]] ja |\n\n[[Klick]]\n\n> Ob sich etwas bewegt, hängt davon ab, **womit man vergleicht**. Meistens ist das der **Boden**."
   },
   {
    "typ": "text",
    "titel": "Wer ist schneller?",
    "text": "**Mia, ein Rad, ein Auto und ein Gepard starten gleichzeitig.** Wer ist nach 3 Sekunden am weitesten?\n\n[[Animation purennen]]\n\n[[Klick]]\n\n| | in 3 s | in 1 s |\n| Mia | 3 m | [[+]] 1 m |\n| Rad | 15 m | [[+]] 5 m |\n| Auto | 42 m | [[+]] 14 m |\n| Gepard | 90 m | [[+]] 30 m |\n\n[[Klick]]\n\n> Wer schneller ist, schafft **mehr Weg in derselben Zeit**.\n> ~ Tempo = [[Weg | Zeit]]"
   },
   {
    "typ": "text",
    "titel": "Miss dein Gehtempo",
    "text": "**Wie schnell gehst du?** Ihr braucht ein Maßband, Kreide und eine Stoppuhr.\n\n| | So geht es |\n| 1 | Messt 10 m ab. Macht zwei Striche mit Kreide. |\n| 2 | Eine Person geht. Eine stoppt. Eine schreibt. |\n| 3 | Dann noch einmal: laufen statt gehen. |\n\n[[Klick]]\n\n| | Weg | Zeit |\n| gehen | 10 m | |\n| laufen | 10 m | |\n\n[[Klick]]\n\n**Beispiel:** Tom braucht 10 s.\n\n~ Tempo = [[10 m | 10 s]] [[+]] = 1 m/s\n\n[[Klick]]\n\nSprich so: „Ich schaffe … Meter in jeder Sekunde.“"
   },
   {
    "typ": "text",
    "titel": "Meter pro Sekunde und Kilometer pro Stunde",
    "text": "**Mia geht 1 m in jeder Sekunde. Wie weit kommt sie in einer Stunde?** Schätz zuerst.\n\n[[Animation kmh]]\n\n[[Klick]]\n\n> ~ 1 m/s = 3,6 km/h\n\n[[Klick]]\n\n| | m/s | km/h |\n| gehen | 1 | [[+]] 3,6 |\n| Rad fahren | 5 | [[+]] 18 |\n| sehr schnell laufen | 10 | [[+]] 36 |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-te-groesser-mc-l",
     "pu3-te-tempo-tab-l",
     "pu3-te-einheit-zuord-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Ein Diagramm zeichnet sich selbst",
    "text": "**Mia fährt immer gleich schnell. Wie sieht das im Diagramm aus?** Zeig es mit dem Finger in der Luft.\n\n[[Animation gleichst]]\n\n[[Klick]]\n\n| Die Linie ist | Das heißt |\n| gerade | [[+]] immer gleich schnell |\n| steil | [[+]] schnell |\n| flach | [[+]] langsam |\n| waagrecht | [[+]] Es steht. |\n\n[[Klick]]\n\n> Im **Weg-Zeit-Diagramm** steht nach rechts die Zeit und nach oben der Weg.\n> Je **steiler** die Linie, desto **schneller**."
   },
   {
    "typ": "text",
    "titel": "Welche Geschichte ist das?",
    "text": "**Jedes Diagramm erzählt eine Geschichte.** Entscheide zuerst, dann drück.\n\n[[Animation pugesch]]\n\n[[Klick]]\n\n**Jetzt du:** Zeichne deinen Schulweg als Linie. Schreib dazu: „Hier gehe ich.“ „Hier warte ich.“ „Hier fahre ich.“"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-te-diagramm-tab-l",
     "pu3-te-linie-luecke-l",
     "pu3-te-schnitt-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Bewegung | immer im Vergleich zu etwas |\n> | Tempo | Weg durch Zeit |\n> | Einheiten | 1 m/s = 3,6 km/h |\n> | Diagramm | steil = schnell, waagrecht = steht |\n\n**Rückblick:** Am Anfang war C richtig. Der Tacho zeigt, wie schnell das Auto **jetzt** ist. Ergänze: „10 m/s heißt: … Meter in jeder …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-te-st-mc-l",
     "pu3-te-st-story-mc-l",
     "pu3-te-st-tacho-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-darstellen",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Bewegungen darstellen",
  "beschr": "Mit der Drohne ein Paket liefern, Tempo und Geschwindigkeit unterscheiden, Punktspuren lesen und selbst machen. Mit dem Spiel „Drohnenpost“. Etwa 180 Minuten.",
  "thema": "Bewegungen",
  "lehr": "**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 4 und 6.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Drohnenpost, Tempo und Geschwin­digkeit | 20 |\n| Punktspuren | 15 |\n| Eigene Punktspur | 45 |\n| Zug im Kreis | 15 |\n| Üben | 40 |\n\n**Material je Gruppe:** Ball oder Spielzeugauto, schiefes Brett, Kreide, Maßband. Oder ein Tablet der Schule (Aufnahme mit Einzelbildern), ein Blatt Folie, Folienstift.\n\n**Das glauben viele:** „Mehr Punkte heißt schneller.“ Mehr Punkte heißt nur: länger unterwegs. Auf den Abstand achten.\n\n**Hintergrund:** Der Lehrplan verlangt zweidimensionale Bewegungen und digitale Werkzeuge. Für die Videoauswertung gibt es freie Programme. Die Variante mit Kreide und Klatschen zeigt dasselbe Prinzip und geht ohne Gerät.\n\n**Berufe:** Lotsendienst in der Flugsicherung, Drohnenvermessung, Spieleentwicklung.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Zwei Motorräder fahren auf einer langen Straße aneinander vorbei. Beide Tachos zeigen 80 km/h. Haben sie dieselbe Geschwindigkeit?**\n\n| | Meine Vermu­tung |\n| A | Ja, beide Tachos zeigen dasselbe. |\n| B | Nein, sie fahren in verschiedene Richtungen. |\n| C | Das kommt auf die Farbe der Motorräder an. |\n| D | Nein, das schwerere ist schneller. |\n\nSchreib deinen Buchstaben ins Heft und begründe in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Drohnenpost",
    "text": "**Die Drohne soll ein Paket zum roten Haus bringen.** Du hast zwei Möglichkeiten: Wohin soll sie fliegen? Wie schnell?\n\n[[Animation pudrohne]]\n\n[[Klick]]\n\nNur „schnell“ genügt nicht. Man muss auch die **Richtung** sagen.\n\n[[Klick]]\n\n> **Tempo:** wie schnell (zum Beispiel 10 m/s).\n> **Geschwindigkeit:** wie schnell **und wohin** (zum Beispiel 10 m/s nach Norden).\n> Man zeichnet sie als **Pfeil**: Länge = Tempo, Spitze = Richtung."
   },
   {
    "typ": "text",
    "titel": "Punktspuren lesen",
    "text": "**Die Drohne hat jede Sekunde einen Punkt hinterlassen.** Was verraten solche Punkte? Fünf Spuren, entscheide zuerst.\n\n[[Animation pustrobo]]\n\n[[Klick]]\n\n| Die Punkte | Die Bewegung |\n| gleicher Abstand | [[+]] immer gleich schnell |\n| Abstand wird größer | [[+]] immer schneller |\n| Abstand wird kleiner | [[+]] immer langsamer |\n| auf einer Kurve | [[+]] Die Richtung ändert sich. |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Mach deine eigene Punktspur",
    "text": "**Wie rollt ein Ball auf einer Rampe? Wird er immer schneller?** Macht eure eigene Punktspur.\n\n| | Mit Kreide | Mit einem Gerät der Schule |\n| 1 | Jemand klatscht jede Sekunde. | Den Ball von der Seite filmen. |\n| 2 | Bei jedem Klatschen die Stelle mit Kreide markieren. | Bild für Bild weiter­schalten, jede Stelle auf eine Folie zeichnen. |\n\n[[Klick]]\n\nMesst die Abstände zwischen den Punkten und tragt sie ein.\n\n| | 1. Sekunde | 2. Sekunde | 3. Sekunde |\n| Rampe | | | |\n| ebener Boden | | | |\n\n[[Klick]]\n\n**Was kommt heraus?**\n\n[[Klick]]\n\nAuf der Rampe werden die Abstände größer. Auf dem Boden bleiben sie fast gleich und werden langsam kleiner."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-da-was-ein",
     "pu3-da-spur-mc",
     "pu3-da-drohne-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Pfeile auf der Bahn",
    "text": "**Ein Spielzeugzug fährt im Kreis, der Tacho zeigt immer dasselbe.** Wie sehen die Pfeile an den vier Stellen aus?\n\n[[Bild pu-da-kreis]]\n\n[[Klick]]\n\n| | Was bleibt gleich? |\n| Länge der Pfeile | [[+]] gleich, das Tempo ändert sich nicht |\n| Richtung der Pfeile | [[+]] ändert sich dauernd |\n\n[[Klick]]\n\n> In einer Kurve ändert sich die **Geschwindigkeit**, auch wenn das **Tempo** gleich bleibt."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-da-kurve-mc",
     "pu3-da-pfeil-luecke",
     "pu3-da-weg-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Tempo | wie schnell |\n> | Geschwin­digkeit | wie schnell und wohin |\n> | Pfeil | Länge = Tempo, Spitze = Richtung |\n> | Punktspur | großer Abstand = schnell |\n> | Kurve | Die Geschwin­digkeit ändert sich immer. |\n\n**Rückblick:** Bei den Motorrädern war B richtig: gleiches Tempo, aber verschiedene Geschwindigkeiten. Wie würdest du die beiden Pfeile zeichnen?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-da-st-mc",
     "pu3-da-st-spur-mc",
     "pu3-da-st-wind-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-darstellen-l",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Bewegungen darstellen",
  "beschr": "Mit der Drohne ein Paket liefern, Tempo und Geschwindigkeit unterscheiden, Punktspuren lesen und selbst machen. Mit dem Spiel „Drohnenpost“. Etwa 180 Minuten.",
  "thema": "Bewegungen",
  "leicht": "v-pu3-darstellen",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** „Tempo“ und „Geschwindigkeit“ bedeuten im Alltag dasselbe. In der Physik gehört zur Geschwindigkeit die Richtung. Immer mit der Hand zeigen lassen.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 4 und 6.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Drohnenpost, Tempo und Geschwin­digkeit | 20 |\n| Punktspuren | 15 |\n| Eigene Punktspur | 45 |\n| Zug im Kreis | 15 |\n| Üben | 40 |\n\n**Material je Gruppe:** Ball oder Spielzeugauto, schiefes Brett, Kreide, Maßband. Oder ein Tablet der Schule (Aufnahme mit Einzelbildern), ein Blatt Folie, Folienstift.\n\n**Das glauben viele:** „Mehr Punkte heißt schneller.“ Mehr Punkte heißt nur: länger unterwegs. Auf den Abstand achten.\n\n**Hintergrund:** Der Lehrplan verlangt zweidimensionale Bewegungen und digitale Werkzeuge. Für die Videoauswertung gibt es freie Programme. Die Variante mit Kreide und Klatschen zeigt dasselbe Prinzip und geht ohne Gerät.\n\n**Berufe:** Lotsendienst in der Flugsicherung, Drohnenvermessung, Spieleentwicklung.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Zwei Motorräder fahren aneinander vorbei. Beide Tachos zeigen 80 km/h. Haben sie dieselbe Geschwindigkeit?**\n\n| | Ich glaube |\n| A | Ja, beide Tachos zeigen dasselbe. |\n| B | Nein, sie fahren in verschiedene Richtungen. |\n| C | Das kommt auf die Farbe an. |\n| D | Nein, das schwerere ist schneller. |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| das Tempo | wie schnell |\n| die Richtung | wohin |\n| die Geschwindig­keit | wie schnell und wohin |\n| die Spur | was hinten übrig bleibt, zum Beispiel Punkte |"
   },
   {
    "typ": "text",
    "titel": "Drohnenpost",
    "text": "**Die Drohne bringt ein Paket zum roten Haus.** Wohin soll sie fliegen? Wie schnell?\n\n[[Animation pudrohne]]\n\n[[Klick]]\n\n> **Tempo:** wie schnell\n> **Geschwindigkeit:** wie schnell **und wohin**\n> Man zeichnet einen **Pfeil**: Länge = Tempo, Spitze = Richtung."
   },
   {
    "typ": "text",
    "titel": "Punktspuren lesen",
    "text": "**Die Drohne macht jede Sekunde einen Punkt.** Was verraten die Punkte?\n\n[[Animation pustrobo]]\n\n[[Klick]]\n\n| Der Abstand | Die Drohne fliegt |\n| bleibt gleich | [[+]] gleich schnell |\n| wird größer | [[+]] immer schneller |\n| wird kleiner | [[+]] immer langsamer |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Mach deine eigene Punktspur",
    "text": "**Wird ein Ball auf einer Rampe schneller?** Macht selbst eine Punktspur.\n\n| | So geht es |\n| 1 | Eine Person klatscht jede Sekunde. |\n| 2 | Bei jedem Klatschen: Macht einen Strich, wo der Ball ist. |\n| 3 | Messt die Abstände. |\n\n[[Klick]]\n\n| | 1. Sekunde | 2. Sekunde | 3. Sekunde |\n| Weg in cm | | | |\n\n[[Klick]]\n\nErgänzt: „Die Abstände werden immer … Der Ball wird immer …“\n\n[[Klick]]\n\nDie Abstände werden immer **größer**. Der Ball wird immer **schneller**."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-da-was-ein-l",
     "pu3-da-spur-mc-l",
     "pu3-da-drohne-tab-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Pfeile auf der Bahn",
    "text": "**Ein Spielzeugzug fährt im Kreis. Der Tacho zeigt immer dasselbe.** Schau auf die Pfeile.\n\n[[Bild pu-da-kreis]]\n\n[[Klick]]\n\n| Die Pfeile | |\n| Länge | [[+]] immer gleich |\n| Richtung | [[+]] ändert sich |\n\n[[Klick]]\n\n> In einer Kurve ändert sich die **Geschwindigkeit**, auch wenn das **Tempo** gleich bleibt."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-da-kurve-mc-l",
     "pu3-da-pfeil-luecke-l",
     "pu3-da-weg-tab-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Tempo | wie schnell |\n> | Geschwindig­keit | wie schnell und wohin |\n> | Pfeil | Länge = Tempo, Spitze = Richtung |\n> | Punktspur | großer Abstand = schnell |\n\n**Rückblick:** Bei den Motorrädern war B richtig. Zeichne zwei gleich lange Pfeile: einen nach links, einen nach rechts."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-da-st-mc-l",
     "pu3-da-st-spur-mc-l",
     "pu3-da-st-wind-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-aendern",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Was Geschwindigkeit ändert",
  "beschr": "Eine Murmel ablenken, den Stoß in Zeitlupe vorhersagen, Einkaufswagen anschieben. Kraft, Zeit und Masse mit Je-desto-Sätzen. Etwa 200 Minuten.",
  "thema": "Bewegungen",
  "lehr": "**Zeit:** 4 Stunden. Kernweg: Schritte 1 bis 3 und 5.\n\n| Ablauf | Minuten |\n| Abstimmen und zeichnen | 10 |\n| Murmel anblasen | 35 |\n| Stoß in Zeitlupe, Merksatz | 20 |\n| Einkaufswagen | 20 |\n| Alltag erklären | 15 |\n| Üben | 40 |\n\n**Material je Gruppe:** Murmel, Strohhalm, Klebeband, Lineal als Startrampe, Schachtel zum Fangen.\n\n**Das glauben viele:** „Der Ball fliegt dorthin, wohin ich trete.“ „Ohne Kraft bleibt alles stehen.“ Im Alltag wirkt immer Reibung, darum scheint der zweite Satz zu stimmen. Gute Gegenbeispiele: Eisstock, Luftkissentisch.\n\n**Hintergrund:** Das ist die Newton'sche Bewegungsgleichung in der Form „Kraft mal Zeit ist Masse mal Zusatzgeschwindigkeit“. Der Lehrplan verlangt sie nur mit Je-desto-Sätzen, darum wird hier nicht gerechnet. Der zweidimensionale Zugang mit dem Stoß von der Seite beugt der Verwechslung von Kraft und Geschwindigkeit vor.\n\n**Berufe:** Fahrzeugtechnik, Sportwissenschaft, Unfallforschung.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Ein Ball rollt geradeaus. Du kickst ihn kurz genau von der Seite. Wie rollt er danach?**\n\n| | Meine Vermu­tung |\n| A | genau in die Richtung, in die ich gekickt habe |\n| B | schräg weiter |\n| C | einen Bogen und dann wieder geradeaus wie vorher |\n| D | gar nicht mehr |\n\nZeichne deine Vermutung ins Heft: Ball, Stoß und die Spur danach."
   },
   {
    "typ": "text",
    "titel": "Probier es mit einer Murmel",
    "text": "**Lasst eine Murmel über den Tisch rollen und blast sie mit einem Strohhalm von der Seite an.**\n\n| Zu zweit | |\n| 1 | Klebt mit Klebeband eine gerade Startlinie. |\n| 2 | Blast immer an derselben Stelle und quer zur Bahn. |\n| 3 | Markiert, wo die Murmel vom Tisch rollt. Fangt sie mit einer Schachtel. |\n\n[[Klick]]\n\nWas ändert sich, wenn ihr stärker blast?\n\n[[Klick]]\n\nDie Murmel wird stärker abgelenkt.\n\nWas ändert sich, wenn die Murmel schneller rollt?\n\n[[Klick]]\n\nSie wird weniger abgelenkt."
   },
   {
    "typ": "text",
    "titel": "Der Stoß in Zeitlupe",
    "text": "**Von der Seite, von hinten, von vorne oder gar nicht.** Zeig jedes Mal zuerst mit dem Finger, wie die Kugel weiterrollt.\n\n[[Animation pustoss]]\n\n[[Klick]]\n\nDie Kugel vergisst ihre alte Geschwindigkeit nicht. Der Stoß gibt ihr eine **Zusatzgeschwindigkeit** dazu.\n\n[[Klick]]\n\n> ~ alte Geschwindigkeit + Zusatzgeschwindigkeit = neue Geschwindigkeit\n> Ohne Einwirkung von außen bleibt die Geschwindigkeit **gleich**: gleiches Tempo, gleiche Richtung.\n\n[[Klick]]\n\n| Die Kraft wirkt | Das passiert |\n| von hinten | [[+]] schneller |\n| von vorne | [[+]] langsamer |\n| von der Seite | [[+]] andere Richtung |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-ae-was-zuord",
     "pu3-ae-elfer-mc",
     "pu3-ae-ohne-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Wie viel ändert sich?",
    "text": "**Mia schiebt Einkaufswagen an.** Wovon hängt ab, wie schnell der Wagen wird? Ändert immer nur einen Regler.\n\n[[Animation puwagen]]\n\n[[Klick]]\n\n| Je … | desto … |\n| größer die Kraft | [[+]] größer die Zusatzgeschwindigkeit |\n| länger die Kraft wirkt | [[+]] größer die Zusatzgeschwindigkeit |\n| größer die Masse | [[+]] kleiner die Zusatzgeschwindigkeit |\n\n[[Klick]]\n\n> **Kraft mal Zeit** bewirkt **Masse mal Zusatzgeschwindigkeit**.\n> In Worten: Stark und lang schieben bringt viel. Ein voller Wagen ist schwerer in Fahrt zu bringen und **schwerer zu bremsen**."
   },
   {
    "typ": "text",
    "titel": "Wo steckt das im Alltag?",
    "text": "**Erkläre jedes Beispiel mit Kraft, Zeit oder Masse.** Überleg zu zweit, dann deck auf.\n\n| | [[?]] Erklä­rung |\n| Beim Handball holt man weit aus. | [[?]] Die Kraft wirkt länger, der Ball wird schneller. |\n| Beim Fangen geht man mit den Händen zurück. | [[?]] Das Bremsen dauert länger, die Kraft ist kleiner. |\n| Ein Lkw braucht einen längeren Bremsweg. | [[?]] Er hat viel mehr Masse. |\n| Auf Glatteis kommt man nicht um die Kurve. | [[?]] Es fehlt die Kraft von der Seite. |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-ae-je-luecke",
     "pu3-ae-matte-mc",
     "pu3-ae-wagen-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | ohne Kraft | nichts ändert sich |\n> | mit Kraft | neue Geschwin­digkeit = alte + Zusatz |\n> | mehr Kraft, mehr Zeit | größere Änderung |\n> | mehr Masse | kleinere Änderung |\n\n**Rückblick:** Beim Kick von der Seite war B richtig. Vergleiche mit deiner Zeichnung im Heft. Warum kann A nicht stimmen?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-ae-st-mc",
     "pu3-ae-st-weltall-mc",
     "pu3-ae-st-helm-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-aendern-l",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Was Geschwindigkeit ändert",
  "beschr": "Eine Murmel ablenken, den Stoß in Zeitlupe vorhersagen, Einkaufswagen anschieben. Kraft, Zeit und Masse mit Je-desto-Sätzen. Etwa 200 Minuten.",
  "thema": "Bewegungen",
  "leicht": "v-pu3-aendern",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Viele glauben, der Ball vergisst beim Kick seine alte Bewegung. Die Murmel zeigt das Gegenteil, darum zuerst probieren und erst dann reden.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 4 Stunden. Kernweg: Schritte 1 bis 3 und 5.\n\n| Ablauf | Minuten |\n| Abstimmen und zeichnen | 10 |\n| Murmel anblasen | 35 |\n| Stoß in Zeitlupe, Merksatz | 20 |\n| Einkaufswagen | 20 |\n| Alltag erklären | 15 |\n| Üben | 40 |\n\n**Material je Gruppe:** Murmel, Strohhalm, Klebeband, Lineal als Startrampe, Schachtel zum Fangen.\n\n**Das glauben viele:** „Der Ball fliegt dorthin, wohin ich trete.“ „Ohne Kraft bleibt alles stehen.“ Im Alltag wirkt immer Reibung, darum scheint der zweite Satz zu stimmen. Gute Gegenbeispiele: Eisstock, Luftkissentisch.\n\n**Hintergrund:** Das ist die Newton'sche Bewegungsgleichung in der Form „Kraft mal Zeit ist Masse mal Zusatzgeschwindigkeit“. Der Lehrplan verlangt sie nur mit Je-desto-Sätzen, darum wird hier nicht gerechnet. Der zweidimensionale Zugang mit dem Stoß von der Seite beugt der Verwechslung von Kraft und Geschwindigkeit vor.\n\n**Berufe:** Fahrzeugtechnik, Sportwissenschaft, Unfallforschung.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Ein Ball rollt geradeaus. Du kickst ihn kurz genau von der Seite. Wie rollt er danach?**\n\n| | Ich glaube |\n| A | genau in die Richtung, in die ich kicke |\n| B | schräg weiter |\n| C | einen Bogen, dann wieder geradeaus wie vorher |\n| D | gar nicht mehr |\n\nZeichne: den Ball, den Kick und die Spur danach.\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| der Stoß | ein kurzer Schubs |\n| die Kraft | zieht oder drückt |\n| die Masse | wie viel Kilogramm etwas hat |\n| die Zusatz­geschwindigkeit | das Tempo, das dazukommt |"
   },
   {
    "typ": "text",
    "titel": "Probier es mit einer Murmel",
    "text": "**Lasst eine Murmel über den Tisch rollen. Blast sie mit einem Strohhalm von der Seite an.**\n\n| | So geht es |\n| 1 | Eine Person rollt die Murmel. |\n| 2 | Die andere bläst von der Seite. |\n| 3 | Wohin rollt die Murmel? Fangt sie mit einer Schachtel. |\n\n[[Klick]]\n\nWas passiert, wenn ihr stärker blast?\n\n[[Klick]]\n\nDie Murmel wird stärker abgelenkt."
   },
   {
    "typ": "text",
    "titel": "Der Stoß in Zeitlupe",
    "text": "**Ein Stoß von der Seite, von hinten oder von vorne.** Zeig zuerst mit dem Finger, wie die Kugel weiterrollt.\n\n[[Animation pustoss]]\n\n[[Klick]]\n\n| Der Stoß kommt | Die Kugel wird |\n| von hinten | [[+]] schneller |\n| von vorne | [[+]] langsamer |\n| von der Seite | [[+]] abgelenkt |\n\n[[Klick]]\n\n> ~ alte Geschwindigkeit + Zusatzgeschwindigkeit = neue Geschwindigkeit\n> Ohne Kraft bleibt alles **gleich**: gleiches Tempo, gleiche Richtung."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-ae-was-zuord-l",
     "pu3-ae-elfer-mc-l",
     "pu3-ae-ohne-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Wie viel ändert sich?",
    "text": "**Mia schiebt einen Einkaufswagen an.** Wann wird er schnell? Ändert immer nur einen Regler.\n\n[[Animation puwagen]]\n\n[[Klick]]\n\n| Mia schiebt | Der Wagen wird |\n| stärker | [[+]] schneller |\n| länger | [[+]] schneller |\n| einen vollen Wagen | [[+]] nicht so schnell |\n\n[[Klick]]\n\n> Stark und lang schieben bringt viel. Ein voller Wagen ist schwerer in Fahrt zu bringen und **schwerer zu bremsen**."
   },
   {
    "typ": "text",
    "titel": "Wo steckt das im Alltag?",
    "text": "**Warum ist das so?** Überlegt zu zweit, dann deckt auf.\n\n| | [[?]] Darum |\n| Ein Lkw braucht lange zum Bremsen. | [[?]] Er hat viel Masse. |\n| Beim Werfen holt man weit aus. | [[?]] Die Kraft wirkt länger. |\n| Auf Eis kommt man nicht um die Kurve. | [[?]] Die Kraft von der Seite fehlt. |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-ae-je-luecke-l",
     "pu3-ae-matte-mc-l",
     "pu3-ae-wagen-tab-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | ohne Kraft | nichts ändert sich |\n> | mit Kraft | neue Geschwin­digkeit = alte + Zusatz |\n> | mehr Kraft, mehr Zeit | größere Änderung |\n> | mehr Masse | kleinere Änderung |\n\n**Rückblick:** Beim Kick war B richtig. Der Ball rollt noch geradeaus, und der Kick kommt dazu. Vergleiche mit deiner Zeichnung."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-ae-st-mc-l",
     "pu3-ae-st-weltall-mc-l",
     "pu3-ae-st-helm-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-kraefte",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Kräfte im Alltag",
  "beschr": "Sechs Kräfte erkennen, mit der Feder messen, eine Gummiringwaage bauen und Kisten über Eis und Teppich ziehen. Mit dem Spiel „Welche Kraft?“. Etwa 200 Minuten.",
  "thema": "Kräfte",
  "lehr": "**Zeit:** 4 Stunden. Kernweg: Schritte 1 bis 3 und 6.\n\n| Ablauf | Minuten |\n| Abstimmen, Kräfte-Quiz | 20 |\n| Feder und Newton | 20 |\n| Gummiringwaage | 40 |\n| Reibung | 20 |\n| Welt ohne Reibung | 15 |\n| Üben | 40 |\n\n**Material je Gruppe:** Gummiring, Plastikbecher, Schnur, Lineal, zehn gleiche Münzen, Radiergummi. Für die ganze Klasse: Kraftmesser, Holzklotz, verschiedene Unterlagen.\n\n**Das glauben viele:** „Am Mond gibt es keine Schwerkraft.“ „Masse und Gewicht sind dasselbe.“ „Kraft steckt in einem Körper.“ Besser: Eine Kraft wirkt immer **zwischen** zwei Dingen. Das kommt im nächsten Lernpfad.\n\n**Hintergrund:** Im Alltag sagen wir „Gewicht“ und meinen Kilogramm. Eine Balkenwaage vergleicht Massen und zeigt am Mond dasselbe wie auf der Erde. Ein Gummiring dehnt sich nicht so gleichmäßig wie eine Feder. Das darf beim Diagramm auffallen.\n\n**Berufe:** Orthopädietechnik, Schitechnik, Reifenentwicklung.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Eine Astronautin wiegt auf der Erde 60 kg. Was ändert sich, wenn sie auf dem Mond steht?**\n\n| | Meine Vermu­tung |\n| A | Sie hat weniger Masse und wird leichter angezogen. |\n| B | Ihre Masse bleibt gleich, aber sie wird schwächer angezogen. |\n| C | Es ändert sich nichts. |\n| D | Sie schwebt, denn auf dem Mond gibt es keine Schwerkraft. |\n\nSchreib deinen Buchstaben ins Heft."
   },
   {
    "typ": "text",
    "titel": "Welche Kraft ist das?",
    "text": "**Kräfte sieht man nicht. Man erkennt sie an ihrer Wirkung:** Etwas wird schneller, langsamer, ändert die Richtung oder wird verformt. Sechs Bilder, rate mit.\n\n[[Animation pukraftquiz]]\n\n[[Klick]]\n\n| Kraft | Woher kommt sie? |\n| Gewichts­kraft | [[+]] Die Erde zieht alles an. |\n| Reibung | [[+]] Zwei Oberflächen berühren einander. |\n| Federkraft | [[+]] Etwas Gespanntes will in seine alte Form zurück. |\n| Magnetkraft | [[+]] Magnete ziehen Eisen an. |\n| elektrische Kraft | [[+]] Geladene Dinge ziehen an oder stoßen ab. |\n| Auftrieb | [[+]] Wasser oder Luft drückt von unten. |"
   },
   {
    "typ": "text",
    "titel": "Gewicht: eine Feder misst mit",
    "text": "**Häng eine Tafel Schokolade nach der anderen an die Feder.** Wie weit wird sie bei vier Tafeln gedehnt? Schätz, bevor du schiebst.\n\n[[Animation pufeder]]\n\n[[Klick]]\n\n> Kräfte misst man in **Newton** (N), mit einem **Kraftmesser**.\n> 100 g werden auf der Erde mit ungefähr **1 N** angezogen, 1 kg mit **10 N**.\n\n[[Klick]]\n\n| | Erde | Mond |\n| Masse der Schokolade | 600 g | [[+]] 600 g |\n| Gewichts­kraft | 6 N | [[+]] 1 N |\n\n[[Klick]]\n\n> **Masse** (in kg): wie viel Stoff da ist. Sie ist überall gleich.\n> **Gewichtskraft** (in N): wie stark man angezogen wird. Sie hängt vom Ort ab."
   },
   {
    "typ": "text",
    "titel": "Bau eine Gummiringwaage",
    "text": "**Aus einem Gummiring, einem Becher und einem Lineal wird eine Waage.**\n\n| | So geht es |\n| 1 | Hängt den Becher mit einer Schnur an den Gummiring. |\n| 2 | Haltet das Lineal daneben und merkt euch, wo der Rand des leeren Bechers steht. |\n| 3 | Legt Münzen hinein: eine, zwei, drei … und notiert die Dehnung. |\n\n[[Klick]]\n\n| Münzen | 1 | 2 | 3 | 4 |\n| Dehnung in mm | | | | |\n\n[[Klick]]\n\n**Jetzt misst die Waage:** Legt einen Radiergummi hinein. Wie viele Münzen wiegt er?"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-kr-kraft-ein",
     "pu3-kr-gewicht-tab",
     "pu3-kr-masse-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Reibung: manchmal lästig, manchmal lebenswichtig",
    "text": "**Tom zieht eine Kiste über Eis, Holz und Teppich. Wo muss er am stärksten ziehen?** Und was ändert sich, wenn Bücher darauf liegen?\n\n[[Animation pureib]]\n\n[[Klick]]\n\n> Die Reibung ist größer, wenn die Flächen **rauer** sind und **stärker aneinandergedrückt** werden.\n\n[[Klick]]\n\n| Hier will man viel Reibung | Hier will man wenig Reibung |\n| [[+]] Schuhsohle | [[+]] Schi auf Schnee |\n| [[+]] Fahrradbremse | [[+]] Radlager |\n| [[+]] Autoreifen | [[+]] Rutsche |"
   },
   {
    "typ": "text",
    "titel": "Ohne Reibung: eine verrückte Welt",
    "text": "**Stell dir vor, ab morgen gibt es keine Reibung mehr.** Was würde in der Früh passieren? Schreibt zu zweit fünf Sätze.\n\n[[Klick]]\n\n| | [[?]] Ohne Reibung … |\n| Aufstehen | [[?]] Die Füße rutschen am Boden weg. |\n| Anziehen | [[?]] Jeder Knoten geht von selbst auf. |\n| Frühstück | [[?]] Das Brot rutscht aus der Hand. |\n| Schulweg | [[?]] Der Bus fährt nicht an und kann nicht bremsen. |\n| Schreiben | [[?]] Der Bleistift hinterlässt keine Spur. |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-kr-reib-mc",
     "pu3-kr-zug-tab",
     "pu3-kr-rad-ein"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Kraft | ändert die Bewegung oder die Form |\n> | Einheit | Newton (N), rund 1 N für 100 g |\n> | Masse | überall gleich, in kg |\n> | Gewichts­kraft | am Mond nur ein Sechstel |\n> | Reibung | rau und fest gedrückt: groß |\n\n**Rückblick:** Bei der Astronautin war B richtig. Auf einer Federwaage würde auf dem Mond weniger stehen. Was zeigt eine Balkenwaage mit Gewichtsstücken?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-kr-st-mond-mc",
     "pu3-kr-st-mc",
     "pu3-kr-st-feder-tab"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-kraefte-l",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Kräfte im Alltag",
  "beschr": "Sechs Kräfte erkennen, mit der Feder messen, eine Gummiringwaage bauen und Kisten über Eis und Teppich ziehen. Mit dem Spiel „Welche Kraft?“. Etwa 200 Minuten.",
  "thema": "Kräfte",
  "leicht": "v-pu3-kraefte",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Im Alltag sagt man „Ich wiege 60 Kilo“. Das ist die Masse. Beides nebeneinander hinschreiben: kg für die Masse, N für die Kraft.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 4 Stunden. Kernweg: Schritte 1 bis 3 und 6.\n\n| Ablauf | Minuten |\n| Abstimmen, Kräfte-Quiz | 20 |\n| Feder und Newton | 20 |\n| Gummiringwaage | 40 |\n| Reibung | 20 |\n| Welt ohne Reibung | 15 |\n| Üben | 40 |\n\n**Material je Gruppe:** Gummiring, Plastikbecher, Schnur, Lineal, zehn gleiche Münzen, Radiergummi. Für die ganze Klasse: Kraftmesser, Holzklotz, verschiedene Unterlagen.\n\n**Das glauben viele:** „Am Mond gibt es keine Schwerkraft.“ „Masse und Gewicht sind dasselbe.“ „Kraft steckt in einem Körper.“ Besser: Eine Kraft wirkt immer **zwischen** zwei Dingen. Das kommt im nächsten Lernpfad.\n\n**Hintergrund:** Im Alltag sagen wir „Gewicht“ und meinen Kilogramm. Eine Balkenwaage vergleicht Massen und zeigt am Mond dasselbe wie auf der Erde. Ein Gummiring dehnt sich nicht so gleichmäßig wie eine Feder. Das darf beim Diagramm auffallen.\n\n**Berufe:** Orthopädietechnik, Schitechnik, Reifenentwicklung.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Eine Astronautin hat auf der Erde 60 kg. Was ändert sich auf dem Mond?**\n\n| | Ich glaube |\n| A | Sie hat weniger Masse. |\n| B | Ihre Masse bleibt gleich, aber sie wird schwächer angezogen. |\n| C | Es ändert sich nichts. |\n| D | Sie schwebt. |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| die Masse | wie viel Stoff da ist, in Kilogramm |\n| die Gewichts­kraft | wie stark man angezogen wird, in Newton |\n| dehnen | lang ziehen |\n| rau | nicht glatt, wie Sandpapier |"
   },
   {
    "typ": "text",
    "titel": "Welche Kraft ist das?",
    "text": "**Kräfte sieht man nicht. Man sieht nur, was sie machen.** Sechs Bilder, rate mit.\n\n[[Animation pukraftquiz]]\n\n[[Klick]]\n\n| Kraft | Beispiel |\n| Gewichts­kraft | [[+]] Der Apfel fällt. |\n| Reibung | [[+]] Die Bremse bremst. |\n| Federkraft | [[+]] Der Gummiring zieht. |\n| Magnetkraft | [[+]] Der Magnet hält am Kühlschrank. |\n| elektrische Kraft | [[+]] Der geriebene Ballon klebt an der Wand. |\n| Auftrieb | [[+]] Der Ball schwimmt. |"
   },
   {
    "typ": "text",
    "titel": "Gewicht: eine Feder misst mit",
    "text": "**Häng Schokolade an die Feder.** Wie lang wird sie bei vier Tafeln? Schätz zuerst.\n\n[[Animation pufeder]]\n\n[[Klick]]\n\n> Kräfte misst man in **Newton** (N).\n> 100 g zieht die Erde mit **1 N** an, 1 kg mit **10 N**.\n\n[[Klick]]\n\n| 600 g Schokolade | Erde | Mond |\n| Masse | 600 g | [[+]] 600 g |\n| Gewichts­kraft | 6 N | [[+]] 1 N |\n\n[[Klick]]\n\n> Die **Masse** ist überall gleich.\n> Die **Gewichtskraft** ist auf dem Mond kleiner."
   },
   {
    "typ": "text",
    "titel": "Bau eine Gummiringwaage",
    "text": "**Baut eine Waage aus einem Gummiring, einem Becher und einem Lineal.**\n\n| | So geht es |\n| 1 | Hängt den Becher mit einer Schnur an den Gummiring. |\n| 2 | Haltet das Lineal daneben. Wo ist der Rand vom Becher? |\n| 3 | Legt Münzen hinein. Wie weit geht der Becher nach unten? |\n\n[[Klick]]\n\n| Münzen | 1 | 2 | 3 |\n| Dehnung in mm | | | |\n\n[[Klick]]\n\nErgänzt: „Je mehr Münzen, desto … der Gummiring.“"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-kr-kraft-ein-l",
     "pu3-kr-gewicht-tab-l",
     "pu3-kr-masse-luecke-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Reibung: manchmal lästig, manchmal lebenswichtig",
    "text": "**Tom zieht eine Kiste über Eis, Holz und Teppich. Wo muss er am stärksten ziehen?**\n\n[[Animation pureib]]\n\n[[Klick]]\n\n> Die Reibung ist größer, wenn die Flächen **rauer** sind und **stärker aneinandergedrückt** werden.\n\n[[Klick]]\n\n| Hier brauche ich | Reibung |\n| Schuhsohle | [[+]] viel |\n| Fahrradbremse | [[+]] viel |\n| Schi auf Schnee | [[+]] wenig |\n| Rutsche | [[+]] wenig |"
   },
   {
    "typ": "text",
    "titel": "Ohne Reibung: eine verrückte Welt",
    "text": "**Stell dir vor: Ab morgen gibt es keine Reibung mehr.** Was passiert in der Früh?\n\n[[Klick]]\n\n| | [[?]] Ohne Reibung |\n| Aufstehen | [[?]] Die Füße rutschen weg. |\n| Schuhe binden | [[?]] Der Knoten geht auf. |\n| Essen | [[?]] Das Brot rutscht aus der Hand. |\n| Schreiben | [[?]] Der Bleistift schreibt nicht. |\n\n[[Klick]]\n\nErfinde noch einen Satz: „Ohne Reibung …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-kr-reib-mc-l",
     "pu3-kr-zug-tab-l",
     "pu3-kr-rad-ein-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Kraft | ändert die Bewegung oder die Form |\n> | Einheit | Newton (N), rund 1 N für 100 g |\n> | Masse | überall gleich, in kg |\n> | Gewichts­kraft | am Mond nur ein Sechstel |\n> | Reibung | rau und fest gedrückt: groß |\n\n**Rückblick:** Bei der Astronautin war B richtig. Ergänze: „Auf dem Mond ist die Masse …, aber die Gewichtskraft ist …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-kr-st-mond-mc-l",
     "pu3-kr-st-mc-l",
     "pu3-kr-st-feder-tab-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-gegenkraft",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Kraft und Gegenkraft",
  "beschr": "Zwei Boote mit einem Seil, zwei Federwaagen, eine Ballonrakete: Kräfte treten immer zu zweit auf. Mit dem Spiel „Such die Gegenkraft“. Etwa 170 Minuten.",
  "thema": "Kräfte",
  "lehr": "**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3 und 5.\n\n| Ablauf | Minuten |\n| Abstimmen | 10 |\n| Zwei Boote, Merksatz | 20 |\n| Zwei Federwaagen | 20 |\n| Such die Gegenkraft | 15 |\n| Ballonrakete | 40 |\n| Warum heben sie sich nicht auf? | 15 |\n| Üben | 30 |\n\n**Material je Gruppe:** zwei Kraftmesser, lange Schnur, Strohhalm, Luftballon, Klebeband. Schön für die ganze Klasse: zwei Rollbretter oder Drehsessel mit Rollen und ein Seil.\n\n**Das glauben viele:** „Der Stärkere zieht stärker.“ „Bei einem Zusammenstoß drückt der Lkw stärker auf das Auto als das Auto auf den Lkw.“ Die Kräfte sind gleich groß, die Folgen sind verschieden, weil die Massen verschieden sind.\n\n**Hintergrund:** Das ist das Wechselwirkungsgesetz, das im Lehrplan ausdrücklich steht. Gewichtskraft und die Kraft des Bodens auf ein liegendes Buch sind **kein** solches Paar, denn beide wirken auf das Buch.\n\n**Sicherheit:** Auf Rollbrettern sitzen, nicht stehen. Helm empfohlen.\n\n**Berufe:** Raumfahrttechnik, Schiffbau, Sportwissenschaft.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Zwei gleiche Boote, dazwischen ein Seil. Tom hält sein Ende nur fest, Mia zieht. Was passiert?**\n\n| | Meine Vermu­tung |\n| A | Nur Toms Boot bewegt sich zu Mia. |\n| B | Nur Mias Boot bewegt sich zu Tom. |\n| C | Beide Boote bewegen sich aufeinander zu. |\n| D | Kein Boot bewegt sich, denn Mia sitzt selbst im Boot. |\n\nSpielt es mit den Händen nach, bevor ihr abstimmt."
   },
   {
    "typ": "text",
    "titel": "Zwei Boote, ein Seil",
    "text": "**Jetzt ziehen sie wirklich.** Probiert alle vier Fälle aus und sagt jedes Mal zuerst, was passiert.\n\n[[Animation puboote]]\n\n[[Klick]]\n\n| Wer zieht? | Welches Boot bewegt sich? |\n| nur Mia | [[+]] beide, gleich weit |\n| nur Tom | [[+]] beide, gleich weit |\n| Tom hat Steine im Boot | [[+]] beide, aber Toms Boot weniger weit |\n\n[[Klick]]\n\n> **Kräfte treten immer zu zweit auf.** Zieht Mia an Tom, dann zieht Tom gleich stark an Mia.\n> Kraft und Gegenkraft sind **gleich groß** und zeigen in **entgegengesetzte Richtungen**."
   },
   {
    "typ": "text",
    "titel": "Forschen: Zwei Federwaagen",
    "text": "**Hängt zwei Kraftmesser ineinander und zieht.** Zeigt einer mehr als der andere, wenn nur eine Person zieht?\n\n| | linker Kraft­messer | rechter Kraft­messer |\n| nur links ziehen | | |\n| nur rechts ziehen | | |\n| beide ziehen | | |\n\n[[Klick]]\n\n**Ergebnis:** Beide zeigen immer **dasselbe**, egal wer zieht.\n\n[[Klick]]\n\n**Ohne Kraftmesser:** Zwei gleiche Gummiringe ineinanderhängen und ziehen. Beide werden immer gleich lang."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-gk-tauzieh-mc",
     "pu3-gk-paar-zuord",
     "pu3-gk-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Such die Gegenkraft",
    "text": "**Schwimmen, Gehen, Fliegen: Ohne Gegenkraft kommt man nicht vom Fleck.** Fünf Bilder.\n\n[[Animation pugegen]]\n\n[[Klick]]\n\n> Um voranzukommen, drückt man etwas **nach hinten**: den Boden, das Wasser oder Gas.\n> Die Gegenkraft schiebt uns **nach vorne**."
   },
   {
    "typ": "text",
    "titel": "Versuch: Die Ballonrakete",
    "text": "**Ein Luftballon fährt an einer Schnur quer durch die Klasse.**\n\n| | So geht es |\n| 1 | Fädelt eine lange Schnur durch einen Strohhalm und spannt sie quer durch den Raum. |\n| 2 | Blast einen Luftballon auf und haltet ihn zu. |\n| 3 | Klebt ihn mit Klebeband an den Strohhalm und lasst los. |\n\n[[Klick]]\n\n**Wettbewerb:** Welche Gruppe kommt am weitesten? Ändert immer nur eine Sache: wie viel Luft, wie lang der Ballon, wie straff die Schnur.\n\n[[Klick]]\n\nErklärt den Flug mit den Wörtern **Kraft** und **Gegenkraft**:\n\n[[Klick]]\n\nDer Ballon drückt die Luft nach hinten. Die Luft drückt den Ballon gleich stark nach vorne."
   },
   {
    "typ": "text",
    "titel": "Warum heben sie sich nicht auf?",
    "text": "**Wenn beide Kräfte gleich groß sind, müsste dann nicht alles stehen bleiben?** Diskutiert zu zweit.\n\n[[Klick]]\n\n| | wirkt auf |\n| Mia zieht an Tom | [[+]] Tom |\n| Tom zieht an Mia | [[+]] Mia |\n\n[[Klick]]\n\n> Kraft und Gegenkraft wirken auf **zwei verschiedene Körper**. Darum heben sie sich nicht auf.\n\n[[Klick]]\n\n**Und die Erde?** Springst du hoch, zieht dich die Erde herunter. Ziehst du auch die Erde an?\n\n[[Klick]]\n\nJa, gleich stark. Aber sie hat so viel Masse, dass man nichts davon merkt."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-gk-apfel-mc",
     "pu3-gk-eis-mc",
     "pu3-gk-wer-ein"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Kraft und Gegenkraft | immer gleich groß, entgegen­gesetzt |\n> | Sie wirken auf | zwei verschiedene Körper |\n> | Antrieb | nach hinten drücken, nach vorne kommen |\n> | verschiedene Massen | Der leichtere Körper wird schneller. |\n\n**Rückblick:** Bei den Booten war C richtig. Findest du heute auf dem Heimweg drei Beispiele für Kraft und Gegenkraft?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-gk-st-mc",
     "pu3-gk-st-rakete-mc",
     "pu3-gk-st-lkw-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-gegenkraft-l",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Kraft und Gegenkraft",
  "beschr": "Zwei Boote mit einem Seil, zwei Federwaagen, eine Ballonrakete: Kräfte treten immer zu zweit auf. Mit dem Spiel „Such die Gegenkraft“. Etwa 170 Minuten.",
  "thema": "Kräfte",
  "leicht": "v-pu3-gegenkraft",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** „Wer zieht, der bewegt den anderen“ ist die häufigste Vorstellung. Mit zwei Rollbrettern und einem Seil sieht man sofort, dass sich beide bewegen.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3 und 5.\n\n| Ablauf | Minuten |\n| Abstimmen | 10 |\n| Zwei Boote, Merksatz | 20 |\n| Zwei Federwaagen | 20 |\n| Such die Gegenkraft | 15 |\n| Ballonrakete | 40 |\n| Warum heben sie sich nicht auf? | 15 |\n| Üben | 30 |\n\n**Material je Gruppe:** zwei Kraftmesser, lange Schnur, Strohhalm, Luftballon, Klebeband. Schön für die ganze Klasse: zwei Rollbretter oder Drehsessel mit Rollen und ein Seil.\n\n**Das glauben viele:** „Der Stärkere zieht stärker.“ „Bei einem Zusammenstoß drückt der Lkw stärker auf das Auto als das Auto auf den Lkw.“ Die Kräfte sind gleich groß, die Folgen sind verschieden, weil die Massen verschieden sind.\n\n**Hintergrund:** Das ist das Wechselwirkungsgesetz, das im Lehrplan ausdrücklich steht. Gewichtskraft und die Kraft des Bodens auf ein liegendes Buch sind **kein** solches Paar, denn beide wirken auf das Buch.\n\n**Sicherheit:** Auf Rollbrettern sitzen, nicht stehen. Helm empfohlen.\n\n**Berufe:** Raumfahrttechnik, Schiffbau, Sportwissenschaft.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Zwei gleiche Boote, dazwischen ein Seil. Tom hält sein Ende nur fest. Mia zieht. Was passiert?**\n\n| | Ich glaube |\n| A | Nur Toms Boot bewegt sich. |\n| B | Nur Mias Boot bewegt sich. |\n| C | Beide Boote bewegen sich aufeinander zu. |\n| D | Kein Boot bewegt sich. |\n\nSpielt es zuerst mit den Händen nach.\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| die Gegenkraft | die Kraft, die zurückwirkt |\n| entgegen­gesetzt | genau in die andere Richtung |\n| sich abstoßen | sich wegdrücken |"
   },
   {
    "typ": "text",
    "titel": "Zwei Boote, ein Seil",
    "text": "**Jetzt ziehen sie wirklich.** Sag jedes Mal zuerst, was passiert.\n\n[[Animation puboote]]\n\n[[Klick]]\n\n| Wer zieht? | Was passiert? |\n| nur Mia | [[+]] Beide Boote bewegen sich. |\n| nur Tom | [[+]] Beide Boote bewegen sich. |\n\n[[Klick]]\n\n> **Kräfte treten immer zu zweit auf.**\n> Kraft und Gegenkraft sind **gleich groß** und zeigen in **entgegengesetzte Richtungen**."
   },
   {
    "typ": "text",
    "titel": "Forschen: Zwei Federwaagen",
    "text": "**Hängt zwei Kraftmesser ineinander und zieht.** Zeigt einer mehr als der andere?\n\n| Wer zieht? | linker Kraft­messer | rechter Kraft­messer |\n| nur links | | |\n| nur rechts | | |\n| beide | | |\n\n[[Klick]]\n\n**Ergebnis:** Beide zeigen immer **dasselbe**.\n\n[[Klick]]\n\n**Ohne Kraftmesser:** Nehmt zwei gleiche Gummiringe. Beide werden gleich lang."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-gk-tauzieh-mc-l",
     "pu3-gk-paar-zuord-l",
     "pu3-gk-luecke-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Such die Gegenkraft",
    "text": "**Beim Schwimmen drückst du das Wasser nach hinten. Was macht das Wasser?** Fünf Bilder.\n\n[[Animation pugegen]]\n\n[[Klick]]\n\n| | Das wird nach hinten gedrückt |\n| gehen | [[+]] der Boden |\n| schwimmen | [[+]] das Wasser |\n| Rakete | [[+]] das Gas |\n\n[[Klick]]\n\n> Man drückt etwas **nach hinten**. Die Gegenkraft schiebt uns **nach vorne**."
   },
   {
    "typ": "text",
    "titel": "Versuch: Die Ballonrakete",
    "text": "**Ein Luftballon fährt an einer Schnur durch die Klasse.**\n\n| | So geht es |\n| 1 | Fädelt eine lange Schnur durch einen Strohhalm. Spannt die Schnur. |\n| 2 | Blast einen Ballon auf und haltet ihn zu. |\n| 3 | Klebt ihn an den Strohhalm. Loslassen! |\n\n[[Klick]]\n\nErgänzt: „Der Ballon drückt die Luft nach … Die Luft drückt den Ballon nach …“\n\n[[Klick]]\n\nDer Ballon drückt die Luft nach **hinten**. Die Luft drückt den Ballon nach **vorne**."
   },
   {
    "typ": "text",
    "titel": "Warum heben sie sich nicht auf?",
    "text": "**Mia zieht an Tom. Tom zieht gleich stark an Mia. Warum bleibt nicht alles stehen?**\n\n[[Klick]]\n\n| | Wer spürt die Kraft? |\n| Mia zieht an Tom | [[+]] Tom |\n| Tom zieht an Mia | [[+]] Mia |\n\n[[Klick]]\n\n> Kraft und Gegenkraft wirken auf **zwei verschiedene Körper**. Darum heben sie sich nicht auf."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-gk-apfel-mc-l",
     "pu3-gk-eis-mc-l",
     "pu3-gk-wer-ein-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Kraft und Gegenkraft | immer gleich groß, entgegen­gesetzt |\n> | Sie wirken auf | zwei verschiedene Körper |\n> | Antrieb | nach hinten drücken, nach vorne kommen |\n\n**Rückblick:** Bei den Booten war C richtig. Zeig es mit einem Partner: Drückt die Handflächen gegeneinander. Wer spürt etwas?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-gk-st-mc-l",
     "pu3-gk-st-rakete-mc-l",
     "pu3-gk-st-lkw-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-verkehr",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Sicher unterwegs",
  "beschr": "Die eigene Reaktionszeit messen, den Anhalteweg mit und ohne Ablenkung vergleichen, Helm und Gurt verstehen. Mit dem fallenden Lineal. Etwa 180 Minuten.",
  "thema": "Kräfte",
  "lehr": "**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3, 5 und 6.\n\n| Ablauf | Minuten |\n| Abstimmen und abschreiten | 10 |\n| Reaktions­zeit messen | 30 |\n| Anhalte­weg | 25 |\n| Was macht den Weg länger? | 15 |\n| Helm und Gurt, Eierversuch | 30 |\n| Üben | 40 |\n\n**Material:** je Zweiergruppe ein 30-cm-Lineal. Für den Eierversuch: Eier, Sackerl, Schachtel, Zeitungspapier.\n\n**Das glauben viele:** „Doppelt so schnell heißt doppelt so langer Weg.“ „Mit dem Gurt kann man sich auch mit den Händen abstützen.“ Bei 50 km/h müsste man mehr als das Zwanzigfache seines Gewichts halten.\n\n**Hintergrund:** Die Faustformeln aus der Fahrschule: Reaktionsweg = Tempo durch 10 mal 3, Bremsweg = Tempo durch 10 mal Tempo durch 10. Bei einer Notbremsung ist der Bremsweg ungefähr halb so lang.\n\n**Fächer verbinden:** Verkehrs- und Mobilitätsbildung (fächerübergreifendes Thema), Mathematik, Bewegung und Sport.\n\n**Achtung:** In manchen Klassen gibt es Kinder mit Unfällen in der Familie. Keine Unfallbilder zeigen.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Mit 30 km/h braucht ein Auto etwa 18 m, bis es steht. Wie viel braucht es mit 60 km/h?**\n\n| | Meine Vermu­tung |\n| A | auch ungefähr 18 m |\n| B | ungefähr 25 m |\n| C | ungefähr 36 m, also das Doppelte |\n| D | ungefähr 54 m, also das Dreifache |\n\nSchreitet die Länge, die ihr gewählt habt, auf dem Gang ab."
   },
   {
    "typ": "text",
    "titel": "Wie schnell reagierst du?",
    "text": "**Ein Lineal fällt, du fängst es.** Je weniger Zentimeter, desto schneller warst du.\n\n| | So geht es |\n| 1 | Jemand hält das Lineal oben. Du hältst Daumen und Zeigefinger bei 0 cm offen. |\n| 2 | Es fällt ohne Vorwarnung. Du fängst es und liest ab. |\n| 3 | Macht fünf Versuche. |\n| 4 | Jetzt noch einmal: Dabei zählst du laut in Siebenerschritten. |\n\n[[Klick]]\n\n[[Animation pulineal]]\n\n[[Klick]]\n\n| gefangen bei | Zeit |\n| 5 cm | 0,1 s |\n| 11 cm | 0,15 s |\n| 20 cm | 0,2 s |\n| 31 cm | 0,25 s |\n\n[[Klick]]\n\n> Die **Reaktionszeit** ist die Zeit vom Sehen bis zum Handeln. Wer abgelenkt ist, reagiert **viel später**."
   },
   {
    "typ": "text",
    "titel": "Der Ball auf der Straße",
    "text": "**Ein Ball rollt auf die Straße. Kann das Auto noch anhalten?** Wählt Tempo und Situation, sagt zuerst, was passiert.\n\n[[Animation puanhalt]]\n\n[[Klick]]\n\n> ~ Anhalteweg = Reaktionsweg + Bremsweg\n> **Reaktionsweg:** Man hat die Gefahr gesehen, aber noch nicht gebremst.\n> **Bremsweg:** Die Bremse wirkt.\n\n[[Klick]]\n\n| km/h | Reaktion | Bremsen | Summe |\n| 30 | 9 m | 9 m | [[+]] 18 m |\n| 60 | 18 m | 36 m | [[+]] 54 m |\n\n[[Klick]]\n\n> **Doppeltes Tempo:** doppelter Reaktionsweg, aber **vierfacher** Bremsweg."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-vk-was-ein",
     "pu3-vk-anhalt-tab",
     "pu3-vk-ablenk-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Was macht den Weg länger?",
    "text": "**Reaktionsweg oder Bremsweg?** Was wird jeweils länger? Überleg zuerst.\n\n| | [[?]] Länger wird |\n| Blick aufs Handy | [[?]] der Reaktions­weg |\n| Müdigkeit, Alkohol | [[?]] der Reaktions­weg |\n| nasse oder eisige Straße | [[?]] der Bremsweg |\n| abgefahrene Reifen | [[?]] der Bremsweg |\n| höheres Tempo | [[?]] beide |\n\n[[Klick]]\n\n**Ausprobieren:** Eine Sekunde aufs Handy schauen, und das Rad fährt mit 18 km/h weiter. Wie weit kommst du blind?\n\n[[Klick]]\n\n18 km/h sind 5 m/s. Du fährst 5 m, ohne hinzuschauen. Schreitet es ab."
   },
   {
    "typ": "text",
    "titel": "Helm, Gurt und Knautschzone",
    "text": "**Alle drei machen dasselbe: Sie verlängern die Zeit beim Abbremsen.** Warum hilft das?\n\n[[Klick]]\n\nDer Kopf muss von seinem Tempo auf null kommen. Dauert das länger, ist die **Kraft kleiner**.\n\n[[Klick]]\n\n**Versuch:** Lasst ein rohes Ei aus 1 m Höhe fallen, einmal auf den Boden (in einem Sackerl) und einmal in eine Schachtel mit Zeitungspapier.\n\n[[Klick]]\n\n| | ohne Schutz | mit Helm |\n| Der Kopf bremst auf | [[+]] wenigen Millimetern | [[+]] zwei bis drei Zentimetern |\n| Die Kraft ist | [[+]] sehr groß | [[+]] viel kleiner |\n\n[[Klick]]\n\n> Ein Helm wirkt nur, wenn er **fest sitzt** und der Riemen **geschlossen** ist. Nach einem Sturz braucht man einen neuen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-vk-helm-luecke",
     "pu3-vk-nass-mc",
     "pu3-vk-handy-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Reaktions­weg | Gefahr gesehen, noch nicht gebremst |\n> | Bremsweg | von der Bremse bis zum Stehen |\n> | doppeltes Tempo | Bremsweg viermal so lang |\n> | Ablenkung | Reaktions­weg doppelt oder mehr |\n> | Helm, Gurt | längeres Abbremsen, kleinere Kraft |\n\n**Rückblick:** Richtig war D. Das überrascht fast alle. Erklär es jemandem zu Hause mit dem Auto deiner Familie als Beispiel."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-vk-st-mc",
     "pu3-vk-st-weg-mc",
     "pu3-vk-st-zone-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-verkehr-l",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Sicher unterwegs",
  "beschr": "Die eigene Reaktionszeit messen, den Anhalteweg mit und ohne Ablenkung vergleichen, Helm und Gurt verstehen. Mit dem fallenden Lineal. Etwa 180 Minuten.",
  "thema": "Kräfte",
  "leicht": "v-pu3-verkehr",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Die Strecken wirklich abgehen lassen. 18 m und 54 m am Gang oder im Hof sagen mehr als jede Zahl. Wer selbst einen Unfall erlebt hat, muss nicht erzählen.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3, 5 und 6.\n\n| Ablauf | Minuten |\n| Abstimmen und abschreiten | 10 |\n| Reaktions­zeit messen | 30 |\n| Anhalte­weg | 25 |\n| Was macht den Weg länger? | 15 |\n| Helm und Gurt, Eierversuch | 30 |\n| Üben | 40 |\n\n**Material:** je Zweiergruppe ein 30-cm-Lineal. Für den Eierversuch: Eier, Sackerl, Schachtel, Zeitungspapier.\n\n**Das glauben viele:** „Doppelt so schnell heißt doppelt so langer Weg.“ „Mit dem Gurt kann man sich auch mit den Händen abstützen.“ Bei 50 km/h müsste man mehr als das Zwanzigfache seines Gewichts halten.\n\n**Hintergrund:** Die Faustformeln aus der Fahrschule: Reaktionsweg = Tempo durch 10 mal 3, Bremsweg = Tempo durch 10 mal Tempo durch 10. Bei einer Notbremsung ist der Bremsweg ungefähr halb so lang.\n\n**Fächer verbinden:** Verkehrs- und Mobilitätsbildung (fächerübergreifendes Thema), Mathematik, Bewegung und Sport.\n\n**Achtung:** In manchen Klassen gibt es Kinder mit Unfällen in der Familie. Keine Unfallbilder zeigen.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Mit 30 km/h braucht ein Auto etwa 18 m, bis es steht. Wie viel braucht es mit 60 km/h?**\n\n| | Ich glaube |\n| A | auch ungefähr 18 m |\n| B | ungefähr 25 m |\n| C | ungefähr 36 m, das Doppelte |\n| D | ungefähr 54 m, das Dreifache |\n\nGeht eure Länge am Gang ab.\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| reagieren | etwas sehen und dann handeln |\n| der Reaktions­weg | So weit fährt man, bevor man bremst. |\n| der Bremsweg | So weit fährt man beim Bremsen. |\n| abgelenkt | Man denkt an etwas anderes. |"
   },
   {
    "typ": "text",
    "titel": "Wie schnell reagierst du?",
    "text": "**Ein Lineal fällt, du fängst es.** Je weniger Zentimeter, desto schneller bist du.\n\n| | So geht es |\n| 1 | Eine Person hält das Lineal oben. Deine Finger sind unten bei 0 cm. |\n| 2 | Das Lineal fällt. Du fängst es. Lies ab! |\n| 3 | Noch einmal: Zähl dabei laut 7, 14, 21, 28 … |\n\n[[Klick]]\n\n[[Animation pulineal]]\n\n[[Klick]]\n\n> Die **Reaktionszeit** ist die Zeit vom Sehen bis zum Handeln. Wer abgelenkt ist, reagiert **viel später**."
   },
   {
    "typ": "text",
    "titel": "Der Ball auf der Straße",
    "text": "**Ein Ball rollt auf die Straße. Kann das Auto noch anhalten?** Sag zuerst, was passiert.\n\n[[Animation puanhalt]]\n\n[[Klick]]\n\n> ~ Anhalteweg = Reaktionsweg + Bremsweg\n\n[[Klick]]\n\n| km/h | Reaktion | Bremsen | Summe |\n| 30 | 9 m | 9 m | [[+]] 18 m |\n| 60 | 18 m | 36 m | [[+]] 54 m |\n\n[[Klick]]\n\n> **Doppeltes Tempo:** doppelter Reaktionsweg, aber **vierfacher** Bremsweg."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-vk-was-ein-l",
     "pu3-vk-anhalt-tab-l",
     "pu3-vk-ablenk-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Was macht den Weg länger?",
    "text": "**Was wird länger: der Reaktionsweg oder der Bremsweg?** Überleg zuerst.\n\n| | [[?]] Länger wird |\n| Blick aufs Handy | [[?]] der Reaktions­weg |\n| sehr müde sein | [[?]] der Reaktions­weg |\n| nasse Straße | [[?]] der Bremsweg |\n| schneller fahren | [[?]] beide |\n\n[[Klick]]\n\n**Ausprobieren:** Ein Rad fährt 5 m in jeder Sekunde. Du schaust eine Sekunde aufs Handy. Geht die 5 m ab: So weit fährst du blind."
   },
   {
    "typ": "text",
    "titel": "Helm, Gurt und Knautschzone",
    "text": "**Helm, Gurt und Knautschzone machen dasselbe: Das Bremsen dauert länger.** Warum hilft das?\n\n[[Klick]]\n\nDauert das Bremsen länger, ist die **Kraft kleiner**.\n\n[[Klick]]\n\n**Versuch:** Lasst ein rohes Ei aus 1 m Höhe fallen.\n\n| | Das Ei |\n| auf den Boden (in einem Sackerl) | [[+]] zerbricht |\n| in eine Schachtel mit Zeitungspapier | [[+]] bleibt meistens ganz |\n\n[[Klick]]\n\n> Ein Helm hilft nur, wenn er **fest sitzt** und der Riemen **zu** ist. Nach einem Sturz braucht man einen neuen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-vk-helm-luecke-l",
     "pu3-vk-nass-mc-l",
     "pu3-vk-handy-tab-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Reaktions­weg | Gefahr gesehen, noch nicht gebremst |\n> | Bremsweg | von der Bremse bis zum Stehen |\n> | doppeltes Tempo | Bremsweg viermal so lang |\n> | Ablenkung | Man reagiert viel später. |\n> | Helm, Gurt | längeres Bremsen, kleinere Kraft |\n\n**Rückblick:** Richtig war D. Erzähl es jemandem zu Hause: „Mit 60 km/h braucht ein Auto …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-vk-st-mc-l",
     "pu3-vk-st-weg-mc-l",
     "pu3-vk-st-zone-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-magnete",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Magnete",
  "beschr": "Was wird angezogen? Pole, Magnetfeld mit Kompass und Eisenspänen, und ein Modell, das erklärt, warum man einen einzelnen Pol nie findet. Etwa 200 Minuten.",
  "thema": "Magnetismus",
  "lehr": "**Zeit:** 4 Stunden. Kernweg: Schritte 1 bis 3, 7 und 8.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Was zieht ein Magnet an? | 25 |\n| Pole | 15 |\n| Magnet­feld mit Eisenspänen | 25 |\n| Erde und Kompass | 15 |\n| Modell, Draht teilen | 45 |\n| Üben | 40 |\n\n**Material je Gruppe:** zwei Stabmagnete, Eisendraht (weich genug für die Zange, zum Beispiel aufgebogene Büroklammer), Zange, Kompass, Eisenfeilspäne in einer verschlossenen flachen Schale.\n\n**Das glauben viele:** „Magnete ziehen alle Metalle an.“ „Große Magnete sind immer stärker.“ „Nordpol ist plus, Südpol ist minus.“ Magnetische Pole und elektrische Ladungen sind zwei verschiedene Dinge.\n\n**Hintergrund:** Das Eisen-Magnet-Modell steht wörtlich im Lehrplan, ebenso das Vergleichen von Modellen mit eigenen Beobachtungen. 1-, 2- und 5-Cent-Münzen bestehen aus Stahl mit einer Kupferschicht, 10 bis 50 Cent nicht.\n\n**Sicherheit:** Menschen mit Herzschrittmacher halten von starken Magneten Abstand. Kleine Neodym-Magnete sind beim Verschlucken lebensgefährlich, nicht austeilen.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Du brichst einen Stabmagneten genau in der Mitte auseinander. Was bekommst du?**\n\n| | Meine Vermu­tung |\n| A | ein Stück nur mit Nordpol und ein Stück nur mit Südpol |\n| B | zwei kleinere Magnete, jeder mit Nordpol und Südpol |\n| C | zwei Stücke Eisen, die nicht mehr magnetisch sind |\n| D | einen stärkeren und einen schwächeren Magneten |\n\nSchreib deinen Buchstaben ins Heft."
   },
   {
    "typ": "text",
    "titel": "Was zieht ein Magnet an?",
    "text": "**Alle Metalle? Nur glänzende Dinge? Alles, was Strom leitet?** Schreib zuerst deine Vermutung zu allen acht Gegenständen auf.\n\n[[Animation pumagnet]]\n\n[[Klick]]\n\n**Mit echten Sachen:** Testet zehn Dinge aus der Federschachtel und aus der Klasse.\n\n[[Klick]]\n\n> Magnete ziehen Dinge aus **Eisen** an (auch Nickel und Kobalt).\n> Aluminium, Kupfer, Gold und Silber sind Metalle, werden aber **nicht** angezogen.\n\n[[Klick]]\n\n**Achtung:** Haltet starke Magnete von Bankomatkarten und Handys fern. Kleine Magnete nie in den Mund nehmen."
   },
   {
    "typ": "text",
    "titel": "Zwei Pole",
    "text": "**Jeder Magnet hat zwei Enden, die Pole.** Was passiert, wenn zwei Magnete einander nahekommen?\n\n[[Animation pupole]]\n\n[[Klick]]\n\n| Pole | Was passiert? |\n| Nord zu Süd | [[+]] anziehen |\n| Nord zu Nord | [[+]] abstoßen |\n| Süd zu Süd | [[+]] abstoßen |\n\n[[Klick]]\n\n> **Gleiche** Pole stoßen einander ab, **verschiedene** ziehen einander an.\n> Der Pol, der nach Norden zeigt, heißt **Nordpol**."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-mg-eisen-ein",
     "pu3-mg-pole-mc",
     "pu3-mg-dose-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Der Raum um den Magneten",
    "text": "**Ein Magnet wirkt, ohne etwas zu berühren.** Mit Kompassen kann man sichtbar machen, was rund um ihn los ist. Tipp ins Bild.\n\n[[Animation pufeld]]\n\n[[Klick]]\n\n**Zum Nachmachen:** Magnet unter ein Blatt Papier legen, Eisenfeilspäne darüberstreuen, leicht klopfen.\n\n[[Klick]]\n\n> Rund um einen Magneten ist ein **Magnetfeld**. Es zeigt vom Nordpol zum Südpol.\n> An den **Polen** ist es am stärksten."
   },
   {
    "typ": "text",
    "titel": "Die Erde ist ein Magnet",
    "text": "**Warum zeigt eine Kompassnadel nach Norden?**\n\n[[Bild pu-mg-erde]]\n\n[[Klick]]\n\nAuch die Erde hat ein Magnetfeld. Die Kompassnadel richtet sich darin aus.\n\n[[Klick]]\n\n**Zum Knobeln:** Der Nordpol der Nadel wird nach Norden gezogen. Welcher magnetische Pol liegt also im Norden der Erde?\n\n[[Klick]]\n\nEin magnetischer Südpol, denn verschiedene Pole ziehen einander an."
   },
   {
    "typ": "text",
    "titel": "Warum ist Eisen magnetisch?",
    "text": "**Ein Nagel ist normalerweise kein Magnet. Streichst du mit einem Magneten darüber, wird er einer.** Was passiert im Inneren?\n\n[[Animation nagelmagnet]]\n\n[[Klick]]\n\nMan stellt sich vor: Im Eisen sind unzählige winzige Magnete. Zeigen sie durcheinander, merkt man außen nichts. Sind sie **geordnet**, ist der ganze Nagel ein Magnet.\n\n[[Klick]]\n\n| Das beobachtet man | So erklärt es das Modell |\n| Streichen macht magnetisch. | [[+]] Die kleinen Magnete werden geordnet. |\n| Draufhauen macht es wieder weg. | [[+]] Die Ordnung geht verloren. |\n| Nach dem Brechen hat man zwei Magnete. | [[+]] In jedem Stück sind die kleinen Magnete noch geordnet. |\n\n[[Klick]]\n\n> **Eisen-Magnet-Modell:** Magnetisches Eisen besteht aus vielen kleinen, geordneten Magneten.\n> Einen einzelnen Pol gibt es nicht."
   },
   {
    "typ": "text",
    "titel": "Forschen: Draht magnetisieren und teilen",
    "text": "**Prüft das Modell nach.** Ihr braucht ein Stück Eisendraht, einen Magneten, eine Zange und einen Kompass.\n\n| | So geht es | Beobach­tung |\n| 1 | Streicht zwanzigmal in **dieselbe** Richtung über den Draht. | |\n| 2 | Haltet beide Enden an den Kompass. | |\n| 3 | Zwickt den Draht in der Mitte durch und prüft alle vier Enden. | |\n| 4 | Klopft ein Stück fest auf den Tisch und prüft noch einmal. | |\n\n[[Klick]]\n\nStimmen eure Beobachtungen mit dem Modell überein?"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-mg-modell-luecke",
     "pu3-mg-teilen-mc",
     "pu3-mg-hitze-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | angezogen wird | Eisen, Nickel, Kobalt |\n> | Pole | gleiche stoßen ab, verschiedene ziehen an |\n> | Magnet­feld | vom Nordpol zum Südpol |\n> | Modell | viele kleine geordnete Magnete |\n> | Teilen | ergibt immer zwei ganze Magnete |\n\n**Rückblick:** B war richtig. Erklär das mit einer Zeichnung der kleinen Magnete im Heft."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-mg-st-mc",
     "pu3-mg-st-kompass-mc",
     "pu3-mg-st-stab-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-magnete-l",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Magnete",
  "beschr": "Was wird angezogen? Pole, Magnetfeld mit Kompass und Eisenspänen, und ein Modell, das erklärt, warum man einen einzelnen Pol nie findet. Etwa 200 Minuten.",
  "thema": "Magnetismus",
  "leicht": "v-pu3-magnete",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** „Magnete ziehen Metall an“ stimmt nicht. Eine Aludose, ein Stück Kupferdraht und einen Silberring zum Testen mitnehmen. Vorsicht bei Münzen: 1, 2 und 5 Cent sind innen aus Stahl und werden angezogen.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 4 Stunden. Kernweg: Schritte 1 bis 3, 7 und 8.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Was zieht ein Magnet an? | 25 |\n| Pole | 15 |\n| Magnet­feld mit Eisenspänen | 25 |\n| Erde und Kompass | 15 |\n| Modell, Draht teilen | 45 |\n| Üben | 40 |\n\n**Material je Gruppe:** zwei Stabmagnete, Eisendraht (weich genug für die Zange, zum Beispiel aufgebogene Büroklammer), Zange, Kompass, Eisenfeilspäne in einer verschlossenen flachen Schale.\n\n**Das glauben viele:** „Magnete ziehen alle Metalle an.“ „Große Magnete sind immer stärker.“ „Nordpol ist plus, Südpol ist minus.“ Magnetische Pole und elektrische Ladungen sind zwei verschiedene Dinge.\n\n**Hintergrund:** Das Eisen-Magnet-Modell steht wörtlich im Lehrplan, ebenso das Vergleichen von Modellen mit eigenen Beobachtungen. 1-, 2- und 5-Cent-Münzen bestehen aus Stahl mit einer Kupferschicht, 10 bis 50 Cent nicht.\n\n**Sicherheit:** Menschen mit Herzschrittmacher halten von starken Magneten Abstand. Kleine Neodym-Magnete sind beim Verschlucken lebensgefährlich, nicht austeilen.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Du brichst einen Stabmagneten in der Mitte auseinander. Was bekommst du?**\n\n| | Ich glaube |\n| A | ein Stück nur mit Nordpol, ein Stück nur mit Südpol |\n| B | zwei kleinere Magnete, jeder mit Nordpol und Südpol |\n| C | zwei Stücke Eisen, nicht mehr magnetisch |\n| D | einen starken und einen schwachen Magneten |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| der Pol | das Ende von einem Magneten |\n| anziehen | Sie gehen zusammen. |\n| abstoßen | Sie drücken sich weg. |\n| der Kompass | eine Nadel, die nach Norden zeigt |"
   },
   {
    "typ": "text",
    "titel": "Was zieht ein Magnet an?",
    "text": "**Was zieht ein Magnet an?** Schreib zuerst auf, was du glaubst.\n\n[[Animation pumagnet]]\n\n[[Klick]]\n\n**Mit echten Sachen:** Testet zehn Dinge aus der Klasse. Macht zwei Haufen: „ja“ und „nein“.\n\n[[Klick]]\n\n> Magnete ziehen **Eisen** an (auch Nickel und Kobalt).\n> Aluminium, Kupfer, Gold und Silber werden **nicht** angezogen.\n\n[[Klick]]\n\n**Achtung:** Starke Magnete nie zu Handys oder Bankomatkarten legen. Kleine Magnete nie in den Mund nehmen."
   },
   {
    "typ": "text",
    "titel": "Zwei Pole",
    "text": "**Ein Magnet hat zwei Pole: Nord und Süd.** Was passiert, wenn zwei Magnete nahe zusammenkommen?\n\n[[Animation pupole]]\n\n[[Klick]]\n\n| Pole | Was passiert? |\n| Nord zu Süd | [[+]] anziehen |\n| Nord zu Nord | [[+]] abstoßen |\n| Süd zu Süd | [[+]] abstoßen |\n\n[[Klick]]\n\n> **Gleiche** Pole stoßen einander ab, **verschiedene** ziehen einander an."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-mg-eisen-ein-l",
     "pu3-mg-pole-mc-l",
     "pu3-mg-dose-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Der Raum um den Magneten",
    "text": "**Ein Magnet wirkt, ohne etwas zu berühren.** Tipp ins Bild: Die Kompasse zeigen es.\n\n[[Animation pufeld]]\n\n[[Klick]]\n\n**Zum Nachmachen:** Legt ein Blatt auf den Magneten. Streut Eisenspäne darauf. Klopft leicht.\n\n[[Klick]]\n\n> Rund um einen Magneten ist ein **Magnetfeld**. Es zeigt vom Nordpol zum Südpol.\n> An den **Polen** ist es am stärksten."
   },
   {
    "typ": "text",
    "titel": "Die Erde ist ein Magnet",
    "text": "**Warum zeigt eine Kompassnadel nach Norden?**\n\n[[Bild pu-mg-erde]]\n\n[[Klick]]\n\nAuch die **Erde ist ein Magnet**. Die Nadel dreht sich so, wie es das Magnetfeld der Erde will.\n\n[[Klick]]\n\nZeigt alle mit dem Arm: Wo ist bei uns Norden? Prüft es mit einem Kompass."
   },
   {
    "typ": "text",
    "titel": "Warum ist Eisen magnetisch?",
    "text": "**Ein Nagel ist kein Magnet. Streichst du mit einem Magneten darüber, wird er einer.** Warum?\n\n[[Animation nagelmagnet]]\n\n[[Klick]]\n\nIm Eisen sind sehr viele winzige Magnete.\n\n| Die kleinen Magnete | Der Nagel ist |\n| zeigen durcheinander | [[+]] kein Magnet |\n| sind geordnet | [[+]] ein Magnet |\n\n[[Klick]]\n\n> **Eisen-Magnet-Modell:** Magnetisches Eisen besteht aus vielen kleinen, geordneten Magneten.\n> Einen einzelnen Pol gibt es nicht."
   },
   {
    "typ": "text",
    "titel": "Forschen: Draht magnetisieren und teilen",
    "text": "**Macht selbst einen Magneten.** Ihr braucht ein Stück Eisendraht, einen Magneten, eine Zange und einen Kompass.\n\n| | So geht es | Was sehe ich? |\n| 1 | Streicht zwanzigmal in **dieselbe** Richtung über den Draht. | |\n| 2 | Haltet den Draht an den Kompass. | |\n| 3 | Zwickt den Draht durch. Prüft beide Stücke. | |\n\n[[Klick]]\n\nErgänzt: „Nach dem Teilen haben wir … Magnete.“"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-mg-modell-luecke-l",
     "pu3-mg-teilen-mc-l",
     "pu3-mg-hitze-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | angezogen wird | Eisen, Nickel, Kobalt |\n> | Pole | gleiche stoßen ab, verschiedene ziehen an |\n> | Magnet­feld | vom Nordpol zum Südpol |\n> | Modell | viele kleine geordnete Magnete |\n> | Teilen | ergibt immer zwei ganze Magnete |\n\n**Rückblick:** B war richtig. Zeichne einen Magneten und viele kleine Magnete darin. Schneide ihn in der Mitte durch."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-mg-st-mc-l",
     "pu3-mg-st-kompass-mc-l",
     "pu3-mg-st-stab-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-stromkreis",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Der Stromkreis",
  "beschr": "Ein Lämpchen zum Leuchten bringen, Schaltplan zeichnen, Elektronen zählen, Leiter und Nichtleiter erforschen. Mit dem Spiel „Leuchtet es?“. Etwa 150 Minuten.",
  "thema": "Stromkreis",
  "lehr": "**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 4, 7 und 8.\n\n| Ablauf | Minuten |\n| Abstimmen (Schritt 1) | 5 |\n| Lämpchen zum Leuchten bringen | 15 |\n| Spiel „Leuchtet es?“, Merksatz | 15 |\n| Schalt­plan | 10 |\n| Elektronen und Fahrradkette | 20 |\n| Leiter und Nichtleiter mit Protokoll | 25 |\n| Zwei Lampen | 10 |\n\n**Material je Gruppe:** Flachbatterie 4,5 V, Glühlämpchen 3,5 V ohne Fassung, zwei Kabel mit Krokodilklemmen, Büroklammer, Nagel, Alufolie, Holzstab, Plastiklineal, Bleistift (an beiden Enden gespitzt). Erst danach Fassungen austeilen, sonst sieht niemand die zwei Anschlüsse.\n\n**Das glauben viele:** „Ein Kabel genügt.“ „Die Lampe verbraucht Strom.“ „Der Strom muss erst bis zur Lampe rinnen.“ Diese Sätze nicht gleich verbessern, sondern mit Schritt 7 prüfen lassen.\n\n**Hintergrund:** „Stromverbrauch“ ist Alltagssprache und meint Energie. Messgeräte zeigen vor und nach der Lampe denselben Wert. Die technische Stromrichtung (Plus nach Minus) ist umgekehrt zur Bewegung der Elektronen. Das muss hier noch nicht vorkommen. Serien- und Parallelschaltung nur beschreiben, nicht rechnen.\n\n**Sicherheit:** Kurzschluss vermeiden, keine Lithium-Akkus verwenden. Nie an der Steckdose.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Eine Lampe hängt mit zwei Kabeln an einer Batterie und leuchtet. Wie viel Strom fließt im zweiten Kabel zur Batterie zurück?**\n\n| | Meine Vermu­tung |\n| A | Keiner. Ein Kabel zur Lampe würde reichen. |\n| B | Weniger. Die Lampe verbraucht einen Teil. |\n| C | Gleich viel wie im ersten Kabel. |\n| D | Mehr als im ersten Kabel. |\n\nÜberleg zuerst allein. Dann vergleicht ihr zu zweit und stimmt mit Handzeichen ab.\n\n**Schreib deinen Buchstaben ins Heft.** Am Ende schauen wir nach."
   },
   {
    "typ": "text",
    "titel": "Bring das Lämpchen zum Leuchten",
    "text": "**Ihr habt eine Flachbatterie, ein Lämpchen und zwei Kabel.** Wie viele Arten findet ihr, das Lämpchen zum Leuchten zu bringen?\n\n| Zu zweit | |\n| 1 | Probiert verschiedene Anschlüsse aus. |\n| 2 | Zeichnet jeden Versuch ins Heft, auch die, bei denen es dunkel bleibt. |\n| 3 | Vergleicht: Was haben alle Versuche gemeinsam, bei denen es leuchtet? |\n\n[[Klick]]\n\n> **Vorsicht, Kurzschluss:** Verbinde nie die beiden Blechzungen der Batterie direkt mit einem Kabel. Kabel und Batterie werden heiß.\n> Nimm für Versuche immer eine Batterie, **nie die Steckdose**."
   },
   {
    "typ": "text",
    "titel": "Leuchtet es?",
    "text": "**Sieben Schaltungen. Entscheide jedes Mal zuerst, dann drück.**\n\n[[Animation puleuchtet]]\n\n[[Klick]]\n\nWas müssen alle Schaltungen haben, bei denen es leuchtet? Ergänze im Heft: „Das Lämpchen leuchtet nur, wenn …“"
   },
   {
    "typ": "text",
    "titel": "Der geschlossene Kreis",
    "text": "**Wo geht der Strom in der Lampe?** Fahr den Weg mit dem Finger nach.\n\n[[Bild pu-sk-lampe]]\n\n[[Klick]]\n\nEin Lämpchen hat zwei Anschlüsse: den **Fußpunkt** unten und das **Gewinde** an der Seite. Dazwischen liegt der Glühdraht. Nur wenn der Strom durch ihn durchgeht, leuchtet er.\n\n[[Klick]]\n\n> **Stromkreis:** Strom fließt nur, wenn der Kreis **geschlossen** ist: von einem Pol der Batterie durch die Lampe zum anderen Pol.\n> Ein **Schalter** öffnet und schließt den Kreis."
   },
   {
    "typ": "text",
    "titel": "Schaltplan zeichnen",
    "text": "**Kabel und Batterien genau zu zeichnen dauert lang.** Darum gibt es Zeichen, die auf der ganzen Welt verstanden werden.\n\n[[Bild pu-sk-plan]]\n\n[[Klick]]\n\n| Bauteil | Zeichen |\n| Batterie | [[+]] [[Skizze pu-sz-batterie]] |\n| Lampe | [[+]] [[Skizze pu-sz-lampe]] |\n| Schalter (offen) | [[+]] [[Skizze pu-sz-schalter]] |\n| Kabel | [[+]] [[Skizze pu-sz-kabel]] |\n\n[[Klick]]\n\n**Im Heft:** Zeichne den Schaltplan deiner Schaltung von vorhin. Kabel zeichnet man mit dem Lineal, Ecken sind rechte Winkel."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-sk-zeichen-zuord",
     "pu3-sk-finger-mc",
     "pu3-sk-haus-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Was fließt da eigentlich?",
    "text": "**In Metallen gibt es winzige Teilchen, die sich bewegen können: die Elektronen.** Bleiben welche in der Lampe stecken? Schau auf die beiden Zähler.\n\n[[Animation pukreis]]\n\n[[Klick]]\n\n| | vor der Lampe | nach der Lampe |\n| Elektronen | [[+]] gleich viele | [[+]] gleich viele |\n\n[[Klick]]\n\nDie Elektronen sind **immer** im Draht, auch wenn kein Strom fließt. Die Batterie schiebt sie nur an. Weil alle gleichzeitig losgehen, leuchtet die Lampe sofort. Jedes einzelne Elektron wandert dabei ganz langsam, nur etwa 1 mm in der Sekunde oder weniger.\n\n[[Klick]]\n\n> **Elektrischer Strom** ist wandernde Ladung. In Metallen wandern **Elektronen**.\n> Sie gehen in der Lampe **nicht** verloren."
   },
   {
    "typ": "text",
    "titel": "Und was kommt dann bei der Lampe an?",
    "text": "**Die Lampe wird hell und warm, und die Batterie ist irgendwann leer. Irgendetwas wird also abgegeben. Was?**\n\n[[Animation pukette]]\n\n[[Klick]]\n\n| Fahrrad | Strom­kreis |\n| deine Beine | [[+]] Batterie |\n| Kette | [[+]] Elektronen |\n| Hinterrad | [[+]] Lampe |\n| Die Kette kommt ganz zurück. | [[+]] Alle Elektronen kommen zurück. |\n\n[[Klick]]\n\n> Die Batterie gibt **Energie** ab, nicht Strom. Die Lampe wandelt die Energie in Licht und Wärme um.\n> Der Strom ist vor und nach der Lampe **gleich groß**.\n\n[[Klick]]\n\n**Kein Modell stimmt ganz.** Was ist beim Stromkreis anders als bei der Fahrradkette? Findet zu zweit einen Unterschied.\n\n| | [[?]] Zum Beispiel |\n| Was sieht man? | [[?]] Die Kette sieht man, Elektronen nicht. |\n| Was, wenn es abreißt? | [[?]] Die Kette fällt herunter. Die Elektronen bleiben im Draht, sie stehen nur still. |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Was leitet den Strom?",
    "text": "**Eine Lücke im Kreis, acht Gegenstände.** Bei welchen leuchtet die Lampe? Schreib zuerst deine Vermutung auf.\n\n[[Animation puleiter]]\n\n[[Klick]]\n\nSo sieht ein Protokoll aus. Übertrag es ins Heft und such dir selbst noch zwei Gegenstände aus.\n\n| Gegenstand | Vermu­tung | Ergebnis |\n| Eisennagel | | |\n| Holzstab | | |\n| Bleistiftmine | | |\n\n[[Klick]]\n\n> **Leiter** lassen den Strom durch: alle **Metalle**, auch Grafit (die Bleistiftmine) und dein Körper.\n> **Nichtleiter** lassen ihn nicht durch: Kunststoff, Glas, trockenes Holz, Gummi. Darum sind Kabel mit Kunststoff überzogen."
   },
   {
    "typ": "text",
    "titel": "Zwei Lampen, zwei Möglichkeiten",
    "text": "**Bei einer alten Lichterkette sind alle Lämpchen dunkel, wenn eines kaputt ist. Zu Hause brennt das Licht in der Küche weiter, auch wenn die Lampe im Bad kaputt ist. Was ist anders?**\n\n[[Animation lichterkette]]\n\n[[Klick]]\n\n| | Lichterkette | zu Hause |\n| Name | [[+]] Serien­schaltung | [[+]] Parallel­schaltung |\n| Wege für den Strom | [[+]] ein einziger | [[+]] jede Lampe hat ihren eigenen |\n| Eine Lampe kaputt | [[+]] alle dunkel | [[+]] die anderen leuchten weiter |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-sk-ampere-mc",
     "pu3-sk-leiter-ein",
     "pu3-sk-verbrauch-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Strom­kreis | Er muss geschlossen sein: von einem Pol zum anderen. |\n> | Strom | In Metallen wandern Elektronen. |\n> | Vor und nach der Lampe | gleich viel Strom |\n> | Die Lampe | wandelt Energie um, sie verbraucht keine Elektronen |\n> | Leiter und Nichtleiter | Metalle leiten, Kunst­stoff und Glas nicht |\n> | Serie und parallel | ein Weg für alle, oder jede Lampe mit eigenem Weg |\n\n**Rückblick:** Welchen Buchstaben hast du am Anfang aufgeschrieben? Richtig ist C. Erklär in einem Satz, warum B nicht stimmt, obwohl es viele glauben."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-sk-st-mc",
     "pu3-sk-st-plan-mc",
     "pu3-sk-st-mia-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-stromkreis-l",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Der Stromkreis",
  "beschr": "Ein Lämpchen zum Leuchten bringen, Schaltplan zeichnen, Elektronen zählen, Leiter und Nichtleiter erforschen. Mit dem Spiel „Leuchtet es?“. Etwa 150 Minuten.",
  "thema": "Stromkreis",
  "leicht": "v-pu3-stromkreis",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** „Die Lampe verbraucht Strom“ sagt fast jeder, auch im Fernsehen. Besser immer sagen: „Die Lampe braucht Energie.“ Echtes Material zuerst, der Schaltplan danach.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 4, 7 und 8.\n\n| Ablauf | Minuten |\n| Abstimmen (Schritt 1) | 5 |\n| Lämpchen zum Leuchten bringen | 15 |\n| Spiel „Leuchtet es?“, Merksatz | 15 |\n| Schalt­plan | 10 |\n| Elektronen und Fahrradkette | 20 |\n| Leiter und Nichtleiter mit Protokoll | 25 |\n| Zwei Lampen | 10 |\n\n**Material je Gruppe:** Flachbatterie 4,5 V, Glühlämpchen 3,5 V ohne Fassung, zwei Kabel mit Krokodilklemmen, Büroklammer, Nagel, Alufolie, Holzstab, Plastiklineal, Bleistift (an beiden Enden gespitzt). Erst danach Fassungen austeilen, sonst sieht niemand die zwei Anschlüsse.\n\n**Das glauben viele:** „Ein Kabel genügt.“ „Die Lampe verbraucht Strom.“ „Der Strom muss erst bis zur Lampe rinnen.“ Diese Sätze nicht gleich verbessern, sondern mit Schritt 7 prüfen lassen.\n\n**Hintergrund:** „Stromverbrauch“ ist Alltagssprache und meint Energie. Messgeräte zeigen vor und nach der Lampe denselben Wert. Die technische Stromrichtung (Plus nach Minus) ist umgekehrt zur Bewegung der Elektronen. Das muss hier noch nicht vorkommen. Serien- und Parallelschaltung nur beschreiben, nicht rechnen.\n\n**Sicherheit:** Kurzschluss vermeiden, keine Lithium-Akkus verwenden. Nie an der Steckdose.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Eine Lampe hängt mit zwei Kabeln an einer Batterie und leuchtet. Wie viel Strom fließt im zweiten Kabel zurück?**\n\n| | Ich glaube |\n| A | Keiner. Ein Kabel würde reichen. |\n| B | Weniger. Die Lampe verbraucht etwas davon. |\n| C | Gleich viel wie im ersten Kabel. |\n| D | Mehr als im ersten Kabel. |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| der Strom­kreis | der ganze Weg vom Strom, einmal rundherum |\n| geschlossen | ohne Lücke |\n| der Pol | Anschluss der Batterie (+ oder −) |\n| der Leiter | lässt Strom durch |"
   },
   {
    "typ": "text",
    "titel": "Bring das Lämpchen zum Leuchten",
    "text": "**Ihr habt eine Flachbatterie, ein Lämpchen und zwei Kabel. Bringt das Lämpchen zum Leuchten!**\n\n| | So geht es |\n| 1 | Probiert aus. |\n| 2 | Zeichnet, was ihr gemacht habt. |\n| 3 | Schreibt dazu: „leuchtet“ oder „leuchtet nicht“. |\n\n[[Klick]]\n\n> **Vorsicht, Kurzschluss:** Nie die zwei Blechzungen der Batterie direkt mit einem Kabel verbinden. Es wird heiß.\n> Nimm immer eine Batterie, **nie die Steckdose**."
   },
   {
    "typ": "text",
    "titel": "Leuchtet es?",
    "text": "**Sieben Schaltungen. Entscheide zuerst, dann drück.** Daumen hoch: Es leuchtet. Daumen runter: Es leuchtet nicht.\n\n[[Animation puleuchtet]]\n\n[[Klick]]\n\nErgänzt: „Das Lämpchen leuchtet nur, wenn der Kreis …“"
   },
   {
    "typ": "text",
    "titel": "Der geschlossene Kreis",
    "text": "**Wo geht der Strom in der Lampe?** Fahr den Weg mit dem Finger nach.\n\n[[Bild pu-sk-lampe]]\n\n[[Klick]]\n\nDer Strom muss durch den dünnen **Glühdraht**. Dann leuchtet er.\n\n[[Klick]]\n\n> **Stromkreis:** Strom fließt nur, wenn der Kreis **geschlossen** ist.\n> Ein **Schalter** öffnet und schließt den Kreis."
   },
   {
    "typ": "text",
    "titel": "Schaltplan zeichnen",
    "text": "**Statt Bildern zeichnet man Zeichen.** Jeder auf der Welt versteht sie.\n\n[[Bild pu-sk-plan]]\n\n[[Klick]]\n\n| Bauteil | Zeichen |\n| Batterie | [[+]] [[Skizze pu-sz-batterie]] |\n| Lampe | [[+]] [[Skizze pu-sz-lampe]] |\n| Schalter (offen) | [[+]] [[Skizze pu-sz-schalter]] |\n| Kabel | [[+]] [[Skizze pu-sz-kabel]] |\n\n[[Klick]]\n\n**Jetzt du:** Zeichne eine Batterie, einen Schalter und eine Lampe. Verbinde sie mit dem Lineal zu einem Rechteck."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-sk-zeichen-zuord-l",
     "pu3-sk-finger-mc-l",
     "pu3-sk-haus-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Was fließt da eigentlich?",
    "text": "**Im Draht sind winzige Teilchen: die Elektronen.** Bleiben welche in der Lampe stecken? Schau auf die zwei Zähler.\n\n[[Animation pukreis]]\n\n[[Klick]]\n\n| | vor der Lampe | nach der Lampe |\n| Elektronen | [[+]] gleich viele | [[+]] gleich viele |\n\n[[Klick]]\n\n> **Strom** heißt: Elektronen wandern durch den Draht.\n> Sie gehen in der Lampe **nicht** verloren."
   },
   {
    "typ": "text",
    "titel": "Und was kommt dann bei der Lampe an?",
    "text": "**Kein Elektron geht verloren. Warum ist die Batterie trotzdem irgendwann leer?** Vergleiche mit dem Fahrrad.\n\n[[Animation pukette]]\n\n[[Klick]]\n\n| Fahrrad | Strom­kreis |\n| deine Beine | [[+]] Batterie |\n| Kette | [[+]] Elektronen |\n| Hinterrad | [[+]] Lampe |\n\n[[Klick]]\n\n> Die Batterie gibt **Energie** ab, nicht Strom. Die Lampe macht daraus Licht und Wärme.\n> Der Strom ist vor und nach der Lampe **gleich groß**."
   },
   {
    "typ": "text",
    "titel": "Forschen: Was leitet den Strom?",
    "text": "**Im Kreis ist eine Lücke. Was kannst du hineinlegen, damit die Lampe leuchtet?** Schreib zuerst auf, was du glaubst.\n\n[[Animation puleiter]]\n\n[[Klick]]\n\n| | Ich glaube | Ergebnis |\n| Eisennagel | | |\n| Holzstab | | |\n| Bleistift­mine | | |\n\n[[Klick]]\n\n> **Leiter** lassen Strom durch: alle **Metalle**, die Bleistiftmine und dein Körper.\n> **Nichtleiter** lassen ihn nicht durch: Kunststoff, Glas, trockenes Holz, Gummi."
   },
   {
    "typ": "text",
    "titel": "Zwei Lampen, zwei Möglichkeiten",
    "text": "**In der alten Lichterkette sind alle Lämpchen dunkel, wenn eines kaputt ist. Zu Hause nicht. Warum?**\n\n[[Animation lichterkette]]\n\n[[Klick]]\n\n| | Lichter­kette | zu Hause |\n| Name | [[+]] Serien­schaltung | [[+]] Parallel­schaltung |\n| Weg | [[+]] ein Weg für alle | [[+]] jede Lampe hat einen eigenen |\n| eine kaputt | [[+]] alle dunkel | [[+]] andere leuchten |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-sk-ampere-mc-l",
     "pu3-sk-leiter-ein-l",
     "pu3-sk-verbrauch-luecke-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Strom­kreis | Er muss geschlossen sein. |\n> | Strom | Elektronen wandern. |\n> | vor und nach der Lampe | gleich viel Strom |\n> | Leiter und Nichtleiter | Metalle leiten, Kunst­stoff und Glas nicht |\n> | Serie und parallel | ein Weg für alle, oder jede Lampe mit eigenem Weg |\n\n**Rückblick:** Richtig ist C. Ergänze: „Die Lampe verbraucht keinen Strom. Sie macht aus Energie …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-sk-st-mc-l",
     "pu3-sk-st-plan-mc-l",
     "pu3-sk-st-mia-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-ohm",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Spannung, Stromstärke, Widerstand",
  "beschr": "Was treibt die Elektronen an? Messgeräte richtig anstecken, mit einer Bleistiftmine das Licht regeln und Messpunkte sammeln. Mit dem Spiel „Richtig angesteckt?“. Etwa 200 Minuten.",
  "thema": "Stromkreis",
  "lehr": "**Zeit:** 4 Stunden. Kernweg: Schritte 1, 2, 4, 5, 7, 8. Die Rechnung (Schritt 9) ist Ausbau, sie ist im Lehrplan nicht verlangt.\n\n| Ablauf | Minuten |\n| Abstimmen, Spannung | 20 |\n| Werte zuordnen | 10 |\n| Strom­stärke, Messgeräte | 25 |\n| Bleistiftmine als Versuch | 25 |\n| Messreihe mit Diagramm | 30 |\n| Rechnen und üben | 40 |\n\n**Material je Gruppe:** Flachbatterie 4,5 V, Lämpchen 3,5 V mit Fassung, drei Kabel mit Klemmen, längs gespaltener Bleistift (weich, 2B bis 6B), Multimeter.\n\n**Das glauben viele:** „Spannung fließt.“ „Die Batterie liefert immer gleich viel Strom.“ Hilfreicher Satz: Spannung liegt **zwischen** zwei Punkten, Strom fließt **durch** ein Bauteil.\n\n**Hintergrund:** Das Bild von Gedränge und freiem Platz ist das **Elektronengasmodell**, das im Lehrplan steht. Die Unterschiede in der Dichte sind in Wirklichkeit winzig. In der Animation ist das stark übertrieben. Ein Glühlämpchen ist kein konstanter Widerstand, darum wird in Schritt 8 mit einem Widerstand gemessen.\n\n**Sicherheit:** Das Amperemeter nie direkt an die Batterie. Die Mine wird bei kurzem Weg heiß, nur kurz einschalten.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Ein Lämpchen leuchtet an einer Batterie. Jetzt schaltest du eine zweite Batterie dazu, hintereinander wie in der Taschenlampe. Was passiert?**\n\n| | Meine Vermu­tung |\n| A | Nichts. Mehr als leuchten kann es nicht. |\n| B | Es leuchtet heller, und im Kabel fließt mehr Strom. |\n| C | Es leuchtet heller, aber im Kabel fließt gleich viel Strom. |\n| D | Es leuchtet gleich hell, dafür doppelt so lang. |\n\nSchreib deinen Buchstaben ins Heft und begründe ihn in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Spannung: Was die Elektronen antreibt",
    "text": "**In jedem Kabel sind Elektronen. Warum wandern sie los, wenn eine Batterie dabei ist?** Vergleiche die linke und die rechte Seite.\n\n[[Animation pudruck]]\n\n[[Klick]]\n\nAuf der Minusseite sind die Elektronen dicht gedrängt, auf der Plusseite ist viel Platz. Dieser **Unterschied** treibt sie an. Ähnlich ist es, wenn du einen Luftballon loslässt: Die Luft strömt von innen, wo es eng ist, nach außen.\n\n[[Klick]]\n\n> Die **Spannung** U gibt an, wie stark die Elektronen angetrieben werden.\n> Man misst sie in **Volt** (V), immer **zwischen zwei Punkten**."
   },
   {
    "typ": "text",
    "titel": "Wie viel Volt hat das?",
    "text": "**Ordne die Werte zu, bevor du aufdeckst:** 1,5 V, 5 V, 12 V, 230 V, 380 000 V\n\n| | [[?]] Spannung |\n| AA-Batterie | [[?]] 1,5 V |\n| USB-Ladegerät | [[?]] 5 V |\n| Autobatterie | [[?]] 12 V |\n| Steckdose | [[?]] 230 V |\n| große Hochspan­nungsleitung | [[?]] 380 000 V |\n\n[[Klick]]\n\n> **Gefährlich** sind Steckdosen und alle Leitungen im Haus. Batterien bis 12 V spürst du mit trockenen Händen nicht."
   },
   {
    "typ": "text",
    "titel": "Stromstärke: Wie viel fließt?",
    "text": "**Wenn du Autos auf einer Straße zählst, zählst du: Wie viele fahren in einer Minute vorbei?** Beim Strom macht man es genauso, nur mit Elektronen.\n\n[[Klick]]\n\n> Die **Stromstärke** I gibt an, wie viele Elektronen in jeder Sekunde vorbeikommen.\n> Man misst sie in **Ampere** (A). 1 A = 1000 mA (Milliampere).\n\n[[Klick]]\n\n| | [[?]] Strom­stärke |\n| LED | [[?]] 0,02 A |\n| Glüh­lämpchen | [[?]] 0,2 A |\n| Handy beim Laden | [[?]] 2 A |\n| Wasser­kocher | [[?]] 9 A |\n| Blitz | [[?]] 20 000 A |\n\nWelcher Wert überrascht dich am meisten?"
   },
   {
    "typ": "text",
    "titel": "Richtig angesteckt?",
    "text": "**Ein Messgerät hilft nur, wenn es richtig angesteckt ist.** Sechs Schaltpläne. Entscheide jedes Mal zuerst, dann drück.\n\n[[Animation pumess]]\n\n[[Klick]]\n\n[[Bild pu-oh-mess]]\n\n[[Klick]]\n\n> **Amperemeter:** Es kommt **in** den Kreis, der Strom muss durch.\n> **Voltmeter:** Es kommt **neben** das Bauteil und vergleicht zwei Punkte."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-oh-groesse-zuord",
     "pu3-oh-falsch-mc",
     "pu3-oh-druck-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Eine Bleistiftmine als Lichtregler",
    "text": "**Die Batterie bleibt gleich, nur der Weg durch die Bleistiftmine wird länger. Was macht die Lampe?**\n\n[[Animation pumine]]\n\n[[Klick]]\n\n**Zum Selbermachen:** Batterie 4,5 V, Lämpchen, drei Kabel und ein Bleistift, der längs gespalten ist.\n\n[[Klick]]\n\nDie Elektronen stoßen auf ihrem Weg immer wieder an die Atome der Mine. Je länger der Weg, desto stärker werden sie gebremst.\n\n[[Klick]]\n\n> Der **Widerstand** R gibt an, wie stark ein Bauteil den Strom behindert.\n> Man misst ihn in **Ohm** (Ω).\n\n[[Klick]]\n\n| Der Wider­stand ist größer, wenn der Draht | |\n| länger ist | [[+]] Die Elektronen stoßen öfter an. |\n| dünner ist | [[+]] Es ist weniger Platz für die Elektronen. |\n| aus Eisen ist und nicht aus Kupfer | [[+]] Kupfer leitet besser. |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Spannung und Stromstärke",
    "text": "**Doppelt so viele Batterien: Fließt dann auch doppelt so viel Strom?** Sag zuerst voraus, wo der nächste Messpunkt liegt. Dann miss.\n\n[[Animation puohm]]\n\n[[Klick]]\n\nBeim Widerstand mit 15 Ω:\n\n| Spannung | 1,5 V | 3 V | 4,5 V | 6 V |\n| Strom­stärke | [[+]] 0,1 A | [[+]] 0,2 A | [[+]] 0,3 A | [[+]] 0,4 A |\n\n[[Klick]]\n\n> **Je größer die Spannung, desto größer die Stromstärke.**\n> **Je größer der Widerstand, desto kleiner die Stromstärke.**"
   },
   {
    "typ": "text",
    "titel": "Kurz gerechnet",
    "text": "**An einem Widerstand liegen 6 V an, es fließen 2 A. Wie groß ist er?**\n\n> ~ Widerstand = [[Spannung | Stromstärke]]\n\n[[Klick]]\n\n~ R = [[6 V | 2 A]] [[+]] = 3 Ω\n\n[[Klick]]\n\nDas heißt: Für jedes Ampere braucht man hier 3 V.\n\n[[Klick]]\n\n**Jetzt du:** Derselbe Widerstand mit 3 Ω hängt an 12 V. Wie viel Strom fließt?\n\n~ I = [[12 V | 3 Ω]] [[+]] = 4 A"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-oh-je-luecke",
     "pu3-oh-diagramm-tab",
     "pu3-oh-rechnen-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Größe | sagt | Einheit |\n> | Span­nung U | Wie stark ist der An­trieb? | Volt (V) |\n> | Strom­stärke I | Wie viel fließt? | Am­pere (A) |\n> | Wider­stand R | Wie stark wird ge­bremst? | Ohm (Ω) |\n> Voltmeter **neben** das Bauteil, Amperemeter **in** den Kreis.\n\n**Rückblick:** Am Anfang war B richtig. Zwei Batterien hintereinander haben die doppelte Spannung, darum fließt mehr Strom. Was stimmt bei D nicht?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-oh-st-modell-mc",
     "pu3-oh-st-mine-mc",
     "pu3-oh-st-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-ohm-l",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Spannung, Stromstärke, Widerstand",
  "beschr": "Was treibt die Elektronen an? Messgeräte richtig anstecken, mit einer Bleistiftmine das Licht regeln und Messpunkte sammeln. Mit dem Spiel „Richtig angesteckt?“. Etwa 200 Minuten.",
  "thema": "Stromkreis",
  "leicht": "v-pu3-ohm",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Immer mit der Frage reden, nicht mit dem Buchstaben: „Wie stark ist der Antrieb?“, „Wie viel fließt?“, „Wie stark wird gebremst?“ Eine Rechnung genügt, die Je-desto-Sätze sind wichtiger.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 4 Stunden. Kernweg: Schritte 1, 2, 4, 5, 7, 8. Die Rechnung (Schritt 9) ist Ausbau, sie ist im Lehrplan nicht verlangt.\n\n| Ablauf | Minuten |\n| Abstimmen, Spannung | 20 |\n| Werte zuordnen | 10 |\n| Strom­stärke, Messgeräte | 25 |\n| Bleistiftmine als Versuch | 25 |\n| Messreihe mit Diagramm | 30 |\n| Rechnen und üben | 40 |\n\n**Material je Gruppe:** Flachbatterie 4,5 V, Lämpchen 3,5 V mit Fassung, drei Kabel mit Klemmen, längs gespaltener Bleistift (weich, 2B bis 6B), Multimeter.\n\n**Das glauben viele:** „Spannung fließt.“ „Die Batterie liefert immer gleich viel Strom.“ Hilfreicher Satz: Spannung liegt **zwischen** zwei Punkten, Strom fließt **durch** ein Bauteil.\n\n**Hintergrund:** Das Bild von Gedränge und freiem Platz ist das **Elektronengasmodell**, das im Lehrplan steht. Die Unterschiede in der Dichte sind in Wirklichkeit winzig. In der Animation ist das stark übertrieben. Ein Glühlämpchen ist kein konstanter Widerstand, darum wird in Schritt 8 mit einem Widerstand gemessen.\n\n**Sicherheit:** Das Amperemeter nie direkt an die Batterie. Die Mine wird bei kurzem Weg heiß, nur kurz einschalten.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Ein Lämpchen leuchtet an einer Batterie. Jetzt kommt eine zweite Batterie dazu, hintereinander. Was passiert?**\n\n| | Ich glaube |\n| A | Nichts. |\n| B | Es leuchtet heller, und es fließt mehr Strom. |\n| C | Es leuchtet heller, aber es fließt gleich viel Strom. |\n| D | Es leuchtet gleich hell, aber doppelt so lang. |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| die Spannung | Wie stark ist der Antrieb? In Volt (V) |\n| die Strom­stärke | Wie viel fließt? In Ampere (A) |\n| der Wider­stand | Wie stark wird gebremst? In Ohm (Ω) |"
   },
   {
    "typ": "text",
    "titel": "Spannung: Was die Elektronen antreibt",
    "text": "**Warum wandern die Elektronen los?** Vergleiche links und rechts.\n\n[[Animation pudruck]]\n\n[[Klick]]\n\n| Seite | Elektronen |\n| Minus | [[+]] Es ist eng, viele Elektronen. |\n| Plus | [[+]] Es ist viel Platz. |\n\nDarum wandern sie von Minus nach Plus.\n\n[[Klick]]\n\n> Die **Spannung** U gibt an, wie stark die Elektronen angetrieben werden.\n> Man misst sie in **Volt** (V)."
   },
   {
    "typ": "text",
    "titel": "Wie viel Volt hat das?",
    "text": "**Wie viel Volt hat das?** Ordne zu: 1,5 V, 5 V, 12 V, 230 V\n\n| | [[?]] Spannung |\n| kleine Batterie (AA) | [[?]] 1,5 V |\n| USB-Ladegerät | [[?]] 5 V |\n| Autobatterie | [[?]] 12 V |\n| Steckdose | [[?]] 230 V |\n\n[[Klick]]\n\n> Die **Steckdose** ist lebensgefährlich. Batterien bis 12 V spürst du mit trockenen Händen nicht."
   },
   {
    "typ": "text",
    "titel": "Stromstärke: Wie viel fließt?",
    "text": "**Auf einer Straße zählst du Autos: Wie viele fahren in einer Minute vorbei?** Beim Strom zählt man Elektronen.\n\n[[Klick]]\n\n> Die **Stromstärke** I gibt an, wie viele Elektronen in jeder Sekunde vorbeikommen.\n> Man misst sie in **Ampere** (A).\n\n[[Klick]]\n\n| | [[?]] Strom­stärke |\n| LED | [[?]] 0,02 A |\n| Handy beim Laden | [[?]] 2 A |\n| Wasser­kocher | [[?]] 9 A |\n| Blitz | [[?]] 20 000 A |"
   },
   {
    "typ": "text",
    "titel": "Richtig angesteckt?",
    "text": "**Zwei Messgeräte, zwei Plätze.** Entscheide zuerst, dann drück.\n\n[[Animation pumess]]\n\n[[Klick]]\n\n[[Bild pu-oh-mess]]\n\n[[Klick]]\n\n> **Amperemeter:** Es kommt **in** den Kreis.\n> **Voltmeter:** Es kommt **neben** das Bauteil."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-oh-groesse-zuord-l",
     "pu3-oh-falsch-mc-l",
     "pu3-oh-druck-luecke-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Eine Bleistiftmine als Lichtregler",
    "text": "**Der Weg durch die Bleistiftmine wird länger. Was macht die Lampe?**\n\n[[Animation pumine]]\n\n[[Klick]]\n\n| Der Weg | Die Lampe |\n| kurz | [[+]] hell |\n| lang | [[+]] dunkel |\n\n[[Klick]]\n\nDie Elektronen stoßen in der Mine an. Ein langer Weg bremst sie mehr.\n\n[[Klick]]\n\n> Der **Widerstand** R gibt an, wie stark ein Bauteil den Strom behindert.\n> Man misst ihn in **Ohm** (Ω)."
   },
   {
    "typ": "text",
    "titel": "Forschen: Spannung und Stromstärke",
    "text": "**Mehr Batterien: Fließt dann mehr Strom?** Zeig zuerst, wo der nächste Punkt liegt. Dann miss.\n\n[[Animation puohm]]\n\n[[Klick]]\n\n| Spannung | 1,5 V | 3 V | 4,5 V |\n| Strom | [[+]] 0,1 A | [[+]] 0,2 A | [[+]] 0,3 A |\n\n[[Klick]]\n\n> **Je größer die Spannung, desto größer die Stromstärke.**\n> **Je größer der Widerstand, desto kleiner die Stromstärke.**"
   },
   {
    "typ": "text",
    "titel": "Kurz gerechnet",
    "text": "**An einem Widerstand liegen 6 V an. Es fließen 2 A. Wie groß ist er?**\n\n> ~ Widerstand = [[Spannung | Stromstärke]]\n\n[[Klick]]\n\n~ R = [[6 V | 2 A]] [[+]] = 3 Ω\n\n[[Klick]]\n\n**Jetzt du:** 10 V und 2 A.\n\n~ R = [[10 V | 2 A]] [[+]] = 5 Ω"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-oh-je-luecke-l",
     "pu3-oh-diagramm-tab-l",
     "pu3-oh-rechnen-tab-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Größe | sagt | Einheit |\n> | Span­nung U | Wie stark ist der Antrieb? | Volt (V) |\n> | Strom­stärke I | Wie viel fließt? | Am­pere (A) |\n> | Wider­stand R | Wie stark wird gebremst? | Ohm (Ω) |\n\n**Rückblick:** Am Anfang war B richtig. Ergänze: „Zwei Batterien haben mehr … Darum fließt mehr …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-oh-st-modell-mc-l",
     "pu3-oh-st-mine-mc-l",
     "pu3-oh-st-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-emagnet",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Wirkungen des Stroms und Elektromagnet",
  "beschr": "Vier Wirkungen erkennen, Ørsteds Entdeckung nachmachen, einen Elektromagneten bauen und eine Klingel verstehen. Mit dem Spiel „Welche Wirkung?“. Etwa 150 Minuten.",
  "thema": "Stromkreis",
  "lehr": "**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 4. Klingel und Vergleich sind Ausbau.\n\n| Ablauf | Minuten |\n| Abstimmen, Spiel zu den Wirkungen | 20 |\n| Ørsted, mit echtem Kompass | 15 |\n| Elektro­magnet bauen und zählen | 40 |\n| Dauer­magnet oder Elektro­magnet | 10 |\n| Klingel | 15 |\n| Üben | 30 |\n\n**Material je Gruppe:** Eisennagel (etwa 10 cm), 2 m isolierter Kupferdraht, Flachbatterie, zehn Büroklammern, Kompass.\n\n**Das glauben viele:** „Der Strom fließt durch den Nagel.“ Der Draht ist isoliert, der Nagel wird nur magnetisch. „Kupfer wird von Magneten angezogen.“ Mit einem Kühlschrankmagneten prüfen lassen.\n\n**Hintergrund:** Der Eisenkern verstärkt das Feld der Spule, weil sich im Eisen viele kleine Magnete ausrichten (Lernpfad „Magnete“). Nach dem Ausschalten bleibt der Nagel oft ein wenig magnetisch. Die Zahlen in der Animation sind vereinfacht. Im echten Versuch wächst die Zahl der Klammern nicht so gleichmäßig.\n\n**Berufe:** Elektrotechnik, Mechatronik, Schrottwirtschaft, Medizintechnik (MRT).\n\n**Sicherheit:** Spule mit wenig Windungen ist fast ein Kurzschluss. Immer nur einige Sekunden einschalten.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Auf dem Schrottplatz hebt ein Kran ein ganzes Auto, ohne Haken und ohne Zange. Dann lässt er es einfach fallen. Wie geht das?**\n\n| | Meine Vermu­tung |\n| A | In der Scheibe ist ein starker Dauer­magnet. |\n| B | In der Scheibe fließt Strom, darum ist sie ein Magnet. |\n| C | Die Scheibe saugt das Auto mit Luft an. |\n| D | Die Scheibe ist elektrisch geladen wie ein geriebener Luftballon. |\n\nÜberleg: Welche Vermutungen erklären auch, dass das Auto wieder herunterfällt?"
   },
   {
    "typ": "text",
    "titel": "Welche Wirkung ist das?",
    "text": "**Strom sieht man nicht. Man erkennt ihn nur an dem, was er bewirkt.** Sieben Geräte, vier Wirkungen.\n\n[[Animation puwirkung]]\n\n[[Klick]]\n\n| Wirkung | Beispiele |\n| Wärme | [[+]] Toaster, Föhn, Herdplatte |\n| Licht | [[+]] LED, Bildschirm |\n| Magnet | [[+]] Lautsprecher, Motor, Klingel |\n| chemisch | [[+]] Akku laden, versilbern |\n\n[[Klick]]\n\n**Suchauftrag:** Finde zu Hause oder in der Klasse zu jeder Wirkung ein weiteres Gerät."
   },
   {
    "typ": "text",
    "titel": "Eine Entdeckung im Hörsaal",
    "text": "**Kopenhagen, 1820.** Hans Christian Ørsted schaltet bei einer Vorlesung einen Strom ein. Zufällig liegt ein Kompass unter dem Draht. Was macht die Nadel?\n\n[[Animation puoersted]]\n\n[[Klick]]\n\nBis dahin dachte man: Strom und Magnete haben nichts miteinander zu tun.\n\n[[Klick]]\n\n> **Jeder elektrische Strom hat ein Magnetfeld.** Schaltet man den Strom aus, ist das Magnetfeld weg.\n\n[[Klick]]\n\n**Nachmachen:** Halte ein Kabel über einen Kompass und tippe damit **ganz kurz** an die zweite Zunge der Flachbatterie. Das ist ein Kurzschluss, also höchstens eine Sekunde."
   },
   {
    "typ": "text",
    "titel": "Forschen: Bau dir einen Elektromagneten",
    "text": "**Wickelt man den Draht oft um einen Nagel, wird aus dem schwachen Magnetfeld ein starkes.** Wovon hängt es ab, wie stark er ist?\n\n[[Animation puspule]]\n\n[[Klick]]\n\nÄndert immer **nur eine** Sache. Alles andere bleibt gleich.\n\n| Ich ändere | Gleich bleibt | Magnet |\n| die Windungen | [[+]] Strom und Nagel | [[+]] mehr: stärker |\n| die Strom­stärke | [[+]] Windungen und Nagel | [[+]] mehr: stärker |\n| den Kern | [[+]] Windungen und Strom | [[+]] mit Eisen viel stärker |\n\n[[Klick]]\n\n> Ein **Elektromagnet** ist eine Spule mit Eisenkern.\n> Er wird stärker durch **mehr Windungen**, **mehr Strom** und einen **Kern aus Eisen**.\n> Man kann ihn **ein- und ausschalten**.\n\n[[Klick]]\n\n**Mit echtem Material:** Eisennagel, 2 m isolierter Draht, Flachbatterie, Büroklammern. Zähle nach 10, 20 und 30 Windungen. Nur kurz einschalten, der Draht wird warm."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-em-wirkung-ein",
     "pu3-em-stark-mc",
     "pu3-em-oersted-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Dauermagnet oder Elektromagnet?",
    "text": "**Beide ziehen Eisen an. Wozu braucht man dann zwei Arten?**\n\n| | Dauer­magnet | Elektro­magnet |\n| braucht Strom | [[+]] nein | [[+]] ja |\n| aus­schaltbar | [[+]] nein | [[+]] ja |\n| Stärke ver­änderbar | [[+]] nein | [[+]] ja |\n| Pole ver­tauschen | [[+]] nur durch Umdrehen | [[+]] Strom­richtung ändern |\n| gut für | [[+]] Kompass, Kühl­schrank | [[+]] Kran, Türöffner |"
   },
   {
    "typ": "text",
    "titel": "Die Klingel, die sich selbst ausschaltet",
    "text": "**Du drückst einmal und es läutet viele Male. Warum bleibt der Klöppel nicht einfach an der Glocke kleben?** Schau auf den roten Kontakt.\n\n[[Animation puklingel]]\n\n[[Klick]]\n\nBring die Sätze in die richtige Reihenfolge, dann deck auf.\n\n| | |\n| 1 | [[+]] Der Kreis ist geschlossen, die Spule wird zum Magneten. |\n| 2 | [[+]] Sie zieht den Klöppel an, er schlägt auf die Glocke. |\n| 3 | [[+]] Dabei reißt der Kontakt ab, der Strom ist weg. |\n| 4 | [[+]] Die Feder holt den Klöppel zurück, der Kontakt schließt wieder. |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-em-tuer-mc",
     "pu3-em-vergleich-ein",
     "pu3-em-messung-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Wirkungen des Stroms | Wärme, Licht, Magnet, chemisch |\n> | Ørsted 1820 | Jeder Strom hat ein Magnet­feld. |\n> | Elektro­magnet | Spule mit Eisenkern, ein- und ausschaltbar |\n> | stärker wird er durch | mehr Windungen, mehr Strom, Eisenkern |\n\n**Rückblick:** Beim Kran war B richtig. Was müsste der Kranführer tun, wenn A stimmen würde und er das Auto wieder loswerden will?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-em-st-mc",
     "pu3-em-st-fair-mc",
     "pu3-em-st-klingel-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-emagnet-l",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Wirkungen des Stroms und Elektromagnet",
  "beschr": "Vier Wirkungen erkennen, Ørsteds Entdeckung nachmachen, einen Elektromagneten bauen und eine Klingel verstehen. Mit dem Spiel „Welche Wirkung?“. Etwa 150 Minuten.",
  "thema": "Stromkreis",
  "leicht": "v-pu3-emagnet",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Immer nur eine Sache ändern. Das am besten laut sagen lassen: „Ich ändere … Alles andere bleibt gleich.“\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 4. Klingel und Vergleich sind Ausbau.\n\n| Ablauf | Minuten |\n| Abstimmen, Spiel zu den Wirkungen | 20 |\n| Ørsted, mit echtem Kompass | 15 |\n| Elektro­magnet bauen und zählen | 40 |\n| Dauer­magnet oder Elektro­magnet | 10 |\n| Klingel | 15 |\n| Üben | 30 |\n\n**Material je Gruppe:** Eisennagel (etwa 10 cm), 2 m isolierter Kupferdraht, Flachbatterie, zehn Büroklammern, Kompass.\n\n**Das glauben viele:** „Der Strom fließt durch den Nagel.“ Der Draht ist isoliert, der Nagel wird nur magnetisch. „Kupfer wird von Magneten angezogen.“ Mit einem Kühlschrankmagneten prüfen lassen.\n\n**Hintergrund:** Der Eisenkern verstärkt das Feld der Spule, weil sich im Eisen viele kleine Magnete ausrichten (Lernpfad „Magnete“). Nach dem Ausschalten bleibt der Nagel oft ein wenig magnetisch. Die Zahlen in der Animation sind vereinfacht. Im echten Versuch wächst die Zahl der Klammern nicht so gleichmäßig.\n\n**Berufe:** Elektrotechnik, Mechatronik, Schrottwirtschaft, Medizintechnik (MRT).\n\n**Sicherheit:** Spule mit wenig Windungen ist fast ein Kurzschluss. Immer nur einige Sekunden einschalten.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Ein Kran hebt ein ganzes Auto, ohne Haken. Dann lässt er es fallen. Wie geht das?**\n\n| | Ich glaube |\n| A | In der Scheibe ist ein starker Dauer­magnet. |\n| B | In der Scheibe fließt Strom, darum ist sie ein Magnet. |\n| C | Die Scheibe saugt das Auto mit Luft an. |\n| D | Die Scheibe ist geladen wie ein geriebener Luftballon. |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| die Spule | ein Draht, der oft im Kreis gewickelt ist |\n| die Windung | einmal herum |\n| der Eisenkern | das Eisen in der Mitte |\n| der Dauer­magnet | ein Magnet, der immer wirkt |"
   },
   {
    "typ": "text",
    "titel": "Welche Wirkung ist das?",
    "text": "**Strom sieht man nicht. Man merkt nur, was er macht.** Sieben Geräte, vier Wirkungen.\n\n[[Animation puwirkung]]\n\n[[Klick]]\n\n| Wirkung | Beispiele |\n| Wärme | [[+]] Toaster, Föhn |\n| Licht | [[+]] LED, Bildschirm |\n| Magnet | [[+]] Motor, Klingel |\n| chemisch | [[+]] Akku laden |"
   },
   {
    "typ": "text",
    "titel": "Eine Entdeckung im Hörsaal",
    "text": "**1820: Hans Christian Ørsted schaltet einen Strom ein. Daneben liegt ein Kompass.** Was macht die Nadel?\n\n[[Animation puoersted]]\n\n[[Klick]]\n\nDie Nadel dreht sich. Der Strom wirkt also wie ein Magnet.\n\n[[Klick]]\n\n> **Jeder elektrische Strom hat ein Magnetfeld.** Schaltet man den Strom aus, ist das Magnetfeld weg."
   },
   {
    "typ": "text",
    "titel": "Forschen: Bau dir einen Elektromagneten",
    "text": "**Ein Draht um einen Nagel, dazu Strom: Fertig ist der Elektromagnet.** Wie wird er stärker?\n\n[[Animation puspule]]\n\n[[Klick]]\n\n| Ich nehme | Der Magnet ist |\n| mehr Windungen | [[+]] stärker |\n| mehr Strom | [[+]] stärker |\n| keinen Eisenkern | [[+]] viel schwächer |\n\n[[Klick]]\n\n> Ein **Elektromagnet** ist eine Spule mit Eisenkern.\n> Man kann ihn **ein- und ausschalten**.\n\n[[Klick]]\n\n**Baut selbst einen:** Eisennagel, 2 m isolierter Draht, Flachbatterie. Wie viele Büroklammern hält er bei 10, 20 und 30 Windungen? Nur kurz einschalten, der Draht wird warm."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-em-wirkung-ein-l",
     "pu3-em-stark-mc-l",
     "pu3-em-oersted-luecke-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Dauermagnet oder Elektromagnet?",
    "text": "**Beide ziehen Eisen an. Was ist der Unterschied?**\n\n| | Dauer­magnet | Elektro­magnet |\n| braucht Strom | [[+]] nein | [[+]] ja |\n| kann man ausschalten | [[+]] nein | [[+]] ja |\n| gut für | [[+]] Kompass | [[+]] Kran |"
   },
   {
    "typ": "text",
    "titel": "Die Klingel, die sich selbst ausschaltet",
    "text": "**Du drückst einmal, und es läutet viele Male. Warum?** Schau auf den roten Kontakt.\n\n[[Animation puklingel]]\n\n[[Klick]]\n\n| | Das passiert |\n| 1 | [[+]] Strom fließt, die Spule ist ein Magnet. |\n| 2 | [[+]] Sie zieht den Klöppel an: Ding! |\n| 3 | [[+]] Dabei geht der Kreis auf, der Strom ist weg. |\n| 4 | [[+]] Die Feder holt den Klöppel zurück. Der Kreis ist wieder zu. |\n\nDann geht es wieder bei 1 los."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-em-tuer-mc-l",
     "pu3-em-vergleich-ein-l",
     "pu3-em-messung-tab-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Wirkungen des Stroms | Wärme, Licht, Magnet, chemisch |\n> | Ørsted 1820 | Jeder Strom hat ein Magnet­feld. |\n> | Elektro­magnet | Spule mit Eisenkern, ein- und ausschaltbar |\n> | stärker wird er durch | mehr Windungen, mehr Strom, Eisenkern |\n\n**Rückblick:** Beim Kran war B richtig. Ergänze: „Schaltet man den Strom aus, dann …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-em-st-mc-l",
     "pu3-em-st-fair-mc-l",
     "pu3-em-st-klingel-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-gefahren",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Gefahren und Schutz",
  "beschr": "Ein Suchbild mit sechs Gefahren, Sicherung und FI verstehen, richtig handeln bei einem Stromunfall. Mit dem Spiel „Sechs Gefahren“. Etwa 140 Minuten.",
  "thema": "Stromkreis",
  "lehr": "**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 4, 6 und 8.\n\n| Ablauf | Minuten |\n| Abstimmen, Suchbild | 20 |\n| Strom und Körper | 15 |\n| Sicherung, Stahlwolle | 30 |\n| FI und Schutz­leiter | 30 |\n| Stromunfall | 15 |\n| Üben | 30 |\n\n**Nur die Lehrkraft:** Stahlwolle (fein, 000) auf feuerfester Unterlage, Flachbatterie, Schutzbrille, Wasser oder Löschdecke bereit. Nur wenige Fäden nehmen, Abstand zur Klasse halten.\n\n**Das glauben viele:** „Die Sicherung schützt mich vor einem Stromschlag.“ Sie schützt die Leitung. Für Menschen ist der FI da.\n\n**Hintergrund:** Die Grenzen in mA sind grobe Richtwerte für Wechselstrom durch den ganzen Körper und hängen von Dauer und Weg ab. In der Animation sind Elektronen gezeichnet, die im Kreis wandern. Im Stromnetz pendeln sie in Wirklichkeit hin und her. Der Vergleich im FI funktioniert genauso. Ein echter 16-A-Schalter verträgt 17 A noch eine Weile und schaltet erst ab, wenn es länger dauert. Die Animation schaltet sofort ab.\n\n**Berufe:** Elektrikerin und Elektriker, Brandschutz, Rettungsdienst.\n\n**Fächer verbinden:** Erste Hilfe (Biologie), Verbraucherbildung.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Auf einer Hochspannungsleitung sitzt ein Vogel. Warum passiert ihm nichts?**\n\n| | Meine Vermu­tung |\n| A | Seine Füße leiten nicht. |\n| B | Die Leitung ist mit Kunst­stoff überzogen. |\n| C | Er berührt nur einen Draht, es gibt keinen Weg zu einem zweiten Punkt. |\n| D | In der Leitung fließt gerade kein Strom. |\n\nDenk an den geschlossenen Kreis, bevor du abstimmst."
   },
   {
    "typ": "text",
    "titel": "Sechs Gefahren",
    "text": "**In dieser Wohnung ist einiges nicht in Ordnung. Findest du alles?**\n\n[[Animation pugefahr]]\n\n[[Klick]]\n\n**Hausübung:** Geh mit einem Erwachsenen durch eure Wohnung. Was ist gut gelöst? Was würdest du ändern? (Nur schauen, nichts angreifen.)"
   },
   {
    "typ": "text",
    "titel": "Was macht Strom mit dem Körper?",
    "text": "**Auch dein Körper leitet Strom, er besteht großteils aus Salzwasser.** Die Muskeln werden von winzigen Strömen gesteuert. Kommt ein Strom von außen, verkrampfen sie.\n\n[[Klick]]\n\n| Strom­stärke | Wirkung |\n| 1 mA | [[+]] leichtes Kribbeln |\n| 10 mA | [[+]] Muskeln verkrampfen, man kann nicht mehr loslassen |\n| 50 mA | [[+]] Das Herz kann aus dem Takt kommen: Lebensgefahr |\n\nZum Vergleich: Durch ein Glühlämpchen fließen etwa 200 mA.\n\n[[Klick]]\n\n> Mit der **Steckdose** (230 V) darf man nie Versuche machen.\n> Nasse Haut leitet viel besser als trockene."
   },
   {
    "typ": "text",
    "titel": "Die Sicherung",
    "text": "**Vier Geräte an einer Leitung. Welche zwei dürfen nicht gleichzeitig laufen?** Rechne im Kopf, dann schalte ein.\n\n[[Animation pusicher]]\n\n[[Klick]]\n\n> Der **Leitungsschutzschalter** („Sicherung“) schaltet ab, wenn **zu viel Strom** fließt: bei einem Kurzschluss oder bei zu vielen Geräten.\n> Er schützt die **Leitung** vor dem Heißwerden, also vor einem Brand.\n\n[[Klick]]\n\n**Versuch der Lehrkraft:** Ein paar Fäden Stahlwolle werden zwischen zwei Klemmen an eine Flachbatterie angeschlossen. Was seht ihr?\n\n[[Klick]]\n\nDie dünnen Fäden glühen und brennen durch. So funktioniert eine Schmelzsicherung."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-gf-verhalten-ein",
     "pu3-gf-leiste-tab",
     "pu3-gf-vogel-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Der FI rettet Leben",
    "text": "**Die Sicherung schaltet erst bei 16 A ab. Für einen Menschen sind schon 0,05 A gefährlich.** Darum gibt es einen zweiten Schalter.\n\n[[Animation pufi]]\n\n[[Klick]]\n\n> Der **Fehlerstrom-Schutzschalter** (FI) vergleicht den Strom **hin** und **zurück**.\n> Fehlen mehr als 30 mA, schaltet er in einem Augenblick ab. Er schützt **Menschen**.\n\n[[Klick]]\n\n**Daheim nachschauen:** Im Sicherungskasten hat der FI eine Prüftaste („T“). Zweimal im Jahr soll ein Erwachsener sie drücken."
   },
   {
    "typ": "text",
    "titel": "Doppelter Schutz: der dritte Draht",
    "text": "**Warum hat ein Schukostecker zusätzlich zwei Metallstreifen?**\n\n[[Klick]]\n\n| Bauteil | Wozu? |\n| zwei Stifte | [[+]] hin und zurück, das ist der Strom­kreis |\n| Metallstreifen an der Seite (Schutz­leiter) | [[+]] verbindet das Gehäuse mit der Erde |\n| Kunststoffgehäuse | [[+]] isoliert, man kann nichts Gefährliches berühren |\n\n[[Klick]]\n\nBerührt innen ein loser Draht das Metallgehäuse, fließt der Strom über den **Schutzleiter** ab und nicht durch dich. Sicherung oder FI schalten sofort aus."
   },
   {
    "typ": "text",
    "titel": "Was tun bei einem Stromunfall?",
    "text": "**Bring die Schritte in die richtige Reihenfolge. Dann deck auf.**\n\nRettung anrufen (144), Strom abschalten, Erste Hilfe leisten, nicht berühren!\n\n[[Klick]]\n\n| | Was tun? |\n| 1 | [[+]] **Nicht berühren!** Sonst fließt der Strom auch durch dich. |\n| 2 | [[+]] **Strom abschalten:** FI oder Sicherung ausschalten, Stecker ziehen. |\n| 3 | [[+]] **144** anrufen. |\n| 4 | [[+]] **Erste Hilfe** leisten, bis die Rettung kommt. |\n\n[[Klick]]\n\n> Nach jedem Stromschlag zur Ärztin oder zum Arzt, auch wenn man sich gut fühlt."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-gf-schutz-zuord",
     "pu3-gf-fi-mc",
     "pu3-gf-hilfe-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Schutz | schützt vor |\n> | Sicherung | zu viel Strom, Brand |\n> | FI | Strom durch den Menschen |\n> | Schutz­leiter | Spannung am Gehäuse |\n> | Isolierung | Berühren |\n> | du selbst | Strom und Wasser trennen, nichts Kaputtes verwenden |\n\n**Rückblick:** Beim Vogel war C richtig. Warum darf man trotzdem nie auf einen Mast klettern oder in der Nähe einen Drachen steigen lassen?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-gf-st-mc",
     "pu3-gf-st-fi-mc",
     "pu3-gf-st-bad-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-gefahren-l",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Gefahren und Schutz",
  "beschr": "Ein Suchbild mit sechs Gefahren, Sicherung und FI verstehen, richtig handeln bei einem Stromunfall. Mit dem Spiel „Sechs Gefahren“. Etwa 140 Minuten.",
  "thema": "Stromkreis",
  "leicht": "v-pu3-gefahren",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Die vier Schritte beim Stromunfall nachspielen, mit verteilten Rollen. Kinder mit eigenen schlimmen Erlebnissen nicht drängen.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 4, 6 und 8.\n\n| Ablauf | Minuten |\n| Abstimmen, Suchbild | 20 |\n| Strom und Körper | 15 |\n| Sicherung, Stahlwolle | 30 |\n| FI und Schutz­leiter | 30 |\n| Stromunfall | 15 |\n| Üben | 30 |\n\n**Nur die Lehrkraft:** Stahlwolle (fein, 000) auf feuerfester Unterlage, Flachbatterie, Schutzbrille, Wasser oder Löschdecke bereit. Nur wenige Fäden nehmen, Abstand zur Klasse halten.\n\n**Das glauben viele:** „Die Sicherung schützt mich vor einem Stromschlag.“ Sie schützt die Leitung. Für Menschen ist der FI da.\n\n**Hintergrund:** Die Grenzen in mA sind grobe Richtwerte für Wechselstrom durch den ganzen Körper und hängen von Dauer und Weg ab. In der Animation sind Elektronen gezeichnet, die im Kreis wandern. Im Stromnetz pendeln sie in Wirklichkeit hin und her. Der Vergleich im FI funktioniert genauso. Ein echter 16-A-Schalter verträgt 17 A noch eine Weile und schaltet erst ab, wenn es länger dauert. Die Animation schaltet sofort ab.\n\n**Berufe:** Elektrikerin und Elektriker, Brandschutz, Rettungsdienst.\n\n**Fächer verbinden:** Erste Hilfe (Biologie), Verbraucherbildung.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Auf einer Hochspannungsleitung sitzt ein Vogel. Warum passiert ihm nichts?**\n\n| | Ich glaube |\n| A | Seine Füße leiten nicht. |\n| B | Die Leitung ist mit Kunst­stoff überzogen. |\n| C | Er berührt nur einen Draht. |\n| D | In der Leitung fließt gerade kein Strom. |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| die Sicherung | schaltet ab, wenn zu viel Strom fließt |\n| der FI | schützt Menschen |\n| das Gehäuse | die Hülle von einem Gerät |\n| verkrampfen | Die Muskeln werden hart, man kann nicht loslassen. |"
   },
   {
    "typ": "text",
    "titel": "Sechs Gefahren",
    "text": "**In dieser Wohnung sind sechs Dinge gefährlich. Findest du alle?**\n\n[[Animation pugefahr]]\n\n[[Klick]]\n\nSag bei jedem Bild: „Das ist gefährlich, weil …“"
   },
   {
    "typ": "text",
    "titel": "Was macht Strom mit dem Körper?",
    "text": "**Auch dein Körper leitet Strom.** Kommt ein Strom von außen, verkrampfen die Muskeln.\n\n[[Klick]]\n\n| Strom | Was passiert? |\n| 1 mA | [[+]] Es kribbelt. |\n| 10 mA | [[+]] Man kann nicht mehr loslassen. |\n| 50 mA | [[+]] Lebensgefahr für das Herz |\n\nZum Vergleich: Durch ein kleines Lämpchen fließen etwa 200 mA.\n\n[[Klick]]\n\n> Mit der **Steckdose** (230 V) darf man nie Versuche machen.\n> Nasse Haut leitet viel besser als trockene."
   },
   {
    "typ": "text",
    "titel": "Die Sicherung",
    "text": "**Vier Geräte, eine Leitung. Welche zwei dürfen nicht gleichzeitig laufen?** Zähl zusammen, dann schalte ein.\n\n[[Animation pusicher]]\n\n[[Klick]]\n\n> Die **Sicherung** schaltet ab, wenn **zu viel Strom** fließt.\n> Sie schützt die **Leitung**, damit es nicht brennt."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-gf-verhalten-ein-l",
     "pu3-gf-leiste-tab-l",
     "pu3-gf-vogel-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Der FI rettet Leben",
    "text": "**Die Sicherung schützt nur die Leitung. Wer schützt dich?**\n\n[[Animation pufi]]\n\n[[Klick]]\n\n> Der **FI** vergleicht den Strom **hin** und **zurück**.\n> Fehlt etwas, schaltet er sofort ab. Er schützt **Menschen**.\n\n[[Klick]]\n\n**Daheim nachschauen:** Der FI hat eine Taste mit „T“. Ein Erwachsener soll sie zweimal im Jahr drücken."
   },
   {
    "typ": "text",
    "titel": "Doppelter Schutz: der dritte Draht",
    "text": "**Ein Schukostecker hat zwei Stifte und zwei Metallstreifen. Wozu?**\n\n[[Klick]]\n\n| Teil | Wozu? |\n| zwei Stifte | [[+]] Strom hin und zurück |\n| Metallstreifen | [[+]] leitet gefährlichen Strom in die Erde |\n| Hülle aus Kunst­stoff | [[+]] Man berührt nichts Gefährliches. |\n\n[[Klick]]\n\nDie Metallstreifen gehören zum **Schutzleiter**. Ist ein Gerät kaputt, fließt der Strom dort weg und nicht durch dich."
   },
   {
    "typ": "text",
    "titel": "Was tun bei einem Stromunfall?",
    "text": "**Was tun bei einem Stromunfall?** Bringt es in die richtige Reihenfolge:\n\n144 anrufen, Strom abschalten, Erste Hilfe, nicht berühren!\n\n[[Klick]]\n\n| | Was tun? |\n| 1 | [[+]] **Nicht berühren!** |\n| 2 | [[+]] **Strom abschalten:** FI oder Sicherung aus |\n| 3 | [[+]] **144** anrufen |\n| 4 | [[+]] **Erste Hilfe** leisten |\n\n[[Klick]]\n\n> Nach jedem Stromschlag zur Ärztin oder zum Arzt, auch wenn man sich gut fühlt."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-gf-schutz-zuord-l",
     "pu3-gf-fi-mc-l",
     "pu3-gf-hilfe-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Schutz | schützt vor |\n> | Sicherung | zu viel Strom, Brand |\n> | FI | Strom durch den Menschen |\n> | Schutz­leiter | Spannung am Gehäuse |\n> | du selbst | Strom und Wasser trennen, nichts Kaputtes verwenden |\n\n**Rückblick:** Beim Vogel war C richtig. Sag die vier Schritte bei einem Stromunfall ohne hinzuschauen auf."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-gf-st-mc-l",
     "pu3-gf-st-fi-mc-l",
     "pu3-gf-st-bad-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-motor",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Elektromotor und Generator",
  "beschr": "Verstehen, warum sich ein Motor dreht, den einfachsten Motor der Welt bauen und ihn umgekehrt als Generator verwenden. Etwa 190 Minuten.",
  "thema": "Elektromotor und Generator",
  "lehr": "**Zeit:** 4 Stunden. Kernweg: Schritte 1, 2, 5 und 6. Der Motorbau ist das Erlebnis, aber er braucht Geduld.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Warum dreht sich ein Motor? | 20 |\n| Motor bauen | 60 |\n| Generator | 20 |\n| Zwei Richtungen, zwei Motoren | 25 |\n| Üben | 40 |\n\n**Material je Gruppe:** Monozelle (D) oder Mignonzelle, runder Magnet, 50 cm Kupferlackdraht (0,5 bis 0,8 mm), zwei große Büroklammern, Gummiring, Schleifpapier. Für die ganze Klasse: zwei kleine Spielzeugmotoren, zwei Kabel, Fahrraddynamo.\n\n**Wenn der Motor nicht läuft:** Meistens ist der Lack nicht sauber ab oder die Spule nicht ausgewuchtet. Leicht anstoßen, Magnet umdrehen.\n\n**Das glauben viele:** „Ein Generator erzeugt Energie.“ Er wandelt Bewegungsenergie um. Wer Strom entnimmt, muss fester kurbeln. Das führt zum Lernpfad „Energie bleibt erhalten“.\n\n**Hintergrund:** Die Animation zeigt die Spule als Elektromagneten. Das genügt für die 3. Klasse. Die Kraft auf den Leiter kommt erst in der Oberstufe. Viele moderne Motoren drehen den Magneten und lassen die Spulen ruhen.\n\n**Berufe:** Mechatronik, Kraftwerkstechnik, Kfz-Technik.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Im E-Scooter steckt ein Elektromotor. Beim Bremsen wird der Akku wieder ein wenig geladen. Wie geht das?**\n\n| | Meine Vermu­tung |\n| A | Im Scooter ist zusätzlich ein zweites Gerät, das Strom macht. |\n| B | Derselbe Motor arbeitet beim Bremsen umgekehrt und macht Strom. |\n| C | Die Bremse reibt, und aus der Wärme wird Strom. |\n| D | Das stimmt nicht, ein Motor braucht immer nur Strom. |\n\nSchreib deinen Buchstaben ins Heft."
   },
   {
    "typ": "text",
    "titel": "Warum dreht sich ein Motor?",
    "text": "**Zwei Dauermagnete, dazwischen eine Spule. Fließt Strom, ist auch die Spule ein Magnet.** Überleg zuerst: Dreht sie sich immer weiter oder bleibt sie stehen?\n\n[[Animation pumotor]]\n\n[[Klick]]\n\n**Ohne Umpolen** bleibt sie stehen, sobald Nordpol und Südpol einander gegenüberstehen.\n\n[[Klick]]\n\n> Ein **Elektromotor** dreht sich, weil sich Pole anziehen und abstoßen.\n> Nach jeder halben Drehung wird die **Stromrichtung umgekehrt**. Darum hört er nicht auf."
   },
   {
    "typ": "text",
    "titel": "Bau den einfachsten Motor der Welt",
    "text": "**Batterie, Magnet, zwei Büroklammern und ein Stück Draht. Mehr braucht es nicht.**\n\n| | So geht es |\n| 1 | Wickelt 50 cm Kupferlackdraht zehnmal um eine Batterie. Zieht die Spule ab und lasst an zwei Seiten je 3 cm gerade wegstehen. |\n| 2 | Ein Ende rundherum blank schaben, das andere **nur auf der oberen Hälfte**. |\n| 3 | Biegt zwei Büro­klammern zu Haltern und befestigt sie mit einem Gummiring an den Polen der Batterie. |\n| 4 | Magnet auf die Batterie, Spule einlegen, leicht anstoßen. |\n\n[[Klick]]\n\n**Warum nur die halbe Seite blank?**\n\n[[Klick]]\n\nSo fließt nur bei der halben Drehung Strom. Die andere Hälfte dreht die Spule mit Schwung weiter. Das ersetzt das Umpolen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-mo-teile-zuord",
     "pu3-mo-umpolen-mc",
     "pu3-mo-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Und umgekehrt?",
    "text": "**Ein Motor macht aus Strom Bewegung. Geht es auch andersherum?** Dreh den Magneten vor der Spule und schau auf den Zeiger.\n\n[[Animation pugen]]\n\n[[Klick]]\n\n| Magnet | Spule |\n| Der Magnet steht. | [[+]] keine Spannung |\n| Der Magnet dreht sich. | [[+]] Der Zeiger schlägt hin und her aus. |\n| Er dreht sich schneller. | [[+]] mehr Spannung, die Lampe ist heller |\n\n[[Klick]]\n\n> Ein **Generator** macht aus Bewegung Strom.\n> **Bewegt** sich ein Magnet bei einer Spule, entsteht in ihr eine Spannung."
   },
   {
    "typ": "text",
    "titel": "Zwei Richtungen, eine Maschine",
    "text": "**Motor und Generator sind gleich gebaut.** Nur die Richtung ist anders.\n\n[[Bild pu-mo-paar]]\n\n[[Klick]]\n\n| Motor | Generator |\n| [[+]] Wasch­maschine | [[+]] Windrad |\n| [[+]] E-Scooter beim Anfahren | [[+]] E-Scooter beim Bremsen |\n| [[+]] Ventilator | [[+]] Fahrrad­dynamo |\n| [[+]] Lift nach oben | [[+]] Wasser­kraftwerk |\n\n[[Klick]]\n\n**Versuch:** Verbindet zwei kleine Motoren mit zwei Kabeln. Dreht einen mit der Hand. Was macht der andere?\n\n[[Klick]]\n\nEr dreht sich auch. Der erste ist der Generator, der zweite der Motor."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-mo-richtung-ein",
     "pu3-mo-dynamo-mc",
     "pu3-mo-wind-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Motor | Strom hinein, Bewegung heraus |\n> | Generator | Bewegung hinein, Strom heraus |\n> | Umpolen | damit der Motor nicht stehen bleibt |\n> | mehr Spannung | schneller drehen, stärkerer Magnet, mehr Windungen |\n\n**Rückblick:** Beim E-Scooter war B richtig. Das nennt man Rekuperation. Welche Fahrzeuge in Österreich machen das noch?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-mo-st-mc",
     "pu3-mo-st-gen-mc",
     "pu3-mo-st-hand-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-motor-l",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Elektromotor und Generator",
  "beschr": "Verstehen, warum sich ein Motor dreht, den einfachsten Motor der Welt bauen und ihn umgekehrt als Generator verwenden. Etwa 190 Minuten.",
  "thema": "Elektromotor und Generator",
  "leicht": "v-pu3-motor",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Die zwei verbundenen Spielzeugmotoren sind der beste Beweis: Dieselbe Maschine kann beides. Beim Motorbau helfen vorbereitete Drahtringe.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 4 Stunden. Kernweg: Schritte 1, 2, 5 und 6. Der Motorbau ist das Erlebnis, aber er braucht Geduld.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Warum dreht sich ein Motor? | 20 |\n| Motor bauen | 60 |\n| Generator | 20 |\n| Zwei Richtungen, zwei Motoren | 25 |\n| Üben | 40 |\n\n**Material je Gruppe:** Monozelle (D) oder Mignonzelle, runder Magnet, 50 cm Kupferlackdraht (0,5 bis 0,8 mm), zwei große Büroklammern, Gummiring, Schleifpapier. Für die ganze Klasse: zwei kleine Spielzeugmotoren, zwei Kabel, Fahrraddynamo.\n\n**Wenn der Motor nicht läuft:** Meistens ist der Lack nicht sauber ab oder die Spule nicht ausgewuchtet. Leicht anstoßen, Magnet umdrehen.\n\n**Das glauben viele:** „Ein Generator erzeugt Energie.“ Er wandelt Bewegungsenergie um. Wer Strom entnimmt, muss fester kurbeln. Das führt zum Lernpfad „Energie bleibt erhalten“.\n\n**Hintergrund:** Die Animation zeigt die Spule als Elektromagneten. Das genügt für die 3. Klasse. Die Kraft auf den Leiter kommt erst in der Oberstufe. Viele moderne Motoren drehen den Magneten und lassen die Spulen ruhen.\n\n**Berufe:** Mechatronik, Kraftwerkstechnik, Kfz-Technik.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Im E-Scooter ist ein Elektromotor. Beim Bremsen wird der Akku ein wenig geladen. Wie geht das?**\n\n| | Ich glaube |\n| A | Im Scooter ist noch ein zweites Gerät. |\n| B | Der Motor arbeitet beim Bremsen umgekehrt und macht Strom. |\n| C | Die Bremse wird warm, und die Wärme macht Strom. |\n| D | Das stimmt nicht. Ein Motor braucht immer nur Strom. |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| der Motor | macht aus Strom Bewegung |\n| der Generator | macht aus Bewegung Strom |\n| umpolen | den Strom in die andere Richtung schicken |\n| der Akku | eine Batterie zum Aufladen |"
   },
   {
    "typ": "text",
    "titel": "Warum dreht sich ein Motor?",
    "text": "**In einem Motor ist eine Spule zwischen zwei Magneten.** Fließt Strom, ist auch die Spule ein Magnet. Was passiert?\n\n[[Animation pumotor]]\n\n[[Klick]]\n\n| | Die Spule |\n| ohne Umpolen | [[+]] bleibt bald stehen |\n| mit Umpolen | [[+]] dreht sich weiter |\n\n[[Klick]]\n\n> Ein **Elektromotor** dreht sich, weil sich Pole anziehen und abstoßen.\n> Nach jeder halben Drehung wird der Strom **umgepolt**."
   },
   {
    "typ": "text",
    "titel": "Bau den einfachsten Motor der Welt",
    "text": "**Baut einen Motor aus einer Batterie, einem Magneten, zwei Büroklammern und Kupferlackdraht.**\n\n| | So geht es |\n| 1 | Wickelt den Draht zehnmal um die Batterie. Zieht den Ring ab. Zwei Enden stehen weg. |\n| 2 | Kratzt ein Ende ganz blank. Das andere **nur oben**. |\n| 3 | Biegt zwei Büro­klammern zu Haltern. Gummiring darum! |\n| 4 | Magnet auf die Batterie, Ring einlegen, leicht anstoßen. |\n\n[[Klick]]\n\nEr dreht sich nicht? Prüft: Ist der Ring rund? Sind die Enden wirklich blank? Habt ihr angestoßen?"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-mo-teile-zuord-l",
     "pu3-mo-umpolen-mc-l",
     "pu3-mo-luecke-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Und umgekehrt?",
    "text": "**Ein Motor macht aus Strom Bewegung. Geht es auch umgekehrt?** Dreh den Magneten und schau auf den Zeiger.\n\n[[Animation pugen]]\n\n[[Klick]]\n\n| Der Magnet | Die Lampe |\n| steht | [[+]] dunkel |\n| dreht sich | [[+]] leuchtet |\n| dreht sich schnell | [[+]] leuchtet heller |\n\n[[Klick]]\n\n> Ein **Generator** macht aus Bewegung Strom.\n> **Bewegt** sich ein Magnet bei einer Spule, entsteht in ihr eine Spannung."
   },
   {
    "typ": "text",
    "titel": "Zwei Richtungen, eine Maschine",
    "text": "**Motor und Generator sind gleich gebaut.** Nur die Richtung ist anders.\n\n[[Bild pu-mo-paar]]\n\n[[Klick]]\n\n| | Motor oder Generator? |\n| Ventilator | [[+]] Motor |\n| Windrad | [[+]] Generator |\n| Wasch­maschine | [[+]] Motor |\n| Fahrrad­dynamo | [[+]] Generator |\n\n[[Klick]]\n\n**Versuch:** Verbindet zwei kleine Motoren mit zwei Kabeln. Dreht einen mit der Hand. Der andere dreht sich auch!"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-mo-richtung-ein-l",
     "pu3-mo-dynamo-mc-l",
     "pu3-mo-wind-luecke-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Motor | Strom hinein, Bewegung heraus |\n> | Generator | Bewegung hinein, Strom heraus |\n> | Umpolen | damit der Motor nicht stehen bleibt |\n> | mehr Spannung | schneller drehen, stärkerer Magnet, mehr Windungen |\n\n**Rückblick:** Beim E-Scooter war B richtig. Ergänze: „Beim Anfahren ist er ein …, beim Bremsen ist er ein …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-mo-st-mc-l",
     "pu3-mo-st-gen-mc-l",
     "pu3-mo-st-hand-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-energie",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Energie bleibt erhalten",
  "beschr": "Vom Pendel vor der Nase über die Halfpipe zur wichtigsten Regel der Physik. Dazu: Wie viel Licht kommt aus einer Lampe? Etwa 210 Minuten.",
  "thema": "Energie und Energieerhaltung",
  "lehr": "**Zeit:** 4 bis 5 Stunden. Kernweg: Schritte 1, 2, 3, 5, 6 und 10.\n\n| Ablauf | Minuten |\n| Abstimmen, Pendel vor der Nase | 25 |\n| Energie­formen, Kette | 25 |\n| Halfpipe ohne und mit Reibung | 30 |\n| Wie viel kommt an? | 20 |\n| Forschen mit Bällen | 40 |\n| Üben | 50 |\n\n**Material:** Pendel mit festem Haken in der Decke oder im Turnsaal (zum Beispiel volle Wasserflasche an der Kletterstange), Maßband, verschiedene Bälle.\n\n**Pendel vor der Nase:** Kopf an die Wand lehnen, damit er sich nicht bewegt. Nur loslassen, nie anstoßen. Zuerst die Aufhängung prüfen. Am besten zeigt es die Lehrkraft.\n\n**Das glauben viele:** „Energie wird verbraucht.“ „Oben in der Schaukel hat man keine Energie, weil man stillsteht.“ Kraft und Energie werden oft verwechselt.\n\n**Hintergrund:** Die Zahlen beim Wirkungsgrad sind Richtwerte: Glühlampe rund 5 %, LED 30 bis 50 %, Benzinmotor im Alltag 20 bis 30 %, Elektroauto rund 80 %, Muskeln 20 bis 25 %.\n\n**Fächer verbinden:** Biologie (Nahrungskette), Turnen, Geografie (Kraftwerke).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Eine schwere Kugel hängt an einer langen Schnur. Tom hält sie an seine Nase, lässt los und bleibt stehen. Die Kugel schwingt weg und kommt zurück. Was passiert?**\n\n| | Meine Vermu­tung |\n| A | Sie trifft seine Nase mit voller Wucht. |\n| B | Sie kommt fast bis zur Nase und dreht wieder um. |\n| C | Sie kommt höher zurück und fliegt über seinen Kopf. |\n| D | Sie bleibt auf der anderen Seite oben. |\n\nHättest du den Mut, stehen zu bleiben?"
   },
   {
    "typ": "text",
    "titel": "Die Kugel vor der Nase",
    "text": "**Schau auf die grüne Linie: Wie hoch kommt die Kugel?** Probier dann auch, was beim Anstoßen passiert.\n\n[[Animation pupendel]]\n\n[[Klick]]\n\n| Wo ist die Kugel? | Was hat sie? |\n| ganz oben | [[+]] viel Lageenergie, keine Bewegungs­energie |\n| ganz unten | [[+]] viel Bewegungs­energie, wenig Lageenergie |\n| wieder oben | [[+]] wieder Lageenergie, aber nie mehr als am Start |\n\n[[Klick]]\n\n> Energie wird **umgewandelt**: Lageenergie in Bewegungsenergie und zurück.\n> Dazugewinnen kann man dabei nichts."
   },
   {
    "typ": "text",
    "titel": "Energie hat viele Gesichter",
    "text": "**Energie brauchst du immer, wenn sich etwas bewegen, warm werden oder leuchten soll.**\n\n| Energie­form | Hier steckt sie drin |\n| Lageenergie | [[+]] Wasser im Stausee, Skater oben auf der Rampe |\n| Bewegungs­energie | [[+]] fahrendes Rad, Wind |\n| elektrische Energie | [[+]] kommt aus der Steckdose |\n| chemische Energie | [[+]] Jause, Benzin, Akku |\n| Wärme | [[+]] heiße Suppe, Heizkörper |\n| Lichtenergie | [[+]] Sonnenstrahlen |\n\n[[Klick]]\n\n**Kette legen:** Sonne, Gras, Kuh, Milch, du, Fahrrad. Welche Energieform kommt wo vor?\n\n[[Klick]]\n\nEnergie misst man in **Joule** (J). 1 J brauchst du, um eine Tafel Schokolade einen Meter hochzuheben."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-en-form-ein",
     "pu3-en-wo-mc",
     "pu3-en-tramp-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "In der Halfpipe",
    "text": "**Tom fährt in die Halfpipe. Reibung denken wir uns weg.** Was macht die Summe aus grün und blau?\n\n[[Animation halfpipe]]\n\n[[Klick]]\n\n| | grün | blau | Summe |\n| oben | 1600 J | 0 J | [[+]] 1600 J |\n| halbe Höhe | 800 J | [[+]] 800 J | 1600 J |\n| unten | 0 J | [[+]] 1600 J | 1600 J |\n\n[[Klick]]\n\n> **Energieerhaltung:** Energie geht nicht verloren und entsteht nicht neu. Die **Summe** bleibt gleich."
   },
   {
    "typ": "text",
    "titel": "Und in Wirklichkeit?",
    "text": "**In Wirklichkeit kommt Tom jedes Mal ein bisschen weniger hoch. Ist da Energie verschwunden?**\n\n[[Animation halfpipereib]]\n\n[[Klick]]\n\nRäder, Luft und Boden werden ein klein wenig **warm**. Die Energie ist noch da, aber man kann mit ihr kaum mehr etwas anfangen.\n\n[[Klick]]\n\n> Durch Reibung wird ein Teil zu **Wärme**. Zählt man sie dazu, ist die Summe immer gleich.\n> „Energie verbrauchen“ heißt also: Energie in Wärme umwandeln, die niemand mehr nutzt."
   },
   {
    "typ": "text",
    "titel": "Wie viel kommt an?",
    "text": "**Von 100 J, die man hineinsteckt: Wie viel wird zu dem, was man möchte?** Schätz bei allen fünf, bevor du aufdeckst.\n\n[[Animation pufluss]]\n\n[[Klick]]\n\n> Der **Wirkungsgrad** sagt, welcher Teil der Energie so umgewandelt wird, wie man es möchte.\n> LED: 40 von 100 J, also 40 %."
   },
   {
    "typ": "text",
    "titel": "Forschen: der müde Ball",
    "text": "**Lasst einen Gummiball aus 1 m Höhe fallen. Wie hoch kommt er zurück?** Schätzt zuerst. Filmt mit dem Handy oder schaut genau hin.\n\n| | nach dem 1. Mal | nach dem 2. Mal |\n| geschätzt | | |\n| gemessen | | |\n\n[[Klick]]\n\nTestet auch einen anderen Ball und einen anderen Boden. Ändert immer nur **eines**.\n\n[[Klick]]\n\n**Wo ist die fehlende Energie?**\n\n[[Klick]]\n\nBall und Boden sind ein wenig wärmer geworden, und man hat den Aufprall gehört."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-en-ramp-tab",
     "pu3-en-ball-mc",
     "pu3-en-grad-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Energie | braucht man zum Bewegen, Wärmen und Leuchten |\n> | Umwandlung | aus einer Form wird eine andere |\n> | Erhaltung | Die Summe bleibt immer gleich. |\n> | Reibung | macht aus Bewegung Wärme |\n> | Wirkungs­grad | der Teil, den man nutzen kann |\n\n**Rückblick:** B war richtig. Erklär mit dem Wort „Lageenergie“, warum Toms Nase sicher ist."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-en-st-mc",
     "pu3-en-st-schaukel-mc",
     "pu3-en-st-kuehl-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-energie-l",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Energie bleibt erhalten",
  "beschr": "Vom Pendel vor der Nase über die Halfpipe zur wichtigsten Regel der Physik. Dazu: Wie viel Licht kommt aus einer Lampe? Etwa 210 Minuten.",
  "thema": "Energie und Energieerhaltung",
  "leicht": "v-pu3-energie",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** „Energie verbrauchen“ sagt man im Alltag. Hier heißt es: Sie wird zu Wärme, die niemand mehr nutzt. Beim Versuch mit der Kugel nie anstoßen und stehen bleiben.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 4 bis 5 Stunden. Kernweg: Schritte 1, 2, 3, 5, 6 und 10.\n\n| Ablauf | Minuten |\n| Abstimmen, Pendel vor der Nase | 25 |\n| Energie­formen, Kette | 25 |\n| Halfpipe ohne und mit Reibung | 30 |\n| Wie viel kommt an? | 20 |\n| Forschen mit Bällen | 40 |\n| Üben | 50 |\n\n**Material:** Pendel mit festem Haken in der Decke oder im Turnsaal (zum Beispiel volle Wasserflasche an der Kletterstange), Maßband, verschiedene Bälle.\n\n**Pendel vor der Nase:** Kopf an die Wand lehnen, damit er sich nicht bewegt. Nur loslassen, nie anstoßen. Zuerst die Aufhängung prüfen. Am besten zeigt es die Lehrkraft.\n\n**Das glauben viele:** „Energie wird verbraucht.“ „Oben in der Schaukel hat man keine Energie, weil man stillsteht.“ Kraft und Energie werden oft verwechselt.\n\n**Hintergrund:** Die Zahlen beim Wirkungsgrad sind Richtwerte: Glühlampe rund 5 %, LED 30 bis 50 %, Benzinmotor im Alltag 20 bis 30 %, Elektroauto rund 80 %, Muskeln 20 bis 25 %.\n\n**Fächer verbinden:** Biologie (Nahrungskette), Turnen, Geografie (Kraftwerke).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Eine schwere Kugel hängt an einer Schnur. Tom hält sie an seine Nase und lässt los. Die Kugel schwingt weg und kommt zurück. Was passiert?**\n\n| | Ich glaube |\n| A | Sie trifft fest auf seine Nase. |\n| B | Sie kommt fast bis zur Nase und dreht um. |\n| C | Sie fliegt über seinen Kopf. |\n| D | Sie bleibt auf der anderen Seite oben. |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| die Energie | Man braucht sie zum Bewegen, Wärmen und Leuchten. |\n| die Lage­energie | hat etwas, das oben ist |\n| die Bewegungs­energie | hat etwas, das sich bewegt |\n| umwandeln | aus einer Form eine andere machen |"
   },
   {
    "typ": "text",
    "titel": "Die Kugel vor der Nase",
    "text": "**Schau auf die grüne Linie: Wie hoch kommt die Kugel zurück?**\n\n[[Animation pupendel]]\n\n[[Klick]]\n\n| Die Kugel ist | Sie hat viel |\n| oben | [[+]] Lageenergie |\n| unten | [[+]] Bewegungs­energie |\n| wieder oben | [[+]] Lageenergie, aber nie mehr als am Anfang |\n\n[[Klick]]\n\n> Energie wird **umgewandelt**: Lageenergie in Bewegungsenergie und zurück.\n> Dazugewinnen kann man dabei nichts."
   },
   {
    "typ": "text",
    "titel": "Energie hat viele Gesichter",
    "text": "**Energie steckt in vielen Dingen.**\n\n| Energie­form | Beispiel |\n| Lage­energie | [[+]] Wasser im Stausee |\n| Bewegungs­energie | [[+]] fahrendes Rad |\n| elektrische Energie | [[+]] aus der Steckdose |\n| chemische Energie | [[+]] Jause, Benzin, Akku |\n| Wärme | [[+]] heiße Suppe |\n| Licht | [[+]] Sonnenstrahlen |\n\n[[Klick]]\n\nEnergie misst man in **Joule** (J). Mit 1 J hebst du eine Tafel Schokolade einen Meter hoch."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-en-form-ein-l",
     "pu3-en-wo-mc-l",
     "pu3-en-tramp-luecke-l"
    ]
   },
   {
    "typ": "text",
    "titel": "In der Halfpipe",
    "text": "**Tom fährt in die Halfpipe.** Grün ist die Lageenergie, blau ist die Bewegungsenergie. Zähl beide zusammen.\n\n[[Animation halfpipe]]\n\n[[Klick]]\n\n| | grün | blau | Summe |\n| oben | 1600 J | 0 J | [[+]] 1600 J |\n| halb | 800 J | 800 J | [[+]] 1600 J |\n| unten | 0 J | 1600 J | [[+]] 1600 J |\n\n[[Klick]]\n\n> **Energieerhaltung:** Energie geht nicht verloren und entsteht nicht neu. Die **Summe** bleibt gleich."
   },
   {
    "typ": "text",
    "titel": "Und in Wirklichkeit?",
    "text": "**In Wirklichkeit kommt Tom jedes Mal etwas weniger hoch. Ist Energie verschwunden?**\n\n[[Animation halfpipereib]]\n\n[[Klick]]\n\nNein. Räder, Luft und Boden werden ein wenig **warm**. Reib deine Hände fest aneinander: Du spürst es.\n\n[[Klick]]\n\n> Durch Reibung wird ein Teil zu **Wärme**. Zählt man sie dazu, ist die Summe immer gleich."
   },
   {
    "typ": "text",
    "titel": "Wie viel kommt an?",
    "text": "**Du steckst 100 J in ein Gerät. Wie viel wird zu dem, was du willst?** Schätz zuerst.\n\n[[Animation pufluss]]\n\n[[Klick]]\n\n> Der **Wirkungsgrad** sagt, welchen Teil der Energie man nutzen kann.\n> LED: 40 von 100 J werden Licht, also 40 %. Der Rest wird Wärme."
   },
   {
    "typ": "text",
    "titel": "Forschen: der müde Ball",
    "text": "**Lasst einen Gummiball aus 1 m Höhe fallen. Wie hoch springt er zurück?**\n\n| | 1. Mal | 2. Mal |\n| geschätzt | | |\n| gemessen | | |\n\n[[Klick]]\n\n**Wo ist die fehlende Energie?**\n\n[[Klick]]\n\nBall und Boden sind ein wenig **wärmer**, und man hat den Ball gehört."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-en-ramp-tab-l",
     "pu3-en-ball-mc-l",
     "pu3-en-grad-tab-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Energie | braucht man zum Bewegen, Wärmen und Leuchten |\n> | Umwandlung | aus einer Form wird eine andere |\n> | Erhaltung | Die Summe bleibt immer gleich. |\n> | Reibung | macht aus Bewegung Wärme |\n> | Wirkungs­grad | der Teil, den man nutzen kann |\n\n**Rückblick:** B war richtig. Ergänze: „Die Kugel kommt nicht höher zurück, weil sie nicht mehr … bekommt.“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-en-st-mc-l",
     "pu3-en-st-schaukel-mc-l",
     "pu3-en-st-kuehl-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-geraet",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Was steckt in meinem Gerät?",
  "beschr": "Acht Bauteile im Handy finden, Sensoren verstehen und ausrechnen, welches Gerät auf Dauer günstiger ist. Mit Suchspiel und Kaufentscheidung. Etwa 190 Minuten.",
  "thema": "Energie und Energieerhaltung",
  "lehr": "**Zeit:** 4 Stunden. Kernweg: Schritte 1, 2, 3, 5 und 6.\n\n| Ablauf | Minuten |\n| Abstimmen, Was steckt im Handy? | 25 |\n| Messen, entscheiden, handeln, Spiel | 30 |\n| Kosten vergleichen | 20 |\n| Reparieren oder neu? | 20 |\n| Zwei Geräte vergleichen, vorstellen | 60 |\n| Üben | 40 |\n\n**Material:** Prospekte oder Ausdrucke mit Energielabel, ein altes Handy oder ein anderes Elektrogerät zum Zerlegen. **Vorher den Akku entfernen.** Keine Geräte mit Netzteil und keine Bildschirme öffnen, Kondensatoren können geladen sein.\n\n**Ohne eigene Geräte:** Der Vergleich geht auch mit zwei Prospektseiten an der Tafel.\n\n**Hintergrund:** Der Lehrplan verlangt hier auch Verbraucherbildung: Aufbau und Funktion elektronischer Geräte, Kosten, Nachhaltigkeit. Strompreis im Beispiel: 30 Cent je kWh. Beim Handy entfallen je nach Studie rund drei Viertel der Emissionen auf die Herstellung.\n\n**Reparaturen:** Der Bund hat sie mit der Geräte-Retter-Prämie bis Ende 2026 gefördert (50 %, höchstens 130 €). Ob es eine Fortsetzung gibt, bitte auf oesterreich.gv.at nachsehen.\n\n**Fächer verbinden:** Technik und Design, Digitale Grundbildung, Mathematik (Kosten als Funktion der Zeit).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Ein Sensor ist ein Bauteil, das etwas misst, zum Beispiel Licht, Schall oder Bewegung. Wie viele Sensoren stecken in einem Handy?**\n\n| | Meine Vermu­tung |\n| A | gar keiner |\n| B | einer oder zwei |\n| C | etwa fünf |\n| D | mehr als zehn |\n\nSchreib auf, was dein Handy alles „merkt“."
   },
   {
    "typ": "text",
    "titel": "Was steckt im Handy?",
    "text": "**Lies die Frage und tipp auf das richtige Bauteil.** Am Beamer: Zeigt mit dem Finger, bevor jemand tippt.\n\n[[Animation puhandy]]\n\n[[Klick]]\n\n> Ein **Sensor** macht aus Licht, Schall, Bewegung oder Wärme ein elektrisches Signal.\n\n[[Klick]]\n\nWas du schon kennst: Lautsprecher und Vibrationsmotor arbeiten mit **Elektromagneten**, der Kompass spürt das **Magnetfeld** der Erde."
   },
   {
    "typ": "text",
    "titel": "Messen, entscheiden, handeln",
    "text": "**Viele Geräte arbeiten nach demselben Muster.** Deck auf und such den Sensor.\n\n| Gerät | misst | macht |\n| auto­matische Tür | [[+]] Bewegung | [[+]] Motor öffnet die Tür |\n| Heizung | [[+]] Temperatur | [[+]] heizt oder schaltet ab |\n| Straßen­lampe | [[+]] Helligkeit | [[+]] geht am Abend an |\n| Airbag | [[+]] starkes Bremsen | [[+]] bläst sich auf |\n\n[[Klick]]\n\n> **Sensor** misst → **Chip** entscheidet → ein **Motor**, eine **Lampe** oder ein **Lautsprecher** macht etwas.\n\n[[Klick]]\n\n**Spiel:** Drei Personen spielen ein Gerät: eine ist Sensor, eine ist Chip, eine ist Motor. Die Klasse errät, welches Gerät das ist."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-ge-sensor-zuord",
     "pu3-ge-eva-ein",
     "pu3-ge-kuehl-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Billig gekauft, teuer bezahlt?",
    "text": "**Kühlschrank A kostet 200 €, B kostet 320 €. Welchen würdest du kaufen?** Entscheide dich, dann schieb den Regler.\n\n[[Animation pukauf]]\n\n[[Klick]]\n\n| | A | B |\n| Kaufpreis | 200 € | 320 € |\n| Strom im Jahr | 50 € | 20 € |\n| nach 4 Jahren | [[+]] 400 € | [[+]] 400 € |\n| nach 10 Jahren | [[+]] 700 € | [[+]] 520 € |\n\n[[Klick]]\n\n> Ein Gerät kostet beim Kaufen **und** beim Verwenden.\n> Das **Energielabel** zeigt es: **A** (grün) braucht wenig Strom, **G** (rot) viel."
   },
   {
    "typ": "text",
    "titel": "Reparieren oder neu kaufen?",
    "text": "**Das Display ist kaputt. Reparatur 120 €, neues Handy 400 €.** Was spricht wofür?\n\n| | Reparieren | Neu kaufen |\n| Geld | [[+]] 120 € | [[+]] 400 € |\n| Müll | [[+]] fast keiner | [[+]] ein Gerät mehr |\n| Rohstoffe | [[+]] ein neues Display | [[+]] Gold, Kupfer, Kobalt, Lithium und viel Energie |\n| Gerät danach | [[+]] so gut wie vorher | [[+]] neuer und meist schneller |\n\n[[Klick]]\n\nDer größte Teil der Energie für ein Handy wird schon bei der **Herstellung** gebraucht, nicht beim Laden. Je länger du es verwendest, desto besser.\n\n[[Klick]]\n\n**Kaputte Geräte und Akkus gehören nie in den Restmüll.** Akkus können brennen. Geschäfte und Altstoffzentren nehmen sie zurück."
   },
   {
    "typ": "text",
    "titel": "Forschen: zwei Geräte vergleichen",
    "text": "**Sucht zwei Geräte derselben Art**, zum Beispiel zwei Föhne oder zwei Kopfhörer. Im Prospekt, im Geschäft oder daheim.\n\n| | Gerät 1 | Gerät 2 |\n| Preis | | |\n| Leistung in W | | |\n| Energielabel | | |\n| Akku tauschbar? | | |\n| Ersatzteile? Garantie? | | |\n\n[[Klick]]\n\n**Stellt eure Empfehlung in einer Minute vor.** Sagt dazu, was euch am wichtigsten war und warum."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-ge-kosten-tab",
     "pu3-ge-label-mc",
     "pu3-ge-akku-ein"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Sensor | misst und macht ein elektrisches Signal |\n> | Chip | entscheidet, was geschieht |\n> | Kosten | Kaufpreis und Strom zusammen |\n> | Energielabel | A wenig Strom, G viel Strom |\n> | reparieren | spart Rohstoffe, Müll und meist Geld |\n\n**Rückblick:** D war richtig, moderne Handys haben mehr als zehn Sensoren. Welche davon verwenden Apps, ohne dass du es merkst?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-ge-st-mc",
     "pu3-ge-st-kauf-mc",
     "pu3-ge-st-muell-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu3-geraet-l",
  "sek": 1,
  "m": 3,
  "v": 1,
  "titel": "Was steckt in meinem Gerät?",
  "beschr": "Acht Bauteile im Handy finden, Sensoren verstehen und ausrechnen, welches Gerät auf Dauer günstiger ist. Mit Suchspiel und Kaufentscheidung. Etwa 190 Minuten.",
  "thema": "Energie und Energieerhaltung",
  "leicht": "v-pu3-geraet",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Nicht alle Kinder haben ein eigenes Handy oder ein neues. Mit einem alten Gerät aus der Schule arbeiten, nicht vergleichen, wer welches hat.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 4 Stunden. Kernweg: Schritte 1, 2, 3, 5 und 6.\n\n| Ablauf | Minuten |\n| Abstimmen, Was steckt im Handy? | 25 |\n| Messen, entscheiden, handeln, Spiel | 30 |\n| Kosten vergleichen | 20 |\n| Reparieren oder neu? | 20 |\n| Zwei Geräte vergleichen, vorstellen | 60 |\n| Üben | 40 |\n\n**Material:** Prospekte oder Ausdrucke mit Energielabel, ein altes Handy oder ein anderes Elektrogerät zum Zerlegen. **Vorher den Akku entfernen.** Keine Geräte mit Netzteil und keine Bildschirme öffnen, Kondensatoren können geladen sein.\n\n**Ohne eigene Geräte:** Der Vergleich geht auch mit zwei Prospektseiten an der Tafel.\n\n**Hintergrund:** Der Lehrplan verlangt hier auch Verbraucherbildung: Aufbau und Funktion elektronischer Geräte, Kosten, Nachhaltigkeit. Strompreis im Beispiel: 30 Cent je kWh. Beim Handy entfallen je nach Studie rund drei Viertel der Emissionen auf die Herstellung.\n\n**Reparaturen:** Der Bund hat sie mit der Geräte-Retter-Prämie bis Ende 2026 gefördert (50 %, höchstens 130 €). Ob es eine Fortsetzung gibt, bitte auf oesterreich.gv.at nachsehen.\n\n**Fächer verbinden:** Technik und Design, Digitale Grundbildung, Mathematik (Kosten als Funktion der Zeit).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Ein Sensor misst etwas, zum Beispiel Licht oder Schall. Wie viele Sensoren sind in einem Handy?**\n\n| | Ich glaube |\n| A | gar keiner |\n| B | einer oder zwei |\n| C | etwa fünf |\n| D | mehr als zehn |\n\nSchreib drei Dinge auf, die dein Handy „merkt“.\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| der Sensor | ein Bauteil, das etwas misst |\n| der Chip | das Gehirn im Gerät, es entscheidet |\n| das Energielabel | zeigt, wie viel Strom ein Gerät braucht |\n| reparieren | etwas Kaputtes wieder ganz machen |"
   },
   {
    "typ": "text",
    "titel": "Was steckt im Handy?",
    "text": "**Lies die Frage und tipp auf das richtige Teil.**\n\n[[Animation puhandy]]\n\n[[Klick]]\n\n> Ein **Sensor** macht aus Licht, Schall, Bewegung oder Wärme ein elektrisches Signal."
   },
   {
    "typ": "text",
    "titel": "Messen, entscheiden, handeln",
    "text": "**Viele Geräte machen dasselbe: messen, entscheiden, handeln.**\n\n| Gerät | misst | macht |\n| Tür im Geschäft | [[+]] Bewegung | [[+]] geht auf |\n| Heizung | [[+]] Temperatur | [[+]] heizt |\n| Straßen­lampe | [[+]] Helligkeit | [[+]] leuchtet |\n\n[[Klick]]\n\n> **Sensor** misst → **Chip** entscheidet → **Motor** oder **Lampe** macht etwas.\n\n[[Klick]]\n\n**Spiel:** Drei Personen sind ein Gerät: Sensor, Chip und Motor. Die anderen raten."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu3-ge-sensor-zuord-l",
     "pu3-ge-eva-ein-l",
     "pu3-ge-kuehl-luecke-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Billig gekauft, teuer bezahlt?",
    "text": "**Kühlschrank A kostet 200 €, B kostet 320 €. Welchen würdest du kaufen?** Entscheide, dann schieb den Regler.\n\n[[Animation pukauf]]\n\n[[Klick]]\n\n| | A | B |\n| Kaufpreis | 200 € | 320 € |\n| Strom im Jahr | 50 € | 20 € |\n| nach 10 Jahren | [[+]] 700 € | [[+]] 520 € |\n\n[[Klick]]\n\n> Ein Gerät kostet beim Kaufen **und** beim Verwenden.\n> **Energielabel:** **A** (grün) braucht wenig Strom, **G** (rot) viel."
   },
   {
    "typ": "text",
    "titel": "Reparieren oder neu kaufen?",
    "text": "**Das Display ist kaputt. Reparatur 120 €, neues Handy 400 €.** Was spricht wofür?\n\n| | Reparieren | Neu kaufen |\n| Geld | [[+]] 120 € | [[+]] 400 € |\n| Müll | [[+]] fast keiner | [[+]] ein Gerät mehr |\n| danach | [[+]] so gut wie vorher | [[+]] neuer, oft schneller |\n\n[[Klick]]\n\nDie meiste Energie braucht das **Herstellen**, nicht das Laden. Verwende ein Handy also möglichst lange.\n\n[[Klick]]\n\n**Kaputte Geräte und Akkus nie in den Restmüll.** Akkus können brennen. Geschäfte nehmen sie zurück."
   },
   {
    "typ": "text",
    "titel": "Forschen: zwei Geräte vergleichen",
    "text": "**Sucht zwei gleiche Arten von Geräten**, zum Beispiel zwei Föhne im Prospekt.\n\n| | Gerät 1 | Gerät 2 |\n| Preis | | |\n| Leistung in W | | |\n| Energielabel | | |\n\n[[Klick]]\n\n**Stellt es vor:** „Wir würden Gerät … kaufen, weil …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu3-ge-kosten-tab-l",
     "pu3-ge-label-mc-l",
     "pu3-ge-akku-ein-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Sensor | misst und macht ein elektrisches Signal |\n> | Chip | entscheidet, was geschieht |\n> | Kosten | Kaufpreis und Strom zusammen |\n> | Energielabel | A wenig Strom, G viel Strom |\n> | reparieren | spart Rohstoffe, Müll und meist Geld |\n\n**Rückblick:** D war richtig. Nenne drei Sensoren in deinem Handy."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu3-ge-st-mc-l",
     "pu3-ge-st-kauf-mc-l",
     "pu3-ge-st-muell-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-temperatur",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Temperatur und Teilchen",
  "beschr": "Drei Schüsseln täuschen die Hand, Teilchen rasen, eine Brücke wird länger. Was Temperatur wirklich ist. Etwa 140 Minuten.",
  "thema": "Wärmelehre",
  "lehr": "**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 4, 6 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen, Stühle angreifen | 10 |\n| Drei Schüsseln | 25 |\n| Teilchen | 15 |\n| Spiel Temperatur oder Energie | 15 |\n| Brücke, Messgeräte | 30 |\n| Üben | 45 |\n\n**Material je Gruppe:** drei Schüsseln, Thermometer, warmes und kaltes Wasser. Dazu ein Infrarot- und ein Fieberthermometer zum Herzeigen.\n\n**Das glauben viele:** „Metall ist von Natur aus kalt.“ „Die Kälte kommt herein.“ „Wolle wärmt.“ „Mehr Wärme heißt höhere Temperatur.“ Die Begriffe Temperatur, innere Energie und Wärme sauber trennen, das verlangt der Lehrplan.\n\n**Hintergrund:** Die Geschwindigkeiten in der Animation stehen im richtigen Verhältnis (Wurzel aus der absoluten Temperatur). Die Brücke: Stahl dehnt sich je Meter und °C um 0,012 mm aus, also 100 m bei 10 °C um 1,2 cm. Der tiefste Punkt liegt genau bei −273,15 °C.\n\n**Sicherheit:** Warmes Wasser höchstens 40 °C. Infrarotthermometer haben oft einen Zielpunkt-Laser, nicht in Augen richten.\n\n**Fächer verbinden:** Chemie (Teilchenmodell), Biologie (Temperatursinn).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Ein Metallstuhl und ein Holzstuhl stehen seit gestern im selben Zimmer. Der Metallstuhl fühlt sich kälter an. Was zeigt das Thermometer?**\n\n| | Meine Vermu­tung |\n| A | Der Metallstuhl ist wirklich kälter. |\n| B | Beide haben dieselbe Temperatur. |\n| C | Der Holzstuhl ist kälter. |\n| D | Metall hat keine Temperatur. |\n\nGreif zuerst selbst auf Metall und auf Holz. Stimmt dann ab."
   },
   {
    "typ": "text",
    "titel": "Forschen: Drei Schüsseln",
    "text": "**Wie gut ist deine Hand als Thermometer?** Füllt drei Schüsseln: kaltes, lauwarmes und gut warmes Wasser (höchstens 40 °C).\n\n| | So geht es |\n| 1 | Linke Hand ins kalte, rechte Hand ins warme Wasser, 1 Minute lang. |\n| 2 | Dann beide Hände zugleich ins lauwarme Wasser. |\n| 3 | Was meldet die linke Hand, was die rechte? |\n| 4 | Messt alle drei Schüsseln mit dem Thermometer. |\n\n[[Klick]]\n\n| | Sie meldet |\n| linke Hand | [[+]] warm! |\n| rechte Hand | [[+]] kalt! |\n| Thermometer | [[+]] überall im lauwarmen Wasser gleich viel |\n\n[[Klick]]\n\n> Die Haut ist kein Thermometer. Sie spürt, ob Energie **in die Hand hinein** oder **aus ihr heraus** geht.\n\n[[Klick]]\n\nDarum wirkt der Metallstuhl kalt: Metall leitet die Energie schnell aus der Hand weg."
   },
   {
    "typ": "text",
    "titel": "Was ist Temperatur?",
    "text": "**In jedem Stoff bewegen sich die Teilchen, immer.** Schieb den Regler ganz nach links. Gibt es eine tiefste Temperatur?\n\n[[Animation puteilchen]]\n\n[[Klick]]\n\n> Die **Temperatur** sagt, wie heftig sich die Teilchen bewegen.\n> Bei **−273 °C** stehen sie praktisch still. Kälter geht es nicht.\n\n[[Klick]]\n\nGibt es auch eine höchste Temperatur?\n\n[[Klick]]\n\nNein, schneller geht immer noch. Im Inneren der Sonne hat es 15 Millionen °C."
   },
   {
    "typ": "text",
    "titel": "Temperatur oder Energie?",
    "text": "**Alle Teilchen zusammen haben Energie. Sie heißt innere Energie.** Wo steckt mehr davon?\n\n[[Animation puheiss]]\n\n[[Klick]]\n\n> | | hängt ab von |\n> | Temperatur | wie schnell die Teilchen sind |\n> | innere Energie | wie schnell sie sind **und wie viele** es sind |\n\n[[Klick]]\n\n**Wärme** ist Energie, die unterwegs ist. Sie geht von selbst immer vom Heißen zum Kalten."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-tp-hand-mc",
     "pu4-tp-luecke",
     "pu4-tp-energie-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Warum Brücken Lücken haben",
    "text": "**Wärmer heißt: Die Teilchen schwingen stärker und brauchen mehr Platz.** Was bedeutet das für eine 100 m lange Brücke?\n\n[[Animation puausdehn]]\n\n[[Klick]]\n\n> Fast alle Stoffe **dehnen sich aus**, wenn sie wärmer werden.\n\n[[Klick]]\n\n| | Das nützt man aus |\n| Flüssigkeits­thermometer | [[+]] Die Flüssigkeit steigt im Röhrchen. |\n| fester Schraub­verschluss | [[+]] Heißes Wasser darüber, der Deckel wird weiter. |\n| Eisen­bahn­schienen | [[+]] Man schweißt sie bei mittlerer Temperatur fest. |"
   },
   {
    "typ": "text",
    "titel": "Temperatur messen",
    "text": "**Wähle das richtige Messgerät.**\n\n| Gerät | So misst es | Gut für |\n| mit Flüssig­keit | [[+]] Flüssig­keit dehnt sich aus. | [[+]] Zimmer, Wetter |\n| digital | [[+]] Wider­stand ändert sich. | [[+]] Fieber, Küche |\n| Infra­rot | [[+]] fängt Wärme­strahlung auf. | [[+]] heiße Pfanne, ohne Be­rühren |\n\n[[Klick]]\n\n**Messt zu dritt:** Wand, Fenster, Heizkörper, Handfläche, Boden. Schätzt immer zuerst."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-tp-bruecke-tab",
     "pu4-tp-geraet-zuord",
     "pu4-tp-null-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Temperatur | Wie schnell sind die Teilchen? |\n> | innere Energie | Energie aller Teilchen zusammen |\n> | Wärme | geht vom Heißen zum Kalten |\n> | tiefste Tempe­ratur | −273 °C |\n> | Aus­dehnung | wärmer braucht mehr Platz |\n\n**Rückblick:** B war richtig, beide Stühle haben Zimmertemperatur. Und was ist mit einer Mütze: Wärmt sie einen Schneemann?\n\n[[Klick]]\n\nNein. Eine Mütze macht nichts warm, sie bremst nur die Wärme. Der Schneemann schmilzt damit sogar langsamer."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-tp-st-mc",
     "pu4-tp-st-fliese-mc",
     "pu4-tp-st-mische-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-temperatur-l",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Temperatur und Teilchen",
  "beschr": "Drei Schüsseln täuschen die Hand, Teilchen rasen, eine Brücke wird länger. Was Temperatur wirklich ist. Etwa 140 Minuten.",
  "thema": "Wärmelehre",
  "leicht": "v-pu4-temperatur",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Beim Fühlen sagen alle „Das Metall ist kälter“. Erst das Thermometer überzeugt, darum wirklich beide Stühle messen.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 4, 6 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen, Stühle angreifen | 10 |\n| Drei Schüsseln | 25 |\n| Teilchen | 15 |\n| Spiel Temperatur oder Energie | 15 |\n| Brücke, Messgeräte | 30 |\n| Üben | 45 |\n\n**Material je Gruppe:** drei Schüsseln, Thermometer, warmes und kaltes Wasser. Dazu ein Infrarot- und ein Fieberthermometer zum Herzeigen.\n\n**Das glauben viele:** „Metall ist von Natur aus kalt.“ „Die Kälte kommt herein.“ „Wolle wärmt.“ „Mehr Wärme heißt höhere Temperatur.“ Die Begriffe Temperatur, innere Energie und Wärme sauber trennen, das verlangt der Lehrplan.\n\n**Hintergrund:** Die Geschwindigkeiten in der Animation stehen im richtigen Verhältnis (Wurzel aus der absoluten Temperatur). Die Brücke: Stahl dehnt sich je Meter und °C um 0,012 mm aus, also 100 m bei 10 °C um 1,2 cm. Der tiefste Punkt liegt genau bei −273,15 °C.\n\n**Sicherheit:** Warmes Wasser höchstens 40 °C. Infrarotthermometer haben oft einen Zielpunkt-Laser, nicht in Augen richten.\n\n**Fächer verbinden:** Chemie (Teilchenmodell), Biologie (Temperatursinn).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Ein Metallstuhl und ein Holzstuhl stehen seit gestern im selben Zimmer. Der Metallstuhl fühlt sich kälter an. Was zeigt das Thermometer?**\n\n| | Ich glaube |\n| A | Der Metallstuhl ist wirklich kälter. |\n| B | Beide haben dieselbe Temperatur. |\n| C | Der Holzstuhl ist kälter. |\n| D | Metall hat keine Temperatur. |\n\nGreif zuerst selbst auf Metall und auf Holz.\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| das Teilchen | der winzige Baustein von jedem Stoff |\n| schwingen | hin und her zittern |\n| sich ausdehnen | größer werden |\n| leiten | weitergeben |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Drei Schüsseln",
    "text": "**Ist deine Hand ein gutes Thermometer?** Füllt drei Schüsseln: kalt, lauwarm und warm (höchstens 40 °C).\n\n| | So geht es |\n| 1 | Linke Hand ins kalte, rechte Hand ins warme Wasser. 1 Minute warten. |\n| 2 | Dann beide Hände ins lauwarme Wasser. |\n| 3 | Was spürt die linke Hand? Was spürt die rechte? |\n\n[[Klick]]\n\n| | Ich spüre |\n| linke Hand | [[+]] warm! |\n| rechte Hand | [[+]] kalt! |\n\n[[Klick]]\n\n> Die Haut ist kein Thermometer. Sie spürt, ob Energie **in die Hand hinein** oder **aus ihr heraus** geht.\n\n[[Klick]]\n\nMetall leitet die Energie schnell aus der Hand weg. Darum fühlt es sich kalt an."
   },
   {
    "typ": "text",
    "titel": "Was ist Temperatur?",
    "text": "**In jedem Stoff bewegen sich die Teilchen.** Schieb den Regler nach links und nach rechts. Was ändert sich?\n\n[[Animation puteilchen]]\n\n[[Klick]]\n\n| Die Teilchen sind | Der Stoff ist |\n| schnell | [[+]] heiß |\n| langsam | [[+]] kalt |\n\n[[Klick]]\n\n> Die **Temperatur** sagt, wie heftig sich die Teilchen bewegen.\n> Bei **−273 °C** stehen sie praktisch still. Kälter geht es nicht."
   },
   {
    "typ": "text",
    "titel": "Temperatur oder Energie?",
    "text": "**Ein Funke ist viel heißer als eine volle Badewanne. Was hat mehr Energie?**\n\n[[Animation puheiss]]\n\n[[Klick]]\n\n> **Temperatur:** Wie schnell sind die Teilchen?\n> **Innere Energie:** Wie schnell sind sie **und wie viele** sind es?\n\n[[Klick]]\n\n**Wärme** geht von selbst immer vom Heißen zum Kalten."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-tp-hand-mc-l",
     "pu4-tp-luecke-l",
     "pu4-tp-energie-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Warum Brücken Lücken haben",
    "text": "**Wird etwas warm, brauchen die Teilchen mehr Platz.** Was macht dann eine lange Brücke?\n\n[[Animation puausdehn]]\n\n[[Klick]]\n\n> Fast alle Stoffe **dehnen sich aus**, wenn sie wärmer werden.\n\n[[Klick]]\n\n**Trick für daheim:** Geht ein Schraubdeckel nicht auf? Lass heißes Wasser darüberrinnen. Der Deckel wird ein wenig größer."
   },
   {
    "typ": "text",
    "titel": "Temperatur messen",
    "text": "**Welches Thermometer nimmst du?**\n\n| Thermometer | Gut für |\n| mit Flüssigkeit | [[+]] Zimmer und Wetter |\n| digital | [[+]] Fieber und Küche |\n| Infrarot | [[+]] heiße Pfanne, ohne sie zu berühren |\n\n[[Klick]]\n\n**Messt zu dritt:** Wand, Fenster, Heizkörper. Schätzt immer zuerst: „Ich schätze … Grad.“"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-tp-bruecke-tab-l",
     "pu4-tp-geraet-zuord-l",
     "pu4-tp-null-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Temperatur | Wie schnell sind die Teilchen? |\n> | innere Energie | Energie aller Teilchen zusammen |\n> | Wärme | geht vom Heißen zum Kalten |\n> | tiefste Temperatur | −273 °C |\n> | Ausdehnung | wärmer braucht mehr Platz |\n\n**Rückblick:** B war richtig. Ergänze: „Metall fühlt sich kalt an, weil es die Energie …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-tp-st-mc-l",
     "pu4-tp-st-fliese-mc-l",
     "pu4-tp-st-mische-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-schmelzen",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Schmelzen und Verdampfen",
  "beschr": "Die Platte heizt, aber die Temperatur bleibt stehen. Warum? Mit Eisversuch, Teilchen und Alltagsspiel. Etwa 145 Minuten.",
  "thema": "Wärmelehre",
  "lehr": "**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 4, 6, 7 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Zustände | 15 |\n| Eis erwärmen, Diagramm | 40 |\n| Temperatur macht Pause | 15 |\n| Spiel und Verdunsten | 25 |\n| Üben | 45 |\n\n**Material je Gruppe:** Glas, zerkleinertes Eis, Schüssel mit warmem Wasser (40 °C), Thermometer, Uhr. Rühren ist wichtig, sonst misst man an einer Stelle mehr als 0 °C.\n\n**Das glauben viele:** „Der weiße Nebel über dem Topf ist Dampf.“ Nebel sind schon wieder Tröpfchen, Dampf ist unsichtbar. „In den Blasen ist Luft.“ Beim Sieden ist es Wasserdampf. „Mehr Hitze, höhere Siedetemperatur.“\n\n**Hintergrund:** In der Animation heizt die Platte mit 1000 W und ohne Verluste. Eis erwärmen (20 °C) 42 kJ, schmelzen 334 kJ, auf 100 °C erwärmen 419 kJ, verdampfen 2257 kJ. 100 °C gilt auf Meereshöhe, am Großglockner (3798 m) siedet Wasser schon bei etwa 88 °C.\n\n**Sicherheit:** Kein Versuch mit siedendem Wasser in Schülerhand.\n\n**Fächer verbinden:** Chemie (Aggregatzustände), Geografie (Stadtklima).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Nudelwasser kocht schon. Du drehst die Platte noch höher auf. Was passiert mit der Temperatur des Wassers?**\n\n| | Meine Vermu­tung |\n| A | Sie steigt auf 120 °C. |\n| B | Sie bleibt bei 100 °C. |\n| C | Sie sinkt, weil Dampf entweicht. |\n| D | Sie steigt langsam immer weiter. |\n\nWerden die Nudeln dadurch schneller fertig?"
   },
   {
    "typ": "text",
    "titel": "Fest, flüssig, gasförmig",
    "text": "**Es sind immer dieselben Teilchen.** Schalte um und lies den Namen des Übergangs.\n\n[[Animation puzustand]]\n\n[[Klick]]\n\n| Übergang | heißt |\n| fest → flüssig | [[+]] schmelzen |\n| flüssig → fest | [[+]] erstarren |\n| flüssig → gasförmig | [[+]] verdampfen |\n| gasförmig → flüssig | [[+]] kondensieren |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Eis erwärmen",
    "text": "**Ihr braucht ein Glas mit viel Eis und wenig Wasser, ein Thermometer und eine Uhr.** Stellt das Glas in warmes Wasser und rührt ständig um.\n\n| Zeit in min | 0 | 2 | 4 | 6 | 8 | 10 |\n| Temperatur in °C | | | | | | |\n\n[[Klick]]\n\nZeichnet die Werte in ein Diagramm. Was fällt auf?\n\n[[Klick]]\n\nSolange Eis da ist, bleibt das Thermometer nahe bei 0 °C. Erst danach steigt es."
   },
   {
    "typ": "text",
    "titel": "Die Temperatur macht Pause",
    "text": "**1 kg Eis kommt auf die Herdplatte.** Zeichne zuerst mit dem Finger in die Luft, wie die Temperaturkurve verläuft.\n\n[[Animation puschmelz]]\n\n[[Klick]]\n\n> Beim **Schmelzen** und beim **Sieden** bleibt die Temperatur stehen.\n> Die Energie macht die Teilchen dann nicht schneller, sie **trennt** sie voneinander.\n\n[[Klick]]\n\n| Wasser | bei |\n| schmilzt und gefriert | [[+]] 0 °C |\n| siedet und kondensiert | [[+]] 100 °C |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-sm-teilchen-zuord",
     "pu4-sm-kurve-mc",
     "pu4-sm-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Was passiert hier?",
    "text": "**Fünf Bilder aus dem Alltag.** Stimmt mit den Fingern ab: 1 schmelzen, 2 erstarren, 3 verdampfen, 4 kondensieren.\n\n[[Animation puphasen]]"
   },
   {
    "typ": "text",
    "titel": "Schwitzen kühlt",
    "text": "**Gib einen Tropfen Wasser auf den Handrücken und blas darüber.** Was spürst du?\n\n[[Klick]]\n\n> Beim **Verdunsten** nimmt das Wasser Energie mit. Deine Haut wird kühler.\n\n[[Klick]]\n\n| | Was steckt dahinter? |\n| Schwitzen | [[+]] Der Schweiß verdunstet und kühlt dich. |\n| nasser Badeanzug im Wind | [[+]] Viel Wasser verdunstet, dir wird kalt. |\n| Brandblase durch Dampf | [[+]] Dampf kondensiert auf der Haut und gibt die ganze Energie ab. |\n| Bäume in der Stadt | [[+]] Sie verdunsten Wasser und kühlen die Straße. |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-sm-ein",
     "pu4-sm-dampf-mc",
     "pu4-sm-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | fest | Teilchen am festen Platz |\n> | flüssig | gleiten aneinander vorbei |\n> | gas­förmig | fliegen frei |\n> | schmelzen, verdampfen | braucht Energie |\n> | erstarren, konden­sieren | gibt Energie ab |\n> | während­dessen | Die Temperatur bleibt gleich. |\n\n**Rückblick:** B war richtig. Was spart also beim Nudelkochen Strom?\n\n[[Klick]]\n\nZurückdrehen, sobald das Wasser kocht, und Deckel drauf."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-sm-st-mc",
     "pu4-sm-st-eis-mc",
     "pu4-sm-st-brille-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-schmelzen-l",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Schmelzen und Verdampfen",
  "beschr": "Die Platte heizt, aber die Temperatur bleibt stehen. Warum? Mit Eisversuch, Teilchen und Alltagsspiel. Etwa 145 Minuten.",
  "thema": "Wärmelehre",
  "leicht": "v-pu4-schmelzen",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Der Dampf über dem Topf ist unsichtbar. Was man weiß sieht, sind schon wieder kleine Wassertropfen.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 4, 6, 7 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Zustände | 15 |\n| Eis erwärmen, Diagramm | 40 |\n| Temperatur macht Pause | 15 |\n| Spiel und Verdunsten | 25 |\n| Üben | 45 |\n\n**Material je Gruppe:** Glas, zerkleinertes Eis, Schüssel mit warmem Wasser (40 °C), Thermometer, Uhr. Rühren ist wichtig, sonst misst man an einer Stelle mehr als 0 °C.\n\n**Das glauben viele:** „Der weiße Nebel über dem Topf ist Dampf.“ Nebel sind schon wieder Tröpfchen, Dampf ist unsichtbar. „In den Blasen ist Luft.“ Beim Sieden ist es Wasserdampf. „Mehr Hitze, höhere Siedetemperatur.“\n\n**Hintergrund:** In der Animation heizt die Platte mit 1000 W und ohne Verluste. Eis erwärmen (20 °C) 42 kJ, schmelzen 334 kJ, auf 100 °C erwärmen 419 kJ, verdampfen 2257 kJ. 100 °C gilt auf Meereshöhe, am Großglockner (3798 m) siedet Wasser schon bei etwa 88 °C.\n\n**Sicherheit:** Kein Versuch mit siedendem Wasser in Schülerhand.\n\n**Fächer verbinden:** Chemie (Aggregatzustände), Geografie (Stadtklima).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Nudelwasser kocht schon. Du drehst die Platte noch höher auf. Was passiert mit der Temperatur?**\n\n| | Ich glaube |\n| A | Sie steigt auf 120 °C. |\n| B | Sie bleibt bei 100 °C. |\n| C | Sie sinkt. |\n| D | Sie steigt langsam immer weiter. |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| fest | wie Eis |\n| flüssig | wie Wasser |\n| gasförmig | wie Dampf |\n| sieden | kochen |\n| verdunsten | langsam verdampfen, ohne zu kochen |"
   },
   {
    "typ": "text",
    "titel": "Fest, flüssig, gasförmig",
    "text": "**Eis, Wasser und Dampf: Es sind immer dieselben Teilchen.** Schalte um.\n\n[[Animation puzustand]]\n\n[[Klick]]\n\n| Übergang | heißt |\n| fest → flüssig | [[+]] schmelzen |\n| flüssig → fest | [[+]] erstarren |\n| flüssig → gasförmig | [[+]] verdampfen |\n| gasförmig → flüssig | [[+]] kondensieren |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Eis erwärmen",
    "text": "**Ihr braucht ein Glas mit viel Eis und wenig Wasser und ein Thermometer.** Stellt es in warmes Wasser. Rührt immer um.\n\n| Zeit in min | 0 | 2 | 4 | 6 |\n| Temperatur in °C | | | | |\n\n[[Klick]]\n\nWas fällt euch auf? Ergänzt: „Solange Eis im Glas ist, zeigt das Thermometer ungefähr … Grad.“\n\n[[Klick]]\n\nEs bleibt nahe bei **0 °C**. Erst wenn das Eis weg ist, wird es wärmer."
   },
   {
    "typ": "text",
    "titel": "Die Temperatur macht Pause",
    "text": "**1 kg Eis kommt auf die Herdplatte.** Zeig mit dem Finger: Wie verläuft die Temperatur?\n\n[[Animation puschmelz]]\n\n[[Klick]]\n\n> Beim **Schmelzen** und beim **Sieden** bleibt die Temperatur stehen.\n> Die Energie **trennt** dann die Teilchen voneinander.\n\n[[Klick]]\n\n| Wasser | bei |\n| schmilzt | [[+]] 0 °C |\n| siedet | [[+]] 100 °C |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-sm-teilchen-zuord-l",
     "pu4-sm-kurve-mc-l",
     "pu4-sm-luecke-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Was passiert hier?",
    "text": "**Fünf Bilder.** Zeigt mit den Fingern: 1 schmelzen, 2 erstarren, 3 verdampfen, 4 kondensieren.\n\n[[Animation puphasen]]"
   },
   {
    "typ": "text",
    "titel": "Schwitzen kühlt",
    "text": "**Gib einen Tropfen Wasser auf die Hand und blas darüber.** Was spürst du?\n\n[[Klick]]\n\n> Beim **Verdunsten** nimmt das Wasser Energie mit. Deine Haut wird kühler.\n\n[[Klick]]\n\n| | Darum |\n| Schwitzen | [[+]] Der Schweiß verdunstet und kühlt dich. |\n| nasser Bade­anzug im Wind | [[+]] Viel Wasser verdunstet, dir wird kalt. |\n| Bäume in der Stadt | [[+]] Sie verdunsten Wasser und kühlen die Straße. |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-sm-ein-l",
     "pu4-sm-dampf-mc-l",
     "pu4-sm-tab-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | fest | Teilchen am festen Platz |\n> | flüssig | gleiten aneinander vorbei |\n> | gasförmig | fliegen frei |\n> | schmelzen, verdampfen | braucht Energie |\n> | erstarren, kondensieren | gibt Energie ab |\n> | währenddessen | Die Temperatur bleibt gleich. |\n\n**Rückblick:** B war richtig. Tipp für daheim: Dreh die Platte zurück, sobald das Wasser kocht. Die Nudeln brauchen gleich lang."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-sm-st-mc-l",
     "pu4-sm-st-eis-mc-l",
     "pu4-sm-st-brille-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-waerme",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Wie Wärme übertragen wird",
  "beschr": "Warum ein Wollpullover Eis kalt hält: Leitung, Strömung, Strahlung und ein Haus, das ihr selbst dämmt. Etwa 140 Minuten.",
  "thema": "Wärmelehre",
  "lehr": "**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3, 5, 6 und 8.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Drei Wege | 20 |\n| Drei Löffel | 35 |\n| Thermoskanne | 15 |\n| Haus dämmen | 20 |\n| Üben | 45 |\n\n**Material je Gruppe:** hohes Glas, heißes Wasser (höchstens 60 °C, die Lehrkraft gießt ein), drei Löffel aus verschiedenen Stoffen, Butter, drei Erbsen, Uhr. Der Versuch zum Rückblick geht auch wirklich: zwei Eiswürfel, einer in Alufolie, einer in Wolle.\n\n**Variablen kontrollieren** ist eine Grundfertigkeit im Lehrplan: nur eine Größe ändern, alles andere gleich lassen. In Schritt 3 die Klasse selbst darauf kommen lassen.\n\n**Hintergrund:** Die Stäbe der Animation sind 15 cm hoch und dick, die Abkühlung an der Luft ist nicht berücksichtigt. Zahlen: Kupfer leitet etwa 9-mal so gut wie Stahl und etwa 700-mal so gut wie Wasser. Das Beispielhaus ist mit gerundeten Werten erfunden, die Größenordnung passt für unsanierte Einfamilienhäuser. Lüften ist weggelassen.\n\n**Klima (fächerübergreifend):** Heizen ist ein großer Teil des Energieverbrauchs im Haushalt, siehe [[Lernpfad: Klimaschutz: Was bringt wie viel?]].\n\n**Berufe:** Energieberatung, Installations- und Gebäudetechnik, Bauphysik.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Du willst ein Eis am Stiel im heißen Auto möglichst lange kalt halten. Worin wickelst du es ein?**\n\n| | Meine Vermu­tung |\n| A | in Alufolie, die ist kühl |\n| B | in einen dicken Wollpullover |\n| C | in nichts, sonst wird es warm |\n| D | in ein nasses Papier |\n\nWollpullover wärmen doch. Oder?"
   },
   {
    "typ": "text",
    "titel": "Drei Wege der Wärme",
    "text": "**Wärme kommt auf drei Arten von einem Ort zum anderen.** Was bewegt sich jeweils?\n\n[[Animation puwaerme]]\n\n[[Klick]]\n\n> | Weg | Was passiert? |\n> | Leitung | Teilchen stoßen ihre Nachbarn an. |\n> | Strömung | Warme Teilchen wandern mit. |\n> | Strahlung | Energie reist ohne Teilchen. |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Drei Löffel",
    "text": "**Stellt einen Metall-, einen Plastik- und einen Holzlöffel in heißes Wasser (60 °C).** Klebt oben mit Butter je eine Erbse an.\n\n[[Klick]]\n\nIhr wollt wissen, welcher Stoff besser leitet. Was muss bei allen drei Löffeln **gleich** sein?\n\n[[Klick]]\n\nLänge, Dicke, Menge der Butter, Tiefe im Wasser. Nur der Stoff darf verschieden sein, sonst ist der Versuch nicht fair.\n\n[[Klick]]\n\nVergleicht mit dem Versuch im Labor:\n\n[[Animation puwleiter]]\n\n[[Klick]]\n\n| leitet gut | leitet schlecht (dämmt) |\n| [[+]] Kupfer, Aluminium, Eisen | [[+]] Holz, Plastik, Styropor, Wolle, Luft |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-wt-weg-ein",
     "pu4-wt-luecke",
     "pu4-wt-fair-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Die Thermoskanne",
    "text": "**Sie muss alle drei Wege versperren.** Überlege mit deinem Nachbarn: Was hilft gegen welchen Weg?\n\n| Bauteil | bremst |\n| leerer Raum (Vakuum) zwischen zwei Wänden | [[+]] Leitung und Strömung: keine Teilchen |\n| spiegelnde Wand | [[+]] Strahlung: Sie wird zurückgeworfen. |\n| Deckel | [[+]] Strömung und Verdunsten |\n\n[[Klick]]\n\nHält eine Thermoskanne auch Eistee kalt?\n\n[[Klick]]\n\nJa. Sie bremst die Wärme in beide Richtungen."
   },
   {
    "typ": "text",
    "titel": "Das Haus dämmen",
    "text": "**Ein altes Haus verliert im Winter viel Wärme.** Ihr habt nur Geld für zwei Maßnahmen. Welche wählt ihr?\n\n[[Animation puhausw]]\n\n[[Klick]]\n\n> **Dämmen** heißt: Wärme bremsen. Die meisten Dämmstoffe halten **Luft** fest, denn ruhende Luft leitet sehr schlecht.\n\n[[Klick]]\n\n**Stoßlüften:** Warum 5 Minuten ganz auf und nicht den halben Tag gekippt?\n\n[[Klick]]\n\nDie Luft ist schnell getauscht, aber die Wände bleiben warm."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-wt-haus-tab",
     "pu4-wt-pullover-mc",
     "pu4-wt-heiz-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Weg | Beispiel | Bremse |\n> | Leitung | Löffel in der Suppe | Holz, Luft |\n> | Strö­mung | Luft über dem Heiz­körper | Deckel, Fenster zu |\n> | Strah­lung | Sonne, Lager­feuer | spie­gelnde Fläche |\n\n**Rückblick:** B war richtig. Der Pullover wärmt nicht, er **bremst** die Wärme, hier auf dem Weg zum Eis. Erklär das jemandem zu Hause."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-wt-st-mc",
     "pu4-wt-st-sonne-mc",
     "pu4-wt-st-gitter-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-waerme-l",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Wie Wärme übertragen wird",
  "beschr": "Warum ein Wollpullover Eis kalt hält: Leitung, Strömung, Strahlung und ein Haus, das ihr selbst dämmt. Etwa 140 Minuten.",
  "thema": "Wärmelehre",
  "leicht": "v-pu4-waerme",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** „Der Pullover wärmt“ steckt tief in der Sprache. Den Satz „Der Pullover bremst die Wärme“ oft laut sagen lassen.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3, 5, 6 und 8.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Drei Wege | 20 |\n| Drei Löffel | 35 |\n| Thermoskanne | 15 |\n| Haus dämmen | 20 |\n| Üben | 45 |\n\n**Material je Gruppe:** hohes Glas, heißes Wasser (höchstens 60 °C, die Lehrkraft gießt ein), drei Löffel aus verschiedenen Stoffen, Butter, drei Erbsen, Uhr. Der Versuch zum Rückblick geht auch wirklich: zwei Eiswürfel, einer in Alufolie, einer in Wolle.\n\n**Variablen kontrollieren** ist eine Grundfertigkeit im Lehrplan: nur eine Größe ändern, alles andere gleich lassen. In Schritt 3 die Klasse selbst darauf kommen lassen.\n\n**Hintergrund:** Die Stäbe der Animation sind 15 cm hoch und dick, die Abkühlung an der Luft ist nicht berücksichtigt. Zahlen: Kupfer leitet etwa 9-mal so gut wie Stahl und etwa 700-mal so gut wie Wasser. Das Beispielhaus ist mit gerundeten Werten erfunden, die Größenordnung passt für unsanierte Einfamilienhäuser. Lüften ist weggelassen.\n\n**Klima (fächerübergreifend):** Heizen ist ein großer Teil des Energieverbrauchs im Haushalt, siehe [[Lernpfad: Klimaschutz: Was bringt wie viel?]].\n\n**Berufe:** Energieberatung, Installations- und Gebäudetechnik, Bauphysik.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Dein Eis soll im heißen Auto lange kalt bleiben. Worin wickelst du es ein?**\n\n| | Ich glaube |\n| A | in Alufolie |\n| B | in einen dicken Wollpullover |\n| C | in nichts |\n| D | in ein nasses Papier |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| die Leitung | Wärme geht von Teilchen zu Teilchen. |\n| die Strömung | Warme Luft oder warmes Wasser wandert. |\n| die Strahlung | Energie reist ohne Teilchen, wie von der Sonne. |\n| dämmen | Wärme bremsen |"
   },
   {
    "typ": "text",
    "titel": "Drei Wege der Wärme",
    "text": "**Wärme kommt auf drei Arten von einem Ort zum anderen.** Was bewegt sich?\n\n[[Animation puwaerme]]\n\n[[Klick]]\n\n> | Weg | Was passiert? |\n> | Leitung | Teilchen stoßen ihre Nachbarn an. |\n> | Strömung | Warme Teilchen wandern mit. |\n> | Strahlung | Energie reist ohne Teilchen. |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Drei Löffel",
    "text": "**Stellt einen Löffel aus Metall, einen aus Plastik und einen aus Holz in heißes Wasser (60 °C).** Klebt oben mit Butter eine Erbse an. Welche fällt zuerst?\n\n[[Animation puwleiter]]\n\n[[Klick]]\n\n| | leitet Wärme |\n| Metall | [[+]] gut |\n| Holz | [[+]] schlecht |\n| Plastik | [[+]] schlecht |\n| Luft | [[+]] sehr schlecht |\n\n[[Klick]]\n\nErgänzt: „Der Griff einer Pfanne ist aus Holz oder Plastik, weil …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-wt-weg-ein-l",
     "pu4-wt-luecke-l",
     "pu4-wt-fair-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Die Thermoskanne",
    "text": "**Die Thermoskanne hält den Tee heiß.** Was bremst welchen Weg?\n\n| Teil | bremst |\n| leerer Raum zwischen zwei Wänden | [[+]] Leitung und Strömung |\n| Wand wie ein Spiegel | [[+]] Strahlung |\n| Deckel | [[+]] Strömung |\n\n[[Klick]]\n\nHält sie auch Eistee kalt?\n\n[[Klick]]\n\nJa. Sie bremst die Wärme in beide Richtungen."
   },
   {
    "typ": "text",
    "titel": "Das Haus dämmen",
    "text": "**Ein altes Haus verliert viel Wärme.** Ihr habt nur Geld für zwei Dinge. Was wählt ihr?\n\n[[Animation puhausw]]\n\n[[Klick]]\n\n> **Dämmen** heißt: Wärme bremsen. Die meisten Dämmstoffe halten **Luft** fest, denn ruhende Luft leitet sehr schlecht.\n\n[[Klick]]\n\n**Richtig lüften:** Fenster 5 Minuten ganz auf, dann zu. Die Luft ist neu, und die Wände bleiben warm."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-wt-haus-tab-l",
     "pu4-wt-pullover-mc-l",
     "pu4-wt-heiz-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Weg | Beispiel | Bremse |\n> | Leitung | Löffel in der Suppe | Holz, Luft |\n> | Strö­mung | Luft über dem Heiz­körper | Deckel |\n> | Strah­lung | Sonne, Lager­feuer | Spiegel |\n\n**Rückblick:** B war richtig. Ergänze: „Der Pullover macht nichts warm. Er … die Wärme.“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-wt-st-mc-l",
     "pu4-wt-st-sonne-mc-l",
     "pu4-wt-st-gitter-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-wind",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Luftdruck und Wind",
  "beschr": "Die Karte, die Wasser hält, die zerdrückte Flasche und die Frage, warum am Strand mittags Wind aufkommt. Etwa 130 Minuten.",
  "thema": "Wetter und Klima",
  "lehr": "**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 3, 5, 6 und 8.\n\n| Ablauf | Minuten |\n| Abstimmen, Karte und Flasche | 35 |\n| Luftsäule | 15 |\n| Wie Wind entsteht | 20 |\n| Spiel | 15 |\n| Üben | 45 |\n\n**Material je Gruppe:** Glas mit glattem Rand, Postkarte, Plastikflasche mit Schraubverschluss. Die Lehrkraft gießt das heiße Wasser ein (höchstens 60 °C).\n\n**Das glauben viele:** „Ein Vakuum saugt.“ Es drückt immer die andere Seite. „Wind kommt von den Bäumen.“ „Warme Luft will nach oben.“ Sie wird von der kälteren, dichteren Luft hinaufgedrückt.\n\n**Hintergrund:** Die Druckwerte sind Mittelwerte. In 5500 m Höhe ist etwa die Hälfte erreicht. Auf den Wetterkarten im Fernsehen sind die Werte auf Meereshöhe umgerechnet, darum hat Linz dort auch rund 1013 hPa. Wegen der Erddrehung weht der Wind großräumig nicht direkt von H nach T, sondern wird nach rechts abgelenkt.\n\n**Sicherheit:** Versuch 1 über dem Becken, Glas nicht aus dünnem Material.\n\n**Fächer verbinden:** Geografie (Föhn, Monsun, Passat), Sport (Segeln).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Ein volles Glas Wasser, eine Postkarte darauf. Man hält die Karte fest, dreht alles um und lässt die Karte los. Was passiert?**\n\n| | Meine Vermu­tung |\n| A | Das Wasser rinnt sofort aus. |\n| B | Die Karte klebt am Glas, weil Wasser klebrig ist. |\n| C | Die Luft drückt die Karte von unten an das Glas. |\n| D | Das Wasser wird leichter. |\n\nProbiert es gleich aus, über einem Waschbecken!"
   },
   {
    "typ": "text",
    "titel": "Forschen: Karte und Flasche",
    "text": "**Zwei Versuche, eine Erklärung.**\n\n| | So geht es | Beobach­tung |\n| 1 | Glas randvoll füllen, Karte darauf, umdrehen, Hand weg. | |\n| 2 | Plastikflasche mit etwas heißem Wasser (60 °C) ausschwenken, ausleeren, gleich zuschrauben. Kaltes Wasser darüber. | |\n\n[[Klick]]\n\nWarum wird die Flasche zerdrückt?\n\n[[Klick]]\n\nInnen kühlt die Luft ab, der Druck sinkt. Die Luft **außen** drückt jetzt stärker und quetscht die Flasche zusammen.\n\n[[Klick]]\n\n> Luft drückt von **allen Seiten**, auch von unten. Auf jeden Quadratzentimeter drückt sie so stark wie eine Masse von 1 kg."
   },
   {
    "typ": "text",
    "titel": "Wie hoch liegt die Luft?",
    "text": "**Über dir ist eine Säule aus Luft, viele Kilometer hoch.** Steig mit Mia hinauf. Was passiert mit dem Luftdruck und mit der Chipspackung?\n\n[[Animation puluftdruck]]\n\n[[Klick]]\n\n> Den **Luftdruck** misst man in Hektopascal (hPa). Am Meer sind es rund **1000 hPa**.\n> Je höher man steigt, desto weniger Luft ist darüber: Der Druck **sinkt**."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-wi-karte-mc",
     "pu4-wi-luecke",
     "pu4-wi-hoehe-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Wie Wind entsteht",
    "text": "**Ein heißer Tag am Strand.** Von wo weht der Wind? Schätz zuerst, dann drück auf Los. Was ist in der Nacht anders?\n\n[[Animation puseewind]]\n\n[[Klick]]\n\n| am Tag | |\n| 1 | [[+]] Das Land wird schneller heiß als das Meer. |\n| 2 | [[+]] Warme Luft steigt auf, unten sinkt der Druck (T). |\n| 3 | [[+]] Vom höheren Druck (H) strömt Luft nach: Wind! |\n\n[[Klick]]\n\n> **Wind** ist Luft, die vom **hohen** zum **niedrigen** Druck strömt.\n> Der Antrieb ist die Sonne, weil sie nicht überall gleich stark heizt."
   },
   {
    "typ": "text",
    "titel": "Wohin strömt die Luft?",
    "text": "**Fünf Bilder.** Zeigt mit dem Arm in die Richtung, bevor ihr antwortet.\n\n[[Animation puwind]]"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-wi-ein",
     "pu4-wi-wind-mc",
     "pu4-wi-graph-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Luft­druck | Gewicht der Luft darüber |\n> | am Meer | rund 1000 hPa |\n> | in 5500 m | nur mehr die Hälfte |\n> | warme Luft | steigt auf, unten entsteht ein T |\n> | Wind | strömt von H nach T |\n\n**Rückblick:** C war richtig. Warum trinkt man mit dem Strohhalm eigentlich mit Hilfe der Luft?\n\n[[Klick]]\n\nDu machst im Mund den Druck kleiner. Die Luft außen drückt das Getränk hinauf."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-wi-st-mc",
     "pu4-wi-st-ohr-mc",
     "pu4-wi-st-saug-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-wind-l",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Luftdruck und Wind",
  "beschr": "Die Karte, die Wasser hält, die zerdrückte Flasche und die Frage, warum am Strand mittags Wind aufkommt. Etwa 130 Minuten.",
  "thema": "Wetter und Klima",
  "leicht": "v-pu4-wind",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** „Saugen“ erklärt nichts. Immer fragen: „Wer drückt stärker, die Luft innen oder die Luft außen?“\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 3, 5, 6 und 8.\n\n| Ablauf | Minuten |\n| Abstimmen, Karte und Flasche | 35 |\n| Luftsäule | 15 |\n| Wie Wind entsteht | 20 |\n| Spiel | 15 |\n| Üben | 45 |\n\n**Material je Gruppe:** Glas mit glattem Rand, Postkarte, Plastikflasche mit Schraubverschluss. Die Lehrkraft gießt das heiße Wasser ein (höchstens 60 °C).\n\n**Das glauben viele:** „Ein Vakuum saugt.“ Es drückt immer die andere Seite. „Wind kommt von den Bäumen.“ „Warme Luft will nach oben.“ Sie wird von der kälteren, dichteren Luft hinaufgedrückt.\n\n**Hintergrund:** Die Druckwerte sind Mittelwerte. In 5500 m Höhe ist etwa die Hälfte erreicht. Auf den Wetterkarten im Fernsehen sind die Werte auf Meereshöhe umgerechnet, darum hat Linz dort auch rund 1013 hPa. Wegen der Erddrehung weht der Wind großräumig nicht direkt von H nach T, sondern wird nach rechts abgelenkt.\n\n**Sicherheit:** Versuch 1 über dem Becken, Glas nicht aus dünnem Material.\n\n**Fächer verbinden:** Geografie (Föhn, Monsun, Passat), Sport (Segeln).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Ein volles Glas Wasser, eine Postkarte darauf. Man dreht das Glas um und lässt die Karte los. Was passiert?**\n\n| | Ich glaube |\n| A | Das Wasser rinnt sofort aus. |\n| B | Die Karte klebt am Glas. |\n| C | Die Luft drückt die Karte von unten an das Glas. |\n| D | Das Wasser wird leichter. |\n\nProbiert es gleich aus, über einem Waschbecken!\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| der Luft­druck | So stark drückt die Luft. |\n| aufsteigen | nach oben gehen |\n| strömen | fließen |\n| sinken | weniger werden, nach unten gehen |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Karte und Flasche",
    "text": "**Was macht die Luft mit einer Flasche?**\n\n| | So geht es |\n| 1 | Etwas heißes Wasser (60 °C) in eine Plastikflasche geben und schwenken. |\n| 2 | Ausleeren und gleich zuschrauben. |\n| 3 | Kaltes Wasser darüberlaufen lassen. |\n\n[[Klick]]\n\nDie Flasche wird zerdrückt! Innen ist jetzt weniger Druck. Die Luft **außen** drückt stärker.\n\n[[Klick]]\n\n> Luft drückt von **allen Seiten**, auch von unten."
   },
   {
    "typ": "text",
    "titel": "Wie hoch liegt die Luft?",
    "text": "**Über dir ist sehr viel Luft.** Steig mit Mia auf den Berg. Was macht die Chipspackung?\n\n[[Animation puluftdruck]]\n\n[[Klick]]\n\n| | Luft­druck |\n| am Meer | [[+]] hoch, rund 1000 hPa |\n| am Berg | [[+]] kleiner |\n\n[[Klick]]\n\n> Den **Luftdruck** misst man in Hektopascal (hPa).\n> Je höher man steigt, desto weniger Luft ist darüber: Der Druck **sinkt**."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-wi-karte-mc-l",
     "pu4-wi-luecke-l",
     "pu4-wi-hoehe-tab-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Wie Wind entsteht",
    "text": "**Ein heißer Tag am Strand.** Von wo weht der Wind? Schätz zuerst, dann drück auf Los.\n\n[[Animation puseewind]]\n\n[[Klick]]\n\n| | am Tag |\n| 1 | [[+]] Das Land wird schnell heiß. |\n| 2 | [[+]] Warme Luft steigt auf. |\n| 3 | [[+]] Vom Meer strömt Luft nach: Wind! |\n\n[[Klick]]\n\n> **Wind** ist Luft, die vom **hohen** zum **niedrigen** Druck strömt."
   },
   {
    "typ": "text",
    "titel": "Wohin strömt die Luft?",
    "text": "**Fünf Bilder.** Zeigt mit dem Arm, wohin die Luft strömt.\n\n[[Animation puwind]]"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-wi-ein-l",
     "pu4-wi-wind-mc-l",
     "pu4-wi-graph-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Luft­druck | Gewicht der Luft darüber |\n> | am Meer | rund 1000 hPa |\n> | am Berg | kleiner |\n> | warme Luft | steigt auf |\n> | Wind | strömt vom hohen zum niedrigen Druck |\n\n**Rückblick:** C war richtig. Zeichne das Glas mit der Karte. Zeichne Pfeile: So drückt die Luft."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-wi-st-mc-l",
     "pu4-wi-st-ohr-mc-l",
     "pu4-wi-st-saug-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-wetter",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Wetter messen, Wetterextreme",
  "beschr": "Eine Wolke in der Flasche, sechs Messgeräte, ein eigener Regenmesser und was 100 mm Regen bedeuten. Etwa 150 Minuten.",
  "thema": "Wetter und Klima",
  "lehr": "**Zeit:** 3 bis 4 Stunden, dazu eine Woche Messen (je 5 Minuten). Kernweg: Schritte 1 bis 3, 5, 7 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Wolke in der Flasche | 25 |\n| Eine Wolke entsteht | 15 |\n| Messgeräte | 15 |\n| Regenmesser bauen | 25 |\n| Wetterextreme | 20 |\n| Üben | 45 |\n\n**Material je Gruppe:** 1,5-Liter-Flasche, warmes Wasser, Streichhölzer (nur Lehrkraft). Für den Regenmesser: gerade Flasche, Schere, Lineal, Klebeband.\n\n**Das glauben viele:** „Wolken sind Dampf.“ „Regen kommt, wenn Wolken zusammenstoßen.“ „Donner macht Regen.“\n\n**Hintergrund:** Trockene Luft kühlt beim Aufsteigen um 1 °C je 100 m ab, in der Wolke nur um etwa 0,6 °C, weil beim Kondensieren Energie frei wird. In der Animation ist das berücksichtigt. Jede Wolke braucht Kondensationskerne (Staub, Salz, Ruß), darum der Rauch. Starkregen: Im September 2024 fielen in Teilen Niederösterreichs über 300 mm in fünf Tagen.\n\n**Aktuell bleiben:** Warnkarte auf warnungen.geosphere.at, am besten an einem Tag mit Warnung öffnen.\n\n**Berufe:** Meteorologie, Flugsicherung, Lawinenwarndienst.\n\n**Fächer verbinden:** Geografie (Wetterkarte), Mathematik (Mittelwert der Woche).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Woraus besteht eine Wolke?**\n\n| | Meine Vermu­tung |\n| A | aus Wasserdampf |\n| B | aus Watte oder Rauch |\n| C | aus winzigen Wassertröpfchen und Eiskristallen |\n| D | aus kalter Luft |\n\nUnd warum fällt sie nicht herunter?"
   },
   {
    "typ": "text",
    "titel": "Forschen: Wolke in der Flasche",
    "text": "**Ihr braucht eine große Plastikflasche, etwas warmes Wasser und ein Streichholz (das zündet die Lehrkraft an).**\n\n| | So geht es |\n| 1 | Ein wenig warmes Wasser einfüllen und schütteln. |\n| 2 | Streichholz ausblasen und den Rauch in die Flasche ziehen lassen. Zuschrauben. |\n| 3 | Fest zusammendrücken, ein paar Sekunden halten, dann plötzlich loslassen. |\n\n[[Klick]]\n\nWas seht ihr beim Loslassen?\n\n[[Klick]]\n\nNebel! Die Luft dehnt sich aus, wird dabei kühler, und der Wasserdampf kondensiert an den Rauchteilchen."
   },
   {
    "typ": "text",
    "titel": "Eine Wolke entsteht",
    "text": "**In der Natur geht es ohne Zusammendrücken.** Was passiert mit feuchter Luft, die aufsteigt?\n\n[[Animation puwolke]]\n\n[[Klick]]\n\n> Steigende Luft wird **kühler**, etwa **1 °C je 100 m**.\n> Wird sie zu kühl für den Wasserdampf, **kondensiert** er: eine Wolke.\n\n[[Klick]]\n\nUnd warum fällt sie nicht herunter?\n\n[[Klick]]\n\nDie Tröpfchen sind so winzig, dass der Aufwind sie trägt. Erst wenn sie zusammenstoßen und größer werden, regnet es."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-wm-wolke-mc",
     "pu4-wm-luecke",
     "pu4-wm-hoehe-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Sechs Messgeräte",
    "text": "**Womit misst man was?** Wer es weiß, zeigt auf. Dann tippt jemand.\n\n[[Animation puwstation]]\n\n[[Klick]]\n\n| gemessen wird | Einheit |\n| Temperatur | [[+]] °C |\n| Luft­druck | [[+]] hPa |\n| Luft­feuchtig­keit | [[+]] % |\n| Nieder­schlag | [[+]] mm oder Liter je m² |\n| Windgeschwindigkeit | [[+]] km/h |"
   },
   {
    "typ": "text",
    "titel": "Baut einen Regenmesser",
    "text": "**Eine Flasche, eine Schere, ein Lineal.** Messt eine Woche lang, immer zur selben Zeit.\n\n| | So geht es |\n| 1 | Flasche oben abschneiden, den Trichter umgekehrt hineinstecken. |\n| 2 | Unten gerade auffüllen (Steine und Wasser bis zur Nullmarke). |\n| 3 | Lineal außen ankleben und im Freien aufstellen. |\n\n[[Klick]]\n\n| | Mo | Di | Mi | Do | Fr |\n| Regen in mm | | | | | |\n| Temperatur | | | | | |\n| Himmel | | | | | |"
   },
   {
    "typ": "text",
    "titel": "Wenn das Wetter extrem wird",
    "text": "**1 mm Regen klingt wenig. Was bedeutet er?** Schieb den Regler bis 100 mm.\n\n[[Animation puregen]]\n\n[[Klick]]\n\n| Extrem | So schützt du dich |\n| Gewitter | [[+]] ins Haus oder Auto, nie unter einen Baum |\n| Starkregen | [[+]] weg von Bächen, nie in Keller oder Unterführungen |\n| Sturm | [[+]] nicht in den Wald, Fenster zu |\n| Hitze | [[+]] trinken, Schatten, auf Ältere schauen |\n\n[[Klick]]\n\n**Warnfarben** von GeoSphere Austria: Gelb (aufpassen), Orange (gefährlich), Rot (sehr gefährlich)."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-wm-geraet-zuord",
     "pu4-wm-regen-tab",
     "pu4-wm-blitz-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Wolke | Tröpfchen und Eiskristalle |\n> | aufstei­gende Luft | wird kühler, 1 °C je 100 m |\n> | Baro­meter | misst den Luft­druck |\n> | Hygro­meter | misst die Luft­feuchtig­keit |\n> | 1 mm Regen | 1 Liter auf 1 m² |\n\n**Rückblick:** C war richtig. Schaut euch heute Abend den Wetterbericht an: Welche der sechs Messgrößen kommen vor?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-wm-st-mc",
     "pu4-wm-st-berg-mc",
     "pu4-wm-st-karte-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-wetter-l",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Wetter messen, Wetterextreme",
  "beschr": "Eine Wolke in der Flasche, sechs Messgeräte, ein eigener Regenmesser und was 100 mm Regen bedeuten. Etwa 150 Minuten.",
  "thema": "Wetter und Klima",
  "leicht": "v-pu4-wetter",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Wasserdampf ist unsichtbar. Alles, was man weiß sieht (Wolke, Nebel, Atem im Winter), sind schon Tropfen.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 bis 4 Stunden, dazu eine Woche Messen (je 5 Minuten). Kernweg: Schritte 1 bis 3, 5, 7 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Wolke in der Flasche | 25 |\n| Eine Wolke entsteht | 15 |\n| Messgeräte | 15 |\n| Regenmesser bauen | 25 |\n| Wetterextreme | 20 |\n| Üben | 45 |\n\n**Material je Gruppe:** 1,5-Liter-Flasche, warmes Wasser, Streichhölzer (nur Lehrkraft). Für den Regenmesser: gerade Flasche, Schere, Lineal, Klebeband.\n\n**Das glauben viele:** „Wolken sind Dampf.“ „Regen kommt, wenn Wolken zusammenstoßen.“ „Donner macht Regen.“\n\n**Hintergrund:** Trockene Luft kühlt beim Aufsteigen um 1 °C je 100 m ab, in der Wolke nur um etwa 0,6 °C, weil beim Kondensieren Energie frei wird. In der Animation ist das berücksichtigt. Jede Wolke braucht Kondensationskerne (Staub, Salz, Ruß), darum der Rauch. Starkregen: Im September 2024 fielen in Teilen Niederösterreichs über 300 mm in fünf Tagen.\n\n**Aktuell bleiben:** Warnkarte auf warnungen.geosphere.at, am besten an einem Tag mit Warnung öffnen.\n\n**Berufe:** Meteorologie, Flugsicherung, Lawinenwarndienst.\n\n**Fächer verbinden:** Geografie (Wetterkarte), Mathematik (Mittelwert der Woche).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Woraus ist eine Wolke?**\n\n| | Ich glaube |\n| A | aus Wasserdampf |\n| B | aus Watte oder Rauch |\n| C | aus winzigen Wassertropfen und Eis |\n| D | aus kalter Luft |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| der Wasserdampf | unsichtbares Wasser in der Luft |\n| kondensieren | Dampf wird wieder zu Wasser. |\n| der Nieder­schlag | Regen, Schnee, Hagel |\n| extrem | viel stärker als normal |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Wolke in der Flasche",
    "text": "**Wir machen eine Wolke in der Flasche.** Das Streichholz nimmt nur die Lehrkraft.\n\n| | So geht es |\n| 1 | Warmes Wasser in eine große Plastikflasche geben und schütteln. |\n| 2 | Ein wenig Rauch vom Streichholz hinein. Zuschrauben. |\n| 3 | Fest drücken, dann plötzlich loslassen. |\n\n[[Klick]]\n\nNebel! Beim Loslassen wird die Luft **kühler**. Aus Wasserdampf werden kleine **Tropfen**."
   },
   {
    "typ": "text",
    "titel": "Eine Wolke entsteht",
    "text": "**Was passiert mit feuchter Luft, die aufsteigt?**\n\n[[Animation puwolke]]\n\n[[Klick]]\n\n> Steigende Luft wird **kühler**, etwa **1 °C je 100 m**.\n> Wird sie zu kühl für den Wasserdampf, **kondensiert** er: eine Wolke.\n\n[[Klick]]\n\nWarum fällt die Wolke nicht herunter?\n\n[[Klick]]\n\nDie Tropfen sind winzig. Die Luft, die aufsteigt, trägt sie. Werden sie größer, regnet es."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-wm-wolke-mc-l",
     "pu4-wm-luecke-l",
     "pu4-wm-hoehe-tab-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Sechs Messgeräte",
    "text": "**Womit misst man was?** Wer es weiß, zeigt auf.\n\n[[Animation puwstation]]\n\n[[Klick]]\n\n| Wir messen | Einheit |\n| Temperatur | [[+]] °C |\n| Luft­druck | [[+]] hPa |\n| Regen | [[+]] mm |\n| Wind | [[+]] km/h |"
   },
   {
    "typ": "text",
    "titel": "Baut einen Regenmesser",
    "text": "**Baut einen Regenmesser aus einer Plastikflasche.**\n\n| | So geht es |\n| 1 | Flasche oben abschneiden. Den Trichter verkehrt hineinstecken. |\n| 2 | Steine hinein. Wasser bis zu einem Strich füllen: Das ist null. |\n| 3 | Lineal außen ankleben. Ins Freie stellen. |\n\n[[Klick]]\n\n| | Mo | Di | Mi | Do | Fr |\n| Regen in mm | | | | | |\n| Himmel | | | | | |"
   },
   {
    "typ": "text",
    "titel": "Wenn das Wetter extrem wird",
    "text": "**1 mm Regen klingt wenig.** Schieb den Regler bis 100 mm.\n\n[[Animation puregen]]\n\n[[Klick]]\n\n| Gefahr | Was tun? |\n| Gewitter | [[+]] ins Haus oder ins Auto, nie unter einen Baum |\n| viel Regen | [[+]] weg vom Bach, nicht in den Keller |\n| Sturm | [[+]] nicht in den Wald |\n| Hitze | [[+]] trinken, in den Schatten |\n\n[[Klick]]\n\n**Warnfarben:** Gelb (aufpassen), Orange (gefährlich), Rot (sehr gefährlich)."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-wm-geraet-zuord-l",
     "pu4-wm-regen-tab-l",
     "pu4-wm-blitz-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Merke |\n> | Wolke | Tröpfchen und Eiskristalle |\n> | aufsteigende Luft | wird kühler, 1 °C je 100 m |\n> | Barometer | misst den Luft­druck |\n> | Hygrometer | misst die Luft­feuchtigkeit |\n> | 1 mm Regen | 1 Liter auf 1 m² |\n\n**Rückblick:** C war richtig. Schau heute den Wetterbericht an. Schreib auf: Temperatur, Regen, Wind."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-wm-st-mc-l",
     "pu4-wm-st-berg-mc-l",
     "pu4-wm-st-karte-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-treibhaus",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Energiehaushalt der Erde, Treibhauseffekt",
  "beschr": "Warum die Erde warm ist und der Mond nicht: hinein, hinaus und was Treibhausgase dazwischen tun. Etwa 130 Minuten.",
  "thema": "Wetter und Klima",
  "lehr": "**Zeit:** 3 Stunden. Kernweg: Schritte 1, 3, 5 und 8.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Hell und dunkel | 30 |\n| Was macht der Boden? | 15 |\n| Treibhaus­effekt | 20 |\n| Nachspielen | 15 |\n| Üben | 45 |\n\n**Material je Gruppe:** Lampe (Halogen oder Rotlicht, LED heizt zu wenig), zwei Thermometer, schwarzes und weißes Papier.\n\n**Das glauben viele:** „Der Treibhauseffekt kommt vom Ozonloch.“ „Die Gase sind wie ein Spiegel oder ein Deckel.“ „Der Treibhauseffekt ist nur schlecht.“ Das Ozonloch ist ein anderes Problem (UV-Strahlung).\n\n**Hintergrund:** Die Zahlen „10 hinein“ sind Portionen, nicht Watt. −18 °C ergibt sich, wenn die Erde gleich viel Sonnenlicht zurückwirft wie heute und keine Treibhausgase hätte. Bei verdoppeltem CO₂ nennt der Weltklimarat eine Erwärmung von 2,5 bis 4 °C (wahrscheinlichster Wert 3 °C). Das meiste trägt Wasserdampf bei, seine Menge richtet sich aber nach der Temperatur: Wird es durch CO₂ wärmer, kommt mehr Wasserdampf dazu.\n\n**Modellkritik** ist im Lehrplan verlangt: Nach dem Rollenspiel unbedingt fragen, was daran nicht stimmt.\n\n**Fächer verbinden:** Geografie (Arktis), Biologie (Kohlenstoffkreislauf).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Mond und Erde sind gleich weit von der Sonne weg. Am Mond hat es im Mittel deutlich unter 0 °C, auf der Erde rund 15 °C. Warum?**\n\n| | Meine Vermu­tung |\n| A | Die Erde ist größer und heizt von innen. |\n| B | Die Lufthülle der Erde hält Wärme­strahlung zurück. |\n| C | Am Mond scheint die Sonne schwächer. |\n| D | Auf der Erde gibt es mehr Heizungen. |\n\nBegründe deine Wahl in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Forschen: Hell und dunkel",
    "text": "**Ihr braucht eine Lampe, zwei Thermometer, schwarzes und weißes Papier.** Steckt je ein Thermometer in eine gefaltete Papiertasche und leuchtet aus 20 cm Abstand darauf.\n\n| Zeit in min | 0 | 2 | 4 | 6 | 8 |\n| schwarz | | | | | |\n| weiß | | | | | |\n\n[[Klick]]\n\nWas muss bei beiden gleich sein, damit der Versuch fair ist?\n\n[[Klick]]\n\nAbstand zur Lampe, Größe der Taschen, Starttemperatur."
   },
   {
    "typ": "text",
    "titel": "Was macht der Boden mit dem Licht?",
    "text": "**Von zehn Portionen Sonnenlicht: Wie viele kommen zurück, wie viele bleiben?** Schätz, bevor du umschaltest.\n\n[[Animation pualbedo]]\n\n[[Klick]]\n\n> Helle Flächen werfen Licht **zurück**, dunkle verschlucken es und werden **warm**.\n\n[[Klick]]\n\nIn der Arktis schmilzt helles Eis, darunter ist dunkles Meer. Was folgt daraus?\n\n[[Klick]]\n\nDas Meer verschluckt mehr Licht, wird wärmer, und noch mehr Eis schmilzt. So etwas heißt Rückkopplung."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-tr-hell-ein",
     "pu4-tr-eis-mc",
     "pu4-tr-auto-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Der Treibhauseffekt",
    "text": "**Die Erde bekommt Licht von der Sonne und gibt Wärmestrahlung ab.** Nimm zuerst alle Treibhausgase weg. Gib dann immer mehr dazu.\n\n[[Animation putreib]]\n\n[[Klick]]\n\n| | |\n| 1 | [[+]] Sonnenlicht kommt durch die Luft und wärmt den Boden. |\n| 2 | [[+]] Der Boden strahlt Infrarot ab. |\n| 3 | [[+]] Treibhaus­gase fangen einen Teil ab und schicken ihn zurück. |\n| 4 | [[+]] Die Erde wird wärmer, bis wieder gleich viel hinausgeht wie hereinkommt. |\n\n[[Klick]]\n\n> Treibhausgase sind zum Beispiel **Wasserdampf**, **CO₂** und **Methan**.\n> Ohne sie hätte die Erde **−18 °C**. Mit mehr davon wird es **wärmer**."
   },
   {
    "typ": "text",
    "titel": "Spielt es nach",
    "text": "**Die Klasse wird zur Lufthülle.** Zehn Kinder sind Wärmestrahlung, drei sind CO₂, der Rest schaut zu.\n\n| | Regeln |\n| 1 | Die Strahlung geht vom Boden (Tafel) Richtung Weltall (Rückwand). |\n| 2 | Wer von einem CO₂-Kind berührt wird, dreht sich einmal und geht in die neue Richtung weiter. |\n| 3 | Zählt: Wie viele sind nach 20 Sekunden im Weltall? |\n| 4 | Wiederholt es mit sechs CO₂-Kindern. |\n\n[[Klick]]\n\nWas ist am Spiel richtig, was ist falsch?\n\n[[Klick]]\n\nRichtig: Die Strahlung wird in alle Richtungen weitergeschickt, auch zurück. Falsch: In Wirklichkeit sind es unzählige Teilchen, und sie greifen nicht, sondern nehmen Energie auf."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-tr-luecke",
     "pu4-tr-reihe-mc",
     "pu4-tr-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | herein | sichtbares Licht der Sonne |\n> | hinaus | Infrarot der warmen Erde |\n> | Treib­hausgase | fangen Infrarot ab |\n> | ohne sie | −18 °C |\n> | mehr davon | Es wird wärmer. |\n\n**Rückblick:** B war richtig. Warum ist „Treibhaus“ kein ganz guter Vergleich?\n\n[[Klick]]\n\nEin Glashaus bleibt vor allem warm, weil die warme Luft nicht hinausströmen kann. In der Lufthülle geht es um Strahlung."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-tr-st-mc",
     "pu4-tr-st-gut-mc",
     "pu4-tr-st-nacht-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-treibhaus-l",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Energiehaushalt der Erde, Treibhauseffekt",
  "beschr": "Warum die Erde warm ist und der Mond nicht: hinein, hinaus und was Treibhausgase dazwischen tun. Etwa 130 Minuten.",
  "thema": "Wetter und Klima",
  "leicht": "v-pu4-treibhaus",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Der Treibhauseffekt ist nicht dasselbe wie das Ozonloch. Und: Ohne ihn gäbe es uns nicht, nur zu viel davon ist ein Problem.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 Stunden. Kernweg: Schritte 1, 3, 5 und 8.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Hell und dunkel | 30 |\n| Was macht der Boden? | 15 |\n| Treibhaus­effekt | 20 |\n| Nachspielen | 15 |\n| Üben | 45 |\n\n**Material je Gruppe:** Lampe (Halogen oder Rotlicht, LED heizt zu wenig), zwei Thermometer, schwarzes und weißes Papier.\n\n**Das glauben viele:** „Der Treibhauseffekt kommt vom Ozonloch.“ „Die Gase sind wie ein Spiegel oder ein Deckel.“ „Der Treibhauseffekt ist nur schlecht.“ Das Ozonloch ist ein anderes Problem (UV-Strahlung).\n\n**Hintergrund:** Die Zahlen „10 hinein“ sind Portionen, nicht Watt. −18 °C ergibt sich, wenn die Erde gleich viel Sonnenlicht zurückwirft wie heute und keine Treibhausgase hätte. Bei verdoppeltem CO₂ nennt der Weltklimarat eine Erwärmung von 2,5 bis 4 °C (wahrscheinlichster Wert 3 °C). Das meiste trägt Wasserdampf bei, seine Menge richtet sich aber nach der Temperatur: Wird es durch CO₂ wärmer, kommt mehr Wasserdampf dazu.\n\n**Modellkritik** ist im Lehrplan verlangt: Nach dem Rollenspiel unbedingt fragen, was daran nicht stimmt.\n\n**Fächer verbinden:** Geografie (Arktis), Biologie (Kohlenstoffkreislauf).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Mond und Erde sind gleich weit von der Sonne weg. Am Mond ist es im Mittel viel kälter. Warum?**\n\n| | Ich glaube |\n| A | Die Erde heizt von innen. |\n| B | Die Lufthülle der Erde hält Wärme zurück. |\n| C | Am Mond scheint die Sonne schwächer. |\n| D | Auf der Erde gibt es mehr Heizungen. |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| die Lufthülle | die Luft rund um die Erde |\n| das Infrarot | Strahlung, die man als Wärme spürt |\n| das Treibhausgas | ein Gas, das Wärme­strahlung auffängt |\n| verschlucken | aufnehmen, nicht zurückgeben |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Hell und dunkel",
    "text": "**Was wird wärmer: schwarzes oder weißes Papier?** Ihr braucht eine Lampe und zwei Thermometer.\n\n| | So geht es |\n| 1 | Steckt ein Thermometer in schwarzes, eines in weißes Papier. |\n| 2 | Leuchtet auf beide, gleich weit weg. |\n| 3 | Lest alle 2 Minuten ab. |\n\n[[Klick]]\n\n| Zeit in min | 0 | 2 | 4 | 6 |\n| schwarz | | | | |\n| weiß | | | | |\n\n[[Klick]]\n\nErgänzt: „Das … Papier wird wärmer, weil es das Licht …“"
   },
   {
    "typ": "text",
    "titel": "Was macht der Boden mit dem Licht?",
    "text": "**Zehn Portionen Sonnenlicht fallen auf den Boden. Wie viele kommen zurück?** Schätz zuerst.\n\n[[Animation pualbedo]]\n\n[[Klick]]\n\n| | Das Licht wird |\n| Schnee | [[+]] zurückgeworfen |\n| dunkles Meer | [[+]] verschluckt |\n\n[[Klick]]\n\n> Helle Flächen werfen Licht **zurück**, dunkle verschlucken es und werden **warm**."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-tr-hell-ein-l",
     "pu4-tr-eis-mc-l",
     "pu4-tr-auto-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Der Treibhauseffekt",
    "text": "**Die Sonne wärmt die Erde. Die Erde strahlt Wärme wieder ab.** Nimm zuerst alle Treibhausgase weg. Gib dann immer mehr dazu.\n\n[[Animation putreib]]\n\n[[Klick]]\n\n| | Das passiert |\n| 1 | [[+]] Sonnenlicht wärmt den Boden. |\n| 2 | [[+]] Der Boden strahlt Infrarot ab. |\n| 3 | [[+]] Treibhaus­gase fangen einen Teil ab und schicken ihn zurück. |\n\n[[Klick]]\n\n> Treibhausgase sind zum Beispiel **Wasserdampf**, **CO₂** und **Methan**.\n> Ohne sie hätte die Erde **−18 °C**. Mit mehr davon wird es **wärmer**."
   },
   {
    "typ": "text",
    "titel": "Spielt es nach",
    "text": "**Wir spielen die Lufthülle.** Zehn Kinder sind Wärmestrahlung. Drei Kinder sind CO₂.\n\n| | Regeln |\n| 1 | Die Strahlung geht von der Tafel zur Rückwand (Weltall). |\n| 2 | Berührt dich ein CO₂-Kind? Dreh dich einmal und geh in die neue Richtung weiter. |\n| 3 | Nach 20 Sekunden: Wie viele sind im Weltall? |\n| 4 | Noch einmal mit sechs CO₂-Kindern. |\n\n[[Klick]]\n\nErgänzt: „Mit mehr CO₂ kommen … Kinder ins Weltall.“"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-tr-luecke-l",
     "pu4-tr-reihe-mc-l",
     "pu4-tr-tab-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | herein | Licht der Sonne |\n> | hinaus | Infrarot der warmen Erde |\n> | Treibhaus­gase | fangen Infrarot ab |\n> | ohne sie | −18 °C |\n> | mehr davon | Es wird wärmer. |\n\n**Rückblick:** B war richtig. Zeichne Sonne, Erde und zwei Pfeile: einen herein, einen hinaus."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-tr-st-mc-l",
     "pu4-tr-st-gut-mc-l",
     "pu4-tr-st-nacht-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-klimawandel",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Klimawandel: Daten und Ursachen",
  "beschr": "Hitzetage in Linz, Messreihen selbst lesen, Eis im Glas und sechs Behauptungen prüfen. Etwa 150 Minuten.",
  "thema": "Wetter und Klima",
  "lehr": "**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3, 5, 6 und 9.\n\n| Ablauf | Minuten |\n| Hitzetage schätzen | 10 |\n| Messungen lesen | 20 |\n| Woher kommt es? | 15 |\n| Eis im Glas | 20 (dann 40 warten) |\n| Stimmt das? | 20 |\n| Schlagzeilen | 20 |\n| Üben | 45 |\n\n**Material je Gruppe:** zwei gleiche Gläser, Steine, Eiswürfel, wasserfester Stift.\n\n**Quellen (nachgesehen am 1. Jänner 2027):** CO₂: NOAA, Mauna Loa (1960 bis 2020), Weltmittel 2024: 423,9 ppm (WMO). Temperatur je Jahrzehnt: NASA GISTEMP, hier als Unterschied zu den 1880er-Jahren. 2025 war es laut WMO 1,43 °C wärmer als 1850 bis 1900. Österreich: rund 3,1 °C seit 1900 (Zweiter Österreichischer Sachstandsbericht Klimawandel, 2025). Hitzetage Linz: 5 im Mittel 1961 bis 1990, 38 im Jahr 2024 (Klimarückblick Oberösterreich 2024).\n\n**Das glauben viele:** siehe Schritt 7. Nicht beschämen: Wer so einen Satz sagt, hat ihn meist gehört. Immer die Prüffragen stellen lassen.\n\n**Gefühle ernst nehmen:** Das Thema macht manchen Angst. Darum folgt gleich der Lernpfad [[Lernpfad: Klimaschutz: Was bringt wie viel?]].\n\n**Schlagzeile 2** ist erfunden, damit sie nicht veraltet. Den echten Stand gemeinsam auf geosphere.at nachschauen.\n\n**Fächer verbinden:** Geografie, Politische Bildung, Digitale Grundbildung (Quellen prüfen).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Wie viele Hitzetage (30 °C oder mehr) hatte Linz früher im Durchschnitt, und wie viele waren es 2024?**\n\n| | früher (1961 bis 1990) | 2024 |\n| A | 15 | 18 |\n| B | 5 | 12 |\n| C | 5 | 38 |\n| D | 20 | 20 |\n\n[[Klick]]\n\nSchau erst jetzt nach:\n\n[[Animation puhitze]]"
   },
   {
    "typ": "text",
    "titel": "Was sagen die Messungen?",
    "text": "**Seit 1958 misst man auf Hawaii das CO₂ in der Luft.** Schieb den Regler Jahr für Jahr weiter.\n\n[[Animation pudaten]]\n\n[[Klick]]\n\n| Lies ab | |\n| CO₂ im Jahr 1960 | [[+]] 317 ppm |\n| CO₂ im Jahr 2024 | [[+]] 424 ppm |\n| wärmer seit den 1880er-Jahren | [[+]] 1,3 °C |\n\n[[Klick]]\n\n> **ppm** heißt „Teilchen je Million“. 424 ppm: Von einer Million Luftteilchen sind 424 CO₂."
   },
   {
    "typ": "text",
    "titel": "Woher kommt das zusätzliche CO₂?",
    "text": "**Vor 1850 waren es rund 280 ppm, über Jahrtausende fast gleich.** Was hat sich dann geändert?\n\n[[Klick]]\n\n| Quelle | Beispiele |\n| Kohle, Öl, Gas verbrennen | [[+]] Heizen, Autos, Strom, Industrie |\n| Wälder roden | [[+]] Bäume speichern dann kein CO₂ mehr. |\n| Landwirtschaft | [[+]] Methan von Kühen und Reisfeldern |\n| Zement brennen | [[+]] Beim Brennen von Kalk entsteht CO₂. |\n\n[[Klick]]\n\n> Das Klima hat sich seit 1850 vor allem durch den **Menschen** erwärmt.\n> **Wetter** ist, was heute passiert. **Klima** ist der Durchschnitt über **30 Jahre**."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-kw-graph-mc",
     "pu4-kw-ein",
     "pu4-kw-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Forschen: Steigt das Wasser?",
    "text": "**Zwei gleiche Gläser, in beiden liegen Steine.** Gebt gleich viele Eiswürfel dazu und markiert sofort den Wasserstand.\n\n| | Glas 1 | Glas 2 |\n| Eis | schwimmt im Wasser | liegt auf den Steinen über dem Wasser |\n| steht für | Nordpol | Gletscher, Grönland |\n| Wasser­stand danach | | |\n\n[[Klick]]\n\nWas kommt heraus?\n\n[[Klick]]\n\nIn Glas 1 bleibt der Stand gleich. In Glas 2 steigt er. Nur schmelzendes Eis **an Land** hebt den Meeresspiegel, dazu kommt die Ausdehnung des warmen Wassers."
   },
   {
    "typ": "text",
    "titel": "Stimmt das?",
    "text": "**Sechs Sätze, die man oft hört.** Steht auf, wenn ihr glaubt, dass der Satz stimmt.\n\n[[Animation puklimafakt]]"
   },
   {
    "typ": "text",
    "titel": "Forschen: Zwei Schlagzeilen prüfen",
    "text": "**Beide Schlagzeilen sind erfunden. Welche könnte in einer guten Zeitung stehen?**\n\n| | |\n| 1 | „Forscher: Kältester April seit Jahren, Erwärmung war ein Irrtum!“ |\n| 2 | „GeoSphere Austria: Zehn der elf wärmsten Jahre liegen nach 2010“ |\n\n[[Klick]]\n\n| Prüf­frage | Nr. 1 | Nr. 2 |\n| Wer sagt es? | [[+]] „Forscher“ | [[+]] ein Institut mit Namen |\n| Wie lange? | [[+]] ein Monat | [[+]] viele Jahre |\n| Kann ich es nachprüfen? | [[+]] nein | [[+]] ja, auf deren Seite |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-kw-quelle-mc",
     "pu4-kw-luecke",
     "pu4-kw-folge-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | CO₂ | von 280 auf rund 424 ppm |\n> | Erde | etwa 1,4 °C wärmer als um 1850 |\n> | Öster­reich | etwa 3 °C wärmer |\n> | Ursache | vor allem Kohle, Öl und Gas |\n> | Folgen | mehr Hitze, Stark­regen, weniger Eis |\n\n**Rückblick:** C war richtig. Warum erwärmt sich Österreich stärker als die ganze Erde?\n\n[[Klick]]\n\nLand wird schneller warm als das Meer, und in den Alpen geht heller Schnee verloren."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-kw-st-mc",
     "pu4-kw-st-winter-mc",
     "pu4-kw-st-linie-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-klimawandel-l",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Klimawandel: Daten und Ursachen",
  "beschr": "Hitzetage in Linz, Messreihen selbst lesen, Eis im Glas und sechs Behauptungen prüfen. Etwa 150 Minuten.",
  "thema": "Wetter und Klima",
  "leicht": "v-pu4-klimawandel",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Manche Kinder machen sich Sorgen. Nach diesem Lernpfad gleich mit 4.8 weitermachen: Was kann man tun?\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3, 5, 6 und 9.\n\n| Ablauf | Minuten |\n| Hitzetage schätzen | 10 |\n| Messungen lesen | 20 |\n| Woher kommt es? | 15 |\n| Eis im Glas | 20 (dann 40 warten) |\n| Stimmt das? | 20 |\n| Schlagzeilen | 20 |\n| Üben | 45 |\n\n**Material je Gruppe:** zwei gleiche Gläser, Steine, Eiswürfel, wasserfester Stift.\n\n**Quellen (nachgesehen am 1. Jänner 2027):** CO₂: NOAA, Mauna Loa (1960 bis 2020), Weltmittel 2024: 423,9 ppm (WMO). Temperatur je Jahrzehnt: NASA GISTEMP, hier als Unterschied zu den 1880er-Jahren. 2025 war es laut WMO 1,43 °C wärmer als 1850 bis 1900. Österreich: rund 3,1 °C seit 1900 (Zweiter Österreichischer Sachstandsbericht Klimawandel, 2025). Hitzetage Linz: 5 im Mittel 1961 bis 1990, 38 im Jahr 2024 (Klimarückblick Oberösterreich 2024).\n\n**Das glauben viele:** siehe Schritt 7. Nicht beschämen: Wer so einen Satz sagt, hat ihn meist gehört. Immer die Prüffragen stellen lassen.\n\n**Gefühle ernst nehmen:** Das Thema macht manchen Angst. Darum folgt gleich der Lernpfad [[Lernpfad: Klimaschutz: Was bringt wie viel?]].\n\n**Schlagzeile 2** ist erfunden, damit sie nicht veraltet. Den echten Stand gemeinsam auf geosphere.at nachschauen.\n\n**Fächer verbinden:** Geografie, Politische Bildung, Digitale Grundbildung (Quellen prüfen).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Ein Hitzetag hat 30 °C oder mehr. Wie viele gab es früher in Linz, und wie viele 2024?**\n\n| | früher | 2024 |\n| A | 15 | 18 |\n| B | 5 | 12 |\n| C | 5 | 38 |\n| D | 20 | 20 |\n\n[[Klick]]\n\nSchau erst jetzt nach:\n\n[[Animation puhitze]]\n\n[[Klick]]\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| das Wetter | wie es heute ist |\n| das Klima | wie es im Durchschnitt über 30 Jahre ist |\n| der Durch­schnitt | der mittlere Wert |\n| die Ursache | der Grund |"
   },
   {
    "typ": "text",
    "titel": "Was sagen die Messungen?",
    "text": "**CO₂ ist ein Treibhausgas. Wie viel davon ist in der Luft?** Schieb den Regler Jahr für Jahr weiter.\n\n[[Animation pudaten]]\n\n[[Klick]]\n\n| Jahr | CO₂ in ppm |\n| 1960 | [[+]] 317 |\n| 2024 | [[+]] 424 |\n\n[[Klick]]\n\n> **ppm** heißt „Teilchen je Million“. 424 ppm: Von einer Million Luftteilchen sind 424 CO₂."
   },
   {
    "typ": "text",
    "titel": "Woher kommt das zusätzliche CO₂?",
    "text": "**Früher waren es immer rund 280 ppm. Woher kommt das zusätzliche CO₂?**\n\n[[Klick]]\n\n| Woher? | Beispiel |\n| Kohle, Öl, Gas | [[+]] heizen, Auto fahren, Strom |\n| Wald abholzen | [[+]] Die Bäume fehlen. |\n| Landwirtschaft | [[+]] Kühe machen Methan. |\n\n[[Klick]]\n\n> Das Klima hat sich seit 1850 vor allem durch den **Menschen** erwärmt.\n> **Wetter** ist, was heute passiert. **Klima** ist der Durchschnitt über **30 Jahre**."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-kw-graph-mc-l",
     "pu4-kw-ein-l",
     "pu4-kw-tab-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Forschen: Steigt das Wasser?",
    "text": "**Eis schmilzt. Steigt dann das Wasser?** Ihr braucht zwei Gläser mit Steinen und Eiswürfel.\n\n| | So geht es |\n| Glas 1 | Das Eis schwimmt im Wasser. |\n| Glas 2 | Das Eis liegt oben auf den Steinen. |\n\nMacht in beiden Gläsern sofort einen Strich beim Wasser. Wartet, bis das Eis weg ist.\n\n[[Klick]]\n\n| | Das Wasser |\n| Glas 1 (wie am Nordpol) | [[+]] bleibt gleich hoch |\n| Glas 2 (wie in Grönland) | [[+]] steigt |\n\n[[Klick]]\n\nNur schmelzendes Eis **an Land** lässt das Meer steigen. Dazu kommt: Warmes Wasser braucht mehr Platz."
   },
   {
    "typ": "text",
    "titel": "Stimmt das?",
    "text": "**Sechs Sätze, die man oft hört.** Steht auf, wenn ihr glaubt: Das stimmt.\n\n[[Animation puklimafakt]]"
   },
   {
    "typ": "text",
    "titel": "Forschen: Zwei Schlagzeilen prüfen",
    "text": "**Zwei erfundene Schlagzeilen. Welcher würdest du glauben?**\n\n| | |\n| 1 | „Kältester April seit Jahren, die Erwärmung war ein Irrtum!“ |\n| 2 | „GeoSphere Austria: Zehn der elf wärmsten Jahre liegen nach 2010“ |\n\n[[Klick]]\n\n| Frage | Nr. 1 | Nr. 2 |\n| Wer sagt es? | [[+]] steht nicht da | [[+]] ein Institut |\n| Wie lange? | [[+]] ein Monat | [[+]] viele Jahre |\n\n[[Klick]]\n\nNr. 2 kann man nachprüfen. Nr. 1 verwechselt **Wetter** und **Klima**."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-kw-quelle-mc-l",
     "pu4-kw-luecke-l",
     "pu4-kw-folge-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | CO₂ | von 280 auf rund 424 ppm |\n> | Erde | etwa 1,4 °C wärmer als um 1850 |\n> | Österreich | etwa 3 °C wärmer |\n> | Ursache | vor allem Kohle, Öl und Gas |\n> | Folgen | mehr Hitze, Starkregen, weniger Eis |\n\n**Rückblick:** C war richtig. Ergänze: „Wetter ist heute. Klima ist …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-kw-st-mc-l",
     "pu4-kw-st-winter-mc-l",
     "pu4-kw-st-linie-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-klimaschutz",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Klimaschutz: Was bringt wie viel?",
  "beschr": "Die CO₂-Badewanne steuern, große und kleine Brocken unterscheiden, den eigenen Tag auswerten und diskutieren. Etwa 155 Minuten.",
  "thema": "Wetter und Klima",
  "lehr": "**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3, 5, 7 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen und reihen | 10 |\n| Badewanne | 20 |\n| Was bringt wie viel? | 15 |\n| Drei Ebenen | 15 |\n| Mein Tag | 25 |\n| Vier-Ecken-Diskussion | 25 |\n| Üben | 45 |\n\n**Material:** vier Zettel für die Ecken.\n\n**Zahlen (gerundet, je Person und Jahr):** Verkehr: Umweltbundesamt, Emissionskennzahlen für das Jahr 2024 (Pkw 137 g, Bahn 3 g, Linienbus 40 g, Flugzeug bis 4000 km 248 g je Personenkilometer, mit Zusatzwirkung in großer Höhe). Flug Wien–Mallorca und zurück: 2600 km, also rund 650 kg. Fleisch halbieren: 410 kg (BOKU). Heizung: altes Einfamilienhaus mit vier Personen, Ölkessel gegen Wärmepumpe. Die kleinen Werte (Sackerl, Ladegerät, LED) sind eigene Schätzungen.\n\n**Badewanne:** Die Erwärmung wächst mit der gesamten ausgestoßenen Menge (0,45 °C je 1000 Milliarden Tonnen CO₂, Weltklimarat). Andere Gase sind nicht berücksichtigt. Dass es bei null Ausstoß kaum mehr wärmer wird, ist Stand der Forschung und eine gute Nachricht.\n\n**Ohne Zeigefinger:** Nicht nach dem Lebensstil der Familien fragen. Wer mit dem Auto gebracht wird, hat oft keinen Bus. Darum ist die zweite Ebene so wichtig.\n\n**Berufe:** Energieberatung, Raumplanung, Photovoltaik- und Installationstechnik.\n\n**Fächer verbinden:** Politische Bildung, Geografie, Deutsch (Brief an die Gemeinde).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Ein Mensch möchte sein CO₂ verringern. Was bringt am meisten?**\n\n| | Meine Vermu­tung |\n| A | nie mehr ein Plastiksackerl |\n| B | das Ladegerät immer ausstecken |\n| C | ein Flug nach Mallorca weniger |\n| D | alle Lampen gegen LED tauschen |\n\nReiht alle vier: Was bringt am meisten, was am wenigsten?"
   },
   {
    "typ": "text",
    "titel": "Die Badewanne",
    "text": "**Die Luft ist wie eine Badewanne: CO₂ rinnt hinein, nur ein Teil rinnt wieder ab.** Schaffst du es, bis 2100 unter 2 °C zu bleiben?\n\n[[Animation puwanne]]\n\n[[Klick]]\n\n| Ausstoß der Welt | Der Pegel |\n| bleibt gleich | [[+]] steigt immer weiter |\n| halbiert sich | [[+]] steigt langsamer |\n| sinkt auf null | [[+]] bleibt stehen |\n\n[[Klick]]\n\n> **Klimaneutral** heißt: nicht mehr CO₂ ausstoßen, als Wälder und Technik wieder aufnehmen.\n> Die EU will das bis **2050** schaffen, Österreich schon bis **2040**."
   },
   {
    "typ": "text",
    "titel": "Was bringt wie viel?",
    "text": "**Fünf Paare. Was spart mehr?** Schätzt zuerst, dann abstimmen.\n\n[[Animation puspar]]"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-ks-wanne-mc",
     "pu4-ks-tab",
     "pu4-ks-gross-ein"
    ]
   },
   {
    "typ": "text",
    "titel": "Wer kann was tun?",
    "text": "**Klimaschutz passiert auf drei Ebenen.** Findet zu jeder Ebene ein eigenes Beispiel.\n\n| Ebene | Beispiel | Wer ent­scheidet? |\n| Familie | [[+]] Rad statt Auto, weniger Fleisch | [[+]] wir |\n| Ge­meinde, Land | [[+]] Radwege, mehr Busse, Solar­dach | [[+]] Politik vor Ort |\n| Welt | [[+]] Vertrag von Paris: unter 2 °C bleiben | [[+]] die Staaten |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Mein Tag in CO₂",
    "text": "**Schreib einen ganz normalen Tag auf.** Ein Auto verursacht rund 140 g je Kilometer und Person, die Bahn 3 g, ein Linienbus 40 g, das Rad 0 g.\n\n| Weg | Kilometer | womit | CO₂ |\n| zur Schule | 5 km | Auto | [[+]] 700 g |\n| zur Schule | 5 km | Bus | [[+]] 200 g |\n| mein Weg: | | | |\n| mein Weg: | | | |\n\n[[Klick]]\n\nRechnet für die ganze Klasse zusammen. Was könnte sich leicht ändern, was nicht, und warum?"
   },
   {
    "typ": "text",
    "titel": "Diskussion: Was ist fair?",
    "text": "**Vier Meinungen. Wo stellst du dich hin?** Jede Ecke des Zimmers ist eine Meinung. Erklärt euch gegenseitig eure Gründe.\n\n| Ecke | Meinung |\n| 1 | „Jeder Mensch soll selbst entscheiden.“ |\n| 2 | „Der Staat soll klare Regeln machen.“ |\n| 3 | „Wer viel ausstößt, soll viel zahlen.“ |\n| 4 | „Zuerst sollen die reichen Länder sparen.“ |\n\n[[Klick]]\n\nWer wechselt nach der Diskussion die Ecke? Welcher Grund hat dich überzeugt?"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-ks-ebene-ein",
     "pu4-ks-weg-tab",
     "pu4-ks-werbung-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | große Brocken | Heizen, Auto, Flüge, Fleisch |\n> | kleine Brocken | Sackerl, Lade­geräte |\n> | klima­neutral | nicht mehr hinein, als wieder hinaus­geht |\n> | drei Ebenen | ich, Gemeinde, Welt |\n\n**Rückblick:** C war richtig, dann D, A und B. Schreib einen Vorschlag an eure Gemeinde: Was würde vielen gleichzeitig helfen?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-ks-st-mc",
     "pu4-ks-st-halb-mc",
     "pu4-ks-st-ebene-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-klimaschutz-l",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Klimaschutz: Was bringt wie viel?",
  "beschr": "Die CO₂-Badewanne steuern, große und kleine Brocken unterscheiden, den eigenen Tag auswerten und diskutieren. Etwa 155 Minuten.",
  "thema": "Wetter und Klima",
  "leicht": "v-pu4-klimaschutz",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Kinder entscheiden nicht, wie daheim geheizt oder Urlaub gemacht wird. Keine Schuldgefühle machen. Gut ist die Frage: Was können wir gemeinsam vorschlagen?\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3, 5, 7 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen und reihen | 10 |\n| Badewanne | 20 |\n| Was bringt wie viel? | 15 |\n| Drei Ebenen | 15 |\n| Mein Tag | 25 |\n| Vier-Ecken-Diskussion | 25 |\n| Üben | 45 |\n\n**Material:** vier Zettel für die Ecken.\n\n**Zahlen (gerundet, je Person und Jahr):** Verkehr: Umweltbundesamt, Emissionskennzahlen für das Jahr 2024 (Pkw 137 g, Bahn 3 g, Linienbus 40 g, Flugzeug bis 4000 km 248 g je Personenkilometer, mit Zusatzwirkung in großer Höhe). Flug Wien–Mallorca und zurück: 2600 km, also rund 650 kg. Fleisch halbieren: 410 kg (BOKU). Heizung: altes Einfamilienhaus mit vier Personen, Ölkessel gegen Wärmepumpe. Die kleinen Werte (Sackerl, Ladegerät, LED) sind eigene Schätzungen.\n\n**Badewanne:** Die Erwärmung wächst mit der gesamten ausgestoßenen Menge (0,45 °C je 1000 Milliarden Tonnen CO₂, Weltklimarat). Andere Gase sind nicht berücksichtigt. Dass es bei null Ausstoß kaum mehr wärmer wird, ist Stand der Forschung und eine gute Nachricht.\n\n**Ohne Zeigefinger:** Nicht nach dem Lebensstil der Familien fragen. Wer mit dem Auto gebracht wird, hat oft keinen Bus. Darum ist die zweite Ebene so wichtig.\n\n**Berufe:** Energieberatung, Raumplanung, Photovoltaik- und Installationstechnik.\n\n**Fächer verbinden:** Politische Bildung, Geografie, Deutsch (Brief an die Gemeinde).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Womit spart ein Mensch am meisten CO₂?**\n\n| | Ich glaube |\n| A | nie mehr ein Plastiksackerl |\n| B | das Ladegerät immer ausstecken |\n| C | einmal nicht nach Mallorca fliegen |\n| D | alle Lampen gegen LED tauschen |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| sparen | weniger verbrauchen |\n| der Ausstoß | was in die Luft geblasen wird |\n| klima­neutral | nicht mehr CO₂ hinein, als wieder hinausgeht |\n| die Gemeinde | dein Ort |"
   },
   {
    "typ": "text",
    "titel": "Die Badewanne",
    "text": "**Die Luft ist wie eine Badewanne. CO₂ rinnt hinein, nur wenig rinnt ab.** Dreh am Hahn!\n\n[[Animation puwanne]]\n\n[[Klick]]\n\n| Der Hahn | Das Wasser |\n| bleibt gleich offen | [[+]] steigt immer weiter |\n| ist halb zu | [[+]] steigt langsamer |\n| ist zu | [[+]] steigt nicht mehr |\n\n[[Klick]]\n\n> **Klimaneutral** heißt: nicht mehr CO₂ ausstoßen, als Wälder und Technik wieder aufnehmen.\n> Die EU will das bis **2050** schaffen, Österreich schon bis **2040**."
   },
   {
    "typ": "text",
    "titel": "Was bringt wie viel?",
    "text": "**Fünf Paare. Was spart mehr?** Zeigt links oder rechts.\n\n[[Animation puspar]]\n\n[[Klick]]\n\nViel sparen: **Heizen, Auto, Flüge, Fleisch**. Wenig sparen: Sackerl und Ladegerät."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-ks-wanne-mc-l",
     "pu4-ks-tab-l",
     "pu4-ks-gross-ein-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Wer kann was tun?",
    "text": "**Wer kann etwas tun?** Findet zu jeder Zeile ein eigenes Beispiel.\n\n| Wer? | Beispiel |\n| ich und meine Familie | [[+]] mit dem Rad fahren, weniger Fleisch essen |\n| die Gemeinde | [[+]] Radwege, mehr Busse, Solardach |\n| alle Länder zusammen | [[+]] Vertrag von Paris: unter 2 °C bleiben |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Mein Tag in CO₂",
    "text": "**Wie viel CO₂ macht dein Schulweg?** So viel ist es für **1 km** und eine Person:\n\n| Auto | Bus | Bahn | Rad |\n| 140 g | 40 g | 3 g | 0 g |\n\n[[Klick]]\n\n| Weg | womit | CO₂ |\n| 5 km | Auto | [[+]] 700 g |\n| 5 km | Bus | [[+]] 200 g |\n| mein Weg: | | |\n\n[[Klick]]\n\nErgänze: „Ich komme mit … Das macht … Gramm CO₂.“"
   },
   {
    "typ": "text",
    "titel": "Diskussion: Was ist fair?",
    "text": "**Vier Meinungen, vier Ecken. Wo stellst du dich hin?**\n\n| Ecke | Meinung |\n| 1 | „Jeder Mensch soll selbst entscheiden.“ |\n| 2 | „Der Staat soll Regeln machen.“ |\n| 3 | „Wer viel CO₂ macht, soll viel zahlen.“ |\n| 4 | „Zuerst sollen die reichen Länder sparen.“ |\n\n[[Klick]]\n\nSag deinen Grund: „Ich stehe hier, weil …“ Du darfst danach die Ecke wechseln."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-ks-ebene-ein-l",
     "pu4-ks-weg-tab-l",
     "pu4-ks-werbung-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | spart viel | Heizen, Auto, Flüge, Fleisch |\n> | spart wenig | Sackerl, Ladegeräte |\n> | klimaneutral | nicht mehr hinein, als wieder hinausgeht |\n> | wer? | ich, Gemeinde, Welt |\n\n**Rückblick:** C war richtig. Schreibt einen Satz an eure Gemeinde: „Wir wünschen uns …, weil …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-ks-st-mc-l",
     "pu4-ks-st-halb-mc-l",
     "pu4-ks-st-ebene-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-kraftwerke",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Kraftwerke im Vergleich",
  "beschr": "Ein Windrad bauen, sechs Kraftwerke vergleichen, eine kleine Stadt versorgen und im Gemeinderat abstimmen. Etwa 190 Minuten.",
  "thema": "Kraftwerke und Energieversorgung",
  "lehr": "**Zeit:** 4 Stunden. Kernweg: Schritte 1, 3, 5, 6 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Windrad bauen | 40 |\n| Kraftwerkstypen | 20 |\n| Eine Stadt versorgen | 25 |\n| Steckbriefe | 25 |\n| Gemeinderat | 30 |\n| Üben | 45 |\n\n**Material je Gruppe:** festes Papier, Holzspieß, dicker Trinkhalm, Faden, Büroklammern, Klebeband, ein Föhn für alle.\n\n**Zahlen:** Stromerzeugung Österreich 2025: 73,1 TWh, Verbrauch 71,5 TWh (E-Control, Austrian Power Grid). CO₂ je Kilowattstunde: mittlere Werte mit Bau und Brennstoff, Weltklimarat 2014. Zwentendorf: 5. November 1978, 50,47 % Nein.\n\n**Modell der Stadt:** mittlerer Bedarf 2 Megawatt, Windrad 3 Megawatt, Solardach 5 Kilowatt-Peak, Speicher 8 Megawattstunden. Der trübe Tag ist das eigentliche Problem. Weisen Sie darauf hin, dass ein Jahr mehr ist als drei Tage.\n\n**Das glauben viele:** „Im Kraftwerk werden Elektronen erzeugt.“ „Strom kann man im Netz speichern.“ „Atomkraftwerke machen den Strom direkt aus Strahlung.“ Auch dort wird Wasser gekocht.\n\n**Ethisch bewerten:** Der Lehrplan verlangt es. Trennen Sie Tatsachen und Werte, und lassen Sie jede begründete Meinung gelten.\n\n**Berufe:** Elektrotechnik, Mechatronik, Solarteurin und Solarteur, Energietechnik (HTL, Lehre).\n\n**Fächer verbinden:** Geografie, Politische Bildung, Technisches Werken.\n\n**Sicherheit:** Föhn nur kalt und nicht in Wassernähe.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Woher kommt der Strom in Österreich? Welche Quelle liefert am meisten?**\n\n| | Meine Vermu­tung |\n| A | Atomkraft |\n| B | Wind |\n| C | Wasserkraft |\n| D | Kohle |\n\n[[Klick]]\n\nSchätzt zuerst, wie viele von 100 Lampen diese Quelle betreibt.\n\n| Quelle | Lampen von 100 (2025) |\n| Wasser | [[+]] 51 |\n| Sonne | [[+]] 13 |\n| Gas | [[+]] 13 |\n| Wind | [[+]] 12 |\n| Holz, Biogas und anderes | [[+]] 11 |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Windrad hebt Büroklammern",
    "text": "**Baut ein Windrad aus Papier, einem Holzspieß und einem Trinkhalm.** An den Spieß kommt ein Faden mit Büroklammern.\n\n| | So geht es |\n| 1 | Papierrad falten und fest auf den Spieß stecken. |\n| 2 | Spieß durch den Trinkhalm schieben, den Halm am Tischrand ankleben. |\n| 3 | Mit dem Föhn (kalt) aus 50 cm Abstand anblasen. |\n\n| Ich ändere | Klammern gehoben |\n| 2 Flügel | |\n| 4 Flügel | |\n| stärker gedrehte Flügel | |\n\n[[Klick]]\n\nWelche Energie wird hier in welche umgewandelt?\n\n[[Klick]]\n\nBewegung der Luft in Bewegung des Rades, dann in Lageenergie der Klammern."
   },
   {
    "typ": "text",
    "titel": "So wird Strom gemacht",
    "text": "**Sechs Kraftwerke, fast immer dieselbe Idee. Welcher Teil kommt fast überall vor?**\n\n[[Animation pukwkette]]\n\n[[Klick]]\n\n> Fast jedes Kraftwerk dreht einen **Generator**: Ein Magnet dreht sich neben Spulen, und Strom fließt.\n> Nur die **Solarzelle** macht aus Licht direkt Strom."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-kr-kette-luecke",
     "pu4-kr-ein",
     "pu4-kr-dampf-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Eine Stadt versorgen",
    "text": "**Du planst den Strom für 5000 Haushalte.** Schaffst du an allen drei Tagen mehr als 90 % ohne Gas?\n\n[[Animation pudorf]]\n\n[[Klick]]\n\n| | Was habt ihr gebaut? | erneuerbar |\n| Sommer­tag | | |\n| Winter­tag | | |\n| trüber Tag | | |\n\n[[Klick]]\n\n> Strom muss genau dann gemacht werden, **wenn er gebraucht wird**.\n> Sonne und Wind brauchen darum **Speicher** und **Leitungen** zu den Nachbarn."
   },
   {
    "typ": "text",
    "titel": "Steckbrief der Kraftwerke",
    "text": "**Jede Gruppe übernimmt ein Kraftwerk und verteidigt es.** Die anderen suchen die Schwächen.\n\n| | gut | schlecht |\n| Wasser | [[+]] Tag und Nacht, regelbar | [[+]] stört Fluss und Fische |\n| Wind | [[+]] stark im Winter | [[+]] schwankt, weit sichtbar |\n| Sonne | [[+]] am Dach ist Platz | [[+]] nachts nichts, im Winter wenig |\n| Gas | [[+]] läuft sofort an | [[+]] CO₂, muss gekauft werden |\n| Atom | [[+]] wenig CO₂, viel Strom | [[+]] Abfall, Unfallgefahr, teuer |\n| Bio­masse | [[+]] regelbar, von hier | [[+]] braucht viel Wald und Feld |"
   },
   {
    "typ": "text",
    "titel": "Der Gemeinderat entscheidet",
    "text": "**Am Hügel neben dem Dorf sollen zwei Windräder stehen.** Zieht eine Rolle, bereitet euch fünf Minuten vor und stimmt am Ende ab.\n\n| Rolle | Was ist dir wichtig? |\n| Bürger­meisterin | Geld für die Gemeinde, Frieden im Dorf |\n| Anrainer | Ruhe, schöne Aussicht |\n| Energie­firma | viel Wind, kurze Leitung |\n| Vogel­schützer | Brutplätze, Zugvögel |\n| Jugend­liche | Klima in 50 Jahren |\n\n[[Klick]]\n\nWelche Gründe sind **messbar** (Lärm, Strom, Geld), welche sind **Werte**?\n\nWirklich passiert: 1978 stand in Zwentendorf ein fertiges Atomkraftwerk. Bei einer Volksabstimmung sagten 50,5 % Nein. Es ging nie in Betrieb."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-kr-graph-mc",
     "pu4-kr-tab",
     "pu4-kr-argument-ein"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Generator | macht aus Bewegung Strom |\n> | erneuer­bar | Wasser, Wind, Sonne, Holz |\n> | fossil | Kohle, Öl, Gas: viel CO₂ |\n> | Problem | Strom wird nicht immer dann gemacht, wenn man ihn braucht |\n> | Lösung | Speicher, Leitungen, Sparen |\n\n**Rückblick:** C war richtig. Im Winter kauft Österreich oft Strom aus dem Ausland. Warum gerade im Winter?\n\n[[Klick]]\n\nDie Flüsse führen wenig Wasser, die Sonne scheint kurz, und man braucht mehr Strom."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-kr-st-mc",
     "pu4-kr-st-solar-mc",
     "pu4-kr-st-plan-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-kraftwerke-l",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Kraftwerke im Vergleich",
  "beschr": "Ein Windrad bauen, sechs Kraftwerke vergleichen, eine kleine Stadt versorgen und im Gemeinderat abstimmen. Etwa 190 Minuten.",
  "thema": "Kraftwerke und Energieversorgung",
  "leicht": "v-pu4-kraftwerke",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Beim Rollenspiel geben die Satzanfänge Sicherheit. Wer nicht spielen will, zählt die Stimmen oder schreibt die Gründe auf.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 4 Stunden. Kernweg: Schritte 1, 3, 5, 6 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Windrad bauen | 40 |\n| Kraftwerkstypen | 20 |\n| Eine Stadt versorgen | 25 |\n| Steckbriefe | 25 |\n| Gemeinderat | 30 |\n| Üben | 45 |\n\n**Material je Gruppe:** festes Papier, Holzspieß, dicker Trinkhalm, Faden, Büroklammern, Klebeband, ein Föhn für alle.\n\n**Zahlen:** Stromerzeugung Österreich 2025: 73,1 TWh, Verbrauch 71,5 TWh (E-Control, Austrian Power Grid). CO₂ je Kilowattstunde: mittlere Werte mit Bau und Brennstoff, Weltklimarat 2014. Zwentendorf: 5. November 1978, 50,47 % Nein.\n\n**Modell der Stadt:** mittlerer Bedarf 2 Megawatt, Windrad 3 Megawatt, Solardach 5 Kilowatt-Peak, Speicher 8 Megawattstunden. Der trübe Tag ist das eigentliche Problem. Weisen Sie darauf hin, dass ein Jahr mehr ist als drei Tage.\n\n**Das glauben viele:** „Im Kraftwerk werden Elektronen erzeugt.“ „Strom kann man im Netz speichern.“ „Atomkraftwerke machen den Strom direkt aus Strahlung.“ Auch dort wird Wasser gekocht.\n\n**Ethisch bewerten:** Der Lehrplan verlangt es. Trennen Sie Tatsachen und Werte, und lassen Sie jede begründete Meinung gelten.\n\n**Berufe:** Elektrotechnik, Mechatronik, Solarteurin und Solarteur, Energietechnik (HTL, Lehre).\n\n**Fächer verbinden:** Geografie, Politische Bildung, Technisches Werken.\n\n**Sicherheit:** Föhn nur kalt und nicht in Wassernähe.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Woher kommt in Österreich der meiste Strom?**\n\n| | Ich glaube |\n| A | aus Atomkraft |\n| B | aus Wind |\n| C | aus Wasserkraft |\n| D | aus Kohle |\n\n[[Klick]]\n\n| Von 100 Lampen brennen | mit |\n| [[+]] 51 | Wasser |\n| [[+]] 13 | Sonne |\n| [[+]] 13 | Gas |\n| [[+]] 12 | Wind |\n| [[+]] 11 | Holz und anderem |\n\n[[Klick]]\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| der Generator | macht aus Bewegung Strom |\n| erneuerbar | geht nie aus: Wasser, Wind, Sonne |\n| der Speicher | hebt Energie für später auf |\n| der Haushalt | alle, die in einer Wohnung leben |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Windrad hebt Büroklammern",
    "text": "**Baut ein Windrad, das Büroklammern hebt.** Ihr braucht Papier, einen Holzspieß, einen Trinkhalm und einen Faden.\n\n| | So geht es |\n| 1 | Papierrad falten und auf den Spieß stecken. |\n| 2 | Spieß durch den Halm schieben. Halm am Tisch ankleben. |\n| 3 | Faden mit Klammern an den Spieß binden. Mit dem Föhn (kalt) blasen. |\n\n[[Klick]]\n\n| | Wie viele Klammern? |\n| 2 Flügel | |\n| 4 Flügel | |\n\n[[Klick]]\n\nErgänzt: „Der Wind bewegt das …, das Rad hebt die …“"
   },
   {
    "typ": "text",
    "titel": "So wird Strom gemacht",
    "text": "**Sechs Kraftwerke. Welcher Teil kommt fast überall vor?**\n\n[[Animation pukwkette]]\n\n[[Klick]]\n\n> Fast jedes Kraftwerk dreht einen **Generator**. Er macht aus Bewegung Strom.\n> Nur die **Solarzelle** macht aus Licht direkt Strom."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-kr-kette-luecke-l",
     "pu4-kr-ein-l",
     "pu4-kr-dampf-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Eine Stadt versorgen",
    "text": "**Du bist für den Strom in einer kleinen Stadt zuständig.** Was baust du? Schaffst du es auch am trüben Tag?\n\n[[Animation pudorf]]\n\n[[Klick]]\n\nErgänzt: „In der Nacht macht die … keinen Strom. Dann brauchen wir …“\n\n[[Klick]]\n\n> Strom muss genau dann gemacht werden, **wenn er gebraucht wird**.\n> Sonne und Wind brauchen darum **Speicher** und **Leitungen**."
   },
   {
    "typ": "text",
    "titel": "Steckbrief der Kraftwerke",
    "text": "**Jedes Kraftwerk hat Vorteile und Nachteile.** Jede Gruppe stellt eines vor.\n\n| | gut | schlecht |\n| Wasser | [[+]] Tag und Nacht | [[+]] stört die Fische |\n| Wind | [[+]] stark im Winter | [[+]] weht nicht immer |\n| Sonne | [[+]] Platz am Dach | [[+]] in der Nacht nichts |\n| Gas | [[+]] läuft sofort an | [[+]] viel CO₂ |\n| Atom | [[+]] wenig CO₂ | [[+]] gefährlicher Abfall |"
   },
   {
    "typ": "text",
    "titel": "Der Gemeinderat entscheidet",
    "text": "**Neben dem Dorf sollen zwei Windräder stehen.** Zieht eine Rolle. Was ist dir wichtig?\n\n| Rolle | Mir ist wichtig |\n| Bürger­meisterin | Geld für das Dorf |\n| Nachbar | Ruhe, schöne Aussicht |\n| Firma | viel Wind |\n| Vogel­schützer | Vögel |\n| Jugend­liche | gutes Klima |\n\n[[Klick]]\n\nSag: „Ich bin … Ich bin dafür (dagegen), weil …“ Am Ende stimmt ihr ab."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-kr-graph-mc-l",
     "pu4-kr-tab-l",
     "pu4-kr-argument-ein-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Generator | macht aus Bewegung Strom |\n> | erneuerbar | Wasser, Wind, Sonne, Holz |\n> | fossil | Kohle, Öl, Gas: viel CO₂ |\n> | Problem | Strom wird nicht immer dann gemacht, wenn man ihn braucht |\n> | Lösung | Speicher, Leitungen, Sparen |\n\n**Rückblick:** C war richtig. Wo ist das nächste Kraftwerk bei euch? Frag jemanden zu Hause."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-kr-st-mc-l",
     "pu4-kr-st-solar-mc-l",
     "pu4-kr-st-plan-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-strahlung",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Strahlung im Alltag und in der Medizin",
  "beschr": "Infrarot mit dem Handy sehen, UV-Perlen, die Strahlen-Familie und was durch Hand, Glas und Blei kommt. Etwa 155 Minuten.",
  "thema": "Strahlung und Radioaktivität",
  "lehr": "**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3, 5 und 8.\n\n| Ablauf | Minuten |\n| Aufstehen | 5 |\n| Fern­bedienung und Perlen | 30 |\n| Strahlen-Familie | 20 |\n| Was kommt durch? | 20 |\n| Nachrichten und Recherche | 35 |\n| Üben | 45 |\n\n**Material:** Fernbedienung, Handy (die vordere Kamera zeigt Infrarot oft besser), UV-Perlen (20 Stück unter 5 Euro), Sonnencreme, T-Shirt, Glasscheibe. Hinter dem Fenster werden die Perlen etwas bunt, weil ein Teil des UV (UV-A) durchkommt. Das ist ein guter Anlass zum Nachdenken: Die Animation zeigt das UV, das Sonnenbrand macht (UV-B).\n\n**Handystrahlung:** Die Internationale Agentur für Krebsforschung stuft Radiowellen seit 2011 als „möglicherweise krebserregend“ ein, das heißt: Ein Zusammenhang ist nicht bewiesen und nicht ganz ausgeschlossen. Große Auswertungen für die Weltgesundheitsorganisation (2024) fanden keinen Zusammenhang mit Hirntumoren.\n\n**Das glauben viele:** „Strahlung ist immer radioaktiv.“ „Die Mikrowelle macht das Essen radioaktiv.“ „Röntgenstrahlen bleiben im Körper.“ „Bei Wolken gibt es kein UV.“\n\n**Sicherheit:** Nie direkt in die Sonne oder in einen Laser schauen.\n\n**Berufe:** Radiologietechnologie, Nachrichtentechnik, Augenoptik.\n\n**Fächer verbinden:** Biologie (Haut), Digitale Grundbildung (Quellen).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Was davon ist Strahlung?**\n\n| | |\n| A | das Signal vom WLAN |\n| B | die Wärme vom Lagerfeuer |\n| C | das Licht einer Lampe |\n| D | das Röntgenbild beim Arzt |\n\nSteht bei jedem Punkt auf, bei dem ihr Ja sagt. Was ist gefährlich, was nicht?"
   },
   {
    "typ": "text",
    "titel": "Forschen: Unsichtbares sehen",
    "text": "**Ihr braucht eine Fernbedienung und ein Handy.** Haltet die Fernbedienung vor die Handykamera und drückt eine Taste.\n\n| | Mit dem Auge | Am Handybild |\n| Fern­bedienung vorne | | |\n\n[[Klick]]\n\nWas sendet die Fernbedienung?\n\n[[Klick]]\n\nInfrarot. Unser Auge sieht es nicht, manche Kameras schon.\n\n**Zweiter Versuch: UV-Perlen.** Sie werden in der Sonne bunt. Deckt je eine Perle ab und wartet eine Minute am offenen Fenster.\n\n| ohne Schutz | Sonnen­creme | T-Shirt | Fenster­glas |\n| | | | |"
   },
   {
    "typ": "text",
    "titel": "Die Strahlen-Familie",
    "text": "**Radio, Licht und Röntgen sind Verwandte.** Tipp die Mitglieder der Reihe nach an.\n\n[[Animation pustrahlen]]\n\n[[Klick]]\n\n> Alle sind **elektromagnetische Wellen** und gleich schnell wie Licht.\n> Je **kürzer** die Welle, desto mehr Energie hat jede einzelne Portion.\n> **UV**, **Röntgen** und **Gamma** können Zellen schädigen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-sr-zuord",
     "pu4-sr-ein",
     "pu4-sr-hitze-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Was kommt durch?",
    "text": "**Jede Strahlung hat andere Lieblingshindernisse.** Schätzt zuerst: Wie viele von zehn kommen durch?\n\n[[Animation pudurch]]\n\n[[Klick]]\n\n| | Glas | Stoff | Hand | Blei |\n| Radio | [[+]] ja | [[+]] ja | [[+]] ja | [[+]] nein |\n| Licht | [[+]] ja | [[+]] wenig | [[+]] kaum | [[+]] nein |\n| UV | [[+]] kaum | [[+]] kaum | [[+]] nein | [[+]] nein |\n| Rönt­gen | [[+]] ja | [[+]] ja | [[+]] Haut ja, Knochen kaum | [[+]] nein |"
   },
   {
    "typ": "text",
    "titel": "Nachrichten mit Strahlung",
    "text": "**Wenn du ein Video schaust, reist es mit mehreren Strahlen.** Wo fährt welche?\n\n| Weg | Strahlung |\n| Satellit zur Schüssel | [[+]] Mikro­wellen |\n| Glasfaser unter der Straße | [[+]] Infrarot (Laser) |\n| WLAN im Zimmer | [[+]] Radio­wellen |\n| Bildschirm zum Auge | [[+]] Licht |\n\n[[Klick]]\n\n**Recherche:** „Ist Handystrahlung gefährlich?“ Sucht zwei Antworten und bewertet sie.\n\n| Prüffrage | Quelle 1 | Quelle 2 |\n| Wer schreibt das? | | |\n| Gibt es Messungen? | | |\n| Will jemand etwas verkaufen? | | |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-sr-uv-mc",
     "pu4-sr-luecke",
     "pu4-sr-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Radio, Mikro­wellen | Nachrichten, Kochen |\n> | Infra­rot | Wärme, Fern­bedienung |\n> | Licht | das Einzige, was wir sehen |\n> | UV | Sonnen­brand: Schatten, T-Shirt, Creme |\n> | Röntgen, Gamma | Medizin, nur so viel wie nötig |\n\n**Rückblick:** Alle vier Antworten sind Strahlung. „Strahlung“ heißt also noch lange nicht „gefährlich“. Worauf kommt es an?\n\n[[Klick]]\n\nAuf die Art, die Stärke und die Dauer."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-sr-st-mc",
     "pu4-sr-st-glas-mc",
     "pu4-sr-st-schnell-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-strahlung-l",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Strahlung im Alltag und in der Medizin",
  "beschr": "Infrarot mit dem Handy sehen, UV-Perlen, die Strahlen-Familie und was durch Hand, Glas und Blei kommt. Etwa 155 Minuten.",
  "thema": "Strahlung und Radioaktivität",
  "leicht": "v-pu4-strahlung",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Beim Wort „Strahlung“ denken viele sofort an Gefahr. Darum zuerst die Lampe und das Lagerfeuer nennen lassen. Zum Abdecken der Perlen nur Creme und Stoff verwenden.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 bis 4 Stunden. Kernweg: Schritte 1 bis 3, 5 und 8.\n\n| Ablauf | Minuten |\n| Aufstehen | 5 |\n| Fern­bedienung und Perlen | 30 |\n| Strahlen-Familie | 20 |\n| Was kommt durch? | 20 |\n| Nachrichten und Recherche | 35 |\n| Üben | 45 |\n\n**Material:** Fernbedienung, Handy (die vordere Kamera zeigt Infrarot oft besser), UV-Perlen (20 Stück unter 5 Euro), Sonnencreme, T-Shirt, Glasscheibe. Hinter dem Fenster werden die Perlen etwas bunt, weil ein Teil des UV (UV-A) durchkommt. Das ist ein guter Anlass zum Nachdenken: Die Animation zeigt das UV, das Sonnenbrand macht (UV-B).\n\n**Handystrahlung:** Die Internationale Agentur für Krebsforschung stuft Radiowellen seit 2011 als „möglicherweise krebserregend“ ein, das heißt: Ein Zusammenhang ist nicht bewiesen und nicht ganz ausgeschlossen. Große Auswertungen für die Weltgesundheitsorganisation (2024) fanden keinen Zusammenhang mit Hirntumoren.\n\n**Das glauben viele:** „Strahlung ist immer radioaktiv.“ „Die Mikrowelle macht das Essen radioaktiv.“ „Röntgenstrahlen bleiben im Körper.“ „Bei Wolken gibt es kein UV.“\n\n**Sicherheit:** Nie direkt in die Sonne oder in einen Laser schauen.\n\n**Berufe:** Radiologietechnologie, Nachrichtentechnik, Augenoptik.\n\n**Fächer verbinden:** Biologie (Haut), Digitale Grundbildung (Quellen).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Was davon ist Strahlung?** Steht bei jedem auf, bei dem ihr Ja sagt.\n\n| | |\n| A | das Signal vom WLAN |\n| B | die Wärme vom Lagerfeuer |\n| C | das Licht einer Lampe |\n| D | das Röntgenbild beim Arzt |\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| unsichtbar | Man kann es nicht sehen. |\n| das Infrarot | Wärme­strahlung |\n| UV | macht Sonnenbrand |\n| das Röntgen | zeigt Knochen |\n| schädigen | krank oder kaputt machen |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Unsichtbares sehen",
    "text": "**Haltet eine Fernbedienung vor die Handykamera und drückt eine Taste.** Was seht ihr am Handy?\n\n[[Klick]]\n\nEin Licht blinkt! Die Fernbedienung sendet **Infrarot**. Unser Auge sieht es nicht, manche Kameras schon.\n\n[[Klick]]\n\n**Zweiter Versuch: UV-Perlen.** Sie werden in der Sonne bunt. Deckt sie ab und wartet eine Minute.\n\n| Schutz | Wird die Perle bunt? |\n| ohne | |\n| Sonnencreme | |\n| T-Shirt | |"
   },
   {
    "typ": "text",
    "titel": "Die Strahlen-Familie",
    "text": "**Radio, Licht und Röntgen sind Verwandte.** Tipp sie der Reihe nach an.\n\n[[Animation pustrahlen]]\n\n[[Klick]]\n\n| Strahlung | Das kenne ich |\n| Radio­wellen | [[+]] Radio, WLAN, Handy |\n| Infrarot | [[+]] Wärme vom Feuer |\n| Licht | [[+]] alles, was ich sehe |\n| UV | [[+]] Sonnenbrand |\n| Röntgen | [[+]] Bild von Knochen |\n\n[[Klick]]\n\n> Alle sind gleich schnell wie Licht.\n> **UV**, **Röntgen** und **Gamma** können Zellen schädigen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-sr-zuord-l",
     "pu4-sr-ein-l",
     "pu4-sr-hitze-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Was kommt durch?",
    "text": "**Zehn Strahlen fliegen auf eine Wand. Wie viele kommen durch?** Schätzt zuerst.\n\n[[Animation pudurch]]\n\n[[Klick]]\n\n| | Glas | Hand | Blei |\n| Licht | [[+]] ja | [[+]] kaum | [[+]] nein |\n| UV | [[+]] kaum | [[+]] nein | [[+]] nein |\n| Röntgen | [[+]] ja | [[+]] Haut ja, Knochen kaum | [[+]] nein |"
   },
   {
    "typ": "text",
    "titel": "Nachrichten mit Strahlung",
    "text": "**Du schaust ein Video. Welche Strahlung bringt es zu dir?**\n\n| Weg | Strahlung |\n| WLAN im Zimmer | [[+]] Radio­wellen |\n| Glasfaser unter der Straße | [[+]] Infrarot |\n| Bildschirm zum Auge | [[+]] Licht |\n\n[[Klick]]\n\n**Sucht im Internet:** „Ist Handystrahlung gefährlich?“ Fragt bei jeder Seite:\n\n| Frage | ja oder nein? |\n| Steht da, wer es geschrieben hat? | |\n| Gibt es Messungen? | |\n| Will jemand etwas verkaufen? | |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-sr-uv-mc-l",
     "pu4-sr-luecke-l",
     "pu4-sr-tab-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Radio, Mikro­wellen | Nachrichten, Kochen |\n> | Infrarot | Wärme, Fern­bedienung |\n> | Licht | das Einzige, was wir sehen |\n> | UV | Sonnenbrand: Schatten, T-Shirt, Creme |\n> | Röntgen, Gamma | Medizin, nur so viel wie nötig |\n\n**Rückblick:** Alle vier sind Strahlung. Nicht jede Strahlung ist gefährlich. Nenne eine harmlose und eine gefährliche."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-sr-st-mc-l",
     "pu4-sr-st-glas-mc-l",
     "pu4-sr-st-schnell-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-zerfall",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Radioaktiver Zerfall",
  "beschr": "Mit 50 Würfeln die Halbwertszeit entdecken, drei Strahlenarten und das Alter von Ötzi. Etwa 130 Minuten.",
  "thema": "Strahlung und Radioaktivität",
  "lehr": "**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 4, 6 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Würfel | 25 |\n| Zufall mit Plan | 10 |\n| Halbwertszeit | 15 |\n| Drei Arten | 20 |\n| Ötzi | 10 |\n| Üben | 45 |\n\n**Material je Gruppe:** 50 kleine Würfel. Ersatz: 50 Centmünzen, „Zahl“ scheidet aus, dann ist die Halbwertszeit genau ein Wurf. Auch die ganze Klasse kann spielen: Alle stehen auf und werfen eine Münze, wer Zahl hat, setzt sich.\n\n**Das glauben viele:** „Nach zwei Halbwertszeiten ist alles weg.“ „Alte Kerne zerfallen eher als junge.“ „Was bestrahlt wird, wird radioaktiv.“ Das Würfeln hilft: Der Würfel weiß nicht, wie oft er schon geworfen wurde.\n\n**Hintergrund:** Beim Betazerfall fliegt noch ein zweites, kaum nachweisbares Teilchen mit (Antineutrino), hier weggelassen. Bei 60 Würfeln beträgt die „Halbwertszeit“ rechnerisch 3,8 Würfe. Ötzi: gefunden 1991, gestorben um 3250 vor Christus. Radiokarbonwerte müssen mit Baumringen geeicht werden, daher die gerundeten Zahlen.\n\n**Für Schnelle:** Die Animation [[Lernpfad: Ionisierende Strahlung: Nutzen und Schutz]] führt weiter.\n\n**Fächer verbinden:** Mathematik (Zufall, halbieren), Geschichte (Altersbestimmung), Chemie (Atombau).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**100 radioaktive Atome. Nach einer Stunde sind noch 50 übrig. Wie viele sind es nach zwei Stunden?**\n\n| | Meine Vermu­tung |\n| A | 0 |\n| B | 25 |\n| C | 50 |\n| D | 100 |\n\nBegründe deine Wahl in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Forschen: Würfel zerfallen",
    "text": "**Jede Gruppe braucht 50 Würfel (oder 50 Münzen).** Alle werfen. Wer eine Sechs zeigt, scheidet aus. Zählt die übrigen.\n\n| Wurf | 0 | 1 | 2 | 3 | 4 | 5 | 6 |\n| übrig | 50 | | | | | | |\n\n[[Klick]]\n\nZeichnet die Zahlen in ein Diagramm. Nach wie vielen Würfen ist die Hälfte weg? Vergleicht mit den anderen Gruppen."
   },
   {
    "typ": "text",
    "titel": "Zufall mit Plan",
    "text": "**Hier sind 60 Würfel. Kannst du vorhersagen, welcher als Nächster ausscheidet?**\n\n[[Animation puwuerfel]]\n\n[[Klick]]\n\n> Wann **ein** Kern zerfällt, ist **Zufall**.\n> Von **sehr vielen** zerfällt in gleicher Zeit immer der gleiche **Anteil**."
   },
   {
    "typ": "text",
    "titel": "Halbwertszeit",
    "text": "**Nach einer Halbwertszeit ist die Hälfte der Kerne zerfallen.** Und dann?\n\n| Halbwerts­zeiten | übrig von 800 |\n| 0 | 800 |\n| 1 | [[+]] 400 |\n| 2 | [[+]] 200 |\n| 3 | [[+]] 100 |\n| 4 | [[+]] 50 |\n\n[[Klick]]\n\n| Stoff | Halbwerts­zeit | Wo? |\n| Tech­netium | 6 Stunden | Medizin |\n| Radon | 4 Tage | Luft im Keller |\n| Kohlen­stoff-14 | 5700 Jahre | Alter von Knochen |\n| Pluto­nium | 24 000 Jahre | Atommüll |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-ze-hz-tab",
     "pu4-ze-zufall-mc",
     "pu4-ze-graph-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Was fliegt heraus?",
    "text": "**Ein instabiler Kern wird etwas los.** Es gibt drei Arten.\n\n[[Animation pustrahler]]\n\n[[Klick]]\n\n| | Was ist es? | Was hält es auf? |\n| α (Alpha) | [[+]] 2 Protonen und 2 Neutronen | [[+]] ein Blatt Papier |\n| β (Beta) | [[+]] ein schnelles Elektron | [[+]] ein paar mm Aluminium |\n| γ (Gamma) | [[+]] Strahlung wie Licht, aber viel stärker | [[+]] dickes Blei schwächt es |\n\n[[Klick]]\n\n> **Radioaktiv** ist ein Stoff, dessen Kerne von selbst zerfallen und dabei Strahlung aussenden."
   },
   {
    "typ": "text",
    "titel": "Wie alt ist Ötzi?",
    "text": "**Solange ein Mensch lebt, nimmt er mit dem Essen Kohlenstoff-14 auf. Danach zerfällt es.** Bei Ötzi war noch etwas mehr als die Hälfte da.\n\n| Anteil übrig | Jahre vergangen |\n| alles | 0 |\n| die Hälfte | [[+]] 5700 |\n| ein Viertel | [[+]] 11 400 |\n\n[[Klick]]\n\nÖtzi hatte noch rund 53 %. Ist er älter oder jünger als 5700 Jahre?\n\n[[Klick]]\n\nJünger: rund 5300 Jahre."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-ze-arten-zuord",
     "pu4-ze-luecke",
     "pu4-ze-alter-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | radio­aktiv | Der Kern zerfällt von selbst. |\n> | ein Kern | Zufall |\n> | viele Kerne | In der Halbwerts­zeit zerfällt die Hälfte. |\n> | α, β, γ | Papier, Aluminium, dickes Blei |\n\n**Rückblick:** B war richtig. Warum nicht 0?\n\n[[Klick]]\n\nEs zerfällt immer die Hälfte von dem, was noch da ist."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-ze-st-mc",
     "pu4-ze-st-drei-mc",
     "pu4-ze-st-muenze-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-zerfall-l",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Radioaktiver Zerfall",
  "beschr": "Mit 50 Würfeln die Halbwertszeit entdecken, drei Strahlenarten und das Alter von Ötzi. Etwa 130 Minuten.",
  "thema": "Strahlung und Radioaktivität",
  "leicht": "v-pu4-zerfall",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Hier mit Münzen statt mit Würfeln arbeiten: Bei jedem Wurf kommt die Hälfte weg, ein Wurf ist also genau eine Halbwertszeit.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 4, 6 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Würfel | 25 |\n| Zufall mit Plan | 10 |\n| Halbwertszeit | 15 |\n| Drei Arten | 20 |\n| Ötzi | 10 |\n| Üben | 45 |\n\n**Material je Gruppe:** 50 kleine Würfel. Ersatz: 50 Centmünzen, „Zahl“ scheidet aus, dann ist die Halbwertszeit genau ein Wurf. Auch die ganze Klasse kann spielen: Alle stehen auf und werfen eine Münze, wer Zahl hat, setzt sich.\n\n**Das glauben viele:** „Nach zwei Halbwertszeiten ist alles weg.“ „Alte Kerne zerfallen eher als junge.“ „Was bestrahlt wird, wird radioaktiv.“ Das Würfeln hilft: Der Würfel weiß nicht, wie oft er schon geworfen wurde.\n\n**Hintergrund:** Beim Betazerfall fliegt noch ein zweites, kaum nachweisbares Teilchen mit (Antineutrino), hier weggelassen. Bei 60 Würfeln beträgt die „Halbwertszeit“ rechnerisch 3,8 Würfe. Ötzi: gefunden 1991, gestorben um 3250 vor Christus. Radiokarbonwerte müssen mit Baumringen geeicht werden, daher die gerundeten Zahlen.\n\n**Für Schnelle:** Die Animation [[Lernpfad: Ionisierende Strahlung: Nutzen und Schutz]] führt weiter.\n\n**Fächer verbinden:** Mathematik (Zufall, halbieren), Geschichte (Altersbestimmung), Chemie (Atombau).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**100 Atome. Nach einer Stunde sind noch 50 da, die anderen sind zerfallen. Wie viele sind es nach zwei Stunden?**\n\n| | Ich glaube |\n| A | 0 |\n| B | 25 |\n| C | 50 |\n| D | 100 |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| der Kern | die Mitte von einem Atom |\n| zerfallen | auseinandergehen, zu etwas anderem werden |\n| der Zufall | Man kann es nicht vorhersagen, wie beim Würfeln. |\n| die Hälfte | einer von zwei gleichen Teilen |"
   },
   {
    "typ": "text",
    "titel": "Forschen: Würfel zerfallen",
    "text": "**Jede Gruppe hat 50 Münzen.** Werft alle. Wer „Zahl“ zeigt, ist zerfallen und kommt weg. Zählt, was übrig ist.\n\n| Wurf | 0 | 1 | 2 | 3 | 4 |\n| übrig | 50 | | | | |\n\n[[Klick]]\n\nErgänzt: „Bei jedem Wurf kommt ungefähr die … weg.“\n\n[[Klick]]\n\nUngefähr die **Hälfte**. Ganz genau kann man es nie vorhersagen."
   },
   {
    "typ": "text",
    "titel": "Zufall mit Plan",
    "text": "**60 Würfel. Weißt du, welcher als Nächster wegkommt?**\n\n[[Animation puwuerfel]]\n\n[[Klick]]\n\n> Wann **ein** Kern zerfällt, ist **Zufall**.\n> Von **sehr vielen** zerfällt in gleicher Zeit immer der gleiche **Anteil**."
   },
   {
    "typ": "text",
    "titel": "Halbwertszeit",
    "text": "**In einer Halbwertszeit zerfällt die Hälfte der Kerne.** Und dann?\n\n| Halbwerts­zeiten | übrig |\n| 0 | 800 |\n| 1 | [[+]] 400 |\n| 2 | [[+]] 200 |\n| 3 | [[+]] 100 |\n\n[[Klick]]\n\nJeder Stoff hat seine eigene Halbwertszeit:\n\n| Stoff | Halbwerts­zeit |\n| Technetium (Medizin) | 6 Stunden |\n| Radon (Luft im Keller) | 4 Tage |\n| Plutonium (Atommüll) | 24 000 Jahre |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-ze-hz-tab-l",
     "pu4-ze-zufall-mc-l",
     "pu4-ze-graph-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Was fliegt heraus?",
    "text": "**Beim Zerfall fliegt etwas heraus.** Es gibt drei Arten von Strahlung.\n\n[[Animation pustrahler]]\n\n[[Klick]]\n\n| | Was hält es auf? |\n| α (Alpha) | [[+]] ein Blatt Papier |\n| β (Beta) | [[+]] ein paar mm Aluminium |\n| γ (Gamma) | [[+]] dickes Blei schwächt es |\n\n[[Klick]]\n\n> **Radioaktiv** ist ein Stoff, dessen Kerne von selbst zerfallen und dabei Strahlung aussenden."
   },
   {
    "typ": "text",
    "titel": "Wie alt ist Ötzi?",
    "text": "**In jedem Lebewesen ist ein wenig Kohlenstoff-14. Nach dem Tod zerfällt es.** So findet man heraus, wie alt etwas ist.\n\n| übrig | Jahre vergangen |\n| alles | 0 |\n| die Hälfte | [[+]] 5700 |\n| ein Viertel | [[+]] 11 400 |\n\n[[Klick]]\n\nBei Ötzi war noch etwas mehr als die Hälfte da. Ist er älter oder jünger als 5700 Jahre?\n\n[[Klick]]\n\nJünger: Er ist rund **5300 Jahre** alt."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-ze-arten-zuord-l",
     "pu4-ze-luecke-l",
     "pu4-ze-alter-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | radioaktiv | Der Kern zerfällt von selbst. |\n> | ein Kern | Zufall |\n> | viele Kerne | In der Halbwertszeit zerfällt die Hälfte. |\n> | α, β, γ | Papier, Aluminium, dickes Blei |\n\n**Rückblick:** B war richtig. Ergänze: „Es zerfällt immer die Hälfte von dem, was …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-ze-st-mc-l",
     "pu4-ze-st-drei-mc-l",
     "pu4-ze-st-muenze-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-schutz",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Ionisierende Strahlung: Nutzen und Schutz",
  "beschr": "Woher die Strahlung kommt, was mehr Dosis bringt und wie man sich schützt: Abstand, Aufenthalt, Abschirmung. Etwa 140 Minuten.",
  "thema": "Strahlung und Radioaktivität",
  "lehr": "**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 3, 5, 7 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Quellen | 15 |\n| Dosis-Spiel | 15 |\n| Drei A | 20 |\n| Papier, Alu, Blei | 15 |\n| Nutzen und Risiko | 25 |\n| Üben | 45 |\n\n**Kein Versuch mit Strahlern nötig.** Wer einen Geigerzähler hat: Die natürliche Strahlung im Klassenzimmer messen (Nulleffekt), dann an einer Granitplatte. Schulstrahler nur nach den geltenden Vorschriften verwenden.\n\n**Zahlen:** Durchschnitt in Österreich rund 6 mSv im Jahr, davon 4,3 natürlich (Radon rund 3) und 1,7 Medizin (Strahlenschutzbericht des Bundes). Grenzwert für die Bevölkerung durch künstliche Quellen (ohne Medizin): 1 mSv im Jahr, für beruflich Exponierte 20 mSv. Strahlenkrankheit erst ab rund 1000 mSv in kurzer Zeit.\n\n**Radonkarte:** Auf geoland.at und radon.gv.at kann man die eigene Gemeinde nachschauen.\n\n**Das glauben viele:** „Nach dem Röntgen strahlt man selbst.“ „Künstliche Strahlung ist gefährlicher als natürliche.“ Dem Körper ist die Herkunft egal, es zählen Art und Dosis.\n\n**Behutsam sein:** In vielen Familien gibt es Krebskranke. Betonen, dass Bestrahlung vielen Menschen hilft.\n\n**Berufe:** Radiologietechnologie, Strahlenschutz, Medizintechnik.\n\n**Fächer verbinden:** Biologie (Zelle, Erbgut), Geografie (Granit, Radon), Geschichte (Marie Curie, Tschernobyl).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Woher bekommen Menschen in Österreich die meiste ionisierende Strahlung?**\n\n| | Meine Vermu­tung |\n| A | aus Atomkraftwerken |\n| B | vom Handy |\n| C | aus dem Boden und aus der Medizin |\n| D | aus dem Mikrowellen­herd |\n\nBegründe deine Wahl in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Woher kommt sie?",
    "text": "**Im Durchschnitt sind es rund 6 mSv (Millisievert) im Jahr.** Schätzt zuerst die Anteile.\n\n| Quelle | mSv im Jahr |\n| Radon, ein Gas aus dem Boden | [[+]] 3 |\n| Medizin (Röntgen, CT) | [[+]] 1,7 |\n| Weltall, Gestein, Essen | [[+]] 1,3 |\n| Atomkraftwerke, Tschernobyl | [[+]] unter 0,1 |\n\n[[Klick]]\n\n> **Ionisierend** heißt: Die Strahlung reißt Elektronen aus Atomen. So kann sie das Erbgut in den Zellen beschädigen.\n> Die **Dosis** misst man in **Millisievert** (mSv).\n\n[[Klick]]\n\nWas tun gegen Radon?\n\n[[Klick]]\n\nIm Keller lüften, Risse im Boden abdichten. Oberösterreich hat Gebiete mit viel Granit und viel Radon."
   },
   {
    "typ": "text",
    "titel": "Wo bekommt man mehr ab?",
    "text": "**Fünf Paare.** Zeigt links oder rechts, bevor jemand tippt.\n\n[[Animation pudosen]]"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-is-quelle-ein",
     "pu4-is-dosis-tab",
     "pu4-is-radon-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Die drei A: Abstand, Aufenthalt, Abschirmung",
    "text": "**Wie schützt sich jemand, der mit Strahlung arbeitet?** Probier alle drei Möglichkeiten.\n\n[[Animation pugeiger]]\n\n[[Klick]]\n\n| | Regel |\n| Abstand | [[+]] doppelt so weit weg: nur ein Viertel |\n| Aufenthalt | [[+]] halb so lang: nur die Hälfte |\n| Abschirmung | [[+]] Blei oder dicker Beton |"
   },
   {
    "typ": "text",
    "titel": "Papier, Aluminium, Blei",
    "text": "**Welche Strahlung wird wo aufgehalten?** Nimm die Platten der Reihe nach weg.\n\n[[Animation abschirmung]]\n\n[[Klick]]\n\nα-Strahlen hält schon ein Blatt Papier auf. Warum sind sie trotzdem gefährlich?\n\n[[Klick]]\n\nWenn man den Stoff einatmet oder verschluckt, treffen sie die Zellen direkt. Darum ist Radon ein Problem."
   },
   {
    "typ": "text",
    "titel": "Nutzen und Risiko",
    "text": "**Strahlung schadet, und Strahlung heilt.** Entscheidet bei jedem Fall: dafür oder dagegen?\n\n| Fall | Nutzen | Risiko |\n| Röntgen nach einem Sturz | [[+]] Man sieht den Bruch. | [[+]] sehr klein |\n| CT bei Schnupfen | [[+]] keiner | [[+]] unnötige Dosis |\n| Strahlen gegen Krebs | [[+]] töten kranke Zellen | [[+]] treffen auch gesunde |\n| Rauch­melder mit Strahler | [[+]] warnt vor Feuer | [[+]] schwer zu ent­sorgen |\n\n[[Klick]]\n\n> Man wägt immer ab: Ist der **Nutzen größer** als das **Risiko**?\n> Und dann gilt: so wenig **wie möglich**, so viel **wie nötig**."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-is-schutz-ein",
     "pu4-is-abstand-tab",
     "pu4-is-risiko-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | ioni­sierend | α, β, γ und Röntgen |\n> | 6 mSv | im Jahr, Durchschnitt in Österreich |\n> | größte Quelle | Radon: lüften! |\n> | Schutz | Abstand, Aufenthalt, Abschirmung |\n> | Medizin | Nutzen größer als Risiko |\n\n**Rückblick:** C war richtig. Warum zählen Handy und Mikrowellenherd hier nicht?\n\n[[Klick]]\n\nIhre Portionen sind zu schwach, um Elektronen aus Atomen zu reißen."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-is-st-mc",
     "pu4-is-st-schutz-mc",
     "pu4-is-st-zelle-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-schutz-l",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Ionisierende Strahlung: Nutzen und Schutz",
  "beschr": "Woher die Strahlung kommt, was mehr Dosis bringt und wie man sich schützt: Abstand, Aufenthalt, Abschirmung. Etwa 140 Minuten.",
  "thema": "Strahlung und Radioaktivität",
  "leicht": "v-pu4-schutz",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Krebs kann in der Familie ein Thema sein. Das Beispiel „Strahlen gegen Krebs“ ruhig und sachlich halten, niemand muss etwas erzählen.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 Stunden. Kernweg: Schritte 1 bis 3, 5, 7 und 9.\n\n| Ablauf | Minuten |\n| Abstimmen | 5 |\n| Quellen | 15 |\n| Dosis-Spiel | 15 |\n| Drei A | 20 |\n| Papier, Alu, Blei | 15 |\n| Nutzen und Risiko | 25 |\n| Üben | 45 |\n\n**Kein Versuch mit Strahlern nötig.** Wer einen Geigerzähler hat: Die natürliche Strahlung im Klassenzimmer messen (Nulleffekt), dann an einer Granitplatte. Schulstrahler nur nach den geltenden Vorschriften verwenden.\n\n**Zahlen:** Durchschnitt in Österreich rund 6 mSv im Jahr, davon 4,3 natürlich (Radon rund 3) und 1,7 Medizin (Strahlenschutzbericht des Bundes). Grenzwert für die Bevölkerung durch künstliche Quellen (ohne Medizin): 1 mSv im Jahr, für beruflich Exponierte 20 mSv. Strahlenkrankheit erst ab rund 1000 mSv in kurzer Zeit.\n\n**Radonkarte:** Auf geoland.at und radon.gv.at kann man die eigene Gemeinde nachschauen.\n\n**Das glauben viele:** „Nach dem Röntgen strahlt man selbst.“ „Künstliche Strahlung ist gefährlicher als natürliche.“ Dem Körper ist die Herkunft egal, es zählen Art und Dosis.\n\n**Behutsam sein:** In vielen Familien gibt es Krebskranke. Betonen, dass Bestrahlung vielen Menschen hilft.\n\n**Berufe:** Radiologietechnologie, Strahlenschutz, Medizintechnik.\n\n**Fächer verbinden:** Biologie (Zelle, Erbgut), Geografie (Granit, Radon), Geschichte (Marie Curie, Tschernobyl).",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Woher bekommen Menschen in Österreich die meiste ionisierende Strahlung?**\n\n| | Ich glaube |\n| A | aus Atomkraftwerken |\n| B | vom Handy |\n| C | aus dem Boden und aus der Medizin |\n| D | aus dem Mikrowellen­herd |\n\nSo kannst du beginnen: „Ich glaube …, weil …“\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| ionisie­rend | so stark, dass sie Zellen schaden kann |\n| die Dosis | wie viel man abbekommt |\n| Radon | ein Gas aus dem Boden |\n| der Aufenthalt | wie lange man dort ist |\n| die Abschirmung | eine Wand, die Strahlung aufhält |"
   },
   {
    "typ": "text",
    "titel": "Woher kommt sie?",
    "text": "**In einem Jahr bekommt jeder Mensch etwas ab, im Durchschnitt rund 6 mSv.** Woher kommt das meiste?\n\n| Woher? | mSv im Jahr |\n| Radon aus dem Boden | [[+]] 3 |\n| Medizin (Röntgen, CT) | [[+]] 1,7 |\n| Weltall, Gestein, Essen | [[+]] 1,3 |\n| Atomkraftwerke | [[+]] unter 0,1 |\n\n[[Klick]]\n\n> **Ionisierende** Strahlung reißt Elektronen aus Atomen. Das kann Zellen beschädigen.\n> Die **Dosis** misst man in **Millisievert** (mSv).\n\n[[Klick]]\n\n**Gegen Radon hilft:** den Keller lüften."
   },
   {
    "typ": "text",
    "titel": "Wo bekommt man mehr ab?",
    "text": "**Wo bekommt man mehr ab?** Zeigt links oder rechts.\n\n[[Animation pudosen]]"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-is-quelle-ein-l",
     "pu4-is-dosis-tab-l",
     "pu4-is-radon-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Die drei A: Abstand, Aufenthalt, Abschirmung",
    "text": "**Abstand, Aufenthalt, Abschirmung: So schützt man sich.** Probier alle drei aus. Wird es leiser?\n\n[[Animation pugeiger]]\n\n[[Klick]]\n\n| | Das hilft |\n| Abstand | [[+]] weit weg bleiben |\n| Aufenthalt | [[+]] nur kurz bleiben |\n| Abschirmung | [[+]] Blei oder dicker Beton |\n\n[[Klick]]\n\n> Doppelt so weit weg: nur mehr ein Viertel.\n> Halb so lang: nur mehr die Hälfte."
   },
   {
    "typ": "text",
    "titel": "Papier, Aluminium, Blei",
    "text": "**Papier, Aluminium, Blei: Was hält welche Strahlung auf?**\n\n[[Animation abschirmung]]\n\n[[Klick]]\n\n| Strahlung | Das genügt |\n| α | [[+]] Papier |\n| β | [[+]] Aluminium |\n| γ | [[+]] dickes Blei (schwächt sie) |\n\n[[Klick]]\n\nAchtung: Atmet man einen α-Strahler ein, trifft er die Zellen direkt. Darum ist Radon ein Problem."
   },
   {
    "typ": "text",
    "titel": "Nutzen und Risiko",
    "text": "**Strahlung kann schaden. Strahlung kann auch helfen.** Dafür oder dagegen? Daumen hoch oder runter.\n\n| Fall | Warum? |\n| Röntgen nach einem Sturz | [[+]] gut: Man sieht den Bruch. |\n| CT bei Schnupfen | [[+]] nicht gut: Es nützt nichts. |\n| Strahlen gegen Krebs | [[+]] gut: Sie töten kranke Zellen. |\n\n[[Klick]]\n\n> Ist der **Nutzen größer** als das **Risiko**?\n> So wenig **wie möglich**, so viel **wie nötig**."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-is-schutz-ein-l",
     "pu4-is-abstand-tab-l",
     "pu4-is-risiko-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | ionisie­rend | α, β, γ und Röntgen |\n> | 6 mSv | im Jahr, Durchschnitt in Österreich |\n> | größte Quelle | Radon: lüften! |\n> | Schutz | Abstand, Aufenthalt, Abschirmung |\n> | Medizin | Nutzen größer als Risiko |\n\n**Rückblick:** C war richtig. Sag die drei A auf, ohne hinzuschauen."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-is-st-mc-l",
     "pu4-is-st-schutz-mc-l",
     "pu4-is-st-zelle-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-forschung",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Woran Physik heute forscht",
  "beschr": "Vom Weltall zum Quark, Teilchen gegen Krebs, drei Nachrichten aus Österreich und: Forschung oder Unsinn? Etwa 155 Minuten.",
  "thema": "Physik heute",
  "lehr": "**Zeit:** 3 Stunden, der Vortrag kommt später dazu. Kernweg: Schritte 1, 2, 4, 6 und 7.\n\n| Ablauf | Minuten |\n| Aufstehen | 5 |\n| Vom Weltall zum Quark | 15 |\n| CERN | 10 |\n| Ionen gegen Krebs | 15 |\n| Drei Nachrichten | 25 |\n| Forschung oder Unsinn? | 15 |\n| Eigene Nachricht | 45 |\n| Üben | 25 |\n\n**Zum Nachlesen (gelesen am 1. Jänner 2027):** Atomkernuhr: tuwien.at, 8. Oktober 2026, Fachzeitschrift Nature (TU Wien und PTB Braunschweig, eine zweite Gruppe in China). Quantencomputer: news.at, 30. November 2026 (Universität Innsbruck, Firma AQT, 20 Qubits). MedAustron: news.at, 9. Oktober 2026, 3700 Behandelte seit 2016. CERN: home.cern, letzte Zusammenstöße am 27. Juni 2026, Neustart etwa Mitte 2030.\n\n**Bitte jährlich prüfen:** Dieser Lernpfad veraltet am schnellsten. Ersetzen Sie die drei Nachrichten durch neue, der Aufbau bleibt.\n\n**Das glauben viele:** „Forschung weiß immer alles sicher.“ „Wenn Forschende ihre Meinung ändern, haben sie versagt.“ Gerade das Nachprüfen und Verbessern macht Forschung stark.\n\n**Ausflüge:** Ars Electronica Center Linz, Technisches Museum Wien, Lange Nacht der Forschung, CERN (Führungen für Schulklassen).\n\n**Berufe:** Physiklaborantin und Physiklaborant (Lehre), Medizintechnik, Radiologietechnologie, Studium Physik.\n\n**Fächer verbinden:** Deutsch (Nachricht zusammenfassen), Digitale Grundbildung, Englisch.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Welche dieser Maschinen gibt es wirklich in Österreich?**\n\n| | |\n| A | einen Computer, der mit einzelnen Atomen rechnet |\n| B | eine Uhr, die mit Atomkernen tickt |\n| C | eine Anlage, die Krebs mit schnellen Teilchen bestrahlt |\n| D | einen Motor, der ohne Energie ewig läuft |\n\nSteht bei jedem Punkt auf, den ihr für wahr haltet."
   },
   {
    "typ": "text",
    "titel": "Vom Weltall zum Quark",
    "text": "**Physik forscht am Größten und am Kleinsten.** Schätzt vor jedem Schritt: Was kommt als Nächstes?\n\n[[Animation pugroesse]]\n\n[[Klick]]\n\nWelche dieser Welten würde dich interessieren? Schreib eine eigene Frage dazu auf."
   },
   {
    "typ": "text",
    "titel": "Teilchen prallen zusammen",
    "text": "**Was kommt heraus, wenn winzige Teilchen fast mit Lichtgeschwindigkeit zusammenstoßen?**\n\n[[Animation puring]]\n\n[[Klick]]\n\n> Ein **Teilchenbeschleuniger** macht Teilchen sehr schnell.\n> Beim Zusammenstoß wird aus **Energie** neue **Materie**.\n\n[[Klick]]\n\nDer große Ring am CERN steht seit Sommer 2026 still und wird umgebaut. Um **2030** soll er mit viel mehr Zusammenstößen wieder anlaufen. Wie alt bist du dann?"
   },
   {
    "typ": "text",
    "titel": "Forschung, die heilt",
    "text": "**In Wiener Neustadt steht auch ein Beschleuniger, aber für Kranke.** Wo geben die Strahlen ihre Energie ab? Vergleiche.\n\n[[Animation puprot]]\n\n[[Klick]]\n\n| | Röntgen | Ionen |\n| vor dem Tumor | [[+]] viel | [[+]] wenig |\n| im Tumor | [[+]] mittel | [[+]] am meisten |\n| hinter dem Tumor | [[+]] noch etwas | [[+]] fast nichts |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-fo-zuord",
     "pu4-fo-gross-tab",
     "pu4-fo-ionen-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Drei Nachrichten aus Österreich",
    "text": "**Jede Gruppe nimmt eine Nachricht und erklärt sie den anderen in drei Sätzen.**\n\n| Wo? | Was? | Wozu? |\n| Wien, Oktober 2026 | Eine Uhr tickt mit Atom­kernen: in 30 Millionen Jahren eine Sekunde falsch. | [[+]] genauer messen, neue Physik finden |\n| Inns­bruck, Nov. 2026 | Ein Quanten­computer mit 20 Qubits hilft allen Uni­versitäten. | [[+]] neue Stoffe be­rechnen |\n| Wiener Neu­stadt | 3700 Menschen wurden schon mit schnellen Teil­chen bestrahlt. | [[+]] Krebs heilen, Gesundes schonen |"
   },
   {
    "typ": "text",
    "titel": "Forschung oder Unsinn?",
    "text": "**Drei Fragen helfen dir bei jeder Meldung.**\n\n| | |\n| 1 | Wer sagt es? |\n| 2 | Hat es jemand nachgeprüft? |\n| 3 | Will mir jemand etwas verkaufen? |\n\n[[Animation pumeldung]]"
   },
   {
    "typ": "text",
    "titel": "Forschen: Eine echte Nachricht",
    "text": "**Sucht eine Nachricht aus der Physik, die nicht älter als ein Jahr ist.** Macht daraus ein Plakat oder zwei Minuten Vortrag.\n\n| Frage | Unsere Antwort |\n| Was wurde herausgefunden? | |\n| Wer hat geforscht, und wo steht es? | |\n| Wozu ist es gut? | |\n| Was weiß man noch nicht? | |\n| Wie sicher sind wir (1 bis 5)? | |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-fo-quelle-ein",
     "pu4-fo-luecke",
     "pu4-fo-kosten-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Forschung | fragt, misst, und andere prüfen nach |\n> | CERN | neue Teilchen aus Energie |\n> | Ionen | treffen den Tumor, schonen den Rest |\n> | Quanten­computer | rechnet mit Atomen |\n> | gute Quelle | Name, Messung, zweite Gruppe |\n\n**Rückblick:** A, B und C gibt es. D kann es nicht geben. Warum nicht?\n\n[[Klick]]\n\nEnergie entsteht nicht aus nichts. Jede Reibung bremst den Motor."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-fo-st-mc",
     "pu4-fo-st-wissen-mc",
     "pu4-fo-st-motor-mc"
    ]
   }
  ]
 },
 {
  "id": "v-pu4-forschung-l",
  "sek": 1,
  "m": 4,
  "v": 1,
  "titel": "Woran Physik heute forscht",
  "beschr": "Vom Weltall zum Quark, Teilchen gegen Krebs, drei Nachrichten aus Österreich und: Forschung oder Unsinn? Etwa 155 Minuten.",
  "thema": "Physik heute",
  "leicht": "v-pu4-forschung",
  "lehr": "**Zu dieser Fassung:** gleiche Schritte, gleiche Nummern und gleicher Merksatz wie im normalen Lernpfad. Die ganze Klasse kann darum gemeinsam schauen, forschen und reden; nur Texte und Aufgaben sind leichter (kürzer, mit Wörtern für heute, Satzanfängen und Tipps). Schüler:innen sehen nicht, dass es zwei Fassungen gibt. Wechseln geht jederzeit.\n\n**Darauf achten:** Beim Plakat genügen drei Antworten. Gute Seiten zum Suchen: science.ORF.at und die Seiten der Universitäten.\n\n**Aus dem normalen Lernpfad:**\n\n**Zeit:** 3 Stunden, der Vortrag kommt später dazu. Kernweg: Schritte 1, 2, 4, 6 und 7.\n\n| Ablauf | Minuten |\n| Aufstehen | 5 |\n| Vom Weltall zum Quark | 15 |\n| CERN | 10 |\n| Ionen gegen Krebs | 15 |\n| Drei Nachrichten | 25 |\n| Forschung oder Unsinn? | 15 |\n| Eigene Nachricht | 45 |\n| Üben | 25 |\n\n**Zum Nachlesen (gelesen am 1. Jänner 2027):** Atomkernuhr: tuwien.at, 8. Oktober 2026, Fachzeitschrift Nature (TU Wien und PTB Braunschweig, eine zweite Gruppe in China). Quantencomputer: news.at, 30. November 2026 (Universität Innsbruck, Firma AQT, 20 Qubits). MedAustron: news.at, 9. Oktober 2026, 3700 Behandelte seit 2016. CERN: home.cern, letzte Zusammenstöße am 27. Juni 2026, Neustart etwa Mitte 2030.\n\n**Bitte jährlich prüfen:** Dieser Lernpfad veraltet am schnellsten. Ersetzen Sie die drei Nachrichten durch neue, der Aufbau bleibt.\n\n**Das glauben viele:** „Forschung weiß immer alles sicher.“ „Wenn Forschende ihre Meinung ändern, haben sie versagt.“ Gerade das Nachprüfen und Verbessern macht Forschung stark.\n\n**Ausflüge:** Ars Electronica Center Linz, Technisches Museum Wien, Lange Nacht der Forschung, CERN (Führungen für Schulklassen).\n\n**Berufe:** Physiklaborantin und Physiklaborant (Lehre), Medizintechnik, Radiologietechnologie, Studium Physik.\n\n**Fächer verbinden:** Deutsch (Nachricht zusammenfassen), Digitale Grundbildung, Englisch.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was glaubst du?",
    "text": "**Was davon gibt es wirklich in Österreich?** Steht bei jedem auf, das ihr glaubt.\n\n| | |\n| A | einen Computer, der mit einzelnen Atomen rechnet |\n| B | eine Uhr, die mit Atomkernen tickt |\n| C | eine Anlage, die Krebs mit schnellen Teilchen bestrahlt |\n| D | einen Motor, der ohne Energie ewig läuft |\n\n**Wörter für heute**\n\n| Wort | Das heißt |\n| forschen | etwas herausfinden, das noch niemand weiß |\n| der Beschleu­niger | eine Maschine, die Teilchen sehr schnell macht |\n| der Tumor | kranke Zellen, die wachsen |\n| die Quelle | Woher hast du das? |"
   },
   {
    "typ": "text",
    "titel": "Vom Weltall zum Quark",
    "text": "**Physik erforscht das Größte und das Kleinste.** Rate vor jedem Schritt: Was kommt jetzt?\n\n[[Animation pugroesse]]\n\n[[Klick]]\n\nWas möchtest du wissen? Schreib eine Frage auf: „Ich möchte wissen, warum …“"
   },
   {
    "typ": "text",
    "titel": "Teilchen prallen zusammen",
    "text": "**Winzige Teilchen stoßen zusammen, fast so schnell wie Licht.** Was kommt heraus?\n\n[[Animation puring]]\n\n[[Klick]]\n\n> Ein **Teilchenbeschleuniger** macht Teilchen sehr schnell.\n> Beim Zusammenstoß wird aus **Energie** neue **Materie**.\n\n[[Klick]]\n\nDer große Ring am CERN wird gerade umgebaut. Um **2030** soll er wieder laufen. Wie alt bist du dann?"
   },
   {
    "typ": "text",
    "titel": "Forschung, die heilt",
    "text": "**In Wiener Neustadt hilft ein Beschleuniger kranken Menschen.** Wo geben die Strahlen ihre Energie ab?\n\n[[Animation puprot]]\n\n[[Klick]]\n\n| | Röntgen | schnelle Teilchen |\n| vor dem Tumor | [[+]] viel | [[+]] wenig |\n| im Tumor | [[+]] mittel | [[+]] am meisten |\n| hinter dem Tumor | [[+]] noch etwas | [[+]] fast nichts |\n\n[[Klick]]\n\nErgänzt: „Die schnellen Teilchen sind besser für das gesunde Gewebe, weil …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "pu4-fo-zuord-l",
     "pu4-fo-gross-tab-l",
     "pu4-fo-ionen-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Drei Nachrichten aus Österreich",
    "text": "**Drei Nachrichten aus Österreich.** Jede Gruppe erklärt eine in zwei Sätzen.\n\n| Wo? | Was? |\n| Wien | Eine Uhr tickt mit Atomkernen. Sie geht in 30 Millionen Jahren eine Sekunde falsch. |\n| Innsbruck | Ein Computer rechnet mit einzelnen Atomen. |\n| Wiener Neustadt | 3700 Menschen wurden schon mit schnellen Teilchen bestrahlt. |\n\n[[Klick]]\n\nSag: „In … gibt es … Das ist gut für …“"
   },
   {
    "typ": "text",
    "titel": "Forschung oder Unsinn?",
    "text": "**Stimmt das, was im Internet steht?** Stell immer drei Fragen:\n\n| | |\n| 1 | Wer sagt es? |\n| 2 | Hat es jemand nachgeprüft? |\n| 3 | Will mir jemand etwas verkaufen? |\n\n[[Animation pumeldung]]"
   },
   {
    "typ": "text",
    "titel": "Forschen: Eine echte Nachricht",
    "text": "**Sucht eine Nachricht aus der Physik.** Macht ein Plakat.\n\n| Frage | Unsere Antwort |\n| Was ist neu? | |\n| Wer hat es herausgefunden? | |\n| Wozu ist es gut? | |\n\n[[Klick]]\n\n**Zum Vorstellen:** „Unsere Nachricht kommt aus … Neu ist, dass …“"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "pu4-fo-quelle-ein-l",
     "pu4-fo-luecke-l",
     "pu4-fo-kosten-mc-l"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Forschung | fragt, misst, und andere prüfen nach |\n> | CERN | neue Teilchen aus Energie |\n> | schnelle Teilchen | treffen den Tumor, schonen den Rest |\n> | Quanten­computer | rechnet mit Atomen |\n> | gute Quelle | Name, Messung, zweite Gruppe |\n\n**Rückblick:** A, B und C gibt es. D kann es nicht geben, denn Energie entsteht nicht aus nichts."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "pu4-fo-st-mc-l",
     "pu4-fo-st-wissen-mc-l",
     "pu4-fo-st-motor-mc-l"
    ]
   }
  ]
 },
 {
  "id": "v-po-energie",
  "m": 5,
  "v": 1,
  "titel": "Energie im Alltag und in der Physik",
  "beschr": "Energieformen, Kalorien und Kilowattstunden, Erhaltung und Entwertung, und woher Österreichs Energie kommt. Etwa 55 Minuten.",
  "thema": "Energie",
  "schritte": [
   {
    "typ": "text",
    "titel": "Kann man Energie sparen?",
    "text": "**In der Physik heißt es: Energie bleibt immer erhalten. Warum sagen dann alle, wir sollen Energie sparen?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | Die Physik meint etwas anderes als der Alltag. |\n| B | Energie wird doch verbraucht, nur sehr langsam. |\n| C | Die Energie ist noch da, aber man kann weniger damit anfangen. |\n| D | Der Satz gilt nur im Weltall. |\n\nBegründe deine Wahl in einem Satz. Am Ende kommen wir darauf zurück."
   },
   {
    "typ": "text",
    "titel": "Wo steckt Energie?",
    "text": "**Was haben ein Müsliriegel, ein gespannter Bogen und ein Stausee gemeinsam?**\n\n[[Klick]]\n\nIn allen dreien ist Energie **gespeichert**. Man kann damit etwas bewegen, erwärmen oder zum Leuchten bringen.\n\n[[Klick]]\n\n| Energie­form | Beispiel |\n| Bewegungs­energie | [[+]] fahrender Zug |\n| Lage­energie | [[+]] Wasser im Stausee |\n| Spann­energie | [[+]] gespannter Bogen |\n| chemische Energie | [[+]] Müsliriegel, Benzin, Akku |\n| elektrische Energie | [[+]] kommt aus der Steckdose |\n| innere Energie (Energie der Teilchen) | [[+]] heißer Tee |\n| Strahlungsenergie | [[+]] Sonnenlicht |\n| Kernenergie | [[+]] Uran, Sonne |\n\n[[Klick]]\n\nDie Einheit ist das **Joule**. Kurz schreibt man **[E] = 1 J**, die eckigen Klammern heißen „Einheit von“. 1 J braucht man ungefähr, um eine Tafel Schokolade 1 m hoch zu heben."
   },
   {
    "typ": "text",
    "titel": "Kalorien und Kilowattstunden",
    "text": "**Auf dem Müsliriegel stehen Kalorien, auf der Stromrechnung Kilowattstunden. Kann man beides vergleichen?** Was schafft ein Riegel, wenn man ihn verheizt oder in Strom verwandelt?\n\n[[Animation pokal]]\n\n[[Klick]]\n\n| Einheit | So kann man sie sich vorstellen |\n| 1 kcal (Kilokalorie) | [[+]] erwärmt 1 Liter Wasser um 1 °C |\n| 1 kWh (Kilowattstunde) | [[+]] erwärmt 10 Liter Wasser von 10 °C bis fast zum Kochen |\n| 1 J (Joule) | [[+]] sehr klein: 1 kcal sind rund 4200 J |\n\n[[Klick]]\n\nDu brauchst am Tag ungefähr 2400 kcal. Wie viele Kilowattstunden sind das? Eine kWh hat rund 860 kcal.\n\n~ E = [[2400 | 860]] kWh [[+]] ≈ 2,8 kWh\n\nAls Strom würde das nicht einmal 1 € kosten.\n\n[[Klick]]\n\n> **Joule, Kilokalorie und Kilowattstunde messen dasselbe:** Energie. So wie man einen Weg in Metern, Kilometern oder Meilen angeben kann."
   },
   {
    "typ": "text",
    "titel": "Ein Ball verliert nichts",
    "text": "**Ein Ball springt immer niedriger. Wohin geht seine Energie?** Beobachte die Balken.\n\n[[Animation poball]]\n\n[[Klick]]\n\n| | Lage­energie oben | innere Energie | Summe |\n| am Anfang | 10 J | 0 J | 10 J |\n| nach dem 1. Aufprall | [[+]] 7 J | [[+]] 3 J | [[+]] 10 J |\n| nach dem 2. Aufprall | [[+]] 4,9 J | [[+]] 5,1 J | [[+]] 10 J |\n| am Ende | [[+]] 0 J | [[+]] 10 J | [[+]] 10 J |\n\n[[Klick]]\n\n> **Energieerhaltung:** Energie entsteht nicht und verschwindet nicht. Sie wird nur **umgewandelt** oder **weitergegeben**."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-energie-kcal-tab",
     "po-energie-kette-zuord",
     "po-energie-schaukel-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Warum man sie nicht zurückbekommt",
    "text": "**Die 10 J des Balls stecken jetzt als innere Energie in Ball, Boden und Luft. Kann der Ball damit wieder hochspringen?**\n\n[[Klick]]\n\nNein. Beim Ball haben sich alle Teilchen **gemeinsam** bewegt. Jetzt zappeln unzählige Teilchen von Ball, Boden und Luft **durcheinander**.\n\n[[Klick]]\n\n| hochwertig: fast alles ist damit möglich | entwertet: fast nichts mehr |\n| elektrische Energie | [[+]] lauwarme Zimmerluft |\n| Benzin | [[+]] Abgas und warmer Motor |\n| Wasser im Stausee | [[+]] Wasser im Tal |\n\n[[Klick]]\n\n> **Energieentwertung:** Bei jeder Umwandlung wird ein Teil zu innerer Energie und verteilt sich in der Umgebung. Diese Energie ist noch da, aber kaum mehr nutzbar.\n\n„Energie sparen“ heißt also genau genommen: **weniger Energie entwerten**."
   },
   {
    "typ": "text",
    "titel": "Wie viel ist viel?",
    "text": "**Mit 1 kWh kannst du …** Schätz zuerst, dann deck auf.\n\n| | wie lange / wie weit |\n| LED-Lampe (10 W) | [[+]] 100 Stunden leuchten |\n| Handy | [[+]] rund 60-mal laden |\n| warm duschen | [[+]] 3 bis 4 Minuten |\n| E-Auto | [[+]] 5 bis 6 km fahren |\n| Benzinauto | [[+]] rund 1,5 km fahren |\n\n[[Klick]]\n\nDie meisten verschätzen sich beim Licht und beim Wasser: **Erwärmen und Fahren brauchen viel, Licht und Elektronik wenig.**\n\n[[Klick]]\n\n**Woher kommt die Einheit?** 1 kWh ist die Energie, die ein Gerät mit 1000 W in einer Stunde umwandelt.\n\n~ 1 kWh = 1000 W · 3600 s [[+]] = 3 600 000 J\n\n> ~ E = P · t\n> | Zeichen | Bedeutung | Einheit |\n> | E | Energie | [E] = 1 J oder 1 kWh |\n> | P | Leistung | [P] = 1 W oder 1 kW |\n> | t | Zeit | [t] = 1 s oder 1 h |\n> **In Worten:** Doppelte Leistung: doppelte Energie. Doppelte Zeit: auch doppelte Energie."
   },
   {
    "typ": "text",
    "titel": "Wofür braucht Österreich Energie?",
    "text": "**Kommt der größte Teil unserer Energie aus der Steckdose?** Was glaubst du?\n\n[[Klick]]\n\n[[Bild po-endverbrauch]]\n\n| | Anteil 2024 |\n| Erdölprodukte (Benzin, Diesel, Heizöl) | [[+]] 35 % |\n| Strom | [[+]] 22 % |\n| Holz, Umgebungs­wärme und andere Erneuerbare | [[+]] 20 % |\n| Erdgas | [[+]] 15 % |\n| Fernwärme | [[+]] 7 % |\n| Kohle und Abfälle | [[+]] 2 % |\n\n[[Klick]]\n\nNur gut ein Fünftel ist Strom. Wer über die Energiewende redet, muss also auch über **Autos** und **Heizungen** reden.\n\nQuelle: Statistik Austria, energetischer Endverbrauch 2024, gerundet."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-energie-geraete-tab",
     "po-energie-wert-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Stellung nehmen",
    "text": "**Drei Sätze aus dem Alltag. Was ist physikalisch falsch, und was ist trotzdem gemeint?**\n\n| Aussage | Physikalisch genauer |\n| „Das Handy hat keine Energie mehr.“ | [[+]] Die chemische Energie des Akkus wurde umgewandelt, am Ende in innere Energie der Umgebung. |\n| „Die Heizung verbraucht 12 000 kWh.“ | [[+]] Sie wandelt 12 000 kWh um. Die Wärme geht durch Wände und Fenster ins Freie. |\n| „Windräder erzeugen Energie.“ | [[+]] Sie wandeln Bewegungs­energie der Luft in elektrische Energie um. |\n\n[[Klick]]\n\n**Deine Meinung:** Soll man im Alltag „Energie verbrauchen“ sagen dürfen? Nenn ein Argument dafür und eines dagegen."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Energie | nötig, um etwas zu bewegen, zu erwärmen, zu beleuchten |\n> | Erhaltung | Die Summe bleibt immer gleich. |\n> | Entwertung | Am Ende ist alles innere Energie der Umgebung, kaum mehr nutzbar. |\n> | Einheiten | 1 kWh = 3,6 Millionen J, rund 860 kcal |\n> | sparen | weniger Energie entwerten |\n\n**Rückblick:** Welche Antwort vom Anfang passt am besten?\n\n[[Klick]]\n\nC. Auch A hat einen wahren Kern: Im Alltag meint „verbrauchen“, was die Physik „entwerten“ nennt."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-energie-st-mc",
     "po-energie-st-luecke"
    ]
   }
  ]
 },
 {
  "id": "v-po-kraftarbeit",
  "m": 5,
  "v": 1,
  "titel": "Kraft und Arbeit",
  "beschr": "Der klassische Weg zur Energie: Kraft mal Weg, die Rampe, m · g · h, und wie viel vom Akku der Pöstlingberg kostet. Etwa 50 Minuten.",
  "thema": "Energie",
  "schritte": [
   {
    "typ": "text",
    "titel": "Schwer gearbeitet?",
    "text": "**Mia drückt eine Minute lang mit aller Kraft gegen eine Hauswand. Tom schiebt ein Regal 2 m weit. Wer hat gearbeitet?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | beide, denn beide kommen ins Schwitzen |\n| B | im Sinn der Physik nur Tom |\n| C | im Sinn der Physik nur Mia, weil sie fester drückt |\n\nBegründe in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Zur Erinnerung: Was ist eine Kraft?",
    "text": "**Woran erkennst du, dass eine Kraft wirkt?** Man sieht nie die Kraft selbst, nur ihre Wirkung.\n\n[[Klick]]\n\n| Eine Kraft kann … | Beispiel |\n| einen Körper schneller oder langsamer machen | [[+]] Ball werfen, Ball fangen |\n| seine Richtung ändern | [[+]] Ball mit dem Kopf ablenken |\n| ihn verformen | [[+]] Schwamm drücken |\n\n[[Klick]]\n\nDie Einheit ist das **Newton** (N). Eine Tafel Schokolade (100 g) zieht mit rund 1 N nach unten.\n\n| Masse | Gewichts­kraft |\n| 100 g | 1 N |\n| 1 kg | [[+]] rund 10 N |\n| 30 kg | [[+]] rund 300 N |\n\n[[Klick]]\n\n> ~ F_G = m · g\n> | Zeichen | Bedeutung | Einheit |\n> | F_G | Gewichts­kraft | [F_G] = 1 N |\n> | m | Masse | [m] = 1 kg |\n> | g | Ortsfaktor, g ≈ 10 N/kg | [g] = 1 N/kg |\n> **In Worten:** Doppelte Masse, doppelte Gewichtskraft. Am Mond ist g kleiner, dort ist alles leichter."
   },
   {
    "typ": "text",
    "titel": "Über die Rampe",
    "text": "**Ein Klavierhocker mit 30 kg muss 1 m hoch auf die Bühne. Heben oder über eine Rampe ziehen: Was kostet mehr Energie?** Verlängere die Rampe. Die Reibung lassen wir weg.\n\n[[Animation porampe]]\n\n[[Klick]]\n\n| | Kraft | Weg | Kraft · Weg |\n| senkrecht heben | 300 N | 1 m | [[+]] 300 J |\n| Rampe 2 m | [[+]] 150 N | 2 m | [[+]] 300 J |\n| Rampe 3 m | [[+]] 100 N | 3 m | [[+]] 300 J |\n\n[[Klick]]\n\nWas fällt dir auf?\n\n[[Klick]]\n\nDoppelter Weg, halbe Kraft. Dreifacher Weg, ein Drittel der Kraft. Das Produkt bleibt gleich.\n\n[[Klick]]\n\n> ~ W = F · s\n> | Zeichen | Bedeutung | Einheit |\n> | W | Arbeit: 1 J = 1 N · m | [W] = 1 J |\n> | F | Kraft in Richtung des Weges | [F] = 1 N |\n> | s | Weg | [s] = 1 m |\n> **In Worten:** Doppelte Kraft: doppelte Arbeit. Doppelter Weg: auch doppelte Arbeit.\n\n**Arbeit** heißt: Energie wird mit einer Kraft übertragen. Ohne Weg keine Arbeit."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-kraftarbeit-arbeit-tab",
     "po-kraftarbeit-serpentine-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Gespeicherte Arbeit",
    "text": "**Der Hocker steht jetzt oben. Wo sind die 300 J geblieben?**\n\n[[Klick]]\n\nSie stecken als **Lageenergie** im Hocker. Fällt er herunter, kommen sie wieder heraus.\n\n[[Klick]]\n\n~ m = 30 kg\n~ h = 1 m\n~ E = m · g · h [[+]] ≈ 30 · 10 · 1 J [[+]] = 300 J\n\n[[Klick]]\n\n> ~ E = m · g · h\n> | Zeichen | Bedeutung | Einheit |\n> | E | Lage­energie | [E] = 1 J |\n> | m · g | Gewichts­kraft | [F_G] = 1 N |\n> | h | Höhe | [h] = 1 m |\n> **In Worten:** Doppelte Masse: doppelte Lageenergie. Doppelte Höhe: auch doppelte Lageenergie.\n\n**Energie ist gespeicherte Arbeit**, so sagt man beim klassischen Weg. Und mit Energie kann man wieder Arbeit verrichten."
   },
   {
    "typ": "text",
    "titel": "Mit dem E-Bike auf den Pöstlingberg",
    "text": "**Lea fährt mit dem E-Bike vom Linzer Hauptplatz auf den Pöstlingberg, rund 270 m hinauf. Wie viel vom vollen Akku (500 Wh) kostet das, wenn nur der Motor arbeitet?** Schätz zuerst!\n\n[[Klick]]\n\n~ m = 80 kg (Lea und Rad)\n~ h = 270 m\n~ E = m · g · h [[+]] ≈ 80 · 10 · 270 J [[+]] = 216 000 J\n\n[[Klick]]\n\n1 Wh sind 3600 J.\n\n~ E = [[216 000 | 3600]] Wh [[+]] = 60 Wh\n\n[[Klick]]\n\nMotor und Akku werden dabei warm. Nur rund drei Viertel der Energie aus dem Akku heben Lea und das Rad.\n\n~ E = [[60 Wh | 0,75]] [[+]] = 80 Wh\n\n[[Klick]]\n\nDas ist rund **ein Sechstel** des Akkus.\n\n[[Klick]]\n\nDazu kommt noch ein wenig für das Rollen und die Luft.\n\n[[Klick]]\n\nWas kostet der Strom dafür? 80 Wh sind 0,08 kWh.\n\n[[Klick]]\n\nBei 30 Cent je Kilowattstunde sind das nicht einmal 3 Cent."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-kraftarbeit-hoch-tab",
     "po-kraftarbeit-halten-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Zwei Wege zur Energie",
    "text": "**Energie kann man auf zwei Arten einführen.** Was passt besser zu welchem Beispiel?\n\n| über Kalorien und Kilowattstunden | über Kraft und Arbeit |\n| [[+]] Wie viel Wasser kann man damit erwärmen? | [[+]] Welche Kraft wirkt auf welchem Weg? |\n| [[+]] gut für Heizung, Strom, Nahrung | [[+]] gut für Heben, Schieben, Klettern |\n| [[+]] misst man mit Thermometer oder Stromzähler | [[+]] misst man mit Kraft­messer und Maßband |\n\n[[Klick]]\n\nDass beides dieselbe Größe ist, zeigte James Joule um 1845: Er ließ ein Gewicht sinken, das im Wasser ein Rührrad drehte.\n\n[[Klick]]\n\nDas Wasser wurde wärmer, und zwar immer gleich viel für gleich viel Arbeit.\n\n[[Klick]]\n\n**Deine Meinung:** Welcher Weg hilft dir mehr, dir Energie vorzustellen? Begründe mit einem eigenen Beispiel."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Kraft | ändert Bewegung oder Form, Einheit N |\n> | Gewichts­kraft | F_G = m · g: doppelte Masse, doppelte Kraft; 1 kg rund 10 N |\n> | Arbeit | W = F · s: Kraft mal Weg, ohne Weg keine Arbeit |\n> | Rampe | weniger Kraft, mehr Weg, gleiche Arbeit |\n> | Lage­energie | E = m · g · h: doppelte Höhe, doppelte Energie |\n> | Einheit | [W] = 1 N · m = 1 J |\n\n**Rückblick:** B ist richtig. Warum schwitzt Mia trotzdem?\n\n[[Klick]]\n\nIhre Muskeln wandeln chemische Energie in innere Energie um, ihr wird heiß. Die Wand bekommt davon keine Energie.\n\nMehr dazu, auch mit Bewegungsenergie und Federn: [[Lernpfad: Arbeit und Energie]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-kraftarbeit-st-luecke",
     "po-kraftarbeit-st-tab"
    ]
   }
  ]
 },
 {
  "id": "v-po-kraftwerke",
  "m": 5,
  "v": 1,
  "titel": "Kraftwerke und Stromversorgung",
  "beschr": "Woher Österreichs Strom kommt, warum Erzeugung und Bedarf immer gleich groß sein müssen, Speicher und faire Kriterien zum Bewerten. Etwa 50 Minuten.",
  "thema": "Energie und Nachhaltigkeit",
  "schritte": [
   {
    "typ": "text",
    "titel": "Reicht das Wasser?",
    "text": "**Österreich ist ein Wasserkraftland. Woher kam 2025 der Strom, als die Flüsse wenig Wasser führten?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | Aus noch mehr Wasser­kraft, man öffnet einfach die Schleusen. |\n| B | Mehr aus Sonne und Gas, und aus dem Ausland. |\n| C | Alle mussten Strom sparen. |\n| D | Der Wind hat immer genug geliefert. |\n\n[[Klick]]\n\n[[Bild po-strommix]]\n\n| | 2024 | 2025 |\n| Wasser­kraft | 60 % | [[+]] 51 % |\n| Photo­voltaik | 10 % | [[+]] 13 % |\n| Windkraft | 15 % | [[+]] 12 % |\n\n2025 kamen dazu 13 % aus Erdgas, 6 % aus Biomasse und rund 5 % aus anderen Quellen.\n\n[[Klick]]\n\n**B** passt. Die Anteile hängen vom **Wetter** ab. Das macht die Planung spannend."
   },
   {
    "typ": "text",
    "titel": "Fast überall dreht sich etwas",
    "text": "**Was haben Kohlekraftwerk, Kernkraftwerk, Windrad und Donaukraftwerk gemeinsam?** Probiere alle durch.\n\n[[Animation pukwkette]]\n\n[[Klick]]\n\n| Kraftwerk | treibt die Turbine an | CO₂ beim Betrieb |\n| Laufkraftwerk an der Donau | [[+]] fließendes Wasser | [[+]] keines |\n| Windrad | [[+]] bewegte Luft | [[+]] keines |\n| Kohle, Gas, Biomasse | [[+]] heißer Dampf oder heißes Gas | [[+]] viel (bei Holz wächst es wieder nach) |\n| Kern­kraftwerk | [[+]] Dampf, erhitzt durch Kernspaltung | [[+]] keines |\n| Photo­voltaik | [[+]] nichts, es gibt keine Turbine | [[+]] keines |\n\n[[Klick]]\n\n> Eine **Turbine** dreht einen **Generator**. Der wandelt Bewegungsenergie in elektrische Energie um. Nur die Solarzelle macht es ohne Drehen."
   },
   {
    "typ": "text",
    "titel": "Wie gut ist ein Kraftwerk?",
    "text": "**Ein Gaskraftwerk bekommt 100 J aus dem Gas. Wie viel kommt als Strom heraus?**\n\n[[Klick]]\n\n| Kraftwerk | von 100 J werden zu Strom |\n| altes Kohlekraftwerk | [[+]] rund 40 J |\n| modernes Gas- und Dampfkraftwerk | [[+]] rund 60 J |\n| Wasser­kraftwerk | [[+]] rund 90 J |\n| neues Solarmodul | [[+]] rund 23 J |\n\n[[Klick]]\n\n> **Wirkungsgrad:**\n> ~ η = [[E_nutz | E_zu]]\n> | Zeichen | Bedeutung | Einheit |\n> | η | Wirkungs­grad (Eta) | ohne Einheit, oft in % |\n> | E_nutz | genutzte Energie | [E] = 1 J |\n> | E_zu | zugeführte Energie | [E] = 1 J |\n> **In Worten:** Der Wirkungsgrad sagt, welcher Teil der zugeführten Energie genutzt wird.\n\n[[Klick]]\n\nIst die Solarzelle also schlecht?\n\n[[Klick]]\n\nSonnenlicht kostet nichts und wird nicht weniger. Ein kleiner Wirkungsgrad heißt hier nur: Man braucht mehr Fläche. Beim Gas heißt er: mehr Brennstoff, mehr CO₂."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-kraftwerke-eta-tab",
     "po-kraftwerke-dreh-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Ein Tag im Netz",
    "text": "**Strom muss genau dann erzeugt werden, wenn ihn jemand braucht.** Deine Aufgabe: ein Sommertag ohne Gas. Stell Solarfläche, Wind und Pumpspeicher ein.\n\n[[Animation ponetz]]\n\n[[Klick]]\n\n| | Was passiert? |\n| viel Sonne, kein Speicher | [[+]] Mittags zu viel, abends muss Gas einspringen. |\n| viel Sonne, großer Speicher | [[+]] Der Überschuss vom Mittag reicht in den Abend. |\n| wenig Wind, wenig Sonne | [[+]] Gas läuft fast den ganzen Tag. |\n\n[[Klick]]\n\n> In jedem Augenblick gilt: **Erzeugung = Bedarf**. Was zu viel ist, muss in Speicher, ins Ausland, oder die Anlagen werden gedrosselt."
   },
   {
    "typ": "text",
    "titel": "Strom auf Vorrat",
    "text": "**Wie speichert man Strom für ein ganzes Dorf?**\n\n[[Klick]]\n\n[[Bild po-pumpspeicher]]\n\n**Pumpspeicherkraftwerk:** Bei Überschuss pumpt man Wasser hinauf. Bei Bedarf lässt man es durch die Turbine hinunter.\n\n[[Klick]]\n\n**Zahlenbeispiel:** 100 kWh gehen in die Pumpe.\n\n| | kWh |\n| hinein | 100 |\n| Wasser oben (Lage­energie) | [[+]] 90 |\n| zurück ins Netz | [[+]] 80 |\n\n~ η = [[80 kWh | 100 kWh]] [[+]] = 80 %\n\n[[Klick]]\n\n| Speicher | gut für |\n| Akku | [[+]] Sekunden bis Stunden |\n| Pump­speicher | [[+]] Stunden bis Tage |\n| Speicher­see in den Alpen | [[+]] Monate (Schmelzwasser für den Winter) |\n| Wasser­stoff | [[+]] Monate, aber nur etwa ein Drittel kommt zurück |"
   },
   {
    "typ": "text",
    "titel": "Fünf Fragen an jedes Kraftwerk",
    "text": "**Welches Kraftwerk ist das beste?** So einfach geht es nicht. Man muss Kriterien abwägen.\n\n| | Klima | planbar? | Eingriff |\n| Lauf­wasser | [[+]] gut | [[+]] fast | [[+]] Fluss, Fische |\n| Wind | [[+]] gut | [[+]] nein | [[+]] Aussicht, Vögel |\n| Photo­voltaik | [[+]] gut | [[+]] nein | [[+]] gering am Dach |\n| Erdgas | [[+]] schlecht | [[+]] ja | [[+]] Bohren, Lecks |\n| Kernkraft | [[+]] gut | [[+]] ja | [[+]] Atommüll, Unfälle |\n\n[[Klick]]\n\nDazu kommen **Kosten** und **Abhängigkeit**: Woher kommt der Brennstoff?\n\n[[Klick]]\n\n**CO₂ je kWh, mit Bau und Brennstoff** (Weltklimarat, mittlere Werte): Kohle 820 g, Gas 490 g, Photovoltaik rund 45 g, Wasser 24 g, Kernkraft 12 g, Wind 11 g."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-kraftwerke-netz-tab",
     "po-kraftwerke-krit-ein"
    ]
   },
   {
    "typ": "text",
    "titel": "Stellung nehmen",
    "text": "**Gemeinderatssitzung:** Am Fluss soll ein neues Kraftwerk gebaut werden. Es würde 3000 Haushalte versorgen. Dafür verschwindet ein Stück freie Fließstrecke.\n\n| Rolle | denkt zuerst an |\n| Energieversorger | sicheren, planbaren Strom |\n| Fischereiverein | Fischwanderung, Kiesbänke |\n| Klimabündnis | weniger Gas im Winter |\n| Gemeinde | Kosten, Einnahmen, Badeplatz |\n\n[[Klick]]\n\nSchreib aus einer Rolle drei Sätze: **Behauptung, Begründung mit Zahl oder Fakt, Antwort auf ein Gegenargument.**"
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Kraftwerk | wandelt Energie in elektrische um, meist mit Turbine und Generator |\n> | Wirkungs­grad | nutzbarer Anteil der zugeführten Energie |\n> | Netz | Erzeugung und Bedarf müssen immer gleich groß sein |\n> | Speicher | Akku für Stunden, Pump­speicher für Tage, Speicher­see für Monate |\n> | bewerten | Klima, Planbarkeit, Natur, Kosten, Abhängigkeit |\n\n**Rückblick:** Warum kann man bei Trockenheit nicht „einfach die Schleusen öffnen“?\n\n[[Klick]]\n\nEin Laufkraftwerk hat fast keinen Vorrat. Es nutzt nur, was der Fluss gerade bringt."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-kraftwerke-st-mc",
     "po-kraftwerke-st-zuord"
    ]
   }
  ]
 },
 {
  "id": "v-po-pv",
  "m": 5,
  "v": 1,
  "titel": "Photovoltaik: messen und modellieren",
  "beschr": "Wie ein Solarmodul arbeitet, welcher Winkel am meisten bringt, Messwerte mit Unsicherheit angeben und ein Modell prüfen. Etwa 50 Minuten.",
  "thema": "Energie und Nachhaltigkeit",
  "schritte": [
   {
    "typ": "text",
    "titel": "Wohin mit den Modulen?",
    "text": "**Familie Huber will Solarmodule. Dach nach Süden, Dach nach Osten oder senkrecht am Balkon?** Was glaubst du, was im ganzen Jahr am meisten bringt?\n\n| | Meine Vermu­tung |\n| A | flach aufs Garagendach |\n| B | schräg nach Süden |\n| C | senkrecht nach Süden |\n| D | schräg nach Osten |\n\n[[Klick]]\n\nWir finden es mit einem **Modell** und mit **Messungen** heraus."
   },
   {
    "typ": "text",
    "titel": "Was das Modul macht",
    "text": "**Licht hinein, Strom heraus. Was geschieht dazwischen?**\n\n[[Klick]]\n\n[[Bild po-solarzelle]]\n\n| | In der Solarzelle |\n| 1 | [[+]] Licht trifft auf Silizium und macht Elektronen frei. |\n| 2 | [[+]] An der Grenze zweier verschieden behandelter Schichten werden sie nach einer Seite getrieben. |\n| 3 | [[+]] Verbindet man beide Seiten, fließt Gleich­strom. |\n| 4 | [[+]] Ein Wechselrichter macht daraus 230 V Wechselspannung. |\n\n[[Klick]]\n\nEine Zelle liefert nur etwa **0,6 V**. Darum schaltet man viele hintereinander."
   },
   {
    "typ": "text",
    "titel": "Ein Modell für den Winkel",
    "text": "**Du drehst das Modul von der Sonne weg. Wird die Leistung kleiner? Und wie stark?** Drück bei jedem Winkel mehrmals auf „Messen“.\n\n[[Animation popv]]\n\n[[Klick]]\n\n| Winkel zur Sonne | Leistung (Mittel) |\n| 0° | [[+]] rund 200 W |\n| 30° | [[+]] rund 175 W |\n| 60° | [[+]] rund 100 W |\n| 90° | [[+]] rund 0 W |\n\n[[Klick]]\n\n**Warum?** Schräg fängt das Modul weniger Licht ein. Bei 60° ist sein „Schatten“ nur mehr halb so breit.\n\n[[Klick]]\n\n> **Modell:** Die Leistung ist am größten, wenn das Licht **senkrecht** auf das Modul trifft. Bei 60° ist es nur mehr die Hälfte."
   },
   {
    "typ": "text",
    "titel": "Keine zwei Messungen sind gleich",
    "text": "**Du misst fünfmal bei 30°. Warum kommt nicht fünfmal dasselbe heraus?**\n\n| Messung | 1 | 2 | 3 | 4 | 5 |\n| P in W | 172 | 179 | 175 | 170 | 174 |\n\n[[Klick]]\n\nDunst, kleine Wolken, ungenauer Winkel, Messgerät: Jede Messung streut.\n\n[[Klick]]\n\n~ Mittelwert = [[172 + 179 + 175 + 170 + 174 | 5]] W [[+]] = [[870 | 5]] W [[+]] = 174 W\n\nGrößte Abweichung vom Mittelwert:\n\n[[Klick]]\n\n179 W − 174 W = 5 W\n\n[[Klick]]\n\n> **Messergebnis:** P = (174 ± 5) W\n> Der wahre Wert liegt vermutlich zwischen 169 W und 179 W.\n\n[[Klick]]\n\nDas Modell sagt 173 W. Passt das?\n\n[[Klick]]\n\nJa, 173 W liegt im Bereich. Bei (174 ± 0,5) W würde es nicht passen: Dann wäre das Modell oder die Messung falsch."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-pv-mittel-tab",
     "po-pv-modell-mc",
     "po-pv-genauer-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Vom Modell zum Dach",
    "text": "**Die Sonne wandert. Welches Dach gewinnt über das ganze Jahr?**\n\n[[Klick]]\n\n[[Bild po-pvtag]]\n\n| Ausrichtung | Ertrag im Jahr, verglichen mit dem besten Dach |\n| Süden, 30° geneigt | [[+]] 100 % |\n| flach | [[+]] rund 87 % |\n| Osten oder Westen, 30° geneigt | [[+]] rund 80 % |\n| Süden, senkrecht | [[+]] rund 70 % |\n| Norden, 30° geneigt | [[+]] rund 60 % |\n\n[[Klick]]\n\n**Daumenregel in Österreich:** 1 kW Modulleistung (etwa 5 m²) liefert im Jahr rund **1000 kWh**.\n\n~ E = 8 kW · 1000 h [[+]] = 8000 kWh\n\nDas ist mehr, als eine Familie an Haushaltsstrom braucht. Trotzdem ist sie nicht unabhängig. Warum?\n\n[[Klick]]\n\nIm Juli kommt etwa fünfmal so viel wie im Dezember, und in der Nacht nichts."
   },
   {
    "typ": "text",
    "titel": "Wo das Modell aufhört",
    "text": "**Unser Modell kennt nur den Winkel. Was fehlt?**\n\n| Effekt | Folge |\n| Wolken | [[+]] weniger direktes Licht, aber Streulicht bleibt |\n| Hitze | [[+]] je 10 °C mehr rund 3 bis 4 % weniger Leistung |\n| Schatten vom Kamin | [[+]] ein Modul kann die ganze Reihe bremsen |\n| Schmutz und Schnee | [[+]] weniger Licht |\n\n[[Klick]]\n\n> Ein **Modell** lässt Dinge weg, damit man rechnen kann. Ein gutes Modell sagt Messwerte im Rahmen der Unsicherheit voraus. Passt es nicht mehr, wird es verbessert.\n\n[[Klick]]\n\nDeshalb liefert ein kühler, klarer Apriltag oft mehr als ein heißer Julitag zur selben Uhrzeit."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-pv-ertrag-tab",
     "po-pv-osten-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Selbst messen",
    "text": "**Ihr braucht:** ein kleines Solarmodul, ein Multimeter, eine Lampe oder die Sonne, ein Geodreieck.\n\n| | So geht ihr vor |\n| 1 | Modul an das Multimeter anschließen, Kurzschlussstrom messen (Bereich A oder mA). |\n| 2 | Winkel 0°, 30°, 60°, 90° einstellen, jeweils **fünfmal** messen. |\n| 3 | Mittel­wert und größte Abweichung berechnen. |\n| 4 | Mit dem Modell vergleichen: bei 60° die Hälfte von 0°. |\n\n[[Klick]]\n\nWarum darf die Lampe dabei nicht näher rücken?\n\n[[Klick]]\n\nSonst ändern sich zwei Dinge gleichzeitig: Winkel und Helligkeit. Dann weiß man nicht, woran es liegt."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Solarzelle | Licht macht Elektronen frei, Gleich­strom |\n> | bester Winkel | Licht trifft senkrecht auf |\n> | messen | mehrmals, Mittel­wert ± größte Abweichung |\n> | Modell | vereinfacht, wird an Messungen geprüft |\n> | Daumenregel | 1 kW bringt rund 1000 kWh im Jahr |\n\n**Rückblick:** B gewinnt im ganzen Jahr. Wann wäre C besser?\n\n[[Klick]]\n\nIm Winter: Die Sonne steht tief, und Schnee bleibt nicht liegen."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-pv-st-mc",
     "po-pv-st-mess-mc"
    ]
   }
  ]
 },
 {
  "id": "v-po-mobil",
  "m": 5,
  "v": 1,
  "titel": "Nachhaltige Mobilität",
  "beschr": "Wohin die Energie beim Fahren geht, Benzin und Strom im Vergleich, CO₂ je Person und Kilometer und wie man Argumente prüft. Etwa 50 Minuten.",
  "thema": "Energie und Nachhaltigkeit",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was bewegt uns?",
    "text": "**Ein Auto wiegt 1500 kg, der Mensch darin 75 kg. Welcher Teil der Energie im Benzin bewegt wirklich den Menschen?** Was glaubst du?\n\n| | Meine Schätzung |\n| A | rund 90 % |\n| B | rund 50 % |\n| C | rund 10 % |\n| D | rund 1 % |\n\n[[Klick]]\n\nVon 100 J im Benzin kommen rund 25 J an den Rädern an. Davon entfällt auf den Menschen nur ein Zwanzigstel: **rund 1 J**. Antwort D."
   },
   {
    "typ": "text",
    "titel": "Wogegen man anfährt",
    "text": "**Warum braucht ein Auto überhaupt Energie, wenn es mit gleichem Tempo dahinfährt?** Dreh am Tempo.\n\n[[Animation pofahr]]\n\n[[Klick]]\n\n| Tempo | Rollen | Luft | zusammen je 100 km |\n| 50 km/h | 5 kWh | [[+]] 2 kWh | [[+]] 7 kWh |\n| 100 km/h | 5 kWh | [[+]] 8 kWh | [[+]] 13 kWh |\n| 130 km/h | 5 kWh | [[+]] 14 kWh | [[+]] 19 kWh |\n\n[[Klick]]\n\n> **Luftwiderstand:** doppeltes Tempo, **vierfache** Kraft. Ab etwa 80 km/h bremst die Luft mehr als die Reifen.\n\nWas hilft also?\n\n[[Klick]]\n\nLangsamer fahren, windschnittig bauen, kleinere Stirnfläche. Die Masse zählt vor allem beim Anfahren und bergauf."
   },
   {
    "typ": "text",
    "titel": "Zwei Motoren im Vergleich",
    "text": "**Gleich viel Energie an den Rädern. Wie viel muss man tanken oder laden?**\n\n[[Klick]]\n\n[[Bild po-motoren]]\n\n| | Benzinmotor | Elektro­motor |\n| von 100 J an die Räder | [[+]] rund 25 J | [[+]] rund 80 J |\n| Rest | [[+]] heißes Abgas, heißer Kühler | [[+]] Laden, Akku, Motor |\n| beim Bremsen | [[+]] Bremsen werden heiß | [[+]] Motor lädt den Akku |\n\n[[Klick]]\n\n**Zahlenbeispiel:** An die Räder sollen 15 kWh.\n\n~ E_Benzin = [[15 kWh | 0,25]] [[+]] = 60 kWh\n~ E_Strom = [[15 kWh | 0,8]] [[+]] ≈ 19 kWh\n\n60 kWh stecken in rund 7 Litern Benzin."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-mobil-luft-tab",
     "po-mobil-stau-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Was kommt hinten heraus?",
    "text": "**Wie viel Treibhausgas verursacht eine Person auf 1 km?** Schätz die Reihenfolge.\n\n[[Klick]]\n\n| Verkehrsmittel | g CO₂ je Person und km |\n| Flugzeug, Kurzstrecke | [[+]] 236 |\n| Auto im Durchschnitt | [[+]] 137 |\n| Linienbus | [[+]] 40 |\n| Elektroauto (Strommix) | [[+]] rund 25 |\n| Bahn in Österreich | [[+]] 3 |\n| Rad, zu Fuß | [[+]] fast 0 |\n\nQuelle: Umweltbundesamt, Daten für 2024, mit Herstellung von Treibstoff und Strom, **ohne Bau der Fahrzeuge**.\n\n[[Klick]]\n\nIm Durchschnitt sitzen in einem Auto nur **1,1 Personen**. Was passiert mit dem Wert, wenn vier mitfahren?\n\n[[Klick]]\n\nEr sinkt auf rund ein Viertel."
   },
   {
    "typ": "text",
    "titel": "Und der Akku?",
    "text": "**„Die Herstellung der Batterie ist so schmutzig, dass E-Autos schlechter sind.“ Stimmt das?** Rechnen wir nach.\n\n| g CO₂ je km | Benzinauto | E-Auto |\n| Herstellung des Autos | 62 | 79 |\n| Fahren samt Treibstoff oder Strom | 190 | 29 |\n| zusammen | [[+]] 252 | [[+]] 108 |\n\nQuelle: Umweltbundesamt, Österreich 2024, je gefahrenem Kilometer über die Lebensdauer.\n\n[[Klick]]\n\nDer Satz hat einen wahren Kern:\n\n[[Klick]]\n\nDie Herstellung verursacht beim E-Auto mehr CO₂.\n\nDie Folgerung ist trotzdem falsch:\n\n[[Klick]]\n\nÜber die Lebensdauer ist es weniger als die Hälfte.\n\n[[Klick]]\n\n> **Ein Argument prüfen:**\n> | | Frage |\n> | 1 | Stimmt die Tatsache? |\n> | 2 | Woher kommt die Zahl, und was ist mitgerechnet? |\n> | 3 | Folgt der Schluss wirklich daraus? |\n> | 4 | Was wurde weggelassen? |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-mobil-argu-ein",
     "po-mobil-reise-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Stellung nehmen",
    "text": "**Deine Gemeinde hat 100 000 € für bessere Mobilität.** Was bringt am meisten?\n\n| | Vorschlag |\n| A | fünf Ladestationen für E-Autos |\n| B | ein Abendbus zum Bahnhof, ein Jahr lang |\n| C | ein sicherer Radweg zur Schule |\n| D | Zuschuss für neue, sparsame Autos |\n\n[[Klick]]\n\nReihe die Vorschläge. Begründe Platz 1 mit einer **Zahl** aus diesem Lernpfad und antworte auf das stärkste **Gegenargument**. Bedenke auch: Wer kann sich was leisten, wer hat kein Auto?"
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Energie beim Fahren | gegen Roll­widerstand und Luft­widerstand |\n> | Luft­widerstand | doppeltes Tempo, vierfache Kraft |\n> | Motor | Benzin rund 25 %, Elektro rund 80 % an die Räder |\n> | je Person | Bahn und Rad weit vorne, Besetzung zählt |\n> | Argument prüfen | Tatsache, Quelle, Schluss, Weggelassenes |\n\n**Rückblick:** Warum bewegt ein Auto vor allem sich selbst?\n\n[[Klick]]\n\nEs ist zwanzigmal so schwer wie der Mensch darin."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-mobil-st-mc",
     "po-mobil-st-schluss-mc"
    ]
   }
  ]
 },
 {
  "id": "v-po-treibhaus",
  "m": 5,
  "v": 1,
  "titel": "Strahlungshaushalt und Treibhauseffekt",
  "beschr": "Warum die Erde 15 °C hat, was Treibhausgase mit Infrarot machen und woran man den Einfluss des Menschen erkennt. Etwa 50 Minuten.",
  "thema": "Klimaphysik",
  "schritte": [
   {
    "typ": "text",
    "titel": "Warum ist es nicht −18 °C?",
    "text": "**Man kann berechnen, wie warm die Erde sein müsste. Ohne Luft käme −18 °C heraus. Gemessen werden im Mittel rund +15 °C. Woher kommen die 33 Grad?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | vom heißen Erdkern |\n| B | von Gasen in der Luft, die Wärme­strahlung zurückhalten |\n| C | vom Ozonloch, durch das mehr Sonne kommt |\n| D | von den Heizungen der Menschen |\n\nBegründe in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Alles strahlt",
    "text": "**Warum sieht eine Wärmebildkamera dich im Dunkeln?**\n\n[[Klick]]\n\nJeder Körper sendet Strahlung aus, auch du. Ein heißer Körper strahlt **mehr** und **kurzwelliger** als ein kalter. Bei doppelter Temperatur (in Kelvin) ist es sogar 16-mal so viel Strahlung.\n\n[[Klick]]\n\n| | Temperatur | strahlt vor allem |\n| Sonne | rund 5500 °C | [[+]] Licht und kurzwelliges Infrarot |\n| Erde | rund 15 °C | [[+]] langwelliges Infrarot (Wärme­strahlung) |\n\n[[Klick]]\n\n> Die Strahlung der Sonne ist **kurzwellig**, am stärksten ist sie im sichtbaren Licht. Die Strahlung der Erde ist **langwelliges Infrarot**. Dieser Unterschied ist der Schlüssel zum Treibhauseffekt."
   },
   {
    "typ": "text",
    "titel": "Gleich viel herein wie hinaus",
    "text": "**Die Sonne heizt die Erde seit Milliarden Jahren. Warum wird es nicht immer heißer?** Nimm zuerst alle Treibhausgase weg.\n\n[[Animation pobilanz]]\n\n[[Klick]]\n\n| Einstellung | Temperatur |\n| ohne Treib­haus­gase | [[+]] −18 °C |\n| wie heute | [[+]] rund 15 °C |\n| mehr Treib­haus­gase | [[+]] höher |\n| mehr helles Eis (mehr Licht zurück) | [[+]] niedriger |\n\n[[Klick]]\n\nDas ist wie bei einem Topf auf der Herdplatte: Je wärmer er wird, desto mehr gibt er ab. Irgendwann gibt er genauso viel ab, wie er bekommt.\n\n> **Strahlungsgleichgewicht:** Ist die Zustrahlung größer als die Abstrahlung, wird die Erde wärmer. Sie strahlt dann mehr ab, bis beides wieder gleich groß ist."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-treibhaus-bilanz-tab",
     "po-treibhaus-mehr-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Was machen die Treibhausgase?",
    "text": "**Die Luft besteht zu 99 % aus Stickstoff und Sauerstoff. Warum kommt es dann auf das eine Prozent an?**\n\n[[Klick]]\n\n[[Bild po-co2schwing]]\n\n| Gas | schwingt mit, wenn Infrarot kommt? |\n| Stickstoff, Sauer­stoff (je zwei gleiche Atome) | [[+]] nein, durchsichtig für Infrarot |\n| Wasser­dampf, CO₂, Methan | [[+]] ja, sie nehmen Infrarot auf |\n\n[[Klick]]\n\nEin Treibhausgas-Teilchen nimmt Infrarot auf und gibt die Energie wieder ab, **in alle Richtungen**, auch zurück zum Boden.\n\n[[Klick]]\n\n> **Treibhauseffekt:** Sonnenlicht kommt fast ungehindert durch die Luft. Die Wärmestrahlung der Erde wird von Treibhausgasen teilweise aufgenommen und zum Teil zurückgestrahlt. Dadurch ist es am Boden wärmer."
   },
   {
    "typ": "text",
    "titel": "Natürlich und verstärkt",
    "text": "**Ist der Treibhauseffekt etwas Schlechtes?**\n\n[[Klick]]\n\n| | natürlich | vom Menschen verstärkt |\n| Ursache | [[+]] Wasser­dampf, CO₂ von Natur aus | [[+]] zusätzliches CO₂, Methan, Lachgas |\n| Wirkung | [[+]] +33 °C, macht Leben möglich | [[+]] bisher rund +1,4 °C dazu |\n\n[[Klick]]\n\n[[Bild po-co2kurve]]\n\n| Jahr | CO₂ in der Luft |\n| vor 1850 | 280 ppm |\n| 1960 | [[+]] 317 ppm |\n| 2024 | [[+]] 424 ppm |\n\nppm heißt: Teilchen je Million Luftteilchen.\n\n~ Verhältnis = [[424 | 280]] [[+]] ≈ 1,5\n\nEs ist also rund die Hälfte mehr als früher.\n\nQuellen: NOAA, WMO. Die Temperatur 2025 lag 1,43 °C über dem Mittel von 1850 bis 1900."
   },
   {
    "typ": "text",
    "titel": "Woher weiß man, dass es der Mensch ist?",
    "text": "**Könnte nicht die Sonne schuld sein?** So prüfen Forschende das:\n\n| Wenn die Sonne stärker würde … | Gemessen wird … |\n| müsste auch die hohe Atmosphäre wärmer werden | [[+]] Oben wird es kälter, unten wärmer. |\n| müsste die Sonnen­strahlung zunehmen | [[+]] Sie ist seit 1980 etwa gleich geblieben. |\n| wäre das zusätzliche CO₂ beliebig zusammen­gesetzt | [[+]] Es trägt den „Finger­abdruck“ von Kohle, Öl und Gas (wenig C-13, kein C-14). |\n\n[[Klick]]\n\n> **So arbeitet Naturwissenschaft:** Aus jeder Erklärung folgen Vorhersagen. Man misst nach und verwirft, was nicht passt."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-treibhaus-effekt-luecke",
     "po-treibhaus-ozon-mc",
     "po-treibhaus-nacht-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Modellkritik",
    "text": "**Der Name „Treibhaus“ kommt vom Glashaus. Passt der Vergleich?**\n\n| | Glashaus | Atmosphäre |\n| Licht kommt herein | ja | [[+]] ja |\n| bleibt warm, weil … | warme Luft nicht hinauskann | [[+]] Infrarot zurückgehalten wird |\n| es gibt einen Deckel | ja | [[+]] nein |\n\n[[Klick]]\n\n**Deine Meinung:** Soll man den Namen trotzdem verwenden? Nenn einen Vorteil und einen Nachteil des Bildes."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | herein | Sonnenlicht, kurzwellig |\n> | hinaus | Infrarot der Erde, langwellig |\n> | Gleich­gewicht | herein = hinaus, dann bleibt die Temperatur gleich |\n> | Treib­haus­gase | Wasser­dampf, CO₂, Methan; nehmen Infrarot auf |\n> | natürlich | rund +33 °C |\n> | verstärkt | CO₂ um die Hälfte mehr, bisher rund +1,4 °C |\n\n**Rückblick:** B ist richtig. Warum nicht A?\n\n[[Klick]]\n\nAus dem Erdinneren kommen nur rund 0,1 W je m², von der Sonne bleiben 238 W je m²."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-treibhaus-st-mc",
     "po-treibhaus-st-zuord"
    ]
   }
  ]
 },
 {
  "id": "v-po-klima",
  "m": 5,
  "v": 1,
  "titel": "Rückkopplungen und Klimamodelle",
  "beschr": "Was das Klima verstärkt und was es bremst, wie man mit Modellen rechnet und was ein Szenario aussagt. Etwa 50 Minuten.",
  "thema": "Klimaphysik",
  "schritte": [
   {
    "typ": "text",
    "titel": "Der Mikrofon-Effekt",
    "text": "**Hält man ein Mikrofon vor den Lautsprecher, pfeift es immer lauter. Kann so etwas auch beim Klima passieren?** Was glaubst du?\n\n[[Klick]]\n\nDas Mikrofon nimmt einen Ton auf, der Lautsprecher verstärkt ihn, das Mikrofon nimmt ihn wieder auf: Die Wirkung verstärkt ihre eigene Ursache. Das nennt man **Rückkopplung**.\n\n[[Klick]]\n\n| | Was meinst du? |\n| A | Nein, das Klima gleicht alles von selbst aus. |\n| B | Ja, und dann wird es unendlich heiß. |\n| C | Ja, manche Vorgänge verstärken die Erwärmung, andere bremsen sie. |"
   },
   {
    "typ": "text",
    "titel": "Kreise, die verstärken",
    "text": "**Das Eis am Meer schmilzt. Was folgt daraus, und was folgt daraus wieder?**\n\n[[Klick]]\n\n[[Bild po-eiskreis]]\n\n| | Der Kreis |\n| 1 | Es wird wärmer. |\n| 2 | [[+]] Helles Eis schmilzt. |\n| 3 | [[+]] Dunkles Meer nimmt mehr Sonnenlicht auf. |\n| 4 | [[+]] Es wird noch wärmer. |\n\n[[Klick]]\n\n| Rück­kopplung | verstärkt oder bremst? |\n| wärmere Luft enthält mehr Wasser­dampf | [[+]] verstärkt |\n| Eis schmilzt, Meer wird dunkel | [[+]] verstärkt |\n| Permafrost taut, Methan entweicht | [[+]] verstärkt |\n| wärmere Erde strahlt mehr ab | [[+]] bremst (sehr stark) |\n| Pflanzen wachsen mit mehr CO₂ schneller | [[+]] bremst ein wenig |\n\n[[Klick]]\n\n> **Positive Rückkopplung** verstärkt eine Änderung, **negative** bremst sie. „Positiv“ heißt hier nicht „gut“."
   },
   {
    "typ": "text",
    "titel": "Wie stark verstärkt es?",
    "text": "**Doppelt so viel CO₂ würde allein rund 1,2 °C bringen. Was machen die Rückkopplungen daraus?** Schalte sie einzeln ein.\n\n[[Animation porueck]]\n\n[[Klick]]\n\n| eingeschaltet | Erwärmung bei doppeltem CO₂ |\n| keine | 1,2 °C |\n| Wasser­dampf | [[+]] rund 2 °C |\n| Wasser­dampf und Eis | [[+]] rund 2,5 °C |\n| alle drei | [[+]] rund 3 °C |\n\n[[Klick]]\n\nWarum wird es nicht unendlich heiß?\n\n[[Klick]]\n\nJede Runde bringt weniger als die vorige. Die Summe nähert sich einem festen Wert.\n\n[[Klick]]\n\nDer Weltklimarat gibt für doppeltes CO₂ **2,5 bis 4 °C** an, am ehesten 3 °C. Am unsichersten sind die **Wolken**: Niedrige kühlen, hohe wärmen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-klima-art-ein",
     "po-klima-runden-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Was ist ein Klimamodell?",
    "text": "**Niemand kann die Zukunft messen. Wie kommt man dann auf Zahlen für 2100?**\n\n[[Klick]]\n\n[[Bild po-gitter]]\n\n| | So rechnet man |\n| 1 | [[+]] Man teilt Luft und Meer in Millionen Kästchen. |\n| 2 | [[+]] In jedem gelten die Gesetze der Physik: Energie­erhaltung, Strömung, Strahlung. |\n| 3 | [[+]] Der Computer rechnet Schritt für Schritt weiter, für jedes Kästchen. |\n| 4 | [[+]] Man prüft das Modell an der Vergangenheit. |\n\n[[Klick]]\n\n**Wetter oder Klima?** Das Wetter in drei Wochen kann niemand vorhersagen. Warum dann das Klima in 50 Jahren?\n\n[[Klick]]\n\nEin Würfelwurf ist Zufall. Der Mittelwert von 1000 Würfen ist gut vorhersagbar. Klima ist das Mittel über mindestens 30 Jahre."
   },
   {
    "typ": "text",
    "titel": "Vier Wege in die Zukunft",
    "text": "**Welche Temperatur wir 2100 haben, hängt vor allem davon ab, was wir tun.** Darum rechnet man mit **Szenarien**.\n\n[[Klick]]\n\n[[Bild po-szenarien]]\n\n| Szenario | Erwärmung bis 2100 |\n| Emissionen rasch auf null | [[+]] rund 1,4 bis 1,8 °C |\n| langsam sinkend | [[+]] rund 2,7 °C |\n| weiter steigend | [[+]] rund 3,6 °C |\n| stark steigend | [[+]] rund 4,4 °C |\n\nQuelle: Weltklimarat (IPCC, 2021), beste Schätzwerte gegenüber 1850 bis 1900.\n\n[[Klick]]\n\n> Ein **Szenario** ist keine Vorhersage, sondern eine „Wenn-dann“-Aussage: **Wenn** so viel ausgestoßen wird, **dann** wird es ungefähr so warm."
   },
   {
    "typ": "text",
    "titel": "Selbst Modell spielen",
    "text": "**Ihr braucht:** einen Becher mit Loch im Boden und einen Wasserhahn.\n\n| Becher | bedeutet |\n| Wasser, das hineinrinnt | [[+]] Strahlung der Sonne |\n| Wasser, das unten hinausrinnt | [[+]] Abstrahlung der Erde |\n| Wasserstand | [[+]] Temperatur |\n| Loch teilweise zuhalten | [[+]] mehr Treib­haus­gase |\n\n[[Klick]]\n\nBeobachtet: Bei halb zugehaltenem Loch steigt das Wasser. Läuft der Becher über?\n\n[[Klick]]\n\nNicht unbedingt: Steht das Wasser höher, drückt es stärker, und unten rinnt wieder mehr hinaus. Ein neues Gleichgewicht stellt sich ein.\n\nWas kann dieses Modell **nicht** zeigen?\n\n[[Klick]]\n\nZum Beispiel Rückkopplungen, Jahreszeiten, Unterschiede zwischen Land und Meer."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-klima-wetter-mc",
     "po-klima-test-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Stellung nehmen",
    "text": "**„Solange die Modelle unsicher sind, brauchen wir nichts zu tun.“** Was hältst du davon?\n\nZwei Gedanken zum Abwägen:\n\n| | Gedanke |\n| 1 | Die Unsicherheit geht in beide Richtungen: Es kann auch schlimmer kommen. |\n| 2 | Im Alltag handeln wir ständig unter Unsicherheit: Gurt, Versicherung, Impfung. |\n\n[[Klick]]\n\nSchreib eine Antwort in drei Sätzen. Verwende die Wörter **Szenario**, **Unsicherheit** und **Folgen**."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | positive Rück­kopplung | verstärkt: Wasser­dampf, schmelzendes Eis |\n> | negative Rück­kopplung | bremst: wärmere Erde strahlt mehr ab |\n> | doppeltes CO₂ | rund 3 °C, möglich sind 2,5 bis 4 °C |\n> | Klima­modell | Physik in Millionen Kästchen, an der Vergangenheit geprüft |\n> | Szenario | Wenn-dann-Aussage, keine Vorhersage |\n\n**Rückblick:** C ist richtig. Die Abstrahlung ist die stärkste Bremse, darum wird es nicht unendlich heiß."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-klima-st-luecke",
     "po-klima-st-mc"
    ]
   }
  ]
 },
 {
  "id": "v-po-klimahandeln",
  "m": 5,
  "v": 1,
  "titel": "Handeln: Klimaschutz, Anpassung und faire Argumente",
  "beschr": "Klimaschutz und Anpassung, warum „ein bisschen weniger“ nicht reicht, und fünf Tricks, mit denen Forschung bestritten wird. Etwa 50 Minuten.",
  "thema": "Klimaphysik",
  "schritte": [
   {
    "typ": "text",
    "titel": "Löschen oder ausweichen?",
    "text": "**Im Haus brennt es in der Küche. Löscht du zuerst, oder bringst du alle in Sicherheit?** Beim Klima stellt sich dieselbe Frage.\n\n[[Klick]]\n\n| | Englisch | heißt |\n| Klima­schutz | Mitigation | [[+]] Die Ursache bekämpfen: weniger Treib­haus­gase. |\n| Anpassung | Adaptation | [[+]] Mit den Folgen umgehen: Hitze, Stark­regen, Trockenheit. |\n\n[[Klick]]\n\nWas brauchen wir?\n\n[[Klick]]\n\nBeides. Ohne Klimaschutz wird die Anpassung immer teurer. Ohne Anpassung leiden wir unter dem, was schon da ist."
   },
   {
    "typ": "text",
    "titel": "Die Badewanne",
    "text": "**Die Welt stößt gleich viel CO₂ aus wie letztes Jahr. Bleibt die Menge in der Luft gleich?** Was glaubst du?\n\n[[Animation puwanne]]\n\n[[Klick]]\n\n| Zulauf | Wasserstand (CO₂ in der Luft) |\n| wie heute | [[+]] steigt weiter |\n| halb so viel | [[+]] steigt kaum mehr |\n| null | [[+]] sinkt langsam |\n\n[[Klick]]\n\n> Solange mehr CO₂ dazukommt, als Meer und Wälder aufnehmen, steigt der CO₂-Gehalt. Damit es nicht weiter wärmer wird, müssen die Emissionen auf **netto null**."
   },
   {
    "typ": "text",
    "titel": "Wo ansetzen?",
    "text": "**Was verursacht in Österreich die Emissionen, und was kann man tun?**\n\n| Bereich | Maßnahme |\n| Verkehr | [[+]] Bahn, Rad, Bus, E-Antrieb, kürzere Wege |\n| Industrie | [[+]] Strom und Wasser­stoff statt Kohle im Stahlwerk |\n| Gebäude | [[+]] dämmen, Wärme­pumpe, Fernwärme |\n| Landwirtschaft | [[+]] weniger Rinder, weniger Dünger, Moore schützen |\n| Energie | [[+]] Wind, Sonne, Wasser, Speicher |\n\n[[Klick]]\n\nÖsterreich hat 2024 rund **66,6 Millionen Tonnen** Treibhausgase ausgestoßen. Wie viel ist das je Person bei 9,2 Millionen Menschen?\n\n~ m = [[66,6 | 9,2]] t [[+]] ≈ 7,2 t\n\nDazu kommt, was in eingeführten Waren steckt.\n\n[[Klick]]\n\n**Wo spart man selbst am meisten?** Schätz zuerst!\n\n[[Animation puspar]]"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-klimahandeln-zwei-ein",
     "po-klimahandeln-wanne-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Fünf Tricks",
    "text": "**Manche Leute bestreiten Ergebnisse der Forschung mit immer denselben Tricks.** Man merkt sie sich mit **PLURV**.\n\n| | Trick | So klingt es |\n| P | Pseudo-Experten | [[+]] „Ein Professor für Kunst sagt …“ |\n| L | Logik­fehler | [[+]] „Klima hat sich immer geändert, also sind wir nicht schuld.“ |\n| U | unerfüllbare Erwartungen | [[+]] „Erst wenn die Modelle 100 % sicher sind …“ |\n| R | Rosinen­picken | [[+]] „1998 war heißer als 2008, es kühlt ab!“ |\n| V | Verschwörungs­mythen | [[+]] „Alle Forscher stecken unter einer Decke.“ |\n\n[[Klick]]\n\n[[Bild po-rosine]]\n\nWer nur die roten Punkte zeigt, sieht eine Abkühlung.\n\n[[Klick]]\n\nErst alle Punkte zusammen zeigen, was wirklich geschieht."
   },
   {
    "typ": "text",
    "titel": "Erkennst du den Trick?",
    "text": "**Sechs erfundene Kommentare.** Stimmt in der Klasse ab, bevor ihr antwortet.\n\n[[Animation potrick]]\n\n[[Klick]]\n\n> **Vor dem Teilen fragen:** Wer sagt das, und was weiß die Person davon? Woher kommen die Zahlen? Was sagen andere, unabhängige Quellen? Was soll ich fühlen oder kaufen?"
   },
   {
    "typ": "text",
    "titel": "Was Wissenschaft kann und was nicht",
    "text": "**„Die Wissenschaft war sich schon oft uneinig.“ Ist das ein Argument gegen sie?**\n\n[[Klick]]\n\n| Naturwissenschaft … | Was heißt das? |\n| prüft Aussagen an Messungen | [[+]] Darum ändern sich Ergebnisse, wenn bessere Daten kommen. |\n| lässt andere kontrollieren | [[+]] Fachleute begutachten jede Arbeit vor der Veröffentlichung. |\n| gibt Unsicherheiten an | [[+]] Das ist eine Stärke, keine Schwäche. |\n| entscheidet nicht, was wir tun sollen | [[+]] Das müssen wir politisch und persönlich aushandeln. |\n\n[[Klick]]\n\nBeispiel: Physik kann sagen, wie viel CO₂ ein Tempolimit spart. Ob es kommen **soll**, ist eine Frage von Werten."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-klimahandeln-plurv-zuord",
     "po-klimahandeln-logik-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Euer Plan",
    "text": "**Eure Schule bekommt 20 000 € für Klima-Maßnahmen.** Plant in Gruppen.\n\n| Idee | Klima­schutz oder Anpassung? |\n| Bäume im Schulhof | |\n| Solarmodule am Dach | |\n| Trinkbrunnen | |\n| Außenjalousien | |\n| LED statt Leuchtstoffröhren | |\n\n[[Klick]]\n\nWählt zwei bis drei Ideen. Schreibt zu jeder:\n\n| Frage | Das gehört dazu |\n| Wirkung | Was wird besser, und wie könnte man es messen? |\n| Kosten | geschätzt, mit Quelle |\n| Gegenargument | und eure Antwort darauf |\n\nStellt euren Plan in zwei Minuten vor."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Klima­schutz (Mitigation) | Ursachen verringern, bis netto null |\n> | Anpassung (Adaptation) | mit den Folgen leben lernen |\n> | Österreich | rund 7 t je Person und Jahr im Inland |\n> | PLURV | fünf Tricks, mit denen Forschung bestritten wird |\n> | Wissenschaft | beantwortet, was ist, nicht, was sein soll |\n\n**Rückblick:** Löschen oder ausweichen?\n\n[[Klick]]\n\nBeides gleichzeitig, aber ohne Löschen hilft das Ausweichen nicht lange."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-klimahandeln-st-mc",
     "po-klimahandeln-st-rosine-mc"
    ]
   }
  ]
 },
 {
  "id": "v-po-haushalt",
  "m": 5,
  "v": 1,
  "titel": "Strom im Haushalt und Sicherheit",
  "beschr": "Was in der Steckdose steckt, wie viel Strom für Menschen gefährlich ist, und wie Schutzleiter, FI und Sicherung schützen. Etwa 50 Minuten.",
  "thema": "Strom im Alltag",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was macht der dritte Kontakt?",
    "text": "**Eine Lampe braucht nur zwei Drähte. Warum hat die Steckdose dann noch zwei Metallbügel?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | Sie halten den Stecker fest, sonst nichts. |\n| B | Sie bringen zusätzlichen Strom für starke Geräte. |\n| C | Sie schützen mich, wenn das Gerät kaputt ist. |\n\nBegründe in einem Satz. Am Ende kommen wir darauf zurück."
   },
   {
    "typ": "text",
    "titel": "Drei Leiter in der Wand",
    "text": "**Welcher Draht ist der gefährliche?**\n\n[[Bild po-steckdose]]\n\n[[Klick]]\n\n| Leiter | Farbe | Aufgabe |\n| Außenleiter L („Phase“) | braun, schwarz oder grau | [[+]] hat 230 V gegen die Erde |\n| Neutralleiter N | blau | [[+]] führt den Strom zurück |\n| Schutz­leiter PE | grün-gelb | [[+]] mit dem Gehäuse und der Erde verbunden, normal ohne Strom |\n\n[[Klick]]\n\nDie Spannung wechselt 50-mal in der Sekunde hin und her: **Wechselspannung**, 230 V, 50 Hz.\n\n[[Klick]]\n\n> **Im Haushalt sind alle Steckdosen parallel geschaltet.** Jedes Gerät bekommt 230 V, und jedes kann man einzeln ausschalten."
   },
   {
    "typ": "text",
    "titel": "Wie viel Strom verträgt der Mensch?",
    "text": "**Warum spürt man eine Flachbatterie nicht, während eine Steckdose tötet?** Probiere es hier, und **nur** hier.\n\n[[Animation pokoerper]]\n\n[[Klick]]\n\nEin Mensch mit feuchten Händen hat rund 1000 Ω. Er berührt 230 V.\n\n~ R = 1000 Ω\n~ U = 230 V\n~ I = [[U | R]] [[+]] = [[230 V | 1000 Ω]] [[+]] = 0,23 A = 230 mA\n\n[[Klick]]\n\n| Strom durch den Körper | Wirkung |\n| ab 0,5 mA | [[+]] man spürt ein Kribbeln |\n| ab 10 mA | [[+]] Muskeln verkrampfen, man kann nicht loslassen |\n| ab rund 30 mA | [[+]] Lebensgefahr, das Herz kann flimmern |\n\n[[Klick]]\n\n> Gefährlich ist der **Strom** durch den Körper. Halber **Widerstand**: doppelter Strom. Doppelte **Spannung**: auch doppelter Strom. Nässe macht den Widerstand klein."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-haushalt-koerper-tab",
     "po-haushalt-badezimmer-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Drei Schutzengel",
    "text": "**Was passiert, wenn in der Waschmaschine ein Draht das Gehäuse berührt?**\n\n[[Animation pufi]]\n\n[[Klick]]\n\n| Schutz | reagiert auf | schützt |\n| Schutz­leiter | [[+]] Draht berührt das Gehäuse | [[+]] Strom fließt durch den Draht, nicht durch dich |\n| FI-Schalter | [[+]] mehr als 30 mA fehlen beim Rückweg | [[+]] Menschen, schaltet blitzschnell ab |\n| LS-Schalter | [[+]] mehr als 13 A oder 16 A | [[+]] die Leitung vor dem Über­hitzen |\n\n[[Klick]]\n\n> Der **LS-Schalter** (Leitungsschutzschalter) schützt das **Haus**, der **FI** schützt den **Menschen**. Drück zweimal im Jahr die Prüftaste am FI."
   },
   {
    "typ": "text",
    "titel": "Zu viel auf einmal",
    "text": "**Wasserkocher, Heizstrahler und Föhn an einem Verteiler. Was passiert?**\n\n[[Animation pusicher]]\n\n[[Klick]]\n\nAus der Leistung kann man den Strom berechnen. Ein Wasserkocher hat 2300 W:\n\n~ P = 2300 W\n~ U = 230 V\n~ I = [[P | U]] [[+]] = [[2300 W | 230 V]] [[+]] = 10 A\n\n[[Klick]]\n\n> ~ I = [[P | U]]\n> | Zeichen | Bedeutung | Einheit |\n> | I | Strom­stärke | [I] = 1 A |\n> | P | Leistung | [P] = 1 W |\n> | U | Spannung | [U] = 1 V |\n> **In Worten:** Bei gleicher Spannung gilt: doppelte Leistung, doppelter Strom.\n\n[[Klick]]\n\nWie viele solche Geräte verträgt eine Leitung mit 16 A?\n\n[[Klick]]\n\nNur eines. Zwei würden 20 A brauchen, und der Schalter löst aus."
   },
   {
    "typ": "text",
    "titel": "Was kostet das?",
    "text": "**Auf der Stromrechnung stehen Kilowattstunden. Was hast du bezahlt, wenn du 10 Stunden lang mit einer 100-W-Konsole spielst?**\n\n[[Klick]]\n\n~ P = 0,1 kW\n~ t = 10 h\n~ E = P · t [[+]] = 0,1 kW · 10 h [[+]] = 1 kWh\n\nBei 30 Cent je kWh sind das 30 Cent.\n\n[[Klick]]\n\n> ~ E = P · t\n> | Zeichen | Bedeutung | Einheit |\n> | E | elektrische Energie | [E] = 1 kWh |\n> | P | Leistung | [P] = 1 kW |\n> | t | Zeit | [t] = 1 h |\n> **In Worten:** Ein Gerät mit doppelter Leistung braucht in derselben Zeit doppelt so viel Energie. Läuft es doppelt so lange, braucht es auch doppelt so viel.\n\n[[Klick]]\n\nWas kostet mehr: ein Föhn mit 2 kW, 6 Minuten am Tag, oder ein Router mit 10 W, der immer läuft?\n\n[[Klick]]\n\nFöhn: 2 kW · 0,1 h = 0,2 kWh am Tag. Router: 0,01 kW · 24 h = 0,24 kWh am Tag. Der Router!"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-haushalt-wer-ein",
     "po-haushalt-kosten-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Sicherheits-Check",
    "text": "**Findest du alle sechs Gefahren?**\n\n[[Animation pugefahr]]\n\n[[Klick]]\n\n**Was tun, wenn jemand am Strom hängt?**\n\n| | Erste Hilfe |\n| 1 | [[+]] Nicht anfassen! Zuerst Strom abschalten (Sicherung, Stecker). |\n| 2 | [[+]] Rettung rufen: 144. |\n| 3 | [[+]] Atmung prüfen, wenn nötig Herzdruckmassage und Defibrillator. |\n\n[[Klick]]\n\n**Stellung nehmen:** Ein Freund will den kaputten Toaster selbst aufschrauben, um Müll zu vermeiden. Reparieren ist gut für die Umwelt. Was rätst du ihm? Nenn ein Argument für das Reparieren und eine Bedingung."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Steckdose | 230 V Wechselspannung, 50 Hz |\n> | L, N, PE | Außenleiter, Neutralleiter, Schutz­leiter |\n> | gefährlich | ab rund 30 mA durch den Körper |\n> | FI | vergleicht hin und zurück, schützt Menschen |\n> | Leitungs­schutz­schalter | schützt Leitungen vor zu viel Strom |\n> | Energie | E = P · t: Leistung mal Zeit, in kWh |\n\n**Rückblick:** C ist richtig. Die Bügel sind der Schutzleiter. Manche Geräte haben keinen dritten Kontakt. Wie sind sie geschützt?\n\n[[Klick]]\n\nSie haben ein Gehäuse aus Kunststoff, das doppelt isoliert (Zeichen: zwei Quadrate ineinander)."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-haushalt-st-zuord",
     "po-haushalt-st-mc"
    ]
   }
  ]
 },
 {
  "id": "v-po-feldalltag",
  "m": 5,
  "v": 1,
  "titel": "Induktionsherd, kabelloses Laden und RFID",
  "beschr": "Wie Energie ohne Draht durch ein Magnetfeld geht: im Topfboden, im Handy und in der Bankomatkarte. Etwa 50 Minuten.",
  "thema": "Strom im Alltag",
  "schritte": [
   {
    "typ": "text",
    "titel": "Heiß, aber nicht die Platte",
    "text": "**Auf dem Induktionsherd kocht Wasser. Legt man ein Blatt Papier unter den Topf, brennt es nicht. Was wird heiß?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | in der Glasplatte |\n| B | direkt im Boden des Topfs |\n| C | im Wasser, wie in der Mikrowelle |\n\nBegründe in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Ohne Berührung",
    "text": "**Zur Erinnerung: Bewegt man einen Magneten in eine Spule, entsteht eine Spannung.** Das nennt man Induktion. Geht es auch ohne Bewegung?\n\n[[Klick]]\n\n| | Schritt für Schritt |\n| 1 | [[+]] Strom in einer Spule macht ein Magnet­feld. |\n| 2 | [[+]] Wechsel­strom macht ein Magnet­feld, das sich dauernd **ändert**. |\n| 3 | [[+]] Ein sich änderndes Magnet­feld erzeugt in einem Leiter daneben eine Spannung. |\n\n[[Klick]]\n\n> **Induktion:** Ändert sich das Magnetfeld in einer Leiterschleife, entsteht dort eine Spannung. Je **schneller** die Änderung, desto größer die Spannung."
   },
   {
    "typ": "text",
    "titel": "Der Induktionsherd",
    "text": "**Warum funktioniert nicht jeder Topf?** Probiere drei Töpfe.\n\n[[Animation poherd]]\n\n[[Klick]]\n\n| Topf | wird heiß? | Warum? |\n| Eisen, Stahl (magnetisch) | [[+]] ja | [[+]] starkes Feld, Wirbel­ströme im Boden |\n| Glas | [[+]] nein | [[+]] kein Leiter, kein Strom |\n| Aluminium | [[+]] kaum | [[+]] leitet sehr gut, erwärmt sich also wenig |\n\n[[Klick]]\n\n> **Wirbelströme** sind im Kreis fließende Ströme, die ein wechselndes Magnetfeld in einem Stück Metall erzeugt. Sie machen den Topfboden heiß.\n\n[[Klick]]\n\nWie findest du heraus, ob dein Topf geeignet ist?\n\n[[Klick]]\n\nMit einem Kühlschrankmagneten: Hält er am Boden, passt der Topf."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-feldalltag-herd-luecke",
     "po-feldalltag-platte-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Laden ohne Kabel",
    "text": "**Handy auf die Ladeschale, und es lädt. Worauf muss man achten?** Verändere Abstand und Lage.\n\n[[Animation poladen]]\n\n[[Klick]]\n\n| | kommt im Handy an |\n| genau in der Mitte, dünne Hülle | [[+]] rund 80 % |\n| dicke Hülle | [[+]] deutlich weniger |\n| 2 cm daneben | [[+]] fast nichts |\n\n[[Klick]]\n\nZwei Spulen, eine in der Schale, eine im Handy: So funktioniert auch ein **Transformator**, nur mit Eisenkern dazwischen.\n\n[[Klick]]\n\n**Stellung nehmen:** Mit Kabel kommen rund 90 % an, ohne Kabel rund 70 bis 80 %. Was spricht für das kabellose Laden, was dagegen?"
   },
   {
    "typ": "text",
    "titel": "Die Karte ohne Batterie",
    "text": "**In deiner Bankomatkarte steckt ein Chip, aber keine Batterie. Woher nimmt er die Energie?**\n\n[[Bild po-rfid]]\n\n[[Klick]]\n\n| | So antwortet der Chip |\n| 1 | [[+]] Das Lesegerät sendet ein wechselndes Magnet­feld (13,56 MHz). |\n| 2 | [[+]] In der Spule der Karte entsteht eine Spannung. Der Chip startet. |\n| 3 | [[+]] Der Chip antwortet: Er belastet das Feld im Takt seiner Nachricht. |\n\n[[Klick]]\n\n> **RFID** heißt „Erkennen mit Radiowellen“. **NFC** am Handy ist eine Variante davon mit wenigen Zentimetern Reichweite.\n\n| Anwendung | Besonderheit |\n| bezahlen | [[+]] Reichweite nur rund 4 cm, das ist Absicht |\n| Haustier-Chip | [[+]] Nummer unter der Haut, ohne Batterie |\n| Buch in der Bibliothek, Kleidung | [[+]] Diebstahlschutz und Inventur |\n| Schikarte | [[+]] Drehkreuz erkennt die Karte in der Tasche |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-feldalltag-wo-zuord",
     "po-feldalltag-alu-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Bequem oder bedenklich?",
    "text": "**Ein Geschäft will RFID-Etiketten in alle Kleidungsstücke einnähen.** Sammelt Argumente.\n\n| | Argumente |\n| für das Geschäft | [[+]] schnelle Kassa, genaue Lagerliste, weniger Diebstahl |\n| für die Kundschaft | [[+]] kürzeres Anstellen, Umtausch ohne Rechnung |\n| dagegen | [[+]] Etikett könnte nach dem Kauf weiter auslesbar sein, Datenschutz, Elektronik im Müll |\n\n[[Klick]]\n\nFormuliere eine Regel, mit der du einverstanden wärst."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Induktion | sich änderndes Magnet­feld erzeugt Spannung |\n> | Induktions­herd | Wirbel­ströme heizen den Topfboden |\n> | kabelloses Laden | zwei Spulen, kleiner Abstand |\n> | RFID, NFC | Chip bekommt Energie aus dem Feld des Lesegeräts |\n> | allen gemeinsam | Energie geht durch ein Feld, ohne Draht |\n\n**Rückblick:** B ist richtig. Warum brennt das Papier unter dem Topf nicht?\n\n[[Klick]]\n\nIm Papier fließt kein Strom, und kochendes Wasser hält den Topfboden nahe bei 100 °C. Papier brennt erst ab rund 230 °C."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-feldalltag-st-mc",
     "po-feldalltag-st-ein"
    ]
   }
  ]
 },
 {
  "id": "v-po-spulekond",
  "m": 5,
  "v": 1,
  "titel": "Kondensator und Spule",
  "beschr": "Zwei Bauteile, die Energie speichern: langsam sammeln und schnell abgeben, und warum eine Spule den Strom bremst. Etwa 45 Minuten.",
  "thema": "Elektronik",
  "schritte": [
   {
    "typ": "text",
    "titel": "Der Blitz aus dem Handy",
    "text": "**Ein Fotoblitz braucht für einen Augenblick viel mehr Leistung, als eine kleine Batterie liefern kann. Wie geht das?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | Die Batterie strengt sich kurz stärker an. |\n| B | Ein Bauteil sammelt die Energie langsam und gibt sie schnell ab. |\n| C | Der Blitz holt sich Energie aus dem Licht im Raum. |\n\nBegründe in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Zwei Platten speichern",
    "text": "**Was ist in einem Kondensator?** Zwei Metallflächen, die einander nicht berühren.\n\n[[Bild po-kondbau]]\n\n[[Klick]]\n\n| Zustand | Was ist los? |\n| geladen | [[+]] eine Platte positiv, die andere negativ |\n| dazwischen | [[+]] ein elektrisches Feld, darin steckt die Energie |\n| Gleich­strom | [[+]] geht nicht durch, nur beim Laden fließt kurz Strom |\n\n[[Klick]]\n\n> Ein **Kondensator** speichert elektrische Ladung. Seine **Kapazität** C sagt, wie viel Ladung je Volt Platz hat. Einheit: **Farad** (F)."
   },
   {
    "typ": "text",
    "titel": "Laden und entladen",
    "text": "**Die Lampe hängt mit dem Kondensator in einer Schleife. Leuchtet sie dauernd?**\n\n[[Animation pokond]]\n\n[[Klick]]\n\n| | Strom am Anfang | Strom am Ende | Spannung am Konden­sator |\n| laden | [[+]] groß | [[+]] null | [[+]] steigt bis 9 V |\n| entladen | [[+]] groß, andere Richtung | [[+]] null | [[+]] sinkt auf 0 V |\n\n[[Klick]]\n\nWas macht ein größerer Kondensator?\n\n[[Klick]]\n\nEr braucht länger, und die Lampe leuchtet länger.\n\n[[Klick]]\n\n**Achtung:** Große Kondensatoren bleiben auch nach dem Ausstecken geladen. Netzteile darum nie öffnen!"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-spulekond-kond-luecke",
     "po-spulekond-blitz-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Die träge Spule",
    "text": "**Zwei gleiche Lampen werden gleichzeitig eingeschaltet. Vor einer sitzt eine Spule. Was siehst du?**\n\n[[Animation pospule]]\n\n[[Klick]]\n\n| | Lampe ohne Spule | Lampe mit Spule |\n| einschalten | [[+]] sofort hell | [[+]] wird langsam hell |\n| länger warten | [[+]] hell | [[+]] gleich hell |\n\n[[Klick]]\n\nWarum?\n\n[[Klick]]\n\nDer wachsende Strom baut ein Magnetfeld auf. Dieses sich ändernde Feld erzeugt in der Spule selbst eine Spannung, die bremst.\n\n[[Klick]]\n\n> Eine **Spule** wehrt sich gegen **Änderungen** des Stroms. Ihre Energie steckt im **Magnetfeld**. Ein Eisenkern verstärkt die Wirkung."
   },
   {
    "typ": "text",
    "titel": "Wo stecken sie?",
    "text": "**In jedem Gerät arbeiten beide.** Was ist ihre Aufgabe?\n\n| Gerät | Bauteil | Aufgabe |\n| Fotoblitz, Defibrillator | Konden­sator | [[+]] langsam sammeln, schnell abgeben |\n| Netzteil | Konden­sator | [[+]] Spannung glätten |\n| Touch­screen | Konden­sator | [[+]] der Finger verändert die Kapazität |\n| Radio | Spule und Konden­sator | [[+]] einen Sender herausfiltern |\n| Induktions­herd, Ladeschale | Spule | [[+]] Magnet­feld erzeugen |\n| Elektro­motor, Relais | Spule | [[+]] Magnetkraft |\n\n[[Klick]]\n\n**Mini-Experiment:** Versuch das Handy mit einem Stift aus Kunststoff zu bedienen, dann mit dem Finger, dann mit einer Weintraube. Erkläre!\n\n[[Klick]]\n\nFinger und Weintraube leiten und verändern das elektrische Feld am Schirm, Kunststoff kaum."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-spulekond-wer-ein",
     "po-spulekond-defi-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Konden­sator | Spule |\n> | Bau | zwei getrennte Flächen | gewickelter Draht |\n> | speichert Energie | im elektrischen Feld | im Magnet­feld |\n> | Gleich­strom | sperrt auf Dauer | lässt ihn durch |\n> | Ein­schalten | zuerst großer Strom | Strom wächst langsam |\n> | Einheit | [C] = 1 F (Farad) | [L] = 1 H (Henry) |\n\n**Rückblick:** B ist richtig. Womit könnte man den Kondensator beim Blitz vergleichen?\n\n[[Klick]]\n\nMit dem Spülkasten am WC: langsam füllen, in kurzer Zeit leeren."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-spulekond-st-mc",
     "po-spulekond-st-zuord"
    ]
   }
  ]
 },
 {
  "id": "v-po-diode",
  "m": 5,
  "v": 1,
  "titel": "Diode und LED",
  "beschr": "Einbahnstraße für den Strom: Schwellspannung, p- und n-Schicht, Vorwiderstand, Gleichrichter, und ob LEDs wirklich Strom sparen. Etwa 50 Minuten.",
  "thema": "Elektronik",
  "schritte": [
   {
    "typ": "text",
    "titel": "Falsch herum eingelegt",
    "text": "**Legt man die Batterie falsch ein, leuchtet eine Glühlampe trotzdem. Eine LED-Taschenlampe nicht. Warum?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | Die LED braucht mehr Strom. |\n| B | Die LED lässt den Strom nur in eine Richtung durch. |\n| C | Die LED ist dann sofort kaputt. |\n\nBegründe in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Die Einbahnstraße",
    "text": "**Ab welcher Spannung leuchtet die LED?** Dreh die Spannung langsam auf, dann dreh die Batterie um.\n\n[[Animation podiode]]\n\n[[Klick]]\n\n| | fließt Strom? |\n| Batterie falsch herum | [[+]] nein |\n| richtig herum, 1 V | [[+]] nein |\n| richtig herum, 3 V (rote LED) | [[+]] ja, sie leuchtet |\n\n[[Klick]]\n\n> Eine **Diode** lässt Strom nur in **einer** Richtung durch, und erst ab einer **Schwellspannung**. Im Schaltzeichen zeigt das Dreieck die erlaubte Richtung.\n\n[[Klick]]\n\n| Bauteil | Schwell­spannung |\n| Silizium-Diode | rund 0,7 V |\n| rote LED | rund 1,8 V |\n| blaue, weiße LED | rund 3 V |"
   },
   {
    "typ": "text",
    "titel": "Warum nur in eine Richtung?",
    "text": "**Eine Diode besteht aus zwei Schichten Silizium.** In jede hat man ein paar fremde Atome eingebaut.\n\n[[Bild po-pn]]\n\n[[Klick]]\n\n| Schicht | hat |\n| n | [[+]] einige bewegliche Elektronen zu viel |\n| p | [[+]] einige Plätze ohne Elektron („Löcher“) |\n\n[[Klick]]\n\n| Batterie | an der Grenze |\n| Plus an p | [[+]] Elektronen und Löcher treffen sich, Strom fließt |\n| Plus an n | [[+]] beide werden weggezogen, die Grenze ist leer, kein Strom |\n\n[[Klick]]\n\n> In einer **LED** fallen die Elektronen an der Grenze in die Löcher und geben dabei **Licht** ab. Eine Solarzelle macht es umgekehrt: Licht hinein, Strom heraus."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-diode-kette-mc",
     "po-diode-farbe-ein"
    ]
   },
   {
    "typ": "text",
    "titel": "Nie ohne Widerstand",
    "text": "**Warum sitzt vor jeder LED ein kleiner Widerstand?**\n\n[[Bild po-led]]\n\n[[Klick]]\n\nÜber der Schwelle steigt der Strom sehr steil. Ohne Widerstand brennt die LED durch.\n\n[[Klick]]\n\nEine rote LED (2 V, 20 mA) soll an 5 V. Welcher Widerstand passt?\n\n~ U_R = 5 V − 2 V [[+]] = 3 V\n~ I = 20 mA = 0,02 A\n~ R = [[U_R | I]] [[+]] = [[3 V | 0,02 A]] [[+]] = 150 Ω\n\n[[Klick]]\n\n> Der **Vorwiderstand** übernimmt den Rest der Spannung und begrenzt den Strom.\n> ~ R = [[U_R | I]]\n> | Zeichen | Bedeutung | Einheit |\n> | R | Vor­wider­stand | [R] = 1 Ω |\n> | U_R | Spannung am Vor­wider­stand | [U] = 1 V |\n> | I | Strom durch die LED | [I] = 1 A |\n> **In Worten:** Bleibt doppelt so viel Spannung übrig, braucht man den doppelten Widerstand. Soll nur halb so viel Strom fließen, auch."
   },
   {
    "typ": "text",
    "titel": "Aus Wechsel mach Gleich",
    "text": "**Aus der Steckdose kommt Wechselspannung. Das Handy braucht Gleichspannung.** Wie hilft eine Diode?\n\n[[Bild po-gleich]]\n\n[[Klick]]\n\n| | Im Netzteil |\n| 1 | [[+]] Ein Trafo verkleinert die Spannung. |\n| 2 | [[+]] Dioden lassen nur eine Richtung durch. |\n| 3 | [[+]] Ein Konden­sator füllt die Lücken: Die Spannung wird glatt. |\n\n[[Klick]]\n\n> Diese Schaltung heißt **Gleichrichter**. Sie steckt in jedem Ladegerät."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-diode-vor-tab",
     "po-diode-teile-zuord"
    ]
   },
   {
    "typ": "text",
    "titel": "Licht mit Folgen",
    "text": "**Eine LED braucht rund 8 W für so viel Licht wie eine Glühlampe mit 60 W.**\n\n| | Glüh­lampe | LED |\n| Leistung | 60 W | 8 W |\n| in 1000 h | 60 kWh | [[+]] 8 kWh |\n| kostet bei 30 Cent je kWh | 18 € | [[+]] 2,40 € |\n\n[[Klick]]\n\n**Stellung nehmen:** Seit es sparsame LEDs gibt, werden viel mehr Gärten, Fassaden und Plätze beleuchtet als früher. Ist die LED trotzdem ein Gewinn für die Umwelt? Denk auch an Insekten und den Sternenhimmel."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Diode | Strom nur in eine Richtung |\n> | Schwell­spannung | Silizium 0,7 V, rote LED rund 1,8 V, blaue rund 3 V |\n> | LED | Diode, die Licht abgibt |\n> | Vor­wider­stand | begrenzt den Strom |\n> | Gleich­richter | macht aus Wechselspannung Gleichspannung |\n\n**Rückblick:** B ist richtig. Warum ist C bei einer Taschenlampe fast immer falsch?\n\n[[Klick]]\n\nKleine Spannungen in Sperrrichtung hält die LED aus. Erst bei hohen Spannungen wird sie zerstört."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-diode-st-mc",
     "po-diode-st-luecke"
    ]
   }
  ]
 },
 {
  "id": "v-po-transistor",
  "m": 5,
  "v": 1,
  "titel": "Der Transistor",
  "beschr": "Ein Schalter ohne bewegliche Teile: Kleiner Strom steuert großen, ein Feuchtigkeitsmelder, und wie Schalter rechnen. Etwa 50 Minuten.",
  "thema": "Elektronik",
  "schritte": [
   {
    "typ": "text",
    "titel": "100 Milliarden in der Hosentasche",
    "text": "**Auf dem Chip eines Handys sitzen mehr Transistoren, als es Menschen auf der Erde gibt. Was macht ein Transistor?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | Er speichert Strom wie eine kleine Batterie. |\n| B | Er ist ein Schalter ohne bewegliche Teile. |\n| C | Er misst die Temperatur. |\n\nBegründe in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Ein Hahn für Strom",
    "text": "**Mit einer kleinen Drehung am Wasserhahn steuerst du einen großen Wasserstrahl.** Der Transistor kann das mit Strom.\n\n[[Bild po-hahn]]\n\n[[Klick]]\n\n| Anschluss | Vergleich |\n| Kollektor C | [[+]] Zufluss |\n| Basis B | [[+]] Griff am Hahn |\n| Emitter E | [[+]] Abfluss |\n\n[[Klick]]\n\n> Ein **Transistor** hat drei Anschlüsse. Ein **kleiner** Strom an der **Basis** steuert einen **großen** Strom vom **Kollektor** zum **Emitter**."
   },
   {
    "typ": "text",
    "titel": "Klein steuert groß",
    "text": "**Wie viel Basisstrom braucht die Lampe?** Dreh langsam auf und lies ab.\n\n[[Animation potrans]]\n\n[[Klick]]\n\n| Basis­strom | Strom durch die Lampe |\n| 0 mA | [[+]] 0 mA, aus |\n| 0,1 mA | [[+]] 10 mA |\n| 0,2 mA | [[+]] 20 mA |\n| 0,5 mA | [[+]] 50 mA, ganz hell |\n| 0,8 mA | [[+]] 50 mA, mehr geht nicht |\n\n[[Klick]]\n\nDer Lampenstrom ist hier **hundertmal** so groß wie der Basisstrom.\n\n~ I_C = 100 · I_B\n\n[[Klick]]\n\n> Der Transistor kann **verstärken** (Musik, Hörgerät) oder **schalten** (Computer: aus = 0, ein = 1). Die Energie kommt dabei immer von der Batterie, nie vom Transistor."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-transistor-verst-tab",
     "po-transistor-energie-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Die Pflanze meldet sich",
    "text": "**Eine LED soll leuchten, solange die Erde feucht ist.** So eine Schaltung kann man in der Schule bauen.\n\n[[Bild po-feucht]]\n\n[[Klick]]\n\n| | So misst der Sensor |\n| 1 | [[+]] Zwei Nägel stecken in der Erde. |\n| 2 | [[+]] Ist sie feucht, fließt ein winziger Strom zur Basis. |\n| 3 | [[+]] Der Transis­tor schaltet ein, die LED leuchtet. |\n| 4 | [[+]] Ist die Erde trocken, fließt nichts, und die LED ist aus. |\n\n[[Klick]]\n\nWarum hängt man die LED nicht direkt an die Nägel?\n\n[[Klick]]\n\nDurch feuchte Erde fließt viel zu wenig Strom für die LED.\n\n**Erfinde selbst:** Was kann statt der Nägel vor der Basis sitzen?\n\n[[Klick]]\n\nZum Beispiel ein Lichtsensor (Dämmerungslicht), ein Temperatursensor (Frostwarner), ein Mikrofon (Klatschschalter)."
   },
   {
    "typ": "text",
    "titel": "Rechnen mit Schaltern",
    "text": "**Wie kann ein Haufen Schalter rechnen?**\n\n[[Klick]]\n\nZwei Transistoren in Serie: Die Lampe leuchtet nur, wenn **beide** eingeschaltet sind. Das heißt **UND**.\n\n| A | B | A UND B | A ODER B |\n| 0 | 0 | [[+]] 0 | [[+]] 0 |\n| 1 | 0 | [[+]] 0 | [[+]] 1 |\n| 0 | 1 | [[+]] 0 | [[+]] 1 |\n| 1 | 1 | [[+]] 1 | [[+]] 1 |\n\n[[Klick]]\n\nWie schaltet man für ODER?\n\n[[Klick]]\n\nZwei Transistoren parallel: Einer genügt.\n\n[[Klick]]\n\nAus UND, ODER und NICHT kann man alles bauen: addieren, vergleichen, speichern, Bilder anzeigen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-transistor-logik-ein",
     "po-transistor-feucht-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Immer kleiner",
    "text": "**Wie viele Transistoren passen auf einen Chip?**\n\n[[Bild po-moore]]\n\n| Jahr | Transistoren auf einem Chip |\n| 1971 | 2300 |\n| 1989 | [[+]] rund 1 Million |\n| 2006 | [[+]] rund 300 Millionen |\n| heute | [[+]] zig Milliarden, die größten über 100 Milliarden |\n\nDie Zahl hat sich rund 50 Jahre lang ungefähr **alle zwei Jahre verdoppelt** („Mooresches Gesetz“). Ist das ein Naturgesetz?\n\n[[Klick]]\n\nNein, eine Beobachtung und ein Ziel der Industrie. Kleiner als ein paar Atome geht es nicht.\n\n[[Klick]]\n\n**Stellung nehmen:** Ein Handy enthält seltene Metalle und wird im Schnitt nur wenige Jahre benutzt. Sollen Hersteller verpflichtet werden, Geräte reparierbar zu bauen? Nenn zwei Argumente."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Transis­tor | kleiner Strom an der Basis steuert großen Strom |\n> | Anschlüsse | Basis, Kollektor, Emitter |\n> | verstärken | Mikrofon, Hörgerät, Radio |\n> | schalten | 0 und 1 im Computer |\n> | UND | zwei Transistoren in Serie |\n> | ODER | zwei Transistoren parallel |\n\n**Rückblick:** B ist richtig. Was ist der Vorteil gegenüber einem Schalter mit Kontakten?\n\n[[Klick]]\n\nMilliardenfach kleiner, Milliarden Schaltvorgänge in der Sekunde, kein Verschleiß."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-transistor-st-luecke",
     "po-transistor-st-mc"
    ]
   }
  ]
 },
 {
  "id": "v-po-mini",
  "m": 5,
  "v": 1,
  "titel": "Sensoren und Mini-Computer",
  "beschr": "Messen, entscheiden, handeln: ein Glashaus regeln, ein eigenes Gerät planen und überlegen, was automatisch gehen soll. Etwa 50 Minuten.",
  "thema": "Elektronik",
  "schritte": [
   {
    "typ": "text",
    "titel": "Wer gießt die Tomaten?",
    "text": "**In den Ferien ist niemand zu Hause. Wie könnte ein Gerät die Tomaten nur dann gießen, wenn sie es brauchen?** Was muss es können?\n\n| | Meine Vermu­tung |\n| A | Es muss nur pünktlich einschalten. |\n| B | Es muss etwas messen, entscheiden und handeln. |\n| C | Es muss ein Roboter mit Armen sein. |\n\nBegründe deine Wahl in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Messen, entscheiden, handeln",
    "text": "**Jedes automatische Gerät hat drei Teile.**\n\n[[Bild po-eva]]\n\n[[Klick]]\n\n| | heißt | bei den Tomaten |\n| Eingabe | Sensor | [[+]] Feuchtig­keits­sensor |\n| Verarbeitung | Mikro­controller | [[+]] vergleicht mit einem Grenzwert |\n| Ausgabe | Aktor | [[+]] kleine Pumpe |\n\n[[Klick]]\n\n> **EVA:** **E**ingabe, **V**erarbeitung, **A**usgabe. Ein **Mikrocontroller** ist ein winziger Computer auf einem Chip, zum Beispiel auf dem micro:bit oder am Arduino.\n\n[[Klick]]\n\nSo sieht das Programm in Worten aus:\n\n| Zeile | Anweisung |\n| 1 | wiederhole immer: |\n| 2 | [[+]] miss die Feuchtigkeit |\n| 3 | [[+]] wenn sie kleiner als 30 % ist: Pumpe 5 Sekunden ein |\n| 4 | [[+]] warte 10 Minuten |"
   },
   {
    "typ": "text",
    "titel": "Das nervöse Fenster",
    "text": "**Ein Glashaus soll sein Fenster selbst öffnen, wenn es zu warm wird.** Stell die Regel ein und lass einen Tag laufen.\n\n[[Animation posens]]\n\n[[Klick]]\n\n| Abstand zwischen Ein und Aus | Der Motor schaltet … |\n| 0 °C | [[+]] ständig, er geht bald kaputt |\n| 3 °C | [[+]] viel seltener |\n| 6 °C | [[+]] noch seltener, aber die Temperatur schwankt stark |\n\n[[Klick]]\n\n> Gute Regelungen schalten bei **einem** Wert ein und bei einem **anderen** wieder aus. Den Abstand nennt man **Hysterese**. So arbeitet auch der Kühlschrank."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-mini-eva-ein",
     "po-mini-regel-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Vom Messwert zur Zahl",
    "text": "**Der Sensor liefert eine Spannung zwischen 0 V und 3 V. Der Mikrocontroller kennt nur Zahlen von 0 bis 1000.** Was heißt 400?\n\n[[Klick]]\n\n~ U = [[400 | 1000]] · 3 V [[+]] = 1,2 V\n\n[[Klick]]\n\nWoher weiß das Programm, ob das trocken oder nass ist?\n\n[[Klick]]\n\nMan muss **kalibrieren**: in trockener und in nasser Erde messen und die Werte aufschreiben.\n\n| | Zahl |\n| ganz trocken | 200 |\n| ganz nass | 800 |\n| Grenze „gießen“ bei halb feucht | [[+]] 500 |\n\n[[Klick]]\n\nVereinfachung: Echte Mikrocontroller zählen meist bis 1023 oder 4095.\n\n[[Klick]]\n\nDas sind 2 hoch 10 und 2 hoch 12, jeweils minus 1."
   },
   {
    "typ": "text",
    "titel": "Euer Funktionsmodell",
    "text": "**Plant ein eigenes Gerät.** Ihr braucht kein fertiges Gerät, ein guter Plan genügt.\n\nIdeen: Lüftungs-Ampel für das Klassenzimmer (CO₂), Fahrrad-Alarm, Vogelfutter-Zähler, Trinkerinnerung, Dämmerungslicht.\n\n| Schritt | Frage |\n| 1 | Welches Problem löst das Gerät, und für wen? |\n| 2 | Welcher Sensor, welcher Aktor? |\n| 3 | Programm in Worten: „wenn …, dann …, sonst …“ |\n| 4 | Skizze der Schaltung |\n| 5 | Wie testet ihr, ob es funktioniert? |\n| 6 | Was kann schiefgehen? |\n\n[[Klick]]\n\n**Beispiel Lüftungs-Ampel:**\n\n| wenn CO₂ … | dann |\n| unter 1000 ppm | [[+]] grün |\n| 1000 bis 1400 ppm | [[+]] gelb |\n| über 1400 ppm | [[+]] rot, Fenster auf |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-mini-zahl-tab",
     "po-mini-fehler-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Alles automatisch?",
    "text": "**In vielen Jugendzimmern sitzen heute mehr Mikrocontroller als 1970 in ganz Österreich Computer standen.** Ist das gut?\n\n| | dafür | dagegen |\n| Auto bremst von selbst | [[+]] weniger Unfälle | [[+]] Fehlalarme, man verlässt sich darauf |\n| Kassa ohne Personal | [[+]] schnell | [[+]] Arbeitsplätze, Hilfe fehlt |\n| Uhr misst Puls und Schlaf | [[+]] früh Krankheiten erkennen | [[+]] Wer bekommt die Daten? |\n| Kühl­schrank mit Internet | [[+]] Einkaufsliste | [[+]] Strom, nach wenigen Jahren keine Updates |\n\n[[Klick]]\n\n**Debatte:** Wählt ein Beispiel. Eine Gruppe ist dafür, eine dagegen. Am Ende formuliert ihr gemeinsam eine Bedingung, unter der beide zustimmen können."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | EVA | Eingabe, Verarbeitung, Ausgabe |\n> | Sensor | macht aus Licht, Wärme, Feuchtigkeit eine Spannung |\n> | Aktor | Motor, Lampe, Lautsprecher, Pumpe |\n> | Mikro­controller | winziger Computer, führt wenn-dann-Regeln aus |\n> | Hysterese | Abstand zwischen Ein und Aus |\n> | kalibrieren | Messwerte mit bekannten Fällen vergleichen |\n\n**Rückblick:** B ist richtig. Ein Schalter mit Zeituhr (A) gießt auch, wenn es gerade geregnet hat."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-mini-st-zuord",
     "po-mini-st-mc"
    ]
   }
  ]
 },
 {
  "id": "v-po-groessen",
  "m": 6,
  "v": 1,
  "titel": "Größenordnungen: vom Atom zum Weltall",
  "beschr": "Mit Zehnerpotenzen durch die Welt reisen, in Größenordnungen denken und Fermi-Fragen lösen. Etwa 45 Minuten.",
  "thema": "Grundlagen",
  "schritte": [
   {
    "typ": "text",
    "titel": "Ein Haar voller Atome",
    "text": "**Leg Atome nebeneinander, bis sie so breit sind wie ein Haar. Wie viele brauchst du ungefähr?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | hundert |\n| B | zehntausend |\n| C | eine Million |\n| D | eine Billion |\n\nNotiere deine Schätzung. Am Ende rechnen wir nach."
   },
   {
    "typ": "text",
    "titel": "Zahlen mit vielen Nullen",
    "text": "**Die Erde ist 150 000 000 000 m von der Sonne entfernt. Wie schreibt man das so, dass man sich nicht verzählt?**\n\n[[Klick]]\n\n~ s = 150 000 000 000 m [[+]] = 1,5 · 10¹¹ m\n\nMan verschiebt das Komma um 11 Stellen.\n\n[[Klick]]\n\n| Zahl | als Zehnerpotenz | Vorsilbe |\n| 1 000 000 | 10⁶ | [[+]] Mega |\n| 1000 | 10³ | [[+]] Kilo |\n| 0,001 | [[+]] 10⁻³ | [[+]] Milli |\n| 0,000 001 | [[+]] 10⁻⁶ | [[+]] Mikro |\n| 0,000 000 001 | [[+]] 10⁻⁹ | [[+]] Nano |\n\n[[Klick]]\n\n> Die **Größenordnung** ist die nächstliegende Zehnerpotenz. Zwei Dinge unterscheiden sich um **eine** Größenordnung, wenn das eine rund **zehnmal** so groß ist."
   },
   {
    "typ": "text",
    "titel": "Die Reise durch die Welt",
    "text": "**Was liegt in der Mitte zwischen einem Atom und der Sonne?** Reise Schritt für Schritt, jeder Schritt ist zehnmal so groß.\n\n[[Animation pozehner]]\n\n[[Klick]]\n\n| | Größe |\n| Atomkern | [[+]] 10⁻¹⁵ bis 10⁻¹⁴ m |\n| Atom | [[+]] 10⁻¹⁰ m |\n| Haar (Dicke) | [[+]] 10⁻⁴ m |\n| Mensch | [[+]] 10⁰ m |\n| Erde | [[+]] 10⁷ m |\n| Sonne | [[+]] 10⁹ m |\n| Milch­straße | [[+]] 10²¹ m |\n\n[[Klick]]\n\nWas liegt in der Mitte zwischen 10⁻¹⁰ m und 10⁹ m?\n\n[[Klick]]\n\nUngefähr 10⁰ m. Der Mensch liegt also etwa in der Mitte zwischen Atom und Sonne."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-groessen-dinge-zuord",
     "po-groessen-unterschied-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Zeit in Zehnerschritten",
    "text": "**Was ist länger: eine Million Sekunden oder eine Milliarde Sekunden? Um wie viel?** Schätz in Tagen und Jahren!\n\n[[Klick]]\n\n| Dauer | Beispiel |\n| 10⁻³ s | [[+]] Flügelschlag einer Mücke |\n| 1 s | [[+]] ein Herzschlag |\n| 10⁶ s | [[+]] rund 12 Tage |\n| 10⁹ s | [[+]] rund 32 Jahre |\n| 10¹⁷ s | [[+]] Alter der Erde |\n\n[[Klick]]\n\n> Zwischen Million und Milliarde liegt der Faktor 1000. Das ist der Unterschied zwischen **zwei Wochen** und **deinem halben Arbeitsleben**."
   },
   {
    "typ": "text",
    "titel": "Schätzen wie in der Physik",
    "text": "**Wie viele Haare hat ein Mensch am Kopf?** Niemand zählt sie. Man zerlegt die Frage.\n\n[[Klick]]\n\n| Teilfrage | Schätzung |\n| Wie groß ist die behaarte Fläche? | [[+]] rund 25 cm · 25 cm ≈ 600 cm² |\n| Wie viele Haare sind auf 1 cm²? | [[+]] rund 200 |\n\n~ N ≈ 600 · 200 [[+]] = 120 000 [[+]] ≈ 10⁵\n\n[[Klick]]\n\nSolche Fragen heißen **Fermi-Fragen**, nach dem Physiker Enrico Fermi. Es geht nicht um die genaue Zahl, sondern um die richtige Größenordnung.\n\n**Jetzt ihr:** Wie viele Semmeln werden in Oberösterreich an einem Tag gegessen?\n\n[[Klick]]\n\nZum Beispiel: 1,5 Millionen Menschen, jeder dritte isst eine, also rund 500 000. Andere Annahmen sind erlaubt, wenn du sie begründest."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-groessen-fermi-mc",
     "po-groessen-modell-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Größen­ordnung | die nächstliegende Zehnerpotenz |\n> | Atom | 10⁻¹⁰ m |\n> | Atomkern | rund 10⁻¹⁵ bis 10⁻¹⁴ m, zehntausendmal kleiner oder mehr |\n> | Erde, Sonne | 10⁷ m, 10⁹ m |\n> | Fermi-Frage | zerlegen, schätzen, multiplizieren |\n\n**Rückblick:** Ein Haar hat 10⁻⁴ m, ein Atom 10⁻¹⁰ m.\n\n~ Anzahl = 10⁻⁴ : 10⁻¹⁰ [[+]] = 10⁶\n\nC ist richtig: rund eine Million Atome."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-groessen-st-mc",
     "po-groessen-st-ein"
    ]
   }
  ]
 },
 {
  "id": "v-po-waerme",
  "m": 6,
  "v": 1,
  "titel": "Wärme, Temperatur und der erste Hauptsatz",
  "beschr": "Teilchenbewegung, Wärmekapazität, Schmelzen und Verdampfen, und warum die Fahrradpumpe heiß wird. Etwa 45 Minuten.",
  "thema": "Wärmelehre",
  "schritte": [
   {
    "typ": "text",
    "titel": "Die heiße Füllung",
    "text": "**Die Käsekrainer außen ist schon essbar, der Käse innen verbrennt die Zunge. Beide kommen vom selben Grill. Warum?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | Der Käse wird heißer als der Grill. |\n| B | Der Käse hat viel mehr Energie gespeichert und gibt sie an die Zunge ab. |\n| C | Der Käse heizt sich selbst weiter auf. |\n\nBegründe in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Temperatur ist Bewegung",
    "text": "**Was ist in heißer Luft anders als in kalter?** Verstell die Temperatur und beobachte die Teilchen.\n\n[[Animation puteilchen]]\n\n[[Klick]]\n\n| | kalt | heiß |\n| Teilchen | [[+]] langsam | [[+]] schnell |\n| Stöße an die Wand | [[+]] selten und schwach | [[+]] oft und stark: mehr Druck |\n\n[[Klick]]\n\n> **Temperatur** ist ein Maß für die mittlere Bewegungsenergie der Teilchen.\n> **Innere Energie** U ist die gesamte Energie aller Teilchen eines Körpers.\n> **Wärme** Q ist Energie, die von selbst vom heißeren zum kälteren Körper übergeht.\n\n[[Klick]]\n\nWas hat mehr innere Energie: eine Tasse Tee mit 80 °C oder ein Schwimmbecken mit 25 °C?\n\n[[Klick]]\n\nDas Becken. Es hat viel, viel mehr Teilchen."
   },
   {
    "typ": "text",
    "titel": "Wasser ist träge",
    "text": "**Im Juli am Strand: Der Sand ist glühend heiß, das Meer angenehm kühl. Beide bekommen gleich viel Sonne. Warum?**\n\n[[Klick]]\n\nMan misst, wie viel Energie 1 kg eines Stoffs braucht, um 1 °C wärmer zu werden:\n\n| Stoff | Energie für 1 kg und 1 °C |\n| Wasser | 4200 J |\n| Öl | [[+]] rund 2000 J |\n| Luft | [[+]] rund 1000 J |\n| Sand | [[+]] rund 800 J |\n| Kupfer | [[+]] rund 400 J |\n\n[[Klick]]\n\nWie viel Energie braucht man, um 2 kg Wasser von 20 °C auf 70 °C zu erwärmen?\n\n~ m = 2 kg\n~ ΔT = 50 °C\n~ Q = 4200 · 2 · 50 J [[+]] = 420 000 J\n\n[[Klick]]\n\n> ~ Q = c · m · ΔT\n> | Zeichen | Bedeutung | Einheit |\n> | Q | Wärme | [Q] = 1 J |\n> | c | spezifische Wärme­kapazität | [c] = 1 J/(kg · °C) |\n> | m | Masse | [m] = 1 kg |\n> | ΔT | Temperatur­änderung | [ΔT] = 1 °C oder 1 K |\n> **In Worten:** Doppelte Masse: doppelt so viel Wärme. Doppelte Temperaturänderung: auch doppelt so viel. Die Zahl c sagt, wie viel 1 kg für 1 °C braucht."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-waerme-waermen-tab",
     "po-waerme-see-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Wenn Wärme nicht wärmer macht",
    "text": "**Der Herd läuft auf voller Stufe, das Eiswasser bleibt bei 0 °C. Wohin geht die Energie?**\n\n[[Animation puschmelz]]\n\n[[Klick]]\n\n| 1 kg Wasser | Energie |\n| Eis schmelzen (0 °C bleibt 0 °C) | [[+]] 334 kJ |\n| von 0 °C auf 100 °C erwärmen | [[+]] 420 kJ |\n| verdampfen (100 °C bleibt 100 °C) | [[+]] 2260 kJ |\n\n[[Klick]]\n\nBeim Schmelzen und Verdampfen löst die Energie die **Bindungen** zwischen den Teilchen. Die Temperatur steigt dabei nicht.\n\n[[Klick]]\n\nWarum kühlt Schwitzen so gut?\n\n[[Klick]]\n\nJedes Gramm Schweiß nimmt beim Verdunsten rund 2400 J von der Haut mit."
   },
   {
    "typ": "text",
    "titel": "Zwei Wege, ein Gas zu erwärmen",
    "text": "**Beim Aufpumpen wird die Fahrradpumpe heiß, obwohl niemand sie heizt. Warum?**\n\n[[Animation poersth]]\n\n[[Klick]]\n\n| | Wärme | Arbeit | innere Energie |\n| heizen, Kolben fest | [[+]] +100 J | [[+]] 0 J | [[+]] +100 J |\n| schnell zusammen­drücken | [[+]] 0 J | [[+]] +100 J | [[+]] +100 J |\n| heizen, Kolben beweglich | [[+]] +100 J | [[+]] −40 J | [[+]] +60 J |\n| schnell ausdehnen lassen | [[+]] 0 J | [[+]] −100 J | [[+]] −100 J |\n\n[[Klick]]\n\n> **Erster Hauptsatz:** Innere Energie ändert sich durch **Wärme** und **Arbeit**.\n> ~ ΔU = Q + W\n> | Zeichen | Bedeutung | Einheit |\n> | ΔU | Änderung der inneren Energie | [U] = 1 J |\n> | Q | zugeführte Wärme | [Q] = 1 J |\n> | W | zugeführte Arbeit | [W] = 1 J |\n> **In Worten:** Was als Wärme oder Arbeit hineingeht, steckt danach als innere Energie im Körper. Gibt er etwas ab, zählt es negativ.\n\nDas ist der Satz von der Energieerhaltung, angewendet auf Wärme."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-waerme-haupt-tab",
     "po-waerme-spray-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Temperatur | mittlere Bewegungs­energie der Teilchen |\n> | innere Energie U | Energie aller Teilchen zusammen |\n> | Wärme Q | geht von selbst von heiß nach kalt |\n> | erwärmen | Q = c · m · ΔT: doppelte Masse, doppelte Wärme |\n> | Wasser | speichert besonders viel: 4200 J für 1 kg und 1 °C |\n> | schmelzen, verdampfen | viel Energie, gleiche Temperatur |\n> | erster Hauptsatz | ΔU = Q + W: Wärme und Arbeit ändern die innere Energie |\n\n**Rückblick:** B ist richtig. Käse enthält viel Wasser und Fett, also viel gespeicherte Energie. Er klebt außerdem an der Zunge und leitet die Wärme gut weiter. Heißer als der Grill kann er nicht werden."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-waerme-st-ein",
     "po-waerme-st-mc"
    ]
   }
  ]
 },
 {
  "id": "v-po-entropie",
  "m": 6,
  "v": 1,
  "titel": "Entropie und der zweite Hauptsatz",
  "beschr": "Warum sich Kaffee und Milch nie wieder trennen, warum Motoren nie 100 % schaffen und wie eine Wärmepumpe arbeitet. Etwa 50 Minuten.",
  "thema": "Wärmelehre",
  "schritte": [
   {
    "typ": "text",
    "titel": "Der Film läuft rückwärts",
    "text": "**Ein Ei fällt zu Boden und zerbricht. Spielt man den Film rückwärts ab, merkt es jeder sofort. Woran eigentlich?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | Rückwärts würde die Energie­erhaltung verletzt. |\n| B | Rückwärts wäre nicht verboten, aber unvorstellbar unwahrscheinlich. |\n| C | Eier können grundsätzlich nicht fliegen. |\n\nBegründe in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Warum mischt sich alles?",
    "text": "**Links blaues Gas, rechts nichts. Man zieht die Wand heraus. Kommen alle Teilchen wieder von selbst nach links?** Probiere es mit wenigen und mit vielen.\n\n[[Animation pomisch]]\n\n[[Klick]]\n\n| Anzahl der Teilchen | Wie wahrscheinlich sind alle links? |\n| 1 | 1 von 2 |\n| 2 | [[+]] 1 von 4 |\n| 4 | [[+]] 1 von 16 |\n| 10 | [[+]] 1 von 1024 |\n| 100 | [[+]] 1 zu einer Zahl mit 30 Nullen |\n\n[[Klick]]\n\nIn einem Zimmer sind rund 10²⁷ Teilchen.\n\n[[Klick]]\n\nDass alle Luft in eine Ecke wandert, ist nicht verboten, aber es geschieht nie."
   },
   {
    "typ": "text",
    "titel": "Entropie",
    "text": "**Wie nennt man das, was dabei immer zunimmt?**\n\n[[Klick]]\n\n> **Entropie** ist ein Maß dafür, auf wie viele Arten die Teilchen angeordnet sein können. Viele Möglichkeiten heißt hohe Entropie.\n> **Zweiter Hauptsatz:** In einem abgeschlossenen System nimmt die Entropie von selbst nie ab.\n\n[[Klick]]\n\n| niedrige Entropie | hohe Entropie |\n| heiß und kalt getrennt | [[+]] alles lauwarm |\n| Milch und Kaffee getrennt | [[+]] Milchkaffee |\n| Energie im Benzin | [[+]] innere Energie von Straße und Luft |\n\n[[Klick]]\n\nDaraus folgt: **Wärme geht von selbst nur von heiß nach kalt.** Und wir wissen, in welche Richtung die Zeit läuft.\n\n[[Klick]]\n\nAber ein Kühlschrank macht doch etwas kälter?\n\n[[Klick]]\n\nJa, er ist nicht abgeschlossen: Er braucht Strom und heizt die Küche stärker, als er innen kühlt."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-entropie-richtung-ein",
     "po-entropie-wurf-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Motoren brauchen Kälte",
    "text": "**Ein Motor macht aus Wärme Bewegung. Warum geht das nie zu 100 %?** Verändere die Temperaturen.\n\n[[Animation pomotor]]\n\n[[Klick]]\n\n| heiß | kalt | höchstens nutzbar |\n| 300 K (27 °C) | 300 K | [[+]] 0 % |\n| 600 K | 300 K | [[+]] 50 % |\n| 900 K | 300 K | [[+]] 67 % |\n\n[[Klick]]\n\nOhne Temperaturunterschied geht gar nichts. Ein Teil der Wärme muss immer an die kalte Seite abgegeben werden.\n\n[[Klick]]\n\n> ~ η = 1 − [[T_kalt | T_heiß]]\n> | Zeichen | Bedeutung | Einheit |\n> | η | Wirkungs­grad im besten Fall | ohne Einheit |\n> | T_kalt | Temperatur der kalten Seite | [T] = 1 K |\n> | T_heiß | Temperatur der heißen Seite | [T] = 1 K |\n> **In Worten:** Es zählt das Verhältnis der Temperaturen in Kelvin. Hat die kalte Seite die halbe Temperatur der heißen, kann man höchstens die Hälfte der Wärme nutzen. Hat sie ein Drittel, sind es höchstens zwei Drittel.\n\nBeispiel Dampfkraftwerk mit 900 K und 300 K:\n\n~ η = 1 − [[300 | 900]] [[+]] ≈ 0,67\n\nWirklich erreicht werden rund 45 %, weil es noch Reibung und andere Verluste gibt."
   },
   {
    "typ": "text",
    "titel": "Andersherum: Wärme hinaufpumpen",
    "text": "**Ein Kühlschrank und eine Wärmepumpe sind dasselbe Gerät. Was ist der Unterschied?**\n\n[[Bild ph-waermepumpe]]\n\n[[Klick]]\n\n| | pumpt Wärme von … | nach … |\n| Kühl­schrank | [[+]] innen | [[+]] in die Küche |\n| Wärme­pumpe | [[+]] Luft oder Boden draußen | [[+]] ins Haus |\n\n[[Klick]]\n\nAus 1 kWh Strom macht eine gute Wärmepumpe 3 bis 4 kWh Wärme. Verletzt das die Energieerhaltung?\n\n[[Klick]]\n\nNein, 2 bis 3 kWh kommen aus der Umgebung. Man sagt: Die **Leistungszahl** (Wärme : Strom) ist 3 bis 4. Ein Wirkungsgrad ist das nicht, der ist nie größer als 100 %."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-entropie-carnot-tab",
     "po-entropie-meer-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Stellung nehmen",
    "text": "**„Das Leben widerspricht dem zweiten Hauptsatz. Aus Chaos entsteht Ordnung: Pflanzen wachsen, Menschen bauen Städte.“** Was sagst du?\n\nHilfen:\n\n| | Frage |\n| 1 | [[+]] Ist die Erde ein abgeschlossenes System? |\n| 2 | [[+]] Was kommt von der Sonne, was strahlt die Erde ab? |\n| 3 | [[+]] Was passiert mit der Entropie der Umgebung, wenn du isst und atmest? |\n\n[[Klick]]\n\nSchreib drei Sätze.\n\n[[Klick]]\n\nEin Gedanke: Lebewesen schaffen Ordnung, indem sie geordnete Energie (Licht, Nahrung) aufnehmen und ungeordnete (Wärme) an die Umgebung abgeben. Die Gesamtentropie wächst trotzdem."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Entropie | Maß für die Zahl der möglichen Anordnungen |\n> | zweiter Hauptsatz | Entropie nimmt von selbst nie ab |\n> | Wärme | geht von selbst nur von heiß nach kalt |\n> | Wärme­kraft­maschine | braucht heiß und kalt, nie 100 % |\n> | höchster Wirkungs­grad | η = 1 − T_kalt : T_heiß, in Kelvin |\n> | Wärme­pumpe | pumpt Wärme mit Strom von kalt nach warm |\n\n**Rückblick:** B ist richtig. Die Energie würde auch rückwärts stimmen. Aber alle Teilchen des Bodens müssten sich im selben Moment genau passend bewegen."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-entropie-st-luecke",
     "po-entropie-st-mc"
    ]
   }
  ]
 },
 {
  "id": "v-po-brechung",
  "m": 6,
  "v": 1,
  "titel": "Brechung, Totalreflexion und Beugung",
  "beschr": "Warum der Pool flacher aussieht, wie Glasfaser Licht gefangen hält und warum Schall um die Ecke kommt. Etwa 50 Minuten.",
  "thema": "Optik",
  "schritte": [
   {
    "typ": "text",
    "titel": "Der tiefe Pool",
    "text": "**Ein Schwimmbecken sieht flacher aus, als es ist. Woran liegt das?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | Wasser vergrößert alles. |\n| B | Das Licht ändert an der Wasseroberfläche seine Richtung. |\n| C | Das Auge wird vom Blau getäuscht. |\n\nBegründe in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Licht wird langsamer",
    "text": "**Ein Auto fährt schräg von der Straße in den Schlamm. Ein Vorderrad bremst zuerst. Was passiert mit der Richtung?**\n\n[[Klick]]\n\nDas Auto dreht sich zum Schlamm hin. Genauso macht es eine Lichtwelle.\n\n[[Bild po-fronten]]\n\n| Stoff | c in km/s | Brechzahl n |\n| Vakuum, Luft | 300 000 | 1 |\n| Wasser | [[+]] 225 000 | [[+]] 1,33 |\n| Glas | [[+]] 200 000 | [[+]] 1,5 |\n| Diamant | [[+]] 125 000 | [[+]] 2,4 |\n\n[[Klick]]\n\n> ~ n = [[c | c_Stoff]]\n> | Zeichen | Bedeutung | Einheit |\n> | n | Brechzahl | ohne Einheit |\n> | c | Licht­geschwin­digkeit im Vakuum | [c] = 1 km/s |\n> | c_Stoff | Licht­geschwin­digkeit im Stoff | [c] = 1 km/s |\n> **In Worten:** n = 1,5 heißt: Im Vakuum ist Licht 1,5-mal so schnell wie im Stoff. Wäre es im Stoff halb so schnell, wäre n = 2."
   },
   {
    "typ": "text",
    "titel": "Messstation: Winkel ablesen",
    "text": "**Wie stark wird Licht gebrochen?** Gemessen wird immer vom **Lot**, der gestrichelten Linie senkrecht zur Oberfläche.\n\n[[Animation pobrech]]\n\n[[Klick]]\n\n| von Luft in Wasser: Einfalls­winkel | Brechungs­winkel |\n| 0° | 0° |\n| 30° | [[+]] 22° |\n| 45° | [[+]] 32° |\n| 60° | [[+]] 41° |\n\n[[Klick]]\n\n> **Brechung:** In einen Stoff, in dem Licht langsamer ist, wird es **zum Lot hin** gebrochen. Hinaus wird es **vom Lot weg** gebrochen.\n\nGenau rechnet man mit dem Sinus: n₁ · sin α = n₂ · sin β.\n\n[[Klick]]\n\nIn Worten: Im Stoff mit der größeren Brechzahl ist der Winkel zum Lot kleiner. Der doppelte Einfallswinkel gibt aber nicht den doppelten Brechungswinkel, das siehst du in der Tabelle bei 30° und 60°."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-brechung-lot-luecke",
     "po-brechung-n-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Gefangenes Licht",
    "text": "**Tauch unter und schau schräg nach oben: Ab einem gewissen Winkel ist die Wasseroberfläche ein Spiegel.** Finde den Winkel. Wähle „Wasser → Luft“.\n\n[[Animation pobrech]]\n\n[[Klick]]\n\n| | Grenzwinkel |\n| Wasser | [[+]] rund 49° |\n| Glas | [[+]] rund 42° |\n| Diamant | [[+]] rund 24° |\n\n[[Klick]]\n\n> **Totalreflexion:** Will Licht aus einem Stoff mit größerer in einen mit kleinerer Brechzahl und ist der Winkel zu flach, wird es **vollständig** reflektiert.\n\n[[Klick]]\n\n| Anwendung | Nutzen |\n| Glasfaser | [[+]] Licht läuft im Zickzack kilometerweit, trägt das Internet |\n| Endoskop | [[+]] Blick in den Magen |\n| Diamant | [[+]] funkelt, weil Licht oft hin und her geworfen wird |\n| Rückstrahler am Rad | [[+]] kleine Prismen werfen Licht zurück |"
   },
   {
    "typ": "text",
    "titel": "Warum der Regenbogen Farben hat",
    "text": "**Weißes Licht geht durch ein Prisma, heraus kommen Farben. Hat das Glas sie gemacht?**\n\n[[Bild po-prisma]]\n\n[[Klick]]\n\nNein. Blaues Licht ist in Glas und Wasser etwas **langsamer** als rotes.\n\n[[Klick]]\n\nDarum wird es stärker gebrochen, und die Farben trennen sich (**Dispersion**).\n\n[[Klick]]\n\n**Regenbogen:** Das Licht wird beim Eintritt in den Tropfen gebrochen, hinten reflektiert und beim Austritt wieder gebrochen. Wo muss die Sonne stehen?\n\n[[Klick]]\n\nImmer hinter dir."
   },
   {
    "typ": "text",
    "titel": "Um die Ecke",
    "text": "**Du hörst jemanden um die Ecke reden, siehst ihn aber nicht. Warum kommt der Schall herum und das Licht nicht?** Verändere die Breite der Öffnung.\n\n[[Animation pobeug]]\n\n[[Klick]]\n\n| Öffnung | dahinter |\n| viel breiter als die Wellen­länge | [[+]] Welle geht gerade weiter, scharfer Schatten |\n| ungefähr so breit wie die Wellen­länge | [[+]] Welle breitet sich in alle Richtungen aus |\n\n[[Klick]]\n\n> **Beugung:** Wellen laufen um Hindernisse herum. Das merkt man stark, wenn die Öffnung **nicht viel größer als die Wellenlänge** ist.\n\n| | Wellen­länge | Türöffnung 1 m |\n| Stimme | rund 1 m | [[+]] starke Beugung |\n| Licht | rund 0,0005 mm | [[+]] keine merkliche Beugung |"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-brechung-speer-mc",
     "po-brechung-beug-ein"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Brechung | Richtungsänderung, weil die Geschwin­digkeit anders ist |\n> | Brechzahl | n = c : c_Stoff; Wasser 1,33; Glas 1,5 |\n> | langsamer | zum Lot hin |\n> | Total­reflexion | nur von n groß nach n klein, ab dem Grenzwinkel |\n> | Dispersion | Blau wird stärker gebrochen als Rot |\n> | Beugung | deutlich, wenn die Öffnung etwa so groß wie λ ist |\n\n**Rückblick:** B ist richtig. Ein Pool mit 2 m Tiefe sieht von oben nur rund 1,5 m tief aus. Warum ist das gefährlich?\n\n[[Klick]]\n\nNichtschwimmer unterschätzen die Tiefe."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-brechung-st-mc",
     "po-brechung-st-luecke"
    ]
   }
  ]
 },
 {
  "id": "v-po-batterie",
  "m": 6,
  "v": 1,
  "titel": "Energie aus Batterien",
  "beschr": "Warum zwei Metalle eine Spannung ergeben, was 4 Ah bedeuten, Serie und parallel, und was Akkus der Umwelt kosten. Etwa 50 Minuten.",
  "thema": "Elektrizität",
  "schritte": [
   {
    "typ": "text",
    "titel": "Strom aus der Zitrone",
    "text": "**Steckt man einen Zinknagel und eine Kupfermünze in eine Zitrone, misst man rund 1 V. Woher kommt die Energie?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | aus der Säure der Zitrone, sie ist voller Strom |\n| B | aus dem Zink, das sich langsam auflöst |\n| C | aus der Hand, die die Zitrone hält |\n\nBegründe in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Zwei verschiedene Metalle",
    "text": "**Was passiert mit zwei gleichen Metallen?** Probiere die Paare durch.\n\n[[Animation pozelle]]\n\n[[Klick]]\n\n| Paar mit Kupfer | Spannung im Idealfall |\n| Magnesium | [[+]] 2,7 V |\n| Zink | [[+]] 1,1 V |\n| Eisen | [[+]] 0,8 V |\n| Kupfer | [[+]] 0 V |\n\n[[Klick]]\n\n| Wo? | Was passiert? |\n| Zink ist unedel | [[+]] gibt leicht Elektronen ab, geht in Lösung: **Minuspol** |\n| Kupfer ist edel | [[+]] nimmt Elektronen auf: **Pluspol** |\n| außen im Draht | [[+]] fließen Elektronen vom Zink zum Kupfer |\n| innen in der Lösung | [[+]] wandern Ionen und schließen den Kreis |\n\n[[Klick]]\n\n> Eine **Batterie** wandelt **chemische** in **elektrische** Energie um. Die Spannung hängt von den beiden Stoffen ab, **nicht** von ihrer Größe."
   },
   {
    "typ": "text",
    "titel": "Was steht auf dem Akku?",
    "text": "**Auf einem Handyakku steht 3,8 V und 4 Ah. Was bedeutet das?**\n\n[[Klick]]\n\n**Ah** heißt Amperestunden: 4 Ah liefern 4 A eine Stunde lang oder 1 A vier Stunden lang. Wie lange reicht der Akku bei 0,4 A?\n\n[[Klick]]\n\nZehn Stunden.\n\n[[Klick]]\n\nWie viel Energie ist das?\n\n~ U = 3,8 V\n~ Q = 4 Ah\n~ E = U · Q [[+]] ≈ 15 Wh [[+]] = 0,015 kWh\n\n[[Klick]]\n\n> ~ E = U · Q\n> | Zeichen | Bedeutung | Einheit |\n> | E | gespeicherte Energie | [E] = 1 Wh |\n> | U | Spannung | [U] = 1 V |\n> | Q | Ladung („Kapazität“) | [Q] = 1 Ah |\n> **In Worten:** Doppelte Spannung: doppelte Energie. Doppelte Ladung: auch doppelte Energie.\n\n[[Klick]]\n\nHandy laden kostet also:\n\n[[Klick]]\n\n0,015 kWh · 30 Cent, das ist rund ein halber Cent."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-batterie-akku-tab",
     "po-batterie-gross-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Hintereinander oder nebeneinander",
    "text": "**Die Fernbedienung braucht 3 V, die Batterie liefert 1,5 V. Was tun?**\n\n[[Klick]]\n\n| Schaltung | Spannung | hält |\n| 2 Batterien in Serie (Plus an Minus) | [[+]] 3 V | [[+]] gleich lang |\n| 2 Batterien parallel (Plus an Plus) | [[+]] 1,5 V | [[+]] doppelt so lang |\n\n[[Klick]]\n\nEin E-Auto hat zum Beispiel 100 Zellen mit 3,7 V in Serie. Welche Spannung ist das?\n\n~ U = 100 · 3,7 V [[+]] = 370 V\n\n[[Klick]]\n\nWarum leuchtet die Taschenlampe mit alten Batterien schwach, obwohl das Messgerät noch 1,4 V zeigt?\n\n[[Klick]]\n\nDer **Innenwiderstand** ist gewachsen. Sobald Strom fließt, bleibt ein Teil der Spannung in der Batterie."
   },
   {
    "typ": "text",
    "titel": "Wie viel passt in ein Kilogramm?",
    "text": "**Warum fliegen große Flugzeuge noch nicht mit Akkus?**\n\n[[Bild po-dichte]]\n\n[[Klick]]\n\n| | Energie je kg |\n| Blei-Akku | [[+]] rund 35 Wh |\n| Lithium-Ionen-Akku | [[+]] rund 250 Wh |\n| Müsliriegel | [[+]] rund 4700 Wh |\n| Benzin | [[+]] rund 12 000 Wh |\n\n[[Klick]]\n\nBenzin enthält rund 50-mal so viel Energie je Kilogramm wie ein guter Akku. Warum fahren E-Autos trotzdem gut?\n\n[[Klick]]\n\nDer E-Motor nutzt rund 80 bis 90 %, der Benzinmotor nur rund 25 %. Und beim Bremsen lädt der Akku wieder auf."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-batterie-serie-tab",
     "po-batterie-alt-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Die andere Seite",
    "text": "**Akkus machen die Energiewende möglich. Was ist der Preis?** Sammelt zu zweit, dann deckt auf.\n\n| Frage | Antwort |\n| Woher kommen Lithium, Kobalt, Nickel? | [[+]] vor allem Australien, Chile, Kongo, Indonesien; teils unter schlechten Arbeitsbedingungen |\n| Wie viel CO₂ steckt im Bau eines Autoakkus? | [[+]] einige Tonnen, je nach Strommix im Werk |\n| Was passiert danach? | [[+]] zweites Leben als Hausspeicher, dann Recycling |\n| Was kann ich tun? | [[+]] Akku länger nutzen, tauschen statt neues Gerät, nie in den Restmüll (Brandgefahr) |\n\n[[Klick]]\n\n**Stellung nehmen:** Soll jedes Handy so gebaut sein, dass man den Akku selbst tauschen kann? Die EU verlangt ab Februar 2027 leicht austauschbare Akkus in tragbaren Geräten. Nenn ein Argument der Hersteller dagegen und deine Antwort darauf."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Batterie | chemische Energie wird elektrische |\n> | Spannung | hängt von den Stoffen ab |\n> | Ladung in Ah | hängt von der Größe ab |\n> | Energie | E = U · Q: Spannung mal Ladung |\n> | Serie | Spannungen addieren |\n> | parallel | Ladungen addieren |\n\n**Rückblick:** B ist richtig. Woran merkt man es?\n\n[[Klick]]\n\nDer Zinknagel wird mit der Zeit dünner. Die Zitrone dient nur als Lösung, in der Ionen wandern."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-batterie-st-luecke",
     "po-batterie-st-mc"
    ]
   }
  ]
 },
 {
  "id": "v-po-drehmoment",
  "m": 6,
  "v": 1,
  "titel": "Drehmoment, Hebel und Schwerpunkt",
  "beschr": "Warum lange Hebel helfen, wann ein Kran kippt und was einen Doppeldeckerbus auf den Rädern hält. Etwa 45 Minuten.",
  "thema": "Impuls und Drehbewegungen",
  "schritte": [
   {
    "typ": "text",
    "titel": "Die festsitzende Schraube",
    "text": "**Die Radmutter lässt sich nicht lösen. Die Mechanikerin steckt ein langes Rohr auf den Schraubenschlüssel, und es geht. Warum?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | Durch das Rohr wird ihre Kraft größer. |\n| B | Dieselbe Kraft dreht stärker, weil sie weiter außen angreift. |\n| C | Das Rohr macht den Schlüssel schwerer. |\n\nBegründe in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Kraft mal Hebelarm",
    "text": "**Wie stark eine Kraft dreht, hängt von zwei Dingen ab.**\n\n[[Bild po-schluessel]]\n\n[[Klick]]\n\nSie zieht mit 200 N, einmal 0,2 m und einmal 0,6 m von der Schraube entfernt:\n\n~ M₁ = 200 N · 0,2 m [[+]] = 40 N·m\n~ M₂ = 200 N · 0,6 m [[+]] = 120 N·m\n\n[[Klick]]\n\n> ~ M = F · r\n> | Zeichen | Bedeutung | Einheit |\n> | M | Dreh­moment | [M] = 1 N · m |\n> | F | Kraft, senkrecht zum Hebelarm | [F] = 1 N |\n> | r | Hebelarm, Abstand zur Drehachse | [r] = 1 m |\n> **In Worten:** Doppelte Kraft: doppeltes Drehmoment. Doppelter Hebelarm: auch doppeltes Drehmoment.\n\n[[Klick]]\n\nAuf der Mutter steht „110 N·m“. Was heißt das?\n\n[[Klick]]\n\nSo fest soll man sie anziehen, zum Beispiel mit 275 N in 0,4 m Abstand."
   },
   {
    "typ": "text",
    "titel": "Der Kran darf nicht kippen",
    "text": "**Warum kann ein Kran außen weniger heben als innen?** Hebe Lasten und halte ihn im Gleichgewicht.\n\n[[Animation pokran]]\n\n[[Klick]]\n\n| Last | Abstand | Dreh­moment der Last |\n| 2 t (20 kN) | 10 m | [[+]] 200 kN·m |\n| 2 t (20 kN) | 40 m | [[+]] 800 kN·m |\n| 8 t (80 kN) | 10 m | [[+]] 800 kN·m |\n\n[[Klick]]\n\n> **Hebelgesetz:** Im Gleichgewicht sind die Drehmomente links und rechts gleich groß.\n> ~ F₁ · r₁ = F₂ · r₂\n> | Zeichen | Bedeutung | Einheit |\n> | F₁, F₂ | Kraft links, Kraft rechts | [F] = 1 N |\n> | r₁, r₂ | Hebelarm links, rechts | [r] = 1 m |\n> **In Worten:** Wer doppelt so weit außen zieht, braucht nur die halbe Kraft.\n\nDarum hängt am Kran ein Schild: außen 2 t, innen 8 t. Ein breiter Fuß und die Gewichte am Boden gleichen einen Unterschied aus, aber nur bis zu einer Grenze."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-drehmoment-hebel-tab",
     "po-drehmoment-schere-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Wo ist der Schwerpunkt?",
    "text": "**Warum kippt ein Doppeldeckerbus nicht, obwohl er so hoch ist?** Neige den Bus. Wo sitzen die Fahrgäste am besten?\n\n[[Animation pokipp]]\n\n[[Klick]]\n\n| | kippt ab ungefähr |\n| leer | [[+]] 37° |\n| alle oben | [[+]] 30° |\n| alle unten | [[+]] 39° |\n\n[[Klick]]\n\n> Im **Schwerpunkt** kann man sich die ganze Masse vereint denken. Ein Körper steht, solange die **senkrechte Linie** durch den Schwerpunkt die **Standfläche** trifft.\n\n[[Klick]]\n\nWas macht etwas standfest?\n\n[[Klick]]\n\nEin tiefer Schwerpunkt und eine breite Standfläche.\n\n**Mini-Experiment:** Stell dich mit dem Rücken und den Fersen an eine Wand. Heb eine Münze vor deinen Füßen auf, ohne die Knie zu beugen.\n\n[[Klick]]\n\nEs geht nicht: Das Gesäß kann nicht nach hinten ausweichen, der Schwerpunkt wandert vor die Zehen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-drehmoment-stand-ein",
     "po-drehmoment-ruck-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Drehen braucht Drehmoment",
    "text": "**Ein Drehmoment macht für Drehungen, was eine Kraft für geradlinige Bewegungen macht.**\n\n| geradeaus | Drehung |\n| Kraft ändert die Geschwin­digkeit | [[+]] Dreh­moment ändert die Drehgeschwindigkeit |\n| große Masse ist träge | [[+]] Masse weit außen ist besonders träge |\n| Impuls bleibt ohne Kraft erhalten | [[+]] Drehimpuls bleibt ohne Dreh­moment erhalten |\n\n[[Klick]]\n\nWarum trägt eine Seiltänzerin eine lange Stange?\n\n[[Klick]]\n\nDie Masse weit außen macht sie träge gegen das Kippen. Sie gewinnt Zeit, um auszugleichen. Hängen die Enden nach unten, liegt auch der Schwerpunkt tiefer.\n\nMehr dazu: [[Lernpfad: Kreisbewegung und Drehimpuls]]."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Dreh­moment | M = F · r: Kraft mal Hebelarm, in N·m |\n> | Hebelgesetz | F₁ · r₁ = F₂ · r₂: doppelter Hebelarm, halbe Kraft |\n> | langer Hebel | weniger Kraft, mehr Weg |\n> | Schwer­punkt | dort denkt man sich die ganze Masse |\n> | steht sicher | Linie durch den Schwer­punkt trifft die Standfläche |\n\n**Rückblick:** B ist richtig. Ihre Kraft bleibt gleich, nur der Hebelarm wird länger.\n\n**Achtung:** N·m ist hier keine Energie, obwohl 1 J auch 1 N·m ist. Beim Drehmoment stehen Kraft und Hebelarm **senkrecht** aufeinander, bei der Arbeit wirkt die Kraft **entlang** des Wegs."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-drehmoment-st-tab",
     "po-drehmoment-st-mc"
    ]
   }
  ]
 },
 {
  "id": "v-po-medizin",
  "m": 8,
  "v": 1,
  "titel": "Strahlung in der Medizin",
  "beschr": "Röntgen, CT, PET und Strahlentherapie verstehen, mit MRT und Ultraschall vergleichen, Nutzen und Risiko abwägen. Etwa 50 Minuten.",
  "thema": "Strahlung in der Medizin",
  "schritte": [
   {
    "typ": "text",
    "titel": "Hinter der Bleiwand",
    "text": "**Beim Röntgen geht die Assistentin jedes Mal hinter eine Wand. Du bleibst liegen. Ist das nicht ungerecht?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | Für dich ist die Strahlung ungefährlich, für sie nicht. |\n| B | Du bekommst eine kleine Dosis und hast einen Nutzen. Sie hätte jeden Tag viele Dosen ohne Nutzen. |\n| C | Die Wand schützt das Gerät. |\n\nBegründe in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Schatten der Knochen",
    "text": "**Warum sind Knochen am Röntgenbild weiß?** Verstell die Spannung der Röntgenröhre.\n\n[[Animation poroent]]\n\n[[Klick]]\n\nRöntgenstrahlung wird in jedem Stoff geschwächt. Nach einer bestimmten Dicke ist nur mehr die Hälfte da:\n\n| Stoff | halbiert nach rund |\n| Muskel, Wasser | 3 cm |\n| Knochen | [[+]] 1 cm |\n| Blei | [[+]] 0,1 mm |\n\n[[Klick]]\n\nWie viel kommt durch 9 cm Gewebe?\n\n~ 9 cm = 3 · 3 cm\n~ Rest = [[1 | 2]] · [[1 | 2]] · [[1 | 2]] [[+]] = [[1 | 8]] [[+]] ≈ 13 %\n\n[[Klick]]\n\n> Ein **Röntgenbild** ist ein Schattenbild: Wo viel Strahlung ankommt, wird es dunkel. Wo Knochen sie aufhält, bleibt es hell.\n\n| Spannung | Kontrast | Dosis |\n| niedrig | [[+]] groß | [[+]] groß, wenig kommt durch |\n| hoch | [[+]] kleiner | [[+]] kleiner |"
   },
   {
    "typ": "text",
    "titel": "Scheibe für Scheibe",
    "text": "**Auf einem Röntgenbild liegen alle Organe übereinander. Wie sieht man ein einzelnes?**\n\n[[Klick]]\n\nBeim **CT** (Computertomografie) dreht sich die Röhre um den Körper. Aus Hunderten Aufnahmen **berechnet** der Computer Schnittbilder.\n\n[[Klick]]\n\n| Untersuchung | Dosis |\n| Lungenröntgen | 0,02 mSv |\n| Flug nach New York | [[+]] 0,05 mSv |\n| natürliche Strahlung in einem Jahr | [[+]] 4,3 mSv |\n| CT vom Bauch | [[+]] 10 mSv |\n\nWie viele Lungenröntgen ergeben so viel Dosis wie ein Bauch-CT?\n\n~ Anzahl = [[10 | 0,02]] [[+]] = 500"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-medizin-halb-tab",
     "po-medizin-blei-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Strahler im Körper",
    "text": "**Ein Tumor braucht viel Zucker. Wie kann man ihn damit finden?** Starte die Messung und suche die Herde.\n\n[[Animation popet]]\n\n[[Klick]]\n\n| | PET (Positronen-Emissions-Tomografie) |\n| 1 | [[+]] Man spritzt Zucker mit Fluor-18, einem **β⁺-Strahler**. |\n| 2 | [[+]] Das Positron trifft sofort ein Elektron, beide **zerstrahlen**. |\n| 3 | [[+]] Zwei Gammaquanten fliegen **genau entgegen­gesetzt** davon. |\n| 4 | [[+]] Viele solche Linien kreuzen sich im Tumor. |\n\n[[Klick]]\n\nFluor-18 hat eine Halbwertszeit von rund 2 Stunden. Wie viel ist nach 6 Stunden noch da?\n\n~ Rest = [[1 | 2]] · [[1 | 2]] · [[1 | 2]] [[+]] = [[1 | 8]]\n\nWarum nimmt man keinen Stoff mit 30 Jahren?\n\n[[Klick]]\n\nEr würde noch strahlen, wenn die Untersuchung längst vorbei ist."
   },
   {
    "typ": "text",
    "titel": "Heilen mit Strahlung",
    "text": "**Strahlung schädigt Zellen. Wie kann man damit heilen?** Vergleiche die Strahlen.\n\n[[Animation puprot]]\n\n[[Klick]]\n\n| Methode | Besonderheit |\n| Bestrahlung aus vielen Richtungen | [[+]] Im Tumor addiert sich die Dosis, daneben bleibt sie klein. |\n| Protonen und Ionen | [[+]] geben die meiste Energie am Ende ab, in Österreich in Wiener Neustadt (MedAustron) |\n| Strahler im Körper | [[+]] Jod-131 sammelt sich in der Schilddrüse |\n\n[[Klick]]\n\n> Tumorzellen teilen sich oft und reparieren Schäden schlechter als gesunde Zellen. Darum bestrahlt man in **vielen kleinen Portionen**: Gesundes Gewebe kann sich dazwischen erholen."
   },
   {
    "typ": "text",
    "titel": "Bilder ohne ionisierende Strahlung",
    "text": "**Babys im Bauch röntgt man nicht. Was macht man stattdessen?**\n\n| Methode | arbeitet mit | gut für |\n| Ultra­schall | [[+]] Echo von Schallwellen | [[+]] Schwanger­schaft, Herz, Organe |\n| MRT | [[+]] starkes Magnet­feld und Radio­wellen | [[+]] Gehirn, Gelenke, Weichteile |\n\n[[Klick]]\n\nBeim **MRT** richten sich Wasserstoffkerne im Magnetfeld aus. Radiowellen stoßen sie an, und sie senden ein Signal zurück.\n\n[[Klick]]\n\nKeine ionisierende Strahlung. Dafür muss alles Eisen draußen bleiben, und es ist laut."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-medizin-ion-ein",
     "po-medizin-wahl-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Abwägen",
    "text": "**„Ich will ein Ganzkörper-CT, zur Sicherheit, obwohl mir nichts fehlt.“** Was würdest du antworten?\n\n| | Zum Abwägen |\n| Nutzen | [[+]] Vielleicht findet man früh etwas. |\n| Risiko | [[+]] 10 mSv oder mehr; Zufallsbefunde, die harmlos sind, aber Angst und Eingriffe auslösen. |\n| Regel | [[+]] Jede Anwendung braucht einen Nutzen, der größer ist als das Risiko. Und die Dosis soll so klein wie möglich sein. |\n\n[[Klick]]\n\nSchreib eine kurze Antwort, die den Wunsch ernst nimmt und trotzdem ehrlich ist."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Röntgen­bild | Schattenbild, Knochen schwächen mehr |\n> | CT | viele Aufnahmen, Computer rechnet Schnitte, höhere Dosis |\n> | PET | β⁺-Strahler im Körper, zwei Gammaquanten entgegen­gesetzt |\n> | Strahlen­therapie | Dosis im Tumor groß, daneben klein |\n> | MRT, Ultra­schall | ohne ionisierende Strahlung |\n> | Regel | Nutzen größer als Risiko, Dosis so klein wie möglich |\n\n**Rückblick:** B ist richtig. Bei 20 Aufnahmen am Tag kämen für die Assistentin im Jahr Tausende kleine Dosen zusammen."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-medizin-st-zuord",
     "po-medizin-st-mc"
    ]
   }
  ]
 },
 {
  "id": "v-po-teilchen",
  "m": 8,
  "v": 1,
  "titel": "Quarks, Antimaterie und das CERN",
  "beschr": "Protonen aus Quarks bauen, Antimaterie verstehen, den größten Beschleuniger der Welt besuchen und fragen, was das bringt. Etwa 50 Minuten.",
  "thema": "Teilchenphysik und Kosmologie",
  "schritte": [
   {
    "typ": "text",
    "titel": "Was ist wirklich unteilbar?",
    "text": "**Atom heißt „unteilbar“. Dann fand man den Kern, dann Protonen und Neutronen. Geht es noch weiter?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | Protonen sind die kleinsten Teilchen. |\n| B | Protonen bestehen aus noch kleineren Teilchen. |\n| C | Man kann immer weiter teilen, ohne Ende. |\n\nBegründe in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Bau ein Proton",
    "text": "**Aus zwei Sorten Quarks besteht alles, was du angreifen kannst.** Setz drei zusammen.\n\n[[Animation poquark]]\n\n[[Klick]]\n\n| Quark | Ladung |\n| up (u) | +[[2 | 3]] |\n| down (d) | −[[1 | 3]] |\n\n[[Klick]]\n\nWelche drei ergeben die Ladung +1?\n\n~ u + u + d = [[2 | 3]] + [[2 | 3]] − [[1 | 3]] [[+]] = 1\n\nUnd die Ladung 0?\n\n~ u + d + d = [[2 | 3]] − [[1 | 3]] − [[1 | 3]] [[+]] = 0\n\n[[Klick]]\n\n> **Proton** = uud, **Neutron** = udd. Mit dem **Elektron** dazu hat man alle Bausteine der Atome."
   },
   {
    "typ": "text",
    "titel": "Warum sieht man nie ein einzelnes Quark?",
    "text": "**Zieht man zwei Magnete auseinander, wird die Kraft kleiner. Bei Quarks ist es anders.**\n\n[[Klick]]\n\nDie **starke Kraft** hält sie zusammen wie ein Gummiband: Sie lässt beim Ziehen nicht nach.\n\n[[Klick]]\n\nZieht man stärker, steckt irgendwann sehr viel Energie im „Band“.\n\n[[Klick]]\n\nDann entstehen daraus neue Quarks (E = m · c²). Am Ende hat man wieder nur Paare und Dreiergruppen.\n\n[[Klick]]\n\nÜberraschend: Die drei Quarks haben zusammen nur rund 1 % der Masse des Protons. Woher kommt der Rest?\n\n[[Klick]]\n\nAus der Bewegungs- und Bindungsenergie im Inneren. Deine Masse ist also fast nur Energie!"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-teilchen-ladung-tab",
     "po-teilchen-beta-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Jedes Teilchen hat ein Spiegelbild",
    "text": "**Antimaterie klingt nach Film. In der Klinik verwendet man sie jeden Tag.**\n\n| Teilchen | Anti­teilchen |\n| Elektron, −1 | [[+]] Positron, +1 |\n| Proton, +1 | [[+]] Antiproton, −1 |\n\n[[Klick]]\n\nTreffen sich Teilchen und Antiteilchen, **zerstrahlen** sie: Ihre ganze Masse wird Energie.\n\n[[Klick]]\n\n1 g Antimaterie und 1 g Materie:\n\n~ m = 0,002 kg\n~ c = 3 · 10⁸ m/s\n~ E = m · c² [[+]] = 0,002 · 9 · 10¹⁶ J [[+]] = 1,8 · 10¹⁴ J\n\n[[Klick]]\n\n> ~ E = m · c²\n> | Zeichen | Bedeutung | Einheit |\n> | E | Energie | [E] = 1 J |\n> | m | Masse | [m] = 1 kg |\n> | c | Licht­geschwin­digkeit | [c] = 1 m/s |\n> **In Worten:** Doppelte Masse, doppelte Energie. Schon wenig Masse entspricht sehr viel Energie, weil c² so groß ist.\n\nDas entspricht rund 50 Millionen kWh. Gefährlich?\n\n[[Klick]]\n\nAlle Antimaterie, die das CERN je erzeugt hat, wiegt zusammen nur Milliardstel Gramm."
   },
   {
    "typ": "text",
    "titel": "Das größte Mikroskop der Welt",
    "text": "**Um Kleines zu sehen, braucht man Großes.** Warum baut man einen Ring mit 27 km?\n\n[[Animation puring]]\n\n[[Klick]]\n\n| | Im Beschleu­niger |\n| 1 | [[+]] Magnete halten Protonen im Kreis, elektrische Felder beschleu­nigen sie. |\n| 2 | [[+]] Zwei Strahlen stoßen fast mit Licht­geschwin­digkeit zusammen. |\n| 3 | [[+]] Aus der Energie entstehen neue Teilchen. |\n| 4 | [[+]] Detektoren, groß wie Häuser, messen die Spuren. |\n\n[[Klick]]\n\nWarum ein so großer Ring?\n\n[[Klick]]\n\nJe größer der Ring, desto sanfter die Kurve. Mehr Energie heißt außerdem kleinere Wellenlänge, und damit sieht man feinere Strukturen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-teilchen-wer-zuord",
     "po-teilchen-neutrino-tab"
    ]
   },
   {
    "typ": "text",
    "titel": "Was bringt das?",
    "text": "**Österreich zahlt jedes Jahr Millionen Euro an das CERN. 2009 wollte der Wissenschaftsminister aussteigen, nach Protesten blieb Österreich doch dabei.** War das richtig?\n\n| dafür | dagegen |\n| [[+]] Wissen, woraus die Welt besteht | [[+]] kein direkter Nutzen im Alltag |\n| [[+]] das World Wide Web wurde 1989 am CERN erfunden | [[+]] Geld fehlt anderswo, etwa in der Medizin |\n| [[+]] Beschleu­niger und Detektoren für die Krebstherapie | [[+]] hoher Stromverbrauch |\n| [[+]] Ausbildung junger Forscherinnen und Forscher | |\n\n[[Klick]]\n\nSchreib als Abgeordnete oder Abgeordneter ein Statement von vier Sätzen. Verwende mindestens ein Gegenargument und entkräfte es."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Quarks | u (+2/3) und d (−1/3) |\n> | Proton, Neutron | uud, udd |\n> | starke Kraft | hält Quarks zusammen, lässt beim Ziehen nicht nach |\n> | Anti­teilchen | gleiche Masse, entgegengesetzte Ladung |\n> | Zerstrahlung | E = m · c²: aus wenig Masse wird sehr viel Energie |\n> | Beschleu­niger | Energie wird zu neuen Teilchen |\n\n**Rückblick:** Nach heutigem Wissen ist B richtig. Ob Quarks selbst aus etwas bestehen?\n\n[[Klick]]\n\nMan hat bisher nichts gefunden. Ausschließen kann man es nicht."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-teilchen-st-luecke",
     "po-teilchen-st-mc"
    ]
   }
  ]
 },
 {
  "id": "v-po-standardmodell",
  "m": 8,
  "v": 1,
  "titel": "Das Standardmodell der Teilchenphysik",
  "beschr": "Zwölf Bausteine in drei Familien, Kräfte durch Austausch, Higgs, und was noch niemand erklären kann. Etwa 50 Minuten.",
  "thema": "Teilchenphysik und Kosmologie",
  "schritte": [
   {
    "typ": "text",
    "titel": "Der Baukasten der Welt",
    "text": "**Die Chemie hat über hundert Elemente. Wie viele Arten von Bausteinen kennt die Teilchenphysik?** Schätz!\n\n| | Meine Schätzung |\n| A | drei |\n| B | zwölf, dazu einige Kraftteilchen |\n| C | mehrere Hundert |\n\n[[Klick]]\n\n[[Bild po-standard]]"
   },
   {
    "typ": "text",
    "titel": "Drei Familien",
    "text": "**Was ist das Muster in der Tabelle?**\n\n[[Klick]]\n\n| Familie | 1. | 2. | 3. |\n| Quark, +2/3 | up | charm | top |\n| Quark, −1/3 | down | strange | bottom |\n| Lepton, −1 | Elektron | Myon | Tau |\n| Neutrino, 0 | [[+]] ν (e) | [[+]] ν (μ) | [[+]] ν (τ) |\n\n[[Klick]]\n\nWoraus besteht die normale Materie?\n\n[[Klick]]\n\nNur aus der ersten Familie: u, d und Elektron.\n\nUnd die anderen?\n\n[[Klick]]\n\nSie sind schwerer und zerfallen in Sekundenbruchteilen. Myonen entstehen zum Beispiel, wenn kosmische Strahlung auf die Atmosphäre trifft. Rund eines fliegt jede Sekunde durch deine Hand.\n\n[[Klick]]\n\n> **Leptonen** („leichte“) spüren die starke Kraft nicht. **Quarks** spüren alle Kräfte."
   },
   {
    "typ": "text",
    "titel": "Kräfte durch Austausch",
    "text": "**Zwei Kinder auf Skateboards werfen einander einen schweren Ball zu. Was passiert?**\n\n[[Klick]]\n\nSie rollen auseinander. Der Ball überträgt eine Kraft.\n\n[[Klick]]\n\nIn der Teilchenphysik übertragen **Austauschteilchen** die Kräfte:\n\n| Kraft | Teilchen | Beispiel |\n| stark | Gluon | [[+]] hält Quarks und Kerne zusammen |\n| elektro­magnetisch | Photon | [[+]] Atome, Licht, Chemie |\n| schwach | W und Z | [[+]] Betazerfall, Fusion in der Sonne |\n| Gravi­tation | (Graviton, nie gefunden) | [[+]] Planeten, Galaxien |\n\n[[Klick]]\n\nDer Ballvergleich erklärt Abstoßung. Was erklärt er schlecht?\n\n[[Klick]]\n\nDie Anziehung. Jedes Bild hat Grenzen."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-standardmodell-kraft-zuord",
     "po-standardmodell-art-ein"
    ]
   },
   {
    "typ": "text",
    "titel": "Energie wird zu Masse",
    "text": "**Zwei Elektronen stoßen zusammen, heraus kommt etwas 200-mal so Schweres. Wie geht das?** Erhöhe die Energie.\n\n[[Animation pocrash]]\n\n[[Klick]]\n\n| Energie | kann entstehen |\n| 0,3 GeV | [[+]] Myon und Antimyon |\n| 92 GeV | [[+]] Z-Teilchen |\n| 250 GeV | [[+]] Higgs-Teilchen (zusammen mit einem Z) |\n| 350 GeV | [[+]] top und Antitop |\n\n[[Klick]]\n\n> Aus Bewegungsenergie kann Masse werden: E = m · c². **In Worten:** Für ein doppelt so schweres Teilchen braucht man doppelt so viel Energie. Darum gibt man die Masse von Teilchen in **GeV** an. Ein Proton hat rund 1 GeV.\n\n[[Klick]]\n\nWarum entsteht nie ein einzelnes Myon, sondern immer ein Paar?\n\n[[Klick]]\n\nDie Ladung muss erhalten bleiben. Vorher war sie −1 + 1 = 0."
   },
   {
    "typ": "text",
    "titel": "Das Higgs-Teilchen",
    "text": "**1964 vorhergesagt, 2012 gefunden. Warum war es so wichtig?**\n\n[[Klick]]\n\nDas **Higgs-Feld** erfüllt den ganzen Raum. Teilchen, die es spüren, haben Masse.\n\n[[Klick]]\n\nWie jemand, der durch tiefen Schnee geht: Wer stark einsinkt, ist träge. Das Photon spürt es nicht und hat keine Masse.\n\n[[Klick]]\n\n| Jahr | Was geschah? |\n| 1964 | Peter Higgs, François Englert und andere sagen es voraus. |\n| 2012 | [[+]] Am LHC wird ein Teilchen mit 125 GeV entdeckt. |\n| 2013 | [[+]] Nobelpreis für Higgs und Englert |\n\nWie lange lebt es?\n\n[[Klick]]\n\nRund 10⁻²² Sekunden. Man sieht nur, was von ihm übrig bleibt, und erkennt es an der Summe der Energien."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-standardmodell-masse-tab",
     "po-standardmodell-erhalt-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Was das Modell nicht kann",
    "text": "**Das Standardmodell hat jeden Test bestanden. Trotzdem ist es nicht fertig.**\n\n| offene Frage | Stand |\n| Gravi­tation | [[+]] kommt im Modell gar nicht vor |\n| dunkle Materie | [[+]] kein bekanntes Teilchen passt |\n| Warum gibt es mehr Materie als Antimaterie? | [[+]] bisher nicht erklärt |\n| Masse der Neutrinos | [[+]] im ursprünglichen Modell null, gemessen nicht null |\n| Warum genau drei Familien? | [[+]] unbekannt |\n\n[[Klick]]\n\n**Zum Diskutieren:** Ist eine Theorie, die nicht alles erklärt, falsch? Vergleiche mit Newtons Gesetzen."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Bausteine | 6 Quarks, 6 Leptonen, in 3 Familien |\n> | normale Materie | nur u, d, Elektron |\n> | Kräfte | stark (Gluon), elektro­magnetisch (Photon), schwach (W, Z) |\n> | Higgs | gibt Teilchen Masse, entdeckt 2012 |\n> | E = m · c² | aus Energie entstehen Paare von Teilchen |\n> | offen | Gravi­tation, dunkle Materie, Antimaterie |\n\n**Rückblick:** B ist richtig, dazu kommen zu jedem Baustein das Antiteilchen und das Higgs."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-standardmodell-st-luecke",
     "po-standardmodell-st-mc"
    ]
   }
  ]
 },
 {
  "id": "v-po-urknall",
  "m": 8,
  "v": 1,
  "titel": "Der Urknall und die Geschichte des Weltalls",
  "beschr": "Galaxien vermessen, das Alter des Weltalls selbst berechnen, drei Belege für den Urknall und was noch unbekannt ist. Etwa 50 Minuten.",
  "thema": "Teilchenphysik und Kosmologie",
  "schritte": [
   {
    "typ": "text",
    "titel": "Wo war der Urknall?",
    "text": "**„Der Urknall war eine Explosion irgendwo im leeren Weltall.“ Stimmt das?** Was glaubst du?\n\n| | Meine Vermu­tung |\n| A | Ja, und man kann den Ort noch finden. |\n| B | Nein, der Raum selbst hat sich ausgedehnt. Es war überall. |\n| C | Ja, aber der Ort ist von uns zu weit weg. |\n\nBegründe in einem Satz."
   },
   {
    "typ": "text",
    "titel": "Der Teig geht auf",
    "text": "**Jede Rosine sieht alle anderen davonlaufen. Welche ist die Mitte?**\n\n[[Animation hefeteig]]\n\n[[Klick]]\n\n| Frage | Beobach­tung |\n| Welche Rosine entfernt sich schneller? | [[+]] die weiter entfernte |\n| Bewegen sich die Rosinen durch den Teig? | [[+]] nein, der Teig dehnt sich |\n| Gibt es eine Mitte? | [[+]] Jede Rosine sieht dasselbe. |\n\nWo hinkt der Vergleich?\n\n[[Klick]]\n\nDer Teig hat einen Rand und dehnt sich in die Küche aus. Das Weltall dehnt sich nicht in etwas hinein."
   },
   {
    "typ": "text",
    "titel": "Messstation: Galaxien",
    "text": "**Woran erkennt man, wie schnell eine Galaxie davonläuft?** Wähle Galaxien und trage sie ins Diagramm ein.\n\n[[Animation pohubble]]\n\n[[Klick]]\n\n| Entfer­nung | Flucht­geschwin­dig­keit |\n| 100 Mio. Lichtjahre | 2100 km/s |\n| 200 Mio. Lichtjahre | [[+]] 4200 km/s |\n| 1000 Mio. Lichtjahre | [[+]] 21 000 km/s |\n\n[[Klick]]\n\n> **Hubble-Lemaître-Gesetz:**\n> ~ v = H · d\n> | Zeichen | Bedeutung | Einheit |\n> | v | Flucht­geschwin­dig­keit | [v] = 1 km/s |\n> | H | Hubble-Zahl, rund 21 | km/s je Mio. Lichtjahre |\n> | d | Entfer­nung | [d] = 1 Mio. Lichtjahre |\n> **In Worten:** Eine doppelt so weit entfernte Galaxie entfernt sich doppelt so schnell.\n\n[[Klick]]\n\nDie Linien im Licht ferner Galaxien sind nach Rot verschoben: Das Licht wurde unterwegs **mit dem Raum gedehnt**."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-urknall-hub-tab",
     "po-urknall-mitte-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Den Film zurückspulen",
    "text": "**Wenn heute alles auseinanderläuft, war früher alles näher beisammen. Wann war der Anfang?**\n\n[[Klick]]\n\nEine Galaxie ist 1 Million Lichtjahre entfernt und läuft mit 21 km/s davon. Licht braucht für diese Strecke 1 Million Jahre, es ist aber viel schneller:\n\n~ Verhältnis = [[300 000 km/s | 21 km/s]] [[+]] ≈ 14 000\n\nDie Galaxie brauchte also 14 000-mal so lang wie das Licht:\n\n~ t ≈ 14 000 · 1 Mio. Jahre [[+]] = 14 Milliarden Jahre\n\n[[Klick]]\n\nGenaue Messungen ergeben **13,8 Milliarden Jahre**. So einfach gerechnet passt es erstaunlich gut.\n\n[[Klick]]\n\nDie Ausdehnung war nicht immer gleich schnell, die Effekte gleichen sich zufällig fast aus."
   },
   {
    "typ": "text",
    "titel": "Drei Beweisstücke",
    "text": "**Niemand war dabei. Warum sind sich die Forschenden trotzdem so sicher?**\n\n| Spur | Was sie zeigt |\n| Galaxien­flucht | [[+]] Der Raum dehnt sich aus. |\n| Hinter­grund­strahlung | [[+]] Aus allen Richtungen kommt Mikrowellenstrahlung mit 2,7 K, das „Nachglühen“ aus der Zeit 380 000 Jahre nach dem Anfang. |\n| Wasser­stoff und Helium | [[+]] Überall rund 75 % Wasser­stoff und 25 % Helium, genau wie für die ersten Minuten berechnet. |\n\n[[Klick]]\n\nDie Hintergrundstrahlung wurde 1965 durch **Zufall** entdeckt: Penzias und Wilson hielten das Rauschen in ihrer Antenne zuerst für die Folge von Taubendreck."
   },
   {
    "typ": "text",
    "titel": "13,8 Milliarden Jahre in einer Minute",
    "text": "**Was kam zuerst: Atome, Sterne oder Licht, das frei fliegen kann?** Reise durch die Zeit.\n\n[[Animation pozeit]]\n\n[[Klick]]\n\n| Zeit | Was geschah |\n| rund 1 Hunderttausendstel Sekunde | [[+]] Quarks verbinden sich zu Protonen und Neutronen |\n| 3 Minuten | [[+]] die ersten Heliumkerne |\n| 380 000 Jahre | [[+]] Atome entstehen, das Weltall wird durchsichtig |\n| rund 200 Mio. Jahre | [[+]] die ersten Sterne |\n| 9,2 Mrd. Jahre | [[+]] Sonne und Erde |\n| 13,8 Mrd. Jahre | [[+]] heute |\n\n[[Klick]]\n\nKohlenstoff, Sauerstoff und Eisen entstanden erst später im Inneren von Sternen.\n\n[[Klick]]\n\nDu bestehst also zum Teil aus Sternenstaub."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-urknall-kalender-tab",
     "po-urknall-blick-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Was wir nicht wissen",
    "text": "**95 % des Weltalls sind unbekannt.**\n\n[[Bild po-inhalt]]\n\n| | Warum glaubt man daran? |\n| dunkle Materie | [[+]] Galaxien drehen sich so schnell, dass sie ohne zusätzliche Masse auseinanderfliegen würden. |\n| dunkle Energie | [[+]] Die Ausdehnung wird schneller statt langsamer. |\n\n[[Klick]]\n\n**Was war vor dem Urknall?**\n\n[[Klick]]\n\nEhrliche Antwort: Das weiß niemand. Vielleicht hat die Frage keinen Sinn, weil auch die Zeit damals begann.\n\n**Diskutiert:** Kann jemand an einen Schöpfer glauben und den Urknall für richtig halten? Georges Lemaître, der die Idee hatte, war katholischer Priester und Physiker."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | | Merke |\n> | Ausdehnung | Der Raum dehnt sich, es gibt keine Mitte. |\n> | Hubble-Lemaître | v = H · d: doppelt so weit, doppelt so schnell |\n> | Alter | 13,8 Milliarden Jahre |\n> | Belege | Galaxien­flucht, Hinter­grund­strahlung (2,7 K), 75 % H und 25 % He |\n> | Inhalt | 5 % normale Materie, 27 % dunkle Materie, 68 % dunkle Energie |\n\n**Rückblick:** B ist richtig. Auch dort, wo du gerade sitzt, war der Urknall."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-urknall-st-zuord",
     "po-urknall-st-mc"
    ]
   }
  ]
 },
 {
  "id": "v-po-forschung",
  "m": 8,
  "v": 1,
  "titel": "Physik heute: aktuelle Forschung",
  "beschr": "Fremde Planeten, zitternder Raum, Quanten aus Österreich und Fusion, und wie man Forschungsmeldungen prüft. Etwa 50 Minuten.",
  "thema": "Physik heute",
  "schritte": [
   {
    "typ": "text",
    "titel": "Alles schon entdeckt?",
    "text": "**1874 fragte ein Schüler namens Max Planck einen Professor, ob er Physik studieren soll. Der riet ab: Es sei fast alles erforscht.** Was wäre heute der richtige Rat?\n\n| | Meine Meinung |\n| A | Der Professor hätte heute recht. |\n| B | Es gibt mehr offene Fragen denn je. |\n| C | Nur die Technik macht noch Fortschritte. |\n\n[[Klick]]\n\nPlanck studierte trotzdem.\n\n[[Klick]]\n\n26 Jahre später begründete er die Quantenphysik."
   },
   {
    "typ": "text",
    "titel": "Messstation: fremde Planeten",
    "text": "**Einen Planeten bei einem anderen Stern sieht man nicht. Wie findet man ihn trotzdem?** Lass Planeten verschiedener Größe vorbeiziehen.\n\n[[Animation potransit]]\n\n[[Klick]]\n\n| Planet | Stern wird dunkler um |\n| wie Jupiter (1/10 des Sterns) | [[+]] 1 % |\n| halb so groß | [[+]] 0,25 % |\n| wie die Erde (1/100 des Sterns) | [[+]] 0,01 % |\n\nWarum nur ein Viertel bei halbem Durchmesser?\n\n[[Klick]]\n\nEs kommt auf die verdeckte **Fläche** an: 0,5 · 0,5 = 0,25.\n\n[[Klick]]\n\n> **Transitmethode:** Zieht ein Planet vor seinem Stern vorbei, wird der Stern regelmäßig ein wenig dunkler.\n\nDer erste Planet bei einem sonnenähnlichen Stern wurde 1995 gefunden. Heute kennt man über **6000**. Auf einigen sucht das James-Webb-Teleskop nach Wasserdampf und anderen Gasen in der Atmosphäre."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1",
    "aufgaben": [
     "po-forschung-transit-tab",
     "po-forschung-dreimal-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Wellen im Raum",
    "text": "**2015 zitterten zwei Detektoren in den USA für eine Fünftelsekunde. Was war geschehen?**\n\n[[Bild po-ligo]]\n\n[[Klick]]\n\n| | Was steckt dahinter? |\n| Ursache | [[+]] Vor 1,3 Milliarden Jahren verschmolzen zwei Schwarze Löcher. |\n| Wirkung | [[+]] Gravita­tions­wellen: Der Raum selbst wird gestreckt und gestaucht. |\n| gemessen | [[+]] 4 km lange Arme änderten ihre Länge um weniger als ein Hundertstel eines Protons. |\n| vorhergesagt | [[+]] von Albert Einstein, rund 100 Jahre vorher |\n\n[[Klick]]\n\nWarum zwei Detektoren, 3000 km voneinander entfernt?\n\n[[Klick]]\n\nEin Lastwagen erschüttert nur einen. Eine Welle aus dem All trifft beide, mit wenigen Millisekunden Abstand."
   },
   {
    "typ": "text",
    "titel": "Quanten aus Österreich",
    "text": "**2022 bekam Anton Zeilinger aus Ried im Innkreis den Nobelpreis für Physik. Wofür?**\n\n[[Klick]]\n\nFür Experimente mit **verschränkten** Teilchen: Zwei Photonen gehören zusammen, auch wenn sie weit voneinander entfernt sind. Misst man das eine, steht fest, was man beim anderen finden wird.\n\n[[Klick]]\n\n| Technik | Idee | Stand |\n| Quanten­krypto­grafie | [[+]] Abhören verändert die Teilchen und fällt auf | [[+]] erste Strecken in Betrieb |\n| Quanten­computer | [[+]] Qubits können 0 und 1 überlagern | [[+]] kleine Rechner, auch aus Innsbruck, mit vielen Fehlern |\n| Quanten­sensoren | [[+]] extrem genaue Uhren und Messgeräte | [[+]] teils schon im Einsatz |\n\n[[Klick]]\n\nKann man mit Verschränkung schneller als Licht telefonieren?\n\n[[Klick]]\n\nNein. Jede Seite sieht für sich nur Zufall. Erst beim Vergleich, und der braucht ein normales Signal, erkennt man den Zusammenhang."
   },
   {
    "typ": "text",
    "titel": "Die Sonne auf die Erde holen",
    "text": "**Dezember 2022, Kalifornien: Erstmals lieferte eine Kernfusion mehr Energie, als die Laser hineingesteckt hatten. Problem gelöst?**\n\n| | Energie |\n| Laserlicht auf die Kapsel | 2 MJ |\n| durch Fusion frei geworden | [[+]] 3 MJ |\n| Strom für die Laser | [[+]] rund 300 MJ |\n\n[[Klick]]\n\nWie viel Prozent des Stroms kamen zurück?\n\n~ Anteil = [[3 | 300]] [[+]] = 0,01 [[+]] = 1 %\n\n[[Klick]]\n\nBeide Aussagen sind richtig: „Durchbruch!“ und „Noch weit vom Kraftwerk entfernt.“ Welche würdest du als Schlagzeile nehmen, und warum?"
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2",
    "aufgaben": [
     "po-forschung-stand-ein",
     "po-forschung-werbung-mc"
    ]
   },
   {
    "typ": "text",
    "titel": "Forschung oder Unsinn?",
    "text": "**Jeden Tag gibt es neue Meldungen. Welche kannst du ernst nehmen?**\n\n[[Animation pumeldung]]\n\n[[Klick]]\n\n**Euer Auftrag:** Sucht zu zweit eine aktuelle Meldung aus der Physik (ORF Science, Universität Linz, CERN, ESA). Macht einen Steckbrief:\n\n| Frage | Eure Antwort |\n| Was ist neu? | in zwei Sätzen |\n| Wer hat es herausgefunden, und wo steht es? | Fachzeitschrift, Institut |\n| Wie wurde gemessen? | |\n| Was ist noch unsicher? | |\n| Wofür könnte es gut sein? | |\n\nStellt ihn in zwei Minuten vor."
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Gebiet | Idee |\n> | Exoplaneten | Stern wird beim Vorbeiziehen etwas dunkler |\n> | Gravita­tions­wellen | Raum wird gestreckt und gestaucht, seit 2015 messbar |\n> | Quantentechnik | Verschränkung und Überlagerung nutzen |\n> | Kernfusion | 2022 erstmals mehr als Laserenergie, noch kein Kraftwerk |\n> | gute Quelle | sagt, wer, wie und wie unsicher |\n\n**Rückblick:** B ist richtig. Welche offene Frage würdest **du** gerne beantworten?"
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "po-forschung-st-zuord",
     "po-forschung-st-mc"
    ]
   }
  ]
 }
]
