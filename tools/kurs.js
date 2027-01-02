/* ---------- Kursansicht nach Themengebieten (Johannes 29.12.2026) ----------
   Jedes Themengebiet ist ein Abschnitt, darin stehen Lernpfade und Aufgabenpakete als Kacheln.
   Neuer Kurs (Kursfeld voll, siehe app.js): alle Lernpfade von Lumo eingeblendet, alle Aufgabenpakete ausgeblendet.
   Extra-Lernpfade kommen nicht von selbst dazu, sie stehen als kleine Voransicht im Themengebiet. */
/* ---------- Zu welchem Themengebiet gehört etwas? (Johannes 02.01.2027) ----------
   Fertiges von Lumo bleibt bei seinem Themengebiet. Eigenes ordnet Lumo nach den enthaltenen Aufgaben ein:
   ein Gebiet → dorthin, mehrere → „Gemischte Themen“. Was die Lehrkraft selbst verschiebt, hat Vorrang.
   Gespeichert je Kurs unter anordnung/<Kurs-ID>: th {Inhalt: Themengebiet}, reihe {'pf|Themengebiet': [Inhalte]}. */
const LZ_MIX = 'Gemischte Themen';
const lzKurs = x => klasseById(x?.klasse || defKl());
const lzFertig = (x, was) => !!x.vorlage || (was === 'pf' ? PF_VORLAGEN : PK_VORLAGEN).some(v => v.id === x.id);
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
  return lzGrVon(th, k);
}
/* Überschrift zu einem feinen Thema */
function lzGrVon(th, k) {
  if (!lzGrAn(k)) return th;
  const m = lzGrTh[k.modul] || (lzGrTh[k.modul] = (() => { const o = {}; PF_VORLAGEN.forEach(v => { if (+v.m !== +k.modul || !v.gruppe) return; const t = lzThema(v, 'pf'); if (t && !o[t]) o[t] = v.gruppe; }); return o; })());
  return m[th] || th;
}
function lzGrOrd(k) {
  const T = k ? klThemen(k) : [];
  if (!lzGrAn(k)) return T;
  const G = LZ_GRUPPEN[k.modul];
  return [...G, ...T.filter(t => !G.includes(t))];
}
/* Wohin man verschieben kann: ohne die feinen Themen, die in einer gemeinsamen Überschrift aufgehen */
function lzZiele(k) { return lzGrOrd(k).filter(t => lzGrAn(k) && LZ_GRUPPEN[k.modul].includes(t) || lzGrVon(t, k) === t); }
/* Themengebiete der enthaltenen Aufgaben, in der Reihenfolge des Kurses */
function lzInhalte(x, was) {
  const k = lzKurs(x), ord = k ? klThemen(k) : [], ber = kursBer(k), m = new Set();
  const ids = was === 'pf' ? (x.schritte || []).flatMap(s => s.typ === 'aufgaben' ? s.aufgaben || [] : []) : x.aufgaben || [];
  ids.forEach(id => { const t = taskById(id); if (!t?.th) return; m.add(ber && berOf(t, ber) || (ord.includes(t.th) ? t.th : thNeu([t.th]).find(h => ord.includes(h)) || t.th)); });
  const r = t => { const i = ord.indexOf(t); return i < 0 ? 1e6 : i; };
  return [...m].sort((a, b) => r(a) - r(b));
}
function lzAuto(x, was) {
  if (x.thema || lzFertig(x, was)) return lzGr(x, was, lzKurs(x));
  const T = [...new Set(lzInhalte(x, was).map(t => lzGrVon(t, lzKurs(x))))]; return T.length > 1 ? LZ_MIX : T[0] || '';
}
/* Gespeicherter Name → heutiges Themengebiet des Kurses, sonst null (Gebiet abgewählt oder umbenannt) */
function lzGilt(th, k) {
  if (th === LZ_MIX) return th;
  const Z = lzZiele(k); return Z.includes(th) ? th : thNeu([th]).map(t => lzGrVon(t, k)).find(t => Z.includes(t)) ?? null;
}
/* Wo der Inhalt in der Kursansicht steht (lzThema bleibt das feine Thema) */
const lzPlatz = (x, was) => {
  const t = st.anord?.[x.klasse]?.th?.[x.id], g = t ? lzGilt(t, lzKurs(x)) : null;
  return g ?? lzAuto(x, was);
};
const lzRang = k => { const ord = lzGrOrd(k); return t => { const i = ord.indexOf(t); return t === '' ? 1e9 : t === LZ_MIX ? 1e8 : i < 0 ? 1e6 : i; }; };
/* Reihenfolge in einem Themengebiet: wie angeordnet, Neues dahinter */
function lzReihe(L, was, th) {
  const k = L[0]?.klasse, R = st.anord?.[k]?.reihe; if (!R) return L;
  const ids = Object.keys(R).filter(s => { const i = s.indexOf('|'), t = s.slice(i + 1); return s.slice(0, i) === was && (t === th || lzGilt(t, klasseById(k)) === th); }).flatMap(s => R[s]);
  if (!ids.length) return L;
  const p = x => { const i = ids.indexOf(x.id); return i < 0 ? 1e6 : i; }; return L.slice().sort((a, b) => p(a) - p(b));
}
lzGruppen = (L, was) => {
  const m = new Map(), r = lzRang(klasseById(defKl()));
  L.forEach(x => { const t = lzPlatz(x, was); m.has(t) || m.set(t, []); m.get(t).push(x); });
  return [...m.entries()].sort((a, b) => r(a[0]) - r(b[0])).map(([t, X]) => [t, lzReihe(X, was, t)]);
};
/* Zeile auf der Kachel: was in einem gemischten Paket steckt */
function lzThemenZeile(x, was) {
  if (lzFertig(x, was)) return ''; const T = lzInhalte(x, was);
  return T.length > 1 ? `<p class="small lzt-th">Themen: ${esc(T.slice(0, 4).join(', '))}${T.length > 4 ? ' und ' + (T.length - 4) + ' weitere' : ''}</p>` : '';
}

function lzExtra(x) { return /^(Übung: )?Extra\b/.test(x.titel || '') || ahsExtra(x); }
function lzMin(x) { const m = /[Ee]twa (\d+) Minuten/.exec(x.beschr || ''); return m ? 'etwa ' + m[1] + ' min' : ''; }
function lzWort(n, was) { return n + ' ' + (was === 'pf' ? (n === 1 ? 'Lernpfad' : 'Lernpfade') : (n === 1 ? 'Aufgabenpaket' : 'Aufgabenpakete')); }

