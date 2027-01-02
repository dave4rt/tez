# sounds of src/TourTest.tsx (5 s): four real CC0 recordings, one clear sound per action, silence between them. Run in the project folder: python3 sfx_can.py
# 386425 water shaken in a bottle: it swings 5.5 times a second, exactly like the can in the picture (sin(f * 1.15)); measure the rhythm of a clip before you choose it
import sys; sys.path.insert(0, "tools")
from foley import Foley
F = Foley(150); POP = 100
F.play("386425", 1.4, hit=1.15, a=1.08, b=2.42, db=-15, fout=.25, pan=(-.35, -.15), wide=.3, room=-99)         # he shakes it, slosh on every stroke, softer when he stops
F.play("382634", 42, a=1.0, b=2.45, db=-24, fin=.18, fout=.25, wide=.8, room=-99)                              # inside the can: fizz all around the ear
F.play("398983", 66, hit=.01, a=0., b=.12, db=-24, near=1, pan=-.2, wide=0, room=-99)                          # the tin gives way: two small ticks
F.play("398983", 80, hit=.14, a=.125, b=.24, db=-22, near=1, pan=.15, wide=0, room=-99, rate=.92)
F.play("109355", POP, hit=.09, a=.02, b=.75, db=-11.5, fout=.45, lp=11000, wide=.4, near=.4, room=-99)            # the lid opens, very close
F.play("109355", 112, a=1.9, b=3.15, db=-19, fin=.3, fout=.5, lp=10000, wide=.7, near=.5, room=-99)            # the foam spits
F.play("382634", 124, a=3.4, b=4.25, db=-25, fin=.2, fout=.2, wide=.95, room=-99)                              # and crackles away on his face
F.save("out/sfx.wav")
