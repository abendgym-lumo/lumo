/* ---------- Physik Unterstufe (patch700, ab 01.01.2027) ----------
   Animationen pu…, Bilder 'pu-…' für 2. bis 4. Klasse. Hilfen aus patch500 (phSzene, phAnz, phPf, phRe, phTomS …).
   puWerk = Werkzeug zum Ausprobieren: Regler (reg), Auswahl (wahl), Knöpfe (knopf), anklickbare Teile (data-pk), laufendes Bild (tick).
   puQuiz = kurzes Spiel: Bild, Frage, 2 bis 4 Antworten, sofort Rückmeldung, am Ende Punkte. Geht auch am Beamer mit Handzeichen.
   foto:{…} bei einer Animation = Eintrag für das Skriptum (wie SK_FOTO). */
const PU_U='#c05a00',PU_I='#1f4e9e',PU_Q='#c0392b',PU_M='#7d3c98',PU_G='#1e8449',PU_K='#1b2631';
const puText=(el,s)=>{if(el._t!==s){el._t=s;el.textContent='';phSub(el,s)}};
function puBox(box){box.classList.add('par');const E=(t,c,p)=>{const e=document.createElement(t);e.className=c;p.appendChild(e);return e};
  const gd=E('div','par-g',box),inf=E('div','par-info',box),pf=E('p','par-f',inf),pd=E('p','par-v',inf);pf.setAttribute('aria-live','polite');pd.style.margin='0 0 6px';return{E,gd,inf,pf,pd}}
const puSvg=(h,s,al,rolle)=>`<svg viewBox="0 0 360 ${h}" width="360" height="${h}" font-family="Arial,Helvetica,sans-serif" role="${rolle||'img'}" aria-label="${esc(al)}">${s}</svg>`;
function puWerk(box,o){const{gd,pf,pd}=puBox(box),S=Object.assign({},o.S),sl={};let lauf=false,bt=null,sync=false;
  const mal=()=>{const a=document.activeElement,ak=a&&gd.contains(a)?a.closest('[data-pk]')?.dataset.pk:null,[s,al]=o.mal(S);gd.innerHTML=puSvg(o.h,s,al,o.klick?'group':'img');if(ak!=null)gd.querySelector(`[data-pk="${ak}"]`)?.focus({preventScroll:true});const q=o.text(S);puText(pf,q[0]);puText(pd,q[1]||'')};
  const angl=()=>{sync=true;for(const k in sl)if(+sl[k].i.value!==S[k])sl[k].set(S[k]);sync=false};
  const nach=()=>{angl();mal()};
  if(o.reg){const c=animCtl(box);c.classList.add('par-sl');o.reg.forEach(([k,n,a,b,st,tx])=>{const l=animSlider(c,n,a,b,st,S[k],v=>n+': '+(tx?tx(v):String(v).replace('.',',')),v=>{if(sync)return;S[k]=v;o.neu&&o.neu(S,k);mal()});sl[k]=l})}
  if(o.wahl){const c=animCtl(box);S._w=phWahl(c,o.wahl.map(([t,fn])=>[t,()=>{fn(S);nach()}]),o.akt||0)}
  if(o.knopf||o.tick){const c=animCtl(box);c.classList.add('ph-ctl');
    if(o.tick){const t0=o.start||'▶ Los';const setz=()=>{bt.textContent=lauf?'❚❚ Pause':t0;bt.classList.toggle('pri',!lauf)};
      bt=animBtn(c,t0,()=>{if(lauf){lauf=false;setz();return}if(qgRuhig()){for(let i=0;i<40;i++)o.tick(S,.05);nach();return}lauf=true;setz();let z0=performance.now();const f=z=>{if(!box.isConnected){lauf=false;return}if(!lauf)return;const r=o.tick(S,Math.min(.06,(z-z0)/1000));z0=z;nach();if(r===false){lauf=false;setz();return}requestAnimationFrame(f)};requestAnimationFrame(f)});bt.style.minWidth=Math.max(t0.length,8)*.62+2+'em';setz()}
    (o.knopf||[]).forEach(([t,fn])=>animBtn(c,t,()=>{fn(S);nach()}))}
  if(o.klick){const g=e=>{const k=e.target.closest?.('[data-pk]');if(!k)return;if(e.type==='keydown'){if(e.key!=='Enter'&&e.key!==' ')return;e.preventDefault()}o.klick(S,k.dataset.pk);nach()};gd.addEventListener('click',g);gd.addEventListener('keydown',g)}
  gd._puS=f=>{f(S);nach()};gd._puTick=n=>{for(let i=0;i<n;i++)o.tick&&o.tick(S,.05);nach()};mal()}