/* Schalter „für Studierende sichtbar“, auf jeder Kachel an derselben Stelle */
function lzSchalter(x, kind) {
  const an = !x.versteckt;
  return `<button class="lzsw" role="switch" aria-checked="${an}" data-act="lzSw" data-v="${esc(kind + '|' + x.id)}" aria-label="${esc('„' + x.titel + '“ für Studierende eingeblendet')}" title="${an ? 'Studierende sehen das. Klick blendet es aus.' : 'Studierende sehen das nicht. Klick blendet es ein.'}"><i aria-hidden="true"></i><span aria-hidden="true">${an ? 'Eingeblendet' : 'Ausgeblendet'}</span></button>`;
}
function lzKachelPf(pf) {
  const subs = fasSubs(pf), fe = subs.filter(x => pfDone(x.pf, x.a.pfade[x.pf.id])).length, fo = st.fortPf === pf.id;
  const info = [pf.schritte.length + (pf.schritte.length === 1 ? ' Schritt' : ' Schritte'), lzMin(pf), subs.length ? subs.length + ' begonnen, ' + fe + ' fertig' : '', ahsNurR(pf) ? 'Realgymnasium' : ''].filter(Boolean).join(' · ');
  return `<div class="card lzk lzt${pf.versteckt ? ' aus' : ''}${fo ? ' voll' : ''}"><div class="lzt-k"><h4>${pfNrB(pf)}${esc(pf.titel)}</h4>${lzMenu(pf.titel, `<button data-act="oPf" data-v="${esc(pf.id)}">Bearbeiten</button>${fasLehr(pf) ? `<button data-act="fasAuf" data-v="${esc(fasB(pf))}">So unterrichtest du das</button>` : ''}${skBtn(pf)}${subs.length ? `<button data-act="fortPf" data-v="${esc(pf.id)}">${fo ? 'Fortschritt schließen' : 'Fortschritt ansehen'}</button>` : ''}${zurBtn(pf, 'Pf')}${lzZielBtn(pf, 'pf')}${delBtn(pf.id, 'Pf')}`)}</div>
   <p class="small mut lzk-i">${info}</p>${lzThemenZeile(pf, 'pf')}
   <div class="lzk-b"><button data-act="praesPf" data-v="${esc(pf.id)}" aria-label="${esc('Lernpfad „' + pf.titel + '“ am Beamer präsentieren')}">▶ Präsentieren</button><button data-act="testPf" data-v="${esc(pf.id)}" aria-label="${esc('Lernpfad „' + pf.titel + '“ testen')}">Testen</button></div>${fasKachel(pf)}${lzSchalter(pf, 'Pf')}
   ${fo ? `<div class="scroll" style="margin-top:6px"><table class="ev"><thead><tr><th>Name</th>${pf.schritte.map((s, i) => `<th title="${esc(s.titel)}">${i + 1}</th>`).join('')}</tr></thead><tbody>${subs.map(({ a, pf: x }) => `<tr><td>${esc((a.name || 'ohne Namen') + fasW(x))}</td>${pf.schritte.map((_, i) => a.pfade[x.id].done?.[i] ? '<td class="c ok1">✓</td>' : '<td class="c open">–</td>').join('')}</tr>`).join('')}</tbody></table></div>` : ''}</div>`;
}
function lzKachelPk(p) {
  const s = fasStats(p), late = p.frist && p.frist < today();
  const info = [p.aufgaben.length + (p.aufgaben.length === 1 ? ' Aufgabe' : ' Aufgaben'), p.frist ? (late ? 'Frist vorbei: ' : 'Frist: ') + dateDe(p.frist) : 'ohne Frist', s.started ? s.started + ' begonnen, ' + s.done + ' abgegeben' : ''].filter(Boolean).join(' · ');
  const del = st.delAsk === p.id ? `<button class="dng" data-act="delP" data-v="${esc(p.id)}">Wirklich löschen</button><button class="link" data-act="delNo">Abbrechen</button>` : `<button class="link dng" data-act="delAskP" data-v="${esc(p.id)}">Löschen</button>`;
  return `<div class="card lzk lzt lzt-pk${p.versteckt ? ' aus' : ''}"><div class="lzt-k"><h4>${esc(p.titel)}</h4>${lzMenu(p.titel, `<button data-act="oP" data-v="${esc(p.id)}">Bearbeiten und Frist setzen</button><button data-act="ausw" data-v="${esc(p.id)}">Ergebnisse</button>${skBtnP(p)}${zurBtn(p, 'P')}${lzZielBtn(p, 'pk')}${del}`)}</div>
   <p class="small mut lzk-i">${info}</p>${lzThemenZeile(p, 'pk')}
   <div class="lzk-b"><button data-act="praesPk" data-v="${esc(p.id)}" aria-label="${esc('Aufgabenpaket „' + p.titel + '“ am Beamer präsentieren')}">▶ Präsentieren</button><button data-act="testP" data-v="${esc(p.id)}" aria-label="${esc('Aufgabenpaket „' + p.titel + '“ testen')}">Testen</button></div>${lzSchalter(p, 'P')}</div>`;
}
/* Dieselben Kacheln auch in den Reitern Lernpfade und Aufgabenpakete */
pfKachel = lzKachelPf; pkKachel = lzKachelPk;

