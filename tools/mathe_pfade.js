/* Fertige Lernpfade (Vorlagen) für Mathematik. Nicht von Hand ändern: erzeugt von tools/mathe_pfade_gen.py */
[
 {
  "id": "v-m6-aenderungsraten",
  "m": 6,
  "v": 5,
  "neu": "Fassung 5: Wichtige Ergebnisse stehen in farbigen Merkboxen, Diagramme am PC neben dem Text. Übungen fragen Zwischenschritte ab (f(a), f(b), Δx, Δf), neue Aufgabe mit negativer Änderungsrate.",
  "titel": "Änderungsraten",
  "beschr": "Von der absoluten und relativen Änderung über die mittlere Änderungsrate (Sekante) zur momentanen Änderungsrate (Tangente, Grenzwert). Etwa 75 Minuten.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Worum geht es?",
    "text": "Dein Monatsticket wird teurer, am Vormittag wird es wärmer, ein Auto wird schneller. Überall ändert sich etwas. **Aber wie beschreibt man, wie stark?**\n\nIn diesem Lernpfad lernst du vier Antworten auf diese Frage kennen:\n1. Um wie viel hat sich etwas geändert? (absolute Änderung)\n2. Um wie viel Prozent? (relative Änderung)\n3. Wie stark im Durchschnitt, zum Beispiel pro Stunde? (mittlere Änderungsrate)\n4. Wie stark genau jetzt, in diesem Augenblick? (momentane Änderungsrate)\n\nDie momentane Änderungsrate ist die Grundidee der Differenzialrechnung. Am Ende prüfst du mit einem Selbsttest im Maturaformat, ob du alles verstanden hast."
   },
   {
    "typ": "text",
    "titel": "Absolute und relative Änderung",
    "text": "Ein Monatsticket kostete bisher 40 €. Jetzt kostet es 50 €.\n\n**Frage 1: Um wie viel Euro ist das Ticket teurer geworden?**\n50 € − 40 € = 10 €\nDas ist die **absolute Änderung**. Sie hat dieselbe Einheit wie die Größe selbst, hier Euro.\n\n**Frage 2: Um wie viel Prozent ist das Ticket teurer geworden?**\nDazu vergleichst du die 10 € mit dem alten Preis: [[10 € | 40 €]] = 0,25 = 25 %\nDas ist die **relative Änderung**. Sie hat keine Einheit, meist gibt man sie in Prozent an.\n\n> **Absolute Änderung** = neuer Wert − alter Wert   (Einheit wie die Größe, z. B. €)\n> **Relative Änderung** = [[neuer Wert − alter Wert | alter Wert]]   (ohne Einheit, meist in %)\n\n**Warum braucht man beide?** 10 € mehr sind bei einem Ticket um 40 € viel. Bei einer Jahreskarte um 400 € wären es nur [[10 € | 400 €]] = 2,5 %. Die relative Änderung macht Änderungen vergleichbar.\n\n**Und umgekehrt?** Das Ticket wird wieder billiger, von 50 € auf 40 €.\n\n| | vorher | nachher | absolute Änderung | relative Änderung |\n| teurer | 40 € | 50 € | +10 € | [[10 | 40]] = +25 % |\n| billiger | 50 € | 40 € | −10 € | [[−10 | 50]] = −20 % |\n\nDas Minus zeigt die Abnahme. **Aber warum −20 % und nicht −25 %?** Jetzt ist 50 € der Anfangswert. Geteilt wird immer durch den Anfangswert."
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: absolut und relativ",
    "aufgaben": [
     "m6-ae-absolut",
     "m6-ae-relativ",
     "m6-ae-luecke"
    ]
   },
   {
    "typ": "text",
    "titel": "Mittlere Änderungsrate (Differenzenquotient)",
    "text": "An einem Frühlingstag wird jede Stunde die Temperatur gemessen:\n\n| Uhrzeit | 8 Uhr | 9 Uhr | 10 Uhr | 11 Uhr | 12 Uhr |\n| Temperatur in °C | 10 | 11 | 12 | 15 | 18 |\n\n**Frage: Wie schnell ist es zwischen 8 und 12 Uhr wärmer geworden?**\n„8 °C wärmer“ ist die absolute Änderung. Sie sagt aber nicht, wie schnell das ging: in 4 Stunden oder in 4 Tagen? Darum teilst du durch die vergangene Zeit:\n[[18 °C − 10 °C | 12 h − 8 h]] = [[8 °C | 4 h]] = 2 °C pro Stunde\n\n[[Grafik 1]]\n\n**Was heißt „im Mittel“?** In der Tabelle und im Graphen siehst du: Bis 10 Uhr wurde es nur langsam wärmer, danach schnell. Die mittlere Änderungsrate tut so, als wäre es gleichmäßig gegangen. Das zeigt die rote Gerade, die **Sekante**. Ihre Steigung liest du am grünen Steigungsdreieck ab: [[8 °C | 4 h]] = 2 °C pro Stunde.\n\n**Allgemein:** Beschreibt eine Funktion f die Temperatur, dann ist a = 8 der Anfang und b = 12 das Ende des Zeitintervalls. In unserem Beispiel: [[f(12) − f(8) | 12 − 8]] = [[18 − 10 | 4]] = 2\n\n> **Mittlere Änderungsrate (Differenzenquotient)** von f im Intervall [a; b]:\n> [[f(b) − f(a) | b − a]]\n> Am Graphen: die **Steigung der Sekante** durch (a | f(a)) und (b | f(b)). Einheit: „Einheit von f pro Einheit von x“, hier °C pro Stunde.",
    "graphs": [
     {
      "x": "Uhrzeit",
      "y": "T in °C",
      "xmin": 7,
      "xmax": 13,
      "xstep": 1,
      "ymin": 8,
      "ymax": 20,
      "ystep": 2,
      "kurven": [
       {
        "p": [
         [
          8,
          10
         ],
         [
          9,
          11
         ],
         [
          10,
          12
         ],
         [
          11,
          15
         ],
         [
          12,
          18
         ]
        ],
        "punkte": true
       },
       {
        "name": "Sekante",
        "p": [
         [
          7.5,
          9
         ],
         [
          12.5,
          19
         ]
        ]
       },
       {
        "p": [
         [
          8,
          10
         ],
         [
          12,
          10
         ],
         [
          12,
          18
         ]
        ]
       }
      ],
      "marken": [
       {
        "x": 8,
        "y": 10,
        "t": "(8 | 10)",
        "pos": "ol"
       },
       {
        "x": 12,
        "y": 18,
        "t": "(12 | 18)",
        "pos": "ol"
       },
       {
        "x": 10,
        "y": 10,
        "t": "4 h",
        "pos": "u",
        "punkt": false
       },
       {
        "x": 12,
        "y": 14,
        "t": "8 °C",
        "pos": "r",
        "punkt": false
       }
      ],
      "unter": "Blau: gemessene Temperatur. Rot: Sekante durch (8 | 10) und (12 | 18). Grün: Steigungsdreieck, 4 h nach rechts und 8 °C nach oben. Die Sekante steigt gleichmäßig um 2 °C pro Stunde."
     }
    ]
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: mittlere Änderungsrate",
    "aufgaben": [
     "m6-ae-tabelle",
     "m6-d-mittlere",
     "m6-ae-sekante",
     "m6-ae-abkuehlen",
     "m6-ae-einheit"
    ]
   },
   {
    "typ": "text",
    "titel": "Momentane Änderungsrate: Wie schnell genau jetzt?",
    "text": "Ein Auto fährt auf der Autobahn in 2 Stunden 180 km. Im Mittel sind das [[180 km | 2 h]] = 90 km/h.\n\n**Frage: Was zeigt der Tacho genau jetzt, in dem Moment, in dem du hinschaust?**\nVielleicht 130 km/h, vielleicht 60 km/h im Baustellenbereich. Die 90 km/h sind eine mittlere Geschwindigkeit für zwei Stunden. Der Tacho zeigt die Geschwindigkeit in einem Augenblick: die **momentane Geschwindigkeit**.\n\n**Kann man die ausrechnen?** Wir schauen uns ein Auto an, das an der Ampel losfährt und dabei immer schneller wird. Gemessen wird der Weg s, den es nach t Sekunden zurückgelegt hat:\n\n| t in s | 0 | 1 | 2 | 3 | 4 | 5 |\n| s in m | 0 | 1 | 4 | 9 | 16 | 25 |\n\nDer Weg ist also s(t) = t².\n\n[[Grafik 1]]\n\n**Wie schnell ist das Auto genau 3 Sekunden nach dem Start?**\nEin erster Versuch ist die mittlere Geschwindigkeit zwischen 3 s und 5 s:\n[[s(5) − s(3) | 5 − 3]] = [[25 m − 9 m | 5 s − 3 s]] = [[16 m | 2 s]] = 8 m/s\nDas ist aber ein Durchschnitt über 2 Sekunden, und das Auto wird in dieser Zeit immer schneller. Genau bei 3 s ist es also langsamer als 8 m/s.\n\n**Idee:** Mach das Zeitintervall immer kürzer, also [3; 4], [3; 3,5], [3; 3,1] … Dann wird die mittlere Geschwindigkeit der momentanen immer ähnlicher. Im nächsten Schritt probierst du das selbst aus.",
    "graphs": [
     {
      "x": "t in s",
      "y": "s in m",
      "xmin": 0,
      "xmax": 6,
      "xstep": 1,
      "ymin": 0,
      "ymax": 36,
      "ystep": 4,
      "kurven": [
       {
        "name": "s",
        "f": "x^2"
       }
      ],
      "sekante": {
       "a": 3,
       "b": 5,
       "von": 0,
       "bis": 6,
       "schritt": 0.1,
       "var": "t",
       "fn": "s",
       "ex": "s",
       "ey": "m",
       "er": "m/s",
       "was": "Mittlere Geschwindigkeit im Zeitintervall"
      },
      "unter": "Blau: der Weg s(t) = t². Rot: die Sekante von A nach B. Zieh den orangen Punkt B nach links und rechts: Sekante, Steigungsdreieck und mittlere Geschwindigkeit ändern sich mit."
     }
    ]
   },
   {
    "typ": "aufgaben",
    "titel": "Übung: Sekante verschieben",
    "aufgaben": [
     "m6-ae-sek-tab",
     "m6-ae-tacho"
    ]
   },
   {
    "typ": "text",
    "titel": "Vom Mittelwert zum Augenblick: der Grenzwert",
    "text": "In der Tabelle hast du gesehen: Je kürzer das Zeitintervall, desto näher liegt die mittlere Geschwindigkeit bei 6 m/s.\n\n| Zeitintervall | [3; 5] | [3; 4] | [3; 3,1] | [3; 3,01] | [3; 3,001] |\n| mittlere Geschwindigkeit in m/s | 8 | 7 | 6,1 | 6,01 | 6,001 |\n\nGenau 3 Sekunden nach dem Start fährt das Auto also mit **6 m/s**. Das sind 6 · 3,6 = 21,6 km/h. Das zeigt der Tacho in diesem Augenblick.\n\n[[Grafik 1]]\n\n**Frage: Warum setzt man nicht einfach b = 3 ein?**\nDann wäre das Zeitintervall 0 Sekunden lang: [[s(3) − s(3) | 3 − 3]] = [[0 | 0]]. Durch 0 kann man nicht dividieren. Darum lässt man b nur immer näher an 3 heranrücken, ohne dass b gleich 3 wird. Man sagt: b **strebt gegen** 3, kurz b → 3. Die Zahl, der die Ergebnisse dabei immer näher kommen, heißt **Grenzwert** oder **Limes** (lateinisch für Grenze):\n\nv(3) = [[lim b → 3]] [[s(b) − s(3) | b − 3]] = 6 m/s\n\nGelesen: „Limes für b gegen 3 von s(b) minus s(3) durch b minus 3“.\n\n**Und am Graphen?** Rückt B immer näher an A heran, dreht sich die Sekante und wird zur **Tangente** im Punkt (3 | 9). Die momentane Geschwindigkeit ist die Steigung dieser Tangente.\n\n**Das geht bei jeder Funktion.** Für eine Funktion f an der Stelle a heißt dieser Grenzwert **Differenzialquotient** oder **momentane Änderungsrate**. Man schreibt f′(a), gesprochen „f Strich von a“.\n\n> **Momentane Änderungsrate (Differenzialquotient)** von f an der Stelle a:\n> f′(a) = [[lim b → a]] [[f(b) − f(a) | b − a]]\n> Am Graphen: die **Steigung der Tangente** im Punkt (a | f(a)).\n\nIn der Formelsammlung zur Matura steht dasselbe mit anderen Buchstaben, einmal mit x₁ statt b und einmal mit der Intervalllänge Δx:\nf′(x) = [[lim x₁ → x]] [[f(x₁) − f(x) | x₁ − x]]     oder     f′(x) = [[lim Δx → 0]] [[f(x + Δx) − f(x) | Δx]]\nManche Bücher schreiben „Differentialquotient“ mit t. Beides ist richtig.\n\n**Was bedeutet f′(a) im Kontext?** Beim Auto ist s′(3) = 6. Das heißt: Genau 3 Sekunden nach dem Start fährt das Auto mit 6 m/s. Die Einheit ist wie bei der mittleren Änderungsrate „Einheit von f pro Einheit von x“, hier Meter pro Sekunde.\n\n**Geht das auch schneller?** Jedes Mal mit immer kürzeren Intervallen zu rechnen, ist mühsam. Mit den **Ableitungsregeln** bekommst du f′(a) in einer Zeile. Die lernst du im [[Lernpfad: Ableitungsregeln]].",
    "graphs": [
     {
      "x": "t in s",
      "y": "s in m",
      "xmin": 0,
      "xmax": 6,
      "xstep": 1,
      "ymin": 0,
      "ymax": 30,
      "ystep": 5,
      "kurven": [
       {
        "name": "s",
        "f": "x^2",
        "von": 0,
        "bis": 5.4
       },
       {
        "f": "8*x-15",
        "von": 2,
        "bis": 5.5
       },
       {
        "f": "7*x-12",
        "von": 2,
        "bis": 5.7
       },
       {
        "f": "6*x-9",
        "von": 1.5,
        "bis": 6
       }
      ],
      "marken": [
       {
        "x": 3,
        "y": 9,
        "t": "(3 | 9)",
        "pos": "r"
       },
       {
        "x": 5,
        "y": 25,
        "punkt": true
       },
       {
        "x": 4,
        "y": 16,
        "punkt": true
       }
      ],
      "unter": "Blau: s(t) = t². Rot gestrichelt: Sekante von 3 s bis 5 s (Steigung 8). Grün gepunktet: Sekante von 3 s bis 4 s (Steigung 7). Lila: Tangente bei t = 3 (Steigung 6). Je näher b an 3 rückt, desto mehr gleicht die Sekante der Tangente."
     }
    ]
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 3: momentane Änderungsrate",
    "aufgaben": [
     "m6-ae-tangente-ablesen",
     "m6-ae-fall",
     "m6-ae-limes",
     "m6-ae-mittel-momentan",
     "m6-d-deuten"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Begriff | Formel | Frage | Am Graphen |\n> | absolute Änderung | f(b) − f(a) | Um wie viel? | Höhenunterschied |\n> | relative Änderung | [[f(b) − f(a) | f(a)]] | Um wie viel Prozent? | |\n> | mittlere Änderungsrate (Differenzenquotient) | [[f(b) − f(a) | b − a]] | Wie stark im Mittel, z. B. pro Stunde? | Steigung der Sekante |\n> | momentane Änderungsrate (Differenzialquotient) | f′(a) = [[lim b → a]] [[f(b) − f(a) | b − a]] | Wie stark genau jetzt? | Steigung der Tangente |\n\nDie absolute Änderung hat die Einheit von f, die relative Änderung hat keine Einheit (meist in %). Beide Änderungsraten haben die Einheit „f pro x“, zum Beispiel °C pro Stunde oder m pro s.\n\n**Tipp für die Matura:** Achte auf die Formulierung. „Um wie viel“ heißt absolute Änderung, „um wie viel Prozent“ heißt relative Änderung, „pro Stunde“ oder „pro Jahr“ heißt Änderungsrate, „zum Zeitpunkt“ heißt momentane Änderungsrate.\n\n**Wie geht es weiter?** Wie man f′(a) schnell berechnet, zeigt der [[Lernpfad: Ableitungsregeln]]."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "m6-ae-zuord",
     "m6-ae-2aus5",
     "m6-ae-bevoelkerung"
    ]
   }
  ]
 },
 {
  "id": "v-m6-ableitungsregeln",
  "m": 6,
  "v": 2,
  "neu": "Fassung 2: Ableitungsfunktion und alle Regeln in farbigen Merkboxen, gut lesbares Steigungsdreieck, in den Übungen rechnen die Studierenden die Steigung selbst und tragen Zwischenschritte ein.",
  "titel": "Ableitungsregeln",
  "beschr": "Von der Ableitungsfunktion zu den Regeln für Potenzen, Faktoren, Konstanten und Summen. Mit Auto, fallendem Stein und senkrechtem Wurf. Etwa 60 Minuten.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Worum geht es?",
    "text": "Im [[Lernpfad: Änderungsraten]] hast du ausgerechnet, wie schnell das Auto an der Ampel 3 Sekunden nach dem Start fährt: 6 m/s. Dafür hast du die Sekante immer näher an die Tangente geschoben.\n\n**Frage: Und wie schnell fährt es nach 4 Sekunden? Nach 10 Sekunden? Musst du jedes Mal von vorne anfangen?**\n\nZum Glück nicht. In diesem Lernpfad findest du heraus:\n1. Die Ableitung ist selbst eine Funktion: die **Ableitungsfunktion** f′.\n2. Für Potenzen wie x², x³ oder x⁵ gibt es eine einfache Regel.\n3. Mit drei weiteren Regeln leitest du jede Polynomfunktion in einer Zeile ab.\n\nAm Ende weißt du zum Beispiel sofort, wie schnell ein fallender Stein nach 2 Sekunden ist."
   },
   {
    "typ": "text",
    "titel": "Die Ableitungsfunktion",
    "text": "**Frage: Wie schnell ist das Auto 1, 2, 3, 4 und 5 Sekunden nach dem Start?**\n\nDas Auto fährt wieder an der Ampel los, sein Weg ist s(t) = t² (s in Metern, t in Sekunden). Die Geschwindigkeit in einem Augenblick ist die Steigung der Tangente. Zieh den Punkt P entlang der Kurve. Lumo zeichnet die Tangente und rechnet ihre Steigung aus.\n\n[[Grafik 1]]\n\nDie Steigung liest du am grünen Steigungsdreieck ab: Es geht Δt Sekunden nach rechts und Δs Meter nach oben. Die Geschwindigkeit ist [[Δs | Δt]], zum Beispiel bei t = 2: [[8 m | 2 s]] = 4 m/s.\n\n**Was fällt dir auf?** Je später, desto steiler die Tangente und desto schneller das Auto. Zu jedem Zeitpunkt t gehört genau eine Geschwindigkeit. Die Geschwindigkeit ist also selbst eine Funktion von t: v(t) = s′(t)\n\n> **Ableitungsfunktion:** f′ gibt für jede Stelle x die Steigung der Tangente an, also die momentane Änderungsrate von f.\n> Ist s(t) ein Weg, dann ist s′(t) = v(t) die Geschwindigkeit.\n\nDas Berechnen von f′ heißt **Ableiten** oder **Differenzieren**, f′ heißt kurz die **Ableitung**.\n\nIm nächsten Schritt suchst du mit dem Werkzeug die Formel für v(t). Danach machst du dasselbe für x³.",
    "graphs": [
     {
      "x": "t in s",
      "y": "s in m",
      "xmin": 0,
      "xmax": 6,
      "xstep": 1,
      "ymin": 0,
      "ymax": 36,
      "ystep": 4,
      "kurven": [
       {
        "name": "s",
        "f": "x^2"
       }
      ],
      "sekante": {
       "modus": "tangente",
       "b": 3,
       "von": 0,
       "bis": 5,
       "schritt": 0.1,
       "var": "t",
       "fn": "s",
       "ab": "v",
       "bn": "t",
       "ex": "s",
       "ey": "m",
       "er": "m/s",
       "was": "Momentane Geschwindigkeit"
      },
      "unter": "Blau: der Weg s(t) = t². Lila: die Tangente im Punkt P. Grün: das Steigungsdreieck mit Δt (nach rechts) und Δs (nach oben). Zieh P entlang der Kurve."
     }
    ]
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 1: Muster entdecken",
    "aufgaben": [
     "m6-ar-tan-tab",
     "m6-ar-muster",
     "m6-ar-tan-x3",
     "m6-ar-muster3"
    ]
   },
   {
    "typ": "text",
    "titel": "Die Potenzregel",
    "text": "In der Übung hast du zwei Muster gefunden:\n\n| f(x) | x² | x³ |\n| f′(x) | 2 · x | 3 · x² |\n\n**Frage: Was ist dann wohl die Ableitung von x⁴?**\nSchau genau hin: Die Hochzahl wandert als Faktor nach vorne, und die neue Hochzahl ist um 1 kleiner. Also ist (x⁴)′ = 4 · x³.\n\n> **Potenzregel:** f(x) = xⁿ   →   f′(x) = n · xⁿ⁻¹\n> Hochzahl als Faktor nach vorne, neue Hochzahl um 1 kleiner. Beispiel: (x⁴)′ = 4x³\n\n[[Grafik 1]]\n\nIm Bild siehst du f und f′ gemeinsam. Die rote Kurve zeigt an jeder Stelle, wie steil die blaue ist.\n\nIn der Formelsammlung zur Matura heißt die Hochzahl q statt n. Die Regel gilt dort auch für Hochzahlen wie −1 oder ½.\n\n| f(x) | x⁵ | x¹⁰ | x² | x |\n| f′(x) | 5x⁴ | 10x⁹ | 2x | 1 |\n\n**Und warum ist (x)′ = 1?** x ist x¹. Nach der Regel ergibt das 1 · x⁰ = 1. Das passt: Die Gerade y = x hat überall die Steigung 1.",
    "graphs": [
     {
      "x": "x",
      "y": "y",
      "xmin": -2.5,
      "xmax": 2.5,
      "xstep": 0.5,
      "ymin": -16,
      "ymax": 20,
      "ystep": 4,
      "kurven": [
       {
        "name": "f",
        "f": "x^3",
        "von": -2.5,
        "bis": 2.5,
        "at": 170
       },
       {
        "name": "f′",
        "f": "3*x^2",
        "von": -2.55,
        "bis": 2.55,
        "at": 185
       },
       {
        "f": "3*x-2",
        "von": -0.3,
        "bis": 2.4,
        "farbe": "#7d3c98",
        "strich": "7 5"
       }
      ],
      "marken": [
       {
        "x": 1,
        "y": 1,
        "t": "",
        "pos": "r"
       },
       {
        "x": 1,
        "y": 3,
        "t": "f′(1) = 3",
        "pos": "ol"
       },
       {
        "x": 2,
        "y": 12,
        "t": "f′(2) = 12",
        "pos": "l"
       }
      ],
      "unter": "Blau: f(x) = x³. Rot gestrichelt: die Ableitung f′(x) = 3x². Lila: die Tangente an f bei x = 1, sie hat die Steigung 3 = f′(1). Wo f steil ist, ist f′ groß. Bei x = 0 ist die Tangente an f waagrecht, dort ist f′(0) = 0."
     }
    ]
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 2: Potenzregel",
    "aufgaben": [
     "m6-ar-potenz-luecke",
     "m6-ar-x3-wert",
     "m-d-steigung"
    ]
   },
   {
    "typ": "text",
    "titel": "Faktoren und Konstanten",
    "text": "**Frage: Wie schnell ist ein fallender Stein nach 2 Sekunden?**\nEin Stein fällt von einer Brücke. Nach t Sekunden ist er s(t) = 5 · t² Meter tief gefallen (mit g = 10 m/s²). Im Lernpfad Änderungsraten hast du das mit immer kürzeren Intervallen bestimmt: 20 m/s. Jetzt geht es in einer Zeile:\n\nv(t) = s′(t) = 5 · 2t = 10t, also v(2) = 10 · 2 = 20 m/s\n\n[[Grafik 1]]\n\nDer Faktor 5 bleibt beim Ableiten einfach stehen.\n\n> **Faktorregel:** g(x) = k · f(x)   →   g′(x) = k · f′(x)\n> Ein Faktor bleibt beim Ableiten stehen. Beispiel: (5t²)′ = 5 · 2t = 10t\n\nAus der Physik kennst du das Ergebnis: v = g · t = 10 · t.\n\n**Frage: Was ändert sich, wenn ein Auto 10 m weiter vorne startet?**\nAuto A fährt an der Ampel los: s(t) = t². Auto B startet zur gleichen Zeit 10 m weiter vorne: s(t) = t² + 10. Auto B ist immer 10 m voraus. Ist es deshalb auch schneller?\n\n[[Grafik 2]]\n\nNein. Der Graph von B ist nur um 10 nach oben verschoben. Die Tangenten bei t = 3 sind parallel, beide Autos fahren gerade 6 m/s.\n\n> **Konstante:** f(x) = k   →   f′(x) = 0\n> Eine Zahl ohne x fällt beim Ableiten weg. Am Graphen: Die waagrechte Gerade y = k hat überall die Steigung 0.",
    "graphs": [
     {
      "x": "t in s",
      "y": "s in m",
      "xmin": 0,
      "xmax": 3.5,
      "xstep": 0.5,
      "ymin": 0,
      "ymax": 60,
      "ystep": 10,
      "kurven": [
       {
        "name": "s",
        "f": "5*x^2",
        "bis": 3.4
       }
      ],
      "sekante": {
       "modus": "tangente",
       "b": 2,
       "von": 0,
       "bis": 2.5,
       "schritt": 0.1,
       "var": "t",
       "fn": "s",
       "ab": "v",
       "bn": "t",
       "ex": "s",
       "ey": "m",
       "er": "m/s",
       "was": "Geschwindigkeit des Steins"
      },
      "unter": "Blau: der Fallweg s(t) = 5 · t². Zieh P und vergleiche mit v(t) = 10t: bei t = 1 sind es 10 m/s, bei t = 2 sind es 20 m/s."
     },
     {
      "x": "t in s",
      "y": "s in m",
      "xmin": 0,
      "xmax": 5,
      "xstep": 1,
      "ymin": 0,
      "ymax": 36,
      "ystep": 4,
      "kurven": [
       {
        "name": "A",
        "f": "x^2",
        "farbe": "#1f4e9e",
        "strich": ""
       },
       {
        "name": "B",
        "f": "x^2+10",
        "bis": 5,
        "farbe": "#c0392b",
        "strich": ""
       },
       {
        "f": "6*x-9",
        "von": 1.5,
        "bis": 5,
        "farbe": "#7d3c98",
        "strich": "7 5"
       },
       {
        "f": "6*x+1",
        "von": 0,
        "bis": 5,
        "farbe": "#7d3c98",
        "strich": "7 5"
       }
      ],
      "marken": [
       {
        "x": 3,
        "y": 9,
        "t": "(3 | 9)",
        "pos": "r"
       },
       {
        "x": 3,
        "y": 19,
        "t": "(3 | 19)",
        "pos": "ol"
       }
      ],
      "unter": "Blau: Auto A mit s(t) = t². Rot: Auto B mit s(t) = t² + 10, startet 10 m weiter vorne. Lila: die Tangenten bei t = 3. Sie sind parallel, beide haben die Steigung 6."
     }
    ]
   },
   {
    "typ": "text",
    "titel": "Die Summenregel",
    "text": "**Frage: Ein Auto fährt mit 5 m/s über die Haltelinie, als die Ampel grün wird, und gibt dann Gas. Wie schnell ist es nach 3 Sekunden?**\nSein Weg setzt sich aus zwei Teilen zusammen: 5 · t vom gleichmäßigen Fahren und t² vom Gasgeben.\ns(t) = 5t + t²\n[[Grafik 1]]\n\nJeder Teil wird für sich abgeleitet, dann wird addiert:\nv(t) = s′(t) = 5 + 2t, also v(3) = 5 + 6 = 11 m/s\n\n> **Summenregel:** h(x) = f(x) ± g(x)   →   h′(x) = f′(x) ± g′(x)\n> Jeder Teil wird für sich abgeleitet, auch bei Differenzen. Beispiel: (5t + t²)′ = 5 + 2t\n\n**Alle Regeln zusammen.** Jetzt kannst du jede Polynomfunktion ableiten, Teil für Teil:\nf(x) = 2x³ − 4x² + 3x − 7\n\n| Teil | 2x³ | − 4x² | + 3x | − 7 |\n| Ableitung | 2 · 3x² = 6x² | − 4 · 2x = − 8x | + 3 | 0 |\n\nf′(x) = 6x² − 8x + 3\n\n**Tipp:** Erst die Potenzregel anwenden, dann mit dem Faktor davor multiplizieren. Zahlen ohne x fallen weg.",
    "graphs": [
     {
      "x": "t in s",
      "y": "s in m",
      "xmin": 0,
      "xmax": 5,
      "xstep": 1,
      "ymin": 0,
      "ymax": 50,
      "ystep": 5,
      "kurven": [
       {
        "name": "s",
        "f": "5*x+x^2"
       }
      ],
      "sekante": {
       "modus": "tangente",
       "b": 1,
       "von": 0,
       "bis": 4,
       "schritt": 0.1,
       "var": "t",
       "fn": "s",
       "ab": "v",
       "bn": "t",
       "ex": "s",
       "ey": "m",
       "er": "m/s",
       "was": "Momentane Geschwindigkeit"
      },
      "unter": "Blau: s(t) = 5t + t². Zieh P auf t = 3 und vergleiche mit der Rechnung: v(3) = 11 m/s."
     }
    ]
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 3: Regeln anwenden",
    "aufgaben": [
     "m6-ar-faktor-fall",
     "m6-ar-konstante",
     "m6-ar-summe",
     "m-d-ableitung",
     "m6-d-zuord",
     "m6-d-potenz"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "> | Regel | Funktion | Ableitung | Beispiel |\n> | Potenzregel | f(x) = xⁿ | f′(x) = n · xⁿ⁻¹ | (x⁵)′ = 5x⁴ |\n> | Konstante | f(x) = k | f′(x) = 0 | (7)′ = 0 |\n> | Faktorregel | g(x) = k · f(x) | g′(x) = k · f′(x) | (5t²)′ = 10t |\n> | Summenregel | h(x) = f(x) ± g(x) | h′(x) = f′(x) ± g′(x) | (5t + t²)′ = 5 + 2t |\n\nDie Ableitung f′ gibt an jeder Stelle die Steigung der Tangente an, also die momentane Änderungsrate. Ist s(t) ein Weg, dann ist s′(t) = v(t) die Geschwindigkeit.\n\n**Tipp für die Matura:** Die Regeln stehen in der Formelsammlung, die Potenzregel mit q statt n. Wichtig ist, dass du sie sicher anwendest: Hochzahl nach vorne, Hochzahl um 1 kleiner, Faktoren bleiben stehen, Zahlen ohne x fallen weg.\n\n**Wie geht es weiter?** Mit der Ableitung findest du heraus, wo ein Graph steigt oder fällt und wo er seinen höchsten oder tiefsten Punkt hat."
   },
   {
    "typ": "aufgaben",
    "titel": "Selbsttest",
    "aufgaben": [
     "m6-ar-st-2aus5",
     "m6-ar-st-wurf",
     "m6-d-geschw"
    ]
   }
  ]
 }
]
