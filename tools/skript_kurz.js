/* Kürzungen und Standbilder für den Druck (tools/skript.js).
   Das Skriptum entsteht immer aus dem aktuellen Text des Lernpfads. Hier steht nur, was auf Papier wegbleibt:
     'Text'            genau dieser Text entfällt
     '¶Anfang'         der Absatz, der so beginnt, entfällt
     ['alt','neu']     wird ersetzt (sparsam verwenden: neu wird bei Änderungen am Lernpfad nicht mitgezogen)
   Schlüssel = id der Vorlage. Nach Änderungen an Lernpfaden meldet tools/skript_pruef.js Stellen, die es nicht mehr gibt. */
const SK_KURZ = {
  'v-m2-zehner': ['¶**Überblick:**', '¶[[Bild eh-kette]]'],
  'v-m2-potenzen': [
    ['** Stell in der Animation zuerst m = 3 und n = 3 ein, dann m = 2 und n = 5. Kürze und schau, was übrig bleibt.', '** Kürze wieder und schau, was übrig bleibt.']
  ],
  'v-m4-ex-halbwert': [
    ['In der Animation kannst du den Faktor a und den Startpunkt t₀ einstellen. Starte mit dem Beispiel „Abnahme“. **Wie lange', '**Wie lange']
  ],
  'v-m4-ex-grundlagen': [
    ['In der Animation kannst du c und a verändern. Starte mit dem Beispiel „Wachstum“. **Wie sieht', '**Wie sieht']
  ],
  'v-m3-lf-kd': [
    ['In der Animation kannst du k und d verändern. Starte mit dem Beispiel „steigend“. **Was passiert', '**Was passiert']
  ],
  'v-m3-qg-extra': [
    'Klick dich durch:'
  ],
  'v-m3-qg-faelle': [
    '¶Schau zuerst zu: Der Knopf setzt'
  ],
  'v-m5-grundbegriffe': [
    ' Würfle 10-mal, dann 100-mal, dann 1 000-mal und beobachte die Kurve unten.'
  ],
  'v-m5-vektoren3d': [
    '¶**Probier es aus:** Schick die Fliege',
    ' Der Knopf in der Animation zeigt die beiden Dreiecke nacheinander.'
  ],
  'v-m5-mehrstufig': [
    '¶**Klick dich Zug für Zug durch ein Spiel:**',
    '¶**Klick dich Zug für Zug durch Toms Spiel:**'
  ],
  'v-m8-trigonometrie': [
    '**Schieb an α.** ',
    ['**Schieb an a und an b.** Was ändert sich am Graphen, was', '**Was bewirken a und b?** Was ändert sich am Graphen, was']
  ],
  'v-m6-ableitungsregeln': [
    ' Zieh den Punkt P entlang der Kurve. Lumo zeichnet die Tangente und rechnet ihre Steigung aus.',
    '¶Im nächsten Schritt suchst du mit dem Werkzeug',
    ['**Und beim Sinus?** Zieh P und vergleiche die Steigung von sin mit dem Wert der roten Kurve an derselben Stelle.', '**Und beim Sinus?** Vergleiche die Steigung von sin mit dem Wert der roten Kurve an derselben Stelle.']
  ],
  'v-m6-ableitung-anwenden': [
    ['**Zieh P auf t = 2. Wie steil ist die Tangente dort?**', '**Wie steil ist die Tangente an der Stelle t = 2?**'],
    ['Wähl in der Animation x² − 4x. Für welche x liegt', 'Beispiel f(x) = x² − 4x: Für welche x liegt'],
    [' **Stell den Regler auf k = 24.**', ' Im Bild ist k = 24.'],
    ' Wähl in der Animation x² − 4x und prüfe es.',
    '¶Vergrößere den Schritt Δt'
  ],
  'v-m6-graphisch-ableiten': [
    ['Zeichne den Graphen von f′ selbst, mit Maus, Stift oder Finger: zuerst für f(x) = −x² + 4x, dann für x³ − 3x. Die Hilfen zeigen die waagrechten Tangenten und wo f steigt oder fällt. „Vergleichen“ zeigt den richtigen Graphen und eine Rückmeldung.', 'Zeichne den Graphen von f′ selbst.'],
    ['Probier auch f(x) = x³. **Wo', 'Beispiel f(x) = x³: **Wo'],
    ' Zieh den Regler für die Höhe am Start:'
  ],
  'v-m6-kurvendiskussion': [
    ['Drück ▶ Abspielen: Ein Stück', 'Ein Stück'],
    ' Probier es in der Animation mit dem Knopf x³ aus.',
    '¶Mit den Reglern änderst du die Funktion',
    'Probier es in der Animation auf der vorigen Folie aus: Mit „x³ − 3x“ fährt das Auto genau diese Straße.',
    ['Zieh P entlang der Kurve. Die Steigung', 'Die Steigung'],
    ' Mit „E″ einblenden“ siehst du den Graphen von E″ in der Animation: blau über, orange unter der t-Achse.'
  ],
  'v-m6-zufallsvariable': [
    ' Das zeigt dir eine Simulation, die tausendmal in Sekunden würfelt.',
    ' Würfle 10-mal, dann 100-mal, dann 1000-mal.'
  ],
  'v-m6-erwartungswert': [
    ' Drehe beide je 100-mal und vergleiche die Kurven ganz unten.'
  ],
  'v-m6-funktionen-aufsuchen': [
    ['Unter dem Graphen steht die Gleichung mit den eingestellten Zahlen. Der Punkt wird **genau dann** grün, wenn die Gleichung stimmt. Darum muss man', 'Der Punkt liegt **genau dann** auf dem Graphen, wenn die Gleichung stimmt. Darum muss man']
  ],
  'v-m6-kombinatorik': [
    ' Stell in der Simulation k = 2 ein.',
    ['**Probier es im Kleinen aus:** Beim', '**Im Kleinen:** Beim'],
    [' = 20 Tipps. Ziehe 1000-mal.', ' = 20 Tipps.']
  ],
  'v-m6-binomialverteilung': [
    ' Probier ein paar Serien aus.',
    ' Stell es in der Simulation ein.',
    '¶[[Animation basketball-pfad]]',
    ['Genauso geht es für jede Trefferzahl k:', 'Genauso geht es für jede Trefferzahl k.'],
    '¶| k | P(X = k) |\n| 10 |'
  ],
  'v-m7-stammfunktion': [
    '¶Wer schnell ist, probiert',
    ' Probier es mit den Reglern aus.',
    ['In der Animation siehst du oben den Graphen von f(x) = x² − 4, unten entsteht der Graph einer Stammfunktion F.', 'Im Bild oben der Graph von f(x) = x² − 4, unten der Graph einer Stammfunktion F.'],
    ' Probier in der Animation auch f(x) = x aus.',
    '¶Bei x² hast du durch Probieren',
    ['Deine Ergebnisse aus dem Probierfeld im Überblick:', 'Stammfunktionen von Potenzen, jeweils mit der Probe F′(x) = f(x):']
  ],
  'v-m7-integrationsregeln': [
    ' Schau in der Animation zu, wie unten eine Stammfunktion F entsteht.'
  ],
  'v-m7-bestimmtes-integral': [
    ['In der Animation zur Flächenfunktion war', 'Bei der Flächenfunktion war'],
    ['Prüfe es in der Animation auch bei f(x) = x², wo der Rand krumm ist:', 'Das gilt auch bei f(x) = x², wo der Rand krumm ist:'],
    ' Probier zuerst mit dem Regler.'
  ],
  'v-m7-flaechenberechnung': [
    ['Schieb beide Graphen mit dem Regler nach oben, bis zwischen den Schnittstellen beide über der x-Achse liegen.', 'Schiebt man beide Graphen nach oben, bis zwischen den Schnittstellen beide über der x-Achse liegen, ändert sich die Fläche dazwischen nicht.']
  ],
  'v-m7-wegintegrale': [
    ['Spiel die Fahrt ab. **', '**'],
    ['In der Animation zeigt der Knopf „Rechteck mit gleicher Fläche“ das Rechteck 6 · 60 = 360. Es ist so groß', 'Das Rechteck 6 · 60 = 360 ist so groß']
  ],
  'v-m7-volumsintegrale': [
    ' aus der Animation',
    ['Spiel das Füllen ab. **', '**'],
    'Dreh den Graphen ganz herum und verschieb dann den Querschnitt. Probier auch die anderen Körper aus. ',
    ' In der Animation zum Drehkörper findest du es unter „Glas“.'
  ],
  'v-m7-normalverteilung': [
    ' Verändere γ:',
    ['Wähle einen Bereich und verändere σ: Der Anteil bleibt gleich.', 'Der Anteil bleibt bei jedem σ gleich:'],
    [', in der Animation sind es die roten Punkte', ', im Bild sind es die roten Punkte'],
    ['Probiere alle drei Fälle aus, wie im Wahrscheinlichkeitsrechner:', 'Drei Fälle, wie im Wahrscheinlichkeitsrechner:']
  ],
  'v-m8-kurvendiskussion': [
    ['Drück ▶ Abspielen: Der Punkt P läuft', 'Der Punkt P läuft']
  ],
  'v-m8-quadratisch': [
    '**Schieb an a.** ',
    ['**Schieb an c.** Was ändert sich?', 'Was ändert sich, wenn man c verändert?'],
    ['**Setz b = 0.** Was fällt dir auf?', 'Was gilt für b = 0?'],
    ' Achte beim Schieben auf das farbige Feld.',
    ['Kontrolle mit den Reglern auf der Folie davor: a = 1', 'Hier ist a = 1']
  ],
  'v-ph2-bindung': [
    [' Leg die vier Teilchen in der Animation auf die Waage und verbinde sie dann.', ' Die vier Teilchen kommen auf eine Waage und werden dann verbunden.']
  ],
  'v-ph2-spaltung': [
    ['**Schau dir in der Animation an, was passiert:** Ein', 'Ein'],
    ['**Probier „Automatisch regeln“ aus. Warum wandern die Steuerstäbe', '**Warum wandern die Steuerstäbe beim automatischen Regeln']
  ],
  'v-ph2-radioaktivitaet': [
    ' Probier die vier Möglichkeiten in der Animation aus.',
    ' Schalte es in der Animation ein.',
    ' Probier aus, welche Strahlung wo hängen bleibt.',
    ' Starte die Animation und schau, wie viele Kerne nach jeder Halbwertszeit noch übrig sind.'
  ]
};
/* Standbilder: k = Knöpfe, die vorher gedrückt werden, sl = Werte der Schieberegler, z = feste Zufallszahlen, ms = Wartezeit,
   Knöpfe zuerst, dann Regler.
   t = Bildtext (sonst der Text unter der Animation ohne Bedienungshinweise), weg:true = kein Bild, nur Verweis */
