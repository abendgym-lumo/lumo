/* ---------- Veranschaulichungen (Johannes 30.12., 11:26: „weniger messen, mehr veranschaulichen“, Vorbild E-Scooter M3) ----------
   Eine Bewegung oben, das Diagramm entsteht gleichzeitig darunter oder daneben. Farben überall gleich: Orange = Weg, Blau = Geschwindigkeit.
   phSzene(box,{h,T,tempo,start,mal(t,fertig,laeuft)→[svg,alt],text(t,fertig)→[Zeile fett, Zeile darunter],wahl:[[Text,fn],…]}): drei Knöpfe mit festem Platz: Start (Weiter, Nochmal), Pause, von vorne.
   Leertaste nach dem Start = Pause, danach = Weiter (der Fokus wandert mit). Zahlenwerte (t, v) stehen in phAnz-Kästchen immer an derselben Stelle (Johannes 30.12., 23:35). */
const PH_W='#d35400',PH_V='#1f4e9e',PH_R='#c0392b',PH_G='#1e8449',PH_K='#1b2631';
function phSzene(box,o){
  box.classList.add('par');const E=(t,c,p)=>{const e=document.createElement(t);e.className=c;p.appendChild(e);return e};
  const gd=E('div','par-g',box),inf=E('div','par-info',box),pf=E('p','par-f',inf),pd=E('p','par-v',inf);pf.setAttribute('aria-live','polite');pd.style.margin='0 0 6px';
  const T=()=>typeof o.T==='function'?o.T():o.T;let t=0,lauf=false,fertig=false,zt=['',''];
  const setz=(e,i,q)=>{if(zt[i]===q)return;zt[i]=q;e.textContent='';phSub(e,q)};
  const mal=()=>{const[s,al]=o.mal(t,fertig,lauf);gd.innerHTML=`<svg viewBox="0 0 360 ${o.h}" width="360" height="${o.h}" font-family="Arial,Helvetica,sans-serif" role="img" aria-label="${esc(al)}">${s}</svg>`;const q=o.text(t,fertig);setz(pf,0,q[0]);setz(pd,1,q[1])};
  const aus=(b,x)=>{b.classList.toggle('ph-aus',x);b.setAttribute('aria-disabled',x)};
  const kn=()=>{kt.textContent=lauf?'▶ läuft …':fertig?'▶ Nochmal':t>0?'▶ Weiter':o.start;aus(bt,lauf);aus(bp,!lauf);aus(bv,!lauf&&!t);bt.classList.toggle('pri',!lauf);bp.classList.toggle('pri',lauf);
    if(lauf&&document.activeElement===bt)bp.focus({preventScroll:true});else if(!lauf&&document.activeElement===bp)bt.focus({preventScroll:true})};
  const ende=()=>{t=T();lauf=false;fertig=true;mal();kn();o.fertig&&o.fertig()};
  const neu=()=>{t=0;lauf=false;fertig=false;mal();kn()};
  const halt=()=>{if(lauf){lauf=false;mal();kn()}};
  const los=()=>{if(lauf)return;if(fertig){t=0;fertig=false}if(qgRuhig()){ende();return}
    lauf=true;kn();let z0=performance.now();const f=z=>{if(!box.isConnected){lauf=false;return}if(!lauf)return;t+=Math.min(0.1,(z-z0)/1000)*(o.tempo||1);z0=z;if(t>=T()){ende();return}mal();requestAnimationFrame(f)};requestAnimationFrame(f)};
  const c=animCtl(box),bt=animBtn(c,'',los),kt=E('span','',E('span','ph-kn',bt)),bp=animBtn(c,'❚❚ Pause',halt),bv=animBtn(c,'↺',()=>{if(t||lauf)neu()});c.classList.add('ph-ctl');
  kt.parentElement.dataset.lang=o.start.length>9?o.start:'▶ Nochmal';bv.title='Von vorne';bv.setAttribute('aria-label','Von vorne');
  if(o.wahl){const w=animCtl(box);phWahl(w,o.wahl.map(([x,fn])=>[x,()=>{fn();neu()}]),o.akt||0)}
  gd._phT=T;gd._phZeit=q=>{t=Math.min(q,T());fertig=q>=T();lauf=false;mal();kn()};/* für Prüfungen */
  mal();kn()}
/* Anzeige-Kästchen mit festem Platz: Name links, Zahl und Einheit rechtsbündig, damit beim Mitlaufen nichts wandert */
const phAnz=(x,w,n,v,e,c,g)=>`<rect x="${x}" y="1" width="${w}" height="22" rx="6" fill="#fff" stroke="${c}" stroke-width="1.3"/>`+svgT(x+6,17,n+' =',{s:g||13.5,b:1,c})+svgT(x+w-6,17,v+' '+e,{s:g||13.5,b:1,a:'end',c});
const phZ1=v=>(Math.floor(v*10+1e-6)/10).toFixed(1).replace('.',',');/* immer eine Nachkommastelle, damit nichts springt */
const phAb=(d,s)=>`<g transform="translate(0 ${d})">${s}</g>`;
/* Pfeil, Rechteck, weicher Text */
const phPf=(x1,y1,x2,y2,c,w)=>{w=w||3;const L=Math.hypot(x2-x1,y2-y1);if(L<2)return'';const k=Math.min(w*3.2,L),ux=(x2-x1)/L,uy=(y2-y1)/L,a=x2-ux*k,b=y2-uy*k,q=k*0.55;
  return svgL(x1,y1,x2-ux*k*0.7,y2-uy*k*0.7,c,w)+`<path d="M${f1(x2)} ${f1(y2)} L${f1(a-uy*q)} ${f1(b+ux*q)} L${f1(a+uy*q)} ${f1(b-ux*q)} Z" fill="${c}"/>`};
const phRe=(x,y,w,h,c,o)=>w>0&&h>0?`<rect x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(h)}" fill="${c}"${o||''}/>`:'';
/* Achsen für die kleinen Merkbox-Diagramme (170 × 140), Ursprung (26 | 118) */
/* Diagramm mit Steigungsdreieck: art s oder v, Pixel je Einheit kx, ky, Ende der Geraden te, Punkte A und B, vier Achsenzahlen, zwei Namen */
function phDk(art,kx,ky,te,A,B,z,n,c){const ox=62,oy=214,X=t=>ox+t*kx,Y=u=>oy-u*ky,g=A[1]/A[0];let s='';
  s+=`<path d="M${f1(X(A[0]))} ${f1(Y(A[1]))} L${f1(X(B[0]))} ${f1(Y(A[1]))} L${f1(X(B[0]))} ${f1(Y(B[1]))} Z" fill="${PH_G}" fill-opacity=".16"/>`;
  [A,B].forEach((p,i)=>{s+=svgL(X(p[0]),oy,X(p[0]),Y(p[1]),'#777',1.3,'4 4')+svgL(ox,Y(p[1]),X(p[0]),Y(p[1]),'#777',1.3,'4 4')+svgT(X(p[0]),oy+20,z[i],{s:15,b:1,a:'middle',c:'#333'})+svgT(ox-7,Y(p[1])+5,z[2+i],{s:15,b:1,a:'end',c})});
  s+=phPf(ox,oy+5,ox,14,'#222',1.8)+phPf(ox-5,oy,372,oy,'#222',1.8)+svgT(ox+9,24,art==='s'?'Weg s':'Geschwindigkeit v',{s:15,b:1,c})+svgT(372,oy-9,'Zeit t',{s:15,b:1,a:'end',c:'#333'});
  s+=svgL(ox,oy,X(te),Y(g*te),c,3.6)+svgL(X(A[0]),Y(A[1]),X(B[0]),Y(A[1]),PH_G,2.8)+svgL(X(B[0]),Y(A[1]),X(B[0]),Y(B[1]),PH_G,2.8);
  [A,B].forEach(p=>s+=`<circle cx="${f1(X(p[0]))}" cy="${f1(Y(p[1]))}" r="5" fill="${c}" stroke="#fff" stroke-width="1.5"/>`);
  return s+svgT((X(A[0])+X(B[0]))/2,Y(A[1])+20,n[0],{s:18,b:1,a:'middle',c:PH_G,bg:'#fff'})+svgT(X(B[0])+9,(Y(A[1])+Y(B[1]))/2+6,n[1],{s:18,b:1,c:PH_G})}
/* Fläche unter der v-t-Linie mit Maßpfeilen daneben: r Rechteck, d Dreieck, b Dreieck beim Bremsen */
function phFl(art,g,h){const b=art==='b',ox=b?60:34,oy=178,x2=ox+214,y1=art==='r'?84:52,O='#a04000',B='#1f4e9e';let s='';
  s+=`<path d="${art==='r'?`M${ox} ${oy} V${y1} H${x2} V${oy} Z`:b?`M${ox} ${oy} V${y1} L${x2} ${oy} Z`:`M${ox} ${oy} L${x2} ${y1} V${oy} Z`}" fill="#d35400" fill-opacity=".26"/>`;
  if(art==='d')s+=svgL(ox,y1,x2,y1,'#777',1.4,'5 5');if(!b)s+=svgL(x2,y1,x2,oy,art==='d'?'#a04000':'#777',art==='d'?1.8:1.4,'5 5');
  s+=phPf(ox,oy+5,ox,16,'#222',1.8)+phPf(ox-5,oy,372,oy,'#222',1.8)+svgT(ox+9,26,'Geschwindigkeit v',{s:15,b:1,c:B})+svgT(372,oy+20,'Zeit t',{s:15,b:1,a:'end',c:'#333'});
  s+=art==='r'?svgL(ox,y1,x2,y1,B,3.8):b?svgL(ox,y1,x2,oy,B,3.8):svgL(ox,oy,x2,y1,B,3.8);
  const mx=art==='r'?(ox+x2)/2:b?ox+70:x2-70,my=art==='r'?136:148;s+=svgT(mx,my-9,'Fläche',{s:16,b:1,a:'middle',c:O})+svgT(mx,my+11,b?'= Bremsweg s':'= Weg s',{s:16,b:1,a:'middle',c:O});
  s+=maszPf(ox,oy+14,x2,oy+14,'#333',{w:2})+svgT((ox+x2)/2,oy+37,g,{s:17,b:1,a:'middle',c:'#333'});
  const hx=b?ox-15:x2+14;s+=maszPf(hx,oy,hx,y1,B,{w:2});const tx=b?hx-8:hx+9,an=b?'end':'start',ym=(oy+y1)/2;return s+svgT(tx,ym+6,h,{s:17,b:1,a:an,c:B})}
const phMb=(x,y,c)=>phPf(26,122,26,8,'#222',1.6)+phPf(22,118,158,118,'#222',1.6)+svgT(33,17,y,{s:15,b:1,c})+svgT(158,111,x,{s:15,b:1,a:'end',c:'#333'});
/* Tom als Strichfigur in SVG, Fußpunkt (x | y): o.hemd, o.haut, o.lauf (Schrittwinkel), o.arme [[x,y],[x,y]] (Hände, relativ zur Schulter), o.mund 'lach'|'o', o.op */
function phTomS(x,y,s,o){o=o||{};const k=PH_K,h=y-46*s,P=(a,b)=>f1(x+a*s)+' '+f1(y+b*s);let B,A;
  if(o.lauf!=null){const p=o.lauf,u=Math.sin(p)*12,z=Math.max(0,Math.cos(p))*7,w=Math.max(0,-Math.cos(p))*7;B=`M${P(0,-20)} L${P(u*0.45+3,-11)} L${P(u,-z)} M${P(0,-20)} L${P(-u*0.45+3,-11)} L${P(-u,-w)}`;A=`M${P(0,-34)} L${P(-u*0.6,-27)} L${P(-u*0.6+7,-31)} M${P(0,-34)} L${P(u*0.6,-27)} L${P(u*0.6+7,-31)}`}
  else{B=`M${P(0,-20)} L${P(-7,0)} M${P(0,-20)} L${P(7,0)}`;const a=o.arme||[[-10,9],[10,9]];A=a.map(q=>`M${P(0,-34)} L${P(q[0],-34+q[1])}`).join(' ')}
  return`<g${o.op?` opacity="${o.op}"`:''}><path d="${B}" stroke="${k}" stroke-width="${f1(2.6*s)}" stroke-linecap="round" stroke-linejoin="round" fill="none"/><path d="M${P(-5,-19)} L${P(5,-19)} L${P(6,-36)} L${P(-6,-36)} Z" fill="${o.hemd||'#2874a6'}"/><path d="${A}" stroke="${k}" stroke-width="${f1(2.4*s)}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>`+
    `<circle cx="${f1(x)}" cy="${f1(h)}" r="${f1(8*s)}" fill="${o.haut||'#fdebd0'}" stroke="${k}" stroke-width="${f1(1.6*s)}"/><path d="M${P(-8,-48)} Q${P(0,-60)} ${P(8,-48)} Q${P(0,-52)} ${P(-8,-48)} Z" fill="${o.haar||'#1b2631'}"/>`+
    `<circle cx="${f1(x+3*s)}" cy="${f1(h)}" r="${f1(1.2*s)}" fill="${k}"/>`+(o.mund==='o'?`<circle cx="${f1(x+3*s)}" cy="${f1(h+4.4*s)}" r="${f1(1.8*s)}" fill="${k}"/>`:`<path d="M${f1(x+0.5*s)} ${f1(h+3.6*s)} q${f1(2.6*s)} ${f1(2.4*s)} ${f1(5*s)} 0" stroke="${k}" stroke-width="${f1(1.3*s)}" fill="none"/>`)+'</g>'}

/* ---------- Grundlagen: warum 1 m/s = 3,6 km/h ist (Johannes 30.12., 23:38). Drei Balken: 1 s, 1 min, 1 h; jeder Balken ist im nächsten ein Sechzigstel ---------- */
ANIM.kmh={unter:'Tom geht 1 m in jeder Sekunde. Der erste Balken zeigt eine Sekunde, der zweite eine Minute, der dritte eine Stunde. Jeder Balken steckt im nächsten 60-mal.',init(box){
  const X0=44,B=288,YB=[56,146,236],P=[[0,1.4],[2.2,5],[5.9,8.9]],an=(q,i)=>Math.min(1,Math.max(0,(q-P[i][0])/(P[i][1]-P[i][0])));
  phSzene(box,{h:310,T:9.2,tempo:1,start:'▶ Losgehen',mal(q,fertig,lauf){const u=[0,1,2].map(i=>an(q,i)),ph=q>=P[2][0]?2:q>=P[1][0]?1:0,sek=ph===2?60+u[2]*3540:ph===1?1+u[1]*59:u[0],n=Math.floor(sek+1e-6),HE='#fdebd0';
      let s='';
      for(let i=0;i<=ph;i++){const y=YB[i],vor=i===ph?u[i]:1;if(i)s+=`<path d="M${X0} ${YB[i-1]+14} L${X0+B} ${YB[i-1]+14} L${X0+B/60} ${y} L${X0} ${y} Z" fill="${HE}" opacity=".75"/>`;}
      for(let i=0;i<3;i++){const y=YB[i],da=i<=ph,vor=i<ph?1:i===ph?u[i]:0;s+=svgT(X0-7,y+12,['1 s','1 min','1 h'][i],{s:13.5,b:1,a:'end',c:da?'#333':'#6b7780'})+phRe(X0,y,B,14,da?'#fff':'#f4f6f7',` stroke="${da?'#aab7b8':'#dfe4e6'}" stroke-width="1"`);
        if(!da)continue;const w=i?Math.max(i<ph||q>P[i][0]?1:0,Math.floor(vor*60+1e-6))*B/60:vor*B;s+=phRe(X0,y,w,14,PH_W);if(i)for(let k=1;k<60;k++)if(k*B/60<w+0.1)s+=svgL(X0+k*B/60,y+0.7,X0+k*B/60,y+13.3,'#fff',1)}
      const TX=['1 m','60 · 1 m = 60 m','60 · 60 m = 3600 m = 3,6 km'];for(let i=0;i<3;i++)if(u[i]>=1)s+=abT(X0+B,YB[i]+31,TX[i],{s:15,a:'end',c:'#a04000'});
      const geht=lauf&&u[ph]<1;s+=phTomS(X0+Math.max(ph?1/60:0,u[ph])*B,YB[ph],0.78,{lauf:geht?q*(ph?13:5):null,arme:fertig?[[-13,-13],[13,-13]]:null});
      if(fertig)s+=svgT(X0+B-24,YB[2]-20,'Jausenpause!',{s:14,b:1,a:'end',c:'#4a235a',bg:'#fff'});
      return[phAnz(2,84,'t',n,'s','#333')+phAnz(92,90,'s',n,'m',PH_W)+phAnz(188,88,'v',1,'m/s',PH_V)+phAb(24,s),`Tom geht 1 Meter in jeder Sekunde. ${u[2]>=1?'Nach einer Stunde, das sind 3600 Sekunden, hat er 3600 Meter geschafft, also 3,6 Kilometer.':u[1]>=1?'Nach einer Minute, das sind 60 Sekunden, sind es 60 Meter.':u[0]>=1?'Nach einer Sekunde ist es ein Meter.':'Er steht am Start.'}`]},
    text(q,fertig){return!q?['Tom geht 1 m in jeder Sekunde','Wie weit kommt er in einer Stunde? Schätze zuerst.']:fertig?['1 m/s = 3,6 km/h','In einer Stunde schafft er 3600 m, das sind 3,6 km.']:q<P[1][0]?['Eine Sekunde: 1 m','So geht er jetzt gleichmäßig weiter.']:q<P[2][0]?['Zeitraffer: eine ganze Minute','Jedes orange Stück ist 1 m. Eine Minute hat 60 Sekunden.']:['Zeitraffer: eine ganze Stunde','Jedes orange Stück ist jetzt eine Minute, also 60 m.']}})}};

