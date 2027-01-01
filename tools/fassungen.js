/* ---------- Zwei Fassungen: normal und leichter (Johannes 01.01.2027, 01:49) ----------
   „Der Lehrer sollte den einzelnen Schülern dann die Lernpfade zuweisen können (schwierig oder leicht).“
   Zu einer Vorlage v-x / pk-x gibt es die Vorlage v-x-l / pk-x-l (tools/physik_leicht_lib.py, Feld leicht).
   Im Kurs steht nur die normale Kopie. Die leichtere hängt daran: id der Kopie + '-l', gleiche Nummer, Sichtbarkeit und Frist.
   Gespeichert wird sie erst, wenn die Lehrkraft sie bearbeitet.
   zuteilung/<Kurs> = { an?: true|false, std: {<Kurzschlüssel>: 'l'}, pf: {<Lernpfad>: {<Kurzschlüssel>: 'l'|'n'}} }
   Ohne Eintrag gilt „normal“. Schüler:innen sehen nur ihre Fassung und nirgends ein Etikett. */
function fasL(x) { return /-l$/.test(x?.id || ''); }
function fasN(L) { return (L || []).filter(x => !fasL(x)); }
function fasW(x) { return fasL(x) ? ' (leichter)' : ''; }
/* Gemeinsamer Name von Lernpfad und Paket, zum Beispiel pu3-magnete */
function fasB(x) { const v = String(x?.vorlage || x?.id || '').replace(/-l$/, ''); return /^(v|pk)-/.test(v) ? v.replace(/^(v|pk)-/, '') : ''; }
function fasVorl(x, pf) { return x?.vorlage && (pf ? PF_VORLAGEN : PK_VORLAGEN).find(v => v.id === x.vorlage + '-l'); }
function fasPaar(x) { return [...(st.pfade || []), ...(st.pakete || [])].find(y => y.id === x.id + '-l'); }

/* Leichtere Kopien an die normalen hängen. Läuft bei jedem Ordnen der Listen und vor jedem Zeichnen der Lehrkraft-Ansicht. */
function fasAbgleich() {
  const G = st.fasG = st.fasG || {};
  for (const pf of [true, false]) {
    const L = pf ? st.pfade : st.pakete, aus = [];
    if (!L) continue;
    L.forEach(x => { if (fasL(x)) G[x.id] = x; });
    fasN(L).forEach(n => {
      aus.push(n);
      const id = n.id + '-l', t = fasVorl(n, pf);
      if (!G[id] && t) G[id] = pf ? { ...JSON.parse(JSON.stringify(t)), id, vorlage: t.id, vorlageV: t.v || 1 } : { ...pkAusVorlage(t, n.klasse, n.erstellt), id };
      const e = G[id]; if (!e) return;
      e.klasse = n.klasse; e.erstellt = n.erstellt; delete e.nr;
      if (n.versteckt) e.versteckt = true; else delete e.versteckt;
      if (!pf) { e.frist = n.frist; e.tol = n.tol; e.versuche = n.versuche; }
      aus.push(e);
    });
    if (aus.length !== L.length || aus.some((x, i) => x !== L[i])) { if (pf) st.pfade = aus; else st.pakete = aus; }
  }
}
/* Kurs kopieren: eine bearbeitete leichtere Fassung kommt mit */
async function fasMitKopie(alt, neu, ort) {
  const e = await dget(ort + alt.id + '-l').catch(() => null); if (!e) return;
  await dset(ort + neu.id + '-l', { ...e, id: neu.id + '-l', klasse: neu.klasse });
}

