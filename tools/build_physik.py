#!/usr/bin/env python3
"""Baut physik.html aus dem Claude-Prototyp (physikapp/index.html).
Aufruf: python3 tools/build_physik.py PFAD/ZUM/prototyp.html
Ersetzt claude-spezifische Teile durch Lumo-Gegenstücke (Anmeldung über Lumo, lokale Bibliotheken, Browser-Download)."""
import sys, re, pathlib

src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
out = src

def rep(old, new, count=1):
    global out
    n = out.count(old)
    if n < 1:
        sys.exit("nicht gefunden: " + old[:80])
    out = out.replace(old, new) if count == 0 else out.replace(old, new, count)

# Titel, keine Google Fonts (Datenschutz), Suche-Meta weg
rep("<title>Physik üben – Abendgymnasium</title>", "<title>Physik – Lumo</title>")
out = re.sub(r'<meta name="claude:search"[^>]*>\n?', "", out)
out = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">\n?', "", out)
out = re.sub(r'<link href="https://fonts.googleapis.com/[^"]*" rel="stylesheet">\n?', "", out)

# Bibliotheken lokal statt CDN
rep("https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js", "vendor/jszip.min.js")
rep("https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js", "vendor/qrcode.js")

# Beitrittslinks zeigen auf Lumo
rep("const APP_URL='https://claude.ai/artifact/L6a2ZAK6JmENBNhD6ho1bw';",
    "const APP_URL=new URL('./',location.href).href;")

LUMO_CSS = """
:root{color-scheme:light;--bg:#ffffff;--ink:#1f2430;--mut:#5b6275;--pan:#f5f6fa;--pan2:#e7e9f2;--line:#dfe2ec;--acc:#2c3e7a;--band:#1d2b53;--gold:#ffd166}
body{font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;background:#fff}
header{background:linear-gradient(120deg,#1d2b53,#2c3e7a)}
.hin{padding-top:12px}
.lztop{display:flex;align-items:center;flex-wrap:wrap;gap:10px 14px;margin-bottom:8px;font-size:14px}
.lzback{display:inline-flex;align-items:center;min-height:40px;box-sizing:border-box;padding:7px 16px;border-radius:999px;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.4);color:#fff;text-decoration:none;font-size:15px;font-weight:600;margin-left:6px}
.lzback:hover{background:rgba(255,255,255,.26)}
.lzkopf{display:flex;align-items:flex-end;justify-content:space-between;flex-wrap:wrap;gap:0 20px}
.lztitel{padding-bottom:12px;min-width:0}
@media(max-width:640px){#lzWho{display:none}.lzback{margin-left:0}}
.lzbrand{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none}
.lzbrand svg{position:static;width:34px;height:34px;flex:none}.lzbrand b{display:block;font-size:20px;line-height:1.1}.lzbrand small{display:block;opacity:.8;font-size:12px}
#lzWho{opacity:.85}
#lzWahl select{width:auto;min-height:0;padding:5px 10px;font-size:14px;background:rgba(255,255,255,.12);color:#fff;border-color:rgba(255,255,255,.3)}
#lzWahl option{color:#1f2430}
.lzfach{margin:0;font-size:12px;letter-spacing:.08em;text-transform:uppercase;opacity:.75}
header h1{font-size:clamp(22px,2.8vw,28px);margin:0 0 2px;line-height:1.15}
header .sub{margin:0;font-size:14px;opacity:.85}
nav button[aria-current=true]{background:#fff}
#store{background:rgba(255,255,255,.14)}
button.pri{background:#1d2b53;border-color:#1d2b53;color:#fff}
:focus-visible{outline-color:var(--gold)}
.lztabs{gap:0;border-bottom:1px solid var(--line);margin-bottom:22px!important}
.lztabs button,.lztabs a{border:0;border-radius:0;background:none!important;color:var(--mut);font-weight:500;padding:10px 14px;min-height:0;border-bottom:3px solid transparent;margin-bottom:-1px;text-decoration:none;font-size:15px}
.lztabs button.pri{color:var(--ink);border-bottom-color:#1d2b53;font-weight:600}
.lztabs button:hover,.lztabs a:hover{color:var(--ink)}
.lztabs .sp{flex:1}
.lztabs a.lzgear{margin-left:auto;font-size:20px;line-height:1;padding:8px 12px;color:var(--mut)}
.lzseg{display:inline-flex;border:1px solid var(--line);border-radius:10px;overflow:hidden;margin:-6px 0 18px}
.lzseg button{border:0;border-radius:0;background:#fff;color:var(--ink);font-weight:500;min-height:38px;padding:7px 16px;font-size:15px}
.lzseg button+button{border-left:1px solid var(--line)}
.lzseg button.pri{background:#1d2b53;color:#fff;font-weight:600}
.lztabs button[aria-current=page]{color:var(--ink);border-bottom-color:#1d2b53;font-weight:600}
h2.lzh{font-size:17px;margin:0 0 10px}
.lzgrid .thh{font-size:15px}.lzgrid .thgr{margin:0 0 10px}
.lzqa{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:16px}
.lzqa button,.lzqa a.btn{min-height:40px;padding:7px 14px;font-size:15px;font-weight:600}
.lzqa .sp{flex:1}
.lzmehr{position:relative}.lzmehr summary{list-style:none;cursor:pointer;min-height:34px;min-width:34px;padding:4px 10px;border:1px solid var(--line);border-radius:8px;background:#fff;font-weight:700;font-size:16px;line-height:24px;text-align:center}.lzmehr summary::-webkit-details-marker{display:none}.lzmehr[open] summary{border-color:#1d2b53}
.lzmenu{position:absolute;right:0;top:calc(100% + 4px);z-index:5;background:#fff;border:1px solid var(--line);border-radius:10px;box-shadow:0 6px 18px rgba(0,0,0,.14);padding:6px;width:max-content;max-width:80vw}.lzmenu button{display:block;width:100%;text-align:left;min-height:36px;font-size:14px;white-space:normal}.lzmenu button:not(.dng){border-color:transparent;background:transparent}.lzmenu button:not(.dng):hover{background:#eef1f8}
.lzneu{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;margin-top:12px;padding:10px 12px;border-radius:10px;font-size:15px}
.lzneu{background:#fff6dd;border:1px solid #e2c77e}
.lzgrid{display:grid;gap:14px;align-items:start}
.lzverf{border-radius:16px}.lzbh{display:flex;flex-wrap:wrap;gap:4px 14px;align-items:baseline}.lzbh h2{margin:0;font-size:21px}.lzbh .lzbn{font-size:15px;font-weight:500}
.lzqa+.lzneu,.lzneu+.lzneu{margin:0 0 12px}
.lzverf{margin-top:44px;background:#eceef2;padding:14px 18px}.lzverf>.lzbh h2{color:#3f4659}.lzverf>.lzbh .thtog{font-size:inherit}.lzverf .lzbn,.lzverf .mut,.lzverf .thn,.lzverf h4.lzvq{color:#535a6b}.lzgrid[hidden]{display:none}.lzverf>.lzgrid{margin-top:10px;gap:14px 34px}.lzverf .card{background:none;border:0;border-radius:0;padding:0}
.lzverf h4.lzvq{font-size:14px;margin:10px 0 2px}.lzverf .lzvk{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:2px}.lzverf .lzvk h3{margin:0;flex:1}.lzverf .lzvk button.sm{min-height:34px;padding:6px 12px;font-size:14px}.lzverf .lzvinf{flex:1 1 100%;margin:0}
.lzverf .lzlist{gap:0}.lzverf .lzlist li{background:none;border:0;border-top:1px solid #cdd1db;border-radius:0;padding:7px 2px}.lzverf .lzlist b{font-weight:600}.lzverf .lzlist li button.sm{background:transparent;border-color:#a9b0c0}.lzverf .lzlist li button.sm:hover{background:#fff}.lzleer{margin:0}
h3.lzh{font-size:17px;margin:0 0 10px}
@media(min-width:1000px){.lzgrid.lz1{grid-template-columns:minmax(0,1fr)!important}.lzgrid.lz1 .lzlist{grid-template-columns:repeat(2,minmax(0,1fr));column-gap:34px}.lzverf>.lzgrid{grid-template-columns:repeat(2,minmax(0,1fr))}.lzgrid{grid-template-columns:minmax(0,1.4fr) minmax(0,1fr)}.lzgrid .lzbtns{flex-wrap:nowrap;flex-shrink:0}.lzgrid .lzlist li>span:first-child{min-width:0;flex:1 1 200px}
.lzlist li{flex-wrap:wrap}}
@media(max-width:640px){.lzgrid .lzlist li{flex-direction:column;align-items:stretch}.lzgrid .lzbtns{justify-content:flex-start}}
.qa{display:grid;gap:10px}
.qa button,.qa a{display:flex;flex-direction:column;align-items:flex-start;gap:2px;text-align:left;background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 14px;color:var(--ink);text-decoration:none;font:inherit;min-height:0;width:100%}
.qa button:hover,.qa a:hover{border-color:#2c3e7a}
.qa span{font-size:14px;color:var(--mut)}
.kpi{font-size:40px;font-weight:700;margin:0;line-height:1.1}
.lzlist{display:grid;gap:8px;margin:0;padding:0;list-style:none}
.lzlist li{display:flex;justify-content:space-between;gap:10px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:10px;padding:10px 12px}
.lzlist li.aus{border-style:dashed;background:#fafafc}
.lzbtns{display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end}
.lzbtns button.sm{min-height:34px;padding:6px 12px;font-size:14px;border-radius:8px}
/* Kompakter Kopf in einer Zeile (Johannes 23.12.: blauer Bereich sparsam, damit viel Inhalt sichtbar ist) */
.hin{display:flex;align-items:center;flex-wrap:wrap;gap:8px 14px;padding:8px 20px}
.lztop,.lzkopf{display:contents}
.lzbrand{order:1}.lzbrand svg{width:28px;height:28px}.lzbrand b{font-size:17px}#lzSchule{display:none}
.lzback{order:2;margin-left:0;min-height:34px;padding:4px 14px;font-size:14px}
.lztitel{order:3;display:grid;grid-template-columns:auto 1fr;column-gap:6px;align-items:baseline;padding:0;min-width:0;line-height:1.2}
.lzfach{grid-row:1;grid-column:1;font-size:11px}
header .sub{grid-row:1;grid-column:2;font-size:12px;white-space:nowrap}
header .sub:not(:empty)::before{content:'· '}
header h1{grid-row:2;grid-column:1/3;font-size:20px;margin:0;line-height:1.2;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.lztop .sp{order:4;flex:1}
#lzWahl{order:5}#lzWho{order:7;font-size:13px}
.lzab{order:8;display:inline-flex;align-items:center;gap:6px;min-height:34px;min-width:34px;box-sizing:border-box;padding:4px 12px;border-radius:10px;background:rgba(255,255,255,.15);color:#fff;text-decoration:none;font-size:13px}
.lzab:hover{background:rgba(255,255,255,.26)}
header .lzab svg{position:static;width:18px;height:18px;opacity:1;flex:none}
header .lzbrand svg{opacity:1}
@media(max-width:640px){.lzabt{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}.lzab{padding:4px 8px;order:2;margin-left:auto}.lztitel{flex-basis:100%}}
header nav{order:6;display:flex;align-items:center;flex-wrap:wrap;gap:6px}
header nav button{min-height:34px;padding:4px 14px;border-radius:999px;font-size:14px;background:rgba(255,255,255,.12)}
header nav button[aria-current=true]{background:#fff;color:#1d2b53;font-weight:600}
header #store{font-size:12px;padding:3px 10px}
a.lzhome{color:inherit;text-decoration:none}a.lzhome:hover{text-decoration:underline}
@media(max-width:640px){header #store{display:none}}
"""

