// Lumo – zentrale Einstellungen
// Client-ID und Mandanten-ID sind nicht geheim; sie stehen in jeder SPA im Klartext.
window.LUMO_CONFIG = {
  clientId: "b43d9514-ec89-4dd5-9450-be9bfeab78d9",
  tenantId: "5d102b43-e393-41ee-8537-311a2f303530",
  // Standard für die Anmeldeseite (bevor Lumo weiß, wer sich anmeldet)
  schulDomain: "abendgym.at",
  schulName: "Abendgymnasium Linz",

  // Schularten: legen fest, wie Kurse aufgebaut sind und welche Begriffe Lumo verwendet.
  //   stufe     = Modul (Abendgymnasium) oder Klasse (Tagesschule)
  //   zeitraum  = Semester oder Schuljahr (für Kursnamen und Archiv)
  schularten: {
    abendgym: { name: "Abendgymnasium", art: "Module, Semester", stufe: "Modul", zeitraum: "Semester", ende: "Semesterende",
                lernende: "Studierende", einzel: "Studierende:r", matura: true },
    ahs:      { name: "AHS", art: "Klassen 1–8, Schuljahr", stufe: "Klasse", zeitraum: "Schuljahr", ende: "Schuljahresende",
                lernende: "Schüler:innen", einzel: "Schüler:in", matura: true },
    ms:       { name: "Mittelschule", art: "Klassen 1–4, Schuljahr", stufe: "Klasse", zeitraum: "Schuljahr", ende: "Schuljahresende",
                lernende: "Schüler:innen", einzel: "Schüler:in", matura: false }
  },
  // Schulen, die Lumo automatisch erkennt: über den Microsoft-Mandanten oder die Domain der Schuladresse.
  // Neue Schule: hier eine Zeile ergänzen. Eine Lehrkraft kann die Schulart bei Bedarf selbst umstellen.
  // Unbekannte Schulen bekommen „standardSchulart“, bis die Lehrkraft etwas anderes wählt.
  schulen: [
    { name: "Abendgymnasium Linz", schulart: "abendgym", tenantId: "5d102b43-e393-41ee-8537-311a2f303530", domains: ["abendgym.at"] }
  ],
  standardSchulart: "ahs",

  // Mitglieder dieser Entra-Gruppen (Objekt-IDs) gelten automatisch als Lehrkraft,
  // zusätzlich zu allen, denen in Entra die App-Rolle „Lehrkraft“ zugewiesen ist.
  lehrerGruppen: [],

  // Datenspeicher: SharePoint-Website und Liste der Schule
  sharepoint: {
    host: "linzabendgym.sharepoint.com",
    sitePath: "/sites/Lumo",
    liste: "LumoDaten",
    siteId: "",   // optional, wird sonst über sitePath gesucht
    listId: ""    // optional, wird sonst über den Listennamen gesucht
  },

  // Fächerkatalog: Kürzel für den Kursnamen (z. B. Ph2f), Module mit ihren Themengebieten.
  // Ein neuer Kurs bekommt standardmäßig die Themen seines Moduls bzw. seiner Klasse; die Lehrkraft kann weitere dazunehmen.
  // werkzeuge = Seite mit Aufgaben, Lernpfaden und Tests (leer = Inhalte folgen).
  // pruefung  = wie die schriftliche Prüfung im Fach heißt (Mehrzahl in pruefungen).
  // module    = Abendgymnasium (danach ist auch die Aufgabenbank geordnet).
  // klassen   = Tagesschulen: AHS (1–8) und Mittelschule (1–4). Erster Entwurf nach den Lehrplänen
  //             (Sekundarstufe I 2023, AHS-Oberstufe), Themennamen wie in der Aufgabenbank, wo es passt.
  // vorlaeufig: true = Themenliste noch nicht mit dem Lehrplan abgeglichen.
  faecher: {
    "Physik": {
      kuerzel: "Ph", werkzeuge: "physik.html", pruefung: "Test", pruefungen: "Tests",
      beschreibung: "Aufgabenpakete, Lernpfade, Testgenerator, Aufgabenbank, Auswertung und Diagnose.",
      // Module des Abendgymnasiums nach den Themenpools Physik 2026 für die mündliche Matura (Abendgymnasium Linz)
      module: {
        "1": ["Bewegungen", "Kräfte", "Energie", "Impuls und Drehbewegungen", "Schwingungen", "Wellen", "Elektrizität", "Himmelsmechanik"],
        "2": ["Elektrostatik", "Elektromagnetismus", "Elektromagnetische Wellen", "Atom- und Quantenphysik", "Kernphysik", "Relativitätstheorie", "Astrophysik"]
      },
      // Alte Themennamen gespeicherter Kurse (bis Dezember 2026) und ihre neuen Namen
      umbenannt: {
        "Erhaltungsgrößen": ["Energie", "Impuls und Drehbewegungen"], "Drehbewegungen": ["Impuls und Drehbewegungen"],
        "Stromkreis": ["Elektrizität"], "Elektrodynamik": ["Elektromagnetismus"], "Stromnetz": ["Elektromagnetismus"],
        "EM-Wellen": ["Elektromagnetische Wellen"], "Atomphysik": ["Atom- und Quantenphysik"]
      },
      // Bisherige Standardthemen der Module: Ein Kurs, der sie alle hat, bekommt die neuen Standardthemen
      bisher: {
        "1": ["Grundlagen", "Bewegungen", "Kräfte", "Erhaltungsgrößen", "Drehbewegungen", "Wärmelehre", "Schwingungen", "Wellen", "Himmelsmechanik"],
        "2": ["Elektrostatik", "Stromkreis", "Elektrodynamik", "Stromnetz", "Optik", "EM-Wellen", "Atomphysik", "Kernphysik", "Astrophysik"]
      },
      klassen: {
        // Sekundarstufe I (Lehrplan 2023, gleich für AHS-Unterstufe und Mittelschule): Physik in der 2.–4. Klasse
        sek1: {
          "2": ["Sehen und Hören", "Licht und Schatten", "Tag, Nacht und Mondphasen", "Reflexion und Brechung", "Farben und Spektrum"],
          "3": ["Bewegungen", "Kräfte", "Magnetismus", "Stromkreis", "Energie und Energieerhaltung", "Elektromotor und Generator"],
          "4": ["Wärmelehre", "Wetter und Klima", "Radioaktivität", "Kraftwerke und Energieversorgung"]
        },
        // AHS-Oberstufe (vorläufige Aufteilung auf die Klassen)
        ahs: {
          "5": ["Grundlagen", "Bewegungen", "Kräfte"],
          "6": ["Energie", "Impuls und Drehbewegungen", "Himmelsmechanik", "Wärmelehre"],
          "7": ["Schwingungen", "Wellen", "Elektrostatik", "Elektrizität", "Elektromagnetismus"],
          "8": ["Elektromagnetische Wellen", "Optik", "Atom- und Quantenphysik", "Kernphysik", "Relativitätstheorie", "Astrophysik"]
        }
      }
    },
    "Mathematik": {
      kuerzel: "M", werkzeuge: "mathe.html", pruefung: "Schularbeit", pruefungen: "Schularbeiten",
      beschreibung: "Aufgabenpakete, Lernpfade, Testgenerator, Aufgabenbank, Auswertung und Diagnose.",
      wiederholung: ["8"],   // Abendgymnasium: Modul 8 = Wiederholung, bekommt standardmäßig alle Themen von M1–M7
      // Module des Abendgymnasiums nach der „Lehrstoffverteilung Mathematik M1 bis M8“ (BG und BRG für Berufstätige Linz)
      module: {
        "1": ["Zahlen und Rechengesetze", "Termrechnen", "Einfache Gleichungen", "Textaufgaben", "Prozentrechnen", "Geometrische Figuren"],
        "2": ["Reelle und komplexe Zahlen", "Potenzen", "Binomische Formeln und Herausheben", "Formelumwandlungen", "Lineare Ungleichungen", "Satz des Pythagoras", "Kreis", "Geometrische Körper", "Kugel"],
        "3": ["Lineare Funktionen", "Lineare Gleichungssysteme", "Quadratische Gleichungen", "Quadratische Funktionen", "Potenzfunktionen", "Polynomfunktionen", "Indirekte Proportionalität", "Trigonometrie", "Einheitskreis"],
        "4": ["Vektoren", "Geraden (Parameterform, Normalvektor)", "Exponentialfunktionen", "Logarithmus", "Winkelfunktionen"],
        "5": ["Vektoren und Geraden in 3D", "Ebenen im Raum", "Beschreibende Statistik", "Elementare Wahrscheinlichkeitsrechnung"],
        "6": ["Kreisgleichung", "Differentialrechnung", "Wirtschaftsanwendungen", "Faktorielle und Binomialkoeffizient", "Diskrete Verteilungen", "Binomialverteilung"],
        "7": ["Integralrechnung", "Stetige Zufallsvariablen", "Normalverteilung", "Schätzbereiche und Konfidenzintervalle"],
        "8": ["Algebra und Geometrie (AG)", "Funktionale Abhängigkeiten (FA)", "Analysis (AN)", "Wahrscheinlichkeit und Statistik (WS)"]   // Matura-Wiederholung nach dem Grundkompetenzkatalog (wie in Johannes' OneNote M8)
      },
      // Stand des Themenkatalogs: Kurse und Beitrittslinks merken ihn sich (Feld ks). Bei geänderter Themenliste erhöhen und „bisher“ anpassen.
      stand: 2,
      umbenannt: {},
      // Standardthemen bis Dezember 2026: Ein älterer Kurs, der sie alle hat, bekommt einmal die neuen Standardthemen
      bisher: {
        "1": ["Termrechnen", "Einfache Gleichungen", "Textaufgaben", "Geometrische Figuren"],
        "2": ["Prozentrechnen", "Potenzen", "Formelumwandlungen", "Kreis", "Kugel"],
        "3": ["Lineare Funktionen", "Quadratische Gleichungen", "Quadratische Funktionen", "Indirekte Proportionalität", "Trigonometrie"],
        "4": ["Vektoren", "Geraden (Parameterform, Normalvektor)", "Exponentialfunktionen", "Winkelfunktionen", "Einheitskreis"],
        "5": ["Vektoren und Geraden in 3D", "Beschreibende Statistik", "Elementare Wahrscheinlichkeitsrechnung"],
        "6": ["Differentialrechnung", "Wirtschaftsanwendungen", "Faktorielle und Binomialkoeffizient", "Diskrete Verteilungen", "Binomialverteilung"],
        "7": ["Integralrechnung", "Stetige Zufallsvariablen", "Normalverteilung"],
        "8": ["Termrechnen", "Einfache Gleichungen", "Textaufgaben", "Geometrische Figuren", "Prozentrechnen", "Potenzen", "Formelumwandlungen", "Kreis", "Kugel", "Lineare Funktionen", "Quadratische Gleichungen", "Quadratische Funktionen", "Indirekte Proportionalität", "Trigonometrie", "Vektoren", "Geraden (Parameterform, Normalvektor)", "Exponentialfunktionen", "Winkelfunktionen", "Einheitskreis", "Vektoren und Geraden in 3D", "Beschreibende Statistik", "Elementare Wahrscheinlichkeitsrechnung", "Differentialrechnung", "Wirtschaftsanwendungen", "Faktorielle und Binomialkoeffizient", "Diskrete Verteilungen", "Binomialverteilung", "Integralrechnung", "Stetige Zufallsvariablen", "Normalverteilung", "Algebra und Geometrie (AG)", "Funktionale Abhängigkeiten (FA)", "Analysis (AN)", "Wahrscheinlichkeit und Statistik (WS)"]
      },
      klassen: {
        sek1: {
          "1": ["Natürliche Zahlen", "Brüche und Dezimalzahlen", "Größen und Maße", "Einfache Gleichungen", "Geometrische Grundbegriffe", "Rechteck und Quader", "Daten und Diagramme"],
          "2": ["Teilbarkeit", "Ganze Zahlen", "Bruchrechnen", "Prozentrechnen", "Proportionalität", "Formelumwandlungen", "Dreiecke und Vierecke", "Flächeninhalte", "Relative Häufigkeiten"],
          "3": ["Rationale Zahlen", "Potenzen", "Termrechnen", "Indirekte Proportionalität", "Zinsen und Wachstum", "Ähnlichkeit", "Prismen und Pyramiden", "Laplace-Wahrscheinlichkeit"],
          "4": ["Wurzeln und reelle Zahlen", "Lineare Funktionen", "Lineare Gleichungssysteme", "Satz des Pythagoras", "Kreis", "Zylinder und Kegel", "Kugel", "Zufallsexperimente"]
        },
        ahs: {
          "5": ["Zahlenmengen", "Termrechnen", "Lineare Gleichungssysteme", "Lineare Funktionen", "Quadratische Gleichungen", "Trigonometrie", "Vektoren"],
          "6": ["Potenzen", "Quadratische Funktionen", "Exponentialfunktionen", "Folgen und Reihen", "Geraden (Parameterform, Normalvektor)", "Vektoren und Geraden in 3D", "Winkelfunktionen", "Einheitskreis", "Elementare Wahrscheinlichkeitsrechnung"],
          "7": ["Polynomfunktionen", "Differentialrechnung", "Beschreibende Statistik", "Faktorielle und Binomialkoeffizient", "Diskrete Verteilungen", "Binomialverteilung"],
          "8": ["Integralrechnung", "Stetige Zufallsvariablen", "Normalverteilung", "Schließende Statistik"]
        }
      }
    },
    "Geographie": {
      kuerzel: "GW", werkzeuge: "", pruefung: "Test", pruefungen: "Tests",
      beschreibung: "Aufgaben und Lernpfade für Geographie kommen als Nächstes.",
      // nach AHS-Lehrplan Oberstufe 2016: Modul 1 = 5./6. Klasse, Modul 2 = 7./8. Klasse
      module: {
        "1": ["Gliederung der Erde", "Geoökosysteme", "Bevölkerung und Gesellschaft", "Wirtschaftliche Bedürfnisse", "Nutzungskonflikte",
              "Europa: Raum und Gliederung", "Europäische Gesellschaften", "Produktionsgebiete in Europa", "Wettbewerbs- und Regionalpolitik", "Regionale Entwicklungspfade"],
        "2": ["Geopolitische Lage Österreichs", "Volkswirtschaft und Wirtschaftspolitik", "Wirtschaftsstandort Österreich", "Naturräumliche Chancen und Risiken",
              "Demographische Entwicklung", "Unternehmen und Berufsfelder", "Globalisierung", "Politische und ökonomische Systeme",
              "Politische Gestaltung von Räumen", "Städte", "Geld und Währung"]
      },
      klassen: {
        // Sekundarstufe I: Geographie und wirtschaftliche Bildung (Themen vorläufig)
        sek1: {
          "1": ["Orientierung mit Karte und Globus", "Lebensräume der Erde", "Wetter und Klima", "Wohnen und Mobilität"],
          "2": ["Naturgefahren", "Landwirtschaft und Ernährung", "Rohstoffe und Energie", "Konsum und Haushalt"],
          "3": ["Bevölkerung und Migration", "Städte", "Arbeit und Beruf", "Wirtschaftsräume Österreichs"],
          "4": ["Globalisierung", "Geld und Finanzen", "Nachhaltige Entwicklung", "Europa und die EU"]
        },
        // AHS-Oberstufe (Lehrplan 2016): 5. Kl. Erde, 6. Kl. Europa, 7. Kl. Österreich, 8. Kl. Globalisierung
        ahs: {
          "5": ["Gliederung der Erde", "Geoökosysteme", "Bevölkerung und Gesellschaft", "Wirtschaftliche Bedürfnisse", "Nutzungskonflikte"],
          "6": ["Europa: Raum und Gliederung", "Europäische Gesellschaften", "Produktionsgebiete in Europa", "Wettbewerbs- und Regionalpolitik", "Regionale Entwicklungspfade"],
          "7": ["Geopolitische Lage Österreichs", "Volkswirtschaft und Wirtschaftspolitik", "Wirtschaftsstandort Österreich", "Naturräumliche Chancen und Risiken", "Demographische Entwicklung", "Unternehmen und Berufsfelder"],
          "8": ["Globalisierung", "Politische und ökonomische Systeme", "Politische Gestaltung von Räumen", "Städte", "Geld und Währung"]
        }
      }
    }
  }
};
