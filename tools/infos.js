/* Bereich „Start & Infos“ (Johannes, 26.12.2026): Einstieg für Studierende, Vorwort und Beurteilung der Lehrkraft, Kurzanleitung für Lehrkräfte.
   Wird von tools/build_physik.py am Ende der Seite eingesetzt (wie skript.js) und gilt damit auch für mathe.html.
   Gespeichert je Kurs unter infos/<Kurs-ID>: {id, klasse, einAus, vorwort:{text,sichtbar}, beurteilung:{text,sichtbar}}.
   Der Einstieg ist ein eingebauter Lernpfad ohne Nummer (st.virt), damit sich die Aufgabennummern der echten Lernpfade nicht verschieben. */
var INF_ID = 'lz-einstieg';
var INF_MA = window.LZFACH === 'Mathematik';
/* Bei Aufgaben, in denen man eine Rechnung mit Vektoren eintippt (Johannes, 29.12.: „wie machen sie das Skalarproduktzeichen?“) */
var INF_TIPP_VEK = [['der Vektor [[→A]]', 'A (ohne Pfeil)'], ['[[→A]] + [[→B]]', 'A+B'], ['[[→A]] · [[→B]] (Skalarprodukt)', 'A*B'], ['2 · [[→A]]', '2*A'], ['Klammern', '( und )']];
var infVek = t => !!t && t.typ === 'tabelle' && (t.tab || []).flat().some(c => /^\?T:.*\[\[→/.test(String(c)));
var INF_TIPP = INF_MA
  ? [['2,5', '2,5'], ['ein Viertel', '1/4 oder 0,25'], ['3 · 4', '3*4'], ['3² (drei hoch zwei)', '3^2'], ['√16 (Wurzel aus 16)', 'sqrt(16)']]
  : [['2,5', '2,5'], ['5 Meter pro Sekunde', '5 m/s'], ['ein Viertel', '1/4 oder 0,25'], ['3 · 4', '3*4'], ['10⁴ (zehn hoch vier)', '10^4']];

/* Übungen des Einstiegs. Sie stehen bewusst nicht in der Aufgabenbank und zählen nicht zum Lernstand. */
var INF_T = [
  { id: 'lz-e-falsch', typ: 'mc', th: '', ti: 'Mach absichtlich einen Fehler', text: 'Wie viele Minuten hat eine Stunde? Wähle zuerst absichtlich eine falsche Antwort und klick auf „Prüfen“. Lies die Rückmeldung und wähle dann die richtige Antwort.',
    opts: ['60', '100', '24'], fb: ['', 'Genau so sieht eine Rückmeldung aus. 100 wäre schön einfach, stimmt aber nicht. Jetzt wähle die richtige Antwort und prüfe noch einmal.', 'Genau so sieht eine Rückmeldung aus. 24 ist die Zahl der Stunden an einem Tag. Jetzt wähle die richtige Antwort und prüfe noch einmal.'],
    hint: 'Das ist ein Hinweis. Er hilft dir weiter, ohne die Lösung zu verraten.', lsg: 'Eine Stunde hat 60 Minuten.' },
  INF_MA
    ? { id: 'lz-e-form', typ: 'tabelle', th: '', ti: 'Bruch, Hochzahl und Wurzel eintippen', text: 'Ausrechnen musst du nichts. Wie es geht, steht unter „Wie tippe ich das ein?“.',
        tab: [['ein Viertel', '?0,25'], ['3² (drei hoch zwei)', '?9'], ['√16 (Wurzel aus 16)', '?4']], fb: ['Tipp 1/4 oder 0,25.', 'Tipp 3^2. Das Zeichen ^ heißt „hoch“.', 'Tipp sqrt(16) oder gleich das Ergebnis.'],
        hint: 'Bruch: 1/4, Hochzahl: 3^2, Wurzel: sqrt(16)', lsg: '1/4 = 0,25 und 3^2 = 9 und sqrt(16) = 4. Lumo nimmt die Rechnung und das Ergebnis.' }
    : { id: 'lz-e-form', th: '', ti: 'Ein Ergebnis mit Einheit eintippen', text: 'Ein Fahrrad fährt {s} m in 4 s. Wie schnell ist es? Tipp Zahl und Einheit ein. Hilfe findest du unter „Wie tippe ich das ein?“.', vars: { s: { w: [20, 24, 40] } }, f: 's/4', u: 'm/s', std: 'm/s',
        hint: 'Teile den Weg durch die Zeit. Die Einheit tippst du als m/s dazu.', lsg: '{s} m : 4 s = {=ERG} m/s' },
  /* Unterstufe (29.12.2026): nur Zahlen, keine Brüche, Hochzahlen und Wurzeln */
  { id: 'lz-e-form1', typ: 'tabelle', sek: 1, th: '', ti: 'Zahlen eintippen', text: 'Schreib diese Zahlen mit Ziffern.',
    tab: [['zwölf', '?12'], ['zweihundert', '?200'], ['tausend', '?1\u00a0000']], gen: 0, fb: ['Tipp 12.', 'Tipp 200.', 'Tipp 1000 oder 1 000. Beides ist richtig.'],
    hint: 'Klick in ein Feld und tipp die Zahl ein.', lsg: '12, 200 und 1\u00a0000. Große Zahlen darfst du mit oder ohne Abstand schreiben.' }
];

function infPfad(kl) {
  const T = (titel, text) => ({ typ: 'text', titel, text }), A = (titel, ids) => ({ typ: 'aufgaben', titel, aufgaben: ids });
  return { id: INF_ID, info: true, klasse: kl, titel: 'So arbeitest du mit Lumo', schritte: [
    T('So funktioniert ein Lernpfad', `**Ein Lernpfad führt dich Schritt für Schritt durch ein Thema.** Hier probierst du das aus. Du kannst nichts kaputt machen.

| Das siehst du | Das passiert |
| Schrittliste | Ein Klick bringt dich zu diesem Schritt. |
| „Verstanden“ | Der Schritt ist erledigt und wird grün. |
| „Weiter“ | Du kommst zum nächsten Schritt. |

**Jetzt du:** Klick unten zuerst auf „Verstanden“ und dann auf „Weiter“.`),
    A('Antworten und prüfen', ['lz-e-falsch', kSek(klasseById(kl)) === 1 ? 'lz-e-form1' : 'lz-e-form']),
    T('Hilfe holen und abgeben', `**Fehler gehören dazu.** Wenn du nicht weiterkommst:

| Knopf | Das bekommst du |
| „Hinweis“ | einen Anstoß für den Anfang |
| „Lösung ansehen“ | den ganzen Lösungsweg (nach deinem ersten Versuch) |

In **Lernpfaden** lernst du ein Thema kennen. In **Aufgabenpaketen** übst du und gibst am Schluss ab.

> **Nach „Paket abgeben“ kannst du nichts mehr ändern.** Für eine Pause schließt du einfach die Seite.`)] };
}

/* Die beiden Texte der Lehrkraft. Der Vorschlag ist nur ein Gerüst: Stellen mit […] muss die Lehrkraft ausfüllen, vorher lässt er sich nicht freigeben. */
var INF_SEITEN = {
  vorwort: { t: 'Vorwort', knopf: 'Lesen', info: 'Ein paar persönliche Worte zum Kursstart', vorschlag: k => `**Willkommen im Kurs ${k}!**

In Lumo findest du Lernpfade zum Verstehen und Aufgabenpakete zum Üben.

[… Was ist dir in diesem Kurs wichtig? Ein bis zwei Sätze.]

Du kommst mit der Technik nicht zurecht? Melde dich bei mir: [… wie und wann du erreichbar bist]

[… dein Name]` },
  beurteilung: { t: 'Beurteilung', knopf: 'Ansehen', info: 'Was zählt wie viel zur Note?', vorschlag: () => `| Was zählt? | Wie viel? |
| ${INF_MA ? 'Schularbeiten' : 'Tests'} | [… Anzahl und Gewichtung] |
| Mitarbeit | [… was dazugehört und Gewichtung] |
| Übungen in Lumo | [… ob und wie sie zählen] |

**Termine:** [… Termine]` }
};
/* Druckfassungen (Johannes, 25./26.12.). Am Abendgymnasium arbeitet jede:r anders (Heft, ausgedruckt, nur online; Johannes 26.12., 08:21):
   Studierende wählen immer selbst, die Lehrkraft kann höchstens etwas empfehlen.
   infDruck() liefert die Wahl ('' = keine Empfehlung) auch für die Voreinstellung im Druckdialog (tools/skript.js). */
var INF_DRUCK = {
  online: ['Nur online', 'alles am Bildschirm', 'Nebenrechnungen mit ✎ auf der Schreibfläche'],
  heft: ['Eigenes Heft', 'nichts drucken', 'Aufgabennummer und Rechnung ins Heft schreiben'],
  skriptum: ['Skriptum', 'Erklärungen, Merksätze und Aufgaben', 'zum Mitlesen und Nachlesen'],
  mitschrift: ['Mitschrift', 'Merksätze und Angaben', 'zum Ausfüllen im Unterricht'],
  blatt: ['Aufgabenblatt', 'nur Aufgaben', 'zum Üben auf Papier']
};
var infDruck = () => INF_DRUCK[st.infos?.druck] ? st.infos.druck : '';
function infDruckHTML() {
  const w = infDruck();
  return `<p><b>Such dir aus, was zu dir passt.</b> Du kannst jederzeit wechseln.${w ? ` Deine Lehrkraft empfiehlt: ${INF_DRUCK[w][0]}.` : ''}</p><div class="scroll" tabindex="0" role="region" aria-label="Arbeitsweisen"><table class="ptab"><tbody><tr><th>So arbeitest du</th><th>Was ist das?</th></tr>${Object.entries(INF_DRUCK).map(([k, [t, i, z]]) => `<tr${k === w ? ' class="infw"' : ''}><th>${t}${k === w ? ' ✓' : ''}</th><td>${i}, ${z}</td></tr>`).join('')}</tbody></table></div><p class="small">Skriptum, Mitschrift und Aufgabenblatt findest du bei jedem Lernpfad unter „Skriptum drucken“.</p>`;
}
var infOffen = t => /\[…[^\]]*\]/.test(t || '');

async function infLaden() {
  const k = klasseById(window.LUMO_KURS);
  if (!k) { st.infos = null; return; }
  let d = null; try { d = await dget('infos/' + k.id); } catch (e) {}
  /* Kurs mit „Inhalte übernehmen aus …“: Texte kommen als Entwurf mit, damit niemand versehentlich alte Kriterien veröffentlicht */
  if (!d && S.canTeach && k.kopieVon) {
    let a = null; try { a = await dget('infos/' + k.kopieVon); } catch (e) {}
    if (a) { d = { einAus: !!a.einAus, druck: a.druck || '' }; for (const s in INF_SEITEN) if (a[s]?.text) d[s] = { text: a[s].text, sichtbar: false }; await infSichern(d, k.id).catch(() => {}); }
  }
  st.infos = d || {};
}
function infSichern(d, id) { d.id = d.klasse = id || window.LUMO_KURS; return dset('infos/' + d.id, d); }

/* ---------- Studierende: kompakter Kasten ganz oben im Kurs ---------- */
function infStudent() {
  const I = st.infos || {}, pf = infPfad(st.stud.klasse), r = st.sdoc.pfade?.[INF_ID], n = pf.schritte.length, d = pf.schritte.filter((_, i) => r?.done?.[i]).length, fertig = d === n;
  const S_ = Object.keys(INF_SEITEN).filter(s => I[s]?.text && I[s].sichtbar), auf = S_.includes(st.infAuf) ? st.infAuf : null;
  const dr = st.infAuf === 'druck';
  const start = I.einAus ? '' : `<button class="${fertig ? '' : 'pri'}" data-act="infStart">${fertig ? 'So arbeitest du mit Lumo' : d ? 'Weiter mit dem Einstieg' : 'Einstieg starten'}</button>`;
  return `<section class="card inf${fertig || I.einAus ? '' : ' infneu'}" aria-label="Start & Infos"><div class="inft">${fertig || I.einAus ? '<h3>Start & Infos</h3>' : `<h3>${d ? 'Dein Einstieg in Lumo' : 'Neu in Lumo? Fang hier an.'}</h3><p class="small">${d ? `${d} von ${n} Schritten` : `Probier in ${n} kurzen Schritten aus, wie Lumo funktioniert.`}</p>`}</div>
  <div class="infb">${start}${S_.map(s => `<button data-act="infAuf" data-v="${s}" aria-expanded="${auf === s}">${INF_SEITEN[s].t}</button>`).join('')}<button data-act="infAuf" data-v="druck" aria-expanded="${dr}">Papier oder online?</button></div>
  ${dr ? `<div class="inftx"><h4>Papier oder online?</h4>${infDruckHTML()}</div>` : ''}${auf ? `<div class="inftx"><h4>${INF_SEITEN[auf].t}</h4><div class="rtx">${rich(I[auf].text)}</div></div>` : ''}</section>`;
}
/* Hilfe genau dort, wo man sie braucht: unter dem Eingabefeld */
var INF_TIPP_U = [['3 · 4', '3*4'], ['12 : 4', '12:4'], ['die ganze Zeile', '3*4+2=14']];
function infTipp(locked, t) {
  if (locked || st.role !== 'schueler' || st.praes) return '';
  const sek1 = tSek(t) === 1; if (sek1 && !t.rech && t.m === 1) return ''; /* 1. Klasse: Es werden nur Zahlen eingetippt */
  const vek = infVek(t);
  return `<details class="inftipp"><summary>Wie tippe ich das ein?${vek ? ' (ohne Vektorpfeile, Malzeichen *)' : ''}</summary><table class="ptab"><tbody><tr><th>Du meinst</th><th>Du tippst</th></tr>${(vek ? INF_TIPP_VEK : sek1 && t.m === 1 ? INF_TIPP_U : INF_TIPP).map(z => `<tr><td>${rT(esc(z[0]))}</td><td><b>${esc(z[1])}</b></td></tr>`).join('')}</tbody></table>${vek ? '<p class="small">Den Stern * findest du am Computer mit der Umschalttaste auf der Taste +, am Handy bei den Zahlen und Zeichen. Lumo macht daraus gleich einen Malpunkt.</p>' : ''}</details>`;
}
/* Feld für einen Term: aus * wird sofort ·, dann steht es da wie im Heft. Geprüft wird beides gleich. */
function infMal(e) {
  const x = e.target;
  if (e.isComposing || !x.classList?.contains('tbT') || !x.value.includes('*')) return;
  const p = x.selectionStart;
  x.value = x.value.replace(/\*/g, '·');
  if (document.activeElement === x) x.setSelectionRange(p, p);
}
document.addEventListener('input', infMal, true);
document.addEventListener('change', infMal, true);

/* ---------- Lehrkraft: Reiter „Start & Infos“ ---------- */
function infLehrer() {
  const k = klasseById(window.LUMO_KURS);
  if (!k) return `<div class="empty">Legen Sie zuerst in Lumo einen ${LZFACH}-Kurs an. <a href="./#neu=${esc(LZFACH)}">Kurs anlegen →</a></div>`;
  const I = st.infos || {}, E = st.infEd;
  const chip = (t, c) => `<span class="chip ${c || ''}">${t}</span>`;
  const seite = s => {
    const q = INF_SEITEN[s], x = I[s], da = !!x?.text;
    if (E?.s === s) return `<li class="infed"><div><h3>${q.t}</h3>
      <label>Text<textarea id="infTx" rows="11" data-inf>${esc(E.text)}</textarea><span class="small mut">Leerzeile = neuer Absatz, **so** wird ein Text fett, Zeilen mit | am Anfang werden eine Tabelle.</span></label>
      <p class="small" id="infWarn" ${infOffen(E.text) ? '' : 'hidden'}><b>Noch auszufüllen:</b> Ersetze oder lösche alle Stellen mit […]. Erst dann kannst du den Text für Studierende einblenden.</p>
      <div class="infvor"><p class="small mut">So sehen es Studierende:</p><div class="rtx" id="infVor">${rich(E.text)}</div></div>
      <div class="row"><button class="pri" data-act="infSave" data-v="1">Speichern und einblenden</button><button data-act="infSave" data-v="0">Als Entwurf speichern</button><button class="link" data-act="infZu">Abbrechen</button></div></div></li>`;
    return `<li${da && !x.sichtbar ? ' class="aus"' : ''}><span><b>${q.t}</b> ${da ? x.sichtbar ? '' : chip('Entwurf', 'aus') : chip('noch leer', 'aus')}<br><span class="small mut">${da ? x.sichtbar ? q.info : 'Studierende sehen diesen Text noch nicht.' : q.info}</span></span><span class="lzbtns">${da ? `<button class="sm" data-act="infEd" data-v="${s}" aria-label="${q.t} bearbeiten">Bearbeiten</button>${x.sichtbar || !infOffen(x.text) ? `<button class="sm" data-act="infSicht" data-v="${s}" aria-label="${q.t} ${x.sichtbar ? 'ausblenden' : 'einblenden'}">${x.sichtbar ? 'Ausblenden' : 'Einblenden'}</button>` : ''}` : `<button class="sm" data-act="infEd" data-v="${s}" aria-label="${q.t} schreiben">Schreiben</button><button class="sm" data-act="infEd" data-v="${s}|v" aria-label="${q.t}: mit Vorlage beginnen">Mit Vorlage beginnen</button>`}</span></li>`;
  };
  const schritt = (t, tx, kn) => `<li><div><b>${t}</b><br><span class="small">${tx}</span></div>${kn}</li>`;
  const tab = (v, t) => `<button class="sm" data-act="ltab" data-v="${v}">${t}</button>`;
  const frage = (f, a) => `<details><summary>${f}</summary><p class="small">${a}</p></details>`;
  const SA = INF_MA ? 'Schularbeit' : 'Test';
  return `<div class="infg"><div class="card"><h2 class="lzh">Für Studierende</h2><p class="small mut infp">Steht im Kurs ganz oben, vor den Lernpfaden.</p><ul class="lzlist">
   <li${I.einAus ? ' class="aus"' : ''}><span><b>So arbeitest du mit Lumo</b> ${I.einAus ? chip('ausgeblendet', 'aus') : ''}<br><span class="small mut">Lernpfad zum Ausprobieren · ${infPfad().schritte.length} kurze Schritte</span></span><span class="lzbtns"><button class="sm" data-act="praesPf" data-v="${INF_ID}" aria-label="Einstieg am Beamer präsentieren">▶ Präsentieren</button><button class="sm" data-act="testPf" data-v="${INF_ID}" aria-label="Einstieg testen">Testen</button><button class="sm" data-act="infEin" aria-label="Einstieg ${I.einAus ? 'einblenden' : 'ausblenden'}">${I.einAus ? 'Einblenden' : 'Ausblenden'}</button></span></li>
   ${seite('vorwort')}${seite('beurteilung')}
   <li><span><b><label for="infDr">Papier oder online: deine Empfehlung</label></b><br><span class="small mut">Freiwillig. Studierende wählen immer selbst.</span></span><span class="lzbtns"><select id="infDr"><option value="">Keine Empfehlung</option>${Object.entries(INF_DRUCK).map(([k, [t]]) => `<option value="${k}"${infDruck() === k ? ' selected' : ''}>${t}</option>`).join('')}</select></span></li></ul></div>
  <div class="card"><h2 class="lzh">Kurzanleitung für Lehrkräfte</h2><p class="small mut infp">Diesen Teil sehen Studierende nicht.</p><ol class="infs">
   ${schritt('Studierende hinzufügen', 'Mit QR-Code, Link oder Namen.', `<a class="btn sm" href="./#kurs=${esc(k.id)}&hinzu">Hinzufügen</a>`)}
   ${schritt('Inhalte einblenden', 'Mit dem Schalter auf der Kachel. In neuen Kursen sind die Lernpfade schon eingeblendet, die Aufgabenpakete noch nicht.', tab('start', 'Zur Übersicht'))}
   ${schritt('Im Unterricht präsentieren', '„▶ Präsentieren“ zeigt den Lernpfad als Folien am Beamer.', tab('pfade', 'Zu den Lernpfaden'))}
   ${schritt('Üben lassen', 'Ein Aufgabenpaket einblenden, auf Wunsch mit Abgabefrist.', tab('pakete', 'Zu den Paketen'))}
   ${schritt('Ergebnisse ansehen', 'Wer hat was gelöst, und wo hakt es?', tab('auswertung', 'Zu den Ergebnissen'))}</ol>
   <h3 class="infh">Häufige Fragen</h3>
   ${frage('Was sehen Studierende genau?', 'Klick auf „Testen“ oder oben im Kopf auf „Studierendenansicht“. Mit „Zurück“ kommst du wieder zu deiner Ansicht.')}
   ${frage('Wie verberge ich etwas, das noch nicht dran ist?', 'Mit dem Schalter auf der Kachel. Steht er auf „Ausgeblendet“, sehen Studierende den Lernpfad oder das Aufgabenpaket nicht.')}
   ${frage('Kann ich in der Präsentation mitschreiben?', 'Ja. Das Zeichen ✎ bei Fragen und Aufgaben öffnet eine Schreibfläche für Stift, Maus oder Finger.')}
   ${frage('Geht es auch auf Papier?', 'Ja. „Skriptum drucken“ im Menü ⋯ bietet drei Fassungen: Skriptum, Mitschrift und Aufgabenblatt.')}
   ${frage(`Wie erstelle ich ${INF_MA ? 'eine Schularbeit' : 'einen Test'}?`, `Im Reiter „${SA}${INF_MA ? 'en' : 's'}“. Lumo stellt Aufgaben zusammen und erstellt auch das Lösungsblatt.`)}
  </div></div>`;
}

Object.assign(H, {
  infStart: () => { st.virt = infPfad(st.stud.klasse); H.openPf(INF_ID); const r = pfRec(INF_ID), o = st.virt.schritte.findIndex((_, i) => !r.done[i]); st.curS = o < 0 ? 0 : o; render(); window.scrollTo(0, 0); },
  infAuf: v => { st.infAuf = st.infAuf === v ? null : v; render(); },
  infEd: v => { const [s, vor] = v.split('|'); st.infEd = { s, text: vor ? INF_SEITEN[s].vorschlag(klasseById(window.LUMO_KURS).name) : st.infos?.[s]?.text || '' }; render(); $('#infTx')?.focus(); },
  infZu: () => { st.infEd = null; render(); },
  infSave: async v => {
    const E = st.infEd; if (!E) return; E.text = $('#infTx').value.trim(); const sicht = v === '1' && !!E.text;
    if (sicht && infOffen(E.text)) { toast('Es gibt noch Stellen mit […]. Fülle sie zuerst aus.'); render(); $('#infTx')?.focus(); return; }
    const d = { ...(st.infos || {}) }; if (E.text) d[E.s] = { text: E.text, sichtbar: sicht }; else delete d[E.s];
    try { await infSichern(d); st.infos = d; st.infEd = null; toast(!E.text ? 'Gespeichert. Der Text ist leer.' : sicht ? 'Gespeichert. Studierende sehen den Text jetzt.' : 'Als Entwurf gespeichert.'); } catch (e) { toast('Speichern fehlgeschlagen: ' + (e?.message || e)); }
    render();
  },
  infSicht: async s => { const x = st.infos?.[s]; if (!x) return; const d = { ...st.infos, [s]: { ...x, sichtbar: !x.sichtbar } }; try { await infSichern(d); st.infos = d; } catch (e) { toast('Speichern fehlgeschlagen: ' + (e?.message || e)); } render(); },
  infEin: async () => { const d = { ...(st.infos || {}), einAus: !st.infos?.einAus }; try { await infSichern(d); st.infos = d; } catch (e) { toast('Speichern fehlgeschlagen: ' + (e?.message || e)); } render(); }
});
/* Präsentieren und Testen des Einstiegs: Er steht nicht in st.pfade, darum kurz dazulegen und danach als virtueller Lernpfad weiterführen */
['praesPf', 'testPf'].forEach(n => { const alt = H[n]; H[n] = async v => { if (v !== INF_ID) return alt(v); const pf = infPfad(defKl()); st.pfade.push(pf); try { await alt(v); } finally { st.pfade = st.pfade.filter(x => x.id !== INF_ID); st.virt = pf; } render(); }; });
document.addEventListener('input', e => { if (e.target.id !== 'infTx' || !st.infEd) return; st.infEd.text = e.target.value; $('#infVor').innerHTML = rich(e.target.value); $('#infWarn').hidden = !infOffen(e.target.value); });
document.addEventListener('change', async e => { if (e.target.id !== 'infDr') return; const d = { ...(st.infos || {}), druck: e.target.value };
  try { await infSichern(d); st.infos = d; toast(d.druck ? `Empfehlung gespeichert: ${INF_DRUCK[d.druck][0]}.` : 'Keine Empfehlung. Studierende wählen selbst.'); } catch (x) { toast('Speichern fehlgeschlagen: ' + (x?.message || x)); } render(); });
