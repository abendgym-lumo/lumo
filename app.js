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
  var SCOPES = ["User.Read"];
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

  async function token() {
    try {
      return (await pca.acquireTokenSilent({ scopes: SCOPES, account: konto })).accessToken;
    } catch (e) {
      if (e instanceof msal.InteractionRequiredAuthError) { await pca.acquireTokenRedirect({ scopes: SCOPES, account: konto }); }
      throw e;
    }
  }
  async function graph(pfad) {
    var r = await fetch("https://graph.microsoft.com/v1.0" + pfad, { headers: { Authorization: "Bearer " + await token() } });
    if (!r.ok) throw new Error("Microsoft Graph antwortet mit " + r.status);
    return r.json();
  }

  // ---------- 4) Kursmitgliedschaften (vorerst lokal im Browser) ----------
  function key() { return "lumo.kurse." + (konto ? konto.homeAccountId : "x"); }
  function meineKurse() { try { return JSON.parse(localStorage.getItem(key())) || []; } catch (e) { return []; } }
  function speichern(l) { localStorage.setItem(key(), JSON.stringify(l)); }
  function beitreten(code) {
    code = String(code || "").trim().toUpperCase();
    if (!C.kurse[code]) return { ok: false, text: "Den Kurscode „" + code + "“ kenne ich nicht. Bitte prüfe ihn noch einmal." };
    var l = meineKurse();
    if (l.indexOf(code) >= 0) return { ok: true, text: "Du bist bereits im Kurs " + C.kurse[code].name + "." };
    l.push(code); speichern(l);
    return { ok: true, text: "Willkommen im Kurs " + C.kurse[code].name + "!" };
  }
  function verlassen(code) { speichern(meineKurse().filter(function (c) { return c !== code; })); }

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
    who.replaceChildren(h("span", { text: konto.username }), h("button", { class: "sec", text: "Abmelden", on: { click: abmelden } }));

    var liste = h("ul", { class: "kurse" });
    var mk = meineKurse();
    mk.forEach(function (code) {
      var k = C.kurse[code]; if (!k) return;
      liste.appendChild(h("li", null,
        h("div", null, h("div", { class: "fach", text: k.fach }), h("b", { text: k.name }), h("div", { class: "muted", style: "font-size:.85rem", text: k.info })),
        h("button", { class: "sec", text: "Verlassen", on: { click: function () { verlassen(code); hauptSeite(null); } } })));
    });

    var eingabe = h("input", { type: "text", placeholder: "z. B. PH1-ABEND", "aria-label": "Kurscode", autocomplete: "off" });
    var form = h("form", { class: "row", on: { submit: function (e) { e.preventDefault(); hauptSeite(beitreten(eingabe.value)); } } },
      eingabe, h("button", { type: "submit", text: "Beitreten" }));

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
          h("li", { text: profil ? "✅ Profil über Microsoft Graph gelesen (" + (profil.displayName || "") + ")" : profilFehler ? "⚠️ Profil konnte nicht gelesen werden (Berechtigung User.Read?)" : "⏳ Profil wird gelesen …" })),
        h("p", { class: "muted", style: "font-size:.85rem;margin:10px 0 0", text: "Testversion: Kurse werden vorerst nur in diesem Browser gespeichert." }))
    );
  }

  function lehrerSeite() {
    var vorname = (profil && profil.givenName) || (konto.name || "").split(" ")[0] || "";
    who.replaceChildren(h("span", { text: konto.username + " · Lehrkraft" }), h("button", { class: "sec", text: "Abmelden", on: { click: abmelden } }));
    var liste = h("ul", { class: "kurse" });
    Object.keys(C.kurse).forEach(function (code) {
      var k = C.kurse[code];
      liste.appendChild(h("li", null,
        h("div", null, h("div", { class: "fach", text: k.fach }), h("b", { text: k.name }), h("div", { class: "muted", style: "font-size:.85rem", text: "Beitrittscode: " + code })),
        h("a", { class: "btn sec", href: "#kurse", text: "QR-Code" })));
    });
    show(
      h("div", { class: "card" }, h("h2", { text: "Hallo " + vorname + "! (Lehrkraft)" }),
        h("p", { class: "muted", text: "Hier verwalten Sie Ihre Kurse. Zeigen Sie den QR-Code am Beamer, damit Studierende beitreten." }), liste),
      h("div", { class: "card" }, h("h2", { text: "Beigetretene Studierende" }),
        h("p", { class: "muted", text: "Kommt mit dem nächsten Schritt: Sobald Lumo in SharePoint speichert, sehen Sie hier, wer in welchem Kurs ist." })),
      h("div", { class: "card" }, h("h2", { text: "Technischer Test" }),
        h("ul", { class: "check" },
          h("li", { text: "✅ Anmeldung bei Microsoft erfolgreich" }),
          h("li", { text: "✅ Rolle „Lehrkraft“ erkannt" }),
          h("li", { text: profil ? "✅ Profil über Microsoft Graph gelesen (" + (profil.displayName || "") + ")" : profilFehler ? "⚠️ Profil konnte nicht gelesen werden" : "⏳ Profil wird gelesen …" })),
        h("p", { class: "muted", style: "font-size:.85rem;margin:10px 0 0" }, "Zur Studierenden-Ansicht: ", h("a", { href: "#studierende", text: "so sehen es Studierende" })))
    );
  }

  function route() {
    if (!konto) return startSeite();
    if (location.hash === "#kurse") return istLehrkraft() ? qrSeite() : hauptSeite({ ok: false, text: "Die QR-Codes sind nur für Lehrkräfte sichtbar." });
    if (istLehrkraft() && location.hash !== "#studierende" && !codeFromHash() && !sessionStorage.getItem(PENDING)) return lehrerSeite();
    var c = sessionStorage.getItem(PENDING) || codeFromHash();
    var meldung = null;
    if (c) { sessionStorage.removeItem(PENDING); meldung = beitreten(c); history.replaceState(null, "", APP_URL); return hauptSeite(meldung); }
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
      return startSeite("Die Anmeldung hat nicht geklappt: " + (e.errorMessage || e.message || e));
    }
    route();
    if (konto) {
      try { profil = await graph("/me?$select=displayName,givenName,surname,mail"); }
      catch (e) { console.warn(e); profil = null; profilFehler = true; }
      route();
    }
  })();
})();
