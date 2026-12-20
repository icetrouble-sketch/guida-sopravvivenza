import bpy, math, random, sys
from mathutils import Vector, Euler

out = sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else '/home/claude/blender/tettoia.png'
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
noline = bpy.data.collections.new('noline'); sc.collection.children.link(noline)

def mat(name, col, rough=0.8, var=None, scale=8, stretch=(1, 1, 1)):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value = rough
    if var:
        tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch
        tex = nt.nodes.new('ShaderNodeTexNoise'); tex.inputs['Scale'].default_value = scale; tex.inputs['Detail'].default_value = 3
        ramp = nt.nodes.new('ShaderNodeValToRGB')
        ramp.color_ramp.elements[0].color = (*col, 1); ramp.color_ramp.elements[1].color = (*var, 1)
        nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], tex.inputs['Vector'])
        nt.links.new(tex.outputs['Fac'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], b.inputs['Base Color'])
    else:
        b.inputs['Base Color'].default_value = (*col, 1)
    return m

def link_to(o, coll):
    for c in list(o.users_collection): c.objects.unlink(o)
    coll.objects.link(o)

def cyl(a, b, r, m, verts=12, coll=None):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=d.length, location=(a+b)/2)
    o = bpy.context.object; o.rotation_mode = 'QUATERNION'
    o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    o.data.materials.append(m); bpy.ops.object.shade_smooth()
    if coll: link_to(o, coll)
    return o

bark = mat('corteccia', (0.27, 0.17, 0.10), var=(0.17, 0.10, 0.06), scale=6, stretch=(6, 6, 0.4))
wood = mat('legno', (0.52, 0.36, 0.20), var=(0.40, 0.26, 0.13), scale=10, stretch=(4, 4, 0.5))
leafg = [mat('foglia%d' % i, c, rough=0.6) for i, c in enumerate([(0.14, 0.32, 0.09), (0.20, 0.40, 0.11), (0.11, 0.26, 0.08)])]
leafd = [mat('secca%d' % i, c, rough=0.9) for i, c in enumerate([(0.55, 0.36, 0.14), (0.62, 0.44, 0.18), (0.45, 0.28, 0.11)])]
groundm = mat('terreno', (0.36, 0.33, 0.21), rough=1, var=(0.30, 0.34, 0.18), scale=1.2)
bag = mat('sacco', (0.85, 0.32, 0.05), rough=0.55)
skin = mat('pelle', (0.82, 0.66, 0.52), rough=0.6)
rope = mat('corda', (0.80, 0.72, 0.52))

bpy.ops.mesh.primitive_plane_add(size=200); g = bpy.context.object; g.data.materials.append(groundm); link_to(g, noline)

for x in (-1.75, 1.75):
    cyl((x, 0, 0), (x, 0, 4.0), 0.14, bark, 20)
cyl((-2.05, 0, 1.22), (2.05, 0, 1.22), 0.055, wood, 16)
for x in (-1.75, 1.75):
    for dx in (-0.2, -0.17, 0.17, 0.2):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.062, minor_radius=0.012, location=(x+dx, 0, 1.22), rotation=(0, math.pi/2, 0))
        bpy.context.object.data.materials.append(rope)

L = 1.95
for x in [-1.55 + 0.31*k for k in range(11)]:
    j = random.uniform(-0.04, 0.04)
    cyl((x+j, -0.05, 1.30), (x+j*2, L, 0.0), random.uniform(0.03, 0.042), wood, 10)

# mesh condivisa di una foglia, materiale assegnato per oggetto
bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=1)
tmp = bpy.context.object; tmp.scale = (1.0, 0.42, 0.10); bpy.ops.object.transform_apply(scale=True)
LEAF = tmp.data; LEAF.materials.append(leafg[0]); bpy.data.objects.remove(tmp)

def leaf(pos, size, rot, m):
    o = bpy.data.objects.new('f', LEAF); o.location = pos; o.scale = (size, size, size); o.rotation_euler = rot
    noline.objects.link(o)
    o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m
    return o

def roof_z(y): return 1.30*(1 - y/L) + 0.05
slope = math.atan2(1.30, L)
for k in range(2300):
    x = random.uniform(-0.95, 1.62)
    if x < -0.65 and random.random() < (-0.65-x)/0.3: continue
    y = random.uniform(0.0, L-0.08)
    z = roof_z(y) + random.uniform(0.0, 0.14)
    leaf((x, y, z), random.uniform(0.07, 0.11), Euler((slope + random.uniform(-0.5, 0.5), random.uniform(-0.4, 0.4), random.uniform(0, math.tau))), random.choice(leafg))
for k in range(9):
    x0 = random.uniform(-0.4, 1.4); y0 = random.uniform(0.2, 1.6)
    a = Vector((x0, y0, roof_z(y0)+0.16)); b = a + Vector((random.uniform(-0.5, 0.5), random.uniform(-0.2, 0.2), 0))
    cyl(a, b, 0.015, wood, 6)

for k in range(2200):
    x = random.uniform(-1.3, 1.3); y = random.uniform(0.02, 1.25)
    edge = min(1.3 - abs(x), y - 0.02, 1.25 - y)
    h = 0.17*min(1, edge/0.25)
    leaf((x, y, random.uniform(0.0, max(0.01, h))), random.uniform(0.06, 0.09),
         Euler((random.uniform(-0.5, 0.5), random.uniform(-0.5, 0.5), random.uniform(0, math.tau))), random.choice(leafd))

bpy.ops.mesh.primitive_uv_sphere_add(radius=0.22, location=(0.05, 0.62, 0.40)); b = bpy.context.object
b.scale = (3.8, 1.0, 0.72); b.data.materials.append(bag); bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.115, location=(-0.88, 0.60, 0.44)); h = bpy.context.object
h.data.materials.append(skin); bpy.ops.object.shade_smooth()

w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (0.80, 0.86, 0.92, 1); bg.inputs['Strength'].default_value = 1.0
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(45), math.radians(12), math.radians(200)))
sun = bpy.context.object; sun.data.energy = 3.4; sun.data.angle = math.radians(8)

bpy.ops.object.camera_add(location=(-4.9, 4.3, 3.7)); cam = bpy.context.object; sc.camera = cam
tgt = Vector((-0.1, 0.55, 0.5)); cam.rotation_euler = (tgt - cam.location).to_track_quat('-Z', 'Y').to_euler()
cam.data.lens = 31

sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 48; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1320, 860
sc.render.use_freestyle = True; sc.render.line_thickness_mode = 'ABSOLUTE'; sc.render.line_thickness = 1.5
fs = sc.view_layers[0].freestyle_settings
ls = fs.linesets[0] if len(fs.linesets) else fs.linesets.new('L')
if ls.linestyle is None: ls.linestyle = bpy.data.linestyles.new('LS')
ls.linestyle.color = (0.10, 0.08, 0.06)
ls.select_by_visibility = True; ls.select_silhouette = True; ls.select_border = True; ls.select_crease = False
ls.select_by_collection = True; ls.collection = noline; ls.collection_negation = 'EXCLUSIVE'
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium High Contrast'
sc.render.filepath = out; sc.render.image_settings.file_format = 'PNG'
bpy.ops.render.render(write_still=True)
print('OK', out)
