# python3 sfx_kait.py : real CC0 recordings (sfx/SUMBER.txt) on the frames of the three hooks -> out/sfx_h1.wav ...
import sys; sys.path.insert(0, "tools"); from foley import Foley
N = 173
KN = [(.26, .24, .42), (.47, .45, .66), (.70, .68, .95)]
def klomp(F, f, db, i=0, pan=0, batu=True):   # a wooden clog on stone / planks: a real knock on wood + a real step on stone
    h, a, b = KN[i % 3]; F.play("103999", f, hit=h, a=a, b=b, db=db, rate=(.86, .94, .9, 1.0)[i % 4], pan=pan, shelf=3, fout=.06)
    if batu: F.play("422756", f, hit=.045, a=.03, b=.3, db=db - 5, rate=(1, .93, 1.08)[i % 3], pan=pan, fout=.1)
def kaki(F, f, db, i=0, pan=0): F.play("346695", f, hit=.64, a=.62, b=.95, db=db, rate=(1.05, .96)[i % 2], pan=pan, shelf=4, fout=.1)   # bare foot
def retak(F, f, db, pan=0, r=1.): F.play("164472", f, hit=.17, a=.16, b=.5, db=db, rate=r, pan=pan, shelf=3, fout=.12)
def pintu(F, f, db): F.play("138084", f, hit=21.85, a=21.8, b=22.6, db=db, fout=.3)
def gentar(F, f, db, r=1.): F.play("137083", f, hit=.02, a=0, b=.4, db=db, rate=r, shelf=5, fout=.15)
# H1: clog bursts at the lens (0), bare foot cracks the street (15), he falls on the bench (30), second clog (48), foot goes through the street (70), comes out (84), he is grabbed (112), flies, the door slams (154)
F = Foley(N)
retak(F, 0, -9, -.1); F.play("349266", 3, hit=.38, a=.36, b=.8, db=-19, pan=.5)
F.play("369981", 15, hit=24.51, a=24.49, b=25.1, db=-10, shelf=2, fout=.2); kaki(F, 15, -13); retak(F, 15, -16, 0, .88)
klomp(F, 26, -18, 1, .15); F.play("346693", 30, hit=.88, a=.8, b=1.2, db=-15, shelf=4, pan=.3); gentar(F, 30, -19, 1.1)
kaki(F, 37, -19, 1, -.1); retak(F, 48, -12, .1, 1.1); kaki(F, 59, -18, 0, -.1)
F.play("369981", 70, hit=4.59, a=4.57, b=5.2, db=-9, fout=.2, shelf=3); F.play("104003", 70, hit=.26, a=.24, b=.9, db=-13, fout=.3); kaki(F, 81, -18, 1, -.1)
F.play("369981", 85, hit=4.59, a=4.6, b=5.1, db=-17, fout=.2, shelf=3, rate=1.15); kaki(F, 92, -13, 1); kaki(F, 103, -18)
F.play("188204", 112, a=17.5, b=17.95, db=-15, fin=.01, fout=.15, pan=.3, rate=1.05); F.play("280205", 128, hit=2.46, a=2.3, b=2.72, db=-17, fin=.03, fout=.1, pan=(-.6, 0), rate=.9); F.play("280205", 138, hit=4.04, a=3.88, b=4.3, db=-16, fin=.03, fout=.1, pan=(0, .6), rate=.95)
F.play("346692", 150, hit=.54, a=.48, b=.9, db=-15, shelf=4); pintu(F, 154, -9); gentar(F, 165, -18, .95); F.save("out/sfx_h1.wav")
# H2: clogs on planks, the cart rolls until 110, leg through the board 70, heels brake 110, wheels off 126 + 131 crash, the wheel rolls
F = Foley(N)
for i, f in enumerate(range(4, 70, 11)): klomp(F, f, (-11, -15, -17, -18, -17, -18)[i], i, .2, False)
F.play("346694", 10, hit=.58, a=.5, b=.85, db=-16, shelf=4, pan=-.3); F.play("406883", 0, a=5.3, b=9.1, db=-25, fin=.01, fout=.25, wide=.6)
F.play("109359", 70, hit=1.04, a=1.0, b=1.7, db=-9, fout=.25); kaki(F, 82, -17, 0, .1); kaki(F, 93, -14, 1, .1); retak(F, 93, -15, .1, .9); kaki(F, 104, -18, 0, .1)
F.play("267499", 110, a=.4, b=.85, db=-16, fin=.01, fout=.15, pan=-.2) if __import__("glob").glob("sfx/267499.*") else F.play("221650", 110, a=.3, b=.8, db=-16, fin=.01, fout=.15, pan=-.2)
kaki(F, 115, -19, 1, .1); retak(F, 126, -11, .4, .85); F.play("104003", 131, hit=.26, a=.24, b=1.2, db=-8, fout=.4, wide=.6); F.play("349271", 137, hit=.61, a=.59, b=1.0, db=-18, pan=-.4); gentar(F, 165, -17, .95); F.save("out/sfx_h2.wav")
# H3: heels on the bed beam, blanket, beam breaks 90, he sits down 110, bed legs 128, the bed is dragged, hits the door from inside 156, 164, 170
F = Foley(N); F.space("262660", "262659", wet=-21)
for i, f in enumerate(range(5, 90, 11)): kaki(F, f, (-12, -17, -17, -18, -18, -18, -16, -17)[i % 8], i, .1)
retak(F, 5, -12, 0, 1.05); F.play("280205", 18, hit=2.46, a=2.38, b=3.0, db=-14, fin=.01, fout=.15, pan=(.1, -.5), wide=.6); F.play("280205", 70, hit=7.36, a=7.3, b=7.62, db=-16, fin=.006, fout=.08, rate=1.15)
F.play("109359", 90, hit=1.04, a=1.0, b=1.7, db=-9, fout=.25); F.play("159645", 97, hit=.72, a=.68, b=1.0, db=-20, pan=-.3, fout=.1); F.play("159645", 110, hit=4.21, a=4.15, b=4.6, db=-14, fout=.1); F.play("346693", 110, hit=.88, a=.8, b=1.2, db=-16, shelf=4)
F.play("104003", 128, hit=.26, a=.24, b=.9, db=-9, fout=.3)
for i, f in enumerate((135, 141, 147)): F.play("188204", f, a=(12.3, 16.8, 18.1)[i], b=(12.3, 16.8, 18.1)[i] + .2, db=-17, fin=.01, fout=.06, rate=.9); kaki(F, f + 4, -17, i)
F.play("195849", 153, hit=4.35, a=4.3, b=4.7, db=-15, fout=.1); gentar(F, 156, -9, .85); gentar(F, 164, -14, .92); gentar(F, 170, -15, .88); F.save("out/sfx_h3.wav")
