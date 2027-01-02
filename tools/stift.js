/* ---------- Schreiben auf Angabe und Zeichnungen (Johannes 2.1.2027) ----------
   Einmal einschalten, dann überall schreiben: in der Präsentation auf der ganzen Folie (Knopf oben in der Leiste), bei den Übungsaufgaben und
   Paketen auf Angabe und Zeichnung (Knopf neben ✎, auch für Studierende). Knöpfe und Eingabefelder bleiben dabei bedienbar.
   Gespeichert wird wie bei der Schreibfläche (INK, inkSave), Schlüssel <Schlüssel der Aufgabe>|zs, je Strich:
   - auf einer Zeichnung {g:Kennung der Zeichnung, p:[…]}: Koordinaten in Tausendstel der Breite, passt daher auch vergrößert. Die Kennung enthält
     bei Diagrammen die Kurve: Ändert sich das Bild, erscheint Altes nicht an der falschen Stelle.
   - im Text {a:Stelle, t:Wortlaut ab dort, n:Wortlänge, p:[…]}: Koordinaten in Hundertstel der Schriftgröße ab dem nächsten Wort. Der Strich
     wandert mit seinem Wort mit, wenn der Text anders umbricht oder die Schrift größer wird.
   - Leuchtstift im Text {m:1, a, t, c}: ganze Wörter.
   Gemalt wird auf eine einzige Fläche (canvas.zs-cv, mischt sich mit „multiplizieren“ unter den Text) über der Folie bzw. Karte. */
const ZS={an:false,t:'stift',c:'#c62828',h:'#ffe94d',pen:false,un:[],W:null};
const ZS_HELL=[['#ffe94d','Gelb'],['#a9efab','Grün']];
const ZS_NICHT='svg,button,select,input,textarea,canvas,.inkbox,.sr-only,.anim,.kl-z,.zs-pal,.katex-mathml';
const ZS_BED='button,select,input,textarea,a,summary,.inkbox,.zs-pal,.ein,[contenteditable]';
const zsHash=s=>{let h=5381;for(let i=0;i<s.length;i++)h=(h*33^s.charCodeAt(i))>>>0;return h.toString(36)};
const zsSym=()=>inkSvg('<path d="M3 17l1-4L13.5 3.5l3 3L7 16z"/><path d="M11.5 5.5l3 3M10 17.5c2-1.6 3 1 4.5 0s1.500-.8 3-.5"/>');
const zsDaten=k=>INK[k]||(INK[k]={id:k,h:0,s:[]});
const zsSicht=e=>e.checkVisibility?e.checkVisibility({visibilityProperty:true}):!!e.getClientRects().length;

/* ----- Strichstärke: ein Knopf, der dünn, mittel, dick durchschaltet. Gilt für Schreibfläche (INKC.w) und Folie (Faktor), im Browser gemerkt. ----- */
const ZS_ST=[['dünn',.6,1.2],['mittel',1,2.6],['dick',2,5.5]];
let ZS_SI=1;try{const i=parseInt(localStorage.getItem('lumo.strich'),10);if(ZS_ST[i])ZS_SI=i}catch(e){}
const zsStF=()=>ZS_ST[ZS_SI][1];INKC.w=3*zsStF();
function zsStZeig(b){const[n,,d]=ZS_ST[ZS_SI],t=`Strichstärke: ${n}. Klicken für ${ZS_ST[(ZS_SI+1)%3][0]}`;b.innerHTML=`<svg viewBox="0 0 20 20" width="17" height="17" fill="none" stroke="currentColor" stroke-width="${d}" stroke-linecap="round" aria-hidden="true"><path d="M3.5 14.5L16.5 5.5"/></svg>`;b.title=t;b.setAttribute('aria-label',t)}
function zsStWeiter(){ZS_SI=(ZS_SI+1)%3;INKC.w=3*zsStF();try{localStorage.setItem('lumo.strich',ZS_SI)}catch(e){}document.querySelectorAll('.inkst,[data-zsb="st"]').forEach(zsStZeig)}
/* Knopf in die Leiste jeder Schreibfläche, gleich nach den Farben */
function zsStKnopf(){document.querySelectorAll('.inkbar').forEach(l=>{if(l.querySelector('.inkst'))return;const b=document.createElement('button');b.type='button';b.className='inkst';b.addEventListener('click',zsStWeiter);zsStZeig(b);[...l.querySelectorAll('.inkc')].pop()?.after(b)})}

