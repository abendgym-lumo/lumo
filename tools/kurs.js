/* ---------- Kursansicht nach Themengebieten (Johannes 29.12.2026) ----------
   Jedes Themengebiet ist ein Abschnitt, darin stehen Lernpfade und Aufgabenpakete als Kacheln.
   Neuer Kurs (Kursfeld voll, siehe app.js): alle Lernpfade von Lumo eingeblendet, alle Aufgabenpakete ausgeblendet.
   Extra-Lernpfade kommen nicht von selbst dazu, sie stehen als kleine Voransicht im Themengebiet. */
function lzExtra(x) { return /^(Übung: )?Extra\b/.test(x.titel || ''); }
function lzMin(x) { const m = /[Ee]twa (\d+) Minuten/.exec(x.beschr || ''); return m ? 'etwa ' + m[1] + ' min' : ''; }
function lzWort(n, was) { return n + ' ' + (was === 'pf' ? (n === 1 ? 'Lernpfad' : 'Lernpfade') : (n === 1 ? 'Aufgabenpaket' : 'Aufgabenpakete')); }

/* Schalter „für Studierende sichtbar“, auf jeder Kachel an derselben Stelle */
function lzSchalter(x, kind) {
  const an = !x.versteckt;
  return `<button class="lzsw" role="switch" aria-checked="${an}" data-act="lzSw" data-v="${esc(kind + '|' + x.id)}" aria-label="${esc('„' + x.titel + '“ für Studierende eingeblendet')}" title="${an ? 'Studierende sehen das. Klick blendet es aus.' : 'Studierende sehen das nicht. Klick blendet es ein.'}"><i aria-hidden="true"></i><span aria-hidden="true">${an ? 'Eingeblendet' : 'Ausgeblendet'}</span></button>`;
}
function lzKachelPf(pf) {
  const subs = pfadSubs(pf), fe = subs.filter(a => pfDone(pf, a.pfade[pf.id])).length, fo = st.fortPf === pf.id;
  const info = [pf.schritte.length + (pf.schritte.length === 1 ? ' Schritt' : ' Schritte'), lzMin(pf), subs.length ? subs.length + ' begonnen, ' + fe + ' fertig' : ''].filter(Boolean).join(' · ');
  return `<div class="card lzk lzt${pf.versteckt ? ' aus' : ''}${fo ? ' voll' : ''}"><div class="lzt-k"><h4>${pfNrB(pf)}${esc(pf.titel)}</h4>${lzMenu(pf.titel, `<button data-act="oPf" data-v="${esc(pf.id)}">Bearbeiten</button>${skBtn(pf)}${subs.length ? `<button data-act="fortPf" data-v="${esc(pf.id)}">${fo ? 'Fortschritt schließen' : 'Fortschritt ansehen'}</button>` : ''}${zurBtn(pf, 'Pf')}${delBtn(pf.id, 'Pf')}`)}</div>
   <p class="small mut lzk-i">${info}</p>
   <div class="lzk-b"><button data-act="praesPf" data-v="${esc(pf.id)}" aria-label="${esc('Lernpfad „' + pf.titel + '“ am Beamer präsentieren')}">▶ Präsentieren</button><button data-act="testPf" data-v="${esc(pf.id)}" aria-label="${esc('Lernpfad „' + pf.titel + '“ testen')}">Testen</button></div>${lzSchalter(pf, 'Pf')}
   ${fo ? `<div class="scroll" style="margin-top:6px"><table class="ev"><thead><tr><th>Name</th>${pf.schritte.map((s, i) => `<th title="${esc(s.titel)}">${i + 1}</th>`).join('')}</tr></thead><tbody>${subs.map(a => `<tr><td>${esc(a.name || 'ohne Namen')}</td>${pf.schritte.map((_, i) => a.pfade[pf.id].done?.[i] ? '<td class="c ok1">✓</td>' : '<td class="c open">–</td>').join('')}</tr>`).join('')}</tbody></table></div>` : ''}</div>`;
}
function lzKachelPk(p) {
  const s = stats(p), late = p.frist && p.frist < today();
  const info = [p.aufgaben.length + (p.aufgaben.length === 1 ? ' Aufgabe' : ' Aufgaben'), p.frist ? (late ? 'Frist vorbei: ' : 'Frist: ') + dateDe(p.frist) : 'ohne Frist', s.started ? s.started + ' begonnen, ' + s.done + ' abgegeben' : ''].filter(Boolean).join(' · ');
  const del = st.delAsk === p.id ? `<button class="dng" data-act="delP" data-v="${esc(p.id)}">Wirklich löschen</button><button class="link" data-act="delNo">Abbrechen</button>` : `<button class="link dng" data-act="delAskP" data-v="${esc(p.id)}">Löschen</button>`;
  return `<div class="card lzk lzt lzt-pk${p.versteckt ? ' aus' : ''}"><div class="lzt-k"><h4>${esc(p.titel)}</h4>${lzMenu(p.titel, `<button data-act="oP" data-v="${esc(p.id)}">Bearbeiten und Frist setzen</button><button data-act="ausw" data-v="${esc(p.id)}">Ergebnisse</button>${skBtnP(p)}${zurBtn(p, 'P')}${del}`)}</div>
   <p class="small mut lzk-i">${info}</p>
   <div class="lzk-b"><button data-act="praesPk" data-v="${esc(p.id)}" aria-label="${esc('Aufgabenpaket „' + p.titel + '“ am Beamer präsentieren')}">▶ Präsentieren</button><button data-act="testP" data-v="${esc(p.id)}" aria-label="${esc('Aufgabenpaket „' + p.titel + '“ testen')}">Testen</button></div>${lzSchalter(p, 'P')}</div>`;
}
/* Dieselben Kacheln auch in den Reitern Lernpfade und Aufgabenpakete */
pfKachel = lzKachelPf; pkKachel = lzKachelPk;