/* ---------- Kräfte 1: Einkaufswagen schieben, zwei Wagen gleichzeitig (F = m · a) ---------- */
function phKorb(x,y,s,voll){const P=(a,b)=>f1(x+a*s)+' '+f1(y+b*s);let r='';/* Fußpunkt der Räder, Griff links */
  if(voll)r+=phRe(x+8*s,y-41*s,13*s,16*s,'#e67e22')+phRe(x+22*s,y-45*s,11*s,20*s,'#27ae60')+phRe(x+34*s,y-40*s,13*s,15*s,'#8e44ad')+`<circle cx="${f1(x+27*s)}" cy="${f1(y-49*s)}" r="${f1(5*s)}" fill="#c0392b"/>`;
  r+=`<path d="M${P(-2,-37)} L${P(4,-33)} L${P(12,-9)} L${P(46,-9)}" fill="none" stroke="#555" stroke-width="${f1(2.2*s)}" stroke-linejoin="round"/><path d="M${P(3,-32)} L${P(52,-29)} L${P(47,-14)} L${P(10,-14)} Z" fill="${voll?'#d5dbdb':'#f4f6f7'}" stroke="#555" stroke-width="${f1(1.8*s)}"/>`;
  for(const a of[14,24,34,43])r+=svgL(x+a*s,y-(31-a*.03)*s,x+(a-1)*s,y-14*s,'#909497',1);r+=svgL(x+5*s,y-23*s,x+50*s,y-21*s,'#909497',1);
  return r+[15,43].map(a=>`<circle cx="${f1(x+a*s)}" cy="${f1(y-4*s)}" r="${f1(4*s)}" fill="#222"/>`).join('')}
ANIM.schieben={unter:'Tom und Mia schieben je einen Einkaufswagen an, beide starten gleichzeitig. Grün die Kraft, unten entsteht das Geschwindigkeit-Zeit-Diagramm. Ohne Reibung.',init(box){
  const L=[{F:20,m:20,n:'leer, 20 N'},{F:40,m:20,n:'leer, 40 N'},{F:20,m:40,n:'voll, 20 N'}];let W=[0,1];const TE=4,X=m=>62+m*11.8;
  phSzene(box,{h:356,T:TE,tempo:0.9,start:'▶ Anschieben',akt:0,wahl:[['Doppelte Kraft',()=>{W=[0,1]}],['Doppelte Masse',()=>{W=[0,2]}]],mal(t,fertig,lauf){let s='';
      W.forEach((k,i)=>{const q=L[k],a=q.F/q.m,st=a*t*t/2,y=66+i*82,sch=X(st);s+=phRe(0,y-62,360,62,i?'#eef6ee':'#eaf2f8')+phRe(0,y,360,7,'#aab7b8');
        for(let m=0;m<=16;m+=4)s+=svgL(X(m)-10,y,X(m)-10,y+7,'#fff',2);
        s+=phTomS(sch-10,y,.86,{lauf:lauf?st*2.6+1:null,arme:[[11,-3],[11,0]],hemd:i?'#8e44ad':'#2874a6',haar:i?'#6e2c00':'#1b2631'})+phKorb(sch+2,y,.86,q.m>20);
        const px=sch+50;s+=phPf(px,y-22,px+q.F*1.35,y-22,PH_G,4.6)+svgT(px+4,y-31,q.F+' N',{s:14,b:1,c:PH_G});
        s+=svgT(8,y-46,q.m+' kg',{s:14,b:1,c:'#4a235a',bg:i?'#eef6ee':'#eaf2f8'})});
      const F=lfAx({x0:0,x1:4,y0:0,y1:8,ux:66,uy:12.6,ox:46,oy:290,gx:1,gy:2,lx:1,ly:2,fs:13,xn:'Zeit t in s',yn:'Geschwindigkeit v in m/s'});s+=F.s;
      W.forEach((k,i)=>{const q=L[k],a=q.F/q.m;if(t>0)s+=svgL(F.X(0),F.Y(0),F.X(t),F.Y(a*t),PH_V,3.4,i?'':'7 5');s+=lfP(F.X,F.Y,[t,a*t],PH_V,5);if(t>3.4)s+=abT(F.X(t)-(a>1.5?10:8),F.Y(a*t)+(a>1.5?0:a<1?17:-9),q.n,{s:13.5,a:'end',c:PH_V})});
      const v=W.map(k=>L[k].F/L[k].m*t);return[phAnz(2,68,'t',phZ1(t),'s','#333',13)+phAnz(74,122,'v oben',phZ1(v[0]),'m/s',PH_V,13)+phAnz(200,128,'v unten',phZ1(v[1]),'m/s',PH_V,13)+phAb(24,s),`Zwei Einkaufswagen werden angeschoben. Oben ${L[W[0]].m} Kilogramm mit ${L[W[0]].F} Newton, unten ${L[W[1]].m} Kilogramm mit ${L[W[1]].F} Newton. Nach ${Math.floor(t)} Sekunden: oben ${phZ1(v[0])}, unten ${phZ1(v[1])} Meter pro Sekunde.`]},
    text(t,fertig){const d=W[1]===1;return!t?[d?'Gleiche Masse, unten doppelte Kraft':'Gleiche Kraft, unten doppelte Masse',d?'Um wie viel schneller wird der untere Wagen?':'Welcher Wagen wird schneller? Um wie viel?']:fertig?[d?'Doppelte Kraft, doppelte Beschleunigung':'Doppelte Masse, halbe Beschleunigung',d?'Oben wird der Wagen jede Sekunde um 1 m/s schneller, unten um 2 m/s.':'Oben wird der Wagen jede Sekunde um 1 m/s schneller, unten nur um 0,5 m/s.']:[`Nach ${Math.floor(t)} s: oben ${abZ(Math.floor(t))} m/s, unten ${abZ(Math.floor(t)*(d?2:.5))} m/s`,'Die steilere Linie gehört zur größeren Beschleunigung.']}})}};

/* ---------- Kräfte 1: Wechselwirkung am Eis ---------- */
ANIM.eislauf={unter:'Tom (60 kg) stößt sich auf dem Eis vom anderen ab. Rot die beiden Kräfte während des Abstoßens, blau die Geschwindigkeiten danach. Marken im Eis alle halben Sekunden.',init(box){
  let M=60;const XM=170,K=14,TA=0.8,TE=3.3,J=120;
  phSzene(box,{h:182,T:TE,tempo:0.9,start:'▶ Abstoßen',akt:0,wahl:[['Mia (60 kg)',()=>{M=60}],['Mia mit Rucksack (90 kg)',()=>{M=90}],['Toms Schwester (30 kg)',()=>{M=30}]],mal(t,fertig){const g=Math.max(0,t-TA),k=Math.min(1,t/TA),vT=J/60,vM=J/M,dr=t>0&&t<TA,xT=XM-20-vT*g*K-k*3,xM=XM+20+vM*g*K+k*3,y=112;
      let s=phRe(0,0,360,112,'#eaf2f8')+phRe(0,112,360,44,'#d4e6f1')+svgL(0,112,360,112,'#7fb3d5',2);
      for(let u=0;u<=g+1e-9;u+=0.5){s+=svgL(XM-23-vT*u*K,118,XM-23-vT*u*K,128,PH_W,2.4)+svgL(XM+23+vM*u*K,118,XM+23+vM*u*K,128,PH_W,2.4)}
      if(g>0)s+=svgL(XM-23,123,xT,123,PH_W,2.4)+svgL(XM+23,123,xM,123,PH_W,2.4);
      const kl=M===30,hS=kl?.8:1.05,B=M===90;if(B)s+=phRe(xM+5,y-48,17,26,'#6e2c00',' rx="4"')+phRe(xM+8,y-55,11,8,'#935116',' rx="3"');
      s+=phTomS(xT,y,1.05,{arme:t<TA?[[17,2],[17,-2]]:[[13,8],[-12,8]],mund:g>0?'o':'lach'});
      s+=`<g transform="translate(${f1(2*xM)} 0) scale(-1 1)">${phTomS(xM,y,hS,{arme:t<TA?[[14,2],[14,-2]]:[[13,8],[-12,8]],hemd:kl?'#16a085':'#8e44ad',haar:'#6e2c00',mund:g>0?'o':'lach'})}</g>`;
      s+=svgT(xT-(g?0:8),y-66,'60 kg',{s:14,b:1,a:'middle',c:'#333'})+svgT(Math.min(330,xM+(g?0:8)),y-66,M+' kg',{s:14,b:1,a:'middle',c:'#333'});
      if(dr)s+=phPf(xT-14,y-36,xT-74,y-36,PH_R,5)+phPf(xM+(B?26:14),y-36,xM+(B?86:74),y-36,PH_R,5)+svgT(xT-44,y-45,'F',{s:17,b:1,a:'middle',c:PH_R})+svgT(xM+(B?56:44),y-45,'F',{s:17,b:1,a:'middle',c:PH_R});
      if(g>0){const lT=vT*15,lM=vM*15;s+=phPf(xT-13,y-30,Math.max(2,xT-13-lT),y-30,PH_V,4)+(xM+(B?26:13)+lM<358?phPf(xM+(B?26:13),y-30,xM+(B?26:13)+lM,y-30,PH_V,4):'')}
      const w=q=>abZ(q*(g>0?1:0));return[phAnz(2,118,'v Tom',g>0?abZ(vT):'0','m/s',PH_V)+phAnz(176,152,kl?'v Schwester':'v Mia',g>0?(M===90?'1,3':abZ(vM)):'0','m/s',PH_V)+phAb(26,s),`Zwei Personen auf dem Eis. ${g>0?`Tom gleitet mit 2 Metern pro Sekunde nach links, die andere Person (${M} Kilogramm) mit rund ${M===90?'1,3':abZ(vM)} Metern pro Sekunde nach rechts.`:dr?'Beide spüren eine gleich große Kraft, in entgegengesetzte Richtungen.':'Sie stehen einander gegenüber.'}`]},
    text(t,fertig){const wer=M===30?'die Schwester':'Mia';return!t?['Nur Tom drückt','Bleibt Tom stehen? Was glaubst du?']:t<TA?['Beide Kräfte sind gleich groß','Tom drückt nach rechts, er selbst wird nach links gedrückt.']:M===60?['Gleiche Masse: beide gleich schnell','Tom gleitet rückwärts, obwohl nur er gedrückt hat.']:M===90?['Größere Masse: Mia wird langsamer','Die Kraft auf beide war trotzdem gleich groß.']:['Kleinere Masse: Die Schwester wird doppelt so schnell','Die Kraft auf beide war trotzdem gleich groß.']}})}};

/* ---------- Kräfte 2: Feder und Kraftmesser, Verlängerung wandert ins Diagramm ---------- */
function phAffe(x,y,s,i){const c=['#a0522d','#8d6e63','#b9770e','#7b4a2d','#a04000'][i%5],P=(a,b)=>f1(x+a*s)+' '+f1(y+b*s);/* hängt an den Händen im Punkt (x|y) */
  return`<path d="M${P(4,24)} q${f1(12*s)} ${f1(2*s)} ${f1(9*s)} ${f1(-9*s)}" fill="none" stroke="${c}" stroke-width="${f1(2*s)}" stroke-linecap="round"/><path d="M${P(0,0)} L${P(-3,15)} M${P(0,0)} L${P(4,15)}" stroke="${c}" stroke-width="${f1(2.4*s)}" stroke-linecap="round"/><ellipse cx="${f1(x)}" cy="${f1(y+20*s)}" rx="${f1(5*s)}" ry="${f1(6.5*s)}" fill="${c}"/><circle cx="${f1(x-5.5*s)}" cy="${f1(y+9*s)}" r="${f1(2.4*s)}" fill="${c}"/><circle cx="${f1(x+5.5*s)}" cy="${f1(y+9*s)}" r="${f1(2.4*s)}" fill="${c}"/><circle cx="${f1(x)}" cy="${f1(y+10*s)}" r="${f1(5.6*s)}" fill="${c}"/><ellipse cx="${f1(x)}" cy="${f1(y+11.6*s)}" rx="${f1(3.8*s)}" ry="${f1(3.2*s)}" fill="#fdebd0"/><circle cx="${f1(x-1.6*s)}" cy="${f1(y+9.6*s)}" r="${f1(.9*s)}" fill="#111"/><circle cx="${f1(x+1.6*s)}" cy="${f1(y+9.6*s)}" r="${f1(.9*s)}" fill="#111"/>`}
ANIM.federdia={unter:'Zwergseidenäffchen sind die kleinsten Affen der Welt, jedes wiegt rund 100 g (Gewichtskraft 1 N). Federende und Punkt im Diagramm sind immer gleich hoch.',init(box){
  const XF=60,Y0=96,U=7.2,X=F=>150+F*36,Y=x=>Y0+x*U,TE=5.9;
  const len=t=>{let x=0;for(let i=1;i<=5;i++){const q=t-(i-1)*1.1;if(q>0)x+=5*(1-Math.exp(-4.2*q)*Math.cos(11*q))}return x};
  phSzene(box,{h:384,T:TE,tempo:1,start:'▶ Affen anhängen',mal(t,fertig){const n=t>0?Math.min(5,Math.floor(t/1.1)+1):0,x=fertig?25:len(t),ye=Y(x);let s=phRe(0,0,112,358,'#eaf2f8')+phRe(18,18,84,9,'#8d6e63');
      const yo=27,wi=11;let d=`M${XF} ${yo} L${XF} ${yo+8}`;for(let i=0;i<wi*2;i++)d+=` L${XF+(i%2?-11:11)} ${f1(yo+8+(ye-yo-16)*(i+.5)/(wi*2))}`;d+=` L${XF} ${f1(ye-8)} L${XF} ${f1(ye)}`;s+=`<path d="${d}" fill="none" stroke="#566573" stroke-width="2.4" stroke-linejoin="round"/>`;
      for(let i=0;i<n;i++){const r=Math.floor(i/2),q=i%2?1:-1,a=n===1?0:(i===4?0:q*(13));s+=phAffe(XF+a,ye+(i===4?46:r*24),1.05,i)}
      s+=svgT(56,14,'Feder',{s:13,b:1,a:'middle',c:'#333'});
      for(let F=0;F<=5;F++)s+=svgL(X(F),Y(0),X(F),Y(26),'#e3e3e3',1)+(F?svgT(X(F),Y(0)-9,F,{s:13,a:'middle',c:'#555'}):'');for(let q=0;q<=25;q+=5)s+=svgL(X(0),Y(q),X(5.3),Y(q),'#e3e3e3',1)+svgT(X(0)-6,Y(q)+4.5,q,{s:13,a:'end',c:'#555'});
      s+=phPf(X(0),Y(0),X(5.6),Y(0),'#222',1.5)+phPf(X(0),Y(0),X(0),Y(28.5),'#222',1.5)+svgT(X(5.6),Y(0)-28,'Kraft F in N',{s:14,a:'end'})+svgT(X(0)+8,Y(28.5)+2,'Verlängerung x in cm',{s:14});
      const f=fertig?5:Math.max(0,Math.min(5,Math.floor(t/1.1+0.28)));if(f>0)s+=svgL(X(0),Y(0),X(f),Y(5*f),PH_W,3.2);for(let i=1;i<=f;i++)s+=lfP(X,Y,[i,5*i],PH_W,4.8)+(fertig?abT(X(i)+(i===5?-10:8),Y(5*i)+(i===5?6:-5),5*i+' cm',{s:13.5,a:i===5?'end':'start',c:'#a04000'}):'');
      if(n&&!fertig)s+=svgL(XF+15,ye,X(n),ye,PH_W,1.6,'5 4')+lfP(X,Y,[n,x],PH_W,5.2);
      return[phAnz(2,82,'F',n,'N',PH_G)+phAnz(90,96,'x',fertig?25:f===n?5*n:Math.round(x),'cm',PH_W)+phAb(26,s),`An einer Feder hängen ${n} Äffchen, zusammen ${n} Newton. Die Feder ist um ${5*n} Zentimeter verlängert. Im Diagramm liegen die Punkte auf einer Geraden durch den Ursprung.`]},
    text(t,fertig){const n=t>0?Math.min(5,Math.floor(t/1.1)+1):0;return!t?['Jedes Äffchen zieht mit 1 N','Wie lang wird die Feder, wenn doppelt so viele daran hängen?']:fertig?['Doppelte Kraft, doppelte Verlängerung','Pro Newton wird die Feder um 5 cm länger. Die Punkte liegen auf einer Geraden.']:[`${n} N: ${5*n} cm länger`,'Jedes Äffchen verlängert die Feder um gleich viel.']}})}};