/* ----- Wo? Fläche W (Folie, Karte oder vergrößerte Zeichnung) und ihre Bereiche {k,el} ----- */
function zsFlaeche(){const g=st.praes&&aGross();if(g)return g;if(st.praes)return document.querySelector('.praes-main');const b=document.querySelector('#app .inkbtn:not(.inkq)[data-v]');return b?b.closest('.card'):null}
function zsBereiche(){const W=st.praes?document.querySelector('.praes-main'):zsFlaeche();if(!W)return[];
  const L=[...W.querySelectorAll('.inkbtn:not(.inkq)[data-v]')].map(b=>({k:b.dataset.v+'|zs',el:b.closest('.step')||b.closest('.card')}));
  if(st.praes){const pf=curPfad();if(pf)W.querySelectorAll('.task.rtx').forEach((el,i)=>{if(!L.some(b=>b.el.contains(el)))L.push({k:pf.id+'|'+Math.min(st.curS,pf.schritte.length-1)+'|txt'+(i||'')+'|zs',el})})}return L}
/* Zeichnungen eines Bereichs: {g:Kennung, el:Element, dessen Rechteck zählt, host} */
function zsBilder(B){const z={},o=[];B.el.querySelectorAll('.graph>svg,.skizze>svg,.anim-box>canvas,.anim-box>.par-g,.graph .isek svg').forEach(v=>{if(v.closest('.inkbox')||v.matches('.zs-cv'))return;const h=v.closest('.anim,.graph,.skizze'),a=h.dataset.anim||h.dataset.bild||h.dataset.klg,vb=v.viewBox?.baseVal;
    let g=v._zsg;if(!g){g=zsHash(a?'b'+a:(v.getAttribute('aria-label')||'')+'|'+(vb?vb.width+'x'+vb.height:'')+'|'+[...v.querySelectorAll('polyline')].map(p=>p.getAttribute('points')).join(';'));v._zsg=g}
    z[g]=(z[g]||0)+1;o.push({g:g+(z[g]>1?'-'+z[g]:''),el:v,host:h})});return o}

/* ----- Text: Knoten mit Stelle im Gesamttext; zwischen Absätzen, Zellen, Brüchen ein Zeilenumbruch ----- */
const ZS_TX=new WeakMap();
function zsText(w){const roh=w.textContent.length,alt=ZS_TX.get(w);if(alt&&alt.roh===roh&&alt.K.every(k=>k[0].isConnected))return alt;
  const K=[],T=document.createTreeWalker(w,NodeFilter.SHOW_TEXT,{acceptNode:n=>n.parentElement.closest(ZS_NICHT)?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT});let s='',vor=null;
  const block=n=>{let e=n.parentElement;while(e!==w&&getComputedStyle(e).display==='inline')e=e.parentElement;return e};
  for(let n=T.nextNode();n;n=T.nextNode()){const b=block(n);if(vor&&b!==vor)s+='\n';vor=b;K.push([n,s.length]);s+=n.data}
  const r={K,s,roh,w:null};ZS_TX.set(w,r);return r}
function zsRange(T,a,b){const A=T.K.findLast(k=>k[1]<=a),B=T.K.findLast(k=>k[1]<b);if(!A||!B)return null;const r=document.createRange();r.setStart(A[0],Math.min(a-A[1],A[0].length));r.setEnd(B[0],Math.min(b-B[1],B[0].length));return r}
/* auf ganze Wörter erweitern, Satzzeichen am Rand nicht mitnehmen */
function zsWort(s,a,b){if(a>b)[a,b]=[b,a];if(a===b&&a>0&&(a>=s.length||/\s/.test(s[a])))a--;while(a>0&&/\S/.test(s[a-1]))a--;if(b<=a)b=a+1;while(b<s.length&&/\S/.test(s[b])&&/\S/.test(s[b-1]))b++;
  while(a<b&&/[\s„“"(,;]/.test(s[a]))a++;while(b>a&&/[\s.,;:!?“”"]/.test(s[b-1]))b--;while(b>a&&s[b-1]===')'&&!s.slice(a,b).includes('('))b--;return b>a?[a,b]:null}
