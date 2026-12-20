import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
sc, nl = reset(18)
out = out_path('/home/claude/blender/out/generatore.png')
ground(mat('prato', (0.34, 0.46, 0.22), 1, var=(0.40, 0.50, 0.25), scale=0.5), coll=nl)
wallm = mat('casa', (0.92, 0.78, 0.60), 0.9); roofm = mat('tetto', (0.62, 0.26, 0.16), 0.8); glass = mat('vetro', (0.55, 0.72, 0.85), 0.1)
smoke = mat('fumo', (0.40, 0.40, 0.40), 1, alpha=0.8)
# casa: parte abitata piena a destra, box aperto davanti a sinistra
box((1.25, 0, 1.5), (3.5, 5, 3), wallm)
box((-1.75, 2.45, 1.5), (2.5, 0.1, 3), wallm); box((-2.95, 0, 1.5), (0.1, 5, 3), wallm); box((-1.75, 0, 2.95), (2.5, 5, 0.1), wallm)
box((-1.75, 0, 0.01), (2.4, 4.9, 0.02), mat('pavimento_box', (0.45, 0.44, 0.42), 0.9))
box((-1.75, -2.5, 2.7), (2.5, 0.1, 0.6), wallm)                                   # architrave
bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=4.6, depth=1.6, location=(0, 0, 3.8), rotation=(0, 0, math.pi/4)); r = bpy.context.object; r.scale = (1.0, 0.85, 1); r.data.materials.append(roofm)
box((1.9, -2.52, 1.6), (1.0, 0.04, 0.9), glass); box((1.9, -2.53, 1.6), (0.05, 0.03, 0.9), mat('infisso', (1, 1, 1), 0.5))
box((0.6, -2.52, 1.0), (0.8, 0.04, 2.0), mat('porta', (0.52, 0.34, 0.18), 0.6))
def gen(c, rot=0):
    F = frame(c, rot)
    for a, b in [((-0.3, -0.2, 0), (-0.3, -0.2, 0.45)), ((0.3, -0.2, 0), (0.3, -0.2, 0.45)), ((-0.3, 0.2, 0), (-0.3, 0.2, 0.45)), ((0.3, 0.2, 0), (0.3, 0.2, 0.45)),
                 ((-0.3, -0.2, 0.45), (0.3, -0.2, 0.45)), ((-0.3, 0.2, 0.45), (0.3, 0.2, 0.45))]:
        cyl(F(*a), F(*b), 0.018, mat('telaio', (0.15, 0.15, 0.16), 0.4, metal=0.6), 10)
    box(F(0, 0, 0.24), (0.5, 0.34, 0.34), mat('generatore', (0.92, 0.66, 0.06), 0.45), rot=(0, 0, math.radians(rot)), bevel=0.02)
    box(F(-0.12, -0.175, 0.24), (0.16, 0.02, 0.16), mat('pannello', (0.2, 0.2, 0.22), 0.5), rot=(0, 0, math.radians(rot)))
    cyl(F(0.27, 0.0, 0.18), F(0.40, 0.0, 0.18), 0.025, mat('scarico', (0.5, 0.5, 0.52), 0.3, metal=1), 12)
    return F(0.42, 0, 0.2)
ex = gen((-1.9, -1.0, 0), 0)
for k in range(26): sphere(Vector((random.uniform(-2.7, -0.8), random.uniform(-2.2, 1.8), random.uniform(0.6, 2.6))), random.uniform(0.25, 0.5), smoke, coll=nl)
# fuori: a 6 m dalla casa, scarico rivolto lontano
ex2 = gen((1.0, -8.8, 0), -90)
for k in range(6): sphere(ex2 + Vector((random.uniform(-0.2, 0.2), -random.uniform(0.2, 1.2), random.uniform(0.0, 0.8))), random.uniform(0.12, 0.25), smoke, coll=nl)
world((0.78, 0.84, 0.90), 1.0); sun((48, 0, 150), 3.0, 8)
camera((7.5, -15.5, 5.2), (-0.2, -4.0, 1.2), lens=33)
anchors(out, {'box': (-1.75, -2.5, 1.8), 'fuori': ex2 + Vector((0, 0.3, 0.2)), 'muro': (1.0, -2.5, 0.3), 'gen2': (1.0, -8.8, 0.3)})
render(out, nl)