/* anklickbarer Teil einer Zeichnung */
const puKl=(k,name,s,an)=>`<g data-pk="${k}" role="button" tabindex="0" aria-label="${esc(name)}"${an!=null?` aria-pressed="${!!an}"`:''} style="cursor:pointer">${s}</g>`;
function puQuiz(box,o){const{E,gd,pf,pd}=puBox(box),R=o.R,n=R.length;let i=0,p=0,w=-1,fertig=false;box.classList.add('pu-quiz');
  const c=animCtl(box),c2=animCtl(box);c2.classList.add('ph-ctl');
  const mal=()=>{c.textContent='';c2.textContent='';
    if(fertig){gd.innerHTML=puSvg(o.h,puPokal(180,o.h/2-6,p,n),`${p} von ${n} richtig`);puText(pf,`${p} von ${n} richtig`);puText(pd,p===n?'Alles richtig. Erklär die schwierigste Frage jemandem, der nicht dabei war.':p>=n*.6?'Gut. Schau dir die Fragen an, bei denen du unsicher warst.':'Probier es gleich noch einmal, du hast die Erklärungen jetzt gelesen.');animBtn(c2,'↺ Nochmal',()=>{i=p=0;w=-1;fertig=false;mal()}).className='pri';return}
    const[b,f,O,r,wa]=R[i];gd.innerHTML=puSvg(o.h,(b?b(w):'')+svgT(326,16,`${i+1} von ${n}`,{s:13,b:1,a:'end',c:'#5b6275',bg:'#fff'}),f);puText(pf,f);
    puText(pd,w<0?'':(w===r?'✓ Richtig. ':'✗ Nicht ganz. ')+wa);pd.className='par-v'+(w<0?'':w===r?' pu-ok':' pu-no');
    O.forEach((t,j)=>{const k=animBtn(c,(w>=0?(j===r?'✓ ':j===w?'✗ ':''):'')+t,()=>{if(w>=0)return;w=j;if(j===r)p++;mal();c2.querySelector('button')?.focus({preventScroll:true})});k.className='ph-wahl'+(w>=0&&j===r?' pu-r':w===j?' pu-f':'');if(w>=0)k.setAttribute('aria-disabled','true')});
    if(w>=0)animBtn(c2,i<n-1?'Weiter ▶':'Ergebnis ▶',()=>{if(i<n-1){i++;w=-1}else fertig=true;mal();(c.querySelector('button')||c2.querySelector('button')).focus({preventScroll:true})}).className='pri'};
  gd._puQ=(k,a)=>{i=k;w=a;mal()};mal()}