/* gespeicherte Stelle wiederfinden: derselbe Wortlaut, möglichst nahe an der alten Stelle */
function zsFinde(T,a,t){if(T.s.startsWith(t,a))return a;let n=-1;for(let i=T.s.indexOf(t);i>=0;i=T.s.indexOf(t,i+1))if(n<0||Math.abs(i-a)<Math.abs(n-a))n=i;return n}
const zsEm=r=>parseFloat(getComputedStyle(r.startContainer.parentElement).fontSize)||17;
/* Anker eines Textstrichs: linke untere Ecke seines Wortes und Schriftgröße, sonst null (nicht da oder noch verdeckt) */
function zsAnker(T,s){const a=zsFinde(T,s.a,s.t);if(a<0)return null;const r=zsRange(T,a,a+(s.n||1));if(!r||!zsSicht(r.startContainer.parentElement))return null;const q=r.getClientRects()[0];return q?{x:q.left,y:q.bottom,e:zsEm(r)}:null}
/* nächstes sichtbares Wort zu einem Punkt */
function zsNaechstes(T,x,y){let best=null,m=1e9;if(!T.w)T.w=[...T.s.matchAll(/\S+/g)].map(z=>[z.index,z[0].length]);
  for(const[a,n]of T.w){const r=zsRange(T,a,a+n);if(!r)continue;const q=r.getClientRects()[0];if(!q||!q.width)continue;const d=Math.hypot(Math.max(q.left-x,0,x-q.right),1.6*Math.max(q.top-y,0,y-q.bottom));if(d<m&&zsSicht(r.startContainer.parentElement)){m=d;best={a,n,x:q.left,y:q.bottom,e:zsEm(r)}}}return best}

/* ----- Malen. Alles in Pixeln ab der linken oberen Ecke von W. ----- */
const zsNull=W=>{const r=W.getBoundingClientRect();return{x:r.left+W.clientLeft-W.scrollLeft,y:r.top+W.clientTop-W.scrollTop}};
const zsNach=(s,f)=>({...s,w:s.w*f.k,p:s.p.map(q=>[f.x+q[0]*f.k,f.y+q[1]*f.k,...(q[2]!=null?[q[2]]:[])])});
/* Lage aller gespeicherten Striche: Liste {k,s,f} mit Abbildung f bzw. Rechtecken R (Leuchtstift) */
function zsLage(W){const O=zsNull(W),A=[];for(const B of zsBereiche()){const D=INK[B.k];if(!D?.s?.length)continue;let T=null,P=null;
  for(const s of D.s){if(s.g){P=P||zsBilder(B);const b=P.find(b=>b.g===s.g);if(!b||!W.contains(b.el)||!zsSicht(b.el))continue;const r=b.el.getBoundingClientRect();if(r.width)A.push({k:B.k,s,f:{x:r.left-O.x,y:r.top-O.y,k:r.width/1000}});continue}
    if(!T)T=zsText(B.el);if(s.m){const a=zsFinde(T,s.a,s.t),r=a<0?null:zsRange(T,a,a+s.t.length);if(!r||!W.contains(r.startContainer)||!zsSicht(r.startContainer.parentElement))continue;A.push({k:B.k,s,R:zsRecht(r,O)});continue}
    const q=zsAnker(T,s);if(q&&(W.classList.contains('praes-main')||!st.praes))A.push({k:B.k,s,f:{x:q.x-O.x,y:q.y-O.y,k:q.e/100}})}}return A}
const zsRecht=(r,O)=>[...r.getClientRects()].filter(q=>q.width>1&&q.height>4).map(q=>[q.left-O.x-2,q.top-O.y,q.width+4,q.height]);
const zsSig=A=>A.map(a=>a.R?a.s.c+a.R.map(q=>q.map(Math.round)):[a.f.x,a.f.y,a.f.k*100].map(Math.round)+'').join(';')+'#'+A.length;
function zsCv(W){let cv=W.querySelector(':scope>canvas.zs-cv');if(!cv){W.classList.add('zs-w');cv=document.createElement('canvas');cv.className='zs-cv';cv.setAttribute('aria-hidden','true');W.append(cv)}
  const gr=W.matches('.bild-gross,.anim-gross'),w=W.clientWidth,h=gr?W.clientHeight:W.offsetHeight-W.clientTop*2,r=Math.min(Math.max(1.5,window.devicePixelRatio||1),Math.sqrt(15e6/Math.max(1,w*h)));const cw=Math.round(w*r),ch=Math.round(h*r);
  if(cv.width!==cw||cv.height!==ch||cv._r!==r){cv.width=cw;cv.height=ch;cv.style.width=w+'px';cv.style.height=h+'px';cv._r=r;cv._sig=null}return cv}