/* Kleine Voransicht für Extras: noch nicht im Kurs oder ausgeblendet */
function lzExtraZeile(x, was) {
  const pf = was === 'pf', n = (pf ? x.schritte : x.aufgaben).length, v = pf ? null : PK_VORLAGEN.find(y => y.id === (x.vorlage || x.id));
  const info = [n + (pf ? (n === 1 ? ' Schritt' : ' Schritte') : (n === 1 ? ' Aufgabe' : ' Aufgaben')), pf ? lzMin(x) : 'Aufgabenpaket'].filter(Boolean).join(' · ');
  const text = (x.beschr || v?.beschr || '').replace(/\s*[Ee]twa \d+ Minuten\.?/, '');
  return `<li><div><b>${esc(x.titel)}</b><br><span class="small mut">${info}</span>${text ? `<p class="small" title="${esc(text)}">${esc(text)}</p>` : ''}</div><button class="sm" data-act="lzExEin" data-v="${esc(was + '|' + (x.vorlage || '') + '|' + x.id)}" aria-label="${esc('„' + x.titel + '“ einblenden')}">Einblenden</button></li>`;
}
/* Themengebiete im Kurs (Johannes, 2.1.2027): Am Abendgymnasium stehen Lernpfade und Aufgabenpakete unter wenigen gemeinsamen Überschriften.
   Die Vorlagen tragen dafür das Feld gruppe, LZ_GRUPPEN gibt je Modul die Reihenfolge an (beides aus tools/mathe_pfade_gen.py).
   Die feinen Themen (lzThema) bleiben für Aufgabenbank, Schularbeit, Lernstand und die Themenwahl beim Anlegen eines Kurses. */
