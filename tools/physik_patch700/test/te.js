/* Aufgabenlogik prüfen: node te.js '<regex für ids>' [shot]
   A: reine Logik (richtige Antwort angenommen, err-Distraktoren, Vorlagen aufgelöst, MC 4 Optionen mit fb, Lücken, Zuordnung)
   B: Oberfläche (richtig ausgefüllt → alles ✓)   C: Tabellen mit typischen Fehlern (fe). Braucht t_physik.html auf Port 8765. */
const { chromium } = require('playwright');
const U='http://localhost:8765/';const RX=new RegExp(process.argv[2]||'^pu3-');const SHOT=process.argv[3]==='shot';
const sess=JSON.stringify({name:'J L',email:'j.l@ahs.at',lehrkraft:true,kurse:[2,3,4].map(m=>({id:'KPU'+m,name:'Ph '+m+'A',fach:'Physik',modul:m,stufe:'Klasse',nr:String(m),sek:1,schulart:'ahs',label:'Klasse '+m+'A',l:'Schüler:innen',e:'Schüler:in',themen:[],archiviert:false,n:0})),ts:Date.now()});
const OB=/po-/.test(process.argv[2]||'');const sessO=JSON.stringify({name:'J L',email:'j.l@ahs.at',lehrkraft:true,kurse:[{id:'KPO',name:'Ph 5A',fach:'Physik',modul:1,stufe:'Klasse',nr:'5',sek:2,schulart:'ahs',zweig:'r',label:'Klasse 5A',l:'Schüler:innen',e:'Schüler:in',themen:['Energie'],archiviert:false,n:0}],ts:Date.now()});
const w=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1400,height:1000},deviceScaleFactor:1});await ctx.route('https://**',r=>r.abort());const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error'&&!/ERR_FAILED/.test(m.text()))errs.push('console: '+m.text())});
 await p.addInitScript(s=>{localStorage.setItem('lumo.sitzung',s)},OB?sessO:sess);
 await p.goto(U+'t_physik.html?kurs='+(OB?'KPO':'KPU'+((process.argv[2]||'').match(/pu(\d)/)?.[1]||3))+'&tab=bank&v=999999999999');await w(1200);
 await p.evaluate(()=>{window.tbCells=t=>{const o=[];(t.tab||[]).forEach((r,i)=>r.forEach((c,j)=>{if(/^\?/.test(String(c)))o.push([i,j])}));return o};window.tbSoll=(c,I)=>{c=String(c);const m=c.match(/^\?T:(\w{1,3}):(.*)$/);return m?(/{/.test(m[2])?tplRaw(m[2].split('§')[0],I?.vals||{},{}):m[2].split('§')[0]):tplRaw(c.slice(1).split('§')[0],I?.vals||{},{})}});
 const ids=await p.evaluate(rx=>BANK.filter(t=>new RegExp(rx).test(t.id)).map(t=>t.id),RX.source);
 console.log('Aufgaben:',ids.length);
 const A=await p.evaluate(ids=>{const R=[];const fr=s=>/\{(?![\d{])[^}]*\}|NaN|undefined|Infinity/.test(String(s).replace(/\{\{[^}]*\}\}/g,''));
  const seen=new Set();
  for(const id of ids){if(seen.has(id))R.push(id+': doppelt');seen.add(id);const t=taskById(id);if(!t){R.push(id+': fehlt');continue}try{prep(t)}catch(e){R.push(id+': prep '+e.message);continue}
   if(!t.th||!t.ti||!t.text)R.push(id+': th/ti/text fehlt');if(!t.lsg)R.push(id+': lsg fehlt');
   if(t.bild&&!BILDER[t.bild])R.push(id+': Bild '+t.bild+' fehlt');
   const parts=t.typ==='teile'?t.teile:[t];
   if(t.typ==='mc'){if(t.opts.length!==(/-l$/.test(t.id)?3:4))R.push(id+': '+t.opts.length+' Optionen');if((t.fb||[]).length!==t.opts.length)R.push(id+': fb '+(t.fb||[]).length);if(t.fb&&t.fb.slice(1).some(x=>!x))R.push(id+': fb leer bei Distraktor')}
   if(t.typ==='zuord'){if(!t.paare||t.paare.length<3)R.push(id+': zuord '+(t.paare||[]).length)}
   if(t.typ==='luecke'){const g=t._lk.gaps;if(!g.length||g.some(q=>q.length<2))R.push(id+': Lücken '+g.map(q=>q.length).join('/'))}
   if(t.typ==='klick'){if(!t.graph)R.push(id+': klick ohne graph');if(!t.bereiche&&!t.punkte)R.push(id+': klick ohne bereiche')}
   if(t.typ==='tabelle'){const cs=tbCells(t);if(!cs.length)R.push(id+': Tabelle ohne ?-Zellen');for(const k of Object.keys(t.fe||{}))if(+k>=cs.length)R.push(id+': fe '+k+' außerhalb');}
   for(let s=0;s<6;s++){let I;try{I=inst(t,'seed'+s)}catch(e){R.push(id+' s'+s+': inst '+e.message);break}
    for(const k of ['text','lsg','hint']){if(t[k]){const x=tplRaw(t[k],I.vals,{});if(fr(x))R.push(id+' '+k+': '+x.slice(0,80))}}
    (t.opts||[]).concat(t.fb||[]).forEach(o=>{const x=tplRaw(o,I.vals,{});if(fr(x))R.push(id+' opt/fb: '+x.slice(0,60))});
    parts.forEach((x,j)=>{const Ij=t.typ==='teile'?I.parts[j]:I;const tag=id+(t.typ==='teile'?' '+'abcdefg'[j]:'');
     if(x.typ)return;
     const V=Ij.ERG!=null?Ij.ERG:Ij.V,VS=Ij.V;const tol=x.tol!=null?+x.tol:0.02;const df=x._du?x._du.f:1;
     if(!isFinite(V)){R.push(tag+' s'+s+': Lösung '+V);return}
     const pc=x.std==='%';const fm=v=>(x.rech?[].concat(x.rech)[0]+' = ':'')+String(+(pc?v*100:v).toFixed(6)).replace('.',',')+(pc?' %':x._disp?' '+x._disp:x.u?' '+x.u:x.eh?' '+x.eh:'');const inp=fm(V);const r=check(x,Ij,inp,tol);if(!r.ok)R.push(tag+' s'+s+': richtige Antwort '+inp+' abgelehnt: '+r.msg);
     const rd=Math.abs(V)>=1?+V.toFixed(2):+V.toPrecision(3);const r3=check(x,Ij,fm(rd),tol);if(!r3.ok&&s===0)R.push(tag+': gerundet '+rd+' abgelehnt: '+r3.msg);
     (x.err||[]).forEach(([e,msg])=>{let v;try{v=ev(e,Ij.vals)}catch(_){R.push(tag+': err '+e+' nicht auswertbar');return}
      if(Math.abs(v-VS)<=Math.abs(VS)*tol+1e-9){R.push(tag+' s'+s+': err '+e+' = richtige Antwort ('+v+')');return}
      const r2=check(x,Ij,fm(v/df),tol);if(r2.ok||!String(r2.msg).includes(tplRaw(msg,Ij.vals,{}).slice(0,15)))R.push(tag+' s'+s+': err '+e+' → '+(r2.ok?'ok':r2.msg).slice(0,90))});
    })}
  }return [...new Set(R)]},ids);
 console.log('A Logik:',A.length?'\n'+A.join('\n'):'alles ok');
 const open=async id=>{await p.evaluate(id=>{const t=taskById(id);st.bm=t.m;st.bth='';st.sel=id;st.prevFb=null;st.prevShow=false;render()},id);await w(200)};
 const fill=async(id,over)=>p.evaluate(({id,over})=>{const t=taskById(id);prep(t);const box=document.querySelector('.bankpv');if(!box)throw new Error('keine Vorschau');const I=inst(t,st.prevSeed+t.id);const num=v=>t.std==='%'?String(+(v*100).toFixed(6)).replace('.',',')+' %':String(+(+v).toFixed(6)).replace('.',',');
   const set=(e,v)=>{e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))};
   const mcClick=(name,n)=>{for(let k=0;k<n;k++){const e=box.querySelector(`input[name="${name}"][value="${k}"]`)||box.querySelector(`#${name}-${k}`);if(!e)throw new Error('mc '+name+' '+k);e.click()}};
   if(t.typ==='mc'){const r=box.querySelector('input[type=radio],input[type=checkbox]');mcClick(r.name,+t.n||1)}
   else if(t.typ==='zuord'){t.paare.forEach((pr,i)=>{const s=box.querySelector('#zu-prev-'+i);const o=[...s.options].find(o=>o.textContent.trim()===pr[1].trim())||[...s.options].find(o=>o.value===String(i));set(s,o.value)})}
   else if(t.typ==='luecke'){[...box.querySelectorAll('select.lk')].forEach((s,g)=>{const want=t._lk.gaps[g][0];const o=[...s.options].find(o=>o.textContent.trim()===want.trim());if(!o)throw new Error('Option fehlt '+want);set(s,o.value)})}
   else if(t.typ==='tabelle'){tbCells(t).forEach((c,n)=>{const e=box.querySelector('#tb-prev-'+n);set(e,over&&over[n]!=null?over[n]:tbSoll(t.tab[c[0]][c[1]],I))})}
   else if(t.typ==='klick'||t.typ==='einordnen'){return 'klick'}
   else{const e=box.querySelector('#ans-prev')||box.querySelector('input[type=text]');set(e,num(I.ERG!=null?I.ERG:I.V)+(t._disp?' '+t._disp:t.u?' '+t.u:t.eh?' '+t.eh:''))}
   const pb=[...box.querySelectorAll('button')].find(b=>b.textContent.trim()==='Prüfen');if(!pb)throw new Error('kein Prüfen');pb.click();return true},{id,over});
 const read=()=>p.evaluate(()=>{const box=document.querySelector('.bankpv');return [...box.querySelectorAll('.fb, .tbfb, .fbz')].map(f=>(/\bok\b/.test(f.className)?'✓':/bad|err|no\b/.test(f.className)?'✗':'?')+' '+f.textContent.trim().replace(/\s+/g,' ').slice(0,140))});
 const B=[];
 for(const id of ids){try{await open(id);const r=await fill(id,null);if(r==='klick')continue;await w(250);const fb=await read();const bad=fb.filter(x=>!x.startsWith('✓'));if(!fb.length||bad.length)B.push(id+': '+(fb.join(' | ')).slice(0,400));
   if(SHOT){const bx=await p.$('.bankpv');await bx.screenshot({path:`/tmp/pw/te_${id}.png`})}}catch(e){B.push(id+': FEHLER '+e.message.slice(0,200))}}
 console.log('B Oberfläche richtig:',B.length?'\n'+B.join('\n'):'alles ok');
 const C=[];
 const tabs=await p.evaluate(ids=>ids.filter(i=>taskById(i).typ==='tabelle').map(i=>{const t=taskById(i);return{id:i,fe:t.fe||{},n:tbCells(t).length}}),ids);
 for(const T of tabs){for(const [cell,list] of Object.entries(T.fe)){for(const [e,msg] of list){await open(T.id);const val=String(e).replace(/(\d)\.(\d)/g,'$1,$2');const over={};over[cell]=val;await fill(T.id,over);await w(220);const fb=(await read()).join(' | ');if(!fb.includes(String(msg).slice(0,20)))C.push(T.id+' Zelle '+cell+' = '+val+': '+fb.slice(0,200))}}}
 console.log('C typische Fehler:',C.length?'\n'+C.join('\n'):'alles ok');
 console.log('Konsole:',errs.length?errs.slice(0,5):'keine Fehler');await b.close()})()
