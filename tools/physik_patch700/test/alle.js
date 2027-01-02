/* Alle Lernpfade einer Klasse schnell auf Überlauf prüfen, ohne Bilder: node alle.js KLASSE BREITE [praes] */
const{chromium}=require('playwright');const[mz,W,PR]=process.argv.slice(2);/* 1 bis 4 = Unterstufe, 5r 6g 6r 7g … = AHS-Oberstufe mit Zweig */const m=mz[0],O=+m>4;globalThis.window={};require('/home/user/lumo/config.js');const KL=window.LUMO_CONFIG.faecher?.Physik?.klassen,TH=O?((mz[1]==='r'&&KL.ahsR[m])||KL.ahs[m]):[];const w=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:+W,height:PR?768:800}});await c.route('https://**',r=>r.abort());const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));
await p.addInitScript(k=>localStorage.setItem('lumo.sitzung',JSON.stringify({name:'J',email:'j@ms.at',lehrkraft:true,kurse:[k],ts:Date.now()})),{id:'KA'+m,name:'Ph '+m+'A',fach:'Physik',modul:O?1:+m,stufe:'Klasse',nr:m,sek:O?2:1,schulart:O?'ahs':'ms',zweig:mz[1]==='r'?'r':'',label:'x',l:'Schüler:innen',e:'Schüler:in',themen:TH,archiviert:false,n:0});
await p.goto('http://localhost:8765/t_physik.html?kurs=KA'+m+'&v=999999999999');await w(900);await p.evaluate(()=>H.lzAlles());await w(500);
const L=await p.evaluate(()=>[...st.pfade.map(x=>['pf',x.id,x.vorlage,x.schritte.length]),...st.pakete.map(x=>['pk',x.id,x.vorlage,x.aufgaben.length])]);let n=0;
for(const[a,id,v,z]of L){if(a==='pk'&&PR)continue;await p.evaluate(([a,id,PR])=>a==='pk'?H.testP(id):PR?H.praesPf(id):H.testPf(id),[a,id,PR]);await w(60);
 for(let i=0;i<z;i++){const o=await p.evaluate(async([a,i,PR])=>{if(a==='pk')st.curT=i;else st.curS=i;st.praesK=0;render();document.getElementById('toast')?.remove();await new Promise(r=>requestAnimationFrame(()=>setTimeout(r,25)));
   if(PR)document.querySelectorAll('.praes [data-k]').forEach(e=>{e.setAttribute('data-auf','1');e.style.visibility='visible'});
   const r=[],B=document.documentElement.clientWidth;if(document.documentElement.scrollWidth>B+1)r.push('Seite '+document.documentElement.scrollWidth);
   document.querySelectorAll('.merke,table,.tw,.scroll,main p,main svg,button').forEach(e=>{const q=e.getBoundingClientRect();if(!q.width||q.right<=B+1||e.closest('.pf-nav,.lztabs'))return;r.push(e.tagName+'.'+String(e.className?.baseVal??e.className).slice(0,20)+' '+Math.round(q.right)+' '+e.textContent.slice(0,40))});
   document.querySelectorAll('.tw,.scroll').forEach(e=>{if(e.scrollWidth>e.clientWidth+2)r.push('rollt '+e.scrollWidth+'>'+e.clientWidth+' '+e.textContent.slice(0,40))});
   if(/\[\[|undefined|NaN|\*\*/.test(document.querySelector('main').innerText))r.push('Text: '+document.querySelector('main').innerText.match(/.{0,30}(\[\[|undefined|NaN|\*\*).{0,30}/)?.[0]);return r},[a,i,PR]);n++;
  if(o.length)console.log(v,'Schritt',i+1,o.slice(0,2).join(' | '))}
 await p.evaluate(()=>{st.testVon=null;st.curPf=null;st.curP=null;st.praes=false;st.role='lehrer'})}
console.log('Klasse',mz,W,PR||'',n,'Ansichten',er.length?'FEHLER '+[...new Set(er)].slice(0,3):'keine Fehler');await b.close()})().catch(e=>{console.log('ABBRUCH',e.message.slice(0,400));process.exit(1)});