/* Kleine Voransicht für Extras: noch nicht im Kurs oder ausgeblendet */
function lzExtraZeile(x, was) {
  const pf = was === 'pf', n = (pf ? x.schritte : x.aufgaben).length, v = pf ? null : PK_VORLAGEN.find(y => y.id === (x.vorlage || x.id));
  const info = [n + (pf ? (n === 1 ? ' Schritt' : ' Schritte') : (n === 1 ? ' Aufgabe' : ' Aufgaben')), pf ? lzMin(x) : 'Aufgabenpaket', ahsNurR(x) ? 'Realgymnasium' : ''].filter(Boolean).join(' · ');
  const text = (x.beschr || v?.beschr || '').replace(/\s*[Ee]twa \d+ Minuten\.?/, '');
  return `<li><div><b>${esc(x.titel)}</b><br><span class="small mut">${info}</span>${text ? `<p class="small" title="${esc(text)}">${esc(text)}</p>` : ''}</div><button class="sm" data-act="lzExEin" data-v="${esc(was + '|' + (x.vorlage || '') + '|' + x.id)}" aria-label="${esc('„' + x.titel + '“ einblenden')}">Einblenden</button></li>`;
}
function lzThemen() {
  const m = new Map(), g = th => m.get(th) || (m.set(th, { th, pf: [], pk: [], ex: [] }), m.get(th));
  const leg = (L, was, feld) => lzGruppen(L, was).forEach(([th, X]) => X.forEach(x => feld === 'ex' ? g(th).ex.push([x, was]) : g(th)[feld].push(x)));
  const klein = x => lzExtra(x) && x.versteckt;
  leg(fasN(st.pfade).filter(x => !klein(x)), 'pf', 'pf'); leg(fasN(st.pakete).filter(x => !klein(x)), 'pk', 'pk');
  leg([...fasN(st.pfade).filter(klein), ...pfVorlagen().filter(lzExtra)], 'pf', 'ex'); leg([...fasN(st.pakete).filter(klein), ...pkVorlagen().filter(lzExtra)], 'pk', 'ex');
  const r = lzRang(klasseById(defKl()));
  return [...m.values()].sort((a, b) => r(a.th) - r(b.th));
}
/* Überschriften im Themengebiet (Johannes 02.01.2027). Das einzelne Stück heißt weiter Lernpfad bzw. Aufgabenpaket. */
const LZ_VERST = 'Verstehen', LZ_UEB = 'Üben';
/* Lernpfade, darunter Aufgabenpakete. Bei höchstens zwei Kacheln je Art stehen beide am PC nebeneinander, damit die Seite kurz bleibt. */
function lzPaar(A, B) {
  const t = (L, w) => L.length ? `<div><h4 class="lzth-u">${w}</h4><div class="grid lzkg">${L.join('')}</div></div>` : '';
  return A.length + B.length ? `<div class="lzpaar${A.length && B.length && A.length < 3 && B.length < 3 ? ' neben' : ''}">${t(A, LZ_VERST)}${t(B, LZ_UEB)}</div>` : '';
}
function lzThemaHTML(t, i) {
  const zu = lzZu().has(lzZuK('k', t.th)), id = 'lzth-' + i;
  const an = L => L.filter(x => !x.versteckt).length;
  const zahl = [t.pf.length ? lzWort(t.pf.length, 'pf') : '', t.pk.length ? `${an(t.pk)} von ${t.pk.length} ${t.pk.length === 1 ? 'Aufgabenpaket' : 'Aufgabenpaketen'} eingeblendet` : ''].filter(Boolean).join(' · ');
  return `<section class="lzth"><h3><button class="thtog" data-act="thZu" data-v="${esc('k|' + t.th)}" aria-expanded="${!zu}" aria-controls="${id}"><span>${esc(t.th || 'Ohne Themengebiet')}</span> <span class="thn">${zahl}</span></button></h3><div id="${id}" class="lzth-i"${zu ? ' hidden' : ''}>
   ${lzPaar(t.pf.map(lzKachelPf), t.pk.map(lzKachelPk))}
   ${t.ex.length ? `<div class="lzex"><h4 class="lzth-u">Extras zum Einblenden</h4><ul>${t.ex.map(([x, w]) => lzExtraZeile(x, w)).join('')}</ul></div>` : ''}</div></section>`;
}
/* Leerer Kurs: Fertiges mit einem Klick holen */
function lzLeer() {
  const a = pfVorlagen().filter(x => !lzExtra(x)).length, b = pkVorlagen().filter(x => !lzExtra(x)).length;
  return a + b ? `<div class="empty lzstart"><p>In diesem Kurs ist noch nichts. Lumo hat dafür ${[a ? lzWort(a, 'pf') : '', b ? lzWort(b, 'pk') : ''].filter(Boolean).join(' und ')} vorbereitet.</p><button class="pri" data-act="lzAlles">Alles in den Kurs holen</button><p class="small mut" style="margin:10px 0 0">Lernpfade sind gleich sichtbar, Aufgabenpakete blendest du ein, wenn sie dran sind. Einzeln auswählen kannst du unten.</p></div>`
    : '<div class="empty">In diesem Kurs ist noch nichts. Erstelle oben einen eigenen Lernpfad oder ein eigenes Aufgabenpaket.</div>';
}
function lumoStart() {
  const k = klasseById(window.LUMO_KURS);
  if (!k) return `<div class="empty">Legen Sie zuerst in Lumo einen ${LZFACH}-Kurs an. <a href="./#neu=${esc(LZFACH)}">Kurs anlegen →</a></div>`;
  if (st.anoMod && (st.pfade.length || st.pakete.length)) return anoHTML();
  const neu = pfVorlagenNeu(), neuPk = pkVorlagenNeu(), T = lzThemen();
  const fass = (L, was, act) => L.length ? `<div class="lzneu"><span style="flex:1"><b>Neue Fassung</b> für ${L.length === 1 ? '' : lzWort(L.length, was) + ': '}${L.map(({ p }) => esc(p.titel + fasW(p))).join(', ')}</span><button class="sm" data-act="${act}">Ansehen</button></div>` : '';
  /* Tests/Schularbeiten stehen bewusst nicht in der Übersicht, nur im eigenen Reiter. */
  return `<div class="lzqa" role="group" aria-label="Schnellaktionen">
   <button data-act="qa" data-v="pfade">+ Eigener Lernpfad</button>
   <button data-act="qa" data-v="pakete">+ Eigenes Aufgabenpaket</button>
   <a class="btn" href="./#kurs=${esc(k.id)}&hinzu" title="Studierende hinzufügen">+ Studierende</a>
  </div>${fass(neu, 'pf', 'oPfUpd')}${fass(neuPk, 'pk', 'oPkV')}
  <h2 class="sr-only">Inhalte des Kurses</h2>
  ${T.length ? `${fasLeiste()}<div class="lzhin"><p class="small mut">Studierende sehen nur, was eingeblendet ist.</p>${st.pfade.length + st.pakete.length ? '<button class="sm" data-act="anoAn" title="Kacheln in ein anderes Themengebiet oder an eine andere Stelle ziehen">Kacheln anordnen</button>' : ''}</div>${T.map(lzThemaHTML).join('')}` : lzLeer()}
  ${verfBereich()}`;
}

/* Neuer Kurs: Lernpfade von Lumo eingeblendet, Aufgabenpakete ausgeblendet, Extras gar nicht. Läuft je Kurs genau einmal. */
async function lumoFuellen() {
  const k = klasseById(window.LUMO_KURS);
  if (!S.canTeach || !k || !k.voll || k.kopieVon || kSek(k) !== 2) return;
  try { if (await dget('startinhalt/' + k.id)) return; } catch (e) { return; }
  if ([...st.pfade, ...st.pakete, ...(st.pfZ || []), ...(st.pkZ || [])].some(x => x.klasse === k.id)) return;
  /* Themengebiete, die beim Anlegen abgewählt wurden, bleiben leer */
  const alle = THEMEN[k.modul] || [], meine = klThemen(k), passt = was => v => { const t = lzThema(v, was); return (ahsPlan(k) ? ahsPos(v, k) >= 0 : +v.m === +k.modul) && !lzExtra(v) && (!alle.includes(t) || meine.includes(t)); };
  const now = Date.now();
  try {
    await dset('startinhalt/' + k.id, { ts: now });
    const pfs = ahsOrd(PF_VORLAGEN.filter(passt('pf')), k);
    for (let i = 0; i < pfs.length; i++) {
      const t = pfs[i], o = JSON.parse(JSON.stringify(t)); ['m', 'v', 'neu'].forEach(f => delete o[f]);
      Object.assign(o, { id: 'pf' + uid(), vorlage: t.id, vorlageV: t.v || 1, klasse: k.id, nr: i + 1, erstellt: now + i });
      await dset('pfade/' + o.id, o); st.pfade.push(o);
    }
    const pks = ahsOrd(PK_VORLAGEN.filter(passt('pk')), k);
    for (let i = 0; i < pks.length; i++) { const o = { ...pkAusVorlage(pks[i], k.id, now + i), versteckt: true }; await dset('pakete/' + o.id, o); st.pakete.push(o); }
  } catch (e) { setTimeout(() => toast('Nicht alle Inhalte konnten gespeichert werden. Der Rest steht unter „Noch nicht im Kurs“.'), 400); }
  lzOrdne();
}

/* Zu jedem fertigen Lernpfad im Kurs gehört sein Übungspaket (Johannes 02.01.2027): Fehlt es, kommt es ausgeblendet dazu.
   Jedes Paket nur einmal je Kurs (paketedazu/<Kurs-ID>), damit Gelöschtes nicht wiederkommt. Vorhandenes und Zurückgelegtes bleibt, wie es ist. */
const pkZuPf = v => PK_VORLAGEN.find(p => +p.m === +v.m && p.titel === 'Übung: ' + v.titel);
async function lumoPakete() {
  const k = klasseById(window.LUMO_KURS);
  if (!S.canTeach || !k || k.archiviert || kSek(k) !== 2) return 0;
  const da = L => (L || []).filter(x => x.klasse === k.id && x.vorlage).map(x => x.vorlage);
  const pfs = new Set(da(st.pfade)), pks = new Set([...da(st.pakete), ...da(st.pkZ)]);
  const passend = ahsOrd(PF_VORLAGEN, k).filter(v => (ahsPlan(k) ? ahsPos(v, k) >= 0 : +v.m === +k.modul) && pfs.has(v.id) && !lzExtra(v)).map(pkZuPf).filter(Boolean);
  let war, n = 0;
  try {
    war = await dget('paketedazu/' + k.id) || k.kopieVon && await dget('paketedazu/' + k.kopieVon);
    /* Kurse seit 29.12. hatten von Beginn an alle Pakete: Was dort fehlt, hat die Lehrkraft gelöscht */
    if (!war && await dget('startinhalt/' + k.id)) war = { ids: passend.map(p => p.id) };
  } catch (e) { return 0; }
  const ids = new Set(war?.ids || []), vor = ids.size, now = Date.now(); [...pks].forEach(id => ids.add(id));
  try {
    for (const t of passend) {
      if (ids.has(t.id)) continue;
      const o = { ...pkAusVorlage(t, k.id, now + n), versteckt: true }; await dset('pakete/' + o.id, o); st.pakete.push(o); ids.add(t.id); n++;
    }
  } catch (e) { /* der Rest kommt beim nächsten Öffnen */ }
  if (n || ids.size !== vor || !war) try { await dset('paketedazu/' + k.id, { ids: [...ids], ts: now }); } catch (e) { /* beim nächsten Öffnen noch einmal */ }
  if (n) { lzOrdne(); setTimeout(() => toast(`${lzWort(n, 'pk')} zu den Lernpfaden ${n === 1 ? 'ist' : 'sind'} dazugekommen, noch ausgeblendet. Blende ein, was dran ist.`), 400); }
  return n;
}
/* Auch wenn ein Lernpfad später dazukommt */
for (const name of ['pfVorlage', 'pfVorlageAlle']) { const alt = H[name]; H[name] = async v => { await alt(v); if (await lumoPakete()) render(); }; }