# Kopf im Lumo-Design: Marke (zurück zu Lumo), Kursname, Kurswechsel; kein Wurfbild
out = re.sub(r'<header>\n<svg viewBox="0 0 560 220".*?</svg>\n', '<header>\n', out, count=1, flags=re.S)
out = re.sub(r'<div class="hin">\n<h1>Physik üben</h1>\n<p class="sub">[^<]*</p>',
  '<div class="hin">\n<div class="lztop"><a class="lzbrand" href="./" title="Zur Lumo-Startseite"><svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="15" fill="#ffffff22"/><path d="M20 7a9 9 0 1 0 5 14A10 10 0 0 1 20 7z" fill="#ffd166"/></svg><span><b>Lumo</b><small id="lzSchule">Abendgymnasium Linz</small></span></a><a class="lzback" href="./">← Alle Kurse</a><span class="sp"></span><span id="lzWahl"></span><span id="lzWho"></span><a class="lzab" href="./#abmelden" title="Abmelden"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 4H6a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h4"/><path d="M15 16l4-4-4-4"/><path d="M19 12H9"/></svg><span class="lzabt">Abmelden</span></a></div>\n<div class="lzkopf"><div class="lztitel"><p class="lzfach" id="lzFach">Physik</p><h1 id="lzName">Physik</h1>\n<p class="sub" id="lzInfo"></p></div>', out, count=1)
if 'id="lzName"' not in out: sys.exit("Kopf nicht ersetzt")
rep('</nav>\n</div>\n</header>', '</nav>\n</div>\n</div>\n</header>')
rep("</style>", LUMO_CSS + "\n</style>")

