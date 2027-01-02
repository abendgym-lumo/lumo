/* ---------- Hausübungen in Etappen (Johannes 02.01.2027) ----------
   Ein Aufgabenpaket kann in mehreren Teilen aufgegeben werden, jeder mit eigenem Abgabetermin. Es bleibt ein einziges Paket,
   daher bleiben Aufgabennummern, Zahlenwerte und Antworten gleich.
   Am Paket: etappen [{id, aufgaben:[ids], ab, bis, ts}], rest 'frei' = nicht Aufgegebenes ist freiwillige Übung (sonst ausgeblendet).
   Abgabe der Studierenden: pakete[<Paket>].etappen {<Etappe>: Zeitpunkt}.
   Ein Paket mit Abgabefrist ohne Etappen zählt als eine Hausübung mit allen Aufgaben (fristTs: wann die Frist gesetzt wurde).
   Nummer der Hausübung: fortlaufend im Kurs nach dem Tag, ab dem sie aufgegeben ist. So ändert Geplantes die Nummern von Aufgegebenem nicht. */
const hueTag = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
const hueDat = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
const huePlus = (s, n) => { const d = hueDat(s); d.setDate(d.getDate() + n); return hueTag(d); };
const hueKurz = s => { const d = hueDat(s); return ['So', 'Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa'][d.getDay()] + ',\u00a0' + d.getDate() + '.\u00a0' + (d.getMonth() + 1) + '.'; };
const hueMax = (a, b) => a > b ? a : b;
function hueHat(p) { return !!p?.etappen?.length; }
/* Etappen eines Pakets; eine bloße Abgabefrist gilt als Etappe „ganz“ */
function hueEt(p) {
  if (hueHat(p)) return p.etappen;
  if (!p?.frist || p.versteckt && !p.fristTs) return [];
  const ab = hueTag(new Date(p.fristTs || p.erstellt || 0));
  return [{ id: 'ganz', ganz: true, aufgaben: p.aufgaben, ab: ab > p.frist ? p.frist : ab, bis: p.frist, ts: p.fristTs || 0 }];
}
/* Alle Hausübungen eines Kurses mit Nummer. neu: Paket, das probeweise statt des gespeicherten gilt */
function hueListe(kid, neu) {
  const L = st.pakete.filter(p => p.klasse === kid).map(p => neu?.id === p.id ? neu : p).flatMap(p => hueEt(p).map(e => ({ p, e })));
  const c = (a, b) => a < b ? -1 : a > b ? 1 : 0;
  L.sort((a, b) => c(a.e.ab, b.e.ab) || (a.e.ts || 0) - (b.e.ts || 0) || c(a.e.bis, b.e.bis));
  L.forEach((x, i) => { x.nr = i + 1; });
  return L;
}
const hueNr = (p, e) => hueListe(p.klasse).find(x => x.p.id === p.id && x.e.id === e.id)?.nr || 0;
const hueGilt = e => e.ab <= today();
/* „Aufgaben 1–5“, mit den Nummern aus dem Paket */
function hueAufg(p, ids) {
  const N = p.aufgaben.map((id, i) => ids.includes(id) ? i + 1 : 0).filter(Boolean), T = [];
  if (!N.length) return 'keine Aufgaben';
  if (N.length === p.aufgaben.length && N.length > 1) return `alle ${N.length} Aufgaben`;
  N.forEach(n => { const l = T.at(-1); if (l && l[1] === n - 1) l[1] = n; else T.push([n, n]); });
  const S = T.flatMap(([a, b]) => a === b ? [a] : b === a + 1 ? [a, b] : [a + '–' + b]);
  return (N.length === 1 ? 'Aufgabe ' : 'Aufgaben ') + (S.length > 1 ? S.slice(0, -1).join(', ') + ' und ' + S.at(-1) : S[0]);
}
const hueName = p => p.titel.replace(/^(Haus)?[üÜ]bung( \d+)?: /i, '');
const hueTitel = (p, e, nr) => `${nr || hueNr(p, e)}. Hausübung: ${hueName(p)}`;

