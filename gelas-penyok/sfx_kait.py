# python3 sfx_kait.py : real CC0 recordings on the frames of the three hooks (sources: sfx/SUMBER.txt) -> out/sfx_K.wav
import sys; sys.path.insert(0, "tools"); from foley import Foley
N = 145
def penyok(F, f, p=0, db=-10): # glass hits hard, its wall gives way like a can
    F.play("377046", f, hit=1.03, a=1.01, b=1.13, db=db, pan=p, fout=.04); F.play("164219", f, hit=.15, a=.13, b=.5, db=db - 4, pan=p, shelf=3); F.play("398983", f + 1, hit=.02, a=.0, b=.26, db=db - 1, rate=.82, pan=p)
def ketuk(F, f, a, db, p=0): F.play("377046", f, hit=a + .02, a=a, b=a + .12, db=db, pan=p, fout=.04)
# H1 is one take of 184 frames. User: a whoosh for the throw, and a real glass that falls but does not break (415482)
F = Foley(184); F.play("263595", 4, hit=1.6, a=1.5, b=1.79, db=-12, rate=.86, fin=.02, fout=.06, pan=(-.35, .3), wide=.4)
F.play("59317", 18, hit=1.8, a=1.75, b=2.3, db=-14, fout=.2, pan=.1); F.play("59317", 20, hit=4.5, a=4.45, b=4.9, db=-20, fout=.2, pan=-.2)
F.play("415482", 38, hit=1.405, a=1.395, b=1.66, db=-8, fout=.05, pan=.15); F.play("404477", 38, hit=.13, a=.115, b=.46, db=-15, rate=.92, fout=.12, pan=.2)
F.play("404477", 46, hit=.13, a=.115, b=.4, db=-20, rate=1.02, fout=.1, pan=.1); F.play("346694", 52, hit=.58, a=.5, b=.9, db=-14, shelf=5, pan=-.3)
F.play("404477", 163, hit=.13, a=.115, b=.36, db=-23, rate=.85, fout=.1, pan=-.3); F.save("out/sfx_K1.wav")
F = Foley(N); penyok(F, 11, -.1, -9); F.play("334969", 12, hit=.66, a=.62, b=1.5, db=-13, fout=.4, wide=.7); F.play("154410", 25, hit=1.83, a=1.8, b=2.3, db=-20, fout=.2, pan=.4)
F.play("334969", 29, a=2.6, b=3.2, db=-19, fin=.08, fout=.15, wide=.5); ketuk(F, 46, 1.27, -16); ketuk(F, 53, 1.17, -16, .3); ketuk(F, 60, 1.41, -16, .3); F.play("329033", 63, a=.4, b=.95, db=-16, fin=.05, fout=.12, pan=(-.6, .7)); ketuk(F, 118, 1.27, -24); F.save("out/sfx_K2.wav")
F = Foley(N); penyok(F, 12, 0, -8); F.play("346692", 13, hit=.54, a=.48, b=.9, db=-17, shelf=4); F.play("346694", 44, hit=.58, a=.5, b=.9, db=-14, shelf=5, pan=.2); ketuk(F, 45, 1.27, -17, .1)
ketuk(F, 58, 1.03, -14, -.3); F.play("386452", 60, a=7.6, b=8.9, db=-21, fin=.06, fout=.35, pan=(-.3, .1)); ketuk(F, 112, 1.41, -21, -.2); F.save("out/sfx_K3.wav")
