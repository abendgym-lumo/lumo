#!/usr/bin/env node
/* Prüft tools/skript_kurz.js gegen die aktuellen Lernpfade. Aufruf im Repo-Ordner: node tools/skript_pruef.js
   Läuft am Ende von build_mathe.py mit. Eine Meldung heißt: Der Lernpfad wurde an dieser Stelle geändert. Das Skriptum zeigt
   dann den neuen Text ungekürzt (nichts ist falsch), die Kürzung gehört aber angepasst oder gelöscht. */
const fs = require('fs'), les = f => fs.readFileSync(__dirname + '/' + f, 'utf8');
const { SK_KURZ, SK_FOTO } = new Function('ANIM', les('skript_kurz.js') + ';return{SK_KURZ,SK_FOTO}')({});
const pfade = ['mathe_pfade.js', 'physik_pfade.js'].flatMap(f => new Function('return (' + les(f).trim().replace(/;$/, '') + ')')());
let n = 0; const meld = t => { n++; console.log('SKRIPTUM PRÜFEN: ' + t); };
for (const [id, L] of Object.entries(SK_KURZ)) {
  const p = pfade.find(p => p.id === id); if (!p) { meld(`${id}: diese Vorlage gibt es nicht mehr`); continue; }
  const abs = p.schritte.flatMap(s => String(s.text || '').split(/\n{2,}/)), alles = p.schritte.map(s => s.text || '').join('\n\n');
  for (const k of L) { const t = Array.isArray(k) ? k[0] : k; if (t[0] === '¶' ? !abs.some(b => b.startsWith(t.slice(1))) : !alles.includes(t)) meld(`${id}: Stelle nicht mehr im Lernpfad: „${t.slice(0, 90)}“`); }
}
/* Animationen ohne eigenes Standbild zeigen ihr Anfangsbild: nur nennen, damit man bei neuen daran denkt */
const anim = new Set(pfade.flatMap(p => p.schritte.flatMap(s => [...String(s.text || '').matchAll(/\[\[Animation\s+([^\]]+)\]\]/gi)].map(m => m[1].toLowerCase()))));
const ohne = [...anim].filter(a => !SK_FOTO[a] && !a.startsWith('pu')), weg = Object.keys(SK_FOTO).filter(a => !anim.has(a));
if (weg.length) meld('Standbild für nicht verwendete Animation: ' + weg.join(', '));
console.log(`Skriptum: ${n ? n + ' Stellen anpassen (tools/skript_kurz.js)' : 'alle Kürzungen passen'}. Anfangsbild ohne eigene Einstellung: ${ohne.join(', ') || 'keine'}`);
