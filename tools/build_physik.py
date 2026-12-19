#!/usr/bin/env python3
"""Baut physik.html aus dem Claude-Prototyp (physikapp/index.html).
Aufruf: python3 tools/build_physik.py PFAD/ZUM/prototyp.html
Ersetzt claude-spezifische Teile durch Lumo-Gegenstücke (Anmeldung über Lumo, lokale Bibliotheken, Browser-Download)."""
import sys, re, pathlib

src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
out = src

def rep(old, new, count=1):
    global out
    n = out.count(old)
    if n < 1:
        sys.exit("nicht gefunden: " + old[:80])
    out = out.replace(old, new) if count == 0 else out.replace(old, new, count)

# Titel, keine Google Fonts (Datenschutz), Suche-Meta weg
rep("<title>Physik üben – Abendgymnasium</title>", "<title>Physik – Lumo</title>")
out = re.sub(r'<meta name="claude:search"[^>]*>\n?', "", out)
out = re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">\n?', "", out)
out = re.sub(r'<link href="https://fonts.googleapis.com/[^"]*" rel="stylesheet">\n?', "", out)

# Bibliotheken lokal statt CDN
rep("https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js", "vendor/jszip.min.js")
rep("https://cdnjs.cloudflare.com/ajax/libs/qrcode-generator/1.4.4/qrcode.min.js", "vendor/qrcode.js")

# Beitrittslinks zeigen auf Lumo
rep("const APP_URL='https://claude.ai/artifact/L6a2ZAK6JmENBNhD6ho1bw';",
    "const APP_URL=new URL('./',location.href).href;")

# Navigation: Link zurück zu Lumo
rep('<nav id="nav">', '<nav id="nav"><a class="lumoback" href="./">← Lumo</a>')
rep("</style>", "nav a.lumoback{color:#fff;text-decoration:none;padding:12px 14px;font-weight:500;min-height:46px;display:inline-flex;align-items:center;border-radius:12px 12px 0 0}nav a.lumoback:hover{background:rgba(255,255,255,.12)}\n</style>")

# Lumo-Brücke: Sitzung aus Lumo lesen, Download-Ersatz, keine KI im Browser
bridge = r'''<script>
/* Lumo-Brücke: Die Anmeldung passiert in Lumo (index.html). Lumo legt die Sitzung in localStorage ab. */
(function(){
  var s=null;try{s=JSON.parse(localStorage.getItem('lumo.sitzung')||'null')}catch(e){}
  if(!s||!s.email||(Date.now()-(s.ts||0))>12*3600*1000){location.replace('./');return}
  window.LUMO_SITZUNG=s;
  function save(o){var a=document.createElement('a');a.href=URL.createObjectURL(o.data);a.download=o.filename||'datei';document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},1500);return Promise.resolve()}
  window.claude={use:function(n){return Promise.resolve(n==='downloads'?{save:save}:null)}};
})();
</script>
'''
rep("<style>", bridge + "<style>")

# Start: Rolle und Person aus der Lumo-Sitzung
rep("  st.role=S.canTeach?'lehrer':'schueler';",
    "  const LZ=window.LUMO_SITZUNG;S.canTeach=!!LZ.lehrkraft;S.lumoKey='lumo-'+LZ.email.toLowerCase().replace(/[^a-z0-9]+/g,'-');\n  st.role=S.canTeach?'lehrer':'schueler';")
rep("  if(!S.canTeach){try{const l=JSON.parse(LS.getItem('phys:login')||'null');",
    "  if(!S.canTeach||new URLSearchParams(location.search).get('ansicht')==='studierende'){const kc=(new URLSearchParams(location.search).get('kurs')||(LZ.kurse||[])[0]||'').toUpperCase();const kk=st.klassen.find(x=>x.code.toUpperCase()===kc)||st.klassen.find(x=>(LZ.kurse||[]).includes(x.code));if(kk){st.role='schueler';await openStudent(LZ.name||LZ.email,kk.id)}}\n  if(false){try{const l=JSON.parse(LS.getItem('phys:login')||'null');")
# Schlüssel pro Schulkonto statt pro Name
rep("const key=S.mode==='db'&&S.uid?S.uid:'lokal-'",
    "const key=test?'test-'+klasse:S.lumoKey?S.lumoKey+'-'+klasse:S.mode==='db'&&S.uid?S.uid:'lokal-'")
# Abmelden führt zu Lumo
rep("  logout:()=>{st.stud=null;st.sdoc=null;st.curP=null;st.curPf=null;LS.removeItem('phys:login');render()},",
    "  logout:()=>{location.href='./'},")
# Texte
rep("k.err='Die KI ist in dieser Ansicht nicht verfügbar. Öffne die App auf claude.ai.'",
    "k.err='Die KI-Erstellung kommt in einer späteren Lumo-Version (dafür braucht Lumo einen kleinen Serverteil).'", 0)
rep("toast('Download ist in dieser Ansicht nicht verfügbar. Öffne die App auf claude.ai.')", "toast('Download ist nicht verfügbar.')")

pathlib.Path("physik.html").write_text(out, encoding="utf-8")
print("physik.html geschrieben,", len(out), "Zeichen")
