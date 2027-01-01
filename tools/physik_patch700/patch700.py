"""patch700: Physik Unterstufe (2. bis 4. Klasse, AHS und Mittelschule), ab 01.01.2027.
Aufruf: python3 patch700.py <master.html>   (frischer gemeinsamer Master mit patch500, davor patch400.py der Mathematik-Unterstufe)
Setzt alle *.js dieses Ordners (Animationen pu…, Bilder 'pu-…') in einen Block vor „const pfNr=pf=>“, dazu CSS und gestufte Hilfen. Wiederholbar."""
import sys, re, pathlib
M = sys.argv[1]; D = pathlib.Path(__file__).parent; s = open(M, encoding='utf-8').read()
assert '/* patch500 */' in s and '/* patch400' in s, 'zuerst patch500 und patch400'
def rep(a, b):
    global s
    if b in s: return
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
A = '\n'.join(f.read_text(encoding='utf-8') for f in sorted(D.glob('*.js')))
from collections import Counter
DO = [n for n, z in Counter(re.findall(r'^ANIM\.(\w+)=', A, re.M)).items() if z > 1]; assert not DO, ('Animation doppelt', DO)
KA = '/* ---------- Physik Unterstufe (patch700'; EA = '/* ---------- Ende Physik Unterstufe (patch700) ---------- */\n'
assert A.startswith(KA); A += EA
if KA in s:
    a = s.index(KA); s = s[:a] + A + s[s.index(EA) + len(EA):]
else:
    mk = "const pfNr=pf=>pf?"; assert s.count(mk) == 1; s = s.replace(mk, A + mk)
CSS = '''/* patch700 */.pu-quiz .par-f{min-height:2.6em}.pu-quiz .par-v{min-height:2.8em}.par-v.pu-ok{color:#17703d;font-weight:600}.par-v.pu-no{color:#a5281b;font-weight:600}.anim-ctl button.pu-r{background:#dff3e4;border-color:#1e8449;color:#145a32;font-weight:700}.anim-ctl button.pu-f{background:#fdeceb;border-color:#b3261e;color:#8e1b12}.par-g [data-pk]:focus-visible{outline:3px solid #f5b800;outline-offset:2px}.pu .rtx .ptab td:not(:has(svg)),.pu #skBlatt .ptab td:not(:has(svg)){text-align:left}.pu .rtx .ptab td:empty,.pu #skBlatt .ptab td:empty{min-width:2.8em}@media(max-width:480px){.pu .rtx .ptab td:empty{min-width:1.9em}}.fb.warn .hilf+.hilf{margin-top:8px;padding-top:8px;border-top:1px dashed #d9b75a}
'''
if '/* patch700 */' in s: s = re.sub(r'/\* patch700 \*/[^\n]*\n', lambda m: CSS, s, count=1)
else:
    a = '.zv-d{margin:0;padding:8px 12px;'; assert s.count(a) == 1; s = s.replace(a, CSS + a)
# Klasse pu am Dokument: Kurs der Unterstufe (Tabellen mit Sätzen linksbündig)
rep("function renderPfad(){", "function renderPfad(){document.documentElement.classList.toggle('pu',window.LZFACH==='Physik'&&tSek(curPfad())===1);")
# Gestufte Hilfen: t.hint = erste Hilfe, t.hilf = weitere (Array). Jeder Klick zeigt eine mehr.
rep("const pfNrB=pf=>", """/* patch700 hilfen */const hilfA=t=>[t.hint,...(t.hilf||[])].filter(Boolean),hilfK=(t,n)=>{const A=hilfA(t);return A.length<2?null:n>=A.length?'':n?`Noch eine Hilfe (${n+1} von ${A.length})`:`Hilfe (1 von ${A.length})`},hilfH=(t,I,n)=>{const A=hilfA(t);return A.length<2?`<div class="fb warn"><b>Hinweis</b>${tpl(t.hint,I.vals||{},{})}</div>`:`<div class="fb warn">${A.slice(0,n).map((h,i)=>`<div class="hilf"><b>Hilfe ${i+1}</b>${tpl(h,I.vals||{},{})}</div>`).join('')}</div>`};
const pfNrB=pf=>""")
rep("${!r.ok&&t.hint?`<button data-act=\"pfHint\" data-v=\"${esc(t.id)}\">Hinweis</button>`:''}", "${!r.ok&&t.hint&&hilfK(t,st.pfHint[t.id]||0)!==''?`<button data-act=\"pfHint\" data-v=\"${esc(t.id)}\">${hilfK(t,st.pfHint[t.id]||0)||'Hinweis'}</button>`:''}")
rep("${st.pfHint[t.id]&&!r.ok?`<div class=\"fb warn\"><b>Hinweis</b>${tpl(t.hint,I.vals||{},{})}</div>`:''}", "${st.pfHint[t.id]&&!r.ok?hilfH(t,I,st.pfHint[t.id]):''}")
rep("pfHint:v=>{st.pfHint[v]=1;render()},", "pfHint:v=>{st.pfHint[v]=(st.pfHint[v]||0)+1;render()},")
rep("${t.hint&&!r.ok?`<button data-act=\"sHint\">${r.h?'Hinweis':'Hinweis anzeigen'}</button>`:''}", "${t.hint&&!r.ok&&hilfK(t,r.h||0)!==''?`<button data-act=\"sHint\">${hilfK(t,r.h||0)||(r.h?'Hinweis':'Hinweis anzeigen')}</button>`:''}")
rep("${r.h&&!r.ok&&t.hint?`<div class=\"fb warn\"><b>Hinweis</b>${tpl(t.hint,I.vals||{},{})}</div>`:''}", "${r.h&&!r.ok&&t.hint?hilfH(t,I,r.h):''}")
rep("const r=curRec(t);if(!r.h){r.h=1;saveStudent()}render()},", "const r=curRec(t);if((r.h||0)<hilfA(t).length){r.h=(r.h||0)+1;saveStudent()}render()},")
open(M, 'w', encoding='utf-8').write(s); print('patch700 ok')