/* ---------- Bewegungen 1: Bolt gegen einen Läufer mit gleichbleibendem Tempo ---------- */
ANIM.sprint={unter:'Usain Bolt (gelb) läuft gegen einen gedachten Läufer (grau), der vom Start bis ins Ziel immer gleich schnell ist. Beide brauchen 9,58 s für 100 m. Unten entsteht gleichzeitig das Weg-Zeit-Diagramm.',init(box){
  const Q=[[0,0,0],[2.89,20,10.4],[4.64,40,11.8],[6.31,60,12.2],[7.92,80,12.3],[9.58,100,11.7]],TE=9.58,VM=100/TE;/* Zwischenzeiten Berlin 2009, dazwischen glatt ergänzt: [t, s, v] */
  const lage=t=>{let i=0;while(i<4&&t>Q[i+1][0])i++;const[a,b]=[Q[i],Q[i+1]],d=b[0]-a[0],u=Math.min(1,(t-a[0])/d),u2=u*u,u3=u2*u;
    return[(2*u3-3*u2+1)*a[1]+(u3-2*u2+u)*d*a[2]+(3*u2-2*u3)*b[1]+(u3-u2)*d*b[2],((6*u2-6*u)*a[1]+(3*u2-4*u+1)*d*a[2]+(6*u-6*u2)*b[1]+(3*u2-2*u)*d*b[2])/d]};
  const XB=m=>34+m*2.96;
  phSzene(box,{h:384,T:TE,tempo:1,start:'▶ Start',mal(t,fertig,lauf){let s=phRe(0,0,360,24,'#eaf2f8')+phRe(0,24,360,92,'#c0694a');
      for(const y of[24,70,116])s+=svgL(0,y,360,y,'#fff',2);
      for(let m=0;m<=100;m+=20)s+=svgL(XB(m),24,XB(m),116,m%100?'rgba(255,255,255,.45)':'#fff',m%100?1.4:3.4)+svgT(XB(m),17,m+' m',{s:12,a:'middle',c:'#444'});
      const[sb,vb]=lage(t),sg=VM*t,tz=Math.floor(t*2+1e-9)/2,vz=fertig?lage(TE)[1]:lage(tz)[1];
      s+=phTomS(XB(sb)-4,66,0.78,{hemd:'#f4d03f',haut:'#8d5a3b',lauf:lauf||t>0&&!fertig?sb*0.9:null,arme:fertig?[[-12,-14],[12,-14]]:null})+phTomS(XB(sg)-4,112,0.78,{hemd:'#aab7b8',haar:'#99a3a4',lauf:lauf||t>0&&!fertig?sg*0.9:null,op:0.75});
      const anz=phAnz(2,74,'t',fertig?'9,58':phZ1(t),'s','#333',12.5)+phAnz(80,123,'Bolt: v',phZ1(vz+0.05),'m/s','#7d6608',12.5)+phAnz(207,127,'Grau: v',phZ1(VM),'m/s','#566573',12.5);
      const F=lfAx({x0:0,x1:10,y0:0,y1:100,ux:28,uy:1.62,ox:46,oy:314,gx:1,gy:20,lx:2,ly:20,fs:13,xn:'Zeit t in s',yn:'Weg s in m'}),X=F.X,Y=F.Y;s+=F.s;
      if(t>0){s+=svgL(X(0),Y(0),X(t),Y(sg),'#7f8c8d',2.6,'7 5');let d='';for(let u=0;u<t;u+=0.12)d+=(d?'L':'M')+f1(X(u))+' '+f1(Y(lage(u)[0]))+' ';s+=`<path d="${d}L${f1(X(t))} ${f1(Y(sb))}" fill="none" stroke="#b7950b" stroke-width="3.2" stroke-linejoin="round"/>`;
        s+=lfP(X,Y,[t,sg],'#7f8c8d',4.6)+lfP(X,Y,[t,sb],'#b7950b',5.4)}
      if(fertig)s+=abT(X(4.7),Y(61),'immer gleich schnell',{s:13,c:'#566573',a:'end'})+abT(X(5.4),Y(37),'Bolt',{s:15,c:'#7d6608',a:'start'});
      return[anz+phAb(28,s),`Zwei Läufer auf der 100-Meter-Bahn. ${fertig?'Beide sind nach 9,58 Sekunden im Ziel. Im Weg-Zeit-Diagramm ist der gleichmäßige Läufer eine Gerade, Bolts Linie beginnt flacher und wird dann steiler.':t?`Nach ${abZ(t,1)} Sekunden ist Bolt bei ${Math.round(sb)} Metern, der gleichmäßige Läufer bei ${Math.round(sg)} Metern.`:'Sie stehen am Start.'}`]},
    text(t,fertig){if(fertig)return['Beide nach 9,58 s im Ziel: gleiche mittlere Geschwindigkeit','Bolt startet langsamer (Linie flach) und ist dann schneller (Linie steil). Je steiler die Linie, desto schneller.'];
      if(!t)return['Bolt gegen „immer 10,4 m/s“','Wer ist in der Mitte der Strecke vorne? Was glaubst du?'];const m=Math.floor(t+1e-9);return[m?`Nach ${m} s: Bolt ${Math.round(lage(m)[0])} m, der andere ${Math.round(VM*m)} m`:'Los!',m<3?'Bolt muss erst in Schwung kommen.':m<7?'Bolt ist jetzt schneller, aber noch hinten.':'Bolt holt auf.']}})}};

/* ---------- Bewegungen 1: E-Scooter (gleichförmig) und Auto (anfahren), jeweils mit s-t- oder v-t-Diagramm ---------- */
function phFahrt(box,art,dia){const G=art==='gleich',T=G?10:6,V=5,A=2,S=t=>G?V*t:A*t*t/2,U=t=>G?V:A*t,XR=m=>G?50+m*5.6:44+m*8,ux=G?28:44;
  const wer=G?'Mia':'Tom',hs=G?150:144,hv=G?112:120,oy=dia==='s'?132+hs:132+hv;
  phSzene(box,{h:oy+66,T,tempo:G?1.25:0.8,start:'▶ Losfahren',mal(t,fertig,lauf){const st=S(t),px=XR(st),n=Math.floor(t+1e-9);
      let s=phRe(0,0,360,66,'#eaf2f8')+phRe(0,66,360,20,'#aab7b8');for(let i=0;i<=7;i++)s+=svgL(10+i*50,76,32+i*50,76,'#fff',2);
      s+=phRe(XR(0),72,px-XR(0),8,PH_W);
      for(let i=0;i<=n;i++)s+=svgL(XR(S(i)),67,XR(S(i)),88,PH_K,2);
      for(let i=1;i<=n;i++){const d=S(i)-S(i-1);s+=svgT((XR(S(i))+XR(S(i-1)))/2-(d<2?9:0),101,abZ(d)+' m',{s:12.5,a:'middle',b:1,c:PH_W})}
      if(lauf)for(let i=0;i<3;i++){const l=G?13:3+U(t)*1.6;s+=svgL(px-30-i*4,30+i*9,px-30-i*4-l,30+i*9,'#7f8c8d',1.6)}
      s+=G?lfScooter(px,58,0.85,-st*1.4):lfAuto(px,70,0.86,-st*1.2);
      const anz=phAnz(2,74,'t',phZ1(t),'s','#333')+phAnz(82,92,'v',abZ(G?V:Math.floor(U(t)+1e-6),0),'m/s',PH_V);
      let F,X,Y;
      if(dia==='s'){F=G?lfAx({x0:0,x1:10,y0:0,y1:50,ux,uy:3,ox:46,oy,gx:1,gy:10,lx:1,ly:10,fs:13,xn:'Zeit t in s',yn:'Weg s in m'}):lfAx({x0:0,x1:6,y0:0,y1:40,ux,uy:3.6,ox:46,oy,gx:1,gy:10,lx:1,ly:10,fs:13,xn:'Zeit t in s',yn:'Weg s in m'});X=F.X;Y=F.Y;s+=F.s;
        for(let i=1;i<=n;i++)s+=svgL(X(i),Y(0)-1,X(i),Y(S(i)),'#f5cba7',6).replace('round','butt');
        if(!fertig&&t>0)s+=svgL(X(t),Y(0),X(t),Y(st),PH_W,6).replace('round','butt');
        let d='';for(let u=0;u<t;u+=0.1)d+=(d?'L':'M')+f1(X(u))+' '+f1(Y(S(u)))+' ';if(t>0)s+=`<path d="${d}L${f1(X(t))} ${f1(Y(st))}" fill="none" stroke="${PH_W}" stroke-width="3"/>`;
        for(let i=0;i<=n;i++)s+=lfP(X,Y,[i,S(i)],PH_W,4);if(!fertig)s+=lfP(X,Y,[t,st],PH_W,5.6);
        if(fertig)s+=G?lfDreieck(X,Y,[5,25],3,15,PH_G,['3 s','15 m'],{s:14}):[3,6].map(i=>abT(X(i)-9,Y(S(i))-(i===3?9:3),`nach ${i} s: ${S(i)} m`,{s:14,c:PH_W,a:'end'})).join('');
        else if(n)s+=abT(X(n)-(n<2?3:9),Y(S(n))-(n<2?11:7),S(n)+' m',{s:15,c:PH_W,a:G||n>1?'end':'middle'})}
      else{F=G?lfAx({x0:0,x1:10,y0:0,y1:8,ux,uy:14,ox:46,oy,gx:1,gy:1,lx:1,ly:2,fs:13,xn:'Zeit t in s',yn:'Geschwindigkeit v in m/s'}):lfAx({x0:0,x1:6,y0:0,y1:12,ux,uy:10,ox:46,oy,gx:1,gy:2,lx:1,ly:2,fs:13,xn:'Zeit t in s',yn:'Geschwindigkeit v in m/s'});X=F.X;Y=F.Y;s+=F.s;
        const fl=(a,b,k)=>`<path d="M${f1(X(a))} ${f1(Y(0))} L${f1(X(a))} ${f1(Y(U(a)))} L${f1(X(b))} ${f1(Y(U(b)))} L${f1(X(b))} ${f1(Y(0))} Z" fill="${PH_W}" fill-opacity="${k}" stroke="#fff" stroke-width="1.6"/>`;
        for(let i=0;i<n;i++)s+=fl(i,i+1,0.36);if(t>n)s+=fl(n,t,0.75);
        for(let i=0;i<n;i++){const d=S(i+1)-S(i),h=G?Y(U(i+0.5)/2):Y(1);s+=!G&&i===0?abT(X(0.5),Y(2.6),'1 m',{s:13,c:PH_W}):abT(X(i+0.5)+(G?0:2),h+5,abZ(d)+' m',{s:G?12:13,c:'#a04000'})}
        if(t>0)s+=svgL(X(0),Y(U(0)),X(t),Y(U(t)),PH_V,3.4);s+=lfP(X,Y,[t,U(t)],PH_V,5.4);
        if(fertig&&!G)s+=svgL(X(2),Y(4),X(5),Y(4),PH_G,2.8)+svgL(X(5),Y(4),X(5),Y(10),PH_G,2.8)+lfP(X,Y,[2,4],PH_G,4)+lfP(X,Y,[5,10],PH_G,4)+abT(X(5)+6,Y(6.4),'Δv = 6 m/s',{s:14,a:'start',c:PH_G})+abT(X(3.5),Y(4)+15,'Δt = 3 s',{s:14,c:PH_G})/* Steigungsdreieck immer unter der steigenden Geraden (Johannes 31.12., 00:01) */}
      return[anz+phAb(28,s),`${G?'Mia fährt mit dem E-Scooter gleichmäßig 5 Meter pro Sekunde.':'Ein Auto fährt aus dem Stand an, in jeder Sekunde wird es um 2 Meter pro Sekunde schneller.'} Nach ${abZ(Math.floor(t),0)} Sekunden: Weg ${abZ(S(Math.floor(t)),0)} Meter, Geschwindigkeit ${abZ(U(Math.floor(t)),0)} Meter pro Sekunde. ${dia==='s'?(G?'Das Weg-Zeit-Diagramm ist eine Gerade.':'Das Weg-Zeit-Diagramm wird immer steiler, eine Parabel.'):(G?'Das Geschwindigkeit-Zeit-Diagramm ist eine waagrechte Linie, die Fläche darunter ist der Weg.':'Das Geschwindigkeit-Zeit-Diagramm ist eine steigende Gerade, die Dreiecksfläche darunter ist der Weg.')}`]},
    text(t,fertig){const n=Math.floor(t+1e-9);
      if(G&&dia==='s')return!t?['Mia fährt mit 5 m/s an der Startlinie vorbei','Bei t = 0 beginnt die Uhr zu laufen. Wie wird das Diagramm aussehen? Skizziere es zuerst.']:fertig?['Steigung: 15 m : 3 s = 5 m/s','Jede Sekunde kommen 5 m dazu, darum ist das Diagramm eine Gerade.']:[n?`Nach ${n} s: ${n} · 5 m = ${5*n} m`:'Die Uhr läuft','Der orange Balken ist genau so viel Weg wie der orange Streifen auf der Straße.'];
      if(G)return!t?['Dieselbe Fahrt, jetzt mit der Geschwindigkeit','Der blaue Punkt zeigt den Tacho. Achte auf die Fläche unter der blauen Linie.']:fertig?['Fläche: 5 m/s · 10 s = 50 m','Die Fläche unter der v-t-Linie ist der zurückgelegte Weg.']:[n?`Nach ${n} s: ${n} · 5 m = ${5*n} m`:'Die Uhr läuft','Der Tacho zeigt immer 5 m/s. Jede Sekunde kommt ein gleich großes Kästchen dazu.'];
      if(dia==='v')return!t?['Tom steht an der Ampel, sie wird grün','Schau zuerst nur auf die Wege pro Sekunde unter der Straße.']:fertig?['Dreiecksfläche: 6 s · 12 m/s : 2 = 36 m','Der Tacho steigt in jeder Sekunde um 2 m/s, darum ist die blaue Linie eine steigende Gerade.']:[n?`Nach ${n} s: ${2*n} m/s schnell`:'Grün!',n<1?'Das Auto kommt erst langsam in Fahrt.':'In jeder Sekunde 2 m/s schneller. Darum wird jeder Streifen höher und jedes Wegstück länger.'];
      return!t?['Dieselbe Anfahrt, jetzt mit dem Weg','Bleibt die Linie gerade? Was glaubst du?']:fertig?['Doppelte Zeit, vierfacher Weg','Nach 3 s sind es 9 m, nach 6 s schon 36 m. Die Linie wird immer steiler, weil das Auto immer schneller wird: eine Parabel.']:[n?`Nach ${n} s: ${n} · ${n} m = ${n*n} m`:'Grün!',n<2?'Das Auto kommt erst langsam in Fahrt.':'Von Balken zu Balken kommt immer mehr dazu.']}})}
ANIM.gleichst={unter:'Mia fährt gleichmäßig mit dem E-Scooter. Nach jeder Sekunde bleibt auf der Straße eine Marke zurück, darunter entsteht das Weg-Zeit-Diagramm. Orange ist überall der Weg.',init(box){phFahrt(box,'gleich','s')}};
ANIM.gleichvt={unter:'Dieselbe Fahrt im Geschwindigkeit-Zeit-Diagramm. Jede Sekunde kommt ein Kästchen dazu: 5 m/s hoch, 1 s breit, also 5 m Weg.',init(box){phFahrt(box,'gleich','v')}};
ANIM.anfahrtv={unter:'Tom fährt an der Ampel an, a = 2 m/s². Oben die Wege in jeder Sekunde, unten das Geschwindigkeit-Zeit-Diagramm. Die Streifen unter der blauen Linie sind genau diese Wege.',init(box){phFahrt(box,'an','v')}};
ANIM.anfahrts={unter:'Dieselbe Anfahrt im Weg-Zeit-Diagramm. Orange ist überall der Weg.',init(box){phFahrt(box,'an','s')}};

/* ---------- Bewegungen 1: Bremsen vor dem Reh ---------- */
function phReh(x,y,s,o){o=o||{};const c='#a0623a',P=(a,b)=>f1(x+a*s)+' '+f1(y+b*s);/* Fußpunkt (x | y), schaut nach links */
  const be=o.sprung?`M${P(-12,-18)} L${P(-24,-8)} M${P(-9,-18)} L${P(-20,-4)} M${P(11,-18)} L${P(24,-10)} M${P(13,-19)} L${P(27,-14)}`:`M${P(-11,-18)} L${P(-12,0)} M${P(-7,-18)} L${P(-6,0)} M${P(9,-18)} L${P(8,0)} M${P(12,-18)} L${P(14,0)}`;
  return`<path d="${be}" stroke="${c}" stroke-width="${f1(2.6*s)}" stroke-linecap="round"/><ellipse cx="${f1(x+s)}" cy="${f1(y-21*s)}" rx="${f1(15*s)}" ry="${f1(7*s)}" fill="${c}"/><ellipse cx="${f1(x+15*s)}" cy="${f1(y-23*s)}" rx="${f1(3.4*s)}" ry="${f1(2.8*s)}" fill="#fff"/>`+
    `<path d="M${P(-9,-23)} L${P(-17,-39)}" stroke="${c}" stroke-width="${f1(6*s)}" stroke-linecap="round"/><path d="M${P(-15,-44)} L${P(-9,-52)} L${P(-11,-42)} Z M${P(-19,-45)} L${P(-19,-54)} L${P(-15,-44)} Z" fill="${c}"/><ellipse cx="${f1(x-20*s)}" cy="${f1(y-41*s)}" rx="${f1(8*s)}" ry="${f1(4.8*s)}" fill="${c}"/><circle cx="${f1(x-27*s)}" cy="${f1(y-40.5*s)}" r="${f1(1.7*s)}" fill="${PH_K}"/>`+
    `<circle cx="${f1(x-19*s)}" cy="${f1(y-43*s)}" r="${f1((o.gross?2.9:1.9)*s)}" fill="#fff" stroke="${PH_K}" stroke-width="${f1(0.8*s)}"/><circle cx="${f1(x-19.5*s)}" cy="${f1(y-43*s)}" r="${f1(1.1*s)}" fill="${PH_K}"/>`}