# Lumo-Brücke: Sitzung aus Lumo lesen, Download-Ersatz, keine KI im Browser
bridge = r'''<script>
/* Lumo-Brücke: Die Anmeldung passiert in Lumo (index.html). Lumo legt die Sitzung in localStorage ab. */
(function(){
  var s=null;try{s=JSON.parse(localStorage.getItem('lumo.sitzung')||'null')}catch(e){}
  if(!s||!s.email||(Date.now()-(s.ts||0))>12*3600*1000){location.replace('./');return}
  window.LUMO_SITZUNG=s;
  /* Physik-Kurse aus Lumo werden zu den Klassen der Physik-Werkzeuge (Kurs-ID = Klassen-ID) */
  /* Neuere Version online? Dann einmal mit neuer ?v= laden (umgeht den Browser-Zwischenspeicher) */
  try{var qv=new URLSearchParams(location.search).get('v')||'';fetch('version.json?x='+Date.now(),{cache:'no-store'}).then(function(r){return r.ok?r.json():null}).then(function(j){
    if(!j||!j.v||String(j.v)<=qv)return;var k='lumo.neuGeladen.w.'+j.v;if(sessionStorage.getItem(k))return;sessionStorage.setItem(k,'1');
    var u=new URL(location.href);u.searchParams.set('v',j.v);location.replace(u.href)}).catch(function(){})}catch(e){}
  window.LZFACH='Physik';
  window.LUMO_KL=(s.kurse||[]).filter(function(k){return k&&typeof k==='object'&&k.fach===LZFACH&&k.id}).map(function(k){
    return{id:String(k.id),name:String(k.name||k.id)+(k.archiviert?' (archiviert)':''),modul:+k.modul||1,label:String(k.label||('Modul '+(+k.modul||1))),l:String(k.l||'Studierende'),e:String(k.e||'Studierende:r'),code:String(k.id),themen:Array.isArray(k.themen)?k.themen.map(String):[],archiviert:!!k.archiviert,kopieVon:k.kopieVon?String(k.kopieVon):'',voll:!!k.voll,
      /* Schulstufe: 1 = Mittelschule/Unterstufe (eigene Aufgaben), 2 = Oberstufe/Abendgymnasium (eingebaute Aufgabenbank) */
      stufe:k.stufe==='Klasse'||(!k.stufe&&k.schulart&&k.schulart!=='abendgym')?'Klasse':'Modul',nr:+k.nr||+k.modul||1,
      sek:k.sek!=null?(+k.sek===1?1:2):(k.schulart==='ms'?1:2),
      stufen:k.stufen&&typeof k.stufen==='object'?Object.keys(k.stufen).reduce(function(o,n){if(Array.isArray(k.stufen[n]))o[n]=k.stufen[n].map(String);return o},{}):null}
  }).sort(function(a,b){return (a.archiviert-b.archiviert)||a.name.localeCompare(b.name,'de')});
  var q=new URLSearchParams(location.search);
  window.LUMO_KURS=q.get('kurs')||((window.LUMO_KL.find(function(k){return !k.archiviert})||window.LUMO_KL[0])||{}).id||'';
  /* Begriffe der Schulart des Kurses: Studierende (Abendgymnasium) oder Schüler:innen (Tagesschule) */
  var K0=window.LUMO_KL.find(function(k){return k.id===window.LUMO_KURS})||window.LUMO_KL[0];
  window.LZ_B={l:K0?K0.l:'Studierende',e:K0?K0.e:'Studierende:r'};
  window.LZB=function(html){var b=window.LZ_B;
    /* Eingabefelder (textarea, value) bleiben unverändert, damit gespeicherte Texte nicht umgeschrieben werden */
    return String(html).split(/(<textarea[\s\S]*?<\/textarea>|value="[^"]*")/).map(function(t,i){if(i%2)return t;
      if(b.l==='Studierende')return t.replace(/\b(die|den|der|alle|allen|deine|ihre|Ihre|eure|keine|beide|unsere)\s+Schüler:innen/g,'$1 Studierenden').replace(/Schüler:innen/g,'Studierende').replace(/Schüler:in\b/g,'Studierende:r');
      return t.replace(/Studierende:r/g,b.e).replace(/Studierenden?\b/g,b.l)}).join('')};
  document.addEventListener('DOMContentLoaded',function(){
    var K=window.LUMO_KL.find(function(k){return k.id===window.LUMO_KURS});
    var $i=function(id){return document.getElementById(id)};
    $i('lzFach').textContent=LZFACH;
    $i('lzName').textContent=K?K.name.replace(' (archiviert)',''):LZFACH;
    /* Kursname = Link zur Übersicht des Kurses (Johannes 23.12., 17:47) */
    if(K){var nm=$i('lzName'),la=document.createElement('a'),lu=new URL(location.href);lu.searchParams.set('tab','start');la.href=lu.pathname+lu.search;la.className='lzhome';la.dataset.act='lzHome';la.title='Zur Übersicht des Kurses';la.textContent=nm.textContent;nm.replaceChildren(la)}
    $i('lzInfo').textContent=K?[K.label,K.archiviert?'archiviert':''].filter(Boolean).join(' · '):'Noch kein Kurs';
    if(s.schule)$i('lzSchule').textContent=s.schule;
    if($i('ns'))$i('ns').textContent=window.LZ_B.l==='Studierende'?'Studierendenansicht':'Ansicht '+window.LZ_B.l; /* Johannes 23.12., 17:24 */
    $i('lzWho').textContent=s.email;
    document.title=(K?K.name+' – ':'')+'Lumo';
    if(s.lehrkraft&&window.LUMO_KL.length>1){
      var sel=document.createElement('select');sel.setAttribute('aria-label','Kurs wechseln');
      window.LUMO_KL.forEach(function(k){var o=document.createElement('option');o.value=k.id;o.textContent=k.name;if(k.id===window.LUMO_KURS)o.selected=true;sel.appendChild(o)});
      sel.addEventListener('change',function(){var u=new URL(location.href);u.searchParams.set('kurs',sel.value);u.searchParams.delete('ansicht');location.href=u.href});
      $i('lzWahl').appendChild(sel);
    }
  });
  function save(o){var a=document.createElement('a');a.href=URL.createObjectURL(o.data);a.download=o.filename||'datei';document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},1500);return Promise.resolve()}
  window.claude={use:function(n){return Promise.resolve(n==='downloads'?{save:save}:null)}};
})();
</script>
'''
rep("<style>", bridge + "<style>")
rep("app.innerHTML=renderStudent();", "app.innerHTML=LZB(renderStudent());")
rep("app.innerHTML=renderTeacher();", "app.innerHTML=LZB(renderTeacher());")
rep("function toast(m){", "function toast(m){m=LZB(m);")
rep('>Modul ${k.modul}</p>', ">${esc(k.label||'Modul '+k.modul)}</p>")

rep("""  const tabs=[['pakete','Aufgabenpakete'],['pfade','Lernpfade'],['test','Testgenerator'],['bank','Aufgabenbank'],['auswertung','Auswertung'],['diagnose','Diagnose'],['klassen','Klassen']];
  let h=`<div class="row" role="tablist" style="margin-bottom:20px">${tabs.map(([k,l])=>`<button role="tab" data-act="ltab" data-v="${k}" class="${st.ltab===k?'pri':''}" aria-selected="${st.ltab===k}">${l}</button>`).join('')}</div>`;""",
"""  const ERG=st.ltab==='auswertung'||st.ltab==='diagnose';if(ERG)st.ergT=st.ltab;
  const tabs=[['start','Übersicht'],['infos','Start & Infos'],['pfade','Lernpfade'],['pakete','Aufgabenpakete'],['test','Tests'],['bank','Aufgabenbank'],[st.ergT||'auswertung','Ergebnisse']];
  const KZ=window.LUMO_KURS;
  const ist=k=>st.ltab===k||(ERG&&(k==='auswertung'||k==='diagnose'));
  let h=`<nav class="row lztabs" aria-label="Bereiche des Kurses" style="margin-bottom:20px">${tabs.map(([k,l])=>`<button data-act="ltab" data-v="${k}" class="${ist(k)?'pri':''}"${ist(k)?' aria-current="page"':''}>${l}</button>`).join('')}${KZ?`<a href="./#kurs=${esc(KZ)}">Studierende${(()=>{const n=((window.LUMO_SITZUNG||{}).kurse||[]).find(x=>x.id===KZ)?.n;return n!=null?` (${+n})`:''})()}</a><a class="lzgear" href="./#einstellungen=${esc(KZ)}" title="Einstellungen"><span aria-hidden="true">⚙</span><span class="sr-only">Einstellungen</span></a>`:''}</nav>`;
  if(ERG)h+=`<div class="lzseg" role="group" aria-label="Ergebnisse anzeigen">${[['auswertung','Je Aufgabenpaket'],['diagnose','Lernstand je Thema']].map(([k,l])=>`<button data-act="ltab" data-v="${k}" class="${st.ltab===k?'pri':''}" aria-pressed="${st.ltab===k}">${l}</button>`).join('')}</div>`;
  if(st.ltab==='start')return h+lumoStart();
  if(st.ltab==='infos')return h+infLehrer();
  if(st.ltab==='klassen')st.ltab='start';""")
rep('<h2 style="margin:0">Auswertung</h2>', '<h2 class="sr-only">Ergebnisse je Aufgabenpaket</h2>')
rep('<h2 style="margin:0">Diagnose</h2>', '<h2 class="sr-only">Lernstand je Thema</h2>')
rep("  try{st.abgaben=S.canTeach?await dlist('abgaben'):[]}catch(e){st.abgaben=[]}\n}",
    "  try{st.abgaben=S.canTeach?await dlist('abgaben'):[]}catch(e){st.abgaben=[]}\n  await lumoFuellen();\n  await lumoKopie();\n  await lumoPakete();\n  await lumoTitel();\n  lumoFilter();\n  await infLaden();\n}")

