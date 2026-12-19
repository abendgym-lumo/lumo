// Lumo – zentrale Einstellungen
// Client-ID und Mandanten-ID sind nicht geheim; sie stehen in jeder SPA im Klartext.
window.LUMO_CONFIG = {
  clientId: "b43d9514-ec89-4dd5-9450-be9bfeab78d9",
  tenantId: "5d102b43-e393-41ee-8537-311a2f303530",
  schulDomain: "abendgym.at",
  schulName: "Abendgymnasium Linz",

  // Kurse, denen man per Code, Link oder QR beitreten kann.
  // Später kommen weitere Fächer dazu; jedes Fach hat eigene Kurse.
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

  kurse: {
    "PH1-ABEND": { fach: "Physik", name: "Physik 1", info: "Modul 1: Mechanik, Wärme, Schwingungen, Wellen" },
    "PH2-ABEND": { fach: "Physik", name: "Physik 2", info: "Modul 2: Elektrizität, Optik, Atom- und Astrophysik" },
    "MA1-ABEND": { fach: "Mathematik", name: "Mathematik", info: "" },
    "GEO1-ABEND": { fach: "Geographie", name: "Geographie", info: "" }
  },

  // Fächer in der Reihenfolge der Anzeige; modul = Seite mit den Werkzeugen (leer = noch keine Inhalte)
  faecher: {
    "Physik": { modul: "physik.html", beschreibung: "Aufgabenpakete, Lernpfade, Testgenerator, Aufgabenbank, Auswertung und Diagnose." },
    "Mathematik": { modul: "", beschreibung: "Aufgaben und Lernpfade für Mathematik kommen als Nächstes." },
    "Geographie": { modul: "", beschreibung: "Aufgaben und Lernpfade für Geographie kommen als Nächstes." }
  }
};
