import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
sc, nl = reset(6)
out = out_path('/home/claude/blender/out/soff_colpi.png')
ground(mat('pavimento', (0.50, 0.47, 0.41), 0.9, var=(0.45, 0.42, 0.36), scale=2), coll=nl)
# vittima in piedi, piegata in avanti (+x), mani alla gola
t = Vector((0.70, 0, 0.70)); hipc = Vector((0, 0, 0.95)); shc = hipc + t*0.52
V = dict(hip_l=(0, 0.10, 0.95), hip_r=(0, -0.10, 0.95),
         kn_l=(0.03, 0.11, 0.50), kn_r=(0.03, -0.11, 0.50), an_l=(0, 0.11, 0.08), an_r=(0, -0.11, 0.08),
         toe_l=(0.15, 0.12, 0.04), toe_r=(0.15, -0.12, 0.04),
         sh_l=shc + Vector((0, 0.19, 0)), sh_r=shc + Vector((0, -0.19, 0)), head=shc + t*0.21 + Vector((0.05, 0, 0.02)),
         el_l=shc + Vector((-0.02, 0.30, -0.22)), el_r=shc + Vector((-0.02, -0.30, -0.22)),
         wr_l=shc + Vector((0.13, 0.06, -0.06)), wr_r=shc + Vector((0.13, -0.06, -0.06)))
person(V, shirt=(0.55, 0.62, 0.70), pants=(0.25, 0.28, 0.36), face=(1, 0, -0.4))
# soccorritore a fianco e un po' dietro, dal lato +y (la camera guarda da -y)
F = frame((-0.14, 0.46, 0), 0)
back = hipc + t*0.36 + Vector((-0.70, 0, 0.70))*0.12      # tra le scapole
chest = hipc + t*0.36 + Vector((0.70, 0, -0.70))*0.13     # petto, da sotto
S = dict(hip_l=F(0, 0.10, 0.95), hip_r=F(0, -0.10, 0.95),
         kn_l=F(-0.02, 0.11, 0.50), kn_r=F(0.04, -0.11, 0.50), an_l=F(-0.08, 0.12, 0.08), an_r=F(0.02, -0.11, 0.08),
         toe_l=F(0.06, 0.13, 0.04), toe_r=F(0.16, -0.12, 0.04),
         sh_l=F(0.06, 0.19, 1.43), sh_r=F(0.06, -0.19, 1.43), head=F(0.12, -0.02, 1.65),
         # mano destra (verso la vittima): colpisce tra le scapole con la base del palmo
         el_r=F(0.02, -0.38, 1.58), wr_r=back + Vector((-0.06, 0.02, 0.08)), ha_r=back + Vector((0.01, 0, 0.02)), hs_r=(1, 0, 0),
         # mano sinistra: passa davanti e sostiene il petto
         el_l=F(0.32, -0.05, 1.12), wr_l=chest + Vector((0.0, 0.12, -0.03)), ha_l=chest + Vector((0.02, 0.02, -0.02)), hs_l=(0, 1, 0))
person(S, shirt=(0.80, 0.33, 0.10), pants=(0.20, 0.22, 0.26), face=(0.5, -0.6, -0.4))
world((0.86, 0.88, 0.90), 0.9); sun((45, 0, 210), 2.6, 10)
camera((2.5, -1.9, 1.75), (0.1, 0.12, 1.05), lens=40)
anchors(out, {'schiena': back, 'petto': chest, 'mano': S['ha_r']})
render(out, nl)
