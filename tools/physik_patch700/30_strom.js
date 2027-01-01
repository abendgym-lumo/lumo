/* ---------- 3. Klasse: Stromkreis (3.8 bis 3.10) ---------- */
/* Schaltzeichen, Mitte (x | y), waagrecht in der Leitung */
const puWe=(x,y)=>phRe(x-17,y-3,34,6,'#fff');
const puSzB=(x,y)=>phRe(x-5,y-16,10,32,'#fff')+svgL(x-5,y-14,x-5,y+14,'#222',2.2)+svgL(x+5,y-7,x+5,y+7,'#222',5);
const puSzL=(x,y,h)=>(h>0?puKr(x,y,13+13*h,'#f7dc6f',0,0,' opacity=".6"'):'')+puKr(x,y,13,h>0?'#fff6b8':'#fff','#222',2.2)+svgL(x-9,y-9,x+9,y+9,'#222',2)+svgL(x-9,y+9,x+9,y-9,'#222',2);
const puSzS=(x,y,zu)=>phRe(x-16,y-4,32,8,'#fff')+puKr(x-16,y,3.4,'#222')+puKr(x+16,y,3.4,'#222')+(zu?svgL(x-16,y,x+16,y,'#222',2.6):svgL(x-16,y,x+12,y-15,'#222',2.6));
const puSzM=(x,y,b,c)=>puKr(x,y,14,'#fff',c||'#222',2.4)+puTx(x,y+5.5,b,{s:16,c:c||'#222'});
const puSzR=(x,y,w)=>phRe(x-(w||34)/2,y-8,w||34,16,'#fff',' stroke="#222" stroke-width="2.2"');
const puSz=(alt,f,w)=>({alt,w:w||110,h:50,mw:w||110,svg:()=>svgL(4,25,(w||110)-4,25,'#222',2.2)+f()});
BILDER['pu-sz-batterie']=puSz('Schaltzeichen Batterie: ein langer dünner und ein kurzer dicker Strich',()=>puSzB(55,25)+puTx(36,16,'+',{s:15,c:PU_Q})+puTx(75,16,'−',{s:15,c:PU_I}));
BILDER['pu-sz-lampe']=puSz('Schaltzeichen Lampe: Kreis mit Kreuz',()=>puSzL(55,25));
BILDER['pu-sz-schalter']=puSz('Schaltzeichen offener Schalter',()=>puSzS(55,27));
BILDER['pu-sz-kabel']=puSz('Schaltzeichen Kabel: gerader Strich',()=>'');
BILDER['pu-sz-widerstand']=puSz('Schaltzeichen Widerstand: Rechteck',()=>puSzR(55,25));
BILDER['pu-sz-ampere']=puSz('Schaltzeichen Amperemeter: Kreis mit A',()=>puSzM(55,25,'A',PU_I));
BILDER['pu-sz-volt']=puSz('Schaltzeichen Voltmeter: Kreis mit V',()=>puSzM(55,25,'V',PU_U));
/* Flachbatterie und Lämpchen mit zwei Kabeln, Fälle a bis g */
function puLK(art,an){const zu={b:1,d:1,g:1,k:1}[art],rot='#c0392b',bl='#2c3e50',K=(d,c)=>puPa(d,0,c,3.4);let s=puFb(40,92);const F='C53 12 196 8 198 96 C199 168 262 172 270 146',G='C89 36 176 34 206 78 C222 104 236 128 261 128';
  if(art==='a')s+=K('M53 78 '+F,rot);
  if(art==='b'||art==='k')s+=K('M53 78 '+F,rot)+K('M89 70 '+G,bl);
  if(art==='d')s+=K('M53 78 C53 14 190 20 210 84 C220 112 240 128 261 128',rot)+K('M89 70 C89 34 168 30 176 100 C184 172 262 176 270 146',bl);
  if(art==='c')s+=K('M53 78 C53 10 190 12 212 80 C222 108 240 122 261 121',rot)+K('M89 70 C89 40 160 40 180 92 C192 124 232 134 261 131',bl);
  if(art==='e')s+=K('M50 78 '+F.replace('C53','C50'),rot)+K('M56 78 C56 36 176 34 206 78 C222 104 236 128 261 128',bl);
  if(art==='f')s+=K('M53 78 '+F,rot)+K('M89 70 C89 44 118 40 136 46',bl)+`<g transform="translate(136 46) rotate(22)">${puSch(0,0,false)}</g>`+K('M179 63 C200 74 222 128 261 128',bl)+puTx(196,34,'Schalter offen',{s:13,a:'start'});
  if(art==='g')s+=K('M53 78 '+F,rot)+K('M89 70 C89 44 118 40 136 46',bl)+`<g transform="translate(140 48) rotate(22)">${puPa('M0 0 H40 a7 7 0 0 1 0 14 H8 a5 5 0 0 1 0 -10 H36',0,'#7f8c8d',3)}</g>`+K('M178 63 C200 74 222 128 261 128',bl)+puTx(178,40,'Büroklammer',{s:13,a:'start'});
  return s+puGl(270,146,an&&zu?1:0)+(an&&art==='c'?puTx(300,166,'wird heiß!',{s:13,c:PU_Q}):'')}