# Keine Demo-Pakete (sie gehören zu keinem Lumo-Kurs)
rep("for(const p of DEMO)LS.setItem('phys:pakete/'+p.id,JSON.stringify(p))", "")
rep("Für deine Klasse gibt es noch keine Aufgabenpakete.", "Für diesen Kurs gibt es noch keine Aufgabenpakete.")
# Zurückgelegtes steht in der Übersicht unter „Verfügbar“
rep("Über „+ ${pf?'Lernpfad':'Aufgabenpaket'}“ holst du ${pf?'ihn':'es'} mit",
    "In der Übersicht unter „Noch nicht im Kurs“ holst du ${pf?'ihn':'es'} mit")
rep("bleiben gespeichert, „+ ${kind==='Pf'?'Lernpfad':'Aufgabenpaket'}“ holt ${kind==='Pf'?'ihn':'es'} zurück.",
    "bleiben gespeichert. Zurückholen geht in der Übersicht unter „Noch nicht im Kurs“.")
# Kein Namen-und-Code-Formular: Wer in Lumo angemeldet ist, ist schon eingeschrieben
rep("  role:async v=>{st.role=v;if(v!=='lehrer'){try{await loadPublic()}catch(e){}}else",
    "  role:async v=>{st.testVon=null;st.role=v;if(v!=='lehrer'){try{await loadPublic()}catch(e){}if(v==='schueler'&&!st.stud){const kk=klasseById(st.lumoKurs)||st.klassen.find(x=>!x.archiviert)||st.klassen[0];if(kk)await openStudent(LUMO_SITZUNG.name||LUMO_SITZUNG.email,kk.id,S.canTeach)}}else")
rep("  if(!st.stud)return`<div class=\"two\"><div class=\"card\"><h2>Anmelden</h2>",
    "  if(!st.stud&&window.LUMO_SITZUNG)return`<div class=\"empty\">${S.canTeach?'Legen Sie zuerst in Lumo einen Physik-Kurs an, dann sehen Sie hier die Ansicht der Studierenden.':'Sie sind noch in keinem Physik-Kurs.'} <a href=\"./\">Zurück zu Lumo</a></div>`;\n  if(!st.stud)return`<div class=\"two\"><div class=\"card\"><h2>Anmelden</h2>")

