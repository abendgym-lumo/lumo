/* Barrierefreiheit (WCAG 2.1 AA) für physik.html und mathe.html.
   Wird von tools/build_physik.py am Ende der Seite eingesetzt und gilt damit für alle Werkzeug-Seiten.
   Die App zeichnet ihre Ansichten mit innerHTML neu. Diese Schicht ergänzt danach, was Tastatur und Screenreader brauchen:
   1. Fokus bleibt nach einem Klick oder Enter an derselben Stelle (statt an den Seitenanfang zu springen).
   2. Rückmeldungen („Richtig!“, „Noch nicht.“) und neue Aufgaben werden vorgelesen.
   3. „Klick ins Diagramm“ geht auch mit der Tastatur (Pfeiltasten).
   4. Animationen lassen sich anhalten (WCAG 2.2.2).
   5. Kleinigkeiten: Brüche vorlesbar, Status der Aufgabenpunkte als Text, Gruppen und Beschriftungen, gedrückte Filter. */
(function () {
  'use strict';
  var app = document.getElementById('app') || document.querySelector('main');
  var RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Sprunglink zum Inhalt (WCAG 2.4.1) ---------- */
  if (app && !document.querySelector('.lz-skip')) {
    var skip = document.createElement('a'); skip.className = 'lz-skip'; skip.href = '#' + (app.id || 'app'); skip.textContent = 'Zum Inhalt springen';
    skip.addEventListener('click', function (e) { e.preventDefault(); app.tabIndex = -1; app.focus(); });
    document.body.insertBefore(skip, document.body.firstChild);
  }

  /* ---------- Ansage (eine Live-Region für die ganze Seite) ---------- */
  var live = document.createElement('div');
  live.className = 'sr-only'; live.setAttribute('role', 'status'); live.setAttribute('aria-live', 'polite');
  document.body.appendChild(live);
  var sagT = 0;
  function sag(t) {
    t = String(t || '').replace(/\s+/g, ' ').trim(); if (!t) return;
    clearTimeout(sagT); live.textContent = '';
    sagT = setTimeout(function () { live.textContent = t; }, 60);
  }
  window.lzSag = sag;
  var sr = function (t) { var s = document.createElement('span'); s.className = 'sr-only'; s.dataset.lzsr = '1'; s.textContent = t; return s; };
  var txt = function (el) {
    if (!el) return '';
    if (el.isConnected && el.innerText != null && el.getClientRects().length) return el.innerText.replace(/\s+/g, ' ').trim();
    var c = el.cloneNode(true);
    Array.prototype.forEach.call(c.querySelectorAll('[aria-hidden="true"]'), function (x) { x.remove(); });
    return (c.textContent || '').replace(/\s+/g, ' ').trim();
  };

  /* ---------- 1. Fokus merken und nach dem Neuzeichnen wiederherstellen ---------- */
  var letzt = null, letztT = 0, fbVorher = '', fbEl = null;
  function beschreibe(el) {
    if (!el || el === document.body || el === document.documentElement) return null;
    var d = el.dataset || {};
    return { id: el.id || '', act: d.act || '', v: d.v, k: d.k, t: d.t, dd: d.d, isekb: d.isekb || '', gk: d.gk || '', name: el.name || '',
      text: txt(el).slice(0, 80), tag: el.tagName, typ: el.type || '' };
  }
  function merke(e) {
    var el = e && e.target && e.target.closest ? e.target.closest('button,a,input,select,textarea,[tabindex],[data-gk]') : null;
    var d = beschreibe(el || document.activeElement);
    if (!d) return;
    letzt = d; letztT = Date.now();
    fbEl = app && app.querySelector('.fb'); fbVorher = fbEl ? txt(fbEl) : '';
  }
  ['click', 'keydown', 'change'].forEach(function (n) { document.addEventListener(n, merke, true); });

  function sichtbar(el) { return el && el.isConnected && !el.disabled && !el.hidden && el.getClientRects().length > 0; }
  function finde(d) {
    var e;
    if (d.id && (e = document.getElementById(d.id)) && sichtbar(e)) return e;
    if (d.isekb && (e = document.querySelector('[data-isekb="' + CSS.escape(d.isekb) + '"]')) && sichtbar(e)) return e;
    if (d.gk && (e = document.querySelector('[data-gk="' + CSS.escape(d.gk) + '"]')) && sichtbar(e)) return e;
    if (d.name && d.typ && /radio|checkbox/.test(d.typ)) {
      var r = document.querySelector('input[name="' + CSS.escape(d.name) + '"]'); if (sichtbar(r)) return r;
    }
    if (!d.act) return null;
    var alle = Array.prototype.filter.call(document.querySelectorAll('[data-act="' + CSS.escape(d.act) + '"]'), sichtbar);
    var gleich = function (x, mitText) {
      var s = x.dataset;
      return s.v === d.v && s.k === d.k && s.t === d.t && s.d === d.dd && (!mitText || txt(x).slice(0, 80) === d.text);
    };
    return alle.filter(function (x) { return gleich(x, true); })[0]
      || alle.filter(function (x) { return txt(x).slice(0, 80) === d.text && d.text; })[0]
      || alle.filter(function (x) { return gleich(x, false); })[0] || null;
  }
  function ueberschrift() {
    var h = app && (app.querySelector('.card h3') || app.querySelector('h2') || app.querySelector('h3'));
    return h;
  }
  var WECHSEL = /^(goT|pfGo|praesPf|praesEnd|praesNext|praesPrev|oP|oPf|oT|testP|testPf|ltab|qa|newP|newPf|editP|editPf|openP|openHue|openPf|startP|startPf|back|role)$/;
  function nachZeichnen() {
    if (!letzt || Date.now() - letztT > 4000) return;
    var a = document.activeElement, verloren = !a || a === document.body || !a.isConnected;
    /* Rückmeldung nach „Prüfen“ vorlesen */
    var fb = app && app.querySelector('.fb'), fbt = fb ? txt(fb) : '';
    if (fbt && fb !== fbEl && (fbt !== fbVorher || /check/i.test(letzt.act) || letzt.tag === 'INPUT')) { fbEl = fb; fbVorher = fbt; sag(fbt); }
    if (!verloren) return;
    var d = letzt, ziel = finde(d);
    /* Neue Aufgabe oder neuer Schritt: Überschrift ansagen */
    if (WECHSEL.test(d.act)) { var h = ueberschrift(); if (h && !fbt) sag(txt(h)); }
    if (!ziel && fb) { fb.tabIndex = -1; ziel = fb; }
    if (!ziel) { var hh = ueberschrift(); if (hh) { hh.tabIndex = -1; ziel = hh; } }
    if (ziel) try { ziel.focus({ preventScroll: true }); } catch (e) {}
  }

  /* ---------- 2.–5. Nacharbeiten an neu gezeichnetem HTML ---------- */
  var DOT = { ok: ' (gelöst)', bad: ' (nicht gelöst, keine Versuche mehr)', try: ' (versucht, noch nicht richtig)' };
  function nacharbeiten(wurzel) {
    var q = function (s) { return wurzel.querySelectorAll(s); }, each = function (s, f) { Array.prototype.forEach.call(q(s), f); };
    /* Brüche: „Zähler geteilt durch Nenner“ statt zwei Zahlen hintereinander */
    each('.frac:not([data-lz])', function (f) {
      f.dataset.lz = '1';
      var k = f.children; if (k.length !== 2) return;
      k[0].insertBefore(sr('Bruch: '), k[0].firstChild);
      k[0].appendChild(sr(' geteilt durch '));
      k[1].appendChild(sr(', Ende Bruch. '));
    });
    /* Leere Kopfzelle oben links in Tabellen */
    each('th', function (th) {
      if (th.textContent.trim() || th.querySelector('img,svg,input')) return;
      var td = document.createElement('td'); td.className = th.className; td.style.cssText = th.style.cssText; th.replaceWith(td);
    });
    /* Status der Aufgabenpunkte (nur Farbe) auch als Text */
    each('.titem .dot', function (d) {
      var s = d.classList.contains('ok') ? DOT.ok : d.classList.contains('bad') ? DOT.bad : d.classList.contains('try') ? DOT.try : '';
      var alt = d.querySelector('[data-lzsr]');
      if (alt) { if (alt.textContent !== s) alt.textContent = s; } else if (s) d.appendChild(sr(s));
    });
    /* Antwortmöglichkeiten als Gruppe */
    each('.opts:not([role])', function (o) {
      var radio = o.querySelector('input[type=radio]');
      o.setAttribute('role', radio ? 'radiogroup' : 'group');
      o.setAttribute('aria-label', radio ? 'Antwortmöglichkeiten (eine auswählen)' : 'Antwortmöglichkeiten');
    });
    /* Zuordnung: Auswahlfeld nach seinem linken Begriff benennen */
    each('.zrow', function (r) {
      var l = r.querySelector('.zl'), s = r.querySelector('select');
      if (l && s) s.setAttribute('aria-label', 'Zuordnung für ' + txt(l));
    });
    /* Gedrückte Filter- und Umschaltknöpfe */
    each('button.fk', function (b) { b.setAttribute('aria-pressed', b.classList.contains('on')); });
    each('button[data-act="bm"],button[data-act="bpool"],button[data-act="teG"]', function (b) { b.setAttribute('aria-pressed', b.classList.contains('pri')); });
    /* Rückmeldungen liest die Live-Region vor (sonst doppelt) */
    each('.fb[role="status"]', function (f) { f.removeAttribute('role'); });
    /* Klick ins Diagramm: mit Tastatur bedienbar */
    each('.gk[data-gk]', function (box) {
      var G = typeof GK !== 'undefined' && GK[box.dataset.gk];
      if (!G || G.locked) { box.removeAttribute('tabindex'); box.removeAttribute('role'); return; }
      if (box.dataset.lz) return;
      box.dataset.lz = '1'; box.tabIndex = 0; box.setAttribute('role', 'application');
      if (G.t.punkte) { /* patch189: Punkte eintragen */
        box.setAttribute('aria-roledescription', 'Diagramm zum Eintragen von Punkten');
        box.setAttribute('aria-label', 'Diagramm. Wähle einen Gitterpunkt mit den Pfeiltasten und trage ihn mit der Leertaste ein. Nochmals Leertaste löscht ihn. Danach Prüfen.');
        return;
      }
      box.setAttribute('aria-roledescription', 'Diagramm zum Anklicken');
      box.setAttribute('aria-label', 'Diagramm. Wähle die Stelle mit den Pfeiltasten, mit Umschalt in kleinen Schritten. Danach Prüfen.');
    });
    each('.gk-tip:not([data-lz])', function (p) {
      p.dataset.lz = '1';
      p.appendChild(document.createTextNode(p.classList.contains('gk-tip-p') ? ' Mit der Tastatur: Diagramm mit Tab auswählen, Gitterpunkt mit den Pfeiltasten wählen und mit der Leertaste eintragen oder löschen.' : ' Mit der Tastatur: Diagramm mit Tab auswählen und den Punkt mit den Pfeiltasten verschieben.'));
    });
  }

  var geplant = false;
  new MutationObserver(function (ms) {
    if (geplant) return; geplant = true;
    setTimeout(function () { geplant = false; nacharbeiten(document.body); nachZeichnen(); }, 0);
  }).observe(document.body, { childList: true, subtree: true });
  nacharbeiten(document.body);

  /* ---------- 3. Klick ins Diagramm mit Pfeiltasten ---------- */
  var KB = {};
  document.addEventListener('keydown', function (e) {
    var box = e.target.closest && e.target.closest('.gk[data-gk]');
    if (!box || e.target !== box || typeof GK === 'undefined') return;
    var id = box.dataset.gk, G = GK[id]; if (!G || G.locked) return;
    if (G.t.punkte && typeof pkToggle === 'function') { /* patch189: Gitterpunkt wählen, Leertaste/Enter trägt ein oder löscht */
      var g = G.t.graph, r = G.t.raster || [+g.xstep || 1, +g.ystep || 1];
      var mx = { ArrowLeft: -1, ArrowRight: 1 }[e.key] || 0, my = { ArrowUp: 1, ArrowDown: -1 }[e.key] || 0, setz = e.key === ' ' || e.key === 'Enter';
      if (!mx && !my && !setz) return;
      e.preventDefault();
      var c = GKC[id] || [+g.xmin || 0, +g.ymin || 0];
      if (GKC[id]) c = pkSnap(G.t, [c[0] + mx * r[0], c[1] + my * r[1]]);
      GKC[id] = c;
      var neu = setz ? pkToggle(id, c) : null;
      pkZeig(id);
      var w = '(' + pkN(c[0]) + ' | ' + pkN(c[1]) + ')';
      sag(setz ? (neu ? 'Punkt ' + w + ' eingetragen.' : 'Punkt ' + w + ' gelöscht.') : 'Gitterpunkt ' + w + ((TVAL[id] || []).some(function (q) { return pkEq(q, c); }) ? ', schon eingetragen.' : '.'));
      return;
    }
    var dx = { ArrowLeft: -1, ArrowRight: 1 }[e.key] || 0, dy = { ArrowUp: -1, ArrowDown: 1 }[e.key] || 0;
    if (!dx && !dy) return;
    e.preventDefault();
    var S = gSkala(G.t.graph), p = KB[id];
    if (!p) {
      var v = TVAL[id];
      p = v ? [S.X(v[0]), S.Y(v[1])] : [297, 163];
      if (!isFinite(p[0]) || !isFinite(p[1])) p = [297, 163];
      if (!v) dx = dy = 0; /* erster Tastendruck setzt den Punkt in die Mitte */
    }
    var sch = e.shiftKey ? 2.39 : 11.95; /* 1/200 bzw. 1/40 der Breite */
    p = [Math.max(58, Math.min(536, p[0] + dx * sch)), Math.max(36, Math.min(290, p[1] + dy * sch))];
    KB[id] = p;
    TVAL[id] = [S.iX(p[0]), S.iY(p[1])]; LKSEL[id] = { st: 'neu' };
    box.innerHTML = klickSVG(id);
    sag(klickAns(G.t, TVAL[id]));
  });
  /* Mausklick setzt die Tastatur-Position zurück, damit beides zusammenpasst */
  document.addEventListener('pointerdown', function (e) { var b = e.target.closest && e.target.closest('.gk[data-gk]'); if (b) delete KB[b.dataset.gk]; }, true);

  /* ---------- 4. Animationen anhalten ---------- */
  if (typeof animLoop === 'function') {
    animLoop = function (box, step) {
      var last = performance.now(), halt = RM;
      var wrap = document.createElement('div'); wrap.className = 'anim-ctl lz-pause';
      var b = document.createElement('button'); b.type = 'button';
      var setze = function (h) { halt = h; b.textContent = h ? '▶ Bewegung abspielen' : '⏸ Bewegung anhalten'; b.setAttribute('aria-pressed', h); };
      b.addEventListener('click', function () { setze(!halt); });
      setze(halt); wrap.appendChild(b); box.appendChild(wrap);
      /* Wer einen Knopf der Animation drückt (z. B. „Zerfall starten“), will Bewegung sehen */
      box.addEventListener('click', function (e) { var k = e.target.closest('button'); if (k && k !== b && halt) setze(false); });
      try { step(0, last / 1000); } catch (e) {}
      var f = function (t) {
        if (!box.isConnected) return;
        var dt = Math.min(0.05, (t - last) / 1000); last = t;
        if (!halt) step(dt, t / 1000);
        requestAnimationFrame(f);
      };
      requestAnimationFrame(f);
    };
  }
})();