function zsStrich(x,s){if(s.hl){x.globalCompositeOperation='multiply';inkStroke(x,s);x.globalCompositeOperation='source-over';return}if(s.f==='re'){const[[l,o],[r,u]]=s.p;x.globalAlpha=.2;x.fillStyle=s.c;x.fillRect(l,o,r-l,u-o);x.globalAlpha=1}inkStroke(x,s)}
function zsMal(W,A,mehr){const cv=zsCv(W),x=cv.getContext('2d');x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,cv.width,cv.height);x.setTransform(cv._r,0,0,cv._r,0,0);const L=[...A.map(a=>a.R?a:zsNach(a.s,a.f)),...(mehr?[mehr]:[])];
  for(const s of L)if(s.R){x.fillStyle=s.s.c;s.R.forEach(q=>x.fillRect(...q))}for(const s of L)if(s.hl)zsStrich(x,s);for(const s of L)if(!s.R&&!s.hl)zsStrich(x,s);return x}
/* nach jeder Änderung der Seite: nur neu malen, wenn sich die Lage geändert hat */
function zsPass(zwang){const W=zsFlaeche();if(ZS.W!==W){if(ZS.W){ZS.W.classList.remove('zs-an');ZS.W.querySelector(':scope>canvas.zs-cv')?.remove();if(ZS.RO)ZS.RO.disconnect()}ZS.W=W;if(W&&window.ResizeObserver){ZS.RO=ZS.RO||new ResizeObserver(()=>zsPass());ZS.RO.observe(W)}}
  if(!W){if(ZS.an){ZS.an=false;ZS.un=[]}document.querySelector('.zs-fest')?.remove();return}
  zsKnoepfe(W);if(ZS.zug)return;const A=zsLage(W);if(!A.length&&!W.querySelector(':scope>canvas.zs-cv'))return;const cv=zsCv(W),sig=zsSig(A);if(!zwang&&cv._sig===sig)return;zsMal(W,A);cv._sig=sig}

/* ----- Knöpfe und Leiste ----- */
function zsKnoepfe(W){const gr=W.matches('.bild-gross,.anim-gross'),bar=document.querySelector('.praes-bar');
  const neu=(cls)=>{const b=document.createElement('button');b.type='button';b.className=cls+' zs-btn';b.innerHTML=zsSym();b.addEventListener('click',()=>zsModus(!ZS.an));return b};
  if(st.praes){if(bar&&!bar.querySelector('.zs-btn'))bar.querySelector('[data-act="praesZ"]')?.before(neu(''))}
  else W.querySelectorAll('.inkbtn:not(.inkq):not(.zs-btn)[data-v]').forEach(b=>{if(!b.nextElementSibling?.matches('.zs-btn'))b.after(neu('inkbtn'))});
  const lab=ZS.an?'Schreiben auf '+(st.praes?'der Folie':'Angabe und Zeichnung')+' beenden':st.praes?'Auf die Folie schreiben: Stift und Leuchtstift für Text und Zeichnungen':'In Angabe und Zeichnung schreiben, mit Stift und Leuchtstift';
  document.querySelectorAll('.zs-btn').forEach(b=>{if(b.title!==lab){b.title=lab;b.setAttribute('aria-label',lab)}const p=String(ZS.an);if(b.getAttribute('aria-pressed')!==p)b.setAttribute('aria-pressed',p)});
  W.classList.toggle('zs-an',ZS.an);if(!st.praes)zsBereiche().forEach(B=>B.el.querySelectorAll('.task,.graph,.skizze,.anim').forEach(e=>{const z=!e.closest('.inkbox')&&!e.parentElement.closest('.zs-zone');e.classList.toggle('zs-zone',z)}));
  const ort=gr?W:st.praes?bar:document.body,da=document.querySelector('.zs-pal:not(.zs-weg)');
  if(da&&(!(ZS.an||gr)||da.parentElement!==ort||da._an!==ZS.an))da.remove();else if(da)return;if(!ort||!(ZS.an||gr))return;
  const p=zsPal(gr&&!ZS.an);p._an=ZS.an;if(ort===bar)bar.querySelector('.zs-btn').before(p);else{if(!gr)p.classList.add('zs-fest');ort.append(p)}if(gr)aGrossPass()}