# Klassen kommen aus Lumo
rep("st.klassen=kl?.list||DEF_KL;", "st.klassen=window.LUMO_KL||kl?.list||DEF_KL;", 0)
rep("<label>Klasse<select", "<label>Kurs<select", 0)
rep("function klassenView(){", """function klassenView(){if(window.LUMO_SITZUNG)return lumoKurse();""")
rep("/* ---------- Kurszuordnung ---------- */", """/* ---------- Kurse in Lumo ---------- */
/* Neuer Kurs mit „Inhalte übernehmen aus …“: Pakete und Lernpfade des alten Kurses einmal kopieren.
   Abgabefristen werden geleert, Aufgabenpakete sind zuerst ausgeblendet (29.12.). Studierende, Abgaben und Tests bleiben im alten Kurs. */
/* Fertige Aufgabenpakete hießen bis 23.12. „Hausübung: …“, jetzt „Übung: …“ (Johannes: wird auch in der Schule gerechnet).
   Übernommene Kopien mit unverändertem alten Titel einmal mitziehen. */
async function lumoTitel(){if(!S.canTeach||typeof PK_VORLAGEN==='undefined')return;for(const p of [...st.pakete,...(st.pkZ||[])]){if(!p.vorlage||!/^Hausübung: /.test(p.titel||''))continue;const v=PK_VORLAGEN.find(x=>x.id===p.vorlage);if(!v||!/^Übung: /.test(v.titel)||p.titel!=='Hausübung: '+v.titel.slice(7))continue;p.titel=v.titel;try{await dset('pakete/'+p.id,p)}catch(e){}}}
async function lumoKopie(){if(!S.canTeach)return;for(const k of st.klassen){const von=k.kopieVon;if(!von||von===k.id||!klasseById(von))continue;
  let fertig=null;try{fertig=await dget('kopie/'+k.id)}catch(e){}if(fertig)continue;
  const ps=st.pakete.filter(p=>p.klasse===von),pfs=st.pfade.filter(p=>p.klasse===von),neuP=[],neuPf=[],ids={};
  try{for(const p of ps){const o=JSON.parse(JSON.stringify(p));Object.assign(o,{id:uid(),klasse:k.id,frist:'',versteckt:true});await dset('pakete/'+o.id,o);neuP.push(o);ids[p.id]=o.id}
   for(const p of pfs){const o=JSON.parse(JSON.stringify(p));Object.assign(o,{id:'pf'+uid(),klasse:k.id});await dset('pfade/'+o.id,o);neuPf.push(o);ids[p.id]=o.id}
   await dset('kopie/'+k.id,{von,ts:Date.now(),pakete:neuP.length,pfade:neuPf.length});await anoKopie(von,k.id,ids)}catch(e){toast('Übernehmen fehlgeschlagen: '+(e?.message||e));return}
  st.pakete.push(...neuP);st.pfade.push(...neuPf);lzOrdne();
  if(k.id===window.LUMO_KURS){const q=klasseById(von);const n1=neuP.length,n2=neuPf.length;
   setTimeout(()=>toast(n1||n2?`Aus „${q.name.replace(' (archiviert)','')}“ übernommen: ${n1} ${n1===1?'Aufgabenpaket':'Aufgabenpakete'} (noch ausgeblendet) und ${n2} ${n2===1?'Lernpfad':'Lernpfade'}.`:`„${q.name.replace(' (archiviert)','')}“ hat noch keine Aufgabenpakete oder Lernpfade.`),400)}}}
function lumoFilter(){const k=window.LUMO_KURS;if(!k||!klasseById(k))return;
  /* Selbst erstellte Inhalte der anderen Kurse merken: Sie stehen in der Übersicht unter „Verfügbar“ */
  const eig=L=>L.filter(x=>x.klasse!==k&&!x.vorlage&&klasseById(x.klasse));st.eigPf=eig(st.pfade);st.eigPk=eig(st.pakete);
  st.pakete=st.pakete.filter(p=>p.klasse===k);st.pfade=st.pfade.filter(p=>p.klasse===k);st.tests=st.tests.filter(x=>x.klasse===k);st.diagK=k}
/* Verfügbar (Johannes 25.12., 20:37): Was es für das Modul schon gibt, steht in der Übersicht unter dem Hinzugefügten.
   Zwei Quellen: von Lumo (Vorlagen) und eigene aus anderen Kursen mit demselben Modul. Inhalte von Kolleg:innen
   brauchen den gemeinsamen Speicher der Schule und kämen hier als dritte Quelle dazu. */
function verfEigene(was){const k=klasseById(window.LUMO_KURS);if(!k)return[];const da=was==='pf'?st.pfade:st.pakete,nm=x=>(x.titel||'').trim().toLowerCase(),seen=new Set();
  return((was==='pf'?st.eigPf:st.eigPk)||[]).filter(x=>{const q=klasseById(x.klasse);return q&&kSek(q)===kSek(k)&&(kSek(k)===1||ahsPlan(k)?q.stufe===k.stufe&&+q.nr===+k.nr:+q.modul===+k.modul)})
   .filter(x=>!da.some(d=>d.quelle===x.id||nm(d)===nm(x))).sort((a,b)=>(b.erstellt||0)-(a.erstellt||0)).filter(x=>!seen.has(nm(x))&&seen.add(nm(x)))}
function verfHTML(was){const pf=was==='pf',k=klasseById(window.LUMO_KURS),V=(pf?pfVorlagen():pkVorlagen()).filter(x=>!lzExtra(x)),E=verfEigene(was),W=pf?'Lernpfade':'Aufgabenpakete',n=x=>{const z=(pf?x.schritte:x.aufgaben)?.length||0;return z+(pf?(z===1?' Schritt':' Schritte'):(z===1?' Aufgabe':' Aufgaben'))},dau=x=>{const m=/(?:Etwa|etwa) (\\d+) Minuten/.exec(x.beschr||'');return m?' · etwa '+m[1]+' Minuten':''};
  const zeile=(x,info,q)=>{const zr=q==='l'&&istZur(was,x.id,k),w=zr?'Zurückholen':'+ Hinzufügen',ik=was+'|'+q+'|'+x.id,auf=st.verfInf===ik;return`<li><span><b>${esc(x.titel)}</b>${zr?zurMark(was):''}<br><span class="small mut">${esc(info)}</span></span><span class="lzbtns">${x.beschr?`<button class="sm" data-act="verfInf" data-v="${esc(ik)}" aria-expanded="${auf}" aria-label="${esc('Worum geht es in „'+x.titel+'“?')}">Info</button>`:''}<button class="sm" data-act="verfHol" data-v="${esc(was+'|'+q+'|'+x.id)}" aria-label="${esc('„'+x.titel+'“ '+(zr?'zurückholen':'hinzufügen'))}">${w}</button></span>${auf?`<p class="small lzvinf">${esc(x.beschr)}</p>`:''}</li>`};
  const lumo=V.length?`<h4 class="lzvq">Von Lumo vorbereitet</h4>`+lzGruppen(V,was).map(([th,L])=>lzGruppe('v'+was,th,L.length,L.length===1?W.slice(0,-1):W,`<ul class="lzlist">${L.map(x=>zeile(x,n(x)+dau(x),'l')).join('')}</ul>`,5)).join(''):'';
  const eig=E.length?`<h4 class="lzvq">Eigene aus anderen Kursen</h4><ul class="lzlist">${E.map(x=>zeile(x,'aus '+klasseById(x.klasse).name+' · '+n(x),'e')).join('')}</ul>`:'';
  const hat=(pf?st.pfade:st.pakete).some(x=>x.vorlage);
  return`<div class="card" id="verf-${was}"><div class="lzvk"><h3 class="lzh" tabindex="-1">${W}</h3>${V.length>1?`<button class="sm" data-act="verfAlle" data-v="${was}" aria-label="Alle ${V.length} ${W} von Lumo hinzufügen">Alle von Lumo hinzufügen</button>`:''}</div>${lumo+eig||`<p class="small mut lzleer">${hat?`Alle verfügbaren ${W} sind schon im Kurs.`:`Für diesen Kurs gibt es noch keine vorbereiteten ${W}. Mit „+ ${pf?'Eigener Lernpfad':'Eigenes Aufgabenpaket'}“ erstellst du selbst ${pf?'einen':'eines'}.`}</p>`}</div>`}
/* „Noch nicht im Kurs“ (Johannes 27.12.: klar getrennt): grau, flach und einklappbar, nur wenn es etwas gibt.
   Gibt es unten nur Lernpfade oder nur Pakete, nimmt diese Liste die ganze Breite ein, damit keine Lücke entsteht. */
const lzZahl=(a,b)=>[a+(a===1?' Lernpfad':' Lernpfade'),b+(b===1?' Aufgabenpaket':' Aufgabenpakete')].filter((x,i)=>i?b||!a:a||!b).join(' · ');
function verfBereich(){const oE=L=>L.filter(x=>!lzExtra(x)).length,a=oE(pfVorlagen())+verfEigene('pf').length,b=oE(pkVorlagen())+verfEigene('pk').length,zu=lzZu().has(lzZuK('verf','')),eins=!a!==!b;if(!a&&!b)return'';/* Extras stehen im Themengebiet (tools/kurs.js) */
  const satz=was=>(was==='pf'?st.pfade:st.pakete).some(x=>x.vorlage)?`Alle verfügbaren ${was==='pf'?'Lernpfade':'Aufgabenpakete'} sind schon im Kurs.`:`Vorbereitete ${was==='pf'?'Lernpfade':'Aufgabenpakete'} gibt es für diesen Kurs noch nicht.`;
  return`<section class="lzverf" aria-labelledby="lzverfH"><div class="lzbh"><h2 id="lzverfH"><button class="thtog" data-act="thZu" data-v="verf|" aria-expanded="${!zu}" aria-controls="lzverfI">Noch nicht im Kurs</button></h2><span class="lzbn">${a+b?lzZahl(a,b)+' zum Hinzufügen':''}</span></div>
   <div id="lzverfI" class="lzgrid${eins?' lz1':''}"${zu?' hidden':''}>${eins?verfHTML(a?'pf':'pk')+`<p class="small mut lzleer">${satz(a?'pk':'pf')}</p>`:verfHTML('pf')+verfHTML('pk')}</div></section>`}
/* Nach dem Hinzufügen in der Übersicht bleiben, die Liste unten steht still (oben kommt eine Zeile dazu), Fokus auf den nächsten Knopf */
let verfLauf=false;
async function verfTun(was,fn){if(verfLauf)return;verfLauf=true;const id='verf-'+was,el=()=>document.getElementById(id),y0=el()?.getBoundingClientRect().top||0,sy=window.scrollY,i=[...(el()?.querySelectorAll('[data-act=verfHol]')||[])].indexOf(document.activeElement);
  try{await fn()}finally{verfLauf=false}
  st.ltab='start';render();const n=el();if(!n)return;window.scrollTo(0,sy);window.scrollBy(0,n.getBoundingClientRect().top-y0);
  const B=n.querySelectorAll('[data-act=verfHol]');(i>=0&&B[Math.min(i,B.length-1)]||n.querySelector('h3')).focus({preventScroll:true})}
Object.assign(H,{
  verfInf:v=>{st.verfInf=st.verfInf===v?null:v;const y=window.scrollY;render();window.scrollTo(0,y);document.querySelector(`[data-act=verfInf][data-v="${CSS.escape(v)}"]`)?.focus({preventScroll:true})},
  verfAlle:was=>verfTun(was,()=>was==='pf'?H.pfVorlageAlle():H.pkVorlageAlle()),
  verfHol:v=>{const [was,q,...r]=v.split('|'),id=r.join('|'),pf=was==='pf';return verfTun(was,async()=>{
    if(q==='l'){const zr=istZur(was,id,klasseById(defKl()));await(pf?H.pfVorlage(id):H.pkVorlage(id));const o=(pf?st.pfade:st.pakete).find(x=>x.vorlage===id);if(o&&!zr)toast(`„${o.titel}“ ist jetzt im Kurs und für Studierende sichtbar.`);return}
    const x=((pf?st.eigPf:st.eigPk)||[]).find(y=>y.id===id);if(!x)return;
    const o=JSON.parse(JSON.stringify(x));['nr','versteckt','zv','zurueck'].forEach(f=>delete o[f]);Object.assign(o,{id:(pf?'pf':'')+uid(),klasse:defKl(),quelle:x.id,erstellt:Date.now()});if(!pf)o.frist='';
    try{await dset((pf?'pfade/':'pakete/')+o.id,o);(pf?st.pfade:st.pakete).push(o);if(pf)pfNrSync();lzOrdne();toast(`„${o.titel}“ ist jetzt im Kurs und für Studierende sichtbar.`)}catch(e){toast('Speichern fehlgeschlagen: '+(e?.message||e))}})}});
/* Menü ⋯ schließt beim Klick daneben und mit Esc */
document.addEventListener('click',e=>{document.querySelectorAll('details.lzmehr[open]').forEach(d=>{if(!d.contains(e.target))d.removeAttribute('open')})});
document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('details.lzmehr[open]').forEach(d=>{d.removeAttribute('open');d.querySelector('summary')?.focus()})});
Object.assign(H,{lzHome:()=>{if(st.role!=='lehrer')return;window.event?.preventDefault();H.ltab('start');window.scrollTo(0,0)},oP:v=>{st.ltab='pakete';H.editP(v)},oPf:v=>{st.ltab='pfade';H.editPf(v)},oPfUpd:()=>{st.ltab='pfade';st.editPf=null;render()},oPkV:()=>{st.ltab='pakete';st.editP=null;render()},oT:v=>{st.ltab='test';H.editTest(v)},qa:v=>{st.ltab=v;if(v==='pakete')return H.newP();if(v==='pfade')return H.newPf();if(v==='test')return H.newTest();render()}});
function lumoKurse(){return`<h2>Kurse</h2><p class="mut">Ihre Physik-Kurse verwalten Sie in Lumo: anlegen, Themengebiete wählen, Studierende hinzufügen (QR-Code, Link oder Namen) und am Semesterende archivieren.</p><p><a class="btn pri" href="./">Zur Kursverwaltung in Lumo →</a></p>${st.klassen.length?`<div class="grid">${st.klassen.map(k=>`<div class="card"><h3>${esc(k.name)}</h3><p class="small mut" style="margin:0 0 10px">${esc(k.label||'Modul '+k.modul)} · ${k.themen.length||THEMEN[k.modul]?.length||0} Themengebiete</p><a class="btn" href="./#kurs=${esc(k.id)}">In Lumo öffnen</a></div>`).join('')}</div>`:'<div class="empty">Noch keine Physik-Kurse.</div>'}`}
/* ---------- Kurszuordnung ---------- */""")
rep("  if(st.ltab==='pakete')h+=st.editP?paketEditor():paketList();",
    "  if(window.LUMO_SITZUNG&&!st.klassen.length&&['pakete','pfade','test','auswertung','diagnose'].includes(st.ltab))return h+'<div class=\"empty\">Legen Sie zuerst in Lumo einen Physik-Kurs an. <a href=\"./#neu=Physik\">Kurs anlegen →</a></div>';\n  if(st.ltab==='pakete')h+=st.editP?paketEditor():paketList();")

