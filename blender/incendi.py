import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
sc, nl = reset(15)
out = out_path('/home/claude/blender/out/incendi.png')
ground(mat('prato_secco', (0.55, 0.52, 0.30), 1, var=(0.45, 0.46, 0.25), scale=0.3), coll=nl)
burnt = mat('bruciato', (0.10, 0.09, 0.08), 1); fire = mat('fuoco', (1.0, 0.45, 0.08), 0.5, emit=6); fire2 = mat('fuoco2', (1.0, 0.80, 0.20), 0.5, emit=8)
smoke = mat('fumo', (0.45, 0.44, 0.43), 1, alpha=0.75)
road = mat('strada', (0.32, 0.32, 0.34), 0.9)
box((-14, 0, 0.005), (16, 40, 0.01), burnt, coll=nl)        # zona già bruciata (a sinistra, sopravento)
box((4, -9, 0.01), (40, 3.2, 0.02), road, coll=nl)           # strada in basso
# alberi
for k in range(140):
    x = random.uniform(-16, 18); y = random.uniform(-6.5, 16)
    if -7.5 < y < -5 and False: continue
    h = random.uniform(2.2, 3.6)
    if x < -6:   # tronchi bruciati
        cyl((x, y, 0), (x, y, h*0.7), 0.08, burnt, 8); continue
    cyl((x, y, 0), (x, y, h*0.35), 0.1, mat('tronco', (0.30, 0.19, 0.11)), 8)
    sphere((x, y, h*0.62), h*0.3, mat('chioma', (0.24, 0.38, 0.14), 0.9, var=(0.32, 0.42, 0.16), scale=3), scale=(1, 1, 1.25))
# fronte del fuoco lungo x = -6, spinto verso +x dal vento
for k in range(90):
    y = random.uniform(-6.5, 16); x = -6 + random.uniform(-1.2, 1.2)
    h = random.uniform(0.8, 2.6)
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=random.uniform(0.35, 0.7), depth=h, location=(x, y, h/2)); o = bpy.context.object
    o.rotation_euler = (0, math.radians(14), 0); o.data.materials.append(random.choice([fire, fire2])); bpy.ops.object.shade_smooth(); link_to(o, nl)
for k in range(70):
    y = random.uniform(-6, 16); x = -5 + random.uniform(0, 7)*random.random(); z = 3 + (x+5)*0.5 + random.uniform(0, 2)
    sphere((x, y, z), random.uniform(0.9, 1.8), smoke, coll=nl)
# persona sulla strada che si allontana di lato (verso -y, non nel verso del vento)
F = frame((4.0, -8.6, 0), -90)
J = dict(hip_l=F(0, 0.10, 0.95), hip_r=F(0, -0.10, 0.95), kn_l=F(0.28, 0.11, 0.55), kn_r=F(-0.20, -0.11, 0.52),
         an_l=F(0.22, 0.11, 0.12), an_r=F(-0.48, -0.11, 0.25), toe_l=F(0.36, 0.11, 0.06), toe_r=F(-0.40, -0.11, 0.18),
         sh_l=F(0.12, 0.19, 1.43), sh_r=F(0.12, -0.19, 1.43), head=F(0.18, 0, 1.64),
         el_l=F(-0.10, 0.26, 1.18), wr_l=F(-0.05, 0.25, 0.92), el_r=F(0.30, -0.26, 1.20), wr_r=F(0.38, -0.22, 1.40))
person(J, shirt=(0.15, 0.45, 0.80), pants=(0.20, 0.22, 0.26), face=(0, -1, 0))
world((0.80, 0.80, 0.78), 0.9); sun((45, 0, 160), 2.6, 8)
camera((14, -30, 20), (1.5, 0, 0), lens=34)
anchors(out, {'fronte': (-6, 4, 2.0), 'bruciato': (-12, 6, 0), 'strada': (8, -9, 0), 'persona': (4.0, -8.6, 1.7), 'vento': (-2, 10, 6)})
render(out, nl)