ANIM.puleuchtet={unter:'Flachbatterie, Lämpchen, zwei Kabel. Entscheide zuerst, dann drück.',foto:{tx:'**Spiel „Leuchtet es?“:** Baut eure Schaltungen aus dem Schritt davor nach oder spielt das Spiel gemeinsam am Beamer.'},init(box){const J=['Leuchtet','Leuchtet nicht'],R=(a,f,r,w)=>[z=>puLK(a,z>=0),f,J,r,w];
  puQuiz(box,{h:178,R:[R('a','Ein Kabel vom Pluspol zum Fußpunkt der Lampe.',1,'Ein Weg hin genügt nicht. Es fehlt der Weg zurück zur Batterie.'),
   R('b','Ein Kabel zum Fußpunkt, eines zum Gewinde.',0,'Der Kreis ist geschlossen: hinein beim Fußpunkt, durch den Glühdraht, hinaus beim Gewinde.'),
   R('c','Beide Kabel berühren das Gewinde.',1,'Der Strom nimmt die Abkürzung über das Gewinde und geht nicht durch den Glühdraht. Das ist ein Kurzschluss.'),
   R('d','Die Kabel sind vertauscht: Plus ist jetzt am Gewinde.',0,'Der Glühdraht leuchtet in beiden Richtungen.'),
   R('e','Zwei Kabel, aber beide hängen am Pluspol.',1,'Der Kreis muss durch die Batterie gehen, von einem Pol zum anderen.'),
   R('g','Statt eines Stücks Kabel ist eine Büroklammer im Kreis.',0,'Metall leitet. Der Kreis ist geschlossen.'),
   R('f','Alles richtig angeschlossen, aber der Schalter ist offen.',1,'Ein offener Schalter ist eine Lücke im Kreis.')]})}};