const lzFokus = (act, v) => document.querySelector(`[data-act="${act}"][data-v="${CSS.escape(v)}"]`)?.focus({ preventScroll: true });
Object.assign(H, {
  lzAlles: async () => { const a = pfVorlagen().length, b = pkVorlagen().length; if (a) await H.pfVorlageAlle(); if (b) await H.pkVorlageAlle(); st.ltab = 'start'; render(); window.scrollTo({ top: 0 }); },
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
    const neu = fasN(L()).filter(p => !da.has(p.id) && (!pf || lzExtra(p)));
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
    return `<div class="card lzk lzt"><h4>${pfNrB(pf)}${esc(pf.titel)}</h4>${lzThemenZeile(pf, 'pf')}${pf.beschr ? `<p class="small lzt-b">${esc(pf.beschr)}</p>` : ''}<div class="lzt-f">${balken(d, n)}<p class="small mut">${d} von ${n} Schritten</p><div class="lzk-b"><button class="pri" data-act="openPf" data-v="${esc(pf.id)}" aria-label="${esc((r ? 'Weiter mit „' : 'Starten: „') + pf.titel + '“')}">${r ? 'Weiter' : 'Starten'}</button>${skBtn(pf)}</div></div></div>`;
  };
  const pkK = p => {
    const r = st.sdoc.pakete[p.id], n = p.aufgaben.length, ok = r ? p.aufgaben.filter(id => r.tasks?.[id]?.ok).length : 0;
    return `<div class="card lzk lzt lzt-pk"><h4>${esc(p.titel)}</h4><p class="small mut lzk-i">${p.frist ? 'Abgabe bis ' + dateDe(p.frist) : 'ohne Frist'}${r?.abgegeben ? ' · <b>abgegeben</b>' : ''}</p>${lzThemenZeile(p, 'pk')}<div class="lzt-f">${balken(ok, n)}<p class="small mut">${ok} von ${n} gelöst</p><div class="lzk-b"><button class="pri" data-act="openP" data-v="${esc(p.id)}" aria-label="${esc((r ? 'Weiter mit „' : 'Starten: „') + p.titel + '“')}">${r ? 'Weiter' : 'Starten'}</button>${skBtnP(p)}</div></div></div>`;
  };
  const m = new Map(), g = th => m.get(th) || (m.set(th, { pf: [], pk: [] }), m.get(th));
  pfs.forEach(x => g(lzPlatz(x, 'pf')).pf.push(x)); ps.forEach(x => g(lzPlatz(x, 'pk')).pk.push(x));
  m.forEach((t, th) => { t.pf = lzReihe(t.pf, 'pf', th); t.pk = lzReihe(t.pk, 'pk', th); });
  const rg = lzRang(k);
  /* Offene Abgaben mit Frist zuerst, damit sie zwischen den Themengebieten nicht untergehen */
  const offen = k?.archiviert ? [] : ps.filter(p => p.frist && !st.sdoc.pakete[p.id]?.abgegeben);
  return `${offen.length ? `<div class="lzneu lzfr"><b>Abzugeben</b>${offen.map(p => `<button class="sm" data-act="openP" data-v="${esc(p.id)}">${esc(p.titel)} (${p.frist < today() ? 'Frist war ' : 'bis '}${dateDe(p.frist)})</button>`).join('')}</div>` : ''}${[...m.entries()].sort((a, b) => rg(a[0]) - rg(b[0])).map(([th, t]) => `<section class="lzth"><h3>${esc(th || 'Weitere Inhalte')}</h3><div class="lzth-i">${lzPaar(t.pf.map(pfK), t.pk.map(pkK))}</div></section>`).join('')}`;
}

/* ---------- Kacheln anordnen (Johannes 02.01.2027) ----------
   Ziehen geht nur nach „Kacheln anordnen“, damit beim Scrollen nichts verrutscht. Jede Änderung ist gleich gespeichert und
   umkehrbar. Ohne Ziehen: Pfeile auf der Kachel und „Verschieben nach …“ (auch im Menü ⋯). Nummern bleiben gleich. */
