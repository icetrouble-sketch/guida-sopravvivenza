import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
sc, nl = reset(5)
out = out_path('/home/claude/blender/out/pls.png')
ground(mat('pavimento', (0.50, 0.47, 0.41), 0.9, var=(0.45, 0.42, 0.36), scale=2), coll=nl)
# sdraiata sul fianco sinistro, petto verso -y (verso chi guarda)
J = dict(
    head=(-0.99, -0.05, 0.17),
    sh_l=(-0.70, 0.02, 0.10), sh_r=(-0.70, 0.05, 0.46),
    hip_l=(-0.18, 0.02, 0.10), hip_r=(-0.18, 0.04, 0.37),
    # braccio a terra ad angolo retto, in avanti
    el_l=(-0.70, -0.30, 0.05), wr_l=(-0.70, -0.56, 0.05), ha_l=(-0.70, -0.66, 0.05), hs_l=(1, 0, 0),
    # braccio di sopra: dorso della mano sotto la guancia
    el_r=(-0.60, -0.32, 0.17), wr_r=(-0.85, -0.22, 0.07), ha_r=(-0.94, -0.13, 0.06), hs_r=(0, 0, 1),
    # gamba di sotto dritta
    kn_l=(0.26, 0.03, 0.08), an_l=(0.68, 0.03, 0.07), toe_l=(0.71, -0.10, 0.07),
    # gamba di sopra piegata: anca e ginocchio ad angolo retto
    kn_r=(-0.16, -0.42, 0.13), an_r=(0.27, -0.44, 0.10), toe_r=(0.30, -0.57, 0.10),
)
person(J, shirt=(0.55, 0.62, 0.70), pants=(0.25, 0.28, 0.36), face=(-0.35, -1, 0.25))
world((0.86, 0.88, 0.90), 0.9); sun((45, 0, 200), 2.6, 10)
camera((-0.15, -1.55, 2.9), (-0.25, -0.18, 0.1), lens=36)
anchors(out, {'mano': J['ha_r'], 'braccio': J['wr_l'], 'ginocchio': J['kn_r'], 'testa': J['head']})
render(out, nl)