ANIM.bremsen={unter:'50 m vor dem Auto steht ein Reh. Nach 1 s Schrecksekunde bremst Tom mit 10 m/s² voll. Gelb: Reaktionsweg, rot: Bremsweg, auf der Straße und als Fläche im Diagramm.',init(box){
  let v0=25;const alt={},GE='#f0a30a',XR=m=>48+m*4.9,TB=()=>v0/10,S=t=>t<=1?v0*t:v0+(q=>v0*q-5*q*q)(Math.min(t-1,TB())),U=t=>t<=1?v0:Math.max(0,v0-10*(t-1)),Z=v=>Math.round(v*3.6);
  phSzene(box,{h:330,T:()=>1+TB()+0.5,tempo:0.55,start:'▶ Losfahren',akt:1,wahl:[['72 km/h (20 m/s)',()=>{v0=20}],['90 km/h (25 m/s)',()=>{v0=25}]],fertig(){alt[v0]=1},mal(t,fertig,lauf){
      const te=1+TB(),st=S(t),pf=XR(st),steht=t>=te-1e-9;let s=phRe(0,0,360,66,'#e3f1dc')+phRe(0,66,360,22,'#aab7b8');for(let i=0;i<=7;i++)s+=svgL(10+i*50,77,32+i*50,77,'#fff',2);
      s+=phRe(XR(0),73,Math.min(pf,XR(v0))-XR(0),8,GE);if(t>1)s+=phRe(XR(v0),73,pf-XR(v0),8,PH_R);
      for(let m=0;m<=60;m+=10)s+=svgL(XR(m),88,XR(m),93,'#555',1.5)+svgT(XR(m),106,m+(m?'':' m'),{s:12,a:'middle',c:'#555'});
      /* Reh: springt weg, wenn es knapp wird */
      const knapp=v0>20,ts=1.75,u=knapp?Math.min(1,Math.max(0,(t-ts)/0.75)):0;const rx=XR(50)+14+u*18,ry=80-u*26-Math.sin(u*Math.PI)*16;
      const reh=phReh(rx,ry,0.78,{gross:t>0.5&&!steht,sprung:u>0&&u<1});if(u>0)s+=reh;
      s+=lfAuto(pf-24,83,0.86,-st*1.1);if(u<=0)s+=reh;
      if(t>1&&!steht)s+=svgT(pf-52,46,'quietsch!',{s:14,b:1,a:'middle',c:PH_R,r:-8});if(steht)s+=svgT(knapp?190:XR(50)-2,knapp?42:28,knapp?'Das war knapp!':'Puh!',{s:15,b:1,a:'middle',c:'#4a235a'});
      s+=phAnz(2,106,'v',Z(Math.ceil(U(t)*2-1e-6)/2),'km/h',PH_V);
      const F=lfAx({x0:0,x1:4,y0:0,y1:25,ux:72,uy:5.6,ox:46,oy:290,gx:1,gy:5,lx:1,ly:5,fs:13,xn:'Zeit t in s',yn:'Geschwindigkeit v in m/s'}),X=F.X,Y=F.Y;s+=F.s;
      s+=phRe(X(0),Y(v0),X(Math.min(t,1))-X(0),Y(0)-Y(v0),GE,' fill-opacity=".45"');if(t>1){const b=Math.min(t,te);s+=`<path d="M${f1(X(1))} ${f1(Y(0))} L${f1(X(1))} ${f1(Y(v0))} L${f1(X(b))} ${f1(Y(U(b)))} L${f1(X(b))} ${f1(Y(0))} Z" fill="${PH_R}" fill-opacity=".38"/>`}
      const w=v0===25?20:25;if(alt[w])s+=`<path d="M${f1(X(0))} ${f1(Y(w))} L${f1(X(1))} ${f1(Y(w))} L${f1(X(1+w/10))} ${f1(Y(0))}" fill="none" stroke="#777" stroke-width="1.8" stroke-dasharray="5 4"/>`;
      if(t>0){s+=svgL(X(0),Y(v0),X(Math.min(t,1)),Y(v0),PH_V,3.2);if(t>1)s+=svgL(X(1),Y(v0),X(Math.min(t,te)),Y(U(t)),PH_V,3.2);s+=lfP(X,Y,[Math.min(t,te),U(t)],PH_V,5.2)}
      if(t>=1)s+=abT(X(0.5),Y(v0*0.55),v0+' m',{s:16,c:'#7d5a00'})+abT(X(0.5),Y(v0*0.55)+17,'Reaktion',{s:12,c:'#7d5a00'});if(steht)s+=abT(X(1.75),Y(v0*0.28),(v0===25?'31':'20')+' m',{s:16,c:'#922b21'})+abT(X(1.75),Y(v0*0.28)+17,'Bremsen',{s:12,c:'#922b21'});
      if(steht&&knapp){const tr=1+(25-Math.sqrt(125))/10;s+=lfP(X,Y,[tr,Math.sqrt(125)],'#4a235a',4.6)+abT(X(tr)+8,Y(Math.sqrt(125))-8,'beim Reh: 40 km/h',{s:13,a:'start',c:'#4a235a'})}
      return[s,`Auto mit ${Z(v0)} km/h, das Reh steht 50 Meter entfernt. ${steht?(knapp?'Das Auto steht erst nach 56 Metern: 25 Meter Reaktionsweg und 31 Meter Bremsweg. Das Reh ist weggesprungen.':'Das Auto steht nach 40 Metern: 20 Meter Reaktionsweg und 20 Meter Bremsweg. Das Reh lebt.'):t?`Weg bisher ${Math.round(st)} Meter.`:''}`]},
    text(t){const te=1+TB();return!t?[`Tom fährt ${Z(v0)} km/h, da steht ein Reh`,'Geht sich das aus? Was glaubst du?']:t<1?['Schrecksekunde','Das Auto fährt ungebremst weiter: Reaktionsweg.']:t<te?['Vollbremsung','In jeder Sekunde wird das Auto um 10 m/s langsamer.']:v0>20?['25 m + 31 m = 56 m, das ist zu weit','Nur weil das Reh wegspringt, passiert nichts. Vergleiche mit 72 km/h.']:['20 m + 20 m = 40 m, das geht sich aus','Nur 18 km/h weniger, aber beide Flächen sind kleiner und der Anhalteweg ist um 16 m kürzer.']}})}};

/* ---------- Bewegungen 2: Hammer und Feder auf der Erde und auf dem Mond ---------- */
ANIM.hammerfeder={unter:'Links die Erde mit Luft, rechts der Mond ohne Luft. Auf beiden werden Hammer und Feder gleichzeitig aus 1,2 m Höhe losgelassen (Zeitlupe).',init(box){
  const HE=1.2,Y=h=>234-h*92,HA=(x,y)=>phRe(x-11,y-13,22,10,'#566573',' rx="2" stroke="#1b2631"')+phRe(x-2,y-3,4,20,'#a0522d'),
    FE=(x,y,w)=>`<g transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(w)})"><path d="M0 -14 Q9 -4 1 13 Q-8 -2 0 -14 Z" fill="#fff" stroke="#5d6d7e" stroke-width="1.3"/><path d="M0 -12 L1 18" stroke="#5d6d7e" stroke-width="1.3"/></g>`;
  const tH=Math.sqrt(2*HE/10),tM=Math.sqrt(2*HE/1.6),VF=0.75,tF=1.75,hF=t=>HE-Math.max(0,VF*(t-0.075*(1-Math.exp(-t/0.075)))),TE=1.9;
  phSzene(box,{h:286,T:TE,tempo:0.5,start:'▶ Loslassen',mal(t,fertig,lauf){
      let s=phRe(0,0,178,250,'#d6eaf8')+phRe(182,0,178,250,'#17202a')+phRe(0,234,178,24,'#7dcea0')+phRe(182,234,178,24,'#b2babb');
      for(const[a,b]of[[200,30],[232,58],[318,64],[346,78],[300,46],[206,96],[338,130],[196,150]])s+=`<circle cx="${a}" cy="${b}" r="1.4" fill="#fff"/>`;s+=`<circle cx="334" cy="34" r="13" fill="#2e86c1"/><path d="M325 30 q6 -8 13 -5 q-2 6 -7 7 q-3 5 -6 -2 Z" fill="#58d68d"/>`;
      s+=svgT(89,20,'Erde: mit Luft',{s:14,b:1,a:'middle',c:'#1b4f72'})+svgT(190,20,'Mond: ohne Luft',{s:14,b:1,c:'#fff'});
      const zu=t<=0?[[-20,-5],[20,-5]]:[[-17,2],[17,2]];
      s+=phTomS(89,234,2.7,{arme:zu,mund:t>tH?'o':'lach'});
      /* Astronaut */
      s+=phTomS(271,234,2.7,{arme:zu,hemd:'#ecf0f1'}).replace(/stroke="#1b2631"/g,'stroke="#d5d8dc"')+`<circle cx="271" cy="109" r="29" fill="#aed6f1" fill-opacity=".35" stroke="#ecf0f1" stroke-width="5"/>`;
      const hE=Math.max(0,HE-5*t*t),hM=Math.max(0,HE-0.8*t*t),hf=Math.max(0,hF(t)),w=hf>0?Math.sin(t*9):0;
      s+=HA(33,Y(hE)-16)+FE(146+w*12,Y(hf)-(hf>0?17:5),hf>0?w*38:82);
      s+=HA(215,Y(hM)-16)+FE(326,Y(hM)-17,0);
      if(t>=tH)s+=svgT(34,Y(0)+18,'0,5 s',{s:13,b:1,a:'middle',c:PH_K});if(t>=tF)s+=svgT(140,Y(0)+18,'über 1,5 s',{s:13,b:1,a:'middle',c:PH_K});if(t>=tH&&t<tH+0.35)s+=svgT(36,Y(0)-36,'klong!',{s:14,b:1,a:'middle',c:PH_R});
      if(t>=tM)s+=svgT(215,Y(0)+18,'1,2 s',{s:13,b:1,a:'middle',c:PH_K})+svgT(326,Y(0)+18,'1,2 s',{s:13,b:1,a:'middle',c:PH_K});
      s+=svgT(180,278,'Zeit: '+phZ1(t)+' s',{s:15,b:1,a:'middle',c:'#333'});
      return[s,`Hammer und Feder fallen auf der Erde und auf dem Mond. ${fertig?'Auf der Erde war der Hammer lange vor der Feder am Boden, auf dem Mond kamen beide gleichzeitig nach 1,2 Sekunden an.':t?'Sie fallen gerade.':'Beide werden noch gehalten.'}`]},
    text(t,fertig){return!t?['Hammer und Feder, einmal mit Luft, einmal ohne','Wo kommen beide gleichzeitig an? Was glaubst du?']:fertig?['Ohne Luft fallen Hammer und Feder gleich schnell','Auf der Erde bremst die Luft die leichte Feder. Auf dem Mond fällt alles langsamer, aber Hammer und Feder gleich.']:t<tH?['Losgelassen!','Der Hammer ist rund 40-mal so schwer wie die Feder.']:t<tM?['Auf der Erde ist der Hammer schon unten','Die Feder schwebt noch. Und auf dem Mond?']:['Auf dem Mond: beide gleichzeitig unten','Ohne Luft wird die Feder nicht gebremst.']}})}};

/* ---------- Bewegungen 2: Wasserbombe von der Brücke, Höhe im Diagramm = Höhe im Bild ---------- */
ANIM.fallen={unter:'Tom lässt von einer 20 m hohen Brücke eine Wasserbombe fallen (g = 10 m/s², ohne Luftwiderstand). Wasserbombe und Punkt im Diagramm sind immer gleich hoch: Das Diagramm zieht den Fall nach der Zeit auseinander.',init(box){
  const Y=s=>62+s*12.4,X=t=>156+t*92,XB=94;
  phSzene(box,{h:348,T:2,tempo:0.4,start:'▶ Fallen lassen',mal(t,fertig,lauf){const st=5*t*t;const wy=Y(20);let s=phRe(0,0,132,wy,'#eaf2f8')+phRe(0,wy,132,26,'#85c1e9')+`<path d="M0 ${f1(wy-10)} Q66 ${f1(wy-24)} 132 ${f1(wy-8)} L132 ${f1(wy)} L0 ${f1(wy)} Z" fill="#a9dfbf"/>`;
      /* Brücke mit Pfeiler */
      s+=`<path d="M0 64 L78 64 L78 72 Q34 76 30 150 L33 ${f1(wy+6)} L0 ${f1(wy+6)} Z" fill="#c8bfb5" stroke="#8d7f70" stroke-width="1.2"/>`+phRe(0,58,80,7,'#8d7f70');for(let i=0;i<7;i++){const y=92+i*32;if(y<wy-4)s+=svgL(1,y,i<2?38-i*5:30,y,'#a89b8c',1)}for(let i=0;i<4;i++)s+=svgL(6+i*13,58,6+i*13,40,'#8d7f70',2);s+=svgL(2,40,47,40,'#8d7f70',2.4);
      s+=phTomS(61,58,0.95,{arme:t>0?[[-9,8],[24,12]]:[[-9,8],[34,24]],mund:fertig?'o':'lach'});
      /* Mia im Boot mit Regenschirm */
      const bs=Math.sin(t*3)*1.2;s+=`<g transform="translate(0 ${f1(bs)})">`+qgMia(44,wy+4,0.6)+svgL(53,wy-19,53,wy-46,PH_K,1.8)+`<path d="M32 ${f1(wy-42)} Q53 ${f1(wy-68)} 74 ${f1(wy-42)} Q67 ${f1(wy-47)} 60 ${f1(wy-42)} Q53 ${f1(wy-47)} 46 ${f1(wy-42)} Q39 ${f1(wy-47)} 32 ${f1(wy-42)} Z" fill="#e74c3c" stroke="${PH_K}" stroke-width="1"/><path d="M24 ${f1(wy-7)} L70 ${f1(wy-7)} Q66 ${f1(wy+8)} 58 ${f1(wy+8)} L34 ${f1(wy+8)} Q27 ${f1(wy+8)} 24 ${f1(wy-7)} Z" fill="#a0522d" stroke="#6e3517" stroke-width="1.2"/></g>`;
      for(const[a,b]of[[6,14],[84,16],[30,20],[108,12]])s+=`<path d="M${a} ${f1(wy+b)} q5 -4 10 0 q5 4 10 0" stroke="#fff" stroke-width="1.3" fill="none"/>`;
      /* Diagramm: Fallweg nach unten */
      for(let i=0;i<=4;i++)s+=svgL(X(i/2),Y(0),X(i/2),Y(20),'#e3e3e3',1)+(i?svgT(X(i/2),Y(0)-9,abZ(i/2),{s:13,a:'middle',c:'#555'}):'');
      for(let m=0;m<=20;m+=5)s+=svgL(X(0),Y(m),X(2),Y(m),'#e3e3e3',1)+svgT(X(0)-5,Y(m)+4.5,m,{s:13,a:'end',c:'#555'});
      s+=phPf(X(0),Y(0),X(0),Y(20)+17,'#222',1.5)+phPf(X(0),Y(0),X(2)+17,Y(0),'#222',1.5)+svgT(X(2)+17,Y(0)-26,'Zeit t in s',{s:14,a:'end'})+svgT(X(0)+9,Y(20)+20,'Fallweg s in m',{s:14});
      const n=Math.floor(t*2+1e-9);
      for(let i=1;i<=n;i++){const z=5*(i/2)**2;s+=svgL(XB+9,Y(z),X(i/2),Y(z),'#f0b27a',1.4,'4 4')+`<circle cx="${XB}" cy="${f1(Y(z)-(i===4?6:0))}" r="8" fill="#5dade2" opacity="${i===4&&fertig?0:0.4}"/>`}
      let d='';for(let u=0;u<t;u+=0.04)d+=(d?'L':'M')+f1(X(u))+' '+f1(Y(5*u*u))+' ';if(t>0)s+=`<path d="${d}L${f1(X(t))} ${f1(Y(st))}" fill="none" stroke="${PH_W}" stroke-width="3.2"/>`;
      for(let i=1;i<=n;i++){const z=5*(i/2)**2;s+=lfP(X,Y,[i/2,z],PH_W,4.4)+abT(X(i/2)+(i===4?-9:11),Y(z)+(i===4?-8:2),abZ(z)+' m',{s:14,c:PH_W,a:i===4?'end':'start'})}
      if(!fertig){if(t>0)s+=svgL(XB+9,Y(st),X(t),Y(st),PH_W,1.8);s+=lfP(X,Y,[t,st],PH_W,5.6);
        s+=`<circle cx="${XB}" cy="${f1(Y(st))}" r="8.5" fill="#3498db" stroke="#1b4f72" stroke-width="1.4"/><path d="M${XB-3} ${f1(Y(st)-8)} l3 -5 l3 5 Z" fill="#1b4f72"/>`;if(t>0.12)s+=phPf(XB,Y(st)+10,XB,Math.min(Y(st)+10+t*24,Y(20)+22),PH_V,3.4)}
      else{for(const[a,b]of[[-22,-14],[-12,-24],[0,-29],[12,-24],[22,-14]])s+=svgL(XB+a*0.45,Y(20)+b*0.45,XB+a,Y(20)+b,'#3498db',3);s+=`<ellipse cx="${XB}" cy="${f1(Y(20)+4)}" rx="22" ry="5" fill="#d6eaf8" stroke="#2e86c1" stroke-width="1.4"/>`+svgT(XB+4,Y(20)-66,'platsch!',{s:14,b:1,a:'middle',c:'#1b4f72',bg:'#eaf2f8'})}
      return[s,`Brücke, 20 Meter über dem Fluss. Die Wasserbombe ist nach ${abZ(n/2)} Sekunden ${abZ(5*(n/2)**2)} Meter gefallen und ${abZ(5*n)} Meter pro Sekunde schnell. Im Diagramm entsteht eine nach unten gekrümmte Linie, eine halbe Parabel.`]},
    text(t,fertig){const n=Math.floor(t*2+1e-9)/2;return!t?['Nach 2 s klatscht die Wasserbombe auf','Wo ist sie nach 1 s? Auf halber Höhe? Was glaubst du?']:fertig?['Doppelte Zeit, vierfacher Fallweg','Nach 1 s sind es 5 m, nach 2 s 20 m. Sie trifft mit 20 m/s auf, das sind 72 km/h.']:n?[`Nach ${abZ(n)} s: ${abZ(5*n*n)} m tief und ${abZ(10*n)} m/s schnell`,'Der blaue Pfeil (Geschwindigkeit) wird immer länger, die Abstände werden immer größer.']:['Losgelassen!','Am Anfang ist sie noch langsam.']}})}};

