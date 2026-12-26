/* Bereich „Start & Infos“ (Johannes, 26.12.2026): Einstieg für Studierende, Vorwort und Beurteilung der Lehrkraft, Kurzanleitung für Lehrkräfte.
   Wird von tools/build_physik.py am Ende der Seite eingesetzt (wie skript.js) und gilt damit auch für mathe.html.
   Gespeichert je Kurs unter infos/<Kurs-ID>: {id, klasse, einAus, vorwort:{text,sichtbar}, beurteilung:{text,sichtbar}}.
   Der Einstieg ist ein eingebauter Lernpfad ohne Nummer (st.virt), damit sich die Aufgabennummern der echten Lernpfade nicht verschieben. */
var INF_ID = 'lz-einstieg';
var INF_MA = window.LZFACH === 'Mathematik';
var INF_TIPP = INF_MA
  ? [['2,5', '2,5'], ['ein Viertel', '1/4 oder 0,25'], ['3 · 4', '3*4'], ['3² (drei hoch zwei)', '3^2'], ['√16 (Wurzel aus 16)', 'sqrt(16)']]
  : [['2,5', '2,5'], ['5 Meter pro Sekunde', '5 m/s'], ['ein Viertel', '1/4 oder 0,25'], ['3 · 4', '3*4'], ['10⁴ (zehn hoch vier)', '10^4']];

