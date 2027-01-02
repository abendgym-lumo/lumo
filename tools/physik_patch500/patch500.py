# patch500: Physik Oberstufe (Abendgym, Modul 1 und 2 außer Kernphysik, 30.12.2026).
# Animationen (ph500.js, „Messstationen“) und Bilder (ph500b.js) für die neuen Physik-Lernpfade.
# Wiederholbar: python3 patch500.py <master.html>   (auf dem frischen gemeinsamen Master anwenden, dann build_physik.py)
import sys, re, pathlib
M = sys.argv[1]; D = pathlib.Path(__file__).parent; s = open(M, encoding='utf-8').read()
A = (D / 'ph500.js').read_text(encoding='utf-8'); B = (D / 'ph500b.js').read_text(encoding='utf-8')
KA = '/* ---------- Physik Oberstufe (patch500)'; EA = '/* ---------- Ende Physik Oberstufe (patch500) ---------- */\n'
assert A.startswith(KA), 'ph500.js muss mit der Marke beginnen'
A += '\n' + (D / 'ph500v.js').read_text(encoding='utf-8') + EA
KB = ' /* Physik Oberstufe (patch500) */'; EB = ' /* Ende Physik Oberstufe (patch500) */\n'
assert B.startswith(KB), 'ph500b.js muss mit der Marke beginnen'
B += EB
if KA in s:
    a = s.index(KA); s = s[:a] + A + s[s.index(EA) + len(EA):]
else:
    mk = '/* ---------- α, β und γ im Magnetfeld ---------- */'; assert s.count(mk) == 1, 'Marke ANIM'; s = s.replace(mk, A + mk)
if KB in s:
    a = s.index(KB); s = s[:a] + B + s[s.index(EB) + len(EB):]
else:
    mb = ' /* M4 Normalvektorform und Geradengleichung (patch129) */'; assert s.count(mb) == 1, 'Marke BILDER'; s = s.replace(mb, B + mb)
