import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
sc, nl = reset(10)
out = out_path('/home/claude/blender/out/terremoto.png')
floor = mat('parquet', (0.55, 0.38, 0.22), 0.7, var=(0.47, 0.31, 0.17), scale=3, stretch=(1, 8, 1))
wall = mat('muro', (0.86, 0.83, 0.77), 0.95); wood = mat('tavolo', (0.42, 0.26, 0.14), 0.6, var=(0.36, 0.21, 0.11), scale=12, stretch=(1, 6, 1))
glass = mat('vetro', (0.55, 0.75, 0.88), 0.1); frame_m = mat('infisso', (0.95, 0.95, 0.95), 0.5); lamp = mat('lampada', (0.95, 0.80, 0.30), 0.4)
box((0, 1.0, 0), (6, 4, 0.04), floor, coll=nl)
box((0, 2.0, 1.4), (6, 0.12, 2.8), wall, coll=nl)                  # parete di fondo
box((-2.4, 0.4, 1.4), (0.3, 3.2, 2.8), wall, coll=nl)              # muro portante a sinistra (spesso)
box((-2.4, 0.2, 1.05), (0.34, 0.9, 2.1), mat('vano', (0.30, 0.27, 0.24), 0.9))   # vano porta
# finestra sul fondo
box((1.6, 1.94, 1.5), (1.1, 0.04, 1.2), glass); box((1.6, 1.93, 1.5), (1.2, 0.05, 0.06), frame_m); box((1.6, 1.93, 1.5), (0.06, 0.05, 1.3), frame_m)
# armadio alto a destra
box((2.6, 1.5, 1.05), (0.8, 0.6, 2.1), mat('armadio', (0.62, 0.45, 0.28), 0.6), bevel=0.01)
# lampadario
cyl((0.6, 0.9, 2.8), (0.6, 0.9, 2.3), 0.01, frame_m); sphere((0.6, 0.9, 2.22), 0.16, lamp, scale=(1, 1, 0.6))
# tavolo robusto
box((-0.4, 0.4, 0.74), (1.5, 0.85, 0.06), wood, bevel=0.01)
for dx in (-0.68, 0.68):
    for dy in (-0.36, 0.36): box((-0.4+dx, 0.4+dy, 0.36), (0.07, 0.07, 0.72), wood)
# persona rannicchiata sotto: si copre la testa e tiene una gamba del tavolo
ox, oy = -0.35, 0.40
J = dict(kn_l=(ox-0.05, oy+0.13, 0.06), kn_r=(ox-0.05, oy-0.13, 0.06),
         an_l=(ox+0.38, oy+0.12, 0.06), an_r=(ox+0.38, oy-0.12, 0.06), toe_l=(ox+0.50, oy+0.12, 0.03), toe_r=(ox+0.50, oy-0.12, 0.03),
         hip_l=(ox+0.18, oy+0.11, 0.42), hip_r=(ox+0.18, oy-0.11, 0.42),
         sh_l=(ox-0.30, oy+0.19, 0.40), sh_r=(ox-0.30, oy-0.19, 0.40), head=(ox-0.48, oy, 0.30),
         el_r=(ox-0.38, oy-0.30, 0.42), wr_r=(ox-0.46, oy-0.10, 0.44), ha_r=(ox-0.50, oy-0.02, 0.43), hs_r=(1, 0, 0),
         el_l=(ox-0.52, oy+0.30, 0.30), wr_l=(-1.03, 0.73, 0.32), ha_l=(-1.08, 0.76, 0.36), hs_l=(0, 0, 1))
person(J, shirt=(0.80, 0.33, 0.10), pants=(0.20, 0.22, 0.26), face=(-1, 0, -0.6))
world((0.85, 0.86, 0.88), 0.8); sun((50, 0, 200), 2.0, 12)
area((0.5, -2.5, 3.0), (0, 0.5, 0.5), 4, 250)
camera((2.0, -4.2, 2.5), (0.2, 0.7, 0.85), lens=28)
anchors(out, {'tavolo': (-0.9, 0.05, 0.6), 'porta': (-2.24, 0.0, 1.5), 'armadio': (2.3, 1.2, 1.6), 'finestra': (1.6, 1.9, 1.5), 'lampada': (0.6, 0.9, 2.2)})
render(out, nl)
