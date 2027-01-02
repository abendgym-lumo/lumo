/* ---------- Physik in der AHS-Oberstufe (Johannes 02.01.2027) ----------
   Welche Lernpfade zu welcher Klasse gehören, steht hier. Die Lernpfade selbst sind dieselben Vorlagen wie am Abendgymnasium
   (v-ph1-…, v-ph2-…): Wird dort etwas überarbeitet, gilt es auch hier. Dazu kommen eigene Lernpfade v-po-… (tools/physik_pfade_o.py).
   Stand Schuljahr 2027/28: 5. Klasse neuer Lehrplan (BGBl. II 323/2026), 6. bis 8. Klasse noch der bisherige.
   Ab 2028/29 gilt der neue Lehrplan auch in der 6. Klasse, dann ist hier 6g/6r zu ändern.
   Schlüssel: Klasse + Zweig. g = Gymnasium und wirtschaftskundliches Realgymnasium (bis 7 Wochenstunden), r = Realgymnasium (über 7).
   n = im Kurs von Anfang an, x = „Zum Einblenden“ beim jeweiligen Themengebiet. Die Reihenfolge ist die Reihenfolge im Kurs.
   Lernpfad v-<Name> und Aufgabenpaket pk-<Name> stehen gemeinsam als <Name>. */
const AHS_PLAN = (() => {
  const P = {
    '5': { n: 'ph1-grundlagen po-energie ph1-leistung po-kraftwerke po-pv po-mobil po-treibhaus po-klima po-klimahandeln ph1-strom ph1-schaltung po-haushalt po-feldalltag po-spulekond po-diode po-transistor po-mini', x: 'po-kraftarbeit ph1-energie' },
    '6g': { n: 'po-groessen ph1-grundlagen ph1-bewegung ph1-fall ph1-newton ph1-kraefte ph1-impuls ph1-rotation ph1-energie ph1-leistung po-waerme po-entropie ph1-schwingung ph1-resonanz ph1-wellen ph1-schall ph1-strom ph1-schaltung',
      x: 'po-drehmoment po-brechung po-batterie ph1-kepler ph1-gravitation' },
    '6r': { n: 'ph1-impuls ph1-rotation po-drehmoment ph1-schwingung ph1-resonanz ph1-wellen ph1-schall po-brechung ph1-strom ph1-schaltung po-batterie po-pv ph2-ladung ph2-feld ph2-magnet',
      x: 'ph1-grundlagen ph1-bewegung ph1-fall ph1-newton ph1-kraefte ph1-energie ph1-leistung po-waerme po-entropie ph1-kepler ph1-gravitation' },
    '7g': { n: 'ph2-ladung ph2-feld ph2-magnet ph2-induktion po-kraftwerke po-haushalt ph2-spektrum ph2-licht po-treibhaus ph2-atom ph2-dualismus', x: 'po-feldalltag po-pv po-mobil po-klima po-klimahandeln' },
    '7r': { n: 'ph2-induktion po-kraftwerke po-haushalt ph2-spektrum ph2-licht po-treibhaus po-klima ph2-atom ph2-dualismus', x: 'ph2-ladung ph2-feld ph2-magnet po-feldalltag po-klimahandeln po-mobil' },
    '8g': { n: 'ph2-atomkern ph2-bindung ph2-radioaktivitaet po-medizin ph2-srt po-teilchen po-urknall po-forschung', x: 'ph2-spaltung ph2-fusion ph2-emc po-standardmodell ph2-sternlicht ph2-sterne' },
    '8r': { n: 'ph2-atomkern ph2-bindung ph2-spaltung ph2-fusion ph2-radioaktivitaet po-medizin ph2-srt ph2-emc po-teilchen po-standardmodell po-urknall po-forschung', x: 'ph2-sternlicht ph2-sterne' }
  }, o = {};
  for (const k in P) o[k] = { n: P[k].n.split(' ').filter(Boolean), x: P[k].x.split(' ').filter(Boolean) };
  return o;
})();
/* Andere Überschrift als am Abendgymnasium */
const AHS_TH = { 'ph1-grundlagen': 'Grundlagen' };
const ahsNr = k => LZFACH === 'Physik' && k && k.stufe === 'Klasse' && kSek(k) === 2 ? String(k.nr) : '';
function ahsPlan(k) { const n = ahsNr(k); return n ? AHS_PLAN[n] || AHS_PLAN[n + (k.zweig === 'r' ? 'r' : 'g')] || null : null; }
const ahsB = x => String(x?.vorlage || x?.id || '').replace(/^(v|pk)-/, '');
/* Beim ersten Füllen eines neuen Kurses kennt defKl() den offenen Kurs noch nicht */
const ahsK = x => klasseById(x?.klasse || window.LUMO_KURS || defKl());
/* Platz im Plan: 0, 1, 2 … oder -1 */
function ahsPos(x, k) { const p = ahsPlan(k); if (!p) return -1; const b = ahsB(x), i = p.n.indexOf(b); if (i >= 0) return i; const j = p.x.indexOf(b); return j < 0 ? -1 : 1000 + j; }
function ahsTh(x) { return ahsPlan(ahsK(x)) ? AHS_TH[ahsB(x)] || '' : ''; }
const ahsExtra = x => ahsPos(x, ahsK(x)) >= 1000;
const ahsOrd = (L, k) => ahsPlan(k) ? L.slice().sort((a, b) => ahsPos(a, k) - ahsPos(b, k)) : L;
/* Hinweis auf der Kachel: Stoff, den in dieser Klasse nur das Realgymnasium verlangt */
function ahsNurR(x) {
  const k = ahsK(x), n = ahsNr(k); if (!n || !AHS_PLAN[n + 'r']) return false;
  const b = ahsB(x); return AHS_PLAN[n + 'r'].n.includes(b) && !AHS_PLAN[n + 'g'].n.includes(b) && Object.keys(AHS_PLAN).every(s => !/g$/.test(s) || !AHS_PLAN[s].n.includes(b));
}
/* Modul der Aufgabenbank zu einem Thema (neue eigene Aufgabe in einem AHS-Kurs) */
const ahsM = th => +(Object.keys(THEMEN).find(m => THEMEN[m].includes(th) || (TH_EXTRA[m] || []).includes(th)) || 1);