/* ---------- Studierende ---------- */
/* Welche Aufgaben des Pakets sichtbar sind. Beim „Testen“ durch die Lehrkraft alle. */
function hueSicht(p) {
  if (!hueHat(p) || st.testVon || p.rest === 'frei') return p.aufgaben;
  const S = new Set(p.etappen.filter(hueGilt).flatMap(e => e.aufgaben)); return p.aufgaben.filter(id => S.has(id));
}
const hueOffen = p => st.role === 'schueler' ? hueSicht(p) : p.aufgaben;
function hueVon(p, id) { return hueEt(p).find(e => (st.testVon || hueGilt(e)) && e.aufgaben.includes(id)) || null; }
const hueAbg = (e, rec) => rec?.etappen?.[e.id] || rec?.abgegeben || null;
function hueZu(p, rec, id) { const e = hueHat(p) && hueVon(p, id); return e ? !!hueAbg(e, rec) : !!rec.abgegeben; }
const hueSpaet = (e, abg) => hueTag(new Date(abg)) > e.bis;
const hueOk = (p, e, rec) => p.aufgaben.filter(id => e.aufgaben.includes(id) && rec?.tasks?.[id]?.ok).length;
/* Was im geöffneten Paket zu sehen ist: entweder eine Hausübung (st.curE) oder alles Freigegebene nach Hausübungen gegliedert. i = Stelle im Paket */
function hueGruppen(p, tasks) {
  const vis = new Set(hueSicht(p)), eine = st.curE && hueEt(p).find(e => e.id === st.curE), G = [], i = e => tasks.map((t, n) => e.aufgaben.includes(t.id) ? n : -1).filter(n => n >= 0);
  if (eine) G.push({ e: eine, idx: i(eine) });
  else if (!hueHat(p)) G.push({ e: null, idx: tasks.map((_, n) => n) });
  else {
    hueEt(p).filter(e => st.testVon || hueGilt(e)).forEach(e => G.push({ e, kopf: true, idx: i(e) }));
    const frei = tasks.map((t, n) => vis.has(t.id) && !hueVon(p, t.id) ? n : -1).filter(n => n >= 0);
    if (frei.length) G.push({ e: null, kopf: true, idx: frei });
  }
  const idx = G.flatMap(g => g.idx);
  return { G, idx: idx.length ? idx : [0], eine };
}
function hueTasks(p, tasks, g, dot) {
  return g.G.map(x => (x.kopf ? `<h3 class="hue-g">${x.e ? `${hueNr(p, x.e)}. Hausübung <span>bis ${hueKurz(x.e.bis)}</span>` : hueHat(p) && p.rest === 'frei' ? 'Freiwillige Übung' : 'Noch nicht aufgegeben'}</h3>` : '')
    + x.idx.map(i => `<button class="titem" data-act="goT" data-v="${i}" aria-current="${i === st.curT}"><span class="dot ${dot(tasks[i])}">${i + 1}</span><span class="small">${esc(tasks[i].ti)}</span></button>`).join('')).join('');
}
/* Zurück/Weiter innerhalb dessen, was zu sehen ist */
const hueNach = (g, d) => g.idx[g.idx.indexOf(st.curT) + d];
function hueAbgabe(p, rec, tasks) {
  const e = hueVon(p, tasks[st.curT].id), zu = klasseById(st.stud.klasse)?.archiviert;
  if (hueHat(p) && !e) return '<p class="small mut">Diese Aufgaben sind freiwillig, du musst sie nicht abgeben.</p>';
  const abg = e ? hueAbg(e, rec) : rec.abgegeben, was = e ? hueNr(p, e) + '. Hausübung' : 'Paket';
  if (abg) return `<p class="small"><b>${e ? was + ' abgegeben' : 'Abgegeben'}</b> am ${e ? hueKurz(hueTag(new Date(abg))) : dateDe(abg.slice(0, 10))}</p>`;
  if (zu) return '';
  const T = e ? tasks.filter(t => e.aufgaben.includes(t.id)) : tasks, off = T.filter(t => !rec.tasks[t.id]?.ok).length;
  return (e ? `<p class="small">Abgabe bis <b>${hueKurz(e.bis)}</b>${e.bis < today() ? ' (Frist vorbei)' : ''}</p>` : '')
    + (st.askSubmit ? `<p class="small">${off ? `Noch ${off === 1 ? 'eine Aufgabe' : off + ' Aufgaben'} offen. ` : ''}Danach kannst du ${e ? 'an dieser Hausübung ' : ''}nichts mehr ändern.</p><button class="pri" data-act="submit">Jetzt abgeben</button><button class="link" data-act="noSubmit">Abbrechen</button>` : `<button data-act="askSubmit">${was} abgeben</button>`);
}
/* Liste „Hausübungen“ oben im Kurs: offene zuerst, abgegebene zum Aufklappen */
function hueStud(k) {
  if (!k || k.archiviert) return '';
  const L = hueListe(k.id).filter(({ p, e }) => hueGilt(e) && sichtbar(p) && e.aufgaben.some(id => p.aufgaben.includes(id)));
  if (!L.length) return '';
  const zeile = ({ p, e, nr }) => {
    const rec = st.sdoc.pakete[p.id], abg = hueAbg(e, rec), n = p.aufgaben.filter(id => e.aufgaben.includes(id)).length, ok = hueOk(p, e, rec), spaet = !abg && e.bis < today(), heute = e.bis === today();
    const begonnen = p.aufgaben.some(id => e.aufgaben.includes(id) && rec?.tasks?.[id]?.v);
    return `<li class="${abg ? 'fertig' : spaet ? 'spaet' : ''}"><span class="hue-nr" aria-hidden="true">${nr}</span><div><b>${esc(hueTitel(p, e, nr))}</b><p class="small">${hueAufg(p, e.aufgaben)} · aufgegeben am ${hueKurz(e.ab)}</p><p class="small">${abg ? `<b>Abgegeben am ${hueKurz(hueTag(new Date(abg)))}</b>${hueSpaet(e, abg) ? ' (verspätet)' : ''}` : spaet ? `<b class="hue-rot">Frist war ${hueKurz(e.bis)}</b>` : `<b>Abgabe ${heute ? 'heute' : 'bis ' + hueKurz(e.bis)}</b>`} · ${ok} von ${n} gelöst</p></div><button class="${abg ? '' : 'pri'}" data-act="openHue" data-v="${esc(p.id + '|' + e.id)}" aria-label="${esc((abg ? 'Ansehen: ' : begonnen ? 'Weiter: ' : 'Starten: ') + hueTitel(p, e, nr))}">${abg ? 'Ansehen' : begonnen ? 'Weiter' : 'Starten'}</button></li>`;
  };
  const fertig = x => hueAbg(x.e, st.sdoc.pakete[x.p.id]), F = L.filter(fertig).reverse(), O = L.filter(x => !fertig(x));
  return `<section class="hue" aria-labelledby="hueH"><h3 id="hueH">Hausübungen</h3>${O.length ? `<ul>${O.map(zeile).join('')}</ul>` : '<p class="small hue-ok">Alles abgegeben.</p>'}${F.length ? `<details><summary>Abgegeben (${F.length})</summary><ul>${F.map(zeile).join('')}</ul></details>` : ''}</section>`;
}
/* Zeile auf der Paket-Kachel */
function hueKachelStud(p) {
  const E = hueEt(p).filter(hueGilt);
  return E.length ? E.map(e => { const a = hueAbg(e, st.sdoc.pakete[p.id]); return `${hueNr(p, e)}. Hausübung: ${a ? '<b>abgegeben</b>' : 'bis ' + hueKurz(e.bis)}`; }).join('<br>') : p.frist ? 'Abgabe bis ' + dateDe(p.frist) : 'ohne Frist';
}
/* Gedruckt wird, was zu sehen ist; die Nummern bleiben die des Pakets */
function hueDruck(p) {
  if (S.canTeach && st.role !== 'schueler') return { aufgaben: p.aufgaben, titel: p.titel };
  const e = st.curP === p.id && st.curE && hueEt(p).find(x => x.id === st.curE);
  return e ? { aufgaben: p.aufgaben.filter(id => e.aufgaben.includes(id)), titel: hueTitel(p, e) } : { aufgaben: hueSicht(p), titel: p.titel };
}
{
  const auf = H.openP, zu = H.closeP, ab = H.submit, test = H.testP;
  H.openP = v => { st.curE = null; return auf(v); };
  H.testP = v => { st.curE = null; return test(v); };
  H.closeP = () => { st.curE = null; return zu(); };
  H.openHue = v => {
    const i = v.indexOf('|'), p = st.pakete.find(x => x.id === v.slice(0, i)), e = p && hueEt(p).find(x => x.id === v.slice(i + 1)); if (!e) return;
    auf(p.id); st.curE = e.id;
    const rec = st.sdoc.pakete[p.id], T = p.aufgaben.map(taskById).filter(Boolean), I = T.map((t, n) => e.aufgaben.includes(t.id) ? n : -1).filter(n => n >= 0);
    st.curT = I.find(n => !rec.tasks[T[n].id]?.ok) ?? I[0] ?? 0; render(); window.scrollTo(0, 0);
  };
  H.submit = () => {
    const p = st.pakete.find(x => x.id === st.curP), T = p.aufgaben.map(taskById).filter(Boolean), e = hueHat(p) && hueVon(p, T[st.curT]?.id);
    if (!e) return ab();
    const rec = st.sdoc.pakete[p.id]; (rec.etappen = rec.etappen || {})[e.id] = new Date().toISOString(); st.askSubmit = false; saveStudent(); toast(`${hueNr(p, e)}. Hausübung abgegeben.`); render();
  };
}