CSS = '''/* patch500 */.ro>sub.pt{position:relative;top:.38em}@media (max-width:480px){.agfrei .phn.phn{white-space:normal}}.anim-ctl.ph-gr{align-items:center}.anim-ctl.ph-gr{gap:6px}.ph-gr>b{min-width:88px;font-size:.92em}.agfrei .merke .ptab.ptab th:has(.tskz){background:#fff}.agfrei .merke:has(>p>.phs),.agfrei .merke:has(>.mformel+.scroll th:nth-child(3)){container-type:inline-size}.agfrei .merke .ptab:has(th:nth-child(3)) :is(th,td){padding-left:8px;padding-right:8px}@media (max-width:480px){.agfrei .merke .ptab:has(th:nth-child(3)) :is(th,td){padding-left:5px;padding-right:5px;font-size:.94em}}@media(max-width:480px){.agfrei .scroll th,.agfrei .scroll td{padding-left:6px;padding-right:6px}}@container (min-width:520px){.agfrei .merke:not(:has(>p>.phs))>.mformel.mformel:has(+.scroll th:nth-child(3)){float:left;min-width:34%;max-width:46%;justify-content:center;margin:16px 12px 8px 0}.agfrei .merke>.mformel:has(+.scroll th:nth-child(3))+.scroll+*{clear:both}.merke>p>.phs{float:right;width:46%;margin:0 0 8px 20px}.merke>p>.phw{width:56%}.merke:has(th:nth-child(3))>p>.phs{width:38%}.merke>p>.phs+br{display:none}}@container (min-width:520px) and (max-width:639px){.agfrei .merke:has(th:nth-child(3))>p>.phs{float:none;width:auto;margin:8px auto}}.ptab.ptab tr:has(.tskz svg[aria-label^="Pfeil: "]){border-top:0}.ptab.ptab .tskz:has(svg[aria-label^="Pfeil: "]){width:104px;margin:0 auto}.ph-ers{border:1.5px dashed #6b8ccb;border-radius:.28em;padding:0 .2em;margin:0 .06em;display:inline-block;line-height:1.25}sub.pt{font-size:.72em;line-height:0;vertical-align:-.28em}.ph-tab{border-collapse:collapse;font-size:14px;margin-top:6px;font-variant-numeric:tabular-nums}.ph-tab td,.ph-tab th{border:1px solid #cfd8dc;padding:2px 8px;text-align:center}.ph-tab th{background:#eef3fb}.praes .ph-tab{font-size:.75em}@media(max-width:480px){.ph-tab{font-size:12px}.ph-tab td,.ph-tab th{padding:2px 4px}}.anim-ctl .ph-wahl[aria-pressed=true]{background:#dfe8f8;color:#1d2b53;box-shadow:inset 0 0 0 2px #1d2b53}.merke .ptab:has(.tskz[style*="172px"]){width:100%;max-width:620px;margin-left:auto;margin-right:auto;table-layout:fixed}.merke .ptab:has(.tskz[style*="172px"]) :is(th,td){background:#fff;font-weight:400;text-align:center;white-space:normal}.merke .ptab:has(.tskz[style*="172px"]) tr:first-child>*{font-weight:700;background:var(--pan2)}.merke.merke .ptab.ptab .tskz[style*="172px"]{max-width:172px!important}.merke.merke .ptab.ptab:has(.tskz[style*="330px"]){width:100%;table-layout:fixed;border:0}.merke.merke .ptab.ptab:has(.tskz[style*="330px"]) :is(td,th,tr){background:none;border:0}.merke.merke .ptab.ptab .tskz[style*="330px"]{width:330px;max-width:min(330px,100%)!important}.ph-ctl button{min-width:44px;font-weight:600}.ph-kn{display:inline-grid}.ph-kn>span,.ph-kn::after{grid-area:1/1}.ph-kn::after{content:attr(data-lang);visibility:hidden;height:0;overflow:hidden}.anim-ctl button.ph-aus{opacity:.45;cursor:default}html.agfrei .anim.frei:not(.anim-gross){position:relative}html.agfrei .anim.frei:not(.anim-gross) .ph-ctl .anim-gb{position:static;margin-left:auto;min-height:36px;padding:4px 12px;font-size:14px;font-weight:600;border-width:1.5px}@media(max-width:520px){.ph-ctl .gb-t{display:none}}html.agfrei .anim.frei:not(.anim-gross)>.anim-gb{position:static;display:block;margin:0 0 6px auto;min-height:36px;padding:4px 12px;font-size:14px;font-weight:600;border-width:1.5px}html.agfrei .anim-gross.frei{font-size:clamp(17px,1.8vw,44px)}html.agfrei .anim-gross.frei .par-info{font-size:.85em}@media(max-width:700px){html.agfrei .anim.anim-gross.frei{padding-bottom:66px}html.agfrei .anim.anim-gross.frei .par-info{margin-right:0}}html:has(.anim-gross.frei){overflow:hidden}@media print{.anim-gb.anim-gb{display:none!important}}
'''
if '/* patch500 */' in s:
    s = re.sub(r'/\* patch500 \*/[^\n]*\n', lambda m: CSS, s, count=1)
else:
    a = '.zv-d{margin:0;padding:8px 12px;'; assert s.count(a) == 1, 'Marke CSS'; s = s.replace(a, CSS + a)
# Bankaufgabe rt-myon-mc: dieselben Zahlen wie im Lernpfad
BANK = [
 ('Myonen entstehen in etwa 20 km Höhe und zerfallen nach rund 2 µs. Ohne Relativitätstheorie kämen sie nur etwa 600 m weit. Trotzdem misst man viele am Erdboden. Warum?',
  'Durch deine Hand fliegt etwa jede Sekunde ein Myon. Entstanden ist es rund 10 km über dir, und es lebt nur 2,2 µs. In dieser Zeit schafft es klassisch gerechnet keine 700 m. Wieso ist es trotzdem da?'),
 ('das Myon lebt bei v = 0,9997 · c rund 41-mal länger und kommt etwa 24,6 km weit. Sicht des Myons: Längenkontraktion, die 20 km sind auf 0,49 km verkürzt.',
  'das Myon lebt bei v = 0,998 · c rund 16-mal länger und kommt etwa 10,4 km weit. Sicht des Myons: Längenkontraktion, die 10 km sind auf 0,63 km verkürzt.'),
]
for a, b in BANK:
    assert s.count(a) + s.count(b) == 1, a[:40]; s = s.replace(a, b)
# Erdbeschleunigung in den älteren Bankaufgaben als Rundung angeben (fachliche Richtigkeit)
for _i in ('b-fallzeit', 'b-waagrecht', 'e-achterbahn', 'e-leistung', 't-e-rechnen'):
    _z = re.search(r"\{id:'" + _i + r"'[^\n]*", s); assert _z, _i
    s = s[:_z.start()] + _z.group(0).replace('g = 10 m/s²', 'g ≈ 10 m/s²') + s[_z.end():]