/* ---------- Bewegungen 2: Fallschirmsprung mit Kraftpfeilen und v-t-Diagramm ---------- */
ANIM.fallschirm={unter:'Tom springt mit dem Fallschirm. Grün die Gewichtskraft F_G, rot der Luftwiderstand F_Luft, rechts entsteht gleichzeitig das Geschwindigkeit-Zeit-Diagramm. Nach 12 s öffnet er den Schirm.',init(box){
  const D=0.02,V=[],R=[],W=[];let v=0,w=0;for(let i=0;i<=22/D;i++){const f=Math.min(1,Math.max(0,(i*D-12)/3.5)),r=v*v/(2500*Math.pow(0.01,f));V.push(v);R.push(r);W.push(w);v+=10*(1-r)*D;w+=v*D}
  const TE=22,XF=58,X=t=>176+t*7.6,Y=q=>276-q*3.7;
  phSzene(box,{h:318,T:TE,tempo:1.6,start:'▶ Springen',mal(t,fertig,lauf){const i=Math.min(V.length-1,Math.round(t/D)),vt=V[i],r=R[i],offen=Math.min(1,Math.max(0,(t-12)/2.4)),bod=Math.max(0,(W[W.length-1]-W[i])*3.2)+16,yF=176;
      let s=`<defs><clipPath id="phfs"><rect x="0" y="0" width="140" height="296"/></clipPath></defs><g clip-path="url(#phfs)">`+phRe(0,0,140,296,'#d6eaf8');
      const wo=(a,b,k)=>{const y=((b-W[i]*2.2*k)%360+360)%360-30;return`<g fill="#fff"><ellipse cx="${a}" cy="${f1(y)}" rx="22" ry="9"/><ellipse cx="${a-9}" cy="${f1(y-7)}" rx="12" ry="9"/><ellipse cx="${a+8}" cy="${f1(y-5)}" rx="11" ry="8"/></g>`};s+=wo(28,60,1)+wo(118,170,1)+wo(40,270,1)+wo(104,330,1);
      if(lauf&&vt>12)for(const[a,b]of[[14,20],[88,120],[132,60],[24,200]]){const y=((b-W[i]*4)%320+320)%320;s+=svgL(a,y,a,y-vt*0.7,'#fff',2)}
      if(bod<120)s+=phRe(0,yF+22+bod,140,140,'#7dcea0');
      if(offen>0){const b=12+offen*36,h=10+offen*22,yk=yF-60-offen*40;s+=svgL(XF-b,yk+h*0.4,XF-4,yF-24,PH_K,1.1)+svgL(XF+b,yk+h*0.4,XF+4,yF-24,PH_K,1.1)+svgL(XF,yk+h*0.3,XF,yF-24,PH_K,1.1)+`<path d="M${f1(XF-b)} ${f1(yk+h*0.4)} Q${XF} ${f1(yk-h*1.5)} ${f1(XF+b)} ${f1(yk+h*0.4)} Q${f1(XF+b*0.66)} ${f1(yk+h*0.1)} ${f1(XF+b*0.33)} ${f1(yk+h*0.4)} Q${XF} ${f1(yk+h*0.1)} ${f1(XF-b*0.33)} ${f1(yk+h*0.4)} Q${f1(XF-b*0.66)} ${f1(yk+h*0.1)} ${f1(XF-b)} ${f1(yk+h*0.4)} Z" fill="#e67e22" stroke="#a04000" stroke-width="1.4"/>`}
      s+=phTomS(XF,yF+22,0.96,{arme:offen>0?[[-8,-14],[8,-14]]:[[-15,-9],[15,-9]],mund:t>0&&t<4||t>12&&t<14?'o':'lach'});
      if(!fertig&&t>0&&offen<=0)s+=`<path d="M${XF-5} ${yF-12} q-10 -10 -4 -${f1(8+vt*0.35)}" stroke="${PH_R}" stroke-width="3.4" fill="none" stroke-linecap="round"/>`;
      s+=phPf(114,yF+4,114,yF+56,PH_G,4.4)+phPf(114,yF-2,114,yF-2-r*52,PH_R,4.4)+`<circle cx="114" cy="${yF+1}" r="3.6" fill="${PH_K}"/>`+svgT(103,yF+48,'F_G',{s:15,b:1,a:'end',c:PH_G,bg:'#fff'});if(r>0.12)s+=svgT(136,Math.max(16,yF-8-r*52),'F_Luft',{s:15,b:1,a:'end',c:PH_R,bg:'#fff'});
      s+='</g>';
      for(let q=0;q<=20;q+=4)s+=svgL(X(q),Y(0),X(q),Y(60),'#e3e3e3',1)+svgT(X(q),Y(0)+17,q,{s:13,a:'middle',c:'#555'});for(let q=0;q<=60;q+=10)s+=svgL(X(0),Y(q),X(22),Y(q),'#e3e3e3',1)+(q?svgT(X(0)-5,Y(q)+4.5,q,{s:13,a:'end',c:'#555'}):'');
      s+=phPf(X(0),Y(0),X(22)+14,Y(0),'#222',1.5)+phPf(X(0),Y(0),X(0),Y(60)-16,'#222',1.5)+svgT(X(22)+12,Y(0)+35,'Zeit t in s',{s:14,a:'end'})+svgT(X(0)+9,Y(60)-8,'v in m/s',{s:14});
      if(t>1.5){const g=Math.min(6,t);s+=svgL(X(0),Y(0),X(g),Y(10*g),'#999',1.8,'6 5');if(t>6)s+=svgT(X(6)+7,Y(60)+12,'ohne Luft',{s:13,c:'#666'})}
      if(t>12)s+=svgL(X(12),Y(0),X(12),Y(V[Math.round(12/D)]),'#a04000',1.4,'3 4');
      let d='';for(let q=0;q<=i;q+=6)d+=(d?'L':'M')+f1(X(q*D))+' '+f1(Y(V[q]))+' ';if(t>0)s+=`<path d="${d}L${f1(X(t))} ${f1(Y(vt))}" fill="none" stroke="${PH_V}" stroke-width="3.2" stroke-linejoin="round"/>`;s+=lfP(X,Y,[t,vt],PH_V,5.4);
      if(t>10)s+=abT(X(10.6),Y(50)-9,'50 m/s',{s:14,c:PH_V});if(t>14)s+=abT(X(12)+7,Y(22),'Schirm auf',{s:13,c:'#a04000',a:'start'}).replace(f1(X(12)+7),f1(X(14)+4));if(t>19)s+=abT(X(19.6),Y(5)-9,'5 m/s',{s:14,c:PH_V});
      return[s,`Fallschirmsprung nach ${Math.round(t)} Sekunden: Geschwindigkeit rund ${Math.round(vt)} Meter pro Sekunde. ${t<9?'Der Luftwiderstand ist kleiner als die Gewichtskraft.':t<12?'Der Luftwiderstand ist gleich groß wie die Gewichtskraft.':t<17.5?'Der Schirm ist offen, der Luftwiderstand ist größer als die Gewichtskraft.':'Wieder sind beide Kräfte gleich groß.'}`]},
    text(t,fertig){return!t?['Tom ist gerade aus dem Flugzeug gesprungen','Wird er bis zum Öffnen des Schirms immer schneller? Achte auf den roten Pfeil.']:fertig?['Er landet mit nur 5 m/s','Zweimal waren die Kräfte im Gleichgewicht: bei 50 m/s ohne Schirm und bei 5 m/s mit Schirm.']:t<9?['F_Luft kleiner als F_G: Er wird schneller','Je schneller er fällt, desto größer wird der Luftwiderstand.']:t<12?['F_Luft = F_G: Die Geschwindigkeit bleibt gleich','Endgeschwindigkeit rund 50 m/s, das sind 180 km/h.']:t<17.5?['Schirm auf! F_Luft größer als F_G: Er wird langsamer','Er fällt weiter nach unten, aber gebremst.']:['Wieder F_Luft = F_G','Jetzt sinkt er gleichmäßig mit 5 m/s.']}})}};

/* ---------- Bewegungen 2: fallen lassen und waagrecht werfen ---------- */
ANIM.wurfpaar={unter:'Mia lässt den blauen Ball fallen und wirft im selben Moment den roten waagrecht weg, aus 5 m Höhe. Alle 0,2 s bleibt ein blasses Bild stehen. Der Schatten zeigt die waagrechte Bewegung allein.',init(box){
  let v0=4;const XA=70,X=m=>88+m*41,Y=h=>262-h*40;
  phSzene(box,{h:300,T:1,tempo:0.28,start:'▶ Gleichzeitig los',akt:1,wahl:[['Wurf mit 2 m/s',()=>{v0=2}],['4 m/s',()=>{v0=4}],['6 m/s',()=>{v0=6}]],mal(t,fertig,lauf){const h=5-5*t*t;let s=phRe(0,0,360,262,'#eaf2f8')+phRe(0,262,360,38,'#a9dfbf')+svgL(0,262,360,262,PH_G,2);
      s+=phRe(0,Y(5)+8,46,Y(0)-Y(5)-8,'#d7ccc8',' stroke="#8d6e63"')+phRe(0,Y(5)+4,52,6,'#8d6e63');for(let i=0;i<3;i++)s+=phRe(14,96+i*54,18,26,'#90caf9',' stroke="#8d6e63"');
      s+=qgMia(36,Y(5)+4,0.92)+(t>0?'':svgL(36,Y(5)-27,62,Y(5)-9,PH_K,2.2));
      const n=Math.floor(t*5+1e-9),B=(x,y,c,r,o)=>`<circle cx="${f1(x)}" cy="${f1(y)}" r="${r}" fill="${c}"${o?` opacity="${o}"`:''}/>`,re=7;
      for(let i=1;i<=n;i++){const u=i/5,q=5-5*u*u;s+=svgL(XA+9,Y(q)-re,X(v0*u)-8,Y(q)-re,'#95a5a6',1.4,'4 4')+B(XA,Y(q)-re,PH_V,6,0.35)+B(X(v0*u),Y(q)-re,PH_R,6,0.35)+svgL(X(v0*u),268,X(v0*u),276,'#555',2)}
      if(t>0)s+=svgL(X(0),272,X(v0*t),272,'#7b241c',2)+svgL(X(0),268,X(0),276,'#555',2);
      let d='';for(let u=0;u<=t;u+=0.03)d+=(d?'L':'M')+f1(X(v0*u))+' '+f1(Y(5-5*u*u)-re)+' ';if(t>0)s+=`<path d="${d}" fill="none" stroke="${PH_R}" stroke-width="1.6" opacity=".6"/>`;
      s+=`<ellipse cx="${f1(X(v0*t))}" cy="272" rx="9" ry="3.6" fill="#7b241c" opacity=".55"/>`+B(XA,Y(h)-re,PH_V,re)+B(X(v0*t),Y(h)-re,PH_R,re);
      if(!fertig&&t>0.05)s+=phPf(X(v0*t),Y(h)-re,X(v0*t)+v0*8,Y(h)-re,PH_R,2.6)+phPf(X(v0*t),Y(h)-re,X(v0*t),Y(h)-re+t*34,PH_V,2.6)+phPf(XA,Y(h)-re,XA,Y(h)-re+t*34,PH_V,2.6);
      if(fertig)s+=svgT(XA+2,Y(0)-26,'plopp!',{s:14,b:1,a:'middle',c:PH_V,bg:'#eaf2f8'})+svgT(X(v0)+(v0>5?-14:0),Y(0)-26,'plopp!',{s:14,b:1,a:'middle',c:PH_R,bg:'#eaf2f8'})+svgT((X(0)+X(v0))/2,293,v0+' m',{s:14,b:1,a:'middle',c:'#7b241c'});
      s+=svgT(332,20,`t = ${phZ1(t)} s`,{s:15,b:1,a:'end',c:'#333'})+(t>0?'':svgT(332,40,'Höhe 5 m',{s:14,a:'end',c:'#333'}));
      return[s,`Balkon in 5 Metern Höhe. Der blaue Ball fällt senkrecht, der rote wird mit ${v0} Metern pro Sekunde waagrecht geworfen. ${fertig?`Beide landen gleichzeitig nach 1 Sekunde, der rote ${v0} Meter weiter weg.`:'Beide sind in jedem Moment gleich hoch.'}`]},
    text(t,fertig){return!t?['Welcher Ball ist zuerst unten?','Entscheide dich, dann drück auf den Knopf.']:fertig?[`Beide nach 1 s unten, der rote ${v0} m weiter weg`,v0===4?'Probiere ein anderes Tempo: Ändert sich die Fallzeit?':v0===2?'Langsamer geworfen: gleiche Fallzeit, halbe Weite.':'Kräftiger geworfen: gleiche Fallzeit, größere Weite.']:['In jedem Moment gleich hoch','Der blaue Pfeil (nach unten) wird bei beiden gleich länger, der rote (zur Seite) bleibt gleich lang.']}})}};

/* ---------- Bewegungen 2: drei Würfe mit 30°, 45° und 60° gleichzeitig ---------- */
ANIM.wurfdrei={unter:'Tom schießt drei Bälle gleichzeitig mit 10 m/s ab: 30° (grün), 45° (rot) und 60° (blau). Zeitlupe, ohne Luftwiderstand.',init(box){
  const L=[[30,PH_G,'30°'],[45,PH_R,'45°'],[60,PH_V,'60°']].map(([w,c,n])=>{const r=w*Math.PI/180;return{w,c,n,vx:10*Math.cos(r),vy:10*Math.sin(r),T:2*Math.sin(r),b:20*Math.sin(r)*Math.cos(r)}}),X=m=>40+m*29,Y=h=>172-h*29,TE=1.85;
  phSzene(box,{h:226,T:TE,tempo:0.4,start:'▶ Alle drei schießen',mal(t,fertig,lauf){let s=phRe(0,0,360,172,'#eaf2f8')+phRe(0,172,360,54,'#a9dfbf')+svgL(0,172,360,172,PH_G,2);
      for(let m=0;m<=10;m+=2)s+=svgL(X(m),172,X(m),179,'#1d6b3a',1.6)+svgT(X(m),193,m+(m===10?' m':''),{s:13,a:'middle',c:'#145a32'});
      s+=phTomS(22,174,0.98,{lauf:t>0&&t<0.35?1.4:null,mund:fertig||!t?'lach':'o'});
      for(const b of L){const P=u=>[X(b.vx*u),Y(b.vy*u-5*u*u)],te=Math.min(t,b.T);let d='';for(let u=0;u<te;u+=0.03){const q=P(u);d+=(d?'L':'M')+f1(q[0])+' '+f1(q[1])+' '}const q=P(te);if(t>0)s+=`<path d="${d}L${f1(q[0])} ${f1(q[1])}" fill="none" stroke="${b.c}" stroke-width="2.4" opacity=".75"/>`;
        for(let u=0.2;u<te-1e-9;u+=0.2){const z=P(u);s+=`<circle cx="${f1(z[0])}" cy="${f1(z[1])}" r="3" fill="${b.c}" opacity=".5"/>`}
        if(!t)s+=phPf(X(0),Y(0),X(0)+b.vx*6.6,Y(0)-b.vy*6.6,b.c,2.6)+svgT(X(0)+b.vx*6.6+7,Y(0)-b.vy*6.6+(b.w===60?-3:5),b.n,{s:14,b:1,c:b.c});
        s+=`<circle cx="${f1(q[0])}" cy="${f1(q[1]-(te>=b.T?5:0))}" r="6" fill="${b.c}"/>`}
      if(t>0.75)s+=abT(X(4.33),Y(1.25)+20,'30°',{s:15,c:PH_G})+abT(X(5),Y(2.5)-8,'45°',{s:15,c:PH_R})+abT(X(3.2),Y(3.75)+(t>1.3?-8:-8),'60°',{s:15,c:PH_V});
      if(t>=L[0].T)s+=svgT(X(8.66)-4,212,'8,7 m',{s:14,b:1,a:'middle',c:'#145a32'});if(t>=L[1].T)s+=svgT(X(10)+6,212,'10 m',{s:14,b:1,a:'middle',c:PH_R});
      s+=svgT(332,20,`t = ${phZ1(t)} s`,{s:15,b:1,a:'end',c:'#333'});
      return[s,`Drei schiefe Würfe mit 10 Metern pro Sekunde. ${fertig?'45 Grad: 10 Meter weit. 30 Grad und 60 Grad: beide 8,7 Meter weit, der steile Wurf ist aber länger in der Luft.':t?'Die Bälle fliegen.':'Pfeile zeigen die Abwurfrichtungen 30, 45 und 60 Grad.'}`]},
    text(t,fertig){return!t?['Drei Bälle, gleich schnell abgeschossen','Welcher fliegt am weitesten? Welcher ist am längsten in der Luft?']:fertig?['Am weitesten: 45°. Gleich weit: 30° und 60°','Der steile Wurf (60°) landet an derselben Stelle wie der flache (30°), aber erst nach 1,7 s statt nach 1 s.']:t<1?['Alle drei sind in der Luft','Der steile Ball steigt am höchsten.']:t<1.42?['30° ist nach 1 s gelandet: 8,7 m','Der flache Ball ist als Erster unten.']:['45° ist nach 1,4 s gelandet: 10 m','Der steile Ball ist noch in der Luft.']}})}};

/* ---------- Kräfte 2: Wippe, Drehmoment als Balken ---------- */
ANIM.wippen={unter:'Tom (400 N) sitzt links, 1,5 m von der Mitte. Der andere rutscht, bis die Wippe waagrecht steht. Unten die beiden Drehmomente M = F · r.',init(box){
  let F=600;const TE=4,SK=62,CX=180,CY=118,RT=1.5,MT=600,r0=()=>F===300?0.5:F===800?1.75:2.25,rg=()=>MT/F,r=t=>{const q=Math.min(1,t/(TE-0.3)),z=q*q*(3-2*q);return r0()+(rg()-r0())*z};
  phSzene(box,{h:298,T:TE,tempo:0.9,start:'▶ Rutschen',akt:0,wahl:[['Mia (600 N)',()=>{F=600}],['Schwester (300 N)',()=>{F=300}],['Mia mit Rucksack (800 N)',()=>{F=800}]],mal(t,fertig){const R=fertig?rg():r(t),M=F*R,D=M-MT,w=fertig?0:Math.max(-12,Math.min(12,D/45)),kl=F===300,rot=s=>`<g transform="rotate(${f1(w)} ${CX} ${CY})">${s}</g>`;
      let s=phRe(0,0,360,152,'#eaf2f8')+phRe(0,152,360,14,'#a9dfbf')+svgP([[CX-18,152],[CX+18,152],[CX,CY+2]],'#8d6e63');
      let b=phRe(CX-2.6*SK,CY-4,5.2*SK,8,'#ffb300',' rx="3"');for(let q=-2.5;q<=2.5;q+=0.5)b+=svgL(CX+q*SK,CY-4,CX+q*SK,CY+(q%1?0:4),'#8d6e63',q%1?1:2);
      b+=phTomS(CX-RT*SK,CY-4,1,{mund:w>4?'o':'lach'});const xM=CX+R*SK;if(F===800)b+=phRe(xM+5,CY-48,15,24,'#6e2c00',' rx="4"');
      b+=`<g transform="translate(${f1(2*xM)} 0) scale(-1 1)">${phTomS(xM,CY-4,kl?.78:1,{hemd:kl?'#16a085':'#8e44ad',haar:'#6e2c00',mund:w<-4?'o':'lach'})}</g>`;s+=rot(b);
      const BX=70,BB=0.17;s+=svgT(6,196,'Tom',{s:14.5,b:1})+phRe(BX,181,MT*BB,22,'#2874a6')+svgT(BX+MT*BB+8,197,'400 · 1,5 = 600 N·m',{s:14,b:1,c:'#1f618d'});
      const C=kl?'#117864':'#6c3483';s+=svgT(6,232,kl?'Schw.':'Mia',{s:14.5,b:1})+phRe(BX,217,M*BB,22,kl?'#16a085':'#8e44ad')+(fertig?svgT(BX+MT*BB+8,233,`${F} · ${abZ(rg(),2)} = 600 N·m`,{s:14,b:1,c:C}):'')+svgL(BX+MT*BB,176,BX+MT*BB,244,'#333',1.6,'4 4')+svgT(BX,261,'Drehmoment M',{s:13.5,c:'#444'});
      return[phAnz(2,122,'r Tom','1,50','m',PH_W)+phAnz(kl?170:198,kl?158:130,kl?'r Schwester':'r Mia',(fertig?rg():Math.round(R*20)/20).toFixed(2).replace('.',','),'m',PH_W)+phAb(26,s),`Wippe: Tom sitzt links mit 400 Newton 1,5 Meter von der Mitte. Rechts ${F} Newton im Abstand ${abZ(R,2)} Meter. ${fertig?'Die Wippe steht waagrecht, beide Drehmomente sind 600 Newtonmeter.':D>0?'Rechts ist das Drehmoment größer, die Wippe kippt nach rechts.':'Links ist das Drehmoment größer, die Wippe kippt nach links.'}`]},
    text(t,fertig){const w=F===300?'Die Schwester ist leicht':F===800?'Mia hat einen schweren Rucksack':'Mia ist schwerer als Tom';return!t?[w,'Muss sie näher zur Mitte oder weiter weg sitzen als Tom?']:fertig?['Gleichgewicht: Beide Drehmomente sind gleich groß',F===300?'Halb so viel Kraft wie Mia, dafür doppelt so weit weg.':'Größere Kraft, dafür näher bei der Mitte.']:[r0()>rg()?'Ihr Drehmoment ist zu groß, sie rutscht nach innen':'Ihr Drehmoment ist zu klein, sie rutscht nach außen','Der untere Balken muss genauso lang werden wie der obere.']}})}};

