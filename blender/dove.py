import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
sc, nl = reset(20)
out = out_path('/home/claude/blender/out/dove.png')
grass = mat('prato', (0.36, 0.46, 0.22), 1, var=(0.44, 0.50, 0.26), scale=0.5); rockm = mat('roccia', (0.52, 0.50, 0.46), 0.9, var=(0.42, 0.40, 0.37), scale=1.5)
water = mat('torrente', (0.20, 0.45, 0.60), 0.1); dead = mat('secco', (0.38, 0.30, 0.24), 0.9)
# profilo del terreno (x, z) estruso lungo y
prof = [(-22, 0), (-17, 9), (-12, 4.5), (-8, 3.0), (-6, 2.4), (0, 2.4), (3, 0.6), (6, 0.0), (9, 0.0), (10.2, 0.0), (10.6, 9), (20, 9.5)]
verts = []; faces = []
ys = [-8, 8]
for y in ys:
    for x, z in prof: verts.append((x, y, z))
n = len(prof)
for i in range(n-1): faces.append((i, i+1, n+i+1, n+i))
me = bpy.data.meshes.new('t'); me.from_pydata(verts, [], faces); o = bpy.data.objects.new('terreno', me); bpy.context.collection.objects.link(o)
o.data.materials.append(grass)
sol = o.modifiers.new('s', 'SOLIDIFY'); sol.thickness = 2
# parete di roccia a destra
box((10.4, 0, 4.6), (0.8, 16, 9.2), rockm)
for k in range(5): sphere((9.2 + random.uniform(-0.4, 0.4), random.uniform(-4, 4), random.uniform(2, 7)), random.uniform(0.25, 0.4), rockm)
# torrente nel fondovalle (con il livello di piena)
box((7.5, 0, 0.12), (5.0, 16, 0.24), water, coll=nl)
box((7.5, 0, 1.6), (5.2, 16, 0.03), mat('piena', (0.25, 0.55, 0.85), 0.2, alpha=0.35), coll=nl)
# cresta: fulmine

# albero secco con rami rotti
cyl((-10, -1, 3.6), (-10, -1, 9), 0.18, dead, 12)
for a, b in [((-10, -1, 7.5), (-11.6, -1, 8.6)), ((-10, -1, 6.6), (-8.6, -1, 7.8)), ((-10, -1, 8.4), (-9.2, -1, 9.6))]: cyl(a, b, 0.07, dead, 8)
cyl((-8.8, -0.6, 3.3), (-7.6, -0.2, 3.0), 0.07, dead, 8)
# alberi vivi intorno al pianoro
for k in range(10):
    x = random.uniform(-7.5, -0.5); y = random.uniform(3, 7.5)
    cyl((x, y, 2.4), (x, y, 3.6), 0.12, mat('tronco', (0.30, 0.19, 0.11)))
    sphere((x, y, 4.6), 1.1, mat('chioma', (0.20, 0.36, 0.14), 0.9, var=(0.26, 0.42, 0.16), scale=3), scale=(1, 1, 1.2))
# tenda sul pianoro
bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=1.2, depth=1.3, location=(-3.2, 0, 2.4 + 0.65), rotation=(0, 0, math.pi/4)); t = bpy.context.object
t.scale = (1.4, 0.9, 1); t.data.materials.append(mat('tenda', (0.95, 0.62, 0.10), 0.6))
world((0.80, 0.85, 0.90), 1.0); sun((45, 0, 160), 3.0, 8)
camera((-1, -44, 13), (-1, 0, 3.4), lens=36)
anchors(out, {'cresta': (-17, -8, 9), 'albero': (-10, -1, 8), 'tenda': (-3.2, 0, 3.6), 'torrente': (7.5, -8, 0.3), 'parete': (9.2, -8, 6)})
render(out, nl)
