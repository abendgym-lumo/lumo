
/* ---------- Bild bleibt beim Scrollen stehen (Johannes 30.12.2026) ----------
   Ist eine Erklär-Folie länger als der Bildschirm, kommen Bild (oder Animation, Diagramm) und der Text danach in zwei Spalten:
   Das Bild haftet rechts, links laufen Rechnung, Tabelle und Merkbox weiter. Passt etwas nicht in die schmale Spalte (breite
   Tabelle, lange Rechnung), steht es wie bisher in voller Breite darunter. Folien, die ganz auf den Bildschirm passen, bleiben gleich.
   PRAES_ANG: kurze Angabe über dem Bild, für Angaben aus früheren Folien. Schlüssel: Name des Bildes oder der Animation. */
const PRAES_ANG = {
  'baum-mit': '4 rote, 6 gelbe · mit Zurücklegen',
  'baum-genau1': '4 rote, 6 gelbe · mit Zurücklegen',
  'baum-ohne': '4 rote, 6 gelbe · ohne Zurücklegen',
  'baum-3farben': '2 rote, 5 blaue, 3 grüne · mit Zurücklegen',
  'baum-rot-nichtrot': '2 rote, 5 blaue, 3 grüne · mit Zurücklegen',
  'baum-fest': 'Dosen 0,5 · Torwand 0,4 · Ringe 0,2',
  'baum-fest-voll': 'Dosen 0,5 · Torwand 0,4 · Ringe 0,2'
};
const PST_ALT = new WeakMap();
function praesAngabe() {
  document.querySelectorAll('.task.rtx .pgraph:not([data-ang])').forEach(g => { g.dataset.ang = '1'; const t = PRAES_ANG[g.dataset.bild || g.dataset.anim]; if (!t) return;
    const p = document.createElement('div'); p.className = 'pang'; p.textContent = t; g.prepend(p); });
}
function pstBau(rt) {
  if (rt.dataset.pst || rt.closest('.step') || rt.clientWidth < 800) return;
  rt.dataset.pst = '1';
  const pr = rt.closest('.praes'), sicht = pr ? pr.clientHeight : innerHeight, oben = pr ? pr.querySelector('.praes-bar').offsetHeight + 16 : 10;
  if (pr ? pr.scrollHeight <= pr.clientHeight + 2 : rt.offsetHeight <= sicht - 20) return;
  const istB = e => e.nodeType === 1 && e.matches('.pgraph') && getComputedStyle(e).float === 'right';
  const kl = [...rt.children].filter(e => e.matches('.klk')), alt = [rt, ...kl].map(e => [e, [...e.childNodes]]), h0 = rt.offsetHeight;
  /* flache Liste aller Teile, k = Klick-Hülle */
  const T = [...rt.childNodes].flatMap(e => e.nodeType === 1 && e.matches('.klk') ? [...e.childNodes].map(n => ({ n, k: e })) : [{ n: e, k: null }])
    .filter(t => t.n.nodeType === 1 || t.n.textContent.trim());
  T.forEach(t => { t.b = istB(t.n); t.h = t.n.offsetHeight || 0; t.w = t.n.offsetWidth || 0; });
  if (!T.some(t => t.b)) return;
  const huelle = k => { const c = k.cloneNode(false); return c; };
  const legen = (ziel, L) => { let k = null, z = null; L.forEach(t => { if (!t.k) { k = null; ziel.append(t.n); return; } if (t.k !== k) { k = t.k; z = huelle(k); ziel.append(z); } z.append(t.n); }); };
  const eng = t => { const n = t.n; if (n.nodeType !== 1 || n.matches('p')) return false;
    if ([n, ...n.querySelectorAll('.scroll,.rech,.ptab')].some(e => e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== 'inline')) return true;
    if ([...n.querySelectorAll('.rl,.rr')].some(e => e.scrollWidth > e.clientWidth + 1)) return true;
    return n.offsetHeight > t.h * (n.matches('.rech') ? 1.1 : 1.6) + 4; };
  const aus = []; let i = 0, gebaut = 0; const frag = document.createElement('div'); rt.replaceChildren(frag); frag.style.display = 'contents';
  while (i < T.length) {
    if (!T[i].b) { const L = []; while (i < T.length && !T[i].b) L.push(T[i++]); legen(frag, L); continue; }
    const B = []; while (i < T.length && T[i].b) B.push(T[i++]);
    let j = i; const L = []; while (j < T.length && !T[j].b && !(T[j].n.nodeType === 1 && (T[j].n.matches('.inkbox,.inkneb,.pgraph,.anim') || T[j].n.querySelector('.inkbox,.inkneb')))) L.push(T[j++]);
    const d = document.createElement('div'); d.className = 'pst'; const l = document.createElement('div'); l.className = 'pst-l'; const r = document.createElement('div'); r.className = 'pst-r';
    if (B[0].k) { r.dataset.k = B[0].k.dataset.k; if (B[0].k.dataset.auf) r.dataset.auf = '1'; }
    d.append(l, r); d.style.setProperty('--pstw', Math.max(...B.map(t => t.w)) + 'px'); frag.append(d); B.forEach(t => r.append(t.n));
    legen(l, L); let n = L.findIndex(eng); if (n < 0) n = L.length;
    if (!n) { d.remove(); legen(frag, B); continue; }
    if (n < L.length) { l.replaceChildren(); legen(l, L.slice(0, n)); }
    /* Text viel kürzer als das Bild: Haften bringt nichts und risse eine Lücke, also wie bisher */
    if (l.offsetHeight < r.offsetHeight * .6) { d.remove(); legen(frag, [...B, ...L.slice(0, n)]); i += n; continue; }
    i += n; gebaut++;
    /* höher als der Bildschirm: Bild etwas kleiner, sonst haftet sein unterer Teil */
    const platz = sicht - oben - 10, sv = B.map(t => t.n.querySelector(':scope>svg')); let h = r.offsetHeight;
    if (h > platz && sv.every(Boolean)) { const sh = sv.reduce((a, s) => a + s.getBoundingClientRect().height, 0), f = (platz - (h - sh)) / sh; if (f >= .75) { d.style.setProperty('--pstw', Math.floor(Math.max(...B.map(t => t.w)) * f) + 'px'); h = r.offsetHeight; } }
    else if (h > platz) h -= B[B.length - 1].n.querySelector(':scope>.pcap')?.offsetHeight || 0; /* bei Animationen darf die Bildunterschrift unten hinausragen */
    d.style.setProperty('--pstt', Math.min(oben, sicht - h - 10) + 'px');
  }
  if (!gebaut || frag.scrollHeight === -1 || rt.offsetHeight > h0 * 1.1 + 40) { pstWeg(rt, alt); return; }
  rt.replaceChildren(...frag.childNodes); PST_ALT.set(rt, alt); rt.dataset.pst = '2';
}
function pstWeg(rt, alt) { alt.forEach(([e, c]) => e.replaceChildren(...c)); }
function pstAlle() { praesAngabe(); if (!document.querySelector('.anim-gross,.bild-gross')) document.querySelectorAll('.task.rtx:not([data-pst])').forEach(pstBau); }
{ let an = false, zeit = 0, breit = innerWidth, hoch = innerHeight;
  /* zwei Bilder später, damit Animationen und Schreibflächen schon gezeichnet sind */
  new MutationObserver(() => { if (an) return; an = true; requestAnimationFrame(() => { an = false; pstAlle(); }); }).observe(document.documentElement, { childList: true, subtree: true });
  addEventListener('resize', () => { clearTimeout(zeit); zeit = setTimeout(() => { if (breit === innerWidth && hoch === innerHeight || document.querySelector('.anim-gross,.bild-gross')) return; breit = innerWidth; hoch = innerHeight;
    document.querySelectorAll('.task.rtx[data-pst]').forEach(rt => { const a = PST_ALT.get(rt); if (a) { const auf = st.praesK; pstWeg(rt, a); PST_ALT.delete(rt); rt.querySelectorAll('[data-k]').forEach(e => { if (st.praes) e.toggleAttribute('data-auf', +e.dataset.k <= auf); }); } delete rt.dataset.pst; }); pstAlle(); }, 200); }); }