/* ---------- Lehrkraft ---------- */
const hueAbgN = (p, e) => realAbg().filter(a => a.pakete?.[p.id] && hueAbg(e, a.pakete[p.id])).length;
const hueStand = e => e.ab > today() ? 'geplant' : e.bis < today() ? 'vorbei' : 'läuft';
/* Kachel: laufende und nächste Hausübungen */
function hueKachel(p) {
  const E = hueListe(p.klasse).filter(x => x.p.id === p.id); if (!E.length) return '';
  const wort = e => ({ geplant: 'ab ' + hueKurz(e.ab), vorbei: 'war bis ' + hueKurz(e.bis), läuft: 'bis ' + hueKurz(e.bis) })[hueStand(e)];
  const akt = E.filter(x => hueStand(x.e) !== 'vorbei'), Z = (akt.length ? akt : E.slice(-1)).slice(0, 2), mehr = E.length - Z.length;
  return `<p class="small hue-k">${Z.map(({ e, nr }) => `<b>${nr}. Hausübung:</b> ${hueAufg(p, e.aufgaben)}, ${wort(e)}`).join('<br>')}${mehr ? `<br>und ${mehr === 1 ? 'eine weitere' : mehr + ' weitere'}` : ''}</p>`;
}
const hueBtn = p => `<button data-act="hueAuf" data-v="${esc(p.id)}" aria-label="${esc('„' + p.titel + '“ als Hausübung aufgeben')}" title="Alle oder nur einige Aufgaben mit Abgabetermin aufgeben">Als Hausübung</button>`;
/* Übersicht der Hausübungen im Kurs, oben in der Übersicht */
function hueLehrer(k) {
  const L = hueListe(k.id); if (!L.length) return '';
  const zeile = ({ p, e, nr }) => {
    const n = hueAbgN(p, e), s = hueStand(e);
    return `<li class="${s === 'vorbei' ? 'fertig' : ''}"><span class="hue-nr" aria-hidden="true">${nr}</span><div><b>${esc(hueTitel(p, e, nr))}</b>${p.versteckt ? ' <span class="chip aus">ausgeblendet</span>' : ''}<p class="small">${hueAufg(p, e.aufgaben)} · ${s === 'geplant' ? `<b>geplant:</b> ab ${hueKurz(e.ab)}, Abgabe bis ${hueKurz(e.bis)}` : `aufgegeben am ${hueKurz(e.ab)}, Abgabe bis <b>${hueKurz(e.bis)}</b> · ${n} abgegeben`}</p></div>
     <span class="hue-b">${s === 'geplant' ? '' : `<button class="sm" data-act="hueErg" data-v="${esc(p.id + '|' + e.id)}" aria-label="Ergebnisse der ${nr}. Hausübung">Ergebnisse</button>`}<button class="sm" data-act="hueAend" data-v="${esc(p.id + '|' + e.id)}" aria-label="${nr}. Hausübung ändern">Ändern</button></span></li>`;
  };
  const von = s => L.filter(x => hueStand(x.e) === s), auf = (t, X) => X.length ? `<details><summary>${t} (${X.length})</summary><ul>${X.map(zeile).join('')}</ul></details>` : '', la = von('läuft');
  return `<section class="hue" aria-labelledby="hueH"><h3 id="hueH">Hausübungen</h3>${la.length ? `<ul>${la.map(zeile).join('')}</ul>` : '<p class="small hue-ok">Im Moment ist keine Hausübung offen.</p>'}${auf('Geplant', von('geplant'))}${auf('Frist vorbei', von('vorbei').reverse())}</section>`;
}
async function hueSpeichern(p, E, frei) {
  const o = { ...p, etappen: E, frist: '' }; delete o.fristTs; delete o.rest;
  if (E.length) { delete o.versteckt; if (frei) o.rest = 'frei'; } else { delete o.etappen; if (!frei) o.versteckt = true; }
  try { await dset('pakete/' + o.id, o); } catch (e) { toast('Speichern fehlgeschlagen: ' + (e?.message || e)); return null; }
  st.pakete = st.pakete.map(x => x.id === o.id ? o : x); return o;
}
/* Fenster „Als Hausübung aufgeben“. eid: bestehende Hausübung ändern */
function hueDialog(pid, eid) {
  const P = () => st.pakete.find(x => x.id === pid); if (!P()) return;
  document.querySelectorAll('details.lzmehr[open]').forEach(d => d.removeAttribute('open'));
  const vor = document.activeElement, D = document.createElement('dialog'); D.className = 'anoD hueD'; D.setAttribute('aria-labelledby', 'hueDH');
  let d, loesch = null;
  const E = () => hueEt(P()), sonst = () => E().filter(e => e.id !== d.eid), wo = id => sonst().find(e => e.aufgaben.includes(id));
  const frei = () => P().aufgaben.filter(id => taskById(id) && !wo(id));
  const anfang = id => {
    const e = id && E().find(x => x.id === id); d = { eid: e ? id : null };
    if (e) Object.assign(d, { sel: new Set(e.aufgaben.filter(a => P().aufgaben.includes(a))), ab: e.ab, bis: e.bis });
    else { const l = E().reduce((a, x) => hueMax(a, x.bis), ''), F = frei(); d.ab = hueMax(today(), l); d.bis = huePlus(d.ab, 7); d.sel = new Set(F.length <= 6 ? F : F.slice(0, 5)); }
    d.plan = false; d.je = d.sel.size || 5; d.rest = P().rest === 'frei'; d.bisFix = !!e;
  };
  /* Was gespeichert würde; die erste neue Etappe steht vorne */
  const neu = () => {
    const p = P(), ord = s => p.aufgaben.filter(id => s.has(id)), ts = Date.now(), alt = d.eid && E().find(e => e.id === d.eid);
    const N = [{ id: alt && !alt.ganz ? alt.id : uid(), aufgaben: ord(d.sel), ab: d.ab, bis: d.bis, ts: alt ? alt.ts : ts }];
    if (d.plan && !alt) { const R = frei().filter(id => !d.sel.has(id)); for (let i = 0, w = 1; i < R.length; i += d.je, w++) N.push({ id: uid(), aufgaben: R.slice(i, i + d.je), ab: huePlus(d.ab, 7 * w), bis: huePlus(d.bis, 7 * w), ts: ts + w }); }
    return { N, alle: [...sonst().map(e => e.ganz ? { id: uid(), aufgaben: e.aufgaben, ab: e.ab, bis: e.bis, ts: e.ts } : e), ...N] };
  };
  const fehler = () => !d.sel.size ? 'Wähle mindestens eine Aufgabe aus.' : !d.ab || !d.bis ? 'Bitte beide Tage eintragen.' : d.bis < d.ab ? 'Der Abgabetermin liegt vor dem Tag, an dem du aufgibst.' : '';
  const $d = s => D.querySelector(s);
  /* Nur die Vorschau neu schreiben, damit Eingabefelder den Fokus behalten */
  const vorschau = () => {
    const f = fehler(), b = $d('[data-ok]'); if (!b) return; b.disabled = !!f;
    const n = d.sel.size, R = frei().length - n; $d('.hue-n').textContent = n + (n === 1 ? ' Aufgabe' : ' Aufgaben') + ' ausgewählt';
    const pl = $d('.hue-plan'); if (pl) pl.hidden = R < 1;
    if (f) { $d('.hue-v').innerHTML = `<b class="hue-rot">${f}</b>`; return; }
    const { N, alle } = neu(), p2 = { ...P(), etappen: alle, frist: '' }, L = hueListe(p2.klasse, p2);
    $d('.hue-v').innerHTML = N.map(e => `<div><b>${L.find(x => x.p.id === pid && x.e.id === e.id).nr}. Hausübung:</b> ${hueAufg(p2, e.aufgaben)}, ${hueKurz(e.ab)} bis ${hueKurz(e.bis)}</div>`).join('');
  };
  const zeichne = () => {
    const p = P(), F = frei(), T = p.aufgaben.map((id, i) => ({ id, i, t: taskById(id) })).filter(x => x.t), nr = e => hueNr(p, e);
    const da = d.eid ? '' : E().length ? `<ul class="hue-da">${hueListe(p.klasse).filter(x => x.p.id === pid).map(({ e, nr }) => `<li><span><b>${nr}. Hausübung:</b> ${hueAufg(p, e.aufgaben)}, ${hueKurz(e.ab)} bis ${hueKurz(e.bis)}</span><button type="button" class="link" data-aend="${esc(e.id)}" aria-label="${nr}. Hausübung ändern">Ändern</button></li>`).join('')}</ul>` : '';
    const rest = `<fieldset class="hue-f"><legend>Aufgaben, die noch nicht aufgegeben sind</legend><label class="inl"><input type="radio" name="hueR" value="" ${d.rest ? '' : 'checked'}> sind für Studierende ausgeblendet</label><label class="inl"><input type="radio" name="hueR" value="frei" ${d.rest ? 'checked' : ''}> sind als freiwillige Übung sichtbar</label></fieldset>`;
    D.innerHTML = LZB(`<h2 id="hueDH" tabindex="-1">${d.eid ? nr(E().find(e => e.id === d.eid)) + '. Hausübung ändern' : 'Als Hausübung aufgeben'}</h2><p class="small mut hue-t">${esc(p.titel)}</p>${da}
     ${!d.eid && !F.length ? `<p>Alle Aufgaben dieses Pakets sind schon aufgegeben.</p>${rest}<div class="row"><button type="button" class="pri" data-zu>Fertig</button></div>` : `
     <fieldset class="hue-f"><legend>Welche Aufgaben?</legend><div class="row hue-w">${d.eid ? '' : [5, 10].filter(n => n < F.length).map(n => `<button type="button" class="sm" data-n="${n}">Nächste ${n}</button>`).join('')}<button type="button" class="sm" data-n="999">${E().length && !d.eid ? 'Alle übrigen' : 'Alle'}</button><button type="button" class="sm" data-n="0">Keine</button><span class="small hue-n" role="status"></span></div>
      <div class="hue-a">${T.map(({ id, i, t }) => { const e = wo(id); return `<label class="${e ? 'weg' : ''}"><input type="checkbox" data-id="${esc(id)}" ${e ? 'disabled' : d.sel.has(id) ? 'checked' : ''}><span class="hue-z">${i + 1}</span><span>${esc(t.ti)}</span>${e ? `<span class="small">${nr(e)}. Hausübung</span>` : ''}</label>`; }).join('')}</div></fieldset>
     <div class="f3 hue-d"><label>Aufgeben am<input type="date" data-f="ab" value="${d.ab}" required></label><label>Abgabe bis<input type="date" data-f="bis" value="${d.bis}" required></label></div>
     ${d.eid ? '' : `<div class="hue-plan"><label class="inl"><input type="checkbox" data-f="plan" ${d.plan ? 'checked' : ''}> Die übrigen Aufgaben gleich mitplanen, jede Woche</label> <input type="number" data-f="je" min="1" max="50" value="${d.je}" aria-label="Aufgaben je Woche"> <span>Aufgaben</span></div>`}
     ${rest}
     <div class="hue-v" role="status"></div>
     <div class="row"><button type="button" class="pri" data-ok>${d.eid ? 'Speichern' : 'Aufgeben'}</button><button type="button" data-zu>Abbrechen</button><span class="sp"></span>${d.eid ? (loesch ? `<button type="button" class="dng" data-weg>Wirklich löschen</button>` : `<button type="button" class="link dng" data-fragweg>Löschen</button>`) : ''}</div>${loesch ? `<p class="small" role="alert">Die Aufgaben sind dann nicht mehr aufgegeben, und die Nummern der späteren Hausübungen rücken nach. Antworten bleiben gespeichert.</p>` : ''}`}`);
    vorschau(); { const a = $d('.hue-a'), c = a?.querySelector(':checked'); if (c && D.open) a.scrollTop = c.closest('label').offsetTop - a.offsetTop - 40; }
  };
  const merk = () => { d.sel = new Set([...D.querySelectorAll('[data-id]:checked')].map(x => x.dataset.id)); };
  const fertig = text => { D.close(); const y = window.scrollY; render(); window.scrollTo(0, y); toast(text); };
  D.addEventListener('input', e => {
    const x = e.target, f = x.dataset.f;
    if (x.dataset.id) { merk(); if (!d.jeFix) { d.je = d.sel.size || 5; const j = $d('[data-f=je]'); if (j) j.value = d.je; } }
    else if (f === 'ab') { d.ab = x.value; if (x.value && !d.bisFix) { d.bis = huePlus(x.value, 7); $d('[data-f=bis]').value = d.bis; } }
    else if (f === 'bis') { d.bis = x.value; d.bisFix = true; }
    else if (f === 'plan') d.plan = x.checked;
    else if (f === 'je') { d.je = Math.max(1, Math.min(50, Math.floor(+x.value) || 1)); d.jeFix = true; }
    else if (x.name === 'hueR') d.rest = x.value === 'frei';
    vorschau();
  });
  D.addEventListener('click', async e => {
    if (e.target === D) return D.close();
    const b = e.target.closest('button'); if (!b) return;
    if ('zu' in b.dataset) {
      /* „Fertig“, wenn nichts mehr aufzugeben ist: nur die Wahl für den Rest sichern */
      if (b.classList.contains('pri') && d.rest !== (P().rest === 'frei') && hueHat(P())) { if (!await hueSpeichern(P(), P().etappen, d.rest)) return; return fertig('Gespeichert.'); }
      return D.close();
    }
    if (b.dataset.n) { const n = +b.dataset.n; d.sel = new Set(frei().slice(0, n)); D.querySelectorAll('[data-id]').forEach(x => { x.checked = d.sel.has(x.dataset.id); }); if (!d.jeFix && n) { d.je = d.sel.size; const j = $d('[data-f=je]'); if (j) j.value = d.je; } return vorschau(); }
    if (b.dataset.aend) { anfang(b.dataset.aend); zeichne(); return $d('h2').focus(); }
    if ('fragweg' in b.dataset) { loesch = true; zeichne(); return $d('[data-weg]').focus(); }
    if ('weg' in b.dataset) { const o = await hueSpeichern(P(), sonst(), P().rest === 'frei'); if (o) fertig(o.versteckt ? 'Hausübung gelöscht. Das Paket ist jetzt ausgeblendet.' : 'Hausübung gelöscht.'); return; }
    if ('ok' in b.dataset) {
      if (fehler() || b.disabled) return; b.disabled = true;
      const { N, alle } = neu(), o = await hueSpeichern(P(), alle, d.rest); if (!o) { b.disabled = false; return; }
      const e0 = N[0], t = `${hueNr(o, e0)}. Hausübung${N.length > 1 ? ` und ${N.length - 1} weitere` : ''}`;
      fertig(d.eid ? `${t} gespeichert.` : N.length > 1 ? `${t} eingeplant.` : hueGilt(e0) ? `${t} aufgegeben, Abgabe bis ${hueKurz(e0.bis)}` : `${t} geplant, sichtbar ab ${hueKurz(e0.ab)}`);
    }
  });
  D.addEventListener('close', () => {
    D.remove(); const v = vor?.dataset?.v, a = vor?.dataset?.act;
    const z = vor?.isConnected ? vor : a && document.querySelector(`[data-act="${a}"][data-v="${CSS.escape(v || '')}"]`) || document.querySelector(`[data-act=hueAuf][data-v="${CSS.escape(pid)}"]`);
    z?.focus({ preventScroll: true });
  });
  anfang(eid); document.body.append(D); D.showModal(); zeichne(); $d('h2').focus();
}
Object.assign(H, {
  hueAuf: v => hueDialog(v),
  hueAend: v => { const i = v.indexOf('|'); hueDialog(v.slice(0, i), v.slice(i + 1)); },
  hueErg: v => { const i = v.indexOf('|'); st.aus = v.slice(0, i); st.ausE = v.slice(i + 1); st.ltab = 'auswertung'; render(); window.scrollTo(0, 0); }
});
{ const alt = H.ausw; H.ausw = v => { st.ausE = null; return alt(v); }; }

