# Costruisce le schede HTML del capitolo piante e le inserisce in index.html.
# Usa: specie.py (testi), scelte.json ({chiave: {"file": percorso jpg, "title": "File:...", "w": json metadata}})
import json, html, os, re, sys, importlib.util
from PIL import Image
BASE = '/home/claude/piante'; REPO = '/home/claude/guida-sopravvivenza'
spec = importlib.util.spec_from_file_location('s', f'{BASE}/specie.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
scelte = json.load(open(f'{BASE}/scelte.json'))
meta = {}
for k in scelte:
    for c in json.load(open(f'{BASE}/c_{k}.json')): meta[c['title']] = c
os.makedirs(f'{REPO}/img/piante', exist_ok=True)
e = html.escape
cards = []
for s in m.SPECIE:
    k = s['k']; img = ''
    if k in scelte:
        sc = scelte[k]; c = meta[sc['title']]
        im = Image.open(sc['file']).convert('RGB')
        # ritaglio 4:3 centrato (o con offset verticale indicato)
        W, H = im.size; tw = W; th = int(W * 3 / 4)
        if th > H: th = H; tw = int(H * 4 / 3)
        cx = sc.get('cx', .5); cy = sc.get('cy', .5)
        x0 = int(min(max(cx * W - tw / 2, 0), W - tw)); y0 = int(min(max(cy * H - th / 2, 0), H - th))
        im = im.crop((x0, y0, x0 + tw, y0 + th)).resize((800, 600), Image.LANCZOS)
        im.save(f'{REPO}/img/piante/{k}.webp', quality=80, method=6)
        lic = f'<a href="{e(c["licurl"])}">{e(c["lic"])}</a>' if c['licurl'] else e(c['lic'])
        img = (f'<img src="img/piante/{k}.webp" width="800" height="600" loading="lazy" alt="Foto di {e(s["nome"].lower())}">'
               f'<p class="cr">Foto: {e(c["artist"] or "autore non indicato")}, <a href="{e(c["url"])}">Wikimedia Commons</a>, {lic}, ritagliata</p>')
    li = ''.join(f'<li>{e(x)}</li>' for x in s['come'])
    cards.append(f'''<article class="pianta" id="p-{k}">{img}<div class="tx">
    <h3>{e(s["nome"])}</h3><p class="sci">{e(s["sci"])}</p>
    <dl><dt>Come la riconosci</dt><dd><ul>{li}</ul></dd>
    <dt>Cosa si mangia</dt><dd>{e(s["mangia"])}</dd>
    <dt>Quando</dt><dd>{e(s["quando"])}</dd>
    <dt>Attenzione</dt><dd>{e(s["sosia"])}</dd></dl></div></article>''')
toc = '<ul class="toc">' + ''.join(f'<li><a class="jump" href="#p-{s["k"]}">{e(s["nome"].split(" (")[0])}</a></li>' for s in m.SPECIE) + '</ul>'
cap = open(f'{BASE}/capitolo.html').read().replace('{{duo}}', '').replace('{{schede}}', ('' if scelte else '<div class="note">Le foto di ogni pianta arrivano con il prossimo aggiornamento. Finché non ci sono, usa queste schede solo per piante che conosci già.</div>\n  ') + toc + '\n  ' + '\n  '.join(cards))
idx = open(f'{REPO}/index.html').read()
start = idx.find('<!-- ================= PIANTE COMMESTIBILI')
if start >= 0:
    end = idx.find('<!-- FINE PIANTE -->', start) + len('<!-- FINE PIANTE -->')
    idx = idx[:start] + idx[end:]
cap = cap.rstrip() + '\n<!-- FINE PIANTE -->\n'
anchor = idx.find('<section class="page" id="fonti"')
assert anchor > 0
idx = idx[:anchor] + cap + idx[anchor:]
open(f'{REPO}/index.html', 'w').write(idx)
print('ok', len(cards), 'schede,', len(scelte), 'foto')
