"""Libreria comune per le scene 3D della Guida di sopravvivenza."""
import bpy, math, random, sys
from mathutils import Vector, Euler, Matrix

def out_path(default):
    return sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else default

def reset(seed=1):
    random.seed(seed)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    nl = bpy.data.collections.new('noline'); sc.collection.children.link(nl)
    return sc, nl

_mats = {}
def mat(name, col, rough=0.8, var=None, scale=8, stretch=(1, 1, 1), emit=0.0, alpha=1.0, metal=0.0):
    if name in _mats: return _mats[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if var:
        tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = stretch
        tex = nt.nodes.new('ShaderNodeTexNoise'); tex.inputs['Scale'].default_value = scale; tex.inputs['Detail'].default_value = 3
        ramp = nt.nodes.new('ShaderNodeValToRGB')
        ramp.color_ramp.elements[0].color = (*col, 1); ramp.color_ramp.elements[1].color = (*var, 1)
        nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], tex.inputs['Vector'])
        nt.links.new(tex.outputs['Fac'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], b.inputs['Base Color'])
    else:
        b.inputs['Base Color'].default_value = (*col, 1)
    if emit:
        b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
    if alpha < 1:
        b.inputs['Alpha'].default_value = alpha
        try: m.surface_render_method = 'BLENDED'
        except Exception: pass
    _mats[name] = m
    return m

def link_to(o, coll):
    for c in list(o.users_collection): c.objects.unlink(o)
    coll.objects.link(o)

def _fin(o, m, smooth=True, coll=None):
    if m: o.data.materials.append(m)
    if smooth: bpy.ops.object.shade_smooth()
    if coll: link_to(o, coll)
    return o

def cyl(a, b, r, m, verts=16, coll=None, smooth=True):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=d.length, location=(a+b)/2)
    o = bpy.context.object; o.rotation_mode = 'QUATERNION'
    o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d.normalized())
    return _fin(o, m, smooth, coll)

def sphere(c, r, m, scale=(1, 1, 1), coll=None, seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg//2, radius=r, location=c)
    o = bpy.context.object; o.scale = scale
    return _fin(o, m, True, coll)

def box(c, size, m, rot=(0, 0, 0), coll=None, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=c, rotation=rot)
    o = bpy.context.object; o.scale = size
    if bevel:
        bpy.ops.object.transform_apply(scale=True)
        md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = 3
    return _fin(o, m, bool(bevel), coll)

def capsule(a, b, r, m, coll=None):
    cyl(a, b, r, m, 20, coll); sphere(a, r, m, coll=coll, seg=20); sphere(b, r, m, coll=coll, seg=20)

def ellipsoid_between(a, b, width, depth, m, side=None, coll=None):
    """Ellissoide che va da a a b; width lungo 'side' (vettore), depth perpendicolare."""
    a, b = Vector(a), Vector(b); d = b - a; L = d.length
    z = d.normalized()
    x = Vector(side).normalized() if side else z.orthogonal().normalized()
    x = (x - z*x.dot(z)).normalized(); y = z.cross(x)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1, location=(a+b)/2)
    o = bpy.context.object
    rot = Matrix((x, y, z)).transposed()
    o.matrix_world = Matrix.Translation((a+b)/2) @ rot.to_4x4() @ Matrix.Diagonal((width/2, depth/2, L/2, 1))
    return _fin(o, m, True, coll)

# ---------- manichino ----------
SKIN = (0.83, 0.67, 0.53)
def frame(base, yaw_deg):
    """Restituisce una funzione (avanti, lato, su) -> coordinate mondo. yaw 0 = avanti verso +x, lato verso +y."""
    a = math.radians(yaw_deg); f = Vector((math.cos(a), math.sin(a), 0)); s = Vector((-math.sin(a), math.cos(a), 0)); b = Vector(base)
    return lambda F, S, U: b + f*F + s*S + Vector((0, 0, U))