/* Ergebnisse je Hausübung (Einbau in auswertung und copyCsv: build_physik.py) */
const hueAusE = p => hueEt(p).find(e => e.id === st.ausE) || null;
function hueAusWahl(p) {
  const E = hueListe(p.klasse).filter(x => x.p.id === p.id); if (!hueHat(p)) return '';
  return `<select id="ausEt" aria-label="Hausübung" style="width:auto"><option value="">Ganzes Paket</option>${E.map(({ e, nr }) => `<option value="${esc(e.id)}" ${e.id === st.ausE ? 'selected' : ''}>${nr}. Hausübung (${hueAufg(p, e.aufgaben)})</option>`).join('')}</select>`;
}
document.addEventListener('change', e => { if (e.target.id === 'ausEt') { st.ausE = e.target.value || null; render(); document.getElementById('ausEt')?.focus(); } });
/* Abgegeben: eine Hausübung bzw. beim ganzen Paket alle schon aufgegebenen */
function hueFertig(p, ps) { const e = hueAusE(p), E = e ? [e] : hueEt(p).filter(hueGilt); return E.length ? E.every(x => hueAbg(x, ps)) : !!ps.abgegeben; }
function hueStatus(p, ps) {
  const e = hueAusE(p) || (hueHat(p) ? null : hueEt(p)[0]);
  if (e) { const a = hueAbg(e, ps); return a ? `${hueSpaet(e, a) ? '<b>verspätet</b>' : 'abgegeben'} am ${hueKurz(hueTag(new Date(a)))}` : e.aufgaben.some(id => ps.tasks?.[id]?.v) ? 'in Arbeit' : 'noch nicht begonnen'; }
  if (hueHat(p)) { const E = p.etappen.filter(hueGilt); return `${E.filter(x => hueAbg(x, ps)).length} von ${E.length} ${E.length === 1 ? 'Hausübung' : 'Hausübungen'} abgegeben`; }
  return ps.abgegeben ? 'abgegeben' : 'in Arbeit';
}
function hueCsv(p, ps) {
  const e = hueAusE(p), d = a => a ? dateDe(hueTag(new Date(a))) : '';
  if (e) return d(hueAbg(e, ps)); if (!hueHat(p)) return d(ps.abgegeben);
  return hueListe(p.klasse).filter(x => x.p.id === p.id && hueAbg(x.e, ps)).map(x => x.nr + '. Hausübung: ' + d(hueAbg(x.e, ps))).join('; ');
}