const anoL = was => was === 'pf' ? st.pfade : st.pakete;
const anoVon = v => { const i = v.indexOf('|'), was = v.slice(0, i), id = v.slice(i + 1); return { was, id, x: anoL(was).find(y => y.id === id) }; };
const lzZielBtn = (x, was) => `<button data-act="anoZiel" data-v="${esc(was + '|' + x.id)}">Verschieben nach …</button>`;
const anoDarf = (x, was, th) => th === LZ_MIX || lzZiele(lzKurs(x)).includes(th) || th === lzAuto(x, was);
const anoName = th => th || 'Ohne Themengebiet';
async function anoLaden() {
  st.anord = {};
  try { (await dlist('anordnung')).forEach(a => { if (a?.klasse) st.anord[a.klasse] = a; }); } catch (e) { /* ohne Anordnung gilt die Standardordnung */ }
}
{ const alt = infLaden; infLaden = async () => { await alt(); await anoLaden(); }; }
/* Neuer Kurs mit „Inhalte übernehmen aus …“: Anordnung mitnehmen (ids: alte → neue Kennung) */
async function anoKopie(von, nach, ids) {
  try {
    const a = await dget('anordnung/' + von); if (!a) return;
    const th = {}, reihe = {};
    Object.entries(a.th || {}).forEach(([id, t]) => { if (ids[id]) th[ids[id]] = t; });
    Object.entries(a.reihe || {}).forEach(([s, L]) => { reihe[s] = L.map(id => ids[id]).filter(Boolean); });
    await dset('anordnung/' + nach, { klasse: nach, th, reihe, ts: Date.now() });
  } catch (e) { /* dann gilt im neuen Kurs die Standardordnung */ }
}
const anoStand = k => { const a = st.anord?.[k]; return { klasse: k, th: { ...a?.th }, reihe: JSON.parse(JSON.stringify(a?.reihe || {})) }; };
const anoLeer = a => !Object.keys(a?.th || {}).length && !Object.keys(a?.reihe || {}).length;
/* merk: alten Stand für „Rückgängig“ aufheben */
async function anoSetzen(a, merk = true) {
  const k = a.klasse, vor = anoStand(k);
  try { await dset('anordnung/' + k, { ...a, ts: Date.now() }); } catch (e) { toast('Speichern fehlgeschlagen: ' + (e?.message || e)); return false; }
  (st.anord = st.anord || {})[k] = a;
  if (merk) (st.anoZ = st.anoZ || []).push(vor);
  return true;
}
/* Was in einem Themengebiet gerade zu sehen ist, in dieser Reihenfolge */
const anoSicht = (was, th) => lzThemen().find(t => t.th === th)?.[was] || [];
/* Inhalt in das Themengebiet th legen, vor die Kachel vorId (ohne vorId ans Ende) */
async function anoLegen(was, x, th, vorId) {
  const a = anoStand(x.klasse), k = klasseById(x.klasse), L = anoSicht(was, th).map(y => y.id).filter(id => id !== x.id);
  const i = vorId ? L.indexOf(vorId) : -1; L.splice(i < 0 ? L.length : i, 0, x.id);
  if (th === lzAuto(x, was)) delete a.th[x.id]; else a.th[x.id] = th;
  let rest = [];
  Object.keys(a.reihe).forEach(s => {
    const j = s.indexOf('|'), t = s.slice(j + 1); if (s.slice(0, j) !== was) return;
    if (t === th || lzGilt(t, k) === th) { rest = rest.concat(a.reihe[s]); delete a.reihe[s]; }
    else { a.reihe[s] = a.reihe[s].filter(id => id !== x.id); if (!a.reihe[s].length) delete a.reihe[s]; }
  });
  a.reihe[was + '|' + th] = [...L, ...rest.filter(id => !L.includes(id))];
  return anoSetzen(a);
}
function anoKachel(x, was, i, n) {
  const v = esc(was + '|' + x.id), t = x.titel, pf = was === 'pf';
  return `<div class="card lzk lzt lza${pf ? '' : ' lzt-pk'}${x.versteckt ? ' aus' : ''}" data-lza="${v}"><div class="lzt-k"><span class="lza-g" aria-hidden="true" title="Hier ziehen">⠿</span><h4>${pf ? pfNrB(x) : ''}${esc(t)}</h4></div>${x.versteckt ? '<p class="small mut lzk-i">Ausgeblendet</p>' : ''}${lzThemenZeile(x, was)}
   <div class="lzk-b"><button data-act="anoSchub" data-v="${v}" data-d="-1" ${i ? '' : 'disabled'} aria-label="${esc('„' + t + '“ eine Stelle nach vorne')}" title="Eine Stelle nach vorne">←</button><button data-act="anoSchub" data-v="${v}" data-d="1" ${i < n - 1 ? '' : 'disabled'} aria-label="${esc('„' + t + '“ eine Stelle nach hinten')}" title="Eine Stelle nach hinten">→</button><button data-act="anoZiel" data-v="${v}" aria-label="${esc('„' + t + '“ verschieben nach …')}">Verschieben nach …</button></div></div>`;
}
function anoHTML() {
  const k = klasseById(defKl()), T = lzThemen().filter(t => t.pf.length + t.pk.length), r = lzRang(k);
  [...lzZiele(k), LZ_MIX].forEach(th => { if (!T.some(t => t.th === th)) T.push({ th, pf: [], pk: [] }); });
  T.sort((a, b) => r(a.th) - r(b.th));
  const art = (L, was, w) => `<div class="lza-u"><h4 class="lzth-u">${w}</h4><div class="grid lzkg" data-was="${was}">${L.map((x, i) => anoKachel(x, was, i, L.length)).join('')}</div></div>`;
  return `<div class="lza-kopf" role="group" aria-label="Kacheln anordnen"><h2 tabindex="-1" id="anoH">Kacheln anordnen</h2><span class="sp"></span>
   <button data-act="anoZur" ${st.anoZ?.some(a => a.klasse === k.id) ? '' : 'disabled'}>Rückgängig</button><button data-act="anoStd" ${anoLeer(st.anord?.[k.id]) ? 'disabled' : ''}>Standardordnung</button><button class="pri" data-act="anoAus">Fertig</button></div>
  <p class="small mut lza-info">Zieh eine Kachel an eine andere Stelle oder in ein anderes Themengebiet. Am Tablet und am Handy ziehst du am Griff ⠿. Alles wird gleich gespeichert, und Studierende sehen dieselbe Anordnung. Die Nummern der Lernpfade bleiben gleich.</p>
  ${T.map(t => `<section class="lzth" data-th="${esc(t.th)}"><h3>${esc(anoName(t.th))}</h3><div class="lzth-i">${art(t.pf, 'pf', LZ_VERST)}${art(t.pk, 'pk', LZ_UEB)}${t.pf.length + t.pk.length ? '' : '<p class="small mut lza-leer">Noch leer. Zieh eine Kachel hierher.</p>'}</div></section>`).join('')}`;
}
/* Neu zeichnen, ohne dass die Seite springt */
function anoNeu(v, d) {
  const y = window.scrollY; render(); window.scrollTo(0, y); if (!v) return;
  const K = document.querySelector(`[data-lza="${CSS.escape(v)}"]`), b = K && ((d && K.querySelector(`[data-act=anoSchub][data-d="${d}"]:not(:disabled)`)) || K.querySelector('[data-act=anoSchub]:not(:disabled)') || K.querySelector('[data-act=anoZiel]'));
  if (b) { b.focus({ preventScroll: true }); K.scrollIntoView({ block: 'nearest' }); }
}
/* Nach „Verschieben nach …“ außerhalb von „Kacheln anordnen“: kurze Leiste mit „Rückgängig“ */
function anoLeiste(text) {
  document.getElementById('anoLst')?.remove(); if (!text) return;
  const d = document.createElement('div'); d.id = 'anoLst'; d.setAttribute('role', 'status');
  d.innerHTML = `<span>${esc(text)}</span><button data-act="anoZur">Rückgängig</button><button data-act="anoLstZu" aria-label="Hinweis schließen">✕</button>`;
  document.body.append(d); setTimeout(() => { if (!d.contains(document.activeElement)) d.remove(); }, 12000);
}
/* Wer weiterklickt (z. B. „Bearbeiten“), braucht die Leiste nicht mehr */
document.addEventListener('click', e => { const b = e.target.closest?.('[data-act]'); if (b && !b.closest('#anoLst')) anoLeiste(); }, true);
async function anoNach(was, x, th) {
  const v = was + '|' + x.id; if (!await anoLegen(was, x, th)) return;
  const text = `„${x.titel}“ steht jetzt bei „${anoName(th)}“.`;
  if (st.anoMod) { anoNeu(v); toast(text); return; }
  /* Zugeklapptes Ziel öffnen, sonst wirkt die Kachel verschwunden */
  const z = lzZu(); ['k', was].forEach(w => z.delete(lzZuK(w, th))); try { localStorage.setItem(LZ_ZU, JSON.stringify([...z])); } catch (e) { /* nur Ansicht */ }
  const y = window.scrollY; render(); window.scrollTo(0, y); anoLeiste(text);
  const s = document.querySelector(`[data-act=anoZiel][data-v="${CSS.escape(v)}"]`)?.closest('.lzk')?.querySelector('summary'); s?.focus({ preventScroll: true }); s?.closest('.lzk').scrollIntoView({ block: 'nearest' });
}
Object.assign(H, {
  anoAn: () => { st.anoMod = true; anoLeiste(); render(); window.scrollTo(0, 0); document.getElementById('anoH')?.focus({ preventScroll: true }); },
  anoAus: () => { st.anoMod = false; render(); window.scrollTo(0, 0); document.querySelector('[data-act=anoAn]')?.focus({ preventScroll: true }); },
  anoLstZu: () => anoLeiste(),
  anoZur: async () => {
    const k = defKl(), Z = st.anoZ || []; let i = Z.length - 1; while (i >= 0 && Z[i].klasse !== k) i--;
    anoLeiste(); if (i < 0) return; if (!await anoSetzen(Z[i], false)) return; Z.splice(i, 1);
    anoNeu(); toast('Rückgängig gemacht.'); const b = document.querySelector('[data-act=anoZur]'); (b && !b.disabled ? b : document.getElementById('anoH'))?.focus({ preventScroll: true });
  },
  anoStd: async () => {
    if (!await anoSetzen({ klasse: defKl(), th: {}, reihe: {} })) return;
    anoNeu(); toast('Die Standardordnung ist wiederhergestellt. „Rückgängig“ holt deine Anordnung zurück.'); document.querySelector('[data-act=anoZur]')?.focus({ preventScroll: true });
  },
  anoSchub: async (v, el) => {
    const { was, x } = anoVon(v), d = +el.dataset.d; if (!x) return;
    const th = lzPlatz(x, was), L = anoSicht(was, th), i = L.findIndex(y => y.id === x.id), j = i + d; if (j < 0 || j >= L.length) return;
    if (await anoLegen(was, x, th, d < 0 ? L[j].id : L[j + 1]?.id)) { anoNeu(v, d); toast(`„${x.titel}“: Stelle ${j + 1} von ${L.length}.`); }
  },
  anoZiel: v => {
    const { was, x } = anoVon(v); if (!x) return;
    const jetzt = lzPlatz(x, was), auto = lzAuto(x, was), ziele = [...lzZiele(lzKurs(x)), LZ_MIX]; if (!ziele.includes(auto)) ziele.push(auto);
    document.querySelectorAll('details.lzmehr[open]').forEach(d => d.removeAttribute('open'));
    const D = document.createElement('dialog'); D.className = 'anoD'; D.setAttribute('aria-labelledby', 'anoDH');
    D.innerHTML = `<h2 id="anoDH">„${esc(x.titel)}“ verschieben nach</h2><div class="anoZ">${ziele.map(t => `<button type="button" data-z="${esc(t)}" ${t === jetzt ? 'disabled' : ''}>${esc(anoName(t))}${t === jetzt ? ' <span class="small">(steht schon hier)</span>' : t === auto ? ' <span class="small mut">(Vorschlag von Lumo)</span>' : ''}</button>`).join('')}</div><button type="button" data-zu>Abbrechen</button>`;
    const vor = document.activeElement;
    D.addEventListener('click', e => { const b = e.target.closest('button'); if (!b && e.target !== D) return; const z = b?.dataset.z; D.close(); if (z !== undefined) anoNach(was, x, z); });
    D.addEventListener('close', () => { D.remove(); if (vor?.isConnected) (vor.getClientRects().length ? vor : vor.closest('.lzk')?.querySelector('summary'))?.focus({ preventScroll: true }); });
    document.body.append(D); D.showModal();
  }
});
{ const alt = H.ltab; H.ltab = v => { st.anoMod = false; anoLeiste(); return alt(v); }; }