/* ---------- Impuls 1: Autodrom, Impuls als Bausteine ---------- */
function phAutodrom(x,y,c,o){/* linke untere Ecke, 52 breit */return phTomS(x+24,y-2,.86,{hemd:o.hemd,haar:o.haar,mund:o.mund,arme:[[11,3],[9,8]]})+svgL(x+4,y-14,x+4,y-58,'#7f8c8d',2)+phRe(x+3,y-22,46,18,c,' rx="8"')+phRe(x,y-8,52,7,'#1b2631',' rx="3.5"')}
ANIM.autodrom={unter:'Autodrom: Tom fährt mit 3 m/s auf Mias stehenden Wagen auf. Unten der Impuls in Bausteinen zu je 100 kg·m/s. Beim Stoß wandern Bausteine von Tom zu Mia.',init(box){
  const L=[{m:100,a:2,b:2,n:'Die Wagen verhaken sich'},{m:100,a:1,b:4,n:'Die Wagen prallen ab'},{m:200,a:0,b:3,n:'Beide gleich schwer'}];let q=L[0];const TS=1.5,TE=3.5,K=17,X1=16,Y=72;
  phSzene(box,{h:214,T:TE,tempo:0.85,start:'▶ Losfahren',akt:0,wahl:[['verhaken sich',()=>{q=L[0]}],['prallen ab',()=>{q=L[1]}],['Mia gleich schwer',()=>{q=L[2]}]],mal(t,fertig){const g=Math.max(0,t-TS),nach=t>=TS,x1=X1+Math.min(t,TS)*3*K+g*q.a*K,xc=X1+TS*3*K+52,x2=xc+g*q.b*K,f=Math.max(0,Math.min(1,g/0.45));
      let s=phRe(0,0,360,Y,'#fdf2e9')+phRe(0,Y,360,8,'#aab7b8')+phAutodrom(x1,Y,'#2874a6',{mund:g>0&&g<1?'o':'lach'})+`<g transform="translate(${f1(2*x2+52)} 0) scale(-1 1)">${phAutodrom(x2,Y,'#8e44ad',{hemd:'#8e44ad',haar:'#6e2c00',mund:g>0&&g<1?'o':'lach'})}</g>`;
      s+=svgT(x1+26,Y+24,'200 kg',{s:14,b:1,a:'middle',c:'#1f618d'})+svgT(x2+26,Y+24,q.m+' kg',{s:14,b:1,a:'middle',c:'#6c3483'});
      const BX=64,B=40,y1=108,y2=140,na=2*q.a,nb=6-na,bl=(x,y,c)=>phRe(x+1,y,B-2,22,c,' rx="3"');s+=svgT(8,y1+16,'Tom',{s:14.5,b:1})+svgT(8,y2+16,'Mia',{s:14.5,b:1})+phRe(BX,y1,6*B,22,'#f2f4f4')+phRe(BX,y2,6*B,22,'#f2f4f4');
      for(let i=0;i<na;i++)s+=bl(BX+i*B,y1,'#2874a6');for(let i=0;i<nb;i++)s+=bl(BX+(na+i)*B-na*B*f,y1+(y2-y1)*f,f>0.5?'#8e44ad':'#2874a6');
      s+=svgT(BX,178,`Summe: ${f>0&&f<1?'600':nach?`${na*100} + ${nb*100} = 600`:'600 + 0 = 600'} kg·m/s`,{s:14.5,b:1,c:'#1b2631'});
      return[phAnz(2,112,'v Tom',nach?q.a:3,'m/s',PH_V)+phAnz(120,112,'v Mia',nach?q.b:0,'m/s',PH_V)+phAb(26,s),`Zwei Autodromwagen. ${nach?`Nach dem Stoß fährt Tom mit ${q.a} und Mia mit ${q.b} Metern pro Sekunde. Toms Impuls ist ${na*100}, Mias Impuls ${nb*100}, zusammen 600 Kilogramm mal Meter pro Sekunde.`:'Tom fährt mit 3 Metern pro Sekunde auf Mias stehenden Wagen zu, sein Impuls ist 600.'}`]},
    text(t,fertig){return!t?[q.n,'Wie schnell sind die beiden danach? Was glaubst du?']:t<TS?['Vorher: 200 · 3 + '+q.m+' · 0 = 600','Tom hat alle Bausteine, Mia steht noch.']:[`Nachher: 200 · ${q.a} + ${q.m} · ${q.b} = 600`,q===L[0]?'Beide fahren gemeinsam weiter. Kein Baustein geht verloren.':q===L[1]?'Mias leichter Wagen wird schneller, als Tom vorher war.':'Tom bleibt stehen, Mia fährt mit seinem Tempo weiter.']}})}};

/* ---------- Drehbewegungen: Kettenkarussell von oben ---------- */
const phOben=(x,y,w,c,h)=>`<g transform="translate(${f1(x)} ${f1(y)}) rotate(${f1(w)})"><ellipse rx="6" ry="12" fill="${c}"/><circle r="6.5" fill="${h||'#1b2631'}"/></g>`;/* Mensch von oben, schaut nach rechts */
ANIM.kreisen={unter:'Kettenkarussell von oben. Tom sitzt 10 m, Mia 5 m von der Mitte. Orange der zurückgelegte Weg, blau die Geschwindigkeit.',init(box){
  const TE=6.28,CX=118,CY=108,K=9.2;
  phSzene(box,{h:252,T:TE,tempo:1,start:'▶ Eine Runde',mal(t,fertig){const w=-Math.min(t,TE),u=Math.min(1,t/TE),P=(r,a)=>[CX+r*K*Math.cos(a),CY+r*K*Math.sin(a)];let s=phRe(0,0,360,216,'#eef6ee')+`<circle cx="${CX}" cy="${CY}" r="${10*K}" fill="#fff" stroke="#ccd1d1" stroke-width="2"/><circle cx="${CX}" cy="${CY}" r="${5*K}" fill="none" stroke="#ccd1d1" stroke-width="2"/>`;
      const bog=(r)=>{if(u<=0)return'';if(u>=1)return`<circle cx="${CX}" cy="${CY}" r="${r*K}" fill="none" stroke="${PH_W}" stroke-width="5"/>`;const a=P(r,0),b=P(r,w);return`<path d="M${f1(a[0])} ${f1(a[1])} A${r*K} ${r*K} 0 ${u>0.5?1:0} 0 ${f1(b[0])} ${f1(b[1])}" fill="none" stroke="${PH_W}" stroke-width="5"/>`};
      s+=bog(10)+bog(5);const A=P(10,w),B=P(5,w),rx=-Math.sin(w)*-1,tx=Math.sin(w),ty=-Math.cos(w);s+=svgL(CX,CY,A[0],A[1],'#7f8c8d',2)+`<circle cx="${CX}" cy="${CY}" r="9" fill="#c0392b"/>`;
      const gr=Math.atan2(ty,tx)*180/Math.PI;s+=phPf(B[0],B[1],B[0]+tx*26,B[1]+ty*26,PH_V,4.6)+phPf(A[0],A[1],A[0]+tx*52,A[1]+ty*52,PH_V,4.6)+phOben(B[0],B[1],gr,'#8e44ad','#6e2c00')+phOben(A[0],A[1],gr,'#2874a6');
      const BX=236,H=150,y0=196;[['Tom',62.8,BX+10],['Mia',31.4,BX+66]].forEach(([n,W,x])=>{const h=W*u*H/70;s+=phRe(x,y0-H,34,H,'#fff')+phRe(x,y0-h,34,h,PH_W)+svgT(x+17,y0+15,n,{s:14,b:1,a:'middle'})+(fertig?abT(x+17,y0-h-6,W.toFixed(1).replace('.',',')+' m',{s:13.5,a:'middle',c:'#a04000'}):'')});s+=svgT(BX+56,32,'Weg',{s:14,b:1,a:'middle',c:'#a04000'});
      return[phAnz(2,82,'t',(Math.round(t*100)/100).toFixed(2).replace('.',','),'s','#333')+phAnz(88,112,'v Tom','10','m/s',PH_V)+phAnz(204,106,'v Mia','5','m/s',PH_V)+phAb(26,s),`Karussell von oben. Tom fährt außen, Mia innen auf halbem Radius. ${fertig?'Beide haben eine Runde geschafft, Tom 62,8 Meter, Mia 31,4 Meter.':'Beide drehen sich gemeinsam.'}`]},
    text(t,fertig){return!t?['Tom außen, Mia innen','Wer ist schneller? Oder beide gleich?']:fertig?['Gleiche Zeit für eine Runde, doppelter Weg','Tom ist außen doppelt so schnell wie Mia.']:['Beide drehen sich gleich schnell','Tom muss in derselben Zeit aber den größeren Kreis schaffen.']}})}};
ANIM.kettereisst={unter:'Kettenkarussell von oben. Blau die Geschwindigkeit, grün die Kraft der Kette (Zentripetalkraft). Nach eineinviertel Runden reißt die Kette. Keine Sorge, Tom landet im Heu.',init(box){
  const CX=112,CY=92,R=72,TA=5,TE=7.2,W0=Math.PI/2;/* reißt ganz unten, Bewegung nach rechts */
  phSzene(box,{h:252,T:TE,tempo:1,start:'▶ Losfahren',mal(t,fertig){const OM=2.5*Math.PI/TA,w=W0+OM*(TA-Math.min(t,TA)),ab=t>=TA,g=Math.max(0,t-TA),V=OM*R*.62;let s=phRe(0,0,360,218,'#eef6ee')+phRe(300,148,54,34,'#f4d03f',' rx="8"')+[0,1,2,3,4].map(i=>svgL(306+i*10,178,312+i*10,152,'#b7950b',2)).join('')+svgT(327,143,'Heu',{s:13,a:'middle',c:'#7d6608'})+`<circle cx="${CX}" cy="${CY}" r="${R}" fill="#fff" stroke="#ccd1d1" stroke-width="2"/><circle cx="${CX}" cy="${CY}" r="9" fill="#c0392b"/>`;
      let x,y,tx,ty;if(!ab){x=CX+R*Math.cos(w);y=CY+R*Math.sin(w);tx=Math.sin(w);ty=-Math.cos(w);s+=svgL(CX,CY,x,y,'#7f8c8d',2);if(t>0||1)s+=phPf(x,y,x-(x-CX)*.56,y-(y-CY)*.56,PH_G,5)}else{tx=1;ty=0;x=Math.min(326,CX+g*V*1.1);y=CY+R;s+=svgL(CX,CY,CX+12,CY+30,'#7f8c8d',2)+`<path d="M${CX+12} ${CY+30} q-10 8 2 16" fill="none" stroke="#7f8c8d" stroke-width="2"/>`+svgL(CX,y,x,y,PH_W,4);
        if(fertig)s+=phPf(CX,y+14,CX,y+50,'#99a3a4',3)+svgT(CX+10,y+44,'nicht nach außen',{s:14,b:1,c:'#566573'})}
      const da=ab&&x>=326;if(!da)s+=phPf(x,y,x+tx*50,y+ty*50,PH_V,5);s+=phOben(x,y,Math.atan2(ty,tx)*180/Math.PI,'#2874a6');
      if(!ab)s+=svgT(206,24,'F',{s:16,b:1,c:PH_G})+svgT(218,24,'zieht zur Mitte',{s:14,b:1,c:PH_G})+svgT(206,46,'v',{s:16,b:1,c:PH_V})+svgT(218,46,'entlang des Kreises',{s:14,b:1,c:PH_V});else s+=svgT(206,24,'keine Kraft mehr',{s:14,b:1,c:PH_G})+svgT(206,46,'v bleibt gleich',{s:14,b:1,c:PH_V});
      return[phAb(10,s),`Karussell von oben. ${ab?'Die Kette ist gerissen, Tom fliegt geradeaus in Richtung seiner Geschwindigkeit weiter, nicht nach außen.':'Tom fährt im Kreis. Die Kraft der Kette zeigt zur Mitte, die Geschwindigkeit entlang des Kreises.'}`]},
    text(t,fertig){return!t?['Gleich reißt die Kette','Wohin fliegt Tom? Nach außen oder geradeaus?']:t<TA?['Die Kette zieht Tom ständig zur Mitte','Nur deshalb bleibt er auf dem Kreis.']:['Ohne Kraft geht es geradeaus weiter','Tom fliegt genau in die Richtung, in die er gerade unterwegs war.']}})}};

/* ---------- Drehimpuls: Rechteck J mal ω, die Fläche bleibt gleich ---------- */
ANIM.sesseldreh={unter:'Mia dreht sich am Drehsessel, in jeder Hand eine Hantel (von oben gesehen). Rechts ein Rechteck: Breite Trägheitsmoment J, Höhe Winkelgeschwindigkeit ω. Seine Fläche ist der Drehimpuls L.',init(box){
  const TA=2.6,TB=3.8,TE=6.2,J=t=>{const q=Math.max(0,Math.min(1,(t-TA)/(TB-TA)));return 3-2*q*q*(3-2*q)};const phi=[0];for(let i=1;i<=620;i++)phi.push(phi[i-1]+6/J((i-.5)/100)/100);
  phSzene(box,{h:236,T:TE,tempo:1,start:'▶ Anschubsen',mal(t,fertig){const j=J(t),o=6/j,a=phi[Math.min(620,Math.round(t*100))]*180/Math.PI,CX=88,CY=106,r=Math.sqrt((j-.55)/2.45)*62+10;let s=phRe(0,0,176,208,'#eaf2f8')+`<circle cx="${CX}" cy="${CY}" r="78" fill="none" stroke="#ccd1d1" stroke-width="1.6" stroke-dasharray="4 5"/>`;
      s+=`<g transform="rotate(${f1(-a)} ${CX} ${CY})"><circle cx="${CX}" cy="${CY}" r="24" fill="#aab7b8"/>${svgL(CX,CY-r,CX,CY+r,'#fdebd0',7)}${svgL(CX,CY-r,CX,CY+r,'#8e44ad',5)}<ellipse cx="${CX}" cy="${CY}" rx="9" ry="17" fill="#8e44ad"/><circle cx="${CX}" cy="${CY}" r="10" fill="#6e2c00"/><path d="M${CX+9} ${CY-4} l7 4 l-7 4z" fill="#fdebd0"/>${phRe(CX-11,CY-r-5,22,9,'#1b2631',' rx="3"')}${phRe(CX-11,CY+r-4,22,9,'#1b2631',' rx="3"')}</g>`;
      const X=v=>206+v*42,Y=v=>178-v*23;for(let i=1;i<=3;i++)s+=svgL(X(i),Y(0),X(i),Y(6.3),'#e8eaed',1)+svgT(X(i),Y(0)+16,i,{s:13,a:'middle',c:'#555'});for(let i=2;i<=6;i+=2)s+=svgL(X(0),Y(i),X(3.3),Y(i),'#e8eaed',1)+svgT(X(0)-6,Y(i)+5,i,{s:13,a:'end',c:'#555'});
      s+=phRe(X(0),Y(o),j*42,o*23,'#7d3c98',' fill-opacity=".28" stroke="#7d3c98" stroke-width="2.4"')+phPf(X(0),Y(0),X(3.5),Y(0),'#222',1.5)+phPf(X(0),Y(0),X(0),Y(7),'#222',1.5)+svgT(X(3.5),Y(0)+16,'J',{s:15,b:1,a:'end'})+svgT(X(0)+8,Y(7)+8,'ω',{s:15,b:1})+svgT(X(j/2),Y(o/2)+6,'L = 6',{s:15,b:1,a:'middle',c:'#5b2c6f',bg:'#e4d5ea'});
      return[phAnz(2,122,'J',(Math.round(j*10)/10).toFixed(1).replace('.',','),'kg·m²','#5b2c6f')+phAnz(130,122,'ω',(Math.round(o*10)/10).toFixed(1).replace('.',','),'rad/s',PH_V)+phAb(28,s),`Mia am Drehsessel von oben. Trägheitsmoment ${abZ(j,1)}, Winkelgeschwindigkeit ${abZ(o,1)}, das Produkt ist immer 6.`]},
    text(t,fertig){return!t?['Arme weit ausgestreckt','Gleich zieht Mia die Arme an. Was passiert?']:t<TA?['J = 3 und ω = 2','Mal genommen: L = 3 · 2 = 6']:t<TB?['Mia zieht die Arme an','Das Rechteck wird schmäler und höher.']:['J = 1 und ω = 6','L = 1 · 6 = 6. Die Fläche ist gleich geblieben, Mia ist dreimal so schnell.']}})}};
