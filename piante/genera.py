# Costruisce i capitoli Piante e Funghi e li inserisce in index.html.
# scelte.json: {chiave: {"file":..., "title": "File:...", "cx":.5, "cy":.5, "extra": {...stesso formato...}}}
# meta delle foto: c_<chiave>.json (lista di {title,url,lic,licurl,artist}) oppure meta.json {title: {...}}
import json, html, os, glob, importlib.util
from PIL import Image
BASE = '/home/claude/piante'; REPO = '/home/claude/guida-sopravvivenza'
def load(name):
    spec = importlib.util.spec_from_file_location(name, f'{BASE}/{name}.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
S = load('specie'); X = load('extra')
scelte = json.load(open(f'{BASE}/scelte.json'))
meta = {}
for f in glob.glob(f'{BASE}/c_*.json'):
    for c in json.load(open(f)): meta[c['title']] = c
if os.path.exists(f'{BASE}/meta.json'): meta.update(json.load(open(f'{BASE}/meta.json')))
os.makedirs(f'{REPO}/img/piante', exist_ok=True)
e = html.escape
def foto(k, sc, nome, cls=''):
    c = meta[sc['title']]
    im = Image.open(sc['file'] if sc['file'].startswith('/') else f'{BASE}/{sc["file"]}').convert('RGB')
    r = sc.get('ratio', 4/3); ow, oh = (800, 600) if r != 1 else (600, 600)
    W, H = im.size; tw = W; th = int(W / r)
    if th > H: th = H; tw = int(H * r)
    cx = sc.get('cx', .5); cy = sc.get('cy', .5)
    x0 = int(min(max(cx * W - tw / 2, 0), W - tw)); y0 = int(min(max(cy * H - th / 2, 0), H - th))
    im = im.crop((x0, y0, x0 + tw, y0 + th)).resize((ow, oh), Image.LANCZOS)
    im.save(f'{REPO}/img/piante/{k}.webp', quality=78, method=6)
    lic = f'<a href="{e(c["licurl"])}">{e(c["lic"])}</a>' if c.get('licurl') else e(c['lic'])
    return (f'<div class="{cls}"><img src="img/piante/{k}.webp" width="{ow}" height="{oh}"{' style="aspect-ratio:1"' if r == 1 else ''} loading="lazy" alt="{e(sc.get("alt","Foto di "+nome.lower()))}">'
            f'<p class="cr">{e(sc["didascalia"]+". ") if sc.get("didascalia") else ""}Foto: {e(c["artist"] or "autore non indicato")}, <a href="{e(c["url"])}">Wikimedia Commons</a>, {lic}, ritagliata</p></div>')
def scheda(s, bad=False):
    k = s['k']; img = ''
    if k in scelte:
        img = foto(k, scelte[k], s['nome'])
        if 'extra' in scelte[k]: img += foto(k + '2', scelte[k]['extra'], s['nome'], 'extra')
    li = ''.join(f'<li>{e(x)}</li>' for x in s['come'])
    if bad:
        return (f'<article class="pianta bad" id="p-{k}">{img}<div class="tx"><span class="tag">{e(s["titolo"])}</span>'
                f'<h3>{e(s["nome"])}</h3><p class="sci">{e(s["sci"])}</p><dl><dt>Come la riconosci</dt><dd><ul>{li}</ul></dd>'
                f'<dt>Attenzione</dt><dd>{e(s["attenzione"])}</dd></dl></div></article>')
    return (f'<article class="pianta" id="p-{k}">{img}<div class="tx"><h3>{e(s["nome"])}</h3><p class="sci">{e(s["sci"])}</p>'
            f'<dl><dt>Come la riconosci</dt><dd><ul>{li}</ul></dd><dt>Cosa si mangia</dt><dd>{e(s["mangia"])}</dd>'
            f'<dt>Quando</dt><dd>{e(s["quando"])}</dd><dt>Attenzione</dt><dd>{e(s["sosia"])}</dd></dl></div></article>')
cards = [scheda(s) for s in S.SPECIE]
toc = '<ul class="toc">' + ''.join(f'<li><a class="jump" href="#p-{s["k"]}">{e(s["nome"].split(" (")[0])}</a></li>' for s in S.SPECIE) + '<li><a class="jump" href="#p-sosia">Sosia velenosi</a></li></ul>'
sosia = ('<h3 id="p-sosia">Sosia velenosi da conoscere</h3><p>Queste piante sono comuni anche in Liguria e ogni anno qualcuno le mangia per errore.</p>\n  '
         + '\n  '.join(scheda(s, True) for s in X.SOSIA))
cap = open(f'{BASE}/capitolo.html').read().replace('{{duo}}', '').replace('{{schede}}', toc + '\n  ' + '\n  '.join(cards) + '\n  ' + sosia)
fun = open(f'{BASE}/funghi.html').read().replace('{{funghi}}', '\n  '.join(scheda(s, True) for s in X.FUNGHI))
idx = open(f'{REPO}/index.html').read()
for a, b in [('<!-- ================= PIANTE COMMESTIBILI', '<!-- FINE PIANTE -->'), ('<!-- ================= FUNGHI', '<!-- FINE FUNGHI -->')]:
    i = idx.find(a)
    if i >= 0: idx = idx[:i] + idx[idx.find(b, i) + len(b):].lstrip('\n')
cap = cap.rstrip() + '\n<!-- FINE PIANTE -->\n' + fun.rstrip() + '\n'
anchor = idx.find('<section class="page" id="fonti"'); assert anchor > 0
idx = idx[:anchor] + cap + idx[anchor:]
open(f'{REPO}/index.html', 'w').write(idx)
n = sum(1 + ('extra' in v) for v in scelte.values())
print('ok', len(cards), 'schede,', len(X.SOSIA), 'sosia,', len(X.FUNGHI), 'funghi,', n, 'foto')