/* Elektronen im Kreis, vor und nach der Lampe gezählt */
ANIM.pukreis={unter:'Blaue Kugeln: Elektronen. Sie sind immer im Draht, auch wenn der Schalter offen ist. Zwei Zähler zählen mit.',foto:{k:['▶ Schalter'],neben:true,t:'Der Schalter ist zu. Vor und nach der Lampe sind gleich viele Elektronen vorbeigekommen.'},init(box){
  const TE=12,P=[[56,126],[56,176],[300,176],[300,46],[56,46],[56,66]],L=phWL(P),n=20,v=24;const Lz=(x,y)=>{let q=0;for(let i=1;i<P.length;i++){const a=P[i-1],b=P[i],l=Math.hypot(b[0]-a[0],b[1]-a[1]),t=((x-a[0])*(b[0]-a[0])+(y-a[1])*(b[1]-a[1]))/l;if(t>=0&&t<=l&&Math.abs((x-a[0])*(b[1]-a[1])-(y-a[1])*(b[0]-a[0]))/l<1)return q+t;q+=l}};const q1=Lz(222,176),q2=q1+Math.round((Lz(222,46)-q1)*n/L)*L/n,x2=phWeg(P,q2)[0]/* gleicher Takt, damit beide Zähler immer gleich zeigen */,zl=(q,t)=>{let k=0;for(let i=0;i<n;i++){const s0=(i+.5)*L/n,d=((q-s0)%L+L)%L;if(v*t>=d)k+=1+Math.floor((v*t-d)/L)}return k};
  phSzene(box,{h:226,T:TE,tempo:1,start:'▶ Schalter zu',mal(t,fertig){const an=t>0;let s=phZug(P,'#c8d3de',17)+phZug(P,'#8fa3b5',1);
      for(let i=0;i<n;i++){const p=phWeg(P,((i+.5)*L/n+v*t)%L);if(Math.abs(p[0]-300)<2&&Math.abs(p[1]-111)<24)continue;if(!an&&p[1]===46&&p[0]>98&&p[0]<146)continue;s+=phE(p[0],p[1],6.5)}
      s+=phRe(36,64,40,64,'#34495e',' rx="5"')+phRe(36,64,40,24,'#e67e22',' rx="5"')+puTx(56,83,'+',{s:18,c:'#fff'})+puTx(56,118,'−',{s:20,c:'#fff'})+puTx(82,102,'Batterie',{a:'start'});
      if(!an)s+=phRe(98,34,48,24,'#fff');s+=puSch(99,46,an)+puTx(122,76,an?'zu':'offen',{s:13.5,c:'#444'});
      s+=(an?puKr(300,111,36,'#f7dc6f',0,0,' opacity=".6"'):'')+puKr(300,111,21,an?'#fff6b8':'#f4f8fb','#333',2.4)+puPa('M300 90 V98 l-6 4 l12 6 l-12 6 l12 6 l-6 4 V132',0,an?'#e67e22':'#555',2.4)+puTx(272,116,'Lampe',{a:'end'});
      s+=[[176,222],[46,x2]].map(([y,x])=>phRe(x-16,y-15,32,30,'none',` stroke="${PU_I}" stroke-width="2.6" rx="4"`)+phPf(y>100?168:272,y+(y>100?24:-24),y>100?200:240,y+(y>100?24:-24),an?'#555':'#bbb',2.6)).join('');
      return[phAnz(2,164,'vor der Lampe',String(zl(q1,t)),'',PU_I)+phAnz(172,170,'nach der Lampe',String(zl(q2,t)),'',PU_I)+phAb(18,s),`Stromkreis, Schalter ${an?'geschlossen. Vor und nach der Lampe kommen gleich viele Elektronen vorbei.':'offen. Die Elektronen stehen still.'}`]},
    text(t,fertig){return!t?['Der Schalter ist offen','Im ganzen Draht sind Elektronen, aber keines kommt voran.']:t<2?['Alle setzen sich gleichzeitig in Bewegung','Darum leuchtet die Lampe sofort.']:fertig?['Vor und nach der Lampe: gleich viele Elektronen','Kein Elektron wird verbraucht.']:['Vergleiche die beiden Zähler','Bleiben Elektronen in der Lampe stecken?']}})}};