/* Ziehen mit Maus (ganze Kachel), Finger und Stift (am Griff, damit Scrollen weiter geht) */
let anoZ = null;
document.addEventListener('pointerdown', e => {
  const K = e.target.closest?.('[data-lza]'); if (!K || anoZ || e.button > 0 || !e.isPrimary || e.target.closest('button')) return;
  if (e.pointerType !== 'mouse' && !e.target.closest('.lza-g')) return;
  const { was, x } = anoVon(K.dataset.lza); if (!x) return;
  e.preventDefault(); const r = K.getBoundingClientRect();
  anoZ = { K, was, x, pid: e.pointerId, x0: e.clientX, y0: e.clientY, cx: e.clientX, cy: e.clientY, dx: e.clientX - r.left, dy: e.clientY - r.top, an: false };
  try { K.setPointerCapture(e.pointerId); } catch (err) { /* geht auch ohne */ }
});
function anoStart() {
  const z = anoZ, r = z.K.getBoundingClientRect(); z.an = true;
  z.geist = z.K.cloneNode(true); z.geist.removeAttribute('data-lza'); z.geist.setAttribute('aria-hidden', 'true'); z.geist.inert = true;
  z.geist.classList.add('lza-geist'); z.geist.style.width = r.width + 'px'; document.body.append(z.geist);
  z.platz = document.createElement('div'); z.platz.className = 'lza-platz'; z.platz.style.minHeight = r.height + 'px';
  z.K.classList.add('lza-weg'); document.body.classList.add('lza-zieht');
  const lauf = () => {
    if (anoZ !== z) return; const oben = document.querySelector('.lza-kopf')?.getBoundingClientRect().bottom || 0, rand = 70;
    const a = Math.max(0, oben) + rand - z.cy, b = z.cy - (innerHeight - rand), v = a > 0 ? -Math.min(18, a / 4) : b > 0 ? Math.min(18, b / 4) : 0;
    if (v) { const y = scrollY; window.scrollBy(0, v); if (scrollY !== y) anoSuche(); }
    requestAnimationFrame(lauf);
  };
  requestAnimationFrame(lauf);
}
/* Wo würde die Kachel landen? Der gestrichelte Platz zeigt es. */
function anoSuche() {
  const z = anoZ, S = [...document.querySelectorAll('.lzth[data-th]')]; let sek = null, ab = 1e9;
  S.forEach(s => { const r = s.getBoundingClientRect(), d = z.cy < r.top ? r.top - z.cy : z.cy > r.bottom ? z.cy - r.bottom : 0; if (d < ab) { ab = d; sek = s; } });
  S.forEach(s => s.classList.toggle('lza-ziel', s === sek && anoDarf(z.x, z.was, s.dataset.th)));
  if (!sek || !anoDarf(z.x, z.was, sek.dataset.th)) { z.platz.remove(); z.ziel = null; return; }
  const G = sek.querySelector(`[data-was="${z.was}"]`), K = [...G.querySelectorAll('[data-lza]')].filter(k => k !== z.K);
  const eins = getComputedStyle(G).gridTemplateColumns.split(' ').length < 2;
  const vor = K.find(k => { const r = k.getBoundingClientRect(); return eins ? z.cy < r.top + r.height / 2 : z.cy < r.top || z.cy <= r.bottom && z.cx < r.left + r.width / 2; }) || null;
  /* Gleiche Stelle wie vorher: kein Platz nötig */
  const danach = (() => { let n = z.K.nextElementSibling; while (n && !n.dataset.lza) n = n.nextElementSibling; return n; })();
  if (z.K.parentElement === G && vor === danach) { z.platz.remove(); z.ziel = null; return; }
  if (z.platz.parentElement !== G || z.platz.nextElementSibling !== vor) G.insertBefore(z.platz, vor);
  z.ziel = { th: sek.dataset.th, vor: vor ? anoVon(vor.dataset.lza).id : null };
}
function anoEnde(legen) {
  const z = anoZ; anoZ = null; if (!z) return; if (!z.an) return;
  z.geist.remove(); z.platz.remove(); z.K.classList.remove('lza-weg'); document.body.classList.remove('lza-zieht');
  document.querySelectorAll('.lza-ziel').forEach(s => s.classList.remove('lza-ziel'));
  if (!legen || !z.ziel) return;
  const neu = z.ziel.th !== lzPlatz(z.x, z.was);
  anoLegen(z.was, z.x, z.ziel.th, z.ziel.vor).then(ok => { if (!ok) return; anoNeu(z.was + '|' + z.x.id); toast(neu ? `„${z.x.titel}“ steht jetzt bei „${anoName(z.ziel.th)}“.` : `„${z.x.titel}“ verschoben.`); });
}
document.addEventListener('pointermove', e => {
  const z = anoZ; if (!z || e.pointerId !== z.pid) return; z.cx = e.clientX; z.cy = e.clientY;
  if (!z.an) { if (Math.hypot(z.cx - z.x0, z.cy - z.y0) < 6) return; anoStart(); }
  z.geist.style.transform = `translate(${z.cx - z.dx}px,${z.cy - z.dy}px)`; anoSuche();
});
document.addEventListener('pointerup', e => { if (anoZ?.pid === e.pointerId) anoEnde(true); });
document.addEventListener('pointercancel', e => { if (anoZ?.pid === e.pointerId) anoEnde(false); });
document.addEventListener('keydown', e => { if (e.key === 'Escape' && anoZ) anoEnde(false); });

