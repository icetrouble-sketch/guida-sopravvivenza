import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
import bmesh
sc, nl = reset(8)
out = out_path('/home/claude/blender/out/maschera.png')
ms = mat('pelle', SKIN, 0.55); mh = mat('capelli', (0.22, 0.14, 0.09), 0.9); mk = mat('ffp2', (0.95, 0.95, 0.93), 0.85)
mclip = mat('clip', (0.55, 0.58, 0.62), 0.3, metal=0.8); mel = mat('elastico', (0.85, 0.85, 0.82), 0.8); meye = mat('occhi', (0.08, 0.07, 0.07), 0.3)
mlip = mat('labbra', (0.62, 0.36, 0.32), 0.6)
def head(x, top, bottom):
    c = Vector((x, 0, 0))
    mshirt = mat('busto', (0.20, 0.42, 0.66), 0.7)
    ellipsoid_between(c + Vector((0, 0.02, -0.33)), c + Vector((0, 0.02, -0.17)), 0.40, 0.20, mshirt, (1, 0, 0))   # spalle
    cyl(c + Vector((0, 0.005, -0.20)), c + Vector((0, 0.005, -0.09)), 0.046, ms)                               # collo
    sphere(c, 0.1, ms, scale=(0.80, 0.92, 1.15))
    sphere(c + Vector((0, 0.022, 0.05)), 0.1, mh, scale=(0.84, 0.92, 0.88))
    for s in (-1, 1):
        sphere(c + Vector((s*0.081, 0.005, 0.0)), 0.021, ms, scale=(0.5, 1, 1.4))
        sphere(c + Vector((s*0.031, -0.084, 0.032)), 0.010, meye)
    sphere(c + Vector((0, -0.096, -0.010)), 0.015, ms, scale=(0.8, 1.2, 1.7))
    sphere(c + Vector((0, -0.083, -0.060)), 0.011, mlip, scale=(1.9, 0.6, 0.6))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=72, ring_count=56, radius=1, location=(0, 0, 0))
    o = bpy.context.object; me = o.data; bm = bmesh.new(); bm.from_mesh(me)
    kill = [v for v in bm.verts if v.co.y > -0.10 or v.co.z*0.116 > top or v.co.z*0.116 < bottom or abs(v.co.x) > 0.93]
    bmesh.ops.delete(bm, geom=kill, context='VERTS'); bm.to_mesh(me); bm.free()
    o.scale = (0.086, 0.100, 0.116); bpy.ops.object.transform_apply(scale=True)
    for v in me.vertices:
        p = v.co; f = max(0.0, -p.y/0.100)
        p.y -= 0.016*f**3
        nb = math.exp(-(p.x**2)/0.0005 - ((p.z + 0.01)**2)/0.0012)
        p.y -= 0.014*nb
    o.location = c; o.data.materials.append(mk)
    md = o.modifiers.new('s', 'SOLIDIFY'); md.thickness = 0.004; md.offset = 1; bpy.ops.object.shade_smooth()
    # elastici: dai lati della mascherina alle orecchie
    for z in (top - 0.012, bottom + 0.018):
        for sx in (-1, 1):
            ex = 0.086*math.sqrt(max(0, 1 - (z/0.116)**2))*0.93
            cyl(c + Vector((sx*ex, -0.03, z)), c + Vector((sx*0.083, 0.012, 0.0 if z > -0.05 else -0.02)), 0.0022, mel, 8)
    if top > -0.02:    # stringinaso visibile solo se la mascherina e' messa bene
        pts = []
        for i in range(11):
            xx = i/10*0.05 - 0.025
            zz = top - 0.006
            yy = -0.100*math.sqrt(max(0, 1 - (xx/0.086)**2 - (zz/0.116)**2)) - 0.014*math.exp(-(xx**2)/0.0005 - ((zz+0.01)**2)/0.0012) - 0.005
            pts.append(c + Vector((xx, yy, zz)))
        for a2, b2 in zip(pts, pts[1:]): cyl(a2, b2, 0.0025, mclip, 8)
head(-0.30, 0.008, -0.112)     # giusta: copre naso e mento
head(0.0, -0.046, -0.120)      # sotto il naso
head(0.30, -0.080, -0.150)     # sul mento

world((0.90, 0.91, 0.92), 1.0); sun((55, 0, 200), 2.6, 12)
camera((0.0, -1.75, 0.02), (0.0, 0, -0.07), lens=55)
anchors(out, {'a': (-0.30, 0, -0.36), 'b': (0, 0, -0.36), 'c': (0.30, 0, -0.36)}, 1320, 600)
render(out, nl, 1320, 600)
