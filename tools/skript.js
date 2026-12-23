/* Angabenskriptum zum Ausdrucken (A4) für einen Lernpfad oder ein Aufgabenpaket: Angaben mit denselben Nummern wie am Bildschirm
   (Lernpfad.Schritt.Aufgabe), Platz zum Rechnen und ein kurzer Kasten mit den Merksätzen.
   Wird von tools/build_physik.py am Ende der Seite eingesetzt (wie a11y.js) und gilt damit auch für mathe.html.
   Bewusst kompakt: Erklär-Folien kommen nicht hinein, Kurz-Checks (praes:false) nur auf Wunsch.
   Zahlen: Studierende bekommen ihre eigenen (gleicher Schlüssel wie renderPfad), Lehrkräfte die der Präsentation. */
let SK = null;
const SK_LS = 'lumo.skript';
/* Ein Aufgabenpaket wird wie ein Lernpfad mit einem einzigen Übungsschritt behandelt; die Aufgaben heißen dann 1, 2, 3 … wie am Bildschirm */
const skHol = id => st.pfade.find(p => p.id === id) || (p => p && { id: p.id, titel: p.titel, klasse: p.klasse, vorlage: p.vorlage, paket: true, schritte: [{ typ: 'aufgaben', titel: 'Aufgaben', aufgaben: p.aufgaben }] })(st.pakete.find(p => p.id === id));
const skPf = () => skHol(SK.id);
const skAufg = s => s.typ === 'aufgaben' ? (s.aufgaben || []).map(taskById).filter(Boolean) : [];
const skVars = t => Object.keys(t.vars || {}).length > 0 || (t.typ === 'teile' && t.teile.some(skVars));
/* Knopf an den Stellen, wo Lernpfade angeboten werden (Einbau in build_physik.py) */
const skBtnP = (p, cls) => skBtn(skHol(p.id), cls);
function skBtn(pf, cls) {
  return pf.schritte.some(s => skAufg(s).length) ? `<button${cls ? ` class="${cls}"` : ''} data-act="skAuf" data-v="${esc(pf.id)}" title="Angaben mit Platz zum Rechnen ausdrucken oder als PDF speichern">Skriptum drucken</button>` : '';
}

/* Platz in mm je Aufgabenart (Stufe „normal“). Jede Aufgabe bekommt mindestens ein kleines Notizfeld
   (Johannes, 23.12.: Auch bei Lückentexten will man etwas dazuschreiben). */
