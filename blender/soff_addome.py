import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
sc, nl = reset(7)
out = out_path('/home/claude/blender/out/soff_addome.png')
ground(mat('pavimento', (0.50, 0.47, 0.41), 0.9, var=(0.45, 0.42, 0.36), scale=2), coll=nl)
t = Vector((0.42, 0, 0.91)); hipc = Vector((0, 0, 0.95)); shc = hipc + t*0.52
V = dict(hip_l=(0, 0.10, 0.95), hip_r=(0, -0.10, 0.95),
         kn_l=(0.03, 0.12, 0.50), kn_r=(0.03, -0.12, 0.50), an_l=(0, 0.13, 0.08), an_r=(0, -0.13, 0.08),
         toe_l=(0.15, 0.14, 0.04), toe_r=(0.15, -0.14, 0.04),
         sh_l=shc + Vector((0, 0.19, 0)), sh_r=shc + Vector((0, -0.19, 0)), head=shc + t*0.21 + Vector((0.04, 0, 0.0)),
         el_l=shc + Vector((0.05, 0.30, -0.22)), el_r=shc + Vector((0.05, -0.30, -0.22)),
         wr_l=shc + Vector((0.16, 0.06, -0.04)), wr_r=shc + Vector((0.16, -0.06, -0.04)))
person(V, shirt=(0.55, 0.62, 0.70), pants=(0.25, 0.28, 0.36), face=(1, 0, -0.2))
# soccorritore dietro, braccia intorno alla vita, pugno tra ombelico e costole
fist = hipc + t*0.17 + Vector((0.91, 0, -0.42))*0.13
S = dict(hip_l=(-0.34, 0.11, 0.95), hip_r=(-0.34, -0.11, 0.95),
         kn_l=(-0.30, 0.13, 0.50), kn_r=(-0.16, -0.10, 0.50), an_l=(-0.42, 0.14, 0.08), an_r=(-0.18, -0.12, 0.08),
         toe_l=(-0.28, 0.15, 0.04), toe_r=(-0.04, -0.13, 0.04),
         sh_l=(-0.22, 0.20, 1.42), sh_r=(-0.22, -0.20, 1.42), head=(-0.18, 0.17, 1.64),
         el_l=(-0.04, 0.30, 1.16), el_r=(-0.04, -0.30, 1.16),
         wr_l=fist + Vector((-0.03, 0.08, 0.02)), wr_r=fist + Vector((-0.03, -0.08, 0.0)),
         ha_l=fist + Vector((0.03, 0.0, 0.02)), ha_r=fist + Vector((0.03, 0.0, -0.01)), hs_l=(0, 0, 1), hs_r=(0, 0, 1))
person(S, shirt=(0.80, 0.33, 0.10), pants=(0.20, 0.22, 0.26), face=(1, 0.3, -0.3))
world((0.86, 0.88, 0.90), 0.9); sun((45, 0, 210), 2.6, 10)
camera((2.0, -2.6, 1.6), (-0.05, 0, 1.0), lens=36)
anchors(out, {'pugno': fist})
render(out, nl)
