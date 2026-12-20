import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
sc, nl = reset(12)
out = out_path('/home/claude/blender/out/allerta.png')
conc = mat('cemento', (0.72, 0.70, 0.66), 0.9); inner = mat('interno', (0.93, 0.90, 0.84), 0.95); side = mat('facciata', (0.90, 0.72, 0.52), 0.9)
road = mat('asfalto', (0.30, 0.30, 0.32), 0.9); water = mat('acqua', (0.30, 0.45, 0.48), 0.1, alpha=0.78); earth = mat('terra', (0.50, 0.40, 0.29), 1)
W, D, H = 6.0, 4.0, 3.0
# terreno in sezione (sotto quota 0), con lo scavo dell'interrato
box((-W/2-4, 0, -1.6), (8, D+2, 3.2), earth, coll=nl)
box((0, 0, -3.1), (W, D+2, 0.2), earth, coll=nl)
box((W/2+5, 0, -1.6), (10, D+2, 3.2), earth, coll=nl)
box((W/2+5, 0, 0.0), (10, D+2, 0.04), road, coll=nl)
# edificio in sezione (manca la facciata davanti)
box((0, D/2, 3.5), (W, 0.2, 10), inner)                      # muro di fondo
box((-W/2, 0, 3.5), (0.25, D, 10), side); box((W/2, 0, 3.5), (0.25, D, 10), side)
for z in (-3.0, 0.0, H, 2*H):
    box((0, 0, z - 0.1), (W, D, 0.2), conc)
box((0, 0, 8.6), (W+0.3, D+0.3, 0.25), conc)
# scale
for k in range(11):
    box((-W/2 + 0.75, 0.3 + 0.0, -2.9 + k*0.28), (1.2, 0.6, 0.06), mat('scala', (0.66, 0.62, 0.56), 0.8)) if False else None
for k in range(11):
    box((W/2 - 0.8, -1.4 + k*0.25, 0.14 + k*0.27), (1.0, 0.28, 0.06), mat('scala', (0.66, 0.62, 0.56), 0.8))
# acqua: interrato pieno, piano terra e strada con 80 cm d'acqua
box((0, 0, -1.5), (W-0.3, D-0.1, 2.8), water, coll=nl)
box((0, 0, 0.4), (W-0.3, D-0.1, 0.8), water, coll=nl)
box((W/2+5, 0, 0.4), (10, D+2, 0.8), water, coll=nl)
# auto mezza sommersa in strada
box((W/2+3.2, -0.4, 0.55), (2.0, 1.0, 0.6), mat('auto', (0.75, 0.12, 0.10), 0.35), bevel=0.08)
box((W/2+3.1, -0.4, 1.0), (1.1, 0.9, 0.45), mat('auto', (0.75, 0.12, 0.10), 0.35), bevel=0.08)
# persona al primo piano
F = frame((-0.8, -0.6, H), 0)
J = dict(hip_l=F(0, 0.1, 0.95), hip_r=F(0, -0.1, 0.95), kn_l=F(0.02, 0.11, 0.5), kn_r=F(0.02, -0.11, 0.5), an_l=F(0, 0.11, 0.08), an_r=F(0, -0.11, 0.08),
         toe_l=F(0.14, 0.11, 0.04), toe_r=F(0.14, -0.11, 0.04), sh_l=F(0.02, 0.19, 1.45), sh_r=F(0.02, -0.19, 1.45), head=F(0.04, 0, 1.67),
         el_l=F(0.02, 0.26, 1.18), wr_l=F(0.06, 0.25, 0.92), el_r=F(0.02, -0.26, 1.18), wr_r=F(0.06, -0.25, 0.92))
person(J, shirt=(0.80, 0.33, 0.10), pants=(0.20, 0.22, 0.26), face=(1, 0, 0))
world((0.80, 0.84, 0.88), 0.9); sun((50, 0, 165), 2.4, 10)
camera((5.5, -19.0, 4.2), (2.2, 0, 1.6), lens=32)
anchors(out, {'interrato': (-1.0, -1.2, -1.5), 'pianoterra': (-1.8, -1.6, 0.5), 'persona': (-0.8, -0.6, H+1.5), 'strada': (W/2+3.2, -0.4, 1.0)})
render(out, nl)
