import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
sc, nl = reset(19)
out = out_path('/home/claude/blender/out/bastone.png')
ground(mat('terra', (0.66, 0.58, 0.44), 1, var=(0.60, 0.52, 0.38), scale=3), coll=nl)
H = 1.0
cyl((0, 0, 0), (0, 0, H), 0.022, mat('bastone', (0.45, 0.30, 0.17), 0.7), 12)
# due soli (prima e 15 minuti dopo): elevazione 40 gradi, azimut 165 e 168.75 gradi (il sole si sposta di 3,75 gradi in 15 minuti)
def tip(az_deg, el_deg):
    d = H/math.tan(math.radians(el_deg)); a = math.radians(az_deg)
    # azimut da nord (+y) verso est (+x); l'ombra va nel verso opposto
    return Vector((-math.sin(a)*d, -math.cos(a)*d, 0))
for az, col in [(160, (0.85, 0.15, 0.10)), (175, (0.12, 0.45, 0.80))]:
    el = 40
    # direzione del sole per Blender: la luce punta verso -dir_sole
    a = math.radians(az); e = math.radians(el)
    sd = Vector((math.sin(a)*math.cos(e), math.cos(a)*math.cos(e), math.sin(e)))
    bpy.ops.object.light_add(type='SUN'); s = bpy.context.object; s.data.energy = 1.6; s.data.angle = math.radians(1.5)
    s.rotation_euler = (-sd).to_track_quat('-Z', 'Y').to_euler()
    t = tip(az, el)
    sphere(t + Vector((0, 0, 0.03)), 0.05, mat('sasso%s' % str(col), col, 0.6), scale=(1.2, 1, 0.7))
world((0.85, 0.88, 0.92), 0.7)
camera((1.9, -0.8, 2.3), (0.0, 0.55, 0.2), lens=30)
anchors(out, {'bastone': (0, 0, 1.0), 'uno': tip(160, 40), 'due': tip(175, 40)})
render(out, nl)
