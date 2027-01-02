"""Private Vorschau der Physik AHS-Oberstufe (ohne Anmeldung, eine Datei, speichert nichts).
   python3 vorschau_o.py QUELLE(physik.html) ZIEL(index.html) FASSUNG
   Startseite: Kurse je Klasse und Zweig, neue Lernpfade, Übersicht aller Lernpfade. #energie öffnet den Lernpfad v-po-energie,
   #energie-4 gleich Schritt 4, #ph1-newton einen gemeinsamen mit dem Abendgymnasium, #kurs-6r den Kurs."""
import sys, json, subprocess
q, z, f = sys.argv[1:4]
s = open(q, encoding='utf-8').read()
def ers(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:70])
    s = s.replace(a, b)
kurse = subprocess.check_output(['node', '-e', """global.window={};require('/home/user/lumo/config.js');const P=window.LUMO_CONFIG.faecher.Physik,K=P.klassen,M=P.module,
mod=t=>{let b='1',n=0;for(const m in M){const q=t.filter(x=>M[m].includes(x)).length;if(q>n){n=q;b=m}}return b};
process.stdout.write(JSON.stringify(['5r','6g','6r','7g','7r','8g','8r'].map(k=>{const n=k[0],r=k[1]==='r',pl=Object.assign({},K.ahs,r?K.ahsR:{}),t=pl[n];
return{id:'KO'+k,name:'Ph '+n+(r?'B':'A'),fach:'Physik',modul:mod(t),stufe:'Klasse',nr:n,sek:2,stufen:Object.fromEntries(Object.entries(pl).filter(([m])=>+m>4)),schulart:'ahs',zweig:r?'r':'',label:n+'. Klasse'+(n==='5'?'':r?', Realgymnasium':', Gymnasium'),l:'Schüler:innen',e:'Schüler:in',themen:t,archiviert:false}})))"""]).decode()
KINDER = [['Amir Yilmaz', 'amir'], ['Anna Bauer', 'anna'], ['Ben Huber', 'ben'], ['Elif Demir', 'elif'], ['Jakob Maier', 'jakob'], ['Jonas Wolf', 'jonas'], ['Lena Fuchs', 'lena'], ['Mia Gruber', 'mia']]
teil = json.dumps([{'n': n, 'e': e + '@schule.example'} for n, e in KINDER], ensure_ascii=False)
i = s.index("  var s=null;try{s=JSON.parse(localStorage.getItem('lumo.sitzung')"); j = s.index("  window.LZFACH='Physik';")
s = s[:i] + """  var TEIL=%s;
  var s={name:'Vorschau',email:'vorschau@schule.example',lehrkraft:true,schule:'Vorschau',ts:Date.now(),kurse:%s.map(function(k){k.n=TEIL.length;k.teil=TEIL;return k})};
  window.LUMO_SITZUNG=s;
""" % (teil, kurse) + s[j:]
ers("const LS=(()=>{try{localStorage.setItem('_t','1');", "const LS=(()=>{try{throw 0;")   # nichts speichern
ers("if(s.lehrkraft&&window.LUMO_KL.length>1){", "if(false){")
ers("    if(c?.use){\n      const db=", "    if(false){\n      const db=")
ers("const hot=window.claude?.hot;", "const hot=null;")
ers("hot?.ready?hot.ready(boot):boot(hot?.data);", "boot().then(()=>vsStart());")
ers("  window.claude={use:", "  try{window.claude={use:"); ers("{save:save}:null)}};\n})();", "{save:save}:null)}}}catch(e){}\n})();")
ers("<title>Physik – Lumo</title>", """<title>Physik Oberstufe, Vorschau</title>
<meta name="claude:search" content="Vorschau der Physik-Lernpfade für die 5. bis 8. Klasse AHS in Lumo, Gymnasium und Realgymnasium. Als Lehrkraft einen Beispielkurs öffnen, neue Lernpfade durchblättern oder präsentieren, Übersicht je Klasse ansehen. Schlichte weiße Seite mit blauer Leiste.">""")
ers("<body>\n", """<body class="vs-menu">
<style>
[data-act=skAuf],[data-act=logout],#store,#lzWho,.lzab{display:none!important}
body.vs-menu>header,body.vs-menu #app{display:none}body:not(.vs-menu) #vsMenu,body:not(.vs-menu) #vsBar{display:none}
#vsBar{background:linear-gradient(90deg,#1d2b53,#2c3e7a);color:#fff;padding:14px 20px}#vsBar b{font-size:20px}
#vsMenu{max-width:1040px;margin:auto;padding:20px 20px 60px}
#vsMenu h2{margin:30px 0 8px}#vsMenu h3{margin:24px 0 4px}
#vsMenu .k{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr))}
#vsMenu .k>div{border:1px solid #cfd5e6;border-top:4px solid #2c3e7a;border-radius:12px;padding:14px 16px;background:#f5f7fc}
#vsMenu .k h3{margin:0 0 4px}#vsMenu .k p{margin:0 0 12px}
#vsMenu .b{display:flex;gap:8px;flex-wrap:wrap}#vsMenu button{min-height:44px}
#vsMenu .z{border-top:1px solid var(--line);padding:10px 0;display:flex;gap:8px 14px;flex-wrap:wrap;align-items:center}
#vsMenu .z>span{flex:1 1 300px;font-weight:600}#vsMenu .z small{font-weight:400;color:#4a5578;display:block}
#vsMenu table{border-collapse:collapse;width:100%;font-size:15px}#vsMenu td,#vsMenu th{border-bottom:1px solid var(--line);padding:7px 4px;text-align:center}
#vsMenu td:first-child,#vsMenu th:first-child{text-align:left;font-weight:400}#vsMenu thead th{font-weight:700;background:#eef1f9}#vsMenu th.t{font-weight:700!important;background:#f5f7fc}
#vsMenu .neu{background:#e4f4ea;color:#14532d;border-radius:6px;padding:1px 6px;font-size:13px;white-space:nowrap}
@media(max-width:600px){#vsMenu table{font-size:13px}#vsMenu td,#vsMenu th{padding:6px 2px}}
</style>
<div id="vsBar"><b>Physik Oberstufe, Vorschau</b></div>
<div id="vsMenu"></div>
""")
js = r"""
/* ---------- Vorschau ---------- */
const VS={von:false,da:{}};
function vsKopf(){const k=klasseById(window.LUMO_KURS);document.getElementById('lzName').textContent=k.name;document.getElementById('lzInfo').textContent=k.label;document.title=k.name+', Vorschau';document.body.classList.remove('vs-menu')}
function vsMenu(){VS.von=false;st.praes=false;document.body.classList.add('vs-menu');document.title='Physik Oberstufe, Vorschau';window.scrollTo(0,0)}
function vsLeer(){st.testVon=null;st.praes=false;st.curPf=null;st.curP=null;st.editPf=null;st.editP=null;st.test=null;st.wahl=null;st.virt=null;st.stud=null;st.fasTest='n';st.fas=null;st.ltab='start'}
async function vsKurs(id){vsLeer();window.LUMO_KURS=id;st.lumoKurs=id;S.canTeach=true;S.lumoKey='lumo-vorschau';st.role='lehrer';st.bm=klasseById(id).modul;
  await loadTeacher();
  if(!VS.da[id]){VS.da[id]=1;await H.lzAlles()}
  st.ltab='start';render();vsKopf();document.getElementById('toast')?.remove();window.scrollTo(0,0)}
async function vsKind(id,mail,name){await vsKurs(id);vsLeer();S.canTeach=false;S.lumoKey='lumo-'+mail.replace(/[^a-z0-9]+/g,'-');st.role='schueler';await loadPublic();await openStudent(name,id,false);render();vsKopf();window.scrollTo(0,0)}
/* Kurzname → Vorlage und ein Kurs, in dem sie vorkommt (lieber von Anfang an dabei als zum Einblenden) */
const vsB=k=>/^ph/.test(k)?k:'po-'+k,vsS=['5','6g','6r','7g','7r','8g','8r'];
const vsIn=b=>'KO'+((vsS.find(q=>AHS_PLAN[q].n.includes(b))||vsS.find(q=>AHS_PLAN[q].x.includes(b))||'5').replace(/^5$/,'5r'));
async function vsPf(k,schritt,praes){const b=vsB(k);await vsKurs(vsIn(b));const pf=st.pfade.find(x=>x.vorlage==='v-'+b);if(!pf)return vsMenu();VS.von=true;
  if(praes)await H.praesPf(pf.id);else{await H.testPf(pf.id);st.curS=Math.min(Math.max(0,(schritt||1)-1),pf.schritte.length-1);render()}document.getElementById('toast')?.remove();window.scrollTo(0,0)}
function vsHash(){const h=decodeURIComponent(location.hash.slice(1));let m;
  if(m=/^kurs-([5-8][gr])$/.exec(h))return vsKurs('KO'+m[1]);
  if(h==='schueler')return vsKind('KO5r','lena@schule.example','Lena Fuchs');
  if((m=/^((?:ph[12]-)?[a-z]+)(?:-(\d+))?$/.exec(h))&&PF_VORLAGEN.some(v=>v.id==='v-'+vsB(m[1])))return vsPf(m[1],+m[2]||1);return vsMenu()}
function vsGeh(h){if(location.hash==='#'+h)vsHash();else location.hash=h}
function vsStart(){
  const alt=H.backTeacher;H.backTeacher=async()=>{if(VS.von){vsLeer();return vsGeh('liste')}return alt()};
  const V=b=>PF_VORLAGEN.find(v=>v.id==='v-'+b),kurz=b=>b.replace(/^po-/,''),neu=b=>/^po-/.test(b),z=new Set();
  const Bu=(h,t,p)=>`<button type="button"${p?' class="pri"':''} data-vs="${h}">${t}</button>`;
  const zusatz=(n,b)=>{const g=AHS_PLAN[n+'g'],r=AHS_PLAN[n+'r'];if(!g)return AHS_PLAN[n].n.includes(b)?'':'zum Einblenden';const G=g.n.includes(b),R=r.n.includes(b);return G&&R?'':G?'Gymnasium; im Realgymnasium zum Einblenden':R?'Realgymnasium; im Gymnasium zum Einblenden':'zum Einblenden'};
  const zeile=(n,b)=>{const t=zusatz(n,b);return`<div class="z"><span>${esc(V(b).titel)}${t?`<small>${t}</small>`:''}</span><div class="b">${Bu(kurz(b),'Öffnen',1)}<button type="button" data-vp="${kurz(b)}">▶ Präsentieren</button></div></div>`};
  const liste=['5','6','7','8'].map(n=>{const S=vsS.filter(q=>q[0]===n),L=[...S.flatMap(q=>AHS_PLAN[q].n),...S.flatMap(q=>AHS_PLAN[q].x)].filter(b=>neu(b)&&!z.has(b)&&z.add(b));return L.length?`<h3>${n}. Klasse</h3>`+L.map(b=>zeile(n,b)).join(''):''}).join('');
  const alle=[...new Set([...vsS.flatMap(q=>AHS_PLAN[q].n),...vsS.flatMap(q=>AHS_PLAN[q].x)])];
  const tab=`<table><thead><tr><th>Lernpfad</th>${vsS.map(q=>`<th>${q==='5'?'5':q[0]+(q[1]==='r'?' RG':' G')}</th>`).join('')}</tr></thead><tbody>${alle.map(b=>`<tr><th>${esc(V(b).titel)}${neu(b)?' <span class="neu">neu</span>':''}</th>${vsS.map(q=>`<td>${AHS_PLAN[q].n.includes(b)?'●':AHS_PLAN[q].x.includes(b)?'○':''}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
  document.getElementById('vsMenu').innerHTML=`<p>Alles läuft wie später in Lumo, mit erfundenen Schüler:innen. Gespeichert wird nichts: Beim Neuladen ist alles wieder wie am Anfang.</p>
   <div class="k"><div><h3>5. Klasse</h3><p class="small">Neuer Lehrplan. Energie über Kalorien und Kilowattstunden, „Kraft und Arbeit“ zum Einblenden.</p><div class="b">${Bu('kurs-5r','Kurs öffnen',1)}${Bu('schueler','als Schülerin')}</div></div>
   ${[['6','Bisheriger Lehrplan. Im Gymnasium beginnt Physik hier mit der Mechanik.'],['7','Bisheriger Lehrplan. Elektrizität, Licht, Quanten.'],['8','Bisheriger Lehrplan. Kerne, Relativität, Kosmos.']].map(([n,t])=>`<div><h3>${n}. Klasse</h3><p class="small">${t}</p><div class="b">${Bu('kurs-'+n+'g','Gymnasium',1)}${Bu('kurs-'+n+'r','Realgymnasium',1)}</div></div>`).join('')}</div>
   <h2>Die ${z.size} neuen Lernpfade</h2>${liste}
   <h2>Alle Lernpfade im Überblick</h2><p>● von Anfang an im Kurs, ○ zum Einblenden. Ohne „neu“: gemeinsam mit dem Abendgymnasium, Änderungen dort gelten auch hier.</p>${tab}<p class="small mut">Fassung %s</p>`;
  document.getElementById('vsMenu').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.vp)return vsPf(b.dataset.vp,1,true);vsGeh(b.dataset.vs)});
  document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href]');if(!a)return;const h=a.getAttribute('href');if(a.dataset.act==='lzHome'||!/^\.\/|^\?/.test(h))return;e.preventDefault();e.stopPropagation();if(h==='./')vsGeh('liste');else toast('Das geht erst in Lumo selbst, nicht in der Vorschau.')},true);
  window.addEventListener('hashchange',vsHash);vsHash();
}
""".replace("%s</p>`", f + "</p>`")
k = s.rindex("\n}\n</script>"); s = s[:k] + js + s[k:]
open(z, "w", encoding="utf-8").write(s); print(z, len(s))
