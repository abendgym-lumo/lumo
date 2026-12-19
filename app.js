/* Lumo – Testversion 0.1
 * Anmeldung mit dem Microsoft-Schulkonto (MSAL, Redirect-Flow) und Kursbeitritt per Code/Link/QR.
 * Kursmitgliedschaften werden in dieser Version nur im Browser gespeichert;
 * der nächste Schritt ist die Speicherung in einer SharePoint-Liste der Schule.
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
      if (k === "text") el.textContent = attrs[k];
      else if (k === "on") for (var ev in attrs.on) el.addEventListener(ev, attrs.on[ev]);
      else el.setAttribute(k, attrs[k]);
    }
    for (var i = 2; i < arguments.length; i++) {
      var c = arguments[i];
      if (c == null || c === false) continue;
      el.appendChild(typeof c === "string" ? document.createTextNode(c) : c);
    }
    return el;
  }
  function show() { app.replaceChildren.apply(app, arguments); }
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

  // ---------- Beitrittscode aus der Adresse merken (#beitritt-PH1-ABEND) ----------
  function codeFromHash() {
    var m = /^#beitritt-([A-Za-z0-9-]+)$/.exec(location.hash);
    return m ? m[1].toUpperCase() : null;
  }

  // ---------- 1) Antwort von Microsoft? Dann nur die Redirect-Bridge ausführen ----------
  var url = location.search + location.hash;
  if (/[?#&](code|error)=/.test(url) && /[?#&]state=/.test(url)) {
    window.msalRedirectBridge.broadcastResponseToMainFrame().catch(function (e) {
      show(h("div", { class: "card" }, h("h2", { text: "Anmeldung fehlgeschlagen" }), h("p", { class: "muted", text: String(e && e.message || e) }),
        h("a", { class: "btn", href: APP_URL, text: "Zurück zu Lumo" })));
    });
    return;
  }

  var code0 = codeFromHash();
  if (code0) sessionStorage.setItem(PENDING, code0);

  // ---------- 2) QR-Seite für Lehrkräfte (ohne Anmeldung sichtbar) ----------
  function qrSeite() {
    var grid = h("div", { class: "qrs" });
    Object.keys(C.kurse).forEach(function (code) {
      var k = C.kurse[code], link = APP_URL + "#beitritt-" + code;
      var qr = qrcode(0, "M"); qr.addData(link); qr.make();
      var box = h("div", { class: "card qr" }, h("div", { class: "fach muted", text: k.fach }), h("h2", { text: k.name }));
      var img = h("img", { alt: "QR-Code für " + k.name, src: qr.createDataURL(8, 2) });
      box.appendChild(img);
      box.appendChild(h("p", null, "Code: ", h("b", { text: code })));
      box.appendChild(h("code", { text: link }));
      grid.appendChild(box);
    });
    show(h("div", { class: "card noprint" }, h("h2", { text: "Kurs-QR-Codes" }),
      h("p", { class: "muted", text: "Am Beamer zeigen oder ausdrucken. Studierende scannen den Code, melden sich mit ihrem Schulkonto an und sind im Kurs." }),
      h("div", { class: "row" }, h("button", { text: "Drucken", on: { click: function () { print(); } } }),
        h("a", { class: "btn sec", href: "#", text: "Zurück" }))), grid);
  }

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
  var PHYS = "physik.html?v=202612200030";   // Version gegen den Seiten-Cache
  var SP_SCOPES = ["Sites.Selected"];            // nur die Lumo-Site; braucht Admin-Zustimmung + Site-Freigabe
  var konto = null, profil = null, profilFehler = false, letzteMeldung = null;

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

  async function token(scopes) {
    if (scopes) {
      // SharePoint-Zugriff nur still anfragen: fehlt die Freigabe, arbeitet Lumo lokal weiter statt die Anmeldung zu blockieren
      try { return (await pca.acquireTokenSilent({ scopes: scopes, account: konto })).accessToken; }
      catch (e) { var f = new Error("Die Freigabe für SharePoint fehlt noch (Administrator-Zustimmung)."); f.status = 403; f.freigabe = true; throw f; }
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

  // ---------- 4) Speicher: SharePoint-Liste der Schule ----------
  // Eine Liste "LumoDaten" auf der Website /sites/Lumo. Jede Zeile gehört der Person, die sie angelegt hat.
  // In den Listeneinstellungen ist eingestellt: Studierende lesen/bearbeiten nur eigene Zeilen, Lehrkräfte (Besitzer) alles.
  var SP = C.sharepoint, spIds = null, spFehler = null;
  var daten = [];          // alle Zeilen, die ich sehen darf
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
      console.warn(e); spFehler = e;
    }
  }
  function ich() { return konto.username.toLowerCase(); }
  function lokal() { return !!spFehler; }
  function lkey() { return "lumo.kurse." + konto.homeAccountId; }
  function lokaleKurse() { try { return JSON.parse(localStorage.getItem(lkey())) || []; } catch (e) { return []; } }
  function meineKurse() {
    if (lokal()) return lokaleKurse();
    return daten.filter(function (d) { return d.art === "beitritt" && d.von === ich(); }).map(function (d) { return d.kurs; });
  }
  async function beitreten(code) {
    code = String(code || "").trim().toUpperCase();
    if (!C.kurse[code]) return { ok: false, text: "Den Kurscode „" + code + "“ kenne ich nicht. Bitte prüfen Sie ihn noch einmal." };
    if (meineKurse().indexOf(code) >= 0) return { ok: true, text: "Sie sind bereits im Kurs " + C.kurse[code].name + "." };
    if (lokal()) {
      var l = lokaleKurse(); l.push(code); localStorage.setItem(lkey(), JSON.stringify(l));
      return { ok: true, text: "Willkommen im Kurs " + C.kurse[code].name + "! (vorerst nur in diesem Browser gespeichert)" };
    }
    try {
      await spBereit();
      var name = (profil && profil.displayName) || konto.name || "";
      await graph(itemsPfad(), { method: "POST", body: { fields: { Title: code, Art: "beitritt", Kurs: code, Inhalt: JSON.stringify({ name: name, email: konto.username }) } } });
      await laden();
      return { ok: true, text: "Willkommen im Kurs " + C.kurse[code].name + "!" };
    } catch (e) {
      console.warn(e);
      return { ok: false, text: "Der Beitritt konnte nicht gespeichert werden: " + e.message };
    }
  }
  async function verlassen(code) {
    if (lokal()) { localStorage.setItem(lkey(), JSON.stringify(lokaleKurse().filter(function (c) { return c !== code; }))); return; }
    var zeilen = daten.filter(function (d) { return d.art === "beitritt" && d.kurs === code && d.von === ich(); });
    for (var i = 0; i < zeilen.length; i++) await graph(itemsPfad() + "/" + zeilen[i].id, { method: "DELETE" });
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
  function spStatus() {
    if (!spFehler) return h("li", { text: "✅ Speicher in SharePoint verbunden (" + SP.sitePath + ", Liste " + SP.liste + ")" });
    return h("li", { text: "⚠️ SharePoint: " + spFehler.message + " Kurse werden vorerst nur in diesem Browser gespeichert." });
  }

  // Sitzung für die Fach-Module (z. B. physik.html) ablegen
  function sitzungSchreiben() {
    if (!konto) return;
    localStorage.setItem("lumo.sitzung", JSON.stringify({
      name: (profil && profil.displayName) || konto.name || konto.username,
      email: konto.username, lehrkraft: istLehrkraft(), kurse: meineKurse(), ts: Date.now()
    }));
  }
  function abmeldenUndAufraeumen() { localStorage.removeItem("lumo.sitzung"); abmelden(); }

  // ---------- 5) Ansichten ----------
  function startSeite(hinweis) {
    who.replaceChildren();
    var pending = sessionStorage.getItem(PENDING);
    show(h("div", { class: "card hero" },
      h("h1", { text: "Sind Sie nachtaktiv?" }),
      h("p", { text: "Lumo ist die Lern-App des Abendgymnasiums Linz. Melden Sie sich mit Ihrem Schulkonto an." }),
      hinweis ? h("div", { class: "msg warn", text: hinweis }) : null,
      pending && C.kurse[pending] ? h("div", { class: "msg ok", text: "Nach der Anmeldung treten Sie dem Kurs " + C.kurse[pending].name + " bei." }) : null,
      h("button", { on: { click: anmelden } }, msLogo(), "Mit Schulkonto anmelden"),
      h("p", { class: "muted", style: "margin:16px 0 0;font-size:.85rem", text: "vorname.zuname@" + C.schulDomain })));
  }

  function hauptSeite(meldung) {
    if (meldung !== undefined) letzteMeldung = meldung; else meldung = letzteMeldung;
    var vorname = (profil && profil.givenName) || (konto.name || "").split(" ")[0] || "";
    who.replaceChildren(h("span", { text: konto.username }), h("button", { class: "sec", text: "Abmelden", on: { click: abmeldenUndAufraeumen } }));

    var liste = h("ul", { class: "kurse" });
    var mk = meineKurse();
    mk.forEach(function (code) {
      var k = C.kurse[code]; if (!k) return;
      liste.appendChild(h("li", null,
        h("div", null, h("div", { class: "fach", text: k.fach }), h("b", { text: k.name }), h("div", { class: "muted", style: "font-size:.85rem", text: k.info })),
        h("div", { class: "row" },
          k.fach === "Physik" ? h("a", { class: "btn", href: PHYS + "&kurs=" + encodeURIComponent(code), text: "Üben →" }) : h("span", { class: "muted", style: "font-size:.85rem", text: "Inhalte folgen" }),
          h("button", { class: "sec", text: "Verlassen", on: { click: async function (e) { e.target.disabled = true; await verlassen(code); hauptSeite(null); } } }))));
    });

    var eingabe = h("input", { type: "text", placeholder: "z. B. PH1-ABEND", "aria-label": "Kurscode", autocomplete: "off" });
    var form = h("form", { class: "row", on: { submit: async function (e) { e.preventDefault(); var b = form.querySelector("button"); b.disabled = true; hauptSeite(await beitreten(eingabe.value)); } } },
      eingabe, h("button", { type: "submit", text: "Beitreten" }));

    sitzungSchreiben();
    var domainOk = konto.username.toLowerCase().endsWith("@" + C.schulDomain);
    show(
      h("div", { class: "card" },
        h("h2", { text: "Hallo " + vorname + "!" }),
        meldung ? h("div", { class: "msg " + (meldung.ok ? "ok" : "warn"), text: meldung.text }) : null,
        mk.length ? liste : h("p", { class: "muted", text: "Sie sind noch in keinem Kurs. Scannen Sie den QR-Code Ihrer Lehrkraft oder geben Sie den Kurscode ein." })),
      h("div", { class: "card" }, h("h2", { text: "Einem Kurs beitreten" }), form),
      h("div", { class: "card" }, h("h2", { text: "Technischer Test" }),
        h("ul", { class: "check" },
          h("li", { text: "✅ Anmeldung bei Microsoft erfolgreich" }),
          h("li", { text: (domainOk ? "✅ Schulkonto erkannt: " : "⚠️ Kein @" + C.schulDomain + "-Konto: ") + konto.username }),
          h("li", { text: profil ? "✅ Profil über Microsoft Graph gelesen (" + (profil.displayName || "") + ")" : profilFehler ? "⚠️ Profil konnte nicht gelesen werden (Berechtigung User.Read?)" : "⏳ Profil wird gelesen …" }),
          spStatus()))
    );
  }

  function lehrerSeite() {
    var vorname = (profil && profil.givenName) || (konto.name || "").split(" ")[0] || "";
    who.replaceChildren(h("span", { text: konto.username + " · Lehrkraft" }), h("button", { class: "sec", text: "Abmelden", on: { click: abmeldenUndAufraeumen } }));
    var liste = h("ul", { class: "kurse" });
    Object.keys(C.kurse).forEach(function (code) {
      var k = C.kurse[code];
      liste.appendChild(h("li", null,
        h("div", null, h("div", { class: "fach", text: k.fach }), h("b", { text: k.name }), h("div", { class: "muted", style: "font-size:.85rem", text: "Beitrittscode: " + code })),
        h("a", { class: "btn sec", href: "#kurse", text: "QR-Code" })));
    });
    sitzungSchreiben();
    show(
      h("div", { class: "card" }, h("h2", { text: "Hallo " + vorname + "! (Lehrkraft)" }),
        h("p", { class: "muted", text: "Hier verwalten Sie Ihre Kurse. Zeigen Sie den QR-Code am Beamer, damit Studierende beitreten." }), liste),
      h("div", { class: "card" }, h("h2", { text: "Physik" }),
        h("p", { class: "muted", text: C.faecher.Physik.beschreibung }),
        h("div", { class: "row" }, h("a", { class: "btn", href: PHYS, text: "Physik-Werkzeuge öffnen →" }),
          h("a", { class: "btn sec", href: PHYS + "&ansicht=studierende&kurs=PH1-ABEND", text: "Als Studierende:r ausprobieren" }))),
      ...Object.keys(C.faecher || {}).filter(function (f) { return f !== "Physik"; }).map(function (f) {
        return h("div", { class: "card" }, h("h2", { text: f }), h("p", { class: "muted", text: C.faecher[f].beschreibung }));
      }),
      mitgliederKarte(),
      h("div", { class: "card" }, h("h2", { text: "Technischer Test" }),
        h("ul", { class: "check" },
          h("li", { text: "✅ Anmeldung bei Microsoft erfolgreich" }),
          h("li", { text: "✅ Rolle „Lehrkraft“ erkannt" }),
          h("li", { text: profil ? "✅ Profil über Microsoft Graph gelesen (" + (profil.displayName || "") + ")" : profilFehler ? "⚠️ Profil konnte nicht gelesen werden" : "⏳ Profil wird gelesen …" }),
          spStatus()),
        h("p", { class: "muted", style: "font-size:.85rem;margin:10px 0 0" }, "Zur Studierenden-Ansicht: ", h("a", { href: "#studierende", text: "so sehen es Studierende" })))
    );
  }

  function mitgliederKarte() {
    var karte = h("div", { class: "card" }, h("h2", { text: "Beigetretene Studierende" }));
    if (spFehler) {
      if (spFehler.freigabe) {
        karte.appendChild(h("p", { class: "msg warn", text: "Lumo darf noch nicht in SharePoint speichern: Die IT muss für die App „Lumo – Abendgymnasium Linz“ die Berechtigung „Sites.Selected“ freigeben (Administrator-Zustimmung in Entra) und der App Schreibrechte auf die Website /sites/Lumo geben." }));
        karte.appendChild(h("p", { class: "muted", text: "Bis dahin funktionieren Anmeldung und Kursbeitritt, gespeichert wird aber nur im jeweiligen Browser." }));
        return karte;
      }
      var fehlt = spFehler.status === 404;
      karte.appendChild(h("p", { class: "msg warn", text: fehlt ? "Die SharePoint-Liste „" + SP.liste + "“ gibt es noch nicht." : "SharePoint ist nicht erreichbar: " + spFehler.message }));
      if (fehlt) karte.appendChild(h("button", { text: "Liste jetzt anlegen", on: { click: async function (e) {
        e.target.disabled = true; e.target.textContent = "Wird angelegt …";
        try { await einrichten(); } catch (err) { spFehler = err; }
        route();
      } } }));
      return karte;
    }
    Object.keys(C.kurse).forEach(function (code) {
      var m = daten.filter(function (d) { return d.art === "beitritt" && d.kurs === code; });
      karte.appendChild(h("h3", { style: "font-size:1rem;margin:14px 0 6px", text: C.kurse[code].name + " (" + m.length + ")" }));
      if (!m.length) { karte.appendChild(h("p", { class: "muted", style: "margin:0", text: "Noch niemand beigetreten." })); return; }
      var ul = h("ul", { class: "kurse" });
      m.sort(function (a, b) { return a.name.localeCompare(b.name, "de"); }).forEach(function (d) {
        ul.appendChild(h("li", null, h("div", null, h("b", { text: d.name || d.von }), h("div", { class: "muted", style: "font-size:.85rem", text: d.von })),
          h("span", { class: "muted", style: "font-size:.85rem", text: d.am ? new Date(d.am).toLocaleDateString("de-AT") : "" })));
      });
      karte.appendChild(ul);
    });
    karte.appendChild(h("p", { style: "margin:14px 0 0" }, h("button", { class: "sec", text: "Aktualisieren", on: { click: async function () { await laden(); route(); } } })));
    return karte;
  }

  async function route() {
    if (!konto) return startSeite();
    if (location.hash === "#kurse") return istLehrkraft() ? qrSeite() : hauptSeite({ ok: false, text: "Die QR-Codes sind nur für Lehrkräfte sichtbar." });
    if (istLehrkraft() && location.hash !== "#studierende" && !codeFromHash() && !sessionStorage.getItem(PENDING)) return lehrerSeite();
    var c = sessionStorage.getItem(PENDING) || codeFromHash();
    var meldung = null;
    if (c) {
      sessionStorage.removeItem(PENDING); history.replaceState(null, "", APP_URL);
      show(h("p", { class: "muted", text: "Sie werden dem Kurs hinzugefügt …" }));
      if (!profil) { try { profil = await graph("/me?$select=displayName,givenName,surname,mail"); } catch (e) {} }
      await laden();
      return hauptSeite(await beitreten(c));
    }
    hauptSeite();
  }

  window.addEventListener("hashchange", function () {
    var c = codeFromHash();
    if (c) sessionStorage.setItem(PENDING, c);
    route();
  });

  // ---------- Start ----------
  (async function () {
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
    show(h("p", { class: "muted", text: "Daten werden geladen …" }));
    try { profil = await graph("/me?$select=displayName,givenName,surname,mail"); }
    catch (e) { console.warn(e); profil = null; profilFehler = true; }
    await laden();
    route();
  })();
})();
