/* Alle Skripten einer Klasse mit richtigen Nummern als PDF: node pdfalle.js KLASSE normal|leichter ZIELORDNER. Danach pdfunite. */
const{chromium}=require('playwright');const fs=require('fs');const[m,F,Z]=process.argv.slice(2);const w=ms=>new Promise(r=>setTimeout(r,ms));const B='https://abendgym-lumo.github.io/lumo/';
(async()=>{fs.mkdirSync(Z,{recursive:true});const b=await chromium.launch();const c=await b.newContext({viewport:{width:794,height:1100}});
/* unter der echten Adresse aus den eigenen Dateien laden, damit der QR-Code stimmt */
await c.route('**',r=>{const u=new URL(r.request().url());if(r.request().url().startsWith('data:')||u.protocol==='blob:')return r.continue();if(!u.href.startsWith(B))return r.abort();const f=u.pathname==='/lumo/physik.html'?'/tmp/srv/t_physik.html':'/home/user/lumo/'+u.pathname.slice(6);return fs.existsSync(f)&&fs.statSync(f).isFile()?r.fulfill({path:f}):r.abort()});
const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));
await p.addInitScript(k=>{localStorage.setItem('lumo.sitzung',JSON.stringify({name:'J',email:'j@schule.example',lehrkraft:true,kurse:[k],ts:Date.now()}));window.print=()=>{}},{id:'KM'+m,name:m+'. Klasse',fach:'Physik',modul:+m,stufe:'Klasse',nr:m,sek:1,schulart:'ms',label:'x',l:'Schüler:innen',e:'Schüler:in',themen:[],archiviert:false,n:0});
await p.goto(B+'physik.html?kurs=KM'+m+'&v=999999999999');await w(900);await p.evaluate(()=>H.lzAlles());await w(400);
const L=await p.evaluate(l=>st.pfade.filter(x=>fasL(x)===l).map(x=>[x.id,pfNr(x),x.vorlage]),F==='leichter');
for(const[id,nr,v]of L){await p.evaluate(id=>H.skAuf(id),id);await w(1100);for(let i=0;i<30&&await p.evaluate(()=>!!document.querySelector('#skBlatt .anim-ctl'));i++)await w(200);await p.pdf({path:`${Z}/${m}-${F}-${String(nr).padStart(2,'0')}.pdf`,printBackground:true,preferCSSPageSize:true});await p.evaluate(()=>H.skZu?H.skZu():0)}
console.log(m,F,L.length,er.slice(0,3));await b.close()})().catch(e=>{console.log('ABBRUCH',e.message.slice(0,300));process.exit(1)});