# Zeichnungen der Physik in Merkboxen: neben die Formeln (Klasse phs), außer BILDER-Eintrag breit:true
_a = 'return`<span class="tskz"${b.mw?'
_b = 'return`<span class="tskz${/^ph-/.test(n)&&!b.breit?" phs"+(b.w>=380?" phw":""):""}"${b.mw?'
s, _n = re.subn(r'return`<span class="tskz(?:\$\{/\^ph-/[^`]*?:""\})?"\$\{b\.mw\?', lambda m: _b, s)
assert _n == 1, 'skzHTML %d' % _n
# Formelzeichen mit Unterstrich (F_G, E_kin, λ_max) tiefgestellt, nur auf der Physik-Seite; Bilder zusätzlich mit echtem Minus
TIEF = '''/* patch500 tief */const phErs=h=>String(h).indexOf('⟦')<0?h:String(h).replace(/⟦/g,'<span class="ph-ers">').replace(/⟧/g,'</span>'),phTief=(h,f)=>phErs(phTief0(h,f)),phTief0=(h,f)=>window.LZFACH!=='Physik'||String(h).indexOf('_')<0?h:String(h).split(/(<[^>]*>)/).map((t,i)=>i%2?t:t.replace(/(^|[^\\wäöüÄÖÜß])([A-Za-zλνηρσμΔΦ])_([A-Za-zÄÖÜäöüß]{1,11})/g,(m,v,a,b)=>v+a+(f?f(b):'<sub class="pt">'+b+'</sub>'))).join('');
const svTief=t=>window.LZFACH!=='Physik'?t:String(phTief(t,b=>'<tspan dy="0.25em" font-size="75%">'+b+'</tspan><tspan dy="-0.19em">\\u200b</tspan>')).replace(/(^|[\\s(=])-(?=\\d)/g,'$1−');
'''
if '/* patch500 tief */' in s:
    a = s.index('/* patch500 tief */'); b = s.index('const rT=', a); s = s[:a] + TIEF + s[b:]
else:
    a = 'const rT=h=>pktNW(absU(rT0(h))),'; assert s.count(a) == 1, 'Marke rT'; s = s.replace(a, TIEF + 'const rT=h=>phTief(pktNW(absU(rT0(h)))),')
    a = '${o.bg?4:0}">${t}</text>`;'; assert s.count(a) == 1, 'Marke svgT'; s = s.replace(a, '${o.bg?4:0}">${svTief(t)}</text>`;')
# Gleichungskette in einer Zeile: "~ s = A [[+]] = B [[+]] = C", jeder weitere Teil kommt erst per Klick (Johannes 31.12., 00:04)
def kette():
    global s
    if '/* patch500 kette */' in s: return
    for a, b in [
      ("z[2])?ks[i-1]:++K));const kl=ks[ks.length-1];",
       '''z[2])?ks[i-1]:++K);/* patch500 kette */kt.push(MK?[]:z[2].split('[[+]]').slice(1).map(()=>++K))});const kl=ks[ks.length-1],rxH=(t,i)=>t.split('[[+]]').map((x,j)=>j?`<span${kt[i][j-1]?` data-k="${kt[i][j-1]}"`:''}>${richInline(x.trim())}</span>`:richInline(x.trim())).join(' ');'''),
      ("const ks=[];rows.forEach((z,i)=>ks.push(!i||MK?0", "const ks=[],kt=[];rows.forEach((z,i)=>{ks.push(!i||MK?0"),
      ('<span class="rx"${a}>${richInline(r[2])}</span><span class="ro"${b||a}>', '<span class="rx"${a}>${rxH(r[2],i)}</span><span class="ro"${b||a}>'),
      ('<span class="rx rx2"${a}>${richInline(r[2])}</span>', '<span class="rx rx2"${a}>${rxH(r[2],i)}</span>'),
    ]:
        assert s.count(a) == 1, (s.count(a), a[:60]); s = s.replace(a, b)
