// Lumo – zentrale Einstellungen
// Client-ID und Mandanten-ID sind nicht geheim; sie stehen in jeder SPA im Klartext.
window.LUMO_CONFIG = {
  clientId: "b43d9514-ec89-4dd5-9450-be9bfeab78d9",
  tenantId: "5d102b43-e393-41ee-8537-311a2f303530",
  schulDomain: "abendgym.at",
  schulName: "Abendgymnasium Linz",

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
  // Ein neuer Kurs bekommt standardmäßig die Themen seines Moduls; die Lehrkraft kann weitere dazunehmen.
  // werkzeuge = Seite mit Aufgaben, Lernpfaden und Tests (leer = Inhalte folgen).
  // vorlaeufig: true = Themenliste noch nicht mit dem Lehrplan abgeglichen.
  faecher: {
    "Physik": {
      kuerzel: "Ph", werkzeuge: "physik.html",
      beschreibung: "Aufgabenpakete, Lernpfade, Testgenerator, Aufgabenbank, Auswertung und Diagnose.",
      module: {
        "1": ["Grundlagen", "Bewegungen", "Kräfte", "Erhaltungsgrößen", "Drehbewegungen", "Wärmelehre", "Schwingungen", "Wellen", "Himmelsmechanik"],
        "2": ["Elektrostatik", "Stromkreis", "Elektrodynamik", "Stromnetz", "Optik", "EM-Wellen", "Atomphysik", "Kernphysik", "Astrophysik"]
      }
    },
    "Mathematik": {
      kuerzel: "M", werkzeuge: "mathe.html",
      beschreibung: "Aufgabenpakete, Lernpfade, Testgenerator, Aufgabenbank, Auswertung und Diagnose.",
      wiederholung: ["8"],   // Modul 8 = Wiederholung: bekommt standardmäßig alle Themen von M1–M7
      module: {
        "1": ["Termrechnen", "Einfache Gleichungen", "Textaufgaben", "Geometrische Figuren"],
        "2": ["Prozentrechnen", "Potenzen", "Formelumwandlungen", "Kreis", "Kugel"],
        "3": ["Lineare Funktionen", "Quadratische Gleichungen", "Quadratische Funktionen", "Indirekte Proportionalität", "Trigonometrie"],
        "4": ["Vektoren", "Geraden (Parameterform, Normalvektor)", "Exponentialfunktionen", "Winkelfunktionen", "Einheitskreis"],
        "5": ["Vektoren und Geraden in 3D", "Beschreibende Statistik", "Elementare Wahrscheinlichkeitsrechnung"],
        "6": ["Differentialrechnung", "Wirtschaftsanwendungen", "Faktorielle und Binomialkoeffizient", "Diskrete Verteilungen", "Binomialverteilung"],
        "7": ["Integralrechnung", "Stetige Zufallsvariablen", "Normalverteilung"],
        "8": []
      }
    },
    "Geographie": {
      kuerzel: "GW", werkzeuge: "",
      beschreibung: "Aufgaben und Lernpfade für Geographie kommen als Nächstes.",
      // nach AHS-Lehrplan Oberstufe 2016: Modul 1 = 5./6. Klasse, Modul 2 = 7./8. Klasse
      module: {
        "1": ["Gliederung der Erde", "Geoökosysteme", "Bevölkerung und Gesellschaft", "Wirtschaftliche Bedürfnisse", "Nutzungskonflikte",
              "Europa: Raum und Gliederung", "Europäische Gesellschaften", "Produktionsgebiete in Europa", "Wettbewerbs- und Regionalpolitik", "Regionale Entwicklungspfade"],
        "2": ["Geopolitische Lage Österreichs", "Volkswirtschaft und Wirtschaftspolitik", "Wirtschaftsstandort Österreich", "Naturräumliche Chancen und Risiken",
              "Demographische Entwicklung", "Unternehmen und Berufsfelder", "Globalisierung", "Politische und ökonomische Systeme",
              "Politische Gestaltung von Räumen", "Städte", "Geld und Währung"]
      }
    }
  }
};
