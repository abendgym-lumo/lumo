# patch500: Physik Oberstufe (Abendgym, Modul 1 und 2 außer Kernphysik, 30.12.2026).
# Animationen (ph500.js, „Messstationen“) und Bilder (ph500b.js) für die neuen Physik-Lernpfade.
# Wiederholbar: python3 patch500.py <master.html>   (auf dem frischen gemeinsamen Master anwenden, dann build_physik.py)
import sys, re, pathlib
M = sys.argv[1]; D = pathlib.Path(__file__).parent; s = open(M, encoding='utf-8').read()
A = (D / 'ph500.js').read_text(encoding='utf-8'); B = (D / 'ph500b.js').read_text(encoding='utf-8')
KA = '/* ---------- Physik Oberstufe (patch500)'; EA = '/* ---------- Ende Physik Oberstufe (patch500) ---------- */\n'
assert A.startswith(KA), 'ph500.js muss mit der Marke beginnen'
A += EA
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
CSS = '''/* patch500 */.ph-tab{border-collapse:collapse;font-size:14px;margin-top:6px;font-variant-numeric:tabular-nums}.ph-tab td,.ph-tab th{border:1px solid #cfd8dc;padding:2px 8px;text-align:center}.ph-tab th{background:#eef3fb}.praes .ph-tab{font-size:.75em}@media(max-width:480px){.ph-tab{font-size:12px}.ph-tab td,.ph-tab th{padding:2px 4px}}.anim-ctl .ph-wahl[aria-pressed=true]{background:#dfe8f8;color:#1d2b53;box-shadow:inset 0 0 0 2px #1d2b53}
'''
if '/* patch500 */' in s:
    s = re.sub(r'/\* patch500 \*/[^\n]*\n', lambda m: CSS, s, count=1)
else:
    a = '.zv-d{margin:0;padding:8px 12px;'; assert s.count(a) == 1, 'Marke CSS'; s = s.replace(a, CSS + a)
open(M, 'w', encoding='utf-8').write(s); print('patch500 ok')