const SK_FOTO = {
  /* M4 Winkelfunktionen */
  wfschnur: { k: ['▶ Abwickeln'], ms: 11000, t: 'Der Radius als Schnur um den Kreis gelegt: Sechs ganze Stücke und ein Rest von etwa 0,28 passen, zusammen 2π ≈ 6,28 Radien. Ein Bogen so lang wie der Radius gehört zum Winkel 1 im Bogenmaß (etwa 57,3°).' },
  wfsinus: { k: ['▶ Drehen'], ms: 10000, t: 'P ist einmal um den Einheitskreis gelaufen. Seine Höhe sin x, aufgetragen über dem Winkel x im Bogenmaß, ergibt den Graphen der Sinusfunktion von 0 bis 2π: höchster Wert 1 bei π/2, tiefster Wert −1 bei 3π/2.' },
  wfcosinus: { k: ['▶ Drehen'], ms: 10000, t: 'P ist einmal um den Einheitskreis gelaufen. Seine x-Koordinate cos x, aufgetragen über dem Winkel x, ergibt den Graphen der Cosinusfunktion: Start bei 1, tiefster Wert −1 bei π, bei 2π wieder 1.' },
  wffeder: { k: ['▶ Schwingen'], ms: 13000, t: 'Das Federpendel mit r = 2 cm und ω = 2 hat auf den Papierstreifen die Kurve f(t) = 2 · sin(2 · t) geschrieben: zwei Schwingungen im Intervall [0; 2π], jede dauert T = π ≈ 3,14 s.' },
  wfparam: { k: ['▶ ω vergrößern'], ms: 10000, t: 'f(t) = sin(5 · t): Mit wachsendem ω passen immer mehr Schwingungen in das Intervall [0; 2π], hier fünf. Die Periode T = 2π : 5 ≈ 1,26 wird kürzer, die Amplitude bleibt 1.' },
  trtreppe: { k: ['▶ Hochfahren'], ms: 9000, t: 'Rolltreppe mit 30°: Nach s = 12 m Fahrt ist die Person h = 6 m höher und x ≈ 10,39 m weiter rechts. Während der ganzen Fahrt ist h : s = 0,5, x : s ≈ 0,87 und h : x ≈ 0,58.' },
  trturm: { k: ['▶ Zurückgehen'], ms: 10000, t: 'Kirchturm 41,6 m: Aus 60 m Abstand sieht das Messgerät in 1,6 m Höhe die Spitze unter dem Höhenwinkel α ≈ 33,7°. 60 · tan 33,7° + 1,6 ≈ 41,6 m, aus jedem Abstand ergibt sich etwa dieselbe Höhe.' },
  trraum: { k: [], ms: 600, t: 'Quader 4 × 3 × 2: Grundflächendiagonale e = 5 (blau), Höhe c = 2 (rot), Raumdiagonale d (grün). tan φ = 2 : 5 = 0,4, φ ≈ 21,8°.' },
  trkran: { k: [], ms: 600, t: 'Ladekran mit 10 m Ausleger bei α = 150°: Die Spitze ist 10 · sin 150° = 5 m über und 10 · cos 150° ≈ −8,66 m, also 8,66 m hinter dem Drehpunkt.' },
  trzwei: { k: [], ms: 600, t: 'sin α = 0,5: Die Gerade y = 0,5 schneidet den Einheitskreis zweimal, bei α₁ = 30° und α₂ = 180° − 30° = 150°.' },
  fkbeet: { k: ['▶ Breite verändern'], ms: 9800, t: 'Beet mit 20 m Zaun: Zu jeder Breite x gehört genau eine Fläche A(x) = x · (10 − x). Am größten ist sie bei x = 5 m (Quadrat, 25 m²).' },
  fktee: { k: ['▶ Punkt (', '▶ Punkt (', '▶ Punkt (', '▶ Punkt (', '▶ Punkt (', '▶ Punkt (', 'verbinden'], ms: 300, t: 'Messtabelle Tee: Jede Zeile wird ein Punkt (Zeit nach rechts, Temperatur nach oben), am Ende verbindet eine glatte Kurve die Punkte.' },
  qfbrunnen: { k: ['▶ Wasser an'], ms: 6800, t: 'Springbrunnen h(x) = −0,5 · x² + 2 · x: Der Strahl ist eine Parabel mit dem höchsten Punkt (2 | 2) und landet bei x = 4. Symmetrisch: h(1) = h(3) = 1,5.' },
  qfac: { k: ['▶ a verändern'], ms: 9800, t: 'Parabel a · x² + c im Vergleich zur Normalparabel (grau): a > 0 nach oben offen, a < 0 nach unten offen; je weiter a von 0 entfernt ist, desto schmaler. c verschiebt den Scheitel (0 | c) senkrecht.' },
  qfabc: { k: ['▶ b verändern'], ms: 9800, t: 'Parabel x² + b · x + 3: Wird b verändert, wandert der Scheitel auf einer Parabel (rot gestrichelt), der Schnittpunkt (0 | 3) mit der y-Achse bleibt, denn f(0) = c.' },
  qfsprung: { k: ['▶ Springen'], ms: 5000, t: 'Sprung vom 3-m-Brett, h(t) = 3 + 2 · t − 5 · t²: Tim steigt bis 3,2 m (nach 0,2 s) und taucht nach 1 s ein (Nullstelle t = 1). Die zweite Lösung t = −0,6 (grau gestrichelt) liegt vor dem Absprung.' },
  iprechteck: { k: ['▶ Breite verändern'], ms: 7800, t: 'Tanzfläche mit 24 m²: Die rechte obere Ecke aller Rechtecke mit x · y = 24 liegt auf der Hyperbel y = 24 : x. Doppelte Breite, halbe Länge.' },
  ipa: { k: ['▶ a verändern'], ms: 9800, t: 'Hyperbel f(x) = a : x, hier a = −6: Für a > 0 liegen die Äste im 1. und 3. Quadranten, für a < 0 im 2. und 4. Quadranten. Der Graph geht durch (1 | a).' },
  zgerade: { k: ['▶ Rechnen'], ms: 2600, t: '3 − (−4) = 3 + 4 = 7: Eine negative Zahl subtrahieren heißt nach rechts gehen.' },
  bruchbalken: { k: ['▶ Feiner teilen'], ms: 200, t: 'Aus 2 Dritteln werden 4 Sechstel: Die Teile sind kleiner, die gefärbte Fläche bleibt gleich groß.' },
  bruchadd: { k: ['▶ Nächster Schritt', '▶ Nächster Schritt'], ms: 200, t: 'Drittel und Viertel werden zu Zwölfteln: 4 Zwölftel und 3 Zwölftel sind 7 Zwölftel.' },
  zmengen: { k: Array(7).fill('▶ Nächste Zahl'), ms: 200, t: 'Jede Zahl steht in der kleinsten Menge, zu der sie gehört. Acht Viertel hat den Wert 2, darum liegt die Zahl in ℕ.' },
  zmmitte: { k: ['▶ Hineinzoomen'], ms: 1100, t: 'Zwischen 0,3 und 0,35 liegt 0,325. So kann man ohne Ende weitermachen.' },
  przfeld: { ms: 200, t: '15 von 100 Kästchen sind 15 %. Steht das Feld für 400 €, dann ist jedes Kästchen 4 € wert.' },
  przfaktor: { ms: 200, t: 'Nach − 20 % bleiben 80 % vom alten Preis: 80 € · 0,8 = 64 €.' },
  termwert: { ms: 200, t: 'Für x = 1 sind beide Streifen gleich lang. Für x = 2 ist 3x + 2 = 8, aber 5x = 10. Die Terme sind nicht äquivalent.' },
  glwaage: { ms: 200, t: '2 Pakete und 3 kg sind so schwer wie 9 kg. Nimmst du auf beiden Seiten 3 kg weg, bleiben 2x = 6, also x = 3.' },
  begegnung: { ms: 200, t: 'Alex fährt von A weg, Bea von B. Nach 1 Stunde ist Alex 18 km gefahren und Bea 12 km. Zusammen sind das 30 km, sie treffen sich.' },
  wsumme: { ms: 200, t: 'Oben an der Spitze liegen α, γ und β nebeneinander. Zusammen sind sie ein gestreckter Winkel, also 180°.' },
  flverschieben: { ms: 200, t: 'Schneide links das orange Dreieck ab und setz es rechts an: Aus dem Parallelogramm wird ein Rechteck mit den Seiten a und h.' },
  potkette: { ms: 200, t: 'a³ · a² sind 3 und 2 Faktoren, zusammen 5. Darum werden die Hochzahlen beim Multiplizieren addiert.' },
  wurzelzoom: { k: ['▶ Hineinzoomen', '▶ Hineinzoomen'], ms: 200, t: '1,41² = 1,9881 ist zu klein, 1,42² = 2,0164 ist zu groß. √2 liegt dazwischen, und so geht es ohne Ende weiter.' },
  binplus: { k: ['▶ Weiter', '▶ Weiter'], ms: 200, t: '(a + b)²: ein Quadrat a², zwei Streifen a · b und die Ecke b².' },
  binminus: { k: ['▶ Weiter', '▶ Weiter', '▶ Weiter'], ms: 200, t: '(a − b)²: Von a² gehen zwei Streifen a · b weg. Die Ecke b² ist dabei doppelt weg, darum + b².' },
  bindiff: { k: ['▶ Weiter', '▶ Weiter', '▶ Weiter'], ms: 200, t: 'a² − b² wird zum Rechteck mit den Seiten a + b und a − b.' },
  formelfaktor: { k: ['A = r² · π'], ms: 200, t: 'Faktor 2 beim Radius: Die Fläche wird 2² = 4-mal so groß.' },
  unglprobe: { k: ['Alle einsetzen'], ms: 200, t: 'Grün: 2x + 3 < 11 stimmt. Rot: stimmt nicht. Die Grenze 4 gehört nicht dazu.' },
  unglmal: { k: ['· (−1)'], ms: 200, t: '2 < 5, aber mal (−1) ergibt −2 > −5. Die Reihenfolge dreht sich um.' },
  pythwinkel: { sl: [90], ms: 200, t: 'Beim rechten Winkel gilt 16 + 9 = 25. Bei jedem anderen Winkel stimmt es nicht.' },
  pythbeweis: { ms: 200, t: 'Verschiebt man die vier Dreiecke in zwei Ecken, bleiben statt c² die Flächen a² und b² frei.' },
  kreisteile: { sl: [24], ms: 200, t: 'Der zerschnittene Kreis wird fast zum Rechteck mit den Seiten r · π und r.' },
  kegelfuellen: { k: ['▶ Umgießen'], ms: 200, t: 'Eine Kegelfüllung macht den Zylinder zu einem Drittel voll. Drei Füllungen passen genau hinein.' },
  potdurch: { k: ['▶ Kürzen', '▶ Kürzen', '▶ Kürzen'], ms: 200, t: 'Drei Faktoren oben und drei unten werden gekürzt. Oben bleiben 5 − 3 = 2 Faktoren.' },
  potpot: { ms: 200, t: 'Zwei Reihen mit je 3 Faktoren sind 3 · 2 = 6 Faktoren. Darum werden die Hochzahlen multipliziert.' },
  potprodukt: { k: ['▶ Ordnen'], ms: 200, t: 'Geordnet: Die 3 und das x kommen beide zweimal vor.' },
  potz: { k: ['▶ Hochzahlen durchgehen'], ms: 9500, t: 'Potenzfunktionen f(x) = xᶻ für z = −2, −1, ½, 1, 2 und 3: Gerade Hochzahl, symmetrisch zur y-Achse; ungerade Hochzahl, symmetrisch zum Ursprung; negative Hochzahl, für x = 0 nicht definiert. Alle Graphen gehen durch (1 | 1).' },
  potab: { k: ['▶ b verändern'], ms: 7800, t: 'f(x) = a · xᶻ + b: a streckt oder staucht den Graphen und spiegelt ihn bei a < 0 an der x-Achse, b verschiebt ihn nach oben oder unten.' },
  /* M4 Exponentialfunktionen */
  expkapital: { k: ['▶ Jahr für Jahr'], ms: 11000, t: 'Lenas Sparbuch: 10 000 € mit 5 % Zinsen pro Jahr. Jedes Jahr wird das Kapital mit 1,05 multipliziert, nach 20 Jahren sind es 10 000 · 1,05²⁰ ≈ 26 532,98 €. Grau gestrichelt zum Vergleich ohne Zinseszins: jedes Jahr 500 € dazu, nach 20 Jahren 20 000 €.' },
  exzerfall: { k: ['▶ Werfen', '▶ Nochmal werfen', '▶ Nochmal werfen'], t: '128 Schokolinsen werden geworfen, die mit dem Aufdruck oben werden gegessen. Nach 1, 2 und 3 Würfen waren noch 59, 27 und 12 übrig, grau gestrichelt genau die Hälfte (64, 32, 16). Die Halbwertszeit ist 1 Wurf.' },
  extau: { k: 'Abnahme', t: 'f(x) = 8 · 0,8ˣ: Von x = 1 bis x ≈ 4,1 sinkt der Funktionswert von 6,4 auf 3,2, bis x ≈ 7,2 auf 1,6. Jede Klammer ist eine Halbwertszeit τ ≈ 3,1, egal wo man startet.' },
  lgleiter: { k: '500', t: 'Die Zahl 500 steht auf der Zehnerleiter zwischen 100 = 10² und 1 000 = 10³, ungefähr auf der Höhe 2,7. Also ist lg 500 ≈ 2,70, denn 10 hoch 2,70 ≈ 500.' },
  exeuler: { k: 'monatlich', t: 'Monatlich verzinst wird 1 € nach einem Jahr zu 1,08333¹² ≈ 2,613 €. Täglich wären es 2,7146 €, aber nie mehr als e ≈ 2,718 €.' },
  exwette: { k: ['▶ Tag für Tag'], ms: 13000, t: 'Taschengeld-Wette nach 30 Tagen: A bekommt am 30. Tag 300 € (jeden Tag 10 € mehr), B schon 5 368 709,12 € (jeden Tag doppelt). Die Balken von A sind so klein, dass man sie neben B nicht mehr sieht. Bis Tag 14 lag A vorne.' },
  expca: { k: 'Wachstum', t: 'f(x) = 1 · 2ˣ: Der Graph schneidet die senkrechte Achse bei c = 1. Bei jedem Schritt um 1 nach rechts wird der Funktionswert mit a = 2 multipliziert, der Graph steigt immer schneller.' },
  /* M3 */
  lfscooter: { k: ['▶ Losfahren'], t: 'Mia fährt 10 Minuten mit dem E-Scooter: Freischalten 1 €, dazu 0,25 € pro Minute. Nach jeder Minute ist ein Punkt eingezeichnet, nach 10 Minuten zahlt sie 3,50 €. Alle Punkte liegen auf einer Geraden.' },
  lftarif: { k: ['▶ Losfahren'], t: 'Leihauto: Tarif A (rot gestrichelt, 0,40 € pro km) und Tarif B (blau, 30 € Grundgebühr und 0,15 € pro km) für 0 bis 200 km. Die Graphen schneiden einander bei 120 km, dort kosten beide 48 €. Bis 120 km ist A billiger, ab 120 km B.' },
  lfkd: { k: 'steigend', t: 'f(x) = 0,5 · x + 1: Der Graph schneidet die senkrechte Achse im Punkt (0 | 1), also d = 1. Das rote Steigungsdreieck geht 1 nach rechts und 0,5 nach oben, also k = 0,5.' },
  qgfall: { k: ['▶ 1. Sekunde', '▶ 2. Sekunde', '▶ 3. Sekunde'], t: 'Mias Stein fällt vom 45 m hohen Aussichtsturm, Fallweg ≈ 5 · t²: nach 1 s 5 m, nach 2 s 20 m, nach 3 s 45 m. Blass ist eingezeichnet, wo der Stein nach 1 s und nach 2 s war.' },
  qgturm: { k: ['▶ 1. Sekunde', '▶ 2. Sekunde', '▶ 3. Sekunde'], t: 'Mia wirft den Ball von der 15 m hohen Plattform senkrecht nach oben, Höhe ≈ 15 + 10 · t − 5 · t²: nach 1 s 20 m (höchster Punkt), nach 2 s wieder 15 m, nach 3 s auf der Wiese. Hinauf und hinunter sind nebeneinander gezeichnet.' },
  qgergaenz: { k: ['▶ Streifen halbieren','▶ Ecke ergänzen','▶ Großes Quadrat'], t: 'x² + 6 · x = 16 als Flächen: Der Streifen 6 · x wird halbiert, eine Hälfte kommt unter das Quadrat x², die Ecke 3 · 3 = 9 wird ergänzt. Das große Quadrat hat die Seite x + 3 und die Fläche 16 + 9 = 25, also x + 3 = 5 und x = 2.' },
  qghoehe: { k: ['▶ Wurf (Linie bei 15 m)'], t: 'Mias Ball (Höhe ≈ 20 · t − 5 · t²) erreicht die Höhe 15 m zweimal, nach 1 s und nach 3 s. Rechts: Die Gleichung t² − 4 · t + 3 = 0 hat die Diskriminante D = 1 > 0, also zwei Lösungen. In Lumo zeigt die Animation auch die Linien bei 20 m (eine Lösung) und 25 m (keine Lösung).' },
  qgwurf: { k: ['▶ 1. Sekunde', '▶ 2. Sekunde', '▶ 3. Sekunde', '▶ 4. Sekunde'], t: 'Mias Ball fliegt senkrecht nach oben, Höhe ≈ 20 · t − 5 · t²: nach 1 s 15 m, nach 2 s 20 m (höchster Punkt), nach 3 s wieder 15 m, nach 4 s am Boden. Hinauf und hinunter sind nebeneinander gezeichnet.' },
  /* M5 */
  'baum-ohne': { t: 'Baumdiagramm für zwei Züge ohne Zurücklegen: Auf der zweiten Stufe sind nur noch 9 Gummibärli in der Schüssel. Unter jedem Pfad steht seine Wahrscheinlichkeit P.' },
  raum3d: { t: 'Lottis Zimmer: Zur Fliege F = (4 | 4 | 2) geht man 4 m nach vorne (x, rot), 4 m nach rechts (y, grün) und 2 m hinauf (z, blau).' },
  betrag3d: { k: ['▶ Über den Boden', '▶ Hinauf', '▶ Der Faden'], t: 'Der Faden von O zur Fliege F = (4 | 4 | 2): zwei rechtwinkelige Dreiecke, zuerst über den Boden, dann 2 m senkrecht hinauf. Der Faden ist 6 m lang.' },
  spat: { k: 'A nach G', t: 'Spat mit den Kanten [[→a]] (rot), [[→b]] (grün) und [[→c]] (blau). Von A nach G quer durch den Spat: [[→AG]] = [[→a]] + [[→b]] + [[→c]].' },
  drohne3d: { k: ['t = 5'], t: 'Die Paketdrohne A nach 5 Sekunden: X = [[vek 10; 0; 0]] + 5 · [[vek 2; 6; 3]] = [[vek 20; 30; 15]], 15 m über dem Boden. Gestrichelt: der weitere Weg.' },
  zweidrohnen: { k: ['▶ Von oben schauen', '▶ Von der Seite schauen'], t: 'Die Drohnen A (blau) und B (orange) von der Seite: Wo sich ihre Bahnen von oben gesehen kreuzen, ist B 20 m hoch und A nur 15 m. Die Bahnen sind windschief.' },
  'baum-mit': { t: 'Baumdiagramm für zwei Züge mit Zurücklegen: Unter jedem Pfad steht seine Wahrscheinlichkeit P.' },
  /* M4 */
  gerade: { k: ['t = 2', 'Ganze Gerade zeigen'], t: 'Das Segelboot um 12 Uhr (t = 2) in X = (8 | 9), grau der Ort um 11 Uhr. Gestrichelt alle Orte für beliebige t: die Gerade.' },
  normal: { k: 'b = (−1; 2)', t: 'Der rote Vektor [[→b]] = [[vek −1; 2]] steht normal auf [[→a]] = [[vek 4; 2]]: [[→a]] · [[→b]] = 4 · (−1) + 2 · 2 = 0.' },
  pfeilkette: { k: ['▶ Gruppe 1: erstes Stück', '▶ Gruppe 1: zweites Stück', '▶ Gruppe 2: geradlinig'], t: 'Gruppe 1 läuft [[vek 4; 2]] und dann [[vek −1; 3]], Gruppe 2 geradlinig [[vek 3; 5]]. Beide kommen in C = (4 | 7) an: [[→AB]] + [[→BC]] = [[→AC]].' },
  parallelogramm: { k: ['▶ Vektor BC kopieren', '▶ Zeig es mir', '▶ Vektor AB kopieren', '▶ Zeig es mir'], t: 'Parallelogramm ABCD: Die Kopie von [[→BC]] beginnt in A und endet in D = A + [[→BC]] = [[vek 1; 2]] + [[vek −1; 3]] = [[vek 0; 5]]. Probe: Die Kopie von [[→AB]] führt von D nach C.' },
  kombi: { k: ['▶ Mit a beginnen', '▶ −b anhängen', '▶ Noch einmal −b', '▶ c anhängen', '▶ Ergebnis zeigen'], t: '[[→a]] − 2 · [[→b]] + [[→c]] zeichnerisch: [[→a]], zweimal −[[→b]] und [[→c]] aneinandergehängt. Das Ergebnis führt vom Startpunkt S zur Spitze des letzten Vektors: [[vek 4 − 2 − 2; 1 + 4 − 1]] = [[vek 0; 4]].' },
  vielfach: { t: 'Der graue Vektor ist [[→a]] = [[vek 2; 1]], daneben der blaue 2 · [[→a]]: parallel, gleich gerichtet und doppelt so lang. Der weiße Strich zeigt, wo [[→a]] einmal hineinpasst.' },
  teilung: { t: 'Die Fähre nach einem Viertel des Weges: X = A + 0,25 · [[→AB]] = [[vek 40; 30]].' },
  spitzeschaft: { k: ['▶ Vektor BC einzeichnen', '▶ Gegenvektor CB einzeichnen'], t: 'Der Vektor [[→BC]] = [[vek −1; 3]] führt von B = (5 | 4) nach C = (4 | 7): 1 Kästchen nach links und 3 nach oben. Etwas versetzt daneben der Gegenvektor [[→CB]] = [[vek 1; −3]]: gleich lang, parallel, Gegenrichtung.' },
  pfeil: { t: 'Der Vektor [[vek 4; 2]] an drei Stellen: Verschoben bleibt er derselbe Vektor. Jede Kopie geht 4 Kästchen nach rechts und 2 nach oben, alle sind gleich lang, parallel und zeigen in dieselbe Richtung.' },
  histogramm: { t: 'Histogramm der 20 Anfahrtszeiten mit den Klassen aus der Tabelle. Die Fläche jedes Rechtecks ist die Anzahl der Werte in der Klasse.' },
  /* M6 */
  ableitungsgraph: { k: 'Ganzen Graphen', sl: [2] },
  nvform: { k: '(8 | 1)', t: 'X = (8 | 1) liegt auf g: Der Vektor von P nach X steht normal auf den Normalvektor n, das Skalarprodukt ist 4 − 4 = 0.' },
  seilkd: { k: 'Unser Seil', t: 'Unser Seil: k = 0,75 und d = 6. Von T = (0 | 6) geht es 4 nach rechts und 3 nach oben: Richtungsvektor (4; 3), Gleichung 3x − 4y = −24.' },
  lgsparam: { k: 'parallel', t: 'a = 6 und c = 21: Die Normalvektoren sind Vielfache, die Gleichungen aber nicht. 3 · I − II ergibt 0 = 12, keine Lösung: Die Geraden sind parallel.' },
  ausreisser: { k: '155 min', t: 'Mit dem Tippfehler 155 min statt 55 min steigt das Mittel von 25 min auf 30 min. Der Median bleibt 24,5 min.' },
  boxplot: { k: '4 Viertel', t: 'Der Boxplot von Leas Anfahrtszeiten: 5 | 15 | 24,5 | 31 | 55 min. Jeder der vier Teile enthält 5 der 20 Werte.' },
  gummiziehen: { k: '100 Spiele', t: '100 Spiele am Gummibärli-Stand: Jedes Kästchen ist ein Spiel, dunkelrot sind die Spiele mit zwei roten Gummibärli (Preis).' },
  zweiboote: { k: '11 Uhr', t: 'Um 11 Uhr ist das Motorboot schon in S = (8 | 9), das Segelboot erst in (5 | 5). Die Boote sind 5 km voneinander entfernt.' },
  'nv8-glocke': { sl: [505, 6], t: 'Grau gestrichelt: μ = 500 g, σ = 4 g. Blau: μ = 505 g, σ = 6 g, also nach rechts verschoben, breiter und flacher. Rot die Wendepunkte, die grüne Fläche ist immer 1.' },
  'nv8-rechner': { k: 'zwischen a und b', sl: [496, 504], t: 'Füllmenge mit μ = 500 g und σ = 4 g. Grün: die Fläche zwischen a = 496 g und b = 504 g, P(496 ≤ X ≤ 504) ≈ 0,6827.' },
  'm8-streifen': { k: 'beide', sl: [10], t: '10 Streifen: Untersumme U = 22,5 m, Obersumme O = 27,5 m. Der Weg 25 m liegt dazwischen.' },
  'flaechenfkt-x2': { k: 'x²', sl: [3], t: 'Oben f(x) = x², grün die Fläche von 0 bis 3, sie beträgt 9. Unten der Graph der Flächenfunktion A(x) = x³ : 3. Die Tangente in Q hat die Steigung f(3) = 9.' },
  'm8-raten': { k: '1 000 Tests', t: '1000 Rate-Tests mit je 10 Fragen und p = 0,25: Die blauen Säulen (relative Häufigkeiten) liegen nahe bei den schwarzen Strichen (Wahrscheinlichkeiten P(X = k)).' },
  'ableitung-kub': { k: 'Ganzen Graphen', sl: [-1.5], t: 'Oben der Graph von f(x) = x³ − 3x mit der Tangente in P, unten der Graph von f′(x) = 3x² − 3. Bei x = −1 und x = 1 ist die Tangente waagrecht, dort schneidet f′ die x-Achse.' },
  steigungsuche: { sl: [24] },
  linearisierung: { sl: [2], t: 'Blau das Modell, lila die Tangente in P: So ginge es weiter, wenn es ab P gleichmäßig weiterginge. Rot der Unterschied nach dem Schritt Δt.' },
  wanderung: { sl: [7] },
  fskizze: { k: ['Hilfe 1', 'Hilfe 2'], t: 'Oben der Graph von f mit den Stellen, an denen die Tangente waagrecht ist. Zeichne unten den Graphen von f′ ein.' },
  monotonie: { sl: [15], t: 'Grün: Die Steigung ist positiv, der Graph steigt. Rot: Die Steigung ist negativ, der Graph fällt. Darunter die Vorzeichenleiste der Ableitung.' },
  kruemmung: { sl: [3] },
  parameterwahl: { sl: [1.25], t: 'Mit k = 1,25 geht der Graph durch den Punkt (8 | 10).' },
  bedingungen: { k: ['f(0) = 0', 'f′(0) = 0'], t: 'Diese Funktionen erfüllen die beiden Bedingungen f(0) = 0 und f′(0) = 0. Erst wenn es so viele Bedingungen wie Parameter gibt, bleibt genau eine Funktion übrig.' },
  wuerfeln: { k: '1 000-mal', t: 'Nach 1000 Würfen: Die relativen Häufigkeiten (blau) liegen nahe bei den Wahrscheinlichkeiten (schwarz). Unten nähert sich die relative Häufigkeit der Sechser der Wahrscheinlichkeit an.' },
  augensumme: { k: '1 000-mal', t: 'Nach 1000 Würfen mit zwei Würfeln: relative Häufigkeiten (blau) und Wahrscheinlichkeiten (schwarz) der Augensummen.' },
  mittelwert: { k: '1 000-mal', t: 'Nach 1000 Drehungen: relative Häufigkeiten (blau) und Wahrscheinlichkeiten (schwarz). Unten pendelt sich der Mittelwert der Auszahlungen beim Erwartungswert ein.' },
  'streuung-a': { k: '1 000-mal', t: 'Glücksrad A nach 1000 Drehungen.' },
  'streuung-b': { k: '1 000-mal', t: 'Glücksrad B nach 1000 Drehungen.' },
  auswahl: { k: 'Alle zeigen', t: 'Alle 60 Reihenfolgen: Jede landet im Kästchen ihres Teams. Jedes Team kommt gleich oft vor.' },
  minilotto: { k: '1 000-mal', t: 'Mini-Lotto 3 aus 6 nach 1000 Ziehungen: Jedes Kästchen ist ein Tipp. Der blaue Balken zeigt die relative Häufigkeit, der schwarze Strich die Wahrscheinlichkeit.' },
  basketball: { k: 'Ganze Serie', z: [.1, .2, .9, .3, .1, .4, .2, .8, .1, .3], t: 'Eine Serie mit 8 Treffern (T) und 2 Fehlwürfen (F).' },
  'basketball-pfad': { k: 'Ganze Serie', z: [.1, .2, .9, .3, .1, .4, .2, .8, .1, .3], t: 'Eine Serie mit 8 Treffern und 2 Fehlwürfen. Unter jedem Wurf steht seine Wahrscheinlichkeit.' },
  'basketball-verteilung': { k: '1 000 Serien', t: '1000 Serien: Die blauen Säulen (relative Häufigkeiten) liegen nahe bei den schwarzen Strichen (Bernoulli-Formel).' },
  'basketball-sigma': { k: '1 000 Serien', t: '1000 Serien: Das orange Band reicht von μ − σ bis μ + σ, das Dreieck markiert E(X).' },
  /* M7 */
  stammprobe: { weg: true },
  stammgraph2: { k: 'Ganzen Graphen', sl: [3] },
  stammregeln: { k: 'Ganzen Graphen', sl: [2] },
  flaechenfkt: { k: 'x', sl: [2] },
  drehkoerper: { k: 'Kegel', sl: [300, 4], t: 'Der Graph von f dreht sich um die x-Achse, dabei entsteht ein Drehkörper. Orange: Der Punkt an der Stelle x läuft auf einem Kreis, das ist der Querschnitt an dieser Stelle.' },
  vasefuellen: {},
  trapeze: { t: 'Trapezsumme für die Glockenkurve von 0 bis 1: Die Trapeze verbinden die Funktionswerte an den Streifenrändern geradlinig.' },
  dichte: { k: ['½ h', 'Dichtefunktion'] },
  glocke: { t: 'Masse von Äpfeln: Rot die Wendepunkte. Die grüne Fläche unter der Glockenkurve ist immer 1.' },
  sigmaregeln: { t: 'Der Bereich μ ± σ. Bei jedem σ liegt darin derselbe Anteil der Fläche.' },
  nvrechner: { t: 'Masse der Äpfel mit μ = 180 g und σ = 20 g. Grün: die Fläche links von a = 150 g.' },
  quantil: { t: 'Links von der Grenze k liegen 90 % der Fläche.' },
  nvintervall: { t: 'Im Bereich um μ liegen 90 % der Fläche, links und rechts bleibt jeweils die Hälfte des Rests.' },
  /* M8 */
  einheitskreis: { ohne: '2. Quadrant' },
  parabel: { t: 'Parabel f(x) = x² − 4x + 3 mit zwei Nullstellen, hier ist D > 0.' },
  /* Physik */
  rutherford: { k: 'Wirklichkeit', ms: 5000, t: 'Stark vergrößert: eine Reihe Goldatome aus der Folie. Die meisten α-Teilchen fliegen geradeaus durch, einige werden stark abgelenkt oder prallen zurück (im Bild häufiger als in Wirklichkeit).' },
  kern: { t: 'Der Kern von Kohlenstoff-14 mit 6 Protonen und 8 Neutronen.' },
  waage: { k: 'verbinden', ms: 3500, t: 'Gedachte, extrem genaue Waage (Neigung stark übertrieben): Der fertige Heliumkern ist leichter als seine vier Bausteine.' },
  spaltung: { ms: 5000 },
  kette: { k: 'abschießen', ms: 2500 },
  fusion: { ms: 4000 },
  fusionstemp: { sl: [150], ms: 300, t: 'Ein Deuterium- und ein Tritiumkern fliegen aufeinander zu. Je heißer das Gas, desto schneller sind sie (vereinfacht).' },
  zerfallsarten: { k: 'α-Zerfall', ms: 1500, t: 'Beispiel α-Zerfall: Der Kern schleudert 2 Protonen und 2 Neutronen gemeinsam heraus.' },
  magnetfeld: { ms: 4000 },
  abschirmung: { ms: 5000, t: 'α-Strahlung bleibt im Papier hängen, β-Strahlung im Aluminium, γ-Strahlung wird erst von dickem Blei stark geschwächt.' },
  zerfall: { k: 'Start', ms: 6000, t: 'Jeder Punkt ist ein Atomkern. Nach jeder Halbwertszeit ist rund die Hälfte der Kerne zerfallen.' },
  ionisation: { k: 'α-Strahlung', ms: 5000, t: 'Beispiel α-Strahlung (vereinfacht, nicht maßstäblich): Die Ionisationen (gelb) liegen dicht beieinander, auch in der DNA.' }
};
