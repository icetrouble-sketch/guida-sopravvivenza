import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
sc, nl = reset(9)
out = out_path('/home/claude/blender/out/laccio.png')
ms = mat('pelle', SKIN, 0.55); mshirt = mat('manica', (0.55, 0.62, 0.70), 0.7)
mband = mat('laccio', (0.12, 0.13, 0.15), 0.6); mrod = mat('asta', (0.18, 0.18, 0.2), 0.4); mblood = mat('sangue', (0.45, 0.02, 0.02), 0.25)
mtag = mat('etichetta', (0.95, 0.95, 0.92), 0.8)
# braccio steso su un telo, palmo in su: spalla a sinistra, mano a destra
sh = Vector((-0.62, 0, 0.07)); el = Vector((-0.30, 0.02, 0.06)); wr = Vector((0.0, 0.0, 0.05)); hand = Vector((0.15, 0.0, 0.045))
capsule(sh + Vector((-0.12, 0, 0.01)), el, 0.055, mshirt)          # braccio (manica arrotolata fino a poco sopra il gomito)
capsule(el + Vector((-0.05, 0, 0)), el, 0.047, ms)
capsule(el, wr, 0.040, ms)
ellipsoid_between(wr, hand, 0.09, 0.035, ms, (0, 1, 0))
for i, (dx, dy) in enumerate([(0.05, -0.028), (0.06, -0.01), (0.06, 0.01), (0.055, 0.028)]):
    capsule(hand - Vector((0.02, 0, 0)) + Vector((0, dy, 0)), hand + Vector((dx, dy, -0.005)), 0.0095, ms)
capsule(wr + Vector((0.03, -0.035, 0)), wr + Vector((0.09, -0.065, 0)), 0.011, ms)   # pollice
# ferita sull'avambraccio
wound = el + (wr - el)*0.62 + Vector((0, 0, 0.041))
sphere(wound, 0.022, mblood, scale=(1.6, 0.8, 0.12))
for k in range(6):
    sphere(wound + Vector((random.uniform(-0.05, 0.05), random.uniform(0.02, 0.06), -0.02)), 0.008, mblood, scale=(1.4, 1, 0.25))
# laccio 6 cm sopra la ferita (verso la spalla)
axis = (wr - el).normalized()
lp = wound - axis*0.06 + Vector((0, 0, -0.041))
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.046, depth=0.038, location=lp, rotation=(0, math.pi/2, 0))
band = bpy.context.object; band.data.materials.append(mband)
md = band.modifiers.new('s', 'SOLIDIFY'); md.thickness = 0.005
import bmesh
bm = bmesh.new(); bm.from_mesh(band.data)
bmesh.ops.delete(bm, geom=[f for f in bm.faces if abs(f.normal.z) > 0.9], context='FACES_ONLY'); bm.to_mesh(band.data); bm.free()
bpy.ops.object.shade_smooth()
box(lp + Vector((0, 0, 0.052)), (0.04, 0.05, 0.014), mband, bevel=0.004)                     # piastra
cyl(lp + Vector((0, -0.075, 0.066)), lp + Vector((0, 0.075, 0.066)), 0.0065, mrod)          # asta per stringere
bpy.ops.mesh.primitive_torus_add(major_radius=0.012, minor_radius=0.004, location=lp + Vector((0, 0.065, 0.06)), rotation=(0, math.pi/2, 0))
bpy.context.object.data.materials.append(mrod)                                               # gancio
box(lp + Vector((0.0, 0.105, 0.03)), (0.036, 0.04, 0.003), mtag)                             # etichetta per l'ora
# telo
ground(mat('telo', (0.36, 0.45, 0.36), 0.9, var=(0.32, 0.41, 0.32), scale=6), coll=nl)
world((0.88, 0.9, 0.92), 1.0); sun((50, 0, 210), 2.8, 10)
camera((-0.05, -0.95, 0.78), (-0.22, 0.0, 0.03), lens=40)
anchors(out, {'laccio': lp + Vector((0, -0.045, 0)), 'ferita': wound, 'gomito': el + Vector((0, -0.05, 0)), 'etichetta': lp + Vector((0.0, 0.105, 0.03))}, 1320, 700)
render(out, nl, 1320, 700)