/* Themengebiet gleich beim Erstellen oder Bearbeiten wählen. _th: '' = automatisch */
function anoFeld(x, was) {
  const k = lzKurs(x), g = st.anord?.[x.klasse]?.th?.[x.id], w = x._th ?? (g && lzGilt(g, k) || ''), auto = lzAuto(x, was);
  const n = (was === 'pf' ? (x.schritte || []).some(s => s.aufgaben?.length) : x.aufgaben?.length) || lzFertig(x, was);
  return `<label>Themengebiet in der Übersicht<select id="anoTh"><option value="">Automatisch${n ? ': ' + esc(anoName(auto)) : ' nach den Aufgaben'}</option>${[...lzZiele(k), LZ_MIX].map(t => `<option ${t === w ? 'selected' : ''}>${esc(t)}</option>`).join('')}</select></label>`;
}
{
  const mit = (html, id, feld) => html.replace(new RegExp(`<label>Titel<input id="${id}"[^>]*></label>`), m => m + feld);
  const pe = paketEditor, le = pfadEditor, sp = syncP, sl = syncPf;
  paketEditor = () => mit(pe(), 'pTitel', anoFeld(st.editP, 'pk'));
  pfadEditor = () => mit(le(), 'pfTitel', anoFeld(st.editPf, 'pf'));
  const lies = p => { const s = document.getElementById('anoTh'); if (p && s) p._th = s.value; };
  syncP = () => { if (document.getElementById('pTitel')) lies(st.editP); sp(); };
  syncPf = () => { if (document.getElementById('pfTitel')) lies(st.editPf); sl(); };
  for (const [name, feld, was] of [['saveP', 'editP', 'pk'], ['savePf', 'editPf', 'pf']]) {
    const alt = H[name];
    H[name] = async () => {
      const e = st[feld], id = e?.id; await alt(); if (!id || st[feld]) return;
      const x = anoL(was).find(y => y.id === id); if (!x) return;
      const th = e._th ? lzGilt(e._th, klasseById(x.klasse)) : null, a = anoStand(x.klasse), vor = a.th[id] || '';
      const neu = th && th !== lzAuto(x, was) ? th : ''; if (neu === vor) return;
      if (neu) a.th[id] = neu; else delete a.th[id];
      if (await anoSetzen(a)) render();
    };
  }
}

/* ---------- Technologie je Kurs ----------
   In den Kurseinstellungen wählt die Lehrkraft, welche Programme der Kurs verwendet (GeoGebra, TI-Nspire, Casio ClassPad II; Kursfeld tech,
   fehlt es, gelten alle). Texte von Lernpfaden, Aufgaben und Lösungen zeigen dann nur die Befehle dieser Programme. Vier Schreibweisen:
   1. Spanne im Satz:      [[GeoGebra: Löse(…) liefert x = 7.]] [[TI-Nspire, ClassPad: solve(…,x)]]   bleibt oder fällt weg
   2. Zeile je Programm:   • **GeoGebra (CAS):** Löse(…)      (beginnt mit dem Namen, kein anderes Programm in der Zeile)
   3. Tabelle:             Spalten mit dem Namen in der Kopfzeile (| gesucht | GeoGebra CAS | TI-Nspire CAS | ClassPad II |)
                           oder Zeilen mit dem Namen in der ersten Zelle
   4. Befehl in einer Rechenzeile: [[Tech: Normal(60, 6, 73) || normCdf(−∞, 73, 60, 6) || normCDf(−∞, 73, 6, 60)]]
                           zeigt genau eine Fassung: die des ersten gewählten Programms (Reihenfolge GeoGebra, TI-Nspire, ClassPad). */
