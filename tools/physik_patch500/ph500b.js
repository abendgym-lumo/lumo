 /* Physik Oberstufe (patch500) */
 /* Bilder für die Physik-Lernpfade Modul 1 und 2 (30.12.2026). Hilfen: svgL, svgT, svgP, f1. */
 /* Skizzen für Merkboxen (Johannes 30.12., 23:46: „Schöne Zeichnungen in die Merkbox!“), höchstens 170 px breit; Orange = Weg, Blau = Geschwindigkeit */
 'ph-mb-st1':{alt:'Weg-Zeit-Diagramm: eine Gerade durch den Ursprung, im Steigungsdreieck stehen t und s, die Steigung ist v',w:170,h:140,mw:172,svg:()=>phMb('t','s','#d35400')+`<path d="M50 98 L116 98 L116 43 Z" fill="#1e8449" fill-opacity=".18"/>`+svgL(50,98,116,98,'#1e8449',2.2)+svgL(116,98,116,43,'#1e8449',2.2)+svgL(26,118,146,18,'#d35400',3.2)+svgT(88,113,'Δt',{s:14,b:1,a:'middle',c:'#1e8449'})+svgT(121,76,'Δs',{s:14,b:1,c:'#1e8449'})+svgT(38,40,'Steigung v',{s:14,b:1,c:'#1f4e9e'})},
 'ph-mb-vt1':{alt:'Geschwindigkeit-Zeit-Diagramm: eine waagrechte Linie, die Fläche darunter ist der Weg s',w:170,h:140,mw:172,svg:()=>phMb('t','v','#1f4e9e')+`<rect x="26" y="52" width="104" height="66" fill="#d35400" fill-opacity=".28"/>`+svgL(130,52,130,118,'#a04000',1.4,'4 4')+svgL(26,52,142,52,'#1f4e9e',3.2)+svgT(78,90,'Fläche s',{s:15,b:1,a:'middle',c:'#a04000'})},
 'ph-mb-vt2':{alt:'Geschwindigkeit-Zeit-Diagramm: eine steigende Gerade durch den Ursprung, die Dreiecksfläche darunter ist der Weg s, die Steigung ist a',w:170,h:140,mw:172,svg:()=>phMb('t','v','#1f4e9e')+`<path d="M26 118 L130 32 L130 118 Z" fill="#d35400" fill-opacity=".28"/>`+svgL(130,32,130,118,'#a04000',1.4,'4 4')+svgL(26,118,142,22,'#1f4e9e',3.2)+svgT(94,107,'Fläche s',{s:15,b:1,a:'middle',c:'#a04000'})+svgT(36,42,'Steigung a',{s:14,b:1,c:'#1f4e9e'})},
 'ph-mb-st2':{alt:'Weg-Zeit-Diagramm: eine Parabel. Nach der Zeit t ist der Weg s, nach der doppelten Zeit 2t der Weg 4s',w:170,h:140,mw:172,svg(){let d='';for(let u=0;u<=2.08;u+=0.08)d+=(d?'L':'M')+f1(26+u*52)+' '+f1(118-u*u*21.5)+' ';return phMb('t','s','#d35400')+svgL(26,96.5,78,96.5,'#a04000',1.4,'4 4')+svgL(78,96.5,78,118,'#a04000',1.4,'4 4')+svgL(26,32,130,32,'#a04000',1.4,'4 4')+svgL(130,32,130,118,'#a04000',1.4,'4 4')+`<path d="${d}" fill="none" stroke="#d35400" stroke-width="3.2"/><circle cx="78" cy="96.5" r="4" fill="#d35400"/><circle cx="130" cy="32" r="4" fill="#d35400"/>`+svgT(21,101,'s',{s:14,b:1,a:'end',c:'#a04000'})+svgT(21,37,'4s',{s:14,b:1,a:'end',c:'#a04000'})+svgT(78,133,'t',{s:14,b:1,a:'middle',c:'#333'})+svgT(130,133,'2t',{s:14,b:1,a:'middle',c:'#333'})}},
 'ph-mb-brems':{alt:'Zwei Balken: Beim Tempo v ein Stück Reaktionsweg und ein Stück Bremsweg. Beim doppelten Tempo zwei Stücke Reaktionsweg und vier Stücke Bremsweg.',w:330,h:112,mw:330,svg(){let s='';const B=(y,n,m)=>{for(let i=0;i<n;i++)s+=`<rect x="${34+i*46}" y="${y}" width="46" height="22" fill="#f0a30a" stroke="#fff" stroke-width="1.6"/>`;for(let i=0;i<m;i++)s+=`<rect x="${34+(n+i)*46}" y="${y}" width="46" height="22" fill="#c0392b" stroke="#fff" stroke-width="1.6"/>`};
   s+=svgT(28,29,'v',{s:15,b:1,a:'end',c:'#1f4e9e'})+svgT(28,79,'2v',{s:15,b:1,a:'end',c:'#1f4e9e'});B(13,1,1);B(63,2,4);
   s+=svgT(134,29,'Reaktion',{s:14,b:1,c:'#7d5a00'})+svgT(204,29,'+ Bremsen',{s:14,b:1,c:'#922b21'})+svgT(80,103,'2-mal so lang',{s:14,b:1,a:'middle',c:'#7d5a00'})+svgT(218,103,'4-mal so lang',{s:14,b:1,a:'middle',c:'#922b21'});return s}},
 /* Beschriftete Zeichnungen neben den Animationen (Johannes 30.12., 23:50: „Das Dreieck schön zeichnen, beschriften“) */
 'ph-st-dreieck':{alt:'Weg-Zeit-Diagramm von Mia: eine Gerade. Zwischen den Punkten bei 5 s und bei 8 s ist das Steigungsdreieck mit den Seiten Δt und Δs eingezeichnet.',w:380,h:250,mw:470,dneben:true,unter:'Das Steigungsdreieck: waagrecht die Zeit Δt, senkrecht der Weg Δs.',svg:()=>phDk('s',28,3.3,10,[5,25],[8,40],['5 s','8 s','25 m','40 m'],['Δt','Δs'],'#d35400')},
 'ph-vt-dreieck':{alt:'Geschwindigkeit-Zeit-Diagramm von Tom: eine steigende Gerade. Zwischen den Punkten bei 2 s und bei 5 s ist das Steigungsdreieck mit den Seiten Δt und Δv eingezeichnet.',w:380,h:250,mw:470,dneben:true,unter:'Das Steigungsdreieck: waagrecht die Zeit Δt, senkrecht die Änderung der Geschwindigkeit Δv.',svg:()=>phDk('v',46,13.6,6,[2,4],[5,10],['2 s','5 s','4 m/s','10 m/s'],['Δt','Δv'],'#1f4e9e')},
 'ph-fl-rechteck':{alt:'Geschwindigkeit-Zeit-Diagramm von Mia: Unter der waagrechten Linie liegt ein Rechteck mit den Seiten t = 10 s und v = 5 m/s. Seine Fläche ist der Weg s.',w:380,h:230,mw:470,dneben:true,unter:'Die Fläche unter der blauen Linie ist der Weg, hier ein Rechteck.',svg:()=>phFl('r','t = 10 s','v = 5 m/s')},
 'ph-fl-dreieck':{alt:'Geschwindigkeit-Zeit-Diagramm von Tom: Unter der steigenden Geraden liegt ein Dreieck mit den Seiten t = 6 s und v = 12 m/s. Seine Fläche ist der Weg s, sie ist halb so groß wie das strichlierte Rechteck.',w:380,h:230,mw:470,dneben:true,unter:'Die Fläche unter der blauen Linie ist der Weg. Das Dreieck ist halb so groß wie das strichlierte Rechteck.',svg:()=>phFl('d','t = 6 s','v = 12 m/s')},
 'ph-fl-dreieck-a':{alt:'Dasselbe Dreieck allgemein beschriftet: Seiten t und v = a · t, Fläche s.',w:380,h:230,mw:470,dneben:true,unter:'Dasselbe Dreieck ohne Zahlen.',svg:()=>phFl('d','t','v = a · t')},
 'ph-fl-brems':{alt:'Geschwindigkeit-Zeit-Diagramm beim Bremsen: Die Linie fällt vom Tempo v bis null. Darunter liegt ein Dreieck mit den Seiten v und Bremszeit t, seine Fläche ist der Bremsweg s.',w:380,h:230,mw:470,dneben:true,unter:'Beim Bremsen fällt die blaue Linie bis null. Die Dreiecksfläche ist der Bremsweg.',svg:()=>phFl('b','Bremszeit t','v')},
 'ph-tempo30':{alt:'Anhaltewege im Vergleich. Tempo 50: 14 m Reaktionsweg und 10 m Bremsweg, das Auto steht nach 24 m. Tempo 30: 8 m Reaktionsweg und 4 m Bremsweg, das Auto steht nach 12 m. Bei 15 m steht ein Kind.',w:380,h:200,mw:500,dneben:true,unter:'Gelb: Reaktionsweg, rot: Bremsweg (gerundet, Reaktionszeit 1 s, trockene Straße).',svg(){const X=m=>14+m*14.4,G='#f4d03f',R='#c0392b',z=(y,v,a,b)=>phRe(0,y,380,40,'#dfe4e6')+svgT(X(0),y-9,'Tempo '+v+': steht nach '+(a+b)+' m',{s:15.5,b:1,c:'#1f4e9e'})+phRe(X(0),y+5,a*14.4,30,G)+phRe(X(a),y+5,b*14.4,30,R)+svgT(X(a/2),y+26,a+' m',{s:16,b:1,a:'middle'})+svgT(X(a+b/2),y+26,b+' m',{s:16,b:1,a:'middle',c:'#fff'});return z(30,50,14,10)+z(122,30,8,4)+svgL(X(15),24,X(15),166,'#222',2,'5 4')+phTomS(X(15),156,0.9,{hemd:'#1e8449',mund:'o'})+svgT(X(15),184,'Kind bei 15 m',{s:15.5,b:1,a:'middle'})}},
 'ph-reh':{alt:'Ein Auto fährt mit 90 km/h, das Reh steht 50 m vor ihm auf der Straße.',w:380,h:128,mw:470,dneben:true,svg:()=>phRe(0,0,380,62,'#e4f0dc')+phRe(0,62,380,30,'#aab7b8')+[0,1,2,3,4,5].map(i=>svgL(14+i*66,78,44+i*66,78,'#fff',2.4)).join('')+lfAuto(48,76,1,0)+phReh(322,72,1.05)+svgT(48,26,'90 km/h',{s:16,b:1,a:'middle',c:'#1f4e9e'})+maszPf(82,106,304,106,'#a04000',{w:2.2})+svgT(193,125,'50 m',{s:16,b:1,a:'middle',c:'#a04000'})},
 'ph-fall-v':{alt:'Ein fallender Stein nach 0, 1, 2 und 3 Sekunden. Der blaue Geschwindigkeitspfeil wird in jeder Sekunde um 10 m/s länger: 0, 10, 20, 30 m/s.',w:380,h:236,mw:470,dneben:true,unter:'Der blaue Pfeil ist die Geschwindigkeit. In jeder Sekunde kommen 10 m/s dazu.',svg(){let s=phRe(0,0,380,236,'#eaf2f8');for(let i=0;i<4;i++){const x=52+i*92;s+=svgT(x,24,i+' s',{s:16,b:1,a:'middle',c:'#333'});if(i)s+=phPf(x,56,x,56+i*48,'#1f4e9e',4.4)+[...Array(i-1)].map((_,k)=>svgL(x-9,56+(k+1)*48,x+9,56+(k+1)*48,'#1f4e9e',2)).join('');s+=`<path d="M${x-11} 48 l5 -9 l10 -1 l7 8 l-3 9 l-12 2 Z" fill="#8d8d8d" stroke="#555" stroke-width="1.4"/>`+svgT(x,i?82+i*48:84,i*10+' m/s',{s:16,b:1,a:'middle',c:'#1f4e9e'})}return s}},
 'ph-mb-fall':{alt:'Fallwege aus der Ruhe: nach der Zeit t der Weg s, nach der doppelten Zeit 2t der Weg 4s',w:170,h:190,mw:172,svg(){let s=svgL(60,16,60,176,'#222',1.8);for(const[y,a,b]of[[16,'0',''],[56,'t','s'],[176,'2t','4s']])s+=svgL(52,y,68,y,'#222',1.8)+`<circle cx="92" cy="${y}" r="8" fill="#8d8d8d" stroke="#555" stroke-width="1.4"/>`+svgT(46,y+5,a,{s:15,b:1,a:'end',c:'#333'});return s+svgL(92,24,92,46,'#d35400',2.4,'4 4')+svgL(92,64,92,166,'#d35400',2.4,'4 4')+maszPf(118,16,118,56,'#a04000',{w:1.8,k:9})+svgT(126,41,'s',{s:16,b:1,c:'#a04000'})+maszPf(140,16,140,176,'#a04000',{w:1.8,k:9})+svgT(147,121,'4s',{s:16,b:1,c:'#a04000'})}},
 'ph-luftkraft':{alt:'Vier Bilder vom Fallschirmsprung mit Kraftpfeilen. Nach dem Absprung ist die Gewichtskraft größer als der Luftwiderstand, dann sind beide gleich groß. Nach dem Öffnen ist der Luftwiderstand größer, vor der Landung sind beide wieder gleich groß.',w:480,h:250,mw:560,unter:'Grün die Gewichtskraft F_G, rot der Luftwiderstand F_Luft. Die Gewichtskraft bleibt immer gleich groß.',svg(){let s=phRe(0,0,480,250,'#eaf2f8');const y=158;
   [['1. kurz nach','dem Absprung',12,0],['2. nach','etwa 10 s',46,0],['3. Schirm','geht auf',84,1],['4. vor der','Landung',46,1]].forEach(([a,b,l,o],i)=>{const x=i*120,m=x+46;if(i)s+=svgL(x,8,x,242,'#fff',4);s+=svgT(x+60,20,a,{s:14,b:1,a:'middle',c:'#333'})+svgT(x+60,37,b,{s:14,b:1,a:'middle',c:'#333'});
    if(o){const w=i===2?26:36,yt=i===2?80:78;s+=svgL(m-w,yt+14,m-3,y-28,'#333',1.1)+svgL(m+w,yt+14,m+3,y-28,'#333',1.1)+`<path d="M${m-w} ${yt+14} Q${m} ${yt-28} ${m+w} ${yt+14} Q${m+w*.66} ${yt+7} ${m+w*.33} ${yt+14} Q${m} ${yt+7} ${m-w*.33} ${yt+14} Q${m-w*.66} ${yt+7} ${m-w} ${yt+14} Z" fill="#e67e22" stroke="#a04000" stroke-width="1.4"/>`}
    s+=phTomS(m,y+14,.88,{arme:o?[[-8,-14],[8,-14]]:[[-15,-9],[15,-9]],mund:i%2?'lach':'o'});
    const p=x+94;s+=phPf(p,y+4,p,y+50,'#1d8348',4.6)+phPf(p,y-2,p,y-2-l,'#c0392b',4.6)+`<circle cx="${p}" cy="${y+1}" r="3.6" fill="#222"/>`+svgT(p-8,y+46,'F_G',{s:15,b:1,a:'end',c:'#1d8348'})+svgT(p+18,y-l-(i===2?10:9),'F_Luft',{s:14,b:1,a:'end',c:'#c0392b',bg:'#eaf2f8'})+svgT(x+60,y+76,['F_G > F_Luft','F_G = F_Luft','F_G < F_Luft','F_G = F_Luft'][i].replace('<','&lt;').replace('>','&gt;'),{s:14,b:1,a:'middle',c:'#333'})});return s}},
 'ph-wurf-waag':{alt:'Waagrechter Wurf: Die Bahn ist eine halbe Parabel. Links fällt ein zweiter Ball senkrecht, beide sind zu jeder Zeit gleich hoch. Beschriftet sind die Abwurfgeschwindigkeit v₀, die Höhe h und die Wurfweite s.',w:380,h:262,mw:470,dneben:true,unter:'Bahn beim waagrechten Wurf (rot), daneben der fallende Ball (blau). Gleiche Zeit, gleiche Höhe.',svg(){const X=i=>86+i*46,Y=i=>36+i*i*11,o=212;let s=svgL(20,o,372,o,'#1d8348',2.4),d='';for(let i=0;i<=4.001;i+=.1)d+=(d?'L':'M')+f1(X(i))+' '+f1(Y(i))+' ';
   for(let i=1;i<=4;i++)s+=svgL(86,Y(i),X(i),Y(i),'#95a5a6',1.4,'4 4');s+=`<path d="${d}" fill="none" stroke="#c0392b" stroke-width="2.6"/>`;for(let i=0;i<=4;i++)s+=`<circle cx="86" cy="${f1(Y(i))}" r="6.5" fill="#1f4e9e"/>`+(i?`<circle cx="${X(i)}" cy="${f1(Y(i))}" r="6.5" fill="#c0392b"/>`:'');
   s+=phPf(94,36,160,36,'#c0392b',3.4)+svgT(166,41,'v₀',{s:18,b:1,c:'#c0392b'})+maszPf(56,36,56,o,'#1f4e9e',{w:2})+svgT(46,128,'h',{s:18,b:1,a:'end',c:'#1f4e9e'})+maszPf(86,o+18,X(4),o+18,'#7b241c',{w:2})+svgT(178,o+40,'Wurfweite s',{s:16,b:1,a:'middle',c:'#7b241c'});return s}},
 'ph-klippe':{alt:'Eine Klippe, 20 m hoch. Am Fuß ragen Felsen 6 m weit ins Wasser. Oben steht eine Springerin, gesucht ist ihre Absprunggeschwindigkeit v₀.',w:380,h:264,mw:470,dneben:true,zeig:true,svg(){let s=phRe(0,0,380,264,'#eaf2f8')+phRe(100,204,280,60,'#85c1e9')+`<path d="M0 44 L98 44 L104 90 L99 140 L106 204 L106 264 L0 264 Z" fill="#a1887f" stroke="#6d4c41" stroke-width="1.6"/><path d="M104 206 L118 188 L134 198 L150 184 L168 197 L182 190 L196 212 L196 226 L104 226 Z" fill="#8d6e63" stroke="#5d4037" stroke-width="1.5"/>`;
   let d='';for(let u=0;u<=1.001;u+=.05)d+=(d?'L':'M')+f1(98+u*128)+' '+f1(22+u*u*184)+' ';s+=`<path d="${d}" fill="none" stroke="#c0392b" stroke-width="2.2" stroke-dasharray="6 5"/>`+phTomS(90,44,.72,{arme:[[12,-8],[12,-5]],hemd:'#8e44ad',haar:'#6e2c00'})+phPf(108,20,162,20,'#c0392b',3.4)+svgT(168,26,'v₀ = ?',{s:17,b:1,c:'#c0392b'});
   s+=svgL(240,204,300,204,'#fff',2)+maszPf(262,44,262,204,'#1f4e9e',{w:2})+svgL(98,44,270,44,'#777',1.2,'4 4')+svgT(272,128,'20 m',{s:17,b:1,c:'#1f4e9e'})+maszPf(104,240,196,240,'#4e342e',{w:2})+svgT(150,258,'6 m',{s:16,b:1,a:'middle',c:'#4e342e'});return s}},
 'ph-wurf-schief':{alt:'Schiefer Wurf: Die Bahn ist eine Parabel. Beschriftet sind Abwurfgeschwindigkeit v₀, Abwurfwinkel α, höchster Punkt genau in der Mitte und die Wurfweite.',w:380,h:214,mw:470,dneben:true,unter:'Der höchste Punkt liegt genau über der Mitte der Wurfweite.',svg(){const x0=34,x1=346,o=164,H=112;let s='',d='';for(let u=0;u<=1.001;u+=.04)d+=(d?'L':'M')+f1(x0+u*(x1-x0))+' '+f1(o-4*u*(1-u)*H)+' ';const m=(x0+x1)/2,a=Math.atan(4*H/(x1-x0));
   s+=svgL(12,o,372,o,'#1d8348',2.4)+svgL(m,o,m,o-H,'#777',1.4,'5 5')+`<path d="${d}" fill="none" stroke="#c0392b" stroke-width="3"/>`+phPf(x0,o,x0+92*Math.cos(a),o-92*Math.sin(a),'#1f4e9e',3.8)+svgT(x0+56,o-94,'v₀',{s:18,b:1,a:'end',c:'#1f4e9e'})+`<path d="M${x0+42} ${o} A42 42 0 0 0 ${f1(x0+42*Math.cos(a))} ${f1(o-42*Math.sin(a))}" fill="none" stroke="#333" stroke-width="1.8"/>`+svgT(x0+24,o-7,'α',{s:17,b:1,c:'#333'});
   s+=`<circle cx="${m}" cy="${o-H}" r="6" fill="#c0392b"/>`+svgT(m,o-H-14,'höchster Punkt',{s:16,b:1,a:'middle',c:'#c0392b'})+maszPf(x0,o+16,x1,o+16,'#7b241c',{w:2})+svgT(m,o+38,'Wurfweite',{s:16,b:1,a:'middle',c:'#7b241c'});return s}},
 'ph-vektor':{alt:'Zwei Pfeile: Ein Vektor hat Betrag und Richtung, dargestellt als Pfeil; ein Skalar ist nur eine Zahl mit Einheit.',w:560,h:200,mw:420,
  unter:'Ein Vektor (Pfeil) hat Betrag und Richtung. Ein Skalar ist nur eine Zahl mit Einheit.',
  svg(){let s='';s+=svgT(20,30,'Vektor: Betrag und Richtung',{s:16,b:1});
   const pf=(x1,y1,x2,y2,c)=>{const a=Math.atan2(y2-y1,x2-x1),k=12;return svgL(x1,y1,x2-Math.cos(a)*6,y2-Math.sin(a)*6,c,3.5)+svgP([[x2,y2],[x2-k*Math.cos(a-.45),y2-k*Math.sin(a-.45)],[x2-k*Math.cos(a+.45),y2-k*Math.sin(a+.45)]],c)};
   s+=pf(40,74,200,74,'#1f4e9e')+svgT(120,62,'v = 20 m/s nach rechts',{s:13,a:'middle',c:'#1f4e9e'});
   s+=pf(40,180,150,110,'#c0392b')+svgT(162,126,'F = 30 N',{s:13,c:'#c0392b'})+svgT(162,144,'schräg nach oben',{s:13,c:'#c0392b'});
   s+=svgL(300,50,300,185,'#999',1,'4 4');
   s+=svgT(320,30,'Skalar: nur eine Zahl',{s:16,b:1});
   [['m = 70 kg',80],['t = 12 s',110],['E = 500 J',140],['T = 20 °C',170]].forEach(([t,y])=>s+=svgT(330,y,t,{s:15}));
   return s}},
 'ph-kraftaddition':{alt:'Drei Fälle. Gleiche Richtung: 3 N und 4 N ergeben 7 N. Gegenrichtung: 5 N und 2 N ergeben 3 N. Schräg: Die Diagonale des Parallelogramms aus F₁ und F₂ ist die resultierende Kraft.',w:400,h:292,mw:500,dneben:true,unter:'Grün die einzelnen Kräfte, rot die resultierende Kraft.',svg(){const G='#1e8449',R='#c0392b',U=26,z=(y,t)=>svgT(8,y,t,{s:15,b:1});
   return z(18,'gleiche Richtung')+svgT(20+1.5*U,42,'3 N',{s:14.5,b:1,a:'middle',c:G})+svgT(20+5*U,42,'4 N',{s:14.5,b:1,a:'middle',c:G})+phPf(20,50,20+3*U,50,G,4.6)+phPf(20+3*U,50,20+7*U,50,G,4.6)+phPf(20,68,20+7*U,68,R,5.4)+svgT(30+7*U,74,'7 N',{s:16,b:1,c:R})
   +z(104,'Gegenrichtung')+svgT(20+2*U,128,'5 N',{s:14.5,b:1,a:'middle',c:G})+phPf(20,136,20+5*U,136,G,4.6)+phPf(20+5*U,150,20+3*U,150,G,4.6)+svgT(28+5*U,155,'2 N',{s:14.5,b:1,c:G})+phPf(20,166,20+3*U,166,R,5.4)+svgT(30+3*U,176,'3 N',{s:16,b:1,c:R})
   +z(206,'schräg')+svgL(150,216,310,240,'#555',1.5,'5 4')+svgL(180,272,310,240,'#555',1.5,'5 4')+phPf(20,248,150,216,G,4.6)+phPf(20,248,180,272,G,4.6)+phPf(20,248,310,240,R,5.4)+svgT(94,220,'F₁',{s:16,b:1,a:'middle',c:G})+svgT(92,282,'F₂',{s:16,b:1,a:'middle',c:G})+svgT(318,246,'Summe',{s:16,b:1,c:R})}},
 'ph-hang':{alt:'Ein Klotz liegt auf einer schiefen Ebene mit 30 Grad. Die Gewichtskraft zeigt senkrecht nach unten und ist zerlegt in die Hangabtriebskraft entlang der Ebene und die Normalkraft senkrecht zur Ebene.',w:400,h:250,mw:500,dneben:true,unter:'Der grüne Pfeil F_G wird in zwei Pfeile zerlegt: F_H bergab, F_N senkrecht auf die Fläche.',svg(){const al=Math.PI/6,c=Math.cos(al),n=Math.sin(al),cx=205,cy=222-175*Math.tan(al),L=112,mx=cx-17*n,my=cy-17*c;const H=[mx-L*n*c,my+L*n*n],N=[mx+L*c*n,my+L*c*c];
   return svgP([[30,222],[372,222],[372,222-342*Math.tan(al)]],'#e8ebed','#777',1.5)+'<path d="M 84 222 A 54 54 0 0 0 76.8 195" fill="none" stroke="#333" stroke-width="1.6"/>'+svgT(92,214,'α',{s:17,b:1})+`<g transform="rotate(-30 ${cx} ${f1(cy)})"><rect x="${cx-32}" y="${f1(cy-34)}" width="64" height="34" rx="3" fill="#c49a6c" stroke="#6e4b2a" stroke-width="1.6"/></g>`+svgL(H[0],H[1],mx,my+L,'#555',1.5,'5 4')+svgL(N[0],N[1],mx,my+L,'#555',1.5,'5 4')+phPf(mx,my,H[0],H[1],'#b03a6f',5)+phPf(mx,my,N[0],N[1],'#7d3c98',5)+phPf(mx,my,mx,my+L,'#1e8449',5)+svgT(H[0]-8,H[1]-6,'F_H',{s:18,b:1,a:'end',c:'#b03a6f'})+svgT(N[0]+10,N[1]+4,'F_N',{s:18,b:1,c:'#7d3c98'})+svgT(mx-8,my+L-2,'F_G',{s:18,b:1,a:'end',c:'#1e8449'})}},
 'ph-trampolin':{alt:'Vier Phasen beim Trampolinspringen mit den Energieformen: höchster Punkt (Lageenergie), knapp über dem Tuch (Bewegungsenergie), tiefster Punkt im gespannten Tuch (Spannenergie), wieder oben (Lageenergie).',w:560,h:250,mw:470,
  unter:'Energiekette am Trampolin: oben Lageenergie, beim Auftreffen Bewegungsenergie, im gespannten Tuch Spannenergie, dann wieder zurück.',
  svg(){let s='';const fig=(px,py,h,hoch)=>{const r=h*0.11;let g=`<circle cx="${px}" cy="${py-h+r}" r="${r}" fill="#ffe0b2" stroke="#333" stroke-width="1.2"/>`;const ay=py-h*0.72,d=hoch?-h*0.2:h*0.2;return g+svgL(px,py-h+2*r,px,py-h*0.4,'#c0392b',h*0.12)+svgL(px-h*0.1,py,px,py-h*0.4,'#333',2)+svgL(px+h*0.1,py,px,py-h*0.4,'#333',2)+svgL(px-h*0.2,ay+d,px,ay,'#333',2)+svgL(px+h*0.2,ay+d,px,ay,'#333',2)};
   s+='<rect x="0" y="215" width="560" height="35" fill="#c8e6c9"/>';
   const tr=(m,tief)=>svgL(m-52,180,m-52,216,'#546e7a',4)+svgL(m+52,180,m+52,216,'#546e7a',4)+`<path d="M ${m-52} 180 Q ${m} ${180+2*tief} ${m+52} 180" fill="none" stroke="#1f4e9e" stroke-width="3.5"/>`;
   const ph=(m,E,f,c,u)=>svgT(m,24,E,{s:14,a:'middle',b:1,c:c})+svgT(m,41,f,{s:12,a:'middle',c:c})+svgT(m,236,u,{s:12,a:'middle'});
   s+=tr(70,0)+fig(70,112,54,true)+ph(70,'E_pot','m · g · h','#c0392b','ganz oben');
   s+=tr(210,0)+fig(210,176,54,true)+svgL(250,110,250,150,'#1f4e9e',3)+svgP([[250,160],[244,147],[256,147]],'#1f4e9e')+ph(210,'E_kin','m · v²/2','#1f4e9e','Auftreffen');
   s+=tr(350,24)+fig(350,202,54,false)+ph(350,'E_el','k · x²/2','#b7791f','Tuch gespannt');
   s+=tr(490,0)+fig(490,112,54,true)+ph(490,'E_pot','m · g · h','#c0392b','wieder oben');
   return s}},
 'ph-wirkungsgrad':{alt:'Zwei Energieflussdiagramme: Glühlampe 60 W, davon 3 W Licht und 57 W Wärme; LED 8 W, davon 3 W Licht und 5 W Wärme.',w:560,h:220,mw:460,
  unter:'Energiefluss von Glühlampe und LED bei gleicher Lichtleistung (3 W). Die Breite der Pfeile zeigt die Leistung.',
  svg(){let s='';const fluss=(x0,y0,Pin,Plicht,name,col)=>{const k=1.6;const hin=Pin*k,hl=Plicht*k,hw=hin-hl;
    s+=svgT(x0,y0-14,name+': '+Pin+' W elektrisch',{s:14,b:1});
    s+=svgP([[x0,y0],[x0+140,y0],[x0+140,y0+hin],[x0,y0+hin]],col);
    s+=svgP([[x0+140,y0],[x0+230,y0],[x0+250,y0+hl/2],[x0+230,y0+hl],[x0+140,y0+hl]],'#f9a825');
    s+=svgT(x0+205,y0+hl+15,'Licht '+Plicht+' W',{s:12,b:1,c:'#b26a00'});
    s+=svgP([[x0+140,y0+hl],[x0+140,y0+hin],[x0+170,y0+hin+40],[x0+200,y0+hin+40],[x0+200,y0+hl+(hw>20?10:0)]],'#c0392b');
    s+=svgT(x0+205,y0+hin+24,'Wärme',{s:12,c:'#c0392b'})+svgT(x0+205,y0+hin+39,(Pin-Plicht)+' W',{s:12,c:'#c0392b'});
    s+=svgT(x0+150,y0+hin+62,'η = '+Plicht+' : '+Pin+' = '+Math.round(Plicht/Pin*100)+' %',{s:13,b:1})};
   fluss(20,40,60,3,'Glühlampe','#999');fluss(300,40,8,3,'LED-Lampe','#999');
   return s}},
 'ph-fadenpendel':{alt:'Fadenpendel ausgelenkt um den Winkel Alpha. Die Gewichtskraft zeigt senkrecht nach unten und ist zerlegt in eine Komponente entlang des Fadens und die rücktreibende Kraft tangential zur Bahn zur Gleichgewichtslage hin.',w:560,h:274,mw:440,
  unter:'Kräfte am Fadenpendel: Die Gewichtskraft F_G wird zerlegt. F_rück = F_G · sin α treibt die Kugel zur Gleichgewichtslage zurück, der andere Teil spannt den Faden.',
  svg(){let s='';const pf=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),k=11;return svgL(x1,y1,x2-Math.cos(a)*6,y2-Math.sin(a)*6,c,w||3)+svgP([[x2,y2],[x2-k*Math.cos(a-.45),y2-k*Math.sin(a-.45)],[x2-k*Math.cos(a+.45),y2-k*Math.sin(a+.45)]],c)};
   const ax=220,ay=30,L=170,al=35*Math.PI/180;const bx=ax+L*Math.sin(al),by=ay+L*Math.cos(al);
   s+='<rect x="160" y="22" width="120" height="8" fill="#9e9e9e"/>';
   s+=svgL(ax,ay,ax,ay+L+40,'#bbb',1,'5 4')+svgL(ax,ay,bx,by,'#555',2);
   s+='<path d="M '+ax+' '+(ay+60)+' A 60 60 0 0 0 '+(ax+60*Math.sin(al))+' '+(ay+60*Math.cos(al))+'" fill="none" stroke="#555" stroke-width="1.2"/>'+svgT(ax+14,ay+80,'α',{s:14});
   s+='<path d="M '+(ax-70)+' '+(ay+L-14)+' Q '+ax+' '+(ay+L+32)+' '+(ax+70)+' '+(ay+L-14)+'" fill="none" stroke="#bbb" stroke-width="1" stroke-dasharray="4 4"/>';
   s+='<circle cx="'+f1(bx)+'" cy="'+f1(by)+'" r="12" fill="#1f4e9e"/>';
   const G=90;s+=pf(bx,by,bx,by+G,'#c0392b',3.5)+svgT(bx+10,by+G,'F_G',{s:14,c:'#c0392b',b:1});
   const rx=bx-G*Math.sin(al)*Math.cos(al),ry=by+G*Math.sin(al)*Math.sin(al);s+=pf(bx,by,rx,ry,'#2e7d32',3)+svgT(rx-52,ry+18,'F_rück',{s:14,c:'#2e7d32',b:1});
   const fx=bx+G*Math.cos(al)*Math.sin(al),fy=by+G*Math.cos(al)*Math.cos(al);s+=pf(bx,by,fx,fy,'#999',2.5)+svgT(fx+6,fy+6,'spannt den Faden',{s:12,c:'#777'});
   s+=svgL(rx,ry,bx,by+G,'#bbb',1,'4 4')+svgL(fx,fy,bx,by+G,'#bbb',1,'4 4');
   s+=svgT(20,200,'F_rück = F_G · sin α ≈ (m·g/l) · s',{s:12.5,c:'#2e7d32'})+svgT(20,222,'kleine Winkel: sin α ≈ s/l',{s:12,c:'#555'})+svgT(20,244,'lineares Kraftgesetz mit k = m·g/l',{s:12,c:'#555'});
   return s}},
 'ph-wellenarten':{alt:'Oben eine Transversalwelle auf einem Seil: Das Seil schwingt auf und ab, die Welle läuft nach rechts. Unten eine Longitudinalwelle in einer Spiralfeder: Verdichtungen und Verdünnungen laufen nach rechts, die Windungen schwingen hin und her.',w:560,h:230,mw:440,
  unter:'Transversalwelle (oben): Schwingung quer zur Ausbreitung. Longitudinalwelle (unten): Schwingung längs der Ausbreitung, Verdichtungen und Verdünnungen.',
  svg(){let s='';const pf=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),k=9;return svgL(x1,y1,x2-Math.cos(a)*5,y2-Math.sin(a)*5,c,w||2.5)+svgP([[x2,y2],[x2-k*Math.cos(a-.45),y2-k*Math.sin(a-.45)],[x2-k*Math.cos(a+.45),y2-k*Math.sin(a+.45)]],c)};
   let p='M';for(let i=0;i<=200;i++){const x=40+i*2.2,y=60-30*Math.sin(i/200*4*Math.PI);p+=(i?' L':'')+f1(x)+' '+f1(y)}s+='<path d="'+p+'" fill="none" stroke="#8d6e63" stroke-width="3"/>';
   s+=pf(150,60,150,30,'#2e7d32',2.5)+pf(150,60,150,90,'#2e7d32',2.5)+svgT(158,48,'Schwingung',{s:11,c:'#2e7d32'})+pf(330,100,420,100,'#1f4e9e',3)+svgT(335,116,'Ausbreitung c',{s:12,c:'#1f4e9e'});
   s+=svgL(95,30,95,60,'#999',1,'3 3')+svgL(315,30,315,60,'#999',1,'3 3')+pf(95,22,315,22,'#555',1.5)+pf(315,22,95,22,'#555',1.5)+svgT(205,16,'λ',{s:13,a:'middle'});
   s+=svgT(548,40,'transversal',{s:13,b:1,a:'end'});
   for(let i=0;i<=60;i++){const u=i/60;const xx=40+(u+0.035*Math.sin(u*4*Math.PI))*440;s+=svgL(xx,150,xx,200,'#607d8b',1.8)}
   s+=svgT(548,216,'longitudinal',{s:13,b:1,a:'end'})+pf(150,175,185,175,'#2e7d32',2.5)+pf(150,175,115,175,'#2e7d32',2.5);
   s+=svgT(150,140,'Verdichtung',{s:9,c:'#555',a:'middle'})+svgT(260,140,'Verdünnung',{s:9,c:'#555',a:'middle'})+svgT(370,140,'Verdichtung',{s:9,c:'#555',a:'middle'})+pf(330,222,420,222,'#1f4e9e',3)+svgT(425,226,'c',{s:12,c:'#1f4e9e'});
   return s}},
 'ph-dopplerlicht':{alt:'Drei Farbbänder von violett bis rot mit dunklen Linien. Mitte: Lichtquelle in Ruhe. Oben: Stern kommt näher, alle Linien sind nach links zum Blauen verschoben. Unten: Stern entfernt sich, alle Linien sind nach rechts zum Roten verschoben.',w:560,h:215,mw:440,
  unter:'Ein Stern „zittert“, weil ein Planet an ihm zieht: Seine Linien rücken abwechselnd zum Blauen und zum Roten (stark übertrieben gezeichnet).',
  svg(){let s='<defs><linearGradient id="phSpek" x1="0" x2="1"><stop offset="0" stop-color="#7b1fa2"/><stop offset="0.2" stop-color="#1e88e5"/><stop offset="0.4" stop-color="#43a047"/><stop offset="0.6" stop-color="#fdd835"/><stop offset="0.8" stop-color="#fb8c00"/><stop offset="1" stop-color="#c62828"/></linearGradient></defs>';
   const lin=[0.16,0.31,0.38,0.62,0.8];const band=(y,dx,n1,n2)=>{let r='<rect x="130" y="'+y+'" width="410" height="36" fill="url(#phSpek)"/>';lin.forEach(l=>{const x=130+(l+dx)*410;r+='<rect x="'+f1(x-1.5)+'" y="'+y+'" width="3" height="36" fill="#111"/>'});return r+svgT(4,y+16,n1,{s:13,b:1})+svgT(4,y+32,n2,{s:12,c:'#555'})};
   lin.forEach(l=>{const m=130+l*410;s+=svgL(m-0.05*410,56,m,85,'#777',1,'3 3')+svgL(m,121,m+0.05*410,150,'#777',1,'3 3')});
   s+=band(20,-0.05,'kommt näher','zum Blauen')+band(85,0,'in Ruhe','im Labor')+band(150,0.05,'entfernt sich','zum Roten');
   s+=svgT(130,204,'violett',{s:11,c:'#555'})+svgT(540,204,'rot',{s:11,c:'#555',a:'end'});
   return s}},
 'ph-wassermodell':{alt:'Links ein Stromkreis: Batterie, Leitungen, Lampe und Widerstand. Rechts der Wasserkreislauf dazu: Pumpe, Rohre, Wasserrad und eine Engstelle im Rohr. Pfeile zeigen die Flussrichtung.',w:560,h:220,mw:440,
  unter:'Stromkreis und Wasserkreislauf: Pumpe = Batterie, Wasserrad = Lampe, Engstelle = Widerstand. Das Wasser (die Ladung) läuft im Kreis und geht nicht verloren.',
  svg(){let s='';const pf=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),k=9;return svgL(x1,y1,x2-Math.cos(a)*5,y2-Math.sin(a)*5,c,w||2)+svgP([[x2,y2],[x2-k*Math.cos(a-.45),y2-k*Math.sin(a-.45)],[x2-k*Math.cos(a+.45),y2-k*Math.sin(a+.45)]],c)};
   /* Stromkreis */
   s+='<rect x="40" y="40" width="200" height="140" fill="none" stroke="#555" stroke-width="2"/>';
   s+='<rect x="30" y="95" width="20" height="30" fill="#fff" stroke="#fff"/>'+svgL(30,102,50,102,'#333',2)+svgL(34,118,46,118,'#333',4)+svgT(14,100,'+',{s:13,b:1})+svgT(14,124,'−',{s:13,b:1})+svgT(58,114,'Batterie',{s:11,c:'#555'});
   s+='<circle cx="140" cy="40" r="13" fill="#fff8c0" stroke="#555"/>'+svgL(131,31,149,49,'#555',1.5)+svgL(149,31,131,49,'#555',1.5)+svgT(140,20,'Lampe',{s:11,a:'middle',c:'#555'});
   s+='<rect x="225" y="85" width="30" height="50" fill="#fff" stroke="#555" stroke-width="2"/>'+svgT(262,114,'R',{s:13,b:1});
   s+=pf(120,180,80,180,'#1f4e9e',2)+pf(165,40,205,40,'#1f4e9e',2)+svgT(140,200,'Strom I',{s:11,a:'middle',c:'#1f4e9e'})+svgT(140,215,'Stromkreis',{s:13,a:'middle',b:1});
   /* Wasserkreislauf */
   s+='<rect x="320" y="40" width="200" height="140" rx="6" fill="none" stroke="#1e88e5" stroke-width="10" opacity="0.35"/>';
   s+='<circle cx="320" cy="110" r="18" fill="#fff" stroke="#555" stroke-width="2"/>'+svgT(320,114,'P',{s:13,a:'middle',b:1})+svgT(345,114,'Pumpe',{s:11,c:'#555'});
   s+='<circle cx="420" cy="40" r="16" fill="#fff" stroke="#555" stroke-width="2"/>';for(let i=0;i<6;i++){const a=i*Math.PI/3;s+=svgL(420,40,420+14*Math.cos(a),40+14*Math.sin(a),'#555',2)}s+=svgT(420,16,'Wasserrad',{s:11,a:'middle',c:'#555'});
   s+='<path d="M 512 85 L 528 85 L 523 95 L 523 125 L 528 135 L 512 135 L 517 125 L 517 95 Z" fill="#fff" stroke="#555" stroke-width="2"/>'+svgT(504,114,'Engstelle',{s:11,c:'#555',a:'end'});
   s+=pf(400,180,360,180,'#1e88e5',2.5)+pf(445,40,485,40,'#1e88e5',2.5)+svgT(420,200,'Wasser',{s:11,a:'middle',c:'#1e88e5'})+svgT(420,215,'Wasserkreislauf',{s:13,a:'middle',b:1});
   return s}},
 'ph-messen':{alt:'Schaltbild: Batterie, Lampe und ein Amperemeter in Reihe im Stromkreis; ein Voltmeter ist parallel zur Lampe angeschlossen.',w:420,h:170,mw:360,
  unter:'Amperemeter (A) in Reihe: Der ganze Strom fließt hindurch. Voltmeter (V) parallel zur Lampe: Es misst die Spannung zwischen ihren Anschlüssen.',
  svg(){let s='<rect x="40" y="30" width="300" height="110" fill="none" stroke="#555" stroke-width="2"/>';
   s+='<rect x="30" y="70" width="20" height="30" fill="#fff" stroke="#fff"/>'+svgL(34,77,46,77,'#333',4)+svgL(31,93,49,93,'#333',2);
   s+='<circle cx="190" cy="30" r="13" fill="#fff8c0" stroke="#555"/>'+svgL(181,21,199,39,'#555',1.5)+svgL(199,21,181,39,'#555',1.5);
   s+='<circle cx="340" cy="85" r="15" fill="#fff" stroke="#1f4e9e" stroke-width="2"/>'+svgT(340,90,'A',{s:14,a:'middle',b:1,c:'#1f4e9e'})+svgT(362,90,'in Reihe',{s:12,c:'#1f4e9e'});
   s+=svgL(150,30,150,75,'#c0392b',1.5)+svgL(230,30,230,75,'#c0392b',1.5)+svgL(150,75,175,75,'#c0392b',1.5)+svgL(230,75,205,75,'#c0392b',1.5)+'<circle cx="190" cy="75" r="15" fill="#fff" stroke="#c0392b" stroke-width="2"/>'+svgT(190,80,'V',{s:14,a:'middle',b:1,c:'#c0392b'})+svgT(190,110,'parallel',{s:12,a:'middle',c:'#c0392b'});
   return s}},
 'ph-bahnkraft':{alt:'Stark gestreckte Kometenbahn mit der Sonne nahe am linken Ende. Oben nähert sich ein Komet der Sonne: Die Anziehung zeigt schräg nach vorne. Unten entfernt er sich: Die Anziehung zeigt schräg nach hinten. Der Schweif zeigt immer von der Sonne weg.',w:560,h:230,mw:440,
  unter:'Komet auf dem Hinweg (oben): Die Anziehung zeigt schräg nach vorne, er wird schneller. Auf dem Rückweg (unten) zeigt sie schräg nach hinten, er wird langsamer. Der Schweif zeigt immer von der Sonne weg.',
  svg(){let s='';const pf=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),k=10;return svgL(x1,y1,x2-Math.cos(a)*5,y2-Math.sin(a)*5,c,w||2.5)+svgP([[x2,y2],[x2-k*Math.cos(a-.45),y2-k*Math.sin(a-.45)],[x2-k*Math.cos(a+.45),y2-k*Math.sin(a+.45)]],c)};
   const cx=285,cy=112,a=255,b=78,fx=cx-Math.sqrt(a*a-b*b);s+='<rect width="560" height="230" rx="8" fill="#101a33"/><ellipse cx="'+cx+'" cy="'+cy+'" rx="'+a+'" ry="'+b+'" fill="none" stroke="#5c6bc0" stroke-width="1.5" stroke-dasharray="5 4"/>';
   s+='<circle cx="'+f1(fx)+'" cy="'+cy+'" r="11" fill="#fdd835"/>'+svgT(fx+16,cy+5,'Sonne',{s:12,c:'#fff59d'});
   [[1.75,'Hinweg: wird schneller',-1],[-1.3,'Rückweg: wird langsamer',1]].forEach(([th,lab,u])=>{const px=cx+a*Math.cos(th),py=cy-b*Math.sin(th);let vx=-a*Math.sin(th),vy=-b*Math.cos(th);const vn=Math.hypot(vx,vy);vx/=vn;vy/=vn;const gx=fx-px,gy=cy-py,gn=Math.hypot(gx,gy),ux=gx/gn,uy=gy/gn;
     s+='<path d="M '+f1(px+uy*6)+' '+f1(py-ux*6)+' L '+f1(px-ux*70)+' '+f1(py-uy*70)+' L '+f1(px-uy*6)+' '+f1(py+ux*6)+' Z" fill="#90caf9" opacity="0.45"/>';
     s+=pf(px,py,px+vx*78,py+vy*78,'#4fc3f7',2.5)+pf(px,py,px+ux*62,py+uy*62,'#ff8a80',3)+'<circle cx="'+f1(px)+'" cy="'+f1(py)+'" r="7" fill="#fff"/>'+svgT(u<0?px+76:px+20,py+(u<0?-8:34),lab,{s:12,c:'#fff'})});
   s+=svgT(20,222,'blau: Bewegungsrichtung',{s:12,c:'#4fc3f7'})+svgT(190,222,'rot: Anziehung der Sonne',{s:12,c:'#ff8a80'});
   return s}},
 'ph-cavendish':{alt:'Drehwaage von Cavendish von oben: Zwei kleine Kugeln an den Enden eines Stabs, der an einem dünnen Draht hängt. Zwei große Kugeln stehen daneben und ziehen die kleinen an, der Stab dreht sich ein wenig. Ein Lichtstrahl wird an einem Spiegel am Draht reflektiert und wandert auf einer Skala.',w:560,h:230,mw:440,
  unter:'Drehwaage (von oben): Die großen Kugeln M ziehen die kleinen Kugeln m an, der Stab dreht sich um einen winzigen Winkel. Der Lichtzeiger macht die Drehung auf der Skala sichtbar. Daraus folgt G.',
  svg(){let s='';const pf=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),k=9;return svgL(x1,y1,x2-Math.cos(a)*5,y2-Math.sin(a)*5,c,w||2.5)+svgP([[x2,y2],[x2-k*Math.cos(a-.45),y2-k*Math.sin(a-.45)],[x2-k*Math.cos(a+.45),y2-k*Math.sin(a+.45)]],c)};
   const cx=230,cy=120;const ang=-0.18;const L=120;const ax=cx+L*Math.cos(ang),ay=cy+L*Math.sin(ang),bx=cx-L*Math.cos(ang),by=cy-L*Math.sin(ang);
   s+=svgL(cx+L,cy,cx-L,cy,'#ddd',1,'4 4')+svgL(ax,ay,bx,by,'#555',3)+'<circle cx="'+cx+'" cy="'+cy+'" r="5" fill="#333"/>'+svgT(cx+8,cy-8,'Draht',{s:11,c:'#555'});
   s+='<circle cx="'+f1(ax)+'" cy="'+f1(ay)+'" r="10" fill="#1f4e9e"/>'+'<circle cx="'+f1(bx)+'" cy="'+f1(by)+'" r="10" fill="#1f4e9e"/>'+svgT(ax+14,ay+4,'m',{s:13,b:1,c:'#1f4e9e'})+svgT(bx-14,by+4,'m',{s:13,b:1,a:'end',c:'#1f4e9e'});
   const Mx1=ax+8,My1=ay-44,Mx2=bx-8,My2=by+44;s+='<circle cx="'+f1(Mx1)+'" cy="'+f1(My1)+'" r="24" fill="#8d6e63"/>'+'<circle cx="'+f1(Mx2)+'" cy="'+f1(My2)+'" r="24" fill="#8d6e63"/>'+svgT(Mx1+28,My1+4,'M',{s:14,b:1,c:'#5d4037'})+svgT(Mx2-28,My2+4,'M',{s:14,b:1,a:'end',c:'#5d4037'});
   s+=pf(ax,ay,ax+4,ay-26,'#c0392b',2.5)+pf(bx,by,bx-4,by+26,'#c0392b',2.5);
   s+='<path d="M '+(cx+40)+' '+cy+' A 40 40 0 0 0 '+f1(cx+40*Math.cos(ang))+' '+f1(cy+40*Math.sin(ang))+'" fill="none" stroke="#2e7d32" stroke-width="2"/>'+svgT(cx+46,cy-4,'Drehung',{s:11,c:'#2e7d32'});
   s+=svgL(cx,cy,cx-200,cy-70,'#fbc02d',2)+svgL(cx,cy,cx-200,cy-60,'#fbc02d',1,'3 3')+'<rect x="20" y="30" width="6" height="80" fill="#fff" stroke="#555"/>'+svgT(32,44,'Skala',{s:11,c:'#555'})+svgT(90,40,'Lichtzeiger',{s:11,c:'#b58900'});
   s+=svgT(300,215,'Kräfte zwischen den Kugeln: etwa 10⁻⁷ N',{s:12,c:'#555'});
   return s}},
 'ph-geostationaer':{alt:'Die Erde von der Seite mit Äquator und Erdachse. Weit rechts steht ein geostationärer Satellit über dem Äquator. Eine Schüssel in Kenia am Äquator zeigt senkrecht nach oben direkt zum Satelliten. Am Nordpol liegt der Satellit unter dem Horizont: Die Horizontlinie verläuft oberhalb des Satelliten.',w:560,h:230,mw:440,
  unter:'Von der Seite gesehen (Abstand verkürzt gezeichnet): In Kenia steht der Satellit genau über der Schüssel. Am Nordpol liegt er unter dem Horizont, dort gibt es keinen Empfang.',
  svg(){let s='';const cx=140,cy=125,R=78;s+='<circle cx="'+cx+'" cy="'+cy+'" r="'+R+'" fill="#bbdefb" stroke="#555"/>'+svgL(cx,cy-R-22,cx,cy+R+16,'#999',1,'4 4')+svgL(cx-R,cy,cx+R,cy,'#555',1.5)+svgT(cx-R+6,cy-6,'Äquator',{s:11,c:'#555'})+svgT(cx-6,cy-R-14,'Erdachse',{s:11,c:'#777',a:'end'});
   const sx=500,sy=cy;s+=svgL(cx+R+14,sy,sx-26,sy,'#2e7d32',1.5,'5 3')+'<rect x="'+(sx-8)+'" y="'+(sy-6)+'" width="16" height="12" fill="#555"/>'+svgL(sx-24,sy,sx-8,sy,'#1f4e9e',3)+svgL(sx+8,sy,sx+24,sy,'#1f4e9e',3)+svgT(sx,sy+26,'geostationär',{s:12,a:'middle',c:'#555'})+svgT(sx,sy+41,'35 800 km hoch',{s:11,a:'middle',c:'#555'});
   s+='<path d="M '+(cx+R+10)+' '+(cy-11)+' Q '+(cx+R-3)+' '+cy+' '+(cx+R+10)+' '+(cy+11)+'" fill="none" stroke="#2e7d32" stroke-width="3"/>'+svgT(cx+R+18,cy+20,'Kenia: genau oben',{s:12,b:1,c:'#2e7d32'});
   s+='<circle cx="'+cx+'" cy="'+(cy-R)+'" r="4" fill="#c0392b"/>'+svgL(cx,cy-R,sx+30,cy-R,'#c0392b',1.5)+svgT(cx+10,cy-R-9,'Nordpol: Horizont',{s:12,b:1,c:'#c0392b'})+svgT(sx+30,cy-R+16,'Satellit darunter',{s:12,a:'end',c:'#c0392b'});
   return s}},
 'ph-feldbilder':{alt:'Drei Feldlinienbilder: links eine positive Punktladung mit strahlenförmig nach außen laufenden Feldlinien, in der Mitte zwei ungleich große Ladungen, von der positiven gehen acht Linien aus, bei der negativen enden vier, rechts ein Plattenkondensator mit parallelen gleich dichten Feldlinien von der positiven zur negativen Platte.',w:560,h:200,mw:440,
  unter:'Feldlinienbilder: Punktladung (strahlenförmig, nach außen dünner), zwei ungleiche Ladungen (links doppelt so viele Linien: doppelt so große Ladung), Plattenkondensator (homogen: parallel und gleich dicht).',
  svg(){let s='';const pf=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),k=7;return svgL(x1,y1,x2,y2,c,w||1.5)+svgP([[x2,y2],[x2-k*Math.cos(a-.5),y2-k*Math.sin(a-.5)],[x2-k*Math.cos(a+.5),y2-k*Math.sin(a+.5)]],c)};
   const cx=90,cy=95;for(let i=0;i<12;i++){const a=i*Math.PI/6;s+=pf(cx+12*Math.cos(a),cy+12*Math.sin(a),cx+70*Math.cos(a),cy+70*Math.sin(a),'#555',1.3)}s+='<circle cx="'+cx+'" cy="'+cy+'" r="11" fill="#c0392b"/>'+svgT(cx,cy+5,'+',{s:14,b:1,a:'middle',c:'#fff'})+svgT(cx,185,'Punktladung',{s:12,a:'middle',b:1});
   const ax=240,bx=340,yy=95;for(let i=0;i<8;i++){const a=i*Math.PI/4;const ex=ax+12*Math.cos(a),ey=yy+12*Math.sin(a);if(i===0||i===1||i===7){const t=i===0?0:(i===1?1:-1);const mx=(ax+bx)/2,my=yy+t*35;s+='<path d="M '+f1(ex)+' '+f1(ey)+' Q '+mx+' '+my+' '+(bx-10)+' '+f1(yy+t*6)+'" fill="none" stroke="#555" stroke-width="1.3"/>';s+=svgP([[bx-10,yy+t*6],[bx-17,yy+t*6-5],[bx-17,yy+t*6+5]],'#555')}else{s+=pf(ex,ey,ax+60*Math.cos(a),yy+60*Math.sin(a),'#555',1.3)}}
   s+=pf(bx+60,yy,bx+12,yy,'#555',1.3);s+='<circle cx="'+ax+'" cy="'+yy+'" r="13" fill="#c0392b"/>'+svgT(ax,yy+5,'+2',{s:12,b:1,a:'middle',c:'#fff'})+'<circle cx="'+bx+'" cy="'+yy+'" r="9" fill="#1f4e9e"/>'+svgT(bx,yy+4,'−1',{s:10,b:1,a:'middle',c:'#fff'})+svgT(290,185,'ungleiche Ladungen',{s:12,a:'middle',b:1});
   s+='<rect x="440" y="40" width="8" height="110" fill="#c0392b"/><rect x="530" y="40" width="8" height="110" fill="#1f4e9e"/>';for(let i=0;i<6;i++){const y=50+i*18;s+=pf(448,y,530,y,'#555',1.3)}s+=svgT(444,30,'+',{s:14,b:1,a:'middle'})+svgT(534,30,'−',{s:14,b:1,a:'middle'})+svgT(489,185,'homogen',{s:12,a:'middle',b:1});
   return s}},
 'ph-spitze':{alt:'Links ein geladener Metallkörper mit einer Spitze: Die Feldlinien stehen senkrecht auf der Oberfläche und drängen sich an der Spitze eng zusammen. Rechts ein Segelschiff unter einer Gewitterwolke; die Wolkenunterseite ist negativ geladen, die Feldlinien verdichten sich an der Mastspitze, dort leuchtet das Elmsfeuer bläulich.',w:560,h:220,mw:440,
  unter:'Spitzenwirkung: An der Spitze sitzen die Ladungen am dichtesten und die Feldlinien liegen eng beisammen, dort ist das Feld am stärksten. Vor einem Gewitter leuchtet die Luft an Mastspitzen manchmal bläulich: Elmsfeuer.',
  svg(){let s='';const pf=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),k=7;return svgL(x1,y1,x2,y2,c,w||1.3)+svgP([[x2,y2],[x2-k*Math.cos(a-.5),y2-k*Math.sin(a-.5)],[x2-k*Math.cos(a+.5),y2-k*Math.sin(a+.5)]],c)};
   s+='<path d="M 40 150 Q 40 60 110 60 Q 150 60 200 95 L 150 110 Q 140 150 110 150 Z" fill="#e0e0e0" stroke="#555" stroke-width="2"/>';
   for(let i=0;i<5;i++){const a=Math.PI*1.1+i*0.22;s+=pf(75+45*Math.cos(a),105+45*Math.sin(a),75+95*Math.cos(a),105+95*Math.sin(a),'#555',1.2)}
   for(let i=-3;i<=3;i++){const a=i*0.14;s+=pf(200,95,200+60*Math.cos(a),95+60*Math.sin(a),'#c0392b',1.5)}
   for(let i=0;i<9;i++){const t=i/8;const px=48+t*150,py=62+Math.sin(t*3.14)*(-6)+(t>0.6?(t-0.6)*60:0);s+=svgT(px,py+8,'+',{s:10,c:'#c0392b'})}
   s+=svgT(215,56,'Feld am stärksten',{s:11,c:'#c0392b'})+svgT(110,195,'Spitzenwirkung',{s:12,a:'middle',b:1});
   s+='<path d="M 330 50 Q 340 20 380 30 Q 400 5 440 25 Q 480 15 500 45 Q 540 45 530 70 L 340 70 Q 320 70 330 50 Z" fill="#90a4ae"/>';for(let i=0;i<7;i++)s+=svgT(350+i*28,66,'−',{s:12,b:1,c:'#1f4e9e'});
   s+='<rect x="330" y="188" width="230" height="32" fill="#bbdefb"/><path d="M 385 172 L 490 172 L 470 194 L 402 194 Z" fill="#8d6e63" stroke="#555"/><path d="M 440 108 L 440 166 L 480 166 Z" fill="#fff8e1" stroke="#999"/>'+svgL(435,172,435,92,'#5d4037',3)+'<circle cx="435" cy="89" r="9" fill="#7e57c2" opacity="0.35"/><circle cx="435" cy="89" r="4.5" fill="#b388ff"/>';
   for(let i=-2;i<=2;i++){const dx=i*18;s+=svgL(435+dx*1.6,78,435+dx*0.3,86,'#555',1.2)}for(let i=0;i<4;i++){const px=350+i*22;s+=svgL(px,78,px,188,'#bbb',1)}for(let i=0;i<3;i++){const px=505+i*20;s+=svgL(px,78,px,188,'#bbb',1)}
   s+=svgT(449,96,'Elmsfeuer',{s:12,b:1,c:'#7e57c2'})+svgT(445,212,'Meer',{s:12,a:'middle',c:'#1565c0'});
   return s}},
 'ph-stabmagnet':{alt:'Stabmagnet mit rotem Nordpol links und blauem Südpol rechts; geschlossene Feldlinien laufen außen vom Nord- zum Südpol und im Inneren zurück; kleine Kompassnadeln auf den Linien zeigen mit dem roten Ende in Feldrichtung; nahe den Polen liegen die Linien dicht.',w:560,h:272,mw:440,
  unter:'Feldlinien eines Stabmagneten: außen von N nach S, innen zurück, geschlossen; Kompassnadeln zeigen die Richtung, Dichte zeigt die Stärke.',
  svg(){let s='';const cx=280,cy=120;
   const kopf=(px,py,ang,c)=>svgP([[px+7*Math.cos(ang),py+7*Math.sin(ang)],[px+7*Math.cos(ang+2.6),py+7*Math.sin(ang+2.6)],[px+7*Math.cos(ang-2.6),py+7*Math.sin(ang-2.6)]],c);
   for(let k=1;k<=4;k++){const dx=20+k*32,h=k*36+18,dy=12-k*3;
    s+='<path d="M 200 '+(cy-dy)+' C '+(200-dx)+' '+(cy-h)+', '+(360+dx)+' '+(cy-h)+', 360 '+(cy-dy)+'" fill="none" stroke="#555" stroke-width="1.3"/>';
    s+='<path d="M 200 '+(cy+dy)+' C '+(200-dx)+' '+(cy+h)+', '+(360+dx)+' '+(cy+h)+', 360 '+(cy+dy)+'" fill="none" stroke="#555" stroke-width="1.3"/>';
    const ty=cy-h*0.75,by=cy+h*0.75;s+=kopf(cx,ty,0,'#555')+kopf(cx,by,0,'#555')}
   for(let k=1;k<=3;k++){const dy=k*7-2;s+=svgL(206,cy-dy,354,cy-dy,'#fff',1,'4 3')+svgL(206,cy+dy,354,cy+dy,'#fff',1,'4 3')}
   s+='<rect x="200" y="100" width="80" height="40" fill="#c0392b"/><rect x="280" y="100" width="80" height="40" fill="#1f4e9e"/>'+svgT(240,127,'N',{s:20,b:1,a:'middle',c:'#fff'})+svgT(320,127,'S',{s:20,b:1,a:'middle',c:'#fff'});
   s+=svgL(216,120,344,120,'#fff',1.2,'5 4')+kopf(250,120,Math.PI,'#fff');
   const nadel=(px,py,ang)=>{const dx=11*Math.cos(ang),dy=11*Math.sin(ang);return '<circle cx="'+px+'" cy="'+py+'" r="14" fill="#fff" stroke="#bbb"/>'+svgL(px,py,px+dx,py+dy,'#c0392b',3)+svgL(px,py,px-dx,py-dy,'#1f4e9e',3)};
   const feld=(px,py)=>{const q=(qx,v)=>{const dx=px-qx,dy=py-cy,r=Math.hypot(dx,dy)**3;return[v*dx/r,v*dy/r]},a=q(215,1),b=q(345,-1);return Math.atan2(a[1]+b[1],a[0]+b[0])};
   [[130,cy-60],[430,cy-60],[130,cy+60],[430,cy+60],[cx,cy-104],[100,cy],[460,cy]].forEach(q=>s+=nadel(q[0],q[1],feld(q[0],q[1])));
   s+=svgT(280,262,'außen: N → S, innen: S → N; geschlossen, nie schneidend; dicht = stark',{s:12,a:'middle',c:'#555'});
   return s}},
 'ph-erdfeld':{alt:'Die Erde als Kugel mit einem geneigten Stabmagneten im Inneren: Der magnetische Südpol liegt nahe dem geografischen Nordpol oben, der magnetische Nordpol unten. Geschlossene Feldlinien umgeben die Erde. An der Position von Linz zeigt eine Kompassnadel nach Norden und taucht mit 64 Grad in den Boden; rechts die Begriffe Deklination und Inklination.',w:560,h:300,mw:440,
  unter:'Erdmagnetfeld: im Norden liegt ein magnetischer Südpol. Deklination: Abweichung der Kompassrichtung von geografisch Nord. Inklination: Neigung der Feldlinien gegen den Boden (Linz etwa 64°).',
  svg(){let s='';const cx=170,cy=150,R=105,ti=-11;
   for(let k=1;k<=3;k++){const rx=R*0.35+k*22,ry=R+k*28;s+='<ellipse cx="'+(cx-rx)+'" cy="'+cy+'" rx="'+rx+'" ry="'+ry+'" fill="none" stroke="#9e9e9e" stroke-width="1.2" transform="rotate('+ti+' '+cx+' '+cy+')"/>';
    s+='<ellipse cx="'+(cx+rx)+'" cy="'+cy+'" rx="'+rx+'" ry="'+ry+'" fill="none" stroke="#9e9e9e" stroke-width="1.2" transform="rotate('+ti+' '+cx+' '+cy+')"/>'}
   s+='<circle cx="'+cx+'" cy="'+cy+'" r="'+R+'" fill="#e3f2fd" stroke="#1f4e9e" stroke-width="2"/>';
   s+='<g transform="rotate('+ti+' '+cx+' '+cy+')"><rect x="'+(cx-14)+'" y="'+(cy-70)+'" width="28" height="70" fill="#1f4e9e"/><rect x="'+(cx-14)+'" y="'+cy+'" width="28" height="70" fill="#c0392b"/>'+svgT(cx,cy-38,'S',{s:16,b:1,a:'middle',c:'#fff'})+svgT(cx,cy+46,'N',{s:16,b:1,a:'middle',c:'#fff'})+'</g>';
   s+='<rect x="312" y="0" width="248" height="400" fill="#fff"/>';
   s+=svgL(cx,cy-R-28,cx,cy+R+28,'#555',1,'5 4')+svgT(cx,cy-R-34,'geografischer Nordpol',{s:11,a:'middle',c:'#555',bg:'#fff'})+svgT(cx,cy+R+44,'geografischer Südpol',{s:11,a:'middle',c:'#555',bg:'#fff'});
   s+=svgT(cx-34,cy-66,'magn.',{s:10,a:'end',c:'#1f4e9e'})+svgT(cx-34,cy-54,'Südpol',{s:10,a:'end',c:'#1f4e9e'})+svgT(cx+22,cy+84,'magn. Nordpol',{s:10,c:'#c0392b'});
   const la=-48*Math.PI/180;const lx=cx+R*Math.cos(la),ly=cy+R*Math.sin(la);
   const a=la+Math.PI/2-64*Math.PI/180;s+='<circle cx="'+lx+'" cy="'+ly+'" r="4" fill="#2e7d32"/>'+svgL(lx,ly,lx-22*Math.cos(a),ly-22*Math.sin(a),'#c0392b',3)+svgL(lx,ly,lx+14*Math.cos(a),ly+14*Math.sin(a),'#1f4e9e',3)+svgT(lx+9,ly-7,'Linz',{s:12,b:1,c:'#2e7d32',bg:'#fff'});
   s+=svgT(320,52,'Deklination',{s:13,b:1})+svgT(320,70,'Winkel zwischen Kompass-Nord',{s:11,c:'#555'})+svgT(320,86,'und geografisch Nord',{s:11,c:'#555'})+svgT(320,102,'(Österreich: wenige Grad Ost)',{s:11,c:'#555'});
   s+=svgT(320,140,'Inklination',{s:13,b:1})+svgT(320,158,'Neigung der Feldlinien gegen',{s:11,c:'#555'})+svgT(320,174,'den Boden: Äquator 0°,',{s:11,c:'#555'})+svgT(320,190,'magnetische Pole 90°, Linz 64°',{s:11,c:'#555'});
   s+=svgT(320,228,'Stärke in Österreich: etwa 50 µT',{s:12,b:1})+svgT(320,246,'Kompass für Zugvögel,',{s:11,c:'#555'})+svgT(320,262,'Schutz vor dem Sonnenwind',{s:11,c:'#555'});
   return s}},
 'ph-uvw':{alt:'UVW-Regel mit der rechten Hand als Schema: Daumen zeigt nach rechts für die Ursache, den Strom; Zeigefinger zeigt nach oben für die Vermittlung, das Magnetfeld; Mittelfinger zeigt aus dem Bild heraus für die Wirkung, die Kraft. Daneben die drei Zuordnungen als Liste.',w:560,h:210,mw:440,
  unter:'UVW-Regel (rechte Hand): Daumen = Ursache (Strom bzw. Bewegung der positiven Ladung), Zeigefinger = Vermittlung (Feld), Mittelfinger = Wirkung (Kraft). Alle drei stehen senkrecht aufeinander.',
  svg(){let s='';const ox=150,oy=130;
   const pf=(x1,y1,x2,y2,c)=>{const a=Math.atan2(y2-y1,x2-x1),k=12;return svgL(x1,y1,x2-Math.cos(a)*6,y2-Math.sin(a)*6,c,4)+svgP([[x2,y2],[x2-k*Math.cos(a-.45),y2-k*Math.sin(a-.45)],[x2-k*Math.cos(a+.45),y2-k*Math.sin(a+.45)]],c)};
   s+='<ellipse cx="'+ox+'" cy="'+(oy+8)+'" rx="34" ry="40" fill="#fde7d6" stroke="#c89b7b"/>';
   s+=pf(ox,oy,ox+120,oy,'#c0392b')+svgT(ox+60,oy-10,'Daumen: I',{s:12,b:1,a:'middle',c:'#c0392b'});
   s+=pf(ox,oy,ox,oy-100,'#1f4e9e')+svgT(ox+8,oy-92,'Zeigefinger: B',{s:12,b:1,c:'#1f4e9e'});
   s+='<circle cx="'+ox+'" cy="'+oy+'" r="13" fill="#fff" stroke="#2e7d32" stroke-width="3"/><circle cx="'+ox+'" cy="'+oy+'" r="4" fill="#2e7d32"/>'+svgT(ox-20,oy+34,'Mittelfinger: F (⊙ zu dir)',{s:12,b:1,c:'#2e7d32'});
   s+=svgT(330,50,'U',{s:16,b:1,c:'#c0392b'})+svgT(352,50,'rsache: Strom (+ nach −) bzw. Bewegung',{s:10.5})+svgT(352,68,'einer positiven Ladung',{s:12});
   s+=svgT(330,104,'V',{s:16,b:1,c:'#1f4e9e'})+svgT(352,104,'ermittlung: Magnetfeld B (N nach S)',{s:12});
   s+=svgT(330,158,'W',{s:16,b:1,c:'#2e7d32'})+svgT(356,158,'irkung: Kraft F, senkrecht auf beide',{s:12})+svgT(356,176,'(Elektronen: Kraft umgekehrt)',{s:11,c:'#555'});
   return s}},
 'ph-stromnetz':{alt:'Blockschema vom Kraftwerk zur Steckdose in zwei Reihen: Kraftwerksgenerator mit etwa 10 Kilovolt, Umspannwerk herauf auf 380 Kilovolt, Fernleitung; darunter Umspannwerk herab auf 20 Kilovolt, Ortsnetz-Transformator herab auf 230 und 400 Volt, Haushalt.',w:560,h:230,mw:440,
  unter:'Vom Kraftwerk zur Steckdose: hinauf auf 380 kV für den Transport (kleine Stromstärke, kleine Verluste), stufenweise wieder hinunter auf 230 V / 400 V.',
  svg(){let s='';const k=[['Kraftwerk','Generator ≈ 10 kV','#ffe0b2',20,20],['Umspannwerk','Trafo ↑ 380 kV','#fff',200,20],['Fernleitung','380 kV (110 kV)','#e3f2fd',380,20],['Umspannwerk','Trafo ↓ 20 kV','#fff',380,120],['Ortsnetz-Trafo','↓ 230 V / 400 V','#fff',200,120],['Haushalt','Steckdose 230 V','#dcedc8',20,120]];
   k.forEach(b=>{const px=b[3],py=b[4];s+='<rect x="'+px+'" y="'+py+'" width="160" height="64" rx="8" fill="'+b[2]+'" stroke="#555"/>'+svgT(px+80,py+28,b[0],{s:14,b:1,a:'middle'})+svgT(px+80,py+50,b[1],{s:12,a:'middle',c:'#555'})});
   const pf=(x1,y1,x2,y2)=>svgL(x1,y1,x2,y2,'#555',2)+svgP([[x2,y2],[x2-9*Math.cos(Math.atan2(y2-y1,x2-x1)-.4),y2-9*Math.sin(Math.atan2(y2-y1,x2-x1)-.4)],[x2-9*Math.cos(Math.atan2(y2-y1,x2-x1)+.4),y2-9*Math.sin(Math.atan2(y2-y1,x2-x1)+.4)]],'#555');
   s+=pf(180,52,200,52)+pf(360,52,380,52)+pf(460,84,460,120)+pf(380,152,360,152)+pf(200,152,180,152);
   s+=svgT(280,215,'Verlust P_V = I² · R: hohe Spannung → kleiner Strom → kleine Verluste',{s:12,a:'middle',c:'#c0392b',b:1});
   return s}},
 'ph-emwelle':{alt:'Elektromagnetische Welle: Entlang der Ausbreitungsrichtung nach rechts schwingt das elektrische Feld E senkrecht (rote Pfeile, Sinusform) und das magnetische Feld B waagrecht dazu (blaue Pfeile, perspektivisch), beide senkrecht zur Ausbreitung und zueinander, mit gleicher Wellenlänge.',w:560,h:230,mw:440,
  unter:'Elektromagnetische Welle: E-Feld (rot) und B-Feld (blau) schwingen quer zur Ausbreitungsrichtung und senkrecht zueinander; sie erzeugen einander und brauchen kein Medium.',
  svg(){let s='';const y0=120,x0=40,x1=500,lam=150;
   s+=svgL(x0,y0,x1+30,y0,'#555',1.5)+svgP([[x1+40,y0],[x1+28,y0-6],[x1+28,y0+6]],'#555')+svgT(548,y0-12,'c',{s:15,b:1,c:'#555',a:'end'});
   let pB='M';for(let px=x0;px<=x1;px+=4){const ph=(px-x0)/lam*2*Math.PI;const v=Math.sin(ph);pB+=' '+f1(px-v*34)+' '+f1(y0+v*24)+' ';}
   let pE='M';for(let px=x0;px<=x1;px+=4){const ph=(px-x0)/lam*2*Math.PI;pE+=' '+px+' '+f1(y0-Math.sin(ph)*70)+' ';}
   for(let px=x0+10;px<=x1;px+=15){const ph=(px-x0)/lam*2*Math.PI;const v=Math.sin(ph);s+=svgL(px,y0,px-v*34,y0+v*24,'#1f4e9e',1.6)}
   s+='<path d="'+pB.replace(/ {2,}/g,' ')+'" fill="none" stroke="#1f4e9e" stroke-width="1.2" opacity="0.7"/>';
   for(let px=x0+10;px<=x1;px+=15){const ph=(px-x0)/lam*2*Math.PI;s+=svgL(px,y0,px,y0-Math.sin(ph)*70,'#c0392b',1.8)}
   s+='<path d="'+pE.replace(/ {2,}/g,' ')+'" fill="none" stroke="#c0392b" stroke-width="1.5"/>';
   s+=svgT(x0+lam*0.25-10,y0-78,'E',{s:15,b:1,c:'#c0392b'})+svgT(x0+lam*0.25-46,y0+44,'B',{s:15,b:1,c:'#1f4e9e'});
   s+=svgL(x0+lam*0.25,y0-100,x0+lam*1.25,y0-100,'#555',1)+svgL(x0+lam*0.25,y0-106,x0+lam*0.25,y0-94,'#555',1)+svgL(x0+lam*1.25,y0-106,x0+lam*1.25,y0-94,'#555',1)+svgT(x0+lam*0.75,y0-108,'λ',{s:13,b:1,a:'middle'});
   s+=svgT(20,222,'E ⊥ B ⊥ Ausbreitung: Transversalwelle. E und B erzeugen einander, darum braucht es kein Medium.',{s:11,c:'#555'});
   return s}},
 'ph-doppelspalt':{alt:'Geometrie am Doppelspalt: Links zwei Spalte im Abstand a, rechts im Abstand L der Schirm; vom oberen und unteren Spalt laufen zwei Strahlen zum Punkt P, der um b über der Mitte liegt. Am Spalt ein kleines rechtwinkeliges Dreieck mit dem Gangunterschied einer Wellenlänge und dem Winkel Alpha, zwischen Spalt und Schirm das große Dreieck mit demselben Winkel.',w:560,h:260,mw:440,
  unter:'Maximum 1. Ordnung: Gangunterschied λ. Kleines Dreieck: sin α = λ/a. Großes Dreieck: tan α = b/L. Für kleine Winkel: b/L = λ/a.',
  svg(){let s='';const sx=120,cy=150,a=60,L=360,b=90;const P=[sx+L,cy-b];
   s+='<rect x="'+(sx-4)+'" y="30" width="8" height="'+(cy-a/2-6-30)+'" fill="#444"/><rect x="'+(sx-4)+'" y="'+(cy-a/2+6)+'" width="8" height="'+(a-12)+'" fill="#444"/><rect x="'+(sx-4)+'" y="'+(cy+a/2+6)+'" width="8" height="'+(250-cy-a/2-6)+'" fill="#444"/>';
   s+='<rect x="'+(sx+L)+'" y="30" width="6" height="220" fill="#999"/>'+svgT(sx+L+10,46,'Schirm',{s:11,c:'#555'});
   s+=svgL(sx,cy-a/2,P[0],P[1],'#c0392b',1.6)+svgL(sx,cy+a/2,P[0],P[1],'#c0392b',1.6);
   s+=svgL(sx,cy,sx+L,cy,'#999',1,'5 4')+svgT(sx+L-50,cy+16,'Mitte (0. Maximum)',{s:10,c:'#777'});
   s+='<circle cx="'+P[0]+'" cy="'+P[1]+'" r="5" fill="#c0392b"/>'+svgT(P[0]+10,P[1]+6,'P',{s:12,b:1,c:'#c0392b'})+svgT(P[0]+10,P[1]+19,'1. Max.',{s:10,b:1,c:'#c0392b'});
   s+=svgL(sx-40,cy-a/2,sx-40,cy+a/2,'#1f4e9e',1.2)+svgT(sx-52,cy+4,'a',{s:13,b:1,a:'middle',c:'#1f4e9e'});
   s+=svgL(sx+L+30,cy,sx+L+30,P[1],'#1f4e9e',1.2)+svgT(sx+L+42,(cy+P[1])/2+4,'b',{s:13,b:1,c:'#1f4e9e'});
   s+=svgL(sx,245,sx+L,245,'#1f4e9e',1.2)+svgT(sx+L/2,240,'L',{s:13,b:1,a:'middle',c:'#1f4e9e'});
   /* kleines Dreieck: Lot vom oberen Spalt auf den unteren Strahl */
   const ang=Math.atan2(b,L);const fx=sx+a*Math.sin(ang)*Math.cos(ang)*1,fy=cy+a/2-a*Math.sin(ang)*Math.sin(ang);
   const ex=sx+Math.sin(ang)*a*Math.sin(ang)*0+ (a*Math.sin(ang))*Math.cos(ang), ey=cy+a/2-(a*Math.sin(ang))*Math.sin(ang);
   s+=svgL(sx,cy-a/2,ex,ey,'#2e7d32',1.4,'3 2')+svgL(sx,cy+a/2,ex,ey,'#2e7d32',2.5)+svgT(sx+10,cy+a/2+18,'Gangunterschied = λ',{s:10,b:1,c:'#2e7d32'});
   s+='<path d="M '+(sx+L-60)+' '+cy+' A 60 60 0 0 0 '+f1(sx+L-60*Math.cos(ang))+' '+f1(cy-60*Math.sin(ang))+'" fill="none" stroke="#555" stroke-width="1"/>'+svgT(sx+L-78,cy-8,'α',{s:12,b:1});
   s+='<path d="M '+sx+' '+(cy-a/2+22)+' A 22 22 0 0 1 '+f1(sx+22*Math.sin(ang))+' '+f1(cy-a/2+22*Math.cos(ang))+'" fill="none" stroke="#555" stroke-width="1"/>'+svgT(sx+8,cy-a/2+34,'α',{s:11,b:1});
   s+=svgT(300,60,'sin α = λ/a,  tan α = b/L,  kleine Winkel: b/L = λ/a',{s:12,a:'middle',b:1});
   return s}},
 'ph-spektren':{alt:'Vier Spektralstreifen untereinander: ein kontinuierliches Regenbogenband; ein Emissionsspektrum von Wasserstoff mit vier hellen Linien (rot 656, türkis 486, blau 434, violett 410 Nanometer) auf Schwarz; ein Absorptionsspektrum mit denselben Linien dunkel im Regenbogenband; das Sonnenspektrum mit mehreren dunklen Fraunhofer-Linien. Darunter die Wellenlängenachse von 400 bis 700 Nanometer.',w:560,h:240,mw:440,
  unter:'Kontinuierlich (glühender Körper), Emission (leuchtendes Gas: helle Linien), Absorption (weißes Licht durch kühles Gas: dunkle Linien an denselben Stellen), Sonne (Fraunhofer-Linien).',
  svg(){let s='';const x0=160,x1=540,X=nm=>x0+(nm-380)/(750-380)*(x1-x0);
   s+='<defs><linearGradient id="phrb" x1="0" x2="1" y1="0" y2="0">';[380,420,450,490,510,560,590,640,700,750].forEach(nm=>{const r=(nm-380)/370;const c=nm<420?'#5a0fa0':nm<450?'#3a3ad8':nm<490?'#1e90ff':nm<510?'#00c8c8':nm<560?'#20c020':nm<590?'#e8e020':nm<640?'#ff8c00':nm<700?'#e01010':'#8a0000';s+='<stop offset="'+f1(r*100)+'%" stop-color="'+c+'"/>'});s+='</linearGradient></defs>';
   const H=[656,486,434,410];const FR=[759,687,656,589,527,517,486,431,397].filter(n=>n<750&&n>380);
   const band=(y,lab)=>svgT(10,y+22,lab,{s:11,b:1});
   s+='<rect x="'+x0+'" y="20" width="'+(x1-x0)+'" height="30" fill="url(#phrb)"/>'+band(20,'kontinuierlich');
   s+='<rect x="'+x0+'" y="65" width="'+(x1-x0)+'" height="30" fill="#111"/>';H.forEach(nm=>{s+='<rect x="'+f1(X(nm)-1.5)+'" y="65" width="3" height="30" fill="'+(nm>600?'#ff3030':nm>480?'#30e0e0':nm>425?'#4060ff':'#a040ff')+'"/>'});s+=band(65,'Emission (H)');
   s+='<rect x="'+x0+'" y="110" width="'+(x1-x0)+'" height="30" fill="url(#phrb)"/>';H.forEach(nm=>{s+='<rect x="'+f1(X(nm)-1.5)+'" y="110" width="3" height="30" fill="#111"/>'});s+=band(110,'Absorption (H)');
   s+='<rect x="'+x0+'" y="155" width="'+(x1-x0)+'" height="30" fill="url(#phrb)"/>';FR.forEach(nm=>{s+='<rect x="'+f1(X(nm)-1)+'" y="155" width="2" height="30" fill="#111"/>'});s+=band(155,'Sonne (Fraunhofer)');
   [400,500,600,700].forEach(nm=>{s+=svgL(X(nm),188,X(nm),194,'#555',1)+svgT(X(nm),208,nm+'',{s:10,a:'middle',c:'#555'})});s+=svgT(x1,208,'nm',{s:10,a:'end',c:'#555'});
   s+=svgT(10,232,'Hα 656 nm, Hβ 486 nm, Hγ 434 nm, Hδ 410 nm: hell oder dunkel an denselben Stellen',{s:10.5,c:'#555'});
   return s}},
 'ph-treibhaus':{alt:'Strahlungsbilanz der Erde als Schema: Von der Sonne links oben kommen 340 Watt pro Quadratmeter kurzwellige Strahlung; etwa 30 Prozent werden von Wolken und Boden reflektiert, der Rest erwärmt den Boden. Der Boden strahlt langwelliges Infrarot nach oben; eine Schicht mit Treibhausgasen lässt einen Teil ins All, absorbiert einen Teil und strahlt ihn zurück zur Erde. Beschriftung: ohne Atmosphäre minus 18 Grad, mit Atmosphäre plus 15 Grad.',w:560,h:270,mw:440,
  unter:'Kurzwellig herein, langwellig hinaus: Treibhausgase lassen das Sonnenlicht durch, absorbieren aber Infrarot vom Boden und strahlen einen Teil zurück. Ohne diesen Effekt −18 °C, mit ihm +15 °C.',
  svg(){let s='';const pf=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),k=10;return svgL(x1,y1,x2,y2,c,w||2)+svgP([[x2,y2],[x2-k*Math.cos(a-.45),y2-k*Math.sin(a-.45)],[x2-k*Math.cos(a+.45),y2-k*Math.sin(a+.45)]],c)};
   s+='<rect x="0" y="0" width="560" height="270" fill="#eef5fb"/>';
   s+='<circle cx="60" cy="45" r="26" fill="#fdd835"/>'+svgT(60,92,'Sonne',{s:11,a:'middle',c:'#555'});
   s+='<rect x="0" y="225" width="560" height="45" fill="#8bc34a"/>'+svgT(280,250,'Erdboden',{s:12,b:1,a:'middle',c:'#33691e'});
   s+='<rect x="0" y="120" width="560" height="26" fill="#b0bec5" opacity="0.55"/>'+svgT(8,137,'Atmosphäre mit Treibhausgasen (H₂O, CO₂, CH₄)',{s:10.5,b:1,c:'#37474f'});
   s+=pf(90,60,240,222,'#f9a825',3)+svgT(222,180,'340 W/m²',{s:12,bg:'#eef5fb',b:1,c:'#f57f17'})+svgT(222,194,'kurzwellig',{s:10,c:'#f57f17'});
   s+=pf(175,160,120,20,'#f9a825',1.6)+svgT(150,24,'30 % reflektiert',{s:10,c:'#f57f17'})+'<ellipse cx="190" cy="105" rx="30" ry="12" fill="#fff" stroke="#cfd8dc"/>';
   s+=pf(330,222,330,20,'#c0392b',2.5)+svgT(338,40,'Infrarot ins All',{s:10.5,c:'#c0392b'});
   s+=pf(400,222,400,146,'#c0392b',2.5)+svgT(392,190,'Infrarot vom Boden',{s:10.5,a:'end',c:'#c0392b'});
   s+=pf(440,146,440,222,'#e65100',2.5)+svgT(448,170,'Gegenstrahlung',{s:10.5,c:'#e65100'})+svgT(448,184,'zurück zum Boden',{s:10.5,c:'#e65100'});
   s+=svgT(470,88,'ohne Atmosphäre: −18 °C',{s:10.5,a:'middle',c:'#555'})+svgT(470,104,'mit Treibhauseffekt: +15 °C',{s:10.5,b:1,a:'middle',c:'#c0392b'});
   return s}},
 'ph-termschema':{alt:'Termschema des Wasserstoffatoms: waagrechte Linien für die Energieniveaus n gleich 1 bei minus 13,6 Elektronvolt, n gleich 2 bei minus 3,40, n gleich 3 bei minus 1,51, n gleich 4 bei minus 0,85, n gleich 5 bei minus 0,54 und n unendlich bei 0. Pfeile nach unten zeigen die Lyman-Serie auf n gleich 1 (Ultraviolett), die Balmer-Serie auf n gleich 2 (sichtbar, rot bis violett) und die Paschen-Serie auf n gleich 3 (Infrarot).',w:560,h:300,mw:460,
  unter:'Termschema des Wasserstoffatoms, Eₙ = −13,6 eV/n². Jeder Pfeil ist ein Quantensprung mit Lichtaussendung: Lyman (UV), Balmer (sichtbar), Paschen (Infrarot).',
  svg(){let s='';const E=k=>-13.6/(k*k),Y=e=>38+(-e)/13.6*232,LX=70,LW=330;
   const pf=(x1,y1,x2,y2,c)=>svgL(x1,y1,x2,y2,c,2)+svgP([[x2,y2],[x2-4,y2-9],[x2+4,y2-9]],c);
   s+=svgL(LX-12,Y(0)-10,LX-12,Y(-13.6)+6,'#999',1)+svgT(LX-12,Y(0)-16,'Energie',{s:10,a:'middle',c:'#777'});
   [[1,Y(E(1))+4],[2,Y(E(2))+4],[3,68],[4,56],[5,44]].forEach(([k,ly])=>{s+=svgL(LX,Y(E(k)),LX+LW,Y(E(k)),'#555',k===1?2:1.5)+svgT(LX+LW+8,ly,'n = '+k+'   '+f1(E(k)).replace('.',',')+' eV',{s:10,c:'#555'})});
   s+=svgL(LX,Y(0),LX+LW,Y(0),'#999',1,'4 3')+svgT(LX+LW+8,Y(0)-6,'n = ∞   0 eV (frei)',{s:10,c:'#999'});
   /* Lyman */
   [2,3,4].forEach((k,i)=>{s+=pf(LX+30+i*18,Y(E(k)),LX+30+i*18,Y(E(1))-2,'#7e57c2')});s+=svgT(LX+48,Y(E(1))+16,'Lyman: UV',{s:10,b:1,a:'middle',c:'#7e57c2'});
   /* Balmer */
   [[3,'#e53935'],[4,'#26a69a'],[5,'#3949ab'],[6,'#8e24aa']].forEach(([k,c],i)=>{s+=pf(LX+150+i*18,Y(E(k)),LX+150+i*18,Y(E(2))-2,c)});s+=svgT(LX+150,Y(E(2))+16,'Balmer: sichtbar (656, 486, 434, 410 nm)',{s:10,b:1,c:'#c0392b'});
   /* Paschen */
   [4,5].forEach((k,i)=>{s+=pf(LX+280+i*18,Y(E(k)),LX+280+i*18,Y(E(3))-2,'#8d4e4e')});s+=svgT(LX+289,Y(E(3))+14,'Paschen: IR',{s:10,b:1,a:'middle',c:'#8d4e4e'});
   s+=svgT(LX+160,Y(-13.6)+22,'Grundzustand n = 1. Ionisierungsenergie 13,6 eV.',{s:10.5,c:'#555'});
   return s}},
 'ph-hallwachs':{alt:'Hallwachs-Versuch in zwei Bildern: links fällt UV-Licht einer Lampe auf eine negativ geladene Zinkplatte, die auf einem Elektroskop sitzt; der Zeiger fällt, Elektronen verlassen die Platte. Rechts steht eine Glasscheibe im Strahl; der Zeiger bleibt ausgeschlagen, die Platte bleibt geladen.',w:560,h:230,mw:460,
  unter:'Hallwachs 1888: UV-Licht entlädt die negativ geladene Zinkplatte (links). Eine Glasscheibe schluckt das UV, die Platte bleibt geladen (rechts), auch bei sehr hellem Licht.',
  svg(){let s='';const eskop=(x0,aus)=>{let t='';t+='<rect x="'+(x0-50)+'" y="40" width="100" height="10" fill="#90a4ae" stroke="#546e7a"/>'+svgT(x0+55,49,'Zinkplatte',{s:11,c:'#555'});
     t+=svgL(x0,50,x0,120,'#455a64',4)+'<circle cx="'+x0+'" cy="150" r="44" fill="none" stroke="#90a4ae" stroke-width="2"/>';
     const a=aus?0.5:0.06;t+=svgL(x0,120,x0-Math.sin(a)*40,120+Math.cos(a)*40,'#f9a825',2.5)+svgL(x0,120,x0+Math.sin(a)*40,120+Math.cos(a)*40,'#f9a825',2.5);
     for(let i=0;i<5;i++)if(aus||i===2)t+=svgT(x0-40+i*20+(aus?0:12),62,'−',{s:12,b:1,a:'middle',c:'#1f4e9e'});return t};
   /* links */
   s+='<rect x="20" y="14" width="46" height="26" rx="4" fill="#455a64"/>'+svgT(43,28,'UV',{s:11,b:1,a:'middle',c:'#e1bee7'});
   [0,1,2].forEach(i=>{s+=svgL(66,20+i*7,130,40+i*2,'#7e57c2',1.5)});
   s+=eskop(150,false);[-30,0,30].forEach((dx,i)=>{s+=svgT(150+dx,22-(i===1?6:0),'e⁻',{s:10,b:1,a:'middle',c:'#1f4e9e'})+svgL(150+dx*0.6,40,150+dx,28,'#1f4e9e',1.2)});
   s+=svgT(150,214,'UV: Zeiger fällt, Platte entladen',{s:11,b:1,a:'middle',c:'#c0392b'});
   /* rechts */
   s+='<rect x="300" y="14" width="46" height="26" rx="4" fill="#455a64"/>'+svgT(323,28,'UV',{s:11,b:1,a:'middle',c:'#e1bee7'});
   [0,1,2].forEach(i=>{s+=svgL(346,20+i*7,372,28+i*5,'#7e57c2',1.5)});
   s+='<rect x="372" y="8" width="8" height="60" fill="#b3e5fc" stroke="#4fc3f7"/>'+svgT(376,80,'Glas',{s:10,a:'middle',c:'#0288d1'});
   s+=eskop(440,true);s+=svgT(425,214,'Glas schluckt UV: Zeiger bleibt, Platte geladen',{s:10.5,b:1,a:'middle',c:'#2e7d32'});
   return s}},
 'ph-ekin-f':{alt:'Diagramm: Bewegungsenergie der Fotoelektronen in Elektronvolt (minus 5 bis 4) über der Frequenz in Einheiten von zehn hoch vierzehn Hertz (0 bis 16). Zwei parallele Geraden für Kalium (Austrittsarbeit 2,3 eV, Grenzfrequenz 5,6) und Magnesium (3,7 eV, Grenzfrequenz 8,9). Die Verlängerungen schneiden die Energieachse bei minus 2,3 und minus 3,7 eV.',w:560,h:300,mw:460,
  unter:'E_kin = h·f − W_A für Kalium und Magnesium. Steigung h (für alle Metalle gleich), Schnitt mit der f-Achse: Grenzfrequenz, Schnitt der Verlängerung mit der E-Achse: −W_A.',
  svg(){let s='';const gx=52,gy=250,gw=436,gh=225,FM=16,E0=-5,E1=4,X=f=>gx+f/FM*gw,Y=e=>gy-(e-E0)/(E1-E0)*gh,Y0=Y(0),h14=0.4144;
   for(let f=2;f<=FM;f+=2)s+=svgL(X(f),gy-gh,X(f),gy,'#e0e0e0',1)+svgT(X(f),gy+14,f+'',{s:10,a:'middle',c:'#555'});
   for(let e=E0;e<=E1;e++)s+=svgL(gx,Y(e),gx+gw,Y(e),'#e0e0e0',1)+svgT(gx-6,Y(e)+4,e+'',{s:10,a:'end',c:'#555'});
   s+=svgL(gx,Y0,gx+gw,Y0,'#333',1.5)+svgL(gx,gy-gh,gx,gy,'#333',1.5);
   s+=svgT(gx+gw,gy+28,'f in 10¹⁴ Hz',{s:11,a:'end',c:'#333'})+svgT(gx+6,gy-gh-6,'E_kin in eV',{s:11,c:'#333'});
   [['Kalium',2.3,'#2e7d32'],['Magnesium',3.7,'#e65100']].forEach(([n,W,c])=>{const fa=W/h14;
     s+=svgL(gx,Y(-W),X(fa),Y0,c,1.5,'4 3')+svgL(X(fa),Y0,X(FM),Y(h14*FM-W),c,2.5)+svgT(X(FM)+5,Y(h14*FM-W)+4,n,{s:10.5,b:1,c})+'<circle cx="'+gx+'" cy="'+f1(Y(-W))+'" r="3.5" fill="'+c+'"/>'+svgT(gx+8,W<3?Y(-0.7):Y(-W)+16,'−W_A = −'+f1(W).replace('.',',')+' eV',{s:9.5,c});
     s+=svgT(X(fa),Y0+26,'f_min',{s:9,a:'middle',c})});
   s+=svgT(X(13.9),Y(0.35),'Steigung = h',{s:10.5,b:1,a:'middle',c:'#333'});
   return s}},
 'ph-tunnel':{alt:'Zwei Bilder zum Tunneleffekt. Links klassisch: Ein Ball rollt gegen einen Hügel, dessen Höhe seine Energie übersteigt, und kommt zurück. Rechts quantenphysikalisch: Eine Welle läuft gegen eine Wand, klingt in der Wand exponentiell ab und läuft dahinter mit kleiner Amplitude weiter.',w:560,h:200,mw:460,
  unter:'Links: Klassisch kommt der Ball nie über den Hügel. Rechts: Die Wahrscheinlichkeitswelle klingt in der Wand ab, ein kleiner Rest läuft dahinter weiter. Kein Loch, keine Energie verloren.',
  svg(){let s='';
   /* links */
   let p='M 20 160 ';for(let u=0;u<=240;u+=4){const h=Math.exp(-Math.pow((u-140)/30,2))*90;p+='L '+(20+u)+' '+(160-h)+' '}
   s+='<path d="'+p+'" fill="none" stroke="#8d6e63" stroke-width="3"/>';
   s+=svgL(20,120,120,120,'#f9a825',1.5,'4 3')+svgT(24,114,'Energie des Balls',{s:9.5,c:'#f57f17'});
   s+='<circle cx="60" cy="150" r="9" fill="#f9a825" stroke="#333"/>'+svgL(75,150,105,150,'#333',1.5)+svgP([[112,150],[104,146],[104,154]],'#333');
   s+=svgL(95,135,70,135,'#c0392b',1.5)+svgP([[64,135],[72,131],[72,139]],'#c0392b')+svgT(85,128,'zurück',{s:9.5,a:'middle',c:'#c0392b'});
   s+=svgT(140,186,'klassisch: nie darüber',{s:11,b:1,a:'middle',c:'#555'});
   /* rechts */
   const x0=300,WL=400,WB=40,y0=100,A=30;
   s+='<rect x="'+WL+'" y="40" width="'+WB+'" height="120" fill="#b0bec5"/>'+svgT(WL+WB/2,34,'Wand',{s:10,a:'middle',c:'#555'});
   let q='';for(let u=x0;u<=WL;u+=2){q+=(u===x0?'M ':'L ')+u+' '+(y0+A*Math.sin((u-x0)*0.25))+' '}s+='<path d="'+q+'" fill="none" stroke="#1f4e9e" stroke-width="2"/>';
   const ph0=Math.sin((WL-x0)*0.25);q='';for(let u=WL;u<=WL+WB;u+=1){q+=(u===WL?'M ':'L ')+u+' '+(y0+A*ph0*Math.exp(-(u-WL)/14))+' '}s+='<path d="'+q+'" fill="none" stroke="#c0392b" stroke-width="2"/>';
   const A2=A*0.3;q='';for(let u=WL+WB;u<=540;u+=2){q+=(u===WL+WB?'M ':'L ')+u+' '+(y0+A2*Math.sin((u-WL-WB)*0.25))+' '}s+='<path d="'+q+'" fill="none" stroke="#1f4e9e" stroke-width="2"/>';
   s+=svgL(x0,y0,540,y0,'#ccc',1)+svgT(WL-4,y0-A-8,'Wahrscheinlichkeitswelle',{s:9.5,a:'end',c:'#1f4e9e'})+svgT(WL+WB+6,y0+A2+14,'kleiner Rest läuft weiter',{s:9.5,c:'#1f4e9e'})+svgT(WL+WB/2,172,'klingt exponentiell ab',{s:9.5,a:'middle',c:'#c0392b'});
   s+=svgT(420,186,'Quantenphysik: Tunneleffekt',{s:11,b:1,a:'middle',c:'#555'});
   return s}},
 'ph-michelson':{alt:'Michelson-Interferometer als Schema: Lichtquelle links, halbdurchlässiger Spiegel in der Mitte schräg, Spiegel S1 oben und Spiegel S2 rechts im gleichen Abstand L, Schirm unten. Ein Pfeil zeigt den erwarteten Ätherwind in Bewegungsrichtung der Erde. Ergebnis: keine Verschiebung des Interferenzmusters.',w:560,h:260,mw:440,
  unter:'Michelson-Morley 1887: Der Strahl wird geteilt, läuft zwei gleich lange Arme entlang und interferiert am Schirm. Beim Drehen des Geräts müsste sich das Muster verschieben, wenn es einen Ätherwind gäbe. Es verschob sich nie.',
  svg(){let s='';const H=[260,140];
   s+='<rect x="30" y="126" width="50" height="28" rx="4" fill="#455a64"/>'+svgT(55,170,'Lichtquelle',{s:10,a:'middle',c:'#555'});
   s+=svgL(80,140,H[0],140,'#f9a825',2.5)+svgL(H[0],140,420,140,'#f9a825',2.5)+svgL(H[0],140,H[0],30,'#f9a825',2.5)+svgL(H[0],140,H[0],235,'#f9a825',2.5);
   s+=svgL(H[0]-6,146,H[0]-6,36,'#f9a825',1.5,'4 3')+svgL(H[0]+6,134,414,134,'#f9a825',1.5,'4 3');
   s+=svgL(H[0]-16,156,H[0]+16,124,'#607d8b',4)+svgT(H[0]+22,160,'H halbdurchlässig',{s:10,c:'#555'});
   s+='<rect x="'+(H[0]-20)+'" y="20" width="40" height="7" fill="#37474f"/>'+svgT(H[0],14,'S₁',{s:11,b:1,a:'middle',c:'#37474f'});
   s+='<rect x="420" y="120" width="7" height="40" fill="#37474f"/>'+svgT(440,144,'S₂',{s:11,b:1,c:'#37474f'});
   s+='<rect x="'+(H[0]-22)+'" y="235" width="44" height="8" fill="#90a4ae"/>'+svgT(H[0]+30,243,'Schirm: Interferenzstreifen',{s:10,c:'#555'});
   for(let i=0;i<5;i++)s+=svgL(H[0]-16+i*8,232,H[0]-16+i*8,226,'#333',2);
   s+=svgT(H[0]+10,85,'L',{s:11,b:1,c:'#555'})+svgT(340,128,'L',{s:11,b:1,a:'middle',c:'#555'});
   s+=svgL(470,60,530,60,'#1f4e9e',2)+svgP([[536,60],[528,56],[528,64]],'#1f4e9e')+svgT(552,50,'Erde durch den Äther, 30 km/s',{s:9.5,a:'end',c:'#1f4e9e'})+svgT(552,76,'erwarteter „Ätherwind“',{s:9.5,a:'end',c:'#1f4e9e'});
   s+=svgT(470,200,'Ergebnis: keine',{s:11,b:1,a:'middle',c:'#c0392b'})+svgT(470,214,'Verschiebung',{s:11,b:1,a:'middle',c:'#c0392b'});
   return s}},
 'ph-myonen':{alt:'Myonen in der Atmosphäre in zwei Bildern. Links aus Sicht der Erde: Das Myon entsteht in 10 Kilometer Höhe, lebt wegen der Zeitdilatation 35 Mikrosekunden und kommt 10,4 Kilometer weit. Rechts aus Sicht des Myons: Seine Uhr geht normal, 2,2 Mikrosekunden, aber die Luftschicht rast ihm verkürzt entgegen, nur 0,63 Kilometer dick.',w:560,h:250,mw:460,
  unter:'Links Sicht der Erde: Das Myon lebt 16-mal länger (Zeitdilatation). Rechts Sicht des Myons: Die 10 km Luft sind auf 0,63 km verkürzt (Längenkontraktion). Beide: Das Myon erreicht den Boden.',
  svg(){let s='';
   const panel=(x0,titel,hoehe,labH,uhr,labUhr,weg)=>{let t='';t+=svgT(x0+120,18,titel,{s:11,b:1,a:'middle',c:'#333'});
     t+='<rect x="'+(x0+20)+'" y="'+(200-hoehe)+'" width="200" height="'+hoehe+'" fill="#bbdefb" opacity="0.7"/>'+'<rect x="'+(x0+20)+'" y="200" width="200" height="22" fill="#8bc34a"/>'+svgT(x0+120,215,'Erdboden',{s:10,a:'middle',c:'#33691e'});
     t+=svgL(x0+10,200-hoehe,x0+10,200,'#555',1)+svgL(x0+6,200-hoehe,x0+14,200-hoehe,'#555',1)+svgL(x0+6,200,x0+14,200,'#555',1)+svgT(x0+16,200-hoehe/2+4,labH,{s:10,b:1,c:'#555'});
     if(hoehe>40)t+='<circle cx="'+(x0+85)+'" cy="'+(200-hoehe+14)+'" r="7" fill="#7e57c2"/>'+svgT(x0+97,200-hoehe+18,'µ',{s:11,b:1,c:'#7e57c2'})+svgL(x0+85,200-hoehe+24,x0+85,192,'#7e57c2',2,'4 3')+svgP([[x0+85,198],[x0+80,188],[x0+90,188]],'#7e57c2');
     else t+='<circle cx="'+(x0+85)+'" cy="'+(191-hoehe)+'" r="7" fill="#7e57c2"/>'+svgT(x0+97,195-hoehe,'µ',{s:11,b:1,c:'#7e57c2'})+[45,125,165].map(q=>svgL(x0+q,176-hoehe,x0+q,160-hoehe,'#1f4e9e',2)+svgP([[x0+q,150-hoehe],[x0+q-5,160-hoehe],[x0+q+5,160-hoehe]],'#1f4e9e')).join('');
     t+='<circle cx="'+(x0+190)+'" cy="60" r="18" fill="#fff" stroke="'+uhr+'" stroke-width="2"/>'+svgL(x0+190,60,x0+190,47,'#333',2)+svgL(x0+190,60,x0+199,60,'#333',1.5)+svgT(x0+218,94,labUhr,{s:9.5,a:'end',c:uhr});
     t+=svgT(x0+120,240,weg,{s:10,a:'middle',c:'#333'});return t};
   s+=panel(10,'Sicht der Erde',150,'10 km','#c0392b','Myon-Uhr langsam: 35 µs','fliegt 0,998 c · 35 µs = 10,4 km');
   s+=panel(290,'Sicht des Myons',16,'0,63 km','#1f4e9e','eigene Uhr normal: 2,2 µs','Boden rast heran: 0,63 km in 2,1 µs');
   return s}},
 'ph-aequivalenz':{alt:'Äquivalenzprinzip in drei Bildern: Links eine Rakete im Weltall, die mit 10 Meter pro Sekundequadrat beschleunigt; ein Ball fällt zum Boden. Mitte eine Rakete, die auf der Erde steht; der Ball fällt genauso. Rechts eine beschleunigte Rakete, in die ein waagrechter Lichtstrahl eintritt und gekrümmt auf den Boden zuläuft.',w:560,h:257,mw:460,
  unter:'Äquivalenzprinzip: Beschleunigung (links) und Schwerkraft (Mitte) sind von innen nicht zu unterscheiden. Rechts: In der beschleunigten Rakete läuft Licht gekrümmt, also krümmt auch die Schwerkraft das Licht.',
  svg(){let s='';
   const rakete=(x0,lab,unten)=>{let t='';t+='<path d="M '+x0+' 60 L '+(x0+28)+' 20 L '+(x0+56)+' 60 L '+(x0+56)+' 190 L '+x0+' 190 Z" fill="#eceff1" stroke="#546e7a" stroke-width="2"/>';
     t+='<path d="M '+x0+' 190 L '+(x0-14)+' 212 L '+x0+' 206 Z" fill="#546e7a"/>'+'<path d="M '+(x0+56)+' 190 L '+(x0+70)+' 212 L '+(x0+56)+' 206 Z" fill="#546e7a"/>';
     t+=svgT(x0+28,236,lab,{s:10,b:1,a:'middle',c:'#333'});if(unten)t+=svgT(x0+28,248,unten,{s:9.5,a:'middle',c:'#555'});return t};
   /* links: beschleunigt im All */
   s+='<rect x="0" y="0" width="186" height="225" fill="#0d1b2a" opacity="0.08"/>';
   s+=rakete(65,'im All, a = 10 m/s²','Ball „fällt“ zum Boden');
   s+='<path d="M 80 195 L 88 222 L 96 195 Z" fill="#ff7043"/><path d="M 100 195 L 108 226 L 116 195 Z" fill="#ff7043"/>';
   s+='<circle cx="93" cy="100" r="6" fill="#f9a825"/>'+svgL(93,110,93,176,'#f9a825',1.5,'3 3')+svgP([[93,182],[89,172],[97,172]],'#f9a825');
   s+=svgL(150,180,150,120,'#1f4e9e',2)+svgP([[150,112],[145,122],[155,122]],'#1f4e9e')+svgT(156,150,'a',{s:11,b:1,c:'#1f4e9e'});
   /* Mitte: auf der Erde */
   s+='<rect x="190" y="212" width="180" height="13" fill="#8bc34a"/>';
   s+=rakete(252,'auf der Erde, g = 10 m/s²','Ball fällt genauso');
   s+='<circle cx="280" cy="100" r="6" fill="#f9a825"/>'+svgL(280,110,280,176,'#f9a825',1.5,'3 3')+svgP([[280,182],[276,172],[284,172]],'#f9a825');
   s+=svgL(335,120,335,180,'#2e7d32',2)+svgP([[335,188],[330,178],[340,178]],'#2e7d32')+svgT(341,150,'g',{s:11,b:1,c:'#2e7d32'});
   /* rechts: Lichtstrahl */
   s+='<rect x="374" y="0" width="186" height="225" fill="#0d1b2a" opacity="0.08"/>';
   s+=rakete(440,'beschleunigt: Licht','läuft gekrümmt');
   s+='<path d="M 455 195 L 463 222 L 471 195 Z" fill="#ff7043"/><path d="M 475 195 L 483 226 L 491 195 Z" fill="#ff7043"/>';
   s+='<circle cx="410" cy="90" r="5" fill="#fdd835"/>'+'<path d="M 415 90 Q 468 92 496 150" fill="none" stroke="#fdd835" stroke-width="2.5"/>'+svgL(415,90,496,90,'#fdd835',1,'3 3')+svgT(500,84,'gerade',{s:9,c:'#999'});
   return s}},
 'ph-trichter':{alt:'Links das Gummituch-Modell: Ein Gitter wird von einer schweren Kugel in der Mitte zu einer Mulde eingedrückt, ein kleiner Planet läuft auf einer Bahn um die Mulde. Rechts die Lichtablenkung an der Sonne: Das Licht eines Sterns wird zur Sonne hin abgelenkt, wir sehen den Stern in der Verlängerung des ankommenden Strahls weiter außen als er wirklich steht.',w:560,h:250,mw:460,
  unter:'Links: Die Sonne krümmt den Raum, der Planet folgt der Krümmung. Rechts: Auch Licht folgt ihr. 1919 erschienen Sterne nahe der verdunkelten Sonne verschoben, genau wie Einstein berechnet hatte.',
  svg(){let s='';const cx=140,cy=130,dip=(px,py)=>{const r=Math.hypot(px-cx,py-cy);return 55*Math.exp(-r*r/(2*45*45))};
   for(let gy=40;gy<=220;gy+=18){let p='';for(let px=20;px<=260;px+=4){p+=(px===20?'M ':'L ')+px+' '+(gy+dip(px,gy))+' '}s+='<path d="'+p+'" fill="none" stroke="#90a4ae" stroke-width="1"/>'}
   for(let gx=20;gx<=260;gx+=20){let p='';for(let py=40;py<=220;py+=4){p+=(py===40?'M ':'L ')+gx+' '+(py+dip(gx,py))+' '}s+='<path d="'+p+'" fill="none" stroke="#90a4ae" stroke-width="1"/>'}
   s+='<circle cx="'+cx+'" cy="'+(cy+40)+'" r="22" fill="#fdd835" stroke="#f9a825" stroke-width="2"/>'+svgT(cx,cy+44,'Sonne',{s:9.5,a:'middle',c:'#795548'});
   s+='<ellipse cx="'+cx+'" cy="'+(cy+30)+'" rx="95" ry="38" fill="none" stroke="#c0392b" stroke-width="2" stroke-dasharray="6 4"/>'+'<circle cx="'+(cx+95)+'" cy="'+(cy+30)+'" r="7" fill="#1f4e9e"/>'+svgT(cx+95,cy+54,'Planet',{s:9.5,a:'middle',c:'#1f4e9e'});
   s+=svgT(140,22,'Gummituch-Modell: Masse krümmt den Raum',{s:10.5,b:1,a:'middle',c:'#333'});
   /* rechts: Lichtablenkung */
   const sx=420,sy=132;s+=svgT(430,22,'Lichtablenkung an der Sonne (1919)',{s:10.5,b:1,a:'middle',c:'#333'});
   s+='<circle cx="'+sx+'" cy="'+sy+'" r="26" fill="#fdd835" stroke="#f9a825" stroke-width="2"/>'+'<circle cx="'+sx+'" cy="'+sy+'" r="24" fill="#37474f"/>'+svgT(sx,sy+4,'Mond',{s:9,a:'middle',c:'#cfd8dc'});
   s+=svgL(447,146,480,48,'#999',1.3,'4 3')+'<path d="M 436 50 L 449 118 Q 452 132 447 146 L 422 222" fill="none" stroke="#f9a825" stroke-width="2.5"/>';
   s+=svgT(442,46,'Stern (wirklich) ★',{s:10.5,a:'end',c:'#333'})+svgT(474,46,'★ scheinbar',{s:10.5,c:'#777'});
   s+='<circle cx="421" cy="226" r="7" fill="#64b5f6"/>'+svgT(434,230,'Erde',{s:10.5,c:'#1f4e9e'})+svgT(462,132,'Licht streift',{s:10,c:'#777'})+svgT(462,145,'den Sonnenrand',{s:10,c:'#777'});
   return s}},
 'ph-hrd':{alt:'Hertzsprung-Russell-Diagramm: Leuchtkraft in Vielfachen der Sonne nach oben (logarithmisch von einem Zehntausendstel bis eine Million), Oberflächentemperatur nach rechts abnehmend von 40 000 bis 2500 Kelvin. Die Hauptreihe läuft diagonal von links oben nach rechts unten, rechts oben Rote Riesen und Überriesen, links unten Weiße Zwerge. Eingetragen sind Sonne, Sirius A und B, Deneb, Antares, Proxima Centauri.',w:560,h:330,mw:560,
  unter:'Hertzsprung-Russell-Diagramm: nach oben Leuchtkraft, nach rechts Temperatur (kühler). Hauptreihe diagonal, Riesen rechts oben, Weiße Zwerge links unten.',
  svg(){let s='';const gx=70,gy=20,gw=380,gh=260;const X=T=>gx+(4.6-Math.log10(T))/1.2*gw,Y=L=>gy+(6-Math.log10(L))/10*gh;
   const col=T=>T>20000?'#7d9bff':T>10000?'#a9bcff':T>7500?'#dfe6ff':T>6000?'#fff3cf':T>5000?'#ffd447':T>3800?'#ff9b38':'#e5512d';
   for(const t of [40000,20000,10000,5000,2500]){s+=svgL(X(t),gy,X(t),gy+gh,'#eee',1)+svgT(X(t),gy+gh+14,t>=10000?(t/1000)+' 000':t+'',{s:9,a:'middle',c:'#777'})}
   for(let e=-4;e<=6;e+=2){s+=svgL(gx,Y(Math.pow(10,e)),gx+gw,Y(Math.pow(10,e)),'#eee',1)+svgT(gx-5,Y(Math.pow(10,e))+3,e===0?'1':'10'+String(e).replace('-','⁻').replace(/\d/g,m=>'⁰¹²³⁴⁵⁶⁷⁸⁹'[m]),{s:9,a:'end',c:'#777'})}
   s+='<rect x="'+gx+'" y="'+gy+'" width="'+gw+'" height="'+gh+'" fill="none" stroke="#333" stroke-width="1.5"/>';
   s+=svgT(gx+gw/2,gy+gh+30,'Oberflächentemperatur T in K (nach rechts kühler)',{s:10,a:'middle',c:'#555'})+svgT(gx-6,gy-6,'L / L☉',{s:10,a:'end',c:'#555'});
   let z=11;const rnd=()=>(z=(z*16807)%2147483647)/2147483647;const st=[];
   for(let i=0;i<60;i++){const a=3.48+rnd()*1.07;st.push([a,7*(a-3.76)+(rnd()-0.5)*0.7,1.8])}
   for(let i=0;i<14;i++)st.push([3.52+rnd()*0.2,1.5+rnd()*2,2.6]);for(let i=0;i<8;i++)st.push([3.5+rnd()*1,4.5+rnd()*1.1,3.2]);for(let i=0;i<10;i++)st.push([3.9+rnd()*0.6,-4+rnd()*2.2,1.5]);
   for(const q of st){s+='<circle cx="'+f1(gx+(4.6-q[0])/1.2*gw)+'" cy="'+f1(gy+(6-q[1])/10*gh)+'" r="'+q[2]+'" fill="'+col(Math.pow(10,q[0]))+'" stroke="#999" stroke-width="0.3"/>'}
   s+=svgT(X(15000)+10,Y(2000)-4,'Hauptreihe',{s:10,b:1,c:'#555'})+svgT(X(4200),Y(1500)-18,'Rote Riesen',{s:10,b:1,a:'middle',c:'#c0392b'})+svgT(X(5900),Y(1e5)-12,'Überriesen',{s:10,b:1,a:'middle',c:'#555'})+svgT(X(20000)-4,Y(1e-3)+14,'Weiße Zwerge',{s:10,b:1,c:'#555',bg:'#fff'});
   const mark=(T,L,n,dx,dy,a)=>'<circle cx="'+f1(X(T))+'" cy="'+f1(Y(L))+'" r="4.5" fill="'+col(T)+'" stroke="#c0392b" stroke-width="1.5"/>'+svgT(X(T)+dx,Y(L)+dy,n,{s:9.5,b:1,c:'#1f4e9e',a:a||'start',bg:'#fff'});
   s+=mark(5800,1,'Sonne',8,12)+mark(9900,25,'Sirius A',8,-6)+mark(25000,0.03,'Sirius B',8,4)+mark(8500,200000,'Deneb',9,10)+mark(3600,76000,'Antares',-8,-8,'end')+mark(3000,0.0017,'Proxima Centauri',-8,4,'end');
   s+=svgT(gx+gw+8,Y(1e5),'groß',{s:9,c:'#999'})+svgT(gx+gw+8,Y(1e-3),'klein',{s:9,c:'#999'});
   return s}},
 'ph-leuchtkraft':{alt:'Ein Stern links, davon gehen Strahlen nach rechts. In der Entfernung R liegt eine Kachel von einem Quadratmeter, in der Entfernung 2R vier solche Kacheln: Dieselbe Strahlung verteilt sich auf die vierfache Fläche, die Beleuchtungsstärke ist ein Viertel.',w:560,h:220,mw:520,
  unter:'Die Leuchtkraft L verteilt sich auf die Kugelfläche 4·R²·π. Im doppelten Abstand trifft dieselbe Strahlung die vierfache Fläche: Beleuchtungsstärke E = L / (4·R²·π).',
  svg(){let s='';const cx=60,cy=110;
   s+='<circle cx="'+cx+'" cy="'+cy+'" r="22" fill="#fdd835" stroke="#f9a825" stroke-width="2"/>'+svgT(10,cy+40,'Stern, Leuchtkraft L',{s:10,b:1,c:'#555'});
   const R1=170,R2=340;for(const [R,a0,a1] of [[R1,-0.32,0.1],[R2,-0.19,0.08]]){s+='<path d="M '+f1(cx+R*Math.cos(a0))+' '+f1(cy+R*Math.sin(a0))+' A '+R+' '+R+' 0 0 1 '+f1(cx+R*Math.cos(a1))+' '+f1(cy+R*Math.sin(a1))+'" fill="none" stroke="#90a4ae" stroke-width="1.2" stroke-dasharray="4 3"/>'}
   const K=18;s+='<rect x="'+(cx+R1-K/2)+'" y="'+(cy-K/2)+'" width="'+K+'" height="'+K+'" fill="#ffcc80" stroke="#e65100" stroke-width="1.5"/>';
   for(const dx of [-K,0])for(const dy of [-K,0])s+='<rect x="'+(cx+R2-K/2+dx+K/2)+'" y="'+(cy-K/2+dy+K/2)+'" width="'+K+'" height="'+K+'" fill="#ffe0b2" stroke="#e65100" stroke-width="1.2"/>';
   const edge=(ex,ey)=>svgL(cx+16,cy,ex,ey,'#f9a825',1.2,'2 3');s+=edge(cx+R2-K,cy-K)+edge(cx+R2-K,cy+K)+edge(cx+R2+K,cy-K)+edge(cx+R2+K,cy+K);
   s+=svgL(cx+R1,cy-K/2-4,cx+R1,cy-K/2-4,'#e65100',1)+svgT(cx+R1,cy-K/2-10,'1 m²',{s:9.5,b:1,a:'middle',c:'#e65100'})+svgT(cx+R1,cy+K/2+16,'Abstand R',{s:9.5,a:'middle',c:'#555'})+svgT(cx+R1,cy+K/2+30,'E = L / (4·R²·π)',{s:9.5,a:'middle',c:'#333'});
   s+=svgT(cx+R2,cy-K-10,'4 m², dieselbe Strahlung',{s:9.5,b:1,a:'middle',c:'#e65100'})+svgT(cx+R2,cy+K+16,'Abstand 2R',{s:9.5,a:'middle',c:'#555'})+svgT(cx+R2,cy+K+30,'E ist ein Viertel',{s:9.5,a:'middle',c:'#333'});
   s+=svgT(cx+R1+70,30,'Kugelfläche 4·R²·π: doppelter Abstand, vierfache Fläche',{s:10,a:'middle',c:'#555'});
   return s}},
 'ph-roter-riese':{alt:'Links die Sonne als kleiner gelber Punkt mit den gestrichelten Bahnen von Merkur, Venus, Erde und Mars, darüber halbdurchsichtig rot die Sonne als Roter Riese, die bis zur Erdbahn reicht. Rechts der Größenvergleich: Die Erde und ein Weißer Zwerg sind etwa gleich groß.',w:560,h:240,mw:520,
  unter:'Links: In rund 5 Milliarden Jahren bläht sich die Sonne zum Roten Riesen bis etwa zur Erdbahn auf. Rechts: Was übrig bleibt, der Weiße Zwerg, ist nur so groß wie die Erde.',
  svg(){let s='';const cx=140,cy=125;
   s+='<circle cx="'+cx+'" cy="'+cy+'" r="72" fill="#e5512d" opacity="0.35"/>'+'<circle cx="'+cx+'" cy="'+cy+'" r="72" fill="none" stroke="#c0392b" stroke-width="1.5" stroke-dasharray="5 3"/>';
   const bahn=[[25,'Merkur','#9e9e9e',-1.3],[46,'Venus','#ffb74d',-0.2],[72,'Erde','#42a5f5',0.5],[108,'Mars','#ef5350',1.1]];for(const b of bahn){s+='<circle cx="'+cx+'" cy="'+cy+'" r="'+b[0]+'" fill="none" stroke="#90a4ae" stroke-width="1" stroke-dasharray="3 3"/>';const a=b[3];s+='<circle cx="'+f1(cx+b[0]*Math.cos(a))+'" cy="'+f1(cy+b[0]*Math.sin(a))+'" r="3.5" fill="'+b[2]+'"/>'+svgT(cx+b[0]*Math.cos(a)+6,cy+b[0]*Math.sin(a)-5,b[1],{s:9,c:'#555',bg:'#fff'})}
   s+='<circle cx="'+cx+'" cy="'+cy+'" r="6" fill="#fdd835" stroke="#f9a825" stroke-width="1.5"/>'+svgT(cx,cy+18,'Sonne heute',{s:9,a:'middle',c:'#f57f17',bg:'#fff'});
   s+=svgT(cx,18,'Die Sonne als Roter Riese (maßstäblich mit den Bahnen)',{s:10,b:1,a:'middle',c:'#333'})+svgT(cx-40,cy-80,'Roter Riese',{s:10,b:1,a:'middle',c:'#c0392b'});
   s+=svgT(430,18,'Erde und Weißer Zwerg',{s:10,b:1,a:'middle',c:'#333'});
   s+='<circle cx="380" cy="120" r="34" fill="#64b5f6"/>'+'<circle cx="370" cy="112" r="12" fill="#81c784"/>'+'<circle cx="392" cy="130" r="8" fill="#81c784"/>'+svgT(380,170,'Erde, 12 700 km',{s:9.5,a:'middle',c:'#1f4e9e'});
   s+='<circle cx="480" cy="120" r="32" fill="#f5f5f5" stroke="#90a4ae" stroke-width="2"/>'+svgT(480,170,'Weißer Zwerg',{s:9.5,a:'middle',c:'#555'})+svgT(480,184,'eine Sonnenmasse auf Erdgröße',{s:9,a:'middle',c:'#777'})+svgT(480,198,'1 Teelöffel ≈ 1 Tonne',{s:9,a:'middle',c:'#777'});
   return s}},
 'ph-sternleben':{alt:'Ablaufdiagramm des Lebenswegs der Sterne: Gaswolke, Protostern, Hauptreihenstern, dann zwei Wege. Oben für Sterne bis acht Sonnenmassen: Roter Riese, Planetarischer Nebel, Weißer Zwerg. Unten für schwerere Sterne: Roter Überriese, Supernova, dann Neutronenstern oder Schwarzes Loch.',w:560,h:268,mw:560,
  unter:'Lebensweg der Sterne. Nur die Masse entscheidet, wie ein Stern endet.',
  svg(){let s='';const pf=(x1,y1,x2,y2)=>{const a=Math.atan2(y2-y1,x2-x1);return svgL(x1,y1,x2,y2,'#777',1.5)+svgP([[x2,y2],[x2-9*Math.cos(a-0.4),y2-9*Math.sin(a-0.4)],[x2-9*Math.cos(a+0.4),y2-9*Math.sin(a+0.4)]],'#777')};
   const kn=(x,y,r,fill,t1,t2,stroke)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+fill+'"'+(stroke?' stroke="'+stroke+'" stroke-width="1.5"':'')+'/>'+svgT(x,y+r+13,t1,{s:9.5,b:1,a:'middle',c:'#333'})+(t2?svgT(x,y+r+25,t2,{s:8.5,a:'middle',c:'#777'}):'');
   const Y=131;
   s+='<ellipse cx="45" cy="'+Y+'" rx="30" ry="18" fill="#cfd8dc"/><ellipse cx="60" cy="'+(Y-10)+'" rx="22" ry="14" fill="#b0bec5"/>'+svgT(50,Y+33,'Gaswolke',{s:9.5,b:1,a:'middle',c:'#333'})+svgT(50,Y+45,'H und He',{s:8.5,a:'middle',c:'#777'});
   s+=pf(85,Y,105,Y)+kn(122,Y,11,'#ffab91','Protostern','schrumpft')+pf(140,Y,162,Y)+kn(185,Y,14,'#fdd835','Hauptreihe','H → He','#f9a825');
   s+=pf(198,Y-12,246,62)+svgT(214,86,'bis 8 M☉',{s:9,b:1,a:'end',c:'#1f4e9e'});
   s+=kn(274,52,24,'#e5512d','Roter Riese','')+pf(302,52,330,52)+'<circle cx="358" cy="52" r="22" fill="none" stroke="#7e57c2" stroke-width="5" opacity="0.5"/><circle cx="358" cy="52" r="4" fill="#fff" stroke="#90a4ae" stroke-width="1.5"/>'+svgT(358,89,'Planetarischer Nebel',{s:9.5,b:1,a:'middle',c:'#333'})+pf(385,52,413,52)+kn(432,52,7,'#f5f5f5','Weißer Zwerg','kühlt aus','#90a4ae');
   s+=pf(198,Y+12,246,200)+svgT(206,192,'über 8 M☉',{s:9,b:1,a:'end',c:'#c0392b'});
   s+=kn(278,207,30,'#c0392b','Roter Überriese','Fusion bis Eisen')+pf(312,207,338,207);
   s+=svgP([[364,182],[371,198],[389,197],[375,208],[381,226],[364,216],[347,226],[353,208],[339,197],[357,198]],'#ffb300','#f57f17',1)+svgT(364,247,'Supernova',{s:9.5,b:1,a:'middle',c:'#333'});
   s+=pf(392,197,424,173)+kn(436,166,6,'#90a4ae','','','#546e7a')+svgT(450,164,'Neutronenstern (20 km)',{s:9,b:1,c:'#333'})+pf(392,217,424,236)+'<circle cx="446" cy="240" r="9" fill="#111"/><circle cx="446" cy="240" r="13" fill="none" stroke="#ff9800" stroke-width="2" opacity="0.7"/>'+svgT(466,244,'Schwarzes Loch',{s:9,b:1,c:'#333'});
   s+=svgT(450,176,'Restkern bis 3 M☉',{s:8.5,c:'#777'})+svgT(466,257,'Restkern über 3 M☉',{s:8.5,c:'#777'});
   return s}},
 'ph-zwiebel':{alt:'Querschnitt eines massereichen Sterns kurz vor der Supernova: konzentrische Schalen wie bei einer Zwiebel. Außen Wasserstoff, dann Helium, Kohlenstoff, Sauerstoff, Neon, Silizium und im Zentrum Eisen.',w:560,h:242,mw:480,
  unter:'Schalenbrennen in einem massereichen Stern: In jeder Schale fusioniert ein anderes Element, im Zentrum sammelt sich Eisen. Mehr Energie ist aus Eisen nicht herauszuholen.',
  svg(){let s='';const cx=130,cy=115;const sch=[[105,'#bbdefb','H → He'],[88,'#c8e6c9','He → C, O'],[72,'#fff9c4','C → Ne, Mg'],[57,'#ffe0b2','O → Si, S'],[43,'#ffccbc','Ne → O, Mg'],[30,'#ef9a9a','Si → Fe'],[16,'#616161','Fe']];
   for(const q of sch)s+='<circle cx="'+cx+'" cy="'+cy+'" r="'+q[0]+'" fill="'+q[1]+'" stroke="#999" stroke-width="0.8"/>';
   s+=svgT(cx,cy+4,'Fe',{s:10,b:1,a:'middle',c:'#fff'});
   const lab=[[105,'Wasserstoff → Helium (10 Mio. K)'],[88,'Helium → Kohlenstoff, Sauerstoff (100 Mio. K)'],[72,'Kohlenstoff → Neon, Magnesium'],[57,'Sauerstoff → Silizium, Schwefel'],[43,'Neon → Sauerstoff, Magnesium'],[30,'Silizium → Eisen (3 Mrd. K)'],[16,'Eisenkern: keine Fusion mehr']];
   lab.forEach((q,i)=>{const r=q[0]-(i<6?(q[0]-sch[i+1][0])/2:0),y=cy-r*0.0+0;const ly=28+i*26;s+=svgL(cx+r*0.7,cy-r*0.7,cx+120+(i*0),ly,'#999',0.8)+svgL(cx+120,ly,cx+130,ly,'#999',0.8)+svgT(cx+134,ly+3,q[1],{s:9.5,c:'#333'})});
   s+=svgT(cx,cy+105+16,'nicht maßstäblich: der Eisenkern ist winzig, die Hülle riesig',{s:8.5,a:'middle',c:'#777'});
   return s}},
 /* ---------- Kräfte (31.12.2026) ---------- */
 'ph-puck':{alt:'Puck auf dem Eis, Lage nach jeder Sekunde. Oben mit Reibung: Die Abstände werden immer kleiner, ein roter Pfeil zeigt gegen die Bewegung. Unten ohne Reibung: Die Abstände bleiben gleich.',w:400,h:190,mw:500,dneben:true,unter:'Lage des Pucks nach jeder Sekunde.',svg(){const z=(y,t,L,rb)=>{let s=phRe(0,y,400,42,'#d4e6f1')+svgT(10,y-8,t,{s:15.5,b:1});L.forEach((m,i)=>{const x=26+m*3.4;s+=`<ellipse cx="${f1(x)}" cy="${y+22}" rx="11" ry="6" fill="#1b2631" fill-opacity="${i===L.length-1?1:.35}"/>`});if(rb)L.slice(0,-1).forEach((m,i)=>{if(i%2===0)s+=phPf(26+m*3.4-12,y+22,26+m*3.4-34,y+22,'#c0392b',3)});return s};return z(28,'mit Reibung: wird langsamer',[8,32,52,68,80,88,92],1)+z(118,'ohne Reibung: gleitet ewig weiter',[0,17,34,51,68,85,102],0)}},
 'ph-bim':{alt:'Eine Straßenbahn fährt an: links 18 km/h, nach 10 Sekunden 54 km/h. Die Antriebskraft F zeigt nach vorne.',w:400,h:112,mw:480,dneben:true,svg(){const z=(x,o)=>`<g opacity="${o}">`+phRe(x,34,96,34,'#c0392b',' rx="6"')+phRe(x,44,96,12,'#fdfefe')+[0,1,2,3].map(i=>phRe(x+7+i*22,40,16,13,'#aed6f1',' rx="2"')).join('')+[16,34,62,80].map(a=>`<circle cx="${x+a}" cy="70" r="5" fill="#222"/>`).join('')+svgL(x+40,34,x+50,22,'#555',2)+svgL(x+50,22,x+60,34,'#555',2)+'</g>';return phRe(0,75,400,8,'#aab7b8')+z(20,.55)+z(220,1)+phPf(318,52,380,52,'#1e8449',5.5)+svgT(346,40,'F',{s:18,b:1,a:'middle',c:'#1e8449'})+svgT(68,104,'18 km/h',{s:15.5,b:1,a:'middle',c:'#1f4e9e'})+svgT(268,104,'54 km/h',{s:15.5,b:1,a:'middle',c:'#1f4e9e'})+svgT(168,104,'10 s später',{s:14.5,a:'middle'})}},
 'ph-mb-wechsel':{alt:'Körper A und Körper B: An jedem greift ein gleich langer Kraftpfeil an, die Pfeile zeigen in entgegengesetzte Richtungen.',w:240,h:92,mw:330,svg:()=>`<circle cx="92" cy="42" r="21" fill="#d6e4f5" stroke="#1f4e9e" stroke-width="2"/><circle cx="148" cy="42" r="21" fill="#e8daef" stroke="#6c3483" stroke-width="2"/>`+svgT(92,48,'A',{s:18,b:1,a:'middle'})+svgT(148,48,'B',{s:18,b:1,a:'middle'})+phPf(70,42,12,42,'#c0392b',4.4)+phPf(170,42,228,42,'#c0392b',4.4)+svgT(40,31,'F',{s:17,b:1,a:'middle',c:'#c0392b'})+svgT(200,31,'F',{s:17,b:1,a:'middle',c:'#c0392b'})+svgT(120,84,'gleich groß, zwei Körper',{s:14,a:'middle'})},
 'ph-waage':{alt:'Zwei Aufbauten mit einer Federwaage. Links hängt an beiden Seiten über je eine Rolle 1 kg. Rechts ist die Waage auf einer Seite an der Wand befestigt, auf der anderen Seite hängt 1 kg. Die Anzeige ist ein Fragezeichen.',w:480,h:176,mw:560,dneben:true,svg(){const wg=(x,y)=>phRe(x,y-10,74,20,'#fdebd0',' stroke="#a04000" stroke-width="1.6" rx="5"')+svgT(x+37,y+6,'? N',{s:15,b:1,a:'middle',c:'#a04000'}),ro=(x,y)=>`<circle cx="${x}" cy="${y}" r="12" fill="#e5e8e8" stroke="#555" stroke-width="2"/><circle cx="${x}" cy="${y}" r="2.4" fill="#555"/>`,g=(x,y)=>phRe(x-16,y,32,28,'#5d6d7e',' rx="3"')+svgT(x,y+19,'1 kg',{s:13.5,b:1,a:'middle',c:'#fff'});return phRe(24,72,186,9,'#a1887f')+phRe(306,72,130,9,'#a1887f')+svgL(24,48,80,48,'#333',2)+svgL(154,48,210,48,'#333',2)+wg(80,48)+ro(24,60)+ro(210,60)+svgL(12,60,12,112,'#333',2)+svgL(222,60,222,112,'#333',2)+g(18,112)+g(216,112)+phRe(290,20,12,62,'#909497')+svgL(302,48,328,48,'#333',2)+wg(328,48)+svgL(402,48,436,48,'#333',2)+ro(436,60)+svgL(448,60,448,112,'#333',2)+g(448,112)+svgT(117,166,'links und rechts je 1 kg',{s:14.5,b:1,a:'middle'})+svgT(352,166,'Wand und 1 kg',{s:14.5,b:1,a:'middle'})}},
 'ph-scooter-kraft':{alt:'Drei Bilder von Mia am E-Scooter. Anfahren: Der grüne Antriebspfeil ist länger als der rote Widerstandspfeil. Gleichmäßig: beide gleich lang. Ausrollen: nur der rote Pfeil.',w:480,h:158,mw:560,dneben:true,unter:'Grün: Antrieb, rot: Luftwiderstand und Reibung.',svg(){const z=(x,t,a,r,u)=>{let s=phRe(x,0,154,158,'#eaf2f8')+phRe(x,104,154,10,'#aab7b8')+svgT(x+77,20,t,{s:15,b:1,a:'middle'})+lfScooter(x+77,90,1,0);if(a)s+=phPf(x+92,76,x+92+a,76,'#1e8449',4.6);if(r)s+=phPf(x+62,76,x+62-r,76,'#c0392b',4.6);return s+svgT(x+77,140,u,{s:14.5,b:1,a:'middle',c:'#1f4e9e'})};return z(0,'1. Anfahren',52,18,'wird schneller')+z(163,'2. Volle Fahrt',46,46,'bleibt gleich schnell')+z(326,'3. Ausrollen',0,46,'wird langsamer')}},
 'ph-gewicht':{alt:'Dieselbe Astronautin auf der Erde und auf dem Mond. Die Masse ist beide Male 70 kg. Der Pfeil der Gewichtskraft ist auf der Erde sechsmal so lang wie auf dem Mond.',w:400,h:196,mw:500,dneben:true,svg(){const z=(x,b,bo,t,F,l,c)=>phRe(x,0,196,196,b)+phRe(x,118,196,78,bo)+svgT(x+98,22,t,{s:16,b:1,a:'middle',c})+phTomS(x+98,118,1.25,{hemd:'#f4f6f7',haar:'#6e2c00'})+phPf(x+98,82,x+98,82+l,'#1e8449',5)+svgT(x+112,170,'F_G = '+F,{s:16,b:1,c:'#145a32'})+svgT(x+16,76,'70 kg',{s:16,b:1,c});return z(0,'#d6eaf8','#a9dfbf','Erde','700 N',96,'#1b2631')+z(204,'#5d6d7e','#ccd1d1','Mond','112 N',18,'#fff')}},
 'ph-mb-feder':{alt:'Kraft-Dehnungs-Diagramm: eine Gerade durch den Ursprung, die Steigung ist die Federkonstante k',w:170,h:140,mw:172,svg:()=>phMb('x','F','#1e8449')+`<path d="M50 98 L116 98 L116 43 Z" fill="#7d3c98" fill-opacity=".14"/>`+svgL(50,98,116,98,'#6c3483',2.2)+svgL(116,98,116,43,'#6c3483',2.2)+svgL(26,118,146,18,'#1e8449',3.2)+svgT(38,40,'Steigung k',{s:14,b:1,c:'#6c3483'})},
 'ph-gabel':{alt:'Federgabel in zwei Bildern: Mit 300 N Belastung sinkt sie 3 cm ein, mit 1000 N ist die Einsinktiefe gesucht.',w:380,h:170,mw:480,dneben:true,svg(){const z=(x,F,e,t)=>{const y0=40+e*3.4,yu=128;let d=`M${x} ${y0+14}`;for(let i=0;i<12;i++)d+=` L${x+(i%2?-13:13)} ${f1(y0+18+(yu-y0-26)*(i+.5)/12)}`;d+=` L${x} ${yu-4}`;return phRe(x-20,y0,40,14,'#566573',' rx="3"')+`<path d="${d}" fill="none" stroke="#566573" stroke-width="3" stroke-linejoin="round"/><circle cx="${x}" cy="${yu+12}" r="16" fill="none" stroke="#222" stroke-width="5"/>`+phPf(x,y0-34,x,y0-2,'#1e8449',5)+svgT(x+12,y0-16,F,{s:16,b:1,c:'#1e8449'})+svgL(x-60,40,x-24,40,'#a04000',1.6,'4 4')+svgL(x-60,y0,x-24,y0,'#a04000',1.6)+maszPf(x-44,40,x-44,y0,'#a04000',{w:2,k:e>5?10:5})+svgT(x-66,40+e*1.7+6,t,{s:16,b:1,a:'end',c:'#a04000'})};return z(128,'300 N',3,'3 cm')+z(300,'1000 N',10,'x = ?')}},
 'ph-kiste':{alt:'Tom zieht eine Kiste mit 50 kg nach rechts. Eingezeichnet sind Zugkraft nach rechts, Reibungskraft nach links, Gewichtskraft nach unten und Normalkraft nach oben.',w:400,h:196,mw:500,dneben:true,svg(){const X=150,Y=134;return phRe(0,Y,400,10,'#a1887f')+phRe(X-38,Y-56,76,56,'#c49a6c',' stroke="#6e4b2a" stroke-width="2" rx="3"')+svgT(X,Y-32,'50 kg',{s:15,b:1,a:'middle'})+svgL(X+38,Y-24,X+150,Y-34,'#555',2)+phTomS(X+168,Y,1.15,{arme:[[-16,2],[-14,6]]})+phPf(X+40,Y-12,X+106,Y-12,'#1e8449',5)+svgT(X+74,Y-46,'F_Zug',{s:16,b:1,a:'middle',c:'#1e8449'})+phPf(X-40,Y-12,X-106,Y-12,'#c0392b',5)+svgT(X-76,Y-24,'F_R',{s:16,b:1,a:'middle',c:'#c0392b'})+phPf(X-14,Y,X-14,Y+58,'#1e8449',5)+svgT(X-22,Y+48,'F_G',{s:16,b:1,a:'end',c:'#1e8449'})+phPf(X+14,Y-56,X+14,Y-114,'#7d3c98',5)+svgT(X+24,Y-92,'F_N',{s:16,b:1,c:'#7d3c98'})}},
 'ph-mb-hebel':{alt:'Balken auf einer Stütze. Links die Kraft F₁ im Abstand r₁ vom Drehpunkt, rechts die Kraft F₂ im Abstand r₂.',w:260,h:128,mw:330,svg:()=>phRe(14,52,232,8,'#ffb300')+svgP([[106,60],[92,86],[120,86]],'#8d6e63')+phPf(28,8,28,50,'#1e8449',4.6)+phPf(190,18,190,50,'#1e8449',4.6)+svgT(38,28,'F₁',{s:17,b:1,c:'#1e8449'})+svgT(200,34,'F₂',{s:17,b:1,c:'#1e8449'})+svgL(28,62,28,112,'#a04000',1.4,'4 4')+svgL(106,86,106,112,'#a04000',1.4,'4 4')+svgL(190,62,190,112,'#a04000',1.4,'4 4')+maszPf(28,104,106,104,'#a04000')+maszPf(106,104,190,104,'#a04000')+svgT(67,122,'r₁',{s:16,b:1,a:'middle',c:'#a04000'})+svgT(148,122,'r₂',{s:16,b:1,a:'middle',c:'#a04000'})},
 /* ---------- Impuls und Drehbewegungen (31.12.2026) ---------- */
 'ph-bodycheck':{alt:'Zwei Eishockeyspieler fahren aufeinander zu. Spieler A mit 100 kg und 18 km/h, Spieler B mit 70 kg und 36 km/h.',w:400,h:140,mw:500,dneben:true,svg:()=>phRe(0,0,400,140,'#eaf2f8')+phRe(0,98,400,42,'#d4e6f1')+phTomS(80,98,1.4,{hemd:'#c0392b',haar:'#922b21',arme:[[14,8],[12,14]]})+`<g transform="translate(620 0) scale(-1 1)">${phTomS(310,98,1.1,{hemd:'#1e8449',haar:'#145a32',arme:[[14,8],[12,14]]})}</g>`+phPf(112,60,148,60,'#1f4e9e',5)+phPf(292,62,220,62,'#1f4e9e',5)+svgT(138,44,'18 km/h',{s:15.5,b:1,a:'middle',c:'#1f4e9e'})+svgT(256,50,'36 km/h',{s:15.5,b:1,a:'middle',c:'#1f4e9e'})+svgT(80,124,'A: 100 kg',{s:16,b:1,a:'middle'})+svgT(310,124,'B: 70 kg',{s:16,b:1,a:'middle'})},
 'ph-skate':{alt:'Mia steht am Skateboard und wirft einen Medizinball nach rechts. Der Ball fliegt mit 4 m/s nach rechts, Mia rollt langsam nach links.',w:400,h:140,mw:500,dneben:true,svg:()=>phRe(0,112,400,8,'#aab7b8')+phRe(128,98,64,6,'#ba4a00',' rx="3"')+`<circle cx="140" cy="108" r="5" fill="#222"/><circle cx="180" cy="108" r="5" fill="#222"/>`+phTomS(160,98,1.25,{hemd:'#8e44ad',haar:'#6e2c00',arme:[[18,-4],[17,2]]})+`<circle cx="248" cy="52" r="15" fill="#a04000"/>`+phPf(268,52,352,52,'#1f4e9e',5)+svgT(310,40,'4 m/s',{s:16,b:1,a:'middle',c:'#1f4e9e'})+phPf(140,60,108,60,'#1f4e9e',5)+svgT(98,66,'v = ?',{s:16,b:1,a:'end',c:'#1f4e9e'})+svgT(248,92,'3 kg',{s:16,b:1,a:'middle'})+svgT(114,136,'Mia und Board: 60 kg',{s:15.5,b:1})},
 'ph-gueter':{alt:'Oben: Ein beladener Güterwagen mit 30 t rollt mit 2 m/s auf einen leeren, stehenden Wagen mit 10 t zu. Unten: Beide rollen gekuppelt weiter, die Geschwindigkeit ist gesucht.',w:400,h:178,mw:500,dneben:true,svg(){const wg=(x,y,v,t)=>phRe(x,y-34,92,26,v?'#a04000':'#f2e3d5',' stroke="#6e2c00" stroke-width="2"')+(v?`<path d="M${x+4} ${y-34} q20 -22 42 -12 q22 -14 42 12z" fill="#5d4037"/>`:'')+[18,74].map(a=>`<circle cx="${x+a}" cy="${y-4}" r="6" fill="#222"/>`).join('')+svgT(x+46,y-15,t,{s:16,b:1,a:'middle',c:v?'#fff':'#333'}),gl=y=>svgL(0,y+3,400,y+3,'#555',2.6);return svgT(8,18,'vorher',{s:15,b:1})+gl(76)+wg(40,76,1,'30 t')+wg(262,76,0,'10 t')+phPf(140,54,192,54,'#1f4e9e',5)+svgT(164,42,'2 m/s',{s:16,b:1,a:'middle',c:'#1f4e9e'})+svgT(308,96,'steht',{s:14.5,b:1,a:'middle',c:'#1f4e9e'})+svgT(8,116,'nachher',{s:15,b:1})+gl(170)+wg(110,170,1,'30 t')+wg(208,170,0,'10 t')+svgL(202,157,208,157,'#222',4)+phPf(306,148,344,148,'#1f4e9e',5)+svgT(326,136,'v′ = ?',{s:16,b:1,a:'middle',c:'#1f4e9e'})}},
 'ph-kraftstoss':{alt:'Zwei Rechtecke im Kraft-Zeit-Diagramm mit gleicher Fläche. Ohne Airbag: große Kraft, kurze Zeit. Mit Airbag: kleine Kraft, lange Zeit.',w:330,h:176,mw:430,dneben:true,svg:()=>phPf(30,146,30,10,'#222',1.8)+phPf(26,146,322,146,'#222',1.8)+svgT(38,20,'Kraft F',{s:15,b:1,c:'#1e8449'})+svgT(320,166,'Zeit t',{s:15,b:1,a:'end'})+phRe(30,34,36,112,'#c0392b',' fill-opacity=".5" stroke="#922b21" stroke-width="2"')+phRe(110,126,201,20,'#1e8449',' fill-opacity=".45" stroke="#145a32" stroke-width="2"')+svgT(74,62,'ohne Airbag:',{s:14.5,b:1,c:'#922b21'})+svgT(74,80,'kurz und heftig',{s:14.5,c:'#922b21'})+svgT(212,102,'mit Airbag:',{s:14.5,b:1,a:'middle',c:'#145a32'})+svgT(212,118,'lang und sanft',{s:14.5,a:'middle',c:'#145a32'})+svgT(110,166,'gleiche Fläche Δp',{s:14.5,b:1})},
 'ph-mb-kreis':{alt:'Kreisbahn mit Radius r. Die Geschwindigkeit v zeigt entlang der Tangente, die Zentripetalkraft F_Z zur Mitte.',w:240,h:140,mw:270,svg:()=>`<circle cx="104" cy="82" r="50" fill="none" stroke="#aab7b8" stroke-width="2.4"/><circle cx="104" cy="82" r="3" fill="#222"/>`+svgL(104,82,69,117,'#a04000',1.8,'4 4')+svgT(80,98,'r',{s:16,b:1,a:'end',c:'#a04000'})+phPf(104,32,176,32,'#1f4e9e',4.4)+phPf(104,32,104,68,'#1e8449',4.4)+`<circle cx="104" cy="32" r="7" fill="#1b2631"/>`+svgT(162,23,'v',{s:17,b:1,a:'middle',c:'#1f4e9e'})+svgT(112,64,'F_Z',{s:16,b:1,c:'#1e8449'})},
 'ph-headspin':{alt:'Breakdancerin beim Headspin in zwei Bildern. Links Beine weit gegrätscht: J groß, ω klein. Rechts Beine zusammen: J klein, ω groß.',w:380,h:186,mw:480,dneben:true,svg(){const z=(x,b,t1,t2,n)=>{let s=phRe(x,0,184,186,'#f4ecf7')+svgL(x+92,8,x+92,136,'#aab7b8',1.6,'5 4')+`<circle cx="${x+92}" cy="122" r="10" fill="#fdebd0" stroke="#1b2631" stroke-width="2"/><path d="M${x+80} 126 q12 14 24 0z" fill="#6e2c00"/>`+svgL(x+92,112,x+92,76,'#8e44ad',11)+svgL(x+92,104,x+66,132,'#1b2631',3.4)+svgL(x+92,104,x+118,132,'#1b2631',3.4)+svgL(x+92,74,x+92-b,74-(b>20?20:54),'#1b2631',4.4)+svgL(x+92,74,x+92+b,74-(b>20?20:54),'#1b2631',4.4);s+=`<path d="M${x+64} 40 a30 9 0 1 0 56 0" fill="none" stroke="#1f4e9e" stroke-width="${n}"/>`;return s+svgT(x+92,154,t1,{s:15,b:1,a:'middle',c:'#5b2c6f'})+svgT(x+92,174,t2,{s:15,b:1,a:'middle',c:'#1f4e9e'})};return z(0,64,'J groß','ω klein',1.6)+z(196,7,'J klein','ω groß',4)}},