# Start: Rolle und Person aus der Lumo-Sitzung
rep("  st.role=S.canTeach?'lehrer':'schueler';",
    "  const LZ=window.LUMO_SITZUNG;S.canTeach=!!LZ.lehrkraft;S.lumoKey='lumo-'+LZ.email.toLowerCase().replace(/[^a-z0-9]+/g,'-');\n  st.role=S.canTeach?'lehrer':'schueler';")
rep("  if(!S.canTeach){try{const l=JSON.parse(LS.getItem('phys:login')||'null');",
    "  {const q=new URLSearchParams(location.search),kc=window.LUMO_KURS||'';st.lumoKurs=kc;st.ltab=q.get('tab')||'start';{const k0=klasseById(kc);if(k0)st.bm=kSek(k0)===1?k0.nr:(+k0.modul||1)}if(klasseById(kc))st.diagK=kc;if(!S.canTeach||q.get('ansicht')==='studierende'){const kk=klasseById(kc)||st.klassen.find(x=>!x.archiviert)||st.klassen[0];if(kk){st.role='schueler';await openStudent(LZ.name||LZ.email,kk.id,S.canTeach)}}}\n  if(false){try{const l=JSON.parse(LS.getItem('phys:login')||'null');")
# Schlüssel pro Schulkonto statt pro Name
rep("const key=S.mode==='db'&&S.uid?S.uid:'lokal-'",
    "const key=test?'test-'+klasse:S.lumoKey?S.lumoKey+'-'+klasse:S.mode==='db'&&S.uid?S.uid:'lokal-'")
# Abmelden führt zu Lumo
rep("  logout:()=>{st.stud=null;st.sdoc=null;st.curP=null;st.curPf=null;LS.removeItem('phys:login');render()},",
    "  logout:()=>{location.href='./'},")
# Texte
rep("k.err='Die KI ist in dieser Ansicht nicht verfügbar. Öffne die App auf claude.ai.'",
    "k.err='Die KI-Erstellung kommt in einer späteren Lumo-Version (dafür braucht Lumo einen kleinen Serverteil).'", 0)
rep("toast('Download ist in dieser Ansicht nicht verfügbar. Öffne die App auf claude.ai.')", "toast('Download ist nicht verfügbar.')")

# Fertige Lernpfade (Vorlagen) für Physik, erzeugt von tools/physik_pfade_gen.py. Die Marken /*VORLAGEN*/ braucht build_mathe.py.
rep("const PF_VORLAGEN=[];", "const PF_VORLAGEN=/*VORLAGEN*/" + pathlib.Path("tools/physik_pfade.js").read_text(encoding="utf-8").strip() + "/*VORLAGEN*/;")
# Aufgaben für die fertigen Physik-Aufgabenpakete (tools/physik_kp_pakete.js) ans Ende der Aufgabenbank (26.12.2026)
_a = out.index("const BANK=[")
_b = out.index("\n];", _a)
# dazu die Aufgaben der Lernpfade und Pakete für Modul 1 und 2 (tools/physik_m1.js, tools/physik_m2.js, 30.12.2026)
_zus = [pathlib.Path("tools/physik_kp_pakete.js")] + [q for q in (pathlib.Path("tools/physik_m1.js"), pathlib.Path("tools/physik_m2.js"), *sorted(pathlib.Path("tools").glob("physik_u[0-9]*.js")), *sorted(pathlib.Path("tools").glob("physik_o_*.js"))) if q.exists()]  # physik_u*.js: Unterstufe (sek:1)
out = out[:_b] + "".join(",\n" + q.read_text(encoding="utf-8").strip().rstrip(",") for q in _zus) + out[_b:]
# Fertige Aufgabenpakete für Physik, erzeugt von tools/physik_pfade_gen.py. Die Marken /*PAKETE*/ braucht build_mathe.py.
rep("const PK_VORLAGEN=[];", "const PK_VORLAGEN=/*PAKETE*/" + pathlib.Path("tools/physik_pakete.js").read_text(encoding="utf-8").strip() + "/*PAKETE*/;")

# Angabenskriptum zum Ausdrucken: Knopf im Lernpfad, auf der Karte der Studierenden und in der Liste der Lehrkraft. Siehe tools/skript.js.
rep('<span class="sp"></span><span class="small mut">${dn} von ${n} Schritten</span></div>',
    '<span class="sp"></span>${skBtn(pf,"sm")}<span class="small mut">${dn} von ${n} Schritten</span></div>')
rep("""data-act="openPf" data-v="${esc(pf.id)}">${r?'Weiter':'Starten'}</button></div>`""",
    """data-act="openPf" data-v="${esc(pf.id)}">${r?'Weiter':'Starten'}</button> ${skBtn(pf)}</div>`""")
# Kacheln in den Reitern Lernpfade/Aufgabenpakete rufen skBtn/skBtnP selbst auf (Master patch98, Menü ⋯)
# Dasselbe für Aufgabenpakete
rep('<span class="sp"></span><span class="small mut">${okN} von ${tasks.length} gelöst</span></div>',
    '<span class="sp"></span>${skBtnP(p,"sm")}<span class="small mut">${okN} von ${tasks.length} gelöst</span></div>')
rep("""data-act="openP" data-v="${esc(p.id)}">${r?'Weiter':'Starten'}</button></div>`""",
    """data-act="openP" data-v="${esc(p.id)}">${r?'Weiter':'Starten'}</button> ${skBtnP(p)}</div>`""")
rep("</style>", "\n" + pathlib.Path("tools/skript.css").read_text(encoding="utf-8") + "</style>")