/* Übungen des Einstiegs. Sie stehen bewusst nicht in der Aufgabenbank und zählen nicht zum Lernstand. */
var INF_T = [
  { id: 'lz-e-falsch', typ: 'mc', th: '', ti: 'Mach absichtlich einen Fehler', text: 'Wie viele Minuten hat eine Stunde? Wähle zuerst absichtlich eine falsche Antwort und klick auf „Prüfen“. Lies die Rückmeldung und wähle dann die richtige Antwort.',
    opts: ['60', '100', '24'], fb: ['', 'Genau so sieht eine Rückmeldung aus. 100 wäre schön einfach, stimmt aber nicht. Jetzt wähle die richtige Antwort und prüfe noch einmal.', 'Genau so sieht eine Rückmeldung aus. 24 ist die Zahl der Stunden an einem Tag. Jetzt wähle die richtige Antwort und prüfe noch einmal.'],
    hint: 'Das ist ein Hinweis. Er hilft dir weiter, ohne die Lösung zu verraten.', lsg: 'Eine Stunde hat 60 Minuten.' },
  { id: 'lz-e-zahl', th: '', ti: 'Eine Zahl eintippen', text: 'Wie viel ist {a} + 1? Tipp dein Ergebnis mit Komma ein und klick auf „Prüfen“.', vars: { a: { w: [2.5, 3.5, 4.5] } }, f: 'a+1', u: '',
    hint: 'Du kannst auch die ganze Rechnung eintippen: {a}+1. Lumo rechnet sie aus.', lsg: '{a} + 1 = {=ERG}' },
  INF_MA
    ? { id: 'lz-e-form', typ: 'tabelle', th: '', ti: 'Bruch, Hochzahl und Wurzel eintippen', text: 'Tipp die Werte so ein, wie es in der Tabelle im vorigen Schritt steht. Ausrechnen musst du nichts.',
        tab: [['ein Viertel', '?0,25'], ['3² (drei hoch zwei)', '?9'], ['√16 (Wurzel aus 16)', '?4']], fb: ['Tipp 1/4 oder 0,25.', 'Tipp 3^2. Das Zeichen ^ heißt „hoch“.', 'Tipp sqrt(16) oder gleich das Ergebnis.'],
        hint: 'Bruch: 1/4, Hochzahl: 3^2, Wurzel: sqrt(16)', lsg: '1/4 = 0,25 und 3^2 = 9 und sqrt(16) = 4. Lumo nimmt die Rechnung und das Ergebnis.' }
    : { id: 'lz-e-form', th: '', ti: 'Ein Ergebnis mit Einheit eintippen', text: 'Ein Fahrrad fährt {s} m in 4 s. Wie schnell ist es? Tipp Zahl und Einheit ein.', vars: { s: { w: [20, 24, 40] } }, f: 's/4', u: 'm/s', std: 'm/s',
        hint: 'Teile den Weg durch die Zeit. Die Einheit tippst du als m/s dazu.', lsg: '{s} m : 4 s = {=ERG} m/s' },
  { id: 'lz-e-hilfe', typ: 'mc', th: '', ti: 'Du kommst nicht weiter', text: 'Du weißt bei einer Aufgabe nicht, wie du anfangen sollst. Was hilft dir, ohne dass du gleich die Lösung siehst?',
    opts: ['„Hinweis“ anklicken', 'Die Seite schließen', '„Paket abgeben“ anklicken'], fb: ['', 'Damit geht nichts verloren, aber es hilft dir auch nicht weiter.', 'Damit gibst du das ganze Paket ab. Danach kannst du nichts mehr ändern.'], hint: 'Der Knopf steht gleich neben „Prüfen“.', lsg: 'Der Hinweis gibt dir einen Anstoß.' },
  { id: 'lz-e-abgabe', typ: 'mc', th: '', ti: 'Vor dem Abgeben', text: 'Wann klickst du bei einem Aufgabenpaket auf „Paket abgeben“?',
    opts: ['Wenn ich mit allem fertig bin', 'Nach jeder einzelnen Aufgabe', 'Wenn ich eine Pause mache'], fb: ['', 'Einzelne Aufgaben kontrollierst du mit „Prüfen“. Abgegeben wird nur einmal, am Schluss.', 'Für eine Pause musst du nichts tun. Schließ einfach die Seite.'], hint: 'Nach dem Abgeben kannst du nichts mehr ändern.', lsg: 'Abgegeben wird einmal, ganz am Schluss.' }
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
    A('Antworten und prüfen', ['lz-e-falsch', 'lz-e-zahl']),
    T('So tippst du Ergebnisse ein', `Manche Zeichen findest du nicht gleich auf der Tastatur. So geht es trotzdem:

| Du meinst | Du tippst |
${INF_TIPP.map(z => '| ' + z[0] + ' | ' + z[1] + ' |').join('\n')}

Diese Tabelle musst du dir nicht merken. Bei jeder Aufgabe zum Eintippen findest du sie unter **„Wie tippe ich das ein?“**.`),
    A('Eintippen üben', ['lz-e-form']),
    T('Wenn du nicht weiterkommst', `**Fehler gehören dazu.** Du hast mehrere Möglichkeiten:

| Knopf | Das bekommst du |
| „Hinweis“ | einen Anstoß, wie du anfangen kannst |
| „Lösung ansehen“ | den ganzen Lösungsweg (erst nach deinem ersten Versuch) |
| ✎ | eine Schreibfläche für deine Nebenrechnung |

Du hast trotzdem noch eine Frage? Schreib dir die **Nummer der Aufgabe** auf, zum Beispiel Nr. 5.9.3, und frag im Unterricht nach.`),
    T('Lernpfad oder Aufgabenpaket?', `In deinem Kurs gibt es beides:

| | Lernpfad | Aufgabenpaket |
| Wozu? | ein Thema verstehen | selbständig üben |
| Was ist drin? | Erklärungen und kurze Übungen | nur Aufgaben |
| Abgeben? | nein | ja, einmal am Schluss |

> **Nach „Paket abgeben“ kannst du nichts mehr ändern.** Eine Pause ist jederzeit möglich, ohne abzugeben.`),
    A('Kurz-Check', ['lz-e-hilfe', 'lz-e-abgabe'])] };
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
var infOffen = t => /\[…[^\]]*\]/.test(t || '');

async function infLaden() {
  const k = klasseById(window.LUMO_KURS);
  if (!k) { st.infos = null; return; }
  let d = null; try { d = await dget('infos/' + k.id); } catch (e) {}
  /* Kurs mit „Inhalte übernehmen aus …“: Texte kommen als Entwurf mit, damit niemand versehentlich alte Kriterien veröffentlicht */
  if (!d && S.canTeach && k.kopieVon) {
    let a = null; try { a = await dget('infos/' + k.kopieVon); } catch (e) {}
    if (a) { d = { einAus: !!a.einAus }; for (const s in INF_SEITEN) if (a[s]?.text) d[s] = { text: a[s].text, sichtbar: false }; await infSichern(d, k.id).catch(() => {}); }
  }
  st.infos = d || {};
}
function infSichern(d, id) { d.id = d.klasse = id || window.LUMO_KURS; return dset('infos/' + d.id, d); }