ANIM.zylinderrennen={unter:'Zwei gleich schwere, gleich große Zylinder rollen eine Rampe hinunter. Darunter, wie sich ihre Energie aufteilt: grün Fahrt, lila Drehung.',init(box){
  const TE=2.6,S=(v,t)=>Math.min(1,(v?2/3:1/2)*t*t/(2/3*2.15*2.15));
  phSzene(box,{h:266,T:TE,tempo:0.8,start:'▶ Loslassen',mal(t,fertig){let s=phRe(0,0,360,240,'#f8f9f9');[1,0].forEach((v,i)=>{const y0=30+i*92,x0=34,x1=318,dy=46,u=S(v,t),R=13,x=x0+(x1-x0)*u,y=y0+dy*u,w=(x1-x0)*u/R*180/Math.PI;s+=svgP([[x0-16,y0+R-2.6],[x1+20,y0+dy+R+3.2],[x0-16,y0+dy+R+3.2]],'#d7ccc8')+svgL(x1+10,y0+dy-24,x1+10,y0+dy+R+1,'#c0392b',2.6);
        s+=`<g transform="rotate(${f1(w)} ${f1(x)} ${f1(y)})">${v?`<circle cx="${f1(x)}" cy="${f1(y)}" r="${R}" fill="#8d6e63" stroke="#4e342e" stroke-width="1.6"/>`:`<circle cx="${f1(x)}" cy="${f1(y)}" r="${R-2.4}" fill="#fff" stroke="#4e342e" stroke-width="5"/>`}${svgL(x-R+1,y,x+R-1,y,v?'#d7ccc8':'#b0a099',1.6)}</g>`+svgT(110,y0-2,(v?'Vollzylinder':'Hohlzylinder')+(v&&t>=2.15?': zuerst unten!':''),{s:15,b:1,c:v&&t>=2.15?'#1e8449':'#1b2631'})});
      [1,0].forEach((v,i)=>{const y=194+i*26,B=230*S(v,t),k=v?2/3:1/2;s+=svgT(8,y+15,v?'voll':'hohl',{s:14.5,b:1})+phRe(56,y,B*k,20,PH_G)+phRe(56+B*k,y,B*(1-k),20,'#8e44ad')+(B>150?svgT(56+B*k/2,y+15,'Fahrt',{s:13.5,b:1,a:'middle',c:'#fff'})+svgT(56+B*(k+(1-k)/2),y+15,'Drehung',{s:13.5,b:1,a:'middle',c:'#fff'}):'')});
      return[phAb(4,s),`Zwei Zylinder auf einer Rampe. ${fertig?'Der Vollzylinder war zuerst unten. Beim Hohlzylinder steckt die Hälfte der Energie in der Drehung, beim Vollzylinder nur ein Drittel.':t?'Der Vollzylinder rollt voran.':'Beide liegen am Start.'}`]},
    text(t,fertig){return!t?['Gleich schwer, gleich groß','Welcher ist zuerst unten?']:fertig?['Der Vollzylinder gewinnt','Beim Hohlzylinder steckt mehr Energie in der Drehung, für die Fahrt bleibt weniger.']:['Der Vollzylinder rollt voran','Seine Masse sitzt näher an der Achse.']}})}};
/* ---------- Energie (31.12.2026). Farben: Lage grün, Bewegung blau, Spannung orange-braun, Wärme rot ---------- */
const PH_EL='#1e8449',PH_EB='#1f4e9e',PH_ES='#c77700',PH_EW='#c0392b';
/* gestapelte Flächen: R = Liste [t, a, b, c …] in Joule, von unten nach oben */
function phStapel(R,n,X,Y,far){let s='';for(let i=0;i<n;i++){const u=[],o=[];R.forEach(r=>{let z=0;for(let k=0;k<i;k++)z+=r[1+k];u.push(X(r[0])+' '+Y(z));o.push(X(r[0])+' '+Y(z+r[1+i]))});if(R.length>1)s+=`<path d="M${o.join(' L')} L${u.reverse().join(' L')} Z" fill="${far[i]}" fill-opacity=".78"/>`}return s}
function phHalf(box,akt){
  const H=3.2,X0=5,M=50,rech=R=>{const A=[],dt=.002;let x=-X0,v=0,um=0,i=0;for(;i<9000;i++){const k=2*H*x/(X0*X0),c=1/Math.sqrt(1+k*k),y=H*x*x/(X0*X0);if(i%20===0)A.push([i*dt,x,v]);const w=v;v+=(-10*k*c-(v>0?R/M:v<0?-R/M:0))*dt;x+=v*c*dt;if(w&&v*w<=0&&++um===2){A.push([i*dt,x,0]);break}}return A.map(([t,x,v])=>{const l=M*10*H*x*x/(X0*X0),b=Math.min(1600-l,M*v*v/2);return[t,b,l,Math.max(0,1600-l-b),x,Math.abs(v)]})};
  const D=[rech(0),rech(36)];let q=akt;D[0].forEach(r=>{r[1]=1600-r[2];r[3]=0;r[5]=Math.sqrt(Math.max(0,2*r[1]/M))});
  phSzene(box,{h:312,T:()=>D[q][D[q].length-1][0],tempo:.8,start:'▶ Losrollen',akt,wahl:[['ohne Reibung',()=>{q=0}],['mit Reibung',()=>{q=1}]],mal(t,fertig){const R=D[q].filter(r=>r[0]<=t+1e-9),r=fertig?D[q][D[q].length-1]:R[R.length-1],K=26,CX=180,BY=118,xx=x=>CX+x*K,yy=x=>BY-H*x*x/(X0*X0)*K;let s=phRe(0,0,360,138,'#eaf2f8'),p='';for(let i=-52;i<=52;i++)p+=`${i>-52?'L':'M'}${f1(xx(i/10))} ${f1(yy(i/10))}`;s+=`<path d="${p} L${xx(5.2)} 138 L${xx(-5.2)} 138 Z" fill="#cfd8dc"/><path d="${p}" fill="none" stroke="#5d6d7e" stroke-width="3"/>`+svgL(xx(-5),yy(5),xx(5),yy(5),'#7f8c8d',1.4,'5 4');
      const x=r[4],w=Math.atan(-2*H*x/(X0*X0))*180/Math.PI;s+=maszPf(43,BY,43,yy(5),PH_EL,{b:3.4})+svgT(38,(BY+yy(5))/2+5,'3,2 m',{s:13,b:1,a:'end',c:PH_EL})+`<g transform="translate(${f1(xx(x))} ${f1(yy(x))}) rotate(${f1(w)})">${phRe(-13,-7,26,3.4,'#ba4a00',' rx="1.6"')}<circle cx="-8" cy="-2.4" r="2.6" fill="#222"/><circle cx="8" cy="-2.4" r="2.6" fill="#222"/>${phTomS(0,-7,.78,{hemd:'#2874a6',arme:[[-12,3],[12,1]],mund:r[5]>6?'o':''})}</g>`;
      const X=v=>f1(46+v*(296/5.4)),Y=v=>f1(276-v*100/1600);s+=phStapel(R.length>1?R:[],3,X,Y,[PH_EB,PH_EL,PH_EW]);for(const v of[0,800,1600])s+=svgL(46,Y(v),342,Y(v),'#dfe3e8',1)+svgT(41,+Y(v)+5,v,{s:12.5,a:'end',c:'#444'});s+=phPf(46,276,352,276,'#222',1.5)+phPf(46,276,46,162,'#222',1.5)+svgT(54,170,'Energie in J',{s:13,b:1,c:'#333'})+svgT(350,271,'t',{s:14,b:1,a:'end'});
      const m=D[q][0][0];if(t>2)s+=svgT(X(1.24),254,'Bewegung',{s:13,b:1,a:'middle',c:'#fff'});if(t>.62)s+=svgT(X(.02),190,'Lage',{s:13,b:1,c:'#fff'});if(q&&fertig)s+=svgT(X(r[0]-.1),196,'Wärme',{s:13,b:1,a:'end',c:'#fff'});
      return[phAnz(2,92,'h',phZ1(r[2]/500),'m',PH_EL)+phAnz(98,100,'v',phZ1(r[5]),'m/s',PH_EB)+phAnz(202,118,'Summe','1600','J','#333')+phAb(26,s),`Tom fährt mit dem Skateboard durch eine Halfpipe, Start in 3,2 Metern Höhe. ${q?'Mit Reibung kommt er nicht mehr ganz hinauf, ein Teil der Energie ist Wärme.':'Ohne Reibung kommt er auf beiden Seiten gleich hoch.'} Darunter das Energiediagramm über der Zeit, die Summe ist immer 1600 Joule.`]},
    text(t,fertig){return!t?['Start in 3,2 m Höhe','Wie hoch kommt Tom auf der anderen Seite?']:fertig?(q?['Nicht mehr ganz oben','Ein Teil der Energie ist Wärme geworden. Die Summe ist trotzdem gleich.']:['Genau gleich hoch wie am Start','Was an Höhe verloren geht, kommt als Tempo dazu, und umgekehrt.']):['Lage wird Bewegung, Bewegung wird Lage',q?'Und ein wenig wird jede Sekunde zu Wärme.':'Unten ist er am schnellsten: 8 m/s.']}})}
ANIM.halfpipe={unter:'Tom (mit Board 50 kg) in der Halfpipe. Darunter die Energie über der Zeit: grün Lageenergie, blau Bewegungsenergie. Die Summe ist immer 1600 J.',init(box){phHalf(box,0)}};
ANIM.halfpipereib={unter:'Dieselbe Halfpipe mit Reibung. Rot die Wärme: Sie wird immer mehr und kommt nicht zurück.',init(box){phHalf(box,1)}};
ANIM.trampolinhupf={unter:'Mia (50 kg) am Trampolin. Rechts ihre Energie: grün Lage (vom tiefsten Punkt gemessen), blau Bewegung, orange Spannung im Tuch.',init(box){
  const M=50,H=1.8,D=.6,K=2*M*10*(H+D)/(D*D),dt=.001,A=[];let y=H,v=0,um=0;for(let i=0;i<4000;i++){if(i%10===0)A.push([i*dt,y,v]);const w=v;v+=(-10+(y<0?-K*y/M:0))*dt;y+=v*dt;if(w>0&&v<=0){A.push([i*dt,H,0]);break}}const TE=A[A.length-1][0];
  phSzene(box,{h:262,T:TE,tempo:.55,start:'▶ Springen',mal(t,fertig){const r=fertig?A[A.length-1]:A[Math.min(A.length-1,Math.floor(t/.01+1e-6))],y=r[1],sp=y<0?K*y*y/2:0,l=500*(y+D),b=Math.max(0,1200-l-sp),k=56,Y=v=>152-v*k;let s=phRe(0,0,220,236,'#eaf2f8')+phRe(0,212,220,24,'#c8e6c9');const d=y<0?y:0;
      s+=svgL(26,152,26,212,'#546e7a',5)+svgL(194,152,194,212,'#546e7a',5)+`<path d="M26 152 L${f1(92)} ${f1(Y(d))} L128 ${f1(Y(d))} L194 152" fill="none" stroke="#1b2631" stroke-width="3.6"/>`+phTomS(110,Y(y)-1,1,{hemd:'#8e44ad',haar:'#6e2c00',arme:r[2]<-.5?[[-11,-9],[11,-9]]:[[-12,4],[12,4]],mund:y<0?'o':''});
      s+=maszPf(182,152,182,Y(H),'#566573',{b:3.4})+svgT(177,(152+Y(H))/2+5,'1,8 m',{s:13.5,b:1,a:'end',c:'#444',bg:'#eaf2f8'});
      const bx=(i,e,c,n)=>{const x=236+i*41,h=e/1200*150;return phRe(x,44,32,150,'#f2f4f4')+phRe(x,194-h,32,h,c)+svgT(x+16,209,n,{s:11.5,b:1,a:'middle',c})+svgT(x+16,Math.min(190-h,188)+(h>140?18:0),Math.round(e/10)*10,{s:12.5,b:1,a:'middle',c:h>140?'#fff':c})};
      s+=svgT(297,30,'Energie in J',{s:13.5,b:1,a:'middle',c:'#333'})+bx(0,l,PH_EL,'Lage')+bx(1,b,PH_EB,'Beweg.')+bx(2,sp,PH_ES,'Spann.')+svgT(297,229,'Summe 1200',{s:13.5,b:1,a:'middle'});
      return[phAnz(2,96,'v',phZ1(Math.sqrt(2*b/M)),'m/s',PH_EB)+phAb(26,s),`Mia springt am Trampolin. Lageenergie ${Math.round(l)}, Bewegungsenergie ${Math.round(b)}, Spannenergie ${Math.round(sp)} Joule, zusammen immer 1200.`]},
    text(t,fertig){const r=A[Math.min(A.length-1,Math.floor(t/.01+1e-6))];return!t?['Ganz oben: nur Lageenergie','Welche Energie hat Mia ganz unten im Tuch?']:fertig?['Wieder ganz oben','Das Tuch hat alles zurückgegeben. In Wirklichkeit fehlt jedes Mal ein bisschen.']:r[1]<0?['Das Tuch bremst Mia und spannt sich','Die Energie steckt jetzt im Tuch.']:r[2]<0?['Mia fällt und wird schneller','Lageenergie wird zu Bewegungsenergie.']:['Das Tuch wirft Mia hinauf','Sie wird langsamer und steigt.']}})}};
/* Leistung: gleiche Arbeit, verschiedene Zeit; W-t-Diagramm entsteht daneben */
ANIM.kistenzug={unter:'Umzug: Tom und Mia ziehen je eine Kiste mit 20 kg in 6 m Höhe. Rechts, wie viel Arbeit sie schon verrichtet haben.',init(box){
  const TE=8,Wt=t=>Math.min(1200,300*t),Wm=t=>150*t;
  phSzene(box,{h:270,T:TE,tempo:1.5,start:'▶ Hinaufziehen',mal(t,fertig){const y0=222,y1=62,Y=u=>y0-(y0-y1)*u;let s=phRe(0,0,166,240,'#eaf2f8')+phRe(0,232,166,8,'#aab7b8')+phRe(0,40,166,9,'#8d6e63');
      [['Tom',34,Wt(t)/1200,'#2874a6','#1b2631',300*t<1200],['Mia',112,Wm(t)/1200,'#8e44ad','#6e2c00',t<8]].forEach(([n,x,u,h,ha,an],i)=>{s+=phTomS(x+16,40,.78,{hemd:h,haar:ha,arme:an&&t?[[-12,6+2*Math.sin(t*9+i)],[-10,11-2*Math.sin(t*9+i)]]:[[-8,10],[8,10]]})+svgL(x-1,17,x-1,Y(u)-18,'#795548',2)+phRe(x-15,Y(u)-18,28,28,'#d7a86e',' stroke="#8d6e63" stroke-width="2"')+svgL(x-15,Y(u)-4,x+13,Y(u)-4,'#8d6e63',1.6)+svgT(x+27,14,n,{s:14,b:1,c:h})});
      s+=maszPf(64,232,64,49,'#566573',{b:3.4})+svgT(69,148,'6 m',{s:13.5,b:1,c:'#444',bg:'#eaf2f8'});
      const X=v=>210+v*17,Q=v=>216-v*150/1200;for(let i=0;i<=8;i+=2)s+=svgL(X(i),216,X(i),58,'#e8eaed',1)+svgT(X(i),231,i,{s:12.5,a:'middle',c:'#444'});for(let i=0;i<=1200;i+=400)s+=svgL(210,Q(i),352,Q(i),'#e8eaed',1)+svgT(206,Q(i)+5,i,{s:12,a:'end',c:'#444'});s+=phPf(210,216,358,216,'#222',1.5)+phPf(210,216,210,48,'#222',1.5)+svgT(176,42,'Arbeit in J',{s:13,b:1,c:'#333'})+svgT(356,211,'t in s',{s:12.5,b:1,a:'end'});
      const a=Math.min(t,4);s+=svgL(X(0),Q(0),X(a),Q(300*a),'#2874a6',4)+(t>4?svgL(X(4),Q(1200),X(t),Q(1200),'#2874a6',2,'4 4'):'')+svgL(X(0),Q(0),X(t),Q(150*t),'#8e44ad',4)+`<circle cx="${f1(X(a))}" cy="${f1(Q(300*a))}" r="4.6" fill="#2874a6"/><circle cx="${f1(X(t))}" cy="${f1(Q(150*t))}" r="4.6" fill="#8e44ad"/>`+(t>=4?svgT(X(4)-8,Q(1200)+5,'Tom',{s:13.5,b:1,a:'end',c:'#2874a6',bg:'#fff'}):'')+(fertig?svgT(X(6)+4,Q(700),'Mia',{s:13.5,b:1,c:'#8e44ad',bg:'#fff'}):'');
      return[phAnz(2,74,'t',phZ1(t),'s','#333')+phAnz(82,116,'Tom',String(Math.round(Wt(t)/10)*10),'J','#2874a6')+phAnz(204,116,'Mia',String(Math.round(Wm(t)/10)*10),'J','#6c3483')+phAb(26,s),`Tom und Mia ziehen je eine Kiste 6 Meter hoch. Nach ${abZ(t,1)} Sekunden hat Tom ${Math.round(Wt(t))} Joule und Mia ${Math.round(Wm(t))} Joule Arbeit verrichtet.`]},
    text(t,fertig){return!t?['Gleiche Kiste, gleiche Höhe','Tom braucht 4 s, Mia 8 s. Wer verrichtet mehr Arbeit?']:t<4?['In jeder Sekunde: Tom 300 J, Mia 150 J','Toms Linie ist doppelt so steil.']:fertig?['Beide haben 1200 J geschafft','Gleiche Arbeit. Tom war doppelt so schnell fertig, er hat die doppelte Leistung.']:['Tom ist fertig und schaut zu','Mia braucht noch, sie zieht weiter mit 150 J pro Sekunde.']}})}};