def person(J, shirt=(0.20, 0.42, 0.66), pants=(0.22, 0.24, 0.30), skin=SKIN, shoes=(0.12, 0.12, 0.13), coll=None, side=(1, 0, 0), hair=(0.20, 0.13, 0.08), face=None):
    """J: dizionario di articolazioni (Vector/tuple). side: direzione sinistra->destra del busto."""
    J = {k: Vector(v) for k, v in J.items()}
    ms = mat('pelle', skin, 0.55); mc = mat('maglia%s' % str(shirt), shirt, 0.7); mp = mat('pant%s' % str(pants), pants, 0.75)
    msh = mat('scarpe', shoes, 0.5); mh = mat('capelli%s' % str(hair), hair, 0.9)
    neck = (J['sh_l'] + J['sh_r'])/2
    hv = J['head'] - neck
    if hv.length > 0.23: J['head'] = neck + hv.normalized()*0.23
    pel = (J['hip_l'] + J['hip_r'])/2
    sidev = J['sh_r'] - J['sh_l']
    # busto e bacino
    ellipsoid_between(pel + (neck-pel)*0.02, neck + (neck-pel).normalized()*0.04, 0.40, 0.24, mc, sidev, coll)
    ellipsoid_between(pel - (neck-pel).normalized()*0.08, pel + (neck-pel).normalized()*0.12, 0.36, 0.22, mp, J['hip_r']-J['hip_l'], coll)
    # collo e testa
    capsule(neck, J['head'] + (neck - J['head']).normalized()*0.09, 0.05, ms, coll)
    sphere(J['head'], 0.105, ms, scale=(1, 1, 1.12), coll=coll)
    if face is not None:   # direzione del viso: naso e capelli dietro
        f = Vector(face).normalized(); up = (J['head']-neck).normalized()
        sphere(J['head'] + f*0.10 - up*0.01, 0.022, ms, scale=(1, 1, 1.3), coll=coll)
        sphere(J['head'] - f*0.015 + up*0.02, 0.108, mh, scale=(1, 1, 1.0), coll=coll)
    # braccia
    for s in 'lr':
        capsule(J['sh_'+s], J['el_'+s], 0.048, mc, coll)
        capsule(J['el_'+s], J['wr_'+s], 0.040, ms, coll)
        hand = J.get('ha_'+s, J['wr_'+s] + (J['wr_'+s]-J['el_'+s]).normalized()*0.08)
        ellipsoid_between(J['wr_'+s], hand, 0.085, 0.035, ms, J.get('hs_'+s), coll)
        capsule(J['hip_'+s], J['kn_'+s], 0.072, mp, coll)
        capsule(J['kn_'+s], J['an_'+s], 0.056, mp, coll)
        ellipsoid_between(J['an_'+s] - (J['toe_'+s]-J['an_'+s]).normalized()*0.04, J['toe_'+s], 0.10, 0.09, msh, None, coll)

# ---------- scena e render ----------
def world(col=(0.82, 0.86, 0.90), strength=1.0):
    sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (*col, 1); bg.inputs['Strength'].default_value = strength

def sun(rot_deg=(50, 10, 30), energy=3.2, angle=8, color=(1, 1, 1)):
    bpy.ops.object.light_add(type='SUN', rotation=tuple(math.radians(a) for a in rot_deg))
    s = bpy.context.object; s.data.energy = energy; s.data.angle = math.radians(angle); s.data.color = color; return s

def area(loc, target, size=3, energy=300):
    bpy.ops.object.light_add(type='AREA', location=loc); l = bpy.context.object; l.data.size = size; l.data.energy = energy
    l.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return l

def camera(loc, target, lens=35, ortho=None):
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object; bpy.context.scene.camera = c
    c.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    c.data.lens = lens
    if ortho: c.data.type = 'ORTHO'; c.data.ortho_scale = ortho
    return c

def ground(m, size=200, coll=None):
    bpy.ops.mesh.primitive_plane_add(size=size); g = bpy.context.object; g.data.materials.append(m)
    if coll: link_to(g, coll)
    return g

import json, os
def anchors(out, pts, w=1320, h=860):
    from bpy_extras.object_utils import world_to_camera_view
    sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y = w, h
    bpy.context.view_layer.update()
    res = {}
    for k, p in pts.items():
        v = world_to_camera_view(sc, sc.camera, Vector(p)); res[k] = [round(v.x*w), round((1-v.y)*h)]
    json.dump({'w': w, 'h': h, 'pts': res}, open(out.replace('.png', '.json'), 'w'))
    print('ANCHORS', res)

def render(out, nl, w=1320, h=860, samples=48, line=1.5, transparent=False):
    if os.environ.get('ONLY_ANCHORS'): return
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = samples; sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = w, h; sc.render.film_transparent = transparent
    sc.render.use_freestyle = line > 0
    if line > 0:
        sc.render.line_thickness_mode = 'ABSOLUTE'; sc.render.line_thickness = line
        fs = sc.view_layers[0].freestyle_settings
        ls = fs.linesets[0] if len(fs.linesets) else fs.linesets.new('L')
        if ls.linestyle is None: ls.linestyle = bpy.data.linestyles.new('LS')
        ls.linestyle.color = (0.10, 0.08, 0.06)
        ls.select_by_visibility = True; ls.select_silhouette = True; ls.select_border = True; ls.select_crease = False
        ls.select_by_collection = True; ls.collection = nl; ls.collection_negation = 'EXCLUSIVE'
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'Medium High Contrast'
    sc.render.filepath = out; sc.render.image_settings.file_format = 'PNG'
    bpy.ops.render.render(write_still=True)
    print('OK', out)