/* nurAn: vergrößerte Zeichnung, Schreiben noch aus: nur der Einschaltknopf */
function zsPal(nurAn){const d=document.createElement('div');d.className='zs-pal';d.setAttribute('role','toolbar');d.setAttribute('aria-label','Schreiben auf Text und Zeichnungen');const B=(id,lab,txt)=>`<button type="button" data-zsb="${id}" title="${lab}" aria-label="${lab}">${txt}</button>`;
  d.innerHTML=nurAn?B('an','In die Zeichnung schreiben',zsSym()):INK_FARBEN.map(([c,n])=>B(c,'Farbe '+n,`<span class="inkdot" style="background:${c}"></span>`)).join('')+ZS_HELL.map(([c,n])=>B(c,'Leuchtstift '+n+': über Wörter oder in der Zeichnung ziehen',`<span class="inkdot zs-hell" style="background:${c}"></span>`)).join('')+B('st','Strichstärke','')
    +B('ln','Lineal: gerade Linie, rastet im Diagramm am Gitter ein','📏')+B('re','Rechteck: von einer Ecke zur anderen ziehen, rastet im Diagramm an Gitter, Achsen und Graph ein',INK_FORM.re[2])+B('er','Radierer (auch die Rückseite des Stifts)','🧽')+B('un','Rückgängig','↶')+B('weg',st.praes?'Alles auf dieser Folie Geschriebene löschen':'Alles hier Geschriebene löschen','🗑')+B('zu','Schreiben beenden','✕');
  const zeig=()=>{d.querySelectorAll('[data-zsb]').forEach(b=>{const i=b.dataset.zsb,hell=ZS_HELL.some(h=>h[0]===i);if(hell)b.setAttribute('aria-pressed',String(ZS.t==='hl'&&ZS.h===i));else if(i[0]==='#')b.setAttribute('aria-pressed',String(ZS.c===i&&ZS.t!=='er'&&ZS.t!=='hl'));else if(['ln','re','er'].includes(i))b.setAttribute('aria-pressed',String(ZS.t===i))});zsCur()};{const b=d.querySelector('[data-zsb="st"]');if(b)zsStZeig(b)}
  d.addEventListener('click',e=>{const b=e.target.closest('[data-zsb]');if(!b)return;const i=b.dataset.zsb;if(i==='st'){zsStWeiter();return}
    if(ZS_HELL.some(h=>h[0]===i)){ZS.h=i;ZS.t='hl'}else if(i[0]==='#'){if(ZS.c===i||ZS.t==='er'||ZS.t==='hl')ZS.t='stift';ZS.c=i}
    else if(i==='an')zsModus(true);else if(i==='zu')zsModus(false);
    else if(i==='un'){const z=ZS.un.pop();if(z){z.forEach(([k,s])=>{zsDaten(k).s=s;inkSave(k)});zsPass(true)}else toast('Nichts zum Zurücknehmen.')}
    else if(i==='weg'){const W=ZS.W,gr=W.matches('.bild-gross,.anim-gross'),L=gr?[...new Set(zsLage(W).map(a=>a.k))]:zsBereiche().map(B=>B.k).filter(k=>INK[k]?.s.length);if(L.length){const im=new Set(gr?zsLage(W).map(a=>a.s):[]);ZS.un.push(L.map(k=>[k,INK[k].s]));L.forEach(k=>{INK[k].s=gr?INK[k].s.filter(s=>!im.has(s)):[];inkSave(k)});zsPass(true);toast('Gelöscht. Mit ↶ holst du es zurück.')}}
    else ZS.t=ZS.t===i?'stift':i;zeig()});
  if(!nurAn)zeig();return d}
function zsModus(an){ZS.an=an;if(an&&ZS.t==='er')ZS.t='stift';zsPass();if(!an)(aGross()?.querySelector('[data-zsb="an"]')||document.querySelector('.zs-btn'))?.focus({preventScroll:true})}
function zsCur(){const t=ZS.t,K=t==='er'?[18,"<circle cx='9' cy='9' r='7' fill='white' stroke='%23555' stroke-width='1.5'/>",9,9]:t==='hl'?[16,`<rect x='4' y='1' width='8' height='14' rx='2' fill='${ZS.h.replace('#','%23')}' stroke='%23555'/>`,8,8]:[8,`<circle cx='4' cy='4' r='3' fill='${ZS.c.replace('#','%23')}'/>`,4,4];
  document.documentElement.style.setProperty('--zscur',t==='ln'||t==='re'?'crosshair':`url("data:image/svg+xml,${`<svg xmlns='http://www.w3.org/2000/svg' width='${K[0]}' height='${K[0]}'>${K[1]}</svg>`.replace(/</g,'%3C').replace(/>/g,'%3E')}") ${K[2]} ${K[3]}, default`)}

