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