# Start & Infos (26.12.2026): Einstieg, Vorwort, Beurteilung, Kurzanleitung. Siehe tools/infos.js.
rep("st.pfade=pf.filter(p=>!p.zurueck);lzOrdne();\n}", "st.pfade=pf.filter(p=>!p.zurueck);lzOrdne();\n  await infLaden();\n}")
rep("const taskById=id=>allTasks().find(t=>t.id===id);", "const taskById=id=>allTasks().find(t=>t.id===id)||INF_T.find(t=>t.id===id);")
rep("Dieser Kurs ist archiviert. Alles bleibt zum Wiederholen da.</div>':''}${pfadCards()}", "Dieser Kurs ist archiviert. Alles bleibt zum Wiederholen da.</div>':''}${infStudent()}${pfadCards()}")
rep("""${locked?'disabled':''} aria-label="Antwort"></div>`;""", """${locked?'disabled':''} aria-label="Antwort"></div>${infTipp(locked,t)}`;""")
rep("""</div></div>`:(t.pfeile?pfzHTML(t,key,locked):t.bild?bildTaskHTML(t.bild):'')+TB)}""", """</div></div>`:(t.pfeile?pfzHTML(t,key,locked):t.bild?bildTaskHTML(t.bild):'')+TB)+infTipp(locked,t)}""")
rep("${skBtn(pf,\"sm\")}<span class=\"small mut\">${dn}", "${pf.info?'':skBtn(pf,\"sm\")}<span class=\"small mut\">${dn}")
rep("</style>", "\n" + pathlib.Path("tools/infos.css").read_text(encoding="utf-8") + "</style>")

# Kursansicht nach Themengebieten (29.12.2026), für Lehrkräfte und Studierende. Siehe tools/kurs.js.
_a = out.index("${pfadCards()}${ps.length?")
_b = out.index("<div style=\"margin-top:32px\">${myLernstand()}", _a)
out = out[:_a] + "${lzStud(ps)}" + out[_b:]
rep("Übernommene Pakete sind gleich für Studierende sichtbar und haben noch keine Abgabefrist.", "Ein einzeln übernommenes Paket ist gleich eingeblendet. Bei „Alle übernehmen“ sind die Pakete zuerst ausgeblendet, damit du sie nach und nach einblenden kannst.")
rep("Paket eingeblendet: Studierende sehen es wieder.", "Paket eingeblendet: Studierende sehen es jetzt.")
rep("Lernpfad eingeblendet: Studierende sehen ihn wieder.", "Lernpfad eingeblendet: Studierende sehen ihn jetzt.")
rep(" Mit „Ausblenden“ verbirgst du ein Paket, bis du es ausgibst.", "")
rep("</style>", "\n" + pathlib.Path("tools/kurs.css").read_text(encoding="utf-8") + "</style>")

# Mit Stift und Leuchtstift auf Angabe und Zeichnungen schreiben (2.1.2027). Siehe tools/stift.js.
rep("</style>", "\n" + pathlib.Path("tools/stift.css").read_text(encoding="utf-8") + "</style>")

# Barrierefreiheit (WCAG 2.1 AA): Fokus, Ansagen, Tastatur für „Klick ins Diagramm“, Animationen anhalten. Siehe tools/a11y.js.
rep("</style>", "\n" + pathlib.Path("tools/a11y.css").read_text(encoding="utf-8") + "</style>")
# Im selben Block wie die App, damit die Schicht GK, TVAL, animLoop usw. sieht
rep("hot?.ready?hot.ready(boot):boot(hot?.data);\n}\n</script>", "hot?.ready?hot.ready(boot):boot(hot?.data);\n" + pathlib.Path("tools/skript_kurz.js").read_text(encoding="utf-8") + pathlib.Path("tools/skript.js").read_text(encoding="utf-8") + pathlib.Path("tools/infos.js").read_text(encoding="utf-8") + pathlib.Path("tools/oberstufe.js").read_text(encoding="utf-8") + pathlib.Path("tools/kurs.js").read_text(encoding="utf-8") + pathlib.Path("tools/stift.js").read_text(encoding="utf-8") + pathlib.Path("tools/fassungen.js").read_text(encoding="utf-8") + pathlib.Path("tools/a11y.js").read_text(encoding="utf-8") + "}\n</script>")

# Zwei Fassungen (normal und leichter) und Zuteilung an einzelne Schüler:innen (01.01.2027). Siehe tools/fassungen.js.
rep("&&st.role==='schueler');", "&&st.role==='schueler')&&fasSicht(p);")
rep("function lzOrdne(){", "function lzOrdne(){fasAbgleich();")
rep("function pfNrs(kl){const l=st.pfade.filter(p=>p.klasse===kl);", "function pfNrs(kl){const l=st.pfade.filter(p=>p.klasse===kl&&!fasL(p));")
rep("forEach(p=>{o[p.id]=++mx});return o}", "forEach(p=>{o[p.id]=++mx});l.forEach(p=>{o[p.id+'-l']=o[p.id]});return o}")
rep("st.pfade.filter(p=>p.klasse===kl&&!p.nr).forEach(p=>{p.nr=o[p.id];neu.push(p)})", "st.pfade.filter(p=>p.klasse===kl&&!p.nr&&!fasL(p)).forEach(p=>{p.nr=o[p.id];neu.push(p)})")
rep("const ps=st.pakete.filter(p=>p.klasse===von),pfs=st.pfade.filter(p=>p.klasse===von)", "const ps=fasN(st.pakete).filter(p=>p.klasse===von),pfs=fasN(st.pfade).filter(p=>p.klasse===von)")
rep("await dset('pakete/'+o.id,o);neuP.push(o);", "await dset('pakete/'+o.id,o);await fasMitKopie(p,o,'pakete/');neuP.push(o);")
rep("await dset('pfade/'+o.id,o);neuPf.push(o);", "await dset('pfade/'+o.id,o);await fasMitKopie(p,o,'pfade/');neuPf.push(o);")
rep("lzGruppen(st.pakete,'pk').map(", "lzGruppen(fasN(st.pakete),'pk').map(")
rep("lzGruppen(st.pfade,'pf').map(", "lzGruppen(fasN(st.pfade),'pf').map(")
rep("const pk=st.pakete.filter(p=>p.klasse===kl),pf=st.pfade.filter(p=>p.klasse===kl),ts=", "const pk=fasN(st.pakete).filter(p=>p.klasse===kl),pf=fasN(st.pfade).filter(p=>p.klasse===kl),ts=")
rep("st.pakete.find(x=>x.id===st.aus)||st.pakete[0]", "st.pakete.find(x=>x.id===st.aus)||fasN(st.pakete)[0]", 0)
rep("${st.pakete.map(x=>`<option value=\"${esc(x.id)}\" ${x.id===p.id?'selected':''}>${esc(x.titel)}</option>`)", "${st.pakete.filter(x=>!fasL(x)||x.id===p.id||stats(x).started).map(x=>`<option value=\"${esc(x.id)}\" ${x.id===p.id?'selected':''}>${esc(x.titel+fasW(x))}</option>`)")
rep("const vorOk=(v,k)=>!!k&&", "const vorOk=(v,k)=>!!k&&!v.leicht&&")
rep("<b>${esc(p.titel)}</b><br><span class=\"small mut\">${esc(t.neu||", "<b>${esc(p.titel+fasW(p))}</b><br><span class=\"small mut\">${esc(t.neu||", 0)
rep("erstellt:pf.erstellt||Date.now(),...(pf.versteckt?{versteckt:true}:{})};", "erstellt:pf.erstellt||Date.now(),...(pf.versteckt?{versteckt:true}:{}),...(pf.sek?{sek:pf.sek}:{}),...(pf.thema?{thema:pf.thema}:{})};")
rep("const inKurs=(t,k)=>sekOk(t,k)", "const inKurs=(t,k)=>(!fasT(t)||fasBank())&&sekOk(t,k)")
rep("const inBm=t=>{", "const inBm=t=>{if(fasT(t)&&!fasBank())return false;")
rep("return uebTasks().filter(t=>tSek(t)===x||ids.has(t.id))};", "return uebTasks().filter(t=>(tSek(t)===x||ids.has(t.id))&&fasUeb(t))};")
rep("> Auch Aufgaben der Oberstufe zeigen</label>`:''}</div>`};", "> Auch Aufgaben der Oberstufe zeigen</label>${fasBox(k)}`:''}</div>`};")
rep("${s1?`<label class=\"inl small\" style=\"margin:-6px 0 12px\"><input type=\"checkbox\" id=\"oberst\" ${st.oberst?'checked':''}> Auch Aufgaben der Oberstufe zeigen</label>`:''}", "${s1?`<div class=\"row\" style=\"gap:4px 18px;margin:-6px 0 12px\"><label class=\"inl small\" style=\"margin:0\"><input type=\"checkbox\" id=\"oberst\" ${st.oberst?'checked':''}> Auch Aufgaben der Oberstufe zeigen</label>${fasBox(curK())}</div>`:''}")
rep("const katChips=t=>", "const katChips=t=>(fasT(t)?'<span class=\"chip kat\">leichter</span>':'')+")
rep("if(st.ltab==='infos')return h+infLehrer();", "if(st.ltab==='infos')return h+infLehrer();if(st.ltab==='fas')return h+fasSeite();")
rep("return v==='pfade'?'← Zurück zu den Lernpfaden'", "return v==='fas'?'← Zurück zu den Fassungen':v==='pfade'?'← Zurück zu den Lernpfaden'")
rep("st.stud={name,klasse,key};", "st.stud={name,klasse,key};if(st.zut?.kurs!==klasse)await fasLaden(klasse);")
rep("  st.testIds=tp?.ids||[];", "  st.testIds=tp?.ids||[];await fasLaden(window.LUMO_KURS);", 0)
rep("${infStudent()}${lzStud(ps)}", "${fasTestHTML()}${infStudent()}${lzStud(ps)}")
rep("voll:!!k.voll,\n", "voll:!!k.voll,sa:String(k.schulart||''),zweig:k.zweig==='r'?'r':'g',teil:Array.isArray(k.teil)?k.teil.map(function(t){return{e:String(t.e||''),n:String(t.n||'')}}):[],\n")
# Physik-Test in der Unterstufe: höchstens 15 Minuten (§ 8 LBVO)
rep("datum:today(),dauer:50,", "datum:today(),dauer:LZFACH==='Physik'&&kSek(klasseById(defKl()))===1?15:50,")
rep('<label>Platz zum Rechnen<select id="tePlatz">', "${LZFACH==='Physik'&&kSek(k)===1?`<p class=\"small mut\" style=\"margin:-4px 0 10px\">In der Unterstufe darf ein Test höchstens 15 Minuten dauern (§ 8 LBVO).</p>`:''}"+'<label>Platz zum Rechnen<select id="tePlatz">')
rep("</style>", "\n" + pathlib.Path("tools/fassungen.css").read_text(encoding="utf-8") + "</style>")

