/* Skripten der neuen Lernpfade v-po-… einer Oberstufen-Klasse als PDF, mit den Nummern des Kurses: node pdfo.js 5r|6g|6r|8r ZIELORDNER NAME[,NAME] */
const{chromium}=require('playwright');const fs=require('fs');const[q,Z,N]=process.argv.slice(2);const w=ms=>new Promise(r=>setTimeout(r,ms));const B='https://abendgym-lumo.github.io/lumo/',n=q[0],r=q[1]==='r';
globalThis.window={};require('/home/user/lumo/config.js');const KL=window.LUMO_CONFIG.faecher.Physik.klassen,TH=(r&&KL.ahsR[n])||KL.ahs[n];
(async()=>{fs.mkdirSync(Z,{recursive:true});const b=await chromium.launch();const c=await b.newContext({viewport:{width:794,height:1100}});
/* unter der echten Adresse aus den eigenen Dateien laden, damit der QR-Code stimmt */
await c.route('**',r=>{const u=new URL(r.request().url());if(r.request().url().startsWith('data:')||u.protocol==='blob:')return r.continue();if(!u.href.startsWith(B))return r.abort();const f=u.pathname==='/lumo/physik.html'?'/tmp/srv/t_physik.html':'/home/user/lumo/'+u.pathname.slice(6);return fs.existsSync(f)&&fs.statSync(f).isFile()?r.fulfill({path:f}):r.abort()});
const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));
await p.addInitScript(k=>{localStorage.setItem('lumo.sitzung',JSON.stringify({name:'J',email:'j@schule.example',lehrkraft:true,kurse:[k],ts:Date.now()}));window.print=()=>{}},{id:'KO'+q,name:n+'. Klasse',fach:'Physik',modul:1,stufe:'Klasse',nr:n,sek:2,schulart:'ahs',zweig:r?'r':'',label:'x',l:'Schüler:innen',e:'Schüler:in',themen:TH,archiviert:false,n:0});
await p.goto(B+'physik.html?kurs=KO'+q+'&v=999999999999');await w(900);await p.evaluate(()=>H.lzAlles());await w(400);
for(const k of N.split(',')){const L=await p.evaluate(v=>{const x=st.pfade.find(x=>x.vorlage===v);return x&&[x.id,pfNr(x)]},'v-po-'+k);if(!L){console.log(k,'fehlt in',q);continue}
 await p.evaluate(id=>H.skAuf(id),L[0]);await w(1100);for(let i=0;i<30&&await p.evaluate(()=>!!document.querySelector('#skBlatt .anim-ctl'));i++)await w(200);await p.pdf({path:`${Z}/${k}.pdf`,printBackground:true,preferCSSPageSize:true});await p.evaluate(()=>H.skZu?H.skZu():0)}
console.log(q,N,er.slice(0,3));await b.close()})().catch(e=>{console.log('ABBRUCH',e.message.slice(0,300));process.exit(1)});