/* Abendgymnasium: Die Kurszeile der Werkzeug-Seite kennt die Schulart nicht, aber die Stufe (Modul statt Klasse). */
const lzGrAn = k => typeof LZ_GRUPPEN !== 'undefined' && !!k && k.stufe !== 'Klasse' && kSek(k) !== 1 && !!LZ_GRUPPEN[k.modul];
const lzGrTh = {};   /* Modul → Thema → Gruppe: für eigene Lernpfade und Pakete und für Vorlagen ohne gruppe */
function lzGr(x, was, k) {
  const th = lzThema(x, was);
  if (!lzGrAn(k)) return th;
  const V = (was === 'pf' ? PF_VORLAGEN : PK_VORLAGEN).find(v => v.id === (x.vorlage || x.id));
  if (V?.gruppe && +V.m === +k.modul) return V.gruppe;
  const m = lzGrTh[k.modul] || (lzGrTh[k.modul] = (() => { const o = {}; PF_VORLAGEN.forEach(v => { if (+v.m !== +k.modul || !v.gruppe) return; const t = lzThema(v, 'pf'); if (t && !o[t]) o[t] = v.gruppe; }); return o; })());
  return m[th] || th;
}
function lzGrOrd(k) {
  const T = k ? klThemen(k) : [];
  if (!lzGrAn(k)) return T;
  const G = LZ_GRUPPEN[k.modul];
  return [...G, ...T.filter(t => !G.includes(t))];
}
lzGruppen = function (L, was) {
  const k = klasseById(defKl()), ord = lzGrOrd(k), m = new Map();
  L.forEach(x => { const t = lzGr(x, was, k); if (!m.has(t)) m.set(t, []); m.get(t).push(x); });
  const r = t => { const i = ord.indexOf(t); return t === '' ? 1e9 : i < 0 ? 1e6 : i; };
  return [...m.entries()].sort((a, b) => r(a[0]) - r(b[0]));
};
function lzThemen() {
  const m = new Map(), g = th => m.get(th) || (m.set(th, { th, pf: [], pk: [], ex: [] }), m.get(th));
  const leg = (L, was, feld) => lzGruppen(L, was).forEach(([th, X]) => X.forEach(x => feld === 'ex' ? g(th).ex.push([x, was]) : g(th)[feld].push(x)));
  const klein = x => lzExtra(x) && x.versteckt;
  leg(st.pfade.filter(x => !klein(x)), 'pf', 'pf'); leg(st.pakete.filter(x => !klein(x)), 'pk', 'pk');
  leg([...st.pfade.filter(klein), ...pfVorlagen().filter(lzExtra)], 'pf', 'ex'); leg([...st.pakete.filter(klein), ...pkVorlagen().filter(lzExtra)], 'pk', 'ex');
  const ord = lzGrOrd(klasseById(defKl())), r = t => { const i = ord.indexOf(t); return t === '' ? 1e9 : i < 0 ? 1e6 : i; };
  return [...m.values()].sort((a, b) => r(a.th) - r(b.th));
}
/* Lernpfade, darunter Aufgabenpakete. Bei höchstens zwei Kacheln je Art stehen beide am PC nebeneinander, damit die Seite kurz bleibt. */
function lzPaar(A, B) {
  const t = (L, w) => L.length ? `<div><h4 class="lzth-u">${w}</h4><div class="grid lzkg">${L.join('')}</div></div>` : '';
  return A.length + B.length ? `<div class="lzpaar${A.length && B.length && A.length < 3 && B.length < 3 ? ' neben' : ''}">${t(A, 'Lernpfade')}${t(B, 'Aufgabenpakete')}</div>` : '';
}
function lzThemaHTML(t, i) {
  const zu = lzZu().has(lzZuK('k', t.th)), id = 'lzth-' + i;
  const an = L => L.filter(x => !x.versteckt).length;
  const zahl = [t.pf.length ? lzWort(t.pf.length, 'pf') : '', t.pk.length ? `${an(t.pk)} von ${t.pk.length} ${t.pk.length === 1 ? 'Aufgabenpaket' : 'Aufgabenpaketen'} eingeblendet` : ''].filter(Boolean).join(' · ');
  return `<section class="lzth"><h3><button class="thtog" data-act="thZu" data-v="${esc('k|' + t.th)}" aria-expanded="${!zu}" aria-controls="${id}"><span>${esc(t.th || 'Ohne Themengebiet')}</span> <span class="thn">${zahl}</span></button></h3><div id="${id}" class="lzth-i"${zu ? ' hidden' : ''}>
   ${lzPaar(t.pf.map(lzKachelPf), t.pk.map(lzKachelPk))}
   ${t.ex.length ? `<div class="lzex"><h4 class="lzth-u">Extras zum Einblenden</h4><ul>${t.ex.map(([x, w]) => lzExtraZeile(x, w)).join('')}</ul></div>` : ''}</div></section>`;
}
function lumoStart() {
  const k = klasseById(window.LUMO_KURS);
  if (!k) return `<div class="empty">Legen Sie zuerst in Lumo einen ${LZFACH}-Kurs an. <a href="./#neu=${esc(LZFACH)}">Kurs anlegen →</a></div>`;
  const neu = pfVorlagenNeu(), neuPk = pkVorlagenNeu(), T = lzThemen();
  const fass = (L, was, act) => L.length ? `<div class="lzneu"><span style="flex:1"><b>Neue Fassung</b> für ${L.length === 1 ? '' : lzWort(L.length, was) + ': '}${L.map(({ p }) => esc(p.titel)).join(', ')}</span><button class="sm" data-act="${act}">Ansehen</button></div>` : '';
  /* Tests/Schularbeiten stehen bewusst nicht in der Übersicht, nur im eigenen Reiter. */
  return `<div class="lzqa" role="group" aria-label="Schnellaktionen">
   <button data-act="qa" data-v="pfade">+ Eigener Lernpfad</button>
   <button data-act="qa" data-v="pakete">+ Eigenes Aufgabenpaket</button>
   <a class="btn" href="./#kurs=${esc(k.id)}&hinzu" title="Studierende hinzufügen">+ Studierende</a>
  </div>${fass(neu, 'pf', 'oPfUpd')}${fass(neuPk, 'pk', 'oPkV')}
  <h2 class="sr-only">Inhalte des Kurses</h2>
  ${T.length ? `<p class="small mut lzhin">Studierende sehen nur, was eingeblendet ist.</p>${T.map(lzThemaHTML).join('')}` : '<div class="empty">In diesem Kurs ist noch nichts. Erstelle oben einen eigenen Lernpfad oder ein eigenes Aufgabenpaket.</div>'}
  ${verfBereich()}`;
}

