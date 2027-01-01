# Alles bauen: frischer gemeinsamer Master → patch400 → patch700 → physik.html (und mit „alles“ mathe.html), Testkopie in /tmp/srv
set -e; cd /home/user/lumo; W=/home/user/us700; mkdir -p $W /tmp/srv
[ -f $W/basis.html ] || { cp /mnt/project-files/physikapp/index.html $W/basis.html; python3 /mnt/project-files/unterstufe/bau/patch400.py $W/basis.html; }
cp $W/basis.html $W/master.html; python3 tools/physik_patch700/patch700.py $W/master.html
python3 tools/physik_leicht_lib.py; python3 tools/physik_pfade_gen.py >/dev/null; python3 tools/build_physik.py $W/master.html
[ "$1" = alles ] && python3 tools/build_mathe.py | head -1
python3 /tmp/srv/t.py; python3 - <<'PY'
import re,subprocess
s=open('/tmp/srv/t_physik.html',encoding='utf-8').read()
for n,m in enumerate(re.finditer(r'<script(?![^>]*src)[^>]*>(.*?)</script>',s,re.S)):
    open('/tmp/sc%d.js'%n,'w',encoding='utf-8').write(m.group(1)); r=subprocess.run(['node','--check','/tmp/sc%d.js'%n],capture_output=True,text=True)
    if r.stderr: print('Syntax',n,r.stderr[:700])
PY