/* Fahrradkette und Stromkreis */
ANIM.pukette={unter:'Oben ein Fahrradantrieb, unten ein Stromkreis. Gelb ist die Energie, die ankommt.',foto:{k:['▶ Los'],neben:true,t:'Die Kette läuft im Kreis und kommt vollständig zurück. Genauso die Elektronen. Weitergegeben wird Energie.'},init(box){
  const TE=10,rad=(x,y,r,w,c,n)=>puKr(x,y,r,'#fff',c,3.4)+Array.from({length:n},(_,i)=>{const a=w+i*2*Math.PI/n;return svgL(x,y,x+r*Math.cos(a),y+r*Math.sin(a),c,1.8)}).join('');
  const r1=24,r2=12,x1=88,x2=262,y=62,LK=(x2-x1)*2+Math.PI*(r1+r2),kp=q=>{q=((q%LK)+LK)%LK;const l=x2-x1;/* oben: vom Hinterrad zum Kettenblatt ziehend */if(q<l){const u=q/l;return[x2-l*u,y-r2-(r1-r2)*u]}q-=l;if(q<Math.PI*r1){const a=-Math.PI/2-q/r1;return[x1+r1*Math.cos(a),y+r1*Math.sin(a)]}q-=Math.PI*r1;if(q<l){const u=q/l;return[x1+l*u,y+r1-(r1-r2)*u]}q-=l;const a=Math.PI/2-q/r2;return[x2+r2*Math.cos(a),y+r2*Math.sin(a)]};
  const P=[[60,232],[60,262],[300,262],[300,172],[60,172],[60,192]],L=phWL(P);
  phSzene(box,{h:286,T:TE,tempo:1,start:'▶ Los',mal(t){const an=t>0,v=34;let s='';const w1=-v*t/r1,w2=-v*t/r2;
      s+=puKr(x2,y,48,'none','#555',5)+rad(x2,y,46,w2,'#b0bec5',8)+puKr(x2,y,48,'none','#444',5);s+=puKr(x1,y,r1,'#eceff1','#555',3)+puKr(x2,y,r2,'#eceff1','#555',3);
      const ca=Math.cos(w1+.6),sa=Math.sin(w1+.6);s+=svgL(x1-40*ca,y-40*sa,x1+40*ca,y+40*sa,'#7f8c8d',5)+phRe(x1+40*ca-11,y+40*sa-4,22,8,'#2c3e50',' rx="3"')+phRe(x1-40*ca-11,y-40*sa-4,22,8,'#2c3e50',' rx="3"');
      let d='';for(let i=0;i<=80;i++){const p=kp(i*LK/80);d+=(i?'L':'M')+f1(p[0])+' '+f1(p[1])}s+=puPa(d+'Z',0,'#9aa5b1',2);for(let i=0;i<40;i++){const p=kp(i*LK/40+v*t);s+=puKr(p[0],p[1],3.6,i===0?PU_Q:'#34495e')}
      s+=puTx(8,16,'du trittst',{a:'start',c:'#333'})+puTx(176,34,'Kette',{c:'#34495e'})+puTx(352,122,'Hinterrad',{a:'end',c:'#333'});
      s+=svgL(10,128,350,128,'#d5dbe3',1.5);
      s+=phZug(P,'#c8d3de',13);for(let i=0;i<22;i++){const p=phWeg(P,(i*L/22+v*t)%L);if(Math.abs(p[0]-300)<2&&Math.abs(p[1]-217)<20)continue;s+=i===0?puKr(p[0],p[1],6,PU_Q)+svgL(p[0]-3,p[1],p[0]+3,p[1],'#fff',1.8):phE(p[0],p[1],5.6)}
      s+=phRe(42,188,36,50,'#34495e',' rx="5"')+phRe(42,188,36,19,'#e67e22',' rx="5"')+puTx(60,203,'+',{s:16,c:'#fff'})+puTx(60,231,'−',{s:18,c:'#fff'})+phLp(300,217,an?.8:0,17);
      s+=puTx(86,222,'Batterie',{a:'start'})+puTx(180,194,'Elektronen',{c:PU_I})+puTx(274,222,'Lampe',{a:'end'});
      if(an){const q=(t*.5)%1,g=x=>puKr(x,0,0,'none');[0,1].forEach(i=>{const u=(q+i*.5)%1;s+=`<path d="M0 -8 L6 0 L1 0 L4 9 L-6 -2 L-1 -2 Z" transform="translate(${f1(112+u*126)} 104)" fill="#f1c40f" stroke="#9a7d0a" stroke-width="1"/>`+`<path d="M0 -8 L6 0 L1 0 L4 9 L-6 -2 L-1 -2 Z" transform="translate(${f1(88+u*190)} 242)" fill="#f1c40f" stroke="#9a7d0a" stroke-width="1"/>`})}
      return[s,'Oben Fahrradkette mit Kettenblatt und Hinterrad, unten Stromkreis mit Batterie und Lampe. Kette und Elektronen laufen im Kreis.']},
    text(t,fertig){return!t?['Was haben Kette und Stromkreis gemeinsam?','Ein Kettenglied und ein Elektron sind rot.']:fertig?['Beide kommen vollständig zurück','Angekommen ist nur Energie (gelb).']:['Schau dem roten Kettenglied und dem roten Elektron nach','Alle Glieder bewegen sich gleichzeitig.']}})}};