/* ----- Einrasten: waagrechte und senkrechte Linien sowie Graphen der Zeichnung, in Pixeln ----- */
function zsLinien(b,O){const o={x:[],y:[],g:[]},v=b?.el.matches('svg')?b.el:b?.el.querySelector('svg'),vb=v?.viewBox?.baseVal;if(!vb?.width)return o;const r=v.getBoundingClientRect(),f=r.width/vb.width,X=q=>(q-vb.x)*f+r.left-O.x,Y=q=>(q-vb.y)*f+r.top-O.y;
  v.querySelectorAll(':scope>line').forEach(l=>{const[a,c,d,e]=['x1','y1','x2','y2'].map(n=>+l.getAttribute(n));if(Math.hypot(d-a,e-c)<vb.width*.2)return;if(Math.abs(a-d)<.5)o.x.push(X(a));else if(Math.abs(c-e)<.5)o.y.push(Y(c))});
  v.querySelectorAll(':scope>polyline').forEach(p=>{const z=(p.getAttribute('points')||'').trim().split(/[\s,]+/).map(Number),P=[];for(let i=0;i+1<z.length;i+=2)P.push([X(z[i]),Y(z[i+1])]);if(P.length>2)o.g.push(P)});return o}
const zsNah=(L,q,tol)=>{let r=q,m=tol;for(const z of L){const a=Math.abs(z-q);if(a<m){m=a;r=z}}return r};
function zsHoehen(L,x){const H=[];for(const P of L.g)for(let i=1;i<P.length;i++){const[a,c]=P[i-1],[d,e]=P[i];if(a!==d&&Math.min(a,d)-.6<=x&&x<=Math.max(a,d)+.6)H.push(c+(e-c)*Math.max(0,Math.min(1,(x-a)/(d-a))))}return H}
function zsRechteck(L,a,p){const x1=zsNah(L.x,a[0],10),x2=zsNah(L.x,p[0],10),H=[...zsHoehen(L,x1),...zsHoehen(L,x2)],y=q=>{const g=zsNah(H,q,13);return g!==q?g:zsNah(L.y,q,10)},y1=y(a[1]),y2=y(p[1]);return[[Math.min(x1,x2),Math.min(y1,y2)],[Math.max(x1,x2),Math.max(y1,y2)]]}
function zsGerade(L,a,p){const b=[zsNah(L.x,p[0],6),zsNah(L.y,p[1],6)];if(!a)return b;const dx=b[0]-a[0],dy=b[1]-a[1],t=Math.tan(4*Math.PI/180);if(Math.abs(dy)<=t*Math.abs(dx))b[1]=a[1];else if(Math.abs(dx)<=t*Math.abs(dy))b[0]=a[0];return b}