const SK_NOTIZ = 15;
function skMm(t) {
  if (t.typ === 'luecke' || t.typ === 'einordnen' || t.typ === 'klick' || skNurSchirm(t)) return SK_NOTIZ;
  if (t.typ === 'tabelle') return 20;
  /* Verständnisfragen in Physik brauchen nur Platz für Notizen, außer alle Antworten sind Zahlen */
  if (t.typ === 'mc') return window.LZFACH === 'Mathematik' || t.opts.every(o => /\d/.test(o) && o.length < 20) ? 20 : SK_NOTIZ;
  if (t.typ === 'zuord') return window.LZFACH === 'Mathematik' ? 20 : SK_NOTIZ;
  return 30;
}
const SK_F = { kein: 0, normal: 1, viel: 1.8 };
function skPlatz(t) {
  const mm = Math.round(skMm(t) * SK_F[SK.platz] / 5) * 5;
  return mm ? `<div class="sk-platz" style="min-height:${mm}mm"></div>` : '';
}
const skDu = h => h.replace(/Kreuzen Sie/g, 'Kreuze').replace(/Markieren Sie/g, 'Markiere').replace(/Tragen Sie/g, 'Trag').replace(/Schreiben Sie/g, 'Schreib').replace(/Ordnen Sie/g, 'Ordne');
/* Interaktive Sekante/Tangente: geht am Papier nicht */
const skNurSchirm = t => !!t.graph?.sekante;
function skZuord(t, I) {
  const R = zuordR(t);
  return `<div>${rT(tpl(t.text, I.vals, {}))}</div>${graphHTML(t, I)}${t.graph ? '' : '<div class="sk-tab">'}<div class="sk-zu"><div>${t.paare.map(p => `<p><span class="sk-kr sk-bst"></span> ${tpl(p[0], I.vals, {})}</p>`).join('')}</div><div>${I.zorder.map((o, j) => `<p><b>${G8[j]}</b>&ensp;${tpl(R[o], I.vals, {})}</p>`).join('')}</div></div>${t.graph ? '' : skPlatz(t) + '</div>'}`;
}
/* MC: Rechenplatz neben den Antworten; ohne Rechenplatz kurze Antworten in zwei Spalten. Spart viel Papier. */
function skMc(t, I) {
  const o = I.order.map((k, j) => `<li><span class="sk-kr" aria-hidden="true"></span><span>${rT(tpl(t.opts[k], I.vals, {}))}</span></li>`);
  const pl = t.graph ? '' : skPlatz(t);
  const lang = Math.max(...t.opts.map(x => tplRaw(x, I.vals, {}).replace(/\[\[|\]\]/g, '').length));
  return `<div>${rT(tpl(t.text, I.vals, {}))}</div>${graphHTML(t, I)}${isMulti(t) ? `<div class="sk-hin">Kreuze die ${t.n} zutreffenden Antworten an.</div>` : ''}${pl ? '<div class="sk-tab">' : ''}<ul class="sk-mc${lang <= 34 && !t.graph && !pl ? ' sk-2' : ''}">${o.join('')}</ul>${pl ? pl + '</div>' : ''}`;
}
function skFrage(t, I) {
  prep(t);
  if (t.typ === 'teile') return `<div>${tpl(t.text, I.vals, {})}</div>${quelleHTML(t)}${graphHTML(t, I)}${t.teile.map((x, j) => `<div class="sk-teil"><b class="sk-tb">${L8[j]})</b><div>${skFrage(x, I.parts[j])}</div></div>`).join('')}`;
  /* Tabelle ohne Diagramm: Platz daneben statt darunter */
  if (t.typ === 'tabelle' && !t.graph) return `<div>${rT(tpl(t.text, I.vals, {}))}</div><div class="sk-tab">${tbTab(t, I, () => '<div class="leer"></div>')}${skPlatz(t)}</div>`;
  const h = t.typ === 'mc' ? skMc(t, I) : t.typ === 'zuord' ? skZuord(t, I) : t.typ === 'luecke' ? `<div>${rT(esc(lkPaper(t, I)))}</div><div class="sk-hin">Unterstreiche jeweils das Richtige.</div>${graphHTML(t, I)}` : skDu(paperQ0(t, I));
  const zahl = !isCh(t) && !isOffen(t) && !['luecke', 'tabelle', 'klick', 'einordnen', 'zuord', 'mc'].includes(t.typ);
  return h + ((t.typ === 'mc' || t.typ === 'zuord') && !t.graph ? '' : skPlatz(t)) + (zahl ? '<div class="sk-erg">Ergebnis: <span></span></div>' : '');
}
/* Merksätze: der Schritt „Das Wichtigste …“; ohne ihn die Merkboxen der Erklärungen */
function skMerk(pf) {
  /* Fertige Hausübung (pk-…): Merksätze vom Lernpfad zum selben Thema (v-…) */
  if (pf.paket) {
    const v = String(pf.vorlage || '').replace(/^pk-/, 'v-');
    const l = v && (st.pfade.find(p => p.klasse === pf.klasse && p.vorlage === v && sichtbar(p)) || PF_VORLAGEN.find(p => p.id === v));
    return l ? skMerk(l) : '';
  }
  const tx = pf.schritte.filter(s => s.typ === 'text' && s.text);
  const w = tx.filter(s => /wichtigste/i.test(s.titel || ''));
  const box = (w.length ? w : tx).map(s => String(s.text).split(/\n{2,}/).filter(b => b.trim() && b.split('\n').every(l => /^\s*>/.test(l))).join('\n\n')).filter(Boolean).join('\n\n');
  return box ? rich(box, []) : '';
}
function skBlatt() {
  const pf = skPf(), nr = pf.paket ? '' : pfNr(pf), key = S.canTeach || !st.stud ? 'test-' + pf.klasse : st.stud.key;
  const merk = SK.merk ? skMerk(pf) : '';
  const teile = pf.schritte.map((s, i) => {
    const ts = SK.aus.includes(i) ? [] : skAufg(s);
    if (!ts.length) return '';
    return `<section>${pf.paket ? '' : `<h2>${esc(s.titel || STEPTYP[s.typ])}</h2>`}${ts.map((t, j) => {
      const I = inst(t, key + '|' + pf.id + '|' + t.id);
      return `<div class="sk-q${t.typ === 'teile' ? ' sk-lang' : ''}"><div class="sk-kopf"><b>${pf.paket ? j + 1 : (nr ? nr + '.' : '') + (i + 1) + '.' + (j + 1)}</b> <span>${esc(t.ti)}</span>${skVars(t) && !S.canTeach ? '<i>mit deinen eigenen Zahlen</i>' : ''}</div>${skNurSchirm(t) ? '<div class="sk-hin">Diese Aufgabe löst du am Bildschirm: Dort lässt sich der Punkt im Diagramm verschieben.</div>' + skPlatz(t) : skFrage(t, I) + (t.typ === 'teile' ? '' : quelleHTML(t))}</div>`;
    }).join('')}</section>`;
  }).join('');
  return `<div class="sk-titel"><h1>${nr ? nr + '&ensp;' : ''}${esc(pf.titel)}</h1><span>${esc((klasseById(pf.klasse)?.name || '').replace(' (archiviert)', ''))}</span><span class="sk-name">Name:</span></div>
    ${merk ? `<div class="sk-merk"><h2>Merksätze und Formeln</h2>${merk}</div>` : ''}${teile || '<p>Wähle oben mindestens einen Übungsteil aus.</p>'}`;
}
function skLeiste() {
  const pf = skPf(), wahl = (v, l) => `<option value="${v}"${SK.platz === v ? ' selected' : ''}>${l}</option>`;
  const vars = pf.schritte.some((s, i) => !SK.aus.includes(i) && skAufg(s).some(skVars));
  return `<div class="row"><button type="button" class="link" data-act="skZu">← Zurück</button><b>Angabenskriptum</b><span class="sp"></span><span class="small" id="skSeiten" role="status"></span><button type="button" class="pri" data-act="skDruck">Drucken oder als PDF speichern</button></div>
    <div class="sk-opt">${skMerk(pf) ? `<label class="sk-l"><input type="checkbox" data-sk="merk"${SK.merk ? ' checked' : ''}> Merksätze und Formeln</label>` : ''}
    ${pf.schritte.map((s, i) => { const n = skAufg(s).length; return n && !pf.paket ? `<label class="sk-l"><input type="checkbox" data-sk="${i}"${SK.aus.includes(i) ? '' : ' checked'}> ${esc(s.titel || STEPTYP[s.typ])} (${n})</label>` : ''; }).join('')}
    <label class="sk-l">Platz für Rechnung und Notizen <select data-sk="platz">${wahl('kein', 'keiner, ich rechne im Heft')}${wahl('normal', 'normal')}${wahl('viel', 'viel')}</select></label></div>
    ${vars ? `<p class="small mut">${S.canTeach ? `Einzelne Aufgaben haben für jede Person andere Zahlen. Hier stehen die Zahlen aus ${pf.paket ? 'deinem Testmodus' : 'der Präsentation'}. Wer selbst in Lumo druckt, bekommt die eigenen.` : 'Einzelne Aufgaben haben für jede Person andere Zahlen. Hier stehen deine, dieselben wie am Bildschirm.'}</p>` : ''}`;
}
/* Seitenzahl schätzen: Höhe bei Druckbreite, geteilt durch die nutzbare Höhe einer A4-Seite (297 − 24 mm Rand) */
function skZaehle() {
  const b = $('#skBlatt'), o = $('#skSeiten'); if (!b || !o) return;
  const seite = 273 * 96 / 25.4, top = b.getBoundingClientRect().top + parseFloat(getComputedStyle(b).paddingTop);
  let n = 1, start = 0;
  b.querySelectorAll('.sk-titel,.sk-merk,section>h2,.sk-q:not(.sk-lang),.sk-lang>*').forEach(e => {
    /* Überschriften bleiben beim nächsten Block, stehen also nie allein am Seitenende */
    const f = e.matches('h2,.sk-kopf') && e.nextElementSibling, z = f && (f.matches('.sk-lang') ? f.children[1] : f) || e;
    const y = e.getBoundingClientRect().top - top, u = z.getBoundingClientRect().bottom - top;
    if (u - start > seite && y > start) { n++; start = y; }
  });
  o.textContent = `ca. ${n} ${n === 1 ? 'Seite' : 'Seiten'}${n > 1 ? `, beidseitig ${Math.ceil(n / 2)} ${n < 3 ? 'Blatt' : 'Blätter'}` : ''}`;
}
function skZeig(leiste) {
  if (leiste !== false) $('#skLeiste').innerHTML = skLeiste();
  $('#skBlatt').innerHTML = skBlatt();
  skZaehle();
}
function skZu() {
  if (!SK) return; const id = SK.id, y = SK.y; SK = null;
  $('#skript')?.remove(); $('#skPage')?.remove(); document.body.classList.remove('skript-an'); document.title = skTitel;
  window.scrollTo(0, y);
  [...document.querySelectorAll('[data-act="skAuf"]')].find(b => b.dataset.v === id)?.focus({ preventScroll: true });
}
let skTitel = '';
Object.assign(H, {
  skAuf: id => {
    const pf = skHol(id); if (!pf) return;
    let alt = {}; try { alt = JSON.parse(localStorage.getItem(SK_LS) || '{}') || {}; } catch (e) {}
    /* Kurz-Checks sind leicht und werden am Bildschirm sofort geprüft: anfangs abgewählt, außer es gäbe sonst nichts */
    const ue = pf.schritte.map((s, i) => i).filter(i => skAufg(pf.schritte[i]).length), kurz = ue.filter(i => pf.schritte[i].praes === false);
    SK = { id, y: window.scrollY, /* Pakete: Merksätze nur auf Wunsch, sie stehen schon im Skriptum des Lernpfads (Johannes, 23.12.) */
      merk: pf.paket ? alt.merkP === true : alt.merk !== false, platz: alt.platz in SK_F ? alt.platz : 'normal', aus: kurz.length < ue.length ? kurz : [] };
    $('#skript')?.remove(); $('#skPage')?.remove();
    const d = document.createElement('div'); d.id = 'skript'; d.setAttribute('role', 'region'); d.setAttribute('aria-label', 'Angabenskriptum');
    d.innerHTML = '<div id="skLeiste"></div><div id="skBlatt"></div>'; document.body.appendChild(d);
    /* Seitenränder und Seitenzahl nur, solange das Skriptum offen ist */
    const s = document.createElement('style'); s.id = 'skPage';
    s.textContent = '@page{size:A4;margin:12mm 14mm;@bottom-right{content:counter(page) " / " counter(pages);font:9pt system-ui,sans-serif;color:#555}}'; document.head.appendChild(s);
    skTitel = document.title; document.title = ((!pf.paket && pfNr(pf) ? pfNr(pf) + ' ' : '') + pf.titel + ' – Skriptum').replace(/[\\/:*?"<>|]/g, ' ');
    document.body.classList.add('skript-an'); window.scrollTo(0, 0); skZeig();
    $('[data-act="skZu"]').focus({ preventScroll: true });
    document.fonts?.ready.then(() => { if (SK) skZaehle(); });
  },
  skZu,
  skDruck: () => window.print()
});
document.addEventListener('change', e => {
  const k = e.target.dataset?.sk; if (!k || !SK) return;
  if (k === 'merk') SK.merk = e.target.checked;
  else if (k === 'platz') SK.platz = e.target.value;
  else SK.aus = e.target.checked ? SK.aus.filter(i => i !== +k) : [...SK.aus, +k];
  try { localStorage.setItem(SK_LS, JSON.stringify({ ...JSON.parse(localStorage.getItem(SK_LS) || '{}'), [skPf().paket ? 'merkP' : 'merk']: SK.merk, platz: SK.platz })); } catch (_) {}
  skZeig(false);
});
document.addEventListener('keydown', e => { if (e.key === 'Escape' && SK) skZu(); });
