/* Drucken (A4) für Lernpfade und Aufgabenpakete. Drei Fassungen für Lernpfade (Johannes, 25.12.2026):
     skriptum    Erklärungen gekürzt, Merkboxen, Standbilder der Animationen, Übungsangaben (nicht durchgerechnet)
     mitschrift  wie ein Heft: Fragen und Beispielangaben mit Platz zum Ausfüllen, Merksätze, Übungsangaben
     blatt       nur die Übungsangaben mit Platz
   Alles entsteht beim Drucken aus dem aktuellen Text des Lernpfads, es gibt keine zweite Fassung zum Pflegen.
   tools/skript_kurz.js nennt nur Stellen, die im Skriptum wegbleiben (SK_KURZ), und die Standbilder (SK_FOTO).
   Nummern wie am Bildschirm (Lernpfad.Schritt.Aufgabe). Kurz-Checks (praes:false) nur auf Wunsch.
   Wird von tools/build_physik.py am Ende der Seite eingesetzt (wie a11y.js) und gilt damit auch für mathe.html.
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
  return pf.schritte.some(s => skAufg(s).length) ? `<button${cls ? ` class="${cls}"` : ''} data-act="skAuf" data-v="${esc(pf.id)}" title="${pf.paket ? 'Angaben mit Platz zum Rechnen' : 'Skriptum, Mitschrift oder Aufgabenblatt'} ausdrucken oder als PDF speichern">Skriptum drucken</button>` : '';
}

/* Platz in mm je Aufgabenart (Stufe „normal“). Jede Aufgabe bekommt mindestens ein kleines Notizfeld
   (Johannes, 23.12.: Auch bei Lückentexten will man etwas dazuschreiben). */
