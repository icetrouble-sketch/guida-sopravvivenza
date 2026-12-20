import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
sc, nl = reset(11)
out = out_path('/home/claude/blender/out/frane.png')
grass = mat('prato', (0.30, 0.42, 0.18), 1, var=(0.38, 0.46, 0.22), scale=0.4)
mud = mat('fango', (0.36, 0.24, 0.13), 1, var=(0.28, 0.18, 0.10), scale=1.5)
rock = mat('roccia', (0.48, 0.46, 0.42), 0.9, var=(0.38, 0.36, 0.33), scale=3)
A = math.radians(24)
def zs(y): return y*math.tan(A)
# pendio
bpy.ops.mesh.primitive_plane_add(size=1); p = bpy.context.object; p.scale = (40, 40, 1); p.rotation_euler = (A, 0, 0); p.data.materials.append(grass); link_to(p, nl)
# colata di fango e sassi che scende dritta verso valle (lungo -y)
bpy.ops.mesh.primitive_grid_add(x_subdivisions=30, y_subdivisions=60, size=1); m = bpy.context.object
for v in m.data.vertices:
    x = v.co.x*6.0; y = v.co.y*26 - 2
    w = 3.0 - 0.06*(y+11)
    xx = x*(w/3.0); h = 0.35*max(0, 1-(abs(x)/3.0)**2) + random.uniform(0, 0.08)
    v.co = Vector((xx, y, zs(y) + h))
m.data.materials.append(mud); bpy.ops.object.shade_smooth(); link_to(m, nl)
for k in range(70):
    y = random.uniform(-14, 10); x = random.uniform(-2.4, 2.4)*(1 - 0.06*(y+11)/3)
    s = random.uniform(0.15, 0.55)
    o = sphere((x, y, zs(y) + 0.35 + s*0.4), s, rock, scale=(1, random.uniform(0.7, 1.2), random.uniform(0.6, 0.9)))
# alberi ai lati
for k in range(40):
    x = random.choice([-1, 1])*random.uniform(4.5, 16); y = random.uniform(-14, 14)
    h = random.uniform(2.5, 4); z0 = zs(y)
    cyl((x, y, z0), (x, y, z0+h*0.4), 0.12, mat('tronco', (0.30, 0.19, 0.11)))
    sphere((x, y, z0+h*0.6), h*0.33, mat('chioma', (0.17, 0.33, 0.13), 0.9, var=(0.22, 0.40, 0.15), scale=3), scale=(1, 1, 1.3))
# persona che si sposta di lato (verso +x) e un po' in alto
bx, by = 3.6, -1.0; z = zs(by)
F = frame((bx, by, z), 15)
J = dict(hip_l=F(0, 0.10, 0.95), hip_r=F(0, -0.10, 0.95), kn_l=F(0.28, 0.11, 0.55), kn_r=F(-0.20, -0.11, 0.52),
         an_l=F(0.22, 0.11, 0.12+0.15), an_r=F(-0.48, -0.11, 0.25), toe_l=F(0.36, 0.11, 0.14+0.15), toe_r=F(-0.40, -0.11, 0.18),
         sh_l=F(0.12, 0.19, 1.43), sh_r=F(0.12, -0.19, 1.43), head=F(0.18, 0, 1.64),
         el_l=F(-0.10, 0.26, 1.18), wr_l=F(-0.05, 0.25, 0.92), el_r=F(0.30, -0.26, 1.20), wr_r=F(0.38, -0.22, 1.40))
person(J, shirt=(0.80, 0.33, 0.10), pants=(0.20, 0.22, 0.26), face=(1, 0.25, 0))
world((0.80, 0.86, 0.92), 1.0); sun((48, 0, 150), 3.0, 8)
camera((9.5, -19, 9.5), (1.5, 0, 2.0), lens=40)
anchors(out, {'frana': (0, -4, zs(-4)+0.4), 'persona': (bx, by, z+1.3)})
render(out, nl)
