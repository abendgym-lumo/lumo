/* Lumo – Testversion 0.3
 * Anmeldung mit dem Microsoft-Schulkonto (MSAL, Redirect-Flow).
 * Kursverwaltung wie in Eduvidual: Lehrkräfte wählen ihre Fächer, legen Kurse pro Semester an (z. B. „Ph2f WS 2026/27“),
 * bekommen die Themengebiete des Moduls vorgeschlagen und archivieren Kurse am Semesterende.
 * Studierende treten per QR-Code, Link, Kurscode oder Eintragung durch die Lehrkraft bei.
 * Gespeichert wird in einer SharePoint-Liste der Schule; fehlt die Freigabe, vorerst im Browser.
 */
(function () {
  "use strict";
  var C = window.LUMO_CONFIG;
  var APP_URL = location.origin + location.pathname;            // https://abendgym-lumo.github.io/lumo/
  var app = document.getElementById("app");
  var who = document.getElementById("who");
  var PENDING = "lumo.beitritt";

  // ---------- kleine DOM-Helfer (Texte immer über textContent, nie als HTML) ----------
  function h(tag, attrs) {
    var el = document.createElement(tag);
    if (attrs) for (var k in attrs) {
      if (attrs[k] == null) continue;
      if (k === "text") el.textContent = attrs[k];
      else if (k === "on") for (var ev in attrs.on) el.addEventListener(ev, attrs.on[ev]);
      else el.setAttribute(k, attrs[k]);
    }
    // Fehlermeldungen, die erst bei Bedarf erscheinen, liest der Screenreader sofort vor
    if (attrs && attrs.hidden != null && /(^| )msg( |$)/.test(attrs["class"] || "")) el.setAttribute("role", "alert");
    for (var i = 2; i < arguments.length; i++) {
      var c = arguments[i];
      if (c == null || c === false) continue;
      el.appendChild(typeof c === "string" ? document.createTextNode(c) : c);
    }
    return el;
  }
  function show() {
    var kinder = Array.prototype.filter.call(arguments, function (x) { return x != null && x !== false; });
    app.classList.toggle("breit", kinder.some(function (x) { return x.classList && x.classList.contains("kurskopf"); }));
    app.replaceChildren.apply(app, kinder);
    // Jede Ansicht hat genau eine Hauptüberschrift (h1): sonst wird die erste h2 dazu
    if (!app.querySelector("h1")) {
      var h2 = app.querySelector("h2");
      if (h2) {
        var h1 = document.createElement("h1");
        Array.prototype.forEach.call(h2.attributes, function (a) { h1.setAttribute(a.name, a.value); });
        h1.classList.add("ansicht");
        while (h2.firstChild) h1.appendChild(h2.firstChild);
        h2.replaceWith(h1);
        // Gab es nur diese eine h2, rücken die Unterüberschriften eine Stufe hinauf (h3 → h2)
        if (!app.querySelector("h2")) Array.prototype.forEach.call(app.querySelectorAll("h3"), function (x) {
          var n = document.createElement("h2");
          Array.prototype.forEach.call(x.attributes, function (a) { n.setAttribute(a.name, a.value); });
          n.classList.add("unter");
          while (x.firstChild) n.appendChild(x.firstChild);
          x.replaceWith(n);
        });
      }
    }
    // Kursseiten (Studierende, Einstellungen): Kurskopf in den blauen Seitenkopf, wie auf der Werkzeug-Seite
    var oben = document.querySelector("header.top");
    if (oben) Array.prototype.forEach.call(oben.querySelectorAll(".kursteil"), function (x) { x.remove(); });
    var band = app.querySelector(".kurskopf .band");
    document.body.classList.toggle("imkurs", !!(band && oben));
    if (band && oben) {
      var zr = band.querySelector("a.zurueck"), ti = band.querySelector(".titel"), br = oben.querySelector(".brand");
      if (zr) { zr.classList.add("kursteil"); if (br) br.after(zr); else oben.prepend(zr); }
      if (ti) { ti.classList.add("kursteil"); oben.appendChild(ti); }
      band.remove();
    }
  }
  // Sprunglink „Zum Inhalt“: ohne Hash-Wechsel (der Hash steuert die Ansichten)
  var skip = document.querySelector(".lz-skip");
  if (skip) skip.addEventListener("click", function (e) { e.preventDefault(); app.setAttribute("tabindex", "-1"); app.focus(); });
  // Nach einem Ansichtswechsel steht der Tastaturfokus auf der Überschrift (Screenreader liest sie vor)
  function fokusAufAnsicht() {
    var z = app.querySelector("h1") || document.querySelector("header.top h1");
    if (!z) return;
    z.setAttribute("tabindex", "-1");
    try { z.focus({ preventScroll: true }); } catch (e) {}
  }
  // Abmelde-Symbol (Tür mit Pfeil); der Knopf heißt für Screenreader weiterhin „Abmelden“
  function abmeldeSymbol() {
    var NS = "http://www.w3.org/2000/svg", s = document.createElementNS(NS, "svg");
    [["viewBox", "0 0 24 24"], ["class", "absym"], ["aria-hidden", "true"], ["fill", "none"], ["stroke", "currentColor"], ["stroke-width", "2"], ["stroke-linecap", "round"], ["stroke-linejoin", "round"]].forEach(function (a) { s.setAttribute(a[0], a[1]); });
    ["M10 4H6a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h4", "M15 16l4-4-4-4", "M19 12H9"].forEach(function (d) { var p = document.createElementNS(NS, "path"); p.setAttribute("d", d); s.appendChild(p); });
    return s;
  }
  function msLogo() {
    var s = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    s.setAttribute("viewBox", "0 0 21 21"); s.setAttribute("class", "ms"); s.setAttribute("aria-hidden", "true");
    [["#f25022", 0, 0], ["#7fba00", 11, 0], ["#00a4ef", 0, 11], ["#ffb900", 11, 11]].forEach(function (q) {
      var r = document.createElementNS("http://www.w3.org/2000/svg", "rect");
      r.setAttribute("x", q[1]); r.setAttribute("y", q[2]); r.setAttribute("width", 10); r.setAttribute("height", 10); r.setAttribute("fill", q[0]);
      s.appendChild(r);
    });
    return s;
  }

  // ---------- Beitritt aus der Adresse merken ----------
  // Neuer Link: #k=<Kursdaten>  (trägt Kurs-ID, Fach, Modul und Namen selbst, funktioniert also auch ohne gemeinsamen Speicher)
  // Alter Link der ersten Testversion: #beitritt-PH1-ABEND
  function istBeitrittsHash(hs) { return /^#k=[A-Za-z0-9_-]+$/.test(hs) || /^#beitritt-[A-Za-z0-9-]+$/.test(hs); }
  function b64(s) {
    var b = new TextEncoder().encode(s), t = "";
    for (var i = 0; i < b.length; i++) t += String.fromCharCode(b[i]);
    return btoa(t).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
  }
  function unb64(s) {
    var t = atob(s.replace(/-/g, "+").replace(/_/g, "/")), b = new Uint8Array(t.length);
    for (var i = 0; i < t.length; i++) b[i] = t.charCodeAt(i);
    return new TextDecoder().decode(b);
  }

  // ---------- 1) Antwort von Microsoft? Dann nur die Redirect-Bridge ausführen ----------
  var url = location.search + location.hash;
  if (/[?#&](code|error)=/.test(url) && /[?#&]state=/.test(url)) {
    // Zurück zur Ausgangsseite. Unterscheidet sie sich nur im #-Teil (Beitrittslink, #kurs=…), springt der Browser bloß zum Anker
    // und lädt nicht neu; Lumo bliebe dann 30 s bei „Lumo wird geladen“ hängen. Darum Adresse setzen und ausdrücklich neu laden.
    var zurueck = {
      navigateInternal: function (ziel) {
        var z = new URL(ziel, location.href);
        if (z.origin === location.origin && z.pathname === location.pathname && z.search === location.search) { history.replaceState(null, "", z.href); location.reload(); }
        else location.replace(z.href);
        return new Promise(function () {});
      }
    };
    window.msalRedirectBridge.broadcastResponseToMainFrame(zurueck).catch(function (e) {
      show(h("div", { class: "card" }, h("h2", { text: "Anmeldung fehlgeschlagen" }), h("p", { class: "muted", text: String(e && e.message || e) }),
        h("a", { class: "btn", href: APP_URL, text: "Zurück zu Lumo" })));
    });
    return;
  }
  if (istBeitrittsHash(location.hash)) sessionStorage.setItem(PENDING, location.hash);

  // ---------- 3) Microsoft-Anmeldung ----------
  var pca = new msal.PublicClientApplication({
    auth: {
      clientId: C.clientId,
      authority: "https://login.microsoftonline.com/" + C.tenantId,
      redirectUri: APP_URL,
      postLogoutRedirectUri: APP_URL
    },
    cache: { cacheLocation: "localStorage" }
  });
  var SCOPES = ["User.Read"];                    // reicht für die Anmeldung, ohne Admin-Freigabe
  var WV = "202701021830";   // Version gegen den Seiten-Cache
  var SP_SCOPES = ["Sites.Selected"];            // nur die Lumo-Site; braucht Admin-Zustimmung + Site-Freigabe
  var konto = null, profil = null, profilFehler = false;

  function istLehrkraft() {
    var c = (konto && konto.idTokenClaims) || {};
    var rollen = c.roles || [], gruppen = c.groups || [];
    if (rollen.indexOf("Lehrkraft") >= 0) return true;
    return (C.lehrerGruppen || []).some(function (g) { return gruppen.indexOf(g) >= 0; });
  }

  function anmelden() {
    pca.loginRedirect({ scopes: SCOPES, prompt: "select_account", domainHint: C.schulDomain });
  }
  function abmelden() {
    pca.logoutRedirect({ account: konto });
  }

  function freigabeFehler() { var f = new Error("Die Freigabe für SharePoint fehlt noch (Administrator-Zustimmung)."); f.status = 403; f.freigabe = true; return f; }
  async function token(scopes) {
    if (scopes) {
      // SharePoint-Zugriff nur still anfragen: fehlt die Freigabe, arbeitet Lumo lokal weiter statt die Anmeldung zu blockieren
      try { return (await pca.acquireTokenSilent({ scopes: scopes, account: konto })).accessToken; }
      catch (e) { throw freigabeFehler(); }
    }
    try {
      return (await pca.acquireTokenSilent({ scopes: SCOPES, account: konto })).accessToken;
    } catch (e) {
      if (e instanceof msal.InteractionRequiredAuthError) { await pca.acquireTokenRedirect({ scopes: SCOPES, account: konto }); }
      throw e;
    }
  }
  async function graph(pfad, opt) {
    opt = opt || {};
    var headers = { Authorization: "Bearer " + await token(pfad.indexOf("/me") === 0 ? null : SP_SCOPES) };
    if (opt.body) headers["Content-Type"] = "application/json";
    var r = await fetch(pfad.indexOf("https://") === 0 ? pfad : "https://graph.microsoft.com/v1.0" + pfad,
      { method: opt.method || "GET", headers: headers, body: opt.body ? JSON.stringify(opt.body) : undefined });
    if (r.status === 204) return null;
    var j = await r.json().catch(function () { return null; });
    if (!r.ok) {
      var err = new Error((j && j.error && j.error.message) || ("Microsoft Graph antwortet mit " + r.status));
      err.status = r.status; throw err;
    }
    return j;
  }

  // ---------- 4) Fächerkatalog und Kurse ----------
  var F = C.faecher || {};

  // Schulart (Abendgymnasium, AHS, Mittelschule): bestimmt Kursaufbau, Lehrplan und Begriffe.
  // Erkannt wird sie über die Schule der Anmeldung (Domain der Adresse, sonst Microsoft-Mandant, siehe config.js).
  // Eine Lehrkraft kann sie unter „Meine Fächer“ umstellen. Jeder Kurs merkt sich seine Schulart.
  var SA = C.schularten || {};
  function meineDomain() { return konto ? (konto.username.split("@")[1] || "").toLowerCase() : C.schulDomain; }
  function schuleErkannt() {
    if (!konto) return null;
    var c = konto.idTokenClaims || {}, tid = konto.tenantId || c.tid || "", dom = meineDomain(), liste = C.schulen || [];
    return liste.find(function (x) { return (x.domains || []).indexOf(dom) >= 0; })
      || liste.find(function (x) { return x.tenantId && x.tenantId === tid; }) || null;
  }
  function schulartAuto() { var x = schuleErkannt(); return x && SA[x.schulart] ? x.schulart : (SA[C.standardSchulart] ? C.standardSchulart : Object.keys(SA)[0]); }
  function schulartGewaehlt() { var p = profilZeile(), w = p && p.inhalt.schulart; return w && SA[w] ? w : ""; }
  function meineSchulart() { return schulartGewaehlt() || schulartAuto(); }
  // Kurse von vor der Schulart-Einstellung stammen alle vom Abendgymnasium
  function kursSa(k) { return k && SA[k.schulart] ? k.schulart : "abendgym"; }
  // Technologie je Kurs: Die Lernpfade zeigen nur die Befehle der gewählten Programme (fehlt das Feld, gelten alle)
  var TECH = [["gg", "GeoGebra"], ["ti", "TI-Nspire"], ["cp", "Casio ClassPad II"]];
  function techVon(k) {
    var t = k && Array.isArray(k.tech) ? TECH.map(function (x) { return x[0]; }).filter(function (x) { return k.tech.indexOf(x) >= 0; }) : [];
    return t.length && t.length < TECH.length ? t : null;
  }
  function hatTech(fach) { return fach === "Mathematik"; }
  function B(sa) { return SA[sa || meineSchulart()] || SA.abendgym; }
  function istKlasse(sa) { return B(sa).stufe === "Klasse"; }
  function schulName() { var x = schuleErkannt(); return x ? x.name : B().name; }

  // Lehrplan eines Fachs für eine Schulart: { "Stufe": [Themen] }
  // zw = Zweig in der AHS-Oberstufe: "r" = Realgymnasium, sonst Gymnasium (nur Fächer mit klassen.ahsR)
  function plan(fach, sa, zw) {
    var f = F[fach] || {}; sa = sa || meineSchulart();
    if (!istKlasse(sa)) return f.module || {};
    var kl = f.klassen || {}, o = {};
    Object.keys(kl.sek1 || {}).forEach(function (n) { o[n] = kl.sek1[n]; });
    if (sa === "ahs") Object.keys(kl.ahs || {}).forEach(function (n) { o[n] = kl.ahs[n]; });
    if (sa === "ahs" && zw === "r") Object.keys(kl.ahsR || {}).forEach(function (n) { o[n] = kl.ahsR[n]; });
    return o;
  }
  function hatZweig(fach, modul, sa) { return sa === "ahs" && +modul >= 5 && !!(F[fach] && F[fach].klassen && F[fach].klassen.ahsR); }
  function zweigVon(k) { return k && k.zweig === "r" && hatZweig(k.fach, k.modul, kursSa(k)) ? "r" : ""; }
  var ZWEIGE = [["", "Gymnasium oder wirtschaftskundliches Realgymnasium"], ["r", "Realgymnasium"]];
  // Physik in der 5. Klasse steht in der Stundentafel nur im Realgymnasium
  function zweigStandard(fach, modul, sa) { return hatZweig(fach, modul, sa) && String(modul) === "5" ? "r" : ""; }
  function modulNummern(fach, sa) { return Object.keys(plan(fach, sa)); }
  function istWiederholung(fach, modul, sa) { return !istKlasse(sa) && !!(F[fach] && (F[fach].wiederholung || []).indexOf(String(modul)) >= 0); }
  function alleThemen(fach, sa, zw) {
    var a = [];
    [plan(fach, sa, zw), plan(fach, sa, zw === "r" ? "" : "r")].forEach(function (p) { Object.keys(p).forEach(function (m) { p[m].forEach(function (th) { if (a.indexOf(th) < 0) a.push(th); }); }); });
    return a;
  }
  // Ein Wiederholungsmodul (z. B. M8) bekommt alle Themen der anderen Module
  function standardThemen(fach, modul, sa, zw) { return istWiederholung(fach, modul, sa) ? alleThemen(fach, sa) : (plan(fach, sa, zw)[String(modul)] || []).slice(); }
  function stufeName(sa, n) { return istKlasse(sa) ? n + ". Klasse" : B(sa).stufe + " " + n; }
  function themenVorlaeufig(fach, sa) { return !!(F[fach] && F[fach].vorlaeufig) || istKlasse(sa); }
  function pruefungen(fach) { return (F[fach] && F[fach].pruefungen) || "Tests"; }
  function semesterListe() {
    var d = new Date(), y = d.getFullYear(), m = d.getMonth() + 1;
    function ws(a) { return "WS " + a + "/" + String(a + 1).slice(2); }
    function ss(a) { return "SS " + a; }
    if (m >= 8) return [ws(y), ss(y + 1), ws(y + 1)];
    if (m <= 1) return [ws(y - 1), ss(y), ws(y)];
    return [ss(y), ws(y), ss(y + 1)];
  }
  // Schuljahre für Tagesschulen: ab Juli gilt schon das kommende Schuljahr
  function schuljahrListe() {
    var d = new Date(), y = d.getFullYear(), a = d.getMonth() + 1 >= 7 ? y : y - 1;
    function sj(x) { return x + "/" + String(x + 1).slice(2); }
    return [sj(a), sj(a + 1)];
  }
  function zeitraumListe(sa) { return istKlasse(sa) ? schuljahrListe() : semesterListe(); }
  // Abendgymnasium: nur Normalkurs oder Fernkurs (f). Ältere Kurse mit a oder g bleiben gültig und zählen als Normalkurs.
  var VARIANTEN = [["", "Normalkurs"], ["f", "Fernkurs"]];
  var BUCHSTABEN = [["", "–"]].concat("ABCDEFGH".split("").map(function (c) { return [c, c]; }));
  // Abendgymnasium: „Ph2f WS 2026/27“; Tagesschule: „Ph 3B 2026/27“
  function kursName(fach, modul, variante, semester, sa) {
    var kz = (F[fach] && F[fach].kuerzel) || fach;
    return istKlasse(sa) ? kz + " " + modul + (variante || "") + " " + semester : kz + modul + (variante || "") + " " + semester;
  }
  function kursLabel(k) { var sa = kursSa(k); return istKlasse(sa) && k.variante ? "Klasse " + k.modul + k.variante : stufeName(sa, k.modul); }
  function kursInfo(k) {
    var sa = kursSa(k), t = [kursLabel(k)];
    if (k.semester) t.push(istKlasse(sa) ? "Schuljahr " + k.semester : k.semester);
    if (!istKlasse(sa) && k.variante === "f") t.push("Fernkurs");
    if (zweigVon(k)) t.push("Realgymnasium");
    return t.join(" · ");
  }
  // Die Aufgabenbank ist nach den Modulen des Abendgymnasiums geordnet: passendstes Modul zu den Themen des Kurses
  function bankModul(k) {
    if (kursSa(k) === "abendgym") return String(k.modul);
    var mods = (F[k.fach] && F[k.fach].module) || {}, best = "", bestN = 0;
    Object.keys(mods).forEach(function (m) { var n = (k.themen || []).filter(function (th) { return mods[m].indexOf(th) >= 0; }).length; if (n > bestN) { bestN = n; best = m; } });
    return best || Object.keys(mods)[0] || "1";
  }
  function neueId() {
    var a = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789", id;
    do {
      var r = crypto.getRandomValues(new Uint8Array(6)); id = "";
      for (var i = 0; i < 6; i++) id += a[r[i] % a.length];
    } while (kursZeile(id));
    return id;
  }
  // Was ein Beitrittslink über den Kurs verrät: nur das, was Studierende ohnehin sehen
  function linkDaten(k) {
    var sa = kursSa(k);
    var o = { i: k.id, f: k.fach, m: k.modul, n: k.name, s: k.semester || "", l: (k.lehrer && k.lehrer.name) || "" };
    if (sa !== "abendgym") { o.a = sa; if (k.variante) o.v = k.variante; if (zweigVon(k)) o.z = "r"; }
    if (techVon(k)) o.g = techVon(k).join(",");
    // abweichende Themen als Nummern im Fächerkatalog (hält den QR-Code klein)
    if ((k.themen || []).join("|") !== standardThemen(k.fach, k.modul, sa, zweigVon(k)).join("|")) {
      var alle = alleThemen(k.fach, sa, zweigVon(k));
      o.t = (k.themen || []).map(function (th) { return alle.indexOf(th); }).filter(function (i) { return i >= 0; });
    }
    return o;
  }
  function beitrittsLink(k) { return APP_URL + "#k=" + b64(JSON.stringify(linkDaten(k))); }
  function linkLesen(s) {
    try {
      var o = JSON.parse(unb64(s));
      if (!/^[A-Z0-9]{4,10}$/.test(o.i) || !F[o.f] || typeof o.n !== "string") return null;
      var sa = SA[o.a] ? o.a : "abendgym", zw = o.z === "r" && hatZweig(o.f, o.m, sa) ? "r" : "";
      return { id: o.i, fach: o.f, modul: String(o.m), name: o.n.slice(0, 80), semester: String(o.s || "").slice(0, 20), schulart: sa,
        variante: /^[A-Za-z]?$/.test(o.v || "") ? String(o.v || "") : "",
        lehrer: { name: String(o.l || "").slice(0, 80) },
        tech: techVon({ tech: String(o.g || "").split(",") }) || undefined,
        themen: Array.isArray(o.t) ? o.t.slice(0, 60).map(function (i) { return alleThemen(o.f, sa, zw)[i]; }).filter(Boolean) : standardThemen(o.f, o.m, sa, zw), zweig: zw || undefined };
    } catch (e) { return null; }
  }
  // Aus „Max Muster“, „Muster, Max“ oder einer Adresse wird eine Schuladresse
  function zuAdresse(s) {
    s = String(s || "").trim();
    if (!s) return null;
    if (s.indexOf("@") > 0) return /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(s) ? s.toLowerCase() : null;
    if (s.indexOf(",") > 0) { var p = s.split(","); s = p.slice(1).join(" ") + " " + p[0]; }
    var teile = s.toLowerCase().replace(/ä/g, "ae").replace(/ö/g, "oe").replace(/ü/g, "ue").replace(/ß/g, "ss")
      .normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z\s-]/g, "").trim().split(/\s+/);
    if (teile.length < 2) return null;
    return teile[0] + "." + teile[teile.length - 1] + "@" + meineDomain();
  }

  // ---------- 5) Speicher: SharePoint-Liste der Schule (sonst vorerst im Browser) ----------
  // Eine Liste "LumoDaten" auf der Website /sites/Lumo. Zeilenarten:
  //   profil   – Fächer einer Lehrkraft
  //   kurs     – ein Kurs (Kurs = Kurs-ID, Inhalt = Name, Modul, Themen, archiviert, eingeladene Adressen …)
  //   beitritt – eine Person ist einem Kurs beigetreten (mit einer Kopie der Kursdaten)
  // Ohne SharePoint-Freigabe landet dieselbe Struktur in localStorage (nur zum Testen; alle Konten dieses Browsers teilen sie).
  var SP = C.sharepoint, spIds = null, spFehler = null, daten = [];
  var LDB = "lumo.db";
  function lokal() { return !!spFehler; }
  function ldbLesen() { try { return JSON.parse(localStorage.getItem(LDB)) || []; } catch (e) { return []; } }
  function ldbSchreiben(a) { localStorage.setItem(LDB, JSON.stringify(a)); daten = a; }
  async function spBereit() {
    if (spIds) return spIds;
    var siteId = SP.siteId, listId = SP.listId;
    if (!siteId) siteId = (await graph("/sites/" + SP.host + ":" + SP.sitePath + "?$select=id")).id;
    if (!listId) listId = (await graph("/sites/" + siteId + "/lists/" + encodeURIComponent(SP.liste) + "?$select=id")).id;
    spIds = { site: siteId, list: listId };
    return spIds;
  }
  function itemsPfad() { return "/sites/" + spIds.site + "/lists/" + spIds.list + "/items"; }
  async function laden() {
    try {
      await spBereit();
      var url = itemsPfad() + "?$expand=fields($select=Title,Art,Kurs,Inhalt)&$top=500", alle = [];
      while (url) { var j = await graph(url); alle = alle.concat(j.value || []); url = j["@odata.nextLink"] || null; }
      daten = alle.map(function (it) {
        var f = it.fields || {}, inh = {};
        try { inh = JSON.parse(f.Inhalt || "{}"); } catch (e) {}
        var cb = (it.createdBy && it.createdBy.user) || {};
        return { id: it.id, art: f.Art, kurs: f.Kurs, inhalt: inh, von: (cb.email || inh.email || "").toLowerCase(), name: inh.name || cb.displayName || "", am: it.createdDateTime };
      });
      spFehler = null;
    } catch (e) {
      console.warn(e); spFehler = e; daten = ldbLesen();
    }
    speicherMerken(spFehler);
    themenAltAlle();
  }
  function themenAltAlle() { daten.forEach(function (d) { if (d.inhalt) { themenAlt(d.inhalt); if (d.inhalt.kurs) themenAlt(d.inhalt.kurs); } }); }
  // Umbenannte Themengebiete (z. B. Physik nach den Matura-Themenpools 2026): alte Namen ersetzen, Themen außerhalb des Plans der Schulart weglassen
  function themenAlt(k) {
    var u = k && F[k.fach] && F[k.fach].umbenannt;
    if (!u || !Array.isArray(k.themen)) return;
    var sa = kursSa(k), a = [], erlaubt = alleThemen(k.fach, sa), alt = !istKlasse(sa) && (F[k.fach].bisher || {})[String(k.modul)], themen = k.themen;
    if (alt && alt.every(function (th) { return themen.indexOf(th) >= 0; }))
      themen = standardThemen(k.fach, k.modul, sa).concat(themen.filter(function (th) { return alt.indexOf(th) < 0; }));
    themen.forEach(function (th) { (erlaubt.indexOf(th) >= 0 ? [th] : u[th] || [th]).forEach(function (x) { if (a.indexOf(x) < 0 && (!erlaubt.length || erlaubt.indexOf(x) >= 0)) a.push(x); }); });
    k.themen = a;
  }
  // Solange die SharePoint-Freigabe fehlt, liegen alle Daten im Browser. Lumo merkt sich das und zeigt die Seite sofort,
  // statt bei jedem Öffnen auf eine Anfrage zu warten, die nicht gelingen kann (nach einem Tag Pause bis zu 20 s).
  // Im Hintergrund wird weiter geprüft: Ist die Freigabe da, verwendet Lumo ab dem nächsten Öffnen SharePoint.
  var SPM = "lumo.speicher", SPM_TAGE = 7;
  function ohneFreigabeGemerkt() {
    try { var m = JSON.parse(localStorage.getItem(SPM)); return !!m && m.art === "lokal" && Date.now() - m.ts < SPM_TAGE * 864e5; } catch (e) { return false; }
  }
  function speicherMerken(f) {
    try {
      var alt = JSON.parse(localStorage.getItem(SPM));
      if (!f) localStorage.setItem(SPM, JSON.stringify({ art: "sp", ts: Date.now() }));
      // War SharePoint in diesem Browser schon einmal verbunden, ist ein Fehler nur vorübergehend: nie auf „lokal“ zurückfallen
      else if (f.freigabe && !(alt && alt.art === "sp")) localStorage.setItem(SPM, JSON.stringify({ art: "lokal", ts: Date.now() }));
    } catch (e) {}
  }
  // Name aus dem Microsoft-Profil dieses Kontos (für die Begrüßung), wird beim Abmelden gelöscht
  var PROFIL = "lumo.profil";
  function profilGemerkt() { try { var p = JSON.parse(localStorage.getItem(PROFIL)); return p && p.konto === ich() ? p.profil : null; } catch (e) { return null; } }
  function profilMerken() { try { localStorage.setItem(PROFIL, JSON.stringify({ konto: ich(), profil: { displayName: profil.displayName, givenName: profil.givenName } })); } catch (e) {} }
  function lokalStarten() {
    spFehler = freigabeFehler(); daten = ldbLesen(); themenAltAlle();
    token(SP_SCOPES).then(function () { speicherMerken(null); }, function () {});
  }
  async function zeileNeu(art, kurs, inhalt) {
    if (lokal()) {
      var a = ldbLesen();
      a.push({ id: "l" + Date.now().toString(36) + Math.random().toString(36).slice(2, 6), art: art, kurs: kurs || "", inhalt: inhalt, von: ich(), name: meinName(), am: new Date().toISOString() });
      ldbSchreiben(a); return;
    }
    await spBereit();
    await graph(itemsPfad(), { method: "POST", body: { fields: { Title: kurs || art, Art: art, Kurs: kurs || "", Inhalt: JSON.stringify(inhalt) } } });
    await laden();
  }
  async function zeileAendern(z, inhalt) {
    if (lokal()) { var a = ldbLesen(); a.forEach(function (x) { if (x.id === z.id) x.inhalt = inhalt; }); ldbSchreiben(a); return; }
    await graph(itemsPfad() + "/" + z.id + "/fields", { method: "PATCH", body: { Inhalt: JSON.stringify(inhalt) } });
    await laden();
  }
  async function zeilenLoeschen(zeilen) {
    var ids = zeilen.map(function (z) { return z.id; });
    if (lokal()) { ldbSchreiben(ldbLesen().filter(function (x) { return ids.indexOf(x.id) < 0; })); return; }
    for (var i = 0; i < ids.length; i++) { try { await graph(itemsPfad() + "/" + ids[i], { method: "DELETE" }); } catch (e) { console.warn(e); } }
    await laden();
  }
  // Lehrkraft: Liste anlegen, falls sie fehlt
  async function einrichten() {
    var siteId = SP.siteId || (await graph("/sites/" + SP.host + ":" + SP.sitePath + "?$select=id")).id;
    await graph("/sites/" + siteId + "/lists", { method: "POST", body: {
      displayName: SP.liste, list: { template: "genericList" },
      columns: [{ name: "Art", text: {} }, { name: "Kurs", text: {} }, { name: "Inhalt", text: { allowMultipleLines: true } }]
    } });
    spIds = null; await laden();
  }

  function ich() { return konto.username.toLowerCase(); }
  function meinName() { return (profil && profil.displayName) || konto.name || konto.username; }
  function profilZeile() { return daten.find(function (d) { return d.art === "profil" && d.von === ich(); }); }
  function meineFaecher() { var p = profilZeile(); return ((p && p.inhalt.faecher) || []).filter(function (f) { return F[f]; }); }
  function kursZeile(id) { return daten.find(function (d) { return d.art === "kurs" && d.kurs === id; }); }
  function eigeneKursZeilen() { return daten.filter(function (d) { return d.art === "kurs" && d.von === ich(); }); }
  function beitritte(id) { return daten.filter(function (d) { return d.art === "beitritt" && d.kurs === id; }); }
  function meineBeitritte() { return daten.filter(function (d) { return d.art === "beitritt" && d.von === ich(); }); }
  // Kurse aus Sicht der Studierenden: aktuelle Kursdaten, wenn lesbar, sonst die Kopie vom Beitritt
  function meineKurse() {
    var ids = {}, out = [];
    meineBeitritte().forEach(function (b) {
      if (ids[b.kurs]) return; ids[b.kurs] = 1;
      var z = kursZeile(b.kurs);
      out.push(z ? z.inhalt : (b.inhalt.kurs || { id: b.kurs, name: b.kurs, fach: "", modul: "" }));
    });
    return out;
  }
  function nachName(a, b) { return String(a.name || "").localeCompare(String(b.name || ""), "de"); }

  async function beitreten(k) {
    if (meineBeitritte().some(function (b) { return b.kurs === k.id; })) return { ok: true, text: "Sie sind bereits im Kurs „" + k.name + "“." };
    try {
      var kopie = { id: k.id, fach: k.fach, modul: k.modul, name: k.name, semester: k.semester || "", schulart: kursSa(k), variante: k.variante || "", zweig: zweigVon(k) || undefined, themen: k.themen || [], lehrer: { name: (k.lehrer && k.lehrer.name) || "" }, archiviert: !!k.archiviert };
      if (techVon(k)) kopie.tech = techVon(k);
      await zeileNeu("beitritt", k.id, { name: meinName(), email: konto.username, kurs: kopie });
      return { ok: true, text: "Willkommen im Kurs „" + k.name + "“!" + (lokal() ? " (vorerst nur in diesem Browser gespeichert)" : "") };
    } catch (e) {
      console.warn(e);
      return { ok: false, text: "Der Beitritt konnte nicht gespeichert werden: " + e.message };
    }
  }
  async function beitretenMitCode(code) {
    code = String(code || "").trim().toUpperCase().replace(/[^A-Z0-9]/g, "");
    if (!code) return { ok: false, text: "Bitte geben Sie den Kurscode ein." };
    var z = kursZeile(code);
    if (!z) return { ok: false, text: "Einen Kurs mit dem Code „" + code + "“ finde ich nicht. Scannen Sie bitte den QR-Code oder öffnen Sie den Link Ihrer Lehrkraft." };
    return beitreten(z.inhalt);
  }
  // Wer von der Lehrkraft per Name oder Adresse eingetragen wurde, ist nach der Anmeldung automatisch im Kurs
  async function einladungenAnnehmen() {
    var neu = [];
    var offen = daten.filter(function (d) {
      return d.art === "kurs" && (d.inhalt.eingeladen || []).indexOf(ich()) >= 0 && !meineBeitritte().some(function (b) { return b.kurs === d.kurs; });
    });
    for (var i = 0; i < offen.length; i++) { var r = await beitreten(offen[i].inhalt); if (r.ok) neu.push(offen[i].inhalt.name); }
    return neu;
  }
  async function beitrittAusfuehren(hs) {
    var alt = /^#beitritt-([A-Za-z0-9-]+)$/.exec(hs);
    if (alt) return { ok: false, text: "Dieser Beitrittslink stammt aus der ersten Testversion und gilt nicht mehr. Bitte scannen Sie den neuen QR-Code Ihrer Lehrkraft." };
    var m = /^#k=([A-Za-z0-9_-]+)$/.exec(hs), k = m && linkLesen(m[1]);
    if (!k) return { ok: false, text: "Dieser Beitrittslink ist unvollständig. Bitte scannen Sie den QR-Code noch einmal." };
    var z = kursZeile(k.id);
    return beitreten(z ? z.inhalt : k);
  }

  function spStatus() {
    if (!spFehler) return h("li", { text: "✅ Speicher in SharePoint verbunden (" + SP.sitePath + ", Liste " + SP.liste + ")" });
    return h("li", { text: "⚠️ SharePoint: " + spFehler.message + " Kurse werden vorerst nur in diesem Browser gespeichert." });
  }

  // Sitzung für die Fach-Werkzeuge (z. B. physik.html) ablegen
  // modul = Modul der Aufgabenbank; label, l (Mehrzahl) und e (Einzahl) für Anzeige und Begriffe in den Werkzeugen
  // sek = Schulstufe (1 = Mittelschule und AHS-Unterstufe, 2 = Oberstufe und Abendgymnasium),
  // stufen = Klassen bzw. Module derselben Schulstufe mit ihren Themen (für „Aufgaben aus allen Klassen“)
  function kursSek(k) { var sa = kursSa(k); return istKlasse(sa) && +k.modul <= 4 ? 1 : 2; }
  function kursStufen(k) {
    var sa = kursSa(k), p = plan(k.fach, sa, zweigVon(k)), sek = kursSek(k), o = {};
    if (!istKlasse(sa)) return p;
    Object.keys(p).forEach(function (n) { if ((+n <= 4 ? 1 : 2) === sek) o[n] = p[n]; });
    return o;
  }
  function kursKurz(k) {
    var sa = kursSa(k), b = B(sa);
    return { id: k.id, name: k.name, fach: k.fach, modul: bankModul(k), label: kursLabel(k), schulart: sa, l: b.lernende, e: b.einzel, themen: k.themen || [], archiviert: !!k.archiviert,
      stufe: b.stufe, nr: String(k.modul), sek: kursSek(k), stufen: kursStufen(k), kopieVon: k.kopieVon || "", voll: !!k.voll, zweig: zweigVon(k), tech: techVon(k) };
  }
  /* Namen für „Fassungen zuteilen“ (tools/fassungen.js): zuerst die Beigetretenen, dann die Eingeladenen (nur Adresse) */
  function teilnehmende(k) {
    var bt = beitritte(k.id).sort(nachName), da = bt.map(function (b) { return b.von; });
    return bt.map(function (b) { return { e: b.von, n: b.name || b.von }; }).concat((k.eingeladen || []).filter(function (a) { return da.indexOf(a) < 0; }).map(function (a) { return { e: a, n: "" }; }));
  }
  function sitzungSchreiben(alsLehrkraft) {
    if (!konto) return;
    var kurse = alsLehrkraft ? eigeneKursZeilen().map(function (z) { return z.inhalt; }) : meineKurse();
    localStorage.setItem("lumo.sitzung", JSON.stringify({
      name: meinName(), email: konto.username, lehrkraft: istLehrkraft(), schule: schulName(),
      kurse: kurse.map(function (k) { var o = kursKurz(k); if (alsLehrkraft) { o.n = beitritte(k.id).length; if (kursSek(k) === 1) o.teil = teilnehmende(k); } return o; }), ts: Date.now()
    }));
  }
  function abmeldenUndAufraeumen() { localStorage.removeItem("lumo.sitzung"); localStorage.removeItem(PROFIL); abmelden(); }
  function werkzeugLink(k, extra) {
    var w = F[k.fach] && F[k.fach].werkzeuge;
    if (!w) return null;
    return w + "?v=" + WV + "&kurs=" + encodeURIComponent(k.id) + (extra || "");
  }

  // ---------- 6) Ansichten ----------
  function kopf(rolle) {
    var sn = schulName(), mk = document.querySelector(".brand span"), fu = document.querySelector(".foot");
    if (mk) mk.textContent = sn;
    if (fu) fu.textContent = "Lumo · Testversion 0.3 · " + sn;
    document.title = "Lumo – " + sn;
    who.replaceChildren(h("span", { text: konto.username + (rolle ? " · " + rolle : "") }), h("button", { class: "sec abmelden", type: "button", title: "Abmelden", on: { click: abmeldenUndAufraeumen } }, abmeldeSymbol(), h("span", { class: "abtext", text: "Abmelden" })));
  }
  function vorname() { return (profil && profil.givenName) || (konto.name || "").split(" ")[0] || ""; }
  function meldungBox(m) { return m ? h("div", { class: "msg " + (m.ok ? "ok" : "warn"), text: m.text }) : null; }
  function knopf(text, fn, cls) {
    return h("button", { class: cls || "", type: "button", text: text, on: { click: async function (e) {
      var b = e.currentTarget; b.disabled = true;
      try { await fn(b); } finally { if (b.isConnected) b.disabled = false; }
    } } });
  }
  // Zweistufiges Bestätigen ohne Browser-Dialog
  function sicherKnopf(text, frage, fn, cls) {
    var b = h("button", { class: cls || "sec", type: "button", text: text });
    b.addEventListener("click", async function () {
      if (!b.dataset.frage) { b.dataset.frage = "1"; b.textContent = frage; b.classList.add("dng"); setTimeout(function () { if (b.isConnected) { delete b.dataset.frage; b.textContent = text; b.classList.remove("dng"); } }, 5000); return; }
      b.disabled = true; await fn();
    });
    return b;
  }
  function qrBild(text, alt) {
    var qr = qrcode(0, "M"); qr.addData(text); qr.make();
    return h("img", { class: "qrimg", alt: alt, src: qr.createDataURL(6, 2) });
  }
  function technikKarte(rolleOk) {
    var schule = schuleErkannt();
    var d = h("details", { class: "card" }, h("summary", { text: "Technischer Test" }),
      h("ul", { class: "check" },
        h("li", { text: "✅ Anmeldung bei Microsoft erfolgreich" }),
        h("li", { text: (schule ? "✅ Schule erkannt: " + schule.name + " (" + konto.username + ")" : "⚠️ Schule nicht hinterlegt (" + konto.username + "), Schulart: " + B().name) }),
        rolleOk ? h("li", { text: "✅ Rolle „Lehrkraft“ erkannt" }) : null,
        h("li", { text: profil ? "✅ Profil über Microsoft Graph gelesen (" + (profil.displayName || "") + ")" : profilFehler ? "⚠️ Profil konnte nicht gelesen werden (Berechtigung User.Read?)" : "⏳ Profil wird gelesen …" }),
        spStatus()));
    if (rolleOk && spFehler) {
      if (spFehler.freigabe) {
        d.appendChild(h("p", { class: "msg warn", text: "Lumo darf noch nicht in SharePoint speichern: Die IT muss für die App „Lumo – Abendgymnasium Linz“ die Berechtigung „Sites.Selected“ freigeben (Administrator-Zustimmung in Entra) und der App Schreibrechte auf die Website /sites/Lumo geben. Bis dahin speichert Lumo nur im jeweiligen Browser." }));
      } else if (spFehler.status === 404) {
        d.appendChild(h("p", { class: "msg warn", text: "Die SharePoint-Liste „" + SP.liste + "“ gibt es noch nicht." }));
        d.appendChild(knopf("Liste jetzt anlegen", async function () { try { await einrichten(); } catch (err) { spFehler = err; } route(); }));
      }
    }
    if (rolleOk) d.appendChild(h("p", { class: "muted small" }, "Ansicht für " + B().lernende + ": ", h("a", { href: "#studierende", text: "so sieht Lumo für " + B().lernende + " aus" })));
    return d;
  }

  function startSeite(hinweis) {
    who.replaceChildren();
    var p = sessionStorage.getItem(PENDING), k = null, m = p && /^#k=([A-Za-z0-9_-]+)$/.exec(p);
    if (m) k = linkLesen(m[1]);
    show(h("div", { class: "card hero" },
      h("h1", { text: "Sind Sie nachtaktiv?" }),
      h("p", { text: "Lumo ist die Lern-App des Abendgymnasiums Linz. Melden Sie sich mit Ihrem Schulkonto an." }),
      hinweis ? h("div", { class: "msg warn", text: hinweis }) : null,
      k ? h("div", { class: "msg ok", text: "Nach der Anmeldung treten Sie dem Kurs „" + k.name + "“ bei." }) : null,
      h("button", { on: { click: anmelden } }, msLogo(), "Mit Schulkonto anmelden"),
      h("p", { class: "muted", style: "margin:16px 0 0;font-size:.85rem", text: "vorname.zuname@" + C.schulDomain })));
  }

  // ----- Studierende -----
  var letzteMeldung = null;
  function hauptSeite(meldung) {
    if (meldung !== undefined) letzteMeldung = meldung; else meldung = letzteMeldung;
    kopf(istLehrkraft() ? "Ansicht " + B().lernende : "");
    sitzungSchreiben(false);
    var kurse = meineKurse().sort(nachName);
    var aktiv = kurse.filter(function (k) { return !k.archiviert; }), archiv = kurse.filter(function (k) { return k.archiviert; });
    function zeile(k, alt) {
      var wl = werkzeugLink(k);
      return h("li", null,
        h("div", null, h("div", { class: "fach", text: k.fach || "" }), h("b", { text: k.name }),
          h("div", { class: "muted small", text: [kursInfo(k), k.lehrer && k.lehrer.name ? "bei " + k.lehrer.name : ""].filter(Boolean).join(" · ") })),
        h("div", { class: "row" },
          wl ? h("a", { class: "btn" + (alt ? " sec" : ""), href: wl, text: alt ? "Wiederholen →" : "Üben →" }) : h("span", { class: "muted small", text: "Inhalte folgen" }),
          sicherKnopf("Austragen", "Wirklich austragen?", async function () { await zeilenLoeschen(meineBeitritte().filter(function (b) { return b.kurs === k.id; })); hauptSeite(null); }, "leise")));
    }
    var eingabe = h("input", { type: "text", class: "code", placeholder: "z. B. K7QF3M", "aria-label": "Kurscode", autocomplete: "off" });
    var form = h("form", { class: "row", on: { submit: async function (e) { e.preventDefault(); var b = form.querySelector("button"); b.disabled = true; hauptSeite(await beitretenMitCode(eingabe.value)); } } },
      eingabe, h("button", { type: "submit", text: "Beitreten" }));
    show(
      h("div", { class: "card" },
        h("h2", { text: "Hallo " + vorname() + "!" }),
        meldungBox(meldung),
        istLehrkraft() ? h("p", { class: "muted small" }, "Sie sehen Lumo gerade so wie " + B().lernende + ". ", h("a", { href: "#", text: "Zurück zur Lehrkraft-Ansicht" })) : null,
        h("h2", { class: "unter", text: "Meine aktuellen Kurse" }),
        aktiv.length ? h("ul", { class: "kurse" }, ...aktiv.map(function (k) { return zeile(k, false); }))
          : h("p", { class: "muted", text: "Sie sind noch in keinem aktuellen Kurs. Scannen Sie den QR-Code Ihrer Lehrkraft oder geben Sie den Kurscode ein." }),
        archiv.length ? h("details", { class: "archiv" }, h("summary", { text: "Frühere Kurse (" + archiv.length + ") – zum Wiederholen" + (B().matura ? ", z. B. für die Matura" : "") }),
          h("ul", { class: "kurse" }, ...archiv.map(function (k) { return zeile(k, true); }))) : null),
      h("div", { class: "card" }, h("h2", { text: "Einem Kurs beitreten" }),
        h("p", { class: "muted small", text: "Am einfachsten scannen Sie den QR-Code Ihrer Lehrkraft. Den Kurscode finden Sie unter dem QR-Code." }), form),
      technikKarte(false)
    );
  }

  // ----- Lehrkräfte: Fächer -----
  function faecherWahl() {
    kopf("Lehrkraft");
    var gewaehlt = meineFaecher(), boxen = {};
    var liste = h("div", { class: "wahl" }, ...Object.keys(F).map(function (f) {
      boxen[f] = h("input", { type: "checkbox", value: f });
      if (gewaehlt.indexOf(f) >= 0) boxen[f].checked = true;
      return h("label", { class: "wahlfeld" }, boxen[f], h("span", null, h("b", { text: f }), h("span", { class: "muted small", text: F[f].beschreibung })));
    }));
    var fehler = h("p", { class: "msg warn", hidden: "" });
    // Schulart: automatisch erkannt, bei Bedarf umstellbar
    var schule = schuleErkannt(), auto = schulartAuto();
    var saSel = h("select", { "aria-label": "Schulart" },
      h("option", { value: "", text: "Automatisch: " + SA[auto].name + " (" + SA[auto].art + ")" }),
      ...Object.keys(SA).map(function (x) { return h("option", { value: x, text: SA[x].name + " (" + SA[x].art + ")" }); }));
    saSel.value = schulartGewaehlt();
    show(h("div", { class: "card" },
      h("h2", { text: profilZeile() ? "Meine Schule und Fächer" : "Willkommen, " + vorname() + "! Welche Fächer unterrichten Sie?" }),
      h("h3", { text: "Schulart" }),
      h("p", { class: "muted small", style: "margin:0 0 8px", text: schule
        ? "Lumo hat Ihre Schule erkannt: " + schule.name + ". Die Schulart bestimmt, ob Kurse nach Modulen und Semestern oder nach Klassen und Schuljahren angelegt werden, welche Themen vorgeschlagen werden und ob Lumo von Studierenden oder Schüler:innen spricht. Ändern Sie sie nur, wenn sie nicht stimmt."
        : "Ihre Schule ist in Lumo noch nicht hinterlegt. Bitte prüfen Sie die Schulart. Sie bestimmt, ob Kurse nach Modulen und Semestern oder nach Klassen und Schuljahren angelegt werden und welche Themen vorgeschlagen werden." }),
      saSel,
      h("p", { class: "muted small", style: "margin:6px 0 0", text: "Bestehende Kurse behalten ihre Schulart." }),
      h("h3", { text: "Fächer" }),
      h("p", { class: "muted", text: "Lumo zeigt Ihnen nur diese Fächer. Sie können das jederzeit ändern." }),
      liste, fehler,
      h("div", { class: "row" },
        knopf("Speichern", async function () {
          var wahl = Object.keys(boxen).filter(function (f) { return boxen[f].checked; });
          if (!wahl.length) { fehler.textContent = "Bitte wählen Sie mindestens ein Fach."; fehler.hidden = false; return; }
          var p = profilZeile(), neu = { faecher: wahl, schulart: saSel.value };
          try { if (p) await zeileAendern(p, Object.assign({}, p.inhalt, neu)); else await zeileNeu("profil", "", neu); }
          catch (e) { fehler.textContent = "Speichern fehlgeschlagen: " + e.message; fehler.hidden = false; return; }
          location.hash = ""; route();
        }),
        profilZeile() ? h("a", { class: "btn sec", href: "#", text: "Abbrechen" }) : null)));
  }

  // ----- Lehrkräfte: Übersicht -----
  function lehrerStart() {
    kopf("Lehrkraft");
    sitzungSchreiben(true);
    var alle = eigeneKursZeilen().map(function (z) { return z.inhalt; }).sort(nachName);
    // Das ganze Kurskästchen ist ein Link in den Kurs
    function zeile(k) {
      var n = beitritte(k.id).length;
      return h("li", { class: "klick" },
        h("a", { class: "kurslink", href: kursEinstieg(k) },
          h("span", null, h("b", { text: k.name }), h("span", { class: "muted small", text: kursInfo(k) + " · " + n + (n === 1 ? " Person" : " Personen") })),
          h("span", { class: "pfeil", "aria-hidden": "true", text: "›" })));
    }
    var karten = meineFaecher().map(function (f) {
      var ks = alle.filter(function (k) { return k.fach === f; });
      var aktiv = ks.filter(function (k) { return !k.archiviert; }), archiv = ks.filter(function (k) { return k.archiviert; });
      var w = F[f].werkzeuge;
      return h("div", { class: "card" },
        h("div", { class: "row kopfzeile" }, h("h2", { text: f }), h("a", { class: "btn", href: "#neu=" + encodeURIComponent(f), text: "+ Neuen Kurs anlegen" })),
        aktiv.length ? h("ul", { class: "kurse" }, ...aktiv.map(zeile)) : h("p", { class: "muted", text: "Noch kein aktueller Kurs. Legen Sie z. B. „" + kursName(f, modulNummern(f)[0] || 1, istKlasse() ? "A" : "", zeitraumListe()[0], meineSchulart()) + "“ an." }),
        archiv.length ? h("details", { class: "archiv" }, h("summary", { text: "Archiv (" + archiv.length + ")" }), h("ul", { class: "kurse" }, ...archiv.map(zeile))) : null,
        w ? null : h("p", { class: "muted small", style: "margin:14px 0 0", text: F[f].beschreibung }));
    });
    show(
      h("div", { class: "card" }, h("h2", { text: "Hallo " + vorname() + "!" }),
        h("p", { class: "muted", style: "margin:0" }, "Ihre Fächer: " + meineFaecher().join(", ") + " · Schulart: " + B().name + " · ", h("a", { href: "#faecher", text: "Ändern" })),
        lokal() ? h("p", { class: "msg warn small", style: "margin:12px 0 0", text: "Testbetrieb: Kurse werden vorerst nur in diesem Browser gespeichert, bis die IT die SharePoint-Freigabe erteilt." }) : null),
      ...karten,
      technikKarte(true)
    );
  }

  // ----- Lehrkräfte: Kurs anlegen oder bearbeiten -----
  function kursForm(id, fach0) {
    kopf("Lehrkraft");
    var z = id ? kursZeile(id) : null;
    if (id && (!z || z.von !== ich())) return lehrerStart();
    var k = z ? JSON.parse(JSON.stringify(z.inhalt)) : null;
    var faecher = meineFaecher();
    var sa = k ? kursSa(k) : meineSchulart(), b = B(sa), kl = istKlasse(sa);
    var s = {
      fach: k ? k.fach : (faecher.indexOf(fach0) >= 0 ? fach0 : faecher[0]),
      modul: k ? String(k.modul) : null, variante: k ? k.variante || "" : (kl ? "A" : ""), semester: k ? k.semester : zeitraumListe(sa)[0],
      themen: k ? k.themen.slice() : null, name: k ? k.name : "", nameHand: !!k, kopieVon: "",
      tech: techVon(k) || TECH.map(function (x) { return x[0]; })
    };
    if (!s.fach) return faecherWahl();
    if (!s.modul) s.modul = modulNummern(s.fach, sa)[0];
    s.zweig = k ? zweigVon(k) : zweigStandard(s.fach, s.modul, sa);
    if (!s.themen) s.themen = standardThemen(s.fach, s.modul, sa, s.zweig);

    function auswahl(werte, aktuell, onch, label) {
      var sel = h("select", { "aria-label": label });
      werte.forEach(function (w) { var o = h("option", { value: w[0], text: w[1] }); if (String(w[0]) === String(aktuell)) o.selected = true; sel.appendChild(o); });
      sel.addEventListener("change", function () { onch(sel.value); });
      return sel;
    }
    var nameIn = h("input", { type: "text", value: s.name, "aria-label": "Kursname", maxlength: "60" });
    nameIn.addEventListener("input", function () { s.name = nameIn.value; s.nameHand = true; });
    function nameAuto() { if (!s.nameHand) { s.name = kursName(s.fach, s.modul, s.variante, s.semester, sa); nameIn.value = s.name; } }
    var themenBox = h("div");
    function themenZeichnen() {
      var std = standardThemen(s.fach, s.modul, sa, s.zweig), pl = plan(s.fach, sa, s.zweig);
      function box(th) {
        var c = h("input", { type: "checkbox" }); c.checked = s.themen.indexOf(th) >= 0;
        c.addEventListener("change", function () {
          if (c.checked) { if (s.themen.indexOf(th) < 0) s.themen.push(th); } else s.themen = s.themen.filter(function (x) { return x !== th; });
          zaehler.textContent = s.themen.length + " Themengebiete ausgewählt";
        });
        return h("label", { class: "chipwahl" }, c, h("span", { text: th }));
      }
      var andere = istWiederholung(s.fach, s.modul, sa) ? [] : modulNummern(s.fach, sa).filter(function (m) { return m !== String(s.modul) && pl[m].length; });
      var extraAn = s.themen.some(function (th) { return std.indexOf(th) < 0; });
      var zaehler = h("p", { class: "muted small", text: s.themen.length + " Themengebiete ausgewählt" });
      var det = h("details", null, h("summary", { text: "Themengebiete aus anderen " + (kl ? "Klassen" : "Modulen") + " dazunehmen" }),
        ...andere.map(function (m) { return h("div", null, h("div", { class: "modulkopf", text: stufeName(sa, m) }), h("div", { class: "chips" }, ...pl[m].map(box))); }));
      if (extraAn) det.open = true;
      themenBox.replaceChildren.apply(themenBox, [
        h("div", { class: "modulkopf", text: stufeName(sa, s.modul) + (istWiederholung(s.fach, s.modul, sa) ? " – Wiederholung: alle Themengebiete (nicht Benötigtes abwählen)" : " (Standard)") }),
        h("div", { class: "chips" }, ...std.map(box)),
        andere.length ? det : null, zaehler,
        themenVorlaeufig(s.fach, sa) ? h("p", { class: "muted small", text: "Hinweis: Die Themenliste für " + s.fach + (kl ? " (" + b.name + ")" : "") + " ist ein erster Entwurf nach dem Lehrplan. Wählen Sie ab oder dazu, was Sie brauchen." }) : null].filter(Boolean));
    }
    var techBox = h("div");
    function techZeichnen() {
      if (!hatTech(s.fach)) { techBox.replaceChildren(); return; }
      techBox.replaceChildren(
        h("h3", { text: "Technologie" }),
        h("div", { class: "chips", role: "group", "aria-label": "Technologie im Kurs" }, ...TECH.map(function (x) {
          var c = h("input", { type: "checkbox" }); c.checked = s.tech.indexOf(x[0]) >= 0;
          c.addEventListener("change", function () {
            if (c.checked) { if (s.tech.indexOf(x[0]) < 0) s.tech.push(x[0]); } else s.tech = s.tech.filter(function (t) { return t !== x[0]; });
          });
          return h("label", { class: "chipwahl" }, c, h("span", { text: x[1] }));
        })),
        h("p", { class: "muted small", style: "margin:6px 0 0", text: "Lernpfade und Lösungen zeigen nur die Befehle der gewählten Programme. Sind alle gewählt, stehen sie nebeneinander." }));
    }
    // Physik in der AHS-Oberstufe: Gymnasium oder Realgymnasium
    var zweigBox = h("div");
    function neuerZweig() { s.zweig = zweigStandard(s.fach, s.modul, sa) || (hatZweig(s.fach, s.modul, sa) ? s.zweig : ""); zweigZeichnen(); }
    function zweigZeichnen() {
      if (!hatZweig(s.fach, s.modul, sa)) { zweigBox.replaceChildren(); return; }
      zweigBox.replaceChildren(
        h("label", { class: "block" }, h("span", { text: "Zweig" }), auswahl(ZWEIGE, s.zweig, function (v) {
          s.zweig = v; s.themen = standardThemen(s.fach, s.modul, sa, s.zweig); themenZeichnen();
        }, "Zweig")),
        h("p", { class: "muted small", style: "margin:4px 0 14px", text: "Im Realgymnasium gibt es mehr Physikstunden und mehr Lehrstoff. Die zusätzlichen Lernpfade sind dort von Anfang an dabei, im Gymnasium stehen sie zum Einblenden bereit." }));
    }
    var modulSel = h("span"), varSel = h("span");
    function varZeichnen() {
      varSel.replaceChildren(kl ? auswahl(BUCHSTABEN, s.variante, function (v) { s.variante = v; nameAuto(); }, "Klassenbuchstabe")
        : auswahl(VARIANTEN, s.variante === "f" ? "f" : "", function (v) { s.variante = v; nameAuto(); }, "Kursart"));
    }
    // Neuer Kurs: Inhalte (Aufgabenpakete, Lernpfade) aus einem eigenen Kurs desselben Fachs übernehmen
    var kopieBox = h("div");
    function kopieZeichnen() {
      if (k) return;
      var qs = eigeneKursZeilen().map(function (z) { return z.inhalt; })
        .filter(function (x) { return x.fach === s.fach && kursSa(x) === sa; })
        .sort(function (a, b) { return (a.archiviert - b.archiviert) || String(b.erstellt || "").localeCompare(String(a.erstellt || "")); });
      if (!qs.some(function (x) { return x.id === s.kopieVon; })) s.kopieVon = "";
      if (!qs.length) { kopieBox.replaceChildren(); return; }
      var hatW = !!F[s.fach].werkzeuge;
      kopieBox.replaceChildren(
        h("label", { class: "block" }, h("span", { text: "Inhalte aus bestehendem Kurs übernehmen" }),
          auswahl([["", "Nein, neu beginnen"]].concat(qs.map(function (x) { return [x.id, x.name + (x.archiviert ? " (archiviert)" : "")]; })), s.kopieVon, function (v) {
            s.kopieVon = v;
            var q = qs.filter(function (x) { return x.id === v; })[0];
            if (q) {
              s.modul = String(q.modul); s.themen = (q.themen || []).slice();
              s.variante = kl ? (q.variante || "") : (q.variante === "f" ? "f" : "");
              s.zweig = zweigVon(q);
              if (!s.themen.length) s.themen = standardThemen(s.fach, s.modul, sa, s.zweig);
              s.tech = techVon(q) || TECH.map(function (x) { return x[0]; });
              modulZeichnen(); varZeichnen(); zweigZeichnen(); themenZeichnen(); techZeichnen(); nameAuto();
            }
            kopieZeichnen();
          }, "Inhalte übernehmen aus")),
        h("p", { class: "muted small", style: "margin:4px 0 12px", text: s.kopieVon
          ? (hatW ? "Alle Aufgabenpakete und Lernpfade werden in den neuen Kurs kopiert (Abgabefristen werden geleert, Aufgabenpakete sind zuerst ausgeblendet). " : "") + b.stufe + " und Themengebiete werden übernommen. " + b.lernende + ", Abgaben und " + pruefungen(s.fach) + " bleiben im alten Kurs."
          : "Praktisch für ein neues " + b.zeitraum + ": " + (hatW ? "Aufgabenpakete und Lernpfade" : "Themengebiete") + " eines früheren Kurses mitnehmen (ohne " + b.lernende + ")." + (hatW ? " Sonst sind die vorbereiteten Lernpfade von Lumo gleich eingeblendet, die Aufgabenpakete blenden Sie nach und nach ein." : "") }));
    }
    function modulZeichnen() {
      modulSel.replaceChildren(auswahl(modulNummern(s.fach, sa).map(function (m) { return [m, stufeName(sa, m)]; }), s.modul, function (v) {
        s.modul = v; neuerZweig(); s.themen = standardThemen(s.fach, s.modul, sa, s.zweig); nameAuto(); themenZeichnen();
      }, b.stufe));
    }
    var fachFeld = k || faecher.length < 2 ? h("b", { text: s.fach }) : auswahl(faecher.map(function (f) { return [f, f]; }), s.fach, function (v) {
      s.fach = v; s.modul = modulNummern(v, sa)[0]; neuerZweig(); s.themen = standardThemen(s.fach, s.modul, sa, s.zweig); s.kopieVon = ""; modulZeichnen(); nameAuto(); themenZeichnen(); kopieZeichnen(); techZeichnen();
    }, "Fach");
    var semWerte = zeitraumListe(sa); if (s.semester && semWerte.indexOf(s.semester) < 0) semWerte.unshift(s.semester);
    var fehler = h("p", { class: "msg warn", hidden: "" });
    modulZeichnen(); varZeichnen(); zweigZeichnen(); kopieZeichnen(); themenZeichnen(); techZeichnen(); nameAuto();

    async function speichern() {
      s.name = nameIn.value.trim();
      if (!s.name) { fehler.textContent = "Bitte geben Sie dem Kurs einen Namen."; fehler.hidden = false; return; }
      if (!s.themen.length) { fehler.textContent = "Bitte wählen Sie mindestens ein Themengebiet."; fehler.hidden = false; return; }
      if (hatTech(s.fach) && !s.tech.length) { fehler.textContent = "Bitte wählen Sie mindestens ein Programm bei „Technologie“."; fehler.hidden = false; return; }
      var basis = std0();
      var neu = Object.assign({}, k || {}, { fach: s.fach, modul: s.modul, variante: s.variante, semester: s.semester, name: s.name, schulart: sa,
        themen: basis.concat(s.themen.filter(function (th) { return basis.indexOf(th) < 0; })).filter(function (th) { return s.themen.indexOf(th) >= 0; }) });
      if (hatTech(s.fach) && techVon({ tech: s.tech })) neu.tech = techVon({ tech: s.tech }); else delete neu.tech;
      if (hatZweig(s.fach, s.modul, sa) && s.zweig) neu.zweig = s.zweig; else delete neu.zweig;
      try {
        if (z) await zeileAendern(z, neu);
        else {
          Object.assign(neu, { id: neueId(), archiviert: false, lehrer: { name: meinName(), email: konto.username }, eingeladen: [], erstellt: new Date().toISOString() });
          if (s.kopieVon) neu.kopieVon = s.kopieVon;
          else neu.voll = true;   // Werkzeug-Seite füllt den Kurs beim ersten Öffnen mit den Lernpfaden von Lumo (tools/kurs.js)
          await zeileNeu("kurs", neu.id, neu);
        }
      } catch (e) { fehler.textContent = "Speichern fehlgeschlagen: " + e.message; fehler.hidden = false; return; }
      if (z) { kursMeldung = { ok: true, text: "Gespeichert." }; return kursForm(id); }
      sitzungSchreiben(true);
      if (werkzeugLink(neu)) location.href = kursEinstieg(neu); else location.hash = "#kurs=" + neu.id;
    }
    var meldung = kursMeldung; kursMeldung = null;
    async function inhaltSetzen(neu, text) { await zeileAendern(z, Object.assign({}, kursZeile(id).inhalt, neu)); kursMeldung = text ? { ok: true, text: text } : null; kursForm(id); }
    // Reihenfolge: zuerst die Themen in Katalogreihenfolge (eigenes Modul, dann die anderen)
    function std0() {
      var a = standardThemen(s.fach, s.modul, sa, s.zweig);
      alleThemen(s.fach, sa, s.zweig).forEach(function (th) { if (a.indexOf(th) < 0) a.push(th); });
      return a;
    }
    show(k ? kursKopf(k, "einstellungen") : null, meldungBox(meldung), h("div", { class: "card" },
      k ? null : h("p", { class: "small", style: "margin:0 0 8px" }, h("a", { href: "#", text: "← zurück" })),
      h("h2", { text: k ? "Kurs bearbeiten" : "Neuen Kurs anlegen" }),
      kopieBox,
      h("div", { class: "formgrid" },
        h("label", null, h("span", { text: "Fach" }), fachFeld),
        h("label", null, h("span", { text: b.stufe }), modulSel),
        h("label", null, h("span", { text: kl ? "Klassenbuchstabe" : "Kursart" }), varSel),
        h("label", null, h("span", { text: b.zeitraum }), auswahl(semWerte.map(function (x) { return [x, x]; }), s.semester, function (v) { s.semester = v; nameAuto(); }, b.zeitraum))),
      zweigBox,
      h("label", { class: "block" }, h("span", { text: "Kursname" }), nameIn),
      h("p", { class: "muted small", style: "margin:4px 0 0", text: kl
        ? "Wird aus Fach, Klasse und Schuljahr gebildet, z. B. „" + kursName(s.fach, "3", "B", zeitraumListe(sa)[0], sa) + "“. Sie können ihn frei ändern."
        : "Wird aus Fach, Modul, Kursart und Semester gebildet, z. B. „Ph2f WS 2026/27“. Sie können ihn frei ändern." }),
      h("h3", { text: "Themengebiete" }),
      themenBox, techBox, fehler,
      h("div", { class: "row", style: "margin-top:16px" }, knopf(k ? "Speichern" : "Kurs anlegen", speichern),
        k ? null : h("a", { class: "btn sec", href: "#", text: "Abbrechen" }))),
      !k ? null : h("div", { class: "card" }, h("h2", { text: "Kurs verwalten" }),
        h("p", { class: "muted small", text: k.archiviert
          ? "Der Kurs ist archiviert. " + b.lernende + " sehen ihn unter „Frühere Kurse“ und können weiter wiederholen. Neue Beitritte sind nicht vorgesehen."
          : "Am " + b.ende + " archivieren: Der Kurs rutscht bei Ihnen ins Archiv, " + b.lernende + " finden ihn weiter unter „Frühere Kurse“ zum Wiederholen." }),
        h("div", { class: "row" },
          k.archiviert ? knopf("Wiederherstellen", function () { return inhaltSetzen({ archiviert: false }, "Der Kurs ist wieder aktiv."); })
            : knopf("Archivieren", function () { return inhaltSetzen({ archiviert: true, archiviertAm: new Date().toISOString() }, "Der Kurs ist archiviert."); }, "sec"),
          sicherKnopf("Kurs löschen", "Wirklich löschen? Das kann man nicht rückgängig machen.", async function () {
            await zeilenLoeschen([kursZeile(id)].concat(beitritte(id)));
            location.hash = "";
          }))));
  }

  // ----- Lehrkräfte: Kurskopf mit Reitern (wie in den Fach-Werkzeugen) -----
  function kursEinstieg(k) { var w = werkzeugLink(k); return w ? w + "&tab=start" : "#kurs=" + k.id; }
  function kursKopf(k, aktiv) {
    var w = werkzeugLink(k), reiter = [];
    if (w) [["start", "Übersicht"], ["pfade", "Lernpfade"], ["pakete", "Aufgabenpakete"], ["test", pruefungen(k.fach)], ["bank", "Aufgabenbank"], ["auswertung", "Ergebnisse"]]
      .forEach(function (t) { reiter.push(h("a", { href: w + "&tab=" + t[0], text: t[1] })); });
    reiter.push(h("a", { href: "#kurs=" + k.id, text: B(kursSa(k)).lernende + " (" + beitritte(k.id).length + ")", class: aktiv === "studierende" ? "aktiv" : "", "aria-current": aktiv === "studierende" ? "page" : null }));
    reiter.push(h("a", { href: "#einstellungen=" + k.id, title: "Einstellungen", class: "zahnrad" + (aktiv === "einstellungen" ? " aktiv" : ""), "aria-current": aktiv === "einstellungen" ? "page" : null },
      h("span", { "aria-hidden": "true", text: "⚙" }), h("span", { class: "sr-only", text: "Einstellungen" })));
    return h("div", { class: "kurskopf" },
      h("div", { class: "band" },
        h("a", { class: "zurueck", href: "#", text: "← Alle Kurse" }),
        h("div", { class: "titel" },
          h("div", { class: "fach", text: k.fach }),
          h("h1", null, w ? h("a", { class: "kursname", href: werkzeugLink(k, "&tab=start"), title: "Zur Übersicht des Kurses", text: k.name }) : k.name, k.archiviert ? h("span", { class: "badge", text: "archiviert" }) : null),
          h("p", { class: "info", text: kursInfo(k) + " · Kurscode " + k.id }))),
      h("nav", { class: "lztabs", "aria-label": "Bereiche des Kurses" }, ...reiter));
  }

  // ----- Lehrkräfte: eine Kursseite -----
  var kursMeldung = null, hinzuOffen = null;
  function kursSeite(id) {
    kopf("Lehrkraft");
    var z = kursZeile(id);
    if (!z || z.von !== ich()) { location.hash = ""; return; }
    var k = z.inhalt, link = beitrittsLink(k), wl = werkzeugLink(k), b = B(kursSa(k));
    sitzungSchreiben(true);
    var meldung = kursMeldung; kursMeldung = null;
    var offenHier = hinzuOffen === id;
    function hinzuUmschalten() { hinzuOffen = offenHier ? null : id; kursSeite(id); if (hinzuOffen) { var el = document.getElementById("hinzu"); if (el) el.scrollIntoView({ behavior: "smooth", block: "start" }); } }
    async function inhaltSetzen(neu, text) { await zeileAendern(z, Object.assign({}, kursZeile(id).inhalt, neu)); kursMeldung = text ? { ok: true, text: text } : null; kursSeite(id); }

    // Teilnehmende
    var bt = beitritte(id).sort(nachName), dabei = bt.map(function (b) { return b.von; });
    var offen = (k.eingeladen || []).filter(function (a) { return dabei.indexOf(a) < 0; });
    var tl = h("ul", { class: "kurse" },
      ...bt.map(function (b) {
        return h("li", null, h("div", null, h("b", { text: b.name || b.von }), h("div", { class: "muted small", text: b.von + (b.am ? " · seit " + new Date(b.am).toLocaleDateString("de-AT") : "") })),
          sicherKnopf("Entfernen", "Wirklich entfernen?", async function () {
            await zeilenLoeschen(beitritte(id).filter(function (x) { return x.von === b.von; }));
            await inhaltSetzen({ eingeladen: (kursZeile(id).inhalt.eingeladen || []).filter(function (a) { return a !== b.von; }) }, (b.name || b.von) + " wurde aus dem Kurs entfernt.");
          }));
      }),
      ...offen.map(function (a) {
        return h("li", { class: "offen" }, h("div", null, h("b", { text: a }), h("div", { class: "muted small", text: "eingetragen – ist nach der ersten Anmeldung in Lumo automatisch im Kurs" })),
          knopf("Entfernen", async function () { await inhaltSetzen({ eingeladen: (kursZeile(id).inhalt.eingeladen || []).filter(function (x) { return x !== a; }) }); }, "sec"));
      }));

    var namen = h("textarea", { rows: "4", placeholder: "Max Muster\nMuster, Erika\nanna.beispiel@" + meineDomain(), "aria-label": "Namen oder Adressen, eine pro Zeile" });
    var hinzuMeldung = h("p", { class: "msg warn", hidden: "" });
    async function hinzufuegen() {
      var zeilen = namen.value.split(/[\n;]+/).map(function (x) { return x.trim(); }).filter(Boolean);
      var ok = [], falsch = [];
      zeilen.forEach(function (x) { var a = zuAdresse(x); if (a) ok.push(a); else falsch.push(x); });
      if (!ok.length) { hinzuMeldung.textContent = falsch.length ? "Daraus konnte ich keine Adresse bilden: " + falsch.join(", ") : "Bitte tragen Sie mindestens einen Namen ein."; hinzuMeldung.hidden = false; return; }
      var alt = kursZeile(id).inhalt.eingeladen || [];
      var neu = ok.filter(function (a, i) { return alt.indexOf(a) < 0 && ok.indexOf(a) === i && dabei.indexOf(a) < 0; });
      await inhaltSetzen({ eingeladen: alt.concat(neu) },
        (neu.length ? "Eingetragen: " + neu.join(", ") + "." : "Alle Genannten sind schon eingetragen.") + (falsch.length ? " Nicht erkannt: " + falsch.join(", ") + "." : ""));
    }

    var linkFeld = h("input", { type: "text", readonly: "", value: link, "aria-label": "Beitrittslink", class: "linkfeld" });
    show(
      kursKopf(k, "studierende"),
      meldungBox(meldung),
      k.archiviert || !offenHier ? null : h("div", { class: "card", id: "hinzu" },
        h("div", { class: "row kopfzeile" }, h("h2", { text: b.lernende + " hinzufügen" }), knopf("Schließen", hinzuUmschalten, "leise")),
        h("div", { class: "zwei" },
          h("div", { class: "qrbox" }, qrBild(link, "QR-Code zum Beitritt in " + k.name),
            h("div", { class: "muted small", text: "Kurscode" }), h("div", { class: "kcode", text: k.id })),
          h("div", null,
            h("h3", { text: "Per QR-Code oder Link" }),
            h("p", { class: "muted small", text: b.lernende + " scannen den Code (am Beamer oder ausgedruckt) oder öffnen den Link, melden sich mit dem Schulkonto an und sind im Kurs." }),
            linkFeld,
            h("div", { class: "row", style: "margin-top:8px" },
              knopf("Link kopieren", async function (b) { try { await navigator.clipboard.writeText(link); b.textContent = "Kopiert ✓"; } catch (e) { linkFeld.select(); } }, "sec"),
              h("a", { class: "btn sec", href: "#qr=" + k.id, text: "Am Beamer zeigen" })),
            h("h3", { text: "Per Name oder Adresse" }),
            h("p", { class: "muted small", text: "Ein Name pro Zeile. Aus „Max Muster“ wird max.muster@" + meineDomain() + " (ä → ae usw.). Bitte die Adressen danach kurz prüfen." }),
            namen, hinzuMeldung,
            h("div", { class: "row", style: "margin-top:8px" }, knopf("Hinzufügen", hinzufuegen))))),
      h("div", { class: "card" }, h("div", { class: "row kopfzeile" }, h("h2", { text: "Teilnehmende (" + bt.length + (offen.length ? " + " + offen.length + " eingetragen" : "") + ")" }),
          k.archiviert || offenHier ? null : knopf("+ " + b.lernende + " hinzufügen", hinzuUmschalten)),
        bt.length || offen.length ? tl : h("p", { class: "muted", text: "Noch niemand im Kurs." }),
        lokal() ? h("p", { class: "muted small", style: "margin:10px 0 0", text: "Testbetrieb: Hier erscheint nur, wer in diesem Browser beigetreten ist. Mit der SharePoint-Freigabe sehen Sie alle." }) : null)
    );
  }

  function beamer(id) {
    var z = kursZeile(id);
    if (!z || z.von !== ich()) { location.hash = ""; return; }
    var k = z.inhalt, link = beitrittsLink(k);
    show(h("div", { class: "card beamer" },
      h("h1", { text: k.name }),
      qrBild(link, "QR-Code zum Beitritt in " + k.name),
      h("p", { class: "big" }, "Kurscode ", h("b", { text: k.id })),
      h("p", { class: "muted small", text: "Mit der Handykamera scannen und mit dem Schulkonto anmelden." }),
      h("div", { class: "row noprint", style: "justify-content:center" },
        h("button", { text: "Drucken", on: { click: function () { print(); } } }),
        h("a", { class: "btn sec", href: "#kurs=" + k.id, text: "Schließen" }))));
  }

  async function route() {
    if (!konto) return startSeite();
    var p = sessionStorage.getItem(PENDING);
    if (p) {
      sessionStorage.removeItem(PENDING); history.replaceState(null, "", APP_URL);
      show(h("p", { class: "muted", text: "Sie werden dem Kurs hinzugefügt …" }));
      return hauptSeite(await beitrittAusfuehren(p));
    }
    var hs = location.hash, m;
    if (hs === "#abmelden") { history.replaceState(null, "", APP_URL); return abmeldenUndAufraeumen(); }
    if (istLehrkraft() && hs !== "#studierende") {
      if (!profilZeile() || hs === "#faecher") return faecherWahl();
      if ((m = /^#kurs=([A-Z0-9]+)(&hinzu)?$/.exec(hs))) { if (m[2]) hinzuOffen = m[1]; return kursSeite(m[1]); }
      if ((m = /^#(?:einstellungen|bearbeiten)=([A-Z0-9]+)$/.exec(hs))) return kursForm(m[1]);
      if ((m = /^#neu(?:=(.*))?$/.exec(hs))) return kursForm(null, m[1] ? decodeURIComponent(m[1]) : null);
      if ((m = /^#qr=([A-Z0-9]+)$/.exec(hs))) return beamer(m[1]);
      return lehrerStart();
    }
    var neu = await einladungenAnnehmen();
    hauptSeite(neu.length ? { ok: true, text: "Ihre Lehrkraft hat Sie eingetragen: " + neu.join(", ") + "." } : undefined);
  }

  window.addEventListener("hashchange", function () {
    if (istBeitrittsHash(location.hash)) sessionStorage.setItem(PENDING, location.hash);
    route().then(function () { window.scrollTo(0, 0); fokusAufAnsicht(); });
  });

  // Neuere Version online? Dann einmal neu laden. GitHub Pages lässt Seiten bis zu 10 Minuten im Browser-Zwischenspeicher,
  // version.json wird dagegen immer frisch geholt. Beim Veröffentlichen v hier (WV), in index.html und in version.json erhöhen.
  function versionPruefen() {
    fetch("version.json?x=" + Date.now(), { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (!j || !j.v || String(j.v) <= WV) return;
      var k = "lumo.neuGeladen." + j.v;
      if (sessionStorage.getItem(k)) return;
      sessionStorage.setItem(k, "1");
      location.replace(APP_URL + "?v=" + encodeURIComponent(j.v) + location.hash);
    }).catch(function () {});
  }

  // ---------- Start ----------
  (async function () {
    versionPruefen();
    try {
      await pca.initialize();
      var res = await pca.handleRedirectPromise();
      konto = (res && res.account) || pca.getActiveAccount() || pca.getAllAccounts()[0] || null;
      if (konto) pca.setActiveAccount(konto);
    } catch (e) {
      console.error(e);
      konto = pca.getActiveAccount() || pca.getAllAccounts()[0] || null;
      if (!konto) return startSeite("Die Anmeldung hat nicht geklappt: " + (e.errorMessage || e.message || e));
    }
    if (!konto) return route();
    if (ohneFreigabeGemerkt() && (profil = profilGemerkt())) { lokalStarten(); return route(); }
    show(h("p", { class: "muted", text: "Daten werden geladen …" }));
    // Profil und Daten gleichzeitig holen, nicht nacheinander
    await Promise.all([
      graph("/me?$select=displayName,givenName,surname,mail").then(function (p) { profil = p; profilMerken(); }, function (e) { console.warn(e); profilFehler = true; }),
      laden()
    ]);
    route();
  })();
})();
