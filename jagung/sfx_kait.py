# python3 sfx_kait.py : real CC0 recordings on the frames of the three hooks (sources: sfx/SUMBER.txt) -> out/sfx_K.wav
import sys; sys.path.insert(0, "tools"); from foley import Foley
def klik(F, f, p=0): F.play("164219", f, hit=.15, a=.13, b=.5, db=-11, pan=p, shelf=4); F.play("345485", f, hit=.05, a=.03, b=.13, db=-16, pan=p)
def pecah(F, f): F.play("351422", f, hit=1.71, a=1.66, b=2.3, db=-10, rate=.85, wide=.6); F.play("164747", f + 1, a=15.1, b=16.3, db=-15, fout=.4, wide=.6)
def butir(F, f, f2, db=-21): F.play("245674", f, a=.8, b=.8 + (f2 - f) / 30, db=db, fin=.15, fout=.35, wide=.8, shelf=3)
F = Foley(190); klik(F, 8, -.4); F.play("119436", 10, a=.05, b=4.9, db=-26, fin=.05, fout=.3, wide=.5)
pecah(F, 44); butir(F, 60, 145); F.play("104033", 66, a=.45, b=1.75, db=-15, fout=.3); F.play("245681", 124, a=.2, b=1.2, db=-22, fout=.2, pan=-.2)
F.play("17923", 178, a=1, b=1.4, db=-24, fin=.05); F.save("out/sfx_K1.wav")
F = Foley(190); klik(F, 6, .1); F.play("119436", 34, hit=.1, a=.02, b=1.0, db=-15, fout=.05, wide=.6); F.play("119436", 46, a=1, b=4.9, db=-30, fout=.3, lp=700)
pecah(F, 54); butir(F, 62, 148); F.play("104035", 72, a=.1, b=1.3, db=-15, fout=.3, wide=.6); F.play("208689", 176, a=.3, b=.7, db=-24, fin=.03); F.save("out/sfx_K2.wav")
F = Foley(190); F.play("166510", 2, hit=.04, a=.01, b=.3, db=-17, pan=-.2); klik(F, 8, .4); F.play("223154", 13, hit=.04, a=.01, b=.3, db=-18); F.play("125169", 0, a=.3, b=2.0, db=-28, fin=.02, fout=.05, wide=.6); F.play("119436", 12, a=.02, b=1.3, db=-23, fout=.05, pan=.3)
butir(F, 16, 49, -20); F.play("346694", 38, hit=.52, a=.46, b=1.0, db=-11, shelf=5, pan=-.3); F.play("59317", 60, hit=1.75, a=1.7, b=2.2, db=-16); pecah(F, 66); butir(F, 74, 150); F.play("104038", 77, a=.25, b=1.5, db=-15, fout=.35, wide=.6)
F.play("119436", 50, a=1, b=4.7, db=-30, fout=.3, lp=700); F.play("59317", 173, hit=4.5, a=4.45, b=4.9, db=-18); F.save("out/sfx_K3.wav")
