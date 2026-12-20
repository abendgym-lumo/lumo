/* Fertige Lernpfade (Vorlagen) für Mathematik. Nicht von Hand ändern: erzeugt von tools/mathe_pfade_gen.py */
[
 {
  "id": "v-m6-aenderungsraten",
  "m": 6,
  "v": 3,
  "neu": "Fassung 3: Einstiegsfragen, Formeln als echte Brüche, Tabellen und Graphen zu Sekante und Tangente.",
  "titel": "Änderungsraten",
  "beschr": "Von der absoluten und relativen Änderung über die mittlere Änderungsrate (Sekante) zur momentanen Änderungsrate (Tangente). Etwa 60 Minuten.",
  "schritte": [
   {
    "typ": "text",
    "titel": "Worum geht es?",
    "text": "Dein Monatsticket wird teurer, am Vormittag wird es wärmer, ein Auto wird schneller. Überall ändert sich etwas. **Aber wie beschreibt man, wie stark?**\n\nIn diesem Lernpfad lernst du vier Antworten auf diese Frage kennen:\n1. Um wie viel hat sich etwas geändert? (absolute Änderung)\n2. Um wie viel Prozent? (relative Änderung)\n3. Wie stark im Durchschnitt, zum Beispiel pro Stunde? (mittlere Änderungsrate)\n4. Wie stark genau jetzt, in diesem Augenblick? (momentane Änderungsrate)\n\nDie momentane Änderungsrate ist die Grundidee der Differentialrechnung. Am Ende prüfst du mit einem Selbsttest im Maturaformat, ob du alles verstanden hast."
   },
   {
    "typ": "text",
    "titel": "Absolute und relative Änderung",
    "text": "Ein Monatsticket kostete bisher 40 €. Jetzt kostet es 50 €.\n\n**Frage 1: Um wie viel Euro ist das Ticket teurer geworden?**\n50 € − 40 € = 10 €\nDas ist die **absolute Änderung**: neuer Wert − alter Wert. Sie hat dieselbe Einheit wie die Größe selbst, hier Euro.\n\n**Frage 2: Um wie viel Prozent ist das Ticket teurer geworden?**\nDazu vergleichst du die 10 € mit dem alten Preis: [[10 € | 40 €]] = 0,25 = 25 %\nDas ist die **relative Änderung**: [[neuer Wert − alter Wert | alter Wert]]\nSie hat keine Einheit, meist gibt man sie in Prozent an.\n\n**Warum braucht man beide?** 10 € mehr sind bei einem Ticket um 40 € viel. Bei einer Jahreskarte um 400 € wären es nur [[10 € | 400 €]] = 2,5 %. Die relative Änderung macht Änderungen vergleichbar.\n\n**Und umgekehrt?** Das Ticket wird wieder billiger, von 50 € auf 40 €.\n\n| | vorher | nachher | absolute Änderung | relative Änderung |\n| teurer | 40 € | 50 € | +10 € | [[10 | 40]] = +25 % |\n| billiger | 50 € | 40 € | −10 € | [[−10 | 50]] = −20 % |\n\nDas Minus zeigt die Abnahme. **Aber warum −20 % und nicht −25 %?** Jetzt ist 50 € der Anfangswert. Geteilt wird immer durch den Anfangswert."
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
    "text": "An einem Frühlingstag wird jede Stunde die Temperatur gemessen:\n\n| Uhrzeit | 8 Uhr | 9 Uhr | 10 Uhr | 11 Uhr | 12 Uhr |\n| Temperatur in °C | 10 | 11 | 12 | 15 | 18 |\n\n**Frage: Wie schnell ist es zwischen 8 und 12 Uhr wärmer geworden?**\n„8 °C wärmer“ ist die absolute Änderung. Sie sagt aber nicht, wie schnell das ging: in 4 Stunden oder in 4 Tagen? Darum teilst du durch die vergangene Zeit:\n[[18 °C − 10 °C | 12 h − 8 h]] = [[8 °C | 4 h]] = 2 °C pro Stunde\n\n[[Grafik 1]]\n\n**Was heißt „im Mittel“?** In der Tabelle und im Graphen siehst du: Bis 10 Uhr wurde es nur langsam wärmer, danach schnell. Die mittlere Änderungsrate tut so, als wäre es gleichmäßig gegangen. Das zeigt die rote Gerade, die Sekante.\n\n**Allgemein:** Die mittlere Änderungsrate einer Funktion f im Intervall [a; b] ist\n[[f(b) − f(a) | b − a]]\nDieser Bruch heißt **Differenzenquotient**. Die Einheit ist immer „Einheit von f pro Einheit von x“, hier °C pro Stunde.\n\n[[Grafik 2]]\n\nAm Graphen ist die mittlere Änderungsrate die **Steigung der Sekante** durch die Punkte (a | f(a)) und (b | f(b)).",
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
       }
      ],
      "unter": "Blau: gemessene Temperatur. Rot: Sekante durch (8 | 10) und (12 | 18). Sie steigt gleichmäßig um 2 °C pro Stunde."
     },
     {
      "x": "x",
      "y": "f(x)",
      "xmin": 0,
      "xmax": 6,
      "xstep": 1,
      "ymin": 0,
      "ymax": 10,
      "ystep": 1,
      "kurven": [
       {
        "name": "f",
        "f": "0.25*x^2+1"
       },
       {
        "name": "Sekante",
        "f": "1.5*x-0.25",
        "von": 0.3,
        "bis": 6
       },
       {
        "p": [
         [
          1,
          1.25
         ],
         [
          5,
          1.25
         ],
         [
          5,
          7.25
         ]
        ]
       }
      ],
      "marken": [
       {
        "x": 1,
        "y": 1.25,
        "t": "(a | f(a))",
        "pos": "ol"
       },
       {
        "x": 5,
        "y": 7.25,
        "t": "(b | f(b))",
        "pos": "r"
       },
       {
        "x": 3,
        "y": 1.25,
        "t": "b − a",
        "pos": "u",
        "punkt": false
       },
       {
        "x": 5,
        "y": 4.25,
        "t": "f(b) − f(a)",
        "pos": "r",
        "punkt": false
       }
      ],
      "unter": "Die rote Sekante verbindet die Punkte (a | f(a)) und (b | f(b)). Das grüne Steigungsdreieck zeigt den Nenner b − a und den Zähler f(b) − f(a)."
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
     "m6-ae-einheit"
    ]
   },
   {
    "typ": "text",
    "titel": "Momentane Änderungsrate (Differentialquotient)",
    "text": "Ein Auto fährt auf der Autobahn in 2 Stunden 180 km. Im Mittel sind das [[180 km | 2 h]] = 90 km/h.\n\n**Frage: Was zeigt der Tacho genau jetzt, in dem Moment, in dem du hinschaust?**\nVielleicht 130 km/h, vielleicht 60 km/h im Baustellenbereich. Die mittlere Änderungsrate beschreibt einen ganzen Zeitraum. Der Tacho zeigt die Änderungsrate in einem Augenblick: die **momentane Änderungsrate**.\n\n**Wie rechnet man sie aus?** Mach das Intervall [a; b] immer kleiner, b rückt also immer näher an a heran. Die Sekante dreht sich dabei und wird am Ende zur **Tangente** an der Stelle a.\n\n[[Grafik 1]]\n\nFür f(x) = x² und a = 3 ergeben sich diese Sekantensteigungen [[f(b) − f(3) | b − 3]]:\n\n| b | 5 | 4 | 3,1 | 3,01 |\n| Steigung der Sekante | 8 | 7 | 6,1 | 6,01 |\n\nDie Werte nähern sich 6. Die Tangente an der Stelle 3 hat also die Steigung 6.\n\nDie Steigung der Tangente heißt momentane Änderungsrate oder **Differentialquotient**. Man schreibt f′(a), gesprochen „f Strich von a“. Hier ist f′(3) = 6.\n\nMit der Ableitungsregel geht es schneller: f′(x) = 2x, also f′(3) = 2 · 3 = 6.",
    "graphs": [
     {
      "x": "x",
      "y": "f(x)",
      "xmin": 0,
      "xmax": 6,
      "xstep": 1,
      "ymin": 0,
      "ymax": 30,
      "ystep": 5,
      "kurven": [
       {
        "name": "f",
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
      "unter": "Blau: f(x) = x². Rot gestrichelt: Sekante durch (3 | 9) und (5 | 25). Grün gepunktet: Sekante durch (3 | 9) und (4 | 16). Lila: Tangente an der Stelle 3. Je näher b an 3 rückt, desto mehr gleicht die Sekante der Tangente."
     }
    ]
   },
   {
    "typ": "aufgaben",
    "titel": "Übung 3: momentane Änderungsrate",
    "aufgaben": [
     "m-d-steigung",
     "m6-d-geschw",
     "m6-ae-mittel-momentan",
     "m6-d-deuten"
    ]
   },
   {
    "typ": "text",
    "titel": "Das Wichtigste auf einen Blick",
    "text": "| Begriff | Formel | Frage | Am Graphen |\n| absolute Änderung | f(b) − f(a) | Um wie viel? | Höhenunterschied |\n| relative Änderung | [[f(b) − f(a) | f(a)]] | Um wie viel Prozent? | |\n| mittlere Änderungsrate (Differenzenquotient) | [[f(b) − f(a) | b − a]] | Wie stark im Mittel, z. B. pro Stunde? | Steigung der Sekante |\n| momentane Änderungsrate (Differentialquotient) | f′(a) | Wie stark genau jetzt? | Steigung der Tangente |\n\nDie absolute Änderung hat die Einheit von f, die relative Änderung hat keine Einheit (meist in %). Beide Änderungsraten haben die Einheit „f pro x“, zum Beispiel °C pro Stunde.\n\n**Tipp für die Matura:** Achte auf die Formulierung. „Um wie viel“ heißt absolute Änderung, „um wie viel Prozent“ heißt relative Änderung, „pro Stunde“ oder „pro Jahr“ heißt Änderungsrate, „zum Zeitpunkt“ heißt momentane Änderungsrate."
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
 }
]