/* ----- Zeiger ----- */
{let c=null,roll=null;const fing=new Map();
  const dran=e=>{const W=ZS.W;if(!ZS.an||!W||!W.contains(e.target)||e.target.closest(ZS_BED))return false;return st.praes||!!e.target.closest('.zs-zone')};
  const pt=e=>[e.clientX-c.O.x,e.clientY-c.O.y],pr=e=>e.pointerType==='pen'&&e.pressure>0?e.pressure:null;
  const caret=e=>{let n,o;if(document.caretPositionFromPoint){const p=document.caretPositionFromPoint(e.clientX,e.clientY);n=p?.offsetNode;o=p?.offset}else{const r=document.caretRangeFromPoint?.(e.clientX,e.clientY);n=r?.startContainer;o=r?.startOffset}const k=n?.nodeType===3&&c.T.K.find(x=>x[0]===n);return k?k[1]+o:null};
  /* Finger: mit zwei Fingern, oder mit einem, sobald ein Stift im Spiel ist, wird gescrollt */
  const rolle=dy=>{const q=st.praes?(aGross()||document.querySelector('.praes')):null;if(q)q.scrollTop-=dy;else window.scrollBy(0,-dy)};
  const ab=()=>{if(!c)return;c=null;ZS.zug=false;zsPass(true)};
  const wisch=(s,p)=>{const A=zsLage(c.W),weg=new Set();for(const a of A){if(a.R){if(a.R.some(q=>p[0]>=q[0]&&p[0]<=q[0]+q[2]&&p[1]>=q[1]&&p[1]<=q[1]+q[3]))weg.add(a.s);continue}const z=zsNach(a.s,a.f),d={s:[z]};if(inkErase(d,p))weg.add(a.s)}
    if(!weg.size)return;const K=new Set(A.filter(a=>weg.has(a.s)).map(a=>a.k));K.forEach(k=>{if(!s.vor.some(v=>v[0]===k))s.vor.push([k,INK[k].s]);INK[k].s=INK[k].s.filter(q=>!weg.has(q))});zsMal(c.W,zsLage(c.W))};
  document.addEventListener('pointerdown',e=>{if(!ZS.an)return;if(!dran(e))return;if(e.button>0&&e.button!==5)return;
    e.preventDefault();e.stopPropagation();
    if(e.pointerType==='pen')ZS.pen=true;
    if(e.pointerType==='touch'){fing.set(e.pointerId,e.clientY);if(ZS.pen||fing.size>1){if(c&&c.art==='touch')ab();roll=e.pointerId;return}}
    if(c)return;const W=ZS.W,O=zsNull(W),BB=zsBereiche(),d=b=>{const r=b.el.getBoundingClientRect();return Math.max(r.top-e.clientY,0,e.clientY-r.bottom)};
    const B=BB.find(b=>b.el.contains(e.target))||[...BB].sort((a,b)=>d(a)-d(b))[0];if(!B)return;
    const bild=zsBilder(B).find(b=>{const r=b.el.getBoundingClientRect();return W.contains(b.el)&&zsSicht(b.el)&&e.clientX>=r.left&&e.clientX<=r.right&&e.clientY>=r.top&&e.clientY<=r.bottom})||null;if(!bild&&W!==document.querySelector('.praes-main')&&st.praes)return;
    const t=e.button===5||(e.buttons&32)?'er':ZS.t;c={id:e.pointerId,art:e.pointerType,W,O,B,bild,t,vor:[]};const p=[e.clientX-O.x,e.clientY-O.y];ZS.zug=true;
    const br=bild?bild.el.getBoundingClientRect().width:0;c.c=t==='hl'?ZS.h:ZS.c;c.w=zsStF()*(t==='hl'?Math.max(12,br*.03):bild?Math.max(2,br*.005):Math.max(2,zsEm({startContainer:{parentElement:B.el.querySelector('.task')||B.el}})*.11));
    if(t==='er'){wisch(c,p);return}c.A=zsLage(W);c.T=zsText(B.el);c.raw=p;c.start=p;
    if(t==='hl'&&!bild){c.i=caret(e);return}
    c.L=zsLinien(bild,O);if(t==='hl')c.hl=1;c.a=t==='ln'?zsGerade(c.L,null,p):p;const q=pr(e);c.pr=t==='hl'?null:q;c.q=[c.pr!=null?[...p,q]:p];c.p=[c.q[0].slice()];c.sm=p;if(t==='stift'||t==='hl')c.x=zsMal(W,c.A,t==='stift'?{c:c.c,w:c.w,p:c.p}:null)},true);
  document.addEventListener('pointermove',e=>{if(fing.has(e.pointerId)&&roll!=null){const y=fing.get(e.pointerId);fing.set(e.pointerId,e.clientY);if(roll===e.pointerId)rolle(e.clientY-y);return}
    if(!c||e.pointerId!==c.id)return;e.preventDefault();const p=pt(e);
    if(c.t==='er'){wisch(c,p);return}
    if(c.t==='hl'&&!c.bild){if(!c.zug&&Math.hypot(p[0]-c.start[0],p[1]-c.start[1])<8)return;c.zug=true;const i=caret(e);if(i==null)return;if(c.i==null)c.i=i;const w=zsWort(c.T.s,c.i,i);if(!w)return;c.wo=w;const r=zsRange(c.T,...w);if(r)zsMal(c.W,[...c.A,{s:{c:c.c},R:zsRecht(r,c.O)}]);return}
    if(c.t==='ln'){c.p=[c.a,zsGerade(c.L,c.a,p)];zsMal(c.W,c.A,c);return}
    if(c.t==='re'){c.f='re';c.p=zsRechteck(c.L,c.a,p);zsMal(c.W,c.A,c);return}
    const ev=e.getCoalescedEvents?.()||[];for(const z of ev.length?ev:[e]){const r=pt(z),d=c.hl?null:pr(z);c.raw=r;c.sm=[c.sm[0]+.6*(r[0]-c.sm[0]),c.sm[1]+.6*(r[1]-c.sm[1])];if(d!=null)c.pr=c.pr==null?d:c.pr+.3*(d-c.pr);const l=c.q[c.q.length-1];if(Math.hypot(c.sm[0]-l[0],c.sm[1]-l[1])>=.8){c.q.push(c.pr!=null?[...c.sm,c.pr]:c.sm.slice());if(c.hl)inkFix(c,c.q.length-3);else inkFix(c,c.q.length-3,c.x)}}
    if(c.hl)zsMal(c.W,c.A,{c:c.c,w:c.w,hl:1,p:c.p})},true);
  const auf=e=>{fing.delete(e.pointerId);if(roll===e.pointerId||!fing.size)roll=null;if(!c||e.pointerId!==c.id)return;const s=c;if(e.type==='pointercancel'&&s.t!=='er'){ab();return}c=null;ZS.zug=false;const k=s.B.k;
    const merk=()=>{ZS.un.push(s.vor);if(ZS.un.length>60)ZS.un.shift();s.vor.forEach(([k])=>inkSave(k))};
    if(s.t==='er'){if(s.vor.length)merk();zsPass(true);return}
    const D=zsDaten(k);s.vor=[[k,D.s]];
    if(s.t==='hl'&&!s.bild){let w=s.wo;if(!s.zug){w=s.i==null?null:zsWort(s.T.s,s.i,s.i);const r=w&&zsRange(s.T,...w);if(!r||!zsRecht(r,s.O).some(q=>s.start[0]>=q[0]-3&&s.start[0]<=q[0]+q[2]+3&&s.start[1]>=q[1]-3&&s.start[1]<=q[1]+q[3]+3))w=null}
      if(w){const[a,b]=w,um=m=>m.m&&m.a<b&&m.a+m.t.length>a,tipp=!s.zug&&D.s.some(um);D.s=D.s.filter(m=>!um(m));if(!tipp)D.s.push({m:1,a,t:s.T.s.slice(a,b),c:s.c});merk()}zsPass(true);return}
    if(s.t==='stift'||s.t==='hl'){inkFix(s,s.q.length-1);const l=s.p[s.p.length-1];if(Math.hypot(s.raw[0]-l[0],s.raw[1]-l[1])>.5)s.p.push(s.pr!=null?[...s.raw,s.pr]:s.raw)}
    const[A,Z]=s.p,gut=s.t==='stift'||(s.t==='hl'?s.p.length>1:s.p.length===2&&(s.t==='ln'?Math.hypot(Z[0]-A[0],Z[1]-A[1])>=6:Z[0]-A[0]>=5&&Z[1]-A[1]>=5));if(!gut){zsPass(true);return}
    const o={c:s.c,...(s.f?{f:s.f}:{}),...(s.hl?{hl:1}:{})};let f;
    if(s.bild){const r=s.bild.el.getBoundingClientRect();o.g=s.bild.g;f={x:r.left-s.O.x,y:r.top-s.O.y,k:r.width/1000}}
    else{const X=s.p.map(q=>q[0]),Y=s.p.map(q=>q[1]),m=zsNaechstes(s.T,(Math.min(...X)+Math.max(...X))/2+s.O.x,(Math.min(...Y)+Math.max(...Y))/2+s.O.y);if(!m){zsPass(true);return}o.a=m.a;o.n=m.n;o.t=s.T.s.slice(m.a,m.a+Math.max(m.n,24));f={x:m.x-s.O.x,y:m.y-s.O.y,k:m.e/100}}
    const r1=v=>Math.round(v*10)/10;o.w=Math.round(s.w/f.k*100)/100;o.p=s.p.map(q=>[r1((q[0]-f.x)/f.k),r1((q[1]-f.y)/f.k),...(q[2]!=null?[Math.round(q[2]*100)/100]:[])]);D.s=[...D.s,o];merk();zsPass(true)};
  document.addEventListener('pointerup',auf,true);document.addEventListener('pointercancel',auf,true);
  /* beim Schreiben keine Antwort ankreuzen, keine Animation anklicken, nichts ziehen */
  ['click','mousedown','touchstart','dblclick'].forEach(t=>document.addEventListener(t,e=>{if(ZS.an&&e.detail!==0&&dran(e)){if(t!=='touchstart')e.preventDefault();e.stopPropagation()}},true))}
/* Esc beendet zuerst das Schreiben, erst danach die Vergrößerung oder die Präsentation */
document.addEventListener('keydown',e=>{if(!ZS.an)return;if(e.key==='Escape'){e.preventDefault();e.stopImmediatePropagation();zsModus(false)}else if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='z'&&!e.target.matches?.('input,textarea')){e.preventDefault();document.querySelector('.zs-pal [data-zsb="un"]')?.click()}},true);
{let w=false,nach=0;const lauf=()=>{w=false;zsPass()};
  new MutationObserver(()=>{zsStKnopf();if(ZS.W!==zsFlaeche()||(ZS.W&&!ZS.W.isConnected)){zsPass();return}if(!w){w=true;setTimeout(()=>requestAnimationFrame(lauf),60)}clearTimeout(nach);nach=setTimeout(lauf,350)}).observe(document.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:['data-auf']});
  window.addEventListener('resize',()=>zsPass())}