/* Paket bearbeiten: Sind Teile aufgegeben, stehen die Termine dort und nicht im Feld Abgabefrist */
{
  const ed = paketEditor, sp = H.saveP, aus = H.ausP;
  paketEditor = () => { const p = st.editP, h = ed(); return hueHat(p) ? h.replace(/<label>Abgabefrist<input id="pFrist"[^>]*><\/label>/, `<div class="hue-e"><input id="pFrist" type="hidden" value=""><b>Hausübungen</b>${hueEt(p).map(e => `<span class="small">${hueAufg(p, e.aufgaben)}: bis ${hueKurz(e.bis)}</span>`).join('')}<span class="small mut">Ändern in der Übersicht mit „Als Hausübung“.</span></div>`) : h; };
  H.saveP = async () => {
    syncP(); const p = st.editP, war = p && st.pakete.find(x => x.id === p.id);
    if (p) {
      if (war && war.klasse !== p.klasse) { delete p.etappen; delete p.rest; }
      if (hueHat(p)) p.etappen = p.etappen.map(e => ({ ...e, aufgaben: e.aufgaben.filter(id => p.aufgaben.includes(id)) })).filter(e => e.aufgaben.length);
      if (p.frist && !war?.frist && !p.versteckt) p.fristTs = Date.now();
    }
    return sp();
  };
  /* Frist auf einem ausgeblendeten Paket: aufgegeben ist es erst mit dem Einblenden */
  H.ausP = v => { const p = st.pakete.find(x => x.id === v); if (p?.versteckt && p.frist && !p.fristTs) p.fristTs = Date.now(); return aus(v); };
  /* Neue Fassung eines fertigen Pakets: ausgetauschte Aufgaben bleiben in ihrer Hausübung */
  for (const name of ['pkVorlageUpd', 'pkVorlageUpdAlle']) {
    const alt = H[name];
    H[name] = async v => {
      const vor = new Map(st.pakete.filter(hueHat).map(p => [p.id, [...p.aufgaben]])); await alt(v); let n = 0;
      for (const p of st.pakete.filter(hueHat)) {
        const A = vor.get(p.id); if (!A || A.join() === p.aufgaben.join()) continue;
        const weg = new Set(p.etappen.flatMap(e => e.aufgaben).filter(id => p.aufgaben.includes(id)));
        const E = p.etappen.map(e => ({ ...e, aufgaben: e.aufgaben.map(id => { if (p.aufgaben.includes(id)) return id; const z = p.aufgaben[A.indexOf(id)]; return z && !weg.has(z) ? (weg.add(z), z) : null; }).filter(Boolean) })).filter(e => e.aufgaben.length);
        if (!E.length) continue;
        p.etappen = E; n++; try { await dset('pakete/' + p.id, p); } catch (e) { toast('Speichern fehlgeschlagen: ' + (e?.message || e)); }
      }
      if (n) render();
    };
  }
}