/* Neuer Kurs: Lernpfade von Lumo eingeblendet, Aufgabenpakete ausgeblendet, Extras gar nicht. Läuft je Kurs genau einmal. */
async function lumoFuellen() {
  const k = klasseById(window.LUMO_KURS);
  if (!S.canTeach || !k || !k.voll || k.kopieVon || kSek(k) !== 2) return;
  try { if (await dget('startinhalt/' + k.id)) return; } catch (e) { return; }
  if ([...st.pfade, ...st.pakete, ...(st.pfZ || []), ...(st.pkZ || [])].some(x => x.klasse === k.id)) return;
  /* Themengebiete, die beim Anlegen abgewählt wurden, bleiben leer */
  const alle = THEMEN[k.modul] || [], meine = klThemen(k), passt = was => v => { const t = lzThema(v, was); return +v.m === +k.modul && !lzExtra(v) && (!alle.includes(t) || meine.includes(t)); };
  const now = Date.now();
  try {
    await dset('startinhalt/' + k.id, { ts: now });
    const pfs = PF_VORLAGEN.filter(passt('pf'));
    for (let i = 0; i < pfs.length; i++) {
      const t = pfs[i], o = JSON.parse(JSON.stringify(t)); ['m', 'v', 'neu'].forEach(f => delete o[f]);
      Object.assign(o, { id: 'pf' + uid(), vorlage: t.id, vorlageV: t.v || 1, klasse: k.id, nr: i + 1, erstellt: now + i });
      await dset('pfade/' + o.id, o); st.pfade.push(o);
    }
    const pks = PK_VORLAGEN.filter(passt('pk'));
    for (let i = 0; i < pks.length; i++) { const o = { ...pkAusVorlage(pks[i], k.id, now + i), versteckt: true }; await dset('pakete/' + o.id, o); st.pakete.push(o); }
  } catch (e) { setTimeout(() => toast('Nicht alle Inhalte konnten gespeichert werden. Der Rest steht unter „Noch nicht im Kurs“.'), 400); }
  lzOrdne();
}

const lzFokus = (act, v) => document.querySelector(`[data-act="${act}"][data-v="${CSS.escape(v)}"]`)?.focus({ preventScroll: true });
Object.assign(H, {
  lzSw: async v => {
    const i = v.indexOf('|'), kind = v.slice(0, i), y = window.scrollY;
    await (kind === 'Pf' ? H.ausPf : H.ausP)(v.slice(i + 1));
    window.scrollTo(0, y); lzFokus('lzSw', v);
  },
  lzExEin: async v => {
    const [was, vor, id] = v.split('|'), pf = was === 'pf', y = window.scrollY, L = () => pf ? st.pfade : st.pakete, tab = st.ltab;
    if (!L().some(x => x.id === id)) await (pf ? H.pfVorlage : H.pkVorlage)(id);
    const o = L().find(x => x.id === id || x.vorlage === id);
    if (o?.versteckt) await (pf ? H.ausPf : H.ausP)(o.id);
    st.ltab = tab; render(); window.scrollTo(0, y);
    if (o) { toast(`„${o.titel}“ ist jetzt für Studierende eingeblendet.`); lzFokus('lzSw', (pf ? 'Pf|' : 'P|') + o.id); }
  }
});
/* „Alle übernehmen“: neue Aufgabenpakete und Extra-Lernpfade sind zuerst ausgeblendet */
for (const pf of [true, false]) {
  const name = pf ? 'pfVorlageAlle' : 'pkVorlageAlle', alle = H[name];
  H[name] = async () => {
    const L = () => pf ? st.pfade : st.pakete, da = new Set([...L(), ...((pf ? st.pfZ : st.pkZ) || [])].map(p => p.id));
    await alle();
    const neu = L().filter(p => !da.has(p.id) && (!pf || lzExtra(p)));
    try { for (const p of neu) { await dset((pf ? 'pfade/' : 'pakete/') + p.id, { ...p, versteckt: true }); p.versteckt = true; } } catch (e) { toast('Speichern fehlgeschlagen: ' + (e?.message || e)); return; }
    if (neu.length) render();
    if (!pf && neu.length) toast(`${lzWort(neu.length, 'pk')} hinzugefügt und noch ausgeblendet. Blende sie ein, wenn sie dran sind.`);
  };
}