const SK_NOTIZ = 15;
function skMm(t) {
  if (t.gerade) return 0; /* gezeichnet wird im Diagramm */
  if (t.platz) return t.platz; /* mm, wenn eine Aufgabe mehr Rechenplatz braucht als üblich */
  if (t.typ === 'luecke' || t.typ === 'einordnen' || t.typ === 'klick' || skNurSchirm(t)) return SK_NOTIZ;
  if (t.typ === 'tabelle') return (t.tab || []).flat().some(c => /^\?T:.*\[\[→/.test(c)) ? 30 : 20; /* mit Spaltenvektoren rechnen braucht mehr Höhe */
  /* Verständnisfragen in Physik brauchen nur Platz für Notizen, außer alle Antworten sind Zahlen */
  if (t.typ === 'mc') return window.LZFACH === 'Mathematik' || t.opts.every(o => /\d/.test(o) && o.length < 20) ? 20 : SK_NOTIZ;
  if (t.typ === 'zuord') return window.LZFACH === 'Mathematik' ? 20 : SK_NOTIZ;
  return 30;
}
/* Im Skriptum ist „normal“ knapper, damit es nicht zu lang wird */
const skF = () => ({ kein: 0, normal: SK.art === 'skriptum' ? .7 : 1, viel: 1.8 })[SK.platz] ?? 1;
function skPlatz(t, basis) {
  const mm = Math.round((basis || skMm(t)) * skF() / 5) * 5;
  return mm ? `<div class="sk-platz" style="min-height:${mm}mm"></div>` : '';
}
const skDu = h => h.replace(/<div class="small"><i>Zeichnen Sie[^<]*<\/i><\/div>/g, '').replace(/Kreuzen Sie/g, 'Kreuze').replace(/Markieren Sie/g, 'Markiere').replace(/Tragen Sie/g, 'Trag').replace(/Schreiben Sie/g, 'Schreib').replace(/Ordnen Sie/g, 'Ordne');
/* Interaktive Sekante/Tangente: geht am Papier nicht */
const skNurSchirm = t => !!t.graph?.sekante && !t.papier; /* papier: eigener Angabetext fürs Papier, ohne das Diagramm zum Verschieben */
function skZuord(t, I) {
  const R = zuordR(t);
  return `<div>${tT(t, I)}</div>${graphHTML(t, I)}${t.graph ? '' : '<div class="sk-tab">'}<div class="sk-zu"><div>${t.paare.map(p => `<p><span class="sk-kr sk-bst"></span> ${tpl(p[0], I.vals, {})}</p>`).join('')}</div>${t.bilder || (t.fest && R.every(x => /^Graph [A-D]$/.test(x))) ? '' : `<div>${I.zorder.map((o, j) => `<p><b>${G8[j]}</b>${typeof zEq === 'function' && zEq(R[o]) ? ' = ' : '&ensp;'}${tpl(R[o], I.vals, {})}</p>`).join('')}</div>`}</div>${t.graph ? '' : skPlatz(t) + '</div>'}`;
}
/* MC: Rechenplatz neben den Antworten; ohne Rechenplatz kurze Antworten in zwei Spalten. Spart viel Papier. */
function skMc(t, I) {
  const o = I.order.map((k, j) => `<li><span class="sk-kr" aria-hidden="true"></span><span>${rT(tpl(t.opts[k], I.vals, {}))}</span></li>`);
  const pl = t.graph ? '' : skPlatz(t);
  const lang = Math.max(...t.opts.map(x => tplRaw(x, I.vals, {}).replace(/\[\[|\]\]/g, '').length));
  /* Vektoren und Brüche als Antworten nebeneinander: untereinander sind sie doppelt so hoch */
  /* Vektoren mit drei Koordinaten sind am Papier nur so breit wie ihre längste Koordinate */
  const breit = Math.max(...t.opts.map(x => tplRaw(x, I.vals, {}).replace(/\[\[vek ([^;\]]*);([^;\]]*);([^;\]]*)\]\]/g, (m, p, q, r) => '(' + [p, q, r].map(z => z.trim()).sort((u, v) => v.length - u.length)[0] + ')').replace(/\[\[|\]\]/g, '').length));
  if (breit <= 34 && t.opts.filter(x => /\[\[(vek |[^\[\]]*\|)/.test(x)).length >= (breit <= 12 ? 2 : 3)) return `<div>${tT(t, I)}</div>${graphHTML(t, I)}${isMulti(t) ? `<div class="sk-hin">Kreuze die ${t.n} zutreffenden Antworten an.</div>` : ''}<ul class="sk-mc sk-reihe">${o.join('')}</ul>${skPlatz(t, t.platz || 30)}`;
  return `<div>${tT(t, I)}</div>${graphHTML(t, I)}${isMulti(t) ? `<div class="sk-hin">Kreuze die ${t.n} zutreffenden Antworten an.</div>` : ''}${pl ? `<div class="sk-tab${t.opts.filter(x => tplRaw(x, I.vals, {}).length > 74).length > 2 ? ' sk-unten' : ''}">` : ''}<ul class="sk-mc${lang <= 34 && !t.graph && !pl ? ' sk-2' : ''}">${o.join('')}</ul>${pl ? pl + '</div>' : ''}`;
}
/* Hinweise zum Eintippen und Anklicken passen nicht aufs Papier */
const skAng = h => h.replace(/ ?Gib (bei Rechnungen )?nur die Zahl(en)? ein\./g, '').replace(/ ?(Du kannst|Gib) Brüche mit \/ (eingeben|ein)(, zum Beispiel [^.<]*)?\./g, '')
  .replace(/als (Dezimalzahl|Bruch) ein\./g, 'als $1 an.').replace(/\bKlick auf (die|den|das) /g, 'Markiere $1 ');
const skTipp = / ?(?:Hochzahlen tippst du mit \^[^.]*\.|x² schreibst du als x\^2\.|Online kannst du Brüche als [^.]*\.)/g;
function skFrage(t, I) {
  prep(t);
  if (t.typ === 'teile') return `<div>${tT(t, I).replace(skTipp, '')}</div>${graphHTML(t, I)}${t.teile.map((x, j) => `<div class="sk-teil"><b class="sk-tb">${L8[j]})</b><div>${skFrage(x, I.parts[j])}</div></div>`).join('')}`;
  /* Tabelle ohne Diagramm: Platz daneben statt darunter */
  if (t.typ === 'tabelle' && !t.graph) return `<div>${tT(t, I).replace(skTipp, '')}</div>${t.bild && typeof bildTaskHTML === 'function' ? bildTaskHTML(t.bild) : ''}<div class="sk-tab">${tbTab(t, I, c => /^\?I:/.test(c) || /^\?[ST]:/.test(c) && c.length > 13 && !/§.{1,5}$/.test(c) ? `<div class="leer lt${/\?T:[^§]*§\[\[[^\]]*\|/.test(t.tab.flat().join(' ')) ? ' lb' : ''}"></div>` : '<div class="leer"></div>')}${skPlatz(t)}</div>`;
  /* Einordnen: Zahlen in Kärtchen, Tabelle zum Hineinschreiben, daneben nur ein schmales Notizfeld */
  if (t.typ === 'einordnen') return `<div>${tT(t, I)}</div>${graphHTML(t, I)}${einKarten(t, I)}<div class="sk-hin">${skDu(einPaperT(t))}</div><div class="sk-tab sk-ein"><div>${einSpalten(t, '22mm')}</div>${skPlatz(t)}</div>`;
  const h = t.typ === 'mc' ? skMc(t, I) : t.typ === 'zuord' ? skZuord(t, I) : t.typ === 'luecke' ? `<div>${rT(esc(lkPaper(t, I))).replace(/\n/g, '<br>')}</div><div class="sk-hin">Unterstreiche jeweils das Richtige.</div>${graphHTML(t, I)}` : skDu(paperQ0(t, I));
  const zahl = !isCh(t) && !isOffen(t) && !['luecke', 'tabelle', 'klick', 'einordnen', 'zuord', 'mc'].includes(t.typ);
  /* Die Zeile für das Ergebnis steht rechts unten im Rechenfeld: spart je Aufgabe fast einen Zentimeter Papier (Johannes, 29.12.) */
  const pl = (t.typ === 'mc' || t.typ === 'zuord') && !t.graph ? '' : skPlatz(t), erg = zahl ? '<div class="sk-erg">Ergebnis: <span></span></div>' : '';
  return h + (pl && erg ? pl.replace(/<\/div>$/, erg + '</div>') : pl + erg);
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
/* ---------- Erklärungen (Skriptum und Mitschrift) ---------- */
const skWicht = s => /wichtigste/i.test(s.titel || '');
const skAbs = x => String(x || '').split(/\n{2,}/).filter(b => b.trim());
const skIstMerk = b => b.split('\n').every(l => /^\s*>/.test(l));
const skHatMerk = pf => pf.schritte.some(s => s.typ === 'text' && !skWicht(s) && skAbs(s.text).some(skIstMerk));
/* Text eines Schritts ohne die Stellen aus SK_KURZ: 'Text' = weglassen, ['alt','neu'] = ersetzen, '¶Anfang' = Absatz, der so beginnt, weglassen.
   Findet sich eine Stelle nicht mehr (Lernpfad geändert), bleibt der Text des Lernpfads stehen; der Build meldet es (tools/skript_pruef.js). */
function skKurz(pf, s) {
  let x = String(s.text || '');
  for (const k of SK_KURZ[pf.vorlage || pf.id] || []) {
    if (typeof k === 'string' && k[0] === '¶') x = x.split(/\n{2,}/).filter(b => !b.startsWith(k.slice(1))).join('\n\n');
    else { const [alt, neu] = Array.isArray(k) ? k : [k, '']; x = x.split(alt).join(neu); }
  }
  return x.replace(/ +\n/g, '\n').trim();
}
const skBeweglich = s => /\[\[Animation /i.test(s.text || '') || (s.graphs || []).some(g => g && g.sekante);
const skProbier = /^\*\*Probier (es|sie)[^*]*\*\*/;
/* Absätze fürs Papier: ohne Klick-Marken, ohne Aufforderungen zum Ausprobieren am Bildschirm */
function skPapier(pf, s) {
  const bew = skBeweglich(s);
  return skAbs(skKurz(pf, s)).filter(b => !/^\s*\[\[Schreibfläche\]\]\s*$/i.test(b) && !(bew && skProbier.test(b)))
    .map(b => b.replace(/^\*\*Probier es aus:\*\*/, '**Beispiel:**'));
}
/* Diagramme: rich() hängt nicht erwähnte Grafiken unten an. Grafiken aus weggelassenen Absätzen dürfen dort nicht auftauchen. */
function skRich(bl, s, rest) {
  const x = bl.join('\n\n'), im = t => new Set([...String(t).matchAll(/\[\[Grafik\s*(\d+)\]\]/gi)].map(m => +m[1] - 1)), da = im(x), orig = im(s.text);
  const G = (s.graphs || []).map((g, i) => g && (da.has(i) || (rest && !orig.has(i))) ? { ...g, unter: [skOhneBed(g.unter), g.sekante ? '**▶ In Lumo zum Verschieben**' : ''].filter(Boolean).join(' ') } : null);
  /* Antworten zum Aufdecken: im Skriptum offen, in der Mitschrift ein leeres Feld */
  return rich(x, G).replace(/<details class="aufd"><summary>.*?<\/summary>([\s\S]*?)<\/details>/g, SK.art === 'mitschrift' ? '<span class="sk-aufd"></span>' : '$1').replace(/<button[^>]*class="link pflink"[^>]*>(.*?)([ \u00a0]→)?<\/button>/g, '<b>$1</b>').replace(/Lernpfad(en)? <b>Lernpfad /g, 'Lernpfad$1 <b>')
    .replace(/<(t[hd])([^>]*)>([^<]{1,8})<\/\1>/g, (m, a, b, c) => `<${a}${b}>${c.replace(/ /g, '\u00a0')}</${a}>`) /* „k < 1“ bricht nicht um */
    .replace(/class="pgraph graph bild" data-bild="([^"]+)"/g, (m, n) => BILDER[n]?.dneben ? m.replace('pgraph', 'pgraph gneben') : m); /* dneben: Zeichnung nur im Druck am rechten Rand, die Rechnung daneben */
}
/* Bildtexte ohne Bedienungshinweise (Zieh …, Drück …) */
const SK_BEDIENUNG = /^(\*\*)?(Klick|Drück|Gib|Verändere|Stell|Schalte|Zieh|Nimm|Fahr|Wähl|Probier|Vergleiche|Ändere|Schieb|Tippe|Zeichne|Verbinde|Beobachte|Leg|Mit den? Regler|Mit dem Knopf|Probierfeld|Oben die Personen)|\?$|Regler|Knopf|Knöpfe|\bdrück|\bzieh/;
const skOhneBed = x => String(x || '').split(/(?<=[.!?:])\s+(?=[A-ZÄÖÜ„*])/).filter(y => !SK_BEDIENUNG.test(y)).join(' ');
const SK_FEHLER = /^\*\*Typische[rn]? Fehler[^*]*\*\*:?\s*/i;
function skErkl(pf, s, nr) {
  let bl = skPapier(pf, s).filter(b => !/^\s*\[\[Klick\]\]\s*$/i.test(b)), ti = s.titel || STEPTYP[s.typ];
  if (skWicht(s) && skHatMerk(pf)) {
    bl = bl.filter(b => SK_FEHLER.test(b));
    if (bl.length) { ti = 'Typische Fehler'; bl = bl.map(b => b.replace(SK_FEHLER, '').replace(/^[a-zäöü]/, c => c.toUpperCase())); }
  }
  if (s.typ === 'video') bl.unshift('▶ Video in Lumo: ' + nr);
  return bl.length || (s.graphs || []).length && !skWicht(s) ? `<section class="sk-e${/^v-m4-(ex-(halbwert|log|zeit|linexp)|wf-(grund|allg)|tupel|pfeile|rechnen|normal|param|lage|nvform|formen|lgs)$/.test(pf.id) || /^(Allgemein|Zweiter Weg|Für Interessierte)/.test(ti) ? ' sk-neu' : ''}${/^(Der Rechner liefert einen negativen Winkel|Zwei Lösungen beim Cosinus|Der Beweis$)/.test(ti) ? ' sk-neu sk-ganz' : ''}"><h2><b>${nr}</b> ${esc(ti)}</h2>${skRich(bl, s, !skWicht(s))}</section>` : '';
}
/* Mitschrift: die Frage bis zur ersten Klick-Stelle mit Platz zum Ausfüllen, dann die Merksätze */
function skHeft(pf, s, nr) {
  if (skWicht(s) && skHatMerk(pf)) return '';
  const bl = skPapier(pf, s), k = bl.findIndex(b => /^\s*\[\[Klick\]\]\s*$/i.test(b)), merk = bl.filter(skIstMerk);
  const vor = k > 0 ? bl.slice(0, k).filter(b => !skIstMerk(b) && !/^\s*\[\[Animation /i.test(b)) : [];
  /* „Zur Erinnerung:“ vor der Merkbox nicht über das Schreibfeld setzen; Sätze über ein Bild, das hier fehlt, weglassen */
  while (vor.length && /:\s*$/.test(vor[vor.length - 1]) && !vor[vor.length - 1].includes('?')) vor.pop();
  if (skBeweglich(s)) vor.forEach((b, i) => { vor[i] = b.replace(/ ?Im Bild (oben|unten|siehst)[^.?!]*\. ?/g, '').trim(); });
  const frage = vor.some(b => b.includes('?'));
  if (!merk.length && (!vor.length || !frage)) return '';
  return `<section class="sk-e"><h2><b>${nr}</b> ${(typeof stTi === 'function' ? stTi : esc)(s.titel || STEPTYP[s.typ])}</h2>${vor.length ? skRich(vor, s, true) + (frage ? skPlatz(null, 30) : '') : ''}${merk.length ? skRich(merk, s, !vor.length) : ''}</section>`;
}
/* ---------- Standbilder der Animationen ---------- */
const SK_BILD = {};
function skFoto(n) {
  if (SK_BILD[n]) return SK_BILD[n];
  const a = ANIM[n], f = SK_FOTO[n] || {};
  if (!a || f.weg) return SK_BILD[n] = Promise.resolve('');
  /* auch: zweites Standbild derselben Animation mit eigenen Einstellungen, zum Beispiel minus nach plus */
  return SK_BILD[n] = skFoto1(n, a, f).then(async h => f.auch ? h + await skFoto1(n, a, f.auch) : h);
}
function skFoto1(n, a, f) {
  return (async () => {
    const box = document.createElement('div'); box.className = 'anim-box sk-foto0'; $('#skript').appendChild(box);
    /* fester Zufall und „weniger Bewegung“: Das Bild ist sofort fertig und bei jedem Ausdruck gleich */
    const rnd = Math.random, mm = window.matchMedia; let z = 20261225, i = 0;
    Math.random = () => f.z && i < f.z.length ? f.z[i++] : (z = (z * 1664525 + 1013904223) >>> 0) / 4294967296;
    window.matchMedia = q => /reduced-motion/.test(q) ? { matches: true, addEventListener() {}, removeEventListener() {} } : mm.call(window, q);
    try {
      a.init(box);
      [].concat(f.k || []).forEach(k => { const B = [...box.querySelectorAll('button')], x = b => b.textContent.replace(/\s/g, ' '), b = B.find(b => x(b) === k) || B.find(b => x(b).includes(k)); if (b) b.click(); });
      (f.sl || []).forEach((v, j) => { const e = box.querySelectorAll('input[type=range]')[j]; if (v != null && e) { e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); } });
      if (f.zeit != null) box.querySelectorAll('.par-g').forEach(e => e._phZeit && e._phZeit(f.zeit));
      Math.random = rnd; window.matchMedia = mm;
      await new Promise(r => setTimeout(r, f.ms || 150));
      return [...box.querySelectorAll('canvas,svg')].filter(e => !e.closest('.anim-ctl,button') && !e.parentElement.closest('svg') && e.getBoundingClientRect().width > 120)
        .map(e => { if (f.ohne) e.querySelectorAll('text').forEach(x => { if (x.textContent.trim() === f.ohne) x.remove(); }); return e; })
        .map(e => e.tagName === 'CANVAS' ? `<img alt="${esc(e.getAttribute('aria-label') || '')}" src="${e.toDataURL('image/png')}">` : e.outerHTML).join('');
    } catch (e) { console.warn('Standbild', n, e); return ''; } finally { Math.random = rnd; window.matchMedia = mm; box.remove(); }
  })();
}
/* Bildtext: was das Bild zeigt, ohne Bedienungshinweise */
const skBildText = n => SK_FOTO[n]?.t ?? skOhneBed(ANIM[n].unter);
/* Animationen im Blatt durch ihr Standbild ersetzen; Pfeil und Nummer sagen, wo die Animation in Lumo ist */
async function skBilder(b) {
  await Promise.all([...b.querySelectorAll('.anim[data-anim]')].map(async el => {
    const n = el.dataset.anim, tx = SK_FOTO[n]?.tx, h = tx || SK_FOTO[n]?.nurHinweis ? '' : await skFoto(n); if (!el.isConnected) return;
    const nr = el.closest('section')?.querySelector('h2 b')?.textContent || '';
    const f = document.createElement('figure'); f.className = 'sk-foto' + (h ? '' : ' leer') + (SK_FOTO[n]?.neben ? ' neben' : ''); f.dataset.n = n; /* neben: Bild rechts, der folgende Text links */
    f.innerHTML = h + `<figcaption>${tx ? umbrH(richInline(tx)) + ' ' : h ? umbrH(richInline(skBildText(n))) + ' ' : ''}<b>▶ Animation in Lumo${nr ? ': ' + nr : ''}</b></figcaption>`; el.replaceWith(f);
    for (let k = SK_FOTO[n]?.vor || 0, v; k-- && (v = f.previousElementSibling)?.matches('p');) v.before(f); /* vor: so viele Absätze davor stehen auch neben dem Bild */
  }));
}
/* Ergebnisse ganz knapp, für Lehrkräfte */
function skErg(t, I) {
  if (t.erg) return t.erg; /* eigener Text für die Ergebnisliste, z. B. ≈ 13,3 h statt 40/3 */
  const br = /^(\d+)\/(\d+)$/.exec(t.f || '');
  if (br) return `[[${br[1]} | ${br[2]}]]`; /* Bruch als Lösung nicht gerundet drucken (4/9 ist nicht 0,444) */
  if (t.std === '%' && /^-?\d+(\.\d+)?$/.test(t.f || '')) return String(+(t.f * 100).toFixed(6)).replace('.', ',').replace('-', '−') + ' %'; /* gefragt ist „wie viel Prozent“ */
  if (!t.u && !t.typ && /^-?\d+(\.\d+)?$/.test(t.f || '')) return t.f.replace('.', ',').replace('-', '−') + (t.eh ? '\u00a0' + t.eh : ''); /* so genau drucken, wie die Aufgabe es verlangt */
  const e = kSol(t, I).e;
  if (t.typ === 'mc') return (e.match(/^[a-h]\)(, [a-h]\))*/) || [e])[0];
  /* Felder untereinander: nur die Ergebnisse mit Einheit, die Beschriftung steht ohnehin bei der Aufgabe */
  if (t.typ === 'tabelle' && t.formel && t.tab.every(r => r.length < 4 && /^\?/.test(r[1]))) /* skErgebnisse setzt die Formeln */ return t.tab.map(r => (String(tbShow(r[1], I)).replace(/^-(?=\d)/, '−') + (/^(°|%|€|[A-Za-z²³/]+)/.test(r[2] || '') && !/^mal/.test(r[2]) ? (r[2] === '°' ? '' : '\u00a0') + r[2] : ''))).join('; ');
  if (t.typ === 'tabelle' && t.spalten) return t.tab[0].slice(1).map((c, j) => `${t.tab[0][0]} = ${tbShow(c, I)}: ` + t.tab.slice(1).map(r => tbShow(r[j + 1], I)).join(', ')).join('; ');
  if (t.typ === 'tabelle' && !t.formel) return tbCells(t).map(([i, j]) => String(tbShow(t.tab[i][j], I)).replace(/^-(?=\d)/, '−')).join('; ');
  if (t.typ === 'zuord') return [...e.matchAll(t.vor ? /(?:^|[\s>])([A-H]) (?=ist |hat )/g : /→ ([A-H])/g)].map((m, i) => (i + 1) + '. ' + m[1]).join(', ') || e;
  return e;
}
function skErgebnisse(pf, L) {
  const z = L.flatMap(({ t, I, n }) => t.typ === 'teile' ? t.teile.map((x, k) => [n + ' ' + L8[k], skErg(x, I.parts[k])]) : [[n, skErg(t, I)]]);
  return z.length ? `<section class="sk-lsg"><h2>Ergebnisse zum Vergleichen</h2><p>${z.map(e => `<span><b>${e[0]}</b> ${rT(esc(e[1]))}</span>`).join(' ')}</p></section>` : '';
}
/* Quellen: bei der Aufgabe nur ein kurzes Stichwort, der volle Nachweis (CC BY 4.0: Rechteinhaber, Lizenz, Änderung) gesammelt am Schluss */
const SK_BMB = /\.? *Datenquelle: Bundesministerium für Bildung, CC BY 4\.0\.?$/;
const skQKurz = q => !SK_BMB.test(q) ? 'Quelle am Ende' : (/^(Nach|Idee)/.test(q) ? 'nach ' : 'aus ') + (/Kompensationsprüfung/.test(q) ? 'der Kompensationsprüfung' : /aus dem Aufgabenpool/.test(q) ? 'dem Aufgabenpool' : 'der Reifeprüfung') + ' (BMB)';
function skQuellen(L) {
  const M = new Map();
  for (const { t, n } of L) if (t.quelle) {
    const k = SK_BMB.test(t.quelle) ? t.quelle.replace(SK_BMB, '').replace(/^(Idee nach|Nach)( einer)? Aufgabe(n)? (der|aus der|aus dem) /, 'nach ').replace(/^Aufgabe (der|aus der|aus dem) /, '').replace('schriftlichen ', '').replace(' Mathematik AHS', '') : t.quelle;
    M.set(k, [...(M.get(k) || []), n]);
  }
  if (!M.size) return '';
  const bmb = L.some(({ t }) => SK_BMB.test(t.quelle || ''));
  return `<section class="sk-lsg sk-quellen"><h2>Quellen</h2><p>${[...M].map(([k, n]) => `<span><b>${n.join(', ')}</b> ${esc(k)}</span>`).join(' ')}</p>${bmb ? '<p>Mathematik AHS. Datenquelle: Bundesministerium für Bildung, Lizenz CC BY 4.0 (creativecommons.org/licenses/by/4.0/deed.de)</p>' : ''}</section>`;
}
const SK_ART = { skriptum: ['Skriptum', 'Erklärungen, Bilder, Merksätze und Übungen'], mitschrift: ['Mitschrift', 'wie im Heft: Fragen zum Ausfüllen, Merksätze und Übungen'], blatt: ['Aufgabenblatt', 'nur die Übungen'] };
function skBlatt() {
  const pf = skPf(), nr = pf.paket ? '' : pfNr(pf), key = S.canTeach || !st.stud ? 'test-' + pf.klasse : st.stud.key;
  const merk = pf.paket && SK.merk ? skMerk(pf) : '', L = [], voll = SK.art === 'skriptum';
  const teile = pf.schritte.map((s, i) => {
    const sn = (nr ? nr + '.' : '') + (i + 1);
    if (s.typ !== 'aufgaben') return voll ? skErkl(pf, s, sn) : SK.art === 'mitschrift' ? skHeft(pf, s, sn) : '';
    const ts = SK.aus.includes(i) ? [] : skAufg(s);
    if (!ts.length) return '';
    const h2 = pf.paket ? '' : `<h2>${SK.art === 'blatt' ? '' : `<b>${sn}</b> `}${esc(s.titel || STEPTYP[s.typ])}</h2>`;
    const hz = ts[0].gerade && ts[1]?.gerade; /* zwei Geraden nebeneinander */
    return `<section>${ts.map((t, j) => {
      const I = inst(t, key + '|' + pf.id + '|' + t.id), n = pf.paket ? String(j + 1) : sn + '.' + (j + 1); L.push({ t, I, n });
      const q = `<div class="sk-q${t.typ === 'teile' ? ' sk-lang' : t.gerade ? ' sk-halb' : ''}"><div class="sk-kopf"><b>${n}</b> <span>${esc(t.ti)}</span>${skVars(t) && !S.canTeach ? '<i>mit deinen eigenen Zahlen</i>' : ''}${t.quelle ? `<i>${skQKurz(t.quelle)}</i>` : ''}</div>${skNurSchirm(t) ? '<div class="sk-hin">Diese Aufgabe löst du am Bildschirm: Dort lässt sich der Punkt im Diagramm verschieben.</div>' + skPlatz(t) : skAng(skFrage(t.papier ? { ...t, text: t.papier, graph: undefined } : t, I))}</div>`;
      /* Überschrift und erste Aufgabe bleiben auf einer Seite */
      if (hz && j < 2) return j ? q + '</div>' : `<div class="sk-zus">${h2}${q}`;
      return j || !h2 ? q : t.typ === 'teile' ? h2 + q : `<div class="sk-zus">${h2}${q}</div>`;
    }).join('')}</section>`;
  }).join('');
  const kurs = esc((klasseById(pf.klasse)?.name || '').replace(' (archiviert)', '')), ti = `${nr ? nr + '&ensp;' : ''}${esc(pf.titel)}`;
  return (voll ? `<div class="sk-titel sk-gross"><div><span>Skriptum · ${esc(window.LZFACH || '')} · ${kurs}</span><h1>${ti}</h1><p>Die Nummern sind dieselben wie in Lumo. Wo ▶ steht, gibt es dort eine Animation zum Ausprobieren.</p></div><div class="sk-qr" id="skQr"></div></div>`
    : `<div class="sk-titel"><h1>${ti}</h1><span>${kurs}</span><span class="sk-name">Name:</span></div>`)
    + (merk ? `<div class="sk-merk"><h2>Merksätze und Formeln</h2>${merk}</div>` : '') + (teile || '<p>Wähle oben mindestens einen Übungsteil aus.</p>') + (SK.erg && S.canTeach ? skErgebnisse(pf, L) : '') + skQuellen(L);
}
/* QR-Code zur Startseite von Lumo. Einzelne Schritte haben noch keine eigene Adresse. */
async function skQr() {
  const o = $('#skQr'); if (!o) return;
  try { const Q = await loadQR(), q = Q(0, 'M'); q.addData(new URL('./', location.href).href.replace(/[?#].*/, '')); q.make(); if (o.isConnected) o.innerHTML = q.createSvgTag({ cellSize: 3, margin: 0, scalable: true }) + '<span>Lumo öffnen</span>'; } catch (e) { o.remove(); }
}
function skLeiste() {
  const pf = skPf(), wahl = (v, l) => `<option value="${v}"${SK.platz === v ? ' selected' : ''}>${l}</option>`;
  const vars = pf.schritte.some((s, i) => !SK.aus.includes(i) && skAufg(s).some(skVars));
  return `<div class="row"><button type="button" class="link" data-act="skZu">← Zurück</button><b>${pf.paket ? 'Aufgabenpaket drucken' : 'Lernpfad drucken'}</b><span class="sp"></span><span class="small" id="skSeiten" role="status"></span><button type="button" class="pri" data-act="skDruck">Drucken oder als PDF speichern</button></div>
    ${pf.paket ? '' : `<fieldset class="sk-art"><legend class="wzt">Was möchtest du drucken?</legend>${Object.entries(SK_ART).map(([k, [n, b]]) => `<label${SK.art === k ? ' class="an"' : ''}><input type="radio" name="skart" data-sk="art" value="${k}"${SK.art === k ? ' checked' : ''}><span><b>${n}</b>${skVor() === k ? ' <i>Empfehlung deiner Lehrkraft</i>' : ''}<small>${b}</small></span></label>`).join('')}</fieldset>`}
    <div class="sk-opt">${pf.paket && skMerk(pf) ? `<label class="sk-l"><input type="checkbox" data-sk="merk"${SK.merk ? ' checked' : ''}> Merksätze und Formeln</label>` : ''}
    ${pf.schritte.map((s, i) => { const n = skAufg(s).length; return n && !pf.paket ? `<label class="sk-l"><input type="checkbox" data-sk="${i}"${SK.aus.includes(i) ? '' : ' checked'}> ${esc(s.titel || STEPTYP[s.typ])} (${n})</label>` : ''; }).join('')}
    <label class="sk-l">Platz für Rechnung und Notizen <select data-sk="platz">${wahl('kein', 'keiner, ich rechne im Heft')}${wahl('normal', 'normal')}${wahl('viel', 'viel')}</select></label>${S.canTeach ? `<label class="sk-l"><input type="checkbox" data-sk="erg"${SK.erg ? ' checked' : ''}> Ergebnisse klein am Schluss</label>` : ''}</div>
    ${vars ? `<p class="small mut">${S.canTeach ? `Einzelne Aufgaben haben für jede Person andere Zahlen. Hier stehen die Zahlen aus ${pf.paket ? 'deinem Testmodus' : 'der Präsentation'}. Wer selbst in Lumo druckt, bekommt die eigenen.` : 'Einzelne Aufgaben haben für jede Person andere Zahlen. Hier stehen deine, dieselben wie am Bildschirm.'}</p>` : ''}`;
}
/* Seitenzahl: so viele Spalten, wie der ausprobierte Umbruch braucht (nur innerhalb von skSeiten) */
const skAnz = b => { const l = b.getBoundingClientRect().left; return 1 + Math.max(0, ...[...b.querySelectorAll('.sk-lsg,section:last-of-type,section:last-of-type *')].flatMap(e => [...e.getClientRects()].map(r => Math.floor((r.left - l + 2) / ((SK_W + 20) * SK_MM))))); };
function skZaehle() {
  const b = $('#skBlatt'), o = $('#skSeiten'); if (!b || !o) return;
  const n = skSeiten(b, () => skAnz(b));
  o.textContent = `ca. ${n} ${n === 1 ? 'Seite' : 'Seiten'}${n > 1 ? `, beidseitig ${Math.ceil(n / 2)} ${n < 3 ? 'Blatt' : 'Blätter'}` : ''}`;
}
/* Zahlentabelle: rechts von der ersten Spalte stehen nur Zahlen, Brüche, Punkte oder kurze Terme, keine Wörter */
const skZahlen = R => R.length > 1 && R.slice(1).every(r => [...r.cells].slice(1).every(c => {
  const k = c.cloneNode(true); k.querySelectorAll('.wzt,.sr-only').forEach(e => e.remove());
  const x = k.textContent.trim(); return x.length <= 18 && !/[A-Za-zÄÖÜäöüß\u00ad]{4}/.test(x);
}));
/* Lange, schmale Tabellen am Papier zeilenförmig (Johannes, 29.12.: „braucht weniger Druckpapier“); am Bildschirm bleiben sie wegen des Handys, wie sie sind.
   Gedreht wird nur, wenn die Tabelle in die Breite passt und der Schritt dadurch nicht höher wird. */
function skQuer(b) {
  b.querySelectorAll('.sk-e .ptab:not(.ttab)').forEach(t => {
    const R = [...t.rows], n = R[0].cells.length, sec = t.closest('section');
    if ([...R[0].cells].slice(1).every(c => /^[[(][^\]]*;[^\]]*[\])]$/.test(c.textContent.trim()))) t.classList.add('sk-mitte'); /* Kopf mit Intervallen: Bereiche-Tabelle, alles mittig */
    if (skZahlen(R)) t.classList.add('sk-mitte'); /* Zahlentabelle: alles mittig unter dem Kopf (Johannes, 30.12.) */
    if (!sec || /^Stängel/.test(R[0].cells[0].textContent.trim())) return; /* Stängel-Blatt-Diagramm: die Form ist der Inhalt */
    if (R.length < 5 || n < 2 || n > 3 || R.some(r => r.cells.length !== n) || t.querySelector('svg,img,[colspan],[rowspan]')) return;
    const h = sec.offsetHeight, neu = t.cloneNode(false), tb = document.createElement('tbody'); neu.classList.add('sk-quer'); neu.appendChild(tb);
    for (let j = 0; j < n; j++) { const tr = document.createElement('tr'); R.forEach(r => tr.appendChild(r.cells[j].cloneNode(true))); tb.appendChild(tr); }
    t.replaceWith(neu);
    const lang = [...neu.rows].some(r => [...r.cells].some((c, i) => i && c.offsetWidth > 130)); /* Tabellen mit ganzen Sätzen bleiben */
    if (lang || neu.offsetWidth > neu.parentElement.clientWidth || sec.offsetHeight > h) neu.replaceWith(t);
  });
}
/* Seitenumbruch vorab ausprobieren: Mehrspaltensatz mit Spalten so groß wie eine bedruckte A4-Seite bricht genauso um wie der Druck.
   f(seite) bekommt eine Funktion, die zu einem Element die Seite liefert, auf der es beginnt. */
const SK_W = 180.8, SK_H = 273, SK_MM = 96 / 25.4;
function skSeiten(b, f) {
  const alt = b.style.cssText; b.style.cssText = `box-sizing:content-box;width:${SK_W}mm;height:${SK_H}mm;columns:${SK_W}mm;column-gap:20mm;column-fill:auto;padding:0;margin:0`;
  try { return f(e => { const r = e.getClientRects()[0]; return r ? Math.floor((r.left - b.getBoundingClientRect().left + 2) / ((SK_W + 20) * SK_MM)) : 0; }); } finally { b.style.cssText = alt; }
}
/* Physik: Steht rechts schon eine Animation und wandert die nächste Zeichnung deshalb darunter, kommt sie links in die Textspalte, wenn der Abschnitt dadurch kürzer wird (Johannes, 2.1.2027: „Platzmanagement optimieren“) */
function skLinks(b) {
  if (b.dataset.links || !b.querySelector('[data-bild^="ph-"]')) return; b.dataset.links = '1';
  const kurz = (e, an, aus) => { const s = e.parentElement, h = () => s.getBoundingClientRect().height, h0 = h(); an(e.classList); if (h() > h0 - 6 * SK_MM) aus(e.classList); };
  b.querySelectorAll('section.sk-e>.sk-foto.neben~.graph.gneben').forEach(g => kurz(g, c => c.replace('gneben', 'glinks'), c => c.replace('glinks', 'gneben')));
  /* kurze Merkboxen neben das Bild statt darunter, mit Tabelle nur, wenn sie dort ganz Platz hat */
  b.querySelectorAll('section.sk-e>:is(.sk-foto.neben,.graph.gneben)~.merke:not(:has(svg))').forEach(m => { kurz(m, c => c.add('sk-schmal'), c => c.remove('sk-schmal')); if ([...m.querySelectorAll('.scroll')].some(x => x.scrollWidth > x.clientWidth + 1)) m.classList.remove('sk-schmal'); });
  /* endet der Absatz vor einer Merkbox noch neben einem Bild, darf die Merkbox auf die nächste Seite, sonst wandert der ganze Abschnitt mit und das Blatt bleibt halb leer */
  const un = e => e.getBoundingClientRect().bottom;
  b.querySelectorAll('section.sk-e>:is(.sk-foto.neben,.graph.gneben)').forEach(f => { let e = f.nextElementSibling; while (e && !e.matches('.merke')) { if (e.matches('p') && e.nextElementSibling?.matches('.merke') && un(e) < un(f) - 4) e.style.breakAfter = 'auto'; e = e.nextElementSibling; } });
}
/* Ein Bild am rechten Rand und der Text links daneben bleiben auf einer Seite, aber nur, wo der Umbruch sie sonst trennt.
   Ganze Schritte werden nicht zusammengehalten: das ließ halbe Seiten leer (Johannes, 29.12.: Druckpapier sparen). */
function skHalt(b) {
  /* auch Tabellen mit kleinen Skizzen am linken Rand (skript.css) */
  const R = e => e.getBoundingClientRect(), bild = '.graph.gneben,.sk-foto.neben,.scroll:has(svg[aria-label^="Graph steigt immer schneller"])', L = [];
  b.querySelectorAll('.sk-zw').forEach(d => d.replaceWith(...d.childNodes));
  skLinks(b);
  /* Merkboxen und Aufgaben mit einem Bild am Rand als Block in der Zeile: Chromium schiebt sie sonst auf die nächste Seite, auch wenn Platz wäre */
  b.querySelectorAll('.sk-e>.merke:has(.graph),.sk-zus:has(.graph),section>.sk-q:not(.sk-lang):not(.sk-halb):has(.graph)').forEach(e => { if (e.offsetWidth > 170 * SK_MM) e.classList.add('sk-ganz'); });
  const da = new Set(); /* Text, der schon neben einem früheren Bild steht */
  b.querySelectorAll('section.sk-e:not(.sk-ganz)>:is(' + bild + ')').forEach(f => {
    let bis = f, unten = R(f).bottom, von = f; const neben = [], vor = f.previousElementSibling;
    while (bis.nextElementSibling && !bis.nextElementSibling.matches(bild) && R(bis.nextElementSibling).top < unten - 4) { neben.push(bis = bis.nextElementSibling); da.add(bis); }
    if (vor?.matches('p,.rech') && !da.has(vor)) von = vor;
    if (von.previousElementSibling?.matches('h2')) von = von.previousElementSibling;
    if (Math.max(unten, R(bis).bottom) - R(von).top < 200 * SK_MM) L.push({ f, von, bis, neben });
  });
  /* ebenso Aufgaben mit mehreren Teilen: Angabe, Bild und die Teile neben dem Bild */
  b.querySelectorAll('.sk-q.sk-lang>.graph').forEach(f => {
    if (getComputedStyle(f).float !== 'right') return;
    let bis = f; const unten = R(f).bottom, von = f.parentElement.firstElementChild, neben = [];
    while (bis.nextElementSibling && R(bis.nextElementSibling).top < unten - 4) neben.push(bis = bis.nextElementSibling);
    if (Math.max(unten, R(bis).bottom) - R(von).top < 200 * SK_MM) L.push({ f, von, bis, neben });
  });
  return skSeiten(b, seite => {
    L.forEach(({ f, von, bis, neben }) => {
      if (von.parentElement !== f.parentElement) return;
      const s = seite(f); if (s <= Math.min(seite(von), ...neben.map(seite)) && (!neben.length || seite(neben[0]) <= s)) return;
      const d = document.createElement('div'); d.className = 'sk-zus sk-ganz sk-zw'; von.before(d);
      for (let e = von, n; e; e = n) { n = e === bis ? null : e.nextElementSibling; d.append(e); }
    });
    return skAnz(b);
  });
}
/* Kein Zeilenumbruch zwischen Zahl, Malpunkt und Vektor: „t · r“ bleibt im Fließtext beisammen */
function skFest(b) {
  /* patch337: Umbrüche nicht mitten in Formeln, Punkten und Einheiten (Tabellen und Rechnungen regeln das selbst) */
  if (typeof umbr === 'function') {
    const w = document.createTreeWalker(b, NodeFilter.SHOW_TEXT, { acceptNode: n => n.parentElement.closest('table,svg,.rech,script,style') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT }), T = [];
    while (w.nextNode()) T.push(w.currentNode);
    T.forEach(n => { const x = umbr(n.data); if (x !== n.data) n.data = x; });
  }
  /* kurzer Schluss nach Bruch oder Binomialkoeffizient („= −8.“) bleibt in derselben Zeile */
  b.querySelectorAll('.frac,.binom:not(.vek)').forEach(e => {
    const n = e.nextSibling, m = n?.nodeType === 3 && !e.closest('table,.rech,svg,.sk-fest') && n.data.match(/^\u00a0[=≈<>≤≥·+−]\u00a0\S{1,12}/); if (!m) return;
    const f = document.createElement('span'); f.className = 'sk-fest'; e.before(f); f.append(e, m[0]); n.data = n.data.slice(m[0].length);
  });
  b.querySelectorAll('.binom.vek,.vpf').forEach(e => {
    const v = e.previousSibling, m = v?.nodeType === 3 && v.data.match(/(?:[^\s(]*[ \u00a0])?[·+−=∥⊥][ \u00a0]$/); if (!m) return;
    const f = document.createElement('span'); f.className = 'sk-fest'; f.textContent = m[0]; v.data = v.data.slice(0, m.index); e.before(f); f.append(e);
  });
}
/* Teilaufgabe zum Ankreuzen neben einem Bild: Stehen lange Antworten in der schmalen Spalte, wird sie sehr hoch und unter dem Bild
   bleibt es leer. Dann beginnt der Teil erst unter dem Bild und bekommt die ganze Breite, wenn die Aufgabe dadurch kürzer wird
   (Johannes, 30.12.: „Platzaufteilung problematisch“). */
function skUnter(b) {
  b.querySelectorAll('.sk-q.sk-lang:has(>.graph)>.sk-teil:has(.sk-mc)').forEach(e => {
    const q = e.parentElement, f = q.querySelector(':scope>.graph'), h = q.offsetHeight;
    if (getComputedStyle(f).float !== 'right' || e.getBoundingClientRect().top >= f.getBoundingClientRect().bottom) return;
    e.classList.add('sk-unterm'); if (q.offsetHeight > h - 3 * SK_MM) e.classList.remove('sk-unterm');
  });
}
/* Zeichen, die es in der fetten Bildschrift nicht gibt (∈, ∥, ℝ …), verstärkt der Browser künstlich. Manche PDF-Betrachter füllen sie dann ganz aus (Johannes, 01.01.2027, 20:40). In Zeichnungen daher normal statt fett. */
function skSymbole(b) {
  const Z = /([⁰⁺⁻₊ₙₛℂℕℚℝℤ⇆⇒∈∉∛∥∪∩⊂⊥⋅⋮⋯✓✕✗]+)/, w = document.createTreeWalker(b, NodeFilter.SHOW_TEXT, { acceptNode: n => Z.test(n.data) && n.parentElement.closest('svg text') ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT }), T = [];
  while (w.nextNode()) T.push(w.currentNode);
  T.forEach(n => {
    if (+getComputedStyle(n.parentElement).fontWeight < 600) return;
    n.replaceWith(...n.data.split(Z).filter(x => x).map(x => { if (!Z.test(x)) return x; const t = document.createElementNS('http://www.w3.org/2000/svg', 'tspan'); t.setAttribute('font-weight', '400'); t.textContent = x; return t; }));
  });
}
/* Zeichnungen, die sich in Lumo beim Anklicken bewegen, bekommen ein ▶ in der Ecke (erklärt unter dem Titel); ohne eigene Zeile, damit sich die Seiten nicht verschieben */
function skKlick(b) {
  if (typeof KLICK === 'undefined') return;
  b.querySelectorAll('.graph.bild[data-bild],.graph[data-klg]').forEach(e => { const n = e.dataset.klg || BILDER[e.dataset.bild]?.kl; if (n && KLICK[n] && !e.querySelector('.sk-kl')) e.insertAdjacentHTML('beforeend', '<span class="sk-kl">▶</span>'); });
}
/* Etwas kleinere Bilder und Abstände, aber nur, wenn dadurch eine ganze Seite wegfällt */
const SK_ENG = ['', 'sk-eng1', 'sk-eng2', 'sk-eng3'];
function skPasst(b) {
  const setz = k => { b.classList.remove(...SK_ENG.slice(1)); if (k) b.classList.add(k); return skHalt(b); };
  let best = '', n = setz('');
  if (SK.art === 'skriptum') for (const k of SK_ENG.slice(1)) { const m = setz(k); if (m < n) { n = m; best = k; } }
  if (best !== SK_ENG[SK_ENG.length - 1] || SK.art !== 'skriptum') setz(best);
}
/* Seitenausgleich (Johannes, 30.12.: „Das Platzmanagement ist in den Skripten noch nicht ideal“).
   1. Passt der nächste Block knapp nicht mehr auf eine Seite, werden dort Schreibflächen, Bilder und Abstände etwas kleiner,
      notfalls das ganze Skriptum um 4 %. Das geschieht nur, wenn dadurch eine ganze Seite wegfällt.
   2. Was am Seitenende trotzdem frei bleibt, bekommen die Schreibflächen dieser Seite.
   Feste Zahl von Versuchen statt einer Zeitgrenze: Alle bekommen dieselben Seiten. */
function skAusgleich(b) {
  /* am Elternelement, weil die Messung die Stile des Blatts ersetzt */
  const zoom = z => b.parentElement.style.setProperty('--skz', z);
  zoom(1); if (SK.art === 'mitschrift') return;
  const basis = SK_ENG.find(k => k && b.classList.contains(k)) || '', T0 = performance.now(); let laeufe = 0;
  const C = [...b.querySelectorAll('section>*,.sk-zus>*,.sk-teil')].filter(e => !e.matches('.sk-zw')), S = [...b.querySelectorAll('section')];
  const G = [...b.querySelectorAll('.sk-platz')].map(e => ({ e, h: parseFloat(e.style.minHeight) || 0, min: e.querySelector('.sk-erg') ? 15 : 10 })).filter(g => g.h), F = [...b.querySelectorAll('.graph,.sk-foto')];
  const mess = () => { laeufe++; const n = skHalt(b); return skSeiten(b, seite => { const f = F.map(seite); return { n, v: C.map(seite), g: G.map(g => seite(g.e)), f, t: F.filter((e, i) => e.nextElementSibling && seite(e.nextElementSibling) < f[i]).length }; }); };
  const frei = (p, m) => skSeiten(b, () => { const B = b.getBoundingClientRect(), P = (SK_W + 20) * SK_MM; let u = 0; C.forEach(e => { for (const r of e.getClientRects()) if (r.height && Math.floor((r.left - B.left + 2) / P) === p) u = Math.max(u, r.bottom - B.top); }); return SK_H - u / SK_MM; });
  /* Stufen für eine Seite: 1 Schreibflächen (zum Rechnen mindestens drei Kästchen hoch), 2 Bilder und Schreibflächen neben Antworten, 3 Abstände, 4 von allem etwas mehr */
  const setz = (L, st) => {
    L.G.forEach(g => { g.e.style.minHeight = (st ? Math.max(Math.min(g.min, g.h), g.h - (st > 3 ? 10 : 5)) : g.h) + 'mm'; g.e.classList.toggle('sk-schmal', st > 1); });
    L.F.forEach(f => st > 1 ? f.style.setProperty('--skb', [.93, .86, .8][st - 2]) : f.style.removeProperty('--skb'));
    L.S.forEach(s => s.classList.toggle('sk-knapp', st > 2));
  };
  const leer = { G, F, S };
  const lauf = () => {
    let m = mess(); const akt = [], bis = laeufe + 34, t0 = m.t; /* t: Bilder, die erst auf der Seite nach ihrem Text stehen; davon darf keines dazukommen */
    for (let p = 0; p < m.n - 1 && laeufe < bis; p++) {
      let st = 0, L0 = null;
      for (;;) {
        const i = m.v.indexOf(p + 1); if (i < 0) break;
        const e0 = C[i], L = { G: G.filter((g, i) => m.g[i] === p || e0.contains(g.e)), F: F.filter((f, i) => m.f[i] === p || e0.contains(f)), S: S.filter(s => C.some((c, i) => m.v[i] === p && s.contains(c)) || s.contains(e0)) };
        if (e0.getBoundingClientRect().height / SK_MM - frei(p, m) > 45) break; /* aussichtslos */
        let ok = null;
        for (const k of [4, 3, 2, 1]) { if (k < Math.max(1, st)) break; setz(L, k); const x = mess(); if (x.v[i] > p || x.t > t0) break; ok = x; st = k; }
        if (!ok) { setz(L, 0); if (L0) setz(L0, L0.st); break; }
        setz(L, st); m = ok; L0 = { ...L, p, st };
      }
      if (L0) akt.push(L0);
      m = mess();
    }
    return { n: m.n, akt };
  };
  /* Physik: auch dann nachrücken lassen, wenn keine ganze Seite wegfällt, sonst bleibt vor großen Bildern ein halbes Blatt leer (Johannes, 30.12.: „Platzeinteilung optimieren“) */
  const voll = window.LZFACH === 'Physik', lage = x => voll ? x.v.reduce((a, c) => a + c, 0) : 0;
  const alt = mess().n; let r = { n: alt, akt: [], z: 1 };
  if (alt > 1) {
    let summe = 0; { const m = mess(); for (let p = 0; p < m.n; p++) summe += SK_H - frei(p, m); }
    if (basis) b.classList.remove(basis);
    for (const z of [1, .96]) {
      if (summe * z * .9 > (alt - 1) * SK_H) continue; /* so viel Platz ist auf den Seiten gar nicht frei */
      zoom(z); r = { ...lauf(), z }; if (r.n < alt || (z === 1 && (basis || voll) && r.n === alt)) break;
      setz(leer, 0); r = { n: alt, akt: [], z: 1 }; zoom(1);
    }
    if (!r.akt.length && r.z === 1 && basis) b.classList.add(basis);
    /* Verkleinert bleibt nur, was wirklich nötig ist */
    const m1 = mess(), t1 = m1.t, l1 = lage(m1);
    for (const L of [...r.akt].reverse()) for (let k = 0; k < L.st; k++) { setz(L, k); const x = mess(); if (x.n <= r.n && x.t <= t1 && lage(x) <= l1) { L.st = k; break; } setz(L, L.st); }
  }
  /* freien Rest einer Seite auf ihre Schreibflächen über die ganze Breite verteilen, höchstens doppelte Höhe */
  const m = mess(), breit = G.map((g, i) => ({ g, p: m.g[i] })).filter(x => x.g.e.offsetWidth > 100 * SK_MM), Z = [];
  for (let p = 0; p < m.n - 1; p++) {
    const X = breit.filter(x => x.p === p).map(x => ({ e: x.g.e, h0: x.g.h, a: parseFloat(x.g.e.style.minHeight), h: parseFloat(x.g.e.style.minHeight) })); if (!X.length) continue;
    for (let rest = Math.floor(frei(p, m) / 5); rest > 0; rest--) { const x = X.filter(x => x.h < Math.min(2 * x.h0, x.h0 + 25)).sort((a, c) => a.h - a.h0 - (c.h - c.h0))[0]; if (!x) break; x.h += 5; }
    if (X.some(x => x.h > x.a)) Z.push(X);
  }
  const gut = () => { const y = mess(); return y.n <= m.n && y.t <= m.t && y.v.every((q, i) => q === m.v[i]); }, stell = (X, k) => X.forEach(x => x.e.style.minHeight = x[k] + 'mm');
  Z.forEach(X => stell(X, 'h'));
  if (Z.length && !gut()) {
    Z.forEach(X => stell(X, 'a'));
    Z.forEach(X => { for (let k = 0; k < 4; k++) { stell(X, 'h'); if (gut()) return; const x = [...X].sort((a, c) => c.h - c.a - (a.h - a.a))[0]; if (x.h <= x.a) break; x.h -= 5; } stell(X, 'a'); });
  }
  mess(); window.skAusgleichInfo = { vorher: alt, nachher: r.n, zoom: r.z, laeufe, ms: Math.round(performance.now() - T0), stufen: r.akt.map(L => (L.p + 1) + ':' + L.st).join(' ') };
}
async function skZeig(leiste) {
  if (leiste !== false) $('#skLeiste').innerHTML = skLeiste();
  const b = $('#skBlatt'); b.className = 'art-' + SK.art; b.innerHTML = skBlatt(); skFest(b);
  document.title = skName();
  skZaehle();
  /* Drucken erst, wenn alle Standbilder da sind */
  const d = $('[data-act="skDruck"]'), lauf = SK.lauf = {}; d.disabled = true;
  await Promise.all([skBilder(b), skQr()]);
  await Promise.all([...b.querySelectorAll('img')].map(i => i.decode().catch(() => {})));
  if (SK?.lauf === lauf) { skSymbole(b); skKlick(b); skQuer(b); skUnter(b); skPasst(b); skAusgleich(b); d.disabled = false; skZaehle(); }
}
const skName = () => { const pf = skPf(); return ((!pf.paket && pfNr(pf) ? pfNr(pf) + ' ' : '') + pf.titel + ' – ' + (pf.paket ? 'Aufgaben' : SK_ART[SK.art][0])).replace(/[\\/:*?"<>|]/g, ' '); };
function skZu() {
  if (!SK) return; const id = SK.id, y = SK.y; SK = null;
  $('#skript')?.remove(); $('#skPage')?.remove(); document.body.classList.remove('skript-an'); document.title = skTitel;
  window.scrollTo(0, y);
  [...document.querySelectorAll('[data-act="skAuf"]')].find(b => b.dataset.v === id)?.focus({ preventScroll: true });
}
const skVor = () => typeof infDruck === 'function' ? infDruck() : '';
let skTitel = '';
Object.assign(H, {
  skAuf: id => {
    const pf = skHol(id); if (!pf) return;
    let alt = {}; try { alt = JSON.parse(localStorage.getItem(SK_LS) || '{}') || {}; } catch (e) {}
    /* Vorschlag aus „Start & Infos“ des Kurses, solange die Person selbst noch nichts gewählt hat */
    const vor = pf.paket ? '' : skVor();
    /* Kurz-Checks sind leicht und werden am Bildschirm sofort geprüft: anfangs abgewählt, außer es gäbe sonst nichts */
    const ue = pf.schritte.map((s, i) => i).filter(i => skAufg(pf.schritte[i]).length), kurz = ue.filter(i => pf.schritte[i].praes === false);
    SK = { id, y: window.scrollY, art: pf.paket ? 'blatt' : alt.art in SK_ART ? alt.art : vor in SK_ART ? vor : 'skriptum', erg: pf.paket ? alt.ergP === true : alt.erg !== false, /* Pakete: Merksätze nur auf Wunsch, sie stehen schon im Skriptum des Lernpfads (Johannes, 23.12.) */
      merk: alt.merkP === true, platz: ['kein', 'normal', 'viel'].includes(alt.platz) ? alt.platz : 'normal', aus: kurz.length < ue.length ? kurz : [] };
    $('#skript')?.remove(); $('#skPage')?.remove();
    const d = document.createElement('div'); d.id = 'skript'; d.setAttribute('role', 'region'); d.setAttribute('aria-label', 'Drucken');
    d.innerHTML = '<div id="skLeiste"></div><div id="skBlatt"></div>'; document.body.appendChild(d);
    /* Seitenränder und Seitenzahl nur, solange das Skriptum offen ist */
    const s = document.createElement('style'); s.id = 'skPage';
    s.textContent = '@page{size:A4;margin:12mm 14mm;@bottom-right{content:counter(page) " / " counter(pages);font:9pt system-ui,sans-serif;color:#555}}'; document.head.appendChild(s);
    skTitel = document.title;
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
  else if (k === 'art') { SK.art = e.target.value; document.querySelectorAll('.sk-art label').forEach(l => l.classList.toggle('an', l.contains(e.target))); }
  else if (k === 'erg') SK.erg = e.target.checked;
  else SK.aus = e.target.checked ? SK.aus.filter(i => i !== +k) : [...SK.aus, +k];
  try { localStorage.setItem(SK_LS, JSON.stringify({ ...JSON.parse(localStorage.getItem(SK_LS) || '{}'), ...(skPf().paket ? { merkP: SK.merk, ergP: SK.erg } : { erg: SK.erg, ...(k === 'art' ? { art: SK.art } : {}) }), platz: SK.platz })); } catch (_) {}
  skZeig(false);
});
document.addEventListener('keydown', e => { if (e.key === 'Escape' && SK) skZu(); });
