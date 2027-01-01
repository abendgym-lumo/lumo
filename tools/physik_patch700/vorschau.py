"""Private Vorschau der Physik-Unterstufe (ohne Anmeldung, eine Datei, speichert nichts).
   python3 vorschau.py QUELLE(physik.html) ZIEL(index.html) FASSUNG
   Startseite: Kurse als Lehrkraft, Ansicht zweier Kinder, alle Lernpfade. #3-stromkreis öffnet den Lernpfad, #3-stromkreis-l die
   leichtere Fassung, #3-stromkreis-l-7 gleich Schritt 7, #kurs-KM3 den Kurs."""
import sys, json, subprocess
q, z, f = sys.argv[1:4]
s = open(q, encoding='utf-8').read()
def ers(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:70])
    s = s.replace(a, b)
sek = subprocess.check_output(['node', '-e', "global.window={};require('/home/user/lumo/config.js');const f=o=>{if(!o||typeof o!=='object')return null;if(o.sek1&&(o.sek1['2']||[]).includes('Schall und Hören'))return o.sek1;for(const k in o){const r=f(o[k]);if(r)return r}return null};process.stdout.write(JSON.stringify(f(window)))"]).decode()
KINDER = [['Amir Yilmaz', 'amir'], ['Anna Bauer', 'anna'], ['Ben Huber', 'ben'], ['Elif Demir', 'elif'], ['Jakob Maier', 'jakob'], ['Jonas Wolf', 'jonas'], ['Lena Fuchs', 'lena'], ['Mia Gruber', 'mia']]
teil = json.dumps([{'n': n, 'e': e + '@schule.example'} for n, e in KINDER], ensure_ascii=False)
i = s.index("  var s=null;try{s=JSON.parse(localStorage.getItem('lumo.sitzung')"); j = s.index("  window.LZFACH='Physik';")
s = s[:i] + """  var SEK=%s,TEIL=%s;
  var s={name:'Vorschau',email:'vorschau@schule.example',lehrkraft:true,schule:'Vorschau',ts:Date.now(),kurse:['ms','ahs'].reduce(function(o,a){return o.concat([2,3,4].map(function(m){return{id:(a==='ms'?'KM':'KA')+m,name:'Ph '+m+(a==='ms'?'B':'A'),fach:'Physik',modul:m,stufe:'Klasse',nr:String(m),sek:1,stufen:SEK,schulart:a,label:(a==='ms'?'Mittelschule':'AHS')+', '+m+'. Klasse',l:'Schüler:innen',e:'Schüler:in',themen:[],archiviert:false,n:TEIL.length,teil:TEIL}}))},[])};
  window.LUMO_SITZUNG=s;
""" % (sek, teil) + s[j:]
ers("const LS=(()=>{try{localStorage.setItem('_t','1');", "const LS=(()=>{try{throw 0;")   # nichts speichern
ers("if(s.lehrkraft&&window.LUMO_KL.length>1){", "if(false){")
ers("    if(c?.use){\n      const db=", "    if(false){\n      const db=")
ers("const hot=window.claude?.hot;", "const hot=null;")
ers("hot?.ready?hot.ready(boot):boot(hot?.data);", "boot().then(()=>vsStart());")
ers("  window.claude={use:", "  try{window.claude={use:"); ers("{save:save}:null)}};\n})();", "{save:save}:null)}}}catch(e){}\n})();")
ers("<title>Physik – Lumo</title>", """<title>Physik Unterstufe, Vorschau</title>
<meta name="claude:search" content="Vorschau der Physik-Lernpfade für die 2. bis 4. Klasse (Mittelschule und AHS) in Lumo. Jeder Lernpfad in zwei Fassungen, normal und leichter. Als Lehrkraft einen Beispielkurs öffnen, Fassungen zuteilen, als Kind schauen. Schlichte weiße Seite mit blauer Leiste.">""")
ers("<body>\n", """<body class="vs-menu">
<style>
[data-act=skAuf],[data-act=logout],#store,#lzWho,.lzab{display:none!important}
body.vs-menu>header,body.vs-menu #app{display:none}body:not(.vs-menu) #vsMenu,body:not(.vs-menu) #vsBar{display:none}
#vsBar{background:linear-gradient(90deg,#1d2b53,#2c3e7a);color:#fff;padding:14px 20px}#vsBar b{font-size:20px}
#vsMenu{max-width:1040px;margin:auto;padding:20px 20px 60px}
#vsMenu h2{margin:30px 0 8px}#vsMenu h3{margin:24px 0 4px}
#vsMenu .k{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(min(100%,290px),1fr))}
#vsMenu .k>div{border:1px solid #cfd5e6;border-top:4px solid #2c3e7a;border-radius:12px;padding:14px 16px;background:#f5f7fc}
#vsMenu .k h3{margin:0 0 4px}#vsMenu .k p{margin:0 0 12px}
#vsMenu .b{display:flex;gap:8px;flex-wrap:wrap}#vsMenu button{min-height:44px}
#vsMenu .z{border-top:1px solid var(--line);padding:10px 0;display:flex;gap:8px 14px;flex-wrap:wrap;align-items:center}
#vsMenu .z>span{flex:1 1 300px;font-weight:600}
</style>
<div id="vsBar"><b>Physik Unterstufe, Vorschau</b></div>
<div id="vsMenu"></div>
""")
js = r"""
/* ---------- Vorschau ---------- */
const VS={von:false,da:{}};
function vsKopf(){const k=klasseById(window.LUMO_KURS);document.getElementById('lzName').textContent=k.name;document.getElementById('lzInfo').textContent=k.label;document.title=k.name+', Vorschau';document.body.classList.remove('vs-menu')}
function vsMenu(){VS.von=false;st.praes=false;document.body.classList.add('vs-menu');document.title='Physik Unterstufe, Vorschau';window.scrollTo(0,0)}
function vsLeer(){st.testVon=null;st.praes=false;st.curPf=null;st.curP=null;st.editPf=null;st.editP=null;st.test=null;st.wahl=null;st.virt=null;st.stud=null;st.fasTest='n';st.fas=null;st.ltab='start'}
/* Kurs als Lehrkraft: beim ersten Öffnen alles hineinlegen und zwei Kindern die leichtere Fassung zuteilen */
async function vsKurs(id){vsLeer();window.LUMO_KURS=id;st.lumoKurs=id;S.canTeach=true;S.lumoKey='lumo-vorschau';st.role='lehrer';st.bm=klasseById(id).nr;
  await loadTeacher();
  if(!VS.da[id]){VS.da[id]=1;await H.lzAlles();
    if(id[1]==='M'){const L=fasLeute(klasseById(id));await fasSichern(z=>L.forEach(p=>{if(/^(Elif|Jonas)/.test(p.name))z.std[p.h]='l'}))}
    for(const p of fasN(st.pakete).slice(0,2)){delete p.versteckt;await dset('pakete/'+p.id,p)}}
  st.ltab='start';render();vsKopf();document.getElementById('toast')?.remove();window.scrollTo(0,0)}
async function vsKind(id,mail,name){await vsKurs(id);vsLeer();S.canTeach=false;S.lumoKey='lumo-'+mail.replace(/[^a-z0-9]+/g,'-');st.role='schueler';await loadPublic();await openStudent(name,id,false);render();vsKopf();window.scrollTo(0,0)}
async function vsPf(k,schritt,praes){const l=/-l$/.test(k),b=k.replace(/-l$/,''),id='KM'+k[0];await vsKurs(id);const pf=st.pfade.find(x=>x.vorlage==='v-pu'+b+(l?'-l':''));if(!pf)return vsMenu();VS.von=true;
  if(praes)await H.praesPf(pf.id);else{await H.testPf(pf.id);st.curS=Math.min(Math.max(0,(schritt||1)-1),pf.schritte.length-1);render()}document.getElementById('toast')?.remove();window.scrollTo(0,0)}
function vsHash(){const h=decodeURIComponent(location.hash.slice(1));let m;
  if(m=/^kurs-(K[MA][234])$/.exec(h))return vsKurs(m[1]);
  if(h==='kind-normal')return vsKind('KM3','ben@schule.example','Ben Huber');if(h==='kind-leichter')return vsKind('KM3','elif@schule.example','Elif Demir');
  if(m=/^([234]-[a-z]+(?:-l)?)(?:-(\d+))?$/.exec(h))return vsPf(m[1],+m[2]||1);return vsMenu()}
function vsGeh(h){if(location.hash==='#'+h)vsHash();else location.hash=h}
function vsStart(){
  const alt=H.backTeacher;H.backTeacher=async()=>{if(VS.von){vsLeer();return vsGeh('liste')}return alt()};
  const KL=[2,3,4],li=m=>PF_VORLAGEN.filter(v=>v.sek===1&&+v.m===m&&!v.leicht);
  const zeile=(t,i)=>{const k=t.id.slice(4);return`<div class="z"><span>${t.m}.${i+1} ${esc(t.titel)}</span><div class="b"><button type="button" class="pri" data-vs="${k}">normal</button><button type="button" data-vs="${k}-l">leichter</button><button type="button" data-vp="${k}">▶ Präsentieren</button></div></div>`};
  document.getElementById('vsMenu').innerHTML=`<p>Alles läuft wie später in Lumo, mit erfundenen Kindern. Gespeichert wird nichts: Beim Neuladen ist alles wieder wie am Anfang.</p>
   <div class="k"><div><h3>Mittelschule, als Lehrkraft</h3><p class="small">Jeder Lernpfad normal und leichter. Zwei Kinder haben schon die leichtere Fassung. Probier „Zuteilen“ auf einer Kachel.</p><div class="b">${KL.map(m=>`<button type="button" class="pri" data-vs="kurs-KM${m}">${m}. Klasse</button>`).join('')}</div></div>
   <div><h3>AHS-Unterstufe, als Lehrkraft</h3><p class="small">Dieselben Lernpfade, zuerst nur normal. Die leichteren lassen sich im Kurs einschalten.</p><div class="b">${KL.map(m=>`<button type="button" class="pri" data-vs="kurs-KA${m}">${m}. Klasse</button>`).join('')}</div></div>
   <div><h3>Als Kind, Mittelschule 3. Klasse</h3><p class="small">So sehen zwei Kinder denselben Kurs. Nirgends steht, welche Fassung es ist.</p><div class="b"><button type="button" data-vs="kind-normal">Ben (normal)</button><button type="button" data-vs="kind-leichter">Elif (leichter)</button></div></div></div>
   <h2>Alle Lernpfade</h2>${KL.map(m=>`<h3>${m}. Klasse</h3>`+li(m).map(zeile).join('')).join('')}<p class="small mut">Fassung %s</p>`;
  document.getElementById('vsMenu').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.vp)return vsPf(b.dataset.vp,1,true);vsGeh(b.dataset.vs)});
  document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href]');if(!a)return;const h=a.getAttribute('href');if(a.dataset.act==='lzHome'||!/^\.\/|^\?/.test(h))return;e.preventDefault();e.stopPropagation();if(h==='./')vsGeh('liste');else toast('Das geht erst in Lumo selbst, nicht in der Vorschau.')},true);
  window.addEventListener('hashchange',vsHash);vsHash();
}
""".replace("%s</p>`", f + "</p>`")
k = s.rindex("\n}\n</script>"); s = s[:k] + js + s[k:]
open(z, "w", encoding="utf-8").write(s); print(z, len(s))
