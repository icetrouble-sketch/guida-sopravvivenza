import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
sc, nl = reset(14)
out = out_path('/home/claude/blender/out/fuoco_str.png')
ground(mat('terra', (0.42, 0.34, 0.24), 1, var=(0.36, 0.29, 0.20), scale=6), coll=nl)
dry = mat('erba_secca', (0.80, 0.68, 0.40), 0.9); twig = mat('rametto', (0.50, 0.36, 0.22), 0.8); log = mat('ciocco', (0.40, 0.27, 0.16), 0.8, var=(0.30, 0.20, 0.11), scale=12, stretch=(1, 1, 6))
stone = mat('pietra', (0.55, 0.53, 0.50), 0.9, var=(0.45, 0.43, 0.40), scale=4)
def ring(c):
    for k in range(14):
        a = k/14*math.tau; sphere((c[0]+0.42*math.cos(a), c[1]+0.42*math.sin(a), 0.04), 0.07, stone, scale=(1.2, 1, 0.7))
def tinder(c):
    for k in range(120):
        a = Vector((c[0] + random.gauss(0, 0.025), c[1] + random.gauss(0, 0.025), 0.01))
        d = Vector((random.gauss(0, 0.6), random.gauss(0, 0.6), random.uniform(0.3, 0.9))).normalized()*random.uniform(0.05, 0.1)
        cyl(a, a + d, 0.0018, dry, 5, smooth=False)
# tenda (a cono)
c1 = (-0.6, 0, 0); ring(c1); tinder(c1)
for k in range(16):
    a = k/16*math.tau + random.uniform(-0.1, 0.1); r = 0.22 if k % 2 else 0.18
    top = Vector((c1[0], c1[1], 0.34 + random.uniform(-0.02, 0.02)))
    base = Vector((c1[0] + r*math.cos(a), c1[1] + r*math.sin(a), 0.0))
    cyl(base, top + (top-base).normalized()*0.03, 0.006 + 0.008*(k % 3)/2, twig, 8)
# capanna (strati incrociati)
c2 = (0.6, 0, 0); ring(c2); tinder(c2)
for layer in range(5):
    z = 0.02 + layer*0.035; r = 0.017
    for s in (-1, 1):
        if layer % 2 == 0: cyl((c2[0]-0.17, c2[1]+s*0.12, z), (c2[0]+0.17, c2[1]+s*0.12, z), r, log, 14)
        else: cyl((c2[0]+s*0.12, c2[1]-0.17, z), (c2[0]+s*0.12, c2[1]+0.17, z), r, log, 14)
world((0.85, 0.87, 0.88), 0.9); sun((50, 0, 200), 2.8, 8)
camera((0.0, -1.85, 1.05), (0.0, 0.0, 0.08), lens=40)
anchors(out, {'tenda': (-0.6, 0, 0.36), 'capanna': (0.6, 0, 0.2)}, 1320, 700)
render(out, nl, 1320, 700)
