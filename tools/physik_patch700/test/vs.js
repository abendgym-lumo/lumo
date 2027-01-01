/* Vorschau prüfen (/tmp/srv/vs.html) */
const{chromium}=require('playwright');const w=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:1280,height:860}});const ext=[];await c.route('**',r=>{const u=r.request().url();if(u.startsWith('http://localhost:8765/vs.html')||u.startsWith('data:')||u.startsWith('blob:'))return r.continue();ext.push(u);return r.abort()});const p=await c.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));
const t=()=>p.evaluate(()=>(document.body.classList.contains('vs-menu')?'MENÜ ':'')+document.querySelector(document.body.classList.contains('vs-menu')?'#vsMenu':'main').innerText.replace(/\s+/g,' ').slice(0,150));
await p.goto('http://localhost:8765/vs.html');await w(900);console.log(await t());await p.screenshot({path:'/tmp/pu/vs0.png',fullPage:false});
await p.click('[data-vs=kurs-KM3]');await w(900);console.log(await t());await p.screenshot({path:'/tmp/pu/vs1.png'});await p.click('.lzfas');await w(200);console.log(await t());
await p.click('.lzback');await w(300);console.log(await t());
await p.click('[data-vs=kind-leichter]');await w(700);console.log(await t());await p.screenshot({path:'/tmp/pu/vs2.png'});console.log('leicht sichtbar:',await p.evaluate(()=>/leichter/i.test(document.querySelector('main').innerText)));
await p.click('.lzt [data-act=openPf]');await w(300);console.log(await t());await p.click('.lzback');await w(300);
await p.click('[data-vs="3-stromkreis-l"]');await w(600);console.log(await t());await p.click('main button:has-text("Zurück")');await w(300);console.log(await t());
await p.click('[data-vp="2-mond"]');await w(600);console.log(await p.evaluate(()=>!!document.querySelector('.praes')));await p.click('button:has-text("Beenden")');await w(300);console.log(await t());await w(300);
await p.goto('about:blank');await p.goto('http://localhost:8765/vs.html#4-treibhaus-3');await w(900);console.log(await t());
await p.goto('about:blank');await p.goto('http://localhost:8765/vs.html#kurs-KA2');await w(900);console.log(await t());
await p.setViewportSize({width:375,height:800});await p.click('.lzback');await w(300);console.log('Handy',await p.evaluate(()=>document.documentElement.scrollWidth));await p.screenshot({path:'/tmp/pu/vs3.png'});
console.log('extern',[...new Set(ext)].slice(0,5),'Fehler',er.slice(0,4));await b.close()})().catch(e=>{console.log('ABBRUCH',e.message.slice(0,400));process.exit(1)});