kette()
# Formeln brechen in Tabellen, Merkboxen und Texten nicht um (Johannes 2.1.2027, 16:25: „keine unnötigen Zeilenumbrüche bei den Formeln“); lange nur vor einem =
NOWRAP = r"""/* patch500 nowrap */let phNwE;const phNwR=(()=>{const E='(?:kWh|kJ|MJ|GJ|MeV|eV|kHz|MHz|GHz|Hz|hPa|Pa|kg|km|cm|mm|nm|µm|min|kN|kW|MW|GW|kV|mA|nC|µC|pc|AE|Lj|rad|Wb|°C|[gmshNJWVACFTKΩ%])(?:[²³]|/[A-Za-z]+[²³]?)*(?![\\wäöüÄÖÜß])',Z='[−-]?\\d[\\d.,⁰¹²³⁴-⁹⁻]*(?: '+E+')?',B='(?:\\[\\[[^\\[\\]|]*\\|[^\\[\\]]*\\]\\]|√\\((?:[^()\\n]|\\([^()\\n]*\\))*\\)|'+Z+'|(?:\\[[^\\[\\]\\s]*\\]|[^\\s|*\\[\\]„“(),.;:?!]|,(?=\\d))+|\\((?:[^()\\n*|]|\\([^()\\n]*\\)){1,14}\\))+'; phNwE=new RegExp('(\\d) (?='+E+')','g');return new RegExp('(?<![^\\s(„])'+B+'(?: ?(?: '+E+')?(?: [=≈·+−:/<>≤≥] )'+B+')+(?: '+E+')?(?: \\([A-ZÄÖÜa-zäöü]+\\))?','g')})();
const phNwM=x=>{x=String(x);if(window.LZFACH!=='Physik'||x.length>600)return x;const NE=q=>x.length<15?q:q.replace(phNwE,'$1\u00a0');/* Zahl und Einheit bleiben zusammen, außer in reinen Zahlenzellen */if(!/ [=≈·] /.test(x))return NE(x);const L=q=>q.replace(/\[\[([^|\]]*)\|([^\]]*)\]\]/g,(m,a,b)=>a.trim().length>b.trim().length?a.trim():b.trim()).replace(/_/g,'').length,e=q=>(L(q)>11?'\u0007':'\u0005')+q+'\u0006',w=q=>/ [=≈] /.test(q)&&L(q)>11?'\u0007'+q.split(/ (?=[=≈] )/).map(e).join(' ')+'\u0006':e(q);/* \u0007: am Handy darf vor = umgebrochen werden */
  return NE(x.replace(phNwR,m=>{if(!/ [=≈·] /.test(m))return m;if(L(m)<=32)return w(m);const P=m.split(/ (?=[=≈] )/);if(P.length>1&&L(P[0]+' '+P[1])<=32)P.splice(0,2,P[0]+' '+P[1]);return P.map(q=>L(q)<=32?w(q):q).join(' ')}))};
const phNw=h=>String(h).replace(/\u0005/g,'<span class="pkt-nw">').replace(/\u0007/g,'<span class="pkt-nw phn">').replace(/\u0006/g,'</span>');
"""
if '/* patch500 nowrap */' in s:
    a = s.index('/* patch500 nowrap */'); b = s.index('function richInline(t)', a); s = s[:a] + NOWRAP + s[b:]
else:
    a = 'function richInline(t){'; assert s.count(a) == 1, 'richInline'; s = s.replace(a, NOWRAP + a)
    for a, b, n in [("umbrZ(richInline(ohne(c)))", "phNw(umbrZ(richInline(phNwM(ohne(c)))))", 2),
                    ("'<p>'+g.ls.map(l=>umbrH(richInline(l))).join('<br>')", "'<p>'+g.ls.map(l=>phNw(umbrH(richInline(phNwM(l))))).join('<br>')", 1),
                    ("<li>${umbrH(richInline(x[2]))}</li>", "<li>${phNw(umbrH(richInline(phNwM(x[2]))))}</li>", 1),
                    (">${rT(esc(c))}</th>`:`<td>${rT(esc(c))}</td>`", ">${phNw(rT(esc(phNwM(c))))}</th>`:`<td>${phNw(rT(esc(phNwM(c))))}</td>`", 1)]:
        assert s.count(a) == n, (s.count(a), a); s = s.replace(a, b)
# Vollbild-Knopf an jeder Animation, auch ohne Präsentieren (Johannes 30.12., 23:35). Nur auf der Physik-Seite (html.agfrei, .anim.frei).
def ers(a, b, n=1):
    global s
    if b in s and (a not in b or s.count(b) == n): return
    assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