/* ---------- Studierende: kompakter Kasten ganz oben im Kurs ---------- */
function infStudent() {
  const I = st.infos || {}, pf = infPfad(st.stud.klasse), r = st.sdoc.pfade?.[INF_ID], n = pf.schritte.length, d = pf.schritte.filter((_, i) => r?.done?.[i]).length, fertig = d === n;
  const S_ = Object.keys(INF_SEITEN).filter(s => I[s]?.text && I[s].sichtbar), auf = S_.includes(st.infAuf) ? st.infAuf : null;
  if (I.einAus && !S_.length) return '';
  const start = I.einAus ? '' : `<button class="${fertig ? '' : 'pri'}" data-act="infStart">${fertig ? 'So arbeitest du mit Lumo' : d ? 'Weiter mit dem Einstieg' : 'Einstieg starten'}</button>`;
  return `<section class="card inf${fertig || I.einAus ? '' : ' infneu'}" aria-label="Start & Infos"><div class="inft">${fertig || I.einAus ? '<h3>Start & Infos</h3>' : `<h3>${d ? 'Dein Einstieg in Lumo' : 'Neu in Lumo? Fang hier an.'}</h3><p class="small">${d ? `${d} von ${n} Schritten` : `Probier in ${n} kurzen Schritten aus, wie Lumo funktioniert.`}</p>`}</div>
  <div class="infb">${start}${S_.map(s => `<button data-act="infAuf" data-v="${s}" aria-expanded="${auf === s}">${INF_SEITEN[s].t}</button>`).join('')}</div>
  ${auf ? `<div class="inftx"><h4>${INF_SEITEN[auf].t}</h4><div class="rtx">${rich(I[auf].text)}</div></div>` : ''}</section>`;
}
/* Hilfe genau dort, wo man sie braucht: unter dem Eingabefeld */
function infTipp(locked) {
  if (locked || st.role !== 'schueler' || st.praes) return '';
  return `<details class="inftipp"><summary>Wie tippe ich das ein?</summary><table class="ptab"><tbody><tr><th>Du meinst</th><th>Du tippst</th></tr>${INF_TIPP.map(z => `<tr><td>${esc(z[0])}</td><td><b>${esc(z[1])}</b></td></tr>`).join('')}</tbody></table></details>`;
}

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
   ${seite('vorwort')}${seite('beurteilung')}</ul></div>
  <div class="card"><h2 class="lzh">Kurzanleitung für Lehrkräfte</h2><p class="small mut infp">Diesen Teil sehen Studierende nicht.</p><ol class="infs">
   ${schritt('Studierende hinzufügen', 'Mit QR-Code, Link oder Namen.', `<a class="btn sm" href="./#kurs=${esc(k.id)}&hinzu">Hinzufügen</a>`)}
   ${schritt('Lernpfad in den Kurs holen', 'In der Übersicht unter „Verfügbare Lernpfade“.', tab('start', 'Zur Übersicht'))}
   ${schritt('Im Unterricht präsentieren', '„▶ Präsentieren“ zeigt den Lernpfad als Folien am Beamer.', tab('pfade', 'Zu den Lernpfaden'))}
   ${schritt('Üben lassen', 'Ein Aufgabenpaket hinzufügen, auf Wunsch mit Abgabefrist.', tab('pakete', 'Zu den Paketen'))}
   ${schritt('Ergebnisse ansehen', 'Wer hat was gelöst, und wo hakt es?', tab('auswertung', 'Zu den Ergebnissen'))}</ol>
   <h3 class="infh">Häufige Fragen</h3>
   ${frage('Was sehen Studierende genau?', 'Klick auf „Testen“ oder oben im Kopf auf „Studierendenansicht“. Mit „Zurück“ kommst du wieder zu deiner Ansicht.')}
   ${frage('Wie verberge ich etwas, das noch nicht dran ist?', 'Im Menü ⋯ neben dem Lernpfad oder Aufgabenpaket auf „Ausblenden“.')}
   ${frage('Kann ich in der Präsentation mitschreiben?', 'Ja. Das Zeichen ✎ bei Fragen und Aufgaben öffnet eine Schreibfläche für Stift, Maus oder Finger.')}
   ${frage('Geht es auch auf Papier?', 'Ja. „Skriptum drucken“ im Menü ⋯ erstellt die Angaben mit Platz zum Rechnen.')}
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
