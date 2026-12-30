/* ---------- Physik Oberstufe (patch500) ---------- */
/* Messstationen und Animationen für die Physik-Lernpfade Modul 1 und 2 (30.12.2026, Johannes: „Animationen, damit man das Messen trainiert“).
   Hilfen aus dem Master: animCanvas, animCtl, animBtn, animChk, animSlider, animInfo, animLoop, aTxt, pfeil, rr, de, aRnd.
   Eigene Hilfen: phN (Zahl mit Komma), phTab (Messwert-Tabelle unter der Zeichnung), phWahl (Umschaltknöpfe). */
const phN=(v,d)=>{const z=(+v).toFixed(d==null?1:d);return de(+z===0?z.replace('-',''):z.replace('-','−'))};
const phHoch=n=>String(n).replace(/[-−]/,'⁻').replace(/\d/g,c=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[c]);
/* Text im Canvas: F_Z wird tiefgestellt, o.hof = weißer Rand (Text über Linien lesbar) */
function phT(x,s,px,py,o){o=o||{};s=String(s);const T=[];let i=0;s.replace(/_([A-Za-z]+)/g,(m,t,k)=>{T.push([s.slice(i,k),0],[t,1]);i=k+m.length});T.push([s.slice(i),0]);const g=o.s||15,F=k=>(o.b?'bold ':'')+(k?g*0.72:g)+'px Arial,Helvetica,sans-serif';
  let W=0;T.forEach(q=>{x.font=F(q[1]);q[2]=x.measureText(q[0]).width;W+=q[2]});let u=px-(o.a==='center'?W/2:o.a==='right'?W:0);x.textAlign='left';x.textBaseline=o.bl||'alphabetic';
  T.forEach(q=>{if(!q[0])return;x.font=F(q[1]);const y=py+(q[1]?g*0.24:0);if(o.hof){x.save();x.strokeStyle='#fff';x.lineWidth=4;x.lineJoin='round';x.setLineDash([]);x.strokeText(q[0],u,y);x.restore()}x.fillStyle=o.c||'#222';x.fillText(q[0],u,y);u+=q[2]})}
const phSub=(el,s)=>{String(s).split(/_([A-Za-z]+)/).forEach((t,i)=>{if(i%2){const b=document.createElement('sub');b.textContent=t;el.appendChild(b)}else el.appendChild(document.createTextNode(t))})};
function phTab(box,kopf){const t=document.createElement('table');t.className='ph-tab';const h=document.createElement('tr');kopf.forEach(k=>{const c=document.createElement('th');phSub(c,k);h.appendChild(c)});t.appendChild(h);box.appendChild(t);
  return{el:t,add(z){const r=document.createElement('tr');z.forEach(v=>{const c=document.createElement('td');c.textContent=v;r.appendChild(c)});t.appendChild(r);return r},clear(){while(t.rows.length>1)t.deleteRow(1)},n(){return t.rows.length-1}}}
function phWahl(d,L,akt){const bs=L.map(([t,fn],i)=>{const b=animBtn(d,t,()=>{bs.forEach((x,j)=>x.setAttribute('aria-pressed',String(j===i)));fn()});b.className='ph-wahl';b.setAttribute('aria-pressed',String(i===(akt||0)));return b});return bs}
/* Achsenkreuz für kleine Diagramme in Canvas: phAchsen(x,{x0,y0,w,h,xmax,ymax,xs,ys,xl,yl}) → {X,Y} */
function phAchsen(x,o){const X=v=>o.x0+v/o.xmax*o.w,Y=v=>o.y0-v/o.ymax*o.h;x.strokeStyle='#e3e3e3';x.lineWidth=1;
  for(let v=0;v<=o.xmax+1e-9;v+=o.xs){x.beginPath();x.moveTo(X(v),o.y0);x.lineTo(X(v),o.y0-o.h);x.stroke();phT(x,phN(v,0),X(v),o.y0+15,{s:12,a:'center',c:'#555'})}
  for(let v=0;v<=o.ymax+1e-9;v+=o.ys){x.beginPath();x.moveTo(o.x0,Y(v));x.lineTo(o.x0+o.w,Y(v));x.stroke();phT(x,phN(v,0),o.x0-5,Y(v)+4,{s:12,a:'right',c:'#555'})}
  x.strokeStyle='#222';x.lineWidth=1.4;x.beginPath();x.moveTo(o.x0,o.y0-o.h-6);x.lineTo(o.x0,o.y0);x.lineTo(o.x0+o.w+6,o.y0);x.stroke();
  phT(x,o.xl,o.x0+o.w+4,o.y0-6,{s:12,a:'right',c:'#555',hof:1});phT(x,o.yl,o.x0-4,o.y0-o.h-10,{s:12,c:'#555'});return{X,Y}}

/* Hinweistext, der vor dem rechten Rand umbricht */
function phUm(x,s,px,py,o){x.font=(o.b?'bold ':'')+o.s+'px Arial,Helvetica,sans-serif';let z='';s.split(' ').forEach(q=>{const n=z?z+' '+q:q;if(z&&x.measureText(n).width>(o.w||552-px)){phT(x,z,px,py,o);py+=o.s*1.35;z=q}else z=n});phT(x,z,px,py,o)}
/* ---------- Bewegungen 1: Auto an Lichtschranken (gleichförmig / anfahren) ---------- */
ANIM.fahrt={unter:'Messstation: Das Auto fährt an Lichtschranken vorbei, die Stoppuhr läuft mit. Lies die Zeiten ab und trag sie ins Heft ein.',init(box){
  const {c,x}=animCanvas(box,560,310);c.setAttribute('aria-label','Simulation: Auto auf einer 100-Meter-Strecke mit fünf Lichtschranken, Stoppuhr und Weg-Zeit-Diagramm');
  const d=animCtl(box);let mode=0,run=false,t=0,s=0,tacho=false,dia=false,hist=[];const V0=8,A=2;
  const info=animInfo(box);const tab=phTab(box,['Lichtschranke bei','Zeit t']);
  const neu=()=>{run=false;t=0;s=0;hist=[];tab.clear();info.textContent='';sb.textContent='▶ Start'};
  const sb=animBtn(d,'▶ Start',()=>{if(s>=100)neu();run=!run;sb.textContent=run?'❚❚ Pause':'▶ Weiter'});animBtn(d,'↺ Neu',neu);
  const d2=animCtl(box);phWahl(d2,[['gleichförmig (8 m/s)',()=>{mode=0;neu()}],['anfahren (a = 2 m/s²)',()=>{mode=1;neu()}]],0);
  const d3=animCtl(box);animChk(d3,'Tacho zeigen',false,v=>{tacho=v});animChk(d3,'Weg-Zeit-Diagramm zeigen',false,v=>{dia=v});
  const X=q=>40+q*4.8;
  animLoop(box,dt=>{if(run){t+=dt;s=mode?A*t*t/2:V0*t;while(tab.n()<5&&s>=20*(tab.n()+1)){const m=20*(tab.n()+1);const tm=mode?Math.sqrt(2*m/A):m/V0;tab.add([m+' m',phN(tm,2)+' s'])}hist.push([t,Math.min(s,100)]);if(s>=100){s=100;t=mode?Math.sqrt(200/A):100/V0;run=false;sb.textContent='↺ Nochmal';info.textContent='Im Ziel nach '+phN(t,2)+' s.'}}
    x.clearRect(0,0,560,310);
    x.fillStyle='#e0e0e0';x.fillRect(30,62,500,40);x.strokeStyle='#fff';x.lineWidth=2;x.setLineDash([12,10]);x.beginPath();x.moveTo(30,82);x.lineTo(530,82);x.stroke();x.setLineDash([]);
    for(let m=0;m<=100;m+=20){const px=X(m);x.strokeStyle=m?'#c62828':'#555';x.lineWidth=2;x.beginPath();x.moveTo(px,54);x.lineTo(px,110);x.stroke();phT(x,m+' m',px,126,{s:13,a:'center',c:'#555'});if(m){x.fillStyle=tab.n()>=m/20?'#2e7d32':'#c62828';x.beginPath();x.arc(px,49,5,0,7);x.fill()}}
    const cx=X(Math.min(s,100));x.fillStyle='#1f4e9e';rr(x,cx-22,68,44,22,5);x.fill();x.fillStyle='#90caf9';rr(x,cx-12,71,20,9,3);x.fill();x.fillStyle='#222';[-14,14].forEach(o=>{x.beginPath();x.arc(cx+o,91,5,0,7);x.fill()});
    phT(x,'Stoppuhr: '+phN(t,2)+' s',40,32,{s:17,b:1});
    if(tacho){const v=mode?A*Math.min(t,Math.sqrt(200/A)):V0;phT(x,'Tacho: '+phN(v,1)+' m/s',540,32,{s:17,b:1,a:'right',c:'#1f4e9e'})}
    if(dia){const g=phAchsen(x,{x0:70,y0:290,w:460,h:120,xmax:12,ymax:100,xs:2,ys:25,xl:'t in s',yl:'s in m'});x.strokeStyle='#c0392b';x.lineWidth=2.6;x.beginPath();hist.forEach((h,i)=>{if(h[0]>12)return;i?x.lineTo(g.X(h[0]),g.Y(h[1])):x.moveTo(g.X(h[0]),g.Y(h[1]))});x.stroke();if(hist.length){const h=hist[hist.length-1];if(h[0]<=12){x.fillStyle='#c0392b';x.beginPath();x.arc(g.X(h[0]),g.Y(h[1]),5,0,7);x.fill()}}}
    else phT(x,'Tipp: Zeichne das Weg-Zeit-Diagramm zuerst selbst, dann blende es ein.',40,200,{s:13,c:'#777'})})}};

/* ---------- Bewegungen 2: Freier Fall mit Blitzlampe (Stroboskop) ---------- */
ANIM.fall={unter:'Messstation: Lass die Kugel fallen. Die Blitzlampe markiert alle 0,5 s die Lage. Lies die Fallwege am Maßstab ab.',init(box){
  const {c,x}=animCanvas(box,560,330);c.setAttribute('aria-label','Simulation: Kugel fällt 20 Meter an einem Maßstab entlang, Blitzlampe alle 0,5 Sekunden, Stoppuhr');
  const d=animCtl(box);let run=false,t=0,luft=false,blitz=true,dia=false,marks=[],hist=[];const G=10,VT=8;
  const sW=u=>luft?(VT*VT/G)*Math.log(Math.cosh(G*u/VT)):G*u*u/2,vW=u=>luft?VT*Math.tanh(G*u/VT):G*u;
  const info=animInfo(box);const tab=phTab(box,['Zeit t','Fallweg s','Geschwindigkeit v']);
  const neu=()=>{run=false;t=0;marks=[];hist=[];tab.clear();info.textContent='';sb.textContent='▶ Fallen lassen'};
  const sb=animBtn(d,'▶ Fallen lassen',()=>{if(sW(t)>=20)neu();run=!run;sb.textContent=run?'❚❚ Pause':'▶ Weiter'});animBtn(d,'↺ Neu',neu);
  const d2=animCtl(box);phWahl(d2,[['Stahlkugel (ohne Luftwiderstand)',()=>{luft=false;neu()}],['Federball (mit Luftwiderstand)',()=>{luft=true;neu()}]],0);
  const d3=animCtl(box);animChk(d3,'Blitzlampe alle 0,5 s',true,v=>{blitz=v});animChk(d3,'v-t-Diagramm zeigen',false,v=>{dia=v});
  const Y=h=>26+h*14;
  animLoop(box,dt=>{if(run){const t0=t;t+=dt*0.4;const k0=Math.floor(t0/0.5+1e-9),k1=Math.floor(t/0.5+1e-9);if(k1>k0&&sW(k1*0.5)<=20.001){const tm=k1*0.5;marks.push([tm,sW(tm)]);tab.add([phN(tm,1)+' s',phN(sW(tm),2)+' m',phN(vW(tm),1)+' m/s'])}hist.push([t,vW(t)]);if(sW(t)>=20){run=false;sb.textContent='↺ Nochmal';let u=t;info.textContent='Am Boden nach '+phN(u,2)+' s mit '+phN(vW(u),1)+' m/s.'}}
    const s=Math.min(20,sW(t));x.clearRect(0,0,560,330);
    x.fillStyle='#f3e5c8';x.fillRect(60,20,30,290);x.strokeStyle='#8d6e3c';x.lineWidth=1;x.strokeRect(60,20,30,290);
    for(let h=0;h<=20;h++){const py=Y(h);x.strokeStyle='#5d4037';x.lineWidth=h%5?1:2;x.beginPath();x.moveTo(90,py);x.lineTo(h%5?100:108,py);x.stroke();if(h%5===0)phT(x,h+' m',114,py+5,{s:13,c:'#5d4037'})}
    x.fillStyle='#9e9e9e';x.fillRect(40,Y(20)+6,200,8);
    if(blitz)marks.forEach(m=>{x.fillStyle='rgba(31,78,158,.28)';x.beginPath();x.arc(170,Y(m[1]),9,0,7);x.fill();x.strokeStyle='#1f4e9e';x.setLineDash([3,3]);x.beginPath();x.moveTo(100,Y(m[1]));x.lineTo(200,Y(m[1]));x.stroke();x.setLineDash([]);phT(x,phN(m[0],1)+' s',206,Y(m[1])+4,{s:12,c:'#1f4e9e'})});
    x.fillStyle=luft?'#fff':'#37474f';x.strokeStyle='#37474f';x.lineWidth=2;x.beginPath();x.arc(170,Y(s),9,0,7);x.fill();x.stroke();
    phT(x,'Stoppuhr: '+phN(t,2)+' s',300,40,{s:17,b:1});
    if(dia){const g=phAchsen(x,{x0:330,y0:300,w:200,h:160,xmax:4,ymax:40,xs:1,ys:10,xl:'t in s',yl:'v in m/s'});if(luft){x.strokeStyle='#bbb';x.setLineDash([5,4]);x.lineWidth=1.5;x.beginPath();x.moveTo(g.X(0),g.Y(0));x.lineTo(g.X(4),g.Y(40));x.stroke();x.setLineDash([])}x.strokeStyle='#c0392b';x.lineWidth=2.6;x.beginPath();hist.forEach((h,i)=>{if(h[0]>4)return;i?x.lineTo(g.X(h[0]),g.Y(h[1])):x.moveTo(g.X(h[0]),g.Y(h[1]))});x.stroke()}
    else phUm(x,luft?'Beobachte: Wird der Federball immer schneller?':'Beobachte: Werden die Abstände zwischen den Blitzbildern größer?',300,80,{s:13,c:'#777'})})}};

/* ---------- Bewegungen 2: Waagrechter und schiefer Wurf ---------- */
ANIM.wurf={unter:'Messstation: Stell Abwurfgeschwindigkeit (und Winkel) ein, wirf und miss Wurfweite und Flugzeit.',init(box){
  const {c,x}=animCanvas(box,560,300);c.setAttribute('aria-label','Simulation: waagrechter Wurf aus 4 Metern Höhe neben einer fallenden Kugel, oder schiefer Wurf vom Boden mit einstellbarem Winkel');
  const d=animCtl(box);let schief=false,run=false,t=0,v0=5,al=45,blitz=true,fertig=false;const G=10,H0=4,SK=48,GY=270,OX=56;
  const info=animInfo(box);const tab=phTab(box,['Wurf','v₀','Winkel','Weite','Flugzeit']);
  const neu=()=>{run=false;t=0;fertig=false;info.textContent='';sb.textContent='▶ Werfen'};
  const sb=animBtn(d,'▶ Werfen',()=>{if(fertig)neu();run=true;sb.textContent='❚❚ läuft'});animBtn(d,'↺ Neu',neu);
  const d2=animCtl(box);phWahl(d2,[['waagrechter Wurf (aus 4 m)',()=>{schief=false;S.a.i.disabled=true;neu()}],['schiefer Wurf (vom Boden)',()=>{schief=true;S.a.i.disabled=false;neu()}]],0);
  const d3=animCtl(box);const S={v:animSlider(d3,'Abwurfgeschwindigkeit',2,10,0.5,v0,v=>'v₀ = '+phN(v,1)+' m/s',v=>{v0=v;neu()}),a:animSlider(d3,'Abwurfwinkel',15,75,5,al,v=>'Winkel = '+phN(v,0)+'°',v=>{al=v;neu()})};S.a.i.disabled=true;
  const d4=animCtl(box);animChk(d4,'Blitzbilder alle 0,2 s',true,v=>{blitz=v});
  const pos=u=>{if(schief){const r=al*Math.PI/180;return[v0*Math.cos(r)*u,v0*Math.sin(r)*u-G*u*u/2]}return[v0*u,H0-G*u*u/2]};
  const tEnd=()=>schief?2*v0*Math.sin(al*Math.PI/180)/G:Math.sqrt(2*H0/G);
  const PX=q=>OX+q*SK,PY=q=>GY-q*SK;
  animLoop(box,dt=>{if(run){t+=dt*0.35;if(t>=tEnd()){t=tEnd();run=false;fertig=true;sb.textContent='↺ Nochmal';const w=pos(t)[0];const hmax=schief?(v0*Math.sin(al*Math.PI/180))**2/(2*G):H0;info.textContent='Wurfweite '+phN(w,2)+' m, Flugzeit '+phN(t,2)+' s'+(schief?', höchster Punkt '+phN(hmax,2)+' m.':'.');tab.add([String(tab.n()+1),phN(v0,1)+' m/s',schief?phN(al,0)+'°':'0° (waagrecht)',phN(w,2)+' m',phN(t,2)+' s'])}}
    x.clearRect(0,0,560,300);x.fillStyle='#c8e6c9';x.fillRect(0,GY,560,30);x.strokeStyle='#2e7d32';x.lineWidth=2;x.beginPath();x.moveTo(0,GY);x.lineTo(560,GY);x.stroke();
    for(let m=0;m<=10;m++){const px=PX(m);x.strokeStyle='#2e7d32';x.lineWidth=m%5?1:2;x.beginPath();x.moveTo(px,GY);x.lineTo(px,GY+(m%5?6:11));x.stroke();if(m%2===0)phT(x,m+' m',px,GY+26,{s:12,a:'center',c:'#2e7d32'})}
    if(!schief){x.fillStyle='#bcaaa4';x.fillRect(OX-30,PY(H0),24,H0*SK);for(let h=1;h<=4;h++){phT(x,h+' m',OX-34,PY(h)+4,{s:11,a:'right',c:'#5d4037'})}}
    const tf=Math.min(t,tEnd());
    if(blitz){for(let u=0.2;u<=tf+1e-9;u+=0.2){const p=pos(u);x.fillStyle='rgba(192,57,43,.3)';x.beginPath();x.arc(PX(p[0]),PY(p[1]),6,0,7);x.fill();if(!schief){x.fillStyle='rgba(31,78,158,.3)';x.beginPath();x.arc(PX(0)-6,PY(H0-G*u*u/2),6,0,7);x.fill();x.strokeStyle='#999';x.setLineDash([3,3]);x.lineWidth=1;x.beginPath();x.moveTo(PX(0)-6,PY(p[1]));x.lineTo(PX(p[0]),PY(p[1]));x.stroke();x.setLineDash([])}}}
    x.strokeStyle='rgba(192,57,43,.5)';x.lineWidth=1.5;x.beginPath();for(let u=0;u<=tf;u+=0.02){const p=pos(u);u?x.lineTo(PX(p[0]),PY(p[1])):x.moveTo(PX(p[0]),PY(p[1]))}x.stroke();
    const p=pos(tf);x.fillStyle='#c0392b';x.beginPath();x.arc(PX(p[0]),PY(p[1]),7,0,7);x.fill();
    if(!schief){x.fillStyle='#1f4e9e';x.beginPath();x.arc(PX(0)-6,PY(Math.max(0,H0-G*tf*tf/2)),7,0,7);x.fill()}
    if(t===0){const r=al*Math.PI/180;const vx=schief?v0*Math.cos(r):v0,vy=schief?v0*Math.sin(r):0;pfeil(x,PX(p[0]),PY(p[1]),PX(p[0])+vx*7,PY(p[1])-vy*7,'#1f4e9e',3)}
    phT(x,'Stoppuhr: '+phN(tf,2)+' s',380,30,{s:16,b:1})})}};

/* ---------- Figuren für die Physik-Animationen: phFigur(x,px,py,h,{c,name,arm:'unten'|'hoch'|'vor',dir,beine:0|1,mund:'lach'|'o'|'traurig'}) ---------- */
function phFigur(x,px,py,h,o){o=o||{};const r=h*0.11,c=o.c||'#1f4e9e',hy=py-h+r;x.lineCap='round';
  x.strokeStyle='#333';x.lineWidth=Math.max(2,h*0.045);x.beginPath();
  if(o.beine){x.moveTo(px,py-h*0.4);x.lineTo(px+h*0.22,py-h*0.4);x.lineTo(px+h*0.22,py)}else{x.moveTo(px-h*0.14,py);x.lineTo(px,py-h*0.4);x.lineTo(px+h*0.14,py)}x.stroke();
  x.strokeStyle=c;x.lineWidth=Math.max(4,h*0.12);x.beginPath();x.moveTo(px,hy+r+1);x.lineTo(px,py-h*0.4);x.stroke();
  const ay=hy+r+h*0.1,arm=o.arm||'unten',dir=o.dir||1;x.strokeStyle='#333';x.lineWidth=Math.max(2,h*0.045);x.beginPath();
  if(arm==='hoch'){x.moveTo(px-h*0.2,ay-h*0.28);x.lineTo(px,ay);x.lineTo(px+h*0.2,ay-h*0.28)}
  else if(arm==='vor'){x.moveTo(px,ay);x.lineTo(px+dir*h*0.3,ay+h*0.02);x.moveTo(px,ay+h*0.04);x.lineTo(px+dir*h*0.3,ay+h*0.08)}
  else{x.moveTo(px-h*0.16,ay+h*0.24);x.lineTo(px,ay);x.lineTo(px+h*0.16,ay+h*0.24)}x.stroke();
  x.fillStyle='#ffe0b2';x.strokeStyle='#333';x.lineWidth=1.5;x.beginPath();x.arc(px,hy,r,0,7);x.fill();x.stroke();
  x.fillStyle='#333';[-1,1].forEach(k=>{x.beginPath();x.arc(px+k*r*0.35,hy-r*0.15,Math.max(1,r*0.1),0,7);x.fill()});
  x.strokeStyle='#333';x.lineWidth=1.3;x.beginPath();if(o.mund==='o')x.arc(px,hy+r*0.42,r*0.2,0,7);else if(o.mund==='traurig')x.arc(px,hy+r*0.75,r*0.35,Math.PI*1.15,Math.PI*1.85);else x.arc(px,hy+r*0.2,r*0.4,Math.PI*0.15,Math.PI*0.85);x.stroke();
  if(o.name)phT(x,o.name,px,py+16,{s:12,a:'center',c:'#555'})}

/* ---------- Bewegungen 2: Der Affenschuss (Johannes 30.12., 01:57) ---------- */
ANIM.affenschuss={unter:'Der Affenschuss: Tom zielt mit der Bananenkanone genau auf den Affen. Im Moment des Schusses lässt der Affe los. Trifft die Banane?',init(box){
  const {c,x}=animCanvas(box,560,300);c.setAttribute('aria-label','Simulation Affenschuss: Bananenkanone links unten zielt auf einen Affen, der oben rechts an einem Ast hängt und beim Schuss loslässt');
  const d=animCtl(box);let run=false,t=0,v0=12,loslassen=true,grav=true,fertig=false,erg='';const G=10,SK=46,GY=262,OX=40,KX=1,KY=1,AX=9.5,AY=4.6;
  const ang=Math.atan2(AY-KY,AX-KX);const info=animInfo(box);
  const neu=()=>{run=false;t=0;fertig=false;erg='';info.textContent='';sb.textContent='▶ Schuss'};
  const sb=animBtn(d,'▶ Schuss',()=>{if(fertig)neu();run=true;sb.textContent='❚❚ läuft'});animBtn(d,'↺ Neu',neu);
  const d2=animCtl(box);animSlider(d2,'Abschussgeschwindigkeit',8,16,1,v0,v=>'v₀ = '+phN(v,0)+' m/s',v=>{v0=v;neu()});
  const d3=animCtl(box);animChk(d3,'Affe lässt beim Schuss los',true,v=>{loslassen=v;neu()});animChk(d3,'Schwerkraft ausschalten (Gedankenexperiment)',false,v=>{grav=!v;neu()});
  const g=()=>grav?G:0,ban=u=>[KX+v0*Math.cos(ang)*u,KY+v0*Math.sin(ang)*u-g()*u*u/2],affe=u=>[AX,Math.max(0.35,AY-(loslassen?g()*u*u/2:0))];
  const PX=q=>OX+q*SK,PY=q=>GY-q*SK;
  const affeZ=(px,py,o)=>{x.fillStyle='#8d6e63';x.beginPath();x.ellipse(px,py+14,11,14,0,0,7);x.fill();
    x.strokeStyle='#8d6e63';x.lineWidth=4;x.beginPath();if(o.haelt){x.moveTo(px,py+4);x.lineTo(px+6,py-24)}else{x.moveTo(px,py+6);x.lineTo(px-12,py+18);x.moveTo(px,py+6);x.lineTo(px+12,py+18)}x.moveTo(px-8,py+24);x.lineTo(px-14,py+34);x.moveTo(px+8,py+24);x.lineTo(px+14,py+34);x.stroke();
    x.fillStyle='#8d6e63';[-10,10].forEach(k=>{x.beginPath();x.arc(px+k,py-2,5,0,7);x.fill()});x.beginPath();x.arc(px,py,10,0,7);x.fill();
    x.fillStyle='#ffe0b2';x.beginPath();x.ellipse(px,py+2,7,6,0,0,7);x.fill();x.fillStyle='#333';[-3,3].forEach(k=>{x.beginPath();x.arc(px+k,py-1,1.2,0,7);x.fill()});
    x.strokeStyle='#333';x.lineWidth=1;x.beginPath();if(o.mund==='o')x.arc(px,py+4,1.8,0,7);else x.arc(px,py+3,3,0.2,2.9);x.stroke()};
  animLoop(box,dt=>{if(run){t+=dt*0.35;const b=ban(t),a=affe(t);
      if(b[0]>=a[0]-0.15){const dy=Math.abs(b[1]-a[1]);run=false;fertig=true;sb.textContent='↺ Nochmal';const fall=g()*t*t/2;
        erg=dy<0.4?'Treffer! Banane und Affe sind in derselben Zeit gleich weit gefallen: '+phN(fall,2)+' m.':(b[1]<a[1]?'Daneben, unter dem Affen vorbei: Die Banane ist '+phN(fall,2)+' m unter die Ziellinie gefallen, der Affe hängt noch oben.':'Daneben.');info.textContent=erg+' Flugzeit '+phN(t,2)+' s.'}
      else if(b[1]<=0.1){run=false;fertig=true;sb.textContent='↺ Nochmal';erg='Die Banane kommt nicht bis zum Affen, sie ist zu langsam. Stell v₀ höher.';info.textContent=erg}}
    x.clearRect(0,0,560,300);x.fillStyle='#c8e6c9';x.fillRect(0,GY,560,38);x.strokeStyle='#2e7d32';x.lineWidth=2;x.beginPath();x.moveTo(0,GY);x.lineTo(560,GY);x.stroke();
    x.fillStyle='#795548';x.fillRect(PX(AX)+30,PY(AY)-30,18,GY-PY(AY)+30);x.fillRect(PX(AX)-30,PY(AY)-24,80,8);x.fillStyle='#43a047';x.beginPath();x.arc(PX(AX)+40,PY(AY)-56,38,0,7);x.fill();
    x.strokeStyle='#999';x.setLineDash([5,5]);x.lineWidth=1;x.beginPath();x.moveTo(PX(KX),PY(KY));x.lineTo(PX(AX),PY(AY));x.stroke();x.setLineDash([]);phT(x,'Ziellinie',PX(5),PY(2.9),{s:11,c:'#999'});
    const treffer=fertig&&erg.startsWith('Treffer');phFigur(x,PX(KX)-26,GY,60,{c:'#1f4e9e',name:'Tom',mund:fertig?(treffer?'lach':'traurig'):'lach'});
    x.save();x.translate(PX(KX),PY(KY));x.rotate(-ang);x.fillStyle='#455a64';rr(x,-8,-7,40,14,4);x.fill();x.restore();x.fillStyle='#37474f';x.beginPath();x.arc(PX(KX),PY(KY),9,0,7);x.fill();
    x.strokeStyle='rgba(192,57,43,.5)';x.lineWidth=1.5;x.beginPath();for(let u=0;u<=t;u+=0.02){const p=ban(u);u?x.lineTo(PX(p[0]),PY(p[1])):x.moveTo(PX(p[0]),PY(p[1]))}x.stroke();
    const b=ban(t);if(t>0){x.strokeStyle='#f9a825';x.lineWidth=5;x.beginPath();x.arc(PX(b[0]),PY(b[1])-6,9,0.3,2.8);x.stroke()}
    const a=affe(t);affeZ(PX(a[0]),PY(a[1])-14,{haelt:t===0||!loslassen,mund:treffer?'o':'lach'});
    phT(x,'Stoppuhr: '+phN(t,2)+' s',380,30,{s:16,b:1});if(t===0)phT(x,'Was glaubst du: auf den Affen zielen, darüber oder darunter?',40,30,{s:13,c:'#777'})})}};

/* ---------- Kräfte 1: Wagen mit konstanter Zugkraft (F = m · a) ---------- */
ANIM.kraftwagen={unter:'Messstation: Ein Wagen wird mit konstanter Kraft gezogen. Miss die Zeit bis zur Lichtschranke bei 1 m und berechne a = 2 · s / t². Ändere dann Kraft und Masse.',init(box){
  const {c,x}=animCanvas(box,560,250);c.setAttribute('aria-label','Simulation: Wagen auf einer 2-Meter-Schiene wird mit einstellbarer Kraft gezogen; Stoppuhr, Lichtschranke bei 1 m, einstellbare Masse');
  const d=animCtl(box);let run=false,t=0,F=1,m=1,t1=null,fertig=false,vt=false,hist=[];const SK=215,OX=50,RY=150;
  const info=animInfo(box);const tab=phTab(box,['Kraft F','Masse m','Zeit für 1 m','a = 2 · s / t²']);
  const neu=()=>{run=false;t=0;t1=null;fertig=false;hist=[];info.textContent='';sb.textContent='▶ Start'};
  const sb=animBtn(d,'▶ Start',()=>{if(fertig)neu();run=true;sb.textContent='❚❚ läuft'});animBtn(d,'↺ Neu',neu);animBtn(d,'Tabelle leeren',()=>tab.clear());
  const d2=animCtl(box);animSlider(d2,'Zugkraft',0.5,3,0.5,F,v=>'F = '+phN(v,1)+' N',v=>{F=v;neu()});animSlider(d2,'Masse des Wagens',0.5,3,0.5,m,v=>'m = '+phN(v,1)+' kg',v=>{m=v;neu()});
  const d3=animCtl(box);animChk(d3,'v-t-Diagramm zeigen',false,v=>{vt=v});const PX=q=>OX+q*SK;
  animLoop(box,dt=>{const a=F/m;if(run){t+=dt*0.6;const s=a*t*t/2;hist.push([t,a*t]);if(t1==null&&s>=1){t1=Math.sqrt(2/a);tab.add([phN(F,1)+' N',phN(m,1)+' kg',phN(t1,2)+' s',phN(2/(t1*t1),2)+' m/s²'])}
      if(s>=2){run=false;fertig=true;sb.textContent='↺ Nochmal';info.textContent='Zeit für 1 m: '+phN(t1,2)+' s, also a = 2 · 1 m : ('+phN(t1,2)+' s)² = '+phN(a,2)+' m/s².'}}
    const s=Math.min(2,a*t*t/2);x.clearRect(0,0,560,250);
    x.fillStyle='#e0e0e0';x.fillRect(OX-10,RY,SK*2+40,10);for(let q=0;q<=2;q+=0.5){x.strokeStyle='#555';x.lineWidth=q%1?1:2;x.beginPath();x.moveTo(PX(q),RY+10);x.lineTo(PX(q),RY+(q%1?16:22));x.stroke();if(q%1===0)phT(x,q+' m',PX(q),RY+38,{s:12,a:'center',c:'#555'})}
    x.strokeStyle='#c62828';x.lineWidth=2;x.beginPath();x.moveTo(PX(1),RY-46);x.lineTo(PX(1),RY+8);x.stroke();phT(x,'Lichtschranke',PX(1),RY-52,{s:11,a:'center',c:'#c62828'});
    const cx=PX(s);x.fillStyle='#1f4e9e';rr(x,cx-26,RY-30,52,26,4);x.fill();x.fillStyle='#222';[-16,16].forEach(o=>{x.beginPath();x.arc(cx+o,RY-2,6,0,7);x.fill()});phT(x,phN(m,1)+' kg',cx,RY-12,{s:12,a:'center',c:'#fff',b:1});
    pfeil(x,cx+26,RY-17,cx+26+F*28,RY-17,'#c0392b',3);phT(x,'F = '+phN(F,1)+' N',cx+30+F*28,RY-22,{s:13,c:'#c0392b',b:1});
    phT(x,'Stoppuhr: '+phN(t,2)+' s',40,30,{s:17,b:1});
    if(vt){const g=phAchsen(x,{x0:340,y0:96,w:180,h:62,xmax:4,ymax:4,xs:1,ys:1,xl:'t in s',yl:'v in m/s'});x.strokeStyle='#c0392b';x.lineWidth=2.5;x.beginPath();let k=0;hist.forEach(h=>{if(h[0]>4||h[1]>4)return;k++?x.lineTo(g.X(h[0]),g.Y(h[1])):x.moveTo(g.X(h[0]),g.Y(h[1]))});x.stroke()}
    else if(t===0)phT(x,'Was glaubst du: doppelte Kraft, wie viel schneller ist der Wagen bei 1 m?',40,60,{s:13,c:'#777'})})}};