/* ---------- Wer bekommt was? ---------- */
function fasHash(s) { let a = 0xdeadbeef, b = 0x41c6ce57; for (const c of String(s)) { const k = c.codePointAt(0); a = Math.imul(a ^ k, 2654435761); b = Math.imul(b ^ k, 1597334677); } a = Math.imul(a ^ a >>> 16, 2246822507) ^ Math.imul(b ^ b >>> 13, 3266489909); b = Math.imul(b ^ b >>> 16, 2246822507) ^ Math.imul(a ^ a >>> 13, 3266489909); return ((b >>> 0).toString(36) + (a >>> 0).toString(36)); }
async function fasLaden(kid) { let d = null; try { d = await dget('zuteilung/' + kid); } catch (e) {} st.zut = { kurs: kid, std: {}, pf: {}, ...(d || {}) }; }
/* Gibt es in diesem Kurs überhaupt leichtere Fassungen? */
function fasGibt(k) { return !!k && kSek(k) === 1 && PF_VORLAGEN.some(v => v.leicht && +v.m === +(k.nr || k.modul)); }
/* In der Mittelschule von Anfang an eingeschaltet, in der AHS auf Wunsch */
function fasAn(k) { return fasGibt(k) && (st.zut?.kurs === k.id && st.zut.an != null ? !!st.zut.an : k.sa === 'ms'); }
function fasVon(b, h) { const z = st.zut || {}; return z.pf?.[b]?.[h] || z.std?.[h] || 'n'; }
/* Fassung für die Person, deren Ansicht gerade offen ist */
function fasIch(b) {
  const k = klasseById(st.stud?.klasse); if (!fasAn(k)) return 'n';
  if (/^test-/.test(st.stud.key)) return /-l$/.test(st.curPf || st.curP || '') ? 'l' : st.fasTest || 'n';
  return fasVon(b, fasHash(st.stud.key));
}
function fasSicht(x) {
  if (st.role !== 'schueler') return !fasL(x);
  const b = fasB(x); if (!b || !(fasL(x) || fasPaar(x))) return true;
  return fasIch(b) === (fasL(x) ? 'l' : 'n');
}
/* Aufgabenbank und „Üben“ */
function fasT(t) { return /^pu\d-.*-l$/.test(t?.id || ''); }
function fasBank() { return !!st.fasBank || fasL(st.editP) || fasL(st.editPf); }
let FAS_TB = null; /* Aufgabe -> Lernpfad, für „Üben“ */
function fasTB(id) {
  if (!FAS_TB) { FAS_TB = new Map(); [...PF_VORLAGEN, ...PK_VORLAGEN].filter(v => v.sek === 1).forEach(v => (v.aufgaben || v.schritte.flatMap(s => s.aufgaben || [])).forEach(a => FAS_TB.set(a, fasB(v)))); }
  return FAS_TB.get(id);
}
/* Eigenes Üben: nur Aufgaben der Fassung, die die Person bei diesem Lernpfad hat */
function fasUeb(t) {
  if (!/^pu\d-/.test(t.id)) return true;
  if (st.role !== 'schueler') return !fasT(t);
  const b = fasTB(t.id); return !b || fasIch(b) === (fasT(t) ? 'l' : 'n');
}
const fasBox = k => fasGibt(k) ? `<label class="inl small" style="margin:0"><input type="checkbox" id="fasBank" ${fasBank() ? 'checked' : ''}> Auch leichtere Fassungen zeigen</label>` : '';

const fasSlug = e => String(e).toLowerCase().replace(/[^a-z0-9]+/g, '-');
function fasLeute(k) {
  const m = new Map();
  (k.teil || []).forEach(t => { const key = 'lumo-' + fasSlug(t.e) + '-' + k.id; if (!m.has(key)) m.set(key, { h: fasHash(key), name: t.n || t.e, neu: !t.n }); });
  (st.abgaben || []).filter(a => a.klasse === k.id && !a.test && a.key && !m.has(a.key)).forEach(a => m.set(a.key, { h: fasHash(a.key), name: a.name || 'ohne Namen' }));
  return [...m.values()];
}
const fasZahl = (k, b) => { const L = fasLeute(k), l = L.filter(x => (b ? fasVon(b, x.h) : st.zut?.std?.[x.h] || 'n') === 'l').length; return { n: L.length - l, l, alle: L.length }; };
/* Zahlen und Fortschritt beider Fassungen zusammen */
function fasSubs(pf) { const e = fasPaar(pf); return [...pfadSubs(pf).map(a => ({ a, pf })), ...(e ? pfadSubs(e).map(a => ({ a, pf: e })) : [])]; }
function fasStats(p) { const s = stats(p), e = fasPaar(p), q = e ? stats(e) : { started: 0, done: 0 }; return { started: s.started + q.started, done: s.done + q.done }; }

