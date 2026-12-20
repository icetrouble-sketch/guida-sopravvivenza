import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
sc, nl = reset(13)
out = out_path('/home/claude/blender/out/fuoco_mat.png')
ground(mat('terra', (0.42, 0.34, 0.24), 1, var=(0.36, 0.29, 0.20), scale=6), coll=nl)
dry = mat('erba_secca', (0.80, 0.68, 0.40), 0.9); twig = mat('rametto', (0.50, 0.36, 0.22), 0.8); log = mat('ciocco', (0.40, 0.27, 0.16), 0.8, var=(0.30, 0.20, 0.11), scale=12, stretch=(1, 1, 6))
cut = mat('taglio', (0.78, 0.62, 0.40), 0.8)
# esca: ciuffo di erba secca sottile come capelli
for k in range(260):
    a = Vector((-0.55 + random.gauss(0, 0.03), random.gauss(0, 0.03), 0.01))
    d = Vector((random.gauss(0, 0.5), random.gauss(0, 0.5), random.uniform(0.2, 0.9))).normalized()*random.uniform(0.06, 0.13)
    cyl(a, a + d, 0.0016, dry, 5, smooth=False, coll=nl)
# legnetti: da fiammifero a dito
for k in range(14):
    r = 0.002 + 0.0055*k/13
    y = -0.09 + k*0.014
    cyl((-0.17, y, r), (0.07, y + random.uniform(-0.01, 0.01), r), r, twig, 10)
# legna: grossa come un polso o più
for i, (y, r) in enumerate([(-0.07, 0.030), (0.0, 0.034), (0.07, 0.030), (0.035, 0.028)]):
    z = r if i < 3 else 0.03 + 0.058
    cyl((0.25, y, z), (0.62, y, z), r, log, 20)
    for xx in (0.25, 0.62):
        bpy.ops.mesh.primitive_circle_add(vertices=24, radius=r*0.92, fill_type='NGON', location=(xx + (-0.0005 if xx < 0.3 else 0.0005), y, z), rotation=(0, math.pi/2, 0))
        bpy.context.object.data.materials.append(cut)
# scatola di fiammiferi per misura
box((-0.30, -0.17, 0.008), (0.05, 0.035, 0.016), mat('scatola', (0.85, 0.20, 0.12), 0.6), bevel=0.002)
cyl((-0.25, -0.17, 0.002), (-0.20, -0.17, 0.002), 0.0015, mat('legnetto', (0.85, 0.72, 0.5), 0.8), 6)
sphere((-0.249, -0.17, 0.002), 0.0028, mat('capocchia', (0.55, 0.05, 0.05), 0.6), scale=(1.4, 1, 1))
world((0.85, 0.87, 0.88), 0.9); sun((50, 0, 200), 2.8, 8)
camera((-0.06, -1.25, 0.78), (-0.04, 0.0, 0.02), lens=40)
anchors(out, {'esca': (-0.55, 0, 0.09), 'legnetti': (-0.05, -0.06, 0.01), 'legna': (0.44, -0.07, 0.06), 'fiammiferi': (-0.30, -0.17, 0.02)}, 1320, 700)
render(out, nl, 1320, 700)