/* ---------- Ansicht der Studierenden: gleich gegliedert ---------- */
function lzStud(ps) {
  const pfs = st.pfade.filter(p => p.klasse === st.stud.klasse && sichtbar(p)), k = klasseById(st.stud.klasse);
  if (!pfs.length && !ps.length) return '<div class="empty">In diesem Kurs ist noch nichts freigegeben.</div>';
  const balken = (d, n) => `<div class="bar"><i style="width:${100 * d / (n || 1)}%"></i></div>`;
  const pfK = pf => {
    const r = st.sdoc.pfade?.[pf.id], n = pf.schritte.length, d = pf.schritte.filter((_, i) => r?.done?.[i]).length;
    return `<div class="card lzk lzt"><h4>${pfNrB(pf)}${esc(pf.titel)}</h4>${pf.beschr ? `<p class="small lzt-b">${esc(pf.beschr)}</p>` : ''}<div class="lzt-f">${balken(d, n)}<p class="small mut">${d} von ${n} Schritten</p><div class="lzk-b"><button class="pri" data-act="openPf" data-v="${esc(pf.id)}" aria-label="${esc((r ? 'Weiter mit „' : 'Starten: „') + pf.titel + '“')}">${r ? 'Weiter' : 'Starten'}</button>${skBtn(pf)}</div></div></div>`;
  };
  const pkK = p => {
    const r = st.sdoc.pakete[p.id], n = p.aufgaben.length, ok = r ? p.aufgaben.filter(id => r.tasks?.[id]?.ok).length : 0;
    return `<div class="card lzk lzt lzt-pk"><h4>${esc(p.titel)}</h4><p class="small mut lzk-i">${p.frist ? 'Abgabe bis ' + dateDe(p.frist) : 'ohne Frist'}${r?.abgegeben ? ' · <b>abgegeben</b>' : ''}</p><div class="lzt-f">${balken(ok, n)}<p class="small mut">${ok} von ${n} gelöst</p><div class="lzk-b"><button class="pri" data-act="openP" data-v="${esc(p.id)}" aria-label="${esc((r ? 'Weiter mit „' : 'Starten: „') + p.titel + '“')}">${r ? 'Weiter' : 'Starten'}</button>${skBtnP(p)}</div></div></div>`;
  };
  const m = new Map(), g = th => m.get(th) || (m.set(th, { pf: [], pk: [] }), m.get(th));
  pfs.forEach(x => g(lzGr(x, 'pf', k)).pf.push(x)); ps.forEach(x => g(lzGr(x, 'pk', k)).pk.push(x));
  const ord = lzGrOrd(k), rg = t => { const i = ord.indexOf(t); return t === '' ? 1e9 : i < 0 ? 1e6 : i; };
  /* Offene Abgaben mit Frist zuerst, damit sie zwischen den Themengebieten nicht untergehen */
  const offen = k?.archiviert ? [] : ps.filter(p => p.frist && !st.sdoc.pakete[p.id]?.abgegeben);
  return `${offen.length ? `<div class="lzneu lzfr"><b>Abzugeben</b>${offen.map(p => `<button class="sm" data-act="openP" data-v="${esc(p.id)}">${esc(p.titel)} (${p.frist < today() ? 'Frist war ' : 'bis '}${dateDe(p.frist)})</button>`).join('')}</div>` : ''}${[...m.entries()].sort((a, b) => rg(a[0]) - rg(b[0])).map(([th, t]) => `<section class="lzth"><h3>${esc(th || 'Weitere Inhalte')}</h3><div class="lzth-i">${lzPaar(t.pf.map(pfK), t.pk.map(pkK))}</div></section>`).join('')}`;
}