/* ---------- Ansicht der Lehrkraft ---------- */
function fasKachel(pf) {
  const k = klasseById(pf.klasse), b = fasB(pf); if (!b || !fasPaar(pf) || !fasAn(k)) return '';
  const z = fasZahl(k, b);
  return `<button class="lzfas" data-act="fasAuf" data-v="${esc(b)}" aria-label="${esc('Fassungen von „' + pf.titel + '“ ansehen und zuteilen')}"><span>${z.alle ? `<b>${z.n}</b> normal · <b>${z.l}</b> leichter` : 'Normal und leichter'}</span><span class="lzfas-w">${z.alle ? 'Zuteilen' : 'Ansehen'}</span></button>`;
}
function fasLeiste() {
  const k = klasseById(window.LUMO_KURS); if (!fasGibt(k) || !st.pfade.some(p => fasL(p))) return '';
  if (!fasAn(k)) return `<p class="small mut lzhin">Zu jedem Lernpfad gibt es auch eine leichtere Fassung, die du einzelnen Studierenden zuteilen kannst. <button class="link" data-act="fasEin" data-v="1">Einschalten</button></p>`;
  const z = fasZahl(k, '');
  return `<div class="lzneu lzfasl"><span style="flex:1"><b>Zwei Fassungen:</b> Jeden Lernpfad gibt es normal und leichter. Studierende sehen nur ihre eigene.${z.alle ? ` Derzeit <b>${z.n}</b> normal, <b>${z.l}</b> leichter.` : ''}</span><button class="sm" data-act="fasAuf" data-v="">Zuteilen</button></div>`;
}
const fasSchalter = (b, p, w, std) => `<div class="fasseg" role="group" aria-label="${esc('Fassung für ' + p.name)}">${[['n', 'normal'], ['l', 'leichter']].map(([v, t]) => `<button data-act="fasSet" data-v="${esc(b + '|' + p.h + '|' + v)}" aria-pressed="${w === v}" class="${w === v ? 'an' : ''}">${t}</button>`).join('')}</div>${std ? `<span class="small mut fasstd">Ausnahme</span>` : ''}`;
function fasLehr(x) { return x?.lehr || PF_VORLAGEN.find(v => v.id === (x?.vorlage || x?.id))?.lehr || ''; }
function fasSeite() {
  const k = klasseById(window.LUMO_KURS), b = st.fas?.b || '', an = fasAn(k), L = fasLeute(k);
  const zur = `<button class="wzu" data-act="fasZu">← Zurück</button>`;
  const leer = `<div class="empty">Noch ist niemand in diesem Kurs. Sobald Studierende dabei sind, teilst du sie hier zu. Bis dahin gilt für alle die normale Fassung.<br><a class="btn" style="margin-top:12px" href="./#kurs=${esc(k.id)}&hinzu">+ Studierende</a></div>`;
  const tab = (kopf, zeilen) => `<div class="scroll"><table class="ev fastab"><thead><tr><th>Name</th>${kopf}</tr></thead><tbody>${zeilen}</tbody></table></div>`;
  const nm = p => `<td>${esc(p.name)}${p.neu ? '<br><span class="small mut">eingeladen</span>' : ''}</td>`;
  const alle = L.length > 1 ? `<div class="row fasalle"><span class="small mut">Für alle ${L.length}:</span><button class="sm" data-act="fasAlle" data-v="${esc(b)}|n">normal</button><button class="sm" data-act="fasAlle" data-v="${esc(b)}|l">leichter</button></div>` : '';
  const hin = `<p class="small mut" style="margin:10px 0 0">Wechseln geht jederzeit. Was jemand schon gelöst hat, bleibt in beiden Fassungen gespeichert. Studierende sehen kein Etikett: Titel, Nummern und Schritte sind gleich.</p>`;
  if (!b) {
    const pfs = fasN(st.pfade).filter(p => fasPaar(p));
    const zeile = p => {
      const s = st.zut?.std?.[p.h] || 'n', A = pfs.filter(x => { const w = st.zut?.pf?.[fasB(x)]?.[p.h]; return w && w !== s; });
      return `<tr>${nm(p)}<td>${fasSchalter('', p, s)}</td><td class="fasaus">${A.length ? A.map(x => `<button class="link" data-act="fasAuf" data-v="${esc(fasB(x))}">${esc((pfNr(x) ? pfNr(x) + ' ' : '') + x.titel)}: ${fasVon(fasB(x), p.h) === 'l' ? 'leichter' : 'normal'}</button>`).join('') : '<span class="small mut">keine</span>'}</td></tr>`;
    };
    return `<div class="row" style="margin-bottom:6px">${zur}<h2 style="margin:0">Fassungen zuteilen</h2></div>
     <p class="mut" style="margin-top:0">Hier legst du fest, welche Fassung jemand in allen Lernpfaden und Aufgabenpaketen bekommt. Für einen einzelnen Lernpfad kannst du es auf seiner Kachel anders einstellen.</p>
     ${L.length ? `<div class="card">${alle}${tab('<th>Alle Lernpfade</th><th>Ausnahmen</th>', L.map(zeile).join(''))}${hin}</div>` : leer}
     ${k.sa === 'ms' ? '' : `<p class="small mut" style="margin-top:14px"><button class="link" data-act="fasEin" data-v="0">Leichtere Fassungen in diesem Kurs ausschalten</button></p>`}`;
  }
  const pf = fasN(st.pfade).find(p => fasB(p) === b), pk = fasN(st.pakete).find(p => fasB(p) === b);
  if (!pf && !pk) return `<div class="row">${zur}</div><div class="empty">Diesen Lernpfad gibt es im Kurs nicht mehr.</div>`;
  const X = pf || pk, nr = pf ? pfNr(pf) : '', eP = pf && fasPaar(pf), eK = pk && fasPaar(pk), zwei = an && (eP || eK);
  const lt = fasLehr(pf), kurz = eP ? fasLehr(eP).split(/\n\n\*\*Aus dem normalen Lernpfad:\*\*/)[0] : '';
  const kn = (x, art) => x ? `<div class="faszl"><span>${art === 'pf' ? 'Lernpfad' : 'Aufgabenpaket'}<br><span class="small mut">${art === 'pf' ? x.schritte.length + ' Schritte' : x.aufgaben.length + ' Aufgaben'}</span></span><div class="lzk-b"><button data-act="${art === 'pf' ? 'praesPf' : 'praesPk'}" data-v="${esc(x.id)}">▶ Präsentieren</button><button data-act="${art === 'pf' ? 'testPf' : 'testP'}" data-v="${esc(x.id)}">Testen</button>${art === 'pf' ? skBtn(x) : skBtnP(x)}<button data-act="${art === 'pf' ? 'oPf' : 'oP'}" data-v="${esc(x.id)}">Bearbeiten</button></div></div>` : '';
  const karte = (t, a, c) => `<div class="card faska"><h3>${t}</h3>${kn(a, 'pf')}${kn(c, 'pk')}</div>`;
  const zeile = p => { const s = st.zut?.std?.[p.h] || 'n', w = fasVon(b, p.h); return `<tr>${nm(p)}<td>${fasSchalter(b, p, w, w !== s)}</td></tr>`; };
  return `<div class="row" style="margin-bottom:12px">${zur}<h2 style="margin:0">${nr ? nr + ' ' : ''}${esc(X.titel)}</h2></div>
   ${zwei ? `<div class="faszwei">${karte('Normal', pf, pk)}${karte('Leichter', eP, eK)}</div><p class="small mut" style="margin:8px 2px 0">Jede Fassung lässt sich einzeln bearbeiten. Änderst du die eine, bleibt die andere, wie sie ist.</p>
   <div class="card" style="margin-top:16px"><h3 style="margin-top:0">Wer bekommt welche Fassung?</h3>${L.length ? `${alle}${tab('<th>Fassung</th>', L.map(zeile).join(''))}${hin}` : leer}</div>` : ''}
   ${zwei && kurz ? `<div class="card rtx" style="margin-top:16px"><h3 style="margin-top:0">Zur leichteren Fassung</h3>${rich(kurz, [])}</div>` : ''}
   ${lt ? `<div class="card rtx faslehr" style="margin-top:16px"><h3 style="margin-top:0">So unterrichtest du das</h3>${rich(lt, [])}</div>` : ''}`;
}
async function fasSichern(aend) {
  const k = klasseById(window.LUMO_KURS); if (!S.canTeach || !k) return;
  await fasLaden(k.id); aend(st.zut);
  /* Einträge, die gleich sind wie die Grundeinstellung, braucht es nicht */
  for (const h in st.zut.std) if (st.zut.std[h] !== 'l') delete st.zut.std[h];
  for (const b in st.zut.pf) { for (const h in st.zut.pf[b]) if (st.zut.pf[b][h] === (st.zut.std[h] || 'n')) delete st.zut.pf[b][h]; if (!Object.keys(st.zut.pf[b]).length) delete st.zut.pf[b]; }
  try { await dset('zuteilung/' + k.id, { ...st.zut, ts: Date.now() }); } catch (e) { toast('Speichern fehlgeschlagen: ' + (e?.message || e)); await fasLaden(k.id); }
}
const fasSetz = (z, b, h, v) => { if (b) (z.pf[b] = z.pf[b] || {})[h] = v; else z.std[h] = v; };
Object.assign(H, {
  fasAuf: v => { st.fas = { b: v, von: st.ltab === 'fas' ? st.fas?.von : st.ltab, zur: st.ltab === 'fas' ? st.fas : null, y: window.scrollY }; st.ltab = 'fas'; render(); window.scrollTo({ top: 0 }); },
  fasZu: () => { const f = st.fas; if (f?.zur) st.fas = f.zur; else st.ltab = f?.von || 'start'; render(); window.scrollTo({ top: f?.y || 0 }); },
  fasSet: async v => { const [b, h, w] = v.split('|'), y = window.scrollY; await fasSichern(z => fasSetz(z, b, h, w)); render(); window.scrollTo(0, y); document.querySelector(`[data-act="fasSet"][data-v="${CSS.escape(v)}"]`)?.focus({ preventScroll: true }); },
  fasAlle: async v => { const [b, w] = v.split('|'), L = fasLeute(klasseById(window.LUMO_KURS)); await fasSichern(z => L.forEach(p => fasSetz(z, b, p.h, w))); render(); toast(`Alle ${L.length} bekommen die ${w === 'l' ? 'leichtere' : 'normale'} Fassung.`); },
  fasEin: async v => { await fasSichern(z => { z.an = v === '1'; }); if (v !== '1') st.ltab = 'start'; render(); toast(v === '1' ? 'Auf jeder Kachel kannst du jetzt zwischen normal und leichter zuteilen.' : 'Ausgeschaltet: Alle sehen die normale Fassung.'); },
  fasTest: v => { st.fasTest = v; render(); }
});
/* Testansicht der Lehrkraft: zwischen den Fassungen umschalten */
function fasTestHTML() {
  if (!S.canTeach || !/^test-/.test(st.stud?.key || '') || !fasAn(klasseById(st.stud.klasse)) || !st.pfade.some(fasL)) return '';
  const w = st.fasTest || 'n';
  return `<div class="row fastest"><span class="small mut">Ansicht für Studierende mit der Fassung</span><div class="fasseg" role="group" aria-label="Fassung in der Testansicht">${[['n', 'normal'], ['l', 'leichter']].map(([v, t]) => `<button data-act="fasTest" data-v="${v}" aria-pressed="${w === v}" class="${w === v ? 'an' : ''}">${t}</button>`).join('')}</div></div>`;
}
document.addEventListener('change', e => { if (e.target.id !== 'fasBank') return; syncP(); syncPf(); syncTest(); st.fasBank = e.target.checked; render(); });
{ const _r = render; render = function () { if (st.role === 'lehrer') fasAbgleich(); return _r.apply(this, arguments); }; }