if '/* patch500 vollbild */' not in s:
    a = s.index('.praes .anim{position:relative}.praes .anim .anim-gb{'); b = s.index('/* patch_skizze_praes */', a)
    s = s[:a] + s[a:b].replace('.praes .anim', ':is(.praes,.agfrei) .anim') + s[b:]
    ers("function animGrossKnopf(el){if(!el.closest('.praes')||!el.showPopover)return;const b=document.createElement('button');b.type='button';b.className='anim-gb';",
        "/* patch500 vollbild */if(window.LZFACH==='Physik')document.documentElement.classList.add('agfrei');\n"
        "function animGrossKnopf(el){const frei=!el.closest('.praes');if(frei&&window.LZFACH!=='Physik'||!el.showPopover)return;if(frei)el.classList.add('frei');const b=document.createElement('button');b.type='button';b.className='anim-gb';")
    ers("aGrossZu():aGrossAuf(el));el.prepend(b);aGrossText(b,false)}\n/* patch_skizze_praes", "aGrossZu():aGrossAuf(el));const z=frei&&el.querySelector('.ph-ctl');z?z.append(b):el.prepend(b);aGrossText(b,false)}\n/* patch_skizze_praes")
    ers("  b.textContent=auf?'✕ Verkleinern':'⤢';b.title=auf?'Zurück zur Folie (Esc)':'Animation vergrößern';b.setAttribute('aria-label',auf?'Animation verkleinern':'Animation vergrößern')}",
        "  const frei=b.closest('.anim')?.classList.contains('frei');b.innerHTML=auf?'✕ Verkleinern':frei?'⤢<span class=\"gb-t\"> Vollbild</span>':'⤢';b.title=auf?(frei?'Zurück zum Lernpfad (Esc)':'Zurück zur Folie (Esc)'):'Animation vergrößern';b.setAttribute('aria-label',auf?'Animation verkleinern':frei?'Animation im Vollbild':'Animation vergrößern')}")
    ers("function aGrossAuf(el){if(aGross())return;const pr=el.closest('.praes'),b=el.querySelector('.anim-gb');\n  el._y=pr.scrollTop;",
        "function aGrossAuf(el){if(aGross())return;const frei=el.classList.contains('frei'),pr=el.closest('.praes')||document.body,b=el.querySelector('.anim-gb');\n  el._y=frei?window.scrollY:pr.scrollTop;")
    ers("  aGrossText(b,true);aGrossPass();b.focus({preventScroll:true})}",
        "  aGrossText(b,true);aGrossPass();b.focus({preventScroll:true});if(frei){aGrossFrei=el;requestAnimationFrame(()=>requestAnimationFrame(aGrossPass));if(!document.fullscreenElement)document.documentElement.requestFullscreen?.()?.then(()=>{el._fs=true;if(aGross()!==el)document.exitFullscreen().catch(()=>{})}).catch(()=>{})}}\n"
        "/* ohne Präsentieren: Esc, Vollbild-Ende oder ein neu gezeichneter Lernpfad schließen die große Ansicht */\n"
        "let aGrossFrei=null;const aGrossRest=()=>{const el=aGrossFrei;if(!el||el.isConnected)return;aGrossFrei=null;el._inert.forEach(x=>{x.inert=false});if(el._fs&&document.fullscreenElement)document.exitFullscreen().catch(()=>{})};\n"
        "document.addEventListener('keydown',e=>{if(aGrossFrei&&e.key==='Escape'&&!e.defaultPrevented){e.preventDefault();aGrossZu()}});\n"
        "document.addEventListener('fullscreenchange',()=>{if(!document.fullscreenElement&&aGrossFrei?._fs)aGrossZu()});")
    ers("aGrossText(b,false);b.focus({preventScroll:true});el.closest('.praes').scrollTop=el._y}",
        "aGrossText(b,false);b.focus({preventScroll:true});if(!el.classList.contains('frei')){el.closest('.praes').scrollTop=el._y;return}\n"
        "  aGrossFrei=null;const y=el._y,hin=()=>window.scrollTo({top:y,behavior:'instant'});hin();if(el._fs&&document.fullscreenElement)document.exitFullscreen().catch(()=>{});if(el._fs)window.addEventListener('resize',()=>requestAnimationFrame(hin),{once:true});el._fs=false}")
    ers("requestAnimationFrame(()=>{anP=false;animStart();bildGrossKnopf()})", "requestAnimationFrame(()=>{anP=false;aGrossRest();animStart();bildGrossKnopf()})")
open(M, 'w', encoding='utf-8').write(s); print('patch500 ok')