/* ---------- Kräfte 1: Abstoßen auf dem Eis (Wechselwirkung) ---------- */
ANIM.abstoss={unter:'Tom (60 kg) und Mia stoßen sich auf dem Eis voneinander ab. Beobachte, wer schneller wegfliegt. Stell Mias Masse ein.',init(box){
  const {c,x}=animCanvas(box,560,230);c.setAttribute('aria-label','Simulation: Zwei Personen stoßen sich auf dem Eis ab und gleiten auseinander; Masse der rechten Person einstellbar');
  const d=animCtl(box);let run=false,t=0,mM=60,kraft=true,fertig=false;const mT=60,J=60,SK=40,GY=190,X0=280;
  const info=animInfo(box);const tab=phTab(box,['Mias Masse','Toms Tempo','Mias Tempo']);
  const neu=()=>{run=false;t=0;fertig=false;info.textContent='';sb.textContent='▶ Abstoßen'};
  const sb=animBtn(d,'▶ Abstoßen',()=>{if(fertig)neu();run=true;sb.textContent='❚❚ läuft'});animBtn(d,'↺ Neu',neu);
  const d2=animCtl(box);animSlider(d2,'Masse von Mia',30,120,10,mM,v=>'Mia: '+phN(v,0)+' kg',v=>{mM=v;neu()});animChk(d2,'Kraftpfeile zeigen',true,v=>{kraft=v});
  animLoop(box,dt=>{const vT=J/mT,vM=J/mM;if(run){t+=dt;if(t>=3){t=3;run=false;fertig=true;sb.textContent='↺ Nochmal';tab.add([phN(mM,0)+' kg',phN(vT,2)+' m/s',phN(vM,2)+' m/s']);
      info.textContent='Nach 3 s: Tom ist '+phN(vT*2.7,1)+' m, Mia '+phN(vM*2.7,1)+' m weit. Gleich große Kraft auf beide, aber '+(mM>mT?'Mia ist schwerer und wird weniger beschleunigt.':mM<mT?'Mia ist leichter und wird stärker beschleunigt.':'gleiche Masse, gleiche Geschwindigkeit.')}}
    const tp=Math.max(0,t-0.3),xT=X0-20-vT*tp*SK,xM=X0+20+vM*tp*SK,stoss=t>0&&t<0.3;
    x.clearRect(0,0,560,230);x.fillStyle='#e3f2fd';x.fillRect(0,GY,560,40);x.strokeStyle='#90caf9';x.lineWidth=2;x.beginPath();x.moveTo(0,GY);x.lineTo(560,GY);x.stroke();
    for(let q=-6;q<=6;q++){const px=X0+q*SK;x.strokeStyle='#90caf9';x.beginPath();x.moveTo(px,GY);x.lineTo(px,GY+8);x.stroke();if(q%2===0)phT(x,Math.abs(q)+' m',px,GY+35,{s:11,a:'center',c:'#5d8ab8'})}
    const hM=48+(mM-30)/90*36;phFigur(x,xT,GY,62,{c:'#1f4e9e',name:'Tom',arm:stoss?'vor':'unten',dir:1});phFigur(x,xM,GY,hM,{c:'#c0392b',name:'Mia',arm:stoss?'vor':'unten',dir:-1});
    if(kraft&&stoss){pfeil(x,xT+6,GY-44,xT-50,GY-44,'#c0392b',3);pfeil(x,xM-6,GY-44,xM+50,GY-44,'#c0392b',3);phT(x,'F',xT-30,GY-50,{s:14,c:'#c0392b',b:1});phT(x,'F',xM+22,GY-50,{s:14,c:'#c0392b',b:1})}
    if(t>=0.3){phT(x,phN(vT,2)+' m/s',xT,GY-80,{s:13,a:'center',c:'#1f4e9e',b:1});phT(x,phN(vM,2)+' m/s',xM,GY-hM-18,{s:13,a:'center',c:'#c0392b',b:1})}
    phT(x,'Stoppuhr: '+phN(t,2)+' s',40,30,{s:16,b:1})})}};

/* ---------- Kräfte 2: Feder mit Massestücken (Hooke) ---------- */
ANIM.feder={unter:'Messstation: Häng Massestücke an die Feder und lies die Verlängerung am Maßstab ab. Trag die Werte in die Tabelle ein.',init(box){
  const {c,x}=animCanvas(box,560,330);c.setAttribute('aria-label','Simulation: Schraubenfeder an einem Haken mit Maßstab, anhängbare Massestücke, Tabelle Masse, Kraft, Verlängerung');
  const d=animCtl(box);let m=0,k=20,dia=false,xz=0;const G=10,SK=7,TOP=40,HX=120,L0=6,pts=[];
  const info=animInfo(box);const tab=phTab(box,['Masse m','Gewichtskraft F','Verlängerung x']);
  animSlider(d,'angehängte Masse',0,500,50,m,v=>'m = '+phN(v,0)+' g',v=>{m=v});
  animBtn(d,'Messwert eintragen',()=>{const F=m/1000*G,xx=F/k*100;tab.add([phN(m,0)+' g',phN(F,2)+' N',phN(xx,1)+' cm']);pts.push([xx,F])});animBtn(d,'Tabelle leeren',()=>{tab.clear();pts.length=0});
  const d2=animCtl(box);phWahl(d2,[['weiche Feder (k = 20 N/m)',()=>{k=20;tab.clear();pts.length=0}],['harte Feder (k = 50 N/m)',()=>{k=50;tab.clear();pts.length=0}]],0);animChk(d2,'F-x-Diagramm zeigen',false,v=>{dia=v});
  animLoop(box,dt=>{const ziel=m/1000*G/k*100;xz+=(ziel-xz)*Math.min(1,dt*6);x.clearRect(0,0,560,330);
    x.fillStyle='#9e9e9e';x.fillRect(60,TOP-14,130,8);const y0=TOP+L0*SK;
    x.fillStyle='#f3e5c8';x.fillRect(HX+40,y0-6,26,30*SK+12);x.strokeStyle='#8d6e3c';x.lineWidth=1;x.strokeRect(HX+40,y0-6,26,30*SK+12);
    for(let i=0;i<=30;i++){const py=y0+i*SK;x.strokeStyle='#5d4037';x.lineWidth=i%5?1:2;x.beginPath();x.moveTo(HX+40,py);x.lineTo(HX+40+(i%5?6:12),py);x.stroke();if(i%5===0)phT(x,i+' cm',HX+72,py+4,{s:12,c:'#5d4037'})}
    const yE=y0+xz*SK,n=14;x.strokeStyle='#607d8b';x.lineWidth=2.5;x.beginPath();x.moveTo(HX,TOP-6);for(let i=0;i<=n;i++){const py=TOP+(yE-TOP)*i/n;x.lineTo(HX+(i&&i<n?(i%2?10:-10):0),py)}x.lineTo(HX,yE+8);x.stroke();
    x.strokeStyle='#c62828';x.lineWidth=2;x.beginPath();x.moveTo(HX-14,yE+8);x.lineTo(HX+40,yE+8);x.stroke();
    if(m>0){const hh=12+m/500*30;x.fillStyle='#37474f';rr(x,HX-14,yE+8,28,hh,3);x.fill();phT(x,phN(m,0)+' g',HX,yE+8+hh+14,{s:12,a:'center'})}
    phT(x,'Ablesung: '+phN(xz,1)+' cm',300,40,{s:16,b:1});phT(x,'Gewichtskraft F = m · g = '+phN(m/1000*G,2)+' N',300,64,{s:13,c:'#555'});
    if(dia){const g=phAchsen(x,{x0:330,y0:300,w:200,h:160,xmax:30,ymax:6,xs:5,ys:1,xl:'x in cm',yl:'F in N'});pts.forEach(p=>{x.fillStyle='#c0392b';x.beginPath();x.arc(g.X(p[0]),g.Y(p[1]),4,0,7);x.fill()});
      if(pts.length>=2){x.strokeStyle='rgba(192,57,43,.5)';x.lineWidth=1.5;x.beginPath();x.moveTo(g.X(0),g.Y(0));x.lineTo(g.X(Math.min(30,600/k)),g.Y(Math.min(6,30*k/100)));x.stroke()}}
    else phUm(x,'Tipp: Trag mehrere Messwerte ein und blende dann das Diagramm ein.',300,100,{s:13,c:'#777'})})}};

/* ---------- Kräfte 2: Die Wippe (Drehmoment) ---------- */
ANIM.wippe={unter:'Tom (40 kg) sitzt links, 1,5 m von der Mitte. Stell Mias Masse und ihren Abstand so ein, dass die Wippe im Gleichgewicht ist.',init(box){
  const {c,x}=animCanvas(box,560,260);c.setAttribute('aria-label','Simulation: Wippe mit zwei Personen, Masse und Abstand der rechten Person einstellbar, Drehmomente werden angezeigt');
  const d=animCtl(box);let mM=60,rM=1.5,ang=0;const mT=40,rT=1.5,G=10,SK=110,CX=280,CY=170;
  animSlider(d,'Masse von Mia',20,80,10,mM,v=>'Mia: '+phN(v,0)+' kg',v=>{mM=v});animSlider(d,'Abstand von Mia zur Mitte',0.5,2,0.25,rM,v=>'r = '+phN(v,2)+' m',v=>{rM=v});
  animLoop(box,dt=>{const ML=mT*G*rT,MR=mM*G*rM;const ziel=Math.max(-14,Math.min(14,(MR-ML)/40));ang+=(ziel-ang)*Math.min(1,dt*4);
    x.clearRect(0,0,560,260);x.fillStyle='#c8e6c9';x.fillRect(0,CY+40,560,40);x.fillStyle='#8d6e63';x.beginPath();x.moveTo(CX-22,CY+40);x.lineTo(CX+22,CY+40);x.lineTo(CX,CY);x.fill();
    x.save();x.translate(CX,CY);x.rotate(ang*Math.PI/180);x.fillStyle='#ffb300';rr(x,-2.2*SK,-6,4.4*SK,12,4);x.fill();
    for(let q=-2;q<=2;q+=0.5){x.strokeStyle='#8d6e63';x.lineWidth=q%1?1:2;x.beginPath();x.moveTo(q*SK,-6);x.lineTo(q*SK,q%1?-10:-14);x.stroke();if(q%1===0&&q)phT(x,Math.abs(q)+' m',q*SK,-18,{s:11,a:'center',c:'#5d4037'})}
    phFigur(x,-rT*SK,-6,56,{c:'#1f4e9e',beine:1,mund:ang>3?'o':'lach'});phFigur(x,rM*SK,-6,44+(mM-20)/60*30,{c:'#c0392b',beine:1,mund:ang<-3?'o':'lach'});x.restore();
    phT(x,'Tom: 40 kg · 10 N/kg · 1,5 m = '+phN(ML,0)+' N·m',20,30,{s:14,c:'#1f4e9e',b:1});phT(x,'Mia: '+phN(mM,0)+' kg · 10 N/kg · '+phN(rM,2)+' m = '+phN(MR,0)+' N·m',20,54,{s:14,c:'#c0392b',b:1});
    phT(x,Math.abs(ML-MR)<1?'Gleichgewicht: Beide Drehmomente sind gleich groß.':(MR>ML?'Mia geht nach unten: Ihr Drehmoment ist größer.':'Tom geht nach unten: Sein Drehmoment ist größer.'),20,78,{s:13,c:'#555'})})}};

/* ---------- Energie 1: Kugelbahn mit Energiebalken ---------- */
ANIM.energiebahn={unter:'Messstation: Die Kugel rollt die Bahn hinunter und wieder hinauf. Lies die Geschwindigkeit am tiefsten Punkt ab und beobachte die Energiebalken.',init(box){
  const {c,x}=animCanvas(box,560,300);c.setAttribute('aria-label','Simulation: Kugel auf einer Bahn in Form eines Tals, Starthöhe einstellbar, Balken für Lage-, Bewegungs- und Gesamtenergie, Geschwindigkeitsanzeige');
  const d=animCtl(box);let run=false,h0=5,reib=false,u=-1,dir=1,loss=0,vmax=0,fertig=false;const G=10,SK=22,GY=230;
  const info=animInfo(box);
  const H=q=>8*q*q,U=hh=>Math.sqrt(hh/8),PX=q=>280+q*10*SK,PY=hh=>GY-hh*SK;
  const neu=()=>{run=false;u=-U(h0);dir=1;loss=0;vmax=0;fertig=false;info.textContent='';sb.textContent='▶ Loslassen'};
  const sb=animBtn(d,'▶ Loslassen',()=>{if(fertig)neu();run=!run;sb.textContent=run?'❚❚ Pause':'▶ Weiter'});animBtn(d,'↺ Neu',neu);
  const d2=animCtl(box);animSlider(d2,'Starthöhe',1,8,1,h0,v=>'Starthöhe '+phN(v,0)+' m',v=>{h0=v;neu()});animChk(d2,'Reibung einschalten',false,v=>{reib=v;neu()});
  neu();
  animLoop(box,dt=>{if(run){const Ek=G*h0-G*H(u)-loss;
      if(Ek<=0.02){dir=-dir;u+=dir*0.004;if(reib&&Math.abs(u)<0.06){run=false;fertig=true;sb.textContent='↺ Nochmal';info.textContent='Die Kugel bleibt unten liegen: Die ganze mechanische Energie ist durch Reibung zu Wärme geworden.'}}
      else{const v=Math.sqrt(2*Ek),slope=16*u,ds=v*dt*0.9;u+=dir*ds/(Math.sqrt(1+slope*slope)*10);if(reib)loss+=0.15*ds;if(Math.abs(u)<0.02&&v>vmax)vmax=v;
        if(!reib&&H(u)>h0){u=dir>0?U(h0):-U(h0);dir=-dir}}}
    u=Math.max(-1,Math.min(1,u));const hh=H(u),Ep=G*hh,Ek=Math.max(0,G*h0-Ep-loss),v=Math.sqrt(2*Ek);
    x.clearRect(0,0,560,300);
    for(let m=0;m<=8;m+=2){x.strokeStyle='#ddd';x.lineWidth=1;x.setLineDash([3,4]);x.beginPath();x.moveTo(60,PY(m));x.lineTo(490,PY(m));x.stroke();x.setLineDash([]);phT(x,m+' m',56,PY(m)+4,{s:11,a:'right',c:'#777'})}
    x.strokeStyle='#c0392b';x.setLineDash([4,4]);x.lineWidth=1;x.beginPath();x.moveTo(60,PY(h0));x.lineTo(490,PY(h0));x.stroke();x.setLineDash([]);phT(x,'Start',486,PY(h0)-4,{s:11,a:'right',c:'#c0392b'});
    x.strokeStyle='#8d6e63';x.lineWidth=4;x.beginPath();for(let q=-1;q<=1.001;q+=0.02){q<=-1?x.moveTo(PX(q),PY(H(q))):x.lineTo(PX(q),PY(H(q)))}x.stroke();
    const px=PX(u),py=PY(hh)-9;x.fillStyle='#1f4e9e';x.beginPath();x.arc(px,py,9,0,7);x.fill();
    const bx=505,bw=14,bs=1.7;const bar=(i,E,col,name)=>{const hgt=E*bs;x.fillStyle=col;x.fillRect(bx+i*18,GY-hgt,bw,hgt);phT(x,name,bx+i*18+bw/2,GY+13,{s:10,a:'center',c:col})};
    bar(0,Ep,'#c0392b','pot');bar(1,Ek,'#1f4e9e','kin');bar(2,Ep+Ek,'#2e7d32','ges');if(reib&&loss>0){x.fillStyle='#f9a825';x.fillRect(bx+2*18,GY-(Ep+Ek+loss)*bs,bw,loss*bs);phT(x,'Wärme',bx+2*18+bw/2,GY-(Ep+Ek+loss)*bs-4,{s:10,a:'center',c:'#b8860b'})}
    phT(x,'Höhe: '+phN(hh,1)+' m',40,28,{s:15,b:1});phT(x,'Geschwindigkeit: '+phN(v,1)+' m/s',160,28,{s:15,b:1,c:'#1f4e9e'});if(vmax>0)phT(x,'unten: '+phN(vmax,1)+' m/s',385,28,{s:13,c:'#1f4e9e'});
    phT(x,'E_pot = '+phN(Ep,0)+' J,  E_kin = '+phN(Ek,0)+' J  (Kugel 1 kg)',40,270,{s:12,c:'#555'});if(!run&&!fertig&&loss===0&&vmax===0)phT(x,'Was glaubst du: Wie hoch kommt die Kugel rechts?',275,96,{s:13,a:'center',c:'#777'})})}};