/* ---------- Himmelsmechanik (31.12.2026) ---------- */
const phSt=(n,w,h,sd)=>{let s='',z=sd||7;for(let i=0;i<n;i++){z=(z*9301+49297)%233280;const x=z/233280*w;z=(z*9301+49297)%233280;const y=z/233280*h;s+=`<circle cx="${f1(x)}" cy="${f1(y)}" r="${i%4?0.8:1.3}" fill="#fff" opacity="${i%3?.55:.9}"/>`}return s};
const phSo=(x,y,r)=>`<circle cx="${x}" cy="${y}" r="${r*1.5}" fill="#f9e79f" opacity=".35"/><circle cx="${x}" cy="${y}" r="${r}" fill="#f7c600"/>`;
const phEr=(x,y,r)=>`<circle cx="${f1(x)}" cy="${f1(y)}" r="${r}" fill="#2e86de"/><path d="M${f1(x-r*.7)} ${f1(y-r*.2)} q${f1(r*.4)} ${f1(-r*.7)} ${f1(r*.9)} ${f1(-r*.3)} q${f1(-r*.1)} ${f1(r*.6)} ${f1(-r*.5)} ${f1(r*.5)} z M${f1(x+r*.1)} ${f1(y+r*.6)} q${f1(r*.3)} ${f1(-r*.6)} ${f1(r*.6)} ${f1(-r*.2)} z" fill="#27ae60"/>`;
ANIM.marsschleife={unter:'Unten: Erde (innen, schneller) und Mars laufen um die Sonne. Die strichlierte Linie zeigt, wo wir den Mars am Himmel sehen. Oben: seine Spur vor den fernen Sternen. Gleiche Nummern gehören zusammen.',init(box){
  const E=80,M=122,CX=180,CY=224,TE=7.2,P=(r,a)=>[CX-r*Math.sin(a),CY-r*Math.cos(a)],ort=t=>{const q=(t-3.6)/12,a=q*2*Math.PI,b=a/1.881,e=P(E,a),m=P(M,b);return{e,m,w:Math.atan2(e[0]-m[0],e[1]-m[1])*180/Math.PI,q}},hi=t=>{const o=ort(t);return[180-o.w*9,46-20*Math.exp(-Math.pow(o.q/.11,2))]};
  phSzene(box,{h:298,T:TE,tempo:.8,start:'▶ Losfliegen',mal(t,fertig){const o=ort(t);let s=phRe(0,0,360,72,'#0b1330')+phSt(46,360,72,11)+svgT(8,16,'So sehen wir den Mars',{s:13,b:1,c:'#fff'})+phRe(0,72,360,200,'#141d3d')+`<circle cx="${CX}" cy="${CY}" r="${E}" fill="none" stroke="#5d7fc4" stroke-width="1.6"/><circle cx="${CX}" cy="${CY}" r="${M}" fill="none" stroke="#b9775f" stroke-width="1.6"/>`+phSo(CX,CY,13);
      let p='';for(let i=0;i<=t+1e-9;i+=.06){const h=hi(i);p+=(p?'L':'M')+f1(h[0])+' '+f1(h[1])}if(t>0)s+=`<path d="${p}" fill="none" stroke="#f5b7b1" stroke-width="2.4"/>`;
      const dx=o.m[0]-o.e[0],dy=o.m[1]-o.e[1],L=(74-o.e[1])/dy;s+=svgL(o.e[0],o.e[1],o.e[0]+dx*L,74,'#fff',1.5,'5 5');
      [0,1.8,3.6,5.4,7.2].forEach((z,i)=>{if(z>t+1e-6||(!t&&i))return;const q=ort(z),h=hi(z),f=(x,y,c)=>`<circle cx="${f1(x)}" cy="${f1(y)}" r="3" fill="${c}"/>`;if(Math.abs(z-t)>.25)s+=f(q.e[0],q.e[1],'#85c1e9')+f(q.m[0],q.m[1],'#e59866');s+=f(h[0],h[1],'#e59866');if(t>z+.4||fertig){const a=(z-3.6)/12*2*Math.PI,b=a/1.881,u=P(E-15,a),v=P(M+(i===2?12:14),b);s+=svgT(u[0],u[1]+5,i+1,{s:13,b:1,a:'middle',c:'#aed6f1'})+svgT(v[0],v[1]+5,i+1,{s:13,b:1,a:'middle',c:'#edbb99'})+svgT(h[0]+(i===1?9:i===3?-9:0),h[1]+(i===2?-7:i===1||i===3?16:17),i+1,{s:12.5,b:1,a:'middle',c:'#fad7a0'})}});
      const h=hi(t);s+=phEr(o.e[0],o.e[1],9)+`<circle cx="${f1(o.m[0])}" cy="${f1(o.m[1])}" r="7" fill="#d35400"/><circle cx="${f1(h[0])}" cy="${f1(h[1])}" r="5.5" fill="#e67e22" stroke="#fff" stroke-width="1.2"/>`;
      s+=svgT(CX,CY+36,'Sonne',{s:13,b:1,a:'middle',c:'#f9e79f'})+svgT(8,266,'Erde: 1 Jahr',{s:13,b:1,c:'#85c1e9'})+svgT(352,266,'Mars: 1,9 Jahre',{s:13,b:1,a:'end',c:'#e59866'});
      return[phAnz(2,142,'Zeit',phZ1(t),'Monate','#333')+phAb(26,s),`Erde und Mars von oben. Nach ${abZ(t,1)} Monaten. Oben die Spur des Mars vor den Sternen, sie macht eine Schleife, während die Erde ihn überholt.`]},
    text(t,fertig){return!t?['Der Mars wandert vor den Sternen','Bleibt er wirklich stehen und fährt zurück?']:t<2.4?['Die Erde holt auf','Am Himmel wandert der Mars nach links.']:t<4.8?['Die Erde überholt innen','Am Himmel läuft der Mars jetzt nach rechts, also zurück.']:fertig?['Die Schleife ist fertig','Der Mars ist nie zurückgelaufen. Das war nur unser Überholen.']:['Überholt!','Am Himmel geht es wieder nach links weiter.']}})}};
ANIM.keplerflaechen={unter:'Ein Komet auf einer Ellipse um die Sonne. Für jede Farbfläche braucht er gleich lang (ein halbes Jahr). Alle acht Flächen sind gleich groß.',init(box){
  const ec=.6,A=150,Bh=120,CX=182,CY=138,SX=CX-A*ec,TE=8,F=['#5dade2','#f5b041'],pos=t=>{const m=Math.PI+2*Math.PI*t/TE;let e=m;for(let i=0;i<30;i++)e-=(e-ec*Math.sin(e)-m)/(1-ec*Math.cos(e));return[CX-A*Math.cos(e),CY-Bh*Math.sin(e),e]},rv=t=>{const e=pos(t)[2],r=2.5*(1-ec*Math.cos(e));return[r,29.8*Math.sqrt(2/r-1/2.5)]};
  phSzene(box,{h:300,T:TE,tempo:1,start:'▶ Losfliegen',mal(t,fertig){let s=phRe(0,0,360,274,'#0b1330')+phSt(60,360,274,5);for(let k=0;k<8;k++){if(t<=k)break;const z=Math.min(t,k+1);let p=`M${SX} ${CY}`;for(let i=0;i<=24;i++){const q=pos(k+(z-k)*i/24);p+=` L${f1(q[0])} ${f1(q[1])}`}s+=`<path d="${p}Z" fill="${F[k%2]}" fill-opacity=".62"/>`}
      s+=`<ellipse cx="${CX}" cy="${CY}" rx="${A}" ry="${Bh}" fill="none" stroke="#d6dbdf" stroke-width="1.6"/>`+phSo(SX,CY,11)+svgT(SX+4,CY+32,'Sonne',{s:13.5,b:1,a:'middle',c:'#f9e79f'});
      const q=pos(t),u=pos(t+.01),[r,v]=rv(t),d=Math.hypot(u[0]-q[0],u[1]-q[1])||1,w=v*1.6,ex=(q[0]-SX)/Math.hypot(q[0]-SX,q[1]-CY),ey=(q[1]-CY)/Math.hypot(q[0]-SX,q[1]-CY),l=95/r**.8;
      s+=`<path d="M${f1(q[0]+ey*4)} ${f1(q[1]-ex*4)} L${f1(q[0]+ex*l*.45)} ${f1(q[1]+ey*l*.45)} L${f1(q[0]-ey*4)} ${f1(q[1]+ex*4)}Z" fill="#d6eaf8" opacity=".75"/>`+phPf(q[0],q[1],q[0]+(u[0]-q[0])/d*w,q[1]+(u[1]-q[1])/d*w,'#85c1e9',4.4)+`<circle cx="${f1(q[0])}" cy="${f1(q[1])}" r="6" fill="#fff"/>`;
      if(fertig)s+=svgT(CX-A+8,CY-6,'nah',{s:13.5,b:1,c:'#fff'})+svgT(CX+A-10,CY-14,'fern',{s:13.5,b:1,a:'end',c:'#fff'});
      return[phAnz(2,112,'Zeit',phZ1(t/2),'Jahre','#333',13)+phAnz(118,126,'Abstand',phZ1(r),'AE','#7d3c98',13)+phAnz(248,80,'v',String(Math.round(v)),'km/s',PH_V,13)+phAb(26,s),`Komet auf einer Ellipse. Abstand zur Sonne ${abZ(r,1)} Astronomische Einheiten, Geschwindigkeit ${Math.round(v)} Kilometer pro Sekunde. Die in gleichen Zeiten überstrichenen Flächen sind gleich groß.`]},
    text(t,fertig){return!t?['Weit weg von der Sonne','Wo wird der Komet am schnellsten sein?']:fertig?['Acht gleich große Flächen','Nah an der Sonne kurz und breit, weit weg lang und schmal.']:t>3&&t<5?['Ganz nah an der Sonne: sehr schnell','Die Fläche ist kurz, dafür breit.']:t<=3?['Der Komet fällt zur Sonne','Er wird immer schneller.']:['Er entfernt sich wieder','Die Sonne zieht ihn zurück, er wird langsamer.']}})}};
ANIM.kanonenberg={unter:'Newtons Gedanke: eine Kanone auf einem sehr hohen Berg, ohne Luft. Blau die Geschwindigkeit, grün die Anziehung der Erde, orange die Bahn. (Berg stark übertrieben)',init(box){
  const CX=180,CY=112,R=54,R0=62,V=7.9,rech=v0=>{const A=[],dt=.004;let x=0,y=-R0,vx=v0/V,vy=0,i=0,w=0,al=-Math.PI/2;const g=1/R0;/* Einheit: Kreisbahn hat v = 1 px je Zeit */for(;i<200000;i++){if(i%25===0)A.push([x,y,vx,vy]);const r=Math.hypot(x,y);if(r<R)return[A,'boden'];const a=1/(r*r)*R0;vx-=a*x/r*dt*20;vy-=a*y/r*dt*20;x+=vx*dt*20;y+=vy*dt*20;const n=Math.atan2(y,x);let d=n-al;if(d>Math.PI)d-=2*Math.PI;if(d<-Math.PI)d+=2*Math.PI;w+=d;al=n;if(w>=2*Math.PI-.002)return[A,'rund'];if(x>400||y>420||x<-420)return[A,'weg']}return[A,'weg']};
  const L=[[5,'5 km/s'],[7,'7 km/s'],[7.9,'7,9 km/s'],[9,'9 km/s'],[11.2,'11,2 km/s']].map(([v,n])=>{const[A,e]=rech(v);return{v,n,A,e}});let q=L[0];const DT=.045;
  phSzene(box,{h:300,T:()=>q.A.length*DT,tempo:3.4,start:'▶ Feuer!',wahl:L.map(l=>[l.n,()=>{q=l}]),akt:0,mal(t,fertig){const n=Math.min(q.A.length-1,Math.floor(t/DT)),a=q.A[n];let s=phRe(0,0,360,274,'#0b1330')+phSt(60,360,274,9)+`<path d="M${CX-16} ${CY-R+3} L${CX-3} ${CY-R0+1} L${CX+3} ${CY-R0+1} L${CX+16} ${CY-R+3} Z" fill="#8d6e63"/>`+phEr(CX,CY,R);
      if(t>0){let p='';for(let i=0;i<=n;i+=2)p+=(p?'L':'M')+f1(CX+q.A[i][0])+' '+f1(CY+q.A[i][1]);s+=`<path d="${p}L${f1(CX+a[0])} ${f1(CY+a[1])}" fill="none" stroke="#f39c12" stroke-width="3"/>`}
      const x=CX+a[0],y=CY+a[1],r=Math.hypot(a[0],a[1]),v=Math.hypot(a[2],a[3]),da=x>4&&x<356&&y<270;s+=`<g transform="translate(${CX-2} ${CY-R0-4})"><rect x="-13" y="-4" width="20" height="8" rx="3" fill="#bdc3c7"/><circle cx="-9" cy="5" r="4" fill="#7f8c8d"/></g>`;
      if(da&&!(fertig&&q.e==='boden'))s+=phPf(x,y,x-a[0]/r*Math.min(34,30*R0*R0/r/r+4),y-a[1]/r*Math.min(34,30*R0*R0/r/r+4),'#58d68d',4)+phPf(x,y,x+a[2]*34,y+a[3]*34,'#5dade2',4)+`<circle cx="${f1(x)}" cy="${f1(y)}" r="5" fill="#fff"/>`;
      if(fertig&&q.e==='boden')s+=`<g transform="translate(${f1(x)} ${f1(y)})"><path d="M0 -11 L3 -4 L11 -3 L5 2 L7 10 L0 5 L-7 10 L-5 2 L-11 -3 L-3 -4Z" fill="#e74c3c"/></g>`;
      return[phAnz(2,150,'Abschuss',phZ1(q.v),'km/s',PH_V)+phAb(26,s),`Kanone auf hohem Berg, Abschussgeschwindigkeit ${abZ(q.v,1)} Kilometer pro Sekunde. ${fertig?(q.e==='boden'?'Die Kugel ist auf den Boden gefallen.':q.e==='rund'?'Die Kugel ist einmal um die Erde gelaufen.':'Die Kugel ist der Erde entkommen.'):''}`]},
    text(t,fertig){return!t?['Abschuss mit '+q.n,'Fällt die Kugel herunter?']:!fertig?['Die Erde zieht die Kugel dauernd zu sich','Deshalb biegt sich die Bahn.']:q.e==='boden'?['Aufgeschlagen','Schneller schießen, dann kommt sie weiter.']:q.e==='rund'?(q.v<8?['Einmal rundherum: eine Kreisbahn','Die Kugel fällt ständig, aber immer an der Erde vorbei.']:['Einmal rundherum: eine Ellipse','Weit weg wird sie langsamer, dann kommt sie zurück.']):['Weg ist sie','Ab 11,2 km/s kommt die Kugel nie zurück.']}})}};
ANIM.satelliten={unter:'Blick auf den Nordpol, Abstände maßstäblich. Rot ein Ort am Äquator, blau die ISS, gelb ein geostationärer Satellit.',init(box){
  const CX=180,CY=138,R=20,TE=24;phSzene(box,{h:300,T:TE,tempo:2,start:'▶ Einen Tag lang',mal(t,fertig){const w=-Math.PI/2-2*Math.PI*t/24,wi=-Math.PI/2-2*Math.PI*t/1.55,P=(r,a)=>[CX+r*Math.cos(a),CY+r*Math.sin(a)],k=P(R,w),g=P(R*6.6,w),i=P(R*1.35,wi);let s=phRe(0,0,360,274,'#0b1330')+phSt(60,360,274,3)+`<circle cx="${CX}" cy="${CY}" r="${R*6.6}" fill="none" stroke="#f4d03f" stroke-width="1.3" stroke-dasharray="4 5"/><circle cx="${CX}" cy="${CY}" r="${R*1.35}" fill="none" stroke="#85c1e9" stroke-width="1"/>`+`<g transform="rotate(${f1(-360*t/24)} ${CX} ${CY})">${phEr(CX,CY,R)}</g>`+svgL(k[0],k[1],g[0],g[1],'#e74c3c',1.8,'5 5')+`<circle cx="${f1(k[0])}" cy="${f1(k[1])}" r="4.4" fill="#e74c3c" stroke="#fff" stroke-width="1"/><circle cx="${f1(i[0])}" cy="${f1(i[1])}" r="4" fill="#85c1e9"/>`+`<g transform="translate(${f1(g[0])} ${f1(g[1])}) rotate(${f1(w*180/Math.PI+90)})"><rect x="-15" y="-3" width="30" height="6" fill="#5dade2"/><rect x="-5" y="-5" width="10" height="10" fill="#f4d03f"/></g>`;
      s+=svgT(8,20,'geostationär',{s:13.5,b:1,c:'#f4d03f'})+svgT(8,37,'35 800 km hoch',{s:13,c:'#f4d03f'})+svgT(352,248,'ISS',{s:13.5,b:1,a:'end',c:'#85c1e9'})+svgT(352,265,'400 km hoch',{s:13,a:'end',c:'#85c1e9'});
      return[phAnz(2,84,'Zeit',String(Math.floor(t+1e-6)),'h','#333')+phAnz(92,150,'ISS-Runden',phZ1(t/1.55),'','#1f618d')+phAb(26,s),`Erde von oben mit zwei Satelliten nach ${Math.round(t)} Stunden. Der geostationäre Satellit steht immer über demselben Ort am Äquator, die ISS ist schon ${abZ(t/1.55,1)}-mal herumgeflogen.`]},
    text(t,fertig){return!t?['Zwei Satelliten, zwei Höhen','Welcher ist schneller?']:fertig?['Ein Tag: 1 Runde oben, gut 15 Runden unten','Der hohe Satellit ist immer über dem roten Ort geblieben.']:['Der gelbe Satellit dreht sich mit der Erde mit','Vom roten Ort aus steht er still am Himmel.']}})}};
