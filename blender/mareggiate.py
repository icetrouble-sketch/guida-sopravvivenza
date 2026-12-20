import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
sc, nl = reset(16)
out = out_path('/home/claude/blender/out/mareggiate.png')
sea = mat('mare', (0.10, 0.32, 0.46), 0.15, var=(0.16, 0.40, 0.52), scale=0.6); foam = mat('schiuma', (0.95, 0.97, 0.98), 0.6)
conc = mat('molo', (0.66, 0.64, 0.60), 0.9, var=(0.58, 0.56, 0.52), scale=2); rock = mat('scogli', (0.40, 0.38, 0.35), 0.9, var=(0.32, 0.30, 0.28), scale=2)
pave = mat('passeggiata', (0.58, 0.53, 0.46), 0.9, var=(0.52, 0.47, 0.40), scale=1)
# mare mosso
bpy.ops.mesh.primitive_grid_add(x_subdivisions=120, y_subdivisions=120, size=80); m = bpy.context.object
for v in m.data.vertices:
    x, y = v.co.x, v.co.y
    v.co.z = 0.35*math.sin(x*0.6 + y*0.25) + 0.2*math.sin(x*1.3 - y*0.7) + random.uniform(-0.05, 0.05)
m.location = (0, 20, 0); m.data.materials.append(sea); bpy.ops.object.shade_smooth(); link_to(m, nl)
# passeggiata e riva (in primo piano, y<0)
box((0, -12, 1.2), (80, 20, 2.4), pave, coll=nl)
for k in range(60):
    sphere((random.uniform(-30, 30), random.uniform(-2.4, -1.2), random.uniform(0.3, 1.2)), random.uniform(0.6, 1.2), rock, coll=nl)
# molo verso il mare
box((0, 9, 1.3), (4, 22, 2.0), conc)
# onda che si rompe sul molo
for k in range(160):
    a = random.uniform(0, math.pi); r = random.uniform(0.5, 1.4)
    x = random.uniform(-3.5, 3.5); y = 15 + random.uniform(-2, 2)
    z = 2.3 + 4.5*math.sin(a)*random.uniform(0.6, 1.0)
    sphere((x + random.uniform(-1, 1), y - 3*math.cos(a), z), r, foam, coll=nl)
# persona sul molo (pericolo)
def stand(base, yaw, shirt):
    F = frame(base, yaw)
    J = dict(hip_l=F(0, 0.1, 0.95), hip_r=F(0, -0.1, 0.95), kn_l=F(0.02, 0.11, 0.5), kn_r=F(0.02, -0.11, 0.5), an_l=F(0, 0.11, 0.08), an_r=F(0, -0.11, 0.08),
             toe_l=F(0.14, 0.11, 0.04), toe_r=F(0.14, -0.11, 0.04), sh_l=F(0.02, 0.19, 1.45), sh_r=F(0.02, -0.19, 1.45), head=F(0.04, 0, 1.67),
             el_l=F(0.02, 0.26, 1.18), wr_l=F(0.06, 0.25, 0.92), el_r=F(0.02, -0.26, 1.18), wr_r=F(0.06, -0.25, 0.92))
    person(J, shirt=shirt, pants=(0.20, 0.22, 0.26), face=F(1, 0, 0) - F(0, 0, 0))
stand((0.4, 6.0, 2.3), 90, (0.80, 0.33, 0.10))
stand((9.0, -9.0, 2.4), 90, (0.15, 0.55, 0.30))
world((0.62, 0.66, 0.70), 1.0); sun((40, 0, 200), 2.2, 15)
camera((19, -24, 10), (3.5, 2.5, 2.4), lens=36)
anchors(out, {'molo': (0.4, 6.0, 4.1), 'riva': (9.0, -9.0, 4.2)})
render(out, nl)