const LZ_TECH_KZ = { GeoGebra: 'gg', 'TI-Nspire': 'ti', ClassPad: 'cp' };
const LZ_TECH_N = '(?:GeoGebra|TI-Nspire|(?:Casio )?ClassPad)';
const LZ_TECH_ZUS = '(?:[ \\-](?:\\(CAS\\)|CAS|II|\\(Algebra\\)|\\(Calculator\\)))*';
const LZ_TECH_SPAN = new RegExp('\\[\\[(Tech|' + LZ_TECH_N + '(?:, ' + LZ_TECH_N + ')*): ', 'g');
const LZ_TECH_ZEILE = new RegExp('^(\\s*(?:>\\s?)?)((?:[•\\-–]\\s+|~\\s?)?)(?:\\*\\*)?(' + LZ_TECH_N + ')' + LZ_TECH_ZUS + '(?:\\*\\*)?:');
const LZ_TECH_ZELLE = new RegExp('^(?:\\[\\[\\+\\+?\\]\\]\\s*)?(?:\\*\\*)?(' + LZ_TECH_N + ')' + LZ_TECH_ZUS + '(?:\\*\\*)?$');
const LZ_TECH_ALLE = new RegExp(LZ_TECH_N, 'g');
const lzTechKz = n => LZ_TECH_KZ[String(n).replace(/^Casio /, '')];
/* Programme des Kurses, der gerade offen ist (null = alle) */
function lzTechSet() {
  let t = null;
  try {
    const id = (st.role === 'schueler' && st.stud?.klasse) || defKl();
    t = ((window.LUMO_SITZUNG?.kurse || []).find(k => k && String(k.id) === String(id)) || {}).tech;
  } catch (e) { }
  return Array.isArray(t) && t.length && t.length < 3 ? new Set(t) : null;
}
function lzTechText(s, an) {
  if (typeof s !== 'string' || !/GeoGebra|TI-Nspire|ClassPad|\[\[Tech: /.test(s)) return s;
  if (an === undefined) an = lzTechSet();
  const ok = n => !an || an.has(lzTechKz(n)), erstes = !an ? 0 : an.has('gg') ? 0 : an.has('ti') ? 1 : 2;
  /* Spannen: Inhalt bleibt oder fällt weg, [[a | b]] im Inneren wird mitgezählt */
  const span = z => {
    if (z.indexOf('[[') < 0) return [z, false];
    let out = '', i = 0, weg = false, m; LZ_TECH_SPAN.lastIndex = 0;
    while ((m = LZ_TECH_SPAN.exec(z))) {
      let d = 1, j = LZ_TECH_SPAN.lastIndex;
      while (j < z.length && d) { if (z.startsWith('[[', j)) { d++; j += 2; } else if (z.startsWith(']]', j)) { d--; j += 2; } else j++; }
      if (d) break;
      const innen = z.slice(LZ_TECH_SPAN.lastIndex, j - 2);
      out += z.slice(i, m.index);
      if (m[1] === 'Tech') { const f = innen.split(' || '); out += f[erstes] ?? f[0]; }
      else if (m[1].split(', ').some(ok)) out += innen;
      else { weg = true; if ((!out || /\s$/.test(out)) && /^[ \t]/.test(z.slice(j))) j++; }
      i = j; LZ_TECH_SPAN.lastIndex = j;
    }
    return [out + z.slice(i), weg];
  };
  /* Tabellenzeile in Zellen teilen wie rich(): Striche in [[…]], in Punkten (2 | 3) und Betragsstriche trennen nicht */
  const zellen = l => absS(l.trim()).replace(/\u0002/g, '\u0001').replace(/\[\[[^\]]*\]\]/g, m => m.replace(/\|/g, '\u0001'))
    .replace(/\((?:[^()|\n]*[\d₀-₉][^()|\n]*(?:\|[^()|\n]*)+|[a-z] \| [a-z])\)/g, m => m.replace(/\|/g, '\u0001')).replace(/^\||\|$/g, '').split('|').map(c => c.trim());
  const istTab = l => /^\s*(?:>\s?)?\|/.test(l);
  const out = []; let tab = [];
  const tabEnde = () => {
    if (!tab.length) return;
    const vor = (tab[0].match(/^\s*(?:>\s?)?/) || [''])[0], Z = tab.map(l => zellen(l.replace(/^\s*(?:>\s?)?/, '')));
    const sp = Z[0].map(c => (c.match(LZ_TECH_ZELLE) || [])[1]);
    const R = sp.some(Boolean) ? Z.map(r => r.filter((c, j) => !sp[j] || ok(sp[j]))) : Z.filter(r => { const n = ((r[0] || '').match(LZ_TECH_ZELLE) || [])[1]; return !n || ok(n); });
    if (R.length === Z.length && R.every((r, i) => r.length === Z[i].length)) out.push(...tab);
    else R.forEach(r => out.push(vor + '| ' + r.join(' | ').replace(/\u0001/g, '|') + ' |'));
    tab = [];
  };
  const weg = () => { if (out.length && out[out.length - 1].trim() === '') out.push('\u0004'); };   /* Merker: Zeile entfallen */
  for (const l0 of s.split('\n')) {
    let [l, fehlt] = span(l0);
    if (fehlt) { if (!l.replace(/^\s*(?:>\s?)?(?:[•\-–~]\s*)?/, '').replace(/\*\*/g, '').trim()) { tabEnde(); weg(); continue; } l = l.replace(/[ \t]+$/, ''); }
    if (istTab(l)) { tab.push(l); continue; }
    tabEnde();
    const m = l.match(LZ_TECH_ZEILE);
    if (m && !ok(m[3]) && new Set((l.match(LZ_TECH_ALLE) || []).map(lzTechKz)).size === 1) { weg(); continue; }
    out.push(l);
  }
  tabEnde();
  /* Leerzeile nach einer entfallenen Zeile nicht doppelt; einzelne Programmzeile ohne Aufzählungspunkt */
  const fertig = [];
  out.forEach((l, i) => { if (l === '\u0004') return; if (l.trim() === '' && out[i - 1] === '\u0004') return; fertig.push(l); });
  if (an) fertig.forEach((l, i) => {
    const m = l.match(LZ_TECH_ZEILE), punkt = x => /^\s*(?:>\s?)?•\s/.test(x || '');
    if (m && /^•/.test(m[2]) && !punkt(fertig[i - 1]) && !punkt(fertig[i + 1])) fertig[i] = m[1] + l.slice(m[1].length + m[2].length);
  });
  return fertig.join('\n');
}
/* Technologie-Tabellen mit mehreren Programmen: Haben die Spalten nebeneinander keinen Platz (Handy, halbe Folienbreite, Merkbox),
   stehen die Befehle je Zeile untereinander, jeweils mit dem Namen des Programms davor (Klasse lzstapel, gesetzt von lzTechPass). */
function lzTechTab(h) {
  if (h.indexOf('<table class="ptab') < 0 || !/GeoGebra|TI-Nspire|ClassPad/.test(h)) return h;
  return h.replace(/<table class="ptab([^"]*)"><tbody>([\s\S]*?)<\/tbody><\/table>/g, (ganz, kl, innen) => {
    const zeilen = innen.split('</tr>').filter(x => x.indexOf('<tr>') >= 0).map(x => x.match(/<t[hd][^>]*>[\s\S]*?<\/t[hd]>/g) || []);
    if (zeilen.length < 2) return ganz;
    const kopf = zeilen[0].map(c => c.replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').replace(/[\u00ad\u2060]/g, '').trim());
    const nProg = kopf.filter(c => new RegExp('^' + LZ_TECH_N).test(c)).length;
    if (!nProg) return ganz;
    /* data-l = Name des Programms an jeder Zelle (auch bei nur einem Programm: die Technologie-Merkboxen von M8 beschriften damit am Handy) */
    const neu = zeilen.map((z, r) => '<tr>' + z.map((c, j) => r && j ? c.replace(/^<(t[hd])/, '<$1 data-l="' + esc(kopf[j] || '') + '"') : c).join('') + '</tr>').join('');
    return '<table class="ptab' + kl + (nProg > 1 ? ' lztech' : '') + '"><tbody>' + neu + '</tbody></table>';
  });
}
function lzTechPass() {
  for (const t of document.querySelectorAll('table.lztech')) {
    const w = t.parentElement; if (!w || !w.clientWidth) continue;
    t.classList.remove('lzstapel');
    const n = t.rows[0] ? t.rows[0].cells.length : 0;   /* zu eng: weniger als 190 px je Spalte, oder die Tabelle ragt hinaus */
    if (w.clientWidth < n * 190 || w.scrollWidth > w.clientWidth + 1 || t.getBoundingClientRect().right > w.getBoundingClientRect().right + 1) t.classList.add('lzstapel');
  }
}
/* Einhängen: Lernpfad-Texte (rich), alle Aufgabentexte, Hinweise und Lösungen (tplRaw), Rückmeldungen (fbHTML) und Fehlerlisten (errLabel) */
{
  const rich0 = rich, tpl0 = tplRaw, fb0 = fbHTML, err0 = errLabel;
  rich = function (s, graphs) { return lzTechTab(rich0(lzTechText(s), graphs)); };
  tplRaw = function (str, vals, extra) { return tpl0(lzTechText(str), vals, extra); };
  fbHTML = function (fb) { return fb0(fb && typeof fb.msg === 'string' ? { ...fb, msg: lzTechText(fb.msg) } : fb); };
  errLabel = function (t, code) { return lzTechText(err0(t, code)); };
  const css = document.createElement('style'), stapel = x => x + ',' + x + ' tbody,' + x + ' tr,' + x + ' th,' + x + ' td{display:block;width:auto}'
    + x + ' tr:first-child{display:none}' + x + ' tr{padding:6px 0;border-top:1px solid #d8dde6}' + x + ' tr:nth-child(2){border-top:0}'
    + x + ' th,' + x + ' td{border:0;padding:2px 8px;text-align:left;background:none}'
    + x + ' td[data-l]::before,' + x + ' th[data-l]::before{content:attr(data-l) ": ";font-weight:600;font-size:.85em;opacity:.75}';
  css.textContent = stapel('table.lztech.lzstapel') + '@media (max-width:640px){' + stapel('table.lztech')
    + '.merke.tech .ptab td[data-l]::before{content:attr(data-l)}}';   /* M8: die fest eingebauten Namen GeoGebra/TI-Nspire gelten nicht mehr */
  document.head.appendChild(css);
  /* nach jedem Neuzeichnen prüfen, ob die Tabellen Platz haben (nur wenn wirklich eine Technologie-Tabelle dazugekommen ist) */
  const neuDa = n => n.nodeType === 1 && (n.matches('table.lztech') || !!n.querySelector('table.lztech'));
  new MutationObserver(rs => { if (rs.some(r => [...r.addedNodes].some(neuDa))) lzTechPass(); }).observe(document.body, { childList: true, subtree: true });
  addEventListener('resize', lzTechPass);
}