# Physik in der AHS-Oberstufe (5. bis 8. Klasse, 02.01.2027): gemeinsame Lernpfade mit dem Abendgymnasium, Plan je Klasse und Zweig. Siehe tools/oberstufe.js.
rep("const TH_EXTRA={1:['Grundlagen','Wärmelehre'],2:['Optik']};", "const TH_EXTRA={1:['Grundlagen','Wärmelehre','Energie und Nachhaltigkeit','Klimaphysik'],2:['Optik','Strom im Alltag','Elektronik','Strahlung in der Medizin','Teilchenphysik und Kosmologie','Physik heute']};")
rep("(k.schulart&&k.schulart!=='abendgym'||typeof TH_EXTRA", "(k.stufe==='Klasse'||typeof TH_EXTRA")
rep("const vorOk=(v,k)=>!!k&&!v.leicht&&(", "const vorOk=(v,k)=>!!k&&!v.leicht&&(ahsPlan(k)?ahsPos(v,k)>=0:")
rep("const pkVorlagen=()=>{const k=klasseById(defKl());return PK_VORLAGEN.filter(", "const pkVorlagen=()=>{const k=klasseById(defKl());return ahsOrd(PK_VORLAGEN,k).filter(")
rep("const pfVorlagen=()=>{const k=klasseById(defKl());return PF_VORLAGEN.filter(", "const pfVorlagen=()=>{const k=klasseById(defKl());return ahsOrd(PF_VORLAGEN,k).filter(")
rep("function lzThema(x,was){if(x.thema)return x.thema;", "function lzThema(x,was){const at=ahsTh(x);if(at)return at;if(x.thema)return x.thema;")
rep("vi=p=>{const k=PF_VORLAGEN.findIndex(v=>v.id===p.vorlage);return k<0?1e4:k},o={};", "vi=p=>{const a=ahsPos(p,klasseById(p.klasse));if(a>=0)return a;const k=PF_VORLAGEN.findIndex(v=>v.id===p.vorlage);return k<0?1e4:k},o={};")
rep("vk=x=>{const k=PK_VORLAGEN.findIndex(v=>v.id===x.vorlage);return k<0?1e4:k};", "vk=x=>{const a=ahsPos(x,klasseById(x.klasse));if(a>=0)return a;const k=PK_VORLAGEN.findIndex(v=>v.id===x.vorlage);return k<0?1e4:k};")
# Aufgabenbank und Testgenerator: in der AHS-Oberstufe nach Klassen statt nach Modulen
rep("const bmList=(x=curSek())=>{const p=planSek(x);", "const bmList=(x)=>{const p=planSek(x);")
rep("const thOf=(m,x=curSek())=>planSek(x)[m]||[];", "const thOf=(m,x)=>planSek(x)[m]||[];")
rep("const bmL=(m,x=curSek())=>x===1?", "const bmL=(m,x)=>(x??curSek())===1||x==null&&ahsPlan(curK())?")
rep("const planSek=x=>{if(x!==1)return THEMEN;", "const planSek=x=>{if(x==null){const a=curK();if(ahsPlan(a)&&a.stufen)return a.stufen;x=curSek()}if(x!==1)return THEMEN;")
rep("return tSek(t)===2&&t.m===st.bm};", "return tSek(t)===2&&(ahsPlan(curK())?thOf(st.bm).includes(t.th):t.m===st.bm)};")
rep("const plan=planSek(x)||{};const seen=new Set();const cur=+k?.modul||0;", "const ahs=ahsPlan(k)&&k.stufen;const plan=(ahs||planSek(x))||{};const seen=new Set();const cur=+(ahs?k.nr:k?.modul)||0;")
rep("<span class=\"small mut\">${esc(bmL(m,x))}</span>${th.map(", "<span class=\"small mut\">${esc(ahs?m+'. Klasse':bmL(m,x))}</span>${th.map(")
rep("...(curSek()===1?{sek:1}:{}),m:st.bm,th:st.bth||thOf(st.bm)[0]||'',", "...(curSek()===1?{sek:1}:{}),m:ahsPlan(curK())?ahsM(st.bth||thOf(st.bm)[0]):st.bm,th:st.bth||thOf(st.bm)[0]||'',")
rep("st.editT=null;st.bm=o.m;", "st.editT=null;if(!ahsPlan(curK()))st.bm=o.m;")
rep("if(k0)st.bm=kSek(k0)===1?k0.nr:", "if(k0)st.bm=kSek(k0)===1||ahsPlan(k0)?k0.nr:")

pathlib.Path("physik.html").write_text(out, encoding="utf-8")
print("physik.html geschrieben,", len(out), "Zeichen")
