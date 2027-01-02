# python3 sfx_film.py -> out/sfx.wav. Gelas penyok, 1635 frames, a ring (tails run on over the seam). Real CC0 recordings only (sfx/SUMBER.txt), one clear sound per action
import sys; sys.path.insert(0, "tools"); from foley import Foley
F = Foley(1635); F.space("262660", "262659", wet=-20); P = F.play; LUAR = -99
# hook, unchanged (the user's wish: a whoosh for the throw, a real glass that falls and does not break)
P("263595", 4, hit=1.6, a=1.5, b=1.79, db=-12, rate=.86, fin=.02, fout=.06, pan=(-.35, .3), wide=.4, room=LUAR)
P("59317", 18, hit=1.8, a=1.75, b=2.3, db=-14, fout=.2, pan=.1, room=LUAR); P("59317", 20, hit=4.5, a=4.45, b=4.9, db=-20, fout=.2, pan=-.2, room=LUAR)
P("415482", 38, hit=1.405, a=1.395, b=1.66, db=-8, fout=.05, pan=.15, room=LUAR); P("404477", 38, hit=.13, a=.115, b=.46, db=-15, rate=.92, fout=.12, pan=.2, room=LUAR)
P("404477", 46, hit=.13, a=.115, b=.4, db=-20, rate=1.02, fout=.1, pan=.1, room=LUAR); P("346694", 52, hit=.58, a=.5, b=.9, db=-14, shelf=5, pan=-.3, room=LUAR)
P("404477", 163, hit=.13, a=.115, b=.36, db=-23, rate=.85, fout=.1, pan=-.3, room=LUAR)
# three knocks of the small hammer from inside
P("427389", 225, hit=.092, a=.08, b=.45, db=-15, pan=.25); P("390330", 242, hit=3.468, a=3.458, b=4.1, db=-20, fout=.3, pan=.25); P("427389", 267, hit=.092, a=.08, b=.5, db=-15, rate=.9, pan=.2)
# the guard drags the iron hammer over the stone
P("391767", 346, a=2.0, b=3.1, db=-19, fin=.03, fout=.12, pan=(-.1, -.35), shelf=2)
# the plain glass is crushed, HIS glass only gives way, the hammer lands on the guard's own helmet
P("336425", 424, hit=.012, a=0, b=1.7, db=-10, fin=.002, fout=.5, wide=.6); P("137083", 424, hit=.02, a=0, b=.3, db=-13, shelf=3)
P("137083", 512, hit=.02, a=0, b=.3, db=-11, shelf=4, rate=.92); P("377046", 512, hit=1.03, a=1.01, b=1.13, db=-13, fout=.04); P("398983", 517, hit=.02, a=0, b=.26, db=-14, rate=.82)
P("164220", 528, hit=.238, a=.225, b=.8, db=-9, shelf=8, fout=.3, pan=.1)
# the gold cup: slammed down, a bounce, it touches the glass
P("164561", 653, hit=.248, a=.235, b=.9, db=-6, shelf=3, fout=.4, pan=-.25); P("164561", 664, hit=.248, a=.235, b=.7, db=-18, rate=1.12, fout=.25, pan=-.1); P("404477", 675, hit=.13, a=.115, b=.46, db=-16, fout=.12)
# two guards clap, the hammer falls on a foot, HIS sandals
for i in range(9): P("262660", 731 + 3.5 + 7 * i + (0 if i % 2 else .3), hit=.012, a=0, b=.22, db=-17 - (3 if i > 5 else 0), rate=(1, .94, 1.05)[i % 3], pan=-.55)
for i in range(9): P("262659", 731 + 7 * i + .5, hit=.012, a=0, b=.22, db=-19 - (3 if i > 5 else 0), rate=(.97, 1.06, .92)[i % 3], pan=.55)
P("146977", 744, hit=.147, a=.135, b=.5, db=-13, shelf=5, pan=-.5)
# his dream: gold flies up; sweat drops on the cup; a finger on the glass
P("334969", 817, hit=2.62, a=2.58, b=3.75, db=-13, fout=.5, wide=.8)
# the emperor is afraid: he pants and shivers, the two cups rattle against each other in his hands, a drop of sweat, the gold cup falls, he bites the glass
P("434548", 876, a=.3, b=2.2, db=-15, fin=.06, fout=.15, near=.5, wide=.2, tremble=(9, .35), shelf=2)
for f, r, d in ((897, .95, -23), (900, 1.06, -25), (902.5, .9, -22), (906, 1.1, -25), (909, .97, -23), (911.5, 1.04, -26)): P("404477", f, hit=.13, a=.115, b=.3, db=d, rate=r, fout=.08, pan=.2)
P("164561", 944, hit=.248, a=.235, b=.8, db=-10, shelf=3, rate=1.06, fout=.35, pan=-.4); P("164561", 953, hit=.248, a=.235, b=.6, db=-20, rate=1.18, fout=.25, pan=-.5)
P("404477", 950, hit=.13, a=.115, b=.4, db=-19, rate=1.12, fout=.12, pan=.1)
# sand: real grains that run in a stream
P("398886", 1021, a=4.35, b=9.4, db=-22, rate=1.2, hp=1400, fin=.12, fout=.3, near=.4, wide=.5); P("235561", 1024, a=1.0, b=5.0, db=-25, hp=2500, fin=.2, fout=.4, near=.3, wide=.6)
# door, bar
P("131876", 1162, hit=.187, a=.1, b=.6, db=-8, fout=.2, wide=.5, shelf=3); P("349271", 1173, hit=.62, a=.58, b=1.1, db=-11, fout=.2, shelf=2)
P("137083", 1249, hit=.02, a=0, b=.25, db=-19, rate=.85, shelf=3)
# his gold runs through his fingers
P("181905", 1334, hit=1.39, a=1.36, b=2.3, db=-16, fout=.2, wide=.4)
# the tower of glasses stands; gold is thrown away and falls into the sand
P("327771", 1386, a=4.0, b=7.1, db=-15, fin=.45, fout=.55, hp=120, near=.4, pan=(-.5, .4), wide=.9, shelf=4, room=LUAR)
for i, f in enumerate((1424, 1433, 1442, 1451)): P("404477", f, hit=.13, a=.115, b=.4, db=-21, rate=.88 + .06 * i, fout=.12, pan=(-.4, .35, -.2, .2)[i], room=LUAR)
P("235724", 1462, hit=2.168, a=2.155, b=3.1, db=-15, fout=.4, room=LUAR); P("108530", 1488, hit=1.438, a=1.41, b=2.2, db=-15, fout=.3, wide=.6, room=LUAR); P("346692", 1512, hit=.54, a=.48, b=.9, db=-12, shelf=9, room=LUAR)
# the coin in HIS hand, taken back; the big hammer
P("119831", 1557, hit=.171, a=.16, b=.31, db=-20, pan=.1); P("319529", 1618, hit=.02, a=0, b=.7, db=-11, fout=.35); P("137083", 1618, hit=.02, a=0, b=.3, db=-11, shelf=2)
F.save("out/sfx.wav")
