 /* Physik Oberstufe (patch500) */
 /* Bilder für die Physik-Lernpfade Modul 1 und 2 (30.12.2026). Hilfen: svgL, svgT, svgP, f1. */
 'ph-vektor':{alt:'Zwei Pfeile: Ein Vektor hat Betrag und Richtung, dargestellt als Pfeil; ein Skalar ist nur eine Zahl mit Einheit.',w:560,h:200,mw:420,
  unter:'Ein Vektor (Pfeil) hat Betrag und Richtung. Ein Skalar ist nur eine Zahl mit Einheit.',
  svg(){let s='';s+=svgT(20,30,'Vektor: Betrag und Richtung',{s:16,b:1});
   const pf=(x1,y1,x2,y2,c)=>{const a=Math.atan2(y2-y1,x2-x1),k=12;return svgL(x1,y1,x2-Math.cos(a)*6,y2-Math.sin(a)*6,c,3.5)+svgP([[x2,y2],[x2-k*Math.cos(a-.45),y2-k*Math.sin(a-.45)],[x2-k*Math.cos(a+.45),y2-k*Math.sin(a+.45)]],c)};
   s+=pf(40,120,200,120,'#1f4e9e')+svgT(120,108,'v = 20 m/s nach rechts',{s:13,a:'middle',c:'#1f4e9e'});
   s+=pf(40,170,150,100,'#c0392b')+svgT(160,96,'F = 30 N schräg nach oben',{s:13,c:'#c0392b'});
   s+=svgL(300,50,300,185,'#999',1,'4 4');
   s+=svgT(320,30,'Skalar: nur eine Zahl',{s:16,b:1});
   [['m = 70 kg',80],['t = 12 s',110],['E = 500 J',140],['T = 20 °C',170]].forEach(([t,y])=>s+=svgT(330,y,t,{s:15}));
   return s}},
 'ph-kraftaddition':{alt:'Links: Zwei Seile ziehen schräg an einem Schlitten, die Kräfte werden als Pfeile zu einem Parallelogramm ergänzt, die Diagonale ist die resultierende Kraft. Rechts: Kräfte in gleiche Richtung addieren sich, entgegengesetzte Kräfte subtrahieren sich.',w:560,h:210,mw:460,
  unter:'Kräfte addieren: Zwei schräge Kräfte ergeben als Diagonale des Parallelogramms die resultierende Kraft (links). Gleiche Richtung: addieren; Gegenrichtung: subtrahieren (rechts).',
  svg(){let s='';const pf=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),k=11;return svgL(x1,y1,x2-Math.cos(a)*6,y2-Math.sin(a)*6,c,w||3)+svgP([[x2,y2],[x2-k*Math.cos(a-.45),y2-k*Math.sin(a-.45)],[x2-k*Math.cos(a+.45),y2-k*Math.sin(a+.45)]],c)};
   s+=svgT(20,26,'Zwei Kräfte schräg: Parallelogramm',{s:14,b:1});
   s+='<rect x="52" y="96" width="36" height="22" rx="4" fill="#8d6e63"/>';
   s+=pf(70,107,190,57,'#1f4e9e')+svgT(118,66,'F₁',{s:14,c:'#1f4e9e',b:1});
   s+=pf(70,107,190,157,'#1f4e9e')+svgT(118,160,'F₂',{s:14,c:'#1f4e9e',b:1});
   s+=svgL(190,57,310,107,'#999',1,'5 4')+svgL(190,157,310,107,'#999',1,'5 4');
   s+=pf(70,107,310,107,'#c0392b',3.5)+svgT(250,96,'F = F₁ + F₂',{s:14,c:'#c0392b',b:1});
   s+=svgT(20,195,'Die Diagonale ist die resultierende Kraft.',{s:12,c:'#555'});
   s+=svgL(350,20,350,200,'#ddd',1);
   s+=svgT(370,26,'Gleiche Richtung',{s:14,b:1});s+=pf(380,52,440,52,'#1f4e9e')+pf(380,66,470,66,'#1f4e9e')+pf(380,86,530,86,'#c0392b',3.5);
   s+=svgT(448,56,'3 N',{s:12,c:'#1f4e9e'})+svgT(478,70,'4,5 N',{s:12,c:'#1f4e9e'})+svgT(455,104,'7,5 N',{s:12,c:'#c0392b',b:1});
   s+=svgT(370,132,'Gegenrichtung',{s:14,b:1});s+=pf(440,152,500,152,'#1f4e9e')+pf(440,166,400,166,'#1f4e9e')+pf(440,186,460,186,'#c0392b',3.5);
   s+=svgT(508,156,'3 N',{s:12,c:'#1f4e9e'})+svgT(372,170,'2 N',{s:12,c:'#1f4e9e'})+svgT(468,190,'1 N',{s:12,c:'#c0392b',b:1});
   return s}},
 'ph-hang':{alt:'Ein Klotz liegt auf einer schiefen Ebene. Die Gewichtskraft zeigt senkrecht nach unten und ist zerlegt in die Hangabtriebskraft entlang der Ebene und die Normalkraft senkrecht zur Ebene.',w:560,h:230,mw:440,
  unter:'Kräfte zerlegen auf der schiefen Ebene: Die Gewichtskraft F_G wird in die Hangabtriebskraft F_H (bergab) und die Normalkraft F_N (senkrecht auf die Fläche) zerlegt. Je steiler, desto größer F_H.',
  svg(){let s='';const pf=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),k=11;return svgL(x1,y1,x2-Math.cos(a)*6,y2-Math.sin(a)*6,c,w||3)+svgP([[x2,y2],[x2-k*Math.cos(a-.45),y2-k*Math.sin(a-.45)],[x2-k*Math.cos(a+.45),y2-k*Math.sin(a+.45)]],c)};
   const al=30*Math.PI/180;s+=svgP([[40,200],[440,200],[440,200-400*Math.tan(al)]],'#e0e0e0','#777',1.5);
   s+='<path d="M 70 200 A 30 30 0 0 1 66 185" fill="none" stroke="#555" stroke-width="1.2"/>'+svgT(78,194,'α = 30°',{s:12,c:'#555'});
   const cx=240,cy=200-200*Math.tan(al);const ux=Math.cos(al),uy=-Math.sin(al);
   s+=`<g transform="rotate(-30 ${cx} ${cy})"><rect x="${cx-30}" y="${cy-30}" width="60" height="30" rx="3" fill="#8d6e63"/></g>`;
   const mx=cx+15*Math.sin(al),my=cy-15*Math.cos(al);const L=110;
   s+=pf(mx,my,mx,my+L,'#c0392b',3.5)+svgT(mx+8,my+L-4,'F_G',{s:14,c:'#c0392b',b:1});
   const hx=mx+L*Math.sin(al)*ux*-1,hy=my-L*Math.sin(al)*uy*-1;
   s+=pf(mx,my,mx-L*Math.sin(al)*Math.cos(al),my+L*Math.sin(al)*Math.sin(al),'#1f4e9e')+svgT(mx-L*Math.sin(al)*Math.cos(al)-40,my+L*Math.sin(al)*Math.sin(al)+16,'F_H',{s:14,c:'#1f4e9e',b:1});
   s+=pf(mx,my,mx+L*Math.cos(al)*Math.sin(al),my+L*Math.cos(al)*Math.cos(al),'#2e7d32')+svgT(mx+L*Math.cos(al)*Math.sin(al)+6,my+L*Math.cos(al)*Math.cos(al)+14,'F_N',{s:14,c:'#2e7d32',b:1});
   s+=svgL(mx-L*Math.sin(al)*Math.cos(al),my+L*Math.sin(al)*Math.sin(al),mx,my+L,'#999',1,'4 4')+svgL(mx+L*Math.cos(al)*Math.sin(al),my+L*Math.cos(al)*Math.cos(al),mx,my+L,'#999',1,'4 4');
   s+=svgT(300,40,'F_H = F_G · sin α',{s:14,c:'#1f4e9e'})+svgT(300,62,'F_N = F_G · cos α',{s:14,c:'#2e7d32'})+svgT(300,84,'bei 30°: F_H = F_G / 2',{s:13,c:'#555'});
   return s}},
 'ph-stabhoch':{alt:'Vier Phasen des Stabhochsprungs mit den Energieformen: Anlauf (Bewegungsenergie), gebogener Stab (Spannenergie), über der Latte (Lageenergie), Landung auf der Matte (Wärme und Verformung).',w:560,h:230,mw:470,
  unter:'Energiekette beim Stabhochsprung: Bewegungsenergie aus dem Anlauf, Spannenergie im Stab, Lageenergie über der Latte, am Ende Verformung der Matte.',
  svg(){let s='';const fig=(px,py,h,col,rot)=>{const r=h*0.11;let g=`<g transform="rotate(${rot||0} ${px} ${py})">`;g+=`<circle cx="${px}" cy="${py-h+r}" r="${r}" fill="#ffe0b2" stroke="#333" stroke-width="1.2"/>`;g+=svgL(px,py-h+2*r,px,py-h*0.4,col,h*0.12)+svgL(px-h*0.14,py,px,py-h*0.4,'#333',2)+svgL(px+h*0.14,py,px,py-h*0.4,'#333',2)+svgL(px-h*0.18,py-h*0.55,px,py-h*0.75,'#333',2)+svgL(px+h*0.18,py-h*0.55,px,py-h*0.75,'#333',2);return g+'</g>'};
   s+='<rect x="0" y="190" width="560" height="40" fill="#c8e6c9"/>';
   s+=fig(60,190,60,'#1f4e9e',0)+svgT(60,215,'Anlauf',{s:12,a:'middle'})+svgT(60,30,'E_kin',{s:14,a:'middle',b:1,c:'#1f4e9e'})+svgT(60,48,'m · v²/2',{s:12,a:'middle',c:'#1f4e9e'});
   s+='<path d="M 190 190 Q 150 110 205 60" fill="none" stroke="#f9a825" stroke-width="4"/>'+fig(205,70,50,'#1f4e9e',-60)+svgT(190,215,'Stab gebogen',{s:12,a:'middle'})+svgT(190,30,'E_el',{s:14,a:'middle',b:1,c:'#f9a825'})+svgT(190,48,'k · x²/2',{s:12,a:'middle',c:'#f9a825'});
   s+=svgL(300,80,420,80,'#555',3)+svgL(300,80,300,190,'#555',2)+svgL(420,80,420,190,'#555',2)+fig(360,74,46,'#1f4e9e',90)+svgT(360,215,'über der Latte',{s:12,a:'middle'})+svgT(360,30,'E_pot',{s:14,a:'middle',b:1,c:'#c0392b'})+svgT(360,48,'m · g · h',{s:12,a:'middle',c:'#c0392b'});
   s+='<rect x="460" y="160" width="90" height="30" rx="6" fill="#90a4ae"/>'+fig(505,162,40,'#1f4e9e',90)+svgT(505,215,'Matte',{s:12,a:'middle'})+svgT(505,30,'Wärme',{s:14,a:'middle',b:1,c:'#777'})+svgT(505,48,'Verformung',{s:12,a:'middle',c:'#777'});
   s+=svgT(280,130,'Schwerpunkt beim Absprung schon rund 1 m hoch',{s:11,a:'middle',c:'#555'});
   return s}},
 'ph-wirkungsgrad':{alt:'Zwei Energieflussdiagramme: Glühlampe 60 W, davon 3 W Licht und 57 W Wärme; LED 8 W, davon 3 W Licht und 5 W Wärme.',w:560,h:220,mw:460,
  unter:'Energiefluss von Glühlampe und LED bei gleicher Lichtleistung (3 W). Die Breite der Pfeile zeigt die Leistung.',
  svg(){let s='';const fluss=(x0,y0,Pin,Plicht,name,col)=>{const k=1.6;const hin=Pin*k,hl=Plicht*k,hw=hin-hl;
    s+=svgT(x0,y0-14,name+': '+Pin+' W elektrisch',{s:14,b:1});
    s+=svgP([[x0,y0],[x0+140,y0],[x0+140,y0+hin],[x0,y0+hin]],col);
    s+=svgP([[x0+140,y0],[x0+230,y0],[x0+250,y0+hl/2],[x0+230,y0+hl],[x0+140,y0+hl]],'#f9a825');svgT;
    s+=svgT(x0+150,y0+hl/2+5,'Licht '+Plicht+' W',{s:13,b:1,c:'#222'});
    s+=svgP([[x0+140,y0+hl],[x0+140,y0+hin],[x0+170,y0+hin+40],[x0+200,y0+hin+40],[x0+200,y0+hl+(hw>20?10:0)]],'#c0392b');
    s+=svgT(x0+205,y0+hin+30,'Wärme '+(Pin-Plicht)+' W',{s:13,c:'#c0392b'});
    s+=svgT(x0+150,y0+hin+62,'η = '+Plicht+' : '+Pin+' = '+Math.round(Plicht/Pin*100)+' %',{s:13,b:1})};
   fluss(20,40,60,3,'Glühlampe','#999');fluss(300,40,8,3,'LED-Lampe','#999');
   return s}},
 'ph-fadenpendel':{alt:'Fadenpendel ausgelenkt um den Winkel Alpha. Die Gewichtskraft zeigt senkrecht nach unten und ist zerlegt in eine Komponente entlang des Fadens und die rücktreibende Kraft tangential zur Bahn zur Gleichgewichtslage hin.',w:560,h:260,mw:440,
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
   s+=svgT(20,200,'F_rück = F_G · sin α ≈ (m·g/l) · s',{s:14,c:'#2e7d32'})+svgT(20,222,'kleine Winkel: sin α ≈ s/l',{s:12,c:'#555'})+svgT(20,244,'lineares Kraftgesetz mit k = m·g/l',{s:12,c:'#555'});
   return s}},
 'ph-wellenarten':{alt:'Oben eine Transversalwelle auf einem Seil: Das Seil schwingt auf und ab, die Welle läuft nach rechts. Unten eine Longitudinalwelle in einer Spiralfeder: Verdichtungen und Verdünnungen laufen nach rechts, die Windungen schwingen hin und her.',w:560,h:230,mw:440,
  unter:'Transversalwelle (oben): Schwingung quer zur Ausbreitung. Longitudinalwelle (unten): Schwingung längs der Ausbreitung, Verdichtungen und Verdünnungen.',
  svg(){let s='';const pf=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),k=9;return svgL(x1,y1,x2-Math.cos(a)*5,y2-Math.sin(a)*5,c,w||2.5)+svgP([[x2,y2],[x2-k*Math.cos(a-.45),y2-k*Math.sin(a-.45)],[x2-k*Math.cos(a+.45),y2-k*Math.sin(a+.45)]],c)};
   let p='M';for(let i=0;i<=200;i++){const x=40+i*2.2,y=60-30*Math.sin(i/200*4*Math.PI);p+=(i?' L':'')+f1(x)+' '+f1(y)}s+='<path d="'+p+'" fill="none" stroke="#8d6e63" stroke-width="3"/>';
   s+=pf(150,60,150,30,'#2e7d32',2.5)+pf(150,60,150,90,'#2e7d32',2.5)+svgT(158,48,'Schwingung',{s:11,c:'#2e7d32'})+pf(330,100,420,100,'#1f4e9e',3)+svgT(335,116,'Ausbreitung c',{s:12,c:'#1f4e9e'});
   s+=svgL(95,30,95,60,'#999',1,'3 3')+svgL(205,30,205,60,'#999',1,'3 3')+pf(95,22,205,22,'#555',1.5)+pf(205,22,95,22,'#555',1.5)+svgT(150,16,'λ',{s:13,a:'middle'});
   s+=svgT(500,65,'transversal',{s:13,b:1,a:'end'});
   for(let i=0;i<=60;i++){const u=i/60;const xx=40+(u+0.035*Math.sin(u*4*Math.PI))*440;s+=svgL(xx,150,xx,200,'#607d8b',1.8)}
   s+=svgT(500,215,'longitudinal',{s:13,b:1,a:'end'})+pf(150,175,185,175,'#2e7d32',2.5)+pf(150,175,115,175,'#2e7d32',2.5);
   s+=svgT(95,140,'Verdichtung',{s:11,c:'#555',a:'middle'})+svgT(150,140,'Verdünnung',{s:11,c:'#555',a:'middle'})+svgT(205,140,'Verdichtung',{s:11,c:'#555',a:'middle'})+pf(330,222,420,222,'#1f4e9e',3)+svgT(425,226,'c',{s:12,c:'#1f4e9e'});
   return s}},
 'ph-rotverschiebung':{alt:'Zwei Spektren übereinander, jeweils als Farbband von violett bis rot mit dunklen Absorptionslinien. Oben die Sonne, unten eine ferne Galaxie: dasselbe Linienmuster, aber nach rechts zum Roten verschoben.',w:560,h:170,mw:440,
  unter:'Dasselbe Linienmuster (Wasserstoff, Kalzium) erscheint bei der fernen Galaxie zum roten Ende verschoben: Sie entfernt sich von uns.',
  svg(){let s='<defs><linearGradient id="phSpek" x1="0" x2="1"><stop offset="0" stop-color="#7b1fa2"/><stop offset="0.2" stop-color="#1e88e5"/><stop offset="0.4" stop-color="#43a047"/><stop offset="0.6" stop-color="#fdd835"/><stop offset="0.8" stop-color="#fb8c00"/><stop offset="1" stop-color="#c62828"/></linearGradient></defs>';
   const lin=[0.12,0.19,0.27,0.44,0.55,0.73];const band=(y,dx,name)=>{let r='<rect x="80" y="'+y+'" width="440" height="40" fill="url(#phSpek)"/>';lin.forEach(l=>{const x=80+(l+dx)*440;if(x<520)r+='<rect x="'+f1(x-1.5)+'" y="'+y+'" width="3" height="40" fill="#111"/>'});return r+svgT(8,y+26,name,{s:13,b:1})};
   s+=band(20,0,'Sonne')+band(100,0.09,'Galaxie');
   lin.slice(0,3).forEach(l=>{s+=svgL(80+l*440,60,80+(l+0.09)*440,100,'#555',1,'3 3')});
   s+=svgT(80,80,'violett',{s:11,c:'#555'})+svgT(520,80,'rot',{s:11,c:'#555',a:'end'})+svgT(300,160,'Linien zum Roten verschoben: Galaxie entfernt sich',{s:12,a:'middle',c:'#c62828'});
   return s}},
 'ph-wassermodell':{alt:'Links ein Stromkreis: Batterie, Leitungen, Lampe und Widerstand. Rechts der Wasserkreislauf dazu: Pumpe, Rohre, Wasserrad und eine Engstelle im Rohr. Pfeile zeigen die Flussrichtung.',w:560,h:220,mw:440,
  unter:'Stromkreis und Wasserkreislauf: Pumpe = Batterie, Wasserrad = Lampe, Engstelle = Widerstand. Das Wasser (die Ladung) läuft im Kreis und geht nicht verloren.',
  svg(){let s='';const pf=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),k=9;return svgL(x1,y1,x2-Math.cos(a)*5,y2-Math.sin(a)*5,c,w||2)+svgP([[x2,y2],[x2-k*Math.cos(a-.45),y2-k*Math.sin(a-.45)],[x2-k*Math.cos(a+.45),y2-k*Math.sin(a+.45)]],c)};
   /* Stromkreis */
   s+='<rect x="40" y="40" width="200" height="140" fill="none" stroke="#555" stroke-width="2"/>';
   s+='<rect x="30" y="95" width="20" height="30" fill="#fff" stroke="#fff"/>'+svgL(34,102,46,102,'#333',4)+svgL(31,118,49,118,'#333',2)+svgT(14,100,'+',{s:13,b:1})+svgT(14,124,'−',{s:13,b:1})+svgT(8,150,'Batterie',{s:11,c:'#555'});
   s+='<circle cx="140" cy="40" r="13" fill="#fff8c0" stroke="#555"/>'+svgL(131,31,149,49,'#555',1.5)+svgL(149,31,131,49,'#555',1.5)+svgT(140,20,'Lampe',{s:11,a:'middle',c:'#555'});
   s+='<rect x="225" y="85" width="30" height="50" fill="#fff" stroke="#555" stroke-width="2"/>'+svgT(262,114,'R',{s:13,b:1});
   s+=pf(80,180,120,180,'#1f4e9e',2)+pf(200,40,160,40,'#1f4e9e',2)+svgT(140,200,'Strom I',{s:11,a:'middle',c:'#1f4e9e'})+svgT(140,215,'Stromkreis',{s:13,a:'middle',b:1});
   /* Wasserkreislauf */
   s+='<rect x="320" y="40" width="200" height="140" rx="6" fill="none" stroke="#1e88e5" stroke-width="10" opacity="0.35"/>';
   s+='<circle cx="320" cy="110" r="18" fill="#fff" stroke="#555" stroke-width="2"/>'+svgT(320,114,'P',{s:13,a:'middle',b:1})+svgT(300,150,'Pumpe',{s:11,c:'#555'});
   s+='<circle cx="420" cy="40" r="16" fill="#fff" stroke="#555" stroke-width="2"/>';for(let i=0;i<6;i++){const a=i*Math.PI/3;s+=svgL(420,40,420+14*Math.cos(a),40+14*Math.sin(a),'#555',2)}s+=svgT(420,16,'Wasserrad',{s:11,a:'middle',c:'#555'});
   s+='<path d="M 512 85 L 528 85 L 523 95 L 523 125 L 528 135 L 512 135 L 517 125 L 517 95 Z" fill="#fff" stroke="#555" stroke-width="2"/>'+svgT(536,114,'Engstelle',{s:11,c:'#555'});
   s+=pf(360,180,400,180,'#1e88e5',2.5)+pf(480,40,440,40,'#1e88e5',2.5)+svgT(420,200,'Wasser',{s:11,a:'middle',c:'#1e88e5'})+svgT(420,215,'Wasserkreislauf',{s:13,a:'middle',b:1});
   return s}},
 'ph-messen':{alt:'Schaltbild: Batterie, Lampe und ein Amperemeter in Reihe im Stromkreis; ein Voltmeter ist parallel zur Lampe angeschlossen.',w:420,h:170,mw:360,
  unter:'Amperemeter (A) in Reihe: Der ganze Strom fließt hindurch. Voltmeter (V) parallel zur Lampe: Es misst die Spannung zwischen ihren Anschlüssen.',
  svg(){let s='<rect x="40" y="30" width="300" height="110" fill="none" stroke="#555" stroke-width="2"/>';
   s+='<rect x="30" y="70" width="20" height="30" fill="#fff" stroke="#fff"/>'+svgL(34,77,46,77,'#333',4)+svgL(31,93,49,93,'#333',2);
   s+='<circle cx="190" cy="30" r="13" fill="#fff8c0" stroke="#555"/>'+svgL(181,21,199,39,'#555',1.5)+svgL(199,21,181,39,'#555',1.5);
   s+='<circle cx="340" cy="85" r="15" fill="#fff" stroke="#1f4e9e" stroke-width="2"/>'+svgT(340,90,'A',{s:14,a:'middle',b:1,c:'#1f4e9e'})+svgT(362,90,'in Reihe',{s:12,c:'#1f4e9e'});
   s+=svgL(150,30,150,75,'#c0392b',1.5)+svgL(230,30,230,75,'#c0392b',1.5)+svgL(150,75,175,75,'#c0392b',1.5)+svgL(230,75,205,75,'#c0392b',1.5)+'<circle cx="190" cy="75" r="15" fill="#fff" stroke="#c0392b" stroke-width="2"/>'+svgT(190,80,'V',{s:14,a:'middle',b:1,c:'#c0392b'})+svgT(190,110,'parallel',{s:12,a:'middle',c:'#c0392b'});
   return s}},
 'ph-bahnkraft':{alt:'Ellipsenbahn mit der Sonne in einem Brennpunkt. An zwei Stellen ist die Gravitationskraft zur Sonne hin eingezeichnet und zerlegt in einen Teil entlang der Bahn und einen Teil quer zur Bahn. Beim Planeten, der sich der Sonne nähert, zeigt der Teil entlang der Bahn in Bewegungsrichtung; beim Planeten, der sich entfernt, entgegen.',w:560,h:250,mw:440,
  unter:'Kraftzerlegung auf der Bahn: Der Teil quer zur Bahn (grün) ändert die Richtung, der Teil entlang der Bahn (orange) das Tempo. Auf dem Weg zur Sonne wird der Planet schneller, auf dem Weg weg langsamer.',
  svg(){let s='';const pf=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),k=10;return svgL(x1,y1,x2-Math.cos(a)*5,y2-Math.sin(a)*5,c,w||2.5)+svgP([[x2,y2],[x2-k*Math.cos(a-.45),y2-k*Math.sin(a-.45)],[x2-k*Math.cos(a+.45),y2-k*Math.sin(a+.45)]],c)};
   const cx=280,cy=125,a=220,b=100,e=0.6,fx=cx-a*e;s+='<ellipse cx="'+cx+'" cy="'+cy+'" rx="'+a+'" ry="'+b+'" fill="none" stroke="#bbb" stroke-width="1.5"/>';
   s+='<circle cx="'+f1(fx)+'" cy="'+cy+'" r="10" fill="#fdd835"/>'+svgT(fx,cy+26,'Sonne',{s:11,a:'middle',c:'#777'});
   const pt=(th)=>[cx+a*Math.cos(th),cy-b*Math.sin(th)];const tang=(th)=>{const v=[-a*Math.sin(th),-b*Math.cos(th)];const n=Math.hypot(v[0],v[1]);return[v[0]/n,v[1]/n]};
   [[2.2,'nähert sich: wird schneller'],[-1.0,'entfernt sich: wird langsamer']].forEach(([th,lab],i)=>{const p=pt(th),tv=tang(th);const gx=fx-p[0],gy=cy-p[1],gn=Math.hypot(gx,gy);const G=70,ux=gx/gn*G,uy=gy/gn*G;const dot=ux*tv[0]+uy*tv[1];const px=tv[0]*dot,py=tv[1]*dot;
     s+='<circle cx="'+f1(p[0])+'" cy="'+f1(p[1])+'" r="7" fill="#1e88e5"/>'+pf(p[0],p[1],p[0]+tv[0]*45,p[1]+tv[1]*45,'#1e88e5',2)+pf(p[0],p[1],p[0]+ux,p[1]+uy,'#c0392b',2.5)+pf(p[0],p[1],p[0]+px,p[1]+py,'#ef6c00',3)+pf(p[0],p[1],p[0]+ux-px,p[1]+uy-py,'#2e7d32',2.5);
     s+=svgL(p[0]+px,p[1]+py,p[0]+ux,p[1]+uy,'#bbb',1,'3 3')+svgT(p[0]+(i?-10:10),p[1]+(i?-16:30),lab,{s:11,a:i?'end':'start',c:'#555'})});
   s+=svgT(20,236,'blau: v   rot: F_G   orange: entlang der Bahn   grün: quer zur Bahn',{s:11,c:'#555'});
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
 'ph-geostationaer':{alt:'Die Erde von der Seite mit Äquator und Erdachse. Ein geostationärer Satellit steht weit außerhalb über dem Äquator. Von Linz auf 48 Grad nördlicher Breite zeigt eine Sichtlinie schräg nach unten zum Satelliten, 35 Grad über dem dortigen Horizont.',w:560,h:230,mw:440,
  unter:'Geostationär geht nur über dem Äquator. Von Linz (48° Nord) aus steht der Satellit im Süden, 35° über dem Horizont (Abstand nicht maßstabsgetreu).',
  svg(){let s='';const cx=140,cy=120,R=80;s+='<circle cx="'+cx+'" cy="'+cy+'" r="'+R+'" fill="#bbdefb" stroke="#555"/>'+svgL(cx,cy-R-15,cx,cy+R+15,'#999',1,'4 4')+svgL(cx-R,cy,cx+R,cy,'#555',1.5)+svgT(cx+R+4,cy+4,'Äquator',{s:11,c:'#555'})+svgT(cx+4,cy-R-18,'Erdachse',{s:11,c:'#777'});
   const la=48*Math.PI/180;const lx=cx+R*Math.cos(la),ly=cy-R*Math.sin(la);s+='<circle cx="'+f1(lx)+'" cy="'+f1(ly)+'" r="4" fill="#c0392b"/>'+svgT(lx-8,ly-8,'Linz 48°',{s:12,b:1,a:'end',c:'#c0392b'});
   s+='<path d="M '+(cx+30)+' '+cy+' A 30 30 0 0 0 '+f1(cx+30*Math.cos(la))+' '+f1(cy-30*Math.sin(la))+'" fill="none" stroke="#c0392b" stroke-width="1"/>'+svgT(cx+34,cy-10,'48°',{s:10,c:'#c0392b'});
   const sx=500,sy=cy;s+='<rect x="'+(sx-8)+'" y="'+(sy-6)+'" width="16" height="12" fill="#555"/>'+svgL(sx-24,sy,sx-8,sy,'#1f4e9e',3)+svgL(sx+8,sy,sx+24,sy,'#1f4e9e',3)+svgT(sx,sy+26,'geostationär',{s:11,a:'middle',c:'#555'})+svgT(sx,sy+40,'35 800 km',{s:11,a:'middle',c:'#555'});
   s+=svgL(lx,ly,sx-8,sy,'#2e7d32',1.5,'5 3');const tx=-Math.sin(la),ty=-Math.cos(la);s+=svgL(lx,ly,lx+tx*70,ly+ty*70,'#999',1)+svgT(lx+tx*74,ly+ty*74,'Horizont in Linz',{s:10,c:'#777'})+svgT(lx+40,ly+2,'35°',{s:11,c:'#2e7d32'});
   s+=svgT(300,215,'Ein Kreis um die Achse auf 48° Breite hätte seinen Mittelpunkt nicht im Erdmittelpunkt: unmöglich.',{s:11,a:'middle',c:'#555'});
   return s}},
 'ph-feldbilder':{alt:'Drei Feldlinienbilder: links eine positive Punktladung mit strahlenförmig nach außen laufenden Feldlinien, in der Mitte zwei ungleich große Ladungen, von der positiven gehen acht Linien aus, bei der negativen enden vier, rechts ein Plattenkondensator mit parallelen gleich dichten Feldlinien von der positiven zur negativen Platte.',w:560,h:200,mw:440,
  unter:'Feldlinienbilder: Punktladung (strahlenförmig, nach außen dünner), zwei ungleiche Ladungen (links doppelt so viele Linien: doppelt so große Ladung), Plattenkondensator (homogen: parallel und gleich dicht).',
  svg(){let s='';const pf=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),k=7;return svgL(x1,y1,x2,y2,c,w||1.5)+svgP([[x2,y2],[x2-k*Math.cos(a-.5),y2-k*Math.sin(a-.5)],[x2-k*Math.cos(a+.5),y2-k*Math.sin(a+.5)]],c)};
   const cx=90,cy=95;for(let i=0;i<12;i++){const a=i*Math.PI/6;s+=pf(cx+12*Math.cos(a),cy+12*Math.sin(a),cx+70*Math.cos(a),cy+70*Math.sin(a),'#555',1.3)}s+='<circle cx="'+cx+'" cy="'+cy+'" r="11" fill="#c0392b"/>'+svgT(cx,cy+5,'+',{s:14,b:1,a:'middle',c:'#fff'})+svgT(cx,185,'Punktladung',{s:12,a:'middle',b:1});
   const ax=240,bx=340,yy=95;for(let i=0;i<8;i++){const a=i*Math.PI/4;const ex=ax+12*Math.cos(a),ey=yy+12*Math.sin(a);if(i===0||i===1||i===7){const t=i===0?0:(i===1?1:-1);const mx=(ax+bx)/2,my=yy+t*35;s+='<path d="M '+f1(ex)+' '+f1(ey)+' Q '+mx+' '+my+' '+(bx-10)+' '+f1(yy+t*6)+'" fill="none" stroke="#555" stroke-width="1.3"/>';s+=svgP([[bx-10,yy+t*6],[bx-17,yy+t*6-5],[bx-17,yy+t*6+5]],'#555')}else{s+=pf(ex,ey,ax+60*Math.cos(a),yy+60*Math.sin(a),'#555',1.3)}}
   s+=pf(bx+60,yy,bx+12,yy,'#555',1.3);s+='<circle cx="'+ax+'" cy="'+yy+'" r="13" fill="#c0392b"/>'+svgT(ax,yy+5,'+2',{s:12,b:1,a:'middle',c:'#fff'})+'<circle cx="'+bx+'" cy="'+yy+'" r="9" fill="#1f4e9e"/>'+svgT(bx,yy+4,'−1',{s:10,b:1,a:'middle',c:'#fff'})+svgT(290,185,'ungleiche Ladungen',{s:12,a:'middle',b:1});
   s+='<rect x="440" y="40" width="8" height="110" fill="#c0392b"/><rect x="530" y="40" width="8" height="110" fill="#1f4e9e"/>';for(let i=0;i<6;i++){const y=50+i*18;s+=pf(448,y,530,y,'#555',1.3)}s+=svgT(444,30,'+',{s:14,b:1,a:'middle'})+svgT(534,30,'−',{s:14,b:1,a:'middle'})+svgT(489,185,'homogen',{s:12,a:'middle',b:1});
   return s}},
 'ph-spitze':{alt:'Links ein geladener Metallkörper mit einer Spitze: Die Feldlinien stehen senkrecht auf der Oberfläche und drängen sich an der Spitze eng zusammen. Rechts ein Haus mit Blitzableiter unter einer Gewitterwolke; die Wolkenunterseite ist negativ, der Boden positiv geladen, die Feldlinien verdichten sich an der Spitze des Blitzableiters.',w:560,h:220,mw:440,
  unter:'Spitzenwirkung: An der Spitze sitzen die Ladungen am dichtesten und die Feldlinien liegen eng beisammen, dort ist das Feld am stärksten. Der Blitzableiter nutzt das: Der Blitz schlägt in die Spitze ein.',
  svg(){let s='';const pf=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),k=7;return svgL(x1,y1,x2,y2,c,w||1.3)+svgP([[x2,y2],[x2-k*Math.cos(a-.5),y2-k*Math.sin(a-.5)],[x2-k*Math.cos(a+.5),y2-k*Math.sin(a+.5)]],c)};
   s+='<path d="M 40 150 Q 40 60 110 60 Q 150 60 200 95 L 150 110 Q 140 150 110 150 Z" fill="#e0e0e0" stroke="#555" stroke-width="2"/>';
   for(let i=0;i<5;i++){const a=Math.PI*1.1+i*0.22;s+=pf(75+45*Math.cos(a),105+45*Math.sin(a),75+95*Math.cos(a),105+95*Math.sin(a),'#555',1.2)}
   for(let i=-3;i<=3;i++){const a=i*0.14;s+=pf(200,95,200+60*Math.cos(a),95+60*Math.sin(a),'#c0392b',1.5)}
   for(let i=0;i<9;i++){const t=i/8;const px=48+t*150,py=62+Math.sin(t*3.14)*(-6)+(t>0.6?(t-0.6)*60:0);s+=svgT(px,py+8,'+',{s:10,c:'#c0392b'})}
   s+=svgT(215,70,'Feld am stärksten',{s:11,c:'#c0392b'})+svgT(110,195,'Spitzenwirkung',{s:12,a:'middle',b:1});
   s+='<path d="M 330 50 Q 340 20 380 30 Q 400 5 440 25 Q 480 15 500 45 Q 540 45 530 70 L 340 70 Q 320 70 330 50 Z" fill="#90a4ae"/>';for(let i=0;i<7;i++)s+=svgT(350+i*28,66,'−',{s:12,b:1,c:'#1f4e9e'});
   s+='<rect x="400" y="140" width="70" height="50" fill="#ffe0b2" stroke="#555"/><polygon points="395,140 435,110 475,140" fill="#8d6e63"/>'+svgL(435,110,435,85,'#333',3)+svgL(435,110,435,140,'#333',1.5)+svgL(470,140,480,190,'#333',1.5)+svgL(330,190,560,190,'#555',2);
   for(let i=0;i<8;i++)s+=svgT(340+i*30,205,'+',{s:11,b:1,c:'#c0392b'});
   for(let i=-2;i<=2;i++){const dx=i*18;s+=svgL(435+dx*1.6,78,435+dx*0.3,86,'#555',1.2)}for(let i=0;i<4;i++){const px=350+i*22;s+=svgL(px,78,px,188,'#bbb',1)}for(let i=0;i<3;i++){const px=505+i*20;s+=svgL(px,78,px,188,'#bbb',1)}
   s+=svgT(445,100,'Blitzableiter',{s:11,c:'#555'})+svgT(445,215,'Boden durch Influenz positiv',{s:11,a:'middle',c:'#555'});
   return s}},
 'ph-stabmagnet':{alt:'Stabmagnet mit rotem Nordpol links und blauem Südpol rechts; geschlossene Feldlinien laufen außen vom Nord- zum Südpol und im Inneren zurück; kleine Kompassnadeln auf den Linien zeigen mit dem roten Ende in Feldrichtung; nahe den Polen liegen die Linien dicht.',w:560,h:250,mw:440,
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
   s+=nadel(130,cy-60,-0.35)+nadel(430,cy-60,0.35)+nadel(130,cy+60,0.35)+nadel(430,cy+60,-0.35)+nadel(cx,cy-104,0)+nadel(100,cy,-1.57);
   s+=svgT(20,235,'außen: N → S, innen: S → N; geschlossen, nie schneidend; dicht = stark',{s:11,c:'#555'});
   return s}},
 'ph-erdfeld':{alt:'Die Erde als Kugel mit einem geneigten Stabmagneten im Inneren: Der magnetische Südpol liegt nahe dem geografischen Nordpol oben, der magnetische Nordpol unten. Geschlossene Feldlinien umgeben die Erde. An der Position von Linz zeigt eine Kompassnadel nach Norden und taucht mit 64 Grad in den Boden; rechts die Begriffe Deklination und Inklination.',w:560,h:300,mw:440,
  unter:'Erdmagnetfeld: im Norden liegt ein magnetischer Südpol. Deklination: Abweichung der Kompassrichtung von geografisch Nord. Inklination: Neigung der Feldlinien gegen den Boden (Linz etwa 64°).',
  svg(){let s='';const cx=170,cy=150,R=105,ti=-11;
   for(let k=1;k<=3;k++){const rx=R*0.35+k*22,ry=R+k*28;s+='<ellipse cx="'+(cx-rx)+'" cy="'+cy+'" rx="'+rx+'" ry="'+ry+'" fill="none" stroke="#9e9e9e" stroke-width="1.2" transform="rotate('+ti+' '+cx+' '+cy+')"/>';
    s+='<ellipse cx="'+(cx+rx)+'" cy="'+cy+'" rx="'+rx+'" ry="'+ry+'" fill="none" stroke="#9e9e9e" stroke-width="1.2" transform="rotate('+ti+' '+cx+' '+cy+')"/>'}
   s+='<circle cx="'+cx+'" cy="'+cy+'" r="'+R+'" fill="#e3f2fd" stroke="#1f4e9e" stroke-width="2"/>';
   s+='<g transform="rotate('+ti+' '+cx+' '+cy+')"><rect x="'+(cx-14)+'" y="'+(cy-70)+'" width="28" height="70" fill="#1f4e9e"/><rect x="'+(cx-14)+'" y="'+cy+'" width="28" height="70" fill="#c0392b"/>'+svgT(cx,cy-38,'S',{s:16,b:1,a:'middle',c:'#fff'})+svgT(cx,cy+46,'N',{s:16,b:1,a:'middle',c:'#fff'})+'</g>';
   s+=svgL(cx,cy-R-28,cx,cy+R+28,'#555',1,'5 4')+svgT(cx,cy-R-34,'geografischer Nordpol',{s:11,a:'middle',c:'#555'})+svgT(cx,cy+R+44,'geografischer Südpol',{s:11,a:'middle',c:'#555'});
   s+=svgT(cx+22,cy-74,'magn. Südpol',{s:10,c:'#1f4e9e'})+svgT(cx+22,cy+84,'magn. Nordpol',{s:10,c:'#c0392b'});
   const la=-48*Math.PI/180;const lx=cx+R*Math.cos(la),ly=cy+R*Math.sin(la);
   const a=la+Math.PI/2-64*Math.PI/180;s+='<circle cx="'+lx+'" cy="'+ly+'" r="4" fill="#2e7d32"/>'+svgL(lx,ly,lx-22*Math.cos(a),ly-22*Math.sin(a),'#c0392b',3)+svgL(lx,ly,lx+14*Math.cos(a),ly+14*Math.sin(a),'#1f4e9e',3)+svgT(lx+10,ly-10,'Linz: 64° in den Boden',{s:10,c:'#2e7d32'});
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
   s+=svgT(330,50,'U',{s:16,b:1,c:'#c0392b'})+svgT(352,50,'rsache: Strom (+ nach −) bzw. Bewegung',{s:12})+svgT(352,68,'einer positiven Ladung',{s:12});
   s+=svgT(330,104,'V',{s:16,b:1,c:'#1f4e9e'})+svgT(352,104,'ermittlung: Magnetfeld B (N nach S)',{s:12});
   s+=svgT(330,158,'W',{s:16,b:1,c:'#2e7d32'})+svgT(356,158,'irkung: Kraft F, senkrecht auf beide',{s:12})+svgT(356,176,'(Elektronen: Kraft umgekehrt oder linke Hand)',{s:11,c:'#555'});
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
   s+=svgL(x0,y0,x1+30,y0,'#555',1.5)+svgP([[x1+40,y0],[x1+28,y0-6],[x1+28,y0+6]],'#555')+svgT(x1+10,y0+24,'Ausbreitung c',{s:12,b:1,c:'#555'});
   let pB='M';for(let px=x0;px<=x1;px+=4){const ph=(px-x0)/lam*2*Math.PI;const v=Math.sin(ph);pB+=' '+px+' '+f1(y0+v*30*0.35)+' ';}
   let pE='M';for(let px=x0;px<=x1;px+=4){const ph=(px-x0)/lam*2*Math.PI;pE+=' '+px+' '+f1(y0-Math.sin(ph)*70)+' ';}
   for(let px=x0+10;px<=x1;px+=15){const ph=(px-x0)/lam*2*Math.PI;const v=Math.sin(ph);s+=svgL(px,y0,px+v*42,y0+v*42*0.35,'#1f4e9e',1.6)}
   s+='<path d="'+pB.replace(/ {2,}/g,' ')+'" fill="none" stroke="#1f4e9e" stroke-width="1.2" opacity="0.7"/>';
   for(let px=x0+10;px<=x1;px+=15){const ph=(px-x0)/lam*2*Math.PI;s+=svgL(px,y0,px,y0-Math.sin(ph)*70,'#c0392b',1.8)}
   s+='<path d="'+pE.replace(/ {2,}/g,' ')+'" fill="none" stroke="#c0392b" stroke-width="1.5"/>';
   s+=svgT(x0+lam*0.25-10,y0-78,'E',{s:15,b:1,c:'#c0392b'})+svgT(x0+lam*0.25+30,y0+30,'B',{s:15,b:1,c:'#1f4e9e'});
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
   s+='<circle cx="'+P[0]+'" cy="'+P[1]+'" r="5" fill="#c0392b"/>'+svgT(P[0]+12,P[1]+4,'P (1. Maximum)',{s:11,b:1,c:'#c0392b'});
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
   s+=svgT(10,232,'Hα 656 nm, Hβ 486 nm, Hγ 434 nm, Hδ 410 nm: gleiche Stellen hell oder dunkel, der Fingerabdruck des Wasserstoffs.',{s:10.5,c:'#555'});
   return s}},
 'ph-treibhaus':{alt:'Strahlungsbilanz der Erde als Schema: Von der Sonne links oben kommen 340 Watt pro Quadratmeter kurzwellige Strahlung; etwa 30 Prozent werden von Wolken und Boden reflektiert, der Rest erwärmt den Boden. Der Boden strahlt langwelliges Infrarot nach oben; eine Schicht mit Treibhausgasen lässt einen Teil ins All, absorbiert einen Teil und strahlt ihn zurück zur Erde. Beschriftung: ohne Atmosphäre minus 18 Grad, mit Atmosphäre plus 15 Grad.',w:560,h:270,mw:440,
  unter:'Kurzwellig herein, langwellig hinaus: Treibhausgase lassen das Sonnenlicht durch, absorbieren aber Infrarot vom Boden und strahlen einen Teil zurück. Ohne diesen Effekt −18 °C, mit ihm +15 °C.',
  svg(){let s='';const pf=(x1,y1,x2,y2,c,w)=>{const a=Math.atan2(y2-y1,x2-x1),k=10;return svgL(x1,y1,x2,y2,c,w||2)+svgP([[x2,y2],[x2-k*Math.cos(a-.45),y2-k*Math.sin(a-.45)],[x2-k*Math.cos(a+.45),y2-k*Math.sin(a+.45)]],c)};
   s+='<rect x="0" y="0" width="560" height="270" fill="#eef5fb"/>';
   s+='<circle cx="60" cy="45" r="26" fill="#fdd835"/>'+svgT(60,92,'Sonne',{s:11,a:'middle',c:'#555'});
   s+='<rect x="0" y="225" width="560" height="45" fill="#8bc34a"/>'+svgT(280,250,'Erdboden',{s:12,b:1,a:'middle',c:'#33691e'});
   s+='<rect x="0" y="120" width="560" height="26" fill="#b0bec5" opacity="0.55"/>'+svgT(8,137,'Atmosphäre mit Treibhausgasen (H₂O, CO₂, CH₄)',{s:10.5,b:1,c:'#37474f'});
   s+=pf(90,60,240,222,'#f9a825',3)+svgT(120,160,'340 W/m²',{s:12,b:1,c:'#f57f17'})+svgT(120,176,'kurzwellig',{s:10,c:'#f57f17'});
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
  svg(){let s='';const eskop=(x0,aus)=>{let t='';t+='<rect x="'+(x0-50)+'" y="40" width="100" height="10" fill="#90a4ae" stroke="#546e7a"/>'+svgT(x0,34,'Zinkplatte',{s:10,a:'middle',c:'#555'});
     t+=svgL(x0,50,x0,120,'#455a64',4)+'<circle cx="'+x0+'" cy="150" r="44" fill="none" stroke="#90a4ae" stroke-width="2"/>';
     const a=aus?0.5:0.06;t+=svgL(x0,120,x0-Math.sin(a)*40,120+Math.cos(a)*40,'#f9a825',2.5)+svgL(x0,120,x0+Math.sin(a)*40,120+Math.cos(a)*40,'#f9a825',2.5);
     for(let i=0;i<5;i++)t+=svgT(x0-40+i*20,62,'−',{s:12,b:1,a:'middle',c:'#1f4e9e'});return t};
   /* links */
   s+='<rect x="20" y="14" width="46" height="26" rx="4" fill="#455a64"/>'+svgT(43,28,'UV',{s:11,b:1,a:'middle',c:'#e1bee7'});
   [0,1,2].forEach(i=>{s+=svgL(66,20+i*7,130,40+i*2,'#7e57c2',1.5)});
   s+=eskop(150,false);[-30,0,30].forEach((dx,i)=>{s+=svgT(150+dx,22-(i===1?6:0),'e⁻',{s:10,b:1,a:'middle',c:'#1f4e9e'})+svgL(150+dx*0.6,40,150+dx,28,'#1f4e9e',1.2)});
   s+=svgT(150,214,'UV: Zeiger fällt, Platte entladen',{s:11,b:1,a:'middle',c:'#c0392b'});
   /* rechts */
   s+='<rect x="300" y="14" width="46" height="26" rx="4" fill="#455a64"/>'+svgT(323,28,'UV',{s:11,b:1,a:'middle',c:'#e1bee7'});
   [0,1,2].forEach(i=>{s+=svgL(346,20+i*7,372,28+i*5,'#7e57c2',1.5)});
   s+='<rect x="372" y="8" width="8" height="60" fill="#b3e5fc" stroke="#4fc3f7"/>'+svgT(376,80,'Glas',{s:10,a:'middle',c:'#0288d1'});
   s+=eskop(440,true);s+=svgT(440,214,'Glas schluckt UV: Zeiger bleibt, Platte geladen',{s:11,b:1,a:'middle',c:'#2e7d32'});
   return s}},
 'ph-ekin-f':{alt:'Diagramm: Bewegungsenergie der Fotoelektronen in Elektronvolt (minus 5 bis 4) über der Frequenz in Einheiten von zehn hoch vierzehn Hertz (0 bis 16). Drei parallele Geraden für Cäsium (Austrittsarbeit 2,1 eV, Grenzfrequenz 5,1), Calcium (2,9 eV, Grenzfrequenz 7,0) und Zink (4,3 eV, Grenzfrequenz 10,4). Die Verlängerungen schneiden die Energieachse bei minus 2,1, minus 2,9 und minus 4,3 eV. Der sichtbare Bereich von 3,85 bis 7,9 ist gelb markiert.',w:560,h:300,mw:460,
  unter:'E_kin = h·f − W_A für drei Metalle. Steigung h (für alle gleich), Schnitt mit der f-Achse: Grenzfrequenz, Schnitt der Verlängerung mit der E-Achse: −W_A. Gelb: sichtbares Licht (780 bis 380 nm).',
  svg(){let s='';const gx=60,gy=250,gw=440,gh=225,FM=16,E0=-5,E1=4,X=f=>gx+f/FM*gw,Y=e=>gy-(e-E0)/(E1-E0)*gh,Y0=Y(0),h14=0.4144;
   s+='<rect x="'+X(3.85)+'" y="'+(gy-gh)+'" width="'+(X(7.9)-X(3.85))+'" height="'+gh+'" fill="#fff59d" opacity="0.45"/>'+svgT(X(5.9),gy-gh+14,'sichtbar',{s:10,a:'middle',c:'#9e9d24'});
   for(let f=2;f<=FM;f+=2)s+=svgL(X(f),gy-gh,X(f),gy,'#e0e0e0',1)+svgT(X(f),gy+14,f+'',{s:10,a:'middle',c:'#555'});
   for(let e=E0;e<=E1;e++)s+=svgL(gx,Y(e),gx+gw,Y(e),'#e0e0e0',1)+svgT(gx-6,Y(e)+4,e+'',{s:10,a:'end',c:'#555'});
   s+=svgL(gx,Y0,gx+gw,Y0,'#333',1.5)+svgL(gx,gy-gh,gx,gy,'#333',1.5);
   s+=svgT(gx+gw,gy+28,'f in 10¹⁴ Hz',{s:11,a:'end',c:'#333'})+svgT(gx+6,gy-gh-6,'E_kin in eV',{s:11,c:'#333'});
   [['Cäsium',2.1,'#e65100'],['Calcium',2.9,'#1f4e9e'],['Zink',4.3,'#6a1b9a']].forEach(([n,W,c])=>{const fa=W/h14;
     s+=svgL(gx,Y(-W),X(fa),Y0,c,1.5,'4 3')+svgL(X(fa),Y0,X(FM),Y(h14*FM-W),c,2.5)+svgT(X(FM)-4,Y(h14*FM-W)-6,n,{s:11,b:1,a:'end',c})+svgT(gx+8,Y(-W)-4,'−W_A = '+f1(-W).replace('.',',')+' eV',{s:9.5,c});
     s+=svgT(X(fa),Y0+26,'f_min',{s:9,a:'middle',c})});
   s+=svgT(X(13),Y(1.2),'Steigung = h',{s:10.5,b:1,a:'middle',c:'#333'});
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
   s+=svgL(x0,y0,540,y0,'#ccc',1)+svgT(x0,y0-A-8,'Wahrscheinlichkeitswelle',{s:9.5,c:'#1f4e9e'})+svgT(WL+WB+6,y0+A2+14,'kleiner Rest läuft weiter',{s:9.5,c:'#1f4e9e'})+svgT(WL+WB/2,172,'klingt exponentiell ab',{s:9.5,a:'middle',c:'#c0392b'});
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
   s+=svgL(470,60,530,60,'#1f4e9e',2)+svgP([[536,60],[528,56],[528,64]],'#1f4e9e')+svgT(500,50,'Erde durch den Äther, 30 km/s',{s:9.5,a:'middle',c:'#1f4e9e'})+svgT(500,76,'erwarteter „Ätherwind“',{s:9.5,a:'middle',c:'#1f4e9e'});
   s+=svgT(470,200,'Ergebnis: keine',{s:11,b:1,a:'middle',c:'#c0392b'})+svgT(470,214,'Verschiebung',{s:11,b:1,a:'middle',c:'#c0392b'});
   return s}},
 'ph-myonen':{alt:'Myonen in der Atmosphäre in zwei Bildern. Links aus Sicht der Erde: Die Atmosphäre ist 20 Kilometer hoch, das schnelle Myon lebt wegen der Zeitdilatation 82 Mikrosekunden und kommt 24,6 Kilometer weit. Rechts aus Sicht des Myons: Seine Uhr geht normal, 2 Mikrosekunden, aber die Atmosphäre rast ihm verkürzt entgegen, nur 0,49 Kilometer dick.',w:560,h:250,mw:460,
  unter:'Links Sicht der Erde: Das Myon lebt 41-mal länger (Zeitdilatation). Rechts Sicht des Myons: Die Atmosphäre ist auf 0,49 km verkürzt (Längenkontraktion). Beide: Das Myon erreicht den Boden.',
  svg(){let s='';
   const panel=(x0,titel,hoehe,labH,uhr,labUhr,weg)=>{let t='';t+=svgT(x0+120,18,titel,{s:11,b:1,a:'middle',c:'#333'});
     t+='<rect x="'+(x0+20)+'" y="'+(200-hoehe)+'" width="200" height="'+hoehe+'" fill="#bbdefb" opacity="0.7"/>'+'<rect x="'+(x0+20)+'" y="200" width="200" height="22" fill="#8bc34a"/>'+svgT(x0+120,215,'Erdboden',{s:10,a:'middle',c:'#33691e'});
     t+=svgL(x0+10,200-hoehe,x0+10,200,'#555',1)+svgL(x0+6,200-hoehe,x0+14,200-hoehe,'#555',1)+svgL(x0+6,200,x0+14,200,'#555',1)+svgT(x0+16,200-hoehe/2+4,labH,{s:10,b:1,c:'#555'});
     t+='<circle cx="'+(x0+120)+'" cy="'+(200-hoehe+14)+'" r="7" fill="#7e57c2"/>'+svgT(x0+132,200-hoehe+18,'µ',{s:11,b:1,c:'#7e57c2'});
     t+=svgL(x0+120,200-hoehe+24,x0+120,192,'#7e57c2',2,'4 3')+svgP([[x0+120,198],[x0+115,188],[x0+125,188]],'#7e57c2');
     t+='<circle cx="'+(x0+190)+'" cy="60" r="18" fill="#fff" stroke="'+uhr+'" stroke-width="2"/>'+svgL(x0+190,60,x0+190,47,'#333',2)+svgL(x0+190,60,x0+199,60,'#333',1.5)+svgT(x0+190,92,labUhr,{s:9.5,a:'middle',c:uhr});
     t+=svgT(x0+120,240,weg,{s:10,a:'middle',c:'#333'});return t};
   s+=panel(10,'Sicht der Erde',150,'20 km','#c0392b','Myon-Uhr langsam: 82 µs','fliegt 0,9997 c · 82 µs = 24,6 km');
   s+=panel(290,'Sicht des Myons',12,'0,49 km','#1f4e9e','eigene Uhr normal: 2 µs','Boden rast heran: 0,49 km in 2 µs');
   return s}},
 'ph-aequivalenz':{alt:'Äquivalenzprinzip in drei Bildern: Links eine Rakete im Weltall, die mit 10 Meter pro Sekundequadrat beschleunigt; ein Ball fällt zum Boden. Mitte eine Rakete, die auf der Erde steht; der Ball fällt genauso. Rechts eine beschleunigte Rakete, in die ein waagrechter Lichtstrahl eintritt und gekrümmt auf den Boden zuläuft.',w:560,h:250,mw:460,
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
   const sx=430,sy=140;s+=svgT(430,22,'Lichtablenkung an der Sonne (1919)',{s:10.5,b:1,a:'middle',c:'#333'});
   s+='<circle cx="'+sx+'" cy="'+sy+'" r="26" fill="#fdd835" stroke="#f9a825" stroke-width="2"/>'+'<circle cx="'+sx+'" cy="'+sy+'" r="24" fill="#37474f"/>'+svgT(sx,sy+4,'Mond',{s:8,a:'middle',c:'#cfd8dc'});
   s+='<path d="M 350 60 Q 420 100 470 200" fill="none" stroke="#f9a825" stroke-width="2.5"/>'+svgT(344,56,'★ Stern (wirklich)',{s:9.5,a:'end',c:'#333'});
   s+=svgL(470,200,416,76,'#999',1,'4 3')+svgT(410,70,'★ scheinbar',{s:9.5,a:'end',c:'#999'});
   s+='<circle cx="470" cy="200" r="6" fill="#64b5f6"/>'+svgT(482,204,'Erde',{s:9.5,c:'#1f4e9e'});
   return s}},
 'ph-hrd':{alt:'Hertzsprung-Russell-Diagramm: Leuchtkraft in Vielfachen der Sonne nach oben (logarithmisch von einem Zehntausendstel bis eine Million), Oberflächentemperatur nach rechts abnehmend von 40 000 bis 2500 Kelvin. Die Hauptreihe läuft diagonal von links oben nach rechts unten, rechts oben Rote Riesen und Überriesen, links unten Weiße Zwerge. Eingetragen sind Sonne, Sirius A und B, Rigel, Beteigeuze, Proxima Centauri.',w:560,h:330,mw:560,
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
   s+=svgT(X(15000)+10,Y(2000)-4,'Hauptreihe',{s:10,b:1,c:'#555'})+svgT(X(4200),Y(1500)-18,'Rote Riesen',{s:10,b:1,a:'middle',c:'#c0392b'})+svgT(X(8000),Y(1e5)-12,'Überriesen',{s:10,b:1,a:'middle',c:'#555'})+svgT(X(20000)-4,Y(1e-3)+24,'Weiße Zwerge',{s:10,b:1,c:'#555'});
   const mark=(T,L,n,dx,dy,a)=>'<circle cx="'+f1(X(T))+'" cy="'+f1(Y(L))+'" r="4.5" fill="'+col(T)+'" stroke="#c0392b" stroke-width="1.5"/>'+svgT(X(T)+dx,Y(L)+dy,n,{s:9.5,b:1,c:'#1f4e9e',a:a||'start',bg:'#fff'});
   s+=mark(5800,1,'Sonne',8,12)+mark(9900,25,'Sirius A',8,-6)+mark(25000,0.03,'Sirius B',8,4)+mark(12100,120000,'Rigel',8,12)+mark(3600,100000,'Beteigeuze',-8,-8,'end')+mark(3000,0.0017,'Proxima Centauri',-8,4,'end');
   s+=svgT(gx+gw+8,Y(1e5),'groß',{s:9,c:'#999'})+svgT(gx+gw+8,Y(1e-3),'klein',{s:9,c:'#999'});
   return s}},
 'ph-leuchtkraft':{alt:'Ein Stern links, davon gehen Strahlen nach rechts. In der Entfernung R liegt eine Kachel von einem Quadratmeter, in der Entfernung 2R vier solche Kacheln: Dieselbe Strahlung verteilt sich auf die vierfache Fläche, die Beleuchtungsstärke ist ein Viertel.',w:560,h:220,mw:520,
  unter:'Die Leuchtkraft L verteilt sich auf die Kugelfläche 4·R²·π. Im doppelten Abstand trifft dieselbe Strahlung die vierfache Fläche: Beleuchtungsstärke E = L / (4·R²·π).',
  svg(){let s='';const cx=60,cy=110;
   s+='<circle cx="'+cx+'" cy="'+cy+'" r="22" fill="#fdd835" stroke="#f9a825" stroke-width="2"/>'+svgT(cx,cy+40,'Stern, Leuchtkraft L',{s:10,b:1,a:'middle',c:'#555'});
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
 'ph-sternleben':{alt:'Ablaufdiagramm des Lebenswegs der Sterne: Gaswolke, Protostern, Hauptreihenstern, dann zwei Wege. Oben für Sterne bis acht Sonnenmassen: Roter Riese, Planetarischer Nebel, Weißer Zwerg. Unten für schwerere Sterne: Roter Überriese, Supernova, dann Neutronenstern oder Schwarzes Loch.',w:560,h:262,mw:560,
  unter:'Lebensweg der Sterne. Nur die Masse entscheidet, wie ein Stern endet.',
  svg(){let s='';const pf=(x1,y1,x2,y2)=>{const a=Math.atan2(y2-y1,x2-x1);return svgL(x1,y1,x2,y2,'#777',1.5)+svgP([[x2,y2],[x2-9*Math.cos(a-0.4),y2-9*Math.sin(a-0.4)],[x2-9*Math.cos(a+0.4),y2-9*Math.sin(a+0.4)]],'#777')};
   const kn=(x,y,r,fill,t1,t2,stroke)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+fill+'"'+(stroke?' stroke="'+stroke+'" stroke-width="1.5"':'')+'/>'+svgT(x,y+r+13,t1,{s:9.5,b:1,a:'middle',c:'#333'})+(t2?svgT(x,y+r+25,t2,{s:8.5,a:'middle',c:'#777'}):'');
   const Y=131;
   s+='<ellipse cx="45" cy="'+Y+'" rx="30" ry="18" fill="#cfd8dc"/><ellipse cx="60" cy="'+(Y-10)+'" rx="22" ry="14" fill="#b0bec5"/>'+svgT(50,Y+33,'Gaswolke',{s:9.5,b:1,a:'middle',c:'#333'})+svgT(50,Y+45,'H und He',{s:8.5,a:'middle',c:'#777'});
   s+=pf(85,Y,105,Y)+kn(122,Y,11,'#ffab91','Protostern','schrumpft')+pf(140,Y,162,Y)+kn(185,Y,14,'#fdd835','Hauptreihe','H → He','#f9a825');
   s+=pf(198,Y-12,246,62)+svgT(214,86,'bis 8 M☉',{s:9,b:1,a:'end',c:'#1f4e9e'});
   s+=kn(274,52,24,'#e5512d','Roter Riese','')+pf(302,52,330,52)+'<circle cx="358" cy="52" r="22" fill="none" stroke="#7e57c2" stroke-width="5" opacity="0.5"/><circle cx="358" cy="52" r="4" fill="#fff" stroke="#90a4ae" stroke-width="1.5"/>'+svgT(358,89,'Planetarischer Nebel',{s:9.5,b:1,a:'middle',c:'#333'})+pf(385,52,413,52)+kn(432,52,7,'#f5f5f5','Weißer Zwerg','kühlt aus','#90a4ae');
   s+=pf(198,Y+12,246,200)+svgT(214,180,'über 8 M☉',{s:9,b:1,a:'end',c:'#c0392b'});
   s+=kn(278,207,30,'#c0392b','Roter Überriese','Fusion bis Eisen')+pf(312,207,338,207);
   s+=svgP([[364,182],[371,198],[389,197],[375,208],[381,226],[364,216],[347,226],[353,208],[339,197],[357,198]],'#ffb300','#f57f17',1)+svgT(364,247,'Supernova',{s:9.5,b:1,a:'middle',c:'#333'});
   s+=pf(392,197,424,172)+kn(446,166,6,'#90a4ae','Neutronenstern','20 km','#546e7a')+pf(392,217,424,236)+'<circle cx="446" cy="240" r="9" fill="#111"/><circle cx="446" cy="240" r="13" fill="none" stroke="#ff9800" stroke-width="2" opacity="0.7"/>'+svgT(478,244,'Schwarzes Loch',{s:9.5,b:1,c:'#333'});
   s+=svgT(478,160,'Restkern',{s:8.5,c:'#777'})+svgT(478,172,'bis 3 M☉',{s:8.5,c:'#777'})+svgT(478,258,'Rest über 3 M☉',{s:8.5,c:'#777'});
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
