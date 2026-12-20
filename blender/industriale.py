import sys; sys.path.insert(0, '/home/claude/blender')
from lib import *
sc, nl = reset(17)
out = out_path('/home/claude/blender/out/industriale.png')
floor = mat('pavimento', (0.62, 0.56, 0.48), 0.8, var=(0.56, 0.50, 0.42), scale=2); wall = mat('muro', (0.86, 0.84, 0.78), 0.95)
door = mat('porta', (0.52, 0.34, 0.18), 0.6, var=(0.45, 0.28, 0.14), scale=10, stretch=(1, 1, 6)); towel = mat('asciugamano', (0.25, 0.50, 0.80), 0.9)
glass = mat('vetro', (0.60, 0.76, 0.86), 0.1); frame_m = mat('infisso', (0.95, 0.95, 0.95), 0.5); tape = mat('nastro', (0.88, 0.70, 0.30), 0.6)
box((0, 1, 0), (7, 5, 0.04), floor, coll=nl); box((0, 2.5, 1.4), (7, 0.12, 2.8), wall, coll=nl); box((-3.0, 1, 1.4), (0.12, 3, 2.8), wall, coll=nl)
# porta chiusa sul muro di sinistra con asciugamano bagnato arrotolato sotto
box((-2.93, 1.0, 1.02), (0.04, 0.9, 2.04), door, bevel=0.005); sphere((-2.90, 1.35, 1.0), 0.03, mat('maniglia', (0.8, 0.8, 0.8), 0.3, metal=1))
cyl((-2.82, 0.52, 0.06), (-2.82, 1.48, 0.06), 0.06, towel, 20)
for k in range(5): sphere((-2.74, 0.6 + k*0.2, 0.012), 0.025, mat('goccia', (0.4, 0.65, 0.9), 0.1), scale=(1.4, 1.4, 0.15))
# finestra sul fondo con nastro sui bordi
box((-0.6, 2.42, 1.55), (1.2, 0.04, 1.1), glass)
box((-0.6, 2.41, 1.55), (0.05, 0.05, 1.1), frame_m)
for (cx, cz, sx, sz) in [(-0.6, 2.10, 1.32, 0.09), (-0.6, 1.00, 1.32, 0.09), (-1.21, 1.55, 0.09, 1.2), (0.01, 1.55, 0.09, 1.2), (-0.6, 1.55, 0.08, 1.2)]:
    box((cx, 2.39, cz), (sx, 0.01, sz), tape)
# condizionatore spento
box((1.6, 2.36, 2.3), (1.0, 0.24, 0.32), mat('climatizzatore', (0.95, 0.95, 0.95), 0.4), bevel=0.03)
box((1.6, 2.23, 2.2), (0.9, 0.02, 0.03), mat('griglia', (0.55, 0.58, 0.6), 0.5))
# tavolino con radio a pile accesa
box((1.6, 1.2, 0.72), (0.9, 0.6, 0.04), mat('tavolo', (0.55, 0.38, 0.22), 0.6))
for dx in (-0.4, 0.4):
    for dy in (-0.25, 0.25): box((1.6+dx, 1.2+dy, 0.36), (0.04, 0.04, 0.72), mat('tavolo', (0.55, 0.38, 0.22), 0.6))
box((1.6, 1.2, 0.86), (0.34, 0.14, 0.22), mat('radio', (0.30, 0.33, 0.36), 0.5), bevel=0.02)
cyl((1.6-0.06, 1.12, 0.86), (1.6-0.06, 1.115, 0.86), 0.075, mat('altoparlante', (0.62, 0.66, 0.70), 0.6))
box((1.6+0.1, 1.125, 0.90), (0.09, 0.01, 0.03), mat('display', (1.0, 0.82, 0.25), 0.4, emit=2))
cyl((1.6+0.14, 1.24, 0.96), (1.6+0.34, 1.24, 1.32), 0.006, mat('antenna', (0.75, 0.75, 0.78), 0.3, metal=1))
world((0.85, 0.86, 0.88), 0.8); sun((50, 0, 210), 1.8, 12)
area((0.0, -1.5, 2.6), (0, 1.5, 1.0), 4, 260)
camera((1.9, -3.4, 1.9), (-0.5, 1.6, 1.0), lens=26)
anchors(out, {'panno': (-2.82, 0.8, 0.1), 'nastro': (-1.21, 2.38, 1.2), 'clima': (1.6, 2.24, 2.3), 'radio': (1.6, 1.13, 0.95)})
render(out, nl)
