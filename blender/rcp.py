import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
sc, nl = reset(3)
out = out_path('/home/claude/blender/out/rcp.png')

floor = mat('pavimento', (0.50, 0.47, 0.41), 0.9, var=(0.45, 0.42, 0.36), scale=2)
ground(floor, coll=nl)

# vittima supina lungo x, testa a x=-0.95
V = dict(
    head=(-0.98, 0, 0.11),
    sh_l=(-0.74, 0.19, 0.11), sh_r=(-0.74, -0.19, 0.11),
    el_l=(-0.48, 0.27, 0.07), el_r=(-0.48, -0.27, 0.07),
    wr_l=(-0.22, 0.28, 0.06), wr_r=(-0.22, -0.28, 0.06),
    hip_l=(-0.18, 0.11, 0.11), hip_r=(-0.18, -0.11, 0.11),
    kn_l=(0.26, 0.12, 0.09), kn_r=(0.26, -0.12, 0.09),
    an_l=(0.68, 0.13, 0.07), an_r=(0.68, -0.13, 0.07),
    toe_l=(0.72, 0.14, 0.20), toe_r=(0.72, -0.14, 0.20),
)
person(V, shirt=(0.55, 0.62, 0.70), pants=(0.25, 0.28, 0.36), face=(0, 0, 1))

# soccorritore inginocchiato a fianco (y>0), spalle sopra le mani
hx = -0.50                       # mani sulla metà inferiore dello sterno
hands = Vector((hx, 0.0, 0.255))
S = dict(
    head=(hx, -0.06, 1.02),
    sh_l=(hx-0.19, 0.03, 0.86), sh_r=(hx+0.19, 0.03, 0.86),
    hip_l=(hx-0.14, 0.42, 0.52), hip_r=(hx+0.14, 0.42, 0.52),
    kn_l=(hx-0.17, 0.33, 0.07), kn_r=(hx+0.17, 0.33, 0.07),
    an_l=(hx-0.16, 0.78, 0.08), an_r=(hx+0.16, 0.78, 0.08),
    toe_l=(hx-0.16, 0.92, 0.03), toe_r=(hx+0.16, 0.92, 0.03),
)
for s, sgn in (('l', -1), ('r', 1)):
    sh = Vector(S['sh_'+s]); wr = hands + Vector((sgn*0.03, 0.0, 0.05))
    S['wr_'+s] = wr; S['el_'+s] = (sh + wr)/2       # braccia dritte
    S['ha_'+s] = hands + Vector((-sgn*0.02, -0.04, 0.0))
person(S, shirt=(0.80, 0.33, 0.10), pants=(0.20, 0.22, 0.26), face=(0, -0.7, -0.7))

world((0.86, 0.88, 0.90), 0.9)
sun((48, 0, 150), 2.6, 10)
camera((1.7, -2.3, 1.45), (-0.45, 0.15, 0.42), lens=40)
anchors(out, {'mani': hands, 'spalla': S['sh_r'], 'gomito': (Vector(S['sh_r'])+hands)/2})
render(out, nl, 1320, 860, 48)
