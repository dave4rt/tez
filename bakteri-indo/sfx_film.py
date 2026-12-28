# python3 sfx_film.py -> out/film_sfx.wav. The Indonesian film (second channel), 1644 frames at 30 per second. Real CC0 recordings only (sfx/SUMBER.txt), one clear sound per action
import sys; sys.path.insert(0, "tools"); from foley import Foley
N = 1644; F = Foley(N); P = F.play; F.space("262659", "262660", wet=-20)
def plung(f, db=-15, **o): P("137028", f, hit=.41, a=.38, b=.80, db=db, near=.8, wide=.3, **o)
def teguk(f, n=0, db=-13, **o): h, a, b = [(3.45, 3.30, 3.80), (6.02, 5.90, 6.35)][n]; P("383742", f, hit=h, a=a, b=b, db=db, near=.8, **o)
def tikus(f, n, db=-16, **o): a, b = [(.08, .20), (.24, .47), (.69, .98), (.54, .66), (1.02, 1.18)][n]; P("288941", f, a=a, b=b, db=db, near=.3, **o)
def babi(f, n, db=-15, **o): a, b = [(6.15, 6.75), (10.35, 10.9), (12.95, 13.35), (15.05, 15.7)][n]; P("130783", f, a=a, b=b, db=db, near=.3, shelf=4, **o)
def lecet(f, db=-15, rate=1., **o): P("148972", f, hit=.19, a=.14, b=.5, db=db, near=.8, rate=rate, **o)
def kertas(f, n=0, db=-17, **o): a, b = [(.4, .73), (.45, .62), (.52, .73)][n]; P("365610", f, a=a, b=b, db=db, near=.7, **o)
# ---- the ward: he sucks at the hose like at a petrol tank
for a, b in ((0, 190), (1275, 1443), (1628, N)): F.bed("219247", a, b, 1.0, 5.0, db=-50)
lecet(15, -20, pan=.2); P("423959", 28, a=1.2, b=1.5, db=-20, near=.8, pan=.2); P("138073", 42, hit=6.95, a=6.80, b=7.35, db=-16, near=.9, pan=.1); P("423959", 58, a=1.0, b=1.8, db=-16, near=.8, pan=.1); lecet(84, -15, .85)
plung(108); P("386425", 127, a=2.0, b=2.75, db=-20, near=1, pan=(-.3, .2), fin=.08, fout=.15); teguk(167, 0, -11, shelf=4, pan=-.1); teguk(176, 1, -11, shelf=4, pan=-.1)
# ---- the hall: the glass hits the wood, paper flies
P("32912", 191, hit=4.855, a=4.8, b=5.05, db=-10, near=.7); P("146977", 191, hit=.165, a=.13, b=.5, db=-17)
kertas(231, 1, -29, pan=.1); kertas(249, 0, -21, pan=-.3); kertas(257, 2, -21, pan=.3, rate=1.1); P("339951", 268, hit=1.36, a=1.33, b=1.5, db=-18, near=.8, pan=-.3)
# ---- sore, files, acid
lecet(335, -21); lecet(352, -17, .85); P("146977", 365, hit=.165, a=.13, b=.5, db=-9, shelf=5); P("146977", 374, hit=.165, a=.13, b=.6, db=-7, shelf=5, rate=.92)
P("138073", 394, hit=8.99, a=8.95, b=9.6, db=-13, near=.8, wide=.5); P("382634", 397, a=1.2, b=1.75, db=-17, near=.9, fin=.05, fout=.15)
# ---- Australia: his walk, his hip hits the post, the sign hits back
F.bed("414411", 411, 459, 3.0, 8.0, db=-43)
for f, h in ((412, 2.945), (422, 6.355), (432, 1.845)): P("398778", f, hit=h, a=h - .04, b=h + .28, db=-19, near=.8, room=-99, pan=-.1)
P("214232", 438, hit=3.55, a=3.5, b=3.75, db=-13, near=.5, rate=1.1, fout=.1, room=-99, pan=.3); P("214232", 446, hit=3.55, a=3.5, b=4.2, db=-9, near=.5, fout=.35, room=-99)
# ---- police: he lands in the chair, bumps the stools, pokes it, the flash; out he goes
P("346694", 461, hit=.55, a=.5, b=.8, db=-13, shelf=8, pan=.5); P("426363", 471, hit=.17, a=.1, b=.4, db=-16, shelf=6, pan=.2); lecet(484, -17, 1.18); P("423959", 499, a=3.0, b=3.5, db=-20, near=.8, pan=-.3); P("249931", 508, hit=.72, a=.69, b=.9, db=-14, near=.9, pan=.1)
P("346694", 522, hit=.55, a=.5, b=.9, db=-7, shelf=10); P("426363", 536, hit=.17, a=.1, b=.6, db=-9, shelf=6)
# ---- the jar: it falls in, the lid, it shoots out, the lid in his face
plung(562, -13); P("382634", 577, a=2.3, b=2.85, db=-20, near=.9, fin=.05, fout=.2); P("146977", 600, hit=.165, a=.13, b=.35, db=-17, rate=1.15); P("423959", 618, a=1.0, b=1.3, db=-18, near=.8); plung(625, -10, rate=1.12); P("146977", 628, hit=.165, a=.13, b=.5, db=-8, rate=1.12, shelf=5, pan=-.2)
# ---- the animals
plung(650, -15, pan=.2); P("32912", 658, hit=4.855, a=4.8, b=5.05, db=-13, near=.7); babi(662, 0, -15, pan=.5); tikus(678, 1, -15, pan=-.5)
tikus(692, 2, -20); P("333351", 697, a=0, b=.6, db=-15, near=.8, wide=.5)
P("346694", 720, hit=.55, a=.5, b=.9, db=-7, shelf=8); P("346692", 733, hit=.5, a=.45, b=.8, db=-18, pan=-.3)
babi(737, 1, -13); P("167454", 746, a=3.22, b=3.8, db=-14, near=.8)
tikus(769, 0, -17, pan=-.4); babi(779, 2, -17, pan=.4); P("146977", 793, hit=.165, a=.13, b=.6, db=-7, rate=.9, shelf=5)
# ---- the cage: they run away, straw, the wheel, the bottle
tikus(814, 3, -15, pan=(.3, -.5)); babi(822, 3, -14, pan=(.4, -.5)); P("259697", 836, a=4.4, b=4.95, db=-22, near=.6, fin=.04, fout=.2, wide=.5); P("259697", 847, a=6.15, b=6.5, db=-19, near=.6, fin=.04, fout=.15, pan=.2)
for f, h in ((877, .105), (888, .99), (899, 2.375), (910, 3.52)): P("405114", f, hit=h, a=max(0, h - .04), b=h + .25, db=-12, near=.8, shelf=4)
teguk(929, 0, -5, shelf=4); P("423959", 934, a=1.0, b=1.45, db=-19, near=.9); teguk(949, 1, -7, shelf=4)
# ---- the form: paper on his mouth, he blows his nose, the wife turns
kertas(970, 2, -18, pan=.3); kertas(980, 0, -20, rate=.9); kertas(1003, 2, -19, rate=1.1, pan=-.2); P("162894", 1019, a=.3, b=.75, db=-11, near=.7, wide=.3, fin=.03, fout=.1); kertas(1033, 1, -16, pan=-.3)
# ---- bed, breath, the flower
P("195794", 1047, a=8.1, b=8.9, db=-15, near=.3, shelf=3, pan=.2, fin=.1, fout=.2); P("240139", 1076, a=.25, b=1.35, db=-16, near=.3, pan=(-.4, .5), shelf=3, fin=.08, fout=.3)
# ---- the door: two clothes pegs, the belly, the bang
P("339951", 1119, hit=1.36, a=1.33, b=1.5, db=-17, near=.8, pan=-.4); P("339951", 1142, hit=16.485, a=16.45, b=16.62, db=-17, near=.8, pan=.3)
P("330247", 1168, a=.62, b=1.15, db=-15, near=.8, rate=.85); P("426363", 1184, hit=.17, a=.1, b=.7, db=-7, shelf=6, pan=-.2)
P("233161", 1200, a=.44, b=1.45, db=-26, near=.2, pan=-.7, fout=.3)
P("157835", 1217, a=1.0, b=1.45, db=-14, near=.2, fout=.1); P("162894", 1222, a=.3, b=.95, db=-15, near=.7, wide=.4, fin=.05, fout=.2); P("383335", 1237, a=0, b=.5, db=-14, near=.3)
kertas(1250, 0, -15, pan=-.4, rate=1.1); kertas(1263, 2, -17, rate=.9, pan=.2)
# ---- the camera goes in
P("330247", 1277, a=.62, b=1.0, db=-19, near=.8, pan=.3, fin=.06); P("157835", 1297, a=13.0, b=13.4, db=-18, near=.2); P("79390", 1312, a=.9, b=1.6, db=-17, near=.8, shelf=3, wide=.6, room=-99, fin=.05, fout=.2)
P("180005", 1357, hit=.42, a=.3, b=.66, db=-14, near=.3, rate=.9, pan=-.4); lecet(1379, -14, .78, wide=.5); P("423959", 1405, a=2.0, b=2.7, db=-20, near=.8, wide=.5); P("335760", 1430, hit=.79, a=.76, b=1.1, db=-9, near=.7)
# ---- the hall again: they eat their paper, pills, the belly goes down
kertas(1453, 0, -20, wide=.5, rate=.9); kertas(1460, 2, -21, pan=.3, rate=.85)
teguk(1494, 1, -10, shelf=3); teguk(1499, 0, -12); P("382634", 1507, a=3.6, b=4.1, db=-21, near=.9, fin=.05, fout=.2); P("165600", 1521, a=0, b=.4, db=-13, near=.3)
# ---- the stage
F.bed("108510", 1533, 1628, 1.2, 6.8, db=-30, fade=.15); F.bed("108510", 1603, 1628, 3.0, 6.0, db=-28, fade=.12)
for f, h in ((1535, .105), (1549, .99), (1564, 2.375), (1578, 3.52)): P("405114", f, hit=h, a=max(0, h - .04), b=h + .25, db=-18, near=.8)
P("330965", 1565, hit=.355, a=.31, b=.6, db=-20, near=.6, pan=(-.2, .4)); P("119831", 1605, hit=.16, a=.14, b=.75, db=-17, near=.6)
F.save("out/film_sfx.wav")
if len(sys.argv) > 1:
    F.phone("out/voice_loud.wav", [("gulp hook", 166, 180), ("glass", 190, 196), ("paper", 230, 236), ("sore", 334, 342), ("files", 364, 380), ("acid", 393, 402), ("hip", 437, 443), ("sign back", 445, 455), ("chair lands", 460, 466), ("flash", 507, 513), ("kick out", 521, 530), ("door", 535, 545), ("jar drop", 561, 570), ("lid", 599, 606), ("jump", 624, 627), ("lid slap", 627, 636), ("into glass", 649, 655), ("mouse", 692, 699), ("kick", 719, 726), ("pig", 737, 746), ("table", 792, 800), ("straw", 836, 846), ("wheel steps", 876, 892), ("bottle", 928, 940), ("paper wipe", 979, 988), ("nose", 1019, 1030), ("snore", 1047, 1062), ("breath", 1077, 1100), ("belly door", 1183, 1192), ("vomit", 1217, 1235), ("page", 1249, 1256), ("gasp", 1356, 1366), ("glass slap", 1429, 1436), ("eat paper", 1452, 1462), ("burp", 1521, 1532), ("medal", 1604, 1612)])