/* Prüfstrecke: Was leitet? */
const PU_LEIT=[['Eisennagel',1,'#95a5a6'],['Alufolie',1,'#cfd8dc'],['Münze',1,'#c9a227'],['Holzstab',0,'#c8965a'],['Lineal',0,'#9bd3f5'],['Glasstab',0,'#d6eef2'],['Bleistiftmine',.35,'#3b3b3b'],['Radiergummi',0,'#f5b7b1']];
const puDing=(i,x,y,g)=>{const c=PU_LEIT[i][2],o=' stroke="#333" stroke-width="1.6"';g=g||1;return`<g transform="translate(${x} ${y}) scale(${g})">`+[()=>phRe(-24,-2.5,44,5,c,o)+phRe(-28,-7,5,14,c,o)+puPo([[20,-2.5],[28,0],[20,2.5]],c,'#333',1.4),()=>puPo([[-28,-7],[-12,-10],[4,-6],[18,-9],[28,-5],[26,7],[10,9],[-8,6],[-26,8]],c,'#333',1.6)+svgL(-12,-9,-6,6,'#fff',1.6)+svgL(6,-6,2,8,'#fff',1.6),()=>puKr(0,0,15,'#d5dbdb','#333',1.6)+puKr(0,0,10.5,c,'#7d6608',1.4)+puTx(0,5,'1',{s:13}),()=>phRe(-28,-4,56,8,c,o+' rx="3"')+svgL(-20,-1,10,-1,'#8d5524',1),()=>phRe(-28,-7,56,14,c,o)+[0,1,2,3,4,5,6,7,8].map(k=>svgL(-24+k*6,-7,-24+k*6,k%2?-3:0,'#1b4f72',1.1)).join(''),()=>phRe(-28,-4,56,8,c,o+' rx="4"')+svgL(-22,-1.5,18,-1.5,'#fff',2),()=>phRe(-28,-2,56,4,c,' rx="1"'),()=>phRe(-20,-9,40,18,c,o+' rx="3"')+phRe(-20,-9,13,18,'#5dade2',o+' rx="3"')][i]()+'</g>'};
ANIM.puleiter={unter:'Klick auf einen Gegenstand. Er kommt in die Lücke im Stromkreis.',foto:{tx:'**Prüfstrecke:** Eine Lücke im Stromkreis, in die ihr nacheinander verschiedene Gegenstände klemmt. In Lumo auch zum Anklicken.'},init(box){
  puWerk(box,{h:262,S:{i:-1,da:{}},klick(S,k){S.i=+k;S.da[k]=1},knopf:[['↺ Von vorne',S=>{S.i=-1;S.da={}}]],mal(S){const h=S.i<0?0:PU_LEIT[S.i][1];let s=puPa('M58 62 V22 H302 V34',0,'#333',3)+puPa('M58 112 V132 H132 M228 132 H302 V98',0,'#333',3);
      s+=phRe(38,56,40,58,'#34495e',' rx="5"')+phRe(38,56,40,22,'#e67e22',' rx="5"')+puTx(58,73,'+',{s:17,c:'#fff'})+puTx(58,105,'−',{s:19,c:'#fff'})+phLp(302,66,h,20)+svgL(302,34,302,46,'#333',3)+svgL(302,86,302,98,'#333',3);
      s+=phRe(128,124,24,16,'#c0392b',' rx="3" stroke="#333" stroke-width="1.4"')+phRe(208,124,24,16,'#c0392b',' rx="3" stroke="#333" stroke-width="1.4"');if(S.i>=0)s+=puDing(S.i,180,132,1.05);else s+=puTx(180,137,'?',{s:20,c:'#888'});
      s+=puTx(180,62,S.i<0?'Was schließt die Lücke?':PU_LEIT[S.i][0],{s:16})+(S.i<0?'':puTx(180,84,h===0?'leitet nicht':h<1?'leitet ein wenig':'leitet gut',{s:15,c:h?PU_G:PU_Q}));
      PU_LEIT.forEach(([n,l],i)=>{const x=46+(i%4)*89.5,y=180+Math.floor(i/4)*52;s+=puKl(i,n,phRe(x-42,y-22,84,48,S.i===i?'#fff4d6':'#f5f7fa',` rx="8" stroke="${S.i===i?'#c77700':'#b8c0cc'}" stroke-width="${S.i===i?2.4:1.4}"`)+puDing(i,x,y-7,.82)+puTx(x,y+20,n,{s:12,b:0,c:'#222'})+(S.da[i]?puKr(x+34,y-15,6.5,l?PU_G:'#fff',l?PU_G:PU_Q,2):''),S.i===i)});
      return[s,'Stromkreis mit Lücke. '+(S.i<0?'Noch leer.':PU_LEIT[S.i][0]+(h?' leitet, die Lampe leuchtet'+(h<1?' schwach.':'.'):' leitet nicht, die Lampe bleibt dunkel.'))]},
    text(S){const n=Object.keys(S.da).length;return S.i<0?['Sag zuerst, was du vermutest','Dann klick einen Gegenstand an.']:n<8?[`${n} von 8 untersucht`,'Grüner Punkt: leitet. Roter Ring: leitet nicht.']:['Alle 8 untersucht','Was haben die guten Leiter gemeinsam?']}})}};
