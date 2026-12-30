# patch500: Physik Oberstufe (Abendgym, Modul 1 und 2 außer Kernphysik, 30.12.2026).
# Animationen (ph500.js, „Messstationen“) und Bilder (ph500b.js) für die neuen Physik-Lernpfade.
# Wiederholbar: python3 patch500.py <master.html>   (auf dem frischen gemeinsamen Master anwenden, dann build_physik.py)
import sys, re, pathlib
M = sys.argv[1]; D = pathlib.Path(__file__).parent; s = open(M, encoding='utf-8').read()
A = (D / 'ph500.js').read_text(encoding='utf-8'); B = (D / 'ph500b.js').read_text(encoding='utf-8')
KA = '/* ---------- Physik Oberstufe (patch500)'; EA = '/* ---------- Ende Physik Oberstufe (patch500) ---------- */\n'
assert A.startswith(KA), 'ph500.js muss mit der Marke beginnen'
A += '\n' + (D / 'ph500v.js').read_text(encoding='utf-8') + EA
KB = ' /* Physik Oberstufe (patch500) */'; EB = ' /* Ende Physik Oberstufe (patch500) */\n'
assert B.startswith(KB), 'ph500b.js muss mit der Marke beginnen'
B += EB
if KA in s:
    a = s.index(KA); s = s[:a] + A + s[s.index(EA) + len(EA):]
else:
    mk = '/* ---------- α, β und γ im Magnetfeld ---------- */'; assert s.count(mk) == 1, 'Marke ANIM'; s = s.replace(mk, A + mk)
if KB in s:
    a = s.index(KB); s = s[:a] + B + s[s.index(EB) + len(EB):]
else:
    mb = ' /* M4 Normalvektorform und Geradengleichung (patch129) */'; assert s.count(mb) == 1, 'Marke BILDER'; s = s.replace(mb, B + mb)
CSS = '''/* patch500 */sub.pt{font-size:.72em;line-height:0;vertical-align:-.28em}.ph-tab{border-collapse:collapse;font-size:14px;margin-top:6px;font-variant-numeric:tabular-nums}.ph-tab td,.ph-tab th{border:1px solid #cfd8dc;padding:2px 8px;text-align:center}.ph-tab th{background:#eef3fb}.praes .ph-tab{font-size:.75em}@media(max-width:480px){.ph-tab{font-size:12px}.ph-tab td,.ph-tab th{padding:2px 4px}}.anim-ctl .ph-wahl[aria-pressed=true]{background:#dfe8f8;color:#1d2b53;box-shadow:inset 0 0 0 2px #1d2b53}
'''
if '/* patch500 */' in s:
    s = re.sub(r'/\* patch500 \*/[^\n]*\n', lambda m: CSS, s, count=1)
else:
    a = '.zv-d{margin:0;padding:8px 12px;'; assert s.count(a) == 1, 'Marke CSS'; s = s.replace(a, CSS + a)
# Bankaufgabe rt-myon-mc: dieselben Zahlen wie im Lernpfad
BANK = [
 ('Myonen entstehen in etwa 20 km Höhe und zerfallen nach rund 2 µs. Ohne Relativitätstheorie kämen sie nur etwa 600 m weit. Trotzdem misst man viele am Erdboden. Warum?',
  'Durch deine Hand fliegt etwa jede Sekunde ein Myon. Entstanden ist es rund 10 km über dir, und es lebt nur 2,2 µs. In dieser Zeit schafft es klassisch gerechnet keine 700 m. Wieso ist es trotzdem da?'),
 ('das Myon lebt bei v = 0,9997 · c rund 41-mal länger und kommt etwa 24,6 km weit. Sicht des Myons: Längenkontraktion, die 20 km sind auf 0,49 km verkürzt.',
  'das Myon lebt bei v = 0,998 · c rund 16-mal länger und kommt etwa 10,4 km weit. Sicht des Myons: Längenkontraktion, die 10 km sind auf 0,63 km verkürzt.'),
]
for a, b in BANK:
    assert s.count(a) + s.count(b) == 1, a[:40]; s = s.replace(a, b)
# Formelzeichen mit Unterstrich (F_G, E_kin, λ_max) tiefgestellt, nur auf der Physik-Seite; Bilder zusätzlich mit echtem Minus
TIEF = '''/* patch500 tief */const phTief=(h,f)=>window.LZFACH!=='Physik'||String(h).indexOf('_')<0?h:String(h).split(/(<[^>]*>)/).map((t,i)=>i%2?t:t.replace(/(^|[^\\wäöüÄÖÜß])([A-Za-zλνηρσμΔΦ])_([A-Za-zÄÖÜäöüß]{1,11})/g,(m,v,a,b)=>v+a+(f?f(b):'<sub class="pt">'+b+'</sub>'))).join('');
const svTief=t=>window.LZFACH!=='Physik'?t:String(phTief(t,b=>'<tspan dy="0.25em" font-size="75%">'+b+'</tspan><tspan dy="-0.19em">\\u200b</tspan>')).replace(/(^|[\\s(=])-(?=\\d)/g,'$1−');
'''
if '/* patch500 tief */' in s:
    a = s.index('/* patch500 tief */'); b = s.index('const rT=', a); s = s[:a] + TIEF + s[b:]
else:
    a = 'const rT=h=>pktNW(absU(rT0(h))),'; assert s.count(a) == 1, 'Marke rT'; s = s.replace(a, TIEF + 'const rT=h=>phTief(pktNW(absU(rT0(h)))),')
    a = '${o.bg?4:0}">${t}</text>`;'; assert s.count(a) == 1, 'Marke svgT'; s = s.replace(a, '${o.bg?4:0}">${svTief(t)}</text>`;')
open(M, 'w', encoding='utf-8').write(s); print('patch500 ok')