const puPokal=(x,y,p,n)=>{let s='';for(let k=0;k<n;k++){const a=x+(k-(n-1)/2)*38,g=k<p;let d='';for(let q=0;q<10;q++){const r=q%2?6.5:15,t=-Math.PI/2+q*Math.PI/5;d+=(q?'L':'M')+f1(a+r*Math.cos(t))+' '+f1(y+r*Math.sin(t))}s+=`<path d="${d}Z" fill="${g?'#f7c600':'#eceff1'}" stroke="${g?'#9a7d0a':'#9aa5b1'}" stroke-width="2" stroke-linejoin="round"/>`}return s};
/* Zeichenhilfen */
const puKr=(x,y,r,f,st,w,o)=>`<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(r)}" fill="${f||'none'}"${st?` stroke="${st}" stroke-width="${w||2}"`:''}${o||''}/>`;
const puEl=(x,y,a,b,f,st,w,o)=>`<ellipse cx="${f1(x)}" cy="${f1(y)}" rx="${f1(a)}" ry="${f1(b)}" fill="${f||'none'}"${st?` stroke="${st}" stroke-width="${w||2}"`:''}${o||''}/>`;
const puPa=(d,f,st,w,o)=>`<path d="${d}" fill="${f||'none'}"${st?` stroke="${st}" stroke-width="${w||2}" stroke-linejoin="round" stroke-linecap="round"`:''}${o||''}/>`;
const puPo=(P,f,st,w,o)=>puPa('M'+P.map(p=>f1(p[0])+' '+f1(p[1])).join(' L')+' Z',f,st,w,o);
const puTx=(x,y,t,o)=>svgT(x,y,t,Object.assign({s:14,b:1,a:'middle'},o));
const puSo=(x,y,r)=>{let s='';for(let i=0;i<8;i++){const a=i*Math.PI/4;s+=svgL(x+r*1.25*Math.cos(a),y+r*1.25*Math.sin(a),x+r*1.6*Math.cos(a),y+r*1.6*Math.sin(a),'#f39c12',2.6)}return s+puKr(x,y,r,'#f7c600','#d68910',2)};
/* Glühlämpchen mit Gewinde und Fußpunkt, Spitze unten bei (x | y); h Helligkeit 0 bis 1 */
const puGl=(x,y,h,s)=>{s=s||1;const P=(a,b)=>f1(x+a*s)+' '+f1(y+b*s);return(h>0?puKr(x,y-46*s,(26+20*h)*s,'#f7dc6f',0,0,` opacity="${(.2+.45*h).toFixed(2)}"`):'')+puPa(`M${P(-8,-24)} C${P(-10,-32)} ${P(-18,-36)} ${P(-18,-47)} A${f1(18*s)} ${f1(18*s)} 0 0 1 ${P(18,-47)} C${P(18,-36)} ${P(10,-32)} ${P(8,-24)} Z`,h>0?'#fff6b8':'#f4f8fb','#333',2)+
  puPa(`M${P(-5,-24)} L${P(-7,-46)} M${P(5,-24)} L${P(7,-46)}`,0,'#777',1.6)+puPa(`M${P(-7,-46)} q${f1(1.75*s)} ${f1(-5*s)} ${f1(3.5*s)} 0 t${f1(3.5*s)} 0 t${f1(3.5*s)} 0 t${f1(3.5*s)} 0`,0,h>0?'#e67e22':'#555',2)+
  phRe(x-8*s,y-24*s,16*s,18*s,'#b7bdc4',' stroke="#333" stroke-width="1.8"')+[-19,-14,-9].map(b=>svgL(x-8*s,y+b*s+1.5,x+8*s,y+b*s-1.5,'#666',1.4)).join('')+puPa(`M${P(-6,-6)} L${P(6,-6)} L${P(3,0)} L${P(-3,0)} Z`,'#7f8c8d','#333',1.6)};
/* Flachbatterie 4,5 V, linke obere Ecke (x | y), 64 × 52, zwei Blechzungen oben: kurz = Plus, lang = Minus */
const puFb=(x,y)=>phRe(x,y,64,52,'#2e86c1',' rx="4" stroke="#1b2631" stroke-width="1.8"')+phRe(x,y+14,64,24,'#f4d03f')+puTx(x+32,y+31,'4,5 V',{s:14})+phRe(x+10,y-14,7,16,'#c9a227',' stroke="#6e5a10" stroke-width="1.2"')+phRe(x+46,y-22,7,24,'#c9a227',' stroke="#6e5a10" stroke-width="1.2"')+puTx(x+13,y+11,'+',{s:13,c:'#fff'})+puTx(x+50,y+11,'−',{s:13,c:'#fff'});
/* Schalter zwischen (x | y) und (x+46 | y) */
const puSch=(x,y,zu)=>puKr(x,y,4,'#333')+puKr(x+46,y,4,'#333')+(zu?svgL(x,y,x+46,y,'#333',3.4):svgL(x,y,x+38,y-22,'#333',3.4));
const puH=(a,b,t)=>{const p=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),A=p(a),B=p(b);return'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*Math.max(0,Math.min(1,t)))).join(',')+')'};
/* Pfeil mit Beschriftung */
const puNot=(x1,y1,x2,y2,t,o)=>svgL(x1,y1,x2,y2,'#555',1.6)+puKr(x2,y2,2.6,'#555')+puTx(x1+(o?.dx||0),y1+(o?.dy??-5),t,Object.assign({s:13.5,c:'#333'},o));
