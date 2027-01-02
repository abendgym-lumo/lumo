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
    ['In der Animation kannst du c und a mit den Reglern verändern. **Was passiert mit dem Graphen, wenn du a veränderst?', '**Was passiert mit dem Graphen, wenn man a verändert?']
  ],
  'v-m3-lf-kd': [
    ['In der Animation kannst du k und d mit den Reglern verändern. **Was passiert mit dem Graphen, wenn du k veränderst?', '**Was passiert mit dem Graphen, wenn man k verändert?']
  ],
  'v-m3-qg-beweis': [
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
  'v-m5-zentral': [
    '¶Leas 20 Anfahrtszeiten in Minuten: 25, 12,', /* die Liste steht schon in 4.1 */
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
    ' Zieh den Punkt P entlang der Kurve und lies sie am Steigungsdreieck ab.',
    '¶Zieh P an verschiedene Stellen und vergleiche',
    ['Zieh P und vergleiche die Steigung von sin mit dem Wert der roten Kurve an derselben Stelle.', 'Vergleiche die Steigung von sin mit dem Wert der roten Kurve an derselben Stelle.']
  ],
  'v-m6-ableitung-anwenden': [
    ['Zieh den Regler langsam von links nach rechts oder drück „Abspielen“. Die grüne', 'Die grüne'],
    [' **Stell den Regler auf k = 15.**', ' Im Bild ist k = 15.'],
    '¶Vergrößere den Schritt Δt'
  ],
  'v-m6-graphisch-ableiten': [
    '¶[[Bild fskizzefertig]]',
    ['Zeichne den Graphen von f′ selbst, mit Maus, Stift oder Finger: zuerst für f(x) = −x² + 4x, dann für x³ − 3x. Die Hilfen zeigen die waagrechten Tangenten und wo f steigt oder fällt. „Vergleichen“ zeigt den richtigen Graphen und eine Rückmeldung.\n\n[[Animation fskizze]]', '[[Animation fskizze]]\n\nGegeben ist der Graph von f mit f(x) = −x² + 4x. **Zeichne in das untere Feld den Graphen von f′.** Das Bild zeigt schon, wo die Tangente waagrecht ist und wo f steigt oder fällt.'],
    ['Probier auch f(x) = x³. **Wo', 'Beispiel f(x) = x³: **Wo'],
    ' Zieh den Regler für die Höhe am Start:\n\n[[Animation fausfstrich]]',
    ['nur den Graphen der Steigung h′:\n\n[[Grafik 1]]', 'nur den Graphen der Steigung h′, im Bild oben:\n\n[[Animation fausfstrich]]']
  ],
  'v-m6-kurvendiskussion': [
    ['Drück ▶ Abspielen: Ein Stück der Tangente läuft am Graphen entlang. Ist es grün, so ist die Steigung E′(t) positiv. Ist es rot, so ist sie negativ.', 'Wo die Zahl wächst, ist die Steigung E′(t) positiv. Wo sie abnimmt, ist die Steigung negativ.'],
    '¶Mit „E″ einblenden“ siehst du den Graphen von E″',
    'Mit den Reglern änderst du die Funktion f(x) = a · x³ + b · x² + c · x + d. Darunter siehst du f′ und f″.',
    '¶**Passt der NEW-Trick auch bei anderen Funktionen?**',
    '¶Ja. Drück „NEW einblenden“',
    ['Zieh P entlang der Kurve. Die Steigung', 'Die Steigung']
  ],
  'v-m6-zufallsvariable': [
    ' Würfle 10-mal, dann 100-mal, dann 1000-mal.'
  ],
  'v-m6-erwartungswert': [
    ['| k | 0 | 3 | 6 | Σ |\n| P(X = k) | [[1 | 2]] | [[1 | 3]] | [[1 | 6]] | 1 |\n\n~ μ', '~ μ'],
    ['| k | 0 | 12 | Σ |\n| P(X = k) | [[5 | 6]] | [[1 | 6]] | 1 |\n\n~ μ', '~ μ'],
    ['+ (3 − 2)² · [[1 | 3]]\n~  + (6', '+ (3 − 2)² · [[1 | 3]] + (6'],
    ' Drehe beide je 100-mal und vergleiche die Kurven ganz unten.'
  ],
  'v-m6-funktionen-aufsuchen': [
    '¶Stelle mit dem Regler k so ein, dass der Graph',
    ['Man muss aber nicht probieren: Man kann die Gleichung lösen.', 'Man muss nicht probieren: Man kann die Gleichung lösen.']
  ],
  'v-m6-kombinatorik': [
    ' Stell in der Simulation k = 2 ein.',
    ['**Probier es im Kleinen aus:** Beim', '**Im Kleinen:** Beim'],
    [' = 20 Tipps. Ziehe 1000-mal.', ' = 20 Tipps.']
  ],
  'v-m6-binomialverteilung': [
    ' Probier ein paar Serien aus.',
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
  /* M6 */
  differenzen: { neben: true, t: 'Die Punkte zeigen x₀, x₁, x₂, … Violett: das Gleichgewicht.' },
  /* M4 Winkelfunktionen */
  wfsinus: { neben: true, k: ['▶ Drehen'], ms: 10000, t: 'P ist einmal um den Einheitskreis gelaufen. Seine Höhe sin x, aufgetragen über dem Winkel x im Bogenmaß, ergibt den Graphen der Sinusfunktion von 0 bis 2π: höchster Wert 1 bei π/2, tiefster Wert −1 bei 3π/2.' },
  wfcosinus: { neben: true, k: ['▶ Drehen'], ms: 10000, t: 'P ist einmal um den Einheitskreis gelaufen. Seine x-Koordinate cos x, aufgetragen über dem Winkel x, ergibt den Graphen der Cosinusfunktion: Start bei 1, tiefster Wert −1 bei π, bei 2π wieder 1.' },
  wffeder: { neben: true, k: ['▶ Schwingen'], ms: 13000, t: 'Das Federpendel mit r = 2 cm hat auf den Papierstreifen die Kurve f(t) = 2 · sin(t) geschrieben. Eine Schwingung dauert 2π ≈ 6,28 s.' },
  wfparam: { neben: true, k: ['▶ ω vergrößern'], ms: 10000, t: 'f(t) = sin(5 · t): Mit wachsendem ω passen immer mehr Schwingungen in das Intervall [0; 2π], hier fünf. Die Periode T = 2π : 5 ≈ 1,26 wird kürzer, die Amplitude bleibt 1.' },
  trtreppe: { k: ['▶ Hochfahren'], ms: 9000, neben: true, t: 'Rolltreppe mit 30°: Nach 12 m Fahrt ist die Person 6 m höher.' },
  trturm: { k: ['▶ Zurückgehen'], ms: 10000, neben: true, t: 'Aus 60 m Abstand ist der Winkel kleiner (33,7°), der Turm bleibt gleich hoch.' },
  trraum: { k: [], ms: 600, neben: true, t: 'Grundflächendiagonale e (blau), Höhe (rot), Stab (grün).' },
  trkran: { k: [], ms: 600, neben: true, t: 'Bei α = 150° ist die Spitze 5 m über und 8,66 m hinter dem Drehpunkt.' },
  trzwei: { k: [], ms: 600, neben: true, t: 'Die Gerade y = 0,5 schneidet den Einheitskreis bei 30° und bei 150°.' },
  fkbeet: { k: ['▶ Breite verändern'], ms: 9800, neben: true, t: 'Beet mit 20 m Zaun: Zu jeder Breite x gehört genau eine Fläche A(x) = x · (10 − x). Am größten ist sie bei x = 5 m (Quadrat, 25 m²).' },
  fktee: { k: ['▶ Punkt (', '▶ Punkt (', '▶ Punkt (', '▶ Punkt (', '▶ Punkt (', '▶ Punkt (', 'verbinden'], ms: 300, neben: true, t: 'Jede Zeile der Messtabelle wird ein Punkt.' },
  qfbrunnen: { k: ['▶ Wasser an'], ms: 6800, neben: true, t: 'Springbrunnen h(x) = −0,5 · x² + 2 · x: Der Strahl ist eine Parabel mit dem höchsten Punkt (2 | 2) und landet bei x = 4. Symmetrisch: h(1) = h(3) = 1,5.' },
  qfabc: { neben: true, t: 'f(x) = x² − 4 · x + 3: rot der Scheitel (2 | −1), grün der Schnittpunkt (0 | 3) mit der y-Achse.' },
  qfanzahl: { k: ['▶ c verändern'], ms: 8200, neben: true, t: 'f(x) = x² − 4 · x + c: grün D > 0 (zwei Nullstellen), violett D = 0 (eine Nullstelle), rot D < 0 (keine Nullstelle).' },
  qfsprung: { k: ['▶ Springen'], ms: 5000, neben: true, t: 'Sprung vom 3-m-Brett, h(t) = 3 + 2 · t − 5 · t²: Tim steigt bis 3,2 m (nach 0,2 s) und taucht nach 1 s ein (Nullstelle t = 1). Die zweite Lösung t = −0,6 (grau gestrichelt) liegt vor dem Absprung.' },
  iprechteck: { k: ['▶ Breite verändern'], ms: 7800, neben: true, t: 'Tanzfläche mit 24 m²: Die rechte obere Ecke aller Rechtecke mit x · y = 24 liegt auf der Hyperbel y = 24 : x. Doppelte Breite, halbe Länge.' },
  ipa: { k: ['▶ c verändern'], ms: 9800, neben: true, t: 'Hyperbel f(x) = c : x, hier c = −6: Für c > 0 liegen die Äste im 1. und 3. Quadranten, für c < 0 im 2. und 4. Quadranten. Der Graph geht durch (1 | c).' },
  zgerade: { k: ['▶ Rechnen'], ms: 2600, t: '3 − (−4) = 3 + 4 = 7: Eine negative Zahl subtrahieren heißt nach rechts gehen.' },
  bruchbalken: { k: ['▶ Feiner teilen'], ms: 200, t: 'Aus 2 Dritteln werden 4 Sechstel: Die Teile sind kleiner, die gefärbte Fläche bleibt gleich groß.' },
  bruchadd: { k: ['▶ Nächster Schritt', '▶ Nächster Schritt'], ms: 200, t: 'Drittel und Viertel werden zu Zwölfteln: 4 Zwölftel und 3 Zwölftel sind 7 Zwölftel.' },
  zmengen: { k: Array(7).fill('▶ Nächste Zahl'), ms: 200, t: 'Jede Zahl steht in der kleinsten Menge, zu der sie gehört. Acht Viertel hat den Wert 2, darum liegt die Zahl in ℕ.' },
  zmmitte: { k: ['▶ Hineinzoomen'], ms: 1100, t: 'Zwischen 0,3 und 0,35 liegt 0,325. So kann man ohne Ende weitermachen.' },
  przfeld: { ms: 200, t: '15 von 100 Kästchen sind 15 %. Steht das Feld für 400 €, dann ist jedes Kästchen 4 € wert.' },
  przfaktor: { ms: 200, t: 'Nach − 20 % bleiben 80 % vom alten Preis: 80 € · 0,8 = 64 €.' },
  glwaage: { ms: 200, t: '2 Pakete und 3 kg sind so schwer wie 9 kg. Nimmst du auf beiden Seiten 3 kg weg, bleiben 2x = 6, also x = 3.' },
  begegnung: { ms: 200, t: 'Alex fährt von A weg, Bea von B. Nach 1 Stunde ist Alex 18 km gefahren und Bea 12 km. Zusammen sind das 30 km, sie treffen sich.' },
  wsumme: { ms: 200, t: 'Oben an der Spitze liegen α, γ und β nebeneinander. Zusammen sind sie ein gestreckter Winkel, also 180°.' },
  flverschieben: { ms: 200, t: 'Schneide links das orange Dreieck ab und setz es rechts an: Aus dem Parallelogramm wird ein Rechteck mit den Seiten a und h.' },
  potkette: { ms: 200, t: 'a³ · a² sind 3 und 2 Faktoren, zusammen 5. Darum werden die Hochzahlen beim Multiplizieren addiert.' },
  wurzelzoom: { k: ['▶ Hineinzoomen', '▶ Hineinzoomen'], ms: 200, t: '1,41² = 1,9881 ist zu klein, 1,42² = 2,0164 ist zu groß. √2 liegt dazwischen, und so geht es ohne Ende weiter.' },
  binplus: { k: ['▶ Weiter', '▶ Weiter'], ms: 200, t: '(a + b)²: ein Quadrat a², zwei Streifen a · b und die Ecke b².' },
  formelfaktor: { k: ['A = r² · π'], ms: 200, t: 'Faktor 2 beim Radius: Die Fläche wird 2² = 4-mal so groß.' },
  unglprobe: { k: ['Alle Lösungen zeigen'], ms: 200, t: 'Grüner Strich: alle reellen Zahlen kleiner als 4. Die Grenze 4 gehört nicht dazu.' },
  unglmal: { k: ['· (−1)'], ms: 200, t: '2 < 5, aber mal (−1) ergibt −2 > −5. Die Reihenfolge dreht sich um.' },
  pythwinkel: { sl: [90], ms: 200, t: 'Beim rechten Winkel gilt 16 + 9 = 25. Bei jedem anderen Winkel stimmt es nicht.' },
  pythbeweis: { ms: 200, t: 'Verschiebt man die vier Dreiecke in zwei Ecken, bleiben statt c² die Flächen a² und b² frei.' },
  kreisteile: { sl: [24], ms: 200, t: 'Der blaue und der orange Rand sind je ein halber Umfang. Sie werden zu den langen Seiten.' },
  kegelfuellen: { k: ['▶ Umgießen'], ms: 200, t: 'Eine Kegelfüllung macht den Zylinder zu einem Drittel voll. Drei Füllungen passen genau hinein.' },
  potdurch: { k: ['▶ Kürzen', '▶ Kürzen', '▶ Kürzen'], ms: 200, t: 'Drei Faktoren oben und drei unten werden gekürzt. Oben bleiben 5 − 3 = 2 Faktoren.' },
  potpot: { ms: 200, t: 'Zwei Reihen mit je 3 Faktoren sind 3 · 2 = 6 Faktoren. Darum werden die Hochzahlen multipliziert.' },
  potprodukt: { k: ['▶ Ordnen'], ms: 200, t: 'Geordnet: Die 3 und das x kommen beide zweimal vor.' },
  pimessen: { k: ['1. Durch', '2. Maß', '3. Maß', '4. Ver'], neben: true, ms: 200, t: 'Der Durchmesser passt gut 3-mal auf den Umfang.' },
  potz: { k: ['▶ Hochzahlen durchgehen'], ms: 9500, neben: true, t: 'f(x) = xᶻ, hier z = 3. In Lumo kannst du z verändern.' },
  potab: { k: ['▶ b verändern'], ms: 7800, neben: true, t: 'f(x) = a · xᶻ + b: a streckt oder staucht den Graphen und spiegelt ihn bei a < 0 an der x-Achse, b verschiebt ihn nach oben oder unten.' },
  /* M4 Exponentialfunktionen */
  expkapital: { k: ['▶ Jahr für Jahr'], ms: 11000, neben: true, t: 'Jedes Jahr mal 1,05. Grau: ohne Zinseszins.' },
  exzerfall: { neben: true, k: ['▶ Werfen', '▶ Nochmal werfen', '▶ Nochmal werfen'], t: '128 Schokolinsen werden geworfen, die mit dem Aufdruck oben werden gegessen. Nach 1, 2 und 3 Würfen waren noch 59, 27 und 12 übrig, grau gestrichelt genau die Hälfte (64, 32, 16). Die Halbwertszeit ist 1 Wurf.' },
  extau: { neben: true, k: 'Abnahme', t: 'f(x) = 8 · 0,8ˣ: Von x = 1 bis x ≈ 4,1 sinkt der Funktionswert von 6,4 auf 3,2, bis x ≈ 7,2 auf 1,6. Jede Klammer ist eine Halbwertszeit τ ≈ 3,1, egal wo man startet.' },
  lgleiter: { neben: true, k: '500', t: 'Die Zahl 500 steht auf der Zehnerleiter zwischen 100 = 10² und 1 000 = 10³, ungefähr auf der Höhe 2,7. Also ist log₁₀(500) ≈ 2,70, denn 10 hoch 2,70 ≈ 500.' },
  exeuler: { neben: true, k: 'monatlich', t: 'Monatlich verzinst wird 1 € nach einem Jahr zu 1,08333¹² ≈ 2,613 €. Täglich wären es 2,7146 €, aber nie mehr als e ≈ 2,718 €.' },
  exwette: { neben: true, k: ['▶ Tag für Tag'], ms: 13000, t: 'Taschengeld-Wette nach 30 Tagen: A bekommt am 30. Tag 300 € (jeden Tag 10 € mehr), B schon 5 368 709,12 € (jeden Tag doppelt). Die Balken von A sind so klein, dass man sie neben B nicht mehr sieht. Bis Tag 14 lag A vorne.' },
  expca: { k: 'Wachstum', neben: true, t: 'f(x) = 1 · 2ˣ: Der Graph schneidet die senkrechte Achse bei c = 1. Bei jedem Schritt um 1 nach rechts wird der Funktionswert mit a = 2 multipliziert, also um 100 % größer.' },
  /* M3 */
  lfscooter: { k: ['▶ Losfahren'], neben: true, t: 'Nach jeder Minute ein Punkt: Alle liegen auf einer Geraden.' },
  lftarif: { k: ['▶ Losfahren'], neben: true, t: 'Tarif A (rot gestrichelt) und Tarif B (blau) für 0 bis 200 km.' },
  lfkd: { k: 'steigend', neben: true, t: 'f(x) = 0,5 · x + 1: Startpunkt (0 | 1), Steigungsdreieck 1 nach rechts und 0,5 nach oben.' },
  qgfall: { k: ['▶ 1. Sekunde', '▶ 2. Sekunde', '▶ 3. Sekunde'], neben: true, t: 'Fallweg ≈ 5 · t²: Nach 3 s ist Mias Stein 45 m gefallen.' },
  qgturm: { k: ['▶ 1. Sekunde', '▶ 2. Sekunde', '▶ 3. Sekunde'], neben: true, t: 'Höhe ≈ 15 + 10 · t − 5 · t²: Nach 3 s ist der Ball auf der Wiese. Hinauf und hinunter sind nebeneinander gezeichnet.' },
  qgergaenz: { k: ['▶ Streifen halbieren','▶ Ecke ergänzen','▶ Großes Quadrat'], t: 'x² + 6 · x = 16 als Flächen: Der Streifen 6 · x wird halbiert, eine Hälfte kommt unter das Quadrat x², die Ecke 3 · 3 = 9 wird ergänzt. Das große Quadrat hat die Seite x + 3 und die Fläche 16 + 9 = 25, also x + 3 = 5 und x = 2.' },
  qghoehe: { k: ['▶ Wurf (Linie bei 15 m)'], neben: true, t: 'Die Höhe 15 m erreicht der Ball zweimal, nach 1 s und nach 3 s. In Lumo siehst du auch 20 m und 25 m.' },
  qgwurf: { k: ['▶ 1. Sekunde', '▶ 2. Sekunde', '▶ 3. Sekunde', '▶ 4. Sekunde'], neben: true, t: 'Höhe ≈ 20 · t − 5 · t²: Nach 4 s ist der Ball wieder am Boden. Hinauf und hinunter sind nebeneinander gezeichnet.' },
  /* M5 */
  'baum-ohne': { neben: true, t: 'Ohne Zurücklegen: Auf der zweiten Stufe sind nur noch 9 Gummibärli in der Schüssel.' },
  raum3d: { nurHinweis: true, /* das Zimmer steht schon in 6.1 */ t: 'Lottis Zimmer: Zur Fliege F = (4 | 4 | 2) geht man 4 m nach vorne (x, rot), 4 m nach rechts (y, grün) und 2 m hinauf (z, blau).' },
  betrag3d: { neben: true, k: ['▶ Über den Boden', '▶ Hinauf', '▶ Der Faden'], t: 'Der Faden von O zur Lampe L = (3 | 2 | 3): zwei rechtwinkelige Dreiecke, zuerst über den Boden, dann 3 m senkrecht hinauf.' },
  spat: { neben: true, k: 'A nach G', t: 'Spat mit den Kanten [[→a]] (rot), [[→b]] (grün) und [[→c]] (blau). Von A nach G quer durch den Spat: [[→AG]] = [[→a]] + [[→b]] + [[→c]].' },
  drohne3d: { neben: true, k: ['t = 5'], t: 'Die Drohne A nach 5 Sekunden in (20 | 30 | 15). Gestrichelt: der weitere Weg.' },
  zweidrohnen: { neben: true, k: ['▶ Von oben schauen', '▶ Von der Seite schauen'], t: 'Drohne A auf g (blau) und Drohne B auf h (grün) von der Seite: Beim roten Strich verläuft h 5 m über g.' },
  'baum-mit': { neben: true, t: 'Mit Zurücklegen: Unter jedem Pfad steht seine Wahrscheinlichkeit P.' },
  /* M4 */
  gerade: { nurHinweis: true, /* das Bild am Anfang zeigt schon dasselbe */ k: ['t = 2', 'Ganze Gerade zeigen'], t: 'Das Segelboot um 12 Uhr (t = 2) in X = (8 | 9), grau der Ort um 11 Uhr. Gestrichelt alle Orte für beliebige t: die Gerade.' },
  normal: { k: 'b = (−1; 2)', t: 'Der gelbe Vektor [[→b]] = [[vek −1; 2]] steht normal auf [[→a]] = [[vek 4; 2]]: [[→a]] · [[→b]] = 4 · (−1) + 2 · 2 = 0.' },
  pfeilkette: { neben: true, k: ['▶ Gruppe 1: erstes Stück', '▶ Gruppe 1: zweites Stück', '▶ Gruppe 2: geradlinig'], t: 'Beide Gruppen kommen in C = (4 | 7) an.' },
  parallelogramm: { neben: true, k: ['▶ Vektor BC kopieren', '▶ Zeig es mir', '▶ Vektor AB kopieren', '▶ Zeig es mir'], t: 'Die Kopie von [[→BC]] beginnt in A und endet in D. Probe: Die Kopie von [[→AB]] führt von D nach C.' },
  kombi: { neben: true, k: ['▶ Mit a beginnen', '▶ −b anhängen', '▶ Noch einmal −b', '▶ c anhängen', '▶ Ergebnis zeigen'], t: 'Das Ergebnis [[vek 0; 4]] führt vom Startpunkt S zur Spitze des letzten Vektors.' },
  vielfach: { nurHinweis: true, neben: true, /* die Merkbox zeigt schon dasselbe Bild */ t: 'Grau [[→a]] = [[vek 2; 1]], blau 2 · [[→a]]. Der weiße Strich zeigt, wo [[→a]] einmal hineinpasst.' },
  teilung: { neben: true, t: 'Die Fähre nach einem Viertel des Weges: X = A + 0,25 · [[→AB]] = [[vek 40; 30]].' },
  spitzeschaft: { neben: true, k: ['▶ Vektor BC einzeichnen', '▶ Gegenvektor CB einzeichnen'], t: 'Der Gegenvektor [[→CB]] ist etwas versetzt daneben gezeichnet.' },
  histogramm: { neben: true, t: 'Histogramm der 20 Anfahrtszeiten mit den Klassen aus der Tabelle. Die Fläche jedes Rechtecks ist die Anzahl der Werte in der Klasse.' },
  /* M6 */
  ableitungsgraph: { neben: true, k: 'Ganzen Graphen', sl: [5], t: 'Oben h mit der Tangente in P, unten h′. Die Höhe von Q ist die Steigung in P.' },
  nvform: { neben: true, k: '(8 | 1)', t: 'X = (8 | 1) liegt auf g: Der Vektor von P nach X steht normal auf den Normalvektor n, das Skalarprodukt ist 4 − 4 = 0.' },
  seilkd: { nurHinweis: true, k: 'Unser Seil', t: 'Unser Seil: k = 0,75 und d = 6. Von T = (0 | 6) geht es 4 nach rechts und 3 nach oben: Richtungsvektor (4; 3), Gleichung 3x − 4y = −24.' },
  lgsparam: { neben: true, k: 'parallel und verschieden', t: 'a = 6 und c = 21: Die Normalvektoren sind Vielfache, die Gleichungen aber nicht. 3 · I − II ergibt 0 = 12, keine Lösung: Die Geraden sind parallel und verschieden.' },
  ausreisser: { neben: true, k: '155 min', t: 'Mit dem Tippfehler 155 min statt 55 min steigt das Mittel von 25 min auf 30 min. Der Median bleibt 24,5 min.' },
  boxplot: { neben: true, k: '4 Viertel', t: 'Der Boxplot von Leas Anfahrtszeiten: 5 | 15 | 24,5 | 31 | 55 min. Jeder der vier Teile enthält 5 der 20 Werte.' },
  gummiziehen: { nurHinweis: true, k: '100 Spiele', t: '100 Spiele am Gummibärli-Stand: Jedes Kästchen ist ein Spiel, dunkelrot sind die Spiele mit zwei roten Gummibärli (Preis).' },
  zweiboote: { neben: true, k: '11 Uhr', t: 'Um 11 Uhr ist das Motorboot schon in S = (8 | 9), das Segelboot erst in (5 | 5). Die Boote sind 5 km voneinander entfernt.' },
  'nv8-glocke': { sl: [505, 6], t: 'Grau gestrichelt: μ = 500 g, σ = 4 g. Blau: μ = 505 g, σ = 6 g, also nach rechts verschoben, breiter und flacher. Rot die Wendepunkte, die grüne Fläche ist immer 1.' },
  'nv8-rechner': { k: 'zwischen a und b', sl: [496, 504], t: 'Füllmenge mit μ = 500 g und σ = 4 g. Grün: die Fläche zwischen a = 496 g und b = 504 g, P(496 ≤ X ≤ 504) ≈ 0,6827.' },
  'm8-streifen': { k: 'beide', sl: [10], t: '10 Streifen: Untersumme U = 22,5 m, Obersumme O = 27,5 m. Der Weg 25 m liegt dazwischen.' },
  'flaechenfkt-x2': { k: 'x²', sl: [3], t: 'Oben f(x) = x², grün die Fläche von 0 bis 3, sie beträgt 9. Unten der Graph der Flächenfunktion A(x) = x³ : 3. Die Tangente in Q hat die Steigung f(3) = 9.' },
  'm8-raten': { k: '1 000 Tests', t: '1000 Rate-Tests mit je 10 Fragen und p = 0,25: Die blauen Säulen (relative Häufigkeiten) liegen nahe bei den schwarzen Strichen (Wahrscheinlichkeiten P(X = k)).' },
  'ableitung-kub': { k: 'Ganzen Graphen', sl: [-1.5], t: 'Oben der Graph von f(x) = x³ − 3x mit der Tangente in P, unten der Graph von f′(x) = 3x² − 3. Bei x = −1 und x = 1 ist die Tangente waagrecht, dort schneidet f′ die x-Achse.' },
  steigungsuche: { neben: true, sl: [15], t: 'Wo die Gerade y = 15 den Graphen von h′ schneidet, hat h die Steigung 15.' },
  linearisierung: { neben: true, sl: [2], t: 'Blau das Modell, lila die Tangente in P. Rot der Unterschied nach dem Schritt Δt = 2.' },
  wanderung: { neben: true, sl: [7], t: 'Oben das Höhenprofil h mit der Tangente, unten entsteht der Graph der Steigung h′.' },
  fausfstrich: { neben: true, k: [], ms: 600, t: 'Unten mögliche Höhenprofile zu h′: Alle haben dieselbe Steigung und sind nur nach oben oder unten verschoben.' },
  fskizze: { neben: true, k: ['Hilfe 1', 'Hilfe 2'], t: 'Oben der Graph von f mit der waagrechten Tangente, unten Platz für den Graphen von f′.' },
  monotonie: { neben: true, sl: [15], t: 'Grün: Der Graph steigt. Rot: Der Graph fällt.' },
  kurvenfahrt: { neben: true, vor: 2 },
  kruemmung: { nurHinweis: true, /* die Rechnung in 6.8 zeigt den Graphen schon */ sl: [3], t: 'Blau: Linkskurve. Orange: Rechtskurve. Unten der Graph von E′: Er steigt in der Linkskurve und fällt in der Rechtskurve.' },
  kurvendiskussion: { nurHinweis: true /* die drei Graphen stehen schon beim NEW-Trick */ },
  parameterwahl: { nurHinweis: true /* derselbe Graph steht schon bei „Worum geht es?“ */ },
  bedingungen: { neben: true, vor: 3, k: ['f(0) = 0', 'f′(0) = 0'], t: 'Diese Funktionen erfüllen die beiden Bedingungen f(0) = 0 und f′(0) = 0.' },
  wuerfeln: { neben: true, k: '1 000-mal', t: 'Nach 1000 Würfen: relative Häufigkeiten blau, Wahrscheinlichkeiten schwarz.' },
  augensumme: { nurHinweis: true, k: '1 000-mal', t: 'Zwei Würfel, 1 000 Würfe: relative Häufigkeiten blau, Wahrscheinlichkeiten schwarz.' },
  mittelwert: { neben: true, k: '1 000-mal', t: 'Nach 1000 Drehungen: Unten pendelt sich der Mittelwert der Auszahlungen beim Erwartungswert ein.' },
  'streuung-a': { k: '1 000-mal', t: 'Glücksrad A nach 1000 Drehungen.' },
  'streuung-b': { k: '1 000-mal', t: 'Glücksrad B nach 1000 Drehungen.' },
  auswahl: { neben: true, k: 'Alle zeigen', t: 'Alle 60 Reihenfolgen: Jede landet im Kästchen ihres Teams.' },
  weglassen: { neben: true, k: [], ms: 600, t: 'Jedes Kästchen ist ein Team, grau steht, wer nicht dabei ist.' },
  minilotto: { neben: true, vor: 1, k: '1 000-mal', t: 'Mini-Lotto 3 aus 6 nach 1000 Ziehungen: Jedes Kästchen ist ein Tipp. Balken: relative Häufigkeit.' },
  basketball: { neben: true, k: 'Ganze Serie', z: [.1, .2, .9, .3, .1, .4, .2, .8, .1, .3], t: 'Eine Serie mit 8 Treffern (T) und 2 Fehlwürfen (F).' },
  'basketball-pfad': { k: 'Ganze Serie', z: [.1, .2, .9, .3, .1, .4, .2, .8, .1, .3], t: 'Eine Serie mit 8 Treffern und 2 Fehlwürfen. Unter jedem Wurf steht seine Wahrscheinlichkeit.' },
  'basketball-verteilung': { neben: true, k: '1 000 Serien', t: '1000 Serien: Die blauen Säulen (relative Häufigkeiten) liegen nahe bei den schwarzen Strichen (Bernoulli-Formel).' },
  'basketball-sigma': { neben: true, k: '1 000 Serien', t: '1000 Serien: Das violette Band reicht von μ − σ bis μ + σ, das Dreieck markiert E(X).' },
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
  einheitskreis: { neben: true, ohne: '2. Quadrant' },
  parabel: { neben: true, t: 'Parabel f(x) = x² − 4x + 3 mit zwei Nullstellen, hier ist D > 0.' },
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
  /* Physik M1 Bewegungen: Bewegung und Diagramm laufen gleichzeitig, gedruckt das Ende */
  affenschuss: { k: ['▶ Schuss'], neben: true, t: 'Banane und Affe fallen in derselben Zeit um dasselbe Stück (grün), darum trifft die Banane immer.' },
  kmh: { k: ['▶ Losgehen'], neben: true, t: 'Tom geht 1 m in jeder Sekunde: in einer Minute 60 m, in einer Stunde 3600 m, also 3,6 km. Jeder Balken steckt im nächsten 60-mal.' },
  sprint: { k: ['▶ Start'], neben: true, t: 'Usain Bolt (gelb) gegen einen gedachten Läufer (grau gestrichelt), der immer gleich schnell ist. Beide brauchen 9,58 s. Die Punkte zeigen, wo Bolt alle 2 Sekunden ist.' },
  gleichst: { k: ['▶ Losfahren'], neben: true, t: 'Mia fährt gleichmäßig 5 m/s. Orange ist überall der Weg: Jede Sekunde kommen auf der Straße und im Diagramm 5 m dazu.' },
  gleichvt: { k: ['▶ Losfahren'], neben: true, t: 'Dieselbe Fahrt im Geschwindigkeit-Zeit-Diagramm. Jedes Kästchen ist 5 m/s hoch und 1 s breit, also 5 m Weg.' },
  anfahrtv: { k: ['▶ Losfahren'], neben: true, t: 'Tom fährt an, a = 2 m/s². Die Streifen unter der blauen Linie sind genau die Wege auf der Straße in jeder Sekunde.' },
  anfahrts: { k: ['▶ Losfahren'], neben: true, t: 'Dieselbe Anfahrt im Weg-Zeit-Diagramm: Nach 3 s sind es 9 m, nach 6 s schon 36 m.' },
  bremsen: { k: ['90 km/h', '▶ Losfahren'], neben: true, t: 'Mit 90 km/h: 25 m Reaktionsweg (gelb) und 31 m Bremsweg (rot). Das Reh stand bei 50 m und ist gerade noch weggesprungen.' },
  hammerfeder: { k: ['▶ Loslassen'], neben: true, t: 'Hammer und Feder aus 1,2 m Höhe. Auf der Erde ist der Hammer lange vor der Feder unten, auf dem Mond kommen beide gleichzeitig an.' },
  fallen: { k: ['▶ Fallen lassen'], neben: true, t: 'Wasserbombe und Punkt im Diagramm sind immer gleich hoch. Die Abstände der Bilder (alle 0,5 s) werden immer größer.' },
  fallschirm: { k: ['▶ Springen'], neben: true, t: 'Geschwindigkeit beim Fallschirmsprung: 50 m/s vor dem Öffnen des Schirms, 5 m/s danach. Grau gestrichelt: ohne Luftwiderstand.' },
  wurfpaar: { k: ['4 m/s', '▶ Gleichzeitig los'], neben: true, t: 'Der blaue Ball fällt, der rote wird mit 4 m/s waagrecht geworfen. Alle 0,2 s ein Bild: Beide sind immer gleich hoch und landen gleichzeitig.' },
  wurfdrei: { k: ['▶ Alle drei schießen'], neben: true, t: 'Drei Schüsse mit 10 m/s: 45° fliegt am weitesten, 30° und 60° gleich weit.' },
  schieben: { k: ['▶ Anschieben'], neben: true, t: 'Gleiche Masse, Mia mit doppelter Kraft: Mias Wagen wird jede Sekunde um 2 m/s schneller, Toms Wagen nur um 1 m/s.' },
  eislauf: { k: ['Gegenüber', '▶ Abstoßen'], neben: true, t: 'Tom (60 kg) hat sich von Mia mit Rucksack (90 kg) abgestoßen. Beide gleiten weg, Mia langsamer.' },
  federdia: { k: ['▶ Affen anhängen'], neben: true, t: 'Fünf Zwergseidenäffchen, die kleinsten Affen der Welt: je rund 100 g, also 1 N. Federende und Punkt im Diagramm sind immer gleich hoch: 5 cm länger pro Newton.' },
  wippen: { k: ['▶ Rutschen'], neben: true, t: 'Mia (600 N) sitzt 1 m, Tom (400 N) 1,5 m von der Mitte: Beide Drehmomente sind 600 N·m, die Wippe steht waagrecht.' },
  airhockey: { k: ['▶ Schießen'], zeit: 2.6, neben: true, t: 'Nach dem Abprallen: Scheibe 1 hat noch 0,2 kg·m/s, Scheibe 2 hat 0,4 kg·m/s, zusammen wieder 0,6 kg·m/s.' },
  skatewurf: { k: ['▶ Werfen'], zeit: 1.55, neben: true, t: 'Mia (mit Board 60 kg) hat den Ball (3 kg) geworfen. Die beiden Impulspfeile sind gleich lang und zeigen in entgegengesetzte Richtungen.' },
  kreisen: { k: ['▶ Eine Runde'], neben: true, t: 'Nach einer Runde (6,28 s): Tom ist außen 62,8 m gefahren, Mia innen nur 31,4 m.' },
  schnurreisst: { k: ['▶ Losgleiten'], neben: true, t: 'Die Schnur ist gerissen: Der Puck gleitet geradeaus weiter (orange), nicht nach außen.' },
  sesseldreh: { k: ['▶ Anschubsen'], neben: true, t: 'Arme angezogen: J = 1 kg·m² und ω = 6 rad/s. Vorher waren es J = 3 kg·m² und ω = 2 rad/s, die Fläche L = 6 ist gleich geblieben.' },
  zylinderrennen: { k: ['▶ Loslassen'], neben: true, t: 'Beide sind unten, der Vollzylinder war zuerst da. Grün: Energie der Fahrt, lila: Energie der Drehung.' },
  halfpipe: { k: ['▶ Losrollen'], neben: true, t: 'Ohne Reibung: Tom ist wieder genau 3,2 m hoch. Im Diagramm wechseln Lageenergie (grün) und Bewegungsenergie (blau), die Summe ist immer 1600 J.' },
  halfpipereib: { k: ['▶ Losrollen'], neben: true, t: 'Mit Reibung: Tom kommt nur noch 1,7 m hoch. Die innere Energie (rot) wird immer mehr, die Summe bleibt 1600 J.' },
  trampolinhupf: { k: ['▶ Springen'], neben: true, t: 'Ganz oben hat Mia nur Lageenergie. In der App siehst du, wie daraus Bewegung und dann Spannung im Tuch wird.' },
  arbeitflaeche: { k: ['▶ Los'], neben: true, t: 'Gleiche F-Achse, verschiedene s-Achsen (5 m und 0,4 m). Die grüne Fläche ist die Arbeit: links ein Rechteck, rechts ein halbes, weil die Federkraft bei 0 beginnt.' },
  kistenzug: { k: ['▶ Hinaufziehen'], neben: true, t: 'Beide haben 1200 J Arbeit verrichtet. Tom war nach 4 s fertig, Mia nach 8 s: Toms Linie ist doppelt so steil.' },
  marsschleife: { k: ['▶ Losfliegen'], neben: true, t: 'Zwischen 2 und 4 überholt die Erde innen. Genau da läuft der Mars am Himmel (oben) scheinbar zurück.' },
  keplerflaechen: { k: ['▶ Losfliegen'], neben: true, t: 'Acht halbe Jahre, acht gleich große Flächen: nah an der Sonne kurz und breit, weit weg lang und schmal.' },
  kanonenberg: { k: ['7,9 km/s', '▶ Feuer!'], neben: true, t: 'Abschuss mit 7,9 km/s: Die Kugel fällt ständig, aber immer an der Erde vorbei. Das ist eine Kreisbahn.' },
  satelliten: { k: ['▶ Einen Tag lang'], neben: true, t: 'Nach einem Tag: Der geostationäre Satellit steht wieder (und die ganze Zeit) über dem roten Ort, die ISS ist gut 15-mal herumgeflogen.' },
  seilsee: { k: ['▶ Loslassen'], neben: true, t: 'Mia (50 kg) und Onkel Franz (100 kg) schwingen an gleich langen Seilen. Ihre Kurven liegen genau aufeinander: Beide brauchen 4 s für ein Hin und Her. Hat Franz ein viermal kürzeres Seil, braucht er nur 2 s.' },
  kreisschatten: { k: ['▶ Drehen'], neben: true, t: 'Eine Kugel kreist auf einem Drehteller (r = 5 cm, eine Runde in 4 s). Ihr Schatten an der Wand schwingt auf und ab. Trägt man seine Höhe über der Zeit auf, entsteht eine Sinuskurve.' },
  federaffe: { k: ['20 cm', '▶ Loslassen'], neben: true, t: 'Ein Affe (2 kg) hängt an einer Feder. Mia hebt ihn 20 cm an und lässt los. Die Kurve zeichnet mit, wo er gerade ist: Ein Auf und Ab dauert 2 s, auch wenn sie ihn nur 10 cm anhebt.' },
  affenfeder: { k: ['▶ Loslassen'], neben: true, t: 'Zwei gleiche Federn (k = 20 N/m). Der kleine Affe (0,5 kg) braucht 1 s für ein Auf und Ab, der große (2 kg) 2 s. An einer viermal so harten Feder (80 N/m) braucht auch der große nur 1 s.' },
  schaukel: { k: ['▶ Anschubsen'], neben: true, t: 'Mia schaukelt mit einer Schwingung in 3 s. Tom schubst alle 3 s ganz leicht an (rote Striche): Die Schwingung wird immer größer. Schubst er öfter, aber nicht im Takt, bleibt sie klein.' },
  waschmaschine: { k: ['▶ Schleudern'], neben: true, t: 'Die Waschmaschine fährt zum Schleudern hoch. Am stärksten rüttelt sie bei 400 U/min. Bei 1200 U/min ist sie wieder ruhig.' },
  ententeich: { k: ['▶ Stein werfen'], neben: true, t: 'Die Welle läuft unter der Ente durch. Die Ente schaukelt nur auf und ab, ihr Platz bei 4 m bleibt gleich.' },
  seilwelle: { k: ['▶ Schütteln'], neben: true, t: '1 Hz: Die Berge sind 4 m auseinander. Bei 2 Hz sind es 2 m, bei 4 Hz nur 1 m. Die Welle läuft immer mit 4 m/s.' },
  querlaengs: { k: ['▶ Los'], neben: true, t: 'Oben schwingen die Teilchen quer zur Laufrichtung (transversal), unten längs (longitudinal). Die roten Teilchen bleiben an ihrem Platz.' },
  wellenschieben: { k: ['▶ Von selbst'], zeit: 0.8, neben: true, t: 'Zwei gleich hohe Wellen (2 cm). Die blaue ist um λ/4 nach rechts verschoben, die grüne ist die Summe. Mit dem Regler kann man weiter verschieben und die blaue Welle höher oder niedriger machen.' },
  schwebung: { k: ['▶ Anzupfen'], neben: true, t: 'Zwei Saiten mit 440 Hz und 444 Hz klingen zusammen 4-mal pro Sekunde laut und leise. In Lumo kann man die Schwebung hören und die zweite Saite stimmen.' },
  antischall: { k: ['Gegenwelle', '▶ Zug fährt'], neben: true, t: 'Der Kopfhörer erzeugt eine Gegenwelle: Berg trifft auf Tal, am Ohr wird es fast still.' },
  seilerreger: { k: ['▶ Motor an'], sl: [3], neben: true, t: 'Bei 3 Hz passt die Frequenz: Das Seil schwingt mit 3 Bäuchen. Blass: wo das Seil während einer Schwingung überall ist. Welche Frequenzen passen noch?' },
  geigensaite: { k: ['3', '▶ Streichen'], neben: true, t: 'Drei Bäuche, vier Knoten: Drei halbe Wellenlängen passen auf die Saite. In Lumo hörst du den Ton dazu.' },
  lautsprecher: { k: ['hoher Ton', '▶ Einschalten'], neben: true, t: 'Der Lautsprecher drückt die Luft im Takt zusammen. Die Verdichtungen laufen zum Ohr. Hoher Ton: viele Berge pro Zeit. Lauter Ton: hohe Berge.' },
  froschteich: { k: ['▶ Konzert beginnt'], neben: true, t: '100 Frösche: Die Intensität ist 100-mal so groß wie bei einem, der Pegel steigt aber nur von 50 auf 70 dB.' },
  zughupe: { k: ['▶ Losfahren'], neben: true, t: 'Zug mit 40 m/s, Hupe 400 Hz: Tom hört zuerst 453 Hz, nach dem Vorbeifahren nur noch 358 Hz. Vor dem Zug liegen die Wellenberge dichter.' },
  stromkreis: { k: ['▶ Einschalten'], neben: true, t: 'Im Rückleiter fließt genauso viel Strom wie im Hinleiter. Die Elektronen kommen alle zurück, nur ihre Energie (gelb) bleibt bei der Lampe.' },
  elektronengas: { k: ['▶ Los'], neben: true, t: 'Mit Spannung wandern die freien Elektronen langsam zum Pluspol und stoßen dabei ständig an Atomrümpfe. Ist der Draht heiß, zappeln die Atomrümpfe stärker.' },
  kennlinie: { k: ['▶ Aufdrehen'], neben: true, t: 'Die Spannung wird von 0 V auf 12 V aufgedreht. Beim 10-Ω-Widerstand wächst der Strom gleichmäßig auf 1,2 A.' },
  lichterkette: { k: ['wie zu Hause', '▶ Einschalten'], neben: true, t: 'Parallel geschaltet: Die mittlere Lampe ist kaputt, die anderen leuchten weiter. In der Lichterkette (in Serie) gehen alle aus.' },
  stromzaehler: { k: ['▶ Einschalten'], neben: true, t: 'Backrohr mit 2,3 kW, zwei Stunden lang: Die gelbe Fläche ist die Energie, 4,6 kWh. Bei 30 Cent pro kWh sind das 1,38 €.' },
  konfetti: { k: ['▶ Reiben'], neben: true, t: 'Beim Reiben wechseln Elektronen von der Wolle auf das Lineal. Im neutralen Konfetti verschieben sich dann die Ladungen: Plus rückt näher zum Lineal, das Konfetti springt hoch.' },
  zeigerspiel: { k: ['berühren', '▶ Los'], neben: true, t: 'Nach dem Berühren bleibt der Ausschlag: Elektronen sind auf das Elektroskop übergegangen. Beim bloßen Nähern verschwindet er wieder.' },
  coulombkurve: { k: ['▶ Auseinanderschieben'], neben: true, t: 'Zwei Kugeln mit je 20 nC: 36 mN bei 1 cm, 9 mN bei 2 cm, 4 mN bei 3 cm, 1 mN bei 6 cm.' },
  voltrennen: { k: ['▶ Loslassen'], neben: true, t: 'Ein Elektron durchläuft 1000 V. Pro Volt gewinnt es genau 1 eV, am Ende hat es 1000 eV.' },
  oelschweben: { k: ['▶ Spannung aufdrehen'], neben: true, t: 'Tröpfchen 1 schwebt bei 500 V. Seine Ladung ist 3,2 · 10⁻¹⁹ C, das Doppelte der Elementarladung.' },
  nagelmagnet: { k: ['▶ Los'], neben: true, t: 'Beim Streichen richten sich die Elementarmagnete im Nagel aus. Am Ende zeigen alle in dieselbe Richtung, der Nagel ist selbst ein Magnet.' },
  oerstednadel: { k: ['▶ Strom einschalten'], neben: true, t: 'Mit Strom stellen sich die Kompassnadeln im Kreis um den Draht. Ohne Strom zeigen alle nach Norden.' },
  starthilfe: { k: ['▶ Wegziehen'], neben: true, t: 'Neben einem Kabel mit 200 A: 400 µT in 10 cm Abstand, 200 µT in 20 cm, 100 µT in 40 cm, 50 µT in 80 cm.' },
  schrottmagnet: { k: ['▶ Strom aufdrehen'], zeit: 6.2, neben: true, t: 'Mit Eisenkern hebt der Magnet das Auto (1,26 T). Strom aus, Auto fällt. Ohne Kern sind es nur 0,013 T.' },
  leiterschaukel: { k: ['▶ Strom aufdrehen'], neben: true, t: 'Der Draht wird zur Seite gedrückt, quer zum Strom und quer zum Feld. Die Kraft wächst mit dem Strom, bei 20 A sind es 1,2 N.' },
  teilchenkreis: { k: ['▶ Losfliegen'], neben: true, t: 'Die Kraft (grün) zeigt immer zur Mitte und lenkt das Teilchen auf einen Kreis. Sein Tempo (blau) bleibt gleich.' },
  magnetspule: { k: ['▶ Los'], neben: true, t: 'Spannung gibt es nur, solange sich der Magnet bewegt. Beim Herausfahren zeigt sie in die andere Richtung.' },
  stangefaehrt: { k: ['▶ Schieben'], neben: true, t: 'Je schneller die Stange, desto größer die Spannung: 0,1 V bei 1 m/s, 0,4 V bei 4 m/s. Die Elektronen sammeln sich am unteren Ende.' },
  kupferrohr: { k: ['▶ Loslassen'], neben: true, t: 'Im Plastikrohr fällt der Magnet frei (0,45 s). Im Kupferrohr bremsen ihn Ringströme, er braucht fast 5 s.' },
  sinusdreh: { k: ['▶ Drehen'], neben: true, t: 'Eine Umdrehung der Spule gibt eine Schwingung der Spannung: 20 ms bei 50 Hz, Spitze 325 V.' },
  funkwelle: { k: ['▶ Senden'], neben: true, t: 'Schwingende Elektronen in der Antenne erzeugen ein elektrisches (rot) und ein magnetisches Feld (violett), die gemeinsam davonlaufen. Bei 100 MHz ist die Welle 3 m lang.' },
  spektrumreise: { k: ['▶ Losreisen'], neben: true, t: 'Vom Wechselstrom (λ = 6000 km) bis zur Gammastrahlung (1 pm): immer dieselbe Art von Welle.' },
  photonenstoss: { k: ['hartes UV', '▶ Photonen schicken'], neben: true, t: 'Ein einziges Photon mit 15 eV wirft das Elektron hinaus. Rotes Licht (1,8 eV) und Handystrahlung (8 µeV) schaffen es nie.' },
  flammenfarbe: { k: ['▶ Ins Feuer'], neben: true, t: 'Natrium in der Flamme: Das Elektron fällt um 2,1 eV zurück und sendet ein gelbes Photon mit 590 nm.' },
  gangunterschied: { k: ['▶ P wandern lassen'], neben: true, t: 'Gangunterschied 0, λ, 2λ: hell. Gangunterschied ½ λ, 1½ λ: dunkel.' },
  polfilter: { k: ['▶ Los'], neben: true, t: 'Das zweite Filter wird gedreht: Bei 45° kommt noch die Hälfte durch, bei 90° (gekreuzt) nichts mehr.' },
  gluehkurve: { k: ['▶ Aufheizen'], neben: true, t: 'Grau: 1450 K, 2900 K und 5800 K. Rot: 11 600 K. Je heißer, desto weiter links liegt das Maximum.' },
  treibhausspiel: { k: ['▶ Los'], neben: true, t: 'Mit Treibhausgasen geht zuerst weniger hinaus als hereinkommt. Die Erde wird wärmer, bis die Bilanz bei +15 °C wieder stimmt.' },
  wettschwimmen: { k: ['▶ Ins Wasser'], neben: true, t: 'Mit Strömung: Tom braucht 37,5 min, Mia nur 30 min. Quer gewinnt immer.' },
  blitzzug: { k: ['▶ Blitz!'], neben: true, t: 'Mia am Bahnsteig sieht beide Blitze zugleich, der Schaffner im fahrenden Zug den vorderen zuerst.' },
  lichtuhren: { k: ['▶ Uhren starten'], neben: true, t: 'Oben ruht die Uhr: 5 Ticks. Unten fliegt sie mit 0,6 c: Das Licht muss schräg laufen, nur 4 Ticks.' },
  zwillingsreise: { k: ['▶ Abflug'], neben: true, t: 'Auf der Erde vergehen 15 Jahre, im Raumschiff mit 0,8 c nur 9 Jahre.' },
  myonenflug: { k: ['Sicht der Erde', '▶ Los'], neben: true, t: 'Sicht der Erde: Für uns dauert der Flug 33 µs, auf der langsamen Uhr des Myons vergehen nur 2,1 µs. Es kommt an.' },
  ewigantrieb: { k: ['▶ Zünden'], neben: true, t: 'Nach Newton (grau) wäre die Rakete nach einem Jahr so schnell wie das Licht. In Wahrheit (blau) erreicht sie c nie, ihre Masse wächst.' },
  raketenball: { k: ['▶ Loslassen'], neben: true, t: 'Links fällt der Ball, rechts kommt ihm der Boden entgegen. In der Kabine sieht beides gleich aus.' },
  navifehler: { k: ['▶ Korrektur aus'], neben: true, t: 'Ohne Korrektur wächst der Fehler jeden Tag um 11,4 km. Nach 5 Tagen zeigt das Navi in Linz „Vöcklabruck“ an.' },
  sternverschiebung: { k: ['▶ Licht losschicken'], neben: true, t: 'Sonnenfinsternis 1919: Das Licht wird an der Sonne abgelenkt, wir sehen den Stern an der falschen Stelle.' },
  sonnenloch: { k: ['▶ Los'], neben: true, t: 'Wird die Sonne zum Schwarzen Loch, bleibt die Erde auf ihrer Bahn: gleiche Masse, gleicher Abstand, gleiche Kraft.' },
  quantensprung: { k: ['mit Bohr', '▶ Springen'], neben: true, t: 'Wasserstoff: Die Sprünge 5 → 2, 4 → 2 und 3 → 2 geben genau drei Farben: 434, 486 und 656 nm.' },
  photonpasst: { k: ['▶ Photon schicken'], neben: true, t: '10,2 eV passen genau auf Stufe 2: Das Photon wird geschluckt. 11 eV gehen durch, ab 13,6 eV fliegt das Elektron weg.' },
  zinkplatte: { k: ['UV, schwach', '▶ Lampe ein'], neben: true, t: 'Schwaches UV-Licht entlädt die negative Zinkplatte sofort. Rotes Licht schafft es nie, auch nicht sehr hell.' },
  fotobilanz: { k: ['▶ Photon schicken'], neben: true, t: 'Violettes Photon (3,1 eV) auf Kalium: 2,3 eV Austrittsarbeit, der Rest (0,8 eV) wird Bewegungsenergie.' },
  ekinlinie: { k: ['▶ Frequenz erhöhen'], neben: true, t: 'Zwei Metalle, zwei gleich steile Geraden. Kalium beginnt bei grünem Licht, Zink erst im UV.' },
  einzelphotonen: { k: ['▶ Losschicken'], neben: true, t: '700 einzelne Photonen: Jeder Treffer ist ein zufälliger Punkt, zusammen ergeben sie Streifen.' },
  eingesperrt: { k: ['▶ Zusammendrücken'], neben: true, t: 'Je enger der Kasten, desto unruhiger das Elektron: Δx kleiner, Δp größer.' },
  tunnelwurf: { k: ['▶ Los'], neben: true, t: 'Der Ball prallt immer ab. Die Welle des Elektrons reicht durch die dünne Wand: Mit 30 % Wahrscheinlichkeit ist es drüben.' },
  lichtpost: { k: ['▶ Licht losschicken'], neben: true, t: 'Das Licht des Arktur war 37 Jahre unterwegs. Tom sieht den Stern, wie er vor 37 Jahren war.' },
  sternsprung: { k: ['▶ Ein halbes Jahr'], neben: true, t: 'Von Jänner bis Juli springt der nahe Stern vor den fernen Sternen. Der halbe Sprung ist die Parallaxe α.' },
  dopplerstern: { k: ['▶ Los'], neben: true, t: 'Der Stern entfernt sich: Seine Wellen werden gedehnt, alle Linien rutschen nach Rot.' },
  hefeteig: { k: ['▶ Teig gehen lassen'], neben: true, t: 'Der Teig ist doppelt so groß: Die nächste Rosine ist 1 cm weitergerückt, die vierte 4 cm.' },
  lichtflaeche: { k: ['▶ Licht losschicken'], neben: true, t: 'Im dreifachen Abstand verteilt sich dasselbe Licht auf 9 Felder: 4 statt 36 Punkte je Feld.' },
  sterngleichgewicht: { k: ['▶ Los'], neben: true, t: 'Gravitation (grün) und Gasdruck (rot) sind gleich stark. Fehlt der Brennstoff, gewinnt die Gravitation.' },
  hrdwachst: { k: ['▶ Sterne einzeichnen'], neben: true, t: 'Fast alle Sterne liegen in einer von drei Gruppen: Hauptreihe, Riesen, Weiße Zwerge.' },
  sterntank: { k: ['▶ Zeit laufen lassen'], neben: true, t: '10-mal so viel Brennstoff, 5000-mal so viel Verbrauch: Nach 20 Millionen Jahren ist Schluss. Die Sonne schafft 10 Milliarden.' },
  sonnenleben: { k: ['▶ Zeit laufen lassen'], neben: true, t: 'Weg der Sonne: Hauptreihe, Roter Riese, Planetarischer Nebel, Weißer Zwerg.' },
  supernova: { k: ['▶ Los'], neben: true, t: 'Eisen liefert keine Energie: Der Kern stürzt zusammen, die Hülle explodiert. Übrig bleibt ein Neutronenstern.' },
  stopper: { k: ['▶ Loslaufen'], neben: true, t: 'Fünf Freunde stoppen denselben Lauf. Jeder drückt ein wenig zu früh oder zu spät, die Zeiten streuen um den Mittelwert.' },
  gondelfahrt: { k: ['▶ Eine Runde'], neben: true, t: 'Der blaue Pfeil ist überall gleich lang (gleiches Tempo), aber er zeigt in jedem Moment woanders hin.' },
  bootfluss: { k: ['Der Fluss strömt mit 4 m/s', '▶ Hinüber'], neben: true, t: 'Tom rudert mit 3 m/s quer zum Fluss. Weil der Fluss mit 4 m/s strömt, fährt das Boot schräg und verfehlt den Steg.' },
  zugblick: { k: ['▶ Abfahrt'], neben: true, t: 'Tom steht am Bahnsteig: Für ihn saust der Becher mit 100 km/h vorbei. Für Mia im Zug steht er still.' },
  abschirmung: { ms: 5000, t: 'α-Strahlung bleibt im Papier hängen, β-Strahlung im Aluminium, γ-Strahlung wird erst von dickem Blei stark geschwächt.' },
  zerfall: { k: 'Start', ms: 6000, t: 'Jeder Punkt ist ein Atomkern. Nach jeder Halbwertszeit ist rund die Hälfte der Kerne zerfallen.' },
  ionisation: { k: 'α-Strahlung', ms: 5000, t: 'Beispiel α-Strahlung (vereinfacht, nicht maßstäblich): Die Ionisationen (gelb) liegen dicht beieinander, auch in der DNA.' }
};