/* Bilder */
BILDER['pu-sk-lampe']={alt:'Schnitt durch ein Glühlämpchen. Der Weg des Stroms führt vom Fußpunkt durch den Glühdraht zum Gewinde.',w:400,h:260,mw:430,dneben:true,unter:'Der Weg durch die Lampe: hinein beim Fußpunkt, durch den Glühdraht, hinaus beim Gewinde (oder umgekehrt).',svg(){let s=puPa('M168 148 C164 126 134 116 134 78 A66 66 0 0 1 266 78 C266 116 236 126 232 148 Z','#fffbe0','#333',2.6)+phRe(166,148,68,66,'#c5cbd1',' stroke="#333" stroke-width="2.4"')+[160,174,188,202].map(y=>svgL(164,y+4,236,y-4,'#777',1.8)).join('')+puPo([[174,214],[226,214],[212,236],[188,236]],'#5d6d7e','#333',2)+phRe(186,214,28,8,'#222');
   s+=puPa('M200 234 C200 190 176 176 178 92 l7 -12 l8 14 l8 -14 l8 14 l8 -14 l7 12 C224 150 228 168 232 180',0,PU_U,4);[[200,214],[181,140],[224,140]].forEach(([x,y],i)=>s+=i<2?phPf(x,y+12,x-(i?1:0),y-6,PU_U,4):phPf(x-1,y-8,x+1,y+10,PU_U,4));
   return s+puNot(60,80,178,84,'Glühdraht',{dx:-4,dy:-6})+puNot(330,60,262,58,'Glaskolben',{dx:16,dy:-6})+puNot(330,182,234,182,'Gewinde',{dx:16,dy:-6})+puNot(70,232,190,230,'Fußpunkt',{dx:-4,dy:-6})}};
BILDER['pu-sk-plan']={alt:'Links eine Batterie, ein Schalter und eine Lampe mit Kabeln, rechts derselbe Stromkreis als Schaltplan.',w:520,h:190,mw:560,svg(){let s=puFb(24,104)+puPa('M37 90 C37 34 70 40 84 46',0,'#c0392b',3.2)+`<g transform="translate(86 46)">${puSch(0,0,true)}</g>`+puPa('M134 46 C190 52 158 176 210 156',0,'#c0392b',3.2)+puPa('M73 82 C80 66 130 84 160 110 C176 124 190 138 202 139',0,'#2c3e50',3.2)+puGl(211,156,.8);
   s+=phPf(252,100,282,100,'#777',4);const X=306,Y=46;s+=phRe(X,Y,186,104,'none',' stroke="#222" stroke-width="2.4"')+puSzB(X+93,Y+104)+puSzS(X+93,Y,true)+`<g transform="translate(${X+186} ${Y+52})">${puSzL(0,0,.6)}</g>`;return s+puTx(120,24,'So sieht es aus',{s:15})+puTx(X+93,24,'So zeichnet man es',{s:15})+puTx(X+74,Y+128,'+',{s:16,c:PU_Q})+puTx(X+112,Y+128,'−',{s:17,c:PU_I})}};
const puPlan2=(z1,z2,z3,h)=>{/* Schaltplan: Batterie unten, S1 in der Hauptleitung, Lampe A, Lampe B mit S2 parallel */let s=puPa('M40 150 H320 V110 M40 150 V40 H230 V64 M230 126 V150',0,'#222',2.3)+puPa('M230 40 H320 V60',0,'#222',2.3)+puPa('M230 64 V126 M320 60 V110',0,'#222',2.3);s+=puSzB(120,150)+puSzS(120,40,z1)+puSzL(230,95,h?.7*(z1?1:0):0)+`<g transform="translate(320 68) rotate(90)">${puSzS(0,0,z2)}</g>`+puSzL(320,112,h&&z1&&z2?.7:0);return s+puTx(120,20,'S1',{s:16})+puTx(346,72,'S2',{s:16,a:'start'})+puTx(206,101,'A',{s:17,a:'end'})+puTx(346,118,'B',{s:17,a:'start'})};
BILDER['pu-sk-haus']={alt:'Schaltplan: Schalter S1 ist geschlossen, Schalter S2 vor Lampe B ist offen. Lampe A und Lampe B haben je einen eigenen Weg.',w:380,h:176,mw:420,svg:()=>puPlan2(true,false)};