/* ---------- Energie 2: Kisten hochziehen mit eigener Stoppuhr ---------- */
ANIM.kiste={unter:'Messstation: Umzug! Tom zieht Kisten in den ersten Stock. Start, wenn die Kiste abhebt, Stopp, wenn sie beim Fenster ist. Dann P = m · g · h / t.',init(box){
  const {c,x}=animCanvas(box,560,290);c.setAttribute('aria-label','Simulation: Tom zieht mit Seil und Rolle eine Kiste 3 Meter hoch zum Fenster, Mia wartet oben; Masse einstellbar, Stoppuhr mit Start- und Stopp-Knopf, Tabelle der Messungen');
  const d=animCtl(box);let phase=0,tl=0,m=20,T=2.5,uhr=0,uhrLauf=false,warte=0;const H=3,G=10,SK=50,GY=250,KX=330;
  const info=animInfo(box);const tab=phTab(box,['Kiste','deine Zeit t','wahre Zeit','P = m·g·h / t']);
  const neu=()=>{phase=0;tl=0;uhr=0;uhrLauf=false;info.textContent=''};
  animBtn(d,'▶ Tom, zieh!',()=>{if(phase!==0&&phase!==3)return;neu();phase=1;warte=0.8+Math.random()*1.2;T=m*G*H/(210+Math.random()*70)});
  animBtn(d,'⏱ Start',()=>{if(phase>=1&&!uhrLauf&&uhr===0)uhrLauf=true});
  animBtn(d,'⏱ Stopp',()=>{if(uhrLauf){uhrLauf=false;if(phase>=2){const P=m*G*H/uhr;tab.add([phN(m,0)+' kg',phN(uhr,2)+' s',phN(T,2)+' s',phN(P,0)+' W']);info.textContent='Deine Zeit '+phN(uhr,2)+' s, wahre Zeit '+phN(T,2)+' s. Abweichung '+phN(Math.abs(uhr-T)/T*100,0)+' %: Das ist deine Reaktionszeit.'}}});
  const d2=animCtl(box);animSlider(d2,'Masse der Kiste',10,40,10,m,v=>'Kiste: '+phN(v,0)+' kg',v=>{m=v;neu()});
  const NAME={10:'Polster',20:'Geschirr',30:'Bücher',40:'Hanteln'};
  animLoop(box,dt=>{if(uhrLauf)uhr+=dt;
    if(phase===1){warte-=dt;if(warte<=0)phase=2}else if(phase===2){tl+=dt;if(tl>=T){tl=T;phase=3}}
    const h=phase===0||phase===1?0:tl/T*H,ky=GY-h*SK;
    x.clearRect(0,0,560,290);x.fillStyle='#c8e6c9';x.fillRect(0,GY,560,40);
    x.fillStyle='#f3e5d8';x.fillRect(390,20,170,GY-20);x.strokeStyle='#8d6e63';x.lineWidth=2;x.strokeRect(390,20,170,GY-20);
    x.fillStyle='#bbdefb';x.fillRect(410,60,80,60);x.strokeRect(410,60,80,60);x.fillStyle='#8d6e63';x.fillRect(400,120,100,6);
    x.fillStyle='#8d6e63';x.fillRect(500,170,40,GY-170);phT(x,'1. Stock',520,95,{s:11,a:'center',c:'#8d6e63'});
    x.save();x.beginPath();x.rect(410,40,80,80);x.clip();phFigur(x,450,150,80,{c:'#c0392b',arm:phase===3?'hoch':'unten',mund:phase===3?'lach':'o'});x.restore();phT(x,'Mia',450,54,{s:12,a:'center',b:1,c:'#c0392b'});
    x.fillStyle='#8d6e63';x.fillRect(KX-6,24,66,7);x.fillStyle='#607d8b';x.beginPath();x.arc(KX,40,10,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(KX,40,3,0,7);x.fill();
    x.strokeStyle='#555';x.setLineDash([4,4]);x.lineWidth=1;x.beginPath();x.moveTo(255,GY-H*SK);x.lineTo(388,GY-H*SK);x.stroke();x.setLineDash([]);
    x.beginPath();x.moveTo(268,GY);x.lineTo(268,GY-H*SK);x.stroke();phT(x,'h = 3 m',262,GY-H*SK/2,{s:13,a:'right',c:'#555'});
    const tx=130+(phase===2?Math.sin(tl*9)*4:0),hand=GY-46;x.strokeStyle='#5d4037';x.lineWidth=2.5;x.beginPath();x.moveTo(tx+20,hand);x.lineTo(KX-7,33);x.stroke();x.beginPath();x.moveTo(KX+10,40);x.lineTo(KX+10,ky-34);x.stroke();
    const kb=30+m*0.5;x.fillStyle='#d7a86e';x.strokeStyle='#7b5b32';x.lineWidth=2;x.fillRect(KX+10-kb/2,ky-34,kb,34);x.strokeRect(KX+10-kb/2,ky-34,kb,34);phT(x,NAME[m],KX+10,ky-19,{s:10,a:'center',c:'#4e342e'});phT(x,m+' kg',KX+10,ky-7,{s:11,a:'center',b:1,c:'#4e342e'});
    phFigur(x,tx,GY,66,{c:'#1f4e9e',name:'Tom',arm:'vor',dir:1,mund:phase===3?'lach':phase===2?'o':undefined});
    if(phase===2){x.fillStyle='#4fc3f7';[0,1].forEach(k=>{const q=(tl*1.6+k*0.5)%1;x.beginPath();x.arc(tx-14-q*10,GY-62+q*22,2.4,0,7);x.fill()})}
    x.fillStyle='#222';rr(x,14,14,170,48,8);x.fill();phT(x,phN(uhr,2)+' s',99,48,{s:28,b:1,a:'center',c:'#7CFC00'});
    if(phase===0)phT(x,'Klick „Tom, zieh!“ und halte die Stoppuhr bereit.',14,84,{s:12,c:'#777'});if(phase===1)phT(x,'Tom spuckt in die Hände …',14,84,{s:12,c:'#c0392b'});if(phase===2)phT(x,'Hau ruck!',14,84,{s:13,b:1,c:'#c0392b'})})}};

/* ---------- Impuls 1: Stöße auf der Luftkissenbahn ---------- */
ANIM.stoss={unter:'Messstation: Zwei Wagen auf der reibungsfreien Bahn. Stell Massen und Geschwindigkeit ein und vergleiche den Gesamtimpuls vorher und nachher.',init(box){
  const {c,x}=animCanvas(box,560,230);c.setAttribute('aria-label','Simulation: Zwei Wagen auf einer Luftkissenbahn stoßen zusammen, elastisch oder unelastisch; Massen und Geschwindigkeit einstellbar; Tabelle mit Impulsen');
  const d=animCtl(box);let run=false,t=0,m1=2,m2=1,v1=3,v2=0,el=false,x1=1,x2=5,u1=0,u2=0,nach=false,fertig=false;const SK=50,OX=40,RY=150;
  const info=animInfo(box);const tab=phTab(box,['Stoß','Impuls vorher → nachher','E_kin vorher → nachher']);
  const neu=()=>{run=false;t=0;x1=1;x2=5;u1=v1;u2=v2;nach=false;fertig=false;info.textContent='';sb.textContent='▶ Start'};
  const sb=animBtn(d,'▶ Start',()=>{if(fertig)neu();run=true;sb.textContent='❚❚ läuft'});animBtn(d,'↺ Neu',neu);
  const d2=animCtl(box);phWahl(d2,[['unelastisch (kleben zusammen)',()=>{el=false;neu()}],['elastisch',()=>{el=true;neu()}]],0);
  const d3=animCtl(box);animSlider(d3,'Masse Wagen 1',0.5,3,0.5,m1,v=>'m₁ = '+phN(v,1)+' kg',v=>{m1=v;neu()});animSlider(d3,'Masse Wagen 2',0.5,3,0.5,m2,v=>'m₂ = '+phN(v,1)+' kg',v=>{m2=v;neu()});
  const d4=animCtl(box);animSlider(d4,'Geschwindigkeit Wagen 1',1,4,0.5,v1,v=>'v₁ = '+phN(v,1)+' m/s',v=>{v1=v;neu()});animSlider(d4,'Geschwindigkeit Wagen 2',-2,2,0.5,v2,v=>'v₂ = '+phN(v,1)+' m/s',v=>{v2=v;neu()});
  neu();const PX=q=>OX+q*SK;
  animLoop(box,dt=>{if(run){const dd=dt*0.6;x1+=u1*dd;x2+=u2*dd;const b1=0.3+m1*0.1,b2=0.3+m2*0.1;
      if(!nach&&x1+b1>=x2-b2){nach=true;const p=m1*u1+m2*u2,E=(m1*u1*u1+m2*u2*u2)/2;let n1,n2;if(el){n1=((m1-m2)*u1+2*m2*u2)/(m1+m2);n2=((m2-m1)*u2+2*m1*u1)/(m1+m2)}else{n1=n2=p/(m1+m2)}u1=n1;u2=n2;x1=x2-b2-b1;
        const En=(m1*n1*n1+m2*n2*n2)/2;tab.add([(el?'el. ':'unel. ')+phN(m1,1)+'/'+phN(m2,1)+' kg',phN(p,2)+' → '+phN(m1*n1+m2*n2,2),phN(E,1)+' → '+phN(En,1)+' J']);
        info.textContent='Nachher: v₁′ = '+phN(n1,2)+' m/s, v₂′ = '+phN(n2,2)+' m/s. Impuls vorher '+phN(p,2)+' = nachher '+phN(m1*n1+m2*n2,2)+' kg·m/s.'+(el?' Bewegungsenergie bleibt.':' Bewegungsenergie: '+phN(E,2)+' J → '+phN(En,2)+' J, der Rest wurde Wärme.')}
      if(x1<-1||x2>11||t>8){run=false;fertig=true;sb.textContent='↺ Nochmal'}t+=dd}
    x.clearRect(0,0,560,230);x.fillStyle='#e0e0e0';x.fillRect(OX-20,RY,SK*10+40,10);for(let q=0;q<=10;q+=1){x.strokeStyle='#555';x.lineWidth=q%5?1:2;x.beginPath();x.moveTo(PX(q),RY+10);x.lineTo(PX(q),RY+(q%5?15:20));x.stroke();if(q%5===0)phT(x,q+' m',PX(q),RY+34,{s:11,a:'center',c:'#555'})}
    const wagen=(px,m,col,v,name)=>{const b=(0.3+m*0.1)*SK,h=14+m*8;x.fillStyle=col;rr(x,px-b,RY-h,2*b,h,4);x.fill();const li=name==='Wagen 1',tx=li?Math.max(px+b,95):Math.min(px-b,465),ta=li?'right':'left';phT(x,name+': '+phN(m,1)+' kg',tx+(li?-3:3),RY-44-18,{s:12,a:ta,c:col,b:1});if(Math.abs(v)>0.01)pfeil(x,px,RY-h/2,px+v*18,RY-h/2,'#222',2.5);phT(x,phN(v,2)+' m/s',tx+(li?-3:3),RY-44-4,{s:11,a:ta,c:'#222'})};
    wagen(PX(x1),m1,'#1f4e9e',u1,'Wagen 1');wagen(PX(x2),m2,'#c0392b',u2,'Wagen 2');
    phT(x,'Gesamtimpuls: '+phN(m1*u1+m2*u2,2)+' kg·m/s',40,28,{s:15,b:1});phT(x,'Stoppuhr: '+phN(t,2)+' s',400,28,{s:14,b:1})})}};

/* ---------- Impuls 2: Karussell von oben (Kreisbewegung) ---------- */
ANIM.karussell={unter:'Messstation: Stopp die Umlaufdauer und rechne f, ω und v = r · ω aus. Blende die Pfeile ein und lass die Kette reißen.',init(box){
  const {c,x}=animCanvas(box,560,300);c.setAttribute('aria-label','Simulation: Karussell von oben mit einem Sitz, Umlaufdauer und Radius einstellbar, Stoppuhr, Pfeile für Geschwindigkeit und Kraft, Knopf Kette reißt');
  const d=animCtl(box);let run=true,T=8,r=4,phi=0,uhr=0,uhrLauf=false,pf=false,frei=false,fx=0,fy=0,fvx=0,fvy=0;const CX=200,CY=160,SK=25,M=50;
  const info=animInfo(box);
  const sb=animBtn(d,'❚❚ Pause',()=>{run=!run;sb.textContent=run?'❚❚ Pause':'▶ Weiter'});animBtn(d,'⏱ Start / Stopp',()=>{if(!uhrLauf){uhr=0;uhrLauf=true}else{uhrLauf=false}});
  animBtn(d,'Kette reißt',()=>{if(frei)return;frei=true;const w=2*Math.PI/T;fx=CX+r*SK*Math.cos(phi);fy=CY+r*SK*Math.sin(phi);fvx=-r*w*Math.sin(phi)*SK;fvy=r*w*Math.cos(phi)*SK;info.textContent='Der Sitz fliegt geradlinig tangential weiter, nicht radial nach außen.'});animBtn(d,'↺ Neu',()=>{frei=false;phi=0;uhr=0;uhrLauf=false;info.textContent=''});
  const d2=animCtl(box);animSlider(d2,'Umlaufdauer',4,12,1,T,v=>'T = '+phN(v,0)+' s',v=>{T=v});animSlider(d2,'Radius des Sitzes',1,5,0.5,r,v=>'r = '+phN(v,1)+' m',v=>{r=v});animChk(d2,'Pfeile für v und F zeigen',false,v=>{pf=v});
  animLoop(box,dt=>{const w=2*Math.PI/T;if(run&&!frei)phi+=w*dt;if(uhrLauf)uhr+=dt;if(frei&&run){fx+=fvx*dt;fy+=fvy*dt}
    x.clearRect(0,0,560,300);
    x.strokeStyle='#ddd';x.lineWidth=1;for(let q=1;q<=5;q++){x.beginPath();x.arc(CX,CY,q*SK,0,7);x.stroke()}phT(x,'5 m',CX+5*SK+4,CY+4,{s:11,c:'#999'});
    x.fillStyle='#8d6e63';x.beginPath();x.arc(CX,CY,14,0,7);x.fill();
    x.strokeStyle='#c62828';x.lineWidth=1.5;x.beginPath();x.moveTo(CX,CY-5.4*SK);x.lineTo(CX,CY-5*SK);x.stroke();phT(x,'Startlinie',CX,CY-5.5*SK,{s:10,a:'center',c:'#c62828'});
    const px=frei?fx:CX+r*SK*Math.cos(phi),py=frei?fy:CY+r*SK*Math.sin(phi);
    if(!frei){x.strokeStyle='#999';x.lineWidth=2;x.beginPath();x.moveTo(CX,CY);x.lineTo(px,py);x.stroke()}
    x.fillStyle='#1f4e9e';x.beginPath();x.arc(px,py,10,0,7);x.fill();
    if(pf&&!frei){const v=r*w;pfeil(x,px,py,px-Math.sin(phi)*v*12,py+Math.cos(phi)*v*12,'#1f4e9e',3);pfeil(x,px,py,px-(px-CX)*0.45,py-(py-CY)*0.45,'#c0392b',3);phT(x,'v',px-Math.sin(phi)*v*12,py+Math.cos(phi)*v*12-8,{s:13,c:'#1f4e9e',b:1});phT(x,'F_Z',CX+(px-CX)*0.4,CY+(py-CY)*0.4-6,{s:13,c:'#c0392b',b:1})}
    x.fillStyle='#222';rr(x,380,20,160,46,8);x.fill();phT(x,phN(uhr,2)+' s',460,52,{s:26,b:1,a:'center',c:'#7CFC00'});
    phT(x,'Runden: '+phN(phi/(2*Math.PI),2),380,90,{s:13,c:'#555'});phT(x,'T = '+phN(T,0)+' s, r = '+phN(r,1)+' m',380,112,{s:13,c:'#555'});
    if(pf){phT(x,'f = 1/T = '+phN(1/T,3)+' Hz',380,140,{s:13});phT(x,'ω = 2π/T = '+phN(w,2)+' rad/s',380,160,{s:13});phT(x,'v = r · ω = '+phN(r*w,2)+' m/s',380,180,{s:13,c:'#1f4e9e',b:1});phT(x,'F_Z = m·v²/r = '+phN(M*r*w*w,0)+' N (50 kg)',380,200,{s:13,c:'#c0392b',b:1})}
    else phUm(x,'Miss zuerst selbst, dann Pfeile einblenden.',380,140,{s:12,c:'#777'})})}};

/* ---------- Impuls 2: Pirouette (Drehimpulserhaltung) ---------- */
ANIM.drehsessel={unter:'Mia sitzt auf dem Drehsessel und hält zwei Hanteln. Zieh ihre Arme an den Körper und beobachte, was mit der Drehung passiert. Der Drehimpuls bleibt gleich.',init(box){
  const {c,x}=animCanvas(box,560,280);c.setAttribute('aria-label','Simulation: Person mit zwei Hanteln auf einem Drehsessel von oben und von vorne, Armstellung einstellbar; Anzeige von Trägheitsmoment, Winkelgeschwindigkeit und Drehimpuls');
  const d=animCtl(box);let a=1,phi=0,L=6;const Jf=q=>1+2*q;// q=1 ausgestreckt: J=3, q=0 angezogen: J=1
  animSlider(d,'Arme',0,1,0.05,a,v=>v>0.66?'Arme ausgestreckt':v>0.33?'Arme halb':'Arme angezogen',v=>{a=v});
  const d2=animCtl(box);animBtn(d2,'Anschubsen (L verdoppeln)',()=>{L=Math.min(24,L*2)});animBtn(d2,'↺ Neu',()=>{L=6;a=1;phi=0});
  animLoop(box,dt=>{const J=Jf(a),w=L/J;phi+=w*dt;x.clearRect(0,0,560,280);
    /* von oben */
    const cx=130,cy=150;phT(x,'von oben',cx,30,{s:13,a:'center',c:'#777'});x.strokeStyle='#ddd';x.beginPath();x.arc(cx,cy,70,0,7);x.stroke();
    x.fillStyle='#c0392b';x.beginPath();x.arc(cx,cy,16,0,7);x.fill();const ar=20+a*55;x.strokeStyle='#ffe0b2';x.lineWidth=7;x.lineCap='round';x.beginPath();x.moveTo(cx+Math.cos(phi)*ar,cy+Math.sin(phi)*ar);x.lineTo(cx-Math.cos(phi)*ar,cy-Math.sin(phi)*ar);x.stroke();x.fillStyle='#455a64';[1,-1].forEach(k=>{x.beginPath();x.arc(cx+k*Math.cos(phi)*ar,cy+k*Math.sin(phi)*ar,8,0,7);x.fill()});
    x.fillStyle='#ffe0b2';x.beginPath();x.arc(cx,cy,9,0,7);x.fill();
    /* von vorne */
    const fx=330,fy=230;phT(x,'von vorne',fx,30,{s:13,a:'center',c:'#777'});const h=150,sw=Math.cos(phi);
    x.strokeStyle='#607d8b';x.lineWidth=5;x.beginPath();x.moveTo(fx,fy-4);x.lineTo(fx,fy-h*0.4);x.moveTo(fx-26,fy-2);x.lineTo(fx+26,fy-2);x.stroke();x.fillStyle='#37474f';rr(x,fx-24,fy-h*0.42,48,9,4);x.fill();
    x.strokeStyle='#333';x.lineWidth=4;x.beginPath();x.moveTo(fx-7,fy-h*0.45);x.lineTo(fx-14,fy-h*0.18);x.moveTo(fx+7,fy-h*0.45);x.lineTo(fx+14,fy-h*0.18);x.stroke();
    x.strokeStyle='#c0392b';x.lineWidth=16;x.beginPath();x.moveTo(fx,fy-h*0.45);x.lineTo(fx,fy-h*0.8);x.stroke();
    const ay=fy-h*0.75,al=(20+a*55)*Math.abs(sw)*0.9;x.strokeStyle='#ffe0b2';x.lineWidth=6;x.beginPath();x.moveTo(fx-al,ay-a*10);x.lineTo(fx,ay);x.lineTo(fx+al,ay-a*10);x.stroke();x.fillStyle='#455a64';[1,-1].forEach(k=>{x.beginPath();x.arc(fx+k*al,ay-a*10,8,0,7);x.fill()});
    x.fillStyle='#ffe0b2';x.beginPath();x.arc(fx,fy-h*0.9,14,0,7);x.fill();x.fillStyle='#333';x.beginPath();x.arc(fx-4,fy-h*0.92,1.5,0,7);x.arc(fx+4,fy-h*0.92,1.5,0,7);x.fill();
    phT(x,'Mia',fx,fy+18,{s:12,a:'center',c:'#555'});
    phT(x,'J = '+phN(J,1)+' kg·m²',416,100,{s:14});phT(x,'ω = L / J = '+phN(w,1)+' rad/s',416,124,{s:14,c:'#1f4e9e',b:1});phT(x,'L = '+phN(L,0)+' kg·m²/s',416,148,{s:14,c:'#c0392b',b:1});phT(x,phN(w/(2*Math.PI),2)+' Umdrehungen/s',416,172,{s:13,c:'#555'});phT(x,'E_rot = J·ω²/2 = '+phN(J*w*w/2,0)+' J',416,196,{s:13,c:'#555'})})}};

/* ---------- Schwingungen 1: Fadenpendel mit Stoppuhr (g messen, Mond) ---------- */
ANIM.pendel={unter:'Messstation: Stopp die Zeit für 10 Schwingungen. Ändere Länge, Masse und Amplitude. Was ändert die Schwingungsdauer?',init(box){
  const {c,x}=animCanvas(box,560,300);c.setAttribute('aria-label','Simulation: Fadenpendel mit einstellbarer Länge, Masse und Amplitude, Erde oder Mond, Stoppuhr und Schwingungszähler');
  const d=animCtl(box);let l=1,m=100,amp=15,g=9.81,t=0,uhr=0,uhrLauf=false,n=0,lastSign=1,run=true,zaehl=0;const PX=280,PY=40,SK=110;
  const info=animInfo(box);const tab=phTab(box,['Länge','g','10 Schwingungen','T']);
  animBtn(d,'⏱ Start / Stopp',()=>{if(!uhrLauf){uhr=0;zaehl=0;uhrLauf=true;lastSign=Math.sign(Math.sin(Math.sqrt(g/l)*t))||1}else{uhrLauf=false;info.textContent='Gestoppt: '+phN(uhr,2)+' s für '+zaehl+' Schwingung'+(zaehl===1?'':'en')+(zaehl?', T ≈ '+phN(uhr/zaehl,2)+' s. Formel: 2π√(l/g) = '+phN(2*Math.PI*Math.sqrt(l/g),2)+' s.':'.')}});
  animBtn(d,'Eintragen',()=>{if(zaehl)tab.add([phN(l,2)+' m',phN(g,2),phN(uhr,2)+' s ('+zaehl+')',phN(uhr/zaehl,2)+' s'])});animBtn(d,'Tabelle leeren',()=>tab.clear());
  const d2=animCtl(box);animSlider(d2,'Fadenlänge',0.25,2,0.25,l,v=>'l = '+phN(v,2)+' m',v=>{l=v;t=0});animSlider(d2,'Masse',50,500,50,m,v=>'m = '+phN(v,0)+' g',v=>{m=v});animSlider(d2,'Amplitude',5,25,5,amp,v=>'Amplitude '+phN(v,0)+'°',v=>{amp=v});
  const d3=animCtl(box);phWahl(d3,[['Erde (g = 9,81)',()=>{g=9.81;t=0}],['Mond (g = 1,62)',()=>{g=1.62;t=0}]],0);
  animLoop(box,dt=>{if(run)t+=dt;if(uhrLauf){uhr+=dt;const s=Math.sign(Math.sin(Math.sqrt(g/l)*t))||1;if(s!==lastSign){if(s===1)zaehl++;lastSign=s}}
    const w=Math.sqrt(g/l),th=amp*Math.PI/180*Math.sin(w*t);const bx=PX+Math.sin(th)*l*SK,by=PY+Math.cos(th)*l*SK;
    x.clearRect(0,0,560,300);x.fillStyle='#9e9e9e';x.fillRect(PX-60,PY-10,120,8);
    x.strokeStyle='#bbb';x.setLineDash([4,4]);x.beginPath();x.moveTo(PX,PY);x.lineTo(PX,PY+l*SK+30);x.stroke();x.setLineDash([]);
    x.strokeStyle='#555';x.lineWidth=1.5;x.beginPath();x.moveTo(PX,PY);x.lineTo(bx,by);x.stroke();
    const r=7+m/500*9;x.fillStyle='#1f4e9e';x.beginPath();x.arc(bx,by,r,0,7);x.fill();
    x.fillStyle='#222';rr(x,20,20,150,46,8);x.fill();phT(x,phN(uhr,2)+' s',95,52,{s:24,b:1,a:'center',c:'#7CFC00'});phT(x,'Schwingungen: '+zaehl,20,86,{s:13,c:'#555'});
    phT(x,'l = '+phN(l,2)+' m, '+(g>5?'Erde':'Mond'),20,110,{s:13,c:'#555'});
    phUm(x,'Tipp: Starte die Uhr, wenn die Kugel ganz außen ist.',420,40,{s:11,c:'#777'})})}};

/* ---------- Schwingungen 2: Erzwungene Schwingung und Resonanz ---------- */
ANIM.resonanz={unter:'Messstation: Die Hand bewegt das obere Federende mit einstellbarer Frequenz. Warte das Einschwingen ab und lies die Amplitude ab.',init(box){
  const {c,x}=animCanvas(box,560,300);c.setAttribute('aria-label','Simulation: Federpendel, oben von einer Hand periodisch bewegt; Anregungsfrequenz und Dämpfung einstellbar; Amplitude wird gemessen');
  const d=animCtl(box);let f=0.5,damp=0.15,t=0,y=0,v=0,amax=0,win=[];const f0=1,w0=2*Math.PI*f0,A0=0.04,SK=1400,TOP=50,HX=160;
  const info=animInfo(box);const tab=phTab(box,['Anregung f','Dämpfung','Amplitude']);
  animSlider(d,'Anregungsfrequenz',0.2,2,0.1,f,v=>'f = '+phN(v,1)+' Hz',v=>{f=v;t=0;y=0;v=0;win=[];amax=0});
  const d2=animCtl(box);phWahl(d2,[['schwache Dämpfung',()=>{damp=0.15;win=[];amax=0}],['starke Dämpfung',()=>{damp=0.8;win=[];amax=0}]],0);
  animBtn(d2,'Eintragen',()=>{tab.add([phN(f,1)+' Hz',damp<0.5?'schwach':'stark',phN(amax*100,1)+' cm'])});animBtn(d2,'Tabelle leeren',()=>tab.clear());
  animLoop(box,dt=>{const h=Math.min(dt,0.03);for(let s=0;s<dt;s+=h){const yh=A0*Math.sin(2*Math.PI*f*t);const a=-w0*w0*(y-yh)-2*damp*w0*v;v+=a*h;y+=v*h;t+=h}
    win.push([t,y]);while(win.length&&win[0][0]<t-Math.max(2,2/f))win.shift();const am=Math.max(...win.map(p=>Math.abs(p[1])));amax=am;const einges=t>8/Math.max(damp,0.1)/w0*1.5;
    const yh=A0*Math.sin(2*Math.PI*f*t);const hy=TOP+yh*SK*0.6,my=TOP+90+(y)*SK*0.6;
    x.clearRect(0,0,560,300);
    x.fillStyle='#ffe0b2';rr(x,HX-18,hy-26,36,26,6);x.fill();phT(x,'Hand',HX,hy-32,{s:11,a:'center',c:'#777'});
    const n=12;x.strokeStyle='#607d8b';x.lineWidth=2.5;x.beginPath();x.moveTo(HX,hy);for(let i=1;i<n;i++){x.lineTo(HX+(i%2?10:-10),hy+(my-hy)*i/n)}x.lineTo(HX,my);x.stroke();
    x.fillStyle='#37474f';rr(x,HX-16,my,32,30,4);x.fill();
    x.strokeStyle='#ccc';x.setLineDash([3,3]);x.beginPath();x.moveTo(HX+40,TOP+90);x.lineTo(HX+120,TOP+90);x.stroke();x.setLineDash([]);
    x.strokeStyle='#c0392b';x.lineWidth=2;x.beginPath();x.moveTo(HX+60,TOP+90-am*SK*0.6);x.lineTo(HX+60,TOP+90+am*SK*0.6);x.stroke();phT(x,'Amplitude '+phN(am*100,1)+' cm',HX+68,TOP+94,{s:12,c:'#c0392b'});
    phT(x,'Eigenfrequenz f₀ = 1 Hz',330,40,{s:14,b:1});phT(x,'Anregung f = '+phN(f,1)+' Hz',330,62,{s:14});phT(x,einges?'eingeschwungen':'schwingt noch ein …',330,84,{s:13,c:einges?'#2e7d32':'#c0392b'});
    /* Schrieb */
    const gx=330,gy=250,gw=200;x.strokeStyle='#eee';x.beginPath();x.moveTo(gx,gy);x.lineTo(gx+gw,gy);x.stroke();x.strokeStyle='#1f4e9e';x.lineWidth=1.5;x.beginPath();win.forEach((p,i)=>{const px=gx+gw-(t-p[0])/Math.max(2,2/f)*gw,py=gy+p[1]*SK*0.5;i?x.lineTo(px,py):x.moveTo(px,py)});x.stroke();phT(x,'Auslenkung über die Zeit',gx,gy+44,{s:11,c:'#777',hof:1})})}};

/* ---------- Wellen 1: Seilwelle mit Maßstab (Messstation) ---------- */
ANIM.welle={unter:'Messstation: Frequenz einstellen, Bewegung anhalten, Wellenlänge am Maßstab ablesen. Der Korken zeigt, dass das Seil selbst nicht mitwandert.',init(box){
  const {c,x}=animCanvas(box,560,300);c.setAttribute('aria-label','Simulation: Seilwelle mit einstellbarer Frequenz, Maßstab in Metern, Korken auf dem Seil, Umschaltung auf Spiralfeder (Longitudinalwelle)');
  const d=animCtl(box);let f=1,cc=3,t=0,art='seil';const SK=100,X0=30,Y0=120;const info=animInfo(box);const tab=phTab(box,['Seil','f','λ abgelesen','c = λ·f']);
  animSlider(d,'Frequenz',0.5,3,0.5,f,v=>'f = '+phN(v,1)+' Hz',v=>{f=v});
  const d2=animCtl(box);phWahl(d2,[['leichtes Seil (c = 3 m/s)',()=>{cc=3}],['schweres Seil (c = 1,5 m/s)',()=>{cc=1.5}]],0);phWahl(d2,[['Seil (quer)',()=>{art='seil'}],['Spiralfeder (längs)',()=>{art='feder'}]],0);
  const d3=animCtl(box);let lam=1;animSlider(d3,'λ abgelesen',0.25,5,0.25,lam,v=>'λ = '+phN(v,2)+' m',v=>{lam=v});animBtn(d3,'Eintragen',()=>{tab.add([cc>2?'leicht':'schwer',phN(f,1)+' Hz',phN(lam,2)+' m',phN(lam*f,2)+' m/s'])});animBtn(d3,'Tabelle leeren',()=>tab.clear());
  animLoop(box,dt=>{t+=dt;const L=cc/f;x.clearRect(0,0,560,300);
    /* Hand */
    const yh=Y0+40*Math.sin(2*Math.PI*f*t);x.fillStyle='#ffe0b2';rr(x,4,(art==='seil'?yh:Y0)-14,24,28,6);x.fill();
    if(art==='seil'){x.strokeStyle='#8d6e63';x.lineWidth=3;x.beginPath();for(let px=0;px<=500;px+=3){const xm=px/SK;const y=Y0+40*Math.sin(2*Math.PI*(f*t-xm/L));px?x.lineTo(X0+px,y):x.moveTo(X0+px,y)}x.stroke();
      /* Korken bei 2,5 m */
      const xk=2.5,yk=Y0+40*Math.sin(2*Math.PI*(f*t-xk/L));x.fillStyle='#c0392b';rr(x,X0+xk*SK-7,yk-9,14,18,3);x.fill();phT(x,'Korken',X0+xk*SK,Y0-62,{s:11,a:'center',c:'#c0392b'});x.strokeStyle='#ddd';x.setLineDash([3,3]);x.beginPath();x.moveTo(X0+xk*SK,Y0-55);x.lineTo(X0+xk*SK,Y0+60);x.stroke();x.setLineDash([]);
    }else{x.strokeStyle='#607d8b';x.lineWidth=2;for(let i=0;i<=100;i++){const xm=i*0.05;const dx=0.12*Math.sin(2*Math.PI*(f*t-xm/L));const px=X0+(xm+dx)*SK;x.beginPath();x.moveTo(px,Y0-30);x.lineTo(px,Y0+30);x.stroke()}
      phT(x,'Verdichtung ↔ Verdünnung: die Windungen schwingen längs',X0,Y0-50,{s:12,c:'#555'})}
    /* Maßstab */
    x.fillStyle='#fff8e1';x.fillRect(X0,Y0+90,500,26);x.strokeStyle='#999';x.strokeRect(X0,Y0+90,500,26);for(let m=0;m<=50;m++){const px=X0+m*10;x.strokeStyle='#666';x.beginPath();x.moveTo(px,Y0+90);x.lineTo(px,Y0+90+(m%10?(m%5?5:9):14));x.stroke();if(m%10===0)phT(x,(m/10)+' m',px,Y0+128,{s:11,a:'center',c:'#555'})}
    phT(x,'f = '+phN(f,1)+' Hz, '+(cc>2?'leichtes':'schweres')+' Seil',330,30,{s:13,c:'#555'});phT(x,'Rechts: Wellenberg läuft mit c, Korken bleibt bei 2,5 m',X0,Y0+160,{s:11,c:'#777'})})}};

/* ---------- Wellen 2: stehende Welle auf der Gitarrensaite ---------- */
ANIM.saite={unter:'Messstation: Grundschwingung und Obertöne der a-Saite einer Geige (c = 290 m/s). Finger auf das Griffbrett: Saite kürzer, Ton höher.',init(box){
  const {c,x}=animCanvas(box,560,260);c.setAttribute('aria-label','Simulation: stehende Welle auf einer Geigensaite mit wählbarer Schwingungsform 1 bis 4 und einstellbarer Länge; Knoten und Bäuche beschriftet; Frequenz berechnet');
  const d=animCtl(box);let n=1,L=0.33,t=0;const LM=0.33,C=290.4,X0=40,Y0=110,SK=480/LM;const info=animInfo(box);
  phWahl(d,[['Grundschwingung (n = 1)',()=>{n=1}],['n = 2',()=>{n=2}],['n = 3',()=>{n=3}],['n = 4',()=>{n=4}]],0);
  const d2=animCtl(box);animSlider(d2,'Saitenlänge',0.18,0.33,0.01,L,v=>'L = '+phN(v*100,0)+' cm',v=>{L=v});
  animLoop(box,dt=>{t+=dt;x.clearRect(0,0,560,260);const W=L*SK;
    /* Griffbrett */
    x.fillStyle='#8d6e63';x.fillRect(X0-20,Y0+40,LM*SK+40,16);x.fillStyle='#5d4037';x.fillRect(X0-20,Y0+40,LM*SK+40,4);
    x.fillStyle='#333';x.fillRect(X0-8,Y0-50,8,100);x.fillRect(X0+W,Y0-50,8,100);if(L<LM-0.001){x.fillStyle='#ffe0b2';x.beginPath();x.arc(X0+W+4,Y0+30,12,0,7);x.fill();phT(x,'Finger',X0+W+4,Y0+62,{s:11,a:'center',c:'#777'})}
    /* Hüllkurven */
    x.strokeStyle='#ddd';x.lineWidth=1;[1,-1].forEach(s=>{x.beginPath();for(let i=0;i<=100;i++){const u=i/100;const y=Y0-s*36*Math.sin(n*Math.PI*u);i?x.lineTo(X0+u*W,y):x.moveTo(X0+u*W,y)}x.stroke()});
    const fn=n*C/(2*L);const ph=Math.cos(2*Math.PI*1.2*t);x.strokeStyle='#1f4e9e';x.lineWidth=2.5;x.beginPath();for(let i=0;i<=100;i++){const u=i/100;const y=Y0-36*Math.sin(n*Math.PI*u)*ph;i?x.lineTo(X0+u*W,y):x.moveTo(X0+u*W,y)}x.stroke();
    for(let k=0;k<=n;k++){const px=X0+k/n*W;x.fillStyle='#c0392b';x.beginPath();x.arc(px,Y0,4,0,7);x.fill();phT(x,'K',k===0?px-16:k===n?px+16:px,k===0||k===n?Y0+4:Y0-44,{s:11,a:'center',c:'#c0392b'})}
    for(let k=0;k<n;k++){const px=X0+(k+0.5)/n*W;phT(x,'B',px,Y0-44,{s:11,a:'center',c:'#2e7d32'})}
    phT(x,'λ = 2L/n = '+phN(2*L/n*100,0)+' cm',X0,Y0+90,{s:13});phT(x,'f = n·c/(2L) = '+phN(fn,0)+' Hz',X0+200,Y0+90,{s:13,b:1});phT(x,n+' halbe Wellenlänge'+(n>1?'n':'')+' auf der Saite, '+(n+1)+' Knoten (K), '+n+(n>1?' Bäuche':' Bauch')+' (B)',X0,Y0+115,{s:12,c:'#555'})})}};

/* ---------- Wellen 3: Dezibel-Messstation ---------- */
ANIM.dezibel={unter:'Messstation: Wie laut sind viele gleich laute Frösche? Ein Frosch: 10⁻⁷ W/m² = 50 dB.',init(box){
  const {c,x}=animCanvas(box,560,280);c.setAttribute('aria-label','Simulation: Schallpegelmesser mit Zeiger; Zahl quakender Frösche einstellbar von 1 bis 100; zeigt Intensität und Pegel in Dezibel');
  const d=animCtl(box);let N=1;const I1=1e-7,I0=1e-12;const tab=phTab(box,['Frösche','I in W/m²','L in dB']);
  const stufen=[1,2,3,4,5,8,10,20,30,40,50,80,100];let si=0;
  animSlider(d,'Frösche',0,stufen.length-1,1,0,v=>stufen[v]+(stufen[v]===1?' Frosch':' Frösche'),v=>{si=v;N=stufen[v]});
  animBtn(d,'Eintragen',()=>{const I=N*I1;tab.add([''+N,I.toExponential(1).replace('e-','·10⁻').replace('.',','),phN(10*Math.log10(I/I0),0)])});animBtn(d,'Tabelle leeren',()=>tab.clear());
  let zeig=50,tq=0;animLoop(box,dt=>{const I=N*I1,L=10*Math.log10(I/I0);tq+=dt;zeig+=(L-zeig)*Math.min(1,dt*4);x.clearRect(0,0,560,280);x.fillStyle='#b3e5fc';x.beginPath();x.ellipse(160,135,158,100,0,0,7);x.fill();
    /* Frösche auf Seerosenblättern, die Schallblase pulsiert */
    const nz=Math.min(N,24);for(let i=0;i<nz;i++){const px=50+(i%6)*44+(Math.floor(i/6)%2)*10,py=78+Math.floor(i/6)*40,q=0.5+0.5*Math.sin(tq*7+i*1.7);
      x.fillStyle='#66bb6a';x.beginPath();x.ellipse(px,py+9,19,6,0,0,7);x.fill();x.fillStyle='#f1f8e9';x.strokeStyle='#558b2f';x.lineWidth=1;x.beginPath();x.arc(px,py+4,3+5*q,0,7);x.fill();x.stroke();
      x.fillStyle='#2e7d32';x.beginPath();x.ellipse(px,py-2,11,8,0,0,7);x.fill();[-5,5].forEach(e=>{x.fillStyle='#2e7d32';x.beginPath();x.arc(px+e,py-9,4,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(px+e,py-10,2.4,0,7);x.fill();x.fillStyle='#111';x.beginPath();x.arc(px+e,py-10,1.2,0,7);x.fill()})}
    if(N>24)phT(x,'… und '+(N-24)+' weitere im Schilf',160,258,{s:12,a:'center',c:'#555'});
    /* Pegelmesser */
    const mx=430,my=150,R=95;x.fillStyle='#fafafa';x.strokeStyle='#999';x.beginPath();x.arc(mx,my,R+10,Math.PI,2*Math.PI);x.lineTo(mx+R+10,my+20);x.lineTo(mx-R-10,my+20);x.closePath();x.fill();x.stroke();
    for(let v=0;v<=130;v+=10){const a=Math.PI+v/130*Math.PI;const x1=mx+Math.cos(a)*(R-4),y1=my+Math.sin(a)*(R-4),x2=mx+Math.cos(a)*R,y2=my+Math.sin(a)*R;x.strokeStyle=v>=85?'#c0392b':'#555';x.lineWidth=2;x.beginPath();x.moveTo(x1,y1);x.lineTo(x2,y2);x.stroke();if(v%20===0)phT(x,''+v,mx+Math.cos(a)*(R-18),my+Math.sin(a)*(R-18)+4,{s:10,a:'center',c:'#555'})}
    const a=Math.PI+Math.max(0,Math.min(130,zeig))/130*Math.PI;x.strokeStyle='#c0392b';x.lineWidth=3;x.beginPath();x.moveTo(mx,my);x.lineTo(mx+Math.cos(a)*(R-8),my+Math.sin(a)*(R-8));x.stroke();x.fillStyle='#333';x.beginPath();x.arc(mx,my,5,0,7);x.fill();
    phT(x,phN(L,0)+' dB',mx,my+45,{s:22,b:1,a:'center'});phT(x,'I = '+N+' · 10⁻⁷ W/m²',mx,my+70,{s:12,a:'center',c:'#555'});phT(x,N===1?'ein Frosch':N+' Frösche',mx,my+92,{s:13,a:'center'});
    phT(x,'rot: ab 85 dB Gehörschutz',mx,my+112,{s:11,a:'center',c:'#c0392b'})})}};

/* ---------- Wellen 4: Doppler-Effekt mit hupendem Zug ---------- */
ANIM.doppler={unter:'Messstation: Der Zug (Hupe 400 Hz) fährt nach rechts. Vergleiche die Wellenberge vor und hinter dem Zug. Über 340 m/s: Schallmauer.',init(box){
  const {c,x}=animCanvas(box,560,300);c.setAttribute('aria-label','Simulation: Hupender Zug fährt nach rechts, kreisförmige Wellenfronten; Geschwindigkeit einstellbar bis 400 m/s; gehörte Frequenzen vorne (Mia) und hinten (Tom); Mach-Kegel bei Überschall');
  const d=animCtl(box);let v=40,t=0,ax=120,fronts=[],emit=0;const C=340,F0=400,CV=70,Y=150;const info=animInfo(box);
  animSlider(d,'Geschwindigkeit',0,400,10,v,w=>'v = '+phN(w,0)+' m/s'+(w>=C?' (Überschall)':w===0?' (steht)':' = '+phN(w*3.6,0)+' km/h'),w=>{v=w;fronts=[];ax=120});
  const neu=()=>{ax=120;fronts=[];emit=0};animBtn(d,'Neu starten',neu);
  animLoop(box,dt=>{t+=dt;const vv=CV*v/C;ax+=vv*dt;emit+=dt;if(emit>=0.4){emit-=0.4;fronts.push({x:ax,r:0})}fronts.forEach(f=>f.r+=CV*dt);fronts=fronts.filter(f=>f.r<700);if(ax>440)neu();
    x.clearRect(0,0,560,300);x.fillStyle='#eee';x.fillRect(0,Y+22,560,6);
    x.strokeStyle='#1f4e9e';x.lineWidth=1.3;fronts.forEach(f=>{x.beginPath();x.arc(f.x,Y,f.r,0,7);x.stroke()});
    if(v>=C&&fronts.length){const a=Math.asin(Math.min(1,C/v));x.strokeStyle='#c0392b';x.lineWidth=2;x.beginPath();x.moveTo(ax,Y);x.lineTo(ax-400*Math.cos(a),Y-400*Math.sin(a));x.moveTo(ax,Y);x.lineTo(ax-400*Math.cos(a),Y+400*Math.sin(a));x.stroke();phT(x,'Mach-Kegel: Überschallknall',ax-150,Y-100,{s:12,c:'#c0392b',b:1})}
    /* Zug: Die Hupe sitzt vorne bei ax */
    x.fillStyle='#b71c1c';x.beginPath();x.moveTo(ax-92,Y-15);x.lineTo(ax-14,Y-15);x.quadraticCurveTo(ax+4,Y-12,ax+6,Y+6);x.lineTo(ax+6,Y+14);x.lineTo(ax-92,Y+14);x.closePath();x.fill();x.fillStyle='#fff3e0';for(let i=0;i<4;i++)x.fillRect(ax-86+i*17,Y-9,12,8);x.fillStyle='#e3f2fd';x.beginPath();x.moveTo(ax-15,Y-10);x.lineTo(ax-8,Y-10);x.lineTo(ax-1,Y-1);x.lineTo(ax-15,Y-1);x.closePath();x.fill();x.fillStyle='#f9a825';x.fillRect(ax-92,Y+4,96,3);x.fillStyle='#333';[-80,-64,-28,-10].forEach(q=>{x.beginPath();x.arc(ax+q,Y+17,4.5,0,7);x.fill()});
    /* Tom links, Mia rechts */
    phFigur(x,40,Y+22,46,{c:'#1f4e9e',name:'Tom',mund:v>0?'traurig':'lach'});phFigur(x,520,Y+22,46,{c:'#c0392b',name:'Mia',mund:v>0&&v<C?'o':'lach'});
    const fv=v<C?F0*C/(C-v):null,fh=F0*C/(C+v);
    phT(x,'Hupe: 400 Hz',280,30,{s:14,hof:1,b:1,a:'center'});
    phT(x,'Tom (hinten) hört '+phN(fh,0)+' Hz',40,270,{s:13,hof:1,c:'#1f4e9e'});phT(x,'Mia (vorne) hört '+(fv?phN(fv,0)+' Hz':'einen Knall'),520,270,{s:13,hof:1,a:'right',c:'#c0392b'});
    if(v===0)phT(x,'Zug steht: Wellenberge überall gleich weit auseinander',280,55,{s:12,hof:1,a:'center',c:'#555'});else if(v<C)phT(x,'vorne dichter (kürzere λ, höher), hinten weiter (tiefer)',280,55,{s:12,hof:1,a:'center',c:'#555'});else phT(x,'schneller als der Schall: die Wellenberge bleiben hinter dem Zug zurück',280,55,{s:12,hof:1,a:'center',c:'#555'})})}};

/* ---------- Elektrizität 1: Ohmsches Gesetz (Messstation) ---------- */
ANIM.ohm={unter:'Messstation: Spannung einstellen, Stromstärke ablesen, U/I berechnen. Widerstand oder Glühlampe wählen.',init(box){
  const {c,x}=animCanvas(box,560,280);c.setAttribute('aria-label','Simulation: Stromkreis mit regelbarer Spannungsquelle, Widerstand oder Glühlampe, Amperemeter und Voltmeter; Elektronen bewegen sich je nach Stromstärke; Kennlinie wird aus den Messpunkten gezeichnet');
  const d=animCtl(box);let U=6,art=20,t=0,pts=[];const tab=phTab(box,['Element','U','I','U / I']);
  animSlider(d,'Spannung',0,12,1,U,v=>'U = '+phN(v,0)+' V',v=>{U=v});
  const d2=animCtl(box);phWahl(d2,[['20 Ω',()=>{art=20;pts=[]}],['10 Ω',()=>{art=10;pts=[]}],['Glühlampe',()=>{art=0;pts=[]}]],0);
  const strom=()=>art?U/art:(U<=0?0:0.1*Math.pow(U,0.65));
  animBtn(d2,'Messpunkt eintragen',()=>{const I=strom();pts.push([U,I]);tab.add([art?art+' Ω':'Lampe',phN(U,0)+' V',phN(I,2)+' A',I>0?phN(U/I,1)+' Ω':'–'])});animBtn(d2,'Tabelle leeren',()=>{tab.clear();pts=[]});
  let ph=0;animLoop(box,dt=>{const I=strom();ph-=dt*I*80;x.clearRect(0,0,560,280);
    /* Kreis: Rechteck 40..260 x 40..220 */
    x.strokeStyle='#555';x.lineWidth=2;x.strokeRect(40,40,220,180);
    /* Batterie links */
    x.fillStyle='#fff';x.fillRect(30,110,20,40);x.fillStyle='#333';x.fillRect(29,118,22,3);x.fillRect(34,136,12,5);phT(x,'+',22,124,{s:14,b:1});phT(x,'−',22,146,{s:14,b:1});phT(x,phN(U,0)+' V',10,100,{s:12,c:'#555'});
    /* Element oben */
    if(art){x.fillStyle='#fff';x.fillRect(120,30,60,20);x.strokeRect(120,30,60,20);phT(x,art+' Ω',150,64,{s:12,a:'center',c:'#555'})}else{const w=Math.min(1,I/1);x.fillStyle='rgba(255,200,0,'+(0.2+0.8*w)+')';x.beginPath();x.arc(150,40,14,0,7);x.fill();x.strokeStyle='#555';x.stroke();x.beginPath();x.moveTo(140,30);x.lineTo(160,50);x.moveTo(160,30);x.lineTo(140,50);x.stroke();phT(x,'Lampe',150,70,{s:12,a:'center',c:'#555'})}
    /* Amperemeter rechts */
    x.fillStyle='#fff';x.beginPath();x.arc(260,130,18,0,7);x.fill();x.strokeStyle='#1f4e9e';x.stroke();phT(x,'A',260,135,{s:14,b:1,a:'center',c:'#1f4e9e'});phT(x,phN(I,2)+' A',290,135,{s:14,b:1,c:'#1f4e9e'});
    /* Voltmeter parallel zum Element */
    x.strokeStyle='#c0392b';x.lineWidth=1.5;x.beginPath();x.moveTo(110,40);x.lineTo(110,90);x.lineTo(135,90);x.moveTo(190,40);x.lineTo(190,90);x.lineTo(165,90);x.stroke();x.fillStyle='#fff';x.beginPath();x.arc(150,90,15,0,7);x.fill();x.stroke();phT(x,'V',150,95,{s:13,b:1,a:'center',c:'#c0392b'});phT(x,phN(U,0)+' V',150,124,{s:13,b:1,a:'center',c:'#c0392b'});
    /* Elektronen */
    const per=800;const n=20;x.fillStyle='#1f4e9e';for(let i=0;i<n;i++){let s=((i/n*per+ph)%per+per)%per;let px,py;if(s<180){px=40;py=220-s}else if(s<400){px=40+(s-180);py=40}else if(s<580){px=260;py=40+(s-400)}else{px=260-(s-580);py=220}x.beginPath();x.arc(px,py,3,0,7);x.fill()}
    phT(x,'Elektronen: − nach +',150,240,{s:11,a:'center',c:'#777'});
    /* Kennlinie */
    const gx=360,gy=230,gw=170,gh=170;x.strokeStyle='#999';x.lineWidth=1;x.beginPath();x.moveTo(gx,gy);x.lineTo(gx+gw,gy);x.moveTo(gx,gy);x.lineTo(gx,gy-gh);x.stroke();phT(x,'U in V',gx+gw,gy+28,{s:11,a:'right',c:'#555'});phT(x,'I in A',gx-4,gy-gh-6,{s:11,c:'#555'});
    for(let u=0;u<=12;u+=4)phT(x,''+u,gx+u/12*gw,gy+13,{s:10,a:'center',c:'#777'});for(let i=0;i<=1.21;i+=0.4)phT(x,phN(i,1),gx-5,gy-i/1.2*gh+3,{s:10,a:'right',c:'#777'});
    pts.forEach(p=>{x.fillStyle=art?'#1f4e9e':'#c0392b';x.beginPath();x.arc(gx+p[0]/12*gw,gy-Math.min(1.2,p[1])/1.2*gh,4,0,7);x.fill()});
    x.fillStyle='#2e7d32';x.beginPath();x.arc(gx+U/12*gw,gy-Math.min(1.2,I)/1.2*gh,4,0,7);x.fill()})}};

/* ---------- Elektrizität 2: Serie und parallel (Messstation) ---------- */
ANIM.schaltung={unter:'Messstation: Zwei Widerstände an 12 V, in Serie oder parallel. Lies Ströme und Spannungen ab.',init(box){
  const {c,x}=animCanvas(box,560,300);c.setAttribute('aria-label','Simulation: zwei einstellbare Widerstände an 12 Volt, wahlweise in Serie oder parallel; zeigt Teilströme, Teilspannungen, Gesamtstrom und Gesamtwiderstand; Elektronen laufen durch die Zweige');
  const d=animCtl(box);let R1=20,R2=30,par=true,ph=0;const U=12;const tab=phTab(box,['Schaltung','R₁ | R₂','I₁ | I₂','U₁ | U₂','R ges']);
  phWahl(d,[['parallel',()=>{par=true}],['in Serie',()=>{par=false}]],0);
  const d2=animCtl(box);animSlider(d2,'R₁',10,60,10,R1,v=>'R₁ = '+phN(v,0)+' Ω',v=>{R1=v});animSlider(d2,'R₂',10,60,10,R2,v=>'R₂ = '+phN(v,0)+' Ω',v=>{R2=v});
  const werte=()=>{if(par){const I1=U/R1,I2=U/R2;return{I1,I2,I:I1+I2,U1:U,U2:U,R:U/(I1+I2)}}const R=R1+R2,I=U/R;return{I1:I,I2:I,I,U1:R1*I,U2:R2*I,R}};
  animBtn(d2,'Eintragen',()=>{const w=werte();tab.add([par?'parallel':'Serie',R1+' | '+R2,phN(w.I1,2)+' | '+phN(w.I2,2)+' A',phN(w.U1,1)+' | '+phN(w.U2,1)+' V',phN(w.R,1)+' Ω'])});animBtn(d2,'Tabelle leeren',()=>tab.clear());
  const res=(x1,y1,w,h,lab,col)=>{x.fillStyle='#fff';x.strokeStyle=col||'#555';x.lineWidth=2;x.fillRect(x1,y1,w,h);x.strokeRect(x1,y1,w,h);phT(x,lab,x1+w/2,y1+h/2+5,{s:12,a:'center',b:1})};
  animLoop(box,dt=>{const w=werte();ph-=dt*120;x.clearRect(0,0,560,300);x.strokeStyle='#555';x.lineWidth=2;
    /* Batterie links */
    x.beginPath();x.moveTo(40,60);x.lineTo(40,130);x.moveTo(40,160);x.lineTo(40,240);x.stroke();x.fillStyle='#333';x.fillRect(30,134,20,4);x.fillRect(34,150,12,3);phT(x,'12 V',8,120,{s:12,c:'#555'});phT(x,'+',22,142,{s:13,b:1});phT(x,'−',22,160,{s:13,b:1});
    const dots=(path,len,I,col)=>{x.fillStyle=col||'#1f4e9e';const n=Math.max(2,Math.round(len/40));for(let i=0;i<n;i++){const s=((i/n*len+ph*I*1.5)%len+len)%len;const p=path(s);x.beginPath();x.arc(p[0],p[1],3,0,7);x.fill()}};
    if(par){x.beginPath();x.moveTo(40,60);x.lineTo(300,60);x.moveTo(40,240);x.lineTo(300,240);x.moveTo(140,60);x.lineTo(140,240);x.moveTo(300,60);x.lineTo(300,240);x.stroke();
      res(125,120,30,60,'R₁');res(285,120,30,60,'R₂');
      phT(x,'I₁ = '+phN(w.I1,2)+' A',165,150,{s:13,c:'#1f4e9e'});phT(x,'I₂ = '+phN(w.I2,2)+' A',325,150,{s:13,c:'#1f4e9e'});phT(x,'U₁ = U₂ = 12 V',165,172,{s:12,c:'#c0392b'});
      phT(x,'I = '+phN(w.I,2)+' A',60,50,{s:13,b:1,c:'#1f4e9e'});
      dots(s=>s<180?[40,240-s]:s<280?[40+(s-180),60]:s<460?[140,60+(s-280)]:[140-(s-460),240],560,w.I1);dots(s=>s<180?[40,240-s]:s<440?[40+(s-180),60]:s<620?[300,60+(s-440)]:[300-(s-620),240],880,w.I2);
    }else{x.beginPath();x.moveTo(40,60);x.lineTo(300,60);x.lineTo(300,240);x.lineTo(40,240);x.stroke();
      res(110,45,60,30,'R₁');res(230,45,60,30,'R₂');
      phT(x,'U₁ = '+phN(w.U1,1)+' V',140,100,{s:13,a:'center',c:'#c0392b'});phT(x,'U₂ = '+phN(w.U2,1)+' V',260,100,{s:13,a:'center',c:'#c0392b'});phT(x,'I = '+phN(w.I,2)+' A überall',170,170,{s:13,a:'center',c:'#1f4e9e'});
      dots(s=>s<180?[40,240-s]:s<440?[40+(s-180),60]:s<620?[300,60+(s-440)]:[300-(s-620),240],880,w.I);}
    phT(x,'Elektronen: − nach +',170,266,{s:11,a:'center',c:'#777'});
    phT(x,par?'parallel':'in Serie',400,60,{s:15,b:1});phT(x,'R₁ = '+R1+' Ω, R₂ = '+R2+' Ω',400,84,{s:13,c:'#555'});phT(x,'Gesamt: I = '+phN(w.I,2)+' A',400,110,{s:13});phT(x,'R = U / I = '+phN(w.R,1)+' Ω',400,132,{s:13,b:1});
    phT(x,par?'R kleiner als der kleinste':'R = R₁ + R₂',400,156,{s:12,c:'#777'});phUm(x,par?'Ströme addieren sich':'Spannungen addieren sich: '+phN(w.U1,1)+' + '+phN(w.U2,1)+' = 12 V',400,176,{s:12,c:'#777'})})}};

/* ---------- Himmelsmechanik 1: Erde überholt Mars (Planetenschleife) ---------- */
ANIM.ueberholen={unter:'Die Erde (innen, schneller) überholt den Mars. Oben: wo der Mars dabei vor den fernen Sternen zu sehen ist. Gleiche Nummern gehören zusammen. Beim Überholen läuft er scheinbar rückwärts.',init(box){
  const {c,x}=animCanvas(box,560,350);c.setAttribute('aria-label','Simulation: Sonne, Erde und Mars auf Kreisbahnen von oben gesehen; ein Pfeil zeigt die Blickrichtung von der Erde zum Mars; im Himmelsstreifen oben wandert der Mars nach links, beim Überholen ein Stück nach rechts zurück und dann wieder nach links');
  const d=animCtl(box);const T0=-0.3;let t=T0,speed=1;const SX=280,SY=315,RE=95,RM=144,B=Math.PI/180;
  animSlider(d,'Tempo',0,3,0.5,speed,v=>v?'Tempo ×'+phN(v,1):'Pause',v=>{speed=v});animBtn(d,'↺ Von vorne',()=>{t=T0});
  /* t in Jahren, 0 = Überholen. Winkel gegen den Uhrzeigersinn (von Norden gesehen), Himmel: Osten links */
  const ort=q=>{const e=90*B+2*Math.PI*q,m=90*B+2*Math.PI*q/1.88,E=[SX+RE*Math.cos(e),SY-RE*Math.sin(e)],M=[SX+RM*Math.cos(m),SY-RM*Math.sin(m)],dx=M[0]-E[0],dy=E[1]-M[1],r=Math.hypot(dx,dy);return{E,M,dx:dx/r,dy:dy/r,w:Math.atan2(dy,dx)/B,h:[280-(Math.atan2(dy,dx)/B-90)*14,84-46*(RM-RE)/r]}};
  const marken=[];for(let k=0;k<9;k++)marken.push(-0.28+k*0.07);
  animLoop(box,dt=>{t=Math.min(0.3,t+dt*speed*0.07);const o=ort(t);x.clearRect(0,0,560,350);
    x.fillStyle='#0b1a3a';x.fillRect(20,14,520,76);for(let i=0;i<70;i++){x.fillStyle='#ffffff99';x.fillRect(26+(i*i*37+i*91)%508,19+(i*i*13+i*29)%66,1.5,1.5)}
    phT(x,'← Osten',26,105,{s:11,c:'#555'});phT(x,'Westen →',534,105,{s:11,a:'right',c:'#555'});phT(x,'Fixsternhimmel, von der Erde aus gesehen',280,105,{s:11,a:'center',c:'#555'});
    x.strokeStyle='#ff8a65';x.lineWidth=2;x.beginPath();for(let q=T0;q<=t;q+=0.004){const h=ort(q).h;q===T0?x.moveTo(h[0],h[1]):x.lineTo(h[0],h[1])}x.stroke();
    x.strokeStyle='#ccc';x.lineWidth=1;[RE,RM].forEach(r=>{x.beginPath();x.arc(SX,SY,r,Math.PI*1.02,-Math.PI*0.02);x.stroke()});
    x.fillStyle='#fdd835';x.beginPath();x.arc(SX,SY,11,0,7);x.fill();phT(x,'Sonne',SX,SY+26,{s:11,a:'center',c:'#777'});
    marken.forEach((q,k)=>{if(q>t)return;const m=ort(q);x.fillStyle='#90caf9';x.beginPath();x.arc(m.E[0],m.E[1],3,0,7);x.fill();x.fillStyle='#ffab91';x.beginPath();x.arc(m.M[0],m.M[1],3,0,7);x.fill();x.beginPath();x.arc(m.h[0],m.h[1],3,0,7);x.fill();
      const a=90*B+2*Math.PI*q,b=90*B+2*Math.PI*q/1.88;phT(x,String(k+1),SX+(RE-11)*Math.cos(a),SY-(RE-11)*Math.sin(a)+4,{s:10,a:'center',c:'#1565c0'});phT(x,String(k+1),SX+(RM+10)*Math.cos(b),SY-(RM+10)*Math.sin(b)+4,{s:10,a:'center',c:'#d84315'});phT(x,String(k+1),m.h[0],m.h[1]-6,{s:10,a:'center',c:'#ffccbc'})});
    x.setLineDash([4,3]);pfeil(x,o.E[0],o.E[1],o.E[0]+o.dx*118,o.E[1]-o.dy*118,'#888',1.5);x.setLineDash([]);
    x.fillStyle='#1e88e5';x.beginPath();x.arc(o.E[0],o.E[1],7,0,7);x.fill();phT(x,'Erde',o.E[0]+(o.E[0]>SX?12:-12),o.E[1]+5,{s:12,b:1,a:o.E[0]>SX?'left':'right',c:'#1565c0',hof:1});
    x.fillStyle='#ff5722';x.beginPath();x.arc(o.M[0],o.M[1],6,0,7);x.fill();phT(x,'Mars',o.M[0]+(o.M[0]>SX?14:-14),o.M[1]+16,{s:12,b:1,a:o.M[0]>SX?'left':'right',c:'#d84315',hof:1});
    x.fillStyle='#ff5722';x.beginPath();x.arc(o.h[0],o.h[1],5.5,0,7);x.fill();
    const rueck=ort(t+0.001).w<ort(t-0.001).w;phT(x,rueck?'Die Erde überholt:':'Mars wandert',20,134,{s:13,b:1,c:rueck?'#c0392b':'#555'});phT(x,rueck?'Mars scheint rückwärts':'nach Osten',20,151,{s:13,c:rueck?'#c0392b':'#555'});if(rueck)phT(x,'zu laufen (nach Westen)',20,168,{s:13,c:'#c0392b'})})}};

/* ---------- Himmelsmechanik 2: Kepler-Ellipse mit Flächensatz ---------- */
ANIM.kepler={unter:'Messstation: Exzentrizität einstellen. Die beiden gefärbten Flächen werden in gleicher Zeit überstrichen. Lies die Geschwindigkeiten im Perihel und Aphel ab.',init(box){
  const {c,x}=animCanvas(box,560,320);c.setAttribute('aria-label','Simulation: Planet auf einer Ellipse um die Sonne im Brennpunkt; Exzentrizität einstellbar; zwei gleich große überstrichene Flächen nahe und fern der Sonne; Geschwindigkeit wird angezeigt');
  const d=animCtl(box);let e=0.6,M=0;const a=120,CX=280,CY=168;const info=animInfo(box);
  const sl=animSlider(d,'Exzentrizität',0,0.8,0.001,e,v=>'e = '+phN(v,Math.abs(v*100-Math.round(v*100))>0.05?3:2)+(v<0.03?' (fast Kreis)':''),v=>{e=v});
  const d2=animCtl(box);[['Erdbahn (e = 0,017)',0.017],['Mars (e = 0,09)',0.09],['Komet (e = 0,8)',0.8]].forEach(q=>animBtn(d2,q[0],()=>sl.set(q[1])));
  const pos=(Mm)=>{let E=Mm;for(let i=0;i<8;i++)E=E-(E-e*Math.sin(E)-Mm)/(1-e*Math.cos(E));const b=a*Math.sqrt(1-e*e);return[CX+a*Math.cos(E),CY-b*Math.sin(E)]};
  animLoop(box,dt=>{M+=dt*0.5;const b=a*Math.sqrt(1-e*e),fx=CX+a*e;x.clearRect(0,0,560,320);
    x.strokeStyle='#bbb';x.lineWidth=1;x.beginPath();x.ellipse(CX,CY,a,b,0,0,7);x.stroke();
    /* Sektoren: Perihel um M=0, Aphel um M=π, je ΔM = 0.5 */
    const sek=(m0,col)=>{x.fillStyle=col;x.beginPath();x.moveTo(fx,CY);for(let k=0;k<=20;k++){const p=pos(m0+k/20*0.5);x.lineTo(p[0],p[1])}x.closePath();x.fill()};
    sek(-0.25,'rgba(255,152,0,0.35)');sek(Math.PI-0.25,'rgba(30,136,229,0.3)');
    x.fillStyle='#fdd835';x.beginPath();x.arc(fx,CY,9,0,7);x.fill();phT(x,'Sonne',fx,CY+24,{s:11,a:'center',c:'#777'});
    x.fillStyle='#ccc';x.beginPath();x.arc(CX-a*e,CY,3,0,7);x.fill();x.fillStyle='#999';x.beginPath();x.arc(CX,CY,2,0,7);x.fill();
    const p=pos(M),p2=pos(M+0.01);const v=Math.hypot(p2[0]-p[0],p2[1]-p[1])/0.01;x.strokeStyle='#999';x.beginPath();x.moveTo(fx,CY);x.lineTo(p[0],p[1]);x.stroke();
    x.fillStyle='#1e88e5';x.beginPath();x.arc(p[0],p[1],6,0,7);x.fill();
    const rP=a*(1-e),rA=a*(1+e),vP=Math.sqrt((1+e)/(1-e)),vA=Math.sqrt((1-e)/(1+e));
    [['Perihel',rP,vP,CX+a+10,'left','#e65100'],['Aphel',rA,vA,CX-a-10,'right','#1565c0']].forEach(q=>{phT(x,q[0],q[3],CY-12,{s:13,b:1,a:q[4],c:q[5]});phT(x,'r = '+phN(q[1]/a,2)+' a',q[3],CY+6,{s:12,a:q[4],c:q[5]});phT(x,'v = '+phN(q[2],2)+' v₀',q[3],CY+22,{s:12,a:q[4],c:q[5]})});
    phT(x,'Gleiche Zeit, gleiche Fläche: nahe der Sonne langer Bogen, fern kurzer Bogen',280,310,{s:12,a:'center',c:'#555'});
    phT(x,'Geschwindigkeit jetzt: '+phN(v/a,2)+' v₀',20,30,{s:13})})}};

/* ---------- Himmelsmechanik 3: Newtons Kanonenberg ---------- */
ANIM.newtonkanone={unter:'Messstation: Abschussgeschwindigkeit einstellen und schießen. Wann trifft die Kugel nicht mehr auf? Wann kommt sie nie zurück?',init(box){
  const {c,x}=animCanvas(box,560,340);c.setAttribute('aria-label','Simulation: Newtons Kanonenberg; Kugel wird waagrecht von einem hohen Berg abgeschossen, Geschwindigkeit einstellbar; Bahn wird gezeichnet: Aufprall, Kreisbahn bei 7,9 km/s, Ellipse, Flucht ab 11,2 km/s');
  const d=animCtl(box);let v=5,bahnen=[],cur=null;const CX=280,CY=200,R=70,R0=R+6,V1=7.9;const info=animInfo(box);const tab=phTab(box,['v in km/s','Ergebnis']);
  animSlider(d,'Abschussgeschwindigkeit',1,13,0.5,v,w=>'v = '+phN(w,1)+' km/s',w=>{v=w});
  const schuss=()=>{cur={x:0,y:-R0,vx:v/V1,vy:0,pts:[],t:0,w:0,st:'fliegt',v}};
  animBtn(d,'Schießen',schuss);animBtn(d,'Bahnen löschen',()=>{bahnen=[];cur=null;tab.clear()});
  animLoop(box,dt=>{
    if(cur&&cur.st==='fliegt'){let h=0.004;for(let s=0;s<dt*2.2;s+=h){const r=Math.hypot(cur.x,cur.y)/R0,w0=Math.atan2(cur.y,cur.x);const ax=-cur.x/R0/(r*r*r),ay=-cur.y/R0/(r*r*r);cur.vx+=ax*h;cur.vy+=ay*h;cur.x+=cur.vx*h*R0;cur.y+=cur.vy*h*R0;cur.t+=h;cur.pts.push([cur.x,cur.y]);
        let dw=Math.atan2(cur.y,cur.x)-w0;if(dw<-3)dw+=2*Math.PI;if(dw>3)dw-=2*Math.PI;cur.w+=dw;const q=Math.hypot(cur.x,cur.y);
        if(q<R&&cur.t>0.05){cur.st='Aufprall';break}if(Math.abs(cur.w)>=2*Math.PI){cur.st='Umlauf';break}if(q>6*R0){cur.st=cur.v>=V1*Math.SQRT2?'Flucht':'weit';break}}
      if(cur.st!=='fliegt'){const txt=cur.st==='Aufprall'?'trifft auf':cur.st==='Flucht'?'kommt nie zurück (Flucht)':cur.st==='weit'?'sehr lange Ellipse, kommt zurück':Math.abs(cur.v-V1)<0.3?'Kreisbahn!':'Ellipse, kommt zurück';bahnen.push(cur);tab.add([phN(cur.v,1),txt]);if(bahnen.length>6)bahnen.shift()}}
    x.clearRect(0,0,560,340);
    /* Erde */
    x.fillStyle='#bbdefb';x.beginPath();x.arc(CX,CY,R,0,7);x.fill();x.fillStyle='#81c784';x.beginPath();x.arc(CX-20,CY+10,22,0,7);x.arc(CX+25,CY-15,16,0,7);x.fill();
    x.fillStyle='#795548';x.beginPath();x.moveTo(CX-34,CY-R+10);x.lineTo(CX-22,CY-R-6);x.lineTo(CX,CY-R-6);x.lineTo(CX+7,CY-R+2);x.fill();
    phFigur(x,CX-13,CY-R-6,18,{c:'#1f4e9e',arm:'vor',dir:1});
    const zeich=(b,col,w)=>{x.strokeStyle=col;x.lineWidth=w;x.beginPath();b.pts.forEach((p,i)=>{i?x.lineTo(CX+p[0],CY+p[1]):x.moveTo(CX+p[0],CY+p[1])});x.stroke()};
    bahnen.forEach(b=>zeich(b,b.st==='Aufprall'?'#c0392b':b.st==='Flucht'?'#6a1b9a':'#2e7d32',1.3));
    if(cur&&cur.st==='fliegt'){zeich(cur,'#1f4e9e',2);x.fillStyle='#1f4e9e';x.beginPath();x.arc(CX+cur.x,CY+cur.y,4,0,7);x.fill()}
    phT(x,'v = '+phN(v,1)+' km/s',20,30,{s:14,b:1});phT(x,'rot: Aufprall · grün: Umlaufbahn · violett: Flucht',20,330,{s:11,c:'#777'});
    phT(x,'Kreisbahn: 7,9 km/s',440,30,{s:12,c:'#2e7d32'});phT(x,'Flucht: 11,2 km/s',440,50,{s:12,c:'#6a1b9a'})})}};

/* ---------- Elektrostatik 1: Elektroskop (Experimentierstation) ---------- */
ANIM.elektroskop={unter:'Experimentierstation: Stab nähern, berühren, dann mit Holzstäbchen, Löffel und Uranerz entladen? Beobachte den Zeiger und die Ladungen im Metall.',init(box){
  const {c,x}=animCanvas(box,560,300);c.setAttribute('aria-label','Simulation: Elektroskop mit Zeiger; ein geladener Stab kann genähert werden, berühren; Holzstäbchen, Metalllöffel in der Hand und ein Stück Uranerz zum Ausprobieren, was entlädt; Ladungsverteilung wird gezeigt');
  const d=animCtl(box);let q=0,stab=0,nah=false,finger=false,kerze=false,holz=false,ang=0,ft=0;const info=animInfo(box);const EX=200,EY=90;
  const meld=t=>{info.textContent=t};
  phWahl(d,[['negativer Stab (−)',()=>{stab=-1}],['positiver Stab (+)',()=>{stab=1}]],0);
  animBtn(d,'Stab nähern',()=>{nah=true;finger=false;kerze=false;meld(q===0?'Ohne Berührung schlägt der Zeiger aus: Influenz. Die Elektronen im Metall werden verschoben, oben und unten entstehen entgegengesetzte Ladungen.':'Der Stab verändert die Verteilung der Ladung im Elektroskop.')});
  animBtn(d,'Stab berühren',()=>{nah=true;q+=stab*2;q=Math.max(-4,Math.min(4,q));meld('Ladung ist übergegangen: Das Elektroskop ist jetzt '+(q<0?'negativ':q>0?'positiv':'neutral')+' geladen.')});
  animBtn(d,'Stab wegnehmen',()=>{nah=false;meld(q===0?'Der Ausschlag verschwindet: Die verschobenen Ladungen gleichen sich wieder aus.':'Der Ausschlag bleibt: Das Elektroskop trägt eigene Ladung.')});
  const d2=animCtl(box);animBtn(d2,'Mit Holzstäbchen berühren',()=>{holz=true;finger=false;kerze=false;ft=0;meld(q===0?'Nichts passiert.':'Nichts passiert: Trockenes Holz ist ein Isolator, die Ladung bleibt am Elektroskop.')});animBtn(d2,'Mit Löffel (in der Hand) berühren',()=>{finger=true;holz=false;ft=0;q=0;meld('Metall leitet: Die Ladung verteilt sich über Löffel und Körper bis zur Erde. Der Zeiger fällt.')});
  animBtn(d2,'Uranerz daneben',()=>{kerze=true;holz=false;ft=0;meld('Die Strahlung des Steins schlägt Elektronen aus den Luftmolekülen: Die Luft leitet ein wenig, das Elektroskop entlädt sich langsam.')});
  animBtn(d2,'Alles zurücksetzen',()=>{q=0;nah=false;finger=false;kerze=false;holz=false;meld('')});
  animLoop(box,dt=>{if(kerze){q=q*Math.exp(-dt*0.8);if(Math.abs(q)<0.05)q=0;ft+=dt;if(ft>3)kerze=false}if(finger||holz){ft+=dt;if(ft>2)finger=holz=false}
    /* Ladung oben (Kugel) und unten (Zeiger) */
    const infl=nah?-stab*2:0;const oben=q/2+infl,unten=q/2-infl;const ziel=Math.min(60,Math.abs(unten)*18);ang+=(ziel-ang)*Math.min(1,dt*6);
    x.clearRect(0,0,560,300);
    /* Gehäuse */
    x.strokeStyle='#999';x.lineWidth=2;x.fillStyle='#f7f7f7';rr(x,EX-70,EY+40,140,150,10);x.fill();x.stroke();
    x.fillStyle='#777';x.fillRect(EX-4,EY+10,8,150);x.beginPath();x.arc(EX,EY,22,0,7);x.fill();
    /* Zeiger */
    x.save();x.translate(EX,EY+110);x.rotate(ang*Math.PI/180);x.fillStyle='#c0392b';x.fillRect(-2,-6,4,66);x.restore();x.fillStyle='#333';x.beginPath();x.arc(EX,EY+110,4,0,7);x.fill();
    /* Ladungszeichen */
    const zeich=(n,cx,cy,sp)=>{const k=Math.min(6,Math.round(Math.abs(n)*1.5));for(let i=0;i<k;i++){phT(x,n<0?'−':'+',cx+(i%2?10:-10),cy+Math.floor(i/2)*sp,{s:16,b:1,a:'center',c:n<0?'#1f4e9e':'#c0392b'})}};
    zeich(oben,EX,EY-30,12);zeich(unten,EX+22,EY+120,16);
    /* Stab */
    if(nah){x.fillStyle=stab<0?'#1f4e9e':'#c0392b';rr(x,EX-10,10,120,16,6);x.fill();for(let i=0;i<5;i++)phT(x,stab<0?'−':'+',EX+5+i*24,23,{s:13,b:1,c:'#fff',a:'center'})}
    if(finger){x.strokeStyle='#90a4ae';x.lineWidth=5;x.beginPath();x.moveTo(EX+38,EY);x.lineTo(EX+90,EY);x.stroke();x.fillStyle='#90a4ae';x.beginPath();x.ellipse(EX+32,EY,12,8,0,0,7);x.fill();x.fillStyle='#ffe0b2';rr(x,EX+84,EY-10,34,20,8);x.fill();phT(x,'Löffel in der Hand',EX+40,EY+26,{s:12,c:'#555'})}
    if(holz){x.strokeStyle='#a1887f';x.lineWidth=6;x.beginPath();x.moveTo(EX+22,EY);x.lineTo(EX+96,EY-8);x.stroke();phT(x,'Holz',EX+100,EY+2,{s:12,c:'#555'})}
    if(kerze){x.fillStyle='#546e4a';x.beginPath();x.moveTo(EX+52,EY+18);x.lineTo(EX+58,EY-2);x.lineTo(EX+76,EY-6);x.lineTo(EX+88,EY+8);x.lineTo(EX+84,EY+20);x.closePath();x.fill();x.strokeStyle='#fbc02d';x.lineWidth=1.5;for(let i=0;i<5;i++){const a=Math.PI*(0.85+i*0.14),r0=26+((ft*40+i*7)%16);x.beginPath();x.moveTo(EX+70+Math.cos(a)*r0,EY+6+Math.sin(a)*r0);x.lineTo(EX+70+Math.cos(a)*(r0+9),EY+6+Math.sin(a)*(r0+9));x.stroke()}phT(x,'Uranerz',EX+70,EY+36,{s:12,a:'center',c:'#555'})}
    phT(x,'Ladung des Elektroskops: '+(q===0?'neutral':q<0?'negativ':'positiv'),330,80,{s:13,b:1});phT(x,'Zeigerausschlag: '+phN(ang,0)+'°',330,104,{s:13});
    phT(x,nah&&q===0?'Influenz: Ladung nur verschoben':nah?'Stab in der Nähe':'',330,128,{s:12,c:'#555'});
    phT(x,'oben: '+(Math.abs(oben)<0.3?'neutral':oben<0?'−':'+')+'   unten: '+(Math.abs(unten)<0.3?'neutral':unten<0?'−':'+'),330,152,{s:12,c:'#555'})})}};

/* ---------- Elektrostatik 2: Coulombkraft (Messstation) ---------- */
ANIM.coulomb={unter:'Messstation: Ladungen und Abstand einstellen, Kraft ablesen. Verdopple den Abstand, verdopple eine Ladung.',init(box){
  const {c,x}=animCanvas(box,560,220);c.setAttribute('aria-label','Simulation: zwei Ladungen mit einstellbarem Betrag und Vorzeichen in einstellbarem Abstand; Kraftpfeile und Kraftbetrag nach dem Coulombschen Gesetz');
  const d=animCtl(box);let Q1=20,Q2=20,r=4;const tab=phTab(box,['Q₁','Q₂','r','F']);
  animSlider(d,'Q₁',-40,40,10,Q1,v=>'Q₁ = '+phN(v,0)+' nC',v=>{Q1=v});animSlider(d,'Q₂',-40,40,10,Q2,v=>'Q₂ = '+phN(v,0)+' nC',v=>{Q2=v});animSlider(d,'Abstand',2,10,1,r,v=>'r = '+phN(v,0)+' cm',v=>{r=v});
  const F=()=>9e9*Q1*Q2*1e-18/Math.pow(r/100,2);
  const d2=animCtl(box);animBtn(d2,'Eintragen',()=>{tab.add([Q1+' nC',Q2+' nC',r+' cm',phN(F()*1000,2)+' mN'])});animBtn(d2,'Tabelle leeren',()=>tab.clear());
  animLoop(box,dt=>{const f=F();x.clearRect(0,0,560,220);const SK=40,cx=280,y=110;const x1=cx-r*SK/2,x2=cx+r*SK/2;
    x.fillStyle='#fff8e1';x.fillRect(60,160,440,22);x.strokeStyle='#999';x.strokeRect(60,160,440,22);for(let i=0;i<=11;i++){const px=60+i*SK;x.beginPath();x.moveTo(px,160);x.lineTo(px,172);x.stroke();phT(x,i+'',px,194,{s:10,a:'center',c:'#777'})}phT(x,'cm',510,194,{s:10,c:'#777'});
    const rad=q=>6+Math.abs(q)/40*10;
    [[x1,Q1],[x2,Q2]].forEach(([px,q])=>{x.fillStyle=q<0?'#1f4e9e':q>0?'#c0392b':'#999';x.beginPath();x.arc(px,y,rad(q),0,7);x.fill();phT(x,q<0?'−':q>0?'+':'0',px,y+5,{s:14,b:1,a:'center',c:'#fff'})});
    const L=Math.min(120,Math.abs(f)*1000*4);if(f!==0){const sgn=f>0?-1:1;/* abstoßend: nach außen */
      const pfeil=(px,dir)=>{x.strokeStyle='#2e7d32';x.lineWidth=3;x.beginPath();x.moveTo(px,y-30);x.lineTo(px+dir*L,y-30);x.stroke();x.fillStyle='#2e7d32';x.beginPath();x.moveTo(px+dir*L,y-30);x.lineTo(px+dir*(L-10),y-36);x.lineTo(px+dir*(L-10),y-24);x.fill()};
      pfeil(x1,sgn);pfeil(x2,-sgn)}
    phT(x,'F = k · Q₁ · Q₂ / r² = '+phN(Math.abs(f)*1000,2)+' mN'+(f>0?' (abstoßend)':f<0?' (anziehend)':''),280,40,{s:14,b:1,a:'center'});
    phT(x,'gleich groß auf beide Ladungen',280,62,{s:11,a:'center',c:'#777'})})}};

/* ---------- Elektrostatik 3: Millikan-Versuch (Messstation) ---------- */
ANIM.millikan={unter:'Messstation: Spannung so einstellen, dass das Tröpfchen schwebt (m = 2,0 · 10⁻¹⁵ kg, d = 5 mm). Dann Q = m·g·d/U berechnen.',init(box){
  const {c,x}=animCanvas(box,560,300);c.setAttribute('aria-label','Simulation: Öltröpfchen zwischen zwei Platten, Spannung einstellbar; das Tröpfchen steigt, sinkt oder schwebt; Ladung in Elementarladungen wird nach dem Eintragen berechnet');
  const d=animCtl(box);let U=100,n=3,y=0,v=0;const m=2e-15,g=9.81,dd=0.005,e=1.6e-19;const tab=phTab(box,['U schwebt','Q = mgd/U','Q / e']);const info=animInfo(box);
  const Us=()=>m*g*dd/(n*e);
  animSlider(d,'Spannung',0,700,1,U,w=>'U = '+phN(w,0)+' V',w=>{U=w});
  const d2=animCtl(box);animBtn(d2,'Neues Tröpfchen',()=>{n=1+Math.floor(Math.random()*5);y=0;v=0;info.textContent='Ein neues Tröpfchen. Finde die Schwebespannung.'});
  animBtn(d2,'Eintragen',()=>{const Q=m*g*dd/U;tab.add([phN(U,0)+' V',Q.toExponential(2).replace('e-','·10⁻').replace('.',',')+' C',phN(Q/e,2)]);const k=Q/e;info.textContent=Math.abs(k-Math.round(k))<0.08?'Q / e ≈ '+Math.round(k)+': ein ganzzahliges Vielfaches der Elementarladung.':'Q / e = '+phN(k,2)+': Das Tröpfchen schwebt noch nicht genau. Spannung nachstellen.'});
  animBtn(d2,'Tabelle leeren',()=>tab.clear());
  animLoop(box,dt=>{const a=(n*e*U/dd-m*g)/m;/* Stokes-Dämpfung */v+=a*dt*0.00002;v*=0.9;y+=v*dt*4000;if(y>60){y=60;v=0}if(y<-60){y=-60;v=0}
    const schwebt=Math.abs(U-Us())/Us()<0.015;x.clearRect(0,0,560,300);
    x.fillStyle='#c0392b';x.fillRect(120,60,320,10);phT(x,'+',110,70,{s:16,b:1});x.fillStyle='#1f4e9e';x.fillRect(120,230,320,10);phT(x,'−',110,242,{s:16,b:1});
    phT(x,'d = 5 mm',450,150,{s:12,c:'#555'});x.strokeStyle='#ddd';for(let i=0;i<7;i++){const px=150+i*45;x.beginPath();x.moveTo(px,75);x.lineTo(px,225);x.stroke()}
    /* Fadenkreuz */
    x.strokeStyle='#bbb';x.setLineDash([4,4]);x.beginPath();x.moveTo(200,150);x.lineTo(360,150);x.stroke();x.setLineDash([]);
    x.fillStyle='#f9a825';x.beginPath();x.arc(280,150-y,7,0,7);x.fill();phT(x,'−',280,154-y,{s:11,b:1,a:'center',c:'#333'});
    const Fg=20,Fe=20*U/Us();x.strokeStyle='#6a1b9a';x.lineWidth=2.5;x.beginPath();x.moveTo(280,150-y);x.lineTo(280,150-y+Fg);x.stroke();phT(x,'F_G',288,150-y+Fg,{s:11,c:'#6a1b9a'});
    x.strokeStyle='#2e7d32';x.beginPath();x.moveTo(280,150-y);x.lineTo(280,150-y-Math.min(60,Fe));x.stroke();phT(x,'F_el',288,150-y-Math.min(60,Fe),{s:11,c:'#2e7d32'});
    phT(x,'U = '+phN(U,0)+' V',30,120,{s:14,b:1});phT(x,schwebt?'schwebt!':U>Us()?'steigt':'sinkt',30,145,{s:14,c:schwebt?'#2e7d32':'#c0392b',b:1});
    phT(x,'Mikroskopbild',280,280,{s:11,a:'center',c:'#777'})})}};

/* ---------- Elektromagnetismus 1: Oersted-Versuch (Experimentierstation) ---------- */
ANIM.oersted={unter:'Experimentierstation: Der Draht steht senkrecht zum Bild (⊙ Strom zu dir, ⊗ von dir weg). Stelle den Strom ein und beobachte die Magnetnadeln. Erdfeld waagrecht 20 µT.',init(box){
  const {c,x}=animCanvas(box,560,340);c.setAttribute('aria-label','Simulation: stromdurchflossener Draht senkrecht zur Bildebene, Magnetnadeln auf Ringen in 2, 4 und 6 cm Abstand; ohne Strom zeigen alle nach Norden, mit Strom drehen sie sich kreisförmig um den Draht, nahe am Draht am stärksten');
  const d=animCtl(box);let I=0,rm=2;const BE=2e-5;const tab=phTab(box,['I','r','B_Leiter','Winkel']);
  animSlider(d,'Strom',-5,5,0.5,I,v=>'I = '+phN(v,1)+' A '+(v>0?'(⊙ zu dir)':v<0?'(⊗ von dir weg)':'(aus)'),v=>{I=v});
  animSlider(d,'Messring',2,6,2,rm,v=>'Nadel ablesen bei r = '+phN(v,0)+' cm',v=>{rm=v});
  const d2=animCtl(box);animBtn(d2,'Eintragen',()=>{const B=2e-7*Math.abs(I)/(rm/100);const a=Math.atan2(B,BE)*180/Math.PI;tab.add([phN(I,1)+' A',rm+' cm',phN(B*1e6,0)+' µT',phN(a,0)+'°'])});animBtn(d2,'Tabelle leeren',()=>tab.clear());
  const SK=25,cx=338,cy=172;const nad=[];[2,4,6].forEach((r,ri)=>{const n=ri===0?6:ri===1?8:10;for(let i=0;i<n;i++){nad.push({r,ph:i/n*2*Math.PI+ri*0.25,nx:0,ny:-1})}});
  animLoop(box,dt=>{x.clearRect(0,0,560,340);
    [2,4,6].forEach(r=>{x.strokeStyle=r===rm?'#f9a825':'#e5e5e5';x.lineWidth=r===rm?2.5:1;x.beginPath();x.arc(cx,cy,r*SK,0,7);x.stroke();phT(x,r+' cm',cx+r*SK*0.71+6,cy+r*SK*0.71+12,{s:10,c:'#999'})});
    pfeil(x,535,70,535,25,'#555',2);phT(x,'N',535,18,{s:12,b:1,a:'center',c:'#555'});
    const k=Math.min(1,8*dt);
    nad.forEach(n=>{const BL=2e-7*I/(n.r/100);let bx=BL*Math.sin(n.ph),by=-BL*Math.cos(n.ph)-BE;const L=Math.hypot(bx,by);bx/=L;by/=L;n.nx+=(bx-n.nx)*k;n.ny+=(by-n.ny)*k;const ll=Math.hypot(n.nx,n.ny)||1;const ux=n.nx/ll,uy=n.ny/ll;
      const px=cx+n.r*SK*Math.cos(n.ph),py=cy+n.r*SK*Math.sin(n.ph),h=11;
      x.fillStyle='#fff';x.strokeStyle='#bbb';x.lineWidth=1;x.beginPath();x.arc(px,py,h+3,0,7);x.fill();x.stroke();
      x.strokeStyle='#c0392b';x.lineWidth=3;x.beginPath();x.moveTo(px,py);x.lineTo(px+ux*h,py+uy*h);x.stroke();x.strokeStyle='#1f4e9e';x.beginPath();x.moveTo(px,py);x.lineTo(px-ux*h,py-uy*h);x.stroke()});
    x.fillStyle='#777';x.beginPath();x.arc(cx,cy,10,0,7);x.fill();x.strokeStyle='#fff';x.lineWidth=2;
    if(I>0){x.fillStyle='#fff';x.beginPath();x.arc(cx,cy,3,0,7);x.fill()}else if(I<0){x.beginPath();x.moveTo(cx-5,cy-5);x.lineTo(cx+5,cy+5);x.moveTo(cx+5,cy-5);x.lineTo(cx-5,cy+5);x.stroke()}
    const BLm=2e-7*Math.abs(I)/(rm/100);
    phT(x,'Draht ⊙/⊗',cx,cy-16,{s:10,a:'center',c:'#777'});
    phT(x,'B = μ₀·I/(2π·r)',14,30,{s:13,b:1});phT(x,'bei r = '+rm+' cm: '+phN(BLm*1e6,0)+' µT',14,52,{s:13,c:'#2e7d32',b:1});phT(x,'Erdfeld: 20 µT nach N',14,72,{s:11,c:'#777'});
    phUm(x,I===0?'Ohne Strom: alle Nadeln nach Norden.':I>0?'Strom zu dir: Feld gegen den Uhrzeigersinn.':'Strom von dir weg: Feld im Uhrzeigersinn.',14,94,{s:11,w:125,c:'#555'});
    phFigur(x,60,318,95,{c:'#6a1b9a',name:'Oersted',arm:I!==0?'hoch':'unten',dir:1,mund:I!==0?'o':'lach'})})}};

/* ---------- Elektromagnetismus 2: Elektromagnet (Messstation, Tom hebt Büroklammern) ---------- */
ANIM.elektromagnet={unter:'Messstation: Tom hebt Büroklammern mit einem Elektromagneten (Spule 10 cm lang). Stelle Strom, Windungszahl und Eisenkern ein, lies B ab und zähle die Klammern.',init(box){
  const {c,x}=animCanvas(box,560,330);c.setAttribute('aria-label','Simulation: Figur hält eine Spule mit oder ohne Eisenkern über Büroklammern; je größer Strom und Windungszahl und mit Eisenkern, desto mehr Klammern hängen an der Spule; die Flussdichte wird angezeigt');
  const d=animCtl(box);let I=0.5,N=500,kern=false;const l=0.1,mu0=4*Math.PI*1e-7;const tab=phTab(box,['I','N','Eisenkern','B']);
  animSlider(d,'Strom',0,2,0.1,I,v=>'I = '+phN(v,1)+' A',v=>{I=v});animSlider(d,'Windungen',100,1000,100,N,v=>'N = '+v,v=>{N=v});
  const d2=animCtl(box);animChk(d2,'Eisenkern (μr = 300)',kern,v=>{kern=v});
  const B0=()=>mu0*I*N/l,Bs=()=>B0()*(kern?300:1),B=()=>Math.min(Bs(),2);
  const fmt=b=>b>=0.1?phN(b,2)+' T':phN(b*1000,1)+' mT';
  animBtn(d2,'Eintragen',()=>{tab.add([phN(I,1)+' A',N+'',kern?'ja':'nein',fmt(B())])});animBtn(d2,'Tabelle leeren',()=>tab.clear());
  let hang=0;
  animLoop(box,dt=>{x.clearRect(0,0,560,330);const b=B();const ziel=Math.min(24,Math.round(b*12));hang+=(ziel-hang)*Math.min(1,4*dt);const nh=Math.round(hang);
    x.fillStyle='#8d6e63';x.fillRect(0,310,560,6);
    phFigur(x,90,310,150,{c:'#1f4e9e',name:'Tom',arm:'vor',dir:1,mund:nh>8?'lach':nh>0?'o':'traurig'});
    const sx=250,sy=120,sw=150,sh=44;
    x.strokeStyle='#555';x.lineWidth=2;x.beginPath();x.moveTo(140,215);x.lineTo(200,215);x.lineTo(sx+sw/2,sy-30);x.lineTo(sx+sw/2,sy);x.stroke();
    if(kern){x.fillStyle='#78909c';x.fillRect(sx-16,sy+8,sw+32,sh-16);phT(x,'Eisenkern',sx+sw+20,sy+sh/2+4,{s:10,c:'#555'})}
    x.strokeStyle='#b5651d';x.lineWidth=3;const wind=Math.max(6,Math.round(N/50));for(let i=0;i<wind;i++){const px=sx+i*(sw/(wind-1));x.beginPath();x.moveTo(px,sy);x.lineTo(px+5,sy+sh);x.stroke()}
    for(let i=0;i<nh;i++){const row=Math.floor(i/12),col=i%12;const px=sx+6+col*12,py=sy+sh+4+row*17;x.strokeStyle='#777';x.lineWidth=1.6;x.beginPath();x.moveTo(px,py+2);x.lineTo(px,py+13);x.moveTo(px+5,py+2);x.lineTo(px+5,py+13);x.arc(px+2.5,py+2,2.5,Math.PI,0);x.stroke()}
    for(let i=0;i<28;i++){const px=215+(i*41)%260,py=292+(i*7)%14;x.strokeStyle='#aaa';x.lineWidth=1.3;x.beginPath();x.moveTo(px,py);x.lineTo(px+9,py+3);x.stroke()}
    phT(x,'B = μr · μ₀ · I · N / l',300,36,{s:13,b:1});phT(x,'= '+fmt(b)+(Bs()>2?'  (Sättigung bei 2 T)':''),300,60,{s:15,b:1,c:'#2e7d32'});
    phT(x,'ohne Kern: '+fmt(B0())+'   N/l = '+N/l+' /m',300,82,{s:11,c:'#777'});phT(x,'Klammern: '+nh,470,36,{s:13,b:1})})}};

/* ---------- Elektromagnetismus 3: Lorentzkraft (Leiterschaukel und Elektron im Feld, Messstation) ---------- */
ANIM.lorentz={unter:'Messstation: Leiterschaukel (du blickst entlang des Drahts) oder Elektron im Magnetfeld. Stelle B, I bzw. v ein, lies Kraft und Bahnradius ab.',init(box){
  const {c,x}=animCanvas(box,560,380);c.setAttribute('aria-label','Simulation mit zwei Ansichten: Leiterschaukel zwischen Nord- und Südpol, die je nach Strom und Feld zur Seite schwingt; Elektron, das im Magnetfeld eine Kreisbahn mit am Raster messbarem Radius beschreibt');
  const dw=animCtl(box);let modus=0,I=3,B=0.5,v=4,Bm=1;const l=0.04,mg=0.002*9.81,me=9.109e-31,e=1.602e-19;
  const d0=animCtl(box),d1=animCtl(box);const tab=phTab(box,['Einstellung','Messwert','Rechnung']);
  const zeig=()=>{d0.style.display=modus===0?'':'none';d1.style.display=modus===1?'':'none'};
  phWahl(dw,[['Leiterschaukel',()=>{modus=0;zeig()}],['Elektron im Feld',()=>{modus=1;zeig()}]],0);
  animSlider(d0,'Strom',-5,5,0.5,I,w=>'I = '+phN(w,1)+' A'+(w>0?' (⊙ zu dir)':w<0?' (⊗ weg)':''),w=>{I=w});animSlider(d0,'Feld',0,1,0.1,B,w=>'B = '+phN(w,1)+' T',w=>{B=w});
  animSlider(d1,'Geschwindigkeit',1,6,0.5,v,w=>'v = '+phN(w,1)+' · 10⁶ m/s',w=>{v=w});animSlider(d1,'Feld',0.5,2,0.1,Bm,w=>'B = '+phN(w,1)+' mT',w=>{Bm=w});
  const dd=animCtl(box);animBtn(dd,'Eintragen',()=>{if(modus===0){const F=B*I*l;tab.add(['B = '+phN(B,1)+' T, I = '+phN(I,1)+' A','Auslenkung '+phN(Math.atan(Math.abs(F)/mg)*180/Math.PI,0)+'°','F = B·I·l = '+phN(Math.abs(F)*1000,0)+' mN'])}else{const r=me*v*1e6/(e*Bm*1e-3);tab.add(['B = '+phN(Bm,1)+' mT, v = '+phN(v,1)+' · 10⁶ m/s','Durchmesser '+phN(2*r*100,1)+' cm','r = m·v/(e·B) = '+phN(r*100,1)+' cm'])}});animBtn(dd,'Tabelle leeren',()=>tab.clear());zeig();
  let th=0,t=0;
  animLoop(box,dt=>{x.clearRect(0,0,560,380);t+=dt;
    if(modus===0){const F=B*I*l;const ziel=Math.atan(F/mg);th+=(ziel-th)*Math.min(1,5*dt);
      x.fillStyle='#c0392b';x.fillRect(170,60,220,36);phT(x,'N',280,86,{s:20,b:1,a:'center',c:'#fff'});x.fillStyle='#1f4e9e';x.fillRect(170,264,220,36);phT(x,'S',280,290,{s:20,b:1,a:'center',c:'#fff'});
      for(let i=0;i<5;i++){const px=190+i*50;pfeil(x,px,104,px,256,'#9e9e9e',1.5)}phT(x,'B',400,185,{s:13,b:1,c:'#777'});
      x.fillStyle='#555';x.fillRect(200,22,160,6);const L=150,wx=280+L*Math.sin(th),wy=28+L*Math.cos(th);
      x.strokeStyle='#8d6e63';x.lineWidth=2;x.beginPath();x.moveTo(280,28);x.lineTo(wx,wy);x.stroke();
      x.fillStyle='#b5651d';x.beginPath();x.arc(wx,wy,10,0,7);x.fill();x.strokeStyle='#fff';x.lineWidth=2;
      if(I>0){x.fillStyle='#fff';x.beginPath();x.arc(wx,wy,3,0,7);x.fill()}else if(I<0){x.beginPath();x.moveTo(wx-5,wy-5);x.lineTo(wx+5,wy+5);x.moveTo(wx+5,wy-5);x.lineTo(wx-5,wy+5);x.stroke()}
      if(Math.abs(F)>1e-6){const LF=Math.min(110,Math.abs(F)*500)*(F>0?1:-1);pfeil(x,wx,wy,wx+LF,wy,'#2e7d32',3);phT(x,'F',wx+LF+(F>0?8:-18),wy+5,{s:13,b:1,c:'#2e7d32'})}
      phT(x,'F = B · I · l = '+phN(Math.abs(F)*1000,0)+' mN',14,330,{s:14,b:1});phT(x,'l = 4 cm, Gewicht der Schaukel 20 mN',14,350,{s:11,c:'#777'});
      phT(x,'UVW: Daumen I (⊙ zu dir), Zeigefinger B (↓), Mittelfinger F (→)',14,372,{s:11,c:'#555'});
      phT(x,'Auslenkung '+phN(Math.abs(th)*180/Math.PI,0)+'°',420,330,{s:13,b:1,c:'#2e7d32'})}
    else{const r=me*v*1e6/(e*Bm*1e-3),SK=25,x0=90,y0=350,rp=r*100*SK;
      x.fillStyle='#f3f6fb';x.fillRect(40,20,500,350);x.strokeStyle='#dde3ee';x.lineWidth=1;for(let i=0;i<=20;i++){const px=40+i*SK;x.beginPath();x.moveTo(px,20);x.lineTo(px,370);x.stroke()}for(let j=0;j<=14;j++){const py=370-j*SK;x.beginPath();x.moveTo(40,py);x.lineTo(540,py);x.stroke()}
      for(let i=0;i<10;i++)for(let j=0;j<7;j++){const px=65+i*50,py=45+j*50;x.strokeStyle='#90a4ae';x.beginPath();x.arc(px,py,4,0,7);x.stroke();x.fillStyle='#90a4ae';x.beginPath();x.arc(px,py,1.3,0,7);x.fill()}
      phT(x,'B ⊙ (aus dem Bild heraus), Raster 1 cm',48,34,{s:10,c:'#607d8b'});
      const cxk=x0,cyk=y0-rp;x.strokeStyle='#f9a825';x.setLineDash([4,4]);x.lineWidth=1.5;x.beginPath();x.arc(cxk,cyk,rp,0,7);x.stroke();x.setLineDash([]);
      const om=(v*1e6)/r;const ph=(t*om*1e-8)%(2*Math.PI);const px=cxk+rp*Math.sin(ph),py=cyk+rp*Math.cos(ph);
      pfeil(x,cxk,cyk,px,py,'#2e7d32',1.5);phT(x,'F',(cxk+px)/2+6,(cyk+py)/2,{s:11,b:1,c:'#2e7d32'});
      x.fillStyle='#1f4e9e';x.beginPath();x.arc(px,py,6,0,7);x.fill();phT(x,'e⁻',px+9,py-6,{s:11,b:1,c:'#1f4e9e'});
      x.strokeStyle='#c0392b';x.lineWidth=1;x.beginPath();x.moveTo(cxk-rp,cyk);x.lineTo(cxk+rp,cyk);x.stroke();phT(x,'d = ?',cxk,cyk-6,{s:11,a:'center',c:'#c0392b'});
      phT(x,'r = m·v/(e·B) = '+phN(r*100,1)+' cm',300,355,{s:13,b:1,c:'#1f4e9e'});phT(x,'Kraft zum Mittelpunkt: Tempo bleibt, Richtung ändert sich',300,372,{s:10,c:'#555'})}})}};

/* ---------- Elektromagnetismus 4: Induktion (bewegter Leiter, Magnet und Spule, Messstation) ---------- */
ANIM.induktion={unter:'Messstation: Ein Leiterstück fährt durch ein Magnetfeld (⊗ ins Bild hinein), das Voltmeter zeigt U = B·l·v. Oder: Magnet in die Spule schieben, nur die Bewegung zählt.',init(box){
  const {c,x}=animCanvas(box,560,300);c.setAttribute('aria-label','Simulation mit zwei Ansichten: Leiterstab, der mit einstellbarer Geschwindigkeit durch ein Magnetfeld fährt, Voltmeter zeigt die Induktionsspannung; Stabmagnet, der in eine Spule geschoben wird, Voltmeter schlägt nur bei Bewegung aus');
  const dw=animCtl(box);let modus=0,v=0.5,B=0.5,l=4,pos=0,dir=1,mp=10,mpAlt=10,auto=false,Uq=0,N=200;const tab=phTab(box,['B','l','v','U']);
  const d0=animCtl(box),d1=animCtl(box);const zeig=()=>{d0.style.display=modus===0?'':'none';d1.style.display=modus===1?'':'none'};
  phWahl(dw,[['Bewegter Leiter',()=>{modus=0;zeig()}],['Magnet und Spule',()=>{modus=1;zeig()}]],0);
  animSlider(d0,'Geschwindigkeit',0,1,0.1,v,w=>'v = '+phN(w,1)+' m/s',w=>{v=w});animSlider(d0,'Feld',0.1,1,0.1,B,w=>'B = '+phN(w,1)+' T',w=>{B=w});animSlider(d0,'Länge im Feld',2,10,1,l,w=>'l = '+phN(w,0)+' cm',w=>{l=w});
  animSlider(d1,'Magnet',0,100,1,mp,w=>'Position '+phN(w,0)+' %',w=>{mp=w;auto=false});animSlider(d1,'Windungen',100,600,100,N,w=>'N = '+w,w=>{N=w});
  const dd=animCtl(box);animBtn(dd,'Eintragen',()=>{if(modus===0)tab.add([phN(B,1)+' T',l+' cm',phN(v*dir,1)+' m/s',phN(B*l/100*v*dir*1000,1)+' mV'])});animBtn(dd,'Hin und her',()=>{auto=!auto});animBtn(dd,'Tabelle leeren',()=>tab.clear());zeig();
  const volt=(px,py,U,Umax,einh)=>{x.fillStyle='#fff';x.strokeStyle='#555';x.lineWidth=1.5;x.beginPath();x.arc(px,py,42,Math.PI,0);x.lineTo(px+42,py+12);x.lineTo(px-42,py+12);x.closePath();x.fill();x.stroke();
    for(let k=-4;k<=4;k++){const a=-Math.PI/2+k*Math.PI/10;x.beginPath();x.moveTo(px+34*Math.cos(a),py+34*Math.sin(a));x.lineTo(px+40*Math.cos(a),py+40*Math.sin(a));x.stroke()}
    const a=-Math.PI/2+Math.max(-1,Math.min(1,U/Umax))*Math.PI*0.4;x.strokeStyle='#c0392b';x.lineWidth=2;x.beginPath();x.moveTo(px,py+8);x.lineTo(px+36*Math.cos(a),py+36*Math.sin(a));x.stroke();phT(x,'V',px,py+8,{s:10,a:'center',c:'#555'});phT(x,phN(U,1)+' '+einh,px,py+30,{s:13,b:1,a:'center'})};
  let t=0;
  animLoop(box,dt=>{x.clearRect(0,0,560,300);t+=dt;
    if(modus===0){pos+=v*dir*dt*120;if(pos>170){pos=170;dir=-1}if(pos<0){pos=0;dir=1}const U=B*l/100*v*dir;
      const fx=150,fy=50,fw=250,fh=200;x.fillStyle='#f3f6fb';x.fillRect(fx,fy,fw,fh);for(let i=0;i<6;i++)for(let j=0;j<5;j++){const px=fx+22+i*42,py=fy+20+j*40;x.strokeStyle='#90a4ae';x.lineWidth=1;x.beginPath();x.arc(px,py,4,0,7);x.stroke();x.beginPath();x.moveTo(px-3,py-3);x.lineTo(px+3,py+3);x.moveTo(px+3,py-3);x.lineTo(px-3,py+3);x.stroke()}
      phT(x,'B ⊗ ins Bild',fx+fw-70,fy-6,{s:10,c:'#607d8b'});
      const lx=fx+40+pos,lh=l*12,ly=fy+fh/2-lh/2;x.strokeStyle='#b5651d';x.lineWidth=6;x.beginPath();x.moveTo(lx,ly);x.lineTo(lx,ly+lh);x.stroke();
      if(v>0){phT(x,dir>0?'+':'−',lx,ly-8,{s:14,b:1,a:'center',c:dir>0?'#c0392b':'#1f4e9e'});phT(x,dir>0?'−':'+',lx,ly+lh+16,{s:14,b:1,a:'center',c:dir>0?'#1f4e9e':'#c0392b'});pfeil(x,lx,ly+lh+30,lx+dir*35,ly+lh+30,'#2e7d32',2);phT(x,'v',lx+dir*40,ly+lh+34,{s:12,b:1,a:dir>0?'left':'right',c:'#2e7d32'})}
      x.strokeStyle='#999';x.lineWidth=1;x.setLineDash([3,3]);x.beginPath();x.moveTo(lx,ly);x.lineTo(80,ly);x.lineTo(80,110);x.moveTo(lx,ly+lh);x.lineTo(80,ly+lh);x.lineTo(80,150);x.stroke();x.setLineDash([]);
      volt(80,130,U*1000,100,'mV');phT(x,'U = B · l · v = '+phN(B,1)+' · '+phN(l/100,2)+' · '+(v*dir<0?'('+phN(v*dir,1)+')':phN(v*dir,1))+' = '+phN(U*1000,1)+' mV',150,280,{s:13,b:1});
      if(v===0)phT(x,'Stillstand: keine Spannung.',fx+fw/2,fy+fh+18,{s:11,a:'center',c:'#c0392b'})}
    else{if(auto){mp=50+45*Math.sin(t*1.5)}const vel=(mp-mpAlt)/Math.max(dt,0.001);mpAlt=mp;const g=Math.exp(-Math.pow((mp-50)/22,2));const Uz=vel*g*N/200*0.02;Uq+=(Uz-Uq)*Math.min(1,10*dt);
      const sx=250,sy=110,sw=150,sh=70;x.strokeStyle='#b5651d';x.lineWidth=3;const wind=Math.round(N/25);for(let i=0;i<wind;i++){const px=sx+i*(sw/(wind-1));x.beginPath();x.moveTo(px,sy);x.lineTo(px+4,sy+sh);x.stroke()}
      const mx=40+mp*3.4;x.fillStyle='#c0392b';x.fillRect(mx,sy+22,60,26);x.fillStyle='#1f4e9e';x.fillRect(mx-60,sy+22,60,26);phT(x,'N',mx+30,sy+41,{s:14,b:1,a:'center',c:'#fff'});phT(x,'S',mx-30,sy+41,{s:14,b:1,a:'center',c:'#fff'});
      x.strokeStyle='#999';x.lineWidth=1;x.beginPath();x.moveTo(sx,sy);x.lineTo(sx-20,sy-30);x.lineTo(130,sy-30);x.lineTo(130,210);x.moveTo(sx+sw,sy);x.lineTo(sx+sw+20,sy-45);x.lineTo(80,sy-45);x.lineTo(80,210);x.stroke();
      volt(105,235,Uq,0.5,'V');phT(x,'Spule mit N = '+N,sx+sw/2,sy+sh+22,{s:11,a:'center',c:'#555'});
      phT(x,Math.abs(Uq)<0.01?'Magnet ruht oder bewegt sich außerhalb: U = 0':'Das Feld in der Spule ändert sich: Spannung!',300,270,{s:12,b:1,a:'center',c:Math.abs(Uq)<0.01?'#c0392b':'#2e7d32'});
      phT(x,'Schnell schieben: großer Ausschlag. Herausziehen: anderes Vorzeichen.',300,290,{s:10,a:'center',c:'#777'})}})}};

/* ---------- Elektromagnetismus 5: Generator (Messstation, T aus dem Diagramm ablesen) ---------- */
ANIM.generator={unter:'Messstation: Eine Spule (A = 0,02 m²) dreht sich im Magnetfeld. Lies T aus dem Diagramm ab, vergleiche mit 1/f, und beobachte, wann U = 0 ist.',init(box){
  const {c,x}=animCanvas(box,560,330);c.setAttribute('aria-label','Simulation: rotierende Spule zwischen Nord- und Südpol, daneben das Spannungs-Zeit-Diagramm als Sinuskurve mit Raster; Drehzahl, Windungszahl und Feld einstellbar; wahlweise Schleifringe oder Kommutator');
  const dw=animCtl(box);let f=1,N=100,B=0.5,komm=false,t=0;const A=0.02;const tab=phTab(box,['f','T','U_s']);
  phWahl(dw,[['Schleifringe (Wechselspannung)',()=>{komm=false}],['Kommutator (Gleichspannung)',()=>{komm=true}]],0);
  const d=animCtl(box);animSlider(d,'Drehzahl',0.5,3,0.25,f,w=>'f = '+phN(w,2)+' Hz ('+phN(w*60,0)+' U/min)',w=>{f=w});animSlider(d,'Windungen',50,500,50,N,w=>'N = '+w,w=>{N=w});animSlider(d,'Feld',0.1,1,0.1,B,w=>'B = '+phN(w,1)+' T',w=>{B=w});
  const Us=()=>N*B*A*2*Math.PI*f;
  const dd=animCtl(box);animBtn(dd,'Eintragen',()=>{tab.add([phN(f,2)+' Hz',phN(1/f,2)+' s',phN(Us(),1)+' V'])});animBtn(dd,'Tabelle leeren',()=>tab.clear());
  animLoop(box,dt=>{t+=dt;x.clearRect(0,0,560,330);const th=2*Math.PI*f*t;let U=Us()*Math.sin(th);if(komm)U=Math.abs(U);
    /* Spule zwischen den Polen, von oben gesehen */
    x.fillStyle='#c0392b';x.fillRect(20,70,36,160);phT(x,'N',38,156,{s:18,b:1,a:'center',c:'#fff'});x.fillStyle='#1f4e9e';x.fillRect(214,70,36,160);phT(x,'S',232,156,{s:18,b:1,a:'center',c:'#fff'});
    for(let j=0;j<4;j++){const py=92+j*38;pfeil(x,60,py,208,py,'#bdbdbd',1.2)}
    const cx=135,cy=150,W=60*Math.sin(th),H=55;x.strokeStyle='#b5651d';x.lineWidth=4;x.beginPath();x.moveTo(cx-W,cy-H);x.lineTo(cx+W,cy-H);x.lineTo(cx+W,cy+H);x.lineTo(cx-W,cy+H);x.closePath();x.stroke();
    x.strokeStyle='#555';x.lineWidth=2;x.beginPath();x.moveTo(cx,cy+H);x.lineTo(cx,cy+H+30);x.stroke();
    const s=Math.sin(th);if(Math.abs(s)>0.15){x.fillStyle='#333';phT(x,s>0?'⊙':'⊗',cx-W,cy-H-8,{s:13,a:'center'});phT(x,s>0?'⊗':'⊙',cx+W,cy-H-8,{s:13,a:'center'})}
    phT(x,Math.abs(s)>0.9?'Fläche ∥ Feld: U maximal':Math.abs(s)<0.15?'Fläche ⊥ Feld: U = 0':'',135,262,{s:11,a:'center',c:Math.abs(s)<0.15?'#c0392b':'#2e7d32',b:1});
    phT(x,'U_s = N·B·A·ω = '+phN(Us(),1)+' V',135,290,{s:12,a:'center',b:1});phT(x,'ω = 2π·f = '+phN(2*Math.PI*f,1)+' 1/s,  T = '+phN(1/f,2)+' s',135,310,{s:11,a:'center',c:'#555'});
    /* Diagramm */
    const gx=300,gy=160,gw=240,gh=110;const ymax=Math.max(5,Math.ceil(Us()/5)*5);x.fillStyle='#fafafa';x.fillRect(gx,gy-gh,gw,2*gh);x.strokeStyle='#e0e0e0';x.lineWidth=1;
    for(let i=0;i<=10;i++){const px=gx+i*gw/10;x.beginPath();x.moveTo(px,gy-gh);x.lineTo(px,gy+gh);x.stroke();if(i%2===0)phT(x,phN(i*0.2,1),px,gy+gh+14,{s:9,a:'center',c:'#777'})}
    for(let k=-2;k<=2;k++){const py=gy-k*gh/2;x.beginPath();x.moveTo(gx,py);x.lineTo(gx+gw,py);x.stroke();phT(x,phN(k*ymax/2,0),gx-4,py+3,{s:9,a:'right',c:'#777'})}
    x.strokeStyle='#333';x.beginPath();x.moveTo(gx,gy);x.lineTo(gx+gw,gy);x.stroke();phT(x,'t in s',gx+gw-30,gy+gh+26,{s:10,c:'#555'});phT(x,'U in V',gx,gy-gh-8,{s:10,c:'#555'});
    x.strokeStyle='#1f4e9e';x.lineWidth=2;x.beginPath();for(let i=0;i<=240;i++){const tt=i/120;let u=Us()*Math.sin(2*Math.PI*f*tt);if(komm)u=Math.abs(u);const px=gx+i,py=gy-u/ymax*gh;i?x.lineTo(px,py):x.moveTo(px,py)}x.stroke();
    const tm=t%2,px=gx+tm*120,py=gy-U/ymax*gh;x.fillStyle='#c0392b';x.beginPath();x.arc(px,py,5,0,7);x.fill();
    phT(x,'U(t) = '+phN(U,1)+' V',gx+gw/2,gy+gh+40,{s:12,b:1,a:'center'});phT(x,komm?'Kommutator: pulsierende Gleichspannung':'Schleifringe: sinusförmige Wechselspannung',gx+gw/2,gy+gh+58,{s:10,a:'center',c:'#777'})})}};

/* ---------- EM-Wellen 1: Wellenrechner (Messstation über das ganze Spektrum) ---------- */
function phSI(v,einh,L){L=L||[['p',1e-12],['n',1e-9],['µ',1e-6],['m',1e-3],['',1],['k',1e3],['M',1e6],['G',1e9],['T',1e12],['P',1e15],['E',1e18],['Z',1e21]];let best=L[0];for(const p of L){if(v>=p[1]*0.999)best=p}const z=v/best[1];return phN(z,z<10?2:z<100?1:0)+' '+best[0]+einh}
function phFarbe(nm){let r=0,g=0,b=0;if(nm<440){r=(440-nm)/60;b=1}else if(nm<490){g=(nm-440)/50;b=1}else if(nm<510){g=1;b=(510-nm)/20}else if(nm<580){r=(nm-510)/70;g=1}else if(nm<645){r=1;g=(645-nm)/65}else{r=1}const f=nm<420?0.3+0.7*(nm-380)/40:nm>700?0.3+0.7*(750-nm)/50:1;return 'rgb('+Math.round(255*Math.max(0,r*f))+','+Math.round(255*Math.max(0,g*f))+','+Math.round(255*Math.max(0,b*f))+')'}
ANIM.spektrum={unter:'Messstation: Frequenz einstellen (jede Stufe eine Zehnerpotenz), Wellenlänge, Photonenenergie und Strahlungsart ablesen. c = 3 · 10⁸ m/s, h = 6,63 · 10⁻³⁴ J·s.',init(box){
  const {c,x}=animCanvas(box,560,300);c.setAttribute('aria-label','Simulation: elektromagnetisches Spektrum als Balken von 10 Hertz bis 10 hoch 21 Hertz mit Bereichen Wechselstrom, Radio, Mikrowellen, Infrarot, sichtbar, UV, Röntgen, Gamma; Marke verschiebbar; darunter Welle und Werte für Wellenlänge und Photonenenergie');
  const d=animCtl(box);let p=8;const tab=phTab(box,['f','λ','E_Photon','Bereich']);
  animSlider(d,'Frequenz',1,21,0.1,p,v=>(Math.abs(v-Math.round(v))<0.05?'f = 10'+phHoch(Math.round(v))+' Hz = ':'f = ')+phSI(Math.pow(10,v),'Hz'),v=>{p=v});
  const BER=[[0,3,'Wechselstrom','#90a4ae','Kraftwerk, 50 Hz','Energieübertragung'],[3,8.5,'Radiowellen','#7e57c2','Elektronen in der Antenne','Rundfunk, Funk'],[8.5,11.5,'Mikrowellen','#5c6bc0','Magnetron, Antennen','Herd, WLAN, Handy, Radar'],[11.5,14.6,'Infrarot','#ef5350','jeder warme Körper','Wärmebild, Fernbedienung'],[14.6,14.875,'sichtbar','#fdd835','Quantensprünge in der Hülle','Sehen, Photosynthese'],[14.875,16.5,'Ultraviolett','#ab47bc','Sonne, Gasentladung','Bräunung, Zellschäden'],[16.5,19.5,'Röntgen','#26a69a','abgebremste Elektronen','Röntgenbild, Therapie'],[19.5,22,'Gamma','#546e7a','Atomkern','Zerfall, Sternexplosionen']];
  const ber=()=>BER.find(b=>p>=b[0]&&p<b[1])||BER[BER.length-1];
  const d2=animCtl(box);animBtn(d2,'Eintragen',()=>{const f=Math.pow(10,p),l=3e8/f,E=6.63e-34*f/1.6e-19;tab.add([phSI(f,'Hz'),phSI(l,'m'),phSI(E,'eV'),ber()[2]])});animBtn(d2,'Tabelle leeren',()=>tab.clear());
  let t=0;
  animLoop(box,dt=>{t+=dt;x.clearRect(0,0,560,300);const f=Math.pow(10,p),l=3e8/f,E=6.63e-34*f/1.6e-19;const X=v=>30+(v-1)/20*500;
    BER.forEach(b=>{const x1=X(Math.max(1,b[0])),x2=X(Math.min(21,b[1]));x.fillStyle=b[3];x.globalAlpha=0.75;x.fillRect(x1,40,x2-x1,26);x.globalAlpha=1;if(b[2]!=='sichtbar')phT(x,b[2],(x1+x2)/2,34,{s:9.5,a:'center',c:'#555'})});
    for(let nm=380;nm<=750;nm+=5){const px=X(Math.log10(3e8/(nm*1e-9)));x.fillStyle=phFarbe(nm);x.fillRect(px-1,40,2.5,26)}
    for(let k=1;k<=21;k+=2){phT(x,'10'+phHoch(k)+(k===21?' Hz':''),X(k),80,{s:10,a:'center',c:'#777'})}
    const mx=X(p);x.fillStyle='#c0392b';x.beginPath();x.moveTo(mx,38);x.lineTo(mx-6,26);x.lineTo(mx+6,26);x.fill();x.fillRect(mx-1,38,2,30);
    const b=ber();phT(x,b[2],mx,100,{s:13,b:1,a:'center',c:'#c0392b'});
    /* Welle */
    const wy=150,per=Math.max(6,Math.min(260,8*Math.pow(10,(14-p)/4)));x.strokeStyle=b[2]==='sichtbar'?phFarbe(l*1e9):'#1f4e9e';x.lineWidth=2.2;x.beginPath();for(let i=0;i<=300;i++){const px=130+i;const py=wy-22*Math.sin((i-t*60)/per*2*Math.PI);i?x.lineTo(px,py):x.moveTo(px,py)}x.stroke();
    phT(x,'λ = c / f = '+phSI(l,'m'),30,200,{s:14,b:1});phT(x,'E = h · f = '+phSI(E,'eV')+(E>10?'  → ionisierend':E>1.5?'  → photochemisch':'  → nur Wärme'),30,224,{s:14,b:1,c:E>10?'#c0392b':E>1.5?'#ef6c00':'#2e7d32'});
    phT(x,'Entstehung: '+b[4],30,252,{s:12,c:'#555'});phT(x,'Verwendung: '+b[5],30,272,{s:12,c:'#555'});
    if(b[2]==='sichtbar'){x.fillStyle=phFarbe(l*1e9);x.fillRect(470,190,60,40);x.strokeStyle='#999';x.strokeRect(470,190,60,40);phT(x,phN(l*1e9,0)+' nm',500,250,{s:11,a:'center',c:'#555'})}})}};

/* ---------- EM-Wellen 2: Gitter (Messstation: b am Lineal ablesen) ---------- */
ANIM.gitter={unter:'Messstation: Laser auf ein Gitter, Schirm mit Lineal. Lies den Abstand b des 1. Maximums von der Mitte ab und berechne λ = a·b/L. Dann Farbe und Gitter ändern.',init(box){
  const {c,x}=animCanvas(box,560,330);c.setAttribute('aria-label','Simulation: Laser links, Gitter in der Mitte, Schirm rechts mit Zentimeterlineal und hellen Punkten der Maxima 0., 1. und 2. Ordnung; Wellenlänge, Linien pro Zentimeter und Schirmabstand einstellbar');
  const d=animCtl(box);let lam=530,nL=500,L=2,zeig=false;const tab=phTab(box,['Linien/cm','L','λ','b₁']);
  animSlider(d,'Wellenlänge',400,700,10,lam,v=>'λ = '+phN(v,0)+' nm',v=>{lam=v});animSlider(d,'Gitter',100,1000,100,nL,v=>v+' Linien pro cm (a = '+phN(10000/v,1)+' µm)',v=>{nL=v});animSlider(d,'Schirmabstand',1,3,0.5,L,v=>'L = '+phN(v,1)+' m',v=>{L=v});
  const d2=animCtl(box);animChk(d2,'b anzeigen',zeig,v=>{zeig=v});animBtn(d2,'Eintragen',()=>{const a=0.01/nL,b=L*Math.tan(Math.asin(lam*1e-9/a));tab.add([nL+'',phN(L,1)+' m',lam+' nm',phN(b*100,1)+' cm'])});animBtn(d2,'Tabelle leeren',()=>tab.clear());
  animLoop(box,dt=>{x.clearRect(0,0,560,330);const a=0.01/nL,col=phFarbe(lam);const SK=6,sx=470,cy=165;
    /* Laser, Gitter, Strahlen */
    x.fillStyle='#555';x.fillRect(20,155,60,20);phT(x,'Laser',50,190,{s:11,a:'center',c:'#555'});x.strokeStyle=col;x.lineWidth=3;x.beginPath();x.moveTo(80,165);x.lineTo(200,165);x.stroke();
    x.fillStyle='#333';x.fillRect(198,95,5,140);for(let i=0;i<14;i++){x.fillStyle='#fff';x.fillRect(198,100+i*10,5,3)}phT(x,'Gitter',200,250,{s:11,a:'center',c:'#555'});phT(x,'L = '+phN(L,1)+' m',335,300,{s:11,a:'center',c:'#555'});x.strokeStyle='#bbb';x.lineWidth=1;x.setLineDash([3,3]);x.beginPath();x.moveTo(203,290);x.lineTo(sx,290);x.stroke();x.setLineDash([]);
    const ord=[];for(let n=-3;n<=3;n++){const s=n*lam*1e-9/a;if(Math.abs(s)<1){const b=L*Math.tan(Math.asin(s));if(Math.abs(b*100*SK)<150)ord.push([n,b])}}
    ord.forEach(([n,b])=>{x.strokeStyle=col;x.globalAlpha=n===0?0.9:0.45;x.lineWidth=n===0?3:1.5;x.beginPath();x.moveTo(203,165);x.lineTo(sx,cy-b*100*SK);x.stroke();x.globalAlpha=1});
    /* Schirm mit Lineal */
    x.fillStyle='#fafafa';x.fillRect(sx,15,70,300);x.strokeStyle='#999';x.strokeRect(sx,15,70,300);
    for(let cm=-25;cm<=25;cm++){const py=cy-cm*SK;x.strokeStyle='#777';x.lineWidth=1;x.beginPath();x.moveTo(sx+50,py);x.lineTo(sx+(cm%5===0?70:60),py);x.stroke();if(cm%5===0&&cm!==0)phT(x,Math.abs(cm)+'',sx+48,py+3,{s:8,a:'right',c:'#777'})}phT(x,'cm',sx+60,10,{s:9,a:'center',c:'#777'});
    ord.forEach(([n,b])=>{const py=cy-b*100*SK;x.fillStyle=col;x.globalAlpha=n===0?1:0.85;x.beginPath();x.arc(sx+25,py,n===0?6:4.5,0,7);x.fill();x.globalAlpha=1;phT(x,n===0?'0':(n>0?'':'')+Math.abs(n)+'.',sx+6,py+3,{s:9,c:'#555'})});
    const b1=L*Math.tan(Math.asin(lam*1e-9/a));
    phT(x,'a = 1 cm : '+nL+' = '+phN(a*1e6,1)+' µm',20,40,{s:12,b:1});
    if(zeig){phT(x,'b₁ = '+phN(b1*100,1)+' cm',20,62,{s:12,b:1,c:'#c0392b'});phT(x,'λ = a·b/L = '+phN(a*b1/L*1e9,0)+' nm',20,84,{s:12,c:'#555'})}else phT(x,'Lies b₁ am Lineal ab.',20,62,{s:12,c:'#c0392b'})})}};

/* ---------- EM-Wellen 3: Polarisation (zwei Filter, LCD-Pixel) ---------- */
ANIM.polarisation={unter:'Zwei Polarisationsfilter: Dreh den zweiten. Durchgelassene Helligkeit I = I₀ · cos²(φ). Beim LCD-Pixel schaltet die Spannung den Flüssigkristall.',init(box){
  const {c,x}=animCanvas(box,560,260);c.setAttribute('aria-label','Simulation: Lichtquelle, erster Polarisationsfilter, zweiter drehbarer Filter, Helligkeit des durchgelassenen Lichts; zweite Ansicht LCD-Pixel mit Flüssigkristall zwischen gekreuzten Filtern, Spannung an oder aus');
  const dw=animCtl(box);let modus=0,phi=0,U=false;const d0=animCtl(box),d1=animCtl(box);const zeig=()=>{d0.style.display=modus===0?'':'none';d1.style.display=modus===1?'':'none'};
  phWahl(dw,[['Zwei Filter',()=>{modus=0;zeig()}],['LCD-Pixel',()=>{modus=1;zeig()}]],0);
  animSlider(d0,'Filter 2',0,180,5,phi,v=>'φ = '+phN(v,0)+'°',v=>{phi=v});animChk(d1,'Spannung am Pixel',U,v=>{U=v});zeig();
  const filter=(px,ang,lab)=>{x.save();x.translate(px,130);x.strokeStyle='#555';x.lineWidth=2;x.beginPath();x.arc(0,0,45,0,7);x.stroke();x.fillStyle='rgba(200,210,230,0.5)';x.fill();x.rotate(ang*Math.PI/180);x.strokeStyle='#777';x.lineWidth=1;for(let k=-4;k<=4;k++){x.beginPath();x.moveTo(k*9,-Math.sqrt(45*45-k*k*81));x.lineTo(k*9,Math.sqrt(45*45-k*k*81));x.stroke()}x.restore();phT(x,lab,px,195,{s:11,a:'center',c:'#555'})};
  const pfeile=(x1,x2,ang,amp,col)=>{for(let px=x1;px<x2;px+=14){const a=ang*Math.PI/180;x.strokeStyle=col;x.lineWidth=1.5;x.beginPath();x.moveTo(px-amp*Math.sin(a),130-amp*Math.cos(a));x.lineTo(px+amp*Math.sin(a),130+amp*Math.cos(a));x.stroke()}};
  animLoop(box,dt=>{x.clearRect(0,0,560,260);
    if(modus===0){const I=Math.pow(Math.cos(phi*Math.PI/180),2);
      x.fillStyle='#f9a825';x.beginPath();x.arc(40,130,18,0,7);x.fill();phT(x,'Lampe',40,195,{s:11,a:'center',c:'#555'});
      for(let k=0;k<6;k++)pfeile(70,150,k*30,14,'#f9a825');phT(x,'unpolarisiert',110,70,{s:10,a:'center',c:'#777'});
      filter(190,0,'Filter 1 (0°)');pfeile(240,330,0,16,'#1f4e9e');phT(x,'polarisiert',285,70,{s:10,a:'center',c:'#777'});
      filter(370,phi,'Filter 2 ('+phN(phi,0)+'°)');if(I>0.02)pfeile(420,500,phi,16*Math.sqrt(I),'#1f4e9e');
      x.fillStyle='#eee';x.fillRect(505,80,40,100);x.fillStyle='rgba(249,168,37,'+I+')';x.fillRect(505,80,40,100);x.strokeStyle='#999';x.strokeRect(505,80,40,100);phT(x,'Schirm',525,195,{s:11,a:'center',c:'#555'});
      phT(x,'I = I₀ · cos²(φ) = '+phN(I*100,0)+' %',280,235,{s:14,b:1,a:'center'});phT(x,phi===90?'gekreuzt: dunkel. Nur Transversalwellen kann man so sperren.':phi===0?'parallel: alles durch':'',280,254,{s:11,a:'center',c:'#c0392b'})}
    else{x.fillStyle='#f9a825';x.fillRect(20,80,30,100);phT(x,'Hintergrund-',35,200,{s:10,a:'center',c:'#555'});phT(x,'licht',35,213,{s:10,a:'center',c:'#555'});
      filter(130,0,'Filter 1');x.fillStyle=U?'#b3e5fc':'#e1bee7';x.fillRect(220,80,110,100);x.strokeStyle='#999';x.strokeRect(220,80,110,100);
      for(let i=0;i<5;i++){const py=95+i*18;x.save();x.translate(275,py);x.rotate(U?0:(i/4)*Math.PI/2);x.strokeStyle='#6a1b9a';x.lineWidth=3;x.beginPath();x.moveTo(-18,0);x.lineTo(18,0);x.stroke();x.restore()}
      phT(x,'Flüssigkristall',275,200,{s:11,a:'center',c:'#555'});phT(x,U?'Spannung an: Moleküle gerichtet, keine Drehung':'U = 0: dreht die Schwingung um 90°',275,218,{s:10,a:'center',c:'#555'});
      filter(420,90,'Filter 2 (90°)');pfeile(160,215,0,16,'#1f4e9e');pfeile(335,375,U?0:90,16,'#1f4e9e');
      x.fillStyle=U?'#222':'#fff59d';x.fillRect(490,80,50,100);x.strokeStyle='#999';x.strokeRect(490,80,50,100);phT(x,U?'Pixel dunkel':'Pixel hell',515,200,{s:11,a:'center',b:1,c:U?'#555':'#f57f17'});
      phT(x,'LCD: gekreuzte Filter, dazwischen ein Dreher, den die Spannung abschaltet.',280,245,{s:11,a:'center',c:'#555'})}})}};

/* ---------- EM-Wellen 4: Planck-Kurve (Messstation: λ_max ablesen) ---------- */
ANIM.planck={unter:'Messstation: Temperatur einstellen, Planck-Kurve beobachten, λ_max am Raster ablesen (Wien: λ_max·T = 2,9·10⁻³ K·m), Leistung pro m² vergleichen (Stefan-Boltzmann).',init(box){
  const {c,x}=animCanvas(box,560,330);c.setAttribute('aria-label','Simulation: Planck-Strahlungskurve, Intensität über der Wellenlänge von 0 bis 3000 Nanometer, sichtbarer Bereich farbig markiert; Temperatur einstellbar; Maximum und abgestrahlte Leistung pro Quadratmeter werden angezeigt');
  const d=animCtl(box);let Tk=5800;const tab=phTab(box,['T','λ_max abgelesen','b/T','P/A']);
  animSlider(d,'Temperatur',1000,12000,100,Tk,v=>'T = '+phN(v,0)+' K',v=>{Tk=v});
  const planck=(l,T)=>{const h=6.626e-34,c0=3e8,k=1.381e-23;return 2*h*c0*c0/Math.pow(l,5)/(Math.exp(h*c0/(l*k*T))-1)};
  const lmax=()=>2.9e-3/Tk;
  const d2=animCtl(box);animBtn(d2,'Eintragen',()=>{const PA=5.67e-8*Math.pow(Tk,4);tab.add([Tk+' K',phN(lmax()*1e9,0)+' nm',phN(lmax()*1e9,0)+' nm',PA>=1e6?phN(PA/1e6,1)+' MW/m²':PA>=1e3?phN(PA/1e3,1)+' kW/m²':phN(PA,0)+' W/m²'])});animBtn(d2,'Tabelle leeren',()=>tab.clear());
  animLoop(box,dt=>{x.clearRect(0,0,560,330);const gx=60,gy=270,gw=460,gh=220,LM=3000;const X=nm=>gx+nm/LM*gw;
    for(let nm=380;nm<=750;nm+=5){x.fillStyle=phFarbe(nm);x.globalAlpha=0.35;x.fillRect(X(nm),gy-gh,X(nm+5)-X(nm)+0.5,gh);x.globalAlpha=1}
    x.strokeStyle='#e0e0e0';x.lineWidth=1;for(let nm=0;nm<=LM;nm+=250){x.beginPath();x.moveTo(X(nm),gy-gh);x.lineTo(X(nm),gy);x.stroke();if(nm%500===0)phT(x,nm+'',X(nm),gy+14,{s:9,a:'center',c:'#777'})}
    for(let k=1;k<=4;k++){const py=gy-k*gh/4;x.beginPath();x.moveTo(gx,py);x.lineTo(gx+gw,py);x.stroke()}
    x.strokeStyle='#333';x.beginPath();x.moveTo(gx,gy);x.lineTo(gx+gw,gy);x.moveTo(gx,gy);x.lineTo(gx,gy-gh);x.stroke();phT(x,'λ in nm',gx+gw,gy+28,{s:10,a:'right',c:'#555'});phT(x,'Intensität',gx+4,gy-gh-6,{s:10,c:'#555'});
    const pk=planck(lmax(),Tk);
    [[Tk,'#c0392b',2.5],[Tk*0.8,'#bbb',1.2]].forEach(([T,col,w])=>{x.strokeStyle=col;x.lineWidth=w;x.beginPath();for(let i=0;i<=230;i++){const nm=Math.max(5,i/230*LM);const v=planck(nm*1e-9,T)/pk;const py=gy-Math.min(1,v)*gh*0.9;i?x.lineTo(X(nm),py):x.moveTo(X(nm),py)}x.stroke()});
    phT(x,'grau: 0,8 · T',gx+gw-4,gy-gh+12,{s:9,a:'right',c:'#999'});
    const lm=lmax()*1e9;x.strokeStyle='#c0392b';x.setLineDash([4,4]);x.beginPath();x.moveTo(X(lm),gy);x.lineTo(X(lm),gy-gh*0.9);x.stroke();x.setLineDash([]);
    phT(x,'λ_max',X(lm)+(lm>2400?-6:6),gy-gh*0.9-4,{s:11,b:1,a:lm>2400?'right':'left',c:'#c0392b'});
    const PA=5.67e-8*Math.pow(Tk,4);const ber=lm<380?'UV':lm<=750?'sichtbar':'Infrarot';
    phT(x,'T = '+Tk+' K',gx+gw-4,gy-gh+34,{s:13,b:1,a:'right'});phT(x,'λ_max = b/T = '+phN(lm,0)+' nm ('+ber+')',gx+gw-4,gy-gh+54,{s:12,a:'right',c:'#c0392b'});
    phT(x,'P/A = σ·T⁴ = '+(PA>=1e6?phN(PA/1e6,1)+' MW/m²':PA>=1e3?phN(PA/1e3,1)+' kW/m²':phN(PA,0)+' W/m²'),gx+gw-4,gy-gh+74,{s:12,a:'right',c:'#2e7d32'});
    /* Farbeindruck */
    const farbe=Tk<3000?'#ff8a50':Tk<4500?'#ffb46b':Tk<6000?'#fff4e0':Tk<8000?'#e8f0ff':'#bcd0ff';x.fillStyle=farbe;x.beginPath();x.arc(gx+gw-30,gy-gh+110,16,0,7);x.fill();x.strokeStyle='#999';x.stroke();phT(x,'Farbeindruck',gx+gw-30,gy-gh+140,{s:9,a:'center',c:'#777'});
    phT(x,Tk<2000?'Tisch, Herdplatte: nur Infrarot':Tk<3500?'Glühfaden: fast alles Infrarot':Tk<7000?'Sonne: Maximum im Sichtbaren':'heißer Stern: Maximum im UV, wirkt bläulich',gx+gw/2,gy+40,{s:11,a:'center',c:'#555'})})}};

/* ---------- Quantenphysik 1: Bohr-Termschema (Messstation: Quantensprung, Photon einstrahlen) ---------- */
ANIM.bohr={unter:'Messstation: Wasserstoffatom nach Bohr. Wähle zwei Niveaus und lass das Elektron springen: Lies ΔE, Wellenlänge und Farbe des Photons ab. Oder strahle ein Photon ein: Wird es geschluckt?',init(box){
  const {c,x}=animCanvas(box,560,340);c.setAttribute('aria-label','Simulation: links ein Wasserstoffatom mit fünf Bohr-Bahnen und einem Elektron, rechts das Termschema mit den Energieniveaus von minus 13,6 Elektronvolt bis 0; beim Quantensprung wird ein Photon ausgesandt oder absorbiert, Energie, Wellenlänge und Farbe werden angezeigt');
  const E=k=>-13.6/(k*k),HC=1240,R=k=>10+3.2*k*k,CX=120,CY=175;
  const dw=animCtl(box);let modus=0,von=5,nach=2,eph=10.2,n=5,anim=null,fly=null,meld='',th=0;
  const d0=animCtl(box),d1=animCtl(box);const tab=phTab(box,['Sprung','ΔE','λ','Bereich']);
  const zeig=()=>{d0.style.display=modus===0?'':'none';d1.style.display=modus===1?'':'none';meld='';fly=null;anim=null;n=modus===0?von:1};
  phWahl(dw,[['Quantensprung',()=>{modus=0;zeig()}],['Photon einstrahlen',()=>{modus=1;zeig()}]],0);
  animSlider(d0,'von',1,5,1,von,v=>'von n = '+v,v=>{von=v;if(!anim)n=von});animSlider(d0,'nach',1,5,1,nach,v=>'nach n = '+v,v=>{nach=v});
  const ber=l=>l<380?'UV':l<=750?'sichtbar':'Infrarot';const serie=k=>k===1?'Lyman':k===2?'Balmer':k===3?'Paschen':'';
  const farbe=l=>l<380?'#7e57c2':l>750?'#8d4e4e':phFarbe(l);
  animBtn(d0,'Springen',()=>{if(von===nach||anim)return;n=von;anim={a:von,b:nach,p:0}});
  animBtn(d0,'Eintragen',()=>{if(von===nach)return;const dE=E(von)-E(nach),l=HC/Math.abs(dE);tab.add([von+' → '+nach+(dE>0?' (Emission)':' (Absorption)'),phN(Math.abs(dE),2)+' eV',phN(l,0)+' nm',ber(l)+(dE>0&&serie(nach)?', '+serie(nach):'')])});
  animBtn(d0,'Tabelle leeren',()=>tab.clear());
  animSlider(d1,'Photonenenergie',1,16,0.1,eph,v=>'E = '+phN(v,1)+' eV',v=>{eph=v});
  animBtn(d1,'Einstrahlen',()=>{if(fly||anim)return;n=1;meld='';fly={p:0,erg:null}});
  zeig();
  const Y=e=>300-(e+13.6)/13.6*230,LX=290,LW=150;
  animLoop(box,dt=>{x.clearRect(0,0,560,340);th+=dt*0.8;
    /* Atom */
    x.fillStyle='#f7f9fc';x.fillRect(0,0,560,340);
    for(let k=1;k<=5;k++){x.strokeStyle='#cfd8dc';x.setLineDash([3,3]);x.lineWidth=1;x.beginPath();x.arc(CX,CY,R(k),0,7);x.stroke();x.setLineDash([]);if(k>1)phT(x,'n='+k,CX+R(k)*0.72+2,CY-R(k)*0.72-2,{s:9,c:'#90a4ae'});else phT(x,'n=1',CX-R(1)-22,CY+3,{s:9,c:'#90a4ae'})}
    x.fillStyle='#c0392b';x.beginPath();x.arc(CX,CY,6,0,7);x.fill();phT(x,'p⁺',CX+8,CY+4,{s:10,b:1,c:'#c0392b'});
    let re=R(n),ph=null,ion=false;
    if(anim){anim.p=Math.min(1,anim.p+dt*1.2);const q=anim.p;re=R(anim.a)+(R(anim.b)-R(anim.a))*q;const dE=E(anim.a)-E(anim.b),l=HC/Math.abs(dE);
      ph={l,q,em:dE>0};if(q>=1){n=anim.b;const em=dE>0;meld=(em?'Emission: ':'Absorption: ')+anim.a+' → '+anim.b+', ΔE = '+phN(Math.abs(dE),2)+' eV, λ = '+phN(l,0)+' nm ('+ber(l)+')';anim=null}}
    if(fly){fly.p=Math.min(1,fly.p+dt*0.9);
      if(fly.p>=1&&!fly.erg){let k=0;for(let j=2;j<=5;j++)if(Math.abs(E(j)-E(1)-eph)<0.12)k=j;
        if(eph>=13.6){fly.erg='ion';meld='Ionisation! Das Elektron ist frei und behält '+phN(eph-13.6,1)+' eV Bewegungsenergie.'}
        else if(k){fly.erg='abs';n=k;meld='Absorbiert: Sprung von n = 1 auf n = '+k+' (ΔE = '+phN(E(k)-E(1),2)+' eV passt genau).'}
        else{fly.erg='durch';meld='Passt zu keinem Sprung ('+phN(eph,1)+' eV): Das Photon geht ungehindert durch.'}fly.q=0}
      if(fly.erg){fly.q=Math.min(1,(fly.q||0)+dt*0.8);if(fly.erg==='ion'){ion=true;re=R(1)+fly.q*120}if(fly.erg==='abs')re=R(1)+(R(n)-R(1))*Math.min(1,fly.q*2);if(fly.q>=1&&fly.erg!=='ion')fly=null;if(fly&&fly.q>=1&&fly.erg==='ion'){fly=null;n=1}}}
    const ex=CX+re*Math.cos(th),ey=CY+re*Math.sin(th);x.fillStyle='#1f4e9e';x.beginPath();x.arc(ex,ey,6,0,7);x.fill();phT(x,'e⁻',ex+8,ey-6,{s:11,b:1,c:'#1f4e9e'});
    const photon=(px,py,col,l)=>{x.strokeStyle=col;x.lineWidth=2.5;x.beginPath();for(let i=0;i<=24;i++){const u=px-24+i*2;const w=py+6*Math.sin(i*0.9);i?x.lineTo(u,w):x.moveTo(u,w)}x.stroke();x.fillStyle=col;x.beginPath();x.arc(px+6,py,4,0,7);x.fill()};
    if(ph){const col=farbe(ph.l);if(ph.em)photon(CX+110+ph.q*140,CY-40,col,ph.l);else photon(10+ph.q*(CX-60-10),CY-40,col,ph.l)}
    if(fly){const col=farbe(HC/eph);if(!fly.erg)photon(10+fly.p*(CX-30-10),CY-20,col);else if(fly.erg==='durch')photon(CX+20+fly.q*230,CY-20,col)}
    /* Termschema */
    x.strokeStyle='#999';x.lineWidth=1;x.beginPath();x.moveTo(LX-10,Y(0)-8);x.lineTo(LX-10,Y(-13.6)+8);x.stroke();
    [[1,304],[2,131],[3,98],[4,86],[5,74]].forEach(([k,ly])=>{const y=Y(E(k));x.strokeStyle=k===n&&!ion?'#1f4e9e':'#555';x.lineWidth=k===n&&!ion?3:1.5;x.beginPath();x.moveTo(LX,y);x.lineTo(LX+LW,y);x.stroke();phT(x,'n = '+k+'   '+phN(E(k),2)+' eV',LX+LW+8,ly+4,{s:10,c:k===n&&!ion?'#1f4e9e':'#555'})});
    x.strokeStyle='#999';x.setLineDash([4,3]);x.beginPath();x.moveTo(LX,Y(0));x.lineTo(LX+LW,Y(0));x.stroke();x.setLineDash([]);phT(x,'n = ∞   0 eV (frei)',LX+LW+8,Y(0)-6,{s:10,c:'#999'});
    phT(x,'Energie',LX-14,Y(0)-14,{s:10,c:'#777'});phT(x,'Eₙ = −13,6 eV / n²',LX+LW/2,Y(0)-26,{s:11,b:1,a:'center',c:'#555'});
    if(!ion){x.fillStyle='#1f4e9e';x.beginPath();x.arc(LX+LW/2,Y(E(n)),5,0,7);x.fill()}
    if(anim||ph){const a=anim?anim.a:von,b=anim?anim.b:nach;const dE=E(a)-E(b);pfeil(x,LX+LW/2+(dE>0?-30:30),Y(E(a)),LX+LW/2+(dE>0?-30:30),Y(E(b)),farbe(HC/Math.abs(dE)),2.5)}
    if(modus===0&&!anim&&von!==nach){const dE=E(von)-E(nach),l=HC/Math.abs(dE);phT(x,'ΔE = '+phN(Math.abs(dE),2)+' eV   λ = 1240 : '+phN(Math.abs(dE),2)+' = '+phN(l,0)+' nm   '+ber(l)+(dE>0&&serie(nach)?', '+serie(nach):''),14,326,{s:11,b:1,c:'#333'})}
    if(modus===0&&von===nach)phT(x,'Wähle zwei verschiedene Niveaus.',14,326,{s:11,c:'#777'});
    if(modus===1)phT(x,'Photon mit '+phN(eph,1)+' eV   (Sprünge von n = 1: 10,2 eV, 12,1 eV, 12,75 eV, 13,06 eV; Ionisation ab 13,6 eV)',14,326,{s:10.5,c:'#555'});
    if(meld)phT(x,meld,14,20,{s:11.5,b:1,c:'#2e7d32'})})}};

/* ---------- Quantenphysik 2: Fotoeffekt (Messstation: E_kin gegen f) ---------- */
ANIM.fotoeffekt={unter:'Messstation: Licht auf eine Metallplatte. Stell Wellenlänge, Helligkeit und Metall ein, beobachte die Elektronen und trag E_kin gegen f ins Diagramm ein. Steigung der Geraden: h.',init(box){
  const {c,x}=animCanvas(box,560,360);c.setAttribute('aria-label','Simulation Fotoeffekt: links eine Lampe, deren Photonen auf eine Metallplatte treffen und je nach Wellenlänge Elektronen herauslösen; rechts das Diagramm Bewegungsenergie gegen Frequenz, in das Messpunkte eingetragen werden');
  const MET=[['Cäsium',2.1,'#e65100'],['Kalium',2.3,'#2e7d32'],['Calcium',2.9,'#1f4e9e'],['Zink',4.3,'#6a1b9a']];
  const dw=animCtl(box);let mi=1,lam=400,hell=2;const pts=[[],[],[],[]];const tab=phTab(box,['Metall','λ','f','E_kin']);
  phWahl(dw,MET.map((m,i)=>[m[0]+' '+phN(m[1],1)+' eV',()=>{mi=i}]),1);
  const d=animCtl(box);animSlider(d,'Wellenlänge',200,800,10,lam,v=>'λ = '+v+' nm ('+(v<380?'UV':v<=750?'sichtbar':'Infrarot')+')',v=>{lam=v});animSlider(d,'Helligkeit',1,5,1,hell,v=>'Helligkeit '+v,v=>{hell=v});
  const HC=1240;const Eph=()=>HC/lam;const f14=()=>3e8/(lam*1e-9)/1e14;const Ek=()=>Math.max(0,Eph()-MET[mi][1]);
  const d2=animCtl(box);animBtn(d2,'Eintragen',()=>{pts[mi].push([f14(),Ek()]);tab.add([MET[mi][0],lam+' nm',phN(f14(),2)+' · 10¹⁴ Hz',Eph()>MET[mi][1]?phN(Ek(),2)+' eV':'0, kein Effekt'])});animBtn(d2,'Alles löschen',()=>{pts.forEach(p=>p.length=0);tab.clear()});
  const ph=[],el=[];let tz=0;
  const gx=330,gy=250,gw=210,gh=230,FM=16,E0=-5,E1=4;const X=f=>gx+f/FM*gw,YE=e=>gy-(e-0)/(E1-E0)*gh+0;const Y0=YE(0);
  animLoop(box,dt=>{x.clearRect(0,0,560,360);
    tz+=dt;if(tz>0.45/hell){tz=0;ph.push({x:36,y:70+Math.random()*150})}
    const col=lam<380?'#7e57c2':lam>750?'#a1887f':phFarbe(lam);const geht=Eph()>MET[mi][1];
    ph.forEach(p=>{p.x+=230*dt;if(p.x>=146){p.x=-99;if(geht)el.push({x:158,y:p.y,v:40+120*Math.sqrt(Ek())})}});for(let i=ph.length-1;i>=0;i--)if(ph[i].x<0)ph.splice(i,1);
    el.forEach(e=>{e.x+=e.v*dt});for(let i=el.length-1;i>=0;i--)if(el[i].x>300)el.splice(i,1);
    /* Lampe, Platte */
    x.fillStyle='#455a64';x.fillRect(14,60,22,170);x.fillStyle=col;x.fillRect(30,60,8,170);phT(x,'Lampe',25,250,{s:10,a:'center',c:'#555'});
    x.fillStyle='#90a4ae';x.fillRect(146,50,12,190);x.fillStyle='#546e7a';x.fillRect(150,50,8,190);phT(x,MET[mi][0],152,258,{s:11,b:1,a:'center',c:'#37474f'});phT(x,'W_A = '+phN(MET[mi][1],1)+' eV',152,272,{s:10,a:'center',c:'#555'});
    ph.forEach(p=>{x.strokeStyle=col;x.lineWidth=2;x.beginPath();for(let i=0;i<=14;i++){const u=p.x-14+i*2;i?x.lineTo(u,p.y+4*Math.sin(i*1.1)):x.moveTo(u,p.y+4*Math.sin(i*1.1))}x.stroke()});
    el.forEach(e=>{x.fillStyle='#1f4e9e';x.beginPath();x.arc(e.x,e.y,4,0,7);x.fill();phT(x,'e⁻',e.x+5,e.y-4,{s:9,c:'#1f4e9e'})});
    phT(x,'E_Photon = 1240 : '+lam+' = '+phN(Eph(),2)+' eV',14,300,{s:12,b:1,c:'#333'});
    if(geht)phT(x,'E_kin = '+phN(Eph(),2)+' − '+phN(MET[mi][1],1)+' = '+phN(Ek(),2)+' eV   (U_Gegen = '+phN(Ek(),2)+' V)',14,320,{s:12,b:1,c:'#2e7d32'});
    else phT(x,'kein Fotoeffekt: E_Photon < W_A   (λ_max = '+phN(HC/MET[mi][1],0)+' nm)',14,320,{s:12,b:1,c:'#c0392b'});
    phT(x,'Helligkeit ändert nur die Zahl der Photonen, nicht ihre Energie.',14,340,{s:10,c:'#777'});
    /* Diagramm */
    x.fillStyle='rgba(255,235,59,.18)';x.fillRect(X(3.85),gy-gh,X(7.9)-X(3.85),gh);phT(x,'sichtbar',X(5.9),gy-gh+12,{s:9,a:'center',c:'#9e9d24'});
    x.strokeStyle='#e0e0e0';x.lineWidth=1;for(let f=2;f<=FM;f+=2){x.beginPath();x.moveTo(X(f),gy-gh);x.lineTo(X(f),gy);x.stroke();phT(x,f+'',X(f),gy+13,{s:9,a:'center',c:'#777'})}
    for(let e=E0;e<=E1;e++){x.beginPath();x.moveTo(gx,YE(e));x.lineTo(gx+gw,YE(e));x.stroke();if(e%1===0)phT(x,e+'',gx-4,YE(e)+3,{s:9,a:'right',c:'#777'})}
    x.strokeStyle='#333';x.lineWidth=1.5;x.beginPath();x.moveTo(gx,Y0);x.lineTo(gx+gw,Y0);x.moveTo(gx,gy-gh);x.lineTo(gx,gy);x.stroke();
    phT(x,'f in 10¹⁴ Hz',gx+gw,gy+26,{s:10,a:'right',c:'#555'});phT(x,'E_kin in eV',gx+4,gy-gh-6,{s:10,c:'#555'});
    MET.forEach((m,i)=>{if(pts[i].length>=2){const h14=0.4144;const fa=m[1]/h14;x.strokeStyle=m[2];x.lineWidth=1.2;x.setLineDash([3,3]);x.beginPath();x.moveTo(gx,YE(-m[1]));x.lineTo(X(fa),Y0);x.stroke();x.setLineDash([]);x.beginPath();x.moveTo(X(fa),Y0);x.lineTo(X(FM),YE(h14*FM-m[1]));x.stroke()}
      pts[i].forEach(p=>{x.fillStyle=m[2];x.beginPath();x.arc(X(p[0]),YE(p[1]),4,0,7);x.fill()})});
    const fc=f14();if(fc<=FM){x.strokeStyle=MET[mi][2];x.lineWidth=1.5;x.beginPath();x.arc(X(fc),YE(Ek()),6,0,7);x.stroke()}
    phT(x,'○ aktuell, ● eingetragen; ab 2 Punkten Gerade',gx,gy+40,{s:9,c:'#777'})})}};

/* ---------- Quantenphysik 3: Doppelspalt mit einzelnen Teilchen (Experimentierstation) ---------- */
ANIM.doppelspalt={unter:'Experimentierstation: Teilchen einzeln durch den Doppelspalt. Jeder Treffer ist ein Punkt. Was zeigt der Schirm nach 1, 100, 2000 Treffern? Schließ einen Spalt oder miss den Weg.',init(box){
  const {c,x}=animCanvas(box,560,340);c.setAttribute('aria-label','Simulation Doppelspalt: Quelle links, Wand mit zwei Spalten, Schirm rechts, auf dem einzelne Treffer als Punkte erscheinen und sich zu einem Streifenmuster häufen; daneben ein Balkendiagramm der Treffer');
  const dw=animCtl(box);let art=0,lam=550,v=3,ein=false,mess=false,lauf=false,hits=[],flug=null,nM=0,nMin=0;
  const dl=animCtl(box),dv=animCtl(box),d=animCtl(box);
  const zeig=()=>{dl.style.display=art===0?'':'none';dv.style.display=art===1?'':'none'};
  phWahl(dw,[['Photon',()=>{art=0;zeig()}],['Elektron',()=>{art=1;zeig()}],['C₆₀-Molekül',()=>{art=2;zeig()}],['Fußball',()=>{art=3;zeig()}]],0);
  animSlider(dl,'Wellenlänge',400,700,10,lam,w=>'λ = '+w+' nm',w=>{lam=w});
  animSlider(dv,'Geschwindigkeit',1,6,0.5,v,w=>'v = '+phN(w,1)+' · 10⁶ m/s, λ = '+phN(6.63e-34/(9.11e-31*w*1e6)*1e12,0)+' pm',w=>{v=w});
  animChk(d,'nur ein Spalt offen',false,b=>{ein=b});animChk(d,'Weg messen: durch welchen Spalt?',false,b=>{mess=b});
  const d2=animCtl(box);animBtn(d2,'1 Teilchen',()=>schuss(1));animBtn(d2,'100 Teilchen',()=>schuss(100));animChk(d2,'Dauerbetrieb',false,b=>{lauf=b});animBtn(d2,'Schirm löschen',()=>{hits=[];nM=0;nMin=0});
  zeig();
  const SP=22,sp=()=>art===0?36*lam/500:art===1?36*3/v:art===2?14:0;
  const dichte=y=>{const s=sp();const g=(u,w)=>Math.exp(-u*u/(2*w*w));if(s===0)return g(y-SP,9)+g(y+SP,9);
    const env=u=>{const a=Math.PI*u/(4*s);return Math.abs(a)<1e-6?1:Math.pow(Math.sin(a)/a,2)};
    if(ein)return env(y-SP);if(mess)return (env(y-SP)+env(y+SP))/2;return Math.pow(Math.cos(Math.PI*y/s),2)*env(y)};
  const zieh=()=>{for(let k=0;k<300;k++){const y=(Math.random()*2-1)*150;if(Math.random()<dichte(y))return y}return 0};
  const treff=y=>{hits.push([y,(Math.random()*2-1)*3]);const s=sp();if(Math.abs(y)<5)nM++;if(s&&Math.abs(Math.abs(y)-s/2)<5)nMin++;if(hits.length>4000)hits.splice(0,1000)};
  const schuss=k=>{if(k===1){if(!flug)flug={y:zieh(),p:0,ob:Math.random()<0.5}}else for(let i=0;i<k;i++)treff(zieh())};
  const WX=160,SX=430,CY=170;
  animLoop(box,dt=>{x.clearRect(0,0,560,340);if(lauf)for(let i=0;i<4;i++)treff(zieh());
    x.fillStyle='#f7f9fc';x.fillRect(0,0,560,340);
    /* Quelle */
    if(art===3){phFigur(x,40,250,70,{c:'#1f4e9e',name:'Tom',arm:'vor',mund:'lach'});x.fillStyle='#fff';x.strokeStyle='#333';x.lineWidth=1.5;x.beginPath();x.arc(70,CY+8,7,0,7);x.fill();x.stroke()}
    else{x.fillStyle='#455a64';x.fillRect(20,CY-18,26,36);x.fillStyle=art===0?phFarbe(lam):'#1f4e9e';x.fillRect(44,CY-6,8,12);phT(x,art===0?'Laser':art===1?'Elektronen':'Ofen',33,CY+36,{s:10,a:'center',c:'#555'})}
    /* Wand mit Spalten */
    x.fillStyle='#37474f';x.fillRect(WX-4,30,8,CY-SP-6-30);x.fillRect(WX-4,CY-SP+6,8,2*SP-12);x.fillRect(WX-4,CY+SP+6,8,310-(CY+SP+6));
    if(ein){x.fillStyle='#c0392b';x.fillRect(WX-4,CY+SP-6,8,12)}
    if(mess){[-1,1].forEach(k=>{x.fillStyle='#fdd835';x.beginPath();x.arc(WX+14,CY+k*SP,6,0,7);x.fill();x.strokeStyle='#f9a825';x.beginPath();x.arc(WX+14,CY+k*SP,9,0,7);x.stroke()});phT(x,'Detektoren',WX+28,CY+SP+4,{s:11,c:'#827717'})}
    phT(x,'Doppelspalt',WX,22,{s:10,a:'center',c:'#555'});
    /* Flug */
    if(flug){flug.p=Math.min(1,flug.p+dt*1.4);const q=flug.p;let px,py;
      if(q<0.5){const u=q*2;px=60+(WX-60)*u;py=CY+(flug.ob?-SP:SP)*u}else{const u=(q-0.5)*2;px=WX+(SX-WX)*u;py=CY+(flug.ob?-SP:SP)+(flug.y-(flug.ob?-SP:SP))*u}
      if(art!==3&&q>=0.5&&!ein&&!mess){x.strokeStyle='rgba(31,78,158,.25)';x.setLineDash([3,4]);x.lineWidth=1;[-1,1].forEach(k=>{x.beginPath();x.moveTo(WX,CY+k*SP);x.lineTo(SX,CY+flug.y);x.stroke()});x.setLineDash([])}
      if(art===3){x.fillStyle='#fff';x.strokeStyle='#333';x.beginPath();x.arc(px,py,7,0,7);x.fill();x.stroke()}else{x.fillStyle=art===0?phFarbe(lam):'#1f4e9e';x.beginPath();x.arc(px,py,4,0,7);x.fill()}
      if(q>=1){treff(flug.y);flug=null}}
    /* Schirm */
    x.fillStyle='#263238';x.fillRect(SX-3,20,10,300);
    hits.forEach(h=>{x.fillStyle=art===0?phFarbe(lam):'#90caf9';x.fillRect(SX-2+h[1],CY+h[0],1.6,1.6)});
    phT(x,'Schirm',SX+2,14,{s:10,a:'center',c:'#555'});
    /* Histogramm */
    const bins=new Array(50).fill(0);hits.forEach(h=>{const b=Math.floor((h[0]+150)/6);if(b>=0&&b<50)bins[b]++});const mx=Math.max(1,...bins);
    bins.forEach((b,i)=>{x.fillStyle='#1f4e9e';x.fillRect(SX+16,CY-150+i*6,b/mx*95,5)});
    phT(x,'Treffer: '+hits.length,SX+16,332,{s:11,b:1,c:'#333'});
    phT(x,'Mitte: '+nM+'   bei ±s/2: '+nMin,SX+16,318,{s:10,c:'#555',hof:1});
    const info=art===0?'Photon, λ = '+lam+' nm':art===1?'Elektron, λ = h/(m·v) = '+phN(6.63e-34/(9.11e-31*v*1e6)*1e12,0)+' pm':art===2?'C₆₀, λ ≈ 3 pm (Wien 1999, Zeilinger und Arndt)':'Fußball, λ ≈ 6 · 10⁻³⁵ m: kein Muster, zwei Häufchen';
    phT(x,info,14,332,{s:11,b:1,c:'#333'});
    phT(x,ein?'Ein Spalt zu: Beugungsbild eines Spalts, keine Streifen.':mess?'Weg bekannt: zwei Häufchen, Interferenz weg.':art===3?'Klassisch: jeder Ball durch einen Spalt.':'Jeder Treffer ein Punkt an zufälligem Ort.',14,318,{s:10,c:'#777'})})}};

/* ---------- Quantenphysik 4: Tunneleffekt (Tom wirft gegen die Wand) ---------- */
ANIM.tunnel={unter:'Tom wirft gegen die Wand: Klassisch kommt jeder Ball zurück. Als Quantenteilchen reicht die Welle in die Wand hinein, und ab und zu erscheint das Teilchen dahinter: Tunneleffekt.',init(box){
  const {c,x}=animCanvas(box,560,300);c.setAttribute('aria-label','Simulation Tunneleffekt: Tom wirft links Bälle gegen eine Wand in der Mitte; klassisch prallen alle ab, als Quantenteilchen kommen einige mit kleiner Wahrscheinlichkeit auf der anderen Seite bei Mia an');
  const dw=animCtl(box);let modus=1,dick=2,W=[],zur=0,durch=0,fang=0;const d=animCtl(box);
  phWahl(dw,[['Klassischer Ball',()=>{modus=0;W=[]}],['Quantenteilchen',()=>{modus=1;W=[]}]],1);
  animSlider(d,'Wanddicke',1,5,1,dick,v=>'Wanddicke '+v,v=>{dick=v});
  const T=()=>modus===0?0:Math.exp(-0.9*dick);
  const wurf=k=>{for(let i=0;i<k;i++)W.push({x:95,t:-i*0.4,dir:1,ok:Math.random()<T(),st:0})};
  animBtn(d,'Werfen',()=>wurf(1));animBtn(d,'10 Würfe',()=>wurf(10));animBtn(d,'Zähler löschen',()=>{zur=0;durch=0});
  const WL=250,GY=250;
  animLoop(box,dt=>{x.clearRect(0,0,560,300);const WB=dick*14,WR=WL+WB;fang=Math.max(0,fang-dt);
    W.forEach(b=>{b.t+=dt;if(b.t<0)return;b.x+=b.dir*170*dt;
      if(b.st===0&&b.x>=WL-6){if(b.ok){b.st=1}else{b.st=2;b.dir=-1}}
      if(b.st===1&&b.x>=WR+6)b.st=3;
      if(b.st===2&&b.x<=95){b.st=9;zur++}if(b.st===3&&b.x>=455){b.st=9;durch++;fang=1.2}});
    W=W.filter(b=>b.st!==9);
    x.fillStyle='#e8f5e9';x.fillRect(0,GY,560,50);x.strokeStyle='#2e7d32';x.lineWidth=2;x.beginPath();x.moveTo(0,GY);x.lineTo(560,GY);x.stroke();
    x.fillStyle='#78909c';x.fillRect(WL,110,WB,GY-110);phT(x,'Wand',WL+WB/2,100,{s:11,a:'center',c:'#555'});
    phFigur(x,60,GY,70,{c:'#1f4e9e',name:'Tom',arm:'vor',mund:'lach'});phFigur(x,490,GY,70,{c:'#c0392b',name:'Mia',arm:fang>0?'hoch':'unten',mund:fang>0?'lach':'o'});
    if(modus===1){/* Welle: links Sinus, in der Wand Abklingen, rechts kleiner Sinus */
      const y0=70,A=18;x.strokeStyle='#1f4e9e';x.lineWidth=2;x.beginPath();for(let u=110;u<=WL;u+=2){const w=y0+A*Math.sin((u-110)*0.25);u===110?x.moveTo(u,w):x.lineTo(u,w)}x.stroke();
      x.strokeStyle='#c0392b';x.beginPath();for(let u=WL;u<=WR;u+=1){const w=y0-A*Math.exp(-(u-WL)/(dick*7))*Math.sin((WL-110)*0.25);u===WL?x.moveTo(u,w):x.lineTo(u,w)}x.stroke();
      const A2=A*Math.sqrt(T());x.strokeStyle='#1f4e9e';x.beginPath();for(let u=WR;u<=440;u+=2){const w=y0+A2*Math.sin((u-WR)*0.25);u===WR?x.moveTo(u,w):x.lineTo(u,w)}x.stroke();
      phT(x,'Welle klingt in der Wand ab',WL+WB+6,36,{s:10,c:'#c0392b'});phT(x,'Amplitude · √T',WR+6,y0+A2+14,{s:9,c:'#1f4e9e'})}
    W.forEach(b=>{if(b.t<0)return;const inW=b.x>WL&&b.x<WR;x.globalAlpha=inW?0.35:1;x.fillStyle=modus===0?'#f9a825':'#1f4e9e';x.beginPath();x.arc(b.x,GY-40,8,0,7);x.fill();x.globalAlpha=1});
    phT(x,modus===0?'Klassisch: Energie reicht nicht über die Wand, jeder Ball kommt zurück (T = 0).':'Durchlasswahrscheinlichkeit T ≈ '+phN(T()*100,T()<0.05?1:0)+' %   (Wanddicke verdoppeln: T wird etwa quadriert)',14,20,{s:11.5,b:1,c:'#333'});
    phT(x,'zurück: '+zur+'   durch: '+durch+(zur+durch?'   gemessen: '+phN(100*durch/(zur+durch),0)+' %':''),14,290,{s:12,b:1,c:'#2e7d32'});
    phT(x,'Kein Loch, kein Graben: Die Wand bleibt ganz, das Teilchen verliert keine Energie.',188,290,{s:10,c:'#777'})})}};

/* ---------- Relativität 1: Lichtuhr (Messstation: Ticks zählen, τ bestimmen) ---------- */
ANIM.lichtuhr={unter:'Messstation: Mias Lichtuhr ruht, Toms Lichtuhr fliegt mit v vorbei. Zähle die Ticks beider Uhren und vergleiche das Verhältnis mit τ = √(1 − v²/c²).',init(box){
  const {c,x}=animCanvas(box,560,345);c.setAttribute('aria-label','Simulation Lichtuhr: links Mias ruhende Lichtuhr, in der ein Lichtblitz zwischen zwei Spiegeln auf und ab läuft; rechts Toms Lichtuhr im vorbeifliegenden Raumschiff, deren Blitz einen schrägen, längeren Weg nimmt; Tick-Zähler beider Uhren und das Dreieck für einen halben Tick');
  const d=animCtl(box);let v=0.6,run=false,tM=0,ziel=0,sx=250;const tab=phTab(box,['v','Mia','Tom','Tom : Mia','τ berechnet']);
  const tau=()=>Math.sqrt(1-v*v);
  animSlider(d,'Geschwindigkeit',0,0.99,0.01,v,w=>'v = '+phN(w,2)+' c   (τ = '+phN(Math.sqrt(1-w*w),3)+')',w=>{v=w});
  const d2=animCtl(box);const sb=animBtn(d2,'▶ 10 Ticks von Mia',()=>{tM=0;ziel=10;run=true;sx=250});animBtn(d2,'↺ Neu',()=>{run=false;tM=0;ziel=0;sx=250});
  animBtn(d2,'Eintragen',()=>{if(tM<1)return;tab.add([phN(v,2)+' c',phN(tM,1),phN(tM*tau(),1),phN(tau(),3),phN(tau(),3)])});animBtn(d2,'Tabelle leeren',()=>tab.clear());
  const D=140,Y0=60;
  const uhr=(px,ph,col)=>{x.fillStyle='#546e7a';x.fillRect(px-26,Y0-6,52,6);x.fillRect(px-26,Y0+D,52,6);const q=ph%1,yy=Y0+(q<0.5?q*2:2-q*2)*D;x.strokeStyle=col;x.lineWidth=1;x.setLineDash([2,3]);x.beginPath();x.moveTo(px,Y0);x.lineTo(px,Y0+D);x.stroke();x.setLineDash([]);x.fillStyle='#fdd835';x.beginPath();x.arc(px,yy,6,0,7);x.fill();x.strokeStyle='#f9a825';x.stroke();return yy};
  animLoop(box,dt=>{x.clearRect(0,0,560,345);
    if(run){tM+=dt*0.8;sx+=dt*0.8*40*v;if(sx>330)sx=250;if(tM>=ziel){tM=ziel;run=false}}
    const tT=tM*tau();
    /* Mia */
    phT(x,'Mia (ruht)',90,30,{s:12,b:1,a:'center',c:'#c0392b'});uhr(90,tM,'#c0392b');phFigur(x,30,Y0+D+6,60,{c:'#c0392b',name:'Mia',mund:'lach'});
    phT(x,'Ticks: '+phN(tM,1),90,Y0+D+40,{s:16,b:1,a:'center',c:'#c0392b'});phT(x,'d = 1,5 m, 1 Tick = 10 ns',90,Y0+D+58,{s:9.5,a:'center',c:'#777'});
    /* Tom */
    x.fillStyle='#e3f2fd';x.strokeStyle='#90caf9';x.lineWidth=2;rr(x,sx-60,Y0-30,120,D+70,14);x.fill();x.stroke();
    phT(x,'Tom im Raumschiff, v = '+phN(v,2)+' c',360,20,{s:12,b:1,a:'center',c:'#1f4e9e'});
    const yy=uhr(sx,tT,'#1f4e9e');phFigur(x,sx-40,Y0+D+6,56,{c:'#1f4e9e',name:'Tom',mund:'lach'});
    if(v>0){pfeil(x,sx+62,Y0+D/2,sx+62+40*v,Y0+D/2,'#1f4e9e',3)}
    /* schräger Lichtweg (nicht maßstäblich) */
    if(v>0&&tM>0){x.strokeStyle='rgba(249,168,37,.6)';x.lineWidth=1.5;x.beginPath();const back=Math.min(2,tT,110*tau()/(40*v));for(let k=0;k<=40;k++){const ph=tT-back+back*k/40;const q=((ph%1)+1)%1,py=Y0+(q<0.5?q*2:2-q*2)*D,pxx=sx-(tT-ph)/tau()*40*v;k?x.lineTo(pxx,py):x.moveTo(pxx,py)}x.stroke()}
    phT(x,'Ticks: '+phN(tT,1),360,Y0+D+62,{s:16,b:1,a:'center',c:'#1f4e9e'});
    /* Dreieck für einen halben Tick */
    const bx=432,by=Y0+D,H=110;const vert=H*tau(),hor=H*v;x.strokeStyle='#555';x.lineWidth=1.5;x.beginPath();x.moveTo(bx,by);x.lineTo(bx+hor,by);x.lineTo(bx+hor,by-vert);x.closePath();x.stroke();
    x.strokeStyle='#f9a825';x.lineWidth=2.5;x.beginPath();x.moveTo(bx,by);x.lineTo(bx+hor,by-vert);x.stroke();
    phT(x,'c·t/2',bx+hor/2-10,by-vert/2-8,{s:10,b:1,a:'right',c:'#f57f17'});phT(x,'v·t/2',bx+hor/2,by+13,{s:10,a:'center',c:'#555'});phT(x,'d',bx+hor+4,by-vert/2+4,{s:10,b:1,c:'#1f4e9e'});
    phT(x,'Dreieck eines halben Ticks (Mias Sicht)',556,by-H-14,{s:9.5,a:'right',c:'#777'});phT(x,'d = c·t′/2 (Toms Sicht)',556,by+28,{s:9.5,a:'right',c:'#1f4e9e'});
    phT(x,'Tom : Mia = '+(tM>0?phN(tT/tM,3):'…')+'      τ = √(1 − v²/c²) = '+phN(tau(),3),14,314,{s:12,b:1,c:'#333'});
    phT(x,'Lichtweg links nicht maßstäblich; das Dreieck rechts schon.',14,334,{s:9.5,c:'#777'})})}};

/* ---------- Relativität 2: Beschleuniger (Messstation: dynamische Masse, nichts überholt das Licht) ---------- */
ANIM.beschleuniger={unter:'Messstation: Ein Teilchen wird mit konstanter Kraft beschleunigt. Stopp die Zeit bis 0,5 c, 0,9 c, 0,99 c und lies m/m₀ ab. Grau: klassische Rechnung, die c überholen würde.',init(box){
  const {c,x}=animCanvas(box,560,320);c.setAttribute('aria-label','Simulation Beschleuniger: Diagramm Geschwindigkeit in Anteilen der Lichtgeschwindigkeit über der Zeit; graue Gerade nach Newton, blaue Kurve nach Einstein, die sich c nähert; Anzeige von Stoppuhr, v/c und Masse m durch m0');
  const d=animCtl(box);let run=false,t=0,k=0.5;const tab=phTab(box,['t','v/c','m/m₀']);
  const sb=animBtn(d,'▶ Antrieb ein',()=>{run=!run;sb.textContent=run?'❚❚ Stopp':'▶ Antrieb ein'});animBtn(d,'↺ Neu',()=>{run=false;t=0;sb.textContent='▶ Antrieb ein'});
  animBtn(d,'Eintragen',()=>{const u=k*t;tab.add([phN(t,1)+' s',phN(u/Math.sqrt(1+u*u),3),phN(Math.sqrt(1+u*u),2)])});animBtn(d,'Tabelle leeren',()=>tab.clear());
  const d2=animCtl(box);animSlider(d2,'Kraft',0.2,1,0.1,k,w=>'Kraft: '+phN(w,1)+' (Einheit: m₀·c pro s)',w=>{k=w});
  const gx=60,gy=250,gw=330,gh=200,TM=12;const X=tt=>gx+tt/TM*gw,Y=q=>gy-q/1.5*gh;
  animLoop(box,dt=>{x.clearRect(0,0,560,320);if(run){t+=dt;if(t>TM){t=TM;run=false;sb.textContent='▶ Antrieb ein'}}
    const u=k*t,vc=u/Math.sqrt(1+u*u),mm=Math.sqrt(1+u*u);
    x.strokeStyle='#e0e0e0';x.lineWidth=1;for(let q=0.25;q<=1.5;q+=0.25){x.beginPath();x.moveTo(gx,Y(q));x.lineTo(gx+gw,Y(q));x.stroke();phT(x,phN(q,2),gx-5,Y(q)+3,{s:9,a:'right',c:'#777'})}
    for(let tt=2;tt<=TM;tt+=2){x.beginPath();x.moveTo(X(tt),gy-gh);x.lineTo(X(tt),gy);x.stroke();phT(x,tt+' s',X(tt),gy+13,{s:9,a:'center',c:'#777'})}
    x.strokeStyle='#c0392b';x.setLineDash([5,4]);x.lineWidth=1.5;x.beginPath();x.moveTo(gx,Y(1));x.lineTo(gx+gw,Y(1));x.stroke();x.setLineDash([]);phT(x,'c',gx+gw+4,Y(1)+4,{s:11,b:1,c:'#c0392b'});
    x.strokeStyle='#333';x.lineWidth=1.5;x.beginPath();x.moveTo(gx,gy);x.lineTo(gx+gw,gy);x.moveTo(gx,gy);x.lineTo(gx,gy-gh);x.stroke();phT(x,'v/c',gx+4,gy-gh-6,{s:10,c:'#555'});
    x.strokeStyle='#bbb';x.lineWidth=1.5;x.beginPath();for(let tt=0;tt<=t;tt+=0.1){const q=Math.min(1.5,k*tt);tt?x.lineTo(X(tt),Y(q)):x.moveTo(X(tt),Y(q))}x.stroke();if(t>0){const lx=X(Math.min(t,1.3/k))+6,ly=Y(Math.min(1.3,k*Math.min(t,1.3/k)))+3;x.font='9.5px system-ui, sans-serif';const tw=x.measureText('Newton: v = a·t').width;x.fillStyle='rgba(255,255,255,.9)';x.fillRect(lx-2,ly-10,tw+4,13);phT(x,'Newton: v = a·t',lx,ly,{s:9.5,c:'#999'})}
    x.strokeStyle='#1f4e9e';x.lineWidth=2.5;x.beginPath();for(let tt=0;tt<=t;tt+=0.1){const uu=k*tt;tt?x.lineTo(X(tt),Y(uu/Math.sqrt(1+uu*uu))):x.moveTo(X(tt),Y(0))}x.stroke();
    x.fillStyle='#1f4e9e';x.beginPath();x.arc(X(t),Y(vc),5,0,7);x.fill();
    /* rechts: Rohr mit Teilchen und Masse-Anzeige */
    x.fillStyle='#eceff1';x.fillRect(410,40,130,30);const px=410+((t*60*vc)%130);x.fillStyle='#1f4e9e';x.beginPath();x.arc(px,55,7+Math.min(14,(mm-1)*4),0,7);x.fill();
    phT(x,'Stoppuhr: '+phN(t,1)+' s',410,100,{s:14,b:1});phT(x,'v = '+phN(vc,3)+' c',410,124,{s:14,b:1,c:'#1f4e9e'});phT(x,'m / m₀ = '+phN(mm,2),410,148,{s:14,b:1,c:'#c0392b'});
    phT(x,'τ = '+phN(1/mm,3),410,168,{s:11,c:'#555'});
    x.fillStyle='#eee';x.fillRect(410,185,130,14);x.fillStyle='#c0392b';x.fillRect(410,185,Math.min(130,(mm-1)/7*130),14);phT(x,'Masse (Balken voll bei 8 m₀)',410,214,{s:9,c:'#777'});
    const hz=vc<0.3?['Bis 0,3 c','fast wie Newton.']:vc<0.9?['Die Kurve biegt ab:','die Masse wächst.']:['Fast c, aber nie c:','m wird unendlich.'];phT(x,hz[0],410,240,{s:10.5,c:'#555'});phT(x,hz[1],410,256,{s:10.5,c:'#555'});
    phT(x,'Antrieb schiebt mit konstanter Kraft; Newton würde c nach '+phN(1/k,1)+' s überholen.',14,300,{s:10,c:'#777'})})}};

/* ---------- Relativität 3: GPS (Messstation: Uhren im Satelliten) ---------- */
ANIM.gps={unter:'Messstation: Die GPS-Uhr geht durch ihre Bewegung nach (SRT) und durch die schwächere Gravitation vor (ART). Stell die Tage ohne Korrektur ein und lies den Positionsfehler ab.',init(box){
  const {c,x}=animCanvas(box,560,320);c.setAttribute('aria-label','Simulation GPS: Erde mit kreisendem Satelliten; zwei Balken zeigen die Gangabweichung der Satellitenuhr durch Bewegung (minus 7 Mikrosekunden pro Tag) und Gravitation (plus 45 Mikrosekunden pro Tag); Anzeige von Summe und Positionsfehler je nach Zahl der Tage');
  const d=animCtl(box);let tage=1,srt=true,art=true,ph=0;const tab=phTab(box,['Tage','Δt der Uhr','Positionsfehler']);
  animSlider(d,'Tage',0,10,0.5,tage,w=>'Tage ohne Korrektur: '+phN(w,1),w=>{tage=w});
  const d2=animCtl(box);animChk(d2,'Bewegung 3,9 km/s (SRT)',true,b=>{srt=b});animChk(d2,'schwächere Gravitation in 20 000 km (ART)',true,b=>{art=b});
  const dtT=()=>(srt?-7:0)+(art?45:0);
  animBtn(d2,'Eintragen',()=>{const dT=dtT()*tage;tab.add([phN(tage,1),(dT>0?'+':'')+phN(dT,0)+' µs',phN(Math.abs(dT)*0.3,1)+' km'])});animBtn(d2,'Tabelle leeren',()=>tab.clear());
  animLoop(box,dt=>{x.clearRect(0,0,560,320);ph+=dt*0.5;
    const ex=130,ey=160;x.fillStyle='#64b5f6';x.beginPath();x.arc(ex,ey,45,0,7);x.fill();x.fillStyle='#81c784';x.beginPath();x.arc(ex-10,ey-10,16,0,7);x.arc(ex+15,ey+12,12,0,7);x.fill();
    x.strokeStyle='#bbb';x.setLineDash([3,4]);x.beginPath();x.arc(ex,ey,110,0,7);x.stroke();x.setLineDash([]);
    const sxx=ex+110*Math.cos(ph),syy=ey+110*Math.sin(ph);x.fillStyle='#455a64';x.fillRect(sxx-7,syy-5,14,10);x.fillStyle='#1f4e9e';x.fillRect(sxx-22,syy-3,12,6);x.fillRect(sxx+10,syy-3,12,6);
    phT(x,'20 000 km, 3,9 km/s',ex,ey+135,{s:10,a:'center',c:'#555'});phT(x,'Erde',ex,ey+4,{s:11,b:1,a:'center',c:'#fff'});
    /* Uhren */
    const uhrZ=(px,py,r,lab,col,dev)=>{x.fillStyle='#fff';x.strokeStyle=col;x.lineWidth=2;x.beginPath();x.arc(px,py,r,0,7);x.fill();x.stroke();const a=ph*2+dev;x.strokeStyle='#333';x.lineWidth=2;x.beginPath();x.moveTo(px,py);x.lineTo(px+r*0.75*Math.cos(a),py+r*0.75*Math.sin(a));x.stroke();phT(x,lab,px,py+r+14,{s:10,a:'center',c:col})};
    uhrZ(sxx,syy-30,12,'',  '#1f4e9e',dtT()*tage*0.02);uhrZ(ex,ey-75,12,'','#c0392b',0);
    /* Balken */
    const bx=300,by=60;phT(x,'Gang der Satellitenuhr pro Tag',bx,by-20,{s:11,b:1});
    const bar=(y,val,lab,col,on)=>{x.fillStyle='#eee';x.fillRect(bx,y,220,16);if(on){const w=Math.abs(val)/50*110;x.fillStyle=col;x.fillRect(val<0?bx+110-w:bx+110,y,w,16)}x.strokeStyle='#999';x.beginPath();x.moveTo(bx+110,y-2);x.lineTo(bx+110,y+18);x.stroke();phT(x,lab+(on?(val>0?'  +':'  ')+val+' µs':'  aus'),bx,y+30,{s:10,c:on?col:'#999'})};
    bar(by,-7,'Bewegung (SRT): geht nach','#1f4e9e',srt);bar(by+50,45,'Gravitation (ART): geht vor','#e65100',art);bar(by+100,dtT(),'zusammen','#333',true);
    const dT=dtT()*tage;phT(x,'nach '+phN(tage,1)+' Tagen: Δt = '+(dT>0?'+':'')+phN(dT,0)+' µs',bx,by+150,{s:12,b:1,c:'#333'});
    phT(x,'Positionsfehler s = c·Δt = '+phN(Math.abs(dT)*0.3,1)+' km',bx,by+172,{s:12,b:1,c:'#c0392b'});
    phT(x,'(3·10⁸ m/s · 38 µs = 11,4 km pro Tag)',bx,by+190,{s:9.5,c:'#777'});
    phT(x,'Die Satellitenuhren werden ab Werk um 38 µs pro Tag langsamer gestellt.',14,308,{s:10,c:'#777'})})}};

/* ---------- Astrophysik 1: Parallaxe (Messstation: Entfernung naher Sterne) ---------- */
ANIM.parallaxe={unter:'Messstation: Die Erde läuft um die Sonne, ein naher Stern verschiebt sich scheinbar vor den fernen Hintergrundsternen. Lies seine Lage im Jänner und im Juli an der Skala ab: α ist die halbe Verschiebung, L = 1/α Parsec.',init(box){
  const {c,x}=animCanvas(box,560,330);c.setAttribute('aria-label','Simulation Parallaxe: links von oben die Erdbahn um die Sonne und ein naher Stern mit Sichtlinien; rechts der Blick durchs Fernrohr, in dem der nahe Stern vor Hintergrundsternen hin und her wandert, mit Skala in Bogensekunden');
  const d=animCtl(box);let L=2,th=Math.PI,run=false;const tab=phTab(box,['L (pc)','Jänner','Juli','α','1/α']);
  animSlider(d,'Entfernung',0.6,10,0.1,L,v=>'Entfernung des Sterns: '+phN(v,1)+' pc  ('+phN(v*3.26,1)+' Lj)',v=>{L=v});
  const d2=animCtl(box);const sb=animBtn(d2,'▶ Ein Jahr',()=>{run=!run;sb.textContent=run?'❚❚ Pause':'▶ Ein Jahr'});animBtn(d2,'Jänner',()=>{run=false;th=Math.PI;sb.textContent='▶ Ein Jahr'});animBtn(d2,'Juli',()=>{run=false;th=0;sb.textContent='▶ Ein Jahr'});
  const pos=()=>-60/L*Math.cos(th);/* Skalenlage in px, 60 px = 1″ */
  animBtn(d2,'Eintragen',()=>{const a=1/L;tab.add([phN(L,1),(a>=0?'+':'')+phN(a,2)+'″','−'+phN(a,2)+'″',phN(a,2)+'″',phN(1/a,1)+' pc'])});animBtn(d2,'Tabelle leeren',()=>tab.clear());
  let z=7;const rnd=()=>(z=(z*16807)%2147483647)/2147483647;const hg=[];for(let i=0;i<40;i++)hg.push([300+rnd()*250,50+rnd()*150,0.6+rnd()*1.4]);
  const SX=135,SY=210,R=45,STY=62;
  animLoop(box,dt=>{x.clearRect(0,0,560,330);if(run){th+=dt*0.5;if(th>Math.PI*3)th-=Math.PI*2}
    const ex=SX+R*Math.cos(th),ey=SY+R*Math.sin(th)*0.35;
    /* links: von oben */
    phT(x,'Von oben: Erdbahn und naher Stern',SX,22,{s:11,b:1,a:'center',c:'#333'});
    x.strokeStyle='#bbb';x.lineWidth=1;x.setLineDash([3,3]);x.beginPath();x.ellipse(SX,SY,R,R*0.35,0,0,7);x.stroke();x.setLineDash([]);
    x.fillStyle='#fdd835';x.beginPath();x.arc(SX,SY,9,0,7);x.fill();phT(x,'Sonne',SX,SY+24,{s:9.5,a:'center',c:'#777'});
    phT(x,'Jänner',SX-R-4,SY+4,{s:9,a:'right',c:'#777'});phT(x,'Juli',SX+R+4,SY+4,{s:9,c:'#777'});
    x.strokeStyle='#90caf9';x.lineWidth=1;x.setLineDash([2,3]);x.beginPath();x.moveTo(SX,SY);x.lineTo(SX,STY);x.stroke();x.setLineDash([]);
    x.strokeStyle='#1f4e9e';x.lineWidth=1.5;x.beginPath();x.moveTo(ex,ey);x.lineTo(SX,STY);x.stroke();
    x.fillStyle='#64b5f6';x.beginPath();x.arc(ex,ey,5,0,7);x.fill();phT(x,'Erde',ex+(Math.cos(th)>0?8:-8),ey-6,{s:9,a:Math.cos(th)>0?'left':'right',c:'#1f4e9e'});
    x.fillStyle='#fdd835';x.beginPath();x.arc(SX,STY,5,0,7);x.fill();x.strokeStyle='#f9a825';x.stroke();phT(x,'naher Stern',SX+10,STY+4,{s:9.5,c:'#555'});
    const ang=Math.atan2(Math.abs(ex-SX),SY-STY)*180/Math.PI;phT(x,'Winkel α (hier riesig gezeichnet)',SX,STY-16,{s:9,a:'center',c:'#999'});
    x.strokeStyle='#c0392b';x.lineWidth=1.5;x.beginPath();x.arc(SX,STY,22,Math.PI/2,Math.PI/2+(ex>SX?-1:1)*Math.atan2(Math.abs(ex-SX),SY-STY),ex>SX);x.stroke();phT(x,'α',SX+(ex>SX?12:-16),STY+34,{s:11,b:1,c:'#c0392b'});
    phT(x,'Je weiter der Stern, desto kleiner α.',SX,SY+52,{s:9.5,a:'center',c:'#777'});phT(x,'Je näher, desto größer: wie der Daumen vor dem Auge.',SX,SY+66,{s:9.5,a:'center',c:'#777'});
    phFigur(x,515,298,40,{c:'#1f4e9e',name:'Tom',arm:'hoch',mund:'o'});
    /* rechts: Fernrohrbild */
    phT(x,'Blick durchs Fernrohr',420,22,{s:11,b:1,a:'center',c:'#333'});
    x.fillStyle='#0d1b3d';rr(x,290,32,260,200,8);x.fill();x.fillStyle='#fff';for(const h of hg){x.globalAlpha=0.5+h[2]*0.25;x.beginPath();x.arc(h[0],h[1],h[2]*0.9,0,7);x.fill()}x.globalAlpha=1;
    /* Skala */
    const sy=205;x.strokeStyle='#cfd8dc';x.lineWidth=1;x.beginPath();x.moveTo(300,sy);x.lineTo(540,sy);x.stroke();for(let k=-4;k<=4;k++){const sx=420+k*30;x.beginPath();x.moveTo(sx,sy-(k%2?4:7));x.lineTo(sx,sy+(k%2?4:7));x.stroke();if(k%2===0)phT(x,(k>0?'+':'')+(k/2)+'″',sx,sy+20,{s:9,a:'center',c:'#cfd8dc'})}
    phT(x,'Skala in Bogensekunden',420,sy-12,{s:8.5,a:'center',c:'#90a4ae'});
    const px=420+pos();x.strokeStyle='rgba(253,216,53,.5)';x.setLineDash([2,3]);x.beginPath();x.moveTo(px,120);x.lineTo(px,sy);x.stroke();x.setLineDash([]);
    x.fillStyle='#fdd835';x.beginPath();x.arc(px,120,6,0,7);x.fill();phT(x,'naher Stern',px,106,{s:9.5,a:'center',c:'#fdd835'});
    const mon=['Juli','Aug','Sep','Okt','Nov','Dez','Jänner','Feb','März','Apr','Mai','Juni'][Math.round(((th%(2*Math.PI))+2*Math.PI)%(2*Math.PI)/(Math.PI/6))%12];
    phT(x,mon,540,48,{s:11,b:1,a:'right',c:'#fff'});phT(x,'Lage: '+(pos()>=0?'+':'−')+phN(Math.abs(pos())/60,2)+'″',540,64,{s:10,a:'right',c:'#cfd8dc'});
    phT(x,'α = halbe Verschiebung Jänner–Juli,  L = 1/α pc.  Gaia misst noch 0,00002″ (bis 160 000 Lj).',14,320,{s:9.5,c:'#777'})})}};

/* ---------- Astrophysik 2: Hertzsprung-Russell-Diagramm (Experimentierstation) ---------- */
ANIM.hrd={unter:'Experimentierstation: Stell Temperatur und Leuchtkraft eines Sterns ein und lies ab, wie groß er sein muss (L = σ·4r²π·T⁴). Oder lass die Sonne ihren Lebensweg durch das Diagramm gehen.',init(box){
  const {c,x}=animCanvas(box,560,360);c.setAttribute('aria-label','Simulation Hertzsprung-Russell-Diagramm: Leuchtkraft über Temperatur, Temperatur nach rechts abnehmend, beide Achsen logarithmisch; Hauptreihe, Riesen, Überriesen, Weiße Zwerge; einstellbarer Stern mit Größenvergleich zur Sonne; Lebensweg der Sonne');
  const d=animCtl(box);let lt=Math.log10(5800),ll=0,mode=0,s=0,run=false,trail=[];const tab=phTab(box,['T','L / L☉','r / r☉','Gruppe']);
  const fmtL=v=>v>=1e4?phN(v/1e3,0)+' 000':v>=100?phN(v,0):v>=1?phN(v,1):v>=0.01?phN(v,3):v.toExponential(0).replace(/e([-+]\d+)/,(m,k)=>' · 10'+phHoch(+k));
  const slT=animSlider(d,'Temperatur',3.4034,4.5934,0.01,lt,v=>'T = '+phN(Math.round(Math.pow(10,v)/50)*50,0)+' K',v=>{lt=v;mode=0});
  const slL=animSlider(d,'Leuchtkraft',-4,6,0.1,ll,v=>'L = '+fmtL(Math.pow(10,v))+' L☉',v=>{ll=v;mode=0});
  const d2=animCtl(box);phWahl(d2,[['Stern einstellen',()=>{mode=0;run=false}],['Weg der Sonne',()=>{mode=1;s=0;run=true;trail=[]}]],0);
  animBtn(d2,'Eintragen',()=>{const T=Math.pow(10,lt),Lq=Math.pow(10,ll),r=rad(T,Lq);tab.add([phN(Math.round(T/50)*50,0)+' K',fmtL(Lq),r>=10?phN(r,0):phN(r,2),grp(T,Lq)])});animBtn(d2,'Tabelle leeren',()=>tab.clear());
  const rad=(T,Lq)=>Math.sqrt(Lq)*Math.pow(5800/T,2);
  const grp=(T,Lq)=>{const r=rad(T,Lq);if(r<0.05)return 'Weißer Zwerg';if(r>100)return 'Überriese';if(r>8)return T<6000?'Roter Riese':'Riese';const ms=7*(Math.log10(T)-3.76);return Math.abs(Math.log10(Lq)-ms)<1.3?'Hauptreihe':Math.log10(Lq)>ms?'Riese':'Zwerg'};
  const col=T=>T>20000?'#7d9bff':T>10000?'#a9bcff':T>7500?'#dfe6ff':T>6000?'#fff3cf':T>5000?'#ffd447':T>3800?'#ff9b38':'#e5512d';
  const gx=58,gy=30,gw=350,gh=270;const X=T=>gx+(4.6-Math.log10(T))/1.2*gw,Y=Lq=>gy+(6-Math.log10(Lq))/10*gh;
  let z=11;const rnd=()=>(z=(z*16807)%2147483647)/2147483647;const st=[];
  for(let i=0;i<60;i++){const a=3.48+rnd()*1.07;st.push([a,7*(a-3.76)+(rnd()-0.5)*0.7,1.6])}
  for(let i=0;i<14;i++)st.push([3.52+rnd()*0.2,1.5+rnd()*2,2.4]);for(let i=0;i<8;i++)st.push([3.5+rnd()*1,4.5+rnd()*1.1,3]);for(let i=0;i<10;i++)st.push([3.9+rnd()*0.6,-4+rnd()*2.2,1.4]);
  const weg=[[5800,1,'Hauptreihe: 10 Milliarden Jahre Wasserstoffbrennen',2],[3500,2000,'Roter Riese: kühler, aber riesig (bis zur Erdbahn)',3],[30000,300,'Hülle abgestoßen: Planetarischer Nebel, der heiße Kern wird sichtbar',2],[12000,0.001,'Weißer Zwerg: so groß wie die Erde, strahlt wenig',3],[6500,0.00015,'… und kühlt über Milliarden Jahre aus',3]];
  animLoop(box,dt=>{x.clearRect(0,0,560,360);
    let T=Math.pow(10,lt),Lq=Math.pow(10,ll),txt='';
    if(mode===1){if(run)s+=dt;let acc=0,k=0;for(;k<weg.length;k++){const dur=weg[k][3];if(s<acc+dur)break;acc+=dur}
      if(k>=weg.length){k=weg.length-1;T=weg[k][0];Lq=weg[k][1];txt=weg[k][2];run=false}
      else{const f=(s-acc)/weg[k][3],a=weg[Math.max(0,k-1)],b=weg[k];const g=k===0?1:f;T=Math.pow(10,Math.log10(a[0])+(Math.log10(b[0])-Math.log10(a[0]))*g);Lq=Math.pow(10,Math.log10(a[1])+(Math.log10(b[1])-Math.log10(a[1]))*g);txt=b[2]}
      if(!trail.length||Math.hypot(X(T)-trail[trail.length-1][0],Y(Lq)-trail[trail.length-1][1])>2)trail.push([X(T),Y(Lq)])}
    /* Raster und Achsen */
    x.strokeStyle='#eee';x.lineWidth=1;for(const t of [40000,20000,10000,5000,2500]){x.beginPath();x.moveTo(X(t),gy);x.lineTo(X(t),gy+gh);x.stroke();phT(x,t>=10000?(t/1000)+' 000':t+'',X(t),gy+gh+14,{s:9,a:'center',c:'#777'})}
    for(let e=-4;e<=6;e+=2){const Lq2=Math.pow(10,e);x.beginPath();x.moveTo(gx,Y(Lq2));x.lineTo(gx+gw,Y(Lq2));x.stroke();phT(x,e===0?'1':'10'+String(e).replace('-','⁻').replace(/\d/g,m=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[m]),gx-5,Y(Lq2)+3,{s:9,a:'right',c:'#777'})}
    x.strokeStyle='#333';x.lineWidth=1.5;x.strokeRect(gx,gy,gw,gh);
    phT(x,'Temperatur T in K (nach rechts kühler)',gx+gw/2,gy+gh+28,{s:10,a:'center',c:'#555'});phT(x,'L / L☉',gx-6,gy-10,{s:10,c:'#555'});
    for(const q of st){const Tq=Math.pow(10,q[0]);x.fillStyle=col(Tq);x.beginPath();x.arc(gx+(4.6-q[0])/1.2*gw,gy+(6-q[1])/10*gh,q[2],0,7);x.fill()}
    phT(x,'Hauptreihe',X(15000)+10,Y(2000)-4,{s:10,b:1,c:'#555'});phT(x,'Rote Riesen',X(4200),Y(1500)-16,{s:10,b:1,a:'center',c:'#c0392b'});phT(x,'Überriesen',X(8000),Y(1e5)-10,{s:10,b:1,a:'center',c:'#555'});phT(x,'Weiße Zwerge',X(20000)-4,Y(1e-3)+22,{s:10,b:1,c:'#555'});
    /* Sonne und eingestellter Stern */
    x.fillStyle='#f9a825';x.beginPath();x.arc(X(5800),Y(1),4,0,7);x.fill();phT(x,'Sonne',X(5800)+7,Y(1)+12,{s:9,c:'#f57f17'});
    if(trail.length>1){x.strokeStyle='rgba(192,57,43,.7)';x.lineWidth=2;x.setLineDash([4,3]);x.beginPath();trail.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.stroke();x.setLineDash([])}
    const r=rad(T,Lq);x.fillStyle=col(T);x.strokeStyle='#c0392b';x.lineWidth=2;x.beginPath();x.arc(X(T),Y(Lq),7,0,7);x.fill();x.stroke();
    /* rechts: Größenvergleich */
    const bx=425;phT(x,'Größenvergleich',bx+65,46,{s:10.5,b:1,a:'center',c:'#333'});
    const rs=Math.min(40,Math.max(1.5,10*r));x.fillStyle='#fdd835';x.beginPath();x.arc(bx+22,110,10,0,7);x.fill();phT(x,'Sonne',bx+22,134,{s:9,a:'center',c:'#777'});
    x.fillStyle=col(T);x.strokeStyle='#999';x.lineWidth=1;x.beginPath();x.arc(bx+88,110,rs,0,7);x.fill();x.stroke();phT(x,r>40?'Stern (gekappt)':'Stern',bx+88,110+Math.max(rs,10)+14,{s:9,a:'center',c:'#777'});
    phT(x,'T = '+phN(Math.round(T/50)*50,0)+' K',bx,200,{s:11,b:1,c:col(T)==='#fff3cf'?'#c9a400':'#333'});phT(x,'L = '+fmtL(Lq)+' L☉',bx,218,{s:11,b:1});phT(x,'r = '+(r>=10?phN(r,0):phN(r,2))+' r☉',bx,236,{s:12,b:1,c:'#c0392b'});phT(x,grp(T,Lq),bx,254,{s:11,b:1,c:'#1f4e9e'});
    phT(x,'r = √L · (5800 K / T)²',bx,278,{s:9.5,c:'#777'});phT(x,'(aus L = σ·4r²π·T⁴, Sonne = 1)',bx,292,{s:9,c:'#777'});
    if(mode===1){x.fillStyle='rgba(255,255,255,.9)';x.fillRect(gx+2,gy+2,gw-4,20);phT(x,txt,gx+8,gy+16,{s:10,b:1,c:'#c0392b'})}
    phT(x,mode===1?'Lebensweg der Sonne (gestrichelt): Hauptreihe → Roter Riese → Planetarischer Nebel → Weißer Zwerg.':'Gleiche Temperatur übereinander: Der leuchtkräftigere Stern muss größer sein.',14,346,{s:9.5,c:'#777'})})}};

/* ---------- Grundlagen: Skalen ablesen (Lineal, Zeigerwaage) ---------- */
ANIM.messen={unter:'Messstation: Lies den Wert an der Skala ab, stell deine Ablesung am Regler ein und trag sie ein. Die letzte Stelle ist geschätzt.',init(box){
  const {c,x}=animCanvas(box,560,270);c.setAttribute('aria-label','Simulation: Ein Stift liegt auf einem Lineal mit Millimeterteilung, oder eine Zeigerwaage zeigt die Masse eines Pakets. Deine Ablesung wird mit dem tatsächlichen Wert verglichen.');
  const d=animCtl(box);let mode=0,wahr=0,n=0;const info=animInfo(box);const tab=phTab(box,['Nr.','Ablesung','tatsächlich','Abweichung']);
  const zuf=()=>{wahr=mode?Math.round(8+Math.random()*88)*10:Math.round((2+Math.random()*7.5)*100)/100;info.textContent=''};
  const neu=()=>{zuf();n=0;tab.clear()};
  const d1=animCtl(box);phWahl(d1,[['Lineal',()=>{mode=0;neu();zeig()}],['Zeigerwaage',()=>{mode=1;neu();zeig()}]],0);
  const d2=animCtl(box),d3=animCtl(box);
  const sl0=animSlider(d2,'Deine Ablesung in cm',0,10,0.05,5,v=>'Ablesung: '+phN(v,2)+' cm',()=>{});
  const sl1=animSlider(d3,'Deine Ablesung in g',0,1000,5,500,v=>'Ablesung: '+v+' g',()=>{});
  const zeig=()=>{d2.style.display=mode?'none':'';d3.style.display=mode?'':'none'};zeig();
  animBtn(d,'✓ Eintragen',()=>{const a=mode?+sl1.i.value:+sl0.i.value,dif=a-wahr,e=mode?' g':' cm';n++;tab.add([n,(mode?a:phN(a,2))+e,(mode?wahr:phN(wahr,2))+e,(dif>0?'+':'')+(mode?dif:phN(dif,2))+e]);const halb=mode?10:0.05;info.textContent=Math.abs(dif)<=halb+1e-9?'Gut abgelesen: Die Abweichung ist höchstens eine halbe Skalenteilung ('+(mode?'10 g':'0,05 cm')+'). Genauer geht es mit dieser Skala nicht.':'Die Abweichung ist größer als eine halbe Skalenteilung. Schau genau hin: Zwischen welchen Strichen liegt der Wert?'});
  animBtn(d,'↺ Neuer Gegenstand',zuf);zuf();
  animLoop(box,()=>{x.clearRect(0,0,560,270);
    if(mode===0){const X=v=>40+v*48;x.fillStyle='#fff3cd';rr(x,30,120,500,70,6);x.fill();x.strokeStyle='#b08d3a';x.lineWidth=1.5;x.stroke();
      for(let m=0;m<=100;m++){const px=X(m/10),L=m%10?(m%5?8:13):20;x.strokeStyle='#5d4037';x.lineWidth=m%10?1:1.6;x.beginPath();x.moveTo(px,120);x.lineTo(px,120+L);x.stroke();if(m%10===0)phT(x,String(m/10),px,158,{s:13,a:'center',c:'#5d4037'})}
      phT(x,'cm',522,184,{s:12,a:'right',c:'#5d4037'});
      const x0=X(0),x1=X(wahr);x.fillStyle='#2e7d32';rr(x,x0,84,x1-x0-14,22,4);x.fill();x.fillStyle='#f5deb3';x.beginPath();x.moveTo(x1-14,84);x.lineTo(x1,95);x.lineTo(x1-14,106);x.closePath();x.fill();x.fillStyle='#333';x.beginPath();x.moveTo(x1-4,92);x.lineTo(x1,95);x.lineTo(x1-4,98);x.closePath();x.fill();
      x.strokeStyle='#c0392b';x.setLineDash([4,3]);x.lineWidth=1.2;x.beginPath();x.moveTo(x0,80);x.lineTo(x0,120);x.moveTo(x1,80);x.lineTo(x1,120);x.stroke();x.setLineDash([]);
      phT(x,'Wie lang ist der Stift? Lies ab und schätze die letzte Stelle.',40,40,{s:14,b:1});
      phT(x,'Skalenteilung: 1 mm = 0,1 cm. Ablesen auf 0,05 cm genau.',40,62,{s:12,c:'#777'});
      phT(x,'Der Stift liegt bei 0 an.',x0+4,225,{s:11,c:'#c0392b'})}
    else{const cx=200,cy=165,R=85;x.fillStyle='#f5f5f5';x.beginPath();x.arc(cx,cy,R+18,0,7);x.fill();x.strokeStyle='#999';x.lineWidth=3;x.stroke();
      const ang=v=>(135+v/1000*270)*Math.PI/180;
      for(let m=0;m<=1000;m+=20){const a=ang(m),L=m%100?(m%50?6:10):16;x.strokeStyle='#333';x.lineWidth=m%100?1:2;x.beginPath();x.moveTo(cx+Math.cos(a)*(R-L),cy+Math.sin(a)*(R-L));x.lineTo(cx+Math.cos(a)*R,cy+Math.sin(a)*R);x.stroke();if(m%100===0)phT(x,String(m),cx+Math.cos(a)*(R-30),cy+Math.sin(a)*(R-30)+5,{s:12,a:'center'})}
      phT(x,'g',cx,cy+62,{s:14,a:'center',c:'#555'});
      const a=ang(wahr);x.strokeStyle='#c0392b';x.lineWidth=3;x.beginPath();x.moveTo(cx-Math.cos(a)*18,cy-Math.sin(a)*18);x.lineTo(cx+Math.cos(a)*(R-4),cy+Math.sin(a)*(R-4));x.stroke();x.fillStyle='#333';x.beginPath();x.arc(cx,cy,6,0,7);x.fill();
      phT(x,'Wie schwer ist das Paket? Lies die Zeigerwaage ab.',40,30,{s:14,b:1});
      phT(x,'Skalenteilung: 20 g. Ablesen auf 10 g genau.',40,50,{s:12,c:'#777'});
      x.fillStyle='#a1887f';rr(x,400,120,80,65,6);x.fill();x.strokeStyle='#6d4c41';x.lineWidth=2;x.stroke();x.strokeStyle='#d7ccc8';x.beginPath();x.moveTo(440,120);x.lineTo(440,185);x.moveTo(400,152);x.lineTo(480,152);x.stroke();
      x.fillStyle='#9e9e9e';x.fillRect(380,190,120,8)}})}};
